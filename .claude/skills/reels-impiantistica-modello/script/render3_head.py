import json, math, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
R='/home/user/mdedilgroup-sito/'; SP=sys.argv[1]; TEND=float(sys.argv[2]) if len(sys.argv)>2 else None
W,H,FPS=1080,1920,30; T=1.12
CY=(70,210,255); GOLD=(214,172,72); GOLD2=(240,190,90); WHITE=(255,255,255); NAVY=(4,10,20); BLACK=(14,13,11)
FD='/usr/share/fonts/opentype/inter/'
F=lambda n,s: ImageFont.truetype(FD+n,s)
MONO=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
fHook=F('InterDisplay-Black.otf',92); fSub=F('InterDisplay-SemiBold.otf',54); fChip=F('InterDisplay-Bold.otf',40)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
v=lambda s: s/T   # tempo voce -> tempo video
words=[(w['text'],v(w['start_ms']/1000),v(w['end_ms']/1000)) for w in json.load(open(SP+'/words3.json'))]
def wt(txt,n=1):  # inizio della n-esima parola uguale
    k=0
    for w in words:
        if w[0].lower().strip('.,:')==txt.lower():
            k+=1
            if k==n: return w[1]
    raise KeyError(txt)
lines=[];cur=[]
for w in words:
    cur.append(w)
    if len(' '.join(x[0] for x in cur))>=18 or w[0][-1] in '.,:': lines.append(cur);cur=[]
if cur: lines.append(cur)
CLOSE=v(53.4); END=v(58.0)+0.8
# ---- sezioni (tempo video)
S_INFO=v(4.5); S_PRIMA=1e9; S_PROG=v(9.3); S_DEMO=v(14.3)
# ---- livelli planimetrie
PS=840; PX=(W-PS)//2; PY=540
L=lambda n: Image.open(SP+'/'+n).resize((PS,PS),Image.LANCZOS)
prima=L('prima_glow.png'); pcy=L('prog_cyan.png'); pgo=L('prog_gold.png'); plab=Image.open(SP+'/prog_labels.png').resize((PS,PS),Image.LANCZOS)
# griglia di sfondo
grid=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(grid)
for i in range(0,max(W,H),30):
    c=(9,28,44) if i%150 else (15,50,72)
    d.line([(i,0),(i,H)],fill=c); d.line([(0,i),(W,i)],fill=c)
vig=Image.new('L',(W,H),0); ImageDraw.Draw(vig).ellipse((-300,-200,W+300,H+200),fill=255); vig=vig.filter(ImageFilter.GaussianBlur(160))
grid=Image.composite(grid,Image.new('RGB',(W,H),(1,3,7)),vig)
logo=Image.open(R+'img/logo-md-edil-group.webp').convert('RGBA'); lw=150
logo_s=logo.resize((lw,round(logo.height*lw/logo.width)),Image.LANCZOS)
logoB=Image.open(R+'img/logo-md-edil-group-grande.webp').convert('RGBA')
def wipe(img,p,axis='y'):
    m=Image.new('L',img.size,0); dd=ImageDraw.Draw(m)
    if axis=='y': dd.rectangle((0,0,img.width,int(img.height*p)),fill=255)
    else: dd.rectangle((0,0,int(img.width*p),img.height),fill=255)
    return m
def hud(fr,t):
    d=ImageDraw.Draw(fr,'RGBA'); a=ease(t/0.6)
    c=CY+(int(200*a),); m=MONO(22)
    # angoli attorno alla pianta
    for (x,y,sx,sy) in [(PX-20,PY-20,1,1),(PX+PS+20,PY-20,-1,1),(PX-20,PY+PS+20,1,-1),(PX+PS+20,PY+PS+20,-1,-1)]:
        d.line([(x,y),(x+50*sx,y)],fill=c,width=4); d.line([(x,y),(x,y+50*sy)],fill=c,width=4)
    d.text((PX-20,PY-58),'MD-EDIL // PROJECT SCAN',font=m,fill=c)
    d.text((PX+PS+20-d.textlength('41.896°N 12.536°E',font=m),PY-58),'41.896°N 12.536°E',font=m,fill=c)
    blink=(int(t*2)%2==0)
    d.text((PX-20,PY+PS+34),('● ' if blink else '  ')+f'REC  T+{t:05.2f}s',font=m,fill=(255,90,80,int(220*a)))
    d.text((PX+PS+20-d.textlength('CASAL BERTONE · ROMA',font=m),PY+PS+34),'CASAL BERTONE · ROMA',font=m,fill=c)
