import json
T=json.load(open('tags75.json'))
tw="Carpet Trial|Bob and Sarah|Martha v. Leo|Momo and Drake|Riva Case|Bad Employer|Momo's Employment Breach|Columbia Builders|Ramses|Aranda|Mason County|Sarah (DJ)|Sasha|AC Builders|Tire Station|Brian v. Google|Apple v. Brian|Northstar|Meridian|Oak Ridge|Drako|Betty|Toyota Motors|Marcus and Betty|Hannibal|Kanye|Abner|Laceni|Okoro|Kwame|Vincent Development Group|Garcia Family|Lakeshore Promotions|Attorney Smith|Michael and Sarah|Emily|Andrew and Charles|Dibo v. Musa".split('|')
cs="Joyner|Frigaliment|Alaska Packers|Thompson v. Libby|Taylor v. State Farm|Sherrodd|Nanakuli|enXco|J.N.A. Realty|Karl Wendt|Lenawee|Jacob & Youngs|Sackett|Truman L. Flatt|Hornell|Crabby's|Handicapped Children|American Standard|Hadley|Luten Bridge|Florafax|Jetz|Maness|Erlich|Zapata|Roth v. Speck|Merry Gentleman|Harris|Dusold|Wartzman|Walser|Coastal Steel|Lancellotti|City Stores|Ventura|Osteen|Chicago Coliseum|Barrie School|Vogan|Herzog".split('|')
rs=[201,202,204,205,206,71,73,89,209,210,213,214,215,216]+list(range(224,231))+[377,239,245,261,269,84,152,154,262,263,264,265,266]+[235,236,237,241,242,243,312,313,314]+list(range(250,258))+[344,90,346,347,348,350,351,352,353,355,370,371,373,375,376,384]+[317,318,321,322,323,324,328,331,332,333]
us=["UCC2-202","UCC2-609","UCC2-708"]
sl="Walser|Dusold|Harris|Wartzman|Amina|Maya|Musa v. Hamilton|Bob v. Al|Reva|Morgan|Gana|Michael VG|Lila|IBM|MI-Q5|MI-Q6|MI-Q9|MI-Q11|MI-Q12|Gas Station|Crabby|Hadley CFA|Riva|Abbie|Bad Employer|Breaching RE Buyer|Handicapped|American Standard".split('|')
have=set(t for ts in T for t in ts)
miss=[]
for k,pre,items in [('twen','T:',tw),('case','C:',cs),('R','S:R',[str(r) for r in rs]),('UCC','S:',us),('slide','L:',sl)]:
    m=[i for i in items if pre+i not in have]
    print(k,len(items),'missing',m)
print('Qs',len(T))
