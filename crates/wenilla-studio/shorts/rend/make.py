import sys; sys.path.insert(0,'.')
from deep import *
r=begin('rend'); T=titles(r)
mus(ra=r'Musical Moments\haunted\haunted02',rb=r'Musical Moments\battle\battle06',rc=r'ZoneMusic\Volcanic\DayVolcanic01',rd=r'CityMusic\Orgrimmar\orgrimmar02-zone')
fx(bell=r'Doodad\BellTollAlliance',boom=r'Doodad\BellTollAlliance')
YE='FFD100'; BL='60C0FF'; RE='FF5040'; GR='60FF80'; WH='FFFFFF'; PU='C080FF'
NN_={**TK('bwl','throne'),'exposure':1.7,'hide':['Pippa','Lens']}; NE_={**NN_,'hide':['Pippa','Lens','Lord Victor Nefarius']}
OX,OY,OZ,OA=1922.,-4133.,44.,280; OG={**HOLD,'exposure':1.5,'minute':720}
NX_,NY_,NZ_=-7576.,-1253.5,477.
PORT=lambda d,a=0,h=6: spot(-11900,-3208,8,d,a,h,55)
EVB=dict(minute=1150,exposure=1.5); NIB=dict(minute=1220,exposure=1.8)
RD=lambda x,y,yaw,z=None,n='R': m1(n,9778,x,y,yaw,1.) if z is None else m1(n,9778,x,y,yaw,1.,z)
BH=lambda x,y,yaw: m1('H',4515,x,y,yaw,1.12); DO=lambda x,y,yaw: m1('O',11803,x,y,yaw,1.)
TH=lambda x,y,yaw,z=0: g1('T','Thrall',P10,x,y,yaw,z)
DK_=lambda j,x,y,yaw: m1(f'k{j}',(9668,4515,9668)[j%3],x,y,yaw,1.)
MIX=lambda j,x,y,yaw: m1(f'k{j}',(9668,415,TROLL[j%2])[j%3],x,y,yaw,1.)
TROLL=(4532,4001)
SPIRE=spot(BX,BY,137,14,94,.8,46)
r.t=.2
line(r,T,'e0',.5, sh(0,at('T',8.,32,.3,54,(0,0,1.8)),dict(distance=6.),[TH(DX,DY,30)]+ranks(6,*pt(DX,DY,30,-3.4,0),30,orc),DRA(),tt='TWO WARCHIEFS',ts=122,tw='two'),
  sh('and',at('R',7.,92,.2,54,(0,0,1.8)),dict(distance=5.2),[RD(BX,BY,90)]+ranks(6,*pt(BX,BY,90,-3.4,0),90,DK_),BUR(**EVB),act=[em('R',.5,15)],tt='"THE REAL ONE"',ts=122,tc=RE,tw='real'))
line(r,T,'e1',.55, sh(0,at("R's head",3.,94,.02,46,(0,0,-.05)),dict(distance=2.3),[RD(BX,BY,90)],BUR(**EVB),tt='REND BLACKHAND',ts=116,tc=RE,tw='blackhand',snd=('bell',-3)),
  sh('he',SPIRE,dict(distance=9.),scene=BUR(),tt='AT THE TOP',ts=140,tw='top'))
line(r,T,'e2',.5, sh(0,at('H',6.4,34,.0,52,(0,0,2.)),dict(distance=5.),[BH(DX,DY,30)],DRA(minute=1150,exposure=1.8),tt='THE FIRST WARCHIEF',ts=108,tw='first'),
  sh('he',PORT(70,0,4),dict(distance=48),scene=OUT,shake=.6,tt='THE DARK PORTAL',ts=116,tc=BL,tw='dark'))
KB=[BH(*pt(DX,DY,30,0,1.3),30),DO(*pt(DX,DY,30,0,-1.3),30)]
line(r,T,'e3',.5, sh(0,fr('O',30,8.4,0,.4,54,1.8,ls=1.3),dict(distance=7.),KB,DRA(minute=1150,exposure=1.8),tt='HIS OWN SECOND',ts=118,tw='second'),
  sh('killed~-.35',at('H',7.4,120,1.2,55,(0,0,1.2)),dict(distance=6.),[BH(*pt(DX,DY,30,-1.2,0),30),DO(*pt(DX,DY,30,1.2,0),210)],DRA(minute=1150,exposure=1.8),act=[dict(who='O',at=0.,strike='H'),dict(who='H',at=.5,stand=7)],shake=.6,tt='KILLED HIM',ts=130,tc=RE,snd=('boom',-1)),
  sh('orgrim',at('O',5.,34,.0,50,(0,0,1.8)),dict(distance=3.9),[DO(DX,DY,30)],DRA(),tt='DOOMHAMMER',ts=140))
