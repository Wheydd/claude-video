import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
t=lambda q,nome,g,d=16:(q-d/2,nome,g,0.0,d)
def range_(d,f=150): x=T(d); return fade(norm(filt(sum(np.sin(h*6.2832*np.cumsum(f*(1+.18*np.sin(6.2832*1.3*x)+.05*np.sin(6.2832*9*x)))/SR)/h for h in range(1,9))*(.5+.5*np.sin(6.2832*23*x)),200,2200)),.15,.2)
def estalo(): x=T(.3); return norm(filt(R(len(x)),600,6000)*np.exp(-x*45)+.7*np.sin(6.2832*(300-500*x)*x)*np.exp(-x*22))
def suspiro(d=.9): x=T(d); return fade(norm(sum(filt(R(len(x)),f*.9,f*1.1) for f in (600,1100,1900,2800))*np.sin(np.pi*x/d)**2),.05,.1)
def metal2(d,f): return metal(max(d,.25),f)
def catraca(n=9,v=13):
    o=np.zeros(int(SR*(n/v+.3)))
    for k in range(n): i=int(k/v*SR); b=metal2(.1,1900+(k%2)*220); o[i:i+len(b)]+=b
    return norm(o)
def ding(f=1320,d=1.3): x=T(d); return norm(sum(np.sin(6.2832*f*r*x)*np.exp(-x*(3+2*i))/(i+1) for i,r in enumerate((1,2.76,5.4))))
def chuva(d): x=T(d); return fade(norm(filt(R(len(x)),1200,9000)),.3,.4)
def cascos(d): return cavalo(d,1.6)
C=[t(48,"tunel",.22,12),t(110,"dourado",.2),t(207,"tunel",.22),t(289,"varre_papel",.24),t(346,"tunel",.22),t(421,"luar_papel",.2),t(491,"papel",.22),t(550,"ao_ceu",.24),t(618,"tunel",.2),t(704,"varre_papel",.24),t(740,"tunel",.2,10),t(990,"dourado",.2),t(1198,"mergulho",.2),t(1272,"tunel",.2),t(1358,"varre_papel",.24),t(1446,"tunel",.2)]
X=[(0,range_(1.6),.10,0),(0,risada(1.7),.06,0),(56,metal(1.1,1650),.24,-.1),(64,arpejo((84,88,91,96),.05),.07,.1),(110,cascos(3),.07,-.2),(110,risada(3.2),.04,0),(207,range_(2.6,120),.13,0),(212,catraca(26,10),.07,.2),(313,madeira(.7),.20,.2),(346,range_(1.6,95),.18,0),(354,estalo(),.18,-.2),(366,estalo(),.20,.2),(378,estalo(),.22,-.1),(394,canhao_s(1.1),.28,0),(396,estalo(),.4,0),(406,madeira(1),.40,0),(414,madeira(1.2),.44,.1),(430,metal(.5,900),.08,0),(452,metal(.6,760),.10,0),(478,metal(.6,900),.09,0),(550,risada(2.4),.08,0),(618,range_(2.6,140),.10,0),(618,catraca(28,10),.07,.1),(620,risada(2.6),.05,0),(726,metal(.8,1700),.16,.2),(764,impacto_s(.6),.36,0),(795,suspiro(),.26,0),(800,suspiro(.7),.12,.3),(848,madeira(.5),.05,-.3),(869,flecha(.42),.26,-.2),(873,estalo(),.46,.1),(874,impacto_s(.8),.36,0),(908,range_(.35,200),.12,0),(911,impacto_s(1),.56,0),(912,metal(.8,520),.34,0),(912,madeira(1),.30,0),(960,vivas(2.2),.22,0),(962,arpejo(),.08,0),(1022,ding(990,.6),.08,0),(1101,estalo(),.36,0),(1112,metal(.7,640),.36,0),(1113,impacto_s(.6),.40,0),(1160,ding(1760,.8),.10,.2),(1192,chuva(2.8),.08,0),(1234,impacto_s(.4),.26,0),(1235,treme(.5),.12,0),(1272,risada(2.6),.05,0),(1286,range_(2,170),.06,0),(1276,ding(1200),.10,.2),(1446,ding(1480),.12,0),(1468,ondas(1.4),.10,0),(1500,impacto_s(.5),.20,0),(1521,ding(1980,1),.13,.1),(1546,ondas(.6),.06,0)]
X+=[(1364+i*6,madeira(.5),.08,(i%3-1)*.3) for i in range(9)]+[(1364+i*6,ding(620+i*90,.4),.05,(i%3-1)*.3) for i in range(9)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("corda",1560,C,X,mus,[[0,3.5,3.9,11.4,11.8,14,14.4,18.3,18.7,24.6,25.4,26.3,26.7,28.8,29,31.9,32.4,33,33.4,42,42.6,48.2,48.8,52],[1,1,0,0,-3,-3,-1,-1,0,1,0,-1,-7,-9,-3,-3,1,1,-2,-2,0,1,-1,1]],quadros=[0,110,207,346,421,550,704,790,866,990,1092,1198,1272,1358,1446,1560])
