"""Bộ máy dựng video hoạt hình toán học: mỗi cảnh là một hàm vẽ theo thời gian, khớp với lời đọc.

Một cảnh (Scene) gồm:
  - beats: danh sách đoạn lời đọc {"say": ..., "hold": giây giữ thêm sau lời đọc}
  - draw(fig, c): vẽ một khung hình; c là đối tượng Cue cho biết thời gian hiện tại
    và thời điểm bắt đầu của từng đoạn lời đọc, để hình chuyển động đúng lúc lời nói tới.

Quy trình: TTS từng đoạn → biết thời lượng → dựng dòng thời gian → vẽ song song từng khung
→ ffmpeg mã hóa → trộn giọng + nhạc nền tự tổng hợp → phụ đề SRT.
"""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import wave
from multiprocessing import get_context

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from . import audio  # noqa: E402

W, H, FPS = 1920, 1080, 24
LEAD = 0.30      # lặng trước mỗi đoạn lời
GAP = 0.45       # lặng sau mỗi đoạn lời
SCENE_IN = 0.6   # đầu cảnh: chờ hình hiện ra
SCENE_OUT = 0.5
FADE = 0.35
RATE = "-5%"

plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "axes.unicode_minus": True})


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


class Cue:
    """Thời gian trong một cảnh. starts[i], ends[i]: lúc bắt đầu/kết thúc lời đọc đoạn i (giây, tính từ đầu cảnh)."""

    def __init__(self, t, starts, ends, T):
        self.t, self.starts, self.ends, self.T = t, starts, ends, T

    def s(self, i):
        return self.starts[min(i, len(self.starts) - 1)]

    def lt(self, i):
        """Thời gian đã trôi kể từ đầu đoạn i (âm nếu chưa tới)."""
        return self.t - self.s(i)

    def on(self, i, delay=0.0):
        return self.lt(i) >= delay

    def p(self, i, d=1.0, delay=0.0):
        """Tiến độ 0→1 (có làm mượt) của một chuyển động bắt đầu ở đoạn i, sau delay giây, kéo dài d giây."""
        return ease((self.lt(i) - delay) / d)

    def lin(self, i, d=1.0, delay=0.0):
        return min(1.0, max(0.0, (self.lt(i) - delay) / d))

    def span(self, i, j=None):
        """Tiến độ tuyến tính từ đầu đoạn i tới hết đoạn j (mặc định j=i)."""
        j = i if j is None else j
        a, b = self.s(i), self.ends[min(j, len(self.ends) - 1)]
        return min(1.0, max(0.0, (self.t - a) / max(1e-6, b - a)))

    def dur(self, i):
        return self.ends[i] - self.starts[i]


class Scene:
    def __init__(self, name, beats, draw, chapter=None, part="", pad_end=0.0):
        self.name, self.draw, self.chapter, self.part, self.pad_end = name, draw, chapter, part, pad_end
        self.beats = [b if isinstance(b, dict) else {"say": b} for b in beats]


# ------------------------------------------------------------------ TTS (giọng neural tiếng Việt, miễn phí)
def _tts_file(work, voice, text, rate):
    key = hashlib.md5((voice + rate + text).encode()).hexdigest()[:16]
    p = os.path.join(work, "tts", key + ".mp3")
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p
    import asyncio
    import edge_tts
    os.makedirs(os.path.dirname(p), exist_ok=True)
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")

    async def go():
        for attempt in range(6):
            try:
                await edge_tts.Communicate(text, voice, rate=rate, proxy=proxy).save(p)
                if os.path.getsize(p) > 0:
                    return
            except Exception as e:  # mạng chập chờn: thử lại
                print("  thử lại TTS:", e)
            await asyncio.sleep(2 * (attempt + 1))
        raise RuntimeError("TTS thất bại")
    asyncio.run(go())
    return p


def tts(work, scenes, voice, rate):
    out = {}
    jobs = [(si, k, b["say"]) for si, s in enumerate(scenes) for k, b in enumerate(s.beats)]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        paths = list(ex.map(lambda j: _tts_file(work, voice, j[2], rate), jobs))
    for (si, k, _), p in zip(jobs, paths):
        out[(si, k)] = audio.load_trim(p)
    return out


