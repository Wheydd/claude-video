# som da prévia `descarga` (sem voz, 0 crédito): trilha já paga BEM baixa + efeitos GRAVADOS (reais.py, CC0)
from reais import *
from dubla_som import previa, fecha
from arvore_som import bum, vento
N=2028; alonga=lambda q:q+26*(q>=230)+18*(q>=288)+18*(q>=420) # planos alongados para a voz
pn=lambda i:(-1)**i*.15
# zumbido do casco por dentro / ronco abafado do mar por fora
def casco(a,b,g): return [(q,r("wind-3",(min(b,q+165)-q)/30+.2,30,260,vel=.5,fi=.3,fo=.4),g,0) for q in range(a,b,150)]
def mar(a,b,g): return [(q,r("wind-1",(min(b,q+165)-q)/30+.2,60,1400,vel=.6,fi=.3,fo=.4),g,0) for q in range(a,b,150)]
def agua(a,b,g): return [(q,r(f"frying_sizzle-{1+i%2}",min(b-q,48)/30+.2,120,5200,ini=.6,vel=.7,fi=.05,fo=.2),g,pn(i)) for i,q in enumerate(range(a,b,42))]+[(q,r("spray-1",min(b-q,30)/30+.1,90,3500,vel=.55,fi=.05,fo=.15),g*.7,-pn(i)) for i,q in enumerate(range(a,b,26))]
def ronco(a,b,g): return [(q,r("wind-2",(min(b,q+100)-q)/30+.2,30,400,vel=.7,fi=.1,fo=.3),g,0) for q in range(a,b,90)]
catraca=lambda a,b,p,g:[(q,r("mechanical-ratchet-heavy",.3,80,5000),g,pn(i)) for i,q in enumerate(range(a,b,p))]
pas=lambda qs,g,m="wood":[(q,r(f"footstep_{m}_00{i%4}",None,None,None),g,pn(i)) for i,q in enumerate(qs)]
bolha=lambda qs,g:[(q,r("whoosh-2",.25,300,1800,vel=.6+.1*(i%3),fo=.1),g,pn(i)) for i,q in enumerate(qs)]
X=casco(0,70,.20)+[(4,r("creak1",None,150,None),.10,0),(38,r("metalClick"),.16,.1)]
X+=mar(64,164,.20)+[(72,r("whoosh-5",None,60,2500,vel=.55),.24,0),(112,r("creak3",1.2,60,1800,vel=.5),.16,.2)]+bolha((90,104,126,144),.08)
X+=casco(164,360,.18)+[(q,r("paper-1",.25,900,None,vel=1.2),.09,pn(i)) for i,q in enumerate(range(168,226,8))]+[(236,r("metalClick"),.10,.1)]
X+=[(q,r("whoosh-1",.35,120,2500,vel=.6),.18,.1) for q in (242,259,276)]+[(q,r("creak2",.3,150,3000,vel=.9),.12,0) for q in (246,263)]
X+=[(289,r("spray-1",.7,150,6000,vel=.8,fo=.4),.34,0),(290,r("whoosh-3",.6,100,None,vel=.8),.22,-.1)]+[(q,r("metalClick",None,500,None,vel=.7),.05,pn(i)) for i,q in enumerate((318,331,346))]
X+=mar(360,420,.20)+[(364,r("hiss-2",1.5,150,3500,vel=.6,fo=.6),.26,0),(365,r("whoosh-4",1.1,60,2500,vel=.6),.28,.1)]+bolha(range(372,418,7),.10)
X+=casco(420,710,.18)+[(q,r("metalClick",None,None,None,vel=.9+.1*(q%3)),.10,pn(q)) for q in (424,435,446,457)]+[(480,r("paper-2",.5),.12,.2),(520,r("creak1",.4,200,None),.07,0)]
X+=catraca(547,574,9,.28)+catraca(577,602,9,.28)+[(609,r("lever-1",None,120,None),.34,0),(611,r("impactMetal_heavy_001",None,80,5000),.18,0),(614,r("hiss-1",1.0,400,8000,fo=.4),.20,.1)]
X+=[(660,r("creak3",1.4,60,2500,vel=.5),.22,0),(684,r("creak2",1.0,60,2000,vel=.5),.20,.2)]+bolha((664,676,690,702),.10)
X+=casco(710,770,.16)+[(734,r("impactMetal_heavy_002",None,60,3000,vel=.7),.24,.3),(754,r("lever-1",None,100,None),.42,0),(756,r("impactPlate_heavy_000",None,60,4000),.34,0),(760,r("creak2",.4,60,3000,vel=.6),.24,0)]
X+=[(770,r("impactPlate_heavy_001",None,40,3500,vel=.6),.60,0),(770,r("whoosh-4",1.0,50,None,vel=.7),.42,0)]+ronco(770,1052,.42)+agua(772,864,.34)+[(825,r("whoosh-3",.8,80,None,vel=.8),.34,-.2),(795,r("creak3",1.2,50,3000,vel=.5),.24,.1)]
X+=agua(864,1000,.26)+pas((866,875,884,893),.24)+catraca(900,944,8,.28)+[(940,r("impactMetal_heavy_003",None,80,5000),.24,0)]
X+=[(960,r("whoosh-5",None,60,2500,vel=.5),.26,0),(988,r("creak2",1.2,50,2500,vel=.5),.22,0)]+agua(1000,1112,.13)+casco(1040,1170,.22)
X+=[(q,r("clang-3",.16,900,None,vel=1.6,fo=.1),.12,pn(i)) for i,q in enumerate(range(1055,1112,9))]+[(q,r("spray-1",.18,1500,None,vel=1.5,fo=.08),.12,pn(i)) for i,q in enumerate(range(1056,1112,13))]+[(1070,r("hiss-2",3.0,200,4000,vel=.7,fi=.8,fo=.6),.26,0)]
X+=agua(1112,1166,.14)+[(q,r("whoosh-1",.22,200,1500,vel=.7),.10,pn(i)) for i,q in enumerate((1120,1133,1147,1159))]
X+=[(q,r("steam_whistle-1",.5,300,3000,vel=.75,fi=.05,fo=.12),.10,.2) for q in (1167,1187,1207,1227,1247)]+casco(1166,1258,.26)+[(1168,r("impactMetal_heavy_000",None,60,4000),.20,0)]+catraca(1214,1256,7,.24)+[(1220,r("hiss-4",1.2,100,4000,vel=.6,fo=.5),.22,0),(1232,r("creak3",1.0,50,2500,vel=.55),.22,0)]
X+=mar(1258,1406,.26)+[(1262,r("whoosh-4",1.2,50,None,vel=.55),.46,0),(1264,r("spray-1",1.4,100,6000,vel=.6,fo=.8),.34,.1),(1290,r("impactPlate_heavy_002",None,35,2000,vel=.5),.40,0),(1292,r("spray-1",1.0,150,6000,vel=.7,fo=.6),.24,-.2)]
X+=vento(1314,1406,.12)+[(1336,r("wind-3",2.6,45,700,vel=.8,fi=1.2,fo=.4),.46,-.1),(1366,r("whoosh-3",1.2,60,None,vel=.5),.30,.2)]
X+=mar(1406,1462,.26)+[(1396,r("whoosh-2",.9,300,None,vel=1.3,fi=.4),.16,0)]
for q,g,p in ((1412,.34,-.2),(1423,.32,.1),(1434,.34,.2)): X+=bum(q,g,p)+[(q+1,r("spray-1",1.1,120,6000,vel=.6,fo=.7),.26,p)]
X+=casco(1462,1506,.22)+[(1463,r("impactPlate_heavy_000",None,40,2500,vel=.6),.40,0),(1466,r("frying_sizzle-1",.7,1200,None,fo=.3),.14,-.2)]+[(q,r("lever-1",None,120,None),.24,0) for q in (1467,1478,1489)]+[(1492,r("impactMetal_heavy_001",None,60,3000,vel=.7),.18,0)]
X+=mar(1506,1624,.22)+vento(1506,1624,.08)+pas((1508,1516,1524,1532,1540),.22)+[(1558,r("impactWood_heavy_001",None,60,1500,vel=.7),.26,.1),(1559,r("spray-1",.4,200,4000,fo=.2),.14,.1)]
X+=[(1568,r("creak3",1.6,45,2200,vel=.42),.26,-.2),(1574,r("hiss-2",1.8,80,2500,vel=.5,fo=.8),.20,-.2),(1600,r("creak2",1.2,45,1800,vel=.45),.20,-.2)]+bolha((1594,1606,1616),.10)
X+=mar(1624,1750,.16)+vento(1624,1750,.06)+mar(1750,1834,.16)+[(1762,r("creak3",1.6,45,1500,vel=.4),.14,0)]+casco(1834,1966,.16)+bolha((1842,1862,1884),.06)
X+=[(1904,r("creak1",.5,300,None),.10,.1),(1914,r("metalClick"),.12,.1),(1926,r("impactWood_light_001"),.18,.1)]+pas((1932,1941,1949),.14)
X+=casco(270,290,.18)+[(284,r("whoosh-1",.35,120,2500,vel=.6),.18,.1)]+mar(402,420,.20)
X=[(int(alonga(q)),s,g,p) for q,s,g,p in X if alonga(q)<N]
env=([0,700,712,766,772,1050,1170,1258,1300,1404,1410,1462,1510,1620,1650,1750,1834,1900,1966],[1,1,.35,.2,1,1,1,1,1,.8,.5,.6,.9,.9,.8,.8,.9,1,1])
env=([int(alonga(q)) for q in env[0]],env[1])
if __name__=="__main__": previa("descarga",N,X,"mina",gm=.09,gf=.48,env=env) if "previa" in sys.argv else fecha("descarga",X,"mina",env,gm=-22,gf=.48)
