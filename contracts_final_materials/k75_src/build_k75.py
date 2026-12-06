import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k75_h','k75a','k75b','k75c','k75d','k75e']: exec(open(f+'.py').read())
if os.path.exists('k75_patch.py'): exec(open('k75_patch.py').read())
print(len(KM),len(TAGS)); assert len(KM)==len(TAGS)
norm=KM
finish(norm,4,7575,'/tmp/k75n.json')
out=json.load(open('/tmp/k75n.json'))
# map shuffled order is same as input order (verify via topic)
assert [q['topic'] for q in out]==[q['topic'] for q in KM]
json.dump(out,open('kf75.json','w'),ensure_ascii=False)
json.dump(TAGS,open('tags75.json','w'))
for i,q in enumerate(out,1): print(i,len(q['stem'].split()),q['topic'][:50])
