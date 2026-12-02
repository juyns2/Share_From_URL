"""Nội dung video: Đường tới hạn 1/2 và Giả thuyết Riemann."""
import figs as F

Y, A, G, R, W = F.YEL, F.ACC, F.GRN, F.RED, F.FG


def T(s, size=30, c=W, x=0.06, gap=1.0):
    return dict(k="t", s=s, size=size, c=c, x=x, gap=gap)


def M(s, size=36, c=A, gap=1.1):
    return dict(k="m", s=s, size=size, c=c, gap=gap)


def B(title, lines, c=G, size=28, x=0.06, w=0.88):
    return dict(k="box", title=title, lines=lines, c=c, size=size, x=x, w=w)


def FIG(f, rect):
    return dict(k="fig", f=f, rect=rect)


def SP(h=0.03):
    return dict(k="sp", h=h)


def S(title, part, steps, kind="normal", **kw):
    d = dict(title=title, part=part, steps=steps, kind=kind)
    d.update(kw)
    return d


def st(add, say):
    return dict(add=add if isinstance(add, list) else [add], say=say)


# Lời đọc viết theo phiên âm cho giọng đọc; phụ đề đổi lại thành tên/ký hiệu gốc.
SUB_FIX = [("Ri man", "Riemann"), ("Ơ le", "Euler"), ("Gau xơ", "Gauss"), ("Hác đi", "Hardy"),
           ("Tiu rinh", "Turing"), ("Xi gồn", "Siegel"), ("A đa ma", "Hadamard"),
           ("Đờ la Va lê Pu xanh", "de la Vallée Poussin"), ("Xen béc", "Selberg"), ("Lê vin xơn", "Levinson"),
           ("Côn rây", "Conrey"), ("Ô đờ lít cô", "Odlyzko"), ("Phôn Man gôn", "von Mangoldt"),
           ("Phôn Cốc", "von Koch"), ("Tít mát", "Titchmarsh"), ("Plát", "Platt"), ("Trát gian", "Trudgian"),
           ("Clây", "Clay"), ("Gua đông", "Gourdon"), ("Hin bớt", "Hilbert"), ("Sơn ha gơ", "Schönhage"), ("Ba xen", "Basel"), ("tê hoa", "T"), ("bê ta", "β"), ("Lô ga rít", "logarit"),
           ("xích ma", "σ"), ("dê ta", "ζ"), ("thê ta", "θ"), ("gam ma", "γ"), ("Gam ma", "Gamma"), ("pờ xi", "ψ"), ("xi", "ξ"), ("rô", "ρ"), ("ích", "x"), ("ét", "s"), ("tê", "t"), ("pê", "p"), ("en", "n")]

SLIDES = []

# ------------------------------------------------------------ MỞ ĐẦU
SLIDES.append(S("GIẢ THUYẾT RIEMANN", "", [
    st([], "Xin chào các bạn. Trong video này, chúng ta sẽ tìm hiểu bài toán nổi tiếng nhất của toán học còn chưa được giải: "
           "giả thuyết Ri man. Ta sẽ xem hàm dê ta là gì, vì sao các không điểm của nó lại gắn với số nguyên tố, "
           "đường tới hạn một phần hai là gì, và đặc biệt là người ta kiểm tra giả thuyết này trên máy tính như thế nào. "
           "Cuối video có năm bài tập với lời giải chi tiết."),
], kind="title", subtitle="Đường tới hạn  Re(s) = 1/2  và các không điểm của hàm zeta",
    tagline="Giải thích  •  Ví dụ  •  Kiểm chứng bằng số  •  Bài tập",
    formula=r"$\zeta(\rho)=0,\ \ 0<\mathrm{Re}\,\rho<1\ \ \Longrightarrow\ \ \mathrm{Re}\,\rho=\frac{1}{2}\ \ ?$"))

SLIDES.append(S("Bài toán: số nguyên tố phân bố thế nào?", "Mở đầu", [
    st([T("2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, ...", c=Y),
        T(r"$\pi(x)$" + " = số các số nguyên tố " + r"$\leq x$" + ".     Ví dụ:  " + r"$\pi(10)=4,\ \ \pi(100)=25$", gap=1.3),
        FIG(F.prime_count, [0.62, 0.1, 0.35, 0.45])],
       "Các số nguyên tố trông có vẻ xuất hiện rất ngẫu nhiên. Gọi pi của ích là số các số nguyên tố không vượt quá ích. "
       "Ví dụ, pi của mười bằng bốn, vì có bốn số nguyên tố hai, ba, năm, bảy. Pi của một trăm bằng hai mươi lăm."),
    st([T("Gauss (≈1792):", c=A, size=28),
        T(r"$\pi(x)\approx\dfrac{x}{\ln x}\approx\mathrm{Li}(x)=\int_2^x\dfrac{dt}{\ln t}$", size=28, gap=1.2),
        T("Định lý số nguyên tố (1896):", c=G, size=28),
        T(r"$\pi(x)\sim\mathrm{Li}(x)$", size=30, c=G)],
       "Khi còn là thiếu niên, Gau xơ đã đoán rằng pi của ích xấp xỉ ích chia lô ga rít tự nhiên của ích, "
       "và tốt hơn nữa là hàm tích phân lô ga rít, Li của ích. Trên hình, đường bậc thang màu vàng là pi của ích, "
       "đường xanh là Li của ích: chúng gần như trùng nhau. Điều này được chứng minh năm một nghìn tám trăm chín mươi sáu, "
       "gọi là định lý số nguyên tố."),
    st([B("Câu hỏi then chốt", ["Sai số  " + r"$\pi(x)-\mathrm{Li}(x)$" + "  lớn đến mức nào?",
                                 "Câu trả lời: các không điểm của hàm zeta.",
                                 "→  Giả thuyết Riemann"], c=Y, w=0.5, size=26)],
       "Nhưng câu hỏi quan trọng hơn là: sai số giữa pi của ích và Li của ích lớn đến đâu? "
       "Ri man đã phát hiện rằng câu trả lời được điều khiển hoàn toàn bởi các không điểm của một hàm số đặc biệt: hàm dê ta."),
]))

