import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('stitch'); T=titles(r)
mus(sa1=r'Musical Moments\spooky\spooky01-moment',sb1=r'Musical Moments\haunted\haunted02',sc1=r'Musical Moments\haunted\haunted01',sd1=r'Musical Moments\gloomy\gloomy01')
fx(gong=r'Doodad\BellTollAlliance',sagg=r'Creature\Abomination\AbominationReady1'); snds(loot__wav=r'Sound\Interface\LootCoinSmall.wav',page__wav=r'Sound\Interface\iQuestLogOpenA.wav')
N={**OUT,'minute':1215,'exposure':1.5}
AX,AY=-10279.,82.; GX,GY=-10269.,62.; TX,TY=-10560.,-1185.
AB=lambda yaw=120,x=AX,y=AY,**k: g1('A','Abercrombie',P9,x,y,yaw,**k); EL=lambda yaw=90,**k: g1('E','Eliza',P9,GX,GY,yaw,**k); ST_=lambda x=TX,y=TY,yaw=90,**k: g1('S','Stitches',P9,x,y,yaw,**k)
ME=lambda x,y,yaw,**k: g1('Me','Maren',C5,x,y,yaw,without=[0],**k)
CD=lambda w='A',b=1.: [lamp(w,(1.8*b,2.*b,2.6*b),(1.6,1.2,2.2))]; WM=lambda w='A',b=1.: [lamp(w,(3.*b,1.9*b,.9*b),(1.6,1.2,1.8))]; GN=lambda w='S',b=1.: [lamp(w,(1.4*b,3.*b,1.2*b),(3.,1.6,2.6),12.)]
def item(t0,t1,f,text,y=.17):
    r.add('picture',at=t0,until=t1,file=f'../props/item/{f}.png',x=.5,y=y,width=.24); T(t0,t1,text,84.,y+.085,'FFFFFF'); r.snd(t0,'props/snd/loot.wav',-2)
