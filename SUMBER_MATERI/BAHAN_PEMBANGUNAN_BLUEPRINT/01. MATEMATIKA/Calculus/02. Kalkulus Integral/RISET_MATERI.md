# Riset Materi — Calculus, Rumpun 02. Kalkulus Integral

**Status:** riset selesai 9 Desember 2026, dipakai sebagai bahan sebelum penulisan Blueprint Buku 09–14.

**Sasaran:** menetapkan (a) pohon topik baku kalkulus integral, (b) batas antara Buku 09–14 di dalam rumpun, (c) sumber bermutu yang boleh dikutip pada Brief, (d) angka contoh yang sudah diperiksa, dan (e) kesalahan mahasiswa yang terdokumentasi sehingga dapat dijadikan bahan subbab khusus.

---

## 1. Metode

Riset dilakukan lewat pencarian internet atas daftar isi buku ajar kalkulus, catatan kuliah universitas, serta artikel penelitian pendidikan matematika tentang pemahaman integral. Sumber yang diperiksa:

- **Stewart–Clegg–Watson**, *Calculus: Early Transcendentals*, edisi ke-9 (Cengage, 2021), ISBN 978-1-337-61392-7 — Bab 5 (Integral), Bab 6 (Aplikasi Integrasi), Bab 7 (Teknik Integrasi), Bab 8 (Aplikasi Lanjut Integrasi).
- **Strang–Herman**, *Calculus Volume 2* (OpenStax, 2016), ISBN 978-1-938168-06-2 — Bab 1 (Integration), Bab 2 (Applications of Integration), Bab 3 (Techniques of Integration).
- **Boelkins–Austin–Schlicker**, *Active Calculus*, edisi ke-2 (2025) — Bab 4–6 (integral, antiturunan, aplikasi).
- **Hughes-Hallett dkk.**, *Calculus: Single Variable*, edisi ke-7 (Wiley, 2017) — Bab 5–7 dan Bab 10 (integrasi numerik).
- **Burden–Faires–Burden**, *Numerical Analysis*, edisi ke-10 (Cengage, 2016), ISBN 978-1-305-25366-7 — Bab 4 (Integrasi Numerik): aturan titik tengah, trapesium, Simpson, dan batas galatnya.
- **Young–Freedman**, *University Physics*, edisi ke-14 (Pearson, 2016) — Bab 6–7 (kerja, energi) dan Bab 12 (mekanika fluida) sebagai rujukan satuan dan model fisika.
- **Artikel pendidikan:** RUME/CrUME tentang perbedaan pemahaman integral tentu dan tak tentu; kajian Jones (2013–2015) tentang tiga tafsiran integral (luas, antiturunan, penjumlahan); catatan Bressoud (2018) tentang "FTIC" dan lemahnya tafsiran penjumlahan pada mahasiswa kalkulus.

Angka daftar isi dipakai untuk memastikan tidak ada topik baku yang terlupa dan tidak ada topik yang dibahas dua kali.

---

## 2. Pohon topik baku dan penempatannya

