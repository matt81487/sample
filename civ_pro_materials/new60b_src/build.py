import random,json
exec(open('fix.py').read())
def ren2(old,new):
    for q in Q:
        for k in ('q','right','why','facts'): q[k]=q[k].replace(old,new)
        q['wrongs']=[w.replace(old,new) for w in q['wrongs']]
ren2("Bell & Crane","Marlow & Finch");ren2("Quillon","Fairhaven")
try: exec(open('patch.py').read())
except FileNotFoundError: R={};W={}
order=[q for q in Q if q['grp']=='S']+[q for q in Q if q['grp']=='A']+[q for q in Q if q['grp']=='B']
for i,q in enumerate(order):
    if (i+1) in R: q['right']=R[i+1]
    if (i+1) in W: q['wrongs']=W[i+1]
random.seed(23)
pool=[0,1,2,3,4]*12;random.shuffle(pool)
L='ABCDE';out=[];gaps=[]
for i,q in enumerate(order):
    t=pool[i];w=q['wrongs'][:];random.shuffle(w)
    ch=w[:t]+[q['right']]+w[t:]
    gaps.append((i+1,len(q['right'])-max(len(x) for x in q['wrongs'])))
    if q['grp']=='S': stem=q['q'];lab=''
    else:
        qn=(i-46)%7+1;stem=f"Fact pattern for questions 1-7 of this pattern (repeated in each question).\n\n{q['facts']}\n\nQuestion {qn}: {q['q']}";lab=f"Long pattern {'1 (drone)' if q['grp']=='A' else '2 (escrow)'}, Q{qn} · "
    out.append(dict(topic=f"11-{i+1} · {lab}{q['sub']}",difficulty='hard',stem=stem,choices=ch,answer=t,explanation=f"Answer: {L[t]}\n\n{q['why']}",breakdown=None))
print([g for g in gaps if g[1]>30])
json.dump(out,open('k11.json','w'),ensure_ascii=False)
json.dump([dict(n=i+1,t=q['t'],sub=q['sub'],right=q['right'],wrongs=q['wrongs']) for i,q in enumerate(order)],open('order.json','w'),ensure_ascii=False)
from collections import Counter;print(Counter(L[o['answer']] for o in out),len(out))
