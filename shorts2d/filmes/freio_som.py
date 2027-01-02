# som do filme `freio` (voz do Paulo): trilha já paga (`pepita`) BEM baixa + efeitos GRAVADOS de verdade (reais.py, CC0; 0 crédito), discretos
from reais import *
from dubla_som import fecha
N=1790; pn=lambda i:(-1)**i*.12
CH=[r(f"hiss-{k}",.30,130,2600,cai=13,fo=.12) for k in (1,2,3,4)]; ME=[r(f"impactPlate_heavy_00{k}",.22,70,1300,cai=16) for k in (0,1,2)]
chufs=lambda a,b,g,p=7:[(q,CH[i%4],g*(1 if i%4==0 else .6),pn(i)) for i,q in enumerate(range(a,b,p))]
rodas=lambda a,b,g,p=16:[y for i,q in enumerate(range(a,b,p)) for y in ((q,ME[i%3],g,-.15),(q+4,ME[(i+1)%3],g*.7,.15))]
vento=lambda a,b,g,n="wind-4":[(a,r(n,(b-a)/30*1.05+.4,None,None,fi=.25,fo=.5),g,0)]
gira=lambda L,g=.20:[y for i,q in enumerate(L) for y in ((q,r("mechanical-ratchet-heavy",None,120,6000,vel=.92+.05*(i%3)),g,0),(q+1,r(("creak1","creak2")[i%2],None,150,4200,vel=.8),g*.35,.1))]
passos=lambda a,b,p,g,t="wood":[(q,r(f"footstep_{t}_00{i%4}"),g*(1 if i%2 else .85),pn(i)) for i,q in enumerate(range(a,b,p))]
cai=lambda q,g,neve=0:[(q,r("impactWood_heavy_000",None,60,5000),g,0),(q,r("impactPlank_medium_001",None,60,4000),g*.5,0)]+([(q,r("footstep_snow_002"),g*.7,0)] if neve else [])
pulo=lambda q,g:[(q,r("whoosh-5",None,None,None,vel=.55),g,0)]
X=vento(0,515,.10)+rodas(0,515,.07)+[(0,r("hiss-2",.8,200,7000),.10,0)]+gira((0,15,30,45,60,71,84,96))+chufs(102,325,.16)+[(184,r("steam_whistle-1",1.5,200,7000,fo=.5),.26,0)]
X+=[(216,r("impactMetal_heavy_001",None,None,3500),.10,0),(222,r("impactMetal_heavy_003",None,None,3500),.09,0)]+cai(231,.22)+passos(236,246,6,.14)+gira((250,266,282,298,313),.24)
X+=[(329,r("gate-4",1.4,500,5500,ini=.3,fi=.08,fo=.5),.10,0),(329,r("frying_sizzle-1",1.4,1500,12000,ini=2,fo=.5),.10,0),(331,r("impactPlate_heavy_000",None,None,3000),.20,0)]
X+=pulo(385,.14)+cai(403,.26)+passos(372,386,6,.20)+passos(406,418,6,.18)+gira((418,432,446,460),.22)+pulo(482,.14)+cai(496,.26)+passos(500,515,7,.18)
X+=vento(552,925,.20,"wind-1")+[(552,r("wind-3",1.5,fo=.5),.10,0)]+rodas(550,800,.08,11)+[(587,r("footstep_snow_000",None,vel=.7),.22,0),(596,r("footstep_snow_003",None,vel=.8),.16,.1),(604,r("footstep_snow_001",None,vel=.7),.22,0),(616,r("steam_whistle-2",1.6,200,3200,fo=.7),.07,.25)]+chufs(615,665,.18,5)
X+=pulo(665,.16)+cai(680,.24,1)+pulo(697,.16)+cai(712,.24,1)+gira((681,689,713,721),.24)
X+=[(735,r("gate-2",1.3,60,3000,fi=.2),.14,0),(752,r("chain-1",1.0),.14,0),(764,r("creak3",None,vel=.6),.12,0),(778,r("clang-1",1.7,60,None,fo=.6),.62,0),(778,r("impactMetal_heavy_001",vel=.7),.40,0),(780,r("chain-1",1.6,vel=.9),.18,.2),(779,r("frying_sizzle-1",.8,2000,12000,ini=5,fo=.4),.08,0)]
X+=chufs(800,850,.10,6)+[(885,r("steam_whistle-2",1.8,200,2200,fo=.8),.045,.5)]
X+=[(927,r("pencil-1",.6),.10,-.2),(951,r("creak2",None,vel=.75),.16,.1),(966,r("impactWood_heavy_001"),.18,.1),(987,r("wrench-1",1.0,100,5000,fi=.05,fo=.3),.07,-.2),(1007,r("gate-4",.8,500,5000,ini=.3,fi=.05,fo=.3),.06,-.2)]
X+=[(1040,r("creak1",None,vel=.9),.10,.3),(1050,r("hiss-3",1.8,300,8000,fi=.1,fo=.6),.13,.1),(1064,r("metalLatch"),.16,0),(1092,r("mechanical-ratchet-light",None,None,5000),.10,-.2)]
X+=vento(1130,1300,.09)+rodas(1130,1276,.07)+[(1150,r("hiss-1",1.6,400,6000,fi=.3,fo=.6),.05,0),(1208,r("creak3",None,vel=.55),.12,0),(1226,r("whoosh-4",1.0,120,None),.26,0),(1226,r("hiss-2",1.7,250,11000,fo=.7),.28,.15)]
X+=[(1274+i*3,r(f"impactPlate_heavy_00{i%3}",None,60,3500),.24-.03*i,-.3+.12*i) for i in range(6)]+[(1275,r("gate-4",1.5,450,5500,ini=.3,fi=.06,fo=.6),.13,0),(1275,r("frying_sizzle-2",1.4,1500,12000,ini=2,fo=.5),.11,0),(1313,r("impactPlate_heavy_002",None,40,1800,vel=.7),.24,0),(1314,r("hiss-4",.9,250,6000),.10,0)]
X+=passos(1350,1390,6,.22)+[(1392,r("paper-1"),.20,-.2),(1396,r("paper-2"),.14,-.2)]+[(1458+i*4,r(f"impactWood_light_00{i%4}",None,300,None,vel=1.25+.06*(i%3)),.13,.1) for i in range(8)]
X+=[(1534,r("money-coins-pour",1.2),.13,.2),(1546,r("handleCoins2"),.10,.2)]+vento(1630,1790,.10)+rodas(1630,1790,.07)+gira((1630,1642,1654,1666,1678,1690),.18)
X+=[(1722,r("steam_whistle-1",1.4,200,5000,fo=.6),.15,.2),(1756,r("footstep_wood_002"),.16,0),(1758,r("mechanical-ratchet-heavy",None,120,6000),.20,0),(1773,r("mechanical-ratchet-heavy",None,120,6000),.20,0),(1774,r("hiss-2",.9,200,7000),.13,0)]
env=([0,725,735,776,780,796,850,866,925,1205,1226,1270,1590,1596,1612,1630,1790],[1,1,.55,.55,1.1,.8,.8,.55,1,1,.6,1,1,.35,.35,1,1])
if __name__=="__main__": fecha("freio",X,"pepita",env,gm=-22,gf=.48)
