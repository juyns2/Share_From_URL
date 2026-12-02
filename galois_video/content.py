"""Nội dung video: mỗi slide gồm tiêu đề + các bước (hiện dần), mỗi bước có lời thoại."""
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


def S(title, part, steps, kind="normal"):
    return dict(title=title, part=part, steps=steps, kind=kind)


def st(add, say):
    return dict(add=add if isinstance(add, list) else [add], say=say)


SLIDES = []

# ------------------------------------------------------------ MỞ ĐẦU
SLIDES.append(S("LÝ THUYẾT GALOIS", "", [
    st([], "Xin chào các bạn. Trong video này, chúng ta sẽ cùng nhau học lý thuyết Ga loa, "
           "một trong những lý thuyết đẹp nhất của đại số. Video gồm ba phần: giải thích các khái niệm, "
           "làm các ví dụ cụ thể, và cuối cùng là giải chi tiết năm bài tập. "
           "Bạn có thể tạm dừng video bất cứ lúc nào để tự suy nghĩ trước khi xem lời giải."),
], kind="title"))

SLIDES.append(S("Vì sao cần lý thuyết Galois?", "Mở đầu", [
    st([T("Bậc 2:  " + r"$ax^2+bx+c=0\ \Rightarrow\ x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$", gap=1.5)],
       "Chúng ta đều biết phương trình bậc hai có công thức nghiệm, chỉ dùng cộng trừ nhân chia và căn bậc hai."),
    st([T("Bậc 3, bậc 4: cũng có công thức bằng căn thức (Cardano, Ferrari, thế kỷ 16)")],
       "Với bậc ba và bậc bốn, vào thế kỷ mười sáu, các nhà toán học Ý như Các đa nô và Phe ra ri "
       "cũng đã tìm được công thức nghiệm bằng căn thức, tuy rất phức tạp."),
    st([T("Bậc 5: gần 300 năm không ai tìm ra công thức.  Tại sao?", c=R, gap=1.4)],
       "Nhưng với bậc năm, suốt gần ba trăm năm không ai tìm ra công thức. Tại sao vậy?"),
    st([B("Ý tưởng của Galois (1830)", [
        "Gắn mỗi đa thức với một NHÓM: các cách hoán vị nghiệm",
        "mà vẫn bảo toàn mọi quan hệ đại số giữa các nghiệm.",
        "Cấu trúc của nhóm  " + r"$\Rightarrow$" + "  phương trình có giải được bằng căn hay không.",
    ], c=Y)],
       "Năm một nghìn tám trăm ba mươi, chàng trai trẻ É va rít Ga loa đưa ra một ý tưởng thiên tài: "
       "gắn với mỗi đa thức một nhóm, gồm các cách hoán vị các nghiệm mà vẫn bảo toàn mọi quan hệ đại số giữa chúng. "
       "Ông chứng minh rằng phương trình giải được bằng căn khi và chỉ khi nhóm này có một tính chất đặc biệt, gọi là tính giải được. "
       "Ý tưởng chuyển một bài toán về phương trình thành một bài toán về đối xứng chính là trái tim của lý thuyết Ga loa."),
]))