# ------------------------------------------------------------------ dòng thời gian
def timeline(scenes, voices):
    tl = []
    t0 = 0.0
    for si, s in enumerate(scenes):
        t = SCENE_IN
        starts, ends, vstarts = [], [], []
        for k, b in enumerate(s.beats):
            v = voices[(si, k)]
            starts.append(t)
            vstarts.append(t + LEAD)
            t += LEAD + len(v) / audio.SR
            ends.append(t)
            t += GAP + b.get("hold", 0.0)
        T = math.ceil((t + SCENE_OUT + s.pad_end) * FPS) / FPS
        tl.append({"si": si, "t0": t0, "T": T, "starts": starts, "ends": ends, "vstarts": vstarts})
        t0 += T
    return tl


# ------------------------------------------------------------------ vẽ khung hình song song
_G = {}


def _render_chunk(job):
    si, f0, f1, out = job
    scene, ent = _G["scenes"][si], _G["tl"][si]
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                             "-crf", "19", "-pix_fmt", "yuv420p", "-g", str(FPS * 4), out], stdin=subprocess.PIPE)
    bg = _G["bg"]
    for f in range(f0, f1):
        t = f / FPS
        fig.clf()
        fig.patch.set_facecolor(bg)
        c = Cue(t, ent["starts"], ent["ends"], ent["T"])
        scene.draw(fig, c)
        a = min(1.0, t / FADE, (ent["T"] - t) / FADE)
        if a < 1:
            fig.patches.append(plt.Rectangle((0, 0), 1, 1, transform=fig.transFigure, fc=bg, ec="none",
                                             alpha=1 - max(0.0, a), zorder=1e6))
        fig.canvas.draw()
        proc.stdin.write(fig.canvas.buffer_rgba())
    proc.stdin.close()
    proc.wait()
    plt.close(fig)
    return out


def render_video(work, scenes, tl, bg, only=None, procs=4):
    _G.update(scenes=scenes, tl=tl, bg=bg)
    cdir = os.path.join(work, "chunks")
    os.makedirs(cdir, exist_ok=True)
    jobs, order = [], []
    for ent in tl:
        si = ent["si"]
        n = int(round(ent["T"] * FPS))
        sig = hashlib.md5(json.dumps([scenes[si].name, ent["starts"], ent["ends"], ent["T"],
                                      _G.get("version", "")]).encode()).hexdigest()[:10]
        step = FPS * 8
        for f0 in range(0, n, step):
            out = os.path.join(cdir, f"{si:02d}_{scenes[si].name}_{sig}_{f0:06d}.mp4")
            order.append(out)
            force = only is not None and scenes[si].name in only
            if force or not os.path.exists(out):
                jobs.append((si, f0, min(n, f0 + step), out))
    print(f"Vẽ {len(jobs)} đoạn ({sum(j[2]-j[1] for j in jobs)} khung hình) ...", flush=True)
    jobs.sort(key=lambda j: -(j[2] - j[1]))
    with get_context("fork").Pool(procs) as pool:
        for i, _ in enumerate(pool.imap_unordered(_render_chunk, jobs)):
            if i % 20 == 0:
                print(f"  {i+1}/{len(jobs)}", flush=True)
    return order


def render_still(scenes, tl, bg, name, t, path):
    """Vẽ một khung hình lẻ để kiểm tra bố cục."""
    si = [s.name for s in scenes].index(name)
    ent = tl[si]
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    fig.patch.set_facecolor(bg)
    scenes[si].draw(fig, Cue(t, ent["starts"], ent["ends"], ent["T"]))
    fig.savefig(path, dpi=50, facecolor=bg)
    plt.close(fig)


# ------------------------------------------------------------------ phụ đề
def srt_time(x):
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


def split_sub(text, maxlen=88):
    parts = [p.strip() for p in re.split(r"(?<=[.!?:;])\s+", text) if p.strip()]
    out = []
    for p in parts:
        while len(p) > maxlen:
            cut = p.rfind(", ", 0, maxlen)
            cut = cut + 1 if cut > 25 else p.rfind(" ", 0, maxlen)
            out.append(p[:cut].strip())
            p = p[cut:].strip()
        out.append(p)
    return out


