def _pad(stem,add):
    p=stem.rstrip().rfind('. ')
    return stem[:p+1]+' '+add+stem[p+1:]
PAD={2:"Noel has not yet tendered the deed, and Iris has sent no other communication to Noel about the sale.",
3:"Ruth hired an expert appraiser.",
4:"Marlin kept detailed records of every labor and materials expense on the project.",
7:"Corbin kept a ledger of costs.",
8:"SwiftShip kept no record of the engineer's description.",
11:"The contract with Kito was in writing.",
15:"Gwen's contract was in writing.",
19:"Vera finished the repairs competently."}
for n,a in PAD.items(): KM[n-1]['stem']=_pad(KM[n-1]['stem'],a)
KM[1]['choices'][1]="No, because a repudiation cannot occur until the date that performance is actually due under the contract."
KM[7]['choices'][1]="Kestrel recovers the $1.2 million, because the delay actually caused both the plant closure and the lost profits it suffered."
KM[7]['choices'][2]="Kestrel recovers the $1.2 million, because SwiftShip's miscommunication was a willful breach of the contract it made."
KM[18]['choices']=["Dunn $0 and Okafor $8,000 net","Dunn $4,000 and Okafor $12,000","Dunn $0 and Okafor $30,000","Dunn $0 and Okafor $12,000"]
