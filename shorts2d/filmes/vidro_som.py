# som do `vidro`: trilha composta em vidro_trilha.py (0 crédito) + efeitos GRAVADOS (reais.py, CC0); vidro quebrando = pratos e moedas gravados, agudos, em muitas batidas
import sys
from reais import *
from dubla_som import previa, fecha
N=1572; rng=np.random.default_rng(5)
pn=lambda i:(-1)**i*.15
vento=lambda q,g,d=.45,v=.9,p=0:[(q,r("whoosh-1",d,120,None,vel=v),g,p)]
pas=lambda qs,g,m="carpet":[(q,r(f"footstep_{m}_00{i%4}"),g,pn(i)) for i,q in enumerate(qs)]
areia=lambda q,d,g,p=0:[(q,r("spray-1",d,900,7000,vel=.8,fi=.08,fo=.25),g,p),(q,r("hiss-1",d,1500,8000,fi=.1,fo=.3),g*.5,p)]
fogo=lambda a,b,g:[(a,r("wind-2",(b-a)/30,50,600,vel=.7,fi=.15,fo=.2),g,0),(a,r("frying_sizzle-1",(b-a)/30,500,5000,vel=.6,fi=.1,fo=.2),g*.35,0)]
def cacos(d,m,lo=1800,v0=1.6,v1=3.2,queda=3.): # muitas batidas agudas: caco no chão
    o=np.zeros(int(SR*(d+.7))); B=[r("impactPlate_heavy_00%d"%(i%3),None,lo,None,vel=v) for i,v in enumerate(np.linspace(v0,v1,9))]+[r("handleCoins",.2,2500,None,vel=v) for v in (1.6,2.1)]
    for t in np.sort(rng.random(m)**1.8*d):
        x=B[rng.integers(len(B))]*(.25+.75*rng.random())*np.exp(-t*queda/d*.6); i=int(t*SR); x=x[:len(o)-i]; o[i:i+len(x)]+=x
    return norm(o)
