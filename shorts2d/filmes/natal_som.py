# motor de som dos filmes de Natal: voz + música própria + efeitos feitos por código (sinos de trenó, telefone, radar, helicóptero, rádio, foguete, gaitinha)
import os, sys, subprocess, wave, numpy as np
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+"/../torre"]; import torre_som as E
from scipy.signal import butter, sosfilt
SR=48000; V=A+"/audio/natal/"; rng=np.random.default_rng(24); db=lambda x:10**(x/20)
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"f4").reshape(-1,2).astype(float)
def filt(x,a,b): return sosfilt(butter(2,[a,b],"bandpass",fs=SR,output="sos"),x)
T=lambda d:np.arange(int(SR*d))/SR
def fade(x,a=.01,b=.05): n=len(x); i=min(n,max(1,int(a*SR))); j=min(n,max(1,int(b*SR))); x=x.copy(); x[:i]*=np.linspace(0,1,i); x[-j:]*=np.linspace(1,0,j); return x
def norm(x): return x/max(1e-9,np.abs(x).max())
def sino(f,d=.5): t=T(d); return sum(np.sin(6.2832*f*r*t+i)*np.exp(-t*(7+4*i))/(i+1) for i,r in enumerate([1,2.41,3.9,5.3]))
def guizos(d,v=5.5): # sinos de trenó: batidas de vários guizos agudos
    o=np.zeros(int(SR*(d+.6)))
    for k in range(int(d*v)):
        for _ in range(5):
            i=int((k/v+rng.random()*.03)*SR); s=sino(2300+rng.random()*2400,.4)*(1 if k%2==0 else .55); o[i:i+len(s)]+=s[:len(o)-i]
    return fade(norm(o),.15,.5)
def telefone(d,v=20): t=T(d); m=np.clip(np.sin(6.2832*v*t)*3,0,1); return fade(norm(sum(np.sin(6.2832*f*t)*a for f,a in [(1080,1),(1370,.9),(2160,.5),(2760,.45),(4100,.2)])*(.25+.75*m)),.005,.22)
def bipe(f=1240,d=.5): t=T(d); return fade(np.sin(6.2832*f*t)*np.exp(-t*7)+.35*np.sin(6.2832*f*2*t)*np.exp(-t*11),.003,.05)
def disco(d): t=T(d); return fade(norm(filt(rng.normal(size=len(t)),900,3800)*(np.sin(6.2832*22*t)>.55)),.02,.08)
def heli(d): t=T(d); f=(np.sin(6.2832*10.5*t)*.5+.5)**5; return fade(norm(filt(rng.normal(size=len(t)),60,420)*f+.25*filt(rng.normal(size=len(t)),500,1600)*f),.6,.8)
def chiado(d): t=T(d); return fade(norm(filt(rng.normal(size=len(t)),900,3600)*(.55+.45*np.sin(6.2832*3.1*t)*np.sin(6.2832*7.7*t))),.02,.1)
def foguete(d): t=T(d); return fade(norm(filt(rng.normal(size=len(t)),30,260)+.35*filt(rng.normal(size=len(t)),300,1400)*(.7+.3*np.sin(6.2832*17*t))),.35,1.2)
def risada(d,n=6): # burburinho de sala alegre
    t=T(d); return fade(norm(filt(rng.normal(size=len(t)),350,1500)*(.4+.6*np.abs(sum(np.sin(6.2832*(3.3+i*.7)*t+i) for i in range(n)))/n*2)),.2,.4)
def estatico_bip(): return np.concatenate([bipe(880,.12),bipe(1180,.2)])
def folhas(d): t=T(d); return fade(norm(filt(rng.normal(size=len(t)),1200,5200)*(.3+.7*(np.sin(6.2832*1.7*t)>.2))),.1,.2)
def grilos(d): t=T(d); return fade(norm(np.sin(6.2832*4300*t)*(np.sin(6.2832*28*t)>0)*(np.sin(6.2832*1.3*t)>.1)+.6*np.sin(6.2832*3700*t)*(np.sin(6.2832*24*t)>0)*(np.sin(6.2832*.9*t+1)>.2)),.5,.6)
def interruptor(): return norm(np.concatenate([filt(rng.normal(size=1200),1500,7000)*np.exp(-np.arange(1200)/160),np.zeros(1500),filt(rng.normal(size=2400),200,2600)*np.exp(-np.arange(2400)/420)]))
def arpejo(notas=(72,76,79,84,88,91,96),passo=.055): # acender mágico
    o=np.zeros(int(SR*(len(notas)*passo+1.2)))
    for i,m in enumerate(notas): s=sino(440*2**((m-69)/12),1.1); j=int(i*passo*SR); o[j:j+len(s)]+=s[:len(o)-j]
    return norm(o)
