"""Video: Vì sao không có công thức nghiệm cho phương trình bậc 5? Lý thuyết Galois bằng hình ảnh.

Mỗi cảnh = lời đọc (beats) + hàm vẽ theo thời gian. Chạy:  python3 scenes.py --work work
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from video_kit.engine import Scene, main, ease  # noqa: E402
from video_kit.draw import (BG, FG, DIM, FAINT, PANEL, BLUE, YEL, RED, GRN, PUR, ORA, ROOTC,  # noqa: E402
                            stage, text, header, caption, arrow, dot, poly, card, check, lerp, mix, pulse)

SCENES = []


def scene(name, beats, chapter=None, part="", pad_end=0.0):
    def deco(f):
        SCENES.append(Scene(name, beats, f, chapter, part, pad_end))
        return f
    return deco


def rot(p, c, a):
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def tri_pts(cx, cy, R, ang=0.0, sx=1.0):
    pts = []
    for k in range(3):
        a = math.radians(90 + 120 * k) + ang
        pts.append((cx + sx * R * math.cos(a), cy + R * math.sin(a)))
    return pts


def draw_tri(ax, pts, labels, ec=BLUE, fc="#1b3350", alpha=1.0, lsize=30, lpad=0.45, colors=None):
    poly(ax, pts, fc=fc, ec=ec, lw=4, alpha=alpha)
    cx = sum(p[0] for p in pts) / 3
    cy = sum(p[1] for p in pts) / 3
    for i, (p, l) in enumerate(zip(pts, labels)):
        d = math.hypot(p[0] - cx, p[1] - cy) or 1
        col = colors[i] if colors else YEL
        dot(ax, p[0], p[1], 0.11, col, alpha)
        text(ax, p[0] + (p[0] - cx) / d * lpad, p[1] + (p[1] - cy) / d * lpad, l, lsize, col, alpha, weight="bold")


# =====================================================================================  1. MỞ ĐẦU
@scene("intro", [
    "Phương trình bậc hai đã có công thức nghiệm từ gần bốn nghìn năm trước, thời Ba Bi Lon cổ đại.",
    "Phải tới năm 1545, người Ý mới công bố công thức cho phương trình bậc ba. Ngay sau đó là bậc bốn, dài gần kín một trang giấy.",
    "Rồi cả thế giới lao vào bậc năm. Gần ba trăm năm, không ai tìm ra.",
    "Năm 1824, A ben chứng minh: công thức đó không tồn tại. Và năm 1832, một chàng trai hai mươi tuổi tên Ga loa, "
    "trong đêm trước cuộc đấu súng định mệnh, viết vội lời giải thích sâu xa nhất: vì sao.",
    {"say": "Điều kỳ diệu là: Ga loa gần như không tính toán gì. Ông chỉ nhìn vào sự đối xứng. "
            "Video này sẽ giúp bạn nhìn thấy đúng điều ông đã nhìn thấy.", "hold": 1.0},
], chapter="Bậc 5: ba trăm năm không ai giải được", part="Mở đầu")
def _(fig, c):
    ax = stage(fig)
    # trục thời gian
    xs = [1.6, 5.4, 9.2, 12.0, 14.4]
    labels = ["~1800 TCN\nBa-bi-lon", "1545\nCardano", "1545–1820\n?", "1824\nAbel", "1832\nGalois"]
    show = [0, 1, 2, 3, 3]
    prog = max(c.p(0, 1.5) * 0.12, c.p(1, 1.5) * 0.36, c.p(2, 3) * 0.66, c.p(3, 1.5) * 1.0)
    ax.plot([1, 1 + 14 * prog], [1.6, 1.6], color=DIM, lw=3, alpha=0.9 * (1 - c.p(4, 1)))
    for x, l, b in zip(xs, labels, show):
        a = c.p(b, 0.8) * (1 - c.p(4, 1))
        if l.startswith("1832"):
            a = c.p(3, 0.8, delay=3.5) * (1 - c.p(4, 1))
        dot(ax, x, 1.6, 0.13, YEL if "?" not in l else RED, a)
        text(ax, x, 0.85, l, 19, FG if "?" not in l else RED, a, linespacing=1.15)
    out = 1 - c.p(4, 1)
    # bậc 2
    a2 = c.p(0, 1) * out
    text(ax, 0.8, 7.6, "Bậc 2", 26, DIM, a2, ha="left")
    text(ax, 4.4, 6.6, r"$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$", 40, FG, a2)
    # bậc 3
    a3 = c.p(1, 1) * out
    text(ax, 8.6, 7.6, "Bậc 3", 26, DIM, a3, ha="left")
    text(ax, 12.2, 6.6, r"$x=\sqrt[3]{-\frac{q}{2}+\sqrt{\frac{q^2}{4}+\frac{p^3}{27}}}+\sqrt[3]{-\frac{q}{2}-\sqrt{\frac{q^2}{4}+\frac{p^3}{27}}}$",
         28, FG, a3)
    # bậc 4: một bức tường ký hiệu
    a4 = c.p(1, 1, delay=4.5) * out
    if a4 > 0:
        text(ax, 0.8, 5.0, "Bậc 4", 26, DIM, a4, ha="left")
        rng = np.random.default_rng(4)
        frags = [r"$\sqrt{\alpha+2y}$", r"$\frac{-\beta}{2\sqrt{\alpha+2y}}$", r"$\sqrt[3]{\frac{Q}{2}\pm\sqrt{\frac{Q^2}{4}+\frac{P^3}{27}}}$",
                 r"$-\frac{b}{4a}$", r"$\pm_s$", r"$\frac{3b^2}{8a^2}$", r"$-\frac{5}{6}\alpha$", r"$\sqrt{-(3\alpha+2y\pm\frac{2\beta}{\sqrt{\alpha+2y}})}$"]
        k = 0
        for row in range(4):
            x = 2.2
            while x < 8.0:
                f = frags[(k * 5 + row) % len(frags)]
                text(ax, x, 4.7 - row * 0.62, f, 15, FG, a4 * (0.55 + 0.3 * rng.random()), ha="left")
                x += 1.0 + 0.9 * rng.random()
                k += 1
    # bậc 5
    a5 = c.p(2, 1) * out
    text(ax, 8.6, 5.0, "Bậc 5", 26, DIM, a5, ha="left")
    q = 1 + 0.06 * math.sin(c.t * 4) * c.p(2, 1) * (1 - c.p(3, 1))
    text(ax, 12.2, 3.6, "x = ?", 70 * q, RED, a5, weight="bold")
    # Galois
    ag = c.p(3, 1, delay=3.5) * out
    text(ax, 12.2, 2.55, "Évariste Galois (1811–1832)", 22, YEL, ag)
    # tiêu đề
    at = c.p(4, 1.2)
    text(ax, 8, 5.6, "Vì sao KHÔNG có công thức nghiệm", 56, FG, at, weight="bold")
    text(ax, 8, 4.5, "cho phương trình bậc 5?", 56, YEL, at, weight="bold")
    text(ax, 8, 3.1, "Lý thuyết Galois  —  nhìn bằng mắt, hiểu bằng đối xứng", 30, BLUE, c.p(4, 1.2, delay=1.0))


# =====================================================================================  2. CÔNG THỨC NGHIỆM LÀ GÌ
@scene("machine", [
    "Trước hết, 'công thức nghiệm' nghĩa là gì? Là một công thức chỉ dùng đúng những phím của máy tính bỏ túi: "
    "cộng, trừ, nhân, chia, và khai căn, để từ các hệ số tính ra nghiệm.",
    "Câu hỏi bậc năm là: có công thức như vậy không? Không phải nghiệm gần đúng, máy tính làm được việc đó, "
    "mà là một công thức chính xác tuyệt đối, đúng cho mọi phương trình.",
], chapter="Công thức nghiệm là gì?", part="Mở đầu")
def _(fig, c):
    header(fig, "Công thức nghiệm = chỉ dùng các phím này")
    ax = stage(fig)
    # hệ số vào
    a = c.p(0, 0.8)
    for i, s in enumerate(["a", "b", "c", "d", "…"]):
        text(ax, 1.6, 6.4 - i * 0.9, s, 38, BLUE, a, weight="bold")
    arrow(ax, (2.3, 4.6), (4.2, 4.6), FG, a)
    # máy tính
    card(ax, 4.4, 1.6, 7.2, 6.0, ec=YEL, alpha=a)
    keys = ["+", "−", "×", "÷", "√", "∛", r"$\sqrt[n]{\ }$", "( )"]
    for i, k in enumerate(keys):
        r, col = divmod(i, 4)
        x, y = 5.4 + col * 1.75, 5.9 - r * 2.0
        ka = c.p(0, 0.5, delay=2.0 + 0.35 * i)
        card(ax, x - 0.6, y - 0.6, 1.2, 1.2, ec=BLUE if i >= 4 else FG, fc="#1b2c45", alpha=ka, lw=2)
        text(ax, x, y, k, 40, BLUE if i >= 4 else FG, ka, weight="bold")
    # nghiệm ra
    ar = c.p(0, 0.8, delay=5.0)
    arrow(ax, (11.8, 4.6), (13.4, 4.6), FG, ar)
    text(ax, 14.4, 4.6, r"$x_1,x_2,\ldots$", 36, GRN, ar)
    # câu hỏi
    caption(fig, "Bậc 5: có công thức CHÍNH XÁC như vậy không?", c.p(1, 0.8), color=YEL)


# =====================================================================================  3. ĐỐI XỨNG LÀ GÌ
@scene("symmetry", [
    "Hãy bắt đầu với một hình tam giác đều. Gắn nhãn ba đỉnh: A, B, C.",
    {"say": "Xoay nó một phần ba vòng. Nếu bạn nhắm mắt lúc tôi xoay, mở mắt ra bạn sẽ không biết tôi đã làm gì: "
            "hình vẫn nằm y chỗ cũ. Chỉ có các nhãn là đổi chỗ. Đó gọi là một phép đối xứng.", "hold": 0.5},
    {"say": "Lật nó qua một trục thẳng đứng cũng vậy.", "hold": 1.2},
    "Đếm hết, tam giác đều có đúng sáu phép đối xứng: ba phép xoay, kể cả đứng yên, và ba phép lật. "
    "Mỗi phép là một cách xáo trộn ba nhãn. Mà ba nhãn chỉ có đúng sáu cách xếp, nên với tam giác, mọi cách xáo trộn đều là đối xứng.",
    {"say": "Hình vuông thì khác. Bốn nhãn có hai mươi bốn cách xếp, nhưng hình vuông chỉ có tám phép đối xứng. "
            "Nếu chỉ đổi chỗ hai đỉnh kề nhau, hình vuông bị bẻ thành một cái nơ. Nhớ hai con số tám và hai mươi bốn: lát nữa chúng sẽ quay lại.",
     "hold": 1.0},
], chapter="Đối xứng là gì?", part="Phần 1 · Đối xứng")
def _(fig, c):
    header(fig, "Đối xứng = biến đổi mà nhìn vào không nhận ra", "Phần 1 · Đối xứng")
    ax = stage(fig)
    lab = ["A", "B", "C"]
    show_main = 1 - c.p(3, 0.8)
    if show_main > 0:
        cx, cy, R = 8, 4.4, 2.4
        ang = math.radians(120) * c.p(1, 2.2, delay=2.0)
        sx = 1 - 2 * c.p(2, 1.6, delay=1.0)
        ghost = c.p(1, 0.6) * show_main
        poly(ax, tri_pts(cx, cy, R), ec=DIM, lw=2, alpha=0.5 * ghost, z=1)
        # khi đang lật, sx đi qua 0 → tam giác dẹt như lật một tấm bìa
        base = tri_pts(cx, cy, R, ang)
        pts = [(cx + (p[0] - cx) * sx, p[1]) for p in base]
        draw_tri(ax, pts, lab, alpha=c.p(0, 0.8) * show_main)
        if c.on(1) and not c.on(2):
            a = c.p(1, 0.5, delay=2.0) * (1 - c.p(1, 0.5, delay=5.0))
            arrow(ax, (cx + 2.9, cy + 0.9), (cx + 1.2, cy + 2.8), YEL, a, rad=0.35, lw=4)
            text(ax, cx + 3.6, cy + 2.2, "xoay 120°", 26, YEL, a)
        if c.on(2):
            a = c.p(2, 0.5) * show_main
            ax.plot([cx, cx], [cy - 3.0, cy + 3.0], color=YEL, lw=2.5, ls="--", alpha=a)
            text(ax, cx + 1.9, cy + 3.0, "lật", 26, YEL, a)
        caption(fig, "Hình giữ nguyên — chỉ các nhãn đổi chỗ", c.p(1, 0.8, delay=6) * show_main)
    # 6 đối xứng
    a6 = c.p(3, 0.8) * (1 - c.p(4, 0.8))
    if a6 > 0:
        perms = [("ABC", "đứng yên"), ("CAB", "xoay 120°"), ("BCA", "xoay 240°"),
                 ("ACB", "lật"), ("CBA", "lật"), ("BAC", "lật")]
        for i, (p, n) in enumerate(perms):
            r, col = divmod(i, 3)
            x, y = 3.6 + col * 4.4, 6.3 - r * 3.0
            ai = a6 * c.p(3, 0.4, delay=0.5 + 0.45 * i)
            draw_tri(ax, tri_pts(x, y, 1.05), list(p), alpha=ai, lsize=24, lpad=0.35,
                     ec=BLUE if r == 0 else PUR, fc="#182c46")
            text(ax, x, y - 1.55, n, 20, DIM, ai)
        caption(fig, "Tam giác: 6 đối xứng = 6 cách xếp 3 nhãn  (3! = 6)", a6 * c.p(3, 0.8, delay=6))
    # hình vuông
    aq = c.p(4, 0.8)
    if aq > 0:
        L = ["A", "B", "C", "D"]
        def sq(cx, cy, s):
            return [(cx - s, cy + s), (cx + s, cy + s), (cx + s, cy - s), (cx - s, cy - s)]
        P = sq(4.6, 4.4, 1.9)
        poly(ax, P, fc="#1b3350", ec=BLUE, lw=4, alpha=aq)
        for p, l in zip(P, L):
            dot(ax, *p, 0.11, YEL, aq)
            text(ax, p[0] + (0.45 if p[0] > 4.6 else -0.45), p[1] + (0.4 if p[1] > 4.4 else -0.4), l, 28, YEL, aq, weight="bold")
        text(ax, 4.6, 1.5, "8 phép đối xứng", 26, GRN, aq)
        # đổi chỗ B và C → nơ
        Q = sq(11.4, 4.4, 1.9)
        s = c.p(4, 1.8, delay=7.0)
        pos = list(Q)
        pos[1] = (lerp(Q[1][0], Q[2][0], s), lerp(Q[1][1], Q[2][1], s) + 0.0)
        pos[2] = (lerp(Q[2][0], Q[1][0], s), lerp(Q[2][1], Q[1][1], s))
        if 0 < s < 1:  # đi theo cung để thấy rõ hai đỉnh trượt qua nhau
            off = math.sin(math.pi * s) * 0.8
            pos[1] = (pos[1][0] + off, pos[1][1])
            pos[2] = (pos[2][0] - off, pos[2][1])
        ok = s < 0.5
        poly(ax, pos, fc="#1b3350" if ok else "#3a1830", ec=mix(BLUE, RED, s), lw=4, alpha=aq)
        for p, l in zip(pos, L):
            dot(ax, *p, 0.11, YEL, aq)
            text(ax, p[0] + (0.45 if p[0] > 11.4 else -0.45), p[1] + (0.4 if p[1] > 4.4 else -0.4), l, 28, YEL, aq, weight="bold")
        text(ax, 11.4, 1.5, "chỉ đổi B ↔ C: méo thành cái nơ ✗", 26, RED, aq * s)
        caption(fig, "Hình vuông: 4 nhãn có 24 cách xếp, nhưng chỉ 8 là đối xứng", aq * c.p(4, 0.8, delay=2.5))


# =====================================================================================  4. SỐ i VÀ TẤM GƯƠNG
def cplane(ax, cx, cy, s, rx=3.2, ry=3.2, alpha=1.0, flip=1.0):
    for k in range(-3, 4):
        ax.plot([cx + k * s, cx + k * s], [cy - ry * s, cy + ry * s], color=FAINT, lw=1.2, alpha=alpha)
        ax.plot([cx - rx * s, cx + rx * s], [cy + k * s * flip, cy + k * s * flip], color=FAINT, lw=1.2, alpha=alpha)
    arrow(ax, (cx - rx * s, cy), (cx + rx * s, cy), DIM, alpha, lw=2, ms=18)
    arrow(ax, (cx, cy - ry * s), (cx, cy + ry * s), DIM, alpha, lw=2, ms=18)


@scene("mirror_i", [
    "Bây giờ là ý tưởng lớn của Ga loa: không chỉ hình vẽ, các con số cũng có đối xứng.",
    "Nhớ lại số i: số mà bình phương bằng âm một. Nhưng khoan: âm i bình phương cũng bằng âm một! "
    "Vậy giữa i và âm i, số nào mới là 'i thật'?",
    {"say": "Câu trả lời: không ai phân biệt được. Hãy soi cả mặt phẳng số phức qua một tấm gương nằm ngang. "
            "i biến thành âm i, ba cộng hai i biến thành ba trừ hai i, còn các số thực thì đứng yên.", "hold": 0.8},
    "Mọi phép tính đúng, chẳng hạn một cộng i, tất cả bình phương, bằng hai i, khi soi qua gương vẫn đúng: "
    "một trừ i, bình phương, bằng âm hai i. Tấm gương này là một phép đối xứng của chính các con số.",
], chapter="Số i và tấm gương", part="Phần 1 · Đối xứng")
def _(fig, c):
    header(fig, "Các con số cũng có đối xứng", "Phần 1 · Đối xứng")
    ax = stage(fig)
    cx, cy, s = 5.2, 4.3, 1.05
    a = c.p(1, 0.8)
    cplane(ax, cx, cy, s, alpha=a)
    text(ax, cx + 3.5 * s, cy - 0.35, "thực", 20, DIM, a)
    text(ax, cx + 0.15, cy + 3.45 * s, "ảo", 20, DIM, a, ha="left")
    m = c.p(2, 2.4, delay=2.0)          # 0 → 1: soi gương
    yflip = 1 - 2 * m
    pts = [(0, 1, "i", YEL), (0, -1, "−i", BLUE), (3, 2, "3+2i", GRN), (-2, 0, "−2", FG), (2, 0, "2", FG)]
    show = [a, a * c.p(1, 0.6, delay=3.5), c.p(2, 0.6), c.p(2, 0.6), c.p(2, 0.6)]
    for (x, y, l, col), al in zip(pts, show):
        X, Y = cx + x * s, cy + y * s * (yflip if y != 0 else 1)
        if l == "−i":   # −i soi thành i: vẽ với nhãn của chính nó
            pass
        dot(ax, X, Y, 0.13, col, al)
        text(ax, X + 0.25, Y + (0.32 if Y >= cy else -0.32), l if m < 0.5 else {"i": "−i", "−i": "i", "3+2i": "3−2i"}.get(l, l),
             24, col, al, ha="left")
    if c.on(2):
        ag = c.p(2, 0.6) * (1 - c.p(3, 0.6))
        ax.plot([cx - 3.4 * s, cx + 3.4 * s], [cy, cy], color=YEL, lw=5, alpha=0.5 * ag)
        text(ax, cx - 3.3 * s, cy + 0.35, "gương", 22, YEL, ag, ha="left")
    # bên phải: các đẳng thức
    x0 = 10.0
    text(ax, x0, 7.1, r"$i^2=-1$", 36, YEL, c.p(1, 0.6, delay=1.0), ha="left")
    text(ax, x0, 6.2, r"$(-i)^2=-1$", 36, BLUE, c.p(1, 0.6, delay=3.5), ha="left")
    q = c.p(1, 0.6, delay=6.0) * (1 - c.p(2, 0.6))
    text(ax, x0 + 0.2, 4.9, "i thật là số nào?", 32, RED, q, ha="left", weight="bold")
    a3 = c.p(3, 0.7)
    text(ax, x0, 4.6, r"$(1+i)^2=2i$", 34, FG, a3, ha="left")
    text(ax, x0 + 1.9, 3.85, "↓  soi gương", 22, YEL, c.p(3, 0.6, delay=3.0), ha="left")
    text(ax, x0, 3.1, r"$(1-i)^2=-2i$", 34, FG, c.p(3, 0.6, delay=3.8), ha="left")
    check(ax, x0 + 4.9, 3.1, True, alpha=c.p(3, 0.5, delay=4.6))
    caption(fig, "i và −i KHÔNG phân biệt được: đổi chỗ chúng, mọi đẳng thức vẫn đúng", c.p(3, 0.8, delay=7))


# =====================================================================================  5. CĂN 2 VÀ ĐỊNH NGHĨA NHÓM GALOIS
@scene("sqrt2", [
    "Với căn hai cũng thế. Căn hai và âm căn hai là hai nghiệm của x bình phương bằng hai.",
    {"say": "Lấy bất kỳ đẳng thức đúng nào chỉ dùng số hữu tỉ và căn hai. Đổi căn hai thành âm căn hai. "
            "Căn hai bình phương bằng hai: vẫn đúng. Căn hai mũ ba trừ hai căn hai bằng không: vẫn đúng.", "hold": 0.4},
    "Vì sao luôn luôn đúng? Mọi biểu thức như vậy đều thu gọn được về dạng a cộng b căn hai, với a, b hữu tỉ. "
    "Nếu nó bằng không thì a và b đều bằng không, vì căn hai là số vô tỉ. Mà a và b đều bằng không, "
    "thì a trừ b căn hai cũng bằng không. Xong! Chỉ một câu.",
    "Ngược lại, hai nghiệm một và hai của x bình phương trừ ba x cộng hai thì phân biệt được ngay: "
    "đẳng thức x trừ một bằng không đúng với nghiệm này mà sai với nghiệm kia. Không được phép đổi chỗ.",
    {"say": "Và đây là định nghĩa của Ga loa. Nhóm Ga loa của một phương trình là tập hợp mọi cách xáo trộn các nghiệm "
            "mà không một đẳng thức hữu tỉ nào phát hiện ra. Nó đo xem các nghiệm 'giống nhau như hai giọt nước' đến mức nào.",
     "hold": 0.8},
], chapter="Căn 2, âm căn 2 và định nghĩa nhóm Galois", part="Phần 1 · Đối xứng")
def _(fig, c):
    header(fig, "Đổi chỗ các nghiệm mà không ai phát hiện ra", "Phần 1 · Đối xứng")
    ax = stage(fig)
    out = 1 - c.p(4, 0.8)
    # trục số
    a0 = c.p(0, 0.8) * out * (1 - c.p(3, 0.6))
    if a0 > 0:
        y = 6.8
        arrow(ax, (1.0, y), (15.0, y), DIM, a0, lw=2, ms=18)
        for k in range(-3, 4):
            X = 8 + k * 2
            ax.plot([X, X], [y - 0.12, y + 0.12], color=DIM, lw=2, alpha=a0)
            text(ax, X, y - 0.45, str(k), 20, DIM, a0)
        sw = c.p(1, 1.2, delay=1.0)
        for v, col, l in [(math.sqrt(2), YEL, "√2"), (-math.sqrt(2), BLUE, "−√2")]:
            X = 8 + 2 * v * (1 - sw) + 2 * (-v) * sw
            hop = math.sin(math.pi * sw) * 1.0 * (1 if v > 0 else -1)
            dot(ax, X, y + hop, 0.15, col, a0)
            text(ax, X, y + hop + 0.55, l, 28, col, a0, weight="bold")
    # các đẳng thức thử
    a1 = c.p(1, 0.6) * (1 - c.p(2, 0.6))
    if a1 > 0:
        rows = [(r"$(\sqrt{2})^2=2$", r"$(-\sqrt{2})^2=2$", 2.0), (r"$(\sqrt{2})^3-2\sqrt{2}=0$", r"$(-\sqrt{2})^3+2\sqrt{2}=0$", 6.5)]
        for i, (A, B, d) in enumerate(rows):
            yy = 4.6 - i * 1.4
            text(ax, 1.4, yy, A, 34, FG, a1 * c.p(1, 0.5, delay=d), ha="left")
            text(ax, 7.4, yy, "⟶", 34, YEL, a1 * c.p(1, 0.5, delay=d + 1.0))
            text(ax, 8.4, yy, B, 34, FG, a1 * c.p(1, 0.5, delay=d + 1.5), ha="left")
            check(ax, 14.6, yy, True, alpha=a1 * c.p(1, 0.5, delay=d + 2.2))
    # chứng minh một câu
    a2 = c.p(2, 0.6) * (1 - c.p(3, 0.6))
    if a2 > 0:
        card(ax, 1.0, 1.3, 14.0, 3.9, ec=GRN, alpha=a2)
        text(ax, 8, 4.65, "Chứng minh chỉ một câu", 28, GRN, a2, weight="bold")
        text(ax, 1.6, 3.7, r"$P(\sqrt{2})=a+b\sqrt{2}=0$", 34, FG, a2 * c.p(2, 0.5, delay=3.5), ha="left")
        text(ax, 7.9, 3.7, r"$\Rightarrow\ a=b=0$", 34, YEL, a2 * c.p(2, 0.5, delay=8.0), ha="left")
        text(ax, 11.6, 3.7, "(√2 vô tỉ)", 24, DIM, a2 * c.p(2, 0.5, delay=8.0), ha="left")
        text(ax, 1.6, 2.2, r"$\Rightarrow\ P(-\sqrt{2})=a-b\sqrt{2}=0$", 34, FG, a2 * c.p(2, 0.5, delay=12.5), ha="left")
        check(ax, 10.6, 2.2, True, alpha=a2 * c.p(2, 0.5, delay=14.0))
    # phản ví dụ 1 và 2
    a3 = c.p(3, 0.6) * out
    if a3 > 0:
        text(ax, 8, 7.0, r"$x^2-3x+2=0$:   nghiệm  $1$  và  $2$", 34, FG, a3)
        y = 4.8
        arrow(ax, (2.0, y), (14.0, y), DIM, a3, lw=2, ms=18)
        for k in range(0, 4):
            ax.plot([4 + 3 * k, 4 + 3 * k], [y - 0.12, y + 0.12], color=DIM, lw=2, alpha=a3)
            text(ax, 4 + 3 * k, y - 0.45, str(k), 20, DIM, a3)
        dot(ax, 7, y, 0.16, YEL, a3)
        dot(ax, 10, y, 0.16, BLUE, a3)
        att = c.p(3, 0.6, delay=4.0)
        arrow(ax, (7.2, y + 0.4), (9.8, y + 0.4), RED, a3 * att, rad=-0.5, style="<|-|>")
        text(ax, 8, 3.0, r"$x-1=0$:   đúng với $1$,   SAI với $2$", 32, FG, a3 * c.p(3, 0.5, delay=6.0))
        text(ax, 8, 2.1, "⟹ không được đổi chỗ", 30, RED, a3 * c.p(3, 0.5, delay=8.5), weight="bold")
    # định nghĩa
    a4 = c.p(4, 0.8)
    if a4 > 0:
        card(ax, 1.2, 2.2, 13.6, 4.6, ec=YEL, alpha=a4)
        text(ax, 8, 6.1, "Nhóm Galois của một phương trình", 36, YEL, a4, weight="bold")
        text(ax, 8, 4.75, "= mọi cách xáo trộn các nghiệm", 32, FG, a4 * c.p(4, 0.5, delay=2.5))
        text(ax, 8, 3.85, "mà không một đẳng thức hữu tỉ nào phát hiện ra", 32, FG, a4 * c.p(4, 0.5, delay=3.5))
        text(ax, 8, 2.85, r"$x^2=2$:  {đứng yên, đổi √2 ↔ −√2}        $x^2-3x+2=0$:  {đứng yên}", 24, DIM,
             a4 * c.p(4, 0.5, delay=7.0))


# =====================================================================================  6. x^3 = 2 → TAM GIÁC
@scene("cubic", [
    "Bây giờ đến phương trình x mũ ba bằng hai. Nó có một nghiệm thực là căn bậc ba của hai, và hai nghiệm phức.",
    {"say": "Vẽ chúng lên mặt phẳng phức: ba nghiệm nằm trên một đường tròn, cách đều nhau. Một tam giác đều!", "hold": 0.5},
    {"say": "Nhân với ô mê ga, một căn bậc ba của một, sẽ xoay cả tam giác một phần ba vòng. "
            "Còn tấm gương liên hợp phức thì lật nó. Cả hai đều là đối xứng hợp lệ của các nghiệm.", "hold": 1.0},
    {"say": "Kết hợp lại, ta được đủ sáu phép đối xứng của tam giác. Nhóm Ga loa của x mũ ba trừ hai "
            "chính là nhóm đối xứng của tam giác đều. Đại số và hình học hóa ra là một.", "hold": 0.6},
], chapter="x³ = 2: ba nghiệm là một tam giác", part="Phần 2 · Nghiệm cũng là hình")
def _(fig, c):
    header(fig, "Ba nghiệm của x³ = 2 tạo thành tam giác đều", "Phần 2 · Nghiệm cũng là hình")
    ax = stage(fig)
    cx, cy, s = 5.6, 4.3, 2.3
    a = c.p(0, 0.8)
    cplane(ax, cx, cy, s / 1.6, rx=3.0, ry=3.2, alpha=a)
    r = 2 ** (1 / 3)
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(cx + s / 1.6 * r * np.cos(th), cy + s / 1.6 * r * np.sin(th), color=FAINT, lw=2, alpha=c.p(1, 0.8), ls="--")
    rotA = math.radians(120) * c.p(2, 2.0, delay=3.0)
    flip = 1 - 2 * c.p(2, 1.6, delay=8.5)
    names = ["∛2", "∛2·ω", "∛2·ω²"]
    pts = []
    for k in range(3):
        ang = 2 * math.pi * k / 3 + rotA
        x, y = r * math.cos(ang), r * math.sin(ang) * flip
        pts.append((cx + s / 1.6 * x, cy + s / 1.6 * y))
    at = c.p(1, 0.8)
    poly(ax, pts, fc="#1b3350", ec=BLUE, lw=4, alpha=at)
    for k, p in enumerate(pts):
        ak = c.p(0, 0.6, delay=2.0) if k == 0 else c.p(0, 0.6, delay=4.5)
        dot(ax, *p, 0.16, ROOTC[k], ak)
        text(ax, p[0] + (0.75 if p[0] >= cx else -0.85), p[1] + 0.35, names[k], 24, ROOTC[k], ak)
    if c.on(2):
        ar = c.p(2, 0.5, delay=3.0) * (1 - c.p(2, 0.5, delay=6.5))
        arrow(ax, (cx + 1.6, cy + 1.6), (cx - 0.6, cy + 2.2), YEL, ar, rad=0.3)
        text(ax, cx + 2.4, cy + 2.6, "× ω  (xoay)", 26, YEL, ar)
        ag = c.p(2, 0.5, delay=8.5) * (1 - c.p(3, 0.5))
        ax.plot([cx - 3.4, cx + 3.4], [cy, cy], color=YEL, lw=5, alpha=0.5 * ag)
        text(ax, cx + 2.6, cy - 0.45, "gương (liên hợp)", 22, YEL, ag)
    # bên phải
    x0 = 12.4
    text(ax, x0, 7.3, r"$x^3=2$", 40, FG, a)
    text(ax, x0, 6.4, r"$\omega=e^{2\pi i/3}$", 30, DIM, c.p(2, 0.6))
    a6 = c.p(3, 0.6)
    perms = ["123", "312", "231", "132", "321", "213"]
    for i, p in enumerate(perms):
        rr, col = divmod(i, 3)
        x, y = x0 - 2.4 + col * 2.4, 4.2 - rr * 2.2
        ai = a6 * c.p(3, 0.3, delay=0.4 * i)
        pp = tri_pts(x, y, 0.7)
        poly(ax, pp, fc="#182c46", ec=BLUE if rr == 0 else PUR, lw=3, alpha=ai)
        for j, q in enumerate(pp):
            dot(ax, *q, 0.13, ROOTC[int(p[j]) - 1], ai)
    caption(fig, "Nhóm Galois của x³ − 2  =  6 đối xứng của tam giác đều", c.p(3, 0.8, delay=3))


# =====================================================================================  7. x^4 = 2 → HÌNH VUÔNG
@scene("quartic", [
    "Còn x mũ bốn bằng hai có bốn nghiệm, nằm ở bốn đỉnh một hình vuông.",
    "Bốn nghiệm có hai mươi bốn cách xáo trộn. Nhưng chúng bị ràng buộc bởi một đẳng thức hữu tỉ: "
    "hai nghiệm đối diện có tổng bằng không. r một cộng r ba bằng không.",
    {"say": "Một phép xáo trộn hợp lệ phải giữ đẳng thức này. Nếu chỉ đổi chỗ r một với r hai, đẳng thức thành "
            "r hai cộng r ba bằng không, sai rồi. Và nhìn kìa: hình vuông bị bẻ méo thành cái nơ.", "hold": 0.8},
    "Những cách xáo trộn giữ nguyên mọi cặp đối diện chính là tám phép đối xứng của hình vuông. "
    "Vậy nhóm Ga loa có tám phần tử, không phải hai mươi bốn. Các đẳng thức giữa nghiệm chính là hình dạng của chúng.",
], chapter="x⁴ = 2: chỉ 8 trong 24 cách xáo trộn", part="Phần 2 · Nghiệm cũng là hình")
def _(fig, c):
    header(fig, "x⁴ = 2: vì sao chỉ có 8 đối xứng, không phải 24?", "Phần 2 · Nghiệm cũng là hình")
    ax = stage(fig)
    cx, cy, s = 5.4, 4.6, 2.2
    a = c.p(0, 0.8)
    cplane(ax, cx, cy, s / 1.5, rx=3.6, ry=3.0, alpha=a * 0.8)
    base = [(cx + s, cy), (cx, cy + s), (cx - s, cy), (cx, cy - s)]   # r1=a, r2=ai, r3=-a, r4=-ai
    sw = c.p(2, 2.0, delay=3.5) * (1 - c.p(3, 1.6))
    pos = list(base)
    p0, p1 = base[0], base[1]
    if sw > 0:  # r1 và r2 trượt đổi chỗ theo cung
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        pos[0] = rot(p0, mid, math.pi * sw)
        pos[1] = rot(p1, mid, math.pi * sw)
    bad = sw > 0.5
    poly(ax, pos, fc="#1b3350" if not bad else "#3a1830", ec=mix(BLUE, RED, sw), lw=4, alpha=a)
    names = ["r₁", "r₂", "r₃", "r₄"]
    for k, p in enumerate(pos):
        dot(ax, *p, 0.17, ROOTC[k], a)
        off = (p[0] - cx, p[1] - cy)
        d = math.hypot(*off) or 1
        text(ax, p[0] + off[0] / d * 0.55, p[1] + off[1] / d * 0.55, names[k], 28, ROOTC[k], a, weight="bold")
    # đường chéo r1–r3
    ad = c.p(1, 0.6, delay=4.0) * (1 - c.p(3, 0.6))
    ax.plot([pos[0][0], pos[2][0]], [pos[0][1], pos[2][1]], color=mix(GRN, RED, sw), lw=3, ls="--", alpha=ad)
    x0 = 12.2
    text(ax, x0, 7.3, r"$x^4=2$", 40, FG, a)
    text(ax, x0, 6.2, "4! = 24 cách xáo trộn?", 28, FG, c.p(1, 0.6))
    text(ax, x0, 5.1, r"$r_1+r_3=0$", 36, GRN, c.p(1, 0.6, delay=4.0))
    if c.on(2):
        text(ax, x0, 3.9, "đổi r₁ ↔ r₂:", 26, FG, c.p(2, 0.5, delay=1.5) * (1 - c.p(3, 0.5)))
        text(ax, x0, 3.0, r"$r_2+r_3=0$ ?", 36, RED, c.p(2, 0.5, delay=3.5) * (1 - c.p(3, 0.5)))
        check(ax, x0 + 2.2, 3.0, False, alpha=c.p(2, 0.5, delay=4.5) * (1 - c.p(3, 0.5)))
    a8 = c.p(3, 0.6)
    text(ax, x0, 3.0, "giữ cặp đối diện", 28, GRN, a8)
    text(ax, x0, 2.1, "⟹  8 đối xứng", 36, GRN, a8, weight="bold")
    caption(fig, "Đẳng thức giữa các nghiệm = hình dạng của chúng", c.p(3, 0.8, delay=5))


# =====================================================================================  8. CÔNG THỨC = PHÁ ĐỐI XỨNG TỪNG TẦNG
def switch(ax, x, y, on, alpha=1.0, label=True):
    card(ax, x - 1.0, y - 0.4, 2.0, 0.8, ec=BLUE, fc="#13233a", alpha=alpha, lw=2.5)
    kx = lerp(x - 0.55, x + 0.55, on)
    dot(ax, kx, y, 0.3, BLUE, alpha)
    if label:
        text(ax, x - 1.45, y, "−", 34, FG, alpha, weight="bold")
        text(ax, x + 1.45, y, "+", 34, FG, alpha, weight="bold")


def dial(ax, x, y, n, pos, r=1.0, alpha=1.0, color=YEL):
    th = np.linspace(0, 2 * np.pi, 100)
    ax.plot(x + r * np.cos(th), y + r * np.sin(th), color=color, lw=3, alpha=alpha)
    for k in range(n):
        a = math.pi / 2 - 2 * math.pi * k / n
        ax.plot([x + 0.82 * r * math.cos(a), x + r * math.cos(a)], [y + 0.82 * r * math.sin(a), y + r * math.sin(a)],
                color=color, lw=3, alpha=alpha)
    a = math.pi / 2 - 2 * math.pi * pos / n
    arrow(ax, (x, y), (x + 0.75 * r * math.cos(a), y + 0.75 * r * math.sin(a)), FG, alpha, lw=4, ms=20)
    dot(ax, x, y, 0.08, FG, alpha)


def ladder(ax, x0, y, nums, ops, prog, alpha=1.0, w=1.6, gap=1.25, stuck=False):
    """Bậc thang số đối xứng: 24 →(√) 12 →(∛) 4 ..."""
    for i, nmb in enumerate(nums):
        ai = alpha * ease((prog - i) * 1.5 + 1) if i else alpha
        x = x0 + i * (w + gap)
        col = GRN if nmb == 1 else (RED if stuck and i == len(nums) - 1 else BLUE)
        card(ax, x, y - 0.55, w, 1.1, ec=col, fc="#13233a", alpha=ai, lw=2.5)
        text(ax, x + w / 2, y, str(nmb), 34, col, ai, weight="bold")
        if i < len(ops):
            aj = alpha * ease((prog - i - 1) * 1.5 + 1)
            arrow(ax, (x + w + 0.1, y), (x + w + gap - 0.1, y), DIM, aj, lw=2.5, ms=18)
            text(ax, x + w + gap / 2, y + 0.55, ops[i], 26, YEL if ops[i] != "✗" else RED, aj, weight="bold")


@scene("layers", [
    "Vậy đối xứng liên quan gì tới công thức nghiệm? Hãy xem bậc hai. x bình phương trừ hai x trừ một bằng không: "
    "hai nghiệm, và một phép đối xứng là đổi chỗ chúng.",
    {"say": "Công thức nghiệm tính căn của Đen ta. Căn Đen ta giống một công tắc hai vị trí: cộng và trừ. "
            "Bật sang cộng ra nghiệm này, bật sang trừ ra nghiệm kia. Khai căn chính là cách phá vỡ đối xứng.", "hold": 0.8},
    {"say": "Căn bậc ba thì như một núm vặn ba nấc, mỗi nấc xoay một phần ba vòng. Căn bậc n là núm vặn n nấc. "
            "Điểm mấu chốt của núm vặn: xoay nấc này rồi nấc kia, hay ngược lại, kết quả như nhau.", "hold": 0.8},
    "Phương trình bậc ba có sáu đối xứng của tam giác. Bước một: một căn bậc hai, chính là căn của biệt thức, "
    "phân biệt tam giác được đánh nhãn theo chiều kim đồng hồ hay ngược chiều. Nó phá sáu phép thành ba phép xoay.",
    "Bước hai: một căn bậc ba phá nốt ba phép xoay. Sáu, xuống ba, xuống một: các nghiệm được tách riêng. "
    "Đó chính là hình dạng công thức Các đa nô: một căn bậc hai nằm bên trong một căn bậc ba.",
    {"say": "Bậc bốn cũng vậy: hai mươi bốn, xuống mười hai, xuống bốn, xuống hai, xuống một. "
            "Mỗi bước là một công tắc hoặc một núm vặn. Đó là công thức của Phe ra ri.", "hold": 0.6},
], chapter="Công thức nghiệm = phá đối xứng từng tầng", part="Phần 3 · Công thức phá đối xứng")
def _(fig, c):
    header(fig, "Khai căn = phá vỡ đối xứng", "Phần 3 · Công thức phá đối xứng")
    ax = stage(fig)
    # --- bậc hai + công tắc
    A = (1 - c.p(3, 0.6))
    if A > 0:
        a0 = c.p(0, 0.6) * A
        text(ax, 4.2, 7.2, r"$x^2-2x-1=0$", 34, FG, a0)
        y = 5.4
        arrow(ax, (0.8, y), (7.6, y), DIM, a0, lw=2, ms=16)
        for k in range(-1, 4):
            X = 2.2 + k * 1.4
            ax.plot([X, X], [y - 0.1, y + 0.1], color=DIM, lw=2, alpha=a0)
            text(ax, X, y - 0.4, str(k), 18, DIM, a0)
        x1, x2 = 1 + math.sqrt(2), 1 - math.sqrt(2)
        on = 0.5 + 0.5 * math.copysign(1, math.sin(max(0, c.lt(1) - 3.0) * 1.6)) if c.on(1, 3.0) else 0.5
        on = on if c.on(1, 3.0) else 0.5
        for v, s_on in [(x1, 1.0), (x2, 0.0)]:
            hl = 1.0 if (c.on(1, 3.0) and abs(on - s_on) < 0.01) else 0.0
            dot(ax, 2.2 + v * 1.4, y, 0.16 + 0.08 * hl, YEL if v > 0 else BLUE, a0)
            text(ax, 2.2 + v * 1.4, y + 0.55, "1+√2" if v > 0 else "1−√2", 24, YEL if v > 0 else BLUE, a0)
        a1 = c.p(1, 0.6) * A
        text(ax, 4.2, 3.6, r"$x=1\pm\sqrt{2}$", 34, FG, a1)
        switch(ax, 4.2, 2.3, on, a1)
        text(ax, 4.2, 1.4, "căn bậc 2 = công tắc 2 vị trí", 24, BLUE, a1)
        # núm vặn
        a2 = c.p(2, 0.6) * A
        if a2 > 0:
            k3 = int(max(0, c.lt(2) - 1.0) / 0.9) % 3
            dial(ax, 9.8, 4.6, 3, k3, 1.3, a2)
            text(ax, 9.8, 2.7, "căn bậc 3\n= núm vặn 3 nấc", 24, YEL, a2, linespacing=1.3)
            k5 = int(max(0, c.lt(2) - 3.0) / 0.6) % 5
            dial(ax, 13.8, 4.6, 5, k5, 1.3, a2 * c.p(2, 0.6, delay=3.0), color=ORA)
            text(ax, 13.8, 2.7, "căn bậc n\n= núm vặn n nấc", 24, ORA, a2 * c.p(2, 0.6, delay=3.0), linespacing=1.3)
            text(ax, 11.9, 1.4, "xoay A rồi B  =  xoay B rồi A", 26, GRN, a2 * c.p(2, 0.6, delay=6.5))
    # --- bậc ba
    B = c.p(3, 0.6) * (1 - c.p(5, 0.6))
    if B > 0:
        cx, cy = 3.6, 4.6
        flipped = int(max(0, c.lt(3) - 6.0) / 1.5) % 2 if c.on(3, 6.0) and not c.on(4) else 0
        pts = tri_pts(cx, cy, 1.6)
        order = [0, 1, 2] if not flipped else [0, 2, 1]
        draw_tri(ax, pts, [["1", "2", "3"][i] for i in order], alpha=B, colors=[ROOTC[i] for i in order])
        ang = np.linspace(0.3, 2 * np.pi - 0.3, 60) * (1 if not flipped else -1)
        ax.plot(cx + 0.7 * np.cos(ang + math.pi / 2), cy + 0.7 * np.sin(ang + math.pi / 2), color=GRN if not flipped else RED,
                lw=3, alpha=B * c.p(3, 0.5, delay=6.0))
        text(ax, cx, 2.1, "ngược chiều kim đồng hồ" if not flipped else "theo chiều kim đồng hồ", 22,
             GRN if not flipped else RED, B * c.p(3, 0.5, delay=6.0))
        text(ax, cx, 1.4, r"$\sqrt{\Delta}=(r_1-r_2)(r_2-r_3)(r_3-r_1)$", 24, FG, B * c.p(3, 0.5, delay=9.0))
        ladder(ax, 7.2, 6.4, [6, 3, 1], ["√", "∛"], 0.4 + 1.0 * c.span(3, 3) + 1.2 * c.p(4, 1.0, delay=1.5), B)
        a4 = c.p(4, 0.6) * B
        if a4 > 0:
            text(ax, 11.6, 4.4, r"$x=\sqrt[3]{-\frac{q}{2}+\sqrt{\frac{q^2}{4}+\frac{p^3}{27}}}\;+\;\sqrt[3]{-\frac{q}{2}-\sqrt{\frac{q^2}{4}+\frac{p^3}{27}}}$",
                 26, FG, a4)
            ah = c.p(4, 0.6, delay=7.5)
            card(ax, 7.9, 0.9, 7.6, 2.5, ec=YEL, fc="#1a2433", alpha=ah, lw=3)
            text(ax, 8.2, 2.95, "∛ ( … )   núm vặn 3 nấc", 24, YEL, ah, ha="left", weight="bold")
            card(ax, 10.3, 1.15, 4.9, 1.35, ec=BLUE, fc="#13233a", alpha=c.p(4, 0.6, delay=9.0), lw=3)
            text(ax, 12.75, 1.82, r"$\sqrt{\ \frac{q^2}{4}+\frac{p^3}{27}\ }$" + "  công tắc", 24, BLUE,
                 c.p(4, 0.6, delay=9.0))
    # --- bậc bốn
    C = c.p(5, 0.6)
    if C > 0:
        text(ax, 8, 6.6, "Bậc 4 (Ferrari)", 34, FG, C)
        ladder(ax, 1.0, 4.6, [24, 12, 4, 2, 1], ["√", "∛", "√", "√"], 0.5 + 4.5 * c.span(5, 5), C, w=1.5, gap=1.5)
        caption(fig, "Giải được bằng căn  ⟺  tháo đối xứng xuống 1 bằng công tắc và núm vặn", c.p(5, 0.8, delay=4))


# =====================================================================================  9. BẬC 5: KHỐI 60 KHÔNG THÁO ĐƯỢC
PHI = (1 + 5 ** 0.5) / 2
ICO_V = np.array([(0, s1, s2 * PHI) for s1 in (-1, 1) for s2 in (-1, 1)] +
                 [(s1, s2 * PHI, 0) for s1 in (-1, 1) for s2 in (-1, 1)] +
                 [(s2 * PHI, 0, s1) for s1 in (-1, 1) for s2 in (-1, 1)], float)
ICO_E = [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(np.linalg.norm(ICO_V[i] - ICO_V[j]) - 2) < 1e-6]


def icosa(ax, x, y, R, t, alpha=1.0):
    a, b = t * 0.6, 0.45 + 0.25 * math.sin(t * 0.3)
    Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    V = ICO_V @ Rz.T @ Rx.T
    V = V / np.linalg.norm(ICO_V[0]) * R
    for i, j in ICO_E:
        z = (V[i, 2] + V[j, 2]) / 2 / R
        front = z > -0.05
        ax.plot([x + V[i, 0], x + V[j, 0]], [y + V[i, 1], y + V[j, 1]], color=BLUE if front else FAINT,
                lw=3.5 if front else 1.5, alpha=alpha * (0.95 if front else 0.7), zorder=3 if front else 1)
    for i in range(12):
        if V[i, 2] > -0.05 * R:
            dot(ax, x + V[i, 0], y + V[i, 1], 0.08, YEL, alpha, z=4)


@scene("quintic", [
    "Còn bậc năm: năm nghiệm, một trăm hai mươi cách xáo trộn. Với phương trình bậc năm điển hình, "
    "cả một trăm hai mươi đều là đối xứng. Một căn bậc hai đầu tiên phá được một nửa, còn sáu mươi.",
    {"say": "Sáu mươi đối xứng này giống hệt sáu mươi phép xoay của khối hai mươi mặt đều.", "hold": 1.0},
    "Và khối này không tháo được. Không một công tắc hay núm vặn nào phá được nó thành phần nhỏ hơn. "
    "Bậc thang bị kẹt ở sáu mươi, nên không có công thức.",
    "Nhưng tại sao lại kẹt? Có một cách để thấy điều đó bằng mắt, do nhà toán học Nga Ác nôn đưa ra. "
    "Ta sẽ cho các nghiệm nhảy múa.",
], chapter="Bậc 5: khối 60 đối xứng không tháo được", part="Phần 3 · Công thức phá đối xứng")
def _(fig, c):
    header(fig, "Bậc 5: kẹt ở 60", "Phần 3 · Công thức phá đối xứng")
    ax = stage(fig)
    a = c.p(0, 0.6)
    prog = 0.5 + 1.0 * c.p(0, 1.0, delay=6.0) + 1.0 * c.p(2, 1.0, delay=1.0)
    ladder(ax, 2.6, 7.0, [120, 60, "?"], ["√", "✗"], prog, a, w=2.0, gap=1.8, stuck=c.on(2))
    ai = c.p(1, 0.8)
    if ai > 0:
        icosa(ax, 8, 3.6, 2.4, c.t, ai)
        text(ax, 12.6, 3.6, "60 phép xoay\nkhối 20 mặt", 30, BLUE, ai, linespacing=1.3)
    caption(fig, "Không công tắc, không núm vặn nào tháo được khối 60 này", c.p(2, 0.8, delay=1.5) * (1 - c.p(3, 0.5)), color=RED)
    caption(fig, "Vì sao? Hãy cho các nghiệm nhảy múa…", c.p(3, 0.8), color=YEL)


# =====================================================================================  10. VŨ ĐIỆU CỦA NGHIỆM (Arnold)
SLOT = [(math.cos(math.radians(90 + 72 * k)), math.sin(math.radians(90 + 72 * k))) for k in range(5)]


def dance_positions(moves, prog, R=2.2, cx=0.0, cy=0.0):
    """moves: danh sách (kiểu, các ô, chiều). prog ∈ [0, len(moves)].
    Trả về vị trí 5 nghiệm (theo màu) và ô hiện tại của mỗi nghiệm."""
    slot_of = list(range(5))  # nghiệm i đang ở ô slot_of[i]
    pos = [None] * 5
    S = [(cx + R * x, cy + R * y) for x, y in SLOT]
    for mi, (slots, d) in enumerate(moves):
        f = min(1.0, max(0.0, prog - mi))
        if f <= 0:
            break
        occ = {slot_of[i]: i for i in range(5)}
        n = len(slots)
        if n == 2:  # đổi chỗ 2 nghiệm bằng nửa vòng quanh trung điểm
            a, b = slots
            mid = ((S[a][0] + S[b][0]) / 2, (S[a][1] + S[b][1]) / 2)
            ang = math.pi * ease(f) * d
            tmp = {}
            for s in (a, b):
                tmp[occ[s]] = rot(S[s], mid, ang)
            new = {a: b, b: a}
        else:       # 3-chu trình: mỗi nghiệm trượt theo cạnh tam giác tới ô kế tiếp (d=-1: ngược lại)
            seq = list(slots) if d > 0 else list(slots)[::-1]
            new = {seq[k]: seq[(k + 1) % n] for k in range(n)}
            tmp = {}
            e = ease(f)
            for s in slots:
                q = new[s]
                tmp[occ[s]] = (lerp(S[s][0], S[q][0], e), lerp(S[s][1], S[q][1], e))
        if f >= 1:
            for i in range(5):
                if slot_of[i] in new:
                    pass
            slot_of = [new.get(s, s) for s in slot_of]
        else:
            for i in range(5):
                pos[i] = tmp.get(i)
            for i in range(5):
                if pos[i] is None:
                    pos[i] = S[slot_of[i]]
            return pos, slot_of
    return [S[slot_of[i]] for i in range(5)], slot_of


def coeffs_from_roots(pos, cx, cy, R):
    z = np.array([complex((p[0] - cx) / R, (p[1] - cy) / R) for p in pos])
    return np.poly(z)


@scene("dance_a", [
    "Lấy một phương trình bậc năm. Năm nghiệm của nó là năm điểm trên mặt phẳng phức, tô năm màu.",
    {"say": "Giờ ta thay đổi các hệ số thật chậm, đi một vòng, rồi quay về đúng chỗ cũ. "
            "Các nghiệm trôi theo, liên tục, không bao giờ nhảy cóc.", "hold": 2.0},
    "Hệ số đã về chỗ cũ, nên phương trình y như cũ, tập nghiệm cũng y như cũ. Nhưng nhìn kỹ: "
    "nghiệm đỏ và nghiệm xanh đã đổi chỗ cho nhau!",
    "Chọn những vòng đi khác nhau, ta có thể đổi chỗ bất kỳ hai nghiệm nào. Đó là sự thật thứ nhất.",
], chapter="Vũ điệu của nghiệm", part="Phần 4 · Chứng minh bằng mắt")
def _(fig, c):
    header(fig, "Hệ số đi một vòng → nghiệm đổi chỗ", "Phần 4 · Chứng minh bằng mắt")
    ax = stage(fig)
    cx, cy, R = 5.0, 4.3, 2.4
    a = c.p(0, 0.8)
    cplane(ax, cx, cy, 0.9, rx=4.2, ry=3.6, alpha=a * 0.6)
    prog = c.lin(1, c.dur(1) + 1.6, delay=2.0)
    moves = [((0, 1), 1)]
    pos, _ = dance_positions(moves, prog, R, cx, cy)
    # vệt đường đi
    if prog > 0:
        for i in (0, 1):
            tr = [dance_positions(moves, prog * k / 40, R, cx, cy)[0][i] for k in range(41)]
            ax.plot([p[0] for p in tr], [p[1] for p in tr], color=ROOTC[i], lw=3, alpha=0.45 * a)
    for i, p in enumerate(pos):
        dot(ax, *p, 0.2, ROOTC[i], a, z=6)
    # ô gốc (mờ)
    for k, (x, y) in enumerate(SLOT):
        dot(ax, cx + R * x, cy + R * y, 0.3, FAINT, a * 0.6, z=2, ec=DIM, lw=1.5)
    text(ax, cx, 0.35, "mặt phẳng nghiệm", 22, DIM, a)
    # bảng hệ số
    pcx, pcy, ps = 12.4, 4.6, 0.55
    ap = c.p(1, 0.6)
    card(ax, 9.6, 1.3, 5.6, 6.2, ec=DIM, alpha=ap, lw=1.5)
    text(ax, 12.4, 7.0, "hệ số của phương trình", 22, DIM, ap)
    full = [coeffs_from_roots(dance_positions(moves, f, R, cx, cy)[0], cx, cy, R) for f in np.linspace(0, 1, 60)]
    now = coeffs_from_roots(pos, cx, cy, R)
    for j, (k, col, dy) in enumerate([(3, ORA, 1.4), (5, PUR, -1.4)]):
        ys = pcy + dy
        trail = [f[k] for f in full[:max(1, int(prog * 59) + 1)]]
        ax.plot([pcx + ps * z.real for z in trail], [ys + ps * z.imag for z in trail], color=col, lw=3, alpha=ap)
        dot(ax, pcx + ps * full[0][k].real, ys + ps * full[0][k].imag, 0.22, FAINT, ap, z=2, ec=DIM, lw=1.5)
        dot(ax, pcx + ps * now[k].real, ys + ps * now[k].imag, 0.15, col, ap, z=6)
        text(ax, 10.3, ys, ["c₃", "c₀"][j], 24, col, ap)
    done = c.p(2, 0.6)
    text(ax, 12.4, 1.75, "về chỗ cũ ✓", 26, GRN, done)
    if done > 0:
        for i in (0, 1):
            p = pos[i]
            ax.add_patch(__import__("matplotlib").patches.Circle(p, 0.42 + 0.06 * math.sin(c.t * 6), fc="none",
                                                                 ec=ROOTC[i], lw=3, alpha=done, zorder=7))
        caption(fig, "Phương trình như cũ — nhưng đỏ và xanh đã đổi chỗ!", done, color=YEL)
    caption(fig, "Sự thật 1: bằng các vòng đi, ta xáo trộn được nghiệm tùy ý", c.p(3, 0.6), color=FG)


@scene("dance_b", [
    "Giờ xem một căn bậc hai làm gì khi đi vòng. Cho số z đi một vòng quanh số không. Căn z chỉ đi được nửa vòng.",
    {"say": "Z về chỗ cũ, nhưng căn z thì đã đổi dấu! Còn nếu vòng đi không bao quanh số không, căn z quay về y nguyên.",
     "hold": 0.5},
    "Vậy một căn bậc hai chỉ nhớ đúng một điều: bị đổi dấu hay không. Căn bậc ba nhớ nó bị xoay mấy nấc. "
    "Đó đúng là công tắc và núm vặn ta đã gặp.",
    {"say": "Và đây là mấu chốt. Đi vòng A, rồi vòng B, rồi A ngược lại, rồi B ngược lại. Núm vặn xoay theo A, theo B, "
            "rồi bị xoay ngược lại đúng bấy nhiêu. Vì thứ tự xoay núm không quan trọng, nó luôn quay về y nguyên. "
            "Vòng đi kiểu này gọi là vòng giao hoán tử.", "hold": 1.0},
], chapter="Căn thức chỉ nhớ một vòng xoay", part="Phần 4 · Chứng minh bằng mắt")
def _(fig, c):
    header(fig, "Một căn thức chỉ nhớ được 'đã xoay bao nhiêu'", "Phần 4 · Chứng minh bằng mắt")
    ax = stage(fig)
    A = 1 - c.p(2, 0.6)
    if A > 0:
        # z quanh 0
        for (cx, cy, title) in [(4.0, 4.4, "z"), (11.6, 4.4, "√z")]:
            cplane(ax, cx, cy, 0.85, rx=3.2, ry=3.0, alpha=A * c.p(0, 0.6))
            text(ax, cx, 7.5, title, 34, YEL if title == "z" else BLUE, A * c.p(0, 0.6), weight="bold")
        # vòng 1: quanh 0;  vòng 2: không quanh 0
        f1 = c.lin(0, 5.0, delay=3.0)
        f2 = c.lin(1, 4.0, delay=4.5)
        loop2 = f2 > 0
        f = f2 if loop2 else f1
        if loop2:
            z0, rr = 1.6 + 0j, 0.7
            zt = lambda u: z0 + rr * (np.exp(2j * np.pi * u) - 1)  # noqa: E731
        else:
            zt = lambda u: 1.6 * np.exp(2j * np.pi * u)  # noqa: E731
        us = np.linspace(0, f, 80)
        zs = zt(us)
        # nhánh liên tục của căn
        ws = [np.sqrt(complex(zs[0]))]
        for z in zs[1:]:
            w = np.sqrt(complex(z))
            ws.append(w if abs(w - ws[-1]) < abs(-w - ws[-1]) else -w)
        s = 0.85 * 1.2
        ax.plot(4.0 + s * zs.real, 4.4 + s * zs.imag, color=YEL, lw=3.5, alpha=A)
        dot(ax, 4.0 + s * zs[-1].real, 4.4 + s * zs[-1].imag, 0.16, YEL, A * c.p(0, 0.5, delay=1.0))
        wsa = np.array(ws)
        s2 = 0.85 * 1.6
        ax.plot(11.6 + s2 * wsa.real, 4.4 + s2 * wsa.imag, color=BLUE, lw=3.5, alpha=A)
        dot(ax, 11.6 + s2 * wsa[0].real, 4.4 + s2 * wsa[0].imag, 0.22, FAINT, A, z=2, ec=DIM, lw=1.5)
        dot(ax, 11.6 + s2 * wsa[-1].real, 4.4 + s2 * wsa[-1].imag, 0.16, BLUE, A * c.p(0, 0.5, delay=1.0))
        dot(ax, 4.0, 4.4, 0.1, RED, A * c.p(0, 0.5))
        if f1 >= 1 and not loop2:
            text(ax, 11.6, 1.1, "√z đổi dấu!", 30, RED, A * c.p(1, 0.5), weight="bold")
        if loop2 and f2 >= 1:
            text(ax, 11.6, 1.1, "√z về y nguyên", 30, GRN, A, weight="bold")
    B = c.p(2, 0.6) * (1 - c.p(3, 0.6))
    if B > 0:
        switch(ax, 5.0, 4.4, 0.5 + 0.5 * math.copysign(1, math.sin(c.t * 2)), B)
        text(ax, 5.0, 3.0, "√ : đổi dấu hay không", 28, BLUE, B)
        dial(ax, 11.0, 4.4, 3, int(c.t / 0.8) % 3, 1.3, B)
        text(ax, 11.0, 2.5, "∛ : xoay mấy nấc", 28, YEL, B)
    C = c.p(3, 0.6)
    if C > 0:
        steps = [("A", 1), ("B", 2), ("A⁻¹", -1), ("B⁻¹", -2)]
        k = int(min(4, max(0, (c.lt(3) - 3.0) / 2.2)) + 1e-9)
        pos = sum(st[1] for st in steps[:k])
        fr = min(1, max(0, (c.lt(3) - 3.0) / 2.2 - k))
        cur = pos + (steps[k][1] * ease(fr) if k < 4 else 0)
        dial(ax, 8, 4.6, 6, cur, 1.9, C)
        for i, (nm, d) in enumerate(steps):
            col = GRN if i < k else (YEL if i == k else DIM)
            text(ax, 2.2 + i * 1.6, 7.0, nm, 34, col, C * c.p(3, 0.4, delay=1.0 + 0.4 * i), weight="bold")
            if i < 3:
                text(ax, 3.0 + i * 1.6, 7.0, "→", 26, DIM, C * c.p(3, 0.4, delay=1.0 + 0.4 * i))
        text(ax, 12.8, 5.2, f"tổng: {sum(st[1] for st in steps[:k]):+d} nấc" if k < 4 else "tổng: 0 nấc", 30,
             GRN if k >= 4 else FG, C)
        if k >= 4:
            check(ax, 12.8, 4.1, True, alpha=C)
        caption(fig, "Vòng giao hoán tử  A·B·A⁻¹·B⁻¹  luôn đưa căn thức về y nguyên", c.p(3, 0.8, delay=12))


@scene("dance_c", [
    "Bây giờ ghép hai sự thật lại. Giả sử có một công thức nghiệm chỉ dùng một tầng căn. "
    "Đi một vòng giao hoán tử: mọi căn trong công thức đều quay về, nên công thức cho ra đúng giá trị ban đầu.",
    {"say": "Nhưng các nghiệm thì sao? Vòng A đổi đỏ với xanh. Vòng B đổi xanh với vàng. Đi A, rồi B, rồi A ngược, rồi B ngược.",
     "hold": 9.5},
    "Ba nghiệm đỏ, xanh, vàng đã xoay vòng cho nhau, không về chỗ cũ! Công thức thì đứng yên, nghiệm thì đã đi. "
    "Vậy công thức đó không thể cho ra nghiệm. Mâu thuẫn!",
    "Công thức có hai tầng căn, căn lồng trong căn? Thì ta đi giao hoán tử của những vòng giao hoán tử. "
    "Tầng trong quay về sau lần thứ nhất, tầng ngoài quay về sau lần thứ hai. Cứ mỗi tầng căn, thêm một lớp giao hoán tử.",
    {"say": "Và với năm nghiệm, trò này không bao giờ dừng. Hãy xem: một vòng xoay ba nghiệm đỏ, xanh, vàng, chính là giao hoán tử "
            "của hai vòng xoay ba nghiệm khác, dùng thêm nghiệm xanh lá và tím.", "hold": 9.0},
    "Vậy dù công thức lồng bao nhiêu tầng căn, ta vẫn dựng được một điệu nhảy làm mọi căn quay về, "
    "còn các nghiệm vẫn bị xáo trộn. Không công thức nào theo kịp.",
    "Với bốn nghiệm thì khác: sau ba lớp giao hoán tử, mọi điệu nhảy đều đưa nghiệm về chỗ cũ. Trò chơi dừng lại, "
    "và công thức bậc bốn tồn tại. Năm là con số nhỏ nhất mà các nghiệm nhảy múa mãi không chịu dừng. "
    "Đó là lý do không có công thức nghiệm bậc năm.",
], chapter="Chứng minh: vì sao bậc 5 không có công thức", part="Phần 4 · Chứng minh bằng mắt")
def _(fig, c):
    header(fig, "Công thức đứng yên — nghiệm vẫn nhảy múa", "Phần 4 · Chứng minh bằng mắt")
    ax = stage(fig)
    cx, cy, R = 4.6, 4.2, 2.3
    # pha 1: giao hoán tử của 2 phép đổi chỗ
    P1 = 1 - c.p(3, 0.6)
    names = ["đỏ", "xanh", "vàng", "xanh lá", "tím"]
    if P1 > 0:
        moves = [((0, 1), 1), ((1, 2), 1), ((0, 1), -1), ((1, 2), -1)]
        labels = ["A", "B", "A⁻¹", "B⁻¹"]
        prog = c.lin(1, 10.5, delay=5.5) * 4
        pos, slot_of = dance_positions(moves, prog, R, cx, cy)
        a = c.p(0, 0.8)
        for k, (x, y) in enumerate(SLOT):
            dot(ax, cx + R * x, cy + R * y, 0.32, FAINT, a * 0.6 * P1, z=2, ec=DIM, lw=1.5)
        for i, p in enumerate(pos):
            dot(ax, *p, 0.22, ROOTC[i], a * P1, z=6)
        for i, nm in enumerate(labels):
            col = GRN if prog >= i + 1 else (YEL if prog > i else DIM)
            text(ax, 1.4 + i * 1.6, 7.6, nm, 32, col, P1 * c.p(1, 0.4, delay=1.5 + 2.0 * i), weight="bold")
        # bảng công thức
        card(ax, 9.3, 3.9, 6.2, 3.2, ec=YEL, alpha=a * P1)
        text(ax, 12.4, 6.5, "Công thức 1 tầng căn", 26, YEL, a * P1)
        dial(ax, 11.0, 5.0, 6, [0, 1, 3, 2, 0][min(4, int(prog))] if prog < 4 else 0, 0.8, a * P1)
        text(ax, 13.6, 5.0, "về chỗ cũ ✓" if prog >= 4 else "…", 26, GRN if prog >= 4 else DIM, a * P1)
        card(ax, 9.3, 0.9, 6.2, 2.6, ec=RED, alpha=c.p(2, 0.6) * P1)
        text(ax, 12.4, 2.85, "Nghiệm: đỏ → xanh → vàng → đỏ", 24, FG, c.p(2, 0.6) * P1)
        text(ax, 12.4, 1.8, "KHÔNG về chỗ cũ ✗", 30, RED, c.p(2, 0.6) * P1, weight="bold")
    # pha 2: lồng tầng
    P2 = c.p(3, 0.6) * (1 - c.p(4, 0.6))
    if P2 > 0:
        def box(x, y, w, h, t, col, al):
            card(ax, x, y, w, h, ec=col, fc="#13233a", alpha=al, lw=2.5)
            text(ax, x + w / 2, y + h / 2, t, 26, col, al)
        box(5.6, 6.2, 4.8, 1.0, "[ [A, B], [C, D] ]", YEL, P2)
        box(1.6, 4.0, 4.8, 1.0, "[A, B]", BLUE, P2 * c.p(3, 0.5, delay=2))
        box(9.6, 4.0, 4.8, 1.0, "[C, D]", BLUE, P2 * c.p(3, 0.5, delay=2))
        for x in (4.0, 12.0):
            arrow(ax, (x, 5.05), (8 + (x - 8) * 0.3, 6.15), DIM, P2 * c.p(3, 0.5, delay=2))
        text(ax, 8, 2.6, "tầng căn trong quay về  →  tầng căn ngoài quay về", 28, GRN, P2 * c.p(3, 0.5, delay=7))
        text(ax, 8, 1.6, "mỗi tầng căn  =  thêm một lớp giao hoán tử", 28, FG, P2 * c.p(3, 0.5, delay=10))
    # pha 3: 3-chu trình = giao hoán tử của hai 3-chu trình (cần đủ 5 nghiệm)
    P3 = c.p(4, 0.6) * (1 - c.p(6, 0.6))
    if P3 > 0:
        # C xoay ô 1,2,3 (xanh, vàng, xanh lá); D xoay ô 0,2,4 (đỏ, vàng, tím) → [C, D] xoay đỏ, xanh, vàng
        moves = [((1, 2, 3), 1), ((0, 2, 4), 1), ((1, 2, 3), -1), ((0, 2, 4), -1)]
        prog = c.lin(4, 10.0, delay=c.dur(4) - 2.0) * 4 if c.on(4) else 0
        pos, slot_of = dance_positions(moves, prog, R, cx, cy)
        for k, (x, y) in enumerate(SLOT):
            dot(ax, cx + R * x, cy + R * y, 0.32, FAINT, P3 * 0.6, z=2, ec=DIM, lw=1.5)
        for i, p in enumerate(pos):
            dot(ax, *p, 0.22, ROOTC[i], P3, z=6)
        labels = ["C", "D", "C⁻¹", "D⁻¹"]
        for i, nm in enumerate(labels):
            col = GRN if prog >= i + 1 else (YEL if prog > i else DIM)
            text(ax, 1.4 + i * 1.6, 7.6, nm, 32, col, P3, weight="bold")
        text(ax, 12.4, 6.4, "C: xoay xanh, vàng, xanh lá", 22, FG, P3, ha="center")
        text(ax, 12.4, 5.7, "D: xoay đỏ, vàng, tím", 22, FG, P3)
        done = prog >= 4
        text(ax, 12.4, 4.3, "[C, D] = xoay đỏ, xanh, vàng" if done else "", 26, YEL, P3, weight="bold")
        text(ax, 12.4, 3.4, "lại là một vòng xoay 3 nghiệm!", 26, YEL, P3 if done else 0)
        text(ax, 12.4, 2.2, "⟹ lồng được mãi, không bao giờ hết", 26, RED, P3 * c.p(5, 0.6))
    P4 = c.p(6, 0.6)
    if P4 > 0:
        text(ax, 4.0, 6.6, "4 nghiệm", 36, GRN, P4, weight="bold")
        ladder(ax, 0.6, 4.8, [24, 12, 4, 1], ["[,]", "[,]", "[,]"], 3.5, P4, w=1.1, gap=0.8)
        text(ax, 4.2, 3.2, "giao hoán tử lồng 3 lớp → đứng yên", 24, GRN, P4)
        text(ax, 12.0, 6.6, "5 nghiệm", 36, RED, P4 * c.p(6, 0.5, delay=3.0), weight="bold")
        ladder(ax, 8.6, 4.8, [120, 60, 60, 60], ["[,]", "[,]", "[,]"], 3.5, P4 * c.p(6, 0.5, delay=3.0), w=1.1, gap=0.8,
               stuck=True)
        text(ax, 12.0, 3.2, "nhảy múa mãi, không dừng", 24, RED, P4 * c.p(6, 0.5, delay=3.0))
        caption(fig, "Không có công thức nghiệm bằng căn cho phương trình bậc 5", c.p(6, 0.8, delay=9), color=YEL)


# =====================================================================================  11. THỰC TẾ & TỔNG KẾT
@scene("legacy", [
    "Cách nghĩ 'nhìn đối xứng thay vì tính toán' đã giải những bí ẩn hàng nghìn năm. "
    "Người Hy Lạp cổ đại không làm sao gấp đôi thể tích khối lập phương chỉ bằng thước và com pa.",
    "Thước và com pa chỉ tạo ra được căn bậc hai. Mỗi bước, bậc của số dựng được nhân lên hai: hai, bốn, tám, mười sáu. "
    "Còn cạnh khối gấp đôi là căn bậc ba của hai, có bậc ba. Ba không bao giờ là lũy thừa của hai. Không thể dựng được. "
    "Hai nghìn năm, giải trong một dòng, nhờ định lý tháp.",
    "Còn những hệ số học hữu hạn mà Ga loa phát hiện, ngày nay gọi là trường Ga loa, nằm trong mã QR, đĩa CD, "
    "và chuẩn mã hóa AES bảo vệ mỗi giao dịch ngân hàng của bạn.",
    {"say": "Tóm lại: các nghiệm có đối xứng. Khai căn là phá đối xứng bằng công tắc và núm vặn. "
            "Bậc năm có một khối sáu mươi đối xứng mà các nghiệm nhảy múa mãi không dừng, nên không công thức nào đuổi kịp. "
            "Cảm ơn bạn đã xem.", "hold": 2.0},
], chapter="Ứng dụng và tổng kết", part="Tổng kết")
def _(fig, c):
    ax = stage(fig)
    A = 1 - c.p(2, 0.6)
    if A > 0:
        header(fig, "Gấp đôi khối lập phương: bất khả", "Tổng kết", alpha=A)
        # hai khối lập phương (vẽ xiên)
        def cube(x, y, s, col, al):
            d = 0.45 * s
            f = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
            t = [(x, y + s), (x + d, y + s + d), (x + s + d, y + s + d), (x + s, y + s)]
            r = [(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)]
            for P, fc in [(f, "#1b3350"), (t, "#24476d"), (r, "#163049")]:
                poly(ax, P, fc=fc, ec=col, lw=3, alpha=al)
        a0 = c.p(0, 0.8) * A
        cube(0.8, 3.2, 2.0, BLUE, a0)
        text(ax, 2.1, 2.6, "cạnh 1, thể tích 1", 22, DIM, a0)
        g = c.p(0, 1.5, delay=4.0)
        cube(4.4, 3.2, 2.0 * (1 + 0.26 * g), YEL, a0 * g)
        text(ax, 6.0, 2.6, "cạnh ∛2, thể tích 2", 22, YEL, a0 * g)
        a1 = c.p(1, 0.6) * A
        if a1 > 0:
            text(ax, 12.4, 7.2, "thước + com pa:", 28, FG, a1)
            ladder(ax, 9.3, 6.1, [1, 2, 4, 8, 16], ["×2", "×2", "×2", "×2"], 0.5 + 4 * c.p(1, 4.0, delay=2.0), a1, w=0.85, gap=0.62)
            text(ax, 12.4, 4.3, r"$[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$", 34, YEL, c.p(1, 0.5, delay=9.0) * A)
            text(ax, 12.4, 3.2, "3 không là lũy thừa của 2", 28, RED, c.p(1, 0.5, delay=11.5) * A)
            check(ax, 12.4, 2.2, False, alpha=c.p(1, 0.5, delay=13.0) * A)
    B = c.p(2, 0.6) * (1 - c.p(3, 0.6))
    if B > 0:
        header(fig, "Trường Galois trong đời sống", "Tổng kết", alpha=B)
        rng = np.random.default_rng(7)
        n, s, x0, y0 = 21, 0.19, 2.0, 2.3
        M = rng.random((n, n)) < 0.5
        for (fx, fy) in [(0, 0), (0, n - 7), (n - 7, n - 7)]:
            M[fy:fy + 7, fx:fx + 7] = False
            M[fy, fx:fx + 7] = M[fy + 6, fx:fx + 7] = True
            M[fy:fy + 7, fx] = M[fy:fy + 7, fx + 6] = True
            M[fy + 2:fy + 5, fx + 2:fx + 5] = True
        prog = c.p(2, 2.0)
        for i in range(n):
            for j in range(n):
                if M[i, j] and (i * n + j) / (n * n) <= prog:
                    ax.add_patch(__import__("matplotlib").patches.Rectangle((x0 + j * s, y0 + (n - 1 - i) * s), s, s,
                                                                            fc=FG, ec="none", alpha=B))
        text(ax, 4.0, 1.6, "mã QR (Reed–Solomon)", 24, FG, B)
        th = np.linspace(0, 2 * np.pi, 100)
        for r, col in [(1.9, DIM), (0.5, DIM)]:
            ax.plot(8.0 + r * np.cos(th), 4.3 + r * np.sin(th), color=col, lw=3, alpha=B * c.p(2, 0.6, delay=3))
        text(ax, 8.0, 1.6, "đĩa CD / DVD", 24, FG, B * c.p(2, 0.6, delay=3))
        al = c.p(2, 0.6, delay=6)
        card(ax, 11.3, 2.7, 2.4, 2.0, ec=YEL, alpha=B * al)
        ax.add_patch(__import__("matplotlib").patches.Arc((12.5, 4.7), 1.6, 2.0, theta1=0, theta2=180, color=YEL, lw=5,
                                                          alpha=B * al))
        text(ax, 12.5, 1.6, "mã hóa AES: GF(2⁸)", 24, FG, B * al)
    C = c.p(3, 0.8)
    if C > 0:
        text(ax, 8, 7.4, "Tóm tắt trong 3 câu", 40, YEL, C, weight="bold")
        lines = ["1.  Các nghiệm có đối xứng — nhóm Galois.",
                 "2.  Khai căn = phá đối xứng bằng công tắc / núm vặn.",
                 "3.  Bậc 5: khối 60 đối xứng — nghiệm nhảy múa mãi, công thức không đuổi kịp."]
        for i, l in enumerate(lines):
            text(ax, 1.5, 5.6 - i * 1.25, l, 30, FG, C * c.p(3, 0.5, delay=1.0 + 4.0 * i), ha="left")
        text(ax, 8, 1.3, "Cảm ơn bạn đã xem!", 36, BLUE, c.p(3, 0.8, delay=c.dur(3) - 2.0))


SUB_FIX = [("Ga loa", "Galois"), ("A ben", "Abel"), ("Các đa nô", "Cardano"), ("Phe ra ri", "Ferrari"),
           ("Ác nôn", "Arnold"), ("Ba Bi Lon", "Babylon"), ("ô mê ga", "omega"), ("Đen ta", "Delta"),
           ("com pa", "compa")]

if __name__ == "__main__":
    main(SCENES, os.path.join(os.path.dirname(os.path.abspath(__file__)), "Ly_thuyet_Galois.mp4"), SUB_FIX)
