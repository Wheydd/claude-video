# sobe os sussurros da voz (trechos muito abaixo da média) sem mexer no resto. uso: nivela_voz.py nome pasta [piso_dB=-5] -> regrava nome.mp3
import os, subprocess, sys, numpy as np
A=os.path.dirname(os.path.abspath(__file__))+"/audio/"+sys.argv[2]+"/"+sys.argv[1]+".mp3"; piso=float(sys.argv[3]) if len(sys.argv)>3 else -5
v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",A,"-ac","1","-ar","44100","-f","f32le","-"],capture_output=True,check=True).stdout,"f4").copy(); k=4410; n=len(v)//k
r=np.array([np.sqrt((v[i*k:(i+1)*k]**2).mean())+1e-7 for i in range(n)]); d=20*np.log10(r); fala=d>np.percentile(d,90)-34; ref=np.sqrt((r[d>np.percentile(d,50)]**2).mean()); R=20*np.log10(ref); g=np.zeros(n)
i=0
while i<n:  # frases separadas por pausa: cada uma recebe um ganho só
    if not fala[i]: i+=1; continue
    j=i
    while j<n and (fala[j] or fala[j:j+2].any()): j+=1
    m=20*np.log10(np.sqrt((r[i:j]**2).mean())); q=min(14,max(0,R+piso-m)); g[max(0,i-1):j+1]=q
    if q>1: print(f"{i/10:5.1f}-{j/10:5.1f}s {m-R:6.1f} dB  +{q:.1f}")
    i=j
v*=10**(np.interp(np.arange(len(v))/k,np.arange(n)+.5,g)/20); subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","44100","-ac","1","-i","-","-af","alimiter=limit=0.84:level=false","-ar","44100","-b:a","192k",A],input=v.astype("f4").tobytes(),check=True)
