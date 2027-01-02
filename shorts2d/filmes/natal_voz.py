# monta a voz final dos filmes de Natal: insere pausas na voz crua e normaliza. uso: natal_voz.py nome "tempo:pausa,tempo:pausa"
import os, subprocess, sys, numpy as np
A=os.path.dirname(os.path.abspath(__file__))+"/audio/"+(sys.argv[3] if len(sys.argv)>3 else "natal")+"/"; n=sys.argv[1]; P=[tuple(map(float,x.split(":"))) for x in sys.argv[2].split(",") if x]
v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",A+n+"_raw.mp3","-ac","1","-ar","44100","-f","f32le","-"],capture_output=True,check=True).stdout,"f4"); o=[];a=0
for t,p in P:
    i=int(t*44100); print(t,"nível no corte",round(float(np.abs(v[i-400:i+400]).max()),4)); o+=[v[a:i],np.zeros(int(p*44100),"f4")]; a=i
o=np.concatenate(o+[v[a:]]); print("duração",round(len(o)/44100,2))
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","44100","-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5","-ar","44100","-b:a","192k",A+n+".mp3"],input=o.tobytes(),check=True)
