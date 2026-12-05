"""Âm thanh: đọc file giọng, nhạc nền ambient và tiếng chuông tự tổng hợp (không có bản quyền)."""
import subprocess

import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100


def load_trim(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    nz = np.nonzero(np.abs(a) > 0.003)[0]
    if len(nz):
        a = a[max(0, nz[0] - int(0.04 * SR)): nz[-1] + int(0.08 * SR)]
    return a


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def pad_loop():
    """Vòng nhạc 32 giây: Cmaj7 – Am7 – Fmaj7 – G6, pad êm và arpeggio nhẹ."""
    L = 32
    buf = np.zeros(int(SR * (L + 8)), np.float32)
    chords = [[48, 55, 64, 71], [45, 52, 60, 67], [41, 48, 57, 64], [43, 50, 59, 64]]
    t8 = np.arange(int(SR * 10)) / SR
    env = np.minimum(t8 / 2.5, 1) * np.clip((10 - t8) / 3.0, 0, 1)
    for ci, ch in enumerate(chords):
        st = int(ci * 8 * SR)
        for n in ch:
            f = midi(n)
            tone = sum(np.sin(2 * np.pi * f * d * t8 + ph) for d, ph in [(1, 0), (1.003, 1.1), (0.997, 2.3)])
            tone += 0.25 * np.sin(2 * np.pi * 2 * f * t8)
            buf[st:st + len(t8)] += (0.06 * env * tone).astype(np.float32)
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12, ch[3] + 12]
        tp = np.arange(int(SR * 1.6)) / SR
        for j, n in enumerate(arp):
            f = midi(n)
            pl = np.sin(2 * np.pi * f * tp) * np.exp(-tp * 3.2) * np.minimum(tp / 0.01, 1)
            s0 = st + int(j * SR * 1.0)
            buf[s0:s0 + len(tp)] += (0.035 * pl).astype(np.float32)
    loop = buf[:L * SR].copy()
    loop[:8 * SR] += buf[L * SR:]
    sos = butter(4, 2500, "lowpass", fs=SR, output="sos")
    loop = sosfilt(sos, np.concatenate([loop, loop]))[L * SR:]
    return (loop / np.abs(loop).max()).astype(np.float32)


def chime():
    t = np.arange(int(SR * 2.2)) / SR
    f = 1046.5
    s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d)
            for m, a, d in [(1, 1, 2.2), (2.01, .4, 3.5), (3.0, .25, 5), (4.2, .12, 7)])
    return (s * np.minimum(t / 0.005, 1) / 1.8).astype(np.float32)


def mix_music(voice, scene_starts):
    n = len(voice)
    fx = np.zeros(n, np.float32)
    ch = chime()
    for st in scene_starts[1:]:
        b = int(st * SR)
        seg = ch[:max(0, n - b)]
        fx[b:b + len(seg)] += 0.08 * seg
    loop = pad_loop()
    music = np.tile(loop, n // len(loop) + 1)[:n]
    env = np.abs(voice)
    win = int(0.25 * SR)
    env = np.convolve(env, np.ones(win) / win, mode="same")
    env = np.convolve((env > 0.01).astype(np.float32), np.ones(SR) / SR, mode="same")
    gain = 0.10 - 0.055 * np.clip(env, 0, 1)
    idx = np.arange(n)
    fade = np.minimum(idx / (3 * SR), 1) * np.minimum((n - idx) / (4 * SR), 1)
    return np.clip(voice + fx + music * gain * fade, -1, 1)