# ------------------------------------------------------------ PHẦN 1: HÀM ZETA
P1 = "Phần 1 · Hàm zeta"
SLIDES.append(S("Hàm zeta của Euler", P1, [
    st([M(r"$\zeta(s)=\sum_{n=1}^{\infty}\dfrac{1}{n^s}=1+\dfrac{1}{2^s}+\dfrac{1}{3^s}+\dfrac{1}{4^s}+\cdots$", size=38),
        T("Hội tụ khi  " + r"$s>1$" + ".   " + r"$s=1$" + ": chuỗi điều hòa, phân kỳ.", gap=1.2)],
       "Hàm dê ta được định nghĩa là tổng của một chia en mũ ét, với en chạy từ một đến vô cùng. "
       "Với ét là số thực lớn hơn một, chuỗi này hội tụ. Với ét bằng một, ta được chuỗi điều hòa, phân kỳ ra vô cùng."),
    st([T("Euler (1734):   " + r"$\zeta(2)=1+\dfrac{1}{4}+\dfrac{1}{9}+\dfrac{1}{16}+\cdots=\dfrac{\pi^2}{6}$", c=Y, gap=1.3)],
       "Năm một nghìn bảy trăm ba mươi tư, Ơ le gây chấn động khi tính được dê ta của hai bằng pi bình chia sáu. "
       "Đây là bài toán Ba xen nổi tiếng."),
    st([B("Tích Euler  (cây cầu tới số nguyên tố)", [
        r"$\zeta(s)=\prod_{p}\dfrac{1}{1-p^{-s}}=\dfrac{1}{1-2^{-s}}\cdot\dfrac{1}{1-3^{-s}}\cdot\dfrac{1}{1-5^{-s}}\cdots$" + "   (p chạy trên các số nguyên tố)",
        "Lý do: khai triển mỗi thừa số  " + r"$\frac{1}{1-p^{-s}}=1+p^{-s}+p^{-2s}+\cdots$" + "  rồi nhân lại;",
        "mỗi  n  xuất hiện đúng một lần nhờ phân tích thừa số nguyên tố duy nhất.",
    ], c=Y, size=27)],
       "Phát hiện quan trọng nhất của Ơ le là tích Ơ le: dê ta của ét bằng tích, lấy trên mọi số nguyên tố pê, "
       "của một chia cho một trừ pê mũ trừ ét. Lý do: mỗi thừa số là một cấp số nhân, bằng một cộng pê mũ trừ ét cộng pê mũ trừ hai ét, và cứ thế. "
       "Nhân tất cả lại, mỗi số tự nhiên en xuất hiện đúng một lần, nhờ định lý phân tích thừa số nguyên tố duy nhất. "
       "Đây là cây cầu nối hàm dê ta với số nguyên tố. Hệ quả nhỏ: vì dê ta của một phân kỳ, nên tích phải có vô hạn thừa số, "
       "tức là có vô hạn số nguyên tố."),
]))

SLIDES.append(S("Riemann 1859: cho  s  là số phức", P1, [
    st([T(r"$s=\sigma+it$" + ",   " + r"$\sigma=\mathrm{Re}\,s$" + ",  " + r"$t=\mathrm{Im}\,s$", c=A),
        T(r"$|n^{-s}|=|e^{-(\sigma+it)\ln n}|=n^{-\sigma}$" + "  ⇒  chuỗi hội tụ khi  " + r"$\sigma>1$", size=28, gap=1.3),
        FIG(F.strip_basic, [0.69, 0.05, 0.28, 0.75])],
       "Năm một nghìn tám trăm năm mươi chín, trong bài báo duy nhất về lý thuyết số của mình, Ri man có một bước đi táo bạo: "
       "cho ét là số phức, ét bằng xích ma cộng i tê. Vì giá trị tuyệt đối của en mũ trừ ét bằng en mũ trừ xích ma, "
       "chuỗi hội tụ trên cả nửa mặt phẳng xích ma lớn hơn một, vùng màu xanh lá trên hình."),
    st([B("Thác triển giải tích", [
        r"$\zeta(s)$" + " mở rộng được thành hàm chỉnh hình",
        "trên cả mặt phẳng, trừ một cực đơn tại  " + r"$s=1$" + ".",
        "Ví dụ, với  " + r"$\sigma>0$" + ":",
        r"$\zeta(s)=\dfrac{1}{1-2^{1-s}}\left(1-\dfrac{1}{2^s}+\dfrac{1}{3^s}-\dfrac{1}{4^s}+\cdots\right)$",
    ], c=Y, size=26, w=0.6)],
       "Bước then chốt là thác triển giải tích: hàm dê ta có thể mở rộng một cách duy nhất thành một hàm chỉnh hình trên toàn mặt phẳng phức, "
       "chỉ trừ một cực đơn tại ét bằng một. Ví dụ, với xích ma dương, ta dùng chuỗi đan dấu một trừ một phần hai mũ ét cộng một phần ba mũ ét, "
       "chuỗi này hội tụ, rồi chia cho một trừ hai mũ một trừ ét. "
       "Từ đây trở đi, khi nói dê ta của ét, ta luôn hiểu là hàm đã được thác triển này."),
]))

SLIDES.append(S("Phương trình hàm: tấm gương tại  Re s = 1/2", P1, [
    st([M(r"$\zeta(s)=2^s\,\pi^{s-1}\,\sin\!\left(\dfrac{\pi s}{2}\right)\Gamma(1-s)\,\zeta(1-s)$", size=34)],
       "Ri man chứng minh phương trình hàm: dê ta của ét bằng hai mũ ét nhân pi mũ ét trừ một, nhân sin của pi ét chia hai, "
       "nhân hàm Gam ma của một trừ ét, nhân dê ta của một trừ ét. Phương trình này liên hệ giá trị tại ét với giá trị tại một trừ ét."),
    st([T("Dạng đối xứng:", c=A),
        M(r"$\xi(s)=\frac{1}{2}s(s-1)\,\pi^{-s/2}\,\Gamma\!\left(\frac{s}{2}\right)\zeta(s)$" + ",     " + r"$\xi(s)=\xi(1-s)$", size=32, c=Y)],
       "Đẹp hơn, nếu đặt xi của ét bằng một phần hai ét nhân ét trừ một, nhân pi mũ trừ ét chia hai, nhân Gam ma của ét chia hai, nhân dê ta của ét, "
       "thì xi là hàm nguyên, và xi của ét bằng xi của một trừ ét."),
    st([T("Phép  " + r"$s\mapsto1-s$" + "  là phép đối xứng qua điểm  " + r"$s=\frac{1}{2}$" + ";  kết hợp với  " + r"$\overline{\zeta(s)}=\zeta(\bar s)$" + ":", size=27),
        T("đồ thị không điểm đối xứng qua đường thẳng  " + r"$\sigma=\frac{1}{2}$" + "  và qua trục thực.", size=27, c=G)],
       "Phép biến ét thành một trừ ét chính là phép đối xứng qua điểm một phần hai. Kết hợp với việc dê ta của liên hợp ét bằng liên hợp của dê ta ét, "
       "ta suy ra: tập không điểm đối xứng qua đường thẳng xích ma bằng một phần hai, và đối xứng qua trục thực. "
       "Đường thẳng một phần hai này chính là tấm gương của hàm dê ta: ta gọi nó là đường tới hạn."),
]))

