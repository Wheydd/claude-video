# som da prévia `barreira` (sem voz, 0 crédito): trilha já paga BEM baixa + efeitos GRAVADOS (reais.py, CC0)
from reais import *
from dubla_som import previa, fecha
N=1267
pn=lambda i:(-1)**i*.15
# ambiente: noite na rua, motor rodando (grave, gravado), vento
def noite(a,b,g): return [(q,r("wind-1",(min(b,q+165)-q)/30+.2,80,1500,vel=.6,fi=.2,fo=.3),g,0) for q in range(a,b,150)]
_rg=np.random.default_rng(7)
def _mot(d,f0,f1,hi): # motor pequeno de 4 cilindros, feito em numpy: pulsos irregulares + harmônicos + sopro
    n=int(SR*d); t=np.arange(n)/SR; jit=np.interp(t,np.arange(0,d+.1,.035),1+.022*_rg.standard_normal(len(np.arange(0,d+.1,.035)))); ph=2*np.pi*np.cumsum(np.linspace(f0,f1,n)*jit)/SR
    x=sum(np.sin(ph*k+.7*k*k)/k**.85 for k in (.5,1,1.5,2,3,4,5,6,8)); x=np.tanh(x*.9)*(.72+.28*np.sin(ph*.25))+.35*_rg.standard_normal(n)*np.maximum(0,np.sin(ph))**3
    F=np.fft.rfft(x); w=np.fft.rfftfreq(n,1/SR); F*=1/(1+(w/hi)**2)**1.2*np.clip(w/45,0,1); x=np.fft.irfft(F,n); x/=np.abs(x).max(); k=int(.05*SR); e=np.ones(n); e[:k]=np.linspace(0,1,k); e[-2*k:]=np.linspace(1,0,2*k); return x*e*.5
