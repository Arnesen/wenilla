import sys; sys.path.insert(0,'.')
from kit import *
r=Reel('run',dict(Elaran='C8A0FF',Lyssa='A0FFC0'),gamma=1.08,grade='vignette=PI/5')
r.every.update(aperture=.008,quiet=True,shake=.15,**{'from':2.},hide=['Pippa','Lens'])
snds(w_a__mp3=r'Sound\Music\ZoneMusic\EvilForest\NightEvilForest01.mp3',w_b__mp3=r'Sound\Music\Musical Moments\battle\battle05.mp3',w_c__mp3=r'Sound\Music\CityMusic\Ironforge\Ironforge Intro.mp3',liz__wav=r'Sound\Creature\Murloc\mMurlocAggroA.wav',die__wav=r'Sound\Character\PlayerExertions\NightElfMaleFinal\NightElfMaleMainDeath.wav')
C3=S+'/takes/cast6.take'; BOY=lambda x,y,yaw,z=0,**k: guest('Boy',x,y,yaw,z,C3,'Faelan',**k)
OX,OY=6445,520
OLD=guest('Elaran',OX,OY,95,without=[0]); GIRL=guest('Lyssa',OX+2.0,OY+1.2,205,0,C3,'Lysara')
A=dict(**ZO,minute=1168,guest=[OLD,GIRL],exposure=1.15)
def T(a,b,t,s=120.,y=.09,c='FFD100'): r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
def talk(a,T_,who,d=2.6,ang=0,h=.1,e=None,f=42,**k):
    r.cut(a,push(T_,at(who+"'s head",d,ang,h,f,(0,0,.0)),dict(distance=d*.84)),act=[em(who,.15,e)] if e else [],gaze=[look(who,'Lyssa' if who=='Elaran' else 'Elaran')],**{**A,**k})
