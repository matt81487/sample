import sys,json,os
W='/tmp/claude-0/s/647326286272/scratchpad/work/'
sys.path.insert(0,W)
from build import finish
for f in ['k_helpers.py','k74_h.py','k87a.py']: exec(open(W+f).read())
if os.path.exists(W+'k87_patch.py'): exec(open(W+'k87_patch.py').read())
from src83 import ents,stats
D={t:b for t,b in ents}
for i,q in enumerate(KM):
    w,f=stats(q['stem']); sw,sf=stats(D[SRC[i]])
    print(i+1,SRC[i],'src',sw,sf,'mine',w,f,'SHORT' if w<sw else '','FIG' if f!=sf else '')
finish(KM,4,8787,'/tmp/k87n.json')
json.dump(json.load(open('/tmp/k87n.json')),open(W+'kf87.json','w'),ensure_ascii=False)
