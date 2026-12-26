import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('moira'); T=titles(r)
mus(ia=r'CityMusic\Ironforge\IronForge Intro',ib=r'Musical Moments\battle\battle05',ic=r'Musical Moments\haunted\haunted02',id=r'Musical Moments\gloomy\gloomy02')
fx(stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
MX,MY,MZ=1384.6,-831.5,-87.6; EX,EY=1380.2,-831.6
TR={**BT,'exposure':1.7,'hide':['Princess Moira Bronzebeard','Emperor Dagran Thaurissan','Pippa','Lens']}; IF={**OUT,'exposure':2.6,'minute':720,'hide':['King Magni Bronzebeard','Pippa','Lens']}; IM_={**OUT,'exposure':1.45,'minute':720,'hide':['Pippa','Lens','Ironforge Guard','King Magni Bronzebeard']}
MO=lambda x=MX,y=MY,yaw=90,**k: g1('M','Princess Moira Bronzebeard',P8,x,y,yaw,MZ,**k); EM=lambda x=EX,y=EY,yaw=90,**k: g1('E','Emperor Dagran Thaurissan',P8,x,y,yaw,MZ,**k)
KX,KY,KZ=-4918.,-940.,501.6; KI=lambda yaw=90,**k: g1('K','King Magni Bronzebeard',C2,KX,KY,yaw,KZ,**k); ME=lambda x,y,yaw,z,**k: g1('Me','Maren',C5,x,y,yaw,z,without=[0],**k)
WM=lambda w='M',b=1.: [lamp(w,(3.2*b,1.8*b,.8*b),(1.4,1.2,1.8))]; CD=lambda w='M',b=1.: [lamp(w,(1.2*b,1.7*b,2.8*b),(1.4,1.2,1.8))]
PTY=lambda x,y,yaw: [ME(x,y,yaw,MZ),g1('p2','Perrin',C5,x+1.5,y+.5,yaw,MZ),g1('p3','Elaran',C2,x-1.4,y+.6,yaw,MZ),g1('p4','Morgan',C5,x+.7,y+1.9,yaw,MZ),g1('p5','Faelan',C6,x-.8,y+2.1,yaw,MZ)]
LD=(0,0,1.1)
# hook
r.t=.2; a=r.say('m0',gap=.45); w=r.word('m0',5,a)
r.cut(0,push(w+.05,at('E',12.,90,1.6,54,(2.2,0,1.2)),dict(distance=10.4)),guest=[MO(),EM()],**TR)
r.cut(w-.05,push(r.t-w,at("M's head",2.1,96,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[MO()],light=WM(),**TR)
T(.1,w-.05,'A RESCUE',150.,.09); T(w,r.t-.1,'YOU RUINED IT',124.,.09,'FF5040')
# the king
S1=r.t; a=r.say('m1',gap=.45); w=r.word('m1',7,a); w2=r.word('m1',8,a)
r.cut(a-.1,push(w-a+.1,at('K',5.4,95,.4,50,(0,0,1.2)),dict(distance=3.8)),guest=[KI()],light=WM('K',1.1),**IM_)
r.cut(w-.05,push(w2-w,at('M',3.6,92,.0,48,LD),dict(distance=2.8)),guest=[MO()],light=WM(),**TR)
r.cut(w2-.05,push(r.t-w2,at("K's head",3.,85,.5,44,(0,0,-.1)),dict(distance=2.4)),guest=[KI()],act=[em('K',.4,18)],light=WM('K',1.1),**IM_)
T(a+.2,w-.05,'KING MAGNI',130.,.09); T(w,w2+.1,'MOIRA',160.,.09)
# the emperor
a=r.say('m2',gap=.45); w=r.word('m2',7,a); w2=r.word('m2',12,a)
r.cut(a-.1,push(w-a+.1,at('E',5.4,92,-.4,50,(0,0,1.2)),dict(distance=3.8)),guest=[EM()],act=[em('E',.4,1)],light=WM('E'),**TR)
r.cut(w-.05,push(w2-w,at('M',4.,80,.1,48,LD),dict(distance=3.2)),guest=[MO()],light=[lamp('M',(2.6,.8,3.4),(1.2,1.,1.6))],**TR)
r.cut(w2-.05,push(r.t-w2,spot(1382,-831,-85,34,90,6,56),dict(distance=26)),guest=[MO(),EM()],**TR)
T(a+.3,w-.05,'EMPEROR THAURISSAN',94.,.09,'FF7030'); T(w,w2-.05,'"UNDER A SPELL"',104.,.09,'D080FF')
# the order
a=r.say('m3',gap=.45); w=r.word('m3',9,a)
r.cut(a-.1,push(w-a+.1,at('K',8.,173,.6,52,(0,1.25,1.1)),dict(distance=6.8)),guest=[KI(),ME(KX,KY+2.5,270,KZ)],act=[em('K',.2,25)],gaze=[look('K','Me'),look('Me','K')],light=WM('K',1.2),**IM_)
r.cut(w-.05,push(r.t-w,at('K',3.8,85,.5,46,(0,0,1.25)),dict(distance=3.)),guest=[KI()],light=WM('K',1.1),act=[em('K',.3,1)],**IM_)
T(w,r.t-.1,'BRING HER HOME',116.,.09)
# you do it
S4=r.t; a=r.say('m4',gap=.35); w=r.word('m4',4,a); w2=r.word('m4',10,a); L=w2-w+.3; HY_=-795.
P0=PTY(1382.,HY_,270); 
r.cut(a-.1,push(w-a+.1,at('Me',4.4,250,.0,50),dict(distance=3.4)),guest=P0,**TR)
r.cut(w-.05,push(w2-w,at('Me',8.6,276,.9,56,(-.0,1.,1.5)),dict(distance=6.8)),guest=P0,path=[run(g['who'],(0,g['place'][0],g['place'][1],MZ),(L,g['place'][0],g['place'][1]-5.5*L,MZ),ground=False) for g in P0],shake=.3,**TR)
r.cut(w2-.05,push(r.t-w2,at('E',7.4,78,1.2,54,(1.2,0,1.1)),dict(distance=6.2)),guest=[EM(EX,EY),ME(EX+2.4,EY,180,MZ)],act=[dict(who='Me',at=.2,strike='E'),dict(who='E',at=.1,strike='Me'),dict(who='E',at=1.2,stand=7)],light=WM('E'),shake=.4,**TR); r.snd(w2+1.1,'props/snd/stab.wav',0.)
T(w2+.8,r.t-.05,'DEAD',150.,.09,'FF5040')
# she runs to him
S5=r.t; a=r.say('m5',gap=.6); L=1.1
r.cut(a-.1,push(r.t-a+.1,at('E',6.4,70,1.4,52,(1.,.3,.7)),dict(distance=5.)),guest=[MO(EX+4.6,EY,180),EM()],act=[dict(who='E',at=-4.,stand=7),dict(who='M',at=1.25,stand=8)],path=[run('M',(0,EX+4.6,EY,MZ),(L,EX+1.2,EY,MZ),ground=False)],light=WM('E'),**{**TR,'from':7.})
a=r.say('m6',gap=.9); w=r.word('m6',4,a); w2=r.word('m6',6,a)
BD=[MO(EX+1.2,EY,90),EM()]; BA=[dict(who='E',at=-4.,stand=7)]
r.cut(a-.1,push(w2-a+.05,at('M',3.8,86,.0,48,LD),dict(distance=2.3)),guest=BD,act=BA+[em('M',.1,5)],light=WM(b=1.2),**{**TR,'from':7.})
r.cut(w2-.05,push(r.t-w2,at("M's head",2.,92,.0,42,(0,0,-.05)),dict(distance=1.35)),guest=BD,act=BA,light=WM(b=1.3),**{**TR,'from':7.})
T(r.word('m6',10,a),r.t-.1,'MY HUSBAND',140.,.09,'FF5040'); r.snd(r.word('m6',10,a)+.3,'props/snd/bell2.wav',-2)
# the queen
S7=r.t; a=r.say('m7',gap=.8); W=[r.word('m7',k,a) for k in (4,8,11)]
r.cut(a-.1,push(W[0]-a+.1,at('M',4.6,94,-.3,50,LD),dict(distance=3.6)),guest=[MO()],light=WM(),**TR)
r.cut(W[0]-.05,push(W[1]-W[0],at('M',5.6,92,-.6,50,(0,0,1.2)),dict(distance=4.2)),guest=[MO()],light=WM(),**TR)
r.cut(W[1]-.05,push(W[2]-W[1],at('E',7.,90,.3,50,(.9,0,1.)),dict(distance=6.)),guest=[MO(EX+1.7,EY,100),EM(EX,EY,80)],gaze=[look('M','E'),look('E','M')],light=WM('E'),**TR)
r.cut(W[2]-.05,push(r.t-W[2],at('M',3.,96,.0,46,(0,0,1.05)),dict(distance=2.)),guest=[MO()],light=WM(),gaze=[look('M',tilt=-18.)],**TR)
T(W[0],W[1]-.05,'THE QUEEN',140.,.09); T(W[1],W[2]-.05,'MARRIED',140.,.09); T(W[2]+.3,r.t-.1,'HIS CHILD',140.,.09,'FF7030')
# the heir
a=r.say('m8',gap=.45); w=r.word('m8',8,a)
r.cut(a-.1,push(w-a+.1,at('E',5.4,60,2.2,50,(.6,0,.4)),dict(distance=4.4)),guest=BD,act=BA+[dict(who='M',at=-4.,stand=8)],light=CD('E'),**{**TR,'from':7.})
r.cut(w-.05,push(r.t-w,spot(-4845,-1045,506,24,131,2.,58),dict(distance=17)),guest=[],**{**IF,'hide':['Pippa','Lens']}); T(w+.2,r.t-.1,'HEIR TO IRONFORGE',100.,.09)
# the war
S9=r.t; a=r.say('m9',gap=.6); w=r.word('m9',3,a); w2=r.word('m9',14,a); BX,BY=-7880.,-2200.
AR=[g1(f'a{j}',('Anvilrage Guardsman','Anvilrage Warden')[j%2],P9,BX-1.8*(j//4),BY-2.7+1.8*(j%4)+(.6 if (j//4)%2 else 0),0) for j in range(12)]; L=w2-w+.3
r.cut(a-.1,push(w-a+.1,at("M's head",2.,80,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[MO()],light=WM(),**TR)
r.cut(w-.05,push(w2-w,at('a1',9.,8,1.2,56,(-1.,-.8,1.2)),dict(distance=6.6)),guest=AR,path=[run(g['who'],(0,*g['place'][:2]),(L,g['place'][0]+3.*L,g['place'][1])) for g in AR],light=WM('a1'),shake=.25,minute=1160,**{**OUT,'exposure':1.35})
r.cut(w2-.05,push(r.t-w2,at('M',5.,92,-.8,50,(0,0,1.3)),dict(distance=3.8)),guest=[MO()],light=[lamp('M',(4.,1.4,.5),(1.4,1.2,1.8))],**TR)
T(w+.4,w2-.05,'THEY LOST THE WAR',100.,.09); T(w2,r.t-.1,'YOU GAVE IT TO THEM',94.,.09,'FF5040')
# even in death
S10=r.t; a=r.say('m10',gap=.9); w=r.word('m10',7,a); w2=r.word('m10',10,a)
r.cut(a-.1,push(w-a+.1,at('K',8.,177,.6,52,(0,1.25,1.1)),dict(distance=6.6)),guest=[KI(),ME(KX,KY+2.5,270,KZ)],gaze=[look('K','Me'),look('Me','K')],act=[em('Me',.2,1)],**IM_)
r.cut(w-.05,push(w2-w,at('K',4.,87,.6,46,(0,0,1.2)),dict(distance=3.4)),guest=[KI()],act=[em('K',.1,18)],light=WM('K',1.1),**IM_)
r.cut(w2-.05,push(r.t-w2,at("K's head",2.8,91,.55,42,(0,0,-.1)),dict(distance=2.1)),guest=[KI()],light=WM('K',1.1),gaze=[look('K',tilt=-20.)],**IM_)
T(w2,r.t-.1,'HE HAS WON',140.,.09,'FF7030')
# was she?
S11=r.t; a=r.say('m11',gap=.6); w=r.word('m11',7,a)
r.cut(a-.1,push(w-a+.1,at("M's head",2.2,110,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[MO()],light=[lamp('M',(2.6,.8,3.4),(1.2,1.,1.6))],**TR)
r.cut(w-.05,push(r.t-w,at('M',5.,90,.2,50,(-.6,0,1.1)),dict(distance=6.2)),guest=[MO()],light=WM(),**TR)
T(a+.2,w-.05,'UNDER A SPELL?',112.,.09,'D080FF')
a=r.say('m12',gap=.3); w=r.word('m12',2,a); r.end=r.t+2.2
r.cut(a-.1,push(r.end-a+.1,spot(1382,-831,-85.4,14,90,2.5,54),dict(distance=30,height=6.)),guest=[MO()],**TR)
T(a,r.end,'ASK HER',150.,.09)
music(r,0,S4,'ia',-10,.1,.8); music(r,S4,S5-S4,'ib',-12); music(r,S5,S9-S5,'ic',-9); music(r,S9,S10-S9,'ib',-14); music(r,S10,r.end-S10,'id',-9,.6,1.6)
r.write()
