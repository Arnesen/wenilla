# sheet.py <video name> <file> [cuts] [fractions] [width] [cols]: pictures of the cuts on one sheet, scout/<name>.png
import sys,subprocess,tomllib,glob,os
from concurrent.futures import ThreadPoolExecutor
n,f=sys.argv[1:3]; e=tomllib.load(open(n+'/edit.toml','rb')); cuts=e['cut']; END=e['seconds']; src=f'{n}/{f}'
a=lambda i,d: sys.argv[i] if len(sys.argv)>i and sys.argv[i] else d
pick=[int(x) for x in a(3,','.join(map(str,range(len(cuts))))).split(',')]; fr=[float(x) for x in a(4,'.2,.8').split(',')]; W=int(a(5,270)); C=int(a(6,9))
T=[(i,cuts[i]['at']+((cuts[i+1]['at'] if i+1<len(cuts) else END)-cuts[i]['at'])*q) for i in pick for q in fr]
os.makedirs(f'scout/_{n}',exist_ok=True)
for g in glob.glob(f'scout/_{n}/*.png'): os.remove(g)
def g(x):
    k,(i,t)=x; subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',src,'-frames:v','1','-vf',f"scale={W}:-2,drawtext=text='{i}  {t:.1f}':fontsize=16:fontcolor=white:borderw=2:x=4:y=4:fontfile=props/fonts/FRIZQT__.TTF",f'scout/_{n}/{k:03}.png'])
with ThreadPoolExecutor(8) as ex: list(ex.map(g,enumerate(T)))
subprocess.run(['ffmpeg','-v','error','-y','-start_number','0','-i',f'scout/_{n}/%03d.png','-frames:v','1','-vf',f'trim=end_frame={len(T)},tile={C}x{-(-len(T)//C)}',f'scout/{n}.png'])
