import sys; sys.path.insert(0,'.')
from kit20 import *
import math
r=begin('three'); T=titles(r)
mus(wa=r'CityMusic\Stormwind\stormwind05-zone',wb=r'Musical Moments\haunted\haunted01',wc=r'Musical Moments\battle\battle05',wd=r'Musical Moments\Sacred\Sacred02')
fx(stab=r'Doodad\BellTollAlliance')
LO=dict(without=[0,14],look=[1,2,6,3,5])
LL=lambda x,y,yaw,z=0,**k: g1('L','Varian Wrynn',P7,x,y,yaw,z,**k)
LT=lambda x,y,yaw,z=0,**k: g1('Lo','Morgan',C5,x,y,yaw,z,**{**LO,**k})
MD=lambda x,y,yaw,z=0,**k: g1('Me','Archmage Arugal',P7,x,y,yaw,z,**k)
GA=lambda x,y,yaw,z=0,**k: g1('Ga','Garona',P7,x,y,yaw,z,**k)
KEEP={**OUT,'exposure':1.25,'hide':['Highlord Bolvar Fordragon','Lady Katrana Prestor','Anduin Wrynn','Stormwind Royal Guard','Lens']}
KX,KY,KZ=-8447.,338.,122.
SQ=(-8612.,772.,96.6)
D_=dict(minute=720)
ORC=('Blackhand Veteran','Blackhand Elite',"Kor'kron Elite",'Blackhand Dreadweaver')
def horde(n,x,y,yaw,z=0,sp=2.,k0=0): 
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); o=[]
    for j in range(n):
        b=(j//4)*2.4; q=((j%4)-1.5)*sp+(.7 if (j//4)%2 else 0)
        o.append(g1(f'o{j}',ORC[(j*3+k0)%4 if j%5 else 0],P7,x-c*b-s*q,y-s*b+c*q,yaw,z))
    return o
def go(gs,yaw,d,v,z=0):
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw))
    return [run(g['who'],(0,*g['place'][:2]),(d,g['place'][0]+c*v*d,g['place'][1]+s*v*d)) for g in gs]
