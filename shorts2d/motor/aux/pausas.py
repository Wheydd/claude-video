import sys,subprocess,numpy as np
v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,"f4"); k=160; n=len(v)//k
r=20*np.log10(np.sqrt((v[:n*k].reshape(n,k)**2).mean(1))+1e-7); pk=np.percentile(r,95); s=r>pk-float(sys.argv[2] if len(sys.argv)>2 else 27); print("dur",len(v)/16000,"pico",pk)
i=0;L=[]
while i<n:
    if s[i]:
        j=i
        while j<n and s[j:j+int(sys.argv[3]) if len(sys.argv)>3 else j+9].any(): j+=1
        L.append((i/100,j/100)); i=j
    else: i+=1
p=0
for a,b in L:
    if b-a>.05: print(f"{a:6.2f}-{b:6.2f} ({b-a:4.2f}) pausa antes {a-p:4.2f}  nível {r[int(a*100):int(b*100)].max()-pk:5.1f}"); p=b
