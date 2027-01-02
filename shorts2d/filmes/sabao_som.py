import natal_som as S; from natal_som import *
import os
from oriente_som import *
from corda_som import range_, estalo, ding, catraca, suspiro, t
from mina_som import graos_s, clique, eco, rodinha
from trem_som import vento_s, gotas, boing, serra_s
from inflaveis_som import pop
from navio_som import motor_s, buzina
S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
TAU=6.2832
def brilho_s(b=84): return arpejo((b,b+4,b+7,b+12,b+16),.05)
def porta_s(): return norm(np.concatenate([range_(.35,95)*.5,impacto_s(.7)]))
def raspa(d=.22): x=T(d); return fade(norm(filt(R(len(x)),1400,7200)*(.35+.65*np.abs(np.sin(TAU*24*x)))*np.sin(np.pi*x/d)**.7),.01,.05) # faca na madeira
def pano_s(d=.3): x=T(d); return fade(norm(filt(R(len(x)),500,4200)*np.sin(np.pi*x/d)**1.5),.02,.1)
def assobio(notas,d=.16): # melodia cantarolada da fuga
    o=[]
    for m in notas: x=T(d); f=440*2**((m-69)/12)*(1+.012*np.sin(TAU*6*x)); o.append(fade(np.sin(TAU*np.cumsum(f)/SR)*np.minimum(1,x*40)*np.exp(-x*2),.01,.04))
    return norm(np.concatenate(o))
