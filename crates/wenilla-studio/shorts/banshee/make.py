import sys; sys.path.insert(0,'.')
from epic import *
P11=S+'/takes/cast11.take'; PS=S+'/takes/strat.take'
r=begin('banshee'); T=titles(r)
mus(ba=r'CityMusic\Undercity\UndercityIntro-Moment',bb=r'Musical Moments\battle\battle06',bc=r'Musical Moments\haunted\haunted01',bd=r'Musical Moments\gloomy\gloomy02')
fx(sy2=r'Creature\SylvanasWindrunner\SylvanasWindrunnerGreeting02',scream=r'Creature\Banshee\BansheeAggroA',stab=r'Doodad\BellTollAlliance')
UC={**OUT,'exposure':1.05}; UX,UY,UZ=1290.,316.,-57.3; UA=75; LH={**OUT,'exposure':1.3,'minute':720,'from':3.}
ELF=TK('kal','wall') ; EL={**WALL,'exposure':1.25,'minute':720}; EN={**WALL,'exposure':1.7,'minute':1220}; EX,EY=2250.,-2550.
SY=lambda x,y,yaw,z=0,**k: g1('S','Lady Sylvanas Windrunner',P7,x,y,yaw,z,**k)
LV=lambda x,y,yaw,z=0,**k: {**m1('S',1643,x,y,yaw,1.,z),**k}
DK=lambda x,y,yaw,z=0,**k: g1('A','Dravek',P10,x,y,yaw,z,**{**dict(without=[0],look=[3,0,5,5,0]),**k})
BN=lambda x,y,yaw,z=0: m1('B',10728,x,y,yaw,1.,z)
v_=lambda n,i,x,y,yaw,z=0,f=P9,**k: g1(n,i,f,x,y,yaw,z,**k)
UN=('Diseased Ghoul','Marauding Skeleton','Marauding Corpse')
import math
ca,sa=math.cos(math.radians(120)),math.sin(math.radians(120))
def el(f,s): return EX+f*ca-s*sa,EY+f*sa+s*ca   # f towards the camera, s to its left
WM=lambda w='S',b=1.: [lamp(w,(2.6*b,2.*b,1.1*b),(-.4,2.2,2.4))]; CD=lambda w='S',b=1.: [lamp(w,(1.2*b,1.8*b,3.8*b),(-.4,2.2,2.6),9.)]; VL=lambda w='S',b=1.: [lamp(w,(2.6*b,2.4*b,6.*b),(1.6,1.4,2.4),9.),lamp(w,(1.2*b,.6*b,3.*b),(-1.6,-1.4,2.8),9.)]; GR=lambda w='S',b=1.: [lamp(w,(1.4*b,3.4*b,1.4*b),(-.4,2.2,2.4),9.)]
# hook
r.t=.2; a=r.say('b0',gap=.6); w=r.word('b0',4,a)
RN=[g1(f'q{j}',('Gorrak','Mogar','Hurgan')[j],P10,UX+9.-1.6*j,UY-3.+.8*j,90,UZ,without=[0]) for j in range(2)]
r.cut(0,push(w+.05,at('S',9.,UA+6,1.4,54,(1.5,0,1.6)),dict(distance=7.6)),guest=[SY(UX,UY,UA,UZ)],light=VL(),**UC)
r.cut(w-.05,push(r.t-w,at("S's head",2.3,10,.02,42,(0,0,-.05)),dict(distance=1.7)),guest=[SY(1642,240,0,60.)],light=VL(),**LH)
T(.1,w-.05,'THE DARK LADY',122.,.09,'C080FF'); T(w,r.t-.1,'LISTEN.',150.,.09,'FFFFFF')
# before
S1=r.t; a=r.say('b1',gap=.5); w=r.word('b1',9,a); w2=r.word('b1',12,a)
r.cut(a-.1,push(w-a+.1,at('S',5.4,126,-.3,50),dict(distance=3.9)),guest=[LV(EX,EY,120)],light=WM('S',.12),**{**EL,'exposure':EL['exposure']*.72})
RG=[v_(f'e{j}',"Quel'Lithien Protector" if j%2 else 'Ranger',*el(-1.8-.8*(j%2),-2.7+1.8*j),120,f=P11) for j in range(4)]
r.cut(w-.05,push(w2-w,at('S',7.6,122,.7,54,(0,-.6,1.5)),dict(distance=6.2)),guest=[LV(EX,EY,120)]+RG,light=WM('S',.12),**{**EL,'exposure':EL['exposure']*.72})
r.cut(w2-.05,push(r.t-w2,at("S's head",2.2,108,.02,42,(0,0,-.05)),dict(distance=1.7)),guest=[LV(EX,EY,120)],light=WM('S',.12),**{**EL,'exposure':EL['exposure']*.72})
T(a+.8,w-.05,'SYLVANAS WINDRUNNER',94.,.09); T(w,w2-.05,'RANGER GENERAL',108.,.09)
# arthas comes
S2=r.t; a=r.say('b2',gap=.5); w=r.word('b2',6,a)
AR=[v_(f'z{j}',UN[j%3],*el(-2.2-1.5*(j//4),-2.7+1.8*(j%4)+(.7 if j//4 else 0)),120,f=(P8,P9,P9)[j%3]) for j in range(8)]; L=r.t-w+.3
def go(g,v): p=g['place']; return run(g['who'],(0,p[0],p[1]),(L,p[0]+v*L*ca,p[1]+v*L*sa))
r.cut(a-.1,push(w-a+.1,at('A',5.2,124,-.5,50,(0,0,1.7)),dict(distance=3.8)),guest=[DK(EX,EY,120)],light=CD('A'),**EN)
r.cut(w-.05,push(r.t-w,at('A',9.6,122,1.,56,(0,-.6,1.6)),dict(distance=7.6)),guest=[DK(EX,EY,120)]+AR,path=[go(g,2.6) for g in [DK(EX,EY,120)]+AR],light=GR('A'),shake=.35,**EN); T(a,r.t-.1,'ARTHAS',150.,.09,'60C0FF')
a=r.say('b3',gap=.55); w=r.word('b3',5,a); w2=r.word('b3',10,a)
FO=[v_(f'z{j}',UN[j%3],*el(3.4,-1.8+1.8*j),300,f=(P8,P9,P9)[j%3]) for j in range(3)]
r.cut(a-.1,push(w-a+.1,at('S',5.4,300,1.2,54,(-.8,1.2,1.5)),dict(distance=4.8)),guest=[LV(EX,EY,120)]+FO,light=WM('S',.12),**{**EN,'exposure':EN['exposure']*.76})
r.cut(w-.05,push(w2-w,at('S',6.4,160,.8,52,(-.7,1.1,1.4)),dict(distance=5.4)),guest=[LV(EX,EY,120)]+FO,act=[dict(who='S',at=.1,strike='z1'),dict(who='z1',at=.9,stand=7),dict(who='z0',at=.4,strike='S')],light=WM('S',.12),shake=.3,**{**EN,'exposure':EN['exposure']*.76})
r.cut(w2-.05,push(r.t-w2,at('S',7.4,150,1.4,52,(-.7,1.1,1.2)),dict(distance=6.)),guest=[LV(EX,EY,120)]+FO,act=[fall('z1'),dict(who='S',at=.1,strike='z0'),dict(who='z0',at=.8,stand=7),dict(who='z2',at=.3,strike='S')],light=WM('S',.12),shake=.3,**{**EN,'from':6.,'exposure':EN['exposure']*.76}); T(w2,r.t-.1,'GATE BY GATE',120.,.09)
# caught
S4=r.t; a=r.say('b4',gap=.55); w=r.word('b4',6,a); w2=r.word('b4',12,a); px,py=el(2.4,0)
r.cut(a-.1,push(w-a+.1,at('S',6.4,60,.9,52,(-.6,1.,1.2)),dict(distance=5.2)),guest=[LV(EX,EY,120),DK(px,py,300)],act=[dict(who='S',at=.4,stand=8)],light=CD('A',.8),**{**EN,'exposure':EN['exposure']*.76})
r.cut(w-.05,push(r.t-w,at("S's head",2.4,116,.3,44,(0,0,-.05)),dict(distance=1.9)),guest=[LV(EX,EY,120)],act=[dict(who='S',at=-3.,stand=8)],light=WM('S',.12),**{**EN,'from':6.,'exposure':EN['exposure']*.76}); T(w2,r.t-.1,'A CLEAN DEATH',114.,.09)
a=r.say('b5',gap=.8)
r.cut(a-.1,push(r.t-a+.1,at("A's head",2.1,126,-.1,42,(0,0,-.05)),dict(distance=1.4)),guest=[DK(EX,EY,120)],light=CD('A',1.2),**EN); T(a+.3,r.t-.1,'NO.',190.,.09,'60C0FF'); r.snd(a+.35,'props/snd/stab.wav',-1)
# the banshee
S6=r.t; a=r.say('b6',gap=.7); w=r.word('b6',5,a); w2=r.word('b6',11,a)
r.cut(a-.1,push(w-a+.1,at('A',6.4,150,.9,52,(-.6,1.,1.3)),dict(distance=5.4)),guest=[DK(EX,EY,120),LV(px,py,300)],act=[dict(who='A',at=.1,cast=686,takes=5.),dict(who='S',at=.9,stand=7)],light=CD('A',1.2),shake=.4,**{**EN,'exposure':EN['exposure']*.76})
r.cut(w-.05,push(w2-w,at('B',5.6,124,.2,50,(0,0,1.6)),dict(distance=4.)),guest=[BN(EX,EY,120)],light=CD('B',1.2),**EN); r.snd(w+.3,'props/snd/scream.wav',-1)
OW=[v_(f'e{j}',"Quel'Lithien Protector" if j%2 else 'Ranger',*el(3.2+.8*(j%2),-1.8+1.8*j),300,f=P11) for j in range(3)]
r.cut(w2-.05,push(r.t-w2,at('B',7.4,155,1.2,54,(-.8,1.4,1.3)),dict(distance=6.)),guest=[BN(EX,EY,120)]+OW,act=[dict(who='B',at=.1,strike='e1')]+[dict(who=f'e{j}',at=.7+.35*j,stand=7) for j in range(3)],light=CD('B',1.2),shake=.35,**EN)
T(w,w2-.05,'A BANSHEE',140.,.09,'60C0FF'); T(r.word('b6',18,a),r.t-.1,'HER OWN PEOPLE',110.,.09,'FF5040')
# awake
S7=r.t; a=r.say('b7',gap=.7); w=r.word('b7',10,a)
r.cut(a-.1,push(w-a+.1,at('B',4.4,124,.0,48,(0,0,1.8)),dict(distance=3.2)),guest=[BN(EX,EY,120)],light=CD('B'),**EN)
r.cut(w-.05,push(r.t-w,at("B's head",2.6,122,.0,44,(0,0,-.05)),dict(distance=2.)),guest=[BN(EX,EY,120)],light=CD('B',1.3),**EN); T(r.word('b7',14,a)-.2,r.t-.1,'AWAKE',150.,.09,'C080FF')
a=r.say('b8',gap=.55); w=r.word('b8',6,a); w2=r.word('b8',14,a); LX,LY=1700.,240.
r.cut(a-.1,push(w-a+.1,at('S',5.2,126,-.4,50),dict(distance=3.6)),guest=[SY(EX,EY,120)],act=[em('S',.4,15)],light=[lamp('S',(2.6,1.,3.6),(-.4,2.2,2.6),9.)],**EN)
FK=[v_(f'f{j}',('Christoph Walker','Hin Denburg','Marauding Corpse','Varimathras')[j] if j<3 else 'Christoph Walker',LX-1.7-.7*(j%2),LY-2.7+1.8*j,0,60.) for j in range(4)]
r.cut(w-.05,push(w2-w,at('S',7.4,6,.6,54,(-.5,0,1.5)),dict(distance=6.)),guest=[SY(LX,LY,0,60.)]+FK,act=[em(f'f{j}',.2*j,15) for j in range(4)],light=CD(),minute=1220,**{**OUT,'exposure':1.7})
r.cut(w2-.05,push(r.t-w2,spot(1700,240,66,70,0,3,56),dict(distance=52)),minute=1220,**{**OUT,'exposure':1.7}); T(w2,r.t-.1,"HIS FATHER'S CITY",106.,.09)
# forsaken
S9=r.t; a=r.say('b9',gap=.6); w=r.word('b9',5,a); w2=r.word('b9',11,a)
r.cut(a-.1,push(w-a+.1,spot(1596,240,-42,60,45,20,58),dict(distance=50)),**{**OUT,'exposure':1.75}); T(a+.3,w-.05,'THE FORSAKEN',120.,.09,'C080FF')
TX,TY=1949.,-4290.
TH_=g1('H','Thrall',P7,TX,TY,90); RP=v_('U','Christoph Walker',TX+.3,TY+2.8,270)
r.cut(w-.05,push(w2-w,at('H',6.6,40,.8,52,(0,1.3,1.6)),dict(distance=5.6)),guest=[TH_,RP],act=[em('U',.2,1)],**{**HOLD,'exposure':1.2})
r.cut(w2-.05,push(r.t-w2,at("H's head",2.8,100,.0,44,(0,0,-.1)),dict(distance=2.2)),guest=[TH_],act=[em('H',.5,1)],light=[lamp('H')],**{**HOLD,'exposure':1.2}); T(r.word('b9',18,a),r.t-.1,'"YES"',150.,.09)
# go down
S10=r.t; a=r.say('b10',gap=3.3); w=r.word('b10',8,a); w2=r.word('b10',15,a); e=r.t-3.1
r.cut(a-.1,push(w-a+.1,spot(1596,240,-38,44,0,16,58),dict(distance=36,height=8.)),**{**OUT,'exposure':1.75})
r.cut(w-.05,push(w2-w,at('S',16.,UA+4,3.,54,(1.,0,1.8)),dict(distance=9.,height=1.)),guest=[SY(UX,UY,UA,UZ)],light=VL(),**UC)
r.cut(w2-.05,push(e-w2+.05,at('S',4.6,8,-.2,48),dict(distance=3.4)),guest=[SY(1642,240,0,60.)],light=VL(),**LH)
r.cut(e,push(r.t-e,at("S's head",2.2,350,.02,42,(0,0,-.05)),dict(distance=1.6)),guest=[SY(1642,240,0,60.)],act=[em('S',.1,1)],light=VL(b=1.2),**LH)
r.snd(e+.1,'props/snd/sy2.wav',5.)
T(e+.1,e+1.45,'What are we,',76.,.72,'E0C0FF'); T(e+1.45,e+3.,'if not slaves to this torment?',62.,.72,'E0C0FF')
a=r.say('b11',gap=.4); w=r.word('b11',5,a); r.end=r.t+2.2
r.cut(a-.1,push(w-a+.1,at("S's head",2.4,20,.02,42,(0,0,-.05)),dict(distance=1.9)),guest=[SY(1642,240,0,60.)],light=VL(),**LH)
r.cut(w-.05,push(r.end-w+.05,at('S',5.,6,.6,52,(0,0,1.6)),dict(distance=11.,height=2.4)),guest=[SY(1642,240,0,60.)],light=VL(),**LH)
T(w,r.end,'WHAT WAS LEFT',120.,.09,'C080FF')
music(r,0,S1,'ba',-9,.1,.6); music(r,S1,S2-S1,'bd',-10); music(r,S2,S4-S2,'bb',-13); music(r,S4,S7-S4,'bc',-9); music(r,S7,S9-S7,'bb',-14); music(r,S9,r.end-S9,'ba',-9,.4,1.6)
r.write()
