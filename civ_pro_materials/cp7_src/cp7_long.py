L3="""This is the fact pattern for questions A-G only.

Helena Strand lives in Portland, Maine. At a boat show held at a convention center in Boston, Massachusetts, in April, she bought a forty-foot sailing yacht from Marino Yachts, Inc. Marino is incorporated in Florida, and its officers direct and control its operations from its headquarters in Miami. Marino has no office or dealership in Massachusetts, but it rents a booth at the Boston boat show every April, sells yachts there to buyers from across New England, and had sold nine yachts at that show in the past three years. Marino also advertises in national sailing magazines. Helena paid for the yacht in Boston, and Marino shipped it from its Miami yard to Portland.

The yacht's diesel engine was made by Harbor Diesel, Inc., which is incorporated in Michigan and has its headquarters in Detroit. Harbor sells engines only to boat builders. It sold this engine to Marino in Michigan, shipped it to Marino's yard in Miami, and has never sold or shipped an engine to anyone in Massachusetts. Harbor does not advertise there and has no customers there.

In July, Helena invited her friend Ivor Lindqvist, who lives in Worcester, Massachusetts and has been domiciled there for twenty years, on a cruise to Nova Scotia, Canada. Off the coast of Nova Scotia, the engine overheated, and a fuel line burst, and Ivor was badly burned. A hospital in Halifax, Nova Scotia treated him for three weeks, and he then returned to Massachusetts, where he continues to receive treatment. Ivor's medical expenses and lost income total $600,000. Most of the witnesses to the accident, including the Canadian coast guard crew who rescued him, and the Halifax doctors, are in Canada. Marino's records and its mechanics are in Florida, and Harbor's engineering records are in Michigan.

Helena's insurer has already paid her for the damage to the yacht, and Helena herself was not hurt. Ivor had met Helena through a sailing club and had never dealt with either company. Before the cruise, Marino's salesman, who had met Helena at the Boston show, told her that the engine had been inspected at the Miami yard and was safe for ocean passages. After the accident, a marine engineer hired by Ivor concluded that the fuel line had been installed too close to the exhaust manifold at the Miami yard, and also that the engine's fuel line fitting was weaker than the specification that Harbor had published in its catalogue to boat builders. Harbor says that it has no relationship with Ivor and that it sold the engine to Marino with a written warning about installation, which Marino ignored. Marino says that it relied on Harbor's specifications. Ivor decided to sue in Boston because he lives in Massachusetts, his doctors are there, and he believes that a Massachusetts jury will be more sympathetic. Ivor sues Marino and Harbor Diesel together in the United States District Court for the District of Massachusetts, in Boston, for negligence and product liability under state law. Massachusetts's long-arm statute extends to the limits of the Constitution. Both defendants were properly served."""
Q('7-47 · yacht: SMJ',L3,"A. Does the federal court have subject matter jurisdiction over Ivor's suit against both defendants?",
 "Yes, because Ivor is a citizen of Massachusetts, Marino is a citizen of Florida, Harbor is a citizen of Michigan, no plaintiff shares a state with a defendant, and the amount exceeds $75,000.",
 ["No, because the accident happened in Canada, and a federal court cannot hear a claim based on an injury that occurred outside the United States.",
  "No, because Helena, who bought the yacht in Massachusetts, is a necessary party, and the court cannot hear the case without her.",
  "Yes, because a claim for personal injury is a federal question whenever the injury occurs on the high seas or in foreign waters.",
  "No, because Marino sold the yacht at a boat show in Boston, which makes Marino a citizen of Massachusetts."],
 "Answer: @\n\nDiversity is complete and the amount is over $75,000. A corporation is a citizen only of its state of incorporation and of its principal place of business. Selling at a trade show does not change a corporation's citizenship. Helena would be a joint tortfeasor or witness, not a required party.")
