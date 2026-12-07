import sys,json
sys.path.insert(0,'.')
from build import finish
exec(open('k_helpers.py').read())
for f in ['k74_h','k85a']: exec(open(f+'.py').read())
finish(KM,4,8585,'/tmp/k85n.json')
json.dump(json.load(open('/tmp/k85n.json')),open('kf85.json','w'),ensure_ascii=False)
