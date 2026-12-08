def Qs(t,stem,c,w,e): Q(t,None,stem,c,w,e)
def QFs(t,stem,ch,L,e): QF(t,None,stem,ch,L,e)
# ---------- SHORT: SMJ ----------
f="Wendell lived in Texas his whole life, owns a home there, votes there and pays Texas taxes. Two years ago his employer sent him to work in Georgia on a temporary assignment that ends next spring. He rents an apartment in Atlanta and plans to return to Texas the day the assignment ends. Wendell sues Gaines, a citizen of Georgia, in federal court for $120,000 over a car accident in Atlanta."
Qs('Short · domicile',f+"\n\nIs there diversity of citizenship?",
 "Yes. Wendell is a citizen of Texas, where he is domiciled, and Gaines is a citizen of Georgia.",
 ["No. Wendell lives in Georgia, and residence alone determines citizenship for diversity.",
  "No. Wendell is a citizen of both Texas and Georgia, so he shares Gaines's citizenship.",
  "Yes. A plaintiff may choose which of his connected states to treat as his citizenship.",
  "No. A person's citizenship is the state where the accident occurred."],
 "Answer: @\n\nCitizenship for an individual is domicile: where the person lives with the intent to remain or return. Wendell's temporary stay in Georgia does not change his Texas domicile. Residence alone is not enough.")
f="Hiro is a citizen of Japan who has lived in Seattle for three years on a work visa. He is not a permanent resident. Ellis is a citizen of Washington. Hiro sues Ellis in federal court for $90,000 for breach of a contract to sell software. Separately, Noor is a U.S. citizen who has lived in Dubai for fifteen years and plans to stay there. Noor sues Pace, a citizen of Oregon, in federal court for $300,000 on a state-law contract claim."
Qs('Short · alienage (Hiro)',f+"\n\nWhich of the following is correct about Hiro's suit against Ellis?",
 "There is diversity, because Hiro is a citizen of a foreign state and Ellis is a citizen of a state, and the amount exceeds $75,000.",
 ["There is no diversity, because Hiro and Ellis both live in Washington.",
  "There is no diversity, because a foreign citizen cannot be a plaintiff in federal court.",
  "There is diversity only if Hiro is domiciled in a state other than Washington.",
  "There is no diversity, because Hiro is not a citizen of any state."],
 "Answer: @\n\nDiversity covers citizens of a state on one side and citizens or subjects of a foreign state on the other (§1332(a)(2)). Where the foreign citizen lives is irrelevant unless the person is a green-card holder, in which case the person is treated as a citizen of the state of domicile.")
QFs('Short · stateless U.S. citizen',f+"\n\nIs there diversity jurisdiction over Noor's suit against Pace?",
 ["Yes. Noor is a U.S. citizen, and Pace is a citizen of Oregon, so the parties are diverse.",
  "Yes. Noor is a citizen of a foreign state because she lives in Dubai.",
  "No. A U.S. citizen domiciled abroad is neither a citizen of any state nor a citizen of a foreign state, so she cannot sue in diversity.",
  "No. Diversity requires that the plaintiff live in a different state from the defendant, and Noor lives in no state.",
  "Yes, but only if Pace is also domiciled abroad."],2,
 "Answer: C\n\nA U.S. citizen who is domiciled abroad is \"stateless\" for diversity: not a citizen of a state, and not a citizen of a foreign country, so the statute does not reach her. (This rule comes from the casebook cases such as Newman-Green, not from your outline. Her claim could still be heard in state court.)")
f="Lucia is a citizen of Spain who holds a green card and is domiciled in New York. Grant is a citizen of New York. Lucia sues Grant in federal court for $100,000 for breach of a lease."
Qs('Short · green card',f+"\n\nDoes the court have diversity jurisdiction?",
 "No. Lucia is treated as a citizen of New York, her state of domicile, so both parties are New York citizens.",
 ["Yes. Lucia is a citizen of Spain, and Grant is a citizen of a state.",
  "Yes. A green-card holder can choose whether to be treated as an alien or as a state citizen.",
  "No. Aliens can never sue in federal court.",
  "Yes, but only if Lucia has lived in New York for less than five years."],
 "Answer: @\n\nA lawful permanent resident is deemed a citizen of the state where she is domiciled. That makes Lucia a New York citizen, and there is no diversity against a New York defendant.")
f="Anton is a citizen of Germany. Beatriz is a citizen of Brazil. Anton sues Beatriz in federal court in Texas for $500,000 for breach of a contract that was signed in Houston and performed there."
Qs('Short · alien v. alien',f+"\n\nDoes the court have subject matter jurisdiction?",
 "No. Diversity requires a citizen of a state on at least one side, and both parties are foreign citizens.",
 ["Yes. The amount exceeds $75,000, and the parties are citizens of different countries.",
  "Yes. The contract was performed in Texas, which gives the federal court jurisdiction.",
  "Yes. Alienage jurisdiction applies whenever either party is a foreign citizen.",
  "Yes, but only if Beatriz consents to the federal court."],
 "Answer: @\n\nAlienage jurisdiction requires a citizen of a U.S. state on one side. A suit between two foreign citizens with no U.S. party is outside diversity. Federal court would need a federal question.")
