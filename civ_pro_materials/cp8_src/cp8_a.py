QS=[]
def Q(t,f,q,c,w,e): QS.append(dict(kind='flex',t=t,f=f,q=q,c=c,w=w,e=e))
def QF(t,f,q,ch,L,e): QS.append(dict(kind='fix',t=t,f=f,q=q,ch=ch,L=L,e=e))
def Qs(t,stem,c,w,e): Q(t,None,stem,c,w,e)
def QFs(t,stem,ch,L,e): QF(t,None,stem,ch,L,e)

Qs('8-1 · green card holder, same-state defendant',"Imre is a citizen of Hungary who holds a green card. He has lived in Columbus, Ohio, for ten years, owns a home there, works there, and intends to stay. He sues Dana, a U.S. citizen domiciled in Columbus, in federal court for breach of a $200,000 consulting contract. No federal statute is involved. Dana moves to dismiss for lack of subject matter jurisdiction. How should the court rule?",
"Grant the motion, because Imre is domiciled in Ohio, so he and Dana are treated as citizens of the same state and complete diversity is missing.",
["Deny the motion, because a citizen of a foreign country suing a U.S. citizen always satisfies alienage diversity, wherever the foreigner lives.",
"Deny the motion, because the $200,000 claim exceeds $75,000 and the parties hold citizenship in different countries.",
"Grant the motion, because alienage diversity exists only when the parties are citizens of two different foreign countries.",
"Deny the motion, because only the defendant's domicile counts in deciding whether complete diversity exists."],
"Answer: @\n\nOutline row 8: a green-card holder domiciled in the same state as the opposing U.S. party is not diverse. His domicile (living there + intent to stay) is tested the normal way, and it is Ohio. Citizenship in Hungary does not make him an alien for diversity purposes here.")

Qs('8-2 · U.S. citizen domiciled abroad',"Vera is a citizen of the United States. Fifteen years ago she moved to Lyon, France, where she lives, works, and intends to remain permanently. She has not been domiciled in any U.S. state since. She sues Boltz Corp., incorporated in Texas with its headquarters in Houston, in federal court for breach of a $500,000 contract. Boltz moves to dismiss for lack of subject matter jurisdiction. Assume no federal statute is involved. How should the court rule?",
"Grant the motion, because Vera is a U.S. citizen with no state domicile, so she is neither a citizen of a state nor a foreign citizen, and there is no diversity.",
["Deny the motion, because Vera lives abroad and is therefore treated as a foreign citizen, and a foreign citizen suing a Texas corporation is diverse.",
"Deny the motion, because Boltz is a Texas citizen and Vera is not, which is all that complete diversity requires.",
"Grant the motion, because a plaintiff who lives outside the United States can never invoke the federal courts' diversity jurisdiction.",
"Deny the motion, because the claim exceeds $75,000 and the court may treat Vera as a citizen of her last U.S. state of residence."],
"Answer: @\n\nOutline row 8 (casebook note): a U.S. citizen domiciled abroad is 'stateless' for diversity purposes. She is not a state citizen and not an alien, so there is no diversity even though the amount is met.")

QFs('8-3 · which suits are diverse',"Each suit below is filed in federal court on state-law claims only and seeks $100,000. Assume each U.S. party is domiciled in the state listed and no one holds a green card. Suit 1: Tomas (Texas) sues Henri (France) and Klaus (Germany). Suit 2: Henri (France) sues Klaus (Germany). Suit 3: Tomas (Texas) and Henri (France) sue Gail (Georgia). Which suits satisfy the requirements for diversity jurisdiction?",
["Suit 1 only","Suit 2 only","Suits 1 and 3 only","Suits 2 and 3 only","Suits 1, 2 and 3"],2,
"Answer: @\n\nOutline row 8: a U.S. state citizen against foreigners is diverse, and a foreign citizen needs a U.S. state citizen on at least one side. Suit 1 works (a U.S. citizen against several foreigners). Suit 2 fails (foreigner v. foreigner). Suit 3 works: each plaintiff is diverse from Gail, and having a foreigner on the plaintiffs' side does not matter.")

