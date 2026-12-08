QS=[]
def Q(t,f,q,c,w,e): QS.append(dict(kind='flex',t=t,f=f,q=q,c=c,w=w,e=e))
def QF(t,f,q,ch,L,e): QS.append(dict(kind='fix',t=t,f=f,q=q,ch=ch,L=L,e=e))
def Qs(t,stem,c,w,e): Q(t,None,stem,c,w,e)
def QFs(t,stem,ch,L,e): QF(t,None,stem,ch,L,e)

# ===== P1: scaffolding (4) =====
f="""This is the fact pattern for the next four questions.

Priya Nair has lived in Atlanta, Georgia for ten years. She was injured when scaffolding collapsed at a construction project in downtown Atlanta. The project is owned by Tom Adler, who is domiciled in Florida and holds the Atlanta property only as an investment. Adler hired Brightline Construction, Inc. as the general contractor. Brightline is incorporated in Delaware, and its officers direct and control all of its operations from its headquarters in Charlotte, North Carolina. Brightline bought the scaffolding from Steelworks Supply, Inc., which is incorporated in Georgia and has its headquarters in Savannah, Georgia. Priya believes that each of the three was negligent and that her total damages are $400,000. All of her claims are based on state law. Priya wants to bring a single suit in the United States District Court for the Northern District of Georgia, in Atlanta."""
Q('5-1 · scaffolding: all three defendants',f,"Assume Priya sues Adler, Brightline and Steelworks together in the federal court. Which statement best describes whether that court has subject matter jurisdiction over the suit?",
 "There is no subject matter jurisdiction, because Priya and Steelworks are both citizens of Georgia, so diversity is not complete, and there is no federal question.",
 ["There is subject matter jurisdiction, because Adler and Brightline are diverse from Priya and the claim against Steelworks falls within the court's supplemental jurisdiction.",
  "There is subject matter jurisdiction, because the three defendants are citizens of three different states and the amount in controversy is more than $75,000.",
  "There is no subject matter jurisdiction, because a negligence claim based on state law can never be heard by a federal court.",
  "There is subject matter jurisdiction, because Steelworks can consent to the federal court hearing the claim against it."],
 "Answer: @\n\nDiversity must be complete: no plaintiff can share a state with any defendant. Priya and Steelworks are both Georgia citizens, and Priya's claims are all state-law claims. Section 1367(b) prevents a plaintiff from using supplemental jurisdiction to reach a defendant who destroys diversity, and parties cannot create subject matter jurisdiction by consent.")
Q('5-2 · scaffolding: drop Steelworks',f+"\n\nAssume Priya decides to leave Steelworks out and sues only Adler and Brightline in the federal court.",
 "Does the court have subject matter jurisdiction over her suit against those two defendants?",
 "Yes, because Priya is a citizen of Georgia, Adler is a citizen of Florida, Brightline is a citizen of Delaware and North Carolina, and the amount is more than $75,000.",
 ["No, because Adler owns property in Georgia, which makes him a citizen of Georgia for purposes of diversity.",
  "No, because Brightline performed the work in Georgia, which makes it a citizen of Georgia for purposes of diversity.",
  "No, because Steelworks is a required party and the court cannot hear a case when a required party has been left out.",
  "Yes, but only if each defendant would be separately liable for more than $75,000 on its own."],
 "Answer: @\n\nA person is a citizen of the state of domicile, and a corporation is a citizen of its state of incorporation and the state of its principal place of business. Property ownership and doing work in a state do not make a person or corporation a citizen of it. A joint tortfeasor is not a required party under Rule 19.")
Q('5-3 · scaffolding: Brightline impleads',f+"\n\nAssume Priya sues only Adler and Brightline. Brightline then files a third-party complaint under Rule 14 against Steelworks, seeking contribution if Brightline is held liable to Priya.",
 "Does the federal court have subject matter jurisdiction over Brightline's claim against Steelworks?",
 "Yes, because the claim arises from the same case or controversy as Priya's claim, and Section 1367(b) does not limit a defendant's claims against a party it impleads.",
 ["No, because Steelworks and Priya are both citizens of Georgia, which destroys diversity for every claim in the case.",
  "No, because Rule 14 allows impleader only with the consent of the plaintiff and of the court.",
  "No, because a claim for contribution must independently satisfy both diversity and the amount in controversy.",
  "Yes, but only because Priya's claim against Steelworks is automatically added to the case when Steelworks is impleaded."],
 "Answer: @\n\nThe third-party claim is evaluated between Brightline and Steelworks. It is part of the same case or controversy, so §1367(a) reaches it, and §1367(b) restricts only claims by plaintiffs against Rule 14, 19, 20 and 24 parties. Impleader does not require the plaintiff's consent, and Priya's claim is not automatically added.")
Q('5-4 · scaffolding: plaintiff v. impleaded party',f+"\n\nAssume Priya sues only Adler and Brightline, and Brightline impleads Steelworks. Priya then amends her complaint to add her own negligence claim against Steelworks for $400,000.",
 "Does the court have subject matter jurisdiction over Priya's claim against Steelworks?",
 "No, because Priya and Steelworks are both Georgia citizens, and Section 1367(b) prevents a plaintiff in a diversity case from using supplemental jurisdiction against a party impleaded under Rule 14.",
 ["Yes, because her claim arises from the same accident, and §1367(a) allows supplemental jurisdiction over claims from the same case or controversy.",
  "Yes, because Steelworks is already a party to the case, and the court may hear every claim involving a party who is in the case.",
  "Yes, because Section 1367(b) applies only when the original basis of jurisdiction is a federal question.",
  "No, because a plaintiff is never allowed to assert a claim against a party that the defendant brought into the case."],
 "Answer: @\n\nSupplemental jurisdiction under §1367(b) is limited when the only anchor is diversity: a plaintiff may not add claims against Rule 14, 19, 20 or 24 parties if that would be inconsistent with the diversity requirements. A plaintiff can assert a claim against an impleaded party if there is an independent basis, but here there is none.")

