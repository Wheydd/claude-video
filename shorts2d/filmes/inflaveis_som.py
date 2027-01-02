import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/guerra/"
from oriente_som import *
t=lambda q,nome,g,d=16:(q-d/2,nome,g,0.0,d)
def ronco(d,f=46): x=T(d); return fade(norm(sum(np.sin(6.2832*f*k*x+k)*(.7+.3*np.sin(6.2832*(7+k)*x))/k for k in (1,2,3,5))+.35*filt(rng.normal(size=len(x)),60,500)),.25,.35)
def borracha(d=.4,a=520,b=260): x=T(d); f=a+(b-a)*x/d+24*np.sin(6.2832*19*x); return fade(norm(np.sin(6.2832*np.cumsum(f)/SR)*np.exp(-x*5)+.2*filt(rng.normal(size=len(x)),600,2400)*np.exp(-x*9)),.01,.1)
def ar(d): x=T(d); return fade(norm(filt(rng.normal(size=len(x)),1400,7000)*np.exp(-x*1.1)+.35*np.sin(6.2832*np.cumsum(620-240*x/d+40*np.sin(6.2832*13*x))/SR)*np.exp(-x*1.4)),.01,.3)
def pop(): x=T(.16); return norm(np.sin(6.2832*np.cumsum(300+1500*x)/SR)*np.exp(-x*32))
C=[t(128,"tunel",.24),t(197,"varre_papel",.26),t(246,"papel",.26),t(372,"luar_papel",.24),t(420,"tunel",.24),(444,"ideia",.12,0),t(494,"dourado",.24),t(548,"luar_papel",.24),t(615,"tunel",.22),t(673,"ao_ceu",.26),t(752,"tunel",.22),t(840,"varre_papel",.26),(902,"brilho",.16,0,30),t(953,"papel",.26),t(990,"tunel",.26,12),t(1018,"facho",.22,10),t(1043,"mergulho",.28,12),t(1115,"tunel",.24,12),t(1175,"luar_papel",.24),t(1292,"dourado",.2),t(1348,"varre_papel",.24),t(1484,"tunel",.24)]
X=[(0,folhas(4.2),.04,0),(20,borracha(.5,340,300),.09,-.2),(60,borracha(.5,360,310),.09,.2),(100,impacto_s(.6),.34,0),(150,borracha(),.22,-.2),(150,pop(),.12,0),(172,borracha(.4,600,300),.16,0),(181,borracha(.45,480,200),.22,-.2),(197,ronco(2.2),.15,0),(200,foguete(2),.10,.2),(260,madeira(.6),.10,-.2),(330,disco(1.5),.05,.2),(334,arpejo((72,76,79),.12),.06,.2),(390,impacto_s(.5),.42,0),(496,ar(1.2),.07,0),(500,borracha(.5,200,420),.14,0),(520,borracha(.5,220,480),.12,-.2),(549,grilos(4),.022,0),(552,ronco(3.9,40),.17,0),(570,metal(.5,520),.07,.3),(596,metal(.5,470),.07,-.3),(640,treme(1),.05,0),(674,ondas(5.4),.06,0),
 (842,borracha(.4,220,500),.10,0),(923,impacto_s(.6),.34,0),(969,impacto_s(.6),.46,-.2),(1018,borracha(.4),.10,0),(1043,ondas(4.4),.13,0),(1044,tambor_s(2.2,2.6),.20,0),(1115,ronco(2),.13,0),(1130,madeira(),.18,0),(1176,fogo(4),.05,-.2),(1220,pop(),.10,0),(1453,pop(),.42,-.2),(1455,ar(1.6),.17,-.2)]
X+=[(858+int(n*2.6),pop(),.05,(n%5-2)*.2) for n in range(3,30,2)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("inflaveis",1500,C,X,mus,[[0,4,4.3,6.5,13.6,13.9,18.2,18.5,22.4,22.6,38.5,39.2,44.6,45,48.2,48.5,50],[0,0,-3,-1,-1,-3,-2,-4,-4,0,1,-4,-4,-1,-5,-1,0]],quadros=[0,128,197,246,372,420,494,548,615,673,752,840,953,990,1043,1115,1175,1292,1348,1484])
