import sys; sys.path.insert(0,'.')
from epic import *
r=begin('whisper'); T=titles(r)
mus(wa=r'Musical Moments\haunted\haunted01',wb=r'Musical Moments\spooky\spooky01-moment',wc=r'Musical Moments\gloomy\gloomy02',wd=r'Musical Moments\haunted\haunted02')
for i,k in enumerate(('CThunDeathIsClose','CThunYouAreAlready','CThunYouWillBetray','CThunYouWillDIe','CThunYourCourage','CThunYourFriends','YouAreWeak','YourHeartWill')): fx(**{f'v{i}':'Creature\\CThun\\'+k})
fx(stab=r'Doodad\BellTollAlliance')
PU='C080FF'; AQ='../takes/aq2.take'
HL={'take':AQ,'mark':'emp','from':2.,'exposure':2.5,'hide':['Lens']}; TU={'take':AQ,'mark':'deep','from':2.,'exposure':1.7,'hide':['Lens']}
EY={'take':'../takes/aq.take','mark':'cthun','from':2.,'exposure':1.5,'hide':['Lens','Pippa']}
HX_,HY_,HZ=-9000.,1240.,-109.; TX,TY,TZ=-9036.,1832.,-36.
eye=lambda d,h,a=205,f=50,z=109.: spot(-8579,1986,z,d,a,h,f)
W0=[('Me','Maren',C5),('p1','Perrin',C5),('p2','Morgan',C5),('p3','Belmar',P10),('p4','Gorrak',P10)]
def pl(i,x,y,yaw,z,n=None): k,nm,t=W0[i%5]; return g1(n or k,nm,t,x,y,yaw,z,without=[0,14] if i%5!=4 else [0,2])
ONE=lambda f=0,s=0,yaw=0,i=0,n='Me',X=HX_,Y=HY_,Z=HZ,ax=0: pl(i,*pt(X,Y,ax,f,s),yaw,Z,n)
VI=lambda w,b=1.,p=(1.6,1.2,2.4),rng=7.: [lamp(w,(2.2*b,1.1*b,3.6*b),p,rng)]
CO=lambda w,b=1.,p=(1.6,1.2,2.4),rng=8.: [lamp(w,(1.6*b,2.*b,3.*b),p,rng)]
def voice(i,d,tx,s=80.):
    v=r.t; r.t+=d; r.snd(v+.15,f'props/snd/v{i}.wav',7.); p=tx.split('|')
    for k,z in enumerate(p): T(v+.3,v+d-.1,z,s,.70+.05*k,PU)
    return v
