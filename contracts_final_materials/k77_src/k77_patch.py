def setc(n,c,ds):
    q=KM[n-1]; q['choices']=[c]+ds
    assert len(set(q['choices']))==4
F1=" The parties have stipulated to every dollar figure above before trial, and neither side raises a defense such as mistake, illegality, or lack of capacity."
F2=" Each party performed in good faith until the events described, and you should use only the facts stated here and treat every cost as reasonable unless the facts say otherwise."
F3=" No other payments, refunds, or benefits passed between the parties, and the court will apply the usual rules of the jurisdiction without any special statute."
for i in range(34):
    q=KM[i]; s=q['stem']; head,tail=s.split("\n\nQuestion:")
    for f in (F1,F2,F3):
        if len((head+"\n\nQuestion:"+tail).split())<256: head+=f
    q['stem']=head+"\n\nQuestion:"+tail
setc(35,"Marisol prevails; the order frustrated her principal purpose, its non-occurrence was a basic assumption, and the contract did not allocate that risk to her.",
["Ambrose prevails; his field remained available, and a renter assumes every risk that stops her from using the rented space as she had planned.",
 "Marisol prevails, but only if the wildfire made it impossible for Ambrose to hand over the field, because frustration requires impossibility.",
 "Ambrose prevails; the cancellation policy governs, and it shows the parties expected Marisol to bear the risk of any cancellation of her event."])
setc(36,"The landlord prevails; a drop in profits from ordinary competition is a risk the tenant assumed and does not frustrate the purpose of the lease.",
["Dalton prevails; the loss of profitability destroyed the value of the lease, and the landlord knew the premises would be used to brew beer.",
 "Dalton prevails; it was not at fault for the competitor's arrival, and lack of fault is the only element required for the frustration defense.",
 "The landlord prevails, but only because a lease conveys property to the tenant, so the doctrine of frustration never applies to any lease."])
setc(37,"Greer prevails; the cost increase was anticipated and the contract covered it, so the modification was not fair and equitable under R89.",
["Hale prevails; Greer signed a written modification, and a signed writing makes any modification enforceable without any further inquiry.",
 "Hale prevails; the increase was fair and equitable and Greer had no other roofer, so the modification meets the test for unanticipated events.",
 "Greer prevails; every modification of a fixed-price contract requires new consideration, and Hale gave none for the additional $4,000."])
setc(38,"Orchard prevails; § 2-209 needs no consideration, but a modification must be in good faith, and exploiting a shortage with no cost increase is not.",
["Meridian prevails; § 2-209 requires no consideration, so a signed modification is enforceable regardless of the reason the seller requested it.",
 "Meridian prevails; the market price doubled, and a seller facing a shortage is always entitled to the market price despite the written contract.",
 "Orchard prevails; under § 2-209 a modification is enforceable only if the seller gave new consideration, and Meridian gave none to Orchard."])
setc(39,"Tanner prevails; § 2-209 needs no consideration, and a request backed by a real cost increase and a below-market price is made in good faith.",
["Harvest prevails; Tanner was already bound to deliver at $800, and a promise to perform a pre-existing duty is not consideration for more money.",
 "Harvest prevails; a signed modification is unenforceable whenever the seller requesting it knows the buyer has no other source for the goods.",
 "Tanner prevails; under § 2-209 any signed modification is enforceable, even one obtained in bad faith, because only consideration is excused."])
setc(40,"Punitive damages may be available; the fraud is a tort for which punitive damages are recoverable, though they would not be for the breach alone.",
["Punitive damages are unavailable; the fraud was only a means of obtaining the contract and cannot support a separate award beyond compensatory.",
 "Punitive damages are available; Kellan's breach was willful, and a willful breach in itself justifies punitive damages in a contract case.",
 "Punitive damages are available only if the contract itself contains a clause permitting them if there is a breach by the contractor."])
setc(41,"Neither meaning controls; because both knew of the ambiguity and neither clarified it, there may be no mutual assent and no contract.",
["Pruitt's meaning controls; the buyer's meaning governs whenever the seller used a term that has more than one meaning in the trade.",
 "Calloway's meaning controls; the party that delivers the goods is entitled to choose among the reasonable meanings of the term used.",
 "Pruitt's meaning controls; the writing is binding, and an ambiguity is always construed against the seller who drafted the writing."])
