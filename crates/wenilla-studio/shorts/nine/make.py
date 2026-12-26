import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('nine'); T=titles(r)
mus(na=r'Musical Moments\battle\battle04',nb=r'Musical Moments\battle\battle06',nc=r'Musical Moments\Sacred\Sacred02')
fx(hit=r'Doodad\BellTollHorde')
LT=lambda x,y,yaw,z=0,**k: g1('H','Morgan',C5,x,y,yaw,z,**{**dict(without=[0,14],look=[1,2,6,3,5]),**k})
WM=lambda w='H',b=1.: [lamp(w,(3.*b,2.*b,1.*b),(1.8,1.2,2.4))]
RED={**OUT,'minute':1110}; ELF={**HOLD,'exposure':1.3}
KEEP={**OUT,'exposure':1.,'hide':['Highlord Bolvar Fordragon','Lady Katrana Prestor','Anduin Wrynn','Stormwind Royal Guard','Lens']}
KX,KY,KZ=-8447.,338.,122.; BX,BY=-8020.,-1500.
COL=dict(WARRIOR='C79C6E',PALADIN='F58CBA',HUNTER='ABD473',ROGUE='FFF569',SHAMAN='3FA0FF',PRIEST='FFFFFF',DRUID='FF7D0A',MAGE='69CCF0',WARLOCK='A68CFF')
def line(id,cls,name,k1,shots):
    'one class: its word, then its name; every shot is (word it starts on, key pair, fields)'
    a=r.say(id,gap=.32); t0=a-.08; W=[t0]+[r.word(id,w,a)-.05 for w,_,_ in shots[1:]]+[None]
    for i,(w,key,kw) in enumerate(shots):
        end=W[i+1] if W[i+1] else r.t+.24
        r.cut(W[i],push(end-W[i]+.05,*key),**kw)
    n=r.word(id,1,a); T(t0+.05,r.t-.02,cls,84.,.075,COL[cls]); T(n,r.t-.02,name,132. if len(name)<10 else 110.,.125); r.snd(t0,'props/snd/hit.wav',-13)
# hook
r.t=.2; a=r.say('n0',gap=.4); w=r.word('n0',2,a); w2=r.word('n0',4,a)
Q=[(LT,'H'),]
def quick(t0,t1,items):
    d=(t1-t0)/len(items)
    for i,(key,kw) in enumerate(items): r.cut(t0+i*d,push(d+.05,*key),**kw)
TH3=lambda **k: g1('H','Thrall',P7,1949,-4290,90,0,**k)
JOB=[((hd('H',2.2,14),dict(distance=1.7)),dict(guest=[LT(BX,BY,340)],**RED)) ]
HEADS=[((at("H's head",2.3,354,.02,42,(0,0,-.05)),dict(distance=1.9)),dict(guest=[LT(BX,BY,340)],light=WM(),**RED)),
 ((at("H's head",2.3,14,.02,42,(0,0,-.05)),dict(distance=1.9)),dict(guest=[g1('H','Davil Lightfire',P9,1700,240,0,60.)],light=WM(),**{**OUT,'exposure':1.5})),
 ((at("H's head",2.6,104,.02,42,(0,0,-.05)),dict(distance=2.1)),dict(guest=[g1('H','Rexxar',P7,1949,-4290,90)],light=WM(),**HOLD)),
 ((at("H's head",2.3,139,.02,42,(0,0,-.05)),dict(distance=1.9)),dict(guest=[g1('H','Garona',P7,KX,KY,125,KZ)],light=WM(),**KEEP)),
 ((at("H's head",2.4,104,.02,42,(0,0,-.05)),dict(distance=2.)),dict(guest=[TH3()],light=WM(),**HOLD)),
 ((at("H's head",2.6,134,.02,42,(0,0,-.05)),dict(distance=2.1)),dict(guest=[g1('H','Tyrande Whisperwind',P7,2250,-2550,120)],light=WM(b=.8),**ELF)),
 ((at("H's head",3.,134,.02,42,(0,0,-.05)),dict(distance=2.4)),dict(guest=[g1('H','Malfurion Stormrage',P7,2250,-2550,120)],light=[lamp('H',(1.,3.,1.))],**ELF)),
 ((at("H's head",2.3,4,.02,42,(0,0,-.05)),dict(distance=1.9)),dict(guest=[g1('H','Archmage Arugal',P7,-11060.,-1985.,350)],light=[lamp('H',(1.2,1.8,3.6))],**{**OUT,'exposure':1.45})),
 ((at("H's head",2.3,14,.02,42,(0,0,-.05)),dict(distance=1.9)),dict(guest=[g1('H','Blackhand Dreadweaver',P7,-11845.,-3208.,0)],light=[lamp('H',(1.,3.6,1.))],**OUT))]
