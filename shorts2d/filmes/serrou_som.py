# som do remake "Ele cortou o trilho" (estilo novo): mesma voz e música do trem.js; só mudam os efeitos ligados ao que mudou na imagem.
from trem_som import *
import trem_som as TS
fora={(1606,.12),(1607,.08),(1613,.12)}
X=[x for x in TS.X if (x[0],x[2]) not in fora]+[(1112,estalo(),.12,.2),(1446,trem_s(2.0,2,1.5,vai=1),.07,-.2),(1450,range_(.8,90),.05,.1),(1484,range_(.8,80),.05,.1),(1516,vento_s(.5),.08,.1),(1584,graos_s(.9),.10,.1)]
if __name__=="__main__": monta("serrou",1620,TS.C,X,mus,[[0,2.2,2.6,4.9,5.3,7.1,7.3,9.1,9.4,11,11.4,20.5,20.9,24,24.4,29.8,30.1,36.4,36.7,42.6,42.9,44.4,44.8,48,48.3,51.7,52,54],[1,1,-4,-3,1,1,1,1,0,0,0,0,1,1,-1,-1,-4,-4,-2,-1,1,1,0,1,-1,0,-3,0]],quadros=[0,68,110,156,216,246,275,331,494,547,621,725,898,1034,1098,1226,1284,1332,1444,1552,1588,1620])
