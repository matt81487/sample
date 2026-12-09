import json,re
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
exec(open('d21a.py').read().split('\n')[0])
D21={};exec(open('d21a.py').read().split('\n',1)[1].replace('D21={}',''))
exec(open('d21b.py').read());exec(open('d21c.py').read())
exec(open('d20a.py').read());exec(open('d20b.py').read());exec(open('d25a.py').read())
TOPICS=[SMJ,SUP,REM,PJ,NOT,VEN,JOIN,R12,ERIE]
q20=json.load(open('q20_raw.json'));q21=json.load(open('q21_raw.json'));q25=json.load(open('q25_raw.json'))
key20=json.load(open('key20.json'));ans21=json.load(open('ans21.json'))
A25={1:'A',2:'C',3:'B',4:'C',5:'B',6:'C',7:'E',8:'D',9:'B',10:'A',11:'D',12:'D',13:'B',14:'D',15:'B',16:'C',17:'E',18:'C',19:'E',20:'B',21:'E',22:'B',23:'AD',24:'C',25:'A',26:'D',27:'D',28:'D',29:'B',30:'E',31:'B',32:'C',33:'B',34:'C',35:'A',36:'E',37:'C',38:'D',39:'B',40:'A',41:'B',42:'E',43:'B',44:'A',45:'E',46:'A',47:'D',48:'D',49:'A',50:'C',51:'C',52:'D',53:'ALL',54:'A',55:'A',56:'C',57:'A',58:'A',59:'ALL',60:'C'}
BEST25={53:'B',59:'B'}
def clean(s):
    s=re.sub(r'\s+',' ',str(s or '')).strip()
    return '' if s in('None','') else s
items=[]
for r in q20:
    n=int(r['n']);k=key20[str(n)]
    a=k['ans'].strip()
    L={'A or D':'AD'}.get(a,a)
    special=None
    if n==32: L='D';special="Green counted every answer as correct because of an error in the question. She was looking for D, which is the answer shown here."
    if n==6: special="Green's key accepts A or D."
    items.append(dict(exam='Spring 2020',n=n,facts=clean(r.get('facts')),stem=clean(r['stem']),ch=r['choices'],ans=L,note=clean(k['ex']),special=special,D=D20[n]))
for r in q21:
    n=int(r['n'])
    items.append(dict(exam='Spring 2021',n=n,facts=clean(r.get('facts')),stem=clean(r['stem']),ch=r['choices'],ans=ans21[str(n)],note=clean(r.get('expl')),special=None,D=D21[n]))
for n in range(1,61):
    r=q25[str(n)];st=r['stem']
    if ' Question: ' in st: f,q=st.split(' Question: ',1)
    else: f,q='',st
    if 'Facts: ' in f: f=f.split('Facts: ',1)[1]
    a=A25[n];sp=None
    if a=='ALL': sp="The answer key credits every answer on this question (the question was flawed). The answer shown is the best answer under the outline."; a=BEST25[n]
    if a=='AD': sp="The answer key accepts A or D (D is 'A and C')."; a='D'
    items.append(dict(exam='Fall 2025',n=n,facts=clean(f),stem=clean(q),ch=r['choices'],ans=a,note='',special=sp,D=D25[n]))
assert len(items)==180
for it in items:
    assert len(it['ch'])==5 and it['ans'] in 'ABCDE' or it['ans']=='AD', (it['exam'],it['n'],it['ans'])
OK={'answers','answer','and','are','both','correct','true','or','all','but','not','is'}
def spell(text,ch,self_i):
    t=text.strip().rstrip('.')
    if re.fullmatch(r'all of the above',t,re.I): return [i for i in range(5) if i!=self_i]
    w=re.findall(r"[A-Za-z]+",t)
    if not w or len(t)>45: return None
    if not all(x in 'ABCDE' and len(x)==1 or x.lower() in OK for x in w): return None
    if 'but' in [x.lower() for x in w]:
        w=w[:[x.lower() for x in w].index('but')]
    L=[ 'ABCDE'.index(x) for x in w if len(x)==1 and x in 'ABCDE']
    return L or None
