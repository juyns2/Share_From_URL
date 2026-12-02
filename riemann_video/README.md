# Video bài giảng: Đường tới hạn 1/2 và Giả thuyết Riemann

`Gia_thuyet_Riemann.mp4` là video thuyết minh tiếng Việt, 1080p, có phụ đề tiếng Việt (bản rời: `Gia_thuyet_Riemann.srt`). Bản 720p xem trên web có nút tua, chọn tốc độ, chạm giữ để xem 2× và mục lục chương nằm ở `player/`.

## Nội dung
1. **Mở đầu**: phân bố số nguyên tố, π(x), Li(x), định lý số nguyên tố
2. **Hàm zeta**: chuỗi Euler, ζ(2) = π²/6, tích Euler, s phức, thác triển giải tích, phương trình hàm, ξ(s) = ξ(1−s)
3. **Không điểm và giả thuyết**:
   - Không điểm tầm thường và dải tới hạn, tính đối xứng
   - Phát biểu giả thuyết Riemann và các kết quả đã biết
   - Công thức hiện; giả thuyết Riemann tương đương với π(x) = Li(x) + O(√x ln x)
4. **Kiểm chứng tại đường 1/2**:
   - Ảnh |ζ| trên dải tới hạn
   - Hàm Z(t) của Hardy và cách xét đổi dấu
   - Công thức Riemann–Siegel
   - Đếm N(T)
   - Phương pháp Turing và điểm Gram
   - Lịch sử kiểm chứng
5. **5 bài tập có lời giải**:
   - Bài 1: ζ(s) ≠ 0 khi Re s > 1
   - Bài 2: ζ(−1) = −1/12 và các không điểm tầm thường
   - Bài 3: tính đối xứng của không điểm
   - Bài 4: tính tay Z(14) < 0 < Z(15)
   - Bài 5: chứng minh 29 không điểm đầu tiên nằm trên đường 1/2
6. **Tổng kết**

Mọi hình và con số trong video (không điểm, Z(t), N(T), ψ(x)) đều được tính bằng `mpmath`.

## Dựng lại
```bash
pip install matplotlib numpy scipy pillow mpmath edge-tts
python3 build.py work/ edge:vi-VN-HoaiMyNeural Gia_thuyet_Riemann.mp4
```
Các file: `content.py` (slide và lời thoại), `figs.py` (hình vẽ), `render.py`, `build.py` (cùng bộ công cụ với `galois_video/`).
