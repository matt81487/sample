QS=[]
def Q(t,f,q,c,w,e): QS.append(dict(kind='flex',t=t,f=f,q=q,c=c,w=w,e=e))
def QF(t,f,q,ch,L,e): QS.append(dict(kind='fix',t=t,f=f,q=q,ch=ch,L=L,e=e))
def Qs(t,stem,c,w,e): Q(t,None,stem,c,w,e)
def QFs(t,stem,ch,L,e): QF(t,None,stem,ch,L,e)
# ===== M1: insurance proceeds (interpleader, 19, 24) =====
f="""This is the fact pattern for the next four questions.

Gerald Pike died in March. He left a $500,000 life insurance policy issued by Orion Life Insurance Company, which is incorporated in Connecticut and has its headquarters in Hartford. The policy names the beneficiary as "my wife." Gerald's first wife, Carla, who lives in Ohio, says that their divorce, obtained by Gerald in another country, was never valid, so that she is still his wife. Gerald's second wife, Bianca, who lives in Kentucky, says that she is the wife that the policy meant. Lakeside Bank, which is incorporated in Ohio with its headquarters in Columbus, holds an assignment that Gerald signed giving the bank the first $100,000 of any policy proceeds as security for a loan. Orion does not want to decide who is entitled to the money and fears that it will be made to pay more than once."""
Q('7-1 · Orion: which tool',f,"Which procedural device is best suited to Orion's concern?",
 "Interpleader under Rule 22, in which Orion deposits the proceeds with the court, joins Carla, Bianca and Lakeside as defendants, and asks the court to decide who is entitled to them, even if Orion denies owing any of them money.",
 ["Impleader under Rule 14, in which Orion brings in Bianca and Carla as third-party defendants because each may be liable to Orion for the proceeds that Orion owes the other.",
  "Intervention as of right under Rule 24(a), in which Orion asks the court's permission to join the claimants' lawsuit because its interest in the policy proceeds is at risk.",
  "A motion to dismiss under Rule 12(b)(7), in which Orion argues that Carla cannot sue unless Bianca and Lakeside are also joined as plaintiffs in her case.",
  "A counterclaim under Rule 13(a), in which Orion sues each claimant for the return of money that it never paid to any of them."],
 "Answer: @\n\nInterpleader protects a stakeholder who may face double or multiple liability. Rule 22 lets the stakeholder join the claimants and deposit the property with the court, even if the stakeholder denies liability in whole or in part. Impleader is for a party who may owe the defendant, which is not what these claimants do.")
Q('7-2 · Orion: SMJ for the interpleader',f+"\n\nAssume Orion files the interpleader action in federal court in Ohio under Rule 22, joining Carla, Bianca and Lakeside, and that no federal statute applies other than the general diversity statute.",
 "Does the federal court have subject matter jurisdiction over the action?",
 "Yes, because Orion (Connecticut) is diverse from Carla (Ohio), Bianca (Kentucky) and Lakeside (Ohio), and the $500,000 exceeds $75,000, so diversity jurisdiction exists on its own, since Rule 22 only provides a joinder device.",
 ["Yes, because Rule 22 itself gives the federal court jurisdiction over every interpleader, so diversity does not need to be checked.",
  "No, because Carla and Lakeside are both Ohio citizens, so there is no diversity among the claimants, and diversity among the claimants is required.",
  "No, because a stakeholder who denies liability to any claimant cannot be a plaintiff in federal court.",
  "Yes, but only if the claimants are all citizens of the same state as the stakeholder."],
 "Answer: @\n\nJoinder rules never supply subject matter jurisdiction. Here the stakeholder is diverse from each claimant and the amount is over $75,000. (Statutory interpleader under §1335 relaxes the diversity rule, but this question assumes it does not apply.)")