Q('7-48 · yacht: PJ over Marino',L3,"B. Marino moves to dismiss for lack of personal jurisdiction. Which of the following is the likeliest outcome?",
 "The motion would likely be denied, because Marino purposefully availed itself of Massachusetts by selling this yacht at the Boston show, the claim arises out of that sale, and Massachusetts has an interest because Ivor lives there.",
 ["The motion would likely be granted, because Marino is not at home in Massachusetts, and the injury occurred in Canada, not in Massachusetts.",
  "The motion would likely be granted, because Helena, not Ivor, was the buyer, and the plaintiff must be the person who dealt with the defendant.",
  "The motion would likely be denied, because Marino advertises nationally, and national advertising creates general jurisdiction in every state.",
  "The motion would likely be denied, because Massachusetts's long-arm statute reaches the limits of the Constitution, and nothing else need be shown."],
 "Answer: @\n\nSpecific jurisdiction requires availment, arising out of or relating to the claim, state interest and reasonableness. Marino sold the yacht in Boston, the claim concerns that yacht, and Ivor is domiciled in Massachusetts, so the state has an interest. The place of injury is not the only possible basis for jurisdiction.")
Q('7-49 · yacht: PJ over Harbor',L3,"C. Harbor moves to dismiss for lack of personal jurisdiction. Which of the following is the likeliest outcome?",
 "The motion would likely be granted, because Harbor is not at home in Massachusetts and has no purposeful contacts with it, and Marino's presence in Boston, and Ivor's residence there, are not Harbor's own contacts.",
 ["The motion would likely be denied, because jurisdiction over Marino extends to every other defendant sued in the same case.",
  "The motion would likely be denied, because Massachusetts has an interest in a case brought by one of its citizens, and interest alone satisfies the test.",
  "The motion would likely be denied, because Harbor's engine reached Massachusetts waters on Helena's yacht, and that is enough availment.",
  "The motion would likely be granted, because a company incorporated in Michigan can be sued only in Michigan."],
 "Answer: @\n\nPersonal jurisdiction is analyzed separately for each defendant. Harbor never sold or shipped anything to Massachusetts, and the plaintiff's residence and another defendant's activities do not supply Harbor's own availment. Interest alone does not satisfy the test.")
Q('7-50 · yacht: venue in Massachusetts',L3,"D. Marino and Harbor move to dismiss for improper venue. Which of the following is the likeliest outcome?",
 "The motion would likely be denied, because venue is proper under §1391(b)(2) in the district where a substantial part of the events giving rise to the claim occurred, here the Boston sale, even though (b)(1) is not met.",
 ["The motion would likely be granted, because venue under §1391(b)(1) is proper only in the district where both defendants reside, and they reside in different states.",
  "The motion would likely be granted, because venue is proper only where the injury occurred, and the injury occurred in Canada.",
  "The motion would likely be denied, because venue is proper in any district where the plaintiff lives.",
  "The motion would likely be granted, because venue is improper whenever one defendant is not subject to personal jurisdiction in the district."],
 "Answer: @\n\nGo through §1391(b) in order. The defendants do not all reside in one state, so (b)(1) fails. Section 1391(b)(2) allows venue where a substantial part of the events occurred. Venue and personal jurisdiction are analyzed separately.")
Q('7-51 · yacht: §1404 transfer',L3,"E. Assume that the claims against Marino remain in the case, and Marino moves to transfer the case to the United States District Court for the Southern District of Florida, where its records and mechanics are located. Which statement best describes the motion?",
 "The court may grant it under §1404(a) if Florida is a district where the case could have been brought, or the parties consent, and transfer is more convenient and serves the interest of justice, even though venue in Massachusetts is proper.",
 ["The court must deny it, because venue in Massachusetts is proper, and §1404(a) applies only if the court's venue is improper.",
  "The court may grant it only under §1406(a), because a transfer that is requested by a defendant always requires a finding of improper venue.",
  "The court should dismiss the case rather than transfer it, because §1404(a) allows only dismissal when another federal district is more convenient.",
  "The court may transfer the case to a Florida state court, because Florida is where the defendant has its headquarters."],
 "Answer: @\n\nSection 1404(a) permits transfer from a proper venue to another federal district where the case could have been brought, or to which the parties consent. Section 1406 applies to improper venue, and a federal court cannot transfer to a state court.")
