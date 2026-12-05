"""Video: Giả thuyết Riemann bằng hình ảnh: vì sao mọi thứ nằm trên đường 1/2, và ta kiểm tra nó thế nào.

Mọi đường cong và con số đều tính thật bằng mpmath (data.py). Chạy:  python3 scenes.py --work work
"""
import math
import os
import sys

import numpy as np
from matplotlib.patches import Rectangle

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from video_kit.engine import Scene, main, ease  # noqa: E402
from video_kit.draw import (BG, FG, DIM, FAINT, PANEL, BLUE, YEL, RED, GRN, PUR, ORA,  # noqa: E402
                            stage, text, header, caption, arrow, dot, poly, card, check, lerp, mix)
import data  # noqa: E402

D = data.get()
ZEROS = D["zeros"]
SCENES = []


def scene(name, beats, chapter=None, part="", pad_end=0.0):
    def deco(f):
        SCENES.append(Scene(name, beats, f, chapter, part, pad_end))
        return f
    return deco


def graph(fig, rect, xlim, ylim, alpha=1.0, xlabel=None, ylabel=None, grid=True, ticks=True):
    ax = fig.add_axes(rect)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_facecolor("none")
    for s in ax.spines.values():
        s.set_color(DIM)
        s.set_alpha(alpha)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(colors=FG, labelsize=16)
    if not ticks:
        ax.set_xticks([])
        ax.set_yticks([])
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_alpha(alpha)
    if grid:
        ax.grid(color=FAINT, lw=0.8, alpha=alpha)
    if xlabel:
        ax.set_xlabel(xlabel, color=FG, fontsize=20, alpha=alpha)
    if ylabel:
        ax.set_ylabel(ylabel, color=FG, fontsize=20, alpha=alpha)
    return ax


def strip(ax, x0, y0, w, h, tmax, alpha=1.0, line=True):
    """Vẽ dải tới hạn: trục σ nằm ngang (0..1 ứng với độ rộng w), trục t thẳng đứng (0..tmax)."""
    ax.add_patch(Rectangle((x0, y0), w, h, fc="#15304d", ec="none", alpha=0.7 * alpha))
    arrow(ax, (x0 - 0.4 * w, y0), (x0 + 1.5 * w, y0), DIM, alpha, lw=2, ms=16)
    arrow(ax, (x0, y0), (x0, y0 + h + 0.4), DIM, alpha, lw=2, ms=16)
    ax.plot([x0 + w, x0 + w], [y0, y0 + h], color=DIM, lw=1.5, alpha=alpha, ls=":")
    if line:
        ax.plot([x0 + w / 2, x0 + w / 2], [y0, y0 + h], color=YEL, lw=2.5, alpha=alpha, ls="--")
    text(ax, x0, y0 - 0.35, "0", 18, DIM, alpha)
    text(ax, x0 + w / 2, y0 - 0.35, "½", 20, YEL, alpha)
    text(ax, x0 + w, y0 - 0.35, "1", 18, DIM, alpha)
    text(ax, x0 + 1.5 * w + 0.1, y0 - 0.3, "σ", 20, DIM, alpha)
    text(ax, x0 - 0.25, y0 + h + 0.35, "t", 20, DIM, alpha)


def tpos(t, y0, h, tmax):
    return y0 + h * t / tmax


# =====================================================================================  1. MỞ ĐẦU
@scene("intro", [
    "Hai, ba, năm, bảy, mười một, mười ba. Số nguyên tố là những số chỉ chia hết cho một và chính nó. "
    "Chúng là những viên gạch tạo nên mọi số tự nhiên.",
    "Nhưng chúng xuất hiện thật lộn xộn: có lúc sát nhau như mười một và mười ba, có lúc cách nhau rất xa. "
    "Không có công thức nào cho biết số nguyên tố tiếp theo.",
    "Năm 1859, Ri man phát hiện ra rằng sự lộn xộn ấy bị điều khiển bởi các điểm không của một hàm số. "
    "Và ông đoán: tất cả những điểm đó nằm trên đúng một đường thẳng, đường một phần hai. "
    "Hơn một trăm sáu mươi năm, chưa ai chứng minh được. Đó là giả thuyết Ri man, bài toán triệu đô.",
    {"say": "Video này sẽ cho bạn nhìn thấy: vì sao các điểm không điều khiển số nguyên tố, vì sao lại là một phần hai, "
            "và người ta kiểm tra nó bằng cách nào.", "hold": 1.0},
], chapter="Số nguyên tố: lộn xộn hay có quy luật?", part="Mở đầu")
def _(fig, c):
    ax = stage(fig)
    out = 1 - c.p(3, 1.0)
    primes = set(int(p) for p in D["primes"][:30])
    n_show = c.span(0, 1) * 100
    for n in range(1, 101):
        r, col = divmod(n - 1, 10)
        x, y = 3.3 + col * 0.95, 8.0 - r * 0.72
        isp = n in primes
        a = (1 if n <= n_show else 0.25) * out
        if isp and n <= n_show:
            card(ax, x - 0.4, y - 0.3, 0.8, 0.6, ec=YEL, fc="#3a2f12", alpha=a, lw=2)
        text(ax, x, y, str(n), 22, YEL if (isp and n <= n_show) else DIM, a, weight="bold" if isp else "normal")
    # khoảng cách
    a1 = c.p(1, 0.6) * out
    if a1 > 0:
        gaps = [(11, 13, GRN), (89, 97, RED)]
        for p, q, col in gaps:
            for n in (p, q):
                r, cc = divmod(n - 1, 10)
                x, y = 3.3 + cc * 0.95, 8.0 - r * 0.72
                ax.add_patch(__import__("matplotlib").patches.Circle((x, y), 0.42, fc="none", ec=col, lw=3, alpha=a1))
        text(ax, 14.0, 6.9, "11, 13: sát nhau", 24, GRN, a1)
        text(ax, 14.0, 1.6, "89 … 97: cách 8", 24, RED, a1)
    # Riemann + tiêu đề
    a2 = c.p(2, 0.8) * out
    caption(fig, "1859 — Riemann: các 'điểm không' điều khiển số nguyên tố", a2)
    at = c.p(3, 1.2)
    text(ax, 8, 5.6, "Giả thuyết Riemann", 64, YEL, at, weight="bold")
    text(ax, 8, 4.4, "vì sao mọi thứ nằm trên đường ½ ?", 44, FG, at)
    text(ax, 8, 3.1, "nhìn bằng mắt  ·  số liệu tính thật  ·  cách kiểm chứng", 28, BLUE, c.p(3, 1.0, delay=1.5))


