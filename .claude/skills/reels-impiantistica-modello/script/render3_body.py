from PIL import ImageEnhance, ImageOps
SEG=SP+'/dl/seg/'
import os
def segframe(n,i):
    fs=sorted(os.listdir(SEG+n)); i=max(0,min(len(fs)-1,int(i)))
    return Image.open(SEG+n+'/'+fs[i]).convert('RGBA')
_last={}
def lastframe(n):
    if n not in _last: _last[n]=segframe(n,1e9)
    return _last[n]
RED=(255,80,70); MINT=(120,255,210); BLUE=(70,140,255); WH=(235,245,255)
def scanmode(im,a):
    if a<=0: return im
    g=ImageOps.grayscale(im.convert('RGB')).convert('RGB')
    tint=ImageChops.multiply(g,Image.new('RGB',im.size,(150,215,255)))
    tint=ImageEnhance.Brightness(tint).enhance(0.72)
    out=Image.blend(im.convert('RGB'),tint,0.75*a).convert('RGBA')
    gl=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(gl)
    for i in range(0,max(W,H),60):
        d.line([(i,0),(i,H)],fill=CY+(int(22*a),)); d.line([(0,i),(W,i)],fill=CY+(int(22*a),))
    out.alpha_composite(gl); return out
def glowlayer(draw_fn):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); draw_fn(ImageDraw.Draw(L))
    a=L.split()[3]; b1=L.filter(ImageFilter.GaussianBlur(10)); b2=L.filter(ImageFilter.GaussianBlur(3))
    out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(b1); out.alpha_composite(b1); out.alpha_composite(b2); out.alpha_composite(L)
    return out
def partial(pts,p):
    if p>=1: return pts
    seg=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(seg); goal=tot*max(0,p); out=[pts[0]]
    for i,s in enumerate(seg):
        if goal>=s: out.append(pts[i+1]); goal-=s
        else:
            k=goal/s if s else 0; out.append((pts[i][0]+(pts[i+1][0]-pts[i][0])*k,pts[i][1]+(pts[i+1][1]-pts[i][1])*k)); break
    return out
fLab=F('InterDisplay-Bold.otf',30); fLab2=F('InterDisplay-SemiBold.otf',24)
def path(d,pts,col,p,w=5):
    q=partial(pts,p)
    if len(q)>1: d.line(q,fill=col+(255,),width=w,joint='curve')
    if 0<p<1: x,y=q[-1]; d.ellipse((x-9,y-9,x+9,y+9),fill=(255,255,255,255))
def node(d,x,y,col,t,label,sub=None,side=1,dy=0,at=None):
    a=ease(t/0.3)
    if a<=0: return
    r=14+4*math.sin(t*6)
    d.ellipse((x-r-10,y-r-10,x+r+10,y+r+10),outline=col+(int(160*a),),width=3)
    d.rounded_rectangle((x-13,y-13,x+13,y+13),4,fill=col+(int(255*a),))
    d.ellipse((x-6,y-5,x-2,y-1),fill=(10,20,30,int(255*a))); d.ellipse((x+2,y-5,x+6,y-1),fill=(10,20,30,int(255*a)))
    if label:
        lx=x+side*60; ly=y-70+dy
        if at:
            tw=max(d.textlength(label,font=fLab),d.textlength(sub,font=fLab2) if sub else 0); bx0,ly=at
            d.line([(x-16,y),(bx0+tw+30,ly+26)],fill=col+(int(255*a),),width=3)
            d.rounded_rectangle((bx0,ly-12,bx0+tw+30,ly+(66 if sub else 40)),10,fill=(3,14,26,int(225*a)),outline=col+(int(255*a),),width=2)
            d.text((bx0+15,ly-6),label,font=fLab,fill=(255,255,255,int(255*a)))
            if sub: d.text((bx0+15,ly+30),sub,font=fLab2,fill=col+(int(255*a),))
            return
        tw=max(d.textlength(label,font=fLab),d.textlength(sub,font=fLab2) if sub else 0)
        bx0=lx if side>0 else lx-tw-30
        bx0=max(20,min(W-tw-50,bx0)); lx=bx0 if side>0 else bx0+tw+30
        d.line([(x+side*18,y-18),(lx,ly+20)],fill=col+(int(255*a),),width=3)
        d.rounded_rectangle((bx0,ly-12,bx0+tw+30,ly+(66 if sub else 40)),10,fill=(3,14,26,int(225*a)),outline=col+(int(255*a),),width=2)
        d.text((bx0+15,ly-6),label,font=fLab,fill=(255,255,255,int(255*a)))
        if sub: d.text((bx0+15,ly+30),sub,font=fLab2,fill=col+(int(255*a),))
