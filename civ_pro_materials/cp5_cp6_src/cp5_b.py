# ===== P3: table saw / removal (4) =====
f="""This is the fact pattern for the next four questions.

Gwen Alvarez, a citizen of Indiana, bought a table saw at a store in Toledo, Ohio, owned by Harlan Tools, Inc., a company incorporated in Michigan with its headquarters in Detroit. The clerk who sold her the saw, Pete Dunn, is domiciled in Toledo. While Gwen was using the saw at her workshop, its blade guard failed and she lost two fingers. Gwen believes that the guard was defective and that Pete negligently told her it was safe for the work she described to him. She is seeking $500,000. All of her claims are based on Ohio law. Harlan was served with the summons and complaint on May 1. Toledo is in Lucas County, which is part of the Northern District of Ohio. Harlan, which would prefer to be in federal court, has its records and most of its witnesses in Detroit."""
Q('5-9 · saw: both defendants sued in Ohio court',f+"\n\nAssume Gwen sues both Harlan and Pete in the Lucas County Court of Common Pleas, an Ohio state court in Toledo, and both defendants are served.",
 "Can the defendants remove the case to federal court?",
 "No. The case is in federal court only on diversity, and a defendant cannot remove on diversity if any defendant was sued in its own home state, here Pete in Ohio.",
 ["Yes. Gwen is a citizen of Indiana, and Harlan and Pete are citizens of Michigan and Ohio, so the parties are completely diverse and the amount exceeds $75,000.",
  "Yes. The case arises under state law, so it can be removed to federal court as long as the amount in controversy is met.",
  "No. Only a plaintiff has the power to remove a case from state court to federal court, so the defendants have no right to do so.",
  "Yes. Harlan can remove by itself, because Harlan is not a citizen of Ohio and the rule applies only to individuals."],
 "Answer: @\n\nDiversity is complete here, but removal based on diversity is barred when a defendant is a citizen of the forum state. Pete is domiciled in Ohio and was sued in Ohio. The rule bars removal of the case, not just Pete's participation, and only defendants may remove.")
Q('5-10 · saw: where to remove',f+"\n\nAssume Gwen sues only Harlan in the Lucas County Court of Common Pleas in Toledo.",
 "Harlan removes the case. To which court may Harlan remove it?",
 "To the United States District Court for the Northern District of Ohio, because removal goes to the federal district court that covers the state court where the case was filed.",
 ["To the United States District Court for the Eastern District of Michigan, because Harlan is headquartered in Detroit and its witnesses are there.",
  "To the United States District Court for the Southern District of Indiana, because Gwen lives in Indiana and she was injured in that state.",
  "To any federal district court that Harlan chooses, because the removal statute lets a defendant select the federal forum.",
  "To the Ohio Supreme Court, because a removed case must go to the highest court in the state."],
 "Answer: @\n\nRemoval can only be to the federal district court that embraces the state court where the suit is pending. Harlan, a Michigan citizen, is not a forum defendant, and diversity is complete with more than $75,000 at stake.")
Q('5-11 · saw: transfer after removal',f+"\n\nAssume Gwen sues only Harlan in the Toledo state court, and Harlan properly removes the case to the federal court for the Northern District of Ohio. Harlan then moves to transfer the case to the Eastern District of Michigan, arguing that its witnesses and records are in Detroit and that a transfer would be more convenient.",
 "Which statement best describes how the court should analyze that motion?",
 "The court may grant the motion under §1404(a) if it finds that transfer is more convenient and in the interests of justice, even though venue in the Northern District of Ohio is proper.",
 ["The court must deny the motion, because once a case is removed, the federal court where it landed cannot send it anywhere else.",
  "The court may grant the motion only if venue in the Northern District of Ohio is improper, because §1404(a) applies only when venue is improper.",
  "The court should dismiss the case on forum non conveniens, because Michigan is a more convenient place for the suit.",
  "The court should remand the case to a state court in Michigan, because the witnesses are located there."],
 "Answer: @\n\nSection 1404(a) allows transfer to another federal district where venue would be proper even if the current venue is proper. Section 1406 is for improper venue, and forum non conveniens is used only when the better forum is in a foreign country.")
