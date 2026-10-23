# Panduan Kendali Otomatis Termux & Mesin Produksi `n8n` Lokal via GitHub

Dokumen ini merupakan panduan resmi bagi **Arena Agent AI** (pada sesi percakapan mana pun di repositori `pusakamediaid-dotcom/Stepping-Stone`) serta **Operator** untuk memeriksa, mendiagnosis, memicu, dan memperbarui mesin produksi ebook otonom **`n8n` lokal di Termux Android** secara langsung melalui GitHub — **100% gratis (`Rp 0`), tanpa `n8n Cloud`, dan tanpa Google Drive untuk sinkronisasi sistem**.

---

## 1. Pembagian Peran Ekosistem

1. **GitHub (`pusakamediaid-dotcom/Stepping-Stone`) — Pusat Blueprint & Jalur Kendali Kilat:**
   - Menyimpan seluruh Blueprint Produksi Ebook (`BLUEPRINT_PRODUKSI_EBOOK/`), panduan tata kelola (`PANDUAN_PEMBAGUNAN_BLUEPRINT/`), serta alat kendali ini (`KELOLA_N8N_TERMUX/`).
   - Menyediakan jalur komunikasi tersembunyi berbasis Git References di luar cabang utama:
     - `refs/meta/termux-cmd` : Antrean perintah dari **Arena Agent AI $\rightarrow$ Termux**.
     - `refs/meta/termux-res` : Jawaban eksekusi dari **Termux $\rightarrow$ Arena Agent AI**.
     - `refs/meta/bridge-bin` : Salinan skrip daemon `konek-arena` untuk instalasi ulang cepat jika Operator mengganti perangkat.
   - Karena berada di ruang `refs/meta/*`, lalu lintas perintah **tidak pernah mengotori riwayat commit branch, tidak memicu notifikasi email, dan selesai dalam ~1,5 detik**.
2. **Termux Android Operator — Mesin Eksekusi Lokal Mandiri:**
   - Salinan lokal repositori tersimpan di `~/Stepping-Stone` (`/data/data/com.termux/files/home/Stepping-Stone`).
   - Server `n8n` berjalan mandiri di dalam `proot-distro` Ubuntu pada `http://127.0.0.1:5678` dengan database SQLite di `/data/data/com.termux/files/usr/var/lib/proot-distro/containers/ubuntu/rootfs/root/.n8n/database.sqlite`.
   - Workflow aktif utama: **`Mesin Buku Otonom V1 (Executor + Auditor -> Google Docs)`** (`ID: kcu1SebtD8IyoOr6`).
3. **Google Drive / Google Docs (`HASIL_PRODUKSI_EBOOK`) — Murni Gudang Naskah Jadi:**
   - Digunakan **khusus** untuk menyimpan hasil akhir naskah buku berformat Google Docs asli agar mudah diekspor Operator ke **`.epub`** (Google Play Books) atau **`.docx` / `.pdf`** (Paperback KDP).

---

## 2. Panduan Cepat untuk Operator (di HP Termux)

- **Saat ingin memproduksi buku sendiri (tanpa Arena):**
  Tidak perlu menyalakan jembatan. Cukup jalankan `n8n` seperti biasa, lalu buka formulir produksi di browser HP:
  `http://localhost:5678/form/pabrik-buku`
- **Saat ingin menghubungkan Termux dengan Arena Agent AI:**
  Buka Termux dan ketik **1 kata**:
  ```bash
  konek-arena
  ```
  *(Tekan `Ctrl + C` kapan saja setelah pekerjaan bersama Arena selesai.)*
- **Jika suatu hari ganti HP baru / instal ulang Termux dari nol:**
  Setelah login `gh auth login`, jalankan 1 baris pemasang ulang otomatis ini:
  ```bash
  gh api repos/pusakamediaid-dotcom/Stepping-Stone/git/ref/meta/bridge-bin --jq .object.url | xargs gh api -H "Accept: application/vnd.github.raw" > $PREFIX/bin/bridge-n8n && chmod +x $PREFIX/bin/bridge-n8n && ln -sf $PREFIX/bin/bridge-n8n $PREFIX/bin/konek-arena && konek-arena
  ```

---

## 3. Protokol Wajib untuk Arena Agent AI (di Sesi Mana Pun)

Ketika Operator meminta pemeriksaan, perbaikan error, atau pembaruan fitur pada `n8n` / Termux, **JANGAN meminta API Key di chat** dan **JANGAN menulis skrip jembatan dari nol**. Gunakan langsung CLI resmi `KELOLA_N8N_TERMUX/kelola_n8n.py`:

### A. Memeriksa Status Koneksi, Kesehatan `n8n`, Daftar Workflow, & Riwayat Eksekusi
```bash
python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py status
```
> Jika muncul pesan `TimeoutError`, beri tahu Operator secara singkat: *"Silakan ketik `konek-arena` di Termux dulu Bro agar saya bisa tersambung."*

### B. Memeriksa Detail Log Eksekusi / Diagnosis Error dari SQLite `n8n`
```bash
python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py logs --limit 5
python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py logs --exec-id 37
```

### C. Mengunduh, Mengedit, dan Meng-update Workflow `n8n` Secara Aman
1. Unduh JSON workflow aktif ke `/tmp/` (selalu di luar Git agar token kredensial di node HTTP tidak pernah ter-commit!):
   ```bash
   python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py get-workflow --id kcu1SebtD8IyoOr6 --out /tmp/wf.json
   ```
2. Modifikasi `/tmp/wf.json` sesuai kebutuhan, lalu dorong & aktifkan kembali ke `n8n` Termux:
   ```bash
   python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py push-workflow --id kcu1SebtD8IyoOr6 --file /tmp/wf.json
   rm -f /tmp/wf.json
   ```

### D. Menyinkronkan Clone `~/Stepping-Stone` di HP Operator & Memicu Uji Coba Bab
```bash
python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py sync-repo
python3 -B KELOLA_N8N_TERMUX/kelola_n8n.py test-bab --blueprint "Aljabar Elementer/Blueprint Buku 01.md" --mulai 1 --sampai 1
```

---

## 4. Aturan Keamanan Mutlak (Zero-Secret Policy)

1. **DILARANG KERAS** menyimpan API Key, OAuth Client Secret, Refresh Token, atau dump mentah `wf.json` ke dalam file yang dilacak Git (`.gitignore` di folder ini otomatis memblokir `*.json`, `*.log`, `*.sqlite`, dan `.env*`).
2. Selalu hapus file sementara di `/tmp/` setelah pembaruan workflow selesai.
3. Jaga kemurnian seluruh direktori lainnya di repositori (`BLUEPRINT_PRODUKSI_EBOOK/` dan `PANDUAN_PEMBAGUNAN_BLUEPRINT/`) sesuai konstitusi proyek.
