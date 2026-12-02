"""Hình minh họa cho video Giả thuyết Riemann (tính bằng mpmath, có bộ nhớ đệm)."""
import functools
import math

import mpmath as mp
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch

FG = "#e8eef7"
ACC = "#7fdbff"
YEL = "#ffd166"
RED = "#ef476f"
GRN = "#06d6a0"
DIM = "#8899aa"
PANEL = "#16283f"


def _axes_style(ax, xlabel=None, ylabel=None):
    ax.set_facecolor("none")
    for s in ax.spines.values():
        s.set_color(DIM)
    ax.tick_params(colors=FG, labelsize=15)
    if xlabel:
        ax.set_xlabel(xlabel, color=FG, fontsize=18)
    if ylabel:
        ax.set_ylabel(ylabel, color=FG, fontsize=18)
    ax.grid(color="#22344d", lw=0.8)


@functools.lru_cache(None)
def zeros(n):
    return [float(mp.zetazero(k).imag) for k in range(1, n + 1)]


@functools.lru_cache(None)
def primes_upto(n):
    s = np.ones(n + 1, bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


# ---------------------------------------------------------------- 1. π(x)
def prime_count(ax):
    X = 1000
    ps = primes_upto(X)
    x = np.arange(2, X + 1)
    pi = np.searchsorted(ps, x, side="right")
    ax.step(x, pi, where="post", color=YEL, lw=2.5, label=r"$\pi(x)$")
    ax.plot(x, x / np.log(x), color=RED, lw=2, label=r"$x/\ln x$")
    li = [float(mp.li(v) - mp.li(2)) for v in x[::10]]
    ax.plot(x[::10], li, color=ACC, lw=2, label=r"$\mathrm{Li}(x)$")
    _axes_style(ax, "x")
    ax.legend(fontsize=18, facecolor=PANEL, edgecolor=DIM, labelcolor=FG, loc="upper left")


# ---------------------------------------------------------------- 2. mặt phẳng phức & dải tới hạn
def strip(ax, show_zeros=True, show_trivial=True, show_line=True, sym=False):
    ax.set_xlim(-7, 3.2)
    ax.set_ylim(-35, 35)
    ax.set_facecolor("none")
    ax.axhline(0, color=DIM, lw=1.3)
    ax.axvline(0, color=DIM, lw=1.3)
    ax.add_patch(Rectangle((0, -35), 1, 70, fc=ACC, alpha=0.13, ec="none"))
    ax.axvline(1, color=ACC, lw=1.2, ls=":")
    ax.add_patch(Rectangle((1, -35), 2.2, 70, fc=GRN, alpha=0.06, ec="none"))
    ax.text(2.1, 30, r"$\sigma>1$" + "\nchuỗi hội tụ", color=GRN, fontsize=15, ha="center", va="top")
    if show_line:
        ax.axvline(0.5, color=YEL, lw=2.5)
        ax.text(0.5, -33, r"$\sigma=\frac{1}{2}$", color=YEL, fontsize=19, ha="center", va="bottom",
                bbox=dict(fc="#0f1b2d", ec="none", pad=1))
    ax.plot(1, 0, "x", color=RED, ms=14, mew=3)
    ax.text(1.15, 1.5, "cực s=1", color=RED, fontsize=14)
    if show_trivial:
        for k in (-2, -4, -6):
            ax.plot(k, 0, "o", color=RED, ms=10)
        ax.text(-4, 3, "không điểm tầm thường", color=RED, fontsize=14, ha="center")
    if show_zeros:
        for g in zeros(5):
            ax.plot([0.5, 0.5], [g, -g], "o", color=YEL, ms=9)
    if sym:
        ax.plot([0.28, 0.72, 0.28, 0.72], [22, 22, -22, -22], "o", color=GRN, ms=10)
        ax.text(-0.15, 22, r"$\rho$", color=GRN, fontsize=18, ha="right", va="center")
        ax.text(1.0, 22, r"$1-\bar\rho$", color=GRN, fontsize=18, va="center")
        ax.text(-0.15, -22, r"$\bar\rho$", color=GRN, fontsize=18, ha="right", va="center")
        ax.text(1.0, -22, r"$1-\rho$", color=GRN, fontsize=18, va="center")
    ax.set_xticks([-6, -4, -2, 0, 1, 2])
    ax.tick_params(colors=FG, labelsize=14)
    for s in ax.spines.values():
        s.set_color(DIM)
    ax.text(3.1, -2.5, r"$\sigma$", color=FG, fontsize=18, ha="right")
    ax.text(0.15, 33.5, r"$t$", color=FG, fontsize=18, va="top")


def strip_basic(ax):
    strip(ax, show_zeros=False, show_trivial=False, show_line=False)


def strip_trivial(ax):
    strip(ax, show_zeros=False, show_trivial=True, show_line=False)


def strip_sym(ax):
    strip(ax, show_zeros=False, show_trivial=True, show_line=True, sym=True)


def strip_full(ax):
    strip(ax)


# ---------------------------------------------------------------- 3. |ζ| trên dải
@functools.lru_cache(None)
def _abs_grid():
    sig = np.linspace(-0.5, 1.5, 81)
    ts = np.linspace(0.5, 45, 360)
    Z = np.array([[abs(complex(mp.zeta(complex(s, t)))) for s in sig] for t in ts])
    return sig, ts, Z


def abs_heat(ax):
    sig, ts, Z = _abs_grid()
    ax.imshow(np.log(Z + 1e-3), origin="lower", aspect="auto", extent=[sig[0], sig[-1], ts[0], ts[-1]],
              cmap="magma", vmin=-3, vmax=1.6)
    ax.axvline(0.5, color=ACC, lw=1.2, ls="--")
    ax.axvline(0, color=FG, lw=0.8, ls=":")
    ax.axvline(1, color=FG, lw=0.8, ls=":")
    _axes_style(ax, r"$\sigma$", r"$t$")
    ax.grid(False)
    ax.set_title("chấm tối = không điểm", color=FG, fontsize=17)


# ---------------------------------------------------------------- 4. đường cong ζ(1/2+it)
@functools.lru_cache(None)
def _curve(t1):
    ts = np.linspace(0, t1, 1800)
    v = np.array([complex(mp.zeta(complex(0.5, t))) for t in ts])
    return ts, v


def zeta_curve(ax):
    ts, v = _curve(40.0)
    ax.plot(v.real, v.imag, color=ACC, lw=1.8)
    ax.plot(0, 0, "o", color=YEL, ms=12)
    ax.set_aspect("equal")
    _axes_style(ax, r"Re $\zeta$", r"Im $\zeta$")
    ax.set_xlim(-1.6, 3.4)
    ax.set_ylim(-2.2, 2.2)
    ax.set_title(r"$0\leq t\leq 40$", color=FG, fontsize=17)
    ax.annotate("đi qua gốc tại mỗi không điểm", xy=(0, 0), xytext=(0.9, -1.8), color=YEL, fontsize=15,
                arrowprops=dict(arrowstyle="->", color=YEL))


# ---------------------------------------------------------------- 5. Hardy Z(t)
@functools.lru_cache(None)
def _Z(t0, t1, n):
    ts = np.linspace(t0, t1, n)
    return ts, np.array([float(mp.siegelz(t)) for t in ts])


def hardy_Z(ax, t1=50, mark=True):
    ts, z = _Z(0.0, float(t1), 1500)
    ax.plot(ts, z, color=ACC, lw=2.2)
    ax.axhline(0, color=DIM, lw=1.3)
    if mark:
        for g in zeros(10):
            if g < t1:
                ax.plot(g, 0, "o", color=YEL, ms=10)
    _axes_style(ax, "t", "Z(t)")
    ax.set_xlim(0, t1)


def hardy_Z_zoom(ax):
    ts, z = _Z(12.0, 16.0, 400)
    ax.plot(ts, z, color=ACC, lw=2.5)
    ax.axhline(0, color=DIM, lw=1.3)
    for t, c in ((14.0, RED), (15.0, GRN)):
        val = float(mp.siegelz(t))
        ax.plot(t, val, "o", color=c, ms=13)
        ax.text(t, val + (0.25 if val > 0 else -0.4), "Z(%g) ≈ %.3f" % (t, val), color=c, fontsize=13, ha="center")
    ax.plot(zeros(1)[0], 0, "*", color=YEL, ms=22)
    ax.text(zeros(1)[0], 0.35, "14.1347...", color=YEL, fontsize=13, ha="right")
    _axes_style(ax, "t", "Z(t)")
    ax.set_ylim(-1.4, 1.6)


# ---------------------------------------------------------------- 6. N(T)
def count_N(ax):
    T = np.linspace(10, 100, 800)
    zs = np.array(zeros(29))
    N = np.array([np.sum(zs <= t) for t in T])
    a = T / (2 * np.pi)
    smooth = a * np.log(a) - a + 7 / 8
    ax.step(T, N, where="post", color=YEL, lw=2.5, label="N(T) thật")
    ax.plot(T, smooth, color=ACC, lw=2, ls="--", label=r"$\frac{T}{2\pi}\ln\frac{T}{2\pi}-\frac{T}{2\pi}+\frac{7}{8}$")
    _axes_style(ax, "T", "N(T)")
    ax.legend(fontsize=17, facecolor=PANEL, edgecolor=DIM, labelcolor=FG, loc="upper left")


# ---------------------------------------------------------------- 7. công thức hiện
@functools.lru_cache(None)
def _psi_data():
    X = 50
    xs = np.linspace(1.5, X, 1600)
    ps = primes_upto(X)
    lam = {}
    for p in ps:
        q = p
        while q <= X:
            lam[q] = math.log(p)
            q *= p
    keys = np.array(sorted(lam))
    cum = np.cumsum([lam[k] for k in keys])
    psi = np.array([cum[np.searchsorted(keys, x, side="right") - 1] if x >= 2 else 0 for x in xs])
    gs = zeros(100)

    def approx(n):
        out = xs - math.log(2 * math.pi) - 0.5 * np.log(1 - xs ** -2.0)
        for g in gs[:n]:
            rho = complex(0.5, g)
            out = out - 2 * np.real(np.exp(rho * np.log(xs)) / rho)
        return out
    return xs, psi, approx(3), approx(100)


def explicit(ax):
    xs, psi, a3, a100 = _psi_data()
    ax.plot(xs, psi, color=YEL, lw=3, label=r"$\psi(x)$ (bậc thang theo số nguyên tố)")
    ax.plot(xs, a3, color=RED, lw=1.6, alpha=0.9, label="dùng 3 không điểm")
    ax.plot(xs, a100, color=ACC, lw=1.6, label="dùng 100 không điểm")
    _axes_style(ax, "x")
    ax.legend(fontsize=16, facecolor=PANEL, edgecolor=DIM, labelcolor=FG, loc="upper left")


# ---------------------------------------------------------------- 8. lịch sử kiểm chứng
def history(ax):
    data = [("Riemann 1859", 3), ("Gram 1903", 15), ("Titchmarsh 1936", 1041), ("Turing 1953", 1104),
            ("Lehmer 1956", 2.5e4), ("Brent 1979", 8.1e7), ("van de Lune 1986", 1.5e9),
            ("Wedeniwski 2004", 9e11), ("Gourdon 2004", 1e13)]
    names = [d[0] for d in data]
    vals = [d[1] for d in data]
    y = np.arange(len(data))
    ax.barh(y, vals, color=ACC, height=0.6)
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels(names, color=FG, fontsize=15)
    ax.invert_yaxis()
    for yi, v in zip(y, vals):
        ax.text(v * 1.5, yi, "%.3g" % v if v >= 1e4 else str(int(v)), color=YEL, fontsize=14, va="center")
    _axes_style(ax, "số không điểm đầu tiên đã kiểm (thang log)")
    ax.set_xlim(1, 1e15)


# ---------------------------------------------------------------- 9. sóng từ một không điểm
def waves(ax):
    x = np.linspace(2, 60, 1500)
    for g, c in zip(zeros(3), (YEL, ACC, GRN)):
        rho = complex(0.5, g)
        ax.plot(x, -2 * np.real(np.exp(rho * np.log(x)) / rho), color=c, lw=2,
                label=r"$\gamma=%.2f$" % g)
    ax.axhline(0, color=DIM, lw=1)
    _axes_style(ax, "x")
    ax.legend(fontsize=16, facecolor=PANEL, edgecolor=DIM, labelcolor=FG, loc="upper left", ncol=3)
    ax.set_title("sóng của từng không điểm: biên độ " + r"$\sqrt{x}$", color=FG, fontsize=17)
