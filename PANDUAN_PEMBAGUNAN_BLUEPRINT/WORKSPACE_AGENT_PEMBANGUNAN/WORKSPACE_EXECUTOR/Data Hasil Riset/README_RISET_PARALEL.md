# INDEKS RISET PARALEL — BLUEPRINT MATEMATIKA (01. MATEMATIKA)

**Tanggal:** 2026-10-19  
**Executor:** Arena Agent `arena/b05be8bf-panduan-kerja-arena-agent`  
**Lokasi:** `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/Data Hasil Riset/`  
**Total:** 14 cabang • 500 buku • 92 rumpun (sinkron dengan blueprint existing)  
**Level kunci:** S1 GLOBAL (KDP EN + Google Play ID/EN) — aturan Operator: setiap fakta Brief wajib bertanda sumber S1-Sn atau `[PERLU VERIFIKASI]`

## Aturan aktif Operator — riset dahulu, pembangunan menunggu persetujuan

Aturan ini menjadi acuan alur kerja; bagian indeks/draf lama di bawah dipertahankan sebagai riwayat, bukan bukti seluruh sumber sudah dibaca atau izin membangun.

1. **Riset materi terlebih dahulu.** Cari pembahasan yang menarik, unik dan layak masuk naskah, secara spesifik sesuai rumpun target dan batas asli setiap buku. Jangan sekadar mengumpulkan tautan atau daftar topik umum.
2. **Kumpulkan sebelum membangun.** Riset beberapa topik/buku dalam rumpun yang ditugaskan secara bersamaan; pisahkan catatan tiap buku dan tandai keterkaitan serta batasnya agar tidak tumpang tindih.
3. **Simpan hanya yang penting dan layak.** Catat hasil di `Data Hasil Riset/`, singkat, rapi, terstruktur dan mudah dicari. Setiap butir memuat ID topik, alasan layak, fakta/metode inti, syarat/batas, ide contoh atau miskonsepsi, dan ID sumber. Tidak perlu menyalin sumber penuh.
4. **Jejak sumber harus jujur.** Simpan URL dan bagian yang benar-benar dibaca; bedakan fakta terverifikasi, ide contoh lokal, kandidat serta `[PERLU VERIFIKASI]`. Akses gagal atau indeks saja bukan verifikasi isi. Koreksi sumber yang salah dicatat agar tidak diwariskan ke Brief.
5. **Bangun dari catatan lokal setelah izin.** Ketika membangun Brief pada setiap Blueprint Buku, baca catatan riset yang sudah terkumpul; tidak perlu mengulang pencarian internet rutin per Sub Bab. Catatan harus cukup spesifik untuk dipakai langsung sebagai bekal tujuan, bahasan, notasi/metode, latihan, batas dan keterkaitan. Jika ada celah substantif, tandai dan minta persetujuan riset tambahan, bukan mengarang atau diam-diam memperluas riset.
6. **Gerbang berhenti wajib.** Selesai meriset dan mencatat, berhenti/istirahat dan tunggu persetujuan Operator untuk membangun Blueprint atau melanjutkan riset topik berikutnya. Selesai riset bukan otomatis izin membangun.
7. **Tidak mengunci rancangan terlalu dini.** Catatan riset bukan Blueprint/Brief, bukan penetapan Bab/Sub Bab final, dan bukan audit independen. Saat pembangunan diizinkan, struktur dan batas buku tetap mengikuti pedoman produksi; tujuh label inti Brief wajib, Kesalahan umum opsional.

### Penugasan Rumpun 07 — riset dicatat, menunggu keputusan

Operator menugaskan riset materi berkualitas untuk Buku 34–38: kode aljabar, RSA, kurva elips, kriptografi berbasis kisi dan algoritma simbolik. Pintu masuk: `RISET_CABANG_ALJABAR/RUMPUN_07_TERAPAN_KOMPUTASI/indeks_riset_r07.md`. Tersedia 15 kartu dalam catatan/JSON per buku, ledger 13 entri berkas dari enam proyek/karya dan 37 cek lokal terpilih.