# =====================================================================================  2. EUCLID
@scene("euclid", [
    "Trước hết, có bao nhiêu số nguyên tố? Hơn hai nghìn năm trước, Ơ clít trả lời bằng một mẹo rất đẹp.",
    "Giả sử chỉ có hữu hạn số nguyên tố, chẳng hạn hai, ba, năm, bảy. Nhân tất cả lại rồi cộng một: hai trăm mười một.",
    {"say": "Chia hai trăm mười một cho hai, cho ba, cho năm, cho bảy: lần nào cũng dư một. "
            "Nó không chia hết cho số nguyên tố nào trong danh sách.", "hold": 0.5},
    "Nhưng mọi số lớn hơn một đều có ít nhất một ước nguyên tố. Ước đó phải là một số nguyên tố mới, nằm ngoài danh sách. "
    "Vậy danh sách nào cũng thiếu: số nguyên tố là vô hạn.",
    {"say": "Một lưu ý nhỏ mà nhiều người nhầm: số mới này không nhất thiết là số nguyên tố. Nhân sáu số nguyên tố đầu rồi cộng một "
            "được ba mươi nghìn không trăm ba mươi mốt, bằng năm mươi chín nhân năm trăm lẻ chín. "
            "Nhưng năm mươi chín và năm trăm lẻ chín đều là những số nguyên tố mới. Lập luận vẫn đứng vững.", "hold": 0.8},
], chapter="Euclid: vì sao số nguyên tố là vô hạn", part="Phần 1 · Số nguyên tố")
def _(fig, c):
    header(fig, "Chứng minh của Euclid", "Phần 1 · Số nguyên tố")
    ax = stage(fig)
    A = 1 - c.p(4, 0.6)
    if A > 0:
        ps = [2, 3, 5, 7]
        for i, p in enumerate(ps):
            ai = c.p(1, 0.4, delay=2.5 + 0.4 * i) * A
            card(ax, 1.3 + i * 1.6, 6.2, 1.2, 1.0, ec=YEL, fc="#3a2f12", alpha=ai, lw=2)
            text(ax, 1.9 + i * 1.6, 6.7, str(p), 34, YEL, ai, weight="bold")
        text(ax, 4.4, 7.7, "giả sử chỉ có:", 26, DIM, c.p(1, 0.5, delay=1.5) * A)
        an = c.p(1, 0.6, delay=6.5) * A
        text(ax, 10.6, 6.7, "2·3·5·7 + 1 = ", 36, FG, an)
        text(ax, 14.0, 6.7, "211", 44, BLUE, c.p(1, 0.6, delay=8.0) * A, weight="bold")
        for i, p in enumerate(ps):
            ai = c.p(2, 0.4, delay=1.5 + 1.1 * i) * A
            x = 2.2 + i * 3.4
            text(ax, x, 4.6, f"211 : {p}", 30, FG, ai)
            text(ax, x, 3.8, "dư 1", 30, RED, c.p(2, 0.4, delay=2.0 + 1.1 * i) * A, weight="bold")
        a3 = c.p(3, 0.6) * A
        if a3 > 0:
            caption(fig, "Ước nguyên tố của 211 nằm NGOÀI danh sách ⟹ danh sách nào cũng thiếu", a3, color=YEL)
    B = c.p(4, 0.6)
    if B > 0:
        text(ax, 8, 6.8, "2·3·5·7·11·13 + 1 = 30031", 40, FG, B)
        text(ax, 8, 5.5, "= 59 × 509", 44, ORA, c.p(4, 0.6, delay=7.0), weight="bold")
        text(ax, 8, 4.3, "không phải số nguyên tố…", 30, DIM, c.p(4, 0.6, delay=8.5))
        text(ax, 8, 3.2, "nhưng 59 và 509 là số nguyên tố MỚI  ✓", 32, GRN, c.p(4, 0.6, delay=12.0), weight="bold")


# =====================================================================================  3. MẬT ĐỘ
@scene("density", [
    "Vậy số nguyên tố thưa dần như thế nào? Đếm xem có bao nhiêu số nguyên tố không vượt quá x, ta được một cầu thang, gọi là pi của x.",
    "Cậu bé Gau xơ mười lăm tuổi nhận ra: quanh số x, cứ khoảng 'lô ga rít tự nhiên của x' số thì có một số nguyên tố. "
    "Quanh một nghìn, cứ bảy số có một. Quanh một triệu, cứ mười bốn số có một.",
    {"say": "Cộng dồn mật độ ấy, ta được một đường cong trơn, ôm sát cầu thang đến kinh ngạc. "
            "Câu hỏi thật sự là: cầu thang lệch khỏi đường cong bao nhiêu? Đó là chỗ Ri man bước vào.", "hold": 0.5},
], chapter="Gauss: mật độ 1/ln x", part="Phần 1 · Số nguyên tố")
def _(fig, c):
    header(fig, "Số nguyên tố thưa dần thế nào?", "Phần 1 · Số nguyên tố")
    z = c.p(2, 2.5, delay=1.0)                      # phóng to từ 100 lên 10000
    xmax = 100 * (100 ** z)
    a = c.p(0, 0.6)
    ax = graph(fig, (0.08, 0.14, 0.55, 0.68), (0, xmax), (0, float(D["pi"][int(xmax)]) * 1.15), a, "x", "π(x)")
    n = int(xmax)
    xs = np.arange(0, n + 1)
    grow = c.span(0, 0)
    m = max(2, int(n * min(1, 0.2 + grow)))
    ax.step(xs[:m], D["pi"][:m], where="post", color=YEL, lw=3, alpha=a)
    al = c.p(2, 0.8)
    ax.plot(xs[2:], D["li"][2:n + 1], color=BLUE, lw=3, alpha=al)
    sa = stage(fig)
    if al > 0:
        text(sa, 3.3, 7.0, "π(x): đếm thật", 24, YEL, al, ha="left")
        text(sa, 3.3, 6.4, "Li(x): đường cong của Gauss", 24, BLUE, al, ha="left")
    a1 = c.p(1, 0.6)
    if a1 > 0:
        card(sa, 10.9, 2.0, 4.6, 5.0, ec=DIM, alpha=a1, lw=1.5)
        text(sa, 13.2, 6.5, "cứ ~ln x số có 1 số nguyên tố", 20, DIM, a1)
        rows = [("x", "ln x"), ("1 000", "6.9"), ("1 000 000", "13.8"), ("10¹⁰⁰", "230")]
        for i, (u, v) in enumerate(rows):
            ai = a1 * (1 if i == 0 else c.p(1, 0.4, delay=4 + 2.5 * (i - 1)))
            col = DIM if i == 0 else FG
            text(sa, 12.1, 5.6 - i * 0.95, u, 26, col, ai)
            text(sa, 14.5, 5.6 - i * 0.95, v, 26, GRN if i else col, ai)
    caption(fig, "Câu hỏi thật: cầu thang LỆCH khỏi đường cong bao nhiêu?", c.p(2, 0.8, delay=5), color=YEL)


