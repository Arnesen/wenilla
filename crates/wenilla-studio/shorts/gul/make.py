import sys; sys.path.insert(0,'.')
from deep import *
r=begin('gul'); T=titles(r)
mus(ga=r'Musical Moments\gloomy\gloomy02',gb=r'Musical Moments\haunted\haunted02',gc=r'Musical Moments\battle\battle06',gd=r'ZoneMusic\CursedLand\CursedLand01')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF5040'; GR='60FF80'; PU='C080FF'
GU=lambda x,y,yaw,z=0,n='u',sc=1.: m1(n,6048,x,y,yaw,sc,z); NZ=lambda x,y,yaw: m1('n',11894,x,y,yaw)
KI=lambda x,y,yaw,sc=1.4,n='d': m1(n,10691,x,y,yaw,sc); MA=lambda x,y,yaw,sc=.6: g1('M','Lord Kazzak',P8,x,y,yaw,scale=sc)
DN=lambda **k:DRA(**{**dict(minute=1260,exposure=2.),**k}); FE=lambda w,b=1.: GRN(w,b); FI=lambda w,b=1.: [lamp(w,(3.6*b,2.*b,.9*b),(1.8,1.2,1.4),8.)]
DW=lambda j,x,y,yaw: g1(f'c{j}','Blackhand Dreadweaver',P7,x,y,yaw); DK=lambda j,x,y,yaw: m1(f'k{j}',10729,x,y,yaw)
DM_={**TK('aq2','emp'),'exposure':2.7,'hide':['Pippa','Lens',"Emperor Vek'lor","Emperor Vek'nilash",'Qiraji Scarab','Qiraji Scorpion']}
IX,IY,IZ,IA=-9000.,1240.,-108.,260
IL=lambda x,y,yaw: m1('I',6879,x,y,yaw,1.); ID=lambda x,y,yaw,sc=1.15: m1('I',7570,x,y,yaw,sc); VI=lambda w='I',b=1.: [lamp(w,(1.8*b,3.6*b,1.6*b),(1.8,1.2,2.6),8.)]
kn=lambda gs,s=8,at_=-3.: [dict(who=g['who'],at=at_,stand=s) for g in gs]
r.t=.2
line(r,T,'g0',.45, sh(0,spot(DX,DY,24,110,30,12,58),dict(angle=22,distance=96),scene=DRA(minute=1140),shake=.6,tt='ALMOST EVERYTHING BAD',ts=88,tc=RE),
  sh('because',fr('u',30,6.,0,-.2,50,1.7),dict(distance=3.6),[GU(DX,DY,30)],DN(),light=FE('u',.9),tt='ONE ORC',ts=160,tc=GR,tw='one',snd=('bell',-3)),
  sh('and',at("u's head",2.5,34,.04,44,(0,0,-.05)),dict(distance=2.),[GU(DX,DY,30)],DN(),light=FE('u',.9)))
line(r,T,'g1',.5, sh(0,fr('u',30,5.,0,.1,50,1.7),dict(distance=3.9),[GU(DX,DY,30)],DN(),light=FE('u',.8),tt="GUL'DAN",ts=160,tc=GR,tw="gul'dan"),
  sh('his',fr('n',30,5.4,0,.2,50,1.7),dict(distance=4.4),[NZ(DX,DY,30)],DRA(),light=FI('n'),tt='HIS TEACHER',ts=126,tw='teacher'),
  sh("gul'dan:2",fr('d',30,13.,84,.8,58,2.8,lf=2.4),dict(distance=11.),[KI(DX,DY,30),GU(*pt(DX,DY,30,5.,0),210)],DN(),light=RD('d',.8)),
  sh('the:2',at('d',7.4,26,.0,46,(0,0,3.8)),dict(distance=6.),[KI(DX,DY,30)],DN(),light=RD('d',1.),tt='PAID BETTER',ts=130,tc=RE,tw='paid'))
