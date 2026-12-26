import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('ash'); T=titles(r)
mus(aa=r'Musical Moments\haunted\haunted01',ab=r'Musical Moments\battle\battle06',ac=r'ZoneMusic\Naxxramas\NaxxramasFrostwyrm2',ad=r'Musical Moments\Sacred\Sacred01')
fx(wh=r'Creature\Ashbringer\ASH_SPEAK_12',wm=r'Creature\Ashbringer\ASH_SPEAK_07',thunk=r'Doodad\BellTollAlliance')
# Mograine alive is a paladin with the sword; dead, he is himself
ML=dict(without=[0],look=[1,3,5,9,5])
M=lambda n,x,y,yaw,z=135.,**k: g1(n,'Corvin',P10,x,y,yaw,z,**{**ML,**k})
RN=lambda x,y,yaw,z=135.,**k: g1('Re','Scarlet Commander Mograine',P8,x,y,yaw,z,**k)
KTG=[g1('KT',"Kel'Thuzad",P8,3746.,-5113.,160,142.5,scale=.6)]; KTT={**NKT,'exposure':.95,'hide':["Kel'Thuzad",'Lens']}
STR={**ST,'exposure':1.85}; CX,CY=3550.,-3340.
DD=lambda n,i,x,y,yaw,z=135.,f=P8,**k: g1(n,i,f,x,y,yaw,z,**k)
# hook: the sword
r.t=.2; a=r.say('a0',gap=.4); w=r.word('a0',8,a)
r.cut(0,push(w+.05,at('M',3.2,150,.7,46,(0,0,1.7)),dict(distance=2.2,angle=165)),guest=[M('M',CX,CY,0)],light=[lamp('M',(1.,2.,3.4),(-1.6,.6,2.6))],**STR)
r.cut(w-.05,push(r.t-w,at("M's head",2.1,18,.02,42,(0,0,-.05)),dict(distance=1.5)),guest=[M('M',CX,CY,0),RN(CX-2.6,CY-.9,0)],light=[lamp('M')],**STR)
T(.1,w-.05,'THE ASHBRINGER',118.,.09); T(w+.2,r.t-.1,'A SON DID THIS',118.,.09,'FF5040')
# who he was
S1=r.t; a=r.say('a1',gap=.4); w=r.word('a1',9,a); w2=r.word('a1',14,a)
r.cut(a-.1,push(w-a+.1,at('M',5.6,15,-.3,50),dict(distance=4.)),guest=[M('M',CX,CY,0)],light=[lamp('M')],**STR)
GH=[DD(f'g{k}',('Diseased Ghoul','Marauding Skeleton','Marauding Corpse')[k%3],CX+3.2+(k%3)*1.9,CY+(-3,0,3,-1.6,1.6,4)[k%6],180,f=(P8,P9,P9)[k%3]) for k in range(6)]
r.cut(w-.05,push(w2-w+.05,at('M',5.,200,1.,52,(.6,0,1.5)),dict(distance=4.2)),guest=[M('M',CX,CY,0)]+GH,act=[dict(who='M',at=.2,strike='g1')]+[dict(who=f'g{k}',at=.1+.13*k,strike='M') for k in range(3)],light=[lamp('M')],**STR)
r.cut(w2-.05,push(r.t-w2,at('M',6.5,20,1.2,52,(.6,0,1.)),dict(distance=5.)),guest=[M('M',CX,CY,0)]+GH,act=[dict(who='M',at=.1,strike='g1')]+[fall(f'g{k}') for k in range(6)],light=[lamp('M')],**{**STR,'from':6.})
T(a,w,'HIGHLORD MOGRAINE',100.,.09); T(w2,r.t-.1,'ONLY ASH',130.,.09)
# in and out, alone
a=r.say('a2',gap=.4); w=r.word('a2',10,a); L=r.t-w+.2
r.cut(a-.1,push(w-a+.1,at('M',9.,184,2.4,56,(4,0,1.4)),dict(distance=7.5)),guest=[M('M',CX,CY,0)]+GH,act=[dict(who='M',at=.8,strike='g1'),dict(who='g0',at=.5,strike='M'),dict(who='g2',at=1.,strike='M')],light=[lamp('M')],**STR)
r.cut(w-.05,push(r.t-w,at('M',6.,0,.4,50),dict(distance=4.6)),guest=[M('M',CX-5,CY,0)],path=[dict(who='M',how='run',floor=True,key=[dict(at=0,place=[CX-6,CY,135.]),dict(at=L,place=[CX-6+2.6*L,CY,135.])])],light=[lamp('M')],**STR)
# someone he trusted
a=r.say('a3',gap=.5); w=r.word('a3',6,a)
r.cut(a-.1,push(w-a+.1,spot(3746,-5113,147,27,168,1.6,54),dict(distance=22.)),guest=[g1('KT',"Kel'Thuzad",P8,3746,-5113,168,142.5,scale=2.8)],**KTT)
r.cut(w-.05,push(r.t-w,spot(3746,-5113,151.6,17,164,-1.6,46),dict(distance=12.)),guest=[g1('KT',"Kel'Thuzad",P8,3746,-5113,168,142.5,scale=2.8)],**KTT)
a=r.say('a4',gap=.5)
r.cut(a-.1,push(r.t-a+.1,at("Re's head",2.4,24,.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[RN(CX,CY,0)],light=[lamp('Re')],**STR); T(r.word('a4',3,a),r.t-.1,'RENAULT',130.,.09,'FF5040')
# the ambush
S5=r.t; a=r.say('a5',gap=.45); w=r.word('a5',6,a); w2=r.word('a5',13,a)
r.cut(a-.1,push(w-a+.1,at('M',10.,30,3.,58,(1.,0,1.4)),dict(distance=8.)),guest=[M('M',CX,CY,0),RN(CX-6,CY-1,0)]+GH,**STR)
BIG=GH+[DD('A','Bile Spewer',CX+6,CY-1,180),DD('N','Deathknight',CX+5,CY+3,180)]
r.cut(w-.05,push(w2-w+.05,at('M',8.6,196,2.,54,(1.2,0,1.4)),dict(distance=6.6,angle=206)),guest=[M('M',CX,CY,0)]+BIG,act=[dict(who='M',at=k,strike='g1') for k in (.1,1.4)]+[dict(who=n,at=.15*i,strike='M') for i,n in enumerate(('g0','g1','g2','A','N'))]+[dict(who=n,at=1.5+.15*i,strike='M') for i,n in enumerate(('g0','g1','g2','A'))],shake=.3,light=[lamp('M')],**STR)
r.cut(w2-.05,push(r.t-w2,at('M',4.6,8,-.6,48,(0,0,1.5)),dict(distance=3.6)),guest=[M('M',CX,CY,0)]+GH,act=[fall(f'g{k}') for k in range(6)],light=[lamp('M')],**{**STR,'from':6.})
T(w,w2-.05,'A THOUSAND DEAD',104.,.09)
# the back
a=r.say('a6',gap=.5); w=r.word('a6',7,a)
r.cut(a-.1,push(w-a+.1,at('Re',4.6,30,.2,48,(1.4,.3,1.4)),dict(distance=3.6)),guest=[M('M',CX+3.4,CY,0),RN(CX,CY-.2,0)],act=[dict(who='Re',at=.4,strike='M')],light=[lamp('Re')],**STR)
r.cut(w-.05,push(r.t-w,at("M's head",2.,14,.02,42,(0,0,-.05)),dict(distance=1.45)),guest=[M('M',CX+3.4,CY,0),RN(CX+1.6,CY-.7,10)],light=[lamp('M')],**STR)
r.snd(r.t-.35,'props/snd/thunk.wav',0.)
S7=r.t; a=r.say('a7',gap=1.5)
r.cut(S7-.05,push(r.t-S7+.05,at("M's head",1.9,200,.05,42,(0,0,-.05)),dict(distance=1.6)),guest=[M('M',CX,CY,0),RN(CX-3.,CY-.4,8)],act=[dict(who='M',at=0,stand=8)],gaze=[look('M',turn=0.),look('M',at=.3,turn=70.)],light=[lamp('Re',(2.6,1.4,.8))],**STR) if False else r.cut(S7-.05,push(r.t-S7+.05,at('Re',4.4,20,.5,48,(1.,0,1.2)),dict(distance=3.)),guest=[M('M',CX,CY,0),RN(CX-1.8,CY,0)],act=[dict(who='M',at=0,stand=8)],light=[lamp('Re',(2.6,1.4,.8))],**STR)
# commander
a=r.say('a8',gap=.35); w=r.word('a8',8,a)
r.cut(a-.1,push(w-a+.1,at("Re's head",2.2,340,.02,42,(0,0,-.05)),dict(distance=1.7)),guest=[RN(CX,CY,0)],light=[lamp('Re')],**STR)
SMX={**SM,'exposure':1.7}
r.cut(w-.05,push(r.t-w,spot(1154,1398,35,17,0,2,54),dict(distance=9.,height=.4)),**SMX); T(w+.2,r.t-.1,'SCARLET COMMANDER',100.,.09,'FF5040')
a=r.say('a9',gap=.4); w=r.word('a9',3,a)
r.cut(a-.1,push(w-a+.1,spot(1152,1398,34.6,9.,25,.8,54),dict(distance=7.4)),**SMX)
r.cut(w-.05,push(r.t-w,spot(1156,1398,34.8,5.4,0,.3,44),dict(distance=4.4)),**SMX); T(w,r.t-.1,'100 TIMES',140.,.09)
# Naxxramas
S10=r.t; a=r.say('a10',gap=.5); w=r.word('a10',7,a); n=r.word('a10',14,a); f=r.word('a10',19,a)
r.cut(a-.1,push(w-a+.1,at("M's head",3.,12,.3,46,(0,0,-.1)),dict(distance=2.2)),guest=[g1('M','Highlord Mograine',P10,CX,CY,0,135.)],light=[lamp('M',(.8,1.8,3.6))],**STR)
r.cut(w-.05,push(n-w+.1,spot(2510,-3644,190,190,60,-40,58),dict(distance=135,height=-30)),minute=1180,exposure=1.2,**TH)
r.cut(n+.05,push(f-n,spot(2524,-2951,248,15,315,1.6,56),dict(distance=11)),**{**N4,'exposure':1.45})
r.cut(f-.0,push(r.t-f+.05,spot(2524,-2951,249.4,7,315,.6,46),dict(distance=4.6)),**{**N4,'exposure':1.45})
T(n,f-.05,'NAXXRAMAS',140.,.09,'60C0FF')
# into the Monastery
a=r.say('a11',gap=.15); w=r.word('a11',12,a)
r.cut(a-.1,push(w-a+.1,spot(2524,-2951,248.6,5.,280,.4,44),dict(distance=3.8,angle=292)),**{**N4,'exposure':1.45})
ME=g1('Me','Corvin',P10,1112.,1398.,0,31.); L=r.t-w+.3
r.cut(w-.05,push(r.t-w+.05,at('Me',4.6,180,.7,52,(1.,0,1.6)),dict(distance=3.8)),guest=[ME],path=[dict(who='Me',how='run',floor=True,key=[dict(at=0,place=[1112.,1398.,31.]),dict(at=L,place=[1112.+4*L,1398.,31.])])],**SMX)
a=r.say('a12',gap=8.2); r.end=r.t+2.; w=r.word('a12',4,a)
SP=[g1('Sp','Highlord Mograine',P10,1146.,1398.,0,32.)]
r.cut(a-.1,push(w-a+.1,at('Sp',7.,176,.6,52,(3.,0,1.7)),dict(distance=5.4)),guest=SP,light=[lamp('Sp',(.8,1.8,3.6),(-1.2,1.,2.4))],**SMX)
r.cut(w-.05,push(r.end-w+.05,at("Sp's head",3.6,8,-.05,44,(0,0,-.05)),dict(distance=1.35)),guest=SP,light=[lamp('Sp',(.8,1.8,3.6))],**SMX)
r.snd(r.t-8.,'props/snd/myson.wav',4.)
T(r.t-8.,r.t-.3,'THE SWORD REMEMBERS',84.,.09)
for q,(z,t0,t1) in enumerate((('My son',0,2.6),('watched me',2.6,6.),('die.',6.,7.9))): T(r.t-8.+t0,r.t-8.+t1,z,72.,.72,'FFFFFF')
T(r.t-.1,r.end,'NAXXRAMAS',140.,.08,'60C0FF'); T(r.t,r.end,'NOT OPEN IN FOREVER. YET.',66.,.155,'FFFFFF')
music(r,0,S5,'aa',-10,.1,.8); music(r,S5,S7-S5,'ab',-13,.3,.4); music(r,S7+.3,S10-S7-.3,'ad',-11,.8); music(r,S10,r.end-S10,'ac',-10,.6,1.4)
turned(r,CX,CY)
r.write()
