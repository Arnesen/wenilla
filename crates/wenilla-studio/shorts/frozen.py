# frozen.py: the cuts of a film whose camera ought to move and did not
import json,glob,tomllib,sys,os
for n in sys.argv[1:]:
    e=tomllib.load(open(os.path.dirname(n)+'/edit.toml','rb')); live={}
    bad=0; tot=0
    for f in glob.glob(n+'.shots/*.track'):
        if '.part' in f: continue
        try: d=json.load(open(f)); s=tomllib.load(open(f[:-5]+'toml','rb'))
        except Exception: continue
        K=s['key']; F=d['frames']; tot+=1
        if len(K)<2 or not F: continue
        k=['look','distance','angle','height']
        if all(K[0][x]==K[-1][x] for x in k): continue
        a,b=F[0]['eye'],F[-1]['eye']
        if max(abs(x-y) for x,y in zip(a,b))<.004: bad+=1; print('  still:',s.get('mark'),s['take'] if 'take' in s else '',round(s['seconds'],2),K[0].get('around'))
    print(n,tot,'shots,',bad,'frozen')
