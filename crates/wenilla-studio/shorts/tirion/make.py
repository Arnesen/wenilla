import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('tirion'); T=titles(r)
mus(ua=r'Musical Moments\gloomy\gloomy02',ub=r'Musical Moments\Sacred\Sacred01',uc=r'Musical Moments\battle\battle06',ud=r'Musical Moments\haunted\haunted02')
snds(loot__wav=r'Sound\Interface\LootCoinSmall.wav'); fx(stab=r'Doodad\BellTollAlliance')
PL={**OUT,'exposure':1.25,'minute':720}; HX,HY=2665.,-2470.; TX,TY=2820.,-1480.
TI=lambda x=HX,y=HY,yaw=180,**k: g1('T','Tirion Fordring',P9,x,y,yaw,**k); TL=lambda x,y,yaw,z=0,**k: g1('T','Lord Tirion Fordring',P9,x,y,yaw,z,**k)
TA=lambda x=TX,y=TY,yaw=30,**k: g1('S','Highlord Taelan Fordring',P7,x,y,yaw,**k); ME=lambda x,y,yaw,**k: g1('Me','Maren',C5,x,y,yaw,without=[0],**k)
EI=lambda x,y,yaw,z=0: g1('O','Mogar',P10,x,y,yaw,z,without=[0,2],look=[1,1,3,2,4])
SC=lambda n,i,x,y,yaw,**k: g1(n,i,P9,x,y,yaw,**k)
WM=lambda w='T',b=1.: [lamp(w,(2.4*b,1.6*b,.9*b),(1.6,1.2,2.))]; CD=lambda w='T',b=1.: [lamp(w,(1.2*b,1.6*b,2.6*b),(1.6,1.2,2.2))]
def item(t0,t1,f,text,y=.17):
    r.add('picture',at=t0,until=t1,file=f'../props/item/{f}.png',x=.5,y=y,width=.24); T(t0,t1,text,84.,y+.085,'FFFFFF'); r.snd(t0,'props/snd/loot.wav',-2)
