# Q(topic, facts_or_None, question, correct, [4 wrong], expl)  -> flexible letter
# QF(topic, facts, question, [5 choices], letter, expl)        -> fixed
QS = []
def Q(t,f,q,c,w,e): QS.append(dict(kind='flex',t=t,f=f,q=q,c=c,w=w,e=e))
def QF(t,f,q,ch,L,e): QS.append(dict(kind='fix',t=t,f=f,q=q,ch=ch,L=L,e=e))

# ---------- BLOCK A ----------
Q('Block A · Q1 · diversity',FA,"Does the district court have subject matter jurisdiction over Marisol's original claim against Brightline for $210,000?",
 "Yes. Marisol is a citizen of Illinois, Brightline is a citizen of Delaware and Indiana, and the amount exceeds $75,000.",
 ["No. Brightline's crews work in Illinois, which makes Brightline a citizen of Illinois as well.",
  "No. The claim arises under state contract law, and a federal court cannot hear a state-law claim.",
  "Yes, but only if the remodeling contract contains a clause choosing a federal court.",
  "Yes. A corporation is a citizen of every state in which it does substantial business."],
 "Answer: A\n\nA corporation is a citizen of its state of incorporation (Delaware) and the state of its principal place of business, where the executives direct it (Indiana). Neither is Illinois, so diversity is complete, and $210,000 exceeds $75,000. Where its crews work is irrelevant to citizenship.")
Q('Block A · Q2 · aggregation / R18',FA,"Marisol amends to add the unrelated $12,000 catering claim against Brightline. Can the federal court hear it?",
 "Yes. A single plaintiff may add every claim she has against a single defendant, related or not, and the $210,000 claim supplies the amount in controversy.",
 ["No. The $12,000 claim is below $75,000 and has no basis of its own.",
  "No. The catering claim does not arise from the same transaction as the remodeling.",
  "Yes, but only if Brightline consents to the amendment in writing.",
  "Yes, but only because the claim arises from the same fire as the main claim."],
 "Answer: C\n\nOne plaintiff against one defendant can add all claims (Rule 18) and aggregate them for the amount in controversy. Diversity is already complete, so the unrelated $12,000 claim comes in with the main claim. Relatedness matters only for supplemental jurisdiction, which is not needed here.")
QF('Block A · Q3 · impleader SMJ',FA,"Does the court have subject matter jurisdiction over Brightline's third-party claim against Voltaire for indemnification?",
 ["No. Voltaire is a citizen of Illinois, as Marisol is, so its presence destroys diversity.",
  "Yes. Brightline (Delaware and Indiana) and Voltaire (Illinois and Wisconsin) are diverse, and the indemnity claim exceeds $75,000.",
  "Yes. The claim is part of the same case or controversy, so supplemental jurisdiction applies, and §1367(b) does not bar a defendant's impleader.",
  "Answers B and C are both correct.",
  "Answers A and C are both correct."],3,
 "Answer: D\n\nThe third-party claim has its own diversity (a Delaware/Indiana company against an Illinois/Wisconsin company, over $75,000), and it is also within supplemental jurisdiction under §1367(a). Section 1367(b) restricts claims by plaintiffs, not a defendant's impleader. Voltaire's Illinois citizenship does not matter between Brightline and Voltaire; it matters only to claims between Marisol and Voltaire.")
Q('Block A · Q4 · plaintiff v. impleaded D',FA,"Does the court have subject matter jurisdiction over Marisol's direct negligence claim against Voltaire for $90,000?",
 "No. There is no diversity because both are citizens of Illinois, and §1367(b) keeps a plaintiff in a diversity case from using supplemental jurisdiction for a claim against a party joined under Rule 14.",
 ["Yes. The claim arises from the same fire, so supplemental jurisdiction applies.",
  "Yes. Voltaire is already a party in the case, so the court has jurisdiction over every claim against it.",
  "No. The claim is for less than $75,000.",
  "Yes. Voltaire's principal place of business is in Wisconsin, so it is diverse from Marisol."],
 "Answer: C\n\nA corporation is a citizen of both its state of incorporation and its principal place of business. Voltaire is a citizen of Illinois and Wisconsin, so it is not diverse from Marisol. With diversity as the anchor, §1367(b) takes away supplemental jurisdiction for a plaintiff's claim against someone joined under Rule 14. The amount ($90,000) is not the problem.")
