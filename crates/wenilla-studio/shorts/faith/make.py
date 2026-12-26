import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('faith')
mus(fa=r'ZoneMusic\Desert\DayDesert01',fb=r'Musical Moments\mystery\mystery05-zone',fc=r'Musical Moments\angelic\angelic01',fd=r'ZoneMusic\Desert\DayDesert02')
fx(wind=r'Ambience\ZoneAmbience\PlainsDesertDay',thud=r'Character\Orc\OrcMale\OrcMaleDeath',yell=r'Character\Orc\OrcMale\OrcMaleWoundCrit')
PK=Q('needles','plank',minute=1050,exposure=1.2); DO=Q('needles','dorn',exposure=2.4); DP='Dorn Plainstalker'
X,Y,Z=-4916.,-1596.,103.; MX,MY,MZ=-4896.,-1596.,105.
G0=lambda yaw=0,x=X: GR(x,Y+.9,yaw,Z); M0=lambda yaw=0,x=X: MO(x,Y-1.,yaw,Z)
WL=lambda w,b=1.: [lamp(w,(3.*b,1.9*b,1.*b),(1.8,1.,2.4),8.)]
def drop(who,x0,y0,T_,yaw=180,z0=103.3,out=6.,deep=95.):   # a leap off the edge; seconds T_
    k=[dict(at=0,place=[x0,y0,z0],yaw=yaw)]
    for i in range(1,9):
        t=T_*i/8; z=z0+3.2*min(t,.5)*(1-min(t,.5))*2-.0-(12.*max(0,t-.3)**2); k.append(dict(at=t,place=[x0-out*t/T_*1.4,y0,max(z,z0-deep)],yaw=yaw))
    return dict(who=who,how='fall',floor=False,ground=False,key=k)