line(r,T,'e4',.5, sh(0,fr('O',30,8.6,90,.5,54,1.7,lf=1.3),dict(distance=7.2),[DO(*pt(DX,DY,30,-1.3,0),30),TH(*pt(DX,DY,30,1.3,0),210)],DRA(minute=1150,exposure=1.8),act=[em('O',.2,1)],tt='THEN THRALL',ts=136,tc=GR,tw='thrall'),
  sh('so',at('R',5.,94,.1,50,(0,0,1.8)),dict(distance=3.9),[RD(BX,BY,90)],BUR(**EVB),act=[em('R',.6,25)],tt='"THIEF"',ts=160,tc=RE,tw='thief'))
line(r,T,'e5',.5, sh(0,at('p1',9.,92,.8,55,(0,0,1.4)),dict(distance=7.),ranks(8,-575.,-1475.,90,lambda j,x,y,yaw:m1(f'p{j}',1139,x,y,yaw)),{**OUT,'exposure':1.15,'minute':720},act=[em(f'p{j}',.2+.1*j,18) for j in range(0,8,3)],tt='THE CAMPS',ts=146,tw='camps'),
  sh('rend',at('R',6.,94,.1,52,(0,0,1.8)),dict(distance=4.8),[RD(BX,BY,90)],BUR(**NIB),light=WRM('R',.8),act=[em('R',.3,274)],tt='NOT HIM',ts=150,tc=RE,tw='not'),
  sh('he',SPIRE,dict(distance=9.),scene=BUR(**EVB),tt='HE HID',ts=150,tw='hid'),
  sh('and:3',at('k1',11.,92,1.2,57,(0,0,1.8)),dict(distance=8.6),ranks(12,BX,BY,90,DK_),BUR(**NIB),light=WRM('k1',.7),act=[em(f'k{j}',.3+.05*j,15) for j in range(12)],tt='HIS OWN HORDE',ts=126,tc=RE,tw='horde'))
line(r,T,'e6',.5, sh(0,at('k1',10.,92,1.,56,(0,0,1.8)),dict(distance=8.2),ranks(8,BX,BY,90,lambda j,x,y,yaw:m1(f'k{j}',TROLL[j%2],x,y,yaw)),BUR(**EVB),tt='TROLLS',ts=150,tc=BL,tw='trolls'),
  sh('and',at('k1',12.,92,1.2,56,(0,0,2.2)),dict(distance=9.8),ranks(5,BX,BY,90,lambda j,x,y,yaw:m1(f'k{j}',(415,1051)[j%2],x,y,yaw),row=3,sp=2.8),BUR(**EVB),act=[em('k1',.1,15)],tt='OGRES',ts=150,tw='ogres'),
  sh('and:2',at('k1',6.,92,.1,52,(0,0,1.8)),dict(distance=4.8),ranks(6,BX,BY,90,lambda j,x,y,yaw:m1(f'k{j}',9668,x,y,yaw)),BUR(**EVB),tt='THE OLD RED ARMOR',ts=108,tc=RE,tw='red'))
line(r,T,'e7',.5, sh(0,at('R',8.,94,.4,54,(0,0,1.8)),dict(distance=6.),[RD(BX,BY,90)]+ranks(8,*pt(BX,BY,90,-3.4,0),90,DK_),BUR(minute=720),act=[em('R',.2,15)],shake=.3,tt='NEVER GAVE UP',ts=126,tw='gave'),
  sh('he:3',at("T's head",3.2,30,.02,46,(0,0,-.05)),dict(distance=2.5),[TH(DX,DY,30)],DRA(),tt='"SOFT"',ts=160,tc=GR,tw='soft'))
line(r,T,'e8',.5, sh(0,at('k2',13.,96,4.4,56,(0,0,.6)),dict(distance=11.),ranks(8,BX,BY,90,DK_),{**BUR(**EVB),'from':6.},act=[dict(who=f'k{j}',at=-3.,stand=7) for j in range(8)],tt='BUT HE WAS LOSING',ts=108,tw='losing'),
  sh('and',spot(-7588,-1262,485,30,35,4.,56),dict(distance=20.),scene=NN_,tt='UPSTAIRS',ts=150,tc=PU,tw='upstairs'))
