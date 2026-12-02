"""Các hình vẽ minh họa (matplotlib) cho video Lý thuyết Galois."""
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon

FG = "#e8eef7"
ACC = "#7fdbff"
YEL = "#ffd166"
RED = "#ef476f"
GRN = "#06d6a0"
DIM = "#8899aa"


def _clean(ax):
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")


def node(ax, x, y, label, color=ACC, size=26, fc="#16283f"):
    ax.text(x, y, label, ha="center", va="center", fontsize=size, color=color,
            bbox=dict(boxstyle="round,pad=0.35", fc=fc, ec=color, lw=2))


def edge(ax, a, b, label=None, color=DIM, lsize=22, lcolor=YEL, off=(0.035, 0)):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=2.5, zorder=0)
    if label:
        mx, my = (a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=lsize, color=lcolor)


def lattice(ax, nodes, edges, size=26, lsize=22):
    """nodes: {k:(x,y,label[,color])}, edges: [(k1,k2,label,(dx,dy))]"""
    _clean(ax)
    for e in edges:
        a, b = nodes[e[0]], nodes[e[1]]
        lab = e[2] if len(e) > 2 else None
        off = e[3] if len(e) > 3 else (0.035, 0)
        edge(ax, a[:2], b[:2], lab, lsize=lsize, off=off)
    for k, v in nodes.items():
        node(ax, v[0], v[1], v[2], color=v[3] if len(v) > 3 else ACC, size=size)


