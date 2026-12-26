# props.py: the game's own fonts, icons and explored zone maps as files. Output is Blizzard's: never committed.
import subprocess,csv,sys,os,io
from PIL import Image
import here
for d in ('fonts','dbc','tmp','snd','gd','item'): os.makedirs('props/'+d,exist_ok=True)
def ex(*a): return subprocess.run([here.EXTRACT,here.data(),*a],capture_output=True,text=True)
def dbc(n):
    f=f'props/dbc/{n}.csv'
    if not os.path.exists(f):
        r=ex('dbc','DBFilesClient\\'+n+'.dbc',f)
        if not os.path.exists(f): print(n,r.stderr[-300:]); return []
    return list(csv.DictReader(open(f,encoding='utf8')))
def blp(p,o):
    if not os.path.exists(o): 
        r=ex('blp',p,o)
        if not os.path.exists(o): print('no',p,r.stderr[-200:])
    return o
import struct
def raw(n):
    f=f'props/dbc/{n}.dbc'
    if not os.path.exists(f): ex('extract','DBFilesClient\\'+n+'.dbc',f)
    b=open(f,'rb').read(); _,rows,cols,size,strs=struct.unpack('<4s4I',b[:20]); st=b[20+rows*size:]
    text=lambda o: st[o:st.index(b'\0',o)].decode('latin1')
    return [struct.unpack('<%dI'%cols,b[20+i*size:20+i*size+cols*4]) for i in range(rows)],text
