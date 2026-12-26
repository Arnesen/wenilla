import sys; sys.path.insert(0,'.')
from deep import *
r=begin('jaina'); T=titles(r)
mus(ja=r'Musical Moments\haunted\haunted01',jb=r'Musical Moments\battle\battle04',jc=r'Musical Moments\Sacred\Sacred02',jd=r'Musical Moments\gloomy\gloomy02')
fx(bell=r'Doodad\BellTollAlliance',boom=r'Doodad\BellTollAlliance')
YE='FFD100'; BL='60C0FF'; RE='FF5040'; GR='60FF80'; WH='FFFFFF'
TM=lambda **k:{**HOLD,'exposure':1.1,'minute':720,**k}; EV=dict(minute=1130,exposure=1.2); NI=dict(minute=1230,exposure=1.5)
J=lambda x,y,yaw,z=0: g1('J','Lady Jaina Proudmoore',P7,x,y,yaw,z); D=lambda x,y,yaw,z=0: m1('D',2974,x,y,yaw,1.,z); TH=lambda x,y,yaw,z=0: g1('T','Thrall',P10,x,y,yaw,z)
MA=lambda j,x,y,yaw: m1(f'm{j}',(2994,2980,2984)[j%3],x,y,yaw)
QX,QY=-3680.,-4480.   # the grass inside the walls of Theramore
KEEP=spot(-3732,-4423,55,120,120,14,60); TOWN=spot(-3732,-4423,55,160,300,20,60); QUAY=spot(-3990,-4560,14,80,60,8,60); PIER=spot(-3900,-4600,20,110,240,10,60); SHIP=spot(-3977,-4582,12,70,320,10,60)
r.t=.2
line(r,T,'b0',.5, sh(0,at('J',5.,244,.1,50,(0,0,1.6)),dict(distance=3.8),[J(QX,QY,240)],TM(**EV),light=BLU('J',.5),tt='JAINA PROUDMOORE',ts=108,tc=BL),
  sh('father',at('D',5.4,244,.1,50,(0,0,1.7)),dict(distance=4.2),[D(QX,QY,240)],TM(**EV),tt='LET HER FATHER DIE',ts=100,tc=RE,tw='die',snd=('bell',-3)),
  sh('and',TOWN,dict(distance=130,angle=290),scene=TM(**EV),tt='EVERYBODY KNOWS',ts=112,tw='everybody'))
line(r,T,'b1',.5, sh(0,at('D',9.,242,.4,54,(0,0,1.8)),dict(distance=7.),[D(QX,QY,240)]+ranks(6,*pt(QX,QY,240,-3.,0),240,MA),TM(),tt='THE ADMIRAL',ts=136,tw='admiral'),
  sh('daelin',at("D's head",2.8,244,.04,46,(0,0,-.05)),dict(distance=2.2),[D(QX,QY,240)],TM(),tt='DAELIN PROUDMOORE',ts=104),
  sh('and',SHIP,dict(distance=58),scene=TM(**NI),shake=.7,light=[],tt='THEY TOOK HIS SON',ts=106,tc=RE,tw='son'))
line(r,T,'b2',.5, sh(0,at('D',5.,330,.1,50,(0,0,1.7)),dict(distance=4.),[D(QX,QY,240)],TM(**NI),light=WRM('D',.6),tt='HE HATED THEM',ts=122,tc=RE,tw='hated'),
  sh('forever',at("D's head",2.6,240,.02,44,(0,0,-.05)),dict(distance=2.1),[D(QX,QY,240)],TM(**NI),light=WRM('D',.8),tt='FOREVER',ts=160,tc=RE))
JT=lambda: [J(*pt(BX,BY,90,0,1.),90)]+[TH(*pt(BX,BY,90,0,-1.),90)]
line(r,T,'b3',.5, sh(0,at('J',5.4,214,.2,50,(0,0,1.6)),dict(distance=4.2),[J(WX,WY,210)],SNW(minute=720)),
  sh('and',at('T',5.6,30,.2,50,(0,0,1.8)),dict(distance=4.4),[TH(EX:=2250.,EY:=-2550.,30)],GRV,tt='SHE MET AN ORC',ts=118,tc=GR,tw='orc'),
  sh('and:2',fr('J',90,8.,0,.4,54,1.7,ls=-1.),dict(distance=6.4),JT(),BUR(minute=1150),tt='SAVED THE WORLD',ts=110,tw='saved'))
