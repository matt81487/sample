T1="""Corwin Hale, a Kansas citizen, owns a farm implement dealership in Wichita. In 2024 he bought a used combine from Delmar Agri-Sales, Inc., a Missouri corporation with its principal place of business in Springfield, Missouri, which sells equipment at auctions and online. The combine's engine failed after three weeks. Corwin sued Delmar in the United States District Court for the District of Kansas for breach of warranty, seeking $82,000. Delmar's owner, Bram Delmar, a Missouri citizen, is also named as a defendant on a fraud claim for $30,000 arising from the same sale, alleging that he lied about the engine's condition.

Corwin is not sure Delmar's contacts with Kansas are enough. Delmar has sold combines to Kansas buyers on four occasions in five years, always through its website, and it advertised the Springfield auction in a Kansas farm newspaper. Corwin also asserts a separate $20,000 claim against Delmar for an unrelated 2022 sale of a tractor to him. Delmar moves to dismiss for lack of subject matter jurisdiction, arguing that the $30,000 fraud claim against Bram cannot be joined with the claims against Delmar, because Corwin may not combine claims against two different defendants to reach $75,000."""
S('T1','Subject Matter Jurisdiction','Aggregation: one plaintiff, one defendant, unrelated claims',
"Does the court have subject matter jurisdiction over Corwin's claims against Delmar Agri-Sales, the $82,000 warranty claim and the $20,000 unrelated tractor claim?",
"Yes. Corwin may aggregate all of his claims against Delmar, related or not, and Corwin (Kansas) is diverse from Delmar (Missouri).",
["No. The tractor claim is unrelated to the combine claim, and only claims arising from the same transaction may be aggregated.",
 "Yes, but only the $82,000 claim, because the $20,000 claim requires its own independent amount in controversy to be heard.",
 "No. The warranty claim alone exceeds $75,000, but an unrelated claim is outside diversity and requires a federal question.",
 "Yes, but only if Bram Delmar is also a party, since claims against one defendant can be aggregated only with claims against another."],
"One plaintiff suing one defendant may add together all his claims against that defendant, related or not, to reach the amount in controversy. Corwin's $82,000 claim already exceeds $75,000 on its own, and the tractor claim is included in the aggregation. Corwin is a Kansas citizen and Delmar is a citizen of Missouri.",T1)
S('T1','Personal Jurisdiction','Specific jurisdiction: website sales plus targeted advertising',
"Does Kansas have personal jurisdiction over Delmar for the combine claim?",
"Likely yes. Delmar sold to Kansas buyers four times and advertised its auction in a Kansas farm newspaper, showing purposeful availment, and the claim arises from a Kansas sale.",
["No. Delmar is a Missouri corporation with its principal place of business in Missouri, so Kansas can never have jurisdiction over it.",
 "No. A defendant that uses a website to sell can be sued only where the site is operated, and Delmar's site is in Missouri.",
 "Yes, but only if Delmar is at home in Kansas, because specific jurisdiction requires the defendant to be at home in the forum.",
 "Yes, but only because Corwin is a Kansas citizen, since a plaintiff's citizenship is the controlling contact for specific jurisdiction."],
"Specific jurisdiction asks about the defendant's own purposeful availment of the forum and whether the claim arises from those contacts. Repeated Kansas sales and advertising aimed at Kansas farmers show availment, and Corwin's claim arises from one of those sales. General jurisdiction would need Delmar to be at home in Kansas, which it is not.",T1)
T2="""Theodora Vance, a citizen of Florida, sued Brightwater Cruises, Inc., a Florida corporation with its principal place of business in Miami, in a Florida state court, alleging that Brightwater negligently let her fall on a wet deck during a cruise to the Bahamas. Her complaint pleads only a state-law negligence claim and seeks $95,000. It also alleges, as background, that Brightwater violated a federal maritime safety regulation, which she cites as evidence of negligence under state law.

Brightwater removes the case to the United States District Court for the Southern District of Florida, arguing that the complaint refers to a federal regulation and so presents a federal question. Separately, Theodora's husband, Rufus, a Florida citizen, sued Brightwater and the ship's captain, Anders Kell, a citizen of Norway, in the same Florida state court for loss of consortium, and the claim includes a federal statutory claim under a federal law about cruise-ship passenger safety. The case is for $60,000. Anders removes the case to the Southern District of Florida, and Rufus moves to remand, arguing that the removing defendant Brightwater is a forum defendant."""
S('T2','Subject Matter Jurisdiction','Well-pleaded complaint: federal law as evidence',
"How should the court rule on Theodora's motion to remand?",
"Remand. Federal law appears in the complaint only as evidence for a state-law negligence claim, so the claim does not arise under federal law, and both parties are Florida citizens.",
["Deny remand. Because the complaint cites a federal regulation, a substantial federal issue is in the case, and a federal court may hear it.",
 "Deny remand. Brightwater's federal-law defense, together with the maritime setting, establishes federal question jurisdiction over the claim.",
 "Remand, but only because the amount is $95,000, and removal on federal question requires an amount over $75,000.",
 "Remand, but only because a cruise-ship case belongs exclusively to state courts under the saving-to-suitors clause."],
"A federal question must be part of the plaintiff's well-pleaded complaint, meaning that the claim itself arises under federal law. A state-law claim that cites federal law as evidence does not arise under it, and there is no diversity because Theodora and Brightwater are both Florida citizens. The case was not removable.",T2)
S('T2','Removal','Forum-defendant rule limited to diversity; FQ present',
"How should the court rule on Rufus's motion to remand?",
"Deny remand. The federal statutory claim gives the case federal question jurisdiction, so the forum-defendant rule, which governs only diversity removals, does not bar removal.",
["Remand. A case with any forum defendant cannot be removed, no matter what basis for federal jurisdiction the case has.",
 "Remand. The amount in controversy is only $60,000, and removal is proper only for cases that exceed $75,000.",
 "Deny remand, but only because Anders is a citizen of Norway, and an alien defendant may always remove.",
 "Deny remand, but only because Brightwater consented, since consent of the forum defendant waives the bar."],
"The forum-defendant rule limits removals based solely on diversity. Rufus pleaded a federal statutory claim, so the case could have been filed in federal court on federal question, and no amount in controversy is required. The state-law consortium claim comes along through supplemental jurisdiction.",T2)
T3="""Ingrid Solberg, a citizen of Minnesota, wants to buy a lake cabin in Wisconsin owned by Henrik and Astrid Roos, a married couple who live in Eau Claire, Wisconsin. Henrik signed a purchase agreement for $350,000. Astrid says she never agreed to the sale, and the deed names both spouses as joint owners. Ingrid sued Henrik alone in the United States District Court for the Western District of Wisconsin for specific performance.

Henrik moves under Rule 12(b)(7) to dismiss for failure to join Astrid. Ingrid says Astrid's joinder is feasible because Astrid is a Wisconsin citizen, diverse from Ingrid, and Ingrid would not object to adding her. Henrik, for his part, filed a motion to dismiss under Rule 12(b)(6) three weeks ago, which the court denied, and he now wants to add a defense that the court lacks personal jurisdiction over him because he was served at a Minnesota gas station while driving to the lake."""
S('T3','Joinder','Rule 19(a): co-owner is a required party',
"Is Astrid a required party under Rule 19(a), and if so, what should the court do?",
"She is required because she co-owns the cabin and a decree could impair her interest, and because joinder is feasible, the court should order her joined rather than dismiss.",
["She is not required, because co-owners are permissive parties who need not be joined and Henrik's motion should be denied.",
 "She is required, so the court must dismiss the case, because a required party's absence always requires dismissal.",
 "She is required only if she asks to be joined, because a court may not force a nonparty into a case against her wishes.",
 "She is not required because Henrik signed alone, and a contract binds only the parties who signed it."],
"A person is required under Rule 19(a) if she claims an interest in the subject of the action and deciding without her may impair her ability to protect it. Astrid co-owns the cabin and opposes the sale. If she can be joined, the court orders joinder; dismissal under Rule 19(b) arises only when joinder is infeasible. Here she is a Wisconsin citizen, diverse from Ingrid.",T3)
S('T3','Rule 12','Omitted PJ defense cannot be added after a first motion',
"May Henrik add the defense of lack of personal jurisdiction after his denied Rule 12(b)(6) motion?",
"No. He omitted personal jurisdiction from his first Rule 12 motion, so it is waived, regardless of whether the service in Minnesota was proper.",
["Yes. Personal jurisdiction is a constitutional right that can never be waived by a defendant.",
 "Yes. A defendant may add any Rule 12(b) defense until the answer is filed, and Henrik has not yet answered.",
 "No, but only because a Rule 12(b)(6) denial is a final judgment that bars every later defense.",
 "No, but only because personal jurisdiction objections must be raised in a special appearance, which Henrik did not file."],
"Personal jurisdiction, venue, process, and service are waived if omitted from a party's first Rule 12 motion or answer. Henrik's first motion, under Rule 12(b)(6), left out personal jurisdiction. Failure to state a claim, failure to join a party, and subject matter jurisdiction are not waived.",T3)
T4="""In 1998 a Texas court entered a judgment against Reuben Castellan, a citizen of New Mexico, in a debt-collection suit brought by Pinnacle Credit Corp. Reuben had never been to Texas. He owned a small parcel of undeveloped land in Texas that he had inherited and had never seen, and he had no other contact with the state. Pinnacle served him by mailing the summons to his New Mexico address, and it also attached the Texas parcel at the start of the case, claiming that the attachment gave the Texas court power over Reuben. Reuben did not appear, the court entered a default judgment for $45,000, and Pinnacle sued to enforce it.

Separately, in a different case Pinnacle sued Reuben's brother, Rafael, a New Mexico citizen, in a federal district court in Texas, but Pinnacle did not know Rafael's address. Pinnacle's lawyer searched public records, checked voter rolls, and published notice in a Texas newspaper. Rafael, who had actually lived at a well-known address in Santa Fe all along, learned of the case only after a default judgment was entered."""
S('T4','Personal Jurisdiction','Shaffer: unrelated property does not support jurisdiction',
"Does the Texas court's attachment of the unrelated Texas parcel give it personal jurisdiction over Reuben?",
"No. Under Shaffer, even jurisdiction based on property requires minimum contacts, and owning an unrelated parcel he never visited does not supply them.",
["Yes. Under Pennoyer, a state has power over any property within its borders and may bind the owner by attaching it.",
 "Yes. The attachment gave Reuben notice of the suit, and notice alone is enough to satisfy due process.",
 "No, but only because Reuben was served by mail, and service by mail on an out-of-state defendant is never valid.",
 "No, but only because the parcel was undeveloped, and property supports jurisdiction only when it is used for business."],
"After Shaffer v. Heitner, all assertions of state-court jurisdiction, including quasi in rem jurisdiction based on property, must satisfy the minimum contacts standard. Reuben's unrelated, never-visited parcel is not a contact connected to the debt claim. Pennoyer's power theory no longer controls.",T4)
S('T4','Notice and Service','Mullane: known or findable address vs. publication',
"Is Rafael likely to succeed in challenging the default judgment on notice grounds?",
"Yes. Rafael lived at a well-known Santa Fe address, so publication in a Texas newspaper was not reasonably calculated to reach him once a reasonable search would have found him.",
["No. Searching public records and voter rolls and then publishing notice satisfies due process in every case.",
 "No. A defendant who is not served within the forum state can never object to the form of notice in a case against him.",
 "Yes. Every defendant must be personally served in the forum state, and notice by mail or publication is never valid.",
 "Yes. Notice by publication is allowed only in the state where the defendant is domiciled, which for Rafael is New Mexico."],
"Under Mullane, notice must be reasonably calculated to inform the defendant. The method depends on what the plaintiff knows or could learn with reasonable effort. Publication is for unknown or unreachable defendants, and Rafael's address was easy to find, so mailing or personal delivery was required.",T4)
T5="""Delphine Marchand, a New York citizen, bought a vacation home in Vermont from Greer Properties, Inc., a Vermont corporation with its principal place of business in Burlington. Greer had hired Nolan Builders, Inc., a Vermont corporation, to renovate the home before the sale, and Nolan had bought the windows from Alpine Glass Co., a New Hampshire corporation. Delphine says the windows were defective and leaked, damaging the interior, and she seeks $150,000 from Greer in the United States District Court for the District of Vermont. Greer wants to bring Nolan into the case, claiming that Nolan must reimburse it for whatever it pays Delphine.

Delphine also wants to sue Alpine, the glass maker, which she believes caused the leaks, and she moves to join Alpine as a second defendant under Rule 20, adding a $90,000 claim. Alpine is a New Hampshire citizen. The district court notes that Greer, a Vermont citizen, and Delphine, a New York citizen, are diverse."""
S('T5','Joinder','Rule 20 joinder of a defendant with independent diversity',
"May Delphine join Alpine as a second defendant under Rule 20, and does the court have jurisdiction over her claim against Alpine?",
"Yes. The claims arise from the same windows and share common questions, and Delphine (New York) is diverse from Alpine (New Hampshire) with $90,000 at stake, so no supplemental jurisdiction is needed.",
["No. Rule 20 requires that every defendant be liable on the same legal theory, and Greer and Alpine are sued on different theories.",
 "No. A plaintiff may not add a defendant after filing, and the claim against Alpine must be brought as a separate lawsuit.",
 "Yes, but only through §1367(a), because a claim against an added defendant never has an independent basis of its own.",
 "Yes, but only if Alpine is also a citizen of Vermont, since a defendant added under Rule 20 must share the forum's citizenship."],
"Rule 20 permits joinder of defendants if the claims arise from the same transaction or series and share a common question. The defective windows satisfy both. Delphine is a New York citizen, Alpine is a New Hampshire citizen, and $90,000 exceeds $75,000, so the claim has its own diversity basis and §1367(b) is not an issue.",T5)
S('T5','Joinder','Rule 14: Greer impleads Nolan; supplemental jurisdiction',
"Greer's third-party claim against Nolan is for reimbursement of whatever Greer pays Delphine. Is the claim proper, and may the court hear it although Greer and Nolan are both Vermont citizens?",
"Yes. Nolan would be derivatively liable to Greer for indemnity, and supplemental jurisdiction covers a defendant's impleader, so the shared Vermont citizenship does not matter.",
["No. Greer and Nolan are both Vermont citizens, so there is no diversity and the claim must be dismissed for want of jurisdiction.",
 "No. Impleader is not available when the third-party defendant's liability depends on a separate contract with the defendant.",
 "Yes, but only if the amount of Greer's claim against Nolan independently exceeds $75,000.",
 "Yes, but only if Delphine consents to Nolan's joinder, since a defendant may not bring in a new party over the plaintiff's objection."],
"Rule 14 allows a defendant to implead someone who may be liable to it for all or part of the plaintiff's claim, and indemnity is derivative liability. Section 1367(a) provides supplemental jurisdiction for the claim, and §1367(b) limits claims by plaintiffs, not defendants, so shared citizenship between Greer and Nolan does not matter.",T5)
T6="""Callum Reyes, a citizen of Colorado, was injured when a ski binding made by Summit Gear, Inc., a Utah corporation with its principal place of business in Salt Lake City, failed on a slope in Wyoming. He sued Summit Gear in the United States District Court for the District of Colorado in a diversity action, seeking $180,000. Wyoming's statute of limitations for product claims is two years and Colorado's is three. The accident happened two and a half years before Callum sued.

Colorado's choice-of-law rules treat limitations periods as procedural and apply the forum's own period. Summit Gear moves to dismiss under Wyoming's two-year period, and asks the federal court to apply the choice-of-law rules of Wyoming, where the accident occurred. Callum argues that a federal rule on the timing of service, which differs from Colorado's state rule, should control how his complaint's service is judged. Summit Gear also asks to transfer the case to the District of Utah for convenience, and Callum does not oppose the transfer."""
S('T6','Erie Doctrine','Klaxon: forum state choice-of-law rules',
"Which state's choice-of-law rules should the federal court in Colorado apply?",
"Colorado's, because a federal court sitting in diversity applies the choice-of-law rules of the state in which it sits.",
["Wyoming's, because the accident occurred in Wyoming and the place of injury always controls the choice-of-law rules.",
 "Utah's, because Summit Gear is a Utah corporation and the defendant's home state supplies the choice-of-law rules.",
 "Federal common law, because the case is in federal court and federal courts use their own rules for choice of law.",
 "Colorado's, but only if its rules favor Callum, because a federal court chooses whichever rules help the plaintiff."],
"Under Erie and Klaxon, a federal court in a diversity case applies the choice-of-law rules of the forum state. The federal court in Colorado therefore applies Colorado's rules, which treat limitations as procedural and apply Colorado's three-year period.",T6)
S('T6','Erie Doctrine','Van Dusen: after transfer, transferor state\'s choice-of-law rules',
"If the court transfers the case to Utah under §1404(a) at Summit Gear's request, whose choice-of-law rules apply in the Utah federal court?",
"Colorado's, because after a defendant-requested transfer for convenience the transferee court applies the transferor state's choice-of-law rules (Van Dusen).",
["Utah's, because the case is now pending in a federal court in Utah, and a federal court uses the rules of the state where it sits.",
 "Wyoming's, because the accident occurred there and a transfer does not change which state's law governs the injury.",
 "Federal choice-of-law rules, because a transfer under §1404(a) turns the case into one governed by federal common law.",
 "Neither state's, because Callum's agreement to the transfer waives the application of any state's choice-of-law rules."],
"Under Van Dusen, a transfer under §1404(a) for convenience does not change the applicable law. The transferee court applies the choice-of-law rules that the transferor court would have applied, here Colorado's. Klaxon's rule that a federal court uses its forum's rules applies to the original forum.",T6)
