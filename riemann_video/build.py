"""Dựng video: lời đọc (giọng neural Edge TTS hoặc Piper offline) + nhạc nền tự tổng hợp + ghép khung hình bằng ffmpeg.

Cách dùng:  python3 build.py <thư_mục_làm_việc> <giọng> <file_mp4_đầu_ra>
  <giọng> = edge:vi-VN-HoaiMyNeural (nữ, mặc định khuyên dùng), edge:vi-VN-NamMinhNeural (nam),
            hoặc đường dẫn model Piper .onnx (offline).
"""
import os
import re
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

sys.path.insert(0, os.path.dirname(__file__))
from content import SLIDES  # noqa: E402
import render  # noqa: E402

SR = 44100
FPS = 30
XF = 0.4      # thời gian chuyển cảnh mờ dần
LEAD = 0.55   # khoảng lặng trước lời đọc
TAIL = 0.8    # khoảng lặng sau lời đọc
SLIDE_EXTRA = 0.6


def _load_wav_any(path):
    """Đọc file âm thanh bất kỳ (wav/mp3) thành mảng float32 mono ở tần số SR."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def _tts_piper(work, model):
    from piper import PiperVoice, SynthesisConfig
    voice = PiperVoice.load(model)
    cfg = SynthesisConfig(length_scale=1.06, noise_scale=0.6, noise_w_scale=0.8)
    files = {}
    for si, s in enumerate(SLIDES):
        for k, step in enumerate(s["steps"]):
            p = os.path.join(work, "voice", f"s{si:02d}_{k}.wav")
            if not os.path.exists(p):
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with wave.open(p, "wb") as w:
                    voice.synthesize_wav(step["say"], w, syn_config=cfg)
            files[(si, k)] = p
    return files


def _tts_edge(work, voice_name):
    """Giọng neural tiếng Việt (Microsoft Edge Read Aloud, miễn phí) qua thư viện edge-tts."""
    import asyncio
    import edge_tts
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    files = {}

    async def one(text, path):
        for attempt in range(5):
            try:
                await edge_tts.Communicate(text, voice_name, rate=EDGE_RATE, proxy=proxy).save(path)
                if os.path.getsize(path) > 0:
                    return
            except Exception as e:  # mạng chập chờn: thử lại
                print("  thử lại", os.path.basename(path), e)
            await asyncio.sleep(2 * (attempt + 1))
        raise RuntimeError("TTS thất bại: " + path)

    for si, s in enumerate(SLIDES):
        for k, step in enumerate(s["steps"]):
            p = os.path.join(work, "voice_" + voice_name, f"s{si:02d}_{k}.mp3")
            if not os.path.exists(p) or os.path.getsize(p) == 0:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                asyncio.run(one(step["say"], p))
            files[(si, k)] = p
    return files


EDGE_RATE = "-5%"


def tts_all(work, model):
    """model: đường dẫn .onnx của Piper, hoặc 'edge:<tên giọng>' (vd. edge:vi-VN-HoaiMyNeural)."""
    if model.startswith("edge:"):
        files = _tts_edge(work, model[5:])
    else:
        files = _tts_piper(work, model)
    out = {}
    for key, p in files.items():
        a = _load_wav_any(p)
        nz = np.nonzero(np.abs(a) > 0.003)[0]  # cắt khoảng lặng thừa ở hai đầu
        if len(nz):
            a = a[max(0, nz[0] - int(0.05 * SR)): nz[-1] + int(0.1 * SR)]
        out[key] = a
    return out


# ------------------------------------------------------------ âm thanh tự tổng hợp (miễn phí bản quyền)
def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def pad_loop():
    """Vòng nhạc nền ambient 32 giây: Cmaj7 - Am7 - Fmaj7 - G6, pad êm + arpeggio nhẹ."""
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
        # arpeggio pluck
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
    s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in [(1, 1, 2.2), (2.01, .4, 3.5), (3.0, .25, 5), (4.2, .12, 7)])
    return (s * np.minimum(t / 0.005, 1) / 1.8).astype(np.float32)


# ------------------------------------------------------------ phụ đề
def srt_time(x):
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


# lời đọc dùng phiên âm cho giọng TTS; phụ đề hiển thị lại tên/ký hiệu gốc
SUB_FIX = [("Ga loa", "Galois"), ("É va rít", "Évariste"), ("Các đa nô", "Cardano"), ("Phe ra ri", "Ferrari"),
           ("Ai xen xtai", "Eisenstein"), ("Phrô bê ni út", "Frobenius"), ("Clai", "Klein"), ("Cô si", "Cauchy"),
           ("Gau xơ", "Gauss"), ("Phéc ma", "Fermat"), ("Rôn", "Rolle"), ("com pa", "compa"),
           ("xích ma", "sigma"), ("ô mê ga", "omega"), ("thê ta", "theta"), ("dê ta", "zeta"), ("bê ta", "beta"),
           ("an pha", "alpha"), ("ê ta", "eta"), ("ích", "x")]


try:
    from content import SUB_FIX as SUB_FIX_ACTIVE  # noqa: E402
except ImportError:
    SUB_FIX_ACTIVE = SUB_FIX


def sub_text(t):
    for a, b in SUB_FIX_ACTIVE:
        t = re.sub(r"(?<!\w)" + a + r"(?!\w)", b, t)
    return t


def split_sub(text, maxlen=90):
    parts = [p.strip() for p in re.split(r"(?<=[.!?:])\s+", text) if p.strip()]
    out = []
    for p in parts:
        while len(p) > maxlen:
            cut = p.rfind(", ", 0, maxlen)
            cut = cut + 1 if cut > 20 else p.rfind(" ", 0, maxlen)
            out.append(p[:cut].strip())
            p = p[cut:].strip()
        out.append(p)
    return out


def main(work, model, out_mp4):
    frames = os.path.join(work, "frames")
    clips = os.path.join(work, "clips")
    os.makedirs(clips, exist_ok=True)
    if not os.path.isdir(frames) or not os.listdir(frames):
        render.main(frames)
    black = os.path.join(work, "black.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=0x0f1b2d:s=1920x1080", "-frames:v", "1", black], check=True)

    print("TTS ...")
    voices = tts_all(work, model)

    timeline = []  # (si, k, start, dur, voice_start)
    t = 0.0
    prev = black
    concat = []
    for si, s in enumerate(SLIDES):
        for k in range(len(s["steps"])):
            v = voices[(si, k)]
            lead = LEAD + (SLIDE_EXTRA if k == 0 else 0)
            D = lead + len(v) / SR + TAIL + (1.5 if s["kind"] in ("title", "end") else 0)
            D = round(D * FPS) / FPS
            cur = os.path.join(frames, f"s{si:02d}_{k}.png")
            clip = os.path.join(clips, f"c{si:02d}_{k}.mp4")
            if not os.path.exists(clip):
                subprocess.run([
                    "ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", str(XF + 0.1), "-i", prev,
                    "-loop", "1", "-t", f"{D:.4f}", "-i", cur, "-filter_complex",
                    f"[0][1]xfade=transition=fade:duration={XF}:offset=0,fps={FPS},format=yuv420p,trim=duration={D:.4f}",
                    "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage", "-crf", "20",
                    "-r", str(FPS), clip], check=True)
            concat.append(clip)
            timeline.append((si, k, t, D, t + lead))
            t += D
            prev = cur
    total = t
    print(f"Tổng thời lượng: {total/60:.1f} phút")

    # ---- trộn âm thanh
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    ch = chime()
    for si, k, st, D, vs in timeline:
        v = voices[(si, k)]
        a = int(vs * SR)
        voice[a:a + len(v)] += v * (0.9 / max(1e-6, np.abs(v).max()))
        if k == 0:
            b = int(st * SR)
            seg = ch[:n - b]
            fx[b:b + len(seg)] += 0.12 * seg
    loop = pad_loop()
    music = np.tile(loop, n // len(loop) + 1)[:n]
    # giảm nhạc khi có giọng đọc (ducking)
    env = np.abs(voice)
    win = int(0.25 * SR)
    env = np.convolve(env, np.ones(win) / win, mode="same")
    env = np.convolve((env > 0.01).astype(np.float32), np.ones(SR) / SR, mode="same")
    gain = 0.11 - 0.06 * np.clip(env, 0, 1)
    fade = np.minimum(np.arange(n) / (3 * SR), 1) * np.minimum((n - np.arange(n)) / (4 * SR), 1)
    mix = voice + fx + music * gain * fade
    mix = np.clip(mix, -1, 1)
    wav = os.path.join(work, "mix.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    # ---- phụ đề
    srt = os.path.splitext(out_mp4)[0] + ".srt"
    idx = 1
    with open(srt, "w", encoding="utf-8") as f:
        for si, k, st, D, vs in timeline:
            text = sub_text(SLIDES[si]["steps"][k]["say"])
            dur = len(voices[(si, k)]) / SR
            parts = split_sub(text)
            tot = sum(len(p) for p in parts)
            c = vs
            for p in parts:
                d = dur * len(p) / tot
                f.write(f"{idx}\n{srt_time(c)} --> {srt_time(c + d)}\n{p}\n\n")
                idx += 1
                c += d

    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{c}'\n" for c in concat)
    vid = os.path.join(work, "video_only.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", wav, "-i", srt,
                    "-map", "0:v", "-map", "1:a", "-map", "2:s", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-c:s", "mov_text", "-metadata:s:s:0", "language=vie", "-shortest",
                    "-movflags", "+faststart", out_mp4], check=True)
    print("Đã xuất:", out_mp4, "và", srt)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
