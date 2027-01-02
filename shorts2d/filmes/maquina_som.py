# som do filme da máquina de dinheiro: voz do Paulo + música própria (jazz anos 20) + efeitos feitos por código
import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import t, ding, range_, estalo, catraca
from remo_som import mus, vento_s, pulo_passo
from buda_som import bril, moedas, apito
def caixa_reg(): a=ding(2100,.9); b=norm(filt(R(int(SR*.12)),800,6000)*np.exp(-T(.12)*40)); o=np.zeros(int(SR*1.1)); o[:len(b)]+=b*.7; o[int(.09*SR):int(.09*SR)+len(a)]+=a; return norm(o)
def papel(d=.35): x=T(d); return fade(norm(filt(R(len(x)),1800,8000)*(.4+.6*np.sin(6.2832*19*x)**2)*np.sin(np.pi*x/d)),.01,.06)
def maquinario(d=2.4): x=T(d); return fade(norm(.6*norm(filt(R(len(x)),80,500))*(.5+.5*np.sin(6.2832*6*x)**8)+.5*norm(filt(R(len(x)),900,4000))*(np.sin(6.2832*9*x)>.93)+.35*np.sin(6.2832*74*x)),.08,.3)
def tique(n=8,v=4.): o=np.zeros(int(SR*(n/v+.2))); s=norm(filt(R(900),1800,7000)*np.exp(-np.arange(900)/90)); [o.__setitem__(slice(int(k/v*SR),int(k/v*SR)+900),s*(1 if k%2 else .7)) for k in range(n)]; return o
def passos(n,v): o=np.zeros(int(SR*(n/v+.5))); s=pulo_passo(); [o.__setitem__(slice(int(k/v*SR),int(k/v*SR)+len(s)),o[int(k/v*SR):int(k/v*SR)+len(s)]+s) for k in range(n)]; return norm(o)
def carimbada(): return norm(np.pad(batida(90,.3),(0,int(SR*.1)))+.6*np.pad(estalo(),(0,int(SR*.4)-len(estalo()))))
C=[t(q,"tunel",.13,9) for q in (83,276,436,506,640,750,806,961-0,1010,1101,1158,1205,1413,1481,1574)]+[t(163,"varre_papel",.14),t(396,"varre_papel",.13),t(322,"mergulho",.18),t(567,"varre_papel",.13),t(1261,"varre_papel",.13)]
X=[(2,moedas(1.4),.10,0),(14,caixa_reg(),.13,0),(88,ding(988,.6),.07,0),(90,passos(5,2.2),.09,-.2),(167,papel(.4),.16,-.2),(178,maquinario(2.8),.12,0),(192,interruptor(),.16,-.2),(203,catraca(9,11),.16,0),(230,ding(1568,.7),.14,.2),(233,papel(.3),.17,.2),(240,ding(1976,.8),.14,.2),(243,papel(.3),.17,.3),(299,caixa_reg(),.18,0),
 (322,maquinario(2.4),.20,0),(323,vento_s(.7),.16,0),(358,bril(1.6),.13,0),(360,arpejo((72,76,79,84,88),.05),.10,0),(442,ding(784,.6),.08,0),(440,tique(9,4.),.20,0),(455,gongo_s(1.8),.10,0),(508,passos(9,4.8),.15,-.1),(512,papel(.5),.10,-.2),(530,papel(.5),.10,.1),(541,vento_s(.6),.18,.3),
 (607,batida(80,.4),.16,0),(609,metal(.7,1500),.12,.2),(612,bril(1.0),.11,.1),(650,papel(.4),.14,0),(658,caixa_reg(),.17,0),(662,moedas(1.2),.10,0),(705,tique(5,5.),.18,.1),(729,impacto_s(.8),.30,0),(730,catraca(6,14),.14,.2),(738,batida(60,.5),.14,0),(752,passos(8,4.),.20,-.1),(756,batida(66,.5),.16,0),(820,papel(.4),.10,.2),(830,madeira(.7),.22,-.4),(836,impacto_s(.8),.32,-.1),(838,papel(.5),.14,.3),
 (858,tambor_s(1.0,3.),.20,0),(894,ding(880,.6),.08,.2),(938,ding(660,.4),.08,-.2),(944,ding(740,.4),.08,-.1),(967,papel(.5),.18,.3),(987,batida(80,.3),.14,0),(1016,batida(70,.4),.09,0),(1062,ding(1318,.7),.13,.2),(1066,caixa_reg(),.15,0),(1104,passos(6,3.2),.12,-.1),(1106,arpejo((72,76,79,84),.06),.08,0),(1160,caixa_reg(),.13,.2),(1172,caixa_reg(),.13,.3),(1186,caixa_reg(),.13,.2),
 (1212,apito(),.16,.3),(1222,apito(),.14,.3),(1236,impacto_s(.9),.36,0),(1236,metal(1.2,420),.26,0),(1241,metal(.5,1700),.12,0),(1266,papel(.4),.12,0),(1301,carimbada(),.40,0),(1348,batida(56,.6),.18,0),(1351,metal(.9,700),.10,0),(1419,ding(1046,.7),.08,0),(1447,arpejo((72,76,79,84,88),.05),.10,.1),(1458,carimbada(),.34,0),(1495,ding(988,.6),.09,-.2),(1539,ding(784,.6),.09,.2),(1580,ding(1318,.6),.09,0)]
if __name__=="__main__": monta("maquina",1632,C,X,mus,[[0,2.4,2.8,5.4,9.2,10.2,14.7,16.9,19,23.4,24.3,25,28.7,29.7,33.6,38.5,40.2,42,44.2,47,49.3,52.6,54.4],[1.5,1,1.5,0,1,1.5,0,.5,0,-2,-4,1.5,-3,0,.5,1,1.5,-2,0,1,-.5,.5,1.5]],gm=-12,quadros=[0,83,163,276,322,396,436,506,567,640,702,750,806,858,891,961,1010,1101,1158,1205,1261,1328,1413,1481,1574,1632])
