import sys; sys.path.insert(0,'.')
from kit20 import *
import math
r=begin('grom'); T=titles(r)
mus(ga1=r'Musical Moments\battle\battle02',gb1=r'Musical Moments\gloomy\gloomy02',gc1=r'CityMusic\Orgrimmar\orgrimmar02-zone',gd1=r'Musical Moments\battle\battle05',ge1=r'CityMusic\Orgrimmar\orgrimmar_intro-moment')
fx(stab=r'Doodad\BellTollAlliance',horde=r'Doodad\BellTollHorde')
GR=lambda x,y,yaw,z=0,n='G',**k: g1(n,'Mogar',P10,x,y,yaw,z,**{**dict(without=[0,2,3,4,8],look=[0,0,1,0,7]),**k})
TR=lambda x,y,yaw,z=0,**k: g1('T','Thrall',P7,x,y,yaw,z,**k)
MA=lambda x,y,yaw,s=.6,**k: g1('M','Lord Kazzak',P8,x,y,yaw,0,scale=s,**k)
ORC=("Gorrak","Hurgan"); OF=dict(Gorrak=P10,Hurgan=P10)
LK=([1,0,2,1,3],[2,0,0,0,5],[0,1,3,2,2],[1,1,5,0,0],[2,1,4,1,9],[0,0,6,2,6])
def orcs(n,x,y,yaw,z=0,sp=1.7,wo=[0,2,15,16,17]):
    c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw)); o=[]
    for j in range(n):
        b=1.6+(j//4)*1.8; q=((j%4)-1.5)*sp+(.7 if (j//4)%2 else 0); i=('Gorrak','Mogar','Hurgan')[j%3]
        o.append(g1(f'o{j}',i,P10,x-c*b-s*q,y-s*b+c*q,yaw,z,without=wo if i!='Mogar' else wo+[3,4],look=LK[j%6]))
    return o
DF={**GROM,'exposure':1.8}; DX,DY=1650.,-3095.; EX,EY=1660.,-3040.
RED={**HOLD,'exposure':1.,'minute':720}; ASH={**HOLD,'exposure':1.35,'minute':720}; AX,AY=2250.,-2550.
BLOOD=lambda w='G',b=1.: [lamp(w,(3.6*b,.5*b,.3*b),(1.4,.4,.4),6.)]; GRN=lambda w='G',b=1.: [lamp(w,(.8*b,3.2*b,.8*b),(1.4,1.,2.))]
WM=lambda w='G',b=1.: [lamp(w,(2.6*b,1.8*b,1.*b),(1.8,1.2,2.4))]
SEA=(-820.,-4990.)
# hook
r.t=.2; a=r.say('g0',gap=.4); w=r.word('g0',6,a)
r.cut(0,push(w+.05,at("G's head",2.3,20,.0,42,(0,0,-.05)),dict(distance=1.45)),guest=[GR(DX,DY,200-0)] if False else [GR(DX,DY,20)],light=BLOOD(),**DF)
r.cut(w-.05,push(r.t-w,spot(1633,-3075,97,46,180,6,54),dict(distance=34)),**DF)
T(.1,w-.05,'HE DOOMED THEM',112.,.09,'FF5040'); T(w,r.t-.1,'HE PAID FOR IT',118.,.09)
# name
S1=r.t; a=r.say('g1',gap=.4); w=r.word('g1',2,a)
r.cut(a-.1,push(w-a+.1,at('G',4.8,90,-.6,50,(0,0,1.7)),dict(distance=3.4)),guest=[GR(1949,-4290,90)],act=[em('G',.2,15)],**RED)
r.cut(w-.05,push(r.t-w,at('G',8.4,90,.3,52,(0,-.3,1.5)),dict(distance=7.)),guest=[GR(1949,-4290,90)]+orcs(8,1949,-4290,90,wo=[0,2]),act=[em(f'o{j}',.1+.1*j,15) for j in range(8)],**RED)
T(a,r.t-.1,'GROM HELLSCREAM',110.,.09)
# the blood
a=r.say('g2',gap=.45); w=r.word('g2',8,a); w2=r.word('g2',13,a)
r.cut(a-.1,push(w-a+.1,at('G',11.,200,-.3,56,(4.,1.,3.4)),dict(distance=9.5)),guest=[GR(DX,DY,20),MA(DX+7,DY+2,200)],light=BLOOD('M'),**DF)
r.cut(w-.05,push(w2-w,at('G',9.,200,1.,54,(0,0,1.6)),dict(distance=7.5)),guest=[GR(DX,DY,200)]+orcs(8,DX,DY,200),act=[em(f'o{j}',.2+.12*j,(18,1,274,25)[j%4] if False else 1) for j in range(8)],light=BLOOD(),**DF)
r.cut(w2-.05,push(r.t-w2,at('G',4.2,214,.0,48,(0,0,1.3)),dict(distance=3.)),guest=[GR(DX,DY,200)],act=[dict(who='G',at=0,stand=8)],light=BLOOD(b=1.5),**DF)
T(w2,r.t-.1,'GROM DRANK FIRST',106.,.09,'FF5040')
# the war
S3=r.t; a=r.say('g3',gap=.45); w=r.word('g3',8,a); w2=r.word('g3',12,a); w3=r.word('g3',17,a)
PR=orcs(8,1949,-4290,90,wo=[0]); 
r.cut(a-.1,push(w-a+.1,at('G',5.4,96,.0,52,(0,0,1.6)),dict(distance=4.2)),guest=[GR(1949,-4290,90)]+PR,act=[dict(who='G',at=.3,strike='o1')]+[em(f'o{j}',.1*j,15) for j in range(8)],light=BLOOD(b=1.4),shake=.35,**RED)
r.cut(w-.05,push(w2-w,spot(-11900,-3208,8,84,12,4,56),dict(distance=70)),**{**OUT,'exposure':1.2})
H=orcs(12,-11850.,-3208.,0,wo=[0],sp=2.); H=[GR(-11850.,-3208.,0)]+H; L=w3-w2+.2
r.cut(w2-.05,push(w3-w2,at('G',12.,6,1.,56,(-1.5,0,2.)),dict(distance=8.)),guest=H,path=[run(g['who'],(0,*g['place'][:2]),(L,g['place'][0]+6.5*L,g['place'][1])) for g in H],shake=.35,**OUT)
r.cut(w3-.05,push(r.t-w3,at("G's head",2.2,14,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[GR(DX,DY,20)],light=BLOOD(b=1.6),**DF)
T(w3,r.t-.1,'THEIR OWN IDEA',116.,.09)
# camps, thrall, sea
S4=r.t; a=r.say('g4',gap=.45); w=r.word('g4',4,a); w2=r.word('g4',9,a); w3=r.word('g4',17,a); CX,CY=-530.,-1500.
SIT=[g1(f'o{j}',('Gorrak','Mogar','Hurgan')[j%3],P10,CX-(j%2)*1.6,CY-2.4+1.5*j*.8,40,without=[0,2,15,16,17] if j%3!=1 else [0,2,3,4,15,16,17],look=LK[j]) for j in range(5)]
CMP={**OUT,'exposure':1.15}
r.cut(a-.1,push(w-a+.1,at('G',5.2,44,1.2,50,(0,0,.6)),dict(distance=4.2)),guest=[GR(DX,DY,40)],act=[dict(who='G',at=0,stand=8)],light=WM(b=.6),**DF)
r.cut(w-.05,push(w2-w,at('o2',8.2,36,1.2,54,(0,0,1.)),dict(distance=6.8)),guest=SIT+[g1('Gd','Stormwind Royal Guard',P7,CX+1.6,CY-1.6,50)],act=[dict(who=f'o{j}',at=-3.,stand=1) for j in range(5)],**{**CMP,'from':6.})
r.cut(w2-.05,push(w3-w2,at('T',5.6,46,-.4,50,(0,0,1.6)),dict(distance=3.8)),guest=[TR(CX,CY,40)],act=[em('T',.5,15)],**CMP)
r.cut(w3-.05,push(r.t-w3,at('T',7.,60,.8,54,(0,.4,1.7)),dict(distance=8.6)),guest=[TR(*SEA,240),GR(SEA[0]-.7,SEA[1]+1.4,240)] ,**RED)
T(w,w2-.05,'LOCKED IN CAMPS',112.,.09); T(w2,w3-.05,'THRALL',150.,.09)
# a clean start
S5=r.t; a=r.say('g5',gap=.45); w=r.word('g5',6,a)
r.cut(a-.1,push(w-a+.1,at('T',8.,60,.5,52,(0,.4,1.6)),dict(distance=6.4)),guest=[TR(*SEA,60),GR(SEA[0]-.7,SEA[1]+1.4,60)]+orcs(6,SEA[0]-1.,SEA[1]-.6,60),**RED)
r.cut(w-.05,push(r.t-w,at('G',7.,120,.4,52),dict(distance=5.2)),guest=[GR(AX,AY,120)]+orcs(3,AX,AY,120,wo=[0,2]),act=[dict(who='G',at=.4,strike='o0') if False else em('G',.3,234)],**ASH)
T(a+.2,w-.05,'A CLEAN START',122.,.09); T(w+.4,r.t-.1,'ASHENVALE',130.,.09,'60FF80')
# cenarius
a=r.say('g6',gap=.45); w=r.word('g6',5,a); w2=r.word('g6',8,a)
CE=lambda x,y,yaw,**k: g1('C','Keeper Remulos',P7,x,y,yaw,0,scale=1.25,**k)
r.cut(a-.1,push(w-a+.1,at('C',9.5,120,-.8,52,(0,0,2.6)),dict(distance=7.6)),guest=[CE(AX,AY,120)],light=GRN('C'),**ASH)
r.cut(w-.05,push(w2-w,at('C',5.6,128,-.8,48,(0,0,3.3)),dict(distance=4.2)),guest=[CE(AX,AY,120)],act=[em('C',.1,25)],light=GRN('C'),**ASH)
O6=orcs(6,AX+4.4,AY-7.6,120,wo=[0,2])
for j,g in enumerate(O6): g['yaw']=300
r.cut(w2-.05,push(r.t-w2,at('G',6.6,120,1.8,54,(0,0,.8)),dict(distance=5.4)),guest=[GR(AX,AY,120)]+orcs(6,AX,AY,120,wo=[0,2]),act=[dict(who=f'o{j}',at=.25*j-.5,stand=7) for j in range(6)],gaze=[look('G',turn=70.)],**ASH)
T(w,w2-.05,'CENARIUS',140.,.09,'60FF80')
# the pool
S7=r.t; a=r.say('g7',gap=.45); w=r.word('g7',8,a); w2=r.word('g7',13,a)
r.cut(a-.1,push(w-a+.1,at('G',6.6,24,1.6,52,(0,0,1.)),dict(distance=5.4)),guest=[GR(EX,EY,30)],light=BLOOD(b=.7),**DF)
r.cut(w-.05,push(w2-w,at('G',4.6,36,.9,48,(0,0,.9)),dict(distance=3.6)),guest=[GR(EX,EY,30)],act=[dict(who='G',at=0,stand=8)],light=BLOOD(b=1.5),**DF)
r.cut(w2-.05,push(r.t-w2,at("G's head",2.,34,.0,42,(0,0,-.05)),dict(distance=1.45)),guest=[GR(EX,EY,30)],light=BLOOD(b=1.8),**DF)
S8=r.t; a=r.say('g8',gap=1.1)
r.cut(a-.1,push(r.t-a+.1,at('G',3.6,30,.0,48,(0,0,1.5)),dict(distance=2.6)),guest=[GR(EX,EY,30,look=[0,0,1,0,7])],act=[em('G',.7,15)],light=BLOOD(b=3.),shake=.5,**DF); r.snd(a+.9,'props/snd/horde.wav',-2)
T(a,r.t-.1,'HE DRANK AGAIN',120.,.09,'FF5040')
# mannoroth
a=r.say('g9',gap=.45); w=r.word('g9',5,a)
r.cut(a-.1,push(w-a+.1,at('M',11.,20,-2.2,54,(0,0,5.)),dict(distance=8.)),guest=[MA(DX,DY,20,.75)],light=[lamp('M',(3.6,1.2,.5),(3.,2.,1.5),12.)],shake=.4,**DF)
r.cut(w-.05,push(r.t-w,at('G',9.,200,1.,56,(3.4,.8,2.6)),dict(distance=7.4)),guest=[GR(DX,DY,20),MA(DX+6.5,DY+2.,200,.7)],light=BLOOD('M'),**DF)
T(a+.5,w-.05,'MANNOROTH',136.,.09,'FF5040')
# together
S10=r.t; a=r.say('g10',gap=.45); w=r.word('g10',8,a); w2=r.word('g10',15,a)
r.cut(a-.1,push(w-a+.1,at('T',6.4,26,.2,50,(0,.7,1.6)),dict(distance=5.)),guest=[TR(EX,EY,30),GR(EX-.8,EY+1.5,20)],gaze=[look('T','G'),look('G','T')],act=[em('T',.2,1)],light=WM('T'),**DF)
r.cut(w-.05,push(w2-w,at('G',9.5,200,.8,56,(3.,0,2.6)),dict(distance=8.)),guest=[GR(DX,DY+.9,20),TR(DX+.3,DY-1.,20),MA(DX+7.5,DY+2.,200,.75)],light=[lamp('M',(3.6,1.,.4),(3.,2.,2.),12.)],**DF)
r.cut(w2-.05,push(r.t-w2,at('T',5.6,196,1.6,50,(.6,0,.8)),dict(distance=4.6)),guest=[TR(DX,DY,20),GR(DX+1.4,DY+1.6,20)],act=[dict(who='T',at=.1,stand=7)],shake=.4,light=WM('T'),**DF); r.snd(w2,'props/snd/stab.wav',-3)
# alone
S11=r.t; a=r.say('g11',gap=.6); w=r.word('g11',4,a); w2=r.word('g11',16,a)
r.cut(a-.1,push(w-a+.1,at('G',5.,20,-.4,50,(0,0,1.7)),dict(distance=3.8)),guest=[GR(DX,DY,20),TR(DX-2.6,DY+.9,30)],act=[fall('T')],light=BLOOD(),**{**DF,'from':6.})
G11=[GR(DX,DY,20),MA(DX+4.2,DY+1.5,200,.7)]
r.cut(w-.05,push(w2-w,at('G',12.5,110,.8,56,(2.1,.7,2.6)),dict(distance=10.6)),guest=G11,act=[dict(who='G',at=.4,strike='M'),dict(who='G',at=2.,strike='M'),em('M',2.5,34)],light=BLOOD('M',1.4),shake=.35,**DF)
r.cut(w2-.05,push(r.t-w2,at('G',5.,24,1.2,48,(0,0,.6)),dict(distance=3.6)),guest=[GR(DX,DY,20)],act=[dict(who='G',at=.35,stand=7)],light=[lamp('G',(6.,2.6,.6),(1.2,.6,.8),9.)],shake=.5,**DF); r.snd(w2,'props/snd/horde.wav',-1)
# the stone
S12=r.t; a=r.say('g12',gap=.5); w=r.word('g12',6,a)
r.cut(a-.1,push(w-a+.1,spot(1633,-3075,96,52,90,8,54),dict(distance=44)),**DF)
r.cut(w-.05,push(r.t-w,spot(1633,-3075,97,34,180,3,50),dict(distance=28)),**DF)
T(w+.2,r.t-.1,'HE WON OUR FREEDOM',100.,.09)
a=r.say('g13',gap=.3); r.end=r.t+2.2
r.cut(a-.1,push(r.end-a+.1,at('T',6.4,200,.6,54,(.6,0,2.)),dict(distance=8.6,height=1.6)),guest=[TR(DX,DY,20)] if False else [TR(1610.,-3075.,0)],act=[dict(who='T',at=1.2,stand=8)],**DF)
T(a,r.end,"LOK'TAR OGAR",130.,.09)
music(r,0,S3,'gb1',-10,.1,.8); music(r,S3,S4-S3,'ga1',-13); music(r,S4,S7-S4,'gc1',-10); music(r,S7,S10-S7,'gb1',-10); music(r,S10,S12-S10,'gd1',-13); music(r,S12,r.end-S12,'ge1',-9,.6,1.6)
r.write()
