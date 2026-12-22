# grab.py <search file> <outdir> name=kw1|kw2 ...   newest matching finished creation; prints its id
import re,sys,json,subprocess,os
out=sys.argv[2]; idf=out+'/ids.json'; ids=json.load(open(idf)) if os.path.exists(idf) else {}; done=set()
B=re.split(r'\n  - identifier: ',open(sys.argv[1]).read())[1:]
for a in sys.argv[3:]:
    n,k=a.split('=',1); k=k.split('|'); hit=False
    for blk in B:
        if all(x in blk for x in k):
            i=blk.split('\n')[0].strip(); u=re.search(r'\n    url: "?([^"\n]+)',blk); cr=re.search(r'credits: (\d+)',blk)
            if not u: print(n,i,'not ready'); hit=True; break
            subprocess.run(['curl','-sSL','-o',f'{out}/{n}.png',u.group(1)]); ids[n]=i; print(n,i,'credits',cr and cr.group(1)); hit=True; break
    if not hit: print(n,'NOT FOUND')
json.dump(ids,open(idf,'w'),indent=1)
