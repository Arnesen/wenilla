import sys; sys.path.insert(0,'.')
from reel import *; import props
P='../props/'; LA='../takes/lair.take'; ON='../takes/ony.take'; Z=-86.5
r=Reel('ony',dict(Morticus='FFFFFF',Grosh='E0B080'),gamma=1.2,grade='vignette=PI/6')
r.every.update(take=LA,mark='lair',**{'from':3.},aperture=0.)
for n,p in {'ony_a.mp3':r'Sound\Music\ZoneMusic\Volcanic\DayVolcanic01.mp3','ony_b.mp3':r'Sound\Music\ZoneMusic\Volcanic\NightVolcanic01.mp3','hit.wav':r'Sound\Spells\KnockDown.wav','egg.wav':r'Sound\Creature\Razorgore\RazorgoreEggsBreak1.wav','fire.wav':r'Sound\Spells\Flamebreath.wav'}.items(): props.sound(n,p)
IC={'bag':30271,'head':30794,'storm':33655,'blood':33743,'db':29161,'vis':32197,'shard':26374}
for k,d in IC.items(): props.icon(d,f'props/i_{k}.png')
OX,OY=8,-215
def boss(**k): return dict(dict(who='Ony',model=8570,scale=.75,place=[OX,OY,Z],yaw=0,ground=False,floor=True),**k)
def ra(n,x,y,yaw,**k): return dict(dict(who=n,take=ON,place=[x,y,Z],yaw=yaw,ground=False,floor=True),**k)
def ho(n,x,y,yaw,**k): return host(n,x,y,yaw,z=Z,ground=False,floor=True,**k)
NAMES='Cinderella Emberlyn Archibald Hexandra Hawkeyes Arrowyn Orsolya Lunareth Fernwyn Dirkwell Vexley Sylvane'.split()
SIDE=[(n,OX+3-(i//2%3)*5,OY+(1 if i%2 else -1)*(15+(i//6)*3.5),-90*(1 if i%2 else -1)) for i,n in enumerate(NAMES)]
RAID=[ra('Haldric',OX+18,OY,180)]+[ra(*q) for q in SIDE]
HIDE=['Onyxia','Onyxia Trigger']
AWAY=dict(who='Morticus',at=-3,draw=False)
def top(T,a0=180,d0=43,h0=42,d1=None,**k): return [key(0,look=[OX-2,OY,-84],distance=d0,angle=a0,height=h0,fov=52),key(T,look=[OX-2,OY,-84],distance=(d1 or d0-7),angle=a0+k.get('da',5),height=h0-4,fov=52)]
def phase(at,until,a,b): r.add('title',at=at,until=until,text=a,size=100.,y=.12,colour='FFD100'); r.add('title',at=at+.25,until=until,text=b,size=54.,y=.172)
# 0 the hosts in front of her, asleep
hx,hy=-37,-216
mo=ho('Morticus',hx,hy,180); gr=ho('Grosh',hx+.2,hy+1.7,185)
o1=r.say('o1','Morticus',at=.25,gap=.0)
r.cut(0,[key(0,around='Morticus',look=[4,.7,2.6],distance=13,angle=180,height=.4,fov=52),key(4.7,around='Morticus',look=[1.,.7,2.],distance=6.6,angle=182,height=.1,fov=52)],guest=[mo,gr],act=[AWAY,em('Morticus',.3,1),em('Morticus',3.2,25)],gaze=[look('Morticus',tilt=0.),look('Morticus','Grosh',at=2.9),look('Grosh','Onyxia',at=0),look('Grosh',at=2.4)],exposure=.85)
r.add('title',at=0.,until=3.2,text='ONYXIA',size=190.,y=.12,colour='FF3020'); r.add('title',at=1.15,until=3.2,text='in one minute',size=70.,y=.2)
g1=r.say('g1','Grosh',at=r.t+.05,gap=.35)
r.cut(g1-.1,[key(0,around='Grosh',look=[0,0,1.65],distance=2.2,angle=190,height=-.2,fov=44),key(1.6,around='Grosh',look=[0,0,1.7],distance=1.7,angle=188,height=-.2,fov=44)],guest=[mo,gr],act=[AWAY],exposure=.85,aperture=.015)
# phase one
o2=r.say('o2',gap=.35); w=lambda i,n,at:r.word(i,n,at)
r.cut(o2-.1,top(4.2),guest=[boss()]+RAID,hide=HIDE,quiet=True,exposure=1.4)
phase(o2,o2+4.,'PHASE ONE','100% to 65%')
r.add('pin',at=w('o2',3,o2),until=o2+4.05,text='TANK',place=[OX+18,OY,Z],up=3.2,colour='60B0FF',size=76.)
nb=w('o2',10,o2)
r.cut(nb-.08,[key(0,look=[OX+8,OY,-82],distance=34,angle=38,height=20,fov=58),key(2.5,look=[OX+7,OY,-83],distance=31,angle=32,height=17,fov=58)],guest=[boss()]+RAID,hide=HIDE,quiet=True,exposure=1.4)
r.add('zone',at=nb+.1,until=nb+2.35,who='Ony',radius=28.,arc=60.,turn=0.,inner=5.,colour='FF3020')
fb=w('o2',15,o2)
r.cut(fb-.1,[key(0,around='Onyxia',look=[-6,0,4],distance=40,angle=142,height=9,fov=56),key(1.9,around='Onyxia',look=[-6,0,4],distance=33,angle=136,height=6,fov=56)],take=ON,mark='pull',**{'from':21.9},shake=1.)
# the tail
o3=r.say('o3',gap=.3)
r.cut(o3-.1,top(2.,d0=48,h0=40),guest=[boss()]+RAID,hide=HIDE,quiet=True,exposure=1.4)
r.add('zone',at=o3+.1,until=o3+1.85,who='Ony',radius=32.,arc=70.,turn=180.,inner=5.,colour='FF3020')
tl=w('o3',5,o3)
fly=dict(who='Grosh',how='fall',floor=False,key=[dict(at=0.,place=[-13.,-219.,Z-1.6],yaw=0.),dict(at=.3,place=[-13.,-219.,Z-1.6],yaw=0.),dict(at=1.1,place=[-34.,-236.,-76.],yaw=0.,pitch=400.)])
land=dict(who='Grosh',how='fall',floor=False,key=[dict(at=0.,place=[-24.,-262.,-79.],yaw=0.,pitch=300.),dict(at=.6,place=[-40.,-267.,-91.2],yaw=0.,pitch=640.)])
r.cut(tl-.1,[key(0,look=[-10,-218,-83.5],distance=20,angle=205,height=2.6,fov=58),key(1.1,look=[-14,-220,-82.5],distance=20,angle=205,height=2.6,fov=58)],guest=[boss(),ho('Grosh',-13,-219,0)],path=[fly],act=[dict(who='Ony',at=.0,cast=15847)],hide=HIDE,quiet=True,exposure=1.2)
r.cut(tl+.9,[key(0,look=[-39,-266,-89.4],distance=13,angle=18,height=4,fov=58),key(2.6,look=[-39,-266,-89.8],distance=8.5,angle=26,height=3,fov=58)],guest=[ho('Grosh',-40,-267,20)],path=[land],act=[dict(who='Grosh',at=.6,stand=7)],hide=HIDE,quiet=True,shake=.6)
r.snd(tl+.25,'props/snd/hit.wav',0); r.snd(tl+1.5,'props/snd/egg.wav',0)
r.add('pin',at=tl+1.5,until=o3+4.6,text='EGGS',place=[-39,-267,-90],up=3.4,colour='FF6040',size=84.)
# the sides
o4=r.say('o4',gap=.35)
r.cut(o4-.1,top(3.9,d0=46,h0=46,da=-6),guest=[boss()]+RAID,hide=HIDE,quiet=True,exposure=1.4)
h1,h2=w('o4',4,o4),w('o4',6,o4)
r.add('zone',at=o4+.1,until=o4+3.8,who='Ony',radius=28.,arc=60.,inner=5.,colour='FF3020'); r.add('zone',at=o4+.1,until=o4+3.8,who='Ony',radius=32.,arc=70.,turn=180.,inner=5.,colour='FF3020')
for a,t,y in((h1,90.,1),(h2,-90.,-1)): r.add('zone',at=a-.05,until=o4+3.8,who='Ony',radius=26.,arc=84.,turn=t,inner=6.,colour='30E050'); r.add('pin',at=a,until=o4+3.8,text='HERE',place=[OX-1,OY+y*13.5,Z],up=1.,colour='60FF80',size=80.)
# phase two
o5=r.say('o5',gap=.35); fl=w('o5',4,o5)
r.cut(o5-.1,[key(0,around='Onyxia',look=[0,0,8],distance=50,angle=180,height=-10,fov=62),key(3.4,around='Onyxia',look=[0,0,12],distance=45,angle=186,height=-14,fov=60)],take=ON,mark='land',**{'from':8.},exposure=1.5,shake=.6)
phase(o5,o5+3.4,'PHASE TWO','65% to 40%')
k2=w('o5',8,o5)
r.cut(k2-.1,[key(0,look=[-60,-205,-84],distance=26,angle=20,height=6,fov=58),key(3.4,look=[-62,-207,-85],distance=17,angle=6,height=4,fov=58)],take=ON,mark='land',**{'from':24.},shake=.8)
mw=w('o5',13,o5)
r.add('title',at=mw-.05,until=r.t-.1,text='MANY WHELPS',size=120.,y=.14,colour='FF7030')
# deep breath
o6=r.say('o6',gap=.35)
LX=-10
def spread(i,n): x=LX+6-(i%6)*6.; y=OY+((i%3)-1)*3.2; s=1 if (i%2) else -1; return ra(n,x,y,0),run(n,(0.,x,y,Z),(2.0+.06*i,x,y,Z),(3.7+.06*i,x-1,y+s*(13+(i%3)*2),Z),ground=False)
G,PA=zip(*[spread(i,n) for i,n in enumerate(NAMES)])
for p in PA: p['floor']=True
air=boss(place=[24,OY,-77.],yaw=180,floor=False,scale=.6)
r.cut(o6-.1,[key(0,look=[-6,OY,-84],distance=44,angle=176,height=33,fov=60),key(3.8,look=[-6,OY,-84],distance=41,angle=168,height=31,fov=60)],guest=[air,*G],path=list(PA),hide=HIDE,quiet=True,exposure=1.4)
r.add('trail',at=w('o6',5,o6)-.1,until=o6+3.7,places=[[26,OY,Z],[0,OY,Z],[-20,OY,Z-1],[-34,OY,Z-2]],width=9.,grow=.7,colour='FF3020')
rs=w('o6',11,o6)
r.cut(rs+.25,[key(0,around='Onyxia',look=[0,0,8],distance=52,angle=190,height=-12,fov=62),key(2.,around='Onyxia',look=[0,0,7],distance=50,angle=194,height=-12,fov=62)],take=ON,mark='land',**{'from':8.4},act=[dict(who='Onyxia',at=-.3,cast=17086)],exposure=1.3,shake=1.6)
# phase three
o7=r.say('o7',gap=.4); fe=w('o7',7,o7)
r.cut(o7-.1,[key(0,around='Onyxia',look=[-4,0,5],distance=42,angle=222,height=9,fov=56),key(2.4,around='Onyxia',look=[-4,0,5],distance=34,angle=205,height=5,fov=56)],take=ON,mark='air',**{'from':43.},shake=.8)
phase(o7,fe-.12,'PHASE THREE','40% to 0%')
import math
def flee(i,n):
    x,y=OX-22+(i%4)*4.,OY-8+(i//4)*7.; ks=[(0.,x,y,Z)]
    for s in range(1,7): a=i*1.9+s*2.1; x+=5.2*math.cos(a); y+=5.2*math.sin(a); ks.append((s*.75,x,y,Z))
    p=run(n,*ks,ground=False); p['floor']=True; return ra(n,ks[0][1],ks[0][2],0),p
G,PA=zip(*[flee(i,n) for i,n in enumerate(NAMES)])
r.cut(fe-.1,[key(0,look=[OX-14,OY,-84],distance=32,angle=196,height=11,fov=58),key(2.,look=[OX-14,OY,-84],distance=28,angle=190,height=9,fov=58)],guest=[boss(yaw=180),*G],path=list(PA),act=[dict(who='Ony',at=.0,cast=18431)],hide=HIDE,quiet=True,exposure=1.4,shake=1.8)
r.add('title',at=fe,until=fe+1.75,text='FEAR',size=170.,y=.15,colour='A060FF')
lt=w('o7',10,o7)
CROWD=[ra(n,OX-9-(i//4)*3.4-(i%2),OY-6.5+(i%4)*4.3,0) for i,n in enumerate(NAMES)]; KILL=r.word('o7',14,o7)+.1-(lt-.1)
r.cut(lt-.1,[key(0,look=[OX-5,OY,-82.5],distance=24,angle=196,height=5,fov=58),key(2.9,look=[OX-5,OY,-82.5],distance=21,angle=188,height=4,fov=58)],guest=[boss(yaw=0),*CROWD],act=[dict(who=n,at=.1+.13*i,strike='Ony') for i,n in enumerate(NAMES)]+[dict(who='Ony',at=KILL,stand=7)],hide=HIDE,quiet=True,exposure=1.3,shake=.8)
# the reward
o8=r.say('o8',gap=1.2)
r.cut(o8-.15,[key(0,look=[OX-5,OY,-80],distance=22,angle=188,height=4,fov=58),key(5.6,look=[OX-5,OY,-80.5],distance=19,angle=178,height=3.4,fov=58)],guest=[boss(yaw=0),*CROWD],act=[dict(who='Ony',at=-3,stand=7)]+[em(n,.2+.35*(i%5),4) for i,n in enumerate(NAMES)],hide=HIDE,quiet=True,exposure=1.)
rows=[('storm','Two tier 2 helmets','','C060FF',w('o8',2,o8)),('bag','Onyxia Hide Backpack','18 slots','4090FF',w('o8',4,o8)),('head','Head of Onyxia','100%','C060FF',w('o8',8,o8)),('db','Deathbringer','8%','C060FF',w('o8',8,o8)+.35),('vis',"Vis'kag the Bloodletter",'8%','C060FF',w('o8',8,o8)+.6)]
c0=o8+.05; r.add('card',at=c0,until=r.t-.1,y=.13,title='LOOT',rows=[dict(icon=P+f'i_{k}.png',text=t,note=n,colour=c,after=a-c0) for k,t,n,c,a in rows])
# any questions
mq=ho('Morticus',hx,hy,180); gq=ho('Grosh',hx+.35,hy+1.35,196)
o9=r.say('o9','Morticus',gap=.55)
two=lambda T:[key(0,around='Morticus',look=[.2,.65,1.6],distance=4.6,angle=183,height=.05,fov=46),key(T,around='Morticus',look=[.2,.65,1.6],distance=4.1,angle=183,height=.05,fov=46)]
r.cut(o9-.25,two(2.),guest=[mq,gq],act=[AWAY,em('Morticus',.2,6)],gaze=[look('Morticus','Grosh',at=1.2)],exposure=.85,aperture=.01)
g2=r.say('g2','Grosh',gap=.0)
r.cut(g2-.2,[key(0,around='Grosh',look=[0,0,1.65],distance=1.9,angle=192,height=-.1,fov=42),key(2.,around='Grosh',look=[0,0,1.7],distance=1.5,angle=190,height=-.1,fov=42)],guest=[mq,gq],act=[AWAY,em('Grosh',.2,6)],exposure=.85,aperture=.012)
b=r.t+.15
r.cut(b,two(3.),flash=True,guest=[mq,gq],act=[AWAY,dict(who='Grosh',at=-.35,stand=7),dict(who='Grosh',at=-.25,cast=11366,toward='Grosh')],gaze=[look('Morticus','Grosh',at=.9,tilt=-20.),look('Morticus',at=2.3)],light=[dict(around='Grosh',place=[0,0,1.5],color=[4.,1.6,.4],range=9.,flicker=.6)],exposure=1.1,shake=1.)
r.snd(b-.35,'props/snd/fire.wav',-1); r.snd(b,'props/snd/boom.wav',-3)
r.add('title',at=b+1.35,until=b+3.6,text='-50 DKP',size=170.,y=.16,colour='FF3020'); r.end=b+3.6
# --- sound
r.snd(0,'props/snd/ony_a.mp3',-13,seconds=o2,fade_in=.2,fade_out=.4,under=True); r.snd(o2-.2,'props/snd/ony_b.mp3',-13,seconds=o8-o2,fade_in=.3,fade_out=.5,under=True); r.snd(o8-.2,'props/snd/ony_a.mp3',-13,**{'from':20.},seconds=b-o8+.1,fade_in=.3,fade_out=.1,under=True)
r.write()
