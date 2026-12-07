import json,re,sys,subprocess
R='/Users/wissamabas/Projects/scientist-engineer-curriculum'
old={}
for i in sys.argv[1:]:
    d=i.split('-')[0]
    if d not in old:
        try: old[d]=json.loads(subprocess.run(['git','-C',R,'show',f'HEAD:lessons/{d}.json'],capture_output=True,text=True).stdout)
        except Exception: old[d]={}
    L=json.load(open(f'{R}/lessons/{d}.json'))[i]; o=old[d].get(i,{'html':''})
    h=L['html']; z=lambda x:(sorted(re.findall(r'data-viz="(\w+)"',x)),x.count('<figure'))
    print(i,L['tier'],L['pre'],'min',L['min'],'viz/fig',z(h),'OLD',z(o['html']),'ok' if z(h)==z(o['html']) else 'MISMATCH','probs',h.count('class="prob"'))
