import sys; sys.path.insert(0,'.')
from deep import *
r=begin('staff'); T=titles(r)
mus(ja=r'Musical Moments\haunted\haunted02',jb=r'Musical Moments\battle\battle05',jc=r'Musical Moments\gloomy\gloomy01')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF7030'; YE='FFD100'; WH='FFFFFF'; BL='60C0FF'
PIT=(838.,-831.); RX={**RAG,'exposure':1.05,'hide':['Majordomo Executus','Flamewaker Elite','Flamewaker Healer','Lens','Pippa']}
RG=lambda yaw=90,z=-231.: g1('R','Ragnaros',P8,*PIT,yaw,z,scale=.6)
HI=['Pippa','Lens','Garr','Firesworn','Baron Geddon','Golemagg the Incinerator','Core Rager','Molten Giant','Molten Destroyer','Firelord','Lava Surger','Ancient Core Hound','Core Hound','Lava Annihilator','Lava Elemental','Flamewaker']
MC=lambda m,**k:M2(m,**{**dict(exposure=1.9,hide=HI),**k})
RA_=('garr',690.,-515.,-212.,140); RB=('baron',748.,-995.,-176.,20); RC=('golem',805.,-998.,-205.,20)
def boss(w,room,model,name,d,lz,sc=1.,g=(),to=None,off=0,h=.6,n='X',c=YE,ex=1.9,**k):   # a boss in a room of the Molten Core, facing the camera
    m,x,y,z,a=room; return sh(w,at(n,d,a+off,h,54,(0,0,lz)),to or dict(distance=d*.76),[m1(n,model,x,y,a,sc,z)]+list(g),MC(m,exposure=ex),tt=name,**{**dict(ts=140,tc=c),**k})
