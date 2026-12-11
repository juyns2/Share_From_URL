# Auto Wi-Fi GS25 – tự bấm "Kết nối Internet" khi Wi-Fi bị ngắt

Tool chạy nền trên điện thoại Android (qua app **Termux**). Cứ 15 giây nó kiểm tra mạng,
khi thấy Wi-Fi bắt vào trang đăng nhập thì nó tự mở trang đó và tự bấm nút
"Kết nối / Đồng ý / Connect" giống như bạn bấm tay.

## Cài đặt (làm 1 lần)

1. Cài **Termux** từ F-Droid (https://f-droid.org/packages/com.termux/) – bản trên CH Play đã cũ.
   (Tuỳ chọn: cài thêm **Termux:API** để nhận thông báo.)
2. Mở Termux, dán lần lượt:

```bash
pkg update -y && pkg install -y python curl
mkdir -p ~/auto_wifi && cd ~/auto_wifi
curl -LO https://raw.githubusercontent.com/juyns2/Share_From_URL/ccr-d8cbb04a-rve92t/auto_wifi/auto_wifi_login.py
curl -LO https://raw.githubusercontent.com/juyns2/Share_From_URL/ccr-d8cbb04a-rve92t/auto_wifi/run.sh
chmod +x run.sh
```

(Bước tải về cần có mạng – làm lúc Wi-Fi đang có Internet hoặc dùng 4G.)

## Chạy

```bash
~/auto_wifi/run.sh
```

Để Termux chạy, bấm nút Home để ra ngoài dùng máy bình thường. Muốn dừng: vào Termux bấm Ctrl+C
(hoặc kéo thanh thông báo Termux → Exit).

## Quan trọng để tool chạy ổn định

- **Tắt dữ liệu di động (4G)** khi dùng Wi-Fi GS25. Nếu bật 4G, khi Wi-Fi mất mạng Android sẽ
  chuyển sang 4G và tool không "nhìn thấy" trang đăng nhập Wi-Fi.
- Cài đặt → Ứng dụng → Termux → Pin → chọn **Không hạn chế / Không tối ưu hoá**,
  nếu không máy sẽ tắt Termux khi tắt màn hình.
- Khi Android hiện thông báo "Đăng nhập vào mạng Wi-Fi", có thể bỏ qua – tool sẽ tự làm.

## Tuỳ chọn

| Lệnh | Ý nghĩa |
|---|---|
| `run.sh --interval 10` | Kiểm tra mỗi 10 giây |
| `run.sh --debug` | Lưu HTML các trang đăng nhập vào `~/auto_wifi/debug_pages/` |
| `run.sh --login-url URL --login-data 'a=1&b=2'` | Gửi thẳng 1 yêu cầu đăng nhập cố định (nếu đã biết) |

## Nếu tool không tự bấm được

Trang đăng nhập GS25 có thể dùng JavaScript phức tạp. Khi đó:
1. Chạy `~/auto_wifi/run.sh --debug` lúc đang bị mất mạng.
2. Gửi các file trong `~/auto_wifi/debug_pages/` và file log `~/auto_wifi.log` cho người hỗ trợ
   để chỉnh tool đúng theo trang của GS25.

> iPhone không chạy được tool nền kiểu này – tool chỉ dành cho Android.
