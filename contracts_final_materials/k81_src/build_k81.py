import sys,json,os
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k81a','k81b']: exec(open(f+'.py').read())
if os.path.exists('k81_patch.py'): exec(open('k81_patch.py').read())
print(len(KM))
finish(KM,4,8181,'/tmp/k81n.json')
out=json.load(open('/tmp/k81n.json'))
json.dump(out,open('kf81.json','w'),ensure_ascii=False)
