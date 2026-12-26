# deep.py: shots written line by line, for the raid explanations and the deep lore
from epic import *
import copy,re
P11=S+'/takes/cast11.take'; P12=S+'/takes/cast12.take'; P13=S+'/takes/cast13.take'
NX=lambda m,**k: {**TK('nax2',m),'exposure':1.5,**k}; M2=lambda m,**k: {**TK('mc2',m),'exposure':1.3,**k}; B2=lambda m,**k: {**TK('bwl2',m),'exposure':1.5,**k}; O2=lambda m,**k: {**TK('old2',m),'exposure':1.3,**k}
KT_={**NKT,'exposure':.95}; KX,KY,KZ=3746.,-5113.,142.5
WX,WY=6470.,-4180.                       # a frozen lake in Winterspring, flat
SNW=lambda **k: {**HOLD,'exposure':1.25,'minute':1160,**k}
FD=lambda **k: {**OUT,'exposure':1.4,**k}  # anywhere outdoors in the Eastern Kingdoms
def fr(who,yaw,d,off=0,h=.3,f=50,lz=1.6,lf=0,ls=0):   # a camera in front of somebody who faces yaw; lf, ls move the aim forward and aside
    x,y=pt(0,0,yaw,lf,ls); return at(who,d,(yaw+off)%360,h,f,(round(x,3),round(y,3),lz))
def sh(w,k0,to=None,guest=(),scene=None,tt=None,ts=120.,tc='FFD100',tw=None,ty=.09,te=None,snd=None,tail=0.,**k):
    if scene is EY: guest=[EYEB(k0['angle'])]
    return dict(w=w,k0=k0,to=to or {},guest=list(guest),scene=scene,tt=tt,ts=ts,tc=tc,tw=tw,ty=ty,te=te,snd=snd,tail=tail,k=k)
def line(r,T,id,gap,*shots,end=None):
    a=r.say(id,gap=gap); E=end(r) if end else r.t
    if end: r.end=E
    st=[a-.1 if r.lists['cut'] else 0.]+[r.word(id,s['w'],a)-.05 for s in shots[1:]]; en=st[1:]+[E]
    for s,b,e in zip(shots,st,en):
        if e-b<.45: print(f'!! {id}: shot at {s["w"]!r} lasts {e-b:.2f} s')
        L=e-b+.05; k={x:(v(L) if callable(v) else v) for x,v in s['k'].items()}; to=dict(distance=s['k0']['distance']*.8) if not s['to'] else s['to']
        r.cut(b,push(L,s['k0'],to),guest=s['guest'],**{**s['scene'],**k})
        if s['tt']: t0=b+.08 if s['tw'] is None else r.word(id,s['tw'],a); T(t0,(e-.05 if s['te'] is None else min(e-.05,t0+s['te'])),s['tt'],s['ts'],s['ty'],s['tc'])
        if s['snd']: r.snd(b+.02,f'props/snd/{s["snd"][0]}.wav',s['snd'][1])
    return a
def go2(g,a,v): return lambda L: [ (gof if g.get('floor') else go)(g,a,v*L,L) ]
def goes(gs,a,v): return lambda L: [ (gof if g.get('floor') else go)(g,a,v*L,L) for g in gs ]
ICEL=lambda w,b=1.,p=(1.8,1.4,2.8),rng=10.: [lamp(w,(1.*b,2.*b,4.*b),p,rng)]
WRM=lambda w,b=1.,p=(1.8,1.2,2.6),rng=8.: [lamp(w,(2.8*b,1.9*b,1.1*b),p,rng)]
_word=Reel.word
def word(r,id,n,at):   # 'ice~-.4' is .4 s before the word 'ice'
    if isinstance(n,str) and '~' in n: n,o=n.split('~'); return word(r,id,n,at)+float(o)
    return word_(r,id,n,at)
def word_(r,id,n,at):   # a word by its number, or by its spelling: 'ice', or 'you:2' for the second time it is said
    if isinstance(n,str):
        n,_,k=n.partition(':'); W=[re.sub(r"[^a-z0-9']",'',w[0].lower()) for w in tomllib.load(open(f'{r.d}/voice/{id}.toml','rb'))['words']]
        ix=[i for i,w in enumerate(W) if w==n.lower()]
        if len(ix)<int(k or 1): raise SystemExit(f'{id}: no word {n!r} {k} in {" ".join(W)}')
        n=ix[int(k or 1)-1]
    return _word(r,id,n,at)
Reel.word=word
FALLS={**TK('mara','falls'),'exposure':1.25}; FX,FY,FZ=288.,8.,-121.   # under the water, Maraudon
QUEEN={**TK('mara','queen'),'exposure':1.2,'hide':['Princess Theradras','Pippa','Lens','Theradrim Guardian','Theradrim Shardling']}
EY={**TK('aq','cthun'),'exposure':1.5,'hide':["Eye of C'Thun",'Pippa','Lens']}
EYEB=lambda yaw: g1('E',"Eye of C'Thun",S+'/takes/aq.take',-8579.,1986.,yaw,100.3,scale=1.); EYE=spot(-8579,1986,112,58,217,-2,50)
BX,BY=-8118.,-1633.; BUR=lambda **k: {**OUT,'exposure':1.35,'minute':720,**k}        # Burning Steppes
DX,DY=-11200.,-3020.; DRA=lambda **k: {**OUT,'exposure':1.7,'minute':720,**k}        # red ground, Blasted Lands
GX,GY=-8215.,1455.; GAT=lambda **k: {**HOLD,'exposure':1.1,'minute':720,**k}          # before the gates of Ahn'Qiraj
TT=lambda j,x,y,yaw,sc=1.6: m1(f't{j}',(40,140,1125)[j%3],x,y,yaw,sc)
EL=lambda j,x,y,yaw: m1(f'e{j}',(12231,12110,8716,5489)[j%4],x,y,yaw,1.)