Q('7-52 · yacht: forum non conveniens',L3,"F. Marino also argues that the case should be heard in Nova Scotia, where the accident occurred and where most of the witnesses are. Which statement best describes the doctrine that Marino would rely on?",
 "Forum non conveniens, which allows dismissal when a foreign country is a much more convenient forum, but it is used rarely, and the court cannot transfer the case to a foreign court.",
 ["Section 1404(a), which allows the Massachusetts court to transfer the case to a Canadian court that is more convenient.",
  "Section 1406(a), which allows the court to transfer the case to Canada because venue is improper in a district where the accident did not occur.",
  "Rule 12(b)(7), which allows dismissal because a Canadian court is a necessary party to the case.",
  "Removal, which allows the defendants to move the case to the country where the accident occurred."],
 "Answer: @\n\nForum non conveniens has factors similar to §1404, but the better forum is in a foreign country, and the remedy is dismissal, not transfer. The doctrine is used rarely. A federal court cannot transfer a case to a foreign court.")
Q('7-53 · yacht: waiver by omission',L3,"G. Assume that Harbor's first response to the complaint is a Rule 12 motion that argues only that venue is improper. The court denies it. Harbor then files an answer that, for the first time, raises lack of personal jurisdiction. Which statement best describes the effect of this sequence?",
 "Harbor waived the personal jurisdiction defense, because it was available when Harbor made its first Rule 12 motion and Harbor left it out of that motion.",
 ["Harbor did not waive the defense, because a defense may be raised in the answer even if it was left out of an earlier Rule 12 motion.",
  "Harbor waived all of its defenses, including failure to state a claim and lack of subject matter jurisdiction, because it did not raise them together.",
  "Harbor did not waive the defense, because the denial of its venue motion revived every other defense under Rule 12.",
  "Harbor waived the defense only if Ivor proves that he relied on Harbor's silence."],
 "Answer: @\n\nDefenses of lack of personal jurisdiction, improper venue, insufficient process and insufficient service of process are lost if they are omitted from the first Rule 12 motion (or the first answer, if there is no motion). Subject matter jurisdiction and failure to state a claim survive.")
L4="""This is the fact pattern for questions H-N only.

Oakmont Court is a four-story apartment building in Indianapolis, Indiana. It is owned and managed by Oakmont Management, Inc., which is incorporated in Delaware and has its headquarters, where its officers direct and control its operations, in Chicago, Illinois. In the spring, Oakmont hired Ridge Roofing, Inc., which is incorporated in Indiana and has its headquarters in Fort Wayne, Indiana, to replace the building's roof. Ridge's workers left a propane torch burning on the roof overnight.

That night, a fire started on the roof and spread to the fourth floor. Karen Walsh, who has been domiciled in Indianapolis for fifteen years, lost her belongings and was burned while escaping, with total damages of $200,000. Luis Ortega, who has lived in Indianapolis since 2019 and plans to stay there permanently, lost his belongings and suffered smoke injuries, with total damages of $120,000. Both are tenants on the fourth floor. Both leases were signed with Oakmont.

Oakmont says that the fire was caused by a candle that Karen left burning on her balcony, and that the candle ignited her curtains, so that she is responsible for the fire damage to the building, which is $90,000. Oakmont also says that Ridge Roofing is responsible for the fire because of the torch, and that if Oakmont is held liable to the tenants, Ridge must reimburse it, because their roofing contract includes a promise by Ridge to indemnify Oakmont for fire damage caused by its work.

Beacon Mutual Insurance Company, which is incorporated in Ohio with its headquarters in Columbus, insures Oakmont for fire damage. Beacon has told Oakmont that it will pay any judgment against Oakmont up to $1,000,000 but will refuse to pay if the court finds that Oakmont's own negligence was the cause. Beacon has no other role in the dispute.

Karen wants to sue in federal court. She believes that Oakmont and Ridge Roofing both caused the fire. Luis wants to sue Oakmont along with her. Oakmont's property manager has told the tenants that the building's fire alarm system was disabled for the roofing work, and the Indianapolis fire department has issued a report that points to the unattended torch as the most likely source of the fire, although it also found candle wax on Karen's balcony. Karen says that she blew out her candles before she went to sleep. Luis was at work and has no connection with the candle. Both tenants have been living in temporary housing for six months, and neither of them has any other claim against Oakmont. Ridge Roofing has told the tenants that it will fight any claim, that its employees followed Oakmont's schedule, and that Oakmont changed the plans for the roof at the last minute. Indiana has a statute, which is not covered by any Federal Rule, providing that a plaintiff whose fault is greater than 50 percent of the total fault cannot recover anything from any defendant. Assume that Oakmont, Ridge and Beacon would all be properly served and that personal jurisdiction is not an issue for any defendant."""
Q('7-54 · Oakmont: Karen v. Oakmont',L4,"H. Karen sues Oakmont alone in the United States District Court for the Southern District of Indiana, in Indianapolis, for $200,000 under state law. Does the court have subject matter jurisdiction?",
 "Yes, because Karen is a citizen of Indiana, Oakmont is a citizen of Delaware and Illinois, no plaintiff shares a state with a defendant, and the amount exceeds $75,000.",
 ["No, because Oakmont owns property in Indiana, so it is a citizen of Indiana, and diversity is lacking.",
  "No, because Oakmont's contract with Karen is a lease of Indiana land, and claims about land can be heard only in a state court.",
  "Yes, because a claim involving a fire is a federal question whenever the damage exceeds $75,000.",
  "No, because Karen is a tenant of Oakmont, and a tenant and a landlord are treated as citizens of the same state."],
 "Answer: @\n\nA corporation is a citizen of its state of incorporation and of its principal place of business (nerve center). Oakmont is a citizen of Delaware and Illinois. Owning property in a state does not create citizenship there.")
