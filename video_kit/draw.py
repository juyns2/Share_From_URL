"""Tiện ích vẽ: bảng màu, sân khấu 16×9 đơn vị, chữ, mũi tên, nội suy màu."""
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

BG = "#0e1726"
FG = "#e8eef7"
DIM = "#7d8ca3"
FAINT = "#2a3a52"
PANEL = "#16243a"
BLUE = "#4cc9f0"
YEL = "#ffd166"
RED = "#ef476f"
GRN = "#06d6a0"
PUR = "#b388ff"
ORA = "#ff9f43"
ROOTC = [RED, BLUE, YEL, GRN, PUR]


def lerp(a, b, p):
    return a + (b - a) * p


def mix(c1, c2, p):
    a, b = np.array(to_rgb(c1)), np.array(to_rgb(c2))
    return tuple(a + (b - a) * p)


def stage(fig, rect=(0, 0, 1, 1), xlim=(0, 16), ylim=(0, 9), equal=True):
    ax = fig.add_axes(rect)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if equal:
        ax.set_aspect("equal", adjustable="box")
    ax.axis("off")
    return ax


def text(ax, x, y, s, size=30, color=FG, alpha=1.0, ha="center", va="center", weight="normal", **kw):
    if alpha <= 0.002:
        return None
    return ax.text(x, y, s, fontsize=size, color=color, alpha=min(1, alpha), ha=ha, va=va, weight=weight, **kw)


def header(fig, title, part="", alpha=1.0):
    """Tiêu đề nhỏ góc trên trái, giữ người xem định hướng."""
    if part:
        fig.text(0.035, 0.955, part, fontsize=17, color=DIM, alpha=alpha, va="center")
    fig.text(0.035, 0.91, title, fontsize=30, color=YEL, alpha=alpha, va="center", weight="bold")


def caption(fig, s, alpha=1.0, y=0.075, color=FG, size=30, box=True):
    """Câu chốt ở cuối màn hình."""
    if alpha <= 0.002:
        return
    t = fig.text(0.5, y, s, fontsize=size, color=color, alpha=alpha, ha="center", va="center")
    if box:
        t.set_bbox(dict(boxstyle="round,pad=0.5,rounding_size=0.4", fc=PANEL, ec=YEL, lw=2, alpha=0.92 * alpha))
    return t


def arrow(ax, p, q, color=FG, alpha=1.0, lw=3, ms=25, style="-|>", rad=0.0, **kw):
    if alpha <= 0.002:
        return
    a = FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color, alpha=alpha, lw=lw,
                        connectionstyle=f"arc3,rad={rad}", **kw)
    ax.add_patch(a)
    return a


def dot(ax, x, y, r=0.12, color=FG, alpha=1.0, z=5, ec=None, lw=0):
    if alpha <= 0.002:
        return
    ax.add_patch(Circle((x, y), r, fc=color, ec=ec or color, lw=lw, alpha=alpha, zorder=z))


def poly(ax, pts, fc="none", ec=FG, lw=3, alpha=1.0, z=2, closed=True):
    if alpha <= 0.002:
        return
    ax.add_patch(Polygon(pts, closed=closed, fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=z, joinstyle="round"))


def card(ax, x, y, w, h, ec=YEL, fc=PANEL, alpha=1.0, lw=2.5, z=1):
    if alpha <= 0.002:
        return
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.25",
                                fc=fc, ec=ec, lw=lw, alpha=alpha, zorder=z))


def check(ax, x, y, ok=True, size=44, alpha=1.0):
    text(ax, x, y, "✓" if ok else "✗", size=size, color=GRN if ok else RED, alpha=alpha, weight="bold")


def fade_in_out(c, i, j=None, d=0.6):
    """Độ trong suốt: hiện từ đoạn i, (nếu có j) mờ đi khi đoạn j bắt đầu."""
    a = c.p(i, d)
    if j is not None:
        a *= 1 - c.p(j, d)
    return a


def pulse(t, period=1.2):
    return 0.5 + 0.5 * np.sin(2 * np.pi * t / period)
