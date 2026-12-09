L1="""This is the fact pattern for questions A-G only.

Nadia Okafor has lived in Columbus, Ohio, for eleven years and intends to stay. She owns a bakery in Columbus that she has operated for fifteen years and that employed nine people. In March, a fire destroyed the bakery. Fire investigators concluded that the fire started in a commercial convection oven that Nadia bought two years ago from Kestrel Appliance, Inc. Kestrel is incorporated in Delaware and has its corporate headquarters in Pittsburgh, Pennsylvania. It has no office in Ohio, but two Kestrel sales representatives live in Ohio and call on restaurants and bakeries throughout the state, and Kestrel runs weekly radio advertisements in the Columbus market. A Kestrel representative sold this oven to Nadia at her bakery, and she used the gas-fired unit every morning until the fire. The fire marshal's report ran to forty pages.

Kestrel assembled the oven at its plant in Indiana. The gas valve inside it was made by Valdez Controls, Inc., a Michigan corporation headquartered in Detroit. Valdez sold the valve to Kestrel in Indiana. Valdez has never advertised in Ohio and has no Ohio customers other than the people who buy Kestrel ovens. Valdez's president has testified that Valdez sells valves to about forty appliance manufacturers across the country and has no control over where they sell their finished products. An internal Valdez memo states that the company "knew Kestrel sold ovens in all Midwestern states, including Ohio."

Nadia sued Kestrel and Valdez in the Franklin County Court of Common Pleas, an Ohio state court in Columbus. Her complaint asserts a state-law products liability claim for $400,000 against each defendant. It also asserts a $30,000 claim against Kestrel alone for unpaid fees under a service agreement, which has nothing to do with the fire. She asserts no federal claim. Kestrel timely filed a notice of removal to federal court, and Valdez consented. Nadia moved to remand, arguing that Kestrel is an Ohio citizen because it employs people in Ohio and advertises there.

Kestrel's first filing in federal court was a Rule 12 motion to dismiss for lack of personal jurisdiction in Ohio, which the court denied. Valdez's first filing was a Rule 12(b)(6) motion to dismiss for failure to state a claim, which the court also denied. Two months later, Valdez moved to dismiss for lack of personal jurisdiction in Ohio.

Kestrel then answered and filed a third-party complaint against Brandt Electric, Inc., a corporation incorporated in Ohio with its headquarters in Dayton. Brandt has been in business for twenty years and employs about thirty electricians, all in the Dayton area. Brandt installed the gas line that feeds the oven in Nadia's bakery. Kestrel alleges that if it is liable to Nadia, Brandt must reimburse Kestrel for up to $400,000 in contribution, because Brandt's faulty installation helped cause the fire. Nadia then amended her complaint to assert a $400,000 negligence claim directly against Brandt, arising from the same fire. Brandt answered Kestrel's third-party complaint and asserted a counterclaim against Kestrel for $10,000 that Kestrel owes Brandt on an invoice for electrical work Brandt did at Kestrel's Pittsburgh offices, which has nothing to do with the fire."""

Q('A · remand: citizenship and forum-defendant rule',L1,"A. How should the court rule on Nadia's motion to remand?",
"Deny it, because Kestrel is a citizen of Delaware and Pennsylvania only, complete diversity exists, and no defendant is an Ohio citizen.",
["Grant it, because a corporation is a citizen of every state where it employs people and advertises, so Kestrel is an Ohio citizen.",
"Grant it, because removal requires a federal question in the plaintiff's complaint, and Nadia pleaded only state-law claims.",
"Grant it, because a plaintiff who sues in her home state's court cannot be forced into federal court.",
"Deny it, but only because both defendants joined in the removal and the case belongs in the federal court in Pittsburgh."],
"Answer: @\n\nOutline rows 9, 18-20: a corporation is a citizen of its state of incorporation + headquarters (max two). Nadia (Ohio) is diverse from Kestrel (DE, PA) and Valdez (MI); no defendant is from Ohio, so the forum-defendant rule does not apply. The case goes to the federal district covering the Franklin County court, not Pittsburgh.")