setc(42,"Admit it; under Corbin, the court considers extrinsic evidence in deciding whether the words are reasonably susceptible to Maren's meaning.",
["Exclude it; the plain language of an integrated writing is conclusive, and extrinsic evidence cannot be used to find an ambiguity at all.",
 "Exclude it; the Corbin approach admits extrinsic evidence only after the court has first held the writing ambiguous on its face alone.",
 "Admit it and send interpretation to the jury; the Corbin approach gives the entire question of meaning to the jury, not to the court."])
setc(44,"I, II, and III; the manager's testimony supports capacity, a second sale made regardless, and profit on that second sale.",
["I only, because capacity alone shows the resale was not a substitute and the other elements are presumed.",
 "I and II only, because profit on the second sale is irrelevant to a dealer that sells at a standard price.",
 "None; a seller that actually resells the goods has mitigated its loss as a matter of law, and its lost profit is $0."])
setc(45,"Quality prevails; its reasonable reliance made Harlan's bid irrevocable to the extent needed to avoid injustice once the owner accepted.",
["Harlan prevails; its quote was only an offer and no signed contract existed, so Harlan could withdraw before any acceptance occurred.",
 "Harlan prevails; a computation mistake in a bid always lets the bidder withdraw without liability to the general contractor.",
 "Quality prevails, but only if Harlan had signed a promise to hold the quote open for a stated period of time before it withdrew."])
setc(46,"Tanner prevails; it had reasonable grounds for insecurity and demanded assurance in writing, and silence beyond a reasonable time is a repudiation.",
["Lakeview prevails; a seller cannot suspend performance on a demand for assurance unless the buyer already missed a payment on this contract.",
 "Lakeview prevails; a written demand for assurance gives the buyer at least 60 days to respond before any repudiation can occur.",
 "Tanner prevails, but only if Lakeview's missed payments to other suppliers had been proven by a final judgment before Tanner's demand."])
setc(47,"Brandt recovers the $2,300 rental as a natural result of delay, but not the $60,000 profit, which Swift could not foresee at contracting.",
["Brandt recovers both amounts, because lost profits caused by a breach of a shipping contract are always recoverable by the shipper.",
 "Brandt recovers the $60,000 profit but not the $2,300 rental cost, because rental costs are too uncertain to be recoverable at all.",
 "Brandt recovers neither amount, because a carrier is liable only for the $600 cost of shipping unless the shipper insured the shipment."])
setc(48,"The show prevails; the clause was a reasonable forecast of a loss hard to prove, and reasonableness is judged in light of that difficulty.",
["Sorrel prevails; liquidated damages are enforceable only if they equal the actual loss, which is measured after the breach occurs.",
 "Sorrel prevails; any per-day clause is a penalty, because liquidated damages must always be stated as a single lump sum amount.",
 "The show prevails, but only because the clause is the only evidence of its loss and the court may not look at the actual loss."])
setc(49,"His damages are limited to the $9,000 he would have lost by accepting the offer, because he unreasonably refused a similar position.",
["He recovers the full $144,000 of unpaid salary, because a discharged employee never has to accept a position from the employer who fired him.",
 "He recovers $36,000, the difference between his old and new salaries for 18 months, because the new job is his loss avoided.",
 "He recovers $9,000, but only if he first proves that his new employer's salary was lower than the salary Quill had offered him."])
def tail(n,i,t):
    q=KM[n-1]; q['choices'][i]=q['choices'][i].rstrip('.')+t+'.'
tail(35,2," by the landowner under the rental agreement")
tail(36,1,", so the principal purpose was frustrated by the market")
tail(38,1,", including a demand made only to exploit the buyer's lack of options")
tail(40,1,", even though the fraud induced the contract in the first place")
tail(41,1,", and the seller's different meaning is disregarded")
tail(42,2,", whatever the evidence shows")
tail(44,3,", whatever its facts")
tail(45,1,", whatever Quality had done in reliance")
tail(46,1,", whatever else the buyer had done")
tail(47,3,", whatever the carrier knew")
tail(48,1,", and no earlier forecast matters")