def box3d(d,base,h,vp,k,col,p):
    # base: [(xl,yb),(xr,yb)] lato contro parete; si estende verso chi guarda
    (x1,y1),(x2,y2)=base
    f1=(x1+(x1-vp[0])*k,y1+(y1-vp[1])*k); f2=(x2+(x2-vp[0])*k,y2+(y2-vp[1])*k)
    s=1+k; up=lambda pt,hh: (pt[0],pt[1]-hh)
    bl=[(x1,y1),(x2,y2),f2,f1,(x1,y1)]
    top=[up((x1,y1),h),up((x2,y2),h),up(f2,h*s),up(f1,h*s),up((x1,y1),h)]
    ea=ease(p*2); eb=ease(p*2-1)
    path(d,bl,col,ea,4)
    if eb>0:
        for a_,b_ in zip(bl[:4],top[:4]): d.line([a_,(a_[0]+(b_[0]-a_[0])*eb,a_[1]+(b_[1]-a_[1])*eb)],fill=col+(255,),width=3)
        path(d,top,col,eb,4)
        # testiera
        d.line([up((x1,y1),h),up((x1,y1),h*2.6*eb if eb<1 else h*2.6)],fill=col+(255,),width=4)
        d.line([up((x2,y2),h),up((x2,y2),h*2.6*eb if eb<1 else h*2.6)],fill=col+(255,),width=4)
        if eb>=1: d.line([up((x1,y1),h*2.6),up((x2,y2),h*2.6)],fill=col+(255,),width=4)
def freeze(n,t0,t,draw,title_txt=None,focus=(W/2,H/2),zmax=0.05):
    tt=t-t0; z=1+zmax*ease(tt/2.5)
    base=scanmode(lastframe(n),ease(tt/0.4))
    ov=glowlayer(lambda d: draw(d,tt))
    base.alpha_composite(ov)
    cw,ch=W/z,H/z; x0=max(0,min(W-cw,focus[0]-cw/2)); y0=max(0,min(H-ch,focus[1]-ch/2))
    fr=base.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.BILINEAR)
    if title_txt: title(fr,tt,title_txt,CY,262)
    return fr
def play(n,t0,t1,t,start=0,speed=1.0):
    i=(start+(t-t0)*speed)*30
    return segframe(n,i)
