# wmoat.py Map x y name cx cy cz r : doodads and groups of the building `name` near a point
import sys,struct,math; sys.path.insert(0,'.'); import props
from adt import tile
def chunks(b):
    p=0;c={}
    while p+8<=len(b):
        n,s=b[p:p+4][::-1].decode('latin1'),struct.unpack('<I',b[p+4:p+8])[0]; c.setdefault(n,b[p+8:p+8+s]); p+=8+s
    return c
m,x,y,name=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; cx,cy,cz,R=map(float,sys.argv[5:9])
c=chunks(open(tile(m,x,y),'rb').read()); W=17066.6666; off=struct.unpack(f"<{len(c['MWID'])//4}I",c['MWID'])
for k in range(0,len(c['MODF']),64):
    r=c['MODF'][k:k+64]; n=struct.unpack('<I',r[:4])[0]; nm=c['MWMO'][off[n]:c['MWMO'].index(b'\0',off[n])].decode()
    if name in nm.lower(): v=struct.unpack('<12f',r[8:56]); ox,oy,oz=W-v[2],W-v[0],v[1]; ry=v[4]; path=nm
f='props/tmp/w_'+name+'.wmo'; props.ex('extract',path,f); b=chunks(open(f,'rb').read())
def at(x,y,z): a=math.radians(ry+180); return ox+x*math.cos(a)-y*math.sin(a),oy+x*math.sin(a)+y*math.cos(a),oz+z
out=[]
for i in range(len(b['MODD'])//40):
    q=b['MODD'][i*40:i*40+40]; no=struct.unpack('<I',q[:4])[0]&0xffffff; p=at(*struct.unpack('<3f',q[4:16])); n=b['MODN'][no:b['MODN'].index(b'\0',no)].decode('latin1').split('\\')[-1]
    d=math.dist(p,(cx,cy,cz))
    if d<R: out.append((round(d),n,[round(v,1) for v in p]))
for o in sorted(out)[:60]: print(*o)
for i in range(struct.unpack('<I',b['MOHD'][4:8])[0]):
    fl,*g,no=struct.unpack('<I6fi',b['MOGI'][i*32:i*32+32]); n=b['MOGN'][no:b['MOGN'].index(b'\0',no)].decode('latin1') if no>=0 else ''
    p=at((g[0]+g[3])/2,(g[1]+g[4])/2,g[2])
    if math.dist(p[:2],(cx,cy))<R*2: print('GROUP',i,n,[round(v) for v in p],[round(g[j+3]-g[j]) for j in range(3)])
