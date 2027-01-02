# mixagem de Interlagos: narração (Paulo) + música (já veio na estrutura) + efeitos feitos por código. saída ~/canal/web3/f_senna/mix.wav
import os, subprocess, numpy as np
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),"audio",""); B=os.path.expanduser("~/canal/web3/f_senna/"); os.makedirs(B,exist_ok=True); SR=48000; D=54.0; n=int(SR*D); R=np.random.default_rng(7)
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"f4").reshape(-1,2).astype(float)
voz=np.zeros((n,2)); v=load(V+"senna.mp3")[:n]; voz[:len(v)]=v; gv=np.interp(np.arange(n)/SR,[19.8,20.0,22.6,22.8],[1,1.3,1.3,1]); voz*=gv[:,None]; act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean()); db=lambda x:10**(x/20)
# --- música: 54 s já na estrutura pedida; ganho por trecho só para equilibrar com a voz
M=load(V+"senna_mus.mp3")[:n]; mus=np.zeros((n,2)); mus[:len(M)]=M
# o final da faixa morre em fade: reforça o fim e emenda o gancho (4 tempos por compasso, 128 BPM) para o ciclo não ter buraco
tt=np.arange(n)/SR; mus*=db(np.interp(tt,[43.6,44.2,50.4,50.9],[0,4,4,0]))[:,None]
J=50.7; L=54.0-J; src=int((7.5-L)*SR); a0=int(J*SR); seg=M[src:src+n-a0]*db(-2.5); x=np.minimum(1,np.arange(len(seg))/(.35*SR))[:,None]; mus[a0:]=mus[a0:]*np.sqrt(1-x)+seg*np.sqrt(x)
k=int(.03*SR); mus[:200]*=np.linspace(0,1,200)[:,None]; mus[-200:]*=np.linspace(1,0,200)[:,None]
rm=np.sqrt((mus[:int(13*SR)]**2).mean()); mus*=rv*db(-16.5)/rm
env=np.convolve(np.abs(voz).max(1)[::48],np.ones(120)/120,"same"); env=np.repeat(np.clip(env/(rv*.5),0,1),48)[:n]; mus*=(1.5-.5*env)[:,None]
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
# motor sintetizado: d = duração, f0→f1 = giro
def motor(d,f0,f1,vib=0):
    t=T(d); f=np.linspace(f0,f1,len(t))*(1+vib*np.sin(2*np.pi*11*t)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*h+h)/h**.8 for h in(.5,1,1.5,2,3,4)); return lp(np.tanh(x*1.6)+.12*R.normal(0,1,len(t)),1500)*np.minimum(1,np.minimum(t/.08,(d-t)/.12))