# =====================================================================================  4. EULER
@scene("euler", [
    "Cây cầu đầu tiên là của Ơ le. Mỗi số tự nhiên ghép được duy nhất một cách từ các số nguyên tố, "
    "giống như mỗi mô hình Lê gô ghép từ những viên gạch cố định. Mười hai bằng hai nhân hai nhân ba.",
    "Ơ le viết ra tích này: một cộng một phần hai cộng một phần bốn cộng..., nhân với một cộng một phần ba cộng một phần chín cộng..., "
    "cứ thế cho mọi số nguyên tố. Khai triển ra: lấy một phần bốn từ ngoặc của hai, một phần ba từ ngoặc của ba, "
    "và số một từ mọi ngoặc khác, ta được một phần mười hai.",
    "Vì mỗi số ghép được đúng một cách, mỗi phân số một phần n xuất hiện đúng một lần. "
    "Tổng của mọi một phần n bằng tích trên các số nguyên tố.",
    {"say": "Mà tổng một cộng một phần hai cộng một phần ba cộng ... lớn vô hạn: một phần ba với một phần tư đã hơn một nửa, "
            "bốn số tiếp theo lại hơn một nửa, cứ thế mãi. Nếu chỉ có hữu hạn số nguyên tố, vế phải là một số hữu hạn. "
            "Vậy số nguyên tố là vô hạn: một chứng minh thứ hai, và nó cho thấy số nguyên tố được cất giấu bên trong hàm này.", "hold": 0.5},
    "Thay một phần n bằng một phần n mũ s, ta được hàm dê ta: dê ta của s. Ri man cho s là số phức, "
    "và đó là nơi mọi bí mật nằm.",
], chapter="Euler: số nguyên tố giấu trong hàm zeta", part="Phần 1 · Số nguyên tố")
def _(fig, c):
    header(fig, "Euler: tổng trên mọi số = tích trên số nguyên tố", "Phần 1 · Số nguyên tố")
    ax = stage(fig)
    A = 1 - c.p(3, 0.6)
    if A > 0:
        a0 = c.p(0, 0.6) * A
        # 12 = 2·2·3 bằng gạch
        cols = {2: YEL, 3: BLUE}
        for i, p in enumerate([2, 2, 3]):
            ai = c.p(0, 0.4, delay=7.5 + 0.4 * i) * A
            card(ax, 8.5 + i * 1.3, 6.5, 1.1, 0.9, ec=cols[p], fc="#1b2c45", alpha=ai, lw=2.5)
            text(ax, 9.05 + i * 1.3, 6.95, str(p), 30, cols[p], ai, weight="bold")
        text(ax, 6.8, 6.95, "12  =", 36, FG, c.p(0, 0.5, delay=7.0) * A)
        # tích Euler
        a1 = c.p(1, 0.6) * A
        y = 5.0
        brs = [(2, ["1", "½", "¼", "⅛", "…"]), (3, ["1", "⅓", "⅑", "…"]), (5, ["1", "⅕", "…"])]
        x = 0.5
        pick = {2: 2, 3: 1, 5: 0}
        sel = c.p(1, 0.6, delay=10.0)
        for p, items in brs:
            text(ax, x, y, "(", 54, DIM, a1)
            x += 0.4
            for k, it in enumerate(items):
                hl = sel if pick[p] == k else 0
                if hl > 0:
                    card(ax, x - 0.05, y - 0.45, 0.25 + 0.3 * len(it), 0.9, ec=YEL, fc="#3a2f12", alpha=a1 * hl, lw=2.5)
                text(ax, x + 0.1 + 0.15 * len(it), y, it, 30, YEL if hl > 0.5 else FG, a1, weight="bold" if hl > 0.5 else "normal")
                x += 0.4 + 0.3 * len(it)
                if k < len(items) - 1:
                    text(ax, x + 0.05, y, "+", 26, DIM, a1)
                    x += 0.4
            text(ax, x, y, ")", 54, DIM, a1)
            x += 0.55
        text(ax, x + 0.2, y, "· · ·", 30, DIM, a1)
        text(ax, 8, 3.6, "¼ · ⅓ · 1 · 1 · …  =  1/12", 34, YEL, c.p(1, 0.6, delay=12.5) * A)
        a2 = c.p(2, 0.6) * A
        text(ax, 8, 2.0, r"$1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}+\cdots\;=\;\prod_{p}\ \frac{1}{1-1/p}$", 40, FG, a2)
    B = c.p(3, 0.6) * (1 - c.p(4, 0.6))
    if B > 0:
        # chuỗi điều hòa bằng các thanh
        groups = [(1, 1), (2, 2), (3, 4), (5, 8), (9, 16)]
        x0, y0, sc = 1.0, 2.2, 3.0
        for gi, (a, b) in enumerate(groups):
            ag = c.p(3, 0.5, delay=2.0 + 1.6 * gi) * B
            x = x0 + gi * 2.9
            h = 0
            for n in range(a, b + 1):
                hh = sc / n
                col = [YEL, ORA, BLUE, GRN, PUR][gi]
                ax.add_patch(Rectangle((x, y0 + h), 2.2, hh, fc=col, ec=BG, lw=1.5, alpha=0.75 * ag))
                if hh > 0.45:
                    text(ax, x + 1.1, y0 + h + hh / 2, f"1/{n}", 18, BG, ag, weight="bold")
                h += hh
            text(ax, x + 1.1, y0 - 0.4, f"{a}…{b}" if a != b else f"{a}", 18, DIM, ag)
            if gi >= 2:
                ax.plot([x - 0.1, x + 2.3], [y0 + sc / 2, y0 + sc / 2], color=RED, lw=2.5, ls="--", alpha=ag)
                text(ax, x + 1.1, y0 + sc / 2 + 0.95 + 0.25, "> ½", 22, RED, ag, weight="bold")
        caption(fig, "Tổng → ∞  ⟹  không thể chỉ có hữu hạn số nguyên tố", c.p(3, 0.6, delay=11), color=YEL)
    C = c.p(4, 0.8)
    if C > 0:
        text(ax, 8, 5.6, r"$\zeta(s)=1+\frac{1}{2^s}+\frac{1}{3^s}+\frac{1}{4^s}+\cdots=\prod_p\frac{1}{1-p^{-s}}$", 46, FG, C)
        text(ax, 8, 3.6, "s = σ + i t   (số phức)", 38, YEL, c.p(4, 0.6, delay=4.0))


