"""Remove the old add('<id>', ...) entries from tools/src files, e.g.  python3 tools/drop.py d1-2 d1-3
Run after writing a replacement deep_<id>.py (build asserts on duplicate ids)."""
import re, sys, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids = set(sys.argv[1:])
for f in glob.glob(ROOT + '/tools/src/*.py'):
    if os.path.basename(f).startswith('deep_'): continue
    s = open(f).read()
    parts = re.split(r"(?m)^(?=add\(')", s)
    keep = [p for p in parts if not (m := re.match(r"add\('([^']+)'", p)) or m.group(1) not in ids]
    if len(keep) != len(parts):
        open(f, 'w').write(''.join(keep)); print('edited', os.path.basename(f), len(parts) - len(keep), 'removed')
