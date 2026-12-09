exec(open('q.py').read())
REP={}
def X(i,t,sub,q,right,wrongs,why): REP[i]=dict(grp='S',t=t,sub=sub,q=q,right=right,wrongs=wrongs,why=why,facts='')
X(40,PJ,"General jurisdiction over an individual: the claim need not relate to the forum","Priya is domiciled in Georgia. While on vacation in Alaska, she injures a hiker in a skiing collision. The hiker, who lives in Georgia, sues Priya in a Georgia state court. Priya moves to dismiss for lack of personal jurisdiction, arguing that the collision happened in Alaska. What is the likely result?",
 "Denied, because Priya is domiciled in Georgia, so she is at home there and Georgia has general jurisdiction over any claim.",
 ["Granted, because the claim does not arise out of Priya's Georgia contacts.","Granted, because the tort happened in Alaska, so only Alaska can hear it.","Denied, but only if Priya was served while in Georgia.","Granted, because general jurisdiction requires continuous and systematic business contacts."],
 "For an individual, general jurisdiction exists where she is at home, which is her domicile. It covers any claim, even one unrelated to the forum. (Georgia's long-arm statute would still need to apply.)")
X(42,PJ,"Long-arm at constitutional limits plus transient jurisdiction","A state's long-arm statute reaches 'to the fullest extent permitted by the Constitution.' A nonresident with no other contacts with the state is personally served with a summons while attending a funeral there. The suit is unrelated to the funeral. He moves to dismiss for lack of personal jurisdiction. What is the likely result?",
 "Denied, because the long-arm statute reaches to constitutional limits and transient jurisdiction supplies a constitutional basis.",
 ["Granted, because the suit is unrelated to his presence at the funeral.","Granted, because a funeral visit is too brief to count.","Denied, but only if he is domiciled in the state.","Granted, because transient jurisdiction applies only to businesses."],
 "Step one is met when the statute reaches to constitutional limits. Step two is met by transient jurisdiction: being served while physically in the state, regardless of the reason for the visit or the relation of the claim.")
X(45,NOT,"Response deadline when service is not waived","A defendant in the United States is personally served with a summons and complaint in a federal suit on April 12 and does not waive service. By what date must the defendant file an answer or a Rule 12 motion?",
 "May 3, which is 21 days after service.",
 ["June 11, which is 60 days after service.","May 12, which is 30 days after service.","April 19, which is 7 days after service.","There is no deadline until the plaintiff moves for a default."],
 "If service is not waived, the defendant must respond within 21 days after being served (FRCP 12(a)(1)). April 12 plus 21 days is May 3.")
X(46,NOT,"Response deadline when service is waived","A plaintiff mails a request to waive service to a defendant in the United States on April 12, and the defendant signs and returns the waiver on April 20. By what date must the defendant respond?",
 "June 11, which is 60 days after the request was sent.",
 ["May 3, which is 21 days after the request was sent.","June 19, which is 60 days after the defendant signed the waiver.","May 12, which is 30 days after the request was sent.","The defendant has no deadline once service is waived."],
 "A defendant who waives service has 60 days from when the request was sent (for a defendant in the United States), not from when the waiver was signed. April 12 plus 60 days is June 11.")
X(47,VEN,"Venue: defendants who all reside in the same state","Kai (resides in the Southern District of Ohio) and Lou (resides in the Northern District of Ohio) are sued together in federal court over a contract negotiated in Michigan. In which district is venue certainly proper?",
 "Either the Southern District or the Northern District of Ohio.",
 ["Only the Southern District of Ohio.","The Eastern District of Michigan, where the contract was negotiated.","Any federal district in Ohio, including those where neither defendant lives.","Only the district where the plaintiff lives."],
 "When all defendants reside in the same state, venue is proper in any district in that state where any defendant resides. Each defendant's home district qualifies.")
X(48,VEN,"Improper venue: what the court cannot do","A plaintiff files in a federal district where venue is improper, and the defendant moves to dismiss. Which of the following is NOT something the court can do?",
 "Transfer the case to a state court in a place where venue would be proper.",
 ["Dismiss the case under Rule 12(b)(3).","Transfer the case to a federal district where venue is proper.","Decide to transfer rather than dismiss, if the interest of justice requires it.","Dismiss the case without prejudice to refiling in a proper district."],
 "Improper venue allows dismissal or transfer to a proper federal district (§1406(a)). A federal case cannot be transferred to a state court.")
X(49,VEN,"Forum non conveniens: a foreign forum is the better one","A Norwegian shipping company is sued in a federal district court in Seattle by a Washington crew member over an accident on a ship at a Norwegian port. The witnesses and records are almost all in Norway. The company wants the case heard in Norway. Which motion should it bring?",
 "A motion to dismiss for forum non conveniens.",
 ["A motion to transfer under §1404(a) to a court in Norway.","A motion to dismiss for improper venue under Rule 12(b)(3).","A motion to remand to a Norwegian court.","A motion to dismiss for lack of subject matter jurisdiction because the accident was abroad."],
 "A federal court cannot transfer a case to a foreign court. When the better forum is outside the U.S., the defendant asks for dismissal on forum non conveniens.")
