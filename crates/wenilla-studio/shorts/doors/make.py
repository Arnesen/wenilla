import sys; sys.path.insert(0,'.')
from kit import *
r=Reel('doors',{},gamma=1.06,grade='vignette=PI/5')
r.every.update(aperture=0.,quiet=True,shake=.12,**{'from':2.},hide=['Pippa','Lens'])
snds(d_a__mp3=r'Sound\Music\Musical Moments\mystery\mystery05-zone.mp3',d_b__mp3=r'Sound\Music\Musical Moments\haunted\haunted01.mp3',d_c__mp3=r'Sound\Music\Musical Moments\magic\magic01-zone1.mp3',lock__wav=r'Sound\Doodad\DoorPortcullisClose.wav',open__wav=r'Sound\Interface\iQuestComplete.wav')
def T(a,b,t,s=120.,y=.09,c='FFD100'): r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
DOME=(274,369); DR=(-4839,-1055,502.5)
# hook
a=r.say('d0',at=.2,gap=.35)
q=r.t/2
r.cut(0,push(q+.1,spot(*DOME,95,430,200,30,55),dict(distance=340)),**TH,minute=720)
r.cut(q,push(r.t-q,at('Pippa2',4.2,48,.6,55),dict(distance=2.6)),**TH,guest=[pip(DR[0],DR[1],220,DR[2])],act=[em('Pippa2',.4,6)],exposure=1.9)
T(.1,r.t-.1,'THE DOORS',170.,.08); T(.5,r.t-.1,'THAT NEVER OPENED',94.,.165,'FFFFFF')
r.add('title',at=.6,until=r.t+3.5,text='Filmed in the original 2006 world',size=40.,y=.93,colour='CFCFCF')
# 1 Dalaran
s=r.t; a=r.say('d1',gap=.35); w=r.word('d1',8,a); w2=r.word('d1',11,a); T_=r.t
r.cut(a-.15,push(w2-a+.1,spot(*DOME,85,360,205,25,55),dict(angle=188,distance=320)),**TH,minute=760)
r.cut(w2-.05,push(T_-w2,at('Pippa2',9,205,1.6,58,(0,0,3.)),dict(distance=6.5,angle=215)),**TH,guest=[pip(85,330,12)],minute=760,gaze=[look('Pippa2',tilt=35.)])
T(a,T_-.1,'DALARAN')
# 2 Old Ironforge
a=r.say('d2',gap=.35); w=r.word('d2',2,a); T_=r.t
r.cut(a-.15,push(w-a+.15,spot(-4866,-1022,508,15,318,1.5,58),dict(distance=12)),**TH,exposure=3.5)
r.cut(w,push(T_-w,at('Pippa2',6.,40,1.,58),dict(distance=3.2,height=.5)),**TH,guest=[pip(DR[0],DR[1],220,DR[2])],act=[em('Pippa2',.8,5)],exposure=1.9)
T(a,T_-.1,'OLD IRONFORGE')
# 3 Alcaz
a=r.say('d3',gap=.35); w=r.word('d3',9,a); T_=r.t
r.cut(a-.15,push(w-a+.15,spot(-2776,-4913,88,230,62,-22,52),dict(distance=170,angle=56)),**ZO,minute=700)
r.cut(w,push(T_-w,spot(-2671,-5040,29,17,4,3,58),dict(distance=11,height=1.5)),**ZO,minute=1130,exposure=1.3)
T(a,T_-.1,'ALCAZ ISLAND')
# 4 Hyjal
a=r.say('d4',gap=.45); w=r.word('d4',7,a); T_=r.t
r.cut(a-.15,push(w-a+.15,spot(5462,-3512,1660,300,178,20,58),spot(5462,-3512,1720,250,186,40,58)),**ZO,minute=660)
r.cut(w,push(T_-w,spot(4835,-4589,870,54,40,6,55),dict(distance=42)),**ZO,minute=720,exposure=1.3)
T(a,T_-.1,'MOUNT HYJAL')
# we climbed, swam, died
S5=r.t; a=r.say('d5',gap=.5); c=r.word('d5',2,a)+.55; d=r.word('d5',4,a)+.55; e=r.word('d5',14,a); T_=r.t
r.cut(a-.15,push(c-a+.1,at('Pippa2',6,150,-.6,58),dict(distance=7.5)),**ZO,guest=[pip(5470,-3640,0)],path=[run('Pippa2',(0,5440,-3640),(2.6,5458,-3632))],minute=680)
r.cut(c-.05,push(d-c+.1,spot(-2776,-4913,70,330,60,-60,50),dict(distance=290)),**ZO,minute=700)
r.cut(d-.05,push(e-d+.1,at('Pippa2',4.2,80,3.,52,(0,0,.4)),dict(distance=5.5,height=4.2)),**ZO,guest=[pip(4826,-4600,230)],act=[dict(who='Pippa2',at=0.,stand=7)],minute=720,exposure=1.1)
r.cut(e-.05,push(T_-e,at('Pippa2',7,270,2.,62),dict(distance=5.)),**TH,guest=[pip(-4835,-1082,0,458)],exposure=2.,gaze=[look('Pippa2',turn=-40.),look('Pippa2',at=.9,turn=40.)])
# nothing there
a=r.say('d6',gap=.5); w=r.word('d6',8,a); T_=r.t
r.cut(a-.15,push(w-a+.1,at('Pippa2',5,70,1.,58),dict(distance=22,height=7)),**TH,guest=[pip(*DOME,90)],minute=720,exposure=1.5,gaze=[look('Pippa2',turn=-60.),look('Pippa2',at=1.4,turn=60.),look('Pippa2',at=2.8)])
r.cut(w-.05,push(T_-w,at('Pippa2',7,200,1.3,60,(0,0,2.6)),dict(distance=12,height=1.8)),**ZO,guest=[pip(5470,-3600,0)],minute=1070,exposure=1.5,act=[dict(who='Pippa2',at=.1,stand=1)])
# open
S7=r.t; a=r.say('d7',gap=.7); w=r.word('d7',5,a); T_=r.t; u=(T_-a+.15)/4
V=[(spot(*DOME,95,430,150,60,55),TH,dict(minute=1080),'DALARAN'),(spot(-4845,-1045,506,17,131,1.,58),TH,dict(exposure=1.9),'OLD IRONFORGE'),(spot(-2776,-4913,86,150,40,-14,50),ZO,dict(minute=700),'ALCAZ ISLAND'),(spot(5462,-3512,1690,260,186,50,58),ZO,dict(minute=720),'MOUNT HYJAL')]
for i,(k,t,x,n) in enumerate(V):
    t0=a-.15+i*u; r.cut(t0,push(u+.05,k,dict(distance=k['distance']*.86)),**t,**x); T(t0+.05,t0+u-.02,n,104.,.09); T(t0+.18,t0+u-.02,'OPEN',190.,.16,'60FF80'); r.snd(t0+.12,'props/snd/open.wav',-10)
# end
a=r.say('d8',gap=.2); r.end=r.t+1.6
r.cut(a-.2,push(r.end-a+.2,at('Pippa2',3.4,218,.2,46,(0,0,1.4)),at('Pippa2',9,205,1.2,46,(0,0,1.8))),**TH,guest=[pip(150,420,215)],minute=780,exposure=1.35,act=[em('Pippa2',max(.1,r.t-a-.6),3)],gaze=[look('Pippa2',turn=30.),look('Pippa2',at=1.6)])
T(r.t-.2,r.end,'WHICH ONE DID YOU',84.,.08); T(r.t-.2,r.end,'SNEAK INTO?',120.,.13)
r.snd(0,'props/snd/d_a.mp3',-10,seconds=S7,fade_in=.1,fade_out=.8,under=True); r.snd(S7,'props/snd/d_c.mp3',-9,seconds=r.end-S7,fade_in=.2,fade_out=1.,under=True)
r.write()
