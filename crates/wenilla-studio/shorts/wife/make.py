import sys; sys.path.insert(0,'.')
from reel import *; import props
B='../takes/barrens.take'; P='../props/'
r=Reel('wife',dict(Morticus='FFFFFF',Grosh='E0B080',Mankrik='FFB060'),gamma=1.2,grade='vignette=PI/7')
r.every.update(take=B,mark='mankrik',**{'from':3.},minute=1050,aperture=.012)
for n,p in dict(m1=r'Sound\Music\ZoneMusic\BarrenDry\DayBarrenDry01.mp3',m2=r'Sound\Music\ZoneMusic\BarrenDry\DayBarrenDry03.mp3',m3=r'Sound\Music\Musical Moments\gloomy\gloomy01.mp3').items(): props.sound(f'wife_{n}.mp3',p)
for n,p in dict(whisper=r'Sound\Interface\iTellMessage.wav',map=r'Sound\Interface\iQuestLogOpenA.wav',accept=r'Sound\Interface\iQuestActivate.wav',done=r'Sound\Interface\iQuestComplete.wav',wind=r'Sound\Ambience\ZoneAmbience\PlainsDesertDay.wav').items(): props.sound(n+'.wav',p)
# --- props
ask=['where is mankriks wife','WHERE IS MANKRIKS WIFE','anyone know where mankriks wife is??','south','lol','chuck norris','no but seriously where is she','thunderfury','mankriks wife???']
who=['Grosh','Legolasxx','Orcishly','Tahomo','Skarn','Roflstomp','Grosh','Zulrek','Grosh']
L=[]
for i,(a,w) in enumerate(zip(ask,who)): L.append((f'[1. General - The Barrens] [{w}]: {a}',props.GEN)); props.chat(L,f'props/chat{i}.png')
RD=[(-480,-2652),(-570,-2652),(-722,-2620),(-758,-2591),(-880,-2525),(-988,-2480),(-1061,-2455),(-1206,-2448),(-1330,-2465),(-1385,-2495),(-1429,-2548),(-1530,-2549),(-1625,-2523),(-1669,-2538),(-1766,-2542),(-1820,-2495),(-1840,-2470),(-1787,-2376)]
props.route('Barrens',RD,'props/way',n=10,crop=(700,300,1340,760),marks=[dict(p=(-521,-2641),text='The Crossroads',dx=46),dict(p=(-1787,-2376),cross=1,at=.98),dict(p=(-1787,-2376),text='49, 50',dx=-150,at=.98)])
props.quest('Lost in Battle',['Find Mankrik\'s wife in the Barrens, south of the Crossroads. Then bring him the news.'],'props/quest.png',portrait='props/mankrik.png',tail=('Level 14 or higher','Horde only','100% sad'))
# --- the storyboard. The host stands on the road south of the Crossroads, the inn behind him
hx,hy=-640,-2637
mo=host('Morticus',hx,hy,180+0); gr=host('Grosh',hx-.3,hy+1.6,185)
AWAY=dict(who='Morticus',at=-3,draw=False)
def cu(a0,a1,d0,d1,h=1.62,fov=36,T=4.,w='Morticus',z=.05,x=0.): return [key(0,around=w,look=[x,0,h],distance=d0,angle=a0,height=z,fov=fov),key(T,around=w,look=[x,0,h],distance=d1,angle=a1,height=z,fov=fov)]
# 0 chat floods over the Barrens
r.cut(0,[key(0,around='Grosh',look=[0,0,1.6],distance=6.5,angle=150,height=1.2,fov=54),key(2.,around='Grosh',look=[0,0,1.6],distance=5.4,angle=158,height=.9,fov=54)],guest=[host('Grosh',-900,-2560,-20)],gaze=[look('Grosh',turn=60.),look('Grosh',at=.7,turn=-60.),look('Grosh',at=1.4,turn=50.)],aperture=0.,exposure=.9)
for i in range(9): r.add('picture',at=.05+i*.19 if i else 0.,until=.05+(i+1)*.19 if i<8 else 2.05,file=P+f'chat{i}.png',x=.5,y=.76,width=.94); r.snd(.05+i*.19,'props/snd/whisper.wav',-14)
r.t=2.05
a=r.say('m1','Morticus'); r.cut(2.0,cu(196,186,3.4,2.0,T=4.6),guest=[mo],gaze=[look('Morticus',tilt=0.)],act=[AWAY,em('Morticus',.3,1)])
b=r.say('m2','Morticus',gap=.3); r.cut(b-.1,cu(172,176,1.5,1.15,h=1.7,fov=38,T=2),guest=[mo],aperture=.02)
# Mankrik
MK=(-521.0,-2641.4,95.9); m3=r.say('m3','Morticus',gap=.2)
mm=host('Morticus',-522.2,-2643.6,262,z=95.9,ground=False,without=[15,16])
r.cut(m3-.1,[key(0,around='Mankrik',look=[-.4,-.9,1.75],distance=7,angle=246,height=.5,fov=46),key(3.2,around='Mankrik',look=[-.4,-1.0,1.7],distance=5.0,angle=250,height=.2,fov=46)],guest=[mm],act=[AWAY,em('Morticus',.15,25)],gaze=[look('Morticus','Mankrik',0.),look('Morticus',at=1.3)],watch=['Mankrik'])
r.add('pin',at=m3+.4,until=m3+3.1,text='MANKRIK',who='Mankrik',up=3.0,colour='FFD100'); r.add('pin',at=m3+1.5,until=m3+3.1,text='The Crossroads',who='Mankrik',up=2.65,size=44.)
q=r.word('m3',8,m3)-.12
r.cut(q,[key(0,around='Mankrik',look=[0,0,1.9],distance=2.5,angle=262,height=-.15,fov=40),key(3,around='Mankrik',look=[0,0,1.95],distance=1.9,angle=256,height=-.1,fov=40)],aperture=.03)
r.add('picture',at=q+.1,until=m3+6.4,file=P+'quest.png',x=.5,y=.36,width=.74); r.snd(q+.1,'props/snd/accept.wav',-4)
# the way
m4=r.say('m4','Morticus',gap=.1)
r.cut(m4-.05,[key(0,look=[-590,-2648,96],distance=2,angle=180,height=170,fov=56),key(2.8,look=[-740,-2608,96],distance=60,angle=180,height=150,fov=56)],aperture=0.,shake=0.)
W=11; T0=m4+.05; T1=m4+2.75
for i in range(W): r.add('picture',at=T0+(T1-T0)*i/W,until=T0+(T1-T0)*(i+1)/W if i<W-1 else T1,file=P+f'way{i:02}.png',x=.5,y=.33,width=1.)
r.add('trail',at=m4+.1,until=T1,places=[[x,y,95.] for x,y in RD[1:6]],width=4.,grow=2.2,colour='FF4020'); r.snd(T0,'props/snd/map.wav',-3)
m5=r.say('m5','Morticus',gap=.25)
# Grosh runs, and is passed
R0=(-1206,-2448)
g5=host('Grosh',*R0); m5h=host('Morticus',R0[0]+8,R0[1],mount=10672)
r.cut(m5-.05,[key(0,around='Grosh',look=[1.,1.,1.3],distance=8.5,angle=196,height=.6,fov=50),key(4.5,around='Grosh',look=[0,1.1,1.4],distance=7.,angle=200,height=.5,fov=50)],guest=[g5,m5h],path=[run('Grosh',(-.5,-1206,-2447),(4.6,-1242,-2446.5)),run('Morticus',(-.5,-1192,-2444.2),(1.7,-1217,-2444.0),(3.1,-1236,-2444.0),(4.7,-1260,-2444.2))],aperture=.01,gaze=[look('Morticus','Grosh',.8),look('Grosh','Morticus',1.6)],minute=1080)
m6=r.say('m6','Morticus',gap=.1)
r.cut(m6-.05,[key(0,look=[-1808,-2425,96],distance=30,angle=205,height=150,fov=52),key(3.3,look=[-1796,-2392,95],distance=42,angle=225,height=52,fov=52)],mark='corpse',minute=1080,aperture=0.,shake=.05)
r.add('trail',at=m6,until=m6+3.1,places=[[x,y,93.] for x,y in RD[-5:-1]],width=3.,grow=1.,colour='FF4020')
r.add('trail',at=m6+1.,until=m6+3.1,places=[[-1838,-2470,93],[-1815,-2425,93],[-1794,-2388,93]],width=2.6,grow=1.1,colour='FFD100')
r.add('pin',at=m6+1.7,until=m6+3.2,text='TWO HUTS',place=[-1790,-2378,104],up=4.,colour='FFD100',size=80.)
m7=r.say('m7','Morticus',gap=.45); c7=r.word('m7',2,m7)
mb=host('Morticus',-1787.5,-2377.5,50,without=[15,16]); gb=host('Grosh',-1788.9,-2376.2,40)
r.cut(m7-.05,[key(0,around='Beaten Corpse',look=[-.4,.3,.9],distance=9,angle=100,height=2.2,fov=46),key(5.6,around='Beaten Corpse',look=[-.4,.3,.35],distance=4.6,angle=99,height=1.5,fov=46)],mark='corpse',minute=1100,watch=['Beaten Corpse'],aperture=.02)
r.add('pin',at=c7,until=m7+5.6,text='BEATEN CORPSE',who='Beaten Corpse',up=1.25,colour='FFD100',size=72.); r.add('pin',at=c7+.4,until=m7+5.6,text='49, 50',who='Beaten Corpse',up=1.0,size=48.)
m8=r.say('m8','Morticus',gap=.4); w8=r.word('m8',5,m8)
r.cut(m8-.1,[key(0,around='Beaten Corpse',look=[-.6,0,.75],distance=5.2,angle=60,height=.7,fov=44),key(3.,around='Beaten Corpse',look=[-.6,0,.8],distance=4.4,angle=52,height=.7,fov=44)],mark='corpse',minute=1100,guest=[mb,gb],act=[AWAY,dict(who='Grosh',at=.2,stand=8)],gaze=[look('Grosh','Beaten Corpse'),look('Morticus',tilt=-22.)],aperture=.012)
r.add('picture',at=m8+.05,until=w8-.05,file=P+'inspect.png',x=.5,y=.3,width=.86)
r.cut(w8-.1,[key(0,around='Mankrik',look=[0,0,1.5],distance=3.8,angle=246,height=-.3,fov=42),key(3.8,around='Mankrik',look=[.1,-.3,1.3],distance=3.1,angle=254,height=-.5,fov=42)],act=[em('Mankrik',.9,18)],aperture=.03,minute=1100)
m9=r.say('m9','Morticus',gap=.9)
r.cut(m9-.3,cu(188,180,2.3,1.9,T=3.6,fov=38),guest=[mo],act=[AWAY,em('Morticus',.2,1)],minute=1110)
g1=r.say('g1','Grosh',gap=.0)
r.cut(g1-.25,[key(0,around='Morticus',look=[.1,.55,1.62],distance=4.4,angle=182,height=.05,fov=45),key(4.5,around='Morticus',look=[.1,.5,1.62],distance=3.9,angle=182,height=.05,fov=45)],guest=[mo,host('Grosh',hx+.7,hy+1.15,190)],act=[AWAY],gaze=[look('Grosh','Morticus'),look('Morticus',at=0),look('Morticus','Grosh',at=1.6),look('Morticus',at=3.0)],minute=1110)
r.end=r.t+1.7
r.add('title',at=.0,until=2.0,text="MANKRIK'S WIFE",size=104.,y=.13,colour='FFD100'); r.add('title',at=.4,until=2.0,text='A complete guide',size=52.,y=.185)
r.add('title',at=g1+2.7,until=r.end,text='SEND THIS TO HIM',size=92.,y=.14,colour='FFD100')
# --- sound
r.snd(0,'props/snd/wind.wav',-18,seconds=r.end,fade_out=.8)
r.snd(0,'props/snd/wife_m1.mp3',-13,seconds=w8,fade_in=.2,fade_out=.6,under=True); r.snd(w8,'props/snd/wife_m3.mp3',-11,seconds=m9-w8-.1,fade_in=.3,fade_out=.3,under=True); r.snd(m9-.1,'props/snd/wife_m2.mp3',-13,seconds=r.end-m9,fade_in=.3,fade_out=.8,under=True)
r.snd(r.t+.3,'props/snd/done.wav',-3)
r.write()
