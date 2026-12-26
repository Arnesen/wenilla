import sys; sys.path.insert(0,'.')
from deep import *
r=begin('medivh'); T=titles(r)
mus(ma=r'Musical Moments\haunted\haunted01',mb=r'Musical Moments\gloomy\gloomy01',mc=r'Musical Moments\battle\battle05',md=r'Musical Moments\Sacred\Sacred01')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF5040'; BL='60C0FF'; GR='60FF80'; PU='C080FF'
LO=dict(without=[0,14],look=[1,2,6,3,5])
LL=lambda x,y,yaw,z=0: g1('L','Varian Wrynn',P7,x,y,yaw,z); LT=lambda x,y,yaw,z=0,n='Lo',**k: g1(n,'Morgan',C5,x,y,yaw,z,**{**LO,**k})
MD=lambda x,y,yaw,z=0,n='Me': g1(n,'Archmage Arugal',P7,x,y,yaw,z)
AE=lambda x,y,yaw,n='A',sc=1.: m1(n,1469,x,y,yaw,sc); KH=lambda x,y,yaw,n='K': m1(n,5548,x,y,yaw)
SA=lambda x,y,yaw,sc=.55,n='S': g1(n,'Lord Kazzak',P8,x,y,yaw,scale=sc); GU=lambda x,y,yaw: m1('u',6048,x,y,yaw)
KX,KY=-11060.,-1985.; KZN=lambda **k:{**OUT,'exposure':1.5,'minute':1180,**k}; KD=lambda **k:{**OUT,'exposure':1.35,'minute':720,**k}
TOW=spot(-11110,-2000,70,156,320,10,56); PORT=lambda d,a=0,h=6: spot(-11900,-3208,8,d,a,h,55)
CO=lambda w,b=1.: [lamp(w,(1.6*b,1.8*b,3.*b),(1.8,1.2,2.6),8.)]; FEL=lambda w,b=1.: [lamp(w,(3.6*b,.9*b,.5*b),(1.8,1.2,2.6),8.)]
SQ=(-8612.,772.,96.6); trio=lambda yaw=215: [LL(SQ[0],SQ[1],yaw,SQ[2]),LT(SQ[0]-.6,SQ[1]+1.1,yaw-6,SQ[2]),MD(SQ[0]+.9,SQ[1]-.95,yaw+6,SQ[2])]
OR=lambda n,x,y,yaw: ranks(n,x,y,yaw,orc)
r.t=.2
line(r,T,'m0',.45, sh(0,PORT(60),dict(distance=40),scene=OUT,shake=.4,tt='ONE MAN DID THIS',ts=106,tc=RE),
  sh('and',at("Me's head",2.8,354,.04,44,(0,0,-.05)),dict(distance=2.),[MD(KX,KY,350)],KZN(),light=CO('Me'),tt='ON OUR SIDE',ts=126,tw='our',snd=('bell',-3)))
line(r,T,'m1',.5, sh(0,at('Me',7.,350,.2,52,(0,0,1.7)),dict(distance=5.2),[MD(KX,KY,350)],KZN(),light=CO('Me'),tt='MEDIVH',ts=160,tw='medivh'),
  sh('he',at('Me',5.4,350,-.6,50,(0,0,1.9)),dict(distance=4.4),[MD(KX,KY,350)],KZN(),act=[dict(who='Me',at=0.,cast=686,takes=2.6)],light=[lamp('Me',(1.2,2.4,3.8),(1.6,.8,2.),8.)],tt='THE STRONGEST',ts=118,tc=BL,tw='strongest'),
  sh('and',at('L',8.6,218,.6,52,(0,0,1.3)),dict(distance=6.8),trio(),KD(exposure=1.2),act=[em('L',.2,1),em('Me',.9,1)],tt="THE KING'S FRIEND",ts=102,tw='king'))
