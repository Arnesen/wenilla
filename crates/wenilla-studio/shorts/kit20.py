# kit20.py: what the second lore batch shares: places, people and short hands
from kit import *
import tomllib
for i in range(7,11): globals()[f'P{i}']=f'{S}/takes/cast{i}.take'
C5=S+'/takes/cast5.take'; C6=S+'/takes/cast6.take'; C4=S+'/takes/cast4.take'
WALL=TK('kal','wall'); GROM=TK('kal','grom'); HOLD=TK('kal','hold'); ORG=TK('kal','org'); NKT=TK('naxx','kt'); N4=TK('naxx','horse'); NFR=TK('naxx','frost'); CT=TK('aq','cthun'); RAG=TK('mc','rag'); BT=TK('brd','throne'); BC=TK('brd','city'); ST=TK('strat','street'); SG=TK('strat','gate'); SM=TK('sm','cath')
OUT={**TH,'exposure':1.15}
def begin(name,**k):
    r=Reel(name,{},gamma=1.08,grade='vignette=PI/5'); r.every.update(aperture=0.,quiet=True,shake=.12,**{'from':2.},hide=['Pippa','Lens']); r.every.update(k); return r
def titles(r):
    def T(a,b,t,s=120.,y=.09,c='FFD100'): s=min(s,1500./len(t)) if y<.7 else s; r.add('title',at=a,until=b,text=t,size=s,y=y,colour=c)
    return T
def music(r,t,dur,f,g=-11,fi=.4,fo=1.2): r.snd(t,f'props/snd/{f}.mp3',g,seconds=dur,fade_in=fi,fade_out=fo,under=True)
def mus(**k): snds(**{n+'__mp3':r'Sound\Music'+'\\'+p+'.mp3' for n,p in k.items()})
def fx(**k): snds(**{n+'__wav':r'Sound'+'\\'+p+'.wav' for n,p in k.items()})
def hd(who,d=1.9,a=0,h=.02,f=42): return at(who+"'s head",d,a,h,f,(0,0,-.05))
def last(r,id): return len(tomllib.load(open(f'{r.d}/voice/{id}.toml','rb'))['words'])-1
def fall(who,at_=-3.): return dict(who=who,at=at_,stand=7)
def lamp(who,c=(3.2,2.,1.),place=(1.6,1.4,2.2),rng=7.): return dict(around=who,place=list(place),color=list(c),range=rng,flicker=.2)
def g1(name,is_,frm,x,y,yaw=0,z=0,**k): return guest(name,x,y,yaw,z,frm,is_,**k)
SMOB=['Skeletal Guardian','Skeletal Berserker','Mangled Cadaver','Ravaged Cadaver','Ghostly Citizen','Spectral Citizen','Broken Cadaver','Plague Ghoul','Fleshflayer Ghoul','Shrieking Banshee','Wailing Banshee','Bile Spewer','Venom Belcher','Patchwork Horror','Rockwing Gargoyle','Rockwing Screecher','Stratholme Courier','Skul','Thuzadin Necromancer','Thuzadin Shadowcaster','Vengeful Phantom','Wrath Phantom','Diseased Ghoul','Lens']
def turned(r,cx,cy,take='strat.take'):
    'the same scene with everybody and the camera turned half around: for a street that opens the other way'
    import copy; r.lists['cut']=copy.deepcopy(r.lists['cut'],{}) and [copy.deepcopy(c) for c in r.lists['cut']]
    for c in r.lists['cut']:
        c.update({k:[copy.deepcopy(g) for g in c[k]] for k in ('guest','light','path') if k in c})
        if not c.get('take','').endswith(take) or c.pop('fixed',None): continue
        P=lambda p: [2*cx-p[0],2*cy-p[1]]+list(p[2:])
        for g in c.get('guest',[]): g['place']=P(g['place']); g['yaw']=(g['yaw']+180)%360
        for p in c.get('path',[]):
            for k in p['key']: k['place']=P(k['place']); 
            for k in p['key']:
                if 'yaw' in k: k['yaw']=(k['yaw']+180)%360
        for k in c['key']:
            k['angle']=(k['angle']+180); l=k['look']; k['look']=[-l[0],-l[1],l[2]] if 'around' in k else P(l)
        for l in c.get('light',[]): q=l['place']; l['place']=[-q[0],-q[1],q[2]]
        c.setdefault('hide',SMOB)
