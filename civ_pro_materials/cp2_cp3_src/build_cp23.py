import json,re,random,sys
def build(srcfile,out,seed,tails=None,corr=None):
    ns={}
    exec(open('cp1_facts.py').read(),ns) if False else None
    g={}
    for f in ('cp3_long.py',): exec(open(f).read(),g)
    g2=dict(g); exec(open(srcfile).read(),g2); QS=g2['QS']
    for q in QS:
        if corr and q['t'] in corr and q['kind']=='flex': q['c']=corr[q['t']]
    L='ABCDE'; cnt={x:0 for x in L}
    for q in QS:
        if q['kind']=='fix': cnt[L[q['L']]]+=1
    rnd=random.Random(seed); flex=[q for q in QS if q['kind']=='flex']
    for q in flex:
        m=min(cnt.values()); c=[x for x in L if cnt[x]==m]; pl=rnd.choice(c); cnt[pl]+=1; q['pl']=pl
    for q in QS:
        if q['kind']=='flex' and tails and q['t'] in tails:
            for i,t in tails[q['t']].items():
                if not re.search(r'\b(because|since)\b',q['w'][i]): q['w'][i]=q['w'][i].rstrip('.')+t+'.'
    res=[];tell=[]
    for q in QS:
        if q['kind']=='flex':
            w=q['w'][:]; rnd.shuffle(w); i=L.index(q['pl']); ch=w[:i]+[q['c']]+w[i:]; ans=i
        else: ch=q['ch'][:]; ans=q['L']
        e=re.sub(r'^Answer: [A-E@]',lambda m:'Answer: '+L[ans],q['e'])
        stem=(q['f']+"\n\n"+q['q']) if q['f'] else q['q']
        lens=[len(c) for j,c in enumerate(ch)]
        oth=[l for j,l in enumerate(lens) if j!=ans]
        if not ch[ans].startswith(('Answers','All of','None of')) and lens[ans]-max(oth)>25: tell.append((q['t'],lens[ans],max(oth)))
        res.append(dict(topic=q['t'],difficulty='hard',stem=stem,choices=ch,answer=ans,explanation=e,breakdown=None))
    json.dump(res,open(out,'w'),ensure_ascii=False)
    print(out,len(res),{x:sum(1 for o in res if L[o['answer']]==x) for x in L}); print('TELL',tell)
exec(open('cp23_corr.py').read())
build('cp2_short.py','cpf2.json',2201,None,C)
build('cp3_q.py','cpf3.json',2202,None,C3)
