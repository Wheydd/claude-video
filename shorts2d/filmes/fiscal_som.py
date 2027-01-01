# som da prévia `fiscal` (sem voz, 0 crédito): trilha já paga BEM baixa + efeitos GRAVADOS (reais.py, CC0)
from reais import *
from dubla_som import previa, fecha
N=1304
pn=lambda i:(-1)**i*.15
moe=lambda q,g,v=1.3:[(q,r("metalClick",None,900,None,vel=v),g,.15),(q+2,r("handleCoins",.22,700,None,vel=1.3),g*.8,.15)]
rolo=lambda a,b,g:[(a,r("mechanical-ratchet-light",(b-a)/30,300,6000,vel=1.5,fo=.1),g,0)]
para=lambda qs,g:[(q,r("metalLatch",None,150,None,vel=.9),g,pn(i)) for i,q in enumerate(qs)]
chuva=lambda q,d,g:[(q,r("money-coins-pour",d,250,None,fo=.4),g,0)]
pas=lambda qs,g,m="carpet":[(q,r(f"footstep_{m}_00{i%4}",None,None,None),g,pn(i)) for i,q in enumerate(qs)]
vento=lambda q,g,d=.45,v=.9,p=0:[(q,r("whoosh-1",d,120,None,vel=v),g,p)]
X=vento(0,.30,.6)+[(20,r("whoosh-2",.25,400,None,vel=1.2),.10,-.2),(46,r("metalClick",None,800,None),.16,.2)]
for q in (70,79,88): X+=moe(q,.30)
X+=vento(92,.12,.3,1.2)+[(103,r("handleCoins2",.35,600,None),.16,0)]
for i in range(5): X+=moe(122+5*i,.28,1.35+.05*i)
X+=rolo(146,157,.20)+para((148,152,156),.36)+[(158,r("impactMetal_heavy_002",None,150,None),.24,0)]+chuva(159,2.0,.62)+[(188,r("money-coins-pour",1.0,500,None,fo=.8),.22,.2)]
X+=vento(204,.18,.5,.7)+[(222,r("handleCoins2",.4,500,None),.12,.3)]+vento(236,.22,.4,.8)+[(256,r("paper-1",.25),.12,-.1),(282,r("whoosh-2",.25,300,None),.12,0)]
X+=vento(302,.26,1.0,.6)+pas(range(306,356,11),.22)
X+=[(358,r("metalLatch"),.30,0),(361,r("creak2",.5,200,4000,vel=1.1),.20,0),(376,r("metalClick"),.20,.1),(384,r("metalClick",None,700,None,vel=1.3),.12,.1),(396,r("metalClick",None,900,None,vel=1.7),.18,.1)]
X+=vento(408,.16,.3)+[(417,r("impactMetal_heavy_001",None,120,6000),.34,0)]
X+=vento(434,.20,.6,.6)+[(467,r("lever-1",None,300,None,vel=1.4),.30,0),(470,r("impactMetal_heavy_003",None,60,400,vel=.6),.34,0),(492,r("creak2",.4,200,4000,vel=1.3),.14,0),(508,r("impactMetal_heavy_001",None,120,6000),.30,0)]
X+=[(512,r("lever-1",None,120,None),.28,.3)]+rolo(512,540,.16)+para((522,531,540),.28)+[(544,r("whoosh-3",.5,60,1500,vel=.6),.14,0)]
X+=chuva(568,2.1,.56)+[(596,r("handleCoins",.6,400,None),.20,0)]
X+=vento(630,.16,.4)+[(641,r("impactPlank_medium_001",None,200,None),.12,.1)]+vento(682,.16,.4,.8)+[(684,r("metalLatch",None,300,None),.18,.2)]
X+=vento(736,.34,.45,.8)+[(744,r("impactWood_heavy_001",None,45,900,vel=.6),.44,0)]
X+=[(q,r("metalClick",None,1200,None,vel=1.5+.1*(i%3)),.10,pn(i)) for i,q in enumerate((770,774,779,783,790,795,841,846,851,856,861,866))]
X+=[(806,r("creak3",.25,200,4000,vel=1.3),.16,.1),(826,r("impactPlate_heavy_001",None,200,None),.34,.2)]+chuva(822,1.0,.46)+vento(834,.16,.5,.7)
X+=[(876,r("handleCoins2",.9,80,1200,vel=.6),.18,-.2)]+vento(892,.16,.9,.5)+[(892+7*i,r("metalLatch",None,300,None,vel=1.2+.06*i),.24,0) for i in range(1,6)]
X+=[(941,r("impactMetal_heavy_002",None,100,None),.32,0)]+vento(941,.30,.6,.7)+[(942,r("handleCoins",.5,400,None),.20,0)]
X+=[(980,r("paper-1",.3),.20,.1),(1000,r("paper-2",.3),.14,.1)]+[(1023,r("gate-2",.5,100,None,vel=1.2),.34,.1),(1030,r("impactMetal_heavy_000",None,50,None,vel=.9),.60,.1),(1032,r("clang-2",.8,100,None,fo=.4),.24,.1)]+pas((1033,1037),.16)
X+=[(1050,r("whoosh-4",1.0,50,None,vel=.9),.40,-.2),(1066,r("creak2",.5,500,6000,vel=2.1,fo=.3),.20,0)]
X+=[(1094,r("whoosh-1",.3,120,None),.18,.2),(1112,r("metalClick"),.12,0)]+pas((1093,1099,1105),.20)+[(1118,r("paper-2",.3),.16,.2)]
X+=[(1140,r("gate-3",.7,60,None),.44,0),(1142,r("impactMetal_heavy_003",None,45,2500,vel=.7),.44,0)]+[(1145+5*i,r("pencil-1",.13,800,None,vel=1.3),.20,-.2) for i in range(6)]
X+=vento(1188,.16,.5,.7)+pas((1190,1196,1202),.20,"wood")+[(1203,r("whoosh-2",.25,200,None),.18,.1)]
X+=[(1246,r("lever-1",None,120,None),.28,.3)]+rolo(1246,1276,.16)+para((1260,1268,1276),.28)+vento(1288,.20,.5,.7)
X=[(q,s,g,p) for q,s,g,p in X if q<N]
env=([0,150,190,240,430,470,510,568,630,730,742,804,876,934,976,1018,1034,1056,1090,1138,1150,1190,1242,1303],[1,1,.6,.8,.9,.5,.8,1,.7,.5,1,.8,.9,1,.6,.5,.5,1,.9,.6,.5,.6,.8,1])
if __name__=="__main__": previa("fiscal",N,X,"mina",gm=.09,gf=.48,env=env) if "previa" in sys.argv else fecha("fiscal",X,"mina",env,gm=-22,gf=.48)
