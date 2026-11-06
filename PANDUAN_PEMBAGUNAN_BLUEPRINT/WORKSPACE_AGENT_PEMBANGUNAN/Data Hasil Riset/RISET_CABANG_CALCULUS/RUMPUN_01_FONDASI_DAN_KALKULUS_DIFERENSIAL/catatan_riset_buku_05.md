# Catatan Riset Mendalam — Buku 05: Aplikasi Turunan dalam Optimasi dan Laju Berkaitan

## 1. Posisi Pedagogis & Pemulihan Dua Pilar Utama Buku 05
- **Peran dalam Rumpun 01:** Buku terapan pemodelan kalkulus diferensial satu variabel yang menyatukan **Laju Berkaitan (*Related Rates*)** — bagaimana laju perubahan terhadap waktu $d/dt$ dari beberapa besaran yang terikat persamaan geometris/fisis saling menentukan — dan **Optimasi Satu Variabel** — bagaimana memilih keputusan desain, geometri, optika, atau ekonomi yang memaksimumkan manfaat atau meminimumkan biaya/waktu.
- **Koreksi Tegas atas Draf Lama (`Blueprint Buku 05.md`):**
  1. Draf lama adalah kerangka kosong (`0` brief), **melewatkan 100% Laju Berkaitan** (padahal catatan cakupannya secara eksplisit mewajibkan Laju Berkaitan di buku ini!), dan membocorkan optimasi dua peubah bebas, Pengali Lagrange (`Buku 18`), serta *gradient descent* multivariabel (Bab 15, 16, 18).
  2. Rekonstruksi kita membangun **21 bab penuh (`120` subbab, variasi `5–7`)** dengan arsitektur seimbang: **Bagian I (Bab 01–08): Laju Berkaitan Satu Variabel Waktu** dan **Bagian II (Bab 09–21): Optimasi Global & Terapan Satu Variabel** (`0` kebocoran multivariabel).