Q('B · amount: unrelated claim against one defendant',L1,"B. Does the federal court have subject matter jurisdiction over Nadia's $30,000 claim against Kestrel?",
"Yes, because a plaintiff suing one defendant may add all of her claims, related or not, to exceed $75,000, so the claim has its own diversity basis and needs no supplemental jurisdiction.",
["No, because the claim is unrelated to the fire and falls outside §1367(a).",
"No, because the claim is for less than $75,000 and fails independently of every other claim.",
"Yes, because Rule 18 allows a plaintiff to add any claim against a defendant, so jurisdiction is automatic.",
"Yes, but only if the court exercises its discretion under §1367(c) to keep an unrelated claim."],
"Answer: @\n\nOutline row 7: one plaintiff v. one defendant adds all claims, even unrelated ones ($400,000 + $30,000 against Kestrel). Rule 18 only passes step 1 (Joinder row 3, Decision Tree B2.2). Supplemental jurisdiction and §1367(c) are not needed.")

Q('C · specific PJ over Kestrel',L1,"C. How should the court have ruled on Kestrel's motion to dismiss for lack of personal jurisdiction?",
"Deny it, because Kestrel's own acts in Ohio (representatives, radio advertising, selling this oven there) show purposeful availment, the claim arises from that sale, and Ohio has an interest.",
["Grant it, because Kestrel is not at home in Ohio, and general jurisdiction is the only basis available for a nonresident corporation.",
"Grant it, because jurisdiction lies only in Delaware and Pennsylvania, the states of Kestrel's citizenship.",
"Deny it, because Kestrel's sales representatives live in Ohio, so its contacts are continuous and systematic and it is at home there.",
"Deny it, because the fire was foreseeable harm in Ohio, which by itself satisfies purposeful availment."],
"Answer: @\n\nOutline rows 29-31, 34-37: Kestrel is not at home in Ohio (Daimler), but specific jurisdiction works: PA (reps, ads, the sale itself), arising out of (this oven sold to Nadia), interest (P is from Ohio, tort in Ohio), reasonableness. Foreseeability alone is not availment.")

Q('D · Valdez: waiver of the PJ defense',L1,"D. How should the court rule on Valdez's later motion to dismiss for lack of personal jurisdiction?",
"Deny it as waived, because the PJ defense was omitted from Valdez's first Rule 12 motion, even though Valdez's facts (knowledge only) might otherwise have defeated jurisdiction.",
["Grant it, because Valdez only knew that Kestrel sold ovens in Ohio, so it did not purposefully avail itself of Ohio.",
"Grant it, because lack of personal jurisdiction, like lack of subject matter jurisdiction, may be raised at any time before judgment.",
"Deny it, because the denial of the Rule 12(b)(6) motion also decided personal jurisdiction.",
"Grant it, because a Rule 12(b)(6) motion is not one of the defenses that must be raised first, so it does not trigger waiver of PJ."],
"Answer: @\n\nOutline row 47: Rule 12(g)(2) and (h)(1): PJ, venue, process and service are LOST if omitted from the first Rule 12 motion. Only SMJ is never waived, and (6) and (7) survive. Each ground is independent (Quill example).")

Q('E · impleader of Brandt: SMJ',L1,"E. Does the federal court have subject matter jurisdiction over Kestrel's third-party claim against Brandt?",
"Yes, because Brandt owes Kestrel contribution if Kestrel loses, Kestrel (Delaware and Pennsylvania) is diverse from Brandt (Ohio) over more than $75,000, and §1367(b) does not limit a defendant's impleader.",
["No, because Brandt is an Ohio citizen like Nadia, and that destroys complete diversity for the whole case.",
"No, because a third-party claim requires a federal question.",
"Yes, but only if Nadia consents to Brandt's joinder.",
"No, because Brandt is a joint tortfeasor, and joint tortfeasors cannot be impleaded."],
"Answer: @\n\nOutline rows 15, 55 and Joinder row 7: impleader requires the third party to owe the defendant (contribution here); the defendant's own claim has its own diversity and is also supplemental. Diversity is checked claim by claim (Decision Tree B2.2).")