# ---------------------------------------------------------------- figures
def tower(ax):
    lattice(ax, {
        "Q": (0.5, 0.08, r"$\mathbb{Q}$"),
        "M": (0.5, 0.5, r"$\mathbb{Q}(\sqrt{2})$"),
        "L": (0.5, 0.92, r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$", YEL),
    }, [("Q", "M", "2", (0.08, 0)), ("M", "L", "2", (0.08, 0))])
    ax.annotate("", xy=(0.15, 0.9), xytext=(0.15, 0.1),
                arrowprops=dict(arrowstyle="<->", color=GRN, lw=2.5))
    ax.text(0.08, 0.5, r"$4$", color=GRN, fontsize=30, ha="center", va="center")


def sqrt2_swap(ax):
    _clean(ax)
    ax.plot([0.05, 0.95], [0.4, 0.4], color=DIM, lw=2)
    for x, lab in [(0.2, r"$-\sqrt{2}$"), (0.5, r"$0$"), (0.8, r"$\sqrt{2}$")]:
        ax.plot([x], [0.4], "o", color=ACC if x != 0.5 else DIM, ms=14)
        ax.text(x, 0.22, lab, ha="center", fontsize=28, color=FG)
    a = FancyArrowPatch((0.78, 0.48), (0.22, 0.48), connectionstyle="arc3,rad=0.45",
                        arrowstyle="<|-|>", mutation_scale=28, color=YEL, lw=3)
    ax.add_patch(a)
    ax.text(0.5, 0.86, r"$\sigma$", color=YEL, fontsize=34, ha="center")


def roots_cubic(ax):
    ax.set_aspect("equal")
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.55, 1.55)
    ax.axis("off")
    ax.axhline(0, color=DIM, lw=1.5)
    ax.axvline(0, color=DIM, lw=1.5)
    r = 2 ** (1 / 3)
    pts = [(r * np.cos(t), r * np.sin(t)) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
    ax.add_patch(Circle((0, 0), r, fill=False, ec=DIM, ls="--", lw=1.5))
    ax.add_patch(Polygon(pts, closed=True, fc=ACC, alpha=0.15, ec=ACC, lw=2.5))
    labs = [r"$\alpha=\sqrt[3]{2}$", r"$\alpha\omega$", r"$\alpha\omega^2$"]
    offs = [(0.02, 0.18), (0.0, 0.2), (0.0, -0.28)]
    for (x, y), l, o in zip(pts, labs, offs):
        ax.plot(x, y, "o", color=YEL, ms=16)
        ax.text(x + o[0], y + o[1], l, color=FG, fontsize=26, ha="center", va="center")
    ax.text(1.55, -0.15, "Re", color=DIM, fontsize=18)
    ax.text(0.05, 1.45, "Im", color=DIM, fontsize=18)


def lattice_v4(ax):
    lattice(ax, {
        "L": (0.5, 0.9, r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$", YEL),
        "a": (0.13, 0.5, r"$\mathbb{Q}(\sqrt{3})$"),
        "b": (0.5, 0.5, r"$\mathbb{Q}(\sqrt{2})$"),
        "c": (0.87, 0.5, r"$\mathbb{Q}(\sqrt{6})$"),
        "Q": (0.5, 0.1, r"$\mathbb{Q}$", YEL),
    }, [("L", "a"), ("L", "b"), ("L", "c"), ("a", "Q"), ("b", "Q"), ("c", "Q")], size=23)


def lattice_v4_groups(ax):
    lattice(ax, {
        "L": (0.5, 0.9, r"$\{e\}$", GRN),
        "a": (0.13, 0.5, r"$\langle\sigma\rangle$", GRN),
        "b": (0.5, 0.5, r"$\langle\tau\rangle$", GRN),
        "c": (0.87, 0.5, r"$\langle\sigma\tau\rangle$", GRN),
        "Q": (0.5, 0.1, r"$G=V_4$", GRN),
    }, [("L", "a"), ("L", "b"), ("L", "c"), ("a", "Q"), ("b", "Q"), ("c", "Q")], size=23)


def lattice_s3(ax):
    lattice(ax, {
        "L": (0.5, 0.92, r"$L=\mathbb{Q}(\alpha,\omega)$", YEL),
        "a": (0.12, 0.55, r"$\mathbb{Q}(\alpha)$"),
        "b": (0.37, 0.55, r"$\mathbb{Q}(\alpha\omega)$"),
        "c": (0.63, 0.55, r"$\mathbb{Q}(\alpha\omega^2)$"),
        "w": (0.9, 0.35, r"$\mathbb{Q}(\omega)$", RED),
        "Q": (0.5, 0.07, r"$\mathbb{Q}$", YEL),
    }, [("L", "a", "2", (-0.04, 0)), ("L", "b"), ("L", "c"), ("L", "w", "3", (0.04, 0.02)),
        ("a", "Q", "3", (-0.04, 0)), ("b", "Q"), ("c", "Q"), ("w", "Q", "2", (0.04, -0.02))], size=21)


def lattice_s3_groups(ax):
    lattice(ax, {
        "L": (0.5, 0.92, r"$\{e\}$", GRN),
        "a": (0.12, 0.55, r"$\langle\tau\rangle$", GRN),
        "b": (0.37, 0.55, r"$\langle\sigma^2\tau\rangle$", GRN),
        "c": (0.63, 0.55, r"$\langle\sigma\tau\rangle$", GRN),
        "w": (0.9, 0.35, r"$\langle\sigma\rangle=A_3$", RED),
        "Q": (0.5, 0.07, r"$G=S_3$", GRN),
    }, [("L", "a"), ("L", "b"), ("L", "c"), ("L", "w"),
        ("a", "Q"), ("b", "Q"), ("c", "Q"), ("w", "Q")], size=21)


def galois_schema(ax):
    _clean(ax)
    node(ax, 0.2, 0.88, r"$L$", YEL)
    node(ax, 0.2, 0.5, r"$L^H$")
    node(ax, 0.2, 0.12, r"$K$", YEL)
    edge(ax, (0.2, 0.88), (0.2, 0.5), r"$|H|$", off=(-0.1, 0))
    edge(ax, (0.2, 0.5), (0.2, 0.12), r"$[G:H]$", off=(-0.12, 0))
    node(ax, 0.8, 0.88, r"$\{e\}$", GRN)
    node(ax, 0.8, 0.5, r"$H$", GRN)
    node(ax, 0.8, 0.12, r"$G$", GRN)
    edge(ax, (0.8, 0.88), (0.8, 0.5))
    edge(ax, (0.8, 0.5), (0.8, 0.12))
    for y in (0.88, 0.5, 0.12):
        ax.add_patch(FancyArrowPatch((0.3, y), (0.7, y), arrowstyle="<|-|>",
                                     mutation_scale=22, color=DIM, lw=2, ls="--"))


def roots_unity5(ax):
    ax.set_aspect("equal")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.45)
    ax.axis("off")
    ax.axhline(0, color=DIM, lw=1.2)
    ax.axvline(0, color=DIM, lw=1.2)
    ax.add_patch(Circle((0, 0), 1, fill=False, ec=DIM, ls="--", lw=1.5))
    pts = [(np.cos(2 * np.pi * k / 5), np.sin(2 * np.pi * k / 5)) for k in range(5)]
    ax.add_patch(Polygon(pts, closed=True, fc=ACC, alpha=0.12, ec=ACC, lw=2))
    for k, (x, y) in enumerate(pts):
        ax.plot(x, y, "o", color=YEL if k else DIM, ms=14)
        lab = "1" if k == 0 else (r"$\zeta$" if k == 1 else r"$\zeta^{%d}$" % k)
        ax.text(1.28 * x, 1.25 * y, lab, color=FG, fontsize=26, ha="center", va="center")
    ax.annotate("", xy=pts[4], xytext=pts[1],
                arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=2.5, mutation_scale=22))
    ax.text(0.42, 0.18, r"$\sigma_4$", color=RED, fontsize=24, va="center")


