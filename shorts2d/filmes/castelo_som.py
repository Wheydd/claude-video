# som do filme do castelo de uma noite: voz do Paulo + música própria + efeitos feitos por código
import viking_som as W; from viking_som import *; import natal_som as S
import os; S.V=os.path.dirname(os.path.abspath(__file__))+"/audio/metodo/"
def taiko(f=58,d=1.1): x=T(d); return norm(np.sin(6.2832*np.cumsum(f*(1+.9*np.exp(-x*32)))/SR)*np.exp(-x*5)+.22*filt(R(len(x)),150,1100)*np.exp(-x*28))
def rufo(v=(0,.22,.44,.55,.66)): o=np.zeros(int(SR*(v[-1]+1.2))); b=taiko(); [o.__setitem__(slice(int(k*SR),int(k*SR)+len(b)),o[int(k*SR):int(k*SR)+len(b)]+b) for k in v]; return norm(o)
def koto(m,d=1.8): f=440*2**((m-69)/12); L=int(SR/f); b=R(L); b=np.convolve(b,[.25,.5,.25],"same"); o=[]; [(o.append(b), b:=.996*(.5*b+.5*np.roll(b,1))) for _ in range(int(d*SR/L)+1)]; return fade(norm(np.concatenate(o)[:int(d*SR)]),.002,.3)
def serra(d=.8): x=T(d); return fade(norm(filt(R(len(x)),1200,6000)*np.abs(np.sin(6.2832*2.6*x))),.03,.1)
def ronco(d=1.3): x=T(d); return fade(norm(filt(np.sign(np.sin(6.2832*62*x))*(1+.5*R(len(x))),120,900)*np.sin(np.pi*x/d)**1.5),.05,.2)
def arvore_cai(): return norm(np.pad(ranger(.5),(0,int(SR*1.0)))*.5+np.pad(folhas(.9),(int(SR*.35),int(SR*.25)))*.5+np.pad(impacto_s(.8),(int(SR*.55),int(SR*.15))))
C=[t(126,"mergulho",.17),t(190,"tunel",.12,9),t(278,"varre_papel",.12),t(332,"tunel",.10,9),t(410,"varre_papel",.14),t(486,"tunel",.10,9),t(540,"mergulho",.14),t(644,"tunel",.10,9),t(716,"tunel",.13,9),t(945,"mergulho",.16),t(1072,"tunel",.10,9),t(1166,"tunel",.14,9),t(1244,"varre_papel",.13),t(1314,"tunel",.12,9),t(1367,"varre_papel",.13),t(1439,"tunel",.10,9),t(1497,"tunel",.10,9),t(1559,"mergulho",.15)]
X=[(4,passaros(2.),.05,.4),(4,koto(62),.14,-.1),(12,koto(69),.12,.1),(20,koto(74),.12,.2),(73,taiko(),.20,0),(84,taiko(),.20,0),(94,vento_s(.5),.16,0),(97,impacto_s(1.1),.36,0),(98,entulho(.9),.14,0),(100,arpejo((74,79,81,86,91),.05),.13,0),(106,bril(1.8),.11,0),
 (130,rufo(),.24,0),(147,taiko(48),.26,0),(196,passos(6,3.),.10,0),(208,zum(),.14,.3),(214,rufo((0,.3,.6,.75,.9)),.22,0),(236,metal(.7,1500),.07,-.3),
 (281,gargalha(1.6,5.2,125),.17,0),(334,koto(67),.10,0),(366,estalo(),.22,.2),(393,ranger(.25),.10,0),(396,madeira(.7),.32,0),(396,batida(80,.4),.22,0),
 (413,taiko(70),.18,0),(441,taiko(64),.20,0),(467,taiko(56),.22,0),(414,tique(14,6.) if "tique" in globals() else ding(900,.3),.10,0),(420,grilos(.6),.04,.4),(450,grilos(.5),.04,-.4),
 (488,ronco(1.2),.16,-.1),(520,ronco(.7),.12,-.1),(512,ding(1568,.4),.06,.1),(544,passaros(2.6),.08,.3),(560,vento_s(2.),.08,-.2),(601,koto(74),.12,-.2),(620,koto(79),.12,.2),
 (658,folhas(.5),.14,-.2),(664,batida(140,.2),.12,.1),(692,ding(1760,.5),.18,0),(693,estalo(),.14,0),(701,folhas(.4),.12,-.2),
 (718,folhas(1.2),.16,0),(730,vento_s(1.),.12,0)]
