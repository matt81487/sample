import re
PAD={2:"The contract contains no provision addressing early notice of inability to perform.",
5:"LODGE kept complete records of every labor and materials expense that it incurred on the project.",
9:"Rapid's dispatchers kept no written record of the plant manager's description of the valve's use.",
12:"Ben's agent confirms the repudiation by email on the same day.",
13:"Reyes keeps the receipts for every payment he made on the boat.",
14:"Wren kept a written ledger of every expense for the project.",
15:"The oven was a standard model that Vance and other dealers regularly sold.",
16:"Nora's contract did not forbid her from holding other employment.",
17:"Ravi's contract did not forbid him from holding other employment.",
21:"Quill's contract did not contain a covenant not to compete or a liquidated damages clause.",
22:"The district never disputed that the firing was without cause.",
24:"Nolan keeps careful records of all expenses.",
26:"Dana never returned any of the money to Ravi.",
31:"Both parties signed the writing, which identifies the premises and the rent.",
32:"Carla has refused to return any part of the payment.",
34:"Dr. Ames never signed any agreement directly with Attorney Lowe, and Lowe never promised anything in writing to Dr. Ames. Lowe's acknowledgment consisted of a short note to Priya confirming that he had received the document and placed it in her file.",
35:"Summit's agreement with the bank states that the bank may rely on Summit's reports. Summit's inspection fee was paid entirely by the bank, and the owners never contacted Summit directly.",
36:"Hal's rescission notice was timely.",
37:"Mia received notice of the assignment before she was sued.",
38:"Hollis finished the repairs using the same plans and materials that Pike had begun with.",
40:"Wade's contract provided that the balance was due on completion. Delta made no claim for any other loss and did not dispute that Wade's termination was unjustified.",
41:"Lark's contract provided that the balance was due on completion. Orion made no claim for any other loss and did not dispute that Lark's termination was unjustified.",
42:"The appointment letter states that Tomas must be on campus to begin teaching on August 1. The College has no other qualified candidate available to teach his courses.",
43:"Park's lawyer notes that the written agreement contains no clause about how it may be modified. Delgado's evidence will be one witness who heard the June 9 conversation.",
}
def _pad(stem,add):
    body=stem
    # last sentence = text after the final '. ' (question or instruction)
    p=body.rstrip().rfind('. ')
    assert p>0,stem[-80:]
    return body[:p+1]+' '+add+body[p+1:]
for n,a in PAD.items():
    q=KM[n-1]; q['stem']=_pad(q['stem'],a)
PAD2={34:"Priya never told Dr. Ames that she had changed her mind.",
44:"The buyer agreed to buy for a stated price, and the closing date has passed with no transfer of title.",
45:"The contract was signed on March 1, and the dispute concerns losses beyond the contract price that followed the breach."}
for n,a in PAD2.items():
    q=KM[n-1]; q['stem']=_pad(q['stem'],a)