Q('5-12 · saw: remand motion',f+"\n\nAssume Gwen sues only Harlan in the Toledo state court. Harlan, which was served on May 1, files a notice of removal on June 20. Gwen moves to remand the case to state court.",
 "Which of the following is the best argument that Gwen can make?",
 "The notice of removal was filed more than thirty days after Harlan was served, so the removal was untimely and the case should be sent back to state court.",
 ["The removal was improper because Harlan is incorporated in Michigan, and a company can remove only to a federal court in its state of incorporation.",
  "The removal was improper because a case based on state law can be removed only if the plaintiff agrees to it.",
  "The case must be remanded because the amount in controversy was measured when Harlan was served rather than when Gwen filed.",
  "The case must be remanded because Gwen chose the state court, and a plaintiff's choice of forum can never be disturbed."],
 "Answer: @\n\nA notice of removal generally must be filed within thirty days after the defendant is served with the initial pleading. A late notice is a procedural defect that supports remand. A plaintiff's choice of forum can be overcome by removal when the statute is satisfied.")
# ===== P4: Erie / Colby v. Redwood (4) =====
f="""This is the fact pattern for the next four questions.

Colby Ferris, a citizen of Kansas, operates a roofing business. In 2021, he orally agreed with Redwood Insurance Company, which is incorporated in Connecticut with its headquarters in Hartford, that Redwood would renew his $200,000 commercial property policy for three years. The policy was not renewed, and in 2022 a hailstorm destroyed his warehouse. In 2025, Colby sued Redwood in the United States District Court for the District of Kansas for breach of the oral agreement, seeking $200,000. Kansas has a statute that provides that an agreement of this kind is unenforceable unless it is in writing. Kansas also has a statute that requires suits on insurance agreements to be filed within two years after the loss. Kansas has a court rule requiring a party who wants a jury to make the demand in the complaint or answer itself. Federal Rule 38 provides that a jury demand may be made within 14 days after the last pleading directed to the issue is served."""
Q('5-13 · Erie: statute of limitations',f,"Redwood moves to dismiss on the ground that Colby filed more than two years after the loss. Which statement best describes how the court should decide whether the Kansas two-year statute applies?",
 "The court should apply the Kansas statute, because a limitations period is outcome determinative, so it is substantive and state law governs in diversity.",
 ["The court should ignore the Kansas statute, because federal courts hearing diversity cases always use their own rules about when a suit must be filed.",
  "The court should apply the Kansas statute only if Redwood is a citizen of Kansas, because a state's time limits bind only its own citizens.",
  "The court should ignore the Kansas statute, because a limitations period is procedural under the purpose test and therefore federal law controls.",
  "The court should apply the Kansas statute only if the Kansas legislature said that it applies in federal courts."],
 "Answer: @\n\nUnder Guaranty Trust, a state statute of limitations is outcome determinative because it can bar the claim, so it is substantive and the federal court in diversity uses state law. Erie turns on the nature of the rule, not on the citizenship of the parties.")
Q('5-14 · Erie: statute of frauds',f,"Redwood argues that the oral agreement is unenforceable under the Kansas statute that requires such agreements to be in writing. How should the federal court treat the argument?",
 "It should apply the Kansas writing requirement, because that law defines when a contract right exists, so it is substantive and the federal court sitting in diversity must follow it.",
 ["It should disregard the writing requirement, because the Federal Rules of Civil Procedure say nothing about whether an oral agreement is enforceable.",
  "It should disregard the writing requirement, because a rule of evidence about proving a contract is procedural and federal courts use their own procedure.",
  "It should apply the Kansas writing requirement only if Kansas state courts had already decided a case on the same facts.",
  "It should apply the writing requirement, because Erie requires a federal court to use state procedural rules in every diversity case."],
 "Answer: @\n\nThe purpose of the statute of frauds is to create or define rights under contract law, so it is substantive. A federal court in diversity applies the substantive law of the state where it sits. Erie does not require state procedural rules to be used.")
