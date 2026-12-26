# look.py out ids...: small still pictures of creature models by display id, side by side
import sys,subprocess,os
sys.path.insert(0,'.')
import here
from concurrent.futures import ThreadPoolExecutor
from epic import *
from reel import tab
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; ids=[a.split(':') for a in sys.argv[2:]]
def one(a):
    i=int(a[0]); sc=float(a[1]) if len(a)>1 else 1.; o=f'sg/{i}'
    if os.path.exists(o+'.png'): return
    c=dict(take='',mark='hold',seconds=.1,samples=1,exposure=1.3,minute=720,hide=['Lens','Pippa'],**{'from':2.}); c.pop('take')
    c['key']=[key(0,**at('X',5.*sc,180,.2,50,(0,0,1.3*sc)))]; c['guest']=[m1('X',i,HX,HY,180,1.)]
    open(o+'.toml','w').write('\n'.join(f'{json.dumps(k) if k=="from" else k} = {tab(v)}' for k,v in c.items()).replace('"from"','from')+'\n')
    subprocess.run([here.FILM,'takes/kal.take',o+'.toml',o+'.mp4','--size','240x426','--fps','24'],stdout=open(o+'.log','w'),stderr=subprocess.STDOUT); subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.mp4','-frames:v','1',o+'.png'])
for d in ('scout','sg'): os.makedirs(d,exist_ok=True)
with ThreadPoolExecutor(3) as p: list(p.map(one,ids))
C=10; F=ImageFont.load_default(26); im=Image.new('RGB',(C*200,((len(ids)+C-1)//C)*355)); d=ImageDraw.Draw(im)
for n,a in enumerate(ids):
    x,y=(n%C)*200,(n//C)*355
    if os.path.exists(f'sg/{a[0]}.png'): im.paste(Image.open(f'sg/{a[0]}.png').convert('RGB').resize((200,355)),(x,y))
    d.text((x+4,y+2),a[0],font=F,fill='yellow',stroke_width=2,stroke_fill='black')
im.save(out)
