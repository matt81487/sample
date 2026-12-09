import random,json
for f in ('d1','d2','d3','d4'): exec(open(f+'.py').read())
PAD={
'A':"Walt's contract with Alder Ridge was a fixed-price agreement signed in Dayton, and he paid in three installments. Alder Ridge's own project manager visited the site weekly. The shingle order form, which Alder Ridge sent to Gannet's Louisville office by email, lists the delivery address as Alder Ridge's yard in Fort Wayne. Gannet's brochure, which was mailed to Ohio builders, describes its shingles as 'engineered for the Great Lakes climate.' Tallis's roofers say that they followed Alder Ridge's written installation instructions, and that the shingles arrived with their wrappers already torn. An independent engineer's report assigns about half of the leak damage to the shingles and half to the installation.",
'B':"The accident report says the highway was iced over and that the bus's tires were within legal tread depth. Midland's drivers are hired in Milwaukee and paid there, and Rowan's route that day was assigned by a Midland dispatcher in Milwaukee. Chidi's seat was in the middle of the bus, and he had not buckled his seatbelt because the bus had none. Midland's lawyer says the company keeps no property in Illinois beyond leased terminal space and has never been sued there before. Midland's Illinois ticket sales are about eight percent of its total revenue, and its Chicago terminal has four employees. After the crash, Chidi was treated at a hospital in Racine and then transferred to a hospital in Evanston, and his doctors there estimate that he will need a year of therapy.",
'T1':"Corwin's dealership has been a Delmar customer once before, in 2021, when he bought a baler at one of Delmar's Missouri auctions in person. The combine was described in Delmar's online listing as 'field-ready, recent engine overhaul.' Delmar's records show that the overhaul was never done. Bram Delmar personally wrote the listing and answered Corwin's questions by phone from Springfield. The sale was closed by wire transfer, and the combine was delivered to Wichita by a trucker Corwin hired.",
'T2':"Both complaints were served on Brightwater's registered agent in Miami. Brightwater's lawyers say that the ship's deck was inspected the morning of Theodora's fall, and that a warning sign was posted. Theodora says that the sign was behind a stack of chairs. The cruise departed from Miami and returned there a week later, and Theodora and Rufus bought their tickets online from their home in Tampa. Anders, the captain, has never lived in the United States and was served while the ship was docked in Miami.",
'T3':"Henrik and Astrid have owned the cabin since 2010, and they both have used it every summer. Ingrid says that Henrik showed her the cabin and described himself as the owner, and that Astrid was present at the showing but said nothing. Ingrid paid a $30,000 deposit by check made out to Henrik. A local real estate agent prepared the purchase agreement, which has only Henrik's signature on the seller's line and a blank line for Astrid. Wisconsin law does not require both spouses to sign a contract to sell jointly held property, but a deed would need both signatures.",
'T4':"The Texas court that entered the judgment against Reuben was in Harris County. Pinnacle says that it mailed the summons by certified mail to Reuben's New Mexico address and that the green card was signed by someone in Reuben's household. Reuben says that he never received any papers. The Texas parcel is worth about $4,000 and is in an area with no roads. In the separate suit against Rafael, Pinnacle's lawyer says that the only address he had was a post office box that had been closed, and that the voter rolls listed only an old apartment.",
'T5':"Greer bought the home in 2019 and renovated it before selling. Delphine bought the home for $620,000 in 2023. The sale contract between Greer and Delphine says that Greer made no warranties about the home's windows, but that Greer would honor any manufacturer's warranty. Nolan's contract with Greer includes a clause promising to defend and indemnify Greer against claims about Nolan's work. Alpine's windows came with a ten-year warranty, which Alpine says does not cover water damage caused by installation errors.",
'T6':"Callum's binding was less than a year old, and Callum had it adjusted at a Colorado ski shop before the trip. Summit Gear's records show that the binding's design was approved in Utah and the unit was manufactured in Salt Lake City. The accident occurred at a ski resort near Jackson, Wyoming, where Callum was on a family vacation. Callum's medical care was in Wyoming at first and then in Denver, and he has now returned to work. Summit Gear's lawyer practices in Salt Lake City and says that its witnesses and engineers are in Utah.",
}
T=lambda g:[q for q in Q if q['grp']==g]
order=T('S')
for g in ('T1','T2','T3','T4','T5','T6','A','B'): order+=T(g)
def trim(q):
    r=q['right'];mw=max(len(x) for x in q['wrongs'])
    if len(r)-mw<=25: return
    cuts=[m.start() for m in re.finditer(r'[,;] ',r)]
    best=None
    for c in cuts:
        cand=r[:c].rstrip(',;')+'.'
        if len(cand)>=70 and len(cand)-mw<=25: best=cand
    if best is None:
        # take shortest acceptable prefix not under 70 chars
        for c in cuts:
            cand=r[:c].rstrip(',;')+'.'
            if len(cand)>=60: best=cand;break
    if best: 
        print('TRIM',len(r)-mw,'->',len(best)-mw,'|',best)
        q['right']=best
