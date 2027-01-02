# TRILHA do filme `vidro`, composta aqui (0 crédito): conto de oficina em ré (pizzicato, celesta, clarinete, cordas, trompas), banco FluidR3 GM (MIT; apt install fluidsynth fluid-soundfont-gm). Seções nos segundos da prévia; ajustar com a voz.
import mido,subprocess,os,random,numpy as np,wave
random.seed(11); A=os.path.dirname(os.path.abspath(__file__)); T="/tmp/vidro_trilha/"; os.makedirs(T,exist_ok=True); FIM=52.4; SR=48000
E={}
# tempos escritos na prévia muda -> tempos da voz (dubla.py): cada seção vai inteira para o lugar dela, com um andamento só
import json; J=json.load(open(A+"/audio/metodo/vidro_ritmo.json")); RA,RB=np.array(J["RIT"]).T; FIM=J["N"]/30; SEC=[0,5.6,8.4,10.05,20.2,24,26.7,28.5,29.8,33.4,35.5,37.6,41.45,42.65,44.75,46.1,48.05,50.5,52.4]; SV=[float(np.interp(x*30,RA,RB))/30 for x in SEC]; tv=lambda t:float(np.interp(t,SEC,SV))
def n(p,t,d,k,v): a_=tv(t); d=max(.04,tv(t+d)-a_ if t+d<52.4 else d); E.setdefault(p,[]).append((max(0,a_+random.gauss(0,.005)),d,k,int(max(1,min(127,v+random.gauss(0,4))))))
def ac(p,t,d,K,v):
    for k in K: n(p,t,d,k,v)
def mel(p,t0,b,L,v):
    for x,d,k in L: n(p,t0+x*b,d*b*.95,k,v)
def pizz(t0,b,acs,v=70,p="pizz"): # baixo no tempo, acorde no contratempo
    for i,(B,K) in enumerate(acs):
        t=t0+i*2*b; n("cbaixo",t,b*.8,B,v+16); ac(p,t+b*.5,b*.3,K,v-8); n("cbaixo",t+b,b*.8,B+7 if B<43 else B-5,v+4); ac(p,t+b*1.5,b*.3,K,v-10)
def arp(p,t0,d,K,s,v,dv=0):
    m=int(d/s)
    for i in range(m): n(p,t0+i*s,s*2.2,K[i%len(K)],v+dv*i/m)
def sobe(t0,t1,K,v0,v1,p="cordas"): # cordas que crescem em camadas
    m=4
    for j in range(m): ac(p,t0+(t1-t0)*j/m,(t1-t0)/m+.05,K,v0+(v1-v0)*j/(m-1))
def golpe(t,K,v=100,d=.7): ac("trompa",t,d,K,v); n("timp",t,d,K[0]-12 if K[0]>45 else K[0],v+6); n("bat",t,1.2,49,v-14)
Dm=[62,65,69]; Bb=[62,65,70]; Gm=[62,67,70]; A7=[61,64,67]; F=[60,65,69]; C=[60,64,67]; D=[62,66,69]; G=[62,67,71]; Bm=[62,66,71]; Em=[59,64,67]; A_=[61,64,69]
# A 0–8,4: areia que cai (celesta descendo), pizzicato curioso; 5,6 entra no fogo
for i,k in enumerate((98,93,89,86,81,77,74,69,65,62)): n("cel",.12+i*.10,.5,k,84-i*2)
b=.30; pizz(1.4,b,[(38,Dm),(38,Dm),(34,Bb),(36,C),(38,Dm),(38,Dm),(33,A7)])
mel("clar",1.4,b,[(0,1,74),(1,.5,77),(1.5,.5,76),(2,1,74),(3,1,69),(4,1,70),(5,.5,74),(5.5,.5,72),(6,2,76),(8,1,74),(9,.5,77),(9.5,.5,76),(10,1,81),(11,1,77)],82)
sobe(5.0,7.2,[50,57,62,65],44,92); arp("cel",5.6,1.7,[74,77,81,86],.11,60,20); golpe(7.2,[50,57,62,65],92,1.1); arp("harpa",7.25,1.0,[62,65,69,74,77,81,86,89],.09,78)
# B 8,4–20: oficina antiga, valsinha de sanfona
mel("fag",8.5,.3,[(0,.5,50),(1,.5,53),(2,.5,52),(3,1.3,49)],86)
b=.335
for i,(B,K) in enumerate([(43,G),(43,G),(38,D),(38,D),(40,Em),(36,[60,64,67]),(38,D),(38,D),(43,G),(36,[60,64,67]),(38,D)]):
    t=10+i*3*b*.9
    n("cbaixo",t,b,B,88); ac("sanf",t+b*.9,b*.45,K,58); ac("sanf",t+b*1.8,b*.45,K,54)
