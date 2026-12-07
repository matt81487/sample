R={
"Employee fired: rehire":["It is ignored, because the breaching employer's own offer need not be accepted to avoid the loss from the firing."],
"Declined comparable job: rehire":["The breaching employer's own offer need not be accepted, so only the comparable outside offer counts as Loss Avoided.","The employer's own offer need not be accepted, so only the comparable outside offer is Loss Avoided here."],
"UCC 2-708(1): which":["Under § 2-708(1): contract price less market price at tender, plus incidental damages, less expenses saved by the seller.","Under § 2-708(1): contract price less market price at the time and place for tender, plus incidentals, less expenses saved."],
"Election: best":["Expectation damages of $412,000, the largest of the three, because Hollis can prove its expected profit.","Expectation damages of $412,000, the largest measure, because Hollis can prove its profit with certainty."],
"Intended beneficiary":["The Okafors, because recognizing their right effectuates the parties' intent, and the lender's own interest does not defeat it."],
"Beneficiary takes subject":["Greenline, because a beneficiary's rights are subject to the promisor's defenses against the promisee, such as Dana's breach."],
"Incidental beneficiary":["Stonefield, because Alder is an incidental beneficiary whose benefit was unintended, so it has no right to enforce the contract."],
"Assignment vs. revocable":["Brightline, because the note is a present assignment that Tess cannot revoke after Brightline performed, and Noor had notice."],
"Assignment of an accrued":["Wes, because a right to damages for breach is an accrued money claim that is assignable and does not burden Pablo more."],
"Delegation of duty":["Ines, because the delegation was permitted, but Corliss remains liable for the printing that it promised and Bold misprinted."],
"R201(2)":["Halvorsen's meaning controls, because Dunbar knew what Halvorsen meant and Halvorsen did not know what Dunbar meant."],
"Corbin approach":["The court may consider the testimony on whether the writing is integrated, because a merger clause is not conclusive under Corbin."],
"R245":["Garner prevails, because Lowe's own breach of good faith materially contributed to the non-occurrence, so the condition is excused."],
"R237":["Elm's duties on the later deliveries are discharged, because Quarry's uncured material failure fails a condition of Elm's duty."],
"R263":["Wren is discharged, because destruction of the specific house made performance impracticable, and Olsen recovers the deposit."],
"R269":["Glacier's duty was suspended while the quarantine lasted, so the late delivery was not a breach unless it burdened Metro materially."],
"R266":["Pastry likely prevails, because the refinery was not the exclusive source and other supply exists, so higher cost alone is not enough."],
"Specific performance: unique":["A court may order delivery of the unique guitar, but will not compel Remy to work, leaving Sunny a damages remedy."],
"R90":["Nell may recover under R90, because Ferris should have expected reliance and it occurred, and relief may be limited to reliance."],
"R152":["Pryor may rescind, because the mistake concerned a basic assumption with a material effect, and Pryor did not bear the risk."],
"R351":["Orchid recovers the $2,400 loss that any florist would suffer, but not the $40,000, which was not foreseeable at contracting."],
"R371":["Marlin recovers $13,000, the $18,000 reasonable value of the services less the $5,000 already paid, a measure the court may use."],
}
def _ok(c,o): return min(map(len,o))<=len(c)<=max(map(len,o))
for q in KM:
    if q['choices'][0][:1]=='$' or q['choices'][0][:1].isdigit(): continue
    for k,v in R.items():
        if q['topic'].startswith(k):
            for cand in v:
                if _ok(cand,q['choices'][1:]): q['choices'][0]=cand; break
            else: q['choices'][0]=v[0]
            break
R2={
"Employee fired: rehire":["It is ignored, because the breaching employer's own offer need not be accepted to mitigate the loss.","It is ignored, because the employer's own offer need not be accepted to avoid loss from the firing."],
"UCC 2-708(1): which":["Under § 2-708(1): contract price less market price at tender, plus incidentals, less expenses saved.","Under § 2-708(1): contract price less market price at tender, plus incidental damages, less expenses saved."],
"Intended beneficiary":["The Okafors, because recognizing their right effectuates the parties' intent despite the lender's self-interest.","The Okafors, because recognizing their right effectuates the parties' intent, and the lender's interest does not defeat it."],
"Beneficiary takes subject":["Greenline, because a beneficiary's rights are subject to the promisor's defenses against the promisee, like Dana's breach."],
"Assignment vs. revocable":["Brightline, because the note is a present assignment that Tess cannot revoke after Brightline performed.","Brightline, because the note is a present assignment, which Tess cannot revoke after performance, and Noor had notice."],
"Assignment of an accrued":["Wes, because a right to damages for breach is an accrued money claim that is assignable and burdens Pablo no more.","Wes, because a right to damages for breach is an assignable money claim that does not burden Pablo further."],
"Delegation of duty":["Ines, because delegation was permitted, but Corliss remains liable for the printing that it promised and Bold misprinted."],
"R201(2)":["Halvorsen's meaning controls, because Dunbar knew Halvorsen's meaning, and Halvorsen did not know Dunbar's meaning."],
"R245":["Garner prevails, because Lowe's breach of good faith materially contributed to the condition's non-occurrence, so it is excused.","Garner prevails, because Lowe's own breach materially contributed to the non-occurrence, so the condition is excused."],
"R237":["Elm's duties on the later deliveries are discharged, because Quarry's uncured material failure fails a condition of Elm's own duties."],
"R263":["Wren is discharged, because destruction of the house made performance impracticable, and Olsen recovers the deposit."],
"R266":["Pastry likely prevails, because the refinery was not the exclusive source and other supply exists, so higher cost is not enough."],
"R90":["Nell may recover under R90, because Ferris should have expected reliance, and relief may be limited to her reliance."],
"R152":["Pryor may rescind, because the mistake concerned a basic assumption with a material effect, and he did not bear the risk."],
"R371":["Marlin recovers $13,000, the $18,000 reasonable value of the services less the $5,000 paid, which the court may use."],
}
for q in KM:
    if q['choices'][0][:1]=='$' or q['choices'][0][:1].isdigit(): continue
    for k,v in R2.items():
        if q['topic'].startswith(k):
            for cand in v:
                if _ok(cand,q['choices'][1:]): q['choices'][0]=cand; break
            break
R3={"UCC 2-708(1): which":"Under § 2-708(1): contract price less the market price at tender, plus incidentals, less the seller's expenses saved.",
"Delegation of duty":"Ines, because delegation was permitted, but Corliss remains liable for the printing that Bold misprinted.",
"R263":"Wren is discharged, because the house's destruction made performance impracticable, and the deposit is returned.",
"R152":"Pryor may rescind, because the mistake concerned a basic assumption with material effect, and he bore no risk."}
for q in KM:
    for k,v in R3.items():
        if q['topic'].startswith(k): q['choices'][0]=v
for q in KM:
    if q['topic'].startswith('R201(2)'):
        q['choices']=[c.replace("so there is no contract at all.","so there is no contract at all here.") for c in q['choices']]
        q['choices'][0]="Halvorsen's meaning controls, because Dunbar knew what Halvorsen meant, and Halvorsen did not know Dunbar's meaning."
