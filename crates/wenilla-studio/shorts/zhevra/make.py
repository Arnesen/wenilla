import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('zhevra')
mus(za=r'ZoneMusic\BarrenDry\DayBarrenDry01',zb=r'ZoneMusic\BarrenDry\DayBarrenDry02',zc=r'ZoneMusic\BarrenDry\NightBarrenDry01')
fx(hit=r'Creature\Horse\mHorseDeathA' if 0 else r'Creature\Horse\mHorseAttackA',bird=r'Creature\TallStrider\TallStriderAttackA')
HI=['Lens','Pippa','Sickly Gazelle','Zhevra Runner','Fleeting Plainstrider','Sunscale Screecher','Adder']
PL=Q('horde','plains',minute=990,exposure=1.25,hide=HI); DU=Q('horde','plains',minute=1125,exposure=1.45,hide=HI); CR=Q('horde','cross',exposure=1.15)
X,Y=-804.,-2512.
ZV=lambda n,x,y,yaw,m=6087: m1(n,m,x,y,yaw); BD=lambda n,x,y,yaw,s=1.: m1(n,1284,x,y,yaw,s)
G0=lambda yaw=60: GR(X,Y,yaw); M0=lambda yaw=60: MO(X+.4,Y-2.1,yaw); GM=lambda: [G0(),M0()]
for d,n in((7295,'hoof'),(6633,'beak')): props.icon(d,f'props/gd/{n}.png')
def count(t0,t1,n,of,ic): r.add('picture',at=t0,until=t1,file=f'../props/gd/{ic}.png',x=.5,y=.15,width=.17); T(t0,t1,f'{n} / {of}',110.,.224,'FFFFFF')
gt=lambda i,a,d=2.2,e=None,k=.84,gap=.2,s=PL: (lambda b: (r.say(i,'Grosh',gap=gap),talk(r,b-.05,r.t,'Grosh',a,d,g=GM(),to='Morticus',scene=s,e=e,k=k)))(r.t)
mt=lambda i,a,d=2.,gap=.3,k=.86,s=PL,**x: (lambda b: (r.say(i,'Morticus',gap=gap),talk(r,b-.05,r.t,'Morticus',a,d,g=GM(),scene=s,k=k,**x)))(r.t)
# 0
r.say('z0','Grosh',at=.1,gap=.3)
r.cut(0,push(r.t,at('Grosh',5.2,58,.5,54,(0,-.4,1.4)),dict(distance=4.)),guest=GM(),act=[em('Grosh',.1,4)],gaze=[look('Morticus','Grosh')],**PL); T(0,r.t-.05,'FOUR HOOVES',140.,.1); T(.4,r.t-.05,'A complete guide',60.,.158,'FFFFFF'); r.snd(.1,'props/snd/accept.wav',-4)
a=r.say('z1','Morticus',gap=.35); w=W(r,'z1',a,'And'); w2=W(r,'z1',a,'So')
talk(r,a-.1,w-.05,'Morticus',56,2.3,g=GM(),to='Grosh',scene=PL)
r.cut(w-.05,push(w2-w,at('Z',5.,150,.1,48,(0,0,.9)),dict(distance=4.)),guest=[ZV('Z',X,Y,60)],**PL)
talk(r,w2-.05,r.t,'Morticus',64,1.8,g=GM(),scene=PL)
# 1 the beaks
S2=a=r.say('z2','Morticus',gap=.3); w=W(r,'z2',a,'First')
r.cut(a-.1,push(w-a+.1,at('Sergra Darkthorn',5.4,42,.5,54,(0,0,1.4)),dict(distance=4.2)),act=[em('Sergra Darkthorn',.4,1)],**CR); pin(r,a+.3,w-.1,'Sergra Darkthorn','SERGRA DARKTHORN',2.5)
r.cut(w-.05,push(r.t-w,at('Sergra Darkthorn',2.6,42,.1,48,(0,0,1.)),dict(distance=2.3)),**CR)
scroll(r,w,r.t-.05,'Plainstrider Menace',["Hunt the plainstriders, and bring 7 beaks to Sergra Darkthorn at the Crossroads."],('Level 10 or higher','Horde only','Beaks sold separately'),'props/gd/f_sergra.png')
b=r.t; r.say('z3','Grosh',gap=.25)
r.cut(b-.05,push(r.t-b,at('Grosh',5.4,150,1.3,54,(.9,.4,.9)),dict(distance=4.6)),guest=[GR(X-1.6,Y,20),BD('B',X+.9,Y+.5,120)],act=[fall('B'),em('Grosh',.15,25)],gaze=[look('Grosh','B',tilt=-20.)],**PL); r.snd(b,'props/snd/bird.wav',-9); count(b+.1,r.t-.05,0,7,'beak')
b=r.t; r.say('z4','Morticus',gap=.75)
r.cut(b-.05,push(r.t-b,at("B's head",2.9,120,.0,46,(0,0,0)),dict(distance=1.6)),guest=[BD('B',X,Y,60)],**PL)
# 2 the hooves
S5=a=r.say('z5','Morticus',gap=.35); w=W(r,'z5',a,'So'); w2=W(r,'z5',a,'and',1) if 0 else W(r,'z5',a,'find')-.25
r.cut(a-.1,push(w-a+.1,at('Sergra Darkthorn',3.,60,.3,48,(0,0,1.35)),dict(distance=2.5)),act=[em('Sergra Darkthorn',.2,25)],**CR)
r.cut(w-.05,push(w2-w,at('Grosh',6.2,100,1.1,56,(0,0,1.2)),dict(distance=6.6)),guest=[GR(X-20,Y,0)],path=[run('Grosh',(0,X-20,Y),(w2-w+.2,X-20+6.6*(w2-w),Y))],**PL)
way(r,w,w2-.05,'Barrens',[(-482,-2670),(-600,-2640),(-700,-2560),(-804,-2512)],[dict(p=(-482,-2670),text='The Crossroads',dx=20),dict(p=(-804,-2512),cross=1,at=.9)])
r.cut(w2-.05,push(r.t-w2,at('Z',7.,130,1.,54,(0,0,1.)),dict(distance=5.6)),guest=[ZV('Z',X-8,Y,0)],path=[run('Z',(0,X-8,Y),(r.t-w2+.2,X-8+5.5*(r.t-w2),Y+1.))],**PL)
def dead(b,n,a_,d,sd=0,h=1.6):
    P=[(X+1.3,Y+.5)]+[(X+1.+2.6*math.cos(j*2.1+sd)+.5*j,Y+2.6*math.sin(j*2.1+sd)+.3*j) for j in range(1,n)]
    r.cut(b-.05,push(r.t-b,at('Grosh',d,a_,h,55,(.8,.3,.8)),dict(distance=d*.86)),guest=[GR(X-.9,Y,25)]+[ZV(f'd{j}',p[0],p[1],(120+j*77)%360) for j,p in enumerate(P)],act=[fall(f'd{j}') for j in range(n)]+[dict(who='Grosh',at=-3.,stand=8),dict(who='Grosh',at=.35,stand=0),em('Grosh',.6,5)],**PL); count(b+.1,r.t-.05,0,4,'hoof')
