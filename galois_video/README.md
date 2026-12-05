# Video: Vì sao KHÔNG có công thức nghiệm cho phương trình bậc 5? (Lý thuyết Galois bằng hình ảnh)

`Ly_thuyet_Galois.mp4` là video hình động 1080p, dài khoảng 12 phút, có thuyết minh và phụ đề tiếng Việt (bản rời: `Ly_thuyet_Galois.srt`). Bản 720p để xem trên điện thoại nằm trong `player/` (có nút tua, chạm giữ để xem 2×, mục lục chương).

Video không dạy theo kiểu định nghĩa rồi định lý. Mỗi ý được **nhìn thấy** qua một hình chuyển động:

| Phần | Ý chính | Hình động |
|---|---|---|
| Mở đầu | 300 năm không ai tìm ra công thức bậc 5 | dòng thời gian, công thức bậc 2, 3, 4 dài dần |
| 1 · Đối xứng | đối xứng = biến đổi mà nhìn vào không nhận ra | tam giác xoay và lật; hình vuông bị bẻ thành cái nơ |
| | i và −i không phân biệt được | soi mặt phẳng phức qua gương |
| | đổi √2 ↔ −√2 không làm sai đẳng thức nào: chứng minh một câu | a + b√2 = 0 ⇒ a = b = 0 |
| 2 · Nghiệm là hình | nghiệm của x³ = 2 là tam giác đều, của x⁴ = 2 là hình vuông | xoay bằng ω, lật bằng liên hợp; 8 chứ không phải 24 |
| 3 · Công thức phá đối xứng | √ là công tắc, ∛ là núm vặn | 6 → 3 → 1 (Cardano), 24 → 12 → 4 → 2 → 1 (Ferrari) |
| | bậc 5 kẹt ở 60 | khối 20 mặt xoay |
| 4 · Chứng minh bằng mắt (Arnold) | hệ số đi một vòng thì nghiệm đổi chỗ | 5 nghiệm nhảy múa |
| | căn thức chỉ nhớ "đã xoay bao nhiêu" nên vòng giao hoán tử đưa nó về chỗ cũ | √z đi nửa vòng; núm vặn A·B·A⁻¹·B⁻¹ |
| | với 5 nghiệm, giao hoán tử lồng mãi vẫn xáo trộn nghiệm | [C, D] lại là vòng xoay 3 nghiệm |
| Tổng kết | gấp đôi khối lập phương bất khả; trường Galois trong mã QR, CD, AES | |

## Dựng lại
```bash
pip install matplotlib numpy scipy pillow edge-tts
python3 scenes.py --work work            # toàn bộ video (giọng vi-VN-HoaiMyNeural)
python3 scenes.py --work work --list     # thời lượng từng cảnh
python3 scenes.py --work work --still dance_c:40   # xuất một khung hình để kiểm tra
```
- `scenes.py`: lời thoại và hàm vẽ của từng cảnh, đồng bộ với thời điểm từng câu.
- `../video_kit/`: bộ máy dựng chung. Gồm giọng đọc Edge TTS miễn phí, nhạc nền và chuông tự tổng hợp (không có bản quyền), vẽ khung hình song song, phụ đề và mục lục.
- `../video_kit/update_player.py`: cập nhật mục lục và phụ đề của `player/` sau mỗi lần dựng.

Bản 720p cho `player/` được tạo bằng lệnh:
```bash
ffmpeg -i Ly_thuyet_Galois.mp4 -vf scale=1280:720 -c:v libx264 -preset slow -crf 28 -tune animation -c:a aac -b:a 48k -ac 1 -sn -movflags +faststart player/galois.mp4
```