# ---------- tempi (video)
T_ENTRA=v(14.5); T_CAM=v(18.8); T_SOG=v(25.0); T_BAG=v(32.8); T_CANT=v(37.7); T_CORR=v(40.3); T_FINE=v(50.1)
VPc=(640,880)
def d_camera(d,tt):
    t=tt+T_CAM
    box3d(d,[(395,1200),(615,1200)],60,VPc,0.95,GOLD2,(t-T_CAM-0.2)/1.4)
    tp=wt('prese')
    path(d,[(340,1420),(340,1125)],CY,(t-tp)/0.5); path(d,[(670,1420),(670,1125)],CY,(t-tp-0.15)/0.5)
    node(d,340,1125,CY,t-tp-0.4,'PRESA + USB','lato letto',-1,0,(60,700)); node(d,670,1125,CY,t-tp-0.55,'PRESA + USB','lato letto',1)
    ttv=wt('presa'); q=ease((t-ttv)/0.6)
    if q>0:
        quad=[(110,880),(265,930),(265,1065),(110,1085),(110,880)]; path(d,quad,GOLD2,q,4)
    path(d,[(185,1420),(185,1130)],CY,(t-ttv-0.3)/0.5)
    node(d,185,1130,CY,t-ttv-0.7,'PRESA TV','+ antenna',1,0,(60,1290))
    ta=wt('condizionatore'); q=ease((t-ta)/0.6)
    if q>0:
        path(d,[(410,640),(600,640),(600,705),(410,705),(410,640)],MINT,q,4)
        for k in range(4): d.line([(425,690-k*10),(425+160*q,690-k*10)],fill=MINT+(int(160*q),),width=2)
    path(d,[(600,672),(640,672),(640,600),(1000,600)],MINT,(t-ta-0.4)/0.7,4)
    node(d,505,672,MINT,t-ta-0.3,'CONDIZIONATORE','split + linee frigorifere',1,0,(560,470))
def wallpt(u,h):
    top=600-110*u; bot=1150+150*u; x=790+290*u; return (x,bot-h*(bot-top))
def d_cucina(d,tt):
    t=tt+T_SOG; p=ease((t-T_SOG-0.1)/1.0)
    if p>0:
        base=[wallpt(0.05,0.0),wallpt(1.1,0.0),wallpt(1.1,0.34),wallpt(0.05,0.34),wallpt(0.05,0.0)]
        upper=[wallpt(0.05,0.56),wallpt(1.1,0.56),wallpt(1.1,0.82),wallpt(0.05,0.82),wallpt(0.05,0.56)]
        path(d,base,GOLD2,p,4); path(d,upper,GOLD2,ease((t-T_SOG-0.5)/1.0),3)
        for u in (0.3,0.55,0.8): 
            a_,b_=wallpt(u,0.0),wallpt(u,0.34*p); d.line([a_,b_],fill=GOLD2+(255,),width=2)
    ti=wt('induzione'); tf=wt('forno'); tl=wt('lavello'); tw_=wt('lavastoviglie')
    path(d,[wallpt(0.62,-0.02),wallpt(0.62,0.22)],CY,(t-ti+0.3)/0.5); node(d,*wallpt(0.62,0.22),CY,t-ti,'PIANO INDUZIONE','linea dedicata',-1,0,(330,800))
    path(d,[wallpt(0.92,-0.02),wallpt(0.92,0.12)],CY,(t-tf+0.3)/0.5); node(d,*wallpt(0.92,0.12),CY,t-tf,'FORNO','linea dedicata',-1,0,(330,920))
    x,y=wallpt(0.2,0.24)
    path(d,[(x-8,1500),(x-8,y)],BLUE,(t-tl+0.3)/0.5); path(d,[(x+8,1500),(x+8,y)],RED,(t-tl+0.3)/0.5)
    node(d,x,y,BLUE,t-tl,'LAVELLO','acqua calda e fredda',-1,0,(330,1040))
    x2,y2=wallpt(0.38,0.12); path(d,[(x2,1500),(x2,y2)],BLUE,(t-tw_+0.3)/0.5); node(d,x2,y2,BLUE,t-tw_,'LAVASTOVIGLIE','carico e scarico',-1,0,(330,1160))