# hook
r.t=.2; a=r.say('w0',gap=.4); w=r.word('w0',7,a)
r.cut(0,push(w+.05,at('Me',9.,184,1.6,56,(0,0,1.7)),dict(distance=6.4)),guest=[ONE()],light=CO('Me',.7),**HL); 
r.cut(w-.05,push(r.t-w,at("Me's head",3.2,8,.0,46,(0,0,-.05)),dict(distance=2.4)),guest=[ONE()],light=VI('Me',.8),gaze=[look('Me',turn=26.)],**HL); T(w,r.t-.05,'SOMEBODY WHISPERS',98.,.09,PU)
a=r.say('w1',gap=.6); w=r.word('w1',4,a)
G5=[ONE(-1.2*(i%2),(i-2)*1.3,0,i,f'q{i}') for i in range(5)]
r.cut(a-.1,push(w-a+.1,at('q2',8.6,4,.4,54,(0,0,1.6)),dict(distance=7.6)),guest=G5,light=CO('q2',.9),**HL)
r.cut(w-.05,push(r.t-w,at("Me's head",2.6,4,.0,44,(0,0,-.05)),dict(distance=1.9)),guest=[ONE()],light=VI('Me',.9),**HL); T(w,r.t-.1,'ONLY TO YOU',130.,.09,PU)
# the hallway
S2=r.t; a=r.say('w2',gap=.6); w=r.word('w2',8,a); G=ONE(1.); L=w-a+.4
r.cut(a-.1,push(w-a+.1,at('Me',5.6,184,.6,56,(0,.4,1.7)),dict(distance=6.4)),guest=[G],path=[dict(who='Me',how='run',at=[[0,*pt(HX_,HY_,0,-6.,0)],[L,*pt(HX_,HY_,0,-6.+3.*L,0)]])] if False else [gof(G,0,2.7*L,L)],light=CO('Me',.7),**HL)
r.cut(w-.05,push(r.t-w,at("Me's head",3.,10,.0,46,(0,0,-.05)),dict(distance=2.4)),guest=[ONE()],light=CO('Me',.7),**HL)
v=voice(5,4.1,'"YOUR FRIENDS|WILL ABANDON YOU"',96.)
r.cut(v-.05,push(1.9,at("Me's head",2.4,6,.0,44,(0,0,-.05)),dict(distance=2.)),guest=[ONE()],light=VI('Me',1.1),gaze=[look('Me',turn=-34.)],**HL)
r.cut(v+1.8,push(2.35,at('Me',7.4,20,3.,58,(0,0,1.2)),dict(distance=9.4)),guest=[ONE()],light=VI('Me',1.),**HL)
# nobody heard
S4=r.t; a=r.say('w3',gap=.6); w=r.word('w3',4,a); w2=r.word('w3',9,a)
G3=[ONE(0,0,0),ONE(2.4,-1.2,180,1,'p1'),ONE(2.6,1.2,180,2,'p2')]
r.cut(a-.1,push(w-a+.1,at('Me',6.2,20,.4,54,(1.,0,1.6)),dict(distance=5.4)),guest=G3,act=[em('Me',.1,6)],light=CO('Me',.9),**HL)
r.cut(w-.05,push(w2-w,at("Me's head",2.8,14,.0,46,(0,0,-.05)),dict(distance=2.4)),guest=G3[:1],act=[em('Me',.1,6)],light=CO('Me',.9),**HL); T(w,w2-.05,'"DID YOU HEAR THAT?"',92.,.09,'FFFFFF')
r.cut(w2-.05,push(r.t-w2,at('p1',5.6,184,.2,54,(0,-.4,1.6)),dict(distance=4.6)),guest=G3[1:],act=[em('p1',.1,274),em('p2',.4,274)],light=CO('p1',.9),**HL); T(w2,r.t-.1,'NOBODY DID',130.,.09)
a=r.say('w4',gap=.4); w=r.word('w4',9,a)
r.cut(a-.1,push(w-a+.1,at('q4',4.6,6,.2,50,(0,0,1.6)),dict(distance=3.8)),guest=[ONE(0,0,0,4,'q4')],light=CO('q4',.9),**HL)
r.cut(w-.05,push(r.t-w,at("q4's head",2.8,8,.0,46,(0,0,-.05)),dict(distance=2.3)),guest=[ONE(0,0,0,4,'q4')],light=VI('q4',.9),gaze=[look('q4',turn=30.)],**HL); T(w,r.t-.05,'SOMETHING DIFFERENT',96.,.09,PU)
v=voice(2,3.6,'"YOU WILL BETRAY|YOUR FRIENDS"',96.)
r.cut(v-.05,push(1.7,at("q4's head",2.2,4,.0,44,(0,0,-.05)),dict(distance=1.8)),guest=[ONE(0,0,0,4,'q4')],light=VI('q4',1.1),**HL)
r.cut(v+1.6,push(2.05,at('q4',5.4,194,.7,54,(1.4,-.3,1.6)),dict(distance=4.4)),guest=[ONE(0,0,0,4,'q4'),ONE(3.2,-.9,0,0,'p1'),ONE(3.4,.9,0,1,'p2')],light=VI('q4',1.),**HL)
# c'thun
S6=r.t; a=r.say('w5',gap=.7); w=r.word('w5',3,a); w2=r.word('w5',11,a); w3=r.word('w5',14,a)
r.cut(a-.1,push(w-a+.1,spot(TX,TY,TZ+2.4,12.,180,.6,56),dict(distance=9.)),**TU); T(r.word('w5',3,a)-.02,w2-.05,"C'THUN",180.,.09,PU)
r.cut(w-.05,push(w2-w,eye(46.,2.),dict(distance=37.)),**EY); r.snd(w,'props/snd/stab.wav',-1.)
DR=[m1('d0',8310,*pt(HX_,HY_,0,-5.,0),0,.8,HZ)]
r.cut(w2-.05,push(w3-w2,eye(26.,5.,205,50),dict(distance=21.)),**EY); T(w2,w3-.05,'OLDER THAN DRAGONS',96.,.09)
r.cut(w3-.05,push(r.t-w3,eye(38.,-5.,205,52),dict(distance=31.)),**EY); T(r.word('w5',21,a),r.t-.05,'RULED ALL OF IT',112.,.09,PU)
a=r.say('w6',gap=.7); w=r.word('w6',4,a); w2=r.word('w6',12,a)
r.cut(a-.1,push(w-a+.1,eye(54.,10.,205,54),dict(distance=46.)),**EY); T(a,w-.05,'THE TITANS',140.,.09,'FFD100')
r.cut(w-.05,push(w2-w,eye(32.,0.,205,48),dict(distance=42.)),shake=.6,**EY)
r.cut(w2-.05,push(r.t-w2,spot(TX,TY,TZ+2.2,14.,0,1.4,58),dict(distance=11.)),**TU); T(w2,r.t-.05,'CHAINED',160.,.09)
# the voice and the insects
S8=r.t; a=r.say('w7',gap=.6); w=r.word('w7',8,a); w2=r.word('w7',14,a)
r.cut(a-.1,push(w-a+.1,eye(28.,-3.,205,48),dict(distance=22.)),**EY)
BG=[m1(f'b{j}',(15437,15362,14521)[j%3],*pt(TX,TY,180,-1.*(j//4)*2.2,((j%4)-1.5)*2.3),180,.8,TZ) for j in range(8)]
r.cut(w-.05,push(w2-w,at('b1',6.6,180,.4,56,(0,-1.,1.4)),dict(distance=5.6)),guest=BG[:4],light=VI('b1',.9,(2.4,0,3.)),**TU)
r.cut(w2-.05,push(r.t-w2,at('b1',10.,180,1.6,58,(0,-1.,1.6)),dict(distance=11.4)),guest=BG,act=[em(f'b{j}',.1*j,15) for j in range(8)],light=VI('b1',1.,(2.4,0,3.)),**TU); T(w2,r.t-.05,'AN ARMY',160.,.09,PU)
a=r.say('w8',gap=.5); w=r.word('w8',7,a); w2=r.word('w8',12,a)
r.cut(a-.1,push(w-a+.1,eye(42.,4.,205,50),dict(distance=35.)),**EY)
r.cut(w-.05,push(r.t-w,at('Me',8.4,176,2.6,58,(0,0,1.4)),dict(distance=11.)),guest=[ONE()],light=VI('Me',.8),**HL); T(w2,r.t-.05,'ALONE',190.,.09,PU)
v=voice(6,2.9,'"YOU ARE WEAK"',110.)
r.cut(v-.05,push(3.,at("Me's head",2.3,4,.0,44,(0,0,-.05)),dict(distance=1.8)),guest=[ONE()],light=VI('Me',1.2),**HL)
# forty people
S10=r.t; a=r.say('w9',gap=.6); w=r.word('w9',5,a); w2=r.word('w9',13,a)
CR=[ONE(-1.7*(j//5),((j%5)-2)*1.35+(.6 if (j//5)%2 else 0),0,j,f'q{j}') for j in range(15)]
r.cut(a-.1,push(w-a+.1,at('q2',9.4,4,1.2,56,(0,0,1.5)),dict(distance=8.4)),guest=CR,light=CO('q2',1.1,(3.,1.,3.2),14.),**HL); T(a,w-.05,'40 PEOPLE',150.,.09,'FFFFFF')
t=w
for k,(q,i) in enumerate((('p1',1),('q4',4),('p3',3))):
    d=(w2-w)/3; r.cut(t-.05,push(d+.05,at(f"{q}'s head",2.4,6+k*4,.0,44,(0,0,-.05)),dict(distance=2.1)),guest=[ONE(0,0,0,i,q)],light=VI(q,1.),gaze=[look(q,turn=(-1)**k*24.)],**HL); t+=d
r.cut(w2-.05,push(r.t-w2,at('Me',9.,186,2.,58,(0,0,1.6)),dict(distance=12.)),guest=[ONE()],light=CO('Me',.6),**HL); T(r.word('w9',19,a),r.t-.05,'WALKING IN ALONE',106.,.09,PU)
# say it out loud
S11=r.t; a=r.say('w10',gap=.8); w=r.word('w10',6,a); w2=r.word('w10',10,a); w3=r.word('w10',13,a)
r.cut(a-.1,push(w-a+.1,at("Me's head",2.8,8,.0,46,(0,0,-.05)),dict(distance=2.4)),guest=[ONE()],light=VI('Me',.8),**HL)
r.cut(w-.05,push(w2-w,at("Me's head",2.6,-8,.0,46,(0,0,-.05)),dict(distance=2.2)),guest=[ONE()],act=[em('Me',.0,5)],light=CO('Me',1.1),**HL); T(w,w2-.05,'SAY IT OUT LOUD',116.,.09)
r.cut(w2-.05,push(w3-w2,at('Me',6.4,16,.4,54,(1.,0,1.6)),dict(distance=5.6)),guest=G3,act=[em('Me',.0,1),em('p1',.3,1)],light=CO('Me',1.1),**HL)
r.cut(w3-.05,push(r.t-w3,at('q2',8.6,4,.8,56,(0,0,1.5)),dict(distance=7.4)),guest=CR[:10],act=[em(f'q{j}',.15*j%.9,(4,15,25)[j%3]) for j in range(10)],light=CO('q2',1.4,(3.,1.,3.2),14.),**HL); T(w3,r.t-.1,'THAT IS HOW YOU WIN',98.,.09)
v=r.t; r.end=v+5.2; r.snd(v+.4,'props/snd/v0.wav',7.)
r.cut(v-.05,push(5.25,eye(38.,-1.),dict(distance=28.)),**EY); T(v+.6,v+3.4,'"DEATH IS CLOSE"',100.,.72,PU); T(v+2.6,r.end,"AHN'QIRAJ",150.,.08,'FFD100'); T(v+2.8,r.end,'NOT OPEN IN FOREVER. YET.',66.,.155,'FFFFFF')
music(r,0,S2,'wa',-12,.1,.6); music(r,S2,S6-S2,'wb',-14); music(r,S6,S8-S6,'wc',-11); music(r,S8,S11-S8,'wd',-13); music(r,S11,r.end-S11,'wa',-11,.4,1.6)
lift(r,[HL,TU],1.45)
r.write()