QFs('8-4 · amount in controversy',"In each case below, the plaintiff and defendant are citizens of different states, the plaintiff sues in federal court on state-law claims only, and no federal question exists. Case 1: One plaintiff sues one defendant for exactly $75,000. Case 2: One plaintiff sues one defendant for $70,000 in damages plus $9,000 in interest and costs. Case 3: One plaintiff sues one defendant for $50,000 on a contract and $30,000 on an unrelated tort, and the defendant has a $40,000 counterclaim against the plaintiff. Case 4: Two plaintiffs, each claiming $50,000 for the same accident, sue one defendant. In which cases is the amount in controversy requirement met?",
["Case 3 only","Cases 1 and 3 only","Cases 2 and 3 only","Cases 3 and 4 only","Cases 1, 2, 3 and 4"],0,
"Answer: @\n\nOutline row 7 and Decision Tree A3: the amount must EXCEED $75,000, interest and costs are not counted, and offsets and counterclaims are ignored. One plaintiff against one defendant adds all claims, related or not ($80,000 in Case 3). Two plaintiffs cannot combine, so Case 4 fails. Cases 1 and 2 fail.")

Qs('8-5 · co-plaintiff from the defendant\'s state',"Rosa, domiciled in Texas, and Sam, domiciled in Oklahoma, were passengers in a car that Dunn, domiciled in Oklahoma, crashed in Oklahoma. Rosa's injuries are worth $120,000 and Sam's are worth $30,000. They file one federal-court complaint against Dunn under Rule 20, asserting only state-law claims. Dunn moves to dismiss for lack of subject matter jurisdiction. Which statement is correct?",
"The court lacks jurisdiction, because Sam and Dunn are both Oklahoma citizens, so complete diversity is missing, and supplemental jurisdiction cannot supply it.",
["Rosa's claim has diversity and exceeds $75,000, and Sam's claim rides along under supplemental jurisdiction because it arises from the same accident.",
"The court has jurisdiction, because Rule 20 allows the joinder and §1367(b) limits only claims by defendants.",
"Sam's claim fails only because it is under $75,000, and Rosa's claim is unaffected by who the other plaintiff is.",
"Diversity is tested only between the first-named plaintiff and the defendant, and Rosa and Dunn are diverse."],
"Answer: @\n\nOutline rows 6, 7 and Decision Tree B2.3: complete diversity means checking every plaintiff against every defendant. A smaller co-plaintiff can ride in as supplemental only when diversity is otherwise complete. Supplemental jurisdiction does not save a plaintiff from the same state as a defendant.")

Qs('8-6 · corporate citizenship vs. general jurisdiction',"Harbor Foods, Inc. is incorporated in Delaware and has its headquarters in Boston. It operates three processing plants in Georgia and earns about 20% of its revenue from Georgia customers. Nina, a Georgia citizen, sues Harbor in a Georgia state court over an injury at a Maine grocery store that sold Harbor's soup. Which statement is correct?",
"Harbor is a citizen of Delaware and Massachusetts for diversity purposes, and Georgia does not have general jurisdiction over it, because it is not essentially at home there.",
["Harbor is a citizen of Delaware, Massachusetts and Georgia for diversity purposes, because it has plants and customers in all three.",
"Georgia has general jurisdiction over Harbor, because Harbor's contacts with Georgia are continuous and systematic.",
"Georgia has general jurisdiction, because a corporation with 20% of its revenue in a state is essentially at home there.",
"Harbor is a citizen of every state where it does business, but Georgia lacks general jurisdiction because the injury happened in Maine."],
"Answer: @\n\nOutline rows 9 and 31: a corporation is a citizen of its state of incorporation and its headquarters (maximum two), and is at home for general jurisdiction in the same places. Big sales or plants do not make it at home (Daimler).")

