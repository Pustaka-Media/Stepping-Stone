# Riset Materi — Calculus, Rumpun 01. Fondasi dan Kalkulus Diferensial

**Status:** riset selesai 9 Desember 2026, dipakai sebagai bahan sebelum penulisan Blueprint Buku 04–08.

**Sasaran:** menetapkan (a) pohon topik baku kalkulus diferensial, (b) batas antara buku 04–08 di dalam rumpun, (c) sumber bermutu yang boleh dikutip pada Brief, (d) angka contoh yang bisa diperiksa.

---

## 1. Metode

Riset dilakukan lewat pencarian internet atas daftar isi buku ajar kalkulus dan analisis numerik yang lazim dipakai, yaitu:

- **Stewart–Clegg–Watson**, *Calculus: Early Transcendentals*, edisi ke-9 (Cengage, 2021), ISBN 978-1-337-61392-7 — daftar isi Bab 2 (Limit dan Turunan) dan Bab 3 (Aturan Diferensiasi).
- **Strang–Herman**, *Calculus Volume 1* (OpenStax, 2016) — daftar isi Bab 3 (Turunan), §3.1–§3.9.
- **Boelkins–Austin–Schlicker**, *Active Calculus*, edisi ke-2 (2025) — daftar isi Bab 1–3.
- **Burden–Faires–Burden**, *Numerical Analysis*, edisi ke-10 (Cengage, 2016), ISBN 978-1-305-25366-7 — Bab 2 §2.3 Metode Newton, §2.4 Analisis Galat.
- **Nocedal–Wright**, *Numerical Optimization*, edisi ke-2 (Springer, 2006), DOI 10.1007/978-0-387-40065-5 — Bab 2 dan Bab 3.
- **Boyd–Vandenberghe**, *Convex Optimization* (Cambridge University Press, 2004), ISBN 978-0-521-83378-3.
- **Chiang–Wainwright**, *Fundamental Methods of Mathematical Economics*, edisi ke-4 (McGraw-Hill, 2005), ISBN 978-0-07-010910-0 — Bab 8–9 (optimasi), Bab 11 (eksponensial dan logaritma), Bab 12 (Lagrange dan Hessian berkait).
- **Rowland–Tozer**, *Clinical Pharmacokinetics and Pharmacodynamics: Concepts and Applications*, edisi ke-4 (Lippincott Williams & Wilkins, 2011), ISBN 978-0-7817-5009-7 — puncak konsentrasi Cmax dan waktu tmax sebagai penerapan turunan pertama.

Angka daftar isi yang ditemukan dipakai untuk memastikan **tidak ada topik baku yang terlupa** dan **tidak ada topik yang dibahas dua buku**.

---

## 2. Pohon topik baku dan penempatannya

| Kelompok topik baku | Sumber acuan | Tempat di rumpun ini |
|---|---|---|
| Turunan pada satu titik, turunan sebagai fungsi, laju sesaat | Stewart §2.7–2.8; OpenStax §3.1–3.2 | Buku 04 Bab 1 |
| Turunan dari definisi: pangkat dan akar | Stewart §3.1; OpenStax §3.3 | Buku 04 Bab 2 |
| Aturan jumlah, hasil kali, rantai | Stewart §3.2, §3.4; Active Calculus §2.3, §2.5 | Buku 04 Bab 3 |
| Garis singgung dan garis normal | Stewart §2.7; OpenStax §3.1 | Buku 04 Bab 4 |
| Aturan hasil bagi dan fungsi rasional | Stewart §3.2; Active Calculus §2.3 | Buku 04 Bab 5 |
| Turunan trigonometri, eksponensial, logaritma | Stewart §3.3, §3.6; OpenStax §3.5, §3.9 | Buku 04 Bab 6 |
| Laju berkaitan dan kurva parametrik | Stewart §3.9; OpenStax §4.1 | Buku 04 Bab 7 |
| Turunan tingkat tinggi | OpenStax §3.2 (turunan orde tinggi) | Buku 04 Bab 8 |
| Diferensiasi implisit | Stewart §3.5; OpenStax §3.8 | Buku 04 Bab 9 (pembuka), Buku 07 Bab 1–7 (tuntas) |
| Turunan fungsi invers dan invers trigonometri | Stewart §3.5 (invers); OpenStax §3.7 | Buku 04 Bab 10 (pembuka), Buku 07 Bab 8–13 |
| Diferensiasi logaritmik | Stewart §3.6; OpenStax §3.9 | Buku 04 Bab 11 |
| Keterdiferensialan dan kekontinuan | Active Calculus §1.7; OpenStax §3.2 | Buku 04 Bab 12 |
| Diferensial dan aproksimasi linear | Stewart §3.10; OpenStax §4.2 | Buku 04 Bab 13 (pembuka), Buku 08 |
| Fungsi sepotong dan nilai mutlak | Stewart †E (Absolute Value); OpenStax §3.2 | Buku 04 Bab 14 |
| Rolle dan teorema nilai rata-rata | Stewart §4.2; OpenStax §4.4 | Buku 04 Bab 15 (pratinjau), Buku 08 Bab 5–10 |
| Optimasi: maksimum dan minimum, uji turunan | Stewart §4.1, §4.3, §4.7; OpenStax §4.3, §4.7 | Buku 05 |
| Bentuk sketsa kurva dan asimtot | Stewart §4.4–4.6; OpenStax §4.5–4.6 | Buku 06 |
| Lagrange dan Hessian | Chiang Bab 12; Nocedal–Wright Bab 12 | Buku 05 Bab 15–16 (pratinjau), Aljabar Linier Buku 18 |
| Metode Newton dan sekan | Burden §2.3–2.4; Nocedal–Wright Bab 11 | Buku 05 Bab 17 |
| Metode gradien | Nocedal–Wright Bab 3; Boyd–Vandenberghe §9 | Buku 05 Bab 18 (pratinjau), Ilmu Komputer Buku 33 |
| Galat, aproksimasi, dan deret Taylor | Stewart §3.10, §4.2; Burden §1.1, §2.4 | Buku 08 |

