# Catatan Riset Materi — Buku 13: *Aplikasi Integral pada Luas, Volume, dan Panjang Kurva*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 13.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/02. Kalkulus Integral/Blueprint Buku 13.md` (`SHA256: 0dccd0c0bfb14308f7e55224ad945ba034a3ca49017eba00f198a10c5b4cef87`, `132` baris, `18` bab kerangka luar, `0` subbab).
- **Misi Buku 13 & Temuan Lintas-Buku Paling Krusial:**
  - Di satu sisi, draf lama `Blueprint Buku 13.md` memiliki fondasi geometri Kartesius yang sangat kuat: filosofi "iris–aproksimasi–jumlahkan–limitkan", luas pias vertikal vs horizontal, luas bertanda vs luas geometris, volume irisan melintang Cavalieri, cakram, cincin (*washer*) bersumbu geser, kulit silinder (*shells*), perbandingan cakram vs kulit, panjang busur Kartesius, luas permukaan putar Frustum, serta bab istimewa **Verifikasi Dimensi dan Uji Kasus Batas**.
  - Di sisi lain, hasil audit lintas 40 buku menemukan bahwa **Rumpun 01 (`Buku 01`, `Buku 05`, `Buku 07`) secara eksplisit menyerahkan seluruh kalkulus diferensial & integral kurva parametrik 2D dan koordinat kutub kepada `Buku 13`**, sementara Rumpun 03 (`Buku 19–21`) langsung mengasumsikannya telah dikuasai saat masuk ke koordinat silinder/bola (`Buku 20`) dan kurva ruang 3D (`Buku 15` & `Buku 21`).
  - Karena draf lama `Buku 13` hanya menaruh **1 bab tipis gabungan polar** dan **0 bab khusus kalkulus kurva parametrik**, penataan menjadi **`23 bab` (`135 subbab`)** memulihkan secara utuh **Kalkulus Kurva Parametrik (3 bab)** + **Kalkulus Koordinat Kutub (3 bab)** + **Teorema Geometri Pappus–Guldinus (1 bab)** tanpa membuang satu pun bab emas dari draf lama!

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-MIT1801-INT-06` (`unit3_who_sept24.pdf` Chunks `2–3`, `lec30.pdf`, `lec31.pdf`, `lec32.pdf`):**
   - **Cara Sulit vs Cara Mudah Pias Luas (`unit3_who_sept24.pdf` Lec 21 Ex 1):** Daerah antara $x = y^2$ dan $y = x - 2$ membutuhkan **dua integral terpisah** jika diiris vertikal ($\int_0^1 2\sqrt{x}\,dx + \int_1^4 (\sqrt{x}-x+2)\,dx$), namun luluh menjadi **satu integral polinomial tunggal** $\int_{-1}^2 (y + 2 - y^2)\,dy = \frac{9}{2}$ jika diiris horizontal!
   - **Paradoks Ketidak-invarianan Skala Kawah Penyihir (`unit3_who_sept24.pdf` Lec 22 Ex 1):** Putaran $y = x^2$ ($0 \le y \le a$) mengelilingi sumbu-$y$ menghasilkan $V = \frac{\pi}{2}a^2$. Mengganti $a = 1\text{ m}$ ($1571\text{ L}$) menjadi $a = 100\text{ cm}$ secara mentah memberikan $15.7\text{ L}$ — meleset $100\times$ karena dalam $y = k x^2$, koefisien $k = 1\text{ m}^{-1} = 0.01\text{ cm}^{-1}$ menyimpan dimensi $[\text{panjang}]^{-1}$! Contoh tak tergantikan untuk bab **Verifikasi Dimensi**.
   - **Teorema Zona Bola / Kulit Jeruk Archimedes (`lec31.pdf` Ex 3):** Pada bola berjari-jari $R$, $y = \sqrt{R^2-x^2}$ dan $ds = \frac{R}{\sqrt{R^2-x^2}}\,dx$, sehingga $2\pi y\,ds = 2\pi R\,dx$ **konstan terhadap posisi $x$**! Akibatnya $S = \int_a^b 2\pi R\,dx = 2\pi R(b-a)$ hanya bergantung pada tebal irisan $h = b-a$.
2. **`SRC-APEX5-INT-04` (`text/09_Parametric_Calculus.tex` `L1–L265`, `text/09_Polar_Intro.tex` `L367–L400`, `text/09_Polar_Calculus.tex` `L1–L299`):**
   - **Jebakan Turunan Kedua Parametrik:** $\frac{d^2y}{dx^2} = \frac{\frac{d}{dt}(dy/dx)}{dx/dt}$, **BUKAN** $\frac{d^2y/dt^2}{d^2x/dt^2}$!
   - **Jebakan Luas Permukaan Putar Frustum:** Jari-jari putar terhadap sumbu-$x$ adalah $y$, dikalikan **panjang miring unsur busur $ds$** ($2\pi y\,ds$), **BUKAN** $2\pi y\,dx$ (kesalahan tangga mendatar yang selalu meleset sebesar faktor $\sqrt{1+(y')^2}$!).
   - **Tiga Jebakan Klasik Titik Potong & Luas Koordinat Kutub:** (a) Titik kutub $r = 0$ dicapai kedua kurva pada sudut $\theta_1 \neq \theta_2$ sehingga lolos dari persamaan aljabar $f(\theta)=g(\theta)$; (b) Titik yang sama ditempati sebagai $(r, \theta)$ oleh kurva pertama dan $(-r, \theta+\pi)$ oleh kurva kedua; (c) Kurva mawar $r = \cos(2\theta)$ atau lingkaran $r = 2a\cos\theta$ terlukis **dua kali** jika diintegralkan buta pada $[0, 2\pi]$ bukannya $[-\pi/2, \pi/2]$!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Verifikasi Ganda Cincin Horizontal vs Kulit Silinder Vertikal Bersumbu Geser (`x = -1`):**
   - Daerah antara $y = x^2$ dan $y = 2x$ ($0 \le x \le 2, 0 \le y \le 4$) diputar mengelilingi garis vertikal $x = -1$:
     - Metode Cincin (terhadap $y$): $R_{\text{luar}}(y) = \sqrt{y}+1$, $R_{\text{dalam}}(y) = \frac{y}{2}+1 \implies V = \pi\int_0^4 \left[(\sqrt{y}+1)^2 - (\tfrac{y}{2}+1)^2\right]dy = \frac{16\pi}{3}$.
     - Metode Kulit Silinder (terhadap $x$): jari-jari $x + 1$, tinggi $2x - x^2 \implies V = 2\pi\int_0^2 (x+1)(2x-x^2)\,dx = \frac{16\pi}{3}$ (identik eksak!).
2. **Panjang Busur Eksak Parabola Semikubik Parametrik (`MIT 18.01 Lec 31 Ex 1`):**
   - Untuk $x = t^2, y = t^3$ ($0 \le t \le 1$), $ds = \sqrt{4t^2 + 9t^4}\,dt = t\sqrt{4+9t^2}\,dt$ menghasilkan $L = \frac{13^{3/2} - 8}{27}$ secara elementer meskipun di ujung $t=0$ kurva memiliki titik tancap (*cusp*).
3. **Invariansi Zona Bola Archimedes pada Bola Berjari-Jari $R$ (`S = 2*pi*R*(b - a)`):**
   - Pada $R = 3$ dan sabuk tak-simetris $[-1.5, 1.0]$ setebal $h = 2.5$, integrasi numerik langsung $\int_{-1.5}^{1.0} 2\pi\sqrt{9-x^2}\sqrt{1+\frac{x^2}{9-x^2}}\,dx$ menghasilkan tepat $15\pi$ hingga 14 angka penting.
4. **Luas Daerah Kutub & Keliling Eksak Kardioida:**
   - Daerah di dalam lingkaran $r = 3\sin\theta$ dan di luar kardioida $r = 1+\sin\theta$ berpotongan pada $\theta = \frac{\pi}{6}, \frac{5\pi}{6}$ dan memiliki luas eksak $A = \frac{1}{2}\int_{\pi/6}^{5\pi/6} \big(9\sin^2\theta - (1+\sin\theta)^2\big)\,d\theta = \pi$; keliling penuh kardioida $r = a(1+\cos\theta)$ menggunakan $\sqrt{2a^2(1+\cos\theta)} = 2a|\cos(\theta/2)|$ menghasilkan eksak $8a$.

---

## 4. Rencana Arsitektur 23 Bab (`135 Subbab`) — Buku 13

1. **Bab 1 — Prinsip Iris-Aproksimasi-Integralkan sebagai Mesin Geometri Kalkulus** (`6` subbab)
2. **Bab 2 — Luas Daerah di Antara Dua Kurva dengan Pias Vertikal ($dx$)** (`5` subbab)
3. **Bab 3 — Luas Daerah dengan Pias Horizontal ($dy$) dan Daerah Multi-Perpotongan** (`6` subbab)
4. **Bab 4 — Luas Bertanda vs Luas Geometris Total serta Masalah Pembagian Luas Setara** (`6` subbab)
5. **Bab 5 — Volume Benda Pejal dengan Penampang Melintang Diketahui dan Prinsip Cavalieri** (`7` subbab)
6. **Bab 6 — Volume Benda Putar I: Metode Cakram pada Sumbu Koordinat** (`6` subbab)
7. **Bab 7 — Volume Benda Putar II: Metode Cincin (*Washer*) untuk Daerah Berongga** (`6` subbab)
8. **Bab 8 — Rotasi Mengelilingi Garis Sejajar Sumbu ($y = c$ atau $x = d$) dan Geometri Jari-Jari Geser** (`5` subbab)
9. **Bab 9 — Volume Benda Putar III: Metode Kulit Silinder (*Cylindrical Shells*)** (`6` subbab)
10. **Bab 10 — Strategi Pemilihan Metode Cakram-Cincin vs Kulit Silinder dan Verifikasi Dua Arah** (`5` subbab)
11. **Bab 11 — Panjang Busur Kurva Kartesius $y = f(x)$ dan $x = g(y)$ serta Fungsi Panjang Busur $s(x)$** (`6` subbab)
12. **Bab 12 — Luas Permukaan Putar: Geometri Kerucut Terpancung (*Frustum*) dan Zona Bola Archimedes** (`6` subbab)
13. **Bab 13 — Verifikasi Dimensi, Invariansi Skala Satuan, dan Uji Kasus Batas Geometris** (`6` subbab)
14. **Bab 14 — Kurva Parametrik Bidang: Orientasi Gerak, Garis Singgung, dan Kecekungan $\frac{d^2y}{dx^2}$** (`5` subbab)
15. **Bab 15 — Luas Daerah dan Panjang Busur pada Kurva Parametrik (Sikloid, Astroid, Involuta)** (`7` subbab)
16. **Bab 16 — Volume dan Luas Permukaan Benda Putar dari Kurva Parametrik** (`6` subbab)
17. **Bab 17 — Kalkulus Diferensial dalam Koordinat Kutub: Kemiringan $\frac{dy}{dx}$ dan Garis Singgung di Kutub** (`6` subbab)
18. **Bab 18 — Luas Juring Kutub $\frac{1}{2}\int r^2\,d\theta$ dan Kehati-hatian Periode Penelusuran Kurva** (`6` subbab)
19. **Bab 19 — Titik Potong Kurva Kutub (Jebakan Kutub & Representasi Ganda) dan Luas Antara Dua Kurva Kutub** (`7` subbab)
20. **Bab 20 — Panjang Busur dan Luas Permukaan Putar dalam Koordinat Kutub** (`6` subbab)
21. **Bab 21 — Hampiran Kuadratur Numerik untuk Integral Panjang Busur Elips dan Geometri Tak-Elementer** (`5` subbab)
22. **Bab 22 — Teorema Geometri Pappus–Guldinus dan Jembatan Menuju Sentroid di `Buku 14`** (`6` subbab)
23. **Bab 23 — Sintesis Pemodelan Geometri Integral Satu Peubah dan Peta Menuju Integral Lipat (`Buku 19–21`)** (`5` subbab)
