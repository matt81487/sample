import json,re,random,sys
def build(files,out,seed):
    g={}
    for f in files: exec(open(f).read(),g)
    QS=g['QS']; L='ABCDE'; cnt={x:0 for x in L}
    for q in QS:
        if q['kind']=='fix': cnt[L[q['L']]]+=1
    rnd=random.Random(seed); res=[]; tell=[]
    for q in QS:
        if q['kind']=='flex':
            m=min(cnt.values()); q['pl']=rnd.choice([x for x in L if cnt[x]==m]); cnt[q['pl']]+=1
    for q in QS:
        if q['kind']=='flex':
            w=q['w'][:]; rnd.shuffle(w); i=L.index(q['pl']); ch=w[:i]+[q['c']]+w[i:]; ans=i
        else: ch=q['ch'][:]; ans=q['L']
        e=re.sub(r'^Answer: [A-E@]',lambda m:'Answer: '+L[ans],q['e'])
        stem=(q['f']+"\n\n"+q['q']) if q['f'] else q['q']
        lens=[len(c) for c in ch]; oth=[l for j,l in enumerate(lens) if j!=ans]
        if not ch[ans].startswith(('Answers','All of','None of')) and lens[ans]-max(oth)>35: tell.append((q['t'][:12],lens[ans],max(oth)))
        res.append(dict(topic=q['t'],difficulty='hard',stem=stem,choices=ch,answer=ans,explanation=e,breakdown=None))
    json.dump(res,open(out,'w'),ensure_ascii=False)
    print(out,len(res),{x:sum(1 for o in res if L[o['answer']]==x) for x in L},'TELL',len(tell))
    for t in tell: print(' ',t)
    return res
if __name__=='__main__':
    r=build(['cp5_a.py','cp5_b.py','cp5_c.py','cp5_d.py'],'cpf5.json',5501)
    r2=build(['cp6_long.py'],'cpf6.json',6602)
    for name,x in (('L1',r2[0]),('L2',r2[7])):
        print(name,len(x['stem'].split('\n\n')[1:-1] and ' '.join(x['stem'].split('\n\n')[:-1]).split()),'words in facts')
    import statistics as s
    print('avg stem words CP5',round(s.mean(len(o['stem'].split()) for o in r)),'avg choice words',round(s.mean(len(c.split()) for o in r for c in o['choices'])))
