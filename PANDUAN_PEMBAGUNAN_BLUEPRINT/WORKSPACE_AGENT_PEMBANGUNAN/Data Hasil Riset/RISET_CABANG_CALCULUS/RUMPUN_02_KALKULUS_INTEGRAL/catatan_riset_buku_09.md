# Catatan Riset Materi — Buku 09: *Integral Tak Tentu dan Antiturunan*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 09.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/Blueprint Buku 09.md` (`SHA256: 54bcbe39c5476c3e25b45b61e41c6727879689770b7caa438e2d9780e31ab30b`, `139` baris, `19` bab kerangka luar, `0` subbab).
- **Misi Buku 09:** Membangun fondasi **operasi kebalikan diferensiasi secara murni analitik, geometris, dan kinematis** sebelum pembaca menyentuh jumlah Riemann dan integral tentu di `Buku 10`. Pemisahan ini merupakan kekuatan besar Seri *Calculus* kita karena membebaskan pembaca dari kesalahpahaman klasik yang menyamakan begitu saja "mencari fungsi $F$ dengan $F'=f$" dengan "menghitung luas daerah di bawah grafik $f$".
- **Apa yang Dipertahankan dari Draf Lama:**
  1. Pembuktian ketunggalan antiturunan hingga selisih konstanta pada selang terhubung menggunakan akibat langsung Teorema Nilai Rata-Rata (`Buku 06`).
  2. Pembacaan kualitatif dan rekonstruksi grafik $F$ dari grafik $f$ beserta pengantar medan arah (*slope field*) untuk $y' = f(x)$.
  3. Perhatian khusus pada antiturunan fungsi sepotong-sepotong (*piecewise*) yang menuntut kekontinuan tempelan di titik sambung.
  4. Pembahasan struktur antiturunan fungsi periodik serta bab sintesis klasifikasi pola turunan-rantai sebelum masuk ke `Buku 11`.
- **Perbaikan Struktural dari Draf Lama (`19 bab` $\to$ **`20 bab, 116 subbab`**):**
  1. **Membalik Urutan Bab 1 dan Bab 2:** Definisi antiturunan $F'(x)=f(x)$ pada selang $I$ dan **Teorema Ketunggalan Selisih Konstanta** dibuktikan lebih dulu *sebelum* notasi himpunan fungsi $\int f(x)\,dx = F(x)+C$ diperkenalkan, termasuk **jebakan domain tak-terhubung** seperti $\mathbb{R}\setminus\{0\}$ pada $f(x)=1/x$.
  2. **Melengkapi Katalog Antiturunan Dasar Transenden:** Menambahkan secara penuh antiturunan baku **invers trigonometri** ($\arcsin(x/a), \frac{1}{a}\arctan(x/a), \frac{1}{a}\operatorname{arcsec}(|x|/a)$) dan **fungsi hiperbolik** ($\sinh x, \cosh x, \operatorname{sech}^2 x, \operatorname{sech}x\tanh x$) yang merupakan kebalikan langsung rumus `Buku 05`.
  3. **Menambahkan Kinematika Rekonstruksi Dua Tahap $a(t) \to v(t) \to s(t)$:** Masalah nilai awal gerak lurus (jarak henti pengereman non-konstan, lintasan vertikal di bawah gravitasi) disajikan utuh tanpa menyerobot PDB terpisahkan umum milik `Buku 35`.
  4. **Menjaga Kemurnian Bukti Antiturunan Fungsi Periodik:** Karena integral tentu belum hadir di `Buku 09`, dekomposisi $F(x) = m x + P(x)$ dibuktikan **murni melalui diferensiasi fungsi geser** $D(x) = F(x+T) - F(x) \implies D'(x) = f(x+T)-f(x) = 0 \implies D(x) = \Delta_T$ konstan, dengan laju drift sekuler $m = \Delta_T / T$.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-APEX5-INT-04` (`text/05_Antiderivatives.tex`, `L18–L55`):** Menekankan perbedaan krusial antara *"suatu antiturunan"* (*an antiderivative* $F$) dan *"integral tak tentu"* (*the indefinite integral* $\int f(x)\,dx$) sebagai **keluarga seluruh antiturunan** pada selang $I$, serta menautkannya langsung dengan masalah nilai awal orde pertama $y' = f(x), y(x_0)=y_0$.
