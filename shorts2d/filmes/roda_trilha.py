# TRILHA do vídeo-teste `roda`, composta aqui (0 crédito): aventura de relojoeiro em ré menor, tique-taque na percussão. Toca com o mesmo banco do fiscal (FluidR3 GM).
import fiscal_trilha as F, numpy as np, wave, subprocess, os, sys
F.E.clear(); F.FIM=45.0; n=F.n; SR=F.SR; T=F.T
F.I={"cordas":(48,.80,-.2),"trem":(44,.50,.2),"pizz":(45,.72,-.15),"cello":(42,.85,.1),"trompa":(60,.62,.2),"metal":(61,.46,-.2),"timp":(47,.80,0),"sinos":(14,.50,.1),"glock":(9,.40,.3),"fagote":(70,.55,-.1),"bat":(None,.80,.05)}
def tique(a,b,p,v=70):
    i=0; t=a
    while t<b-.05: n("bat",t,.08,76 if i%2==0 else 77,v); t+=p; i+=1
def ost(a,b,p,ac,v=74,pista="pizz"):
    i=0; t=a
    while t<b-.05: n(pista,t,p*.8,ac[i%len(ac)],v+(10 if i%4==0 else 0)); t+=p; i+=1
def acorde(t,d,ks,v=70,pista="cordas"):
    for k in ks: n(pista,t,d,k,v)
def golpe(t,ks=(38,50,57,62,65),v=112): acorde(t,.35,ks,v,"metal"); n("timp",t,.8,38,118); n("bat",t,.1,36,112); n("bat",t,1.6,49,82)
def mel(t0,b,L,v,pista):
    for x,d,k in L: n(pista,t0+x*b,d*b*.94,k,v)