Pembacaan selektif melalui GitHub API memakai Judson, SageMath, pyca/cryptography, lattice-estimator, mlkem-native dan metadata validasi NIST ACVP; bukan pencarian web umum. Riset memisahkan matematika toy dari keamanan produksi, raw RSA dari OAEP/PSS, ECDH dari autentikasi, Euclidean lattice dari kisi terurut Buku33, serta ML-KEM/FIPS203 dari label kandidat umum. Dokumen standar final/RFC dan bukti umum yang belum terbaca tetap `[PERLU VERIFIKASI]`. Tidak menjalankan Sage/pyca/ML-KEM/KAT/estimator atau audit keamanan. Blueprint/spec/pipeline produksi tidak diubah. Semua hasil wajib commit dan push ke branch sesi. **Berhenti setelah pencatatan; pembangunan dan riset lanjutan menunggu persetujuan.**

### Penugasan Rumpun 06 — riset dicatat, menunggu keputusan

Operator menugaskan riset materi berkualitas untuk Buku 28–33: semigrup/monoid, multilinear/tensor, Lie, representasi grup finite, Boolean dan kisi. Pintu masuk: `RISET_CABANG_ALJABAR/RUMPUN_06_ALJABAR_KHUSUS/indeks_riset_r06.md`. Tersedia 18 kartu topik dalam catatan per buku dan JSON, ledger 9 entri sumber dari empat proyek/karya serta 27 cek lokal terpilih.

Pembacaan selektif melalui GitHub API menggunakan upstream SageMath/GAP, Judson dan Stacks; bukan penelusuran web umum atau jaminan mutu dari platform. Tidak menjalankan Sage/GAP/Lean. Catatan memisahkan bukti yang dibaca, derivasi lokal dan celah: terutama triangulasi teori Lie, Maschke serta orthogonality karakter umum. Kesalahan komposisi/map tensor dan baris join pada bukti Boolean sumber dicatat sempit, bukan audit seluruh karya. Blueprint/spec/pipeline produksi tidak diubah. Semua hasil wajib commit dan push ke branch sesi. **Berhenti setelah pencatatan; pembangunan dan riset lanjutan menunggu persetujuan.**

### Penugasan Rumpun 05 — riset dicatat, menunggu keputusan

Operator menugaskan riset materi berkualitas untuk Buku 23–27: module, Noetherian/dekomposisi primer, lokalisasi/Spec, homologi module dan geometri aljabar afin. Pintu masuk: `RISET_CABANG_ALJABAR/RUMPUN_05_MODUL_KOMUTATIF_GEOMETRI_ALJABAR/indeks_riset_r05.md`.

Pembacaan daring selektif menggunakan upstream The Stacks Project serta dokumentasi resmi Macaulay2; identitas karya/proyek diperiksa, bukan mengandalkan GitHub sebagai jaminan mutu. Tidak menjalankan M2. Catatan memisahkan level S1/pengayaan, prima versus primer, arah Ext yang benar dan embedded primes; bukti umum yang belum terbaca tetap celah. Blueprint/spec/pipeline produksi tidak diubah. Semua hasil wajib commit dan push ke branch sesi. **Berhenti setelah pencatatan; pembangunan dan riset lanjutan menunggu persetujuan.**

### Penugasan Rumpun 04 — riset dicatat, menunggu keputusan

Operator menugaskan riset materi untuk Rumpun 04 Gelanggang, Lapangan & Galois (Buku 17–22). Pintu masuk: `RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS/indeks_riset_r04.md`; tersedia catatan per buku, JSON bekal, ledger lingkup baca serta cek contoh eksak terpilih. Sumber teori Judson dibaca selektif, ditambah dokumentasi resmi SageMath untuk pembanding finite fields; Sage tidak dijalankan.

Tidak ada Blueprint/spec/pipeline produksi yang diubah. Konvensi identitas/subring, normalisasi gcd, syarat Galois dan batas implikasi solvabilitas dicatat untuk mencegah klaim terlalu kuat. Celah bukti dan triangulasi ditulis eksplisit, bukan dianggap selesai karena contoh lolos. Semua catatan wajib commit dan push ke branch sesi. **Berhenti setelah pencatatan; pembangunan maupun riset lanjutan menunggu persetujuan Operator.**

### Penugasan Rumpun 03 — Brief dibangun, menunggu audit independen

Operator telah mengotorisasi pembangunan dan kemudian meminta diselesaikan. Seluruh Buku 12–16 kini dibangun melalui pipeline R03 terpisah, tanpa mengubah validator R02. Status aktif, target, hasil cek dan reproduksi: `../README_STATUS_R03.md`, terutama bagian Hasil terukur serta Reproduksi. Instruksi audit berada di `RISET_CABANG_ALJABAR/RUMPUN_03_TEORI_GRUP/instruksi_audit_r03.md`. Pembangunan bukan audit independen; tidak merge PR #17 atau otomatis membangun rumpun lain.