CL=ranks(6,DX,DY,30,DW,sp=1.9,back=1.6,row=3); HO=ranks(12,DX,DY,30,orc)
line(r,T,'g2',.5, sh(0,fr('n',30,7.,-26,.6,54,1.5,lf=-.8),dict(distance=5.6),[NZ(DX,DY,30),GU(*pt(DX,DY,30,-2.2,1.),30)],DN(),light=FE('u',.8),act=[em('u',.8,25)],tt='1. SOLD HIS TEACHER',ts=92,tw='sold'),
  sh('then',at('u',7.6,30,.8,56,(0,0,1.5)),dict(distance=6.),[GU(DX,DY,30)]+CL,DN(),light=FE('u',1.),tt='2. A SECRET CLUB',ts=104,tc=PU,tw='secret'),
  sh('they',at('o1',13.,30,2.2,56,(-1.,0,1.6)),dict(distance=10.),HO,DRA(),act=[em(f'o{j}',.1*j,15) for j in range(12)],tt='THE WHOLE HORDE',ts=108,tc=RE,tw='whole'),
  sh('and',at('o1',4.,34,.1,48,(0,0,1.8)),dict(distance=3.2),HO[:4],DRA(),act=[em('o1',.3,6)],tt='NO IDEA',ts=150,tw='no'))
line(r,T,'g3',.55, sh(0,fr('u',30,7.4,66,.9,54,1.4,lf=1.2),dict(distance=6.),[GU(DX,DY,30),g1('o0','Gorrak',P10,*pt(DX,DY,30,2.6,0),210,without=[0,2],look=LK[0])],DN(),act=[em('u',.2,1),em('o0',1.2,7)],light=FE('u',.8),tt='3. A DRINK',ts=136,tc=GR,tw='drink'),
  sh('it',at("o0's head",2.6,36,.04,46,(0,0,-.05)),dict(distance=2.1),[g1('o0','Gorrak',P10,DX,DY,30,without=[0,2],look=LK[0])],DN(),light=FE('o0',1.6),tt='GREEN',ts=170,tc=GR,tw='green'),
  sh('it:2',at('M',13.,34,-1.,54,(0,0,4.4)),dict(distance=9.),[MA(DX,DY,30)],DN(),light=RD('M',.9),shake=.4,tt='DEMON BLOOD',ts=130,tc=RE,tw='demon'),
  sh('it:3',at('o1',9.,30,.6,54,(-.6,0,1.6)),dict(distance=7.),HO[:8],DN(),act=[em(f'o{j}',.05*j,15) for j in range(8)],light=FE('o1',1.4,(3.,0,3.),12.) if False else [lamp('o1',(1.2,3.4,1.2),(3.,0,3.),12.)],shake=.4,tt='STRONG',ts=160,tc=GR,tw='strong'),
  sh('and',at('o1',12.,30,1.6,56,(-3.,0,2.6)),dict(distance=10.),HO[:8]+[MA(*pt(DX,DY,30,-9.,0),30,.6)],DN(),act=kn(HO[:8]),light=[lamp('o1',(3.4,1.,.6),(-2.,0,4.),14.)],tt='SLAVES',ts=170,tc=RE,tw='slaves'))
DD=ranks(5,DX,DY,30,DK,sp=4.6,back=0.,row=3)
line(r,T,'g4',.5, sh(0,at('m1',8.,34,2.,56,(0,0,.6)),dict(distance=6.4),[man(j,*pt(DX,DY,30,(j%2)*1.8,(j-2)*1.7),60*j) for j in range(5)] and [dict(man(j,*pt(DX,DY,30,(j%2)*1.8,(j-2)*1.7),60*j),who=f'm{j}') for j in range(5)],DN(),act=[dict(who=f'm{j}',at=-3.,stand=7) for j in range(5)],light=[lamp('m1',(1.4,2.6,1.6),(1.4,.4,2.8),9.)],tt='4. USED THE DEAD ONES',ts=88,tc=GR,tw='used'),
  sh('the:2',at('k1',18.,30,.4,56,(0,0,2.8)),dict(distance=14.),DD,DN(),act=[dict(who=f'k{j}',at=1.+.1*j,strike='A') for j in ()],light=[lamp('k1',(1.2,2.4,3.4),(3.,0,3.),12.)],tt='DEATH KNIGHTS',ts=122,tc='60C0FF',tw='death'))
