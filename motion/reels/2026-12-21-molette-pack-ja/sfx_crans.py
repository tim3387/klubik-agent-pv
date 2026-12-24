import numpy as np, wave, sys
SR = 48000; D = 18.0; out = np.zeros(int(SR * D))
rng = np.random.default_rng(7)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(len(out), i + len(sig)); out[i:j] += g * sig[:j - i]
def pop(f=900):
    n = int(.12 * SR); t = np.arange(n) / SR; fr = f * (1 + 1.2 * np.exp(-t / .015))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, .002, .03)
def tick():
    n = int(.03 * SR); return rng.standard_normal(n) * env(n, .0005, .004) * .6 + np.sin(2*np.pi*3200*np.arange(n)/SR) * env(n, .0005, .006) * .5
def ding(f=1320):
    n = int(.7 * SR); t = np.arange(n) / SR
    return (np.sin(2*np.pi*f*t) + .5*np.sin(2*np.pi*f*1.5*t) + .25*np.sin(2*np.pi*f*2*t)) * env(n, .003, .18) * .45
def whoosh(d=.45, up=True):
    n = int(d * SR); x = rng.standard_normal(n); y = np.zeros(n); a = 0.0
    c = np.linspace(.02, .25, n) if up else np.linspace(.25, .02, n)
    for i in range(n): a += c[i] * (x[i] - a); y[i] = a
    w = np.sin(np.pi * np.arange(n) / n) ** 2; return y * w * 1.6
def thud():
    n = int(.35 * SR); t = np.arange(n) / SR; fr = 55 + 90 * np.exp(-t / .03)
def lire(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; return a
lock = lire(sys.argv[2]); tap = lire(sys.argv[3])
cran = tap[:int(.045*SR)] * env(int(.045*SR), .0003, .012)          # un petit cran (début du tap métallique)
def queue():                                                           # coup grave avec traîne, comme la référence
    n = int(1.4 * SR); t = np.arange(n) / SR; fr = 48 + 70 * np.exp(-t / .04)
    corps = np.sin(2*np.pi*np.cumsum(fr)/SR) * env(n, .002, .35)
    res = np.sin(2*np.pi*190*t) * env(n, .002, .25) * .25
    return (corps + res) * .9
ease = lambda x: 4*x**3 if x < .5 else 1 - (-2*x+2)**3/2              # power3.inOut
B = 0.6667; acc = 0; MOVE = .55
for s in range(9):
    acc += (2 if s % 2 == 0 else 3) * B
    st = acc - MOVE
    # crans pendant le mouvement : un cran à chaque 1/7 de pas franchi
    xs = np.linspace(0, 1, 2001); ps = [ease(x) for x in xs]
    for k in range(1, 7):
        x = xs[np.searchsorted(ps, k/7)]
        add(cran * (0.97 ** (k % 3)), st + x*MOVE, .55)
    add(whoosh(.5), st, .12)
    if acc < 14.6:                                                     # verrouillage à l'arrivée
        add(lock, acc - .005, .9); add(queue(), acc, .8)
    else:
        add(lock, 14.667 - .09, .5)
add(whoosh(.5), 14.6, .35)                                           # le noir s'ouvre
add(lock, 15.2, .5); add(queue(), 15.2, .6)  # logo
add(pop(1100), 16.0, .35)                                             # bouton
out = out / np.abs(out).max() * .9
w = wave.open(sys.argv[1], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
