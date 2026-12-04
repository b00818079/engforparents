import numpy as np
def short_fix(gen, text, sr_hint=24000):
    """For 1-2 word texts: synthesize 'text, text' and keep the second copy (cleaner onset)."""
    words = text.strip().rstrip(".!?").split()
    if len(words) > 2: return gen(text)
    core = text.strip().rstrip(".!?")
    a, sr = gen(f"{core}... {text.strip()}")
    a = np.asarray(a, np.float32)
    win = int(sr * 0.02); n = len(a) // win
    e = np.array([np.sqrt(np.mean(a[i*win:(i+1)*win]**2)) for i in range(n)])
    thr = max(e.max() * 0.03, 1e-4)
    lo, hi = int(n * 0.25), int(n * 0.75)
    best, bs, run, rs = 0, None, 0, None
    for i in range(lo, hi):
        if e[i] < thr:
            if run == 0: rs = i
            run += 1
            if run > best: best, bs = run, rs
        else: run = 0
    if bs is None or best < 4: return a, sr
    cut = (bs + best // 2) * win
    return a[cut:], sr
