from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageChops
W=1080
F=lambda s,w='Medium':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',s)
# coordinate dal render (px originali) -> tela
X0,Y0,S=100,115,980/960
def P(x,y): return (50+(x-X0)*S, 120+(y-Y0)*S)
def R(x1,y1,x2,y2): return [P(x1,y1),P(x2,y2)]
bg=Image.new('RGB',(W,W),(4,10,20)); d=ImageDraw.Draw(bg)
for i in range(0,W,30):
    c=(10,32,48) if i%150 else (16,55,78); d.line([(i,0),(i,W)],fill=c); d.line([(0,i),(W,i)],fill=c)
lay=Image.new('L',(W,W)); L=ImageDraw.Draw(lay)
gold=Image.new('L',(W,W)); G=ImageDraw.Draw(gold)
# perimetro e balcone
L.line([P(110,310),P(110,130),P(305,130),P(305,120),P(635,120),P(635,245)],fill=255,width=5)
L.line([P(110,310),P(100,310),P(100,915),P(1060,915),P(1060,245),P(635,245)],fill=255,width=5)
L.line([P(305,245),P(635,245)],fill=255,width=3)
L.line([P(110,310),P(305,310),P(305,245)],fill=255,width=3)
# vano ascensore
L.rectangle(R(115,725,245,905),outline=255,width=4); L.line([P(130,740),P(230,890)],fill=255,width=2); L.line([P(230,740),P(130,890)],fill=255,width=2)
# stanze nuove (oro)
rooms=[((125,320,385,625),'CAMERA 1'),((675,250,1040,550),'CAMERA 2'),((775,565,1040,900),'CAMERA 3'),
       ((495,765,765,880),'BAGNO 2'),((390,250,670,650),'')]
G.line([P(120,640),P(300,640),P(300,900),P(250,900),P(250,725),P(120,725),P(120,640)],fill=255,width=4)
for (x1,y1,x2,y2),t in rooms: G.rectangle(R(x1,y1,x2,y2),outline=255,width=4)
G.rectangle(R(605,280,660,650),outline=255,width=2)   # cucina lineare
def glow(m,col):
    out=Image.new('RGB',(W,W))
    for r,a in((12,.55),(4,.85),(0,1)):
        mm=m.filter(ImageFilter.GaussianBlur(r)) if r else m
        out=ImageChops.add(out,ImageChops.multiply(Image.new('RGB',(W,W),tuple(int(c*a) for c in col)),mm.convert('RGB')))
    return out
glow(lay,(60,200,255)).save('prog_cyan.png'); glow(gold,(240,185,80)).save('prog_gold.png')
img=ImageChops.add(bg,glow(lay,(60,200,255))); img=ImageChops.add(img,glow(gold,(240,185,80)))
labs=Image.new('RGBA',(W,W),(0,0,0,0)); t=ImageDraw.Draw(labs)
def lab(x,y,s,c=(255,226,150),f=34):
    p=P(x,y); t.text(p,s,font=F(f),fill=c,anchor='mm')
lab(255,470,'CAMERA 1'); lab(855,400,'CAMERA 2'); lab(905,730,'CAMERA 3')
lab(497,420,'SOGGIORNO',f=30); lab(636,470,'CUCINA',f=18); lab(180,680,'BAGNO 1',f=26); lab(630,822,'BAGNO 2',f=28)
lab(440,720,'INGRESSO',(150,225,255),28); lab(250,200,'BALCONE',(150,225,255),32)
# caldaia sul balcone
cx,cy=P(570,175); t.rounded_rectangle([cx-26,cy-26,cx+26,cy+26],8,outline=(255,120,60),width=4); t.text((cx-95,cy+2),'CALDAIA',font=F(20,'Bold'),fill=(255,150,90),anchor='mm')
t.text((540,60),'PROGETTO',font=F(44,'Bold'),fill=(240,190,90),anchor='mm')
t.text((540,1040),'Render di progetto · Casal Bertone, Roma',font=F(26),fill=(150,190,210),anchor='mm')
labs.save('prog_labels.png'); img=img.convert('RGBA'); img.alpha_composite(labs); img.convert('RGB').save('progetto-blueprint.png')