# =====================================================================================  5. ĐƯỜNG CONG ζ ĐI QUA GỐC
@scene("spiral", [
    "Số phức s có hai tọa độ: phần thực xích ma và phần ảo t. Hãy đi dọc đường thẳng xích ma bằng một phần hai, "
    "cho t tăng dần, và vẽ giá trị dê ta tương ứng trên mặt phẳng bên phải.",
    {"say": "Đường cong cuộn thành những vòng lớn. Và nhìn kìa: nó đi qua đúng điểm gốc! Lần đầu tiên ở t khoảng mười bốn phẩy một. "
            "Đó là một điểm không của hàm dê ta.", "hold": 0.3},
    {"say": "Rồi hai mươi mốt, hai mươi lăm, ba mươi phẩy bốn, ba mươi hai phẩy chín, ba mươi bảy phẩy sáu, bốn mươi... "
            "Mỗi lần đường cong chạm gốc, ta có một điểm không, và đánh dấu nó lên dải bên trái.", "hold": 2.0},
    {"say": "Còn nếu đi dọc đường xích ma bằng không phẩy bảy lăm thì sao? Đường cong vòng qua vòng lại, có lúc rất sát gốc, "
            "nhưng không bao giờ chạm. Giả thuyết Ri man nói: mọi điểm không như vậy đều nằm trên đường một phần hai, "
            "không lệch đi một chút nào.", "hold": 1.0},
], chapter="Đường cong ζ đi qua điểm gốc", part="Phần 2 · Các điểm không")
def _(fig, c):
    header(fig, "Đi dọc đường σ = ½ và nhìn ζ", "Phần 2 · Các điểm không")
    ax = stage(fig)
    tmax = 52
    x0, y0, w, h = 1.8, 1.0, 2.0, 6.6
    a = c.p(0, 0.6)
    strip(ax, x0, y0, w, h, tmax, a)
    for k in (10, 20, 30, 40, 50):
        text(ax, x0 - 0.45, tpos(k, y0, h, tmax), str(k), 16, DIM, a)
    # tiến trình t
    run1 = c.lin(0, 4.0, delay=c.dur(0) - 2.0) * 0.30 + c.lin(1, c.dur(1), delay=0) * 0.0
    prog = 0.0
    if c.on(0):
        # t chạy 0→14.5 trong cuối đoạn 0 + đoạn 1, rồi tới 52 trong đoạn 2
        p1 = c.lin(0, c.dur(0) + c.dur(1) * 0.6, delay=c.dur(0) * 0.6)
        p2 = c.lin(2, c.dur(2) + 1.5)
        prog = 15.2 / tmax * p1 + (1 - 15.2 / tmax) * p2
    tnow = prog * tmax
    ts = D["ts"]
    m = max(2, int(np.searchsorted(ts, tnow)))
    sig_hl = c.p(3, 0.8)
    # bên phải: mặt phẳng ζ
    pcx, pcy, ps = 10.0, 4.2, 1.45
    arrow(ax, (pcx - 2.4 * ps, pcy), (pcx + 2.6 * ps, pcy), DIM, a, lw=2, ms=16)
    arrow(ax, (pcx, pcy - 2.2 * ps), (pcx, pcy + 2.2 * ps), DIM, a, lw=2, ms=16)
    text(ax, pcx + 2.6 * ps, pcy - 0.4, "Re ζ", 20, DIM, a)
    text(ax, pcx + 0.15, pcy + 2.2 * ps + 0.1, "Im ζ", 20, DIM, a, ha="left")
    dot(ax, pcx, pcy, 0.13, RED, a, z=6)
    cv = D["c50"][:m]
    def clip(z):  # nén bán kính lớn (giữ nguyên hướng và điểm gốc) để đường cong vừa khung
        r = np.abs(z)
        f = np.where(r < 1.4, r, 1.4 + 0.55 * np.log1p(r - 1.4))
        return np.where(r > 0, z / np.maximum(r, 1e-12) * f, z)
    zz = clip(cv)
    ax.plot(pcx + ps * zz.real, pcy + ps * zz.imag, color=YEL, lw=2.5, alpha=a * (1 - 0.6 * sig_hl))
    if m > 2:
        dot(ax, pcx + ps * zz[-1].real, pcy + ps * zz[-1].imag, 0.12, YEL, a * (1 - sig_hl), z=7)
        # điểm hiện tại trên dải
        dot(ax, x0 + w / 2, tpos(tnow, y0, h, tmax), 0.12, YEL, a * (1 - sig_hl), z=7)
    # các không điểm đã tìm được
    for k, g in enumerate(ZEROS[ZEROS < tmax]):
        if g <= tnow:
            age = tnow - g
            flash = max(0.0, 1 - age / 3.0)
            dot(ax, x0 + w / 2, tpos(g, y0, h, tmax), 0.13 + 0.12 * flash, RED, 1.0, z=8)
            text(ax, x0 + w / 2 + 0.35, tpos(g, y0, h, tmax), f"{g:.2f}", 16, RED, 1.0, ha="left")
            if flash > 0:
                ax.add_patch(__import__("matplotlib").patches.Circle((pcx, pcy), 0.2 + 0.7 * (1 - flash), fc="none", ec=RED,
                                                                     lw=3, alpha=flash, zorder=8))
    nz = int(np.sum(ZEROS <= tnow))
    text(ax, 14.4, 7.6, f"t = {tnow:5.1f}", 28, YEL, a * (1 - sig_hl))
    text(ax, 14.4, 6.9, f"{nz} điểm không", 26, RED, a * (1 - sig_hl) * (nz > 0))
    # σ = 0.75
    if sig_hl > 0:
        k = c.lin(3, 6.0, delay=3.0)
        m2 = max(2, int(len(ts) * k))
        zz2 = clip(D["c75"][:m2])
        ax.plot(pcx + ps * zz2.real, pcy + ps * zz2.imag, color=BLUE, lw=3, alpha=sig_hl)
        ax.plot([x0 + 0.75 * w] * 2, [y0, tpos(ts[m2 - 1], y0, h, tmax)], color=BLUE, lw=3, alpha=sig_hl)
        text(ax, x0 + 0.75 * w + 0.15, y0 + h + 0.25, "σ = 0.75", 20, BLUE, sig_hl, ha="left")
        text(ax, 14.6, 7.6, "σ = 0.75:", 28, BLUE, sig_hl)
        text(ax, 14.6, 6.9, "không chạm gốc", 26, BLUE, sig_hl)
        caption(fig, "Giả thuyết Riemann: mọi điểm không trong dải đều nằm trên đường σ = ½", c.p(3, 0.8, delay=11), color=YEL)