f="Lumen Foods, Inc. is incorporated in Nevada. Its executives direct and control the company from its headquarters in Dallas, Texas, although most of its stores are in Oklahoma. Tamara, a citizen of Texas, slips on a wet floor at a Lumen store in Tulsa and sues Lumen in federal court for $200,000 under state negligence law."
Qs('Short · corporate citizenship',f+"\n\nDoes the court have diversity jurisdiction?",
 "No. Lumen is a citizen of both Nevada and Texas, and Tamara is a citizen of Texas, so diversity is not complete.",
 ["Yes. Lumen is a citizen of Nevada, its state of incorporation, and Tamara is a citizen of Texas.",
  "Yes. Lumen is a citizen of Oklahoma, where most of its stores are located.",
  "Yes. A corporation is a citizen of its state of incorporation or its headquarters, whichever the plaintiff prefers.",
  "No. Lumen is a citizen of all three states: Nevada, Texas and Oklahoma."],
 "Answer: @\n\nA corporation is a citizen of its state of incorporation (Nevada) and of its principal place of business, its nerve center (Texas). At most two states. Tamara is also a Texas citizen, so there is no diversity.")
f="Rhea, a citizen of California, sues Stan, a citizen of Nevada, in federal court for breach of a software contract. She asks for exactly $75,000, not counting interest and costs."
Qs('Short · amount in controversy',f+"\n\nDoes the court have diversity jurisdiction?",
 "No. The amount in controversy must exceed $75,000, and exactly $75,000 is not enough.",
 ["Yes. The parties are diverse and the amount is $75,000, which meets the requirement.",
  "Yes. The $75,000 amount, plus interest and costs, will exceed the requirement.",
  "Yes. The amount in controversy does not matter when the parties are from different states.",
  "No. A contract claim cannot be brought under diversity jurisdiction."],
 "Answer: @\n\nThe amount in controversy must exceed $75,000, exclusive of interest and costs. Exactly $75,000 falls short.")
f="Ben and Carla, both citizens of Iowa, were hurt when the same ladder collapsed. They join as plaintiffs in one federal complaint under state law against Dow Co., a citizen of Minnesota. Ben seeks $60,000 and Carla seeks $50,000."
Qs('Short · separate plaintiffs',f+"\n\nDoes the court have diversity jurisdiction?",
 "No. The parties are diverse, but each plaintiff's claim is below $75,000, and separate plaintiffs cannot add their claims together.",
 ["Yes. The combined claims total $110,000, which exceeds $75,000.",
  "Yes. Because the plaintiffs joined in one complaint, they are treated as a single plaintiff.",
  "No. Both plaintiffs are citizens of Iowa, so there is no diversity.",
  "Yes. The claims arise from the same occurrence, so the amounts are added together."],
 "Answer: @\n\nOne plaintiff against one defendant can add all of her claims, but separate plaintiffs cannot add their claims together. Neither meets the amount, so there is no jurisdiction. (Diversity is complete.)")
f="Pace Corp. and Quill Inc. are both citizens of Ohio. Pace sues Quill in federal court for $500,000 for breach of contract. The contract claim arises under Ohio law. In its complaint, Pace also states that Quill will probably argue that a federal statute excuses its performance."
Qs('Short · well-pleaded complaint',f+"\n\nDoes the court have subject matter jurisdiction?",
 "No. A federal question must appear in the plaintiff's own well-pleaded complaint, and a federal defense does not create one.",
 ["Yes. A federal question is involved because a federal statute will be central to the dispute.",
  "Yes. The amount in controversy exceeds $75,000.",
  "Yes. Pace's complaint mentions a federal statute, which is enough for federal question jurisdiction.",
  "No. A federal court cannot hear a breach of contract claim of any kind."],
 "Answer: @\n\nThe parties are both Ohio citizens, so there is no diversity. The claim arises under state law, and the anticipated federal defense does not make it a federal question under the well-pleaded complaint rule.")
f="Jo and her employer, Zed Inc., are both citizens of Utah. Jo sues Zed in federal court under Title VII of the Civil Rights Act for employment discrimination and asks for $20,000 in back pay."
Qs('Short · federal question',f+"\n\nDoes the court have subject matter jurisdiction?",
 "Yes. The claim arises under a federal statute, and federal question jurisdiction has no amount-in-controversy requirement.",
 ["No. There is no diversity because both parties are citizens of Utah.",
  "No. The amount in controversy does not exceed $75,000.",
  "Yes, but only if Zed Inc. is incorporated outside Utah.",
  "No. Employment claims can be brought only in state court."],
 "Answer: @\n\nA claim created by federal law is a federal question under §1331. No amount in controversy and no diversity are required.")
f="A federal jury returns a verdict for Harlan in a diversity case against Ivy for $200,000. Ivy appeals. For the first time on appeal, Ivy points out that she and Harlan have always been citizens of Kansas, so there was never diversity. Harlan says that Ivy waived the issue by not raising it in the trial court."
Qs('Short · SMJ cannot be waived',f+"\n\nHow should the appeals court rule?",
 "It must vacate the judgment, because lack of subject matter jurisdiction cannot be waived and can be raised at any time.",
 ["It must affirm, because Ivy waived the argument by not raising it before trial.",
  "It must affirm, because the parties agreed to litigate in federal court by participating in the trial.",
  "It may affirm if Harlan proves that he would be prejudiced by a dismissal.",
  "It must remand for a new trial in the same federal court."],
 "Answer: @\n\nSubject matter jurisdiction can't be waived or conferred by consent, and a court must raise it on its own (Rule 12(h)(3)) at any stage. With no diversity, the judgment cannot stand.")
