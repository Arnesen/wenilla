import sys; sys.path.insert(0,'.')
from deep import *
r=begin('zul'); T=titles(r)
mus(za=r'Musical Moments\haunted\haunted02',zb=r'Musical Moments\battle\battle05',zc=r'Musical Moments\gloomy\gloomy01',zd=r'Musical Moments\gloomy\gloomy02')
fx(bell=r'Doodad\BellTollHorde',boom=r'Doodad\BellTollAlliance',hak=r'Creature\Patch1.7_VO_Lines\HakkarAggro')
RE='FF4030'; GR='60FF80'; PU='C080FF'
HX,HY,HZ,HA=-11787.,-1649.,54.,270
HK=lambda sc=3.2: g1('H','Hakkar',P11,HX,HY,HA,HZ,scale=sc)
ZH={**TK('zg','altar'),'exposure':1.35,'hide':['Pippa','Lens','Hakkar','Son of Hakkar','Gurubashi Axe Thrower','Gurubashi Blood Drinker','Gurubashi Champion','Hakkari Priest','Snake']}
ZC=lambda **k:{**TK('zg','city'),'exposure':1.35,'hide':['Pippa','Lens'],**k}; ZG=lambda **k:{**TK('zg','gate'),'exposure':1.35,'hide':['Pippa','Lens'],**k}
FH=[lamp('H',(4.,.8,.6),(1.,-9.,8.),30.)]; BL=lambda w,b=1.: [lamp(w,(3.6*b,.7*b,.5*b),(1.4,1.2,2.4),9.)]
JG={**OUT,'exposure':1.25,'minute':720}; JX,JY,JA=-11617.4,-48.,263
IX,IY=-11830.,1250.; IS=lambda **k:{**OUT,'exposure':1.15,'minute':720,**k}
PM=(15219,15217,15220,15218,15216)
def pr(j,x,y,yaw,z=0,n=None): return m1(n or f'p{j}',PM[j],x,y,yaw,1.,z)
def be(j,x,y,yaw,z=0,n=None):
    n=n or f'b{j}'
    if j==1: return g1(n,'Razzashi Serpent',S+'/takes/zg.take',x,y,yaw,z,scale=1.)
    return m1(n,(15191,0,15226,15215,15214)[j],x,y,yaw,(1.,1,.8,1.,1.)[j],z)
def lo(j,x,y,yaw,z=0):   # the animal behind the priest
    if j==1: return g1('l','Razzashi Serpent',S+'/takes/zg.take',x,y,yaw,z,scale=1.3)
    return m1('l',(15191,0,336,613,471)[j],x,y,yaw,(1.3,1,1.5,1.7,1.6)[j],z)
def five(x,y,yaw,z=0,mk=pr,sp=1.6): return [mk(j,*pt(x,y,yaw,(-.9 if j%2 else 0),(j-2)*sp),yaw,z) for j in range(5)]
def tro(j,x,y,yaw,z=0,n='t'): return g1(f'{n}{j}',('Gurubashi Blood Drinker','Hakkari Priest','Hakkari Oracle')[j%3],P11,x,y,yaw,z)
ata=lambda j,x,y,yaw,z=0: g1(f'a{j}',("Atal'ai Priest","Atal'ai Witch Doctor")[j%2],P11,x,y,yaw,z)
kn=lambda gs,s=8: [dict(who=g['who'],at=-3.,stand=s) for g in gs]
F1=five(JX,JY,JA); r.t=.2
line(r,T,'z0',.5, sh(0,at('p2',13.,JA,1.4,56,(0,0,1.5)),dict(distance=9.4),F1,JG,path=goes(F1,JA,2.3),tt='FIVE GOOD PRIESTS',ts=100,te=2.6),
  sh('none',at('H',28.,HA+4,-1.,54,(0,0,9.)),dict(distance=19.),[HK()],ZH,act=[em('H',.1,15)],light=FH,shake=.4,tt='NONE CAME OUT',ts=110,tc=RE,snd=('bell',-3)))
line(r,T,'z1',.45, sh(0,spot(-11916,-1230,95,34,90,5,56),dict(distance=20),scene=ZG(),tt="ZUL'GURUB",ts=140,tw="zul'gurub",tc=GR),
  sh('a',spot(-11700,-1560,60,60,300,14,58),dict(angle=292,distance=48),scene=ZC(),tt='A DEAD CITY',ts=126,tw='dead'),
  sh('and',spot(HX,HY,HZ+7,42,HA+14,4.,58),dict(distance=30,angle=HA+4),[HK()],ZH,light=FH),
  sh('who',at('H',11.,HA+10,-1.6,50,(0,0,6.4)),dict(distance=8.4),[HK()],ZH,act=[em('H',.1,15)],light=FH,shake=.35,tt='DRINKS BLOOD',ts=120,tc=RE))
