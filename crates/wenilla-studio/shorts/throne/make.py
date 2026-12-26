import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('throne'); T=titles(r)
mus(ta=r'Musical Moments\haunted\haunted02',tb=r'Musical Moments\Sacred\Sacred01',tc=r'Musical Moments\battle\battle06',td=r'ZoneMusic\CursedLand\CursedLand05',te=r'CityMusic\Undercity\UndercityIntro-Moment')
fx(bell=r'Ambience\WMOAmbience\LordaeronBellDoodad',stab=r'Doodad\BellTollAlliance')
AR=lambda x,y,yaw,z=0,**k: g1('A','Belmar',P10,x,y,yaw,z,**{**dict(without=[0,14],look=[1,0,5,6,0]),**k})
DK=lambda x,y,yaw,z=0,**k: g1('A','Dravek',P10,x,y,yaw,z,**{**dict(without=[0],look=[3,0,5,5,0]),**k})
KI=lambda x,y,yaw,z=0,**k: g1('K','Varian Wrynn',P7,x,y,yaw,z,**k)
UT=lambda x,y,yaw,z=0,**k: g1('U','Davil Lightfire',P9,x,y,yaw,z,**k)
v_=lambda n,i,x,y,yaw,z=0,f=P9,**k: g1(n,i,f,x,y,yaw,z,**k)
FOLK=(('Old Man Heming',P9),('Harold Raims',P9),('Whit Wantmal',P9),('Baros Alexston',C2),('Grain Knight',C2))
VI=['Old Man Heming','Harold Raims','Whit Wantmal','Christoph Walker','Hin Denburg']
TT={**OUT,'exposure':1.6,'minute':720}; WM=lambda w='A',b=1.: [lamp(w,(3.*b,2.*b,1.*b),(1.8,1.2,2.4))]; CD=lambda w='A',b=1.: [lamp(w,(.8*b,1.6*b,3.6*b),(1.6,1.4,2.4))]
KX=1628.4
# hook
r.t=.2; a=r.say('t0',gap=.4); w=r.word('t0',7,a)
r.cut(0,push(w+.05,spot(1700,240,66,70,0,3,56),dict(distance=48,height=1)),**TT)
r.cut(w-.05,push(r.t-w,spot(1628,240,64.4,13,0,.8,54),dict(distance=7.5)),**TT)
T(.1,w-.05,'THE UNDERCITY',116.,.09); T(w,r.t-.1,'A MURDER SCENE',116.,.09,'FF5040')
# the hall
S1=r.t; a=r.say('t1',gap=.45); w=r.word('t1',9,a)
r.cut(a-.1,push(w-a+.1,spot(1640,240,61.5,16,0,1.6,56),dict(distance=12)),**TT)
r.cut(w-.05,push(r.t-w,at('A',4.6,0,-.2,48),dict(distance=2.9)),guest=[AR(1642,240,0,60.)],light=WM(),**TT)
T(a+.3,w-.05,'LORDAERON',140.,.09); T(w,r.t-.1,'PRINCE ARTHAS',120.,.09)
# loved
a=r.say('t2',gap=.45); w=r.word('t2',4,a); w2=r.word('t2',7,a); HX,HY=1700.,240.
CR=[v_(f'v{j}',VI[j],HX-1.8-.9*(j%2),HY-2.6+1.3*j,0,60.) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('A',6.2,8,-.3,50),dict(distance=5.)),guest=[AR(HX,HY,0,60.)],**TT)
r.cut(w-.05,push(w2-w,at('A',3.,340,.05,46),dict(distance=2.5)),guest=[AR(HX,HY,0,60.)],**TT)
r.cut(w2-.05,push(r.t-w2,at('A',7.4,8,.6,52,(-.4,0,1.4)),dict(distance=6.)),guest=[AR(HX,HY,0,60.)]+CR,act=[em(f'v{j}',.1+.13*j,(4,21,4,71,4)[j]) for j in range(5)]+[em('A',.6,3)],**TT)
# plague
S3=r.t; a=r.say('t3',gap=.45); w=r.word('t3',4,a); w2=r.word('t3',10,a); PX,PY=1450.,-3690.
DD_=dict(minute=1160,**{**OUT,'exposure':1.55})
VV=[v_(f'v{j}',VI[j],PX-1.4*(j%2),PY-1.8+1.8*j,0) for j in range(3)]
r.cut(a-.1,push(w-a+.1,at('v1',6.6,4,.4,50),dict(distance=5.6)),guest=VV,act=[em(f'v{j}',.1*j,18) for j in range(3)],light=CD('v1'),**DD_)
r.cut(w-.05,push(w2-w,at('v1',6.4,8,2.,50,(0,0,.6)),dict(distance=5.6)),guest=VV,act=[dict(who=f'v{j}',at=.12*j,stand=7) for j in range(3)],light=CD('v1'),**DD_)
ZZ=[v_(f'v{j}',('Diseased Ghoul','Marauding Corpse','Marauding Skeleton')[j],PX-1.4*(j%2),PY-1.8+1.8*j,0,f=(P8,P9,P9)[j]) for j in range(3)]
r.cut(w2-.05,push(r.t-w2,at('v1',6.6,4,.4,50,(0,0,1.2)),dict(distance=4.2)),guest=ZZ,act=[em(f'v{j}',.2+.2*j,15) for j in range(3)],light=CD('v1'),**DD_)
T(w2,r.t-.1,'GET UP AGAIN',120.,.09,'60FF80')
# stratholme
a=r.say('t4',gap=.35); w=r.word('t4',5,a); w2=r.word('t4',12,a); CX,CY,CZ=3550.,-3340.,135.
STR={**ST,'exposure':1.6,'hide':SMOB}
SV=[v_(f'v{j}',VI[j],CX+1.4*(j%2),CY+3.6-1.8*j,180,CZ) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('v2',15.,185,3.4,58,(0,0,3.4)),dict(distance=12.,height=2.)),guest=SV,**STR)
r.cut(w-.05,push(w2-w,at('v2',7.4,176,.4,50,(0,0,1.4)),dict(distance=6.2)),guest=SV,act=[em(f'v{j}',.1+.2*j,7) for j in range(5)],light=WM('v2'),**STR)
r.cut(w2-.05,push(r.t-w2,at("v1's head",2.6,190,.0,42,(0,0,-.05)),dict(distance=1.9)),guest=SV,light=WM('v1'),**STR)
T(a+.3,w2-.05,'STRATHOLME',140.,.09,'FF7030')
# the order
S5=r.t; a=r.say('t5',gap=.45); w=r.word('t5',5,a)
r.cut(a-.1,push(r.t-a+.1,at("A's head",2.4,170,.0,44,(0,0,-.05)),dict(distance=1.45)),guest=[AR(CX-3,CY,180,CZ)],light=[lamp('A',(3.6,1.4,.6))],**STR); T(w,r.t-.1,'KILL THEM ALL',126.,.09,'FF5040')
# uther
a=r.say('t6',gap=.45); w=r.word('t6',2,a); w2=r.word('t6',4,a); L=r.t-w2+.3
PR=[AR(CX,CY-1.1,95,CZ),UT(CX,CY+1.1,265,CZ)]
r.cut(a-.1,push(w-a+.1,at('A',7.,180,.3,50,(0,1.1,1.5)),dict(distance=6.2)),guest=PR,light=WM(),**STR)
r.cut(w-.05,push(w2-w,at('U',3.4,215,.1,46),dict(distance=2.7)),guest=PR,act=[em('U',.1,25)],light=WM('U'),**STR)
r.cut(w2-.05,push(r.t-w2,at('A',5.4,184,.5,52,(1.,0,1.6)),dict(distance=6.8)),guest=[AR(CX,CY-.8,180,CZ),UT(CX+1.2,CY+1.,0,CZ)],path=[dict(who='U',how='run',floor=True,key=[dict(at=0,place=[CX+1.2,CY+1.,CZ]),dict(at=L,place=[CX+1.2+2.2*L,CY+1.,CZ])])],light=WM(),**STR)
T(w,w2-.05,'UTHER',150.,.09)
# the sword
S7=r.t; a=r.say('t7',gap=.55); w=r.word('t7',8,a); w2=r.word('t7',13,a); w3=r.word('t7',21,a)
NX,NY=5397.7,-4880.6; NO={**HOLD,'exposure':1.05,'minute':720}
r.cut(a-.1,push(w-a+.1,at('A',12.,200,1.6,54,(0,0,2.4)),dict(distance=9.)),guest=[AR(NX,NY,210)],**NO)
r.cut(w-.05,push(w2-w,at('A',5.,210,-.2,48,(0,0,1.5)),dict(distance=3.8)),guest=[AR(NX,NY,210)],act=[dict(who='A',at=0,stand=8)],light=CD(b=.6),**NO)
r.cut(w2-.05,push(w3-w2,at('A',4.8,30,.8,46,(0,0,1.7)),dict(distance=3.)),guest=[DK(NX,NY,210,look=[1,0,5,6,0])],light=CD(b=.8),**NO)
r.cut(w3-.05,push(r.t-w3+.05,at("A's head",2.2,212,.0,42,(0,0,-.05)),dict(distance=1.4)),guest=[DK(NX,NY,210)],light=CD(b=1.2),**NO)
T(w+.9,w2-.05,'FROSTMOURNE',124.,.09,'60C0FF'); T(w3,r.t-.1,'HIS SOUL',140.,.09,'60C0FF')
# home
S8=r.t; a=r.say('t8',gap=.45); w=r.word('t8',8,a); r.snd(a+.6,'props/snd/bell.wav',-2); L=w-a+.3
r.cut(a-.1,push(w-a+.1,spot(1870,240,80,120,0,40,56),dict(distance=92,height=26)),minute=720,**{**OUT,'exposure':1.25})
WY=1760.; L=r.t-w+.2
CW=[v_(f'v{j}',VI[j],WY-3.-1.9*(j//2),240+(2.1 if j%2 else -2.1),180+(90 if j%2 else -90),60.) for j in range(5)]
r.cut(w-.05,push(r.t-w,at('A',6.4,8,.5,54,(-.8,0,1.6)),dict(distance=5.4)),guest=[DK(WY-1.,240,180,60.)]+CW if False else [DK(1712.,240,0,60.)]+[v_(f'v{j}',VI[j],1712.-1.2-1.7*(j//2),240+(1.9 if j%2 else -1.9),(-75 if j%2 else 75),60.) for j in range(5)],act=[em(f'v{j}',.1*j,(4,21,4,71,4)[j]) for j in range(5)],**TT)
# the hall
a=r.say('t9',gap=.8); w=r.word('t9',5,a); w2=r.word('t9',7,a); L=w-a+.3
KG_=KI(KX,240,0,63.2)
def wk(x0,x1): return [dict(who='A',how='run',floor=True,key=[dict(at=0,place=[x0,240,61.]),dict(at=L,place=[x1,240,61.])])]
r.cut(a-.1,push(w-a+.1,at('A',5.,4,.9,56,(-3.,0,1.9)),dict(distance=6.)),guest=[DK(1660,240,180,61.),KG_],path=wk(1660,1660-2.4*L),light=CD(b=.7),**TT)
r.cut(w-.05,push(w2-w,at("A",5.4,12,1.,54,(-2.4,0,1.5)),dict(distance=4.8)),guest=[DK(1632.6,240,180,62.),KG_],act=[dict(who='A',at=0,stand=8)],light=CD(b=.7)+[lamp('K')],**TT)
r.cut(w2-.05,push(r.t-w2-.7,at("K's head",3.,20,.0,44,(0,0,-.1)),dict(distance=2.)),guest=[DK(KX+2.,240-.8,190,63.),KG_],light=[lamp('K',(2.,1.4,1.))],**TT)
r.cut(r.t-.75,push(.75,at("A's head",2.,8,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[DK(1642,240,0,60.)],light=CD(b=1.3),**TT)
r.snd(r.t-.8,'props/snd/stab.wav',0.)
# beneath your feet
S10=r.t; a=r.say('t10',gap=.45); w=r.word('t10',2,a)
r.cut(a-.1,push(w-a+.1,spot(1629,240,63.6,9.,0,1.6,52),dict(distance=6.5)),**TT)
r.cut(w-.05,push(r.t-w,spot(1596,240,-38,44,0,16,58),spot(1596,240,-46,34,0,6,58)),**TT)
# the king is still here
S11=r.t; a=r.say('t11',gap=.5); w=r.word('t11',5,a); w2=r.word('t11',11,a)
r.cut(a-.1,push(w-a+.1,spot(1597,240,63,8.4,356,2.4,52),dict(distance=7.)),**TT)
r.cut(w-.05,push(w2-w,spot(1597,240,63,8,8,2.6,48),dict(distance=6.2)),**TT)
r.cut(w2-.05,push(r.t-w2,spot(1597,240,62.8,5.6,0,2.4,46),dict(distance=3.6)),**TT)
for q0,q1,z in ((11,14,'MAY THE FATHER'),(14,16,'LIE BLAMELESS')): T(r.word('t11',q0,a),r.word('t11',q1,a)-.04,z,108.,.09)
T(r.word('t11',16,a),r.t-.1,'THE DEEDS OF THE SON',90.,.09,'60C0FF')
a=r.say('t12',gap=.3); w=r.word('t12',7,a); r.end=r.t+2.
ME=g1('Me','Maren',C5,1604.,240.,180,61.)
r.cut(a-.1,push(w-a+.1,spot(1596,240,-42,40,45,14,58),dict(distance=36)),**TT)
r.cut(w-.05,push(r.end-w+.05,spot(1597,240,63.,5.6,0,2.4,48),dict(distance=7.6,height=2.6)),**TT)
T(w,r.end,'READ THE STONE',118.,.09)
music(r,0,S1,'te',-9,.1,.8); music(r,S1,S3-S1,'tb',-10); music(r,S3,S7-S3,'tc',-13); music(r,S7,S11-S7,'td',-9); music(r,S11,r.end-S11,'tb',-9,.6,1.6)
r.write()