b=r.t; r.say('z6','Grosh',gap=.15); dead(b,1,150,5.2); r.snd(b,'props/snd/hit.wav',-10)
mt('z7',58,1.9,gap=.15)
b=r.t; r.say('z8','Grosh',gap=.15); dead(b,3,120,6.4,1.,2.2); r.snd(b,'props/snd/hit.wav',-10)
b=r.t; r.say('z9','Morticus',gap=.6)
F=[(X+2.4*math.sqrt(j+1.)*math.cos(j*2.4),Y+2.4*math.sqrt(j+1.)*math.sin(j*2.4)) for j in range(16)]
r.cut(b-.05,push(r.t-b,at('Grosh',11.,150,4.,58,(0,0,.6)),dict(distance=14.,height=6.)),guest=[GR(X,Y,150)]+[ZV(f'd{j}',p[0],p[1],(j*77)%360) for j,p in enumerate(F)],act=[fall(f'd{j}') for j in range(16)],**PL)
# 3 on what
S10=a=r.say('z10','Morticus',gap=.35); w=W(r,'z10',a,'On')
r.cut(a-.1,push(w-a+.1,at('Z',4.8,95,.2,50,(0,0,.7)),dict(distance=4.)),guest=[ZV('Z',X-8,Y,0)],path=[run('Z',(0,X-8,Y),(w-a+.3,X-8+7.*(w-a+.1),Y))],**PL)
talk(r,w-.05,r.t,'Morticus',62,1.7,g=GM(),to='Grosh',scene=PL)
gt('z11',56,2.1,e=6); mt('z12',60,1.6,gap=.6,k=.9)
# 4 nowhere else to be
S13=a=r.say('z13','Morticus',gap=1.); w=W(r,'z13',a,'The'); w2=W(r,'z13',a,'Somebody'); w3=W(r,'z13',a,'And')
HS=lambda: [GR(X,Y,120),MO(X+1.4,Y-1.6,120)]; SI=[dict(who='Grosh',at=-3.,stand=1),dict(who='Morticus',at=-3.,stand=1)]
r.cut(a-.1,push(w-a+.1,at('Grosh',4.4,120,.4,50,(.6,-.7,.7)),dict(distance=3.8)),guest=HS(),act=SI,**DU); T(a+.2,w-.1,'LEVEL THIRTEEN',124.,.09,'FFFFFF')
HP=lambda l,f: (X-.5*f+.87*l,Y+.87*f+.5*l)
HZ=lambda T_: ([ZV(f'h{j}',*HP(5.+2.6*j,13.+(j%3)*3.),210) for j in range(6)],[run(f'h{j}',(0,*HP(1.+2.6*j,13.+(j%3)*3.)),(T_,*HP(1.+2.6*j-2.3*T_,13.+(j%3)*3.))) for j in range(6)])
g,p=HZ(w2-w+.3); r.cut(w-.05,push(w2-w,at('Grosh',7.5,300,1.5,56,(.6,-.7,1.2)),dict(distance=6.6)),guest=HS()+g,path=p,act=SI,**DU)
r.cut(w2-.05,push(w3-w2,at('Grosh',4.6,140,.5,50,(.6,-.7,.8)),dict(distance=4.1)),guest=HS(),act=SI,**DU)
q=[('Hurgan','where is mankriks wife'),('Skarn','south'),('Tahomo','just look for the hut'),('Hurgan','which hut'),('Bigbull','can someone check for mankriks wife too')]
L=[]; n=len(q)
for i,(who,t) in enumerate(q):
    L.append((f'[General - The Barrens] [{who}]: {t}',props.GEN)); f=f'props/gd/zhevra_c{i}.png'; props.chat(L,f); st=.42; r.add('picture',at=w2+.1+i*st,until=w2+.1+(i+1)*st if i<n-1 else w3-.05,file='../'+f,x=.5,y=.78,width=.94); r.snd(w2+.1+i*st,'props/snd/whisper.wav',-14)
