# Catatan Riset Materi — Buku 28: *Teorema Divergensi Gauss*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 28.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 28.md` (`SHA256: 3afff4ef06c3d8f409efb87d8fefba7848d78c1a3a66ae2ecf7756813675842f`, `125` baris, **`17` bab kerangka luar [MELANGGAR BATAS BAWAH `18` BAB PASAL 8]**, `0` subbab).
- **Perbaikan Struktural Krusial (`17 bab` $\to$ **`20 bab, 118 subbab`**):**
  - Memperbaiki pelanggaran Pasal 8 Master Spec (`17 < 18` bab) secara substantif dengan melengkapi **Teknik Penutupan Permukaan Terbuka (*Surface Capping*)**, **Daerah Berongga & Hukum Gauss Monopol Titik Singular $4\pi$**, **Penurunan Persamaan Kontinuitas, Persamaan Panas 3D, Prinsip Apung Archimedes (`CLP-4`), dan Empat Persamaan Maxwell Utuh (`MIT 18.02 V15`)**, serta **menjaga amanat penuh `Buku 28` sebagai pemilik tunggal perbandingan terpadu lima teorema dasar kalkulus & pengantar bentuk diferensial eksterior $\int_{\partial M}\omega = \int_M d\omega$ (`CLP-4 Appendix` & `Mathlib4`)** sebagai mahkota penutup Rumpun 04!

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-CLP4-THM-02` (`clp_integral_theorems.tex`, `L1850–L3667`, & `clp_diff_forms.tex`), `SRC-MATHLIB4-VEC-05` (`DivergenceTheorem.lean`, `VectorField.lean`), & `SRC-MIT1802-VEC-06` (`V10`, `V14`, `V15`):**
   - **Teknik *Surface Capping* untuk Permukaan Terbuka (`MIT 18.02 V10` & `CLP-4`):** Jika $S_1$ permukaan terbuka rumit (kubah paraboloida, permukaan guchi/botol, hemisfer miring), tutup $S_1$ dengan cakram datar $S_2$ sehingga $\partial E = S_1 \cup S_2$ tertutup keluar, lalu hitung:
     $$\iint_{S_1} \mathbf{F}\cdot d\mathbf{S} = \iiint_E (\nabla\cdot\mathbf{F})\,dV - \iint_{S_2} \mathbf{F}\cdot d\mathbf{S}!$$
   - **Hukum Gauss Monopol Kuadrat Terbalik pada Permukaan Tertutup Sembarang (`CLP-4 L2680–L2778` & `MIT 18.02 V15`):** Untuk $\mathbf{E}(\mathbf{r}) = \frac{q}{4\pi\varepsilon_0}\frac{\mathbf{r}}{\|\mathbf{r}\|^3}$, menggali bola kecil $B_\varepsilon(\mathbf{0})$ di dalam benda pejal sembarang $E$ membuktikan:
     $$\oiint_{\partial E} \mathbf{E}\cdot d\mathbf{S} = \begin{cases} q/\varepsilon_0, & \mathbf{0} \in E^\circ, \\ 0, & \mathbf{0} \notin \overline{E}, \end{cases}$$
     sekaligus membuktikan bahwa $\mathbf{E}$ **TIDAK MUNGKIN memiliki potensial vektor $\nabla\times\mathbf{A}$ di $\mathbb{R}^3\setminus\{\mathbf{0}\}$** meskipun $\nabla\cdot\mathbf{E} = 0$ di setiap titik $\mathbf{r} \neq \mathbf{0}$!
   - **Bukti Elegan Prinsip Apung Archimedes pada Benda Bentuk Sembarang (`CLP-4 L2923–L3030`):** Gaya tekan hidrostatik total $\mathbf{F}_{\text{apung}} = -\oiint_{\partial E} p\,\mathbf{n}\,dS$ dengan $p(z) = p_0 - \rho g z$ diubah oleh Teorema Divergensi komponen-demi-komponen menjadi $-\iiint_E \nabla p\,dV = \langle 0, 0, \rho g\,\text{Vol}(E)\rangle$ — tepat seberat fluida yang dipindahkan, tanpa asumsi bentuk kubus/silinder sama sekali!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **Fluks Kubah Terbuka via *Surface Capping*:** Pada $\mathbf{F} = \langle xz + y^3\cos z, yz - e^{x^2}, z^2 + 1\rangle$ menembus kubah $z = 4 - x^2 - y^2 \ge 0$ ke atas, $\nabla\cdot\mathbf{F} = 4z$ memberi $\iiint_E 4z\,dV = \frac{128\pi}{3}$ dan fluks tutup bawah $z=0$ ke bawah memberi $-4\pi$, sehingga $\iint_{\text{kubah}} \mathbf{F}\cdot d\mathbf{S} = \frac{128\pi}{3} - (-4\pi) = \frac{140\pi}{3} \approx 146.607657$ (terverifikasi integral permukaan langsung kubah `146.607992`!).
   - **Fluks Monopol Kubus Satuan $[-1,1]^3$ vs Kubus Tergesernya $[2,4]\times[-1,1]^2$:** Terverifikasi kuadratur 6 sisi kubus bahwa fluks $\frac{\mathbf{r}}{r^3}$ pada kubus yang melingkupi $(0,0,0)$ bernilai tepat $4\pi \approx 12.5663706$, sedangkan pada kubus yang digeser ke luar $(0,0,0)$ bernilai tepat $0$!
   - **Prinsip Apung Archimedes & Rumus Volume $\text{Vol}(E) = \frac{1}{3}\oiint_{\partial E}\mathbf{r}\cdot d\mathbf{S}$:** Terverifikasi analitik & numerik pada elipsoida miring umum.
   - **Sintesis Mahkota Lima Teorema Dasar Kalkulus (`CLP-4 Appendix` & `Mathlib4`):** Rantai kompleks de Rham $C^\infty(\mathbb{R}^3) \xrightarrow{\nabla} \mathfrak{X}(\mathbb{R}^3) \xrightarrow{\nabla\times} \mathfrak{X}(\mathbb{R}^3) \xrightarrow{\nabla\cdot} C^\infty(\mathbb{R}^3)$ dengan $d^2 = 0$ menyatukan **FTC, FTCLI, Green, Stokes, dan Gauss** sebagai satu rumus tunggal $\int_M d\omega = \int_{\partial M} \omega$!

---

## 3. Rencana Arsitektur 20 Bab (`118 Subbab`) — Buku 28

1. **Bab 1 — Permukaan Tertutup Sepotong-Mulus $\partial E$ dan Konvensi Orientasi Normal Satuan Keluar (*Outward Normal*)** (`6` subbab)
2. **Bab 2 — Pernyataan Teorema Divergensi Gauss $\oiint_{\partial E}\mathbf{F}\cdot d\mathbf{S} = \iiint_E (\nabla\cdot\mathbf{F})\,dV$ dan Intuisi Kotak Infinitesimal** (`6` subbab)
3. **Bab 3 — Bukti Lengkap Teorema Divergensi pada Daerah Sederhana Tiga Arah ($x$-Simple, $y$-Simple, $z$-Simple) & Gabungannya** (`6` subbab)
4. **Bab 4 — Mengubah Fluks Enam Sisi / Permukaan Rumit Menjadi Satu Integral Lipat Tiga Sederhana** (`6` subbab)
5. **Bab 5 — Rumus Volume Benda Pejal via Fluks Permukaan ($\text{Vol}(E) = \oiint_{\partial E} x\,\hat{\mathbf{i}}\cdot d\mathbf{S} = \frac{1}{3}\oiint_{\partial E}\mathbf{r}\cdot d\mathbf{S}$)** (`5` subbab)
6. **Bab 6 — Teknik Penutupan Permukaan Terbuka (*Surface Capping*): Trik Ampuh Menghitung Fluks Kubah, Corong, dan Botol** (`7` subbab)
7. **Bab 7 — Daerah Pejal Berongga (*Cavity Domains*): Mengapa Batas Rongga Dalam Berorientasi Masuk ke Pusat Rongga?** (`6` subbab)
8. **Bab 8 — Medan Kuadrat Terbalik Singular $\frac{\mathbf{r}}{\|\mathbf{r}\|^3}$, Sudut Ruang $4\pi$, dan Hukum Gauss Elektrostatika & Gravitasi** (`7` subbab)
9. **Bab 9 — Rintangan Topologi 3D Kedua: Mengapa Monopol Titik $\nabla\cdot\mathbf{B}=0$ di $\mathbb{R}^3\setminus\{\mathbf{0}\}$ Gagal Punya Potensial Vektor $\nabla\times\mathbf{A}$!** (`6` subbab)
10. **Bab 10 — Definisi Intrinsik Divergensi $\nabla\cdot\mathbf{F}(P) = \lim_{|B_\varepsilon|\to 0}\frac{1}{|B_\varepsilon|}\oiint_{\partial B_\varepsilon}\mathbf{F}\cdot d\mathbf{S}$ dan Penurunan Rumus Silinder/Bola** (`6` subbab)
11. **Bab 11 — Penurunan Hukum Kekekalan Massa & Persamaan Kontinuitas $\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0$** (`5` subbab)
12. **Bab 12 — Penurunan Persamaan Difusi & Konduksi Panas 3D $\frac{\partial u}{\partial t} = \alpha\nabla^2 u$ (Jembatan ke `Buku 39`)** (`6` subbab)
13. **Bab 13 — Bukti Vektor Prinsip Apung Archimedes pada Benda Tenggelam Bentuk Sembarang & Teorema Gradien Tekanan** (`5` subbab)
14. **Bab 14 — Identitas Green 3D, Fungsi Harmonik, Prinsip Nilai Rata-Rata Bola, dan Ketunggalan Persamaan Poisson** (`6` subbab)
15. **Bab 15 — Empat Persamaan Maxwell dalam Bentuk Integral dan Bentuk Diferensial: Mahkota Fisika Klasik** (`6` subbab)
16. **Bab 16 — Kapan Teorema Divergensi Gagal? (Permukaan Belum Tertutup, Singularitas Terlupakan di Dalam $E$, Normal Masuk)** (`5` subbab)
17. **Bab 17 — Katalog Kesalahan Umum: Lupa Mengurangkan Fluks Tutup Bawah, Salah Tanda Jacobian Bola, dan Salah Baca $\nabla\cdot\mathbf{F}$** (`5` subbab)
18. **Bab 18 — Sintesis Mahkota Rumpun 04: Perbandingan Terpadu FTC, FTCLI, Green, Stokes, Gauss & Pengantar $\int_M d\omega = \int_{\partial M}\omega$** (`7` subbab)
19. **Bab 19 — Latihan Terpadu Lintas Rumpun Kalkulus Vektor: Pemilihan Teorema Tepat pada Soal Campuran `Buku 22–28`** (`6` subbab)
20. **Bab 20 — Studi Kasus Komprehensif: Pemodelan Reaktor Termal Nuklir 3D, Sangkar Faraday/Gauss, dan Neraca Fluks Atmosfer Bumi** (`6` subbab)
