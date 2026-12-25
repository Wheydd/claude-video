import natal_som as S; from natal_som import *
import os
from oriente_som import *
from corda_som import range_, estalo, ding, catraca, suspiro, t
from mina_som import graos_s, pedras_s, clique, eco, rodinha
from trem_som import vento_s, gotas, freio, boing
from navio_som import mar_s, motor_s, buzina
from inflaveis_som import pop
S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
TAU=6.2832
def agua_s(d,v0=1,v1=1): # muita água caindo: grave + espuma
    x=T(d); v=np.linspace(v0,v1,len(x)); return fade(norm((norm(filt(R(len(x)),60,500))+.7*norm(filt(R(len(x)),500,4200)))*(.8+.2*np.sin(TAU*.7*x)))*v,.08,.3)
def giro_s(d,v0=.8,v1=1.8): # redemoinho: água em volta, girando e acelerando
    x=T(d); ph=np.cumsum(np.linspace(v0,v1,len(x)))/SR; return fade(norm(norm(filt(R(len(x)),90,900))*(.55+.45*np.sin(TAU*ph))+.5*norm(filt(R(len(x)),700,3600))*(.5+.5*np.sin(TAU*ph+2))),.15,.35)
def ralo_s(d=1.0): # gorgolejo de ralo
    x=T(d); f=170+90*np.sin(TAU*7*x)+120*x; return fade(norm(np.sin(TAU*np.cumsum(f)/SR)*(np.sin(TAU*11*x)>-.2)+.5*filt(R(len(x)),200,1200)),.05,.2)
