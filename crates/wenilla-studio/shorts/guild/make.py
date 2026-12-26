import sys; sys.path.insert(0,'.')
from reel import *; import props, math
TH='../takes/throne.take'; P='../props/'; X,Y,Z=-11916.,-1186.,92.
r=Reel('guild',dict(Morticus='FFFFFF',Grosh='E0B080'),gamma=1.1,grade='eq=saturation=.88,vignette=PI/6')
r.every.update(take=TH,mark='gate',**{'from':8.},minute=700,aperture=0.,exposure=.85)
BONES,RAPTOR,PET=200,15271,320
SND={'zg_a.mp3':r'Sound\Music\ZoneMusic\Jungle\DayJungle02.mp3','zg_b.wav':r'Sound\Ambience\ZoneAmbience\JungleDay.wav','raptor.wav':r'Sound\Creature\Raptor\mRaptorAggroA.wav','bell.wav':r'Sound\Doodad\BellTollTribal.wav','zg_c.mp3':r'Sound\Music\Musical Moments\ZulGurubVooDoo.mp3'}
for n,p in SND.items(): props.sound(n,p)
def g(n,dx,dy,yaw=90,**k): return host(n,X+dx,Y+dy,yaw,z=Z,ground=False,floor=True,**k)
def yard(n,dx,dy,yaw=90,**k): return host(n,X+dx,Y+dy,yaw,**k)
C='Tahomo Brakk Zulrek Thrakka Mulgrin Velora Skarn Jinzala Hornak Xanthis Zenjara Malgore Druzha Ashmere Ragdur Tanoka'.split()
RD=[g(n,(i%6-2.5)*2.0+(i//6)*.7,-(i//6)*2.4) for i,n in enumerate(C)]
AWAY=dict(who='Morticus',at=-3,draw=False)
def name(at,until,n,t): r.add('title',at=at,until=until,text=f'#{n}',size=150.,y=.1,colour='FFD100'); r.add('title',at=at+.12,until=until,text=t,size=84.,y=.165)
# the raid
s0=r.say('s0','Morticus',at=.2,gap=.3)
hy=5.5
r.cut(0,[key(0,around='Morticus',look=[0,-2.5,2.2],distance=17,angle=90,height=.6,fov=50),key(3.1,around='Morticus',look=[0,-.6,1.7],distance=5.2,angle=90,height=.1,fov=48)],guest=[g('Morticus',0,hy),*RD],act=[AWAY,em('Morticus',.4,1)]+[em(n,.3+.17*i,[10,4,11,1,10,23][i%6]) for i,n in enumerate(C)],gaze=[look('Morticus',tilt=0.)])
r.add('title',at=0.,until=2.9,text='5 PEOPLE',size=170.,y=.1,colour='FFD100'); r.add('title',at=0.,until=2.9,text='in every raid',size=84.,y=.18)
# one
s1=r.say('s1',gap=.35); w=r.word
YD=60
def wait(a,b,T): return [key(0,around='Skarn',look=[0,-3,1.9],distance=a,angle=86,height=.9,fov=50),key(T,around='Skarn',look=[0,-3,1.9],distance=b,angle=86,height=.8,fov=50)]
CR=[(n,(i%5-2)*2.3+(i//5)*.9,YD-5-(i//5)*2.6) for i,n in enumerate(C) if n!='Skarn']
sk=yard('Skarn',0,YD)
r.cut(s1-.1,[key(0,around='Skarn',look=[0,0,1.5],distance=3.2,angle=86,height=.0,fov=44),key(2.2,around='Skarn',look=[0,0,1.6],distance=2.5,angle=88,height=.0,fov=44)],guest=[sk]+[yard(*c) for c in CR],aperture=.02,exposure=1.3,light=[dict(around='Skarn',place=[1.,2.2,2.4],color=[1.3,1.15,.9],range=7.)])
name(s1,s1+2.0,1,'THE AFK'); L=[('[Raid] [Skarn]: afk 2 min',props.RAID)]; props.chat(L,'props/g_afk.png',rows=1,size=56)
a2=w('s1',5,s1); r.add('picture',at=a2-.1,until=w('s1',9,s1)+.2,file=P+'g_afk.png',x=.5,y=.8,width=.94); r.snd(a2-.1,'props/snd/whisper.wav',-8)
t3=w('s1',9,s1); T=(r.t-t3)/4
r.cut(a2-.05,wait(12,11,1.6),guest=[sk]+[yard(*c) for c in CR],act=[em(n,.1+.2*i,1) for i,(n,_,_) in enumerate(CR[:6])])
r.cut(t3-.1,wait(11,10.7,T),guest=[sk]+[yard(*c) for c in CR],act=[dict(who=c[0],at=-3,stand=1) for c in CR],minute=1130)
r.cut(t3-.1+T,wait(10.7,10.4,T),guest=[sk]+[yard(*c) for c in CR],act=[dict(who=c[0],at=-3,stand=3) for c in CR],minute=30,exposure=1.2)
bones=[dict(who=f'Bones{i}',model=BONES,place=[X+c[1],Y+c[2],0],yaw=90,ground=True) for i,c in enumerate(CR)]
r.cut(t3-.1+2*T,wait(10.4,9.4,2*T+.2),guest=[sk]+bones,act=[dict(who=b['who'],at=-3,stand=7) for b in bones])
for k in range(1,3): r.snd(t3-.1+k*T-T,'props/snd/bell.wav',-6)
# two
s2=r.say('s2',gap=.35); h2=w('s2',4,s2)
hu=g('Jinzala',0,2); 
r.cut(s2-.1,[key(0,around='Jinzala',look=[0,0,1.75],distance=4.2,angle=80,height=.0,fov=46),key(4.6,around='Jinzala',look=[0,0,1.95],distance=2.2,angle=92,height=.0,fov=42)],guest=[hu,*[x for x in RD if x['who']!='Jinzala']],aperture=.02,act=[em('Jinzala',.5,11),em('Jinzala',2.6,273),em('Jinzala',3.6,25)])
name(s2,s2+2.2,2,'THE HUNTER')
RL=props.WARN; L=[]
for i,(a,b) in enumerate([('healing staff','need'),('shield','hunter weapon'),('cloth robe','hunter weapon'),('a fish','hunter weapon')]):
    for j,(t,c) in enumerate([(f'[Raid Leader] [Grosh]: {a}, roll',RL),(f'[Raid] [Jinzala]: {b}',props.RAID)]):
        L.append((t,c)); f=f'props/g_h{i*2+j}.png'; props.chat(L,f,rows=4,size=52); at=s2+.9+(i*2+j)*.44; r.add('picture',at=at,until=at+.44 if i*2+j<7 else r.t-.05,file='../'+f,x=.5,y=.845,width=.94); r.snd(at,'props/snd/whisper.wav',-14)
# three
s3=r.say('s3',gap=.35); v=w('s3',10,s3)
N8=[n for n in C if n not in('Xanthis',)][:11]
ring=[g(n,3.1*math.cos(i*2*math.pi/11),1.+3.1*math.sin(i*2*math.pi/11),math.degrees(i*2*math.pi/11)+180) for i,n in enumerate(N8)]
r.cut(s3-.1,[key(0,look=[X,Y+1,Z+1.6],distance=9.,angle=60,height=5.5,fov=52),key(4.7,look=[X,Y+1,Z+1.6],distance=7.5,angle=125,height=6.5,fov=52)],guest=[g('Xanthis',0,1),*ring],act=[em(n,.1+.23*i+k*2.1,20) for k in range(2) for i,n in enumerate(N8)])
name(s3,s3+2.4,3,'THE MAGE')
W=['water pls','food?','port org','can i get water','WATER','hey can you make food','port uc?','ty','not you','more water pls']; L=[]
for i,t in enumerate(W): L.append((f'[{N8[i%11]}] whispers: {t}',props.WHISPER)); props.chat(L,f'props/g_m{i}.png',rows=4,size=52); at=s3+.5+i*.52; r.add('picture',at=at,until=at+.52 if i<9 else r.t-.05,file=P+f'g_m{i}.png',x=.5,y=.845,width=.94); r.snd(at,'props/snd/whisper.wav',-12)
r.cut(v-.5,[key(0,around="Xanthis's head",look=[0,0,-.05],distance=2.7,angle=90,height=.05,fov=42),key(2.2,around="Xanthis's head",look=[0,0,.05],distance=1.6,angle=90,height=.05,fov=40)],guest=[g('Xanthis',0,1),*ring],act=[em(n,.05+.11*i,20) for i,n in enumerate(N8)],aperture=.02,gaze=[look('Xanthis',tilt=0.)])
# four
s4=r.say('s4',gap=.35); p4=w('s4',4,s4)
def chase(n,dx,dy,d=30.,T=3.4,**k): return run(n,(-.4,X+dx,Y+YD+dy),(T,X+dx*.8,Y+YD+dy+d))
TR=[(f'Troll{i}',m,((i%4)-1.5)*2.3+(i//4)*.8,-9-(i//4)*3.6-(i%2)) for i,m in enumerate([11167,11074,14832,11100,11109,11080,11167,11100,11758,14832,11074,11109])]
MOB=[dict(who=n,model=m,place=[X+a,Y+YD+b,0],yaw=90,ground=True) for n,m,a,b in TR]+[dict(who='Rex',model=RAPTOR,place=[X-1,Y+YD-20,0],yaw=90,ground=True,scale=1.),dict(who='Wolf',model=PET,place=[X+1.4,Y+YD+1,0],yaw=90,ground=True)]
r.cut(s4-.1,[key(0,around='Velora',look=[0,-5,1.8],distance=15,angle=90,height=1.2,fov=52),key(2.7,around='Velora',look=[0,-3,1.6],distance=8,angle=84,height=.6,fov=54)],guest=[yard('Velora',0,YD),*MOB],path=[chase('Velora',0,0)]+[chase(n,a,b) for n,m,a,b in TR]+[chase('Rex',-1,-20),chase('Wolf',1.4,1.)],shake=1.4)
name(s4,s4+2.3,4,'THE ONE WHO PULLED'); r.snd(s4+.9,'props/snd/raptor.wav',-2)
r.cut(p4-.1,[key(0,around='Velora',look=[.35,0,1.2],distance=5.2,angle=88,height=.0,fov=46),key(2.2,around='Velora',look=[.45,0,1.1],distance=4.8,angle=92,height=.0,fov=46)],guest=[g('Velora',0,3),dict(who='Wolf',model=PET,place=[X+1.3,Y+3.4,Z],yaw=90,floor=True),*[x for x in RD if x['who']!='Velora']],act=[em('Velora',.2,24),em('Velora',1.,25)],gaze=[look('Velora','Wolf',.9,tilt=-20.)],aperture=.01)
# five
s5=r.say('s5',gap=.1); G=g('Grosh',0,3)
r.cut(s5-.1,[key(0,around='Grosh',look=[0,0,1.75],distance=4.,angle=88,height=.0,fov=46),key(4.6,around='Grosh',look=[0,0,1.85],distance=1.7,angle=90,height=.0,fov=42)],guest=[G,*RD],aperture=.02,gaze=[look('Grosh',tilt=0.)])
name(s5,s5+2.6,5,'THE LEADER')
g1=r.say('g1','Grosh',gap=.4,gain=3.)
def yell(a,b,**k): return [key(0,around='Grosh',look=[0,0,1.8],distance=a,angle=90,height=-.15,fov=50),key(1.4,around='Grosh',look=[0,0,1.85],distance=b,angle=90,height=-.15,fov=50)]
r.cut(g1-.04,yell(1.7,1.4),guest=[G,*RD],act=[em('Grosh',.0,22)],shake=5.,flash=True,light=[dict(around='Grosh',place=[0,1.5,1.5],color=[2.5,.2,.1],range=8.)])
r.cut(w('g1',2,g1)-.05,yell(1.2,1.0),guest=[G,*RD],act=[em('Grosh',.0,22)],shake=7.,light=[dict(around='Grosh',place=[0,1.5,1.5],color=[3.,.2,.1],range=8.)])
r.cut(w('g1',4,g1)-.05,[key(0,around='Grosh',look=[0,-1.5,2.],distance=9.,angle=90,height=.5,fov=52),key(2.,around='Grosh',look=[0,-1.5,2.],distance=8.,angle=90,height=.5,fov=52)],guest=[G,*RD],act=[em('Grosh',.0,22)]+[em(n,.1+.02*i,[18,16][i%2]) for i,n in enumerate(C)],shake=4.)
for a,b,t in((0,2,'MORE DOTS!'),(2,4,'MORE DOTS!!'),(4,None,'STOP DOTS!')): r.add('title',at=w('g1',a,g1),until=w('g1',b,g1)-.03 if b else r.t-.15,text=t,size=170. if a<4 else 190.,y=.14,colour='FF3020')
# you
s6=r.say('s6','Morticus',gap=.35); s7=r.say('s7','Morticus',gap=0.)
m=g('Morticus',0,hy)
r.cut(s6-.2,[key(0,around='Morticus',look=[0,0,1.6],distance=4.4,angle=82,height=.0,fov=46),key(4.1,around='Morticus',look=[0,0,1.68],distance=2.2,angle=90,height=.0,fov=42)],guest=[m,*RD],act=[AWAY,em('Morticus',.3,1)],gaze=[look('Morticus',tilt=0.)],aperture=.02,minute=1090,exposure=.65)
r.cut(s7-.12,[key(0,around="Morticus's head",look=[0,0,-.02],distance=1.35,angle=90,height=.0,fov=38),key(3.,around="Morticus's head",look=[0,0,0],distance=1.0,angle=90,height=.0,fov=36)],guest=[m,*RD],act=[AWAY],gaze=[look('Morticus',tilt=0.)],aperture=.012,minute=1090,exposure=.65)
r.end=r.t+1.9; r.add('title',at=r.t+.3,until=r.end,text='TAG THEM',size=150.,y=.13,colour='FFD100'); r.snd(s7+.25,'props/snd/boom.wav',-4)
r.snd(0,'props/snd/zg_b.wav',-14,seconds=min(r.end,30.),fade_out=1.)
r.snd(0,'props/snd/zg_a.mp3',-12,seconds=g1,fade_in=.2,fade_out=.05,under=True); r.snd(s6-.2,'props/snd/zg_c.mp3',-12,seconds=r.end-s6+.2,fade_in=.4,fade_out=.8,under=True)
r.write()
