# adt.py map x0 x1 y0 y1: what stands where, by the map files
import sys,struct,os,collections
sys.path.insert(0,'.'); import props
def tile(m,x,y):
    i,j=int(32-y/533.3333),int(32-x/533.3333); o=f'props/tmp/{m}_{i}_{j}.adt'
    if not os.path.exists(o): props.ex('extract',f'World\\Maps\\{m}\\{m}_{i}_{j}.adt',o)
    return o if os.path.exists(o) else None
def read(f):
    b=open(f,'rb').read(); p=0; c={}
    while p+8<=len(b):
        n,s=b[p:p+4][::-1].decode('latin1'),struct.unpack('<I',b[p+4:p+8])[0]; c.setdefault(n,b[p+8:p+8+s]); p+=8+s
    nm=lambda blob,off: blob[off:blob.index(b'\0',off)].decode('latin1')
    def names(a,i): ids=struct.unpack(f'<{len(c[i])//4}I',c[i]); return [nm(c[a],o) for o in ids]
    out=[]; W=17066.6666
    for kind,a,i,d,sz in(('M','MMDX','MMID','MDDF',36),('W','WMO','WMID','MODF',64)):
        a='MWMO' if kind=='W' else a; i='MWID' if kind=='W' else i
        if not c.get(d): continue
        N=names(a,i)
        for k in range(0,len(c[d]),sz):
            n,_,x,z,y,rx,ry,rz=struct.unpack('<2I6f',c[d][k:k+32]); out.append((kind,N[n].split('\\')[-1],round(W-y),round(W-x),round(z),round(ry)))
    return out
if __name__=='__main__':
    m=sys.argv[1]; x0,x1,y0,y1=map(float,sys.argv[2:6]); seen=set(); x=x0
    while x<=x1+532:
        y=y0
        while y<=y1+532:
            f=tile(m,x,y)
            if f and f not in seen: seen.add(f)
            y+=533.33
        x+=533.33
    C=collections.defaultdict(list)
    for f in seen:
        for k,n,X,Y,Z,r in read(f): C[k,n].append((X,Y,Z,r))
    for (k,n),v in sorted(C.items(),key=lambda i:len(i[1])):
        v=sorted(set(v))
        if len(v)<=int(sys.argv[6]) if len(sys.argv)>6 else 3: print(k,n,v[:3])