Q('7-3 · Carla sues Orion alone',f+"\n\nAssume that instead Carla sues only Orion in state court for the proceeds, and Orion moves to dismiss under Rule 12(b)(7) for failure to join Bianca under Rule 19.",
 "Which statement best describes the issue the court must decide?",
 "Whether Bianca could be joined and whether her absence would expose Orion to inconsistent or duplicative obligations on the same policy, in which case she is likely a required party who should be added.",
 ["Whether Bianca consents to being joined, because a person cannot be added to a lawsuit unless she agrees to become a party.",
  "Whether Carla's claim exceeds $75,000, because a Rule 19 motion can be brought only in a diversity case.",
  "Whether Orion has filed a counterclaim against Carla, because Rule 12(b)(7) is available only after a counterclaim has been filed.",
  "Whether Bianca is a joint wrongdoer, because Rule 19 applies only to people who share liability for the same injury."],
 "Answer: @\n\nRule 19 (used through Rule 12(b)(7)) asks whether the absent person can be joined and whether the defendant faces inconsistent or duplicative obligations without her. Two claimants to one policy fit that, so the usual result is joinder, with dismissal only if she cannot be joined.")
Q('7-4 · Lakeside intervenes',f+"\n\nAssume that Carla and Bianca are already litigating over the proceeds in federal court, and Lakeside makes a timely motion to intervene as of right under Rule 24(a).",
 "Which statement best describes what Lakeside must show?",
 "That it has an interest in the property that is the subject of the action, that deciding the case could impair its ability to protect that interest, and that the existing parties do not adequately represent it.",
 ["Only that it is a citizen of a different state from both Carla and Bianca, because intervention depends on diversity.",
  "Only that its interest is in the same policy, because anyone who is interested in the subject of a suit may intervene as of right.",
  "That Carla and Bianca both consent, because intervention can happen only with the agreement of all the parties.",
  "That it shares a common question of law or fact with the main action, because that is the test for intervention as of right."],
 "Answer: @\n\nIntervention as of right requires a timely motion, an interest in the subject of the suit, that the outcome may impair that interest, and that the existing parties do not adequately represent it. A common question of law or fact is the test for permissive intervention.")
# ===== M2: forum clause =====
f="""This is the fact pattern for the next four questions.

Trident Software, Inc. is incorporated in Delaware and has its headquarters in San Jose, California. In 2023 it licensed a hospital scheduling system to Birch Hospital Group, Inc., which is incorporated in Georgia and has its headquarters in Atlanta. The license, signed in Atlanta, states that any dispute "shall be brought only in the state or federal courts located in Nevada," and that "each party consents to the jurisdiction of those courts." Birch has never had an office, employee or customer in Nevada, and neither party performed any part of the license there. Trident later claims that Birch copied the software for use in additional hospitals and that Quill Consulting, Inc., a Georgia company that is not a party to the license, helped Birch to do so. Quill has never done any business in Nevada. Trident wants to sue Birch and Quill together for $2,000,000 in the United States District Court for the District of Nevada. Nevada's long-arm statute provides that jurisdiction exists over a person who "transacts business in this State or commits a tortious act in this State.\""""
Q('7-5 · Birch: consent v. long-arm',f,"Birch moves to dismiss for lack of personal jurisdiction. Which statement is most accurate?",
 "The forum clause is a valid consent to the constitutional part of the analysis, but it cannot override the long-arm statute, so the court must still decide whether Nevada's statute applies to Birch.",
 ["The motion must be denied, because a clause in which a party consents to a forum replaces both the long-arm statute and the constitutional requirements.",
  "The motion must be granted, because a clause cannot supply personal jurisdiction when the defendant has no contacts with the forum state.",
  "The motion must be denied, because a federal court is not bound by the long-arm statute of the state in which it sits.",
  "The motion must be granted, because a forum clause is only evidence of the parties' convenience and has no legal effect."],
 "Answer: @\n\nA choice-of-forum clause is usually enforced, and consent covers the constitutional question, but consent cannot override a state's long-arm statute. A federal court normally borrows the forum state's long-arm statute, so the statute must still reach the defendant.")
Q('7-6 · Quill',f,"Quill moves to dismiss for lack of personal jurisdiction. Which of the following is the likeliest outcome?",
 "The motion would likely be granted, because Quill never agreed to the clause and has no contacts with Nevada, and the fact that its alleged co-defendant consented does not bind Quill.",
 ["The motion would likely be denied, because Quill helped a party that consented to Nevada's jurisdiction, and a defendant is bound by its partner's consent.",
  "The motion would likely be denied, because Trident's claim is large, and large claims create jurisdiction in any state that the plaintiff chooses.",
  "The motion would likely be denied, because Quill is a Georgia company and Georgia and Nevada both have long-arm statutes.",
  "The motion would likely be granted, because a company can be sued only in the state where it is incorporated."],
 "Answer: @\n\nPersonal jurisdiction is analyzed separately for each defendant. Consent binds the parties to the clause, and Quill is not one of them. Quill has no purposeful contacts with Nevada.")
