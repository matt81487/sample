CORR={
1:"Cafe Lumen's cancellation is itself a breach, because a minor late delivery did not deprive it of the expected benefit.",
5:"Bianca cannot recover the projected profits, because a new business must prove them with reasonable certainty.",
11:"Walt may recover, because the breach was of a kind that made serious emotional disturbance a particularly likely result.",
12:"Dolan may not recover, because a construction defect is not of a kind that makes serious emotional disturbance likely.",
13:"Palmer's failure to give adequate assurance within a reasonable time is a repudiation, so Nora may cover.",
14:"Ocean Foods may not treat the contract as repudiated, because Brandt retracted before Ocean Foods relied on the repudiation.",
17:"Kessler may recover the $6,000 but not punitive damages, because a willful breach of contract is not a tort.",
18:"Dunwoody must pay $50,000, because the modification was fair and equitable given circumstances the parties did not anticipate.",
19:"Pruitt owes only $12,000, because the modification was not fair and equitable and Slate was already bound to finish.",
20:"Vance cannot recover, because a good-faith modification needs no consideration and Tolland's request rested on a real cost increase.",
21:"Fulton is not excused, because a cost increase of this size makes performance costlier but not impracticable.",
22:"Lowe is excused, because the survival of the named orchard was a basic assumption and its destruction made performance impracticable.",
23:"Marina Cafe's duty to pay is discharged, because the cancellation frustrated a principal purpose both parties knew.",
24:"Mina is not discharged, because a decline in profit from a competitor is not a substantial frustration of her purpose.",
25:"Rosalind may refuse, because she had a substantial interest in Pia's own performance, so the duty could not be delegated.",
26:"Sana cannot recover, because her rights had not vested and the original parties could modify the contract.",
27:"Ormond may not sue, because he is an incidental beneficiary whose benefit was not intended by the promisee.",
28:"Bremer cannot recover from Zhang Corp., because Zhang Corp. paid the assignor in good faith before notice.",
29:"Aiden may recover, because the court will supply a term making Weller's duty depend on whether Cho ought to be satisfied.",
30:"Berna may recover, because enforcing the notice condition would cause a disproportionate forfeiture and Summit had no prejudice.",
31:"Eli is not in breach, because the condition occurs only if he obtains the mortgage from Harbor Bank.",
32:"The clinic costs are essential reliance (performance costs), and the separate land purchase is incidental reliance (collateral).",
37:"The court will deny specific performance, because Cole has an adequate remedy at law in the cost of cover.",
38:"The court will not order Lyle to return, because courts almost never order specific performance of personal services.",
39:"If the clause is a reasonable forecast of harm, the school may recover the stipulated tuition without proving actual loss.",
40:"The clause is an unenforceable penalty, so Hale recovers only its actual damages, about $1,000.",
41:"The evidence is admissible, because the writing is only partially integrated and the oral term is consistent with it.",
42:"The evidence is admissible, because the parol evidence rule does not bar proof of fraud, which makes the contract voidable.",
43:"The evidence is admissible, because trade usage may be used to interpret the meaning of a term in an integrated agreement.",
47:"Dale may recover compensatory damages and punitive damages, because the conduct is a tort for which punitive damages are available.",
}
for n,c in CORR.items():
    q=KM[n-1]; q['choices'][0]=c
PAD={9:"Corwin has not disputed that the muralist's work conformed to the agreed design.",
10:"The contract contained no term addressing what happens if either party stops performing before completion.",
16:"Brook Supply does not dispute that it breached the contract by failing to deliver the equipment.",
21:"The contract contained no price adjustment clause, and Fulton signed it in March.",
22:"The contract did not say who bears the risk of destruction of the crop before delivery.",
24:"Mina signed the lease voluntarily, with the help of a lawyer, in February.",
25:"The contract is silent on whether Pia may use assistants, and Rosalind chose Pia because of her reputation.",
35:"Orchard Cafe gave Valley Dairy no advance notice that it would buy elsewhere.",
36:"Tran's restaurant has been operating on the adjoining parcel for eleven years.",
37:"The contract contained no clause stating that the refrigerators were unique or custom built.",
38:"The contract was signed in January, and Lyle's menu was part of the restaurant's advertising.",
}
import re
def _pad(stem,add):
    p=stem.rstrip().rfind('. ')
    return stem[:p+1]+' '+add+stem[p+1:]
for n,a in PAD.items():
    KM[n-1]['stem']=_pad(KM[n-1]['stem'],a)
REP={
1:(3,"Cafe Lumen may cancel without liability, because it suffered no loss from the late delivery and may therefore withhold all future payments."),
11:(1,"Walt may not recover for emotional distress, because damages for emotional distress are never available in a contract action."),
12:(1,"Dolan may recover the $50,000, because a home is unique and its purchase is a deeply personal and emotional matter for the buyer."),
14:(1,"Ocean Foods may sue for total breach, because a repudiation, once communicated, can never be retracted by the repudiating party."),
18:(1,"Dunwoody owes only $40,000, because Ames gave no new consideration for the promise to pay $10,000 more for the same excavation."),
19:(1,"Pruitt owes $16,000, because he signed a written agreement that is enforceable as written, whatever the pressure he felt."),
20:(2,"Vance may recover the increase, because under the UCC a seller may never request a higher price once the contract has been signed by both merchants."),
21:(1,"Fulton is excused, because performing at a loss of $25,000 is impracticable and no party must perform a contract at a loss."),
22:(1,"Lowe must pay $6,000, because Marlow can buy comparable apples from other growers, so the destruction of the Lowe Orchard crop is irrelevant to Lowe's duty."),
23:(1,"Marina Cafe must pay, because Pier Co. can still deliver the space and the duty to pay is therefore unaffected by the cancellation."),
24:(1,"Mina is discharged, because the competitor's arrival made the lease far less profitable than the parties expected when they signed it."),
25:(1,"Pia wins, because an obligor may always delegate the performance of a duty to another competent person who will do the same work."),
27:(1,"Ormond may sue, because he would have received a real benefit from the City's contract with Ridge, and the breach deprived him of it."),
29:(1,"Weller owes nothing, because the contract made Cho's certificate an express condition and Cho never issued it, so it never occurred."),
30:(1,"Summit owes nothing, because an express condition must be strictly satisfied in every case, whether or not the insurer was harmed."),
32:(1,"Both expenditures are essential reliance, because each was made in reliance on the contract and each would be reduced by the loss."),
37:(1,"The court will grant specific performance, because every sale of goods may be specifically enforced when a seller refuses to deliver."),
39:(1,"The school recovers nothing, because it filled the vacancy within a week and so has no actual damages whatsoever to be compensated."),
41:(1,"The evidence is barred, because every prior oral agreement is discharged by a signed writing, even a partially integrated one."),
42:(1,"The evidence is barred, because the writing is completely integrated and contains a merger clause that excludes all prior statements."),
47:(1,"Dale may recover only contract damages, because punitive damages are never available where the parties' relationship arises from a contract."),
}
for n,(i,t) in REP.items():
    q=KM[n-1]
    q['choices'][i]=t
    if len(t)<=len(q['choices'][0]): print('REPSHORT',n,len(t),len(q['choices'][0]))