# =====================================================================================  6. BẢN NHẠC CỦA SỐ NGUYÊN TỐ
@scene("music", [
    "Vì sao các điểm không lại quan trọng? Ri man tìm ra một công thức chính xác cho số nguyên tố, giống như một bản nhạc. "
    "Ta dùng một cầu thang có trọng số: mỗi khi gặp một số nguyên tố p, hay lũy thừa của nó, cầu thang bước lên một bậc cao lô ga p.",
    "Đoán thô: cầu thang này gần bằng đường thẳng y bằng x. Đó là nốt nhạc nền.",
    {"say": "Mỗi điểm không đóng góp một con sóng. Phần ảo của điểm không là tần số: điểm không càng cao, sóng càng dày. "
            "Cộng con sóng đầu tiên vào: đường thẳng bắt đầu uốn theo cầu thang.", "hold": 0.5},
    {"say": "Thêm vài con sóng nữa, rồi mười, rồi năm mươi, rồi một trăm. Nhìn kìa: các bậc thang hiện ra sắc nét, "
            "đúng tại các số nguyên tố! Số nguyên tố chính là bản hòa âm của các điểm không.", "hold": 3.0},
], chapter="Bản nhạc: mỗi điểm không là một con sóng", part="Phần 2 · Các điểm không")
def _(fig, c):
    header(fig, "Số nguyên tố = tổng các con sóng từ điểm không", "Phần 2 · Các điểm không")
    xs, psi, base, terms = D["wx"], D["wpsi"], D["wbase"], D["wterms"]
    a = c.p(0, 0.6)
    ax = graph(fig, (0.06, 0.33, 0.9, 0.52), (0, 50), (-2, 56), a, None, "ψ(x)")
    ax.step(xs, psi, where="post", color=DIM, lw=3, alpha=a)
    for p in D["primes"][D["primes"] < 50]:
        ax.text(p, -1.0, str(p), fontsize=13, color=YEL, alpha=a * 0.9, ha="center", va="top")
    # số sóng hiện tại
    if c.on(3):
        u = c.lin(3, c.dur(3) + 2.5)
        N = 1 + 99 * (u ** 2.2)
    elif c.on(2):
        N = c.p(2, 2.0, delay=4.0)
    else:
        N = 0.0
    n = int(N)
    fr = N - n
    curve = base + terms[:n].sum(0) + (terms[n] * fr if n < 100 else 0)
    al = c.p(1, 0.8)
    ax.plot(xs, curve, color=BLUE, lw=2.5, alpha=al)
    sa = stage(fig)
    if al > 0:
        text(sa, 3.8, 7.6, "— cầu thang thật (nhảy ln p tại mỗi số nguyên tố p)", 20, DIM, al, ha="left")
        text(sa, 3.8, 7.05, f"— nốt nền x  +  {n} con sóng" if c.on(2) else "— nốt nền: y = x", 20, BLUE, al, ha="left")
    # con sóng đơn
    if c.on(2):
        k = max(0, min(99, n - 1 if fr < 0.05 and n > 0 else n))
        a2 = c.p(2, 0.6)
        lim = 1.15 * np.abs(terms[k]).max()
        ax2 = graph(fig, (0.06, 0.07, 0.9, 0.2), (0, 50), (-lim, lim * 1.3), a2, None, None, grid=False)
        ax2.set_yticks([])
        ax2.plot(xs, terms[k], color=ORA, lw=2.5, alpha=a2)
        ax2.text(0.6, lim * 1.05, f"sóng số {k+1}:  điểm không ½ + {ZEROS[k]:.2f} i", fontsize=18, color=ORA, alpha=a2)


# =====================================================================================  7. VÌ SAO LÀ ½: ĐỒNG XU CÔNG BẰNG
@scene("coin", [
    "Bây giờ, vì sao lại là một phần hai? Mỗi con sóng to dần như x mũ phần thực của điểm không. "
    "Nếu phần thực là một phần hai, sóng lớn cỡ căn x.",
    {"say": "Căn x rất quen thuộc: tung một đồng xu công bằng n lần, độ chênh giữa số lần sấp và ngửa thường chỉ cỡ căn n. "
            "Đó là độ lệch tự nhiên của sự ngẫu nhiên.", "hold": 0.5},
    {"say": "Và đây là độ lệch thật của số nguyên tố, đã chia cho căn x, đo tới một triệu. "
            "Nó cứ dao động, nhưng luôn gọn trong một dải hẹp, đúng như tung đồng xu.", "hold": 0.5},
    {"say": "Nếu có một điểm không lệch khỏi đường, ví dụ phần thực là không phẩy tám, con sóng của nó sẽ to như x mũ không phẩy tám, "
            "lấn át mọi sóng khác: số nguyên tố sẽ có một kiểu thiên lệch kỳ lạ. Giả thuyết Ri man nói: không có chuyện đó. "
            "Số nguyên tố ngẫu nhiên đúng như một đồng xu công bằng, không hơn, không kém.", "hold": 1.0},
], chapter="Vì sao là ½: đồng xu công bằng", part="Phần 3 · Vì sao là ½")
def _(fig, c):
    header(fig, "Đường ½ = số nguyên tố ngẫu nhiên như đồng xu công bằng", "Phần 3 · Vì sao là ½")
    A = 1 - c.p(2, 0.6)
    if A > 0 and c.on(1):
        a = c.p(1, 0.6) * A
        n = 2000
        ax = graph(fig, (0.08, 0.16, 0.84, 0.66), (0, n), (-110, 110), a, "số lần tung n", "sấp − ngửa")
        rng = np.random.default_rng(3)
        k = int(n * c.lin(1, 6.0, delay=1.0))
        cols = [YEL, BLUE, GRN, ORA, PUR, RED]
        for i in range(6):
            w = np.cumsum(rng.choice([-1, 1], n))
            ax.plot(np.arange(max(1, k)), w[:max(1, k)], color=cols[i], lw=1.8, alpha=a * 0.85)
        nn = np.arange(n)
        ae = c.p(1, 0.6, delay=5.0) * A
        ax.plot(nn, 2 * np.sqrt(nn), color=FG, lw=3, ls="--", alpha=ae)
        ax.plot(nn, -2 * np.sqrt(nn), color=FG, lw=3, ls="--", alpha=ae)
        ax.text(1500, 92, "±2√n", fontsize=24, color=FG, alpha=ae)
    if not c.on(1):
        sa = stage(fig)
        a = c.p(0, 0.6)
        text(sa, 8, 6.2, r"độ lớn sóng  ≈  $x^{\,\mathrm{Re}\,\rho}$", 46, FG, a)
        text(sa, 8, 4.4, r"Re ρ = ½   ⟹   sóng ≈ $\sqrt{x}$", 46, YEL, c.p(0, 0.6, delay=6.0))
    B = c.p(2, 0.6) * (1 - c.p(3, 0.6))
    if B > 0:
        ax = graph(fig, (0.08, 0.16, 0.84, 0.66), (0, 1e6), (-1.6, 1.6), B, "x", "(ψ(x) − x) / √x")
        k = max(2, int(len(D["ex"]) * c.lin(2, 6.0, delay=1.0)))
        ax.fill_between(D["ex"][:k], D["emin"][:k], D["emax"][:k], color=GRN, alpha=0.8 * B, lw=0)
        ax.axhline(1, color=FG, ls="--", lw=2, alpha=B)
        ax.axhline(-1, color=FG, ls="--", lw=2, alpha=B)
        ax.ticklabel_format(style="plain", axis="x")
        ax.set_xticks([0, 250000, 500000, 750000, 1000000])
        ax.set_xticklabels(["0", "250 000", "500 000", "750 000", "1 000 000"])
        caption(fig, "Độ lệch thật của số nguyên tố, chia cho √x: luôn nằm trong ±1", c.p(2, 0.6, delay=6))
    C = c.p(3, 0.6)
    if C > 0:
        ax = graph(fig, (0.08, 0.2, 0.84, 0.62), (1, 400), (-260, 260), C, "x", None)
        x = np.linspace(1, 400, 1500)
        good = np.sqrt(x) * np.sin(14.13 * np.log(x))
        ax.plot(x, good, color=GRN, lw=2.5, alpha=C)
        bad = x ** 0.8 * np.sin(20.0 * np.log(x))
        ab = c.p(3, 0.8, delay=4.0)
        ax.plot(x, bad, color=RED, lw=2.5, alpha=ab)
        ax.text(20, 215, "sóng từ điểm không trên đường ½: cỡ √x", fontsize=22, color=GRN, alpha=C)
        ax.text(20, 180, "sóng giả định, Re ρ = 0.8: cỡ x^0.8, lấn át tất cả", fontsize=22, color=RED, alpha=ab)
        caption(fig, "RH  ⟺  sai số đếm số nguyên tố chỉ cỡ √x  (nhỏ nhất có thể)", c.p(3, 0.8, delay=14), color=YEL)


