from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageChops
import numpy as np
W=1080
def grid():
    bg=Image.new('RGB',(W,W),(4,10,20)); d=ImageDraw.Draw(bg)
    for i in range(0,W,30):
        c=(10,32,48) if i%150 else (16,55,78)
        d.line([(i,0),(i,W)],fill=c); d.line([(0,i),(W,i)],fill=c)
    return bg
def glow(mask,color):
    m=Image.fromarray(mask.astype('uint8')*255)
    out=Image.new('RGB',(W,W))
    for r,a in((14,.5),(5,.8),(0,1)):
        mm=m.filter(ImageFilter.GaussianBlur(r)) if r else m
        col=Image.new('RGB',(W,W),tuple(int(c*a) for c in color))
        out=ImageChops.add(out,ImageChops.multiply(col,mm.convert('RGB')))
    return out
def fit(im,box=960):
    im=im.copy(); im.thumbnail((box,box),Image.LANCZOS)
    c=Image.new('RGB',(W,W),(255,255,255)); c.paste(im,((W-im.width)//2,(W-im.height)//2)); return c
# PRIMA
a=fit(Image.open('pianta-prima.jpg').convert('RGB').crop((90,370,1180,1330)))
g=np.asarray(a.convert('L')).astype(int)
lines=g<90
glow(lines,(60,200,255)).save('prima_glow.png'); bg=grid(); out=ImageChops.add(bg,glow(lines,(60,200,255)))
out.save('prima-blueprint.png')
