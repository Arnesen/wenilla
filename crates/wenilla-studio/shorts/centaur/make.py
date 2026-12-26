import sys; sys.path.insert(0,'.')
from epic import *
r=begin('centaur'); T=titles(r)
mus(ca=r'Musical Moments\haunted\haunted01',cb=r'Musical Moments\Sacred\sacred01',cc=r'Musical Moments\gloomy\gloomy01',cd=r'Musical Moments\battle\battle02',ce=r'Musical Moments\angelic\angelic01')
fx(aggro=r'Creature\Centaur\CentaurAggroA',stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
DX,DY=-1400.,1500.; MX,MY,MA=7848.,-2216.,224; QX,QY,QZ=28.,83.,-123.; GR='60FF80'
DE={**HOLD,'exposure':1.5,'minute':780}; MG={**HOLD,'exposure':1.7,'minute':780}
QU={'take':'../takes/mara.take','mark':'queen','from':2.,'exposure':1.25,'hide':['Lens','Princess Theradras',"Zaetar's Spirit"]}
CE=lambda j,x,y,yaw,z=0,n='t',sc=1.: m1(f'{n}{j}',(9447,2293,9425,9433,9427,4874)[j%6],x,y,yaw,sc,z)
def herd(n,x,y,yaw,z=0,sp=2.6,row=4,pre='t'): return [CE(j,*pt(x,y,yaw,-3.2*(j//row),((j%row)-(row-1)/2)*sp+(1. if (j//row)%2 else 0)),yaw,z,pre) for j in range(n)]
CN=lambda x=MX,y=MY,yaw=MA: m1('C',11906,x,y,yaw,1.9)
RE_=lambda x=MX,y=MY,yaw=MA,n='R': m1(n,11906,x,y,yaw,1.)
ZA=lambda x=MX,y=MY,yaw=MA,z=0,n='Z': m1(n,150,x,y,yaw,1.,z)
PR=lambda x=QX,y=QY,yaw=104,n='P',sc=1.: m1(n,12292,x,y,yaw,sc,QZ)
GH=lambda x=QX,y=QY,yaw=104,n='S': m1(n,12369,x,y,yaw,1.,QZ)
def Q(f,s,a=104): return pt(QX,QY,a,f,s)
def M_(f,s): return pt(MX,MY,MA,f,s)
GN=lambda w,b=1.,p=(2.2,1.6,3.2),rng=12.: [lamp(w,(3.3*b,2.3*b,1.2*b),p,rng)]
W=lambda w,b=1.,p=(2.2,1.6,3.2),rng=12.: [lamp(w,(3.*b,2.5*b,1.7*b),p,rng)]
ME=lambda x,y,yaw,z=0: g1('Me','Maren',C5,x,y,yaw,z,without=[0])
# hook
r.t=.2; a=r.say('c0',gap=.45); w=r.word('c0',5,a); w2=r.word('c0',10,a)
r.cut(0,push(w+.05,at('t1',9.,184,.6,56,(0,-1.,1.6)),dict(distance=7.4)),guest=herd(6,DX,DY,180),act=[em('t1',.2,15)],light=W('t1',.7),**DE); r.snd(.3,'props/snd/aggro.wav',-4.)
r.cut(w-.05,push(w2-w,at('C',11.,MA,.0,54,(0,0,4.2)),dict(distance=9.)),guest=[CN()],light=GN('C',1.4,(3.,2.,6.),18.),**MG); T(w,w2-.05,'A GOD FOR A GRANDFATHER',84.,.09,GR)
r.cut(w2-.05,push(r.t-w2,at("t1's head",4.4,186,.0,48,(0,0,-.1)),dict(distance=3.2)),guest=herd(3,DX,DY,180),light=RD('t1',.6,(1.8,1.,2.6),8.),**DE); T(w2,r.t-.05,'KILLED THEIR FATHER',98.,.09,'FF5040')
# the family
S1=r.t; a=r.say('c1',gap=.6); w=r.word('c1',8,a); w2=r.word('c1',12,a); w3=r.word('c1',17,a); w4=r.word('c1',21,a)
r.cut(a-.1,push(w-a+.1,at("C's head",8.,MA+6,-.6,48,(0,0,-.3)),dict(distance=6.)),guest=[CN()],light=GN('C',1.4,(3.,2.,6.),18.),**MG); T(r.word('c1',3,a)-.1,w-.05,'CENARIUS',140.,.09,GR)
r.cut(w-.05,push(w2-w,at('C',12.6,MA,.6,66,(0,0,3.1)),dict(distance=11.4)),guest=[CN(*M_(-2.6,0)),RE_(*M_(1.6,-3.3),MA+8),ZA(*M_(1.6,3.3),MA-8)],light=GN('C',1.4,(4.,2.,6.),18.),**MG); T(w+.2,w2-.05,'TWO SONS',150.,.09)
r.cut(w2-.05,push(w3-w2,at('R',6.6,MA+4,.2,52,(0,0,2.3)),dict(distance=5.4)),guest=[RE_()],act=[em('R',.4,2)],light=GN('R',1.2),**MG); T(w2,w3-.05,'REMULOS',140.,.09)
r.cut(w3-.05,push(w4-w3,at('Z',6.6,MA-4,.2,52,(0,0,2.1)),dict(distance=5.4)),guest=[ZA()],light=GN('Z',1.),**MG); T(w3+.1,w4-.03,'ZAETAR',150.,.09)
r.cut(w4-.05,push(r.t-w4,at("Z's head",3.6,MA+10,.1,46,(0,0,-.1)),dict(distance=2.8)),guest=[ZA(),RE_(*M_(-3.6,1.8))],gaze=[look('Z',turn=24.)],light=GN('Z',.9),**MG)
# love
S2=r.t; a=r.say('c2',gap=.7); w=r.word('c2',5,a); w2=r.word('c2',11,a)
r.cut(a-.1,push(w-a+.1,at('Z',6.2,108,.2,52,(0,0,2.)),dict(distance=5.)),guest=[ZA(QX,QY,104,QZ)],light=W('Z',.8),**QU)
r.cut(w-.05,push(w2-w,at('P',14.,108,.6,54,(0,0,3.4)),dict(distance=11.)),guest=[PR()],light=W('P',1.,(4.,2.,5.),16.),**QU); T(w,w2-.05,'A PRINCESS OF STONE',98.,.09)
r.cut(w2-.05,push(r.t-w2,at('P',9.6,108,.4,54,(0,0,3.5)),dict(distance=7.8)),guest=[PR()],light=W('P',1.,(4.,2.,5.),16.),**QU); T(w2+.4,r.t-.05,'THERADRAS',136.,.09)
# the warning
a=r.say('c3',gap=.8); w=r.word('c3',6,a)
r.cut(a-.1,push(w-a+.1,at('Z',10.4,MA+88,.6,56,(-1.2,-1.1,2.1)),dict(distance=9.2)),guest=[ZA(*M_(0,0),MA),RE_(*M_(3.2,0),MA+180)],act=[em('R',.2,5)],light=GN('R',1.),**MG)
r.cut(w-.05,push(r.t-w,at("R's head",3.6,MA+176,.0,46,(0,0,-.1)),dict(distance=2.8)),guest=[RE_(*M_(3.2,0),MA+180)],act=[em('R',.1,1)],light=GN('R',1.),**MG); T(r.word('c3',9,a)-.2,r.t-.1,'"NOTHING GOOD"',118.,.09,GR)
# children
S4=r.t; a=r.say('c4',gap=.6); w=r.word('c4',4,a); w2=r.word('c4',8,a); w3=r.word('c4',12,a)
r.cut(a-.1,push(w-a+.1,at('Z',8.,MA+176,.6,54,(0,0,1.9)),dict(distance=10.)),guest=[ZA(*M_(0,0),MA)],path=[run('Z',(0,*M_(0,0)),(w-a+.3,*M_(4.*(w-a+.3),0)))],light=GN('Z',.8),**MG)
CB=[CE(j,*Q(-1.*(j//3)*2.6,((j%3)-1)*2.6),104,QZ,'t',.8) for j in range(5)]
r.cut(w-.05,push(w2-w,at('t1',9.,108,.8,56,(0,0,1.4)),dict(distance=7.4)),guest=CB,light=W('t1',.8),**QU)
r.cut(w2-.05,push(w3-w2,at('t1',5.4,120,.2,50,(0,0,1.6)),dict(distance=4.4)),guest=CB[:2],light=GN('t1',.8),**QU); T(w2,w3-.05,'HALF FOREST, HALF ROCK',88.,.09,GR)
r.cut(w3-.05,push(r.t-w3,at("t1's head",3.6,104,.0,46,(0,0,-.1)),dict(distance=2.6)),guest=CB[:2],act=[em('t1',.2,15)],light=RD('t1',.8,(1.8,1.,2.6),8.),shake=.3,**QU); T(r.word('c4',14,a),r.t-.05,'FULL OF HATE',124.,.09,'FF5040'); r.snd(w3+.3,'props/snd/aggro.wav',0.)
# murder
S5=r.t; a=r.say('c5',gap=.9); w=r.word('c5',5,a); w2=r.word('c5',13,a)
r.cut(a-.1,push(w-a+.1,at('t1',9.6,184,.6,56,(0,-1.,1.6)),dict(distance=8.4)),guest=herd(8,DX,DY,180),light=W('t1',.7),**DE); T(r.word('c5',3,a)-.1,w-.05,'THE FIRST CENTAURS',96.,.09)
RG=[CE(j,*Q(3.4*math.cos(j*1.05),3.4*math.sin(j*1.05)),(104+180+j*60)%360,QZ,'t') for j in range(6)]
r.cut(w-.05,push(w2-w,at('Z',10.,130,2.4,58,(0,0,1.8)),dict(distance=8.6)),guest=[ZA(QX,QY,104,QZ)]+RG,light=RD('Z',.8,(2.,1.,4.),12.),**QU)
r.cut(w2-.05,push(r.t-w2,at('Z',9.,150,1.8,58,(0,0,1.5)),dict(distance=7.4)),guest=[ZA(QX,QY,104,QZ)]+RG,act=[dict(who=f't{j}',at=.08*j,strike='Z') for j in range(6)]+[dict(who='Z',at=.8,stand=7)],light=RD('Z',1.,(2.,1.,4.),12.),shake=.5,**QU); T(r.word('c5',16,a)-.1,r.t-.05,'KILL HIM',160.,.09,'FF5040'); r.snd(w2+.8,'props/snd/stab.wav',-1.)
# into the dark
S6=r.t; a=r.say('c6',gap=.7); w=r.word('c6',8,a)
r.cut(a-.1,push(w-a+.1,at('Z',11.,118,3.,56,(0,-1.,1.6)),dict(distance=9.4)),guest=[ZA(QX,QY,104,QZ),PR(*Q(-3.4,-1.2),104)],act=[fall('Z',-4.)],light=W('P',.7,(4.,2.,5.),16.),**{**QU,'from':7.})
r.cut(w-.05,push(r.t-w,at("P's head",8.,108,.0,48,(0,0,-.2)),dict(distance=6.)),guest=[PR()],gaze=[look('P',tilt=12.)],light=W('P',.8,(4.,2.,5.),16.),**QU); T(w+.3,r.t-.1,'SHE WOULD NOT LET GO',94.,.09)
# things grow
S7=r.t; a=r.say('c7',gap=.7); w=r.word('c7',8,a); w2=r.word('c7',9,a); w3=r.word('c7',10,a); w4=r.word('c7',11,a)
r.cut(a-.1,push(w-a+.1,spot(QX,QY,QZ+2.,16.,104,2.,56),dict(distance=12.)),**QU)
for t0,t1,k,tx in ((w,w2,spot(QX,QY,QZ+3.5,24.,284,5.,56),'TREES'),(w2,w3,spot(QX,QY,QZ+5.,30.,14,2.,56),'WATER'),(w3,w4,spot(QX+2,QY-1,QZ+.6,7.,60,1.,54),'FLOWERS')):
    r.cut(t0-.05,push(t1-t0+.05,k,dict(distance=k['distance']*.9)),**QU); T(t0,t1-.03,tx,150.,.09,GR)
r.cut(w4-.05,push(r.t-w4,spot(DX,DY,70,160,90,30,58),dict(distance=140.)),**DE); T(w4+.3,r.t-.05,'THE DEADEST LAND',108.,.09)
a=r.say('c8',gap=.8); w=r.word('c8',9,a); w2=r.word('c8',16,a)
r.cut(a-.1,push(w-a+.1,spot(QX,QY,QZ+4.,30.,104,2.,58),dict(distance=22.)),**QU)
r.cut(w-.05,push(w2-w,spot(QX,QY,QZ+4.,26.,284,6.,58),dict(distance=20.)),**QU)
r.cut(w2-.05,push(r.t-w2,spot(QX,QY,QZ+5.,20.,104,1.,58),dict(distance=32.)),**QU); T(r.word('c8',19,a)-.15,r.t-.1,'MARAUDON',150.,.09,GR)
# the temple
S9=r.t; a=r.say('c9',gap=.7); w=r.word('c9',3,a); w2=r.word('c9',9,a)
r.cut(a-.1,push(w-a+.1,at('t1',7.6,184,.4,54,(0,-1.,1.6)),dict(distance=6.8)),guest=herd(4,DX,DY,180),light=W('t1',.7),**DE)
CB=[CE(j,*Q(-2.4*(j//3),((j%3)-1)*2.6),104,QZ,'t') for j in range(6)]
r.cut(w-.05,push(w2-w,at('t1',9.,104,1.4,56,(0,0,1.6)),dict(distance=8.)),guest=CB,light=W('t1',.8),**QU); T(r.word('c9',7,a)-.1,w2-.05,'THEIR HOLY TEMPLE',100.,.09)
r.cut(w2-.05,push(r.t-w2,at('t1',9.,276,1.8,56,(0,0,1.4)),dict(distance=7.4)),guest=CB,act=[em(f't{j}',.15*j,2) for j in range(6)],light=W('t1',.8,(-2.,1.,3.)),**QU); T(r.word('c9',14,a)-.1,r.t-.05,'THE FATHER THEY KILLED',88.,.09,'FF5040')
# you
S10=r.t; a=r.say('c10',gap=.6); w=r.word('c10',6,a); w2=r.word('c10',11,a); w3=r.word('c10',15,a)
r.cut(a-.1,push(w-a+.1,at('Me',5.4,284,.4,54,(0,0,1.7)),dict(distance=6.2)),guest=[ME(*Q(6.,0),284,QZ)] if False else [ME(QX,QY,104,QZ)],light=W('Me',.7),**QU)
PF=[PR(),ME(*Q(4.6,1.),284,QZ)]
r.cut(w-.05,push(w2-w,at('P',12.,60,1.,56,(2.,0,2.4)),dict(distance=10.4)),guest=PF,act=[dict(who='Me',at=-.2,strike='P'),dict(who='P',at=.2,strike='Me'),dict(who='P',at=1.1,stand=7)],light=W('P',.9,(4.,2.,5.),16.),shake=.5,**QU)
r.cut(w2-.05,push(w3-w2,at('S',7.,108,.2,52,(0,0,2.)),dict(distance=5.8)),guest=[GH()],light=BLU('S',1.),**QU); T(w2,w3-.05,'YOU SET HIM FREE',110.,.09)
r.cut(w3-.05,push(r.t-w3,at("S's head",3.6,104,.0,46,(0,0,-.1)),dict(distance=2.7)),guest=[GH()],light=BLU('S',1.),**QU)
# he stays
S11=r.t; a=r.say('c11',gap=.4); w=r.word('c11',8,a); r.end=r.t+3.4
r.cut(a-.1,push(w-a+.1,at('S',6.4,100,.2,52,(0,0,2.)),dict(distance=5.2)),guest=[GH()],act=[em('S',.2,1)],light=BLU('S',1.),**QU); T(r.word('c11',4,a)-.4,w-.05,'"THEY STILL NEED ME"' if False else '"MY CHILDREN NEED ME"',84.,.09,'A0D0FF')
r.cut(w-.05,push(r.end-w,at('S',7.,104,.6,56,(0,0,2.)),dict(distance=16.)),guest=[GH()],light=BLU('S',1.),**QU); T(w,r.end,'HE STAYS',150.,.09,'A0D0FF')
music(r,0,S2,'ca',-11,.1,.6); music(r,S2,S4-S2,'cb',-10); music(r,S4,S6-S4,'cd',-12); music(r,S6,S7-S6,'cc',-10); music(r,S7,S9-S7,'cb',-9); music(r,S9,S10-S9,'cc',-11); music(r,S10,r.end-S10,'ce',-9,.4,1.6)
r.write()
