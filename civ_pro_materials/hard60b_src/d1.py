Q=[]
def S(grp,t,sub,q,right,wrongs,why,facts=''):
    assert len(wrongs)==4
    Q.append(dict(grp=grp,t=t,sub=sub,q=q,right=right,wrongs=wrongs,why=why,facts=facts))
LA="""Walt Pennington lives in Dayton, Ohio. In 2023 he hired Alder Ridge Builders, Inc., a Delaware corporation whose headquarters and only construction yard are in Fort Wayne, Indiana, to build a lake house on land he owns in Ohio. Alder Ridge did the framing itself but subcontracted the roof to Tallis Roofing, Inc., an Ohio corporation with its principal place of business in Toledo. The shingles came from Gannet Materials, Inc., a Kentucky corporation with its principal place of business in Louisville. Gannet employs a salesperson who lives in Columbus, Ohio and calls on Ohio builders, runs ads in two Ohio builders' magazines, and has a distribution agreement with an Ohio supply house; about fifteen percent of Gannet's sales are in Ohio. Alder Ridge ordered these particular shingles from Gannet's Louisville office and picked them up there with its own trucks.

Within a year the roof began leaking, and an inspector concluded that both the shingles and the installation were defective. Walt sued Alder Ridge in the United States District Court for the Southern District of Ohio on state-law contract and negligence claims, seeking $230,000. Ohio's long-arm statute reaches to constitutional limits.

Alder Ridge answered and then filed a third-party complaint against Tallis, seeking indemnity for any amount that Alder Ridge owes Walt, and a separate third-party complaint against Gannet seeking contribution on the same basis. Gannet moves to dismiss for lack of personal jurisdiction, arguing that it never shipped anything to Ohio for this job and that Alder Ridge came to Louisville to get the shingles.

Walt then amended his complaint to add a $100,000 negligence claim directly against Tallis. Tallis moves to dismiss that claim for lack of subject matter jurisdiction.

Dot Maddox, Walt's neighbor and an Ohio citizen, had her own roof installed by the same Alder Ridge crew with the same Gannet shingles a month before Walt's. She moves to intervene as a plaintiff under Rule 24(b), asserting a $90,000 claim against Alder Ridge only. She filed her motion two months after Walt filed suit, and discovery has barely begun. Alder Ridge opposes, saying Dot's roof was on a different house.

Finally, Alder Ridge moves under Rule 12(b)(7) to dismiss the case for failure to join Tallis and Gannet, arguing that the defective shingles and the faulty installation both contributed to the leak and that neither company is a party to Walt's own complaint. Separately, Alder Ridge asks for a separate trial of its indemnity claim against Tallis, to avoid confusing the jury, though the court has not decided whether the claims are properly joined."""
S('A','Subject Matter Jurisdiction','Diversity: individual v. corporation',
"Does the court have subject matter jurisdiction over Walt's original claim against Alder Ridge?",
"Yes. Walt (Ohio) is diverse from Alder Ridge (Delaware and Indiana), and the amount exceeds $75,000.",
["No. The property and the work were in Ohio, so the case is local and a federal court cannot hear a dispute over Ohio land.",
 "No. Alder Ridge's third-party defendants include an Ohio corporation, which defeats diversity for the whole case from the start.",
 "Yes, but only if Walt pleads a federal claim, since a contract dispute between private parties cannot rest on diversity alone.",
 "Yes, but only against Alder Ridge's Delaware citizenship, because its Indiana principal place of business cannot count for diversity."],
"Diversity requires complete diversity and more than $75,000. Walt is an Ohio citizen. Alder Ridge is a citizen of both Delaware (incorporation) and Indiana (principal place of business). Neither is Ohio, and $230,000 exceeds the amount. The later third-party defendants are not parties to the original claim and do not affect jurisdiction over it.",LA)
S('A','Joinder','Rule 14 impleader; (b) does not restrict defendants',
"Is Alder Ridge's third-party complaint against Tallis proper, even though Tallis and Walt are both Ohio citizens?",
"Yes. Tallis would be derivatively liable to Alder Ridge for indemnity, and §1367(b) does not limit a defendant's impleader, so the shared Ohio citizenship does not matter.",
["No. Tallis and Walt are both Ohio citizens, so there is no complete diversity and the court cannot hear any claim that involves Tallis.",
 "No. Impleader is available only to plaintiffs who want to add parties who are also liable to them for the same injury.",
 "Yes, but only if Walt consents to Tallis's joinder, because a defendant cannot add parties that the plaintiff has not sued.",
 "Yes, but only if Alder Ridge's claim against Tallis independently exceeds $75,000, because impleader needs its own amount in controversy."],
"A defendant may implead a person who is or may be liable to it for all or part of the plaintiff's claim, and indemnity is derivative liability. Supplemental jurisdiction covers a defendant's impleader claim, and §1367(b) restricts claims by plaintiffs, not defendants. The shared Ohio citizenship of Walt and Tallis does not defeat the third-party claim.",LA)
S('A','Personal Jurisdiction','Specific jurisdiction: regular forum business, claim relates',
"How should the court rule on Gannet's motion to dismiss for lack of personal jurisdiction?",
"Denied. Gannet purposefully serves the Ohio market through a sales representative, ads, and a distributor, and the claim relates to that Ohio business even though Alder Ridge picked up these shingles in Louisville.",
["Granted. Because Gannet never shipped these shingles to Ohio, the claim does not arise out of Gannet's Ohio contacts, and none exist.",
 "Granted. Fifteen percent of sales is too small to count, and a defendant not at home in Ohio cannot be sued there on any claim.",
 "Denied. Gannet's Kentucky headquarters are irrelevant, because a seller that ships any product into a state is subject to jurisdiction there.",
 "Denied, but only because Walt is an Ohio citizen, since the plaintiff's residence is the controlling contact for specific jurisdiction."],
"Specific jurisdiction requires purposeful availment, a claim that arises out of or relates to the contacts, and reasonableness. Gannet's Ohio sales representative, advertising, and distribution agreement show availment of the Ohio market, and shingles of the same line causing a leak in Ohio relate to that business. A third party's pickup in Louisville does not break the link, and the plaintiff's residence alone does not supply contacts.",LA)
S('A','Supplemental Jurisdiction','§1367(b): plaintiff v. impleaded party',
"What is the likely result of Tallis's motion to dismiss Walt's $100,000 direct claim against it?",
"Granted. Walt and Tallis are both Ohio citizens, so there is no diversity, and §1367(b) bars a plaintiff's claim against a Rule 14 party in a diversity-only case.",
["Denied. The claim arises from the same case or controversy as Walt's other claim, so §1367(a) supplies the needed jurisdiction.",
 "Denied. Tallis is already in the case as a third-party defendant, so it has submitted to the court's jurisdiction over every claim.",
 "Denied. The claim exceeds $75,000, and the amount in controversy is the only requirement for a plaintiff's added claim.",
 "Granted, but only if Tallis objected in its first Rule 12 motion, since the defense is otherwise waived."],
"Section 1367(a) would reach Walt's claim, but §1367(b) removes supplemental jurisdiction over claims by plaintiffs against persons made parties under Rule 14, 19, 20, or 24 when the sole basis is diversity and the claim is inconsistent with §1332. Walt and Tallis share Ohio, so the claim lacks independent diversity. Subject matter jurisdiction cannot be waived.",LA)
S('A','Joinder','Rule 24(b) permissive intervention with independent diversity',
"How should the court rule on Dot's motion to intervene as a plaintiff?",
"Granted, if the court exercises its discretion: the motion is timely and raises common questions, and Dot's claim has independent diversity and amount, so §1367(b) is not an obstacle.",
["Denied. Dot is an Ohio citizen, and §1367(b) bars every intervening plaintiff in a diversity case regardless of her own citizenship.",
 "Denied. Rule 24(b) allows intervention only by a party that claims an interest in property that is the subject of the action.",
 "Granted as of right. A person with a similar claim against the defendant always has a right to intervene under Rule 24(a).",
 "Denied. A plaintiff in the same case may bring in new plaintiffs only through Rule 14, which governs the joinder of additional parties."],
"Permissive intervention under Rule 24(b) requires a timely motion and a claim that shares a common question of law or fact with the main action, and it is discretionary. Dot (Ohio) is diverse from Alder Ridge (Delaware and Indiana) and claims $90,000, so she has her own jurisdictional basis, and §1367(b) is not needed. Two months in is early, and the same crew and shingles create common questions.",LA)
S('A','Joinder','Rule 19: joint tortfeasors not required',
"How should the court rule on Alder Ridge's Rule 12(b)(7) motion to dismiss for failure to join Tallis and Gannet?",
"Denied. Joint tortfeasors are not required parties under Rule 19, and Walt may sue Alder Ridge alone, leaving Alder Ridge to implead the others.",
["Granted. The shingles and the installation both contributed to the leak, so complete relief cannot be given without both companies.",
 "Granted. A defendant exposed to a risk of a second suit by the absent companies can always force their joinder under Rule 19.",
 "Denied, but only because Alder Ridge already impleaded both companies, which makes them parties and moots the motion.",
 "Denied, but only because a Rule 12(b)(7) motion must be filed before an answer, and Alder Ridge has answered."],
"Joint tortfeasors are not required parties under Rule 19; a plaintiff may choose which of them to sue. A Rule 12(b)(7) defense, unlike personal jurisdiction or venue, survives an answer. Alder Ridge's remedy is impleader, which it used.",LA)
S('A','Joinder','Rule 42(b): separate trials of properly joined claims',
"May the court order a separate trial of Alder Ridge's indemnity claim against Tallis?",
"Yes. Rule 42(b) lets a court order separate trials of properly joined claims for convenience, to avoid prejudice, or to expedite and economize.",
["No. Once claims are properly joined in one action, they must be tried together, and the court has no authority to separate them.",
 "No. Rule 42 permits only consolidation of separate cases, and a court may never separate claims within a single case.",
 "Yes, but only if Walt and Tallis both consent, since a third-party claim is tried separately only by agreement.",
 "Yes, but only if the claims lack the same transaction or occurrence, since related claims must always be tried together."],
"Rule 42 allows consolidation of actions that share common questions and, under Rule 42(b), separate trials of claims within one action for convenience, to avoid prejudice, or to expedite. Joinder rules and trial rules are separate: a claim can be properly joined and still tried separately.",LA)
LB="""Chidi Okafor lives in Evanston, Illinois. He was riding a commuter bus operated by Midland Transit Co., a Wisconsin corporation with its principal place of business and all of its garages in Milwaukee, when the bus, driven by Gil Rowan, left the road on an icy highway outside Racine, Wisconsin, and rolled over. Chidi was returning from a Wisconsin business trip and had bought his ticket in Milwaukee. He broke his back and lost seven weeks of work. Rowan, a Wisconsin citizen who lives in Kenosha, had driven for Midland for six years. Midland also runs a daily scheduled route between Milwaukee and Chicago and sells tickets in Illinois, but the bus that crashed was on a purely Wisconsin route that day.

The bus was leased from Lakeshore Fleet Leasing, a small business that Chidi's lawyer believes is owned by Teodor Voss. Chidi's lawyer cannot find a current address for Voss. His last known business address is a vacant storefront in Gary, Indiana, and mail sent there comes back marked undeliverable. The lawyer searched court and property records, checked utility and telephone listings, called the number on Lakeshore's old invoices, mailed copies to the storefront, posted a notice on its door, and ran a notice in a Gary newspaper for four weeks. Voss did not appear, and a default judgment was entered against Lakeshore.

Chidi sued Midland, Rowan, and Lakeshore in the United States District Court for the Northern District of Illinois, pleading a state-law negligence claim and seeking $140,000 from all three. Illinois's long-arm statute reaches to the limits of due process.

Rowan was served with the summons and complaint in Chicago, where he had come voluntarily for a weekend to watch a football game. Midland was served at its Chicago terminal. Midland's first motion to dismiss argued only that the court lacks personal jurisdiction over it. Rowan's first motion argued both that the court lacks personal jurisdiction over him and that venue is improper.

Chidi opposes dismissal of anything. He points out that Wisconsin's two-year limitations period on the accident has just run, so a dismissal would end his case. Lakeshore, through a lawyer, moves to vacate its default, arguing that notice by posting and publication was constitutionally inadequate. Midland later files a second motion to dismiss for improper venue."""
S('B','Personal Jurisdiction','General jurisdiction over corporation',
"Does Illinois have general jurisdiction over Midland?",
"No. Midland is at home only in Wisconsin, where it is incorporated and has its principal place of business, even though it runs a daily Illinois route.",
["Yes. Midland's daily Chicago route and Illinois ticket sales are continuous and systematic contacts that make it at home in Illinois.",
 "Yes. Chidi is an Illinois resident, and a plaintiff's home state has general jurisdiction over any defendant it can serve.",
 "No. General jurisdiction applies only to individuals, and a corporation can be sued only where the claim arose.",
 "Yes, but only if Midland's Illinois ticket sales exceed its Wisconsin sales in a given year."],
"General jurisdiction over a corporation exists only where it is at home: its state of incorporation and its principal place of business. Midland is at home in Wisconsin. A daily Illinois route may support specific jurisdiction for claims arising from it, but does not make Midland at home in Illinois.",LB)
S('B','Personal Jurisdiction','Arising out of / relating to',
"Does Illinois have specific jurisdiction over Midland for Chidi's claim?",
"No. The crash occurred on a purely Wisconsin route, so the claim does not arise out of or relate to Midland's Illinois route.",
["Yes. Midland purposefully serves Illinois, and any defendant that does business in a state can be sued there for any claim.",
 "Yes. Chidi lives in Illinois and was a customer of Midland, and Illinois has a strong interest in protecting him.",
 "No. Specific jurisdiction requires that the defendant have an office in the forum, and Midland has only a terminal.",
 "No, but only because Chidi bought his ticket in Milwaukee, and the place of purchase alone controls specific jurisdiction."],
"Specific jurisdiction requires purposeful availment and a claim that arises out of or relates to those forum contacts. Midland's Illinois route is availment, but the Wisconsin crash on a Wisconsin route has no connection to it. The plaintiff's residence and the state's interest do not fill that gap.",LB)
S('B','Personal Jurisdiction','Transient jurisdiction (Burnham)',
"Does Illinois have personal jurisdiction over Rowan?",
"Yes. He was served while voluntarily present in Illinois, which is a constitutionally sufficient basis even though the claim is unrelated to his visit.",
["No. Rowan is domiciled in Wisconsin, and a defendant can be sued only in the state where he is at home.",
 "No. A weekend visit to watch a game is too fleeting to be the kind of contact that supports jurisdiction.",
 "Yes, but only if the accident arose from Rowan's activities in Illinois, since transient jurisdiction requires a related claim.",
 "No, because Rowan came to Illinois for entertainment and personal service during a social visit is invalid."],
"Under Burnham, personal service on a defendant who is voluntarily present in the forum state supports personal jurisdiction, even for a short visit and an unrelated claim. Rowan came to Chicago voluntarily. The long-arm statute reaches to constitutional limits.",LB)
S('B','Venue','§1391: venue distinct from personal jurisdiction',
"Is venue proper in the Northern District of Illinois as to Rowan, even though personal jurisdiction over him exists?",
"No. No defendant resides in Illinois and a substantial part of the events occurred in Wisconsin, so venue is improper despite the personal jurisdiction over Rowan.",
["Yes. Personal jurisdiction over a defendant makes venue proper in that district, because the two requirements are the same.",
 "Yes. Venue lies wherever the plaintiff lives, and Chidi lives in Evanston, which is in the Northern District of Illinois.",
 "No, but only because Rowan's personal jurisdiction rests on transient service, which cannot support venue.",
 "Yes, because Midland maintains a terminal in Chicago, and venue is proper wherever any one defendant does business."],
"Venue and personal jurisdiction are separate. Under §1391, venue lies where defendants reside (if all in one state) or where a substantial part of the events occurred. Rowan and Midland reside in Wisconsin and the crash occurred there, so Illinois is an improper venue even though transient service gives personal jurisdiction over Rowan.",LB)
S('B','Venue','§1406: dismiss or transfer in the interest of justice',
"Rowan's venue objection is correct. What may the court do?",
"Dismiss, or in the interest of justice transfer the case to a district where it could have been brought, such as the Eastern District of Wisconsin, which avoids the expired limitations period.",
["Only dismiss, because transfer is permitted only when the original venue is proper under §1404(a), and venue here is improper.",
 "Only keep the case in Illinois, because Rowan consented to the court's authority by attending an event in Chicago.",
 "Transfer to a Wisconsin state court, because a federal court with improper venue may send the case to any court in the proper state.",
 "Dismiss the case with prejudice, because a plaintiff who files in an improper venue forfeits the claim."],
"When venue is improper, §1406 allows dismissal or, in the interest of justice, transfer to a district where the case could have been brought. A transfer can save a claim that a dismissal would end, as when the limitations period has expired. A federal court cannot transfer to a state court.",LB)
S('B','Notice and Service','Mullane: unknown whereabouts after diligent search',
"How should the court rule on Lakeshore's motion to vacate the default for inadequate notice?",
"Denied. Voss's whereabouts could not be found after a diligent search, and posting and publication are acceptable then as notice reasonably calculated to reach the defendant.",
["Granted. Due process always requires personal service, and posting and publication are never adequate for any defendant.",
 "Granted. Publication is acceptable only in the defendant's home state, and Lakeshore's home state is unknown.",
 "Denied, but only because Lakeshore later appeared through a lawyer, which cures any defect in the original notice.",
 "Denied. Notice need not be reasonably calculated to reach the defendant so long as the plaintiff follows the court's service rules."],
"Under Mullane, notice must be reasonably calculated to reach the defendant, and the method depends on what the plaintiff knows. When the defendant's address is known, the plaintiff must use it. When it cannot be found after diligent efforts, as with a vacant storefront and returned mail, publication is constitutionally sufficient.",LB)
S('B','Rule 12','Venue waived when omitted from first motion',
"How should the court rule on Midland's second motion, to dismiss for improper venue?",
"Denied. Midland omitted venue from its first Rule 12 motion, so it waived the objection even though the venue is in fact improper.",
["Granted. Venue is jurisdictional and cannot be waived, so Midland may raise it at any point before judgment.",
 "Granted. Rowan raised venue in his first motion, and a venue objection by one defendant preserves it for all defendants.",
 "Denied, but only because Midland's first motion was filed after the answer, which waives all Rule 12 defenses.",
 "Denied, but only because venue objections must be raised in the answer and never in a pre-answer motion."],
"Personal jurisdiction, venue, process, and service are waived if omitted from a party's first Rule 12 motion or answer. Midland's first motion raised only personal jurisdiction, so it waived venue. Each defendant's waiver is its own; Rowan's motion does not preserve Midland's objection.",LB)