TR=[tro(j,*pt(JX,JY,JA,-1.7*(j//3),-2.2+2.2*(j%3)),JA) for j in range(6)]
TH=[tro(j,*pt(HX,HY,HA,9.+1.*(j%2),-4.+1.6*j),HA+180,HZ) for j in range(6)]
line(r,T,'z2',.45, sh(0,at('H',26.,HA-12,1.,54,(0,0,8.)),dict(distance=18.),[HK()],ZH,light=FH,tt='HAKKAR',ts=160,tc=RE,tw='hakkar'),
  sh('the',at('t1',7.6,JA+10,.6,54,(-.5,0,1.1)),dict(distance=6.),TR,{**JG,'from':6.},act=kn(TR),light=BL('t1'),tt='THEY FED HIM',ts=120,tw='fed'),
  sh('and',at('H',13.,HA-6,-1.6,50,(0,0,6.4)),dict(distance=9.),[HK()],ZH,light=FH),
  sh('for:2',at('t1',9.,JA+4,1.4,54,(-.8,0,1.3)),dict(distance=7.6),TR,JG,act=[em(f't{j}',.05*j,274) for j in range(6)],tt='ALL OF THEM',ts=124,tc=RE),
  sh('so',at('H',26.,HA+24,2.,56,(0,0,4.6)),dict(distance=20.),[HK()]+TH,ZH,act=[dict(who=f't{j}',at=.05+.1*j,strike='H') for j in range(6)]+[dict(who='H',at=.3,strike='t2')],light=FH,shake=.7),
  sh('and:2',spot(HX,HY,HZ+5.,36.,HA+20,7.,58),dict(distance=28.),scene=ZH,tt='GONE',ts=170,snd=('boom',-3)))
AT=[ata(j,*pt(JX,JY,JA,-.9*(j%2),-2.4+1.6*j),JA) for j in range(4)]; AH=[ata(j,*pt(HX,HY,HA,9.,-3.+2.*j),HA,HZ) for j in range(4)]
line(r,T,'z3',.5, sh(0,at('a1',6.6,JA+4,.3,52,(0,0,1.4)),dict(distance=5.),AT,{**JG,'minute':1160,'exposure':1.5},light=BL('a1',.8),tt='THEY MISSED HIM',ts=106,tw='missed'),
  sh('so',spot(-11800,-1500,60,70,200,14,58),dict(angle=194,distance=58),scene=ZC()),
  sh('and',at('a1',9.,HA+14,1.4,56,(0,0,.9)),dict(distance=7.),AH,{**ZH,'from':6.},act=kn(AH),light=BL('a1'),tt='"HAKKAR"',ts=140,tc=RE,tw='name'))
F2=five(IX,IY,90)
line(r,T,'z4',.45, sh(0,spot(IX,IY,8,62,90,14,58),dict(distance=48,angle=98),scene=IS(),tt='FAR AWAY',ts=136,tw='away'),
  sh('the',at('p4',4.,92,.1,48,(0,0,1.7)),dict(distance=3.1),[pr(4,IX,IY,90)],IS()),
  sh('and',at('p2',14.5,92,1.4,56,(0,0,1.6)),dict(distance=12.4),F2,IS(),path=goes(F2,90,1.6),tt='THE FIVE BEST',ts=120,tw='five'))
def duo(w,j,name,c,**k):
    return sh(w,at(f'p{j}',6.4,JA+4,.5,54,(0,0,1.5)),dict(distance=5.2),[pr(j,JX,JY,JA),lo(j,*pt(JX,JY,JA,(-2.6,-1.4,-2.8,-1.1,-1.1)[j],(-1.2,-1.2,0,-1.3,-1.3)[j]),JA)],JG,tt=name,ts=130,tc=c,**k)
line(r,T,'z5',.5, duo(0,0,'JEKLIK','C0C0FF'),duo('venoxis',1,'VENOXIS',GR),duo("mar'li",2,"MAR'LI",'FFFFFF'),duo('arlokk',3,'ARLOKK',PU),duo('and',4,'THEKAL','FFA040'),
  sh('each',at('p2',14.,JA,1.4,56,(0,0,1.6)),dict(distance=12.2),five(JX,JY,JA),JG,act=[em(f'p{j}',.4+.1*j,15) for j in range(5)]))
F3=[pr(j,*pt(HX,HY,HA,10.+(.9 if j%2 else 0),(j-2)*1.6),HA+180,HZ) for j in range(5)]; F4=[pr(j,*pt(HX,HY,HA,10.-(.9 if j%2 else 0),(j-2)*1.6),HA,HZ) for j in range(5)]; B4=[be(j,*pt(HX,HY,HA,10.-(1.4 if j%2 else 0),(j-2)*2.3),HA,HZ) for j in range(5)]
line(r,T,'z6',.5, sh(0,at('p2',12.,HA+3,1.8,60,(0,0,4.2)),dict(distance=10.),F3+[HK()],ZH,light=FH,tt='TOO LATE',ts=140,tc=RE,tw='too'),
  sh('the',at('H',20.,HA+6,-1.6,52,(0,0,7.6)),dict(distance=13.),[HK()],ZH,act=[em('H',.4,15)],light=FH,shake=.5,tt='AWAKE',ts=160,tc=RE,tw='awake'),
  sh('and',at('p2',6.6,HA+184,.4,54,(0,0,1.5)),dict(distance=5.4),F3,ZH,light=BL('p2',.8)),
  sh('he:2',at('p2',12.,HA+2,.5,60,(0,0,3.4)),dict(distance=9.4),F4+[HK()],{**ZH,'from':6.},act=kn(F4),light=FH+BL('p2',.8),tt='TO WORK',ts=150,tc=RE,tw='work'))
RD5=[g1(n,i,f,*pt(HX,HY,HA,14.+dx,dy),HA+180,HZ,**k) for n,i,f,dx,dy,k in (('Me','Maren',C5,0,-1.2,dict(without=[0])),('q2','Perrin',C5,0,1.2,{}),('q3','Morgan',C5,1.8,2.8,dict(without=[0,14])),('q4','Elaran',C2,1.8,-2.8,{}))]
line(r,T,'z7',.5, sh(0,at('b2',15.,HA+4,1.2,58,(0,0,3.2)),dict(distance=11.),B4+[HK()],ZH,act=[em(f'b{j}',.3+.1*j,15) for j in (0,2,3,4)],light=FH,shake=.3,tt='HIS NOW',ts=150,tc=RE,tw='him'),
  sh('so',at('Me',6.4,HA+184,.3,54,(0,0,1.4)),dict(distance=5.2),RD5,ZH,light=[lamp('Me',(2.4,1.8,1.2),(1.,1.4,2.6),8.)]),
  sh('you:2',at('p2',14.,HA,1.2,56,(0,0,1.6)),dict(distance=12.),F4,ZH,light=BL('p2',.9),tt='THE GOOD GUYS',ts=120,tw='good'))
line(r,T,'z8',.55, sh(0,at('b',6.6,HA+30,1.,54,(0,0,1.)),dict(distance=5.4),[be(4,HX,HY-10,HA,HZ,n='b')],ZH,act=[dict(who='b',at=.9,stand=7)],light=BL('b',.9)),
  sh('they:2',at('p1',5.6,HA+18,.4,52,(0,0,1.)),dict(distance=4.6),[pr(j,*pt(HX,HY,HA,10.,(j-1)*1.8),HA,HZ) for j in range(3)],{**ZH,'from':6.},act=kn([dict(who=f'p{j}') for j in range(3)]),light=[lamp('p1',(1.6,1.8,2.8),(1.,1.,2.6),8.)]),
  sh('the',at('p4',4.4,HA+10,.3,50,(0,0,1.1)),dict(distance=3.4),[pr(4,HX,HY-10,HA,HZ)],{**ZH,'from':6.},act=[dict(who='p4',at=-3.,stand=8)],light=[lamp('p4',(2.6,2.,1.2),(1.,1.,2.6),8.)],tt='"PEACE, AT LAST."',ts=104,tw='peace'),end=lambda r:r.t+.2)
line(r,T,'z9',.5, sh(0,at("p4's head",2.4,HA+4,.03,44,(0,0,-.05)),dict(distance=1.8),[pr(4,HX,HY-10,HA,HZ)],ZH,light=[lamp('p4',(2.6,2.,1.2),(1.,1.,2.6),8.)],tt='STILL IN THERE',ts=110,tw='still'),
  sh('the',at('H',30.,HA+6,1.,56,(0,0,7.)),dict(distance=25.),[HK()],ZH,light=FH,tt='THE WHOLE TIME',ts=106,tc=RE))
line(r,T,'z10',.55, sh(0,at('p2',14.,92,1.2,56,(0,0,1.6)),dict(distance=12.),F2,IS(minute=1160,exposure=1.4),tt='FIVE HEROES',ts=130),
  sh('and',spot(HX,HY,HZ+6.,38.,HA+18,6.,58),dict(distance=31.),scene=ZH),
  sh('is',at('l',4.6,JA+24,.4,50,(0,0,.9)),dict(distance=3.3),[m1('l',471,JX,JY,JA,1.4)],JG,tt='VERY NICE TIGER',ts=110,tc='FFA040',tw='very'),end=lambda r:r.t+1.5)
music(r,0,20,'za',-10,.1,1.); music(r,20,20,'zc',-11); music(r,40,18,'zb',-13); music(r,58,r.end-58,'zd',-9,.6,1.6)
r.write()
