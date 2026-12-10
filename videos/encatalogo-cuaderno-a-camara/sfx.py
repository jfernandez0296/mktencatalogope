# Genera public/sfx.wav (whoosh al entrar cada tarjeta, pop en números y etiquetas) desde sfx.json. Correr después de build.py.
import json, os, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 44100; T = 49.637
ev = json.load(open(os.path.join(HERE, "sfx.json"))); N = int(T * SR); out = np.zeros(N); rng = np.random.default_rng(7)
def tt(d): return np.arange(int(d * SR)) / SR
def whoosh(d=.45):
    x = tt(d); n = np.convolve(rng.uniform(-1, 1, len(x)), np.ones(12) / 12, mode="same"); return n * np.sin(np.pi * x / d) ** 2 * 1.6
def pop():
    x = tt(.09); return np.sin(2 * np.pi * (540 + 380 * x / .09) * x) * np.exp(-x * 42)
last = {}
for k, t in ev:
    if t < 0 or t - last.get(k, -9) < .25: continue
    last[k] = t; s = (whoosh() * .5 if k == "whoosh" else pop() * .35); i = int(t * SR); s = s[: N - i]; out[i:i + len(s)] += s
out = out / (np.max(np.abs(out)) + 1e-9) * .7
w = wave.open(os.path.join(HERE, "public", "sfx.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
print("sfx", len(ev))
