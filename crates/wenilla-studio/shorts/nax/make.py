import sys; sys.path.insert(0,'.')
from deep import *
r=begin('nax'); T=titles(r)
mus(na=r'ZoneMusic\Naxxramas\NaxxramasFrostwyrm2',nb=r'Musical Moments\haunted\haunted01',nc=r'Musical Moments\gloomy\gloomy02',nd=r'Musical Moments\battle\battle05')
fx(bell=r'Doodad\BellTollHorde')
IC='60C0FF'; GR='60FF80'; RE='FF5040'
SKY=spot(2510,-3644,190,190,60,-40,58); EVE={**OUT,'exposure':1.2,'minute':1180}
H=['Pippa','Lens']; 
CF=lambda j,x,y,yaw: m1(f'c{j}',(3004,9758,14698)[j%3],x,y,yaw,1.)
GH=lambda j,x,y,yaw: g1(f'z{j}',('Diseased Ghoul','Marauding Skeleton','Diseased Ghoul')[j%3],(P8,P9,P8)[j%3],x,y,yaw)
SX,SY=1450.,-3690.; VI=['Old Man Heming','Harold Raims','Whit Wantmal','Christoph Walker','Hin Denburg']
v_=lambda n,i,x,y,yaw: g1(n,i,P9,x,y,yaw)
NI={**OUT,'exposure':1.6,'minute':1200}
r.t=.2
line(r,T,'n0',.5, sh(0,SKY,dict(distance=150,height=-30),scene=EVE,tt='NAXXRAMAS',ts=140,tc=IC),
  sh('it',at('c',19.,60,.6,54,(0,0,4.6)),dict(distance=15.),[m1('c',16137,2756,-3098,60,1.,268.)],NX('teacher',hide=H+['Instructor Razuvious','Deathknight Understudy']),tt='IS A FACTORY',ts=130,light=WRM('c',1.2,(3.,1.,5.),14.)),
  sh('and',SKY,dict(distance=130,height=-20),scene=EVE,tt='4 THINGS',ts=150))
line(r,T,'n1',.4, sh(0,at("Anub'Rekhan",29.,180,.6,54,(0,0,4.6)),dict(distance=24.),scene=NX('anub'),tt='1  SPIDERS',ts=140,light=ICEL("Anub'Rekhan",1.6,(6.,2.,7.),20.)),
  sh('there',at('c0',11.,190,1.6,56,(-1.,0,1.8)),dict(distance=8.),ranks(7,WX,WY,210,CF,sp=3.4,back=3.4,row=3),SNW(),light=ICEL('c0')),
  sh('the:2',at('z2',10.,168,2.6,56,(2.5,-.5,1.6)),dict(distance=8.),[CF(j,WX+5.5,WY-4.6+4.*j,180) for j in range(3)]+[GH(j,WX-1.5,WY-4.5+2.2*j,0) for j in range(5)],SNW(),act=[dict(who=f'z{j}',at=.2+.3*j,strike=f'c{j%3}') for j in range(5)]+[dict(who=f'c{j}',at=.1+.4*j,strike=f'z{j}') for j in range(3)],shake=.35,tt='FOR YEARS',tw='years',te=1.4),
  sh('now',at("Anub'Rekhan",25.,196,.2,50,(0,0,5.2)),dict(distance=19.),scene=NX('anub'),light=ICEL("Anub'Rekhan",1.6,(6.,2.,7.),20.),tt='WORK FOR HIM',tc=IC,tw='him'))
line(r,T,'n2',.35, sh(0,at('Maexxna',36.,124,2.,54,(0,0,5.4)),dict(distance=28.),scene=NX('mother'),light=ICEL('Maexxna',1.8,(8.,2.,9.),24.),tt='THE MOTHER',tw='mother'),
  sh('she',at('Maexxna',18.,124,.2,50,(-3.,4.4,3.)),dict(distance=13.),scene=NX('mother'),light=ICEL('Maexxna',1.8,(9.,2.,7.),24.)))
