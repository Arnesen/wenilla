import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('sully')
mus(sa=r'Musical Moments\\gloomy\\gloomy01'.replace('\\\\','\\'),sb=r'CityMusic\Ironforge\Ironforge Intro',sc=r'Musical Moments\\sacred\\sacred02'.replace('\\\\','\\'),sd=r'ZoneMusic\EvilForest\NightEvilForest01')
fx(splash=r'Character\Footsteps\EnterWaterSplash\EnterWaterSmallA',under=r'Ambience\WMOAmbience\Undercity')
SP=Q('bridge','span',minute=1080,exposure=1.35); LE=Q('bridge','letter',exposure=2.6); SA=Q('quests','iforge',exposure=2.6); IM_={**OUT,'exposure':1.45,'minute':720,'hide':['Pippa','Lens','Ironforge Guard','King Magni Bronzebeard']}
X,Y,Z=-2362.,-2470.,76.; LX,LY_=-2363.,-2460.9
E0=lambda yaw=0: EL(X,Y,yaw,Z); L0=lambda yaw=0: LY(X-.6,Y-1.9,yaw,Z)
und=lambda d,a,h,z=-20.5,f=54: spot(LX,LY_,z,d,a,h,f)
paper('props/gd/sully_l1.png',[('To my wife,',74),('Sara Balloo',104),('Ironforge',74)]); paper('props/gd/sully_l2.png',[('July 14, 1861',62),('My very dear Sarah...',92)],seed=4)
# 0 the promise
a=r.say('y0','Elaran',at=.15,gap=.45); w=W(r,'y0',a,'The',1)
talk(r,0,w-.05,'Elaran',8,2.4,g=[E0(),L0()],scene=SP,e=1)
r.cut(w-.05,push(r.t-w,und(5.6,190,2.6),und(3.4,186,1.8)),**LE); T(0,w-.1,"SULLY BALLOO'S LETTER",96.,.12); T(.35,w-.1,'A complete guide',60.,.17,'FFFFFF'); r.snd(w-.05,'props/snd/splash.wav',-6)
# 1 the bridge
a=r.say('y1','Elaran',gap=.3); w=W(r,'y1',a,'broken')
r.cut(a-.1,push(w-a+.1,spot(-2362,-2490,75,120,45,40,60),dict(distance=104)),**SP)
way(r,a+.1,w,'Wetlands',[(-3765,-800),(-3500,-880),(-3330,-1010),(-3200,-1350),(-3180,-1800),(-3220,-2200),(-3000,-2420),(-2750,-2480),(-2600,-2480),(-2400,-2500)],[dict(p=(-3765,-800),text='Menethil Harbor',dx=20),dict(p=(-2420,-2500),cross=1,at=.95)])
r.cut(w-.05,push(r.t-w,spot(-2362,-2480,75,92,315,30,60),dict(angle=335.,distance=84)),**SP); T(w,r.t-.05,'THE THANDOL SPAN',108.,.09)
# 2 jump
a=r.say('y2','Elaran',gap=.15)
r.cut(a-.1,push(r.t-a+.1,at('Elaran',6.2,356,.5,52,(0,-.95,1.45)),dict(distance=5.6)),guest=[E0(),L0()],act=[em('Elaran',.2,25)],gaze=[look('Elaran','Lyssa'),look('Lyssa','Elaran')],**SP)
b=r.t; r.say('y3','Lyssa',gap=.3); talk(r,b-.1,r.t,'Lyssa',20,1.7,g=[E0(300),L0(20)],to='Elaran',scene=SP)
b=r.t; r.say('y4','Elaran',gap=.25); w=W(r,'y4',b,'Probably'); talk(r,b-.05,r.t,'Elaran',10,1.9,g=[E0(),L0()],to='Lyssa',scene=SP)
J=r.t; r.t+=1.75
f=dict(who='Lyssa',how='fall',floor=False,ground=False,key=[dict(at=0,place=[X,Y+4.5,75.5],yaw=90),dict(at=.35,place=[X,Y+7,74.],yaw=90),dict(at=1.,place=[X,Y+9,50.],yaw=90),dict(at=1.6,place=[X,Y+9.5,14.],yaw=90),dict(at=1.8,place=[X,Y+9.5,-3.],yaw=90)])
r.cut(J-.05,[key(0,around='Lyssa',look=[0,0,1.],distance=7.5,angle=28,height=2.,fov=60),key(.7,around='Lyssa',look=[0,0,1.],distance=8,angle=24,height=5.,fov=60),key(1.8,around='Lyssa',look=[0,0,1.],distance=11,angle=20,height=14,fov=60)],guest=[LY(X,Y+4.5,90,Z)],path=[f],shake=.4,**SP)
r.snd(J+1.62,'props/snd/splash.wav',2)
# 3 the bottom
S5=a=r.say('y5','Elaran',gap=.35); w=W(r,'y5',a,'skeleton'); w0=W(r,'y5',a,'Under'); w2=W(r,'y5',a,'letter')
r.cut(a-.1,push(w0-a+.1,und(16,205,9,-19),dict(distance=11,height=6)),guest=[LY(LX-3,LY_-3,40,-12)],path=[dict(who='Lyssa',how='run',floor=False,ground=False,key=[dict(at=0,place=[LX-7,LY_-5,-8],yaw=40),dict(at=w0-a+.2,place=[LX-4,LY_-2.6,-14],yaw=40)])],**LE)
r.cut(w0-.05,push(w2-w0,und(7,215,3.),dict(distance=5.,angle=200)),**LE); T(w,w2,'SULLY BALLOO',120.,.09)
r.cut(w2-.1,push(r.t-w2+.1,und(2.6,190,1.6,-20.9,46),dict(distance=2.)),**LE)
# 4 the letter
a=r.say('y6','Elaran',gap=.55); w=W(r,'y6',a,'letter')
r.cut(a-.1,push(w-a+.1,und(3.4,232,1.6,-20.7,48),dict(distance=2.8)),**LE)
r.cut(w-.05,push(r.t-w,und(3.,175,1.4,-20.9,46),dict(distance=2.4)),**LE); r.add('picture',at=w,until=r.t-.05,file='../props/gd/sully_l1.png',x=.5,y=.34,width=.78); r.snd(w,'props/snd/map.wav',-3)
# 5 Sara
S7=a=r.say('y7','Elaran',gap=.8); w=W(r,'y7',a,'does'); w2=W(r,'y7',a,'So'); w3=W(r,'y7',a,'tell')
SL=WMM('Sara',1.6,(1.6,.9,2.2),7.); SB={**IM_,'exposure':2.1}; GS=lambda: g1('Sara','Sara Balloo',S+'/takes/quests.take',-4918.,-940.,0,501.6)
r.cut(a-.1,push(w-a,at("Sara's head",3.2,14,.5,50,(0,0,-.35)),dict(distance=2.6)),light=SL,guest=[GS()],**SB); pin(r,a+.3,w-.1,'Sara','SARA BALLOO',2.3,70)
r.cut(w-.15,push(w2-w+.1,at("Sara's head",1.9,-14,.05,42,(0,0,-.05)),dict(distance=1.4)),light=SL,guest=[GS()],**SB)
SLY=lambda: LY(-4914.6,-940.,180,501.6)
r.cut(w2-.05,push(w3-w2,at("Lyssa's head",2.3,194,.1,46,(0,0,-.1)),dict(distance=1.8)),guest=[SLY()],gaze=[look('Lyssa',at=1.2,tilt=-25.)],light=WMM('Lyssa',.8,(1.2,.8,1.9),5.),**SB)
r.cut(w3-.05,push(r.t-w3,at("Sara",3.,10,1.,46,(0,0,1.15)),dict(distance=2.2)),act=[em('Sara',.55,18)],light=SL,guest=[GS()],**SB)
# 6 the king
a=r.say('y8','Elaran',gap=.6); w=W(r,'y8',a,'And'); w2=W(r,'y8',a,'For',1); KI=lambda: g1('K','King Magni Bronzebeard',C2,-4918.,-940.,90,501.6)
r.cut(a-.1,push(w-a+.1,at('K',7.5,91,1.4,54,(0,0,1.4)),dict(distance=5.6)),guest=[KI()],light=WMM('K',1.1),**IM_); T(a+.3,w-.1,'KING MAGNI',124.,.09,'60A8FF')
r.cut(w-.05,push(w2-w,at("K's head",2.4,95,.0,44,(0,0,-.05)),dict(distance=1.9)),guest=[KI()],act=[em('K',.2,1)],light=WMM('K',1.1),**IM_); T(w+.4,w2-.1,'A MEMORIAL',130.,.09)
r.cut(w2-.05,push(r.t-w2,und(4.6,190,2.2,-20.7,50),dict(distance=5.6,height=3.4)),**LE)
# 7 he was real
S9=a=r.say('y9','Elaran',gap=.5); w=W(r,'y9',a,'He')
talk(r,a-.1,w-.05,'Elaran',352,2.1,g=[E0(),L0()],scene=SP); talk(r,w-.05,r.t,'Elaran',6,1.45,g=[E0(),L0()],scene=SP,k=.9); T(w,r.t-.05,'HE WAS REAL',140.,.1)
a=r.say('y10','Elaran',gap=.9); w=W(r,'y10',a,'He'); w2=W(r,'y10',a,'One',1) if False else W(r,'y10',a,'week'); 
r.cut(a-.1,push(w-a+.1,und(6.5,205,3.4,-20.4,52),dict(distance=5.2)),**LE); T(a,w-.1,'SULLIVAN BALLOU',110.,.09); T(a+.5,w-.1,'1829 - 1861',72.,.145,'FFFFFF')
r.cut(w-.05,push(w2-w-.25,und(3.6,186,1.8,-20.8,48),dict(distance=2.8)),**LE); r.add('picture',at=w+.1,until=w2-.35,file='../props/gd/sully_l2.png',x=.5,y=.33,width=.82); r.snd(w+.1,'props/snd/map.wav',-5)
r.cut(w2-.3,push(r.t-w2+.3,und(4.,200,2.,-20.7,50),dict(distance=9.,height=6.)),**LE); T(w2,r.t-.2,'ONE WEEK LATER',118.,.09,'FFFFFF')
# 8 no
S11=b=r.t; r.say('y11','Lyssa',gap=.35); talk(r,b-.1,r.t,'Lyssa',20,2.,g=[E0(300),L0(20)],to='Elaran',scene=SP,e=6)
b=r.t; r.say('y12','Elaran',gap=.2); r.end=r.t+1.5; talk(r,b-.1,r.end,'Elaran',8,2.,g=[E0(),L0()],to='Lyssa',scene=SP); close(r,T,W(r,'y12',b,'You'),'TELL HER',s=170.)
music(r,0,S5-.2,'sd',-13,.1,.5); music(r,S5-.2,S7-S5,'sa',-10); music(r,S7,S9-S7,'sc',-10); music(r,S9,S11-S9,'sa',-9); music(r,S11,r.end-S11,'sb',-12,.2,.9)
r.write()