# ------------------------------------------------------------ PHẦN 2: KHÔNG ĐIỂM VÀ RH
P2 = "Phần 2 · Không điểm & giả thuyết"
SLIDES.append(S("Hai loại không điểm", P2, [
    st([T("Không điểm tầm thường:  " + r"$s=-2,-4,-6,\ldots$", c=R),
        T("(do thừa số  " + r"$\sin(\pi s/2)$" + "  trong phương trình hàm)", size=26, gap=1.3),
        FIG(F.strip_trivial, [0.69, 0.05, 0.28, 0.75])],
       "Hàm dê ta có hai loại không điểm. Loại thứ nhất là các không điểm tầm thường, tại trừ hai, trừ bốn, trừ sáu, và cứ thế. "
       "Chúng sinh ra từ thừa số sin của pi ét chia hai trong phương trình hàm."),
    st([T("Không điểm không tầm thường  " + r"$\rho=\beta+i\gamma$" + ":", c=Y),
        T("•  không có ở  " + r"$\sigma>1$" + "  (tích Euler ≠ 0)", size=26),
        T("•  không có trên  " + r"$\sigma=1$" + "  (Hadamard, Vallée Poussin 1896)", size=26),
        T("•  đối xứng  ⇒  không có ở  " + r"$\sigma\leq0$" + "  (trừ loại tầm thường)", size=26),
        T("⇒  tất cả nằm trong DẢI TỚI HẠN  " + r"$0<\sigma<1$", c=A, size=29)],
       "Loại thứ hai là các không điểm không tầm thường, ký hiệu rô bằng bê ta cộng i gam ma. Ở vùng xích ma lớn hơn một không có không điểm nào, "
       "vì tích Ơ le khác không. Trên đường xích ma bằng một cũng không có, đây là kết quả của A đa ma và Đờ la Va lê Pu xanh năm một nghìn tám trăm chín mươi sáu, "
       "và nó tương đương với định lý số nguyên tố. Nhờ phương trình hàm, phía xích ma nhỏ hơn hoặc bằng không cũng không có, trừ các không điểm tầm thường. "
       "Vậy mọi không điểm không tầm thường đều nằm trong dải tới hạn, xích ma từ không đến một, phần tô xanh trên hình."),
    st([FIG(F.strip_sym, [0.69, 0.05, 0.28, 0.75])],
       "Và do tính đối xứng, các không điểm đi theo bộ bốn: rô, liên hợp của rô, một trừ rô, và một trừ liên hợp của rô. "
       "Nếu một không điểm nằm lệch khỏi đường một phần hai, thì sẽ có một không điểm nữa đối xứng với nó ở phía bên kia."),
]))

SLIDES.append(S("Giả thuyết Riemann", P2, [
    st([B("Giả thuyết Riemann (1859)", [
        "Mọi không điểm không tầm thường của  " + r"$\zeta(s)$",
        "đều nằm trên đường tới hạn   " + r"$\mathrm{Re}\,s=\frac{1}{2}$" + ".",
    ], c=Y, size=30, w=0.6), FIG(F.strip_full, [0.72, 0.05, 0.25, 0.75])],
       "Và đây là giả thuyết Ri man: mọi không điểm không tầm thường của hàm dê ta đều nằm trên đường tới hạn, phần thực bằng một phần hai. "
       "Trên hình, năm cặp không điểm đầu tiên, màu vàng, đều nằm đúng trên đường này."),
    st([T("Không điểm đầu:  " + r"$\frac{1}{2}\pm 14.1347\,i,\ \ \frac{1}{2}\pm 21.0220\,i,\ \ \frac{1}{2}\pm 25.0109\,i,\ \ldots$", size=25, c=A),
        T("Hilbert 1900: bài toán số 8.   Clay 2000: giải 1 triệu USD.", size=25),
        T("Đã chứng minh:  vô hạn không điểm trên đường (Hardy 1914);", size=25),
        T("tỉ lệ dương (Selberg 1942),  ≥ 1/3 (Levinson 1974),", size=25),
        T("≥ 2/5 (Conrey 1989),  > 41% (2020).", size=25),
        T("Chưa ai chứng minh được TẤT CẢ.", size=28, c=R)],
       "Không điểm đầu tiên là một phần hai cộng mười bốn phẩy một ba bốn bảy i, rồi đến hai mươi mốt phẩy không hai, hai mươi lăm phẩy không một. "
       "Năm một nghìn chín trăm, Hin bớt đưa nó vào danh sách hai mươi ba bài toán của thế kỷ. Năm hai nghìn, viện Clây treo giải một triệu đô la. "
       "Những gì đã chứng minh được: Hác đi năm một nghìn chín trăm mười bốn chỉ ra có vô hạn không điểm nằm trên đường. "
       "Xen béc chứng minh một tỉ lệ dương nằm trên đường, Lê vin xơn nâng lên ít nhất một phần ba, Côn rây lên hai phần năm, "
       "và gần đây là hơn bốn mươi mốt phần trăm. Nhưng chưa ai chứng minh được tất cả."),
]))

