import sys; sys.path.insert(0,'.')
from deep import *
r=begin('thrall'); T=titles(r)
mus(ta=r'Musical Moments\gloomy\gloomy02',tb=r'Musical Moments\haunted\haunted01',tc=r'Musical Moments\battle\battle05',td=r'CityMusic\Orgrimmar\orgrimmar02-zone')
fx(bell=r'Doodad\BellTollAlliance',boom=r'Doodad\BellTollAlliance')
YE='FFD100'; BL='60C0FF'; RE='FF5040'; GR='60FF80'; WH='FFFFFF'; PI='FFB0D0'
DU=lambda **k:{**OUT,'exposure':1.15,'minute':720,**k}; EV=dict(minute=1130,exposure=1.3); NI=dict(minute=1230,exposure=1.8)
CX,CY=-575.,-1475.   # the yard of the prison camp under Durnholde
KEEP=lambda a=180,d=130: spot(-450,-1440,95,d,a,30,60); CAMP=lambda a=60,d=90: spot(-580,-1500,58,d,a,22,60)

TH=lambda x,y,yaw,z=0: g1('T','Thrall',P10,x,y,yaw,z); YT=lambda x,y,yaw,s=1.: m1('Y',1139,x,y,yaw,s); BM=lambda x,y,yaw: m1('B',2899,x,y,yaw); TA=lambda x,y,yaw: m1('A',1295,x,y,yaw); DR=lambda x,y,yaw: m1('D',11894,x,y,yaw); OLD=lambda x,y,yaw: m1('O',11803,x,y,yaw)
foot=lambda j,x,y,yaw: m1(f'f{j}',(3257,2990)[j%2],x,y,yaw); peon=lambda j,x,y,yaw: m1(f'p{j}',1139,x,y,yaw,(1.,.94,1.05)[j%3]); FW=lambda j,x,y,yaw: m1(f'w{j}',(4602,1311,4259)[j%3],x,y,yaw)
r.t=.2
line(r,T,'d0',.5, sh(0,at('T',6.,32,.1,52,(0,0,1.8)),dict(distance=4.6),[TH(DX,DY,30)],DRA(),tt='THRALL',ts=170,tc=GR),
  sh('it',at("T's head",3.2,30,.04,46,(0,0,-.05)),dict(distance=2.6),[TH(DX,DY,30)],DRA(),tt='NOT A NAME',ts=136,tw='word'),
  sh('and',at('Y',6.,92,.4,52,(0,0,1.4)),dict(distance=4.6),[YT(CX,CY,90)],DU(**EV),tt='IT MEANS SLAVE',ts=120,tc=RE,tw='slave',snd=('bell',-3)))
line(r,T,'d1',.55, sh(0,at('T',5.,30,.1,50,(0,0,1.8)),dict(distance=3.8),[TH(WX,WY,210)] and [TH(DX,DY,30)],DRA(minute=1150,exposure=1.8),tt="GO'EL",ts=170,tc=BL,tw="go'el"),
  sh('and',at('T',9.,210,1.2,56,(0,0,1.8)),dict(distance=11.),[TH(WX,WY,30)],SNW(minute=720),tt='HE FOUND OUT LATE',ts=106,tw='found'))
PA=[m1('w0',4602,*pt(WX,WY,210,0,-1.),210),m1('w1',1322,*pt(WX,WY,210,0,1.),210),m1('g0',9564,*pt(WX,WY,210,-1.,2.8),210),m1('g1',9564,*pt(WX,WY,210,-1.,-2.8),210)]
line(r,T,'d2',.55, sh(0,at('w0',8.,212,.4,54,(0,0,1.5)),dict(distance=6.4),PA,SNW(minute=720),tt='THE FROSTWOLVES',ts=112,tc=BL,tw='frostwolf'),
  sh('somebody',at('w0',9.,250,3.,54,(0,0,.4)),dict(distance=7.4),PA[:2],SNW(minute=720,**{'from':6.}),act=[dict(who='w0',at=-3.,stand=7),dict(who='w1',at=-3.,stand=7)],tt='KILLED',ts=160,tc=RE,tw='killed',snd=('boom',-2)),
  sh('and',at('Y',5.,214,1.,50,(0,0,.5)),dict(distance=3.4),[YT(WX,WY,210,.42)],SNW(minute=720),act=[dict(who='Y',at=-3.,stand=1)],tt='LEFT IN THE SNOW',ts=112,tw='baby'))
