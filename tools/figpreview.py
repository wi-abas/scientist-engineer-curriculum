"""Render a lesson's figures to PNG so they can be looked at.
usage: python3 tools/figpreview.py <lesson-id> [outdir]   -> writes <outdir>/<id>_<n>.png
Uses macOS qlmanage (Quick Look) to rasterise standalone SVGs with the site's light-theme colours."""
import sys, os, re, glob, importlib.util, subprocess, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + '/tools/figs')
lid = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else tempfile.mkdtemp()
os.makedirs(out, exist_ok=True)
d = lid.split('-')[0]
spec = importlib.util.spec_from_file_location('f', f'{ROOT}/tools/figs/f_{d}.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
figs = m.F.get(lid, []); figs = figs if isinstance(figs, list) else [figs]
css = open(ROOT + '/index.html').read()
rules = ''.join(re.findall(r'\.dg [^{]*\{[^}]*\}', css)).replace('.dg ', '')
V = {'--card': '#ffffff', '--bg': '#fafaf7', '--line': '#d8d6cf', '--ink': '#1f1f1c', '--muted': '#6b6a64',
     '--accent': '#2a6fdb', '--accent-soft': '#dfe9fb', '--warn': '#c2492b', '--f-ui': 'Helvetica, Arial, sans-serif'}
for k, v in V.items(): rules = rules.replace(f'var({k})', v)
for i, f in enumerate(figs, 1):
    svg = re.search(r'<svg viewBox="0 0 ([\d.]+) ([\d.]+)"(.*?)</svg>', f, re.S)
    W, H = float(svg.group(1)), float(svg.group(2))
    cap = re.search(r'<figcaption>(.*?)</figcaption>', f, re.S).group(1)
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 {W + 20} {H + 20}" width="{(W + 20) * 2}" height="{(H + 20) * 2}">'
         f'<style>text{{font-family:Helvetica,Arial,sans-serif}} {rules}</style><rect x="-10" y="-10" width="{W + 20}" height="{H + 20}" fill="#fff"/>'
         f'<g{svg.group(3)}</g></svg>')
    p = f'{out}/{lid}_{i}.svg'; open(p, 'w').write(s)
    subprocess.run(['qlmanage', '-t', '-s', str(int((W + 20) * 2)), '-o', out, p], capture_output=True)
    os.replace(p + '.png', f'{out}/{lid}_{i}.png') if os.path.exists(p + '.png') else None
    print(f'{out}/{lid}_{i}.png', '| caption:', cap[:110])