Qs('8-7 · domicile mid-move',"Lena had been domiciled in Cleveland, Ohio, for twenty years. She accepted a job in Phoenix, sold her house, shipped her belongings, and on January 5 began driving to Phoenix, planning to live there permanently. On January 6, while she was in a Kansas hotel, Pete, an Ohio citizen, filed a $100,000 state-law negligence suit against her in federal court. Which statement is correct?",
"There is no diversity, because Lena's Ohio domicile continues until she actually lives in Arizona with intent to stay, so she and Pete are both Ohio citizens.",
["There is diversity, because Lena has already formed the intent to live in Arizona, and intent alone changes domicile.",
"There is diversity, because Lena has no domicile while traveling, so she is not an Ohio citizen.",
"There is no diversity, because Lena is domiciled in Kansas, where she was staying when the suit was filed.",
"There is diversity, because selling her house ended her Ohio domicile even though she has not yet arrived in Arizona."],
"Answer: @\n\nOutline row 11: domicile requires living there plus intent to stay, a person has only one, and the old domicile stays until a new one is made. Intent without presence does not change it.")

QFs('8-8 · snowbird',"Walter has been domiciled in Buffalo, New York, for forty years. For the last twelve years he has lived from December to May in his own condominium in Naples, Florida, where he belongs to a church and a golf club. Anna, a Florida citizen, sues Walter in a Florida state court over a car accident in Georgia. Consider these statements: (1) Walter has only one domicile. (2) New York courts have general personal jurisdiction over Walter. (3) A Florida court may be able to exercise general jurisdiction over Walter if he is essentially at home in Florida. (4) A Florida court has general jurisdiction over Walter automatically because he owns property there. Which statements are correct?",
["Statements 1 and 2 only","Statements 1, 2 and 3 only","Statements 2 and 4 only","Statements 3 and 4 only","Statements 1, 3 and 4 only"],1,
"Answer: @\n\nOutline row 29 (★ REVIEW 12/1): domicile always meets 'at home,' and an individual can be at home in more than one state (snowbirds) even though she has one domicile. Owning property is not an automatic route to general jurisdiction (row 40).")

Qs('8-9 · well-pleaded complaint, federal counterclaim',"Pioneer Bank sues Rey in a state court for $90,000 due on a promissory note, a state-law claim. Pioneer and Rey are citizens of the same state. Rey's answer asserts that the bank violated the federal Truth in Lending Act and includes a $100,000 counterclaim under that statute. Rey files a notice of removal. Should the federal court keep the case?",
"No, because the original complaint alone must have federal question or diversity jurisdiction, and neither a federal defense nor a federal counterclaim counts.",
["Yes, because Rey's federal counterclaim gives the federal court federal question jurisdiction over the whole case.",
"Yes, because once any pleading raises a federal issue, the defendant may remove the entire action.",
"No, because a federal court may never hear a counterclaim that was first filed in a state court.",
"No, because a defendant may remove only after the state court has ruled on the federal defense."],
"Answer: @\n\nOutline rows 4, 18 and Decision Tree E2: well-pleaded complaint (Mottley). Counterclaims and supplemental jurisdiction cannot create removal jurisdiction; the plaintiff's own complaint must have FQ or diversity.")

Qs('8-10 · forum-defendant rule, multiple defendants',"Tamsin, a New York citizen, sues Ingrid, a Michigan citizen, and Joe, an Ohio citizen, in a Michigan state court on a $200,000 state-law negligence claim. Joe files a notice of removal to the federal district court covering the county, and Ingrid consents. Tamsin moves to remand. How should the court rule?",
"Remand, because the only basis for federal jurisdiction is diversity and one defendant is a citizen of the forum state.",
["Deny remand, because complete diversity exists and Joe is an out-of-state defendant.",
"Deny remand, because Ingrid consented and the forum-defendant rule can be waived by the home-state defendant.",
"Remand, because only a plaintiff may choose between state and federal court.",
"Deny remand, because the forum-defendant rule applies only when every defendant is a citizen of the forum state."],
"Answer: @\n\nOutline row 19 and Decision Tree E3: a diversity-only case cannot be removed if ANY defendant is from the forum state. Complete diversity alone does not make a case removable.")

