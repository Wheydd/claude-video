# mixagem do túnel: narração (Paulo) + música (trechos colados na batida) + efeitos feitos por código. saída ~/canal/web3/f_tunel/mix.wav
import os, subprocess, numpy as np
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),"audio",""); B=os.path.expanduser("~/canal/web3/f_tunel/"); os.makedirs(B,exist_ok=True); SR=48000; D=52.0; n=int(SR*D); R=np.random.default_rng(7)
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"f4").reshape(-1,2).astype(float)
voz=np.zeros((n,2)); v=load(V+"tunel.mp3")[:n]; voz[:len(v)]=v; gv=np.interp(np.arange(n)/SR,[22.6,22.8,26.8,26.95],[1,1.42,1.42,1]); voz*=gv[:,None]; act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean()); db=lambda x:10**(x/20)
# --- música: 112 bpm; saltos sempre em múltiplos da batida para não tropeçar
bt=60/112; M=load(V+"tunel_mus.mp3"); mus=np.zeros((n,2))
# (entra em s, trecho de origem aproximado, ganho dB)
E=[(0,0,0),(22.70,51.0,8),(26.95,45.0,8),(30.40,61.05,0),(37.30,103.3,1),(41.40,75.5,0),(47.70,123.7,-1)]
for i,(t,o,gd) in enumerate(E):
    o=t+round((o-t)/bt)*bt; z=E[i+1][0] if i+1<len(E) else D; f=.03 if i in(1,3) else .08; a=max(0,t-f); m=int((z+.08-a)*SR); s=M[int((o-(t-a))*SR):][:m].copy(); k=int(2*f*SR)
    if i: s[:k]*=np.linspace(0,1,k)[:,None]**.5
    k=int(.16*SR); s[-k:]*=np.linspace(1,0,k)[:,None]**.5; p=int(a*SR); q=min(n,p+len(s)); mus[p:q]+=s[:q-p]*db(gd)
