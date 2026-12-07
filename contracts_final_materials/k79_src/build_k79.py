import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k79a','k79b']: exec(open(f+'.py').read())
exec(open('k79_patch.py').read())
print(len(KM))
finish(KM,4,7979,'/tmp/k79n.json')
out=json.load(open('/tmp/k79n.json'))
json.dump(out,open('kf79.json','w'),ensure_ascii=False)
for i,q in enumerate(out,1): print(i,len(q['stem'].split()),q['topic'][:50])