## 2. Temuan Emas Sumber Primer untuk Naskah Komersial
1. **Aturan Emas Laju Berkaitan: "Jangan Substitusi Angka Sesaat Sebelum Menurunkan!" (`MIT OCW 18.01` `unit2_sept08.pdf` Lecture 12, `APEX5` `04_Related_Rates.tex` `L1–L90`, `Boelkins Single` `sec-3-1-rel-rates.xml`):**
   - **Radar Polisi di Sisi Jalan (Segitiga 3-4-5, MIT 18.01 Lec 12 Ex 1):** Polisi berjarak tegak lurus $30\text{ ft}$ dari jalan; saat jarak miring $D = 50\text{ ft}$ (sehingga $x = 40\text{ ft}$), radar membaca $dD/dt = -80\text{ ft/s}$. Dari $30^2 + x^2 = D^2 \implies 2x x' = 2D D'$, diperoleh $x' = \frac{50}{40}(-80) = -100\text{ ft/s}$, melampaui batas $95\text{ ft/s}$! (Bandingkan tiga strategi aljabar Jerison: turunkan $30^2 + x^2 = D^2$ secara langsung jauh lebih bersih daripada menurunkan akar $D = \sqrt{30^2+x^2}$!).
   - **Dua Kendaraan Bergerak Saling Tegak Lurus (`APEX5` `04_Related_Rates.tex` `L67–L90`):** Ketika baik $A(t)$ maupun $B(t)$ berubah terhadap waktu ($2A A' + 2B B' = 2C C'$).
   - **Tangki Kerucut Sebangun vs Palung Trapesium (`MIT OCW 18.01` Lec 12 Ex 2):** Eliminasi jari-jari variabel $r = \frac{2}{5}h$ menggunakan segitiga sebangun *sebelum* mendiferensialkan $V = \frac{1}{3}\pi r^2 h = \frac{4}{75}\pi h^3 \implies h' = \frac{1}{2\pi}\text{ ft/min}$ saat $dV/dt = 2$ dan $h = 5$.
2. **Jebakan Maut Optimasi: Titik Kritis Justru Memberikan Jawaban TERBURUK! (`MIT OCW 18.01` `unit2_sept08.pdf` Lecture 11 Example 4 — Kawat Dua Persegi):**
   - Kawat panjang $1$ dipotong di $x \in [0,1]$ menjadi dua persegi dengan luas total $A(x) = \frac{x^2}{16} + \frac{(1-x)^2}{16}$.
   - $A'(x) = \frac{2x - 1}{8} = 0 \implies x = \frac{1}{2}$ memberi $A(1/2) = \frac{1}{32}$ (**MINIMUM GLOBAL**), sedangkan **MAKSIMUM GLOBAL $A = \frac{1}{16}$ tercapai di titik ujung $x = 0$ atau $x = 1$** (seluruh kawat dibentuk satu persegi utuh)!
3. **Rasio Tak Berdimensi Kaleng Silinder Terbuka vs Tertutup (`MIT OCW 18.01` Lecture 11 Example 3 + Perbandingan Klasik):**
   - Tanpa tutup: $S(r) = \pi r^2 + \frac{2V}{r} \implies S'(r) = 2\pi r - \frac{2V}{r^2} = 0 \implies V = \pi r^3 \implies \frac{h}{r} = 1$ (tinggi = jari-jari).
   - Dengan tutup dan alas: $S(r) = 2\pi r^2 + \frac{2V}{r} \implies \frac{h}{r} = 2$ (tinggi = diameter, penampang aksial berupa **persegi sempurna**!).
4. **Prinsip Waktu Minimum Fermat & Penurunan Hukum Pembiasan Snellius (`CLP1` `clp_applications_notes.tex` `L5881–L5972`):**
   - Meminimumkan waktu tempuh berkas cahaya $T(x) = \frac{\sqrt{(x - X_P)^2 + Y_P^2}}{c_a} + \frac{\sqrt{(X_Q - x)^2 + Y_Q^2}}{c_w}$ di seluruh $x \in (-\infty, \infty)$ dengan $T(x) \to +\infty$ di $\pm\infty$ langsung menghasilkan $T'(x) = \frac{\sin\theta_i}{c_a} - \frac{\sin\theta_r}{c_w} = 0 \iff \frac{\sin\theta_i}{\sin\theta_r} = \frac{c_a}{c_w}$!
5. **Masalah Sudut Pandang Maksimum Regiomontanus / Patung Liberty (`CLP1` `clp_applications_notes.tex` `L5975–L6085` + Koreksi Audit Numerik Python):**
   - Memaksimumkan $\theta(x) = \arctan\frac{p+h}{x} - \arctan\frac{p}{x}$ pada $(0,\infty)$ menghasilkan rata-rata geometri eksak **$x^* = \sqrt{p(p+h)}$**.
   - **Koreksi Presisi atas Typo `CLP1 L6055`:** Untuk $h = 46\text{ m}$ dan $p = 47 - 1.5 = 45.5\text{ m}$, nilai eksak terverifikasi Python adalah $x^* = \sqrt{45.5 \times 91.5} = \sqrt{4163.25} \approx \mathbf{64.523\text{ m}}$ dengan sudut pandang maksimum $\theta(x^*) \approx \mathbf{19.619^\circ}$!

## 3. Jebakan & Kesalahan Umum Pembaca yang Wajib Dijadikan Kotak Peringatan
- Substitusi nilai sesaat $h = 5$ atau $D = 50$ **sebelum** mendiferensialkan terhadap $t$, sehingga turunannya berubah menjadi nol!
- Salah tanda laju pada besaran jarak yang menyusut ($dD/dt < 0$ saat mobil mendekati persimpangan atau air dikuras keluar tangki).
- Mengklaim solusi $f'(c) = 0$ otomatis adalah maksimum tanpa menguji tanda $f'$/$f''$ dan tanpa membandingkan nilai fungsi di **batas domain/titik ujung**!
- Menjawab nilai variabel bantu $x^*$ padahal pertanyaan meminta dimensi fisik ($2x^* \times y^*$) atau nilai optimum fungsi tujuan $f(x^*)$.

## 4. Rencana Urutan Bab & Sebaran Subbab Bervariasi Alami (`21` Bab, `120` Subbab)
- **Bab 01** (`6` subbab) — *Prinsip Laju Berkaitan: Variabel Implisit Waktu dan Protokol Pemodelan*
- **Bab 02** (`5` subbab) — *Laju Berkaitan pada Bangun Datar dan Bangun Ruang yang Mengembang*
- **Bab 03** (`7` subbab) — *Geometri Pythagoras dalam Laju Berkaitan: Tangga Meluncur, Persimpangan, dan Radar*
- **Bab 04** (`5` subbab) — *Kesebangunan Segitiga dalam Laju Berkaitan: Tangki Kerucut, Bayangan Lampu, dan Palung*
- **Bab 05** (`6` subbab) — *Laju Berkaitan Sudut dan Trigonometri: Kamera Pelacak, Mercusuar Berputar, dan Aturan Cosinus*
- **Bab 06** (`5` subbab) — *Laju Berkaitan Fisika & Rekayasa: Hukum Gas Ideal, Rangkaian Paralel, dan Lensa Tipis*
- **Bab 07** (`5` subbab) — *Rantai Laju Berkaitan Multi-Tahap dan Diagnosis Kesalahan Substitusi Dini*
- **Bab 08** (`6` subbab) — *Sensitivitas Laju terhadap Geometri Wadah dan Transisi Menuju Optimasi*
- **Bab 09** (`6` subbab) — *Anatomi Masalah Optimasi Satu Variabel, Fungsi Tujuan, dan Persamaan Kendala*
- **Bab 10** (`5` subbab) — *Teorema Nilai Ekstrem pada Selang Tertutup [a, b] dan Metode Selang Tertutup*
- **Bab 11** (`6` subbab) — *Jebakan Titik Ujung vs Titik Kritis: Kawat Dua Bangun dan Domain Terbatas Fisis*
- **Bab 12** (`6` subbab) — *Optimasi pada Selang Terbuka atau Tak Terbatas dan Uji Kriteria Titik Kritis Tunggal*
- **Bab 13** (`5` subbab) — *Optimasi Geometri Datar: Pagar Lahan, Jendela Norman, dan Bangun Terlukis dalam Kurva*
- **Bab 14** (`6` subbab) — *Optimasi Bangun Ruang Terlukis: Silinder, Kerucut, dan Bola*
- **Bab 15** (`6` subbab) — *Desain Kemasan Tak Berdimensi: Kaleng Terbuka vs Tertutup, Kotak Lipat, dan Biaya Bahan Berbeda*
- **Bab 16** (`5` subbab) — *Jarak Minimum dan Maksimum Titik ke Kurva Aljabar serta Trik Minimisasi Kuadrat Jarak*
- **Bab 17** (`7` subbab) — *Optimasi Sudut dan Trigonometri: Masalah Galeri Regiomontanus, Talang Hujan, dan Koridor Siku*
- **Bab 18** (`6` subbab) — *Lintasan Waktu dan Biaya Minimum: Pipa Seberang Sungai dan Hukum Pembiasan Fermat-Snellius*
- **Bab 19** (`6` subbab) — *Optimasi Ekonomi Satu Peubah: Biaya Rata-Rata Minimum = Biaya Marginal dan Laba Maksimum*
- **Bab 20** (`5` subbab) — *Model Persediaan EOQ, Waktu Panen Optimum, dan Dosis Farmakokinetik Puncak*
- **Bab 21** (`6` subbab) — *Optimasi dengan Fungsi tak Mulus/Sepotong-Sepotong dan Sintesis Pemodelan Rumpun 01*
