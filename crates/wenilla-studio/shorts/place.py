# place.py out.png  "take mark x y yaw d exposure minute" ...: a figure standing somewhere, to see whether the ground is flat
import sys,subprocess,os,hashlib
sys.path.insert(0,'.')
import here
from concurrent.futures import ThreadPoolExecutor
from deep import *
from reel import tab
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; L=[a.split() for a in sys.argv[2:]]
def one(a):
    t,mk,x,y,yaw,d,e,mi=a[0],a[1],*map(float,a[2:8]); o='sp/'+hashlib.md5(' '.join(a).encode()).hexdigest()[:10]
    if not os.path.exists(o+'.png'):
        c={'mark':mk,'seconds':.1,'samples':1,'exposure':e,'minute':int(mi),'hide':['Lens','Pippa'],'from':2.,'key':[key(0,**at('X',d,yaw,.8,54,(0,0,1.5)))],'guest':[m1('X',11894,x,y,yaw,1.)]+[m1(f'r{j}',4259,*pt(x,y,yaw,-3.,(j-1.5)*2.4),yaw) for j in range(4)]}
        open(o+'.toml','w').write('\n'.join(f'{k} = {tab(v)}' for k,v in c.items())+'\n')
        subprocess.run([here.FILM,f'takes/{t}.take',o+'.toml',o+'.mp4','--size','240x426','--fps','24'],stdout=open(o+'.log','w'),stderr=subprocess.STDOUT); subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.mp4','-frames:v','1',o+'.png'])
    return o
for d in ('scout','sp'): os.makedirs(d,exist_ok=True)
with ThreadPoolExecutor(2) as p: R=list(p.map(one,L))
C=8; F=ImageFont.load_default(18); im=Image.new('RGB',(C*240,((len(L)+C-1)//C)*426)); d=ImageDraw.Draw(im)
for n,(a,o) in enumerate(zip(L,R)):
    x,y=(n%C)*240,(n//C)*426
    if os.path.exists(o+'.png'): im.paste(Image.open(o+'.png').convert('RGB').resize((240,426)),(x,y))
    d.text((x+4,y+2),f'{n} '+' '.join(a[2:5]),font=F,fill='yellow',stroke_width=2,stroke_fill='black')
im.save(out)
