#!/data/data/com.termux/files/usr/bin/bash
# Chạy tool tự kết nối Wi-Fi trên Termux, giữ máy không "ngủ" làm dừng tool
cd "$(dirname "$0")"
command -v termux-wake-lock >/dev/null && termux-wake-lock
exec python auto_wifi_login.py --log "$HOME/auto_wifi.log" "$@"
