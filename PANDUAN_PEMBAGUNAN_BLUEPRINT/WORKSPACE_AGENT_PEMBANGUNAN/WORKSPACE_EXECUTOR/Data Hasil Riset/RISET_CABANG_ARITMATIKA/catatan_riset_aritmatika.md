# RISET CABANG ARITMATIKA — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_aritmatika.json` (5 sumber, 42 buku/9 rumpun — draf-v1 RISET PARALEL).
Level: **SD-SMP GLOBAL + transisi SMA (KDP EN/ID)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Fondasi bilangan & operasi — prasyarat seluruh Matematika; BUKAN Aljabar simbolik maupun Teori Bilangan formal

## 2. Miskonsepsi utama untuk Brief
- **01. Fondasi Bilangan & Operasi Dasar**: 12:3x2=2 (kiri-ke-kanan dilanggar); 0:5 dianggap tak terdefinisi; bilangan besar dibaca tanpa kelompok ribuan
- **02. Sistem Bilangan & Penulisan**: IIII=4 benar (seharusnya IV); biner dijumlah desimal langsung; konversi lupa urutan sisa
- **03. Pembagian, Kelipatan & Faktorisasi**: FPB dikira selalu < bilangan terkecil; KPK dikira perkalian saja; pohon faktor tak tuntas (masih 12=2×6 dianggap prima)
- **04. Pecahan**: 1/2+1/3=2/5 (tambah atas-bawah); pecahan campuran diubah desimal langsung tanpa ubah ke tak murni
- **05. Desimal, Persen & Ekuivalen Bentuk**: 0.20=0.2 dianggap beda nilai; 50% + 50% =100% (salah konteks); persen >100% dianggap mustahil
- **06. Perbandingan, Rasio & Aritmatika Sosial**: senilai vs berbalik nilai tertukar; diskon bertingkat dijumlah persen (30%+20%≠50%)
- **07. Pangkat, Akar & Operasi Lanjut**: (a^m)^n = a^{m^n} disamakan; √a+√b=√(a+b); pangkat nol dianggap 0
- **08. Pengukuran & Konversi Satuan**: km→m kali 100 (bukan 1000); liter=kg disamakan; konversi suhu tanpa selisih titik beku
- **09. Penalaran & Olimpiade Aritmatika**: langsung hitung tanpa identifikasi operasi; terkecoh kata kunci semu; digit puzzle asal tebak tanpa modulo/check

## 3. Rumpun (9) — rincian di JSON `daftar_buku`
- **01. Fondasi Bilangan & Operasi Dasar** (01-05)
- **02. Sistem Bilangan & Penulisan** (06-09)
- **03. Pembagian, Kelipatan & Faktorisasi** (10-13)
- **04. Pecahan** (14-17)
- **05. Desimal, Persen & Ekuivalen Bentuk** (18-21)
- **06. Perbandingan, Rasio & Aritmatika Sosial** (22-25)
- **07. Pangkat, Akar & Operasi Lanjut** (26-30)
- **08. Pengukuran & Konversi Satuan** (31-37)
- **09. Penalaran & Olimpiade Aritmatika** (38-42)

## 4. Batas utama
- ke Aljabar: variabel & persamaan formal = Aljabar; di sini hanya generalisasi aritmetika (pola bilangan)
- ke Teori Bilangan: sifat keprimaan & pembuktian formal = Teori Bilangan; di sini prosedural & penerapannya (FPB/KPK, faktorisasi)
- ke Geometri: pengukuran geometris = Geometri; di sini konversi satuan & takar harian
- ke Matematika Keuangan: bunga, diskonto, anuitas = Keuangan; di sini hanya aritmetika sosial dasar (diskon sederhana)

## 5. Celah
- C1: Kriptografi & teori kode lanjut — → Aljabar 07 / Teori Bilangan
- C2: Aljabar simbolik formal — → Aljabar Elementer

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `bilangan cacah, bilangan bulat, nilai tempat, FPB, KPK, bilangan prima...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://timssandpirls.bc.edu/timss2015/encyclopedia/countries/indonesia/the-mathematics-curriculum-in-primary-and-lower-secondary-grades/ — `hasil_pencarian_tercatat`
- **S2** — https://jbasic.org/index.php/basicedu/article/download/9793/3698/34050 — `hasil_pencarian_tercatat`
- **S3** — https://cibinstitute.id/index.php/sindoro/article/download/5705/5026/16509 — `PERLU VERIFIKASI`
- **S4** — https://files.eric.ed.gov/fulltext/EJ1464262.pdf — `PERLU VERIFIKASI`
- **S5** — https://www.cuemath.com/blog/the-complete-math-curriculum-guide/ — `PERLU VERIFIKASI`
