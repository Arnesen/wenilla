import sys; sys.path.insert(0,'.')
from reel import *; import props
YO='../takes/young.take'; ON='../takes/ony.take'; P='../props/'; w=None
r=Reel('first',{},gamma=1.08,grade='vignette=PI/6'); w=r.word
r.every.update(take=YO,mark='north',**{'from':3.},minute=420,aperture=0.)
for n,p in {'f_elwynn.mp3':r'Sound\Music\ZoneMusic\Forest\DayForest01.mp3','f_sw.mp3':r'Sound\Music\CityMusic\Stormwind\Stormwind_intro-moment.mp3','f_murloc.wav':r'Sound\Creature\Murloc\mMurlocAggroOld.wav','f_wolf.wav':r'Sound\Creature\Wolf\mWolfAggro1.wav','f_join.wav':r'Sound\interface\FriendJoin.wav','f_level.wav':r'Sound\interface\LevelUp.wav','f_birds.wav':r'Sound\Ambience\ZoneAmbience\ForestNormalDay.wav','f_night.wav':r'Sound\Ambience\ZoneAmbience\ForestNormalNight.wav','f_loot.wav':r'Sound\interface\LootCoinLarge.wav'}.items():
    try: props.sound(n,p)
    except Exception as e: print('no',p)