Q('Block A · Q5 · compulsory counterclaim',FA,"Brightline counterclaims for the $35,000 unpaid balance. Does that counterclaim need its own independent basis for federal jurisdiction?",
 "No. It arises from the same contract, so it is a compulsory counterclaim within supplemental jurisdiction, even though it is under $75,000.",
 ["Yes. It must independently exceed $75,000.",
  "Yes. Every counterclaim needs its own basis for federal jurisdiction.",
  "No. Counterclaims are always treated as separate lawsuits with no need for a jurisdictional basis.",
  "Yes. Supplemental jurisdiction is never available for a defendant's claims."],
 "Answer: A\n\nThe $35,000 balance is part of the same transaction as Marisol's claim, so it is a compulsory counterclaim (Rule 13(a)) and falls within §1367(a). Section 1367(b) limits plaintiffs, not defendants. A permissive (unrelated) counterclaim would need its own basis.")
Q('Block A · Q6 · venue',FA,"Which statement best describes venue in the Northern District of Illinois?",
 "Venue is proper because a substantial part of the events giving rise to the claim, including the remodel and the fire, occurred in that district.",
 ["Venue is proper only because Marisol lives in Illinois.",
  "Venue is improper because Brightline is a citizen of Delaware and Indiana, not Illinois.",
  "Venue rules do not apply in diversity cases, only in federal question cases.",
  "Venue is proper only if Voltaire consents to it."],
 "Answer: A\n\nVenue is proper under 28 U.S.C. §1391(b)(2) in a district where a substantial part of the events occurred. The restaurant, the remodel and the fire are all in Chicago. The plaintiff's residence alone does not create venue.")
QF('Block A · Q7 · removal',FA,"Suppose that Marisol had instead filed the original $210,000 claim against only Brightline in the Circuit Court of Cook County, Illinois. May Brightline remove, and if so where?",
 ["No. The forum-defendant rule bars removal because the case was filed in Illinois, and Marisol is an Illinois citizen who chose her home court.",
  "Yes, to the Northern District of Illinois, the federal district that covers Cook County, because diversity existed on the original complaint and Brightline is not a citizen of Illinois.",
  "Yes, to any federal district court in the country, because the removal statute lets the removing defendant pick the court it prefers.",
  "Yes, to the Southern District of Indiana, where Brightline has its headquarters, because a defendant may remove to the district where it is based.",
  "No. Removal is not available for state-law claims, because only federal question cases can be moved out of state court, and so Brightline must defend in Cook County despite the diversity of the parties."],1,
 "Answer: B\n\nBrightline is the only defendant and is not a citizen of Illinois, so the forum-defendant rule does not apply. Diversity was complete on the original complaint. Removal goes only to the federal district court that covers the state court where the case was filed.")

# ---------- BLOCK B ----------
Q('Block B · Q8 · general PJ',FB,"May the Ohio court exercise general personal jurisdiction over Cascadia?",
 "No. A corporation is at home where it is incorporated and has its headquarters, which are Delaware and Oregon, not Ohio.",
 ["Yes. Selling kayaks to Ohio buyers every year is continuous and systematic activity.",
  "Yes. Tobias lives in Ohio, and a plaintiff's residence supports general jurisdiction.",
  "No. General jurisdiction can exist only over individuals.",
  "Yes. Cascadia has an Ohio dealer, and having a local agent makes a corporation at home."],
 "Answer: A\n\nThe test for general jurisdiction is whether the defendant is essentially at home. For a corporation that means its place of incorporation and its headquarters. Substantial sales into the state are not enough. Cascadia could be sued on anything in Delaware or Oregon, but not in Ohio on this basis.")
