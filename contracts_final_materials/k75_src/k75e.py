GMN=" Using the general measure of damages formula (Loss in Value + Other Loss − Cost Avoided − Loss Avoided), what damages should the court award?"
Q(["T:Riva Case","L:Riva"],"Coverage: Riva / GM and NP+UNR",
"Delta Homes hires Cobalt Contractors to build a home for $260,000. Cobalt's total expected cost is $220,000. Delta pays Cobalt $80,000, and Cobalt spends $110,000. Delta then repudiates, and Cobalt stops work and resells unused materials for $9,000."+GMN,
61000,[70000,40000,30000],
"LV $260,000 − $80,000 = $180,000; OL $0; CA $220,000 − $110,000 = $110,000; LA $9,000: $180,000 − $110,000 − $9,000 = $61,000. Check by NP + unreimbursed expenses: $40,000 + ($110,000 − $80,000) − $9,000 = $61,000.\n\nWhy not the others: $70,000 omits the resale; $40,000 is only the expected profit; $30,000 is only the unreimbursed expenses.")
Q(["L:Abbie"],"Coverage: Abbie's Breach / GM and NP+UNR",
"Abbie hires Columbia Builders to build a garage for $140,000. Columbia's total expected cost is $112,000. Abbie has paid $90,000, and Columbia has spent $75,000 when Abbie terminates the contract. Columbia resells $6,000 of unused materials."+GMN,
7000,[13000,28000,22000],
"LV $140,000 − $90,000 = $50,000; CA $112,000 − $75,000 = $37,000; LA $6,000: $50,000 − $37,000 − $6,000 = $7,000. Check: $28,000 net profit + ($75,000 − $90,000) − $6,000 = $7,000.\n\nWhy not the others: $13,000 omits the resale; $28,000 is only the expected net profit; $22,000 omits the negative unreimbursed expenses.")
Q(["T:Bad Employer","L:Bad Employer","S:R347"],"Coverage: Bad Employer / discharged employee",
"Merritt Labs hires Quin for a 24-month term at $5,000 per month, payable monthly. After six months, Merritt wrongfully fires Quin. Quin searches fruitlessly for three months, pays a reasonable $800 agency fee, and then takes a comparable job paying $4,000 per month that lasts for the rest of the original term."+GMN,
30800,[30000,120800,20800],
"LV: 18 remaining months × $5,000 = $90,000; OL $800; CA $0; LA: the new job begins in month 10 and runs 15 months × $4,000 = $60,000. $90,000 + $800 − $60,000 = $30,800.\n\nWhy not the others: $30,000 omits the agency fee; $120,800 omits the loss avoided; $20,800 counts 18 months of the new pay.")
Q(["T:Momo's Employment Breach","C:Handicapped Children","L:Handicapped"],"Coverage: Momo / Lukaszewski vacancy rule",
"Kessler Bakery employs Ravi for a one-year term at $3,000 per month. Ravi quits without cause with nine months remaining. Kessler promptly hires an equally qualified replacement for the nine months at $3,300 per month and spends $500 on a job ad."+GMN,
3200,[2700,29700,500],
"LV is the replacement's pay for the unperformed term: $3,300 × 9 = $29,700; OL $500; CA is the unpaid salary $3,000 × 9 = $27,000; LA $0. $29,700 + $500 − $27,000 = $3,200.\n\nWhy not the others: $2,700 omits the ad; $29,700 omits the cost avoided and other loss; $500 counts only the ad.")
Q(["T:Columbia Builders"],"Coverage: Columbia Builders / payments exceed spending",
"Hartwell hires Columbia Builders to construct a warehouse for $120,000. Columbia's total expected cost is $95,000. Hartwell has paid $85,000, and Columbia has spent only $70,000 when Hartwell repudiates. Columbia resells unused materials for $6,000."+GMN,
4000,[10000,25000,31000],
"LV $120,000 − $85,000 = $35,000; CA $95,000 − $70,000 = $25,000; LA $6,000: $35,000 − $25,000 − $6,000 = $4,000. Check: $25,000 profit + ($70,000 − $85,000) − $6,000 = $4,000.\n\nWhy not the others: $10,000 omits the resale; $25,000 is only the profit; $31,000 adds the resale instead of subtracting it.")
Q(["T:Aranda","C:Jetz","S:UCC2-708"],"Coverage: Aranda / lost-volume service provider",
"Aranda Services keeps on-call crews that can handle many more jobs than it books. Bay Corp. contracts to pay Aranda $50,000 for a project that would cost Aranda $32,000 to perform. Bay repudiates before Aranda begins. Aranda then books a different $45,000 job that it could have performed in addition to the Bay job."+GMN,
18000,[5000,50000,13000],
"Aranda is a lost-volume provider: it could have performed both jobs, so the second job is not a substitute and LA is $0. LV $50,000 − CA $32,000 = $18,000.\n\nWhy not the others: $5,000 subtracts the second job as if it replaced Bay; $50,000 ignores the cost avoided; $13,000 treats the second job's price less Aranda's cost as an offset.")
Q(["T:Mason County","C:Luten Bridge"],"Coverage: Mason County / post-repudiation costs",
"Mason County hires Terrace Bridge Co. to build a bridge for $130,000. Mason pays $20,000. Terrace expects total costs of $95,000 and has spent $15,000 when the county repudiates and tells Terrace to stop. Terrace nonetheless continues and spends another $60,000. After the county refuses to pay, Terrace sells unused materials for $3,000."+GMN,
27000,[87000,30000,110000],
"Post-repudiation spending was avoidable and is excluded. LV $130,000 − $20,000 = $110,000; CA $95,000 − $15,000 = $80,000; LA $3,000: $110,000 − $80,000 − $3,000 = $27,000.\n\nWhy not the others: $87,000 adds the avoidable $60,000; $30,000 omits the salvage; $110,000 is the unpaid price.")
Q(["T:Sarah (DJ)","S:R350"],"Coverage: Sarah (DJ) / refused substitute",
"Sarah contracts to buy a sound system from Harbor Audio for $20,000 for her DJ business. Harbor repudiates. An identical system is available that same week from Pioneer Sound for $22,000, but Sarah refuses to buy it and loses $15,000 in events profit that she would have earned. Sarah sues for damages."+GMN,
2000,[15000,17000,0],
"Sarah could have avoided the lost profit by buying the available substitute, so she recovers only the $2,000 price difference ($22,000 − $20,000); the $15,000 was avoidable (R350).\n\nWhy not the others: $15,000 is avoidable lost profit; $17,000 adds both; $0 ignores the cover difference.")
Q(["T:Sasha","S:UCC2-708"],"Coverage: Sasha / lost-volume boat dealer",
"Sasha runs a boat dealership with a large supply of identical boats from her manufacturer, which she buys for $21,000 each. Pike contracts to buy a boat for $30,000 and then repudiates before delivery. Sasha later sells the same boat to another customer for $31,000, a customer she could have served in addition to Pike because of her supply."+GMN,
9000,[0,10000,1000],
"Sasha is a lost-volume seller; the later sale is an additional sale, so LA is $0. LV $30,000 − CA $21,000 = $9,000. The later price is irrelevant (UCC 2-708(2)).\n\nWhy not the others: $0 treats the later sale as a substitute; $10,000 uses the later price; $1,000 is the later profit above the original price.")
Q(["T:AC Builders"],"Coverage: AC Builders / rejected offer as loss avoided",
"AC Builders contracts to build a school wing for $140,000. Before breach, it buys bricks for $55,000 (non-returnable), and its labor is a fixed fee that it must pay regardless. Remaining expenses of $20,000 will not be incurred. After the owner repudiates, AC rejects a reasonable $25,000 offer for the bricks, and sells them later for $6,000."+GMN,
95000,[114000,120000,115000],
"AC's LV is $140,000 with no payments. CA is $20,000, because the bricks and labor were sunk or fixed. LA is the $25,000 value of the reasonable offer AC rejected, not the $6,000 actually obtained: $140,000 − $20,000 − $25,000 = $95,000.\n\nWhy not the others: $114,000 uses the $6,000 sale; $120,000 omits the loss avoided; $115,000 omits the cost avoided.")
Q(["T:Tire Station","S:R350"],"Coverage: Tire Station / refused cover",
"Tire Station contracts to buy 100 tires for $26,000 from Bowen Wholesale. Bowen fails to deliver, but offers to sell identical tires at $29,000 from a nearby distributor; Tire Station refuses and loses $12,000 in resale profits."+GMN,
3000,[12000,15000,0],
"Tire Station could have avoided the lost profits by accepting the cover offer; it recovers only the $3,000 cover difference ($29,000 − $26,000).\n\nWhy not the others: $12,000 is avoidable profit; $15,000 adds both; $0 ignores the cover difference.")
Q(["T:Brian v. Google"],"Coverage: Brian v. Google / non-overlapping job",
"Google hires Brian for a 24-month term at $10,000 per month. After 12 months, Google wrongfully fires him. For the remaining 12 months Brian takes a part-time weekend job at $1,500 per month, which he would have taken in addition to his Google job because it did not conflict with his Google hours. He finds no other job."+GMN,
120000,[102000,18000,138000],
"LV 12 × $10,000 = $120,000; the weekend job did not substitute for the lost job, because he would have held it anyway, so LA = $0. Damages = $120,000.\n\nWhy not the others: $102,000 deducts the weekend job; $18,000 is the weekend pay; $138,000 adds it.")
Q(["T:Apple v. Brian"],"Coverage: Apple v. Brian / overlapping job",
"Apple hires Ben for a 12-month term at $9,000 per month and wrongfully fires him after four months. Ben takes a full-time job paying $6,000 per month for the remaining eight months. He could not have held both jobs."+GMN,
24000,[72000,48000,60000],
"LV 8 × $9,000 = $72,000; the full-time job overlaps and replaces the lost job, so LA = 8 × $6,000 = $48,000. Damages = $24,000.\n\nWhy not the others: $72,000 ignores the new pay; $48,000 is the new pay; $60,000 uses all twelve months of the original salary.")
Q(["T:Northstar"],"Coverage: Northstar / vacancy rule with bonus and ad",
"Northstar Clinic employs Dr. Vale for 12 months at $4,000 per month. Vale quits without cause with six months left. Northstar hires a replacement for six months at $4,500 per month, pays the replacement a $1,000 signing bonus, and spends $700 on a job ad."+GMN,
4700,[3000,3700,28700],
"LV $4,500 × 6 = $27,000; OL is the $1,000 signing bonus plus the $700 ad = $1,700; CA $4,000 × 6 = $24,000. $27,000 + $1,700 − $24,000 = $4,700.\n\nWhy not the others: $3,000 omits the bonus and ad; $3,700 omits the ad; $28,700 omits the cost avoided.")
Q(["T:Meridian"],"Coverage: Meridian / comparable job at lower pay",
"Meridian Co. hires Pru for 12 months at $7,000 per month and wrongfully fires her with ten months left. After one month of unemployment, Pru takes a comparable job at $5,500 per month for the remaining nine months and pays a reasonable $600 agency fee."+GMN,
21100,[20500,70600,15600],
"LV 10 × $7,000 = $70,000; OL $600; LA 9 × $5,500 = $49,500. $70,000 + $600 − $49,500 = $21,100.\n\nWhy not the others: $20,500 omits the agency fee; $70,600 omits the new pay; $15,600 offsets ten months of new pay, including the unemployed month.")
Q(["T:Oak Ridge","S:R351"],"Coverage: Oak Ridge / inferior job and unforeseeable loss",
"Oak Ridge Academy hires Dee as its director at $90,000 per year for a 2-year term and fires her wrongfully with exactly one year remaining. Dee pays a reasonable $1,000 agency fee. She declines a reading-teacher position at $50,000 that carries much lower status and responsibility. Because of the firing, Dee also loses a $30,000 condominium deposit, a loss Oak Ridge had no reason to foresee."+GMN,
91000,[41000,90000,121000],
"LV $90,000 + OL $1,000 − CA $0 − LA $0 (an inferior job need not be accepted) = $91,000. The condo loss was unforeseeable (R351).\n\nWhy not the others: $41,000 deducts the inferior job; $90,000 omits the fee; $121,000 adds the unforeseeable loss.")
Q(["T:Drako"],"Coverage: Drako / extra salary over the remaining term",
"Drako Labs employs Wen for a fixed 12-month term at $5,000 per month. Wen quits without cause with eight months remaining. Drako immediately hires an equally qualified replacement at $5,800 per month for the eight months and incurs no other costs. Drako sues to recover the extra salary it pays over the remaining term."+GMN,
6400,[46400,800,40000],
"LV $5,800 × 8 = $46,400; CA $5,000 × 8 = $40,000; no other loss or loss avoided: $6,400, the extra salary over the remaining term.\n\nWhy not the others: $46,400 omits the cost avoided; $800 is one month's difference; $40,000 is the quitting employee's salary.")
Q(["T:Betty","S:R353"],"Coverage: Betty / declined comparable offer",
"Nyx Co. hires Betty for 12 months at $6,000 per month and wrongfully fires her with ten months left. Betty declines a comparable position offered by an unrelated employer at $4,500 per month for six months, which would not have conflicted with anything. She claims $20,000 for emotional distress from the firing."+GMN,
33000,[53000,60000,13000],
"LV 10 × $6,000 = $60,000; LA is the comparable offer she unreasonably declined, 6 × $4,500 = $27,000; emotional distress damages are not recoverable. $60,000 − $27,000 = $33,000.\n\nWhy not the others: $53,000 adds the distress; $60,000 ignores the declined offer; $13,000 subtracts the distress.")
Q(["T:Toyota Motors","C:Walser","S:R349"],"Coverage: Toyota Motors / Walser reliance net of proven loss",
"Pacific Dealers buys land for $500,000 in reliance on a manufacturer's promise to grant a franchise; the manufacturer breaches. Pacific later sells the land for $380,000 and incurs $40,000 of collateral expenses. The manufacturer proves with reasonable certainty that the franchise would have lost $70,000, had it been performed. Pacific claims reliance damages."+" What should the court award?",
90000,[160000,230000,50000],
"Reliance = land loss $120,000 + collateral expenses $40,000 = $160,000, reduced by the $70,000 loss that the breaching party proves with reasonable certainty would have resulted (R349): $90,000.\n\nWhy not the others: $160,000 ignores the proven loss; $230,000 adds the loss; $50,000 subtracts the loss from the wrong figure.")
Q(["T:Marcus and Betty"],"Coverage: Marcus and Betty / election",
"Marcus contracts to build a house for Betty for $100,000. Marcus's total expected cost is $70,000. He has spent 40% of the total cost when Betty repudiates; Betty had paid nothing, and he has no salvage. Marcus may elect either expectation or reliance. What is the greater of the two?",
58000,[28000,30000,72000],
"Expectation: LV $100,000 − CA ($70,000 × 60% = $42,000) = $58,000. Reliance: $28,000. The greater is expectation.\n\nWhy not the others: $28,000 is reliance; $30,000 is the expected profit only; $72,000 is the remaining cost.")
Q(["T:Hannibal"],"Coverage: Hannibal / reliance with salvage and mitigation",
"Hannibal contracts to build a pavilion for a town. The town repudiates. Hannibal spent $60,000 on labor and materials, allocated $8,000 of general overhead to the job, received $15,000 in payments, sold salvage for $7,000, and spent $2,000 on reasonable efforts to mitigate. Hannibal elects reliance damages."+" What should the court award?",
40000,[48000,38000,55000],
"Reliance = $60,000 − $15,000 − $7,000 + $2,000 = $40,000. General overhead is excluded because it would have been incurred anyway.\n\nWhy not the others: $48,000 adds overhead; $38,000 omits the mitigation cost; $55,000 omits the payments.")
Q(["T:Kanye"],"Coverage: Kanye / restitution of price paid",
"Kanye pays Cabinetry Co. $28,000 in full for custom cabinets. Cabinetry repudiates, never delivers, and keeps the money. The cabinets would have cost Kanye $35,000 elsewhere. Kanye elects restitution."+" What does Kanye recover?",
28000,[35000,7000,0],
"Restitution returns the benefit conferred, here the $28,000 price paid. The $35,000 replacement cost is the expectation measure.\n\nWhy not the others: $35,000 is the cover price; $7,000 is the expectation difference; $0 ignores the benefit conferred.")
Q(["T:Abner","S:R377"],"Coverage: Abner / excused accountant prepaid",
"Abner prepays his accountant $12,000 for a year of services. After one quarter of the work, valued at $3,000, the accountant becomes seriously ill and cannot continue, which excuses his performance. Abner seeks restitution of the prepayment."+" What should Abner recover?",
9000,[12000,3000,0],
"When a party's duty is discharged by impracticability, the other may recover the benefit conferred net of benefit received (R377): $12,000 − $3,000 = $9,000. Investment gains on the money are irrelevant.\n\nWhy not the others: $12,000 ignores the work done; $3,000 is the value of the work done; $0 treats the prepayment as non-refundable.")
Q(["T:Okoro","S:R371"],"Coverage: Okoro / expectation, reliance, restitution",
"Okoro contracts to build for Park Corp. for $1.2 million at an expected cost of $1 million. Okoro completes 70% of the work, and Park pays $500,000 before repudiating. The reasonable value of Okoro's work is $950,000, and it increased the value of Park's property by $700,000. Which measure yields the highest recovery?",
450000,[400000,200000,250000],
"Restitution at reasonable value: $950,000 − $500,000 = $450,000 (R371 allows reasonable value). Expectation: $1.2M − $500,000 − CA $300,000 = $400,000. Reliance: $700,000 − $500,000 = $200,000.\n\nWhy not the others: $400,000 is expectation; $200,000 is reliance or restitution by increase in value; $250,000 is incorrect.")
Q(["T:Kwame"],"Coverage: Kwame / unsalvageable custom materials",
"Kwame hires Dunmore Co. to produce a custom monument for $90,000, with $30,000 paid in advance. Dunmore's remaining cost to complete is $38,000. It has already bought $15,000 of custom stone that cannot be resold or reused. Kwame repudiates."+GMN,
22000,[37000,7000,60000],
"LV $90,000 − $30,000 = $60,000; CA $38,000 (the sunk $15,000 is not avoided); LA $0 for the unsalvageable stone. $60,000 − $38,000 = $22,000.\n\nWhy not the others: $37,000 treats the sunk cost as a gain; $7,000 deducts the sunk cost from the damages; $60,000 ignores the cost avoided.")
Q(["T:Garcia Family","C:Osteen","S:R373"],"Coverage: Garcia Family / restitution after promoter's breach",
"A promoter engages a family band to play ten dates. The band plays four dates, and the promoter pays $9,000 and then totally repudiates. The reasonable value of the four performances is $28,000. The band elects restitution."+" What should the band recover?",
19000,[28000,37000,9000],
"Restitution after total breach is the reasonable value of the performances less payments: $28,000 − $9,000 = $19,000.\n\nWhy not the others: $28,000 ignores the payment; $37,000 adds the payment; $9,000 is the payment received.")
Q(["T:Lakeshore Promotions","C:Chicago Coliseum"],"Coverage: Lakeshore / Chicago Coliseum reliance",
"Lakeshore Promotions contracts to stage a concert at Grand Hall. Before the contract is signed, Lakeshore pays a $5,000 booking fee. After the contract, Lakeshore spends $18,000 on advertising and $6,000 on ticket printing, and receives $4,000 from the Hall. Grand Hall repudiates. Lakeshore also incurs $7,000 in attorney's fees and claims $40,000 in speculative profits. Lakeshore elects reliance damages."+" What should the court award?",
20000,[25000,24000,27000],
"Only post-contract expenditures count: $18,000 + $6,000 − $4,000 received = $20,000. The pre-contract fee, attorney's fees, and speculative profits are out.\n\nWhy not the others: $25,000 adds the pre-contract fee; $24,000 ignores the payment; $27,000 adds attorney's fees.")
Q(["T:Dibo v. Musa","C:Lancellotti"],"Coverage: Dibo / breaching party's restitution",
"Dibo Contracting agrees to build an addition for Musa for $200,000. Musa pays $60,000. After performing work that other contractors would charge $90,000 to do, Dibo abandons the project in breach. Musa hires another builder who completes it for $150,000, $10,000 more than the remaining price, and also loses $4,000 in rental income from the delay. The work increased the property's value by $120,000. Dibo sues Musa for restitution."+" What does the court award Dibo?",
16000,[76000,30000,46000],
"Cost avoided: $90,000 − $10,000 − $4,000 = $76,000, which is less than the $120,000 of new wealth (still $106,000 after netting Musa's $14,000 of damages); restitution is the lesser, $76,000, minus the $60,000 paid: $16,000.\n\nWhy not the others: $76,000 omits the payments; $30,000 omits Musa's damages; $46,000 uses the new-wealth measure less payments.")
Q(["C:Dusold","L:Dusold","S:UCC2-714"],"Coverage: Dusold / breach of warranty measure",
"Pell Farms buys a used tractor for $18,000 from Sawyer, who warrants that it has been overhauled. If it had been as warranted, its fair market value would have been $20,000, but as delivered, it is worth $12,000. Pell sues for breach of warranty and proves these values."+" What are Pell's damages?",
8000,[6000,2000,18000],
"Warranty damages are the difference between the value of the goods as warranted and as delivered ($20,000 − $12,000 = $8,000), proved by the plaintiff (UCC 2-714(2); Dusold).\n\nWhy not the others: $6,000 uses the price paid; $2,000 uses the price less the value as warranted; $18,000 is the price.")
Q(["L:Maya"],"Coverage: Maya's Fridge / warranty GM",
"Maya buys a used commercial refrigerator for $4,000 from Frost Supply, which warrants it to be in working order. As warranted its value would be $5,500; as delivered it is worth $1,800. Maya spends $150 to return it to the seller's depot, a reasonable expense."+GMN,
3850,[3700,2200,5500],
"LV $5,500 − $1,800 = $3,700; OL $150; CA $0; LA $0: $3,850. (Dusold: value as warranted minus value as delivered.)\n\nWhy not the others: $3,700 omits the shipping; $2,200 uses the price less value as delivered; $5,500 ignores the delivered value.")
Q(["L:Amina"],"Coverage: Amina v. Musa / expectation vs reliance",
"Amina contracts to build a pool for Musa for $90,000. Amina's total expected cost is $66,000, and she has spent $16,000 when Musa repudiates. Musa paid nothing, and Amina has no salvage. What are Amina's expectation damages?",
40000,[16000,24000,66000],
"LV $90,000 − CA ($66,000 − $16,000 = $50,000) = $40,000, which equals NP $24,000 + unreimbursed expenses $16,000. Reliance would be $16,000.\n\nWhy not the others: $16,000 is reliance; $24,000 is only profit; $66,000 is the total cost.")
Q(["L:Musa v. Hamilton"],"Coverage: Musa v. Hamilton / NP+UNR and GM",
"Hamilton agrees to build a hall for Musa for $480,000, with an expected labor cost of $220,000 and materials of $150,000. Musa pays $70,000, then repudiates when Hamilton has spent $20,000 on labor and $55,000 on materials. After the breach, Hamilton pays a consultant $2,000 to find a buyer for the unused materials and sells them for $18,000."+GMN,
99000,[117000,97000,110000],
"LV $480,000 − $70,000 = $410,000; OL $2,000; CA $370,000 − $75,000 = $295,000; LA $18,000: $99,000. NP+UNR: $110,000 + ($75,000 − $70,000) + $2,000 − $18,000 = $99,000.\n\nWhy not the others: $117,000 omits the resale; $97,000 omits the consultant; $110,000 is only the expected profit.")
Q(["L:Bob v. Al","S:R254","S:R262"],"Coverage: Bob v. Al / later incapacity defeats damages",
"Beth contracts to hire Carl, a security guard, for six months starting July 1 at $10,000 per month. On May 1 Beth repudiates. Carl, who would have been the performer, falls ill on June 1 and is physically unable to work until the following February, eight months later, so he could not have performed any of the contract. Carl sues Beth for total breach. Beth's replacement would have cost $15,000 per month."+" What damages should Carl recover?",
0,[60000,30000,90000],
"Beth's duty to pay damages for total breach by repudiation is discharged if it appears after the breach that Carl would have totally failed to perform his return promise (R254(1)); his incapacity would have excused him too (R262).\n\nWhy not the others: $60,000 is the contract price; $30,000 is the cost difference; $90,000 is the replacement cost.")
Q(["L:Reva"],"Coverage: Reva / fired chef GM",
"Alder Restaurant hires Ravi as chef for 24 months at $10,000 per month. It wrongfully fires him at the end of month 6, after paying all earned salary. Ravi pays a $1,500 employment-consultant fee and searches for work for six months. He then drives a limousine at $6,000 per month for the next 12 months, and incurs $4,000 of licensing and insurance expenses to do so, which he would not have incurred as a chef. Ravi hoped for a six-year relationship with Alder."+GMN,
113500,[109500,112000,108000],
"LV 18 × $10,000 = $180,000 (renewal was speculative and excluded); OL $1,500 + $4,000 = $5,500; LA 12 × $6,000 = $72,000: $180,000 + $5,500 − $72,000 = $113,500.\n\nWhy not the others: $109,500 omits the licensing expenses; $112,000 omits the consultant fee; $108,000 omits both.")
Q(["L:Morgan","S:UCC2-708"],"Coverage: Morgan / lost volume with independent order",
"Morgan sells commercial grinders to cafés for at least $5,000 each, buying each from a manufacturer with an unlimited supply for $3,200. Harbor contracts to buy three for $15,000 total. Morgan buys and delivers them, but Harbor wrongfully rejects and repudiates without paying. That same day, Riverside, a longtime customer, places an independent order for three identical grinders at $5,200 each, which it would have placed anyway. Morgan fills Riverside's order with the rejected grinders and receives $15,600. Using the general measure of damages formula, what is Morgan's loss avoided?",
0,[15600,600,9600],
"Morgan is a lost-volume seller with unlimited supply, and the Riverside sale would have occurred anyway, so it is an additional sale and not a substitute. Loss avoided is $0.\n\nWhy not the others: $15,600 is the Riverside price; $600 is the margin over the Harbor price; $9,600 is Morgan's cost.")
Q(["L:Gana"],"Coverage: Gana v. Amazon / builder with unforeseeable profit",
"Gana hires Amazon Builders to build a facility for $250,000, with a total cost of $180,000. Gana pays $70,000, and Amazon spends $90,000 before Gana unjustifiably terminates. Amazon sells unused materials for $12,000, uses other unused materials on another project to avoid $5,000 in purchases, and pays a $800 consultant to find buyers. Unknown to Gana, Amazon had a side deal with a videographer that would have earned it $15,000."+GMN,
73800,[78800,88800,73000],
"LV $250,000 − $70,000 = $180,000; OL $800; CA $180,000 − $90,000 = $90,000; LA $12,000 + $5,000 = $17,000: $73,800. The $15,000 video profit was unforeseeable and is excluded.\n\nWhy not the others: $78,800 omits the avoided purchases; $88,800 adds the unforeseeable profit; $73,000 omits the consultant fee.")
Q(["L:Michael VG"],"Coverage: Michael / VG replacement employee",
"Ardent Labs hires Mara as an AI engineer for 12 months at $14,000 per month. She quits after two months. Ardent, after a national search, hires the only qualified candidate at a reasonable $18,500 per month for the remaining ten months, and pays $400 for an ad. Mara argues the replacement is superior and that Ardent got extra value, but Ardent shows no separately measurable benefit. Ardent also renewed its insurance for $2,500, which it would have done anyway."+GMN,
45400,[45000,47900,185400],
"LV $185,000; OL $400 (the insurance would have been incurred anyway); CA $140,000; no separately measurable benefit, so LA $0: $45,400.\n\nWhy not the others: $45,000 omits the ad; $47,900 adds the insurance; $185,400 omits the cost avoided.")
Q(["L:Lila"],"Coverage: Lila / principal fired",
"A school district hires Lila as principal for 24 months at $8,000 per month. It wrongfully fires her after eight months. She pays a reasonable $1,800 recruiter fee, and after six months of unsuccessful search declines a teaching job at $5,000 per month with materially lower responsibility and status. She also pays $1,200 for a gym membership that she would have bought anyway."+GMN,
129800,[128000,131000,49800],
"LV 16 × $8,000 = $128,000; OL $1,800; LA $0 because the inferior job need not be accepted; the gym membership would have been paid anyway: $129,800.\n\nWhy not the others: $128,000 omits the recruiter fee; $131,000 adds the gym; $49,800 subtracts the declined job.")
Q(["L:IBM"],"Coverage: IBM v. Suluku / owner v. contractor",
"Suluku hires IBM to build a garage for $90,000, paying $35,000. IBM repudiates. A consultant paid $1,500 helps Suluku find a replacement. Most local contractors would charge $66,000 to finish, but Ani agrees to finish at a reasonable $58,000 and completes it. The completed garage increases the property's value by $110,000. Suluku incurs a $9,000 flat attorney's fee, and the contract is silent on fees."+GMN,
4500,[12500,3000,13500],
"LV is the reasonable replacement cost of $58,000; OL $1,500; CA $90,000 − $35,000 = $55,000: $4,500. The attorney's fee is not recoverable under the American rule.\n\nWhy not the others: $12,500 uses the $66,000 quote; $3,000 omits the consultant; $13,500 adds the attorney's fee.")
Q(["L:Breaching RE Buyer","C:Crabby's"],"Coverage: Breaching RE Buyer / seller's recovery",
"On June 1, Seller contracts to sell a house to Buyer for $350,000, with closing on September 1. Buyer refuses to close. On September 2, Seller spends $800 to relist the house and sells it on February 2 for $360,000. The house's fair market value was $320,000 on September 1 and $360,000 on February 2. Buyer argues that there are no damages because the final sale price exceeded the contract price."+GMN,
30800,[30000,800,29200],
"LV $350,000 − $320,000 = $30,000, measured at the time of breach; OL $800: $30,800. The later sale price is irrelevant.\n\nWhy not the others: $30,000 omits the relisting cost; $800 reflects only the relisting cost; $29,200 subtracts it.")
Q(["S:UCC2-708"],"Coverage: UCC 2-708(1) market-contract difference",
"Larch Mills contracts to sell 1,000 tons of wheat to Birch Baking for $40,000, delivery on October 1. Birch repudiates before delivery. On October 1, the market price at the place of tender is $33,000 for 1,000 tons. Larch is not a lost-volume seller, resells the wheat the following month for $35,000, and incurs $500 in reasonable incidental costs. What does Larch recover under UCC 2-708(1)?",
7500,[5500,7000,40000],
"Under UCC 2-708(1), damages are the contract price minus the market price at the time and place of tender ($7,000), plus incidental damages ($500) = $7,500; the later resale price is not the measure.\n\nWhy not the others: $5,500 uses the resale price; $7,000 omits the incidental damages; $40,000 is the contract price.")
