import sys; sys.path.insert(0,'.')
from reel import *; import props
r=Reel('lore',gamma=1.15,grade='vignette=PI/5')
TH='../takes/throne.take'; LA='../takes/lair.take'; ON='../takes/ony.take'; ONY=S+'/takes/ony.take'
r.every.update(take=TH,mark='throne',**{'from':3.},aperture=.012,shake=.25)
LK='Lady Katrana Prestor'
for n,p in dict(a=r'Sound\Music\CityMusic\Stormwind\stormwind07-zone.mp3',b=r'Sound\Music\Musical Moments\mystery\mystery04-zone.mp3',c=r'Sound\Music\Musical Moments\battle\battle02.mp3',d=r'Sound\Music\CityMusic\Stormwind\Stormwind_intro-moment.mp3',e=r'Sound\Music\Musical Moments\spooky\spooky01-moment.mp3').items(): props.sound(f'lore_{n}.mp3',p)
for n,p in dict(roar=r'Sound\Creature\Onyxia\OnyxiaAggro.wav',boom=r'Sound\Spells\InfernalImpactBase.wav').items(): props.sound(n+'.wav',p)
al=lambda n,x,y,yaw=0: dict(who=n,take=ONY,place=[x,y,121.0],yaw=yaw)
# 1 they run past her
n1=r.say('n1',at=.35,gap=.35)
def pas(n,t0,dy): # through the hall and past the throne, from the west door
    return dict(who=n,how='run',key=[dict(at=t0,place=[-8456+dy,347.+dy,121.2]),dict(at=t0+1.7,place=[-8445.5+dy*.6,335.8+dy*.6,122.4]),dict(at=t0+3.,place=[-8443.4+dy,326.5,122.4]),dict(at=t0+4.6,place=[-8447.,316.+dy,121.2])])
r.cut(0,[key(0,look=[-8439,330.6,124.2],distance=15,angle=134,height=1.4,fov=52),key(3.4,around=LK,look=[-.4,.2,1.45],distance=4.6,angle=128,height=.2,fov=44)],
 guest=[al('Haldric',-8461,341),al('Cinderella',-8463,342),al('Hawkeyes',-8466,344)],path=[pas('Haldric',-1.2,0),pas('Cinderella',-.5,1.2),pas('Hawkeyes',.2,-.8)],aperture=0.)