Q('F · plaintiff\'s claim against the impleaded party',L1,"F. Does the federal court have subject matter jurisdiction over Nadia's amended negligence claim against Brandt?",
"No, because this is a diversity-only case, Nadia is a plaintiff, Brandt was brought in under Rule 14, and Nadia and Brandt are both Ohio citizens, so §1367(b) bars supplemental jurisdiction.",
["Yes, because the claim arises from the same fire, so it is within §1367(a), and §1367(b) applies only to parties joined under Rule 19.",
"Yes, because once Brandt is a properly impleaded party, any party may assert supplemental claims against it.",
"No, because Rule 14 allows only a defendant to assert claims against a third-party defendant, and a plaintiff may never do so.",
"Yes, because Kestrel's impleader claim is within supplemental jurisdiction, and Nadia's claim rides along with it."],
"Answer: @\n\nOutline row 15 (Rachel PA v. Monica IL, Monica impleads Joey PA): the plaintiff's related claim against a party someone else impleaded is barred in a diversity-only case when it breaks diversity. Nadia's claim against Brandt has no independent basis (Ohio v. Ohio).")

Q('G · third-party defendant\'s unrelated counterclaim',L1,"G. What is the likely fate of Brandt's $10,000 counterclaim against Kestrel for the unpaid invoice?",
"It is dismissed for lack of subject matter jurisdiction: Brandt and Kestrel are diverse, but $10,000 does not exceed $75,000 and the claim is unrelated to the fire, so there is no supplemental jurisdiction.",
["It is heard, because a counterclaim by a third-party defendant is always compulsory, so supplemental jurisdiction applies.",
"It is heard, because the parties are diverse, and a counterclaim's amount is irrelevant to jurisdiction.",
"It is heard, because Brandt is already a party and §1367(b) does not limit a defendant's claims.",
"It is dismissed, because a third-party defendant may not assert any counterclaim against the defendant who impleaded it."],
"Answer: @\n\nOutline row 56 and Joinder row 8: the impleaded party may counterclaim, related or not, but the claim needs SMJ: FQ, diversity, or supplemental if related. This one is unrelated and under the amount. Brandt may refile it in state court.")

L2="""This is the fact pattern for questions H-N only.

Casper Odegaard is a citizen of Norway. Six years ago he moved to Duluth, Minnesota, on a green card. He owns a house in Duluth, works there as a mechanic, and plans to live in Minnesota permanently. He had worked in the United States for six years without any workplace injury. Last June, after his regular employer's slow season began, he took a temporary job through a staffing agency in Gary, Indiana, that paid higher wages than his Duluth job. On his second day, a forklift tipped over at a Gary warehouse and crushed his leg. He spent four months in a Gary hospital and then returned to Duluth for rehabilitation, where he has been unable to work. The warehouse is run by Brightline Logistics, Inc., a Delaware corporation headquartered in Chicago, Illinois, that operates four warehouses in Indiana, Illinois and Wisconsin and employs about 2,000 people, roughly forty of whom live in Minnesota and commute to its Wisconsin warehouse. The forklift was made by Torrance Machinery, Inc., an Ohio corporation headquartered in Toledo, using a hydraulic lift cylinder made by Hollis Parts, Inc., another Ohio corporation headquartered in Toledo. Torrance sells forklifts only through dealers in the Midwest and does not market in Indiana. It shipped this forklift to Gary after Brightline's purchasing manager phoned Toledo and ordered it, and a Torrance technician traveled to the Gary warehouse twice to service it.

Brightline sends recruiters to job fairs in Duluth and Minneapolis every spring to hire drivers for its Midwest routes. Odegaard did not meet Brightline at a job fair and was hired through the Gary staffing agency. Torrance has never sent anyone to Minnesota, has no Minnesota customers, has never advertised there, and owns no property there. Minnesota's long-arm statute reaches defendants to the full extent allowed by the Constitution.

Odegaard filed suit in the United States District Court for the District of Minnesota, claiming $300,000 for negligence under state law against Brightline and Torrance. He filed the complaint thirty months after the accident. Minnesota law bars personal injury suits filed more than two years after the injury, and no Federal Rule of Civil Procedure sets a limitations period.

On March 1, Odegaard mailed Brightline a request to waive service, and Brightline signed the waiver. On March 10, a process server handed the complaint and summons to Torrance's president at Torrance's Toledo headquarters, and Torrance did not waive service. Brightline's first filing was a Rule 12 motion to dismiss for improper venue and lack of personal jurisdiction. Torrance's first filing, made on March 28, was a Rule 12 motion arguing only that service of process was insufficient, which the court denied. Torrance then moved to dismiss for lack of personal jurisdiction. Torrance later filed a third-party complaint against Hollis for indemnity if Torrance is held liable. Finally, Odegaard moved to amend his complaint to add Dale Mercer, a forklift operator who was working at the warehouse that day and who is domiciled in Minnesota, as a defendant on the same negligence claim."""