CH={
1:["Cole, because notice was an implied condition of his duty to repair that Hana's late notice failed to satisfy.","Hana, because the lease required Cole to repair leaks and contained no express condition requiring any notice.","Hana, because a landlord's duty to repair can never be conditioned on events that the lease does not mention.","Cole, but only because the lease forbids Hana from asking for any repair after the first day of a leak."],
2:["Omar has not repudiated, because his statement is not definite and unequivocal enough to show he will not perform.","Omar has repudiated, because he has stated that he does not intend to complete the purchase unless obligated.","Omar has repudiated, because his statement creates a reasonable doubt about whether he will perform on July 1, the closing date.","Omar has not repudiated, because a repudiation cannot occur before the date that performance is actually due."],
4:["The court may consider extrinsic evidence on whether the writing is integrated, because a merger clause is not conclusive.","The court must exclude the evidence, because an unambiguous merger clause conclusively establishes complete integration of all the terms.","The court must exclude the evidence unless Quinn first shows that the writing is ambiguous on its face and incomplete.","The court must admit all of the evidence, because the Corbin approach ignores the writing and the merger clause entirely."],
9:["Pinnacle cannot recover the lost profits, because Rapid had no reason to foresee them when the contract was made.","Pinnacle recovers the $1.8 million, because the delay caused both the plant closure and the lost profits.","Pinnacle recovers the $1.8 million, because Rapid's dispatcher miscommunication was a willful breach of the contract.","Pinnacle recovers nothing, because a buyer that refuses to pay the delivery fee forfeits every other claim it has."],
31:["The court may grant it, because the parties intended to be bound and a court can supply reasonable terms for open details.","The court must deny it, because an agreement to negotiate later terms is never enforceable once any detail of the deal is left open.","The court must deny it, because a lease of commercial space can never be specifically enforced by a court of equity.","The court may grant it only after the parties finish negotiating every open term and sign a new written agreement."],
34:["Lowe is liable, because the writing assigned $30,000 of the proceeds beyond Priya's power to revoke and Lowe paid her with notice.","Lowe is not liable, because an attorney must follow a client's instructions concerning the distribution of settlement funds received.","Lowe is not liable, because the writing was only a revocable instruction to pay and was never an assignment of any right.","Lowe is not liable, because an obligor owes no duty to an assignee unless the assignee is a party to the pending lawsuit."],
35:["They are intended beneficiaries, because the inspection protected their property and the bank's own motive does not bar their suit.","They are only incidental beneficiaries, because the bank hired Summit primarily to protect its own financial interests in the loan it made.","They cannot sue, because only a party to the inspection agreement between the bank and Summit may enforce that agreement.","They are intended beneficiaries only if the inspection contract names them expressly as beneficiaries of Summit's promises."],
36:["No, because Eli's rights are subject to Victor's defenses against Hal, and Hal could avoid the contract for fraud.","Yes, because Eli is an intended beneficiary whose rights vested when he learned of the contract and his father's purchase.","Yes, because fraud against Hal gives Eli the right to enforce the contract free of any defense Victor may have.","No, because a gift beneficiary can never enforce a contract that was formed orally rather than in a signed writing."],
37:["Yes, because the assignment transferred an accrued damages claim, which does not change Mia's duty as future services would.","No, because a personal services contract cannot be assigned in any respect after the obligor has breached the contract.","No, because Rick would receive the sessions in place of Paul, and that change materially alters Mia's duty under the contract.","Yes, because an assignment of personal services is valid whenever the assignor gives notice of the assignment to the obligor."],
38:["Reed $0 and Pike $9,000 net","Reed $3,000 and Pike $12,000","Reed $0 and Pike $24,000","Reed $0 and Pike $12,000"],
42:["Tomas has repudiated, because a voluntary voyage that prevents him from starting on August 1 is a repudiation.","Tomas has not repudiated, because he made no express statement refusing to perform under the contract at any time.","Tomas has not repudiated, because the College must wait until August 1 before treating the contract as breached.","Tomas has repudiated only if the Dean first demands adequate assurance in writing and Tomas fails to give it."],
43:["Admissible, because the parol evidence rule does not exclude modifications made after the writing was executed.","Barred, because the June 3 agreement is completely integrated and the oral agreement changes the payment terms.","Barred, because any oral agreement about payment is inadmissible if inconsistent with a completely integrated writing.","Admissible only if Delgado shows the oral agreement is consistent with the payment terms in the writing."],
44:["The seller recovers LV only by proving that the contract price exceeded fair market value when closing was due.","The seller recovers LV whenever the buyer breaches, even if the contract price did not exceed fair market value.","The seller must prove value by the resale price alone, because expert opinion and owner testimony cannot prove it.","The buyer bears the burden of proving that fair market value equaled the contract price on the date of breach."],
45:["Foreseeable when the contract was made, proven with reasonable certainty, and not avoidable by mitigation.","Foreseeable at the time of breach, proven by a preponderance, and caused by a willful breach of contract by the other party.","Proven with reasonable certainty and at least equal to the contract price minus fair market value.","Foreseeable when the contract was made, but neither certainty nor mitigation is required to recover."],
}
for n,c in CH.items(): KM[n-1]['choices']=c
KM[37]['explanation']=KM[37]['explanation'].replace("Net to Pike","Net to Pike")
