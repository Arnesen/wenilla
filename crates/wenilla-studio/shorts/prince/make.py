import sys; sys.path.insert(0,'.')
from epic import *
r=begin('prince'); T=titles(r)
mus(pa=r'Musical Moments\haunted\haunted01',pb=r'Musical Moments\Sacred\sacred01',pc=r'Musical Moments\spooky\spooky01-moment',pd=r'Musical Moments\gloomy\gloomy02',pe=r'Musical Moments\battle\battle02')
fx(stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
H=['Lens','Prince Tortheldrin','Arcane Aberration','Mana Remnant','Residual Monstrosity']
D={'take':'../takes/dm.take','from':2.,'exposure':1.5,'hide':H}
LB={**D,'mark':'lib','exposure':1.7}; DE={**D,'mark':'demon','exposure':.72,'hide':H+["Immol'thar"]}; HA={**D,'mark':'hall','exposure':1.25}; OU={**D,'mark':'out','exposure':1.25,'hide':H+["Shen'dralar Ancient"]}
LX,LY,LZ,LA=133.,626.,-48.,265; IX,IY,IZ,IA=-38.,812.,-29.,269; CX,CY,CZ=98.,402.,29.; OX,OY,OZ,OA=12.,396.,25.,167
PR=lambda x=LX,y=LY,yaw=LA,z=LZ,n='P',**k: m1(n,11256,x,y,yaw,1.,z)
IM=lambda sc=1.: m1('I',14173,IX,IY,IA,sc,IZ)
HB=lambda n,x,y,yaw,z,j=0: m1(n,(14365,14366,10751,14368)[j%4],x,y,yaw,1.,z)
SH=lambda n,x,y,yaw,z,j=0: m1(n,(14408,14412)[j%2],x,y,yaw,1.,z)
AN=lambda x=OX,y=OY,yaw=OA,z=OZ: m1('A',14393,x,y,yaw,1.,z)
WL=lambda w,b=1.,p=(1.6,1.2,2.2),g=9.: [lamp(w,(3.2*b,2.3*b,1.4*b),p,g)]
VI=lambda w,b=1.,p=(1.8,1.4,2.6),g=10.: [lamp(w,(2.4*b,1.4*b,3.4*b),p,g)]
BL=lambda w,b=1.,p=(1.8,1.4,2.6),g=10.: [lamp(w,(1.3*b,2.*b,3.2*b),p,g)]
li=lambda f,s: pt(LX,LY,LA,f,s); co=lambda f,s: pt(CX,CY,180,f,s); de=lambda f,s: pt(IX,IY,IA,f,s)
# hook
r.t=.2; a=r.say('p0',gap=.6); w=r.word('p0',10,a)
r.cut(0,push(w+.05,at("P's head",4.4,LA+4,.1,46,(0,0,-.2)),dict(distance=3.)),guest=[PR()],light=VI('P',1.),**LB); T(.1,w-.05,'HE LIVED FOREVER',120.,.09)
r.cut(w-.05,push(r.t-w,at('P',7.,LA+4,2.2,54,(0,0,1.1)),dict(distance=9.,height=3.)),guest=[PR()],light=VI('P',1.),**LB); T(w,r.t-.05,'LOOK AT THE COST',118.,.09,'FF5040'); r.snd(w,'props/snd/stab.wav',-2)
# the well
S1=r.t; a=r.say('p1',gap=.6); w=r.word('p1',11,a); w2=r.word('p1',16,a); w3=r.word('p1',22,a)
G=[SH(f's{j}',*co(-1.*(j%2),(j-1)*1.9),180,CZ,j) for j in range(3)]
r.cut(a-.1,push(w-a+.1,spot(CX,CY,CZ+3.,26.,0,2.,58),dict(distance=20.)),**HA); T(r.word('p1',9,a)-.1,w-.05,'A MAGIC WELL',140.,.09,'60C0FF')
r.cut(w-.05,push(w2-w,at('s1',6.4,182,.4,54,(0,0,1.3)),dict(distance=5.2)),guest=G,act=[em('s0',.2,1),em('s1',.5,1)],light=BL('s1',.8),**HA)
r.cut(w2-.05,push(w3-w2,spot(CX,CY,CZ+3.,17.,8,7.,60),dict(distance=22.)),flash=True,shake=.8,**OU); T(w2+.1,w3-.05,'THE WORLD BROKE',116.,.09,'FF5040'); r.snd(w2,'props/snd/bell2.wav',0)
r.cut(w3-.05,push(r.t-w3,at('s1',5.4,182,.6,52,(0,0,1.)),dict(distance=4.4)),guest=G,act=[dict(who='s0',at=.1,stand=8),dict(who='s1',at=.4,stand=8)],light=BL('s1',.45),**{**HA,'exposure':.85})
# the plan
S2=r.t; a=r.say('p2',gap=.7); w=r.word('p2',6,a); w2=r.word('p2',10,a)
r.cut(a-.1,push(w-a+.1,at('P',5.4,LA+4,.3,50,(0,0,1.5)),dict(distance=4.4)),guest=[PR()],light=VI('P',1.),**LB)
r.cut(w-.05,push(w2-w,at("P's head",2.6,LA-6,.0,42,(0,0,-.05)),dict(distance=2.)),guest=[PR()],light=VI('P',1.1),**LB); T(r.word('p2',9,a)-.2,w2-.05,'PRINCE TORTHELDRIN',104.,.09)
r.cut(w2-.05,push(r.t-w2,at('I',26.,IA,-1.,56,(0,0,4.)),dict(distance=18.)),guest=[IM()],act=[em('I',.2,15)],shake=.45,**DE); T(r.word('p2',13,a)-.15,r.t-.05,'A DEMON',170.,.09,'FF5040')
# he drank from it
S3=r.t; a=r.say('p3',gap=.6); w=r.word('p3',11,a); w2=r.word('p3',15,a); w3=r.word('p3',17,a)
r.cut(a-.1,push(w-a+.1,spot(-38,805,-23,42.,269,9.,58),dict(distance=34.)),guest=[IM()],**DE)
r.cut(w-.05,push(w2-w,at('P',8.,IA+176,.8,58,(0,0,2.6)),dict(distance=6.8)),guest=[IM(),PR(*de(17.,0),IA+180,IZ)],act=[dict(who='P',at=.2,cast='I') if False else em('P',.2,51)],light=VI('P',1.2),**DE)
r.cut(w2-.05,push(w3-w2,at("P's head",2.8,IA+186,.1,46,(0,0,-.05)),dict(distance=2.3)) if False else push(w3-w2,at('P',4.4,IA,.2,48,(0,0,1.7)),dict(distance=3.6)),guest=[PR(*de(17.,0),IA,IZ)],act=[em('P',.0,51)],light=VI('P',2.4),**DE); T(w2,w3-.05,'EVERY DAY',150.,.09)
r.cut(w3-.05,push(r.t-w3,spot(-38,805,-24,40.,179,8.,58),dict(distance=32.)),guest=[IM()],**DE); T(w3,r.t-.05,'FOR THOUSANDS OF YEARS',88.,.09)
# it worked
a=r.say('p4',gap=.7); w=r.word('p4',3,a); w2=r.word('p4',10,a)
r.cut(a-.1,push(w-a+.1,at("P's head",3.,LA+8,.0,46,(0,0,-.05)),dict(distance=2.3)),guest=[PR()],act=[em('P',.1,1)],light=VI('P',1.2),**LB)
r.cut(w-.05,push(w2-w,at('s1',6.8,LA,.4,54,(0,0,1.3)),dict(distance=5.6)),guest=[SH(f's{j}',*li(0,(j-1)*2.),LA,LZ,j) for j in range(3)],act=[em('s0',.2,4),em('s2',.5,2)],light=VI('s1',1.),**LB); T(w+.4,w2-.05,'YOUNG. POWERFUL.',118.,.09,'C080FF')
r.cut(w2-.05,push(r.t-w2,spot(LX,LY,LZ+3.,24.,175,3.,58),dict(distance=18.)),guest=[PR()],**LB)
# hungry
S5=r.t; a=r.say('p5',gap=.6); w=r.word('p5',7,a); w2=r.word('p5',15,a)
r.cut(a-.1,push(w-a+.1,at('I',15.,IA+6,-1.5,52,(0,0,5.)),dict(distance=10.)),guest=[IM()],act=[em('I',.1,15)],shake=.6,**DE); T(r.word('p5',6,a)-.25,w-.05,'ALWAYS HUNGRY',130.,.09,'FF5040')
r.cut(w-.05,push(w2-w,at('s1',10.,IA+176,1.8,58,(0,0,3.4)),dict(distance=8.4)),guest=[IM()]+[SH(f's{j}',*de(17.+(j%2),(j-1)*2.4),IA+180,IZ,j) for j in range(3)],act=[em(f's{j}',.1,51) for j in range(3)],light=VI('s1',1.8),**DE)
r.cut(w2-.05,push(r.t-w2,at('s1',5.8,LA,.3,52,(0,0,1.)),dict(distance=4.8)),guest=[SH(f's{j}',*li(0,(j-1)*1.7),LA,LZ,j) for j in range(3)],act=[em('s0',.1,18),dict(who='s1',at=.3,stand=8),em('s2',.5,18)],light=VI('s1',.6),**{**LB,'exposure':1.2})
S6=r.t; a=r.say('p6',gap=.8); w=r.word('p6',6,a)
r.cut(a-.1,push(w-a+.1,at('s2',7.4,LA,1.2,54,(0,0,1.)),dict(distance=6.4)),guest=[SH(f's{j}',*li(-1.8*(j//3),((j%3)-1)*1.9),LA,LZ,j) for j in range(6)],light=VI('s1',.7),**LB)
r.cut(w-.05,push(r.t-w,at("P's head",2.6,LA+4,-.05,42,(0,0,-.05)),dict(distance=1.8)),guest=[PR()],light=VI('P',1.),gaze=[look('P',tilt=8.)],**LB); T(r.word('p6',11,a)-.3,r.t-.05,'HE HAD TO CHOOSE',114.,.09)
# he killed them
S7=r.t; a=r.say('p7',gap=.7); w=r.word('p7',6,a)
V3=[SH(f's{j}',*li(4.2,(j-1)*2.),LA+180,LZ,j) for j in range(3)]
r.cut(a-.1,push(w-a+.1,at('P',8.6,LA+34,.8,54,(0,-1.8,1.2)),dict(distance=7.4)),guest=[PR()]+V3,act=[dict(who='P',at=.4,strike='s1'),dict(who='s1',at=.9,stand=7)],light=VI('P',.9),shake=.4,**LB); T(a+.5,w-.05,'HIS OWN PEOPLE',124.,.09,'FF5040'); r.snd(a+.5,'props/snd/stab.wav',-2)
r.cut(w-.05,push(r.t-w,at('P',6.,LA+4,.4,52,(0,0,1.4)),dict(distance=4.8)),guest=[PR()]+V3[1:2],act=[dict(who='s1',at=-3.,stand=7)],light=VI('P',1.1),**{**LB,'from':6.}); T(r.word('p7',9,a),r.t-.05,'MORE FOR HIM',134.,.09)
a=r.say('p8',gap=.8); w=r.word('p8',4,a)
D9=[SH(f's{j}',*li(2.+1.9*(j//3),((j%3)-1)*2.3+.6*(j//3%2)),(j*77)%360,LZ,j) for j in range(8)]
r.cut(a-.1,push(w-a+.1,at('s4',7.,LA,2.4,56,(0,0,.4)),dict(distance=6.)),guest=D9,act=[dict(who=f's{j}',at=-3.,stand=7) for j in range(8)],light=VI('s4',.7),**{**LB,'from':6.})
r.cut(w-.05,push(r.t-w,at('P',9.,LA,3.4,58,(0,0,.8)),dict(distance=12.,height=5.)),guest=[PR()]+D9,act=[dict(who=f's{j}',at=-3.,stand=7) for j in range(8)],light=VI('P',.8),**{**LB,'from':6.}); T(r.word('p8',10,a)-.3,r.t-.05,'NOBODY LEFT TO RULE',100.,.09)
# the ghosts
S9=r.t; a=r.say('p9',gap=.7); w=r.word('p9',5,a); w2=r.word('p9',10,a); w3=r.word('p9',16,a)
GH=[HB(f'g{j}',*co(-2.*(j//3),((j%3)-1)*2.3),180,CZ,j) for j in range(6)]
r.cut(a-.1,push(w-a+.1,at('g1',9.,180,.8,56,(0,0,1.4)),dict(distance=7.6)),guest=GH,light=BL('g1',.8),**HA)
r.cut(w-.05,push(w2-w,at("g1's head",3.4,184,.0,46,(0,0,-.1)),dict(distance=2.6)),guest=GH[1:2],light=BL('g1',1.),**HA); T(w+.1,w2-.05,'THE GHOSTS',150.,.09,'A0D8FF')
r.cut(w2-.05,push(w3-w2,spot(CX,CY,CZ+2.,18.,180,1.4,58),dict(distance=14.)),guest=GH,**HA)
r.cut(w3-.05,push(r.t-w3,at('g2',5.,178,.2,50,(0,0,1.4)),dict(distance=4.)),guest=[HB('g2',*co(0,0),180,CZ,2)],act=[em('g2',.4,18)],light=BL('g2',1.),**HA); T(r.word('p9',21,a)-.3,r.t-.05,'NOT NEEDED',160.,.09,'A0D8FF')
# the ancient
S10=r.t; a=r.say('p10',gap=.7); w=r.word('p10',8,a); w2=r.word('p10',17,a)
r.cut(a-.1,push(w-a+.1,at('A',6.,OA,.3,52,(0,0,1.6)),dict(distance=4.8)),guest=[AN()],act=[em('A',.2,20)],light=BL('A',1.1),**OU)
r.cut(w-.05,push(w2-w,at("A's head",2.8,OA+6,.0,44,(0,0,-.05)),dict(distance=2.2)),guest=[AN()],act=[em('A',.0,1)],light=BL('A',1.2),**OU); T(r.word('p10',11,a)-.1,w2-.05,'"THE AGE IS OVER"',112.,.09,'A0D8FF')
r.cut(w2-.05,push(r.t-w2,at("A's head",2.,OA-4,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[AN()],light=BL('A',1.2),**OU); T(w2,r.t-.05,'"END THIS"',150.,.09,'A0D8FF')
# the end
S11=r.t; a=r.say('p11',gap=.4); w=r.word('p11',5,a); w2=r.word('p11',11,a); w3=r.word('p11',15,a); w4=r.word('p11',20,a); r.end=r.t+3.
TM=[g1(n,n,f,*de(14.,s),IA+180,IZ,without=[0]) for n,f,s in (('Maren',C5,-2.6),('Morgan',C5,2.6),('Perrin',C5,0.))]
r.cut(a-.1,push(w-a+.1,at('Perrin',11.,IA+170,2.,60,(0,0,4.)),dict(distance=9.4)),guest=[IM()]+TM,act=[dict(who='Maren',at=.1,strike='I'),dict(who='Morgan',at=.3,strike='I'),dict(who='Perrin',at=.0,cast=[133,'I']) if False else dict(who='Perrin',at=.2,strike='I'),dict(who='I',at=1.1,stand=7)],shake=.5,light=VI('Perrin',1.),**DE)
r.cut(w-.05,push(w2-w,spot(LX,LY,LZ+3.,26.,265,2.,58),dict(distance=19.)),guest=[PR()],light=VI('P',1.),**LB)
r.cut(w2-.05,push(w3-w2,at('P',6.,LA+4,.3,50,(0,0,1.5)),dict(distance=4.8)),guest=[PR()],light=VI('P',1.1),**LB); T(w2,w3-.05,'A LIBRARY',150.,.09)
r.cut(w3-.05,push(w4-w3,at("P's head",2.6,LA-4,.0,42,(0,0,-.05)),dict(distance=1.9)),guest=[PR()],light=VI('P',1.2),**LB); T(w3,w4-.05,'TO LIVE FOREVER',118.,.09)
r.cut(w4-.05,push(r.end-w4,at('P',6.,LA+178,1.4,54,(0,0,1.4)),dict(distance=13.,height=3.4)),guest=[PR()],light=VI('P',.8),**LB); T(r.word('p11',24,a)-.4,r.end,'ALONE',190.,.09,'FF5040')
music(r,0,S1,'pa',-11,.1,.5); music(r,S1,S2-S1,'pb',-10); music(r,S2,S5-S2,'pc',-11); music(r,S5,S7-S5,'pd',-10); music(r,S7,S9-S7,'pe',-12); music(r,S9,S11-S9,'pa',-10); music(r,S11,r.end-S11,'pd',-8,.3,1.4)
r.write()
