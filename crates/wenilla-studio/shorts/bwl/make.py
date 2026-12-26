import sys; sys.path.insert(0,'.')
from deep import *
r=begin('bwl'); T=titles(r)
mus(ba=r'Musical Moments\gloomy\gloomy01',bb=r'Musical Moments\battle\battle02',bc=r'Musical Moments\haunted\haunted02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF5040'; GO='FFD060'; PU='C080FF'; GR='60FF80'
H=['Pippa','Lens']; HALL={**TK('bwl','hall'),'exposure':1.7,'hide':H}; TH_={**TK('bwl','throne'),'exposure':1.7,'hide':H}; VL={**TK('bwl','vael'),'exposure':1.7,'hide':H}
VX,VY,VZ,VA=-7484.,-1016.,408.6,270; NX,NY,NZ,NA=-7588.,-1262.,482.,35
FIVE=((2718,'RED','FF5040'),(11460,'BLUE','60A0FF'),(2717,'GREEN','60FF80'),(2719,'BRONZE','FFC060'),(8570,'BLACK','C0C0C0'))
def dr(j,x=BX,y=BY,yaw=90): return m1(f'd{j}',FIVE[j][0],x,y,yaw,1.)
def one(w,j): return sh(w,at(f'd{j}',24.,96,.6,54,(0,0,5.)),dict(distance=19.),[dr(j)],BUR(),tt=FIVE[j][1],ts=150,tc=FIVE[j][2])
CH=[14352,10094,10095]
def crowd(n,x,y,yaw): return [m1(f'c{j}',CH[(j*2)%3],*pt(x,y,yaw,-3.2*(j//5),(-6.4,-3.2,0,3.2,6.4)[j%5]+(j//5%2)*1.4),yaw,1.) for j in range(n)]
r.t=.2
line(r,T,'b0',.5, sh(0,at('Me',6.4,90,.7,54,(0,0,2.3)),dict(distance=5.2),[g1('Me','Maren',C5,BX,BY,270)],BUR(),tt='BLACKWING LAIR',ts=120,tc=RE),
  sh('it',spot(-7572,-1088,418,30,80,4.,58),dict(distance=23.),scene=B2('eggs',exposure=1.7),tt='AN EXPERIMENT',ts=122,tc=GO,snd=('bell',-4)))
line(r,T,'b1',.5, sh(0,at('d1',44.,90,4.,58,(-5.,0,4.)),dict(distance=38.),[dr(j,*pt(BX,BY,90,(-9.,0,-1.,-10.)[j],(-9.,-4.6,5.4,10.)[j])) for j in range(4)],BUR(),tt='FIVE KINDS',ts=140,tc=GO),
  one('red',0),one('blue',1),one('green',2),one('bronze~-.55',3),one('and',4),
  sh('nefarian',spot(NX,NY,484.5,9.,30,.3,48),dict(distance=7.),scene=TH_,tt='NEFARIAN',ts=150,tc=RE,te=1.3),
  sh('that',at('c2',13.,96,1.6,56,(0,0,1.4)),dict(distance=10.),crowd(10,BX,BY,90),BUR(),tt='ALL OF THEM',ts=136,tc=PU,tw='all'))
line(r,T,'b2',.5, sh(0,at('n',28.,92,1.2,54,(0,0,5.6)),dict(distance=22.),[m1('n',12869,BX,BY,90)],BUR(minute=1140),tt='HIS FATHER',ts=140,tc=RE),
  sh('it',at("n's head",13.,96,-.4,46,(0,0,-.5)),dict(distance=9.),[m1('n',12869,BX,BY,90)],BUR(minute=1140),light=RD('n',1.,(9.,2.,8.),24.)),
  sh('so',spot(NX,NY,485,17,35,1.4,54),dict(distance=13.),scene=TH_,tt='SECOND ATTEMPT',ts=116,tc=GO,tw='second'))
line(r,T,'b3',.5, sh(0,spot(-7572,-1088,418,30,80,4.,58),dict(distance=25.),scene=B2('eggs',exposure=1.7),tt='1  THE EGGS',ts=130,tc=GO),
  sh('and',spot(-7572,-1088,418,17,80,2.4,52),dict(distance=13.),scene=B2('eggs',exposure=1.9)),
  sh('somebody',spot(-7590,-1060,416,18,46,3.,56),dict(distance=14.),scene=B2('eggs',exposure=1.9),tt='THE ORB',ts=150,tc=PU,tw='orb'))
V=lambda: g1('V','Vaelastrasz the Corrupt',P11,VX,VY,VA,VZ,scale=.55)
VH={**VL,'hide':H+['Vaelastrasz the Corrupt']}
line(r,T,'b4',.5, sh(0,at('V',30.,262,2.,56,(0,0,4.)),dict(distance=24.),[V()],VH,tt='2  THE FRIEND',ts=124,tc=RE),
  sh('he',at("V's head",12.,276,-.6,50,(0,0,-.4)),dict(distance=9.),[V()],VH,tt='HE IS RED',ts=140,tc=RE,te=1.3),
  sh('and:2',at('V',26.,240,4.,56,(0,0,4.)),dict(distance=21.),[V()],VH,act=[em('V',.2,15)],shake=.7,snd=('boom',-3)),
  sh('he:3',at("V's head",10.,268,.4,46,(0,0,-.3)),dict(distance=7.6),[V()],VH,tt='"I AM SORRY"',ts=130,tc=GO,tw='sorry'))
line(r,T,'b5',.5, sh(0,spot(-7500,-960,452,24,30,3.,58),dict(distance=17.),scene=B2('hatch',exposure=1.7),tt='3  THE HALLWAY',ts=122,tc=GO),
  sh('this',spot(-7433,-924,470,26,236,3.,56),dict(distance=21.),scene=B2('bro',exposure=1.8)),
  sh('and',spot(-7358,-994,482,26,149,3.,56),dict(distance=21.),scene=B2('bro2',exposure=1.8),shake=.3,tt='AND HATCHING',ts=126,tc=RE))
BR=lambda j,x=BX,y=BY,yaw=90: m1(f'b{j}',6377,x,y,yaw,1.)
def bro(w,j,n): return sh(w,at(f'b{j}',18.,96,.4,54,(0,0,3.4)),dict(distance=15.),[BR(j)],BUR(),tt=n,ts=140,tc='C0C0C0')
line(r,T,'b6',.5, sh(0,at('b1',36.,90,3.,58,(-1.,0,3.)),dict(distance=30.),[BR(j,*pt(BX,BY,90,-3.*(j!=1),7.*(j-1))) for j in range(3)],BUR(),tt='4  THE BROTHERS',ts=112,tc=GO),
  bro('firemaw',0,'FIREMAW'),bro('ebonroc',1,'EBONROC'),bro('flamegor',2,'FLAMEGOR'),
  sh('nobody',at('b1',32.,96,1.,56,(0,0,3.4)),dict(distance=27.),[BR(j,*pt(BX,BY,90,-3.*(j!=1),7.*(j-1))) for j in range(3)],BUR(),act=[em('b0',.3,15),em('b1',.9,15),em('b2',1.5,15)],tt='SAME DRAGON',ts=140,tc='C0C0C0',tw='tell'))
CX,CY,CZ=-7515.,-1030.,476.5
CG=lambda: m1('X',14367,BX,BY,90,1.)
line(r,T,'b7',.5, sh(0,spot(-7515,-1030,484,26.5,305,2.,56),dict(distance=25.),scene=HALL,tt='5  BEHIND A GATE',ts=112,tc=GO),
  sh('two',at('X',17.,96,.6,54,(0,0,2.8)),dict(distance=13.),[CG()],BUR(minute=1140),tt='CHROMAGGUS',ts=130,tc=PU),
  sh('all',at("X's head",7.,84,.1,48,(0,0,-.2)),dict(distance=5.6),[CG()],BUR(minute=1140),act=[em('X',.2,15)],tt='ALL FIVE COLORS',ts=112,tc=GR),
  sh('and:2',at('X',14.,140,1.,54,(0,0,2.4)),dict(distance=11.),[CG()],BUR(minute=1140)))
line(r,T,'b8',.55, sh(0,spot(NX,NY,485,20,35,2.,56),dict(distance=14.),scene=TH_,tt='6  A MAN IN A CHAIR',ts=100,tc=GO,tw='man'),
  sh('he',spot(NX,NY,484.5,7.4,25,.2,46),dict(distance=5.8),scene=TH_,tt='HE IS POLITE',ts=130,tc='FFFFFF'),
  sh('and:2',at('N',34.,90,2.,56,(0,0,6.)),dict(distance=24.),[m1('N',11380,BX,BY,90,1.)],BUR(minute=1200),act=[em('N',.3,15)],shake=.9,light=RD('N',.8,(9.,2.,8.),24.),tt='NOT A MAN',ts=150,tc=RE,snd=('boom',-1)))
line(r,T,'b9',.5, sh(0,at("N's head",15.,96,-.6,48,(0,0,-.6)),dict(distance=11.),[m1('N',11380,BX,BY,90,1.)],BUR(minute=1200),light=RD('N',.8,(9.,2.,8.),24.)),
  sh('he:2',at('p2',10.,90,.9,56,(0,0,1.1)),dict(distance=8.4),[g1(n,i,f,*pt(BX,BY,90,-(j%2)*1.,-2.3+1.15*j),90,**k) for j,(n,i,f,k) in enumerate((('Me','Maren',C5,dict(without=[0])),('p1','Elaran',C2,{}),('p2','Perrin',C5,{}),('p3','Faelan',C6,{}),('p4','Morgan',C5,{})))],BUR(minute=1200),act=[em('p1',.4,274),em('Me',.8,18),em('p3',1.2,6)],tt='ALL NINE CLASSES',ts=108,tc=GO,tw='all'))
line(r,T,'b10',.5, sh(0,at('c2',24.,90,5.,58,(-4.,0,1.)),dict(distance=20.),crowd(25,BX,BY,90),BUR(minute=1180),tt='A THOUSAND',ts=150,tc=RE,tw='thousand'),
  sh('and:2',at('c7',12.,80,.8,54,(0,0,1.6)),dict(distance=9.),crowd(20,BX,BY,90),BUR(minute=1180),act=[em(f'c{j}',.2+.07*j,15) for j in range(20)],shake=.5,tt='NOTHING COULD STOP THEM',ts=88,tc=RE,snd=('bell',-3)))
line(r,T,'b11',.4, sh(0,at("Me's head",3.4,94,.05,48,(0,0,-.15)),dict(distance=2.7),[g1('Me','Maren',C5,BX,BY,90,without=[0])],BUR(minute=1140),tt='SO YOU DID THAT',ts=110,tc=GO),
  sh('on',at('Me',6.,90,.6,54,(0,0,1.2)),dict(distance=8.4,height=2.4),[g1('Me','Maren',C5,BX,BY,90,without=[0])],BUR(minute=1140),act=[em('Me',.3,3)],tt='ON A WEDNESDAY',ts=112,tc='FFD100',snd=('bell',-4)),end=lambda r: r.t+1.5)
music(r,0,26,'ba',-10,.1,1.); music(r,26,22,'bc',-10); music(r,48,r.end-48,'bb',-12,.6,1.8)
lift(r,[TH_],1.2)
r.write()