SLIDES.append(S("Vì sao đường 1/2 quan trọng: công thức hiện", P2, [
    st([T("Hàm Chebyshev  " + r"$\psi(x)=\sum_{p^k\leq x}\ln p$" + "   (đếm số nguyên tố có trọng số)", size=27),
        T("Công thức hiện (Riemann – von Mangoldt):", c=A, size=27),
        M(r"$\psi(x)=x-\sum_{\rho}\dfrac{x^{\rho}}{\rho}-\ln(2\pi)-\frac{1}{2}\ln(1-x^{-2})$", size=32, c=Y)],
       "Vì sao vị trí không điểm lại quan trọng đến thế? Xét hàm pờ xi của ích, tổng lô ga rít của pê trên mọi lũy thừa nguyên tố không vượt quá ích. "
       "Đây là cách đếm số nguyên tố có trọng số, tiện hơn pi của ích. Công thức hiện của Ri man và Phôn Man gôn nói rằng: "
       "pờ xi của ích bằng ích, trừ tổng trên mọi không điểm rô của ích mũ rô chia rô, trừ hai số hạng nhỏ."),
    st([FIG(F.explicit, [0.07, 0.07, 0.86, 0.42])],
       "Trên hình, đường bậc thang màu vàng là pờ xi của ích thật. Chỉ dùng ba không điểm, đường màu đỏ còn khá thô. "
       "Dùng một trăm không điểm, đường xanh bám sát từng bậc thang. Chỉ từ các không điểm, ta dựng lại được vị trí của các số nguyên tố!"),
]))

SLIDES.append(S("Giả thuyết Riemann  ⇔  sai số nhỏ nhất", P2, [
    st([T("Mỗi cặp không điểm  " + r"$\rho=\beta\pm i\gamma$" + "  đóng góp một sóng:  " + r"$-2\,\mathrm{Re}\,\dfrac{x^{\rho}}{\rho}\ \sim\ x^{\beta}\cos(\gamma\ln x)$", size=27),
        FIG(F.waves, [0.07, 0.07, 0.86, 0.4])],
       "Mỗi cặp không điểm rô bằng bê ta cộng trừ i gam ma đóng góp một sóng, với biên độ ích mũ bê ta và tần số gam ma. "
       "Trên hình là sóng của ba không điểm đầu tiên. Các không điểm giống như những nốt nhạc, cùng nhau tạo nên bản nhạc của số nguyên tố."),
    st([B("Giả thuyết Riemann  ⇔  sai số nhỏ nhất có thể", [
        r"$|x^{\rho}|=x^{\beta}$" + ".   RH ⇔ mọi  " + r"$\beta=\frac{1}{2}$" + "  ⇔  " + r"$\pi(x)=\mathrm{Li}(x)+O(\sqrt{x}\,\ln x)$" + "  (von Koch 1901)",
    ], c=G, size=26, w=0.88)],
       "Biên độ của mỗi sóng là ích mũ bê ta, với bê ta là phần thực của rô. Nếu mọi bê ta bằng một phần hai, mọi sóng chỉ lớn cỡ căn ích. "
       "Phôn Cốc chứng minh năm một nghìn chín trăm lẻ một: giả thuyết Ri man tương đương với việc sai số giữa pi của ích và Li của ích "
       "không vượt quá cỡ căn ích nhân lô ga rít ích. Nói cách khác: số nguyên tố phân bố đều đặn nhất có thể."),
]))

# ------------------------------------------------------------ PHẦN 3: KIỂM CHỨNG TRÊN ĐƯỜNG 1/2
P3 = "Phần 3 · Kiểm chứng tại đường 1/2"
SLIDES.append(S("Nhìn các không điểm trên dải tới hạn", P3, [
    st([T("Trái:  " + r"$\ln|\zeta|$" + " trên dải tới hạn.    Phải:  đường cong  " + r"$\zeta(\frac{1}{2}+it)$" + "  trong mặt phẳng phức.", size=26),
        FIG(F.abs_heat, [0.06, 0.06, 0.38, 0.38]), FIG(F.zeta_curve, [0.53, 0.06, 0.43, 0.38])],
       "Trước khi đi vào phương pháp, hãy nhìn tận mắt. Hình bên trái tô màu lô ga rít của trị tuyệt đối dê ta trên dải tới hạn, "
       "với tê từ không đến bốn mươi lăm. Các chấm tối là nơi dê ta bằng không: tất cả đều nằm thẳng hàng trên đường nét đứt một phần hai. "
       "Hình bên phải vẽ đường cong dê ta của một phần hai cộng i tê khi tê chạy từ không đến bốn mươi. Mỗi lần đường cong đi qua gốc tọa độ là một không điểm."),
    st([B("Vấn đề", ["Máy tính chỉ tính gần đúng. Làm sao CHỨNG MINH một không điểm nằm ĐÚNG trên  " + r"$\sigma=\frac{1}{2}$" + ",",
                      "chứ không lệch đi  " + r"$10^{-100}$" + "?"], c=R, size=26, w=0.88)],
       "Nhưng có một vấn đề tinh tế: máy tính chỉ tính gần đúng. Làm sao chứng minh một không điểm nằm đúng trên đường một phần hai, "
       "chứ không phải lệch đi mười mũ trừ một trăm? Ý tưởng tuyệt đẹp của Hác đi và Ri man giải quyết việc này."),
]))

SLIDES.append(S("Bước 1: hàm Z(t) của Hardy, một hàm THỰC", P3, [
    st([M(r"$Z(t)=e^{i\theta(t)}\,\zeta\!\left(\frac{1}{2}+it\right)$" + ",     " + r"$\theta(t)=\arg\Gamma\!\left(\frac{1}{4}+\frac{it}{2}\right)-\frac{t}{2}\ln\pi$", size=30),
        T("Từ phương trình hàm:  " + r"$Z(t)\in\mathbb{R}$" + "  và  " + r"$|Z(t)|=|\zeta(\frac{1}{2}+it)|$", c=Y, gap=1.2)],
       "Bước một. Nhân dê ta của một phần hai cộng i tê với một thừa số pha e mũ i thê ta của tê, trong đó thê ta là hàm thê ta Ri man Xi gồn. "
       "Ta được hàm Z của Hác đi. Nhờ phương trình hàm, Z của tê luôn là số thực, và có cùng trị tuyệt đối với dê ta trên đường tới hạn."),
    st([T("Z thực  ⇒  nếu  " + r"$Z(a)<0<Z(b)$" + "  thì có không điểm trên ĐÚNG đường 1/2 trong  " + r"$(a,b)$" + ".", c=G, size=28),
        T("Chỉ cần biết DẤU, sai số nhỏ không làm hỏng kết luận.", size=27),
        FIG(F.hardy_Z, [0.08, 0.05, 0.86, 0.42])],
       "Vì Z là hàm thực và liên tục, nếu Z đổi dấu giữa a và bê thì theo định lý giá trị trung gian, Z phải bằng không ở đâu đó giữa chúng. "
       "Đó là một không điểm nằm đúng trên đường một phần hai, không lệch một chút nào. Ta chỉ cần biết dấu của Z, "
       "nên sai số tính toán nhỏ không làm hỏng kết luận. Trên đồ thị, Z của tê từ không đến năm mươi đổi dấu mười lần: mười không điểm trên đường."),
]))