n2=r.say('n2',gap=.35)
r.cut(n2-.15,[key(0,around=LK,look=[0,0,1.62],distance=2.6,angle=122,fov=38,height=-.1),key(3.4,around=LK,look=[0,0,1.72],distance=1.25,angle=138,fov=36,height=0.)],aperture=.02)
r.add('title',at=n2+.1,until=n2+3.1,text='LADY KATRANA PRESTOR',size=78.,y=.16,colour='FFD100'); r.add('title',at=n2+1.4,until=n2+3.1,text='Royal advisor',size=48.,y=.2)
s2=r.word('n2',5,n2)-.1
r.cut(s2,[key(0,look=[-8439.,330.4,123.9],distance=4.2,angle=170,height=-.6,fov=46),key(3.4,look=[-8439.,330.6,123.9],distance=4.,angle=130,height=-.3,fov=46)],aperture=0.)
n3=r.say('n3',gap=.3)
r.cut(n3-.15,[key(0,around='Anduin Wrynn',look=[0,0,1.6],distance=5.5,angle=134,height=1.6,fov=44),key(3.9,around='Anduin Wrynn',look=[0,0,1.1],distance=1.7,angle=134,height=.0,fov=38)],aperture=.02)
n4=r.say('n4',gap=.45)
r.cut(n4-.15,[key(0,around='Anduin Wrynn',look=[.7,.0,1.4],distance=2.6,angle=196,height=.5,fov=40),key(2.8,around=LK,look=[-.3,0,1.6],distance=2.1,angle=196,height=-.35,fov=36)],gaze=[look(LK,'Anduin Wrynn',.2,tilt=-25.)],aperture=.03)
n5=r.say('n5',gap=.4)
def df(n,m,x,y): return dict(who=n,model=m,place=[x,y,0],yaw=8,ground=True)
walk=lambda n,x,y: run(n,(-.5,x,y),(6.,x+14.,y+1.6))
G=[('D1',2342,-10624,1057),('D2',2338,-10626.5,1059.3),('D3',2340,-10626.,1054.9),('D4',2343,-10629,1056.6)]
r.cut(n5-.2,[key(0,around='D1',look=[-1.,0,1.3],distance=10.5,angle=6,height=2.4,fov=46),key(5.6,around='D1',look=[-.5,0,1.3],distance=6.2,angle=0,height=1.5,fov=46)],guest=[df(*g) for g in G],path=[walk(n,x,y) for n,m,x,y in G],minute=1165,aperture=.01)
n6=r.say('n6',gap=.2)
w=dict(who='Windsor',model=9052,place=[-8462,353,121.],yaw=-46)
wp=dict(who='Windsor',how='run',key=[dict(at=-1.,place=[-8461.5,352.,121.2]),dict(at=3.4,place=[-8452.,342.4,121.2])])
r.cut(n6-.2,[key(0,around='Windsor',look=[.3,-.3,1.5],distance=4.6,angle=-52,height=-.7,fov=46),key(3.2,around='Windsor',look=[.2,-.2,1.6],distance=3.4,angle=-40,height=-.5,fov=46)],guest=[w],path=[wp],aperture=.015)
r.add('title',at=n6+.6,until=n6+2.9,text='MARSHAL WINDSOR',size=78.,y=.16,colour='FFD100')
s6=r.word('n6',11,n6)-.15   # said her real name
r.cut(s6,[key(0,around=LK,look=[0,0,1.72],distance=1.5,angle=136,fov=34,height=0.),key(1.9,around=LK,look=[.02,0,1.75],distance=.62,angle=138,fov=28,height=0.)],aperture=.01)
n7=r.say('n7',at=r.t+.35,gap=.9,gain=2.)
r.cut(n7,[key(0,around='Onyxia',look=[-9.3,-1.2,3.],distance=9.5,angle=205,height=-.7,fov=30),key(1.9,around='Onyxia',look=[-8.4,-1.2,3.4],distance=17,angle=205,height=-1.9,fov=46)],take=LA,mark='lair',flash=True,aperture=0.,shake=1.2)
r.add('title',at=n7,until=n7+1.7,text='ONYXIA',size=210.,y=.17,colour='FF3020')
n8=r.say('n8',gap=.4)
r.cut(n8-.1,[key(0,around='Onyxia',look=[-3,0,5],distance=36,angle=230,height=-1.5,fov=50),key(4.4,around='Onyxia',look=[-3,0,6],distance=27,angle=170,height=-3.,fov=52)],take=LA,mark='lair',**{'from':6.},aperture=0.)
s8=r.word('n8',8,n8)-.12  # She had been ruling you all along
ony=dict(who='Ony',model=8570,place=[-8426.5,317.5,120.6],yaw=134)
r.cut(s8,[key(0,look=[-8439,330.5,123.6],distance=6.5,angle=134,height=-.9,fov=50),key(3.4,look=[-8437,328.5,127.6],distance=15,angle=134,height=-3.2,fov=58)],guest=[ony],exposure=.75,aperture=0.,light=[dict(place=[-8430,322,128],color=[2.4,.7,.2],range=16,flicker=.3)])
n9=r.say('n9',gap=.1)
r.cut(n9-.15,[key(0,look=[-72,-214,-81.5],distance=20,angle=12,height=1.6,fov=55),key(2.6,look=[-70,-214,-81.5],distance=13,angle=4,height=.3,fov=55)],take=ON,mark='cheer',**{'from':1.},aperture=0.)
b=r.t
r.cut(b,[key(0,around='Onyxia',look=[-6,0,4],distance=34,angle=215,height=7,fov=55),key(1.3,around='Onyxia',look=[-6,0,4],distance=30,angle=205,height=5,fov=55)],take=ON,mark='pull',**{'from':6.},aperture=0.,flash=True,shake=.8)
r.cut(b+1.2,[key(0,around='Onyxia',look=[0,0,5],distance=46,angle=180,height=14,fov=55),key(1.4,around='Onyxia',look=[0,0,5],distance=40,angle=172,height=11,fov=55)],take=ON,mark='pull',**{'from':14.},aperture=0.,shake=.8)
r.cut(b+2.4,[key(0,around='Onyxia',look=[0,0,4],distance=38,angle=95,height=12,fov=58),key(1.4,around='Onyxia',look=[0,0,4],distance=33,angle=104,height=9,fov=58)],take=ON,mark='pull',**{'from':30.},aperture=0.,shake=1.)
n10=r.say('n10',at=b+3.75,gap=0.)
r.cut(n10-.2,[key(0,look=[-8971.2,554.1,104],distance=33,angle=42,height=-4,fov=50),key(4.,look=[-8971.2,554.1,108.5],distance=20,angle=56,height=-5,fov=52),key(6.6,look=[-8971.2,554.1,108.5],distance=17,angle=62,height=-5.4,fov=52)],mark='gate',**{'from':8.},minute=1110,aperture=0.,shake=.15)
r.end=r.t+2.3
r.add('title',at=r.t+.35,until=r.end,text='WHO IS NEXT?',size=110.,y=.72,colour='FFD100')
r.snd(0,'props/snd/lore_a.mp3',-13,seconds=n5-.3,fade_in=.3,fade_out=.8,under=True); r.snd(n5-.3,'props/snd/lore_b.mp3',-9,seconds=n7-n5+.2,fade_in=.6,fade_out=.1,under=True)
r.snd(n7-.05,'props/snd/boom.wav',-3); r.snd(n7+.1,'props/snd/roar.wav',-2) if os.path.exists('props/snd/roar.wav') else None
r.snd(n7,'props/snd/lore_e.mp3',-10,seconds=n9-n7,fade_in=.1,fade_out=.3,under=True); r.snd(n9-.2,'props/snd/lore_c.mp3',-8,seconds=n10-n9,fade_out=.5,under=True); r.snd(n10-.3,'props/snd/lore_d.mp3',-11,seconds=r.end-n10+.3,fade_in=.3,fade_out=1.,under=True)
r.write()
