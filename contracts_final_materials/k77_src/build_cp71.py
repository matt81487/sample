import sys,json,random,re
from collections import Counter
exec(open('cp71_helpers.py').read())
for f in ["cp71a","cp71b","cp71c","cp71d"]: exec(open(f+'.py').read())
L=assemble()
print(len(L), sum(q['fixed'] for q in L),'fixed')
import os
if os.path.exists('cp71_patch.py'): exec(open('cp71_patch.py').read())
n=len(L)
cnt=Counter(q['answer'] for q in L if q['fixed'])
free=[i for i,q in enumerate(L) if not q['fixed']]
per=n//5
pool=[]
for j in range(5): pool+= [j]*max(0,per-cnt[j])
while len(pool)<len(free): pool.append(random.Random(1).randrange(5))
pool=pool[:len(free)]
rnd=random.Random(7171)
for _ in range(100000):
    rnd.shuffle(pool)
    seq=[None]*n
    for i,j in zip(free,pool): seq[i]=j
    for i,q in enumerate(L):
        if q['fixed']: seq[i]=q['answer']
    if all(not(seq[i]==seq[i+1]==seq[i+2]) for i in range(n-2)): break
else: raise SystemExit('no seq')
for i in free:
    q=L[i]; j=seq[i]; c=q['choices']; a=q['answer']
    c[a],c[j]=c[j],c[a]
    q['explanation']=q['explanation'].replace("Answer: A","Answer: "+"ABCDE"[j],1); q['answer']=j
print(sorted(Counter("ABCDE"[q['answer']] for q in L).items()))
for i,q in enumerate(L,1):
    c=q['choices'];a=q['answer'];kk=len(c[a]);o=[len(x) for jx,x in enumerate(c) if jx!=a]
    if not q['fixed'] and not(min(o)<=kk<=max(o)): print('TELL',i,kk,o)
    if len(q['stem'].split())<45: print('SHORT',i,len(q['stem'].split()))
json.dump(L,open('cpf71.json','w'),ensure_ascii=False)
