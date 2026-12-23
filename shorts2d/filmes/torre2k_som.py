# mixagem da Torre 2K: narração (Paulo) + música (56,0 s = 28 compassos a 120 BPM) + efeitos feitos por código (motor de torre/torre_som.py). saída ~/canal/web3/f_torre2k/mix.wav
import os, sys, subprocess, numpy as np
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A+"/../torre"); import torre_som as E
V=A+"/audio/"; B=os.path.expanduser("~/canal/web3/f_torre2k/"); os.makedirs(B,exist_ok=True); SR=48000; D=56.0; n=int(SR*D); db=lambda x:10**(x/20); assert E.SR==SR
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,"f4").reshape(-1,2).astype(float)
tt=np.arange(n)/SR; voz=np.zeros((n,2)); v=load(V+"torre2k.mp3")[:n]; voz[:len(v)]=v; voz*=np.interp(tt,[18.2,18.3,21.5,21.7],[1,1.25,1.25,1])[:,None]; act=np.abs(voz[:,0])>.02; rv=np.sqrt((voz[act]**2).mean())
mus=load(V+"torre2k_mus.mp3")[:n].copy(); mus[:200]*=np.linspace(0,1,200)[:,None]; mus[-200:]*=np.linspace(1,0,200)[:,None]
# cena a cena: sussurro, chuva e cadeia pedem música mais baixa
mus*=db(np.interp(tt,[18,18.5,21.4,22,35.8,36.3,38.9,39.4,46.4,46.9,50.9,51.4],[0,-5,-5,0,0,-4,-4,0,0,-4,-4,0]))[:,None]
mus*=rv*db(-16.5)/np.sqrt((mus[:int(12*SR)]**2).mean()); env=np.convolve(np.abs(voz).max(1)[::48],np.ones(120)/120,"same"); env=np.repeat(np.clip(env/(rv*.5),0,1),48)[:n]; mus*=(1.5-.5*env)[:,None]
# efeitos do filme original, levados para o tempo novo de cada cena: (T0,T1,[(T,quadro antigo)...])
MAPA=[[(0,0),(62,96)],[(62,96),(107,168)],[(264,168),(276,184),(370,300)],[(370,300),(457,390)],[(549,390),(651,520)],[(651,540),(668,560),(700,640)],[(772,640),(838,729),(862,760)],[(957,760),(1028,850)],[(1078,850),(1178,985)],[(1178,985),(1312,1095)],[(1312,1095),(1391,1170)],[(1391,1170),(1480,1290)],[(1480,1290),(1552,1326),(1572,1346),(1580,1354),(1597,1370),(1611,1386)],[(1611,1430),(1680,1500)]]
def inv(q,m): return float(np.interp(q,[b for _,b in m],[a for a,_ in m]))
TR={"varre_papel","mergulho","avanco","dourado","tunel","vapor","ao_ceu","placa_camera","facho","luar_papel"}; C=[]
for q,nome,g,p,*d in E.CUES:
    if nome in TR: continue
    d=d[0] if d else 0; qq=min((m[0][1] for m in MAPA if q<m[0][1]<=q+10 and d>30),default=q); m=next((m for m in MAPA if m[0][1]<=qq<m[-1][1]),None)
    if m is None: continue
    a=inv(qq,m); C.append((a,nome,g,p,*([max(12,inv(q+d,m)-a+6)] if d else [])))
tr=lambda T,nome,g,d=16:(T-d/2,nome,g,0.0,d)
C+=[tr(107,"varre_papel",.42),tr(257,"varre_papel",.42),tr(370,"mergulho",.4,14),tr(457,"avanco",.42),tr(549,"dourado",.22),tr(700,"dourado",.34,22),tr(772,"vapor",.24),tr(862,"tunel",.45),tr(957,"tunel",.6),tr(1028,"vapor",.3),tr(1078,"ao_ceu",.3,18),tr(1178,"ao_ceu",.34,20),tr(1312,"placa_camera",.46,14),tr(1391,"facho",.3,14),tr(1480,"luar_papel",.3),tr(1611,"luar_papel",.3),
 (112,"vento",.2,0,150),(120,"rangido",.3,.2,26),(165,"rangido",.24,-.2,24),(210,"papel",.2,-.3,8),(218,"papel",.22,.3,8),(228,"papel",.2,0,8),(238,"papel",.18,.2,8),   # torre velha, dinheiro voando
 (457,"salao",.24,0,98),(478,"xicara",.13,-.4),(515,"xicara",.13,.4),   # hotel
 (704,"papel",.32,-.2,12),(716,"tecido",.22,.2,14),(738,"tecido",.2,.3,12),   # esposa cruza os braços
 (888,"ideia",.18,0),(898,"tecido",.26,0,14),(924,"tecido",.22,.4,12),(938,"papel",.2,.4,8),   # "só podia ser do governo"
 (1030,"sopro",.22,0,24),(1056,"sopro",.2,0,22)]   # polícia ronca
E.CUES=C; E.N=n; E.TECLAS=[("APRENDIZ DE",1552,1572),("VENDEDOR",1580,1597)]; E.CARRO=(1573,1579); X=E.efeitos(); X[:len(X)-n]+=X[n:]; fx=X[:n]
vp=np.percentile(np.abs(voz[act]),99.5); fx=fx*vp*1.0*np.interp(tt,[0],[1])[:,None]
mix=voz+mus+fx; mix=mix/np.abs(mix).max()*.97 if np.abs(mix).max()>.97 else mix
import wave; raw=B+"raw.wav"; w=wave.open(raw,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype("<i2").tobytes()); w.close()
subprocess.run(["ffmpeg","-y","-v","error","-i",raw,"-af","volume=3dB,alimiter=limit=0.84:level=false","-ar",str(SR),"-t",str(D),B+"mix.wav"],check=True)
q=lambda a,b,x:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
P=[0,62,107,264,370,457,549,651,700,772,862,957,1028,1078,1178,1312,1391,1480,1611,1680]
[print(f"{a/30:5.1f} voz {q(a/30,b/30,voz):6.1f} musica {q(a/30,b/30,mus):6.1f} fx {q(a/30,b/30,fx):6.1f}") for a,b in zip(P,P[1:])]