HG=m1('h',16309,2795,-3709,35,1.,277.); NO=m1('n',16590,2684,-3490,120,1.,262.)
line(r,T,'n3',.4, sh(0,fr('n',120,6.6,-12,.3,52,1.4),dict(distance=4.8),[NO],NX('noth',hide=H+['Noth the Plaguebringer']),light=ICEL('n',1.1),tt='2  PLAGUE',ts=140,tc=GR),
  sh('heigan',fr('h',35,7.6,10,.2,52,1.6),dict(distance=5.4),[HG],NX('heigan',hide=H+['Heigan the Unclean']),light=GRN('h',.7)),
  sh('so',at('v1',6.4,186,1.2,54,(.6,0,1.)),dict(distance=5.),[v_(f'v{j}',VI[j],SX+1.4*(j//3),SY-2.+2.*(j%3)+(.8 if j>2 else 0),180) for j in range(5)],{**NI,'minute':720},act=[em(f'v{j}',.1*j,7) for j in range(5)],tt='THE BREAD',tw='bread'))
line(r,T,'n4',.4, sh(0,at('Loatheb',27.,91,.6,54,(0,0,5.)),dict(distance=21.),scene=NX('loatheb'),light=GRN('Loatheb',1.1,(6.,2.,7.),20.),tt='LOATHEB',tc=GR,act=[em('Loatheb',.4,15)]))
RZ=lambda: m1('t',16582,2756,-3098,60,1.,268.)
DKS=[g1(f'k{j}','Deathknight',P8,*pt(2756,-3098,60,2.6+1.6*(j//2),(-1.9,1.9)[j%2]),(240+(-20,20)[j%2])%360,268.5) for j in range(4)]; TH_=NX('teacher',hide=H+['Instructor Razuvious','Deathknight Understudy'])
line(r,T,'n5',.4, sh(0,fr('t',60,8.,0,.3,52,1.5),dict(distance=5.6),[RZ()],TH_,light=ICEL('t',.6),tt='3  SOLDIERS',ts=140),
  sh('he',fr('t',60,3.6,8,.1,46,1.7),dict(distance=2.8),[RZ()],TH_,light=ICEL('t',.5),tt='HE IS A TEACHER',ts=100,te=1.5),
  sh('all',fr('t',60,8.4,206,2.,56,1.3,lf=2.4),dict(distance=7.),[RZ()]+DKS,TH_,act=[em('t',.3,1)],light=ICEL('t',.7,(2.,1.4,4.),13.)),
  sh('he:3',fr('t',60,9.6,84,1.,54,1.2,lf=1.2),dict(distance=8.),[RZ(),g1('k0','Deathknight',P8,*pt(2756,-3098,60,2.4,0),240,268.5)],TH_,act=[dict(who='t',at=.2,strike='k0'),dict(who='k0',at=.7,stand=7)],shake=.4,light=ICEL('t',.7,(2.,1.4,4.),13.),tt='ON THEM',tw='them',tc=RE))
line(r,T,'n6',.5, sh(0,at('Sir Zeliek',13.,315,1.,54,(0,0,1.8)),dict(distance=9.5),scene={**N4,'exposure':1.5,'hide':H},light=ICEL('Sir Zeliek',1.,(3.,-1.,4.),13.),tt='THE FOUR HORSEMEN',ts=92,tc=IC,snd=('bell',-4)))
PW=lambda: m1('p',16174,3308,-3232,352,1.,294.); PR=NX('patch',hide=H+['Patchwerk'])
WOM=[v_(f'v{j}',VI[j],SX+1.4*(j//3),SY-2.+2.*(j%3)+(.8 if j>2 else 0),180) for j in range(5)]
line(r,T,'n7',.4, sh(0,fr('p',352,13.,14,.3,54,2.),dict(distance=9.),[PW()],PR,light=GRN('p',.7,(3.,2.,5.),13.),tt='4  MONSTERS',ts=136,tc=RE),
  sh('they',fr('p',352,4.6,-8,.2,46,2.6),dict(distance=3.6),[PW()],PR,light=WRM('p',.9,(3.,1.,3.),9.)),
  sh('from',at('v1',7.,186,.8,54,(.6,0,1.1)),dict(distance=5.2),WOM,NI,light=[lamp('v1',(2.4,1.8,1.2),(-2.,0,2.6),9.)],tt='WHO HAD NAMES',ts=104,tw='names'),
  sh('patchwerk',fr('p',352,11.,0,.1,52,2.),dict(distance=7.),[PW()],PR,act=[em('p',.2,4)],light=GRN('p',.7,(3.,2.,5.),13.),tt='PATCHWERK'),
  sh('the',at('Gluth',30.,219,.6,54,(0,0,4.6)),dict(distance=24.),scene=NX('dog'),light=WRM('Gluth',1.4,(5.,2.,6.),18.),tt='GLUTH',ts=140))
TD=at('Thaddius',32.,224,.4,54,(0,0,7.)); TL_=[lamp('Thaddius',(6.,9.,6.),(10.,2.,13.),34.)]
line(r,T,'n8',.5, sh(0,TD,dict(distance=23.),scene=NX('big'),light=TL_,tt='THADDIUS',tw='big'),
  sh('if',spot(3280,-3480,288,11,20,1.4,60),dict(angle=36),scene=NX('anub',hide=H+["Anub'Rekhan",'Crypt Guard'])),
  sh('that',at('Thaddius',15.,224,-1.,46,(0,0,11.6)),dict(distance=11.),scene=NX('big'),light=TL_),
  sh('he',at('v1',4.4,186,.2,50,(0,0,1.3)),dict(distance=3.4),WOM[:3],NI,light=[lamp('v1',(1.,2.,3.4),(-2.,0,2.6),9.)],tt='AND CHILDREN',tw='children',tc=RE,ts=110))
FL={**NFR,'exposure':.85,'hide':H}
line(r,T,'n9',.4, sh(0,spot(2756,-3098,271,17,60,3.,58),dict(angle=82),scene=TH_),
  sh('and',spot(KX,KY,KZ+7.,30.,168,1.,56),dict(distance=22.),scene=KT_,tt='THE OFFICE',tw='office',ts=130,tc=IC))
SP=lambda x,y,yaw,z=0,n='s',m=16033: m1(n,m,x,y,yaw,1.,z)
AZ=lambda n='b': m1(n,11460,WX+4,WY+2,250); DV=lambda x,y,yaw,n='P': g1(n,'Dravek',P10,x,y,yaw,without=[0],look=[3,0,5,5,0])
line(r,T,'n10',.4, sh(0,spot(3522,-5237,146,44,0,3.,58),dict(distance=33.,angle=-14),scene=FL,tt='SAPPHIRON',tc=IC),
  sh('he',fr('b',250,28.,12,3.,54,5.),dict(distance=21.),[AZ()],SNW(minute=720),tt='BLUE',ts=150,tc='4080FF',tw='blue'),
  sh('then',fr('P',30,17.,192,2.6,56,3.4,lf=5.),dict(distance=14.),[DV(WX-6.5,WY-1.7,30),{**AZ(),'yaw':230}],SNW(),act=[dict(who='P',at=.3,strike='b'),dict(who='b',at=1.,stand=7)],shake=.4,light=ICEL('P'),tt='ARTHAS'),
  sh('and',spot(3522,-5237,150,26,180,3.,58),dict(distance=20.,angle=172),scene=FL,shake=.4,tt='THE JOB',tw='job',tc=IC))
KT=g1('KT',"Kel'Thuzad",P8,KX,KY,168,KZ,scale=2.8); CAT=g1('Cat','Mr. Bigglesworth',P11,3737.,-5111.,160,KZ,scale=1.7); KQ={**KT_,'hide':["Kel'Thuzad",'Lens','Pippa']}
line(r,T,'n11',.5, sh(0,at('KT',21.,168,.4,52,(0,0,5.4)),dict(distance=14.),[KT],KQ,tt='THE MANAGER',tc=IC,ts=116,tw='manager'),
  sh('he',at('Cat',5.4,152,.5,46,(0,0,.6)),dict(distance=3.3),[CAT,KT],KQ,light=[lamp('Cat',(5.,4.6,4.6),(1.5,.8,1.4),8.)],tt='MR. BIGGLESWORTH',ts=92,tw='cat'),end=lambda r: r.t+1.3)
music(r,0,18,'na',-10,.1,1.); music(r,18,20,'nb',-10); music(r,38,24,'nc',-10); music(r,62,r.end-62,'na',-9,.6,1.4)
for g_,m_ in ((1.9,'big'),(1.45,'dog'),(1.3,'loatheb')): lift(r,[NX(m_)],g_)
r.write()
