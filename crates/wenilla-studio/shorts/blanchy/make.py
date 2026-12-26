import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('blanchy')
mus(ba=r'ZoneMusic\Plains\DayPlains02',bb=r'Musical Moments\battle\battle02',bc=r'Musical Moments\gloomy\gloomy01',bd=r'Musical Moments\angelic\angelic01')
fx(loot=r'Interface\PickUp\PickUpHerb',golem=r'Creature\HarvestGolem\HarvestGolemFootstepA')
BL=Q('quests2','blanchy',minute=1020,exposure=1.25); OA=Q('quests2','oats',minute=960,exposure=1.2,hide=['Pippa','Lens','Riverpaw Gnoll','Riverpaw Scout','Riverpaw Runt','Riverpaw Outrunner']); GY=Q('quests2','blanchy',minute=1170,exposure=1.2,hide=['Pippa','Lens','Old Blanchy','Verna Furlbrow','Farmer Furlbrow','Theodore Furlbrow'])
BX,BY=-9853.2,924.9; EX_,EY_=-9862.,914.; H='Old Blanchy'
E0=lambda yaw=250: EL(EX_,EY_,yaw); L0=lambda yaw=250: LY(EX_+.5,EY_+1.8,yaw)
props.icon(1443,'props/gd/oats.png')
def hud(t0,t1,n):   # the bag filling up
    r.add('picture',at=t0,until=t1,file='../props/gd/oats.png',x=.5,y=.15,width=.17); T(t0,t1,f'{n} / 8',100.,.2,'FFFFFF')
