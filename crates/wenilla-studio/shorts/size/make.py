import sys; sys.path.insert(0,'.')
from reel import *; import props
ZO='../takes/zoo.take'; X0,Y0=-6330.,-3990.
ALL=['Rat','Mechanical Chicken','Murloc Forager','Hogger','Edwin VanCleef','Thrall','Stitches','Cairne Bloodhoof','Devilsaur','Magmadar','Molten Giant','Golemagg the Incinerator','King Mosh','Lord Kazzak','The Prophet Skeram','Onyxia','Azuregos','Ysondre','Nefarian','Ossirian the Unscarred','Buru the Gorger',"Kel'Thuzad",'Sapphiron','Ragnaros',"C'Thun"]
# name, measured yards, title, room it takes
G=2.23
LINE=[('Rat',.41,None,2.),('Murloc Forager',1.27,'Murloc',2.4),('Hogger',2.01,None,3.),('Grosh',G,None,3.),('Thrall',2.86,None,3.4),('Stitches',4.58,None,5.),('Buru the Gorger',10.48,'Buru',10.),('Molten Giant',11.45,None,11.),("Kel'Thuzad",15.74,None,14.),('King Mosh',20.86,None,16.),('Lord Kazzak',25.44,None,22.),('Onyxia',25.8,None,26.),('Nefarian',27.57,None,28.),('Sapphiron',31.3,None,32.),('Ragnaros',61.53,None,52.)]
r=Reel('size',dict(Morticus='FFFFFF',Grosh='E0B080'),gamma=1.05,grade='vignette=PI/6')
r.every.update(take=ZO,mark='zoo',**{'from':3.},minute=760,aperture=0.,hide=ALL,quiet=True,shake=.05,exposure=.95)
for n,p in {'z_a.mp3':r'Sound\Music\ZoneMusic\Desert\DayDesert01.mp3','thud.wav':r'Sound\Spells\KnockDown.wav','wind.wav':r'Sound\Ambience\ZoneAmbience\PlainsDesertDay.wav'}.items():
    try: props.sound(n,p)
    except Exception: print('no',p)
# they stand along +y, faces south; the camera south of them, north behind
P={}; y=Y0; prev=0
for n,h,t,w in LINE: y+=(prev+w)/2; P[n]=(y,h); prev=w
def st(n,**k):
    q=dict(dict(place=[X0,P[n][0],0],yaw=180,ground=True),**k); return host('Grosh',X0,P[n][0],180) if n=='Grosh' else dict(who=n+' 2',take=ZO,**{'is':n},**q)
GUESTS=[st(n) for n,*_ in LINE]
MINI=[dict(host('Grosh',X0-h*.42,P[n][0]-w*.2,180),who=f'Small{i}',**{'is':'Grosh'}) for i,(n,h,t,w) in enumerate(LINE) if h>4]
ZG=-58.8
AWAY=dict(who='Morticus',at=-3,draw=False)
mo=host('Morticus',X0-40,Y0,180); gr=host('Grosh',X0-40.3,Y0+1.6,182)
two=lambda T,a,b:[key(0,around='Morticus',look=[0,.75,1.45],distance=a,angle=183,height=.1,fov=46),key(T,around='Morticus',look=[0,.75,1.45],distance=b,angle=183,height=.1,fov=46)]
z1=r.say('z1','Morticus',at=.2,gap=.15)
r.cut(0,two(4.6,6.,4.6),guest=[mo,gr],act=[AWAY,em('Morticus',.3,6)],gaze=[look('Morticus',tilt=0.),look('Morticus','Grosh',r.t-1.1),look('Grosh')])
r.add('title',at=0.,until=r.t-.1,text='HOW BIG',size=170.,y=.11,colour='FFD100'); r.add('title',at=0.,until=r.t-.1,text='are they really?',size=84.,y=.185)
g1=r.say('g1','Grosh',gap=.3)
r.cut(g1-.1,[key(0,around='Grosh',look=[0,0,1.3],distance=4.6,angle=181,height=.1,fov=46),key(2.,around='Grosh',look=[0,0,1.3],distance=4.2,angle=181,height=.1,fov=46)],guest=[gr],gaze=[look('Grosh',tilt=0.)],act=[em('Grosh',.15,5)])
r.add('title',at=g1+.35,until=r.t-.05,text='1 GROSH',size=150.,y=.12,colour='FFD100')
# along the line, never stopping for long: a key when each fills the picture
L0=r.t; ks=[]; t=0.; T=[]
for i,(n,h,ti,w) in enumerate(LINE):
    T.append(t); d=max(3.2,h*1.75); f=dict(look=[X0,P[n][0],ZG+h*.56],distance=d,angle=180,height=h*.04+.15,fov=50); hold=.62 if h<20 else .85; ks+=[key(t,**f),key(t+hold,**{**f,'distance':d*.97})]; t+=hold+.5
