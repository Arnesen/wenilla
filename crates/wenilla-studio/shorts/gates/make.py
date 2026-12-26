import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('gates'); T=titles(r)
mus(ga=r'Musical Moments\mystery\AhnQirajIntro1',gb=r'Musical Moments\battle\battle05',gc=r'ZoneMusic\AhnQiraj\AhnQirajInteriorCenterRoom1')
fx(raj=r'Creature\Rajaxx\RajaxxStaghelmWill',roar=r'Creature\Dragons\DragonAggro',door=r'Doodad\AhnQirajDoor02Open',slam=r'Doodad\BellTollNightElf')
FA='Arch Druid Fandral Staghelm'; W={**WALL,'minute':720,'exposure':1.1}; D={**W,'minute':1150,'exposure':1.25}
F=lambda x,y,yaw=0,**k: g1('F',FA,P7,x,y,yaw,**k); V=lambda x,y,yaw=0,**k: g1('V','Faelan',C6,x,y,yaw,**k)
Q=lambda n,i,x,y,yaw=0,**k: g1(n,i,P8,x,y,yaw,**k)
GATE=(-8130,1525)
# the wall
r.t=.2; a=r.say('g0',gap=.4); w=r.word('g0',10,a)
r.cut(0,push(w+.05,spot(*GATE,30,120,0,-8,58),dict(distance=92)),**W)
r.cut(w-.05,push(r.t-w,spot(*GATE,24,58,0,-10,56),dict(distance=40)),**W)
T(.1,w,'NO WAY IN',130.,.09); T(w,r.t-.1,'NOTHING GETS OUT',100.,.09,'FF6040')
# the swarm
S1=r.t; a=r.say('g1',gap=.4); w=r.word('g1',12,a)
sw=[('W1','Qiraji Warrior',0,0),('W2','Qiraji Champion',-7,5),('W3','Qiraji Slayer',-9,-5),('W4','Qiraji Warrior',-16,1),('W5','Qiraji Mindslayer',-18,9),('W6','Qiraji Warrior',-20,-9),('W7','Qiraji Warrior',-30,4),('W8','Qiraji Champion',-32,-6),('W9','Qiraji Warrior',-38,-14),('X1','Qiraji Warrior',-40,12)]
X0=-7760; sg=[Q(n,i,X0+dx,1500+dy) for n,i,dx,dy in sw]; sp=6.
def rush(T_,x0=X0): return [run(n,(0,x0+dx,1500+dy),(T_,x0+dx+sp*T_,1500+dy)) for n,i,dx,dy in sw]
r.cut(a-.15,push(w-a+.2,spot(-7722,1500,6,26,0,4,56),dict(distance=20)),guest=sg,path=rush(w-a+.4),**W)
sg2=[Q(n,i,X0+dx,1500+dy) for n,i,dx,dy in sw[:3]]
r.cut(w-.05,push(r.t-w,at('W1',15.,18,-.8,52,(0,0,2.6)),dict(distance=10.)),guest=sg2,path=rush(r.t-w+.2)[:3],**W)
T(a,w,'1,000 YEARS AGO',110.,.09)
# father and son
a=r.say('g2',gap=.4); w=r.word('g2',6,a)
FX,FY=-7600.,1440.
r.cut(a-.1,push(w-a+.1,at('F',4.4,20,.1,46),dict(distance=3.4)),guest=[F(FX,FY,10)],**W)
r.cut(w-.05,push(r.t-w,at('V',6.8,20,.2,48,(0,1.1,1.5)),dict(distance=5.8)),guest=[F(FX,FY+2.,-20),V(FX,FY,30)],act=[em('V',.5,66)],gaze=[look('F','V'),look('V','F',at=1.2)],**W)
T(a+.2,w-.05,'FANDRAL STAGHELM',100.,.09); T(r.word('g2',8,a),r.t-.1,'VALSTANN, HIS SON',100.,.09)
# he goes
a=r.say('g3',gap=.45); w=r.word('g3',11,a)
r.cut(a-.1,push(w-a+.1,at("V's head",2.,40,.05,42,(0,0,-.05)),dict(distance=1.7)),guest=[F(FX,FY+2.,-20),V(FX,FY,30)],gaze=[look('V','F')],**W)
S2=[g1('S1','Elaran',C2,FX+2.5,FY-2.5,0,without=[0]),g1('S2','Kaelthir',C6,FX+2.2,FY+1.8)]
L=r.t-w
r.cut(w-.05,push(L,at('F',5.,190,1.2,50,(1.,0,1.6)),dict(distance=3.6)),guest=[F(FX,FY,0),V(FX+4,FY)]+S2,path=[run('V',(0,FX+4,FY),(L,FX+4+6.5*L,FY)),run('S1',(0,FX+2.5,FY-2.5),(L,FX+2.5+6.5*L,FY-2.5)),run('S2',(0,FX+2.2,FY+1.8),(L,FX+2.2+6.5*L,FY+1.8))],**W)
# a trap
a=r.say('g4',gap=.7); RX,RY=-7420.,1330.
RJ=lambda x,y,yw: Q('R','General Rajaxx',x,y,yw,scale=1.6)
r.cut(a-.1,push(r.t-a+.1,at('V',9.,8,-1.,60,(0,0,2.9)),dict(distance=7.4,height=-1.2)),guest=[V(RX,RY,0),RJ(RX-9,RY+1,0),Q('q1','Qiraji Warrior',RX-6,RY+8,-10),Q('q2','Qiraji Warrior',RX-6,RY-7,10)],gaze=[look('V',turn=-30.),look('V',at=.7,turn=0.,tilt=25.)],shake=.35,**D)
r.snd(a+.1,'props/snd/slam.wav',-3)
# killed where his father could see
a=r.say('g5',gap=.3); w=r.word('g5',8,a); w2=r.word('g5',14,a)
CT_=[RJ(RX-6,RY,0),Q('q1','Qiraji Warrior',RX-7,RY+9,-10),Q('q2','Qiraji Champion',RX-7,RY-9,10),V(RX,RY,0)]
r.cut(a-.1,push(w-a+.1,at('V',16.,12,.5,54,(0,0,3.)),dict(distance=12.5)),guest=CT_,act=[dict(who='V',at=0,stand=8)],**D)
r.cut(w-.05,push(w2-w+.05,at("V's head",2.,14,.0,44,(0,0,-.05)),dict(distance=1.6)),guest=CT_,act=[dict(who='V',at=0,stand=8)],**D)
r.cut(w2-.05,push(r.t-w2,at("F's head",2.,0,.02,42,(0,0,-.05)),dict(distance=1.5)),guest=[F(RX+40,RY,180)],act=[],gaze=[],**D) if False else r.cut(w2-.05,push(r.t-w2,at("F's head",2.,190,.02,42,(0,0,-.05)),dict(distance=1.5)),guest=[F(RX+40,RY,180)],**D)
# in the general's own words
R0=r.t; d=11.1; r.snd(R0,'props/snd/raj.wav',2.); LINES=[(0,2.7,'Staghelm will whimper'),(1.7,3.5,'and beg for his life,'),(3.5,6.2,'just as his whelp of a son did.'),(6.2,8.4,'One thousand years of injustice'),(8.4,11.1,'will end this day!')]; r.t=R0+d
r.cut(R0-.05,push(d*.55,at('R',15,8,-1.,50,(0,0,4.4)),dict(distance=9.,look=[0,0,5.4])),guest=[RJ(RX-6,RY,0)],act=[em('R',.4,15)],**D)
r.cut(R0+d*.55,push(d*.45,at('F',7.6,60,1.8,50,(-1.1,0,.8)),dict(distance=6.2)),guest=[F(RX+38,RY,180),V(RX+36.2,RY,60)],act=[dict(who='V',at=-3.,stand=7),dict(who='F',at=0,stand=8)],gaze=[look('F',tilt=-35.)],**{**D,'from':6.})
LINES[0]=(0,1.7,LINES[0][2])
for q0,q1,z in LINES: T(R0+q0,R0+q1-.03,z,72.,.72,'FF9070')
T(R0+.1,R0+d*.55-.05,'GENERAL RAJAXX',104.,.09,'FF6040'); T(R0+.4,R0+d*.55-.05,'IN HIS OWN WORDS',64.,.15,'FFFFFF')
# the dragons
S6=r.t; a=r.say('g6',gap=.4); w=r.word('g6',10,a); ws=[r.word('g6',k,a) for k in (11,12,13,15)]
r.cut(a-.1,push(ws[0]-a+.1,at('F',6.,20,.6,50),dict(distance=4.4)),guest=[F(RX+38,RY,20)],act=[dict(who='F',at=0,stand=8)],gaze=[look('F',tilt=-10.),look('F',at=2.,tilt=35.)],**D)
for k,(nm,c,t0) in enumerate(zip(('Anachronos','Caelestrasz','Merithra','Arygos'),('FFD100','FF5040','60FF80','60B0FF'),ws)):
    t1=ws[k+1] if k<3 else r.t
    r.cut(t0-.05,push(t1-t0+.05,at('D',17.,(25,340,20,345)[k],-1.5,50,(3.,0,6.5)),dict(distance=14.)),guest=[Q('D',nm+' Dragon Form',-8020,1525,0)],**W); T(t0,t1-.03,nm.upper(),120.,.09,c)
