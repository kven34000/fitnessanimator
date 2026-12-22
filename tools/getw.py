# getw.py <creations_wait json file> id=name ... : save finished pictures, note ids
import json,sys,subprocess
D='/home/claude/an/art'; J=json.loads(open(sys.argv[1]).read()); ids=json.load(open(D+'/ids.json')); m=dict(a.split('=') for a in sys.argv[2:])
for r in J['results']:
    n=m[r['identifier']]; subprocess.run(['curl','-sSL','-o',f'{D}/{n}.png',r['results']['url']]); ids[n]=r['identifier']; print(n,r['status'])
json.dump(ids,open(D+'/ids.json','w'),indent=1)