# 0
a=r.say('b0','Elaran',at=.15,gap=.35); w=W(r,'b0',a,'And')
r.cut(0,push(w,at(H,7.,285,.5,52,(0,0,1.3)),dict(distance=5.2)),**BL); T(0,r.t-.1,'OLD BLANCHY',140.,.1); T(.4,r.t-.1,'A complete guide',60.,.16,'FFFFFF')
RN=[g1(f'p{j}',n,t,BX-6-3.*j,BY-9-2.*j,60,without=[0]) for j,(n,t) in enumerate((('Maren',C5),('Perrin',C5),('Faelan',C6)))]
r.cut(w-.05,push(r.t-w,at(H,7.6,250,1.,56,(-1.6,-1.6,1.1)),dict(distance=7.)),guest=RN,path=[run(f'p{j}',(0,BX-8-1.5*j,BY-8-2.*j),(1.2+.15*j,BX-3.+1.6*(j==1),BY-1.6-1.3*j,0,(20,70,40)[j])) for j in range(3)],act=[em(f'p{j}',1.5+.2*j,(3,1,3)[j]) for j in range(3)],**BL)
# 1 the farm
a=r.say('b1','Elaran',gap=.4); w=W(r,'b1',a,'machines'); w2=W(r,'b1',a,'Then'); w3=W(r,'b1',a,'She')
r.cut(a-.1,push(w-a+.1,at(H+"'s head" if False else H,5.2,300,.3,48,(.6,0,1.7)),dict(distance=4.4)),**BL); pin(r,a+.2,w-.1,H,'OLD BLANCHY',2.55)
WX_,WY_=-9790.,1010.
r.cut(w-.05,push(w2-w,at('m0',8.,200,-.2,56,(0,0,1.8)),dict(distance=6.4)),guest=[m1(f'm{j}',(367,514,378)[j],WX_-3*(j>0),WY_+(0,3.4,-3.4)[j],200) for j in range(3)],path=[run(f'm{j}',(0,WX_-3*(j>0),WY_+(0,3.4,-3.4)[j]),(w2-w+.3,WX_-3*(j>0)-2.,WY_+(0,3.4,-3.4)[j]-.7)) for j in range(3)],shake=.4,**BL); r.snd(w,'props/snd/golem.wav',-2)
r.cut(w2-.05,push(w3-w2,spot(-9853,922,32.,9.,235,1.6,56),dict(distance=7.4)),**BL)
r.cut(w3-.05,push(r.t-w3,at(H,3.6,352,.2,46,(.85,-.98,1.85)),dict(distance=2.8)),**BL)
# 2 the ask
a=r.say('b2','Elaran',gap=.4); w=W(r,'b2',a,'eight')
r.cut(a-.1,push(w-a+.1,at('Verna Furlbrow',4.,274,.2,50,(0,0,1.4)),dict(distance=3.)),act=[em('Verna Furlbrow',.1,1)],**BL)
r.cut(w-.05,push(r.t-w,at("Verna Furlbrow's head",2.,274,.0,44,(0,0,-.05)),dict(distance=1.6)),act=[em('Verna Furlbrow',.2,20)],**BL)
scroll(r,w,r.t-.05,'Poor Old Blanchy',['Bring 8 Handfuls of Oats to Verna Furlbrow. The horse is hungry.'],('Level 9 or higher','Alliance only','100% worth it'),'props/gd/face2.png')
# 3 the search
S3=a=r.say('b3','Elaran',gap=.3); w=W(r,'b3',a,'fence')-.35; w2=W(r,'b3',a,'barn')-.35; w3=W(r,'b3',a,'Little')
SK=[(-9750.4,1200.7),(-9916.3,1195.9),(-10179,1192.4),(-11139.8,892.3),(-11325.2,1734.8),(-10619.7,1952.8),(-10997.9,1882.2),(-10662.3,1792.6),(-10735.1,1685.6),(-11107.7,781)]
r.cut(a-.1,push(w-a+.1,at('Lyssa',6.,130,1.4,56,(0,0,1.3)),dict(distance=6.6)),guest=[LY(-9800,1000,320)],path=[run('Lyssa',(0,-9800,1000),(w-a+.3,-9800+3.6*(w-a),1000+5.4*(w-a)))],**BL)
way(r,a+.1,w-.05,'Westfall',[(BX,BY),(-9916,1195),(-10179,1192),(-10350,1450),(-10619,1700),(-10662,1792),(-10619,1952)],[dict(p=(BX,BY),text='Blanchy',dx=24)]+[dict(p=p,cross=1,at=.15+.08*i) for i,p in enumerate(SK)])
def sack(t0,t1,yaw,ang,d,n):
    r.cut(t0,push(t1-t0,spot(-9750.4,1200.7,41.6,d,ang,1.,52),dict(distance=d*.8)),guest=[LY(-9750.4+1.1*math.cos(math.radians(yaw)),1200.7+1.1*math.sin(math.radians(yaw)),(yaw+180)%360)],act=[dict(who='Lyssa',at=-.2,stand=8)],**OA); hud(t0+.05,t1-.05,n); r.snd(t0+.15,'props/snd/loot.wav',-2)