def answer_text(it):
    ch=it['ch'];ai='ABCDE'.index(it['ans'][0])
    t=ch[ai];t=re.sub(r'^[A-Ea-e][\.\)]\s*','',t)
    return ai,t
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
t=doc.add_paragraph();t.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=t.add_run('Civil Procedure I: Past Finals Sorted by Topic');r.bold=True;r.font.size=Pt(22)
para('Spring 2020, Spring 2021 and Fall 2025 finals (Prof. Green), all 180 questions regrouped by topic and sub-topic',italic=True,size=12,after=14).alignment=WD_ALIGN_PARAGRAPH.CENTER
para('How to read this',bold=True,size=13)
for s in ["Every question is tagged with its source exam and question number (for example, Spring 2021 · Q14), then its topic and sub-topic, the fact pattern (if any), the question, the five choices, the correct answer and why it is correct.",
 "Fact patterns are repeated under every question that uses them, so each question can be read on its own.",
 "The 'Why it is correct' paragraph is my own explanation, written from your outline and Green's slides. 'Professor Green's note' is her note, copied from the Spring 2020 and Spring 2021 answer keys. The Fall 2025 key lists only letter answers, so for Fall 2025 questions the explanation is mine alone.",
 "A few questions need a flag: Spring 2020 Q6 (key accepts A or D), Spring 2020 Q32 (Green credited every answer), Fall 2025 Q23 (key accepts A or D), and Fall 2025 Q53 and Q59 (every answer credited). Those entries explain what that means."]:
    p=doc.add_paragraph(s,style='List Bullet');p.paragraph_format.space_after=Pt(3)
para('Contents',bold=True,size=13,after=4)
by={tp:[] for tp in TOPICS}
for it in items: by[it['D'][0]].append(it)
for tp in TOPICS:
    c=len(by[tp]);para(f'{tp}: {c} questions',after=1,indent=0.2)
    subs={}
    for it in by[tp]: subs.setdefault(it['D'][1].split(':')[0],0)
para('Total: 180 questions (60 from each exam)',bold=True,after=2)
yr={'Spring 2020':0,'Spring 2021':1,'Fall 2025':2}
for tp in TOPICS:
    doc.add_page_break()
    h=doc.add_heading(tp,level=1)
    para(f'{len(by[tp])} questions',italic=True,after=8)
    for it in sorted(by[tp],key=lambda x:(x['D'][1].lower(),yr[x['exam']],x['n'])):
        _,sub,why=it['D']
        doc.add_heading(f"{it['exam']} · Q{it['n']}",level=3)
        para(f'Topic: {tp}  →  Sub-category: {sub}',bold=True,color=(0x1F,0x3A,0x6E),after=6)
        if it['facts']:
            p=para('Facts: ',bold=True,after=2);p.add_run(it['facts'])
        p=para('Question: ',bold=True,after=3);p.add_run(it['stem'])
        for i,c in enumerate(it['ch']):
            c2=re.sub(r'^[A-Ea-e][\.\)]\s*','',c)
            corr=(it['ans']=='AD' and i in(0,3)) or ('ABCDE'[i]==it['ans'])
            p=doc.add_paragraph();p.paragraph_format.left_indent=Inches(0.3);p.paragraph_format.space_after=Pt(1)
            r=p.add_run(f"{'ABCDE'[i]}. {c2}");r.bold=('ABCDE'[i]==it['ans'])
        ai,at=answer_text(it)
        p=para('',after=3);p.paragraph_format.space_before=Pt(4)
        r=p.add_run('Correct answer: ');r.bold=True
        if it['special'] and ('credits every answer' in it['special'] or 'every answer as correct' in it['special']):
            p.add_run('Every answer was credited. Best answer under the outline: ')
        L=spell(at,it['ch'],ai)
        txt=f"{'ABCDE'[ai]}. {at}"
        if L:
            txt+='  ('+'; '.join(f"{'ABCDE'[j]}: {re.sub(r'^[A-Ea-e][.)]\\s*','',it['ch'][j]).rstrip()}" for j in L)+')'
        p.add_run(txt)
        p=para('',after=3);r=p.add_run('Why it is correct: ');r.bold=True;p.add_run(why)
        if it['special']:
            p=para('',after=3);r=p.add_run('Note on the key: ');r.bold=True;p.add_run(it['special'])
        if it['note']:
            p=para('',after=10);r=p.add_run("Professor Green's note: ");r.bold=True;p.add_run(it['note'])
        elif it['exam']=='Fall 2025':
            para('The Fall 2025 answer key gives no explanation; the explanation above is mine.',italic=True,size=9.5,after=10)
        else: para('',after=6)
doc.save('/home/user/sample/Civ_Pro_Finals_By_Topic.docx')
import collections
print({tp:len(by[tp]) for tp in TOPICS}, collections.Counter(i['exam'] for i in items))
