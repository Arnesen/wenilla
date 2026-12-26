import sys; sys.path.insert(0,'.')
from deep import *
r=begin('statue'); T=titles(r)
mus(sa=r'CityMusic\Stormwind\stormwind05-zone',sb=r'Musical Moments\haunted\haunted02',sc=r'Musical Moments\Sacred\Sacred01',sd=r'Musical Moments\battle\battle02')
fx(bell=r'Doodad\BellTollAlliance',boom=r'Doodad\BellTollAlliance')
YE='FFD100'; BL='60C0FF'; RE='FF5040'; GR='60FF80'; PU='C080FF'; WH='FFFFFF'
VH=lambda **k:{**OUT,'exposure':1.25,'minute':720,**k}; DUSK=dict(minute=1130,exposure=1.25)
KU,KD_,DA,AL,TU=(-9012.7,490.2),(-8983.5,512.8),(-8997.1,468.2),(-8966.9,493.4),(-8946.3,527.2)
stat=lambda p,a,z=110,d=24,h=-5,f=56: spot(p[0],p[1],z,d,a,h,f)
PORT=lambda d,a=0,h=6: spot(-11900,-3208,8,d,a,h,55)
LO=dict(without=[0,14],look=[1,2,6,3,5]); LT=lambda x,y,yaw,z=0: g1('Lo','Morgan',C5,x,y,yaw,z,**LO)
AVE=lambda d,h=7,a=217: spot(-9010,470,104,d,a,h,58)
RD_=[g1('Me','Maren',C5,-8996.,490.,37,96.4,without=[0])]
S1=lambda a,**k: [m1('s','Turalyon' and 5567,WX,WY,a,1.)]
r.t=.2
line(r,T,'a0',.5, sh(0,AVE(80),dict(distance=52,height=5),scene=VH(),tt='FIVE STATUES',ts=136),
  sh('and',spot(-9000,478,102,22,217,3,60),dict(distance=9.),scene=VH(),tt='YOU RAN PAST THEM',ts=106,tw='run',snd=('bell',-4)))
line(r,T,'a1',.5, sh(0,stat(TU,217,111,26),dict(distance=20,height=-7),scene=VH(**DUSK),tt='SAVED THE WORLD',ts=112,tw='saved'),
  sh('and',PORT(90,0,10),dict(distance=74),scene=OUT,tt='NEVER CAME HOME',ts=112,tc=RE,tw='nobody'))
foot=lambda j,x,y,yaw: m1(f'f{j}',(3257,2990)[j%2],x,y,yaw)
FO=ranks(5,BX,BY-1.,90,foot,row=5,sp=1.9)
line(r,T,'a2',.5, sh(0,at('f2',11.,96,1.,56,(0,0,1.7)),dict(distance=9.),FO,BUR(minute=1150),act=[em(f'f{j}',.1*j,4) for j in range(5)],tt='THE WAR WAS OVER',ts=106),
  sh('and',PORT(64,4,8),dict(distance=48),scene={**OUT,'minute':1200},shake=.8,tt='THE PORTAL: BROKEN',ts=96,tc=RE,tw='broken'))
OD=ranks(10,DX,DY,30,orc)
line(r,T,'a3',.5, sh(0,at('n',8.,34,1.,54,(0,0,1.8)),dict(distance=6.6),[m1('n',11894,DX,DY,30)]+ranks(8,*pt(DX,DY,30,-3.,0),30,orc),DRA(),tt='THE OTHER SIDE',ts=122,tw='other'),
  sh('building',at('n',5.6,60,.2,52,(0,0,1.8)),dict(distance=4.4),[m1('n',11894,DX,DY,30)],DRA(minute=1260,exposure=2.),act=[dict(who='n',at=0.,cast=686,takes=3.)],light=[lamp('n',(1.4,2.8,1.),(1.6,1.,2.4),9.)],tt='NEW DOORS',ts=146,tc=GR,tw='new'))
FM=ranks(12,-11850.,-3208.,180,foot,row=4,sp=1.9)
line(r,T,'a4',.5, sh(0,at('f1',14.,356,3.,58,(0,-.9,2.4)),dict(distance=11.),FM,OUT,path=goes(FM,180,2.2),tt='AN ARMY',ts=150,tw='army'),
  sh('and',AVE(70,6),dict(distance=48,height=4),scene=VH(),tt='THESE FIVE',ts=146,tw='five'))
line(r,T,'a5',.55, sh(0,stat(TU,217,108,24,0),dict(distance=18),scene=VH(),tt='TURALYON',ts=146,tc=YE),
  sh('in',at('Lo',7.,94,.6,54,(0,0,1.4)),dict(distance=5.6),[LT(BX,BY,90)],BUR(minute=1200),act=[dict(who='Lo',at=1.1,stand=7)],light=WRM('Lo',.8),tt='HIS HERO DIED',ts=122,tc=RE,tw='died'),
  sh('and',at('f1',6.4,90,.3,54,(0,0,1.6)),dict(distance=4.8),FO,BUR(minute=1150),act=[em(f'f{j}',.3+.1*j,15) for j in range(5)],shake=.4,tt='A BROKEN SWORD',ts=116,tw='broken'))