sack(w-.05,w2-.05,-40,20,5.,1); sack(w2-.05,w3-.05,30,-30,5.4,2); sack(w3-.05,r.t,0,45,4.2,3)
b=r.t; r.say('b4','Lyssa',gap=.25); talk(r,b-.05,r.t,'Lyssa',200,1.9,g=[E0(),L0(205)],to='Elaran',scene=BL,e=5)
b=r.t; r.say('b5','Elaran',gap=.45); talk(r,b-.05,r.t,'Elaran',254,1.7,g=[E0(),L0()],to='Lyssa',scene=BL)
S6=a=r.say('b6','Elaran',gap=.4); w=W(r,'b6',a,'And')
MX,MY=-9770.,1015.; ML=[m1(f'm{j}',(514,367,378)[j],MX+(0,-1.4,-1.4)[j],MY+(0,2.6,-2.6)[j],40) for j in range(3)]; LF=LY(MX+2.6,MY+2.2,220)
r.cut(a-.1,push(w-a+.1,at('m0',8.2,312,1.2,56,(1.2,1.,1.3)),dict(distance=7.)),guest=ML+[LF],act=[dict(who='Lyssa',at=.1+.8*k,strike='m0') for k in range(4)]+[dict(who=f'm{j}',at=.3+.5*j,strike='Lyssa') for j in range(3)]+[dict(who='m0',at=w-a-.4,stand=7)],shake=.6,**BL); r.snd(a+.3,'props/snd/golem.wav',-2)
r.cut(w-.05,push(r.t-w,at('Lyssa',5.,50,.9,54,(-.6,0,1.)),dict(distance=4.2)),guest=ML+[LF],act=[fall(f'm{j}') for j in range(3)]+[dict(who='Lyssa',at=.1,stand=8)],**BL); hud(w+.2,r.t-.05,4)
# 4 back
S7=a=r.say('b7','Elaran',gap=.7); w=W(r,'b7',a,'And'); w2=W(r,'b7',a,'nothing'); LB=lambda: LY(BX+1.6,BY-1.5,130)
r.cut(a-.1,push(w-a+.1,at(H,8.,292,.8,54,(.4,-.6,1.2)),dict(distance=6.6)),guest=[LY(BX+8,BY-5,150)],path=[run('Lyssa',(0,BX+9.5,BY-4),(w-a,BX+1.6,BY-1.7,0,130))],**BL); hud(a,w-.05,8)
r.cut(w-.05,push(w2-w,at('Lyssa',3.6,250,.2,50,(-.3,.4,1.4)),dict(distance=3.2)),guest=[LB()],gaze=[look('Lyssa',H)],act=[em('Lyssa',.1,3)],**BL)
r.cut(w2-.05,push(r.t-w2,at(H,4.2,300,.3,46,(.5,0,1.7)),dict(distance=3.2)),**BL); r.snd(w2+.2,'props/snd/done.wav',-6)
# 5 what became of her
S8=a=r.say('b8','Elaran',gap=.8); w=W(r,'b8',a,'And'); w2=W(r,'b8',a,'And',1); w3=W(r,'b8',a,'She')
r.cut(a-.1,push(w-a+.1,spot(-9853,921,33.,26,245,6.,56),dict(distance=20.)),**GY); T(a,w-.1,'YEARS LATER',120.,.09,'FFFFFF')
r.cut(w-.05,push(w2-w,spot(-9853,922,32.,9.,235,2.,56),dict(distance=7.)),**GY)
HB=m1('B',236,BX,BY,311)
r.cut(w2-.05,push(w3-w2,spot(BX,BY,31.6,7.6,285,2.2,52),dict(distance=6.2)),guest=[HB],act=[fall('B')],**GY)
r.cut(w3-.05,push(r.t-w3,spot(BX,BY,31.6,6.2,285,3.,52),dict(distance=9.,height=5.)),guest=[HB],act=[fall('B')],**GY)
S9=a=r.say('b9','Elaran',gap=.6); w=W(r,'b9',a,'she'); w2=W(r,'b9',a,'So')
talk(r,a-.1,w-.05,'Elaran',254,2.,g=[E0(),L0()],scene=BL)
r.cut(w-.05,push(w2-w,at(H,6.,290,.4,50,(0,0,1.4)),dict(distance=4.6)),**BL); T(w+.2,w2-.1,'STILL WAITING',124.,.09)
talk(r,w2-.05,r.t,'Elaran',246,1.6,g=[E0(),L0()],scene=BL)
b=r.t; r.say('b10','Lyssa',gap=.3); talk(r,b-.05,r.t,'Lyssa',200,2.,g=[E0(),L0(205)],to='Elaran',scene=BL)
b=r.t; r.say('b11','Elaran',gap=.3); r.end=r.t+1.6
talk(r,b-.05,r.t,'Elaran',252,1.4,g=[E0(),L0()],to='Lyssa',scene=BL,k=.92); r.cut(r.t-.05,push(r.end-r.t,at(H,3.8,325,.2,46,(.85,-.98,1.85)),dict(distance=3.)),**BL); close(r,T,r.t,'FEED THE HORSE',s=118.)
music(r,0,S3,'ba',-12,.1,.5); music(r,S3,S6-S3,'ba',-13); music(r,S6,S7-S6,'bb',-11,.1,.3); music(r,S7,S8-S7,'bd',-10); music(r,S8,S9-S8,'bc',-8); music(r,S9,r.end-S9,'bd',-10,.3,.9)
r.write()