fl=lambda u: struct.unpack('<f',struct.pack('<I',u))[0]
def zone(name):
    """The zone's map with everything discovered, and world (x, y) -> map (0..1, 0..1)."""
    W=Image.new('RGBA',(1024,768))
    for i in range(12): W.paste(Image.open(blp(f'Interface\\WorldMap\\{name}\\{name}{i+1}.blp',f'props/tmp/{name}{i+1}.png')).convert('RGBA'),((i%4)*256,(i//4)*256))
    rows,t=raw('WorldMapArea'); a=next(r for r in rows if t(r[3]).lower()==name.lower()); l,r_,top,bot=map(fl,a[4:8])
    rows,t=raw('WorldMapOverlay')
    for o in rows:
        if o[1]!=a[0] or not t(o[8]): continue
        n,w,h,x,y=t(o[8]),*o[9:13]; k=1
        for j in range(-(-h//256)):
            for i in range(-(-w//256)):
                f=blp(f'Interface\\WorldMap\\{name}\\{n}{k}.blp',f'props/tmp/{name}_{n}{k}.png'); k+=1
                if os.path.exists(f):
                    p=Image.open(f).convert('RGBA'); p=p.crop((0,0,min(p.width,w-i*256),min(p.height,h-j*256))); W.alpha_composite(p,(x+i*256,y+j*256))
    return W.crop((0,0,1002,668)),(lambda x,y:((l-y)/(l-r_),(top-x)/(top-bot)))
def icon(display,out):
    r=next(r for r in dbc('ItemDisplayInfo') if list(r.values())[0]==str(display)); n=next(v for v in r.values() if v.upper().startswith(('INV_','SPELL_','ABILITY_')))
    return blp(f'Interface\\Icons\\{n}.blp',out)
if __name__=='__main__':
    for f in('FRIZQT__','MORPHEUS','SKURRI'): 
        if not os.path.exists(f'props/fonts/{f}.TTF'): ex('extract',f'Fonts\\{f}.TTF',f'props/fonts/{f}.TTF')
    print(*os.listdir('props/fonts'))

from PIL import ImageFont,ImageDraw,ImageFilter
def sound(name,path):
    o='props/snd/'+name; os.makedirs('props/snd',exist_ok=True)
    if not os.path.exists(o):
        r=ex('extract',path,o)
        if not os.path.exists(o): print('no sound',path,r.stderr[-150:])
    return o
def font(n,s):
    f=f'props/fonts/{n}.TTF'
    if not os.path.exists(f): ex('extract',f'Fonts\\{n}.TTF',f)
    return ImageFont.truetype(f,s)
def shadowed(d,xy,t,f,fill,o=3,**k): d.text((xy[0]+o,xy[1]+o),t,font=f,fill=(0,0,0,220),**k); d.text(xy,t,font=f,fill=fill,**k)
def wrap(d,t,f,w):
    out=[]; cur=''
    for x in t.split():
        if d.textlength((cur+' '+x).strip(),font=f)>w: out.append(cur); cur=x
        else: cur=(cur+' '+x).strip()
    return out+[cur]
GEN=(255,192,192); GUILD=(64,255,64); RAID=(255,127,0); WARN=(255,72,0); SAY=(255,255,255); YELL=(255,64,64); WHISPER=(255,128,255); SYSTEM=(255,255,0); LOOT=(0,170,0)
def chat(lines,out,w=1000,size=40,rows=9):
    """lines: (text, colour); the last ones show, as the game's chat box does."""
    f=font('ARIALN',size); im=Image.new('RGBA',(w,int(rows*size*1.22)+24),(0,0,0,96)); d=ImageDraw.Draw(im); all_=[]
    for t,c in lines:
        for i,l in enumerate(wrap(d,t,f,w-40)): all_.append((l,c))
    for i,(l,c) in enumerate(all_[-rows:]): shadowed(d,(18,im.height-12-(len(all_[-rows:])-i)*size*1.22),l,f,c+(255,))
    im.save(out); return out
def quest(title,body,out,button='Accept',portrait=None,scale=2.4,tail=()):
    P='Interface\\QuestFrame\\UI-QuestGreeting-'; im=Image.new('RGBA',(384,512))
    for n,x,y in(('TopLeft',0,0),('TopRight',256,0),('BotLeft',0,256),('BotRight',256,256)): im.paste(Image.open(blp(P+n+'.blp',f'props/tmp/qg{n}.png')).convert('RGBA'),(x,y))
    im=im.resize((int(384*scale),int(512*scale)),Image.LANCZOS); d=ImageDraw.Draw(im); s=scale; q=lambda v:int(v*s)
    if portrait:
        p=Image.open(portrait).convert('RGBA').resize((q(60),q(60)),Image.LANCZOS); m=Image.new('L',p.size,0); ImageDraw.Draw(m).ellipse((0,0,p.width-1,p.height-1),fill=255); base=Image.new('RGBA',im.size); base.paste(p,(q(8),q(7)),m); im=Image.alpha_composite(base,im); d=ImageDraw.Draw(im)
    d.text((q(28),q(84)),title,font=font('MORPHEUS',q(24)),fill=(40,18,0,255),stroke_width=1,stroke_fill=(40,18,0,255)); y=q(118); f=font('FRIZQT__',q(18))
    for para in body:
        for l in wrap(d,para,f,q(272)): d.text((q(28),y),l,font=f,fill=(30,16,4,255)); y+=q(22)
        y+=q(9)
    for t in tail: d.text((q(28),y),t,font=font('FRIZQT__',q(19)),fill=(110,16,0,255)); y+=q(26)
    im=im.crop((0,0,q(352),q(442))); im.save(out); return out
def route(name,pts,out,n=12,crop=None,dot=None,marks=()):
    """The zone's map with a dotted red way growing over it: n pictures. pts, marks in world yards."""
    W,at=zone(name); W=W.resize((W.width*2,W.height*2),Image.LANCZOS); p=[(at(x,y)[0]*2004,at(x,y)[1]*1336) for x,y in pts]
    seg=[((b[0]-a[0])**2+(b[1]-a[1])**2)**.5 for a,b in zip(p,p[1:])]; tot=sum(seg); step=13; dots=[]
    t=0
    while t<=tot:
        u=t
        for (a,b),l in zip(zip(p,p[1:]),seg):
            if u<=l: dots.append((a[0]+(b[0]-a[0])*u/l,a[1]+(b[1]-a[1])*u/l)); break
            u-=l
        t+=step
    c=crop or (0,0,2004,1336); files=[]
    for k in range(n+1):
        im=W.copy(); d=ImageDraw.Draw(im)
        for x,y in dots[:max(1,int(len(dots)*k/n))]: d.ellipse((x-6,y-6,x+6,y+6),fill=(60,0,0,255)); d.ellipse((x-4.5,y-4.5,x+4.5,y+4.5),fill=(255,40,20,255))
        for m in marks:
            if k>=m.get('at',0)*n:
                x,y=at(*m['p'])[0]*2004,at(*m['p'])[1]*1336
                if m.get('icon'): i=Image.open(m['icon']).convert('RGBA'); i=i.resize((m['w'],i.height*m['w']//i.width),Image.LANCZOS); im.alpha_composite(i,(int(x-i.width/2),int(y-i.height/2)))
                if m.get('cross'):
                    for w,cl in((16,(60,0,0,255)),(9,(255,40,20,255))): d.line((x-20,y-20,x+20,y+20),fill=cl,width=w); d.line((x-20,y+20,x+20,y-20),fill=cl,width=w)
                if m.get('text'): shadowed(d,(x+m.get('dx',30),y-20),m['text'],font('FRIZQT__',34),(255,255,255,255),o=2,stroke_width=3,stroke_fill=(0,0,0,255))
        im=im.crop(c); o=f'{out}{k:02}.png'; im.convert('RGB').save(o); files.append(o)
    return files
