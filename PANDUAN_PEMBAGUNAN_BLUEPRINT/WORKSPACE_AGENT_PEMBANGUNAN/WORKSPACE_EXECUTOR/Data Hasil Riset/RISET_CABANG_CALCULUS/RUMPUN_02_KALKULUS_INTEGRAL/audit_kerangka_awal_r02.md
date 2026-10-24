# Audit Kerangka Awal Rumpun 02 (`02. Kalkulus Integral` — Buku 09 s.d. Buku 14)

## 1. Status Audit Tanpa Penghapusan Membabi Buta

Sesuai instruksi Operator, keenam berkas draf kerangka awal pada `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/` (`Blueprint Buku 09.md` s.d. `Blueprint Buku 14.md`) **tidak disentuh sama sekali pada tahap riset ini** (`0` byte dimodifikasi; SHA-256 baseline terkunci penuh) dan telah diaudit baris demi baris untuk memisahkan struktur konseptual yang **sehat dan wajib dipertahankan** dari cacat struktural, kekosongan materi, dan pelanggaran koridor Pasal 8 yang **wajib diperbaiki saat tahap pembangunan Blueprint**.

### Profil Baseline Keenam Berkas Kerangka Awal Rumpun 02

1. **`Blueprint Buku 09.md` (`# Buku 09 — Integral Tak Tentu dan Antiturunan`)**
   - `SHA256`: `54bcbe39c5476c3e25b45b61e41c6727879689770b7caa438e2d9780e31ab30b`
   - Kondisi aktual: `139` baris, `19` bab kerangka luar, **`0` subbab**, **`0` blok `Brief`**.
2. **`Blueprint Buku 10.md` (`# Buku 10 — Integral Tentu dan Teorema Dasar Kalkulus`)**
   - `SHA256`: `de04f252bede93bcb776ec1087eabff8410613769de02965579db7d9c6fb5a93`
   - Kondisi aktual: `138` baris, `19` bab kerangka luar, **`0` subbab**, **`0` blok `Brief`**.
3. **`Blueprint Buku 11.md` (`# Buku 11 — Teknik Integrasi`)**
   - `SHA256`: `5070f6a928a6b320e0e32feb0b87fe606f8ced550319322d3a9b271c572657dd`
   - Kondisi aktual: `160` baris, `22` bab kerangka luar, **`0` subbab**, **`0` blok `Brief`**.
4. **`Blueprint Buku 12.md` (`# Buku 12 — Integral Tak Wajar`)**
   - `SHA256`: `ee600957e5b557dbce9d1bf6a2e8d2b13cd865ae2839702484d271c572657dd` *(hash eksak terkunci: `ee600957e5b557dbce9d1bf6a2e8d2b13cd865ae2839702484d75c74a3b296df`)*
   - Kondisi aktual: `118` baris, **`16` bab kerangka luar (`< 18` bab minimum — MELANGGAR PASAL 8 MASTER SPEC!)**, **`0` subbab**, **`0` blok `Brief`**.
5. **`Blueprint Buku 13.md` (`# Buku 13 — Aplikasi Integral pada Luas, Volume, dan Panjang Kurva`)**
   - `SHA256`: `0dccd0c0bfb14308f7e55224ad945ba034a3ca49017eba00f198a10c5b4cef87`
   - Kondisi aktual: `132` baris, `18` bab kerangka luar, **`0` subbab**, **`0` blok `Brief`**.
6. **`Blueprint Buku 14.md` (`# Buku 14 — Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata`)**
   - `SHA256`: `bd173af223beaec09a900ffa51d155cdb99592797b4ea7a7c1598d5cd3d5a4f0`
   - Kondisi aktual: `145` baris, `20` bab kerangka luar, **`0` subbab**, **`0` blok `Brief`**.

---

## 2. Temuan Audit Terperinci per Buku: Apa yang Dipertahankan vs Apa yang Diperbaiki