def nota_gaita(m,d): f=440*2**((m-69)/12); t=T(d); vib=1+.004*np.sin(6.2832*5.5*t); ph=6.2832*np.cumsum(f*vib)/SR; x=sum(np.sin(k*ph)*a for k,a in [(1,1),(2,.75),(3,.6),(4,.32),(5,.22),(7,.1)])+.5*sum(np.sin(k*ph*1.004)*a for k,a in [(1,1),(2,.6),(3,.4)]); return fade(x*(1+.12*np.sin(6.2832*5.5*t)),.025,.05)
JB=[(76,1),(76,1),(76,2),(76,1),(76,1),(76,2),(76,1),(79,1),(72,1.5),(74,.5),(76,4)] # "Jingle Bells" (1857, domínio público)
def gaita(bpm=120,comp=JB,tr=0): return norm(np.concatenate([nota_gaita(m+tr,b*60/bpm*.96) if 0 else np.pad(nota_gaita(m+tr,b*60/bpm*.92),(0,int(b*60/bpm*.08*SR))) for m,b in comp]))
def monta(nome,N,CUES,EXTRA,musica,vol_mus,sussurro=None,quadros=(),gm=-14):
    """CUES: efeitos de torre_som (quadro,nome,ganho,pan,dur). EXTRA: (quadro, som, ganho, pan). musica(M,n): recorta. vol_mus: [[t],[dB]]"""
    B=os.path.expanduser(f"~/canal/web3/f_{nome}/"); D=N/30; n=int(SR*D); tt=np.arange(n)/SR; voz=np.zeros((n,2)); v=load(V+nome+".mp3")[:n]; voz[:len(v)]=v
    if sussurro: voz*=np.interp(tt,*sussurro)[:,None]
    act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean()); mus=musica(load(V+nome+"_mus.mp3"),n); mus[:200]*=np.linspace(0,1,200)[:,None]; mus[-300:]*=np.linspace(1,0,300)[:,None]
    a=np.abs(mus[:,0])>.02; mus*=rv*db(gm)/np.sqrt((mus[a]**2).mean()); mus*=db(np.interp(tt,*vol_mus))[:,None]
    env=np.convolve(np.abs(voz).max(1)[::48],np.ones(120)/120,"same"); env=np.repeat(np.clip(env/(rv*.5),0,1),48); env=np.pad(env,(0,max(0,n-len(env))),"edge")[:n]; mus*=(1.5-.5*env)[:,None]
    E.CUES=CUES; E.N=n; E.TECLAS=[]; E.VOL_TECLAS=0; X=E.efeitos(); X[:len(X)-n]+=X[n:]; X=X[:n]
    for q,s,g,p in EXTRA:
        i=int(q/30*SR); s=s[:n-i]; X[i:i+len(s),0]+=s*g*min(1,1-p); X[i:i+len(s),1]+=s*g*min(1,1+p)
    fx=X*np.percentile(np.abs(voz[act]),99.5); mix=voz+mus+fx; mix=mix/np.abs(mix).max()*.97 if np.abs(mix).max()>.97 else mix
    w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
    subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af","volume=3dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",str(D),B+"mix.wav"],check=True)
    q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    for a,b in zip(quadros,quadros[1:]): print(f"{a:5d} {a/30:5.1f}s voz {q(a/30,b/30,voz):6.1f} musica {q(a/30,b/30,mus):6.1f} fx {q(a/30,b/30,fx):6.1f}")
    print(subprocess.run(f"ffmpeg -hide_banner -i {B}mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout)