Q('5-15 · Erie: jury demand',f,"Colby's complaint does not ask for a jury, but he serves a written jury demand 10 days after Redwood's answer. Redwood asks the court to enforce the Kansas rule and to strike the demand as late. How should the court rule?",
 "The court should apply Federal Rule 38, because a rule about how and when to demand a jury is procedural, and Congress allowed the federal courts to regulate procedure through the Rules Enabling Act.",
 ["The court should apply the Kansas rule, because it is more recent than the Federal Rules and state law always controls in a diversity case.",
  "The court should apply the Kansas rule, because the timing of a jury demand will always affect who wins the case, which makes it substantive.",
  "The court should apply neither rule, because the Seventh Amendment sets the deadline for jury demands in every federal case.",
  "The court should apply the Kansas rule, because Erie requires a federal court to follow all the rules of the state where it sits."],
 "Answer: @\n\nUnder Hanna v. Plumer, when a Federal Rule of Civil Procedure covers the point and its purpose is to regulate procedure, the federal court uses the Federal Rule rather than a conflicting state rule. Erie requires state law only for substantive issues.")
Q('5-16 · Erie: same suit in state court',f+"\n\nAssume that instead Colby sues Redwood in a Kansas state court. Redwood does not remove the case.",
 "Which statement best describes the law that the Kansas court uses?",
 "The Kansas court uses Kansas procedural rules, including the Kansas jury-demand rule, because Erie and the Federal Rules of Civil Procedure govern federal courts and not state courts.",
 ["The Kansas court uses Federal Rule 38 for the jury demand, because state courts must follow the Federal Rules of Civil Procedure in cases between citizens of different states.",
  "The Kansas court uses federal common law, because the parties are citizens of different states and Erie requires the use of federal common law in such cases.",
  "The Kansas court uses the law of Connecticut, because Redwood is a Connecticut company and a defendant's home law governs in all cases.",
  "The Kansas court uses no procedural rule, because a state court cannot regulate its own procedure in a diversity case."],
 "Answer: @\n\nThe Erie doctrine addresses what law a federal court uses in a diversity case. State courts use their own procedural rules, and the Federal Rules of Civil Procedure apply only in federal courts.")
# ===== P5: notice and PJ / Nadia (4) =====
f="""This is the fact pattern for the next four questions.

Nadia Brooks owns a design studio in Chicago. She hired Omar Haddad, a freelance illustrator who is domiciled in Detroit, Michigan, to create the artwork for a campaign for her Chicago clients. Omar traveled to Chicago four times to meet with the clients, signed the contract with Nadia in her Chicago office, and delivered his work to the clients there. Nadia believes that Omar delivered artwork that he had copied from another artist and refused to pay him; she wants to sue Omar for $120,000 in damages. She also wants to sue Felix Roth, Omar's former business partner, who is domiciled in Michigan. Felix never entered Illinois, did not sign the contract, and had no role in the Chicago work, but Nadia believes he helped to copy the artwork. Nadia knows Omar's home address and email address in Detroit. Felix moved out of his Detroit apartment eight months ago without leaving a forwarding address, and Nadia's investigator has searched the public records and social media without finding him. Nadia files her suit in a state court in Illinois. Illinois's long-arm statute reaches to the limits of the Constitution."""
Q('5-17 · Nadia: notice to Omar',f,"Nadia asks which notice she must give to Omar. Which statement best describes the notice requirement for him?",
 "She must use a method reasonably calculated to reach him, such as personal service or mail to the address she knows, because more information requires more direct notice.",
 ["She may give notice only by publication in a newspaper, because publication is sufficient for every defendant who lives outside the state.",
  "She does not need to give him notice, because the court will have personal jurisdiction over him once the suit is filed.",
  "She may give notice by publication, but only if Omar agrees in advance that publication is enough.",
  "She must give him notice in person in Illinois, because service of process outside the state is never valid."],
 "Answer: @\n\nDue process requires notice reasonably calculated to inform the defendant of the suit (Mullane). Where the plaintiff has a defendant's address, mail or personal delivery is the expected method, and publication is not enough.")
