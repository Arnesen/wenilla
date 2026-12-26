import sys; sys.path.insert(0,'.')
from epic import *
r=begin('hyjal'); T=titles(r)
mus(ha=r'Musical Moments\battle\battle06',hb=r'Musical Moments\battle\battle02',hc=r'Musical Moments\angelic\angelic01',he=r'Musical Moments\Sacred\sacred02')
fx(bell=r'Doodad\G_HornofEcheyakee',wis=r'Event Sounds\Wisp\WispReady1',wis2=r'Event Sounds\Wisp\WispYes1',bell2=r'Doodad\BellTollHorde',stab=r'Doodad\BellTollAlliance',doom=r'Creature\DoomGuard\DoomGuardAggroA')
BL_='60C0FF'; RE='FF5040'
# hook
r.t=.2; a=r.say('h0',gap=.5); w=r.word('h0',11,a)
r.cut(0,push(w+.05,at('A',19.,60,-.6,54,(0,0,5.)),dict(distance=14.)),guest=[AR(PX,PY,60)]+ranks(5,PX,PY,60,dem,sp=5.,back=4.5,row=3),act=[em('A',.4,15)],light=RD('A'),shake=.3,**PTH)
r.cut(w-.05,push(r.t-w,at('w0',4.2,120,.4,50,(0,0,1.1)),dict(distance=2.9)),guest=wisps(4,EX,EY,1.6,20),light=BLU('w0',.8,(0,0,1.4),5.),**NIG)
T(.1,w-.1,'THE BIGGEST BATTLE',100.,.09); T(w,r.t-.1,'WON BY THESE',122.,.09,BL_)
# archimonde
S1=r.t; a=r.say('h1',gap=.45); w=r.word('h1',7,a); w2=r.word('h1',14,a)
r.cut(a-.1,push(w-a+.1,at("A's head",9.,66,-1.,46,(0,0,-.3)),dict(distance=6.6)),guest=[AR(PX,PY,60)],light=RD('A'),**PTH); T(r.word('h1',3,a),w,'ARCHIMONDE',128.,.09,RE)
r.cut(w-.05,push(w2-w,at('A',22.,48,1.,56,(0,0,4.6)),dict(distance=17.)),guest=[AR(PX,PY,60)]+ranks(8,PX,PY,60,dem,sp=5.,back=4.5,row=4),act=[em('A',.3,25)],light=RD('A'),**PTH)
r.cut(w2-.05,push(r.t-w2,spot(270,350,85,340,205,25,55),dict(angle=194,distance=290)),minute=1110,shake=.8,**OUT); T(w2+.3,r.t-.1,'ONE SPELL',140.,.09); r.snd(w2,'props/snd/stab.wav',-1)
# the tree
a=r.say('h2',gap=.45); w=r.word('h2',7,a); w2=r.word('h2',13,a); L=w-a+.4; g=AR(PX-6,PY-10.,60)
r.cut(a-.1,push(w-a+.1,at('A',18.,64,1.4,56,(0,0,4.6)),dict(distance=20.)),guest=[g],path=[go(g,60,3.4*L,L)],light=RD('A'),shake=.4,**PTH)
r.cut(w-.05,push(w2-w,TREE,spot(5462,-3512,1700,270,184,34,58)),**GRV); T(r.word('h2',10,a),w2-.05,'THE WORLD TREE',108.,.09,'60FF80')
r.cut(w2-.05,push(r.t-w2,at('A',24.,270,2.,56,(0,0,6.)),dict(distance=18.)),guest=[AR(HX,HY,90)],light=RD('A'),**GRV); T(w2+.2,r.t-.1,'THE WORLD ENDS',106.,.09,RE)
# three armies
S3=r.t; a=r.say('h3',gap=.45); w=r.word('h3',6,a); w2=r.word('h3',7,a); w3=r.word('h3',8,a); w4=r.word('h3',11,a)
r.cut(a-.1,push(w-a+.1,at('Y',12.,180,2.4,56,(1.5,0,1.8)),dict(distance=9.5)),guest=[TY(HX,HY,180),JA(HX,HY+3.6,180),TL(HX,HY-3.6,180)]+ranks(8,HX,HY,180,elf,back=3.2),**GRV); T(a,w-.05,'THREE ARMIES',122.,.09)
r.cut(w-.05,push(w2-w,at('J',7.,180,.4,54,(.8,0,1.5)),dict(distance=6.)),guest=[JA(HX,HY,180)]+ranks(8,HX,HY,180,man),act=[em(f'g{j}',.05*j,15) for j in range(8)],**GRV); T(w,w2-.03,'HUMANS',150.,.09,'FFFFFF')
r.cut(w2-.05,push(w3-w2,at('T',7.,180,.4,54,(.8,0,1.6)),dict(distance=6.)),guest=[TL(HX,HY,180)]+ranks(8,HX,HY,180,orc),act=[em(f'o{j}',.05*j,15) for j in range(8)],**GRV); T(w2,w3-.03,'ORCS',150.,.09,RE)
r.cut(w3-.05,push(w4-w3,at('Y',7.,180,.4,54,(.8,0,1.6)),dict(distance=5.6)),guest=[TY(HX,HY,180)]+ranks(8,HX,HY,180,elf),**GRV); T(w3,w4-.05,'NIGHT ELVES',130.,.09,'C0A0FF')
r.cut(w4-.05,push(r.t-w4,at('J',7.6,180,.3,52,(0,-1.1,1.6)),dict(distance=6.6)),guest=[JA(HX,HY,240),TL(HX,HY-2.2,120)],gaze=[look('J','T'),look('T','J')],**GRV)
# the plan
S4=r.t; a=r.say('h4',gap=.5); w=r.word('h4',4,a); w2=r.word('h4',9,a); w3=r.word('h4',15,a)
r.cut(a-.1,push(w-a+.1,at("A's head",8.,54,-.8,46,(0,0,-.3)),dict(distance=6.6)),guest=[AR(PX,PY,60)],light=RD('A'),**PTH)
CN=[MF(HX,HY,180),TY(HX-1.2,HY+2.4,210),JA(HX-3.2,HY+1.5,330),TL(HX-3.2,HY-1.6,30)]
r.cut(w-.05,push(w2-w,at('M',10.4,172,1.6,56,(-1.2,0,2.4)),dict(distance=8.8)),guest=CN,act=[em('M',.2,1)],**GRV); T(w+.2,w2-.05,'A PLAN',150.,.09)
r.cut(w2-.05,push(w3-w2,at("J's head",2.6,170,.04,44,(0,0,-.05)),dict(distance=2.)),guest=[JA(HX,HY,180)],**GRV)
r.cut(w3-.05,push(r.t-w3,at("M's head",3.6,186,.0,46,(0,0,-.05)),dict(distance=2.7)),guest=[MF(HX,HY,180)],**GRV); T(r.word('h4',20,a)-.1,r.t-.1,'BE SLOW',150.,.09)
# jaina
S5=r.t; a=r.say('h5',gap=.5); w=r.word('h5',8,a); JX,JY=PX,PY
DF_=[{**dem(j,*pt(JX,JY,60,7.+3.*(j//3),-4.+4.*(j%3)),240)} for j in range(5)]
r.cut(a-.1,push(w-a+.1,at('J',8.4,246,1.8,56,(1.8,1.2,1.6)),dict(distance=7.)),guest=[JA(JX,JY,60)]+[man(j,*pt(JX,JY,60,2.6,-4.+2.7*j),60) for j in range(4)]+DF_,act=[dict(who='J',at=.3,cast=116,takes=2.)]+[dict(who=f'g{j}',at=.3+.4*j,strike=f'd{j%3}') for j in range(4)]+[dict(who=f'd{j}',at=.6+.5*j,strike=f'g{j}') for j in range(3)],light=BLU('J'),shake=.35,**PTH); T(a+.3,w-.05,'FIRST, JAINA',118.,.09,'FFFFFF')
r.cut(w-.05,push(r.t-w,at('d1',8.6,64,1.2,56,(0,0,1.8)),dict(distance=6.8)),guest=[{**dem(j,*pt(JX,JY,60,-2.-2.6*(j//3),-3.4+3.4*(j%3)),60)} for j in range(6)]+[man(j,*pt(JX,JY,60,1.2+.9*(j%2),-3.+2.*j),240) for j in range(4)],act=[fall(f'g{j}',-4.) for j in range(4)],light=RD('d1'),**{**PTH,'from':7.}); T(w+.1,r.t-.1,'UNTIL THEY COULD NOT',92.,.09,RE); r.snd(w,'props/snd/bell2.wav',-4)
# thrall
a=r.say('h6',gap=.5); w=r.word('h6',5,a)
r.cut(a-.1,push(w-a+.1,at('T',8.,246,1.6,56,(1.8,1.,1.6)),dict(distance=6.6)),guest=[TL(JX,JY,60)]+[orc(j,*pt(JX,JY,60,2.6,-4.+2.7*j),60) for j in range(4)]+DF_,act=[dict(who='T',at=.1,strike='d1')]+[dict(who=f'o{j}',at=.1+.3*j,strike=f'd{j%3}') for j in range(4)],light=WMM('T'),shake=.4,**PTH); T(a+.2,w-.05,'THEN THRALL',122.,.09)
r.cut(w-.05,push(r.t-w,at('A',17.,64,.6,56,(0,0,3.6)),dict(distance=13.)),guest=[AR(JX,JY,60,2.8)]+[orc(j,*pt(JX,JY,60,4.4+1.2*(j%2),-4.+2.6*j),240) for j in range(4)],act=[fall(f'o{j}',-4.) for j in range(4)],light=RD('A'),shake=.4,**{**PTH,'from':7.}); T(w+.1,r.t-.1,'UNTIL THEY COULD NOT',92.,.09,RE); r.snd(w,'props/snd/bell2.wav',-4)
# the elves
S7=r.t; a=r.say('h7',gap=.6); w=r.word('h7',4,a); w2=r.word('h7',10,a)
r.cut(a-.1,push(w-a+.1,at('Y',9.,190,1.2,56,(1.2,0,1.8)),dict(distance=7.4)),guest=[TY(HX,HY,180)]+[elf(j,*pt(HX,HY,180,.4,(-3.6,-1.9,1.9,3.6)[j]),180) for j in range(4)]+[AR(HX-15,HY,0)],**GRV)
g=AR(HX-9,HY,0); L=w2-w+.4
r.cut(w-.05,push(w2-w,at('A',19.,196,3.,58,(3.,0,4.4)),dict(distance=16.)),guest=[g]+[elf(j,HX-9+3.*(1+j//2),HY+(2.6 if j%2 else -2.6),180) for j in range(8)],path=[go(g,0,3.6*L,L)],act=[dict(who=f'e{j}',at=.3+.45*(j//2),stand=7) for j in range(8)],light=RD('A'),shake=.5,**GRV)
r.cut(w2-.05,push(r.t-w2,at('A',22.,262,1.6,56,(0,0,6.)),dict(distance=15.)),guest=[AR(HX,HY,90)],act=[em('A',.5,25)],light=GRN('A',1.4,(3.,0,8.),18.),shake=.4,**GRV); T(w2+.5,r.t-.1,'HE TOUCHED IT',116.,.09,RE); r.snd(w2,'props/snd/doom.wav',-3)
# the horn
a=r.say('h8',gap=1.1); w=r.word('h8',3,a)
r.cut(a-.1,push(w-a+.1,at('M',15.,262,2.6,56,(0,3.,3.4)),dict(distance=13.)),guest=[MF(HX,HY-11,90),AR(HX,HY+2,90)],**GRV)
r.cut(w-.05,push(r.t-w,at("M's head",4.2,276,.0,48,(0,0,-.2)),dict(distance=2.7)),guest=[MF(HX,HY-11,270)],act=[em('M',.3,15)],light=GRN('M',.8),**GRV); r.snd(r.t-1.5,'props/snd/bell.wav',1.); T(r.t-1.4,r.t-.05,'THE HORN',150.,.09,'60FF80')
# they came
S9=r.t; a=r.say('h9',gap=.6); w=r.word('h9',3,a); w2=r.word('h9',8,a); w3=r.word('h9',11,a)
W=wisps(22,EX,EY,9.,0); L=w-a+.5
r.cut(a-.1,push(w-a+.1,at('w0',10.,120,1.6,54,(0,0,1.4)),dict(distance=8.)),guest=W,path=[go(g,120,2.6*L,L) for g in W],**NIG)
W=wisps(28,HX-14,HY,9.,40); L=w2-w+.4
r.cut(w-.05,push(w2-w,spot(HX-14,HY,1600,18,180,3,58) if False else at('w0',15.,176,4.,58,(3.,0,1.)),dict(distance=12.)),guest=W,path=[go(g,0,4.*L,L) for g in W],**{**GRV,'minute':1140,'exposure':1.3})
W=wisps(34,HX,HY,14.,80); L=w3-w2+.4
r.cut(w2-.05,push(w3-w2,at('w0',26.,180,9.,58,(4.,0,0)),dict(distance=22.,height=12.)),guest=W,path=[go(g,0,4.*L,L) for g in W],**{**GRV,'minute':1140,'exposure':1.3}); T(w2,w3-.05,'THOUSANDS',140.,.09,BL_)
r.cut(w3-.05,push(r.t-w3,at('e0',4.6,130,.5,50,(.7,0,1.2)),dict(distance=3.4)),guest=[{**elf(1,EX,EY,120),'who':'e0'}]+wisps(5,EX+.2,EY+1.7,1.2,30),act=[dict(who='e0',at=-3.,stand=8)],light=BLU('e0',.9,(.4,1.4,1.2),6.),**{**NIG,'from':6.}); T(r.word('h9',17,a),r.t-.1,'A SOUL',150.,.09,BL_)
# they held on
S10=r.t; a=r.say('h10',gap=.8); w=r.word('h10',5,a); w2=r.word('h10',10,a); w3=r.word('h10',15,a)
W=wisps(16,HX,HY,16.,0,(1.6,2.4,3.4))
def close(W,T_,k=.75): return [run(g['who'],(0,*g['place'][:2]),(T_,g['place'][0]*(1-k)+HX*k,g['place'][1]*(1-k)+HY*k)) for g in W]
r.cut(a-.1,push(w-a+.1,at('A',25.,180,3.,58,(0,0,4.4)),dict(distance=21.)),guest=[AR(HX,HY,180)]+W,path=close(W,w-a+.3),**{**GRV,'minute':1140,'exposure':1.3})
W2=wisps(30,HX,HY,4.4,20,(1.6,2.8,4.2,5.4))
r.cut(w-.05,push(w2-w,at('A',18.,190,1.2,54,(0,0,5.)),dict(distance=13.)),guest=[AR(HX,HY,180)]+W2,act=[em('A',.4,15)],light=BLU('A',2.,(-4.,0,6.),16.),shake=.4,**{**GRV,'minute':1140,'exposure':1.3})
r.cut(w2-.05,push(w3-w2,at("A's head",8.,184,-.8,46,(0,0,-.3)),dict(distance=5.6)),guest=[AR(HX,HY,180)]+W2,light=BLU('A',3.,(-4.,0,8.),16.),shake=.6,**{**GRV,'minute':1140,'exposure':1.3})
r.cut(w3-.05,push(r.t-w3,at('A',16.,180,1.,56,(0,0,4.6)),dict(distance=24.)),guest=[AR(HX,HY,180)]+W2,act=[dict(who='A',at=.25,stand=7)],light=[lamp('A',(26.,30.,40.),(-3.,0,5.),40.)],shake=1.,**{**GRV,'minute':1140,'exposure':1.9}); r.snd(w3,'props/snd/stab.wav',2.); T(w3+.1,r.t-.1,'LET GO',170.,.09,'FFFFFF')
# the cost
S11=r.t; a=r.say('h11',gap=.6); w=r.word('h11',3,a); w2=r.word('h11',7,a)
r.cut(a-.1,push(w-a+.1,at('A',11.,190,3.,54,(0,0,.8)),dict(distance=8.)),guest=[AR(HX,HY,180)],act=[fall('A',-4.)],**{**GRV,'from':7.})
r.cut(w-.05,push(w2-w,spot(5462,-3512,1640,230,180,0,58),dict(distance=260)),**{**GRV,'minute':1110,'exposure':1.35})
r.cut(w2-.05,push(r.t-w2,at('Y',6.,180,.4,52,(0,.9,1.8)),dict(distance=4.8)),guest=[TY(HX,HY,180),MF(HX+.4,HY+2.4,190)]+ranks(4,HX,HY,180,elf,back=2.6),act=[em('Y',.6,2)],**GRV); T(r.word('h11',12,a),r.t-.1,'LIVING FOREVER',108.,.09)
# you
a=r.say('h12',gap=.4); w=r.word('h12',7,a); r.end=r.t+2.2; YU=lambda x,y,yaw: g1('Me','Elaran',C2,x,y,yaw)
r.cut(a-.1,push(w-a+.1,at('Me',5.4,196,1.2,56,(1.,0,1.9)),dict(distance=7.4,height=1.8)),guest=[YU(HX,HY,20)],path=[go(YU(HX,HY,20),20,2.6*(w-a+.5),w-a+.5)],**GRV)
r.cut(w-.05,push(r.end-w,at('w0',6.6,150,.3,50,(.8,-.6,1.5)),dict(distance=5.2)),guest=[YU(HX+1.9,HY-1.4,140)]+wisps(1,HX,HY,.1,0,(1.,)),gaze=[look('Me',tilt=-6.)],act=[em('Me',r.word('h12',15,a)-w,2)],light=BLU('w0',.8,(0,0,1.4),4.),**{**GRV,'minute':1140,'exposure':1.4})
T(r.word('h12',15,a),r.end,'SAY THANK YOU',116.,.09,BL_)
music(r,0,S3,'ha',-12,.1,.6); music(r,S3,S9-S3,'hb',-13); music(r,S9,S11-S9,'hc',-9); music(r,S11,r.end-S11,'he',-9,.4,1.6)
r.snd(r.end-1.5,'props/snd/wis2.wav',2.)
r.write()
