ITEMS=[]
def Q(stem,a,ds,e,rows): ITEMS.append(('S',stem,a,ds,e,rows))
def QC(stem,ch,idx,e,rows): ITEMS.append(('SF',stem,ch,idx,e,rows))
def FQ(q,ch,idx,e,rows): return ('F',q,ch,idx,e,rows)
def G(facts,qs): ITEMS.append(('G',facts,qs))
def assemble():
    L=[];n=0
    def mk(stem,a,ds,e,rows):
        assert len(ds)==4,(stem[:50],len(ds))
        return {"topic":"Q%d"%n,"difficulty":"hard","stem":stem,"choices":[a]+ds,"answer":0,"fixed":False,
                "explanation":"Answer: A\n\n"+e+"\n\nOutline: "+rows,"breakdown":None}
    def mkf(stem,ch,idx,e,rows):
        assert len(ch)==5 and 0<=idx<5,(stem[:50],len(ch))
        return {"topic":"Q%d"%n,"difficulty":"hard","stem":stem,"choices":ch,"answer":idx,"fixed":True,
                "explanation":"Answer: "+"ABCDE"[idx]+"\n\n"+e+"\n\nOutline: "+rows,"breakdown":None}
    for it in ITEMS:
        if it[0]=='S':
            n+=1; L.append(mk("%d. %s"%(n,it[1]),*it[2:]))
        elif it[0]=='SF':
            n+=1; L.append(mkf("%d. %s"%(n,it[1]),*it[2:]))
        else:
            x=n+1; y=n+len(it[2])
            for qq in it[2]:
                n+=1
                if qq[0]=='F':
                    _,q,ch,idx,e,rows=qq
                    st="%d. Same facts for questions %d – %d, repeated in each question.\n\nFacts: %s\n\nQuestion: %s"%(n,x,y,it[1],q)
                    L.append(mkf(st,ch,idx,e,rows))
                else:
                    q,a,ds,e,rows=qq
                    st="%d. Same facts for questions %d – %d, repeated in each question.\n\nFacts: %s\n\nQuestion: %s"%(n,x,y,it[1],q)
                    L.append(mk(st,a,ds,e,rows))
    return L
