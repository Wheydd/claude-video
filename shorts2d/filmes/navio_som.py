import natal_som as S; from natal_som import *
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
from oriente_som import *
from corda_som import range_, estalo, ding, t
from mina_som import graos_s, pedras_s, clique, eco
from trem_som import vento_s, gotas
TAU=6.2832
def mar_s(d,forca=1): # ondas em banda larga, com respiro lento
    x=T(d); e=.55+.45*np.sin(TAU*x/3.6-1)**2; return fade(norm(norm(filt(R(len(x)),120,900)*e)+.45*forca*norm(filt(R(len(x)),1200,5200)*e**3)),.12,.25)
def motor_s(d,v0=3.2,v1=3.2,liga=0): # motor de navio: batida grave e chiado
    x=T(d); f=np.linspace(v0,v1,len(x)); p=np.cumsum(f)/SR%1; o=norm(np.sin(TAU*62*x)*np.exp(-p*6)*np.minimum(1,p*40))+.5*norm(filt(R(len(x)),90,600)*np.exp(-p*7)*np.minimum(1,p*30))
    if liga: o*=np.minimum(1,x/liga)
    return fade(norm(o),.06,.3)
def helice_s(d,f0=98,f1=98,ini=1,meio=1,fim=1): # avião: motor radial com Doppler
    x=T(d); f=np.interp(x,[0,d*.55,d*.72,d],[f0,f0*1.02,f1,f1]); ph=np.cumsum(f)/SR; o=sum(a*np.sin(TAU*k*ph+k) for k,a in ((1,1),(2,.8),(3,.6),(4,.42),(6,.3),(9,.16)))*(.75+.25*np.sin(TAU*ph*.5))+.5*norm(filt(R(len(x)),200,2400)); return fade(norm(o)*np.interp(x,[0,d*.6,d],[ini,meio,fim]),.12,.35)
def pincel(n=6): 
    o=np.zeros(int(SR*(n*.22+.3)))
    for k in range(n): q=T(.2); b=filt(R(len(q)),1200,6000)*np.sin(np.pi*q/.2)**1.4; i=int(k*.22*SR); o[i:i+len(b)]+=b*(1 if k%2 else .7)
    return norm(o)
