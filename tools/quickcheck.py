#!/usr/bin/env python3
"""Fast syntax check for the story files. Needs only Python, not Ren'Py.

Catches the typical mistakes a small local model makes: '::', unbalanced quotes,
tabs, odd indentation, and block statements missing their colon.
Run it before every commit:  python tools/quickcheck.py
It is not a replacement for Ren'Py's own lint, which also checks sprite and label names.
"""
import re, sys, glob, os

problems = 0

def strip_strings(line):
    out, q, esc = [], None, False
    for ch in line:
        if q:
            if esc:
                esc = False
            elif ch == '\\':
                esc = True
            elif ch == q:
                q = None
            continue
        if ch in '"\'':
            q = ch
            continue
        out.append(ch)
    return ''.join(out), q

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'game')
for path in sorted(glob.glob(os.path.join(root, '**', '*.rpy'), recursive=True)):
    in_python = False
    py_indent = 0
    with open(path, encoding='utf-8') as f:
        for no, raw in enumerate(f, 1):
            line = raw.rstrip('\n')
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            def bad(msg):
                global problems
                problems += 1
                print(f"{os.path.relpath(path)}:{no}: {msg}: {line.strip()[:70]}")
            if '\t' in line:
                bad('tab character')
            indent = len(line) - len(line.lstrip(' '))
            if indent % 4:
                bad('indentation is not a multiple of 4')
            body, open_q = strip_strings(line)
            if open_q:
                bad('unbalanced quote')
            if '::' in body:
                bad("double colon '::'")
            s = body.strip()
            if re.match(r'^(label|menu|else|while|python)\b', s) and not s.endswith(':') and not s.startswith('python'):
                bad('block statement should end with a colon')
            if re.match(r'^(if|elif)\b', s) and not s.endswith(':') and 'if ' not in s[3:] :
                bad('if/elif should end with a colon')
print(f"{problems} problem(s) found")
sys.exit(1 if problems else 0)