r.snd(ws[0],'props/snd/roar.wav',-4)
# they never came out
a=r.say('g7',gap=.45); w=r.word('g7',11,a)
DR=[('Caelestrasz',0,8),('Merithra',-8,-8),('Arygos',-18,1)]; L=w-a+.4
r.cut(a-.15,push(w-a+.2,spot(-8085,1525,12,46,0,4,58),dict(distance=40)),guest=[Q(n,n+' Dragon Form',-8062+dx,1525+dy,180) for n,dx,dy in DR],path=[run(n,(0,-8062+dx,1525+dy),(L,-8062+dx-7*L,1525+dy)) for n,dx,dy in DR],**D)
r.cut(w-.05,push(r.t-w,spot(*GATE,24,70,0,-6,56),dict(distance=64)),**D)
# the key
a=r.say('g8',gap=.4); w=r.word('g8',5,a)
r.cut(a-.1,push(w-a+.1,at('F',9.,0,-.6,56,(0,0,4.)),dict(distance=7.4)),guest=[F(-8095,1525,0)],act=[em('F',.1,16)],**D)
r.cut(w-.05,push(r.t-w,at('F',23.,52,1.2,54,(-4.,0,3.6)),dict(distance=20.)),guest=[F(-8068.5,1525,180),Q('A','Anachronos Dragon Form',-8080,1525,0)],act=[em('A',.2,1)],gaze=[look('F',tilt=25.)],**D)
r.snd(a+.2,'props/snd/door.wav',-6)
T(w+.3,r.t-.1,'THE ONLY KEY',120.,.09)
a=r.say('g9',gap=.6); w=r.word('g9',3,a)
r.cut(a-.1,push(w-a+.1,at('F',4.,24,.1,46),dict(distance=3.2)),guest=[F(-8070,1525,10)],act=[em('F',.05,15)],shake=.3,**D); r.snd(a+.1,'props/snd/slam.wav',-3)
r.cut(w-.05,push(r.t-w,at("F's head",2.1,16,.02,42,(0,0,-.05)),dict(distance=1.45)),guest=[F(-8070,1525,10)],gaze=[look('F',tilt=-12.)],**D)
# awake
S10=r.t; a=r.say('g10',gap=2.6); w=r.word('g10',10,a); v=r.word('g10',12,a)
r.cut(a-.15,push(v-a+.1,spot(*GATE,30,100,12,-12,58),dict(distance=88)),**W)
r.cut(v-.05,push(r.t-v,spot(-8579,1986,112,58,182,-2,50),dict(distance=44)),take=CT['take'],mark='cthun',exposure=1.5)
r.snd(r.t-2.9,'props/snd/ct_CThunDeathIsClose.wav',1.)
# you
a=r.say('g11',gap=.2); w=r.word('g11',10,a); r.end=r.t+2.6
ME=g1('Me','Maren',C5,-8060,1525,180)
r.cut(a-.1,push(w-a+.1,at('Me',5.4,6,.5,54,(-2.,0,1.9)),dict(distance=6.6)),guest=[ME],**W)
r.cut(w-.05,push(r.end-w+.05,at('Me',9.,4,.8,58,(-3.,0,3.4)),dict(distance=17.,height=2.)),guest=[ME],**W)
T(r.t+.1,r.end,"AHN'QIRAJ",140.,.08); T(r.t+.5,r.end,'NOT OPEN IN FOREVER. YET.',66.,.155,'FFFFFF')
music(r,0,S1,'ga',-9,.1,.8); music(r,S1,R0-S1,'gb',-13); music(r,R0,S10-R0,'gc',-10,.6); music(r,S10,r.end-S10,'ga',-9,.6,1.4)
r.write()
