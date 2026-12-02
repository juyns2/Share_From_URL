# Video bài giảng: Lý thuyết Galois (tiếng Việt)

`Ly_thuyet_Galois.mp4` là video thuyết minh tiếng Việt, 1080p, kèm phụ đề tiếng Việt (bật/tắt trong trình phát; bản rời là `Ly_thuyet_Galois.srt`).

## Nội dung
1. **Mở đầu**: vì sao không có công thức nghiệm tổng quát cho phương trình bậc 5
2. **Nền tảng**: trường, mở rộng trường, bậc, định lý tháp, đa thức tối tiểu, tiêu chuẩn Eisenstein, trường phân rã, mở rộng Galois
3. **Nhóm Galois**: định nghĩa; Ví dụ 1 là `Q(√2)` và `Q(∛2)`; Ví dụ 2 là `Q(√2,√3)` với nhóm Klein V₄
4. **Định lý cơ bản** của lý thuyết Galois, kèm sơ đồ tương ứng giữa nhóm con và trường trung gian
5. **Các ví dụ lớn**: `x³−2` (nhóm S₃), trường chia đường tròn `Q(ζ₅)`, trường hữu hạn và Frobenius
6. **Giải được bằng căn**: nhóm giải được, S₅ không giải được, bổ đề về nhóm S_p
7. **5 bài tập có lời giải**:
   - Bài 1: đa thức tối tiểu của `√2+√3`, chứng minh `Q(√2+√3)=Q(√2,√3)`
   - Bài 2: nhóm Galois của `x⁴−2` là D₄
   - Bài 3: các trường con của `F₆₄`
   - Bài 4: `x⁵−6x+3` không giải được bằng căn
   - Bài 5: trường con bậc 2 của `Q(ζ₇)` là `Q(√−7)`
8. **Tổng kết** quy trình tính nhóm Galois, kèm bài tự luyện

## Âm thanh (miễn phí)
- **Giọng đọc**: giọng neural tiếng Việt `vi-VN-HoaiMyNeural` của Microsoft Edge (tính năng Đọc to miễn phí), gọi qua thư viện [edge-tts](https://github.com/rany2/edge-tts). Nếu không có mạng, có thể dùng giọng offline [Piper](https://github.com/rhasspy/piper) `vi_VN-vais1000-medium`, nhưng giọng này nghe giống máy hơn.
- **Nhạc nền và tiếng chuông chuyển cảnh**: tổng hợp bằng code trong `build.py` (sóng sine, hợp âm Cmaj7–Am7–Fmaj7–G6). Không lấy từ nguồn nào khác nên không có vấn đề bản quyền.

## Dựng lại video
```bash
pip install matplotlib numpy scipy pillow edge-tts
# giọng nữ HoaiMy (dùng cho video này); giọng nam: edge:vi-VN-NamMinhNeural
python3 build.py work/ edge:vi-VN-HoaiMyNeural Ly_thuyet_Galois.mp4
```
- `content.py`: nội dung từng slide và lời thoại. Muốn sửa bài giảng thì sửa file này.
- `figs.py`: các hình vẽ (sơ đồ Galois, nghiệm trên mặt phẳng phức, đồ thị).
- `render.py`: vẽ khung hình 1920×1080.
- `build.py`: tạo giọng đọc, nhạc nền, phụ đề và ghép video bằng ffmpeg.

## Trình phát trên web
`player/index.html` là trang phát video có nút tua ±10 giây, chọn tốc độ, chạm giữ để xem 2×, phụ đề và mục lục chương. Trang cần file `galois.mp4` (bản 720p nén nhỏ) đặt cùng thư mục, tạo bằng lệnh:

```bash
ffmpeg -i Ly_thuyet_Galois.mp4 -vf "scale=1280:720,fps=10" -c:v libx264 -tune stillimage -crf 27 -g 200 -c:a aac -b:a 44k -ac 1 -movflags +faststart player/galois.mp4
```
