import sys; sys.path.insert(0,'.')
from epic import *
P12=S+'/takes/cast12.take'
r=begin('hero'); T=titles(r)
mus(ka=r'Musical Moments\gloomy\gloomy02',kb=r'Musical Moments\battle\battle02',kc=r'CityMusic\Orgrimmar\orgrimmar02-zone',kd=r'CityMusic\Orgrimmar\orgrimmar_intro-moment',ke=r'Musical Moments\haunted\haunted01')
fx(stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde',mur=r'Creature\Murloc\mMurlocAggroOld')
RX,RY,RA=-10632.,-3009.,355; BX,BY,BA=-11332.,-3398.,260; CX,CY,CA=-11651.,-3086.,38; QX,QY,QZ=-10498.,-3254.,21.
SW={**OUT,'exposure':1.45}; NI={**OUT,'exposure':1.6,'minute':1190}; BL={**OUT,'exposure':1.2}; RE='FF5040'
TB=lambda x,y,yaw,z=0,**k: {**m1('H',8331,x,y,yaw,1.,z),**k}
GH=lambda x=RX,y=RY,yaw=RA,**k: g1('H','Fallen Hero of the Horde',P12,x,y,yaw,0,**k)
ME=lambda x,y,yaw,z=0: g1('Me','Gorrak',P10,x,y,yaw,z,without=[0,2],look=[1,0,2,1,3])
MEN=lambda n,x,y,yaw,**k: ranks(n,x,y,yaw,orc,**k)
SO=lambda j,x,y,yaw: m1(f's{j}',(6789,7838,11584,5048,11543)[j%5],x,y,yaw)
SV=lambda n,mod,x,y,yaw: m1(n,mod,x,y,yaw)
PUR=lambda w,b=1.,p=(1.4,.8,1.2): [lamp(w,(3.*b,.8*b,4.*b),p,7.)]
def item(t0,t1,f,text,y=.17): r.add('picture',at=t0,until=t1,file=f'../props/item/{f}.png',x=.5,y=y,width=.24); T(t0,t1,text,84.,y+.085,'FFFFFF'); r.snd(t0,'props/snd/loot.wav',-2)
# hook
r.t=.2; a=r.say('h0',gap=.7); w=r.word('h0',5,a)
r.cut(0,push(w+.05,at('H',7.,RA,.4,52,(0,0,1.7)),dict(distance=5.)),guest=[GH()],light=BLU('H',.7),**NI)
r.cut(w-.05,push(r.t-w,at("H's head",2.6,RA+14,.0,44,(0,0,-.05)),dict(distance=2.)),guest=[GH()],light=BLU('H',.8),**NI); T(w-.2,r.t-.1,'WAITING FOR A LETTER',90.,.09)
# trebor
S1=r.t; a=r.say('h1',gap=.4); w=r.word('h1',9,a); w2=r.word('h1',15,a); w3=r.word('h1',18,a)
r.cut(a-.1,push(w-a+.1,at('H',4.8,98,-.4,50,(0,0,1.7)),dict(distance=3.6)),guest=[TB(1949,-4290,90)],light=WMM('H',.7),**{**HOLD,'exposure':1.1}); T(r.word('h1',3,a)-.1,w-.05,'TREBOR',160.,.09)
r.cut(w-.05,push(w2-w,spot(-11900,-3208,0,120,40,24,55),dict(distance=95.)),**BL); T(w+.6,w2-.05,'THE BLASTED LANDS',104.,.09,RE)
r.cut(w2-.05,push(w3-w2,at('H',8.4,BA,.8,56,(0,0,1.6)),dict(distance=7.)),guest=[TB(BX,BY,BA)]+MEN(11,BX,BY,BA),**BL); T(w2,w3-.03,'19 MEN',160.,.09)
r.cut(w3-.05,push(r.t-w3,at("H's head",2.6,BA+16,.0,44,(0,0,-.05)),dict(distance=2.1)),guest=[TB(BX,BY,BA)]+MEN(8,BX,BY,BA),gaze=[look('H',turn=34.)],**BL); T(r.word('h1',21,a)-.1,r.t-.05,'WAIT FOR ORDERS',110.,.09)
a=r.say('h2',gap=.6); w=r.word('h2',5,a)
r.cut(a-.1,push(w-a+.1,at('H',5.4,BA+176,.8,52,(0,.6,1.7)),dict(distance=6.4)),guest=[TB(BX,BY,BA)],act=[em('H',.2,274)],**BL)
L=r.t-w+.3; B0=pt(BX,BY,BA,-6.*L,0.); G=[TB(*B0,BA)]+MEN(11,*B0,BA)
r.cut(w-.05,push(r.t-w,at('H',10.,BA-6,2.,56,(0,0,1.6)),dict(distance=7.6)),guest=G,path=[go(g,BA,6.*L,L) for g in G],shake=.3,**BL); T(w,r.t-.05,'SO HE MARCHED',118.,.09,RE); r.snd(w,'props/snd/bell2.wav',-2)
# the trap
S3=r.t; a=r.say('h3',gap=.6); w=r.word('h3',4,a); w2=r.word('h3',6,a); w3=r.word('h3',8,a); w4=r.word('h3',11,a)
r.cut(a-.1,push(w-a+.1,at('A',13.,CA,-.8,56,(0,0,4.)),dict(distance=10.)),guest=[m1('A',10543,CX,CY,CA,1.4)],act=[em('A',.2,15)],light=RD('A'),shake=.3,**BL)
r.cut(w-.05,push(w2-w,at('s0',6.4,CA,.2,52,(0,-.9,1.7)),dict(distance=5.2)),guest=[{**SO(0,CX,CY,CA)},SO(1,CX-.8,CY-1.9,CA),SO(1+5,CX-1.,CY+1.9,CA)],act=[em('s0',.0,25)],light=PUR('s0'),**BL)
r.cut(w2-.05,push(w3-w2,at('s2',9.,CA,-.2,54,(0,-1.4,2.2)),dict(distance=7.4)),guest=[SO(2,CX,CY,CA),SO(4,CX-1.,CY-3.4,CA)],act=[em('s2',.0,15)],**BL)
G=[TB(CX,CY,CA)]; L=w4-w3+.3
r.cut(w3-.05,push(w4-w3,at('H',6.4,CA+8,.4,54,(0,0,1.6)),dict(distance=5.4)),guest=G+[SO(2,*pt(CX,CY,CA,-7.,2.),CA),SO(3,*pt(CX,CY,CA,-7.,-2.),CA)],path=[go(G[0],CA,7.*L,L)],shake=.5,**BL); T(w3,w4-.05,'HE RAN',160.,.09,RE)
OO=MEN(6,CX,CY,CA+180,sp=2.4,back=0.); 
r.cut(w4-.05,push(r.t-w4,at("H's head",2.2,CA+10,.02,44,(0,0,-.05)),dict(distance=1.6)),guest=[TB(CX,CY,CA)],act=[em('H',.1,20) if False else em('H',.1,1)],light=RD('H',.8,(-1.6,1.,2.)),shake=.4,**BL); r.snd(w4+.2,'props/snd/stab.wav',-4)
# back, alone
a=r.say('h4',gap=.6); w=r.word('h4',9,a); w2=r.word('h4',10,a); w3=r.word('h4',14,a)
G=[TB(BX,BY,BA)]; L=w-a+.5
r.cut(a-.1,push(w-a+.1,at('H',7.6,BA+172,1.2,56,(0,.8,1.8)),dict(distance=8.6)),guest=G,path=[go(G[0],BA,6.5*L,L)],shake=.3,**BL)
r.cut(w-.05,push(w2-w,spot(BX,BY,14,34,BA+20,8,54),dict(distance=30.)),guest=[TB(BX,BY,BA)],**BL); T(w,w2,'ALONE',170.,.09)
RG=[SO(j,*pt(BX,BY,BA,2.6*math.cos(j*1.256),2.6*math.sin(j*1.256)),(BA+180+j*72)%360) for j in range(5)]
r.cut(w2-.05,push(w3-w2,at('H',9.,BA+30,3.2,56,(0,0,1.4)),dict(distance=7.6)),guest=[TB(BX,BY,BA)]+RG,act=[dict(who=f's{j}',at=.1*j,strike='H') for j in range(5)],light=RD('H',.7),shake=.5,**BL)
r.cut(w3-.05,push(r.t-w3,at('H',5.,BA+50,2.8,50,(0,0,.4)),dict(distance=4.)),guest=[TB(BX,BY,BA)]+RG[:3],act=[fall('H',-4.)],light=RD('H',.7),**{**BL,'from':7.})
# the souls
S5=r.t; a=r.say('h5',gap=.6); w=r.word('h5',8,a); w2=r.word('h5',14,a); w3=r.word('h5',18,a)
r.cut(a-.1,push(w-a+.1,at('o1',7.6,BA,3.4,54,(0,0,.4)),dict(distance=6.6)),guest=MEN(8,BX,BY,BA),act=[fall(f'o{j}',-4.) for j in range(8)],**{**BL,'from':7.})
r.cut(w-.05,push(w2-w,at('o1',5.6,BA+20,1.6,52,(0,0,1.1)),dict(distance=4.6)),guest=MEN(4,BX,BY,BA)+[m1('A',10543,*pt(BX,BY,BA,-5.,0),BA,1.2)],act=[dict(who=f'o{j}',at=-3.,stand=8) for j in range(4)]+[dict(who='A',at=.2,cast=686,takes=2.)],light=PUR('o1',2.,(1.,.4,2.4)),shake=.4,**{**BL,'from':6.}); T(w+.6,w2-.05,'THEIR SOULS',136.,.09,'C080FF')
r.cut(w2-.05,push(w3-w2,at('v0',4.4,BA+10,-.2,50,(0,0,1.3)),dict(distance=3.6)),guest=[SV('v0',6855,BX,BY,BA)],light=PUR('v0',2.),**BL)
r.cut(w3-.05,push(r.t-w3,at('v0',9.,BA,.6,56,(0,0,1.6)),dict(distance=10.6)),guest=[SV(f'v{j}',(6855,6847,6874,6869)[j%4],*pt(BX,BY,BA,-1.6*(j//4),(j%4-1.5)*2.2),BA) for j in range(8)],light=PUR('v0',1.6),**BL); T(r.word('h5',21,a),r.t-.05,'STILL ON GUARD',112.,.09,'C080FF')
# the border
S6=r.t; a=r.say('h6',gap=.8); w=r.word('h6',9,a); w2=r.word('h6',13,a); g=GH(RX-9.,RY+.8,RA); L=w-a-.3
r.cut(a-.1,push(w-a+.1,at('H',9.,RA+170,1.4,56,(2.,0,1.7)),dict(distance=7.4)),guest=[g],light=BLU('H',.6),**SW) if False else r.cut(a-.1,push(w-a+.1,at('H',10.,RA+176,1.6,56,(0,1.,1.8)),dict(distance=8.)),guest=[GH()],light=BLU('H',.6),**NI)
r.cut(w-.05,push(w2-w,at('H',5.4,RA+6,.0,50,(0,0,1.7)),dict(distance=4.2)),guest=[GH()],light=BLU('H',.7),**NI)
r.cut(w2-.05,push(r.t-w2,at("H's head",2.4,RA-10,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[GH()],light=BLU('H',.9),**NI); T(w2,r.t-.1,'WHAT DID IT SAY?',112.,.09)
# the messenger and the murlocs
S7=r.t; a=r.say('h7',gap=.5); w=r.word('h7',8,a); w2=r.word('h7',12,a)
BE=m1('B',6570,QX,QY,357,1.,QZ)
r.cut(a-.1,push(w-a+.1,at('Me',7.6,RA,1.2,56,(0,0,1.7)),dict(distance=6.)),guest=[ME(RX-14.,RY+1.,175)] if False else [ME(RX,RY,RA)],path=[run('Me',(0,RX,RY),(3.4,*pt(RX,RY,RA,19.,0)))],**SW)
r.cut(w-.05,push(w2-w,at('B',4.6,350,1.6,50,(0,0,.7)),dict(distance=3.6)),guest=[BE],act=[dict(who='B',at=-3.,stand=1)],light=[lamp('B',(3.,2.,1.1),(1.4,1.2,2.2))],**{**SW,'from':6.,'exposure':1.7})
MU=[m1(f'm{j}',(5243,506,1995)[j%3],*pt(RX,RY,175,-1.8*(j//3),(j%3-1)*1.9+(.8 if j>2 else 0)),175) for j in range(6)]
r.cut(w2-.05,push(r.t-w2,at('m1',6.4,175,.3,54,(0,0,1.1)),dict(distance=4.8)),guest=MU,act=[em(f'm{j}',.1*j,15) for j in range(6)],light=GRN('m1',.6),shake=.3,**NI); r.snd(w2,'props/snd/mur.wav',-3.); T(w2,r.t-.05,'MURLOCS',150.,.09,'60FF80')
# the letter
S8=r.t; a=r.say('h8',gap=.7); w=r.word('h8',8,a)
r.cut(a-.1,push(w-a+.1,at('Me',5.6,200,.6,54,(-1.,0,1.4)),dict(distance=4.8)),guest=[ME(RX,RY,175),m1('m0',5243,*pt(RX,RY,175,2.,0),355),m1('m1',506,*pt(RX,RY,175,3.,2.2),355)],act=[dict(who='Me',at=.0,strike='m0'),dict(who='m0',at=.9,stand=7)],shake=.4,**SW)
r.cut(w-.05,push(r.t-w,at('Me',4.2,178,.1,48,(0,0,2.05)),dict(distance=3.4)),guest=[ME(RX,RY,175)],gaze=[look('Me',tilt=12.)],light=WMM('Me',.7),**SW); item(w,r.t-.05,'note','THE LETTER')
a=r.say('h9',gap=1.2); w=r.word('h9',3,a); TX,TY=1922.,-4133.
r.cut(a-.15,push(w-a+.15,at('T',5.6,284,.2,50,(0,0,1.8)),dict(distance=4.4)),guest=[g1('T','Thrall',P7,TX,TY,280,44.)],light=WMM('T',.8),**{**HOLD,'exposure':1.35}); T(a,w-.05,'"RETURN TO ORGRIMMAR"',86.,.09)
r.cut(w-.05,push(r.t-w,at("T's head",2.4,290,.0,44,(0,0,-.05)),dict(distance=1.9)),guest=[g1('T','Thrall',P7,TX,TY,280,44.)],light=WMM('T',.8),**{**HOLD,'exposure':1.35}); T(w,r.t-.1,'"YOUR FORCES INADEQUATE"',80.,.09)
a=r.say('h10',gap=1.2); w=r.word('h10',4,a)
r.cut(a-.1,push(r.t-a+.1,at("H's head",3.,RA+4,.0,46,(0,0,-.05)),dict(distance=1.8)),guest=[GH()],act=[em('H',1.2,18) if False else em('H',2.2,18)],light=BLU('H',.9),**NI); T(w,r.t-.1,'COME HOME',156.,.09); r.snd(w,'props/snd/bell2.wav',-1)
# the stones
S11=r.t; a=r.say('h11',gap=.6); w=r.word('h11',9,a); w2=r.word('h11',13,a)
r.cut(a-.1,push(w-a+.1,at('Me',5.4,BA+180,.6,54,(0,.5,1.6)),dict(distance=6.4)),guest=[ME(BX,BY,BA+180)] if False else [ME(BX,BY,BA)],**BL)
r.cut(w-.05,push(w2-w,at('v0',7.,BA,.4,54,(0,0,1.5)),dict(distance=5.8)),guest=[SV(f'v{j}',(6855,6847,6874,6869)[j%4],*pt(BX,BY,BA,-1.6*(j//4),(j%4-1.5)*2.2),BA) for j in range(8)],light=PUR('v0',1.6),**BL); T(w,w2-.05,'18 STONES',140.,.09,'C080FF')
r.cut(w2-.05,push(r.t-w2,at('Me',7.,BA+24,1.2,56,(1.4,0,1.5)),dict(distance=5.8)),guest=[ME(BX,BY,BA)]+[SV(f'v{j}',(6855,6847,6874)[j],*pt(BX,BY,BA,2.6,(j-1)*2.),BA+180) for j in range(3)],act=[dict(who='Me',at=0.,strike='v1')]+[dict(who=f'v{j}',at=1.+.5*j,stand=7) for j in range(3)],light=PUR('Me',1.6,(2.4,0,1.6)),shake=.5,**BL); r.snd(w2+.9,'props/snd/stab.wav',-3)
# salute
a=r.say('h12',gap=.4); w=r.word('h12',11,a); r.end=r.t+3.
r.cut(a-.1,push(w-a+.1,at('H',7.2,RA+170,1.5,58,(0,1.,1.8)),dict(distance=8.2,height=1.7)),guest=[GH()],light=BLU('H',.6),**NI)
n=last(r,'h12'); s_=r.word('h12',n,a)
r.cut(w-.05,push(r.end-w,at('Me',7.6,RA+62,.3,54,(-1.3,0,1.6)),dict(distance=8.4)),guest=[GH(),ME(*pt(RX,RY,RA,3.,0.),RA+180)] if False else [GH(),ME(*pt(RX,RY,RA,2.6,-.4),RA+174)],act=[em('Me',s_-w-.1,66),em('H',s_-w+1.1,66)],gaze=[look('H','Me')],light=BLU('H',.8),**NI); T(s_,r.end,'SALUTE',170.,.09)
music(r,0,S3,'ka',-10,.1,.6); music(r,S3,S5-S3,'kb',-12); music(r,S5,S8-S5,'ke',-10); music(r,S8,S11-S8,'kc',-10); music(r,S11,r.end-S11,'kd',-9,.3,1.6)
r.write()