def g(n,x,y,yaw=0,z=0,take=YO,**k): return host(n+'2' if take==YO else n,x,y,yaw,z=z,take=take,ground=z==0,floor=z!=0,**({'is':n} if take==YO else {}),**k)
def beast(n,m,x,y,yaw,**k): return dict(dict(who=n,model=m,place=[x,y,0],yaw=yaw,ground=True),**k)
r.every.update(hide=['Pippa','Tomas','Wren'])
SOFT=dict(aperture=.02)
PI=lambda x,y,yaw,**k:g('Pippa',x,y,yaw,**k)
# level one, before the abbey
f1=r.say('f1',at=.35,gap=.7)
r.cut(0,[key(0,around='Pippa2',look=[0,0,1.5],distance=3.4,angle=166,height=.4,fov=46),key(3.,around='Pippa2',look=[.4,0,2.4],distance=6.4,angle=160,height=.9,fov=52)],guest=[PI(-8946,-133,-18)])
r.add('title',at=0.05,until=r.t-.1,text='LEVEL 1',size=170.,y=.12,colour='FFD100')
# you just walked
f2=r.say('f2',gap=.35); a=w('f2',6,f2); b=w('f2',11,f2)
r.cut(f2-.15,[key(0,around='Pippa2',look=[0,0,1.6],distance=5.5,angle=190,height=.5,fov=50),key(2.4,around='Pippa2',look=[0,0,1.7],distance=6.,angle=186,height=.7,fov=50)],guest=[PI(-9002,-84,200)],path=[run('Pippa2',(-.3,-9002,-84),(3.,-9021,-74))])
r.cut(a-.1,[key(0,around='Pippa2',look=[0,0,1.4],distance=6.8,angle=74,height=1.4,fov=48),key(2.1,around='Pippa2',look=[0,0,1.5],distance=6.4,angle=70,height=1.4,fov=48)],guest=[PI(-9180,-117,200)],path=[run('Pippa2',(-.3,-9180,-117),(2.6,-9196,-106))],minute=560)
r.cut(b-.1,[key(0,around='Pippa2',look=[0,0,1.6],distance=6,angle=20,height=.5,fov=50),key(2.,around='Pippa2',look=[0,0,1.6],distance=11,angle=26,height=2.2,fov=50)],guest=[PI(-9400,30,200)],path=[run('Pippa2',(-.3,-9400,30),(2.2,-9415,36))],minute=1070)
# you died
f3=r.say('f3',gap=.55); m1=w('f3',5,f3); m2=w('f3',9,f3)
dead=[dict(who='Pippa2',at=-3,stand=7)]
r.cut(f3-.15,[key(0,around='Wolf',look=[0,0,.5],distance=4.2,angle=200,height=1.1,fov=46),key(2.4,around='Wolf',look=[0,0,.6],distance=3.4,angle=212,height=.9,fov=46)],guest=[PI(-9010.8,-80.,40),beast('Wolf',447,-9010,-79.3,200)],act=dead,minute=600,**SOFT)
MX,MY=-9474,-186
r.cut(m1-.1,[key(0,around='Mrgl',look=[0,0,.7],distance=4.4,angle=0,height=1.1,fov=46),key(1.7,around='Mrgl',look=[0,0,.8],distance=3.6,angle=12,height=.9,fov=46)],guest=[PI(MX+.9,MY+.7,200),beast('Mrgl',617,MX,MY,0)],act=dead+[em('Mrgl',.2,15)],minute=720,**SOFT)
r.cut(m2-.1,[key(0,around='Mrgl',look=[0,0,.8],distance=2.4,angle=4,height=.3,fov=46),key(1.9,around='Mrgl',look=[0,0,.95],distance=1.3,angle=4,height=.1,fov=44)],guest=[PI(MX+.9,MY+1.2,200),beast('Mrgl',617,MX,MY,0)],act=dead+[em('Mrgl',.1,15)],minute=720,**SOFT)
r.snd(f3+.75,'props/snd/f_wolf.wav',-6); r.snd(m1+.2,'props/snd/f_murloc.wav',-5); r.snd(m2+.35,'props/snd/f_murloc.wav',-1)
# a stranger
f4=r.say('f4',gap=.5); n4=w('f4',6,f4); SX,SY=-9190,-112
st=lambda **k:g('Haldric',SX+1.7,SY,180,take=ON,**k)
r.cut(f4-.15,[key(0,around='Pippa2',look=[.85,0,1.35],distance=6.6,angle=82,height=.3,fov=46),key(2.2,around='Pippa2',look=[.85,0,1.4],distance=6.,angle=92,height=.2,fov=46)],guest=[PI(SX,SY,0),st()],act=[em('Haldric',.4,1),em('Pippa2',1.1,3)],gaze=[look('Pippa2','Haldric'),look('Haldric','Pippa2')],minute=1080,**SOFT)
r.cut(n4-.12,[key(0,around='Haldric',look=[0,0,1.25],distance=3.2,angle=222,height=.1,fov=40),key(2.2,around='Haldric',look=[0,0,1.3],distance=2.4,angle=218,height=-.1,fov=44)],guest=[PI(SX,SY,0),st()],act=[em('Haldric',.7,273)],minute=1080,aperture=.03)
props.chat([('You receive item: [Small Brown Pouch].',props.LOOT)],'props/f_bag.png',rows=1,size=54); r.add('picture',at=w('f4',5,f4),until=n4+.9,file=P+'f_bag.png',x=.5,y=.82,width=.94); r.snd(w('f4',5,f4),'props/snd/f_loot.wav',-6)
# the city
f5=r.say('f5',at=r.t+.5,gap=1.9)
r.cut(f5-.6,[key(0,around='Pippa2',look=[0,0,2.2],distance=5.5,angle=222,height=.4,fov=56),key(4.4,around='Pippa2',look=[3,3,7.],distance=17,angle=219,height=5.5,fov=60)],guest=[PI(-9060,440,40,z=93)],path=[dict(run('Pippa2',(-.3,-9064,437,93),(5.,-9036,460,93.5),ground=False),floor=True)],mark='city',minute=450)
# the dragon
f6=r.say('f6',gap=.35); d6=w('f6',9,f6)
r.cut(f6-.2,[key(0,look=[-72,-214,-81.5],distance=21,angle=12,height=1.6,fov=55),key(3.,look=[-70,-214,-81.5],distance=12,angle=4,height=.3,fov=55)],take=ON,mark='cheer',**{'from':1.},minute=720)
r.cut(d6-.1,[key(0,around='Onyxia',look=[-6,0,4],distance=38,angle=142,height=9,fov=56),key(2.,around='Onyxia',look=[-6,0,4],distance=32,angle=137,height=6,fov=56)],take=ON,mark='pull',**{'from':20.},minute=720,shake=.8)
# not the loot: the inn, late
f7=r.say('f7',gap=.9)
IX,IY=-9460.2,19.6
pals=[PI(IX-1.4,IY+1.3,-5,z=57.5),g('Tomas',IX+1.1,IY-.8,150,z=57.5),g('Wren',IX+1.0,IY+.9,220,z=57.5),g('Haldric',IX+.4,IY+2.5,260,z=57.5,take=ON)]
r.cut(f7-.2,[key(0,look=[IX,IY+.9,58.2],distance=5.4,angle=184,height=2.2,fov=56),key(3.4,look=[IX,IY+.9,58.1],distance=4.8,angle=176,height=2.,fov=56)],guest=pals,act=[dict(who=n,at=-3,stand=1) for n in('Pippa2','Tomas2','Wren2','Haldric')],gaze=[look('Pippa2','Tomas2'),look('Tomas2','Haldric'),look('Haldric','Pippa2'),look('Wren2','Tomas2',.9)],mark='gold',minute=1300)
# one more time: alone by the lake, and then not
f8=r.say('f8',gap=.0); LX,LY=-9400,-166
al=PI(LX,LY,190)
r.cut(f8-.5,[key(0,around='Pippa2',look=[0,.4,1.],distance=5.2,angle=20,height=1.1,fov=48),key(6.,around='Pippa2',look=[0,.8,1.1],distance=6.8,angle=14,height=1.7,fov=50)],guest=[al],act=[dict(who='Pippa2',at=-3,stand=1)],minute=1385,mark='gold',exposure=1.4,light=[dict(around='Pippa2',place=[2.4,1.,2.8],color=[.5,.75,1.2],range=10.)])
on=r.t+.55; props.chat([('[Tomas] has come online.',props.SYSTEM)],'props/f_on.png',rows=1,size=58); r.add('picture',at=on,until=on+3.4,file=P+'f_on.png',x=.5,y=.3,width=.9); r.snd(on,'props/snd/f_join.wav',2)
tm=dict(run('Tomas2',(-.2,LX+11,LY+2.5),(2.0,LX+1.3,LY+1.2),(2.1,LX+1.3,LY+1.2,0,240.),(9.,LX+1.3,LY+1.2,0,240.)))
r.cut(on+.75,[key(0,around='Pippa2',look=[.4,.5,1.2],distance=5.2,angle=196,height=.25,fov=46),key(3.8,around='Pippa2',look=[.4,.5,1.3],distance=4.,angle=204,height=.3,fov=46)],guest=[al,g('Tomas',LX+11,LY+2.5,200)],path=[tm],act=[dict(who='Pippa2',at=.55,stand=0),em('Pippa2',2.3,3),em('Tomas2',2.6,3)],gaze=[look('Pippa2','Tomas2',.5),look('Tomas2','Pippa2')],minute=1385,mark='gold',exposure=1.5,light=[dict(around='Pippa2',place=[-2.,.6,2.6],color=[.55,.8,1.3],range=11.)],**SOFT)
r.end=on+4.6
r.snd(0,'props/snd/f_birds.wav',-16,seconds=f6-.2,fade_out=.4); r.snd(f7-.3,'props/snd/f_night.wav',-16,seconds=r.end-f7+.3,fade_out=.6)
r.snd(0,'props/snd/f_elwynn.mp3',-9,seconds=f5-.7,fade_in=.2,fade_out=.8,under=True); r.snd(f5-.6,'props/snd/f_sw.mp3',-7,seconds=f7-f5+.4,fade_in=.05,fade_out=.6,under=True); r.snd(f7-.2,'props/snd/f_elwynn.mp3',-12,**{'from':40.},seconds=r.end-f7+.2,fade_in=.5,fade_out=1.2,under=True)
r.write()
