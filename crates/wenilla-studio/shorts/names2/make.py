import sys; sys.path.insert(0,'.')
from kit20 import *
r=begin('names2'); T=titles(r)
mus(xa=r'CityMusic\Gnomeragon\gnomeragon01-zone',xb=r'Musical Moments\mystery\mystery05-zone')
snds(zip__wav=r'Sound\Interface\PickUp\PutDownRing.wav') if False else None
def fly(tag,t0,go,until,n=20,sec=.9):
    f=lambda k:f'../props/names/{tag}{k:02}.png'
    r.add('picture',at=t0,until=go,file=f(0),x=.5,y=.165,width=.94); r.snd(go,'props/snd/zip.wav',-3)
    for k in range(1,n+1): r.add('picture',at=go+(k-1)*sec/n,until=go+k*sec/n if k<n else until,file=f(k),x=.5,y=.165,width=.94)
    r.snd(go+sec,'props/snd/tada.wav',-8)
P=dict(E=('Sir S. J. Erlgadin',OUT,-11617.4,-48.,11.1,263,1.),W=('Whit Wantmal',OUT,-10514.9,-1299.4,41.3,183,1.25),H=('Old Man Heming',OUT,-14451.3,471.2,4.3,328,1.),C=('Christoph Walker',OUT,1780.5,422.9,-57.1,226,1.6),D=('Hin Denburg',OUT,2054.6,241.7,99.9,76,1.1),N=('Nat Pagle',HOLD,-4135.3,-4052.,1.5,287,1.1))
def shot(a,t,k,d,to,h=.1,da=0,e=None,lk=(0,0,1.5),more=(),acts=(),**kw):
    i,tk,x,y,z,o,ex=P[k]
    r.cut(a,push(t,at('X',d,o+da,h,46,lk),dict(distance=to)),guest=[g1('X',i,P9,x,y,o,z)]+list(more),act=([em('X',.15,e)] if e else [])+list(acts),**{**tk,'exposure':ex,'minute':720,'hide':['Pippa','Lens',i],**kw})