# =====================================================================================  8. TẤM GƯƠNG
@scene("mirror", [
    "Một manh mối nữa. Ri man chứng minh hàm dê ta có một tấm gương: giá trị tại s và tại một trừ s gắn chặt với nhau. "
    "Tấm gương đặt đúng tại đường một phần hai.",
    {"say": "Vì vậy, điểm không luôn có ảnh qua gương, và cả ảnh qua trục ngang. "
            "Một điểm không lệch khỏi đường sẽ kéo theo cả một bộ bốn điểm.", "hold": 0.8},
    {"say": "Giả thuyết Ri man nói: mọi điểm không đều nằm ngay trên mặt gương, nơi điểm không và ảnh của nó trùng làm một.",
     "hold": 1.0},
], chapter="Tấm gương tại đường ½", part="Phần 3 · Vì sao là ½")
def _(fig, c):
    header(fig, "Hàm zeta có một tấm gương ở σ = ½", "Phần 3 · Vì sao là ½")
    ax = stage(fig)
    cx, w, y0, h = 8.0, 5.0, 1.0, 6.3
    x0 = cx - w / 2
    a = c.p(0, 0.6)
    ax.add_patch(Rectangle((x0, y0), w, h, fc="#15304d", ec="none", alpha=0.7 * a))
    ax.plot([cx, cx], [y0, y0 + h], color=YEL, lw=6, alpha=a * (0.6 + 0.4 * math.sin(c.t * 3) ** 2))
    ax.plot([x0 - 1, x0 + w + 1], [y0 + h / 2, y0 + h / 2], color=DIM, lw=2, alpha=a)
    text(ax, x0, y0 - 0.35 + 0.0, "0", 20, DIM, a)
    text(ax, x0 + w, y0 - 0.35, "1", 20, DIM, a)
    text(ax, cx, y0 + h + 0.3, "gương σ = ½", 24, YEL, a)
    text(ax, 2.4, 6.6, r"$\zeta(s)\ \leftrightarrow\ \zeta(1-s)$", 32, FG, a)
    # các không điểm thật trên đường (đối xứng qua trục ngang)
    for g in ZEROS[:6]:
        for sgn in (1, -1):
            dot(ax, cx, y0 + h / 2 + sgn * g / 40 * (h / 2) * 0.95, 0.12, RED, a * 0.9)
    # điểm không giả định lệch đường
    b = c.p(1, 0.6) * (1 - c.p(2, 1.5, delay=0.5))
    col = c.p(2, 1.5, delay=0.5)
    sx = lerp(0.25 * w, 0, col)
    ty = (h / 2) * 0.55
    imgs = [(cx + sx, y0 + h / 2 + ty), (cx - sx, y0 + h / 2 + ty), (cx + sx, y0 + h / 2 - ty), (cx - sx, y0 + h / 2 - ty)]
    for i, (x, y) in enumerate(imgs):
        ai = c.p(1, 0.5, delay=0.5 + 1.2 * i) if c.on(1) else 0
        if c.on(2):
            ai = 1
        dot(ax, x, y, 0.2, ORA if not c.on(2) else RED, ai * max(b, c.p(2, 0.4)))
    if c.on(1) and not c.on(2):
        q = c.p(1, 0.5)
        arrow(ax, imgs[0], imgs[1], ORA, q * c.p(1, 0.5, delay=1.7), style="<|-|>", rad=0.25)
        arrow(ax, imgs[0], imgs[2], ORA, q * c.p(1, 0.5, delay=2.9), style="<|-|>", rad=0.25)
        text(ax, 13.6, 5.6, "giả sử lệch đường", 26, ORA, q)
        text(ax, 13.6, 4.8, "⟹  bộ 4 điểm", 30, ORA, q * c.p(1, 0.5, delay=4.0), weight="bold")
    caption(fig, "RH: mọi điểm không nằm TRÊN mặt gương", c.p(2, 0.8, delay=2.5), color=YEL)


# =====================================================================================  9. KIỂM TRA: HÀM Z VÀ ĐỔI DẤU
@scene("hardy", [
    "Vậy làm sao kiểm tra một điểm không nằm đúng trên đường một phần hai? Trên đường này, dê ta là một số phức, "
    "một mũi tên. Nhưng nếu xoay mũi tên đi một góc thê ta của t, một góc tính được chính xác, nó luôn nằm trên trục thực. "
    "Ta được một số thực, gọi là hàm Z của Ha đi.",
    {"say": "Một đại lượng thực đi từ dương sang âm thì bắt buộc phải đi qua số không, như con đường từ bờ sông này sang bờ kia "
            "thì phải băng qua dòng sông. Vậy mỗi lần Z đổi dấu là một điểm không nằm chính xác trên đường một phần hai. "
            "Không cần độ chính xác tuyệt đối, chỉ cần biết dấu.", "hold": 0.5},
    {"say": "Đến t bằng năm mươi, ta đếm được mười lần đổi dấu: mười điểm không chắc chắn nằm trên đường.", "hold": 2.0},
], chapter="Kiểm tra 1: đếm số lần đổi dấu của Z(t)", part="Phần 4 · Kiểm chứng")
def _(fig, c):
    header(fig, "Xoay ζ thành số thực Z(t), rồi đếm đổi dấu", "Phần 4 · Kiểm chứng")
    ts, cv, th, Z = D["ts"], D["c50"], D["theta"], D["Z"]
    ax = stage(fig)
    a = c.p(0, 0.6)
    # mũi tên ζ và mũi tên đã xoay
    pcx, pcy, ps = 3.2, 4.6, 1.3
    arrow(ax, (pcx - 2.3, pcy), (pcx + 2.3, pcy), DIM, a, lw=2, ms=16)
    arrow(ax, (pcx, pcy - 2.3), (pcx, pcy + 2.3), DIM, a, lw=2, ms=16)
    text(ax, pcx + 2.2, pcy - 0.35, "thực", 18, DIM, a)
    # t chạy
    if c.on(1):
        tnow = 2 + 48 * c.lin(1, c.dur(1) + c.dur(2) + 0.5, delay=1.0)
    else:
        tnow = 2 + 7 * c.lin(0, 6, delay=3.0)
    i = int(np.searchsorted(ts, tnow))
    z = cv[i]
    zr = z * np.exp(1j * th[i])
    rotp = c.p(0, 1.2, delay=9.0) if not c.on(1) else 1.0
    show = z if rotp == 0 else z * np.exp(1j * th[i] * rotp)
    def sc(v):
        r = abs(v)
        return v / r * min(r, 1.6) if r > 0 else v
    v1 = sc(z)
    arrow(ax, (pcx, pcy), (pcx + ps * v1.real, pcy + ps * v1.imag), YEL, a * (1 - 0.6 * rotp), lw=4)
    v2 = sc(show)
    arrow(ax, (pcx, pcy), (pcx + ps * v2.real, pcy + ps * v2.imag), GRN, a * rotp, lw=5)
    text(ax, pcx, 7.6, "ζ(½ + it)", 26, YEL, a)
    text(ax, pcx, 1.5, "xoay góc θ(t)  →  Z(t)", 24, GRN, a * c.p(0, 0.6, delay=9.0))
    text(ax, pcx, 0.9, f"t = {tnow:4.1f}", 24, FG, a)
    # đồ thị Z(t)
    ag = c.p(0, 0.6, delay=12.0) if not c.on(1) else 1.0
    gx = graph(fig, (0.42, 0.18, 0.55, 0.62), (0, 50), (-4.5, 4.5), ag, "t", "Z(t)")
    m = np.searchsorted(ts, tnow)
    zz = Z[:m]
    gx.plot(ts[:m], zz, color=GRN, lw=2.5, alpha=ag)
    gx.fill_between(ts[:m], 0, zz, where=zz > 0, color=GRN, alpha=0.15 * ag, lw=0)
    gx.fill_between(ts[:m], 0, zz, where=zz < 0, color=RED, alpha=0.15 * ag, lw=0)
    gx.axhline(0, color=FG, lw=1.5, alpha=ag)
    cnt = 0
    for g in ZEROS[ZEROS < 50]:
        if g <= tnow:
            cnt += 1
            gx.plot([g], [0], "o", ms=12, color=RED, alpha=ag)
    sa = fig.axes[0]
    text(sa, 12.0, 7.6, f"đổi dấu: {cnt} lần", 30, RED, ag * c.p(1, 0.5), weight="bold")
    caption(fig, "Đổi dấu = chắc chắn có điểm không TRÊN đường ½", c.p(1, 0.6, delay=10) * (1 - c.p(2, 0.5)))
    caption(fig, "Đến t = 50:  10 lần đổi dấu  ⟹  10 điểm không trên đường", c.p(2, 0.6, delay=3), color=YEL)