def buzina(d=1.1): x=T(d); return fade(norm(sum(a*np.sin(TAU*f*x) for f,a in ((116,1),(174.6,.7),(233,.5),(349,.3)))),.06,.35)
C=[t(98,"varre_papel",.2),t(195,"papel",.18),t(264,"tunel",.16),t(324,"papel",.16),t(388,"tunel",.2),t(465,"dourado",.18),t(540,"papel",.18),t(575,"varre_papel",.18),t(680,"papel",.16),t(739,"tunel",.2),t(837,"dourado",.18),t(935,"papel",.14),t(975,"mergulho",.2),t(1081,"dourado",.18),t(1163,"luar_papel",.22),t(1319,"varre_papel",.18),t(1372,"tunel",.16),t(1434,"dourado",.18),t(1500,"luar_papel",.2)]
X=[(0,mar_s(3.4),.10,0),(44,folhas(.9),.26,0),(62,folhas(.8),.24,.1),(70,eco(metal(.5,700),.14,.35,2),.20,.1),(74,ding(1980,.7),.09,.1),(98,mar_s(12.8,.7),.085,0),(98,motor_s(7.4),.10,-.1),(104,gaivota_s(),.05,.5),(200,buzina(1.0),.12,-.2),(232,buzina(.8),.06,.5),(276,buzina(.9),.05,.6),(296,suspiro(),.10,0) if 'suspiro' in globals() else (296,vento_s(.6),.05,0),
 (330,ding(1700,.6),.07,.1),(354,range_(.5,150),.16,.1),(368,eco(metal(.4,480),.1,.3,2),.16,.1),(384,helice_s(3.0,104,96,.6,1,.7),.26,.2),(465,mar_s(9.4,.7),.07,0),(489,ding(2093,.8),.12,0),(490,arpejo((79,83,86,91),.06),.08,0),(489,folhas(.5),.12,.1),(541,madeira(.55),.26,.1),(553,madeira(.55),.26,.1),(557,estalo(),.2,.1),(560,range_(.4,110),.12,.1),(568,folhas(.7),.24,.2),(570,impacto_s(.4),.18,.2),
 (576,arpejo((72,76,79,84,88,91),.09),.09,0),(577,folhas(.4),.16,-.4),(584,folhas(.4),.16,.3),(591,folhas(.4),.16,-.2),(598,folhas(.4),.16,.4),(614,folhas(.8),.22,.2),(622,ding(2300,.5),.07,.2),(648,folhas(.8),.22,-.2),(655,madeira(.5),.12,-.2),(682,pincel(8),.15,0),(700,pedras_s(.9),.10,.2),(739,mar_s(8.2),.085,0),(739,motor_s(1.9),.13,-.1),(793,eco(metal(.6,330),.14,.4,2),.22,0),(794,range_(.7,80),.16,0),(800,gotas(.7),.10,.2),
 (837,gaivota_s(),.05,-.4),(880,gaivota_s(),.035,.5),(930,helice_s(1.7,102,102,.02,.12,.3),.14,.5),(975,helice_s(3.6,104,84,.55,1,.35),.36,0),(1031,vento_s(1.0),.16,0),(1036,folhas(.8),.14,.2),(1050,helice_s(1.4,84,80,.45,.2,.02),.20,.5),(1066,suspiro(),.12,-.1) if 'suspiro' in globals() else (1066,vento_s(.5),.06,0),(1072,vivas(.5),.05,0),
 (1088,clique(),.10,-.3),(1096,clique(),.10,-.3),(1104,clique(),.10,-.3),(1118,ding(1400,.5),.09,-.3),(1126,folhas(.6),.17,.4),(1134,bipe(740,.12),.08,-.2),(1138,bipe(560,.16),.08,.3),(1163,grilos(5.0),.05,0),(1163,mar_s(9.0),.085,0),(1204,clique(),.16,0),(1207,motor_s(3.8,1.6,3.6,.7),.34,-.1),(1206,estouro(.8)*.5,.10,-.2),(1262,motor_s(2.0,3.6,3.6),.16,-.1),(1280,folhas(.5),.14,.2),(1298,folhas(.5),.14,-.2),
 (1319,gaivota_s(),.05,.3),(1326,buzina(1.1),.15,-.2),(1332,vivas(1.2),.09,0),(1346,ding(1760,.8),.08,.2),(1372,motor_s(2.0,3.4,3.4),.14,0),(1372,mar_s(4.2),.10,0),(1384,arpejo((76,79,84,88),.08),.06,0),(1434,gaivota_s(),.05,.4),(1476,ding(2093,.8),.09,.2),(1500,grilos(2.7),.05,0),(1500,mar_s(3.9),.09,0),(1514,motor_s(1.7,3.2,3.6),.15,.3),(1566,gotas(.4),.14,0),(1572,ding(880,.7),.08,0),(1582,fogo(1.0),.10,0)]
def mus(M,n): return nivela(M[:n].copy())
if __name__=="__main__": monta("navio",1620,C,X,mus,[[0,3,3.4,6.4,6.7,10.5,10.9,12.9,13,15.5,15.7,20.4,24.6,24.8,26.3,27.9,28.1,31,31.3,36,36.2,38.7,38.9,41.7,45.6,47.8,50,50.2,52,54],[1,1,-1,-1,0,-1,-3,-3,1,1,1,1,1,-2,-3,0,0,0,-4,-4,1,1,-1,1,1,0,0,-3,-2,0]],quadros=[0,58,98,195,264,324,388,465,540,575,614,648,680,739,837,935,975,1031,1056,1081,1163,1257,1319,1372,1434,1500,1582,1620])