line(r,T,'e9',.5, sh(0,spot(-7588,-1262,484.5,9.,30,.2,48),dict(distance=6.6),scene=NN_,tt='NEFARIAN',ts=150,tc=PU,tw='nefarian'),
  sh('a',at('N',36.,34,2.,56,(0,0,8.)),dict(distance=28.),[m1('N',11380,DX,DY,30)],DRA(minute=1260,exposure=1.9),light=[lamp('N',(4.,1.4,3.),(5.,3.,6.),24.)],shake=.8,tt='A BLACK DRAGON',ts=120,tc=RE,tw='black'),
  sh('he',at('k1',9.,92,.8,55,(0,0,1.8)),dict(distance=7.2),ranks(6,BX,BY,90,lambda j,x,y,yaw:m1(f'k{j}',(4877,9584)[j%2] if 0 else 9668,x,y,yaw)),BUR(**NIB),light=WRM('k1',.8),tt='SOLDIERS',ts=146,tw='soldiers'),
  sh('he:2',at('G',17.,60,1.4,56,(0,0,3.)),dict(distance=13.6),[m1('G',9806,BX,BY,90),RD(*pt(BX,BY,90,2.,4.),90)],BUR(**EVB),act=[em('G',.4,15)],tt='AND A DRAGON',ts=126,tc=RE,tw='dragon:2'))
RN=[RD(NX_,NY_,35,NZ_)]
line(r,T,'e10',.5, sh(0,at('R',7.,215,1.6,54,(0,0,1.8)),dict(distance=9.),RN,NN_,tt='THE REAL WARCHIEF',ts=106,tw='real') if 0 else sh(0,at('R',6.,94,.1,52,(0,0,1.8)),dict(distance=4.6),[RD(BX,BY,90)],BUR(**NIB),light=WRM('R',.8),tt='THE REAL WARCHIEF?',ts=104,tw='real'),
  sh('takes',spot(-7588,-1262,485,24,35,2.4,54),dict(distance=16.),scene=NN_,act=[],tt='TAKES ORDERS',ts=130,tc=PU,tw='orders'))
ME=g1('Me','Garona',P7,*pt(DX,DY,30,2.6,0),210)
line(r,T,'e11',.5, sh(0,fr('T',30,8.4,78,.5,54,1.6,lf=1.3),dict(distance=7.),[TH(DX,DY,30),ME],DRA(),act=[em('T',.3,25)],tt='SO THRALL SENDS YOU',ts=100,tc=GR,tw='sends'),
  sh('bring',at("T's head",3.1,30,.0,46,(0,0,-.05)),dict(distance=2.4),[TH(DX,DY,30)],DRA(),tt='"HIS HEAD"',ts=150,tc=RE,tw='head'))
FI=[RD(BX,BY,90)]+[g1('Me','Garona',P7,*pt(BX,BY,90,2.2,0),270)]
line(r,T,'e12',.5, sh(0,fr('R',90,8.4,80,.8,54,1.5,lf=1.1),dict(distance=6.8),FI,BUR(**EVB),act=[dict(who='Me',at=.0,strike='R'),dict(who='R',at=.5,stand=7)],shake=.6,tt='DONE',ts=170,tc=RE,snd=('boom',0)),
  sh('and:2',at('T',7.,34,.3,54,(0,0,1.8)),dict(distance=5.4),[TH(DX,DY,30)],DRA(),act=[em('T',.2,15)],shake=.3,tt='THRALL STANDS UP',ts=112,tc=GR,tw='stands'),
  sh('tells',at('o1',12.,32,1.4,57,(0,0,1.8)),dict(distance=9.6),ranks(12,DX,DY,30,orc),DRA(minute=1150,exposure=1.8),act=[em(f'o{j}',.05*j,4) for j in range(12)],tt='THE WHOLE CITY',ts=126,tw='whole'))
line(r,T,'e13',.55, sh(0,at('R',7.,120,2.8,54,(0,0,.4)),dict(distance=5.6),[RD(BX,BY,90)],{**BUR(**NIB),'from':6.},act=[dict(who='R',at=-3.,stand=7)],light=BLU('R',.5),tt='WRONG',ts=160,tw='wrong'),
  sh('but',at('R',5.4,94,.1,50,(0,0,1.8)),dict(distance=4.2),[RD(BX,BY,90)],BUR(**EVB)),
  sh('his',at('H',6.4,34,.0,52,(0,0,2.)),dict(distance=5.2),[BH(DX,DY,30)],DRA(minute=1150,exposure=1.8),tt='HIS FATHER WAS FIRST',ts=100,tc=YE,tw='father'))
line(r,T,'e14',.6, sh(0,SPIRE,dict(distance=9.),scene=BUR(**EVB),tt='TWO',ts=170,tw='two'),
  sh('now',at('T',8.,32,.6,56,(0,0,1.9)),dict(distance=14.,height=3.),[TH(DX,DY,30)]+ranks(12,*pt(DX,DY,30,-3.,0),30,orc),DRA(),tt='ONE',ts=190,tc=GR,tw='one'),end=lambda r:r.t+2.)
music(r,0,24,'ra',-10,.1,1.); music(r,24,30,'rc',-10); music(r,54,16,'rb',-13); music(r,70,r.end-70,'rd',-10,.6,2.)
r.write()