FI=lambda w='X',b=1.: [lamp(w,(3.4*b,1.8*b,.8*b),(2.4,1.4,3.4),12.)]
def by(room,j,model,f,s,sc=1.,n='y'): m,x,y,z,a=room; return m1(f'{n}{j}',model,*pt(x,y,a,f,s),a,sc,z)
EMP=lambda x,y,yaw: g1('D','Emperor Dagran Thaurissan',P8,x,y,yaw)
def you(room,f=0.,yaw=0,n=4): m,x,y,z,a=room; return [g1(q,i,t,*pt(x,y,a,f-1.2*(j//2),(j%2-.5)*2.6+(.6 if j>1 else 0)),a+yaw,z,**k) for j,(q,i,t,k) in enumerate((('Me','Maren',C5,dict(without=[0])),('q2','Morgan',C5,dict(without=[0,14])),('q3','Perrin',C5,{}),('q4','Elaran',C2,{}))[:n])]
r.t=.2
line(r,T,'j0',.5, sh(0,at('R',40.,86,0.,54,(0,0,15.)),dict(distance=28.),[RG()],RX,act=[em('R',.2,15)],shake=.4,tt='MOLTEN CORE',ts=130,tc=RE),
  sh('it',spot(748,-982,-172,20,20,3.,58),dict(distance=16.),scene=MC('baron'),tt="IS SOMEBODY'S HOUSE",ts=98),
  sh('and',fr('Me',RB[4],7.6,0,.6,54,1.5,ls=1.3),dict(distance=6.),you(RB),MC('baron'),light=FI('Me',.8),tt='YOU KILLED THE STAFF',ts=94,tc='FF5040',snd=('bell',-3)))
line(r,T,'j1',.5, sh(0,spot(BX,BY,137,14,94,.8,46),dict(distance=9.),scene=BUR(minute=1150),tt='300 YEARS AGO',ts=126,tw='three'),
  sh('a:2',at('D',5.,94,.2,50,(0,0,1.5)),dict(distance=3.9),[EMP(BX,BY,90)],BUR(minute=1150),act=[em('D',.3,1)],light=WRM('D',.7),tt='A BAD IDEA',ts=136),
  sh('so',at('D',5.6,150,-.2,54,(0,0,1.7)),dict(distance=5.),[EMP(BX,BY,90)],BUR(minute=1200),act=[dict(who='D',at=.1,cast=686,takes=2.)],light=[lamp('D',(4.,1.4,.5),(1.6,1.,2.4),9.)],shake=.4),
  sh('and',at('R',46.,90,-2.,54,(0,0,16.)),dict(distance=34.),[RG()],RX,act=[em('R',.1,15)],shake=.8,tt='RAGNAROS',ts=150,tc=RE,snd=('boom',0)))
line(r,T,'j2',.5, sh(0,at('R',30.,84,-3.,50,(0,0,18.)),dict(distance=24.),[RG()],RX),
  sh('he:2',spot(BX,BY,139,14,94,-1.2,34),dict(distance=10.),scene=BUR(minute=1200),shake=1.6,tt='HE BROKE THE MOUNTAIN',ts=92,tc=RE,tw='broke'),
  sh('and',spot(*PIT,-218,60,90,14,58),dict(distance=46),scene=RX,tt='AND MOVED IN',ts=124,tw='moved'))
line(r,T,'j3',.5, sh(0,spot(690,-515,-205,24,140,4.,58),dict(distance=18.),scene=MC('garr'),tt='THE BASEMENT',ts=126),
  sh('and',spot(805,-998,-198,26,20,4.,58),dict(distance=19.),scene=MC('golem'),tt='EVERYBODY HAS A JOB',ts=94,tw='job'))
FW=[by(RC,j,md,-1.2*(j%2),(j-1.5)*2.6) for j,md in enumerate((13031,13030,13032,12030))]
line(r,T,'j4',.5, sh(0,fr('y1',RC[4],17.,0,1.,56,2.,ls=1.3),dict(distance=14.5),FW,MC('golem'),light=FI('y1'),tt='THE GUARDS',ts=136),
  boss('lucifron',RC,13031,'LUCIFRON',7.4,2.,light=FI()),boss('gehennas',RA_,13030,'GEHENNAS',7.4,2.,light=FI()),boss('shazzrah',RB,13032,'SHAZZRAH',7.4,2.,c=BL,light=FI()),boss('sulfuron',RC,12030,'SULFURON',9.4,2.6,light=FI()),
  sh('and',fr('y1',RC[4],17.5,10,2.,56,2.,ls=1.3),dict(distance=14.5),FW,MC('golem'),act=[em(f'y{j}',.3+.2*j,15) for j in range(4)],light=FI('y1'),tt='SINCE THE BEGINNING',ts=94,tw='since'))
line(r,T,'j5',.55, boss(0,RB,10193,'THE DOG',13.,2.6,act=[em('X',.3,15)],light=FI(),shake=.3,tw='dog',ts=160),
  sh('and',at('y1',12.,RB[4],1.,56,(0,0,1.4)),dict(distance=9.),[by(RB,j,10193,-1.*(j%2),(j-1)*2.7,.38) for j in range(3)],MC('baron'),light=FI('y1'),tt='AND HIS PUPPIES',ts=112,tw='puppies'))
line(r,T,'j6',.5, boss(0,RA_,12110,'GARR',11.,2.,light=FI()),boss('baron',RB,12129,'BARON GEDDON',11.,2.,ts=116,c=RE),
  sh('they',at('T',30.,208,1.6,54,(0,0,6.)),dict(distance=25.),[m1('T',14992,WX,WY,200,.25)],SNW(minute=720,exposure=.95),tt='A PRINCE',ts=150,tc=BL,tw='prince'),
  sh('and:2',at('X',13.,RA_[4],1.,56,(0,0,2.)),dict(distance=10.),[by(RA_,0,12110,0,-2.6,n='X') and m1('X',12110,*pt(690,-515,140,0,-2.6),140,1.,-212.),m1('y1',12129,*pt(690,-515,140,0,2.6),140,1.,-212.)] ,MC('garr'),tt='HALF EACH',ts=140,tw='half'))
G2=[by(RC,1,10193,1.2,-3.4,.42),by(RC,2,10193,1.2,3.4,.42)]
line(r,T,'j7',.5, boss(0,RC,11986,'GOLEMAGG',14.,3.4,g=G2,light=FI(b=.8)),
  sh('and',at('y1',6.,RC[4]+10,.4,54,(0,0,1.2)),dict(distance=4.8),G2[:1],MC('golem'),act=[em('y1',.4,15)],light=FI('y1',.8),tt='VERY LOYAL',ts=140))
MJ=lambda x,y,yaw,z=0,sc=1.15: g1('X','Majordomo Executus',P8,x,y,yaw,z,scale=sc)
RZ=RB; mj=lambda: MJ(RZ[1],RZ[2],RZ[4],RZ[3])
line(r,T,'j8',.55, sh(0,at('X',9.,RZ[4],.4,54,(0,0,2.8)),dict(distance=7.),[mj()],MC('baron'),light=FI(b=.8),tt='MAJORDOMO',ts=140,tw='majordomo'),
  sh('the',at("X's head",4.4,RZ[4]+4,.1,48,(0,0,-.2)),dict(distance=3.6),[mj()],MC('baron'),light=FI(b=.8),tt='THE BUTLER',ts=140,tw='butler'),
  sh('when',at('X',11.,RZ[4]+60,1.4,56,(0,0,2.)),dict(distance=9.),[mj()]+[dict(g,yaw=(RZ[4]+180)%360) for g in you(RZ,f=4.6)],MC('baron'),act=[dict(who=n,at=.1*j,strike='X') for j,n in enumerate(('Me','q2','q3','q4'))],light=FI(b=.9),shake=.4),
  sh('and:2',at('X',8.,RZ[4],.4,54,(0,0,2.6)),dict(distance=6.4),[mj()],MC('baron'),act=[em('X',.2,2)],light=FI(b=.8),tt='"I GIVE UP"',ts=130,tw='i'))
BU=lambda: MJ(843.,-811.,270,-228.5,2.)
line(r,T,'j9',.45, sh(0,spot(*PIT,-216,64,90,10,56),dict(distance=48),scene=RX,tt='DOWNSTAIRS',ts=140,tw='downstairs'),
  sh('and:2',at('X',14.,84,1.,56,(0,0,4.)),dict(distance=11.),[BU(),RG(z=-262.)],RX,act=[dict(who='X',at=.0,cast=11366,takes=2.)],shake=.4,tt='HE WAKES THE BOSS',ts=100,tc=RE,tw='wakes'))
line(r,T,'j10',.45, sh(0,at('R',26.,86,-3.,50,(0,0,19.)),dict(distance=18.),[RG()],RX,shake=.3),
  sh('and:2',at('R',34.,90,-4.,54,(0,0,17.)),dict(distance=22.),[RG()],RX,act=[em('R',.4,15)],shake=1.,tt='"TOO SOON!"',ts=140,tc=RE,tw='too',snd=('boom',0)),
  sh('and:3',at('X',15.,120,3.,58,(0,-3.,4.)),dict(distance=12.5),[BU(),RG()],RX,act=[dict(who='R',at=.1,strike='X'),dict(who='X',at=1.1,stand=7)],shake=.8,tt='ONE HIT',ts=160,tc='FF5040',tw='one'))
line(r,T,'j11',.5, sh(0,fr('Me',RB[4],8.,0,.6,54,1.5,ls=1.3),dict(distance=6.4),you(RB),MC('baron'),light=FI('Me',.8),tt='YOUR FIRST RAID',ts=112),
  sh('you',spot(748,-982,-172,18,20,3.,58),dict(distance=14.),scene=MC('baron'),tt='BROKE IN',ts=150,tw='broke'),
  sh('you:2',at('X',11.,RB[4]+30,2.,54,(0,0,1.2)),dict(distance=9.),[m1('X',10193,RB[1],RB[2],RB[4],.8,RB[3])],{**MC('baron'),'from':6.},act=[dict(who='X',at=-3.,stand=7)],light=FI(),tt='KILLED THE DOG',ts=118),
  sh('and',at('X',9.,120,2.4,54,(0,0,.8)),dict(distance=7.),[BU()],{**RX,'from':6.},act=[dict(who='X',at=-3.,stand=7)],tt='THE BUTLER GOT FIRED',ts=92,tc=RE,tw='fired'))
line(r,T,'j12',.55, sh(0,at('R',44.,88,0.,54,(0,0,15.)),dict(distance=36.),[RG()],RX),
  sh('you:2',at('X',7.,DX and 30,.6,54,(0,0,1.6)),dict(distance=5.4),[m1('X',12231,DX,DY,30,1.)],DRA(minute=1260,exposure=1.6),tt="YOU CAN'T KILL FIRE",ts=100,tc=RE),
  sh('you:3',at('R',24.,84,-3.,50,(0,0,19.)),dict(distance=36.,look=[0,0,16.]),[RG()],RX,tt='YOU SENT HIM HOME',ts=100,tw='sent'),end=lambda r:r.t+1.8)
music(r,0,18,'ja',-10,.1,1.); music(r,18,24,'jc',-11); music(r,42,24,'jb',-14); music(r,66,r.end-66,'ja',-10,.6,1.6)
r.write()