def povo(d,vol=1): t=T(d); return sum(bp(N(d),a,b) for a,b in((350,700),(700,1400),(1300,2600)))*np.minimum(1,np.minimum(t/.15,(d-t)/.35))*(1+.25*np.sin(2*np.pi*2.3*t))
def chuva(d): t=T(d); return bp(N(d),1800,7000)*np.minimum(1,np.minimum(t/.4,(d-t)/.3))
# S1 pódio
put(0,povo(3.7),.16); put(1.35,sino(1500,.4),.1); put(2.3,sopro(.4,300,1500),.3); put(2.5,metal(620,.35),.26); put(2.95,pop(520),.2)
# S2
put(3.62,sopro(.4),.34); put(3.75,povo(2.6),.22); put(4.0,motor(2.0,150,60),.2)
put(6.38,sopro(.3),.28); put(6.72,metal(700,.4),.3,-.3); put(6.98,metal(760,.4),.3); put(8.35,pop(300),.25,.3); put(8.4,sino(500,.5),.14,.3)
# S3 largada
for i in range(5): put(10.2+i*.14,sino(880,.12),.22,(i-2)*.3)
put(10.97,sino(1760,.5),.3); put(11.05,motor(2.75,90,330),.4); put(11.05,povo(2.75),.26); put(11.2,sopro(.8,500,3000),.35)
# S4 clac
put(13.8,motor(.86,330,350),.36); put(14.64,baque(70,.5),.9); put(14.64,metal(230,.8),.7); put(14.68,bp(N(.3),1200,6000)*np.exp(-T(.3)*14),.5); put(14.8,motor(.95,210,120,.12),.32)
for i in range(6): put(15.05+i*.09,metal(500+R.random()*400,.12),.2,R.random()-.5)
put(15.64,sopro(.25),.3)
for t in(16.2,16.33,16.45,16.6): put(t,clique(),.35)
for t in(17.14,18.07,19.0): put(t,metal(180,.4),.42); put(t,bp(N(.2),1500,6000)*np.exp(-T(.2)*20),.35); put(t+.55,baque(90,.3),.42)
# S5 coração
for t in np.arange(20.0,22.6,1.0): put(t,baque(52,.3),.5); put(t+.24,baque(46,.3),.35)
for t in(20.67,20.93): put(t,metal(170,.35),.26)
# S6 bicicleta
for i,t in enumerate(np.arange(22.95,26.9,.42)): put(t,np.sin(2*np.pi*(240+90*np.sin(T(.26)*12))*T(.26))*np.sin(np.pi*T(.26)/.26)*.6,.13); put(t+.18,clique(),.22)
put(26.98,pop(260,.2),.42); put(27.0,sopro(.5,500,3000),.4); put(27.05,motor(1.2,80,120,.08),.36)
# S7
put(28.2,motor(3.5,230,265,.03),.24); 
for t in np.arange(28.4,29.7,.21): put(t,clique(),.18)
put(29.82,sopro(.3),.3); put(29.9,motor(1.6,120,300),.3,.2)
put(31.98,pop(900,.12),.4); put(32.2,tremor(1.3),.75); put(32.2,chuva(7.1),.17); put(33.38,motor(2.75,240,290,.02),.24)
for i,t in enumerate(np.arange(33.7,35.9,.36)): put(t,pop(620-i*55,.12),.22)
# S8
put(36.0,motor(1.7,300,240),.38); put(36.3,sopro(.7,400,3000),.45); put(36.88,sino(1300,.6),.3); put(36.9,povo(2.5),.3); put(38.1,motor(1.2,250,210),.24)
put(39.4,povo(1.9),.62); put(39.42,baque(62,.5),.6); 
for i in range(5): put(39.6+i*.27,pop(300+R.random()*300),.25,R.random()-.5)
# S9
put(41.1,sopro(.4,200,1200),.24); put(41.3,chuva(2.7),.07); put(41.3,lp(N(2.4),500)*np.exp(-T(2.4)*1.2),.14); put(42.05,madeira(150),.2); put(42.85,baque(80,.25),.34); put(43.65,baque(80,.25),.28)
put(43.9,povo(2.2),.14)
for t in np.arange(44.1,45.95,.5): put(t,baque(120,.14),.2); put(t+.25,baque(105,.14),.16)
# S10
put(46.0,povo(8.0),.13); put(47.4,sopro(.8,300,2200),.32); put(48.3,povo(2.6),.4); put(48.35,sino(1050,1.0),.32); put(48.37,sino(1575,1.0),.22); put(51.55,metal(620,.35),.2); put(51.8,sopro(.4,300,1500),.24); put(52.35,metal(700,.3),.16)
vp=np.percentile(np.abs(voz[act]),99.5); fx*=vp*.62
mix=voz+mus+fx; mix=mix/np.abs(mix).max()*.97 if np.abs(mix).max()>.97 else mix
raw=B+"raw.wav"; import wave
w=wave.open(raw,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i",raw,"-af","volume=3dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",str(D),B+"mix.wav"],check=True)
q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
[print(f"{a:5.1f}-{b:4.1f} voz {q(a,b,voz):6.1f} musica {q(a,b,mus):6.1f} fx {q(a,b,fx):6.1f}") for a,b in((0,3.6),(3.9,10),(10.3,13.7),(13.9,19.8),(20,22.6),(22.9,28.3),(28.5,33.2),(33.4,36),(36.2,39.2),(39.4,41),(41.3,45.9),(46,53.8))]