line(r,T,'d3',.55, sh(0,fr('Y',210,7.6,-80,.8,55,1.2,lf=.95),dict(distance=6.4),[YT(WX,WY,210,.42),BM(*pt(WX,WY,210,1.8,0),30)],SNW(minute=720),act=[dict(who='Y',at=-3.,stand=1)],tt='A HUMAN',ts=150,tw='human'),
  sh('blackmoore~-.3',at('B',5.,92,.0,50,(0,0,1.7)),dict(distance=3.8),[BM(CX,CY,90)],DU(**EV),tt='BLACKMOORE',ts=136,tc=RE),
  sh('he',CAMP(60),dict(distance=74),scene=DU(),tt='PRISON CAMPS',ts=128,tw='camps'),
  sh('where',at('p1',9.,92,.8,55,(0,0,1.4)),dict(distance=7.),ranks(8,CX,CY,90,peon),DU(),act=[em(f'p{j}',.2+.1*j,18) for j in range(0,8,3)],tt='FULL OF ORCS',ts=128,tc=GR,tw='orcs'),
  sh('from',KEEP(180,150),dict(distance=126),scene=DU(**EV),tt='DURNHOLDE',ts=140,tw='durnholde'))
BY_=lambda s: [YT(*pt(CX,CY,0,-1.2,0),0,s),BM(*pt(CX,CY,0,1.2,0),180)]
line(r,T,'d4',.5, sh(0,at("B's head",3.,92,.0,46,(0,0,-.05)),dict(distance=2.3),[BM(CX,CY,90)],DU(**EV),tt='AN IDEA',ts=150,tw='idea'),
  sh('raise',at('Y',5.,92,.2,50,(0,0,.9)),dict(distance=3.8),[YT(CX,CY,90,.55)],DU(),tt='ONE ORC',ts=150,tc=GR,tw='one'),
  sh('teach',fr('Y',0,7.8,90,.4,54,1.4,lf=1.2),dict(distance=6.4),BY_(.7),DU(),act=[em('B',.1,1)],tt='TO READ',ts=150,tw='read'),
  sh('and:2',fr('Y',0,8.,90,.5,54,1.5,lf=1.2),dict(distance=6.8),BY_(.9),DU(),act=[dict(who='B',at=.1,strike='Y'),dict(who='Y',at=.8,strike='B')],tt='TO FIGHT',ts=150,tw='fight'),
  sh('and:3',at('B',5.,94,-.2,50,(0,0,1.7)),dict(distance=3.8),[BM(CX,CY,90)],DU(**EV),act=[em('B',.6,11)],tt='"WIN ME A CROWN"',ts=112,tc=RE,tw='win'))
line(r,T,'d5',.5, sh(0,at('Y',7.,92,.6,54,(0,0,1.4)),dict(distance=5.6),[YT(CX,CY,90)],DU(),act=[dict(who='Y',at=.2,strike='Y') if 0 else em('Y',.2,1)]),
  sh('and:2',spot(-598,-1521,55,34,30,6,58),dict(distance=22),scene=DU(**NI),tt='AND A CAGE',ts=136,tc=RE,tw='cage'),
  sh('and:3',at("Y's head",3.,92,.02,46,(0,0,-.05)),dict(distance=2.3),[YT(CX,CY,90)],DU(**NI),light=WRM('Y',.7),tt='"SLAVE"',ts=160,tc=RE,tw='thrall',snd=('bell',-3)))
