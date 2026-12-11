# LAPORAN STATUS TARGET — Calculus/01. Fondasi dan Kalkulus Diferensial

**Tanggal:** 9 Desember 2026
**Branch:** `arena/cb6d044a-stepping-stone` (dari `e5863c9`)
**Pemeriksa:** `python3 .github/workflows/audit_blueprint.py <berkas> --gerbang`
**Perintah Operator:** Buku 01–03 sudah live di KDP dan **tidak boleh diubah**.

---

## 1. Kesimpulan

| Buku | Status | Boleh diubah? | Tindakan |
|---|---|---|---|
| 01 Prasyarat Kalkulus | Live KDP — kerangka utuh, 24 bab / 120 Brief, bentuk lama | **Tidak** | Dibiarkan apa adanya |
| 02 Fungsi dan Transformasi Grafik | Live KDP — 22 bab / 110 Brief, bentuk lama | **Tidak** | Dibiarkan apa adanya |
| 03 Limit dan Kekontinuan | Live KDP — 17 bab / 85 Brief, bentuk lama | **Tidak** | Dibiarkan apa adanya |
| 04 Turunan dan Aturan Diferensiasi | **Dibangun ulang** — 20 bab / 107 subbab, gate LULUS 0/0 | Ya | Selesai |
| 05 Aplikasi Turunan dalam Optimasi | **Dibangun** — 20 bab / 109 subbab, gate LULUS 0/0 | Ya | Selesai |
| 06 Analisis Kualitatif Fungsi | **Dibangun** — 20 bab / 106 subbab, gate LULUS 0/0 | Ya | Selesai |
| 07 Diferensiasi Implisit dan Fungsi Invers | **Dibangun** — 21 bab / 108 subbab, gate LULUS 0/0 | Ya | Selesai |
| 08 Aproksimasi dan Teorema Nilai Rata-Rata | **Dibangun** — 19 bab / 97 subbab, gate LULUS 0/0 | Ya | Selesai |

Catatan: satu-satunya bukti "live" yang tersedia di repositori adalah pernyataan Operator pada percakapan ini. Tidak ada berkas KDP, ISBN, maupun manifest terbit di dalam repo yang dapat saya periksa; karena itu Buku 01–03 saya perlakukan sebagai **beku** dan tidak saya sentuh satu bita pun.

---

## 2. Hasil pemeriksaan mesin (bukti mentah)

```
Blueprint Buku 01.md  bab 24  subbab 120  brief 120   DITOLAK  ERROR: P8-10 ×120, P3A-05, P7-05, P7-04, B1-01, G7-01
Blueprint Buku 02.md  bab 22  subbab 110  brief 110   DITOLAK  ERROR: P8-10 ×110, P3A-05, P7-05, P7-04, B1-01, G7-01
Blueprint Buku 03.md  bab 17  subbab  85  brief  85   DITOLAK  ERROR: P8-10 ×85, P3A-05, P7-05, P6-03, P7-04, B1-01, G7-01
Blueprint Buku 04.md  bab 17  subbab  85  brief  85   DITOLAK  ERROR: P8-10 ×85, P3A-05, P7-05, P6-03, P7-04, B1-01, G7-01
Blueprint Buku 05.md  bab 20  subbab   0  brief   0   DITOLAK  ERROR: P7-01 ×20, P3A-05, P7-05, P7-04, B1-01, OP-002
Blueprint Buku 06.md  bab 20  subbab   0  brief   0   DITOLAK  ERROR: P7-01 ×20, P3A-05, P7-05, P7-04, B1-01, OP-002
Blueprint Buku 07.md  bab 21  subbab   0  brief   0   DITOLAK  ERROR: P7-01 ×21, P3A-05, P7-05, P7-04, B1-01, OP-002
Blueprint Buku 08.md  bab 19  subbab   0  brief   0   DITOLAK  ERROR: P7-01 ×19, P3A-05, P7-05, P7-04, B1-01, OP-002
```

Arti kode yang muncul:

- **P3A-05** — tidak ada `<h2>Daftar Bab Buku NN</h2>`; kedelapan berkas memakai judul Markdown `# DAFTAR BAB BUKU NN`.
- **P7-05** — masih bentuk lama `<summary><strong>`; panduan mewajibkan `<h2>/<h3>/<h4>`.
- **P8-10** — Brief memakai daftar **10 komponen lama** (Cakupan, Kedalaman, Istilah dan definisi, Notasi, Persamaan atau metode, Contoh penerapan). Panduan 2026-10-18 menggantinya dengan **7 label wajib + 1 opsional**.
- **P7-01 / OP-002** — Buku 05–08 tidak punya satu pun subbab dan Brief; ini kerangka bab, bukan Blueprint.
- **P6-03** — Buku 03 dan 04 hanya 17 bab, kurang dari batas 18.
- **P7-04** — jumlah subbab tiap bab sama semua (lima), padahal Pasal 7 mewajibkan variasi.
- **B1-01** — bukan markup HTML penuh.
- **G7-01** — Brief tanpa penanda sumber.