def d_bagno(d,tt):
    t=tt+T_BAG
    tl=wt('lavabo'); tc=wt('wc'); tb=wt('bidet'); td=wt('doccia')
    path(d,[(60,1210),(1060,1210)],BLUE,(t-T_BAG-0.2)/1.0,4); path(d,[(60,1232),(1060,1232)],RED,(t-T_BAG-0.35)/1.0,4)
    path(d,[(870,1232),(870,1320)],RED,(t-tl+0.3)/0.4); path(d,[(900,1210),(900,1320)],BLUE,(t-tl+0.3)/0.4)
    node(d,885,1320,BLUE,t-tl,'LAVABO','calda e fredda',-1)
    path(d,[(430,1210),(430,1150)],BLUE,(t-tc+0.3)/0.4); node(d,430,1150,BLUE,t-tc,'WC','carico e scarico',1)
    path(d,[(140,1232),(140,1480)],RED,(t-tb+0.3)/0.4); path(d,[(165,1210),(165,1480)],BLUE,(t-tb+0.3)/0.4)
    node(d,152,1480,BLUE,t-tb,'BIDET',None,1)
    path(d,[(90,1232),(90,880)],RED,(t-td+0.3)/0.5); path(d,[(115,1210),(115,880)],BLUE,(t-td+0.3)/0.5)
    node(d,102,880,BLUE,t-td,'DOCCIA','miscelatore',1)
def tag(fr,t,x,y,label,col,sub=None,side=1,dy=0):
    L=glowlayer(lambda d: node(d,x,y,col,t,label,sub,side,dy)); fr.alpha_composite(L)
def lerp(a,b,k): return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
PLAN=lambda x,y:(PX+(50+(x-100)*980/960)*PS/1080, PY+(120+(y-115)*980/960)*PS/1080)
def rete(d,p):
    E=[[(360,880),(360,700),(255,700),(255,470)],[(360,700),(500,700),(500,450)],[(500,700),(632,700),(632,470)],[(632,700),(850,700),(850,400)],[(850,700),(905,700),(905,730)]]
    A=[[(570,175),(570,260),(632,260),(632,560)],[(632,560),(632,760),(630,820)],[(632,760),(200,760),(200,680)]]
    for i,pl in enumerate(E): path(d,[PLAN(*q) for q in pl],CY,ease(p*1.6-i*0.12),4)
    for i,pl in enumerate(A): path(d,[PLAN(*q) for q in pl],RED,ease(p*1.6-0.3-i*0.12),4)
    K=[[(600,200),(600,240),(850,240),(850,300)],[(600,240),(460,240),(460,300)],[(600,240),(300,240),(300,330)]]
    for i,pl in enumerate(K): path(d,[PLAN(*q) for q in pl],MINT,ease(p*1.6-0.6-i*0.12),4)
    for pt,c in [((255,470),CY),((500,450),CY),((632,470),CY),((850,400),CY),((905,730),CY),((630,820),BLUE),((200,680),BLUE)]:
        if p>0.6:
            x,y=PLAN(*pt); d.ellipse((x-9,y-9,x+9,y+9),fill=c+(255,))
    x,y=PLAN(570,175)
    if p>0.3: d.rounded_rectangle((x-16,y-16,x+16,y+16),5,outline=(255,140,70,255),width=4)
def finale(t):
    tt=t-T_FINE; fr=planscene(S_DEMO-0.01,True)
    fr.alpha_composite(glowlayer(lambda d: rete(d,tt/1.8)))
    title(fr,tt,'> SISTEMA COMPLETO · STATUS OK',(110,255,170),262)
    a=ease((tt-1.6)/0.4)
    if a>0:
        d=ImageDraw.Draw(fr,'RGBA')
        for i,(s,c) in enumerate([('ELETTRICO ✓',CY),('IDRICO ✓',BLUE),('CALDAIA ✓',(255,140,70))]):
            pass
        chips(fr,t,[('ELETTRICO ✓',T_FINE+1.0),('IDRICO ✓',T_FINE+1.3),('CALDAIA ✓',T_FINE+1.6),('CLIMA ✓',T_FINE+1.9)],310)
    return fr
