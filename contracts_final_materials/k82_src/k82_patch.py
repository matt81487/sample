import re
def _ok(c,o): return min(map(len,o))<=len(c)<=max(map(len,o))
T={
"Foreseeability":["Vega cannot recover the lost profits, because FedEx had no reason to foresee them at the time it made the contract.","Vega cannot recover the lost profits, because FedEx had no reason to foresee them at the time that it contracted."],
"Specific performance of personal":["The court will not order Vera to perform, since personal services are not compelled; the Orchestra is limited to damages.","The court will not order Vera to perform, because personal services are not specifically enforced; damages are the remedy."],
"Anticipatory repudiation: a conditional":["Foster prevails, because Elena's statement is a repudiation even though the concession sought is only one day.","Foster prevails, because Elena's statement is a repudiation, though the concession sought is only a one-day delay."],
"Attorney's fees":["The judge may award Broke its fees for the bad-faith conduct, because the American rule has an exception for bad-faith litigation.","The judge may award Broke its fees, because the American rule has a recognized exception for bad-faith litigation conduct."],
"Modification":["Granger prevails, because a fair and equitable modification binds without new consideration given unanticipated circumstances.","Granger prevails, because a modification that is fair given unanticipated circumstances binds without new consideration."],
"Impracticability":["Bremer prevails, because even a large increase in cost does not make performance impracticable when goods remain available.","Bremer prevails, because a large increase in cost alone does not make performance impracticable while the goods are available."],
"Frustration":["Skyline prevails, because the ban frustrated the lease's principal purpose without its fault, and was a basic assumption.","Skyline prevails, because the ban frustrated the lease's principal purpose without its fault, a basic assumption of the lease."],
"Willful abandonment":["Raymond cannot recover the balance, because deliberate abandonment defeats substantial performance; he may seek restitution.","Raymond cannot recover the balance, because willful abandonment defeats substantial performance; he may seek restitution."],
"Assignment or revocable":["Dr. Perry prevails, because the document was an assignment Dina could not revoke after Perry performed, and Hale had notice.","Dr. Perry prevails, because the document was an assignment that Dina could not revoke once Perry performed; Hale had notice."],
"Intended beneficiary":["Rosa and Jed may enforce it as intended beneficiaries, even though the bank mainly sought to protect its own loan.","Rosa and Jed may enforce it as intended beneficiaries, though the bank mainly sought to protect its own loan."],
"Beneficiary takes":["No, because her rights are subject to Dan's right to rescind for Rob's fraud, which Dan promptly exercised.","No, because Eva's rights are subject to Dan's right to rescind for Rob's fraud, and Dan exercised it."],
"Assignment of an accrued":["Yes, because the assignment transfers an accrued damages claim, which does not burden Shea more.","Yes, because the assignment transfers an accrued damages claim and does not burden Shea more."],
"Condition analysis":["Reyes, because his repair duty carried an implied condition of timely notice, which Paula did not give.","Reyes, because his duty to repair carried an implied condition of timely notice, which Paula did not give."],
"Specific performance despite":["The court may order specific performance, because the essential terms are certain and damages are inadequate for a unique site.","The court may order specific performance, because essential terms are certain and damages are inadequate for a unique site."],
"Parol evidence":["Gil prevails, because the parol evidence rule does not bar proof of a later oral agreement made after the writing.","Gil prevails, because the parol evidence rule does not bar proof of an oral agreement made after the writing was signed."],
}
X={"Willful abandonment":" Lisa has made every payment on time, and Raymond gave her no notice before he left the site."}
for q in KM:
    for k,v in T.items():
        if q['topic'].startswith(k) and not q['choices'][0].startswith('$'):
            for cand in v:
                if _ok(cand,q['choices'][1:]): q['choices'][0]=cand; break
            else: print('NOFIT2',k,[len(x) for x in q['choices'][1:]],[len(x) for x in v])
            break
    for k,v in X.items():
        if q['topic'].startswith(k) and v not in q['stem']:
            st=q['stem']; m=list(re.finditer(r"(Which answer|Which amount|Who likely)",st))[-1]
            q['stem']=st[:m.start()].rstrip()+v+" "+st[m.start():]