END=t; ks.append(key(t+.2,**{**f,'distance':d*.95}))
B=[(n,ZG) for n,*_ in LINE]
r.cut(L0,ks,guest=GUESTS+MINI)
for i,(n,h,ti,w) in enumerate(LINE):
    a=L0+T[i]-.22 if i else L0+.05; b=L0+(T[i+1]-.27 if i+1<len(LINE) else END+.1); k=h/G
    r.add('title',at=a,until=b,text=(ti or n).upper(),size=96.,y=.1,colour='FFFFFF'); r.add('title',at=a,until=b,text=(f'{k:.1f}' if k<9.95 else f'{k:.0f}')+' GROSH',size=130.,y=.165,colour='FFD100'); r.snd(a+.1,'props/snd/thud.wav',-16+min(12,h/3))
r.t=L0+END+.45
z2=r.say('z2','Morticus',gap=.35)
back=lambda T:[key(0,around='Morticus',look=[0,.3,1.5],distance=4.2,angle=182,height=.05,fov=46),key(T,around='Morticus',look=[0,.1,1.55],distance=3.,angle=182,height=.05,fov=44)]
r.cut(z2-.2,back(2.8),guest=[mo],act=[AWAY,em('Morticus',.2,1)],gaze=[look('Morticus',tilt=0.)])
g2=r.say('g2','Grosh',gap=.5,gain=4.)
big=host('Grosh',X0+30,P['Ragnaros'][0]-30,180,scale=62.)
r.cut(g2-.15,[key(0,look=[X0-60,P['Ragnaros'][0]-32,ZG+4],distance=60,angle=180,height=1.5,fov=54),key(.9,look=[X0,P['Ragnaros'][0]-32,ZG+66],distance=190,angle=180,height=-50,fov=54),key(2.4,look=[X0,P['Ragnaros'][0]-32,ZG+68],distance=200,angle=180,height=-52,fov=54)],guest=[g for g in GUESTS if g['who']!='Grosh']+[big],act=[em('Grosh',.5,15)],gaze=[look('Grosh',tilt=0.)],shake=1.4)
z3=r.say('z3','Morticus',gap=.2)
r.cut(z3-.15,[key(0,around="Morticus's head",look=[0,0,-.05],distance=1.7,angle=182,height=.05,fov=42),key(3.,around="Morticus's head",look=[0,0,0],distance=1.4,angle=182,height=.05,fov=42)],guest=[mo],act=[AWAY],gaze=[look('Morticus',tilt=0.)],aperture=.015)
r.end=r.t+1.6; r.add('title',at=z3+.35,until=r.end,text="GROSH'S EGO",size=130.,y=.11,colour='FFD100'); r.add('title',at=z3+.7,until=r.end,text='62 GROSH',size=100.,y=.18)
r.snd(0,'props/snd/z_a.mp3',-11,seconds=r.end,fade_in=.2,fade_out=.8,under=True); r.snd(0,'props/snd/wind.wav',-20,seconds=r.end); r.snd(g2-.1,'props/snd/boom.wav',0)
r.write()
