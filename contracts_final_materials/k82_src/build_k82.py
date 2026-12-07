import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k82a','k82b']: exec(open(f+'.py').read())
if os.path.exists('k82_patch.py'): exec(open('k82_patch.py').read())
print(len(KM))
finish(KM,4,8282,'/tmp/k82n.json')
out=json.load(open('/tmp/k82n.json'))
json.dump(out,open('kf82.json','w'),ensure_ascii=False)
