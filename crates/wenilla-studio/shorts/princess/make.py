import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('princess')
mus(ia=r'ZoneMusic\Forest\DayForest01',ib=r'ZoneMusic\Forest\DayForest03',ic=r'Musical Moments\battle\battle04',id=r'Musical Moments\angelic\angelic01')
fx(pig=r'Creature\Boar\mWildBoarAggro1',die=r'Character\PlayerExertions\NightElfFemaleFinal\NightElfFemaleMainDeath',hit=r'Character\PlayerExertions\NightElfFemaleFinal\NightElfFemaleMainWoundA')
HI=['Lens','Pippa','Princess','Porcine Entourage','Defias Bandit','Rockhide Boar','Rabbit','Morgan the Collector','Surena Caledon','Erlan Drudgemoor']
PA=Q('elwynn','patch',minute=780,exposure=1.25,hide=HI); GO=Q('elwynn','patch',minute=1065,exposure=1.35,hide=HI); MS=Q('elwynn','ma',minute=780,exposure=1.2)
X,Y=-9774.,-882.
PR=lambda x=X,y=Y,yaw=215,s=1.: m1('P',8871,x,y,yaw,s); BO=lambda n,x,y,yaw,s=1.: m1(n,377,x,y,yaw,s)
E0=lambda yaw=215: EL(X,Y,yaw); L0=lambda yaw=215: LY(X-.6,Y+2.,yaw); EL2=lambda: [E0(),L0()]
for d,n in((224,'collar'),(6777,'boots')): props.icon(d,f'props/gd/{n}.png')
def ic(t0,t1,f,y=.16): r.add('picture',at=t0,until=t1,file=f'../props/gd/{f}.png',x=.5,y=y,width=.2)
lt=lambda i,a,d=2.1,e=None,gap=.3,s=PA: (lambda b: (r.say(i,'Lyssa',gap=gap),talk(r,b-.05,r.t,'Lyssa',a,d,g=EL2(),to='Elaran',scene=s,e=e)))(r.t)
et=lambda i,a,d=1.9,e=None,gap=.35,s=PA: (lambda b: (r.say(i,'Elaran',gap=gap),talk(r,b-.05,r.t,'Elaran',a,d,g=EL2(),scene=s,e=e)))(r.t)
# 0
a=r.say('i0','Lyssa',at=.55,gap=.4)
r.cut(0,push(r.t,at('P',4.2,200,-.1,54,(0,0,.9)),dict(distance=3.)),guest=[PR()],**PA); r.snd(.05,'props/snd/pig.wav',-3); T(0,r.t-.05,'PRINCESS',170.,.1); T(.4,r.t-.05,'A complete guide',60.,.165,'FFFFFF')
a=r.say('i1','Elaran',gap=.35); w=W(r,'i1',a,'too')-.1
talk(r,a-.1,w-.05,'Elaran',210,2.1,g=EL2(),scene=PA)
r.cut(w-.05,push(r.t-w+.5,at('Elaran',4.6,215,2.,54,(.4,.4,.5)),dict(distance=4.)),guest=[EL(X,Y,300),PR(X+2.2,Y+1.6,215)],act=[fall('Elaran')],**PA); r.t+=.5; r.snd(w+.1,'props/snd/pig.wav',-7)
# 1 Ma Stonefield
S2=a=r.say('i2','Elaran',gap=.35); w=W(r,'i2',a,'Somebody'); w2=W(r,'i2',a,'Now')
r.cut(a-.1,push(w-a+.1,at('Ma Stonefield',5.,121,.5,54,(0,0,1.4)),dict(distance=3.9)),**MS); pin(r,a+.2,w-.05,'Ma Stonefield','MA STONEFIELD',2.3)
r.cut(w-.05,push(w2-w,at("Ma Stonefield's head",2.6,115,.05,46,(0,0,-.2)),dict(distance=2.1)),act=[em('Ma Stonefield',.1,5)],**MS)
r.cut(w2-.05,push(r.t-w2,at('Ma Stonefield',2.5,121,.1,48,(0,0,1.)),dict(distance=2.2)),**MS)
scroll(r,w2,r.t-.05,'Princess Must Die!',["Kill Princess, and bring her collar to Ma Stonefield. Princess is a pig."],('Level 6 or higher','Alliance only','She started it'),'props/gd/f_ma.png')
# 2 the walk
S3=a=r.say('i3','Elaran',gap=.35); w=W(r,'i3',a,'You',1); w2=W(r,'i3',a,'It')
r.cut(a-.1,push(w-a+.1,at('Lyssa',6.,215,1.2,56,(0,0,1.4)),dict(distance=6.6)),guest=[LY(X-12,Y+14,215)],path=[run('Lyssa',(0,X+18,Y+14),(w-a+.2,X+18-5.3*(w-a),Y+14-3.7*(w-a)))],**PA)
way(r,a+.1,w-.05,'Elwynn',[(-9895,332),(-9880,100),(-9850,-200),(-9800,-560),(X,Y)],[dict(p=(-9895,332),text='Ma Stonefield',dx=-20),dict(p=(X,Y),cross=1,at=.93),dict(p=(-9465,62),text='Goldshire')])
r.cut(w-.05,push(w2-w,at("Lyssa's head",2.7,215,.0,46,(0,0,-.2)),dict(distance=2.3)),guest=[LY(X+9,Y+8,215)],**PA); T(w+.05,w2-.1,'LEVEL SEVEN',130.,.09,'FFFFFF')
r.cut(w2-.05,push(r.t-w2,spot(X+9,Y+8,41.2,9.,60,3.,58),dict(distance=7.5)),guest=[LY(X+9,Y+8,240)],act=[em('Lyssa',.1,4)],**PA)
# 3 her
S4=a=r.say('i4','Elaran',gap=.35); w=W(r,'i4',a,'Princess'); w2=W(r,'i4',a,'She'); w3=W(r,'i4',a,'And',1)
r.cut(a-.1,push(w-a+.1,spot(X,Y,40.6,16.,215,2.4,52),dict(distance=11.)),guest=[PR()],**PA)
r.cut(w-.05,push(w2-w,at('P',4.4,205,.2,50,(0,0,.9)),dict(distance=3.6)),guest=[PR()],**PA); T(w,w2-.05,'PRINCESS',170.,.09,'FF90C0'); r.snd(w+.1,'props/snd/pig.wav',-6)
r.cut(w2-.05,push(w3-w2,at('P',7.,260,1.,54,(-1.5,0,1.)),dict(distance=5.8)),guest=[PR(),LY(X-2.5,Y-.3,20)],gaze=[look('Lyssa','P',tilt=-10.)],**PA)
BL=lambda b,l: (X+b*.82-l*.57,Y+b*.57+l*.82)
TR=lambda: [PR(),BO('b1',*BL(.6,1.9),215),BO('b2',*BL(.6,-1.9),215)]
r.cut(w3-.05,push(r.t-w3,at('P',10.6,215,.7,54,(0,0,.9)),dict(distance=8.8)),guest=TR(),**PA); T(w3+.3,r.t-.1,'BODYGUARDS',140.,.09)
lt('i5',212,2.1,e=6); et('i6',208,1.9)
# 4 the rules
S7=a=r.say('i7','Elaran',gap=.6); w=W(r,'i7',a,'Rule',1); w2=W(r,'i7',a,'Princess')
r.cut(a-.1,push(w-a+.1,at('b1',5.4,300,1.2,56,(-.6,.6,.9)),dict(distance=4.6)),guest=[BO('b1',X,Y,170),LY(X-2.,Y+.4,350)],act=[dict(who='Lyssa',at=.2+.9*i,strike='b1') for i in range(3)]+[dict(who='b1',at=.6+.9*i,strike='Lyssa') for i in range(2)],shake=.4,**PA); T(a,w-.1,'1. GUARDS FIRST',116.,.09)
r.cut(w-.05,push(w2-w,at('P',4.4,200,.0,50,(0,0,.9)),dict(distance=3.6)),guest=[PR()],act=[em('P',.1,5)],**PA)
r.cut(w2-.05,push(r.t-w2,at('Lyssa',6.,300,1.2,56,(.9,0,.9)),dict(distance=5.)),guest=[LY(X-2.4,Y,0),PR(X+10,Y+.4,180),BO('b1',X-1.,Y+2.4,250),BO('b2',X-1.6,Y-2.2,100)],path=[run('P',(0,X+9,Y+.4),(.9,X+.2,Y+.2))],act=[dict(who='P',at=.95,strike='Lyssa'),dict(who='Lyssa',at=1.25,stand=7)],shake=.8,**PA); T(w+.1,r.t-.1,'2. SHE CANNOT READ',116.,.09,'FF7050'); r.snd(w2+.1,'props/snd/pig.wav',-2); r.snd(w2+1.15,'props/snd/die.wav',-4)
# 5 the collar
S8=a=r.say('i8','Elaran',gap=.45); w=W(r,'i8',a,'Read')-.08
CO=lambda: [PR(yaw=300),LY(X-1.7,Y-1.3,40)]
r.cut(a-.1,push(w-a+.1,at('P',5.,215,1.7,54,(-.7,-.5,.7)),dict(distance=4.4)),guest=CO(),act=[fall('P'),dict(who='Lyssa',at=.2,stand=8)],gaze=[look('Lyssa','P',tilt=-15.)],**PA); ic(a+1.1,w-.05,'collar')
a2=w; b=r.t; r.say('i9','Elaran',gap=.9)
r.cut(w-.05,push(r.t-w,at('P',3.6,215,1.5,50,(-.3,-.2,.6)),dict(distance=2.8)),guest=CO(),act=[fall('P'),dict(who='Lyssa',at=-3.,stand=8)],**PA); ic(w+.05,r.t-.1,'collar'); T(b,r.t-.1,'"PRINCESS -',110.,.24); T(b+.75,r.t-.1,'FIRST PRIZE"',110.,.29)
S10=a=r.say('i10','Elaran',gap=.7); w=W(r,'i10',a,'They'); w2=W(r,'i10',a,'They',1); w3=W(r,'i10',a,'And')
QT=S+'/takes/quests2.take'; FA=lambda x,y,yaw: g1('F','Farmer Furlbrow',QT,x,y,yaw); VE=lambda x,y,yaw: g1('V','Verna Furlbrow',QT,x,y,yaw)
r.cut(a-.1,push(w-a+.1,at('P',5.6,215,.7,52,(0,.3,1.)),dict(distance=4.8)),guest=[PR(),FA(X-.2,Y+1.9,250)],gaze=[look('F','P',tilt=-10.)],**GO)
r.cut(w-.05,push(w2-w,at('P',4.6,240,.8,52,(.2,.6,1.)),dict(distance=4.)),guest=[PR(yaw=160),FA(X+.3,Y+1.6,280)],act=[dict(who='F',at=-3.,stand=8)],gaze=[look('F','P')],**GO)
crowd=[EL(*BL(.4,-2.),130),g1('q1','Perrin',C5,*BL(1.9,-1.4),150,without=[0]),VE(*BL(.4,2.),300),g1('q2','Maren',C5,*BL(1.9,1.4),280,without=[0])]
r.cut(w2-.05,push(w3-w2,at('P',9.6,215,1.5,56,(0,0,1.2)),dict(distance=8.2)),guest=[PR()]+crowd,act=[em(n,.05*i,(4,21,4,21)[i]) for i,n in enumerate(('Elaran','q1','V','q2'))],**GO); T(w2+.1,w3-.1,'FIRST PRIZE',140.,.09)
r.cut(w3-.05,push(r.t-w3,at('P',3.4,205,.1,48,(0,0,.8)),dict(distance=2.6)),guest=[PR()],act=[em('P',.3,7)],**GO)
lt('i11',212,2.1,e=18,gap=.4)
b=r.t; r.say('i12','Elaran',gap=.35); talk(r,b-.05,r.t,'Elaran',208,1.9,g=EL2(),scene=PA); ic(b+.35,r.t-.05,'boots',.15)
b=r.t; r.say('i13','Lyssa',gap=.3); r.end=r.t+1.5
r.cut(b-.05,push(r.end-b,at('Lyssa',4.4,212,.3,52,(0,0,1.35)),dict(distance=3.4)),guest=EL2(),act=[em('Lyssa',.1,4)],gaze=[look('Elaran','Lyssa')],**PA); close(r,T,r.t-.1,'BOOTS',s=200.)
music(r,0,S4,'ia',-12,.1,.5); music(r,S4,S7-S4,'ib',-11); music(r,S7,S8-S7,'ic',-11,.1,.4); music(r,S8,r.end-S8,'id',-9,.4,.9)
r.write()