Q('5-18 · Nadia: notice to Felix',f,"Which statement best describes the notice that Nadia must give to Felix?",
 "Because she lacks any address after a diligent search, a less direct method such as publication may satisfy due process for Felix, even though Omar must be given more direct notice.",
 ["Notice to Felix must be exactly the same as the notice to Omar, because all defendants in the same suit must receive identical notice.",
  "Nadia cannot sue Felix, because a plaintiff who cannot locate a defendant can never satisfy the notice requirement.",
  "Notice to Felix is unnecessary, because he never entered Illinois and the court cannot have jurisdiction over him.",
  "Nadia must give notice to Felix by serving Omar, because the two were partners and Omar is his agent."],
 "Answer: @\n\nThe type of notice depends on how much information the plaintiff has, and it can differ for different defendants in the same suit. After diligent efforts fail, publication or another substitute method can be adequate. Notice is a separate requirement from personal jurisdiction.")
Q('5-19 · Nadia: PJ over Omar',f,"Omar moves to dismiss for lack of personal jurisdiction. Which of these is the likeliest outcome?",
 "The motion would likely be denied, because Omar purposefully availed himself of Illinois by traveling there, signing the contract there and delivering work there, and the claim arises out of those activities.",
 ["The motion would likely be granted, because Omar is domiciled in Michigan, and an Illinois court can have general jurisdiction only over Illinois domiciliaries.",
  "The motion would likely be granted, because the plaintiff's own residence in Illinois is the only contact between Omar and the state.",
  "The motion would likely be denied, because Omar is subject to general jurisdiction in every state where he has traveled for business.",
  "The motion would likely be granted, because a long-arm statute that reaches the limits of the Constitution never applies to an individual."],
 "Answer: @\n\nSpecific jurisdiction asks about the defendant's own purposeful contacts (Omar's trips, the Chicago contract and the delivery), whether the claim arises out of them, state interest (Illinois plaintiff and clients) and reasonableness. Domicile elsewhere does not prevent specific jurisdiction.")
Q('5-20 · Nadia: PJ over Felix',f,"Felix moves to dismiss for lack of personal jurisdiction. Which of these is the likeliest outcome?",
 "The motion would likely be granted, because Felix has no contacts with Illinois, and jurisdiction over Omar does not give the court jurisdiction over a different defendant.",
 ["The motion would likely be denied, because jurisdiction over Omar extends to every defendant who is sued in the same case.",
  "The motion would likely be denied, because Nadia's Illinois business gives Illinois an interest in the suit, which is enough by itself.",
  "The motion would likely be denied, because Felix was properly given notice by publication, and notice supplies jurisdiction.",
  "The motion would likely be granted, because partners who live in Michigan can be sued only in a Michigan state court."],
 "Answer: @\n\nPersonal jurisdiction is analyzed separately for each defendant, based on that defendant's own contacts. Interest alone does not satisfy the test, and notice is a separate requirement that does not create jurisdiction.")
# ===== P6: Wendell / counterclaims (4) =====
f="""This is the fact pattern for the next four questions.

Wendell Pratt, a citizen of Oregon, bought a transmission for his truck from Zenith Auto Parts, Inc., which is incorporated in Washington with its headquarters in Seattle. When the transmission failed, Wendell sued Zenith in the United States District Court for the District of Oregon for breach of warranty, seeking $150,000. Zenith's answer asserts two counterclaims against Wendell. The first claim says that Wendell misused the transmission by towing loads that were far too heavy, which voids the warranty and makes him liable to Zenith for $12,000 in damage to its test equipment. The second claim seeks $20,000 that Wendell still owes for an unrelated order of brake parts that he bought from Zenith the year before. Zenith also files a third-party complaint under Rule 14 against Gearbox Corp., which is incorporated in Washington with its headquarters in Tacoma. Gearbox manufactured the transmission, and Zenith seeks indemnification from Gearbox for any amount that Zenith owes to Wendell."""
Q('5-21 · Wendell: compulsory counterclaim',f,"Does the federal court have subject matter jurisdiction over Zenith's counterclaim for the $12,000 in damage to its test equipment?",
 "Yes. The counterclaim arises out of the same transaction as Wendell's claim, so it is compulsory and falls within the court's supplemental jurisdiction regardless of its amount.",
 ["No. The counterclaim is for less than $75,000, so the court lacks jurisdiction unless Zenith adds it to the unrelated claim to exceed the minimum.",
  "No. A defendant may bring a counterclaim only if the plaintiff consents to it.",
  "Yes. Zenith and Wendell are diverse, and the court may aggregate the counterclaim with Wendell's $150,000 claim to find the amount in controversy.",
  "No. A counterclaim is a defense and not a claim, so subject matter jurisdiction does not apply to it."],
 "Answer: @\n\nA compulsory counterclaim arises from the same transaction or occurrence, and supplemental jurisdiction is available for it with no minimum amount. Offsets and counterclaims are not added to the plaintiff's amount in controversy.")