Q('7-7 · SMJ with a Delaware and California company',f,"Does the federal court have subject matter jurisdiction over Trident's state-law claim against Birch for $2,000,000?",
 "Yes, because Trident is a citizen of Delaware and California, Birch is a citizen of Georgia, so no plaintiff shares a state with a defendant, and the amount exceeds $75,000.",
 ["No, because Trident is a citizen of California, and its claim concerns software used in hospitals located in California.",
  "No, because Trident is a citizen of only Delaware, and Birch's contacts with Delaware are not enough for diversity.",
  "Yes, because the forum clause gives the Nevada court subject matter jurisdiction over any dispute between the parties.",
  "Yes, because a corporation is a citizen of the state in which its business causes the dispute."],
 "Answer: @\n\nA corporation is a citizen of its state of incorporation and the state of its principal place of business (at most two). Trident is a citizen of Delaware and California, and Birch of Georgia. Parties cannot create subject matter jurisdiction by agreement.")
Q('7-8 · waiver of service timing',f+"\n\nTrident mails Birch a request to waive service on June 1. Birch signs and returns the waiver on June 10, and the waiver is filed with the court on June 15. Birch has not yet been formally served.",
 "By what date must Birch respond to the complaint?",
 "By July 31, which is 60 days after June 1, the date the request for waiver was sent, because Birch is a defendant in the United States who waived service.",
 ["By June 22, which is 21 days after June 1, because the time to respond is 21 days from the date of the request regardless of waiver.",
  "By August 9, which is 60 days after June 10, because the period runs from the date the waiver is signed.",
  "By August 14, which is 60 days after June 15, because the period runs from the date the waiver is filed.",
  "By July 1, which is 30 days after June 1, because a waiver shortens the time to respond."],
 "Answer: @\n\nA defendant who waives service has 60 days from the date the request was sent (for a defendant in the United States), instead of 21 days from formal service. Counting from signing or filing is the trap.")
# ===== M3: Gulf Freight =====
f="""This is the fact pattern for the next four questions.

Marcus Delgado, a citizen of Texas, drove a truck for Gulf Freight, Inc., which is incorporated in Delaware. All of Gulf's officers direct and control its operations from its headquarters in Houston, Texas. Marcus says that Gulf refused to pay him overtime and fired him after he complained. He sues Gulf in the 190th District Court in Harris County, Texas, a state court in Houston, for $120,000 in unpaid wages and for retaliation, based only on Texas law. Gulf was served on August 3. Houston is in the Southern District of Texas. Gulf's records are kept at a warehouse in Dallas, which is in the Northern District of Texas."""
Q('7-9 · Gulf: removal on diversity',f,"Can Gulf remove the case to federal court on the basis of diversity?",
 "No, because Gulf is a citizen of both Delaware and Texas, so it shares Texas citizenship with Marcus, and diversity is not complete.",
 ["Yes, because Gulf is incorporated in Delaware, and a corporation is a citizen only of its state of incorporation.",
  "Yes, because Gulf is a defendant, the amount exceeds $75,000, and defendants may remove any case based on state law.",
  "No, because a defendant may remove only to a federal court in the state where it is incorporated.",
  "No, because a case based only on state law can be removed only if the plaintiff agrees."],
 "Answer: @\n\nA corporation is a citizen of its state of incorporation and the state of its principal place of business (nerve center). Gulf's nerve center is in Texas, so there is no diversity.")
