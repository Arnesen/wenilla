import sys; sys.path.insert(0,'.')
from deep import *
r=begin('alterac'); T=titles(r)
mus(ca=r'Musical Moments\haunted\haunted02',cb=r'Musical Moments\battle\battle05',cc=r'Musical Moments\gloomy\gloomy01',cd=r'Musical Moments\gloomy\gloomy02')
fx(bell=r'Doodad\BellTollAlliance',boom=r'Doodad\BellTollAlliance')
YE='FFD100'; BL='60C0FF'; RE='FF5040'; GR='60FF80'; WH='FFFFFF'; PU='C080FF'
AL=lambda **k:{**OUT,'exposure':1.15,'minute':720,**k}; NI=dict(minute=1220,exposure=1.8); EV=dict(minute=1130,exposure=1.3)
GX_,GY_=629.,-405.    # the road inside the broken gate
GATE1=spot(629,-459,176,60,270,8,60); GATE2=spot(629,-459,176,60,90,8,60); TOWN=spot(600,-330,165,90,90,14,60); TOWN2=spot(585,-300,165,90,0,14,60)
K=lambda x,y,yaw,z=0: m1('K',3565,x,y,yaw,1.,z)
OG=lambda j,x,y,yaw: m1(f'g{j}',(1051,415,1122)[j%3],x,y,yaw)
foot=lambda j,x,y,yaw: m1(f'f{j}',(3257,2990)[j%2],x,y,yaw); knt=lambda j,x,y,yaw: m1(f'k{j}',(3278,5567)[j%2],x,y,yaw)
BAN=lambda j,x,y,yaw: m1(f'b{j}',(3621,3616,3627,3616,3621)[j%5],x,y,yaw)
P_=lambda x,y,yaw: m1('p',2969,x,y,yaw,1.)
r.t=.2
line(r,T,'c0',.5, sh(0,GATE1,dict(distance=44),scene=AL(),tt='SEVEN KINGDOMS',ts=122,tw='seven'),
  sh('and',TOWN2,dict(distance=72),scene=AL(**EV),tt='ONE WAS DELETED',ts=114,tc=RE,tw='deleted'),
  sh('by',at('f1',9.,92,.8,54,(0,0,1.7)),dict(distance=7.),ranks(9,GX_,GY_,90,foot),AL(),tt='BY THE OTHERS',ts=122,snd=('bell',-3)))
line(r,T,'c1',.5, sh(0,TOWN,dict(distance=72,angle=98),scene=AL(),tt='ALTERAC',ts=150,tc=BL,tw='alterac'),
  sh('it',at('K',6.,94,.2,52,(0,0,1.7)),dict(distance=4.6),[K(GX_,GY_,90)],AL(),tt='A KING',ts=160,tw='king'),
  sh('now',at('g1',12.,92,1.,56,(0,0,2.2)),dict(distance=9.),ranks(5,GX_,GY_,90,OG,row=3,sp=2.8),AL(),act=[em(f'g{j}',.2+.15*j,(11,15,1)[j%3]) for j in range(5)],tt='OGRES LIVE IN IT',ts=110,tc=GR,tw='ogres'))
OR=ranks(12,GX_,GY_,90,orc)
line(r,T,'c2',.5, sh(0,at('o1',12.,92,1.2,56,(0,0,1.8)),dict(distance=9.),ranks(10,BX,BY,90,orc),BUR(minute=1150),act=[em(f'o{j}',.1*j,15) for j in range(8)],tt='THE ORCS WERE WINNING',ts=92,tc=RE,tw='winning'),
  sh('and',GATE2,dict(distance=40),scene=AL(),tt='THE ONLY ROAD NORTH' if 0 else 'THE ROAD NORTH',ts=122,tw='north'))
line(r,T,'c3',.5, sh(0,at('K',5.,94,.1,50,(0,0,1.7)),dict(distance=4.),[K(GX_,GY_,90)],AL(**EV),tt='KING PERENOLDE',ts=116,tw='perenolde'),
  sh('orcs~-.35',at('o1',14.,92,1.6,58,(0,0,1.8)),dict(distance=11.),OR,AL(**EV)),
  sh('and',at('k1',9.,92,1.,56,(0,0,1.6)),dict(distance=8.),ranks(3,GX_,GY_,90,knt),AL(**EV),tt='HIS ARMY',ts=140,tw='army'),
  sh('and:2',at("K's head",2.7,94,.04,46,(0,0,-.05)),dict(distance=2.1),[K(GX_,GY_,90)],AL(**EV),tt='A DEAL',ts=160,tc=RE,tw='deal'))