f="Ellie and Tory are both citizens of Texas. Ellie sues Tory in federal court for violating the Fair Labor Standards Act by not paying overtime. She adds two state-law claims against Tory: Claim 1, for breach of the same employment contract, and Claim 2, for $5,000 that Tory owes her from an unrelated car sale. The court has no diversity jurisdiction."
Qs('Short · supplemental (a) related',f+"\n\nMay the federal court hear Claim 1, the breach of the employment contract?",
 "Yes. It arises from the same case or controversy as the federal claim, so supplemental jurisdiction applies.",
 ["No. A federal court cannot hear a state-law claim without diversity.",
  "No. Claim 1 does not meet the amount in controversy.",
  "Yes, but only if Tory agrees to the federal forum.",
  "No. Supplemental jurisdiction does not apply when the main claim arises under federal law."],
 "Answer: @\n\nThe state claim shares a common nucleus of operative fact with the federal question claim, so §1367(a) permits it. Section 1367(b) applies only when diversity is the only basis for the main claim.")
Qs('Short · supplemental (a) unrelated',f+"\n\nMay the federal court hear Claim 2, the unrelated car sale claim?",
 "No. The claim does not share a common nucleus of fact with the federal claim, and it has no jurisdictional basis of its own.",
 ["Yes. A federal court can hear any state-law claim joined to a federal question claim.",
  "Yes. Because Ellie and Tory are citizens of the same state, supplemental jurisdiction is automatic.",
  "Yes. Rule 18 allows joinder of any claims, and that supplies jurisdiction.",
  "No. Supplemental jurisdiction exists only for claims against third parties."],
 "Answer: @\n\nRule 18 allows the joinder of claims, but it does not create jurisdiction. The car sale claim is unrelated to the overtime claim, so §1367(a) does not reach it, and there is no diversity.")
f="Alma, a citizen of New Jersey, sues Boris, a citizen of New York, in federal court for $150,000 for breach of a lease. Boris counterclaims against Alma for $20,000 for an unrelated statement that Alma made about him last year. The counterclaim is based on state law."
Qs('Short · permissive counterclaim',f+"\n\nDoes the court have subject matter jurisdiction over Boris's counterclaim?",
 "No. It is a permissive counterclaim, so it needs its own basis for federal jurisdiction, and $20,000 is below the amount required.",
 ["Yes. The court has supplemental jurisdiction over every counterclaim.",
  "Yes. The parties are already diverse, so the amount does not matter for the counterclaim.",
  "Yes. Defendants may always add the amount of a counterclaim to the amount of the main claim.",
  "No. A defendant cannot bring a counterclaim in federal court at all."],
 "Answer: @\n\nA compulsory counterclaim falls within supplemental jurisdiction, but a permissive (unrelated) counterclaim needs its own basis. Diversity exists between Alma and Boris, but the $20,000 amount does not exceed $75,000.")

# ---------- REMOVAL ----------
f="Gia and Hal are both citizens of Texas. Gia sues Hal in a Dallas County state court, alleging a violation of the federal Fair Debt Collection Practices Act and asking for $8,000. Hal wants to move the case to federal court."
Qs('Short · removal FQ',f+"\n\nMay Hal remove the case?",
 "Yes. The complaint states a federal question, so Hal may remove even though he is a Texas citizen and the amount is small.",
 ["No. The forum-defendant rule prevents a Texas citizen from removing a case filed in Texas.",
  "No. The amount in controversy does not exceed $75,000.",
  "No. Gia, as the plaintiff, is the only person who may choose a federal forum.",
  "Yes, but only if Gia consents to removal."],
 "Answer: @\n\nA defendant may remove any case that could have been filed in federal court originally. A federal question qualifies without regard to the amount or the parties' citizenship. The forum-defendant rule applies only to removal based on diversity.")
f="Ira sues Jules in a state court for $60,000 for breach of a contract. Jules counterclaims for $300,000 under a federal antitrust statute. Ira wants to remove the case to federal court."
Qs('Short · plaintiff cannot remove',f+"\n\nMay Ira remove the case?",
 "No. Only a defendant may remove, and a federal counterclaim does not create a basis for removal.",
 ["Yes. A federal counterclaim creates a federal question that allows removal by either party.",
  "Yes. The counterclaim exceeds $75,000, so the amount-in-controversy requirement is met.",
  "Yes, but only to the federal court in the state where Jules lives.",
  "No, unless Ira can show that the state court lacks jurisdiction."],
 "Answer: @\n\nRemoval is available only to a defendant, and only on the basis of the plaintiff's original complaint. A federal defense or counterclaim cannot support removal.")
