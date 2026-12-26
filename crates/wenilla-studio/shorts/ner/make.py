import sys; sys.path.insert(0,'.')
from deep import *
r=begin('ner'); T=titles(r)
mus(ea=r'ZoneMusic\Naxxramas\NaxxramasFrostwyrm2',eb=r'Musical Moments\gloomy\gloomy02',ec=r'Musical Moments\haunted\haunted01',ed=r'Musical Moments\battle\battle02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
IC='60C0FF'; RE='FF5040'; GR='60FF80'
N=lambda x,y,yaw,z=0: m1('n',11894,x,y,yaw,1.,z)              # Ner'zhul, played by Drek'Thar
WF=lambda x,y,yaw,n='f': m1(n,11865,x,y,yaw)                   # his wife
DE=lambda x,y,yaw,z=0,sc=1.5,n='d': m1(n,10691,x,y,yaw,sc,z)     # the demon
GU=lambda x,y,yaw: m1('u',6048,x,y,yaw)
DR=lambda j,x,y,yaw: m1(f's{j}',(4688,628,4688)[j%3],x,y,yaw)
LKN=lambda x,y,yaw,n='P',z=0: g1(n,'Dravek',P10,x,y,yaw,z,without=[],look=[3,0,5,5,0])
AR=lambda x,y,yaw,n='P': g1(n,'Belmar',P10,x,y,yaw,without=[0,14],look=[1,0,5,6,0])
DUSK=DRA(); DN=DRA(minute=1260,exposure=2.); FI=lambda w,b=1.: [lamp(w,(3.6*b,2.*b,.9*b),(1.8,1.2,1.4),8.)]
FL={**NFR,'exposure':.85,'hide':['Pippa','Lens','Sapphiron']}; QX,QY,QZ=3522.,-5237.,137.8
r.t=.2
line(r,T,'e0',.45, sh(0,fr('P',210,5.4,0,-.3,50,1.6),dict(distance=3.9),[LKN(WX,WY,210)],SNW(minute=1220,exposure=1.6),light=ICEL('P'),tt='THE LICH KING',ts=122,tc=IC,te=1.1),
  sh('an',fr('n',30,4.6,0,.1,50,1.7),dict(distance=3.4),[N(DX,DY,30)],DUSK,light=FI('n'),tt='WAS AN ORC',ts=130,snd=('bell',-4)))
line(r,T,'e1',.4, sh(0,at("P's head",2.6,214,.05,44,(0,0,-.05)),dict(distance=2.),[LKN(WX,WY,210)],SNW(minute=1220,exposure=1.6),light=ICEL('P'),tt='NOT HIM',ts=130,tc='FFFFFF',te=1.3),
  sh('the:2',spot(QX,QY,QZ+7,40,270,3.,58),dict(distance=30),scene=FL,tt='THE VOICE',ts=136,tc=IC))
line(r,T,'e2',.45, sh(0,fr('n',30,7.,0,.6,52,1.5),dict(distance=5.4),[N(DX,DY,30)],DUSK,light=FI('n'),tt="NER'ZHUL",ts=150,tw="ner'zhul"),
  sh('he',spot(DX,DY,24,110,205,10,58),dict(angle=214,distance=96),scene=DUSK,tt='DRAENOR',ts=140,tc=RE,tw='draenor'),
  sh('he:2',fr('n',30,3.6,10,.1,46,1.9),dict(distance=2.9),[N(DX,DY,30)],DUSK,light=FI('n')),
  sh('and',fr('n',30,7.6,34,.7,54,1.4,lf=-.6,ls=.7),dict(distance=6.6),[N(DX,DY,30),{**WF(*pt(DX,DY,30,-1.6,1.4),30)}],DUSK,light=FI('n',.8),tt='HIS WIFE',ts=136,tw='wife'))
line(r,T,'e3',.45, sh(0,fr('n',30,7.6,66,1.2,54,1.,lf=1.1),dict(distance=6.4),[N(DX,DY,30),WF(*pt(DX,DY,30,2.4,0),210)],DN,act=[dict(who='n',at=-3.,stand=8)],light=[lamp('f',(1.4,1.8,3.4),(1.4,.4,2.4),9.)]),
  sh('she:2',at("f's head",2.2,212,.05,44,(0,0,-.05)),dict(distance=1.75),[WF(DX,DY,210)],DN,act=[em('f',.2,1)],light=[lamp('f',(1.4,1.8,3.4),(1.4,.4,2.4),9.)],tt='IN A DREAM',ts=120,tc='A0C0FF'),
  sh('strangers',at('s0',8.,30,1.,54,(0,0,1.4)),dict(distance=6.4),ranks(6,DX,DY,30,DR,sp=2.,back=2.,row=3),DUSK,tt='THE DRAENEI',ts=124,te=2.),
  sh('so',at('o0',12.,30,1.4,56,(-1.,0,1.6)),dict(distance=9.),ranks(12,DX,DY,30,orc),DUSK,path=goes(ranks(12,DX,DY,30,orc),30,4.6),shake=.6,tt='WAR',ts=170,tc=RE,tw='war'))
line(r,T,'e4',.6, sh(0,fr('f',210,3.6,0,.1,46,1.6),dict(distance=2.8),[WF(DX,DY,210)],DN,light=[lamp('f',(1.4,1.8,3.4),(1.4,.4,2.4),9.)]),
  sh('it:2',fr('d',210,11.,0,-.4,52,3.),dict(distance=7.6),[DE(DX,DY,210)],DN,light=RD('d',1.),shake=.4,tt='A DEMON',ts=150,tc=RE,snd=('boom',-2)),
  sh('who',at('d',7.4,206,.0,46,(0,0,4.)),dict(distance=6.),[DE(DX,DY,210)],DN,light=RD('d',1.)))
line(r,T,'e5',.45, sh(0,fr('n',30,11.,62,1.2,54,2.,lf=2.3),dict(distance=9.4),[N(DX,DY,30),DE(*pt(DX,DY,30,4.6,0),210,sc=1.25)],DN,act=[em('n',.8,274)],light=RD('d',.8),tt='NO.',ts=170,tw='no'),
  sh('so',fr('u',30,5.6,0,.1,50,1.7),dict(distance=4.2),[GU(DX,DY,30)],DN,light=GRN('u',.8),tt="GUL'DAN",ts=150,tc=GR,tw="gul'dan"),
  sh('and:2' if False else 'yes',at("u's head",2.6,34,.05,44,(0,0,-.05)),dict(distance=2.),[GU(DX,DY,30)],DN,act=[em('u',0.,1)],light=GRN('u',1.),tt='YES.',ts=170,tc=GR))
line(r,T,'e6',.45, sh(0,spot(DX,DY,24,110,30,12,58),dict(angle=22,distance=96),scene=DRA(minute=1140),shake=1.1,tt='FALLING APART',ts=112,tc=RE),
  sh("ner'zhul",spot(-11900,-3208,8,46,0,5,55),dict(distance=34),scene=OUT,tt='A DOOR',ts=140,tw='door'),
  sh('and',fr('n',210,7.,-14,.6,54,1.7,lf=-1.4),dict(distance=5.4),[N(WX,WY,210),DE(*pt(WX,WY,210,-4.4,1.),210,sc=1.3)],SNW(minute=1220,exposure=1.7),light=RD('d',.8)))
line(r,T,'e7',.5, sh(0,fr('n',210,6.4,36,.9,52,1.4,lf=.8),dict(distance=5.2),[N(WX,WY,210),DE(*pt(WX,WY,210,3.6,0),30,sc=1.25)],SNW(minute=1220,exposure=1.7),act=[dict(who='d',at=0.,cast=686,takes=4.),dict(who='n',at=.6,stand=8)],light=RD('d',.9),shake=.4),
  sh('but',at('w0',4.,210,.2,48,(0,0,1.4)),dict(distance=2.8),wisps(3,WX,WY,.5,3),SNW(minute=60,exposure=.7),light=BLU('w0',.8,(0,0,1.2),4.),tt='THE SOUL',ts=130,tc=IC,tw='soul'),
  sh('he:3',spot(QX,QY,QZ+8,42,285,2.,56),dict(distance=30),scene=FL,tt='ICE',ts=170,tc=IC,tw='ice'),
  sh('and',spot(5462,-3512,1660,320,178,60,58),dict(distance=230,height=20),scene=SNW(minute=1200,exposure=1.4),shake=.9,snd=('boom',-1)))
UN=[g1(f'z{j}',('Diseased Ghoul','Marauding Skeleton','Marauding Corpse')[j%3],(P8,P9,P9)[j%3],*pt(WX,WY,210,-2.2*(j//4),-3.6+2.4*(j%4)+(1. if j//4%2 else 0)),210) for j in range(12)]
line(r,T,'e8',.5, sh(0,spot(WX,WY,690,110,200,30,58),dict(distance=86),scene=SNW(minute=1240,exposure=1.4),tt='NORTHREND',ts=130,tc=IC),
  sh('and',spot(QX,QY,QZ+7,36,262,2.,56),dict(distance=26),scene=FL,shake=.3),
  sh('but',at('z1',9.,210,1.,54,(0,0,1.4)),dict(distance=6.6),UN,SNW(minute=1240,exposure=1.6),light=ICEL('z1',.8,(3.,0,4.),14.),tt='INSIDE THE DEAD',ts=108,tc=GR,tw='inside'),
  sh('all',at('z1',14.,210,3.6,56,(-2.,-1.,1.)),dict(distance=11.),UN,SNW(minute=1240,exposure=1.6),act=[em(f'z{j}',.05*j,15) for j in range(12)],light=ICEL('z1',.8,(3.,0,4.),14.),shake=.4))
KM=lambda x,y,yaw,n='A': g1(n,'Archmage Ansirem Runeweaver',P7,x,y,yaw); CAT=lambda x,y,yaw: g1('Cat','Mr. Bigglesworth',P11,x,y,yaw,scale=1.7)
line(r,T,'e9',.45, sh(0,fr('A',210,6.,0,.2,52,1.4),dict(distance=4.8),[KM(WX,WY,210),CAT(*pt(WX,WY,210,.8,-1.1),210)],SNW(minute=1160),light=ICEL('A',.7),tt='A WIZARD',ts=136,tc=IC,tw='wizard'),
  sh('with',at('Cat',3.,206,.3,46,(0,0,.5)),dict(distance=2.2),[KM(WX,WY,210),CAT(*pt(WX,WY,210,.8,-1.1),210)],SNW(minute=1160),light=ICEL('Cat',.7),tt='WITH A CAT',ts=120,tw='cat'),
  sh('and',fr('P',210,5.4,0,.1,50,1.6),dict(distance=3.8),[AR(WX,WY,210)],SNW(minute=720),tt='A PRINCE',ts=140,tw='prince'))
line(r,T,'e10',.5, sh(0,at('P',9.,30,2.,56,(-2.,-1.,1.6)),dict(distance=11.),[LKN(WX,WY,210)],SNW(minute=1140),path=go2(LKN(WX,WY,210),210,2.4),light=ICEL('P',.7)),
  sh('he',fr('P',180,8.6,186,1.4,54,2.4,lf=2.),dict(distance=7.4),[LKN(QX+6,QY,180,z=QZ)],FL,act=[dict(who='P',at=.1,strike='A')],shake=.8,light=ICEL('P'),tt='HE BROKE IT',ts=118,tc=IC),
  sh('he:2',fr('P',210,2.7,0,.05,46,2.),dict(distance=2.1),[LKN(WX,WY,210)],SNW(minute=1240,exposure=1.7),light=ICEL('P',.9),tt='THE HELMET',ts=122,tw='helmet'),
  sh('and',fr('P',210,5.,0,.1,52,1.7),dict(distance=4.),[LKN(WX,WY,210),N(*pt(WX,WY,210,-1.5,-.9),210)],SNW(minute=1240,exposure=1.7),light=ICEL('P'),tt='ONE',ts=170,tc=IC,tw='one'))
VI=['Old Man Heming','Harold Raims','Whit Wantmal','Christoph Walker','Hin Denburg']; SX,SY=1450.,-3690.
line(r,T,'e11',.4, sh(0,at('z1',8.,180,1.,54,(0,0,1.3)),dict(distance=6.),[g1(f'z{j}',('Diseased Ghoul','Marauding Corpse')[j%2],(P8,P9)[j%2],SX+1.6*(j//3),SY-2.4+2.4*(j%3),180) for j in range(6)],{**OUT,'exposure':1.6,'minute':1200},act=[em(f'z{j}',.1*j,15) for j in range(6)],light=[lamp('z1',(1.2,3.,1.2),(2.,0,3.),12.)]),
  sh('every:2',spot(1681,-2283,64,20,100,5.,56),dict(distance=16),scene=OUT,tt='EVERY PLAGUE',ts=116,tc=GR),
  sh('every:3',spot(3560,-3340,133,26,180,3.,56),dict(distance=20.),scene={**TK('strat','street'),'exposure':2.1,'hide':SMOB+['Pippa','Lens']},tt='EVERY EMPTY TOWN',ts=100),
  sh('it',fr('n',30,8.,0,.6,54,1.6),dict(distance=5.2),[N(DX,DY,30)],DN,light=FI('n')),
  sh('who',at("n's head",2.6,38,.05,44,(0,0,-.05)),dict(distance=1.9),[N(DX,DY,30)],DN,light=FI('n'),act=[em('n',.4,18)]),end=lambda r: r.t+1.6)
music(r,0,10,'ea',-10,.1,1.); music(r,10,27,'eb',-10); music(r,37,20,'ed',-13); music(r,57,16,'ec',-10); music(r,73,r.end-73,'ea',-9,.6,1.6)
r.write()
