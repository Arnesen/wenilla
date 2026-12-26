import sys; sys.path.insert(0,'.')
from deep import *
r=begin('aqt'); T=titles(r)
mus(ya=r'Musical Moments\haunted\haunted01',yb=r'Musical Moments\mystery\mystery05-zone',yc=r'ZoneMusic\AhnQiraj\AhnQirajInteriorCenterRoom1')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
GATE=(-8130,1525); RE='FF5040'; PU='C080FF'; GR='60FF80'; YE='FFD100'; BL='60C0FF'; WH='FFFFFF'
A2=lambda m,**k:{**TK('aq2',m),'exposure':1.6,'hide':['Pippa','Lens','The Prophet Skeram','Obsidian Eradicator','Anubisath Sentinel','Qiraji Brainwasher','Qiraji Mindslayer','Lord Kri','Princess Yauj','Vem',"Emperor Vek'lor","Emperor Vek'nilash",'Viscidus'],**k}
RM=dict(hall=(-8241.,2100.,127.),deep=(-9036.,1832.,-35.),emp=(-9000.,1240.,-108.),pit=(-8557.,2075.,21.))
def B(m,a,l,n='b'): x,y,z=RM[m]; return [m1(f'{n}{j}',i,*pt(x,y,a,f,s),a,sc,z) for j,(i,f,s,sc) in enumerate(l)]
def you(m,a,f=0.,face=0,n=4): x,y,z=RM[m]; return [g1(q,i,t,*pt(x,y,a,f+(1.2 if face else -1.2)*(j//2),(j%2-.5)*2.6+(.6 if j>1 else 0)),(a+face)%360,z,**k) for j,(q,i,t,k) in enumerate((('Me','Maren',C5,dict(without=[0])),('q2','Morgan',C5,dict(without=[0,14])),('q3','Perrin',C5,{}),('q4','Elaran',C2,{}))[:n])]
hit=lambda w,ns=('Me','q2','q3','q4'): [dict(who=n,at=.12*j,strike=w) for j,n in enumerate(ns)]
SK=B('hall',20,[(15345,0,0,1.)]); HL=lambda **k:A2('hall',**{**dict(exposure=1.2),**k})
def row(m,a,k,ids,sp=2.4,row_=4): return B(m,a,[(ids[j%len(ids)],-2.*(j//row_),((j%row_)-(row_-1)/2)*sp+(.8 if (j//row_)%2 else 0),1.) for j in range(k)])
BUGS=row('deep',300,8,(15434,15340)); GD=lambda x,y,z,a: [g1('Me','Maren',C5,x,y,a,z,without=[0]),g1('q2','Morgan',C5,x+1.6,y-1.4,a,z,without=[0,14]),g1('q3','Perrin',C5,x-1.8,y+.6,a,z)]
ST=lambda **k:{**TK('aq','cthun'),'exposure':1.7,'hide':['Pippa','Lens'],**k}
r.t=.2
line(r,T,'y0',.5, sh(0,EYE,dict(distance=44),scene=EY,tt='A GOD',ts=170,tc=PU,tw='god'),
  sh('and',at('b1',10.,300,1.2,56,(0,0,1.)),dict(distance=8.),BUGS,{**A2('deep'),'from':6.},act=[dict(who=f'b{j}',at=.1*j,play='bow') for j in ()]+[em(f'b{j}',.1*j,2) for j in range(8)],tt='EVERYBODY IS PRAYING',ts=94,tw='praying',snd=('bell',-3)))
line(r,T,'y1',.5, sh(0,spot(*GATE,30,100,12,-8,58),dict(distance=84),scene=GAT(),tt="AHN'QIRAJ",ts=140,tw="ahn'qiraj"),
  sh('it',spot(*GATE,24,60,-6,-10,56),dict(distance=46),scene=GAT(minute=1230,exposure=1.5),tt='1,000 YEARS',ts=140,tw='thousand'),
  sh('and',at('b1',12.,300,1.4,56,(-1.,0,1.2)),dict(distance=8.),BUGS,A2('deep'),path=goes(BUGS,300,1.4),tt='STILL INSIDE',ts=136,tc=RE,tw='still'))
line(r,T,'y2',.5, sh(0,at('b0',10.,24,1.,56,(0,0,2.2)),dict(distance=8.),SK,HL(),tt='THE PROPHET',ts=126),
  sh('skeram',at('b0',7.,10,.4,52,(0,0,2.8)),dict(distance=5.6),SK,HL(),tt='SKERAM',ts=170,tc=PU),
  sh('it',at('b0',9.,60,-.4,56,(0,0,2.2)),dict(distance=7.4),SK,HL(),act=[em('b0',.2,1)],tt='"MY GOD WILL WAKE UP"',ts=92,tw='god'),
  sh('and',at("b0's head",4.,20,.1,48,(0,0,-.2)),dict(distance=3.2),SK,HL(),tt='"EVERYBODY WILL DIE"',ts=94,tc=RE,tw='die'),
  sh('he:2',at('b0',9.,16,.4,54,(0,0,2.2)),dict(distance=8.),SK,HL(),act=[em('b0',.1,4)],tt="HE CAN'T WAIT",ts=124))
TR3=B('deep',300,[(15656,0,0,.42),(15657,-1,-3.6,.42),(15658,-1,3.6,.42)]); TR2=B('deep',180,[(15656,1.6,0,.42),(15657,-1.6,-2.8,.42),(15658,-1.6,2.8,.42)])
line(r,T,'y3',.5, sh(0,at('b0',18.,300,1.4,58,(0,0,2.2)),dict(distance=14.),TR3,A2('deep'),tt='THE ROYAL FAMILY',ts=108,tw='royal'),
  sh('three',at('b0',14.,310,.4,56,(0,0,1.4)),dict(distance=11.),TR3,A2('deep'),act=[em(f'b{j}',.2*j,15) for j in range(3)],tt='THREE BIG BUGS',ts=116),
  sh('and',at('b0',10.,240,2.,56,(0,0,.8)),dict(distance=8.4),[TR2[0]]+[dict(g,yaw=(180+180)%360) for g in you('deep',180,5.,n=4)],A2('deep'),act=hit('b0')+[dict(who='b0',at=.7,stand=7)],shake=.4),
  sh('the:2',at('b0',11.,230,2.4,56,(0,0,.4)),dict(distance=8.6),[TR2[0]]+[dict(TR2[1],yaw=30),dict(TR2[2],yaw=330)],{**A2('deep'),'from':6.},act=[dict(who='b0',at=-3.,stand=7),em('b1',.1,7),em('b2',.2,7)],tt='EAT IT',ts=175,tc=RE,tw='eat'))
SAR=B('deep',300,[(15583,0,0,1.8),(15434,-1.5,-3,1),(15434,-1.5,3,1),(15340,-3,-1.5,1),(15340,-3,1.5,1)]); WO=B('deep',60,[(15743,0,0,.9)]); WS=B('deep',60,[(15743,1.6,0,.9),(15743,-1.4,-3.,.4),(15743,-1.4,3.,.4),(15743,-3.,-1.4,.3),(15743,-3.,1.4,.3)])
line(r,T,'y4',.5, sh(0,at('b0',14.,300,1.2,58,(0,0,2.2)),dict(distance=11.),SAR,A2('deep'),tt='SOLDIERS',ts=150,tw='soldiers'),
  sh('and',at('b0',12.,60,1.2,56,(0,0,1.6)),dict(distance=9.),WO,A2('deep'),act=[em('b0',.2,15)],tt='A WORM',ts=160,tw='worm'),
  sh('that',at('b0',15.,64,2.4,58,(0,0,1.2)),dict(distance=12.),WS,A2('deep'),tt='MORE WORMS',ts=140,tc=RE,tw='more'))
VI=lambda sc=.8: B('hall',260,[(15686,0,0,sc)])
IC=lambda b=1.: [lamp('b0',(1.*b,2.4*b,4.4*b),(0,-4.,4.),14.)]
line(r,T,'y5',.5, sh(0,at('b0',19.,260,1.2,58,(0,0,2.8)),dict(distance=16.),VI(),HL(),tt='A GREEN SLIME',ts=120,tc=GR,tw='green'),
  sh('nobody',at('b0',13.,256,.6,54,(0,0,3.6)),dict(distance=10.),VI(),HL(),tt='WHO MADE IT?',ts=126,tw='who'),
  sh('you',at('b0',15.,240,1.4,58,(0,0,1.8)),dict(distance=13.),VI(.7)+[dict(g,yaw=80) for g in you('hall',260,5.4)],HL(),act=hit('b0'),shake=.3,tt="YOU CAN'T STAB IT",ts=108,tc=RE,tw='stab'),
  sh('you:2',at('b0',16.,256,1.,58,(0,0,2.8)),dict(distance=13.),VI(),HL(),light=IC(),tt='FREEZE IT',ts=150,tc=BL,tw='freeze'),
  sh('and',at('b0',14.,250,1.,58,(0,0,2.)),dict(distance=16.),VI(.45),HL(),light=IC(1.4),shake=1.4,tt='BREAK IT',ts=160,tw='break',snd=('boom',0)))
E1=lambda a=260,w=1.9: [g1(f'b{j}',n,P8,*pt(-9000.,1240.,a,0,q),a,-108.,scale=1.1) for j,(n,q) in enumerate((("Emperor Vek'lor",w),("Emperor Vek'nilash",-w)))]
line(r,T,'y6',.5, sh(0,at('b0',19.,258,1.2,58,(-.3,1.9,2.8)),dict(distance=15.),E1(),A2('emp',exposure=2.9),light=FIL('b0') if 0 else [lamp('b0',(1.6,1.4,2.2),(0,-6.,4.),20.)],tt='THE TWIN EMPERORS',ts=100,tw='emperors'),
  sh('one',at('b0',10.,250,-.4,54,(0,0,4.)),dict(distance=7.6),E1()[:1],A2('emp',exposure=2.9),light=[lamp('b0',(1.2,1.6,3.6),(0,-5.,4.),16.)],tt='FEARS ONLY MAGIC',ts=110,tc=BL,tw='magic'),
  sh('and',at('b1',10.,270,-.4,54,(0,0,4.)),dict(distance=7.6),E1()[1:],A2('emp',exposure=2.9),light=[lamp('b1',(3.4,2.,1.),(0,-5.,4.),16.)],tt='FEARS ONLY STEEL',ts=110,tw='steel'))
line(r,T,'y7',.5, sh(0,at('b0',17.,260,.6,58,(-.3,1.7,2.8)),dict(distance=13.),E1(260,1.6),A2('emp',exposure=2.9),light=[lamp('b0',(1.,3.4,1.4),(0,-5.,3.),20.)],tt='THEY HEAL',ts=150,tc=GR,tw='heal'),
  sh('because',spot(-9000,1240,-100,46,60,6,58),dict(distance=36.),scene=A2('emp',exposure=2.6),tt='LOVE = BOSS MECHANIC',ts=92,tc='FF80C0',tw='love'))
line(r,T,'y8',.55, sh(0,spot(-9000,1240,-99,40,240,8,58),dict(distance=30.),scene=A2('emp',exposure=2.6),tt='ONE DOOR LEFT',ts=120,tw='one'),
  sh('there:2~-.5',spot(-8579,1986,106,40,217,2,56),dict(distance=30.),scene=EY,shake=.5,tt='AN EYE',ts=180,tc=PU,tw='eye',snd=('boom',0)))
line(r,T,'y9',.5, sh(0,EYE,dict(distance=46),scene=EY,tt="C'THUN",ts=180,tc=PU,tw="c'thun"),
  sh('everything',at('b0',13.,20,1.,56,(0,0,2.2)),dict(distance=11.),SK,HL(minute=1260),tt='MADE FOR HIM',ts=126,tw='made'),
  sh('the',at('b0',14.,305,1.,56,(0,0,1.8)),dict(distance=12.),TR3,A2('deep'),tt='THE BUGS',ts=150),
  sh('the:2',at('b0',12.,300,1.,56,(0,0,2.2)),dict(distance=10.),SAR,A2('deep'),tt='THE SOLDIERS',ts=130),
  sh('the:3',at('b0',17.,258,.6,58,(-.3,1.9,2.8)),dict(distance=14.),E1(),A2('emp',exposure=2.9),light=[lamp('b0',(1.6,1.4,2.2),(0,-6.,4.),20.)],tt='THE KINGS',ts=140))
SX,SY,SZ=-8571.,1990.,-98.
line(r,T,'y10',.5, sh(0,spot(-8579,1986,104,34,217,6,56),dict(distance=26.),scene=EY,shake=.4),
  sh('he',EYE,dict(distance=36),scene=EY,shake=1.2,tt='HE EATS YOU',ts=140,tc=RE,tw='eats'),
  sh('and:2',spot(-8562,2037,-68,28,40,8.,62),dict(distance=20.),scene=ST(),light=[],tt='HIS STOMACH',ts=136,tc=GR,tw='stomach'),
  sh('with',at('Me',8.,40,1.,56,(0,0,1.4)),dict(distance=6.6),GD(SX,SY,SZ,40),ST(),act=[em('q2',.2,3),em('q3',.4,6)],light=[lamp('Me',(1.6,2.6,1.),(1.,1.,3.),10.)],tt='WITH YOUR FRIENDS',ts=104,tw='friends'))
VC=[g1(q,i,t,*pt(GX,GY,0,f,s),0,**k) for q,i,t,f,s,k in (('Me','Maren',C5,1.,0,dict(without=[0])),('q2','Morgan',C5,-.6,-1.6,dict(without=[0,14])),('q3','Perrin',C5,-.6,1.6,{}),('q4','Elaran',C2,-2.,.6,{}))]
line(r,T,'y11',.55, sh(0,at('Me',9.,0,.8,56,(0,0,1.6)),dict(distance=7.4),VC,GAT(),act=[em(g['who'],.1*j,4) for j,g in enumerate(VC)],tt='YOU BEAT HIM',ts=130),
  sh('but',spot(-8579,1986,112,58,217,-2,50),dict(distance=50),scene=EY,tt='ONLY THE PART',ts=126,tw='part'),
  sh('that:2',EYE,dict(distance=38),scene=EY,shake=.3,tt='STICKING OUT OF THE FLOOR',ts=84,tc=PU,tw='sticking'),end=lambda r:r.t+1.7)
music(r,0,20,'ya',-10,.1,1.); music(r,20,38,'yb',-11); music(r,58,r.end-58,'yc',-10,.6,1.6)
r.write()
