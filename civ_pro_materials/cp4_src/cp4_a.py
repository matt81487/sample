QS=[]
def Q(t,f,q,c,w,e): QS.append(dict(kind='flex',t=t,f=f,q=q,c=c,w=w,e=e))
def QF(t,f,q,ch,L,e): QS.append(dict(kind='fix',t=t,f=f,q=q,ch=ch,L=L,e=e))
def Qs(t,stem,c,w,e): Q(t,None,stem,c,w,e)
def QFs(t,stem,ch,L,e): QF(t,None,stem,ch,L,e)

# ---- classification of four suits ----
f="For this problem, assume four separate suits, each filed in federal court. Suit 1: Kim, a citizen of New Jersey, sues Lou, a citizen of New York, for $100,000 on a state-law contract claim. Suit 2: Moe and Nan, both citizens of New York, are sued by Moe's employer under a federal statute, and the amount is $10,000. Suit 3: Ona, a citizen of New York, sues Pia, a citizen of New York, on a state-law contract claim for $200,000. Suit 4: Quin, a citizen of France, sues Rex, a citizen of Japan, for $500,000 on a state-law contract claim."
QFs('4-1 · which suits get SMJ',f+"\n\nIn which of the suits does the federal court have subject matter jurisdiction?",
 ["Suit 1 only.",
  "Suits 1 and 2 only.",
  "Suits 1, 2 and 3 only.",
  "Suits 1, 2 and 4 only.",
  "All four suits."],1,
 "Answer: B\n\nSuit 1 is diverse (NJ v. NY, over $75,000). Suit 2 arises under a federal statute, so no amount or diversity is needed. Suit 3 is New York v. New York on state law, so there is neither basis. Suit 4 is alien v. alien with no U.S. citizen on either side, so there is no diversity.")
QFs('4-2 · where Erie applies',"Consider three cases. Case X: a federal court hears a state-law contract claim between citizens of different states for $200,000. Case Y: a federal court hears a claim under a federal civil rights statute. Case Z: a state court hears a state-law contract claim.\n\nIn which case does a federal court apply the Erie doctrine?",
 ["Case X only.","Case Y only.","Case Z only.","Cases X and Y.","Cases X and Z."],0,
 "Answer: A\n\nThe professor's rule: an Erie question is a diversity question. In Case Y federal law supplies the claim, and Case Z is not in federal court at all.")
Qs('4-3 · concurrent state court',"Nia sues her employer, Orca Inc., in a state trial court under a federal anti-discrimination statute. Orca moves to dismiss, arguing that only federal courts can hear claims under federal statutes.\n\nHow should the court rule?",
 "Deny the motion. State courts have concurrent jurisdiction over ordinary federal claims, so Nia may sue there.",
 ["Grant the motion. Claims under federal statutes belong only in federal court.",
  "Grant the motion unless Nia's claim exceeds $75,000.",
  "Deny the motion only if Orca is a citizen of the forum state.",
  "Deny the motion only if the federal court has already declined the case."],
 "Answer: @\n\nOrdinary federal-question claims can be heard in either court system. The plaintiff chooses, and the defendant may then remove if it wants federal court.")
QFs('4-4 · why domicile matters',"Lina grew up in Georgia and has lived in Texas for four years while attending college. She has not decided whether to stay in Texas or return to Georgia after graduation. Nate, a citizen of Georgia, was injured when Lina's car hit his in Tennessee.\n\nWhy might it matter whether Lina is domiciled in Texas or in Georgia?",
 ["It might matter for diversity jurisdiction, if Nate sues Lina in federal court.",
  "It might matter for general personal jurisdiction, if Nate argues that Lina is at home in a state.",
  "It might matter for where Nate is allowed to sue, because he can sue only where she is domiciled.",
  "Answers A and B are both correct.",
  "Answers A, B and C are all correct."],3,
 "Answer: D\n\nDomicile determines citizenship for diversity and the place where an individual is at home for general jurisdiction. It does not limit where a plaintiff may sue.")
Qs('4-5 · alien and state citizen',"Luca, a U.S. citizen domiciled in Minnesota, sues Mattias, a citizen of Sweden who is domiciled in Sweden, in federal court for $90,000 for defamation under state law.\n\nIs there diversity jurisdiction?",
 "Yes. Luca is a citizen of Minnesota and Mattias is a foreign citizen, so the parties are diverse, and the amount exceeds $75,000.",
 ["No. Mattias is not a citizen of any state, so complete diversity cannot exist.",
  "No. Defamation is a state-law claim and cannot be heard in federal court.",
  "Yes, but only if Mattias is also domiciled in Minnesota.",
  "No. A foreign citizen cannot be sued in a federal court."],
 "Answer: @\n\nA state citizen on one side and a foreign citizen on the other is diverse under §1332(a)(2). The fact that Mattias has no state does not defeat diversity.")
