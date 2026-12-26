import sys; sys.path.insert(0,'.')
from kit20 import *
P11=S+'/takes/cast11.take'; VL=TK('bwl','vael'); VT=TK('bwl','throne'); BS=TK('mc','rag')
r=begin('red'); T=titles(r)
mus(ra=r'Musical Moments\haunted\haunted01',rb=r'Musical Moments\battle\battle06',rc=r'Musical Moments\Sacred\Sacred01',rd=r'Musical Moments\gloomy\gloomy01')
fx(va1=r'Creature\Vaelastrasz\VaelastraszLine1',va2=r'Creature\Vaelastrasz\VaelastraszLine2',va3=r'Creature\Vaelastrasz\VaelastraszLine3',ne2=r'Creature\Nefarian\NefarianSlay',stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
BV={**VL,'exposure':1.7,'hide':['Pippa','Lens','Vaelastrasz the Corrupt']}; BN_={**VT,'exposure':1.5}; NN='Lord Victor Nefarius'
VX,VY,VZ,VA=-7484.,-1016.,408.6,270; NX,NY,NZ,NA=-7588.,-1262.,482.,35; VS=.55
VA_=lambda sc=VS,yaw=VA,**k: g1('V','Vaelastrasz the Corrupt',P11,VX,VY,yaw,VZ,scale=sc,**k)
import math
MANN='Archmage Arugal'; HALL=dict(TK('bwl','throne'),exposure=1.6); NDOOR=spot(-7540,-1235,480,30,45,6,56)
def pt(x,y,a,f,s): q=math.radians(a); return x+f*math.cos(q)-s*math.sin(q),y+f*math.sin(q)+s*math.cos(q)

DF=lambda x,y,yaw,z=0,n='V',sc=.5: g1(n,'Vaelastrasz the Corrupt',P11,x,y,yaw,z,scale=sc)
MAN=lambda x,y,yaw,z=0: dict(who='H',model=9643,place=[x,y,z],yaw=yaw,ground=True)
NE=lambda x=NX,y=NY,yaw=NA,z=NZ,**k: g1('N','Lord Victor Nefarius',P11,x,y,yaw,z,**k)
FI=lambda w='V',b=1.: [lamp(w,(3.4*b,1.5*b,.6*b),(3.,3.,5.),22.)]; WM=lambda w='N',b=1.: [lamp(w,(3.*b,1.7*b,.9*b),(1.5,1.2,2.2))]
A_=VA; RED={**OUT,'minute':1110,'exposure':1.3}; BX,BY=-8020.,-1500.; CX,CY=-7880.,-2200.
PTY=[g1(n,i,f,*pt(VX,VY,VA,14.+dx,dy),VA+180,VZ,**k) for n,i,f,dx,dy,k in (('Me','Maren',C5,0,0,dict(without=[0])),('p2','Perrin',C5,1.6,2.,{}),('p3','Morgan',C5,1.2,-2.2,{}),('p4','Elaran',C2,3.4,1.1,{}),('p5','Faelan',C6,3.2,-1.3,{}))]
def sub(t0,ws,s=60.,c='FFB080'):
    for a_,b_,z in ws: T(t0+a_,t0+b_,z,min(92.,2160/len(z)) if s==60. else s,.72,c)
# hook
r.t=.2; a=r.say('r0',gap=.5); w=r.word('r0',3,a)
r.cut(0,push(w+.05,at('V',25.,A_+8,2.,54,(0,0,7.)),dict(distance=20.)),guest=[VA_()],light=FI(),shake=.3,**BV)
r.cut(w-.05,push(r.t-w,at("V's head",11.,A_+16,-.6,46,(0,0,-.4)),dict(distance=7.4)),guest=[VA_()],act=[em('V',.1,15)],light=FI(),shake=.3,**BV)
T(.1,w-.05,'THIS DRAGON',130.,.09); T(w,r.t-.1,'WANTS YOU TO KILL HIM',88.,.09,'FF5040')
S1=r.t; a=r.say('r1',gap=.5); w=r.word('r1',4,a)
r.cut(a-.1,push(w-a+.1,at('V',26.,A_-24,4.,54,(0,0,6.4)),dict(distance=22.,angle=A_-12)),guest=[VA_()],light=FI(),**BV); T(a+.3,w,'VAELASTRASZ',116.,.09,'FF7050')
r.cut(w-.05,push(r.t-w,at('V',20.,12,2.6,56,(0,0,4.)),dict(distance=16.)),guest=[DF(BX,BY,0)],**RED); T(w+.1,r.t-.1,'ONE OF THE GOOD ONES',90.,.09)
# vaelan
S2=r.t; a=r.say('r2',gap=.5); w=r.word('r2',6,a); w2=r.word('r2',11,a); HX,HY,HZ=1384.6,-815.,-87.6
r.cut(a-.1,push(w-a+.1,at('H',4.6,150,.6,50,(0,0,1.6)),dict(distance=3.8)),guest=[MAN(CX,CY,340)],light=WM('H',.8),**{**OUT,'minute':1160,'exposure':1.4})
r.cut(w-.05,push(w2-w,spot(-7450,-1100,300,420,200,60),dict(distance=360)),**{**OUT,'minute':1110})
r.cut(w2-.05,push(r.t-w2,at('H',5.2,340,.1,50,(0,0,1.6)),dict(distance=3.)),guest=[MAN(CX,CY,340)],act=[em('H',.4,1)],light=WM('H',.9),**{**OUT,'minute':1160,'exposure':1.4}); T(w2,r.t-.1,'VAELAN',150.,.09)
a=r.say('r3',gap=.55); w=r.word('r3',3,a); w2=r.word('r3',8,a)
r.cut(a-.1,push(w-a+.1,at("H's head",2.2,350,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[MAN(CX,CY,340)],light=WM('H'),**{**OUT,'minute':1160,'exposure':1.4})
r.cut(w-.05,push(w2-w,at('V',22.,350,2.,54,(0,0,5.)),dict(distance=17.)),guest=[DF(CX,CY,340,sc=.55)],act=[em('V',.1,15)],light=FI(),shake=.35,**{**OUT,'minute':1160,'exposure':1.4}); r.snd(w,'props/snd/bell2.wav',-4)
r.cut(w2-.05,push(r.t-w2,at('V',19.,356,-1.,48,(0,0,5.2)),dict(distance=14.5)),guest=[DF(CX,CY,340,sc=.55)],light=FI(),**{**OUT,'minute':1160,'exposure':1.4}); T(w,r.t-.1,'THAT WAS HIM',120.,.09,'FF7050')
# nefarian
S4=r.t; a=r.say('r4',gap=.5); w=r.word('r4',5,a); w2=r.word('r4',6,a)
r.cut(a-.1,push(w-a+.1,at(NN,7.,NA+6,.2,52,(0,0,1.4)),dict(distance=5.6)),light=WM(NN),**BN_)
r.cut(w-.05,push(r.t-w,at(NN+"'s head",2.4,NA+12,.0,42,(0,0,-.05)),dict(distance=1.7)),light=WM(NN),**BN_); T(w,r.t-.1,'NEFARIAN',150.,.09,'C080FF')
a=r.say('r5',gap=.5); w=r.word('r5',8,a); w2=r.word('r5',13,a)
CR=[g1(f'c{j}',('Chromatic Dragonspawn','Chromatic Elite Guard')[j%2],P11,CX-2.6*(j//3),CY-3.4+3.4*(j%3)+(1.2 if j>2 else 0),0) for j in range(6)]
r.cut(a-.1,push(w-a+.1,at('c1',12.,8,1.,56,(0,0,2.)),dict(distance=9.)),guest=CR,light=FI('c1',.7),**{**OUT,'minute':1160,'exposure':1.4})
r.cut(w-.05,push(w2-w,at('c1',8.,16,.8,50,(0,0,2.6)),dict(distance=6.6)),guest=CR,light=WM('c1'),**{**OUT,'minute':1160,'exposure':1.4}); T(w,w2-.05,'PIECE BY PIECE',112.,.09)
r.cut(w2-.05,push(r.t-w2,at(NN,4.4,NA+350,-.3,48),dict(distance=3.2)),act=[em(NN,.1,25)],light=WM(NN),**BN_); T(r.word('r5',18,a),r.t-.1,'NO SPIES',140.,.09,'FF5040')
a=r.say('r6',gap=.7); w=r.word('r6',4,a)
r.cut(a-.1,push(w-a+.1,at('V',28.,A_+30,3.,54,(0,0,6.)),dict(distance=23.)),guest=[VA_(),g1('N','Lord Victor Nefarius',P11,*pt(VX,VY,VA,11.,1.),VA+180,VZ)],act=[dict(who='N',at=.1,cast=686,takes=5.)],light=[lamp('V',(2.4,1.,4.),(4.,3.,5.),24.)],shake=.4,**BV)
r.cut(w-.05,push(r.t-w,at("V's head",8.4,A_+6,-.4,46,(0,0,-.3)),dict(distance=5.8)),guest=[VA_()],act=[em('V',.1,15)],light=[lamp('V',(2.4,1.,4.),(4.,3.,5.),24.)],shake=.5,**BV); r.snd(w+.3,'props/snd/stab.wav',-1); T(w,r.t-.1,'HE BROKE HIS MIND',104.,.09,'C080FF')
# the room
S7=r.t; a=r.say('r7',gap=8.3); w=r.word('r7',6,a); e=r.t-8.2
r.cut(a-.1,push(w-a+.1,at('Me',12.,A_,3.2,58,(0,0,2.6)),dict(distance=9.)),guest=[VA_()]+PTY,light=FI(),**BV)
r.cut(w-.05,push(e-w+.05,at('V',26.,A_+4,2.,54,(0,0,6.6)),dict(distance=23.)),guest=[VA_()],light=FI(),**BV)
r.cut(e,push(5.4,at("V's head",10.,A_+14,-.6,46,(0,0,-.3)),dict(distance=7.4)),guest=[VA_()],act=[em('V',.1,1),em('V',3.,1)],light=FI(b=1.2),**BV)
r.cut(e+5.35,push(r.t-e-5.35,at("V's head",7.6,A_-12,-.4,44,(0,0,-.3)),dict(distance=6.)),guest=[VA_()],act=[em('V',.1,15)],light=FI(b=1.2),shake=.3,**BV)
r.snd(e+.1,'props/snd/va1.wav',4.); T(e+.1,r.t-.1,'IN HIS OWN WORDS',70.,.09,'FFFFFF')
sub(e+.1,((0,2.2,'Too late, friends!'),(2.25,5.3,"Nefarius' corruption has taken hold."),(5.35,8.1,'I cannot control myself!')))
S8=r.t; e=r.t; r.t+=3.2
r.cut(e-.02,push(3.24,at("V's head",11.,A_+20,-1.2,46,(0,0,-.2)),dict(distance=9.)),guest=[VA_()],act=[em('V',.05,15)],light=FI(b=1.2),shake=.5,**BV)
r.snd(e+.0,'props/snd/alex.wav',4.); sub(e,((0,3.1,'Alexstrasza! Help me!'),),72.)
a=r.say('r8',gap=.9); w=r.word('r8',6,a)
r.cut(a-.1,push(w-a+.1,at('V',21.,A_+10,6.,56,(0,0,6.)),dict(distance=25.,height=9.)),guest=[VA_()],light=FI(),**BV)
r.cut(w-.05,push(r.t-w,at("V's head",8.,A_-14,.2,44,(0,0,-.3)),dict(distance=7.)),guest=[VA_()],light=FI(),**BV); T(w,r.t-.1,'SHE DOES NOT COME',100.,.09,'FFFFFF')
# the gift
S9=r.t; a=r.say('r9',gap=.5); w=r.word('r9',9,a); w2=r.word('r9',15,a); w3=r.word('r9',22,a)
r.cut(a-.1,push(w-a+.1,at("V's head",7.4,A_+8,-.3,44,(0,0,-.3)),dict(distance=5.8)),guest=[VA_()],light=FI(),**BV)
r.cut(w-.05,push(w2-w,at('Me',9.,A_+180,1.,56,(0,0,1.6)),dict(distance=7.)),guest=[VA_()]+PTY,act=[dict(who='V',at=.0,strike='Me')]+[em(n,.5+.1*j,15) for j,n in enumerate(('Me','p2','p3','p4','p5'))],light=[lamp('Me',(5.,1.6,.6),(-1.6*0,0,3.),12.)],**BV)
r.cut(w2-.05,push(w3-w2,at('V',27.,A_+200,3.,56,(9.*math.cos(math.radians(VA)),9.*math.sin(math.radians(VA)),2.)),dict(distance=24.)),guest=[VA_()]+PTY,act=[dict(who=n,at=.1+.15*j,strike='V') for j,n in enumerate(('Me','p2','p3','p4','p5'))],light=FI(b=1.2),shake=.45,**BV)
r.cut(w3-.05,push(r.t-w3,at('Me',4.4,A_+176,.0,50),dict(distance=3.)),guest=PTY[:1],act=[em('Me',.1,15)],light=[lamp('Me',(7.,2.4,.6),(0,0,3.),9.)],shake=.4,**{**BV,'hide':BV['hide']})
T(w,w2-.05,'HIS OWN POWER',116.,.09); T(w3,r.t-.1,'BURNING ALIVE',120.,.09,'FF7030')
a=r.say('r10',gap=.8); w=r.word('r10',4,a)
r.cut(a-.1,push(w-a+.1,at('V',24.,A_-40,4.,56,(0,0,4.6)),dict(distance=20.)),guest=[VA_()]+PTY,act=[dict(who=n,at=.1+.12*j,strike='V') for j,n in enumerate(('p3','Me','p4','p2','p5'))]+[dict(who='V',at=.4,strike='Me')],light=FI(b=1.2),shake=.5,**BV); T(a,w-.05,'THREE MINUTES',120.,.09)
r.cut(w-.05,push(r.t-w,at('V',26.,A_+24,8.,54,(0,0,2.)),dict(distance=22.,height=5.)),guest=[VA_()]+PTY[:1],act=[dict(who='V',at=.2,stand=7),dict(who='Me',at=1.4,stand=8)],light=FI(),**BV)
# the last door
S11=r.t; a=r.say('r11',gap=.55); w=r.word('r11',5,a); w2=r.word('r11',12,a); w3=r.word('r11',17,a)
r.cut(a-.1,push(w-a+.1,NDOOR,dict(distance=NDOOR['distance']*.8)),**HALL)
r.cut(w-.05,push(w2-w,at(NN,9.,NA+2,1.,54,(0,0,1.8)),dict(distance=7.)),light=WM(NN),**BN_)
r.cut(w2-.05,push(w3-w2,at(NN,5.,NA+8,-.2,50,(0,0,1.3)),dict(distance=3.8)),light=WM(NN),**BN_)
r.cut(w3-.05,push(r.t-w3,at(NN+"'s head",2.1,NA,.0,42,(0,0,-.05)),dict(distance=1.45)),light=WM(NN,1.2),**BN_); T(w3,r.t-.1,'WAITING FOR YOU',108.,.09,'C080FF')
a=r.say('r12',gap=.3); w=r.word('r12',4,a); r.end=r.t+2.2
r.cut(a-.1,push(r.end-a+.1,spot(-7450,-1100,300,420,200,60),dict(distance=330)),**{**OUT,'minute':1110})
T(a,r.end,'BLACKWING LAIR',116.,.08,'FF7030'); T(w+.2,r.end,'NOT OPEN IN FOREVER. YET.',66.,.155,'FFFFFF')
music(r,0,S2,'ra',-10,.1,.6); music(r,S2,S4-S2,'rd',-9); music(r,S4,S7-S4,'rb',-14); music(r,S7,S9-S7,'ra',-13); music(r,S9,S11-S9,'rc',-9); music(r,S11,r.end-S11,'rb',-13,.4,1.6)
r.write()
