# TRILHA do filme `fiscal`, composta aqui (0 crédito): jazz de cassino em dó menor, tocada com o banco FluidR3 GM (licença MIT; apt install fluidsynth fluid-soundfont-gm). Cada seção cai na cena certa (segundos da voz pronta).
import mido,subprocess,os,random,numpy as np,wave
random.seed(7); A=os.path.dirname(os.path.abspath(__file__)); T="/tmp/fiscal_trilha/"; os.makedirs(T,exist_ok=True); FIM=43.6; SR=48000
E={} # pista -> [(ini,dur,nota,vel)]
def n(p,t,d,k,v): E.setdefault(p,[]).append((max(0,t+random.gauss(0,.005)),max(.04,d),k,int(max(1,min(127,v+random.gauss(0,4))))))
class Sec: # seção: começo em segundos, batidas por minuto, suíngue nas colcheias
    def __init__(s,t0,bpm,sw=.64): s.t0=t0; s.b=60/bpm; s.sw=sw
    def t(s,x): i=int(x//1); f=x-i; f=f/.5*s.sw if f<=.5 else s.sw+(f-.5)/.5*(1-s.sw); return s.t0+(i+f)*s.b
    def mel(s,p,L,v=84,tr=0,leg=.92):
        for x,d,k in L: n(p,s.t(x),(s.t(x+d)-s.t(x))*leg,k+tr,v+(6 if x%1==0 else -2))
    def baixo(s,L,b0=0,v=92):
        for i,k in enumerate(L):
            if k: n("baixo",s.t(b0+i),s.b*.9,k,v+(5 if i%2==0 else 0))
    def bat(s,b0,nb,cheio=1,v=1.):
        for i in range(nb):
            x=b0+i; n("bat",s.t(x),.1,51,(66 if i%2==0 else 78)*v)
            if i%2==1: n("bat",s.t(x+.5),.1,51,54*v); n("bat",s.t(x),.1,44,74*v)
            if cheio: n("bat",s.t(x),.1,36,(58 if i%4==0 else 36)*v)
            if cheio and i%2==1: n("bat",s.t(x),.1,38,50*v)
            if cheio and i%4==2 and random.random()<.7: n("bat",s.t(x+.5),.1,38,34*v)
    def estalo(s,b0,nb,v=92):
        for i in range(nb):
            if i%2==1: n("bat",s.t(b0+i),.1,37,v); n("bat",s.t(b0+i),.1,39,v*.42)
    def piano(s,ac,L,v=62):
        for x in L:
            for k in ac: n("piano",s.t(x),s.b*.34,k,v)
def metais(t,ac,d=.16,v=104):
    for k in ac: n("trom" if k<62 else "trump",t,d,k,v)
    n("bat",t,.1,36,92)
Cm=[58,62,63,67]; G7=[59,63,65,68]; F7=[57,62,63,67]; Ab=[56,60,66,70]; Fm=[56,60,63,67]; CM=[48,55,60,64,67,72,76,79]; HIT=[48,55,58,63,67,72,75]
# A 0,0 gancho: pancada, baixo sozinho e estalo; moeda por moeda, sobe até o prêmio
a=Sec(0,124.8); metais(0,HIT,.22,112); n("bat",0,1.5,49,84)
a.mel("baixo",[(0,1,36),(1,.5,39),(1.5,.5,41),(2,.5,42),(2.5,.5,41),(3,.5,39),(3.5,.5,34),(4,1,36),(5,.5,39),(5.5,.5,41),(6,.5,42),(6.5,.5,43),(7,1,46),(8,.5,36),(8.5,.5,36),(9,.5,39),(9.5,.5,39),(10,.5,41),(10.5,.5,42),(11,.4,43)],98)
a.estalo(0,8); a.mel("vibra",[(1.5,.4,75),(2,1.4,74),(5.5,.4,75),(6,.5,77),(6.5,1,78)],66)
for i in range(13): n("bat",a.t(8)+i*.115,.08,38,26+i*6)
a.mel("trump",[(9,.3,67),(9.5,.3,70),(10,.3,72),(10.5,.3,75)],74); metais(5.40,[48,55,60,64,67,72,76],.34,112); n("bat",5.40,1,49,88)
for i,k in enumerate((84,88,91,96,100)): n("glock",5.42+i*.05,.5,k,70)
# B 5,77 quem criou a senha / cidade: tema de mistério, surdina + vibrafone, conjunto entrando
b=Sec(5.77,122.8); M1=[(.5,.5,67),(1,.5,72),(1.5,.5,75),(2,1.2,74),(3.5,.5,72),(4,1.5,71),(6,.5,67),(6.5,.5,68),(7,.9,67)]; M2=[(8.5,.5,67),(9,.5,72),(9.5,.5,75),(10,1,79),(11,.5,78),(11.5,.5,77),(12,.5,75),(12.5,.5,74),(13,.5,72),(13.5,1,71),(15,.8,67)]
b.mel("surdina",M1,86); b.mel("vibra",M1,54,12); b.baixo([36,39,43,42,43,41,38,35,36,38,39,40,44,42,43,35]); b.estalo(0,7,80); b.bat(0,7,0,.75)
n("bat",b.t(7),1,49,74); b.mel("sax",M2,92); b.mel("surdina",M2,58,12); b.bat(7,9,1,1); b.piano(Cm,[.5,3.5]); b.piano(G7,[5.5,7.5]); b.piano(Cm,[8.5,10]); b.piano(F7,[11.5]); b.piano(Ab,[12.5]); b.piano(G7,[14,15.5])
for x,ac in ((9.5,HIT),(15,[47,53,59,65,68])): metais(b.t(x),ac,.13,76)
# C 13,59 o segredo: sax responde; 21,4 quebra, baixo sobe de meio em meio tom e PARA antes do "ELE"
c=Sec(13.59,122.8); S=[(0,1,68),(1,.5,67),(1.5,.5,65),(2,1,63),(3.5,.5,60),(4,.5,62),(4.5,.5,63),(5,.5,65),(5.5,1.6,67),(8.5,.5,68),(9,.5,67),(9.5,.5,65),(10,.5,63),(10.5,.5,62),(11,.8,60),(12,1,59),(13,.5,62),(13.5,.5,65),(14,1.2,68),(15.5,.5,67)]
c.mel("sax",S,86); c.baixo([41,43,44,45,46,38,36,39,44,43,42,41,43,41,38,35]); c.bat(0,16,1,.95); c.piano(Fm,[.5,2.5]); c.piano(Cm,[5.5,7]); c.piano(Ab,[8.5,10.5]); c.piano(G7,[12.5,14.5]); c.mel("vibra",[(6.5,.5,79),(7,.9,75),(11.5,.5,72)],60)
for x in (7.5,15.5): metais(c.t(x),[55,58,63,67],.12,72)
c.mel("baixo",[(16,.9,43),(17,.9,44),(18,.9,45),(19,.8,46)],100)
for k in (55,59,65): n("tremolo",c.t(16),c.t(20)-c.t(16),k,58)
for i in range(4): n("bat",c.t(16+i),.1,44,70+i*6)
metais(23.84,[36,43,48,54,60,63,66,72],.42,120); n("bat",23.84,1.6,49,104); n("timp",23.84,.8,36,112)
# D 24,5 ganância: um tom acima, metais no contratempo; 28,5 rufo que sobe até os cem mil
d=Sec(24.5,119); d.baixo([38,41,45,44,45,43,40,37],0,98); d.bat(0,8,1,1.05); d.piano([x+2 for x in Cm],[.5,2.5]); d.piano([x+2 for x in G7],[4.5,6.5]); d.mel("sax",[(.5,.5,69),(1,.5,74),(1.5,.5,77),(2,1,76),(3.5,.5,74),(4,.5,73),(4.5,.5,76),(5,.5,79),(5.5,.5,82),(6,1.5,81)],94)
for x in (1.5,3,5.5,7): metais(d.t(x),[50,57,60,65,69] if x<4 else [49,55,61,67,70],.12,80)
for i in range(26): n("bat",d.t(8)+i*(30.5-d.t(8))/26,.07,38,24+i*3)
d.mel("baixo",[(8+i*.5,.45,43+i//2) for i in range(8)],96,leg=.8)
for i,k in enumerate((59,62,65,68)): n("tremolo",d.t(8+i),30.5-d.t(8+i),k,54+i*10)
# E 30,55 CEM MIL: fanfarra em dó maior
for t,du,v in ((30.55,.12,104),(30.78,.12,100),(31.0,.12,106),(31.24,.72,118)): metais(t,CM,du,v)
n("bat",30.55,1,49,100); n("bat",31.24,1,57,104); n("timp",30.55,.3,36,100); n("timp",31.24,.7,36,110)
for i in range(16): n("glock",30.6+i*.085,.4,(84,88,91,96)[i%4]+(0 if i<8 else 3 if i%4==9 else 0),62)
for i in range(6): n("bat",31.24+i*.12,.1,38,70-i*6)
# F 32,16 não paga / trava / polícia: perseguição, baixo em colcheia e tímpano
metais(32.16,[36,42,48,51],.5,104); n("timp",32.16,.8,36,104)
f=Sec(32.16,127.7,.5); R=[36,36,39,36,42,41,39,36]
for i in range(24): n("baixo",f.t(i/2),f.b*.4,R[i%8]+(0 if i<8 else 1 if i<16 else 2),88+(10 if i%4==0 else 0))
for k,t0,t1 in ((60,32.4,34.5),(63,32.4,34.5),(61,34.5,35.9),(64,34.5,35.9),(67,34.5,35.9),(62,35.9,37.2),(65,35.9,37.2),(68,35.9,37.2)): n("tremolo",t0,t1-t0,k,70)
for i in range(4,22): n("bat",f.t(i/2),.06,42,52+(18 if i%2==0 else 0)); i%4==2 and n("bat",f.t(i/2),.1,38,70)
metais(33.86,[36,43,49,54,60,66],.3,116); n("bat",33.86,1,49,92); n("timp",33.86,.6,37,112)
for t,ac in ((34.62,[49,56,61,64,67]),(34.9,[49,56,61,64,67]),(35.88,[50,57,62,65,68,74])): metais(t,ac,.13,98)
for i,k in enumerate((74,73,72,71)): metais(36.8+i*.2,[k-24,k-12,k-6,k],.15,88+i*6)
# G 37,8 sete anos: clarinete sozinho, lento
n("timp",37.8,1,36,84); n("baixo",37.8,1.5,36,88); n("baixo",39.3,.85,44,82); n("baixo",40.15,.8,43,82)
for t,du,k in ((37.9,.55,67),(38.45,.28,63),(38.73,.28,62),(39.0,.3,60),(39.34,.5,68),(39.86,.28,67),(40.14,.28,65),(40.42,.55,62)): n("clar",t,du*.95,k,84)
for t,ac in ((37.85,(60,63,67)),(39.3,(60,63,66)),(40.15,(59,65,68))):
    for k in ac: n("vibra",t,1.2,k,50)
# H 41,0 volta do baixo com estalo: emenda com o começo
h=Sec(41.0,124.8); h.mel("baixo",[(0,1,36),(1,.5,39),(1.5,.5,41),(2,.5,42),(2.5,.5,41),(3,.5,39),(3.5,.5,38),(4,.8,43),(5,.3,35)],98); h.estalo(0,5); h.mel("vibra",[(1.5,.4,75),(2,1.2,74)],66); h.mel("surdina",[(3.5,.4,67),(4,.9,71)],84)
# ---------- tocar cada pista e mixar ----------
I={"baixo":(32,.95,0),"bat":(None,.80,.05),"vibra":(11,.62,-.35),"surdina":(59,.62,.25),"sax":(66,.66,-.18),"trump":(56,.44,.30),"trom":(57,.50,-.30),"piano":(0,.50,-.28),"glock":(9,.34,.35),"tremolo":(44,.48,0),"timp":(47,.62,.1),"clar":(71,.66,.12)}
def toca(p):
    m=mido.MidiFile(ticks_per_beat=1000); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=1000000)); ch=9 if p=="bat" else 0
    tr.append(mido.Message("program_change",channel=ch,program=32 if p=="bat" else I[p][0])); tr.append(mido.Message("control_change",channel=ch,control=91,value=46)); ev=[]
    for t,d_,k,v in E[p]: ev+=[(round(t*1000),1,k,v),(round((t+d_)*1000),0,k,0)]
    u=0
    for t,o,k,v in sorted(ev): tr.append(mido.Message("note_on" if o else "note_off",channel=ch,note=k,velocity=v,time=t-u)); u=t
    m.save(T+p+".mid"); subprocess.run(["fluidsynth","-ni","-q","-g","0.6","-r",str(SR),"-o","synth.reverb.room-size=0.55","-o","synth.reverb.level=0.5","-F",T+p+".wav","/usr/share/sounds/sf2/FluidR3_GM.sf2",T+p+".mid"],check=True,capture_output=True)
    w=wave.open(T+p+".wav"); x=np.frombuffer(w.readframes(w.getnframes()),"<i2").reshape(-1,2)/32768; o=np.zeros((int(SR*(FIM+1)),2)); q=min(len(o),len(x)); o[:q]=x[:q]; return o
if __name__=="__main__":
    M=0
    for p,(_,g,pan) in I.items():
        x=toca(p); a_=np.abs(x).max(1)>.004; r=np.sqrt((x[a_]**2).mean()); x*=.09/r*g; M=M+x*np.array([min(1,1-pan),min(1,1+pan)]); print(p,len(E[p]),round(float(r),4))
    M/=np.abs(M).max(); M=np.tanh(M*1.9)/np.tanh(1.9)*.89
    w=wave.open(T+"mix.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M*32767).astype("<i2").tobytes()); w.close()
    subprocess.run(["ffmpeg","-y","-v","error","-i",T+"mix.wav","-af","highpass=f=38,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=8000:t=q:w=.8:g=1.5","-b:a","256k",A+"/audio/metodo/fiscal_mus.mp3"],check=True)
    print("nível por s:"," ".join(f"{20*np.log10(np.sqrt((M[i*SR:(i+1)*SR]**2).mean())+1e-9):.0f}" for i in range(44)))
