import sys; sys.path.insert(0,'.')
from deep import *
r=begin('old'); T=titles(r)
mus(oa=r'Musical Moments\haunted\haunted02',ob=r'Musical Moments\battle\battle06',oc=r'Musical Moments\gloomy\gloomy01',od=r'ZoneMusic\Naxxramas\NaxxramasFrostwyrm2')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
PU='C080FF'; RE='FF7030'
PIT=(838.,-831.); RX={**RAG,'exposure':1.05,'hide':['Majordomo Executus','Flamewaker Elite','Flamewaker Healer','Lens','Pippa']}
RG=lambda yaw=90,z=-231.: g1('R','Ragnaros',P8,*PIT,yaw,z,scale=.6)
r.t=.2
line(r,T,'o0',.5, sh(0,at('R',56.,90,2.,54,(0,0,15.)),dict(distance=46.),[RG()],RX,tt='RAGNAROS',ts=140,tc=RE),
  sh('he',at('R',36.,96,1.,48,(0,0,20.)),dict(distance=28.),[RG()],RX,act=[em('R',.2,15)],shake=.4,tt='A LIEUTENANT',ts=120,tc=RE,snd=('bell',-4)))
line(r,T,'o1',.45, sh(0,spot(5462,-3512,1660,300,178,20,58),dict(distance=250),scene=GRV),
  sh('five',EYE,dict(distance=44),scene=EY,tt='FIVE GODS',ts=136,tc=PU,tw='five'),
  sh('nobody',spot(-8579,1986,112,46,225,1,50),dict(distance=34),scene=EY))
