# Catatan Riset Materi — Buku 21: *Integral Garis dan Permukaan Fungsi Skalar*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 21.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 21.md` (`SHA256: 52349f7775752e1db6ff436fbc2350ada021cfc3c282bae12332d1b3caa12371` -> `52349f7775752e1db6ff436fbc2350ada021cfc3c282bae12332d1b3caa12c71`, `159` baris, `22` bab kerangka luar, `0` subbab).
- **Misi Strategis Buku 21 (Penutup Rumpun 03 & Penyelamat Kurva Ruang 3D):**
  - Hasil pembacaan penuh `Blueprint Buku 13.md` (kurva datar 2D) dan `Blueprint Buku 22.md` (*Medan Vektor* — yang langsung masuk ke $\mathbf{F}(x,y,z)$ tanpa kalkulus $\mathbf{r}(t)$) membuktikan bahwa **`Buku 21` memegang amanat ganda yang sangat krusial**:
    1. Menuntaskan secara utuh **Kalkulus Fungsi Bernilai Vektor Satu Parameter & Geometri Kurva Ruang 3D** ($\mathbf{r}(t)$, garis singgung, gerak ruang & Hukum II Kepler, panjang busur & reparametrisasi $\mathbf{r}(s)$, kerangka Frenet–Serret $\mathbf{T},\mathbf{N},\mathbf{B}$, kelengkungan $\kappa$, komponen percepatan $a_T, a_N$, dan torsi $\tau$);
    2. Menuntaskan secara mendalam **Integral Garis Fungsi Skalar $\int_C f\,ds$**, **Permukaan Parametrik $\mathbf{r}(u,v)$ & Luas Permukaan $dS = \|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv$**, serta **Integral Permukaan Fungsi Skalar $\iint_S g\,dS$**, sambil menjaga pagar besi terhadap integral kerja medan vektor (`Buku 24`), medan konservatif (`Buku 25`), serta Teorema Green, Stokes, dan Gauss (`Buku 26–28`)!

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-APEX5-MV-05` (`11_Arc_Length_Parameter_Curvature.tex`, `14_Parametrized_Surfaces.tex`, `14_Surface_Integrals.tex`) & `SRC-MIT1802-MV-07` (`Lec 5–6: Velocity, Acceleration, Kepler's Second Law`):**
   - Menurunkan Hukum II Kepler (luas sapuan per satuan waktu konstan pada gaya terpusat $\mathbf{a} \parallel \mathbf{r}$) hanya dalam tiga baris aturan hasil kali silang: $\frac{d}{dt}(\mathbf{r}\times\mathbf{v}) = \mathbf{v}\times\mathbf{v} + \mathbf{r}\times\mathbf{a} = \mathbf{0} + \mathbf{0} = \mathbf{0}$!
   - Membuktikan penguraian percepatan intrinsik $\mathbf{a}(t) = a_T \mathbf{T} + a_N \mathbf{N}$ dengan $a_T = \frac{\mathbf{v}\cdot\mathbf{a}}{\|\mathbf{v}\|} = \frac{d^2 s}{dt^2}$ dan $a_N = \frac{\|\mathbf{v}\times\mathbf{a}\|}{\|\mathbf{v}\|} = \kappa \|\mathbf{v}\|^2$ tanpa perlu menghitung turunan $\mathbf{T}'(t)$ yang rumit!
2. **`SRC-ACV-MV-04` (`S_Vector_ScalarLineIntegral.ptx`, `S_Vector_param_surf.ptx`, `S_Vector_Scalar_Surface_integral.ptx`):**
   - Membuktikan **invariansi penuh integral garis skalar $\int_C f\,ds$ dan integral permukaan skalar $\iint_S g\,dS$ terhadap reparametrisasi berorientasi sama maupun berlawanan** karena faktor $\|\mathbf{r}'(t(u))\| = \|\mathbf{r}'(t)\|\cdot |t'(u)|$ dan $\|\mathbf{r}_u\times\mathbf{r}_v\|$ membawa **nilai mutlak** Jacobian — berbeda fundamental dari integral kerja/fluks vektor di Rumpun 04 yang berganti tanda ketika orientasi dibalik!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Geometri Lengkap Heliks Lingkaran 3D $\mathbf{r}(t) = \langle a\cos t, a\sin t, bt\rangle$:**
   - Kelajuan konstan $\sqrt{a^2+b^2}$, reparametrisasi panjang busur $\mathbf{r}(s) = \left\langle a\cos\frac{s}{\sqrt{a^2+b^2}}, a\sin\frac{s}{\sqrt{a^2+b^2}}, \frac{bs}{\sqrt{a^2+b^2}}\right\rangle$, kelengkungan $\kappa = \frac{a}{a^2+b^2}$, dan torsi $\tau = \frac{b}{a^2+b^2}$.
2. **Verifikasi Tiga Parametrisasi Integral Garis Skalar $\int_C (x^2+y^2+z)\,ds$ pada Heliks $a=3, b=4$ ($t\in[0,\pi/2]$):**
   - Nilai analitik eksak $\frac{5\pi(9+\pi)}{2} \approx 95.359845708$ cocok 9 angka penting dengan kuadratur parametrisasi dipercepat non-linear $t(u)=\frac{\pi}{2}u^2$ (`95.359845678`) maupun parametrisasi berlawanan arah $t(v)=\frac{\pi}{2}-v$ (`95.359845708`)!
3. **Luas Permukaan Paraboloida ($13\pi/3$) & Torus Penuh ($4\pi^2 Rr$):**
   - Paraboloida $z = x^2+y^2$ di atas $x^2+y^2 \le 2$ menghasilkan $S = \frac{13\pi}{3} \approx 13.61356817$ (`kuadratur = 13.61356807`), sedangkan torus $\mathbf{r}(u,v) = \langle (R+r\cos v)\cos u, (R+r\cos v)\sin u, r\sin v\rangle$ menghasilkan $\|\mathbf{r}_u\times\mathbf{r}_v\| = r(R+r\cos v)$ dan luas $S = 4\pi^2 Rr$.
