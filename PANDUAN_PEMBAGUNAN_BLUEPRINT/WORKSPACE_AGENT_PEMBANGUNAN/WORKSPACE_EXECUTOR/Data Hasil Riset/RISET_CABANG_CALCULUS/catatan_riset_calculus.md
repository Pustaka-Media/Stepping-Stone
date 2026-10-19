# RISET CABANG CALCULUS — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_calculus.json` (5 sumber, 40 buku/6 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN/ID)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Inti analisis: limit → turunan → integral → multivariabel → vektor → deret; prasyarat: Aljabar & Trigonometri; penghubung ke PD & Matematika Terapan

## 2. Miskonsepsi utama untuk Brief
- **01. Fondasi dan Kalkulus Diferensial**: limit ada harus f(c) ada; turunan tak kontinu dianggap tak ada limit; optimasi lupakan cek endpoint; implisit lupa chain rule
- **02. Kalkulus Integral**: ∫1/x = ln|x| lupa domain; substitusi lupa dx→du; tak wajar langsung substitusi tanpa limit
- **03. Kalkulus Multivariabel**: parsial kedua selalu komutatif (Clairaut butuh kontinu); gradien dianggap skalar
- **04. Kalkulus Vektor**: divergensi vektor (div hasil skalar) salah tipe; konservatif cek curl saja tanpa cek domain; orientasi permukaan diabaikan
- **05. Barisan, Deret, dan Aproksimasi**: deret konvergen ⇒ suku→0 cukup (perlu, tak cukup untuk deret); jari-jari konvergensi dianggap selalu ∞
- **06. Kalkulus Terapan dan Lanjutan**: model fisis langsung diintegral tanpa cek satuan & domain; variasi dikira turunan biasa

## 3. Rumpun (6) — rincian di JSON `daftar_buku`
- **01. Fondasi dan Kalkulus Diferensial** (01-08)
- **02. Kalkulus Integral** (09-14)
- **03. Kalkulus Multivariabel** (15-21)
- **04. Kalkulus Vektor** (22-28)
- **05. Barisan, Deret, dan Aproksimasi** (29-34)
- **06. Kalkulus Terapan dan Lanjutan** (35-40)

## 4. Batas utama
- ke Aljabar: manipulasi aljabar & vektor formal = prasyarat; Calculus memakai hasil tanpa membuktikan struktur aljabar
- ke Persamaan Diferensial: PD = terapan turunan/integral lanjut; Calculus hanya pengantar PD elementer (Buku 35-37, tanpa teori eksistensi penuh)
- ke Analisis Real: pembuktian epsilon-delta lengkap → Analisis (Buku 39 ringkas saja); di S1 fokus hitung & pemahaman
- ke Geometri: geometri analitik sebagai prasyarat; Geometri diferensial & topologi bukan di sini

## 5. Celah
- C1: Geometri diferensial & manifold — → Geometri Modern / Topologi
- C2: Analisis fungsional penuh — S2, di luar lock

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `fungsi, limit, kontinuitas, turunan, diferensial, integral tak tentu...` — konsisten di seluruh buku.