ELF=ranks(6,WX,WY,210,lambda j,x,y,yaw: m1(f'e{j}',(4681,4494,1643,4680,4691,4245)[j%6],x,y,yaw),sp=1.9)
line(r,T,'a6',.55, sh(0,stat(AL,217,109,24,-3),dict(distance=18),scene=VH(),tt='ALLERIA',ts=150,tc=GR),
  sh('the',at('e1',9.,214,2.,56,(0,0,.6)),dict(distance=7.),ELF,{**SNW(minute=720),'from':6.},act=[dict(who=f'e{j}',at=-3.,stand=7) for j in range(6)],tt='HER FAMILY',ts=138,tc=RE,tw='family'),
  sh('but',stat(AL,240,113,14,-3,48),dict(distance=10.),scene=VH(**DUSK),tt='SHE HAD A SISTER',ts=108,tw='sister'),
  sh('she:2',at('Y',6.,30,.2,50,(0,0,1.8)),dict(distance=3.8),[g1('Y','Lady Sylvanas Windrunner',P7,DX,DY,30)],DRA(minute=1260,exposure=1.8),light=[lamp('Y',(2.,1.4,3.),(1.8,1.2,2.6),8.)],tt='SYLVANAS',ts=146,tc=PU,tw='queen',snd=('bell',-3)))
line(r,T,'a7',.55, sh(0,stat(KD_,217,109,25,-3),dict(distance=19),scene=VH(),tt='KHADGAR',ts=150,tc=BL),
  sh('he',stat(KD_,200,113,14,-4,48),dict(distance=11.),scene=VH(**DUSK),tt='KILLED HIS TEACHER',ts=100,tc=RE,tw='teacher'),
  sh('kurdran',stat(KU,250,108,24,-3),dict(distance=19,angle=240),scene=VH(),tt='KURDRAN',ts=146),
  sh('and',stat(DA,172,109,25,-3),dict(distance=19,angle=182),scene=VH(),tt='DANATH',ts=150))
line(r,T,'a8',.5, sh(0,spot(DX,DY,24,110,30,12,58),dict(angle=22,distance=96),scene=DRA(minute=1140),tt='TOO LATE',ts=150,tc=RE,tw='late'),
  sh('the',PORT(30,0,1),dict(distance=16),scene=OUT,shake=.8,tt='ALL AT ONCE',ts=136,tc=BL,tw='all'),
  sh('and:2',spot(DX,DY,24,110,205,10,58),dict(angle=214,distance=92),scene=DRA(minute=1200),shake=2.,tt='THE WORLD BROKE',ts=108,tc=RE,tw='break',snd=('boom',0)))
FV=[m1('f0',5567,-11850.,-3208.,0,1.),m1('f1',5548,*pt(-11850.,-3208.,0,-1.,1.8),0),m1('f2',1643,*pt(-11850.,-3208.,0,-1.,-1.8),0),m1('f3',3558,*pt(-11850.,-3208.,0,-2.,3.2),0),m1('f4',5566,*pt(-11850.,-3208.,0,-2.,-3.2),0)]
line(r,T,'a9',.5, sh(0,spot(-8900,560,140,190,217,30,50),dict(distance=150),scene=VH(**DUSK),tt='OUR WORLD TOO',ts=116,tw='our'),
  sh('so',at('f0',17.,4,1.,56,(0,0,2.6)),dict(distance=13.),FV,OUT,tt='CLOSE THE DOOR',ts=122,tw='close'),
  sh('from',PORT(26,0,0),dict(distance=18),scene=OUT,shake=.5,tt='FROM THE INSIDE',ts=116,tc=RE,tw='inside'))
FB=[dict(g,yaw=180) for g in FV]
line(r,T,'a10',.55, sh(0,at('f0',10.,356,.6,54,(0,0,1.8)),dict(distance=8.4),FV,OUT),
  sh('nobody',at('f0',5.,6,.1,48,(0,0,1.8)),dict(distance=4.),FV,OUT,tt='NOBODY MADE THEM',ts=106,tw='nobody'),
  sh('they:2',at('f0',16.,2,2.,56,(0,0,3.)),dict(distance=19.),FB,OUT,path=goes(FB,180,1.),tt='AND THEY CLOSED IT',ts=100,tc=BL,tw='closed',snd=('boom',-2)),end=lambda r:r.t+.6)
line(r,T,'a11',.6, sh(0,AVE(66,5),dict(distance=44,height=3),scene=VH(**DUSK),tt='FIVE STATUES',ts=136,tw='five'),
  sh('because',stat(TU,217,112,15,-3,46),dict(distance=11.),scene=VH(**DUSK),tt='NOBODY TO BURY',ts=120,tc=RE,tw='bury'))
line(r,T,'a12',.55, sh(0,PORT(80,0,8),dict(distance=66),scene={**OUT,'minute':1200}),
  sh('nobody',PORT(34,0,2),dict(distance=24),scene={**OUT,'minute':1200},tt='STILL ALIVE?',ts=136,tc=BL,tw='still'))
line(r,T,'a13',.6, sh(0,at('Me',9.,217,1.6,58,(0,0,2.6)),dict(distance=7.),RD_,VH(),path=[] ,tt='SLOW DOWN',ts=140,tw='slow'),
  sh('and',at('Me',6.,232,.4,56,(0,0,1.8)),dict(distance=5.),RD_,VH(),act=[em('Me',.1,3)],tt='SAY HELLO',ts=146,tw='say'),
  sh('they',AVE(44,3),dict(distance=76,height=8),scene=VH(**DUSK),tt='STILL WAITING',ts=126,tc=YE,tw='waiting'),end=lambda r:r.t+1.8)
music(r,0,18,'sa',-10,.1,1.); music(r,18,34,'sb',-10); music(r,52,18,'sd',-14); music(r,70,r.end-70,'sc',-10,.6,1.8)
r.write()
