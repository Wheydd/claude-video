import subprocess,sys,numpy as np
v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","44100","-f","f32le","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout,"f4");k=2205;n=len(v)//k
d=20*np.log10(np.sqrt((v[:n*k].reshape(n,k)**2).mean(1))+1e-7);print(round(n*.05,2),"p90",round(np.percentile(d,90),1))
f=d>np.percentile(d,90)-24;i=0
while i<n:
    if not f[i]: i+=1;continue
    j=i
    while j<n and f[j:j+4].any(): j+=1
    e=v[i*k:j*k];print(f"{i*.05:.2f}-{j*.05:.2f} {20*np.log10(np.sqrt((e**2).mean())):.1f}",end=" | ");i=j
print()
