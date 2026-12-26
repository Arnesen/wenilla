import sys; sys.path.insert(0,'.')
from epic import *
P12=S+'/takes/cast12.take'; SCT='../takes/schol.take'
r=begin('barov'); T=titles(r)
mus(ba=r'Musical Moments\haunted\haunted01',bb=r'Musical Moments\spooky\spooky01-moment',bc=r'Musical Moments\gloomy\gloomy01',bd=r'Musical Moments\haunted\haunted02')
fx(loot=r'interface\LootCoinLarge',ring=r'Spells\ShaysBell',stab=r'Doodad\BellTollAlliance')
def item(t0,t1,f,text,y=.17): r.add('picture',at=t0,until=t1,file=f'../props/item/{f}.png',x=.5,y=y,width=.24); T(t0,t1,text,84.,y+.085,'FFFFFF'); r.snd(t0,'props/snd/loot.wav',-2)
AX,AY,AA=1681.,-720.,335; WX,WY,WA=966.,-1452.,241
def sch(m,e=1.5): return {'take':SCT,'mark':m,'from':2.,'exposure':e,'hide':['Lens','Lady Illucia Barov','Lord Alexei Barov','Jandice Barov']}
LAD,LRD=sch('lady'),sch('lord',1.35); LX,LY,LZ,LA=266.,1.,76.,176; RX,RY,RZ,RA=179.,-91.,72.,94
HAL={**OUT,'exposure':1.35}; HN={**OUT,'exposure':1.5,'minute':1200}
AL=lambda x=AX,y=AY,yaw=AA,z=0,n='A': m1(n,10456,x,y,yaw,1.,z); WE=lambda x=WX,y=WY,yaw=WA,z=0,n='W': m1(n,10457,x,y,yaw,1.,z)
def fam(m,dead,f,s,n):  # someone standing in one of the two rooms
    X,Y,Z,A=(LX,LY,LZ,LA) if m=='lady' else (RX,RY,RZ,RA); return m1(n,dead,*pt(X,Y,A,f,s),A,1.,Z)
KM=lambda f=1.6,s=0,turn=180,n='K': g1(n,'Archmage Ansirem Runeweaver',P7,*pt(LX,LY,LA,f,s),(LA+turn)%360,LZ)
ME=lambda x,y,yaw,z=0: g1('Me','Maren',C5,x,y,yaw,z,without=[0])
GL=lambda w,b=1.,p=(1.8,1.2,2.6),rng=8.: [lamp(w,(3.4*b,2.4*b,1.2*b),p,rng)]
# hook: two brothers
r.t=.2; a=r.say('b0',gap=.45); w=r.word('b0',8,a)
r.cut(0,push((w-.2)/2+.1,at("A's head",3.4,AA+10,.0,46,(0,0,-.05)),dict(distance=2.7)),guest=[AL()],light=BLU('A',.7),**HAL); m=(w-.2)/2+.1
r.cut(m-.05,push(w-m+.05,at("W's head",3.4,WA-10,.0,46,(0,0,-.05)),dict(distance=2.7)),guest=[WE()],light=GL('W',.7),**HAL)
r.cut(w-.05,push(r.t-w,at('A',5.2,AA,.2,52,(0,.8,1.5)),dict(distance=4.4)),guest=[AL(),WE(*pt(AX,AY,AA,0,1.6),AA)],light=GL('A',.8,(2.6,.8,2.4)),**HAL); T(w,r.t-.05,'KILL MY BROTHER',108.,.09,'FF5040')
# rich
S1=r.t; a=r.say('b1',gap=.6); w=r.word('b1',4,a); w1=r.word('b1',15,a); w2=r.word('b1',19,a); w3=r.word('b1',20,a); w4=r.word('b1',21,a)
FA=[fam('lady',1758,.4,-.8,'Fa'),fam('lady',1443,.4,.8,'Mo')]
r.cut(a-.1,push(w-a+.1,at('Fa',6.4,LA,.5,52,(0,-.8,1.6)),dict(distance=5.6)),guest=FA,light=GL('Fa',.9),**LAD); T(r.word('b1',3,a)-.1,w-.05,'BAROV',170.,.09)
r.cut(w-.05,push(w1-w,at("Fa's head",3.,LA+10,.0,46,(0,0,-.05)),dict(distance=2.3)),guest=FA,light=GL('Fa',.9),**LAD)
r.cut(w1-.05,push(w2-w1,spot(1230,-2560,74,215,130,50,54),dict(distance=185.)),**HAL)
for t0,t1,tx,k in ((w2,w3,'BRILL',spot(2250,300,40,75,130,24,56)),(w3,w4,'SOUTHSHORE',spot(-830,-540,20,85,90,26,56)),(w4,r.t,'TARREN MILL',spot(-30,-900,60,80,200,26,56))):
    r.cut(t0-.05,push(t1-t0+.05,k,dict(distance=k['distance']*.92)),**HAL); T(t0,t1-.03,tx,118.,.09)
