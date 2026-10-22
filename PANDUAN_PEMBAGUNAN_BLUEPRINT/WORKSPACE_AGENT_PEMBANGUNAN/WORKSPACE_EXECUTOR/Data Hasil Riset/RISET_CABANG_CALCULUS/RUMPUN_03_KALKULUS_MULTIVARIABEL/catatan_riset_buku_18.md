# Catatan Riset Materi — Buku 18: *Optimasi Multivariabel dan Pengali Lagrange*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 18.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 18.md` (`SHA256: 78e5a062d3e249f8d61e3602aa8617725b412f8cd4236c2e9624e5571809d058`, `145` baris, `20` bab kerangka luar, `0` subbab).
- **Misi Buku 18:** Menjadi puncak aplikasi kalkulus diferensial multivariabel: optimasi tak-terkendala (titik kritis stasioner & non-diferensiabel, bentuk kuadratik, Uji Turunan Kedua Hessian & kriteria minor utama Sylvester, resolusi titik degenerat $D=0$), **Regresi Kuadrat Terkecil (*Ordinary Least Squares*)**, optimasi global pada domain kompak berbatas & tak-terbatas koersif, **Metode Pengali Lagrange (1 & 2 kendala persamaan)**, **kegagalan syarat regularitas $\nabla g = \mathbf{0}$**, **tafsir ekonomi harga bayangan $\lambda = df^*/dc$**, **kendala ketaksamaan $g(\mathbf{x})\le c$**, serta **jembatan metode penurunan gradien menuju `Buku 33` Bab 19**.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP3-PD-02` (`clp_partial_derivs.tex`, `L5708–L8466`) & `SRC-ACV-MV-04` (`S_mv_deriv_optimization.ptx`, `S_mv_deriv_lagrange_mult.ptx`):**
   - Menurunkan Uji Turunan Kedua 2D lewat melengkapkan kuadrat bentuk Hessian $Q(h,k) = A h^2 + 2B hk + C k^2 = A\left(h + \frac{B}{A}k\right)^2 + \frac{AC - B^2}{A}k^2$ yang menjelaskan secara transparan **mengapa** $D = f_{xx}f_{yy} - f_{xy}^2 > 0$ menjamin tanda seragam di segala arah dan mengapa tanda $f_{xx}$ membedakan mangkuk cekung ke atas ($f_{xx}>0$) dari kubah cekung ke bawah ($f_{xx}<0$)!
   - Membuktikan Teorema Dua Pengali Lagrange (`L8217–L8330`): pada kurva potong reguler $g = h = 0$ dengan $\nabla g \times \nabla h \neq \mathbf{0}$, komplemen ortogonal garis singgung $\mathcal{T}^\perp$ direntang oleh $\nabla g$ dan $\nabla h$, sehingga $\nabla f \in \mathcal{T}^\perp \iff \nabla f = \lambda\nabla g + \mu\nabla h$.
2. **`SRC-MIT1802-MV-07` (`1f1dc7085b5af1c44b692f037b2810f9_least_sq_intrpol.pdf`, 4 halaman penuh):**
   - Menurunkan persamaan normal regresi garis lurus $(\sum x_i^2)a + (\sum x_i)b = \sum x_i y_i,\; (\sum x_i)a + n b = \sum y_i$ murni dengan aturan rantai tanpa menjabarkan kuadrat secara berantakan, membuktikan keterpecahan tunggalnya ketika tidak semua $x_i$ identik ($\det H = 4n\sum(x_i-\bar x)^2 > 0$), serta memperluasnya ke polinomial $a_0 + a_1 x + a_2 x^2$ dan bidang regresi $z = a_1 + a_2 x + a_3 y$.
3. **`SRC-MATHLIB4-MV-06` (`LagrangeMultipliers.lean`, `L87–L133`):**
   - Teorema formal `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt` menghasilkan pasangan tak-nol $(\kappa, \lambda) \neq (0,0)$ dengan $\kappa \nabla f + \lambda \nabla g = \mathbf{0}$ — membuktikan secara mutlak bahwa pembagian dengan $\kappa$ ($\nabla f = \tilde\lambda\nabla g$) **hanya sah jika gradien kendala bebas linear ($\nabla g \neq \mathbf{0}$)**; oleh sebab itu titik singular kendala $\nabla g = \mathbf{0}$ **wajib dimasukkan secara terpisah ke daftar kandidat**!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Regresi Kuadrat Terkecil Eksak (`MIT 18.02 Supp Note LS`):**
   - Data $(0,1),(1,2),(2,5),(3,6)$ memberi sistem normal $14a + 6b = 30,\; 6a + 4b = 14$ berdeterminan Hessian $\det\begin{pmatrix}28 & 12\\ 12 & 8\end{pmatrix} = 80 > 0$, solusi minimum global tunggal $a = \frac{9}{5}, b = \frac{4}{5}$, dan residu kuadrat minimum $D_{\min} = \frac{4}{5}$.
2. **Identitas Sensitivitas Harga Bayangan $\frac{df^*}{dc} = \lambda$:**
   - Memaksimumkan $f(x,y) = x y^2$ terhadap anggaran $x + 2y = c$ ($x,y>0$) menghasilkan $x^* = \frac{c}{3}, y^* = \frac{c}{3}, \lambda = \frac{c^2}{9}$, dan nilai optimal $f^*(c) = \frac{c^3}{27}$ yang memenuhi $\frac{df^*}{dc} = \frac{c^2}{9} = \lambda$ secara eksak.
3. **Kegagalan Kualifikasi Kendala di Titik Tancap $g(x,y) = y^2 - x^3 = 0$:**
   - Meminimumkan $f(x,y) = x$ pada kurva $y^2 = x^3$ mencapai minimum global sejati di $(0,0)$ ($f_{\min}=0$), tetapi sistem naif $(1,0) = \lambda(-3x^2, 2y)$ tidak memiliki solusi real di $(0,0)$ karena $\nabla g(0,0) = (0,0)$!
4. **Jebakan Pembagian Nol $(1-\lambda)$ pada Dua Pengali Lagrange ($x^2+y^2 = 1 \cap x+y+z = 1$):**
   - Untuk $f(x,y,z) = x^2+y^2+z^2$, sistem $2(1-\lambda)x = \mu,\; 2(1-\lambda)y = \mu,\; 2z = \mu$ memiliki **dua cabang**:
     - Cabang $\lambda \neq 1 \implies x = y$ menghasilkan $\left(-\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 1+\sqrt{2}\right)$ (**maksimum global** $d^2 = 4+2\sqrt{2} \approx 6.8284$) dan $\left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 1-\sqrt{2}\right)$ (**maksimum lokal sekunder** $d^2 = 4-2\sqrt{2} \approx 1.1716$);
     - Cabang $\lambda = 1 \implies \mu = 0 \implies z = 0$ menghasilkan **dua minimum global sejati** $(1,0,0)$ dan $(0,1,0)$ dengan $d_{\min}^2 = 1$ — yang hilang total jika pembagian dengan $(1-\lambda)$ dilakukan secara buta!

---

## 4. Rencana Arsitektur 20 Bab (`118 Subbab`) — Buku 18

1. **Bab 1 — Anatomi Masalah Optimasi Multivariabel: Ekstrem Lokal, Ekstrem Global, dan Domain Fisibel** (`6` subbab)
2. **Bab 2 — Titik Kritis Tak-Terkendala: Titik Stasioner $\nabla f = \mathbf{0}$ dan Titik Tak-Terdiferensialkan** (`6` subbab)
3. **Bab 3 — Geometri Titik Pelana (*Saddle Point*), Bentuk Kuadratik Biner, dan Pelengkapan Kuadrat** (`5` subbab)
4. **Bab 4 — Uji Turunan Kedua Dua Peubah ($D = f_{xx}f_{yy} - f_{xy}^2$) dan Bukti Analitiknya** (`6` subbab)
5. **Bab 5 — Ketika Uji Turunan Kedua Tak Menyimpulkan ($D = 0$): Analisis Tanda Langsung & Suku Orde Lanjut** (`7` subbab)
6. **Bab 6 — Matriks Hessian $n$ Peubah, Kriteria Minor Utama Terdepan Sylvester, dan Konveksitas Fungsi** (`6` subbab)
7. **Bab 7 — Regresi Kuadrat Terkecil (*Ordinary Least Squares*): Garis, Polinomial, dan Bidang Data Berderau** (`6` subbab)
8. **Bab 8 — Teorema Nilai Ekstrem pada Himpunan Kompak dan Protokol Tiga Langkah Parametrisasi Batas** (`6` subbab)
9. **Bab 9 — Optimasi Global pada Domain Terbuka atau Tak-Terbatas: Kriteria Koersivitas di Tak-Hingga** (`6` subbab)
10. **Bab 10 — Geometri Singgungan Kurva Ketinggian dan Teorema Satu Pengali Lagrange ($\nabla f = \lambda \nabla g$)** (`7` subbab)
11. **Bab 11 — Strategi Aljabar Sistem Lagrange Non-Linear dan Jebakan Pembagian Peubah Bernilai Nol** (`6` subbab)
12. **Bab 12 — Syarat Regularitas Kendala ($\nabla g \neq \mathbf{0}$), Titik Tancap Singular, dan Fenomena Fritz John** (`6` subbab)
13. **Bab 13 — Makna Fisis dan Ekonomi Pengali $\lambda$: Harga Bayangan (*Shadow Price*) $\lambda = df^*/dc$** (`5` subbab)
14. **Bab 14 — Optimasi dengan Dua Kendala Persamaan ($\nabla f = \lambda\nabla g + \mu\nabla h$) di Ruang $\mathbb{R}^3$** (`6` subbab)
15. **Bab 15 — Optimasi dengan Kendala Ketaksamaan $g(\mathbf{x}) \le c$: Kandidat Interior vs Batas Aktif (Pengantar KKT)** (`6` subbab)
16. **Bab 16 — Perbandingan Strategi Substitusi Eliminasi Peubah vs Metode Pengali Lagrange** (`5` subbab)
17. **Bab 17 — Intuisi Geometri Metode Penurunan Gradien (*Steepest Descent*) dan Batas Delegasi ke `Buku 33` Bab 19** (`6` subbab)
18. **Bab 18 — Katalog Kesalahan Umum: Mengklaim Kritikus Tunggal Pasti Ekstrem Global tanpa Kompak/Konveks** (`5` subbab)
19. **Bab 19 — Latihan Terpadu Lintas Topik: Geometri Minimum, Regresi Data, Alokasi Anggaran, dan Dua Kendala** (`6` subbab)
20. **Bab 20 — Studi Kasus Komprehensif: Desain Bejana Tekan Biaya Minimum & Alokasi Produksi Multi-Sumber Daya** (`6` subbab)