SLIDES.append(S("Bước 2: tính Z(t) nhanh – công thức Riemann–Siegel", P3, [
    st([M(r"$Z(t)=2\sum_{n\leq N}\dfrac{\cos(\theta(t)-t\ln n)}{\sqrt{n}}+R(t)$" + ",     " + r"$N=\left\lfloor\sqrt{t/2\pi}\right\rfloor$", size=32),
        T(r"$\theta(t)\approx\dfrac{t}{2}\ln\dfrac{t}{2\pi}-\dfrac{t}{2}-\dfrac{\pi}{8}+\dfrac{1}{48t}$" + ",      " + r"$R(t)=O(t^{-1/4})$", size=27, gap=1.3)],
       "Bước hai: tính Z thật nhanh. Công thức Ri man Xi gồn nói rằng Z của tê bằng hai lần tổng, với en từ một đến căn của tê chia hai pi, "
       "của cos của thê ta trừ tê lô ga rít en, chia căn en, cộng một số hạng hiệu chỉnh nhỏ dần. Thê ta có công thức xấp xỉ rất chính xác như trên màn hình."),
    st([T("Chỉ cần  ≈ " + r"$\sqrt{t}$" + "  số hạng thay vì vô hạn.   Ở  " + r"$t=10^{12}$" + ":  khoảng 400 000 số hạng.", size=27),
        T("Riemann đã dùng công thức này (Siegel tìm ra trong bản thảo năm 1932).", size=27, c=A),
        T("Thuật toán Odlyzko – Schönhage: tính hàng loạt giá trị cùng lúc.", size=27)],
       "Điều kỳ diệu là chỉ cần khoảng căn tê số hạng, thay vì vô hạn. Ở độ cao mười mũ mười hai, chỉ cần khoảng bốn trăm nghìn số hạng. "
       "Thú vị là chính Ri man đã dùng công thức này để tính vài không điểm đầu tiên, nhưng không công bố. "
       "Mãi đến năm một nghìn chín trăm ba mươi hai, Xi gồn mới tìm ra nó trong bản thảo của Ri man. "
       "Sau này, thuật toán của Ô đờ lít cô và Sơn ha gơ cho phép tính hàng loạt giá trị cùng lúc, nhanh hơn rất nhiều."),
]))

SLIDES.append(S("Bước 3: đếm TẤT CẢ không điểm trong dải  –  N(T)", P3, [
    st([T("Đổi dấu chỉ cho cận dưới: số không điểm TRÊN đường. Có thể còn không điểm LỆCH đường?", size=27, c=R),
        T("N(T) = số không điểm  " + r"$\rho$" + "  trong dải với  " + r"$0<\gamma\leq T$" + ".  Nguyên lý argument:", size=27),
        M(r"$N(T)=\dfrac{\theta(T)}{\pi}+1+S(T)$" + ",     " + r"$S(T)=\dfrac{1}{\pi}\arg\zeta\!\left(\frac{1}{2}+iT\right)$", size=30)],
       "Bước ba. Đếm số lần đổi dấu chỉ cho ta biết có ít nhất bao nhiêu không điểm nằm trên đường. "
       "Biết đâu vẫn còn những không điểm nằm lệch khỏi đường? Để loại trừ, ta đếm tổng số không điểm trong dải tới hạn, đến độ cao tê hoa. "
       "Gọi số đó là en của tê hoa. Nhờ nguyên lý argument trong giải tích phức, en của tê hoa bằng thê ta của tê hoa chia pi, cộng một, cộng ét của tê hoa, "
       "với ét là một hàm rất nhỏ, đo argument của dê ta."),
    st([T("Riemann – von Mangoldt:   " + r"$N(T)\approx\frac{T}{2\pi}\ln\frac{T}{2\pi}-\frac{T}{2\pi}+\frac{7}{8}$", size=27, c=A),
        FIG(F.count_N, [0.08, 0.05, 0.84, 0.42])],
       "Công thức Ri man Phôn Man gôn cho xấp xỉ: en của tê hoa xấp xỉ tê hoa chia hai pi, nhân lô ga rít của tê hoa chia hai pi, trừ tê hoa chia hai pi, cộng bảy phần tám. "
       "Trên hình, đường bậc thang màu vàng là số không điểm thật, đường nét đứt là công thức xấp xỉ: khớp đến kinh ngạc."),
]))

