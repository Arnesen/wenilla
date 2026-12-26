# scd.py shots.py: one picture from each camera place, on scout/rooms.png. The file calls s(take, mark, x, y, z, distance, angle, height, fov, exposure, minute)
import sys; sys.path.insert(0,'.'); import here
import subprocess,os,sys,json
from concurrent.futures import ThreadPoolExecutor
S=[]
def s(take,mark,x,y,z,d,a,h,f=62,e=1.3,m=None,sec=.2): S.append((take,mark,x,y,z,d,a,h,f,e,m))
exec(open(sys.argv[1]).read())
def sheet(n,c=7):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(c*280,((n+c-1)//c)*498)); d=ImageDraw.Draw(im); F=ImageFont.load_default(22)
    for i in range(n):
        if not os.path.exists(f'sd/{i}.png'): print('none',i); continue
        x,y=(i%c)*280,(i//c)*498; im.paste(Image.open(f'sd/{i}.png').convert('RGB').resize((280,498)),(x,y)); d.text((x+5,y+4),f'{i} {S[i][1]} {S[i][6]}',font=F,fill='yellow',stroke_width=2,stroke_fill='black')
    im.save("scout/rooms.png")
def go(i):
    t,mk,x,y,z,d,a,h,f,e,m=S[i]; o=f'sd/{i}'
    open(o+'.toml','w').write(f'from = 2.0\nmark = "{mk}"\nseconds = 0.1\nsamples = 1\nexposure = {e}\nhide = ["Lens","Pippa"]\n'+(f'minute = {m}\n' if m else '')+f'[[key]]\nat = 0.0\nlook = [{x},{y},{z}]\ndistance = {d}\nangle = {a}\nheight = {h}\nfov = {f}\n')
    r=subprocess.run([here.FILM,f'takes/{t}.take',o+'.toml',o+'.mp4','--size','360x640','--fps','24'],stdout=open(o+'.log','w'),stderr=subprocess.STDOUT); subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.mp4','-frames:v','1',o+'.png'])
for d in ('scout','sd'): os.makedirs(d,exist_ok=True)
with ThreadPoolExecutor(4) as p: list(p.map(go,range(len(S))))
sheet(len(S))
