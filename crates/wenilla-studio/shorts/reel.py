# reel.py: writes an edit out of a storyboard. A line said moves the clock on; cuts are set against it.
import json,os,subprocess,sys,tomllib
import here; S=here.DIR.as_posix(); CAST=S+'/takes/brm.take'
def tab(v):
    if isinstance(v,dict): return '{ '+', '.join(f'{json.dumps(k) if not k.isidentifier() else k} = {tab(x)}' for k,x in v.items() if x is not None)+' }'
    if isinstance(v,(list,tuple)): return '['+', '.join(tab(x) for x in v)+']'
    if isinstance(v,bool): return 'true' if v else 'false'
    if isinstance(v,float): return repr(round(v,4))
    return json.dumps(v,ensure_ascii=False)
def key(at=0,**k): k.setdefault('look',[0,0,1.6]); k.setdefault('height',.2); k.setdefault('fov',45); k.setdefault('angle',0); k.setdefault('distance',3); return dict(at=at,**k)
def push(T,a,b): return [key(0,**a),key(T,**{**a,**b})]
def host(who,x,y,yaw=0,z=0,ground=True,take=CAST,**k): return dict(dict(who=who,take=take,place=[x,y,z],yaw=yaw,ground=ground),**k)
def look(a,b=None,at=0.,**k): return dict(who=a,at=at,**({'toward':b} if b else {}),**k)
def em(w,at,e): return dict(who=w,at=at,emote=e)
def run(who,*ks,how='run',ground=True): return dict(who=who,how=how,ground=ground,key=[dict(at=k[0],place=[k[1],k[2],k[3] if len(k)>3 else 0],**({'yaw':k[4]} if len(k)>4 else {})) for k in ks])
class Reel:
    def __init__(r,name,colours={},**top): r.name=name; r.d=f'{S}/{name}'; r.t=0.; r.top=dict(dict(fps=24,gamma=1.1,font='Friz Quadrata TT',fonts='../props/fonts',grade='vignette=PI/5'),**top); r.every=dict(samples=int(os.environ.get('SAMPLES','32')),shutter=.5,shake=.2); r.looks={}; r.lists={k:[] for k in 'cut say sound title pin zone trail picture card'.split()}; r.col=colours; r.end=None
    def add(r,_kind,**k): r.lists[_kind].append(k); return k
    def cut(r,at,key,**k): return r.add('cut',at=at,key=key,**k)
    def say(r,id,who=None,gap=.25,gain=0.,at=None,**k):
        at=r.t if at is None else at; sec=tomllib.load(open(f'{r.d}/voice/{id}.toml','rb'))['seconds']; r.add('say',at=at,file=f'voice/{id}.wav',**({'who':who} if who else {}),colour=r.col.get(who,'FFD100'),gain=gain,**k); r.t=at+sec+gap; return at
    def word(r,id,n,at):  # when the nth word of a line said at `at` is heard
        return at+tomllib.load(open(f'{r.d}/voice/{id}.toml','rb'))['words'][n][1]
    def snd(r,at,f,gain=0.,**k): r.add('sound',at=at,file='../'+f if not f.startswith('voice') else f,gain=gain,**k)
    own={}
    def write(r):
        for i in r.lists.get('sound',[]): i['file']=r.own.get(i['file'],i['file'])
        o=[f'{k} = {tab(v)}' for k,v in dict(seconds=r.end or r.t,**r.top).items()]; o+=['','[every]']+[f'{k} = {tab(v)}' for k,v in r.every.items()]
        for n,l in r.looks.items(): o+=['',f'[look.{n}]']+[f'{k} = {tab(v)}' for k,v in l.items()]
        for kind,items in r.lists.items():
            for i in sorted(items,key=lambda i:i.get('at',0)): o+=['',f'[[{kind}]]']+[f'{k} = {tab(v)}' for k,v in i.items() if v is not None]
        open(f'{r.d}/edit.toml','w',encoding='utf8').write('\n'.join(o)+'\n'); print(f'{r.name}: {r.end or r.t:.1f} s, {len(r.lists["cut"])} cuts')
