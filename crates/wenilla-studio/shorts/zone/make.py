import sys; sys.path.insert(0,'.')
from reel import *; import props
TH=('../takes/throne.take','gate'); ZO=('../takes/zoo.take','zoo')
r=Reel('zone',dict(Grosh='FFD100',Morticus='FFFFFF'),gamma=1.08,grade='vignette=PI/6')
r.every.update(aperture=0.,quiet=True,**{'from':2.})
for n,p in {'q_a.mp3':r'Sound\Music\ZoneMusic\EnchantedForest\EnchantedForest02.mp3','tick.wav':r'Sound\interface\PickUp\PickUpMetalSmall.wav','quest.wav':r'Sound\Interface\iQuestComplete.wav'}.items():
    try: props.sound(n,p)
    except Exception: print('no',p)
def g(x,y,yaw=0,z=0): return host('Grosh',x,y,yaw,z=z,ground=z==0,floor=z!=0)
def near(T,a=0,d=(4.4,3.2),h=.3,x=0): return [key(0,around='Grosh',look=[0,0,1.6],distance=d[0],angle=a,height=h,fov=46),key(T,around='Grosh',look=[0,0,1.65],distance=d[1],angle=a+x,height=h-.1,fov=46)]
def wide(T,a=0,d=(7.,13.),h=(1.4,2.6),x=14,z=3.): return [key(0,around='Grosh',look=[0,0,z],distance=d[0],angle=a-x/2,height=h[0],fov=56),key(T,around='Grosh',look=[0,0,z+.6],distance=d[1],angle=a+x/2,height=h[1],fov=56)]
R=[('q1',"UN'GORO CRATER",'EASY','60FF80',ZO,(-6230,-1130),720,20,6),('q4','WINTERSPRING','EASY','60FF80',ZO,(6725,-4610),1000,0,1),('q2','AZSHARA','MEDIUM','FFD100',ZO,(3340,-4600),1080,0,6),('q3','DEADWIND PASS','HARD','FF8040',TH,(-10440,-1950),1200,0,18)]
r.t=.25
for i,(v,name,lv,col,(tk,mk),(x,y),m,a,e) in enumerate(R):
    s=r.t; q=r.say(v,'Grosh',gap=.1); T=r.t-s
    r.cut(0 if i==0 else s-.2,near(T+.3,a),take=tk,mark=mk,minute=m,guest=[g(x,y,a)],act=[em('Grosh',.3,e)],gaze=[look('Grosh',turn=45.),look('Grosh',at=.9,turn=-40.),look('Grosh',at=1.6)])
    c=r.t; r.cut(c-.05,wide(4.,a,d=(6.,8.5) if name=='AZSHARA' else (7.,13.)),take=tk,mark=mk,minute=m,guest=[g(x,y,a)],gaze=[look('Grosh',turn=60.),look('Grosh',at=1.,turn=-60.),look('Grosh',at=2.,turn=50.),look('Grosh',at=3.)])
    r.add('title',at=0. if i==0 else s-.2,until=c+2.35,text=f'{i+1} / 5',size=90.,y=.1,colour='FFFFFF'); r.add('title',at=0. if i==0 else s-.2,until=c+2.35,text=lv,size=120.,y=.165,colour=col)
    for k in range(3): r.add('title',at=c+.05+k*.77,until=c+.05+(k+1)*.77,text=str(3-k),size=300.,y=.3,colour='FFFFFF'); r.snd(c+.05+k*.77,'props/snd/tick.wav',-2)
    r.add('title',at=c+2.4,until=c+3.75,text=name,size=130.,y=.15,colour='FFD100'); r.snd(c+2.4,'props/snd/quest.wav',-9); r.t=c+4.
s=r.t; tk,mk=ZO; G5=(16222,16252)
q=r.say('q5','Grosh',gap=.25); T=r.t-s
r.cut(s-.2,near(T+.3,0),take=tk,mark=mk,minute=720,guest=[g(*G5,0)],act=[em('Grosh',.4,11)],gaze=[look('Grosh',tilt=0.)])
c=r.t; m1=r.say('m1','Morticus',at=c+.5,gap=.4)
r.cut(c-.05,wide(5.,0,d=(8.,26.),h=(1.4,11.),x=30,z=3.4),take=tk,mark=mk,minute=720,guest=[g(*G5,0)],act=[em('Grosh',.8,10),em('Grosh',2.8,10)])
r.end=r.t+1.6
r.add('title',at=s-.2,until=r.end,text='5 / 5',size=90.,y=.1,colour='FFFFFF'); r.add('title',at=s-.2,until=r.end,text='IMPOSSIBLE',size=140.,y=.17,colour='FF3020'); r.add('title',at=r.t-.3,until=r.end,text='WHERE IS GROSH?',size=110.,y=.72,colour='FFD100')
r.snd(0,'props/snd/q_a.mp3',-11,seconds=r.end,fade_in=.2,fade_out=.8,under=True)
r.write()
