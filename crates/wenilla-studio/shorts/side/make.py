import sys; sys.path.insert(0,'.')
from kit import *
r=Reel('side',dict(Mort='FFFFFF',Gro='E0B080'),gamma=1.08,grade='vignette=PI/6')
r.every.update(aperture=.008,quiet=True,shake=.15,**{'from':2.},hide=['Pippa','Lens','Grosh','Morticus'])
snds(p_a__mp3=r'Sound\Music\CityMusic\Orgrimmar\orgrimmar01-zone.mp3',p_b__mp3=r'Sound\Music\ZoneMusic\EvilForest\DayEvilForest01.mp3',hit__wav=r'Sound\Item\Weapons\Axe2H\m2hAxeHitFlesh1a.wav',holy__wav=r'Sound\Spells\Cast\HolyCast.wav',bub__wav=r'Sound\Spells\DivineShield.wav',tada__wav=r'Sound\Interface\iQuestComplete.wav',water__wav=r'Sound\Interface\PickUp\PutDownWater_Liquid01.wav')
for d,n in((props,'w'),): pass
C4=S+'/takes/cast4.take'; C3=S+'/takes/cast3.take'
X,Y=-440,-2610
M=guest('Mort',X,Y,90,0,C4,'Mortimer'); Gr=guest('Gro',X,Y+2.5,270,0,CAST,'Grosh'); GM=guest('Gro',X,Y+2.5,270,0,C3,'Grosh')
def T(a,b,t,s=120.,y=.09,c='FFD100'): r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
def talk(a,t,who,d=2.5,k=1.,e=None,ang=None,h=.1,act=(),g=None,**x):
    base=52 if who=='Mort' else 308
    r.cut(a,push(t,at(who+"'s head",d,base if ang is None else ang,h,42,(0,0,-.05)),dict(distance=d*.82)),guest=g or [M,Gr],act=([em(who,.15,e)] if e else [])+list(act),gaze=[look(who,'Gro' if who=='Mort' else 'Mort')],minute=720,**{**ZO,**x})