def sub_text(t, fixes):
    for a, b in fixes:
        t = re.sub(r"(?<!\w)" + a + r"(?!\w)", b, t)
    return t


# ------------------------------------------------------------------ toàn bộ
def build(scenes, work, out_mp4, voice="vi-VN-HoaiMyNeural", rate=RATE, bg="#0e1726",
          sub_fixes=(), only=None, version=""):
    os.makedirs(work, exist_ok=True)
    print("TTS ...", flush=True)
    voices = tts(work, scenes, voice, rate)
    tl = timeline(scenes, voices)
    total = sum(e["T"] for e in tl)
    print(f"Thời lượng: {total/60:.1f} phút", flush=True)
    _G["version"] = version
    chunks = render_video(work, scenes, tl, bg, only=only)

    # âm thanh
    n = int(total * audio.SR) + audio.SR
    vo = np.zeros(n, np.float32)
    for e in tl:
        for k, vs in enumerate(e["vstarts"]):
            v = voices[(e["si"], k)]
            a = int((e["t0"] + vs) * audio.SR)
            vo[a:a + len(v)] += v * (0.9 / max(1e-6, np.abs(v).max()))
    mix = audio.mix_music(vo, [e["t0"] for e in tl])
    wav = os.path.join(work, "mix.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(audio.SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    # phụ đề + mục lục
    srt = os.path.splitext(out_mp4)[0] + ".srt"
    idx = 1
    chapters = []
    with open(srt, "w", encoding="utf-8") as f:
        for e in tl:
            s = scenes[e["si"]]
            if s.chapter:
                chapters.append([round(e["t0"], 2), s.part, s.chapter])
            for k, vs in enumerate(e["vstarts"]):
                text = sub_text(s.beats[k]["say"], sub_fixes)
                dur = len(voices[(e["si"], k)]) / audio.SR
                parts = split_sub(text)
                tot = sum(len(p) for p in parts)
                c = e["t0"] + vs
                for p in parts:
                    d = dur * len(p) / tot
                    f.write(f"{idx}\n{srt_time(c)} --> {srt_time(c + d)}\n{p}\n\n")
                    idx += 1
                    c += d
    with open(os.path.join(work, "chapters.json"), "w", encoding="utf-8") as f:
        json.dump({"total": round(total, 2), "chapters": chapters}, f, ensure_ascii=False, indent=1)

    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.abspath(c)}'\n" for c in chunks)
    vid = os.path.join(work, "video_only.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", wav, "-i", srt,
                    "-map", "0:v", "-map", "1:a", "-map", "2:s", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-c:s", "mov_text", "-metadata:s:s:0", "language=vie", "-t", f"{total:.3f}",
                    "-movflags", "+faststart", out_mp4], check=True)
    print("Đã xuất:", out_mp4, flush=True)
    return tl


def main(scenes, default_out, sub_fixes=(), bg="#0e1726"):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default="work")
    ap.add_argument("--out", default=default_out)
    ap.add_argument("--only", nargs="*", help="vẽ lại các cảnh này")
    ap.add_argument("--still", nargs="*", help="tên_cảnh:giây ... → chỉ xuất ảnh kiểm tra")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list or a.still:
        voices = tts(a.work, scenes, "vi-VN-HoaiMyNeural", RATE)
        tl = timeline(scenes, voices)
        if a.list:
            for s, e in zip(scenes, tl):
                print(f"{s.name:14s} {e['t0']:7.1f}s  T={e['T']:5.1f}  beats=" +
                      " ".join(f"{x:.1f}" for x in e["starts"]))
        for spec in a.still or []:
            name, t = spec.rsplit(":", 1)
            p = os.path.join(a.work, "still", f"{name}_{t}.png")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            render_still(scenes, tl, bg, name, float(t), p)
            print(p)
        return
    build(scenes, a.work, a.out, bg=bg, sub_fixes=sub_fixes, only=a.only)
