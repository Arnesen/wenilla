import sys; sys.path.insert(0,'.')
from deep import *
r=begin('naga'); T=titles(r)
mus(qa=r'Musical Moments\angelic\angelic01',qb=r'Musical Moments\haunted\haunted01',qc=r'Musical Moments\battle\battle06',qd=r'Musical Moments\gloomy\gloomy02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
PU='C080FF'; BL='60C0FF'; RE='FF5040'
RUI={**HOLD,'exposure':1.25,'minute':720}; RX_,RY_=3500.,-5050.               # the old road at Eldarath
BEA={**HOLD,'exposure':1.3,'minute':720}
TEM={**HOLD,'exposure':1.6,'minute':720}; TMX,TMY,TMZ=9684.,2523.,1334.       # the temple of the moon, Darnassus
LAK={**HOLD,'exposure':.75,'minute':1200}
Q=lambda x,y,yaw,z=0,n='q': m1(n,1681,x,y,yaw,1.,z)
HB=lambda j,x,y,yaw,z=0: m1(f'h{j}',(10592,11207,12032,11045,1528)[j%5],x,y,yaw,1.,z)
NG=lambda j,x,y,yaw,z=0: m1(f's{j}',(4982,5028,11266,4921,11261)[j%5],x,y,yaw,1.,z)
SAR=lambda x,y,yaw,sc=2.4: m1('a',12449,x,y,yaw,sc)
r.t=.2
line(r,T,'q0',.5, sh(0,at('s0',9.,300,.8,54,(0,0,1.7)),dict(distance=6.6),[NG(j,RX_-(j>0)*1.8,RY_+(0,-2.8,2.8)[j],300) for j in range(3)],RUI,act=[em('s0',.3,15)],tt='EVERY NAGA',ts=130,tc=BL),
  sh('used',at('h0',7.,300,.6,54,(0,0,1.6)),dict(distance=5.2),[HB(j,RX_-(j>0)*1.4,RY_+(0,-1.9,1.9)[j],300) for j in range(3)],RUI,tt='WAS A NIGHT ELF',ts=110,tc=PU,snd=('bell',-5)))
line(r,T,'q1',.45, sh(0,at('q',6.4,180,.3,52,(0,0,1.5)),dict(distance=4.8),[Q(TMX,TMY,180,TMZ)],TEM,light=[lamp('q',(2.4,2.,3.4),(1.8,1.2,2.6),9.)],tt='AZSHARA',ts=150,tc=PU,tw='azshara'),
  sh('everybody',at('q',9.,20,1.6,56,(-1.5,0,1.3)),dict(distance=7.6),[Q(TMX,TMY,180,TMZ)]+[HB(j,TMX-3.2-1.6*(j//3),TMY-2.+2.*(j%3),0,TMZ) for j in range(5)],TEM,act=[dict(who=f'h{j}',at=-3.,stand=8) for j in range(5)],light=[lamp('q',(2.4,2.,3.4),(1.8,1.2,2.6),9.)]),
  sh('she',at("q's head",2.2,184,.05,44,(0,0,-.05)),dict(distance=1.75),[Q(TMX,TMY,180,TMZ)],TEM,light=[lamp('q',(2.4,2.,3.4),(1.8,1.2,2.6),9.)]))
line(r,T,'q2',.5, sh(0,spot(9660,2520,1338,16,0,3.,60),dict(distance=13.),scene=TEM,tt='A PALACE',ts=140,tc=PU),
  sh('by',spot(7650,-2600,470,100,180,20.,58),dict(distance=84.,angle=172),scene=LAK,tt='A LAKE OF MAGIC',ts=110,tc=BL),
  sh('and',at('h1',8.,180,.8,54,(0,0,1.5)),dict(distance=6.4),[HB(j,TMX+1.2*(j%2),TMY-3.2+1.6*j,180,TMZ) for j in range(5)],TEM,act=[dict(who=f'h{j}',at=.1*j,cast=116,takes=2.) for j in range(5)],light=BLU('h1',1.1,(1.8,0,2.4),10.)),
  sh('all',at('h2',5.,176,.3,50,(0,0,1.7)),dict(distance=3.8),[HB(j,TMX+1.2*(j%2),TMY-3.2+1.6*j,180,TMZ) for j in range(5)],TEM,act=[em('h2',.2,11)],light=BLU('h2',1.2,(1.8,0,2.4),10.)))
line(r,T,'q3',.5, sh(0,spot(DX,DY,24,110,205,10,58),dict(distance=96),scene=DRA(minute=1260,exposure=1.8)),
  sh('he',fr('a',30,30.,8,-3.,54,8.5),dict(distance=22.),[SAR(DX,DY,30)],DRA(minute=1260,exposure=2.),light=RD('a',1.2,(6.,2.,7.),22.),tt='SARGERAS',ts=150,tc=RE,snd=('boom',-3)),
  sh('and:2',at("q's head",2.6,176,.05,44,(0,0,-.05)),dict(distance=1.9),[Q(TMX,TMY,180,TMZ)],TEM,light=RD('q',.6,(1.8,1.2,2.6),9.),tt='"PERFECT"',ts=140,tc=PU,tw='perfect'))
line(r,T,'q4',.6, sh(0,at("q's head",1.9,180,.03,42,(0,0,-.05)),dict(distance=1.6),[Q(TMX,TMY,180,TMZ)],TEM,act=[em('q',0.,1)],light=RD('q',.6,(1.8,1.2,2.6),9.),tt='SHE AGREED',ts=130,tc=PU))
DM=[dem(j,RX_+(3.2,4.4)[j%2]*.6+2.,RY_-3.6+2.4*j,180) for j in range(4)]
line(r,T,'q5',.5, sh(0,spot(-11900,-3208,8,50,0,5,55),dict(distance=36),scene=OUT,tt='A DOOR',ts=150,tw='door',tc=RE),
  sh('and',at('d1',18.,110,2.6,56,(-2.2,0,1.4)),dict(distance=15.),DM+[HB(j,RX_-1.4,RY_-3.+2.*j,0) for j in range(4)],{**RUI,'minute':1180,'exposure':1.5},act=[dict(who=f'd{j}',at=.2+.25*j,strike=f'h{j}') for j in range(4)]+[dict(who=f'h{j}',at=.8+.25*j,stand=7) for j in range(4)],light=RD('d1',.8),shake=.5),
  sh('she:2',at('q',4.2,176,.2,48,(0,0,1.7)),dict(distance=3.2),[Q(TMX,TMY,180,TMZ)],TEM,light=[lamp('q',(2.4,2.,3.4),(1.8,1.2,2.6),9.)],tt='SHE FIXED HER HAIR',ts=100,tc=PU,te=1.8),
  sh('and:2',at('q',8.,184,1.,54,(0,0,1.3)),dict(distance=10.5),[Q(TMX,TMY,180,TMZ)],TEM,light=[lamp('q',(2.4,2.,3.4),(1.8,1.2,2.6),9.)]))
a=line(r,T,'q6',.5, sh(0,at("q's head",3.,150,.05,46,(0,0,-.05)),dict(distance=2.4),[Q(TMX,TMY,180,TMZ)],{**TEM,'exposure':1.2},tt='HE NEVER CAME',ts=116),
  sh('the',spot(7650,-2600,470,110,180,24.,58),dict(distance=70.,height=12),scene=LAK,shake=1.3,snd=('boom',0)),
  sh('and',spot(3500,-5050,90,36,300,5.,58),dict(distance=30),scene={**RUI,'minute':1180},shake=1.5),
  sh('this',spot(3560,-5000,60,120,120,24.,58),dict(distance=100),scene={**RUI,'minute':1140}),
  sh('look',spot(-14640,-20,14,160,140,40,56),dict(distance=140),scene={**OUT,'exposure':1.2,'minute':720}))
m0=r.word('q6','look',a)-.05
a7=line(r,T,'q7',.7, sh(0,spot(-14640,-20,14,160,140,40,56),dict(distance=140),scene={**OUT,'exposure':1.2,'minute':720}))
m1_=(m0+a7)/2+.2
r.add('picture',at=m0,until=m1_,file='../props/map/World.png',x=.5,y=.40,width=1.); r.add('picture',at=m1_,until=r.t-.05,file='../props/map/World2.png',x=.5,y=.40,width=1.)
T(r.word('q7','center',a7),r.t-.1,'THE CENTER OF THE WORLD',84.,.09)
line(r,T,'q8',.5, sh(0,spot(-14640,-20,8,170,140,14.,58),dict(distance=130,height=4.),scene={**OUT,'exposure':1.2,'minute':720},shake=.6),
  sh('and',at('q',8.,0,2.6,54,(0,0,1.4)),dict(distance=6.4,height=1.),[Q(FX,FY,0,FZ)],FALLS),
  sh('and:2',at('q',5.,20,.2,50,(0,0,1.6)),dict(distance=4.),[Q(FX,FY,0,FZ)],{**FALLS,'exposure':.75}),
  sh('somebody',EYE,dict(distance=40),scene=EY,tt='AN OFFER',ts=140,tc=PU,tw='offer',shake=.3,snd=('bell',-3)))
line(r,T,'q9',.6, sh(0,at("q's head",2.2,4,.03,44,(0,0,-.05)),dict(distance=1.8),[Q(FX,FY,0,FZ)],{**FALLS,'exposure':.9},tt='"YOU CAN LIVE"',ts=120,tc=PU),
  sh('you:2',at('s2',6.,0,.4,52,(0,0,1.7)),dict(distance=4.6),[NG(2,FX,FY,0,FZ)],FALLS,act=[em('s2',.6,15)],tt='A LITTLE DIFFERENT',ts=100,tc=BL,tw='little'))
ME=g1('Me','Maren',C5,RX_+3.,RY_,180,without=[0])
line(r,T,'q10',.55, sh(0,at('Me',9.,90,.9,54,(-1.7,0,1.3)),dict(distance=7.8),[ME,NG(0,RX_,RY_,0)],RUI,act=[dict(who='Me',at=.3,strike='s0'),dict(who='s0',at=.9,strike='Me'),dict(who='Me',at=1.9,strike='s0'),dict(who='s0',at=2.5,stand=7)],shake=.35),
  sh('they',at("s2's head",3.,300,.05,48,(0,0,-.1)),dict(distance=2.4),[NG(2,RX_,RY_,300)],RUI,tt='NOT MONSTERS',ts=120,tw='monsters'),
  sh('they:2',at('q',8.,180,.8,54,(0,0,1.4)),dict(distance=6.6),[Q(TMX,TMY,180,TMZ)]+[HB(j,TMX+1.8,TMY+(-3.4,-1.7,1.7,3.4)[j],180,TMZ) for j in range(4)],TEM,light=[lamp('q',(2.6,2.2,2.4),(2.4,0,2.8),12.)],tt='THE RICHEST',ts=130,tw='richest'))
line(r,T,'q11',.4, sh(0,spot(-3000,-9000,3,50,0,4.,58),dict(height=-3.,distance=44),scene={**RUI,'minute':1200}),
  sh('she',at('s4',7.,0,.4,54,(0,0,1.8)),dict(distance=5.),[NG(4,FX,FY,0,FZ)],{**FALLS,'exposure':.8},light=[lamp('s4',(2.4,1.2,3.4),(2.,1.,2.6),9.)]),
  sh('and:2',at("s4's head",3.4,4,.02,46,(0,0,-.1)),dict(distance=2.),[NG(4,FX,FY,0,FZ)],{**FALLS,'exposure':.8},light=[lamp('s4',(2.4,1.2,3.4),(2.,1.,2.6),9.)],tt='PERFECT',ts=150,tc=PU,tw='perfect',snd=('bell',-4)),end=lambda r: r.t+1.6)
music(r,0,20,'qa',-11,.1,1.); music(r,20,16,'qb',-10); music(r,36,18,'qc',-12); music(r,54,14,'qd',-9); music(r,68,r.end-68,'qa',-10,.6,1.6)
r.write()