# 0
b=r.say('f0','Grosh',at=.15,gap=.4); w=W(r,'f0',b,'jump')
r.cut(0,push(r.t-.7,at('Grosh',4.2,340,.2,52,(0,0,1.5)),dict(distance=3.4)),guest=[GR(X-2.4,Y,180-150,Z)],gaze=[look('Grosh',tilt=-20.),look('Grosh',at=1.2,tilt=-28.)],**PK)
r.cut(r.t-.75,[key(0,look=[X-7,Y,Z-6],distance=9,angle=0,height=16,fov=62),key(2.2,look=[X-12,Y,Z-30],distance=14,angle=0,height=36,fov=62)],guest=[GR(X-2.4,Y,180,Z)],**PK); T(0,r.t+1.1,'TEST OF FAITH',128.,.1); T(.4,r.t+1.1,'A complete guide',60.,.155,'FFFFFF')
r.t+=1.2
# 1 Dorn
S1=a=r.say('f1','Morticus',gap=.3); w=W(r,'f1',a,'And')
r.cut(a-.1,push(w-a+.1,at(DP,6.6,150,.4,54,(0,0,1.9)),dict(distance=5.)),light=WL(DP,.8),**DO); pin(r,a+.3,w-.1,DP,'DORN PLAINSTALKER',3.4)
r.cut(w-.05,push(r.t-w,at(DP+"'s head",3.2,154,.0,46,(0,0,-.2)),dict(distance=2.6)),act=[em(DP,.1,1)],light=WL(DP,.9),**DO)
scroll(r,w+.05,r.t-.05,'Test of Faith',['If you have faith, leap from the planks above Thousand Needles.'],('Level 25 or higher','Horde only','No refunds'),'props/gd/face4.png')
a=r.say('f2','Morticus',gap=.5)
r.cut(a-.1,push(r.t-a+.1,spot(MX-12,MY,Z,28,205,15,60),dict(distance=42.,height=24.)),guest=[M0(180),G0(180)],**PK); r.snd(a,'props/snd/map.wav',-6)
b=r.t; r.say('f3','Grosh',gap=.2); talk(r,b-.05,r.t,'Grosh',12,2.1,g=[M0(),G0()],to='Morticus',scene=PK,e=6)
b=r.t; r.say('f4','Morticus',gap=.25); talk(r,b-.05,r.t,'Morticus',350,1.8,g=[M0(),G0()],scene=PK)
b=r.t; r.say('f5','Grosh',gap=.2); talk(r,b-.05,r.t,'Grosh',8,1.7,g=[M0(),G0()],to='Morticus',scene=PK,e=6)
b=r.t; r.say('f6','Morticus',gap=.5); talk(r,b-.05,r.t,'Morticus',354,1.4,g=[M0(),G0()],scene=PK,k=.92)
# 2 the plank
S7=a=r.say('f7','Morticus',gap=.35); w=W(r,'f7',a,'And'); w2=W(r,'f7',a,'looked')
PX=[('Mogar',P10),('Hurgan',P10),('Gorrak',P10)]
r.cut(a-.1,push(w-a+.1,spot(-4910,-1596,103.4,9.,25,2.4,56),dict(distance=7.)),**PK); T(a+.3,w-.1,'ONE PLANK',130.,.09)
r.cut(w-.05,push(w2-w,at('q0',7.,150,1.4,58,(1.6,0,1.2)),dict(distance=6.)),guest=[g1(f'q{j}',n,t,X-1.4+2.6*j,Y+(0,.5,-.5)[j],180,Z,without=[0]) for j,(n,t) in enumerate(PX)],**PK)
r.cut(w2-.05,[key(0,look=[X-7,Y,Z-6],distance=9,angle=0,height=16,fov=60),key(r.t-w2,look=[X-9,Y,Z-22],distance=10,angle=0,height=30,fov=60)],guest=[g1('q0','Mogar',P10,X-2.2,Y,180,Z,without=[0])],gaze=[look('q0',tilt=-30.)],**PK)
a=r.say('f8','Morticus',gap=.5); w=W(r,'f8',a,'Some',1); w2=W(r,'f8',a,'Some',2)
r.cut(a-.1,push(w-a+.1,at('q0',4.6,20,.3,52,(0,0,1.)),dict(distance=4.)),guest=[g1('q0','Mogar',P10,X+2.,Y,0,Z,without=[0])],act=[dict(who='q0',at=-3,stand=1)],**PK); T(a+.2,w-.1,'TEN MINUTES',120.,.09,'FFFFFF')
r.cut(w-.05,push(w2-w,at('q1',4.,10,.3,50,(0,0,1.5)),dict(distance=3.4)),guest=[g1('q1','Hurgan',P10,X+2.,Y,0,Z,without=[0])],gaze=[look('q1',turn=40.),look('q1',at=1.,turn=-40.)],**PK)
flood(r,[('1. General - Thousand Needles','Hurgan','do i just jump??'),('1. General - Thousand Needles','Skarn','yes'),('1. General - Thousand Needles','Tahomo','no'),('1. General - Thousand Needles','Hurgan','which one')],w2-w-.05,at=w,y=.78)
r.cut(w2-.05,push(r.t-w2,at('q2',5.,200,1.,54,(1.,0,1.3)),dict(distance=4.6)),guest=[g1('q2','Gorrak',P10,X+1.,Y,0,Z,without=[0])],path=[dict(who='q2',how='run',floor=True,key=[dict(at=0,place=[X+1.,Y,Z]),dict(at=r.t-w2+.3,place=[X+9.,Y,Z+1.4])])],**PK)
# 3 the leap
S9=a=r.say('f9','Morticus',gap=.1); w=W(r,'f9',a,'jump')
J=w+.35; r.t=J+2.5; r.cut(a-.1,push(J-a,at('Grosh',5.,205,.7,54,(0,0,1.4)),dict(distance=3.8)),guest=[GR(X-1.,Y,180,Z)],gaze=[look('Grosh',tilt=-15.)],**PK)
r.cut(J-.05,[key(0,look=[X-7,Y,Z+1],distance=10,angle=262,height=1.,fov=60),key(.8,look=[X-9,Y,Z-2],distance=11,angle=262,height=3.,fov=60),key(2.55,look=[X-13,Y,Z-52],distance=24,angle=262,height=30.,fov=60)],guest=[GR(X-4,Y,180,Z)],path=[drop('Grosh',X-5.6,Y,2.6)],shake=.3,**PK); r.snd(J+.3,'props/snd/yell.wav',-3)
S10=a=r.say('f10','Morticus',gap=.6); w=W(r,'f10',a,'Dorn'); w2=W(r,'f10',a,'Only')
r.cut(a-.1,push(w-a+.1,at('Grosh',4.6,150,.4,52,(0,0,1.4)),dict(distance=3.8)),guest=[GR(-5187.4,-2804.4,150,-6.9)],gaze=[look('Grosh',turn=40.),look('Grosh',at=.9,turn=-40.)],light=WL('Grosh',1.),**DO); T(a+.2,w-.1,'YOU LIVE',150.,.09)
r.cut(w-.05,push(w2-w,at(DP,5.6,140,.3,52,(-.8,.6,1.9)),dict(distance=4.6)),guest=[GR(-5185.8,-2804.6,310,-6.9)],act=[em(DP,.2,1)],gaze=[look('Grosh',DP)],light=WL(DP,.9),**DO)
r.cut(w2-.05,push(r.t-w2,at(DP+"'s head",2.8,154,.0,44,(0,0,-.2)),dict(distance=2.2)),act=[em(DP,.1,1)],light=WL(DP,.9),**DO); T(w2+.1,r.t-.1,'"BELIEVE IN SOMETHING"',92.,.09)
# 4 the wrong cliff
S11=b=r.t; r.say('f11','Grosh',gap=.0); CX_,CY_=-4896.,-1596.
r.cut(b-.05,push(r.t-b+.1,at('Grosh',5.,20,.3,54,(0,0,1.4)),dict(distance=4.4)),guest=[GR(CX_,CY_,20,MZ)],act=[em('Grosh',.05,4)],**PK)
b=r.t; r.t+=2.; r.cut(b-.05,push(2.1,at('Morticus',7.6,0,1.,58,(0,1.3,1.4)),dict(distance=7.2)),guest=[MO(CX_+2,CY_-1.2,60,MZ),GR(CX_+2,CY_+1.4,90,MZ)],path=[dict(who='Grosh',how='run',floor=True,key=[dict(at=0,place=[CX_+2,CY_+1.6,MZ]),dict(at=.35,place=[CX_+2,CY_+1.7,MZ]),dict(at=2.,place=[CX_+2,CY_+12,MZ])])],gaze=[look('Morticus','Grosh')],**PK)
a=r.say('f12','Morticus',gap=.2); w=W(r,'f12',a,'That'); r.end=r.t+1.9
talk(r,a-.1,r.t,'Morticus',4,1.7,g=[MO(CX_+2,CY_-1.2,0,MZ)],gaze_=0,scene=PK) if False else r.cut(a-.1,push(r.t-a+.1,at("Morticus's head",1.8,4,.0,42,(0,0,-.05)),dict(distance=1.45)),guest=[MO(CX_+2,CY_-1.2,0,MZ)],gaze=[look('Morticus',turn=50.),look('Morticus',at=1.4)],**PK)
r.snd(r.t-.05,'props/snd/yell.wav',-12); r.snd(r.t+.75,'props/snd/thud.wav',-8)
r.cut(r.t-.05,push(r.end-r.t,at("Morticus's head",1.9,2,.0,42,(0,0,-.05)),dict(distance=2.2)),guest=[MO(CX_+2,CY_-1.2,0,MZ)],gaze=[look('Morticus')],**PK); close(r,T,r.t+.95,'JUST JUMP','(from the plank)',s=150.)
lift(r,[DO],1.2)
music(r,0,S7,'fa',-12,.1,.5); music(r,S7,S9-S7,'fb',-11); music(r,S9,S10-S9,'fc',-9,.1,.3); music(r,S10,S11-S10,'fc',-10); music(r,S11,r.end-S11,'fd',-12,.2,.8); r.snd(0,'props/snd/wind.wav',-20,seconds=r.end,fade_out=.8)
r.write()
