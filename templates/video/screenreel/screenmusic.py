"""Synthesized bed for a screen reel: soft pad + pulse, a tick on every tap, a whoosh on every slide, a chord on the end card.
Usage: python3 screenmusic.py <spec.json> <out.wav>   (no samples, no licences)"""
import json, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

sr = 44100
spec = json.load(open(sys.argv[1])); D = spec["duration"]; N = int(sr * D)
L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(11)
mood = spec.get("mood", "bright")


def tt(d): return np.arange(int(sr * d)) / sr


def add(sig, t, pan=0.0, g=1.0):
    i = int(t * sr)
    if i >= N: return
    s = sig[:N - i]; L[i:i + len(s)] += s * g * (1 - pan) / 2; R[i:i + len(s)] += s * g * (1 + pan) / 2


def pluck(f, d=1.4, a=.25):
    t = tt(d); return a * np.exp(-3.5 * t) * np.minimum(1, t / .006) * (np.sin(2*np.pi*f*t) + .25*np.sin(4*np.pi*f*t) + .08*np.sin(6*np.pi*f*t))


def tick(a=.22):
    t = tt(.2); n = sosfilt(butter(4, 3500, 'hp', fs=sr, output='sos'), rng.standard_normal(len(t)))
    return a * (n * np.exp(-90*t) * .5 + np.sin(2*np.pi*1760*t) * np.exp(-30*t) * .5)


def kick(a=.5):
    t = tt(.5); f = 48 + 70*np.exp(-12*t); return a*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-6*t)*np.minimum(1, t/.003)


def whoosh(d=.5, a=.09):
    t = tt(d); return a * sosfilt(butter(2, [300, 3000], 'bp', fs=sr, output='sos'), rng.standard_normal(len(t))) * np.sin(np.pi*t/d)**2


def pad(freqs, t0, t1, a=.05):
    d = t1 - t0 + 1.2; t = tt(d); env = np.minimum(1, t/1.2) * np.where(t < t1-t0, 1, np.exp(-(t-(t1-t0))*3))
    s = sum(h*np.sin(2*np.pi*f*(1+dt)*k*t + rng.uniform(0, 6)) for f in freqs for dt in (-.004, 0, .004) for k, h in ((1, 1), (2, .3), (3, .12)))
    add(a * s / len(freqs) / 3 * env, t0)


prog = {"bright": [[110, 164.81, 220, 277.18], [146.83, 220, 293.66, 369.99], [123.47, 185, 246.94, 311.13], [164.81, 246.94, 329.63, 415.3]],
        "calm": [[110, 164.81, 220, 261.63], [87.31, 130.81, 174.61, 220], [130.81, 196, 261.63, 329.63], [98, 146.83, 196, 246.94]],
        "warm": [[130.81, 196, 261.63, 329.63], [110, 164.81, 220, 261.63], [87.31, 130.81, 174.61, 220], [98, 146.83, 196, 246.94]]}[mood]
end = spec["end"]["at"]; bar = 2.5
k = 0; t = 0.0
while t < D:
    pad(prog[k % 4], t, min(D, t + bar)); t += bar; k += 1
beat = 60 / spec.get("bpm", 96)
t = 0.0
while t < end - .1:
    add(kick(.32), t); add(tick(.06), t + beat/2, .3); t += beat
for s in spec["scenes"]:
    if s.get("tap"): add(tick(.24), s["tap"][2]); add(pluck(880, .8, .10), s["tap"][2], .2)
    if s["at"] > 0 and s.get("slide", True) is not False: add(whoosh(), s["at"] - .15)
notes = [659.25, 739.99, 830.61, 987.77] if mood == "bright" else [523.25, 587.33, 659.25, 783.99]
for i, c in enumerate(spec["captions"]): add(pluck(notes[i % 4], 1.4, .13), c["at"], [-.3, .3][i % 2])
add(kick(.6), end); [add(pluck(f, 3.0, .12), end) for f in prog[0]]
for i, ch in enumerate([0, 1, 2]): add(pluck(notes[ch] * 2, 1.2, .07), end + 1.0 + i * .35, .2)

ir = rng.standard_normal(int(sr*2.2)) * np.exp(-2.8*tt(2.2)); ir[:500] = 0
def rv(x): w = fftconvolve(x, ir)[:N]; return w / (np.max(np.abs(w)) + 1e-9) * np.max(np.abs(x))
L = L*.8 + rv(L)*.2; R = R*.8 + rv(R)*.2
fade = np.minimum(1, np.arange(N)/(.3*sr)) * np.minimum(1, (N-np.arange(N))/(1.4*sr)); L *= fade; R *= fade
g = .89 / max(np.max(np.abs(L)), np.max(np.abs(R)))
wavfile.write(sys.argv[2], sr, (np.stack([L*g, R*g], 1)*32767).astype(np.int16))
