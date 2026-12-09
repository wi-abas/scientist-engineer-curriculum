import json, glob, importlib.util, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
os.makedirs(ROOT + '/lessons', exist_ok=True)
allL = {}
for f in sorted(glob.glob(ROOT + '/tools/src/*.py')):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for e in m.L:
        assert e['id'] not in allL, ('dup', e['id'])
        html = e['html'].strip()
        words = len(re.sub(r'<[^>]+>', ' ', html).split())
        allL[e['id']] = {'tier': e['tier'], 'min': max(3, round(words / 130)), 'pre': e.get('pre', []), 'html': html}

# ---- inject static diagrams from /home/claude/figs/f_*.py (dict F: id -> [figure html])
sys.path.insert(0, ROOT + '/tools/figs')
FIG = {}
for f in sorted(glob.glob(ROOT + '/tools/figs/f_*.py')):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k, v in m.F.items():
        assert k not in FIG, ('dup fig', k); FIG[k] = v if isinstance(v, list) else [v]
for k, figs in FIG.items():
    assert k in allL, ('fig for unknown lesson', k)
    h = allL[k]['html']
    ci = h.find('<h2>Core ideas</h2>'); ci = 0 if ci < 0 else ci
    p1 = h.find('</p>', ci); p1 = (p1 + 4) if p1 >= 0 else 0
    h = h[:p1] + figs[0] + h[p1:]
    # extra figures go at <!--fig--> markers in the lesson html, in order; any left over fall back
    # to the end of Core ideas
    extra = list(figs[1:])
    while extra and '<!--fig-->' in h:
        h = h.replace('<!--fig-->', extra.pop(0), 1)
    assert '<!--fig-->' not in h, ('more <!--fig--> markers than figures', k)
    figs = figs[:1] + extra
    if len(figs) > 1:
        nxt = h.find('<h2>', p1 + len(figs[0]))
        while nxt >= 0 and h.startswith('<h2>Core', nxt): nxt = h.find('<h2>', nxt + 4)
        nxt = len(h) if nxt < 0 else nxt
        h = h[:nxt] + ''.join(figs[1:]) + h[nxt:]
    allL[k]['html'] = h
print('figures injected into', len(FIG), 'lessons,', sum(len(v) for v in FIG.values()), 'figures')
curr = json.load(open(ROOT + '/curriculum.json'))
ids = {t['id'] for d in curr for t in d['topics']}
bad = [k for k in allL if k not in ids]
assert not bad, bad
by = {}
for k, v in allL.items():
    by.setdefault(k.split('-')[0], {})[k] = v
for d, v in by.items():
    json.dump(v, open(f'{ROOT}/lessons/{d}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
order = [t['id'] for d in curr for t in d['topics']]
json.dump([i for i in order if i in allL], open(ROOT + '/lessons/index.json', 'w'))
print('lessons:', len(allL), {d: len(v) for d, v in sorted(by.items(), key=lambda x: int(x[0][1:]))})
# sanity: no raw '<' that isn't a tag
for k, v in allL.items():
    for m in re.finditer(r'<(?![/a-zA-Z!])', v['html']):
        raise SystemExit(f'raw < in {k}: {v["html"][m.start()-30:m.start()+30]}')
import subprocess
r = subprocess.run(['node', ROOT + '/tools/chk.js', ROOT + '/lessons'], capture_output=True, text=True)
print(r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-300:])
for k, v in allL.items():
    t = re.sub(r'<pre>.*?</pre>|<code>.*?</code>', ' ', v['html'], flags=re.S).replace('$$', '')
    for blk in re.split(r'</p>|</li>|</td>|</summary>|</h3>', t):
        if blk.count('$') % 2:
            print('UNBALANCED $', k, re.sub('<[^>]+>', '', blk)[:120])