tin=lambda q,g,v=3.,p=0:[(q,r("impactPlate_heavy_001",.5,2200,None,vel=v,fo=.3),g,p)]
bolha=lambda q,g,v=1.:[(q,r("impactWood_light_001",.12,120,900,vel=.8*v,fo=.08),g,pn(int(q)))]
X=[(2,r("metalClick",None,900,None),.10,-.1)]+areia(4,1.25,.34,.1)+areia(26,.6,.18)+vento(4,.18,.5,.8)
X+=[(52,r("footstep_snow_001",None,150,None,vel=.8),.50,0)]+areia(56,.7,.24,.2)+vento(60,.16,.4)
X+=areia(86,1.0,.24,.2)+[(82,r("creak2",.25,300,4000,vel=1.5),.12,0)]
X+=vento(128,.24,.4,1.1)+[(132,r("whoosh-3",.8,50,1400,vel=.8),.46,.1),(134,r("frying_sizzle-2",1.0,800,None,fo=.4),.20,.1)]+fogo(118,252,.34)+vento(148,.28,.8,.6)
for q in range(176,250,9): X+=bolha(q,.20,.7+.5*rng.random())
X+=[(222,r("frying_sizzle-1",.5,400,5000,fo=.3),.16,0)]
X+=fogo(252,360,.14)+[(290,r("impactWood_light_002",.2,80,700,vel=.6),.26,.2),(292,r("frying_sizzle-2",.7,1000,None,fo=.4),.18,.2)]
for i,q in enumerate((309,321,333,345)): X+=[(q,r("wind-3",.42,200,2600,vel=1.35-.08*i,fi=.06,fo=.16),.34,-.1),(q+2,r("whoosh-3",.35,60,700,vel=1.1-.1*i),.12,.2)]
X+=[(318,r("creak3",1.0,300,2500,vel=.8,fi=.2,fo=.3),.08,.2)]
for q in (370,390,410,430): X+=vento(q-5,.28,.6,.65,pn(q))+[(q,r("creak1",.3,200,3000),.08,-.2)]
X+=[(446,r("whoosh-2",.5,150,None,vel=.8),.16,0)]+fogo(440,548,.12)
X+=[(500,r("frying_sizzle-1",1.5,1200,None,fi=.1,fo=.2),.24,0),(500,r("pencil-1",1.5,900,6000,vel=.8),.14,0)]+tin(544,.30,2.4)
X+=fogo(548,606,.30)+[(554,r("creak2",1.0,150,2000,vel=.7,fi=.1,fo=.2),.14,0)]+vento(572,.20,.7,.6)
X+=tin(612,.14,2.0)+[(612,r("whoosh-2",.3,200,None),.12,0)]
for q in range(652,680,7): X+=[(q,r("pencil-1",.22,500,6000,vel=.7),.26,pn(q)*1.5)]
X+=vento(682,.18,.4,.8)+tin(697,.20,1.8)+[(697,r("impactWood_heavy_001",None,90,None),.22,0)]
for q in range(701,720,7): X+=[(q,r("pencil-1",.22,500,6000,vel=.7),.24,pn(q)*1.5)]
X+=[(722+5*i,r("pencil-1",.14,1000,None,vel=1.2),.20,-.2) for i in range(6)]+[(760,r("impactWood_light_000"),.14,0)]
X+=vento(802,.16,1.2,.45)+[(802,r("wind-1",1.5,60,500,fi=.2,fo=.3),.18,0)]+[(848,r("gate-3",.5,80,None),.34,0),(856,r("whoosh-3",1.1,40,1600,vel=.6),.60,0),(858,r("wind-2",1.2,40,500,vel=.6,fi=.1,fo=.3),.50,0),(868,r("hiss-2",.9,600,7000,fo=.5),.30,0),(868,r("impactWood_heavy_002",None,35,500,vel=.5),.44,0)]
X+=fogo(892,1002,.22)+[(894,r("hiss-3",1.0,500,5000,fi=.2,fo=.5),.14,0)]+[(938,r("impactMetal_heavy_001",None,200,5000,vel=1.5),.10,.3),(943,r("impactMetal_heavy_001",None,200,5000,vel=1.3),.08,.3)]+tin(968,.10,3.6)
for i in range(7): X+=[(1002+9*i,cacos(.25,7),.26+.02*i,.25),(1002+9*i,r("paper-1",.15,500,None,vel=1.4),.10,.1)]
X+=[(1066,r("hiss-4",1.0,800,8000,fi=.3,fo=.4),.20,0),(1093,r("impactPlate_heavy_002",.5,700,None,vel=1.9,fo=.3),.60,0),(1093,r("impactWood_light_003",.2,900,None,vel=1.8),.40,0),(1096,cacos(.55,16,2600,2.4,3.6),.30,0)]
X+=vento(1128,.34,1.0,.7)+[(1130,r("wind-4",3.6,80,2500,vel=1.2,fi=.3,fo=.5),.34,0)]+[(q,r("whoosh-2",.3,150,None,vel=1.1),.20,pn(i)) for i,q in enumerate((1152,1168,1182,1196,1210,1222))]+[(1130,r("mechanical-ratchet-light",3.6,200,2500,vel=.8,fi=.2,fo=.3),.06,0)]
X+=tin(1253,.30,2.6)+[(1256,r("bell-1",.9,1500,None,vel=2.0,fo=.6),.14,.1)]
X+=pas(range(1280,1334,9),.20)+[(1290,r("creak1",.4,200,3000,vel=.9),.07,0),(1314,r("creak1",.4,200,3000,vel=1.1),.07,0)]
X+=[(1342,r("impactMetal_heavy_000",None,200,None,vel=1.3),.50,-.2),(1344,r("clang-2",.5,250,None,fo=.3),.22,-.3)]+[(1352,r("whoosh-3",1.1,60,1800,vel=.55),.34,0),(1352,r("wind-1",1.0,60,600,fi=.2,fo=.1),.16,0)]
X+=[(1384,cacos(1.1,95,1100,1.2,3.0,2.5),.95,0),(1384,r("impactPlate_heavy_000",None,200,None,vel=.9),.70,0),(1385,r("impactPlate_heavy_002",None,500,None,vel=1.6),.55,.2),(1384,r("impactWood_heavy_000",None,40,700,vel=.7),.40,0)]+vento(1390,.20,.4,1.2)+tin(1427,.32,3.2,.1)+tin(1433,.16,3.5,.1)
X+=[(1443,r("handleCoins",.4,1500,None,vel=1.6),.20,0)]+vento(1450,.24,.4,1.1)+[(1456,cacos(.4,18,1600),.34,.1),(1456,r("whoosh-3",.8,50,1400,vel=.8),.46,.1)]+fogo(1442,1515,.32)
for q in (1484,1492,1500,1506): X+=bolha(q,.20,.9)
X+=vento(1496,.30,.7,.6)+[(1517,r("bell-1",1.0,1500,None,vel=2.3,fo=.7),.16,.1)]+tin(1526,.14,3.4)+[(1540,r("wind-3",1.0,300,2500,vel=.8,fi=.3,fo=.3),.06,0)]
env=([0,1380,1384,1396,1440,1450,1571],[1,1,1.05,.8,.8,1,1])
if __name__=="__main__": previa("vidro",N,X,"vidro",gm=.09,gf=.55,env=env) if "previa" in sys.argv else fecha("vidro",X,"vidro",env,gm=-13.5,gf=.85)