2. **`SRC-AC-INT-03` (`source/sec-5-1-antid-graphs.xml`, `L15–L65`) & `SRC-MIT1801-INT-06` (`lec30.pdf`, metode *"advanced guessing + repair"*):**
   - Menunjukkan cara melatih intuisi diferensiasi balik melalui **tebakan terarah + koreksi faktor konstanta** sebelum menghafal rumus mekanis: misalnya menebak $\frac{d}{dx}(4-x^2)^{1/2} = \frac{-x}{\sqrt{4-x^2}}$ sehingga langsung terlihat $\int \frac{3x}{\sqrt{4-x^2}}\,dx = -3\sqrt{4-x^2}+C$.
   - Pada grafik $y = f(x)$, titik potong $f$ dengan sumbu-$x$ yang berganti tanda positif-ke-negatif menentukan **maksimum lokal $F$**, sedangkan titik balik puncak/lembah $f$ (tempat $f' = F''$ berganti tanda) menentukan **titik belok kecekungan $F$**.
3. **`SRC-MATHLIB4-INT-05` (`Periodic.lean`, `L1–L469`):** Mengukuhkan sifat struktural antiturunan fungsi periodik $f(x+T)=f(x)$: antiturunan $F$ bersifat periodik **jika dan hanya jika** pertambahan satu periode $\Delta_T = F(T)-F(0) = 0$; bila $\Delta_T \neq 0$, grafik $F$ berupa gelombang periodik $P(x)$ yang menunggangi garis miring bergradien $m = \Delta_T/T$.

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Jebakan Dua Konstanta Merdeka pada Domain Terbelah (`1/x` pada $\mathbb{R}\setminus\{0\}$):**
   - Tentukan fungsi $F: \mathbb{R}\setminus\{0\} \to \mathbb{R}$ yang memenuhi $F'(x) = \frac{1}{x}$ untuk setiap $x \neq 0$ serta dua syarat nilai $F(-1) = 3$ dan $F(2) = 5$.
   - Karena $(-\infty,0)$ dan $(0,\infty)$ terpisah oleh singularitas $x=0$, penulisan tunggal $F(x)=\ln|x|+C$ **gagal memenuhi kedua syarat sekaligus**! Solusi eksak yang sah wajib memiliki dua konstanta bebas:
     $$F(x) = \begin{cases} \ln(-x) + 3, & x < 0, \\ \ln x + 5 - \ln 2, & x > 0. \end{cases}$$
2. **Pemecahan Aljabar vs Substitusi pada Bentuk Serupa (`(3x - 5)/sqrt(4 - x^2)`):**
   - Memecah satu integran menjadi dua mekanisme yang kontras dalam satu soal:
     $$\int \frac{3x - 5}{\sqrt{4-x^2}}\,dx = 3\int \frac{x\,dx}{\sqrt{4-x^2}} - 5\int \frac{dx}{\sqrt{4-x^2}} = -3\sqrt{4-x^2} - 5\arcsin\!\left(\frac{x}{2}\right) + C, \quad |x| < 2.$$
3. **Dekomposisi Drift Sekuler + Osilasi Murni Tanpa Integral Tentu (`f(x) = cos^2 x`):**
   - Dengan identitas pra-kalkulus $\cos^2 x = \frac{1}{2} + \frac{1}{2}\cos(2x)$, diperoleh $F(x) = \frac{1}{2}x + \frac{1}{4}\sin(2x) + C$: komponen linear $\frac{1}{2}x$ menjelaskan mengapa rata-rata kuadrat gelombang tak pernah berosilasi kembali ke nol, sedangkan $\frac{1}{4}\sin(2x)$ murni berperiode $\pi$.
4. **Kinematika Pengereman Jerk Konstan (`a(t) = -6t`):**
   - Kereta cepat mulai mengerem halus pada $t=0$ dari posisi $s(0)=10\text{ m}$ dan kelajuan $v(0)=27\text{ m/s}$ dengan perlambatan $a(t) = -6t\text{ m/s}^2$. Antiturunan beruntun memberikan $v(t) = 27 - 3t^2$ (berhenti tepat pada $t_{\text{henti}} = 3\text{ s}$) dan $s(t) = 10 + 27t - t^3$, sehingga posisi berhenti eksak $s(3) = 64\text{ m}$ (jarak pengereman bersih $54\text{ m}$).

---

## 4. Rencana Arsitektur 20 Bab (`116 Subbab`) — Buku 09

1. **Bab 1 — Konsep Antiturunan, Masalah Kebalikan Turunan, dan Teorema Selisih Konstanta** (`6` subbab)
2. **Bab 2 — Notasi Integral Tak Tentu Leibniz, Diferensial, dan Struktur Keluarga Kurva** (`5` subbab)
3. **Bab 3 — Kelinearan Operator Integral Tak Tentu dan Aturan Pangkat Umum** (`6` subbab)
4. **Bab 4 — Antiturunan Fungsi Eksponensial, Logaritma Natural, dan Basis Umum** (`5` subbab)
5. **Bab 5 — Antiturunan Fungsi Trigonometri Dasar dan Transformasi Identitas Aljabar-Trigonometri** (`6` subbab)
6. **Bab 6 — Antiturunan yang Menghasilkan Fungsi Invers Trigonometri** (`7` subbab)
7. **Bab 7 — Antiturunan Fungsi Hiperbolik dan Invers Hiperbolik Dasar** (`6` subbab)
8. **Bab 8 — Strategi Penulisan Ulang Aljabar: Pembagian Suku, Pemfaktoran, dan Sekawan** (`5` subbab)
9. **Bab 9 — Substitusi Linear $u = ax + b$ dan Koreksi Faktor Skala Laju** (`6` subbab)
10. **Bab 10 — Metode Substitusi Umum $u = g(x)$ sebagai Kebalikan Aturan Rantai** (`7` subbab)
11. **Bab 11 — Substitusi dengan Pembalikan Peubah dan Penyerapan Faktor Aljabar Sisa** (`5` subbab)
12. **Bab 12 — Pola Logaritmik $\int \frac{g'(x)}{g(x)}\,dx$ dan Pemisahan Pembilang pada Bentuk Kuadrat Sederhana** (`6` subbab)
13. **Bab 13 — Rekonstruksi Grafik Antiturunan dari Informasi Tanda dan Kecekungan Turunan** (`6` subbab)
14. **Bab 14 — Pengantar Medan Arah (*Slope Fields*) dan Kurva Solusi $y' = f(x)$** (`5` subbab)
15. **Bab 15 — Masalah Nilai Awal Orde Pertama dan Penentuan Konstanta Integrasi Tunggal** (`6` subbab)
16. **Bab 16 — Kinematika Satu Dimensi: Rekonstruksi Kecepatan dan Posisi dari Percepatan $a(t)$** (`7` subbab)
17. **Bab 17 — Antiturunan Kontinu dari Fungsi Sepotong-Sepotong dan Penyelarasan Konstanta Cabang** (`6` subbab)
18. **Bab 18 — Struktur Antiturunan Fungsi Genap, Ganjil, dan Periodik ($F(x) = mx + P(x)$)** (`5` subbab)
19. **Bab 19 — Verifikasi Diferensiasi Balik, Audit Domain Keberlakuan, dan Kesalahan Klasik Antiturunan** (`6` subbab)
20. **Bab 20 — Peta Klasifikasi Bentuk Integran Dasar dan Jembatan Menuju Integral Tentu & Teknik Lanjut** (`5` subbab)
