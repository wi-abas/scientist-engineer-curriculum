import json,re,sys
R='/Users/wissamabas/Projects/scientist-engineer-curriculum'
c=json.load(open(R+'/curriculum.json'));T={t['id']:t['t'] for d in c for t in d['topics']}
for i in sys.argv[1:]:
    L=json.load(open(f"{R}/lessons/{i.split('-')[0]}.json"))[i]
    h=re.sub(r'<figure.*?<figcaption>(.*?)</figcaption></figure>',r'[FIGURE: \1]',L['html'],flags=re.S)
    print(f"##### {i} | {T[i]} | {L['tier']} | pre={L['pre']} | {L['min']}min")
    print(h)
