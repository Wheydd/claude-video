# som do filme da pepita: voz do Paulo + trilha própria já paga (a da arma de sabão) + efeitos feitos por código
import viking_som as W; from viking_som import *; import natal_som as S
import os, shutil; A=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"; S.V=A
def grave(f=52,d=1.2): x=T(d); return norm(np.sin(6.2832*np.cumsum(f*(1+1.1*np.exp(-x*28)))/SR)*np.exp(-x*4)+.2*filt(R(len(x)),120,900)*np.exp(-x*24))
def terra(d=.35): x=T(d); return fade(norm(filt(R(len(x)),180,1500)*np.exp(-x*13)+.6*np.sin(6.2832*85*x)*np.exp(-x*20)),.002,.05)
def tac(f=1500): x=T(.7); return fade(norm(sum(a*np.sin(6.2832*f*r*x)*np.exp(-x*k) for r,a,k in ((1,1,9),(1.51,.7,13),(2.37,.5,18),(3.4,.35,26)))+.7*filt(R(len(x)),1500,7000)*np.exp(-x*60)+.6*np.sin(6.2832*110*x)*np.exp(-x*22)),.001,.1)
def raspa(d=.4): x=T(d); return fade(norm(filt(R(len(x)),700,5200)*(.5+.5*np.sin(6.2832*9*x))*np.sin(np.pi*x/d)),.02,.08)
def roda(d): x=T(d); return fade(norm(filt(R(len(x)),90,700)*(.55+.45*np.sin(6.2832*3.2*x))+.25*filt(R(len(x)),1200,2600)*(np.sin(6.2832*1.6*x)>.8)),.1,.25)
def bate(k=0): return tac(720+90*(k%3))
def mus(M,n):
    # 60 s de trilha para 65,7 s de filme: repete um trecho do meio, emendado na batida
    ini=57.2; k=480; e=np.abs(M).max(1); e=e[:len(e)//k*k].reshape(-1,k).max(1); a=int(ini*SR/k); w=int(4*SR/k); off=max(range(int((n/SR-len(M)/SR+.3)*SR/k),int(34*SR/k)),key=lambda s:np.corrcoef(e[a-w:a],e[a-s-w:a-s])[0,1])*k; i=a*k; f=int(.12*SR); r=np.linspace(0,1,f)[:,None]
    o=np.zeros((n,M.shape[1])); o[:i]=M[:i]; o[i:]=M[i-off:n-off]; o[i-f:i]=M[i-f:i]*(1-r)+M[i-f-off:i-off]*r; print("emenda",ini,"volta",round(off/SR,2),"parecido",round(float(np.corrcoef(e[a-w:a],e[a-off//k-w:a-off//k])[0,1]),2)); return W.nivela(o)
C=[t(106,"varre_papel",.13),t(195,"mergulho",.10),t(309,"mergulho",.10),t(360,"varre_papel",.12),t(462,"mergulho",.09),t(782,"tunel",.15,11),t(834,"mergulho",.13),t(968,"varre_papel",.13),t(1016,"mergulho",.10),t(1158,"tunel",.13,10),t(1294,"varre_papel",.13),t(1404,"varre_papel",.13),t(1573,"mergulho",.15),t(1741,"varre_papel",.12),t(1832,"varre_papel",.12),t(1903,"mergulho",.12)]
X=[(0,grave(),.16,0),(52,raspa(.6),.12,.3),(74,impacto_s(.8),.30,0),(76,arpejo((57,53,50),.09),.10,0),(113,passaros(1.6),.06,.5),(114,passos(9,3.1),.09,0),(137,impacto_s(.6),.20,0)]
X+=[(199+int((k+.70)*26),terra(),.16,-.25) for k in range(4)]+[(199+int((k+.20)*26),terra(),.13,.25) for k in range(5)]+[(233+i*9,estalo(),.10,0) for i in range(7)]+[(272,grilos(1.2),.05,.4)]
X+=[(316,papel(.3),.11,-.2),(320,papel(.3),.11,.2),(330,impacto_s(.7),.26,0),(331,arpejo((55,52,48),.10),.09,0),(318,zum(),.05,.2),(368,grilos(3.),.045,-.4),(398,papel(.9),.17,.3),(438,impacto_s(.8),.26,0),(440,grave(46),.16,0),(472,passaros(2.),.05,.5),(540,zum(),.10,0)]
X+=[(555,tac(),.42,.1),(556,terra(),.18,.1),(556,impacto_s(.6),.20,0),(572,arpejo((62,65),.08),.07,0),(620,zum(),.10,0),(629,tac(1580),.46,.1),(630,terra(),.18,.1),(630,impacto_s(.7),.24,0),(674,bril(.8),.10,.3),(676,pulo_passo(),.10,.3)]
X+=[(724+i*10,raspa(.32),.15,(-1)**i*.2) for i in range(4)]+[(762,impacto_s(1.1),.34,0),(764,arpejo((62,66,69,74,78,81,86,90),.04),.18,0),(765,bril(1.6),.15,0),(794,terra(.6),.13,0),(806,ding(1318,.4),.10,-.3),(808,bril(1.),.08,.2)]
X+=[(842,ranger(1.3),.15,.1),(870,ranger(.8),.16,-.1),(900,estalo(),.40,0),(900,metal(1.2,520),.13,.3),(901,impacto_s(.9),.36,0),(914,terra(.5),.24,-.2),(934,ranger(.9),.15,0),(950,grave(60,.6),.20,.2),(952,terra(.6),.17,.3),(973,roda(1.7),.17,0),(974,passos(5,3.),.08,.3)]
X+=[(1022,grilos(4.6),.06,.4),(1026,fogo(1.6),.05,0),(1026,grave(46),.16,0),(1119,impacto_s(1.),.26,0),(1121,grave(42,1.6),.20,0),(1164,fogo(4.4),.13,0)]
X+=[(1164+int((k+.70)*30),bate(k),.085,-.25) for k in range(4)]+[(1164+int((k+.20)*30),bate(k+1),.085,.25) for k in range(5)]+[(1222,sino_s(330,1.8),.08,0),(1262,passaros(1.2),.05,-.4)]
X+=[(1300,interruptor(),.10,-.2),(1346,metal(.9,900),.09,0),(1350,ranger(1.2),.13,0),(1388,impacto_s(1.2),.40,0),(1389,metal(1.3,600),.14,.1),(1390,estalo(),.30,0),(1392,entulho(.7),.16,0)]
X+=[(1408+int((k+.70)*24)-4,bate(k),.20,-.2) for k in range(5)]+[(1408+int((k+.20)*24)-4,bate(k+1),.17,.2) for k in range(1,6)]+[(1412,fogo(4.),.07,0)]+[(1470+i*6,estalo(),.09,0) for i in range(9)]+[(1530,estalo(),.18,0),(1538,estalo(),.36,0),(1538,impacto_s(1.),.34,0),(1539,metal(1.2,480),.14,-.2)]
X+=[(1577,impacto_s(1.2),.36,0),(1578,arpejo((62,66,69,74,78,81,86,90),.045),.18,0),(1580,bril(2.),.14,0),(1592,batida(80,.5),.22,0),(1636,arpejo((74,78,81,86,90),.05),.13,0),(1640,gargalha(1.,5.,150),.07,-.4),(1641,gargalha(1.,5.6,175),.06,.4),(1642,palmas(1.3) if "palmas" in globals() else bril(1.),.08,0)]
X+=[(1698+i*5,ding(1500+(i*7%5)*130,.18),.05,(i%5-2)*.2) for i in range(9)]+[(1716,impacto_s(.7),.24,0),(1748,passos(8,3.),.10,-.2),(1750,passaros(1.4),.05,.4),(1776,arpejo((62,65),.10),.08,0),(1819,arpejo((65,62),.10),.07,0)]
X+=[(1836+int((k+.70)*26)-6,terra(),.17,-.2) for k in range(3)]+[(1836+int((k+.20)*26)-6,terra(),.15,.2) for k in range(1,3)]+[(1854,ding(1046,.5),.10,.3),(1879,impacto_s(1.),.34,0),(1881,arpejo((74,78,81,86,90),.05),.14,0),(1884,gargalha(1.,5.2,150),.08,-.2),(1914,passos(6,3.1),.09,-.4),(1928,sino_s(392,1.4),.08,0)]
if __name__=="__main__":
    if not os.path.exists(A+"pepita_mus.mp3"): shutil.copy(A+"sabao_mus.mp3",A+"pepita_mus.mp3")
    monta("pepita",1972,C,X,mus,[[0,2.3,2.6,3.6,6,10.4,11.9,12.2,15.2,16,18.3,18.6,19,20.8,21.1,22,25.2,25.6,28,29.9,30.2,32,34,35,38.6,39,43,44,46.2,46.6,47.6,48.2,52.4,52.7,56.4,58,60.6,61.2,62.6,62.9,64,65.73],[1,1,4,3,2,0,-3,-1,1,1,-3,2,-2,-3,3,1,-2,5,3,1,4,4,3,-3,-2,2,1,2,-1,3,-2,4,4,5,4,2,-4,-1,-4,4,-3,0]],gm=-10,quadros=[0,110,199,313,364,468,648,722,785,838,928,1022,1164,1298,1408,1576,1694,1836,1910,1972])