SLIDES.append(S("Bước 4: so sánh  →  phương pháp Turing", P3, [
    st([B("Quy trình kiểm chứng RH đến độ cao T", [
        "①  Tính Z(t) trên lưới điểm, đếm số lần đổi dấu:  " + r"$N_0(T)$" + "  không điểm TRÊN đường.",
        "②  Xác định CHÍNH XÁC  N(T)  (phương pháp Turing, 1953).",
        "③  Nếu  " + r"$N_0(T)=N(T)$" + "  thì MỌI không điểm có  " + r"$0<\gamma\leq T$" + "  nằm trên đường 1/2.  ∎",
    ], c=Y, size=27)],
       "Bước bốn là so sánh. Quy trình kiểm chứng gồm ba bước. Một: tính Z trên một lưới điểm, đếm số lần đổi dấu, được en không, "
       "số không điểm chắc chắn nằm trên đường. Hai: xác định chính xác tổng số không điểm en của tê hoa. "
       "Ba: nếu hai số bằng nhau, thì không còn chỗ cho không điểm nào lệch đường, và giả thuyết Ri man đúng đến độ cao tê hoa."),
    st([T("Turing: ước lượng  " + r"$\int S(t)\,dt$" + "  để xác nhận N(T) là số nguyên đúng, không cần tính  arg ζ  trực tiếp.", size=26),
        T("Điểm Gram  " + r"$g_n$" + ":  " + r"$\theta(g_n)=n\pi$" + ".   Thường  " + r"$(-1)^nZ(g_n)>0$" + "  (luật Gram) → lưới tìm dấu tự nhiên.", size=26),
        T("Khi luật Gram sai (lần đầu tại n = 126): chia nhỏ lưới tìm thêm đổi dấu.", size=26, c=A)],
       "Tiu rinh, cũng là cha đẻ của máy tính, năm một nghìn chín trăm năm mươi ba đã tìm ra cách xác định chính xác en của tê hoa "
       "bằng cách ước lượng tích phân của hàm ét, thay vì tính trực tiếp argument của dê ta. "
       "Để chọn lưới điểm, người ta dùng các điểm Gram, nơi thê ta bằng en pi. Thường thì Z đổi dấu luân phiên tại các điểm Gram, gọi là luật Gram. "
       "Khi luật này sai, lần đầu tiên tại en bằng một trăm hai mươi sáu, ta chia nhỏ lưới để tìm thêm các lần đổi dấu bị thiếu."),
]))

SLIDES.append(S("Lịch sử kiểm chứng bằng máy tính", P3, [
    st([FIG(F.history, [0.22, 0.08, 0.7, 0.5])],
       "Đây là lịch sử kiểm chứng. Ri man tự tính ba không điểm. Gram năm một nghìn chín trăm lẻ ba: mười lăm. Tít mát: hơn một nghìn. "
       "Tiu rinh trên máy tính Manchester: một nghìn một trăm lẻ bốn. Đến năm hai nghìn lẻ bốn, Gua đông kiểm tra mười nghìn tỷ không điểm đầu tiên. "
       "Tất cả đều nằm trên đường một phần hai."),
    st([T("Platt & Trudgian (2021): RH đúng chặt chẽ cho mọi  " + r"$|\gamma|\leq3\cdot10^{12}$" + ".", c=G, size=27, x=0.1),
        T("Odlyzko: kiểm tra quanh không điểm thứ  " + r"$10^{20}$" + "–" + r"$10^{23}$" + ";", size=25, x=0.1),
        T("khoảng cách giữa các không điểm khớp với ma trận ngẫu nhiên (GUE).", size=25, x=0.1)],
       "Năm hai nghìn hai mươi mốt, Plát và Trát gian chứng minh một cách chặt chẽ rằng giả thuyết Ri man đúng cho mọi không điểm có độ cao đến ba nhân mười mũ mười hai. "
       "Ô đờ lít cô còn kiểm tra các không điểm ở rất cao, quanh không điểm thứ mười mũ hai mươi, và phát hiện khoảng cách giữa chúng "
       "tuân theo cùng phân phối với trị riêng của ma trận ngẫu nhiên trong vật lý lượng tử. Nhưng nhớ rằng: kiểm chứng hàng nghìn tỷ trường hợp vẫn không phải là chứng minh."),
]))

# ------------------------------------------------------------ PHẦN 4: BÀI TẬP
BT = "Phần 4 · Bài tập"
SLIDES.append(S("Bài tập 1", BT, [
    st([B("Đề bài", ["Chứng minh  " + r"$\zeta(s)\neq0$" + "  với mọi  " + r"$\mathrm{Re}\,s>1$" + "."], c=R), SP()],
       "Bài tập một. Chứng minh hàm dê ta không có không điểm nào trong nửa mặt phẳng phần thực lớn hơn một. Hãy tạm dừng để thử trước nhé."),
    st([T("Lời giải.  Với  " + r"$\sigma>1$" + ",  dùng tích Euler:", c=A),
        M(r"$\left|\dfrac{1}{\zeta(s)}\right|=\prod_p\left|1-p^{-s}\right|\leq\prod_p\left(1+p^{-\sigma}\right)\leq\sum_{n\geq1}n^{-\sigma}=\zeta(\sigma)$", size=30),
        T("(khai triển  " + r"$\prod_p(1+p^{-\sigma})$" + "  chỉ ra các  " + r"$n$" + "  không chính phương, nên  " + r"$\leq\zeta(\sigma)$" + ")", size=25, gap=1.3)],
       "Lời giải. Với xích ma lớn hơn một, ta dùng tích Ơ le. Nghịch đảo của dê ta bằng tích của một trừ pê mũ trừ ét. "
       "Mỗi thừa số có trị tuyệt đối không quá một cộng pê mũ trừ xích ma. Khi khai triển tích của một cộng pê mũ trừ xích ma, "
       "ta được tổng của en mũ trừ xích ma trên các số en không có ước chính phương, nên nó không vượt quá dê ta của xích ma."),
    st([T("⇒  " + r"$|\zeta(s)|\geq\dfrac{1}{\zeta(\sigma)}>0$" + ".   ∎", c=G, size=32)],
       "Vậy trị tuyệt đối của dê ta của ét lớn hơn hoặc bằng một chia dê ta của xích ma, một số dương hữu hạn. "
       "Do đó dê ta không bằng không. Chính vì vậy mà các không điểm thú vị phải nằm ở vùng xích ma nhỏ hơn hoặc bằng một."),
]))

