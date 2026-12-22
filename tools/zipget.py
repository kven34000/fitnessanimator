# zipget.py outdir names.txt files... : my generator prompts in time order get the names in order
import re,sys,json,subprocess,os
out,nf,*F=sys.argv[1:]; N=open(nf).read().split(); it={}
for f in F:
    for blk in re.split(r'\n  - identifier: ',open(f).read())[1:]:
        i=blk.split('\n')[0].strip(); p=re.search(r'\n\s+prompt: "?(.*)',blk)
        if not p: continue
        p=p.group(1)
        if not (re.match(r'Animation keyframe sheet of|Props\. Flat|Character sheet of eight DIFF|Panoramic anime background',p) or 'straight front view, no people, no animals' in p): continue
        u=re.search(r'\n    url: "?([^"\n]+)',blk); cr=re.search(r'credits: (\d+)',blk); t=re.search(r'createdAt: "?([^"\n]+)',blk).group(1)
        it[i]=(t,i,p,u and u.group(1),cr and cr.group(1))
L=sorted(it.values()); print(len(L),len(N))
import datetime
if '--list' in os.environ.get('Z',''):
    for k,(t,i,p,u,c) in enumerate(L): print(k,N[k] if k<len(N) else '-',t[11:19],bool(u),c,p[:90].replace('Animation keyframe sheet of',''),'|',re.sub(r'.*(1\) .{40}).*',r'\1',p)[:42])
    sys.exit()
ids=json.load(open(out+'/ids.json')); pr=json.load(open(out+'/prompts.json')) if os.path.exists(out+'/prompts.json') else {}
for (t,i,p,u,c),n in zip(L,N):
    pr[n]=p
    if ids.get(n)==i: continue
    if not u: print('wait',n); continue
    if c and int(c)>0: print('PAID',n,c)
    subprocess.run(['curl','-sSL','-o',f'{out}/{n}.png',u]); ids[n]=i
json.dump(ids,open(out+'/ids.json','w'),indent=1); json.dump(pr,open(out+'/prompts.json','w'),indent=1,ensure_ascii=False)
