import json,re,random
g={}
for f in ('cp4_a.py','cp4_b.py','cp4_c.py','cp4_d.py'): exec(open(f).read(),g)
QS=g['QS']; print(len(QS))
L='ABCDE'; cnt={x:0 for x in L}
for q in QS:
    if q['kind']=='fix': cnt[L[q['L']]]+=1
CORR={
'4-5 ':"Yes. Luca is a Minnesota citizen, Mattias is a foreign citizen, and the amount exceeds $75,000.",
'4-8 ':"No. Neither plaintiff's claim exceeds $75,000, and separate plaintiffs cannot add their claims.",
'4-9 ':"It may decline supplemental jurisdiction over the state claim, because that jurisdiction is discretionary.",
'4-10':"No. Ben pleads only a state contract claim, and a federal defense does not create federal question jurisdiction.",
'4-13':"General jurisdiction is harder to prove. Wyoming sales support availment for the Wyoming claim, not general jurisdiction over Idaho's claim.",
'4-17':"It can support interest and availment, but it does not alone create jurisdiction over an unrelated claim.",
'4-19':"The modern test looks to the defendant's forum connections and fairness; the old test looked to presence at service.",
'4-21':"Reasonable notice for each defendant, which may differ: mail for Jed, and publication may suffice for Kay.",
'4-24':"The court must analyze each defendant separately; it may have jurisdiction over Dan but not Eve.",
'4-27':"She may be a required party under Rule 19 if the case cannot fairly proceed without her; not under Rule 20.",
'4-29':"The plaintiff's debt to the defendant, which is a counterclaim.",
'4-33':"A federal court can transfer to another federal district, but a state court can only dismiss, and the plaintiff refiles.",
'4-38':"Yes. The claim is in federal court through diversity, so Erie applies and state substantive law governs.",
'4-44':"No. Dara and Fenway are both Wisconsin citizens, and §1367(b) bars her claim against a Rule 14 party.",
'4-46':"Yes. Warmly availed itself of Florida by advertising and shipping there, and the claim relates to that sale.",
'4-50':"No. A federal court cannot transfer abroad; it can only dismiss, and the plaintiff refiles.",
'4-51':"No. She may sue wherever personal jurisdiction, subject matter jurisdiction and venue are proper.",
'4-52':"General jurisdiction only in Ohio, but specific jurisdiction in each state where a crash occurred.",
'4-53':"It can dismiss, such as for forum non conveniens, and Mara refiles in Oklahoma; it cannot transfer.",
'4-59':"No. Notice is separate from personal jurisdiction, and it must be reasonably calculated to reach him.",
}
for q in QS:
    if q['kind']=='flex':
        for k,v in CORR.items():
            if q['t'].startswith(k): q['c']=v
rnd=random.Random(4407); res=[];tell=[]
for q in QS:
    if q['kind']=='flex':
        m=min(cnt.values()); pl=rnd.choice([x for x in L if cnt[x]==m]); cnt[pl]+=1; q['pl']=pl
for q in QS:
    if q['kind']=='flex':
        w=q['w'][:]; rnd.shuffle(w); i=L.index(q['pl']); ch=w[:i]+[q['c']]+w[i:]; ans=i
    else: ch=q['ch'][:]; ans=q['L']
    e=re.sub(r'^Answer: [A-E@]',lambda m:'Answer: '+L[ans],q['e'])
    stem=(q['f']+"\n\n"+q['q']) if q['f'] else q['q']
    lens=[len(c) for c in ch]; oth=[l for j,l in enumerate(lens) if j!=ans]
    if not ch[ans].startswith(('Answers','All of','None of')) and lens[ans]-max(oth)>25: tell.append((q['t'],lens[ans],max(oth),ch[ans][:40]))
    res.append(dict(topic=q['t'],difficulty='hard',stem=stem,choices=ch,answer=ans,explanation=e,breakdown=None))
json.dump(res,open('cpf4.json','w'),ensure_ascii=False)
print({x:sum(1 for o in res if L[o['answer']]==x) for x in L})
for t in tell: print('TELL',t)
