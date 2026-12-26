import sys; sys.path.insert(0,'.')
from deep import *
r=begin('av'); T=titles(r)
mus(aa=r'Musical Moments\mystery\mystery04-zone',ab=r'Musical Moments\battle\battle02',ac=r'Musical Moments\gloomy\gloomy02',ad=r'Musical Moments\Sacred\Sacred01')
fx(bell=r'Doodad\BellTollAlliance',boom=r'Doodad\BellTollAlliance')
YE='FFD100'; BL='60C0FF'; RE='FF5040'; GR='60FF80'; WH='FFFFFF'
DAY=lambda **k: SNW(minute=720,**k); AL=lambda **k:{**OUT,'exposure':1.15,'minute':720,**k}; NIG_=lambda **k: SNW(minute=1220,exposure=1.8,**k)
GX_,GY_=629.,-405.
VAL=lambda d=76: spot(402,-1012,118,d,140,14,60)
FW=lambda j,x,y,yaw: m1(f'w{j}',(4602,1311,4259)[j%3],x,y,yaw); DWS=(3558,4900,5575,3265)
SP=lambda j,x,y,yaw: m1(f'd{j}',DWS[j%4],x,y,yaw); WO=lambda n,x,y,yaw: m1(n,9564,x,y,yaw)
DR=lambda x,y,yaw: m1('D',11894,x,y,yaw); VA=lambda x,y,yaw: m1('V',5570,x,y,yaw); TRO=lambda j,x,y,yaw: m1(f't{j}',(4360,4532,4360)[j%3],x,y,yaw)
TH=lambda x,y,yaw,z=0: g1('T','Thrall',P10,x,y,yaw,z)
def war(n=6,x=WX,y=WY,a=120,row=3): return [SP(j,*pt(x,y,a,-1.2-(j//row)*2.,(j%row-1)*1.9),a) for j in range(n)]+[orc(j,*pt(x,y,a,1.2+(j//row)*2.,(j%row-1)*1.9),a+180) for j in range(n)]
HIT=lambda n=3,t=0.: [dict(who=f'd{j}',at=t+.1*j,strike=f'o{j}') for j in range(n)]+[dict(who=f'o{j}',at=t+.2+.1*j,strike=f'd{j}') for j in range(n)]
r.t=.2
line(r,T,'f0',.5, sh(0,fr('d1',120,12.5,-90,1.6,56,1.4,lf=1.2),dict(distance=9.),war(),DAY(),act=HIT()+HIT(3,1.6),shake=.6,tt='ALTERAC VALLEY',ts=116,tc=BL,tw='alterac'),
  sh('do',at('Me',5.4,34,.1,50,(0,0,1.7)),dict(distance=4.2),[g1('Me','Maren',C5,WX,WY,30,without=[0])],DAY(),act=[em('Me',.3,6)],tt='WHY?',ts=190,tw='why'))
line(r,T,'f1',.55, sh(0,at("w0's head",3.4,212,.0,46,(0,0,-.05)),dict(distance=2.7),[FW(0,WX,WY,210)],DAY()),
  sh('no',at("w0's head",2.6,212,.0,44,(0,0,-.05)),dict(distance=2.2),[FW(0,WX,WY,210)],DAY(),act=[em('w0',.0,274)],tt='"NO."',ts=200,tc=RE,snd=('bell',-2)),end=lambda r:r.t+.4)
RK=ranks(10,DX,DY,30,orc)
line(r,T,'f2',.5, sh(0,at('o1',12.,32,1.4,57,(0,0,1.8)),dict(distance=9.6),RK,DRA(minute=1150,exposure=1.8),tt='EVERY ORC',ts=140,tw='every'),
  sh('drink~-.2',at('M',22.,34,1.6,56,(0,0,5.4)),dict(distance=17.),[m1('M',12449,DX,DY,30)],DRA(minute=1260,exposure=1.8),light=[lamp('M',(1.2,3.,.8),(3.,1.,4.),14.)],shake=.5,tt='DEMON BLOOD',ts=130,tc=GR,tw='blood'),
  sh('and',at('w1',9.,32,.8,55,(0,0,1.6)),dict(distance=7.4),ranks(6,DX,DY,30,FW),DRA(minute=1150,exposure=1.8),act=[em(f'w{j}',.3+.05*j,274) for j in range(6)],tt='ONE CLAN SAID NO',ts=116,tc=RE,tw='no'),
  sh('the:2~-.05',at('w0',8.,212,.4,54,(0,0,1.6)),dict(distance=6.4),[FW(0,WX,WY,210),WO('g0',*pt(WX,WY,210,.4,2.4),210),WO('g1',*pt(WX,WY,210,.4,-2.4),210)],DAY(),tt='THE FROSTWOLVES',ts=114,tc=BL,tw='frostwolves'))
MW=ranks(7,WX,WY,30,FW)
line(r,T,'f3',.5, sh(0,at('w1',10.,210,1.6,56,(0,0,1.6)),dict(distance=12.),MW,NIG_(),path=goes(MW,30,1.8),tt='SENT AWAY',ts=146,tw='away'),
  sh('to',spot(629,-459,176,60,270,8,60),dict(distance=46),scene=AL(minute=1180,exposure=1.4),tt='THE COLDEST PLACE',ts=110,tc=BL,tw='coldest'),
  sh('this',VAL(),dict(distance=64),scene=AL(exposure=1.4),tt='THIS ONE',ts=150,tw='this'))
line(r,T,'f4',.5, sh(0,at('w0',8.,34,.4,54,(0,0,1.4)),dict(distance=6.6),[FW(0,WX,WY,30),FW(1,*pt(WX,WY,30,.3,1.9),30),FW(2,*pt(WX,WY,30,.3,-1.9),30)],DAY(),act=[em('w0',.2,11),em('w1',.5,4)],tt='THEY LIKED IT',ts=128,tc=GR,tw='liked'),
  sh('they:2',at('g0',6.,34,.2,52,(0,0,.9)),dict(distance=4.8),[WO('g0',WX,WY,30),WO('g1',*pt(WX,WY,30,-.8,1.7),30),WO('g2',*pt(WX,WY,30,-.8,-1.7),30)],DAY(),tt='WOLVES',ts=150,tw='wolves'),
  sh('and:2',at('w0',5.6,214,.1,50,(0,0,1.7)),dict(distance=4.4),[FW(0,WX,WY,210)],DAY(),act=[dict(who='w0',at=-3.,stand=1)] and [em('w0',.4,1)],tt='NOBODY TO TELL THEM',ts=104,tw='nobody'))
MD=ranks(8,GX_,GY_,90,SP,sp=1.7)
line(r,T,'f5',.55, sh(0,at('d1',9.,92,.6,55,(0,0,1.2)),dict(distance=7.4),MD,AL(),path=goes(MD,90,1.8),tt='THE DWARVES CAME',ts=112,tw='dwarves'),
  sh('they',at('d1',5.,94,-.2,50,(0,0,1.2)),dict(distance=3.9),MD[:4],AL(),act=[em('d1',.3,1)],tt='OLD STONES',ts=146,tc=YE,tw='old'),
  sh('dwarves:2',at("d2's head",2.7,94,.0,46,(0,0,-.05)),dict(distance=2.1),[MD[2]],AL(),act=[em('d2',.5,11)],tt='ALWAYS',ts=160,tc=YE,tw='always'))
line(r,T,'f6',.55, sh(0,at('w0',8.,214,.5,54,(0,0,1.4)),dict(distance=6.2),[FW(0,WX,WY,210),WO('g0',*pt(WX,WY,210,.4,2.2),210)],DAY(),act=[dict(who='w0',at=-3.,stand=1)],tt="UNDER SOMEBODY'S HOUSE",ts=90,tc=RE,tw='under'))
FACE=[SP(1,*pt(WX,WY,120,-1.2,0),120),FW(0,*pt(WX,WY,120,1.2,0),300)]
line(r,T,'f7',.5, sh(0,fr('d1',120,7.6,-90,.4,54,1.4,lf=1.2),dict(distance=6.4),FACE,DAY(),act=[em('w0',.2,20)],tt='"PLEASE LEAVE"',ts=120,tc=BL,tw='please'),
  sh('and',at("d1's head",2.6,122,.0,46,(0,0,-.05)),dict(distance=2.1),[SP(1,WX,WY,120)],DAY(),act=[em('d1',.3,274)],tt='"NO."',ts=200,tc=RE,tw='no'),
  sh('and:2',fr('d1',120,9.,-90,.6,54,1.4,lf=1.2),dict(distance=10.6),FACE,DAY()),
  sh('that:2',fr('d1',120,12.5,-90,1.6,56,1.4,lf=1.2),dict(distance=9.6),war(9),DAY(),act=HIT(),shake=.7,tt='THE WHOLE WAR',ts=130,tc=RE,tw='whole',snd=('boom',-1)))
line(r,T,'f8',.55, sh(0,at('d1',10.,30,1.,56,(0,0,1.2)),dict(distance=8.2),ranks(12,WX,WY,30,SP,sp=1.6),DAY(),act=[em(f'd{j}',.1*j,15) for j in range(12)],tt='40',ts=220,tc=BL,ty=.09),
  sh('forty:2',at('o1',11.,212,1.2,56,(0,0,1.7)),dict(distance=9.),ranks(12,WX,WY,210,orc),DAY(),act=[em(f'o{j}',.05*j,15) for j in range(12)],tt='40',ts=220,tc=RE),
  sh('in',fr('d1',120,12.5,-90,1.6,56,1.4,lf=1.2),dict(distance=9.),war(),NIG_(),act=HIT()+HIT(3,1.6),light=WRM('d1',.8),tt='UNTIL THE MORNING',ts=112,tw='morning'))
line(r,T,'f9',.55, sh(0,VAL(70),dict(distance=58),scene=AL(minute=1150,exposure=1.5)),
  sh('there',at('D',7.,214,.2,53,(0,0,1.7)),dict(distance=5.2),[DR(WX,WY,210)],DAY(),tt='AN OLD MAN',ts=140,tw='old'),
  sh('he',at("D's head",3.,212,.0,46,(0,0,-.05)),dict(distance=2.4),[DR(WX,WY,210)],DAY(),tt='BLIND',ts=170,tw='blind'),
  sh('his',at('D',5.,214,.1,50,(0,0,1.8)),dict(distance=4.),[DR(WX,WY,210)],NIG_(),light=ICEL('D',.7),tt="DREK'THAR",ts=140,tc=BL))
SH_=[DR(*pt(WX,WY,120,-1.5,0),120)]
line(r,T,'f10',.5, sh(0,at('D',6.,214,.3,52,(0,0,1.8)),dict(distance=4.8),[DR(WX,WY,210)],NIG_(),act=[dict(who='D',at=0.,cast=686,takes=3.)],light=ICEL('D',1.),tt='HE RAISED THE SHAMANS',ts=94,tc=BL,tw='shamans'),
  sh('he:2',fr('D',120,8.6,-90,.5,54,1.6,lf=1.4),dict(distance=7.2),SH_+[TH(*pt(WX,WY,120,1.5,0),300)],DAY(),act=[em('D',.2,1)],tt='EVEN THRALL',ts=136,tc=GR,tw='thrall'),
  sh('and',at('D',7.,240,2.6,54,(0,0,.4)),dict(distance=5.8),[DR(WX,WY,210)],{**DAY(),'from':6.},act=[dict(who='D',at=-3.,stand=7)],tt='1,000 TIMES',ts=140,tc=RE,tw='thousand',snd=('bell',-2)))
line(r,T,'f11',.55, sh(0,at('V',5.,94,.0,50,(0,0,1.2)),dict(distance=4.),[VA(GX_,GY_,90)],AL(),tt='VANNDAR STORMPIKE',ts=104,tc=YE,tw='dwarf'),
  sh('who',at('V',7.,94,.4,54,(0,0,1.1)),dict(distance=5.8),[VA(GX_,GY_,90)],AL(),act=[em('V',.3,18)],tt='HE ONLY WANTED TO DIG',ts=94,tw='only'))
line(r,T,'f12',.55, sh(0,at('t1',10.,212,1.,56,(0,0,1.7)),dict(distance=8.),ranks(6,WX,WY,210,TRO),DAY(minute=1160) if 0 else SNW(),tt='AND TROLLS',ts=140,tc=GR,tw='trolls'),
  sh('and:2',at("t0's head",3.,212,.0,46,(0,0,-.05)),dict(distance=2.4),[TRO(0,WX,WY,210)],SNW(),act=[em('t0',.5,6)],tt='NOBODY ASKED',ts=134,tw='asked'))
line(r,T,'f13',.55, sh(0,fr('d1',120,8.,-90,.4,54,1.4,lf=1.2),dict(distance=9.6),FACE,DAY(),tt='NOBODY IS THE BAD GUY',ts=94,tw='bad'),
  sh('it',spot(600,-330,165,90,90,14,60),dict(distance=74,angle=97),scene=AL(minute=1130,exposure=1.3),tt='TWO NEIGHBOURS',ts=122,tc=YE,tw='two'))
RU=[g1('Me','Maren',C5,WX,WY,210,without=[0]),g1('Mb','Morgan',C5,*pt(WX,WY,210,-1.6,1.8),210,without=[0,14]),g1('Mc','Garona',P7,*pt(WX,WY,210,-1.6,-1.8),210)]
line(r,T,'f14',.6, sh(0,at('Me',9.,212,.8,56,(0,0,1.5)),dict(distance=8.),RU,DAY(),path=lambda L:[dict(p,how='run') for p in goes(RU,210,3.6)(L)],tt='RIDE PAST EVERYBODY',ts=106,tw='past'),
  sh('to',at("D's head",3.4,212,.02,46,(0,0,-.05)),dict(distance=2.8),[DR(WX,WY,210)],DAY(),tt='TO KILL HIM',ts=130,tc=RE,tw='kill'),
  sh('say',at('D',6.4,214,.3,53,(0,0,1.7)),dict(distance=9.),[DR(WX,WY,210)],DAY(),act=[em('D',.4,3)],tt='SAY SORRY FIRST',ts=120,tc=YE,tw='sorry'),end=lambda r:r.t+2.)
music(r,0,20,'aa',-10,.1,1.); music(r,20,22,'ad',-10); music(r,42,14,'ab',-13); music(r,56,r.end-56,'ac',-10,.6,2.)
r.write()