Qs('4-6 · nerve center vs. footprint',"Streamline Records, Inc. is incorporated in Delaware. Its executives direct all operations from an office in Nashville, Tennessee, and it owns recording studios in forty states. Tyra, a citizen of Tennessee, sues Streamline in federal court for $500,000 on a state-law contract claim.\n\nDoes the court have diversity jurisdiction?",
 "No. Streamline is a citizen of Delaware and Tennessee, where its executives direct it, and Tyra is a citizen of Tennessee.",
 ["Yes. Streamline is a citizen of Delaware and of every state where it has a studio.",
  "Yes. Streamline is a citizen only of its state of incorporation.",
  "Yes. Streamline is a citizen of the state where it has the most studios.",
  "No. Streamline is a citizen of every state in which it does business, and Tyra is a citizen of one of them."],
 "Answer: @\n\nA corporation's citizenship is its place of incorporation and its nerve center, at most two states. The number of states where it operates does not matter.")
Qs('4-7 · aggregating claims',"Uma, a citizen of Utah, sues Vince, a citizen of Colorado, in federal court. She asserts a $60,000 claim for breach of a lease and a separate $30,000 claim on an unpaid promissory note. Both claims arise under state law.\n\nDoes the court have subject matter jurisdiction over both claims?",
 "Yes. A single plaintiff may add all claims against a single defendant, and together they exceed $75,000.",
 ["No. Each claim is below $75,000 and the claims cannot be added together.",
  "No. The claims are unrelated, so they cannot be heard together.",
  "Yes, but only the $60,000 claim, because only that claim is close to the amount required.",
  "Yes, but only if Vince agrees to the combined amount."],
 "Answer: @\n\nOne plaintiff against one defendant may aggregate all claims, related or not.")
Qs('4-8 · separate plaintiffs, same accident',"Wade and Xia, both citizens of Idaho, were hurt in the same crash with a truck owned by Yellow Haulers, Inc., a citizen of Nevada. Wade claims $50,000 and Xia claims $50,000. They sue Yellow Haulers together in federal court under state law.\n\nDoes the court have subject matter jurisdiction?",
 "No. The parties are diverse, but neither plaintiff's claim exceeds $75,000, and separate plaintiffs cannot add their claims.",
 ["Yes. The combined claims total $100,000 and the parties are diverse.",
  "Yes. Joinder of the plaintiffs lets the court treat them as one party.",
  "No. Wade and Xia are citizens of the same state, so there is no diversity.",
  "Yes. Claims from the same accident are always added together."],
 "Answer: @\n\nSeparate plaintiffs cannot aggregate. Each claim is $50,000, and diversity is complete.")
Qs('4-9 · supplemental discretion',"Zoe sues her employer, Alto Corp., in federal court under a federal wage statute and adds a related state-law claim. Early in the case, the court dismisses the federal claim on the merits. The parties are all from the same state.\n\nWhat may the court do about the state-law claim?",
 "It may decline to continue to exercise supplemental jurisdiction over the state claim, because supplemental jurisdiction is discretionary.",
 ["It must keep the state claim, because supplemental jurisdiction is mandatory once granted.",
  "It must keep the state claim, because both parties are citizens of the same state.",
  "It must dismiss the state claim, because the federal claim was dismissed.",
  "It may keep the state claim only if the amount exceeds $75,000."],
 "Answer: @\n\nUnder §1367(c), a court may decline supplemental jurisdiction, for example when it has dismissed the claim that gave it original jurisdiction. It is a discretionary decision, not an automatic one.")
Qs('4-10 · federal question is plaintiff-driven',"Ben, a citizen of Oregon, sues Cora, a citizen of Oregon, in federal court for $300,000 for breach of a contract. Cora responds that the Constitution's Contracts Clause makes the contract void.\n\nDoes the court have federal question jurisdiction over Ben's claim?",
 "No. Ben's own complaint pleads only a state-law contract claim, and a federal defense does not create federal question jurisdiction.",
 ["Yes. The Constitution is a source of federal law, which makes the case federal.",
  "Yes. The amount in controversy exceeds $75,000.",
  "Yes. Cora's defense would require the court to decide a constitutional issue.",
  "No. Contract claims can never be heard in federal court."],
 "Answer: @\n\nUnder the well-pleaded complaint rule, the federal issue must be in the plaintiff's complaint. There is also no diversity, since both parties are from Oregon.")
