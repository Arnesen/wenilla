import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('pamela'); T=titles(r)
mus(pa=r'Musical Moments\haunted\haunted01',pb=r'Musical Moments\battle\battle02',pc=r'Musical Moments\Sacred\Sacred02',pd=r'Musical Moments\gloomy\gloomy01')
snds(loot__wav=r'Sound\Interface\LootCoinSmall.wav'); fx(stab=r'Doodad\BellTollAlliance')
D_={**OUT,'exposure':2.05,'minute':1150}; NI={**OUT,'exposure':2.1,'minute':1220}
PX,PY,PZ=1456.3,-3596.4,87.; SX,SY=1450.,-3690.
PA=lambda yaw=0,x=PX,y=PY,**k: g1('P','Pamela Redpath',P9,x,y,yaw,PZ,**k); ME=lambda x,y,yaw,z=0,**k: g1('Me','Maren',C5,x,y,yaw,z,without=[0],**k)
JO=lambda x,y,yaw,z=0,**k: g1('J','Joseph Redpath',P9,x,y,yaw,z,**k); CA_=lambda x=SX,y=SY,yaw=0,**k: g1('C','Captain Redpath',P9,x,y,yaw,**k); CO=lambda x=SX,y=SY,yaw=0,**k: g1('C','Redpath the Corrupted',P9,x,y,yaw,**k)
u_=lambda n,i,x,y,yaw,**k: g1(n,i,P9,x,y,yaw,**k)
WM=lambda w='P',b=1.: [lamp(w,(2.4*b,1.7*b,1.*b),(1.5,1.1,1.6))]; CD=lambda w='P',b=1.: [lamp(w,(1.2*b,1.7*b,2.8*b),(1.6,1.2,2.2))]; RD=lambda w='C',b=1.: [lamp(w,(3.6*b,1.2*b,.5*b),(1.8,1.2,1.8),9.)]
def item(t0,t1,f,text,y=.17):
    r.add('picture',at=t0,until=t1,file=f'../props/item/{f}.png',x=.5,y=y,width=.24); T(t0,t1,text,84.,y+.085,'FFFFFF'); r.snd(t0,'props/snd/loot.wav',-2)
