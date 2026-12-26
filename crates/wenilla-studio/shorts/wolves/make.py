import sys; sys.path.insert(0,'.')
from kit20 import *
import math
P11=S+'/takes/cast11.take'
r=begin('wolves'); T=titles(r)
mus(wa=r'Musical Moments\haunted\haunted01',wb=r'Musical Moments\Sacred\Sacred02',wc=r'Musical Moments\battle\battle05',wd=r'Musical Moments\spooky\spooky01-moment',we=r'Musical Moments\gloomy\gloomy01')
fx(howl=r'Creature\Worgen\mWorgenAggroA',stab=r'Doodad\BellTollAlliance',loot=r'Interface\LootCoinSmall')
DU={**OUT,'exposure':1.75,'minute':1220}; EL={**WALL,'exposure':1.3,'minute':1140}; EX,EY=2250.,-2550.
VE=lambda x,y,yaw,z=0,**k: g1('V','Velinde Starsong',P11,x,y,yaw,z,**k)
JI=lambda x,y,yaw,z=0,**k: g1('J','Jitters',P11,x,y,yaw,z,**k)
W_=lambda n,x,y,yaw,z=0,**k: g1(n,('Nightbane Worgen','Nightbane Shadow Weaver')[sum(map(ord,n))%2],P11,x,y,yaw,z,**k)
v_=lambda n,i,x,y,yaw,z=0,f=P9,**k: g1(n,i,f,x,y,yaw,z,**k)
ca,sa=math.cos(math.radians(120)),math.sin(math.radians(120))
def el(f,s): return EX+f*ca-s*sa,EY+f*sa+s*ca
MN=lambda w='V',b=1.: [lamp(w,(1.8*b,2.2*b,3.4*b),(-.4,2.2,2.6),9.)]; WM=lambda w='V',b=1.: [lamp(w,(3.2*b,1.8*b,.8*b),(1.4,1.2,2.))]; RD=lambda w='V',b=1.: [lamp(w,(3.6*b,1.2*b,.6*b),(1.4,1.2,2.2),10.)]
FX,FY=-11094.,-950.; MX,MY,MZ=-11107.,-1162.,42.; GX,GY=-11086.,-480.; JX,JY,JZ=-10731.,337.,39.; JA=90; JB=29; GA=0; HZ=34.; FA_=0; BAX,BAY=-11103.,-490.
def item(t0,t1,f,text,y=.17):
    r.add('picture',at=t0,until=t1,file=f'../props/item/{f}.png',x=.5,y=y,width=.24); T(t0,t1,text,84.,y+.085,'FFFFFF'); r.snd(t0,'props/snd/loot.wav',-2)
