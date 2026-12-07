def _ok(c,o): return min(map(len,o))<=len(c)<=max(map(len,o))
P80={
"Spending after repudiation":["It is not recoverable, because Corbet could have avoided it by stopping, so continuing to build adds unreasonable damages."],
"Intended beneficiary: creditor":["Mill Street may recover, because Tuck's promise would discharge Selma's debt, making it an intended beneficiary.","Mill Street may recover as an intended beneficiary, because Tuck's promise would discharge Selma's debt.","Mill Street may recover as an intended beneficiary, since Tuck's promise discharges Selma's debt."],
"Promisee rescinds":["Emily cannot enforce it, because her right is subject to Daniel's defenses for the promisor's fraud, and he rescinded.","Emily cannot enforce it, because her right is subject to the defenses that the promisor's fraud gave Daniel."],
"Anti-assignment":["Eastbank may collect, because the clause only promises not to assign, so the assignment is effective, though Pike may be liable.","Eastbank may collect, because the clause is only a promise not to assign, so the assignment is effective."],
"Partial assignment":["Ironclad may recover $30,000, because a partial assignment is effective and an obligor paying with notice remains liable.","Ironclad may recover $30,000, because a partial assignment is effective and an obligor who pays with notice stays liable."],
"Assignor's warranties":["Rho may recover from Quinn, because an assignor for value warrants that the assigned right exists and is unimpaired.","Rho may recover from Quinn, because an assignor for value warrants that the right exists and is unimpaired."],
"Delegation where":["Ellis prevails, because he had a substantial interest in Cora's personal performance, so the delegation fails.","Ellis prevails, because he had a substantial interest in Cora's own performance, so the delegation fails."],
"R215":["Brandt, because a prior oral promise contradicting a completely integrated writing is barred by the parol evidence rule.","Brandt, because a prior oral promise that contradicts a completely integrated writing is barred by the parol evidence rule."],
"R206":["Janice prevails, because a reasonable ambiguity left unresolved is construed against the party that supplied the words.","Janice prevails, because an ambiguity left unresolved is construed against the party that supplied the words."],
"R205":["Equator prevails, because good faith limits a discretion, and rejecting conforming goods merely to cut the price is bad faith.","Equator prevails, because good faith limits a contractual discretion, and rejecting conforming goods to cut the price is bad faith."],
"R204":["Marisol prevails, because the court supplies a reasonable omitted term, and setup two hours before guests may qualify.","Marisol prevails, because the court supplies a reasonable term for the omission, and two hours before guests may qualify."],
"R71":["Hale's promise was illusory because he was free to decline, so there was no bargained-for exchange, though Ida may have a restitution claim.","Hale's promise was illusory because he was free to decline, so there was no bargained exchange, though Ida may have a restitution claim."],
"R89":["Jo prevails, because a modification is binding without new consideration if fair and equitable given unanticipated circumstances.","Jo prevails, because an executory modification binds without new consideration if fair and equitable given unanticipated events."],
"R201(1)":["Baker prevails, because the parties' shared meaning of the term controls over its ordinary or statutory meaning in the statute.","Baker prevails, because the parties' shared meaning of 'ton' controls over its ordinary or statutory meaning, as both used it."],
"R241":["Raymond cannot recover the balance, because deliberate abandonment is not substantial performance, and at most he may seek restitution.","Raymond cannot recover the balance, because willful abandonment is not substantial performance, though he may seek restitution."],
"R250":["Gail may sue now, because a voluntary act making performance impossible is a repudiation, so she need not wait for October 15.","Gail may sue now, because a voluntary act that makes performance impossible is a repudiation, so she need not wait."],
"R346":["Ames recovers nominal damages, because a breach entitles the plaintiff to a judgment even when no loss is proved.","Ames recovers nominal damages, because a breach gives the plaintiff a judgment even when no loss is proved."],
"R350":["Dr. Reyes prevails, because she was not required to accept a non-comparable position, so the offer is not Loss Avoided.","Dr. Reyes prevails, because she need not accept a position that is not comparable, so the offer is not Loss Avoided."],
"R356":["The clause is an unenforceable penalty, because it is unreasonably large compared with the actual loss, so Pell recovers only $600.","The clause is a penalty, because the amount is unreasonably large compared with the actual loss, so Pell recovers only $600."],
"R262":["The estate owes no damages, because Elliot's death discharged his duty, though the Symphony may recover the advance in restitution.","The estate owes no damages, because Elliot's death discharged his duty, but the Symphony may recover its advance."],
"R237/R242":["Rapid prevails, because the late shipment was a minor breach that did not justify termination, though Nexus could have suspended.","Rapid prevails, because the minor late shipment did not justify termination, though Nexus could have briefly suspended."],
"R355":["Dara recovers $6,000 but not punitive damages, because they are unavailable for breach unless the conduct is also a tort.","Dara recovers $6,000 but no punitive damages, because they are unavailable unless the breach is also an independent tort."],
}
for q in KM:
    if q['choices'][0][:1]=='$' or q['choices'][0][:1].isdigit(): continue
    for k,v in P80.items():
        if q['topic'].startswith(k):
            for cand in v:
                if _ok(cand,q['choices'][1:]): q['choices'][0]=cand; break
            else: print('NOFIT',k,[len(x) for x in q['choices'][1:]],[len(x) for x in v])
            break