rm=np.sqrt((mus[int(5*SR):int(20*SR)]**2).mean()); mus*=rv*db(-16.5)/rm
env=np.convolve(np.abs(voz).max(1)[::48],np.ones(120)/120,"same"); env=np.repeat(np.clip(env/(rv*.5),0,1),48)[:n]; mus*=(1.5-.5*env)[:,None]   # sobe um pouco nas pausas
# --- efeitos
fx=np.zeros((n,2)); T=lambda d:np.arange(int(d*SR))/SR
def lp(x,f): X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**4),len(x))
def bp(x,a,b): X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*np.exp(-((np.log2(np.maximum(q,1)/np.sqrt(a*b)))/(np.log2(b/a)/1.6))**2),len(x))
def put(t,x,g=1,pan=0):
    x=x/(np.abs(x).max()+1e-9)*g; e=min(200,len(x)//4); x[:e]*=np.linspace(0,1,e); x[-e:]*=np.linspace(1,0,e); p=int(t*SR); q=min(n,p+len(x))
    if q>p: fx[p:q,0]+=x[:q-p]*(1-max(0,pan)); fx[p:q,1]+=x[:q-p]*(1+min(0,pan))
N=lambda d:R.normal(0,1,int(d*SR))
sopro=lambda d,a=400,b=3000,pk=.5:(lambda t:sum(bp(N(d),lo,lo*2)*np.exp(-((t/d-c)/.16)**2) for lo,c in zip(np.geomspace(a,b,5),np.linspace(pk-.25,pk+.25,5))))(T(d))
baque=lambda f=70,d=.4:(lambda t:np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*28))/28*1.6))*np.exp(-t*9)+lp(N(d),500)*np.exp(-t*30)*2)(T(d))
pop=lambda f=420,d=.13:(lambda t:np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*34))(T(d))
papel=lambda d=.12:bp(N(d),2500,7000)*np.exp(-T(d)*28)*(1+.6*np.sin(T(d)*420))
madeira=lambda f=300:(lambda t:(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*42)+bp(N(.16),600,2400)*np.exp(-t*70)*.9)(T(.16))
sino=lambda f=1400,d=.7:(lambda t:sum(a*np.sin(2*np.pi*f*r*t) for r,a in((1,1),(2.01,.5),(3.02,.25)))*np.exp(-t*7))(T(d))
clique=lambda:bp(N(.04),1500,5000)*np.exp(-T(.04)*140)
tremor=lambda d:lp(N(d),130)*np.sin(np.pi*T(d)/d)**.7
metal=lambda f=190,d=.9:(lambda t:sum(np.sin(2*np.pi*f*r*t+r)*np.exp(-t*(4+r)) for r in(1,1.51,2.32,3.7,5.1)))(T(d))
ronco=lambda d=1.0:lp(N(d),420)*(1+.9*np.sign(np.sin(2*np.pi*27*T(d))))*np.sin(np.pi*T(d)/d)**2
# S1 notas sugadas
for t in np.arange(.05,4.0,.17): put(t,papel(.1+R.random()*.06),.13,R.random()*1.4-.7)
put(0,sopro(1.5,250,1600),.3); put(.95,pop(330),.4); put(1.65,papel(.2),.3); put(3.1,sopro(.5,300,1500),.3)
# S2
put(4.02,sopro(.35),.35); 
for t in np.arange(5.7,6.95,.085): put(t,metal(260+R.random()*70,.12),.12)
put(6.9,baque(95,.25),.3); put(7.1,sopro(1.2,900,4000),.2); put(8.6,sopro(.95,300,2400),.33); put(9.4,sino(1250),.2)
# S3 van
put(10.13,sopro(.3),.3); t=T(2.7); put(10.6,lp(np.sign(np.sin(2*np.pi*(46+7*t)*t))+.4*R.normal(0,1,len(t)),260)*(.7+.3*np.sin(t*25)),.3)
put(12.95,pop(500),.25); put(13.85,metal(210,.6),.36); put(14.3,lp(N(1.05),900)*np.sin(np.pi*T(1.05)/1.05)**.6,.42); put(14.85,baque(58,.55),.6)
# S4 túnel
put(15.33,sopro(1.1,200,1600),.34)
for t in np.arange(16.6,18.9,.46): put(t,madeira(210)+0,.2,.4); put(t,baque(110,.16),.16,.4)
for i,t in enumerate(np.arange(18.95,19.95,.085)): put(t,madeira(260+(i%4)*45),.32,((i%5)-2)*.25)
for i,t in enumerate((20.1,20.24,20.42,20.6,20.8)): put(t,clique(),.4,(i-2)*.3)
t=T(2.4); put(20.15,np.sin(2*np.pi*120*t)+.4*np.sin(2*np.pi*240*t),.045)
put(21.25,pop(620),.32); put(21.4,sino(1870,.4),.22); put(21.5,bp(N(1.1),500,1800)*np.sin(np.pi*T(1.1)/1.1),.2)
# S5 suspense
for t in np.arange(22.9,25.2,bt): put(t,madeira(900)*.8,.1)
put(23.65,tremor(.5),.4); put(23.7,bp(N(.2),900,3500)*np.exp(-T(.2)*25),.3); put(24.4,tremor(.55),.55); put(24.42,bp(N(.3),700,3000)*np.exp(-T(.3)*18),.36); put(24.95,tremor(1.2),.8)
put(25.18,baque(48,.9),.95); put(25.2,bp(N(.9),400,2600)*np.exp(-T(.9)*6),.5); 
for i in range(9): put(25.6+R.random()*.7,madeira(300+R.random()*400),.18,R.random()*1.2-.6)
put(25.8,pop(330),.3)
# S6 roncos, pé ante pé
put(26.85,ronco(.8),.26); put(28.2,ronco(.7),.2)
for t in np.arange(27.0,30.2,.38): put(t,pop(180,.09),.16)
put(28.75,sopro(.4,400,2600),.28); put(29.4,pop(700,.1),.25)
# S7 dinheiro
put(30.22,sopro(.35),.32)
for i,t in enumerate(np.arange(30.42,33.5,1/3.15)): put(t,baque(130,.14)*.6,.2,.3 if i%2 else -.3); put(t+.02,papel(.13),.24,.3 if i%2 else -.3)
put(33.6,sopro(.35),.36); put(33.9,baque(80,.3),.42)
for t in(34.62,34.72,34.86,34.98): put(t,papel(.2),.36)
put(35.1,sopro(.5,500,2500),.28); put(36.1,pop(380),.22); put(36.7,pop(300),.22)
# S8 cofre
put(37.33,baque(85,.3),.35)
for t in np.arange(37.45,37.95,.09): put(t,clique(),.3)
put(37.95,metal(95,1.2),.45); put(38.0,tremor(.9),.4); put(39.38,baque(60,.5),.65); put(39.4,sopro(.4,500,3500),.35)
for r in(0,.07,.15): put(40.33+r,sino(2300+r*4000,.25),.2)
# S9
put(41.28,sopro(.3),.3)
for i in range(9): put(41.4+i*.12,metal(900+R.random()*500,.14),.15,R.random()*1.2-.6)
t=T(2.1); put(41.4,np.sin(2*np.pi*(700*t+60*np.cos(2*np.pi*1.4*t)/1.4)),.045)
for i in range(16): put(45.0+i*.083,papel(.09),.2,.7-i*.09)
put(43.63,papel(.3),.3); put(46.42,baque(70,.5),.6); put(46.45,sino(1050,.8),.28)
# S10
put(47.56,sopro(.35),.3)
for i in range(6): put(47.9+i*.27,sino(2600+i*170,.3),.07,R.random()-.5)
put(49.55,bp(N(1.4),1200,5000)*np.sin(np.pi*T(1.4)/1.4),.26); put(50.75,pop(520),.32); put(50.95,sopro(1.05,180,2600,.65),.55)
vp=np.percentile(np.abs(voz[act]),99.5); fx*=vp*.62
mix=voz+mus+fx; mix=mix/np.abs(mix).max()*.97 if np.abs(mix).max()>.97 else mix
raw=B+"raw.wav"; import wave
w=wave.open(raw,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i",raw,"-af","volume=3dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",str(D),B+"mix.wav"],check=True)
q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print("trecho  voz  musica  efeitos (dB)"); [print(f"{a:5.1f}-{b:4.1f} {q(a,b,voz):6.1f} {q(a,b,mus):6.1f} {q(a,b,fx):6.1f}") for a,b in((0,4),(4.3,10),(10.2,15),(15.5,22.5),(22.8,25),(25,26.9),(27,30.3),(30.4,37),(37.3,41),(41.4,47.4),(47.7,52))]
