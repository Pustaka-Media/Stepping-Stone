# RISET CABANG TEORI BILANGAN — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_teori_bilangan.json` (5 sumber, 39 buku/8 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN/ID) — klasik ke modern**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Inti aritmetika teoritis — keterbagian → kongruensi → fungsi aritmetik → residu → Diophantine → aproksimasi → aljabar → aplikasi; fondasi Aljabar & Kriptografi

## 2. Miskonsepsi utama untuk Brief
- **01. Keterbagian, Keprimaan, dan Faktorisasi**: 1 = prima; FPB harus prima; semua bilangan prima ganjil = 4k±1 dianggap klasifikasi prima; bilangan besar prima karena tak ada faktor kecil terlihat
- **02. Kongruensi dan Teorema Sisa**: a≡b ⇒ a=b (lupa mod); bagi kedua ruas kongruensi tanpa coprime; TSC dianggap butuh prima
- **03. Fungsi Aritmetik dan Akar Primitif**: φ(ab)=φ(a)φ(b) tanpa koprima; semua prima punya  φ(p)=p; akar primitif selalu ada untuk semua n
- **04. Residu Kuadratik dan Resiprokusi**: Jacobi=1 ⇒ residu (tidak); Legendre untuk komposit; resiprokusi = simetri tanpa tanda
- **05. Persamaan Diophantine**: semua Diophantine punya solusi; Pythagoras hanya 3-4-5; Fermat untuk n=3 dianggap mudah tanpa ring
- **06. Pecahan Lanjut dan Aproksimasi**: konvergen monoton selalu membaik tanpa cek error; Pell selalu trivial; Dirichlet dianggap memberi p/q eksplisit
- **07. Bilangan Aljabar, Geometri, dan Lapangan Hingga**: Z[√-5] = UFD (padahal bukan); semua F_p = Z/p (hanya untuk n=1); norma = nilai mutlak biasa
- **08. Aplikasi, Metode Olimpiade, dan Masalah Terbuka**: konjektur = teorema karena numerik; LTE untuk semua prima genap; masalah terbuka dianggap dekat selesai

## 3. Rumpun (8) — rincian di JSON `daftar_buku`
- **01. Keterbagian, Keprimaan, dan Faktorisasi** (01-05)
- **02. Kongruensi dan Teorema Sisa** (06-09)
- **03. Fungsi Aritmetik dan Akar Primitif** (10-14)
- **04. Residu Kuadratik dan Resiprokusi** (15-19)
- **05. Persamaan Diophantine** (20-23)
- **06. Pecahan Lanjut dan Aproksimasi** (24-28)
- **07. Bilangan Aljabar, Geometri, dan Lapangan Hingga** (29-33)
- **08. Aplikasi, Metode Olimpiade, dan Masalah Terbuka** (34-39)

## 4. Batas utama
- ke Aljabar: struktur grup/gelanggang umum = Aljabar; Bilangan fokus pada Z, Z_n, Z[i] sebagai kasus
- ke Kriptografi: RSA & ECC terapan = Aljabar 07; Bilangan hanya beri alat (prima, modInverse)
- ke Analisis: PNT analitik mendalam = analisis; di S1 hanya pernyataan & heuristic

## 5. Celah
- C1: Kurva elips lanjut (BSD, modular) — S2 + Aljabar 07
- C2: Analitik bilangan lanjut (zeta, sieve) — S2

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `keterbagian, prima, komposit, Faktorisasi prima, FPB, KPK...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://ocw.mit.edu/courses/18-781-theory-of-numbers-spring-2012/pages/lecture-notes/ — `hasil_pencarian_tercatat`
- **S2** — https://ocw.mit.edu/courses/18-781-theory-of-numbers-spring-2012/ — `hasil_pencarian_tercatat`
- **S3** — https://ocw.mit.edu/courses/18-781-theory-of-numbers-spring-2012/cbd5d6e2ae7f4a92bba252a47031a89d_MIT18_781S12_lec1.pdf — `hasil_pencarian_tercatat`
- **S4** — https://math.mit.edu/~dav/781info.pdf — `PERLU VERIFIKASI`
- **S5** — https://www.merlot.org/merlot/viewMaterial.htm?id=883807 — `PERLU VERIFIKASI`