4. **Kontras Fisika Benda Pejal (`Buku 20`) vs Cangkang Tipis (`Buku 21`):**
   - Cangkang belahan bola homogen berjari-jari $R$ memiliki sentroid $\bar z = \frac{1}{2}R$ (lebih tinggi dari belahan bola pejal $\bar z = \frac{3}{8}R$!), cangkang berkerapatan $\sigma = kz$ memiliki $\bar z = \frac{2}{3}R$, dan bola berongga tipis bermassa $M$ memiliki momen inersia $I_z = \frac{2}{3}MR^2 > \frac{2}{5}MR^2$!

---

## 4. Rencana Arsitektur 22 Bab (`127 Subbab`) — Buku 21

1. **Bab 1 — Fungsi Bernilai Vektor $\mathbf{r}(t)$ dan Kurva Ruang: Domain, Proyeksi Silindris, dan Heliks** (`6` subbab)
2. **Bab 2 — Limit, Turunan $\mathbf{r}'(t)$, Garis Singgung Kurva Ruang, dan Aturan Diferensiasi Kali Titik-Silang** (`6` subbab)
3. **Bab 3 — Integrasi Vektor, Gerak Partikel di Ruang ($\mathbf{v}, \mathbf{a}$), dan Bukti Vektor Hukum II Kepler** (`5` subbab)
4. **Bab 4 — Panjang Busur Kurva Ruang $ds = \|\mathbf{r}'(t)\|\,dt$ dan Reparametrisasi Panjang Busur Alami $\mathbf{r}(s)$** (`6` subbab)
5. **Bab 5 — Kerangka Bergerak Frenet–Serret ($\mathbf{T}, \mathbf{N}, \mathbf{B}$), Kelengkungan $\kappa$, Torsi $\tau$, dan Komponen $a_T, a_N$** (`7` subbab)
6. **Bab 6 — Definisi Jumlah Riemann Integral Garis Fungsi Skalar $\int_C f\,ds$ dan Tafsir Luas Tirai Melengkung** (`6` subbab)
7. **Bab 7 — Evaluasi Integral Garis Skalar di $\mathbb{R}^2$ dan $\mathbb{R}^3$ pada Kurva Mulus dan Kurva Majemuk Sepotong-Mulus** (`6` subbab)
8. **Bab 8 — Invariansi $\int_C f\,ds$ terhadap Reparametrisasi dan Ketakpekaan terhadap Pembalikan Orientasi** (`5` subbab)
9. **Bab 9 — Aplikasi Mekanika Kawat Melengkung 3D: Massa, Pusat Massa $(\bar x,\bar y,\bar z)$, dan Momen Inersia** (`6` subbab)
10. **Bab 10 — Bentuk Diferensial Koordinat $\int_C P\,dx, \int_C Q\,dy, \int_C R\,dz$ vs $\int_C f\,ds$ dan Batas ke `Buku 24`** (`6` subbab)
11. **Bab 11 — Permukaan Parametrik $\mathbf{r}(u,v)$: Grafik, Silinder, Bola, Kerucut, Torus, dan Permukaan Putar 3D** (`5` subbab)
12. **Bab 12 — Kurva Kisi $(u,v)$, Vektor Singgung $\mathbf{r}_u, \mathbf{r}_v$, Vektor Normal $\mathbf{r}_u\times\mathbf{r}_v$, dan Titik Singular** (`6` subbab)
13. **Bab 13 — Elemen Luas Permukaan $dS = \|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv$ dan Rumus Khusus Grafik $\sqrt{1+f_x^2+f_y^2}\,dA$** (`6` subbab)
14. **Bab 14 — Menghitung Luas Permukaan Lengkung Umum, Potongan Silinder-Bola Viviani, dan Torus** (`7` subbab)
15. **Bab 15 — Definisi Jumlah Riemann Integral Permukaan Fungsi Skalar $\iint_S g(x,y,z)\,dS$ dan Sifat Invariansinya** (`6` subbab)
16. **Bab 16 — Teknik Evaluasi $\iint_S g\,dS$ pada Permukaan Eksplisit, Silindris, Bola, dan Permukaan Gabungan** (`6` subbab)
17. **Bab 17 — Massa, Pusat Massa, dan Momen Inersia Cangkang Tipis 3D (Kontras Cangkang Berongga vs Benda Pejal)** (`5` subbab)
18. **Bab 18 — Nilai Rata-Rata Permukaan, Beban Termal/Tekanan Skalar pada Kubah, dan Hampiran Kuadratur Permukaan** (`6` subbab)
19. **Bab 19 — Katalog Kesalahan Umum: Lupa Faktor $\|\mathbf{r}'\|$ atau $\|\mathbf{r}_u\times\mathbf{r}_v\|$ serta Parametrisasi Menutup Ganda** (`5` subbab)
20. **Bab 20 — Peta Besar Integrasi Skalar ($\int_a^b, \int_C ds, \iint_D dA, \iint_S dS, \iiint_E dV$) & Jembatan ke Rumpun 04 (`Buku 22–28`)** (`6` subbab)
21. **Bab 21 — Latihan Terpadu Lintas Topik: Pegas Heliks, Kawat Tak-Homogen, Kubah Paraboloida, dan Cangkang Bola** (`5` subbab)
22. **Bab 22 — Studi Kasus Komprehensif: Desain Reflektor Antena Paraboloida Satelit — Panjang Rusuk, Luas Panel, dan Inersia** (`5` subbab)