# =====================================================================================  10. KIỂM TRA: ĐẾM TẤT CẢ (DẮT CHÓ QUANH CÂY)
@scene("winding", [
    "Nhưng đổi dấu chỉ bắt được những điểm không nằm trên đường. Nếu có một điểm không lệch ra ngoài, nó sẽ lẩn mất. "
    "Ta cần đếm tất cả điểm không trong cả vùng, dù chúng nằm ở đâu.",
    {"say": "Mẹo ở đây giống như dắt chó đi dạo quanh một cái cây. Đi một vòng quanh hình chữ nhật này, "
            "và nhìn xem giá trị dê ta, như sợi dây xích, quấn quanh số không bao nhiêu vòng. "
            "Mỗi điểm không nằm bên trong làm sợi dây quấn thêm đúng một vòng.", "hold": 10.0},
    "Đi hết một vòng: sợi dây quấn đúng sáu vòng, nên bên trong có đúng sáu điểm không. "
    "Mà trên đường một phần hai, đến độ cao bốn mươi, ta đã đếm được sáu lần đổi dấu.",
    {"say": "Sáu bằng sáu. Không còn chỗ cho điểm không nào trốn khỏi đường. Đó chính là cách máy tính kiểm chứng giả thuyết Ri man: "
            "đếm đổi dấu trên đường, đếm tổng số trong vùng, rồi so sánh. Phương pháp này được A lan Tiu rinh hoàn thiện.", "hold": 1.0},
], chapter="Kiểm tra 2: đếm tất cả bằng số vòng quấn", part="Phần 4 · Kiểm chứng")
def _(fig, c):
    header(fig, "Đếm MỌI điểm không: số vòng quấn quanh 0", "Phần 4 · Kiểm chứng")
    ax = stage(fig)
    path, val = D["rect_path"], D["rect_val"]
    # bên trái: hình chữ nhật trong mặt phẳng s
    sx0, sy0, ssx, ssy = 1.0, 0.9, 1.25, 0.152   # σ∈[-1,2] → x; t∈[0,42] → y
    def S(z):
        return sx0 + (z.real + 1) * ssx, sy0 + z.imag * ssy
    a = c.p(0, 0.6)
    ax.add_patch(Rectangle((S(0)[0], sy0), ssx, 42 * ssy, fc="#15304d", ec="none", alpha=0.7 * a))
    ax.plot([S(0.5)[0]] * 2, [sy0, sy0 + 42 * ssy], color=YEL, lw=2, ls="--", alpha=a)
    for g in ZEROS[ZEROS < 40]:
        dot(ax, S(0.5)[0], sy0 + g * ssy, 0.11, RED, a)
    for k in (10, 20, 30, 40):
        text(ax, sx0 - 0.3, sy0 + k * ssy, str(k), 15, DIM, a)
    for v in (-1, 0, 1, 2):
        text(ax, S(v)[0], sy0 - 0.3, str(v), 15, DIM, a)
    q = c.lin(1, 16.0, delay=6.0) if c.on(1) else 0.0
    m = max(2, int(len(path) * q))
    P = [S(z) for z in path[:m:4]] + [S(path[m - 1])]
    ap = c.p(1, 0.5)
    if c.on(1):
        ax.plot([p[0] for p in P], [p[1] for p in P], color=GRN, lw=3.5, alpha=ap)
        dot(ax, *S(path[m - 1]), 0.14, GRN, ap, z=8)
    # bên phải: ảnh ζ, thu nhỏ bán kính theo log để vẽ được
    cx, cy, R = 10.6, 4.1, 0.78
    arrow(ax, (cx - 3.6, cy), (cx + 3.6, cy), DIM, a, lw=2, ms=16)
    arrow(ax, (cx, cy - 3.4), (cx, cy + 3.4), DIM, a, lw=2, ms=16)
    dot(ax, cx, cy, 0.17, RED, a, z=8)
    text(ax, cx + 0.3, cy + 0.35, "0  (cái cây)", 20, RED, a, ha="left")
    if c.on(1):
        v = val[:m]
        r = np.log1p(np.abs(v)) * R * 1.35
        ang = np.angle(v)
        X, Y = cx + r * np.cos(ang), cy + r * np.sin(ang)
        ax.plot(X, Y, color=BLUE, lw=2, alpha=ap)
        dot(ax, X[-1], Y[-1], 0.14, BLUE, ap, z=8)
        ax.plot([cx, X[-1]], [cy, Y[-1]], color=YEL, lw=2, alpha=0.6 * ap)
        turns = (np.unwrap(ang)[-1] - ang[0]) / (2 * np.pi)
        text(ax, 14.6, 7.3, f"{turns:4.1f} vòng", 34, YEL, ap, weight="bold")
    text(ax, 2.9, 7.75, "mặt phẳng s", 22, DIM, a)
    text(ax, cx - 2.2, 7.75, "giá trị ζ(s)", 22, DIM, a)
    if c.on(2):
        a2 = c.p(2, 0.6)
        card(ax, 7.4, 0.15, 8.4, 1.25, ec=YEL, alpha=a2)
        text(ax, 11.6, 0.78, "6 vòng quấn  =  6 điểm không trong vùng", 26, YEL, a2)
    if c.on(3):
        a3 = c.p(3, 0.6)
        card(ax, 4.5, 2.6, 7.0, 3.4, ec=GRN, fc="#10261f", alpha=a3, z=20)
        text(ax, 8, 5.3, "6 điểm không trong vùng", 28, FG, a3, zorder=21)
        text(ax, 8, 4.5, "=  6 lần đổi dấu trên đường", 28, FG, a3, zorder=21)
        text(ax, 8, 3.4, "⟹ tất cả nằm trên σ = ½  ✓", 30, GRN, c.p(3, 0.5, delay=2.0), weight="bold", zorder=21)


