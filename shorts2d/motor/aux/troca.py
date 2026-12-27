# troca.py FILME(_misto) TITULO q1,q2: redesenha só esses quadros em 2K e troca dentro do MP4 pronto (reencoda só o trecho entre quadros-chave; áudio copiado)
import sys, os, subprocess as sp, tempfile, glob, bisect
filme, tit, qs = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")]
A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A+"/../../filmes"); sys.path.insert(0, "."); sys.argv = ["x", filme, "x"]
import filme2k as f
H = os.path.expanduser("~"); src = f"{H}/canal/pronto/{tit}.mp4"; D = tempfile.mkdtemp(prefix="troca_"); os.makedirs(f.B+"frames", exist_ok=True); run = lambda *a, **k: sp.run(a, check=True, **k)
port = str(4000+sum(map(ord, filme))); run("node", "render.mjs", "metodo/"+filme, D, ",".join(map(str, qs)), "1440", "0/1", cwd=f"{H}/canal/web3", env={**os.environ, "PORT_OFF": port}, stdout=sp.DEVNULL, stderr=sp.DEVNULL)
novo = {}
for q in qs: run("cp", f"{D}/f{q:05d}.jpg", f.B+"frames/"); novo[q] = f.comp(q); novo[q].resize((360, 640)).save(f"{D}/n{q}.png")
K = [round(float(x.strip(","))*30) for x in sp.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-skip_frame", "nokey", "-show_entries", "frame=pts_time", "-of", "csv=p=0", src], text=True).split()]+[f.N]
cort = sorted({t for q in qs for i in [bisect.bisect_right(K, q)-1] for t in (K[i], K[i+1])}-{0, f.N})
run("ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", ",".join(map(str, cort)), "-reset_timestamps", "1", "-segment_format", "mp4", D+"/s%03d.mp4")
S = sorted(glob.glob(D+"/s*.mp4")); B = [0]+cort+[f.N]; assert len(S) == len(B)-1, (len(S), B)
raw = ["-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", "1440x2560", "-r", "30", "-i", "-"]; T = 1440*2560*3//2
for k, s in enumerate(S):
    a, b = B[k], B[k+1]; meus = [q for q in qs if a <= q < b]
    n = int(sp.check_output(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", s], text=True).strip().strip(",")); assert n == b-a, (k, n, b-a)
    if not meus: continue
    d = sp.Popen(["ffmpeg", "-v", "error", "-i", s, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=sp.PIPE); o = s+".n.mp4"
    e = sp.Popen(["ffmpeg", "-y", "-v", "error", *raw, "-c:v", "libx264", "-crf", "20.5", "-maxrate", "18M", "-bufsize", "24M", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", o], stdin=sp.PIPE)
    for i in range(a, b):
        y = d.stdout.read(T); assert len(y) == T
        if i in novo: y = sp.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1440x2560", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], input=novo[i].tobytes(), capture_output=True, check=True).stdout; assert len(y) == T
        e.stdin.write(y)
    e.stdin.close(); assert e.wait() == 0; S[k] = o
open(D+"/l.txt", "w").write("".join(f"file '{s}'\n" for s in S)); out = f"{D}/{tit}.mp4"
run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", D+"/l.txt", "-i", src, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", out)
def info(p): return sp.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames,duration", "-of", "csv=p=0", p], text=True).strip()
print(tit, "antes", info(src), "depois", info(out)); er = sp.run(["ffmpeg", "-v", "error", "-i", out, "-f", "null", "-"], capture_output=True, text=True).stderr; print("erros:", er[:300] or "nenhum")
p = sp.run(["ffmpeg", "-i", out, "-i", src, "-lavfi", "[0:v]scale=360:-2[a];[1:v]scale=360:-2[b];[a][b]psnr=stats_file="+D+"/ps.txt", "-an", "-f", "null", "-"], capture_output=True, text=True)
L = [(float(x.split("psnr_avg:")[1].split()[0].replace("inf", "99")), int(x.split()[0][2:])-1) for x in open(D+"/ps.txt")]; print("quadros mais diferentes do antigo:", [(i, v) for v, i in sorted(L)[:len(qs)+3]])
sel = "+".join(f"between(n,{q-1},{q+1})" for q in qs); run("ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"select='{sel}',scale=300:-2,tile={3*len(qs)}x1", "-frames:v", "1", "-fps_mode", "passthrough", f"{D}/folha.jpg"); print(D)