MEET=[K(*pt(GX_,GY_,0,-1.4,0),0),orc(1,*pt(GX_,GY_,0,1.4,0),180)]
line(r,T,'c4',.5, sh(0,fr('K',0,8.6,90,.5,54,1.7,lf=1.4),dict(distance=7.4),MEET,AL(**NI),act=[em('K',.2,25)],tt='"WALK THROUGH"',ts=116,tw='walk'),
  sh('just',at('K',4.6,4,.0,48,(0,0,1.7)),dict(distance=3.6),MEET[:1],AL(**NI),act=[em('K',.2,20)],light=WRM('K',.6),tt="\"DON'T HURT US\"",ts=116,tw='hurt'))
OW=ranks(12,629.,-440.,90,orc)
line(r,T,'c5',.5, sh(0,at('o1',12.,96,2.4,58,(0,-.8,1.8)),dict(distance=10.),OW,AL(**NI),path=goes(OW,90,3.),tt='SO THEY DID',ts=140,tw='walked'),
  sh('and',at('o1',10.,268,2.,58,(0,0,1.8)),dict(distance=12.),ranks(12,GX_,GY_,90,orc),AL(**NI),path=goes(ranks(12,GX_,GY_,90,orc),90,3.),tt='BEHIND EVERYBODY',ts=112,tw='behind'),
  sh('and:2',at('o1',11.,94,1.,56,(0,0,1.8)),dict(distance=9.),ranks(9,BX,BY,90,orc),BUR(minute=1200),act=[em(f'o{j}',.1*j,15) for j in range(9)],shake=1.,light=[lamp('o1',(4.,1.4,.5),(1.6,1.,3.),12.)],tt='THE NORTH BURNED',ts=108,tc=RE,tw='burned',snd=('boom',0)))
FF=ranks(12,GX_,GY_-20,90,foot)
line(r,T,'c6',.5, sh(0,at('f1',10.,94,1.,56,(0,0,1.7)),dict(distance=8.),ranks(8,BX,BY,90,foot),BUR(minute=720),act=[em(f'f{j}',.1*j,4) for j in range(8)],tt='THE ALLIANCE WON',ts=108,tw='won'),
  sh('and:2',at('f1',8.,100,.6,54,(0,0,1.7)),dict(distance=6.6),ranks(6,BX,BY,90,foot),BUR(minute=1150)),
  sh('and:3',GATE1,dict(distance=36),scene=AL(**EV),tt='...ALTERAC',ts=140,tc=RE,tw='alterac'))
