import re,random
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
exec(open('data.py').read())
assert len(Q)==60,len(Q)
exec(open('patch.py').read())
for i,q in enumerate(Q):
    if (i+1) in R: q['right']=R[i+1]
    if (i+1) in W: q['wrongs']=[W[i+1][k] for k in range(4)]
random.seed(7)
# assign final choices
fixed_ans=[q['ans'] for q in Q if q['fixed']]
n_s=sum(1 for q in Q if not q['fixed'])
targets=[]
# balance: counts per letter overall 12 each
cnt={i:fixed_ans.count(i) for i in range(5)}
need={i:12-cnt[i] for i in range(5)}
pool=[i for i in range(5) for _ in range(need[i])]
assert len(pool)==n_s,(len(pool),n_s)
random.shuffle(pool)
k=0
for q in Q:
    if q['fixed']: continue
    t=pool[k];k+=1
    w=q['wrongs'][:];random.shuffle(w)
    ch=w[:t]+[q['right']]+w[t:]
    q['choices']=ch;q['ans']=t
# length-tell check
tells=[(i+1,len(q['choices'][q['ans']])-max(len(c) for j,c in enumerate(q['choices']) if j!=q['ans'])) for i,q in enumerate(Q) if not q['fixed']]
print('longest-correct gaps >30:',[t for t in tells if t[1]>30])
TOPICS=[SMJ,SUP,REM,PJ,NOT,VEN,JOIN,R12,ERIE]
for i,q in enumerate(Q): q['id']=i+1
by={t:[q for q in Q if q['t']==t] for t in TOPICS}
L='ABCDE'
doc=Document()
st=doc.styles['Normal'];st.font.name='Calibri';st.font.size=Pt(11)
for s in doc.sections: s.left_margin=s.right_margin=Inches(0.9);s.top_margin=s.bottom_margin=Inches(0.8)
def para(text='',bold=False,italic=False,size=None,color=None,after=4,indent=None):
    p=doc.add_paragraph();r=p.add_run(text);r.bold=bold;r.italic=italic
    if size:r.font.size=Pt(size)
    if color:r.font.color.rgb=RGBColor(*color)
    p.paragraph_format.space_after=Pt(after)
    if indent:p.paragraph_format.left_indent=Inches(indent)
    return p
t=doc.add_paragraph();t.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=t.add_run('Civil Procedure I: 60 New Finals-Style Questions');r.bold=True;r.font.size=Pt(22)
para('Written in the style of the Spring 2020, Spring 2021 and Fall 2025 finals, sorted by topic',italic=True,size=12,after=12).alignment=WD_ALIGN_PARAGRAPH.CENTER
para('How to read this',bold=True,size=13)
for s in ["All 60 questions are new fact patterns, five choices each (A to E), with the correct answer bolded and an explanation after each question.",
 "Questions are grouped by topic and sub-category. Question numbers (N-1 to N-60) run in the order of the answer key at the end, not in topic order.",
 "Each question is based on rules in your outline and Green's slides. A few explanations mention where the outline is brief (for example §1367(c)).",
 "Correct answers are spread evenly: 12 each of A, B, C, D and E."]:
    p=doc.add_paragraph(s,style='List Bullet');p.paragraph_format.space_after=Pt(3)
para('Contents',bold=True,size=13)
for tp in TOPICS: para(f'{tp}: {len(by[tp])} questions',after=1,indent=0.2)
for tp in TOPICS:
    doc.add_page_break();doc.add_heading(tp,level=1);para(f'{len(by[tp])} questions',italic=True,after=8)
    for q in by[tp]:
        doc.add_heading(f"N-{q['id']}",level=3)
        para(f"Topic: {tp}  →  Sub-category: {q['sub']}",bold=True,color=(0x1F,0x3A,0x6E),after=6)
        if q['facts']:
            p=para('Facts: ',bold=True,after=2);p.add_run(q['facts'])
        lines=q['q'].split('\n')
        p=para('Question: ',bold=True,after=3);p.add_run(lines[0])
        for ln in lines[1:]:
            pp=doc.add_paragraph(ln);pp.paragraph_format.left_indent=Inches(0.3);pp.paragraph_format.space_after=Pt(1)
        for i,c in enumerate(q['choices']):
            p=doc.add_paragraph();p.paragraph_format.left_indent=Inches(0.3);p.paragraph_format.space_after=Pt(1)
            r=p.add_run(f'{L[i]}. {c}');r.bold=(i==q['ans'])
        p=para('',after=3);p.paragraph_format.space_before=Pt(4);r=p.add_run('Correct answer: ');r.bold=True;p.add_run(f"{L[q['ans']]}. {q['choices'][q['ans']]}")
        p=para('',after=10);r=p.add_run('Why it is correct: ');r.bold=True;p.add_run(q['why'])
doc.add_page_break();doc.add_heading('Answer key',level=1)
tb=doc.add_table(rows=1,cols=4);tb.style='Light Grid Accent 1'
for c,h in zip(tb.rows[0].cells,['Q','Answer','Topic','Sub-category']): c.text=h
for q in Q:
    row=tb.add_row().cells;row[0].text=f"N-{q['id']}";row[1].text=L[q['ans']];row[2].text=q['t'];row[3].text=q['sub']
doc.save('/home/user/sample/Civ_Pro_60_New_Finals_Style.docx')
from collections import Counter
print(Counter(L[q['ans']] for q in Q))
import json;json.dump([dict(id=q['id'],t=q['t'],sub=q['sub'],facts=q['facts'],q=q['q'],choices=q['choices'],ans=q['ans'],why=q['why']) for q in Q],open('n60.json','w'),ensure_ascii=False)
