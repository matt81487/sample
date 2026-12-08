import json,re,random
exec(open('cp1_facts.py').read());exec(open('cp1_q_blocks.py').read());exec(open('cp1_q_short.py').read())
L='ABCDE'
cnt={x:0 for x in L}
for q in QS:
    if q['kind']=='fix': cnt[L[q['L']]]+=1
rnd=random.Random(1105)
flex=[q for q in QS if q['kind']=='flex']
# balanced letters for flex: target 12 each overall
pool=[]
for x in L: pool+= [x]*max(0,12-cnt[x])
while len(pool)<len(flex): pool.append(rnd.choice(L))
rnd.shuffle(pool)
exec(open('cp1_tails.py').read())
for q in QS:
    if q['kind']=='flex' and q['t'] in T:
        for i,t in T[q['t']].items():
            q['w'][i]=q['w'][i].rstrip('.')+t+'.'
out=[];tell=[]
for q,pl in zip(flex,pool): q['pl']=pl
for q in QS:
    if q['kind']=='flex':
        w=q['w'][:]; rnd.shuffle(w)
        i=L.index(q['pl']); ch=w[:i]+[q['c']]+w[i:]
        ans=i
    else:
        ch=q['ch'][:]; ans=q['L']
    e=re.sub(r'^Answer: [A-E@]',lambda m:'Answer: '+L[ans],q['e'])
    stem=(q['f']+"\n\n"+q['q']) if q['f'] else q['q']
    # strip "The following..." wording kept for blocks
    if not q['f']: pass
    lens=[len(c) for c in ch]
    others=[l for j,l in enumerate(lens) if j!=ans]
    if ch[ans].startswith(('Answers','All of','None of')) is False and lens[ans]>max(others)*1.0 and lens[ans]-max(others)>25: tell.append((q['t'],lens[ans],max(others)))
    out.append(dict(topic=q['t'],difficulty='hard',stem=stem,choices=ch,answer=ans,explanation=e,breakdown=None))
print(len(out),{x:sum(1 for o in out if L[o['answer']]==x) for x in L})
print('TELL',tell)
json.dump(out,open('cpf1.json','w'),ensure_ascii=False)
