import natal_som as S; from natal_som import *
import os
from oriente_som import *
from corda_som import range_, estalo, ding, catraca, suspiro, t
from mina_som import graos_s, pedras_s, clique, eco, rodinha
from trem_som import vento_s, gotas, freio, boing
from inflaveis_som import pop
S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
TAU=6.2832
def jato_s(d,v0=1,v1=1,som=1): # turbina: sopro grave + assobio; v = rotação (0 = parada)
    x=T(d); v=np.linspace(v0,v1,len(x)); ph=np.cumsum(900*(.15+.85*v)+5*np.sin(TAU*4*x))/SR
    o=norm(filt(R(len(x)),50,420))*v+.45*norm(filt(R(len(x)),500,3200))*v+som*(.16*np.sin(TAU*ph)+.09*np.sin(TAU*ph*1.503)+.05*np.sin(TAU*ph*2.01))*np.sqrt(np.maximum(v,0))*np.minimum(1,v*6)
    return fade(norm(o)*max(v0,v1),.08,.25)
def ar_s(d,f=1): # planando: só o vento passando, bem aberto
    x=T(d); return fade(norm(filt(R(len(x)),180,1300)*(.75+.25*np.sin(TAU*.31*x))+.35*filt(R(len(x)),1300,5200)*(.7+.3*np.sin(TAU*.53*x+1))),.15,.3)
def aviso(n=3,f=880): # alarme de cabine
    b=np.concatenate([bipe(f,.13),bipe(f*.75,.15),np.zeros(int(.07*SR))]); return norm(np.concatenate([b]*n))
def pneu(d=.5): x=T(d); return fade(norm(filt(R(len(x)),1500,5200)*np.exp(-x*7)+.7*np.sin(TAU*np.cumsum(1250-500*x)/SR)*np.exp(-x*8)),.004,.1)
def raspa(d=2.6): # nariz raspando no asfalto: aço, faíscas e tremor que vai parando
    x=T(d); u=x/d; v=1-u*.85; o=norm(filt(R(len(x)),900,6000)*(.6+.4*np.sin(TAU*np.cumsum(43*v)/SR)))+.8*norm(filt(R(len(x)),60,420)*(.6+.4*np.sin(TAU*np.cumsum(17*v)/SR)))+.10*np.sin(TAU*np.cumsum(1900*v)/SR); return fade(norm(o)*(1-u)**.6,.02,.3)
