import sys; sys.path.insert(0,'.')
from kit import *
r=Reel('names',{},gamma=1.08,grade='vignette=PI/6')
r.every.update(aperture=.004,quiet=True,shake=.12,**{'from':2.},hide=['Pippa','Lens'])
snds(n_a__mp3=r'Sound\Music\ZoneMusic\TavernAlliance\TavernAlliance02.mp3',tada__wav=r'Sound\Interface\iQuestComplete.wav',open__wav=r'Sound\Interface\iQuestActivate.wav',zip__wav=r'Sound\Interface\PickUp\PickUpParchment_Paper.wav')
def T(a,b,t,s=120.,y=.09,c='FFD100'): r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
def fly(tag,t0,go,until,n=20,sec=.9,end=None):
    f=lambda k:f'../props/names/{tag}{k}.png'
    r.add('picture',at=t0,until=go,file=f('00'),x=.5,y=.165,width=.94); r.snd(go,'props/snd/zip.wav',-3)
    for k in range(1,n+1): r.add('picture',at=go+(k-1)*sec/n,until=go+k*sec/n if k<n else (end or until),file=f(f'{k:02}'),x=.5,y=.165,width=.94)
    r.snd(go+sec,'props/snd/tada.wav',-8)
H='Hemet Nesingwary'; A='Ajeck Rouack'; LI='Linken'; LA='Lar'; MU='Muigin'
CAM={H:(CA,18),A:(CA,292),LI:({**RE,'exposure':1.55},214),LA:({**RE,'exposure':1.5},262),MU:({**RE,'exposure':1.5},274)}
PAIR=[guest('Lar',-6206.1,-1056.3,272,-197.7,C2,'Larion')]
def shot(a,t,who,d,to,h=.1,da=0,e=None,lk=(0,0,1.45),**k):
    tk,ang=CAM[who]; r.cut(a,push(t,at(who,d,ang+da,h,46,lk),dict(distance=to)),act=[em(who,.15,e)] if e else [],minute=720,**({'guest':PAIR} if who in(LA,MU) else {}),**{**tk,**k})
S1=(0,0,1.15)
# hook
r.t=.2; a=r.say('n0',gap=.35); u=(r.t+.05)/4
for i,(w,l,d) in enumerate(((H,S1,2.9),(MU,(-.85,0,1.35),6.6),(LI,(0,0,.95),2.4),(A,None,3.))): shot(i*u-(.03 if i else 0),u+.05,w,d,d*.86,lk=l or (0,0,1.6)); r.snd(i*u,'props/snd/zip.wav',-7)
T(.1,r.t-.1,'YOU HAVE READ THESE',92.,.08); T(.3,r.t-.1,'NAMES 100 TIMES',110.,.14,'FFFFFF')
# Hemet
a=r.say('n1',gap=.4); w=r.word('n1',5,a); G1=r.t-.45
shot(a-.15,w-a+.15,H,5.5,4.3,h=.4,lk=S1,e=1); E1=r.t+2.1
shot(w-.05,G1-w+.3,H,3.1,2.7,lk=S1,da=14)
b=r.say('n2',gap=.75,at=G1+1.); r.t=max(r.t,b+2.)
shot(G1+.25,r.t-G1-.25,H,2.7,2.1,lk=(0,0,1.2),da=-10); fly('hem',a,G1,r.t-.1)
# Ajeck
a=r.say('n3',gap=.25); w=r.word('n3',6,a)
shot(a-.12,w-a+.1,A,8.,6.,h=.9,da=20); G2=r.t; b=r.say('n4',gap=.8,at=G2+.95)
shot(w-.05,r.t-w+.05,A,3.4,2.4,lk=(0,0,1.6)); fly('aje',w,G2,r.t-.1)
# the crater
a=r.say('n5',gap=.2); w=r.word('n5',2,a); m=r.word('n5',7,a); l=r.word('n5',9,a); G3=r.word('n5',10,a)+.45
r.cut(a-.15,push(w-a+.25,spot(-6175,-1110,-190,106,40,45,60),dict(distance=100)),minute=720,**RE); T(a,w,"UN'GORO CRATER",120.,.09)
LASH=[guest('P1',-6206.6,-1060.2,75,-197.7,C2,'Bloodpetal Lasher',scale=.55),guest('P2',-6204.2,-1060.,95,-197.7,C2,'Bloodpetal Lasher',scale=.55)]+PAIR
r.cut(w+.1,push(m-w,at(MU,9.4,281,1.5,52,(-1.,-1.6,1.2)),dict(distance=8.2)),guest=LASH,act=[dict(who=MU,at=.3,strike='P2'),dict(who='P2',at=.6,strike=MU),dict(who='P1',at=.9,strike='Lar'),dict(who='Lar',at=.8,strike='P1'),dict(who=MU,at=1.5,strike='P2')],minute=720,exposure=1.4,**RE)
shot(m-.05,l-m+.05,MU,3.2,2.8,lk=(0,0,1.6)); shot(l-.05,r.t-l+.3,LA,3.,4.6,lk=(.3,0,1.35))
b=r.say('n6',gap=.8,at=max(r.t,G3+1.)); w2=r.word('n6',2,b); fly('lui',m,G3,b,end=b+.02)
r.add('picture',at=b+.02,until=r.t-.1,file='../props/names/luiend.png',x=.5,y=.165,width=.94)
shot(b-.05,w2-b+.05,MU,2.6,2.2,lk=(0,0,1.65),e=11); shot(w2-.05,r.t-w2,LA,2.6,2.1,lk=(0,0,1.2),e=11)
# Linken
a=r.say('n7',gap=.4); w=r.word('n7',4,a); w2=r.word('n7',9,a); n=r.word('n7',len(tomllib.load(open(f'{r.d}/voice/n7.toml','rb'))['words'])-1,a)
shot(a-.15,w2-a+.1,LI,5.5,3.8,h=.5,lk=(0,0,1.),da=-20); shot(w2-.05,r.t-w2,LI,2.6,2.,lk=(0,0,1.),e=6)
T(n,r.t-.05,'LINKEN',150.,.09,'60FF80')
a=r.say('n8',gap=.6); w=r.word('n8',4,a)
shot(a-.1,r.t-a+.1,LI,2.2,1.6,lk=(0,0,1.05),da=12); T(w-.1,r.t-.05,"IT'S A SECRET",130.,.08); T(w-.1,r.t-.05,"TO EVERYBODY",130.,.15); r.snd(w-.1,'props/snd/open.wav',-5)
# still there
a=r.say('n9',gap=.4); u=(r.t-a+.1)/4
for i,(wh,l,d,e) in enumerate(((H,S1,3.6,3),(MU,(0,0,1.6),3.6,3),(LA,(0,0,1.25),3.4,3),(LI,(0,0,1.),3.,3))): shot(a-.1+i*u,u+.05,wh,d,d*.88,lk=l,e=e)
a=r.say('n10',gap=.2); r.end=r.t+2.4
r.cut(a-.1,push(r.end-a+.1,spot(-11624.5,-53.2,12.4,8.5,8,.8,54),dict(distance=12.5,height=1.8)),act=[em(H,.9,11),em(A,1.2,11)],minute=720,**CA)
T(r.t-.4,r.end,'HOW MANY',130.,.08); T(r.t-.4,r.end,'DID YOU KNOW?',130.,.15,'FFFFFF')
r.snd(0,'props/snd/n_a.mp3',-13,seconds=r.end,fade_in=.1,fade_out=1.,under=True)
r.write()
