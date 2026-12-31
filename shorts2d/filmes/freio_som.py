# som do filme `freio`: trilha já paga (`pepita`) + efeitos feitos por código (0 crédito)
from clipe_som import *
from dubla_som import fecha, previa
from guardachuva_som import moedas, P, bate
from cela_som import tang, arrasta, raspa
N=1790
def chuf(d=.22,a=1): x=T(d); return fade(norm(filt(R(len(x)),180,2600)*np.exp(-x*16)),.008,.06)
def apito(d=1.3): x=T(d); v=1+.006*np.sin(6.2832*5.5*x); ph=6.2832*np.cumsum(v)/SR; return fade(norm(sum(np.sin(ph*f) for f in (466,587,698,932))+.7*norm(filt(R(len(x)),1500,6000))),.07,.35)
def tec(): return norm(sum(g*np.sin(6.2832*f*T(.09))*np.exp(-T(.09)*60) for f,g in ((1900,1),(3100,.6),(820,.8))))
def catr(n=4): x=T(.055*n+.09); y=np.zeros(len(x)); q=tec(); [y.__setitem__(slice(i,i+len(q)),y[i:i+len(q)]+q[:len(y)-i]) for i in (int(.055*k*SR) for k in range(n))]; return norm(y)
def chia(d): x=T(d); f=2300+180*np.sin(6.2832*7*x)-300*x/d; ph=6.2832*np.cumsum(f)/SR; return fade(norm(np.sin(ph)*.6+.4*np.sin(1.51*ph)+.5*norm(filt(R(len(x)),2500,8000))),.03,.2)
def sopro(d): x=T(d); return fade(norm(filt(R(len(x)),1400,9000)*(.75+.25*np.sin(6.2832*13*x))),.01,.3)
def rodas(a,b,g=.09,p=14): return [y for i,q in enumerate(range(a,b,p)) for y in ((q,bate_t(),g,-.1),(q+4,bate_t(),g*.8,.1))]
def bate_t(): x=T(.16); return norm(np.sin(6.2832*88*x)*np.exp(-x*26)+.35*norm(filt(R(len(x)),300,1800))*np.exp(-x*40))
def chufs(a,b,g=.09,p=7): return [(q,chuf(),g*(1 if i%4==0 else .65),(-1)**i*.12) for i,q in enumerate(range(a,b,p))]
vento=lambda a,b,g=.06:[(q,vento_s(min(2.2,(b-q)/30+.3)),g,(-1)**i*.2) for i,q in enumerate(range(a,b,50))]
gira=lambda L,g=.15:[y for q in L for y in ((q,catr(5),g,0),(q,range_(.25,170),g*.6,0))]
X=rodas(0,515)+vento(0,515,.05)+[(0,sopro(.4),.14,0)]+gira((0,15,30,45,60,71,84,96))+chufs(102,325,.12)+[(102,voo(.3),.10,0),(184,apito(.95),.30,0),(212,voo(.25),.09,0),(225,madeira(.5),.16,0),(236,madeira(.5),.14,0)]+gira((250,266,282,298,313),.18)
X+=[(331,impacto_s(.5),.28,0),(331,chia(1.2),.12,0),(345,ding(330,.6),.06,0),(385,voo(.4),.16,0),(403,impacto_s(.4),.24,0),(403,madeira(.5),.16,0)]+gira((418,432,446,460))+[(482,voo(.4),.18,0),(496,impacto_s(.4),.24,0),(496,madeira(.5),.16,0)]+P(372,386,6,.12)+P(404,418,6,.12)+P(498,515,7,.12)
X+=[(520,arpejo((67,71,74),.07),.08,0),(545,vento_s(1.2),.14,0)]+vento(552,925,.10)+rodas(550,800,.10,10)+[(556+i*3,tec(),.05,0) for i in range(8)]+[(587,arrasta(.6),.16,0),(588,voo(.4),.12,0),(604,arrasta(.3),.12,0),(616,apito(.9),.10,.2)]+chufs(615,665,.13,5)
X+=[(665,voo(.4),.18,0),(680,impacto_s(.3),.22,0),(697,voo(.4),.18,0),(712,impacto_s(.3),.22,0)]+gira((681,689,713,721),.18)+[(735,range_(.6,70),.22,0),(752,range_(.5,95),.22,0),(766,range_(.35,130),.24,0),(778,tang(620),.36,0),(778,impacto_s(1.1),.46,0),(780,chia(.4),.10,0)]
X+=[(800,ding(294,1),.10,0)]+chufs(800,850,.08,6)+[(858,clique(),.16,0),(863,ding(233,1.2),.14,0),(874,voo(.7),.14,0),(885,apito(1.1),.06,.5)]
X+=[(925,voo(.3),.08,0),(947,ding(1175,.6),.10,0),(951,arrasta(.5),.16,.1),(966,madeira(.5),.18,.1),(967,arpejo((72,76,79,84),.06),.14,0),(987,range_(.7,120),.10,-.2),(1007,chia(.6),.09,-.2),(1024,ding(262,.7),.08,0)]
X+=[(1040+i*8,range_(.2,180),.10,.3) for i in range(5)]+[(1050,sopro(1.4),.10,.1),(1056,range_(1.0,60),.14,0),(1084,ding(880,.7),.10,0),(1090,arpejo((67,72,76,79),.07),.12,0)]+[(1092+i*6,catr(2),.06,-.2) for i in range(6)]
X+=rodas(1130,1276,.10)+vento(1130,1300,.05)+[(1130,voo(.4),.10,0),(1150,sopro(1.6),.05,0),(1208,range_(.55,110),.18,0),(1226,impacto_s(.6),.34,0),(1226,sopro(1.3),.24,0),(1262,voo(.2),.08,0)]
X+=[(1274+i*2,impacto_s(.35),.26-.02*i,-.3+.1*i) for i in range(6)]+[(1275,chia(1.3),.17,0),(1313,impacto_s(.6),.26,0),(1318,arpejo((60,64,67,72),.07),.16,0)]+P(1350,1390,6,.16)
X+=[(1390,voo(.3),.09,0),(1392,arrasta(.35),.12,-.2),(1400,ding(1047,.6),.10,0),(1446,ding(440,.6),.05,0)]+[(1458+i*4,tec(),.12,.1) for i in range(8)]+[(1488,ding(233,1.0),.14,0)]+[(1496+i*7,voo(.15),.06,0) for i in range(4)]
X+=[(1534,moedas(1.2,22),.14,.2),(1577,voo(.25),.12,.2),(1595,ding(196,1.0),.13,0),(1611,clique(),.10,0)]+rodas(1630,1790,.10)+vento(1630,1790,.05)+gira((1630,1642,1654,1666,1678,1690),.14)+[(q,voo(.25),.10,0) for q in (1630,1654,1678)]
X+=[(1722,apito(.9),.20,.2),(1746,vento_s(.7),.08,0),(1756,madeira(.5),.12,0),(1758,catr(5),.15,0),(1773,catr(5),.15,0),(1774,sopro(.8),.16,0)]
env=([0,725,735,776,780,796,850,866,925,1205,1226,1270,1590,1596,1612,1630,1790],[1,1,.55,.55,1.1,.8,.8,.55,1,1,.6,1,1,.35,.35,1,1])
if __name__=="__main__": previa("freio",N,X,"pepita",env=env)