quick(0,r.t-.05,HEADS)
T(.1,w-.05,'9 CLASSES',140.,.09); T(w,r.t-.35,'9 LEGENDS',140.,.09)
S1=r.t
U_=lambda x,y,yaw,z=0,**k: g1('H','Davil Lightfire',P9,x,y,yaw,z,**k)
line('n1','WARRIOR','LOTHAR',1,[(0,(at('H',5.,350,-.5,50,(0,0,1.7)),dict(distance=3.8)),dict(guest=[LT(BX,BY,340)],**RED)),(3,(spot(-8062,-1643,158,84,350,-12,56),dict(distance=70)),dict(**RED)),(11,(at('H',4.4,20,1.,48,(0,0,.6)),dict(distance=3.4)),dict(guest=[LT(BX,BY,340)],act=[fall('H')],**{**RED,'from':6.}))])
line('n2','PALADIN','UTHER',1,[(0,(at('H',5.,12,-.5,50,(0,0,1.7)),dict(distance=3.8)),dict(guest=[U_(1700,240,0,60.)],**{**OUT,'exposure':1.4})),(2,(spot(979,-1823,85,13,10,2,54),dict(distance=9.)),dict(minute=720,**{**OUT,'exposure':.62})),(7,(at('H',6.,20,.5,50,(-.9,-.4,1.5)),dict(distance=4.8)),dict(guest=[U_(1642,240,0,60.),g1('A','Dravek',P10,1640,239,10,60.,without=[0],look=[3,0,5,5,0])],light=[lamp('A',(.8,1.6,3.6))],**{**OUT,'exposure':1.5}))])
RX=lambda yaw=90: g1('H','Rexxar',P7,1949,-4290,yaw); BR=g1('B','Misha',P7,1947.6,-4291.6,90,model=2329) if False else dict(who='B',model=9492,place=[1950.9,-4290.8,0],yaw=95,ground=True)
line('n3','HUNTER','REXXAR',1,[(0,(at('H',6.,98,-.6,50,(0,0,1.9)),dict(distance=4.6)),dict(guest=[RX()],**HOLD)),(6,(at('H',6.6,60,1.,52,(0,0,1.7)),dict(distance=5.4)),dict(guest=[RX()],**HOLD)),(10,(at('H',7.4,96,-.1,52,(1.1,0,1.4)),dict(distance=5.8)),dict(guest=[RX(),BR],act=[em('H',.4,15)],**HOLD))])
GA=lambda x=KX,y=KY,yaw=125: g1('H','Garona',P7,x,y,yaw,KZ); LL=g1('L','Varian Wrynn',P7,KX,KY,125,KZ)
line('n4','ROGUE','GARONA',1,[(0,(at('H',4.6,130,-.3,48,(0,0,1.6)),dict(distance=3.2)),dict(guest=[GA()],light=WM(b=.7),**KEEP)),(4,(at('L',4.6,118,.2,46,(0,0,1.5)),dict(distance=3.4)),dict(guest=[LL,GA(KX+1.0,KY-1.3)],light=WM('L',.7),**KEEP)),(6,(at('L',5.2,130,2.2,48,(0,0,.5)),dict(distance=4.2)),dict(guest=[LL,GA(KX+1.0,KY-1.5)],act=[fall('L')],light=WM('L',.7),**{**KEEP,'from':6.}))])
line('n5','SHAMAN','THRALL',1,[(0,(at('H',5.4,98,-.6,50,(0,0,1.8)),dict(distance=4.)),dict(guest=[TH3()],**HOLD)),(5,(spot(1920,-4126,45.5,14,280,.8,52),dict(distance=6.5)),dict(**{**HOLD,'exposure':1.35}))])
TY=lambda: g1('H','Tyrande Whisperwind',P7,2250,-2550,120); MN=[lamp('H',(1.6,2.,3.4),(1.6,1.,3.))]
line('n6','PRIEST','TYRANDE',1,[(0,(at('H',5.8,126,-.4,50,(0,0,1.8)),dict(distance=4.4)),dict(guest=[TY()],light=MN,**ELF)),(2,(spot(9663,2525,1362,20,0,3,56),dict(distance=16.)),dict(**{**HOLD,'exposure':1.4})),(7,(at('H',4.4,132,-.2,48,(0,0,2.)),dict(distance=3.2)),dict(guest=[TY()],act=[dict(who='H',at=.1,cast=2060,takes=3.)],light=MN,**ELF))])
MF=lambda: g1('H','Malfurion Stormrage',P7,2250,-2550,120); GN=[lamp('H',(1.,3.2,1.2),(1.8,1.2,3.))]
line('n7','DRUID','MALFURION',1,[(0,(at('H',8.6,126,-.8,52,(0,0,2.8)),dict(distance=7.)),dict(guest=[MF()],light=GN,**ELF)),(7,(at("H's head",3.6,130,.0,44,(0,0,-.05)),dict(distance=2.6)),dict(guest=[MF()],light=GN,**ELF)),(10,(at('H',5.2,96,3.,52,(0,0,.4)),dict(distance=6.6)),dict(guest=[MF()],act=[dict(who='H',at=-3.,stand=3)],light=GN,**{**ELF,'from':6.}))])
MD=g1('H','Archmage Arugal',P7,-11060.,-1985.,350); BL=[lamp('H',(1.2,1.8,3.6))]; KZN={**OUT,'exposure':1.45,'minute':1180}
line('n8','MAGE','MEDIVH',1,[(0,(at('H',5.4,356,-.5,50,(0,0,1.8)),dict(distance=4.)),dict(guest=[MD],light=BL,**KZN)),(5,(spot(-11900,-3208,8,80,0,4,55),dict(distance=62)),dict(**OUT))])
GD=lambda z=0: g1('H','Blackhand Dreadweaver',P7,-11845.,-3208.,0); FE=[lamp('H',(1.,3.8,1.),(1.6,1.,2.))]
OG=[g1(f'o{j}',('Gorrak','Mogar','Hurgan')[j%3],P10,-11847.6-1.6*(j//4),-3211.+2.*(j%4),0,without=[0] if j%3!=1 else [0,3],look=[j%3,0,j%7,j%3,(3*j)%10]) for j in range(8)]
line('n9','WARLOCK',"GUL'DAN",1,[(0,(at('H',5.2,8,-.5,50,(0,0,1.7)),dict(distance=3.8)),dict(guest=[GD()],light=FE,**OUT)),(8,(at('H',7.4,8,.8,54,(-.8,0,1.5)),dict(distance=6.)),dict(guest=[GD()]+OG,light=FE,**OUT)),(13,(at('H',4.4,12,-.4,48,(0,0,1.7)),dict(distance=3.)),dict(guest=[GD()],act=[dict(who='H',at=.05,cast=686,takes=3.)],light=[lamp('H',(1.4,5.,1.4),(1.6,1.,2.))],shake=.4,**OUT))])
S10=r.t; a=r.say('n10',gap=.35)
ME=g1('Me','Maren',C5,-9462.,62.,90,without=[0]); 
r.cut(a-.08,push(r.t-a+.1,at('Me',5.4,200,.5,52,(0,0,1.6)),dict(distance=7.)),guest=[g1('Me','Perrin',C5,-8900.,-120.,20)],minute=600,**OUT)
T(a+.2,r.t-.1,'LEVEL 1',140.,.09)
a=r.say('n11',gap=.3); r.end=r.t+2.2; w=r.word('n11',1,a)
quick(a-.05,r.end,[HEADS[i] for i in (4,0,6,2,8,3,1,5,7)])
T(w,r.end,'WHO DID I',130.,.08); T(w,r.end,'GET WRONG?',130.,.15,'FF5040')
music(r,0,S1,'nc',-9,.1,.6); music(r,S1,r.word('n6',0,0)*0+(S10-S1)*.5,'na',-13); music(r,S1+(S10-S1)*.5,(S10-S1)*.5,'nb',-13); music(r,S10,r.end-S10,'nc',-9,.4,1.4)
r.write()