g,p=HZ(r.t-w3+.3); r.cut(w3-.05,push(r.t-w3,at('Grosh',7.,296,1.7,58,(.6,-.7,1.3)),dict(distance=10.,height=3.)),guest=HS()+g,path=p,act=SI,**DU)
# 5 count the legs
S14=a=r.say('z14','Morticus',gap=.35); w=W(r,'z14',a,'Find'); w2=W(r,'z14',a,'And')
talk(r,a-.1,w-.05,'Morticus',58,2.1,g=GM(),scene=PL)
GZ=lambda: [GR(X-2.,Y+.4,10),ZV('Z',X+.6,Y+.8,150)]
r.cut(w-.05,push(r.t-w,at('Z',7.8,130,1.1,54,(-1.3,0,1.)),dict(distance=6.7)),guest=GZ(),gaze=[look('Grosh','Z')],**PL)
a=r.say('z15','Grosh',gap=.9); ws=[W(r,'z15',a,x) for x in('One','Two','Three','Four')]
r.cut(a-.1,push(ws[3]-a,at('Z',3.4,120,-.5,50,(0,0,.55)),dict(distance=2.9)),guest=GZ(),**PL)
for i,x in enumerate(ws): T(x,ws[i+1]-.04 if i<3 else r.t-.1,str(i+1),230.,.12)
r.cut(ws[3]-.1,push(r.t-ws[3]+.1,at("Grosh's head",2.6,60,.05,46,(0,0,-.2)),dict(distance=2.1)),guest=[GR(X-2.,Y+.4,60)],act=[em('Grosh',.0,4)],**PL); r.snd(r.t-.35,'props/snd/hit.wav',-6)
b=r.t; r.say('z16','Grosh',gap=.3); r.end=r.t+1.7
r.cut(b-.05,push(r.end-b,at('Grosh',7.2,100,1.6,52,(1.3,.3,.7)),dict(distance=6.)),guest=[GR(X-.9,Y,25),ZV('Z',X+1.3,Y+.5,120)],act=[fall('Z'),dict(who='Grosh',at=-3.,stand=8)],gaze=[look('Grosh','Z',tilt=-15.)],**PL); close(r,T,r.t,'0 / 4',s=230.)
music(r,0,S5,'za',-12,.1,.5); music(r,S5,S13-S5,'zb',-12); music(r,S13,S14-S13,'zc',-8,.3,.8); music(r,S14,r.end-S14,'za',-12,.3,.9)
r.write()
