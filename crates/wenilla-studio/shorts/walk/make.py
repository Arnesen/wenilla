import sys; sys.path.insert(0,'.')
from epic import *
r=begin('walk'); T=titles(r)
mus(wa=r'CityMusic\Stormwind\stormwind07-zone',wb=r'Musical Moments\gloomy\gloomy01',wc=r'CityMusic\Stormwind\Stormwind_intro-moment',wd=r'Musical Moments\mystery\mystery04-zone',we=r'Musical Moments\battle\battle02',wf=r'Musical Moments\Sacred\sacred01')
fx(roar=r'Creature\Dragons\DragonAggro',boom=r'Spells\InfernalImpactBase',stab=r'Doodad\BellTollAlliance')
LK_='Lady Katrana Prestor'
TR={'take':'../takes/throne.take','mark':'throne','from':3.,'exposure':1.3,'hide':['Pippa','Lens',LK_,'Highlord Bolvar Fordragon','Anduin Wrynn']}
SW={**OUT,'exposure':1.3,'minute':800,'hide':['Pippa','Lens','General Marcus Jonathan']}; CE_={**BT,'exposure':1.7,'hide':['Pippa','Lens','Marshal Windsor']}
PTS=[tuple(map(float,l.split())) for l in open('props/sw_points.txt') if l.strip()]
SZ=lambda x,y: min(PTS,key=lambda p:(p[0]-x)**2+(p[1]-y)**2)[2]  # the street's height, from the city's own people
def run(who,*ks,how='run'): return dict(who=who,how=how,ground=False,floor=True,key=[dict(at=k[0],place=[k[1],k[2],SZ(k[1],k[2])]) for k in ks])
def go(g,a,dist,T): x,y=g['place'][:2]; p=pt(x,y,a,dist,0); return run(g['who'],(0,x,y),(T,*p))
W=lambda x,y,yaw,z=0,n='W',md=9052: m1(n,md,x,y,yaw,1.,z or SZ(x,y))
GD=lambda n,x,y,yaw,z=0: m1(n,3167,x,y,yaw,1.,z or SZ(x,y))
JN=lambda x=-8958.,y=518.5,yaw=220: m1('J',1688,x,y,yaw,1.,SZ(x,y))
LA=lambda n='L': m1(n,8769,-8437.4,331.6,130,1.,122.6); BO=lambda n='B',x=-8441.,y=328.2,yaw=131,z=122.6: m1(n,5566,x,y,yaw,1.,z); AN=lambda: m1('A',11655,-8439.6,330.6,134,1.,122.6)
WX,WY,WZ=-8446.9,339.9,121.4; WT=lambda f=0,s=0,yaw=310,**k: W(*pt(WX,WY,310,f,s),yaw,WZ,**k)
ONX=dict(who='O',model=8570,place=[-8426.5,317.5,120.6],yaw=134)
FIR=[dict(place=[-8430,322,128],color=[2.4,.7,.2],range=16,flicker=.3)]
GL=lambda w,b=1.,p=(1.8,1.2,2.6),rng=8.: [lamp(w,(2.8*b,2.3*b,1.6*b),p,rng)]
CLX,CLY,CLZ=316.,-226.,-77.
def lane(x,y,a,n,gap=2.6,step=4.2,z=0,f0=3.): # two rows of guards that face each other
    return [GD(f'g{j}',*pt(x,y,a,f0+step*(j//2),gap*(1 if j%2 else -1)),(a+(-90 if j%2 else 90))%360,z) for j in range(n)]
G1=(-8975.,503.,38); S1_=(-8900.,564.,41); S2_=(-8664.,551.,330); K1=(-8585.,486.,314); K2=(-8487.,391.,309)
# hook
r.t=.2; a=r.say('w0',gap=.5); w=r.word('w0',8,a)
r.cut(0,push(w+.05,spot(-8975,503,99,26.,218,5.,56),dict(distance=22.)),**SW); T(.1,w-.05,'THE BEST QUEST',118.,.09)
g=W(*S1_); L=r.t-w+.3
r.cut(w-.05,push(r.t-w,at('W',6.4,S1_[2]+4,.2,54,(0,0,1.6)),dict(distance=6.8)),guest=[g]+lane(*S1_,8),path=[go(g,S1_[2],4.*L,L)],light=GL('W',.6),**SW); T(w,r.t-.05,'A MAN, WALKING',118.,.09,'FFFFFF')
# who he is
S1=r.t; a=r.say('w1',gap=.6); w=r.word('w1',5,a); w2=r.word('w1',11,a)
r.cut(a-.1,push(w-a+.1,at('W',5.,222,.2,50,(0,0,1.6)),dict(distance=3.8)),guest=[W(-8960.,515.,218)],light=GL('W',.8),**SW); T(r.word('w1',3,a)-.1,w-.05,'REGINALD WINDSOR',104.,.09)
r.cut(w-.05,push(w2-w,at('W',7.4,222,.6,54,(0,0,1.6)),dict(distance=6.)),guest=[W(-8960.,515.,218)]+[GD(f'g{j}',*pt(-8960.,515.,218,-1.6,s),218) for j,s in enumerate((-1.6,1.6))],light=GL('W',.8),**SW)
r.cut(w2-.05,push(r.t-w2,at("W's head",2.8,224,.0,46,(0,0,-.05)),dict(distance=2.2)),guest=[W(-8960.,515.,218)],light=CD('W',.8) if 'CD' in globals() else BLU('W',.7),**SW)
a=r.say('w2',gap=.8); w=r.word('w2',8,a)
r.cut(a-.1,push(w-a+.1,spot(-8439,330.6,124.2,9.,134,1.,50),dict(distance=5.4)),guest=[LA(),AN(),BO()],**TR)
r.cut(w-.05,push(r.t-w,at("L's head",2.2,134,.0,42,(0,0,-.05)),dict(distance=1.3)),guest=[LA()],light=RD('L',.7,(1.4,1.,2.2),6.),**TR); T(w,r.t-.1,'A DRAGON',160.,.09,'FF5040'); r.snd(w+.3,'props/snd/stab.wav',-2)
# the cell
S3=r.t; a=r.say('w3',gap=.6); w=r.word('w3',4,a); w2=r.word('w3',13,a)
PRS=lambda f=0,s=0,yaw=72,n='W': W(*pt(CLX,CLY,72,f,s),yaw,CLZ,n,8707)
r.cut(a-.1,push(w-a+.1,at('W',4.,222,.1,50,(0,0,1.6)),dict(distance=3.4)),guest=[W(-8960.,515.,218)],act=[em('W',.1,25)],light=GL('W',.8),**SW); r.add('picture',at=a+.2,until=w-.05,file='../props/item/deed.png',x=.5,y=.17,width=.24); T(a+.2,w-.05,'THE PROOF',96.,.255,'FFFFFF')
DI=[m1(f'd{j}',(6055,6056)[j%2],*pt(CLX,CLY,72,1.7,s),252,1.,CLZ) for j,s in enumerate((-1.1,1.1))]
r.cut(w-.05,push(w2-w,at('W',5.4,40,.8,56,(0,0,1.2)),dict(distance=4.6)),guest=[PRS(-.6)]+DI,act=[dict(who='d0',at=.1,strike='W'),dict(who='d1',at=.5,strike='W'),dict(who='W',at=1.,stand=8)],light=GL('W',.8),shake=.4,**CE_); T(r.word('w3',6,a)-.05,w2-.05,'THE DARK IRONS',112.,.09,'FF5040')
r.cut(w2-.05,push(r.t-w2,at('W',3.6,76,.6,52,(0,0,.8)),dict(distance=4.6)),guest=[PRS(-.6)],act=[dict(who='W',at=-3.,stand=1)],gaze=[look('W',tilt=14.)],light=GL('W',.6),**{**CE_,'from':6.})
a=r.say('w4',gap=.7); w=r.word('w4',4,a); w2=r.word('w4',12,a)
ME=lambda f,s,yaw: g1('Me','Maren',C5,*pt(CLX,CLY,72,f,s),yaw,CLZ,without=[0])
r.cut(a-.1,push(w-a+.1,at('W',4.8,30,.6,54,(.4,.8,1.4)),dict(distance=4.2)),guest=[PRS(-.6),ME(1.4,0,252)],act=[em('Me',.1,2)],light=GL('W',.8),**CE_)
r.cut(w-.05,push(w2-w,at("W's head",2.6,80,.0,46,(0,0,-.05)),dict(distance=2.1)),guest=[PRS()],act=[em('W',.4,1)],light=GL('W',.9),**CE_)
r.cut(w2-.05,push(r.t-w2,spot(-8975,503,98,34.,218,3.,56),dict(distance=28.)),**SW); T(w2,r.t-.1,'"MEET ME AT THE GATES"',84.,.09,'FFFFFF')
# the gate
S5=r.t; a=r.say('w5',gap=.6); w=r.word('w5',4,a); w2=r.word('w5',8,a); X,Y,A=G1; g=W(X,Y,A); L=w-a+.3
WALL_=[GD(f'g{j}',*pt(X,Y,A,9.+(abs(j-2)%2)*.4,(j-2)*1.5),(A+180)%360) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('W',7.,A+184,.8,56,(0,.5,1.7)),dict(distance=8.)),guest=[W(*pt(X,Y,A,-8.,0),A)],path=[run('W',(0,*pt(X,Y,A,-8.,0)),(L,*pt(X,Y,A,-8.+3.4*L,0)))],light=BLU('W',.4),**SW)
r.cut(w-.05,push(w2-w,at("W's head",3.4,A+6,.0,46,(0,0,-.05)),dict(distance=2.6)),guest=[g],light=GL('W',.8),**SW); T(w,w2-.05,'ONE OLD SOLDIER',108.,.09)
r.cut(w2-.05,push(r.t-w2,at('W',5.4,A+186,.5,58,(1.4,1.1,1.6)),dict(distance=6.6)),guest=[g]+WALL_,light=BLU('g2',.6),**SW); T(w2+.4,r.t-.1,'THE WHOLE CITY GUARD',90.,.09,'6AA8FF')
S6=r.t; a=r.say('w6',gap=.9); w=r.word('w6',6,a); w2=r.word('w6',11,a); Jx,Jy=pt(X,Y,A,2.6,0)
r.cut(a-.1,push(w-a+.1,at('W',6.4,A+70,.4,54,(1.2,1.,1.5)),dict(distance=5.6)),guest=[g,JN(Jx,Jy,A+180)]+WALL_[1:4],light=GL('W',.7),**SW)
r.cut(w-.05,push(w2-w,at("W's head",2.8,A+16,.0,46,(0,0,-.05)),dict(distance=2.3)),guest=[g],act=[em('W',.1,1)],light=GL('W',.9),**SW)
r.cut(w2-.05,push(r.t-w2,at('W',6.,A+184,.6,58,(1.4,1.,1.7)),dict(distance=7.4)),guest=[g]+WALL_,path=[run(f'g{j}',(.1,*pt(X,Y,A,9.+(abs(j-2)%2)*.4,(j-2)*1.5)),(1.6,*pt(X,Y,A,9.+(abs(j-2)%2)*1.6,(j-2)*1.2+(2.8 if j>2 else -2.8 if j<2 else 3.6)))) for j in range(5)],light=BLU('W',.4),**SW); T(r.word('w6',13,a)-.15,r.t-.1,'THEY STEP ASIDE',108.,.09)
# the walk
S7=r.t; a=r.say('w7',gap=1.1); w=r.word('w7',3,a); w2=r.word('w7',10,a); w3=r.word('w7',14,a)
g=W(*S1_); L=w-a+.3
r.cut(a-.1,push(w-a+.1,at('W',8.,S1_[2]+4,.3,54,(0,0,1.6)),dict(distance=8.4)),guest=[g]+lane(*S1_,8),path=[go(g,S1_[2],3.6*L,L)],light=GL('W',.5),**SW)
g=W(*pt(*S1_,-1.,0),S1_[2]); L=w2-w+.3
r.cut(w-.05,push(w2-w,at('W',6.6,S1_[2]+186,1.3,58,(0,0,1.7)),dict(distance=7.6)),guest=[g]+lane(*S1_,8),path=[go(g,S1_[2],3.6*L,L)],light=GL('W',.4),**SW)
g=W(*K1); L=w3-w2+.3; LN=lane(*K1,10)
r.cut(w2-.05,push(w3-w2,at('W',6.2,K1[2]+10,.2,56,(0,0,1.6)),dict(distance=6.6)),guest=[g]+LN,path=[go(g,K1[2],3.6*L,L)],act=[em(f'g{j}',.12*(j//2),66) for j in range(10)],light=GL('W',.5),**SW)
r.cut(w3-.05,push(r.t-w3,at('g2',4.6,K1[2]+150,.2,52,(0,.6,1.6)),dict(distance=3.8)),guest=LN[:8],act=[em(f'g{j}',.1*(j//2),66) for j in range(8)],light=GL('g2',.5),**SW); T(w3+.3,r.t-.1,'"A LIVING LEGEND"',100.,.09,'FFFFFF')
# throne
S8=r.t; a=r.say('w8',gap=.7); w=r.word('w8',7,a); KH={**TR,'hide':['Pippa','Lens',LK_,'Highlord Bolvar Fordragon','Anduin Wrynn']}
g=dict(WT()); L=w-a+.3
r.cut(a-.1,push(w-a+.1,at('W',5.8,128,.5,56,(0,0,1.7)),dict(distance=6.8)),guest=[WT(-3.4*L),LA(),AN(),BO()],path=[run('W',(0,*pt(WX,WY,310,-3.4*L,0)),(L,WX,WY))],light=GL('W',.6),**KH)
r.cut(w-.05,push(r.t-w,at("W's head",2.8,306,.0,46,(0,0,-.05)),dict(distance=2.2)),guest=[WT()],act=[em('W',.3,25)],light=GL('W',.9),**TR); T(r.word('w8',9,a)-.1,r.t-.1,'"THE MASQUERADE IS OVER"',80.,.09,'FFFFFF')
# the dragon
S9=r.t; a=r.say('w9',gap=1.4); w=r.word('w9',6,a); w2=r.word('w9',11,a)
r.cut(a-.1,push(w-a+.1,at('W',6.4,130,.6,56,(1.2,0,1.8)),dict(distance=5.6)),guest=[WT(),LA(),AN(),BO()],act=[em('W',.1,1)],light=GL('W',.6),**TR); r.add('picture',at=a+.1,until=w-.05,file='../props/item/deed.png',x=.5,y=.17,width=.24)
r.cut(w-.05,push(w2-w,at("L's head",2.2,136,.0,42,(0,0,-.05)),dict(distance=1.)),guest=[LA()],light=RD('L',.8,(1.4,1.,2.2),6.),**TR)
r.cut(w2-.05,[key(0,look=[-8439,330.5,123.6],distance=6.5,angle=134,height=-.9,fov=50),key(r.t-w2,look=[-8437,328.5,127.6],distance=15,angle=134,height=-3.2,fov=58)],guest=[ONX],flash=True,shake=.8,light=FIR,**{**TR,'exposure':.8}); T(r.word('w9',16,a),r.t-.05,'ONYXIA',200.,.09,'FF3020'); r.snd(w2,'props/snd/roar.wav',1.); r.snd(w2,'props/snd/boom.wav',-3.)
# she kills him
S10=r.t; a=r.say('w10',gap=1.); w=r.word('w10',8,a)
r.cut(a-.1,[key(0,look=[-8436,327.5,128.6],distance=15,angle=140,height=-2.6,fov=50),key(w-a+.1,look=[-8435,326.5,129.4],distance=11,angle=136,height=-2.4,fov=46)],guest=[ONX],act=[em('O',.2,1)],light=FIR,**{**TR,'exposure':.9}); T(r.word('w10',2,a),w-.1,'"DID YOU SURVIVE?"',100.,.09,'FF5040')
r.cut(w-.05,push(r.t-w,at('W',7.,262,1.6,56,(0,0,1.2)),dict(distance=5.8)),guest=[WT()],act=[dict(who='W',at=.35,stand=7)],light=[lamp('W',(7.,2.4,.6),(1.6,1.,2.4),10.)],shake=1.,flash=True,**TR); r.snd(w+.1,'props/snd/boom.wav',1.); r.snd(w+.9,'props/snd/stab.wav',-1.)
# the medallion
S11=r.t; a=r.say('w11',gap=.8); w=r.word('w11',7,a); w2=r.word('w11',12,a)
r.cut(a-.1,push(w-a+.1,at('W',5.4,250,2.4,50,(0,0,.4)),dict(distance=4.4)),guest=[WT()],act=[fall('W',-4.)],light=GL('W',.7),**{**TR,'from':7.})
BK=m1('B',5566,*pt(WX,WY,310,1.2,.4),140,1.,WZ)
r.cut(w-.05,push(w2-w,at('B',4.8,180,.8,52,(-.4,.3,.9)),dict(distance=4.)),guest=[WT(),BK],act=[fall('W',-4.),dict(who='B',at=-3.,stand=8)],light=GL('B',.8),**{**TR,'from':7.}); T(w+.2,w2-.05,'BOLVAR',150.,.09,'6AA8FF')
r.cut(w2-.05,push(r.t-w2,at("B's head",2.4,134,.0,44,(0,0,-.05)),dict(distance=1.9)),guest=[m1('B',5566,*pt(WX,WY,310,1.2,.4),140,1.,WZ)],light=GL('B',.9),**TR); T(w2,r.t-.1,'THE SPELL IS BROKEN',96.,.09)
# every time
S12=r.t; a=r.say('w12',gap=.4); w=r.word('w12',5,a); w2=r.word('w12',12,a); w3=r.word('w12',17,a); r.end=r.t+3.4
g=W(*S1_); L=w-a+.3
r.cut(a-.1,push(w-a+.1,at('W',7.,S1_[2]+4,.3,54,(0,0,1.6)),dict(distance=7.4)),guest=[g],path=[go(g,S1_[2],3.6*L,L)],light=GL('W',.5),**SW)
PP=[('Maren',C5),('Perrin',C5),('Morgan',C5),('Elaran',C2),('Faelan',C6),('Belmar',P10)]
CR=[g1(f'q{j}',PP[j%6][0],PP[j%6][1],*pt(*S1_,4.+1.9*(j//2),3.4*(1 if j%2 else -1)),(S1_[2]+(-90 if j%2 else 90))%360,92.8,without=[0,14]) for j in range(6)]
L=w2-w+.3
r.cut(w-.05,push(w2-w,at('W',7.6,S1_[2]+186,1.2,58,(0,0,1.6)),dict(distance=8.)),guest=[g]+CR,path=[go(g,S1_[2],2.6*L,L)],light=GL('W',.4),**SW)
r.cut(w2-.05,push(w3-w2,at('q2',5.8,S1_[2]+72,.4,54,(0,0,1.3)),dict(distance=4.8)),guest=CR,act=[dict(who=f'q{j}',at=.5+.3*(j//2),stand=8) for j in range(6)],light=GL('q2',.5),**SW); T(w2,w3-.05,'THEY KNEW',140.,.09)
g=W(*G1); L=r.end-w3+.3
r.cut(w3-.05,push(r.end-w3,at('W',6.,G1[2]+182,.8,56,(0,0,1.7)),dict(distance=15.,height=4.)),guest=[g],path=[go(g,G1[2],1.6*L,L)],light=GL('W',.4),**SW); T(r.t-.3,r.end,'THE GREAT MASQUERADE',92.,.09); T(r.t+.3,r.end,'STILL THERE, IN FOREVER',70.,.15,'FFFFFF')
music(r,0,S3,'wa',-11,.1,.6); music(r,S3,S5-S3,'wb',-10); music(r,S5,S7-S5,'wd',-11); music(r,S7,S9-S7,'wc',-8); music(r,S9,S11-S9,'we',-11); music(r,S11,r.end-S11,'wf',-8,.4,1.6)
r.write()