f="Kit and Lane are both citizens of Illinois. Kit sues Lane in a Cook County, Illinois state court for $200,000 for state-law negligence. Lane files a third-party complaint against Moe, a citizen of Missouri, for indemnification. Lane and Moe are diverse, and the indemnity claim exceeds $75,000. Lane wants to remove the whole case."
Qs('Short · removal needs original SMJ',f+"\n\nMay Lane remove the case to federal court?",
 "No. Kit could not have filed the original case in federal court, because there is no diversity or federal question, and supplemental jurisdiction cannot support removal.",
 ["Yes. Lane and Moe are diverse and the indemnity claim exceeds $75,000.",
  "Yes. The court has supplemental jurisdiction over the entire case.",
  "Yes. A defendant may always remove a case when a new party is joined.",
  "No. A third-party defendant like Moe is the only person who may remove."],
 "Answer: @\n\nRemoval depends on the original complaint, and Kit v. Lane was Illinois against Illinois with only state-law claims. The third-party claim cannot supply a basis for removing the plaintiff's case.")
f="Nell, a citizen of Ohio, sues Orr, a citizen of Michigan, in a state court in Franklin County (Columbus), Ohio, for $300,000 for breach of contract. Franklin County lies in the Southern District of Ohio. Orr wants to remove the case."
Qs('Short · removal destination',f+"\n\nIf Orr may remove, to which court does the case go?",
 "The United States District Court for the Southern District of Ohio, which covers Franklin County, where the state case was filed.",
 ["The Northern District of Ohio, because it is the district closest to Michigan.",
  "Any federal district court that Orr chooses.",
  "The Eastern District of Michigan, because Orr is a citizen of Michigan.",
  "The Ohio Supreme Court, because the case must stay in the state system."],
 "Answer: @\n\nDiversity is complete, and Orr is not a citizen of the forum state. A removed case goes to the federal district that covers the state court where the case was filed. That is the Southern District of Ohio.")
f="Pia, a citizen of Ohio, sues Quin, a citizen of Michigan, in a Michigan state court for $300,000 for negligence. Quin would prefer to be in federal court."
Qs('Short · forum-defendant rule',f+"\n\nMay Quin remove the case?",
 "No. Under the forum-defendant rule, a defendant may not remove a diversity case from the courts of the state where that defendant is a citizen.",
 ["Yes. The parties are diverse and the amount exceeds $75,000, which is all that removal requires.",
  "Yes. Any defendant may remove a case that could have been filed in federal court.",
  "No. Only plaintiffs may choose between a state and a federal forum.",
  "Yes, but only to the federal court in Ohio."],
 "Answer: @\n\nThis case is based on diversity, and Quin is a citizen of the forum state, Michigan. The forum-defendant rule bars removal.")

# ---------- RULE 12 ----------
f="Sue sues Rex in federal court. Rex files a Rule 12(b)(3) motion to dismiss for improper venue, and the court denies it. Rex then files a second motion to dismiss for lack of personal jurisdiction. Rex's answer has not yet been filed."
Qs('Short · Rule 12 waiver',f+"\n\nWhat is the likely result of Rex's second motion?",
 "It fails. Rex waived the personal jurisdiction defense by leaving it out of his first Rule 12 motion.",
 ["It succeeds if Rex does not have minimum contacts with the forum.",
  "It succeeds because personal jurisdiction can be raised at any time before trial.",
  "It fails only if Sue proves that Rex consented in writing.",
  "It succeeds because a second motion is always allowed after the first is denied."],
 "Answer: @\n\nDefenses of personal jurisdiction, venue, and service of process are waived if omitted from the defendant's first Rule 12 motion or answer.")
QFs('Short · Rule 12 survivors',f+"\n\nWhich of the following defenses may Rex still raise after answering, even though he left them out of his first motion?",
 ["Lack of subject matter jurisdiction.",
  "Failure to state a claim on which relief can be granted.",
  "Failure to join a required party.",
  "All of the above.",
  "None of the above. All three were waived when Rex made his first motion."],3,
 "Answer: D\n\nSubject matter jurisdiction can be raised any time. Failure to state a claim and failure to join a required party can be raised in the answer, in a Rule 12(c) motion or at trial. Personal jurisdiction, venue and service defects are the ones lost by omission.")

# ---------- JOINDER ----------
f="Vera is crossing the street when Wes's car hits her. Five minutes later, while Vera is lying in the road, Xena's car runs over her legs. Vera sues Wes and Xena together in one federal complaint for her injuries. Assume that there is diversity and that the amount is met."
Qs('Short · R20 permissive joinder',f+"\n\nIs it proper for Vera to join Wes and Xena as defendants in the same suit?",
 "Yes. The claims arise from the same series of occurrences and raise a common question, so joinder is permitted under Rule 20.",
 ["No. Each defendant must be sued in a separate action because they acted independently.",
  "No. Joinder of defendants is allowed only if they agree to be sued together.",
  "Yes. Rule 20 allows a plaintiff to join any defendants she wants.",
  "No. Defendants may be joined only if one of them is vicariously liable for the other."],
 "Answer: @\n\nRule 20(a)(2) permits joining defendants when the right to relief arises from the same transaction, occurrence or series of occurrences and a common question of law or fact will arise.")