def motor(a,b,g,v=.9,hi=900): return [(a,_mot((b-a)/30+.08,(34 if v<1.2 else 62)*v,(34 if v<1.2 else 105)*v,hi),g,0)]
pas=lambda qs,g,m="wood":[(q,r(f"footstep_{m}_00{i%4}",None,None,None),g,pn(i)) for i,q in enumerate(qs)]
suspiro=lambda q,g,v=.6:[(q,r("whoosh-4",1.1,50,None,vel=v),g,0)]
freia=lambda q,d,g:[(q,r("creak2",d,500,6000,vel=2.1,fo=.3),g,.1),(q,r("whoosh-3",d,200,None,vel=.9,fo=.3),g*.9,-.1)]
X=noite(0,341,.12)+motor(0,50,.34,1.3,1500)+suspiro(0,.34,.8)+[(20,r("whoosh-5",.9,80,None,vel=.8),.26,0),(46,r("whoosh-3",.5,80,None),.28,.2)]
X+=[(60,r("impactMetal_heavy_001",None,80,5000),.34,-.2),(67,r("impactMetal_heavy_003",None,80,5000),.34,-.2),(80,r("lever-1",None,300,None,vel=1.3),.28,.3)]
X+=motor(105,245,.16)+[(108,r("creak1",.6,200,None),.14,0),(112,r("metalClick"),.18,-.1),(155,r("whoosh-2",.3,200,2500),.16,0),(184,r("whoosh-2",.3,200,2500,vel=.8),.14,0),(196,r("creak2",.4,100,4000),.22,0),(203,r("whoosh-1",.35,120,None),.20,0),(212,r("metalLatch"),.16,0)]
X+=[(262,r("whoosh-5",1.4,60,2500,vel=.5),.26,0),(290,r("wind-3",1.6,45,800,vel=.8,fi=.6,fo=.4),.34,0)]
X+=noite(341,396,.10)+[(q,r("mechanical-ratchet-heavy",.12,900,None,vel=1.5),.16,-.1) for q in (348,352,356)]+[(366,r("whoosh-2",.2,500,None,vel=1.3),.10,.1),(382,r("metalClick"),.12,0)]
X+=[(396,r("whoosh-1",.35,150,None),.18,0),(412,r("impactWood_light_001"),.18,0),(424,r("metalClick"),.14,.1)]
X+=motor(451,463,.30,1.1)+[(463,r("impactWood_heavy_001"),.46,0),(463,r("impactPlate_heavy_001",None,70,None),.34,0),(470,r("creak1",.5,200,None),.14,.1)]
X+=[(489,r("creak2",.3,150,4000),.22,0),(497,r("creak2",.3,150,4000,vel=1.1),.24,0),(506,r("impactMetal_heavy_001",None,100,None),.32,0),(508,r("whoosh-1",.35,120,None),.24,0),(519,r("impactMetal_heavy_002",None,300,None),.14,0)]
X+=[(533,r("metalClick"),.20,0),(538,r("hiss-2",1.2,300,7000,vel=.8,fo=.4),.34,.1),(556,r("creak3",.6,60,2500,vel=.6),.16,0)]
X+=noite(571,761,.12)+motor(571,701,.15,.8)+[(574,r("paper-1",.4),.20,.2),(592,r("paper-2",.4),.18,.2),(614,r("paper-1",.3),.16,.2),(643,r("whoosh-1",.3,120,None),.22,.2)]+[(q,r("impactPlate_heavy_002",None,35,170,vel=.5),.30,0) for q in range(605,700,16)]
X+=[(q,r("impactPlate_heavy_002",None,35,180,vel=.5),.44,0) for q in (704,709,722,727,738,743,752,756)]+pas((706,716,746),.20)+[(728,r("impactPlate_heavy_000",None,60,3500),.42,.1),(740,r("creak1",.5,150,2500,vel=.7),.12,-.2)]
X+=[(765,r("lever-1",None,120,None),.44,-.2),(767,r("impactMetal_heavy_000",None,100,4000),.20,-.2),(787,r("impactWood_heavy_001",None,60,2500),.38,.1)]+motor(787,823,.50,1.6,2400)+[(789,r("whoosh-4",1.4,50,None,vel=.9),.42,0)]+freia(796,.9,.20)
X+=motor(823,838,.46,1.7,2400)+[(836,r("whoosh-4",1.4,40,1800,vel=.45,fi=.2),.46,0),(856,r("impactMetal_heavy_003",None,120,None,vel=.9),.20,.1),(857,r("mechanical-ratchet-heavy",.5,1200,None,vel=1.4),.16,0),(862,r("creak2",.5,300,6000,vel=1.5),.16,0)]+motor(874,905,.46,1.7,2400)+[(876,r("whoosh-3",1.0,60,None,vel=.8),.46,-.2)]
X+=noite(901,951,.14)+[(q,r("creak1",.25,500,None,vel=1.5),.12,0) for q in (904,914,924,934)]+[(q,r("metalClick",None,500,None),.20,.3) for q in (916,922,929,936)]+[(903,r("wind-3",1.2,40,700,vel=.9,fo=.8),.30,-.2)]
X+=freia(951,1.0,.34)+motor(951,982,.28,1.0)+noite(951,1057,.10)+[(983,r("hiss-4",.8,200,4000,vel=.7,fo=.5),.14,0),(1002,r("creak2",.4,100,4000),.24,0),(1012,r("whoosh-1",.4,120,None,vel=.8),.18,0),(1034,r("metalClick"),.10,0)]
X+=pas(range(1060,1087,8),.18)+[(1094,r("impactWood_light_001"),.16,0),(1099,r("metalClick",None,700,None,vel=1.4),.18,.2),(1104,r("metalClick",None,700,None,vel=1.5),.14,.2)]
X+=noite(1119,1267,.12)+motor(1119,1252,.24,.9)+[(1146,r("creak2",.4,400,5000,vel=1.6),.16,0)]+[(q,r("impactPlate_heavy_002",None,35,170,vel=.5),.30,0) for q in range(1180,1222,15)]+[(1193,r("whoosh-2",.25,200,None),.14,.2),(1224,r("whoosh-2",.3,200,None),.16,0)]+motor(1252,1267,.44,1.5,2200)+[(1250,r("lever-1",None,120,None),.36,0),(1253,r("whoosh-5",.5,60,None,vel=.9),.30,0)]
X=[(q,s,g,p) for q,s,g,p in X if q<N]
env=([0,240,300,395,460,570,640,700,706,760,787,834,842,872,900,950,1000,1057,1119,1180,1222,1250,1266],[1,1,1,.9,.9,.8,.6,.35,.3,.3,1,1,.35,1,1,.9,.7,.7,.8,.5,.5,1,1])
if __name__=="__main__": previa("barreira",N,X,"mina",gm=.09,gf=.48,env=env) if "previa" in sys.argv else fecha("barreira",X,"mina",env,gm=-22,gf=.48)
