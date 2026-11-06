# Catatan Riset Mendalam — Buku 04: Konsep Turunan dan Aturan Diferensiasi Dasar

## 1. Posisi Pedagogis & Pemurnian Batas Cakupan
- **Peran dalam Rumpun 01:** Jantung mekanik dan konseptual diferensiasi eksplisit satu variabel: membangun makna turunan dari limit kuosien selisih, menguasai seluruh aturan diferensiasi fungsi eksplisit elementer dan bersarang (termasuk Aturan Rantai dan turunan tingkat tinggi), serta menerapkan turunan langsung pada kinematika dan sensitivitas satu peubah.
- **Koreksi Tegas atas Draf Lama (`Blueprint Buku 04.md`):**
  1. Draf lama hanya memiliki **17 bab (`< 18` bab minimum)** dan mencuri **enam bab utuh** milik buku lain di Rumpun 01: Laju Berkaitan (`Buku 05`), Diferensiasi Implisit, Invers, dan Logaritmik (`Buku 07`), serta Linearisasi/Diferensial dan Teorema Rolle/MVT (`Buku 08`).
  2. Dengan mengembalikan keenam topik tersebut ke buku pemilik sahnya, **Buku 04** justru dapat menggali jauh lebih dalam dan kaya dalam **20 bab (`115` subbab, variasi `5–7`)** pada seluruh aspek diferensiasi fungsi eksplisit yang selama ini hanya disinggung dangkal!

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Sifat Geometris Invarian Segitiga Garis Singgung pada $y = 1/x$ (`MIT OCW 18.01` `unit1_sept08.pdf` Lecture 1):**
   - Garis singgung pada hiperbola $y = 1/x$ di sembarang titik $(a, 1/a)$ ($a > 0$) memiliki persamaan $y - \frac{1}{a} = -\frac{1}{a^2}(x - a)$, memotong sumbu-$x$ di $(2a, 0)$ dan sumbu-$y$ di $(0, 2/a)$:
     - Titik singgung $(a, 1/a)$ **selalu tepat titik tengah** ruas garis singgung di kuadran pertama;
     - Luas segitiga yang dibentuk dengan kedua sumbu koordinat adalah $\frac{1}{2}(2a)\left(\frac{2}{a}\right) = 2$ — **konstan murni tak bergantung pada $a$**!
2. **Satuan Fisis Turunan & Estimasi Beda Pusat dari Data Diskrit (`Boelkins Single` `source/sec-1-5-units.xml` `L66–L95`):**
   - Latih pembaca menentukan satuan $f'(x)$ (`satuan output / satuan input`) dan menaksir $f'(a) \approx \frac{f(a+h)-f(a-h)}{2h}$ (*central difference*) ketika fungsi hanya diberikan melalui tabel pengukuran sensor/ekonomi.
3. **Keterdiferensialan vs Kekontinuan & Patologi Turunan Tak Kontinu (`CLP1` `clp_differentiation_notes.tex` `L5550–L5640`, `Boelkins Single` `sec-1-7-lim-cont-diff.xml`):**
   - Bedakan tiga kegagalan geometris keterdiferensialan: (a) sudut tajam (*corner*, $|x|$), (b) taring (*cusp*, $x^{2/3}$ di mana kemiringan sekan kiri $-\infty$ dan kanan $+\infty$), (c) garis singgung tegak ($x^{1/3}$ di mana kemiringan sekan $+\infty$ dari kedua sisi).
   - **Permata Analitik Tingkat Universitas (`CLP1` `L5582–L5616`):** Fungsi $f(x) = x^2\sin(1/x)$ untuk $x \neq 0$ dan $f(0)=0$ **terdiferensialkan di seluruh $\mathbb{R}$** dengan $f'(0) = 0$ (dari definisi limit!), namun untuk $x \neq 0$, $f'(x) = 2x\sin(1/x) - \cos(1/x)$ **tidak mempunyai limit saat $x \to 0$**! Ini membantah kesalahpahaman umum mahasiswa bahwa "jika $\lim_{x\to c} f'(x)$ tidak ada, maka $f'(c)$ pasti tidak ada"!
4. **Bukti Aturan Rantai Bebas Pembagian Nol (`CLP1` `clp_differentiation_notes.tex` `L3172–L3283`):**
   - Tunjukkan mengapa "bukti palsu" $\frac{f(g(x))-f(g(a))}{x-a} = \frac{f(g(x))-f(g(a))}{g(x)-g(a)}\cdot\frac{g(x)-g(a)}{x-a}$ **runtuh apabila $g(x) - g(a) = 0$ tak hingga sering di sekitar $a$** (mis. $g(x) = x^2\sin(1/x)$ atau fungsi konstan), lalu sajikan perbaikan bersih dua kasus Rechnitzer (`CLP1` `L3262–L3283`) menggunakan fungsi tambahan $\varphi(H)$!
