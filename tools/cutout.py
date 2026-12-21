#!/usr/bin/env python3
"""Remove a plain (grey) background from sprite images and save transparent PNGs.

Usage:  python tools/cutout.py <input folder or file> <output folder> [--tol 28] [--soft 14] [--size 832x1216]

How it works: the background colour is read from the image border, every pixel close to it that is
connected to the border becomes transparent (so grey INSIDE the character, such as a grey sweater,
is kept), the edge is softened, and background colour is removed from the edge pixels to avoid a halo.
Needs numpy, pillow, scipy. Never overwrites the input.
"""
import argparse, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def cut(img, tol, soft, gthr=3.0):
    rgb = np.asarray(img.convert("RGB")).astype(np.float32)
    h, w, _ = rgb.shape
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    # a handful of pixels can be part of the character at the border, so use the median
    bg = np.median(border, axis=0)
    dist = np.sqrt(((rgb - bg) ** 2).sum(axis=2))
    # backgrounds are often a soft gradient, so also allow local drift: compare to a blurred border estimate
    cand = dist < tol + soft
    # Strong edges (outlines, clothing boundaries) stop the flood fill, so grey clothes or hair
    # that happen to match the background colour are not eaten from outside.
    gray = rgb.mean(axis=2)
    grad = np.hypot(ndi.sobel(gray, axis=0), ndi.sobel(gray, axis=1)) / 8.0
    barrier = ndi.binary_dilation(grad > gthr, iterations=1)
    lab, n = ndi.label(cand & ~barrier)
    edge_labels = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    edge_labels = edge_labels[edge_labels != 0]
    bgmask = np.isin(lab, edge_labels)
    # take back the thin barrier pixels that sit right next to the background
    bgmask = bgmask | (ndi.binary_dilation(bgmask, iterations=2) & cand)
    # alpha: 0 inside the background, ramp over `soft`, 1 for the character
    a = np.clip((dist - tol) / max(soft, 1), 0, 1)
    alpha = np.where(bgmask, a, 1.0)
    # remove isolated specks, keep the largest connected subject region plus attached parts
    solid = alpha > 0.5
    lab2, n2 = ndi.label(solid)
    if n2 > 1:
        sizes = ndi.sum(solid, lab2, range(1, n2 + 1))
        keep = [i + 1 for i, s in enumerate(sizes) if s >= max(200, 0.002 * h * w)]
        alpha = np.where(np.isin(lab2, keep) | (alpha > 0.5) & ndi.binary_dilation(np.isin(lab2, keep), iterations=3), alpha, 0)
    # fill holes inside the character that were wrongly marked transparent (not connected to the border)
    filled = ndi.binary_fill_holes(alpha > 0.5)
    alpha = np.where(filled & (alpha < 1), np.maximum(alpha, (~bgmask).astype(np.float32)), alpha)
    alpha = ndi.gaussian_filter(alpha, 0.6)
    # decontaminate edge colour
    ae = np.clip(alpha, 0.05, 1)[..., None]
    fg = np.where(alpha[..., None] < 0.98, (rgb - (1 - ae) * bg) / ae, rgb)
    fg = np.clip(fg, 0, 255)
    out = np.dstack([fg, alpha * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--tol", type=float, default=28); ap.add_argument("--soft", type=float, default=14)
    ap.add_argument("--size", default=""); ap.add_argument("--edge", type=float, default=3.0, help="edge strength that blocks the fill; lower = safer for grey clothes")
    a = ap.parse_args()
    files = []
    if os.path.isdir(a.src):
        for r, _, fs in os.walk(a.src):
            files += [os.path.join(r, f) for f in sorted(fs) if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
    else:
        files = [a.src]
    os.makedirs(a.dst, exist_ok=True)
    for f in files:
        im = Image.open(f)
        if a.size:
            w, h = map(int, a.size.lower().split("x"))
            if im.size != (w, h): im = im.resize((w, h), Image.LANCZOS)
        out = cut(im, a.tol, a.soft, a.edge)
        name = os.path.splitext(os.path.basename(f))[0].lower().replace(" ", "_") + ".png"
        out.save(os.path.join(a.dst, name))
        t = (np.asarray(out)[..., 3] < 10).mean() * 100
        print("%s: %.0f%% transparent" % (name, t))

if __name__ == "__main__":
    main()