import re
for q in order: trim(q)
FIX={
"Granted. Walt and Tallis are both Ohio citizens, so there is no diversity.":"Granted. Walt and Tallis are both Ohio citizens, and §1367(b) bars a plaintiff's claim against a Rule 14 party in a diversity-only case.",
"Denied. Gannet purposefully serves the Ohio market through a sales representative, ads, and a distributor.":"Denied. Gannet purposefully serves the Ohio market through a sales representative, ads, and a distributor, and the claim relates to that business.",
"Yes. The claims arise from the same windows and share common questions.":"Yes. The claims arise from the same windows and share common questions, and Delphine is diverse from Alpine with $90,000 at stake.",
"No. Under Shaffer, even jurisdiction based on property requires minimum contacts.":"No. Under Shaffer, even jurisdiction based on property requires minimum contacts, which an unrelated, unvisited parcel does not supply.",
"Denied. Rule 18 allows a plaintiff to join any claim against an opposing party, related or not.":"Denied. Rule 18 lets a plaintiff join any claim against an opposing party, related or not, and one plaintiff may aggregate claims against one defendant.",
"The court should apply the cap. It defines the rights and remedies on the claim.":"The court should apply the cap. It defines the rights and remedies on the claim, and ignoring it would significantly change the outcome compared with state court.",
"Granted as to beneficiaries whose addresses were known. Publication alone was not reasonably calculated to inform them.":"Granted as to beneficiaries whose addresses were known. Publication alone was not reasonably calculated to inform them, and mailed notice was required.",
"Granted. Personal jurisdiction was omitted from Nolan's first Rule 12 motion, so it is waived.":"Granted. Personal jurisdiction was omitted from Nolan's first Rule 12 motion, so it is waived, even though he preserved insufficient service.",
"Denied. Voss's whereabouts could not be found after a diligent search.":"Denied. Voss's whereabouts could not be found after a diligent search, so posting and publication were reasonably calculated to give notice.",
"Remand. Nina and Heights Hardware are both Colorado citizens, so there is no complete diversity.":"Remand. Nina and Heights Hardware are both Colorado citizens, so there is no complete diversity and the case could not have been filed in federal court originally.",
"Denied. The civil-rights claim is a federal question, the defamation claim arises from the same events.":"Denied. The civil-rights claim is a federal question, the defamation claim arises from the same events, and §1367(b) does not apply in a federal-question case.",
"Deny remand. The federal statutory claim gives the case federal question jurisdiction, so the forum-defendant rule.":"Deny remand. The federal statutory claim gives the case federal question jurisdiction, so the forum-defendant rule, which governs only diversity removals, does not bar removal.",
"Denied. Cascade formed a continuing relationship with an Idaho business, visited Idaho, and shipped there monthly.":"Denied. Cascade formed a continuing relationship with an Idaho business, visited Idaho, and shipped there monthly, and the claim arises from that relationship.",
"No. No defendant resides in Illinois and a substantial part of the events occurred in Wisconsin.":"No. No defendant resides in Illinois and a substantial part of the events occurred in Wisconsin, so venue is improper despite personal jurisdiction over Rowan.",
}
for q in order:
    if q['right'] in FIX: q['right']=FIX[q['right']]
FIX2=[
("Remand. Nina and Heights Hardware","Remand. Nina and Heights Hardware are both Colorado citizens, so complete diversity is lacking and removal fails."),
("Denied. Rule 18 lets","Denied. Rule 18 lets a plaintiff join any claim against an opposing party, related or not, and aggregation applies."),
("The court should apply the cap.","The court should apply the cap, because it defines the remedy and ignoring it would change the outcome."),
("Deny remand. The federal statutory claim","Deny remand. The federal claim gives federal question jurisdiction, so the diversity-only forum-defendant rule does not bar removal."),
("Yes. Walt (Ohio) is diverse","Yes. Walt (Ohio) is diverse from Alder Ridge (Delaware and Indiana), and the claim exceeds $75,000, so diversity is complete."),
("No. No defendant resides in Illinois","No. No defendant resides in Illinois and the events occurred in Wisconsin, so venue is improper despite jurisdiction over Rowan."),
("Yes. Rafael lived at","Yes. Rafael lived at a well-known Santa Fe address, so publication in a Texas newspaper was not reasonably calculated to reach him."),
("Colorado's, because after a defendant-requested","Colorado's, because after a defendant-requested transfer the transferee court applies the transferor state's choice-of-law rules."),
]
for q in order:
    for k,v in FIX2:
        if q['right'].startswith(k): q['right']=v
random.seed(77)
pool=[0,1,2,3,4]*12;random.shuffle(pool)
L='ABCDE';out=[];gaps=[]
names={'A':'1 (roof, Walt)','B':'2 (bus crash, Chidi)'}
cnt={}
for i,q in enumerate(order):
    t=pool[i];w=q['wrongs'][:];random.shuffle(w)
    ch=w[:t]+[q['right']]+w[t:]
    gaps.append((i+1,len(q['right'])-max(len(x) for x in q['wrongs'])))
    g=q['grp'];cnt[g]=cnt.get(g,0)+1;k=cnt[g]
    if g=='S': stem=q['facts']+"\n\n"+q['q'];lab=''
    elif g.startswith('T'):
        stem=f"Fact pattern for questions 1-2 of this pair (repeated in each question).\n\n{q['facts']}\n\n{PAD[g]}\n\nQuestion {k}: {q['q']}";lab=f"Paired pattern {g[1]}, Q{k} · "
    else:
        stem=f"Fact pattern for questions 1-7 of this pattern (repeated in each question).\n\n{q['facts']}\n\n{PAD[g]}\n\nQuestion {k}: {q['q']}";lab=f"Long pattern {names[g]}, Q{k} · "
    out.append(dict(topic=f"13-{i+1} · {lab}{q['t']} · {q['sub']}",difficulty='hard',stem=stem,choices=ch,answer=t,explanation=f"Answer: {L[t]}\n\n{q['why']}",breakdown=None))
print(len(out),'gaps out of range:',[(g) for g in gaps if g[1]>25 or g[1]<-30])
json.dump(out,open('k13.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(L[o['answer']] for o in out))
print([len((q['facts']+PAD[q['grp']]).split()) for q in order if q['grp'] in ('A','B')][::7])
