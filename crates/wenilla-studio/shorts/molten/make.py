import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('molten'); T=titles(r)
mus(ma=r'Musical Moments\battle\battle02',mb=r'Musical Moments\gloomy\gloomy01',mc=r'Musical Moments\haunted\haunted02',md=r'Musical Moments\battle\battle04')
fx(tsoon=r'Creature\Ragnaros\RagnarosArrival01',boom=r'Doodad\BellTollHorde')
TH_='Emperor Dagran Thaurissan'; DWK=dict(minute=1200)
PIT=(838.,-831.); RG=lambda yaw=90,z=-231.: g1('R','Ragnaros',P8,*PIT,yaw,z,scale=.6)
RX={**RAG,'exposure':1.05,'hide':['Majordomo Executus','Flamewaker Elite','Flamewaker Healer','Lens']}
BSX,BSY=-7880.,-2200.; BS={**OUT,'minute':1160,'exposure':1.35}
d_=lambda n,i,x,y,yaw,f=P9,z=0,**k: g1(n,i,f,x,y,yaw,z,**k)
def host_(k,x0=BSX,y0=BSY,yaw=0): return [d_(f'a{j}',('Anvilrage Guardsman','Anvilrage Warden','High Priestess of Thaurissan')[j%3],x0-2.2-2.*(j//4),y0+(-3,-1,1,3)[j%4]+(.5 if j//4%2 else 0),yaw,(P9,P9,P8)[j%3]) for j in range(k)]
KG=lambda x=BSX,y=BSY,yaw=0,**k: g1('K',TH_,P8,x,y,yaw,**k)
FIRE=lambda w='K',b=1.: [lamp(w,(3.4*b,1.5*b,.5*b),(1.8,1.,1.6))]
# hook
r.t=.2; a=r.say('m0',gap=.45); w=r.word('m0',7,a)
r.cut(0,push(w+.05,spot(*PIT,-217,50,90,5,56),dict(distance=42)),guest=[RG()],**RX)
r.cut(w-.05,push(r.t-w,at('R',26,86,-3.,50,(0,0,20.5)),dict(distance=19.)),guest=[RG()],act=[em('R',0,15)],shake=.35,**RX)
T(.1,w-.05,'RAGNAROS',140.,.09,'FF7030'); T(w,r.t-.1,'A MISTAKE',150.,.09)
# three clans
S1=r.t; a=r.say('m1',gap=.4); w=r.word('m1',9,a); w2=r.word('m1',11,a)
r.cut(a-.1,push(w-a+.1,spot(-5777,-2640,350,112,60,0,56),dict(distance=98)),minute=720,**OUT)
IFX,IFY=-5560.,-2990.
C3=[g1('c1','Ironforge Guard',P7,BSX+2,BSY+2.6,-100),d_('c2',TH_,BSX,BSY-1.8,60,P8),d_('c3','King Magni Bronzebeard',BSX-1.6,BSY+.6,0,C2)]
r.cut(w-.05,push(w2-w+.05,at('c3',8.6,0,.4,52,(.4,0,1.1)),dict(distance=7.4)),guest=[d_('c3','King Magni Bronzebeard',BSX,BSY,0,C2),d_('c1','Baelog',BSX-.6,BSY+1.5,-4),d_('c2',TH_,BSX-.6,BSY-1.5,4,P8)],act=[em('c1',.2,15),em('c2',.6,15)],minute=720,**OUT)
r.cut(w2-.05,push(r.t-w2,spot(-5777,-2640,357,84,60,0,50),dict(distance=74)),minute=720,**OUT)
T(w,w2-.05,'3 CLANS',150.,.09); T(w2,r.t-.1,'1 MOUNTAIN',140.,.09)
# dark irons lost
a=r.say('m2',gap=.4); w=r.word('m2',4,a); w2=r.word('m2',13,a); L=w2-w+.4
r.cut(a-.1,push(w-a+.1,at('K',4.6,16,.2,48,(0,0,1.2)),dict(distance=3.6)),guest=[KG()]+host_(4),light=FIRE(),**BS); T(a,w-.05,'THE DARK IRONS',118.,.09,'FF7030')
AR=host_(12)
r.cut(w-.05,push(w2-w+.05,at('K',8.,8,1.4,54,(-1.,0,1.)),dict(distance=6.)),guest=[KG()]+AR,path=[run(g['who'],(0,g['place'][0]-4,g['place'][1]),(L,g['place'][0]-4+2.2*L,g['place'][1]),how='walk') for g in [KG()]+AR],light=FIRE(),**BS) if False else r.cut(w-.05,push(w2-w+.05,at('K',9.,8,1.6,54,(-1.,0,1.)),dict(distance=5.6)),guest=[KG()]+AR,act=[dict(who=g['who'],at=.3+.09*i,cast=133) for i,g in enumerate(AR) if i%3==2]+[em('K',.4,25)],light=FIRE(),**BS)
r.cut(w2-.05,push(r.t-w2,at('K',6.,20,2.4,50,(-1.5,0,.4)),dict(distance=5.)),guest=[KG()]+AR,act=[fall(g['who']) for g in AR],gaze=[look('K',turn=60.)],light=FIRE(),**{**BS,'from':6.}); T(w2,r.t-.1,'LOST. AGAIN.',130.,.09,'FF5040')
# cornered
a=r.say('m3',gap=.5); w=r.word('m3',5,a); w2=r.word('m3',9,a)
E5=[g1(f'e{j}','Ironforge Guard',P7,BSX+3.4+.8*(j%2),BSY-3.+2.*j,180) for j in range(4)]
r.cut(a-.1,push(w-a+.1,at('K',6.6,180,1.6,54,(1.6,0,1.1)),dict(distance=5.2)),guest=[KG()]+E5,light=FIRE(),**BS)
r.cut(w-.05,push(w2-w+.05,at('K',3.4,18,.1,44,(0,0,1.35)),dict(distance=2.5)),guest=[KG()],light=FIRE(),**BS)
r.cut(w2-.05,push(r.t-w2,at("K's head",1.8,20,.02,42,(0,0,-.05)),dict(distance=1.35)),guest=[KG()],light=FIRE(b=1.4),**BS)
T(w,w2-.05,'THAURISSAN',140.,.09,'FF7030'); T(w2,r.t-.1,'ONE SPELL LEFT',116.,.09)
# he called
S4=r.t; a=r.say('m4',gap=.35); w=r.word('m4',7,a)
r.cut(a-.1,push(w-a+.1,at('K',5.,16,-.5,50,(0,0,1.4)),dict(distance=4.)),guest=[KG()],act=[dict(who='K',at=.1,cast=11366,takes=4.)],light=FIRE(b=1.8),shake=.25,**BS)
r.cut(w-.05,push(r.t-w,spot(*PIT,-222,38,150,13,56),dict(distance=30)),shake=.4,**RX)
# what came up
a=r.say('m5',gap=.5); w=r.word('m5',4,a); w2=r.word('m5',7,a); r.snd(w-.1,'props/snd/boom.wav',-2.)
r.cut(a-.1,push(w-a+.1,spot(*PIT,-224,24,90,8,54),dict(distance=20)),shake=.5,**RX)
r.cut(w-.05,push(w2-w+.05,at('R',38,94,-6.,54,(0,0,16.)),dict(distance=27.)),guest=[RG()],act=[em('R',0,15)],shake=.6,**RX)
r.cut(w2-.05,push(r.t-w2,spot(*PIT,-217,52,320,8,56),dict(distance=44)),guest=[RG(320)],**RX)
T(w,w2-.05,'RAGNAROS',150.,.09,'FF7030'); T(w2,r.t-.1,'THE FIRELORD',130.,.09)
# the mountains broke
a=r.say('m6',gap=.5); w=r.word('m6',3,a); w2=r.word('m6',6,a); w3=r.word('m6',15,a)
r.cut(a-.1,push(w-a+.1,spot(-7450,-1100,310,400,200,40),dict(distance=360)),shake=.9,**BS)
r.cut(w-.05,push(w2-w+.05,at('K',4.6,20,.8,48,(0,0,1.)),dict(distance=3.4)),guest=[KG()],act=[dict(who='K',at=-1.5,stand=7)],light=FIRE(b=3.),shake=.5,**{**BS,'from':4.})
r.cut(w2-.05,push(w3-w2+.05,spot(-7450,-1100,250,330,200,30),spot(-7450,-1100,320,380,200,30)),**BS)
r.cut(w3-.05,push(r.t-w3,spot(-7450,-1100,310,370,200,45),dict(distance=440,height=60)),**BS); T(w3,r.t-.1,'BLACKROCK MOUNTAIN',94.,.09,'FF7030')
# the city
S7=r.t; a=r.say('m7',gap=.4); w=r.word('m7',4,a); L=r.t-w+.3
r.cut(a-.1,push(w-a+.1,spot(-7880,-2200,136,54,60,17,55),dict(distance=44)),**{**BS,'minute':720})
HX,HY=-7862.,-2180.; HO=g1('H','Maren',C5,HX,HY,220,mount=10672)
import math
c_,s_=math.cos(math.radians(220)),math.sin(math.radians(220))
r.cut(w-.05,push(r.t-w,at('H',9.,30,2.6,55,(0,0,1.8)),dict(distance=7.5,angle=60)),guest=[HO],path=[run('H',(0,HX,HY),(L,HX+9*L*c_,HY+9*L*s_))],**{**BS,'minute':720})
T(a,r.t-.1,'THAURISSAN\'S CITY',100.,.09)
# slaves
a=r.say('m8',gap=.45); w=r.word('m8',5,a); DX,DY=-7030.,-1735.
SL=[d_('s1','Anvilrage Guardsman',DX,DY,20),d_('s2','Anvilrage Warden',DX-1.4,DY+2.2,35),d_('s3','Anvilrage Guardsman',DX-1.8,DY-2.,5),d_('s4','Fireguard Destroyer',DX-5.5,DY+.6,20)]
r.cut(a-.1,push(w-a+.1,at('s1',8.4,20,.9,54,(-1.6,0,1.6)),dict(distance=7.)),guest=SL,act=[dict(who=f's{j}',at=0,stand=8) for j in (1,2,3)],minute=1000,**OUT)
r.cut(w-.05,push(r.t-w,at('s1',5.4,24,.1,48,(-.6,.2,1.)),dict(distance=4.2)),guest=SL,act=[dict(who=f's{j}',at=0,state=69) if False else em(f's{j}',.1*j,233) for j in (1,2,3)],minute=1000,**OUT)
T(a,r.t-.1,'SLAVES OF THE FIRELORD',82.,.09,'FF7030')
# 300 years
a=r.say('m9',gap=.45); w=r.word('m9',6,a)
r.cut(a-.1,push(w-a+.1,spot(1380,-831,-85,26,90,4,54),dict(distance=20)),**{**BT,'exposure':1.6})
r.cut(w-.05,push(r.t-w,spot(*PIT,-222,44,320,12,54),dict(distance=38)),**RX); T(a+.2,w-.05,'300 YEARS',150.,.09); T(w+.1,r.t-.1,'ASLEEP',150.,.09)
# too soon
S10=r.t; a=r.say('m10',gap=.35); w=r.word('m10',9,a); EX=g1('X','Majordomo Executus',P8,843.,-816.,250,-228.5)
r.cut(a-.1,push(w-a+.1,at('X',15.,70,.6,50,(0,0,5.4)),dict(distance=11.)),guest=[g1('X','Majordomo Executus',P8,BSX,BSY,70)],act=[dict(who='X',at=.2,cast=11366,takes=3.)],light=FIRE('X'),**BS)
r.cut(w-.05,push(r.t-w,spot(*PIT,-220,30,90,9,54),dict(distance=24)),shake=.4,**RX)
R0=r.t; r.snd(R0,'props/snd/tsoon.wav',2.); d=min(SOON:=7.6,7.6); r.t=R0+d
r.cut(R0-.05,push(d+.05,at('R',36,90,-5.,54,(0,0,16.)),dict(distance=20.,look=[0,0,20.])),guest=[RG()],act=[em('R',.1,15),em('R',3.2,5)],shake=.6,**RX)
T(R0+.1,R0+d-.1,'TOO SOON!',150.,.09,'FF7030')
for q0,q1,z in ((0,2.6,'Too soon!'),(2.6,6.2,'You have awakened me too soon,'),(6.2,7.6,'Executus!')): T(R0+q0,R0+q1-.03,z,72.,.72,'FF9070')
a=r.say('m11',gap=.3); r.end=r.t+2.6
r.cut(a-.1,push(r.end-a+.1,at('R',24.,84,-2.,48,(0,0,20.)),dict(distance=36.,look=[0,0,16.])),guest=[RG()],**RX)
T(r.t,r.end,'MOLTEN CORE',140.,.08,'FF7030'); T(r.t+.3,r.end,'COMING TO FOREVER',76.,.155,'FFFFFF')
music(r,0,S1,'ma',-10,.1,.7); music(r,S1,S4-S1,'mb',-10); music(r,S4,S7-S4,'ma',-11); music(r,S7,S10-S7,'mc',-10); music(r,S10,r.end-S10,'md',-12,.4,1.4)
r.write()
