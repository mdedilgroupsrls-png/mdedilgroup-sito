import numpy as np, wave, sys
sr=44100; bpm=118; beat=60/bpm; dur=float(sys.argv[2]); n=int(sr*dur)
out=np.zeros((n,2))
rng=np.random.default_rng(7)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*sr); j=min(n,i+len(sig))
    if i>=n: return
    s=sig[:j-i]*g
    out[i:j,0]+=s*(1-pan)/1; out[i:j,1]+=s*(1+pan)/1
def env(l,a=0.005,d=0.2):
    t=np.arange(int(l*sr))/sr
    return np.minimum(1,t/a)*np.exp(-t/d)
def kick():
    t=np.arange(int(0.35*sr))/sr
    f=50+90*np.exp(-t*35); ph=2*np.pi*np.cumsum(f)/sr
    return np.sin(ph)*np.exp(-t*9)*1.0
def hat(o=False):
    l=0.18 if o else 0.05
    s=rng.standard_normal(int(l*sr)); s=np.diff(np.concatenate([[0],s]))
    return s*env(l,0.001,0.05 if o else 0.012)*0.25
def clap():
    s=rng.standard_normal(int(0.2*sr)); e=env(0.2,0.001,0.06)
    return np.convolve(s,[1,-0.9],'same')*e*0.35
def saw(f,l):
    t=np.arange(int(l*sr))/sr
    return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9))
def lp(x,a=0.15):
    y=np.zeros_like(x); acc=0
    for i,v in enumerate(x): acc+=a*(v-acc); y[i]=acc
    return y
# progression Am - F - C - G (nu-disco), roots
prog=[(57,[57,60,64]),(53,[53,57,60]),(48,[52,55,60]),(55,[55,59,62])]
mf=lambda m:440*2**((m-69)/12)
bar=4*beat; nbars=int(dur/bar)+1
bass_cache={}
for b in range(nbars):
    root,ch=prog[b%4]; t0=b*bar
    intro = b<1
    for q in range(4):
        if not intro or q>=2: add(kick(),t0+q*beat,0,0.9)
        add(hat(True),t0+q*beat+beat/2,0.3,0.6)
        if q in(1,3) and not intro: add(clap(),t0+q*beat,-0.1,0.8)
    for s in range(16):
        if s%2==1: add(hat(),t0+s*beat/4,-0.3,0.5)
    if not intro:
        # octave bass, 8ths
        for e in range(8):
            m=root-24+(12 if e%2 else 0)
            key=m
            if key not in bass_cache:
                sg=lp(saw(mf(m),beat/2*0.9),0.08)*env(beat/2*0.9,0.003,0.12)
                bass_cache[key]=sg*0.32
            add(bass_cache[key],t0+e*beat/2,0,1)
    # chord stabs on offbeats (filtered strings)
    for q in [0.5,1.5,2.75,3.5]:
        st=sum(lp(saw(mf(m),0.22),0.12) for m in ch)*env(0.22,0.004,0.09)*0.06
        add(st,t0+q*beat,0.2 if q%1 else -0.2,1)
    # soft pad
    pad=sum(np.sin(2*np.pi*mf(m+12)*np.arange(int(bar*sr))/sr) for m in ch)
    pe=np.minimum(1,np.arange(len(pad))/sr/0.6)*np.minimum(1,(bar-np.arange(len(pad))/sr)/0.4)
    add(pad*pe*0.025,t0,0,1)
fade=int(1.5*sr); out[-fade:]*=np.linspace(1,0,fade)[:,None]
out/=np.max(np.abs(out))*1.1
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