### A. Buku 09 — *Integral Tak Tentu dan Antiturunan* (`19 bab` lama $\to$ **`20 bab, 116 subbab`**)
- **Elemen Emas Draf Lama yang Dipertahankan:**
  - Pemisahan tegas antara **operasi antidiferensiasi murni (`Buku 09`)** dan **integral tentu Riemann (`Buku 10`)**, sehingga pembaca tidak mencampuradukkan keluarga fungsi $F(x)+C$ dengan bilangan real luas bertanda $\int_a^b f(x)\,dx$.
  - Kehadiran bab khusus **ketunggalan antiturunan pada selang terhubung via Teorema Nilai Rata-Rata** (warisan langsung `Buku 06`), **rekonstruksi grafik antiturunan & medan arah kualitatif ringan**, **antiturunan fungsi sepotong-sepotong**, **struktur antiturunan fungsi periodik**, serta **strategi klasifikasi bentuk dasar pra-`Buku 11`**.
- **Cacat Draf Lama yang Wajib Diperbaiki:**
  1. **Urutan Bab 1 dan Bab 2 Terbalik:** Draf lama memakai notasi $\int f(x)\,dx$ dan konstanta $+C$ pada Bab 1 *sebelum* membuktikan Teorema Selisih Konstanta ($F'(x)=G'(x) \implies F(x)-G(x)=C$ pada selang $I$) pada Bab 2. Urutan wajib: Definisi Antiturunan & Teorema Ketunggalan Selisih Konstanta (termasuk **jebakan domain tak-terhubung** $\mathbb{R}\setminus\{0\}$ pada $1/x$ yang mengizinkan dua konstanta merdeka $C_-, C_+$!) $\to$ barulah Notasi Integral Tak Tentu Leibniz $\int f(x)\,dx$ & Operator Kelinearan.
  2. **Kekosongan Rumus Dasar Invers Trigonometri & Hiperbolik:** Draf lama melompati keluarga $\frac{1}{\sqrt{a^2-x^2}}$, $\frac{1}{a^2+x^2}$, $\frac{1}{|x|\sqrt{x^2-a^2}}$ serta $\sinh x, \cosh x, \operatorname{sech}^2 x$ yang padahal sudah diturunkan di `Buku 05` dan mutlak dibutuhkan di `Buku 10–13`.
  3. **Masalah Nilai Awal Kinematika 1D Kurang Utuh:** Perlu bab eksplisit **Rekonstruksi Kecepatan & Posisi dari Percepatan Tak-Konstan $a(t) \to v(t) \to s(t)$** (jarak pengereman, gerak vertikal gravitasi) tanpa menyeberang ke persamaan diferensial terpisahkan umum milik `Buku 35`.
  4. **Kejujuran Bukti Antiturunan Fungsi Periodik:** Karena integral tentu belum diperkenalkan di `Buku 09`, teorema struktur $F(x) = m x + P(x)$ dibuktikan **murni menggunakan turunan selisih pergeseran** $\frac{d}{dx}[F(x+T)-F(x)] = f(x+T)-f(x) = 0 \implies F(x+T)-F(x) = \Delta_T$ konstan, lalu $P(x) := F(x) - \frac{\Delta_T}{T}x$ terbukti periodik berperiode $T$!

### B. Buku 10 — *Integral Tentu dan Teorema Dasar Kalkulus* (`19 bab` lama $\to$ **`21 bab, 123 subbab`**)
- **Elemen Emas Draf Lama yang Dipertahankan:**
  - Alur deduktif klasik `CLP-2` & `MIT 18.01`: Masalah Luas & Akumulasi $\to$ Partisi & Jumlah Riemann $\to$ Definisi Integral Tentu $\to$ Kelas Fungsi Terintegralkan Riemann $\to$ Sifat Aljabar, Monotonisitas, & Pertidaksamaan $\to$ TNR Integral $\to$ Fungsi Akumulasi & TDK I $\to$ TDK II $\to$ Substitusi pada Integral Tentu $\to$ Paritas & Periodisitas $\to$ Hampiran Numerik Pengantar.
  - Kepemilikan penuh **Teorema Nilai Rata-Rata untuk Integral** di `Buku 10` (ditegaskan ulang dalam batas ruang lingkup `Buku 14`).
