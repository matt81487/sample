import json,sys,re
sys.path.insert(0,'.')
g={}
for f in ['cp8_a.py','cp8_b.py','cp8_long.py']: exec(open(f).read(),g)
exec(open('cp8_extra.py').read(),g)
QS=g['QS']
for q in QS:
    k=q['t'].split(' ·')[0]
    if k in g['CORR'] and q['kind']=='flex': q['c']=g['CORR'][k]
    if q['f'] is None and k in g['EXTRA']:
        x=g['EXTRA'][k]
        if k in g['PRE']: q['q']=x+' '+q['q']
        else:
            parts=re.split(r'(?<=[.?]) (?=[A-Z(])',q['q'])
            q['q']=' '.join(parts[:-1]+[x,parts[-1]])
import build_cp56 as B
# patch build to use our QS: write a temp file with pre-modified QS
import json
json.dump(QS,open('qs8.json','w'))
tmp="import json\nQS=json.load(open('qs8.json'))\n"
open('cp8_all.py','w').write(tmp)
r=B.build(['cp8_all.py'],'cpf8.json',8801)
import statistics as s
print('avg stem words standalone',round(s.mean(len(o['stem'].split()) for o in r[:46])),'min',min(len(o['stem'].split()) for o in r[:46]),'avg choice words',round(s.mean(len(c.split()) for o in r for c in o['choices'])))
for i in (46,53): print(len(r[i]['stem'].rsplit('\n\n',1)[0].split()),'words facts')