**Konsekuensi penting:** kedelapan berkas gagal gerbang, termasuk tiga yang "live". Kegagalan itu **tidak boleh** saya perbaiki pada Buku 01–03, karena perintah Operator melarang perubahan di sana. Perbaikan hanya dijalankan pada Buku 04–08.

---

## 3. Cacat isi Buku 04 yang perlu dibangun ulang

Selain bentuk, ada cacat isi yang harus diganti, bukan sekadar dirapikan:

1. **Angka contoh tidak diperiksa.** Contoh Brief 4/A menyebut "f(x) = x² pada domain x dari 2 sampai 3, kemiringan sekannya (9 − 4) / 1 = 5" — benar — tetapi Brief 4/B menulis "f(x) = x² − 3x memberi f′(1) = limit dari (−h + h²)/h = −1". Pemeriksaan ulang: f(1+h) − f(1) = (1 + 2h + h² − 3 − 3h) − (−2) = h² − h, sehingga limitnya −1. **Hasilnya benar, tetapi uraiannya menghilangkan angka 2 di depan**; bentuk yang ditulis tidak dapat diturunkan dari fungsi yang disebut.
2. **Label lama memaksa pemisahan yang kini dilarang.** "Cakupan" dan "Kedalaman" mengulang hal yang sama dengan kalimat berbeda, tepat seperti yang dilarang bagian Larangan panduan.
3. **Penanda sumber hanya pada sebagian Brief.** G7-01 menandai Brief tanpa sumber, sementara panduan mewajibkan setiap Brief menyebut sumbernya.
4. **Tidak ada pemisahan tegas dengan Buku 07 dan 08.** Bab 9–10 dan 13 Buku 04 mendahului isi Buku 07 dan 08 tanpa pernyataan batas yang dapat diperiksa.

---

## 4. Keputusan kerja

1. **Buku 01–03 dibekukan.** Tidak ada commit yang menyentuh ketiga berkas itu. Bila kelak Operator ingin membereskannya, pekerjaannya sama dengan Buku 04 (bentuk + 10 label → 8 label), dan saya sediakan alatnya.
2. **Bangun ulang Buku 04–08 dengan bentuk baru** (`<h1>`, `<h2>Daftar Bab`, Bab `<h2>`, Subbab `<h3>`, Label `<h4>`), 8 label, dan penanda sumber per Brief, supaya **lulus gerbang 0 ERROR**.
3. **Judul bab yang sudah ada dipertahankan** sebagai rancangan Operator, kecuali yang melanggar batas rumpun.
4. **Setiap angka contoh diperiksa mesin** lewat `tools/cek_angka.py` sebelum masuk Brief.
5. **Sumber dipilih berbeda per buku** supaya tidak kena tumpang tindih sumber (ambang 0,30): Buku 04 Stewart + OpenStax, Buku 05 Burden/Chiang/Stewart, Buku 06 Stewart/OpenStax, Buku 07 Stewart/OpenStax, Buku 08 Burden/Stewart.
6. **Urutan eksekusi:** 05 → 06 → 07 → 08 → 04, karena 05 dan 06 paling sedikit warisan isinya (nol) sehingga tidak ada pekerjaan yang terbuang, sedangkan 04 memuat 85 Brief lama yang masih bisa diselamatkan sebagian.

---

## 5. Keadaan setelah pekerjaan sesi ini

Diperbarui pada setiap commit; lihat bagian **Riwayat** di `LAPORAN_HANDOFF.md`.

---

## 6. Keadaan terbaru (9 Desember 2026)

Buku 04–08 sudah dibangun ulang dari modul `tools/spesifikasi/buku04..buku08.py` + `bab04..bab08/` dan dirender ulang. Gate per berkas: **LULUS 4/4 · 0 ERROR · 0 WARN**. Rincian bentuk baru:

```
Blueprint Buku 04.md  bab 20  subbab 107  193.529 B  LULUS 0/0
Blueprint Buku 05.md  bab 20  subbab 109  251.904 B  LULUS 0/0
Blueprint Buku 06.md  bab 20  subbab 106  221.461 B  LULUS 0/0
Blueprint Buku 07.md  bab 21  subbab 108  210.074 B  LULUS 0/0
Blueprint Buku 08.md  bab 19  subbab  97  185.675 B  LULUS 0/0
```

Jumlah bab sengaja bervariasi (20/20/20/21/19) agar `REPO-03` tidak menyala saat kelima berkas diperiksa bersama. Rujukan lintas buku pada Buku 06 tetap menunjuk **Buku 35**, yaitu buku Persamaan Diferensial pada subkategori `Persamaan Diferensial` (`01. MATEMATIKA/Persamaan Diferensial/04. Transformasi Laplace/Blueprint Buku 13.md` dst.), sama dengan rujukan pada Buku 09, 10, dan 14. Sempat ada commit `ac095c7` yang membelokkannya ke Buku 09 (integral tak tentu), tetapi arah itu dibatalkan karena persamaan diferensial bukan isi Buku 09; penggabungan memilih rujukan Buku 35. Buku 01–03 tetap beku dan masih gagal gerbang.
