import sys; sys.path.insert(0,'.')
from guidekit import *
r,T=start('hogger')
mus(ga=r'Musical Moments\battle\battle04',gb=r'ZoneMusic\Forest\DayForest01',gc=r'Musical Moments\battle\battle02',gd=r'Musical Moments\angelic\angelic01')
fx(gnoll=r'Creature\Gnoll\mGnollAttack1',gnol2=r'Creature\Gnoll\mGnollAttack3',die=r'Character\PlayerExertions\NightElfFemaleFinal\NightElfFemaleMainDeath',hit=r'Character\PlayerExertions\NightElfFemaleFinal\NightElfFemaleMainWoundA')
HO=Q('quests','hogger',minute=960,exposure=1.25,hide=['Pippa','Lens','Hogger','Riverpaw Runt','Riverpaw Gnoll','Riverpaw Outrunner','Riverpaw Brute']); WE=Q('quests','west',minute=780,exposure=1.15); EY={'take':'../takes/aq.take','mark':'cthun','from':2.,'exposure':1.5,'hide':['Lens','Pippa']}
HX_,HY_=-9980.,625.; EX_,EY_=-9960.,650.
HG=lambda x=HX_,y=HY_,yaw=30,s=1.25: m1('H',384,x,y,yaw,s)
E0=lambda yaw=0: EL(EX_,EY_,yaw); L0=lambda yaw=0: LY(EX_-.6,EY_-1.9,yaw)
PL=[('Perrin',C5),('Maren',C5),('Kaelan',C5),('Nyssera',C5),('Kaelthir',C6),('Nysseth',C6),('Faelan',C6)]
def pl(j,x,y,yaw): n,t=PL[j%7]; return g1(f'p{j}',n,t,x,y,yaw,without=[0])
def bodies(n,x,y,rad,seed=0): return [pl(j,x+rad*math.sqrt((j+.7)/n)*math.cos(j*2.4+seed),y+rad*math.sqrt((j+.7)/n)*math.sin(j*2.4+seed),(j*97)%360) for j in range(n)]
gn=lambda n,x,y,yaw: m1(n,10791,x,y,yaw)
# 0
a=r.say('o0','Elaran',at=2.15,gap=.35); w=W(r,'o0',a,'fall'); w1=W(r,'o0',a,'I',1); w2=W(r,'o0',a,'And'); w3=W(r,'o0',a,'there')
r.cut(0,push(2.1,at('H',8.,112,1.2,58,(1.5,0,1.2)),dict(distance=6.8)),guest=[HG()]+[pl(j,HX_+2.2+.6*j,HY_+(-1.8,0.2,2.)[j],205) for j in range(3)],act=[dict(who=f'p{j}',at=.2+.3*j,strike='H') for j in range(3)]+[dict(who='H',at=.5,strike='p1'),dict(who='p1',at=1.,stand=7),dict(who='H',at=1.4,strike='p0'),dict(who='p0',at=1.8,stand=7)],shake=.6,**HO); r.snd(.5,'props/snd/gnoll.wav',-4)
flood(r,[('General','Perrin','LFM hogger'),('General','Maren','LF2M HOGGER need heals'),('General','Dwarfy','HOGGER KILLED ME AGAIN'),('General','Legolasxx','he is just a gnoll'),('General','Legolasxx','he is not just a gnoll'),('General','Perrin','LF4M hogger'),('General','Bobthemage','i can solo him'),('General','Bobthemage','nvm')],2.05)
T(0,2.0,'HOGGER',170.,.1); T(.35,2.0,'A complete guide',60.,.165,'FFFFFF')
talk(r,2.05,w1-.05,'Elaran',8,2.4,g=[E0(),L0()],scene=HO)
r.cut(w1-.1,push(w2-w1+.05,spot(-8579,1986,112.,40.,205,2.,50),dict(distance=30.)),**EY)
talk(r,w2-.05,w3-.05,'Elaran',352,1.7,g=[E0(),L0()],scene=HO)
r.cut(w3-.05,push(r.t-w3,at('H',4.6,28,-.4,50,(0,0,1.3)),dict(distance=3.2)),guest=[HG(yaw=28)],act=[em('H',.2,5)],shake=.4,**HO); r.snd(w3+.2,'props/snd/gnol2.wav',-3)
# 1 the poster
S1=a=r.say('o1','Elaran',gap=.35); w=W(r,'o1',a,'Read')
r.cut(a-.1,push(w-a+.1,at('Lyssa',5.2,150,.5,54,(0,0,1.9)),dict(distance=4.2)),guest=[LY(-9669.6,684.4,330),EL(-9671.8,682.,330)],**WE); T(a+.7,w-.1,'WESTBROOK GARRISON',96.,.09)
r.cut(w-.05,push(r.t-w,spot(-9668.,683.,37.8,3.4,145,.4,50),dict(distance=2.6)),**WE)
scroll(r,w,r.t-.05,'WANTED: "Hogger"',["A huge gnoll is loose in Elwynn Forest. Bring his claw to Marshal Dughan in Goldshire."],('Level 5 or higher','Alliance only','100% bring friends'),'props/gd/face6.png')
# 2 the way
a=r.say('o2','Elaran',gap=.35); w=W(r,'o2',a,'You')
r.cut(a-.1,push(w-a+.1,at('Lyssa',6.,20,1.2,56,(0,0,1.4)),dict(distance=6.6)),guest=[LY(-9900,660,180)],path=[run('Lyssa',(0,-9900,660),(w-a+.2,-9900-6.4*(w-a),657))],**HO)
way(r,a+.05,w-.1,'Elwynn',[(-9668,683),(-9740,700),(-9830,680),(-9900,650),(-9980,625)],[dict(p=(-9668,683),text='The poster'),dict(p=(-9980,625),cross=1,at=.95),dict(p=(-9465,62),text='Goldshire',dx=-60)])
B=bodies(9,HX_,HY_,5.2)
r.cut(w-.05,push(r.t-w,spot(HX_,HY_,40.5,9.,30,3.4,58),dict(distance=7.,angle=48.)),guest=B,act=[fall(g['who']) for g in B],**HO)
b=r.t; r.say('o3','Lyssa',gap=.3); talk(r,b-.1,r.t,'Lyssa',20,2.,g=[E0(300),L0(20)],to='Elaran',scene=HO,e=5)
b=r.t; r.say('o4','Elaran',gap=.5)
r.cut(b-.05,push(r.t-b,spot(HX_,HY_,41.,8.,75,5.,58),dict(height=8.,distance=9.)),guest=B,act=[fall(g['who']) for g in B],**HO)
# 3 the rules
a=r.say('o5','Elaran',gap=.4); w=W(r,'o5',a,'Rule',1); w2=W(r,'o5',a,'He')
F0=[pl(j,HX_+7+(j//3)*1.8,HY_+(j%3-1)*2.,210) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('p1',7.4,205,.5,54,(0,0,1.3)),dict(distance=6.6)),guest=F0,act=[em(g['who'],.2+.15*j,(4,3,25,4,3)[j]) for j,g in enumerate(F0)],**HO); T(a,w-.1,'1. BRING FRIENDS',108.,.09)
GN=[gn('a',HX_-1.6,HY_+2.6,30),gn('b',HX_-2.,HY_-2.4,30),gn('c',HX_-3.6,HY_+.6,30),gn('d',HX_-3.4,HY_+4.4,30)]
r.cut(w-.05,push(w2-w,at('H',4.4,30,.0,50,(0,0,1.2)),dict(distance=3.8)),guest=[HG()],**HO)
r.cut(w2-.05,push(r.t-w2,at('H',7.6,30,.6,56,(0,0,1.2)),dict(distance=9.)),guest=[HG()]+GN,act=[em('H',.1,5)],**HO); T(w+.2,r.t-.1,'2. SO DID HE',120.,.09,'FF7050'); r.snd(w2,'props/snd/gnoll.wav',-4)
# 4 strangers
S6=a=r.say('o6','Elaran',gap=.55); w=W(r,'o6',a,'And'); w2=W(r,'o6',a,'And',1); L=w-a+.2
r.cut(a-.1,push(w-a+.1,at('p0',5.4,24,1.3,56,(-1.,0,1.5)),dict(distance=4.6)),guest=[pl(0,HX_+13,HY_+3,200),HG(yaw=20)]+[gn('a',HX_-2.6,HY_+2.6,30),gn('b',HX_-2.6,HY_-2.4,30)],gaze=[look('p0','H')],**HO)
r.cut(w-.05,push(w2-w,at("p0's head",2.6,30,.05,46,(0,0,-.1)),dict(distance=2.1)),guest=[pl(0,HX_+16,HY_+4,30)],act=[em('p0',.2,5)],gaze=[look('p0',turn=40.),look('p0',at=.8,turn=-40.)],**HO); r.add('picture',at=w+.1,until=w2-.05,file='../'+props.chat([('[1. General - Elwynn Forest] [Perrin]: anyone for hogger?',props.GEN)],'props/gd/hogger_ask.png',rows=3,size=56),x=.5,y=.78,width=.94); r.snd(w+.1,'props/snd/whisper.wav',-12)
ST=[pl(j,HX_+16+p[0],HY_+4+p[1],30) for j,p in enumerate([(0,0),(-.4,2.),(-.6,-2.),(-1.6,3.6),(-1.8,-3.6)])]
r.cut(w2-.05,push(r.t-w2,at('p0',9.4,30,.8,58,(0,0,1.3)),dict(distance=8.2)),guest=ST,path=[run(f'p{j}',(0,ST[j]['place'][0]-2.,ST[j]['place'][1]+(7 if j in(1,3) else -7),0),(r.t-w2-.5+.12*j,*ST[j]['place'][:2],0,30)) for j in (1,2,3,4)],act=[em('p0',.6,3)],**HO); T(w2+.1,r.t-.1,'THEY CAME',140.,.09)
S7=a=r.say('o7','Elaran',gap=.7); w=W(r,'o7',a,'But'); R=[pl(j,HX_+3.+(j>2)*2.4,HY_+(-2.2,0,2.2,-1.3,1.3)[j],210) for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('H',8.4,115,1.3,58,(1.8,0,1.2)),dict(distance=7.4)),guest=[HG()]+R,act=[dict(who=f'p{j}',at=.1+.35*j+1.4*k,strike='H') for j in range(3) for k in range(2)]+[dict(who='H',at=.6,strike='p1'),dict(who='H',at=w-a-.4,stand=7)],shake=.4,**HO)
r.cut(w-.05,push(r.t-w,at('H',7.6,118,1.7,58,(2.,0,1.)),dict(distance=6.8)),guest=[HG()]+R,act=[fall('H')]+[em(f'p{j}',.15*j,4) for j in range(5)],**HO); T(w+.1,r.t-.1,'YOUR FIRST RAID',124.,.09)
# 5 alone
S8=b=r.t; r.say('o8','Lyssa',gap=.35); w=r.t-.45
r.cut(b-.1,push(r.t-b,at('Lyssa',4.6,20,.4,52,(0,.8,1.4)),dict(distance=4.2)),guest=[E0(320),L0(20)],act=[dict(who='Lyssa',at=.1,emote=4)],gaze=[look('Elaran','Lyssa')],**HO)
b=r.t; D=r.word('o9',0,b); r.say('o9','Elaran',gap=.2,at=b+1.1); 
r.cut(b-.1,push(1.2,at('Elaran',4.8,10,.3,52,(0,.0,1.5)),dict(distance=4.6)),guest=[E0(),L0(180)],path=[run('Lyssa',(0,EX_-.6,EY_-1.9),(1.4,EX_-10,EY_-4.))],**HO); r.snd(b+.75,'props/snd/gnoll.wav',-6); r.snd(b+1.0,'props/snd/die.wav',-4)
talk(r,b+1.05,r.t,'Elaran',6,1.9,g=[E0()],scene=HO); r.end=r.t+1.7
r.cut(r.t-.05,push(r.end-r.t,at('H',6.4,30,1.6,56,(1.,0,1.)),dict(distance=5.4)),guest=[HG(),LY(HX_+2.2,HY_+.4,200)],act=[fall('Lyssa'),em('H',.3,4)],**HO); close(r,T,r.t+.1,'LFM HOGGER',s=140.)
music(r,0,S1,'ga',-12,.1,.4); music(r,S1,S6-S1,'gb',-12); music(r,S6,S7-S6,'gd',-10); music(r,S7,S8-S7,'gc',-11,.2,.5); music(r,S8,r.end-S8,'gb',-12,.2,.8)
r.write()
