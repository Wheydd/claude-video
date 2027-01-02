# Trilha e efeitos do teste, tudo sintetizado (sem custo). python3 som.py saida.wav
import numpy as np, sys, wave
from scipy.signal import butter, sosfilt
SR=48000; D=16.0; n=int(SR*D); L=np.zeros(n); Rr=np.zeros(n); rng=np.random.default_rng(3)
def put(x,t,g=1,pan=0):
    i=int(t*SR); x=x[:max(0,n-i)]; L[i:i+len(x)]+=x*g*np.sqrt((1-pan)/2)*1.4; Rr[i:i+len(x)]+=x*g*np.sqrt((1+pan)/2)*1.4
T=lambda d: np.arange(int(d*SR))/SR
fz=lambda m:440*2**((m-69)/12)
def band(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def pizz(m,d=.45): t=T(d); f=fz(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+4*k))/k**1.3 for k in range(1,7))*np.minimum(1,t*400)
def baixo(m,d=.4): t=T(d); f=fz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*6)*np.minimum(1,t*200)
def marimba(m,d=.6): t=T(d); f=fz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.3*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22))*np.minimum(1,t*600)
def ruido(d,a,b,atk=.01,dec=8): t=T(d); return band(rng.standard_normal(len(t)),a,b)*np.minimum(1,t/atk)*np.exp(-t*dec)
def vento(d,a,b): t=T(d); return band(rng.standard_normal(len(t)),a,b)*np.sin(np.pi*t/d)**2
B=.5/1.0*.96  # colcheias em ~0,24
sala=8.0/1.0
# musica: menor e furtiva (noite) -> maior e saltitante (dia) -> aberta (morro)
s=.25; k=0; t=0
noite=[45,None,52,None,57,52,None,56, 45,None,52,None,60,57,56,None]
dia=[[48,55,64,67],[45,52,60,64],[41,48,57,60],[43,50,59,62]]
while t<15.5:
    if t<4.6:
        m=noite[k%16]
        if m: put(pizz(m+12),t,.16,-.2); 
        if k%4==0: put(baixo(33 if k%16<8 else 32),t,.34)
        if k%2: put(ruido(.05,5000,11000,.002,60),t,.05,.3)
    elif t<10.7:
        c=dia[((k-19)//8)%4]
        if k%4==0: put(baixo(c[0]-12),t,.34)
        if k%4==2: [put(pizz(m,.25),t,.075,.2) for m in c[1:]]
        put(marimba([72,76,79,76,74,72,79,84][k%8]+(0 if (k//8)%2 else -3)),t,.085,-.25)
        if k%4==2: put(ruido(.09,1500,7000,.002,38),t,.09)
    else:
        c=dia[((k-43)//8)%4]
        if k%2==0: put(baixo(c[0]-12),t,.3)
        [put(pizz(m,.3),t,.06,(-1)**k*.3) for m in c[1:]]
        put(marimba([84,None,83,79,76,None,79,81][k%8] or 76),t,.09)
        if k%4==2: put(ruido(.09,1500,7000,.002,38),t,.1)
    k+=1; t=k*s
# grilos na noite
for i in range(9):
    tt=T(.16); put(np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*38*tt)>0)*np.sin(np.pi*tt/.16),.15+i*.5,.022,.6)
F=lambda f:f/30
for f in (13,27,41,55): put(ruido(.12,90,500,.004,30),F(f),.5,.3)                    # passos de ponta de pe
put(vento(1.1,300,1800),F(76),.28)                                                    # mergulho da camera
t2=T(.12); put(np.sin(2*np.pi*(300+2600*t2)*t2)*np.exp(-t2*18),F(110),.3)              # pega
t2=T(.3); put(np.sin(2*np.pi*(420+1500*t2)*t2)*np.exp(-t2*9),F(120),.24)               # leva embora
put(vento(.7,400,2600),F(152),.2)
for f in (192,204,216): put(ruido(.05,1200,5000,.003,55),F(f),.16,-.2)                 # coca a cabeca
t2=T(.35); put(np.sin(2*np.pi*(260+1100*t2)*t2)*np.exp(-t2*6),F(220),.26)              # espanto
for f in (240,): 
    tt=T(.7); put((np.sin(2*np.pi*440*tt)+np.sin(2*np.pi*480*tt))*(np.sin(2*np.pi*20*tt)*.4+.6)*np.exp(-tt*3),F(f),.1,.3)
for i,f in enumerate((294,300,306,312)):                                               # HA! no telefone
    for j in range(2):
        tt=T(.12); fr=330-40*j; x=sum(np.sin(2*np.pi*fr*h*tt)/h for h in range(1,14))*np.sin(np.pi*tt/.12); put(band(x,700,2800),F(f)+j*.1,.2,.35)
put(vento(.9,200,1600),F(320),.26)
for i in range(16):                                                                    # carroca rangendo
    tt=T(.16); fr=520+rng.random()*160; put(band(np.sign(np.sin(2*np.pi*(fr*tt+25*np.sin(tt*30)))),500,2500)*np.sin(np.pi*tt/.16),F(330)+i*.29,.02,-.4); put(ruido(.08,120,700,.003,34),F(334)+i*.29,.22,-.3)
put(marimba(96,.9),F(424),.16); put(marimba(91,.9),F(424)+.05,.1)                      # brilho do sorriso
put(vento(.8,200,1500),F(456),.26)
x=np.stack([L,Rr],1); e=int(.15*SR); x[-e:]*=np.linspace(1,.0,e)[:,None]; x=np.tanh(x*1.5); x*=.8/np.abs(x).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
