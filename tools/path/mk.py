import json
R=lambda d,a,b:[f'd{d}-{i}' for i in range(a,b+1)]
ST=[
 ('Foundations of maths and scientific thinking','First',['d0-1','d0-2']+R(1,1,7)+['d1-9','d11-1','d11-2','d11-3']),
 ('Programming and discrete maths','First',['d6-6','d6-7','d12-1','d6-1','d6-2','d6-3','d6-4','d12-12','d6-18','d1-29','d1-30','d1-31','d6-10','d6-11']),
 ('Calculus and linear algebra','Early',['d1-8']+R(1,10,13)+R(1,18,21)+R(1,14,17)+['d1-32']),
 ('Classical physics','Early',R(2,1,11)+R(2,13,18)),
 ('General and organic chemistry','Early',R(3,1,16)),
 ('Probability, statistics and scientific computing','Intermediate',R(1,23,28)+['d1-37','d1-34','d1-35','d12-2','d12-3','d11-14','d12-4','d12-5','d11-4','d2-29','d11-5']),
 ('Cell and molecular biology','Intermediate',['d3-23']+R(4,1,24)),
 ('Software engineering','Intermediate',['d6-5','d6-8','d6-12','d6-13','d6-14','d6-9','d6-15','d12-13','d6-16','d6-17','d6-19','d12-11','d12-15','d6-20','d6-21','d6-22','d6-24','d12-14','d6-23','d6-25','d6-26','d6-27','d6-28','d11-6','d11-10']),
 ('Machine learning and deep learning','Intermediate',['d1-22','d1-36']+R(7,1,12)+['d12-7','d12-6']+R(7,13,19)+['d7-25']),
 ('Advanced physics and chemistry','Advanced',['d1-39','d1-33','d1-38','d1-41','d1-40','d1-43','d2-12']+R(2,19,28)+['d2-30','d3-17']+R(3,18,22)+R(3,25,28)),
 ('The human body and medicine','Advanced',R(4,25,31)+['d4-33','d4-39','d4-40']+R(5,1,8)+['d3-24']+R(5,9,25)+['d11-11','d11-13']),
 ('Bioinformatics and computational biology','Advanced',['d4-32']+R(4,34,38)+['d11-7','d12-20','d8-1','d8-2','d12-8']+R(8,3,8)+['d12-10','d8-9','d8-10','d12-9']+R(8,11,29)),
 ('Engineering: mechanics, electronics and control','Advanced',R(9,1,29)+['d12-16','d12-17','d12-18','d12-19']),
 ('Frontier AI','Advanced',['d1-42']+R(7,20,24)+R(7,26,30)+['d12-21','d12-22']),
 ('Interdisciplinary frontiers','Long-term',R(10,1,25)),
 ('Research practice and your own project','Long-term',['d11-8','d11-9','d11-12','d11-15','d11-16','d11-17','d11-18','d11-19']),
]
c=json.load(open('/home/claude/site/curriculum.json'))
allids=[t['id'] for d in c for t in d['topics']]
order=[i for _,_,s in ST for i in s]
import collections
dup=[k for k,v in collections.Counter(order).items() if v>1]
miss=[i for i in allids if i not in order]; extra=[i for i in order if i not in allids]
print('total',len(order),'dup',dup,'miss',miss,'extra',extra)
L={}
for f in __import__('glob').glob('/home/claude/site/lessons/d*.json'): L.update(json.load(open(f)))
pos={i:k for k,i in enumerate(order)}
bad=[(i,p) for i in order if i in L for p in L[i]['pre'] if p in pos and pos[p]>pos[i]]
print('prereq violations',len(bad)); 
for i,p in bad: print(' ',i,'needs',p)
json.dump([{'name':n,'when':w,'ids':s} for n,w,s in ST],open('/home/claude/path/path.json','w'))
