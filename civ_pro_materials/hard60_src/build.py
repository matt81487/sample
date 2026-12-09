import random,json
for f in ('p1','p2','p3','p4','p5','p6','p7'): exec(open(f+'.py').read())
PAD={
'T1':"Corliss's owner says the mechanic who did the work, Tull, was paid by the job and kept his own tools, and that Corliss sent the repair order to Delia by email twice during the job. Delia's invoice shows a Michigan return address for deliveries of parts, but the parts were purchased in Ohio. Corliss's website lists Michigan among the states it serves. The boat has not been used since the engine failed, and Delia has moved it to a storage yard near her home. In answering, Corliss denies that it did any work in Michigan and says that Tull was an independent contractor.",
'T2':"Both Amara and Quentin say that their memberships were purchased online and activated at the club's front desk. Peachtree's owner closed the club after the lease ended and says that the club's property manager told members about the closure by email two weeks in advance. Neither plaintiff has received a refund. The federal statute that Quentin cites protects consumers against deceptive membership practices, and Quentin alleges that Peachtree advertised 'lifetime' memberships while planning to close the club. Corbin Holdings says that it simply terminated the lease for nonpayment and had nothing to do with the memberships.",
'T3':"The deed for the Utah parcel was recorded in 2009 and names Orrin and Maeve as joint owners with right of survivorship. Tess has already paid a $40,000 deposit to a title company, which is holding it in escrow. Orrin says he agreed to sell because he needs money to pay medical bills. Maeve lives in Denver, and she has never used the parcel except to visit it once a year. A local appraiser values the parcel at $510,000, and Tess says she will accept a deed from Orrin alone for the price she negotiated. Davis Rowe is a Utah lender with a $200,000 mortgage on the parcel, recorded in 2015.",
'T4':"The charter contract that Hollis signed has a clause saying that Michigan law governs any dispute. Hollis bought the trip online while at home in Illinois, and he paid $1,200 by credit card. Northern Reach's captain says that the weather was clear, and that the hull gave way without warning at the dock-side repair seam. Dunmore's repair records, kept in Green Bay, Wisconsin, show that the hull repair was inspected the day before the trip. Hollis spent six weeks in a Wisconsin hospital and now receives treatment in Chicago. The boat's Canadian builder, Tarn Shipbuilders, has a plant in Thunder Bay, Ontario, and does no business in the United States.",
'T5':"Roland's will, if there was one, was never found. Keystone's account records show that Roland opened the account in 2009 and named Abigail as the payable-on-death beneficiary in 2015. The letter that Barnaby relies on is dated 2016 and says, 'I want Barnaby to have my savings,' but Keystone never received a change-of-beneficiary form. Abigail lives in Newark, New Jersey, and Barnaby lives in Pittsburgh, Pennsylvania. Keystone has a branch only in Philadelphia and has no connection to either claimant other than the account. Keystone says that it does not want to take any side in the dispute and has not been sued by either claimant yet.",
'T6':"The collision happened at an intersection in Lincoln, Nebraska, when Plains Freight's driver ran a red light. The truck's black-box data show that the truck was going 52 miles per hour in a 35 zone. Gwen was a passenger in her sister's car, and her sister, a Nebraska citizen, has not been sued. Gwen's medical expenses have been about $90,000, and she was out of work for six months. Plains Freight's records show that its drivers are required to take a defensive-driving course each year, and the driver in this crash had skipped the course twice. Gwen's lawyer waited to file until Gwen finished treatment.",
}
T=lambda g:[q for q in Q if q['grp']==g]
order=T('S')
for g in ('T1','T2','T3','T4','T5','T6','A','B','C'): order+=T(g)
exec(open('patch.py').read())
for n,v in R.items(): order[n-1]['right']=v
random.seed(61)
pool=[0,1,2,3,4]*12;random.shuffle(pool)
L='ABCDE';out=[];gaps=[]
ranges={'T1':'1-2','T2':'1-2','T3':'1-2','T4':'1-2','T5':'1-2','T6':'1-2'}
names={'A':'1 (bicycle, Marta)','B':'2 (biopsy, Daniela)','C':'3 (distributor, Imani)'}
cnt={}
for i,q in enumerate(order):
    t=pool[i];w=q['wrongs'][:];random.shuffle(w)
    ch=w[:t]+[q['right']]+w[t:]
    gaps.append((i+1,len(q['right'])-max(len(x) for x in q['wrongs'])))
    g=q['grp'];cnt[g]=cnt.get(g,0)+1;k=cnt[g]
    if g=='S': stem=q['facts']+"\n\n"+q['q'];lab=''
    elif g in PAD or g.startswith('T'):
        facts=q['facts']+"\n\n"+PAD[g]
        stem=f"Fact pattern for questions 1-2 of this pair (repeated in each question).\n\n{facts}\n\nQuestion {k}: {q['q']}";lab=f"Paired pattern {g[1]}, Q{k} · "
    else:
        n=7 if g in 'AB' else 6
        stem=f"Fact pattern for questions 1-{n} of this pattern (repeated in each question).\n\n{q['facts']}\n\nQuestion {k}: {q['q']}";lab=f"Long pattern {names[g]}, Q{k} · "
    out.append(dict(topic=f"12-{i+1} · {lab}{q['t']} · {q['sub']}",difficulty='hard',stem=stem,choices=ch,answer=t,explanation=f"Answer: {L[t]}\n\n{q['why']}",breakdown=None))
print('gaps>25:',[g for g in gaps if g[1]>25])
json.dump(out,open('k12.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(L[o['answer']] for o in out),len(out))
wc=[len(o['stem'].split()) for o in out];print('stem words S',sum(wc[:28])/28,'T',sum(wc[28:40])/12,'P',sum(wc[40:])/20)