line(r,T,'m2',.5, sh(0,at("Me's head",2.4,0,.05,42,(0,0,-.05)),dict(distance=1.7),[MD(KX,KY,350)],KZN(),light=FEL('Me',.8)),
  sh('since',at('Me',6.6,354,-.8,56,(0,0,2.6)),dict(distance=5.4),[MD(KX,KY,350),SA(KX-4.,KY+.7,350)],KZN(),light=[lamp('Me',(3.4,1.,.6),(-2.,1.,3.))],shake=.4,tt='BEFORE HE WAS BORN',ts=96,tc=RE,snd=('boom',-3)))
line(r,T,'m3',.5, sh(0,fr('A',210,5.2,0,.1,50,1.7),dict(distance=3.9),[AE(WX,WY,210)],SNW(minute=720),light=CO('A',.6),tt='HIS MOTHER',ts=130,tw='mother'),
  sh('fought',fr('A',30,18.,88,1.2,58,3.,lf=2.9),dict(distance=16.),[AE(WX,WY,30),SA(*pt(WX,WY,30,6.4,0),210,.6)],SNW(minute=720),act=[dict(who='A',at=0.,cast=686,takes=2.),dict(who='S',at=.5,strike='A')],light=FEL('S',1.4),shake=.6,tt='THE LORD OF ALL DEMONS',ts=84,tc=RE),
  sh('and',fr('A',30,17.,88,1.8,56,2.2,lf=2.9),dict(distance=14.),[AE(WX,WY,30),SA(*pt(WX,WY,30,6.4,0),210,.6)],SNW(minute=720),act=[dict(who='S',at=-.2,stand=7)],light=CO('A',.6),tt='SHE WON',ts=150,tw='won'),
  sh('that',at("A's head",2.7,214,.04,44,(0,0,-.05)),dict(distance=2.2),[AE(WX,WY,210)],SNW(minute=720),light=CO('A',.6)),
  sh('but',at('A',6.4,214,-.6,56,(0,0,2.6)),dict(distance=5.4),[AE(WX,WY,210),SA(*pt(WX,WY,210,-4.,.7),210)],SNW(minute=1230,exposure=1.6),light=[lamp('A',(3.4,1.,.6),(-2.,1.,3.))],shake=.4,tt='HE HID IN HER',ts=120,tc=RE),
  sh('and:2',at("Me's head",2.4,350,.05,42,(0,0,-.05)),dict(distance=1.8),[MD(KX,KY,350)],KZN(),light=FEL('Me',.9),tt='AND IN HER SON',ts=112,tc=RE))
line(r,T,'m4',.5, sh(0,at('Me',9.,170,1.,56,(0,0,2.)),dict(distance=8.),[MD(KX-6,KY,350)],KZN(),path=go2(MD(KX-6,KY,350),350,2.)),
  sh('and',spot(-11115,-2010,100,110,235,-20,62),dict(distance=92,height=-14),scene=KD(exposure=1.9),tt='KARAZHAN',ts=150,tc=PU,tw='karazhan'),
  sh('all',spot(-11115,-2010,110,170,300,0,62),dict(distance=150,angle=294),scene=KD(exposure=1.9),tt='ALL ALONE',ts=140,tw='alone'),
  sh('and:2',at('Me',5.4,350,-.2,52,(0,0,1.8)),dict(distance=4.2),[MD(KX,KY,350)],KZN(minute=60,exposure=2.2),act=[em('Me',.4,1)],light=FEL('Me',.7),tt='IT TALKED',ts=140,tc=RE,tw='talked'),
  sh('an',fr('u',30,5.,0,.1,50,1.7),dict(distance=3.7),[GU(DX,DY,30)],DRA(minute=1260,exposure=2.),light=GRN('u',.8),tt='TO AN ORC',ts=134,tc=GR,tw='orc'))
