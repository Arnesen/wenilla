import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('helcular')
mus(ha=r'ZoneMusic\Mountain\DayMountain01',hb=r'Musical Moments\battle\battle05',hc=r'Musical Moments\gloomy\gloomy02',hd=r'ZoneMusic\EvilForest\DayEvilForest01')
fx(bones=r'Creature\SkeletonMage\SkeletonMageAttackA')
SO=Q('quests','south',minute=1170,exposure=1.35); SU=Q('quests','south',minute=720,exposure=1.2); TA=Q('quests','tarren',hide=['Pippa','Lens','Spirit Healer']); YE=Q('quests','yeti',exposure=2.8,hide=['Pippa','Lens','Cave Yeti','Ferocious Yeti'])
GX,GY=-745.,-612.; HX_,HY_=-822.,-534.
M0=lambda y=20: MO(GX,GY,y); G0=lambda y=20: GR(GX-.8,GY+1.9,y)
HE=lambda x,y,yaw,z=0: m1('Helc',1669,x,y,yaw,1.,z)
RED=lambda w,b=1.: [lamp(w,(3.4*b,.9*b,.5*b),(1.6,1.2,2.4),9.)]
def guard(n,x,y,yaw): return m1(n,3705,x,y,yaw)
FG=[guard('g0',HX_+3.2,HY_+1.2,200),g1('g1','Morgan',C5,HX_+1.6,HY_+3.2,240,without=[0]),g1('g2','Maren',C5,HX_+3.4,HY_-1.4,160,without=[0]),guard('g3',HX_+5.2,HY_+3.,215)]
props.icon(10275,'props/gd/rod.png')
# 0
a=r.say('h0','Morticus',at=.15,gap=.4); w=W(r,'h0',a,'Who')
r.cut(0,push(w,at('Helc',8.6,100,1.7,58,(1.4,0,1.2)),dict(distance=7.4)),guest=[HE(HX_,HY_,20)]+FG,act=[dict(who='Helc',at=.3,cast=686,toward='g1',takes=.7),dict(who='g1',at=.6,strike='Helc'),dict(who='g2',at=.2,strike='Helc'),dict(who='g0',at=1.,emote=5),dict(who='Helc',at=2.,cast=686,toward='g0',takes=.7)],light=RED('Helc',1.2),shake=.5,**SO)
flood(r,[('LocalDefense','Southshore','Southshore is under attack!'),('General','Pallydan','WHO IS THIS SKELETON'),('General','Elfie','he killed the innkeeper lol'),('LocalDefense','Southshore','Southshore is under attack!'),('General','Bobthemage','alliance pls'),('General','Pallydan','he killed me again'),('General','Pallydan','who SUMMONED this')],2.2)
r.cut(w-.05,push(r.t-w,at("Helc's head",2.6,30,.05,44,(0,0,-.05)),dict(distance=1.9)),guest=[HE(HX_,HY_,20)],act=[dict(who='Helc',at=.1,cast=686,takes=1.4)],light=RED('Helc',1.3),**SO); T(w,r.t-.05,'WHO IS HELCULAR?',112.,.1); T(w+.4,r.t-.05,'A complete guide',60.,.15,'FFFFFF')
b=r.t; r.say('h1','Morticus',gap=.7); talk(r,b-.05,r.t,'Morticus',24,1.8,g=[M0(),G0()],scene=SU,k=.75)
# 1 Thaivand
S2=a=r.say('h2','Morticus',gap=.35); w=W(r,'h2',a,'people'); w2=W(r,'h2',a,'He')
r.cut(a-.1,push(w-a+.1,at('Novice Thaivand',6.,125,.6,52,(0,0,1.5)),dict(distance=4.6)),**TA); pin(r,a+.3,w-.1,'Novice Thaivand','NOVICE THAIVAND'); pin(r,a+1.2,w-.1,'Novice Thaivand','Tarren Mill',2.25,46.,'FFFFFF')
r.cut(w-.05,push(w2-w,at('Helc',7.,20,1.,54,(0,0,1.2)),dict(distance=5.6)),guest=[HE(-739.8,-623.8,20),guard('g0',-739.,-621.6,250),guard('g3',-739.4,-626.,75)],act=[em('g0',.2,25),em('g3',.6,5)],**SO)
r.cut(w2-.05,push(r.t-w2,at("Novice Thaivand's head",2.,119,.0,44,(0,0,-.05)),dict(distance=1.6)),act=[em('Novice Thaivand',.15,1)],**TA)
scroll(r,w2+.05,r.t-.05,"Helcular's Revenge",["Bring the rod of Helcular to Novice Thaivand in Tarren Mill. Then give his master back to Southshore."],('Level 29 or higher','Horde only','Never says sorry'),'props/gd/face1.png')
# 2 yetis
a=r.say('h3','Morticus',gap=.3); w=W(r,'h3',a,'yeti'); YX,YY=-182.,-342.
yt=lambda n,m,x,y,yaw,s=1.: m1(n,m,x,y,yaw,s)
YL=lambda w_: [lamp(w_,(2.2,4.4,3.4),(2.2,1.8,2.8),12.)]
r.cut(a-.1,push(r.t-a+.1,at('Y',7.6,50,.9,56,(-1.,.8,1.3)),dict(distance=6.4)),guest=[m1('Y',3206,YX,YY,140,1.,56),GR(YX-2.,YY+1.66,320,56)],act=[dict(who='Grosh',at=.4,strike='Y'),dict(who='Y',at=1.1,strike='Grosh'),dict(who='Grosh',at=1.8,strike='Y'),dict(who='Grosh',at=2.8,strike='Y')],light=YL('Y'),**YE); r.add('picture',at=W(r,'h3',a,'rod'),until=r.t-.05,file='../props/gd/rod.png',x=.5,y=.17,width=.2)
b=r.t; r.say('h4','Morticus',gap=.35)
r.cut(b-.05,push(r.t-b,at('Grosh',4.6,50,1.6,54,(-.8,0,.7)),dict(distance=4.)),guest=[m1('Y',3206,YX,YY,60,1.,56),GR(YX-1.6,YY-1.,60,56)],act=[fall('Y')],gaze=[look('Grosh','Y')],light=YL('Grosh'),**YE)
b=r.t; r.say('h5','Morticus',gap=.4); P5=[(0,0),(2.,1.6),(-1.6,2.6),(1.,-2.4),(-2.8,-.6)]
r.cut(b-.05,push(r.t-b,at('Grosh',7.6,50,2.8,56,(0,0,.6)),dict(distance=6.6)),guest=[m1(f'Y{j}',(3206,3207)[j%2],YX+p[0],YY+p[1],60+70*j,1.,56) for j,p in enumerate(P5)]+[GR(YX-1.4,YY+.4,60,56)],act=[fall(f'Y{j}') for j in range(5)],gaze=[look('Grosh'),look('Grosh',at=.5,turn=45.)],light=YL('Grosh'),**YE)
# 3 the flames
S6=a=r.say('h6','Morticus',gap=.3); w=W(r,'h6',a,'And')
FA=(-198.6,-337.8)
r.cut(a-.1,push(w-a+.1,at('Grosh',5.6,75,.7,54,(-1.,0,1.3)),dict(distance=4.6)),guest=[GR(FA[0]+1.9,FA[1]+.6,200,73)],act=[dict(who='Grosh',at=.4,cast=2006,takes=3.)],light=YL('Grosh'),**YE); T(a+.6,w-.1,'THREE FLAMES',130.,.09,'80FF60')
r.cut(w-.05,push(r.t-w,at('Grosh',7.,190,1.6,58,(3.,0,1.4)),dict(distance=6.)),guest=[GR(-700,-560,215)],path=[run('Grosh',(0,-700,-560),(r.t-w+.2,-700-5.4*(r.t-w),-560-3.8*(r.t-w)))],**SU)
way(r,w,r.t-.05,'Hilsbrad',[(-20,-930),(-120,-800),(-250,-600),(-205,-345),(-400,-560),(-620,-560),(-745,-615)],[dict(p=(-20,-930),text='Tarren Mill'),dict(p=(-205,-345),text='Yeti cave',at=.45),dict(p=(-745,-615),cross=1,at=.98),dict(p=(-745,-615),text='Southshore',at=.98)])
b=r.t; r.say('h7','Grosh',gap=.25); talk(r,b-.05,r.t,'Grosh',30,2.,g=[M0(60),G0(330)],to='Morticus',scene=SU,e=6)
b=r.t; r.say('h8','Morticus',gap=.75); talk(r,b-.05,r.t,'Morticus',18,1.6,g=[M0(),G0()],scene=SU,k=.9)
# 4 the grave
S9=a=r.say('h9','Morticus',gap=.5); w=W(r,'h9',a,'Put'); w2=W(r,'h9',a,'step')
r.cut(a-.1,push(w-a+.1,spot(-739,-621,19.6,9.,40,2.4,56),dict(distance=6.5)),**SU); r.add('pin',at=a+.9,until=w-.1,text="HELCULAR'S GRAVE",place=[-738.7,-621.4,20.6],up=.6,size=66.,colour='FFD100')
r.cut(w-.05,push(w2-w,at('Grosh',4.6,20,.4,52,(0,0,1.1)),dict(distance=4.)),guest=[GR(-737.2,-622.8,190)],act=[dict(who='Grosh',at=.1,stand=8)],**SU)
L=r.t-w2
r.cut(w2-.05,push(L,at('Grosh',5.6,30,.6,54,(-1.,0,1.3)),dict(distance=5.2)),guest=[GR(-736,-622.4,190),HE(-739.8,-623.8,20)],path=[run('Grosh',(0,-736,-622.4,0,190),(.7,-734.,-622.,0,190),how='stand'),dict(who='Helc',how='stand',ground=True,key=[dict(at=0,place=[-739.8,-623.8,-2.4],yaw=20),dict(at=.3,place=[-739.8,-623.8,-2.4],yaw=20),dict(at=L,place=[-739.8,-623.8,-.9],yaw=20)])],light=RED('Helc',1.),**SO); r.snd(w2,'props/snd/bones.wav',-6)
S10=a=r.say('h10','Morticus',gap=.6); w=W(r,'h10',a,'almost'); w2=W(r,'h10',a,'And')
r.cut(a-.1,push(w-a+.1,at('Helc',5.,20,.4,50,(0,0,1.4)),dict(distance=4.)),guest=[HE(-739.8,-623.8,20)],path=[dict(who='Helc',how='stand',ground=True,key=[dict(at=0,place=[-739.8,-623.8,-1.],yaw=20),dict(at=.9,place=[-739.8,-623.8,0],yaw=20)])],light=RED('Helc',1.6),**SO); T(a+.6,w-.1,'HELCULAR',150.,.09,'FF6040')
r.cut(w-.05,push(w2-w,at("Helc's head",2.4,24,-.05,44,(0,0,-.05)),dict(distance=1.8)),guest=[HE(-739.8,-623.8,20)],act=[dict(who='Helc',at=.1,cast=686,takes=1.6)],light=RED('Helc',1.6),**SO); T(w+.1,w2-.1,'ALMOST A LICH',116.,.09)
r.cut(w2-.05,push(r.t-w2,at('Helc',7.6,108,1.5,58,(1.4,0,1.2)),dict(distance=6.6)),guest=[HE(HX_,HY_,20)]+FG,act=[dict(who='Helc',at=.1,cast=686,toward='g1',takes=.6),dict(who='g1',at=.2,strike='Helc'),dict(who='g1',at=.95,stand=7),dict(who='g2',at=.5,strike='Helc'),dict(who='g2',at=1.7,stand=7),dict(who='Helc',at=1.1,cast=686,toward='g2',takes=.5)],light=RED('Helc',1.4),shake=.5,**SO)
# 5 the experience
a=r.say('h11','Morticus',gap=.5); w=W(r,'h11',a,'And')
r.cut(a-.1,push(w-a+.1,at('Helc',9.,60,2.6,58,(1.,.6,1.)),dict(distance=11.)),guest=[HE(HX_,HY_,60)]+FG,act=[fall('g1'),fall('g2'),fall('g0'),dict(who='g3',at=.5,stand=7),dict(who='Helc',at=.1,cast=686,toward='g3',takes=.4)],light=RED('Helc',1.4),**SO); T(a+.2,w-.1,'TWENTY YEARS',130.,.09)
r.cut(w-.05,push(r.t-w,at('Morticus',5.4,20,.5,54,(0,.95,1.5)),dict(distance=5.)),guest=[M0(),G0()],act=[em('Grosh',.6,4)],gaze=[look('Morticus','Grosh')],**SU); T(W(r,'h11',a,'experience')-.1,r.t-.05,'THE EXPERIENCE',130.,.09,'C060FF'); r.snd(W(r,'h11',a,'experience'),'props/snd/done.wav',-6)
b=r.t; r.say('h12','Grosh',gap=.3); r.end=r.t+1.8
talk(r,b-.1,r.t-.1,'Grosh',30,2.,g=[M0(),G0(350)],to='Morticus',scene=SU,e=6); talk(r,r.t-.1,r.end,'Morticus',20,1.8,g=[M0(),G0(350)],scene=SU,k=.8); close(r,T,r.t+.2,'IT WAS YOU',s=150.)
lift(r,[YE],1.35)
music(r,0,S2-.4,'hb',-12,.1,.2); music(r,S2-.4,S6-S2+.4,'ha',-13); music(r,S6,S9-S6,'hd',-13); music(r,S9,S10-S9,'hc',-10,.2,.2); music(r,S10,r.t-S10-.3,'hb',-11,.1,.5); music(r,r.t-.3,r.end-r.t+.3,'ha',-12,.2,.8)
r.write()