SLIDES.append(S("Bài tập 2", BT, [
    st([B("Đề bài", ["Dùng phương trình hàm, tính  " + r"$\zeta(-1)$" + "  và chứng minh  " + r"$\zeta(-2n)=0$" + "  với  " + r"$n\geq1$" + "."], c=R), SP()],
       "Bài tập hai. Dùng phương trình hàm để tính dê ta của trừ một, và chứng minh dê ta của trừ hai en bằng không với mọi en lớn hơn hoặc bằng một."),
    st([T("Thay  " + r"$s=-1$" + ":", c=A),
        M(r"$\zeta(-1)=2^{-1}\pi^{-2}\sin\!\left(-\frac{\pi}{2}\right)\Gamma(2)\,\zeta(2)=\frac{1}{2}\cdot\frac{1}{\pi^2}\cdot(-1)\cdot1\cdot\frac{\pi^2}{6}=-\frac{1}{12}$", size=29),
        T("(Nguồn gốc câu nói đùa  “1 + 2 + 3 + ⋯ = −1/12”: chuỗi đó phân kỳ,", size=24),
        T(" chỉ hàm zeta đã thác triển mới có giá trị −1/12 tại s = −1.)", size=24, gap=1.3)],
       "Thay ét bằng trừ một vào phương trình hàm: hai mũ trừ một, nhân pi mũ trừ hai, nhân sin của trừ pi chia hai, bằng trừ một, "
       "nhân Gam ma của hai bằng một, nhân dê ta của hai bằng pi bình chia sáu. Kết quả là trừ một phần mười hai. "
       "Đây chính là nguồn gốc của câu nói nổi tiếng một cộng hai cộng ba cộng mãi mãi bằng trừ một phần mười hai. "
       "Thực ra chuỗi đó phân kỳ, chỉ có hàm dê ta đã thác triển mới nhận giá trị trừ một phần mười hai tại trừ một."),
    st([T("Thay  " + r"$s=-2n$" + ":   " + r"$\sin(-n\pi)=0$" + ",  còn  " + r"$\Gamma(1+2n)=(2n)!$" + "  và  " + r"$\zeta(1+2n)$" + "  hữu hạn", size=27),
        T("⇒  " + r"$\zeta(-2n)=0$" + ":  đây chính là các không điểm tầm thường.  ∎", c=G, size=30)],
       "Với ét bằng trừ hai en, sin của trừ en pi bằng không, trong khi Gam ma của một cộng hai en bằng hai en giai thừa và dê ta của một cộng hai en đều hữu hạn. "
       "Vậy dê ta của trừ hai en bằng không: đây chính là các không điểm tầm thường."),
]))

SLIDES.append(S("Bài tập 3", BT, [
    st([B("Đề bài", ["Cho  " + r"$\zeta(\rho)=0$" + ",  " + r"$0<\mathrm{Re}\,\rho<1$" + ".  Chứng minh  " + r"$\bar\rho,\ 1-\rho,\ 1-\bar\rho$" + "  cũng là không điểm.",
                     "Suy ra: nếu RH sai, các không điểm lệch đường xuất hiện theo CẶP đối xứng."], c=R, size=27), SP()],
       "Bài tập ba. Cho rô là một không điểm trong dải tới hạn. Chứng minh liên hợp của rô, một trừ rô, và một trừ liên hợp của rô cũng là không điểm."),
    st([T("•  Hệ số chuỗi là số thực  ⇒  " + r"$\zeta(\bar s)=\overline{\zeta(s)}$" + "  ⇒  " + r"$\zeta(\bar\rho)=\overline{0}=0$" + ".", size=27),
        T("•  " + r"$\xi(\rho)=\frac{1}{2}\rho(\rho-1)\pi^{-\rho/2}\Gamma(\rho/2)\zeta(\rho)=0$" + "  ⇒  " + r"$\xi(1-\rho)=\xi(\rho)=0$" + ".", size=27),
        T("   Trong dải,  " + r"$\frac{1}{2}s(s-1)\pi^{-s/2}\Gamma(s/2)\neq0$" + "  ⇒  " + r"$\zeta(1-\rho)=0$" + ".  Tương tự cho  " + r"$1-\bar\rho$" + ".", size=27),
        T("Nếu  " + r"$\mathrm{Re}\,\rho=\beta\neq\frac{1}{2}$" + "  thì  " + r"$\mathrm{Re}(1-\bar\rho)=1-\beta\neq\beta$" + ": một cặp đối xứng qua đường 1/2.  ∎", size=26, c=G)],
       "Lời giải. Chuỗi dê ta có hệ số thực, nên dê ta của liên hợp ét bằng liên hợp của dê ta ét; do đó liên hợp của rô là không điểm. "
       "Tiếp theo, xi của rô bằng không, nên theo phương trình hàm, xi của một trừ rô cũng bằng không. "
       "Trong dải tới hạn, thừa số đứng trước dê ta trong xi khác không, vì Gam ma không có không điểm, nên dê ta của một trừ rô bằng không. "
       "Tương tự với một trừ liên hợp rô. Nếu phần thực bê ta khác một phần hai, thì một trừ liên hợp rô có phần thực một trừ bê ta, khác bê ta: "
       "ta có một cặp không điểm đối xứng qua đường tới hạn. Đó là lý do một không điểm trên đường thì có thể đứng một mình, còn không điểm lệch đường luôn đi thành cặp."),
]))

SLIDES.append(S("Bài tập 4", BT, [
    st([B("Đề bài", ["Dùng số hạng chính của công thức Riemann–Siegel,",
                     "chứng tỏ có một không điểm trên đường 1/2",
                     "với  " + r"$14<t<15$" + "."], c=R, size=26, w=0.6),
        FIG(F.hardy_Z_zoom, [0.72, 0.1, 0.25, 0.5])],
       "Bài tập bốn, thử nghiệm thật trên đường một phần hai. Dùng số hạng chính của công thức Ri man Xi gồn, chứng tỏ có một không điểm trên đường với tê giữa mười bốn và mười lăm."),
    st([T(r"$N=\lfloor\sqrt{14/2\pi}\rfloor=\lfloor1.49\rfloor=1$" + "  ⇒  " + r"$Z(t)\approx2\cos\theta(t)$", size=25),
        T(r"$\theta(14)\approx7\ln\frac{14}{2\pi}-7-\frac{\pi}{8}+\frac{1}{672}\approx-1.783$", size=26),
        T("  ⇒  " + r"$Z(14)\approx2\cos(-1.783)\approx-0.42<0$", size=26, c=R),
        T(r"$\theta(15)\approx-1.365$" + "  ⇒  " + r"$Z(15)\approx+0.41>0$", size=26, c=G, gap=1.2)],
       "Lời giải. Với tê bằng mười bốn, en bằng phần nguyên của căn mười bốn chia hai pi, bằng một. Vậy Z của tê xấp xỉ hai cos thê ta. "
       "Tính thê ta của mười bốn: bảy nhân lô ga rít của mười bốn chia hai pi, trừ bảy, trừ pi chia tám, cộng một phần sáu trăm bảy mươi hai, "
       "được khoảng trừ một phẩy bảy tám ba. Vậy Z của mười bốn xấp xỉ hai cos của trừ một phẩy bảy tám ba, khoảng trừ không phẩy bốn hai, âm. "
       "Tương tự, thê ta của mười lăm khoảng trừ một phẩy ba sáu năm, và Z của mười lăm khoảng dương không phẩy bốn mốt."),
    st([T("Đổi dấu  ⇒  có không điểm  " + r"$\frac{1}{2}+i\gamma$" + ",  " + r"$14<\gamma<15$" + "  " + r"$(\gamma_1=14.1347\ldots)$", size=25, c=Y),
        T("Giá trị đúng: Z(14) = −0.106, Z(15) = +0.720.", size=24),
        T("Xấp xỉ thô nhưng ĐÚNG DẤU là đủ.", size=24)],
       "Z đổi dấu từ âm sang dương, nên có một không điểm trên đường một phần hai với gam ma giữa mười bốn và mười lăm. "
       "Đó chính là không điểm đầu tiên, mười bốn phẩy một ba bốn bảy. Giá trị chính xác là trừ không phẩy một không sáu và dương không phẩy bảy hai. "
       "Xấp xỉ của ta khá thô, nhưng đúng dấu, và với một cận sai số chặt chẽ cho số hạng hiệu chỉnh, như thế là đủ để chứng minh."),
]))