P80b={
"Anti-assignment":["Eastbank may collect, because the clause is a mere promise not to assign, so the assignment is still effective.","Eastbank may collect, because the clause is a mere promise not to assign, so the assignment is effective."],
"R215":["Brandt, because a prior oral promise contradicting an integrated writing is barred by the parol evidence rule.","Brandt, because a prior oral promise that contradicts the integrated writing is barred by parol evidence."],
"R204":["Marisol prevails, because the court supplies a reasonable omitted term, and two hours before guests may qualify.","Marisol prevails, because the court supplies a reasonable term, and two hours before guests may qualify."],
"R71":["Hale's promise was illusory because he could decline, so there was no bargained exchange, though Ida may seek restitution.","Hale's promise was illusory because he could decline, so there was no bargained exchange, but Ida may seek restitution."],
"R89":["Jo prevails, because a fair and equitable modification is binding without new consideration given unanticipated events.","Jo prevails, because a fair and equitable modification binds without new consideration given unanticipated events."],
}
for q in KM:
    if q['choices'][0][:1]=='$' or q['choices'][0][:1].isdigit(): continue
    for k,v in P80b.items():
        if q['topic'].startswith(k):
            for cand in v:
                if _ok(cand,q['choices'][1:]): q['choices'][0]=cand; break
            else: print('NOFIT2',k,[len(x) for x in q['choices'][1:]],[len(x) for x in v])
            break
X={
"Delegation where":" Cora has not begun any of the work, and Ellis did not consent to the transfer of the job.",
"R241":" Lisa caused no delay or dispute, and she made every payment that was due on time before Raymond left.",
"R250":" Dunmore never told Gail that he would not deliver on October 15, and Gail demanded no assurance from him.",
"R262":" The Symphony had advertised the concerts widely, and the replacement conductor accepted the engagement at the lower fee.",
"Election between":" Quill had no legitimate reason to stop the project when it did, and the contract has no clause limiting damages.",
"Restitution after":" The family never agreed to any particular value for the master recordings, and a neutral expert valued them at $22,000. The family chose not to sue for expectation damages.",
}
import re
for q in KM:
    for k,v in X.items():
        if q['topic'].startswith(k) and v not in q['stem']:
            st=q['stem']; m=list(re.finditer(r"Which answer|Which amount",st))[-1]
            q['stem']=st[:m.start()].rstrip()+v+" "+st[m.start():]
for q in KM:
    if q['topic'].startswith('R262'):
        q['stem']=q['stem'].replace("for $70,000","for $130,000").replace("and the estate asks for return of nothing","and the estate also refuses to return the $30,000 advance").replace("accepted the engagement at the lower fee","accepted the engagement")
