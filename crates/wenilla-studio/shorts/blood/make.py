import sys; sys.path.insert(0,'.')
from kit20 import *
import math
P11=S+'/takes/cast11.take'; ZA=TK('zg','altar'); ZC=TK('zg','city'); ZGA=TK('zg','gate')
r=begin('blood'); T=titles(r)
mus(ba=r'Musical Moments\haunted\haunted02',bb=r'Musical Moments\battle\battle05',bc=r'Musical Moments\gloomy\gloomy01',bd=r'Musical Moments\battle\battle02')
fx(hak=r'Creature\Patch1.7_VO_Lines\HakkarAggro',stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde')
HX,HY,HZ,HA=-11787.,-1649.,54.,270
HK=lambda sc=3.2,yaw=HA,**k: g1('H','Hakkar',P11,HX,HY,yaw,HZ,scale=sc,**k)
ZH={**ZA,'exposure':1.35,'hide':['Pippa','Lens','Hakkar','Son of Hakkar','Gurubashi Axe Thrower','Gurubashi Blood Drinker','Gurubashi Champion','Hakkari Priest','Snake']}
ZH2={**ZH,'hide':ZH['hide'][:4]}
v_=lambda n,i,x,y,yaw,z=0,f=P11,**k: g1(n,i,f,x,y,yaw,z,**k)
def pt(x,y,a,f,s): q=math.radians(a); return x+f*math.cos(q)-s*math.sin(q),y+f*math.sin(q)+s*math.cos(q)
BL=lambda w='H',b=1.,p=(1.4,1.2,2.4),g=9.: [lamp(w,(3.6*b,.7*b,.5*b),p,g)]; WM=lambda w,b=1.: [lamp(w,(3.*b,2.*b,1.2*b),(1.2,1.2,2.4),8.)]
FH=BL('H',1.2,(1.,-9.,8.),30.)
# the jungle, the cities
JG={**OUT,'exposure':1.25,'minute':720}; JX,JY,JA=-11617.4,-48.,263
IA=90; OA=280; IFX,IFY,IFZ=-4918.,-940.,501.6; IF={**OUT,'exposure':1.35,'minute':720,'hide':['Pippa','Lens','Ironforge Guard']}
OX,OY,OZ=1922.,-4133.,44.; OG={**HOLD,'exposure':1.5,'minute':720}
PL=[('Maren',C5),('Perrin',C5),('Morgan',C5),('Elaran',C2),('Faelan',C6),('Belmar',P10),('Corvin',P10)]; OR=[('Gorrak',P10),('Hurgan',P10),('Mogar',P10)]
def crowd(n,cx,cy,z,who=PL,rx=5.5,ry=2.6,seed=3):
    import random; q=random.Random(seed); return [g1(f'c{j}',who[j%len(who)][0],who[j%len(who)][1],cx+q.uniform(-rx,rx),cy+q.uniform(-ry,ry),q.uniform(0,360),z,without=[0] if who is OR else []) for j in range(n)]
def bones(n,cx,cy,z,rx=6.,ry=2.8,seed=7):
    import random; q=random.Random(seed); return [v_(f's{j}','Skeletal Warrior',cx+q.uniform(-rx,rx),cy+q.uniform(-ry,ry),q.uniform(0,360),z) for j in range(n)]
dead=lambda gs,at_=-4.: [dict(who=g['who'],at=at_,stand=7) for g in gs]
ZGATE=spot(-11916,-1230,95,26,90,5,56); ZWIDE=spot(-11916,-1230,96,26,180,5,56)
# hook
r.t=.2; a=r.say('b0',gap=.5); w=r.word('b0',4,a); w2=r.word('b0',10,a)
r.cut(0,push(w+.05,at('s0',10.,IA,2.2,56,(0,0,.6)),dict(distance=8.)),guest=(B:=bones(12,IFX,IFY,IFZ)),act=dead(B),**{**IF,'from':7.})
r.cut(w-.05,push(w2-w,at('H',28.,HA+6,-1.,54,(0,0,9.)),dict(distance=20.)),guest=[HK()],act=[em('H',.2,15)],light=FH,shake=.35,**ZH)
CC=crowd(9,IFX,IFY,IFZ)
r.cut(w2-.05,push(r.t-w2,at('c0',9.,IA,1.6,56,(0,0,1.2)),dict(distance=7.4)),guest=CC,act=[dict(who=g['who'],at=.5+.12*j,stand=7) for j,g in enumerate(CC)],light=BL('c0',.7),**IF)
T(.1,w-.05,'2005',190.,.09); T(w,w2-.05,'ONE BOSS',150.,.09,'FF4030'); T(r.word('b0',14,a),r.t-.1,'NEVER EVEN MET HIM',98.,.09,'FFFFFF')
S1=r.t; a=r.say('b1',gap=.6); w=r.word('b1',4,a); w2=r.word('b1',6,a)
r.cut(a-.1,push(w2-a+.1,at('H',26.,HA-14,1.,54,(0,0,8.)),dict(distance=18.)),guest=[HK()],light=FH,**ZH)
r.cut(w2-.05,push(r.t-w2,at('H',10.,HA+10,-1.6,50,(0,0,6.4)),dict(distance=7.6)),guest=[HK()],act=[em('H',.1,15)],light=FH,shake=.4,**ZH)
T(a+.4,w2-.05,'HAKKAR',160.,.09,'FF4030'); T(w2,r.t-.1,'THE BLOOD GOD',116.,.09,'FF4030')
# the bargain
S2=r.t; a=r.say('b2',gap=.5); w=r.word('b2',7,a); w2=r.word('b2',17,a)
TR=[v_(f't{j}',('Gurubashi Blood Drinker','Hakkari Priest','Hakkari Oracle')[j%3],JX-1.7*(j//3),JY-2.2+2.2*(j%3),JA) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('t1',8.,JA+8,.6,54,(0,0,1.3)),dict(distance=6.4)),guest=TR,act=[em(f't{j}',.2*j,18) for j in range(5)],**JG)
r.cut(w-.05,push(w2-w,at('t1',6.4,JA+16,.4,54,(-.5,0,1.)),dict(distance=5.2)),guest=TR,act=[dict(who=f't{j}',at=-3.,stand=8) for j in range(5)],light=BL('t1'),**{**JG,'from':6.,'minute':1140})
r.cut(w2-.05,push(r.t-w2,at('H',9.,HA-4,-1.6,48,(0,0,6.4)),dict(distance=6.8)),guest=[HK()],light=FH,**ZH); T(w2,r.t-.1,'YES',190.,.09,'FF4030'); r.snd(w2,'props/snd/bell2.wav',-3)
a=r.say('b3',gap=.6); w=r.word('b3',4,a); w2=r.word('b3',10,a)
r.cut(a-.1,push(w-a+.1,at('t0',4.4,JA+6,-.4,50,(0,0,1.7)),dict(distance=3.4)),guest=TR[:1],act=[em('t0',.1,15)],light=BL('t0'),**JG)
r.cut(w-.05,push(r.t-w,at('p1',10.,HA+4,.4,60,(0,0,3.8)),dict(distance=8.4)),guest=[HK()]+[v_(f'p{j}','Hakkari Priest',*pt(HX,HY,HA,9.+.6*(j%2),-3.+2.*j),HA+180,HZ) for j in range(4)],act=[dict(who=f'p{j}',at=-3.,stand=8) for j in range(4)],light=FH,**{**ZH,'from':6.}); T(w2,r.t-.1,'EVERY DAY',140.,.09,'FF4030')
a=r.say('b4',gap=.55); w=r.word('b4',13,a)
r.cut(a-.1,push(w-a+.1,at('H',25.,HA+26,2.,56,(0,0,4.6)),dict(distance=20.)),guest=[HK()]+[v_(f'p{j}',('Gurubashi Blood Drinker','Hakkari Oracle')[j%2],*pt(HX,HY,HA,8.+1.2*(j%2),-5.+2.*j),HA+180,HZ) for j in range(6)],act=[dict(who=f'p{j}',at=.1+.1*j,strike='H') for j in range(6)]+[dict(who='H',at=.5,strike='p2')],light=FH,shake=.4,**ZH)
r.cut(w-.05,push(r.t-w,spot(HX,HY,HZ+5.,36.,HA+24,7.,58),dict(distance=30.)),**ZH); T(w,r.t-.1,'IT BROKE THEIR EMPIRE',90.,.09)
a=r.say('b5',gap=.6); w=r.word('b5',7,a); w2=r.word('b5',12,a)
r.cut(a-.1,push(w-a+.1,at('p1',5.6,HA+16,.6,52,(0,0,1.)),dict(distance=4.4)),guest=[v_(f'p{j}','Hakkari Priest',*pt(HX,HY,HA,10.,-2.+2.*j),HA,HZ) for j in range(3)],act=[dict(who=f'p{j}',at=-3.,stand=8) for j in range(3)],light=BL('p1'),**{**ZH,'from':6.})
r.cut(w-.05,push(r.t-w,at('H',34.,HA+4,2.,56,(0,0,9.)),dict(distance=22.)),guest=[HK()],act=[em('H',.8,15)],light=FH,shake=.45,**ZH2); r.snd(w2,'props/snd/stab.wav',0); T(w,r.t-.1,"ZUL'GURUB",140.,.09,'60FF80')
# the curse
S6=r.t; a=r.say('b6',gap=.6); w=r.word('b6',10,a)
RD5=[g1(n,i,f,*pt(HX,HY,HA,11.+dx,dy),HA+180,HZ,**k) for n,i,f,dx,dy,k in (('Me','Maren',C5,0,-1.2,dict(without=[0])),('p2','Perrin',C5,0,1.2,{}),('p3','Morgan',C5,1.8,2.8,{}),('p4','Elaran',C2,1.8,-2.8,{}))]
r.cut(a-.1,push(w-a+.1,at('Me',13.,HA+4,2.4,60,(0,0,4.6)),dict(distance=11.)),guest=[HK()]+RD5,act=[dict(who=n,at=.1+.1*j,strike='H') for j,n in enumerate(('Me','p2','p3','p4'))]+[dict(who='H',at=.6,strike='Me')],light=FH,shake=.35,**ZH)
r.cut(w-.05,push(r.t-w,at('Me',5.4,HA+184,.2,52,(0,0,1.4)),dict(distance=4.4)),guest=RD5[:2],act=[em('Me',.1,14),em('p2',1.1,14)],light=[lamp('Me',(6.,.5,.4),(0,0,2.8),6.)],shake=.3,**ZH); T(w,r.t-.1,'IT JUMPS',150.,.09,'FF4030')
a=r.say('b7',gap=.6); w=r.word('b7',9,a); w2=r.word('b7',16,a)
PET=lambda x,y,yaw,z=0,sc=1.: dict(who='P',model=604,place=[x,y,z],yaw=yaw,scale=sc,floor=True,ground=False) if z else dict(who='P',model=604,place=[x,y,0],yaw=yaw,ground=True,scale=sc)
r.cut(a-.1,push(w-a+.1,ZGATE,dict(distance=ZGATE['distance']*.75)),**{**ZGA,'exposure':1.3})
r.cut(w-.05,push(w2-w,at('P',6.4,IA+10,.4,48,(0,0,.9)),dict(distance=4.6)),guest=[PET(IFX,IFY,IA,IFZ)],light=[lamp('P',(4.6,.6,.5),(0,0,2.),5.)],**IF); T(w,w2-.05,'A PET',160.,.09)
r.cut(w2-.05,push(r.t-w2,at('Me',6.4,IA+12,.5,52,(0,0,1.2)),dict(distance=5.2)),guest=[g1('Me','Elaran',C2,IFX,IFY,IA,IFZ),PET(*pt(IFX,IFY,IA,.6,-1.3),IA,IFZ)],act=[em('Me',.2,3)],light=[lamp('P',(4.6,.6,.5),(0,0,2.),5.)],**IF); T(w2,r.t-.1,'WENT HOME',140.,.09,'FF4030')
# the city
S8=r.t; a=r.say('b8',gap=.55); w=r.word('b8',4,a); w2=r.word('b8',8,a)
r.cut(a-.1,push(w-a+.1,at('G',5.,IA,.0,50,(0,0,1.1)),dict(distance=3.8)),guest=[g1('G','Ironforge Guard',P7,IFX,IFY,IA,IFZ)],light=BL('G'),**IF)
r.cut(w-.05,push(w2-w,at("G's head",2.2,IA+10,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[g1('G','Ironforge Guard',P7,IFX,IFY,IA,IFZ)],light=BL('G',1.2),**IF)
r.cut(w2-.05,push(r.t-w2,at('G',8.4,IA+10,1.2,56,(0,0,1.2)),dict(distance=7.)),guest=[g1('G','Ironforge Guard',P7,IFX,IFY,IA,IFZ)]+crowd(6,IFX,IFY,IFZ,rx=3.4,ry=2.2,seed=5),act=[dict(who=f'c{j}',at=.3+.2*j,stand=7) for j in range(6)],light=BL('G'),**IF); T(w2,r.t-.1,'TO EVERYBODY',124.,.09,'FF4030')
a=r.say('b9',gap=.6); w=r.word('b9',7,a); w2=r.word('b9',12,a)
C9=crowd(8,IFX,IFY,IFZ,rx=4.,seed=9)
r.cut(a-.1,push(w-a+.1,at('c1',7.4,IA-10,1.,56,(0,0,1.1)),dict(distance=6.4)),guest=C9,act=[dict(who=g['who'],at=.15+.16*j,stand=7) for j,g in enumerate(C9)],light=BL('c1'),**IF); T(a,w-.05,'DEAD IN SECONDS',108.,.09)
B2=bones(22,IFX,IFY,IFZ,rx=9.,ry=4.,seed=4)
r.cut(w-.05,push(w2-w,at('s3',13.,IA,3.6,56,(0,0,.4)),dict(distance=10.)),guest=B2,act=dead(B2),**{**IF,'from':7.}); T(w,w2-.05,'IRONFORGE',130.,.09)
B3=bones(18,OX,OY,OZ,rx=3.6,ry=3.4,seed=6)
r.cut(w2-.05,push(r.t-w2,spot(1920,-4127,45.4,13,OA,2.2,54),dict(distance=11.)),guest=B3,act=dead(B3),**{**OG,'from':7.}); T(w2,r.t-.1,'ORGRIMMAR',130.,.09)
# people
S10=r.t; a=r.say('b10',gap=.6); w=r.word('b10',6,a); w2=r.word('b10',12,a); L=w-a+.3
RN=[g1(f'c{j}',PL[j][0],PL[j][1],-10640.-1.6*(j//2),-1160.+(-1.+2.*(j%2)),0) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('c0',8.,6,1.,56,(-1.,0,1.4)),dict(distance=6.6)),guest=RN,path=[run(g['who'],(0,*g['place'][:2]),(L,g['place'][0]+6.*L,g['place'][1])) for g in RN],shake=.3,**{**OUT,'exposure':1.3,'minute':1000}); T(a,w-.05,'SOME RAN',140.,.09)
SK=crowd(5,*pt(IFX,IFY,IA,1.6,0),IFZ,rx=1.6,ry=1.8,seed=2)
r.cut(w-.05,push(w2-w,at('M',6.4,IA+14,.8,54,(0,0,1.2)),dict(distance=5.2)),guest=[g1('M','Morgan',C5,IFX,IFY,IA,IFZ)]+SK,act=[dict(who='M',at=.1,cast=2060,takes=3.)]+dead(SK),light=[lamp('M',(3.6,3.,1.4),(1.,1.,2.6),8.)],**{**IF,'from':7.}); T(w,w2-.05,'SOME HEALED',124.,.09,'FFFFC0')
r.cut(w2-.05,push(r.t-w2,at("R's head",2.4,OA+8,-.1,42,(0,0,-.05)),dict(distance=1.7)),guest=[g1('R','Garona',P7,OX,OY,OA,OZ)],act=[em('R',.2,11)],light=BL('R',1.2),**OG); T(w2,r.t-.1,'ON PURPOSE.',130.,.09,'FF4030')
a=r.say('b11',gap=.6); w=r.word('b11',6,a)
r.cut(a-.1,push(w-a+.1,at('X',4.8,350,.2,50,(0,0,1.4)),dict(distance=3.8)),guest=[g1('X','Archmage Ansirem Runeweaver',P7,1642.,240.,0,60.)],act=[em('X',.2,1)],light=WM('X'),**{**OUT,'exposure':1.6})
B4=bones(26,IFX,IFY,IFZ,rx=9.,ry=5.,seed=12)
r.cut(w-.05,push(r.t-w,at('Me',9.,IA+180,1.6,56,(3.*math.cos(math.radians(IA)),3.*math.sin(math.radians(IA)),1.)),dict(distance=11.,height=3.)),guest=[g1('Me','Maren',C5,IFX,IFY,IA,IFZ,without=[0])]+B4,act=dead(B4),**{**IF,'from':7.}); T(r.word('b11',12,a),r.t-.1,'A REAL PLAGUE',116.,.09)
a=r.say('b12',gap=.8); w=r.word('b12',9,a)
r.cut(a-.1,push(w-a+.1,at('s3',13.,IA,3.6,56,(0,0,.4)),dict(distance=11.)),guest=B2,act=dead(B2),**{**IF,'from':7.})
r.cut(w-.05,push(r.t-w-.75,at('s3',11.,IA,3.6,56,(0,0,.4)),dict(distance=10.6)),guest=B2,act=dead(B2),**{**IF,'from':7.,'exposure':.03})
r.cut(r.t-.82,push(.82,spot(IFX,IFY,IFZ+.6,13.,IA,3.6,56),dict(distance=12.5)),**{**IF,'hide':['Pippa','Lens']}); T(w,r.t-.85,'OFF',190.,.09); T(r.t-.8,r.t-.02,'AND ON',170.,.09,'60FF80'); r.snd(w,'props/snd/stab.wav',-1)
# please
S13=r.t; a=r.say('b13',gap=.4); w=r.word('b13',6,a); r.end=r.t+2.2
r.cut(a-.1,push(w-a+.1,at('H',11.,HA-8,-1.6,50,(0,0,6.2)),dict(distance=8.)),guest=[HK()],act=[em('H',.2,15)],light=FH,shake=.3,**ZH)
r.cut(w-.05,push(r.end-w+.05,at('P',7.2,IA+14,.5,48,(0,0,.9)),dict(distance=5.4)),guest=[PET(IFX,IFY,IA,IFZ)],light=[lamp('P',(2.6,1.8,1.2),(.6,.6,2.),6.)],**IF)
T(w,r.end,'PUT YOUR PET AWAY',98.,.09)
music(r,0,S2,'bb',-13,.1,.6); music(r,S2,S6-S2,'ba',-9); music(r,S6,S8-S6,'bc',-9); music(r,S8,S13-S8,'bd',-13); music(r,S13,r.end-S13,'bc',-9,.4,1.6)
r.write()