| Kelompok topik baku | Sumber acuan | Tempat di rumpun ini |
|---|---|---|
| Antiturunan sebagai balikan turunan, notasi, keluarga solusi | Stewart §4.9, §5.4; OpenStax §4.10 (Vol 1), §1.1 (Vol 2) | Buku 09 Bab 1–2 |
| Aturan pangkat, linearitas, 1/x, eksponen, trigonometri dasar | Stewart §5.4; OpenStax §1.4 | Buku 09 Bab 3–9 |
| Pemeriksaan balik hasil integral dan tabel bentuk dasar | Stewart §5.4; Hughes-Hallett §7.1 | Buku 09 Bab 10–11, 18 |
| Jumlah Riemann, definisi integral tentu, luas bertanda | Stewart §5.1–5.2; OpenStax §1.1–1.2 | Buku 10 Bab 1–3 |
| Sifat integral tentu, penaksiran, perbandingan | Stewart §5.2; OpenStax §1.2 | Buku 10 Bab 4–5 |
| Teorema Dasar Kalkulus bagian 1 dan 2, fungsi akumulasi | Stewart §5.3; OpenStax §1.3 | Buku 10 Bab 6–9 |
| Substitusi pada integral tentu dan penggantian batas | Stewart §5.5; OpenStax §1.5 | Buku 10 Bab 10, Buku 11 Bab 3 |
| Simetri, nilai mutlak, fungsi sepotong, nilai rata-rata | Stewart §5.2, §6.5; OpenStax §1.2, §2.2 | Buku 10 Bab 11–13 |
| Teorema perubahan total dan pembacaan grafik laju | Stewart §5.4; OpenStax §1.4 | Buku 10 Bab 14–16 |
| Integrasi numerik: titik tengah, trapesium, Simpson, galat | Burden §4.2–4.4; Stewart §7.7 | Buku 10 Bab 17–18 |
| Substitusi umum, integrasi parsial, trigonometri, pecahan parsial, substitusi trigonometri | Stewart §7.1–7.5; OpenStax §3.1–3.5 | Buku 11 |
| Strategi integrasi, tabel, sistem aljabar komputer | Stewart §7.5–7.6; OpenStax §3.5 | Buku 11 Bab 16–17 |
| Integral pada selang tak hingga dan titik kejanggalan | Stewart §7.8; OpenStax §3.7 | Buku 12 |
| Uji p, perbandingan langsung, perbandingan limit | OpenStax §3.7; catatan kuliah universitas | Buku 12 Bab 6–9 |
| Luas antara dua kurva, cakram, cincin, selimut, penampang | Stewart §6.1–6.3; OpenStax §2.1–2.3 | Buku 13 Bab 1–7 |
| Panjang busur, luas permukaan putar, luas parametrik | Stewart §8.1–8.2, §10.2; OpenStax §2.4 | Buku 13 Bab 8–10 |
| Kerja, gaya berubah, pemompaan | Stewart §6.4, §8.3; Young–Freedman Bab 6–7 | Buku 14 Bab 2–5 |
| Massa, momen, pusat massa, gaya hidrostatis | Stewart §8.3; OpenStax §2.5–2.6 | Buku 14 Bab 6–11 |
| Nilai rata-rata fungsi dan tafsiran terapan | Stewart §6.5; OpenStax §2.2 | Buku 14 Bab 12–14 |
| Integral lipat sebagai kelanjutan luas dan volume | Stewart Bab 15 | Buku 19 (pratinjau di Buku 13 Bab 15) |
| Deret dan uji konvergensi | Stewart Bab 11 | Buku 30 (bukan di rumpun ini) |
| Persamaan diferensial | Stewart Bab 9 | Buku 35 |

Batas yang ditegakkan:

- **Buku 09** hanya menggarap antiturunan sebagai operasi balik, tanpa teknik lanjut dan tanpa penerapan.
- **Buku 10** memegang integral tentu, teorema dasar, dan integrasi numerik dasar; teknik menjadi milik Buku 11.
- **Buku 11** memegang seluruh teknik pada satu peubah; aplikasi geometri menjadi milik Buku 13.
- **Buku 12** memegang integral tak wajar beserta uji konvergensinya; deret tetap milik Buku 30.
- **Buku 13** memegang ukuran geometri; besaran fisika menjadi milik Buku 14.
- **Buku 14** memegang kerja, massa, pusat massa, tekanan, dan nilai rata-rata; probabilitas menjadi milik cabang Probabilitas.

---

## 3. Temuan riset pendidikan yang dipakai sebagai bahan subbab

Empat temuan berikut muncul berulang pada penelitian dan catatan kuliah, lalu dipakai sebagai dasar subbab "kesalahan umum" atau subbab pemeriksaan di setiap buku.

1. **Integral tentu dan tak tentu sering dianggap sama.** Survei atas 132 mahasiswa menemukan 62,2 % memberi deskripsi yang sama untuk kedua jenis integral, dan sebagian besar menjawab "luas di bawah kurva" untuk keduanya. Ini menjadi alasan Buku 09 dan Buku 10 dibuka dengan pembedaan tegas antara keluarga fungsi dan bilangan.
2. **Tafsiran penjumlahan jarang dimiliki mahasiswa.** Sekitar tiga perempat mahasiswa kalkulus semester pertama lolos tanpa tafsiran jumlah Riemann yang dapat dipakai; tafsiran luas dan antiturunan mendominasi. Karena itu Buku 10 menaruh tiga bab penuh pada jumlah Riemann dan tafsiran akumulasi sebelum teorema dasar diperkenalkan.
3. **Penggantian batas pada substitusi adalah kesalahan tersering.** Dua rute yang sah (mengganti batas atau kembali ke x) sering dicampur, sehingga muncul integral dalam u dengan batas dalam x. Buku 10 Bab 10 dan Buku 11 Bab 3 membahas rute ganda ini secara eksplisit.
4. **Arah uji p paling sering tertukar.** ∫₁^∞ x^{−p} konvergen untuk p > 1, sedangkan ∫₀¹ x^{−p} konvergen untuk p < 1. Buku 12 memisahkan keduanya ke dua bab berbeda agar tidak dihafal sebagai satu aturan.

