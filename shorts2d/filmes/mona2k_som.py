# mixagem da Mona Lisa 2K: narração (Paulo) + música própria (120 BPM; a parada dela casa com "Resultado? … CADEIA!") + efeitos por código (motor de torre/torre_som.py). saída ~/canal/web3/f_mona2k/mix.wav
import os, sys, subprocess, wave, numpy as np
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+"/../torre"]; import torre_som as E
V=A+"/audio/"; B=os.path.expanduser("~/canal/web3/f_mona2k/"); os.makedirs(B,exist_ok=True); SR=48000; D=1478/30; n=int(SR*D); db=lambda x:10**(x/20); assert E.SR==SR
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"f4").reshape(-1,2).astype(float)
tt=np.arange(n)/SR; voz=np.zeros((n,2)); v=load(V+"mona2k.mp3")[:n]; voz[:len(v)]=v; voz*=np.interp(tt,[13.2,13.4,18.4,18.7,32.8,33.0,35.3,35.6],[1,1.25,1.25,1,1,1.25,1.25,1])[:,None]; act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean())
# música: 0-39,6 s direto; o silêncio natural (39-41) é encurtado para o ataque de 41,0 cair em 40,25 s, no "CADEIA!"; o fim (50,0 = começo de compasso) emenda no começo
M=load(V+"mona2k_mus.mp3"); mus=np.zeros((n,2)); j=int(39.6*SR); mus[:j]=M[:j]; o=int((39.6+.733)*SR); mus[j:]=M[o:o+n-j]
mus[:200]*=np.linspace(0,1,200)[:,None]; mus[-200:]*=np.linspace(1,0,200)[:,None]
mus*=db(np.interp(tt,[13.2,13.5,18.5,18.8,19.6,19.7,20.15,20.22,32.7,33.0,35.3,35.7],[0,-4,-4,0,0,-30,-30,0,0,-5,-5,0]))[:,None]
mus*=rv*db(-16)/np.sqrt((mus[:int(12*SR)]**2).mean()); env=np.convolve(np.abs(voz).max(1)[::48],np.ones(120)/120,"same"); env=np.repeat(np.clip(env/(rv*.5),0,1),48); env=np.pad(env,(0,max(0,n-len(env))),"edge")[:n]; mus*=(1.5-.5*env)[:,None]
t=lambda T,nome,g,d=16:(T-d/2,nome,g,0.0,d)
C=[(0,"salao",.22,0,150),t(150,"ao_ceu",.26,24),(178,"brilho",.12,0,50),t(209,"tunel",.34),(212,"passos",.24,-.2,185),t(401,"tunel",.3),(414,"placa",.3,.2),(424,"tecido",.24,.2,14),(455,"placa",.26,.3),(462,"rangido",.14,.3,16),(518,"tecido",.4,0,18),t(560,"luar_papel",.34),
 (586,"placa",.3,0),(604,"aperto",.6,0),(612,"corrente",.24,0,16),(622,"passos",.36,-.5,44),t(650,"mergulho",.28,14),(660,"passos",.24,-.4,34),(727,"placa",.26,-.1),(742,"rangido",.5,0,24),t(752,"dourado",.36,24),t(784,"vapor",.3),(788,"passos",.24,.2,44),(840,"ideia",.18,.1),
 t(868,"placa_camera",.3,14),(884,"papel",.24,-.3,10),(918,"papel",.24,-.3,10),(955,"passos",.3,-.5,36),(1008,"rangido",.42,0,26),t(1042,"mergulho",.42,20),(1052,"tecido",.3,-.3,14),(1060,"papel_molhado",.24,.2,12),(1066,"rangido",.3,0,16),(1078,"papel",.3,-.3,8),(1092,"papel",.3,.3,8),(1106,"papel",.3,-.3,8),
 t(1131,"tunel",.36),(1140,"xicara",.14,-.4),(1170,"apito_policia",.12,.4,16),(1206,"corrente",.6,0,18),(1210,"carimbo",.7,0),t(1237,"vapor",.4,20),(1240,"salao",.24,0,238),(1290,"placa",.12,-.5),(1330,"placa",.12,.5),(1402,"sininho",.24,0),t(1456,"ao_ceu",.3,30),(1458,"brilho",.12,0,20)]
E.CUES=C; E.N=n; E.TECLAS=[]; E.VOL_TECLAS=0; X=E.efeitos(); X[:len(X)-n]+=X[n:]; vp=np.percentile(np.abs(voz[act]),99.5); fx=X[:n]*vp
mix=voz+mus+fx; mix=mix/np.abs(mix).max()*.97 if np.abs(mix).max()>.97 else mix
raw=B+"raw.wav"; w=wave.open(raw,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i",raw,"-af","volume=3dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",str(D),B+"mix.wav"],check=True)
q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9); P=[0,209,401,560,592,606,650,784,868,985,1131,1175,1206,1237,1478]
[print(f"{a/30:5.1f} voz {q(a/30,b/30,voz):6.1f} musica {q(a/30,b/30,mus):6.1f} fx {q(a/30,b/30,fx):6.1f}") for a,b in zip(P,P[1:])]