HOOK_END=2.0
def plan_layer(p,q,la):
    base=ImageChops.add(Image.composite(Image.new('RGB',(PS,PS)),prima.convert('RGB'),wipe(prima,p,'x')),Image.composite(pcy.convert('RGB'),Image.new('RGB',(PS,PS)),wipe(pcy,p,'x')))
    gl=Image.composite(pgo.convert('RGB'),Image.new('RGB',(PS,PS)),wipe(pgo,q,'y'))
    lay=ImageChops.add(base,gl).convert('RGBA')
    if la>0: lay.alpha_composite(plab if la>=1 else Image.blend(Image.new('RGBA',plab.size,(0,0,0,0)),plab,la))
    return lay
def intro_plan(t):  # 0-2 s: pianta prima che si disegna e diventa progetto
    fr=grid.copy().convert('RGBA')
    p1=ease(t/0.8); lay=Image.new('RGB',(PS,PS)); lay.paste(prima,(0,0),wipe(prima,p1))
    if t>0.9: lay=plan_layer(ease((t-0.9)/0.7),ease((t-1.1)/0.7),0).convert('RGB')
    fr.paste(ImageChops.add(fr.crop((PX,PY,PX+PS,PY+PS)).convert('RGB'),lay),(PX,PY))
    if p1<1: scanline(fr,PY+PS*p1)
    hook(fr,t); hud(fr,t)
    return fr
PIP=400; PIPX=W-PIP-50; PIPY=850
def pip(fr,t,a):
    if a<=0: return
    tp=t-S_PROG
    if tp<0: lay=prima.convert('RGBA'); lab='PIANTA · PRIMA'; col=CY
    else: lay=plan_layer(ease(tp/1.2),ease((tp-0.4)/1.3),ease((tp-1.4)/0.5)); lab='PIANTA · PROGETTO'; col=GOLD2
    card=Image.new('RGBA',(PIP+24,PIP+70),(4,14,26,int(215*a)))
    dc=ImageDraw.Draw(card,'RGBA'); dc.rectangle((0,0,PIP+23,PIP+69),outline=CY+(int(200*a),),width=3)
    dc.text((12,10),lab,font=MONO(24),fill=col+(int(255*a),))
    sm=lay.resize((PIP,PIP),Image.LANCZOS); sm.putalpha(Image.eval(sm.convert('L'),lambda x:int(min(255,x*2.2)*a)))
    card.alpha_composite(sm,(12,52))
    fr.alpha_composite(card,(PIPX,PIPY+int(40*(1-a))))