# hook
r.t=.2; a=r.say('t0',gap=.45); w=r.word('t0',9,a)
r.cut(0,push(w+.05,at('T',7.6,180,.6,52),dict(distance=6.)),guest=[TI()],**PL)
r.cut(w-.05,push(r.t-w,at("T's head",2.4,196,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[TI()],light=WM(),**PL)
T(.1,w-.05,'THE SADDEST QUEST',100.,.09); T(w,r.t-.1,'STARTS LIKE THIS',110.,.09,'FFFFFF')
# by the river
S1=r.t; a=r.say('t1',gap=.45); w=r.word('t1',8,a); w2=r.word('t1',12,a)
r.cut(a-.1,push(w-a+.1,spot(2672,-2478,76,21,180,5,56),dict(distance=16.)),guest=[TI()],**PL)
r.cut(w-.05,push(w2-w,at('T',6.6,150,.5,50,(.2,.8,1.)),dict(distance=5.6)),guest=[TI(yaw=120),ME(HX-.9,HY+1.8,-60)],act=[dict(who='T',at=-3.,stand=1),dict(who='Me',at=-3.,stand=1)],light=WM(),**{**PL,'from':6.})
r.cut(w2-.05,push(r.t-w2,at("T's head",2.6,186,.0,44,(0,0,-.1)),dict(distance=2.)),guest=[TI()],light=WM(),**PL)
# tirion fordring
a=r.say('t2',gap=.5); w=r.word('t2',6,a); w2=r.word('t2',8,a); KX,KY=1700.,240.; LO={**OUT,'exposure':1.4,'minute':720}
r.cut(a-.1,push(w-a+.1,at('T',5.6,176,.1,48,(.3,.4,1.5)),dict(distance=4.6)),guest=[TI(yaw=150)],act=[em('T',.3,1)],light=WM(),**PL)
r.cut(w-.05,push(w2-w,at('T',3.2,172,-.1,46),dict(distance=2.5)),guest=[TI()],light=WM(),**PL)
r.cut(w2-.05,push(r.t-w2,at('T',5.6,8,-.7,50,(0,0,1.7)),dict(distance=4.)),guest=[TL(-8612.,772.,215,96.6)] if False else [TL(KX,KY,0,60.)],light=WM(),**LO)
T(w,w2-.05,'TIRION FORDRING',106.,.09); T(w2,r.t-.1,'LORD. PALADIN.',116.,.09,'F58CBA')
# the orc
S3=r.t; a=r.say('t3',gap=.45); w=r.word('t3',6,a); w2=r.word('t3',11,a)
r.cut(a-.1,push(w-a+.1,at('T',7.4,84,.4,52,(1.,0,1.4)),dict(distance=6.2)),guest=[TL(TX,TY,0),EI(TX+2.2,TY,180)],gaze=[look('T','O'),look('O','T')],act=[dict(who='T',at=-3.,stand=8)],**{**PL,'from':6.})
r.cut(w-.05,push(w2-w,at('T',7.4,96,.4,52,(1.,0,1.4)),dict(distance=6.2)),guest=[TL(TX,TY,0),EI(TX+2.2,TY,180)],gaze=[look('T','O'),look('O','T')],act=[dict(who='O',at=-3.,stand=8),em('T',.1,66)],**{**PL,'from':6.})
KN=[SC('k1','Scarlet Knight',TX-.7,TY+1.9,0),SC('k2','Scarlet Sentinel',TX-.7,TY-1.9,0)]
r.cut(w2-.05,push(r.t-w2,at('T',7.6,6,.5,50,(0,0,1.4)),dict(distance=5.8)),guest=[TI(TX,TY,0)]+KN,**PL)
T(w2,r.t-.1,'THEY TOOK EVERYTHING',90.,.09,'FF5040')
a=r.say('t4',gap=.55); w=r.word('t4',2,a); w2=r.word('t4',4,a)
r.cut(a-.1,push(w-a+.1,at('T',3.,10,.1,46),dict(distance=2.6)),guest=[TI(TX,TY,0)]+KN,**PL)
r.cut(w-.05,push(w2-w,spot(2850,-1450,175,110,200,24,56),dict(distance=100)),**PL)
r.cut(w2-.05,push(r.t-w2,at("T's head",2.2,350,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[TI(TX,TY,0)],light=CD(),**PL)
T(a,w-.05,'HIS NAME',140.,.09); T(w,w2-.05,'HIS HOME',140.,.09); T(w2,r.t-.1,'HIS SON',150.,.09)
# the grave
S5=r.t; a=r.say('t5',gap=.5); w=r.word('t5',9,a); w2=r.word('t5',17,a); GX,GY,GZ=1557.,-3285.,86.
r.cut(a-.1,push(w-a+.1,spot(GX,GY,GZ+1.5,15,200,3,54),dict(distance=12.)),**{**PL,'exposure':1.4})
r.cut(w-.05,push(w2-w,spot(GX,GY,GZ+.8,8,200,1.6,48),dict(distance=5.)),**{**PL,'exposure':1.4})
r.cut(w2-.05,push(r.t-w2,at('S',4.4,34,.0,48),dict(distance=3.2)),guest=[TA()],**PL)
item(w+.2,w2-.05,'hammer','A TOY HAMMER')
a=r.say('t6',gap=.5); w=r.word('t6',3,a)
r.cut(a-.1,push(w-a+.1,at('Me',5.,200,.9,50,(0,0,.9)),dict(distance=4.)),guest=[ME(GX-1.,GY-1.,40)],act=[dict(who='Me',at=-3.,stand=8)],**{**PL,'from':6.,'exposure':1.4})
r.cut(w-.05,push(r.t-w,at('T',5.6,150,.4,50,(.0,.9,1.4)),dict(distance=4.6)),guest=[TI(yaw=120),ME(HX-.9,HY+1.8,-60)],gaze=[look('T',tilt=-20.)],light=WM(),**PL)
item(a+.1,w-.05,'hammer','THE SAME HAMMER')
# taelan
S7=r.t; a=r.say('t7',gap=.45); w=r.word('t7',5,a); w2=r.word('t7',11,a)
SQD=[SC(f'k{j}',('Scarlet Knight','Scarlet Sentinel','Scarlet Invoker','Scarlet Hunter')[j%4],TX-1.8-1.6*(j//4),TY-3+2.*(j%4)+(.7 if j//4 else 0),30) for j in range(8)]
r.cut(a-.1,push(w-a+.1,at('S',6.,34,-.5,50),dict(distance=4.4)),guest=[TA()],**PL)
r.cut(w-.05,push(w2-w,at('S',9.4,30,.5,54,(-.6,0,1.5)),dict(distance=7.6)),guest=[TA()]+SQD,act=[em(f'k{j}',.3+.05*j,66) for j in range(8)],**PL)
r.cut(w2-.05,push(r.t-w2,at("S's head",2.3,44,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[TA()],light=CD('S'),**PL)
T(w-.2,w2-.05,'TAELAN FORDRING',102.,.09,'FF5040')
# disguise and hammer
a=r.say('t8',gap=.6); w=r.word('t8',3,a); w2=r.word('t8',7,a); L=w-a+w2-w+.3
r.cut(a-.1,push(w2-a+.05,at('Me',5.6,212,.7,54,(1.,0,1.6)),dict(distance=4.6)),guest=[SC('Me','Scarlet Knight',TX-9.,TY-5.,30),TA(TX+1.,TY+.8,210)]+[SC('k1','Scarlet Sentinel',TX+.6,TY+3.4,210),SC('k2','Scarlet Sentinel',TX+2.4,TY-1.8,210)],path=[run('Me',(0,TX-9.,TY-5.),(L,TX-9.+.866*3.2*L,TY-5.+.5*3.2*L))],**PL)
r.cut(w2-.05,push(r.t-w2,at('S',5.6,300,.2,48,(.75,.45,1.45)),dict(distance=4.4)),guest=[TA(),SC('Me','Scarlet Knight',TX+1.5,TY+.87,210)],gaze=[look('S','Me'),look('Me','S')],act=[em('Me',.3,1)],**PL)
item(w2+.2,r.t-.1,'hammer','HIS HAMMER')
# dreams
S9=r.t; a=r.say('t9',gap=.7); w=r.word('t9',5,a); w2=r.word('t9',16,a); w3=r.word('t9',22,a)
KNL=dict(act=[dict(who='S',at=.2,stand=8)])
r.cut(a-.1,push(w-a+.1,at('S',6.,34,.7,50,(0,0,1.1)),dict(distance=4.6)),guest=[TA()],**KNL,**PL)
r.cut(w-.05,push(w2-w,at("S's head",2.8,28,-.1,44,(0,0,-.1)),dict(distance=1.7)),guest=[TA()],light=CD('S'),**PL)
r.cut(w2-.05,push(w3-w2,at("S's head",2.4,60,.0,42,(0,0,-.05)),dict(distance=1.8)),guest=[TA()],gaze=[look('S',tilt=-25.)],light=CD('S'),**PL)
r.cut(w3-.05,push(r.t-w3,at("S's head",2.,30,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[TA()],light=WM('S'),**PL)
T(w3,r.t-.1,'TAKE ME TO HIM',116.,.09)
# the road
RX,RY=TX,TY
a=r.say('t10',gap=.7); L=r.t-a+.4
r.cut(a-.1,push(r.t-a+.1,at('S',7.,34,.6,54,(-.4,0,1.5)),dict(distance=6.)),guest=[TA(RX-7,RY-4.,30),ME(RX-7.4,RY-2.2,30)],path=[run('S',(0,RX-7,RY-4.),(L,RX-7+.866*5*L,RY-4.+.5*5*L)),run('Me',(0,RX-8.,RY-2.6),(L,RX-8.+.866*5*L,RY-2.6+.5*5*L))],**PL)
S11=r.t; a=r.say('t11',gap=.8); w=r.word('t11',6,a); w2=r.word('t11',9,a)
AMB=[SC('k1','Scarlet Knight',RX+2.2,RY+2.6,220),SC('k2','Scarlet Sentinel',RX+3.,RY+.4,205),SC('k3','Scarlet Knight',RX+1.4,RY-2.2,130),g1('I','Grand Inquisitor Isillien',P7,RX+5.,RY+2.6,210)]
r.cut(a-.1,push(w-a+.1,at('S',7.,200,1.2,54,(1.,0,1.5)),dict(distance=6.)),guest=[TA(RX,RY,30)]+AMB,**PL)
r.cut(w-.05,push(w2-w,at('I',4.4,214,-.2,48),dict(distance=3.6)),guest=[TA(RX,RY,30)]+AMB,act=[em('I',.1,25)],**PL)
r.cut(w2-.05,push(r.t-w2,at('S',7.2,110,1.2,52,(.8,0,1.)),dict(distance=6.)),guest=[TA(RX,RY,30)]+AMB[:3],act=[dict(who='k1',at=.0,strike='S'),dict(who='k2',at=.15,strike='S'),dict(who='k3',at=.3,strike='S'),dict(who='S',at=.8,stand=7)],shake=.4,**PL); r.snd(w2+.6,'props/snd/stab.wav',-1)
# too late
S12=r.t; a=r.say('t12',gap=1.1); w=r.word('t12',5,a); L=w-a+.3
r.cut(a-.1,push(w-a+.1,at('T',7.,34,.5,54,(0,0,1.5)),dict(distance=5.6)),guest=[TI(RX-14,RY-8.,30)],path=[run('T',(0,RX-14,RY-8.),(L,RX-14+.866*7*L,RY-8.+.5*7*L))],**PL)
r.cut(w-.05,push(r.t-w,at('T',6.,120,1.6,50,(.6,.2,.7)),dict(distance=4.6)),guest=[TI(RX-1.1,RY-.6,30),TA(RX,RY,30)],act=[dict(who='S',at=-4.,stand=7),dict(who='T',at=-3.,stand=8)],gaze=[look('T',tilt=-30.)],**{**PL,'from':7.})
T(w,r.t-.1,'TOO LATE',150.,.09,'FF5040')
# up again
S13=r.t; a=r.say('t13',gap=.5); w=r.word('t13',8,a); w2=r.word('t13',15,a); r.end=r.t+2.2
r.cut(a-.1,push(w-a+.1,at('T',6.,30,-.8,50,(0,0,1.7)),dict(distance=4.2)),guest=[TL(RX,RY,30)],act=[em('T',.5,15)],light=WM(b=1.2),**PL)
r.cut(w-.05,push(w2-w,at("T's head",2.3,20,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[TL(RX,RY,30)],light=WM(),**PL)
r.cut(w2-.05,push(r.end-w2+.05,at('Me',4.6,200,.5,54,(1.2,.3,1.7)),dict(distance=6.4)),guest=[ME(RX-4.,RY-2.3,30),TL(RX,RY,210)],gaze=[look('T','Me'),look('Me','T')],**PL)
T(w2,r.end,'IT WAS YOU',150.,.09)
music(r,0,S3,'ua',-10,.1,.8); music(r,S3,S5-S3,'uc',-14); music(r,S5,S11-S5,'ud',-10); music(r,S11,S12-S11,'uc',-12,.2,.5); music(r,S12,r.end-S12,'ub',-9,.6,1.6)
r.write()
