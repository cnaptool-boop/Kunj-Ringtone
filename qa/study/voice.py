import json, subprocess, hashlib, pathlib, base64
import numpy as np
from kokoro_onnx import Kokoro
from pathlib import Path
model=Kokoro("voice.onnx","voices.bin")
out=Path("study-audio")
out.mkdir(exist_ok=True)
rows=json.loads(Path("passages.json").read_text())
assert len(rows)==31
audio={}
for book,ref,text,*rest in rows:
    key=book+":"+ref
    assert key not in audio
    voice_text=text.replace("ॐ","ओम्").replace("॥",".").replace("।",". ").replace("\n"," ")
    wave,rate=model.create(voice_text,voice="hf_alpha",speed=0.88,lang="hi")
    assert np.isfinite(wave).all() and len(wave)>rate and np.max(abs(wave))>.01
    mp3=subprocess.check_output(["ffmpeg","-loglevel","error","-f","f32le","-ar",str(rate),"-ac","1","-i","-","-b:a","64k","-f","mp3","-"],input=wave.astype("<f4").tobytes())
    audio[key]=[text,base64.b64encode(mp3).decode()]
    print(key,len(mp3),hashlib.sha256(mp3).hexdigest(),flush=True)
(out/"passages.json").write_text(json.dumps(audio,ensure_ascii=False))
