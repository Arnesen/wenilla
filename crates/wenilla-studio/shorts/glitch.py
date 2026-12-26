# glitch.py file...: finds a picture that jumps just after a cut or a flash of a few frames (a shot that began before its people had loaded)
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
W,H=27,48
def look(f):
    b=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f,'-vf',f'fps=30,scale={W}:{H}:flags=area','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,H,W).astype(float); a=a[:,7:34]   # leave out the title and the captions
    d=np.abs(a[1:]-a[:-1]).mean((1,2)); j=[i+1 for i in range(len(d)) if d[i]>9 and d[i]>4*np.median(d[max(0,i-6):i+7])]
    out=[(round(p/30,2),q-p) for p,q in zip(j,j[1:]) if q-p<=12]
    return f"{f}: {len(j)} jumps; short ones: {out or 'none'}"
with ThreadPoolExecutor(3) as x:
    for s in x.map(look,sys.argv[1:]): print(s,flush=True)