LP=(0,0,.75)
# hook
r.t=.2; a=r.say('p0',gap=.45); w=r.word('p0',8,a)
r.cut(0,push(w+.05,at('P',5.2,8,.9,50,(0,0,.9)),dict(distance=3.8)),guest=[PA()],light=WM(),**D_)
r.cut(w-.05,push(r.t-w,at("P's head",2.,14,.0,42,(0,0,-.08)),dict(distance=1.4)),guest=[PA()],light=WM(),**D_)
T(.1,w-.05,'SHE IS STILL WAITING',96.,.09); T(w,r.t-.1,'FOR HER DAD',124.,.09,'FFFFFF')
# the doll
S1=r.t; a=r.say('p1',gap=.45); w=r.word('p1',4,a)
r.cut(a-.1,push(w-a+.1,at('P',2.8,350,.1,46,LP),dict(distance=2.3)),guest=[PA()],act=[em('P',.2,3)],light=WM(),**D_)
r.cut(w-.05,push(r.t-w,at('P',4.8,4,.3,50,(0,.55,.8)),dict(distance=4.2)),guest=[PA(30),ME(PX+.5,PY+1.15,240,PZ)],act=[dict(who='Me',at=-3.,stand=8),em('P',.2,1)],light=WM(),**{**D_,'from':6.})
T(a+.1,w-.05,'PAMELA',150.,.09); item(r.word('p1',9,a)-.2,r.t-.1,'doll','HER DOLL')
# dead
a=r.say('p2',gap=.9)
r.cut(a-.1,push(r.t-a+.1,at('P',3.,14,.0,46,(0,0,.8)),dict(distance=1.9)),guest=[PA()],gaze=[look('P',tilt=12.)],light=CD(b=1.2),**D_); T(r.word('p2',7,a),r.t-.1,'DEAD',150.,.09,'60C0FF')
# joseph
S3=r.t; a=r.say('p3',gap=.45); w=r.word('p3',5,a); w2=r.word('p3',14,a); w3=r.word('p3',20,a); L=w3-w2+.3
r.cut(a-.1,push(w-a+.1,at('C',5.,6,-.5,50,(0,0,1.6)),dict(distance=3.8)),guest=[CA_()],light=WM('C'),**D_)
MI=[u_(f'm{j}','Redpath Militia',SX-1.8-1.5*(j//4),SY-2.7+1.8*(j%4)+(.6 if j//4 else 0),0) for j in range(8)]
r.cut(w-.05,push(w2-w,at('C',8.6,4,.6,54,(-.6,0,1.5)),dict(distance=6.8)),guest=[CA_()]+MI,act=[em(f'm{j}',.3+.07*j,15) for j in range(8)],light=WM('C'),**D_)
r.cut(w2-.05,push(w3-w2,at('C',5.4,185,.8,54,(1.,0,1.6)),dict(distance=6.6)),guest=[CA_()]+MI[:4],path=[run('C',(0,SX,SY),(L,SX+5.5*L,SY))]+[run(f'm{j}',(0,*MI[j]['place'][:2]),(L,MI[j]['place'][0]+5.5*L,MI[j]['place'][1])) for j in range(4)],**D_)
r.cut(w3-.05,push(r.t-w3,at('P',3.2,8,.4,48,LP),dict(distance=4.4)),guest=[PA()],light=WM(),**D_)
T(w-1.2,w2-.05,'JOSEPH REDPATH',106.,.09); T(w3,r.t-.1,'"STAY INSIDE"',112.,.09,'FFFFFF')
a=r.say('p4',gap=.5)
r.cut(a-.1,push(r.t-a+.1,at("P's head",2.2,340,.0,42,(0,0,-.08)),dict(distance=1.6)),guest=[PA()],light=CD(),**D_)
# turned
S5=r.t; a=r.say('p5',gap=.55); w=r.word('p5',6,a); w2=r.word('p5',9,a)
UD=[u_(f'z{j}',('Marauding Corpse','Marauding Skeleton')[j%2],SX+2.6+1.3*(j//3),SY-1.8+1.8*(j%3),180) for j in range(6)]
r.cut(a-.1,push(w-a+.1,at('C',7.6,200,1.6,54,(1.2,0,1.3)),dict(distance=6.2)),guest=[CA_()]+UD,act=[dict(who='C',at=.1,strike='z1')]+[dict(who=f'z{j}',at=.1+.12*j,strike='C') for j in range(3)],light=RD(),shake=.35,**NI)
r.cut(w-.05,push(w2-w,at('C',4.4,8,.0,48,(0,0,1.6)),dict(distance=3.)),guest=[CO()],act=[em('C',.05,15)],light=[lamp('C',(1.2,4.,1.2),(1.6,1.,2.))],shake=.4,**NI); r.snd(w,'props/snd/stab.wav',-1)
ZB=[u_(f'z{j}',('Marauding Corpse','Marauding Skeleton')[j%2],SX-1.8-1.5*(j//4),SY-2.7+1.8*(j%4)+(.6 if j//4 else 0),0) for j in range(8)]; L=r.t-w2+.3
r.cut(w2-.05,push(r.t-w2,at('C',9.,6,.8,56,(-.6,0,1.6)),dict(distance=6.6)),guest=[CO()]+ZB,path=[run(g['who'],(0,*g['place'][:2]),(L,g['place'][0]+3.2*L,g['place'][1])) for g in [CO()]+ZB],light=[lamp('C',(1.2,3.6,1.2),(1.6,1.,2.),12.)],shake=.3,**NI)
T(w,w2-.05,'THEY TURNED HIM',108.,.09,'60FF80'); T(r.word('p5',14,a),r.t-.1,'HIS OWN VILLAGE',108.,.09,'FF5040')
# years
S6=r.t; a=r.say('p6',gap=.7); w=r.word('p6',5,a); w2=r.word('p6',13,a)
r.cut(a-.1,push(w-a+.1,spot(SX,SY,88,32,0,7,56),dict(distance=26)),**D_)
r.cut(w-.05,push(w2-w,at('P',4.6,6,.7,50,(0,0,.9)),dict(distance=3.6)),guest=[PA()],act=[dict(who='P',at=-3.,stand=1)],light=WM(),**{**D_,'from':6.})
r.cut(w2-.05,push(r.t-w2,at('P',4.,186,.9,50,(0,0,.9)),dict(distance=5.6)),guest=[PA()],light=CD(),**D_); T(w2,r.t-.1,'FOR YEARS',140.,.09)
# chromie
S7=r.t; a=r.say('p7',gap=.6); w=r.word('p7',14,a); w2=r.word('p7',21,a); CX,CY,CZ=1452.8,-1279.9,68.6
CH=g1('H','Chromie',P9,CX,CY,183,CZ)
r.cut(a-.1,push(w-a+.1,at('H',4.8,186,.4,50,(0,0,.8)),dict(distance=3.2)),guest=[CH],act=[em('H',.6,1)],light=WM('H'),**D_)
r.cut(w-.05,push(w2-w,at("H's head",1.9,200,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[CH],light=WM('H'),**D_)
r.cut(w2-.05,push(r.t-w2,at("H's head",1.6,176,.0,42,(0,0,-.05)),dict(distance=1.4)),guest=[CH],act=[em('H',.1,11)],light=WM('H'),**D_)
T(a+.5,w-.05,'CHROMIE',150.,.09); T(w2,r.t-.1,'A LITTLE.',130.,.09,'FFFFFF')
# that night
S8=r.t; a=r.say('p8',gap=.55); w=r.word('p8',6,a); w2=r.word('p8',11,a)
r.cut(a-.1,push(w-a+.1,at('Me',6.4,200,1.4,54,(1.6,0,1.6)),dict(distance=5.4)),guest=[ME(SX-3.,SY,0),CA_(SX+1.,SY+.8)]+[u_(f'm{j}','Redpath Militia',SX+1.8*(j%2),SY-2.4+3.6*(j//2)+.4*j,0) for j in range(3)],light=RD(),**NI)
B1=[u_(f'm{j}','Redpath Militia',SX,SY-2.4+2.*j,0) for j in range(3)]; B2=[u_(f'z{j}',('Marauding Corpse','Marauding Skeleton')[j%2],SX+1.9,SY-2.4+2.*j,180) for j in range(3)]
r.cut(w-.05,push(w2-w,at('m1',8.4,60,1.4,54,(.9,0,1.1)),dict(distance=7.)),guest=B1+B2,act=[dict(who=f'z{j}',at=.1+.15*j,strike=f'm{j}') for j in range(3)]+[dict(who=f'm{j}',at=.9+.2*j,stand=7) for j in range(3)],light=RD('m1'),shake=.35,**NI)
r.cut(w2-.05,push(r.t-w2,at("C's head",2.4,14,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[CA_()],light=RD(),**NI); T(w2,r.t-.1,'YOU CANNOT SAVE HIM',94.,.09,'FF5040')
a=r.say('p9',gap=.7); w=r.word('p9',6,a)
r.cut(a-.1,push(w-a+.1,at('C',5.,30,1.,50,(0,0,1.)),dict(distance=4.)),guest=[CA_()]+UD[:3],act=[dict(who='z1',at=.1,strike='C'),dict(who='C',at=.75,stand=7)],light=RD(),shake=.35,**NI)
r.cut(w-.05,push(r.t-w,at('Me',8.8,80,.5,52,(1.3,0,1.4)),dict(distance=7.8)),guest=[ME(SX,SY,0),CO(SX+2.6,SY,180)],act=[dict(who='Me',at=.6,strike='C'),dict(who='C',at=1.1,strike='Me'),dict(who='Me',at=2.,strike='C')],light=[lamp('C',(1.2,3.6,1.2),(1.4,1.,2.))],shake=.3,**NI)
T(w,r.t-.1,'STOP HIM YOURSELF',102.,.09,'60FF80')
a=r.say('p10',gap=.8); w=r.word('p10',6,a)
r.cut(a-.1,push(w-a+.1,at('Me',8.6,84,1.2,52,(1.2,0,1.)),dict(distance=7.6)),guest=[ME(SX,SY,0),CO(SX+2.4,SY,180)],act=[dict(who='C',at=.15,stand=7)],light=CD('C'),**NI)
r.cut(w-.05,push(r.t-w,at('J',5.4,10,-.3,50,(0,0,1.6)),dict(distance=4.)),guest=[JO(SX,SY,0)],light=CD('J',1.3),**NI); T(w+.2,r.t-.1,'FREE',150.,.09,'FFFFFF')
# smiling
S11=r.t; a=r.say('p11',gap=.7); w=r.word('p11',8,a); w2=r.word('p11',14,a)
r.cut(a-.1,push(w-a+.1,at('P',3.4,8,.2,48,LP),dict(distance=2.4)),guest=[PA()],act=[em('P',.5,4)],light=WM(b=1.2),**D_)
r.cut(w-.05,push(w2-w,at("P's head",2.,12,.0,42,(0,0,-.08)),dict(distance=1.6)),guest=[PA()],act=[em('P',.2,1)],light=WM(b=1.2),**D_)
r.cut(w2-.05,push(r.t-w2,at('J',5.,196,.3,52,(0,.2,1.4)),dict(distance=3.8)),guest=[PA(180),JO(PX-3.2,PY,0,PZ)] if False else [PA(0),JO(PX+2.6,PY,180,PZ)],path=[],light=WM(b=1.2),**D_)
T(w2,r.t-.1,'COMING HOME',130.,.09)
a=r.say('p12',gap=.3); w=r.word('p12',6,a); r.end=r.t+2.2
r.cut(a-.1,push(w-a+.1,at('P',4.8,4,.3,50,(0,.55,.7)),dict(distance=4.2)),guest=[PA(30),ME(PX+.5,PY+1.15,240,PZ)],act=[dict(who='Me',at=-3.,stand=1),em('P',.2,3)],light=WM(),**{**D_,'from':6.})
r.cut(w-.05,push(r.end-w+.05,at("P's head",1.9,10,.0,42,(0,0,-.08)),dict(distance=1.45)),guest=[PA()],act=[em('P',.8,3)],light=WM(b=1.2),**D_)
T(r.word('p12',9,a),r.end,'LOTS OF SUGAR',120.,.09,'FFB0D0')
music(r,0,S5,'pa',-9,.1,.8); music(r,S5,S6-S5,'pb',-14); music(r,S6,S8-S6,'pd',-10); music(r,S8,S11-S8,'pb',-14); music(r,S11,r.end-S11,'pc',-9,.6,1.6)
r.write()
