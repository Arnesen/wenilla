import sys; sys.path.insert(0,'.')
from kit import *
r=Reel('mason',{},gamma=1.08,grade='vignette=PI/5')
r.every.update(aperture=0.,quiet=True,shake=.12,**{'from':2.},hide=['Pippa','Lens'])
snds(v_a__mp3=r'Sound\Music\Musical Moments\haunted\haunted02.mp3',v_b__mp3=r'Sound\Music\CityMusic\Stormwind\stormwind04-zone.mp3',v_c__mp3=r'Sound\Music\Musical Moments\battle\battle02.mp3',open__wav=r'Sound\Interface\iQuestComplete.wav',page__wav=r'Sound\Interface\iQuestLogOpenA.wav')
C5=S+'/takes/cast5.take'; C6=S+'/takes/cast6.take'
def T(a,b,t,s=120.,y=.09,c='FFD100'): r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
VC="Edwin VanCleef"; CAB=(-87.4,-819.9,39.3)
WARM=lambda who='V',k=1.: [dict(around=who,place=[1.6,1.4,2.2],color=[3.2*k,2.*k,1.*k],range=7.,flicker=.25)]
HID=['Lens','Edwin VanCleef','Defias Blackguard','Defias Squallshaper']; SD={**SH,'exposure':1.45,'hide':HID}; DV=lambda yaw,**k: guest('VC',-73.,-820,yaw,40.5,C2,'Edwin VanCleef',**k); DOCK={**TK('ship','dock'),'exposure':2.}
# hook
r.t=.2; a=r.say('m0',gap=.35); w=r.word('m0',7,a)
r.cut(0,push(w+.05,at('VC',4.4,2,.1,48),dict(distance=2.7)),guest=[DV(5)],act=[em('VC',.3,25)],**SD)
r.cut(w-.05,push(r.t-w,at("VC's head",1.8,24,.02,40,(0,0,-.05)),dict(distance=1.35)),guest=[DV(5)],**SD)
T(.1,r.t-.1,'THE VILLAIN WHO',110.,.08); T(.4,r.t-.1,'BUILT STORMWIND',124.,.14,'FFFFFF')
# who
a=r.say('m1',gap=.35); w=r.word('m1',2,a)
mz=lambda n,x,y,yw,f=C2,i=None,z=96.6: guest(n,x,y,yw,z,f,i or n)
SQ=(-8612,772)
V=mz('V',*SQ,215,i=VC)
CREW=[mz('B1',SQ[0]+1.4,SQ[1]+1.9,220,i='Baros Alexston'),mz('B2',SQ[0]+2.6,SQ[1]-1.4,205,i='Defias Miner'),mz('B3',SQ[0]+3.4,SQ[1]+.6,215,i='Goblin Craftsman'),mz('B4',SQ[0]+3.,SQ[1]+3.2,222,i='Defias Miner')]
r.cut(a-.15,push(r.t-a+.15,at('V',5.4,212,-.5,56,(0,0,2.)),dict(distance=3.8)),guest=[V]+CREW,minute=720,**TH)
T(a,r.t-.1,'EDWIN VANCLEEF',116.,.09); T(w,r.t-.1,'MASTER OF THE STONEMASONS',62.,.15,'FFFFFF')
# rebuilt
a=r.say('m2',gap=.3); w1=r.word('m2',12,a); w2=r.word('m2',14,a); w3=r.word('m2',16,a)
r.cut(a-.15,push(w1-a+.15,spot(-8985,500,110,94,217,18,56),dict(distance=78,height=13)),minute=1130,**TH)
r.cut(w1-.05,push(w2-w1+.05,spot(-8440,335,196,215,124,62,56),dict(distance=190,angle=118)),minute=720,**TH)
r.cut(w2-.05,push(w3-w2+.05,spot(-8530,850,135,126,228,-30,60),spot(-8530,850,160,112,228,-36,60)),minute=720,**TH)
r.cut(w3-.05,push(r.t-w3,at('V',4.2,210,-.4,54,(0,0,2.)),dict(distance=5.)),guest=[V]+CREW,minute=780,act=[em('V',.1,1),em('B1',.3,69),em('B2',.1,69),em('B4',.2,69)],**TH)
T(w1,w2-.05,'THE KEEP',130.,.09); T(w2,w3-.05,'THE CATHEDRAL',130.,.09)
# paid
a=r.say('m3',gap=.45)
NO=mz('N',SQ[0]-3.2,SQ[1]-2.3,36,i='Count Remington Ridgewell')
r.cut(a-.1,push(r.t-a+.1,at('V',11.8,300,.5,50,(-1.6,-1.2,1.5)),dict(distance=10.6)),guest=[V,NO]+CREW,minute=780,act=[em('V',.2,1)],gaze=[look('V','N'),look('N','V')],**TH)
# the nobles
a=r.say('m4',gap=.4); w=r.word('m4',6,a); w2=r.word('m4',14,a)
r.cut(a-.1,push(w-a+.1,at('N',3.4,20,.1,46),dict(distance=2.7)),guest=[V,NO]+CREW,minute=780,act=[em('N',.2,25)],gaze=[look('N','V')],**TH)
r.cut(w-.05,push(w2-w+.05,at("N's head",1.9,46,.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[V,NO]+CREW,minute=780,act=[em('N',.3,11)],gaze=[look('N','V')],**TH)
r.cut(w2-.05,push(r.t-w2,at("V's head",1.9,206,.05,42,(0,0,-.05)),dict(distance=1.5)),guest=[V,NO]+CREW,minute=780,gaze=[look('V','N')],**TH)
T(w,w2-.05,'THE GOLD: KEPT',110.,.09); T(w2,r.t-.1,'THE GUILD: CLOSED',100.,.09,'FF5040')
# out of the city
S5=r.t; a=r.say('m5',gap=.5); w=r.word('m5',11,a)
L=[('V',VC,0,0),('B1','Defias Miner',2.2,1.6),('B2','Defias Trapper',2.6,-1.4),('B3','Defias Overseer',4.6,.4),('B4','Defias Squallshaper',4.8,2.6),('B5','Defias Pirate',5.6,-1.8)]
u=(.80,.60)  # out over the bridge is minus this way
GP=lambda b,s_: (-9068+u[0]*b-u[1]*s_,434+u[1]*b+u[0]*s_)
W5=[guest(n,*GP(b,q),217,0,C2,i) for n,i,b,q in L]
r.cut(a-.15,push(w-a+.2,spot(-9079,425.7,95.2,12,217,1.,54),spot(-9082,423.5,95.2,11,212,1.6,54)),guest=W5,path=[run(n,(0,*GP(b,q),92.95),(w-a+.6,*GP(b-3.3*(w-a+.6),q),92.95),ground=False) for n,i,b,q in L],minute=1130,exposure=1.1,**TH)
DF=[guest('D1',-11062,1512,200,0,C2,'Defias Trapper'),guest('D2',-11060.6,1514,205,0,C2,'Defias Overseer'),guest('D3',-11060.4,1510,190,0,C2,'Defias Squallshaper')]
r.cut(w-.05,push(r.t-w,at('D1',4.6,198,.1,48,(.4,0,1.5)),dict(distance=2.9)),guest=DF,minute=1140,act=[em('D1',.4,66)],**TH)
T(w+.2,r.t-.1,'THE DEFIAS BROTHERHOOD',84.,.09,'FF5040')
# the ship
a=r.say('m6',gap=.45); w=r.word('m6',9,a); w2=r.word('m6',12,a)
r.cut(a-.15,push(w-a+.1,spot(-11051,1550,50,48,60,8,58),dict(distance=38,height=5)),minute=1140,**TH)
r.cut(w-.05,push(w2-w+.35,spot(-60,-820,34,92,300,20,56),dict(distance=82,angle=304)),**DOCK)
r.cut(w2+.3,push(r.t-w2-.3,spot(-60,-820,33,50,20,12,56),dict(distance=42)),**DOCK)
T(w,r.t-.1,'A WARSHIP',140.,.09)
# five strangers
S7=r.t; a=r.say('m7',gap=.4)
F=[('F1','Maren',C5,0,0),('F2','Perrin',C5,1.4,1.3),('F3','Nysseth',C6,1.7,-1.2),('F4','Faelan',C6,3.,.3),('F5','Lysara',C6,3.3,1.7)]
X0,Y0=-66.,-826.
PO=[(0,0),(1.5,1.2),(1.2,-1.5),(2.8,.3),(2.6,2.3)]
FG=[guest(n,X0-p[0],Y0-p[1]*.9,30,40.7,f,i) for (n,i,f,_,_),p in zip(F,PO)]
a=S7; r.cut(a-.1,push(r.t-a+.1,at('F1',8.6,30,1.,54,(-1.2,-.4,1.5)),dict(distance=5.8,height=.3)),guest=FG,act=[em('F1',.9,15),em('F2',1.1,45),em('F3',.8,45),em('F4',1.2,45),em('F5',1.,45)],**SD)
# the head
a=r.say('m8',gap=.6); w=r.word('m8',6,a); w2=r.word('m8',10,a)
BODY=DV(70); FALL=[dict(who='VC',at=-3.,stand=7)]
M=guest('Me',-75.2,-819.6,350,40.5,C5,'Maren')
r.cut(a-.1,push(w-a+.1,at('VC',5.6,20,2.2,50,(-.8,0,.8)),dict(distance=4.6)),guest=[M,BODY],act=FALL,gaze=[look('Me',tilt=-30.)],**{**SD,'from':6.})
r.cut(w-.05,push(w2-w+.05,at('Me',3.2,352,.0,46),dict(distance=2.6)),guest=[M,BODY],act=FALL,gaze=[look('Me',tilt=-25.)],**{**SD,'from':6.})
r.cut(w2-.05,push(r.t-w2,at("Me's head",1.8,14,.0,42,(0,0,-.05)),dict(distance=1.35)),guest=[M,BODY],act=FALL,gaze=[look('Me',tilt=-25.),look('Me',at=1.1,tilt=0.)],**{**SD,'from':6.})
T(w,w2-.05,'LEVEL 20',140.,.09); T(w2,r.t-.1,'NO QUESTIONS ASKED',92.,.09,'FFFFFF')
# the letter
S9=r.t; a=r.say('m9',gap=.4); w=r.word('m9',7,a)
r.cut(a-.15,push(w-a+.1,at('VC',4.2,40,2.4,48,(0,0,.4)),dict(distance=3.)),guest=[BODY],act=FALL,**{**SD,'from':6.})
BA=guest('Ba',*SQ,215,96.6,C2,'Baros Alexston')
r.cut(w-.05,push(r.t-w,at('Ba',4.4,212,.1,48),dict(distance=3.4)),guest=[BA],minute=1130,exposure=1.15,**TH)
r.add('picture',at=r.word('m9',4,a),until=r.t-.1,file='../props/mason/letter.png',x=.5,y=.17,width=.24); T(r.word('m9',4,a),r.t-.1,'AN UNSENT LETTER',76.,.255); r.snd(r.word('m9',4,a),'props/snd/page.wav',-4)
a=r.say('m10',gap=.6)
r.cut(a-.15,push(r.t-a+.15,at("Ba's head",1.9,206,.02,42,(0,0,-.05)),dict(distance=1.35)),guest=[BA],minute=1130,exposure=1.15,gaze=[look('Ba',tilt=-15.),look('Ba',at=1.4,tilt=0.)],**TH)
# look up
a=r.say('m11',gap=.2); w=r.word('m11',11,a); r.end=r.t+2.2
UP=guest('Me',-8609.5,761.5,47,96.6,C5,'Maren')
r.cut(a-.15,push(w-a+.1,spot(-8530,850,131,131,228,-32,62),dict(look=[-8530,850,140],height=-40)),guest=[UP],minute=720,gaze=[look('Me',tilt=0.),look('Me',at=.8,tilt=35.)],**TH)
r.cut(w-.05,push(r.end-w+.05,spot(-8530,850,138,122,228,-30,60),spot(-8530,850,164,108,228,-38,60)),minute=720,**TH)
T(r.t-.1,r.end,'DID YOU KILL HIM?',110.,.09)
r.snd(0,'props/snd/v_a.mp3',-11,seconds=S5,fade_in=.1,fade_out=1.,under=True); r.snd(S5,'props/snd/v_c.mp3',-14,seconds=S9-S5,fade_in=.3,fade_out=1.,under=True); r.snd(S9,'props/snd/v_b.mp3',-9,seconds=r.end-S9,fade_in=.8,fade_out=1.2,under=True)
r.write()
