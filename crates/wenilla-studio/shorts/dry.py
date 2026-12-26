import sys,tomllib,json,os,shutil,re
n=sys.argv[1]; d=n+'_dry'; os.makedirs(d+'/voice',exist_ok=True); s=tomllib.load(open(n+'/script.toml','rb'))
for l in s['line']:
    w=l['text'].split(); t=.32; o=[]
    for x in w: o.append(f'[{json.dumps(x)}, {t:.2f}, {t+.3:.2f}]'); t+=.36
    f=open(f"{n}/voice/{l['id']}.toml",'rb') if False else None
    open(f"{d}/voice/{l['id']}.toml",'w',encoding='utf8').write(f'seconds = {t+.2:.2f}\nwords = [{", ".join(o)}]\n')
m=open(n+'/make.py',encoding='utf8').read().replace(f"begin('{n}')",f"begin('{d}')"); open(d+'/make.py','w',encoding='utf8').write(m)