f="Yara is injured when a ladder collapses. Zeta Hardware sold her the ladder, and Ace Manufacturing made it. Yara sues only Zeta in federal court. Zeta moves to dismiss for failure to join a required party, arguing that Ace must be in the suit."
Qs('Short · R19 joint tortfeasor',f+"\n\nHow should the court rule?",
 "It should deny the motion. A joint tortfeasor is not a required party, because Yara can obtain complete relief from Zeta alone.",
 ["It should grant the motion. Anyone who might share liability is a required party.",
  "It should grant the motion. Yara must join every defendant who contributed to the injury.",
  "It should deny the motion, but only if Ace consents to being left out.",
  "It should deny the motion because Rule 19 applies only in state court."],
 "Answer: @\n\nUnder Temple v. Synthes, joint tortfeasors are permissive parties, not required ones. Complete relief is available in a suit against Zeta alone, and Zeta can implead Ace if it wants to share liability.")
f="Ford, a citizen of Colorado, sues Gale, a citizen of Utah, in federal court for $200,000. The court decides that Hal, a citizen of Colorado, is a required party under Rule 19(a), because Hal co-owns the contract right at issue. If Hal is joined as a defendant, there will be no diversity, and Hal cannot be joined."
Qs('Short · R19(b)',f+"\n\nWhat should the court do?",
 "Decide under Rule 19(b), weighing fairness factors such as prejudice and available alternatives, whether to proceed without Hal or dismiss the case.",
 ["Proceed without Hal, because required parties are never needed when joinder is impossible.",
  "Dismiss the case automatically, because Hal is a required party.",
  "Join Hal anyway and keep the case, because supplemental jurisdiction covers Hal.",
  "Transfer the case to Colorado state court, because only a state court can add Hal."],
 "Answer: @\n\nIf a required party cannot be joined, the court weighs the Rule 19(b) factors to decide whether the case can proceed in good conscience or must be dismissed. Dismissal is not automatic.")
f="Cal, a citizen of Minnesota, sues Dee, a citizen of Wisconsin, in federal court over a car accident. Dee says that Eve ran her off the road and caused the crash. Dee wants to bring Eve into the case, claiming that Eve is responsible for any damages that Dee owes Cal. Dee also wants to add a claim against Fay, an auto mechanic who owes Dee $5,000 for an unrelated repair."
Qs('Short · R14 proper',f+"\n\nMay Dee implead Eve under Rule 14?",
 "Yes. Eve may be liable to Dee for all or part of Cal's claim against Dee.",
 ["No. Only a plaintiff may add new parties after a suit has begun.",
  "No. Dee may sue Eve only in a separate lawsuit.",
  "Yes. Rule 14 lets a defendant bring in anyone who has wronged her in any way.",
  "No. Eve is not a party to the original claim, so Dee cannot involve her."],
 "Answer: @\n\nImpleader under Rule 14 allows a defendant to bring in a non-party who may be liable to the defendant for all or part of the plaintiff's claim against the defendant.")
Qs('Short · R14 improper',f+"\n\nMay Dee implead Fay under Rule 14 for the unrelated $5,000 repair claim?",
 "No. Fay's liability to Dee has nothing to do with Cal's claim against Dee, so impleader is not available.",
 ["Yes. A defendant may implead any person who owes her money.",
  "Yes. Impleader is proper whenever the third party is in the same state as the defendant.",
  "No. Impleader is proper only against someone who is a citizen of the same state as the plaintiff.",
  "Yes. Rule 14 allows any claim against any person after the defendant has answered."],
 "Answer: @\n\nImpleader requires that the third party be liable to the defendant for all or part of the plaintiff's claim. An unrelated debt does not fit.")
f="Gus sues Hana in federal court for breach of a lease. Hana answers and denies liability, but she does not assert any counterclaim. Six months after the case ends, Hana files a new lawsuit against Gus, claiming that Gus overcharged her under the same lease."
Qs('Short · compulsory counterclaim',f+"\n\nWhat is the likely result of Hana's new lawsuit?",
 "It will be barred, because her claim arose from the same transaction as Gus's claim and she failed to assert it as a compulsory counterclaim.",
 ["It will proceed, because a defendant may always sue separately.",
  "It will proceed, because Rule 13(a) applies only to claims against third parties.",
  "It will be dismissed only if Hana's claim exceeds $75,000.",
  "It will proceed, because compulsory counterclaims may be brought at any later time."],
 "Answer: @\n\nA counterclaim arising from the same transaction or occurrence must be asserted in the pending action (Rule 13(a)). Otherwise it is lost.")
f="Ian sues Jay and Kim, two roommates, in federal court for damages from a fire in the apartment. Ian contends that either of them could have caused the fire. Jay believes that Kim left a candle burning and wants Kim to pay half of any damages that Jay owes Ian."
Qs('Short · R13(g) cross-claim',f+"\n\nWhich of the following is correct?",
 "Jay may assert a cross-claim against Kim under Rule 13(g), because it arises from the same occurrence, but Jay is not required to do so.",
 ["Jay must assert a cross-claim against Kim in this suit or lose it.",
  "Jay may not assert any claim against Kim in this suit, because Kim is a co-defendant.",
  "Jay must implead Kim under Rule 14.",
  "Jay may assert a cross-claim against Kim only if Ian consents."],
 "Answer: @\n\nA claim against a co-party that arises from the same transaction is a cross-claim (Rule 13(g)). Unlike a compulsory counterclaim, a cross-claim is permissive. Rule 14 is for non-parties.")
