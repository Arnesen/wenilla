# finds stretches of a video with almost no detail (scenery missing). usage: blank.py file...
import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    W,H=108,192; p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=5,crop=1080:1300:0:250,scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(float)
    b=np.concatenate([a[:,:96],a[:,150:]],1)          # leave the caption band out
    d=np.abs(np.diff(b[:,:,8:-8],axis=2)); q=(d>2.5).mean((1,2))
    t=[i/5 for i in range(len(q)) if q[i]<float(__import__("os").environ.get("Q",".02"))]; g=[]
    for x in t:
        if g and x-g[-1][1]<.41: g[-1][1]=x
        else: g.append([x,x])
    print(f.split('/')[-1],[(round(x,1),round(y-x+.2,1)) for x,y in g],flush=True)