line(r,T,'b4',.5, sh(0,fr('J',210,8.,0,.4,54,1.7,ls=-1.),dict(distance=6.8),[J(*pt(WX,WY,210,0,1.),210),TH(*pt(WX,WY,210,0,-1.),210)],SNW(minute=720),act=[em('J',.3,1),em('T',.6,2)],tt='A DEAL',ts=160,tw='deal'),
  sh('he',spot(1600,-4400,60,120,200,14,60),dict(distance=96),scene=HOLD,tt='THE RED LAND',ts=122,tc=RE,tw='red'),
  sh('she',KEEP,dict(distance=100),scene=TM(),tt='AN ISLAND',ts=146,tc=BL,tw='island'),
  sh('and:2',at('J',8.,244,.4,54,(0,0,1.7)),dict(distance=6.4),[J(QX,QY,240)]+ranks(4,*pt(QX,QY,240,-2.4,0),240,MA),TM(),tt='PEACE',ts=170,tc=WH,tw='peace'))
line(r,T,'b5',.55, sh(0,QUAY,dict(distance=62),scene=TM(**EV),tt='A FLEET',ts=160,tw='fleet'),
  sh('it',at('D',4.6,244,.0,48,(0,0,1.7)),dict(distance=3.5),[D(QX,QY,240)]+ranks(6,*pt(QX,QY,240,-3.,0),240,MA),TM(**EV),tt='IT WAS DAD',ts=140,tc=YE,tw='dad',snd=('bell',-3)))
FA=lambda: [J(*pt(QX,QY,240,-1.3,0),240),D(*pt(QX,QY,240,1.3,0),60)]
line(r,T,'b6',.5, sh(0,fr('J',240,8.4,90,.5,54,1.6,lf=1.3),dict(distance=7.),FA(),TM(**EV)),
  sh('living',at('T',9.,30,.6,54,(0,0,1.8)),dict(distance=7.),[TH(DX,DY,30)]+ranks(6,*pt(DX,DY,30,-3.,0),30,orc),DRA(),act=[em('T',.3,3)],tt='THE NEIGHBOURS',ts=116,tc=GR,tw='next'))
line(r,T,'b7',.5, sh(0,at('m1',11.,240,1.2,56,(0,0,1.7)),dict(distance=8.6),R7:=ranks(9,QX,QY,240,MA),TM(),path=goes(R7,240,2.),tt='HE TOOK HER TOWN',ts=106,tw='took'),
  sh('and',at('m0',11.,8,1.4,56,(0,2.,1.4)),dict(distance=9.),ranks(6,*pt(BX,BY,90,-2.,0),90,lambda j,x,y,yaw:m1(f'm{j}',2994,x,y,yaw))+[dict(g,yaw=270) for g in ranks(6,*pt(BX,BY,90,2.,0),90,orc)],BUR(),act=[dict(who=f'm{j}',at=.1*j,strike=f'o{j}') for j in range(3)]+[dict(who=f'o{j}',at=.2+.1*j,strike=f'm{j}') for j in range(3)],shake=.7,tt='WAR. AGAIN.',ts=140,tc=RE,tw='war'))
TJ=lambda a=240: [J(*pt(QX,QY,a,-1.4,0),a),TH(*pt(QX,QY,a,1.4,0),a+180)]
line(r,T,'b8',.5, sh(0,fr('J',240,8.8,90,.5,54,1.7,lf=1.4),dict(distance=7.6),TJ(),TM(**NI),act=[em('T',.4,25)]),
  sh('did',at("T's head",3.4,62,.06,46,(0,0,-.05)),dict(distance=2.7),[TJ()[1]],TM(**NI),light=WRM('T',.6),tt='"DID YOU DO THIS?"',ts=106,tc=GR),
  sh('and:3',at("J's head",2.6,238,.04,46,(0,0,-.05)),dict(distance=2.),[TJ()[0]],TM(**NI),light=BLU('J',.7),act=[em('J',.3,274)],tt='"NO."',ts=170,tc=BL,tw='no'))
