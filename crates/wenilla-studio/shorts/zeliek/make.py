import sys; sys.path.insert(0,'.')
from kit20 import *
import math
r=begin('zeliek'); T=titles(r)
mus(za=r'Musical Moments\haunted\haunted02',zb=r'Musical Moments\Sacred\sacred02',zc=r'ZoneMusic\Naxxramas\NaxxramasWalking2',zd=r'Musical Moments\angelic\angelic01')
fx(flee=r'Creature\SirZeliek\ZEL_NAXX_AGGRO',turn=r'Creature\SirZeliek\ZEL_NAXX_TAUNT03',forg=r'Creature\SirZeliek\ZEL_NAXX_SLAY',deat=r'Creature\SirZeliek\ZEL_NAXX_DEATH',stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
X0,Y0,Z0,YA=2524.,-2951.,246.,315; NX_={**N4,'exposure':1.45,'hide':['Pippa','Lens','Sir Zeliek','Highlord Mograine',"Thane Korth'azz",'Lady Blaumeux']}; NA_={**NX_,'exposure':1.25}
def pt(x,y,a,f,s): q=math.radians(a); return x+f*math.cos(q)-s*math.sin(q),y+f*math.sin(q)+s*math.cos(q)
ZE=lambda f=0,s=0,yaw=YA,**k: g1('Z','Sir Zeliek',P8,*pt(X0,Y0,YA,f,s),yaw,Z0,**k)
OT=lambda n,i,f,s,yaw=YA: g1(n,i,P8,*pt(X0,Y0,YA,f,s),yaw,Z0)
FOUR=[ZE(0,1.9),OT('h1','Highlord Mograine',0,-1.9),OT('h2',"Thane Korth'azz",-1.4,5.2),OT('h3','Lady Blaumeux',-1.4,-5.2)]
HO=lambda w='Z',b=1.,p=(1.8,1.2,3.4),rng=8.: [lamp(w,(4.*b,3.4*b,1.8*b),p,rng)]; CD=lambda w='Z',b=1.,p=(1.8,-1.4,3.4),rng=9.: [lamp(w,(1.*b,2.*b,4.*b),p,rng)]
# alive: a paladin in the Stormwind cathedral light
PLX,PLY=1700.,240.; SW={**OUT,'exposure':1.5}
PA=lambda x=PLX,y=PLY,yaw=0,z=60.,n='P',**k: g1(n,'Belmar',P10,x,y,yaw,z,without=[0,14],look=[2,1,4,3,2],**k)
PTY=lambda f=9.,yaw=YA+180: [g1(n,i,fr,*pt(X0,Y0,YA,f+dx,dy),yaw,Z0,**k) for n,i,fr,dx,dy,k in (('Me','Maren',C5,0,0,dict(without=[0])),('p2','Perrin',C5,1.6,2.,{}),('p3','Morgan',C5,1.2,-2.2,{}))]
# hook
r.t=.2; a=r.say('z0',gap=.4); w=r.word('z0',9,a); w2=r.word('z0',12,a)
r.cut(0,push(w+.05,at('Z',10.,YA-14,.6,54,(0,0,2.4)),dict(distance=7.)),guest=[ZE()],light=CD(),**NX_)
r.cut(w-.05,push(w2-w,at("Z's head",3.3,YA+34,.45,44,(0,0,-.05)),dict(distance=2.4)),guest=[ZE()],light=HO(b=.8),**NA_); T(.4,w2-.1,'"RUN AWAY"',130.,.09,'FFE9A0')
r.cut(w2-.05,push(r.t-w2,at('Z',8.,YA+30,.6,56,(1.6,0,2.2)),dict(distance=6.4)),guest=[ZE()]+PTY(4.),act=[dict(who='Z',at=0.,strike='Me')],light=CD(),shake=.6,**NX_)
v=r.t; r.t+=3.; r.snd(v+.1,'props/snd/flee.wav',4.)
r.cut(v-.05,push(3.1,at("Z's head",3.1,YA-36,.45,44,(0,0,-.05)),dict(distance=2.)),guest=[ZE()],act=[em('Z',.1,25)],light=HO(),**NA_); T(v+.1,v+2.8,'"FLEE, BEFORE IT\'S TOO LATE!"',69.,.72,'FFE9A0')
# name
a=r.say('z1',gap=.5); w=r.word('z1',5,a)
r.cut(a-.1,push(w-a+.1,at('Z',9.,YA+20,-.4,54,(0,0,2.4)),dict(distance=7.4)),guest=[ZE()],light=CD(),**NX_); T(r.word('z1',3,a)-.1,w-.05,'SIR ZELIEK',130.,.09)
r.cut(w-.05,push(r.t-w,at('P',5.4,10,-.4,50,(0,0,1.7)),dict(distance=3.8)),guest=[PA()],light=HO('P',1.,(1.6,1.2,2.6)),**SW); T(r.word('z1',12,a)-.2,r.t-.1,'A PALADIN',136.,.09,'F58CBA')
# raised
S2=r.t; a=r.say('z2',gap=.5); w=r.word('z2',6,a); w2=r.word('z2',14,a); w3=r.word('z2',22,a)
r.cut(a-.1,push(w-a+.1,at('P',4.7,30,2.4,50,(0,0,.4)),dict(distance=4.1)),guest=[PA()],act=[fall('P')],light=CD('P',.8,(1.6,1.2,2.6)),**{**SW,'from':6.})
KTT={**NKT,'exposure':.95,'hide':["Kel'Thuzad",'Lens']}
r.cut(w-.05,push(w2-w,spot(3746,-5113,149.5,22,166,-1.,50),dict(distance=15.)),guest=[g1('KT',"Kel'Thuzad",P8,3746.,-5113.,168,142.5,scale=2.8)],act=[em('KT',.2,15)],**KTT); T(w+.1,w2-.05,"KEL'THUZAD",124.,.09,'60C0FF')
r.cut(w2-.05,push(w3-w2,at('Z',8.6,YA+46,1.2,54,(0,0,1.8)),dict(distance=7.)),guest=[ZE()],light=CD(),**NX_)
r.cut(w3-.05,push(r.t-w3,at('Z',12.,YA,1.,56,(0,-1.9,2.2)),dict(distance=9.)),guest=FOUR,light=CD(b=1.2),**NX_); T(w3,r.t-.1,'KILL WHOEVER COMES IN',84.,.09,'FF5040')
# holy light
S3=r.t; a=r.say('z3',gap=.4); w=r.word('z3',3,a); w2=r.word('z3',5,a); w3=r.word('z3',7,a); w4=r.word('z3',8,a)
for t0,t1,g,c,tx,col in ((a-.1,w2-.05,'h3',(3.,1.,4.),'SHADOW','C080FF'),(w2-.05,w3-.05,'h2',(1.,2.4,4.6),'FROST','60C0FF'),(w3-.05,w4-.05,'h1',(4.6,.7,.5),'BLOOD','FF5040')):
    r.cut(t0,push(t1-t0+.05,at(g,6.6,YA+(-38 if g=="h3" else 38),.8,52,(0,0,2.8)),dict(distance=5.2)),guest=FOUR,light=[lamp(g,c,(1.8,1.2,3.2),8.)],**NX_); T(max(t0,a),t1,tx,150.,.09,col)
r.cut(w4-.05,push(r.t-w4,at('Z',6.6,YA+12,.0,52,(0,0,2.6)),dict(distance=5.)),guest=[ZE()],act=[em('Z',.6,18)],light=HO(b=.6),**NX_)
v=r.t; a=r.say('z4',gap=1.0)
r.cut(v-.05,push(r.t-v,at('Z',7.6,YA+6,-.4,54,(0,0,2.8)),dict(distance=6.)),guest=[ZE()],act=[dict(who='Z',at=.1,cast=635,takes=2.)],light=[lamp('Z',(11.,9.,4.5),(1.4,.8,4.),12.)],shake=.3,**NX_); r.snd(v,'props/snd/stab.wav',1.); T(a,r.t-.1,'HOLY LIGHT',140.,.09,'FFE9A0')
# believed
S5=r.t; a=r.say('z5',gap=.7); w=r.word('z5',10,a)
r.cut(a-.1,push(w-a+.1,at('P',4.6,14,.4,50,(0,0,1.)),dict(distance=3.6)),guest=[PA()],act=[dict(who='P',at=-3.,stand=8)],light=HO('P',1.4,(1.,.6,3.)),**{**SW,'from':6.})
r.cut(w-.05,push(r.t-w,at("Z's head",3.5,YA+34,.45,44,(0,0,-.05)),dict(distance=2.2)),guest=[ZE()],light=HO(b=1.3),**NA_)
a=r.say('z6',gap=.6); w=r.word('z6',5,a); w2=r.word('z6',14,a)
r.cut(a-.1,push(w-a+.1,at("Z's head",2.9,YA-36,.45,44,(0,0,-.05)),dict(distance=2.2)),guest=[ZE()],light=HO(b=.8),**NA_)
r.cut(w-.05,push(w2-w,at('h1',11.,YA,.8,56,(0,1.,2.2)),dict(distance=9.)),guest=FOUR[1:],light=CD('h1'),**NX_); T(r.word('z6',10,a),w2-.05,'THEY FORGOT',120.,.09,'A0A0A0')
r.cut(w2-.05,push(r.t-w2,at("Z's head",2.7,YA+34,.45,44,(0,0,-.05)),dict(distance=1.9)),guest=[ZE()],light=HO(b=1.1),**NA_); T(w2,r.t-.1,'HE DID NOT',130.,.09,'FFE9A0')
# cannot stop
S7=r.t; a=r.say('z7',gap=.6); w=r.word('z7',5,a); w2=r.word('z7',9,a)
r.cut(a-.1,push(w-a+.1,at('Me',7.,YA,1.,54,(0,0,1.8)),dict(distance=5.8)),guest=[ZE()]+PTY(5.),light=CD(),**NX_)
r.cut(w-.05,push(w2-w,at("Z's head",2.6,YA-36,.45,44,(0,0,-.05)),dict(distance=1.8)),guest=[ZE()],light=HO(b=.7),**NA_)
r.cut(w2-.05,push(r.t-w2,at('Z',7.6,YA+36,.8,56,(1.8,0,2.)),dict(distance=6.)),guest=[ZE()]+PTY(4.),act=[dict(who='Z',at=0.,strike='Me'),dict(who='Me',at=1.2,stand=7)],light=CD(),shake=.6,**NX_); T(r.word('z7',11,a),r.t-.1,'HE CANNOT STOP',116.,.09,'FF5040')
a=r.say('z8',gap=.5)
r.cut(a-.1,push(r.t-a+.1,at("Z's head",3.7,YA+34,.45,44,(0,0,-.05)),dict(distance=2.6)),guest=[ZE()],light=HO(b=.8),**NA_)
v=r.t; r.t+=4.4; r.snd(v,'props/snd/turn.wav',4.)
r.cut(v-.05,push(4.45,at("Z's head",2.9,YA-36,.45,44,(0,0,-.05)),dict(distance=2.)),guest=[ZE()],act=[em('Z',.2,25)],light=HO(b=1.),**NA_); T(v+.1,v+4.2,'"DO NOT CONTINUE! TURN BACK!"',69.,.72,'FFE9A0')
# two words
S9=r.t; a=r.say('z9',gap=.4); w=r.word('z9',4,a)
r.cut(a-.1,push(w-a+.1,at('Z',8.,YA+34,1.4,56,(1.8,0,1.8)),dict(distance=6.8)),guest=[ZE()]+PTY(4.),act=[dict(who='Z',at=0.,strike='Me'),dict(who='Me',at=.6,stand=7)],light=CD(),shake=.5,**NX_)
r.cut(w-.05,push(r.t-w,at('Me',5.2,YA+68,2.2,52,(0,0,.6)),dict(distance=4.2)),guest=[ZE()]+PTY(4.)[:1],act=[fall('Me',-4.)],light=HO('Me',.6,(1.,.6,2.6)),**{**NA_,'from':7.})
v=r.t; r.t+=2.4; r.snd(v+.1,'props/snd/forg.wav',4.)
r.cut(v-.05,push(2.5,at("Z's head",2.9,YA+34,.45,44,(0,0,-.05)),dict(distance=2.)),guest=[ZE()],gaze=[look('Z',tilt=-14.)],light=HO(b=1.),**NA_); T(v+.1,v+2.3,'"FORGIVE ME."',120.,.72,'FFE9A0')
a=r.say('z10',gap=.4); w=r.word('z10',5,a)
r.cut(a-.1,push(w-a+.1,at('Z',8.4,YA+30,2.4,54,(0,0,.9)),dict(distance=7.)),guest=[ZE()]+PTY(3.4),act=[dict(who='Z',at=.2,stand=7)],light=CD(),**NX_)
r.cut(w-.05,push(r.t-w,at('Me',3.4,YA,.1,48,(0,0,1.55)),dict(distance=2.7)),guest=PTY(3.4,YA),light=HO('Me',.6,(1.4,1.,2.4)),gaze=[look('Me',tilt=-14.)],**NA_)
v=r.t; r.t+=4.4; r.snd(v+.1,'props/snd/deat.wav',4.)
r.cut(v-.05,push(4.5,at('Z',5.8,YA+50,2.8,50,(0,0,.7)),dict(distance=4.2)),guest=[ZE()],act=[fall('Z',-4.)],light=HO(b=1.2,p=(.6,.6,3.4)),**{**NX_,'from':7.}); T(v+.1,v+4.2,'"IT IS... AS IT SHOULD BE."',76.,.72,'FFE9A0')
# end
S10=r.t; a=r.say('z11',gap=.4); w=r.word('z11',5,a); r.end=r.t+3.
r.cut(a-.1,push(w-a+.1,at('Z',14.,YA,1.2,56,(0,-1.9,2.2)),dict(distance=11.)),guest=FOUR,light=CD(b=1.2),**NX_)
r.cut(w-.05,push(r.end-w,at("Z's head",3.7,YA-36,.45,44,(0,0,-.05)),dict(distance=5.)),guest=FOUR,light=HO(b=1.1),**NA_)
T(r.t-.2,r.end,'NAXXRAMAS',140.,.08,'60C0FF'); T(r.t-.1,r.end,'NOT OPEN IN FOREVER. YET.',66.,.155,'FFFFFF')
music(r,0,S2,'za',-12,.1,.6); music(r,S2,S3-S2,'zc',-10); music(r,S3,S7-S3,'zb',-10); music(r,S7,S9-S7,'za',-12); music(r,S9,r.end-S9,'zd',-9,.5,1.6)
r.write()
