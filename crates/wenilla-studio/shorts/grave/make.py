import sys; sys.path.insert(0,'.')
from kit import *
r=Reel('grave',{},gamma=1.12,grade='eq=saturation=.9,vignette=PI/4.6')
r.every.update(aperture=0.,quiet=True,shake=.12,**{'from':2.},hide=['Pippa','Lens'])
snds(g_a__mp3=r'Sound\Music\Musical Moments\gloomy\gloomy01.mp3',g_b__mp3=r'Sound\Music\Musical Moments\spooky\spooky01-moment.mp3',g_c__mp3=r'Sound\Music\Musical Moments\angelic\angelic01.mp3',ring__wav=r'Sound\Interface\PickUp\PickUpRing.wav',draw__wav=r'Sound\Interface\UnsheathMetal.wav',tada__wav=r'Sound\Interface\iQuestComplete.wav',ghost__wav=r'Sound\Creature\Ghost\GhostAggroA.wav')
def T(a,b,t,s=120.,y=.09,c='FFD100'): r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
C5=S+'/takes/cast5.take'; N=dict(minute=1290,exposure=1.7); NG={**RA,**N}; ND={**DK,**N}
MO=lambda x,y,yw,z=0,n='Mo': guest(n,x,y,yw,z,C2,'Lord Grayson Shadowbreaker')
GR=(-10240.1,354.7,50.9); BL=[dict(place=[GR[0]+1.2,GR[1]+1.,GR[2]+1.6],color=[.7,1.2,2.6],range=8.)]
cool=lambda who,k=1.: [dict(around=who,place=[1.5,1.5,2.6],color=[.9*k,1.3*k,2.2*k],range=8.)]
# hook
r.t=.2; a=r.say('g0',gap=.5)
r.cut(0,push(r.t+.05,spot(*GR,9,168,2.6,50),dict(distance=3.6,height=1.1)),light=BL,**NG)
T(.1,r.t-.1,'THE GRAVE',150.,.08); T(.5,r.t-.1,'IN DUSKWOOD',120.,.155,'FFFFFF')
# the family, in the sun
FX,FY=-9010,-70; Lk=dict(minute=760,exposure=1.15)
PF=lambda f,q: (FX-.85*f+.53*q,FY-.53*f-.85*q)
FAM=[guest('Lys',*PF(.1,1.05),214,is_='Suzanne'),guest('Son',*PF(.5,-.95),208,is_='William'),guest('Da1',*PF(1.3,.5),214,is_='Donna'),guest('Da2',*PF(1.4,-.35),210,is_='Stormwind Orphan')]
S1=r.t; a=r.say('g1',gap=.45); w=r.word('g1',6,a); l=r.word('g1',14,a)
r.cut(a-.15,push(w-a+.2,at('Mo',3.6,206,.0,48),dict(distance=2.9)),guest=[MO(FX,FY,212)],act=[em('Mo',.5,66)],**{**TH,**Lk})
r.cut(w+.05,push(l-w,at('Mo',8.4,212,.4,50,(-.5,-.3,1.35)),dict(distance=7.2)),guest=[MO(FX,FY,212)]+FAM,act=[em('Lys',.4,3),em('Son',.6,4),em('Da1',.9,3)],**{**TH,**Lk})
r.cut(l-.0,push(r.t-l,at('Lys',7.,34,1.2,54,(-1.6,.6,1.2)),dict(distance=8.)),guest=[MO(FX-4,FY-1.5,212)]+[dict(f) for f in FAM],path=[run('Mo',(0,FX-5,FY-2.2),(3.2,FX-19,FY-11.))],act=[em('Son',.3,3),em('Lys',.6,3)],**{**TH,**Lk})
T(w+.1,l-.05,'4 PEOPLE',130.,.09,'FFFFFF')
# home
a=r.say('g2',gap=.45); w=r.word('g2',6,a); w2=r.word('g2',10,a)
r.cut(a-.15,push(w-a+.1,at('Mo',5.5,215,.8,56,(0,0,2.2)),dict(distance=7.5)),guest=[MO(-10742,331,35)],path=[run('Mo',(-1,-10750,325.4),(3.4,-10733,337.3))],light=cool('Mo'),**NG)
r.cut(w-.05,push(w2-w+.05,at('Mo',4.,32,.1,50,(0,0,1.8)),dict(distance=3.2)),guest=[MO(-10738,334,35)],gaze=[look('Mo',turn=-40.),look('Mo',at=.9,turn=35.)],light=cool('Mo'),**NG)
r.cut(w2-.05,push(r.t-w2,spot(-10704,358,47,38,215,-1,58),dict(distance=31)),**NG)
# three stones
PL=(-10328.5,193.3); S3=r.t
a=r.say('g3',gap=.55); w=r.word('g3',4,a); w2=r.word('g3',9,a)
r.cut(a-.15,push(w-a+.1,at('Mo',3.,20,.2,48),dict(distance=2.5)),guest=[MO(PL[0]-3.6,PL[1],0)],gaze=[look('Mo',tilt=0.),look('Mo',at=.7,tilt=-25.)],light=cool('Mo'),**NG)
r.cut(w-.05,push(w2-w+.05,spot(PL[0],PL[1],35.6,8.,180,1.4,54),dict(distance=6.4)),guest=[MO(PL[0]-3.6,PL[1]+.2,0)],light=cool('Mo'),**NG)
r.cut(w2-.05,push(r.t-w2,at('Mo',4.4,184,1.2,50,(1.,0,.9)),dict(distance=3.4)),guest=[MO(PL[0]-3.,PL[1],0)],act=[dict(who='Mo',at=.1,stand=8)],light=cool('Mo'),**NG)
T(w,r.t-.1,'3 GRAVES',130.,.09,'FFFFFF')
# he broke
a=r.say('g4',gap=.5); w=r.word('g4',2,a); w2=r.word('g4',6,a); w3=r.word('g4',12,a)
FI=(-10397,239)
MEN=[guest('A1',FI[0]+2.2,FI[1]+1.6,215,0,C5,'Perrin'),guest('A2',FI[0]+2.6,FI[1]-.6,170,0,C5,'Morgan'),guest('A3',FI[0]+.9,FI[1]+2.7,250,is_='Stormwind City Guard')]
MF=MO(*FI,40)
r.cut(a-.1,push(w-a+.1,at("Mo's head",1.9,30,-.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[MF],light=cool('Mo'),**NG)
r.cut(w-.05,push(w2-w+.05,at('Mo',4.2,30,-.2,50),dict(distance=3.6)),guest=[MF],act=[dict(who='Mo',at=.1,strike='A1')],light=cool('Mo'),**NG); r.snd(w,'props/snd/draw.wav',-3)
r.cut(w2-.05,push(w3-w2+.05,at('Mo',7.4,320,.8,52,(1.,.8,1.4)),dict(distance=6.2)),guest=[MF]+MEN,act=[em('A1',.1,1),em('A2',.3,5),em('A3',.2,25)]+[dict(who='Mo',at=.7+.6*i,strike=n) for i,n in enumerate(('A1','A2','A3'))],light=cool('Mo'),shake=.3,**NG)
r.cut(w3-.05,push(r.t-w3,at('Mo',7.,20,2.6,52,(.6,.6,.8)),dict(distance=9.5,height=4.5)),guest=[MF]+MEN,act=[dict(who=n,at=-3.,stand=7) for n in('A1','A2','A3')]+[dict(who='Mo',at=.3,stand=8)],light=cool('Mo'),**NG)
# buried
a=r.say('g5',gap=.5); w=r.word('g5',6,a)
r.cut(a-.15,push(w-a+.1,spot(-10270,54,42.2,8,180,2.6,52),dict(distance=6.)),light=[dict(place=[-10271.5,55,44],color=[.6,1.1,2.4],range=9.)],**NG)
ML=lambda n,x,y,yw: guest(n,x,y,yw,is_="Mor'Ladim")
r.cut(w-.05,push(r.t-w,at('Ml',5.6,186,-.2,54,(0,0,1.4)),dict(distance=4.4)),guest=[ML('Ml',-10276,54,180)],act=[dict(who='Ml',at=-3.,stand=7),dict(who='Ml',at=.35,stand=0),em('Ml',1.5,15)],light=cool('Ml',.9),**NG); r.snd(w+.3,'props/snd/ghost.wav',-3)
# mor'ladim
S6=r.t; a=r.say('g6',gap=.4); w=r.word('g6',6,a); w2=r.word('g6',8,a)
r.cut(a-.1,push(w-a+.1,at('Ml',4.4,196,-.3,50,(0,0,2.)),dict(distance=3.6)),guest=[ML('Ml',-10395,240,205)],act=[em('Ml',.5,15)],light=cool('Ml',.9),**NG)
r.cut(w-.05,push(w2-w+.05,at("Ml's head",2.2,200,-.1,44,(0,0,-.05)),dict(distance=1.6)),guest=[ML('Ml',-10395,240,205)],light=cool('Ml',.9),**NG)
YOU=guest('Me',-10410,231,215,0,C5,'Maren')
r.cut(w2-.05,push(r.t-w2,at('Me',5.,214,.4,54,(1.,.7,1.6)),dict(distance=6.2)),guest=[ML('Ml',-10403,236,215),YOU],path=[run('Me',(0,-10410,231),(1.15,-10416.6,226.4)),run('Ml',(0,-10404.6,234.8),(1.15,-10413.8,228.4))],act=[dict(who='Ml',at=1.15,strike='Me'),dict(who='Me',at=1.6,stand=7)],light=cool('Ml'),shake=.4,**NG)
T(w,r.t-.1,"MOR'LADIM",150.,.09,'FF5040')
# count again
S7=r.t; a=r.say('g7',gap=.7); w=r.word('g7',3,a); w2=r.word('g7',8,a)
r.cut(a-.15,push(w-a+.15,spot(PL[0],PL[1],35.8,9.,180,1.6,52),dict(distance=7.6)),light=[dict(place=[PL[0]-2,PL[1]+1,37],color=[.6,1.1,2.4],range=10.)],**NG)
r.cut(w-.05,push(w2-w+.05,at('Lys',7.4,212,.3,50,(-.9,.6,1.2)),dict(distance=6.4)),guest=FAM,act=[em('Lys',.2,3)],**{**TH,**Lk})
r.cut(w2-.05,push(r.t-w2,spot(PL[0],PL[1],35.6,7.4,180,1.3,52),dict(distance=5.4)),light=[dict(place=[PL[0]-2,PL[1]+1,37],color=[.6,1.1,2.4],range=10.)],**NG)
T(w,w2-.05,'4',260.,.09,'FFFFFF'); T(w2,r.t-.1,'3',260.,.09,'FF5040')
# the watcher
WA='Wat'; WG=[guest('Wat',-10577.5,-1165.2,129,28.1,C2,'Watcher Ladimore')]
a=r.say('g8',gap=.5); w=r.word('g8',3,a)
r.cut(a-.15,push(w-a+.15,at(WA,6.5,150,.6,52,(0,0,1.6)),dict(distance=5.2)),light=[dict(around=WA,place=[1.4,1.2,2.2],color=[2.6,1.7,.8],range=7.,flicker=.25)],guest=WG,hide=["Lens","Watcher Ladimore"],**ND)
r.cut(w-.05,push(r.t-w,at(WA,3.4,118,.0,46),dict(distance=2.3)),light=[dict(around=WA,place=[1.4,1.2,2.2],color=[2.6,1.7,.8],range=7.,flicker=.25)],guest=WG,hide=["Lens","Watcher Ladimore"],**ND)
T(w,r.t-.1,'WATCHER LADIMORE',96.,.09)
a=r.say('g9',gap=.6); w=r.word('g9',5,a); w2=r.word('g9',11,a)
r.cut(a-.1,push(w-a+.1,at(WA,4.2,140,.2,48,(0,0,1.5)),dict(distance=3.6)),act=[em(WA,.2,1)],light=[dict(around=WA,place=[1.4,1.2,2.2],color=[2.6,1.7,.8],range=7.,flicker=.25)],guest=WG,hide=["Lens","Watcher Ladimore"],**ND); r.snd(a+.6,'props/snd/ring.wav',0)
r.cut(w-.05,push(w2-w+.05,at('Me',4.4,200,1.4,52,(1.4,0,.9)),dict(distance=5.2)),guest=[guest('Me',GR[0]-2.2,GR[1]+.4,350,0,C5,'Maren')],act=[dict(who='Me',at=.2,stand=8)],light=BL,**NG)
r.cut(w2-.05,push(r.t-w2,at(WA+"'s head",1.8,124,.02,42,(0,0,-.05)),dict(distance=1.35)),light=[dict(around=WA,place=[1.4,1.2,2.2],color=[2.6,1.7,.8],range=7.,flicker=.25)],guest=WG,hide=["Lens","Watcher Ladimore"],**ND)
# the voice
S10=r.t; a=r.say('g10',gap=1.); w=r.word('g10',9,a)
GH=[dict(place=[GR[0]+1.5,GR[1]-.8,GR[2]+1.8],color=[1.4,2.6,5.],range=8.,flicker=.12)]
MG=guest('Mo',GR[0]+.9,GR[1]-1.35,160,0,C2,'Lord Grayson Shadowbreaker')
r.cut(a-.15,push(w-a+.1,spot(*GR,5.5,168,1.4,50),dict(distance=4.6)),light=BL,**NG)
r.cut(w-.05,push(r.t-w,spot(GR[0]+.4,GR[1]-.75,GR[2]+1.,6.,168,.6,50),spot(GR[0]+.6,GR[1]-1.05,GR[2]+1.3,3.9,165,.3,50)),guest=[MG],light=GH,gaze=[look('Mo',tilt=-10.),look('Mo',at=1.,tilt=5.)],**NG)
# the sword
a=r.say('g11',gap=.2); w=r.word('g11',6,a); r.end=r.t+2.8
r.cut(a-.1,push(w-a+.1,at('Me',5.2,186,.9,54,(1.6,-.7,1.4)),dict(distance=4.5)),guest=[MG,guest('Me',GR[0]-2.4,GR[1]+.3,350,0,C5,'Maren')],act=[em('Mo',.1,2)],light=GH,**NG)
r.add('picture',at=a+.8,until=w-.05,file='../props/grave/archeus.png',x=.5,y=.17,width=.24); r.snd(a+.8,'props/snd/tada.wav',-6); T(a+.8,w-.05,'ARCHEUS',90.,.255,'A335EE')
r.cut(w-.05,push(r.end-w+.05,spot(*GR,4.4,168,1.2,50),spot(GR[0],GR[1],GR[2]+1.5,15,168,4.5,50)),guest=[guest('Me',GR[0]-2.4,GR[1]+.3,350,0,C5,'Maren')],light=BL,**NG)
T(r.t+.1,r.end,'DID YOU EVER',96.,.08); T(r.t+.1,r.end,'READ THE QUEST?',116.,.14,'FFFFFF')
r.snd(0,'props/snd/g_a.mp3',-10,seconds=S6,fade_in=.2,fade_out=.8,under=True); r.snd(S6,'props/snd/g_b.mp3',-9,seconds=S7-S6,fade_out=.6,under=True); r.snd(S7,'props/snd/g_c.mp3',-10,seconds=r.end-S7,fade_in=1.,fade_out=1.5,under=True)
r.write()