Qs('8-11 · forum-defendant rule only limits removal',"Brent, a Georgia citizen, files a $90,000 state-law contract suit directly in the federal district court in Nashville, Tennessee, against Cara, a Tennessee citizen. Cara moves to dismiss, arguing that a defendant who lives in the forum state cannot be sued in federal court on diversity. How should the court rule?",
"Deny the motion, because the forum-defendant rule applies only to removal, and a plaintiff may file a diversity case directly in federal court in the defendant's home state.",
["Grant the motion, because diversity jurisdiction requires that the defendant be a citizen of a different state from the court's.",
"Grant the motion, because Brent should have filed in state court and waited for Cara to remove.",
"Deny the motion, but only because Cara waived the objection by not first raising it in a Rule 12 motion for lack of personal jurisdiction.",
"Grant the motion, because the forum-defendant rule applies to every diversity case, whether filed or removed."],
"Answer: @\n\nOutline row 19: the forum-defendant rule is a limit on removal only. A plaintiff can file a diversity case directly in federal court in the defendant's home state.")

QFs('8-12 · moving a case between court systems',"Consider these statements about moving cases between court systems. (1) Assuming removal is proper, a defendant's removal of a case from the Cook County Circuit Court in Illinois sends it to the federal district court that covers Cook County. (2) A party who loses in a state trial court may appeal directly to a federal court of appeals. (3) After a state's highest court decides a federal question, the losing party may seek review in the U.S. Supreme Court. (4) A removing defendant may choose any federal district where venue would be proper. Which statements are correct?",
["Statement 1 only","Statements 1 and 2 only","Statements 1, 3 and 4 only","Statements 1 and 3 only","Statements 2 and 3 only"],3,
"Answer: @\n\nOutline row 20: a removed case goes to the federal district court covering the state court. There is no appeal from a state trial court to a federal appeals court; only the U.S. Supreme Court reviews state high court decisions on federal questions. The defendant does not pick the district.")

Qs('8-13 · Rule 18 claims against one defendant',"Nolan and Orrin are both Nevada citizens. Nolan sues Orrin in federal court under the federal Fair Housing Act for refusing to rent him an apartment. In the same complaint Nolan adds (1) a state-law breach-of-lease claim for $100,000 arising from the same refusal, and (2) a state-law claim for $90,000 on an unrelated loan Orrin never repaid. Orrin moves to dismiss both state-law claims. What is the likely result?",
"The lease claim stays under supplemental jurisdiction because it arises from the same facts, and the loan claim is dismissed because it has no independent basis and is unrelated.",
["Both state-law claims stay, because Rule 18 allows a plaintiff to join any claims against a defendant.",
"Both state-law claims are dismissed, because supplemental jurisdiction is available only for claims of a different citizenship.",
"The loan claim stays because it exceeds $75,000, and the lease claim is dismissed because it adds nothing to the federal claim.",
"Both state-law claims stay, because the anchor claim is a federal question and §1367(b) applies."],
"Answer: @\n\nOutline rows 14 and Joinder row 3: Rule 18 only passes step 1. Each added claim needs SMJ: federal question, then diversity (none here, both from Nevada), then supplemental if related. §1367(b) is off when the anchor is a federal question.")

Qs('8-14 · plaintiff adds a same-state defendant',"Fiona, a Colorado citizen, sues Gus, a Wyoming citizen, in federal court on a $200,000 state-law contract claim. Fiona adds, under Rule 20, a related $150,000 state-law claim against Hale, a Colorado citizen who helped Gus breach the contract. Hale moves to dismiss for lack of subject matter jurisdiction. What is the likely result?",
"Granted: the claim against Hale is related, but §1367(b) bars a plaintiff's use of supplemental jurisdiction against a Rule 20 party in a diversity-only case when it breaks diversity.",
["Denied: the claim against Hale arises from the same case or controversy, so §1367(a) supplies jurisdiction.",
"Granted, because Rule 20 does not permit joining a defendant who shares a state with a plaintiff.",
"Denied: §1367(b) bars only defendants' claims, so a plaintiff's additions are unaffected.",
"Granted, because the claim against Hale is unrelated to the claim against Gus."],
"Answer: @\n\nOutline rows 15, 33 and Joinder row 24 (Karen v. Erin + Jim): Rule 20 allows it (step 1), but SMJ fails. Diversity-only anchor + plaintiff's claim against a party added under Rule 20 = barred (Kroger).")

