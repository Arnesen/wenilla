import sys; sys.path.insert(0,'.')
from deep import *
r=begin('family'); T=titles(r)
mus(fa=r'Musical Moments\haunted\haunted02',fb=r'Musical Moments\battle\battle06',fc=r'Musical Moments\gloomy\gloomy02',fd=r'Musical Moments\battle\battle02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF5040'; PU='C080FF'; GO='FFD060'
KEP={**OUT,'exposure':1.25,'hide':['Highlord Bolvar Fordragon','Lady Katrana Prestor','Anduin Wrynn','Stormwind Royal Guard','Lens','Pippa']}; LX,LY,LZ=-8447.,338.,122.
P_=lambda x=LX,y=LY,yaw=125,z=LZ: m1('p',8769,x,y,yaw,1.,z)
NN_={**TK('bwl','throne'),'exposure':1.7,'hide':['Pippa','Lens']}
LA_={**TK('lair','lair'),'exposure':1.5,'hide':['Pippa','Lens']}
NE=lambda yaw=90,n='n': m1(n,12869,BX,BY,yaw)
DG=lambda n,m,x,y,yaw: m1(n,m,x,y,yaw)
FOUR=((2718,'RED'),(11460,'BLUE'),(2717,'GREEN'),(2719,'BRONZE'))
r.t=.2
line(r,T,'f0',.45, sh(0,fr('p',125,4.6,0,.1,48,1.6),dict(distance=3.2),[P_()],KEP,tt='THIS LADY',ts=130,te=1.3),
  sh('her',spot(-7588,-1262,485,15,35,1.,54),dict(distance=11.),scene=NN_,tt='HER BROTHER',ts=120),
  sh('and',at('n',24.,96,.4,54,(0,0,6.4)),dict(distance=17.),[NE()],BUR(),act=[em('n',.2,15)],shake=.5,tt='THEIR FATHER',ts=120,tc=RE,snd=('bell',-3)))
line(r,T,'f1',.5, sh(0,spot(-5,-217,-82,42,180,3.,56),dict(distance=33.),scene=LA_,tt='THE WORST FAMILY',ts=108,tc=RE))
line(r,T,'f2',.5, sh(0,at('n',30.,80,1.6,54,(0,0,5.4)),dict(distance=23.),[NE()],BUR(),tt='THE FATHER',ts=140),
  sh('the:2',at('t0',22.,100,1.4,54,(3.,0,4.4)),dict(distance=18.),[TT(0,BX+6,BY-3,90,1.),NE()],BUR(),tt='FROM THE TITANS',ts=104),
  sh('and:2',spot(5462,-3512,1660,300,178,20,58),dict(distance=250),scene=GRV,tt='THE EARTH',ts=136,tc='60FF80'))
line(r,T,'f3',.55, sh(0,spot(-8579,1986,112,58,217,-1,50),dict(distance=44.),scene=EY,tt='BURIED GODS',ts=126,tc=PU),
  sh('and',at("n's head",13.,96,-.6,48,(0,0,-.6)),dict(distance=9.),[NE()],BUR(minute=1200),light=[lamp('n',(3.,1.,4.),(9.,2.,8.),24.)],tt='THEY TALKED',ts=126,tc=PU,tw='talk'))
t4=line(r,T,'f4',.5, sh(0,at('n',22.,60,.6,52,(0,0,5.4)),dict(distance=17.),[NE()],BUR()),
  sh('he:2',at('d1',44.,90,4.,58,(-5.,0,4.)),dict(distance=38.),[DG(f'd{j}',m,*pt(BX,BY,90,(-9.,0,-1.,-10.)[j],(-9.,-4.6,5.4,10.)[j]),90) for j,(m,_) in enumerate(FOUR)],BUR()),
  sh('and',at('d1',30.,90,1.,54,(0,0,5.)),dict(distance=24.),[DG('d1',2718,BX,BY,90)],BUR(),tt='A PART OF THEIR POWER',ts=88,tc=GO))
r.add('picture',at=r.word('f4','golden',t4),until=r.word('f4','he:2',t4)-.05,file='../props/item/disc.png',x=.5,y=.2,width=.26)
line(r,T,'f5',.55, sh(0,at('n',26.,96,.4,54,(0,0,6.)),dict(distance=19.),[NE()],BUR(minute=1140),act=[em('n',.1,15)],shake=.9,light=RD('n',1.2,(9.,2.,9.),26.),snd=('boom',-1)),
  sh('the',at('d1',34.,250,5.,56,(0,0,2.)),dict(distance=28.),[DG(f'd{j}',(11460,1687,11460)[j],WX-8.*(j>0),WY+(0,-14.,14.)[j],210) for j in range(3)],SNW(),act=[fall(f'd{j}') for j in range(3)],tt='THE BLUE DRAGONS',ts=100,tc='60A0FF'),
  sh('and',at('n',22.,84,-.4,52,(0,0,6.6)),dict(distance=14.),[NE()],BUR(minute=1200),light=RD('n',1.2,(9.,2.,9.),26.),shake=.5,tt='DEATHWING',ts=150,tc=RE,tw='deathwing',snd=('bell',-2)))
line(r,T,'f6',.5, sh(0,spot(-7588,-1262,485,17,35,1.4,54),dict(distance=13.),scene=NN_,tt='THE SON',ts=150),
  sh('nefarian',spot(-7588,-1262,484.5,8.,30,.2,48),dict(distance=6.),scene=NN_,tt='NEFARIAN',ts=150,tc=RE),
  sh('he',spot(-7450,-1100,310,370,200,45,45),dict(distance=400),scene=BUR(),tt='BLACKROCK',ts=130),
  sh('and',spot(-7572,-1088,418,30,80,4.,58),dict(distance=22.),scene=B2('eggs',exposure=1.7),tt='A BETTER DRAGON',ts=106,tw='better'))
line(r,T,'f7',.5, sh(0,spot(-5,-217,-82,40,180,3.,56),dict(distance=30.),scene=LA_,tt='THE DAUGHTER',ts=126),
  sh('onyxia',spot(-22,-217,-82,20,180,2.,50),dict(distance=15.),scene=LA_,tt='ONYXIA',ts=160,tc=PU),
  sh('she:2',at('g1',8.,125,.8,54,(0,0,1.5)),dict(distance=6.6),[{**g1(f'g{j}','Stormwind Royal Guard',P7,*pt(LX,LY,125,-.6,-3.+2.*j),125,LZ)} for j in range(4)],KEP),
  sh('she:3',fr('p',125,6.4,10,.5,52,1.4),dict(distance=5.2),[P_()],KEP,tt='A DRESS',ts=140,tw='dress'),
  sh('and:2',fr('p',125,5.8,40,.5,52,1.5,lf=.3,ls=1.),dict(distance=4.8),[P_(),g1('K','Varian Wrynn',P7,*pt(LX,LY,125,.5,2.),125-35,LZ)],KEP,act=[em('p',.2,1)],gaze=[look('p','K')],tt='ADVICE',ts=140,tw='advice'))
line(r,T,'f8',.55, sh(0,fr('p',125,7.,0,.6,54,1.5,ls=1.),dict(distance=8.6),[P_()],KEP,tt='MISSING',ts=150,tw='missing'),
  sh('and',at("p's head",2.4,129,.02,44,(0,0,-.05)),dict(distance=1.7),[P_()],KEP,act=[em('p',.9,11)],light=RD('p',.4,(1.6,1.,2.),7.)))
PT=[g1('Me','Maren',C5,0,0,0,without=[0]),g1('p2','Perrin',C5,0,0,0),g1('p3','Morgan',C5,0,0,0)]
def party(x,y,yaw,z): return [{**g,'place':[*pt(x,y,yaw,-(i>0)*1.4,(0,2.2,-2.2)[i]),z],'yaw':yaw,'ground':False,'floor':True} for i,g in enumerate(PT)]
line(r,T,'f9',.5, sh(0,spot(-7580,-1256,481,17,35,2.4,56),dict(distance=14.),party(-7576.,-1253.5,215,477.),NN_),
  sh('you:2',spot(-22,-217,-83,26,205,3.,56),dict(distance=21.),scene=LA_,shake=.5),
  sh('and',spot(-9050,440,102,44,232,6.,56),dict(distance=36.),scene={**OUT,'exposure':1.2,'minute':720},tt='OVER THE GATE',ts=116,tw='over'))
line(r,T,'f10',.6, sh(0,at('Me',4.4,90,3.4,52,(0,0,.6)),dict(distance=5.,height=9.),[g1('Me','Maren',C5,BX,BY,90,without=[0])],BUR(minute=1200),tt='UNDER YOUR FEET',ts=106,tw='under'),
  sh('he',at("n's head",16.,86,-.6,48,(0,0,-.8)),dict(distance=11.),[NE()],BUR(minute=1260,exposure=1.),light=RD('n',.7,(10.,2.,6.),22.)))
line(r,T,'f11',.4, sh(0,at("n's head",9.,96,-.4,44,(0,0,-.5)),dict(distance=6.6),[NE()],BUR(minute=1260,exposure=1.),light=RD('n',.7,(10.,2.,6.),22.),tt='LISTENING',ts=140,tc=RE,snd=('bell',-3)),end=lambda r: r.t+1.8)
music(r,0,18,'fa',-10,.1,1.); music(r,18,20,'fc',-10); music(r,38,20,'fb',-12); music(r,58,r.end-58,'fa',-9,.6,1.8)
r.write()
