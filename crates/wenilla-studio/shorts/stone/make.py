import sys; sys.path.insert(0,'.')
from epic import *
r=begin('stone'); T=titles(r)
mus(sa=r'Musical Moments\mystery\mystery04-zone',sb=r'Musical Moments\Sacred\sacred02',sc=r'Musical Moments\spooky\spooky01-moment',sd=r'CityMusic\Ironforge\IronForge Walking 01',se=r'Musical Moments\haunted\haunted02')
fx(stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
HX_,HY_,HZ=104.,262.,-51.5; SX_,SY_,SZ=-60.,268.,-48.; DX,DY,DZ=148.,300.,-51.5; ST='C8D8FF'
H=['Lens','Archaedas','Stone Keeper','Earthen Sculptor','Earthen Hallshaper','Earthen Custodian','Earthen Guardian','Vault Warder']
HL={'take':'../takes/ulda.take','mark':'hall','from':2.,'exposure':1.6,'hide':H}; SC={**HL,'mark':'sculpt'}; DI={**HL,'mark':'discs'}
IF={**OUT,'exposure':2.0,'hide':['King Magni Bronzebeard','Pippa','Lens']}; SN={**OUT,'exposure':1.25}
EA=lambda n,x,y,yaw,z=HZ,j=0: m1(n,(6009,6025,6026)[j%3],x,y,yaw,1.,z)
TG=lambda n,x,y,yaw,z=0,j=0: m1(n,(830,764,976)[j%3],x,y,yaw,1.,z)
DW=lambda n,x,y,yaw,z=0,md=3594: m1(n,md,x,y,yaw,1.,z)
A0=29
def h(f,s): return pt(HX_,HY_-4.,A0,f,s)
def team(n,f=0,sp=2.,row=4,mk=EA,pre='e',yaw=A0): return [mk(f'{pre}{j}',*h(f-1.9*(j//row),((j%row)-(row-1)/2)*sp+(.7 if (j//row)%2 else 0)),yaw,HZ,j) for j in range(n)]
SL=lambda w,b=1.,p=(2.,1.4,2.6),rng=9.: [lamp(w,(2.6*b,2.8*b,2.6*b),p,rng)]
WL=lambda w,b=1.,p=(1.6,1.2,2.),rng=8.: [lamp(w,(3.2*b,2.3*b,1.4*b),p,rng)]
HA_={**HL,'hide':[x for x in H if x!='Archaedas']}
EX,EY,EZ=-4636.,-1302.,503.; WX_,WY_=-3592.,-1995.
KI=lambda: g1('K','King Magni Bronzebeard',C2,-4918.,-940.,90,501.6); IM_={**OUT,'exposure':1.45,'minute':720,'hide':['Pippa','Lens','Ironforge Guard','King Magni Bronzebeard']}
# hook
r.t=.2; a=r.say('s0',gap=.6); w=r.word('s0',5,a)
r.cut(0,push(w+.05,at("K's head",3.2,91,.3,44,(0,0,-.1)),dict(distance=2.5)),guest=[KI()],light=WL('K',1.1),**IM_); T(.1,w-.05,'EVERY DWARF',130.,.09)
r.cut(w-.05,push(r.t-w,at("K's head",2.4,87,.2,42,(0,0,-.05)),dict(distance=1.7)),guest=[KI()],light=WL('K',1.1),**IM_); T(w,r.t-.05,'IS BROKEN',150.,.09,'FF5040'); r.snd(w,'props/snd/stab.wav',-2)
# titans
S1=r.t; a=r.say('s1',gap=.7); w=r.word('s1',11,a); w2=r.word('s1',15,a); w3=r.word('s1',19,a)
r.cut(a-.1,push(w-a+.1,at('Archaedas',17.,209,-1.,58,(0,0,6.4)),dict(distance=14.)),light=SL('Archaedas',1.6,(6.,3.,8.),24.),**HA_); T(r.word('s1',5,a)-.1,w-.05,'THE TITANS',140.,.09)
r.cut(w-.05,push(w2-w,spot(HX_,HY_,HZ+3.,24.,209,2.,56),dict(distance=20.)),**HL)
r.cut(w2-.05,push(w3-w2,at('e1',9.,A0,.8,54,(0,-1.,1.5)),dict(distance=7.6)),guest=team(8),light=SL('e1',.9),**HL)
r.cut(w3-.05,push(r.t-w3,at("e1's head",2.8,A0+8,.0,46,(0,0,-.05)),dict(distance=2.1)),guest=team(2),light=SL('e1',1.),**HL); T(w3,r.t-.05,'OUT OF STONE',126.,.09,ST)
a=r.say('s2',gap=.6); w=r.word('s2',5,a); w2=r.word('s2',10,a)
r.cut(a-.1,push(w-a+.1,at('e1',5.4,A0,.2,50,(0,0,1.4)),dict(distance=4.6)),guest=team(2),light=SL('e1',1.),**HL); T(r.word('s2',4,a)-.1,w-.05,'THE EARTHEN',130.,.09,ST)
G=[EA('e0',*h(0,0),A0),m1('x',5985,*h(3.,0),A0+180,1.4,HZ)]
r.cut(w-.05,push(w2-w,at('e0',7.,A0+66,.6,54,(1.4,0,1.2)),dict(distance=6.)),guest=G,act=[dict(who='x',at=.1,strike='e0'),dict(who='e0',at=.6,strike='x'),dict(who='x',at=1.1,stand=7)],light=SL('e0',1.),shake=.3,**HL)
r.cut(w2-.05,push(r.t-w2,spot(DX,DY,DZ+3.,15.,60,1.4,58),dict(distance=11.)),guest=[EA('e0',*pt(DX,DY,60,-1.,1.6),60,DZ,1),EA('e1',*pt(DX,DY,60,-.4,-1.8),240,DZ,2)],**DI)
# the mistake
S3=r.t; a=r.say('s3',gap=.7); w=r.word('s3',7,a); w2=r.word('s3',12,a)
r.cut(a-.1,push(w-a+.1,at('e1',8.,A0,.6,54,(0,-1.,1.4)),dict(distance=6.8)),guest=team(6),light=SL('e1',.8),**HL)
r.cut(w-.05,push(w2-w,at("e1's head",2.6,A0-10,.0,44,(0,0,-.05)),dict(distance=2.)),guest=team(2),light=SL('e1',.8),gaze=[look('e1',tilt=12.)],**HL); T(w+.1,w2-.05,'A MISTAKE',150.,.09,'FF5040')
r.cut(w2-.05,push(r.t-w2,at('e1',5.4,A0+20,.6,52,(0,0,1.1)),dict(distance=4.4)),guest=team(3),act=[dict(who='e1',at=.5,stand=8),em('e0',.6,18)],light=GRN('e1',.7),shake=.3,**HL)
# troggs
S4=r.t; a=r.say('s4',gap=.7); w=r.word('s4',6,a); w2=r.word('s4',13,a); w3=r.word('s4',17,a)
r.cut(a-.1,push(w-a+.1,at('t0',4.4,A0,.2,50,(0,0,1.1)),dict(distance=3.4)),guest=[TG('t0',*h(0,0),A0,HZ)],act=[em('t0',.3,15)],light=GRN('t0',.8),shake=.3,**HL); T(r.word('s4',3,a),w-.05,'LOST THEIR MINDS',106.,.09,'60FF80')
r.cut(w-.05,push(w2-w,at('t1',7.,A0+4,1.,54,(0,0,1.)),dict(distance=5.8)),guest=[TG(f't{j}',*h(-1.8*(j//3),((j%3)-1)*2.1),A0+(j*37%50)-25,HZ,j) for j in range(6)],act=[dict(who='t0',at=.3,strike='t1'),dict(who='t1',at=.8,strike='t0')],light=GRN('t1',.6),**HL)
KHX,KHY=-5695.,-3812.
r.cut(w2-.05,push(w3-w2,at('t1',7.4,60,.5,54,(0,0,1.)),dict(distance=6.)),guest=[TG(f't{j}',*pt(KHX,KHY,60,-1.8*(j//3),((j%3)-1)*2.),60,0,j) for j in range(5)],light=WL('t1',.6),**SN)
r.cut(w3-.05,push(r.t-w3,at("t0's head",2.4,62,.0,46,(0,0,-.05)),dict(distance=1.8)),guest=[TG('t0',KHX,KHY,60)],act=[em('t0',.1,15)],light=WL('t0',.8),shake=.3,**SN); T(r.word('s4',20,a)-.2,r.t-.05,'TROGGS',180.,.09,'60FF80')
# soft
S5=r.t; a=r.say('s5',gap=.5); w=r.word('s5',7,a); w2=r.word('s5',12,a); w3=r.word('s5',15,a)
r.cut(a-.1,push(w-a+.1,at('e0',4.4,A0,.2,50,(0,0,1.4)),dict(distance=3.6)),guest=[EA('e0',*h(0,0),A0)],act=[em('e0',.4,18)],light=SL('e0',1.),**HL)
r.cut(w-.05,push(w2-w,at('d0',4.,A0,.1,50,(0,0,1.1)),dict(distance=3.2)),guest=[DW('d0',*h(0,0),A0,HZ,825)],act=[em('d0',.3,6)],light=WL('d0',1.),flash=True,**HL); T(w,w2-.05,'STONE TO SKIN',118.,.09,ST)
r.cut(w2-.05,push(w3-w2,at('d1',5.,A0,.2,52,(0,0,1.)),dict(distance=4.4)),guest=[DW(f'd{j}',*h(0,(j-1)*1.4),A0,HZ,(825,3785,1598)[j]) for j in range(3)],act=[em('d1',.0,20),em('d0',.2,7)],light=WL('d1',1.),**HL)
FB=[DW(f'd{j}',*pt(-4841.,-857.,279,0,(j-1)*1.3),279,502.,(3047,1598,3524)[j]) for j in range(3)]
r.cut(w3-.05,push(r.t-w3,at('d0',4.6,279,.2,52,(0,.6,1.)),dict(distance=3.8)),guest=FB,act=[em('d0',.1,7),em('d1',.2,7),em('d2',.0,7)],light=WL('d0',.9),**{**IF,'hide':['Pippa','Lens','Innkeeper Firebrew']}); T(w3,r.t-.05,'THIRSTY',170.,.09)
a=r.say('s6',gap=.8)
r.cut(a-.1,push(r.t-a+.1,at("d0's head",2.2,281,.0,46,(0,0,-.05)),dict(distance=1.6)),guest=FB[:1],act=[em('d0',.3,4)],light=WL('d0',.9),**{**IF,'hide':['Pippa','Lens','Innkeeper Firebrew']}); T(a+.4,r.t-.05,'DWARVES',170.,.09)
# no idea
S7=r.t; a=r.say('s7',gap=.6); w=r.word('s7',5,a); w2=r.word('s7',16,a)
r.cut(a-.1,push(w-a+.1,at('K',5.2,91,.4,50,(0,0,1.1)),dict(distance=4.2)),guest=[KI()],act=[em('K',.2,6)],light=WL('K',1.1),**IM_)
r.cut(w-.05,push(w2-w,spot(-4918,-940,506,26.,131,4.,58),dict(distance=20.)),**{**IF,'exposure':1.6}); T(r.word('s7',11,a),w2-.05,'AT HOME IN A MOUNTAIN',88.,.09)
r.cut(w2-.05,push(r.t-w2,at("K's head",2.6,87,.3,44,(0,0,-.1)),dict(distance=2.)),guest=[KI()],light=WL('K',1.1),gaze=[look('K',tilt=-10.)],**IM_)
# they dig
S8=r.t; a=r.say('s8',gap=.7); w=r.word('s8',5,a); w2=r.word('s8',13,a); w3=r.word('s8',19,a)
DG=[DW(f'd{j}',*pt(-5703.,-3800.,63,-1.8*(j//3),((j%3)-1)*1.9),(63,110,20)[j%3],0,(3785,1968,3437)[j%3]) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('d1',7.4,66,1.,54,(0,0,1.)),dict(distance=6.4)),guest=DG,act=[em(f'd{j}',.2*j,(38,1,25)[j%3]) for j in range(5)],light=WL('d1',.5),**{**SN,'hide':['Pippa','Lens','Magmar Fellhew','Prospector Ironband']})
r.cut(w-.05,push(w2-w,at('d0',4.8,152,.2,52,(0,0,1.)),dict(distance=3.8)),guest=[DW('d0',EX,EY,152,EZ,3594)],act=[em('d0',.3,1)],light=WL('d0',2.2),**{**IF,'hide':['Pippa','Lens','Prospector Stormpike']}); T(r.word('s8',9,a)-.2,w2-.05,"THE EXPLORERS' LEAGUE",88.,.09)
r.cut(w2-.05,push(w3-w2,spot(DX,DY,DZ+2.,12.,240,1.,56),dict(distance=9.)),**DI); T(r.word('s8',18,a)-.2,w3-.05,'NOT GOLD',150.,.09,'FFFFFF')
r.cut(w3-.05,push(r.t-w3,at("d0's head",2.4,150,.0,46,(0,0,-.05)),dict(distance=1.8)),guest=[DW('d0',EX,EY,152,EZ,3594)],light=WL('d0',2.2),**{**IF,'hide':['Pippa','Lens','Prospector Stormpike']}); T(w3+.3,r.t-.05,'THEIR PARENTS',124.,.09)
# the machine
S9=r.t; a=r.say('s9',gap=.7); w=r.word('s9',12,a); w2=r.word('s9',19,a)
NK=m1('N',6589,*pt(DX,DY,60,-1.6,0),60,1.,DZ)
r.cut(a-.1,push(w-a+.1,spot(DX,DY,DZ+2.6,16.,60,1.,58),dict(distance=10.)),guest=[NK],light=BLU('N',1.2),**DI); T(r.word('s9',5,a)-.1,w-.05,'ULDAMAN',160.,.09,'60C0FF')
r.cut(w-.05,push(w2-w,at('N',7.,66,.8,56,(1.6,0,1.6)),dict(distance=6.)),guest=[NK,g1('Me','Haldric' if False else 'Maren',C5,*pt(DX,DY,60,1.6,.4),240,DZ,without=[0])],act=[em('Me',.1,6)],light=BLU('N',1.2),**DI)
r.cut(w2-.05,push(r.t-w2,at("N's head",3.4,60,.0,48,(0,0,-.1)),dict(distance=2.5)),guest=[NK],act=[em('N',.1,1)],light=BLU('N',1.4),**DI)
a=r.say('s10',gap=.7); w=r.word('s10',7,a); w2=r.word('s10',11,a)
r.cut(a-.1,push(w-a+.1,at('N',9.,60,.6,56,(0,0,2.9)),dict(distance=7.6)),guest=[NK],act=[em('N',.1,1)],light=BLU('N',1.3),**DI); T(r.word('s10',6,a)-.1,w-.05,'"A MISTAKE"',130.,.09,'60C0FF')
r.cut(w-.05,push(w2-w,at('K',4.8,91,.4,50,(0,0,1.1)),dict(distance=4.)),guest=[KI()],act=[em('K',.1,4)],light=WL('K',1.1),**IM_); T(w,w2-.05,'"BUT A GOOD ONE"',110.,.09,'60C0FF')
r.cut(w2-.05,push(r.t-w2,at('d0',5.,279,.4,54,(0,.6,1.)),dict(distance=4.2)),guest=FB,act=[em('d0',.1,4),em('d1',.3,4),em('d2',.2,94)],light=WL('d0',1.),**{**IF,'hide':['Pippa','Lens','Innkeeper Firebrew']}); T(w2,r.t-.05,'WORTH KEEPING',120.,.09)
# family
S11=r.t; a=r.say('s11',gap=.4); w=r.word('s11',4,a); w2=r.word('s11',9,a); r.end=r.t+3.
r.cut(a-.1,push(w-a+.1,at('d0',4.8,60,.2,52,(0,0,1.)),dict(distance=4.2)),guest=[DW('d0',KHX,KHY,60,0,3437)],light=WL('d0',.6),**SN)
g=TG('t0',*pt(KHX,KHY,60,7.,0),240); L=w2-w+.3
r.cut(w-.05,push(w2-w,at('d0',5.,268,.9,58,(.6,.9,1.)),dict(distance=5.6)),guest=[DW('d0',KHX,KHY,60,0,3437),g],path=[run('t0',(0,*pt(KHX,KHY,60,9.,0)),(L,*pt(KHX,KHY,60,1.9,0)))],light=WL('d0',.5),shake=.4,**SN)
r.cut(w2-.05,push(r.end-w2,at('d0',5.4,330,.3,52,(.9,0,1.)),dict(distance=4.2)),guest=[DW('d0',KHX,KHY,60,0,3437),TG('t0',*pt(KHX,KHY,60,1.9,0),240)],act=[em('d0',.5,3),em('t0',1.5,3)],light=WL('d0',.7),**SN); T(r.word('s11',11,a)-.1,r.end,'FAMILY',180.,.09)
music(r,0,S1,'se',-11,.1,.5); music(r,S1,S3-S1,'sb',-10); music(r,S3,S5-S3,'sc',-11); music(r,S5,S7-S5,'sd',-10); music(r,S7,S9-S7,'sa',-11); music(r,S9,S11-S9,'sb',-10); music(r,S11,r.end-S11,'sd',-8,.3,1.4)
lift(r,[IF],1.2)
r.write()