VX,VY=-6200.,-3900.
VK=[g1('X','Baelog',P9,1949.,-4290.,90),g1('Y','Eric "The Swift"',P9,1947.6,-4291.2,90),g1('Z','Olaf',P9,1950.4,-4291.2,90)]
IFR=dict(minute=720); GP_=dict(place=None)
VP=(1700.,240.,60.)
VI3=lambda: [g1('X','Baelog',P9,-5601.,-1190.,0)] 
UL={**OUT,'exposure':1.15,'minute':720}; UX,UY=-7030.,-1735.
VK=lambda: [g1('X','Baelog',P9,UX,UY,20),g1('Y','Eric "The Swift"',P9,UX-.9,UY+1.15,20),g1('Z','Olaf',P9,UX-.1,UY-1.3,20)]
MU=[g1('X','Muad',P9,2560.6,1384.3,300)]; MW=dict(minute=720,**{**OUT,'exposure':1.25})
# hook
r.t=.2; a=r.say('n0',gap=.4); u=(r.t+.05)/5
for i,(k,d) in enumerate((('N',3.),('E',3.),('D',2.8),('W',3.),('H',3.))): shot(i*u-(.03 if i else 0),u+.05,k,d,d*.86,lk=(0,0,1.6 if k!='D' else 1.05)); r.snd(i*u,'props/snd/zip.wav',-7)
T(.1,r.t-.1,'MORE NAMES',130.,.08); T(.3,r.t-.1,'WITH A SECRET',110.,.15,'FFFFFF')
# Erlgadin
a=r.say('n1',gap=.9); w=r.word('n1',8,a); g=r.word('n1',12,a)+.1
shot(a-.1,w-a+.15,'E',6.,4.6,h=.4,da=-16); shot(w-.05,g-w+.3,'E',3.2,2.7,da=10); shot(g+.2,r.t-g-.2,'E',2.7,2.1,da=-8,lk=(0,0,1.6)); fly('erl',w,g,r.t-.1)
# Wantmal
a=r.say('n2',gap=.9); g=r.word('n2',4,a)
shot(a-.1,g-a+.15,'W',4.6,3.4,h=.2,da=12); shot(g,r.t-g,'W',2.6,2.,da=-10,lk=(0,0,1.6),e=6); fly('whi',a,g,r.t-.1)
# the vikings
S3=r.t; a=r.say('n3',gap=.4); W=[r.word('n3',k,a) for k in (6,7,10)]
r.cut(a-.1,push(W[0]-a+.1,at('X',8.4,22,.6,50,(-.2,0,1.1)),dict(distance=6.6)),guest=VK(),act=[em('X',.4,15)],**UL)
for (n,t),t0,t1 in zip((('X','BAELOG'),('Y','ERIC "THE SWIFT"'),('Z','OLAF')),W,W[1:]+[r.t]): r.cut(t0-.05,push(t1-t0+.05,at(n,3.,24,.1,46,(0,0,1.15)),dict(distance=2.5)),guest=VK(),act=[em(n,.1,(25 if n!='Y' else 11))],**UL); T(t0,t1-.04,t,130. if len(t)<9 else 100.,.09)
a=r.say('n4',gap=.7); w=r.word('n4',3,a)
r.cut(a-.1,push(r.t-a+.1,at('X',6.4,20,-.2,50,(-.2,0,1.1)),dict(distance=5.)),guest=VK(),act=[em('X',.3,15),em('Y',.6,4),em('Z',.8,4)],**UL)
T(w,r.t-.1,'THE LOST VIKINGS',110.,.09); T(r.word('n4',12,a),r.t-.1,'1992',90.,.165,'FFFFFF')
# Heming
a=r.say('n5',gap=.5); w=r.word('n5',10,a); w2=r.word('n5',16,a); g=r.word('n5',19,a)-.1
shot(a-.1,w-a+.15,'H',9.,7.,h=1.2,da=-24); shot(w,w2-w,'H',3.8,3.2,da=16,lk=(0,0,1.4)); shot(w2-.05,r.t-w2,'H',2.7,2.,da=-6,lk=(0,0,1.5)); fly('hem2',w2,g,r.t-.05)
# Muad Deeb
a=r.say('n6',gap=1.); W=[r.word('n6',k,a) for k in (6,10,14,15)]; e6=r.t
MM=lambda n: [g1('X',n,P9,2566.,1386.,300)]
r.cut(a-.1,push(W[0]-a-.3,at('X',5.,305,.3,50,(0,.4,.8)),dict(distance=4.)),guest=[g1('X','Muad',P9,2566.,1386.,300),g1('Y','Deeb',P9,2567.2,1386.9,295)],act=[em('X',.3,15),em('Y',.9,15)],**MW)
r.cut(W[0]-.4,push(W[1]-W[0]-.05,at('X',2.9,302,.0,46,(0,0,.85)),dict(distance=2.4)),guest=MM('Muad'),act=[em('X',.1,15)],**MW)
r.cut(W[1]-.45,push(W[2]-W[1]+.55,at('X',2.9,296,.0,46,(0,0,.85)),dict(distance=2.4)),guest=MM('Deeb'),act=[em('X',.1,15)],**MW)
r.cut(W[2]+.05,push(r.t-W[2],at('X',4.4,300,-.1,48,(-.4,.4,.8)),dict(distance=3.2)),guest=[g1('X','Muad',P9,2566.,1386.,300),g1('Y','Deeb',P9,2567.2,1386.9,295)],act=[em('X',.5,15),em('Y',.6,15)],**MW)
g=r.word('n6',13,a); T(W[0]-.3,W[1]-.5,'MUAD',150.,.09); T(W[1]-.4,g,'DEEB',150.,.09); fly('mua',g+.02,W[3]+.1,e6-.1)
# cowbell
a=r.say('n7',gap=.8); w=r.word('n7',6,a); g=r.word('n7',8,a)-.25
shot(a-.1,w-a+.15,'C',5.4,4.2,h=.3,da=-14); shot(w,g-w+.05,'C',3.,2.6,da=8); shot(g,r.t-g,'C',2.4,1.9,da=-4,lk=(0,0,1.6),e=11); fly('wal',w-.1,g,r.t-.1)
r.snd(g+.95,'props/snd/bellc.wav',-4) if False else None
# zeppelin
a=r.say('n8',gap=.6); w=r.word('n8',8,a); g=r.word('n8',10,a)-.3
r.cut(a-.1,push(w-a+.1,spot(2060,245,92,86,60,-34,56),dict(distance=72)),**{**P['D'][1],'exposure':1.25,'minute':720}); shot(w-.05,g-w+.05,'D',3.4,2.9,lk=(0,0,1.),da=8); shot(g,r.t-g,'D',2.4,1.8,lk=(0,0,1.),da=-8,e=11); fly('hin',w-.05,g,r.t-.1)
# Nat Pagle
S9=r.t; a=r.say('n9',gap=.45); w=r.word('n9',8,a); g=r.word('n9',13,a); w2=r.word('n9',15,a)
shot(a-.1,w-a+.15,'N',9.,6.6,h=1.2,da=-18); shot(w,g-w+.05,'N',3.8,3.2,da=10,e=3); shot(g,r.t-g,'N',2.8,2.1,da=-8,lk=(0,0,1.6)); fly('nat',w-.05,g-.1,r.t-.1)
a=r.say('n10',gap=.9); w=r.word('n10',9,a)
shot(a-.1,r.t-a+.1,'N',3.8,3.2,h=1.3,da=150,lk=(0,0,1.4)); T(w-.05,r.t-.1,'FOREVER',150.,.09)
a=r.say('n11',gap=.3); r.end=r.t+2.2; u=(r.end-a+.1)/6
for i,(k,d) in enumerate((('E',3.),('W',3.),('H',3.),('C',2.8),('D',2.6),('N',3.))): shot(a-.1+i*u,u+.05,k,d,d*.86,lk=(0,0,1.6 if k!='D' else 1.),e=3)
T(r.word('n11',4,a),r.end,'WHICH DID YOU',118.,.08); T(r.word('n11',4,a),r.end,'NEVER NOTICE?',118.,.15,'FFFFFF')
music(r,0,S9,'xa',-12,.1,.8); music(r,S9,r.end-S9,'xb',-10,.6,1.4)
r.write()