# ===== P2: tag / Raj (4) =====
f="""This is the fact pattern for the next four questions.

Raj Mehta is domiciled in Houston, Texas, where he owns Mehta Logistics, Inc., a trucking company incorporated in Texas with its headquarters in Houston. Mehta Logistics has delivered goods to customers in Illinois on several occasions, but it has no office or employees there and is not registered to do business in Illinois. Illinois has no statute providing that registration to do business is consent to jurisdiction. In March, Raj flew to Chicago for a three-day trade conference. On the second day, in the lobby of his Chicago hotel, a process server handed him a summons and complaint from Dalia Reyes, a resident of Chicago. Dalia is suing Raj in an Illinois state court for $90,000 for breach of a contract to buy trucks. The contract was negotiated in Houston, Dalia flew to Houston to sign it, and it was to be performed in Texas. Dalia also named Mehta Logistics as a defendant in the same suit and mailed a summons to its Houston headquarters. Illinois' long-arm statute extends to the limits of the Constitution."""
Q('5-5 · Raj tagged in Chicago',f,"Raj moves to dismiss for lack of personal jurisdiction. Which of these is the likeliest outcome of his motion?",
 "The motion would likely be denied, because Raj was voluntarily present in Illinois when he was personally served, which is a basis for jurisdiction even though the claim is unrelated to Illinois.",
 ["The motion would likely be granted, because the contract was negotiated, signed and to be performed in Texas, so Raj lacks minimum contacts with Illinois.",
  "The motion would likely be granted, because jurisdiction by service in the state applies only to people who are domiciled in that state.",
  "The motion would likely be granted, because Raj was in Illinois to attend a conference and not to do business that relates to Dalia's claim.",
  "The motion would likely be denied, but only if the claim arises out of Raj's three days in Illinois."],
 "Answer: @\n\nUnder Burnham, personal service on a defendant who is voluntarily present in the forum state (tag jurisdiction) supports personal jurisdiction. The claim need not relate to the visit, and the defendant need not be domiciled in the state.")
Q('5-6 · Mehta Logistics',f,"Mehta Logistics moves to dismiss for lack of personal jurisdiction. Which of these is the likeliest outcome of that motion?",
 "The motion would likely be granted, because the company is not at home in Illinois and the claim does not arise out of anything the company did in Illinois.",
 ["The motion would likely be denied, because service on Raj in Illinois also binds the company that he owns.",
  "The motion would likely be denied, because the company has delivered goods to Illinois customers, which creates general jurisdiction.",
  "The motion would likely be denied, because Dalia lives in Illinois and Illinois therefore has an interest in the dispute.",
  "The motion would likely be granted, because a corporation can be sued only in the state where it is incorporated."],
 "Answer: @\n\nA corporation is at home where it is incorporated and has its principal place of business. Its occasional deliveries are not enough for general jurisdiction, the claim does not arise from them, and the interest of the plaintiff's state cannot replace the defendant's own contacts. A corporation can have specific jurisdiction in other states.")
Q('5-7 · Raj served at home in Texas',f+"\n\nAssume that instead of being served in Chicago, Raj had been properly served at his home in Houston.",
 "Would an Illinois court have personal jurisdiction over Raj?",
 "No, because Raj has no purposeful contacts with Illinois connected to this claim, and Dalia's residence in Illinois affects only the state's interest in the case.",
 ["Yes, because Illinois has an interest in protecting its residents and its long-arm statute reaches to the limits of the Constitution.",
  "Yes, because Raj's company delivers goods in Illinois, which makes Raj himself subject to general jurisdiction there.",
  "Yes, because Dalia is entitled to sue a defendant in the state where she lives.",
  "No, because jurisdiction exists only in a state where the defendant has actually been served."],
 "Answer: @\n\nWithout service in the state, Illinois needs a basis based on Raj's own contacts: general jurisdiction (domicile in Texas) or specific jurisdiction (purposeful availment of Illinois that the claim arises from or relates to). The plaintiff's contacts do not count for availment and relatedness.")
Q('5-8 · Raj waives PJ',f+"\n\nAssume that Raj, through his lawyer, files an answer in the Illinois court that denies the allegations and raises a defense of failure to state a claim, but does not mention personal jurisdiction. Two months later, Raj moves to dismiss for lack of personal jurisdiction. Assume Illinois follows the federal rule on waiver.",
 "How should the court rule on that later motion?",
 "It should deny the motion, because the defense of lack of personal jurisdiction is waived when it is left out of a defendant's first motion or responsive pleading.",
 ["It should grant the motion, because lack of personal jurisdiction can be raised at any time before trial.",
  "It should grant the motion, because a defense of failure to state a claim does not waive any other defense.",
  "It should deny the motion, but only because Raj was personally served in Illinois, which is why he cannot contest jurisdiction.",
  "It should grant the motion, because personal jurisdiction, like subject matter jurisdiction, can never be waived."],
 "Answer: @\n\nLack of personal jurisdiction, improper venue and insufficient service are waived under Rule 12(h)(1) if omitted from the first Rule 12 motion or from the responsive pleading. Subject matter jurisdiction is never waived, and failure to state a claim survives.")
