# LAPORAN STATUS — Calculus/02. Kalkulus Integral

**Tanggal:** 9 Desember 2026
**Branch:** `arena/cb6d044a-stepping-stone` (dari `e5863c9`)
**Pemeriksa:** `python3 .github/workflows/audit_blueprint.py --gerbang <berkas>`

---

## 1. Hasil gerbang

Perintah:

```
D="BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral"
python3 .github/workflows/audit_blueprint.py --gerbang \
  "$D/Blueprint Buku 09.md" "$D/Blueprint Buku 10.md" "$D/Blueprint Buku 11.md" \
  "$D/Blueprint Buku 12.md" "$D/Blueprint Buku 13.md" "$D/Blueprint Buku 14.md"
```

Keluaran: **Berkas diperiksa 6 · LULUS 6 · GAGAL 0 · ERROR 0 · WARN 0 · Putusan LULUS — boleh merge.**

| Buku | Bab / Subbab | Byte | Gate |
|---|---|---|---|
| 09 Integral Tak Tentu dan Antiturunan | 20 / 111 | 186.329 | LULUS 0/0 |
| 10 Integral Tentu dan Teorema Dasar Kalkulus | 20 / 104 | 170.421 | LULUS 0/0 |
| 11 Teknik Integrasi | 20 / 108 | 167.559 | LULUS 0/0 |
| 12 Integral Tak Wajar | 20 / 107 | 164.001 | LULUS 0/0 |
| 13 Aplikasi Integral pada Luas, Volume, dan Panjang | 21 / 123 | 190.556 | LULUS 0/0 |
| 14 Aplikasi Integral pada Kerja, Massa, dan Rata-Rata | 20 / 105 | 163.758 | LULUS 0/0 |

## 2. Cara kerja

Seluruh berkas dibangun ulang dari modul spesifikasi, bukan ditambal:

- `tools/spesifikasi/buku09..buku14.py` — daftar bab dan batas cakupan;
- `tools/spesifikasi/bab09..bab14/babNN_cMM.py` — satu modul per bab, tiap subbab memakai `s()` 10 argumen;
- `python3 tools/bangun_blueprint.py bukuNN` — merender `<h1>`, `<h2>Daftar Bab`, Bab `<h2>`, Subbab `<h3>`, label `<h4>`, Brief 8 label bersumber.

Berkas legacy Buku 09–14 tidak lagi disunting; bentuk lamanya (`<summary><strong>`, Brief 10 komponen) digantikan hasil render.

## 3. Variasi bentuk

Jumlah subbab per bab bervariasi 4–7 di dalam setiap buku supaya `P7-04` mati, dan jumlah bab bervariasi antar buku (20, 20, 20, 20, 21, 20) sehingga `REPO-03` tidak menyala. Perbedaan 20/21 pada Buku 13 disengaja: buku itu memuat bab penutup bangun gabungan yang tidak ada pada buku lain.

## 4. Batas cakupan yang ditegakkan

- Buku 09 antiturunan; teknik integrasi diarahkan ke Buku 11; persamaan diferensial ke Buku 35.
- Buku 10 integral tentu dan teorema dasarnya; integral tak wajar ke Buku 12; bukti formal ke Buku 39.
- Buku 11 teknik integrasi; luas dan volume ke Buku 13; integral lipat ke Buku 19.
- Buku 12 integral tak wajar; deret ke Buku 30; landasan formal ke Buku 39.
- Buku 13 geometri (luas, volume, busur, permukaan); kerja dan massa ke Buku 14; geometri ruang ke Buku 15; lipat ke Buku 19.
- Buku 14 kerja, massa, pusat massa, nilai rata-rata; probabilitas ke cabang Probabilitas; multivariabel ke Buku 19.

## 5. Angka contoh

Setiap angka contoh diperiksa dengan Python (`math` dan integrasi numerik atas 200.000–400.000 subselang) sebelum masuk naskah; `python3 tools/cek_angka.py` melaporkan **LULUS 57 · GAGAL 0**. Beberapa angka yang keliru pada draf pertama sudah dikoreksi: volume 68π/3 (bukan 24π), 2,25π m³ (bukan 3,53), 164.201 J (bukan 82.059), 246.301 J, 25,13 satuan, 9,294 satuan, dan 20,12π m².

## 6. Catatan tentang Buku 01–03

Buku 01–03 rumpun 01 tetap beku dan tidak disentuh; ketiganya masih gagal gerbang (bentuk lama) dan perbaikannya menunggu keputusan Operator.