Qs('8-15 · impleader and the plaintiff\'s reaction',"Pia, a Pennsylvania citizen, sues Quinn, an Illinois citizen, in federal court for $150,000 in state-law damages from a car accident. Quinn impleads Rafe, a Pennsylvania citizen, claiming Rafe must indemnify Quinn for any liability. Pia then asserts her own $150,000 negligence claim directly against Rafe. Which statement is correct?",
"Quinn's claim against Rafe may proceed, because §1367(b) does not limit a defendant's impleader, but Pia's claim against Rafe is barred by §1367(b), since both are Pennsylvania citizens.",
["Both claims may proceed, because both arise from the same accident and fall within §1367(a).",
"Quinn's claim against Rafe is barred, because a defendant may not bring in a third party who shares the plaintiff's state, and Pia's claim may proceed.",
"Both claims are barred, because Rafe is a Pennsylvania citizen and complete diversity is destroyed for the whole case.",
"Pia's claim may proceed, because once Rafe is properly impleaded, any party may assert supplemental claims against him."],
"Answer: @\n\nOutline row 15 (Rachel PA v. Monica IL, Monica impleads Joey PA): the defendant's impleader is allowed; the plaintiff's claim against the party someone else brought in is barred when it breaks diversity.")

Qs('8-16 · counterclaims in a federal-question case',"Aaron and Beth are both Maine citizens. Aaron sues Beth in federal court under the federal Copyright Act. Beth's answer asserts two state-law counterclaims against Aaron: (1) $5,000 for breach of the license agreement that is the subject of Aaron's copyright claim, and (2) $60,000 on an unrelated loan that Aaron has not repaid. Aaron moves to dismiss both counterclaims for lack of subject matter jurisdiction. What is the likely result?",
"Counterclaim (1) stays under supplemental jurisdiction as a compulsory counterclaim with no minimum amount; counterclaim (2) is dismissed, because a permissive counterclaim needs its own federal question or diversity basis.",
["Both counterclaims stay, because the case was filed on a federal question, so any counterclaim arising between the same parties is within supplemental jurisdiction.",
"Counterclaim (2) stays and (1) is dismissed, because only counterclaims exceeding $75,000 have jurisdiction.",
"Both counterclaims are dismissed, because both parties are Maine citizens and there is no diversity.",
"Counterclaim (2) stays, because a permissive counterclaim has supplemental jurisdiction under the Cordero approach."],
"Answer: @\n\nOutline rows 16, 63 and Joinder rows 4-5: compulsory = supplemental always; permissive (unrelated) needs its own FQ or diversity. The Cordero idea of supplemental jurisdiction for permissive counterclaims is not the majority approach. Dismissal of (2) can be refiled in state court.")

Qs('8-17 · a claim that arises after the answer',"Dunn sued Pascal in federal court over a car crash. On January 10, Pascal served his answer, which did not include any counterclaim. In February, Dunn told Pascal's employer that Pascal was lying about the crash, and Pascal lost a promotion. In March, Pascal files a separate suit against Dunn for defamation. Dunn moves to dismiss, arguing that the defamation claim was a compulsory counterclaim that Pascal forfeited by not bringing it in the first suit. How should the court rule?",
"Deny the motion, because a claim that arises after the pleading is served is not compulsory, so Pascal did not forfeit it.",
["Grant the motion, because the defamation concerns the same crash, so Rule 13(a) required Pascal to bring it as a counterclaim.",
"Grant the motion, because every claim between the same parties must be asserted in the first suit.",
"Deny the motion, because failing to assert a compulsory counterclaim never has any consequence.",
"Deny the motion, but only if Pascal's answer was filed after the February statements."],
"Answer: @\n\nDecision Tree B1.2a (Rule 13(a)): a claim that arises after the pleading is served is not compulsory. The sanction for skipping a true compulsory counterclaim shows up in the later suit, not the current one.")