# the visitor
S2=r.t; a=r.say('b2',gap=.7); w=r.word('b2',8,a); w2=r.word('b2',17,a)
r.cut(a-.1,push(w-a+.1,at('K',6.4,LA+176,.5,54,(0,0,1.6)),dict(distance=5.2)),guest=FA+[KM(3.4)],light=GL('Fa',.7),**LAD); T(r.word('b2',4,a)-.1,w-.05,"KEL'THUZAD",124.,.09,'60C0FF')
r.cut(w-.05,push(w2-w,at("Fa's head",3.2,LA+20,.1,48,(0,-.2,-.1)),dict(distance=2.5)),guest=FA+[KM(3.6)],light=GL('Fa',.8),**LAD); T(r.word('b2',15,a)-.1,w2-.1,'LIVE FOREVER',124.,.09)
r.cut(w2-.05,push(r.t-w2,at("K's head",2.8,LA+190,.0,46,(0,0,-.05)),dict(distance=2.2)),guest=[KM(1.,0,180)],light=[lamp('K',(1.6,2.4,4.),(1.8,1.2,2.4),8.)],**LAD); T(r.word('b2',20,a)-.1,r.t-.05,'"ALL I WANT IS THE HOUSE"',80.,.09,'60C0FF')
a=r.say('b3',gap=.9)
r.cut(a-.1,push(r.t-a+.1,at('Fa',4.6,LA,.2,50,(0,-.8,1.6)),dict(distance=4.)),guest=FA,act=[em('Fa',.1,273),em('Mo',.3,273)],light=GL('Fa',.8),**LAD); T(a+.1,r.t-.1,'THEY SAID YES',116.,.09); r.snd(r.t-.7,'props/snd/stab.wav',-4)
# killed, raised
S4=r.t; a=r.say('b4',gap=.6); w=r.word('b4',5,a); w2=r.word('b4',11,a)
r.cut(a-.1,push(w-a+.1,at('Fa',5.8,LA+24,2.6,52,(0,-.8,.5)),dict(distance=4.8)),guest=FA,act=[dict(who='Fa',at=.3,stand=7),dict(who='Mo',at=.7,stand=7)],light=RD('Fa',.6,(1.8,1.,2.6),8.),**LAD)
DE=[fam('lady',11072,.4,-.8,'Fa'),fam('lady',11835,.4,.8,'Mo')]
r.cut(w-.05,push(w2-w,at('Fa',5.4,LA,.3,52,(0,-.8,1.4)),dict(distance=4.6)),guest=DE,light=GRN('Fa',1.),shake=.3,**LAD)
r.cut(w2-.05,push(r.t-w2,at("Mo's head",2.6,LA-10,.0,44,(0,0,-.05)),dict(distance=2.1)),guest=DE,light=GRN('Mo',1.),**LAD); T(w2,r.t-.05,'THAT WAS THE DEAL',100.,.09,'60FF80')
# the school
S5=r.t; a=r.say('b5',gap=.6); w=r.word('b5',8,a); w2=r.word('b5',14,a)
ST=[fam('lady',(11161,11163)[j%2],1.4-1.8*(j//3),(j%3-1)*1.7+(.7 if j>2 else 0),f's{j}') for j in range(6)]
r.cut(a-.1,push(w-a+.1,at('s1',8.4,LA,1.2,56,(-1.,0,1.6)),dict(distance=7.4)),guest=ST,light=GRN('s1',.8),**LAD)
r.cut(w-.05,push(w2-w,at('s1',5.4,LA+24,.4,52,(-.5,0,1.5)),dict(distance=4.4)),guest=ST+[fam('lady',1200,3.,0,'z')][:0],act=[dict(who=f's{j}',at=.1*j,cast=686,takes=2.) for j in range(3)],light=GRN('s1',1.2),**LAD); T(w,w2-.05,'RAISING THE DEAD',104.,.09,'60FF80')
r.cut(w2-.05,push(r.t-w2,spot(LX,LY,LZ+2.6,9.,LA,.8,58),dict(distance=11.)),guest=[fam('lady',11835,0,0,'Mo')],light=GRN('Mo',.7),**LAD); T(r.word('b5',18,a)-.1,r.t-.05,'SCHOLOMANCE',130.,.09,'60FF80')
# who is still inside
S6=r.t; a=r.say('b6',gap=.5); w=r.word('b6',6,a); w2=r.word('b6',12,a)
r.cut(a-.1,push(w-a+.1,at("O",5.,RA,.2,50,(0,0,1.5)),dict(distance=4.)),guest=[fam('lord',11072,0,0,'O')],light=GRN('O',.8),**LRD); T(a,w-.05,'THE FATHER',130.,.09,'A0FFB0')
r.cut(w-.05,push(w2-w,at('O',5.,LA,.2,50,(0,0,1.5)),dict(distance=4.)),guest=[fam('lady',11835,0,0,'O')],light=GRN('O',.8),**LAD); T(w,w2-.05,'THE MOTHER',130.,.09,'A0FFB0')
r.cut(w2-.05,push(r.t-w2,at('O',5.,LA+14,.2,50,(0,0,1.5)),dict(distance=3.8)),guest=[fam('lady',11073,1.,0,'O')],light=BLU('O',.9),**LAD); T(w2,r.t-.05,'THE DAUGHTER',120.,.09,'A0FFB0')
# the sons
S7=r.t; a=r.say('b7',gap=.6); w=r.word('b7',4,a); w2=r.word('b7',13,a)
r.cut(a-.1,push(w-a+.1,at('A',5.6,AA,.2,52,(0,.8,1.5)),dict(distance=5.)),guest=[AL(),WE(*pt(AX,AY,AA,0,1.6),AA)],light=GL('A',.8,(2.6,.8,2.4)),**HAL)
GU=[g1(f'g{j}','Stormwind Royal Guard',P7,*pt(WX,WY,WA,1.4,s),WA) for j,s in enumerate((-1.1,1.1))]
r.cut(w-.05,push(w2-w,at('W',7.4,WA,.4,52,(.6,0,1.6)),dict(distance=6.)),guest=[WE()]+GU,light=GL('W',.8,(3.,1.,2.8)),**HAL); T(w,w2-.05,'WELDON: ALIVE',110.,.09,'6AA8FF')
FG=[m1(f'g{j}',10192,*pt(AX,AY,AA,1.4,s),AA) for j,s in enumerate((-1.2,1.2))]
r.cut(w2-.05,push(r.t-w2,at('A',7.4,AA,.4,52,(.6,0,1.6)),dict(distance=6.)),guest=[AL()]+FG,light=GL('A',.8,(3.,1.,2.8)),**HAL); T(w2,r.t-.05,'ALEXI: NOT SO MUCH',92.,.09,'FF5040')
a=r.say('b8',gap=.7); w=r.word('b8',7,a); w2=r.word('b8',15,a); w3=r.word('b8',20,a)
r.cut(a-.1,push(w-a+.1,at("W's head",2.6,WA+12,.0,44,(0,0,-.05)),dict(distance=2.2)),guest=[WE()],light=GL('W',.8),**HAL)
r.cut(w-.05,push(w2-w,at('A',4.4,AA-12,.1,48,(0,0,1.4)),dict(distance=3.6)),guest=[AL()],act=[em('A',.2,1)],light=BLU('A',.8),**HAL); item(w,w2-.05,'deed','THE PAPERS')
Z3=[m1(f'z{j}',(1200,11397,1200)[j%3],1450.+(-j%2)*2.,-3690.+1.8*(j-2),0) for j in range(4)]
r.cut(w2-.05,push(r.t-w2,at('z1',7.4,6,.6,54,(0,0,1.2)),dict(distance=6.)),guest=Z3,act=[em(f'z{j}',.3*j,15) for j in range(4)],light=GRN('z1',.5),**HN); T(w3-.1,r.t-.05,'POPULATION: 0',112.,.09,'FFFFFF')
# you go in
S9=r.t; a=r.say('b9',gap=.5); w=r.word('b9',8,a); w2=r.word('b9',11,a); w3=r.word('b9',14,a)
ML=lambda f,yaw: g1('Me','Maren',C5,*pt(LX,LY,LA,f,0),yaw,LZ,without=[0]); MR=lambda f,yaw: g1('Me','Maren',C5,*pt(RX,RY,RA,f,0),yaw,RZ,without=[0])
r.cut(a-.1,push(w-a+.1,at('s1',7.4,LA+30,1.2,56,(1.,0,1.4)),dict(distance=6.2)),guest=ST+[ML(3.6,LA+180)],act=[dict(who='Me',at=0.,strike='s1'),dict(who='s1',at=.9,stand=7)],light=GRN('s1',.8),shake=.4,**LAD)
r.cut(w-.05,push(w2-w,at('Mo',6.,LA+30,.8,54,(1.,0,1.4)),dict(distance=5.2)),guest=[fam('lady',11835,0,0,'Mo'),ML(2.4,LA+180)],act=[dict(who='Me',at=-.4,strike='Mo'),dict(who='Mo',at=.2,stand=7)],light=GRN('Mo',.8),shake=.4,**LAD)
r.cut(w2-.05,push(w3-w2,at('Fa',6.,RA+30,.8,54,(1.,0,1.4)),dict(distance=5.2)),guest=[fam('lord',11072,0,0,'Fa'),MR(2.4,RA+180)],act=[dict(who='Me',at=-.4,strike='Fa'),dict(who='Fa',at=.2,stand=7)],light=GRN('Fa',.8),shake=.4,**LRD)
r.cut(w3-.05,push(r.t-w3,at('Me',4.4,LA,.1,50,(0,0,1.4)),dict(distance=3.6)),guest=[ML(1.6,LA)],light=GL('Me',.9),**LAD); item(w3+.2,r.t-.05,'deed','THE PAPERS')
# the head
S10=r.t; a=r.say('b10',gap=1.1); w=r.word('b10',5,a); w2=r.word('b10',9,a)
r.cut(a-.1,push(w-a+.1,at('A',5.6,AA+30,.3,52,(.9,0,1.4)),dict(distance=4.8)),guest=[AL(),ME(*pt(AX,AY,AA,2.4,0),AA+180)],act=[em('A',.1,2)],light=BLU('A',.7),**HAL)
r.cut(w-.05,push(w2-w,at("A's head",2.6,AA+10,.0,44,(0,0,-.05)),dict(distance=2.2)),guest=[AL()],light=BLU('A',.8),**HAL); T(w,w2-.05,'ONE MORE THING',114.,.09)
r.cut(w2-.05,push(r.t-w2,at("A's head",2.,AA+4,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[AL()],light=BLU('A',.9),**HAL); item(w2+.2,r.t-.1,'head',"HIS BROTHER'S HEAD"); r.snd(r.t-.9,'props/snd/stab.wav',-2)
# the bell
S11=r.t; a=r.say('b11',gap=1.); w=r.word('b11',11,a); w2=r.word('b11',14,a); BX,BY=WX,WY; BA=WA
PE=lambda f=0: [m1(f'p{j}',(3614,3612,3667)[j],*pt(BX,BY,BA,(-5.,-5.4,-6.8)[j]+f,(-1.7,1.7,.8)[j]),BA) for j in range(3)]
r.cut(a-.1,push(w-a+.1,at('Me',4.4,BA,.1,50,(0,0,1.4)),dict(distance=3.7)),guest=[ME(BX,BY,BA)],light=GL('Me',.6),**HAL); item(r.word('b11',9,a)-.3,w-.05,'bell','A LITTLE BELL')
r.cut(w-.05,push(w2-w,at('Me',4.,BA+20,.1,48,(0,0,1.4)),dict(distance=3.4)),guest=[ME(BX,BY,BA)],act=[em('Me',.0,25)],light=GL('Me',.6),**HAL); r.snd(w,'props/snd/ring.wav',2.)
P=PE(); L=1.5
r.cut(w2-.05,push(r.t-w2,at('Me',7.2,BA+3,1.1,56,(0,0,1.4)),dict(distance=6.6)),guest=[ME(BX,BY,BA)]+P,light=GL('Me',.9,(1.6,1.2,2.8)),path=[go(p,BA,4.6,L) for p in P],**HAL); T(r.word('b11',15,a)-.1,r.t-.1,'THREE FARMERS',118.,.09)
# end
S12=r.t; a=r.say('b12',gap=.4); w=r.word('b12',9,a); r.end=r.t+2.8
r.cut(a-.1,push(w-a+.1,at('A',5.2,AA,.2,52,(0,.8,1.5)),dict(distance=4.6)),guest=[AL(),WE(*pt(AX,AY,AA,0,1.6),AA)],light=GL('A',.8,(2.6,.8,2.4)),**HAL)
r.cut(w-.05,push(r.end-w,at('Me',4.6,AA+180,.3,50,(0,0,1.4)),dict(distance=3.2)),guest=[AL(),WE(*pt(AX,AY,AA,0,1.6),AA),ME(*pt(AX,AY,AA,2.6,.8),AA+180)],light=GL('Me',.9),gaze=[look('Me',tilt=-6.)],**HAL); T(w,r.end,"THAT'S WHAT YOU ARE FOR",82.,.09)
music(r,0,S2,'ba',-10,.1,.6); music(r,S2,S5-S2,'bb',-11); music(r,S5,S9-S5,'bc',-10); music(r,S9,S11-S9,'bd',-11); music(r,S11,r.end-S11,'ba',-9,.4,1.6)
r.write()
