import sys; sys.path.insert(0,'.')
from deep import *
r=begin('wind'); T=titles(r)
mus(wa=r'Musical Moments\haunted\haunted01',wb=r'Musical Moments\battle\battle06',wc=r'Musical Moments\gloomy\gloomy02',wd=r'Musical Moments\Sacred\Sacred01')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance')
RE='FF6030'; BL='90D0FF'; GO='FFD060'
SX,SY,SZ=-6158.,1781.,29.; SY_=235
WI=O2('wind',exposure=2.4,hide=['Pippa','Lens','Highlord Demitrian']); WN=O2('wind',exposure=1.3,hide=['Pippa','Lens','Highlord Demitrian'])
TH=lambda x=SX,y=SY,yaw=SY_,z=SZ,sc=.25: m1('T',14992,x,y,yaw,sc,z)
TS=lambda x=WX,y=WY,yaw=200,sc=.25: m1('T',14992,x,y,yaw,sc)
DE=lambda x=SX,y=SY,yaw=SY_: m1('D',14395,x,y,yaw,1.,SZ)
PIT=(838.,-831.); RX={**RAG,'exposure':1.05,'hide':['Majordomo Executus','Flamewaker Elite','Flamewaker Healer','Lens','Pippa']}
RG=lambda yaw=90,z=-231.: g1('R','Ragnaros',P8,*PIT,yaw,z,scale=.6)
GA=lambda x,y,yaw=60: m1('G',12110,x,y,yaw,1.); GE=lambda x,y,yaw=60: m1('B',12129,x,y,yaw,1.)
SKY=lambda w='T',b=1.: []
r.t=.2
a=line(r,T,'w0',.45, sh(0,at('T',30.,SY_-6,1.6,54,(0,0,6.)),dict(distance=22.),[TH()],WN,tt='A PRINCE',ts=150,tc=BL,tw='prince',te=1.4),
  sh('he',at('T',19.,SY_+6,2.,48,(0,0,7.4)),dict(distance=15.),[TH()],WN,tt='INSIDE A SWORD',ts=124,tc=GO,snd=('bell',-4)))
r.add('picture',at=r.word('w0','sword',a),until=r.word('w0','he',a)-.05,file='../props/item/fury.png',x=.5,y=.2,width=.26)
line(r,T,'w1',.5, sh(0,at('T',30.,208,1.6,54,(0,0,6.)),dict(distance=23.),[TS()],SNW(minute=720,exposure=.95),tt='THUNDERAAN',ts=130,tc=BL,tw='thunderaan'),
  sh('the',at("T's head",10.,194,-.3,48,(0,0,-.4)),dict(distance=8.),[TS()],SNW(minute=720,exposure=.95),tt='PRINCE OF AIR',ts=126,tc=BL),
  sh('he',spot(5462,-3512,1660,300,178,20,58),dict(distance=250),scene=GRV))
FI=lambda j,x,y,yaw: m1(f'f{j}',12231,x,y,yaw,1.)
AI=lambda j,x,y,yaw: m1(f'a{j}',8716,x,y,yaw,1.)
WAR_=[FI(j,*pt(BX,BY,60,-3.4,-5.+3.4*j),60) for j in range(4)]+[AI(j,*pt(BX,BY,60,3.4,-5.+3.4*j),240) for j in range(4)]
line(r,T,'w2',.5, sh(0,spot(BX,BY,150,90,90,10,58),dict(distance=74),scene=BUR()),
  sh('fire',at('f1',21.,330,4.,58,(.3,3.7,1.2)),dict(distance=17.),WAR_,BUR(),act=[dict(who=f'f{j}',at=.2+.15*j,strike=f'a{j}') for j in range(4)]+[dict(who=f'a{j}',at=.35+.15*j,strike=f'f{j}') for j in range(4)],shake=.4,tt='FIRE AND AIR',ts=130,tc=RE),
  sh('and:2',at('R',50.,90,2.,54,(0,0,15.)),dict(distance=40.),[RG()],RX,tt='HUNGRY',ts=160,tc=RE,tw='hungry',snd=('boom',-3)))
line(r,T,'w3',.5, sh(0,at('G',15.,84,1.6,56,(0,2.6,1.8)),dict(distance=12.),[GA(BX,BY),GE(*pt(BX,BY,60,-.4,5.2))],BUR()),
  sh('garr',fr('G',60,11.,10,.4,52,2.2),dict(distance=8.),[GA(BX,BY)],BUR(),tt='GARR',ts=160,tc=GO),
  sh('and',fr('B',60,11.,-10,.4,52,2.2),dict(distance=8.),[GE(BX,BY)],BUR(),tt='BARON GEDDON',ts=130,tc=RE,tw='baron'),
  sh('they',at('T',36.,72,5.,56,(0,0,4.6)),dict(distance=30.),[TS(BX,BY,60),GA(*pt(BX,BY,60,9.,-5.),240),GE(*pt(BX,BY,60,9.,5.),240)],BUR(minute=1260,exposure=.9),tt='A TRAP',ts=150,tc=RE,tw='trap'),
  sh('and:2',at('T',22.,66,.8,52,(0,0,7.)),dict(distance=17.),[TS(BX,BY,60)],BUR(minute=1260,exposure=.9)))
line(r,T,'w4',.55, sh(0,at('R',44.,90,0.,54,(0,0,15.)),dict(distance=34.),[RG()],RX,act=[em('R',.1,37)],shake=.9,tt='ONE BLOW',ts=150,tc=RE,snd=('boom',0)),
  sh('and',at('R',30.,94,1.,48,(0,0,20.)),dict(distance=22.),[RG()],RX,act=[em('R',.3,15)],shake=.6,tt='ATE HIM',ts=160,tc=RE,tw='ate',snd=('bell',-3)))
