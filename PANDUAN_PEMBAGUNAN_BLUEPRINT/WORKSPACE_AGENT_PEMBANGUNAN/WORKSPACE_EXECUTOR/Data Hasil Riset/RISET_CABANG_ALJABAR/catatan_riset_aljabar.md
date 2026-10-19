# RISET CABANG ALJABAR — Catatan Ringkas (2026-10-19)

Data terstruktur: `data_brief_aljabar.json` (7 sumber, 38 buku/7 rumpun — draf-v1 RISET PARALEL).
Level: **S1 GLOBAL (KDP EN + Play ID/EN)**. Aturan Operator: tanpa asumsi — fakta bertanda sumber.

## 1. Posisi cabang (pembeda dari tetangga)
- Struktur aljabar — dari manipulasi simbolik hingga struktur abstrak; tetangga: Aritmatika (prasyarat hitung), Calculus (aplikasi fungsi), Geometri (aljabar geometri)

## 2. Miskonsepsi utama untuk Brief
- **01. Aljabar Elementer**: a^(m+n)=a^m*a^n disalah jadi a^(mn); (a+b)^2=a^2+b^2; persamaan nilai mutlak diabaikan cabang negatif
- **02. Aljabar Linier**: invers matriks disamakan 1/det*trace; A*B=B*A dianggap selalu; vektor nol dianggap tak penting dalam uji bebas linear
- **03. Teori Grup**: setiap subset tertutup = subgrup (lupa identitas & invers); orde elemen dikira orde grup
- **04. Gelanggang, Lapangan & Galois**: Z_n selalu lapangan (hanya jika n prima); setiap lapangan perluasan adalah Galois
- **05. Modul, Komutatif & Geometri Aljabar**: Noetherian dikira artinian; lokalisasi dikira hasil bagi biasa
- **06. Aljabar Khusus**: semua aljabar asosiatif komutatif (Lie tidak asosiatif); representasi 1-dim selalu ada (hanya untuk abelian)
- **07. Terapan & Komputasi**: RSA aman karena faktorisasi saja (butuh padding & prima kuat); Gröbner = eliminasi Gaussian biasa

## 3. Rumpun (7) — rincian di JSON `daftar_buku`
- **01. Aljabar Elementer** (01-06)
- **02. Aljabar Linier** (07-11)
- **03. Teori Grup** (12-16)
- **04. Gelanggang, Lapangan & Galois** (17-22)
- **05. Modul, Komutatif & Geometri Aljabar** (23-27)
- **06. Aljabar Khusus** (28-33)
- **07. Terapan & Komputasi** (34-38)

## 4. Batas utama
- ke Aritmatika: operasi hitung bilangan & sifat dasar di Aritmatika; Aljabar mulai dari variabel & generalisasi
- ke Calculus: fungsi aljabar sebagai prasyarat kalkulus (limit/turunan); kalkulus tidak membuktikan struktur aljabar
- ke Logika Matematika: pembuktian formal & himpunan di Logika; Aljabar memakai pembuktian, tidak mengajarkannya dari nol
- ke Ilmu Komputer: Boolean, kode, kriptografi terapan = Aljabar (teori); implementasi program = Ilmu Komputer
- ke Teori Bilangan: sifat bilangan bulat spesifik (keprimaan, kongruensi) tetap di Teori Bilangan; Aljabar memakai Z_n sebagai contoh gelanggang

## 5. Celah
- C1: Kategori & funktor (S2) — di luar S1 — hanya disinggung di homologi
- C2: Aljabar homologis lanjut (derived) — S2, tidak dibuat
- C3: Kriptografi kuantum penuh — menuju Ilmu Komputer/Kelistrikan

## 6. Tindak lanjut Brief
- Setiap subbab (5–7/bab, 18–24 bab/buku) wajib pakai 8 label Pasal 8; fakta dari `fakta_kunci` masuk ke Poin bahasan/Definisi/Rumus; `kesalahan_umum` wajib jadi satu Brief tersendiri bila relevan.
- Sumber S1–S5 harus dikutip di Brief (atau [PERLU VERIFIKASI]); jangan klaim tanpa sumber.
- Istilah baku: `variabel, ekspresi, polinomial, persamaan, pertidaksamaan, matriks...` — konsisten di seluruh buku.

## Pembaruan sumber — 2026-10-19

Daftar berikut menggantikan daftar sumber kerja untuk tindak lanjut. Sumber lama disimpan dalam `sumber_sebelum_patch` pada JSON. Hasil pencarian bukan audit halaman penuh; fakta per rumpun belum dipetakan ulang ke sumber baru.

- **S1** — https://math.illinois.edu/resources/department-resources/syllabus-math-500 — `hasil_pencarian_tercatat`
- **S2** — https://math.virginia.edu/graduate/docs/Syllabus%20for%20Algebra%20General%20Exam%201%20-%20update%202023.pdf — `PERLU VERIFIKASI`
- **S3** — https://www.math.ugm.ac.id/kurikulum-s1-matematika/ — `PERLU VERIFIKASI`
- **S4** — https://math.ui.ac.id/wp-content/uploads/sites/334/2025/03/Kurikulum_2016_S1_Mat_f2-1.pdf — `PERLU VERIFIKASI`
- **S5** — https://www2.math.uu.se/~khf/dachs.pdf — `hasil_pencarian_tercatat`
- **S6** — https://www.math.northwestern.edu/graduate/prelims/algebra-syllabus.html — `PERLU VERIFIKASI`
