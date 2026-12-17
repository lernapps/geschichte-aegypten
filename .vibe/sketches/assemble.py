#!/usr/bin/env python3
"""Replaces the line `      - ZEITBLOCK` in the YAML files given by .vibe/sketches/zeit.yaml, then quotes the language maps."""
import sys, subprocess
z = open('.vibe/sketches/zeit.yaml').read()
for f in sys.argv[1:]:
    s = open(f).read().replace('      - ZEITBLOCK\n', z)
    open(f, 'w').write(s)
subprocess.run(['python3', '.vibe/sketches/quote.py', *sys.argv[1:]], check=True)
