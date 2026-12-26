import sys; sys.path.insert(0,'.')
from epic import *
r=begin('illidan'); T=titles(r)
mus(ia=r'Musical Moments\haunted\haunted01',ib=r'Musical Moments\gloomy\gloomy02',ic=r'Musical Moments\battle\battle02',ie=r'Musical Moments\spooky\spooky01-moment')
fx(ch1=r'Doodad\ChainHang02',ch2=r'Doodad\ChainHang04',stab=r'Doodad\BellTollAlliance',bell2=r'Doodad\BellTollHorde',spl=r'Character\Footsteps\EnterWaterSplash\EnterWaterSmallA',doom=r'Creature\DoomGuard\DoomGuardAggroA')
PU='C080FF'; GR='60FF80'; BX,BY,BZ=9843.,1496.,1257.; CX,CY,CZ=9741.,1526.,1280.
DEN={**HOLD,'exposure':3.9,'minute':720}
IL=lambda x,y,yaw,z=0,n='I': m1(n,6879,x,y,yaw,1.,z)                 # before the skull
ID=lambda x,y,yaw,z=0,n='I',sc=1.15: m1(n,7570,x,y,yaw,sc,z)         # after it
CG=lambda w='I',b=1.: [lamp(w,(1.2*b,3.4*b,1.6*b),(1.6,1.,2.4),7.),lamp(w,(1.6*b,1.2*b,3.4*b),(-1.6,-1.2,2.4),7.)]
VI=lambda w='I',b=1.: [lamp(w,(2.4*b,1.6*b,3.6*b),(1.8,1.2,2.6),8.)]
# hook
r.t=.2; a=r.say('i0',gap=.5); w=r.word('i0',7,a); w2=r.word('i0',14,a)
r.cut(0,push(w+.05,TREE,spot(5462,-3512,1600,220,180,0,58)),**{**GRV,'from':5.})
r.cut(w-.05,push(w2-w,at('I',6.4,180,.3,52,(0,0,1.6)),dict(distance=4.6)),guest=[IL(BX,BY,180,BZ)],light=CG(b=1.5),**DEN)
r.cut(w2-.05,push(r.t-w2,at("I's head",2.4,184,.02,44,(0,0,-.05)),dict(distance=1.7)),guest=[IL(BX,BY,180,BZ)],light=CG(b=1.4),**DEN)
r.snd(w,'props/snd/ch1.wav',2.); T(w,w2-.05,'A HERO',150.,.09); T(w2,r.t-.1,'LOCKED UP',140.,.09,GR)
# three
S1=r.t; a=r.say('i1',gap=.4); w=r.word('i1',4,a); w2=r.word('i1',9,a); w3=r.word('i1',14,a)
r.cut(a-.1,push(w-a+.1,at('I',4.8,126,-.2,50,(0,0,1.7)),dict(distance=3.6)),guest=[IL(EX,EY,120)],light=VI(),**GRV); T(r.word('i1',3,a)-.1,w-.05,'ILLIDAN',150.,.09,PU)
r.cut(w-.05,push(w2-w,at('M',10.4,126,-.4,52,(0,0,2.9)),dict(distance=6.)),guest=[MF(EX,EY,120)],light=GRN('M',.8),**GRV); T(r.word('i1',8,a)-.3,w2-.05,'MALFURION',130.,.09,GR)
r.cut(w2-.05,push(w3-w2,at('Y',7.,120,.3,54,(-1.,0,1.8)),dict(distance=6.2)),guest=[TY(EX,EY,120),IL(EX-.6,EY-2.2,100),MF(EX+1.6,EY+2.2,140)],gaze=[look('I','Y'),look('M','Y')],light=WMM('Y',.7),**GRV)
r.cut(w3-.05,push(r.t-w3,at("Y's head",2.8,128,.0,44,(0,0,-.05)),dict(distance=2.3)),guest=[TY(EX,EY,120)],light=WMM('Y',.7),**GRV); T(w3,r.t-.1,'TYRANDE',150.,.09,'C0E0FF')
a=r.say('i2',gap=.8)
r.cut(a-.1,push(r.t-a+.1,at('I',4.6,300,.5,52,(-1.8,-1.2,1.7)),dict(distance=3.6)) if False else push(r.t-a+.1,at("I's head",3.4,126,.0,50,(0,.4,-.1)),dict(distance=2.6)),guest=[IL(EX,EY,120),TY(*pt(EX,EY,120,-4.2,-1.1),30),MF(*pt(EX,EY,120,-4.4,-2.9),210)],gaze=[look('Y','M'),look('M','Y')],light=VI(b=.8),**GRV); T(a+.2,r.t-.1,'HIS BROTHER',124.,.09,GR)
# the demons
S3=r.t; a=r.say('i3',gap=.5); w=r.word('i3',4,a); w2=r.word('i3',9,a); w3=r.word('i3',13,a)
DM=[dem(j,*pt(PX,PY,60,-3.*(j//3),-4.4+4.4*(j%3)),60) for j in range(8)]; L=w-a+.4
r.cut(a-.1,push(w-a+.1,at('d1',13.,60,1.4,56,(0,0,2.2)),dict(distance=11.)),guest=DM,path=[go(g,60,3.*L,L) for g in DM],light=RD('d1'),shake=.4,**PTH)
r.cut(w-.05,push(w2-w,spot(9663,2525,1362,20,0,3,56),dict(distance=15.)),**{**HOLD,'exposure':1.4}); T(w+.2,w2-.05,'THE WELL OF ETERNITY',90.,.09,'60C0FF')
r.cut(w2-.05,push(w3-w2,at('e0',5.4,120,.3,52,(0,-.9,1.7)),dict(distance=4.4)),guest=ranks(6,EX,EY,120,elf,back=0.),act=[em(f'e{j}',.1+.06*j,18) for j in range(6)],light=RD('e0',.6),shake=.3,**GRV)
r.cut(w3-.05,push(r.t-w3,at("I's head",2.3,126,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[IL(EX,EY,120)],light=GRN('I',1.3,(1.6,.8,1.8)),**GRV); T(r.word('i3',15,a)-.2,r.t-.1,'POWER',170.,.09,GR)
# sargeras
S4=r.t; a=r.say('i4',gap=.7); w=r.word('i4',4,a); w2=r.word('i4',9,a); w3=r.word('i4',14,a)
SGR=lambda x,y,yaw,s=.8: g1('A','Lord Kazzak',P8,x,y,yaw,0,scale=s)
r.cut(a-.1,push(w-a+.1,at('I',11.,240,.6,58,(3.6,2.6,3.8)),dict(distance=9.6)),guest=[IL(PX,PY,60),SGR(*pt(PX,PY,60,7.,0),240)],light=RD('A'),**{**PTH,"exposure":2.8})
r.cut(w-.05,push(w2-w,at('I',5.4,70,2.4,52,(0,0,.9)),dict(distance=4.4)),guest=[IL(PX,PY,60)],act=[dict(who='I',at=0,stand=8)],light=RD('I',1.,(2.6,0,4.)),**PTH)
r.cut(w2-.05,push(w3-w2,at("I's head",2.2,64,.0,42,(0,0,-.05)),dict(distance=1.35)),guest=[IL(PX,PY,60)],light=[lamp('I',(9.,3.,.8),(1.4,.4,1.9),5.)],shake=.9,**PTH); r.snd(w2,'props/snd/stab.wav',0); T(r.word('i4',13,a),w3-.05,'HIS EYES',150.,.09,'FF7040')
r.cut(w3-.05,push(r.t-w3,at("I's head",2.3,78,.02,44,(0,0,-.05)),dict(distance=1.9)),guest=[IL(PX,PY,60)],light=[lamp('I',(1.,5.,2.),(1.4,.6,1.8),5.)],minute=1200,**{k:v for k,v in PTH.items() if k!='minute'}); T(r.word('i4',19,a),r.t-.1,'HE COULD SEE MAGIC',98.,.09,GR)
# the lake
S5=r.t; a=r.say('i5',gap=.5); w=r.word('i5',3,a); w2=r.word('i5',8,a)
r.cut(a-.1,push(w-a+.1,at('Y',6.6,120,.5,54,(.4,0,1.8)),dict(distance=5.6)),guest=[TY(EX,EY,120)]+ranks(6,EX,EY,120,elf),act=[em('Y',.1,4)]+[em(f'e{j}',.1*j,4) for j in range(6)],**GRV)
r.cut(w-.05,push(w2-w,spot(-820,-5200,2,60,90,8,56),dict(distance=48.)),**{**HOLD,'exposure':1.1,'minute':1110}); T(r.word('i5',7,a)-.3,w2-.05,'GONE',170.,.09)
r.cut(w2-.05,push(r.t-w2,at('M',11.,126,1.4,54,(0,0,2.9)),dict(distance=6.8)),guest=[MF(EX,EY,120)]+ranks(6,EX,EY,120,elf,back=2.6),act=[dict(who=f'e{j}',at=-3.,stand=8) for j in range(6)],light=GRN('M',.6),**{**GRV,'from':6.}); T(r.word('i5',11,a),r.t-.1,'NEVER AGAIN',122.,.09)
a=r.say('i6',gap=.5); w=r.word('i6',4,a); w2=r.word('i6',7,a); w3=r.word('i6',16,a)
r.cut(a-.1,push(w-a+.1,at("I's head",2.4,300,.04,46,(0,0,-.05)),dict(distance=2.)) if False else push(w-a+.1,at("I's head",2.6,100,.04,46,(0,0,-.05)),dict(distance=2.1)),guest=[IL(EX,EY,120)],gaze=[look('I',turn=30.)],light=BLU('I',1.2,(1.4,.4,1.)),**NIG)
r.add('prop' if False else 'sound',at=w,file='../props/snd/spl.wav',gain=-9)
r.cut(w-.05,push(w2-w,at('I',2.7,124,-.1,46,(.2,0,1.1)),dict(distance=2.)),guest=[IL(EX,EY,120)],light=BLU('I',2.2,(1.,.2,1.),4.),**NIG); T(w+.1,w2-.05,'LITTLE BOTTLES',110.,.09,'60C0FF')
r.cut(w2-.05,push(w3-w2,at('I',8.4,200,1.4,56,(0,0,1.8)),dict(distance=6.4)),guest=[IL(HX,HY,200)],act=[dict(who='I',at=(w3-w2)*.45,stand=8)],light=BLU('I',1.4,(1.2,0,.6)),**{**GRV,'minute':1140}); r.snd(r.word('i6',13,a)+.2,'props/snd/spl.wav',0)
r.cut(w3-.05,push(r.t-w3,spot(9663,2525,1362,26,0,8,56),dict(distance=20.,height=4.)),**{**HOLD,'exposure':1.55,'minute':1200}); T(w3+.3,r.t-.1,'A NEW ONE',140.,.09,'60C0FF')
a=r.say('i7',gap=.9)
r.cut(a-.1,push(r.t-a+.1,at("I's head",2.5,204,.0,44,(0,0,-.05)),dict(distance=1.8)),guest=[IL(HX,HY,200)],light=BLU('I',1.,(1.4,.6,1.)),**{**GRV,'minute':1140}); T(a+.3,r.t-.1,'A GIFT',160.,.09)
# the chains
S8=r.t; a=r.say('i8',gap=.7); w=r.word('i8',5,a); w2=r.word('i8',11,a)
r.cut(a-.1,push(w-a+.1,at('M',10.6,126,.4,54,(1.2,0,3.1)),dict(distance=6.6)),guest=[MF(EX,EY,120),IL(*pt(EX,EY,120,2.6,1.),300)],light=GRN('M',.8),**GRV)
SEN=lambda f,s,yaw,n='e0': m1(n,15689,*pt(BX,BY,180,f,s),yaw,1.,BZ)
r.cut(w-.05,push(w2-w,at('I',6.2,186,2.2,52,(0,0,.9)),dict(distance=5.)),guest=[IL(BX,BY,180,BZ)],act=[dict(who='I',at=.2,stand=8)],light=CG(b=1.4),**DEN); r.snd(w,'props/snd/ch1.wav',3.); r.snd(w+1.1,'props/snd/ch2.wav',3.); T(r.word('i8',7,a),w2-.05,'CHAINS',160.,.09)
r.cut(w2-.05,push(r.t-w2,at('e0',5.4,180,.2,52,(-1.,.6,1.5)),dict(distance=4.4)),guest=[SEN(3.,-.9,180),IL(BX,BY,180,BZ)],act=[dict(who='I',at=-3.,stand=8)],light=CG(b=1.3)+BLU('e0',.7),**{**DEN,'from':6.}); T(r.word('i8',13,a),r.t-.1,'MAIEV',150.,.09,'C0E0FF')
S9=r.t; a=r.say('i9',gap=1.1); w=r.word('i9',3,a)
r.cut(a-.1,push(w-a+.1,at('I',9.,182,2.8,54,(0,0,1.)),dict(distance=11.5)),guest=[IL(BX,BY,180,BZ)],act=[dict(who='I',at=-3.,stand=8)],light=CG(b=1.),**{**DEN,'from':6.,'exposure':3.7}); T(a,w-.05,'10,000 YEARS',130.,.09)
r.cut(w-.05,push(r.t-w,at("I's head",1.9,180,.0,42,(0,0,-.05)),dict(distance=1.6)),guest=[IL(BX,BY,180,BZ)],light=[lamp('I',(.5,2.2,.8),(1.4,.5,1.8),5.)],**{**DEN,'exposure':3.4}); r.snd(w+.5,'props/snd/ch2.wav',0)
# freed
S10=r.t; a=r.say('i10',gap=.6); w=r.word('i10',5,a); w2=r.word('i10',10,a); L=w-a+.4
r.cut(a-.1,push(w-a+.1,at('A',17.,60,.6,56,(0,0,4.6)),dict(distance=15.)),guest=[AR(PX,PY,60)]+DM[3:],light=RD('A'),act=[em('A',.2,25)],shake=.5,**PTH)
r.cut(w-.05,push(w2-w,at('I',4.8,20,.8,54,(-1.4,0,1.6)),dict(distance=5.6)) if False else push(w2-w,at('I',5.4,186,.6,52,(0,0,1.4)),dict(distance=4.6)),guest=[IL(BX,BY,180,BZ)],act=[dict(who='I',at=-3.,stand=8),dict(who='I',at=w2-w-.9,stand=0)],light=CG(b=1.)+[lamp('I',(4.,3.8,3.4),(4.,0,2.6),9.)],**{**DEN,'from':6.}); r.snd(w+.2,'props/snd/ch1.wav',2.)
r.cut(w2-.05,push(r.t-w2,at('Y',5.4,186,.0,50,(0,0,1.8)),dict(distance=4.2)),guest=[TY(BX,BY,180,BZ)],light=[lamp('Y',(3.4,3.4,3.8),(1.8,1.2,2.6),8.)],**DEN); T(r.word('i10',11,a)-.1,r.t-.1,'TYRANDE',150.,.09,'C0E0FF')
# the skull
S11=r.t; a=r.say('i11',gap=.7); w=r.word('i11',4,a); w2=r.word('i11',6,a); w3=r.word('i11',17,a)
r.cut(a-.1,push(w-a+.1,at('I',7.,240,1.4,56,(1.8,1.6,1.8)),dict(distance=6.)),guest=[IL(PX,PY,60),dem(0,*pt(PX,PY,60,3.4,-1.6),240),dem(1,*pt(PX,PY,60,3.,1.8),240)],act=[dict(who='I',at=.05,strike='d0'),dict(who='d1',at=.4,strike='I')],light=GRN('I'),shake=.5,**PTH)
r.cut(w-.05,push(w2-w,at('I',5.4,66,.2,50),dict(distance=4.8)),guest=[IL(PX,PY,60),dem(1,*pt(PX,PY,60,-3.,1.8),240)],act=[dict(who='d1',at=-4.,stand=7)],light=GRN('I'),**{**PTH,'from':7.})
r.cut(w2-.05,push(w3-w2,at("I's head",3.,64,-.1,46,(0,0,-.1)),dict(distance=1.7)),guest=[IL(PX,PY,60)],light=[lamp('I',(1.6,8.,1.6),(1.2,.2,1.2),5.)],shake=.6,**PTH); T(r.word('i11',10,a),w3-.05,"GUL'DAN'S SKULL",112.,.09,GR)
r.cut(w3-.05,push(r.t-w3,at('I',7.4,60,-.7,54,(0,0,2.)),dict(distance=5.2)),guest=[ID(PX,PY,60)],act=[em('I',.3,15)],light=GRN('I',1.6)+VI('I',.8),shake=.7,**PTH); r.snd(w3,'props/snd/stab.wav',1.); r.snd(w3+.3,'props/snd/doom.wav',-3.)
# sent away
S12=r.t; a=r.say('i12',gap=.9); w=r.word('i12',7,a)
r.cut(a-.1,push(w-a+.1,at("M's head",4.,126,.0,48,(0,0,-.1)),dict(distance=3.)),guest=[MF(EX,EY,120)],light=GRN('M',.7),**GRV)
g=ID(EX+1.,EY-1.6,300); L=r.t-w+.4
r.cut(w-.05,push(r.t-w,at('M',10.,126,1.6,56,(-1.,0,2.)),dict(distance=9.)),guest=[MF(EX,EY,300),{**g,'place':[*pt(EX,EY,300,3.4,0),0]}],path=[run('I',(0,*pt(EX,EY,300,3.4,0)),(L,*pt(EX,EY,300,3.4+3.*L,0)))],act=[em('M',.1,25)],**GRV); T(w+.2,r.t-.1,'AGAIN',170.,.09)
# forever
S13=r.t; a=r.say('i13',gap=.5); w=r.word('i13',6,a); w2=r.word('i13',9,a); r.end=r.t+2.6
r.cut(a-.1,push(w-a+.1,spot(5462,-3512,1640,250,176,10,58),dict(distance=220)),**GRV)
r.cut(w-.05,push(w2-w,at('Me',5.6,0,.8,54,(1.,0,1.5)),dict(distance=5.)),guest=[g1('Me','Elaran',C2,BX,BY,180,BZ)],light=[lamp('Me',(3.4,2.2,1.),(1.2,1.,2.),7.)],**DEN); T(w,w2-.05,'THE BARROW DEEPS',104.,.09)
r.cut(w2-.05,push(r.end-w2,at('I',7.,0,.6,54,(0,0,1.4)),dict(distance=3.6)),guest=[ID(CX,CY,0,CZ)],light=[lamp('I',(.7,2.6,1.),(1.8,-1.,2.4),7.)],**{**DEN,'exposure':3.8}); r.snd(r.t+.2,'props/snd/ch2.wav',2.); T(r.t+.2,r.end,"DON'T GO ALONE",112.,.09,GR)
music(r,0,S3,'ib',-10,.1,.8); music(r,S3,S5-S3,'ic',-13); music(r,S5,S8-S5,'ib',-10); music(r,S8,S10-S8,'ia',-9); music(r,S10,S12-S10,'ic',-13); music(r,S12,r.end-S12,'ie',-9,.3,1.6)
DK_=[c for c in r.lists['cut'] if c['take']==DEN['take']  and c.get('exposure',0) in (3.9,3.7,3.4,3.8)]
cs=[c['at'] for c in r.lists['cut']]+[r.end]
for c in DK_:
    t0=c['at']; t1=min(x for x in cs if x>t0); g={3.4:1.35,3.8:1.8}.get(c['exposure'],1.95)
    r.top['grade']+=f",eq=gamma={g}:saturation=1.25:contrast=1.08:enable='between(t,{round(t0*24)/24-.015:.3f},{round(t1*24)/24-.025:.3f})'"
r.write()