def finite_lattice(ax):
    lattice(ax, {
        "64": (0.5, 0.9, r"$\mathbb{F}_{64}$", YEL),
        "4": (0.2, 0.5, r"$\mathbb{F}_{4}$"),
        "8": (0.8, 0.5, r"$\mathbb{F}_{8}$"),
        "2": (0.5, 0.1, r"$\mathbb{F}_{2}$", YEL),
    }, [("64", "4", "3", (-0.05, 0.02)), ("64", "8", "2", (0.05, 0.02)),
        ("4", "2", "2", (-0.05, -0.02)), ("8", "2", "3", (0.05, -0.02))], size=28)


def square_roots(ax):
    ax.set_aspect("equal")
    ax.set_xlim(-1.75, 1.75)
    ax.set_ylim(-1.5, 1.5)
    ax.axis("off")
    ax.axhline(0, color=DIM, lw=1.2)
    ax.axvline(0, color=DIM, lw=1.2)
    pts = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    labs = [r"$\beta$", r"$i\beta$", r"$-\beta$", r"$-i\beta$"]
    offs = [(0.3, 0.15), (0.3, 0.12), (-0.3, 0.15), (0.35, -0.12)]
    ax.add_patch(Polygon(pts, closed=True, fc=ACC, alpha=0.15, ec=ACC, lw=2.5))
    for (x, y), l, o in zip(pts, labs, offs):
        ax.plot(x, y, "o", color=YEL, ms=15)
        ax.text(x + o[0], y + o[1], l, color=FG, fontsize=26, ha="center", va="center")
    a = FancyArrowPatch((0.8, 0.55), (0.55, 0.8), connectionstyle="arc3,rad=0.35",
                        arrowstyle="-|>", mutation_scale=22, color=RED, lw=2.5)
    ax.add_patch(a)
    ax.text(0.95, 0.95, r"$\sigma$", color=RED, fontsize=26)
    ax.text(-1.6, -1.35, r"$\tau$: đối xứng qua trục thực", color=GRN, fontsize=20)


def quintic_graph(ax):
    x = np.linspace(-2.05, 2.0, 400)
    y = x ** 5 - 6 * x + 3
    ax.set_facecolor("none")
    ax.plot(x, y, color=ACC, lw=3)
    ax.axhline(0, color=DIM, lw=1.5)
    ax.axvline(0, color=DIM, lw=1)
    ax.set_ylim(-22, 26)
    for xs in np.roots([1, 0, 0, 0, -6, 3]):
        if abs(xs.imag) < 1e-9:
            ax.plot(xs.real, 0, "o", color=YEL, ms=13)
    for s in ax.spines.values():
        s.set_color(DIM)
    ax.tick_params(colors=FG, labelsize=13)
    ax.set_title(r"$y=x^5-6x+3$", color=FG, fontsize=20)
