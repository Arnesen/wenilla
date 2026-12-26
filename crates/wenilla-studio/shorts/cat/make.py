import sys; sys.path.insert(0,'.')
from kit20 import *
P11=S+'/takes/cast11.take'
r=begin('cat'); T=titles(r)
mus(ca=r'Musical Moments\haunted\haunted02',cb=r'Musical Moments\gloomy\gloomy01',cc=r'ZoneMusic\Naxxramas\NaxxramasFrostwyrm2',cd=r'Musical Moments\battle\battle05')
fx(mercy=r'Creature\Kelthuzad\KEL_NAXX_AGGRO01',stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
KTT={**NKT,'exposure':.95,'hide':["Kel'Thuzad",'Lens']}; KX,KY,KZ=3746.,-5113.,142.5
KT=lambda sc=2.8: g1('KT',"Kel'Thuzad",P8,KX,KY,168,KZ,scale=sc)
CAT=lambda x,y,yaw,z=0,sc=1.7,n='Cat': g1(n,'Mr. Bigglesworth',P11,x,y,yaw,z,scale=sc)
CTX,CTY=3737.,-5111.
KM=lambda x,y,yaw,z=0,**k: g1('A','Archmage Ansirem Runeweaver',P7,x,y,yaw,z,**k)
NX_={**N4,'exposure':1.5,'hide':['Pippa','Lens','Highlord Mograine',"Thane Korth'azz",'Lady Blaumeux','Sir Zeliek']}; FR_={**NFR,'exposure':.8,'hide':['Pippa','Lens','Sapphiron']}; ICE=[lamp('A',(1.,2.,4.),(1.8,1.4,2.8),10.)]; WM=[lamp('A',(2.8,1.8,1.))]
NI={**OUT,'exposure':1.7,'minute':1220}; SX,SY=1450.,-3690.; WX,WY=5397.7,-4880.6
v_=lambda n,i,x,y,yaw,z=0,f=P9,**k: g1(n,i,f,x,y,yaw,z,**k)
VI=['Old Man Heming','Harold Raims','Whit Wantmal','Christoph Walker','Hin Denburg']
# hook
r.t=.2; a=r.say('c0',gap=.5); w=r.word('c0',5,a)
r.cut(0,push(w+.05,at('KT',20.,160,.4,52,(0,0,5.2)),dict(distance=13.)),guest=[KT()],**KTT)
r.cut(w-.05,push(r.t-w,at('Cat',5.4,152,.5,46,(0,0,.6)),dict(distance=3.6)),guest=[CAT(CTX,CTY,160,KZ),KT()],light=[lamp('Cat',(5.,4.6,4.6),(1.5,.8,1.4),8.)],**KTT)
T(.1,w-.05,"KEL'THUZAD",124.,.09,'60C0FF'); T(w+.1,r.t-.1,'HAS A CAT',140.,.09)
a=r.say('c1',gap=1.7); w=r.word('c1',3,a)
r.cut(a-.1,push(w-a+.1,at('Cat',7.6,86,.9,52,(-1.5,0,.8)),dict(distance=6.8)),guest=[CAT(CTX,CTY,180,KZ),g1('Me','Maren',C5,CTX-2.4,CTY,0,KZ,without=[0])],act=[dict(who='Me',at=-3.,stand=8)],light=[lamp('Cat',(5.,4.4,3.8),(1.2,-1.8,1.8),9.)],**{**KTT,'from':6.})
r.cut(w-.05,push(r.t-w,at('KT',15.,168,-1.,46,(0,0,8.)),dict(distance=9.5)),guest=[KT()],act=[em('KT',.3,15)],shake=.5,**KTT); r.snd(r.t-1.55,'props/snd/mercy.wav',4.)
T(r.t-1.55,r.t-.1,'"PRAY FOR MERCY"',100.,.09,'60C0FF')
# the man
S2=r.t; a=r.say('c2',gap=.5); w=r.word('c2',7,a); w2=r.word('c2',12,a)
r.cut(a-.1,push(w-a+.1,at('A',5.2,10,-.4,50,(0,0,1.6)),dict(distance=3.8)),guest=[KM(1700.,240.,0,60.)],light=WM,**{**OUT,'exposure':1.4})
r.cut(w-.05,push(w2-w,at("A's head",2.3,344,.02,42,(0,0,-.05)),dict(distance=1.6)),guest=[KM(1700.,240.,0,60.)],light=WM,**{**OUT,'exposure':1.4})
r.cut(w2-.05,push(r.t-w2,spot(270,350,85,360,205,25,55),dict(angle=192,distance=300)),minute=760,**OUT); T(w2+.4,r.t-.1,'DALARAN',150.,.09,'C080FF')
a=r.say('c3',gap=.7); w=r.word('c3',11,a)
r.cut(a-.1,push(w-a+.1,at('A',4.4,200,.7,50,(.8,0,1.5)),dict(distance=3.6)),guest=[KM(1642.,240.,180,60.)],light=ICE,**{**OUT,'exposure':1.6})
r.cut(w-.05,push(r.t-w,at("A's head",2.,8,.0,42,(0,0,-.05)),dict(distance=1.45)),guest=[KM(1642.,240.,0,60.)],light=ICE,**{**OUT,'exposure':1.6}); T(w,r.t-.1,'DEATH',170.,.09,'60C0FF'); r.snd(w,'props/snd/bell2.wav',-3)
# the voice
S4=r.t; a=r.say('c4',gap=.5); w=r.word('c4',7,a)
SN={**HOLD,'exposure':1.25}
r.cut(a-.1,push(w-a+.1,at("A's head",2.6,20,.1,44,(0,0,-.05)),dict(distance=2.)),guest=[KM(1700.,240.,0,60.)],gaze=[look('A'),look('A',at=.5,turn=40.,tilt=14.)],light=ICE,minute=1220,**{**OUT,'exposure':1.7})
r.cut(w-.05,push(r.t-w,spot(KX,KY,KZ+7.,26.,168,1.,56),dict(distance=19.)),**KTT); T(w+.2,r.t-.1,'FROM THE FAR NORTH',98.,.09,'60C0FF')
a=r.say('c5',gap=.5); w=r.word('c5',6,a); w2=r.word('c5',12,a); L=r.t-w+.4
r.cut(a-.1,push(w-a+.1,at('A',5.,12,-.2,50),dict(distance=4.)),guest=[KM(1700.,240.,0,60.)],act=[em('A',.4,1)],light=WM,**{**OUT,'exposure':1.4})
wk=[dict(who='A',how='run',floor=True,key=[dict(at=0,place=[WX,WY,0]),dict(at=L,place=[WX+1.6*L,WY+1.*L,0])])] if False else []
r.cut(w-.05,push(w2-w,at('A',6.6,206,1.,54,(1.4,.6,1.5)),dict(distance=5.6)),guest=[KM(WX,WY,30)],path=[run('A',(0,WX,WY),(w2-w+.3,WX+4*(w2-w+.3),WY+2.3*(w2-w+.3)))],minute=720,**SN)
r.cut(w2-.05,push(r.t-w2,at('A',12.,210,3.,56,(0,0,1.6)),dict(distance=20.,height=7.)),guest=[KM(WX,WY,30)],minute=1160,**SN); T(r.word('c5',13,a),r.t-.1,'FOR MONTHS',130.,.09,'FFFFFF')
# the castle
S6=r.t; a=r.say('c6',gap=.5); w=r.word('c6',6,a); w2=r.word('c6',12,a); w3=r.word('c6',16,a); HX,HY,HZ=2524.,-2951.,247.
import math
c_,s_=math.cos(math.radians(315)),math.sin(math.radians(315))
def ln(f,sd): return HX+f*c_-sd*s_,HY+f*s_+sd*c_
G8=[]
for j in range(6):
    sd=(1.9,-1.9)[j%2]; x,y=ln(-2.4*(j//2),sd); G8.append(g1(f'k{j}','Deathknight',P8,x,y,(225 if sd>0 else 45),HZ))
r.cut(a-.1,push(w-a+.1,spot(2510,-3644,190,190,60,-40,58),dict(distance=140,height=-30)),minute=1180,**{**OUT,'exposure':1.2})
r.cut(w-.05,push(w2-w,at('k0',7.,315,.4,54,(0,-1.4,1.7)),dict(distance=5.6)),guest=[{**g,'yaw':315} for g in G8],light=[lamp('k0',(1.,2.,3.8),(1.6,-1.4,2.6),10.)],**NX_)
AX,AY=ln(3.,0)
r.cut(w2-.05,push(w3-w2,at('A',6.4,135,.9,54,(-1.6,1.6,1.6)) if False else at('A',7.,315,.5,54,(-1.2,1.2,1.6)),dict(distance=6.)),guest=[KM(*ln(1.,0),315,HZ)]+G8,light=ICE,**NX_)
r.cut(w3-.05,push(r.t-w3,at("A's head",2.2,320,.02,44,(0,0,-.05)),dict(distance=1.7)),guest=[KM(*ln(1.,0),315,HZ)]+G8,light=ICE,**NX_)
T(w3,r.t-.1,'AS IF HE WAS EXPECTED',88.,.09,'60C0FF')
# the lich king
S7=r.t; a=r.say('c7',gap=.6); w=r.word('c7',10,a); QX,QY,QZ=3522.,-5237.,137.8
r.cut(a-.1,push(w-a+.1,at('A',11.,168,2.2,56,(3.,-.6,2.8)),dict(distance=7.6)),guest=[KM(CTX,CTY,348,KZ)],light=ICE,shake=.25,**KTT); T(r.word('c7',7,a),w-.05,'THE LICH KING',118.,.09,'60C0FF')
r.cut(w-.05,push(r.t-w,at('A',6.4,78,.6,50,(0,0,1.2)),dict(distance=5.)),guest=[KM(CTX,CTY,348,KZ)],act=[dict(who='A',at=.7,stand=8)],light=[lamp('A',(1.2,2.4,5.),(2.4,1.,3.),11.)],**KTT)
# the church
S8=r.t; a=r.say('c8',gap=.45); w=r.word('c8',6,a); w2=r.word('c8',9,a)
CR=[v_(f'v{j}',VI[j],SX+3.4+1.3*(j//3),SY-2.+2.*(j%3)+(.8 if j>2 else 0),180) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at("A's head",2.4,16,.1,44,(0,0,-.05)),dict(distance=1.9)),guest=[KM(SX,SY,0)],light=ICE,**NI)
r.cut(w-.05,push(w2-w,at('A',7.8,196,1.6,56,(1.6,0,1.4)),dict(distance=6.6)),guest=[KM(SX,SY,0)]+CR,act=[em('A',.1,25)],light=[lamp('A',(3.,2.,1.),(2.,0,2.6),10.)],**NI)
r.cut(w2-.05,push(r.t-w2,at('v1',5.6,190,.9,52,(.6,0,1.2)),dict(distance=4.4)),guest=[KM(SX,SY,0)]+CR,act=[dict(who=f'v{j}',at=.3+.35*j,stand=8) for j in range(5)]+[em('A',.3,1)],light=[lamp('A',(3.,2.,1.),(2.,0,2.6),10.)],**NI)
T(w,w2-.05,'START A CHURCH',110.,.09); T(r.word('c8',14,a),r.t-.1,'"LIVE FOREVER"',110.,.09,'FFFFFF')
a=r.say('c9',gap=.6); w=r.word('c9',3,a)
r.cut(a-.1,push(w-a+.1,at('v1',4.4,184,.3,48,(0,0,1.2)),dict(distance=3.4)),guest=[KM(SX,SY,0)]+CR,act=[em(f'v{j}',.1*j,4) for j in range(5)],light=[lamp('v1',(3.,2.,1.),(-2.,0,2.6),8.)],**NI)
ZZ=[v_(f'v{j}',('Diseased Ghoul','Marauding Corpse','Marauding Skeleton','Marauding Corpse','Diseased Ghoul')[j],*CR[j]['place'][:2],180,f=(P8,P9,P9,P9,P8)[j]) for j in range(5)]
r.cut(w-.05,push(r.t-w,at('v1',6.6,184,.4,54,(.6,0,1.3)),dict(distance=4.6)),guest=ZZ,act=[em(f'v{j}',.1+.13*j,15) for j in range(5)],light=[lamp('v1',(1.2,4.,1.2),(-2.,0,2.6),10.)],shake=.3,**NI); T(r.word('c9',9,a),r.t-.1,'THE PLAGUE',130.,.09,'60FF80')
# arthas
S10=r.t; a=r.say('c10',gap=.5); w=r.word('c10',6,a); w2=r.word('c10',12,a)
AR=lambda x,y,yaw,n='P': g1(n,'Belmar',P10,x,y,yaw,without=[0,14],look=[1,0,5,6,0]); DK=lambda x,y,yaw,z=0: g1('P','Dravek',P10,x,y,yaw,z,without=[0],look=[3,0,5,5,0])
r.cut(a-.1,push(w-a+.1,at('A',6.6,70,.8,52,(1.,0,1.3)),dict(distance=5.4)),guest=[KM(SX,SY,0),AR(SX+1.9,SY,180)],act=[dict(who='P',at=.3,strike='A'),dict(who='A',at=1.,stand=7)],light=WM,shake=.3,**NI); T(a,w-.05,'PRINCE ARTHAS',110.,.09)
r.cut(w-.05,push(w2-w,at('P',5.4,20,1.2,52,(.9,0,1.)),dict(distance=4.4)),guest=[DK(SX,SY,0),KM(SX+2.,SY,180)],act=[dict(who='A',at=-4.,stand=7),dict(who='P',at=.2,cast=686,takes=4.)],light=[lamp('P',(1.,2.,4.4),(1.6,1.,2.4),9.)],**{**NI,'from':7.})
r.cut(w2-.05,push(r.t-w2,at('KT',11.,20,-.2,52,(-.8,-.6,2.6)),dict(distance=8.6)),guest=[g1('KT',"Kel'Thuzad",P8,SX,SY,0,0,scale=.8),DK(SX+.8,SY+3.4,340)],light=[lamp('KT',(1.,2.4,5.),(2.6,1.,3.4),13.)],shake=.4,**NI); r.snd(w2,'props/snd/stab.wav',-1)
T(w2+.3,r.t-.1,'THE SAME MASTER',108.,.09,'60C0FF')
# what he wanted
S11=r.t; a=r.say('c11',gap=.7); w=r.word('c11',12,a); w2=r.word('c11',18,a)
r.cut(a-.1,push(w-a+.1,at("A's head",2.,10,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[KM(SX,SY,0)],light=WM,**NI)
r.cut(w-.05,push(w2-w,at('KT',18.,176,1.,50,(0,0,6.)),dict(distance=14.)),guest=[KT()],**KTT)
r.cut(w2-.05,push(r.t-w2,at('KT',13.,166,-.6,46,(0,0,8.2)),dict(distance=9.)),guest=[KT()],act=[em('KT',.2,15)],shake=.4,**KTT); T(w2,r.t-.1,'HE CANNOT DIE',116.,.09,'60C0FF')
a=r.say('c12',gap=.4); r.end=r.t+3.2
r.cut(a-.1,push(r.end-a+.1,at('Cat',2.4,164,.2,46,(0,0,.35)),dict(distance=6.5,height=1.2)),guest=[CAT(CTX,CTY,160,KZ),KT()],light=[lamp('Cat',(5.,4.6,4.8),(1.5,.8,1.4),8.)],**KTT)
T(r.t+.1,r.end,'NAXXRAMAS',140.,.08,'60C0FF'); T(r.t+.2,r.end,'NOT OPEN IN FOREVER. YET.',66.,.155,'FFFFFF')
music(r,0,S2,'cc',-10,.1,.6); music(r,S2,S6-S2,'cb',-9); music(r,S6,S8-S6,'ca',-10); music(r,S8,S11-S8,'cd',-14); music(r,S11,r.end-S11,'cc',-9,.4,1.6)
r.write()
