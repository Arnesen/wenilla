# guidekit.py: what the "complete guide" stories share, on the pattern of Mankrik's wife
from epic import *
EL=lambda x,y,yaw,z=0,n='Elaran',**k: guest(n,x,y,yaw,z,C2,None if n=='Elaran' else 'Elaran',without=[0],**k)
LY=lambda x,y,yaw,z=0,n='Lyssa',**k: guest(n,x,y,yaw,z,C6,'Lysara',**k)
MO=lambda x,y,yaw,z=0,**k: guest('Morticus',x,y,yaw,z,CAST,without=[15,16],**k)
GR=lambda x,y,yaw,z=0,**k: guest('Grosh',x,y,yaw,z,CAST,**k)
Q=lambda t,m,**k: {**TK(t,m),'exposure':1.25,**k}
def start(name,**k):
    r=begin(name,**k); r.col=dict(Morticus='FFFFFF',Grosh='E0B080',Elaran='C8A0FF',Lyssa='A0FFC0')
    fx(whisper=r'Interface\iTellMessage',map=r'Interface\iQuestLogOpenA',accept=r'Interface\iQuestActivate',done=r'Interface\iQuestComplete'); return r,titles(r)
def W(r,id,a,word,nth=0):   # when a word of a line said at `a` is heard
    ws=tomllib.load(open(f'{r.d}/voice/{id}.toml','rb'))['words']; hit=[w[1] for w in ws if w[0].strip('.,?!').lower()==word.lower()] or [w[1] for w in ws if word.lower() in w[0].lower()]
    if len(hit)<=nth: raise SystemExit(f'{r.name} {id}: no {word} in {[w[0] for w in ws]}')
    return a+hit[nth]
def flood(r,lines,T=2.05,y=.76,at=0.,snd=True):   # lines: (who, what they shout); channel in the first of each
    L=[]; n=len(lines); st=min(.21,(T-.2)/n)
    for i,(ch,w,a) in enumerate(lines):
        L.append((f'[{ch}] [{w}]: {a}',{'g':props.GEN,'y':props.YELL,'d':(255,192,128),'p':(170,170,255)}['d' if 'Defense' in ch else 'p' if ch=='Party' else 'g'])); f=f'props/gd/{r.name}_c{i}.png'; props.chat(L,f)
        r.add('picture',at=at+i*st,until=at+(i+1)*st if i<n-1 else at+T,file='../'+f,x=.5,y=y,width=.94)
        if snd: r.snd(at+i*st,'props/snd/whisper.wav',-14)
def scroll(r,t0,t1,title,body,tail,face=None,y=.36,w=.74,snd='accept'):
    f=f'props/gd/{r.name}_q.png'; props.quest(title,body,f,portrait=face,tail=tail); r.add('picture',at=t0,until=t1,file='../'+f,x=.5,y=y,width=w); r.snd(t0,f'props/snd/{snd}.wav',-4)
def way(r,t0,t1,zone,pts,marks=(),crop=None,n=11,y=.33):
    if not crop:
        _,at_=props.zone(zone); P=[(at_(*p)[0]*2004,at_(*p)[1]*1336) for p in list(pts)+[m['p'] for m in marks]]; xs=[p[0] for p in P]; ys=[p[1] for p in P]
        w=max(640,max(xs)-min(xs)+200,(max(ys)-min(ys)+160)*1.4); h=w/1.4; w=min(w,2004); h=min(h,1336); x0=min(max(0,(max(xs)+min(xs))/2-w/2),2004-w); y0=min(max(0,(max(ys)+min(ys))/2-h/2),1336-h); crop=tuple(map(int,(x0,y0,x0+w,y0+h)))
    fs=props.route(zone,pts,f'props/gd/{r.name}_m',n=n-1,crop=crop,marks=marks); D=t1-t0
    for i,f in enumerate(fs): r.add('picture',at=t0+D*.8*i/n,until=t0+D*.8*(i+1)/n if i<n-1 else t1,file='../'+f,x=.5,y=y,width=1.)
    r.snd(t0,'props/snd/map.wav',-3)
def pin(r,t0,t1,who,text,up=2.6,size=64.,c='FFD100'): r.add('pin',at=t0,until=t1,text=text,who=who,up=up,size=size,colour=c)
def talk(r,t0,t1,who,a,d=2.4,h=.02,f=42,e=None,to=None,g=None,scene=None,k=.82,lk=(0,0,-.05),**x):
    r.cut(t0,push(max(.3,t1-t0),at(who+"'s head",d,a,h,f,lk),dict(distance=d*k)),guest=g,act=([em(who,.15,e)] if e else [])+x.pop('act',[]),gaze=[look(who,to)] if to else [look(who)],**{**scene,**x})
def close(r,T,t,text,sub=None,s=124.): T(t,r.end,text,s,.12); (T(t+.3,r.end,sub,64.,.17,'FFFFFF') if sub else None); r.snd(t,'props/snd/done.wav',-4)

def paper(out,lines,w=900,h=620,seed=1):   # an old letter: lines are (text, size)
    from PIL import Image,ImageDraw,ImageFilter
    import random; random.seed(seed); n=Image.effect_noise((w//6,h//6),60).resize((w,h),Image.BICUBIC).convert('L')
    im=Image.merge('RGB',[n.point(lambda v,c=c:int(c+(v-128)*.16)) for c in (214,190,146)]); d=ImageDraw.Draw(im,'RGBA')
    for i in range(46): d.rectangle((i,i,w-1-i,h-1-i),outline=(84,52,20,int(110*(1-i/46)**2)))
    y=(h-sum(int(s*1.5) for _,s in lines))/2
    for t,s_ in lines:
        f=props.font('MORPHEUS',s_); d.text(((w-d.textlength(t,font=f))/2,y),t,font=f,fill=(48,24,8,255),stroke_width=1,stroke_fill=(48,24,8,120)); y+=int(s_*1.5)
    im=im.convert('RGBA').rotate(-3,expand=True,resample=Image.BICUBIC); im.save(out); return out
_w=Reel.write
def _checked(r):
    for k in ('title','picture','pin'):
        for i in r.lists[k]:
            if i['until']<=i['at']+.15: print(f"!! {r.name}: {k} {i.get('text',i.get('file'))} {i['at']:.2f}-{i['until']:.2f}")
    cs=sorted(c['at'] for c in r.lists['cut'])
    for a,b in zip(cs,cs[1:]+[r.end or r.t]):
        if b-a<.35: print(f'!! {r.name}: cut {a:.2f}-{b:.2f}')
    _w(r)
Reel.write=_checked