YE=70; YL=235
t0=r.t=.15
a=r.say('r0','Lyssa',gap=.3); r.cut(0,push(r.t,at('Elaran',8.6,300,.5,48,(1.,.6,1.6)),dict(distance=6.6)),act=[em('Lyssa',.2,5)],gaze=[look('Lyssa','Elaran')],**A)
b=r.t; r.say('r1','Elaran',gap=.45); talk(b-.1,r.t-b+.1,'Elaran',2.3,YE+18)
b=r.t; r.say('r2','Elaran',gap=.35); talk(b-.1,r.t-b+.1,'Elaran',4.2,YE-8,.2,1)
T(b+.2,r.t,'IN MY DAY',130.,.1)
# Menethil
W0=r.t; a=r.say('r3','Elaran',gap=.4); w=r.word('r3',5,a); w2=r.word('r3',9,a)
r.cut(a-.15,push(w-a+.1,spot(-3785,-699,12,24,120,.5,58),dict(distance=18)),**TH,minute=680)
r.cut(w-.05,push(r.t-w,at('Boy',5.5,85,.3,50),dict(distance=2.9)),**TH,minute=560,guest=[BOY(-3353,-1174,75)],gaze=[look('Boy',turn=-40.),look('Boy',at=1.2,turn=40.),look('Boy',at=2.4)])
T(a,r.t-.1,'LEVEL 8',150.,.09,'FFFFFF')
# and then we ran: the map
a=r.say('r4','Elaran',gap=.2); RUN=r.t+3.1
r.cut(a-.15,push(RUN-a+.2,at('Boy',7.,75,1.2,58),dict(distance=9.,angle=60)),**TH,minute=600,guest=[BOY(-3353,-1174,255)],path=[run('Boy',(.9,-3353,-1174),(4.9,-3341,-1206),(6.,-3336,-1213))])
for k in range(15): r.add('picture',at=a+1.+k*.2,until=(a+1.+(k+1)*.2) if k<14 else RUN-.05,file=f'../props/run/m{k:02}.png',x=.5,y=.27,width=.92)
r.t=RUN
# crocolisks
CR=[(-3346,-1190,180,'Wetlands Crocolisk'),(-3339,-1188,150,'Young Wetlands Crocolisk'),(-3350,-1198,120,'Wetlands Crocolisk'),(-3334,-1200,170,'Young Wetlands Crocolisk')]
cro=[guest(f'Croc{i}',x,y,yw,is_=n) for i,(x,y,yw,n) in enumerate(CR)]
a=r.say('r5','Elaran',gap=.45); w=r.word('r5',3,a); w2=r.word('r5',6,a)
r.cut(a-.1,push(w-a+.1,at('Croc0',4.2,150,.5,52,(0,0,.6)),dict(distance=3.2)),**TH,minute=600,guest=cro+[BOY(-3353,-1174,255)]); r.snd(a-.1,'props/snd/liz.wav',-6)
r.cut(w-.05,push(w2-w+.05,at('Croc1',4.4,215,.5,52,(0,0,.6)),dict(distance=3.2)),**TH,minute=600,guest=cro+[BOY(-3353,-1174,255)]); r.snd(w,'props/snd/liz.wav',-6)
r.cut(w2-.05,push(r.t-w2,at('Boy',6,75,1.6,58,(0,0,1.)),dict(distance=8.5,height=2.6)),**TH,minute=600,guest=cro+[BOY(-3353,-1174,255)],gaze=[look('Boy',turn=40.),look('Boy',at=1.2,turn=-40.)])
for i in range(3): r.add('picture',at=w2+.1+i*.14,until=r.t-.05,file='../props/run/skull.png',x=.29+.21*i,y=.16,width=.17)
# died, ghost, died
a=r.say('r6','Elaran',gap=.5); g=r.word('r6',2,a); d2=r.word('r6',7,a); f=r.word('r6',11,a)
D=lambda t=0.: dict(who='Boy',at=t,stand=7)
r.cut(a-.1,push(g-a+.1,at('Boy',4.5,75,2.4,52,(0,0,.4)),dict(distance=5.5)),**TH,minute=600,guest=[BOY(-3353,-1174,255),guest('Croc0',-3345.5,-1183,120,is_='Wetlands Crocolisk')],act=[D(-.7)]); r.snd(a,'props/snd/die.wav',-6)
r.cut(g-.05,push(d2-g+.05,at('Boy',7,75,1.4,56),dict(distance=9)),**TH,minute=150,exposure=1.5,guest=[BOY(-3353,-1174,255),guest('Angel',-3346,-1190,75,is_='Spirit Healer')],path=[run('Boy',(0,-3338,-1188),(2.4,-3352,-1172))])
r.cut(d2-.05,push(f-d2+.05,at('Boy',4.5,60,2.4,52,(0,0,.4)),dict(distance=5.5)),**{**TH,'from':6.},minute=600,guest=[BOY(-3350,-1180,255),guest('Croc0',-3345.5,-1183,120,is_='Wetlands Crocolisk')],act=[D(-3.)]); r.snd(d2,'props/snd/die.wav',-6)
r.cut(f-.05,push(r.t-f,at('Boy',6,75,2.6,56,(0,-3.,.2)),dict(distance=8.5,height=4.)),**{**TH,'from':6.},minute=600,guest=[BOY(-3350,-1180,255),cro[0],cro[1],guest('Bones1',-3351.5,-1183.5,200,0,C3,'Faelan'),guest('Bones2',-3349,-1187.5,140,0,C3,'Faelan')],act=[D(-3.),dict(who='Bones1',at=-3.,stand=7),dict(who='Bones2',at=-3.,stand=7)])
T(a,g,'DEATHS: 1',110.,.09,'FF5040'); T(d2,f,'DEATHS: 2',110.,.09,'FF5040'); T(f,r.t-.05,'DEATHS: 3',110.,.09,'FF5040')
# the pass
a=r.say('r7','Elaran',gap=.4); w=r.word('r7',5,a); n=r.word('r7',11,a)
OR=[guest(f'Orc{i}',x,y,yw,is_=k) for i,(x,y,yw,k) in enumerate([(-4326,-2415.5,35,'Dragonmaw Grunt'),(-4324.5,-2418.6,40,'Dragonmaw Raider'),(-4321.6,-2421,48,'Dragonmaw Grunt')])]
r.cut(a-.15,push(w-a+.1,at('Boy',8,40,1.2,58,(0,0,2.)),dict(distance=6.3)),**TH,minute=700,guest=[BOY(-4320,-2415,220)])
r.cut(w-.05,push(n-w+.05,at('Orc1',6.2,40,.3,54),dict(distance=4.4)),**TH,minute=700,exposure=.8,guest=OR,act=[em('Orc0',.3,15),em('Orc1',.1,15),em('Orc2',.5,5)])
talk(n-.05,r.t-n,'Elaran',2.,YE+14)
# the gates
GX,GY=-5043,-815
a=r.say('r8','Elaran',gap=.5); w=r.word('r8',7,a)
r.cut(a-.15,push(w-a+.1,at('Boy',3.2,313,.3,50),dict(distance=2.6)),**TH,minute=700,guest=[BOY(GX-10,GY+10,313)],path=[run('Boy',(0,GX-22,GY+23),(4,GX-4,GY+4))])
r.cut(w-.05,push(r.t-w,at('Boy',9,133,.6,62,(0,0,5.)),dict(distance=16,height=1.6,look=[0,0,9.])),**TH,minute=700,guest=[BOY(GX,GY,313)],gaze=[look('Boy',tilt=30.)])
SG=w
# home
b=r.t; r.say('r9','Elaran',gap=.45); talk(b-.1,r.t-b+.1,'Elaran',2.7,YE+10)
b=r.t; r.say('r10','Lyssa',gap=.9); talk(b-.1,r.t-b-.5,'Lyssa',2.3,252,.1,6,exposure=1.6)
talk(r.t-.65,.65,'Elaran',2.2,YE)
b=r.t; r.say('r11','Elaran',gap=.3); r.end=r.t+1.8
r.cut(b-.05,push(r.end-b+.05,at('Elaran',3.4,YE,.2,48),dict(distance=7.5,height=1.2)),gaze=[look('Elaran','Lyssa'),look('Elaran',at=r.t-b,turn=30.)],**A)
T(b+.9,r.end,'HOW MANY TIMES',92.,.08); T(b+.9,r.end,'DID YOU DIE?',130.,.135)
r.snd(0,'props/snd/w_a.mp3',-13,seconds=SG,fade_in=.5,fade_out=.6,under=True); r.snd(SG,'props/snd/w_c.mp3',-9,seconds=b-SG,fade_in=.05,fade_out=1.5,under=True)
r.snd(r.end-2.,'props/snd/w_a.mp3',-8,seconds=2.,fade_in=.05,fade_out=.8)
r.write()