def frame(t):
    if t>=CLOSE: return closing(t-CLOSE)
    if t<HOOK_END: fr=intro_plan(t)
    elif t<S_PROG:
        fr=play('A0',HOOK_END,0,t); fr=scanmode(fr,0.15)
        if t<S_INFO: hook(fr,t-HOOK_END+0.3)
        else: chips(fr,t,[('70 m²',wt('70')),('5° PIANO',wt('quinto')),('ROMA',wt('Casal'))])
        pip(fr,t,ease((t-HOOK_END-0.3)/0.4))
    elif t<T_CAM:
        fr=play('B0',S_PROG,0,t,0,7.0/(T_CAM-S_PROG))
        if t<T_ENTRA:
            fr=scanmode(fr,0.15); title(fr,t-S_PROG,'> PROGETTO',GOLD2,262)
            chips(fr,t,[('3 CAMERE',wt('tre')),('CUCINA A VISTA',wt('cucina')),('2 BAGNI',wt('due'))],310)
            pip(fr,t,1-ease((t-T_ENTRA+0.4)/0.4))
        else:
            fr=scanmode(fr,0.25); title(fr,t-T_ENTRA,'> MODALITÀ IMPIANTI: ON',CY,262)
    elif t<T_CAM+1.25: fr=play('P2',T_CAM,0,t); fr=scanmode(fr,0.2)
    elif t<T_SOG: fr=freeze('P2',T_CAM+1.25,t,lambda d,tt: d_camera(d,tt+1.25),'> CAMERA · PROGETTO ARREDI')
    elif t<T_SOG+1.35: fr=play('P3',T_SOG,0,t); fr=scanmode(fr,0.2)
    elif t<T_BAG: fr=freeze('P3',T_SOG+1.35,t,lambda d,tt: d_cucina(d,tt+1.35),'> SOGGIORNO + CUCINA A VISTA',(860,1000),0.22)
    elif t<T_CANT: fr=freeze('P4',T_BAG,t,lambda d,tt: d_bagno(d,tt),'> BAGNO · ATTACCHI')
    elif t<T_CORR:
        fr=play('C1',T_CANT,0,t,0,1.85/(T_CORR-T_CANT)); title(fr,t-T_CANT,'> CANTIERE · LAVORI IN CORSO',(255,190,90),262)
        if t>wt('pareti'): tag(fr,t-wt('pareti'),560,820,'PARETI DEMOLITE',(255,170,70),'come da progetto',1)
    elif t<T_CORR+2.55/0.85:
        k=(t-T_CORR)*0.85/2.55; fr=play('C2',T_CORR,0,t,0,0.85)
        title(fr,t-T_CANT,'> CANTIERE · LAVORI IN CORSO',(255,190,90),262)
        tag(fr,t-wt('corrugati'),*lerp((610,1060),(580,1070),k),'CORRUGATI',CY,'impianto elettrico',-1)
        tag(fr,t-wt('tubi'),*lerp((755,1000),(795,1080),k),'IMPIANTO IDRICO',RED,'tubi posati',1,140)
    elif t<T_FINE:
        t0=T_CORR+2.55/0.85
        def dc(d,tt):
            node(d,580,1070,CY,tt+3,'CORRUGATI','impianto elettrico',-1); node(d,795,1080,RED,tt+3,'IMPIANTO IDRICO','tubi posati',1,140)
            tc=wt('caldaia')-0.9-t0
            path(d,[(795,1080),(860,700),(950,430)],(255,140,70),(tt-tc+0.5)/0.6,5)
            node(d,950,430,(255,140,70),tt-tc,'CALDAIA','sul balcone',-1,0,(480,330))
            tm=wt('motore')-0.9-t0
            path(d,[(610,1060),(700,800),(960,650)],MINT,(tt-tm+0.5)/0.6,5)
            node(d,960,650,MINT,tt-tm,'MOTORE CLIMA','unità esterna sul balcone',-1,0,(400,560))
        fr=freeze('C2',t0,t,dc)
        ts=wt('Sul')
        if t<ts: title(fr,9,'> CANTIERE · LAVORI IN CORSO',(255,190,90),262)
        else: title(fr,t-ts,'> CALDAIA + CLIMA · BALCONE',(255,150,80),262)
    else: fr=finale(t)
    fr=fr.convert('RGBA'); fr.alpha_composite(logo_s,((W-lw)//2,95))
    if HOOK_END<=t<CLOSE:
        g=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(g)
        for yy in range(0,460,8): dg.rectangle((0,yy,W,yy+8),fill=(0,0,0,int(120*(1-yy/460))))
        for yy in range(1380,H,8): dg.rectangle((0,yy,W,yy+8),fill=(0,0,0,int(150*(yy-1380)/(H-1380))))
        fr=Image.alpha_composite(fr,g)
        if t>=T_ENTRA and t<T_FINE: title(fr,0.6,'',CY)  # placeholder
    subs(fr,t)
    for tt in (HOOK_END,S_PROG,T_ENTRA,T_CAM+1.25,T_SOG,T_BAG,T_CANT,T_FINE):
        if abs(t-tt)<0.16: fr=glitch(fr,1-abs(t-tt)/0.16)
    return fr.convert('RGB')
N=int((TEND or END)*FPS); T0=float(sys.argv[3]) if len(sys.argv)>3 else 0
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',SP+'/video3.mp4'],stdin=subprocess.PIPE)
for f in range(int(T0*FPS),N): p.stdin.write(frame(f/FPS).tobytes())
p.stdin.close(); p.wait(); print('frames',N,'close',CLOSE,'end',END)