Q('7-10 · Gulf: amended federal claim',f+"\n\nAssume Marcus amends his complaint to add a claim under a federal wage statute, while keeping his Texas claims.",
 "Can Gulf now remove the case, and if so, where?",
 "Yes, because the complaint now contains a federal claim, which gives federal question jurisdiction, and the case is removed to the United States District Court for the Southern District of Texas, which covers Harris County.",
 ["No, because Gulf is a citizen of Texas and was sued in its home state, and a home-state defendant can never remove.",
  "Yes, but the case may be removed only to the Northern District of Texas, because that is where Gulf's records are kept.",
  "No, because the federal claim is joined with state claims, and a case with any state-law claim cannot be removed.",
  "Yes, but only if Marcus consents to the removal, because he chose the state court."],
 "Answer: @\n\nA federal question in the plaintiff's own complaint supports removal under the same standard as filing in federal court. The bar on removal by a home-state defendant applies only to diversity removals. Removal goes to the federal district that covers the state court.")
Q('7-11 · Gulf: state claims after removal',f+"\n\nAssume Marcus amends to add the federal claim and Gulf removes the case. Marcus's Texas retaliation claim arises from the same firing.",
 "Which statement best describes the court's power over the Texas claims?",
 "The court has supplemental jurisdiction over the related Texas claims under §1367(a), and §1367(b) does not apply because diversity is not the basis, though the court may decline under §1367(c).",
 ["The court has no power over the Texas claims, because supplemental jurisdiction cannot be used in a case that was removed.",
  "The court must dismiss the Texas claims, because Marcus and Gulf are both Texas citizens, and there is no diversity.",
  "The court must hear the Texas claims, because §1367(c) does not allow a court to decline jurisdiction over a claim in a removed case.",
  "The court has jurisdiction over the Texas claims only if each one exceeds $75,000."],
 "Answer: @\n\nSupplemental jurisdiction applies to related claims in any case within original jurisdiction, including a removed federal question case. Section 1367(b) only limits cases founded solely on diversity, and §1367(c) gives the court discretion.")
Q('7-12 · Gulf: transfer after removal',f+"\n\nAssume the case is properly removed to the Southern District of Texas, and Gulf moves to transfer it to the Northern District of Texas because its records and witnesses are in Dallas.",
 "Which statement is most accurate?",
 "The court may transfer the case under §1404(a) if the Northern District is a district where the case could have been brought and the transfer is more convenient and in the interest of justice, even though the current venue is proper.",
 ["The court may not transfer the case, because a case that has been removed must stay in the court where it landed.",
  "The court may only dismiss the case under Rule 12(b)(3), because venue in the Southern District is improper after removal.",
  "The court may transfer the case to a state court in Dallas, because that is where the records are kept.",
  "The court must apply forum non conveniens, because Texas is the only state with a connection to the case."],
 "Answer: @\n\nTransfer under §1404(a) is available among federal districts even if venue is proper, to a district where the case could have been brought or to which the parties consent. A federal court cannot transfer to a state court.")
# ===== M4: Erie =====
f="""This is the fact pattern for the next four questions.

Alma Reyes, a citizen of Illinois, sues Pinnacle Tools, Inc., a citizen of Michigan, in the United States District Court for the Northern District of Illinois, claiming $400,000 for emotional distress and physical harm that she says Pinnacle caused by intentionally misrepresenting the safety of a ladder. The only basis for federal jurisdiction is diversity. The Illinois Supreme Court has held that to recover for intentional infliction of emotional distress a plaintiff must prove conduct that is extreme and outrageous. There is no federal statute or Federal Rule on that issue. Illinois requires that service on an individual be made by delivering the papers into the defendant's hands, but Federal Rule 4(e)(2)(B) allows leaving the papers at the defendant's home with a person of suitable age who lives there. Alma serves Pinnacle's president, Paul Ames, a Michigan resident, by leaving the papers with his wife at their home in Michigan. Pinnacle argues about which choice-of-law rules apply, because the ladder was bought in Wisconsin and the injury occurred in Indiana."""
Q('7-13 · Erie: extreme and outrageous',f,"Pinnacle argues that the court should require Alma to prove the extreme and outrageous standard set by the Illinois Supreme Court. How should the court treat that argument?",
 "The court should apply the Illinois standard, because the rule defines what conduct is actionable, so its purpose is substantive, and a federal court sitting in diversity applies state substantive law, including the decisions of the state's highest court.",
 ["The court should apply a federal common law standard of outrageous conduct, because Erie requires federal courts to develop their own rules for tort claims.",
  "The court should disregard the Illinois decision, because only statutes enacted by the state legislature count as state law under Erie.",
  "The court should apply the Illinois standard only if Pinnacle is a citizen of Illinois, because a state's tort rules bind only its own citizens.",
  "The court should treat the standard as procedural, because it concerns how a claim is proved, and apply the Federal Rules of Civil Procedure."],
 "Answer: @\n\nThe purpose test asks why the rule exists. A rule that defines the cause of action is substantive, so state law applies. State substantive law includes state statutes and the decisions of the state's highest court. There is no federal general common law.")