X+=[(740+i*8,estalo() if i%3 else batida(110,.25),.13,(-1)**i*(.2+.05*(i%4))) for i in range(12)]+[(752,serra(1.),.07,.4),(764,impacto_s(.8),.16,0),(766,arpejo((62,67,69,74,79),.06),.09,0)]
X+=[(840,impacto_s(.8),.36,-.2),(841,entulho(.5),.16,-.2),(851,impacto_s(.8),.36,.2),(852,entulho(.5),.16,.2),(868,madeira(.7),.30,-.1),(868,batida(76,.4),.20,0),(882,madeira(.7),.30,.1),(882,batida(76,.4),.20,0)]+[(901+i*6,taiko(60+i*8,.6),.24,(-1)**i*.15) for i in range(5)]+[(903,ding(1318,.7),.12,0),(931,bril(1.),.10,0),
 (950,grilos(2.4),.06,.3),(948,fogo(2.6),.10,-.3),(972,taiko(50),.20,0),(981,zum(),.14,.3),(988,rufo((0,.25,.5,.62,.74,.86)),.24,0),(1036,zum(),.18,-.2),(1040,arvore_cai(),.30,0),(1045,arvore_cai(),.24,-.4),(1050,arvore_cai(),.24,.4),(1058,impacto_s(.8),.18,.2),
 (1076,galo() if "galo" in globals() else passaros(1.),.07,.4),(1080,passaros(1.4),.06,-.3),(1110,ranger(.35),.10,0),(1112,madeira(.7),.16,0),(1141,ding(660,.5),.12,0),(1148,coracao(.6,1.8),.16,0),
 (1168,gongo_s(2.6),.24,0),(1182,impacto_s(1.),.30,0),(1182,arpejo((62,69,74,79,81,86,91),.05),.15,0),(1190,bril(2.),.13,0),(1248,impacto_s(.6),.22,0),(1250,papel(.4),.12,.3),(1264,coracao(1.2,2.),.18,0),(1274,taiko(44),.28,0),(1275,metal(.8,700),.08,0)]
X+=[(1330+i*5,metal(.6,1100+i*120),.10,(i-2)*.25) for i in range(5)]+[(1331+i*5,madeira(.7),.11,(i-2)*.25) for i in range(5)]+[(1340,choro(1.,300),.08,-.2),(1346,choro(.8,240),.07,.2),
 (1372,passos(6,3.4),.09,-.2),(1378,choro(1.4,200),.09,-.2),(1402,vento_s(.4),.10,0),(1416,arpejo((67,72,74,79),.07),.10,0),(1458,batida(150,.2),.18,-.2),(1467,batida(150,.2),.18,-.2),(1476,ding(880,.4),.09,0),
 (1504,estalo(),.26,-.1),(1508,arvore_cai(),.30,-.3),(1514,arvore_cai(),.22,0),(1521,arvore_cai(),.24,.3),(1524,ding(1318,.7),.12,0),(1530,bril(1.6),.11,0),(1562,koto(62),.14,-.1),(1580,koto(69),.13,.1),(1600,passaros(1.6),.05,.3),(1633,taiko(60),.18,0),(1657,gongo_s(1.6),.18,0),(1658,arpejo((62,69,74,79,81),.06),.11,0),(1680,vento_s(.5),.13,0),(1687,impacto_s(.4),.14,0)]
if __name__=="__main__": monta("castelo",1700,C,X,W.fim,[[0,2.3,2.5,3.3,4.2,6.4,9.3,11,13.6,16.1,17.9,18.1,21.4,23.9,24.3,27.8,31.4,32,34.4,34.6,35.7,36.6,38.7,39.2,41.4,43.8,45.6,48,51.9,53.4,56.7],[2,2,2,4,4,3,1,1,3,1,0,2,-3,-3,4,4,3,0,-4,3,0,-2,-3,5,4,-1,1,2,3,3,2]],gm=-10,quadros=INI if "INI" in globals() else [0,126,190,278,332,410,486,540,644,716,834,864,898,945,1034,1072,1166,1244,1314,1367,1439,1497,1559,1700])
