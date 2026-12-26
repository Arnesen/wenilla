import sys; sys.path.insert(0,'.')
from reel import *; import props
TK=lambda t,m='zoo': dict(take=f'../takes/{t}.take',mark=m)
TH=TK('throne','gate'); ZO=TK('zoo'); RA=TK('raven','grave'); DK=TK('raven','darkshire'); CA=TK('raven','camp'); HI=TK('raven','hill'); RE=TK('refuge','refuge'); SH=TK('ship','deck')
C2=S+'/takes/cast2.take'; YO=S+'/takes/young.take'
def guest(name,x,y,yaw=0,z=0,frm=C2,is_=None,**k): return host(name,x,y,yaw,z=z,ground=z==0,floor=z!=0,take=frm,**({'is':is_} if is_ else {}),**k)
def pip(x,y,yaw=0,z=0): return guest('Pippa2',x,y,yaw,z,S+'/takes/cast5.take','Maren')
def spot(x,y,z,d,a,h,f=55): return dict(look=[x,y,z],distance=d,angle=a,height=h,fov=f)
def at(who,d,a,h=.3,f=48,lk=(0,0,1.6)): return dict(around=who,look=list(lk),distance=d,angle=a,height=h,fov=f)
import hashlib as _hl
def snds(**k):   # the short name belongs to this storyboard alone; the file is named after the sound itself
    for n,p in k.items():
        n=n.replace('__','.'); b,e=n.rsplit('.',1); f=b+_hl.md5(p.lower().encode()).hexdigest()[:4]+'.'+e; props.sound(f,p); Reel.own['../props/snd/'+n]='../props/snd/'+f
def shift(items,dt): return items
