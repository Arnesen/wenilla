import sys; sys.path.insert(0,'.')
from epic import *
r=begin('gnomes'); T=titles(r)
mus(ga=r'CityMusic\Gnomeragon\gnomeragon01-zone',gb=r'Musical Moments\battle\battle02',gc=r'CityMusic\Gnomeragon\gnomeragon02-zone',gd=r'CityMusic\Ironforge\tinkertownintro_moment',ge=r'Musical Moments\gloomy\gloomy01')
fx(aggro=r'Creature\MekgineerThermaplug\MekgineerThermaplugAggro01',bell2=r'Doodad\BellTollHorde',stab=r'Doodad\BellTollAlliance',lau=r'Character\Gnome\GnomeMaleLaugh01',lau2=r'Character\Gnome\GnomeFemaleLaugh01',che=r'Character\Gnome\GnomeVocalMale\GnomeMaleCheer01')
BX,BY,BZ=-531.,670.,-324.; CX,CY,CZ=-526.,199.,-193.; TX,TY,TZ=-4828.,-1257.,506.; GR='60FF80'
H=['Lens','Mekgineer Thermaplugg','High Tinker Mekkatorque']
BO={'take':'../takes/gnome.take','mark':'boss','from':2.,'exposure':1.6,'hide':H}; CL={**BO,'mark':'clean','exposure':1.8}; TT={**OUT,'exposure':1.5,'hide':['Pippa','Lens','High Tinker Mekkatorque']}
LK=(0,0,.75); HD=(0,0,-.03)
GN_=(5376,7028,4999,7041,4474,3118,3441)
def gn(n,j,x,y,yaw,z,**k): return dict(m1(n,GN_[j%7] if j<50 else j,x,y,yaw,1.,z),**k)
def B(f,s,a=167): return pt(BX,BY,a,f,s)
MK=lambda x=BX,y=BY,yaw=167,z=BZ,n='M',**k: dict(m1(n,7006,x,y,yaw,1.,z),**k)
TH=lambda x=BX,y=BY,yaw=167,n='H': m1(n,6980,x,y,yaw,1.,BZ)
OF=lambda x,y,yaw,z=BZ,n='F',**k: gn(n,5376,x,y,yaw,z,**k)
def crowd(n,x,y,yaw,z,sp=1.2,row=4,pre='c',**k): return [gn(f'{pre}{j}',j,*pt(x,y,yaw,-1.2*(j//row),((j%row)-(row-1)/2)*sp+(.5 if (j//row)%2 else 0)),yaw,z,**k) for j in range(n)]
def trg(n,x,y,yaw,z,pre='t',sp=1.9,row=3): return [m1(f'{pre}{j}',(830,764,976)[j%3],*pt(x,y,yaw,-2.*(j//row),((j%row)-(row-1)/2)*sp+(.7 if (j//row)%2 else 0)),yaw,1.,z) for j in range(n)]
LEP=lambda n,x,y,yaw,z,pre='l': [m1(f'{pre}{j}',6921 if j%3 else 6973 if False else 6921,*pt(x,y,yaw,-1.3*(j//3),((j%3)-1)*1.4+(.5 if (j//3)%2 else 0)),yaw+(-12,0,15)[j%3],1.,z) for j in range(n)]
GL=lambda w,b=1.,p=(1.5,1.,1.6),rng=7.: [lamp(w,(3.4*b,2.4*b,1.3*b),p,rng)]
GG=lambda w,b=1.,p=(1.5,1.,1.6),rng=9.: [lamp(w,(1.*b,4.*b,.9*b),p,rng)]
# hook
r.t=.2; a=r.say('g0',gap=.5); w=r.word('g0',6,a)
r.cut(0,push(w+.05,spot(BX,BY,BZ+7.,34.,167,3.,56),dict(distance=26.)),guest=crowd(6,BX,BY,167,BZ),light=GL('c1',.8),**BO); T(.1,w-.05,'THE SMARTEST CITY',102.,.09)
r.cut(w-.05,push(r.t-w,at("F's head",1.9,172,.0,46,HD),dict(distance=1.3)),guest=[OF(BX,BY,167)],light=GG('F',1.),**BO); T(w,r.t-.05,'ONE BAD IDEA',120.,.09,GR)
# the city
S1=r.t; a=r.say('g1',gap=.6); w=r.word('g1',9,a); w2=r.word('g1',20,a)
r.cut(a-.1,push(w-a+.1,spot(BX,BY,BZ+8.,28.,347,2.,58),dict(distance=36.)),guest=crowd(8,BX,BY,347,BZ),light=GL('c1',.9),**BO); T(a,w-.1,'GNOMEREGAN',134.,.09)
r.cut(w-.05,push(w2-w,at('c1',4.4,171,.4,52,(0,-.5,.8)),dict(distance=3.4)),guest=crowd(4,BX,BY,167,BZ),act=[em('c1',.3,4),em('c2',.9,1)],light=GL('c1',1.),**BO)
r.cut(w2-.05,push(r.t-w2,at("c1's head",1.6,176,.0,46,HD),dict(distance=1.3)),guest=crowd(3,BX,BY,167,BZ),act=[em('c1',.0,11)],light=GL('c1',1.),**BO); T(w2-.05,r.t-.05,'TWICE',180.,.09); r.snd(w2+.2,'props/snd/lau.wav',-3.)
# troggs
S2=r.t; a=r.say('g2',gap=.6); w=r.word('g2',9,a); G=trg(6,CX,CY,90,CZ); L=w-a+.4
r.cut(a-.1,push(w-a+.1,at('t1',9.,94,.6,56,(0,0,1.2)),dict(distance=7.4)),guest=G,path=[gof(g,90,2.*L,L) for g in G],light=GG('t1',.7,(3.,1.,2.6)),shake=.3,**CL); T(r.word('g2',2,a)-.1,w-.05,'TROGGS',160.,.09,'FF5040'); r.snd(a,'props/snd/bell2.wav',-3)
G=trg(12,BX,BY,167,BZ,row=4); L=r.t-w+.4
r.cut(w-.05,push(r.t-w,at('t1',9.,171,2.4,58,(0,-.9,1.)),dict(distance=8.)),guest=G,path=[gof(g,167,2.4*L,L) for g in G],light=GG('t1',.7,(3.,1.,2.6)),shake=.4,**BO)
# no call for help
S3=r.t; a=r.say('g3',gap=.7); w=r.word('g3',7,a); w2=r.word('g3',15,a); w3=r.word('g3',19,a)
r.cut(a-.1,push(w-a+.1,at('M',4.4,171,.3,52,(0,0,.85)),dict(distance=3.6)),guest=[MK()]+crowd(4,*B(-1.4,0),167,BZ),light=GL('M',.9),**BO)
MN=[man(j,*pt(5470.,-3640.,180,0,(j-1.5)*1.7),180) for j in range(4)]
OR=[orc(j,*pt(5470.,-3640.,180,3.4,(j-1.)*1.8),0) for j in range(3)]
r.cut(w-.05,push(w2-w,at('g1',10.,250,1.6,58,(-1.7,0,1.5)),dict(distance=8.6)),guest=MN+OR,act=[dict(who=f'g{j}',at=.1+.3*j,strike=f'o{min(j,2)}') for j in range(4)]+[dict(who=f'o{j}',at=.3+.3*j,strike=f'g{j}') for j in range(3)],shake=.4,**GRV); T(w+.4,w2-.05,'THEIR OWN WAR',118.,.09,'6AA8FF')
r.cut(w2-.05,push(w3-w2,at("M's head",1.9,171,.0,46,HD),dict(distance=1.6)),guest=[MK()],act=[em('M',.0,274)],light=GL('M',.9),**BO); T(w2,w3-.05,'THEY SAID NOTHING',104.,.09,'FFFFFF')
r.cut(w3-.05,push(r.t-w3,at('c1',5.,167,.5,54,(0,-.5,.7)),dict(distance=5.8)),guest=crowd(8,BX,BY,167,BZ),light=GL('c1',.7),**BO)
# thermaplugg
S4=r.t; a=r.say('g4',gap=.5); w=r.word('g4',4,a); w2=r.word('g4',8,a)
r.cut(a-.1,push(w-a+.1,at('M',4.,172,.2,50,(0,0,.85)),dict(distance=3.)),guest=[MK()],light=GL('M',1.),**BO); T(r.word('g4',2,a)-.1,w-.05,'MEKKATORQUE',118.,.09)
r.cut(w-.05,push(w2-w,at('M',4.4,170,.2,50,(0,-.6,.8)),dict(distance=3.8)),guest=[MK(),OF(*B(0,1.2),167)],act=[em('F',.1,1)],light=GL('M',1.,(1.8,.6,1.6)),**BO); T(r.word('g4',7,a)-.1,w2-.05,'THERMAPLUGG',118.,.09,GR)
r.cut(w2-.05,push(r.t-w2,at("F's head",1.8,174,.0,46,HD),dict(distance=1.4)),guest=[OF(*B(0,1.2),167)],light=GG('F',.8),**BO)
a=r.say('g5',gap=.8); w=r.word('g5',5,a); w2=r.word('g5',10,a); w3=r.word('g5',15,a)
r.cut(a-.1,push(w-a+.1,spot(BX,BY,BZ+6.,24.,167,1.,54),dict(distance=20.)),guest=[OF(BX,BY,167)],light=GG('F',.6),**BO); T(a,w-.05,'"OPEN THE TANKS"',104.,.09,GR)
r.cut(w-.05,push(w2-w,at('F',3.6,176,.2,50,LK),dict(distance=3.)),guest=[OF(BX,BY,167)],act=[em('F',.1,25)],light=GG('F',1.6),**BO); T(r.word('g5',9,a)-.1,w2-.05,'RADIATION',140.,.09,GR)
G=trg(6,CX,CY,90,CZ)
r.cut(w2-.05,push(w3-w2,at('t1',7.6,94,.6,54,(0,0,1.1)),dict(distance=6.4)),guest=G,light=GG('t1',2.4,(2.4,.6,2.6),12.),**CL)
r.cut(w3-.05,push(r.t-w3,at("F's head",1.6,168,.0,44,HD),dict(distance=1.2)),guest=[OF(BX,BY,167)],act=[em('F',.4,11)],light=GG('F',1.4),**BO); T(w3,r.t-.05,'"WE WILL BE FINE"',104.,.09,GR); r.snd(w3+.9,'props/snd/lau.wav',-2.)
# it did not
S6=r.t; a=r.say('g6',gap=1.); w=r.word('g6',6,a); w2=r.word('g6',10,a); w3=r.word('g6',15,a)
r.cut(a-.1,push(w-a+.1,at('t1',6.4,94,.4,54,(0,0,1.1)),dict(distance=5.2)),guest=G,act=[em(f't{j}',.1*j,15) for j in range(6)],light=GG('t1',2.4,(2.4,.6,2.6),12.),shake=.3,**CL)
C=crowd(12,BX,BY,167,BZ,sp=1.3); 
r.cut(w-.05,push(w2-w,at('c1',6.4,171,1.4,56,(0,-.6,.6)),dict(distance=5.6)),guest=C,act=[dict(who=f'c{j}',at=.1+.09*j,stand=7) for j in range(12) if j not in (1,7)],light=GG('c1',2.4,(2.,.6,2.4),12.),**BO); r.snd(w,'props/snd/stab.wav',-2)
TEN=[gn(f'c{j}',j,*B(-1.5*(j//5),((j%5)-2)*1.25),167,BZ) for j in range(10)]
r.cut(w2-.05,push(w3-w2,at('c2',7.6,167,3.6,56,(-.7,0,.3)),dict(distance=6.8)),guest=TEN,act=[fall(f'c{j}',-4.) for j in range(10) if j not in (2,8)],light=GG('c2',1.6,(1.,.6,3.),12.),**{**BO,'from':7.}); T(w2,w3-.02,'8 OUT OF 10',150.,.09,'FF5040')
r.cut(w3-.05,push(r.t-w3,at('c2',4.6,172,.6,52,LK),dict(distance=3.6)),guest=TEN,act=[fall(f'c{j}',-4.) for j in range(10) if j not in (2,8)],light=GG('c2',1.4),**{**BO,'from':7.}); T(w3+.05,r.t-.05,'IN A FEW DAYS',120.,.09,'FF5040')
# lepers
S7=r.t; a=r.say('g7',gap=.7); w=r.word('g7',7,a); w2=r.word('g7',8,a); w3=r.word('g7',13,a)
r.cut(a-.1,push(w-a+.1,at('c1',3.4,172,.2,50,LK),dict(distance=2.6)),guest=[gn('c1',3,BX,BY,167,BZ)],act=[dict(who='c1',at=.3,stand=8)],light=GG('c1',1.6),**BO)
r.cut(w-.05,push(w2-w,at('l1',2.4,172,.1,48,LK),dict(distance=1.9)),guest=[m1('l1',6921,BX,BY,167,1.,BZ)],light=GG('l1',1.6),shake=.3,**BO)
r.cut(w2-.05,push(w3-w2,at('l1',6.,94,.4,54,(0,0,.7)),dict(distance=5.)),guest=LEP(7,CX,CY,90,CZ),act=[em(f'l{j}',.12*j,15) for j in range(3)],light=GG('l1',1.6),**CL); T(w2,w3-.05,'LEPER GNOMES',124.,.09,GR)
r.cut(w3-.05,push(r.t-w3,at('l1',4.,94,.2,50,(0,.7,.7)),dict(distance=3.2)),guest=[m1('l1',6921,CX,CY,90,1.,CZ),m1('l2',6921,*pt(CX,CY,90,0,1.4),90,1.,CZ)],act=[em('l1',.2,3),em('l2',.8,3)],light=GL('l1',.8),**CL); T(w3+.3,r.t-.05,"SOMEBODY'S NEIGHBOURS",88.,.09,'FFFFFF')
# king of nothing
S8=r.t; a=r.say('g8',gap=.6); w=r.word('g8',4,a); w2=r.word('g8',9,a); w3=r.word('g8',13,a)
r.cut(a-.1,push(w-a+.1,at("F's head",1.7,168,.0,44,HD),dict(distance=1.3)),guest=[OF(BX,BY,167)],light=GG('F',1.4),**BO); T(r.word('g8',2,a),w-.05,'HE KNEW',160.,.09,'FF5040')
r.cut(w-.05,push(w2-w,at('H',9.,172,.6,54,(0,0,2.2)),dict(distance=7.)),guest=[TH()],light=GL('H',1.4,(3.,1.6,3.4),12.),**BO)
r.cut(w2-.05,push(r.t-w2,spot(BX,BY,BZ+4.,14.,167,3.,56),dict(distance=30.,look=[BX,BY,BZ+7.])),guest=[TH()],light=GL('H',1.4,(3.,1.6,3.4),12.),**BO); T(w3,r.t-.05,'KING OF NOTHING',112.,.09,GR)
v=r.t; r.t+=3.7; r.snd(v+.2,'props/snd/aggro.wav',5.)
r.cut(v-.05,push(3.8,at('H',10.4,167,.4,54,(0,0,2.4)),dict(distance=8.4)),guest=[TH()],act=[em('H',.1,15)],light=GL('H',1.6,(3.,1.6,3.4),12.),shake=.4,**BO); T(v+.3,v+3.5,'"GNOMEREGAN IS MINE!"',84.,.72,GR)
# tinker town
S9=r.t; a=r.say('g9',gap=.8); w=r.word('g9',5,a); w2=r.word('g9',15,a); w3=r.word('g9',20,a)
G=crowd(9,*B(0,0,167),167,BZ,row=3); L=w-a+.4
r.cut(a-.1,push(w-a+.1,at('c1',6.6,171,.6,56,(0,0,.7)),dict(distance=7.4)),guest=G,path=[gof(g,167,4.2*L,L) for g in G],light=GL('c1',1.),shake=.3,**BO)
TC=lambda n,**k: crowd(n,TX,TY,262,TZ,row=4,**k)
r.cut(w-.05,push(w2-w,spot(TX,TY,TZ+2.6,14.,262,2.,58),dict(distance=11.)),guest=TC(8),light=GL('c1',.8),**TT)
r.cut(w2-.05,push(w3-w2,at('c1',5.2,266,.5,54,(0,-.5,.75)),dict(distance=4.4)),guest=TC(6),act=[em('c1',.2,3)],light=GL('c1',.8),**TT); T(w2+.3,w3-.05,'TINKER TOWN',126.,.09)
r.cut(w3-.05,push(r.t-w3,at('c1',5.6,262,.8,54,(0,-.6,.5)),dict(distance=6.6)),guest=TC(8),act=[dict(who=f'c{j}',at=-3.,stand=1) for j in range(8) if j%3!=2],light=GL('c1',.7),**{**TT,'from':6.}); T(r.word('g9',23,a)-.1,r.t-.1,'A REFUGEE CAMP',112.,.09,'FFFFFF')
# every gnome
S10=r.t; a=r.say('g10',gap=.6); w=r.word('g10',7,a); w2=r.word('g10',12,a)
r.cut(a-.1,push(w-a+.1,at('c1',3.2,266,.2,50,LK),dict(distance=2.6)),guest=TC(2),act=[em('c1',.1,11)],light=GL('c1',.8),**TT)
r.cut(w-.05,push(w2-w,at("c1's head",1.9,268,.0,46,HD),dict(distance=1.4)),guest=TC(2)[1:],light=GL('c1',.8),**TT); T(w,w2-.05,'LOST THEIR HOME',112.,.09,'FFFFFF')
r.cut(w2-.05,push(r.t-w2,at('c2',7.6,167,3.4,56,(-.7,0,.3)),dict(distance=9.)),guest=TEN,act=[fall(f'c{j}',-4.) for j in range(10) if j not in (2,8)],light=GG('c2',1.2,(1.,.6,3.),12.),**{**BO,'from':7.})
# jokes
S11=r.t; a=r.say('g11',gap=.4); w=r.word('g11',5,a); w2=r.word('g11',9,a); r.end=r.t+3.4
r.cut(a-.1,push(w-a+.1,at('c1',4.4,266,.3,52,(0,-.5,.75)),dict(distance=3.8)),guest=TC(4),act=[em('c1',.1,1),em('c2',.7,11)],light=GL('c1',.9),**TT); r.snd(w-.7,'props/snd/lau2.wav',-1.)
r.cut(w-.05,push(w2-w,at("M's head",1.9,266,.0,46,HD),dict(distance=1.5)),guest=[MK(TX,TY,262,TZ)],light=GL('M',.9),**TT)
DN=[dict(g,state=10) for g in TC(8)]
r.cut(w2-.05,push(r.end-w2,at('c1',5.4,266,.6,56,(0,-.6,.7)),dict(distance=7.6)),guest=DN,light=GL('c1',1.),**TT); T(r.word('g11',12,a)-.1,r.end,'THE BRAVEST IN THE ALLIANCE',74.,.09); r.snd(r.t,'props/snd/che.wav',0.); r.snd(r.t+1.2,'props/snd/lau2.wav',-1.)
music(r,0,S2,'ga',-10,.1,.6); music(r,S2,S3-S2+.4,'gb',-13); music(r,S3+.2,S6-S3,'gc',-11); music(r,S6,S9-S6,'ge',-10); music(r,S9,S11-S9,'gc',-11); music(r,S11,r.end-S11,'gd',-8,.3,1.4)
lift(r,[BO,CL],1.55); lift(r,[TT],1.4)
r.write()
