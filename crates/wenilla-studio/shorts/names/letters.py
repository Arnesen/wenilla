import sys,os,math; sys.path.insert(0,'.')
import props
from PIL import Image,ImageDraw
def lay(lines,f,W,y0,lh):
    out=[]
    for k,l in enumerate(lines):
        w=sum(f.getlength(c) for c in l); x=(W-w)/2
        for c in l:
            if c!=' ': out.append((c,x+f.getlength(c)/2,y0+k*lh))
            x+=f.getlength(c)
    return out
def fly(tag,a,b,n=20,size=150,W=1000,H=420,ca=(255,255,255),cb=(255,209,0)):
    f=props.font('FRIZQT__',size); A=lay(a,f,W,110,190); B=lay(b,f,W,110,190); used=set(); pairs=[]
    for c,x,y in A:
        js=[j for j,(d,_,_) in enumerate(B) if d==c and j not in used]
        if not js: raise SystemExit((tag,c,'has no place'))
        j=min(js,key=lambda j:(B[j][1]-x)**2+(B[j][2]-y)**2); used.add(j); pairs.append((c,x,y,B[j][1],B[j][2]))
    assert len(used)==len(B),(tag,'letters left over')
    os.makedirs('props/names',exist_ok=True)
    for k in range(n+1):
        t=k/n; e=t*t*(3-2*t); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        for i,(c,x,y,X,Y) in enumerate(pairs):
            s=math.sin(math.pi*e)*(60 if i%2 else -60)*(1 if abs(X-x)>5 else 0); col=tuple(int(p+(q-p)*e) for p,q in zip(ca,cb))
            d.text((x+(X-x)*e,y+(Y-y)*e+s),c,font=f,fill=col+(255,),anchor='mm',stroke_width=8,stroke_fill=(0,0,0,255))
        im.save(f'props/names/{tag}{k:02}.png')
fly('hem',['HEMET','NESINGWARY'],['ERNEST','HEMINGWAY'],size=135)
fly('aje',['AJECK','ROUACK'],['JACK','KEROUAC'])
fly('lui',['MUIGIN','LARION'],['LUIGIN','MARION'])
W=Image.new('RGB',(1500,630),(60,90,60))
for i,t in enumerate(('hem','aje','lui')):
    for k,n in enumerate((0,9,20)): im=Image.open(f'props/names/{t}{n:02}.png').resize((500,210)); W.paste(im,(500*i,210*k),im)
W.save('scout/letters.png')
f=props.font('FRIZQT__',150); im=Image.new('RGBA',(1000,420),(0,0,0,0)); d=ImageDraw.Draw(im)
for c,x,y in lay(['LUIGI','MARIO'],f,1000,110,190): d.text((x,y),c,font=f,fill=(255,209,0,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0,255))
im.save('props/names/luiend.png')
