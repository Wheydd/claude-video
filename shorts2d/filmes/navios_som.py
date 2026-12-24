import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/oriente/"
from oriente_som import *
t=lambda q,nome,g,d=16:(q-d/2,nome,g,0.0,d)
C=[(0,"vento",.12,0,86),t(86,"tunel",.24),(92,"vento",.16,0,140),t(235,"luar_papel",.24),(322,"jornal",.3,0,16),t(393,"tunel",.26),(395,"passos_leves",.24,.4,34),(420,"brilho",.16,0,30),t(520,"varre_papel",.26),(546,"papel",.3,0,30),(604,"ideia",.12,0),t(648,"mergulho",.28,14),t(690,"tunel",.26),t(800,"ao_ceu",.28,20),t(848,"tunel",.26,12),t(912,"ao_ceu",.26,14),t(978,"tunel",.26),(1012,"brilho",.14,0,40),t(1060,"mergulho",.3),t(1124,"tunel",.28,12),t(1198,"facho",.28,10),t(1238,"tunel",.26,12),t(1298,"dourado",.24),t(1374,"luar_papel",.24),(1448,"ideia",.1,0),t(1484,"tunel",.24)]
X=[(0,ondas(8),.10,0),(8,metal(.9),.10,.2),(86,fogo(5),.12,-.2),(120,gaivota_s(),.05,.4),(200,gaivota_s(),.05,-.3),(137+235,impacto_s(.9),.5,0),(137+235,metal(.7,420),.16,0),(393,ondas(4.4),.07,0),(426,metal(.5,900),.14,0),(460,gaivota_s(),.05,.3),(480,galo(),.04,.2),(546,ondas(3.5),.06,0),
 (646,tambor_s(1.6,2.6),.30,0),(648,ondas(1.8),.14,0),(690,ondas(3.7),.06,0),(704,treme(2.8),.06,0),(800,ondas(6),.13,0),(804,tambor_s(1.6,2),.22,0),(850,flecha(),.18,-.4),(858,flecha(),.18,.4),(866,flecha(),.16,-.2),(873,flecha(),.16,.3),(882,flecha(),.14,0),(860,canhao_s(),.42,-.4),(882,canhao_s(),.48,.4),(918,canhao_s(),.26,.3),(930,canhao_s(),.24,-.3),(954,canhao_s(),.22,.2),(896,metal(.6),.10,.3),
 (978,ondas(2.8),.06,0),(1012,tambor_s(1.6,3.4),.26,0),(1016,vivas(1.6),.09,0),(1090,ondas(6.6),.18,0),(1086,redemoinho(3),.14,0),(1144,madeira(),.42,-.1),(1168,madeira(),.34,-.3),(1186,madeira(),.30,.3),(1214,madeira(),.44,.4),(1238,ondas(2.2),.08,0),(1244,bolhas(1.6),.08,0),(1316,vivas(2.0),.12,0),(1318,gongo_s(),.16,0),(1318,metal(.9),.10,.2),(1374,ondas(4),.05,0),(1376,grilos(3.4),.025,0)]
X+=[(1380+i*5,bipe(900+i*46,.18),.035,(i%6-2.5)*.15) for i in range(12)]
def mus(M,n): return M[:n].copy()
if __name__=="__main__": monta("navios",1500,C,X,mus,[[0,3,3.2,12.2,12.9,13.1,43.1,43.4,46,46.4,49.4,50],[0,0,-2,-2,-5,-1,0,1,1,-4,-4,0]],quadros=[0,86,235,393,520,648,690,800,848,978,1060,1124,1238,1298,1374,1500])