X(51,JOIN,"Rule 13(a): a compulsory counterclaim not brought is lost","Penn sues Quinn in federal court for $90,000 for breach of a lease. Quinn has a $15,000 claim that Penn damaged Quinn's equipment while performing the very repairs at issue in the lease dispute. Quinn does not assert it. After judgment, Quinn sues Penn on the equipment claim. What is the likely result?",
 "Quinn is barred, because the claim arose from the same facts and was a compulsory counterclaim that had to be brought in the first suit.",
 ["Quinn is not barred, because counterclaims are always optional.","Quinn is not barred, because $15,000 is below the diversity amount.","Quinn is barred only if Penn objected before judgment.","Quinn is not barred, because the claim is a separate legal theory."],
 "A counterclaim arising from the same facts as the opposing claim is compulsory under Rule 13(a), and it is lost if it is not brought in that suit.")
X(54,JOIN,"Rule 14: a defendant cannot implead someone solely to blame them","A tenant sues a developer for damage from a fire. The developer says only the electrician caused the fire, and that the electrician, not the developer, owes the tenant. The developer wants to implead the electrician under Rule 14. What is the likely result?",
 "Impleader is not available. The electrician would be liable to the tenant, not derivatively to the developer; the developer can simply argue the electrician is at fault as a defense.",
 ["Impleader is available, because the electrician caused the fire.","Impleader is available, because the electrician is a person who might be liable to someone.","Impleader is not available, because only plaintiffs can implead.","Impleader is available, because blaming another party is the purpose of Rule 14."],
 "Rule 14 requires that the third party be liable to the defendant (indemnification or contribution) for the plaintiff's claim. Saying someone else alone is responsible to the plaintiff is a defense, not impleader.")
X(56,R12,"Waiver: service defense first, then venue","A defendant's first Rule 12 motion argues only insufficient service of process, and the court denies it. In its answer, the defendant argues improper venue. What is the likely result?",
 "The venue defense is waived, because it was available and left out of the first Rule 12 motion.",
 ["It is preserved, because venue can be raised at any time before trial.","It is preserved, because the first motion raised a different defense.","It is waived only if the plaintiff objects.","It is preserved, because the court denied the first motion."],
 "Venue, personal jurisdiction, insufficient process, and insufficient service are all lost if left out of the first Rule 12 motion (or answer). Only the defenses on the survival list (like subject matter jurisdiction) can be raised later.")
X(58,R12,"Which defenses survive after the answer","A defendant's answer raises only lack of personal jurisdiction. Later in the case, the defendant argues (1) improper venue, (2) failure to join a Rule 19 party, and (3) failure to state a claim. Which arguments may the court still consider?",
 "Only (2) and (3), because venue was waived, but failure to join and failure to state a claim survive.",
 ["All three, because they were raised before trial.","Only (1), because venue is a constitutional defense.","Only (3), because failure to join is waived with venue.","None, because every Rule 12 defense is waived by the answer."],
 "Venue is lost if left out of the first Rule 12 motion or answer. Failure to state a claim and failure to join a Rule 19 party survive and can still be raised.")
X(59,ERIE,"The two Erie tests","Which statement correctly describes the tests courts have used when deciding whether a federal court in diversity applies state or federal law?",
 "The purpose test asks about the purpose of the rule governing the issue, and the outcome-determinative test asks whether the choice would change the outcome.",
 ["The minimum contacts test and the purpose test.","The outcome-determinative test and the long-arm test.","The purpose test alone, because the outcome-determinative test was rejected.","The well-pleaded complaint test and the outcome-determinative test."],
 "Two tests used for Erie are the purpose test and the outcome-determinative test. Minimum contacts is for personal jurisdiction, and the well-pleaded complaint rule is for federal question jurisdiction.")
X(60,ERIE,"Klaxon: choice-of-law rules in a federal diversity case","A federal court in Illinois hears a diversity case on a state-law contract claim. The parties dispute which state's substantive law governs. Whose choice-of-law rules does the court use to decide?",
 "Illinois's, because a federal court in diversity uses the choice-of-law rules of the state where it sits.",
 ["Federal common-law choice-of-law rules.","The rules of the state where the defendant is domiciled.","The rules of the state where the plaintiff is domiciled.","Whichever state's rules the judge finds fairest."],
 "Under Klaxon, a federal court in diversity applies the choice-of-law rules of the forum state, here Illinois.")
# renames of reused names
for i,(a,b) in {23:("Mina","Fern"),}.items(): pass
for i in (24,):
    pass
def ren(i,old,new):
    q=Q[i-1]
    for k in ('q','right','why'): q[k]=q[k].replace(old,new)
    q['wrongs']=[w.replace(old,new) for w in q['wrongs']]
for i,q in REP.items(): Q[i-1]=q
ren(24,"Orla","Greta");ren(24,"Pike","Hal");ren(26,"Dina","Fern");ren(26,"Quentin","Gus");ren(26,"Rhea","Hana");ren(23,"Mina","Cleo");ren(23,"Colt","Drew");ren(23,"Dax","Elan")
