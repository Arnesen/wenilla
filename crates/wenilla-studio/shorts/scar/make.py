import sys; sys.path.insert(0,'.')
from deep import *
r=begin('scar'); T=titles(r)
mus(sa=r'Musical Moments\Sacred\sacred02',sb=r'Musical Moments\haunted\haunted02',sc=r'Musical Moments\gloomy\gloomy01',sd=r'Musical Moments\battle\battle02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF5040'; GR='60FF80'
PL=FD(minute=720,exposure=1.25); TX,TY=2820.,-1480.; DUS=FD(minute=1140,exposure=1.6)
D=lambda x,y,yaw,z=0,n='d': m1(n,10545,x,y,yaw,1.,z)                # Dathrohan
B=lambda x,y,yaw,z=0,sc=1.5,n='b': m1(n,10691,x,y,yaw,sc,z)            # Balnazzar
SCA=lambda j,x,y,yaw: m1(f's{j}',(10341,2460,2522,10332,2603,2522)[j%6],x,y,yaw)
HALL=O2('scar',exposure=2.3,hide=['Pippa','Lens','Grand Crusader Dathrohan']); HX_,HY_,HZ_,HA=3416.,-3045.,137.,311
SF=[SCA(j,*pt(TX,TY,30,-1.6-2.*(j//4),(-3.,-1.,1.,3.)[j%4]+(.8 if j//4%2 else 0)),30) for j in range(8)]
r.t=.2
line(r,T,'s0',.45, sh(0,at('d',9.,30,.8,54,(0,0,1.5)),dict(distance=7.),[D(TX,TY,30)]+SF,PL,tt='THE SCARLET CRUSADE',ts=96,tc=RE),
  sh('for',fr('b',HA,10.,0,-.3,52,2.6),dict(distance=7.),[B(HX_,HY_,HA,HZ_)],HALL,light=RD('b',.9),tt='WORKS FOR A DEMON',ts=100,tc=RE,snd=('bell',-4)),
  sh('they',at('s1',5.4,30,.3,50,(0,1.2,1.6)),dict(distance=4.4),SF,PL,act=[em(f's{j}',.2*j,4) for j in range(4)],tt='NO IDEA',ts=140,tw='no'))
line(r,T,'s1',.45, sh(0,at('s1',7.,30,.6,52,(0,1.,1.5)),dict(distance=5.6),SF[:4],PL,tt='GOOD MEN',ts=140,tw='good'),
  sh('paladins',spot(1681,-2283,66,34,100,7,58),dict(distance=26.),scene=FD(minute=720,exposure=1.4)),
  sh('and',fr('d',30,6.4,0,.2,52,1.6),dict(distance=4.6),[D(TX,TY,30)],PL,light=WRM('d',.7),tt='DATHROHAN',ts=140,tw='dathrohan'),
  sh('everybody',at("d's head",2.4,34,.05,44,(0,0,-.05)),dict(distance=1.9),[D(TX,TY,30)],PL,light=WRM('d',.7)))
CX,CY,CZ=3550.,-3340.,135.
line(r,T,'s2',.5, sh(0,SG_SPOT if False else at('d',7.6,170,1.2,56,(1.4,0,1.5)),dict(distance=6.),[D(CX,CY,350,CZ)],{**ST,'exposure':2.1,'hide':SMOB+['Pippa','Lens']},path=go2(D(CX,CY,350,CZ),350,2.2),light=WRM('d',.8),tt='STRATHOLME',ts=130,tw='stratholme'),
  sh('to',at('d',7.,350,.9,54,(1.6,0,1.3)),dict(distance=5.6),[D(CX,CY,350,CZ)]+[g1(f'z{j}',('Marauding Skeleton','Diseased Ghoul')[j%2],(P9,P8)[j%2],CX+2.4+.4*(j%2),CY-1.8+1.8*j,170,CZ) for j in range(3)],{**ST,'exposure':2.1,'hide':SMOB+['Pippa','Lens']},act=[dict(who='d',at=.1,strike='z1'),dict(who='d',at=1.3,strike='z1')]+[dict(who=f'z{j}',at=.4+.4*j,strike='d') for j in range(3)],shake=.4,light=WRM('d',.8)),
  sh('and',fr('b',HA,14.,0,1.4,54,2.4),dict(distance=10.),[B(HX_,HY_,HA,HZ_)],HALL,light=RD('b',.45),shake=.3))
line(r,T,'s3',.45, sh(0,fr('b',HA,8.,0,-.4,50,3.4),dict(distance=6.),[B(HX_,HY_,HA,HZ_)],HALL,act=[em('b',.4,15)],light=RD('b',1.),tt='BALNAZZAR',ts=144,tc=RE,tw='balnazzar'),
  sh('and',fr('b',HA,10.,60,.6,54,2.,lf=1.6),dict(distance=8.),[B(HX_,HY_,HA,HZ_,1.2),{**m1('v',11658,*pt(HX_,HY_,HA,4.2,0),(HA+180)%360,1.3,HZ_)}],HALL,act=[dict(who='v',at=.4,strike='b')],light=RD('b',1.),shake=.4,tt='HIS OWN BROTHER',ts=110,tw='brother'))
UC={**OUT,'exposure':2.}; VX,VY,VZ=1288.,334.,-60.
line(r,T,'s4',.5, sh(0,at('v',9.,230,.6,54,(0,0,2.)),dict(distance=6.8),[m1('v',11658,VX,VY,230,1.,VZ),g1('S','Lady Sylvanas Windrunner',P7,*pt(VX,VY,230,.2,-2.6),230,VZ)],UC,light=GRN('v',.8,(3.,1.,4.),12.),tt='VARIMATHRAS',ts=130,tc=GR),
  sh('ask',at("v's head",3.4,236,-.05,46,(0,0,-.1)),dict(distance=2.6),[m1('v',11658,VX,VY,230,1.,VZ)],UC,act=[em('v',.5,274)],light=GRN('v',.8,(3.,1.,4.),12.)))
line(r,T,'s5',.5, sh(0,fr('b',HA,8.,20,.2,52,2.8),dict(distance=6.4),[B(HX_,HY_,HA,HZ_)],HALL,light=RD('b',.8)),
  sh('he',at('d',8.6,170,1.,54,(1.8,0,1.5)),dict(distance=7.),[D(CX,CY,350,CZ),B(CX+4.6,CY-.8,170,CZ,1.4)],{**ST,'exposure':2.1,'hide':SMOB+['Pippa','Lens']},act=[dict(who='b',at=.2,strike='d'),dict(who='d',at=.7,stand=7)],shake=.6,light=RD('d',.6),snd=('boom',-2)),
  sh('and',fr('d',HA,5.6,0,.1,50,1.6),dict(distance=4.),[D(HX_,HY_,HA,HZ_)],HALL,light=RD('d',.7),tt='LIKE A COAT',ts=126,tc=RE,tw='like'))
FR=[SCA(j,*pt(TX,TY,30,(3.2,4.4)[j%2]+.8*(j//4),(-3.,-1.4,1.4,3.)[j%4]),210) for j in range(8)]
line(r,T,'s6',.45, sh(0,at('d',8.6,214,1.4,56,(1.4,1.,1.5)),dict(distance=7.),[D(TX,TY,30)]+FR,DUS,path=lambda L:[go(D(TX,TY,30),30,.9*L/ L if False else 1.0,L)]),
  sh('they',at('s2',7.,214,.8,54,(0,0,1.5)),dict(distance=5.4),FR,DUS,act=[em(f's{j}',.08*j,4) for j in range(8)],light=WRM('s2',.8,(2.,0,3.),10.)),
  sh('and',fr('d',30,5.2,0,0.,50,1.7),dict(distance=3.9),[D(TX,TY,30)],DUS,light=RD('d',.5),tt='GRAND CRUSADER',ts=108,tc=RE,tw='grand'))
line(r,T,'s7',.45, sh(0,fr('d',30,10.4,8,2.,54,1.2),dict(distance=8.4),[D(TX,TY,30)]+FR[:4],DUS,act=[em('d',.2,1),em('d',2.2,274)],light=WRM('d',.6)),
  sh('he:2',at("d's head",2.4,30,.05,44,(0,0,-.05)),dict(distance=1.8),[D(TX,TY,30)],DUS,act=[em('d',.1,1)],light=RD('d',.6),tt='"YOU ARE RIGHT"',ts=110,tw='right'),
  sh('and',at('s1',5.6,210,.3,50,(0,0,1.5)),dict(distance=4.4),FR[:4],DUS,gaze=[look('s1'),look('s1',at=.8,turn=50.),look('s2'),look('s2',at=1.2,turn=-50.)],tt='SICK',ts=170,tc=GR,tw='sick'))
CMB=lambda who,*gs: dict(guest=list(gs))
V3=lambda i,n='k',f=P9,yaw=210: g1(n,i,f,*pt(TX,TY,30,2.6,0),yaw)
AT=[SCA(0,TX,TY,30),SCA(2,*pt(TX,TY,30,-.8,1.7),30),SCA(1,*pt(TX,TY,30,-.8,-1.7),30)]
CAMS=dict(d=8.); 
def vs(w,g,tt,tc='FFD100'): return sh(w,fr('s0',30,7.4,74,.9,54,1.2,lf=1.3),dict(distance=6.),AT+[g],DUS,act=[dict(who='s0',at=.05,strike='k'),dict(who='k',at=.6,stand=7)],shake=.5,tt=tt,ts=140,tc=tc)
line(r,T,'s8',.45, vs(0,m1('k',1795,*pt(TX,TY,30,2.4,0),210),'THE DWARVES'), vs('then',V3('Harold Raims'),'THE FARMERS'), vs('then:2',{**g1('k','Maren',C5,*pt(TX,TY,30,2.4,0),210,without=[0])},'YOU',RE))
ME=lambda x,y,yaw,z,n='Me',i='Maren': g1(n,i,C5,x,y,yaw,z,without=[0])
P5=[ME(*pt(HX_,HY_,HA,5.2,0),(HA+180)%360,HZ_)]
line(r,T,'s9',.45, sh(0,at('Me',5.4,HA,1.2,56,(-1.6,2.6,1.6)),dict(distance=4.4),[D(HX_,HY_,HA,HZ_)]+P5,HALL,light=RD('d',.5)),
  sh('you:2',fr('d',HA,7.4,80,.8,54,1.3,lf=1.4),dict(distance=6.),[D(HX_,HY_,HA,HZ_),ME(*pt(HX_,HY_,HA,2.6,0),(HA+180)%360,HZ_)],HALL,act=[dict(who='Me',at=.1,strike='d'),dict(who='d',at=.6,stand=8)],light=RD('d',.6),shake=.4),
  sh('and',at("d's head",2.4,HA+4,-.02,44,(0,0,-.05)),dict(distance=1.8),[D(HX_,HY_,HA,HZ_)],HALL,act=[em('d',.1,11)],light=RD('d',.9)),
  sh('and:2',fr('b',HA,12.,0,-.2,54,2.6),dict(distance=7.4),[B(HX_,HY_,HA,HZ_),ME(*pt(HX_,HY_,HA,3.4,1.4),(HA+180)%360,HZ_)],HALL,act=[em('b',.2,15)],light=RD('b',1.2),shake=.8,tt='THE COAT COMES OFF',ts=100,tc=RE,snd=('boom',0)))
line(r,T,'s10',.45, sh(0,at('Me',6.,30,.6,52,(0,0,1.4)),dict(distance=4.8),[g1('Me','Maren',C5,1450.,-3690.,30,without=[0])],FD(minute=720),path=lambda L:[go(g1('Me','Maren',C5,1450.,-3690.,30,without=[0]),30,2.2*L,L)],tt='THE HEAD',ts=140,tw='head'),
  sh('because',at('s1',6.,30,.4,52,(0,1.,1.5)),dict(distance=5.),SF[:4],PL,act=[em(f's{j}',.15*j,274) for j in range(4)]))
line(r,T,'s11',.4, sh(0,at('s1',9.,30,1.2,56,(0,0,1.4)),dict(distance=7.),SF,DUS,path=goes(SF,30,3.6),shake=.4),
  sh('looking',spot(2400,-3700,185,90,30,20,58),dict(distance=74.),scene=FD(minute=720,exposure=1.5)),
  sh('and',at('d',8.,214,1.2,56,(1.6,1.,1.5)),dict(distance=6.6),[D(TX,TY,30)]+FR,PL,act=[em('d',.2,25)]),
  sh('he',at("d's head",2.8,30,.05,44,(0,0,-.05)),dict(distance=1.8),[D(TX,TY,30)],DUS,light=RD('d',.9),tt='HIS ORDERS',ts=130,tc=RE,tw='orders'),end=lambda r: r.t+1.5)
music(r,0,16,'sa',-11,.1,1.); music(r,16,24,'sb',-10); music(r,40,22,'sc',-10); music(r,62,r.end-62,'sb',-9,.6,1.6)
lift(r,[HALL],1.35)
r.write()