# 0 gancho: golpe + cordas correndo desde o primeiro quadro
golpe(0); acorde(0,1.1,(50,57,62,65),86,"trem"); [n("fagote",.3+i*.1,.1,k,70+4*i) for i,k in enumerate((62,61,60,59,58,57))]; golpe(1.07,(34,46,58,62,65))
b=.2143 # 140 bpm em colcheias: perseguição
ost(1.47,3.77,b,(50,57,62,57,50,58,62,58),88,"cordas"); ost(1.47,3.77,b,(38,38,45,38,38,38,46,38),96,"cello"); mel(1.47,b,[(0,2,62),(2,1,64),(3,3,65),(6,1,64),(7,1,62),(8,3,69)],96,"trompa")
for i in range(11): n("bat",1.47+i*b,.1,36 if i%2==0 else 38,(92,62)[i%2]); n("timp",1.47+i*b,.2,38 if i%4 else 45,80)
golpe(3.77,(43,55,58,62,67)); mel(3.77,b,[(0,1,67),(1,1,69),(2,1,70),(3,4,74)],98,"trompa"); acorde(3.8,.9,(55,58,62,67),80,"trem"); golpe(4.67,(38,50,57,62,69)); acorde(4.7,2.0,(38,50,57,62),66); mel(5.0,.24,[(0,1,69),(1,1,65),(2,1,62),(3,3,57)],70,"fagote")
# 6,8 relógio: tique-taque vai falhando e morre em 8,53; silêncio
for t,v in ((6.8,92),(7.2,88),(7.63,80),(8.07,72),(8.53,60)): n("bat",t,.08,76,v)
mel(6.8,.43,[(0,1,62),(1,1,69),(2,1,65),(3,1,62)],78,"pizz"); n("timp",8.53,1.6,38,104); acorde(8.6,2.1,(38,45,50),52,"cello"); mel(9.0,.45,[(0,1,69),(1,1,68),(2,2,65)],58,"glock")
# 10,87 cinco e vinte / o sino espera
tique(10.87,14.9,.433,62); ost(10.87,14.9,.2165,(62,65,69,65,61,64,69,64),64); acorde(10.87,1.95,(38,50,57),62); acorde(12.87,2.0,(34,46,58,62),70); n("sinos",12.95,2,50,64); n("trompa",13.0,1.7,58,74)
# 14,93 força: três puxões, fagote cômico
for t in (15.27,16.4,17.6): golpe(t,(38,45,50),74); n("fagote",t,.7,45,92); mel(t+.05,.12,[(0,1,50),(1,1,51),(2,1,52),(3,1,53),(4,1,54)],72,"cello")
tique(14.93,18.2,.433,56); mel(18.2,.16,[(0,1,57),(1,1,55),(2,1,53),(3,2,50)],78,"fagote"); n("pizz",18.95,.3,38,92)
# 19,27 janela: ideia, altura
tique(19.27,23.2,.433,54); ost(19.27,23.27,.2165,(58,62,65,70,60,64,67,72),70); mel(19.4,.433,[(0,1,65),(1,1,67),(2,2,69),(4,1,70),(5,1,72),(6,2.6,74)],78,"trompa"); acorde(21.0,2.2,(46,58,65,70),66); acorde(21.3,1.9,(74,77),48,"trem")
# 23,27 pulo: rufar e pausa no ar
for i in range(9): n("timp",23.27+i*.105,.12,38,54+i*7)
acorde(23.3,.95,(57,61,64,69),74,"trem"); golpe(24.73); acorde(24.8,1.8,(50,57,62,65),74,"trem"); ost(24.95,26.6,.2165,(38,38,45,38),84,"cello")
# 26,67 range, não desce
acorde(26.67,3.2,(45,57,61),60,"trem"); tique(26.67,30,.433,60); mel(27.3,.3,[(0,1,57),(1,1,58),(2,1,57),(3,1,56),(4,2,57)],76,"fagote"); mel(29.0,.2165,[(0,1,52),(1,1,50),(2,1,49),(3,1,45)],80,"pizz")
# 30 balança: sobe a cada vaivém
for i,(t,k) in enumerate(((30,50),(30.45,52),(30.9,53),(31.35,57))): ost(t,t+.45,.1125,(k,k+7,k+12,k+7),78+i*9,"cordas"); n("timp",t,.3,38,84+i*9); acorde(t,.4,(k,k+7),72+i*10,"trompa")
golpe(31.93,(45,57,61,64,69),118); golpe(32.53,(45,57,61,64,69),118); n("sinos",32.55,1,69,60)
# 33,33 o sino toca: ré maior aberto, melodia larga
for t,ac in ((33.33,(38,50,57,62,66)),(34.43,(43,55,59,62,67)),(35.17,(45,57,61,64,69)),(35.9,(47,54,59,62,66)),(36.63,(43,55,59,62,67))): acorde(t,.95,ac,92); acorde(t,.9,ac[2:],76,"trompa"); n("timp",t,.6,38,96)
for t in (34.43,35.17,35.9,36.63): n("sinos",t,2.2,62,104); n("bat",t,1.5,49,60)
mel(34.43,.367,[(0,1,74),(1,1,78),(2,2,81),(4,1,79),(5,1,78),(6,1.2,76)],88,"cordas")
acorde(37.07,2.5,(43,55,59,62,71),74); mel(37.1,.433,[(0,1,83),(1,1,81),(2,1,78),(3,3,74)],66,"glock"); acorde(37.1,2.4,(74,78),54,"trem"); n("sinos",37.4,2,62,70)
# 39,73 alívio; treme; volta ao gancho
mel(39.73,.3,[(0,1,69),(1,1,66),(2,2,62)],66,"pizz"); acorde(39.75,1.2,(50,57,62,66),56); acorde(41.0,1.4,(38,39,45),84,"trem")
for i in range(13): n("timp",41.0+i*.107,.12,38,52+i*3)
tique(42.4,44.7,.2165,74); ost(42.4,44.75,.2165,(50,53,57,53,51,54,57,54),80); [n("cello",42.4+i*.433,.4,38+(i>2)+(i>4),82+i*5) for i in range(6)]
for i in range(12): n("trem",43.6+i*.112,.12,57+i,56+i*4)
M=0
for p,(_,g,pan) in F.I.items():
    x=F.toca(p); a_=np.abs(x).max(1)>.004; r=np.sqrt((x[a_]**2).mean()); x*=.09/r*g; M=M+x*np.array([min(1,1-pan),min(1,1+pan)])
M/=np.abs(M).max(); M=np.tanh(M*2.1)/np.tanh(2.1)*.89; M=M[:int(45.0*SR)]; os.makedirs(T,exist_ok=True)
w=wave.open(T+"roda.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M*32767).astype("<i2").tobytes()); w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i",T+"roda.wav","-af","highpass=f=38,equalizer=f=300:t=q:w=1:g=-1.5","-b:a","256k","audio/metodo/roda_mus.mp3"],check=True)
print("nível:"," ".join(f"{20*np.log10(np.sqrt((M[i*SR:(i+1)*SR]**2).mean())+1e-9):.0f}" for i in range(45)))