Q('7-14 · Erie: Hanna and service',f,"Pinnacle moves to dismiss because service was not made by the Illinois in-hand method. Which statement best describes the result?",
 "The court should apply Rule 4(e)(2)(B), because a valid Federal Rule that directly covers the point controls over a conflicting state rule, and Erie has never been used to void a Federal Rule.",
 ["The court should apply the Illinois in-hand rule, because the outcome of the case could depend on whether service was valid, which makes the issue substantive.",
  "The court should apply the Illinois in-hand rule, because a federal court in diversity must follow state law on every question except the amount in controversy.",
  "The court should apply neither rule, because service on a corporate president is valid only if made on the corporation's registered agent.",
  "The court should apply the Illinois rule, because Michigan, where the service occurred, has no rule on the subject."],
 "Answer: @\n\nUnder Hanna v. Plumer, if a valid Federal Rule directly covers the issue, the federal court applies the Rule. The argument that nearly any procedural rule can change an outcome would defeat every Federal Rule.")
Q('7-15 · Klaxon',f,"Which statement best describes which state's choice-of-law rules the federal court uses to decide whether Wisconsin, Indiana, Michigan or Illinois law governs the claim?",
 "The court uses the choice-of-law rules of Illinois, the state where it sits, because Klaxon requires a federal court in diversity to follow the forum state's approach.",
 ["The court uses the choice-of-law rules of Indiana, because the injury occurred there, and federal courts follow the law of the place of injury.",
  "The court uses its own federal choice-of-law rules, because choice of law is a procedural question that federal courts decide for themselves.",
  "The court uses the choice-of-law rules of Michigan, because the defendant is a Michigan citizen and the defendant's home law always controls.",
  "The court picks the state whose law it considers best, because Erie allows a federal court to select the most just rule."],
 "Answer: @\n\nUnder Klaxon, a federal court sitting in diversity uses the choice-of-law rules of the state where it sits. Erie was filed in New York, and New York's choice-of-law rules led to Pennsylvania law.")
Q('7-16 · Van Dusen',f+"\n\nAssume that the Illinois court transfers the case under §1404(a) to a federal court in Indiana, and Illinois choice-of-law rules would have applied Illinois law.",
 "Which law will the Indiana federal court apply after the transfer?",
 "The law that the Illinois court would have applied, because under Van Dusen a transfer for convenience does not change the governing law.",
 ["The law selected by Indiana's choice-of-law rules, because a transfer moves the case into a new state's choice-of-law system.",
  "Federal common law, because a transferred case is no longer governed by the substantive law of either state.",
  "Indiana law in every case, because a court always applies the substantive law of the state in which it sits.",
  "Illinois law only if both parties consent, because a transfer changes the governing law unless the parties agree otherwise."],
 "Answer: @\n\nVan Dusen holds that after a §1404 transfer the transferee court applies the law the transferor court would have applied. Transfer for convenience should not change the governing law.")
