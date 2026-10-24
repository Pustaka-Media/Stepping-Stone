#!/data/data/com.termux/files/usr/bin/sh
# ============================================================
#  watchdog_n8n.sh -- penjaga n8n + mesin lokal 24/7 (cek tiap 45 dtk)
# ============================================================
ENGINE_DIR="$HOME/.n8n-pusaka-sync"
PIDN="$ENGINE_DIR/n8n.pid"
PIDE="$ENGINE_DIR/engine.pid"
LOGW="$ENGINE_DIR/watchdog.log"

n8n_siap()      { curl -sf --max-time 8 http://127.0.0.1:5678/healthz >/dev/null 2>&1; }
n8n_proses()    { [ -f "$PIDN" ] && kill -0 "$(cat "$PIDN" 2>/dev/null)" 2>/dev/null; }
engine_siap()   { curl -sf --max-time 5 http://127.0.0.1:5688/health >/dev/null 2>&1; }
engine_proses() { [ -f "$PIDE" ] && kill -0 "$(cat "$PIDE" 2>/dev/null)" 2>/dev/null; }

start_n8n() {
  setsid proot-distro login ubuntu --shared-tmp -- /bin/bash -lc \
    'exec n8n start >> /root/n8n.log 2>&1' >> "$ENGINE_DIR/n8n.log" 2>&1 &
  echo $! > "$PIDN"
  echo "$(date '+%F %T') [WATCHDOG] n8n dihidupkan ulang (pid $(cat $PIDN))" >> "$LOGW"
}
start_engine() {
  setsid python3 "$ENGINE_DIR/pusaka_local_engine.py" >> "$ENGINE_DIR/engine.log" 2>&1 &
  sleep 3
  pgrep -f pusaka_local_engine.py 2>/dev/null | head -1 > "$PIDE"
  echo "$(date '+%F %T') [WATCHDOG] mesin lokal dihidupkan ulang (pid $(cat $PIDE 2>/dev/null))" >> "$LOGW"
}

while true; do
  termux-wake-lock 2>/dev/null

  # --- n8n ---
  if ! n8n_siap; then
    if n8n_proses; then
      echo "$(date '+%F %T') [WATCHDOG] n8n masih booting (pid $(cat $PIDN)) -> tunggu" >> "$LOGW"
      sleep 45
    else
      echo "$(date '+%F %T') [WATCHDOG] n8n MATI -> hidupkan ulang" >> "$LOGW"
      start_n8n
      sleep 75
    fi
  fi

  # --- mesin lokal ---
  if ! engine_siap && ! engine_proses; then
    echo "$(date '+%F %T') [WATCHDOG] mesin lokal MATI -> hidupkan ulang" >> "$LOGW"
    start_engine
  fi

  sleep 45
done