Batas yang ditegakkan konsisten dengan metadata buku yang sudah ada:

- **Buku 04** memuat aturan diferensiasi sampai sintesis, tetapi tidak menggarap optimasi, analisis grafik menyeluruh, implisit, maupun aproksimasi secara tuntas.
- **Buku 05** memegang optimasi satu peubah; Lagrange dan multivariabel hanya dipratinjau dan pemiliknya Aljabar Linier Buku 18.
- **Buku 06** memegang sketsa kurva, kemonotonan, kecekungan, dan asimtot.
- **Buku 07** memegang implisit dan fungsi invers secara tuntas.
- **Buku 08** memegang aproksimasi linear, diferensial, Rolle, dan teorema nilai rata-rata.

---

## 3. Angka contoh yang dipakai dan sudah diperiksa

Angka pada kolom terakhir diperiksa dengan Python (`tools/cek_angka.py`), bukan ditaksir.

| Pokok | Perhitungan | Hasil |
|---|---|---|
| Turunan dari definisi | f(x) = x² − 3x pada a = 1 | f′(1) = −1 |
| Turunan fungsi akar | f(x) = √x pada x = 4 | f′(4) = 0,25 |
| Aturan hasil kali | y = x²·sin x pada x = π/2 | y′ = π |
| Aturan rantai | y = (3x² + 1)⁵ pada x = 1 | y′ = 960 |
| Aturan hasil bagi | y = (x + 1)/(x − 2) pada x = 3 | y′ = −3 |
| Turunan trigonometri | y = tan x pada x = π/4 | y′ = 2 |
| Laju berkaitan | lingkaran dr/dt = 0,2 cm/det pada r = 5 cm | dA/dt = 2π ≈ 6,283 cm²/det |
| Kurva parametrik | x = t², y = t³ pada t = 2 | dy/dx = 3 |
| Optimasi kotak | keliling 40 cm, luas maksimum | 10 cm × 10 cm, L = 100 cm² |
| Optimasi tabung | volume 1.000 cm³, luas selimut minimum | r ≈ 5,42 cm |
| Newton | f(x) = x² − 2 dari x₀ = 1 | x₁ = 1,5; x₂ ≈ 1,41667 |
| Galat relatif | taksiran 20 cm terhadap 21 cm | 4,76 % |

---

## 4. Yang sengaja tidak dikutip

- Situs ringkasan tugas dan kunci jawaban (Solution Manual, Course Hero, Scribd): angkanya tidak dapat dipertanggungjawabkan sebagai sumber.
- Kuliah rekaman dan catatan pribadi tanpa penerbit: dipakai hanya untuk memastikan urutan topik, tidak dikutip sebagai sumber Brief.
- Sumber yang sama persis untuk seluruh Brief satu buku: dilarang oleh aturan tumpang tindih sumber (ambang 0,30). Karena itu setiap buku memasang pilihan sumber yang berbeda menurut pokoknya, misalnya Buku 05 memakai Burden untuk Newton dan Chiang untuk Lagrange, bukan keduanya untuk seluruh bab.