line(r,T,'b9',.5, sh(0,fr('J',240,7.6,90,.3,54,1.7,lf=1.4),dict(distance=6.8),TJ(),TM(**NI),tt='SHE HELPED HIM',ts=118,tw='helped'),
  sh('please',at('J',4.4,244,.1,48,(0,0,1.6)),dict(distance=3.4),[J(QX,QY,240)],TM(**NI),light=BLU('J',.7),act=[em('J',.0,20)],tt='"NOT MY PEOPLE"',ts=112,tc=BL,tw='people'))
OA=ranks(10,QX,QY,240,orc)
line(r,T,'b10',.5, sh(0,at('o1',12.,240,1.2,56,(0,0,1.7)),dict(distance=9.),OA,TM(**NI),path=lambda L:[dict(p,how='run') for p in goes(OA,240,5.)(L)],shake=.5,tt='THE ORCS WENT IN',ts=106,tc=RE,tw='orcs'),
  sh('and',at('D',7.,250,1.,54,(0,0,1.2)),dict(distance=5.4),[D(QX,QY,240)],TM(**NI),act=[dict(who='D',at=.5,stand=7)],tt='HE FELL',ts=160,tc=RE,tw='fell',snd=('boom',-1)),
  sh('right',at('D',6.,280,3.6,54,(0,0,.2)),dict(distance=5.2),[D(QX,QY,240),J(*pt(QX,QY,240,2.4,0),60)],{**TM(**NI),'from':6.},act=[dict(who='D',at=-3.,stand=7),dict(who='J',at=-3.,stand=8)],light=BLU('J',.5),tt='ON HER ISLAND',ts=122,tc=BL,tw='island'),end=lambda r:r.t+.5)
line(r,T,'b11',.6, sh(0,at('T',9.,242,.6,54,(0,0,1.8)),dict(distance=7.),[TH(QX,QY,240)]+ranks(6,*pt(QX,QY,240,-3.,0),240,orc),TM(**NI),light=WRM('T',.7),tt='BURN IT?',ts=150,tc=RE,tw='burned'),
  sh('but',at('T',5.,244,.0,48,(0,0,1.9)),dict(distance=4.),[TH(QX,QY,240)],TM(**NI),light=WRM('T',.6),tt='HE KEPT HIS WORD',ts=112,tc=GR,tw='kept'),
  sh('and:2',at('T',7.,56,1.,56,(0,0,1.8)),dict(distance=12.),[TH(QX,QY,240)],TM(**EV),path=goes([TH(QX,QY,240)],240,2.2),tt='HE WALKED AWAY',ts=116,tw='walked'))
line(r,T,'b12',.6, sh(0,KEEP,dict(distance=96,angle=128),scene=TM(),tt='THERAMORE',ts=140,tc=BL,tw='theramore'),
  sh('and',spot(-3688,-4500,22,40,120,8,60),dict(distance=30),scene=TM(**EV),tt='SO QUIET',ts=150,tw='quiet'))
line(r,T,'b13',.6, sh(0,at('D',6.,244,.2,50,(0,0,1.7)),dict(distance=4.8),[D(QX,QY,240)],TM(**EV),tt='HE WAS WRONG',ts=126,tw='wrong'),
  sh('but',at('J',7.,64,.6,54,(0,0,1.6)),dict(distance=10.),[J(QX,QY,240)],TM(**EV),tt='STILL HER DAD',ts=126,tc=YE,tw='dad'),end=lambda r:r.t+2.)
music(r,0,26,'ja',-10,.1,1.); music(r,26,28,'jd',-10); music(r,54,14,'jb',-14); music(r,68,r.end-68,'jc',-10,.6,2.)
r.write()