QFs('Short · R24 intervention',"Lila sues Mac Co. in federal court for $200,000 in unpaid invoices. Mac Co. is nearly insolvent and has little money to pay more than one creditor. Nora, another creditor of Mac Co., learns of the suit and wants to join it to protect her own right to be paid from Mac Co.'s limited assets. Assume that jurisdiction exists.\n\nTo intervene as of right, which of the following must Nora show?",
 ["That she has an interest in the suit that could be harmed if she is not allowed to join.",
  "That her motion is timely.",
  "That the existing parties do not adequately represent her interest.",
  "All of the above.",
  "None of the above. She may intervene as long as she has a claim against Mac Co."],3,
 "Answer: D\n\nRule 24(a) requires a timely motion, an interest relating to the subject of the action, a risk that the interest will be impaired, and inadequate representation by the existing parties.")
Qs('Short · R22 interpleader',"Omni Insurance holds a $100,000 life-insurance payment. Two people, Pat and Quentin, each say that they are the rightful beneficiary. Omni does not care who gets the money, but it fears that it may be forced to pay twice.\n\nWhat can Omni do?",
 "Omni may bring an interpleader action under Rule 22, deposit the money with the court, and let the claimants decide who gets it.",
 ["Omni may file a motion to dismiss for failure to join an indispensable party.",
  "Omni may implead Pat and Quentin under Rule 14 for indemnification.",
  "Omni may bring a compulsory counterclaim against both claimants.",
  "Omni may do nothing, because only the claimants may start a lawsuit."],
 "Answer: @\n\nInterpleader lets a stakeholder facing competing claims to the same money bring all claimants into one case to avoid double liability.")

# ---------- PERSONAL JURISDICTION ----------
Qs('Short · transient jurisdiction',"Pablo lives in Texas. While changing planes at O'Hare Airport in Chicago, he is handed a summons by a process server in a suit by Lena in an Illinois state court. Lena's claim is about a contract that was made and performed in Texas. Pablo has no other connection to Illinois.\n\nMay the Illinois court exercise personal jurisdiction over Pablo?",
 "Yes. Under transient (tag) jurisdiction, a defendant who is personally served while physically in the state is subject to jurisdiction there.",
 ["No. Pablo has no minimum contacts with Illinois, and the claim does not arise from anything in Illinois.",
  "No. Service is valid only in the defendant's home state.",
  "Yes, but only if Pablo intended to stay in Illinois.",
  "No. Transient jurisdiction ended when the Pennoyer rule was abandoned."],
 "Answer: @\n\nBurnham v. Superior Court preserved transient jurisdiction: personal service in the state is enough, even for a short visit.")
Qs('Short · general PJ individual',"Victor is domiciled in Illinois. While on vacation, he causes a car accident in Michigan that injures Wendy, a citizen of Michigan. Wendy sues Victor in an Illinois state court.\n\nDoes the Illinois court have personal jurisdiction over Victor?",
 "Yes. Victor is domiciled in Illinois, so he is at home there and subject to general personal jurisdiction for any claim.",
 ["No. The accident did not occur in Illinois, so Illinois has no connection to the claim.",
  "No. Wendy lives in Michigan, so only Michigan has personal jurisdiction.",
  "Yes, but only if Victor has minimum contacts with Illinois related to the accident.",
  "No. A person's home state has jurisdiction only over claims that arise there."],
 "Answer: @\n\nAn individual's domicile is the paradigm place for general jurisdiction, where he is essentially at home.")
Qs('Short · general PJ corporation',"Harbor Goods, Inc. is incorporated in Delaware and has its headquarters in Seattle. It sells goods in all fifty states, including thousands of sales in Ohio. A customer in Texas is injured by a Harbor product in Texas and sues Harbor in an Ohio state court. Harbor has no other connection to the claim.\n\nWhich statement is correct?",
 "Ohio has no general jurisdiction over Harbor, because Harbor is at home only in Delaware and Washington.",
 ["Ohio has general jurisdiction over Harbor because Harbor does continuous and systematic business in Ohio.",
  "Ohio has general jurisdiction over Harbor because Harbor's products are sold nationwide.",
  "Only Delaware has general jurisdiction over Harbor, and Washington does not.",
  "Ohio has general jurisdiction over Harbor because the plaintiff chose to sue there."],
 "Answer: @\n\nA corporation is at home where it is incorporated and where it has its principal place of business (Daimler). Large sales in another state do not make it at home there.")
Qs('Short · Mallory consent',"Pinnacle Rail Co. is incorporated and headquartered in Virginia. To operate trains in Pennsylvania, it registers to do business there. A Pennsylvania statute says that registering to do business in the state is consent to personal jurisdiction in Pennsylvania courts for any claim. Quinn, a citizen of Ohio, is injured in Ohio in an accident with a Pinnacle train, and sues Pinnacle in a Pennsylvania state court.\n\nMay the Pennsylvania court exercise personal jurisdiction over Pinnacle?",
 "Yes. Under Mallory, Pinnacle consented to jurisdiction by registering under a statute that provides for consent.",
 ["No. The accident did not happen in Pennsylvania, so there is no connection.",
  "No. Pinnacle is not at home in Pennsylvania, and consent cannot supply jurisdiction.",
  "Yes, but only if Quinn can show that Pinnacle has purposeful availment of Pennsylvania related to the accident.",
  "No. Consent by registration was rejected as unconstitutional."],
 "Answer: @\n\nMallory v. Norfolk Southern held that a state can require out-of-state corporations to consent to general jurisdiction as a condition of registering, and that this does not violate due process.")
