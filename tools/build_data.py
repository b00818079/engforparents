"""Builds data/lessons.json and audio/*.mp3 for the app.
Run: python3 tools/build_data.py   (needs kokoro_onnx + model files in /tmp/kok)
"""
import json, hashlib, os, subprocess, sys
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + "/tools")
from content import LESSONS

PHON = {"vˈeɪlɚɹi": "vɑːlˈɛɹij", "vˈælɚɹi": "vɑːlˈɛɹij"}
_k = None


def key(t):
    return hashlib.md5(t.strip().encode()).hexdigest()[:10]


def tts(text, out):
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro("/tmp/kok/kokoro.onnx", "/tmp/kok/voices.bin")
    sys.path.insert(0, ROOT + "/tools")
    from shortfix import short_fix
    def gen(t):
        ph = _k.tokenizer.phonemize(t, "en-us")
        for a_, b_ in PHON.items(): ph = ph.replace(a_, b_)
        return _k.create(ph, voice="af_heart", speed=0.8, lang="en-us", is_phonemes=True)
    t = text.replace(" / ", ", ")
    a, sr = short_fix(gen, t)
    a = np.asarray(a, np.float32); a = a / (np.abs(a).max() or 1) * 0.9
    a = np.concatenate([np.zeros(int(sr * 0.08), np.float32), a, np.zeros(int(sr * 0.15), np.float32)])
    sf.write("/tmp/_a.wav", a, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_a.wav", "-ac", "1", "-b:a", "48k", out], check=True)


def main():
    texts = set()
    for L in LESSONS:
        for w in L["words"]: texts.add(w["en"])
        for ex in L["exercises"]:
            for it in ex["items"]:
                if it.get("say"): texts.add(it["say"])
    audio = {}
    for t in sorted(texts):
        f = f"audio/{key(t)}.mp3"
        if not os.path.exists(f"{ROOT}/{f}"): tts(t, f"{ROOT}/{f}")
        audio[t] = f
    json.dump({"version": 1, "lessons": LESSONS, "audio": audio}, open(f"{ROOT}/data/lessons.json", "w"), ensure_ascii=False, indent=1)
    print("phrases:", len(audio))


if __name__ == "__main__":
    main()
