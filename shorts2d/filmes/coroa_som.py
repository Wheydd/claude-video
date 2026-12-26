import natal_som as S; from natal_som import *
import os
from oriente_som import *
from corda_som import range_, estalo, ding, catraca, suspiro, t
from mina_som import graos_s, pedras_s, clique, eco, rodinha, tiro
from trem_som import vento_s, gotas, boing, serra_s
from navio_som import mar_s
from inflaveis_som import pop
S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
TAU=6.2832
def brilho_s(b=84): return arpejo((b,b+4,b+7,b+12,b+16),.05)
def porta_s(): return norm(np.concatenate([range_(.35,95)*.5,impacto_s(.7)])) # range e bate
def pano_s(d=.5): x=T(d); return fade(norm(filt(R(len(x)),500,4200)*np.sin(np.pi*x/d)**1.5),.02,.1)
def fanfarra(d=1.3): # metais curtos do salão: acorde com ataque de sopro
    o=np.zeros(int(SR*(d+.3)))
    for k,(i,n,m) in enumerate(((0,.16,67),(.18,.16,67),(.36,d-.4,72))):
        q=T(n); f=440*2**((m-69)/12); b=sum(np.sin(TAU*f*h*r*q)/h**1.1 for h in range(1,7) for r in (1,1.26,1.498))*np.minimum(1,q*30)*np.exp(-q*1.2); j=int(i*SR); b=fade(b,.02,.1); o[j:j+len(b)]+=b
    return norm(o)