SLIDES.append(S("Lộ trình bài học", "Mở đầu", [
    st([T("1.  Mở rộng trường, bậc, định lý tháp", c=A),
        T("2.  Đa thức tối tiểu"),
        T("3.  Trường phân rã và mở rộng Galois"),
        T("4.  Nhóm Galois"),
        T("5.  Định lý cơ bản của lý thuyết Galois", c=Y),
        T("6.  Ví dụ:  " + r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$" + ",  " + r"$x^3-2$" + ",  đa thức chia đường tròn,  trường hữu hạn"),
        T("7.  Giải được bằng căn và phương trình bậc 5"),
        T("8.  Năm bài tập có lời giải chi tiết", c=G)],
       "Đây là lộ trình của chúng ta. Đầu tiên là các khái niệm nền tảng: mở rộng trường, bậc, đa thức tối tiểu, "
       "trường phân rã. Sau đó ta định nghĩa nhóm Ga loa và phát biểu định lý cơ bản. Tiếp theo là bốn ví dụ quan trọng, "
       "ứng dụng vào phương trình bậc năm, và cuối cùng là phần bài tập."),
]))

# ------------------------------------------------------------ PHẦN 1: NỀN TẢNG
SLIDES.append(S("Trường và mở rộng trường", "Phần 1 · Nền tảng", [
    st([B("Định nghĩa", [
        "Trường: tập hợp có  +,  −,  ×,  ÷ (chia cho phần tử ≠ 0)  với các luật quen thuộc.",
        "Ví dụ:  " + r"$\mathbb{Q},\ \mathbb{R},\ \mathbb{C},\ \mathbb{F}_p=\mathbb{Z}/p\mathbb{Z}$" + "  (p nguyên tố).",
    ]), SP()],
       "Trước hết, nhắc lại: một trường là một tập hợp trong đó ta có thể cộng, trừ, nhân, và chia cho phần tử khác không, "
       "với các quy tắc quen thuộc. Ví dụ: trường số hữu tỉ quy, trường số thực, trường số phức, "
       "và trường hữu hạn ép p, gồm các số dư khi chia cho một số nguyên tố p."),
    st([T("Mở rộng trường  " + r"$L/K$" + ":   " + r"$K\subset L$" + ",  cả hai đều là trường."),
        T(r"$L$" + " là không gian vectơ trên " + r"$K$" + ".   Bậc:  " + r"$[L:K]=\dim_K L$", gap=1.3)],
       "Nếu K là một trường con của L, ta nói L trên K là một mở rộng trường. "
       "Khi đó L là một không gian véc tơ trên K, và số chiều của nó được gọi là bậc của mở rộng, "
       "ký hiệu là L hai chấm K, đặt trong ngoặc vuông."),
    st([M(r"$\mathbb{Q}(\sqrt{2})=\{a+b\sqrt{2}\ :\ a,b\in\mathbb{Q}\}$"),
        T("Cơ sở  " + r"$\{1,\sqrt{2}\}$" + "   " + r"$\Rightarrow\ [\mathbb{Q}(\sqrt{2}):\mathbb{Q}]=2$", c=Y),
        T("Đóng với phép chia:  " + r"$\dfrac{1}{a+b\sqrt{2}}=\dfrac{a-b\sqrt{2}}{a^2-2b^2}$", size=26, gap=1.0)],
       "Ví dụ: quy căn hai là tập các số có dạng a cộng b căn hai, với a và b hữu tỉ. "
       "Nó có cơ sở gồm một và căn hai, nên bậc của nó trên quy bằng hai. "
       "Chú ý tập này đóng với phép chia, nhờ phép nhân liên hợp như trên màn hình."),
    st([T("Tương tự:  " + r"$[\mathbb{C}:\mathbb{R}]=2$" + "  (cơ sở " + r"$\{1,i\}$" + "),   " + r"$[\mathbb{R}:\mathbb{Q}]=\infty$")],
       "Tương tự, trường số phức có bậc hai trên trường số thực, với cơ sở một và i. "
       "Còn trường số thực có bậc vô hạn trên trường số hữu tỉ."),
]))

SLIDES.append(S("Định lý tháp", "Phần 1 · Nền tảng", [
    st([B("Định lý tháp", [r"$K\subset M\subset L\ \ \Longrightarrow\ \ [L:K]=[L:M]\cdot[M:K]$"], c=Y, size=32, w=0.52),
        FIG(F.tower, [0.64, 0.12, 0.32, 0.68])],
       "Công cụ tính toán quan trọng nhất là định lý tháp: nếu K nằm trong M, và M nằm trong L, "
       "thì bậc của L trên K bằng tích của bậc L trên M và bậc M trên K."),
    st([SP(0.04), T("Ví dụ: tính  " + r"$[\mathbb{Q}(\sqrt{2},\sqrt{3}):\mathbb{Q}]$", c=A),
        T("Giả sử  " + r"$\sqrt{3}=a+b\sqrt{2}$" + ",  " + r"$a,b\in\mathbb{Q}$"),
        T(r"$\Rightarrow\ 3=a^2+2b^2+2ab\sqrt{2}\ \Rightarrow\ ab=0$"),
        T(r"$b=0$" + ": " + r"$\sqrt{3}\in\mathbb{Q}$" + "  vô lý;    " + r"$a=0$" + ": " + r"$\sqrt{3/2}\in\mathbb{Q}$" + "  vô lý.", size=26)],
       "Ví dụ, ta tính bậc của quy căn hai căn ba trên quy. Trước hết, ta chứng minh căn ba không thuộc quy căn hai. "
       "Giả sử căn ba bằng a cộng b căn hai. Bình phương lên, ta được ba bằng a bình cộng hai b bình, cộng hai a b căn hai. "
       "Vì căn hai vô tỉ nên a nhân b phải bằng không. Nếu b bằng không thì căn ba hữu tỉ, vô lý. "
       "Nếu a bằng không thì căn của ba phần hai hữu tỉ, cũng vô lý."),
    st([T(r"$\Rightarrow\ \sqrt{3}\notin\mathbb{Q}(\sqrt{2})$" + ",  nên  " + r"$[\mathbb{Q}(\sqrt{2},\sqrt{3}):\mathbb{Q}(\sqrt{2})]=2$", c=Y),
        T(r"$\Rightarrow\ [\mathbb{Q}(\sqrt{2},\sqrt{3}):\mathbb{Q}]=2\cdot 2=4$", c=G, size=32)],
       "Vậy căn ba không thuộc quy căn hai, nên khi thêm căn ba vào, bậc tăng lên đúng hai. "
       "Theo định lý tháp, bậc của quy căn hai căn ba trên quy bằng hai nhân hai, bằng bốn."),
]))

SLIDES.append(S("Đa thức tối tiểu", "Phần 1 · Nền tảng", [
    st([B("Định nghĩa", [
        r"$\alpha$" + " là đại số trên " + r"$K$" + " nếu " + r"$\alpha$" + " là nghiệm của một đa thức khác 0, hệ số trong " + r"$K$" + ".",
        "Đa thức tối tiểu " + r"$m_\alpha(x)$" + ": đa thức monic, bất khả quy trên " + r"$K$" + ", nhận " + r"$\alpha$" + " làm nghiệm.",
    ]), SP()],
       "Một số an pha được gọi là đại số trên K nếu nó là nghiệm của một đa thức khác không với hệ số trong K. "
       "Đa thức tối tiểu của an pha là đa thức có hệ số cao nhất bằng một, bất khả quy trên K, và nhận an pha làm nghiệm. "
       "Nó là duy nhất, và là đa thức có bậc nhỏ nhất nhận an pha làm nghiệm."),
    st([B("Định lý", [r"$[K(\alpha):K]=\deg m_\alpha$" + ",   cơ sở:  " + r"$1,\alpha,\alpha^2,\ldots,\alpha^{n-1}$"], c=Y), SP()],
       "Định lý quan trọng: bậc của mở rộng K an pha trên K bằng bậc của đa thức tối tiểu. "
       "Hơn nữa, các lũy thừa một, an pha, an pha bình, cho đến an pha mũ n trừ một, tạo thành một cơ sở."),
    st([T("Tiêu chuẩn Eisenstein: nếu số nguyên tố " + r"$p$" + " chia hết mọi hệ số (trừ hệ số cao nhất)", size=27),
        T("và " + r"$p^2$" + " không chia hết hệ số tự do, thì đa thức bất khả quy trên " + r"$\mathbb{Q}$" + ".", size=27, gap=1.3)],
       "Để kiểm tra bất khả quy, ta hay dùng tiêu chuẩn Ai xen xtai: nếu có một số nguyên tố p chia hết mọi hệ số trừ hệ số cao nhất, "
       "và p bình phương không chia hết hệ số tự do, thì đa thức bất khả quy trên quy."),
    st([T("Ví dụ:  " + r"$x^3-2$" + "  bất khả quy (Eisenstein, " + r"$p=2$" + ")   " +
          r"$\Rightarrow\ [\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]=3$", c=A)],
       "Ví dụ: ích mũ ba trừ hai bất khả quy theo Ai xen xtai với p bằng hai. "
       "Nó là đa thức tối tiểu của căn bậc ba của hai, nên quy của căn bậc ba của hai có bậc ba trên quy."),
]))

SLIDES.append(S("Trường phân rã và mở rộng Galois", "Phần 1 · Nền tảng", [
    st([B("Trường phân rã của f trên K", ["Trường nhỏ nhất chứa " + r"$K$" + " và TẤT CẢ các nghiệm của " + r"$f$" + "."]), SP()],
       "Cho một đa thức ép với hệ số trong K. Trường phân rã của ép là trường nhỏ nhất chứa K và chứa tất cả các nghiệm của ép."),
    st([T(r"$x^2-2$" + ":  trường phân rã là " + r"$\mathbb{Q}(\sqrt{2})$" + "  (chứa cả " + r"$\pm\sqrt{2}$" + ")", c=G),
        T(r"$x^3-2$" + ":  " + r"$\mathbb{Q}(\sqrt[3]{2})$" + "  KHÔNG phải trường phân rã: thiếu 2 nghiệm phức!", c=R, gap=1.4)],
       "Ví dụ: trường phân rã của ích bình trừ hai là quy căn hai, vì nó chứa cả căn hai và trừ căn hai. "
       "Nhưng quy căn bậc ba của hai không phải là trường phân rã của ích mũ ba trừ hai, "
       "vì nó nằm trong tập số thực, nên thiếu hai nghiệm phức của đa thức này."),
    st([B("Mở rộng Galois", [
        r"$L/K$" + " là Galois  " + r"$\Longleftrightarrow$" + "  " + r"$L$" + " là trường phân rã của một đa thức tách được",
        "(tách được = không có nghiệm bội).   Tương đương:  chuẩn tắc + tách được.",
    ], c=Y)],
       "Mở rộng L trên K được gọi là mở rộng Ga loa nếu L là trường phân rã của một đa thức tách được, "
       "tức là đa thức không có nghiệm bội. Một cách phát biểu tương đương: mở rộng là chuẩn tắc và tách được. "
       "Chuẩn tắc nghĩa là: hễ một đa thức bất khả quy có một nghiệm trong L, thì nó có đủ mọi nghiệm trong L."),
    st([T("Trên " + r"$\mathbb{Q}$" + " và trên trường hữu hạn: mọi đa thức bất khả quy đều tách được.", size=27, c=A)],
       "Lưu ý: trên trường số hữu tỉ và trên trường hữu hạn, mọi đa thức bất khả quy đều tự động tách được, "
       "nên trong video này ta chỉ cần quan tâm đến điều kiện chuẩn tắc."),
]))

# ------------------------------------------------------------ PHẦN 2: NHÓM GALOIS
SLIDES.append(S("Nhóm Galois", "Phần 2 · Nhóm Galois", [
    st([B("Định nghĩa", [
        r"$\mathrm{Gal}(L/K)=\{\ \sigma:L\to L$" + "  tự đẳng cấu trường  :  " + r"$\sigma(a)=a\ \ \forall a\in K\ \}$",
        "Phép toán nhóm: hợp thành ánh xạ  " + r"$\sigma\circ\tau$" + ".",
    ], c=Y), SP()],
       "Bây giờ đến khái niệm trung tâm. Nhóm Ga loa của L trên K là tập tất cả các tự đẳng cấu trường của L, "
       "tức là các song ánh bảo toàn phép cộng và phép nhân, mà giữ cố định mọi phần tử của K. "
       "Phép toán nhóm là phép hợp thành ánh xạ."),
    st([T("Quan sát then chốt:  nếu  " + r"$f\in K[x]$" + "  và  " + r"$f(\alpha)=0$" + "  thì", c=A),
        M(r"$f(\sigma(\alpha))=\sigma(f(\alpha))=\sigma(0)=0$"),
        T(r"$\Rightarrow$" + "  " + r"$\sigma$" + " biến nghiệm của " + r"$f$" + " thành nghiệm của " + r"$f$" + ":  " + r"$\sigma$" + " HOÁN VỊ các nghiệm!", c=Y, gap=1.3)],
       "Quan sát then chốt: nếu ép có hệ số trong K và an pha là nghiệm của ép, thì ép của xích ma an pha bằng xích ma của ép an pha, "
       "vì xích ma bảo toàn phép cộng, phép nhân, và giữ nguyên các hệ số. Mà ép an pha bằng không, nên ép xích ma an pha cũng bằng không. "
       "Nói cách khác, mỗi phần tử của nhóm Ga loa biến nghiệm thành nghiệm, tức là hoán vị các nghiệm của ép."),
    st([T("•  " + r"$\sigma$" + " được xác định hoàn toàn bởi ảnh của các phần tử sinh.", size=28),
        T("•  Nếu " + r"$L/K$" + " Galois:   " + r"$|\mathrm{Gal}(L/K)|=[L:K]$" + "   (nói chung " + r"$\leq$" + ").", size=28, c=G),
        T("•  Nếu f bậc n:   " + r"$\mathrm{Gal}(f)\hookrightarrow S_n$" + "  (nhóm con của nhóm hoán vị).", size=28)],
       "Ba sự kiện cần nhớ. Một: xích ma được xác định hoàn toàn bởi ảnh của các phần tử sinh của trường. "
       "Hai: nếu L trên K là mở rộng Ga loa thì số phần tử của nhóm Ga loa đúng bằng bậc của mở rộng; nói chung thì nhỏ hơn hoặc bằng. "
       "Ba: nếu ép có bậc n, thì nhóm Ga loa của ép là một nhóm con của nhóm đối xứng ét n."),
]))

SLIDES.append(S("Ví dụ 1:  " + r"$\mathbb{Q}(\sqrt{2})/\mathbb{Q}$" + "  và  " + r"$\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$", "Phần 2 · Nhóm Galois", [
    st([T(r"$\sigma(\sqrt{2})$" + " phải là nghiệm của " + r"$x^2-2$" + ":   " + r"$\sigma(\sqrt{2})=\pm\sqrt{2}$", x=0.06),
        T(r"$e:\ a+b\sqrt{2}\mapsto a+b\sqrt{2}$", c=A),
        T(r"$\sigma:\ a+b\sqrt{2}\mapsto a-b\sqrt{2}$" + "   (liên hợp)", c=A),
        FIG(F.sqrt2_swap, [0.6, 0.55, 0.36, 0.3])],
       "Ví dụ đầu tiên: quy căn hai trên quy. Mỗi phần tử xích ma của nhóm Ga loa phải biến căn hai thành một nghiệm của ích bình trừ hai, "
       "tức là căn hai hoặc trừ căn hai. Vậy chỉ có hai khả năng: ánh xạ đồng nhất, và phép liên hợp biến a cộng b căn hai thành a trừ b căn hai."),
    st([T(r"$\mathrm{Gal}(\mathbb{Q}(\sqrt{2})/\mathbb{Q})=\{e,\sigma\}\cong\mathbb{Z}/2\mathbb{Z}$" + ",   " + r"$|G|=2=[L:\mathbb{Q}]$" + "  ✓", c=G, gap=1.6)],
       "Do đó nhóm Ga loa có hai phần tử, đẳng cấu với nhóm cyclic cấp hai. Đúng bằng bậc của mở rộng, như định lý đã nói."),
    st([T("Đối chiếu:  " + r"$\mathbb{Q}(\sqrt[3]{2})\subset\mathbb{R}$" + ",  nhưng " + r"$x^3-2$" + " chỉ có 1 nghiệm thực.", c=R),
        T(r"$\Rightarrow\ \sigma(\sqrt[3]{2})=\sqrt[3]{2}$" + ",  nên  " + r"$\mathrm{Gal}(\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q})=\{e\}$"),
        T(r"$|G|=1<3=[\mathbb{Q}(\sqrt[3]{2}):\mathbb{Q}]$" + ":   mở rộng KHÔNG Galois.", c=R)],
       "Để đối chiếu, xét quy căn bậc ba của hai. Ảnh của căn bậc ba của hai phải là một nghiệm của ích mũ ba trừ hai nằm trong trường này. "
       "Nhưng trường này nằm trong tập số thực, mà ích mũ ba trừ hai chỉ có đúng một nghiệm thực. "
       "Vì vậy nhóm Ga loa chỉ gồm phần tử đơn vị: một phần tử, nhỏ hơn bậc ba. Mở rộng này không phải mở rộng Ga loa."),
]))

SLIDES.append(S("Ví dụ 2:  " + r"$L=\mathbb{Q}(\sqrt{2},\sqrt{3})$", "Phần 2 · Nhóm Galois", [
    st([T(r"$L$" + " = trường phân rã của " + r"$(x^2-2)(x^2-3)$" + "  " + r"$\Rightarrow$" + " Galois,  " + r"$|G|=[L:\mathbb{Q}]=4$"),
        T(r"$\sigma(\sqrt{2})\in\{\pm\sqrt{2}\}$" + ",   " + r"$\sigma(\sqrt{3})\in\{\pm\sqrt{3}\}$" + "   " + r"$\Rightarrow$" + "  tối đa 4 khả năng: đủ cả 4!", gap=1.3)],
       "Ví dụ thứ hai: L bằng quy căn hai căn ba. Đây là trường phân rã của tích ích bình trừ hai nhân ích bình trừ ba, nên là mở rộng Ga loa, "
       "và nhóm Ga loa có đúng bốn phần tử. Mặt khác, mỗi phần tử được xác định bởi ảnh của căn hai, là cộng trừ căn hai, "
       "và ảnh của căn ba, là cộng trừ căn ba. Có tối đa bốn khả năng, nên cả bốn khả năng đều xảy ra."),
    st([T("            " + r"$e$" + "          " + r"$\sigma$" + "            " + r"$\tau$" + "          " + r"$\sigma\tau$", c=Y),
        T(r"$\sqrt{2}\mapsto$" + "   " + r"$\sqrt{2}$" + "      " + r"$-\sqrt{2}$" + "      " + r"$\sqrt{2}$" + "      " + r"$-\sqrt{2}$"),
        T(r"$\sqrt{3}\mapsto$" + "   " + r"$\sqrt{3}$" + "       " + r"$\sqrt{3}$" + "      " + r"$-\sqrt{3}$" + "     " + r"$-\sqrt{3}$"),
        T(r"$\sqrt{6}\mapsto$" + "   " + r"$\sqrt{6}$" + "      " + r"$-\sqrt{6}$" + "     " + r"$-\sqrt{6}$" + "       " + r"$\sqrt{6}$", c=A, gap=1.3)],
       "Ta lập bảng. Phần tử e giữ nguyên tất cả. Xích ma đổi dấu căn hai, giữ căn ba. Tau giữ căn hai, đổi dấu căn ba. "
       "Và xích ma tau đổi dấu cả hai. Chú ý căn sáu bằng căn hai nhân căn ba, nên ảnh của căn sáu bằng tích các ảnh."),
    st([T(r"$\sigma^2=\tau^2=(\sigma\tau)^2=e$" + ":  mọi phần tử ≠ e có cấp 2", c=W),
        T(r"$\Rightarrow\ \mathrm{Gal}(L/\mathbb{Q})\cong\mathbb{Z}/2\times\mathbb{Z}/2=V_4$" + "   (nhóm Klein)", c=G, size=32)],
       "Áp dụng hai lần thì mỗi phép đổi dấu trở về đồng nhất, nên mọi phần tử khác e đều có cấp hai. "
       "Vì vậy nhóm Ga loa không cyclic, mà đẳng cấu với tích hai nhóm cyclic cấp hai, gọi là nhóm bốn của Clai."),
]))

# ------------------------------------------------------------ PHẦN 3: ĐỊNH LÝ CƠ BẢN
SLIDES.append(S("Định lý cơ bản của lý thuyết Galois", "Phần 3 · Định lý cơ bản", [
    st([T("Cho " + r"$L/K$" + " Galois,  " + r"$G=\mathrm{Gal}(L/K)$" + ".  Với nhóm con " + r"$H\leq G$" + ":", c=A),
        T("Trường cố định:   " + r"$L^H=\{x\in L:\ h(x)=x\ \ \forall h\in H\}$", gap=1.2),
        FIG(F.galois_schema, [0.66, 0.06, 0.3, 0.6])],
       "Giờ đến định lý cơ bản. Cho L trên K là mở rộng Ga loa, với nhóm Ga loa G. "
       "Với mỗi nhóm con H của G, ta định nghĩa trường cố định L mũ H, gồm các phần tử của L được giữ nguyên bởi mọi phần tử của H."),
    st([T("(1)  " + r"$H\ \longmapsto\ L^H$" + "  là song ánh:", c=Y),
        T("      {nhóm con của G}  " + r"$\longleftrightarrow$" + "  {trường trung gian " + r"$K\subset M\subset L$" + "}", size=27),
        T("      ngược lại:  " + r"$M\mapsto\mathrm{Gal}(L/M)$" + ".   ĐẢO thứ tự bao hàm.", size=27, gap=1.2)],
       "Khẳng định thứ nhất: phép gán H thành L mũ H là một song ánh giữa tập các nhóm con của G "
       "và tập các trường trung gian nằm giữa K và L. Ánh xạ ngược biến trường M thành nhóm Ga loa của L trên M. "
       "Tương ứng này đảo ngược thứ tự: nhóm càng lớn thì trường cố định càng nhỏ."),
    st([T("(2)  " + r"$[L:L^H]=|H|$" + ",     " + r"$[L^H:K]=[G:H]$", c=Y, gap=1.2)],
       "Khẳng định thứ hai, về bậc: bậc của L trên L mũ H bằng cấp của H, và bậc của L mũ H trên K bằng chỉ số của H trong G."),
    st([T("(3)  " + r"$H\trianglelefteq G$" + "  " + r"$\Longleftrightarrow$" + "  " + r"$L^H/K$" + " Galois;", c=Y),
        T("      khi đó  " + r"$\mathrm{Gal}(L^H/K)\cong G/H$" + ".", c=Y)],
       "Khẳng định thứ ba: H là nhóm con chuẩn tắc của G khi và chỉ khi L mũ H trên K là mở rộng Ga loa. "
       "Khi đó nhóm Ga loa của L mũ H trên K đẳng cấu với nhóm thương G chia H. "
       "Tóm lại: mọi câu hỏi về các trường trung gian được chuyển thành câu hỏi về các nhóm con, dễ hơn rất nhiều."),
]))

SLIDES.append(S("Áp dụng cho  " + r"$\mathbb{Q}(\sqrt{2},\sqrt{3})$", "Phần 3 · Định lý cơ bản", [
    st([FIG(F.lattice_v4, [0.03, 0.04, 0.45, 0.52]), FIG(F.lattice_v4_groups, [0.52, 0.04, 0.45, 0.52])],
       "Áp dụng cho ví dụ quy căn hai căn ba. Bên phải là sơ đồ các nhóm con của nhóm Klein: nhóm tầm thường ở trên cùng, "
       "ba nhóm con cấp hai sinh bởi xích ma, tau, và xích ma tau ở giữa, và cả nhóm G ở dưới cùng. "
       "Bên trái là sơ đồ các trường trung gian tương ứng. Chú ý thứ tự bị lật ngược."),
    st([T(r"$\sigma$" + " cố định " + r"$\sqrt{3}$" + "  →  " + r"$L^{\langle\sigma\rangle}=\mathbb{Q}(\sqrt{3})$" + ";   " +
          r"$L^{\langle\tau\rangle}=\mathbb{Q}(\sqrt{2})$" + ";   " + r"$L^{\langle\sigma\tau\rangle}=\mathbb{Q}(\sqrt{6})$", size=27, x=0.04)],
       "Cụ thể: xích ma giữ cố định căn ba, nên trường cố định của nhóm sinh bởi xích ma là quy căn ba. "
       "Tau giữ cố định căn hai, nên tương ứng với quy căn hai. Còn xích ma tau đổi dấu cả căn hai và căn ba, "
       "nên giữ nguyên tích của chúng là căn sáu, tương ứng với quy căn sáu."),
    st([T("Kết luận: có ĐÚNG 3 trường trung gian thực sự. G abel ⇒ tất cả đều Galois trên " + r"$\mathbb{Q}$" + ".", size=27, c=G, x=0.04)],
       "Kết luận: vì nhóm Klein có đúng ba nhóm con thực sự không tầm thường, nên có đúng ba trường trung gian thực sự. "
       "Ta tìm được tất cả mà không cần đoán! Và vì G giao hoán, mọi nhóm con đều chuẩn tắc, nên cả ba trường đều là mở rộng Ga loa trên quy."),
]))

# ------------------------------------------------------------ VÍ DỤ 3: x^3 - 2
SLIDES.append(S("Ví dụ 3:  nhóm Galois của  " + r"$x^3-2$", "Phần 4 · Ví dụ lớn", [
    st([T("Nghiệm:  " + r"$\alpha=\sqrt[3]{2},\ \ \alpha\omega,\ \ \alpha\omega^2$", c=A),
        T("với  " + r"$\omega=e^{2\pi i/3}=\dfrac{-1+i\sqrt{3}}{2}$" + ",  " + r"$\omega^2+\omega+1=0$", gap=1.5),
        FIG(F.roots_cubic, [0.6, 0.18, 0.38, 0.62])],
       "Bây giờ là một ví dụ lớn: đa thức ích mũ ba trừ hai. Nó có ba nghiệm: an pha bằng căn bậc ba của hai, "
       "an pha ô mê ga, và an pha ô mê ga bình, trong đó ô mê ga là căn bậc ba nguyên thủy của đơn vị, "
       "nghiệm của ô mê ga bình cộng ô mê ga cộng một bằng không. Trên mặt phẳng phức, ba nghiệm tạo thành một tam giác đều."),
    st([T(r"$L=\mathbb{Q}(\alpha,\omega)$" + ".   " + r"$[\mathbb{Q}(\alpha):\mathbb{Q}]=3$", c=W),
        T(r"$\omega\notin\mathbb{R}\supset\mathbb{Q}(\alpha)$" + "  " + r"$\Rightarrow[L:\mathbb{Q}(\alpha)]=2$"),
        T(r"$\Rightarrow\ [L:\mathbb{Q}]=3\cdot2=6$", c=Y, size=32, gap=1.3)],
       "Trường phân rã là L bằng quy của an pha và ô mê ga. Ta đã biết quy an pha có bậc ba. "
       "Ô mê ga không phải số thực, nên không thuộc quy an pha, và nó là nghiệm của một đa thức bậc hai, "
       "vậy thêm ô mê ga vào làm bậc tăng đúng hai lần. Theo định lý tháp, bậc của L trên quy bằng sáu."),
    st([T(r"$\mathrm{Gal}\hookrightarrow S_3$" + "  và  " + r"$|\mathrm{Gal}|=6=|S_3|$", c=W),
        T(r"$\Rightarrow\ \mathrm{Gal}(L/\mathbb{Q})\cong S_3$", c=G, size=34)],
       "Nhóm Ga loa hoán vị ba nghiệm, nên là nhóm con của ét ba. Nhưng nó có sáu phần tử, bằng đúng cấp của ét ba. "
       "Do đó nhóm Ga loa chính là toàn bộ nhóm ét ba: mọi hoán vị của ba nghiệm đều được thực hiện."),
]))

SLIDES.append(S("Các phần tử của  " + r"$\mathrm{Gal}(x^3-2)\cong S_3$", "Phần 4 · Ví dụ lớn", [
    st([T(r"$\sigma:\ \alpha\mapsto\alpha\omega,\ \ \omega\mapsto\omega$" + "     (quay ba nghiệm, cấp 3)", c=A),
        T(r"$\alpha\ \to\ \alpha\omega\ \to\ \alpha\omega^2\ \to\ \alpha$", x=0.12, gap=1.3)],
       "Hai phần tử sinh. Xích ma biến an pha thành an pha ô mê ga, và giữ nguyên ô mê ga. "
       "Khi đó an pha đi đến an pha ô mê ga, rồi đến an pha ô mê ga bình, rồi quay về an pha: đây là phép quay tam giác, có cấp ba."),
    st([T(r"$\tau:\ \alpha\mapsto\alpha,\ \ \omega\mapsto\omega^2$" + "     (liên hợp phức, cấp 2)", c=A),
        T(r"$\tau$" + " giữ " + r"$\alpha$" + ", đổi chỗ " + r"$\alpha\omega\leftrightarrow\alpha\omega^2$", x=0.12, gap=1.3)],
       "Tau giữ nguyên an pha và biến ô mê ga thành ô mê ga bình. Đây chính là phép liên hợp phức, "
       "giữ nguyên nghiệm thực và đổi chỗ hai nghiệm phức. Nó có cấp hai, ứng với phép đối xứng của tam giác."),
    st([T("Kiểm tra:  " + r"$\tau\sigma\tau(\alpha)=\tau\sigma(\alpha)=\tau(\alpha\omega)=\alpha\omega^2=\sigma^2(\alpha)$"),
        T(r"$\Rightarrow\ \tau\sigma\tau=\sigma^{-1}$" + ",    " + r"$G=\{e,\sigma,\sigma^2,\tau,\sigma\tau,\sigma^2\tau\}$", c=G)],
       "Kiểm tra quan hệ: tau xích ma tau tác động lên an pha cho an pha ô mê ga bình, giống hệt xích ma bình. "
       "Vậy tau xích ma tau bằng xích ma nghịch đảo: đây đúng là quan hệ xác định nhóm ét ba, còn gọi là nhóm nhị diện cấp sáu. "
       "Sáu phần tử là: e, xích ma, xích ma bình, tau, xích ma tau, và xích ma bình tau."),
]))

SLIDES.append(S("Sơ đồ tương ứng Galois cho  " + r"$x^3-2$", "Phần 4 · Ví dụ lớn", [
    st([FIG(F.lattice_s3, [0.02, 0.03, 0.47, 0.55]), FIG(F.lattice_s3_groups, [0.51, 0.03, 0.47, 0.55])],
       "Đây là sơ đồ tương ứng. Nhóm ét ba có: nhóm tầm thường, ba nhóm con cấp hai sinh bởi ba phép đối xứng, "
       "nhóm con cấp ba a ba sinh bởi xích ma, và cả nhóm. Tổng cộng sáu nhóm con, nên có đúng sáu trường trung gian, kể cả quy và L."),
    st([T(r"$\tau$" + " cố định " + r"$\alpha$" + " → " + r"$\mathbb{Q}(\alpha)$" + ";   " + r"$\sigma\tau$" + " cố định " + r"$\alpha\omega^2$" +
          ";   " + r"$\sigma$" + " cố định " + r"$\omega$" + " → " + r"$\mathbb{Q}(\omega)=\mathbb{Q}(\sqrt{-3})$", size=26, x=0.03)],
       "Tau cố định an pha, nên tương ứng với quy an pha, có bậc ba trên quy, đúng bằng chỉ số của nhóm con cấp hai. "
       "Tương tự, xích ma tau cố định an pha ô mê ga bình, và xích ma bình tau cố định an pha ô mê ga. "
       "Còn xích ma cố định ô mê ga, nên nhóm a ba tương ứng với quy ô mê ga, cũng chính là quy căn của trừ ba, có bậc hai."),
    st([T(r"$A_3\trianglelefteq S_3$" + " ⇒ " + r"$\mathbb{Q}(\omega)/\mathbb{Q}$" + " Galois ✓      " + r"$\langle\tau\rangle$" +
          " không chuẩn tắc ⇒ " + r"$\mathbb{Q}(\alpha)/\mathbb{Q}$" + " không Galois ✓", size=25, x=0.03, c=G)],
       "Và phần chuẩn tắc: a ba là nhóm con chuẩn tắc vì có chỉ số hai, nên quy ô mê ga trên quy là mở rộng Ga loa, "
       "đúng vậy, nó là trường phân rã của ô mê ga bình cộng ô mê ga cộng một. "
       "Còn nhóm sinh bởi tau không chuẩn tắc, nên quy an pha không phải mở rộng Ga loa, khớp với điều ta đã thấy ở ví dụ một. Thật đẹp!"),
]))

# ------------------------------------------------------------ VÍ DỤ 4, 5
SLIDES.append(S("Ví dụ 4:  trường chia đường tròn  " + r"$\mathbb{Q}(\zeta_n)$", "Phần 4 · Ví dụ lớn", [
    st([T(r"$\zeta_n=e^{2\pi i/n}$" + ",   " + r"$\mathbb{Q}(\zeta_n)$" + " = trường phân rã của " + r"$x^n-1$", c=A),
        T(r"$\mathrm{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q})\cong(\mathbb{Z}/n\mathbb{Z})^\times$" + ",    " + r"$\sigma_k:\zeta\mapsto\zeta^k$" + ",  " + r"$\gcd(k,n)=1$", c=Y, size=28, gap=1.3),
        FIG(F.roots_unity5, [0.74, 0.04, 0.25, 0.4])],
       "Ví dụ bốn: trường chia đường tròn. Gọi dê ta n là căn bậc n nguyên thủy của đơn vị. Quy dê ta n là trường phân rã của ích mũ n trừ một. "
       "Nhóm Ga loa của nó đẳng cấu với nhóm nhân các số dư nguyên tố cùng nhau với n. Phần tử xích ma k biến dê ta thành dê ta mũ k."),
    st([T(r"$n=5$" + ":   " + r"$\Phi_5=x^4+x^3+x^2+x+1$" + ",   " + r"$G\cong(\mathbb{Z}/5)^\times$", size=28),
        T("sinh bởi 2:   " + r"$2\to4\to3\to1$" + "   " + r"$\Rightarrow\ G\cong\mathbb{Z}/4$" + " (cyclic)", size=28, gap=1.2)],
       "Với n bằng năm: đa thức tối tiểu của dê ta là ích mũ bốn cộng ích mũ ba cộng ích bình cộng ích cộng một. "
       "Nhóm Ga loa là nhóm nhân modulo năm, được sinh bởi số hai, vì các lũy thừa của hai là hai, bốn, ba, một. Vậy đây là nhóm cyclic cấp bốn."),
    st([T("Nhóm con cấp 2 duy nhất:  " + r"$\{\sigma_1,\sigma_4\}$" + "  (" + r"$\sigma_4$" + " = liên hợp phức)", size=27),
        T(r"$\eta=\zeta+\zeta^4=2\cos 72^\circ$" + ",   " + r"$\eta^2+\eta-1=0$" + "  ⇒  " + r"$\eta=\dfrac{-1+\sqrt{5}}{2}$", size=27),
        T("⇒ trường con bậc 2 duy nhất:  " + r"$\mathbb{Q}(\sqrt{5})$", c=G, size=30)],
       "Nhóm cyclic cấp bốn có đúng một nhóm con cấp hai, gồm xích ma một và xích ma bốn, mà xích ma bốn chính là phép liên hợp phức. "
       "Phần tử ê ta bằng dê ta cộng dê ta mũ bốn được giữ cố định, và bằng hai lần cos bảy mươi hai độ. "
       "Ta tính được ê ta là nghiệm của ích bình cộng ích trừ một, nên ê ta bằng trừ một cộng căn năm, chia hai. "
       "Vậy trường con bậc hai duy nhất là quy căn năm. Đây cũng là lý do ngũ giác đều dựng được bằng thước và com pa!"),
]))

SLIDES.append(S("Ví dụ 5:  trường hữu hạn", "Phần 4 · Ví dụ lớn", [
    st([T(r"$\mathbb{F}_{p^n}$" + " = trường phân rã của " + r"$x^{p^n}-x$" + " trên " + r"$\mathbb{F}_p$" + ",   " + r"$[\mathbb{F}_{p^n}:\mathbb{F}_p]=n$", c=A, gap=1.3)],
       "Ví dụ năm: trường hữu hạn. Trường ép p mũ n có p mũ n phần tử, là trường phân rã của ích mũ p mũ n trừ ích trên ép p, và có bậc n."),
    st([T("Frobenius:  " + r"$\varphi(x)=x^p$" + "  là tự đẳng cấu, vì  " + r"$(a+b)^p=a^p+b^p$" + "  trong đặc số p.", size=28, gap=1.3)],
       "Ánh xạ Phrô bê ni út, biến ích thành ích mũ p, là một tự đẳng cấu, vì trong đặc số p ta có a cộng b, mũ p, bằng a mũ p cộng b mũ p: "
       "các hệ số nhị thức ở giữa đều chia hết cho p. Phrô bê ni út giữ cố định ép p, theo định lý Phéc ma nhỏ."),
    st([B("Định lý", [
        r"$\mathrm{Gal}(\mathbb{F}_{p^n}/\mathbb{F}_p)=\langle\varphi\rangle\cong\mathbb{Z}/n\mathbb{Z}$",
        "Trường con  " + r"$\longleftrightarrow$" + "  ước d của n:   " + r"$\mathbb{F}_{p^d}=$" + " trường cố định của " + r"$\varphi^d$",
    ], c=Y)],
       "Định lý: nhóm Ga loa của ép p mũ n trên ép p là nhóm cyclic cấp n, sinh bởi Phrô bê ni út. "
       "Vì nhóm cyclic cấp n có đúng một nhóm con cho mỗi ước d của n, nên các trường con tương ứng một một với các ước của n: "
       "đó là ép p mũ d, là trường cố định của Phrô bê ni út mũ d."),
]))

# ------------------------------------------------------------ PHẦN 5: GIẢI ĐƯỢC BẰNG CĂN
SLIDES.append(S("Giải được bằng căn", "Phần 5 · Phương trình bậc 5", [
    st([B("Nhóm giải được", [
        r"$\{e\}=G_0\trianglelefteq G_1\trianglelefteq\cdots\trianglelefteq G_k=G$" + ",   mỗi thương " + r"$G_{i+1}/G_i$" + " abel.",
    ]), SP(0.02)],
       "Một nhóm G được gọi là giải được nếu có một dãy nhóm con lồng nhau, đi từ nhóm tầm thường lên G, "
       "mỗi nhóm chuẩn tắc trong nhóm kế tiếp, và mọi nhóm thương liên tiếp đều giao hoán."),
    st([B("Định lý Galois", [r"$f\in\mathbb{Q}[x]$" + " giải được bằng căn  " + r"$\Longleftrightarrow$" + "  " + r"$\mathrm{Gal}(f)$" + " là nhóm giải được."], c=Y), SP(0.02)],
       "Định lý Ga loa: một đa thức hệ số hữu tỉ giải được bằng căn thức khi và chỉ khi nhóm Ga loa của nó là nhóm giải được. "
       "Ý tưởng: mỗi lần lấy căn, ta thêm vào một mở rộng có nhóm Ga loa giao hoán, nên một chuỗi căn thức tương ứng với một chuỗi các thương abel."),
    st([T(r"$S_3$" + ":  " + r"$\{e\}\trianglelefteq A_3\trianglelefteq S_3$" + ",  thương " + r"$\mathbb{Z}/3,\ \mathbb{Z}/2$" + "  ⇒ giải được (Cardano ✓)", size=27, c=G),
        T(r"$S_4$" + ":  " + r"$\{e\}\trianglelefteq V_4\trianglelefteq A_4\trianglelefteq S_4$" + "  ⇒ giải được (Ferrari ✓)", size=27, c=G),
        T(r"$S_5$" + ":  " + r"$A_5$" + " là nhóm đơn, không abel  ⇒  " + r"$S_5$" + " KHÔNG giải được!", size=27, c=R)],
       "Ét ba giải được, với dãy a ba nằm trong ét ba, và các thương là cyclic cấp ba và cấp hai. Điều này giải thích công thức Các đa nô. "
       "Ét bốn cũng giải được, giải thích công thức Phe ra ri. "
       "Nhưng ét năm thì không: nhóm con a năm là nhóm đơn và không giao hoán, nên dãy bị tắc lại. Vì vậy không thể có công thức chung cho bậc năm."),
]))

SLIDES.append(S("Bổ đề: khi nào  " + r"$\mathrm{Gal}(f)=S_p$" + "?", "Phần 5 · Phương trình bậc 5", [
    st([B("Bổ đề", [
        r"$p$" + " nguyên tố,  " + r"$f\in\mathbb{Q}[x]$" + " bất khả quy bậc " + r"$p$" + ",  có đúng " + r"$p-2$" + " nghiệm thực",
        "(tức đúng 2 nghiệm không thực)   " + r"$\Longrightarrow\ \mathrm{Gal}(f)\cong S_p$" + ".",
    ], c=Y), SP()],
       "Để chỉ ra một đa thức cụ thể có nhóm Ga loa bằng ét năm, ta dùng bổ đề sau. "
       "Nếu p là số nguyên tố, ép bất khả quy bậc p trên quy, và có đúng p trừ hai nghiệm thực, tức là đúng hai nghiệm không thực, "
       "thì nhóm Ga loa của ép là toàn bộ ét p."),
    st([T("Chứng minh:", c=A),
        T("•  " + r"$p=[\mathbb{Q}(\alpha):\mathbb{Q}]$" + " chia hết " + r"$|G|$" + "  ⇒ (Cauchy) G chứa một chu trình độ dài p.", size=27),
        T("•  Liên hợp phức đổi chỗ 2 nghiệm không thực, giữ nguyên các nghiệm thực ⇒ một chuyển vị.", size=27),
        T("•  Một p-chu trình và một chuyển vị sinh ra toàn bộ " + r"$S_p$" + "  (p nguyên tố).  ∎", size=27)],
       "Chứng minh: bậc của quy an pha bằng p, và theo định lý tháp nó chia hết cấp của G. "
       "Theo định lý Cô si, G chứa một phần tử cấp p, tức là một chu trình độ dài p. "
       "Tiếp theo, phép liên hợp phức đổi chỗ hai nghiệm không thực và giữ nguyên các nghiệm thực, nên nó là một chuyển vị. "
       "Một kết quả quen thuộc trong lý thuyết nhóm: khi p nguyên tố, một chu trình độ dài p và một chuyển vị bất kỳ sinh ra toàn bộ ét p."),
]))

# ------------------------------------------------------------ PHẦN 6: BÀI TẬP
BT = "Phần 6 · Bài tập"

SLIDES.append(S("Bài tập 1", BT, [
    st([B("Đề bài", ["Tìm đa thức tối tiểu của  " + r"$\theta=\sqrt{2}+\sqrt{3}$" + "  trên " + r"$\mathbb{Q}$" + ",",
                     "và chứng minh  " + r"$\mathbb{Q}(\sqrt{2}+\sqrt{3})=\mathbb{Q}(\sqrt{2},\sqrt{3})$" + "."], c=R), SP()],
       "Bài tập một. Tìm đa thức tối tiểu của thê ta bằng căn hai cộng căn ba trên quy, "
       "và chứng minh quy của thê ta bằng quy căn hai căn ba. Bạn hãy tạm dừng video để thử tự giải trước nhé."),
    st([T("Lời giải.  Dùng 4 phần tử của " + r"$G=V_4$" + " (Ví dụ 2):", c=A),
        T(r"$e\theta=\sqrt{2}+\sqrt{3},\ \ \sigma\theta=-\sqrt{2}+\sqrt{3},\ \ \tau\theta=\sqrt{2}-\sqrt{3},\ \ \sigma\tau\theta=-\sqrt{2}-\sqrt{3}$", size=27),
        T("4 giá trị phân biệt ⇒ chỉ " + r"$e$" + " cố định " + r"$\theta$" + " ⇒ " + r"$\mathrm{Gal}(L/\mathbb{Q}(\theta))=\{e\}$", size=27),
        T("⇒ (định lý cơ bản)  " + r"$\mathbb{Q}(\theta)=L^{\{e\}}=L=\mathbb{Q}(\sqrt{2},\sqrt{3})$" + "  ✓", c=G, size=28, gap=1.3)],
       "Lời giải. Ta dùng bốn phần tử của nhóm Ga loa ở ví dụ hai. Tác động lên thê ta, chúng cho bốn giá trị: "
       "căn hai cộng căn ba, trừ căn hai cộng căn ba, căn hai trừ căn ba, và trừ căn hai trừ căn ba. Bốn giá trị này đôi một khác nhau, "
       "nên chỉ có phần tử đơn vị giữ cố định thê ta. Vậy nhóm Ga loa của L trên quy thê ta là nhóm tầm thường, "
       "và theo định lý cơ bản, quy thê ta chính là L."),
    st([T(r"$m_\theta=\prod(x\mp\sqrt{2}\mp\sqrt{3})=x^4-10x^2+1$" + "     (kiểm tra: " + r"$\theta^2=5+2\sqrt{6}$" + ", " + r"$(\theta^2-5)^2=24$" + ")", size=27, c=Y)],
       "Do đó bậc của thê ta bằng bốn, và đa thức tối tiểu là tích của ích trừ bốn giá trị liên hợp đó, bằng ích mũ bốn trừ mười ích bình cộng một. "
       "Kiểm tra trực tiếp: thê ta bình bằng năm cộng hai căn sáu, nên thê ta bình trừ năm, tất cả bình phương, bằng hai mươi tư. "
       "Khai triển ra ta được đúng đa thức trên."),
]))

SLIDES.append(S("Bài tập 2", BT, [
    st([B("Đề bài", ["Tìm nhóm Galois của  " + r"$x^4-2$" + "  trên  " + r"$\mathbb{Q}$" + "."], c=R), SP(),
        FIG(F.square_roots, [0.62, 0.05, 0.36, 0.55])],
       "Bài tập hai. Tìm nhóm Ga loa của ích mũ bốn trừ hai trên quy."),
    st([T("Nghiệm:  " + r"$\pm\beta,\ \pm i\beta$" + ",   " + r"$\beta=\sqrt[4]{2}$" + ".   " + r"$L=\mathbb{Q}(\beta,i)$", c=A),
        T(r"$x^4-2$" + " Eisenstein (p=2)  ⇒  " + r"$[\mathbb{Q}(\beta):\mathbb{Q}]=4$", size=28),
        T(r"$i\notin\mathbb{Q}(\beta)\subset\mathbb{R}$" + "  ⇒  " + r"$[L:\mathbb{Q}]=4\cdot2=8$", size=28, c=Y, gap=1.2)],
       "Lời giải. Gọi bê ta là căn bậc bốn của hai. Bốn nghiệm là cộng trừ bê ta và cộng trừ i bê ta, nằm ở bốn đỉnh một hình vuông. "
       "Trường phân rã là L bằng quy bê ta, i. Theo Ai xen xtai với p bằng hai, ích mũ bốn trừ hai bất khả quy, nên quy bê ta có bậc bốn. "
       "Số i không thực nên không thuộc quy bê ta, do đó bậc của L trên quy bằng bốn nhân hai bằng tám."),
    st([T(r"$\sigma:\ \beta\mapsto i\beta,\ i\mapsto i$" + "   (cấp 4: " + r"$\beta\to i\beta\to-\beta\to-i\beta$" + ")", size=27),
        T(r"$\tau:\ \beta\mapsto\beta,\ i\mapsto -i$" + "   (liên hợp phức, cấp 2)", size=27),
        T(r"$\tau\sigma\tau(\beta)=\tau(i\beta)=-i\beta=\sigma^{3}(\beta)$" + "  ⇒  " + r"$\tau\sigma\tau=\sigma^{-1}$", size=27),
        T("⇒  " + r"$\mathrm{Gal}\cong D_4$" + "  (nhóm đối xứng của hình vuông, cấp 8)", c=G, size=30)],
       "Xét xích ma biến bê ta thành i bê ta, giữ nguyên i. Nó quay bốn nghiệm theo vòng, nên có cấp bốn. "
       "Xét tau là liên hợp phức, giữ bê ta, biến i thành trừ i; nó có cấp hai. "
       "Ta tính tau xích ma tau của bê ta, được trừ i bê ta, bằng xích ma mũ ba của bê ta. Vậy tau xích ma tau bằng xích ma nghịch đảo. "
       "Nhóm cấp tám sinh bởi một phép quay cấp bốn và một phép đối xứng với quan hệ này chính là nhóm nhị diện đê bốn, "
       "nhóm đối xứng của hình vuông. Rất trực quan: nhóm Ga loa tác động lên hình vuông các nghiệm!"),
]))

SLIDES.append(S("Bài tập 3", BT, [
    st([B("Đề bài", ["Tìm tất cả các trường con của  " + r"$\mathbb{F}_{64}$" + ".   " + r"$\mathbb{F}_4\subset\mathbb{F}_8$" + "  không?"], c=R, w=0.6), SP(),
        FIG(F.finite_lattice, [0.66, 0.08, 0.3, 0.6])],
       "Bài tập ba. Tìm tất cả các trường con của trường ép sáu mươi tư. Hỏi ép bốn có nằm trong ép tám không?"),
    st([T(r"$64=2^6$" + ",  " + r"$\mathrm{Gal}(\mathbb{F}_{64}/\mathbb{F}_2)=\langle\varphi\rangle\cong\mathbb{Z}/6$", c=A),
        T("Ước của 6:   1, 2, 3, 6", size=28),
        T("⇒  " + r"$\mathbb{F}_2,\ \mathbb{F}_4,\ \mathbb{F}_8,\ \mathbb{F}_{64}$", c=Y, size=32, gap=1.2)],
       "Lời giải. Sáu mươi tư bằng hai mũ sáu, nên nhóm Ga loa trên ép hai là nhóm cyclic cấp sáu, sinh bởi Phrô bê ni út. "
       "Các ước của sáu là một, hai, ba, sáu. Do đó có đúng bốn trường con: ép hai, ép bốn, ép tám, và ép sáu mươi tư."),
    st([T(r"$\mathbb{F}_8$" + " = trường cố định của " + r"$\varphi^3$" + ":  " + r"$\{x: x^8=x\}$" + ";   " + r"$\mathbb{F}_4$" + ": " + r"$x^4=x$", size=27),
        T(r"$\mathbb{F}_4\not\subset\mathbb{F}_8$" + ":  nếu có thì " + r"$2=[\mathbb{F}_4:\mathbb{F}_2]$" + " chia hết " + r"$3=[\mathbb{F}_8:\mathbb{F}_2]$" + ", vô lý.", size=27, c=R)],
       "Cụ thể, ép tám là trường cố định của Phrô bê ni út mũ ba, tức là tập nghiệm của ích mũ tám bằng ích. "
       "Ép bốn là tập nghiệm của ích mũ bốn bằng ích. Và ép bốn không nằm trong ép tám: "
       "nếu có, theo định lý tháp, hai phải chia hết ba, vô lý. Trong sơ đồ, hai nhánh ép bốn và ép tám chỉ gặp nhau ở ép hai."),
]))

SLIDES.append(S("Bài tập 4", BT, [
    st([B("Đề bài", ["Chứng minh phương trình  " + r"$x^5-6x+3=0$", "không giải được bằng căn thức."], c=R, w=0.56), SP(),
        FIG(F.quintic_graph, [0.75, 0.1, 0.22, 0.4])],
       "Bài tập bốn, bài toán lịch sử. Chứng minh phương trình ích mũ năm trừ sáu ích cộng ba bằng không không giải được bằng căn thức."),
    st([T("B1.  Eisenstein với  " + r"$p=3$" + ":  3 | −6, 3 | 3,  9 ∤ 3  ⇒ bất khả quy.", size=27),
        T("B2.  " + r"$f'(x)=5x^4-6$" + " có 2 nghiệm thực ⇒ " + r"$f$" + " có tối đa 3 nghiệm thực.", size=27),
        T("B3.  " + r"$f(-2)=-17,\ f(-1)=8,\ f(1)=-2,\ f(2)=23$", size=27),
        T("        ⇒ đổi dấu 3 lần ⇒ đúng 3 nghiệm thực, 2 nghiệm phức.", size=27, gap=1.2)],
       "Lời giải. Bước một: áp dụng Ai xen xtai với p bằng ba. Ba chia hết trừ sáu và chia hết ba, chín không chia hết ba, nên đa thức bất khả quy. "
       "Bước hai: đạo hàm năm ích mũ bốn trừ sáu chỉ có hai nghiệm thực, nên theo định lý Rôn, ép có tối đa ba nghiệm thực. "
       "Bước ba: ép tại trừ hai bằng trừ mười bảy, tại trừ một bằng tám, tại một bằng trừ hai, tại hai bằng hai mươi ba. "
       "Đổi dấu ba lần, nên có đúng ba nghiệm thực, và do đó đúng hai nghiệm phức."),
    st([T("B4.  Bổ đề (p = 5)  ⇒  " + r"$\mathrm{Gal}(f)\cong S_5$" + ",  không giải được", c=Y, size=28),
        T("⇒  phương trình KHÔNG giải được bằng căn thức.  ∎", c=G, size=30)],
       "Bước bốn: theo bổ đề với p bằng năm, nhóm Ga loa của ép là ét năm, không giải được. "
       "Vậy theo định lý Ga loa, phương trình không giải được bằng căn thức. Chú ý: nghiệm vẫn tồn tại, như bạn thấy trên đồ thị, "
       "nhưng không thể biểu diễn bằng cộng trừ nhân chia và căn thức từ các hệ số."),
]))

SLIDES.append(S("Bài tập 5", BT, [
    st([B("Đề bài", ["Cho  " + r"$\zeta=e^{2\pi i/7}$" + ".  Tìm trường con bậc 2 của  " + r"$\mathbb{Q}(\zeta)$" + "."], c=R), SP()],
       "Bài tập năm. Cho dê ta là căn bậc bảy nguyên thủy của đơn vị. Tìm trường con bậc hai của quy dê ta."),
    st([T(r"$G\cong(\mathbb{Z}/7)^\times$" + ", sinh bởi 3:  " + r"$3\to2\to6\to4\to5\to1$" + "  ⇒  " + r"$G\cong\mathbb{Z}/6$", size=28, c=A),
        T("Trường con bậc 2 ↔ nhóm con chỉ số 2 = nhóm con cấp 3:  " + r"$H=\{1,2,4\}$" + "  (các bình phương mod 7)", size=25, gap=1.2)],
       "Lời giải. Nhóm Ga loa là nhóm nhân modulo bảy, sinh bởi ba, vì các lũy thừa của ba là ba, hai, sáu, bốn, năm, một. "
       "Vậy G là cyclic cấp sáu. Trường con bậc hai tương ứng với nhóm con có chỉ số hai, tức là nhóm con cấp ba, "
       "đó là H gồm một, hai, bốn, chính là các số chính phương modulo bảy."),
    st([T("Chu kỳ Gauss:  " + r"$\eta=\zeta+\zeta^2+\zeta^4$" + ",   " + r"$\eta'=\zeta^3+\zeta^5+\zeta^6$" + "  (H cố định " + r"$\eta$" + ")", size=27),
        T(r"$\eta+\eta'=-1$" + ",    " + r"$\eta\eta'=3+(\zeta+\cdots+\zeta^6)=2$" + "   ⇒  " + r"$\eta^2+\eta+2=0$", size=27),
        T(r"$\eta=\dfrac{-1+\sqrt{-7}}{2}$" + "   ⇒   trường con bậc 2 là  " + r"$\mathbb{Q}(\sqrt{-7})$", c=G, size=30)],
       "Xét chu kỳ Gau xơ ê ta bằng dê ta cộng dê ta bình cộng dê ta mũ bốn. Nhóm H hoán vị ba số hạng này, nên giữ cố định ê ta. "
       "Gọi ê ta phẩy là tổng ba lũy thừa còn lại. Tổng ê ta cộng ê ta phẩy bằng tổng mọi căn bậc bảy khác một của đơn vị, bằng trừ một. "
       "Nhân ra, tích ê ta nhân ê ta phẩy bằng ba cộng tổng đó, bằng hai. Vậy ê ta là nghiệm của ích bình cộng ích cộng hai, "
       "nên ê ta bằng trừ một cộng căn của trừ bảy, chia hai. Kết luận: trường con bậc hai của quy dê ta bảy là quy căn trừ bảy."),
]))

# ------------------------------------------------------------ TỔNG KẾT
SLIDES.append(S("Tổng kết: quy trình tính nhóm Galois", "Tổng kết", [
    st([T("1.  Tìm các nghiệm và trường phân rã " + r"$L$" + ".", c=A),
        T("2.  Tính " + r"$[L:K]$" + " bằng đa thức tối tiểu + định lý tháp  (= " + r"$|G|$" + ")."),
        T("3.  Liệt kê ảnh của các phần tử sinh: phải là nghiệm của cùng đa thức tối tiểu."),
        T("4.  Nhận dạng nhóm: cấp, cấp của phần tử, quan hệ  (" + r"$\mathbb{Z}/n$" + ", " + r"$V_4$" + ", " + r"$S_3$" + ", " + r"$D_4$" + ", " + r"$S_5$" + "...)."),
        T("5.  Định lý cơ bản: nhóm con ↔ trường trung gian;  chuẩn tắc ↔ Galois.", c=Y),
        T("6.  Nhóm giải được  ⇔  phương trình giải được bằng căn.", c=G)],
       "Tổng kết lại, đây là quy trình tính nhóm Ga loa. Một: tìm các nghiệm và trường phân rã. "
       "Hai: tính bậc của mở rộng bằng đa thức tối tiểu và định lý tháp; đó cũng là cấp của nhóm. "
       "Ba: liệt kê ảnh có thể của các phần tử sinh, nhớ rằng chúng phải là nghiệm của cùng một đa thức tối tiểu. "
       "Bốn: nhận dạng nhóm qua cấp, cấp của các phần tử, và các quan hệ. "
       "Năm: dùng định lý cơ bản để tìm mọi trường trung gian. "
       "Và sáu: nhóm giải được tương đương với phương trình giải được bằng căn."),
    st([SP(0.03), T("Bài tập tự luyện:  nhóm Galois của  " + r"$x^3-3x+1$" + "  (gợi ý: biệt thức = 81)  và của  " + r"$x^4-5x^2+6$" + ".", size=26, c=R)],
       "Để tự luyện, bạn hãy thử tìm nhóm Ga loa của ích mũ ba trừ ba ích cộng một, gợi ý là biệt thức của nó bằng tám mươi mốt, một số chính phương. "
       "Và nhóm Ga loa của ích mũ bốn trừ năm ích bình cộng sáu. Cảm ơn các bạn đã theo dõi, chúc các bạn học tốt!"),
]))

SLIDES.append(S("Cảm ơn các bạn!", "", [
    st([], "Hẹn gặp lại các bạn trong video tiếp theo."),
], kind="end"))