Q('7-55 · Oakmont: Luis joins',L4,"I. Karen sues Oakmont, and Luis joins as a co-plaintiff under Rule 20 with his own $120,000 claim against Oakmont for the same fire. Does the court have subject matter jurisdiction over Luis's claim?",
 "Yes, because Luis is a citizen of Indiana, Oakmont is a citizen of Delaware and Illinois, and his $120,000 claim has its own basis in diversity, and Rule 20 allows the joinder because the claims arise from the same fire.",
 ["No, because Luis and Karen are citizens of the same state, so the plaintiffs share a state and diversity is lacking.",
  "No, because plaintiffs may join only if one of them has a claim under a federal statute.",
  "Yes, because Luis's claim and Karen's claim are added together to reach the amount, and a total of $320,000 exceeds $75,000.",
  "No, because Rule 20 allows joinder of plaintiffs only if they are represented by the same lawyer."],
 "Answer: @\n\nDiversity only requires that no plaintiff share a state with any defendant. Two plaintiffs from the same state is not a problem. Luis's claim has its own diverse parties and amount over $75,000.")
Q('7-56 · Oakmont: Karen adds Ridge',L4,"J. Karen amends her complaint to add Ridge Roofing as a defendant, on a negligence claim for the same fire. Does the court have subject matter jurisdiction over her claim against Ridge?",
 "No, because Karen and Ridge are both citizens of Indiana, so there is no diversity, and §1367(b) prevents a plaintiff in a diversity case from using supplemental jurisdiction to add a defendant who destroys diversity.",
 ["Yes, because the claim arises from the same fire as her claim against Oakmont, so it is part of the same case or controversy under §1367(a).",
  "Yes, because Ridge's liability is derivative of Oakmont's, and derivative liability gives the court supplemental jurisdiction.",
  "No, because a plaintiff may sue only one defendant in a single case.",
  "Yes, because Rule 20 allows Karen to join Ridge, and joinder under Rule 20 supplies jurisdiction."],
 "Answer: @\n\nWhen the court's original jurisdiction rests solely on diversity, §1367(b) bars supplemental jurisdiction over claims by plaintiffs against persons joined under Rule 20, and the plaintiff cannot add a party who destroys diversity.")