def line(id,who,gap=.3,**k): b=r.t; r.say(id,who,gap=gap); talk(b-.1 if b>.3 else 0,r.t-b+.1,who,**k); return b
r.t=.2
a=r.say('s0','Mort',gap=.35); w=r.word('s0',4,a)
r.cut(0,push(w,spot(X,Y+1.2,97,7.,0,.5,46),dict(distance=5.5)) if 0 else push(w,at('Mort',10.5,6,.6,50,(0,1.25,1.5)),dict(distance=8.6)),guest=[M,Gr],act=[em('Mort',.2,1)],gaze=[look('Mort','Gro'),look('Gro','Mort')],minute=720,**ZO)
r.cut(w-.05,push(r.t-w,at('Mort',3.6,62,-.3,46),dict(distance=2.7)),guest=[M,Gr],act=[dict(who='Mort',at=.1,cast=635,toward='Mort')],minute=720,light=[dict(around='Mort',place=[0.,0.,2.4],color=[5.,4.,1.6],range=7.)],**ZO); r.snd(w,'props/snd/tada.wav',-9)
T(w,r.t+.1,'UNDEAD PALADIN',120.,.09)
line('s1','Gro'); line('s2','Mort',d=2.1,gap=.4); line('s3','Gro',e=5)
b=r.t; r.say('s4','Mort',gap=.55)
r.cut(b-.1,push(r.t-b+.1,at('Mort',3.3,55,.1,46,(0,0,1.4)),dict(distance=2.8)),guest=[M,Gr],act=[dict(who='Mort',at=.1,cast=26573,toward='Mort'),dict(who='Mort',at=.5,cast=10391,toward='Mort')],minute=720,light=[dict(around='Mort',place=[0.,0.,.4],color=[8.,3.,.6],range=6.,flicker=.5)],**ZO)
# back then
S5=r.t; a=r.say('s5','Mort',gap=.35); w1=r.word('s5',5,a); w2=r.word('s5',9,a); w3=r.word('s5',13,a)
BX,BY=-3900,-3000
AL=guest('Pal',-9000,-60,120,is_='Lord Grayson Shadowbreaker'); SHA=guest('Sha',X,Y,30,is_='Kardris Dreamseeker')
r.cut(a-.1,push(w1-a+.1,at("Mort's head",2.5,52,.1,42,(0,0,-.05)),dict(distance=2.1)),guest=[M,Gr],gaze=[look('Mort',turn=-10.,tilt=8.)],minute=720,**ZO)
r.cut(w1-.05,push(w2-w1+.05,at('Pal',4.6,110,-.2,48),dict(distance=3.4)),guest=[AL],act=[em('Pal',.1,66)],minute=720,**TH)
r.cut(w2-.05,push(w3-w2+.05,at('Sha',4.6,22,-.2,48),dict(distance=3.4)),guest=[SHA],act=[em('Sha',.1,15)],minute=720,**ZO)
r.cut(w3-.05,push(r.t-w3,at('Pal',3.,125,.1,46),dict(distance=2.6)),guest=[AL],act=[em('Pal',.1,25)],minute=720,gaze=[look('Pal',turn=0.)],**TH)
T(w1,w2-.05,'ALLIANCE',130.,.09,'6CB4FF'); T(w1,w2-.05,'PALADINS',100.,.155,'FFFFFF'); T(w2,w3-.05,'HORDE',130.,.09,'FF5040'); T(w2,w3-.05,'SHAMANS',100.,.155,'FFFFFF'); T(w3,r.t-.1,'NOBODY SHARED',110.,.09)
# the bubble
b=r.t; r.say('s6','Mort',gap=.9); w=r.word('s6',4,b); end=r.t
P2=guest('Pal',X,Y,45,is_='Lord Grayson Shadowbreaker'); H1=guest('Gro',X-.7,Y+2.,290,0,CAST,'Grosh'); H2=guest('Mort',X-.7,Y-1.9,70,0,C4,'Mortimer')
r.cut(b-.1,push(end-b+.1,at('Pal',8.,8,.6,50,(0,0,1.6)),dict(distance=6.6)),guest=[P2,H1,H2],act=[dict(who='Pal',at=.35,cast=642,toward='Pal'),dict(who='Pal',at=1.1,cast=8690,takes=2.1),dict(who='Gro',at=.2,strike='Pal'),dict(who='Gro',at=1.5,strike='Pal'),dict(who='Mort',at=.9,strike='Pal'),dict(who='Mort',at=2.2,strike='Pal'),dict(who='Pal',at=end-b-.55,draw=False),em('Gro',end-b-.35,6)],gaze=[look('Mort','Pal'),look('Gro','Pal')],minute=720,light=[dict(around='Pal',place=[0.,0.,1.5],color=[3.,2.6,1.4],range=6.)],**ZO); r.snd(b+.35,'props/snd/bub.wav',-6)
T(b+.3,w-.05,'BUBBLE',150.,.09); T(w,end-.1,'HEARTH',150.,.09)
# windfury
b=line('s7','Mort',d=1.7,ang=66,h=-.1,gap=.3)
b=r.t; r.say('s8','Gro',gap=.45); h=r.word('s8',1,b); h2=r.word('s8',5,b)
G2=guest('Gro',X,Y,90,0,CAST,'Grosh'); V=guest('Vic',X,Y+2.4,270,is_='Stormwind City Guard')
r.cut(b-.1,push(h-b+.1,at("Gro's head",2.1,70,-.15,44,(0,0,0)),dict(distance=1.6)),guest=[G2],minute=720,**ZO)
r.cut(h-.05,push(h2-h+.05,at('Gro',9.,10,.4,50,(0,1.2,1.5)),dict(distance=7.6)),guest=[G2,V],act=[dict(who='Gro',at=.1+.45*i,strike='Vic') for i in range(3)]+[dict(who='Vic',at=1.25,stand=7)],minute=720,shake=.6,**ZO)
for i,n in enumerate(('1241','1306','1498')): T(h+.3+.42*i,h+1.15+.42*i,n,190.+30*i,.1+.075*i,'FFE040'); r.snd(h+.3+.42*i,'props/snd/hit.wav',-3)
r.cut(h2-.05,push(r.t-h2,at("Gro's head",2.3,82,-.1,44,(0,0,0)),dict(distance=1.7)),guest=[G2],act=[em('Gro',.05,15)],minute=720,shake=.4,**ZO)
# now
S9=r.t; b=r.t; r.say('s9','Mort',gap=.35); w=r.word('s9',3,b)
talk(b-.1,w-b+.1,'Mort',d=3.,ang=40,h=.3)
D=guest('Dwa',-5030,-815,225,is_='Brommar')
r.cut(w-.05,push(r.t-w,at('Dwa',4.4,215,-.1,48,(0,0,1.2)),dict(distance=3.3)),guest=[D],act=[dict(who='Dwa',at=.15,cast=10392,toward='Dwa',takes=1.6)],minute=720,exposure=1.5,light=[dict(around='Dwa',place=[-1.,-1.,1.6],color=[1.2,2.4,5.],range=6.,flicker=.6)],**TH); r.snd(w,'props/snd/tada.wav',-9)
T(w,r.t-.1,'DWARF SHAMAN',125.,.09)
line('s10','Gro',d=2.1,gap=.3,e=5)
b=r.t; r.say('s11','Mort',gap=.35); r.cut(b-.1,push(r.t-b+.1,at('Mort',9.2,8,.5,48,(0,1.25,1.5)),dict(distance=7.6)),guest=[M,Gr],act=[em('Mort',.2,1),em('Gro',1.2,5)],gaze=[look('Mort','Gro'),look('Gro','Mort')],minute=720,**ZO); T(r.word('s11',2,b),r.t-.1,'ORC MAGE',150.,.09)
b=r.t; r.say('s12','Gro',gap=.45); talk(b-.1,r.t-b+.1,'Gro',d=3.,ang=300); r.lists['cut'][-1]['key'][-1]['distance']=1.35
b=line('s13','Mort',d=1.45,ang=70,h=-.05,gap=.35)
# make water
b=r.t; r.say('s14','Gro',gap=.2); w=r.word('s14',2,b); r.end=r.t+3.1
r.cut(b-.05,push(r.end-b+.05,at('Gro',5.,300,.1,48),dict(distance=7.,angle=318,height=.6)),guest=[guest('Mort',X-1.3,Y+.2,60,0,C4,'Mortimer'),GM],act=[em('Gro',.1,15),dict(who='Gro',at=1.2,cast=10140,takes=1.2,toward='Gro'),dict(who='Gro',at=2.8,cast=10140,takes=1.2,toward='Gro'),em('Mort',2.,25)],gaze=[look('Mort','Gro')],minute=720,light=[dict(around='Gro',place=[1.,-1.,1.6],color=[1.2,2.,4.5],range=6.,flicker=.3)],**ZO)
import random; random.seed(4)
for i in range(26):
    t=w+.35+i*.1; r.add('picture',at=t,until=r.end,file='../props/side/water.png',x=round(.1+.8*random.random(),3),y=round((.05+.2*random.random()) if i%2 else (.62+.32*random.random()),3),width=.15); 
    if i%3==0: r.snd(t,'props/snd/water.wav',-9)
T(r.t+.8,r.end,'WHAT DID YOU ROLL?',100.,.29)
r.snd(0,'props/snd/p_a.mp3',-13,seconds=r.end,fade_in=.3,fade_out=.8,under=True)
r.write()