E1=lambda i,sc=1.: m1('e',i,BX,BY,60,sc)
def el(w,i,name,d,lz,col,scene=None,x=BX,y=BY,light=()): return sh(w,at('e',d,60,.2,52,(0,0,lz)),dict(distance=d*.75),[m1('e',i,x,y,60,1.)],scene or BUR(),tt=name,ts=150,tc=col,light=list(light))
SLV=[EL(j,*pt(BX,BY,60,-3.4*(j//4),-6.+4.*(j%4)),60) for j in range(8)]
line(r,T,'o2',.45, sh(0,at('e1',15.,60,2.,56,(0,0,2.)),dict(distance=12.),SLV,BUR()),
  el('fire',12231,'FIRE',9.,1.8,RE), el('stone',12292,'STONE',9.,2.,'D0B080',QUEEN,28.,83.) if False else el('stone',12292,'STONE',10.,2.,'D0B080'),
  el('wind',8716,'WIND',11.,2.4,'A0D0FF'), el('water',5489,'WATER',9.,2.,'60C0FF'),
  sh('and:2',at('e1',17.,60,.6,56,(0,0,2.)),dict(distance=11.),SLV,BUR(),act=[em(f'e{j}',.1*j,15) for j in range(8)],shake=.3),
  sh('ragnaros',at('R',50.,88,2.,54,(0,0,15.)),dict(distance=42.),[RG()],RX,tt='ONE OF FOUR',ts=124,tc=RE,tw='one'))
TI=[TT(0,BX,BY,60,1.),TT(1,*pt(BX,BY,60,-1.,-4.4),60,1.),TT(2,*pt(BX,BY,60,-1.,4.4),60,1.)]
TS=lambda **k: SNW(minute=720,**k); TJ=lambda x=WX,y=WY,yaw=210: [TT(0,x,y,yaw,1.),TT(1,*pt(x,y,yaw,-1.4,-3.),yaw,1.),TT(2,*pt(x,y,yaw,-1.4,3.),yaw,1.)]
line(r,T,'o3',.45, sh(0,at('t0',22.,210,.2,54,(0,0,4.)),dict(distance=16.),TJ(),TS(),tt='THE TITANS',ts=130),
  sh('they',at("t0",12.,200,-.4,50,(0,0,5.)),dict(distance=9.),TJ()[:1],TS(),gaze=[look('t0'),look('t0',at=.6,turn=40.,tilt=-10.)]),
  sh('they:2',at('t0',17.,34,4.,56,(-6.,-3.4,2.6)),dict(distance=20.),TJ()+[EL(j,*pt(WX,WY,210,9.+2.*(j//4),-6.+4.*(j%4)),30) for j in range(8)],TS()))
WA=[TT(0,BX,BY,60,1.),TT(1,*pt(BX,BY,60,-1.,-5.),60,1.),TT(2,*pt(BX,BY,60,-1.,5.),60,1.)]; WE=[EL(j%3+1+4*(j//3),*pt(BX,BY,60,4.6+2.6*(j//4),-7.+4.4*(j%4)),240) for j in range(8)]
line(r,T,'o4',.5, sh(0,at('t0',26.,335,4.,56,(1.6,2.8,3.)),dict(distance=20.),WA+WE,BUR(),act=[dict(who='t0',at=.2,strike='e1'),dict(who='t1',at=.4,strike='e2'),dict(who='t2',at=.6,strike='e3')]+[dict(who=f'e{j}',at=.3+.1*j,strike='t0') for j in (1,2,3,5,6)],shake=.5,tt='WAR',ts=170,tc=RE),
  sh('the',at('t0',21.,60,1.,54,(0,0,3.6)),dict(distance=16.),WA+[EL(j%3+1+4*(j//3),*pt(BX,BY,60,3.+1.6*(j//4),-5.+3.4*(j%4)),240) for j in range(6)],BUR(),act=[fall(f'e{j}',-4.) for j in (1,2,3,5,6,7)]+[em('t0',.3,4)]),
  sh('but',spot(-8579,1986,112,36,225,1,50),dict(distance=46),scene=EY),
  sh('they:2',spot(-8579,1986,112,52,185,3,52),dict(angle=211),scene=EY,tt='IN CHAINS',ts=136,tc=PU,tw='chains'),
  sh('and',at('t0',19.,30,1.4,54,(0,0,3.6)),dict(distance=26.),TJ(yaw=210),TS(),path=goes(TJ(yaw=210),210,2.2),tt='AND LEFT',ts=130,tw='left'))
line(r,T,'o5',.7, sh(0,spot(WX,WY,672,60,200,6.,58),dict(distance=48),scene=SNW(minute=1300)),
  sh('they',EYE,dict(distance=50),scene=EY,tt='ASLEEP',ts=150,tc=PU,tw='asleep'),
  sh('and',spot(-8579,1986,112,42,221,0,48),dict(distance=30),scene=EY,shake=.3,tt='THEY TALK',ts=140,tc=PU,tw='talk'))
NE=m1('n',12869,BX,BY,60)
line(r,T,'o6',.45, sh(0,at('n',27.,72,1.,54,(0,0,5.4)),dict(distance=20.),[NE],BUR(),light=WRM('n',1.2,(8.,3.,9.),24.)),
  sh('you',at('n',15.,56,-.8,50,(3.4,5.8,6.6)),dict(distance=11.),[NE],BUR(minute=1200),light=RD('n',1.1,(10.,2.,8.),24.),shake=.4,tt='DEATHWING',ts=140,tc=RE,tw='deathwing',snd=('boom',-3)))
QU=lambda i=1681,n='q',z=FZ: m1(n,i,FX,FY,0,1.,z)
line(r,T,'o7',.45, sh(0,at('q',6.4,0,.8,52,(0,0,1.4)),dict(distance=4.8),[QU()],FALLS,tt='A DROWNING QUEEN',ts=100,tc='60C0FF'),
  sh('she',at('q',2.6,4,.1,44,(0,0,1.95)),dict(distance=2.),[QU()],FALLS,tt='YES',ts=170,tw='yes'),
  sh('now',at('s0',9.,0,.8,54,(0,0,1.6)),dict(distance=6.6),[m1(f's{j}',(4982,5028,11266)[j],FX-(j>0)*2.,FY+(0,-3.,3.)[j],0,1.,FZ) for j in range(3)],FALLS,act=[em('s0',.2,15)],tt='FINS',ts=160,tc='60C0FF',tw='fins'))
OG=[m1(f'h{j}',(4939,11793,2882,6048,2882)[j],*pt(-6660.,1905.,0,-1.6*(j//3),(0,-2.2,2.2,-1.2,1.4)[j]),0) for j in range(5)]
QJ=[m1(f'b{j}',(15340,15434,15434,15340,15434)[j],*pt(GX,GY,20,-4.*(j//3),(0,-5.,5.,-3.,3.4)[j]),20) for j in range(5)]
line(r,T,'o8',.45, sh(0,at('h0',9.,0,1.,54,(0,0,1.5)),dict(distance=6.6),OG,O2('camp',minute=1180,exposure=1.5),act=[em(f'h{j}',.3+.1*j,4) for j in range(5)],light=RD('h0',.8,(3.,0,3.),10.),tt="TWILIGHT'S HAMMER",ts=96,tc=PU,tw="twilight's"),
  sh('and',at('b0',17.,20,1.4,56,(0,0,3.)),dict(distance=12.),QJ,GAT(),act=[em('b0',.4,15)],shake=.3,tt='THE BUGS',ts=136,tw='bugs'))
MAD=m1('g',4939,WX,WY,210); 
line(r,T,'o9',.6, sh(0,at('g',5.2,210,.2,50,(0,0,1.7)),dict(distance=3.6),[MAD],SNW(minute=1240,exposure=1.6),act=[em('g',.2,11)],light=[lamp('g',(2.6,1.,3.6),(2.,1.,2.6),9.)]),
  sh('look',at('g',9.,212,12.,56,(0,0,.6)),dict(distance=5.,height=26.),[MAD],SNW(minute=1240,exposure=1.6),light=[lamp('g',(2.6,1.,3.6),(2.,1.,2.6),9.)],tt='LOOK DOWN',ts=140,tc=PU))
R40=[m1(f'm{j}',(15813,2522,10341,2460,10332)[j%5],-8579.-26.-1.8*(j//6),1986.-5.+2.*(j%6),0,1.,100.) for j in range(18)]
line(r,T,'o10',.5, sh(0,EYE,dict(distance=48),scene=EY),
  sh('he',spot(-8579,1986,112,40,223,0,48),dict(distance=30),scene=EY,tt="C'THUN",ts=160,tc=PU),
  sh('and',spot(-8579,1986,116,62,211,6,56),dict(distance=70,angle=190),scene=EY,tt='FORTY OF YOU',ts=124,tw='forty'))
line(r,T,'o11',.3, sh(0,spot(5462,-3512,1660,300,178,20,58),dict(distance=270),scene=SNW(minute=1200,exposure=1.4),tt='ONE',ts=170,tc=PU),
  sh('there',spot(-8579,1986,112,46,217,0,48),dict(distance=38),scene=EY,tt='OF FIVE',ts=160,tc=PU,shake=.5,snd=('bell',-2)),end=lambda r: r.t+1.6)
music(r,0,13,'oa',-10,.1,1.); music(r,13,24,'ob',-11); music(r,37,30,'oc',-9); music(r,67,r.end-67,'od',-9,.6,1.6)
r.write()