# =====================================================================================  11. KỶ LỤC, THỰC TẾ, TỔNG KẾT
@scene("records", [
    "Ri man tự tính tay vài điểm không đầu tiên. Năm 1953, Tiu rinh dùng một trong những máy tính đầu tiên kiểm tra hơn một nghìn điểm. "
    "Ngày nay, hơn mười nghìn tỉ điểm không đầu tiên đã được kiểm tra: tất cả đều nằm trên đường một phần hai.",
    "Nhưng có vô hạn điểm không, nên kiểm tra bao nhiêu cũng không phải là chứng minh. Đến nay, người ta mới chứng minh được "
    "hơn bốn mươi phần trăm điểm không nằm trên đường.",
], chapter="Kỷ lục kiểm chứng", part="Tổng kết")
def _(fig, c):
    header(fig, "Đã kiểm tra bao nhiêu điểm không?", "Tổng kết")
    ax = stage(fig)
    rows = [("1859", "Riemann (tính tay)", 3), ("1903", "Gram", 15), ("1953", "Turing (máy tính)", 1104),
            ("1986", "van de Lune et al.", 1.5e9), ("2004", "Gourdon", 1e13)]
    labels = ["3", "15", "1 104", "1,5 tỉ", "10 nghìn tỉ"]
    for i, ((y, who, n), lab) in enumerate(zip(rows, labels)):
        ai = c.p(0, 0.5, delay=0.5 + 2.2 * i)
        yy = 7.0 - i * 1.15
        text(ax, 1.0, yy, y, 28, YEL, ai, ha="left")
        text(ax, 2.6, yy, who, 24, FG, ai, ha="left")
        L = 0.8 + 6.0 * math.log10(n) / 13
        ax.add_patch(Rectangle((7.0, yy - 0.3), L * ease(c.lin(0, 1.2, delay=0.8 + 2.2 * i)), 0.6, fc=BLUE, alpha=0.8 * ai))
        text(ax, 7.2 + L + 0.1, yy, lab, 24, BLUE, ai, ha="left")
    text(ax, 11.0, 1.2, "(trục độ dài theo thang lô-ga-rít)", 18, DIM, c.p(0, 0.5, delay=10))
    caption(fig, "Vô hạn điểm không — kiểm tra không phải là chứng minh", c.p(1, 0.6), color=YEL, y=0.06)


@scene("practical", [
    "Vì sao điều này quan trọng? Mã hóa RSA bảo vệ internet cần những số nguyên tố dài khoảng ba trăm chữ số. "
    "Quy luật một phần lô ga x cho biết: cứ khoảng bảy trăm số thì có một số nguyên tố, nên máy tính bốc ngẫu nhiên vài trăm số "
    "là tìm được một. Giả thuyết Ri man là lời bảo đảm chính xác nhất cho những ước lượng như vậy.",
    {"say": "Tóm lại: số nguyên tố là bản nhạc của các điểm không. Đường một phần hai nghĩa là số nguyên tố ngẫu nhiên đúng như "
            "đồng xu công bằng. Và ta kiểm tra bằng cách đếm số lần đổi dấu, rồi đếm số vòng quấn. Cảm ơn bạn đã xem.", "hold": 2.0},
], chapter="Ứng dụng và tổng kết", part="Tổng kết")
def _(fig, c):
    ax = stage(fig)
    A = 1 - c.p(1, 0.6)
    if A > 0:
        header(fig, "Số nguyên tố 300 chữ số cho mã hóa RSA", "Tổng kết", alpha=A)
        rng = np.random.default_rng(11)
        digs = "".join(str(d) for d in rng.integers(0, 10, 300))
        for r in range(5):
            text(ax, 8, 7.2 - r * 0.5, digs[r * 60:(r + 1) * 60], 22, DIM, c.p(0, 0.6) * A, family="DejaVu Sans Mono")
        text(ax, 8, 4.1, r"$\ln(10^{300})\approx 690$", 40, YEL, c.p(0, 0.6, delay=6.0) * A)
        text(ax, 8, 3.0, "cứ ~690 số có 1 số nguyên tố  →  tìm trong tích tắc", 30, GRN, c.p(0, 0.6, delay=9.0) * A)
        ax.add_patch(__import__("matplotlib").patches.Arc((8, 1.75), 1.0, 1.2, theta1=0, theta2=180, color=YEL, lw=5,
                                                          alpha=c.p(0, 0.6, delay=12) * A))
        card(ax, 7.3, 0.4, 1.4, 1.2, ec=YEL, alpha=c.p(0, 0.6, delay=12) * A)
    B = c.p(1, 0.8)
    if B > 0:
        text(ax, 8, 7.4, "Tóm tắt trong 3 câu", 40, YEL, B, weight="bold")
        lines = ["1.  Số nguyên tố = bản nhạc của các điểm không của ζ.",
                 "2.  Đường ½ = số nguyên tố ngẫu nhiên như đồng xu công bằng (sai số √x).",
                 "3.  Kiểm chứng: đếm đổi dấu trên đường = đếm vòng quấn trong vùng."]
        for i, l in enumerate(lines):
            text(ax, 1.0, 5.6 - i * 1.25, l, 29, FG, B * c.p(1, 0.5, delay=1.0 + 4.0 * i), ha="left")
        text(ax, 8, 1.3, "Cảm ơn bạn đã xem!", 36, BLUE, c.p(1, 0.8, delay=c.dur(1) - 2.0))


SUB_FIX = [("Ri man", "Riemann"), ("Ơ clít", "Euclid"), ("Gau xơ", "Gauss"), ("Ơ le", "Euler"), ("Lê gô", "Lego"),
           ("Ha đi", "Hardy"), ("A lan Tiu rinh", "Alan Turing"), ("Tiu rinh", "Turing"),
           ("dê ta", "zeta"), ("xích ma", "sigma"), ("thê ta", "theta"), ("lô ga rít", "logarit"), ("lô ga", "log")]

if __name__ == "__main__":
    main(SCENES, os.path.join(os.path.dirname(os.path.abspath(__file__)), "Gia_thuyet_Riemann.mp4"), SUB_FIX)
