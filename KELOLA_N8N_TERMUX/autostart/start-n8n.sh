#!/data/data/com.termux/files/usr/bin/sh
# ============================================================
#  start-n8n  --  Pusaka Media ID  (Otonom 24/7)
#  Menyalakan: n8n (:5678) + mesin lokal (:5688) + watchdog
#  Idempoten & aman dipanggil berulang kali.
# ============================================================
ENGINE_DIR="$HOME/.n8n-pusaka-sync"
PIDN="$ENGINE_DIR/n8n.pid"
PIDE="$ENGINE_DIR/engine.pid"
PIDW="$ENGINE_DIR/watchdog.pid"

termux-wake-lock 2>/dev/null || true

# ---------- 1) Mesin lokal / Pusaka Local Engine (:5688) ----------
engine_siap()   { curl -sf --max-time 5 http://127.0.0.1:5688/health >/dev/null 2>&1; }
engine_proses() { [ -f "$PIDE" ] && kill -0 "$(cat "$PIDE" 2>/dev/null)" 2>/dev/null; }
if ! engine_siap && ! engine_proses; then
  setsid python3 "$ENGINE_DIR/pusaka_local_engine.py" >> "$ENGINE_DIR/engine.log" 2>&1 &
  sleep 3
  pgrep -f pusaka_local_engine.py 2>/dev/null | head -1 > "$PIDE"
  echo "$(date '+%F %T') [start-n8n] mesin lokal dihidupkan (pid $(cat $PIDE 2>/dev/null))" >> "$ENGINE_DIR/engine.log"
fi

# ---------- 2) n8n (:5678) ----------
n8n_siap()   { curl -sf --max-time 6 http://127.0.0.1:5678/healthz >/dev/null 2>&1; }
n8n_proses() { [ -f "$PIDN" ] && kill -0 "$(cat "$PIDN" 2>/dev/null)" 2>/dev/null; }
if ! n8n_siap; then
  if ! n8n_proses; then
    setsid proot-distro login ubuntu --shared-tmp -- /bin/bash -lc \
      'exec n8n start >> /root/n8n.log 2>&1' >> "$ENGINE_DIR/n8n.log" 2>&1 &
    echo $! > "$PIDN"
    echo "$(date '+%F %T') [start-n8n] n8n dihidupkan (pid $(cat $PIDN))" >> "$ENGINE_DIR/engine.log"
  fi
fi

# ---------- 3) Watchdog penjaga ----------
watchdog_hidup() { [ -f "$PIDW" ] && kill -0 "$(cat "$PIDW" 2>/dev/null)" 2>/dev/null; }
if ! watchdog_hidup; then
  setsid sh "$ENGINE_DIR/watchdog_n8n.sh" >> "$ENGINE_DIR/watchdog.log" 2>&1 &
  echo $! > "$PIDW"
  echo "$(date '+%F %T') [start-n8n] watchdog dihidupkan (pid $(cat $PIDW))" >> "$ENGINE_DIR/watchdog.log"
fi

echo "start-n8n selesai | n8n: http://localhost:5678 | form: http://localhost:5678/form/pabrik-buku"
exit 0