5. **Turunan Tingkat Tinggi, Rumus Leibniz $D^n(uv)$, dan Ekstraksi Polinomial Lokal Jerison (`MIT OCW 18.01` `unit1_sept08.pdf` Lecture 4 & `unit2_sept08.pdf` Lecture 9):**
   - Rumus binom Leibniz $(fg)^{(n)}(x) = \sum_{k=0}^n \binom{n}{k} f^{(n-k)}(x) g^{(k)}(x)$ untuk menghitung turunan ke-20 dari $x^2 e^{3x}$ atau $x^2 \sin x$ dalam dua baris!
   - Trik aljabar Jerison: pada $f(x) = \frac{e^{-2x}}{\sqrt{1+x}}$, perkalian deret pangkas orde-2 $(1 - 2x + 2x^2)\left(1 - \frac{1}{2}x + \frac{3}{8}x^2\right) = 1 - \frac{5}{2}x + \frac{27}{8}x^2 + \cdots$ langsung menyingkap $f'(0) = -\frac{5}{2}$ dan $f''(0) = 2!\left(\frac{27}{8}\right) = \frac{27}{4}$ tanpa diferensiasi pecahan berulang!

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Menulis persamaan garis singgung sebagai $y - f(a) = f'(x)(x - a)$ (membiarkan $f'(x)$ berupa fungsi, sehingga hasilnya kurva kuadrat/non-linear alih-alih garis lurus $f'(a)$!).
- Menghitung $(fg)' = f'g'$ atau $(f/g)' = f'/g'$, atau terbalik tanda pada pembilang aturan hasil bagi $\frac{f'g - fg'}{g^2}$.
- Pada fungsi sepotong di $x=c$, langsung menurunkan masing-masing cabang tanpa memeriksa kekontinuan terlebih dahulu di $x=c$ (jika fungsi melompat di $c$, kemiringan cabangnya boleh sama tetapi $f'(c)$ tetap **tidak ada**!).
- Menyamakan kecepatan bertanda $v(t) = s'(t)$ dengan kelajuan skalar $|v(t)|$, serta mengira "percepatan negatif berarti benda melambat" (benda melambat jika dan hanya jika $v(t)\cdot a(t) < 0$!).

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`20` Bab, `115` Subbab)
- **Bab 01** (`6` subbab) — *Garis Sekan ke Garis Singgung dan Definisi Turunan di Satu Titik*
- **Bab 02** (`5` subbab) — *Turunan sebagai Fungsi, Notasi Leibniz-Lagrange-Newton, dan Grafik f'*
- **Bab 03** (`6` subbab) — *Persamaan Garis Singgung, Garis Normal, dan Sudut Potong Dua Kurva Eksplisit*
- **Bab 04** (`5` subbab) — *Interpretasi Fisis Laju Sesaat, Analisis Satuan, dan Estimasi Beda Pusat dari Data*
- **Bab 05** (`6` subbab) — *Keterdiferensialan, Linearitas Lokal, dan Kegagalan Turunan (Sudut, Taring, Singgung Tegak)*
- **Bab 06** (`6` subbab) — *Turunan Fungsi Sepotong-Sepotong, Pencocokan Kemulusan C^1, dan Patologi x^2 sin(1/x)*
- **Bab 07** (`5` subbab) — *Aturan Konstanta, Pangkat Bulat Positif, dan Linearitas Operator Diferensial*
- **Bab 08** (`7` subbab) — *Aturan Hasil Kali, Bukti Luas Persegi Panjang, dan Perluasan Multi-Faktor*
- **Bab 09** (`6` subbab) — *Aturan Hasil Bagi, Pangkat Bulat Negatif, dan Diferensiasi Fungsi Rasional*
- **Bab 10** (`5` subbab) — *Turunan Akar dan Aturan Pangkat Eksponen Rasional*
- **Bab 11** (`6` subbab) — *Turunan Fungsi Eksponensial Alami e^x dan Interpretasi Laju Sebanding Nilai*
- **Bab 12** (`6` subbab) — *Turunan Sinus dan Cosinus dari Limit Geometris Radian*
- **Bab 13** (`5` subbab) — *Turunan Tangen, Kotangen, Sekan, Kosekan, dan Identitas Sekawan Turunannya*
- **Bab 14** (`6` subbab) — *Aturan Rantai I: Komposisi Dua Fungsi, Makna Laju Berantai, dan Bukti Bebas Bagi-Nol*
- **Bab 15** (`6` subbab) — *Aturan Rantai II: Komposisi Berlapis Tiga atau Lebih dan Kombinasi Produk-Rasio*
- **Bab 16** (`5` subbab) — *Diferensiasi Eksponensial Basis Umum a^u dan Fungsi Nilai Mutlak |u(x)|*
- **Bab 17** (`6` subbab) — *Turunan Keenam Fungsi Hiperbolik Eksplisit dan Identitas Hiperbolik Terkait*
- **Bab 18** (`6` subbab) — *Turunan Tingkat Tinggi, Pola Siklik/Faktorial, dan Rumus Leibniz D^n(uv)*
- **Bab 19** (`6` subbab) — *Kinematika Gerak Lurus Satu Dimensi: Posisi, Kecepatan, Kelajuan, Percepatan, dan Sentakan*
- **Bab 20** (`6` subbab) — *Laju Perubahan dalam Sains Alam, Ekonomi Marginal Awal, dan Strategi Terpadu Diferensiasi*