# hook
r.t=.2; a=r.say('t0',gap=.4); w=r.word('t0',6,a)
TR=lambda yaw=215: [LL(SQ[0],SQ[1],yaw,SQ[2]),LT(SQ[0]-.6,SQ[1]+1.1,yaw-6,SQ[2]),MD(SQ[0]+.9,SQ[1]-.95,yaw+6,SQ[2])]
r.cut(0,push(w+.05,spot(-11900,-3208,8,95,0,6,55),dict(distance=70)),**OUT)
r.cut(w-.05,push(r.t-w,at('L',8.2,215,.1,50,(0,0,1.4)),dict(distance=6.9)),guest=TR(),**D_,**OUT)
T(.1,w-.05,'EVERY WAR',130.,.09,'FF5040'); T(w,r.t-.1,'THREE FRIENDS',120.,.09)
# who
S1=r.t; a=r.say('t1',gap=.45); W=[r.word('t1',k,a) for k in (0,3,7,10,14)]
r.cut(W[0]-.1,push(W[1]-W[0]+.1,at('L',3.6,123,.1,46),dict(distance=2.9)),guest=[LL(KX,KY,125,KZ)],**KEEP)
r.cut(W[1]-.05,push(W[2]-W[1],at('Lo',3.8,232,.0,46),dict(distance=3.)),guest=[LT(SQ[0],SQ[1],215,SQ[2])],**D_,**OUT)
r.cut(W[2]-.05,push(W[3]-W[2],at('Me',4.4,350,-.2,46,(0,0,1.7)),dict(distance=3.4)),guest=[MD(-11060,-1985,350)],light=[lamp('Me',(1.6,1.8,3.))],minute=1100,**{**OUT,'exposure':1.5})
r.cut(W[3]-.05,push(W[4]-W[3],at('L',9.,220,1.4,52,(-1.,0,1.3)),dict(distance=8.)),guest=TR(),act=[em('L',.2,1),em('Me',1.,1)],gaze=[look('L','Lo'),look('Lo','L'),look('Me','L')],**D_,**OUT)
r.cut(W[4]-.05,push(r.t-W[4],at('L',7.6,208,-.2,50,(0,0,1.4)),dict(distance=6.6)),guest=TR(),act=[em('Lo',.1,11),em('L',.3,11),em('Me',.4,11)],**D_,**OUT)
T(W[0],W[1]-.05,'LLANE',150.,.09); T(W[0],W[1]-.05,'THE PRINCE',74.,.155,'FFFFFF'); T(W[1],W[2]-.05,'LOTHAR',150.,.09); T(W[1],W[2]-.05,'THE KNIGHT',74.,.155,'FFFFFF'); T(W[2],W[3]-.05,'MEDIVH',150.,.09); T(W[2],W[3]-.05,'THE MAGICIAN',74.,.155,'FFFFFF')
# the demon
S2=r.t; a=r.say('t2',gap=.45); w=r.word('t2',6,a); w2=r.word('t2',15,a)
KZN={**OUT,'exposure':1.45,'minute':1180}; KA=(-11060.,-1985.)
r.cut(a-.1,push(w-a+.1,at("Me's head",2.4,0,.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[MD(*KA,350)],light=[lamp('Me',(1.8,1.8,3.))],**KZN)
r.cut(w-.05,push(w2-w,at('Me',6.4,354,-.8,56,(0,0,2.6)),dict(distance=5.6)),guest=[MD(*KA,350),g1('De','Lord Kazzak',P8,KA[0]-4.,KA[1]+.7,350,scale=.55)],light=[lamp('Me',(3.4,1.,.6),(-2.,1.,3.))],**KZN)
r.cut(w2-.05,push(r.t-w2,at('De',9.,352,-1.5,52,(0,0,4.6)),dict(distance=6.6)),guest=[g1('De','Lord Kazzak',P8,*KA,350,scale=.55)],light=[lamp('De',(4.,1.2,.6),(3.,1.5,2.))],shake=.4,**KZN)
T(w2,r.t-.1,'SARGERAS',140.,.09,'FF5040')
# the tower
a=r.say('t3',gap=.4); w=r.word('t3',5,a); w2=r.word('t3',10,a)
r.cut(a-.1,push(w-a+.1,at("Me's head",1.8,330,.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[MD(*KA,350)],light=[lamp('Me',(1.2,3.6,1.))],**KZN)
r.cut(w-.05,push(w2-w,spot(-11110,-2000,70,156,320,10,56),dict(distance=140)),**{**OUT,'minute':1140,'exposure':1.3})
r.cut(w2-.05,push(r.t-w2,at('Me',5.,350,-.6,50,(0,0,1.8)),dict(distance=4.2)),guest=[MD(*KA,350)],act=[dict(who='Me',at=0,cast=686,takes=3.)],light=[lamp('Me',(1.2,3.6,1.))],**KZN)
T(w,w2-.05,'KARAZHAN',150.,.09)
# the portal
a=r.say('t4',gap=.45); w=r.word('t4',8,a); w2=r.word('t4',11,a)
r.cut(a-.1,push(w-a+.1,spot(-11900,-3208,6,70,16,2,56),dict(distance=56)),**OUT)
r.cut(w-.05,push(w2-w,spot(-11900,-3208,8,90,0,6,55),dict(distance=74)),**OUT)
H4=horde(16,-11850.,-3208.,0,0,2.2); L=r.t-w2+.2
r.cut(w2-.05,push(r.t-w2,at('o1',13.,4,1.6,56,(-2.,0,2.2)),dict(distance=8.5)),guest=H4,path=go(H4,0,L,6.5),shake=.35,**OUT)
T(w,w2-.05,'THE DARK PORTAL',116.,.09); T(w2,r.t-.1,'THE HORDE',140.,.09,'FF5040')
# lothar and medivh
S5=r.t; a=r.say('t5',gap=.45); w=r.word('t5',6,a); L=w-a+.3
RX_,RY_=-11020.,-1950.
r.cut(a-.1,push(w-a+.1,at('Lo',8.6,340,.6,55,(0,0,2.)),dict(distance=6.6,angle=335)),guest=[LT(-11030,-1990,350,mount=10672)],path=[run('Lo',(0,-11068,-1983.6),(L,-11068+7.5*L,-1983.6-1.3*L))],**KZN)
r.cut(w-.05,push(r.t-w,at('Lo',8.2,78,.3,50,(1.15,0,1.5)),dict(distance=6.6)),guest=[LT(KA[0],KA[1],0),MD(KA[0]+2.3,KA[1],180)],act=[dict(who='Lo',at=.3,strike='Me'),dict(who='Me',at=.95,stand=8)],light=[lamp('Lo',(1.8,1.8,3.))],**KZN)
r.snd(w+.75,'props/snd/stab.wav',-4)
# the orcs reach Stormwind
a=r.say('t6',gap=.4); w=r.word('t6',5,a)
GPX=lambda b,q: (-9068+.8*b-.6*q,434+.6*b+.8*q)
r.cut(a-.1,push(w-a+.1,spot(-9000,480,110,80,220,20,56),dict(distance=66)),minute=1180,**{**OUT,'exposure':1.3})
H6=[g1(f'o{j}',ORC[(j*3)%4],P7,*GPX(-8-(j//3)*2.6,((j%3)-1)*2.2),37,92.95) for j in range(12)]; L=r.t-w+.3
r.cut(w-.05,push(r.t-w,spot(*GPX(4,.5),94.4,11,217-180+14,1.6,56),dict(distance=9.)),guest=H6,path=[run(g['who'],(0,*g['place'][:2],92.95),(L,g['place'][0]+.8*5.5*L,g['place'][1]+.6*5.5*L,92.95),ground=False) for g in H6],shake=.35,minute=1180,**{**OUT,'exposure':1.45})
T(w,r.t-.1,'STORMWIND FALLS',116.,.09,'FF5040')
# the king
S7=r.t; a=r.say('t7',gap=.5); w=r.word('t7',8,a); w2=r.word('t7',12,a); w3=r.word('t7',15,a)
KK=LL(KX,KY,125,KZ); u=(math.cos(math.radians(305)),math.sin(math.radians(305)))
KE2={**KEEP,'exposure':.95}
r.cut(a-.1,push(w-a+.1,at('L',5.,125,.2,48),dict(distance=4.)),guest=[KK],light=[lamp('L',(2.,1.2,.6))],**KE2)
BH=GA(KX+1.7*u[0]-.5,KY+1.7*u[1]-.4,125,KZ)
r.cut(w-.05,push(w2-w,at('L',4.4,118,.2,46,(0,0,1.5)),dict(distance=3.6)),guest=[KK,GA(KX+2.6*u[0]-.9,KY+2.6*u[1]-.6,125,KZ)],light=[lamp('L',(2.,1.2,.6))],**KE2)
r.cut(w2-.05,push(w3-w2,at("L's head",2.5,110,.03,42,(0,0,-.08)),dict(distance=2.)),guest=[KK,BH],light=[lamp('L',(2.,1.2,.6))],act=[dict(who='Ga',at=.5,strike='L')],**KE2)
r.cut(w3-.05,push(r.t-w3,at("Ga's head",2.2,122,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[GA(KX,KY,125,KZ)],light=[lamp('Ga',(2.4,1.2,.6))],**KE2)
r.snd(w3-.05,'props/snd/stab.wav',-1); T(w3,r.t-.1,'GARONA',150.,.09,'FF5040')
# ships
a=r.say('t8',gap=.4); w=r.word('t8',5,a); w2=r.word('t8',12,a)
CTZ=[g1('c1','Davil Lightfire',P9,-850.3,-581.5,20),g1('c2','Pamela Redpath',P9,-851.2,-579.,20),g1('c3','Archmage Ansirem Runeweaver',P7,-852.4,-580.8,20) ]
r.cut(a-.1,push(w-a+.1,at('Lo',3.4,205,.1,46),dict(distance=2.4)),guest=[LT(-9000,475,40,0)] if False else [LT(SQ[0],SQ[1],215,SQ[2])],minute=1190,light=[lamp('Lo',(3.6,1.4,.5))],**{**OUT,'exposure':1.5})
r.cut(w-.05,push(w2-w,at('Lo',8.4,20,.9,52,(-.6,0,1.5)),dict(distance=7.)),guest=[LT(-850,-580,20)]+CTZ,minute=1150,**OUT)
r.cut(w2-.05,push(r.t-w2,spot(1870,240,80,130,0,40,56),dict(distance=105)),minute=720,**OUT)
T(w2,r.t-.1,'LORDAERON',140.,.09)
# the alliance
S9=r.t; a=r.say('t9',gap=.5); w=r.word('t9',7,a)
AL=[LT(-8040,-1520,340),g1('b1','King Magni Bronzebeard',C2,-8041.,-1517.8,340),g1('b2','Davil Lightfire',P9,-8041.6,-1522.,340),g1('b3','Archmage Ansirem Runeweaver',P7,-8043.4,-1519.6,340),g1('b4','Lady Sylvanas Windrunner',P7,-8043.,-1524.,340) if False else g1('b4','Elaran',C2,-8043.6,-1523.,340)]
SA=(SQ[0],SQ[1]); 
def sq(g,dx,dy): g['place']=[SA[0]+dx,SA[1]+dy,SQ[2]]; g['yaw']=215; g.update(ground=False,floor=True); return g
AS=[sq(AL[0],0,0),sq(AL[1],-.5,1.15),sq(AL[2],.95,-.95),sq(AL[3],1.0,1.9),sq(AL[4],2.4,-.6)]
r.cut(a-.1,push(r.t-a+.1,at('Lo',8.4,222,-.3,52,(.4,0,1.5)),dict(distance=6.4)),guest=AS,act=[em(g['who'],r.t-a-1.5+.1*i,(66,66,66,66,66)[i]) for i,g in enumerate(AS)],**D_,**OUT)
T(w,r.t-.1,'THE ALLIANCE',130.,.09,'60A0FF')
# blackrock
a=r.say('t10',gap=.5); w=r.word('t10',8,a); w2=r.word('t10',11,a)
BX,BY=-8020.,-1500.
OW=[g1('W','Warchief Rend Blackhand',P7,BX+2.6,BY-.9,160)]
H10=horde(8,BX+6.,BY-2.,340); L=w-a+.3
r.cut(a-.1,push(w-a+.1,at('Lo',7.,180,1.4,54,(1.,0,1.4)),dict(distance=6.)),guest=[LT(BX,BY,340)]+H10,path=[run('Lo',(0,BX,BY),(L,BX+.94*5.*L,BY-.34*5.*L))]+go(H10,340,L,5.6),shake=.3,**{**OUT,'minute':1140})
r.cut(w-.05,push(w2-w,spot(-7450,-1100,300,420,200,60,56),dict(distance=370)),**{**OUT,'minute':1150,'exposure':1.3})
r.cut(w2-.05,push(r.t-w2,at('Lo',9.2,70,1.8,50,(1.,-.3,1.1)),dict(distance=7.4)),guest=[LT(BX,BY,340)]+OW,act=[dict(who='Lo',at=.5,stand=7),em('W',1.6,15)],**{**OUT,'minute':1140})
T(w,w2-.05,'BLACKROCK MOUNTAIN',88.,.09)
# three friends
S11=r.t; a=r.say('t11',gap=.4); W=[r.word('t11',k,a) for k in (2,4,6,11)]; r.end=r.t+2.6
r.cut(a-.1,push(W[0]-a+.1,at('L',7.8,215,.1,50,(0,0,1.4)),dict(distance=7.2)),guest=TR(),**D_,**OUT)
r.cut(W[0]-.05,push(W[1]-W[0],at("Me's head",1.8,0,.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[MD(*KA,350)],light=[lamp('Me',(1.2,3.6,1.))],**KZN)
r.cut(W[1]-.05,push(W[2]-W[1],at('L',5.,100,2.,48,(0,0,.6)),dict(distance=4.2)),guest=[KK],act=[fall('L')],light=[lamp('L',(2.,1.2,.6))],**{**KE2,'from':6.})
r.cut(W[2]-.05,push(r.end-W[2]+.05,spot(-8062,-1643,158,60,350,-16,54),spot(-8062,-1643,156,88,350,-12,56)),**{**OUT,'minute':1110})
T(W[2]+.2,r.end,'ANDUIN LOTHAR',118.,.09); T(W[3],r.end,'THE STATUE STANDS IN THE BURNING STEPPES',50.,.15,'FFFFFF')
music(r,0,S2,'wa',-10,.1,.8); music(r,S2,S5-S2,'wb',-10); music(r,S5,S9-S5,'wc',-13); music(r,S9,r.end-S9,'wd',-10,.5,1.6)
r.write()
