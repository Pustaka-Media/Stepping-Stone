# RISET CABANG PERSAMAAN DIFERENSIAL — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_persamaan_diferensial.json` (5 sumber, 41 buku/9 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN/ID)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- ODE → PD — keberadaan → orde-tinggi → deret → Laplace → sistem → nonlinier → BVP/Sturm → PDP → aplikasi; poros teknik-fisika

## 2. Miskonsepsi utama untuk Brief
- **01. Teori Keberadaan dan Metode Lanjutan Orde Satu**: selalu ada solusi global (blow-up mungkin); lupa cek Lipschitz; eksak dianggap selalu M_x=N_y tanpa cek domain
- **02. Persamaan Linier Orde Tinggi dan Metode Solusinya**: Wronskian 0 = dependen selalu (butuh interval); tebak partikular tumpang tindih homogen luput; red. orde dianggap untuk semua ODE
- **03. Solusi Deret dan Fungsi Spesial**: deret selalu konvergen global; Frobenius = deret Taylor biasa; orde singular diabaikan
- **04. Transformasi Laplace**: Laplace untuk semua f (butuh eksponensial order); invers unik diabaikan (Lerch); turunan lupa f(0)
- **05. Sistem Persamaan Diferensial Linier**: sistem 2×2 selalu diagonalizable; fase potret tanpa klasifikasi trace-det; solusi sistem = solusi skalar per komponen
- **06. Sistem Nonlinier, Stabilitas, dan Kekacauan**: linear stabil ⇒ nonlinier stabil selalu (gagal untuk center nonhiperbolik); chaos = random
- **07. Masalah Nilai Batas dan Sturm-Liouville**: BVP selalu ada & tunggal (need kondisi); orthogonal tanpa bobot w; Fourier selalu konvergen pointwise (Gibbs)
- **08. Pengantar Persamaan Diferensial Parsial**: klasifikasi PDE via diskriminan B^2-4AC selalu konstan (koefisien bisa variabel); solusi d'Alembert untuk semua domain
- **09. Aplikasi Klasik Persamaan Diferensial**: model = jawaban; validasi diabaikan; numerik Euler selalu akurat (error akumulasi)

## 3. Rumpun (9) — rincian di JSON `daftar_buku`
- **01. Teori Keberadaan dan Metode Lanjutan Orde Satu** (01-03)
- **02. Persamaan Linier Orde Tinggi dan Metode Solusinya** (04-07)
- **03. Solusi Deret dan Fungsi Spesial** (08-12)
- **04. Transformasi Laplace** (13-16)
- **05. Sistem Persamaan Diferensial Linier** (17-21)
- **06. Sistem Nonlinier, Stabilitas, dan Kekacauan** (22-27)
- **07. Masalah Nilai Batas dan Sturm-Liouville** (28-31)
- **08. Pengantar Persamaan Diferensial Parsial** (32-37)
- **09. Aplikasi Klasik Persamaan Diferensial** (38-41)

## 4. Batas utama
- ke Calculus: turunan/integral sebagai prasyarat; PD tidak ajar ulang limit, tapi pakai
- ke Matematika Terapan: pemodelan kasus per kasus = Terapan; PD fokus metode solusi & teori dasar
- ke Fisika/Teknik: interpretasi fisis rinci (mekanika, panas) = cabang teknik; PD fokus matematis yang reusable

## 5. Celah
- C1: PDE nonlinier & Sobolev — S2, tidak dibuat
- C2: Kontrol PDE & numerik large-scale — → Ilmu Komputer/Teknik

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `ODE, PDE, orde, linear, homogen, Wronskian...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/pages/syllabus/ — `hasil_pencarian_tercatat`
- **S2** — https://math.mit.edu/~dyatlov/18.03/ — `hasil_pencarian_tercatat`
- **S3** — https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/pages/lecture-notes/ — `hasil_pencarian_tercatat`
- **S4** — https://math.mit.edu/~dunkel/Teach/18.03/2018_CourseNotes.pdf — `PERLU VERIFIKASI`
- **S5** — https://ocw-origin.odl.mit.edu/courses/mathematics/18-03sc-differential-equations-fall-2011/syllabus/ — `PERLU VERIFIKASI`
