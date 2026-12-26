import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('pumpkin')
mus(pa=r'ZoneMusic\EvilForest\DayEvilForest01',pb=r'ZoneMusic\EvilForest\DayEvilForest03',pc=r'Musical Moments\haunted\haunted01',pd=r'Musical Moments\gloomy\gloomy01')
fx(ghoul=r'Creature\Ghoul\mGhoulFidget1a',ghou2=r'Creature\Ghoul\mGhoulFidget1b')
PU=Q('quests2','pump',minute=1080,exposure=1.45); SI=Q('quests2','simmer',minute=1080,exposure=1.45); BR=Q('quests2','brill',exposure=1.7); CE=Q('quests2','cellar',exposure=2.7); 
FX_,FY_=2316.6,1396.4; ZE='Captured Scarlet Zealot'; ZX,ZY,ZZ=2292.4,233.1,27.3
G0=lambda yaw=200: GR(FX_,FY_,yaw); M0=lambda yaw=200: MO(FX_+.8,FY_+2.,yaw)
CL=lambda b=1.: [lamp(ZE,(5.*b,3.4*b,1.9*b),(-.6,2.,2.3),7.)]
props.icon(3225,'props/gd/pumpkin.png')
# 0
b=r.say('p0','Grosh',at=.1,gap=.35); w=W(r,'p0',b,'Ten')
r.cut(0,push(w,at('Grosh',5.4,200,.5,54,(0,.4,1.4)),dict(distance=4.2)),guest=[G0(),M0()],act=[em('Grosh',.1,4)],gaze=[look('Morticus','Grosh')],**PU)
r.cut(w-.1,push(r.t-w+.1,spot(2318.9,1398,33.9,4.2,0,1.2,52),dict(distance=3.)),**PU); T(0,r.t-.1,'TEN PUMPKINS',128.,.1); T(.4,r.t-.1,'A complete guide',60.,.155,'FFFFFF'); r.snd(.1,'props/snd/accept.wav',-4)
a=r.say('p1','Morticus',gap=.35); w=W(r,'p1',a,'And'); talk(r,a-.1,w-.05,'Morticus',196,2.4,g=[G0(),M0()],to='Grosh',scene=PU); talk(r,w-.05,r.t,'Morticus',204,1.7,g=[G0(),M0()],scene=PU)
# 1 Simmer
S2=a=r.say('p2','Morticus',gap=.3); w=W(r,'p2',a,'He'); w2=W(r,'p2',a,'take')-.12
r.cut(a-.1,push(w-a+.1,at('Deathguard Simmer',5.2,70,.4,52,(0,0,1.5)),dict(distance=4.)),**SI); pin(r,a+.3,w-.1,'Deathguard Simmer','DEATHGUARD SIMMER')
r.cut(w-.05,push(w2-w,spot(2310,1385,33,40,215,12,58),dict(distance=30.)),**PU)
way(r,w,w2-.05,'Tirisfal',[(2206,1184),(2260,1290),(2318,1395)],[dict(p=(2206,1184),text='Simmer',dx=24),dict(p=(2318,1395),cross=1,at=.9),dict(p=(1870,1600),text='Deathknell',dx=-60),dict(p=(2259,300),text='Brill')])
r.cut(w2-.05,push(r.t-w2,at('Grosh',5.6,20,.9,54,(0,0,.9)),dict(distance=4.6)),guest=[GR(2320.6,1398.8,215)],act=[dict(who='Grosh',at=.2,stand=8)],**PU)
scroll(r,w2+.1,r.t-.05,'Fields of Grief',["Steal 10 pumpkins from the farm, and bring them to Apothecary Johaan in Brill."],('Level 4 or higher','Horde only','Do not ask why'),'props/gd/face3.png')
b=r.t; r.say('p3','Grosh',gap=.2); talk(r,b-.05,r.t,'Grosh',204,2.,g=[G0(),M0()],to='Morticus',scene=PU,e=6)
b=r.t; r.say('p4','Morticus',gap=.5); talk(r,b-.05,r.t,'Morticus',198,1.6,g=[G0(),M0()],scene=PU,k=.92)
# 2 Johaan
S5=a=r.say('p5','Morticus',gap=.3); w=W(r,'p5',a,'He'); w2=W(r,'p5',a,'And')
r.cut(a-.1,push(w-a+.1,at('Apothecary Johaan',5.,300,.5,54,(0,.2,1.4)),dict(distance=3.8)),**BR); pin(r,a+.4,w-.1,'Apothecary Johaan','APOTHECARY JOHAAN',2.4,58.)
r.cut(w-.05,push(w2-w,at("Apothecary Johaan's head",2.6,300,.1,48,(0,0,-.35)),dict(distance=2.)),act=[dict(who='Apothecary Johaan',at=.1,cast=2329,takes=2.6)],light=GRN('Apothecary Johaan',1.4,(1.2,.6,1.4),5.),**BR); r.add('picture',at=w+.2,until=r.t-.05,file='../props/gd/pumpkin.png',x=.5,y=.87,width=.22)
r.cut(w2-.05,push(r.t-w2,at("Apothecary Johaan's head",1.9,286,.0,44,(0,0,-.05)),dict(distance=1.55)),act=[em('Apothecary Johaan',.2,1)],light=GRN('Apothecary Johaan',1.2,(1.2,.6,1.2),5.),**BR); T(w2,r.t-.1,'ONE OF THEM',120.,.09,'80FF60')
b=r.t; r.say('p6','Grosh',gap=.2); talk(r,b-.05,r.t,'Grosh',204,1.8,g=[G0(),M0()],to='Morticus',scene=PU,e=6)
b=r.t; r.say('p7','Morticus',gap=.6); talk(r,b-.05,r.t,'Morticus',198,1.4,g=[G0(),M0()],scene=PU,k=.94)
# 3 the cellar
S8=a=r.say('p8','Morticus',gap=.4); w=W(r,'p8',a,'There')
r.cut(a-.1,push(w-a+.1,at('Grosh',4.2,300,.5,54,(0,0,1.3)),dict(distance=3.6)),guest=[GR(2288.4,239.2,300,ZZ)],path=[dict(who='Grosh',how='run',floor=True,key=[dict(at=0,place=[2287.6,240.2,28.]),dict(at=w-a+.2,place=[2290.6,236.6,28.])])],light=WMM('Grosh',1.1,(1.4,-1.,2.)),**CE); T(a+.6,w-.1,"THE GALLOWS' END",112.,.09)
r.cut(w-.05,push(r.t-w,at(ZE,4.6,108,.3,52,(0,0,1.2)),dict(distance=3.4)),light=CL(.9),act=[em(ZE,.6,20)],**CE)
a=r.say('p9','Morticus',gap=.5); w=W(r,'p9',a,'He',1); w2=W(r,'p9',a,'And'); w3=W(r,'p9',a,'And',1)
r.cut(a-.1,push(w-a+.1,at(ZE+"'s head",2.2,108,.05,44,(0,0,-.1)),dict(distance=1.8)),act=[em(ZE,.1,20)],light=CL(1.),**CE)
r.cut(w-.05,push(w2-w,at(ZE,3.8,112,.5,50,(0,0,.9)),dict(distance=3.4)),act=[dict(who=ZE,at=-.4,stand=8)],light=CL(1.),**CE)
r.cut(w2-.05,push(w3-w2,at(ZE,5.2,130,.7,56,(0,1.,1.2)),dict(distance=4.6)),guest=[GR(2291.8,236.2,275,ZZ)],act=[dict(who=ZE,at=-3,stand=8),dict(who=ZE,at=.5,stand=0),em('Grosh',.2,1)],light=CL(1.),**CE); r.add('picture',at=w2+.2,until=w3-.05,file='../props/gd/pumpkin.png',x=.5,y=.17,width=.22)
r.cut(w3-.05,push(r.t-w3,at(ZE,3.4,106,.2,48,(0,0,1.3)),dict(distance=2.7)),act=[em(ZE,.1,2)],light=CL(1.),**CE); T(w3,r.t-.1,'"THANK THE LIGHT"',100.,.09,'FFFFFF')
S10=a=r.say('p10','Morticus',gap=1.1); w=W(r,'p10',a,'watch')
r.cut(a-.1,push(w-a+.1,at(ZE,3.,106,.2,48,(0,0,1.2)),dict(distance=2.5)),act=[em(ZE,.05,7)],light=CL(1.),**CE)
m=w+1.25
r.cut(w-.05,push(m-w,at(ZE,2.8,110,.1,48,(0,0,1.2)),dict(distance=2.3)),act=[em(ZE,.05,34),dict(who=ZE,at=.8,stand=7)],light=GRN(ZE,1.6,(-.6,2.,2.2),7.),shake=.6,**CE)
r.cut(m-.05,push(r.t-m,at('GH',3.6,108,.3,52,(0,0,.9)),dict(distance=2.8)),guest=[m1('GH',137,ZX,ZY,108,1.,ZZ)],act=[em('GH',.1,5),dict(who='GH',at=1.35,stand=7)],light=GRN('GH',1.7,(-.6,2.,2.2),7.),shake=.4,**{**CE,'hide':['Pippa','Lens',ZE]}); r.snd(m,'props/snd/ghoul.wav',-1)
# 4 you never asked
S11=a=r.say('p11','Morticus',gap=.5); w=W(r,'p11',a,'And')
H2={**CE,'hide':['Pippa','Lens',ZE]}; MM=lambda: MO(2290.6,236.4,300,ZZ); GG=lambda: GR(2289.2,237.4,300,ZZ)
r.cut(a-.1,push(w-a+.1,at('GH',4.4,120,1.4,54,(0,.6,.7)),dict(distance=3.8)),guest=[m1('GH',137,ZX,ZY,108,1.,ZZ),MO(2291.6,235.8,275,ZZ)],act=[fall('GH')],gaze=[look('Morticus',tilt=-25.)],light=WMM('GH',.9),**H2); T(a+.2,w-.1,'LEVEL SEVEN',130.,.09,'FFFFFF')
talk(r,w-.05,r.t,'Morticus',300,1.9,g=[MM(),GG()],scene=H2,light=WMM('Morticus',1.1,(1.4,-1.,2.)))
b=r.t; r.say('p12','Grosh',gap=.3); r.end=r.t+1.6
talk(r,b-.05,r.end,'Grosh',300,2.2,g=[MM(),GG()],scene=H2,light=WMM('Grosh',1.1,(1.4,-1.,2.))); close(r,T,r.t,'NEVER ASK',s=160.)
lift(r,[CE],1.28)
music(r,0,S2,'pa',-12,.1,.5); music(r,S2,S5-S2,'pb',-12); music(r,S5,S8-S5,'pa',-12); music(r,S8,S10-S8,'pc',-10); music(r,S10,S11-S10,'pd',-9,.1,.3); music(r,S11,r.end-S11,'pd',-10,.3,.9)
r.write()
