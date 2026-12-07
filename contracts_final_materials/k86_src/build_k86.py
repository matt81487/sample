import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k86a']: exec(open(f+'.py').read())
if os.path.exists('k86_patch.py'): exec(open('k86_patch.py').read())
import statistics
print(len(KM), 'avg words', sum(len(q['stem'].split()) for q in KM)//len(KM))
finish(KM,4,8686,'/tmp/k86n.json')
json.dump(json.load(open('/tmp/k86n.json')),open('kf86.json','w'),ensure_ascii=False)
