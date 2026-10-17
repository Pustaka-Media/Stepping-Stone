# RISET CABANG STATISTIKA — Catatan Ringkas (2026-10-17)

Data terstruktur: `data_brief_statistika.json` (10 sumber, daftar 34 buku/8 rumpun, batas, data brief, celah). Level kunci: **S1**; Probabilitas = cabang TERPISAH.

## 1. Posisi cabang
- Statistika = penarikan data → pengukuran → pendugaan → keputusan; teori peluang dipakai dari cabang Probabilitas.
- Kelaziman S1 (UI-UNJ-ITS-UNP-UGM-IPB-UNS + global): deskriptif/ADE → matematika statistika-inferensi → regresi → rancangan-ANOVA → kategorik → nonparametrik → survei → deret waktu → multivariat → komputasi.

## 2. Miskonsepsi utama untuk Brief (S8-S10 + riset ID)
- nilai p ≠ prob H0; 95% CI ≠ prob parameter di interval ini; TBP ≠ populasi jadi normal; korelasi ≠ kausalitas; 'menerima H0' → 'tidak menolak'.
- Deskriptif: median/modus tertukar; SD disalahpahami (40% konsep, 30% hitungan); proses uji hipotesis 92% salah proses.

## 3. Rumpun (8) — rincian di JSON `daftar_buku`
- **01. Statistika Deskriptif dan Penalaran Data** (01-04)
- **02. Distribusi dan Sebaran Sampel** (05-07)
- **03. Pendugaan Parameter** (08-11)
- **04. Uji Hipotesis** (12-16)
- **05. Regresi dan Korelasi** (17-21)
- **06. Perancangan Eksperimen dan Pengendalian Kualitas** (22-25)
- **07. Data Kategorik, Nonparametrik, dan Bayes** (26-30)
- **08. Survei, Deret Waktu, Multivariat, dan Komputasi** (31-34)

## 4. Batas utama
- Probabilitas (teori) → cabang Probabilitas · Keuangan (aktuaria-risiko) → Keuangan · pemrograman-basis data → Ilmu Komputer · matriks-eigen → Aljabar 02 · ML berat → Ilmu Komputer · program linier → Terapan.

## 5. Celah
- C1 pantau Buku 34 · C2 spasial & program linier tidak dibuat · C3 Bayes-Resampling = S1 pilihan · C4 ML di luar · C5 meta-analisis di luar lock S1.

## ATURAN OPERATOR (2026-10-17)
> "Jangan mengandalkan asumsi saja."

Berlaku untuk seluruh tulis-menulis blueprint (termasuk renovasi Calculus):
1. Setiap fakta/definisi/angka dalam Brief harus dapat ditelusuri ke sumber di JSON (`sumber` S1–S10) — ditandai saat penulisan.
2. Bila sumber kurang → riset tambahan dulu, baru menulis; bila tidak bisa diverifikasi → tulis `[PERLU VERIFIKASI]` jangan diklaim.
3. 4 judul draf disintesis penulis (01, 04, 05, 16) — ditandai `jejak_sumber` di JSON, menunggu konfirmasi Operator.

## Keputusan Operator (2026-10-17, pasca-audit 3 cabang)
- STA-05: H1 Buku 01 DIPERTAHANKAN — pembeda naskah S1-global (KDP EN + Play ID/EN) terhadap buku ajar ID WAJIB ditulis pada Brief Buku 01.
- STA-08: rujukan Batas ke cabang kosong DIPERTAHANKAN.
- LNT-01: judul Buku 06 diganti 'Aproksimasi Distribusi: Pemakaian Teorema Batas'.
