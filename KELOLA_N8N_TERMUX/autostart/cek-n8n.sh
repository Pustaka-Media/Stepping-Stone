#!/data/data/com.termux/files/usr/bin/sh
# ============================================================
#  cek-n8n  --  Pusaka Media ID
#  Periksa kesehatan Pabrik Buku langsung dari HP, tanpa Arena.
# ============================================================
ENGINE_DIR="$HOME/.n8n-pusaka-sync"

echo "=== STATUS PABRIK BUKU (Pusaka Media ID) ==="

if curl -sf --max-time 8 http://127.0.0.1:5678/healthz >/dev/null 2>&1; then
  echo "n8n           : HIDUP   -> http://localhost:5678"
else
  echo "n8n           : MATI    -> ketik: start-n8n"
fi

if curl -sf --max-time 8 http://127.0.0.1:5688/health >/dev/null 2>&1; then
  echo "Mesin lokal   : HIDUP   -> http://127.0.0.1:5688"
else
  echo "Mesin lokal   : MATI    -> ketik: start-n8n"
fi

if [ -f "$ENGINE_DIR/watchdog.pid" ] && kill -0 "$(cat "$ENGINE_DIR/watchdog.pid" 2>/dev/null)" 2>/dev/null; then
  echo "Watchdog      : HIDUP   -> pid $(cat "$ENGINE_DIR/watchdog.pid")"
else
  echo "Watchdog      : MATI    -> ketik: start-n8n"
fi

if [ -d /data/data/com.termux.boot ]; then
  echo "Termux:Boot   : TERPASANG (n8n ikut nyala setiap HP restart)"
else
  echo "Termux:Boot   : BELUM    -> pasang 'Termux:Boot' dari F-Droid agar n8n nyala otomatis saat HP restart"
fi

echo "Form produksi : http://localhost:5678/form/pabrik-buku"
echo "Log watchdog  : tail -f $ENGINE_DIR/watchdog.log"
echo "==========================================="
exit 0
