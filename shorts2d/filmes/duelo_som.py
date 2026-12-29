# som da PRÉVIA do duelo (sem voz): trilha antiga já paga da `mina` + efeitos por código. 0 crédito
from mina_som import *
from remo_som import vento_s
from lencol_som import passo_s, tensao, grilo
from bilhetes_som import tique
def sino(): return norm(eco(ding(196,2.2)+.6*ding(392,2.2)+.35*ding(523,2.2),.5,.35,2))
def assobio(d,f0,f1): x=T(d); f=f0+(f1-f0)*np.clip(x/d*1.6,0,1)+14*np.sin(6.2832*5.5*x); return fade(norm(np.sin(6.2832*np.cumsum(f)/SR)+.10*filt(R(len(x)),1200,3600)),.04,.12)
def freia(d=1.2): x=T(d); return fade(norm(np.sin(6.2832*np.cumsum(620*np.exp(-x*2.2)+45)/SR)+.4*filt(R(len(x)),100,900)*np.exp(-x*2)),.01,.3)
def zumbe(d,f=74): x=T(d); return fade(norm(np.sin(6.2832*f*x)+.5*np.sin(6.2832*f*1.505*x)+.25*np.sin(6.2832*f*4*x)*(.5+.5*np.sin(6.2832*.9*x))),.3,.4)
def gole(): x=T(.35); return fade(norm(filt(R(len(x)),500,2600)*(.5+.5*np.sin(6.2832*24*x))),.05,.08)
def batida(): x=T(.22); return norm(np.sin(6.2832*np.cumsum(70*np.exp(-x*9)+38)/SR)*np.exp(-x*14))
def rangido(d=.5): x=T(d); return fade(norm(filt(np.sign(np.sin(6.2832*np.cumsum(180+60*np.sin(6.2832*3*x))/SR)),400,2400)),.05,.1)
X=[(0,vento_s(3.0),.08,0),(6,batida(),.20,0),(28,voo(.9),.12,0),(94,voo(.4),.10,0),(110,voo(1.0),.10,0),(140,ding(1500,.6),.07,0),(170,tique(0),.2,0),(177,tique(1),.2,0),(184,sino(),.30,0),(208,rangido(),.06,-.2),(229,madeira(.6),.34,0),(229,impacto_s(.4),.22,0),(247,madeira(.6),.20,.3),
(252,assobio(.8,880,1180),.09,0),(252,tensao(2.4,58),.12,0),(268,batida(),.24,0),(276,batida(),.24,0),(290,gole(),.05,0),(304,vento_s(1.0),.14,0),(306,rangido(.6),.03,.2),(314,assobio(.6,1180,780),.08,0),(326,tensao(.45,80),.12,0),(339,voo(.3),.20,0),(340,metal(.4,1700),.16,0),(350,clique(),.20,0),(372,clique(),.24,0),(376,voo(.6),.20,0),(392,zumbe(.5,96),.16,0),
(404,eco(tiro(),.2,.4,3),.66,0),(406,voo(1.2),.20,0),(446,voo(2.0),.30,0),(512,freia(1.4),.30,0),(520,zumbe(8.4),.15,0),(562,ding(760,.6),.07,0),(612,gole(),.12,.1),(650,ding(1320,.7),.08,0),(682,ding(1760,1.2),.14,-.2),(686,rangido(.7),.05,-.2),
(772,voo(.45),.30,0),(783,metal(.7,900),.34,-.2),(783,madeira(.6),.26,-.2),(796,rangido(.6),.07,-.2),(833,impacto_s(.4),.20,0),(834,ding(420,.7),.09,0),(862,tensao(1.6,70),.18,0),(872,fade(norm(filt(R(int(SR*1.7)),1800,9000)),.2,.3),.12,0),(890,impacto_s(.8),.30,0),(902,metal(.35,1700),.16,0),(912,clique(),.22,0),(924,voo(.5),.22,0),(942,eco(tiro(),.2,.3,2),.50,0),
(1002,freia(1.0),.26,0),(1008,zumbe(7.2,82),.13,0),(1192,ding(1980,1.0),.13,0),(1210,arpejo((79,84,88),.07),.10,.2),(1224,tensao(2.1,64),.18,0),(1290,voo(.35),.26,0),(1306,voo(.4),.14,0),(1314,eco(ding(300,.6),.14,.4,3),.14,0),(1330,impacto_s(.3),.16,0),(1332,ding(520,.8),.10,0),
(1366,voo(.35),.10,0),(1408,clique(),.22,-.2),(1419,estalo(),.26,-.3),(1420,arpejo((76,79,84,88,91),.05),.16,-.2),(1452,voo(.5),.10,0),(1470,ding(2300,1.0),.13,-.2),(1494,metal(.5,2500),.12,-.1),(1556,voo(.4),.10,0),(1581,madeira(.6),.24,0),(1588,ding(1760,.4),.12,0),(1589,arpejo((72,76,79,84,88,91),.05),.17,0),(1620,vento_s(2.6),.14,0),(1624,assobio(.8,880,1180),.09,.1),(1650,assobio(.7,1180,780),.08,.1),(1682,tensao(.6,70),.12,0)]
X+=[(958+i*6,norm(tiro()[:int(SR*.8)]),.40,(-1)**i*.12) for i in range(5)]+[(1366+i*12,voo(.2),.12,-.2) for i in range(4)]
X+=[(1002+int((-2.35+.85*i-.46+3.4)/.036),ding(1500+i*180,.7),.12,.1) for i in range(5)]+[(1012+int((-2.35+.85*i-.46+3.4)/.036),metal(.35,2100+i*150),.17,.1) for i in range(5)]
X+=[(q,passo_s(),.13 if i%2 else .10,(-1)**i*.1) for i,q in enumerate(list(range(1004,1126,14))+list(range(1626,1695,14)))]+[(1530+i*8,metal(.12,2500),.05,.2) for i in range(3)]
if __name__=="__main__":
    N=1700; n=int(SR*N/30); M=load(S.V+"mina_mus.mp3") if hasattr(S,"V") else load("audio/metodo/mina_mus.mp3"); print("trilha",len(M)/SR,"s de",n/SR)
    c=int(51.9*SR); k_=int(.5*SR); u=(np.sin(np.linspace(0,np.pi/2,k_))**2)[:,None]; M=np.concatenate([M[:c],M[c:c+k_]*(1-u)+M[:k_]*u,M[k_:8*SR]]) # a trilha tem 54 s: volta ao começo na parede dos chapéus (e ajuda o laço)
    m=mus(M,n)
    if len(m)<n: m=np.concatenate([m,np.zeros((n-len(m),2))])
    a=np.abs(m[:,0])>.02; m*=.12/np.sqrt((m[a]**2).mean()); q_=np.arange(n)/SR*30; m*=np.interp(q_,[0,248,254,322,330,390,400,440,446,508,516,766,774,860,1000,1006,1124,1222,1226,1300,1318,1360,1368,1690,1700],[1,1,.45,.45,.7,.35,.2,.6,1,1,.22,.22,1,1,1,.28,.35,.35,.6,.4,.12,.3,1.1,1.1,.9])[:,None]; m[:200]*=np.linspace(0,1,200)[:,None]; fx=np.zeros((n,2))
    for q,s,g,p in X: i=int(q/30*SR); s=s[:n-i]; fx[i:i+len(s),0]+=s*g*min(1,1-p); fx[i:i+len(s),1]+=s*g*min(1,1+p)
    x=m+fx*.75; x/=max(1,np.abs(x).max()/.97); B=os.path.expanduser("~/canal/web3/f_duelo/"); os.makedirs(B,exist_ok=True); w=wave.open(B+"raw.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype("<i2").tobytes()); w.close()
    r=lambda f:subprocess.run(f"ffmpeg -hide_banner -i {B}{f} -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:'",shell=True,capture_output=True,text=True).stdout
    g=-14-float(r("raw.wav").split("I:")[1].split()[0])+.4; subprocess.run(["ffmpeg","-y","-v","error","-i",B+"raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false","-ar",str(SR),B+"mix.wav"],check=True); print(g,r("mix.wav"))
    l=lambda y,t:20*np.log10(np.sqrt((y[t*SR*4:(t+1)*SR*4]**2).mean())+1e-9); print("trilha/efeitos por 4 s:"," ".join(f"{l(m,t):.0f}/{l(fx,t):.0f}" for t in range(15)))