YA=[YT(*pt(CX,CY,0,-1.1,0),0),TA(*pt(CX,CY,0,1.1,0),180)]
line(r,T,'d6',.5, sh(0,KEEP(120,120),dict(distance=100),scene=DU(**NI)),
  sh('one',at('A',5.4,94,.1,50,(0,0,1.5)),dict(distance=4.),[TA(CX,CY,90)],DU(**NI),light=WRM('A',.8),tt='TARETHA',ts=150,tc=PI,tw='taretha'),
  sh('she',fr('Y',0,7.6,90,.3,54,1.5,lf=1.1),dict(distance=6.2),YA,DU(**NI),light=WRM('A',.8),act=[em('A',.3,1)],tt='LETTERS IN HIS BOOKS',ts=98,tc=PI,tw='letters'))
line(r,T,'d7',.5, sh(0,fr('Y',0,8.,90,.6,54,1.5,lf=1.1),dict(distance=6.8),YA,DU(**NI),light=WRM('A',.7),act=[em('A',.4,25)],tt='ONE NIGHT',ts=140,tw='night'),
  sh('run~-.2',at('Y',8.,266,1.2,56,(0,0,1.4)),dict(distance=13.),[YT(CX,CY,90)],DU(**NI),path=lambda L:[dict(p,how='run') for p in goes([YT(CX,CY,90)],90,6.)(L)]))
line(r,T,'d8',.5, sh(0,at('Y',9.,32,.8,56,(0,0,1.4)),dict(distance=7.4),[YT(WX,WY,30)],SNW(minute=720),tt='BACK TO THE SNOW',ts=110,tc=BL,tw='snow'),
  sh('he:2',at('w1',10.,212,1.,56,(0,0,1.5)),dict(distance=8.),ranks(6,WX,WY,210,FW)+[m1('g0',9564,*pt(WX,WY,210,1.,3.4),210)],SNW(minute=720),act=[em(f'w{j}',.2+.1*j,3) for j in range(0,6,2)],tt='HIS OWN PEOPLE',ts=116,tw='own'),
  sh('and',at('D',5.4,214,.1,50,(0,0,1.8)),dict(distance=4.2),[DR(WX,WY,210)],SNW(minute=1180,exposure=1.5),act=[em('D',.3,1)],tt="DREK'THAR",ts=140,tc=BL,tw='blind'),
  sh('told',at("D's head",2.9,214,.0,46,(0,0,-.05)),dict(distance=2.3),[DR(WX,WY,210)],SNW(minute=1180,exposure=1.5),tt="\"GO'EL\"",ts=170,tc=GR,tw='name'))
line(r,T,'d9',.5, sh(0,at('Y',7.,214,.6,54,(0,0,1.6)),dict(distance=5.4),[YT(WX,WY,210)],SNW(minute=1210,exposure=1.8),act=[dict(who='Y',at=0.,cast=686,takes=3.5)],light=ICEL('Y',1.),tt='THE SPIRITS SPOKE',ts=106,tc=BL,tw='spirits'),
  sh('no',at('Y',6.,120,.2,54,(0,0,1.6)),dict(distance=7.4),[YT(WX,WY,210)],SNW(minute=1210,exposure=1.8),light=ICEL('Y',1.2),tt='A SHAMAN',ts=150,tc=GR,tw='years'))
GRA,GRB=2250.,-2550.
line(r,T,'d10',.5, sh(0,at('O',5.4,34,.1,50,(0,0,1.8)),dict(distance=4.2),[OLD(GRA,GRB,30)],GRV,tt='DOOMHAMMER',ts=136,tw='old'),
  sh('and',at('O',8.,60,2.,54,(0,0,.8)),dict(distance=6.4),[OLD(CX,CY,90)],DU(**EV),act=[dict(who='O',at=.7,stand=7)],shake=.4,tt='DIED FIGHTING',ts=124,tc=RE,tw='died',snd=('boom',-2)),
  sh('and:2',at('T',7.,34,.2,52,(0,0,1.7)),dict(distance=5.),[TH(DX,DY,30)],DRA(minute=1150,exposure=1.8),tt='HIS ARMOR',ts=140,tw='armor'),
  sh('he:2',at('T',4.6,24,.0,48,(0,0,1.8)),dict(distance=6.),[TH(DX,DY,30)],DRA(),tt='STILL WEARING IT',ts=112,tc=GR,tw='still'))
