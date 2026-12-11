#!/data/data/com.termux/files/usr/bin/bash
# Cài đặt + chạy luôn tool tự kết nối Wi-Fi (Termux)
set -e
BASE=https://raw.githubusercontent.com/juyns2/Share_From_URL/ccr-d8cbb04a-rve92t/auto_wifi
echo ">> Đang cài Python..."
yes | pkg update -y >/dev/null 2>&1 || true
pkg install -y python curl >/dev/null
mkdir -p ~/auto_wifi && cd ~/auto_wifi
echo ">> Đang tải tool..."
curl -fsSLO $BASE/auto_wifi_login.py
curl -fsSLO $BASE/run.sh
chmod +x run.sh auto_wifi_login.py
# Lệnh tắt: gõ "autowifi" để chạy lại lần sau
grep -q "alias autowifi=" ~/.bashrc 2>/dev/null || echo "alias autowifi='~/auto_wifi/run.sh'" >> ~/.bashrc
# Tự chạy khi khởi động máy nếu có cài app Termux:Boot
mkdir -p ~/.termux/boot
printf '#!/data/data/com.termux/files/usr/bin/sh\n~/auto_wifi/run.sh >/dev/null 2>&1\n' > ~/.termux/boot/autowifi.sh
chmod +x ~/.termux/boot/autowifi.sh
echo ">> Cài xong! Tool bắt đầu chạy (lần sau chỉ cần gõ: autowifi)"
echo ">> Nhớ: TẮT 4G và cho Termux chạy pin 'Không hạn chế'."
exec ~/auto_wifi/run.sh
