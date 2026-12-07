import sys,json
W='/tmp/claude-0/s/647326286272/scratchpad/work/'
for f in ['k_helpers.py','k74_h.py','k84a.py','k84b.py','k84c.py']:
    exec(open(W+f).read())
import os
sys.path.insert(0,W); from build import finish
if os.path.exists(W+'k84_patch.py'): exec(open(W+'k84_patch.py').read())
sys.path.insert(0,W)
from src83 import ents,stats
D={t:b for t,b in ents}
for i,q in enumerate(KM):
    s=SRC[i]; w,f=stats(q['stem'])
    if s in D: sw,sf=stats(D[s]); print(i+1,s,'src',sw,sf,'mine',w,f,'SHORT' if w<sw else '', 'FIG' if f!=sf else '')
    else: print(i+1,s,'mine',w,f)
finish(KM,4,8484,'/tmp/k84n.json')
json.dump(KM,open(W+'kf84.json','w'))