SLIDES.append(S("Bài tập 5", BT, [
    st([B("Đề bài", ["Chứng minh 29 không điểm đầu tiên (với  " + r"$0<\gamma<100$" + ") đều nằm trên đường 1/2."], c=R, size=27), SP()],
       "Bài tập năm: làm trọn vẹn quy trình kiểm chứng. Chứng minh rằng tất cả các không điểm với gam ma giữa không và một trăm đều nằm trên đường một phần hai."),
    st([T("①  Đếm tổng:  " + r"$\frac{100}{2\pi}\ln\frac{100}{2\pi}-\frac{100}{2\pi}+\frac{7}{8}\approx15.915\cdot2.767-15.915+0.875\approx29.00$", size=26),
        T("     Chính xác hơn:  " + r"$\theta(100)/\pi+1=29.002$" + ",  và  " + r"$|S(100)|<\frac{1}{2}$" + " (Turing)  ⇒  " + r"$N(100)=29$" + ".", size=26, c=A),
        T("②  Tính Z(t) trên lưới bước 0.01 từ 1 đến 100:  đếm được 29 lần đổi dấu.", size=26),
        T("③  " + r"$N_0(100)=29=N(100)$" + "  ⇒  cả 29 không điểm đều nằm trên đường 1/2.  ∎", size=28, c=G)],
       "Lời giải. Bước một: đếm tổng số không điểm. Công thức xấp xỉ cho một trăm chia hai pi bằng mười lăm phẩy chín một năm, nhân lô ga rít của nó bằng hai phẩy bảy sáu bảy, "
       "trừ mười lăm phẩy chín một năm, cộng không phẩy tám bảy lăm, được khoảng hai mươi chín. Chính xác hơn, thê ta của một trăm chia pi cộng một bằng hai mươi chín phẩy không không hai, "
       "và phương pháp Tiu rinh cho phép khẳng định ét của một trăm đủ nhỏ, nên en của một trăm bằng đúng hai mươi chín. "
       "Bước hai: tính Z trên lưới bước không phẩy không một, đếm được hai mươi chín lần đổi dấu. "
       "Bước ba: hai số bằng nhau, nên cả hai mươi chín không điểm đều nằm trên đường một phần hai. "
       "Đây chính là cách các nhà toán học đã kiểm tra hàng nghìn tỷ không điểm, chỉ là với tê hoa lớn hơn rất nhiều."),
]))

# ------------------------------------------------------------ TỔNG KẾT
SLIDES.append(S("Tổng kết", "Tổng kết", [
    st([T("1.  " + r"$\zeta(s)=\sum n^{-s}=\prod_p(1-p^{-s})^{-1}$" + ":  cầu nối với số nguyên tố.", c=A),
        T("2.  Phương trình hàm  " + r"$\xi(s)=\xi(1-s)$" + ":  đối xứng qua đường tới hạn  " + r"$\sigma=\frac{1}{2}$" + "."),
        T("3.  Không điểm không tầm thường ở trong dải  " + r"$0<\sigma<1$" + ".  RH: tất cả ở trên  " + r"$\sigma=\frac{1}{2}$" + ".", c=Y, size=28),
        T("4.  Công thức hiện: không điểm là “nốt nhạc” của số nguyên tố;  RH ⇔ sai số  " + r"$O(\sqrt{x}\ln x)$" + ".", size=27),
        T("5.  Kiểm chứng: dấu của Z(t) (Riemann–Siegel) + đếm N(T) (Turing).", c=G),
        T("6.  Đã kiểm hơn  " + r"$10^{13}$" + "  không điểm; vẫn chưa có chứng minh.", c=R)],
       "Tóm lại. Một: hàm dê ta vừa là một tổng trên mọi số tự nhiên, vừa là một tích trên mọi số nguyên tố. "
       "Hai: phương trình hàm làm cho hàm dê ta đối xứng qua đường tới hạn một phần hai. "
       "Ba: các không điểm không tầm thường nằm trong dải tới hạn, và giả thuyết Ri man nói rằng tất cả nằm trên đường một phần hai. "
       "Bốn: qua công thức hiện, mỗi không điểm là một nốt nhạc của số nguyên tố, và giả thuyết Ri man tương đương với sai số nhỏ nhất có thể. "
       "Năm: để kiểm chứng, ta xét dấu của hàm Z bằng công thức Ri man Xi gồn, và đếm chính xác số không điểm bằng phương pháp Tiu rinh. "
       "Sáu: hơn mười nghìn tỷ không điểm đã được kiểm tra, nhưng bài toán vẫn chờ một chứng minh. Biết đâu người giải được nó lại là một trong các bạn. "
       "Cảm ơn các bạn đã theo dõi!"),
]))

SLIDES.append(S("Cảm ơn các bạn!", "", [
    st([], "Hẹn gặp lại các bạn trong video tiếp theo."),
], kind="end", subtitle="Chúc các bạn học tốt — và biết đâu, một ngày chứng minh được Giả thuyết Riemann"))