CM2=M2('garr',hide=['Pippa','Lens']); CB2=M2('baron',hide=['Pippa','Lens'])
a=line(r,T,'w5',.5, sh(0,at('R',50.,86,2.,54,(0,0,15.)),dict(distance=44.),[RG()],RX),
  sh('so',fr('G',60,17.,12,2.4,56,2.,ls=3.2),dict(distance=14.),[GA(*pt(BX,BY,60,0,-3.2)),GE(*pt(BX,BY,60,0,3.2))],BUR(minute=1140),tt='IN TWO',ts=150,tc=GO,tw='two'),
  sh('one',fr('G',60,10.,-14,.4,50,2.2),dict(distance=7.6),[GA(BX,BY)],BUR(minute=1140),tt='HALF',ts=150,tc=GO),
  sh('and:2',fr('B',60,10.,14,.4,50,2.2),dict(distance=7.6),[GE(BX,BY)],BUR(minute=1140),tt='AND HALF',ts=150,tc=RE))
line(r,T,'w6',.5, sh(0,spot(748,-982,-175,16,70,2.,56),dict(distance=13.),scene=M2('baron')),
  sh('every',spot(*PIT,-217,56,90,8,56),dict(distance=46.),[RG()],RX,tt='EVERY WEEK',ts=132,tw='every',te=1.),
  sh('for:2',at('R',40.,90,1.,54,(0,0,15.)),dict(distance=33.),[RG()],RX,tt='FOR TWO YEARS',ts=122,tc=GO,snd=('bell',-4)))
line(r,T,'w7',.55, sh(0,spot(-6200,1760,40,60,60,14.,58),dict(distance=48.),scene={**HOLD,'exposure':1.5,'minute':720}),
  sh('one',fr('D',SY_,8.,14,.6,54,1.5),dict(distance=6.),[DE()],WI,tt='ONE LAST SERVANT',ts=110,tc=BL),
  sh('he',at("D's head",2.8,SY_+4,.05,46,(0,0,-.05)),dict(distance=2.2),[DE()],WI),
  sh('bring',fr('D',SY_,5.,-20,.3,50,1.7),dict(distance=4.),[DE()],WI,act=[em('D',.2,1)],tt='TWO HALVES',ts=130,tc=GO,tw='halves'),
  sh('and:2',at('R',38.,90,0.,52,(0,0,17.)),dict(distance=30.),[RG()],RX,tt='ONE HEART',ts=140,tc=RE,tw='heart'))
PT=[g1('Me','Maren',C5,0,0,0,without=[0]),g1('p2','Perrin',C5,0,0,0),g1('p3','Morgan',C5,0,0,0)]
def party(f,s0=0.): return [{**g,'place':[*pt(SX,SY,SY_,f+(i>0)*1.2,s0+(0,2.2,-2.2)[i]),SZ],'yaw':SY_+180-360,'ground':False,'floor':True} for i,g in enumerate(PT)]
line(r,T,'w8',.5, sh(0,at('R',52.,90,2.,54,(0,0,13.)),dict(distance=44.),[RG()],RX,act=[dict(who='R',at=.5,stand=7)],shake=.4),
  sh('you',at('Me',6.6,SY_+30,1.2,56,(-2.,0,1.4)),dict(distance=5.6),[DE()]+party(4.6),WI),
  sh('and',fr('D',SY_,6.6,20,.8,54,1.),dict(distance=5.2),[DE()],WI,act=[dict(who='D',at=.2,stand=8)],tt='HE KNEELS',ts=140,tc=BL,tw='knees'),
  sh('rise',at('T',32.,SY_+4,2.4,56,(0,0,5.6)),dict(distance=25.),[TH(*pt(SX,SY,SY_,-3.,0)),dict(DE(*pt(SX,SY,SY_,4.4,0),SY_-180))],WN,act=[dict(who='D',at=-3.,stand=8)],light=SKY(),shake=.4,tt='"RISE, MY MASTER"',ts=112,tc=BL,snd=('boom',-3)))
line(r,T,'w9',.55, sh(0,at('T',30.,SY_-8,.6,54,(0,0,6.4)),dict(distance=22.),[TH()],WN,light=SKY(),tt='FREE',ts=170,tc=BL,tw='free'),
  sh('after',at('T',21.,SY_+30,-1.,50,(0,0,7.6)),dict(distance=17.),[TH()],WN,light=SKY()),
  sh('he',spot(SX,SY,SZ+8.,16,SY_,-6.,58),dict(distance=14.,height=-10.),scene=dict(WI,minute=720)))
a=line(r,T,'w10',.4, sh(0,at('T',30.,SY_+22,3.,56,(0,0,5.)),dict(distance=24.),[TH()]+party(6.),WN,act=[dict(who=n,at=.2+.2*i,strike='T') for i,n in enumerate(('Me','p2','p3'))]+[dict(who='T',at=1.5,stand=7)],shake=.6,tt='AND YOU KILL HIM',ts=112,tc=RE),
  sh('because',at("Me's head",2.8,SY_+184,.05,46,(0,0,-.05)),dict(distance=2.1),party(6.),WI,act=[em('Me',.3,4)],tt='FOR THE SWORD',ts=120,tc=GO,snd=('bell',-3)),end=lambda r: r.t+1.6)
r.add('picture',at=r.word('w10','sword',a),until=r.end-.1,file='../props/item/fury.png',x=.5,y=.27,width=.26)
music(r,0,14,'wa',-10,.1,1.); music(r,14,26,'wb',-12); music(r,40,16,'wc',-10); music(r,56,r.end-56,'wd',-10,.6,1.8)
r.write()