Q('7-57 · Oakmont: counterclaim',L4,"K. Karen sues Oakmont. Oakmont asserts a counterclaim against Karen for the $90,000 fire damage to the building, caused, it says, by her candle. Does the court have subject matter jurisdiction over the counterclaim?",
 "Yes, because the counterclaim arises from the same fire as Karen's claim, so it is compulsory and is within supplemental jurisdiction even though it is for more than the amount needed, and there is also diversity between the parties.",
 ["No, because Oakmont's counterclaim is for less than Karen's claim, and a counterclaim must be larger than the plaintiff's claim.",
  "No, because a counterclaim can be heard only in state court when the plaintiff chose federal court.",
  "Yes, but only because the counterclaim exceeds $75,000, and the court cannot use supplemental jurisdiction for a counterclaim.",
  "No, because a counterclaim is merely a defense and not a claim over which the court has jurisdiction."],
 "Answer: @\n\nA counterclaim arising from the same transaction or occurrence is compulsory and falls within supplemental jurisdiction with no minimum amount. If it is not brought, Oakmont could lose the right to bring it later. Here, diversity independently exists too.")
Q('7-58 · Oakmont: impleader of Ridge',L4,"L. Karen sues only Oakmont. Oakmont files a third-party complaint under Rule 14 against Ridge, seeking indemnification under the roofing contract. Does the court have subject matter jurisdiction over the third-party claim, even though Ridge and Oakmont are not both from Indiana?",
 "Yes, because Oakmont (Delaware and Illinois) and Ridge (Indiana) are diverse, and the claim is also within supplemental jurisdiction because it is part of the same case, and §1367(b) does not limit a defendant's impleader.",
 ["No, because Ridge shares Indiana citizenship with Karen, and a defendant may not implead a person who shares the plaintiff's state.",
  "No, because indemnification under a contract is a claim that can be heard only if Karen consents.",
  "Yes, but only because Oakmont and Ridge are diverse, since supplemental jurisdiction is never available for an impleader.",
  "No, because Ridge is not liable to Karen, and impleader is allowed only against a person liable to the plaintiff."],
 "Answer: @\n\nImpleader requires that the third party be derivatively liable to the defendant (here, by indemnity). The claim is evaluated between Oakmont and Ridge. Section 1367(b) restricts plaintiffs' claims, not a defendant's third-party claim.")
QF('7-59 · Oakmont: Beacon intervenes',L4,"M. Beacon moves to intervene as of right under Rule 24(a). Which of the following must Beacon show?",
 ["That its motion is timely.",
  "That it has an interest in the subject of the action, because it may have to pay a judgment against Oakmont, and that the result may impair its ability to protect that interest.",
  "That the existing parties do not adequately represent its interest.",
  "Answers A and B only.",
  "Answers A, B and C."],4,
 "Answer: E\n\nIntervention as of right requires a timely motion, an interest relating to the subject of the action, a risk of impairment by the outcome, and inadequate representation by the existing parties. All three listed items are part of the test.")
Q('7-60 · Oakmont: Indiana fault statute',L4,"N. Oakmont argues that the Indiana statute barring recovery by a plaintiff who is more than 50 percent at fault applies to Karen in federal court. Which statement best describes how the federal court should treat the statute?",
 "The court should apply the Indiana statute, because it defines when a plaintiff may recover, so it is substantive and outcome determinative, and no Federal Rule covers it, so a federal court sitting in diversity follows state substantive law.",
 ["The court should disregard the statute, because the rules of comparative fault are rules of procedure that federal courts decide for themselves.",
  "The court should disregard the statute, because Erie applies only to the question of whether a claim may be filed in federal court.",
  "The court should apply the statute only if Karen filed in Indiana state court first, because Erie applies only to cases that begin in state court.",
  "The court should apply the statute only if Oakmont is a citizen of Indiana, because a state's recovery rules apply only to its own citizens."],
 "Answer: @\n\nUnder Erie, a federal court in diversity applies state substantive law. A statute that determines whether a plaintiff can recover affects the outcome and defines rights, so it is substantive. No Federal Rule covers the subject.")
