"""Render a two-host script (lines 'A: ...' / 'B: ...') to MP3.
usage: python3 -I render.py script.txt out.mp3 "Episode title" ["Album"]"""
import sys, os, re, numpy as np, soundfile as sf, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep import prep
from kokoro_onnx import Kokoro
TTS = os.environ.get("TTS_DIR", os.path.expanduser("~/tts"))
VOICES = {"A": "am_michael", "B": "af_heart"}
def chunks(text, n=300):
    sents = re.split(r'(?<=[.!?])\s+', text.strip()); out, cur = [], ""
    for s in sents:
        if len(cur) + len(s) > n and cur: out.append(cur); cur = s
        else: cur = (cur + " " + s).strip()
    if cur: out.append(cur)
    return out
def main(src, dst, title, album="Rhythm Rounds"):
    k = Kokoro(f"{TTS}/kokoro-v1.0.onnx", f"{TTS}/voices-v1.0.bin")
    parts, sr = [], 24000
    for line in open(src, encoding="utf-8"):
        m = re.match(r'^([AB]):\s*(.*)$', line.strip())
        if not m: continue
        spk, txt = m.groups()
        for c in chunks(prep(txt)):
            a, sr = k.create(c, voice=VOICES[spk], speed=1.0, lang="en-us")
            parts += [a, np.zeros(int(sr * 0.18))]
        parts.append(np.zeros(int(sr * 0.25)))
    audio = np.concatenate(parts).astype(np.float32)
    wav = dst[:-4] + ".wav"; sf.write(wav, audio, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-b:a", "64k",
                    "-metadata", f"title={title}", "-metadata", "artist=Rhythm Rounds",
                    "-metadata", f"album={album}", dst], check=True)
    os.remove(wav)
    print(dst, round(len(audio) / sr / 60, 1), "min")
if __name__ == "__main__":
    main(*sys.argv[1:5])
