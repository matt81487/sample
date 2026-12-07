import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k77a','k77b','k77c']: exec(open(f+'.py').read())
if os.path.exists('k77_patch.py'): exec(open('k77_patch.py').read())
print(len(KM))
finish(KM,4,7777,'/tmp/k77n.json')
out=json.load(open('/tmp/k77n.json'))
json.dump(out,open('kf77.json','w'),ensure_ascii=False)
for i,q in enumerate(out,1): print(i,len(q['stem'].split()),q['topic'][:50])
