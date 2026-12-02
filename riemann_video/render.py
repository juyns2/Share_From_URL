"""Vẽ các khung hình (PNG 1920x1080) cho từng bước của từng slide."""
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

sys.path.insert(0, os.path.dirname(__file__))
from content import SLIDES  # noqa: E402
import figs as F  # noqa: E402

plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans"})
BG = "#0f1b2d"
PX = 1.389 / 1080  # 1pt -> fraction of height


def lh(size, gap=1.0):
    return size * PX * 1.75 * gap


def adv(fig, t, it):
    h = t.get_window_extent(fig.canvas.get_renderer()).height / 1080
    return max(lh(it["size"], it["gap"]), h + 0.022 * it["gap"])


def draw_items(fig, items, warn):
    y = 0.80
    for it in items:
        k = it["k"]
        if k == "sp":
            y -= it["h"]
        elif k == "t":
            t = fig.text(it["x"], y, it["s"], fontsize=it["size"], color=it["c"], va="top", ha="left")
            warn.append(t)
            y -= adv(fig, t, it)
        elif k == "m":
            t = fig.text(0.5, y, it["s"], fontsize=it["size"], color=it["c"], va="top", ha="center")
            warn.append(t)
            y -= adv(fig, t, it)
        elif k == "box":
            s = it["size"]
            top = y
            t = fig.text(it["x"] + 0.02, top - 0.012, it["title"], fontsize=26, color=it["c"],
                         va="top", weight="bold")
            warn.append(t)
            yy = top - 0.012 - lh(30)
            r = fig.canvas.get_renderer()
            for line in it["lines"]:
                t = fig.text(it["x"] + 0.025, yy, line, fontsize=s, color=F.FG, va="top")
                warn.append(t)
                hh = t.get_window_extent(r).height / 1080
                yy -= max(lh(s, 1.05), hh + 0.018)
            h = top - yy + 0.008
            fig.patches.append(FancyBboxPatch((it["x"], top - h), it["w"], h, transform=fig.transFigure,
                                              boxstyle="round,pad=0.008,rounding_size=0.012",
                                              fc="#16283f", ec=it["c"], lw=2.5))
            fig.patches.append(Rectangle((it["x"], top - h), 0.006, h, transform=fig.transFigure,
                                         fc=it["c"], ec="none"))
            for t in warn[-(len(it["lines"]) + 1):]:
                bb = t.get_window_extent(r)
                if bb.x1 / 1920 > it["x"] + it["w"] + 0.003:
                    print("  ! tràn khung:", t.get_text()[:50])
            y = top - h - 0.035
        elif k == "fig":
            ax = fig.add_axes(it["rect"])
            ax.patch.set_alpha(0)
            it["f"](ax)


def render_frame(slide, si, upto, total, path):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor=BG)
    warn = []
    kind = slide["kind"]
    if kind == "title":
        fig.text(0.5, 0.62, slide["title"], fontsize=76, color=F.YEL, ha="center", weight="bold")
        fig.text(0.5, 0.52, slide.get("subtitle", ""), fontsize=36, color=F.FG, ha="center")
        fig.text(0.5, 0.40, slide.get("tagline", ""), fontsize=30, color=F.ACC, ha="center")
        fig.text(0.5, 0.25, slide.get("formula", ""), fontsize=34, color=F.GRN, ha="center")
    elif kind == "end":
        fig.text(0.5, 0.55, "Cảm ơn các bạn đã theo dõi!", fontsize=64, color=F.YEL, ha="center", weight="bold")
        fig.text(0.5, 0.42, slide.get("subtitle", ""), fontsize=30, color=F.FG, ha="center")
        fig.text(0.5, 0.14, "Giọng đọc: Microsoft Edge TTS (HoaiMy)  ·  Nhạc nền & hiệu ứng: tự tổng hợp, miễn phí bản quyền  ·  Tính toán: mpmath",
                 fontsize=20, color=F.DIM, ha="center")
    else:
        fig.text(0.05, 0.935, slide["title"], fontsize=40, color=F.YEL, va="center", weight="bold")
        fig.text(0.95, 0.975, slide["part"], fontsize=18, color=F.DIM, va="center", ha="right")
        fig.patches.append(Rectangle((0.05, 0.875), 0.9, 0.003, transform=fig.transFigure, fc=F.ACC, ec="none", alpha=0.6))
        items = [it for s in slide["steps"][:upto + 1] for it in s["add"]]
        draw_items(fig, items, warn)
    # thanh tiến độ
    fig.patches.append(Rectangle((0, 0), 1, 0.008, transform=fig.transFigure, fc="#22344d", ec="none"))
    fig.patches.append(Rectangle((0, 0), (si + 1) / total, 0.008, transform=fig.transFigure, fc=F.ACC, ec="none"))
    fig.savefig(path, facecolor=BG)
    r = fig.canvas.get_renderer()
    for t in warn:
        bb = t.get_window_extent(r)
        if bb.x1 > 1890 or bb.y0 < 25:
            print(f"  ! tràn: slide {si} bước {upto}: x1={bb.x1:.0f} y0={bb.y0:.0f}  {t.get_text()[:50]}")
    plt.close(fig)


def main(out):
    os.makedirs(out, exist_ok=True)
    n = len(SLIDES)
    for si, s in enumerate(SLIDES):
        for k in range(len(s["steps"])):
            render_frame(s, si, k, n, os.path.join(out, f"s{si:02d}_{k}.png"))
    print("xong", n, "slide")


if __name__ == "__main__":
    main(sys.argv[1])
