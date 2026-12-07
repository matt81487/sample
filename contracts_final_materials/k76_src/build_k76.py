import sys,json
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k76a','k76b']: exec(open(f+'.py').read())
print(len(KM))
finish(KM,4,7676,'/tmp/k76n.json')
out=json.load(open('/tmp/k76n.json'))
json.dump(out,open('kf76.json','w'),ensure_ascii=False)
for i,q in enumerate(out,1): print(i,len(q['stem'].split()),q['topic'][:50])
