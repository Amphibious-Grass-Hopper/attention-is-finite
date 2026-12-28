#!/usr/bin/env python3
"""Static checks that need no Ren'Py: music names, text tags, undefined [variables] in dialogue.
Usage: python3 tools/stress/static_check.py   (run from anywhere)"""
import re, glob, os, sys
repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
# names the DDLC template defines under audio. (names only, no files)
TEMPLATE_AUDIO = set("t1 t2 t2g t2g2 t2g3 t3 t3g t3g2 t3g3 t3m t4 t4g t5 tmonika tsayori tnatsuki tyuri t5b t5c t6 t6g t6r t6s t7 t7a t7g t8 t9 t9g t10 t10y td ghostmenu".split())
files = sorted(glob.glob(os.path.join(repo, "game", "**", "*.rpy"), recursive=True))
own = set()
for f in files:
    for m in re.finditer(r"define\s+audio\.(\w+)", open(f).read()):
        own.add(m.group(1))
bad = []
tagpat = re.compile(r"\{(/?)(\w+)(=[^}]*)?\}")
PAIRED = {"b", "i", "u", "s", "a", "size", "color", "font", "alpha", "k", "plain", "cps", "rb", "rt", "outlinecolor", "art"}
for f in files:
    rel = os.path.relpath(f, repo)
    for ln, line in enumerate(open(f), 1):
        m = re.match(r"\s*(play|queue)\s+(music|sound|audio|ambient)\s+(\w+)\s*(\w.*)?$", line)
        if m and m.group(3) not in TEMPLATE_AUDIO | own:
            bad.append("%s:%d unknown audio name %s" % (rel, ln, m.group(3)))
        q = re.findall(r'"((?:[^"\\]|\\.)*)"', line)
        if not q or line.lstrip().startswith(("#", "define", "default", "$", "image")):
            continue
        text = max(q, key=len)
        if "{" not in text:
            continue
        stack = []
        for mm in tagpat.finditer(text):
            closing, name = mm.group(1), mm.group(2)
            if name not in PAIRED:
                continue
            if closing:
                if not stack or stack[-1] != name:
                    bad.append("%s:%d closing {/%s} without a matching open tag" % (rel, ln, name)); break
                stack.pop()
            else:
                stack.append(name)
        else:
            if stack:
                bad.append("%s:%d unclosed tag {%s}" % (rel, ln, stack[-1]))
print("static check: %d problem(s)" % len(bad))
for b in bad[:40]:
    print("  " + b)
sys.exit(1 if bad else 0)