def broca_s(d): x=T(d); return fade(norm(filt(R(len(x)),200,3800)*(.6+.4*np.sin(TAU*24*x))+.7*filt(R(len(x)),50,240)+.2*np.sin(TAU*95*x)),.05,.05)
def sirene(d): x=T(d); f=640+230*np.sin(TAU*1.4*x-1.5); return fade(norm(np.sin(TAU*np.cumsum(f)/SR)+.3*np.sin(TAU*np.cumsum(2*f)/SR)),.03,.2)
C=[t(51,"tunel",.16),t(100,"papel",.16),t(184,"varre_papel",.18),t(250,"mergulho",.18),t(314,"tunel",.2),t(372,"papel",.18),t(428,"papel",.14),t(472,"varre_papel",.18),t(532,"papel",.16),t(602,"tunel",.2),t(642,"dourado",.18),t(706,"papel",.16),t(780,"varre_papel",.16),t(836,"dourado",.18),t(928,"tunel",.2),t(1024,"papel",.16),t(1096,"papel",.14),t(1162,"tunel",.2),t(1275,"papel",.16),t(1322,"varre_papel",.18),t(1362,"dourado",.18),t(1405,"papel",.16),t(1494,"mergulho",.18),t(1548,"papel",.16),t(1666,"tunel",.18)]
X=[(0,mar_s(1.0),.08,0),(0,graos_s(.5),.10,0),(8,catraca(5,16),.10,0),(11,pop(),.30,0),(11,estalo(),.16,0),(13,ralo_s(1.2),.24,0),(14,giro_s(1.4,1.2,2.6),.26,0),(12,gotas(.8),.14,.1),(51,giro_s(1.8,.9,1.2),.30,0),(100,mar_s(10.0,.8),.08,0),(104,gaivota_s(),.05,.4),(103,ding(1500,.6),.07,0),(130,motor_s(6.0,4,4),.06,.1),(184,risada(.9),.07,-.1),(206,vivas(.7),.05,.2),(250,gotas(1.0),.16,0),(250,bolhas(2.0),.12,.1),(262,ding(1760,.6),.09,.3),(256,catraca(6,14),.08,.3),
 (314,broca_s(1.05),.34,0),(316,pedras_s(.9),.14,.2),(345,eco(metal(.8,330),.12,.4,3),.36,0),(345,impacto_s(.6),.36,0),(347,range_(.7,80),.20,0),(372,treme(1.8),.16,0),(372,range_(1.7,70),.22,-.1),(396,metal(.6,380),.14,.2),(374,agua_s(1.9,.4,.8),.12,0),(400,suspiro(.6),.08,0),(428,vivas(1.2),.08,0),*[(430+i*4,impacto_s(.18),.13,-.3+.06*i) for i in range(10)],(432,range_(1.0,95),.14,.1),(472,motor_s(2.2,9,11),.22,.3),(472,agua_s(2.2,.8,.5),.20,-.3),(476,metal(.9,260),.16,-.3),(500,bolhas(1.2),.22,-.3),(524,ralo_s(.7),.18,-.3),
 (532,mar_s(2.4),.08,0),(536,bolhas(.9),.08,-.3),(538,bipe(420,.14),.07,-.2),(543,bipe(520,.14),.07,0),(548,bipe(640,.2),.07,.2),(602,vento_s(1.5),.24,0),(604,gotas(1.2),.12,0),(608,pedras_s(1.0),.12,.2),(642,eco(gotas(1.0),.3,.4,3),.07,.3),(646,arpejo((72,79,84,88,91,96),.08),.09,0),(650,rodinha(3.8),.10,.1),(690,eco(metal(.4,1300),.25,.35,3),.08,-.4),(720,arpejo((67,72,76,79),.09),.05,0),(745,vivas(1.0),.10,0),(749,ding(1980,.7),.08,0),
 (780,vento_s(.5),.12,0),(789,impacto_s(.7),.32,0),(789,agua_s(1.9,.7,1),.30,0),(784,pedras_s(.7),.14,.1),(850,pop(),.14,0),(850,gotas(.5),.22,0),(862,bolhas(2.0),.12,0),(870,graos_s(1.4),.08,.1),(898,arpejo((88,84,79,76),.06),.07,0),(900,ding(1400,.6),.08,0),(928,giro_s(3.5,.7,1.5),.36,0),(928,agua_s(3.4,.5,.9),.16,0),(950,treme(2.0),.08,0),(1024,giro_s(4.8,1.4,1.7),.32,0),*[(1026+int(i*4.2),pop(),.06,-.4+i*.08) for i in range(11)],(1030,metal(.8,240),.14,-.2),(1050,metal(.8,200),.14,.2),(1072,impacto_s(.5),.20,0),(1074,buzina(.9),.13,.2),(1106,madeira(.6),.18,-.2),(1116,range_(.7,100),.12,-.1),(1126,folhas(.7),.12,.1),(1140,pedras_s(.7),.12,0),
 (1162,agua_s(3.9,.5,1),.20,0),(1162,eco(gotas(1.0),.3,.4,3),.08,.2),(1188,suspiro(.4),.12,0),(1190,gotas(2.6),.12,0),(1239,clique(),.24,-.3),(1243,sirene(2.6),.17,-.2),(1275,sirene(1.5),.08,-.4),(1278,catraca(7,10),.10,.2),*[(1277+i*5,impacto_s(.18),.10,(-.3,.3)[i%2]) for i in range(8)],(1312,metal(.4,700),.14,0),(1322,motor_s(1.4,7,9),.22,0),(1322,catraca(12,11),.14,0),(1322,agua_s(1.4,.5,1),.24,0),(1364,ding(2093,1),.10,0),(1364,vivas(1.4),.15,0),(1366,arpejo((72,76,79,84,88,91,96),.06),.09,0),
 (1405,mar_s(3.0),.10,0),(1410,gaivota_s(),.05,.4),(1462,boing(),.14,0),(1462,vento_s(.6),.16,0),(1468,agua_s(.9,.4,1),.12,0),(1494,agua_s(2.0,1,.8),.32,-.1),(1548,mar_s(4.0),.10,0),(1560,bolhas(.7),.16,0),(1578,pop(),.30,0),(1579,agua_s(.9,1,.2),.24,0),(1579,impacto_s(.5),.20,0),*[(1596+i*6,pop(),.14,(-.3,.3,-.1,.4)[i%4]) for i in range(8)],*[(1597+i*6,agua_s(.4,.8,.1),.09,(-.3,.3,-.1,.4)[i%4]) for i in range(8)],(1666,mar_s(3.7),.08,0),(1670,vento_s(.7),.14,0),(1682,ding(1300,.6),.08,0),(1731,impacto_s(.35),.18,0),(1731,gotas(.5),.16,0),(1732,ding(1980,.8),.09,0),(1753,vento_s(.5),.14,0),(1763,impacto_s(.3),.18,0),(1766,graos_s(.35),.10,0)]
def mus(M,n): # a música tem 58 s e o filme 59,2: cruza 1 s com o começo dela mesma
    M=M.copy(); f=len(M)-1
    while f>0 and np.abs(M[f]).max()<.02: f-=1
    L=int(1.0*SR); fim=f-int(.25*SR)
    if fim<n:
        falta=n-fim+L; a=int(24*SR); u=np.linspace(0,1,L)[:,None]; b=M[a:a+falta].copy(); O=np.concatenate([M[:fim],np.zeros((falta-L,2))]); O[fim-L:fim]=M[fim-L:fim]*np.sqrt(1-u)+b[:L]*np.sqrt(u); O[fim:]=b[L:]; M=O
    return nivela(M[:n].copy())
if __name__=="__main__": monta("lago",1776,C,X,mus,[[0,1.6,3.3,3.8,6.2,6.6,10.4,11.4,12.6,13.8,17.5,17.9,19.9,20.3,25.9,26.1,28,30.1,31,34.2,38.7,39,41.4,41.6,45.3,45.6,47,48.9,51.5,52.7,55.4,57.4,59.2],[1,1,0,-1,-1,-1,0,-3,0,1,1,-2,-3,0,0,-1,-2,-1,1,1,1,-3,-1,0,1,1,-1,0,0,1,-1,-1,0]],quadros=[0,14,51,100,184,250,314,345,372,428,472,532,602,642,706,780,836,928,1024,1096,1162,1243,1275,1322,1362,1405,1494,1548,1578,1666,1735,1776])
