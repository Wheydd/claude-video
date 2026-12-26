import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import range_, estalo, ding, t
def graos_s(d): # pó de metal caindo: muitos tinidos bem finos
    o=np.zeros(int(SR*(d+.3)))
    for k in range(int(d*70)):
        i=int(rng.random()*d*SR); q=T(.09); b=np.sin(6.2832*(3200+rng.random()*4200)*q)*np.exp(-q*70)*(.3+.7*rng.random()); o[i:i+len(b)]+=b[:len(o)-i]
    return fade(norm(o+.12*filt(R(len(o)),3000,9000)),.04,.2)
def pedras_s(d=.9): # pedras rolando
    o=np.zeros(int(SR*(d+.3)))
    for k in range(int(d*22)): i=int(rng.random()*d*SR); q=T(.1); b=norm(filt(R(len(q)),250,1900)*np.exp(-q*50))*(.3+.7*rng.random()); o[i:i+len(b)]+=b[:len(o)-i]
    return norm(o)
def pica(): return norm(metal(.5,1900)*.7+norm(filt(R(int(.5*SR)),300,2600)*np.exp(-T(.5)*40)))
def tiro(): x=norm(canhao_s(1.6)); y=norm(filt(R(len(x)),700,8000)*np.exp(-T(len(x)/SR)[:len(x)]*26)); return norm(x+.9*y)
def clique(): return norm(np.concatenate([metal(.12,2300),np.zeros(1500),metal(.3,1500)]))
def rodinha(d): x=T(d); return fade(norm(filt(R(len(x)),120,900)*(.6+.4*np.sin(6.2832*3.1*x))+.25*np.sin(6.2832*np.cumsum(900+160*np.sin(6.2832*1.55*x))/SR)*(np.sin(6.2832*1.55*x)>.6)),.2,.3)
def voo(d=.8): # a bala passando: sopro que sobe e cai
    x=T(d); n=R(len(x)); u=x/d; o=filt(n,300,1400)*(1-u)+filt(n,1500,7000)*u; return fade(norm(o*np.sin(np.pi*np.clip(u,0,1))**1.3*(1+.5*np.sin(6.2832*26*x))),.05,.08)
def eco(x,d=.23,g=.4,n=4):
    k=int(d*SR); o=np.zeros(len(x)+k*n)
    for i in range(n+1): o[i*k:i*k+len(x)]+=x*g**i
    return o
P4=[562,582]; P7=[1166,1174,1182,1190,1198,1206,1214,1222,1230,1238,1246]
C=[t(30,"tunel",.12,9),t(47,"papel",.12),t(58,"tunel",.16,10),t(125,"varre_papel",.22),t(186,"tunel",.22),t(264,"tunel",.18),t(342,"dourado",.18),t(392,"papel",.2),t(470,"tunel",.2,10),t(505,"tunel",.2,10),t(557,"papel",.18),t(616,"luar_papel",.22),t(746,"tunel",.2),t(837,"tunel",.18,10),t(885,"varre_papel",.2),t(939,"tunel",.2),t(992,"papel",.18),t(1070,"varre_papel",.2),t(1160,"mergulho",.2),t(1252,"tunel",.16,8),t(1318,"dourado",.2),t(1386,"varre_papel",.2),t(1484,"tunel",.2),t(1596,"tunel",.2)]
X=[(0,graos_s(1.0),.16,.1),(1572,graos_s(1.6),.14,.1),(38,madeira(.5),.18,-.1),(43,clique(),.38,.1),(68,clique(),.12,0),(71,eco(tiro()),.66,0),(72,treme(.5),.14,0),(82,voo(.78),.30,0),(82,graos_s(.7),.10,-.3),(104,impacto_s(.9),.42,0),(104,pedras_s(.9),.20,.2),(105,graos_s(1.5),.17,.2),(107,arpejo((84,88,91,96,100),.06),.09,.2),(186,eco(metal(.4,700)),.05,-.2),(228,eco(pedras_s(.8)),.14,.3),(262,graos_s(2.2),.15,0),(290,ding(2100,.9),.06,.2),(322,ding(2500,.9),.05,-.2),(344,arpejo(),.10,0),(392,cavalo(2.4,2.2)*.5,.07,-.3),(474,arpejo((88,91,96,100),.05),.10,0),(509,madeira(.5),.20,0),(512,clique(),.18,0),(520,treme(1.0),.10,0),(596,eco(madeira(.6)),.26,.1),(600,pedras_s(.6),.12,.2),(616,grilos(4.3),.045,0),(622,rodinha(4.0),.13,-.1),(746,rodinha(.9),.12,-.2),(746,grilos(3),.035,.2),(778,range_(.5,150),.10,-.2),(789,pedras_s(1.4),.32,0),(792,graos_s(1.3),.10,0),(837,arpejo((79,84,88),.05),.06,0),(857,estalo(),.10,-.3),(895,ding(880,.5),.10,.2),(947,impacto_s(.6),.32,0),(949,ding(1760,1),.10,-.2),(957,ding(1980,1),.09,.2)]
X+=[(996+i*3,ding(2300+i*160,.4),.08,.2) for i in range(6)]+[(1032,ding(1300,1.2),.10,.1),(1116,vivas(1.2),.08,.3),(1120,range_(1.2,140),.07,0)]
X+=[(q,eco(pica(),.18,.3,2),.34,.2) for q in P4]+[(q+2,pedras_s(.4),.10,.3) for q in P4]+[(q,eco(pica(),.18,.3,2),.20 if i%2 else .26,(i%2-.5)*.6) for i,q in enumerate(P7)]
X+=[(1168,madeira(.5),.16,.2),(1190,madeira(.5),.16,.2),(1224,madeira(.5),.16,.2),(1257,eco(pica(),.2,.4,4),.5,0),(1257,impacto_s(1.1),.5,0),(1259,arpejo((76,79,84,88,91,96,100),.05),.14,0),(1260,pedras_s(.9),.16,.2),(1272,vivas(1.7),.13,0),(1318,graos_s(2.2),.12,0),(1356,ding(1760,1.2),.14,0),(1320,vivas(2),.10,0),(1386,rodinha(3.2),.10,.1),(1404,ding(1980,.5),.08,.1),(1440,ding(1500,.6),.14,.1),(1446,ding(1700,.4),.08,.1),(1442,estalo(),.10,0),(1486,arpejo((84,88,91,96),.07),.07,0),(1522,ding(2300,.9),.05,-.2),(1556,madeira(.5),.14,-.4),(1566,clique(),.16,-.4)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("mina",1620,C,X,mus,[[0,1.9,2.1,3.8,4.2,12.8,13.2,15.4,15.7,18.3,18.7,20.3,20.6,29.6,29.8,33,33.3,35.5,35.8,38.7,38.9,41.6,41.9,46,46.4,49.4,49.7,54],[0,0,-6,-4,0,-1,1,1,0,1,-3,-3,-1,0,0,1,-3,-3,0,0,-2,-1,2,2,0,0,-1,0]],quadros=[0,30,47,63,81,125,186,264,342,392,470,505,557,616,746,837,885,939,992,1070,1160,1252,1318,1386,1484,1596,1620])
