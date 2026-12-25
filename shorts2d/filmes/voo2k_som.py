# mixagem do homem do avião 2K: narração (Paulo) + trecho ainda não usado da música da Torre (já paga, 120 BPM) + efeitos por código (motor de torre/torre_som.py). saída ~/canal/web3/f_voo2k/mix.wav
import os, sys, subprocess, wave, numpy as np
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A,A+"/../torre"]; import torre_som as E
V=A+"/audio/"; B=os.path.expanduser("~/canal/web3/f_voo2k/"); os.makedirs(B,exist_ok=True); SR=48000; D=49.0; n=int(SR*D); db=lambda x:10**(x/20); assert E.SR==SR
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"f4").reshape(-1,2).astype(float)
tt=np.arange(n)/SR; voz=np.zeros((n,2)); v=load(V+"voo2k.mp3")[:n]; voz[:len(v)]=v; voz*=np.interp(tt,[26.6,26.75,31.0,31.3],[1,1.3,1.3,1])[:,None]; act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean())
# música: 0-27,97 = 42,03-70,0; salta 3 compassos (76,0): respiro vazio no sussurro, silêncio em 31,0 e ataque em 31,97, no "PULA!"
M=load(V+"torre2k_mus.mp3"); J=27.97; mus=np.zeros((n,2)); k=int(.02*SR); j=int(J*SR); a=M[int(42.03*SR):][:j+k].copy(); b=M[int((76-.02)*SR):][:n-j+k].copy(); a[-2*k:]*=np.linspace(1,0,2*k)[:,None]**.5; b[:2*k]*=np.linspace(0,1,2*k)[:,None]**.5; mus[:j+k]+=a; mus[j-k:]+=b
mus[:200]*=np.linspace(0,1,200)[:,None]; mus[-200:]*=np.linspace(1,0,200)[:,None]
mus*=db(np.interp(tt,[26.4,26.9,31.3,31.7,33.2,33.6,36.8,37.2],[0,-3,-3,1,1,-3,-3,0]))[:,None]
mus*=rv*db(-16.5)/np.sqrt((mus[:int(12*SR)]**2).mean()); env=np.convolve(np.abs(voz).max(1)[::48],np.ones(120)/120,"same"); env=np.repeat(np.clip(env/(rv*.5),0,1),48)[:n]; mus*=(1.5-.5*env)[:,None]
t=lambda T,nome,g,d=16:(T-d/2,nome,g,0.0,d)   # transição centrada na emenda
C=[(0,"chuva",.2,0,166),(0,"vento",.3,0,170),(44,"mergulho",.5,0,18),(60,"tecido",.3,.1,16),
 t(163,"dourado",.24,22),(170,"salao",.1,0,350),(236,"xicara",.13,.4),(300,"tecido",.2,0,14),t(360,"dourado",.2,18),(392,"papel",.4,.1,10),(440,"papel",.45,.2,14),(470,"ideia",.12,.2),(496,"papel",.4,0,10),(504,"carimbo",.5,0),
 t(524,"varre_papel",.4),(540,"rangido",.2,.2,20),(572,"placa",.16,.2),(580,"sininho",.14,-.3),(618,"sininho",.14,.3),(620,"tecido",.24,.3,16),t(645,"tunel",.4),(645,"chuva",.24,0,34),(679,"chuva",.07,0,70),(749,"chuva",.24,0,56),(662,"rangido",.24,0,14),(686,"tecido",.22,0,12),(650,"vento",.16,0,100),(700,"passos_leves",.14,.3,44),t(750,"avanco",.5,20),(752,"vento",.4,0,54),
 t(803,"tunel",.5),(835,"rangido",.45,0,40),(842,"vento",.26,0,120),(860,"papel",.26,-.4,10),(884,"papel",.24,.4,10),(908,"tecido",.24,0,14),(954,"mergulho",.8,0,20),(960,"vento",.5,0,44),
 t(1000,"vapor",.24),(1002,"vento",.14,0,112),(1030,"passos",.18,-.3,50),t(1050,"facho",.24,18),t(1116,"dourado",.3,20),(1116,"mar",.2,0,178),(1146,"papel_molhado",.24,0,12),(1176,"papel_molhado",.24,0,12),(1204,"ideia",.2,.1),(1212,"papel",.3,.1,12),(1230,"brilho",.14,.2,50),
 t(1293,"varre_papel",.36),(1306,"papel",.4,-.1,10),(1333,"carimbo",1.1,.05),t(1358,"tunel",.4),(1360,"chuva",.12,0,56),(1376,"xicara",.13,-.4),(1392,"tecido",.24,.1,14),(1412,"avanco",.4,0,50),(1420,"chuva",.2,0,50),(1420,"vento",.26,0,50)]
E.CUES=C; E.N=n; E.TECLAS=[]; E.VOL_TECLAS=0; X=E.efeitos(); X[:len(X)-n]+=X[n:]; vp=np.percentile(np.abs(voz[act]),99.5); fx=X[:n]*vp
mix=voz+mus+fx; mix=mix/np.abs(mix).max()*.97 if np.abs(mix).max()>.97 else mix
raw=B+"raw.wav"; w=wave.open(raw,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i",raw,"-af","volume=3dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",str(D),B+"mix.wav"],check=True)
q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9); P=[0,163,360,524,645,803,930,959,1000,1116,1293,1358,1470]
[print(f"{a/30:5.1f} voz {q(a/30,b/30,voz):6.1f} musica {q(a/30,b/30,mus):6.1f} fx {q(a/30,b/30,fx):6.1f}") for a,b in zip(P,P[1:])]