Q('H · venue in D. Minn.',L2,"H. How should the court rule on Brightline's motion to dismiss for improper venue?",
"Grant it, because the defendants live in different states, so residence venue fails, and a substantial part of the events occurred in Indiana, so the fallback is unavailable; the court may dismiss or transfer.",
["Deny it, because venue is proper in the district where the plaintiff lives.",
"Deny it, because both defendants are subject to personal jurisdiction in Minnesota, which makes venue proper under §1391(b)(3).",
"Grant it, but the court must dismiss and may not transfer, because transfer is available only when venue is proper.",
"Deny it, because venue is proper in any district where any defendant does business."],
"Answer: @\n\nOutline rows 44-45: Brightline (DE, IL) and Torrance (OH) are from different states, so step 1 is out. Step 2: Indiana is where the events happened, so (b)(3) is unavailable. Improper venue = 12(b)(3) dismissal or a §1406(a) transfer to a proper federal district.")

Q('I · PJ over Brightline in Minnesota',L2,"I. How should the court rule on Brightline's motion to dismiss for lack of personal jurisdiction in Minnesota?",
"Grant it: Brightline's job fairs show purposeful availment, but the claim does not arise out of those contacts, and Brightline is not at home in Minnesota.",
["Deny it, because Brightline's recruiting in Minnesota shows purposeful availment, and any one such act supports jurisdiction over every claim.",
"Deny it, because Minnesota has an interest in a case brought by a Minnesota domiciliary, which is enough for specific jurisdiction.",
"Grant it, because a corporation recruiting in Minnesota lacks purposeful availment, since it merely sought workers.",
"Deny it, because Brightline employs Minnesota residents and so is at home in Minnesota."],
"Answer: @\n\nOutline row 34: purposeful availment without arising out of = no specific PJ (the law-fair recruiter example). Interest and reasonableness are present but cannot save it. Brightline is at home only in Delaware and Illinois (row 31).")

Q('J · Torrance: later PJ motion',L2,"J. How should the court rule on Torrance's later motion to dismiss for lack of personal jurisdiction?",
"Deny it as waived, because Torrance omitted the PJ defense from its first Rule 12 motion, which raised only insufficient service, even though Torrance had no Minnesota contacts.",
["Grant it, because Torrance has no Minnesota contacts, and a defendant with no contacts can never be sued there.",
"Grant it, because the first motion raised service, which is part of the personal jurisdiction defense.",
"Deny it, because Torrance technicians traveled to Indiana, which gives Minnesota jurisdiction.",
"Grant it, because lack of personal jurisdiction can be raised any time before trial."],
"Answer: @\n\nOutline row 47 (Quill example): the first motion raised only service, so the later PJ and venue objections are waived. Waiver applies even where the objection would have won on the merits.")