QF('Block B · Q9 · purposeful availment',FB,"Which of the following facts supports a finding that Cascadia purposefully availed itself of the benefits of doing business in Ohio?",
 ["The targeted online advertising aimed at Ohio buyers.",
  "The distribution agreement with Lakeside Marine, an Ohio dealer.",
  "Regularly shipping kayaks to Ohio buyers, who make up about 9% of its sales.",
  "All of the above.",
  "None of the above, because Cascadia has no office or property in Ohio."],3,
 "Answer: D\n\nPurposeful availment is shown by the defendant's own deliberate acts directed at the forum. Advertising to Ohio, contracting with an Ohio dealer and regularly shipping into Ohio each qualify. No physical presence is required.")
Q('Block B · Q10 · arises out of',FB,"Cascadia argues that Tobias's claim does not arise out of its Ohio contacts because the kayak failed in Michigan. Which response is best?",
 "The claim relates to Cascadia's Ohio contacts, because Cascadia advertised, sold and shipped this very kayak to Tobias in Ohio.",
 ["The argument wins, because the injury occurred in Michigan, so the claim can arise only from Cascadia's Michigan contacts.",
  "The argument wins, because Cascadia has no contacts with Ohio that involve a physical presence.",
  "The argument loses only if Tobias proves that the defect first appeared in Ohio.",
  "The argument loses only if Cascadia is also at home in Ohio."],
 "Answer: A\n\nThe suit must arise out of or relate to the defendant's contacts with the forum. Cascadia's Ohio advertising, sale and shipment of this kayak to an Ohio buyer are the contacts that connect to the products-liability claim, even though the injury occurred elsewhere.")
QF('Block B · Q11 · state interest',FB,"Which of the following supports a state's interest in this case for the fairness part of specific personal jurisdiction?",
 ["Tobias is a citizen of Ohio.",
  "The injury occurred in Michigan.",
  "Ohio is the forum state.",
  "Answers A and B are both correct.",
  "Answers A, B and C are all correct."],3,
 "Answer: D\n\nA state has an interest when the plaintiff is from that state (Ohio) or when the harm occurred there (Michigan). The fact that a state is the forum cannot count, because then every forum would always have an interest.")
Q('Block B · Q12 · waiver',FB,"What is the likely result of Cascadia's motion to dismiss for lack of personal jurisdiction, made after it filed its answer?",
 "The motion fails because Cascadia waived the defense by filing an answer that did not raise personal jurisdiction.",
 ["The motion is granted because personal jurisdiction can be raised at any time, as subject matter jurisdiction can.",
  "The motion is granted if the court finds that Cascadia has no minimum contacts with Ohio.",
  "The motion fails only if Tobias proves that Cascadia consented in writing to suit in Ohio.",
  "The motion is timely because a defendant has until the end of discovery to raise defenses to jurisdiction."],
 "Answer: A\n\nPersonal jurisdiction is waived if it is left out of the defendant's first Rule 12 motion or its answer. Subject matter jurisdiction is different, because it cannot be waived. Cascadia's later motion comes too late, whether or not the contacts are enough.")
QF('Block B · Q13 · federal court PJ analysis',FB,"How will the federal court in Ohio analyze personal jurisdiction over Cascadia?",
 ["It borrows Ohio's long-arm statute and also asks whether jurisdiction is constitutional.",
  "It asks only whether Cascadia has contacts with the United States as a whole.",
  "It applies the long-arm statute of Oregon, where Cascadia has its headquarters.",
  "It applies a federal long-arm statute, which applies in every federal court.",
  "Answers A and B are both correct."],0,
 "Answer: A\n\nA federal court sitting in a state has no long-arm statute of its own. It borrows the long-arm statute of the state where it sits (Ohio) and also applies the constitutional limits (minimum contacts and fairness). Nationwide contacts matter only in special federal situations, not here.")
