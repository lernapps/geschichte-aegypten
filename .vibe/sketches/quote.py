#!/usr/bin/env python3
"""Quotes the inline language maps `{ de: A, en: B }` of the YAML files given, so that commas and colons in the text are safe."""
import re, sys
pat = re.compile(r'\{ de: (.*?), en: (.*?) \}(?=[ ,}\]]|$)', re.M)
def q(t):
    t = t.strip()
    if t.startswith('"') and t.endswith('"'): return t
    return '"' + t.replace('\\', '\\\\').replace('"', '\\"') + '"'
for f in sys.argv[1:]:
    s = open(f).read()
    s = pat.sub(lambda m: '{ de: %s, en: %s }' % (q(m.group(1)), q(m.group(2))), s)
    open(f, 'w').write(s)
