import re, json
lines=[l.strip() for l in open('/mnt/user-data/uploads/2959bf61-attachment.txt',encoding='utf-8')]
# lines have "N\t" prefix? check
out=[]
cur=None
roman=re.compile(r'^(I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII)\. (.+?)(\d+)/(\d+) completed')
start=False
for l in lines:
    l=re.sub(r'^\d+\t','',l)
    l=l.strip()
    if not l: continue
    m=roman.match(l)
    if m:
        cur={'num':m.group(1),'name':m.group(2),'expected':int(m.group(4)),'topics':[]}
        out.append(cur); continue
    if cur is None: continue
    if l=='Collapse': continue
    if l.startswith('Progress is maintained'): cur=None; continue
    cur['topics'].append(l)
tot=0
for i,d in enumerate(out):
    d['id']='d%d'%(i+1)
    print(d['num'],d['name'],len(d['topics']),d['expected'])
    tot+=len(d['topics'])
print(tot)
json.dump(out,open('/home/claude/curr.json','w'))