C=[t(56,"dourado",.16),t(102,"varre_papel",.18),t(188,"tunel",.18),t(284,"papel",.16),t(341,"varre_papel",.18),t(392,"papel",.14),t(460,"varre_papel",.18),t(514,"papel",.16),t(571,"papel",.16),t(624,"luar_papel",.2),t(712,"papel",.14),t(745,"tunel",.18),t(812,"papel",.16),t(872,"varre_papel",.18),t(922,"papel",.16),t(982,"dourado",.18),t(1084,"varre_papel",.18),t(1122,"papel",.16),t(1160,"papel",.14),t(1202,"varre_papel",.18),t(1236,"papel",.14),t(1272,"tunel",.16),t(1346,"dourado",.18),t(1420,"papel",.16),t(1484,"varre_papel",.18),t(1530,"dourado",.18),t(1586,"papel",.16),t(1650,"papel",.16)]
X=[(0,ding(2093,1.1),.12,0),(1,brilho_s(88),.09,0),(6,vento_s(.5),.14,0),(24,metal(.5,1500),.10,0),(36,metal(.4,1900),.09,0),(38,ding(1760,.7),.07,0),(56,vivas(1.4),.12,0),(56,fanfarra(1.2),.10,0),(62,graos_s(1.2),.16,0),(102,mar_s(2.9,.7),.07,0),(104,vento_s(1.4),.12,0),(106,impacto_s(.4),.12,0),(124,gaivota_s(),.04,.4),
 (188,fogo(3.2),.05,0),(192,brilho_s(84),.08,0),(222,vento_s(.6),.10,0),*[(230+i*9,pano_s(.25),.10,.3) for i in range(6)],(262,ding(1500,.6),.06,-.1),(284,range_(.5,95),.20,-.3),(286,madeira(.5),.12,-.3),*[(292+i*6,impacto_s(.16),.08,-.2+.05*i) for i in range(6)],(318,suspiro(.5),.06,0),(343,boing(),.10,0),(347,bipe(300,.16),.07,0),(356,range_(.5,60),.10,0),(368,boing(),.08,.1),
 (396,gotas(.8),.12,-.1),(410,clique(),.06,.1),(422,arpejo((72,76,79,84),.07),.09,0),(426,risada(1.1),.07,0),(430,ding(1980,.5),.09,-.1),(434,ding(2200,.5),.08,.1),(470,pano_s(.5),.20,0),(472,pop(),.16,-.1),(483,impacto_s(.45),.30,0),(483,madeira(.5),.22,0),(522,pano_s(.5),.20,0),(526,graos_s(1.3),.13,.2),(535,impacto_s(.45),.30,0),(535,madeira(.5),.22,0),(574,arpejo((76,79,83,88),.06),.07,0),*[(576+i*8,filt(R(int(.14*SR)),900,4800)*np.exp(-T(.14)*18),.12,(-.1,.1)[i%2]) for i in range(6)],(600,suspiro(.5),.06,0),
 (624,vento_s(1.8),.09,0),*[(628+i*8,impacto_s(.18),.13,(-.2,.2)[i%2]) for i in range(10)],(666,ding(700,.5),.09,0),(700,batida(60,.6),.16,0),(714,range_(.35,90),.16,-.1),(722,impacto_s(.8),.40,0),(722,madeira(.7),.30,0),(724,metal(.6,420),.12,.1),(726,batida(55,.7),.12,0),(752,pano_s(.7),.20,0),(757,vento_s(.5),.12,0),(763,pano_s(.5),.24,0),*[(770+i*8,pano_s(.25),.12,(-.2,.2)[i%2]) for i in range(5)],(788,risada(.6),.05,.2),
 *[(814+i*8,metal(.25,900+i*60),.10,0) for i in range(6)],(826,bipe(260,.25),.07,0),(850,suspiro(.6),.09,0),(886,vento_s(.35),.18,.2),(894,eco(metal(.7,520),.1,.3,3),.34,0),(894,impacto_s(.6),.36,0),(896,graos_s(.7),.14,0),(907,vento_s(.35),.18,.2),(912,eco(metal(.8,430),.1,.3,3),.36,0),(912,impacto_s(.7),.38,0),(914,graos_s(.8),.16,0),(922,serra_s(4,11)[:int(1.6*SR)],.18,.1),(970,estalo(),.26,0),(970,eco(metal(.6,1200),.12,.35,3),.22,0),(972,madeira(.5),.14,0),
 (984,brilho_s(86),.09,0),(988,ding(1600,.7),.07,0),(1008,pano_s(.7),.14,0),(1030,pop(),.30,0),(1030,boing(),.12,0),*[(1044+i*9,boing()[:int(.3*SR)],.07,(-.2,.2)[i%2]) for i in range(4)],*[(1044+i*9,impacto_s(.18),.11,(-.2,.2)[i%2]) for i in range(4)],
 *[(1084+i*9,metal(.7,620),.13,.3) for i in range(5)],(1086,vivas(1.0),.08,0),*[(1122+i*4,impacto_s(.16),.13,-.3+i*.06) for i in range(10)],(1124,vivas(1.0),.07,-.2),(1146,tiro(),.34,-.3),(1171,eco(metal(.7,1150),.14,.35,3),.30,-.1),(1171,impacto_s(.35),.16,0),(1181,metal(.6,1300),.20,0),(1188,metal(.5,1420),.14,.1),(1193,rodinha(.5),.10,.1),(1173,graos_s(.9),.12,0),(1204,impacto_s(.4),.20,0),(1206,metal(.4,800),.14,-.3),(1211,metal(.4,860),.14,.3),(1208,vivas(.7),.07,0),
 (1238,rodinha(.4),.14,.2),(1245,eco(metal(.9,300),.16,.42,4),.36,0),(1245,impacto_s(.6),.28,0),(1254,clique(),.14,.1),(1274,eco(gotas(1.0),.3,.4,3),.05,.3),(1302,ding(980,.6),.08,0),(1304,batida(70,.6),.12,0),(1346,fanfarra(1.5),.12,0),(1420,brilho_s(80),.05,0),(1428,pano_s(.4),.10,0),(1440,ding(2093,.9),.06,.2),(1462,ding(2349,.9),.05,-.2),(1484,risada(1.2),.09,0),(1490,impacto_s(.5),.30,0),(1490,madeira(.5),.22,0),(1494,vivas(1.2),.11,0),(1494,fanfarra(1.1),.08,0),(1532,folhas(1.4),.06,.2),(1538,arpejo((72,76,79,84,88,91),.06),.09,0),(1540,vivas(.7),.05,0),
 (1588,bipe(420,.14),.07,-.2),(1593,bipe(520,.14),.07,0),(1598,bipe(640,.2),.07,.2),(1608,suspiro(.7),.07,0),(1650,risada(1.3),.07,-.2),(1678,ding(2349,.9),.12,.2),(1698,vento_s(.9),.14,0),(1712,arpejo((84,88,91,96),.07),.07,0)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("coroa",1728,C,X,mus,[[0,1.8,3.3,6,6.3,11.2,13,15.2,17,20.6,20.9,23.7,24.8,26.8,29,32.6,32.9,36,37.3,40,41,42.3,44.7,47.1,49.2,50.9,52.7,54.8,57.1,57.6],[1,1,0,0,-1,-1,0,1,-1,1,1,-2,0,0,-1,-1,1,1,1,1,-2,-2,0,0,0,1,1,-1,0,1]],quadros=[0,56,102,188,284,341,392,460,514,571,624,712,745,812,872,922,982,1084,1122,1160,1202,1236,1272,1346,1420,1484,1530,1586,1650,1728])