# ===== M5: Credex =====
f="""This is the fact pattern for the next four questions.

Nina Costa, a citizen of Maine, applied for a mortgage and was denied after Credex Reporting, Inc., a credit reporting company incorporated in Delaware with its headquarters in Atlanta, Georgia, reported false information about her. Nina sues Credex in the United States District Court for the District of Maine under a federal statute that regulates credit reports, seeking $10,000. She adds a state-law defamation claim against Credex for $60,000 based on the same false report. She also adds an unrelated state-law claim against Credex for $20,000, because Credex failed to refund a fee she paid for an unrelated product. Nina then wants to add Dale Prentiss, a citizen of Maine, who supplied the false information to Credex, as a defendant on the defamation claim."""
Q('7-17 · Credex: related state claim',f,"Does the court have subject matter jurisdiction over Nina's defamation claim against Credex?",
 "Yes, because the defamation claim arises from the same false report as the federal claim, so it is within supplemental jurisdiction under §1367(a), and the case is not founded solely on diversity.",
 ["No, because the defamation claim is for less than $75,000, and the court can hear a state claim only if it exceeds that amount.",
  "No, because a state-law claim can never be added to a claim under a federal statute.",
  "Yes, but only if Credex consents to the court hearing the state claim.",
  "No, because the court must decline supplemental jurisdiction whenever the state claim involves a different body of law."],
 "Answer: @\n\nSupplemental jurisdiction covers claims that are so related to a claim within the court's original jurisdiction that they form the same case or controversy. There is no amount minimum for a supplemental claim, and the court has discretion under §1367(c).")
Q('7-18 · Credex: unrelated claim',f,"Does the court have subject matter jurisdiction over Nina's unrelated claim against Credex for $20,000?",
 "Yes, because Nina is diverse from Credex, and a single plaintiff may aggregate all of her state-law claims against one defendant, so the $60,000 and $20,000 claims total $80,000 and exceed $75,000.",
 ["No, because the claim is unrelated to the federal claim, so §1367(a) does not apply, and it is for less than $75,000, so diversity fails.",
  "Yes, because Rule 18 allows a plaintiff to join any claim against the same defendant, and joinder under that rule supplies jurisdiction.",
  "No, because Nina may aggregate only claims that arise from the same occurrence.",
  "Yes, because the federal claim brings in every other claim between the same parties under supplemental jurisdiction."],
 "Answer: @\n\nA single plaintiff may aggregate two or more claims, related or not, against a single defendant to reach the amount in controversy. Nina (Maine) and Credex (Delaware and Georgia) are diverse, so diversity covers both state claims. Rule 18 allows joinder but supplies no jurisdiction.")
Q('7-19 · Credex: adding Dale',f,"Does the court have subject matter jurisdiction over Nina's defamation claim against Dale?",
 "Yes, because the claim is part of the same case or controversy as the federal claim, and since the case is anchored in a federal question, §1367(b) does not prevent supplemental jurisdiction even though Nina and Dale are both citizens of Maine.",
 ["No, because Nina and Dale are both citizens of Maine, so there is no diversity, and §1367(b) bars supplemental jurisdiction over a plaintiff's claim against a non-diverse party.",
  "No, because Dale is not a defendant on the federal claim, and supplemental jurisdiction applies only to claims against the original defendant.",
  "Yes, but only if Dale's liability exceeds $75,000.",
  "Yes, because Rule 20 allows a plaintiff to add any person who may be liable, and Rule 20 supplies the necessary jurisdiction."],
 "Answer: @\n\nSection 1367(b) restricts supplemental jurisdiction only if the district court's original jurisdiction is founded solely on diversity. Here the federal claim is the anchor. The claim must still satisfy §1367(a), and §1367(c) gives the court discretion.")
Q('7-20 · Credex: federal claim dismissed',f+"\n\nAssume that the court adds Dale. Early in the case, the court grants summary judgment to Credex on the federal claim, and the only claims left are state-law claims against Credex and Dale.",
 "Which statement best describes the court's power over the claim against Dale?",
 "The court may decline to continue exercising supplemental jurisdiction over the claim against Dale under §1367(c)(3), because it dismissed all claims over which it had original jurisdiction, and there is no independent diversity basis for that claim.",
 ["The court must dismiss the claim against Dale, because supplemental jurisdiction ends automatically when the federal claim is dismissed.",
  "The court must keep the claim against Dale, because §1367(c) allows a court to decline jurisdiction only before the first claim is dismissed.",
  "The court may keep the claim against Dale only if Credex agrees, because a defendant's consent is needed to continue supplemental jurisdiction.",
  "The court has diversity jurisdiction over the claim against Dale, because Nina's claims against Credex are diverse."],
 "Answer: @\n\nSection 1367(c) lists reasons a court may decline supplemental jurisdiction, including that it has dismissed all claims over which it had original jurisdiction. The decision is discretionary, not automatic. Nina and Dale are both from Maine, so there is no independent diversity.")
