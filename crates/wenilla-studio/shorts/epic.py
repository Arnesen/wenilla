# epic.py: what the two Hyjal stories share
from kit20 import *
import math
HX,HY=5470.,-3640.; PX,PY=4835.,-4589.; EX,EY=2250.,-2550.
GRV={**HOLD,'exposure':1.3,'minute':720}; NIG={**HOLD,'exposure':1.55,'minute':1210}; PTH={**HOLD,'exposure':1.35,'minute':720}
TREE=spot(5462,-3512,1660,300,178,20,58)
def pt(x,y,a,f,s): q=math.radians(a); return x+f*math.cos(q)-s*math.sin(q),y+f*math.sin(q)+s*math.cos(q)
def m1(n,model,x,y,yaw,sc=1.,z=0): return dict(dict(who=n,model=model,place=[x,y,z],yaw=yaw,scale=sc),**(dict(ground=False,floor=True) if z else dict(ground=True)))
AR=lambda x,y,yaw,sc=3.: m1('A',12990,x,y,yaw,sc)
JA=lambda x,y,yaw,n='J': g1(n,'Lady Jaina Proudmoore',P7,x,y,yaw); TL=lambda x,y,yaw,n='T': g1(n,'Thrall',P7,x,y,yaw)
MF=lambda x,y,yaw,z=0,n='M': g1(n,'Malfurion Stormrage',P7,x,y,yaw,z); TY=lambda x,y,yaw,z=0,n='Y': g1(n,'Tyrande Whisperwind',P7,x,y,yaw,z)
ORK=dict(Gorrak=P10,Mogar=P10,Hurgan=P10); LK=([1,0,2,1,3],[2,0,0,0,5],[0,1,3,2,2],[1,1,5,0,0],[2,1,4,1,9],[0,0,6,2,6])
def ranks(n,x,y,yaw,mk,sp=1.8,back=1.8,row=4):
    o=[]
    for j in range(n):
        p=pt(x,y,yaw,-back-(j//row)*2.,((j%row)-(row-1)/2)*sp+(.8 if (j//row)%2 else 0)); o.append(mk(j,*p,yaw))
    return o
def orc(j,x,y,yaw): i=('Gorrak','Mogar','Hurgan')[j%3]; return g1(f'o{j}',i,P10,x,y,yaw,without=[0,2] if i!='Mogar' else [0,2,3,4],look=LK[j%6])
def man(j,x,y,yaw): return g1(f'g{j}','Stormwind Royal Guard',P7,x,y,yaw)
def elf(j,x,y,yaw): return m1(f'e{j}',(4841,15427,15689)[j%3],x,y,yaw)
def dem(j,x,y,yaw): return m1(f'd{j}',(169,5048,9017)[j%3],x,y,yaw,1. if j%3==0 else 1.3)
def wisps(n,x,y,rad,seed=0,sc=(1.,1.6,2.4),pre='w'):
    o=[]
    for j in range(n): q=(j*137.5+seed)*math.pi/180; d=rad*math.sqrt((j+.6)/n); o.append(m1(f'{pre}{j}',10045,x+d*math.cos(q),y+d*math.sin(q),(j*77)%360,sc[j%len(sc)]))
    return o
def go(g,a,dist,T): x,y=g['place'][:2]; p=pt(x,y,a,dist,0); return run(g['who'],(0,x,y),(T,*p))
BLU=lambda w,b=1.,p=(1.8,1.2,2.6),rng=8.: [lamp(w,(1.4*b,2.2*b,4.*b),p,rng)]; GRN=lambda w,b=1.,p=(1.8,1.2,2.6),rng=8.: [lamp(w,(1.*b,3.6*b,1.*b),p,rng)]
WMM=lambda w,b=1.,p=(1.8,1.2,2.6),rng=8.: [lamp(w,(3.*b,2.*b,1.1*b),p,rng)]; RD=lambda w,b=1.,p=(3.,2.,4.),rng=16.: [lamp(w,(4.*b,1.2*b,.5*b),p,rng)]
def gof(g,a,dist,T):  # like go, on an indoor floor: keeps the height the guest has
    x,y,z=g['place']; p=pt(x,y,a,dist,0); return run(g['who'],(0,x,y,z),(T,*p,z),ground=False)
def lift(r,takes,gamma=1.5,sat=1.12,con=1.06):  # brightens the shots filmed in dark rooms; call it just before r.write()
    cs=sorted(c['at'] for c in r.lists['cut'])+[r.end]; q=lambda t: round(t*24)/24
    for c in r.lists['cut']:
        for t in takes:
            if c.get('take')==t['take'] and c.get('mark')==t['mark']:
                t1=min(x for x in cs if x>c['at']); r.top['grade']+=f",eq=gamma={gamma}:saturation={sat}:contrast={con}:enable='between(t,{q(c['at'])-.015:.3f},{q(t1)-.025:.3f})'"; break