Qs('Short · purposeful availment',"Roy lives in Illinois and drives across the border to a Wisconsin cheese shop whose only advertising is in Wisconsin. He buys a cheese there and becomes sick after returning home. He sues the shop in Illinois state court.\n\nDoes the shop have the purposeful availment necessary for specific personal jurisdiction in Illinois?",
 "No. The shop did nothing to direct its business to Illinois. Roy's decision to cross the border and his return home are his own acts.",
 ["Yes. Roy was injured in Illinois, and that is enough to create jurisdiction there.",
  "Yes. Any sale to an Illinois resident means the seller has availed itself of Illinois.",
  "Yes. Wisconsin is next to Illinois, so the shop expected Illinois customers.",
  "No. A seller can be sued only in the state where it is incorporated."],
 "Answer: @\n\nPurposeful availment requires the defendant's own deliberate contact with the forum state, and the plaintiff's unilateral acts do not count.")
f="Zane is a citizen of Washington who has never been to Oregon. In 1875, Oregon sues Zane for a debt, and a process server finds him in Washington and hands him a summons there. Oregon law at that time applied the old Pennoyer rule."
Qs('Short · Pennoyer',f+"\n\nUnder the old Pennoyer approach, would the Oregon court have personal jurisdiction?",
 "No. Under Pennoyer, a state's power reached only persons physically served within its borders, and Zane was served in Washington.",
 ["Yes. Under Pennoyer, a court has jurisdiction over any citizen of the United States.",
  "Yes. Under Pennoyer, the plaintiff's location at the time of service decides jurisdiction.",
  "Yes. Under Pennoyer, a defendant with contacts anywhere in the country can be sued in any state.",
  "No. Under Pennoyer, jurisdiction depends on where the dispute happened."],
 "Answer: @\n\nPennoyer looked at where the defendant was physically served. It did not ask about minimum contacts or fairness.")
Qs('Short · Pennoyer vs modern',f+"\n\nUnder the modern minimum-contacts test, what could allow Oregon to hear the case against Zane?",
 "Zane's purposeful contacts with Oregon, if the suit arises out of or relates to those contacts and jurisdiction would be fair.",
 ["Service of the summons on Zane anywhere in the United States.",
  "The fact that Oregon is the state where the plaintiff lives.",
  "The fact that the case was filed in Oregon.",
  "Nothing, because the modern test still requires service within the forum state."],
 "Answer: @\n\nThe modern test looks to the defendant's connections to the forum and to fairness (International Shoe). Transient jurisdiction survives only for personal service in the state.")
f="Beacon Bank holds a common trust fund with 1,000 beneficiaries. The bank has the addresses of 800 beneficiaries, and it has no way of finding the other 200 after a reasonable search. The bank wants to settle its accounts in court in a way that will bind every beneficiary. Its only notice is a published ad in a local newspaper."
Qs('Short · Mullane known address',f+"\n\nIs publication enough notice for the 800 beneficiaries whose addresses are known?",
 "No. For beneficiaries whose addresses are known, notice must be reasonably calculated to reach them, such as by mail, and publication alone is not enough.",
 ["Yes. Publication in a newspaper is always enough for notice.",
  "Yes. Notice is adequate if the bank gives the court a list of the beneficiaries.",
  "No. Only personal delivery of the notice by a process server is allowed.",
  "Yes. Notice is adequate if the beneficiaries could have read the newspaper."],
 "Answer: @\n\nMullane requires notice reasonably calculated under the circumstances to give actual notice. When addresses are known, mail is practical, and publication is not enough.")
Qs('Short · Mullane unknown',f+"\n\nIs publication enough notice for the 200 beneficiaries whose addresses cannot be found?",
 "Yes. When a person's whereabouts cannot be found after reasonable efforts, publication may be the best notice available and is enough.",
 ["No. Every beneficiary must receive personal service.",
  "No. A court can never bind someone who has not received actual notice.",
  "Yes, but only if the bank also files a notice with the state attorney general.",
  "No. Publication is never allowed in any case."],
 "Answer: @\n\nFor people who cannot be found with reasonable diligence, publication is constitutionally sufficient (Mullane).")
Qs('Short · long-arm in federal court',"Wanda, a citizen of Nebraska, sues Yoder, a citizen of Iowa, in the United States District Court for the District of Nebraska on a state-law claim for injuries from a car accident in Omaha. The only basis for jurisdiction is diversity.\n\nWhose long-arm statute does the federal court use to decide personal jurisdiction over Yoder?",
 "Nebraska's, the state where the federal court sits, along with the constitutional limits.",
 ["Iowa's, the state where Yoder lives.",
  "A federal long-arm statute that applies in every federal court.",
  "Neither, since federal courts decide personal jurisdiction using only the Constitution.",
  "Whichever state's statute Wanda picks."],
 "Answer: @\n\nA federal court borrows the long-arm statute of the state in which it sits (Rule 4(k)(1)(A)), and the Constitution still applies.")