Q('K · timing of the response',L2,"K. Which statement about the time to respond is correct?",
"Brightline waived service, so it has 60 days from March 1, when the request was sent; Torrance did not waive, so it had 21 days from March 10, and its March 28 motion was timely.",
["Brightline has 21 days from March 1, and Torrance had 60 days from March 10.",
"Both defendants have 60 days from March 10, because both were served with the complaint that day.",
"Brightline has 60 days from the date the complaint was filed, and Torrance had 21 days from the date the complaint was filed.",
"Brightline's waiver means no response is due, and Torrance's March 28 motion was late."],
"Answer: @\n\nOutline row 42 (★ ADDED 12/9): if service is not waived, 21 days after service (March 10 + 21 = March 31); if waived, 60 days (U.S. defendant) from when the waiver request was sent (March 1 + 60 = April 30).")

Q('L · Hollis: impleader of a same-state defendant',L2,"L. Does the federal court have subject matter jurisdiction over Torrance's third-party claim against Hollis?",
"Yes, because Hollis owes Torrance indemnity if Torrance loses, the claim is within supplemental jurisdiction as part of the same case, and §1367(b) does not limit a defendant's impleader, even though Torrance and Hollis are both Ohio citizens.",
["No, because Torrance and Hollis are both Ohio citizens, so there is no diversity between them and no other basis.",
"No, because a third-party claim between parties of the same state destroys complete diversity for the whole case.",
"Yes, but only because the claim independently satisfies diversity.",
"No, because §1367(b) bars supplemental jurisdiction over any claim by a defendant against a nondiverse party."],
"Answer: @\n\nOutline rows 15, 55 and Joinder row 7: a defendant's impleader is supplemental (§1367(a)) and §1367(b) does not limit defendants (MetroFord, both MI defendants). Diversity is claim by claim.")

Q('M · adding Mercer (same state as a green-card plaintiff)',L2,"M. What is the likely result of Odegaard's proposed amendment adding Mercer as a defendant?",
"The amendment fails for lack of SMJ: Rule 20 allows it, but Odegaard, domiciled in Minnesota, and Mercer are both Minnesota citizens, and §1367(b) bars a plaintiff's claim against a Rule 20 party in a diversity-only case.",
["The amendment is allowed, because Odegaard is a citizen of Norway, so he is diverse from every U.S. defendant.",
"The amendment is allowed, because the claim against Mercer arises from the same accident, so §1367(a) applies.",
"The amendment is denied, because Rule 20 does not allow joinder of defendants who share a state with the plaintiff.",
"The amendment is allowed, because §1367(b) restricts only claims by defendants."],
"Answer: @\n\nOutline rows 8, 15 and 33: a green-card holder domiciled in the same state as the opposing U.S. party is not diverse. Rule 20 is met (step 1), but SMJ fails at step 2: diversity is missing, and §1367(b) blocks supplemental jurisdiction (Karen v. Erin + Jim).")

Q('N · Erie: statute of limitations',L2,"N. Assume the case could otherwise proceed in federal court. How should the court treat Minnesota's two-year limitations period?",
"Apply it and bar the claim, because no Federal Rule covers limitations and ignoring the state period would change the outcome from state court (Guaranty Trust).",
["Disregard it, because statutes of limitations are procedural and a federal court applies federal procedure.",
"Apply it only if Odegaard is a Minnesota citizen.",
"Apply federal common law, because the case is in federal court.",
"Disregard it, because no Federal Rule of Civil Procedure sets a limitations period, so the federal court is free to choose."],
"Answer: @\n\nOutline rows 70-75 (Decision Tree G4): with no Federal Rule on point, ask whether ignoring the state rule would change the outcome and invite forum shopping. A statute of limitations is state law (Guaranty Trust v. York).")