Qs('8-18 · joint tortfeasor and Rule 19',"Ludlow sues Norco, a general contractor, in federal court for injuries from a balcony collapse. Norco moves under Rule 12(b)(7) to dismiss for failure to join Hale Associates, the architect, who Norco says shares responsibility for the collapse. Norco argues that deciding both liabilities in one suit would be more efficient. How should the court rule?",
"Deny the motion, because joint tortfeasors are not required parties under Rule 19(a), so the analysis stops and efficiency does not matter.",
["Grant the motion, because Hale is a person whose joinder would make the litigation more efficient and complete.",
"Grant the motion, because Hale is a required party and the court must dismiss when a required party is missing.",
"Deny the motion, but only because Norco must implead Hale or lose any claim against Hale.",
"Deny the motion, because Norco has a defense that Hale caused the collapse, and a defense is a Rule 19(b) factor."],
"Answer: @\n\nOutline row 52 (Temple v. Synthes): joint tortfeasors are NOT required. Not required = stop, no 19(b), no dismissal. Impleader is for someone who owes Norco, never required, and 'it was him' is a defense.")

Qs('8-19 · Rule 19(b) and the defendant\'s own conflicting contracts',"Delta, Inc. signed an exclusive-distribution contract with Evan and, later, a conflicting exclusive contract with Fiona for the same territory. Evan sues Delta for breach in federal court. Fiona cannot be joined because she is not subject to personal jurisdiction there. Delta moves under Rule 12(b)(7) to dismiss, arguing that it faces inconsistent obligations under its two contracts. Assume Fiona is a required party under Rule 19(a). Which statement best describes the analysis?",
"Under Rule 19(b), the court weighs prejudice, whether it can be lessened, the adequacy of a judgment, and Evan's other remedy; Delta's conflict arises from its own contracts and does not count toward dismissal.",
["Because Fiona is required and cannot be joined, the court must dismiss the case.",
"Delta's conflicting duties to Evan and Fiona are the strongest reason for dismissal, because Delta cannot perform both contracts.",
"The court should transfer the case to a state court that has personal jurisdiction over both Evan and Fiona.",
"The court must decide whether Fiona is indispensable; if she is, perfect justice requires dismissal."],
"Answer: @\n\nOutline rows 53 and Decision Tree B1.5b: 19(b) is a weighing test, not automatic dismissal. A defendant's own conflicting contracts don't count (Helzberg's). 'Transfer to state court' and 'perfect justice or none' are traps.")

Qs('8-20 · intervention timeliness',"Greenway Land Trust owns land next to a parcel that is the subject of a suit between a developer and a county over a zoning decision. Greenway has a real interest in the outcome that the ruling could impair, and neither party represents its interest. Greenway moves to intervene as of right 14 months after the suit was filed and one week before trial. How should the court rule?",
"Deny the motion as untimely, because timeliness is checked first and Greenway, which has the burden on all four requirements, must meet every one.",
["Grant the motion, because an interest at risk that is not adequately represented entitles a non-party to intervene as of right.",
"Grant the motion, because timeliness is relevant only to permissive intervention, not intervention as of right.",
"Deny the motion, because only plaintiffs and defendants may intervene.",
"Grant the motion, because intervention is compulsory for any non-party with an interest in the property."],
"Answer: @\n\nOutline row 50: all four (timely, interest, at risk, not adequately represented); check timely FIRST; the intervenor bears the burden; 14 months and a week before trial is late. Intervention is never compulsory.")

Qs('8-21 · interpleader basis',"Keller Escrow Co. is incorporated in Delaware with its headquarters in Denver, Colorado. It holds $200,000 in escrow that two people claim: Ana, a Colorado citizen, and Ben, a Utah citizen. Keller wants to bring one federal action against both claimants to resolve who gets the funds. Which statement is correct?",
"Statutory interpleader works, because Ana and Ben are diverse from each other, but Rule 22 interpleader fails, because Keller is a Colorado citizen like Ana.",
["Rule 22 interpleader works, because the $200,000 exceeds $75,000, and the claimants need not be diverse from the stakeholder.",
"Neither works, because interpleader requires a federal question.",
"Statutory interpleader fails, because the stakeholder must be diverse from every claimant.",
"Both work, because Ben is diverse from Keller, and one diverse claimant is enough under either route."],
"Answer: @\n\nOutline Decision Tree B1.7a/B1.7b and Joinder row 11: statutory (§1335) needs any two claimants diverse; Rule 22 needs the stakeholder diverse from EVERY claimant and over $75,000. Here Keller shares Colorado with Ana, so Rule 22 fails.")

