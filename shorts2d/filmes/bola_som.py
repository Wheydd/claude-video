# som da prévia `bola` (sem voz, 0 crédito): trilha já paga BEM baixa + efeitos GRAVADOS (reais.py, CC0) + tiros (audio/arma)
from reais import *
from dubla_som import previa, fecha
from arvore_som import tiro, bum, longe, vento, passos
N=1821; pn=lambda i:(-1)**i*.15
def motor(a,b,g): return [y for q in range(a,b,150) for y in [(q,r("wind-3",(min(b,q+165)-q)/30+.2,35,420,vel=.6,fi=.3,fo=.4),g,0)]]
catraca=lambda a,b,p,g:[(q,r("mechanical-ratchet-heavy",.3,80,5000),g,pn(i)) for i,q in enumerate(range(a,b,p))]
X=motor(0,176,.34)+vento(0,120,.08)+[(2,r("creak1",None,150,None),.16,0),(78,r("whoosh-4",1.0,100,None),.18,0)]
X+=vento(120,220,.14,"wind-1")+[(182,r("creak2",1.0,60,3000,vel=.6),.26,0)]+[(q,r(f"impactMetal_heavy_00{i%4}",None,150,6000,vel=1.1),.13,pn(i)) for i,q in enumerate(range(183,210,6))]+[(182,r("impactPlate_heavy_000",None,40,2500,vel=.7),.40,0)]
X+=motor(220,330,.20)+catraca(228,266,7,.20)+[(268,r("metalLatch"),.20,0),(270,r("gate-2",.8,100,None,fo=.3),.18,0)]+[(q,r(f"footstep_carpet_00{i%4}",None,None,None),.16,pn(i)) for i,q in enumerate((284,292,303,315))]+[(326,r("creak1",.4,200,None),.12,0)]
X+=motor(330,558,.24)+vento(330,558,.05)+[(338,r("footstep_carpet_001"),.16,0),(385,r("metalClick"),.16,-.2),(410,r("impactMetal_heavy_001",None,150,6000),.16,.2),(455,r("whoosh-1",.5),.10,0),(464,r("footstep_carpet_002"),.16,0),(490,r("paper-1",.5),.10,-.1),(520,r("creak1",.5,200,None),.08,0)]
X+=motor(558,678,.20)+vento(558,678,.16,"wind-1")+[(565,r("creak1",None,250,None,vel=1.2),.12,0),(630,r("whoosh-5",None,None,None,vel=.7),.14,0)]
X+=motor(678,780,.32)+[(682,r("whoosh-3",1.0,120,None,vel=.7),.26,-.3),(706,r("whoosh-4",1.0,100,None,vel=.8),.22,.2),(742,r("creak1",.4,200,None),.08,0)]
X+=motor(780,892,.26)+catraca(782,884,8,.13)+[(784,r("whoosh-2",.8,150,None),.16,-.2),(826,r("whoosh-2",.9,150,None,vel=.8),.16,.2),(850,r("creak2",.8,100,3000),.16,0)]
X+=motor(892,1014,.24)+[(896,r("lever-1",None,150,None),.14,0),(934,r("metalClick"),.12,0),(925,r("whoosh-3",1.2,80,2500,vel=.55,fi=.5,fo=.1),.20,0),(972,r("metalClick"),.20,0)]
X+=[(q,tiro(("tiro1","tiro2")[i%2],.45,45,9000,.95),.34,pn(i)) for i,q in enumerate(range(979,1027,3))]+[(q,r("handleCoins",.3,1200,None,vel=1.2),.05,pn(i)) for i,q in enumerate(range(984,1014,9))]
X+=motor(1014,1084,.24)+[(1023,r("impactPlate_heavy_001",None,60,5000,vel=.8),.40,.1)]+bum(1024,.30,.1)+[(1030,r("hiss-2",1.4,200,5000,fo=.5),.12,.2),(1034,r("whoosh-5",None,60,None,vel=.5),.28,.2),(1062,r("hiss-1",.6,500,8000,fo=.3),.08,0)]
X+=motor(1084,1180,.18)+[(1086,r("metalClick"),.14,0),(1090,r("footstep_wood_001"),.12,.2),(1103,r("lever-1",None,150,None),.14,0)]+[]+[(1161,r("footstep_carpet_001",None,None,None),.10,0),(1170,r("footstep_carpet_002",None,None,None),.10,.1)]
X+=motor(1180,1295,.24)+[(1189,tiro("tiro2",.6),.40,.2),(1189,r("impactPlate_heavy_002",None,400,None,vel=1.5),.34,.2),(1190,r("handleCoins2",.7,1500,None,vel=1.3),.14,.2),(1203,r("impactMetal_heavy_002",None,60,5000),.24,0),(1213,r("impactMetal_heavy_000",None,60,5000),.24,0),(1212,r("creak3",.6,100,4000),.16,0)]
X+=[(1237,r("metalLatch"),.24,0),(1238,r("gate-1",.8,100,None,fo=.3),.22,0)]+vento(1238,1275,.40,"wind-1")+[(1274,r("impactPlate_heavy_001",None,80,5000),.42,0),(1277,r("metalLatch"),.22,0)]
X+=motor(1295,1373,.24)+[(1300,r("hiss-4",.4,900,6000,fo=.1),.06,0),(1341,r("lever-1",None,100,None),.18,0),(1352,r("creak2",.8,80,3000,vel=.7),.22,0)]
X+=motor(1373,1519,.20)+[(1388,r("metalLatch"),.22,.1)]+catraca(1389,1429,7,.26)+[(q,r("creak1",.3,200,4000),.09,pn(i)) for i,q in enumerate(range(1392,1429,14))]+[(q,r("gate-3",.8,60,3000,vel=.6,fo=.3),.12,0) for q in (1431,1450)]+catraca(1433,1512,9,.12)
X+=motor(1519,1581,.18)+[(1523,r("metalLatch"),.20,0),(1524,r("gate-2",.7,100,None,fo=.3),.18,0)]+[(1531+a,r(f"footstep_carpet_00{i}",None,None,None),.26,0) for i,a in enumerate((4,16,28))]+[(1562,r("whoosh-1",.5),.16,0)]
X+=motor(1581,1643,.36)+[(1583,r("whoosh-4",.8,80,None),.24,-.2),(1594,r("impactPlate_heavy_000",None,35,2500,vel=.55),.60,0),(1595,r("impactMetal_heavy_003",None,60,5000,vel=.7),.36,0),(1597,r("creak2",1.4,60,3500,vel=.55),.34,.1),(1602,r("frying_sizzle-1",1.4,900,9000,ini=1,fo=.4),.18,-.2)]+[(q,r(f"impactMetal_heavy_00{i%4}",None,100,5000,vel=.9),.20,pn(i)) for i,q in enumerate((1602,1608,1615,1623,1632))]
X+=[(1645,r("hiss-3",1.0,300,7000,fo=.5),.10,.2),(1660,r("clang-3",.4,300,None,fo=.2),.10,.2)]+vento(1643,1821,.07)
X+=[(1690,r("whoosh-2",.8,150,None),.12,0),(1712,r("clang-2",.5,900,None,fo=.4),.07,0)]+[(q,r(f"footstep_carpet_00{i%4}",None,None,None),.14,pn(i)*2) for i,q in enumerate(range(1760,1782,5))]+[(1806,r("creak1",None,150,None),.12,0)]
X=[(int(q),s,g,p) for q,s,g,p in X if q<N]
env=([0,970,978,1030,1045,1180,1189,1235,1275,1590,1596,1643,1660,1735,1742,1785,1800,1821],[1,1,.5,.5,1.1,1.1,.6,.7,.9,.9,.6,.6,1,1,.4,.4,1,1])
if __name__=="__main__": previa("bola",N,X,"navio",gm=.09,gf=.48,env=env) if "previa" in sys.argv else fecha("bola",X,"navio",env,gm=-22,gf=.48)