- **Cacat Draf Lama yang Wajib Diperbaiki:**
  1. **Tidak Ada Bab Notasi Sigma & Jumlah Kuasa Faulhaber:** Pembaca mustahil menghitung limit jumlah Riemann eksak tanpa identitas $\sum k, \sum k^2, \sum k^3$ (beserta bukti geometris piramida tangga 3D Jerison!). Ditambahkan bab khusus sebelum limit jumlah Riemann dievaluasi.
  2. **Pelanggaran Ruang Lingkup pada Bab 16 Draf Lama:** Bab 16 draf lama berjudul *"Integral dengan Ketidakterbatasan Ringan sebagai Jembatan ke Integral Tak Wajar"* — ini menyerobot langsung domain `Buku 12`! Diganti dengan **Dua Bab Tajam Milik Sah `Buku 10`**:
     - **Teorema Perubahan Bersih (*Net Change Theorem*), Perpindahan vs Jarak Tempuh Total $\int_a^b |v(t)|\,dt$, dan Fungsi Integral Tak-Elementer ($\operatorname{erf}(x), \operatorname{Li}(x), S(x), C(x), \ln x := \int_1^x \frac{dt}{t}$)**;
     - **Audit Hipotesis Teorema Dasar Kalkulus & Diagnosis Kegagalan pada Singularitas Interior** (mengapa menerapkan $F(1)-F(-1)=-2$ pada $\int_{-1}^1 x^{-2}\,dx$ gagal total karena $F'$ putus di $x=0$, tanpa mengambil alih kalkulus konvergensi `Buku 12`!).
  3. **Batas Ketat Bab Kuadratur Numerik:** Titik Tengah, Trapesium, dan Simpson diperkenalkan sebagai geometri hampiran integral tentu dengan rumus batas galat siap pakai, sedangkan penurunan analitik sisa Taylor, ekstrapolasi Richardson/Romberg, dan kuadratur Gauss dikunci milik **`Buku 33`**.

### C. Buku 11 — *Teknik Integrasi* (`22 bab` lama $\to$ **`22 bab, 129 subbab`**)
- **Elemen Emas Draf Lama yang Dipertahankan:**
  - Jumlah bab `22` sudah ideal dan mencakup IBP tunggal/berulang/siklik, trigonometri, substitusi trigonometri tiga radikal, pecahan parsial empat kasus, rasionalisasi akar, substitusi setengah sudut Weierstrass $t = \tan(x/2)$, substitusi hiperbolik, integral tak-elementer Liouville, dan pohon keputusan strategi pemilihan teknik.
- **Cacat Draf Lama yang Wajib Diperbaiki:**
  1. **Kekosongan Fatal Keluarga $\int \tan^m x \sec^n x\,dx$ dan $\int \sec x\,dx, \int \sec^3 x\,dx$:** Draf lama hanya memuat satu bab pangkat $\sin$ dan $\cos$! Padahal panjang busur parabola $y = x^2$ di `Buku 13` dan hampir seluruh substitusi $x = a\tan\theta$ bermuara langsung pada $\int \sec^3\theta\,d\theta$! Kita pecah & lengkapi menjadi tiga bab trigonometri yang kedap celah: (a) $\sin^m x\cos^n x$ & hasil kali sudut-berbeda Fourier, (b) 5 kasus $\tan^m x\sec^n x$ & $\cot^m x\csc^n x$, serta (c) **Tiga Metode Kontras untuk $\int \sec x\,dx$ dan Rumus Reduksi Umum/Wallis ($\int \sec^n x\,dx, \int \sin^n x\,dx, \int x^n e^x\,dx, \int (\ln x)^n\,dx$)**.
  2. **Melengkapkan Kuadrat Bentuk $ax^2 + bx + c$:** Wajib punya bab tersendiri sebagai jembatan pemersatu antara pemecahan pembilang $(2ax+b)$, substitusi invers trigonometri, dan substitusi trigonometri segitiga siku-siku (`MIT 18.01 Lec 28`).
  3. **Integrasi Parsial Tabular (Horner/DI Method):** Diintegrasikan secara ketat beserta syarat pemberhentian kolom sisa agar pembaca memiliki kecepatan komputasi setara profesional tanpa salah tanda.

### D. Buku 12 — *Integral Tak Wajar* (**`16 bab` lama [MELANGGAR PASAL 8]** $\to$ **`19 bab, 110 subbab`**)
- **Elemen Emas Draf Lama yang Dipertahankan:**
  - Pemisahan jernih Tipe I ($[a,\infty), (-\infty,b], (-\infty,\infty)$) dan Tipe II (singularitas ujung kiri, ujung kanan, dan titik interior), uji banding langsung, uji banding limit, konvergensi mutlak vs bersyarat, fungsi Gamma Euler, dan jembatan ke uji integral deret (`Buku 30`) serta transformasi Laplace (`Buku 36`).
- **Perbaikan Struktural Kritis (`16 bab` $\to$ `19 bab`):**
  1. **Memenuhi Koridor Wajib Pasal 8 (`18–24` bab)** dengan penambahan **3 bab esensial non-pengisi (*zero filler*)** yang memang absen di draf lama:
     - **Simetri Cermin Eksponen-$p$ & Skala Logaritmik Bertrand** ($\int_1^\infty \frac{dx}{x^p (\ln x)^q}$ vs $\int_0^{1/e} \frac{dx}{x^p |\ln x|^q}$ — mengapa batas kritis $p=1$ membalik arah konvergensi di $\infty$ vs $0^+$!);
     - **Integral Tak Wajar Campuran (Tipe I + Tipe II Sekaligus) & Dekomposisi Multi-Titik** (seperti $\int_0^\infty \frac{dx}{\sqrt{x^3+1}}$ pada `MIT 18.01 Lec 35` dan $\int_0^\infty \frac{e^{-x}}{\sqrt{x}}\,dx$ yang wajib dipecah di $x=1$);
     - **Nilai Utama Cauchy (*Cauchy Principal Value*) vs Konvergensi Sejati, Paradoks Terompet Gabriel (*Finite Volume $V=\pi$, Infinite Surface Area $S=+\infty$*), dan Domain Konvergensi Absis Transformasi Laplace / Rapat Peluang Tak-Terbatas**.
  2. **Integrasi Parsial pada Integral Tak Wajar & Fungsi Beta-Gamma Pengantar** dipertegas untuk membuktikan konvergensi bersyarat $\int_1^\infty \frac{\sin x}{x}\,dx$ secara ketat tanpa mengklaim nilainya $\pi/2$ secara curang.

### E. Buku 13 — *Aplikasi Integral pada Luas, Volume, dan Panjang Kurva* (`18 bab` lama $\to$ **`23 bab, 135 subbab`**)
- **Temuan Lintas-Buku Paling Penting Seluruh Rumpun 02:**
  - Hasil riset Rumpun 01 (`Buku 01`, `Buku 05`, `Buku 07`) secara eksplisit menunda **seluruh kalkulus diferensial & integral kurva parametrik dan koordinat kutub** ke **`Buku 13`**!
  - Namun draf lama `Blueprint Buku 13.md` hanya menyediakan **1 bab tipis gabungan** (`Bab 16: Luas dan Panjang Kurva dalam Koordinat Polar`) dan **0 bab khusus kalkulus kurva parametrik** (garis singgung ganda, kecekungan $\frac{d^2y}{dx^2}$, luas di bawah kurva parametrik, panjang busur sikloid/astroid, dan luas permukaan putar parametrik)!
- **Solusi Arsitektural Terpadu (`23 bab, 135 subbab`):**
  - Mempertahankan 100% seluruh kekuatan draf lama (luas vertikal vs horizontal, luas bertanda vs geometris, irisan melintang Cavalieri, cakram, cincin bersumbu geser, kulit silinder, pemilihan metode cakram vs kulit, panjang busur Kartesius, luas permukaan putar Frustum & **Teorema Zona Bola Archimedes**, serta **Verifikasi Dimensi & Paradoks Ketidak-invarianan Skala Kawah Jerison**);
  - Memulihkan secara utuh **3 Bab Kalkulus Kurva Parametrik** + **3 Bab Kalkulus Koordinat Kutub** (termasuk garis singgung di kutub & **jebakan perpotongan kutub / representasi ganda $(-r,\theta+\pi)$** dari `APEX5 09_Polar_Intro.tex` & `09_Polar_Calculus.tex`), ditutup dengan **Teorema Pappus–Guldinus I & II** sebagai jembatan geometris sempurna menuju `Buku 14` (tanpa menyerobot integral lipat dua `Buku 19–20` maupun permukaan umum 3D `Buku 21`)!

### F. Buku 14 — *Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata* (`20 bab` lama $\to$ **`20 bab, 117 subbab`**)
- **Elemen Emas Draf Lama yang Dipertahankan & Dipertajam:**
  - Struktur `20` bab pada draf lama sudah memiliki cakupan fisika-rekayasa yang sangat sehat; perbaikan difokuskan pada penajaman urutan deduktif, kelengkapan rumus verifikasi silang, dan penguncian batas dengan `Buku 10` serta `Buku 19–20`:
    1. **Kerja Mekanis Lengkap:** Gaya berubah 1D & Teorema Kerja-Energi Kinetik $\to$ Hukum Hooke & Pegas Non-Linear $\to$ Kerja Gravitasi Newton & Kecepatan Lepas (*Escape Velocity*) $\to$ Pemompaan Tangki Berpenampang Berubah (Silinder, Kerucut, Bola, Palung) + **Verifikasi Silang Teorema Kerja–Pusat Massa `CLP-2` ($W = Mg(\bar Z - \bar z)$)** $\to$ Kerja Penarikan Kabel/Rantai Gantung & Sistem Gabungan Ember-Bocor.
    2. **Mekanika Fluida Statis & Laminar:** Tekanan & Gaya Hidrostatik Pelat Vertikal/Miring Berbentuk Sembarang (Segitiga, Trapesium, Lingkaran Tercelup) + Pusat Tekanan Hidrostatik $\to$ **Debit Aliran Laminar Pipa Poiseuille $Q = \int_0^R 2\pi r v(r)\,dr = \frac{\pi}{2}c R^4$** (`MIT 18.01 Lec 22`).
    3. **Massa, Momen, & Pusat Massa 1D / Lamina Tereduksi Irisan Tunggal:** Batang Tak-Homogen $\rho(x)$ $\to$ Massa Cincin Radial $2\pi r \sigma(r)\,dr$ $\to$ Momen Pertama, Torsi Jungkat-Jungkit, & Pusat Massa Sistem Diskrit-Kontinu $\to$ Sentroid Lamina Datar Homogen via Pias Vertikal/Horizontal $\to$ Verifikasi Silang Sentroid dengan Teorema Pappus (mengunci rapat bahwa **kerapatan 2D umum $\rho(x,y)$ adalah milik mutlak `Buku 19`**!).
    4. **Nilai Rata-Rata Biasa, Berbobot, RMS, & Aplikasi Ekonomi/Peluang Kontinu:** Mengacu TNR Integral dari `Buku 10` tanpa pengulangan bukti, mempertajam kontras **rata-rata terhadap peubah berbeda** ($\pi/4$ vs $2/\pi$ pada setengah lingkaran; $80^\circ\text{C}$ vs $85^\circ\text{C}$ pada kawah `MIT 18.01 Lec 23`), **Nilai Efektif / RMS Arus Bolak-Balik $V_{\text{rms}} = V_p/\sqrt{2}$**, **Surplus Konsumen-Produsen & Nilai Sekarang Aliran Kas Kontinu $\int_0^T C(t)e^{-rt}\,dt$**, serta **Pengantar Fungsi Rapat Peluang Kontinu 1D** ($\int_{-\infty}^\infty f(x)\,dx = 1$, ekspektasi $\mu$, varians $\sigma^2$).

---

## 3. Matriks Penguncian Batas Ruang Lingkup Lintas Rumpun (`Buku 09–14` vs `Buku 01–40`)

- **`Buku 09` vs `Buku 06` & `Buku 10` & `Buku 35`:** `Buku 09` menerima bukti TNR dari `Buku 06` untuk membuktikan ketunggalan selisih konstanta antiturunan pada selang terhubung, **dilarang** memakai integral tentu (`Buku 10`), **dilarang** memuat IBP/pecahan parsial/substitusi trigonometri (`Buku 11`), dan membatasi masalah nilai awal hanya pada $y' = f(x), y'' = a(t)$ eksplisit (PDB terpisahkan/linear orde-1 milik `Buku 35`).
- **`Buku 10` vs `Buku 12` & `Buku 33`:** `Buku 10` hanya mendefinisikan integral Riemann pada selang terbatas $[a,b]$ dengan integran terbatas; singularitas interior dibahas sebatas **diagnosis gagalnya hipotesis FTC** (evaluasi limit tak wajarnya milik `Buku 12`), dan kuadratur numerik dibatasi pada pengantar Midpoint/Trapezoid/Simpson (analisis galat lanjut, Romberg, & Gauss milik `Buku 33`).
- **`Buku 11` vs `Buku 09–10` & `Buku 12–14`:** `Buku 11` fokus murni pada arsitektur transformasi simbolik aljabar-trigonometri-rasional beserta identifikasi integral tak-elementer Liouville, menyuplai penuh $\int \sec x\,dx$ dan $\int \sec^3 x\,dx$ untuk `Buku 13–14`.
- **`Buku 12` vs `Buku 30`–`32` & `Buku 36` & `Buku 39`:** `Buku 12` menuntaskan konvergensi integral tak wajar Tipe I, II, dan Campuran serta fungsi Gamma & domain konvergensi Laplace sebagai fungsi integral berparameter, **tanpa** membahas deret kuasa/Taylor (`Buku 31–32`), uji rasio/akar deret umum (`Buku 30`), solusi PDB via transformasi Laplace (`Buku 36`), maupun residu kontur kompleks (`Buku 39`).
- **`Buku 13` vs `Buku 01, 05, 07` & `Buku 15, 19–21`:** `Buku 13` menuntaskan seluruh kalkulus kurva datar 1-parameter Kartesius, Parametrik, dan Kutub (garis singgung, kecekungan, luas, volume benda putar/irisan Cavalieri, panjang busur, luas permukaan putar); geometri vektor & kurva ruang 3D ($\mathbf{T},\mathbf{N},\mathbf{B}$, kelengkungan, torsi) milik `Buku 15` & `Buku 21`, sedangkan integral lipat dua/tiga dan luas permukaan umum $z = f(x,y)$ milik `Buku 19–21`.
- **`Buku 14` vs `Buku 10` & `Buku 19–28`:** `Buku 14` memodelkan besaran fisis/ekonomi/probabilistik yang tereduksi secara sah ke **integral satu peubah tunggal** melalui keseragaman nilai pada irisan berdimensi rendah (cakram, cincin radial, pias horizontal bendungan); kerapatan permukaan tak-homogen $\rho(x,y)$, momen inersia 2D/3D umum, dan kerja/fluks medan vektor adalah milik mutlak `Buku 19–28`.
