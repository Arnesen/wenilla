import sys; sys.path.insert(0,'.')
from deep import *
r=begin('elves'); T=titles(r)
mus(ea=r'Musical Moments\mystery\mystery05-zone',eb=r'Musical Moments\haunted\haunted02',ec=r'Musical Moments\battle\battle02',ed=r'ZoneMusic\EnchantedForest\EnchantedForest02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
PU='C080FF'; GR='60FF80'; BL='60C0FF'; RE='FF5040'
H=lambda **k:{**HOLD,'exposure':1.35,'minute':720,**k}; MO=lambda **k:H(**{**dict(exposure=1.5),**k}); MX,MY=7900.,-2580.; G=lambda **k:{**OUT,'exposure':1.25,'minute':720,**k}
EX,EY=2250.,-2550.; JX,JY,JA=-11617.4,-48.,263; IX,IY=-11830.,1250.
TK_=(15217,15216,15220,15218,15219)
def tr(j,x,y,yaw,n='t'): return g1(f'{n}{j}',('Gurubashi Blood Drinker','Hakkari Priest','Hakkari Oracle')[j%3],P11,x,y,yaw)
NE=lambda x,y,yaw,n='E',m=11045: m1(n,m,x,y,yaw)
def el(j,x,y,yaw): return m1(f'e{j}',(1681,10592,12032,11045,11207)[j%5],x,y,yaw)
def he(j,x,y,yaw): return m1(f'h{j}',(3293,4245,1643,4678,4680,4691)[j%6],x,y,yaw)
def na(j,x,y,yaw): return m1(f'n{j}',(4982,11266,11261)[j%3],x,y,yaw)
GL=lambda w,b=1.: [lamp(w,(1.2*b,2.6*b,3.6*b),(1.4,.4,1.),9.)]
r.t=.2
line(r,T,'h0',.5, sh(0,at('E',5.4,120,.1,50,(0,0,1.8)),dict(distance=4.),[NE(EX,EY,120)],GRV,light=BLU('E',.5),tt='EVERY ELF',ts=150,tc=PU),
  sh('used',at('t0',5.4,JA+4,.1,50,(0,0,1.8)),dict(distance=3.9),[tr(0,JX,JY,JA)],G(),tt='WAS A TROLL',ts=132,tc=GR,snd=('bell',-3)))
RT=ranks(8,JX,JY,JA,tr)
line(r,T,'h1',.5, sh(0,spot(5462,-3512,1660,300,178,20,58),dict(distance=250),scene=H(),tt='LONG AGO',ts=140,tw='long'),
  sh('there:2',at('t1',11.,JA+3,1.4,56,(-1.,0,1.6)),dict(distance=8.),RT,G(),path=goes(RT,JA,1.4),tt='ONLY TROLLS',ts=130,tc=GR,tw='only'),
  sh('they',at('t0',7.,95,.4,52,(0,0,1.6)),dict(distance=5.6),[tr(0,IX,IY,90)],G(),act=[em('t0',.2,15)],tt='HERE FIRST',ts=136,tw='first'),
  sh('and',spot(-11700,-1560,60,60,300,14,58),dict(angle=292,distance=48),scene={**TK('zg','city'),'exposure':1.35,'hide':['Pippa','Lens']},tt='EVERYTHING',ts=130,tw='everything'))
R3=ranks(5,EX,EY,120,tr,sp=2.,row=3); R2=ranks(4,MX,MY,60,tr,sp=2.,row=4,back=0.)
line(r,T,'h2',.5, sh(0,at('t1',10.,300,2.,56,(0,0,1.6)),dict(distance=12.),R3,H(minute=60,exposure=1.),path=goes(R3,120,2.),light=GL('t1',.5)),
  sh('and',spot(7700,-2500,470,90,120,14,58),dict(angle=128,distance=78),scene=MO(minute=1200),tt='A LAKE',ts=160,tc=BL,tw='lake'),
  sh('it',at('t1',6.4,62,.4,54,(0,-.8,1.5)),dict(distance=5.),R2,MO(minute=1200),act=[em(f't{j}',.1+.15*j,5) for j in range(4)],light=GL('t1',1.2),tt='GLOWING',ts=150,tc=BL,tw='glowing'))
line(r,T,'h3',.45, sh(0,at('t1',9.,60,1.2,56,(0,-.8,1.4)),dict(distance=7.4),R2,MO(minute=1200),light=GL('t1',.8),tt='THEY STAYED',ts=130),
  sh('they:2',at('t1',7.,66,.9,54,(0,-.8,1.)),dict(distance=5.8),R2,{**MO(minute=1200),'from':6.},act=[dict(who=f't{j}',at=-3.,stand=8) for j in range(4)],light=GL('t1',1.4),tt='THEY DRANK',ts=136,tc=BL,tw='drank'),
  sh('they:3',at('t1',7.,70,2.8,54,(0,-.8,.4)),dict(distance=5.8),R2,{**MO(minute=1260),'from':6.},act=[dict(who=f't{j}',at=-3.,stand=3) for j in range(4)],light=GL('t1',1.4),tt='THEY SLEPT',ts=136,tw='slept'),
  sh('and',at("t0's head",3.,66,.05,46,(0,0,-.05)),dict(distance=2.3),[tr(0,MX,MY,60)],MO(minute=1260),light=GL('t0',2.),tt='THEY CHANGED',ts=126,tc=PU,tw='changed'),
  sh('they:5',at('E',6.4,60,-.4,52,(0,0,1.9)),dict(distance=5.4),[NE(MX,MY,60,m=1681)],MO(),light=GL('E',.6),tt='TALLER',ts=150,tw='taller'),
  sh('and:2',at('E',4.6,60,.0,48,(0,0,2.)),dict(distance=3.8),[NE(MX,MY,60,m=12032)],MO(),light=GL('E',.6),tt='SMARTER',ts=150,tw='smarter'),
  sh('and:3',at("E's head",2.4,64,.03,44,(0,0,-.05)),dict(distance=1.9),[NE(MX,MY,60,m=1681)],MO(),light=GL('E',.6),tt='LESS FUN',ts=150,tc=RE,tw='less'))
line(r,T,'h4',.5, sh(0,at('E',5.4,64,1.2,52,(0,0,1.)),dict(distance=4.4),[NE(MX,MY,60)],{**MO(minute=1200),'from':6.},act=[dict(who='E',at=-3.,stand=8)],light=GL('E',1.6)),
  sh('and:2',at("E's head",2.6,60,-.1,46,(0,0,-.05)),dict(distance=1.9),[NE(MX,MY,60)],MO(minute=1200),light=GL('E',1.8),tt='NO TROLL',ts=150,tc=BL,tw='no'),
  sh('that',at('e1',10.,120,1.2,56,(0,0,1.8)),dict(distance=7.6),ranks(7,EX,EY,120,el),GRV,tt='NIGHT ELVES',ts=126,tc=PU,tw='night'))
SA=lambda x,y,yaw,sc=.6: g1('S','Lord Kazzak',P8,x,y,yaw,scale=sc)
DM7=ranks(7,DX,DY,30,dem,sp=2.6,back=2.4)
line(r,T,'h5',.5, sh(0,at('E',5.,120,-.2,50,(0,0,1.8)),dict(distance=4.),[NE(EX,EY,120,m=1681)],NIG,act=[dict(who='E',at=0.,cast=686,takes=3.)],light=BLU('E',1.6),tt="COULDN'T STOP",ts=126,tw='stop'),
  sh('and',at('d1',11.,30,.2,56,(-1.,0,2.4)),dict(distance=8.),DM7,DRA(),path=goes(DM7,30,3.),shake=.5,tt='DEMONS',ts=160,tc=RE,tw='demons'),
  sh('and:2',spot(5462,-3512,1660,320,178,60,58),dict(distance=230,height=20),scene=SNW(minute=1200,exposure=1.4),shake=1.3,tt='BROKE IN HALF',ts=122,tc=RE,tw='broke',snd=('boom',0)))
line(r,T,'h6',.5, sh(0,spot(-820,-5200,2,60,90,8,56),dict(distance=48.),scene=H(exposure=1.1,minute=1110),tt='1',ts=170),
  sh('they',at('n0',9.,55,.8,54,(0,0,1.8)),dict(distance=6.8),[m1('n0',11266,FX,FY,55,1.,FZ),m1('n1',4982,*pt(FX,FY,55,-1.6,2.),55,1.,FZ)],FALLS,tt='NAGA',ts=170,tc=BL,tw='naga'))
ST=[m1(f's{j}',(2007,467,1014)[j%3],*pt(DX,DY,30,-1.8*(j//3)-(.6 if j%2 else 0),(j%3-1)*2.),30) for j in range(5)]
line(r,T,'h7',.5, sh(0,fr('E',30,14.,62,.7,56,2.2,lf=2.3),dict(distance=12.),[NE(DX,DY,30),SA(*pt(DX,DY,30,4.6,0),210,.4)],DRA(minute=1260,exposure=2.),light=RD('S',.7),tt='2',ts=170),
  sh('they',at("s1's head",3.,34,.05,46,(0,0,-.05)),dict(distance=2.3),ST,DRA(),light=WRM('s1',.6),tt='HORNS',ts=160,tc=RE,tw='horns'),
  sh('those',at('s1',9.,30,.8,54,(0,0,1.5)),dict(distance=7.),ST,DRA(),act=[em('s1',.2,11)],tt='SATYRS',ts=165,tc=RE,tw='satyrs'))
RH=ranks(7,WX,WY,210,he,sp=1.9)
line(r,T,'h8',.5, sh(0,at('E',5.4,120,.1,50,(0,0,1.8)),dict(distance=4.4),[NE(EX,EY,120,m=10592)],GRV,act=[dict(who='E',at=0.,cast=686,takes=3.)],light=BLU('E',1.2),tt='3',ts=170),
  sh('so',spot(-14950,370,14,90,120,22,58),dict(distance=70),scene=G(minute=1150),tt='SENT AWAY',ts=140,tw='sent'),
  sh('they:2',at('E',5.,120,.1,50,(0,0,1.9)),dict(distance=4.2),[NE(EX,EY,120,m=1681)],GRV,light=BLU('E',.5),tt='NO MORE PURPLE',ts=116,tc=PU,tw='purple'),
  sh('and:2',at('h0',5.,214,.1,50,(0,0,1.8)),dict(distance=3.9),[he(0,WX,WY,210)],SNW(minute=720),tt='BLOND',ts=160,tw='blond'),
  sh('those',at('h1',9.6,210,1.,56,(1.,0,1.7)),dict(distance=7.6),RH,SNW(minute=720),tt='HIGH ELVES',ts=136,tw='high'))
line(r,T,'h9',.5, sh(0,spot(1681,-2283,64,34,100,7.,56),dict(distance=28),scene=G(exposure=1.3)) if False else sh(0,at('h1',11.,20,1.4,56,(0,0,1.6)),dict(distance=9.),ranks(5,IX,IY+14,20,he,row=3),G(),path=goes(ranks(5,IX,IY+14,20,he,row=3),20,1.2)),
  sh('guess',at("h0's head",2.7,96,.05,46,(0,0,-.05)),dict(distance=2.1),[he(0,IX,IY,90)],G(),tt='GUESS WHO',ts=140),
  sh('trolls~-.35',at('t1',10.,JA,.6,56,(-1.,0,1.6)),dict(distance=6.4),RT,G(),act=[em(f't{j}',.1+.08*j,15) for j in range(8)],shake=.4,tt='TROLLS',ts=175,tc=GR,snd=('bell',0)),end=lambda r:r.t+.5)
VA=[he(j,*pt(BX,BY,90,-1.3-(j//3)*2.,(j%3-1)*2.),90) for j in range(6)]; VB=[tr(j,*pt(BX,BY,90,1.3+(j//3)*2.,(j%3-1)*2.),270) for j in range(6)]
line(r,T,'h10',.4, sh(0,spot(BX,BY,132,14,8,3.,58),dict(distance=11.),VA+VB,BUR(),act=[dict(who=f'h{j}',at=.1*j,strike=f't{j}') for j in range(3)]+[dict(who=f't{j}',at=.3+.1*j,strike=f'h{j}') for j in range(3)],shake=.7,tt='THOUSANDS OF YEARS',ts=100,tc=RE,tw='thousands'),
  sh('and',fr('E',120,9.,0,.2,54,1.7,ls=-.95),dict(distance=7.6),[NE(EX,EY,120,m=1681),tr(0,*pt(EX,EY,120,0,-1.8),120)] ,GRV,gaze=[look('E','t0'),look('t0','E')],tt='A FAMILY FIGHT',ts=116,tw='family'))
line(r,T,'h11',.5, sh(0,fr('E',30,9.4,90,.6,54,1.6,lf=1.3),dict(distance=7.8),[NE(*pt(EX,EY,30,-1.2,0),30,m=11045),tr(0,*pt(EX,EY,30,1.4,0),210)],GRV,gaze=[look('E','t0')],act=[em('E',.9,274)]),
  sh('be',at("E's head",2.6,124,.05,46,(0,0,-.05)),dict(distance=2.2),[NE(EX,EY,120,m=11045)],GRV,tt='BE POLITE',ts=140),
  sh('that',at('t2',4.6,124,.1,50,(0,0,1.7)),dict(distance=3.),[tr(2,EX,EY,120)],GRV,act=[em('t2',.8,3)],tt='YOUR GRANDMOTHER',ts=106,tc=GR,tw='grandmother'),end=lambda r:r.t+1.6)
music(r,0,20,'ea',-11,.1,1.); music(r,20,14,'ed',-11); music(r,34,16,'ec',-14); music(r,50,r.end-50,'ea',-10,.6,1.6)
r.write()
