import sys,runpy
TS=sys.argv[2]
sys.argv=['render3.py',sys.argv[1],'0']
src=open('render3.py').read().split("N=int((TEND")[0]
g={}; exec(compile(src,'r2','exec'),g)
from PIL import Image
ts=[float(x) for x in TS.split(',')]
ims=[g['frame'](t).resize((360,640)) for t in ts]
c=Image.new('RGB',(360*len(ims),640)); [c.paste(im,(i*360,0)) for i,im in enumerate(ims)]; c.save('chk2.png')
