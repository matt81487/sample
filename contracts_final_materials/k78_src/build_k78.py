import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k78a','k78b']: exec(open(f+'.py').read())
exec(open('k78_patch.py').read())
for q in KM:
    for k,v in P.items():
        if q['topic'].startswith(k) or k in q['topic']:
            assert len(v)==4; q['choices']=list(v); break
print(len(KM))
finish(KM,4,7878,'/tmp/k78n.json')
out=json.load(open('/tmp/k78n.json'))
json.dump(out,open('kf78.json','w'),ensure_ascii=False)
for i,q in enumerate(out,1): print(i,len(q['stem'].split()),q['topic'][:50])