def scanline(fr,y,a=1.0):
    g=Image.new('RGBA',(W,60),(0,0,0,0)); dd=ImageDraw.Draw(g)
    for k in range(60): dd.line([(0,k),(W,k)],fill=CY+(int(a*120*math.exp(-abs(k-30)/7)),))
    fr.alpha_composite(g,(0,int(y)-30))
def chips(fr,t,items,y=310):
    d=ImageDraw.Draw(fr,'RGBA'); fC=fChip if len(items)<4 else F('InterDisplay-Bold.otf',32); ws=[d.textlength(s,font=fC)+(56 if len(items)<4 else 36) for s,_ in items]; x=(W-sum(ws)-16*(len(ws)-1))/2
    for (s,t0),w in zip(items,ws):
        a=ease((t-t0)/0.25)
        if a>0:
            yy=y+int(30*(1-a))
            d.rounded_rectangle((x,yy,x+w,yy+72),14,fill=(4,20,34,int(220*a)),outline=CY+(int(255*a),),width=3)
            d.text((x+w/2,yy+36),s,font=fC,fill=(255,255,255,int(255*a)),anchor='mm')
        x+=w+16
def title(fr,t,txt,col,y=250):
    d=ImageDraw.Draw(fr,'RGBA'); a=ease(t/0.3); m=MONO(34)
    n=int(len(txt)*min(1,t/0.5)); s=txt[:n]+('_' if int(t*6)%2 else ' ')
    d.text((W/2,y),s,font=m,fill=col+(int(255*a),),anchor='mm')
def hook(fr,t):
    d=ImageDraw.Draw(fr,'RGBA'); a=ease(t/0.3)
    for j,(seg,hl) in enumerate([('COSTRUITA PRIMA',False),('AL COMPUTER',True)]):
        w=d.textlength(seg,font=fHook); x=(W-w)/2; y=232+j*112+int(40*(1-a))
        if hl: d.rectangle((x-20,y+6,x+w+20,y+106),fill=GOLD+(int(255*a),))
        d.text((x,y),seg,font=fHook,fill=(BLACK if hl else WHITE)+(int(255*a),),stroke_width=0 if hl else 3,stroke_fill=(0,0,0,int(200*a)))
def subs(fr,t,yb=1462):
    act=[l for l in lines if l[0][1]<=t]
    if not act: return
    cur=act[-1]
    if t>cur[-1][2]+0.5: return
    d=ImageDraw.Draw(fr,'RGBA'); a=ease((t-cur[0][1])/0.18)
    txt=' '.join(x[0] for x in cur); tw=d.textlength(txt,font=fSub); x=(W-tw)/2; y=yb+int(30*(1-a))
    d.rounded_rectangle((x-30,y-14,x+tw+30,y+76),16,fill=(2,12,22,int(190*a)),outline=CY+(int(160*a),),width=2)
    for wd in cur:
        ww=d.textlength(wd[0],font=fSub)
        on=wd[1]<=t
        if on and t<=wd[2]+0.15: d.rounded_rectangle((x-6,y-4,x+ww+6,y+66),10,fill=CY+(int(230*a),))
        d.text((x,y),wd[0],font=fSub,fill=((4,10,20) if (on and t<=wd[2]+0.15) else (255,255,255))+(int(255*a),))
        x+=ww+d.textlength(' ',font=fSub)
def glitch(fr,amt):
    if amt<=0: return fr
    r,g,b=fr.convert('RGB').split(); o=int(18*amt)
    fr=Image.merge('RGB',(ImageChops.offset(r,o,0),g,ImageChops.offset(b,-o,0)))
    d=ImageDraw.Draw(fr); random.seed(int(amt*1000))
    for _ in range(int(8*amt)):
        y=random.randint(0,H-40); h=random.randint(4,30); sh=random.randint(-60,60)
        fr.paste(fr.crop((0,y,W,y+h)),(sh,y))
    return fr.convert('RGBA')
