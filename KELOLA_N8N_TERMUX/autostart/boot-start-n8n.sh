#!/data/data/com.termux/files/usr/bin/sh
# Dijalankan otomatis oleh aplikasi Termux:Boot setiap kali HP menyala
termux-wake-lock 2>/dev/null
sleep 20
/data/data/com.termux/files/usr/bin/start-n8n > "$HOME/.n8n-pusaka-sync/boot.log" 2>&1
exit 0