Kesalahan hitung lain yang terdokumentasi dan dipakai sebagai bahan: menulis π∫R dx alih-alih π∫R² dx, menulis π∫(R − r)² dx alih-alih π∫(R² − r²) dx, memakai 2π∫y dx pada luas permukaan (seharusnya ds), memakai limit simetris lim_{t→∞}∫_{−t}^{t} untuk integral dua arah, dan memasukkan ∞ sebagai bilangan ke rumus antiturunan.

---

## 4. Angka contoh yang dipakai dan sudah diperiksa

Angka pada kolom terakhir diperiksa dengan Python, bukan ditaksir.

| Pokok | Perhitungan | Hasil |
|---|---|---|
| Integral tentu dasar | ∫₀¹ x² dx | 1/3 ≈ 0,3333 |
| Integral tak wajar konvergen | ∫₁^∞ x^{−2} dx | 1 |
| Integral tak wajar titik kejanggalan | ∫₀¹ x^{−1/2} dx | 2 |
| Uji p selang tak hingga | ∫₁^∞ x^{−3/2} dx | 2 |
| Trapesium, n = 2 | ∫₁² dx/x | 0,708333 |
| Titik tengah, n = 2 | ∫₁² dx/x | 0,685714 |
| Simpson, n = 2 | ∫₁² dx/x | 0,694444 (ln 2 = 0,693147) |
| Simpson eksak pada kubik | ∫₀¹ x³ dx, n = 2 | 0,25 |
| Cakram | y = √x pada [0, 4] diputar sumbu x | 8π ≈ 25,1327 |
| Selimut silinder | y = x − x² pada [0, 1] diputar sumbu y | π/6 ≈ 0,5236 |
| Cincin | antara y = x dan y = x² diputar y = 2 | 8π/15 ≈ 1,6755 |
| Panjang busur | y = x^{3/2} pada [0, 1] | 1,43971 |
| Panjang busur (numerik) | y = x² pada [0, 1] | 1,478943 |
| Luas permukaan putar | y = x pada [0, 1], sumbu x | π√2 ≈ 4,4429 |
| Kerja pegas | k = 250 N/m, 0 → 0,4 m | 20 J |
| Kerja memompa | tabung r = 2 m, h = 6 m, ρg = 9.800 | ≈ 2.216.708 J |
| Gaya hidrostatis | lempeng 2 m, kedalaman 1–4 m | 147.000 N |
| Gaya hidrostatis (kontrol) | lempeng 3 m × 2 m mulai permukaan | 88.200 N |
| Nilai rata-rata | x² pada [0, 3] | 3 |
| Nilai rata-rata | sin x pada [0, π] | 2/π ≈ 0,6366 |
| Pusat massa bidang | y = √x pada [0, 4] | (2,4 ; 0,75) |
| Pusat massa batang | ρ(x) = 1 + x pada [0, 2] | 7/6 ≈ 1,1667 |
| Pecahan parsial | (3x + 5)/((x − 2)(x + 2)) | 11/4 dan 1/4 |
| Substitusi trigonometri | ∫₀² √(4 − x²) dx | π ≈ 3,1416 |
| Bentuk arctan | ∫₀² dx/(x² + 4) | π/8 ≈ 0,3927 |
| Parsial | ∫₀¹ x e^x dx | 1 |
| Parsial | ∫₁^e ln x dx | 1 |
| Trigonometri | ∫₀^π sin²x dx | π/2 ≈ 1,5708 |
| Trigonometri | ∫₀^{π/4} tan x dx | ½ ln 2 ≈ 0,3466 |

---

## 5. Keputusan bentuk naskah

- Setiap buku memakai bentuk Brief tujuh label wajib (Tujuan, Poin bahasan, Definisi & notasi, Rumus & prosedur, Contoh & latihan, Batas Cakupan, Keterkaitan) dengan label kedelapan opsional (Kesalahan umum).
- Jumlah bab mengikuti rentang aturan 18–24; jumlah subbab 5–7 dan wajib bervariasi dalam satu buku.
- Setiap Brief mencantumkan satu sumber primer beserta nomor pasalnya, sehingga klaim dapat ditelusuri.
- Angka pada Contoh & latihan diambil dari tabel di atas; angka baru wajib diperiksa lebih dahulu.
