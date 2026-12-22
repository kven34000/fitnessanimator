# ed.py file edits.py : edits.py defines L=[(old,new),...]; applies what matches, prints misses
import sys
p=sys.argv[1]; t=open(p).read(); g={}; exec(open(sys.argv[2]).read(),g); n=0
for a,b in g['L']:
    if a in t: t=t.replace(a,b,1); n+=1
    else: print('MISS:',a[:110])
open(p,'w').write(t); print(n,'applied')