VA=ranks(6,*pt(GX_,GY_,0,-1.3,0),0,foot); VB=[dict(g,yaw=180) for g in ranks(6,*pt(GX_,GY_,0,1.3,0),0,lambda j,x,y,yaw:m1(f'k{j}',(3278,5567)[j%2] if 0 else 3278,x,y,yaw))]; VB=[m1(f'k{j}',3278,*pt(GX_,GY_,0,1.3+(j//3)*2.,(j%3-1)*2.),180) for j in range(6)]; VA=[foot(j,*pt(GX_,GY_,0,-1.3-(j//3)*2.,(j%3-1)*2.),0) for j in range(6)]
line(r,T,'c7',.5, sh(0,at('f1',12.,92,2.,58,(0,0,1.7)),dict(distance=9.6),ranks(12,GX_,GY_,90,foot),AL(),path=goes(ranks(12,GX_,GY_,90,foot),90,2.2),tt='THEY MARCHED IN',ts=112,tw='marched'),
  sh('humans',fr('f1',0,13.,90,2.2,58,1.4,lf=1.3),dict(distance=10.4),VA+VB,AL(),act=[dict(who=f'f{j}',at=.1*j,strike=f'k{j}') for j in range(3)]+[dict(who=f'k{j}',at=.2+.1*j,strike=f'f{j}') for j in range(3)],shake=.6,tt='HUMANS VS HUMANS',ts=104,tc=RE,tw='against'),
  sh('and',spot(629,-349,166,60,200,14,60),dict(distance=44),scene=AL(**EV),shake=.8,tt='THEY TOOK IT APART',ts=100,tc=RE,tw='apart',snd=('boom',-1)))
line(r,T,'c8',.5, sh(0,at('p',6.,94,.2,52,(0,0,1.7)),dict(distance=4.6),[P_(GX_,GY_,90)],AL(),act=[em('p',.4,2)],tt='A NICE YOUNG LORD',ts=104,tw='nice'),
  sh('he',at("p's head",2.7,94,.02,46,(0,0,-.05)),dict(distance=2.),[P_(GX_,GY_,90)],AL(**EV),tt='VERY POLITE',ts=140,tw='polite'),
  sh('he:2',at('N',34.,34,2.,56,(0,0,8.)),dict(distance=26.),[m1('N',12869,DX,DY,30,.6)],DRA(minute=1260,exposure=1.8),light=[lamp('N',(4.,1.4,.5),(5.,3.,6.),24.)],shake=1.,tt='ALSO A DRAGON',ts=124,tc=RE,tw='dragon',snd=('boom',0)))
BA=ranks(5,GX_,GY_,90,BAN,sp=2.)
line(r,T,'c9',.5, sh(0,at('p2',6.4,94,.3,54,(0,0,1.6)),dict(distance=5.2),[m1('p2',2970,GX_,GY_,90),m1('p3',3565,*pt(GX_,GY_,90,-.8,1.8),90),m1('p4',3344,*pt(GX_,GY_,90,-.8,-1.8),90)],AL(),act=[em('p2',.6,18),em('p4',.9,18)],tt='LOST EVERYTHING',ts=118,tw='lost'),
  sh('so',at('b1',9.,94,.8,54,(0,0,1.6)),dict(distance=7.),BA,AL(**NI),light=WRM('b1',1.),tt='STARTED TO STEAL',ts=112,tw='steal'),
  sh('you',at('b1',7.,84,.4,54,(0,0,1.7)),dict(distance=5.6),BA,AL(**NI),light=WRM('b1',1.),tt='THE SYNDICATE',ts=122,tc='FF9040',tw='syndicate'))
ME=lambda x,y,yaw: g1('Me','Maren',C5,x,y,yaw,without=[0])
line(r,T,'c10',.5, sh(0,fr('b1',30,8.,80,.5,54,1.5,lf=1.2),dict(distance=6.6),[BAN(1,*pt(2250.,-2550.,30,-1.,0),30),ME(*pt(2250.,-2550.,30,1.2,0),210)],GRV,act=[dict(who='Me',at=.2,strike='b1'),dict(who='b1',at=1.,stand=7)],shake=.3,tt='EVERY BANDIT',ts=136,tw='bandit'),
  sh('used',at('b1',5.6,70,2.6,54,(0,0,.3)),dict(distance=4.4),[BAN(1,2250.,-2550.,30)],{**GRV,'from':6.},act=[dict(who='b1',at=-3.,stand=7)],tt='USED TO BE SOMEBODY',ts=94,tc=BL))
DW=[m1(f'd{j}',(3558,4900,5575)[j%3],*pt(WX,WY,120,-1.2-(j//3)*2.,(j%3-1)*1.9),120) for j in range(6)]; OO=[orc(j,*pt(WX,WY,120,1.2+(j//3)*2.,(j%3-1)*1.9),300) for j in range(6)]
line(r,T,'c11',.5, sh(0,spot(402,-1012,118,76,140,14,60),dict(distance=64),scene=AL(exposure=1.4),tt='ALTERAC VALLEY',ts=116,tc=BL,tw='valley:2'),
  sh('dwarves',at('d1',11.,30,1.6,56,(0,0,1.4)),dict(distance=9.),DW+OO,SNW(minute=720),act=[dict(who=f'd{j}',at=.1*j,strike=f'o{j}') for j in range(3)]+[dict(who=f'o{j}',at=.2+.1*j,strike=f'd{j}') for j in range(3)],shake=.7,tt='ALL DAY LONG',ts=136,tw='all'),
  sh("and:2",at("K",6.4,30,.3,54,(0,0,1.6)),dict(distance=5.2),[K(WX,WY,30)],SNW(minute=720),act=[em('K',.5,274)],tt='NOBODY IS FROM ALTERAC',ts=88,tc=RE,tw='one'))
line(r,T,'c12',.6, sh(0,at("K's head",3.,94,.05,46,(0,0,-.05)),dict(distance=2.4),[K(GX_,GY_,90)],AL(**EV),tt='HIS CROWN',ts=140,tw='crown'),
  sh('they:2',TOWN2,dict(distance=70),scene=AL(**EV),tt='HIS CASTLE',ts=140,tw='castle'),
  sh('and',spot(402,-1012,118,62,138,14,60),dict(distance=76),scene=AL(exposure=1.4),tt='A BATTLEGROUND',ts=120,tc=YE,tw='battleground'),end=lambda r:r.t+2.)
music(r,0,17,'ca',-10,.1,1.); music(r,17,30,'cd',-10); music(r,47,10,'cb',-14); music(r,57,r.end-57,'cc',-10,.6,2.)
r.write()
