# tempo real de cada palavra da narração (confere/ajusta a legenda): pip install faster-whisper; python3 transcreve.py voz.mp3
import os,sys
from faster_whisper import WhisperModel
m=WhisperModel(os.environ.get("MODELO","small"),device="cpu",compute_type="int8",cpu_threads=4)
import subprocess,numpy as np
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,"f4").copy()
s,_=m.transcribe(a,language="pt",word_timestamps=True,beam_size=5)
for x in s: print(" ".join(f"{w.word.strip()}[{w.start:.2f}]" for w in x.words))
