import sys; sys.path.insert(0,'.')
from reel import *; import props
TH=dict(take='../takes/throne.take',mark='gate'); ZO=dict(take='../takes/zoo.take',mark='zoo')
r=Reel('hidden',{},gamma=1.05,grade='vignette=PI/5')
r.every.update(aperture=0.,quiet=True,shake=.12,**{'from':2.},hide=['Pippa'])
for n,p in {'h_a.mp3':r'Sound\Music\Musical Moments\mystery\mystery02-zone.mp3','spook.mp3':r'Sound\Music\Musical Moments\spooky\spooky01-moment.mp3','under.wav':r'Sound\Ambience\WMOAmbience\SubwayUnderwater.wav','snow.wav':r'Sound\Ambience\Weather\SnowLight.wav'}.items():
    try: props.sound(n,p)
    except Exception as e: print('no',p,e)
def P(x,y,yaw=0,z=0): return host('Pippa2',x,y,yaw,z=z,ground=z==0,floor=z!=0,take='../takes/young.take',**{'is':'Pippa'})
def spot(x,y,z,d,a,h,f): return dict(look=[x,y,z],distance=d,angle=a,height=h,fov=f)
def pip(lk,d,a,h,f): return dict(around='Pippa2',look=lk,distance=d,angle=a,height=h,fov=f)
def name(at,until,n,t,c='FFFFFF'): r.add('title',at=at,until=until,text=n,size=230.,y=.075,colour='FFD100'); r.add('title',at=at+.35,until=until,text=t,size=84.,y=.2,colour=c)
R=(-11223,-1536); DK=dict(exposure=2.4,minute=720)
# the hook: a glimpse of each
h0=r.say('h0',at=.15,gap=.35); q=r.t/4
r.cut(0,push(q,spot(*R,-15,30,0,0,60),spot(*R,-15,27,6,0,60)),**TH,**DK)
r.cut(q,push(q,spot(5462,-3512,1690,260,180,50,60),dict(distance=240)),**ZO,minute=720)
r.cut(2*q,push(q,spot(-4763,-1706,505.5,17,170,4,55),dict(distance=14)),**TH,minute=720)
r.cut(3*q,push(q,pip([0,0,1.2],13,135,5,55),dict(distance=11)),**ZO,guest=[P(16228,16403,180,-62)],minute=720)
r.add('title',at=.1,until=r.t-.1,text='NEVER MEANT',size=140.,y=.1,colour='FFD100'); r.add('title',at=.5,until=r.t-.1,text='TO BE SEEN',size=140.,y=.175,colour='FFD100')
# 5
S5=r.t; a=r.say('h1'); m=r.word('h1',5,a); T=r.t
r.cut(a-.15,push(m-a+.2,spot(-4763,-1706,504.5,34,172,5,55),dict(distance=20,height=3.5)),**TH,minute=700)
r.cut(m,push(T-m,pip([0,0,2.2],8,250,1.2,55),pip([0,0,2.4],9.5,266,1.6,55)),**TH,guest=[P(-4780,-1716,90)],minute=700,gaze=[look('Pippa2',turn=-30.),look('Pippa2',at=1.4,turn=35.)])
name(a,T-.1,'5','IRONFORGE AIRFIELD')
# 4
a=r.say('h2'); m=r.word('h2',7,a); T=r.t
r.cut(a-.15,push(m-a+.1,spot(-4590,-831,641.6,27,4,5.5,60),dict(distance=19,height=3.5)),**TH,minute=1080)
r.cut(m-.05,push(T-m,spot(-4590,-830.2,640.,12.5,185,1.,55),dict(distance=10.5,angle=178)),**TH,guest=[P(-4593.6,-828.9,-15)],minute=1080,gaze=[look('Pippa2',turn=-40.),look('Pippa2',at=1.6,turn=40.)],exposure=1.25)
name(a,T-.1,'4','THE TROLL DRUMS')
# 3
S3=r.t; a=r.say('h3'); m=r.word('h3',3,a); n=r.word('h3',9,a); T=r.t+.2; r.t=T
r.cut(a-.15,push(m-a+.1,spot(5475,-3650,1604,30,200,6,60),dict(distance=36,height=9)),**ZO,minute=660)
r.cut(m-.05,push(n-m,spot(5462,-3512,1625,170,180,0,60),spot(5462,-3512,1730,250,190,20,60)),**ZO,minute=660)
r.cut(n-.05,push(T-n,spot(5480,-3731.8,1594.6,9,165,1.6,55),dict(distance=6.6,height=1.2)),**ZO,guest=[P(5477.4,-3730.2,-10)],minute=660,act=[em('Pippa2',.7,6)])
name(a,T-.1,'3','MOUNT HYJAL')
# 2
a=r.say('h4'); T4=r.t; b=r.say('h5',gap=.5); T=r.t; k=a+(T4-a)*.55
r.cut(a-.15,push(T4-a+.1,spot(-11082,-1835,72,34,240,7,60),dict(distance=22,height=4)),**TH,exposure=1.4,minute=1140)
u=(T-T4)/2
r.cut(T4,push(u,spot(*R,-12,32,8,0,62),spot(*R,-20,22,20,2,62)),**TH,**DK)
r.cut(T4+u,push(u,spot(-11236,-1536,-9,13,40,-1.5,58),spot(-11236,-1536,-9,9,58,-1.5,58)),**TH,**DK)
name(a,T4-.1,'2','THE CRYPT OF KARAZHAN'); w=r.word('h5',8,b); r.add('title',at=w,until=T-.1,text='upsidedownhell',size=120.,y=.14,colour='60FFB0')
# 1
TU=T; a=r.say('h6'); T6=r.t; m=r.word('h6',7,a); b=r.say('h7',gap=.35); T7=r.t; c=r.say('h8',gap=.2)
r.cut(a-.15,push(m-a+.1,spot(16205,16232,12,125,222,18,60),spot(16205,16232,11,72,250,10,60)),**ZO,minute=720)
r.cut(m,push(T6-m,spot(16203,16212,2.5,34,236,4.5,55),dict(distance=28)),**ZO,minute=720)
w=r.word('h7',3,b)
r.cut(b-.12,push(w-b,spot(16317,16249,24.6,9.5,178,2.2,60),dict(distance=7.5)),**ZO,minute=720)
r.cut(w-.05,push(T7-w,pip([0,0,.6],17,135,7,55),pip([0,0,.8],14,150,5.5,55)),**ZO,guest=[P(16228,16403,180,-62)],minute=720)
r.end=r.t+1.7
r.cut(c-.12,push(r.end-c,pip([0,0,1.2],5.5,180,1.,50),dict(distance=2.6,look=[0,0,1.6],height=.2)),**ZO,guest=[P(16228,16403,180,-62)],gaze=[look('Pippa2',turn=50.),look('Pippa2',at=1.,turn=-50.),look('Pippa2',at=2.2)],minute=720)
name(a,T6-.1,'1','GM ISLAND'); r.add('title',at=c+1.9,until=r.end,text='WHAT DID YOU DO?',size=110.,y=.13,colour='FF5040')
r.snd(0,'props/snd/h_a.mp3',-10,seconds=r.end,fade_in=.1,fade_out=1.,under=True)
r.snd(S5,'props/snd/snow.wav',-14,seconds=S3-S5,fade_in=.2,fade_out=.4); r.snd(T4,'props/snd/under.wav',-6,seconds=TU-T4,fade_in=.1,fade_out=.3)
r.write()