OA=[orc(j,*pt(BX,BY,90,-1.4-(j//4)*2.,(j%4-1.5)*2.),90) for j in range(8)]; HA=[man(j,*pt(BX,BY,90,1.4+(j//4)*2.,(j%4-1.5)*2.),270) for j in range(8)]
FI_=[dict(who=f'o{j}',at=.1*j,strike=f'g{j}') for j in range(4)]+[dict(who=f'g{j}',at=.3+.1*j,strike=f'o{j}') for j in range(4)]
AW=[GU(-14905.,398.,90)]
line(r,T,'g5',.6, sh(0,spot(BX,BY,132,15,20,3.4,58),dict(distance=12.),OA+HA,BUR(),act=FI_,shake=.8,tt='THE BIGGEST WAR',ts=108,tc=RE,tw='biggest'),
  sh('with',at('o1',9.,92,1.2,56,(-1.,0,1.6)),dict(distance=7.),OA,BUR(),act=[em(f'o{j}',.1*j,4) for j in range(8)],tt='ONE BATTLE AWAY',ts=106,tw='one'),
  sh('he',at('u',9.,270,1.4,56,(0,0,1.6)),dict(distance=10.),[GU(BX,BY,90)]+[dict(g,who=f'c{j}') for j,g in enumerate(ranks(6,BX,BY,90,DW,row=3))],BUR(),path=goes([GU(BX,BY,90)]+[dict(g,who=f'c{j}') for j,g in enumerate(ranks(6,BX,BY,90,DW,row=3))],90,3.),tt='HE LEFT',ts=150,tc=GR,tw='left'),
  sh('he:3',spot(-15010,250,14,90,60,20,58),dict(distance=70),scene=DRA(exposure=1.25),tt='ON A BOAT',ts=150,tw='boat'))
OD=[orc(j,*pt(BX,BY,90,-1.4-(j//4)*2.,(j%4-1.5)*2.),90+50*j) for j in range(8)]
line(r,T,'g6',.5, sh(0,at('o1',11.,92,3.4,56,(1.,0,1.)),dict(distance=9.),OD+[man(j,*pt(BX,BY,90,-5.6,(j-1.5)*2.),90) for j in range(4)],BUR(),act=kn(OD,7)+[em(f'g{j}',.1*j,4) for j in range(4)],tt='THE HORDE LOST',ts=116,tc=RE,snd=('boom',-1)),end=lambda r:r.t+.5)
line(r,T,'g7',.5, sh(0,at("u's head",2.7,34,.05,44,(0,0,-.05)),dict(distance=2.1),[GU(DX,DY,30)],DN(),light=FE('u',.8)),
  sh('to',spot(-820,-5200,2,60,90,8,56),dict(distance=48.),scene={**HOLD,'exposure':1.1,'minute':1110},tt='THE MIDDLE OF THE SEA',ts=90),
  sh('he:2',spot(-14640,-20,14,160,140,40,58),dict(distance=130,height=26),scene=DRA(exposure=1.2,minute=1140),shake=1.,tt='AN ISLAND',ts=150,tw='island'),
  sh('because',spot(IX,IY,IZ+9,56,IA,6.,58),dict(distance=42.),scene=DM_,tt='A TOMB',ts=160,tc=PU,tw='tomb'),
  sh('and',at('M',12.,34,-1.,54,(0,0,4.6)),dict(distance=8.),[MA(DX,DY,30)],DN(),light=RD('M',.9),tt='"A GOD IS INSIDE"',ts=104,tc=RE,tw='god'))
UD=GU(*pt(IX,IY,IA,10.,0),IA+180,IZ)
XX=[m1(f'x{j}',(169,5048,9017)[j%3],*pt(IX,IY,IA,2.2*(j%2)-2.,(j-2.5)*2.6),IA,(1.,1.3,1.3)[j%3],IZ) for j in range(6)]
line(r,T,'g8',.55, sh(0,at('u',8.6,IA+4,1.,56,(0,0,1.8)),dict(distance=7.),[UD],{**DM_,'exposure':2.7},path=go2(UD,IA+180,1.6),light=FE('u',.9)),
  sh('the:2',spot(IX,IY,IZ+7,46,IA,4.,58),dict(distance=36.),scene=DM_,tt='NOT HOME',ts=150,tw='home'),
  sh('but',at('x2',13.,IA+4,.4,58,(0,0,2.6)),dict(distance=9.6),XX,DM_,act=[em(f'x{j}',.4+.1*j,15) for j in range(6)],light=[lamp('x2',(3.,.9,.5),(5.,0,4.),18.)],shake=.5,tt='EVERYBODY ELSE WAS',ts=94,tc=RE))
U2=GU(*pt(IX,IY,IA,6.,0),IA+180,IZ)
line(r,T,'g9',.45, sh(0,at('u',13.5,IA+60,2.4,58,(0,0,1.8)),dict(distance=11.),[U2]+XX[1:5],DM_,act=[dict(who=f'x{j}',at=.05*j,strike='u') for j in (1,2,3,4)]+[dict(who='u',at=.9,stand=7)],light=[lamp('u',(3.,.9,.5),(1.,1.,3.),12.)],shake=1.,snd=('boom',-1)),
  sh('he',spot(DX,DY,24,110,205,10,58),dict(angle=212,distance=96),scene=DRA(),tt='TWO WORLDS',ts=136,tc=RE,tw='two'),
  sh('for',spot(IX,IY,IZ+5,34,IA+12,5.,58),dict(distance=40.),[dict(U2)],DM_,act=[dict(who='u',at=-3.,stand=7)],tt='AN EMPTY ROOM',ts=116,tw='empty'))
line(r,T,'g10',.6, sh(0,at('u',4.4,IA+20,1.8,50,(0,0,.4)),dict(distance=3.4),[U2],{**DM_,'from':6.,'exposure':2.7},act=[dict(who='u',at=-3.,stand=7)],light=FE('u',.9),tt='NOT THE END',ts=126),
  sh('because',at("u's head",1.9,40,.3,46,(0,0,-.02)),dict(distance=1.5),[GU(DX,DY,30)],DN(minute=60),light=FE('u',2.2),tt='HIS SKULL',ts=150,tc=GR,tw='skull'),
  sh('and:2',at('I',6.4,60,.2,52,(0,0,1.7)),dict(distance=4.8),[IL(PX,PY,60)],PTH,light=VI(b=.8),tt='AN ELF',ts=150,tc=PU,tw='elf'),
  sh('and:3',at('I',7.6,60,-.7,54,(0,0,2.)),dict(distance=5.2),[ID(PX,PY,60)],PTH,act=[em('I',.3,15)],light=VI(b=1.4),shake=.7,tt='GREW WINGS',ts=130,tc=GR,tw='grew',snd=('boom',-1)))
line(r,T,'g11',.55, sh(0,at("I's head",3.,66,-.1,46,(0,0,-.1)),dict(distance=2.),[ID(PX,PY,60)],PTH,light=VI(b=1.3),tt='ONE MORE MONSTER',ts=102,tc=GR,tw='one'),
  sh('and',at('o1',8.,30,.8,54,(-.6,0,1.4)),dict(distance=6.4),HO[:8],DRA(),tt='AND THE ORCS?',ts=116),
  sh('they',at('T',4.6,94,.1,48,(0,0,1.8)),dict(distance=3.5),[TL(BX,BY,90)],BUR(minute=1150),act=[em('T',.4,2)],tt='STILL SORRY',ts=136,tw='sorry'),end=lambda r:r.t+1.5)
music(r,0,22,'ga',-10,.1,1.); music(r,22,16,'gb',-11); music(r,38,12,'gc',-12); music(r,50,24,'gb',-10); music(r,74,r.end-74,'gd',-9,.6,1.6)
r.write()
