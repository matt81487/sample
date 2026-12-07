import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k80a','k80b','k80c']: exec(open(f+'.py').read())
if os.path.exists('k80_patch.py'): exec(open('k80_patch.py').read())
print(len(KM))
finish(KM,4,8080,'/tmp/k80n.json')
out=json.load(open('/tmp/k80n.json'))
json.dump(out,open('kf80.json','w'),ensure_ascii=False)
for i,q in enumerate(out,1): print(i,len(q['stem'].split()),q['topic'][:50])