def planscene(t,bare=False):
    fr=grid.copy().convert('RGBA')
    if t<S_PROG:
        p=ease(t/v(3.0)); layer=Image.new('RGB',(PS,PS)); layer.paste(prima,(0,0),wipe(prima,p))
        fr.paste(ImageChops.add(fr.crop((PX,PY,PX+PS,PY+PS)).convert('RGB'),layer),(PX,PY))
        if p<1: scanline(fr,PY+PS*p)
        if t<S_INFO: hook(fr,t)
        elif t<S_PRIMA: chips(fr,t,[('70 m²',wt('70')),('5° PIANO',wt('quinto')),('ROMA',wt('Casal'))])
        else:
            title(fr,t-S_PRIMA,'> STATO DI FATTO',CY,262)
            chips(fr,t,[('1 CAMERA',wt('una')),('CUCINA CHIUSA',wt('cucina')),('1 BAGNO',wt('un'))],310)
    else:
        tp=t-S_PROG; p=ease(tp/1.2)
        base=ImageChops.add(Image.composite(Image.new('RGB',(PS,PS)),prima.convert('RGB'),wipe(prima,p,'x')),Image.composite(pcy.convert('RGB'),Image.new('RGB',(PS,PS)),wipe(pcy,p,'x')))
        q=ease((tp-0.4)/1.3); gl=Image.composite(pgo.convert('RGB'),Image.new('RGB',(PS,PS)),wipe(pgo,q,'y'))
        lay=ImageChops.add(base,gl)
        fr.paste(ImageChops.add(fr.crop((PX,PY,PX+PS,PY+PS)).convert('RGB'),lay),(PX,PY))
        if p<1: 
            g=Image.new('RGBA',(8,PS),CY+(230,)); fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(2)),(PX+int(PS*p),PY))
        la=ease((tp-1.4)/0.5)
        if la>0: fr.alpha_composite(Image.eval(plab,lambda x:x) if la>=1 else Image.blend(Image.new('RGBA',plab.size,(0,0,0,0)),plab,la),(PX,PY))
        if not bare: title(fr,tp,'> PROGETTO',GOLD2,262)
        if not bare: chips(fr,t,[('3 CAMERE',wt('tre')),('CUCINA A VISTA',wt('cucina')),('2 BAGNI',wt('due'))],310)
    hud(fr,t)
    return fr
def closing(t):
    fr=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(fr,'RGBA')
    a=ease(t/0.5); lw2=560; lg=logoB.resize((lw2,round(logoB.height*lw2/logoB.width)),Image.LANCZOS)
    y=300+int(40*(1-a)); fr.paste(lg,((W-lw2)//2,y),Image.eval(lg.split()[3],lambda q:int(q*a)).convert('L'))
    sx=int(-300+(t%3.0)/3.0*1700)
    sw=Image.new('L',(W,H),0); ImageDraw.Draw(sw).polygon([(sx,y),(sx+90,y),(sx-30,y+lg.height),(sx-120,y+lg.height)],fill=70); sw=sw.filter(ImageFilter.GaussianBlur(20))
    mask=Image.new('L',(W,H),0); mask.paste(lg.split()[3],((W-lw2)//2,y)); fr.paste((255,255,255),(0,0),ImageChops.multiply(sw,mask))
    b=ease((t-0.4)/0.5); ct=lambda yy,s,f,c: d.text((W/2,yy),s,font=f,fill=c,anchor='mt')
    ct(840,'SOPRALLUOGO E PREVENTIVO',F('InterDisplay-SemiBold.otf',44),(255,255,255,int(255*b)))
    ct(900,'GRATUITO',F('InterDisplay-Black.otf',110),GOLD+(int(255*b),))
    c=ease((t-0.8)/0.5); p=1+0.04*math.sin(t*5); pw,ph=int(760*p),int(130*p); x0,y0=(W-pw)//2,1110-(ph-130)//2
    d.rounded_rectangle((x0,y0,x0+pw,y0+ph),ph//2,fill=GOLD+(int(255*c),))
    d.text((W/2,y0+ph/2),'+39 328 214 5266',font=F('InterDisplay-Black.otf',int(66*p)),fill=BLACK+(int(255*c),),anchor='mm')
    ct(1290,'Chiama o scrivi su WhatsApp',F('InterDisplay-Medium.otf',40),(255,255,255,int(230*c)))
    ct(1520,'ROMA E TUTTA LA REGIONE LAZIO',F('InterDisplay-SemiBold.otf',38),(200,194,182,int(230*c)))
    return fr