#### Riwayat riset Rumpun 03 (sebelum izin pembangunan)

Operator menugaskan riset beberapa materi berkualitas untuk Rumpun 03 Teori Grup (Buku 12–16). Pintu masuk: `RISET_CABANG_ALJABAR/RUMPUN_03_TEORI_GRUP/indeks_riset_r03.md`; catatan dipisah per buku, disertai JSON terstruktur, ledger URL/lingkup baca serta validator contoh lokal.

Riset ini tidak mengubah Blueprint atau mengotorisasi pembangunan. Sumber primer upstream buku ajar Judson dibaca selektif lewat GitHub setelah akses HTML gagal; beberapa bab dari satu karya tidak dipresentasikan sebagai sumber independen. Celah CFSG menyeluruh, bukti dekomposisi/keunikan dan triangulasi sumber dicatat eksplisit. Semua catatan wajib commit dan push ke branch sesi, tidak hanya tersimpan lokal. **Berhenti setelah pencatatan; tunggu keputusan Operator.**

### Riwayat penugasan Rumpun 02

Riset Buku 10 dan Buku 11 dalam satu putaran. Simpan pada `RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/`; pintu masuk `indeks_riset_buku_10_11.md`. Putaran riset tersebut tidak mengubah target. Operator kemudian menyetujui pembangunan Buku 10–11 untuk melengkapi Rumpun 02; pembangunan kini selesai diuji lokal. Tindak lanjut aktif: `RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER/instruksi_audit_seluruh_r02.md`. Jangan memulai riset rumpun lain tanpa instruksi. Aturan riset dahulu tetap berlaku bagi penugasan berikutnya.

---

## Arsip indeks dan pola riset awal



## 1. Daftar 14 Cabang — Status Riset

| # | Cabang | Folder Riset | Buku | Rumpun | Sumber | Status |
|---|--------|--------------|------|--------|--------|--------|
| 1 | Aljabar | `RISET_CABANG_ALJABAR/` | 38 | 7 | S1-S7 | ✅ draf-v1 2026-10-19 |
| 2 | Aritmatika | `RISET_CABANG_ARITMATIKA/` | 42 | 9 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 3 | Calculus | `RISET_CABANG_CALCULUS/` | 40 | 6 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 4 | Geometri | `RISET_CABANG_GEOMETRI/` | 30 | 7 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 5 | Logika Matematika | `RISET_CABANG_LOGIKA_MATEMATIKA/` | 34 | 6 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 6 | Matematika Diskrit | `RISET_CABANG_MATEMATIKA_DISKRIT/` | 35 | 6 | S1-S4 | ✅ draf-v1 2026-10-19 |
| 7 | Matematika Keuangan | `RISET_CABANG_MATEMATIKA_KEUANGAN/` | 30 | 6 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 8 | Matematika Terapan | `RISET_CABANG_MATEMATIKA_TERAPAN/` | 40 | 6 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 9 | Persamaan Diferensial | `RISET_CABANG_PERSAMAAN_DIFERENSIAL/` | 41 | 9 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 10 | **Probabilitas** | `RISET_CABANG_PROBABILITAS/` | 33 | 6 | S1-S12 | ✅ draf-v3 FINAL (existing) |
| 11 | **Statistika** | `RISET_CABANG_STATISTIKA/` | 36 | 8 | S1-S10 | ✅ draf-v2 FINAL (existing) |
| 12 | Teori Bilangan | `RISET_CABANG_TEORI_BILANGAN/` | 39 | 8 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 13 | Topologi | `RISET_CABANG_TOPOLOGI/` | 38 | 8 | S1-S5 | ✅ draf-v1 2026-10-19 |
| 14 | Trigonometri | `RISET_CABANG_TRIGONOMETRI/` | 24 | 5 | S1-S5 | ✅ draf-v1 2026-10-19 |

> Dua cabang existing (Probabilitas & Statistika) dipertahankan utuh sebagai referensi; 12 cabang baru dibangun paralel dengan struktur identik.

---

## 2. Struktur Setiap Folder Riset (seragam)

Setiap `RISET_CABANG_*` memuat 2 berkas:

