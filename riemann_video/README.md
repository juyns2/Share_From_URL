# Video: Giả thuyết Riemann bằng hình ảnh, vì sao mọi thứ nằm trên đường ½?

`Gia_thuyet_Riemann.mp4` là video hình động 1080p, dài khoảng 10 phút, có thuyết minh và phụ đề tiếng Việt (bản rời: `Gia_thuyet_Riemann.srt`). Bản 720p để xem trên điện thoại nằm trong `player/`.

Mọi đường cong và con số trong video đều được **tính thật** bằng `mpmath` và `numpy`, trong file `data.py`: các không điểm, ζ(½ + it), Z(t), ψ(x) đến 10⁶ và số vòng quấn.

| Phần | Ý chính | Hình động |
|---|---|---|
| 1 · Số nguyên tố | Euclid: 2·3·5·7 + 1 = 211 dư 1 khi chia mỗi số trong danh sách. Lưu ý: 30031 = 59 × 509 không phải số nguyên tố, nhưng ước của nó là số nguyên tố mới | |
| | Gauss: cứ ~ln x số có một số nguyên tố | cầu thang π(x) ôm sát Li(x) |
| | Euler: tổng 1/n = tích theo số nguyên tố; chuỗi điều hòa → ∞ nên có vô hạn số nguyên tố | chọn ¼ và ⅓ ra 1/12; các nhóm thanh "> ½" |
| 2 · Các điểm không | ζ(½ + it) đi qua gốc tọa độ tại 14.13, 21.02, …; đường σ = 0.75 không bao giờ chạm gốc | đường cong ζ vẽ dần |
| | mỗi điểm không là một con sóng; cộng 100 sóng ra đúng cầu thang số nguyên tố | công thức hiện của Riemann |
| 3 · Vì sao là ½ | sóng cỡ √x, như độ lệch khi tung đồng xu công bằng; (ψ(x) − x)/√x nằm trong ±1 đến 10⁶ | bước ngẫu nhiên và dải ±2√n |
| | tấm gương ζ(s) ↔ ζ(1 − s) | điểm không lệch đường kéo theo bộ 4 điểm |
| 4 · Kiểm chứng | xoay ζ thành số thực Z(t) rồi đếm đổi dấu: 10 lần đến t = 50 | |
| | "dắt chó quanh cây": số vòng quấn đếm mọi điểm không trong vùng. 6 vòng = 6 lần đổi dấu, nên tất cả nằm trên đường (phương pháp Turing) | |
| Tổng kết | kỷ lục 10¹³ điểm không; số nguyên tố 300 chữ số cho RSA | |

## Dựng lại
```bash
pip install matplotlib numpy scipy pillow mpmath edge-tts
python3 data.py                     # tính và lưu đệm số liệu (.cache/)
python3 scenes.py --work work       # dựng video
```
