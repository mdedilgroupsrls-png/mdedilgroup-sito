# base originale "tech/sci-fi": pad, arpeggio a sedicesimi, kick dopo l'ingresso, colpi sulle transizioni
import numpy as np, wave, sys
sr=44100; D=float(sys.argv[1]); HITS=[float(x) for x in sys.argv[2].split(',')]; KICK=float(sys.argv[3])
n=int(sr*D); t=np.arange(n)/sr; out=np.zeros(n)
def add(sig,at,g=1.0):
    i=int(at*sr); j=min(n,i+len(sig))
    if 0<=i<n: out[i:j]+=g*sig[:j-i]
bpm=118; b=60/bpm; bar=4*b
chords=[[110,130.81,164.81],[87.31,110,130.81],[98,123.47,146.83],[82.41,103.83,123.47]]
for k in range(int(D/bar)+1):
    ch=chords[k%4]; tt=np.arange(int((bar+1)*sr))/sr
    env=np.minimum(1,tt/0.6)*np.minimum(1,np.maximum(0,(bar+1-tt)/1.0))
    pad=sum(np.sign(np.sin(2*np.pi*f*tt))*0.25+np.sin(2*np.pi*f*1.004*tt) for f in ch)/len(ch)
    add(np.convolve(pad,np.ones(40)/40,'same')*env,k*bar,0.22)
    for s in range(16):  # arpeggio
        at=k*bar+s*b/4; f=ch[s%3]*(2 if s%8<4 else 4); tt2=np.arange(int(0.11*sr))/sr
        add(np.sin(2*np.pi*f*tt2)*np.exp(-tt2*35)*(1+0.3*np.sign(np.sin(2*np.pi*f*2*tt2))),at,0.10)
rng=np.random.default_rng(5)
for k in range(int(D/b)):
    at=k*b
    if at>=KICK:
        tt=np.arange(int(0.25*sr))/sr; add(np.sin(2*np.pi*np.cumsum(48+110*np.exp(-tt*30))/sr)*np.exp(-tt*9),at,0.55)
        hh=rng.standard_normal(int(0.04*sr)); hh=np.diff(hh,prepend=0)*np.exp(-np.arange(len(hh))/sr*90); add(hh,at+b/2,0.06)
for h in HITS:
    tt=np.arange(int(1.6*sr))/sr; add(np.sin(2*np.pi*np.cumsum(32+90*np.exp(-tt*7))/sr)*np.exp(-tt*2.2),h,0.9)
    rl=int(0.8*sr); rs=rng.standard_normal(rl)*np.linspace(0,1,rl)**2; add(np.convolve(rs,np.ones(25)/25,'same'),h-0.8,0.18)
fade=np.minimum(1,np.minimum(t/0.5,(D-t)/1.8)); out*=fade; out/=np.max(np.abs(out))*1.1
w=wave.open('musica2.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