# hook
r.t=.2; a=r.say('w0',gap=.5); w=r.word('w0',8,a)
r.cut(0,push(w+.05,at('w1',7.4,94,-.2,50,(0,0,1.8)),dict(distance=5.)),guest=[W_('w1',-10560.,-1185.,90),W_('w2',-10561.7,-1187.2,90),W_('w3',-10558.2,-1187.4,90)],act=[em('w1',.3,15)],light=MN('w1'),**DU); r.snd(.3,'props/snd/howl.wav',0)
HX,HY=-10560.,-1185.
r.cut(w-.05,push(r.t-w,at('V',5.6,6,.3,50,(0,.9,1.5)),dict(distance=4.6)),guest=[VE(HX,HY,0),JI(HX,HY+1.8,0)],light=[lamp('V',(2.4,2.2,2.4),(1.8,.9,2.4),8.)],**DU)
T(.1,w-.05,'A MISTAKE',150.,.09); T(w,r.t-.1,'TWO PEOPLE',140.,.09)
# velinde
S1=r.t; a=r.say('w1',gap=.45); w=r.word('w1',9,a); D=lambda n,f,s,sc=.42: g1(n,'Lord Kazzak',P8,*el(f,s),300,scale=sc)
r.cut(a-.1,push(w-a+.1,at('V',5.2,126,-.3,50),dict(distance=3.8)),guest=[VE(EX,EY,120)],light=MN(),**EL)
r.cut(w-.05,push(r.t-w,at('V',7.6,300,1.6,56,(-1.,1.7,1.6)),dict(distance=6.8)),guest=[VE(EX,EY,120),D('d1',4.4,-1.6),D('d2',5.4,1.8)],act=[dict(who='d1',at=.2,strike='V')],light=[lamp('d1',(3.6,1.4,.6),(1.,-1.,3.),12.)],shake=.3,**{**EL,'minute':1200})
T(a+.3,w-.05,'VELINDE',150.,.09,'C0D8FF')
a=r.say('w2',gap=.6); w=r.word('w2',4,a); w2=r.word('w2',10,a)
r.cut(a-.1,push(w-a+.1,at('V',4.6,124,.4,50,(0,0,1.1)),dict(distance=3.8)),guest=[VE(EX,EY,120)],act=[dict(who='V',at=-3.,stand=8)],light=MN(),**{**EL,'from':6.})
r.cut(w-.05,push(r.t-w,at('V',5.4,122,-.5,50,(0,0,1.9)),dict(distance=4.2)),guest=[VE(EX,EY,120)],act=[dict(who='V',at=.1,cast=2060,takes=4.)],light=MN(b=1.6),**EL)
item(w2-.25,r.t-.1,'scythe','THE SCYTHE OF ELUNE')
# the wolf men
S3=r.t; a=r.say('w3',gap=.55); w=r.word('w3',11,a); w2=r.word('w3',16,a)
r.cut(a-.1,push(w-a+.1,at('V',6.8,124,.6,54,(-.2,-.4,1.6)),dict(distance=5.8)),guest=[VE(EX,EY,120),W_('w1',*el(-1.8,1.7),120),W_('w2',*el(-1.8,-1.9),120)],act=[dict(who='V',at=.1,cast=686,takes=6.),em('w1',1.,15),em('w2',1.3,15)],light=MN(b=1.3),**EL); r.snd(a+1.,'props/snd/howl.wav',-2)
PK=[W_(f'w{j}',*el(-2.-1.7*(j//4),-3.+2.*(j%4)+(.8 if (j//4)%2 else 0)),120) for j in range(12)]; L=r.t-w2+.3
r.cut(w-.05,push(w2-w,at('V',10.,122,1.6,56,(0,-.6,1.6)),dict(distance=8.)),guest=[VE(EX,EY,120)]+PK,light=MN(b=1.2),**EL); T(w,w2-.05,'THIRTY',160.,.09)
r.cut(w2-.05,push(r.t-w2,at('d1',8.6,300,4.4,54,(.4,-.8,1.4)),dict(distance=7.4)),guest=[W_('w1',*el(0,0),120),W_('w2',*el(0,2.),120),D('d1',3.2,.9)],act=[dict(who='w1',at=.1,strike='d1'),dict(who='w2',at=.3,strike='d1'),dict(who='d1',at=.8,strike='w1')],light=RD('d1'),shake=.35,**{**EL,'minute':1200})
a=r.say('w4',gap=.55); w=r.word('w4',3,a); w2=r.word('w4',11,a); L=w2-w+.3
r.cut(a-.1,push(w-a+.1,at("V's head",2.2,108,.02,42,(0,0,-.05)),dict(distance=1.8)),guest=[VE(EX,EY,120)],light=MN(),**EL)
G4=[W_(f'w{j}',*el(1.8+1.6*(j//2),-1.+2.*(j%2)),120) for j in range(4)]
r.cut(w-.05,push(w2-w,at('V',5.4,300,1.,56,(-1.2,2.,1.4)),dict(distance=5.)),guest=[VE(EX,EY,120)]+G4,path=[run(g['who'],(0,*g['place'][:2]),(L,g['place'][0]+5.*L*ca,g['place'][1]+5.*L*sa)) for g in G4],light=MN(),**EL)
r.cut(w2-.05,push(r.t-w2,at('V',5.4,300,1.,56,(-1.2,2.,1.4)),dict(distance=6.)),guest=[VE(EX,EY,120)],light=MN(),**{**EL,'minute':1210}); T(w2,r.t-.1,'NEVER CAME BACK',110.,.09,'FF5040')
a=r.say('w5',gap=.55); w=r.word('w5',5,a)
r.cut(a-.1,push(w-a+.1,at('V',4.8,124,.2,50,(0,0,1.4)),dict(distance=3.8)),guest=[VE(EX,EY,120)],act=[em('V',.2,25)],light=MN(),**{**EL,'minute':1210})
r.cut(w-.05,push(r.t-w,at('V',9.6,122,1.8,56,(0,-.6,1.6)),dict(distance=11.5)),guest=[VE(EX,EY,120)]+PK+[W_(f'x{j}',*el(-7.4-1.7*(j//5),-4.+2.*(j%5)),120) for j in range(10)],act=[em(f'w{j}',.1*j,15) for j in range(12)],light=RD(),**{**EL,'minute':1210}); T(w,r.t-.1,'THEY KEPT COMING',106.,.09,'FF5040'); r.snd(w+.2,'props/snd/howl.wav',0)
a=r.say('w6',gap=.7); w=r.word('w6',13,a)
r.cut(a-.1,push(w-a+.1,at('V',5.,40,.4,52,(0,0,1.6)),dict(distance=4.4)),guest=[g1('V','Velinde Starsong',P11,*SHP)] if 'SHP' in globals() else [VE(-820.,-4990.,60)],light=WM(),minute=1130,**{**WALL,'exposure':1.3})
r.cut(w-.05,push(r.t-w,spot(-820,-4990,12,26,240,6,56),dict(distance=40,height=12.)),minute=1200,**{**WALL,'exposure':1.4}); T(w,r.t-.1,'NEVER SEEN AGAIN',106.,.09)
# jitters
S7=r.t; a=r.say('w7',gap=.6); w=r.word('w7',5,a); w2=r.word('w7',9,a)
MNR=[g1(f'm{j}','Defias Miner',P11,HX-1.6-.8*(j%2),HY-2.4+1.6*j,0) for j in range(4)]
r.cut(a-.1,push(w-a+.1,at('J',5.4,8,.0,52,(0,0,1.4)),dict(distance=4.4)),guest=[JI(HX,HY,0)]+MNR,light=WM('J'),**DU)
r.cut(w-.05,push(w2-w,at("J's head",2.2,14,.02,42,(0,0,-.05)),dict(distance=1.7)),guest=[JI(HX,HY,0)],light=WM('J'),**DU); T(w,w2-.05,'JITTERS',150.,.09)
q_=r.word('w7',12,a)
r.cut(w2-.05,push(q_-w2,spot(-11026,-1138,41.4,9,0,1.2,54),dict(distance=5.)),**DU)
r.cut(q_-.05,push(r.t-q_,at('J',4.6,JA,.6,54,(0,0,1.1)),dict(distance=3.6)),guest=[JI(MX,MY,JA,MZ)],act=[dict(who='J',at=-2.,stand=8)],light=WM('J'),**{**DU,'from':6.}); item(r.word('w7',14,a)-.1,r.t-.1,'scythe','FROM THE ROCKS')
a=r.say('w8',gap=.6); w=r.word('w8',8,a)
r.cut(a-.1,push(w-a+.1,at("J's head",2.4,JA+16,.02,44,(0,0,-.05)),dict(distance=1.8)),guest=[JI(MX,MY,JA,MZ)],gaze=[look('J'),look('J',at=.6,turn=50.),look('J',at=1.6,turn=-50.)],light=[lamp('J',(1.2,2.6,1.6),(1.4,1.2,2.))],**DU)
q=math.radians(JA); c_,s_=math.cos(q),math.sin(q)
def mi(f,s): return MX+f*c_-s*s_,MY+f*s_+s*c_
r.cut(w-.05,push(r.t-w,at('w1',5.6,JA+4,.3,54,(0,-.8,1.5)),dict(distance=3.4)),guest=[W_('w1',*mi(0,-.9),JA,MZ),W_('w2',*mi(-1.2,.9),JA,MZ)],act=[em('w1',.1,15),em('w2',.3,15)],light=RD('w1',.8),shake=.4,**DU); r.snd(w+.1,'props/snd/howl.wav',2); T(w+.3,r.t-.1,'OUT OF THE WALLS',106.,.09,'FF5040')
a=r.say('w9',gap=.6); w=r.word('w9',5,a); L=w-a+.4
RX,RY=-10560.,-1196.; CH=[W_(f'w{j}',RX+1.8*(1-j%3),RY-4.-1.8*(j//3),90) for j in range(6)]
r.cut(a-.1,push(w-a+.1,at('J',5.4,100,1.2,58,(-1.2,0,1.3)),dict(distance=7.6)),guest=[JI(RX,RY,90)]+CH,path=[run(g['who'],(0,*g['place'][:2]),(L,g['place'][0],g['place'][1]+(4. if g['who']=='J' else 4.4)*L)) for g in [JI(RX,RY,90)]+CH],light=RD('J'),shake=.4,**DU)
r.cut(w-.05,push(r.t-w,at('J',4.6,10,.3,50,(0,0,1.)),dict(distance=3.4)),guest=[JI(HX,HY,0)],act=[dict(who='J',at=-3.,stand=8)],light=MN('J'),**{**DU,'from':6.}); T(w,r.t-.1,'THE ONLY ONE',124.,.09)
# the riders
S10=r.t; a=r.say('w10',gap=.6); w=r.word('w10',7,a); w2=r.word('w10',12,a)
RI=[g1(f'r{j}','Deathknight',P8,GX,GY-2.4+2.4*j,GA,mount=10672) for j in range(3)]
GG=math.radians(GA); 
def fa(f,s): return GX+f*math.cos(GG)-s*math.sin(GG),GY+f*math.sin(GG)+s*math.cos(GG)
RI=[g1(f'r{j}','Deathknight',P8,*fa(-.8*(j%2),-2.4+2.4*j),GA,mount=10672) for j in range(3)]
WI=lambda f=3.4,s=0.: dict(who='F',model=1691,place=[*fa(f,s),0],yaw=GA+180,ground=True)
r.cut(a-.1,push(w-a+.1,at('r1',9.,GA+6,.2,54,(0,0,1.9)),dict(distance=6.8)),guest=RI,light=CDL('r1') if 'CDL' in globals() else [lamp('r1',(1.2,2.,4.),(2.,1.,3.),12.)],**DU)
r.cut(w-.05,push(w2-w,at('F',7.,GA+200,1.2,56,(0,.8,1.8)) if False else at('F',6.4,GA+30,1.2,56,(0,0,1.7)),dict(distance=5.4)),guest=RI+[WI()],light=[lamp('F',(2.6,1.8,1.2),(0,0,2.8),9.)],**DU)
r.cut(w2-.05,push(r.t-w2,at("F's head",2.1,GA+196,.02,42,(0,0,-.05)),dict(distance=1.6)),guest=[WI()],light=[lamp('F',(2.6,1.8,1.2),(1.2*math.cos(GG+math.pi),1.2*math.sin(GG+math.pi),2.2))],**DU)
T(a+.3,w-.05,'THE DARK RIDERS',112.,.09,'60C0FF'); T(r.word('w10',14,a),r.t-.1,'SHE LIED',140.,.09)
a=r.say('w11',gap=1.1)
r.cut(a-.1,push(r.t-a+.1,at("r1's head",3.4,GA+4,-.2,44,(0,0,-.05)),dict(distance=2.)),guest=RI,light=[lamp('r1',(1.2,2.,4.4),(2.,1.,3.),12.)],**DU); r.snd(r.t-1.,'props/snd/stab.wav',0); T(a+.2,r.t-1.05,'ALMOST.',150.,.09,'FF5040')
a=r.say('w12',gap=.7); w=r.word('w12',10,a)
r.cut(a-.1,push(w-a+.1,at("J's head",2.2,14,.02,42,(0,0,-.05)),dict(distance=1.7)),guest=[JI(BAX,BAY,0)],light=MN('J',.8),**DU)
r.cut(w-.05,push(r.t-w,spot(BAX+4,BAY+2,HZ,26,FA_,6,56),dict(distance=34,height=10.)),**DU); T(r.word('w12',14,a),r.t-.1,'HER NAME',140.,.09,'FFFFFF')
# still hiding
S13=r.t; a=r.say('w13',gap=.35); w=r.word('w13',8,a); w2=r.word('w13',12,a); r.end=r.t+2.2
GJ=[JI(JX,JY,JB,JZ)]
r.cut(a-.1,push(w-a+.1,at('J',18.,JB,3.,56,(0,0,2.4)),dict(distance=11.)),guest=GJ,**DU)
r.cut(w-.05,push(w2-w,at('J',4.6,JB+6,.1,48,(0,0,1.2)),dict(distance=3.2)),guest=GJ,light=MN('J',.8),**DU); T(w,w2-.05,'STILL HIDING',120.,.09)
r.cut(w2-.05,push(r.end-w2+.05,at('w1',7.,94,-.2,52,(0,0,1.9)),dict(distance=10.,height=1.2)),guest=[W_('w1',-10560.,-1185.,90),W_('w2',-10561.7,-1187.2,90),W_('w3',-10558.2,-1187.4,90)],light=MN('w1',1.2),**DU); T(w2,r.end,'STILL OUT THERE',112.,.09,'FF5040'); r.snd(r.t+.4,'props/snd/howl.wav',1)
music(r,0,S1,'wa',-10,.1,.5); music(r,S1,S3-S1,'wb',-11); music(r,S3,S7-S3,'wc',-14); music(r,S7,S10-S7,'wd',-11); music(r,S10,S13-S10,'wa',-9); music(r,S13,r.end-S13,'we',-9,.4,1.6)
r.write()