def rola(d,v0=1,v1=1): x=T(d); v=np.linspace(v0,v1,len(x)); return fade(norm(filt(R(len(x)),45,260)*(.6+.4*np.sin(TAU*np.cumsum(12*v)/SR))*v+.25*filt(R(len(x)),900,3500)*v),.05,.3)
C=[t(66,"varre_papel",.18),t(135,"papel",.14),t(196,"tunel",.18),t(270,"mergulho",.18),t(350,"papel",.16),t(413,"varre_papel",.18),t(476,"papel",.18),t(562,"dourado",.18),t(672,"tunel",.2),t(785,"papel",.16),t(868,"varre_papel",.18),t(925,"papel",.16),t(1000,"tunel",.18),t(1092,"mergulho",.18),t(1168,"tunel",.18),t(1377,"papel",.16),t(1422,"dourado",.18),t(1478,"papel",.16),t(1547,"varre_papel",.18),t(1626,"tunel",.18)]
X=[(0,ar_s(2.3),.12,0),(0,ding(700,.5),.05,0),(66,jato_s(2.6),.20,-.1),(66,vivas(.8),.045,.1),(135,jato_s(1.4,.9,.9),.20,-.1),(140,jato_s(1.0,.9,.04),.26,-.4),(143,impacto_s(.4),.24,-.4),(143,aviso(2),.05,0),(176,jato_s(1.0,.8,.03),.26,.4),(179,impacto_s(.5),.26,.4),(196,ar_s(2.6),.13,0),(200,suspiro(.7),.09,0),(224,aviso(2,980),.06,.1),(246,filt(R(int(.5*SR)),300,5000)*np.exp(-T(.5)*9),.16,0),(247,bipe(300,.3),.12,0),(248,clique(),.12,.1),
 (270,ar_s(2.8),.11,.1),(300,ding(1200,.6),.06,.2),(350,rodinha(2.0),.06,0),(352,gotas(1.8),.16,-.1),(384,bipe(660,.14),.06,.2),(396,bipe(880,.2),.06,.2),(413,catraca(8,12),.10,.1),(440,clique(),.13,.2),(452,ding(1500,.6),.08,.2),(476,impacto_s(.3),.10,-.2),(506,range_(.6,120),.16,0),(508,metal(.6,420),.12,0),(512,impacto_s(.45),.20,-.3),(530,boing(),.08,.1),(562,folhas(.8),.10,0),(580,arpejo((72,76,79,84),.07),.06,0),(624,pop(),.18,0),(626,filt(R(int(.9*SR)),500,3500)*np.exp(-T(.9)*3),.12,0),(640,boing(),.09,0),
 (672,ar_s(6.6),.13,-.1),(700,suspiro(.8),.08,.1),(726,ding(1760,.9),.10,.1),(728,arpejo((76,79,83,88),.08),.07,.1),(785,vento_s(1.4),.12,.3),(812,vento_s(1.2),.10,-.3),(868,ar_s(1.9),.07,0),(872,bipe(520,.12),.06,0),(884,risada(.8),.05,.2),(925,buzina_c() if 'buzina_c' in globals() else pop(),.08,-.2),*[(928+i*15,rola(.6,.8,.6),.14,(-.4,.4)[i%2]) for i in range(5)],(932,vivas(2.2),.07,.1),(948,risada(.8),.06,-.2),(1000,rodinha(2.6),.10,.1),(1012,ding(1900,.4),.09,-.2),(1019,ding(1900,.4),.08,-.2),(1040,ding(2100,.4),.08,.2),(1047,ding(2100,.4),.07,.2),(1062,suspiro(.6),.10,0),
 (1092,ar_s(2.7),.20,-.1),(1110,vento_s(1.6),.18,.2),(1168,ar_s(2.7),.20,.1),(1172,vivas(1.0),.07,-.2),(1190,range_(.6,90),.10,0),(1222,vento_s(.9),.18,0),(1246,pneu(.5),.24,-.2),(1246,impacto_s(.7),.34,0),(1252,pneu(.4),.18,.3),(1250,rola(3.4,1,.2),.26,0),(1280,metal(.7,300),.20,.1),(1281,impacto_s(.5),.28,.1),(1289,raspa(2.1),.30,.05),(1335,freio(.5),.12,0),(1350,impacto_s(.35),.18,0),(1352,suspiro(.8),.10,0),(1356,gotas(.5),.05,.1),
 (1377,vivas(1.4),.13,0),(1380,arpejo((72,76,79,84,88,91),.06),.08,0),(1396,risada(.7),.07,.2),(1422,catraca(9,14),.11,-.1),(1436,metal(.4,900),.12,.1),(1450,metal(.4,1050),.12,.1),(1464,ding(1980,.7),.08,.1),(1478,jato_s(2.6,.6,1),.24,.2),(1500,vento_s(1.2),.14,.2),(1547,clique(),.10,0),(1551,catraca(7,11),.08,.1),(1583,bipe(220,.5),.16,0),(1583,bipe(165,.5),.12,0),(1592,suspiro(.8),.08,0),(1626,ar_s(1.9),.12,0),(1640,jato_s(1.4,.5,.1),.12,.1)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("planador",1680,C,X,mus,[[0,1.8,2.1,4.5,4.7,6.4,8.2,8.9,9.1,22.2,24,24.6,26,36.2,39,41.4,42.8,45.1,45.7,51.5,54.2,56],[1,1,-1,-1,-2,-2,-4,-2,0,0,1,1,0,1,1,-2,-2,-1,1,1,-1,0]],quadros=[0,66,135,196,246,270,350,413,476,562,672,785,868,925,1000,1092,1168,1246,1290,1377,1422,1478,1547,1626,1680])
