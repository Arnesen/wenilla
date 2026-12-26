import sys; sys.path.insert(0,'.')
from deep import *
r=begin('dream'); T=titles(r)
mus(da=r'Musical Moments\haunted\haunted01',db=r'Musical Moments\mystery\mystery05-zone',dc=r'Musical Moments\gloomy\gloomy02',dd=r'Musical Moments\battle\battle02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
GR='60FF80'; PU='C080FF'; RE='FF5040'; BL='60C0FF'
G=lambda **k:{**OUT,'exposure':1.35,'minute':720,**k}; H=lambda **k:{**HOLD,'exposure':1.35,'minute':720,**k}
MO=lambda **k:H(exposure=1.45,**k); MX,MY=7900.,-2580.                       # Moonglade stands for the Emerald Dream
DS=dict(y=(15364,-10422,-420,180,183,G),l=(15365,712,-3998,180,184,G),e=(15366,-2920,1912,160,162,H),t=(15363,3115,-3690,330,330,H))   # model, where, which way, the camera's side, the scene
def dr(k,sc=1.2,n='D'): m,x,y,yaw,_,_=DS[k]; return m1(n,m,x,y,yaw,sc)
def ds(w,k,d,h=1.,lz=9.,off=0,sc=1.2,to=None,g=(),mi=720,ex=1.35,**kw):
    m,x,y,yaw,ca,S_=DS[k]; return sh(w,at('D',d,ca+off,h,56,(0,0,lz)),to or dict(distance=d*.8),[dr(k,sc)]+list(g),S_(minute=mi,exposure=ex),**kw)
def port(w,k,d,h,z,**kw):   # the door without a dragon
    m,x,y,yaw,ca,S_=DS[k]; q=pt(x,y,yaw,-30,0); return sh(w,spot(q[0],q[1],z,d,ca,h,56),dict(distance=d*.8),scene=S_(),**kw)
YS=lambda sc=1.1,yaw=0: m1('Y',2717,MX,MY,yaw,sc)
EL_=lambda x,y,yaw,n='E',i='Faelan',f=C6: g1(n,i,f,x,y,yaw,without=[0])
r.t=.2
line(r,T,'d0',.5, ds(0,'y',30,tt='FOUR DRAGONS',ts=126,te=2.),ds('dragons','l',30,tt=None),ds('not','e',30),
  ds('that','t',36,to=dict(distance=22.),act=[em('D',.2,15)],shake=.4,tt='NOT AWAKE',ts=130,tc=PU,snd=('bell',-3)))
line(r,T,'d1',.5, sh(0,spot(-10362,-420,70,58,182,2.,54),dict(distance=44.),scene=G(minute=1000)),
  sh('the',spot(7600,-2300,460,120,220,20,58),dict(angle=212,distance=104),scene=MO(),tt='THE EMERALD DREAM',ts=100,tc=GR),
  sh('it',spot(5462,-3512,1660,300,178,20,58),dict(distance=250),scene=H(),tt='OUR WORLD, UNTOUCHED',ts=88,tc=GR,tw='world'),
  sh('no',spot(-11830,1250,8,60,90,14,58),dict(distance=48),scene=G(exposure=1.1)),
  sh('no:2',spot(-9050,440,102,44,232,6,56),dict(distance=36),scene=G(exposure=1.1),tt='NO CITIES',ts=136),
  sh('no:3',at('Me',4.4,90,.2,50,(0,0,1.6)),dict(distance=3.5),[g1('Me','Maren',C5,3165,-3735,90,without=[0])],H(),tt='NO YOU',ts=160,tc=RE))
line(r,T,'d2',.5, sh(0,at('Y',30.,4,2.,56,(0,0,8.)),dict(distance=22.),[YS()],MO(),tt='YSERA',ts=170,tc=GR,tw='ysera'),
  sh('who',at("Y's head",11.,20,.6,50,(0,0,-.4)),dict(distance=8.),[YS()],MO(),act=[dict(who='Y',at=-3.,stand=3)] if False else [],tt='EYES CLOSED',ts=122,tw='eyes'),
  sh('she',at('Y',27.,46,6.,56,(0,0,6.)),dict(distance=22.,angle=36),[YS()],MO(),tt='WATCHING',ts=140,tc=GR,tw='watching'))
SL=[EL_(*pt(MX,MY,60,(j%2)*1.9,(j-1.5)*1.9),60+j*20,n=f'e{j}',i=('Faelan','Elaran')[j%2],f=(C6,C2)[j%2]) for j in range(4)]; asl=[dict(who=f'e{j}',at=-3.,stand=3) for j in range(4)]
line(r,T,'d3',.45, sh(0,at('M',11.4,60,-.4,52,(0,0,2.9)),dict(distance=8.4),[MF(MX,MY,60)],MO(),light=GRN('M',.5),tt='THE DRUIDS',ts=126,tc=GR,tw='druids'),
  sh('when',at('e1',7.,62,2.6,54,(0,-.4,.4)),dict(distance=5.8),SL,{**MO(),'from':6.},act=asl,light=GRN('e1',.7)),
  sh('some',at('e1',4.,120,1.6,50,(0,0,.3)),dict(distance=3.2),SL,{**MO(),'from':6.},act=asl,light=GRN('e1',.7),tt='1,000 YEARS',ts=130,tw='thousand'))
line(r,T,'d4',.6, sh(0,spot(7600,-2300,460,120,220,20,58),dict(distance=100,height=8),scene=MO(minute=1260),shake=.5,snd=('boom',-2)),
  sh('nobody',at('D',30.,330,1.,56,(0,0,8.)),dict(distance=25.),[dr('t')],H(minute=60,exposure=1.),tt='WHAT IS IT?',ts=126),
  sh('so',at("D's head",12.,330,.4,46,(0,0,-.4)),dict(distance=7.),[dr('t')],H(minute=60,exposure=1.),light=[lamp('D',(2.4,.8,3.6),(8.,2.,8.),26.)],shake=.5,tt='THE NIGHTMARE',ts=112,tc=PU,tw='nightmare'))
line(r,T,'d5',.5, sh(0,at('Y',29.,350,1.,56,(0,0,8.)),dict(distance=23.),[YS()],MO()),
  sh('that',at('Y',27.,6,2.4,58,(3.,0,5.4)),dict(distance=23.),[YS(.9),m1('a',15364,*pt(MX,MY,0,8,-5.4),0,.36),m1('b',15365,*pt(MX,MY,0,8,5.4),0,.36)],MO(),tt='SHE TRUSTED THEM',ts=100,tc=GR),
  ds('and','e',28,act=[em('D',.1,15)],shake=.5,tt='IT FOUND THEM FIRST',ts=94,tc=PU,mi=1230,ex=1.6))
SP=[m1(f's{j}',15399,*pt(-10422,-420,180,14+2.*(j%2),(j-1.5)*4.),180) for j in range(4)]
VX,VY=715.,-3985.
MU=[g1(f'k{j}',n,f,*pt(-2920,1912,160,13+1.6*(j%2),(j-1.5)*3.),40+70*j,without=[0]) for j,(n,f) in enumerate((('Perrin',C5),('Morgan',C5),('Belmar',P10),('Corvin',P10)))]
SH=[m1(f'x{j}',15367,*pt(3115,-3690,330,(0,-9,0)[j],(j-1)*9),330,.55) for j in range(3)]
line(r,T,'d6',.5, ds(0,'y',38,h=2.,lz=6.,g=SP,tt='YSONDRE',ts=150,tc=GR),
  ds('lethon','l',34,h=1.,lz=7.,g=[g1('Me','Morgan',C5,*pt(712,-3998,180,15,-1.5),0,without=[0,14]),m1('gh',15225,*pt(712,-3998,180,12.5,-1.5),0)],act=[em('D',.3,15),em('Me',.2,33)],tt='LETHON',ts=150,tc=RE,shake=.3),
  ds('emeriss','e',36,h=3.,lz=5.,g=MU,act=[dict(who=f'k{j}',at=-3.,stand=7) for j in range(4)],tt='EMERISS',ts=150,tc=GR),
  ds('and','t',34,tt='TAERAR',ts=150,tc=BL,tw='taerar'),
  sh('into',at('x1',44.,330,3.,58,(0,0,6.)),dict(distance=36.),SH,H(),act=[em(f'x{j}',.1+.15*j,15) for j in range(3)],shake=.5,tt='THREE',ts=170,tc=BL,tw='three'))
line(r,T,'d7',.5, sh(0,spot(-10395,-420,64,60,180,8.,56),dict(distance=44),scene=G(),tt='A DOOR',ts=150,tw='door'),
  sh('ashenvale',spot(3230,-3746,156,62,195,12.,56),dict(distance=54.),scene=H(),tt='ASHENVALE',ts=130,tc=PU),
  sh('feralas',spot(-2895,1903,54,60,162,3.,56),dict(distance=50.),scene=H(),tt='FERALAS',ts=140,tc='FFD100'),
  sh('the',spot(748,-3992,152,60,181,12.,56),dict(distance=52.),scene=G(),tt='THE HINTERLANDS',ts=106,tc=PU),
  sh('and:2',spot(-10395,-420,62,46,180,2.,56),dict(distance=37.),scene=G(minute=1240,exposure=2.),tt='DUSKWOOD',ts=140,tc=BL))
line(r,T,'d8',.5, ds(0,'y',32,sc=1.4,lz=8.),
  sh('in',at('D',46.,186,2.,56,(0,0,10.)),dict(distance=38.),[dr('y',1.4)],G(minute=1240,exposure=2.),act=[em('D',.2,15)],shake=.4),
  sh('behind',spot(-10555,-1165,30,42,270,9,58),dict(distance=32),scene=G(exposure=1.6),tt='THE SADDEST TOWN',ts=104,tw='saddest'),
  sh('she',at("D's head",13.,196,.6,50,(0,0,-.5)),dict(distance=10.),[dr('y',1.4)],G(minute=1240,exposure=2.),light=[lamp('D',(1.4,3.,1.2),(12.,3.,6.),28.)]),
  sh('she:2',spot(-10362,-420,70,40,180,0.,54),dict(distance=20.),scene=G(minute=1240,exposure=1.9),tt='A LEAK',ts=170,tc=PU,tw='leak'))
P_=pt(-2920,1912,160,17,0); HE=g1('Me','Maren',C5,*P_,340,without=[0]); RA=[g1(n,i,f,*pt(-2920,1912,160,18+a,b),340,without=[0]) for n,i,f,a,b in (('q1','Perrin',C5,0,-2.),('q2','Morgan',C5,1.4,2.2),('q3','Elaran',C2,2.,-4.4),('q4','Belmar',P10,2.4,4.6))]
line(r,T,'d9',.5, sh(0,at('D',34.,166,1.4,56,(-3.,0,5.6)),dict(distance=30.),[HE,dr('e')],H(),path=go2(g1('Me','Maren',C5,*pt(-2920,1912,160,22,0),340),340,2.6)),
  sh('you:2',at('Me',6.,200,1.6,52,(0,0,.5)),dict(distance=4.6),[HE,dr('e')],H(),act=[dict(who='Me',at=.4,stand=3)],light=GRN('Me',.7),tt='ZZZ',ts=170,tc=GR,tw='asleep'),
  sh('everybody',at('D',36.,162,2.4,56,(-3.,0,5.4)),dict(distance=31.),[dr('e')]+RA,H(),act=[dict(who=f'q{j}',at=.1*j,strike='D') for j in (1,2,3,4)]+[dict(who='D',at=.4,strike='q1')],shake=.4,tt='"BOSS ABILITY"',ts=110),
  sh('it',at("D's head",12.,170,.4,48,(0,0,-.5)),dict(distance=10.),[dr('e')],H()),
  sh('it:2',spot(*pt(-2920,1912,160,-46,2),64,44,162,0.,54),dict(distance=20.),scene=H(minute=1240,exposure=1.9),tt='AN INVITATION',ts=116,tc=PU,tw='invitation'))
DR=EL_(MX,MY,60,n='E')
line(r,T,'d10',.55, ds(0,'t',34,mi=60,ex=1.,to=dict(distance=26.),tt='STILL IN THERE',ts=114,tc=PU,tw='still'),
  sh('somewhere',spot(-10362,-420,70,44,180,0.,54),dict(distance=28.),scene=G(minute=60,exposure=1.6)),
  sh('so',at('E',5.,64,1.6,52,(0,0,.4)),dict(distance=4.),[DR],{**MO(),'from':6.},act=[dict(who='E',at=-3.,stand=3)],light=GRN('E',.6),tt='BE NICE',ts=150,tc=GR,tw='nice'),
  sh('and:2',at('E',4.,64,.6,50,(0,0,1.1)),dict(distance=3.1),[DR],{**MO(),'from':6.},act=[dict(who='E',at=-3.,stand=3),dict(who='E',at=1.3,stand=0)],light=GRN('E',.6),tt='SLOWLY',ts=140,tc=GR,tw='slowly'),end=lambda r:r.t+1.6)
music(r,0,18,'da',-10,.1,1.); music(r,18,20,'db',-11); music(r,38,18,'dd',-14); music(r,56,20,'dc',-10); music(r,76,r.end-76,'da',-9,.6,1.6)
r.write()
