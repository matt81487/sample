import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k83a','k83b']: exec(open(f+'.py').read())
if os.path.exists('k83_patch.py'): exec(open('k83_patch.py').read())
print(len(KM))
finish(KM,4,8383,'/tmp/k83n.json')
out=json.load(open('/tmp/k83n.json'))
json.dump(out,open('kf83.json','w'),ensure_ascii=False)
