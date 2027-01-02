# som da cena-teste `aviao` (8 s, sem voz e sem custo): motor a pistão sintetizado, vento gravado (CC0), alarme, nuvem de neve e acorde da vila
import sys; from reais import *
import wave, numpy as np
from scipy.signal import butter, sosfilt
N=240; L=int(SR*N/30); o=np.zeros((L,2)); t=np.arange(L)/SR; rg=np.random.default_rng(4)
cv=lambda K:np.interp(t*30,[a for a,_ in K],[b for _,b in K])
fl=lambda x,a,b:sosfilt(butter(2,[a,b],"band",fs=SR,output="sos"),x)
def poe(q,x,g,p=0):
    i=int(q/30*SR); x=np.asarray(x)*g; n=min(len(x),L-i); o[i:i+n,0]+=x[:n]*min(1,1-p); o[i:i+n,1]+=x[:n]*min(1,1+p)
# motor: rotação sobe no puxão do manche, abafa dentro da nuvem, afasta no fim
hz=cv([(0,58),(50,62),(84,66),(104,88),(132,80),(160,66),(198,70),(208,76),(240,54)])*(1+.006*np.sin(2*np.pi*5*t)); ph=2*np.pi*np.cumsum(hz)/SR
m=sum(np.sin(ph*k+k*k)*a for k,a in ((.5,.5),(1,1),(1.5,.45),(2,.6),(3,.4),(4,.28),(5,.2),(6,.14),(8,.1))); pul=np.maximum(0,np.sin(ph*.5))**6; m=np.tanh(m*.8)*(.6+.5*pul)+fl(rg.normal(size=L),180,1500)*pul*.9
ph2=ph*1.013+1.1; m2=sum(np.sin(ph2*k+k*k)*q for k,q in ((.5,.5),(1,1),(1.5,.45),(2,.6),(3,.4),(4,.28))); m=m*.75+np.tanh(m2*.8)*.45 # bimotor: os dois batem um contra o outro
ab=cv([(0,.85),(84,.75),(100,1),(114,1),(121,.35),(128,.35),(134,.9),(160,.55),(190,.7),(203,1.35),(210,1.1),(222,.55),(240,.22)]); pan=cv([(0,0),(150,.1),(200,.35),(208,-.3),(220,0),(240,0)])
for c,s in ((0,-1),(1,1)): o[:,c]+=m*ab*(1+s*pan)*.36
poe(0,r("wind-1",8,90,2600,fi=.02,fo=.6),.34); poe(84,r("wind-2",1.8,150,3500,fi=.5,fo=.5),.55); poe(98,r("whoosh-4",.7,60,3500,vel=.6),.7,-.3)
nv=fl(rg.normal(size=L),250,2600)*cv([(0,0),(112,0),(121,1),(127,.9),(138,0),(240,0)]); o+=nv[:,None]*.20
poe(112,r("whoosh-2",None,50,1200,vel=.5),.8); poe(194,r("whoosh-1",None,50,2500,vel=.6),.9,.4); poe(203,r("whoosh-4",.7,40,1800,vel=.5),.9,-.3)
al=np.sin(2*np.pi*880*t)+.4*np.sin(2*np.pi*1760*t); o+=(fl(al,500,2500)*(np.sin(t*30*.30)>.25)*cv([(0,.05),(80,.07),(100,.05),(118,.012),(150,.006),(180,0),(240,0)]))[:,None]
for q,g in ((88,.5),(93,.35)): poe(q,r("metalLatch",None,200,None,vel=.8),g,-.2)
poe(40,r("creak2",.5,120,3000,vel=.7),.25); poe(100,r("creak1",.8,90,3000,vel=.6),.35)
# chegada: acorde quente e sino da vila ao longe
for f0,g in ((130.8,.5),(196,.4),(261.6,.4),(329.6,.35),(392,.25)):
    x=sum(np.sin(2*np.pi*f0*h*(1+d)*t)/h**1.6 for h in (1,2,3) for d in (-.002,.0025)); o+=(x*g*cv([(0,0),(204,0),(222,.045),(240,.05)]))[:,None]
poe(212,r("bell-1",1,200,4000,vel=.8,fo=.5),.22,.2)
o*=cv([(0,1),(228,1),(240,.25)])[:,None]; o=np.tanh(o/np.percentile(abs(o),99)*.9); o/=abs(o).max()/.56
w=wave.open(sys.argv[1],"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype("<i2").tobytes()); w.close()