1. **`catatan_riset_*.md`** — ringkasan 1 halaman: posisi cabang, miskonsepsi per rumpun, peta rumpun, batas, celah, tindak lanjut Brief.
2. **`data_brief_*.json`** — data terstruktur untuk generator Brief, dengan skema:
   - `meta` (cabang, folder_tujuan, tanggal, level_kunci, posisi, aturan_operator, revisi)
   - `sumber[]` (S1-Sn dengan url + ambilan)
   - `peta_rumpun[]` (rumpun + rentang NN)
   - `daftar_buku[]` (nn, rumpun, judul real dari blueprint, fokus, jejak_sumber)
   - `batas_antar_cabang[]` (arah + ketentuan saling menunjuk tanpa duplikasi)
   - `terminologi_pilihan[]` (istilah baku konsisten)
   - `data_brief_per_rumpun[]` (fakta_kunci 2-3, kesalahan_umum 1-2, aplikasi 1-2 per rumpun)
   - `celah_opsional[]` (topik di luar lock S1)

**Daftar buku = judul aktual dari `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/*/Blueprint Buku *.md`** — bukan karangan, sudah sinkron via script `generate_riset.py`.

---

## 3. Prinsip Riset Paralel (singkat, jelas, terstruktur, actionable)

**Singkat:** Hanya fakta kunci & miskonsepsi khas yang berdampak langsung ke Brief (3 fakta + 2 kesalahan per rumpun). Tidak ada narasi panjang.

**Jelas:** Setiap fakta bisa dilacak ke S1-Sn di JSON; jika belum tervalidasi, tulis `[PERLU VERIFIKASI]` jangan klaim.

**Terstruktur:** Mengikuti urutan Pasal 8 — Tuju­an → Poin bahasan → Definisi & notasi → Rumus & prosedur → Contoh & latihan → Batas & asumsi → Keterkaitan → (Kesalahan umum bila ada).

**Bisa ditindaklanjuti:** Executor langsung pakai:
- `fakta_kunci` → isi Poin bahasan / Definisi & notasi / Rumus & prosedur
- `kesalahan_umum` → isi label Kedelapan (Kesalahan umum) + jebakan di Contoh & latihan
- `aplikasi` → konteks nyata untuk Contoh & latihan (hindari generik)
- `batas_antar_cabang` → isi Batas & asumsi (agar tidak tumpang tindih)
- `terminologi_pilihan` → jaga konsistensi istilah di seluruh buku

---

## 4. Validasi & Sinkronisasi

- **Sumber:** 5–12 sumber per cabang, gabungan kurikulum ID (UI, ITB, UGM, ITS, UPI) + global (MIT OCW, Khan, Stewart, Hatcher, AATA, SOA).
- **Jumlah buku/rumpun:** Validasi via `find BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA -name "Blueprint Buku*.md" | wc -l` → **500** (cocok dengan total JSON).
- **Judul buku:** Diekstrak otomatis dari `# Judul` pada blueprint existing (skrip `python3 /tmp/generate_riset.py`), sehingga tidak ada judul fiktif.
- **Audit-ready:** Semua angka (rataan, total) berasal dari keluaran perkakas, bukan perkiraan (Pasal 39 D.7).

---

## 5. Tindak Lanjut untuk Membangun Brief

1. **Per subbab:** Buka `data_brief_*.json` → `data_brief_per_rumpun` sesuai rumpun → pilih 1–2 fakta_kunci + 1 kesalahan_umum → tulis ke tujuh label inti Brief; Kesalahan umum opsional.
2. **Per buku:** Cek `peta_rumpun` untuk NN dan `daftar_buku` untuk konteks prasyarat & jalur inti.
3. **Per cabang:** Cek `batas_antar_cabang` agar tidak duplikasi cabang tetangga (mis. Aljabar vs Aritmatika vs Teori Bilangan).
4. **Celah:** Jika butuh perluasan S2, lihat `celah_opsional` — jangan dimasukkan ke lock S1 tanpa izin Operator.

---

## 6. Arsip Perintah Generator Awal

Catatan: skrip `/tmp/generate_riset.py` bersifat sementara/historis, bukan prasyarat atau sumber kebenaran riset aktif. Jangan menjalankannya untuk menimpa catatan terarah.

```bash
python3 /tmp/generate_riset.py
# atau
python3 -m blueprint_tools export <target> --buku N  # untuk spec JSON bila diperlukan
```

Folder kerja: `PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_EXECUTOR/`

---

**Siap diaudit.** Menunggu instruksi Operator untuk masuk ke fase pembangunan Brief per subbab (18–24 bab/buku, 5–7 subbab/bab, 1 Brief/subbab — Pasal 6-8).
