Q=[]
def S(grp,t,sub,q,right,wrongs,why,facts=''):
    assert len(wrongs)==4
    Q.append(dict(grp=grp,t=t,sub=sub,q=q,right=right,wrongs=wrongs,why=why,facts=facts))
P1="""Marta Kellerman has lived in Reno, Nevada, for nine years and plans to stay there. While visiting Bend, Oregon, she rented an electric bicycle from Ridgeline Outfitters, Inc., a Delaware corporation whose headquarters and every store are in Portland, Oregon. Ridgeline has no stores, employees, or sales in Nevada. On a downhill ride the bicycle's front brake failed, Marta was thrown to the pavement, and she broke her wrist and shoulder.

Marta's injuries kept her out of work for four months, and her surgeon expects permanent loss of motion in her right wrist. Ridgeline's rental agreement required customers to sign a safety acknowledgment, which Marta signed, and Ridgeline's mechanics say they inspected the bicycle's brakes each morning of the rental season. Ridgeline's inspection log for that bicycle has gaps for the three days before the accident. Marta's lawyer has also found that the manufacturer's manual calls for the brake assembly to be replaced after a fixed number of miles, and that the bicycle had passed that mark.

Ridgeline had bought the bicycle from Calder Components, Inc., a Nevada corporation with its principal place of business in Reno. Calder, in turn, had bought the brake assembly through a website run by Tomas Vail, a sole proprietor who lives in Boise, Idaho. Vail's website is open to anyone in the country. Calder placed its order from Reno and gave a Reno shipping address, and Vail shipped the assembly there. Vail has never sold or shipped anything to a buyer in Oregon, has never been to Oregon, and has no Oregon customers. Calder later installed the assembly in the bicycle and shipped the bicycle to Ridgeline in Portland.

Vail operates alone out of a rented garage in Boise. He assembles the brake units from parts he buys from an overseas factory and lists them on a general e-commerce site and on his own page. He pays no one in Oregon, has no sales representatives, and has never advertised in any Oregon publication. His records show shipments to buyers in eleven states, none of them Oregon. Calder's purchasing manager found his page by searching for replacement brakes and placed the order by email.

Marta sued Ridgeline and Vail in the United States District Court for the District of Oregon, pleading only state-law negligence and products-liability counts. She seeks $140,000 from Ridgeline and, in a separate count, $95,000 from Vail. Oregon's long-arm statute reaches to the limits of the United States Constitution.

Vail's first filing was a motion to dismiss for failure to state a claim and for improper venue. He did not mention personal jurisdiction. The court denied the motion. A month later Vail filed a second motion, this time to dismiss for lack of personal jurisdiction.

Ridgeline answered and filed a third-party complaint against Calder, seeking indemnity for anything Ridgeline must pay Marta. Marta then amended her complaint to add a $120,000 negligence claim directly against Calder. Calder moves to dismiss that claim for lack of subject matter jurisdiction.

Ridgeline also asks the court to transfer the whole case to the District of Nevada under §1404(a), because Marta, Calder, and several medical witnesses are in Reno. Marta and Vail refuse to consent to the transfer."""
S('A','Subject Matter Jurisdiction','Complete diversity; forum citizenship irrelevant to SMJ',
"Does the federal court have subject matter jurisdiction over Marta's claims against Ridgeline and Vail as originally filed?",
"Yes. Marta (Nevada) is diverse from Ridgeline (Delaware and Oregon) and from Vail (Idaho), and each claim exceeds $75,000.",
["No. Ridgeline's Oregon headquarters make it a forum citizen, and a forum defendant defeats diversity jurisdiction in federal court.",
 "No. Because Marta pleaded only state-law counts, a federal court can hear them only through supplemental jurisdiction, which is missing.",
 "Yes, but only against Ridgeline, because Marta may not combine her claims against two defendants to reach the amount in controversy.",
 "Yes, because Marta was injured in Oregon, and an injury within the forum gives the federal court jurisdiction over the whole case."],
"Diversity requires every plaintiff to be diverse from every defendant, and the amount must exceed $75,000. Marta is a Nevada citizen; Ridgeline is a citizen of Delaware (incorporation) and Oregon (principal place of business); Vail is an Idaho citizen. Each claim independently exceeds $75,000, so no aggregation or supplemental jurisdiction is needed. A defendant's Oregon citizenship matters only to the forum-defendant rule on removal, not to original federal jurisdiction.",P1)
S('A','Venue','§1391: substantial part of events',
"Vail's first motion asked the court to dismiss for improper venue, and the court denied it. Was the ruling correct?",
"Yes. A substantial part of the events giving rise to the claim, the brake failure and injury, occurred in Oregon, so venue is proper there.",
["No. Venue is proper only in a district where every defendant resides, and Vail lives in Idaho while Ridgeline is based in Oregon.",
 "No. Venue turns on whether Vail has minimum contacts with Oregon, and he has none, so the Oregon district is an improper venue.",
 "Yes, but only because Ridgeline resides in Oregon and Vail waived his venue objection by also raising failure to state a claim.",
 "Yes, but only because Marta chose Oregon, and a plaintiff's choice of a district always makes venue proper there."],
"Venue is a statutory question separate from personal jurisdiction. Under §1391, venue lies where a substantial part of the events occurred. The accident and brake failure occurred in Bend, Oregon, so venue is proper there as to both defendants even though Vail lives elsewhere.",P1)
S('A','Personal Jurisdiction','Purposeful availment; third party\'s unilateral act',
"Setting aside any waiver, would Oregon courts have personal jurisdiction over Vail consistent with due process?",
"No. Vail never reached out to Oregon; the bicycle reached Oregon only through Calder's later, independent act, so he did not purposefully avail himself of Oregon.",
["Yes. Vail sold a brake assembly that foreseeably could end up in any state, and an injury caused in Oregon is enough for jurisdiction.",
 "Yes. Vail's website is accessible to Oregon residents, and Oregon has a strong interest in protecting people injured within its borders.",
 "Yes. Oregon's long-arm statute reaches to constitutional limits, so the only remaining question is whether the claim arose in Oregon.",
 "No, but only because Vail is not a citizen of Oregon; a defendant who lived there would be subject to specific jurisdiction."],
"Specific jurisdiction requires the defendant's own purposeful availment of the forum. Vail sold to a Reno buyer and has no Oregon sales or customers. Calder's decision to resell and ship the bicycle to Oregon is a third party's unilateral act and cannot supply Vail's contacts. Oregon's interest and the plaintiff's injury there do not substitute for the defendant's own contacts.",P1)
S('A','Rule 12','Omitted PJ defense waived by first motion',
"What is the likely result of Vail's second motion, to dismiss for lack of personal jurisdiction?",
"Denied, because Vail omitted the defense from his first Rule 12 motion, so he waived it even though he had no Oregon contacts.",
["Granted, because personal jurisdiction is a constitutional limit that cannot be waived once the defendant has no forum contacts.",
 "Granted, because his earlier motion raised only venue and failure to state a claim, which do not amount to a general appearance.",
 "Denied, but only because Vail's venue objection in the first motion consented to the court's authority over his person.",
 "Denied, because personal jurisdiction objections must always be raised in the answer and never in a pre-answer motion."],
"Personal jurisdiction, venue, process, and service are waived if omitted from a party's first Rule 12 motion or answer. Vail raised venue and failure to state a claim in his first motion but left out personal jurisdiction, so he waived it. Subject matter jurisdiction, by contrast, can never be waived.",P1)
S('A','Joinder','Rule 14: derivative liability and SMJ for impleader',
"Is Ridgeline's third-party complaint against Calder a proper impleader that the federal court can hear?",
"Yes. Calder would be derivatively liable to Ridgeline for indemnity, and the claim is within the court's jurisdiction, so Marta's shared Nevada citizenship is irrelevant.",
["No. Calder and Marta are both Nevada citizens, so there is no complete diversity and the third-party claim must be dismissed.",
 "No. Impleader is available only to a plaintiff who wants to bring in a party who is also liable to the plaintiff.",
 "Yes, but only if the amount of Ridgeline's indemnity claim against Calder independently exceeds $75,000 and Marta consents.",
 "Yes, but only after Marta joins Calder as a defendant, because a defendant may not bring in a new party on its own."],
"Rule 14 lets a defendant bring in a person who is or may be liable to it for all or part of the plaintiff's claim, and indemnity is derivative liability. Ridgeline (Delaware and Oregon) is diverse from Calder (Nevada), and §1367(a) also reaches the claim because it is part of the same case. Section 1367(b) restricts plaintiffs' claims, not a defendant's impleader.",P1)
S('A','Supplemental Jurisdiction','§1367(b): plaintiff vs. Rule 14 party',
"What is the likely result of Calder's motion to dismiss Marta's $120,000 direct claim against it?",
"Granted. Marta and Calder are both Nevada citizens, so the claim has no diversity, and §1367(b) bars a plaintiff's claim against a Rule 14 party in a diversity-only case.",
["Denied. The claim arises from the same case or controversy as Marta's other claims, so §1367(a) supplies jurisdiction over it.",
 "Denied. Calder is already a party through the third-party complaint, and a party properly in the case cannot challenge jurisdiction.",
 "Denied. The claim exceeds $75,000, and the amount in controversy is the only requirement for a plaintiff's added claims.",
 "Granted, but only if Calder objected in its first Rule 12 motion; otherwise it waived the subject matter jurisdiction objection."],
"Marta's claim against Calder shares Nevada citizenship on both sides, so there is no independent diversity. Section 1367(a) would reach it, but §1367(b) removes supplemental jurisdiction for claims by plaintiffs against persons joined under Rules 14, 19, 20, or 24 when the case rests only on diversity. Subject matter jurisdiction cannot be waived or conferred by consent.",P1)
S('A','Venue','§1404(a) transfer: could have been brought or consent',
"Should the court grant Ridgeline's motion to transfer the case to the District of Nevada under §1404(a)?",
"No. The case could not have been brought in Nevada because Ridgeline has no Nevada contacts, and Marta and Vail do not consent.",
["Yes. Convenience of the witnesses and the location of Calder and Marta in Reno outweigh the fact that Oregon is also a proper venue.",
 "Yes. Transfer under §1404(a) is available whenever the transferee district is more convenient, regardless of where the case could have been filed.",
 "No. A transfer under §1404(a) is available only when the original venue is improper, and venue in Oregon is proper.",
 "No. A transfer would require dismissal first under Rule 12(b)(3), and Ridgeline never moved on that ground."],
"Section 1404(a) permits transfer even when venue is proper, but only to a district where the case could have been brought or to one all parties consent to. Ridgeline has no Nevada stores, employees, or sales, so Marta could not have sued it in Nevada, and Marta and Vail refuse consent. Convenience alone cannot cure that.",P1)
P2="""Daniela Ortiz lives in Santa Fe, New Mexico. While traveling in Arizona, she had a skin biopsy at a clinic in Phoenix operated by Summit Healthworks, Inc., a Delaware corporation headquartered in Denver, Colorado. Summit runs thirty clinics in Arizona, which produce about a quarter of its revenue. The biopsy was ordered by Dr. Paul Nesbit, a citizen of Arizona who practices at that clinic.

Summit sends tissue samples from its Arizona clinics by courier to Lumen Labs, Inc., a Texas corporation whose only offices and laboratory are in Austin. Lumen analyzes the samples and emails the results to the Arizona clinics. Work for Arizona clinics is about twelve percent of Lumen's revenue, and Lumen advertises its services in national medical journals. Lumen's contract with Summit was signed in Denver and is governed by Colorado law.

Daniela had stopped in Phoenix on a three-week trip to visit her sister and went to the Summit clinic after noticing a spot on her shoulder. She filled out the clinic's intake forms using her sister's Phoenix address, but her driver's license, home, job, and voter registration are all in Santa Fe. Dr. Nesbit has practiced at the clinic for fourteen years and has lived in Scottsdale, Arizona, throughout that time. He took the sample and mailed it to Lumen through Summit's standard courier. Lumen's brochure, sent to Summit's regional office in Phoenix, describes its pathologists as 'trusted by clinics across the Southwest.' After the misreading, Summit's billing office sent Daniela a bill for $18,000 for the visit and the laboratory work, which she has not paid.

Lumen's pathologists work only in Austin and have never traveled to Arizona for work. Their contract with Summit requires them to return results within seventy-two hours, and Lumen keeps a dedicated support line for Summit's Arizona clinic staff. Lumen has no Arizona bank account, office lease, or registered agent. Its Arizona advertising consists of its national journal ads and a trade-show booth it rented once at a Phoenix medical conference. Summit is registered to do business in Arizona and has an Arizona agent for service.

Lumen misread Daniela's biopsy as benign. Her cancer went untreated for eleven months. Daniela sued Summit, Dr. Nesbit, and Lumen in the Superior Court of Maricopa County, Arizona, for negligence, claiming $350,000. Summit filed a notice of removal in the United States District Court for the District of Colorado, where its headquarters are located. Daniela moves to remand.

Assume that the case somehow proceeds in a federal court sitting in Arizona. Lumen moves to dismiss for lack of personal jurisdiction. Arizona's long-arm statute reaches to the limits of due process. Daniela also argues that Arizona courts have general jurisdiction over Summit because of its thirty clinics.

Clara Reyes, a Tucson resident, asks to join the suit as a second plaintiff. Her biopsy was misread by a different Lumen technician, using a different stain, two years earlier. She wants to join because Lumen is the same laboratory. Summit, meanwhile, asserts a counterclaim against Daniela for $18,000 in unpaid charges for the same biopsy visit. Finally, Lumen moves under Rule 12(b)(7) to dismiss for failure to join Kline Radiology, an Arizona company that also reviewed Daniela's images and may have missed the same cancer. Kline is not a party, and Daniela chose not to sue it."""
S('B','Removal','Forum-defendant rule; destination district',
"How should the court rule on Daniela's motion to remand?",
"Remand, because Dr. Nesbit is a citizen of the forum state, Arizona, and diversity is the only basis for federal jurisdiction.",
["Deny remand, because Daniela is a citizen of New Mexico and every defendant is diverse from her, so complete diversity exists.",
 "Deny remand, because Summit and Lumen are out-of-state defendants and only the removing defendant's own citizenship matters.",
 "Remand, because Summit removed to Colorado rather than New Mexico, the plaintiff's home state, and removal must follow the plaintiff.",
 "Remand, because diversity cases involving medical negligence can never be removed from the state court that heard the first filing."],
"A diversity-only case cannot be removed if any defendant is a citizen of the forum state. Dr. Nesbit is an Arizona citizen sued in Arizona, so the case is not removable even though complete diversity exists and the amount exceeds $75,000. A second problem is the destination: removal goes to the district covering the state court, which is Arizona, not Colorado.",P2)
S('B','Removal','Removal goes to district covering the state court',
"Suppose Daniela had sued only Summit and Lumen, so removal on diversity was otherwise proper. May Summit remove to the District of Colorado, where its headquarters are located?",
"No. A removed case goes to the federal district court covering the state court where it was filed, here the District of Arizona.",
["Yes. A removing defendant may choose any federal district where it is subject to jurisdiction, and Summit is at home in Colorado.",
 "Yes. Removal is a defendant's right, and the federal court in the defendant's home state is the most convenient for the defendant.",
 "No. A case filed in Arizona state court can be removed only to the federal court in the plaintiff's home state, New Mexico.",
 "No. Removal is impossible here because a corporation with thirty Arizona clinics is treated as an Arizona citizen for removal."],
"Under the removal statute, the defendant removes to the federal district court for the district and division that covers the state court where the action is pending. Here that is the District of Arizona. A defendant cannot pick a different, more convenient district by removing, although a later §1404(a) transfer motion is a separate matter.",P2)
S('B','Personal Jurisdiction','Specific jurisdiction over out-of-state service provider',
"Does Arizona have personal jurisdiction over Lumen consistent with due process?",
"Yes. Lumen purposefully served Arizona clinics, receiving their samples and emailing results there, and Daniela's claim arises from that very work.",
["No. Lumen has no office, laboratory, or employees in Arizona, and a defendant without a physical presence in the forum is not subject to jurisdiction.",
 "No. Daniela is a New Mexico citizen, so her injury and treatment create no Arizona interest that could support jurisdiction over Lumen.",
 "Yes. Twelve percent of Lumen's revenue comes from Arizona, which makes Lumen at home there and subject to general jurisdiction.",
 "Yes. The tort injured Daniela in Arizona, and the place of injury alone is enough to establish jurisdiction over any defendant."],
"Specific jurisdiction requires purposeful availment, a claim that arises out of or relates to the contacts, and reasonableness. Lumen's regular, contracted work for Arizona clinics, including receiving Arizona samples and sending results there, is purposeful availment, and the misread biopsy arises from it. Physical presence is not required, and 12 percent of revenue does not make Lumen at home in Arizona.",P2)
S('B','Personal Jurisdiction','General jurisdiction: "at home"',
"Do Arizona courts have general jurisdiction over Summit based on its thirty clinics and its Arizona revenue?",
"No. A corporation is at home only where it is incorporated and has its principal place of business, which are Delaware and Colorado.",
["Yes. Thirty clinics and a quarter of Summit's revenue are continuous and systematic contacts that make it at home in Arizona.",
 "Yes. A corporation doing substantial business in a state is subject to general jurisdiction there for any claim, related or not.",
 "No. General jurisdiction applies only to individuals domiciled in the state, and never to corporations of any kind.",
 "No, but Arizona would have general jurisdiction if Summit's Arizona revenue grew to exceed half of its total revenue."],
"General jurisdiction requires that the defendant be at home in the forum. For a corporation, that means its state of incorporation and its principal place of business. Summit is at home in Delaware and Colorado. Extensive Arizona business may support specific jurisdiction for claims arising from it, but does not make Summit at home in Arizona.",P2)
S('B','Joinder','Rule 20: both prongs required',
"May Clara be joined as a plaintiff with Daniela under Rule 20?",
"No. Her claim arises from a different misreading, by a different technician, using a different stain, so there is no common transaction or series.",
["Yes. Both women sued the same laboratory for negligent biopsy readings, and a common defendant satisfies the transaction requirement.",
 "Yes. Both claims raise common questions of negligence law, which is all that Rule 20 requires for joining plaintiffs.",
 "Yes. Rule 18 lets a plaintiff join any claims against a defendant, so Clara may add her claim to Daniela's without more.",
 "No, but only because Clara lives in Arizona while Daniela lives in New Mexico, which destroys complete diversity."],
"Rule 20 permits joinder only if both are true: the claims arise out of the same transaction, occurrence, or series, and there is a common question of law or fact. Separate misreadings by different technicians years apart are not the same series, and a shared defendant is not enough. Rule 18 governs one party's joinder of its own claims and does not authorize adding a new plaintiff.",P2)
S('B','Supplemental Jurisdiction','Compulsory counterclaim; (b) does not reach defendants',
"Assuming the case is in federal court on diversity, does the court have subject matter jurisdiction over Summit's $18,000 counterclaim?",
"Yes. The counterclaim arises from the same visit, so it is compulsory and within supplemental jurisdiction without its own amount in controversy.",
["No. The counterclaim is below $75,000 and needs its own jurisdictional amount even though it arises from the same transaction.",
 "No. Section 1367(b) bars supplemental jurisdiction over claims by any party that would be inconsistent with the diversity requirements.",
 "Yes, but only if Summit is diverse from Daniela, since a counterclaim is permissive and needs an independent basis of its own.",
 "No. A defendant may counterclaim only for the same amount in controversy as the plaintiff, which is $350,000 here."],
"A compulsory counterclaim arises from the same transaction as the plaintiff's claim and is always within supplemental jurisdiction under §1367(a), so it needs no independent amount. Section 1367(b) limits claims by plaintiffs against joined parties and does not apply to a defendant's counterclaim.",P2)
S('B','Joinder','Rule 19: joint tortfeasors not required',
"How should the court rule on Lumen's Rule 12(b)(7) motion to dismiss for failure to join Kline Radiology?",
"Denied. Kline is at most a joint tortfeasor, and a joint tortfeasor is not a required party; Daniela may sue whom she chooses.",
["Granted. Kline reviewed the same images, so complete relief cannot be given among the existing parties without Kline's presence.",
 "Granted. Because Kline may share liability, Lumen could be exposed to multiple suits, which makes Kline a required party.",
 "Denied, but only because Lumen waived the defense by failing to raise it in a pre-answer motion before this one.",
 "Denied, but only if Kline's joinder would destroy diversity, since a nonparty is never required when it shares the plaintiff's state."],
"Rule 12(b)(7) tests failure to join a required party under Rule 19. Joint tortfeasors are permissive, not required, parties, and a plaintiff may choose to sue only some of them. Lumen could implead Kline for contribution if state law allows, but Kline's absence does not require dismissal.",P2)