Q('5-22 · Wendell: permissive counterclaim',f,"Does the federal court have subject matter jurisdiction over Zenith's counterclaim for the $20,000 owed on the unrelated brake parts?",
 "No. The claim is not related to Wendell's claim, so supplemental jurisdiction is unavailable, and it is not above $75,000, so there is no diversity.",
 ["Yes. The parties are diverse, and the court may hear any counterclaim between the same parties regardless of its amount.",
  "Yes. Rule 13 allows a defendant to bring any claim against the plaintiff, and Rule 13 supplies the jurisdiction needed.",
  "Yes. The counterclaim is compulsory because both claims involve parts that Wendell bought from Zenith.",
  "No. The counterclaim would be proper only if it were brought as a cross-claim against Gearbox."],
 "Answer: @\n\nA permissive counterclaim is unrelated to the main claim, so it needs its own basis for jurisdiction. There is diversity but the claim is not over $75,000, and the joinder rule does not supply jurisdiction.")
Q('5-23 · Wendell: impleader without diversity',f,"Does the federal court have subject matter jurisdiction over Zenith's claim against Gearbox?",
 "Yes. The indemnification claim is part of the same case or controversy, and §1367(b) does not limit a defendant's claim against a party it impleads.",
 ["No. Zenith and Gearbox are both citizens of Washington, so there is no diversity, and supplemental jurisdiction cannot be used to fix that.",
  "No. Impleader is allowed only when the third-party defendant is a citizen of a different state from the third-party plaintiff.",
  "Yes. Gearbox is a manufacturer, and a manufacturer can always be impleaded in federal court without regard to citizenship.",
  "Yes, but only if Wendell also asserts a claim against Gearbox."],
 "Answer: @\n\nWhen the court has diversity jurisdiction, §1367(b) prevents a plaintiff from adding a party who destroys diversity, but a defendant may implead a party even if they share a state. The indemnity claim is related to the original claim under §1367(a).")
Q('5-24 · Wendell: plaintiff sues Gearbox',f+"\n\nAfter Gearbox is impleaded, Wendell amends his complaint to assert a claim directly against Gearbox for $150,000.",
 "Does the court have subject matter jurisdiction over Wendell's claim against Gearbox?",
 "Yes. Wendell, a citizen of Oregon, and Gearbox, a citizen of Washington, are diverse, and the amount exceeds $75,000, so the claim has its own basis and §1367(b) is not a problem.",
 ["No. Section 1367(b) bars every claim by a plaintiff against a party who was impleaded under Rule 14.",
  "No. Zenith and Gearbox are both citizens of Washington, so diversity is destroyed for the entire case.",
  "Yes. The claim is related to the original claim, so supplemental jurisdiction applies without any need to examine diversity.",
  "No. A plaintiff may bring claims only against the defendants that he named in his original complaint."],
 "Answer: @\n\nSection 1367(b) only limits supplemental jurisdiction. If the plaintiff's claim has an independent basis such as diversity, the court can hear it. Oregon versus Washington with $150,000 is complete diversity.")