Qs('8-22 · impleading an insurer',"Meyer sues Dunn Trucking for $300,000 for a highway collision. Atlas Mutual, Dunn's liability insurer, has denied coverage, claiming Dunn breached the policy. Dunn wants to bring Atlas into the suit. Atlas objects that its coverage dispute with Dunn is a separate matter and cannot be added to Meyer's suit. Which statement is correct?",
"Rule 14 allows the impleader, because Atlas may owe Dunn if Dunn loses, and the coverage dispute does not defeat that; but Dunn is not required to implead Atlas.",
["Rule 14 does not allow the impleader, because a coverage dispute is not derivative of Meyer's claim.",
"Dunn must implead Atlas in this suit or lose its coverage claim.",
"Atlas is a required party under Rule 19, so Meyer must join it.",
"Rule 14 allows it only if Atlas agrees, since impleader of an insurer requires its consent."],
"Answer: @\n\nOutline row 55 and Decision Tree B1.4a: an insurer is the classic example of impleader (a coverage dispute doesn't defeat it). Impleader is never required, and the insurer is not a Rule 19 party.")

Qs('8-23 · §1367(c) and a claim with its own basis',"Marisol, a California citizen, sues Hank, a Nevada citizen, in federal court. Count 1 is a $90,000 breach-of-contract claim. Count 2 is a $85,000 claim against Hank under a novel Nevada statute that no court has interpreted. Both counts are under state law. Hank asks the court to decline jurisdiction over Count 2 under §1367(c) because it raises a novel state issue. What is the likely result?",
"The request is denied, because §1367(c) applies only to claims resting on supplemental jurisdiction, and Count 2 has its own diversity basis; the court might still use Rule 42 to separate trials.",
["The request is granted, because a novel state-law issue always allows the court to decline jurisdiction over a state-law claim.",
"The request is denied only because Count 2 arises from the same facts as Count 1.",
"The request is granted, because §1367(c) applies to all state-law claims in federal court.",
"The request is denied, because diversity jurisdiction is mandatory and Rule 42 allows no separation of trials."],
"Answer: @\n\nOutline row 64 and Decision Tree B2.5: §1367(c) applies ONLY to claims resting on supplemental jurisdiction. Invoking it against a claim with its own diversity is a trap. Rule 42 can still split trials.")

Qs('8-24 · tag jurisdiction with a limited long-arm statute',"Ines, a Maine citizen, is on a ski vacation in Vermont when a process server hands her a summons from a Vermont court. Cole, a Vermont citizen, sues her for breach of a contract made and performed entirely in Maine. Vermont's long-arm statute lists specific acts (transacting business in Vermont, committing a tort in Vermont, owning Vermont real property, and contracting to supply goods in Vermont), and Ines has done none of them. Ines moves to dismiss for lack of personal jurisdiction. Which statement is correct?",
"Being served in Vermont satisfies due process, but Vermont's long-arm statute must also apply, and it does not reach Ines; the court lacks personal jurisdiction.",
["The court has jurisdiction, because transient jurisdiction replaces the long-arm requirement when the defendant is served in the state.",
"The court lacks jurisdiction, because service during a vacation is not personal service.",
"The court has jurisdiction, because the Constitution allows it and a long-arm statute can never limit what the Constitution allows.",
"The court lacks jurisdiction, because transient jurisdiction was eliminated after Shaffer."],
"Answer: @\n\nOutline rows 22, 27 and Decision Tree C2: personal jurisdiction is a two-step test, and there is no workaround if the long-arm fails. Tag satisfies only the constitutional step, so a limited long-arm statute that Ines did not trigger ends the analysis.")
