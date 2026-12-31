# mistura dos filmes dublados: voz + trilha já paga (emendada se preciso) + efeitos levados pelo ritmo de dubla.py
from mina_som import *
import json
def emenda(M,n): # estica a trilha juntando dois trechos parecidos
    if len(M)<n+SR//2:
        w=3*SR; mm=M.mean(1); lo=n+SR//2-len(M); mel=None
        from scipy.signal import fftconvolve
        for c in range(int(lo+10*SR),len(M)-4*SR,SR): # procura o par de trechos mais parecido da trilha
            hi=min(int(38*SR),c-SR); alvo=mm[c:c+w]; z=mm[c-hi:c-lo+w]; en=np.concatenate([[0],np.cumsum(z**2)]); co=fftconvolve(z,alvo[::-1],"valid")/(np.sqrt(np.maximum(en[w:]-en[:-w],1e-9))*np.linalg.norm(alvo)); g=int(np.argmax(co))
            if mel is None or co[g]>mel[0]: mel=(float(co[g]),c,hi-g)
        _,c,D=mel; print("emenda aos",c/SR,"volta",round(D/SR,2),"corr",round(mel[0],2)); q=int(.25*SR); k=(np.sin(np.linspace(0,np.pi/2,q))**2)[:,None]; M=np.concatenate([M[:c],M[c:c+q]*(1-k)+M[c-D:c-D+q]*k,M[c-D+q:]])
    return M
def fecha(nome,X,trilha,env=None,gm=-21,gf=.75):
    J=json.load(open(S.V+nome+"_ritmo.json")); a_,b_=np.array(J["RIT"]).T; mp=lambda q:np.interp(q,a_,b_); N=J["N"]; n=int(SR*N/30); B=os.path.expanduser(f"~/canal/web3/f_{nome}/"); os.makedirs(B,exist_ok=True)
    v=load(S.V+nome+".mp3")[:n]; voz=np.zeros((n,2)); voz[:len(v)]=v; M=load(S.V+trilha+"_mus.mp3")
    M=emenda(M,n)
    m=mus(M,n); assert len(m)==n; act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean()); a=np.abs(m[:,0])>.02; m*=rv*10**(gm/20)/np.sqrt((m[a]**2).mean())
    e=np.convolve(np.abs(voz).max(1)[::48],np.ones(300)/300,"same"); e=np.repeat(np.clip(e/(rv*.5),0,1),48); e=np.pad(e,(0,max(0,n-len(e))),"edge")[:n]; m*=(1.5-.5*e)[:,None]
    if env: m*=np.interp(np.arange(n)/SR*30,mp(env[0]),env[1])[:,None]
    m[:200]*=np.linspace(0,1,200)[:,None]; fx=np.zeros((n,2))
    for q,s,g,p in X:
        i=int(mp(q)/30*SR); s=s[:max(0,n-i)]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
    fx*=np.percentile(np.abs(voz[act]),99.5)*gf; x=voz+m+fx; x/=max(1,np.abs(x).max()/.97); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
    r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(r("raw.wav").split("I:")[1].split()[0])+.3; subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True)
    l=lambda y,a:20*np.log10(np.sqrt((y[a]**2).mean())+1e-9); t=np.arange(n)//(SR*4); print(nome,"voz-trilha-efeitos por 4 s:"," ".join(f"{l(voz,t==i):.0f}/{l(m,t==i):.0f}/{l(fx,t==i):.0f}" for i in range(t.max()+1))); print(r("mix.wav"))

def previa(nome,N,X,trilha,gm=.09,gf=.55,env=None): # prévia sem voz: trilha + efeitos, -14 LUFS
    n=int(SR*N/30); B=os.path.expanduser(f"~/canal/web3/f_{nome}/"); os.makedirs(B,exist_ok=True); m=mus(emenda(load(S.V+trilha+"_mus.mp3"),n),n); a=np.abs(m[:,0])>.02; m*=gm/np.sqrt((m[a]**2).mean())*.5
    if env: m*=np.interp(np.arange(n)/SR*30,env[0],env[1])[:,None]
    m[:200]*=np.linspace(0,1,200)[:,None]; fx=np.zeros((n,2))
    for q,s,g,p in X: i=int(q/30*SR); s=s[:max(0,n-i)]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
    x=m+fx*gf*2; x/=max(1,np.abs(x).max()/.97); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
    r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(r("raw.wav").split("I:")[1].split()[0])+.3; subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(r("mix.wav"))