line(r,T,'m5',.5, sh(0,at("Me's head",2.6,356,.05,44,(0,0,-.05)),dict(distance=2.),[MD(KX,KY,350)],KZN(minute=60,exposure=2.2),light=FEL('Me',.9),tt='"I HAVE A DOOR"',ts=110,tc=RE,tw='i'),
  sh('and',at('o1',11.,30,1.6,56,(-1.,0,1.6)),dict(distance=8.),OR(12,DX,DY,30),DRA(),act=[em(f'o{j}',.1+.08*j,15) for j in range(12)],shake=.4,tt='"YOU HAVE AN ARMY"',ts=98,tc=GR))
OP=OR(12,-11850.,-3208.,0); GX_=lambda b,q: (-9068+.8*b-.6*q,434+.6*b+.8*q)
OG=[g1(f'o{j}',('Gorrak','Mogar','Hurgan')[j%3],P10,*GX_(-8-(j//3)*2.6,((j%3)-1)*2.2),37,92.95,without=[0,2] if j%3!=1 else [0,2,3,4],look=LK[j%6]) for j in range(9)]
line(r,T,'m6',.6, sh(0,PORT(46,0,4),dict(distance=34),scene=OUT,shake=.9,tt='IT OPENED',ts=140,tc=RE,snd=('boom',-1)),
  sh('and',at('o1',13.,4,1.6,56,(-2.,0,2.2)),dict(distance=8.5),OP,OUT,path=goes(OP,0,6.),shake=.5,tt='THE HORDE',ts=140,tc=RE),
  sh('everything',spot(*GX_(4,.5),94.4,11,231,1.6,56),dict(distance=9.),OG,KD(minute=1180,exposure=1.45),path=lambda L:[run(g['who'],(0,*g['place'][:2],92.95),(L,g['place'][0]+.8*5.*L,g['place'][1]+.6*5.*L,92.95),ground=False) for g in OG],shake=.5))
KL=lambda yaw,x=KX,y=KY: [KH(*pt(x,y,yaw,0,1.),yaw),LT(*pt(x,y,yaw,0,-1.),yaw)]
line(r,T,'m7',.55, sh(0,at('K',8.4,170,.8,54,(0,1.,1.5)),dict(distance=7.),KL(170),KZN(),light=CO('K',.7),tt='TWO PEOPLE',ts=130),
  sh('khadgar',at('K',4.4,172,.0,48,(0,0,1.7)),dict(distance=3.4),[KH(KX,KY,170)],KZN(),light=CO('K'),tt='KHADGAR',ts=150,tc=BL),
  sh('and',at('Lo',4.4,172,.0,48,(0,0,1.7)),dict(distance=3.4),[LT(KX,KY,170)],KZN(),light=CO('Lo'),tt='LOTHAR',ts=160,tc='FFD100'),
  sh('they',spot(-11115,-2010,70,75,210,4,60),dict(distance=58),scene=KD(exposure=1.9)),
  sh('and:2',at('Lo',8.,78,.3,50,(1.15,0,1.4)),dict(distance=6.),[LT(KX,KY,0),MD(KX+2.3,KY,180),KH(KX-1.2,KY+1.8,340)],KZN(),act=[dict(who='Lo',at=.1,strike='Me'),dict(who='Me',at=.8,stand=8)],light=[lamp('Lo',(1.8,1.8,3.))],shake=.3,snd=('boom',-2)),end=lambda r:r.t+.3)
TH=lambda x,y,yaw,n='T': g1(n,'Thrall',P7,x,y,yaw); J=lambda x,y,yaw,n='J': g1(n,'Lady Jaina Proudmoore',P7,x,y,yaw)
line(r,T,'m8',.7, sh(0,at('Me',10.,96,1.,56,(0,0,1.6)),dict(distance=7.6),[MD(BX,BY,90)],BUR(minute=1150),path=go2(MD(BX,BY,90),90,1.3),tt='YEARS LATER',ts=126),
  sh('to',at('T',5.,94,.1,50,(0,0,1.8)),dict(distance=4.),[TH(BX,BY,90)],BUR(minute=1150),tt='THRALL',ts=160,tc=RE),
  sh('and',at('J',4.6,214,.1,48,(0,0,1.6)),dict(distance=3.6),[J(WX,WY,210)],SNW(minute=720),tt='JAINA',ts=160,tc=BL),
  sh('he',at('Me',5.,94,.1,50,(0,0,1.7)),dict(distance=4.),[MD(BX,BY,90)],BUR(minute=1150),act=[em('Me',.1,1)],light=CO('Me',.6)),
  sh('take',at('T',9.,94,1.,56,(0,-1.4,1.5)),dict(distance=7.4),[TH(BX,BY,90)]+OR(8,BX,BY,90),BUR(minute=1150),act=[em(f'o{j}',.1*j,15) for j in range(8)]),
  sh('and:2',spot(-14950,370,14,90,120,22,58),dict(distance=74),scene=KD(minute=1140),tt='GO WEST',ts=160,tw='west'))
BI=lambda z=0,sc=.5,yaw=350: m1('b',6299,KX,KY,yaw,sc,z)
line(r,T,'m9',.55, sh(0,at("Me's head",2.7,100,.05,44,(0,0,-.05)),dict(distance=2.1),[MD(BX,BY,90)],BUR(minute=1150),light=CO('Me',.5),tt='WHO WAS HE?',ts=122),
  sh('he',at('Me',5.,94,.2,52,(0,0,1.7)),dict(distance=4.6),[MD(BX,BY,90)],BUR(minute=1150),act=[dict(who='Me',at=0.,cast=686,takes=1.)],light=CO('Me',1.)),
  sh('a',at('b',4.,94,.2,52,(0,0,1.2)),dict(distance=5.5),[m1('b',6299,BX,BY,90,.6)],BUR(minute=1150),path=lambda L:[run('b',(0,BX,BY),(L,BX+1.,BY+3.*L))],tt='A BIRD',ts=160,tc=PU,tw='bird'))
line(r,T,'m10',.6, sh(0,at("Me's head",2.5,354,.04,44,(0,0,-.05)),dict(distance=1.7),[MD(KX,KY,350)],KZN(),light=CO('Me',1.1),tt='IT WAS HIM',ts=136,snd=('bell',-2)),
  sh('his',at('A',5.,214,.2,52,(0,0,1.6)),dict(distance=4.),[AE(WX,WY,210)],SNW(minute=720),act=[dict(who='A',at=0.,cast=686,takes=2.)],light=CO('A',1.),tt='HIS MOTHER',ts=130,tc=BL),
  sh('he',at('Me',7.,350,.4,52,(0,0,1.7)),dict(distance=5.6),[MD(KX,KY,350)],KZN(),light=CO('Me',.8),tt='ONE CHANCE',ts=136,tw='one'),
  sh('and',at('T',7.4,214,.6,54,(0,-1.,1.6)),dict(distance=6.),[TH(WX,WY,210),J(*pt(WX,WY,210,0,1.9),210)],SNW(minute=720),tt='HE DID',ts=160,tw='did'),
  sh('the',spot(5462,-3512,1660,300,178,20,58),dict(distance=250),scene=SNW(minute=720),tt='SAVED',ts=170,tc=GR,tw='saved'),
  sh('by',at('Me',8.,350,.2,52,(0,0,1.8)),dict(distance=5.4),[MD(KX,KY,350)],KZN(),light=CO('Me',1.),tt='BY THE MAN WHO BROKE IT',ts=84))
line(r,T,'m11',.6, sh(0,PORT(80,16,2),dict(distance=66),scene=OUT,tt='AND THE DOOR?',ts=120),
  sh('it',PORT(110,350,10),dict(distance=70,angle=356),[],OUT,tt='STILL THERE',ts=130,tc=RE,tw='still'),
  sh('somebody',PORT(34,0,3),dict(distance=22),scene=OUT,shake=.3),end=lambda r:r.t+1.5)
music(r,0,20,'ma',-10,.1,1.); music(r,20,24,'mb',-11); music(r,44,18,'mc',-13); music(r,62,r.end-62,'md',-10,.6,1.6)
r.write()