def sirene(d=1.4): x=T(d); f=720+260*np.sin(TAU*1.6*x); p=TAU*np.cumsum(f)/SR; return fade(norm(np.sin(p)+.35*np.sin(2*p)),.05,.25)
def obturador(): return norm(np.concatenate([clique(),np.zeros(int(.03*SR)),clique()*.7]))
P=[92,152,182,270,372,455,565,662,768,828,918,962,1010,1080,1118,1158,1194,1242,1296,1340,1410,1470,1524,1582,1610,1638,1678,1724,1786]
TP={92:"varre_papel",270:"tunel",372:"varre_papel",662:"tunel",768:"dourado",918:"tunel",1080:"varre_papel",1158:"dourado",1194:"varre_papel",1410:"varre_papel",1524:"tunel",1786:"dourado"}
C=[t(q,TP.get(q,"papel"),.17 if q in TP else .14) for q in P]
X=[(0,bolhas(1.6),.10,0),(1,brilho_s(88),.09,.2),(8,vento_s(.6),.12,0),(30,metal(.3,1700),.07,-.1),(36,range_(.3,240)[:int(.3*SR)],.05,.2),(62,pop(),.28,0),(63,gotas(.7),.10,0),*[(66+i*6,pop(),.09,(-.4,.3,-.1,.4)[i]) for i in range(4)],
 (94,bolhas(1.8),.13,0),(100,gotas(1.2),.10,0),(114,vento_s(.7),.13,0),(118,arpejo((67,71,74,79,83),.06),.11,0),*[(120+i*4,pop(),.10,(-.3,.3)[i%2]) for i in range(5)],(140,brilho_s(90),.10,.2),(154,bipe(520,.12),.06,0),(160,bipe(660,.16),.06,0),(184,vento_s(1.4),.10,0),(222,suspiro(.7),.08,0),(224,boing(),.08,0),
 (272,vento_s(1.6),.14,0),*[(274+i*3,catraca(2,26)[:int(.12*SR)],.10,(-.2,.2)[i%2]) for i in range(10)],(306,impacto_s(.5),.22,0),(306,ding(1046,1),.12,0),(280,motor_s(2.8,4,5),.06,.2),(338,impacto_s(.4),.18,0),(342,arpejo((60,64,67,72),.07),.08,0),
 (374,porta_s(),.10,0),*[(q,obturador(),.22,p) for q,p in ((388,-.3),(406,.3),(422,0))],(380,folhas(1.4),.06,0),(442,impacto_s(.5),.32,0),(442,madeira(.6),.2,0),(442,eco(metal(.7,420),.12,.35,3),.14,0),(470,risada(.9),.06,-.2),(500,suspiro(.3),.05,0),(529,impacto_s(.5),.26,0),(529,vivas(.9),.07,0),
 (570,range_(.4,110),.08,-.2),(594,madeira(.6),.18,0),(598,vento_s(.6),.10,0),(611,brilho_s(84),.11,.1),(628,ding(2093,.8),.06,.2),
 *[(664+i*7,raspa(.2),.20,(-.15,.15)[i%2]) for i in range(9)],*[(667+i*14,graos_s(.3),.08,.2) for i in range(4)],(726,metal(.3,700),.10,.3),*[(730+i*8,pano_s(.24),.18,(-.1,.15)[i%2]) for i in range(5)],(752,ding(1760,.6),.07,0),
 (770,impacto_s(.6),.20,0),(772,eco(metal(.8,980),.12,.35,3),.14,0),(774,brilho_s(82),.11,0),(799,ding(2349,.7),.08,.2),(830,range_(.4,80),.06,-.2),(854,vento_s(.35),.16,0),(857,metal(.4,1300),.14,0),(858,boing(),.09,.3),(862,catraca(6,18),.05,.3),(870,batida(62,.6),.12,0),(884,batida(62,.6),.12,0),(899,impacto_s(.4),.20,-.2),
 (920,metal(.35,1900),.12,.2),(924,catraca(5,24),.20,0),(934,clique(),.16,0),*[(941+i*3,clique(),.18,(-.2,.2)[i%2]) for i in range(5)],(944,rodinha(.5),.12,0),(952,impacto_s(.45),.24,0),(953,metal(.6,620),.16,0),(963,porta_s(),.18,0),(964,impacto_s(.6),.28,0),(972,eco(metal(.7,520),.1,.3,3),.14,-.2),(980,risada(1.0),.09,.3),*[(968+i*7,metal(.2,800+i*40),.06,-.3) for i in range(5)],
 (1012,metal(.4,560),.16,-.2),(1018,vento_s(.4),.12,0),(1026,clique(),.24,-.2),(1030,clique(),.24,.2),(1031,impacto_s(.4),.18,0),(1054,ding(1568,.6),.08,0),*[(1081+i*5,impacto_s(.16),.15,-.3+i*.07) for i in range(8)],(1098,range_(.2,130),.05,0),(1122,boing(),.09,0),(1130,suspiro(.4),.05,.3),
 (1159,vento_s(.6),.12,0),(1162,brilho_s(84),.13,0),(1168,impacto_s(.5),.24,0),(1172,ding(1980,.9),.10,.2),(1194,motor_s(1.7,4,10,1),.22,0),(1196,range_(.5,420),.10,0),(1204,buzina(.6),.10,.1),(1212,boing(),.05,-.4),*[(1200+i*6,impacto_s(.14),.08,-.4) for i in range(6)],
 (1242,motor_s(1.9,8,8),.10,0),(1246,assobio((76,79,81,79,76,72,74,76,74,72)),.10,-.1),(1296,motor_s(3.8,8,9),.09,0),(1312,ding(620,.7),.14,0),(1318,ding(620,.7),.12,0),(1296,vento_s(1.4),.06,0),(1386,impacto_s(.5),.20,0),(1386,eco(ding(440,1),.16,.4,3),.12,0),(1392,vento_s(.7),.10,.2),
 (1412,vento_s(.45),.14,0),(1428,impacto_s(.8),.42,0),(1428,madeira(.6),.32,0),(1432,impacto_s(.4),.22,0),(1434,sirene(.9),.045,0),(1472,suspiro(.6),.06,0),*[(1484+i*5,bipe(420+i*110,.15),.07,(-.2,0,.2)[i]) for i in range(3)],
 (1526,vento_s(1.4),.13,0),*[(1526+i*3,catraca(2,26)[:int(.12*SR)],.10,(-.2,.2)[i%2]) for i in range(12)],(1564,impacto_s(.5),.24,0),(1564,ding(1318,1),.13,0),(1583,pop(),.24,0),(1583,impacto_s(.4),.18,0),(1611,pop(),.24,0),(1611,impacto_s(.4),.18,0),(1639,pop(),.24,0),(1640,motor_s(1.3,8,12),.18,0),(1642,range_(.4,460),.08,0),
 (1679,sirene(1.5),.09,-.2),(1688,impacto_s(.5),.30,0),(1688,madeira(.6),.2,0),(1692,metal(.4,2100),.14,-.1),(1697,metal(.4,2300),.12,-.1),(1728,bipe(420,.14),.05,0),(1734,bipe(360,.2),.05,0),(1750,vento_s(.5),.10,0),(1756,bolhas(1.6),.12,0),(1762,brilho_s(86),.12,0),(1788,gotas(1.0),.10,0),(1790,pop(),.2,0),(1796,arpejo((79,83,86,91,95),.07),.08,0),(1812,ding(2349,.7),.06,0)]
def mus(M,n): # 60 s de música: emenda com o próprio começo para fechar o laço
    a=int(.6*SR); k=n-(len(M)-a)
    if k>0: u=np.linspace(0,1,a)[:,None]; M=np.concatenate([M[:-a],M[-a:]*np.cos(u*1.57)+M[:a]*np.sin(u*1.57),M[a:k+a]])
    return nivela(M[:n].copy())
if __name__=="__main__": monta("sabao",1824,C,X,mus,[[0,3,5.2,6,9,12.4,12.6,18.6,18.9,25.6,25.8,27.5,27.7,30.5,32,37.2,38.7,43,43.2,47,47.1,49,49.1,50.8,52.7,55.8,56,59.5,60.8],[1,1,0,0,1,1,0,1,-2,-1,1,1,-3,-2,1,1,2,2,-1,-1,1,1,-1,1,1,1,-1,1,1]],quadros=[0]+P+[1824])