# hook
r.t=.2; a=r.say('s0',gap=.45); w=r.word('s0',8,a)
r.cut(0,push(w+.05,at('A',5.4,118,.0,50),dict(distance=3.8)),guest=[AB()],act=[em('A',.4,3)],light=WM(),**N)
r.cut(w-.05,push(r.t-w,at("A's head",2.4,140,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[AB()],light=CD(b=.9),**N)
T(.1,w-.05,'THE SWEET OLD MAN',104.,.09); T(w,r.t-.1,'DO NOT HELP HIM',112.,.09,'FF5040')
# alone
S1=r.t; a=r.say('s1',gap=.45); w=r.word('s1',4,a); w2=r.word('s1',10,a)
r.cut(a-.1,push(w-a+.1,at('A',4.2,104,.1,48),dict(distance=3.4)),guest=[AB()],light=WM(),**N)
r.cut(w-.05,push(w2-w,spot(-10283,74,43,24,90,6,56),dict(distance=17.)),**N)
r.cut(w2-.05,push(r.t-w2,at('A',7.,60,.2,50,(.3,.9,1.5)),dict(distance=5.6)),guest=[AB(100,),ME(AX-.6,AY+2.3,-80)],act=[em('A',.4,1)],light=WM(),**N)
T(a,w-.05,'ABERCROMBIE',122.,.09)
# four things
IT=[('s2','thread',"GHOST'S HAIR",'FOR HIS SEWING'),('s3','juice','ZOMBIE JUICE','TO RAISE THE DEAD'),('s4','rib','GHOUL RIBS','FOR A SCARECROW'),('s5','crate','A BOX OF TOOLS','')]
for i,(id,f,t1,t2) in enumerate(IT):
    a=r.say(id,gap=.4); e=r.t
    sh=[(at('A',3.4,132,.1,46),dict(distance=2.7)),(at('A',3.2,96,.0,46),dict(distance=2.6)),(at('A',3.6,140,.3,46),dict(distance=2.8)),(at('A',3.4,112,.1,46),dict(distance=2.6))][i]
    if id=='s5':
        w=r.word('s5',7,a); r.cut(a-.1,push(w-a+.15,*sh),guest=[AB()],act=[em('A',.2,4)],light=WM(),**N)
        r.cut(w+.05,push(e-w,at("A's head",2.,124,.0,42,(0,0,-.05)),dict(distance=1.7)),guest=[AB()],act=[em('A',.5,3)],light=CD(),**N); T(w,w+.55,'THE NEC...',110.,.72,'FF5040') if False else None
        item(a+.1,w-.05,f,t1); r.snd(w+.1,'props/snd/gong.wav',-9)
    else:
        r.cut(a-.1,push(e-a+.1,*sh),guest=[AB()],act=[em('A',.3,(1,25,1)[i])],light=WM(),**N); item(a+.1,e-.1,f,t1)
# the note
S6=r.t; a=r.say('s6',gap=.45); w=r.word('s6',10,a); w2=r.word('s6',16,a); L=w2-w+.3
r.cut(a-.1,push(w-a+.1,at('A',6.6,60,.2,50,(.3,.9,1.5)),dict(distance=5.2)),guest=[AB(100),ME(AX-.6,AY+2.3,-80)],act=[em('A',.2,25)],light=WM(),**N)
r.cut(w-.05,push(w2-w,at('Me',6.4,100,.8,54,(0,1.,1.5)),dict(distance=5.4)),guest=[ME(-10640.,-1185.,90)] if False else [ME(TX,TY,90)],path=[run('Me',(0,TX,TY),(L,TX,TY+6.5*L))],**N)
r.cut(w2-.05,push(r.t-w2,at("Me's head",2.4,112,.0,42,(0,0,-.05)),dict(distance=1.8)),guest=[ME(TX,TY,90)],light=WM('Me',.7),**N)
item(a+.6,w-.05,'note','A NOTE'); T(w2,r.t-.1,'NEVER LOOK INSIDE',108.,.09)
# the mayor
a=r.say('s7',gap=.6); w=r.word('s7',4,a); r.snd(a,'props/snd/page.wav',-3)
MG=dict(who='M',model=4321,place=[-10552.2,-1108.8,31.5],yaw=185,ground=False,floor=True); MY=lambda d,an,h=.1,z=1.5: at('M',d,an,h,46,(0,0,z))
r.cut(a-.1,push(w-a+.1,MY(3.6,185),dict(distance=3.)),guest=[MG],light=WM('M',.8),**N)
r.cut(w-.05,push(r.t-w,MY(2.2,176,.05,1.7),dict(distance=1.5)),guest=[MG],light=CD('M',.8),**N)
# what it says
S8=r.t; a=r.say('s8',gap=.55); w=r.word('s8',6,a); w2=r.word('s8',12,a)
r.cut(a-.1,push(w-a+.1,at('A',3.2,118,-.5,48,(0,0,1.7)),dict(distance=2.4)),guest=[AB()],act=[em('A',.3,15)],light=GN('A',.8),**N)
r.cut(w-.05,push(w2-w,at("A's head",2.,122,.0,42,(0,0,-.05)),dict(distance=1.5)),guest=[AB()],act=[em('A',.1,11)],light=GN('A',.8),**N)
r.cut(w2-.05,push(r.t-w2,at("Me's head",2.1,96,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[ME(TX,TY,90)],light=GN('Me',.6),**N)
T(a,w-.05,'"I AM A CREATOR"',108.,.09,'60FF80'); T(w,r.t-.1,'YOU WERE FOOLED',108.,.09,'FF5040')
# every part
a=r.say('s9',gap=.5); W=[r.word('s9',k,a) for k in (0,1,2,3)]
for i,(f,t) in enumerate((('thread','THREAD'),('rib','RIBS'),('crate','TOOLS'))): 
    r.cut(W[i]-.05,push(W[i+1]-W[i]+.05,at('S',(5.,4.4,4.)[i],(60,130,95)[i],.4,48,(0,0,(1.4,2.4,3.4)[i])),dict(distance=(4.4,3.8,3.4)[i])),guest=[ST_()],light=GN(b=.28),**{**N,"exposure":N["exposure"]*.8}); item(W[i],W[i+1]-.06,f,t)
r.cut(W[3]-.05,push(r.t-W[3],at('S',12.,96,-.6,54,(0,0,2.8)),dict(distance=9.)),guest=[ST_()],light=GN(b=.35),**{**N,"exposure":N["exposure"]*.8}); T(W[3],r.t-.1,'EVERY PART',130.,.09)
# stitches
S10=r.t; a=r.say('s10',gap=.8); w=r.word('s10',10,a); L=w-a+.4
r.cut(a-.15,push(w-a+.2,at('S',13.,98,.2,54,(0,1.,2.8)),dict(distance=10.)),guest=[ST_(TX,TY-6.,90)],path=[run('S',(0,TX,TY-6.),(L,TX,TY-6.+2.5*L))],light=GN(b=.4),shake=.3,**{**N,"exposure":N["exposure"]*.8})
r.cut(w-.05,push(r.t-w,at('S',8.4,92,-1.2,50,(0,0,3.2)),dict(distance=5.6)),guest=[ST_()],act=[em('S',.2,15)],light=GN(b=.42),shake=.5,**{**N,"exposure":N["exposure"]*.8}); r.snd(w+.1,'props/snd/sagg.wav',0)
T(w,r.t-.1,'STITCHES',150.,.09,'60FF80')
# eliza
S11=r.t; a=r.say('s11',gap=.5); w=r.word('s11',8,a); w2=r.word('s11',14,a); w3=r.word('s11',17,a)
r.cut(a-.1,push(w-a+.1,spot(-10270,54,43,16,90,5,54),dict(distance=12.)),**N)
r.cut(w-.05,push(w2-w,at("A's head",2.3,104,.05,42,(0,0,-.05)),dict(distance=1.8)),guest=[AB()],light=CD(),**N)
r.cut(w2-.05,push(w3-w2,at('E',4.6,96,.0,48,(0,0,1.5)),dict(distance=3.)),guest=[EL()],light=CD('E'),**N)
r.cut(w3-.05,push(r.t-w3,at('E',6.,72,.3,50,(-.1,1.,1.4)),dict(distance=4.8)),guest=[EL(80),AB(-100,GX+.2,GY+2.1)],act=[dict(who='A',at=0,stand=8)],light=CD('E'),**N)
T(w2,r.t-.1,'ELIZA',150.,.09,'FF90B0')
# the heart
a=r.say('s12',gap=.8); w=r.word('s12',6,a)
r.cut(a-.1,push(w-a+.1,at("A's head",2.2,-96,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[AB(-100,GX+.2,GY+2.1)],light=[lamp('A',(4.,.6,.6),(-1.,-1.2,1.6))],**N)
r.cut(w-.05,push(r.t-w,at("E's head",2.4,82,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[EL(80)],light=[lamp('E',(4.,.6,.6),(1.,1.2,1.6))],**N)
item(a+.4,r.t-.1,'heart',"THE EMBALMER'S HEART"); r.snd(a+.4,'props/snd/gong.wav',-3)
# out of you
a=r.say('s13',gap=.4); w=r.word('s13',7,a); w2=r.word('s13',12,a); r.end=r.t+2.4
r.cut(a-.1,push(w-a+.1,at('E',5.6,72,.3,50,(-.1,1.,1.4)),dict(distance=4.6)),guest=[EL(80),AB(-100,GX+.2,GY+2.1)],light=CD('E'),**N)
r.cut(w-.05,push(w2-w,at('S',9.,96,-1.,50,(0,0,3.)),dict(distance=7.)),guest=[ST_()],light=GN(b=.4),**{**N,"exposure":N["exposure"]*.8})
r.cut(w2-.05,push(r.end-w2+.05,at('Me',4.,92,.3,54,(0,-1.6,1.9)),dict(distance=5.2)),guest=[ME(TX,TY+3.,90),ST_(TX+.4,TY-3.2,90)],light=GN(b=.4),**{**N,"exposure":N["exposure"]*.8})
T(a,w-.05,'ONE FROM LOVE',122.,.09,'FF90B0'); T(w2,r.end,'ONE FROM YOU',130.,.09,'60FF80')
music(r,0,S6,'sa1',-10,.1,.8); music(r,S6,S10-S6,'sb1',-10); music(r,S10,S11-S10,'sd1',-10); music(r,S11,r.end-S11,'sc1',-9,.5,1.5)
r.write()
