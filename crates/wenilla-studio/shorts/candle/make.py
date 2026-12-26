import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('candle'); r.col['K']='FF9060'
mus(ka=r'ZoneMusic\CursedLand\CursedLand01' if 0 else r'Musical Moments\gloomy\gloomy01',kb=r'ZoneMusic\Forest\DayForest02',kc=r'Musical Moments\haunted\haunted01',kd=r'Musical Moments\angelic\angelic01')
fx(kob=r'Creature\Kobold\mKoboldAttackA',kob2=r'Creature\Kobold\mKoboldAttackC')
HI=['Lens','Pippa','Kobold Miner','Kobold Tunneler','Goldtooth','Kobold Geomancer']
MI=Q('elwynn','mine',exposure=2.4,hide=HI); PE=Q('elwynn','pestle',exposure=1.6); EW=Q('elwynn','minein',minute=720,exposure=1.2,hide=HI)
X,Y,Z=-9801.,118.,6.6
KO=lambda n='K',x=X,y=Y,yaw=90,s=1.: m1(n,373,x,y,yaw,s,Z)
E0=lambda yaw=90: EL(X,Y,yaw,Z); L0=lambda yaw=90: LY(X,Y,yaw,Z)
LG=lambda who,b=1.,p=(1.5,.9,1.9): WMM(who,b,p,6.); CA=lambda who,b=1.: [lamp(who,(4.*b,2.6*b,.9*b),(.5,0.,1.9),4.5)]
for d,n in((7066,'candle'),(6383,'wax')): props.icon(d,f'props/gd/{n}.png')
def ic(t0,t1,f,txt=None): r.add('picture',at=t0,until=t1,file=f'../props/gd/{f}.png',x=.5,y=.15,width=.17); (T(t0,t1,txt,100.,.224,'FFFFFF') if txt else None)
# 0 the kobold
a=r.say('k0','K',at=.15,gap=.35)
r.cut(0,push(r.t,at('K',3.3,90,-.2,52,(0,0,.95)),dict(distance=2.4)),guest=[KO()],act=[em('K',.1,5),em('K',1.1,20)],light=CA('K',1.2),shake=.5,**MI); r.snd(.05,'props/snd/kob.wav',-7)
T(.1,r.t-.1,'YOU NO TAKE CANDLE!',140.,.1); T(.6,r.t-.1,'A complete guide',60.,.158,'FFFFFF')
a=r.say('k1','Elaran',gap=.4); w=W(r,'k1',a,'And')
talk(r,a-.1,w-.05,'Elaran',84,2.2,g=[E0()],scene=MI,light=LG('Elaran',1.1))
r.cut(w-.05,push(r.t-w,at('K',3.8,120,1.1,54,(.2,.7,.8)),dict(distance=3.2)),guest=[KO(yaw=60),LY(X+.5,Y+1.5,250,Z)],act=[fall('K'),dict(who='Lyssa',at=-3.,stand=8)],gaze=[look('Lyssa','K',tilt=-20.)],light=LG('Lyssa',.9),**MI); ic(w+.35,r.t-.1,'candle')
# 1 the quest
S2=a=r.say('k2','Elaran',gap=.35); w=W(r,'k2',a,'asks')-.12
r.cut(a-.1,push(w-a+.1,at('William Pestle',4.2,171,.3,54,(0,0,1.4)),dict(distance=3.2)),act=[em('William Pestle',.5,1)],**PE); pin(r,a+.3,w-.1,'William Pestle','WILLIAM PESTLE',2.4)
r.cut(w-.05,push(r.t-w,at('William Pestle',2.6,171,.1,48,(0,0,1.)),dict(distance=2.3)),**PE)
scroll(r,w,r.t-.05,'Kobold Candles',["Bring 8 Large Candles to William Pestle in Goldshire."],('Level 3 or higher','Alliance only','Ignore the shouting'),'props/gd/f_pestle.png')
# 2 the mine
S3=a=r.say('k3','Elaran',gap=.3); w=W(r,'k3',a,'And'); w2=W(r,'k3',a,'The',0) if 0 else W(r,'k3',a,'kobolds')-.15
r.cut(a-.1,push(w-a+.1,spot(-9834,235,42,24,60,5.,60),dict(distance=20.)),**EW)
way(r,a,w-.05,'Elwynn',[(-9460,32),(-9560,60),(-9680,150),(-9800,220)],[dict(p=(-9460,32),text='Goldshire',dx=20),dict(p=(-9800,220),cross=1,at=.9)])
r.cut(w-.05,push(w2-w,at('K1',9.,0,2.,58,(0,0,.9)),dict(distance=7.4)),guest=[KO('K1',yaw=60),KO('K2',X-2.6,Y+2.2,120),KO('K3',X-3.,Y-2.,20)],light=CA('K1')+CA('K2')+CA('K3'),**MI)
r.cut(w2-.05,push(r.t-w2,at('K',2.6,100,.35,46,(0,0,1.25)),dict(distance=1.8)),guest=[KO()],light=CA('K',1.1),**MI); T(w2+.5,r.t-.1,'CANDLE',130.,.09)
b=r.t; r.say('k4','Lyssa',gap=.3); talk(r,b-.05,r.t,'Lyssa',84,2.1,g=[L0()],scene=MI,e=6,light=LG('Lyssa',1.1))
# 3 the dark
S5=a=r.say('k5','Elaran',gap=.45); w=W(r,'k5',a,'And',1)
DG=lambda: [KO('K1',X,Y,60),KO('K2',X-1.8,Y+1.7,140),KO('K3',X-2.4,Y-1.4,330)]
r.cut(a-.1,push(w-a+.1,at('K1',5.4,30,.9,56,(-.8,.2,.8)),dict(distance=4.4)),guest=DG(),act=[em(k,.1+.9*i+.25*j,37) for i in range(4) for j,k in enumerate(('K1','K2','K3'))],light=CA('K1')+CA('K2')+CA('K3'),**MI); [r.snd(a+.4+.9*i,'props/snd/kob2.wav',-20) for i in range(2)]
r.cut(w-.05,push(r.t-w,at('K1',11.,0,3.2,60,(0,0,1.)),dict(distance=14.)),guest=[KO('K1',yaw=180)],path=[dict(who='K1',how='run',floor=True,key=[dict(at=0,place=[X,Y,Z]),dict(at=r.t-w+.2,place=[X-3.4,Y,Z])])],light=CA('K1',1.1),**{**MI,'exposure':1.5})
a=r.say('k6','Elaran',gap=.7); w=W(r,'k6',a,'They'); w2=W(r,'k6',a,'the',1)-.1
r.cut(a-.1,push(w-a+.1,at('K',3.4,60,.2,50,(0,0,.9)),dict(distance=2.9)),guest=[KO(yaw=75)],act=[dict(who='K',at=-3.,stand=8)],gaze=[look('K',turn=30.),look('K',at=.8,turn=-35.)],light=CA('K'),**MI)
r.cut(w-.05,push(w2-w,at('K',2.6,92,.2,46,(0,0,1.05)),dict(distance=1.7)),guest=[KO()],light=CA('K',1.),**MI)
r.cut(w2-.05,push(r.t-w2,at('K',1.75,92,.2,46,(0,0,1.05)),dict(distance=1.6)),guest=[KO()],**{**MI,'exposure':.45}); T(w2+.15,r.t-.1,'THE DARKNESS TAKES YOU',96.,.5,'C8D0E0')
# 4 begging
S7=a=r.say('k7','Elaran',gap=1.); w=W(r,'k7',a,'He',0) if 0 else W(r,'k7',a,'begging')-.7
talk(r,a-.1,w-.05,'Elaran',88,1.9,g=[E0()],scene=MI,light=LG('Elaran',1.))
r.cut(w-.05,push(r.t-w,at('K',3.2,96,.2,50,(0,0,.9)),dict(distance=2.4)),guest=[KO()],act=[dict(who='K',at=-3.,stand=8),em('K',.1,20)],light=CA('K',1.1),**MI)
a=r.say('k8','Elaran',gap=.6); w=W(r,'k8',a,'You',1); w2=W(r,'k8',a,'And'); w3=W(r,'k8',a,'stick')-.2
D=[KO(f'd{j}',X-.5+2.3*math.sqrt((j+.5)/3)*math.cos(j*2.4),Y+2.3*math.sqrt((j+.5)/3)*math.sin(j*2.4),(j*83)%360) for j in range(8)]
r.cut(a-.1,push(w-a+.1,at('d0',6.4,40,3.,58,(0,0,.5)),dict(distance=7.)),guest=D,act=[fall(g['who']) for g in D],**MI); ic(a,w-.1,'candle','8 / 8')
P=lambda **k: LY(-9462.6,32.5,350,57.6,**k)
r.cut(w-.05,push(w2-w,at('Lyssa',4.2,171,.4,54,(.6,0,1.4)),dict(distance=3.7)),guest=[P()],path=[dict(who='Lyssa',how='run',floor=True,key=[dict(at=0,place=[-9464.4,32.8,57.6]),dict(at=.5,place=[-9462.4,32.5,57.6])])],**PE)
r.cut(w2-.05,push(w3-w2,at("William Pestle's head",2.3,171,.0,46,(0,0,-.1)),dict(distance=1.9)),act=[em('William Pestle',.2,2)],**PE)
r.cut(w3-.05,push(r.t-w3,at("William Pestle's head",1.8,171,.0,46,(0,0,-.1)),dict(distance=1.7)),**PE); ic(w3+.1,r.t-.1,'wax'); T(w3+.25,r.t-.1,'GLOWING WAX STICK',84.,.218,'1EFF00' if 0 else 'FFFFFF')
# 5 to who
S9=b=r.t; r.say('k9','Lyssa',gap=.35); talk(r,b-.05,r.t,'Lyssa',88,2.1,g=[L0()],scene=MI,light=LG('Lyssa'),e=1)
b=r.t; r.say('k10','Elaran',gap=.8); m=b+.55
talk(r,b-.05,m,'Elaran',88,1.7,g=[E0()],scene=MI,light=LG('Elaran',.9))
r.cut(m-.05,push(r.t-m,at('d0',6.4,40,3.,58,(0,0,.4)),dict(distance=5.6)),guest=D,act=[fall(g['who']) for g in D],**{**MI,'exposure':1.7})
b=r.t; r.say('k11','Lyssa',gap=.4); r.end=r.t+2.
talk(r,b-.05,r.end,'Lyssa',84,1.9,g=[L0()],scene=MI,light=LG('Lyssa',.8),k=.76,act=[em('Lyssa',1.0,18)]); close(r,T,r.t,'YOU TOOK CANDLE',s=140.)
music(r,0,S2,'ka',-12,.05,.4); music(r,S2,S5-S2,'kb',-12); music(r,S5,S7-S5,'kc',-9); music(r,S7,r.end-S7,'kd',-9,.4,1.)
r.write()