Qs('Short · property as contact',"Cora, a citizen of Kansas, sues Dan, a citizen of Montana, in a Kansas court over a boundary dispute about a ranch that Dan owns in Kansas. Dan has no other contacts with Kansas.\n\nDoes the Kansas court have personal jurisdiction over Dan for this suit?",
 "Yes. Dan's ownership of the Kansas land is a purposeful contact, and the suit is about that land, so it arises out of the contact.",
 ["No. Dan is not at home in Kansas, and owning land is not a contact.",
  "No. Dan has to live in Kansas for a Kansas court to decide a land dispute.",
  "Yes, but only if Dan was served with a summons in Kansas.",
  "No. Property is relevant only when the owner is a corporation."],
 "Answer: @\n\nProperty in the forum is a contact. When the dispute is about that property, the suit arises from the contact. Ownership of unrelated property would not be enough.")

# ---------- VENUE / TRANSFER ----------
Qs('Short · venue (b)(1)',"Nia, a citizen of Ohio, sues two defendants in federal court. Orin lives in Cleveland (Northern District of Ohio). Pat lives in Cincinnati (Southern District of Ohio). Their business dispute concerns a contract performed entirely in Canada.\n\nIn which district can Nia be certain that her suit will not be dismissed for improper venue?",
 "The Northern District of Ohio or the Southern District of Ohio, since all defendants live in Ohio and venue is proper where any defendant lives.",
 ["Only the Northern District of Ohio, because Orin lives there.",
  "Only the Southern District of Ohio, because Pat lives there.",
  "Any federal district court in the country.",
  "Only a federal court in Canada."],
 "Answer: @\n\nUnder §1391(b)(1), venue is proper in any district where a defendant resides, as long as all defendants live in the same state.")
Qs('Short · venue (b)(2)',"Quill, a citizen of Missouri, sues Ross, a citizen of Kansas, in federal court. Ross's crop-dusting plane crashed onto Quill's farm in the Western District of Missouri and destroyed his crop. The contract for crop dusting was negotiated by phone between Quill in Missouri and Ross in Kansas.\n\nIs venue proper in the Western District of Missouri?",
 "Yes. A substantial part of the events giving rise to the claim, the crash, took place there.",
 ["No. Venue is proper only in the district where the defendant lives.",
  "No. Venue is proper only in the district where the contract was negotiated.",
  "Yes, but only if Ross consents.",
  "No. Venue depends only on where the plaintiff lives."],
 "Answer: @\n\nUnder §1391(b)(2), venue is proper in a district where a substantial part of the events occurred.")
f="Dalia sues Evan in federal court in the Northern District of Illinois (Chicago). Venue there is proper. Nearly all of the witnesses and documents are in Denver, and Evan lives in Denver."
Qs('Short · transfer 1404',f+"\n\nWhat can Evan ask the court to do?",
 "Transfer the case to a federal court in Colorado for the convenience of the parties and witnesses, even though venue in Chicago is proper.",
 ["Dismiss the case under Rule 12 for improper venue.",
  "Transfer the case to an Illinois state court.",
  "Nothing, because venue is proper and cannot be changed.",
  "Dismiss the case because Illinois is not the home state of either party."],
 "Answer: @\n\nA federal court can transfer to another proper district for convenience under 28 U.S.C. §1404(a) even when venue is proper.")
Qs('Short · improper venue 1406',f+"\n\nSuppose instead that venue in the Northern District of Illinois were improper. What may the court do?",
 "Dismiss the case for improper venue or, in the interest of justice, transfer it to a district where venue would be proper.",
 ["Only dismiss the case, and it may never transfer it.",
  "Only transfer the case to a state court.",
  "Keep the case, because improper venue never affects a federal case.",
  "Only transfer the case if Dalia consents."],
 "Answer: @\n\nWhen venue is improper, the court can dismiss (Rule 12(b)(3)) or transfer to a proper district under §1406(a).")

# ---------- ERIE ----------
Qs('Short · Erie state SOL',"Fran, a citizen of Maine, sues Glen, a citizen of New Hampshire, in federal court in New Hampshire on a state-law negligence claim for $150,000. New Hampshire law bars negligence claims filed more than three years after the injury, and Fran filed four years after.\n\nWhich law governs whether the claim is time-barred?",
 "New Hampshire's statute of limitations, because in a diversity case a federal court applies state substantive law under Erie.",
 ["A federal statute of limitations, because the case is in federal court.",
  "No limitation applies, because federal courts do not use state law.",
  "Maine law, because the plaintiff is a citizen of Maine.",
  "The federal court's own discretion about what is fair."],
 "Answer: @\n\nUnder Erie, a federal court in a diversity case applies the forum state's substantive law, including its limitations period.")
Qs('Short · Hanna federal rule',"Hugo sues Iris in a federal court in a diversity case governed by state law. Iris argues that Hugo's service of process did not follow the state's service rules, but it did follow Federal Rule of Civil Procedure 4.\n\nWhich service rules apply?",
 "Rule 4. When a valid Federal Rule directly covers the question, it controls in a federal court (Hanna).",
 ["The state's service rules, because the case is governed by state law.",
  "Neither, because service is not governed by any rule in diversity cases.",
  "Whichever set of rules favors the defendant.",
  "The rules of the state where Hugo lives."],
 "Answer: @\n\nIf a valid Federal Rule of Civil Procedure answers the question, it governs even in a diversity case. Erie applies only when the question is not covered by a federal rule.")