mel("clar",10,b*.9,[(0,2,74),(2,1,71),(3,2,74),(5,1,79),(6,2,78),(8,1,74),(9,3,69),(12,1.5,71),(13.5,1.5,74),(15,2,76),(17,1,79),(18,3,78),(21,2,74),(23,1,78),(24,3,79),(27,1.5,83),(28.5,1.5,79),(30,2.6,81)],90)
arp("harpa",18.35,1.6,[62,66,69,74,78,81],.11,66,14)
# C 20,2–24: trabalhão (fagote arrastado)
mel("fag",20.25,.42,[(0,.9,50),(1,.9,49),(2,.9,48),(3,.9,47),(4,.45,46),(4.5,.45,45),(5,.9,46),(6,.9,45),(7,1.4,38)],98)
for i in range(8): ac("pizz",20.46+i*.42,.15,[57,62] if i%2==0 else [57,61],58)
# D 24–29,6: ideia de maluco, tremolo que sobe; 28,5 derrama
mel("cel",24.1,.28,[(0,1,81),(1,1,80),(2,1,81),(3,2,88),(5,1,86)],78); mel("fag",25.9,.19,[(0,.8,57),(1,.8,56),(2,.8,57),(3,1.4,50)],82)
for i,K in enumerate(([50,57],[51,58],[53,60],[55,62],[57,64])): ac("trem",26.7+i*.36,.40,K,44+i*12)
golpe(28.55,[45,52,57,61,64],110,1.0); n("bat",28.55,1,57,92); ac("trem",29.0,.75,[57,61,64,69],70)
# E 29,8–33,4: BOIA: tudo abre em ré maior
ac("cordas",29.85,1.7,[50,57,62,66,69,74],92); ac("coro",29.85,1.7,[62,66,69],74); ac("cordas",31.55,.95,[43,55,59,62,67,71],86); ac("coro",31.55,.95,[62,67,71],70); ac("cordas",32.5,1.0,[50,57,62,66,74],82); ac("coro",32.5,1.0,[62,66,69],66)
mel("trompa",29.85,.425,[(0,2,69),(2,1,74),(3,1,78),(4,1.5,76),(5.5,.5,74),(6,2.2,74)],88); arp("harpa",29.85,3.4,[62,66,69,74,78,81,86,81,78,74,69,66],.106,72)
# F 33,4–37,6: sete anos (relógio), e racha
for i in range(7): n("bloco",33.4+i*.3,.1,76,96); n("bloco",33.55+i*.3,.1,77,70); n("pizz",33.4+i*.3,.25,(50,52,53,55,57,58,61)[i],88); n("pizz",33.4+i*.3,.25,(62,64,65,67,69,70,73)[i],76)
ac("trem",35.55,1.34,[62,65,68],60); golpe(36.91,[44,50,56,59],104,.5); mel("clar",37.15,.13,[(0,1,65),(1,1,64),(2,1.4,62)],66)
# G 37,7–41,45: o túnel, galope que clareia
b=.235
for i in range(16):
    K=[Dm,Dm,Bb,F,C,D,G,A_][i//2]; B=[38,38,34,41,36,38,43,45][i//2]; t=37.66+i*b; n("cbaixo",t,b*.8,B,84+i); n("timp",t,.15,B,48+i*2); arp("violino",t,b,[K[0]+12,K[1]+12,K[2]+12,K[1]+12],b/4,58+i*2)
sobe(39.5,41.45,[57,61,64,69],48,96); arp("harpa",40.7,.8,[57,61,64,69,73,76,81,85,88,93],.08,82)
# H 41,45–42,6: perfeita
ac("cordas",41.45,1.1,[50,57,62,66,69],80); mel("cel",41.5,.12,[(0,2,86),(1,2,90),(2,2,93),(3,4,98)],92)
# I 42,65–46,1: pé ante pé… tropeço… câmera lenta
mel("pizz",42.68,.30,[(0,.4,50),(1,.4,57),(2,.4,53),(3,.4,57),(4,.4,51),(5,.4,58),(6,.4,54)],84); mel("fag",42.83,.30,[(0,.4,62),(2,.4,65),(4,.4,63),(6,.3,66)],68)
n("bat",44.78,.2,36,110); mel("clar",44.8,.045,[(i,1.2,86-i*2) for i in range(7)],92); ac("trem",45.1,1.0,[74,75,80],58); mel("cel",45.12,.24,[(0,1,92),(1,1,91),(2,1,92),(3,1,91)],60)
golpe(46.13,[38,44,50,56],112,.35)
# silêncio 46,5–47,7; fagote sem graça
mel("fag",47.0,.28,[(0,.7,53),(1,1.5,50)],78)
# J 48,05–50,5: volta pro fogo, renasce
arp("violino",48.05,1.3,[62,65,69,74],.09,60,24); sobe(48.1,49.35,[50,57,62,65],52,90); sobe(49.35,50.5,[57,61,64,69],70,108); arp("harpa",49.5,1.0,[57,61,64,69,73,76,81,85,88,93],.085,86); ac("trompa",49.4,1.05,[57,64,69],78)
# K 50,5–52,4: a janela, e o tema chama o começo
ac("cordas",50.5,1.5,[50,57,62,66,69,74],92); ac("coro",50.5,1.3,[62,66,69],72); n("timp",50.5,.8,38,96); mel("cel",50.55,.15,[(0,1,86),(1,1,90),(2,1,93),(3,2,98),(6,1,93),(7,1,95),(8,1,96),(9,2,97)],86); ac("trem",51.7,.68,[57,61,67],54)
I={"cbaixo":(32,.62,0),"pizz":(45,.72,-.15),"clar":(71,.62,.12),"fag":(70,.62,.2),"cel":(8,.50,.3),"harpa":(46,.60,-.3),"cordas":(48,.70,0),"violino":(48,.48,-.25),"trem":(44,.52,.05),"coro":(52,.46,0),"trompa":(60,.58,.2),"sanf":(21,.40,-.2),"timp":(47,.60,.1),"bloco":(115,.30,.2),"bat":(None,.50,0)}
def toca(p):
    m=mido.MidiFile(ticks_per_beat=1000); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=1000000)); ch=9 if p=="bat" else 0
    tr.append(mido.Message("program_change",channel=ch,program=48 if p=="bat" else I[p][0])); tr.append(mido.Message("control_change",channel=ch,control=91,value=56)); ev=[]
    for t,d_,k,v in E[p]: ev+=[(round(t*1000),1,k,v),(round((t+d_)*1000),0,k,0)]
    u=0
    for t,o,k,v in sorted(ev): tr.append(mido.Message("note_on" if o else "note_off",channel=ch,note=k,velocity=v,time=t-u)); u=t
    m.save(T+p+".mid"); subprocess.run(["fluidsynth","-ni","-q","-g","0.6","-r",str(SR),"-o","synth.reverb.room-size=0.65","-o","synth.reverb.level=0.6","-F",T+p+".wav","/usr/share/sounds/sf2/FluidR3_GM.sf2",T+p+".mid"],check=True,capture_output=True)
    w=wave.open(T+p+".wav"); x=np.frombuffer(w.readframes(w.getnframes()),"<i2").reshape(-1,2)/32768; o=np.zeros((int(SR*(FIM+1)),2)); q=min(len(o),len(x)); o[:q]=x[:q]; return o
if __name__=="__main__":
    M=0
    for p,(_,g,pan) in I.items():
        x=toca(p); a_=np.abs(x).max(1)>.004; r=np.sqrt((x[a_]**2).mean()); x*=.09/r*g; M=M+x*np.array([min(1,1-pan),min(1,1+pan)]); print(p,len(E[p]),round(float(r),4))
    M/=np.abs(M).max(); M=np.tanh(M*1.9)/np.tanh(1.9)*.89
    w=wave.open(T+"mix.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M*32767).astype("<i2").tobytes()); w.close()
    subprocess.run(["ffmpeg","-y","-v","error","-i",T+"mix.wav","-af","highpass=f=38,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=8000:t=q:w=.8:g=1.5","-b:a","256k",A+"/audio/metodo/vidro_mus.mp3"],check=True)
    print("nível por s:"," ".join(f"{20*np.log10(np.sqrt((M[i*SR:(i+1)*SR]**2).mean())+1e-9):.0f}" for i in range(int(FIM))))