AR=ranks(11,CX,CY,90,orc)
line(r,T,'d11',.5, sh(0,at('o1',12.,92,1.4,57,(0,0,1.8)),dict(distance=9.4),AR,DU(**EV),path=goes(AR,90,1.6),tt='HE WENT BACK',ts=130,tw='back'),
  sh('and:2',at('T',5.,94,.0,50,(0,0,1.8)),dict(distance=3.9),[TH(CX,CY,90)]+ranks(4,*pt(CX,CY,90,-3.,0),90,orc),DU(**EV),act=[em('T',.4,25)],tt='"LET MY PEOPLE GO"',ts=106,tc=GR,tw='let'))
line(r,T,'d12',.55, sh(0,at('B',5.,92,.0,50,(0,0,1.7)),dict(distance=3.9),[BM(CX,CY,90)],DU(**NI),light=WRM('B',.7),tt='HE KNEW',ts=150,tc=RE,tw='found'),
  sh('and',at('A',6.,94,.2,52,(0,0,1.4)),dict(distance=8.6),[TA(CX,CY,90)],DU(**NI),light=BLU('A',.5),tt='TARETHA',ts=150,tc=PI,tw='she',snd=('bell',-2)),end=lambda r:r.t+.5)
line(r,T,'d13',.6, sh(0,at("T's head",3.2,94,.02,46,(0,0,-.05)),dict(distance=2.5),[TH(CX,CY,90)],DU(**NI),light=WRM('T',1.),shake=.4,tt='SO HE BROKE IT',ts=118,tc=RE,tw='broke',snd=('boom',0)),
  sh('every',spot(-450,-1440,95,120,240,30,58),dict(distance=100),scene=DU(**EV),shake=1.2,tt='EVERY WALL',ts=140,tw='wall'),
  sh('go',KEEP(180,140),dict(distance=112),scene=DU()),
  sh('it:2',spot(-410,-1416,110,60,180,10,58),dict(distance=48),scene=DU(),tt='STILL BROKEN',ts=130,tw='still'))
FREE=ranks(9,CX,CY,90,peon)
line(r,T,'d14',.55, sh(0,at('p1',10.,92,1.,56,(0,0,1.5)),dict(distance=8.),FREE,DU(),act=[em(f'p{j}',.1+.1*j,4) for j in range(9)],tt='FREE',ts=180,tc=GR,tw='free'),
  sh('and:2',at('T',7.,34,.4,54,(0,0,1.8)),dict(distance=5.6),[TH(DX,DY,30)]+ranks(6,*pt(DX,DY,30,-3.4,0),30,orc),DRA(),tt='ANY NAME',ts=146,tw='any'),
  sh('but',at("T's head",3.2,30,.02,46,(0,0,-.05)),dict(distance=2.4),[TH(DX,DY,30)],DRA(),tt='HE KEPT THRALL',ts=122,tc=GR,tw='kept'))
line(r,T,'d15',.6, sh(0,at('p1',9.,92,.8,55,(0,0,1.4)),dict(distance=8.),ranks(8,CX,CY,90,peon),DU(**EV)),
  sh('what',at('T',8.,34,.6,56,(0,0,1.9)),dict(distance=16.,height=3.4),[TH(DX,DY,30)]+ranks(12,*pt(DX,DY,30,-3.,0),30,orc),DRA(minute=1150,exposure=1.8),tt='SO NOBODY FORGETS',ts=112,tc=YE),end=lambda r:r.t+2.2)
music(r,0,26,'ta',-10,.1,1.); music(r,26,36,'tb',-10); music(r,62,20,'tc',-13); music(r,82,r.end-82,'td',-10,.6,2.2)
r.write()
