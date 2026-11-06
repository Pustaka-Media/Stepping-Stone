# Catatan Riset Materi — Buku 26: *Teorema Green dan Penerapannya*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 26.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 26.md` (`SHA256: b502afc7257733ceb107884566685587897230ec1f773c007d795d71abd741cf`, `145` baris, `20` bab kerangka luar, `0` subbab).
- **Misi Buku 26:** Menguasai jembatan agung pertama antara **integral batas berdimensi-1 ($\partial D$) dan integral daerah berdimensi-2 ($D$) di bidang datar**: baik **Bentuk Sirkulasi–Curl Teorema Green** $\oint_{\partial D^+} (P\,dx + Q\,dy) = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA$ maupun **Bentuk Normal–Divergensi 2D** $\oint_{\partial D^+} \mathbf{F}\cdot\mathbf{n}\,ds = \iint_D (\nabla\cdot\mathbf{F})\,dA$, lengkap dengan bukti pada daerah Tipe I & Tipe II, **dekomposisi domain berlubang $\partial D = C_{\text{luar}} \cup (-C_{\text{dalam}})$**, **rumus luas planimeter kutub & poligon Shoelace**, **invariansi homologi mengelilingi singularitas (`MIT 18.02 V6`)**, serta **identitas Green pertama & kedua untuk fungsi harmonik**!

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-ACV-VEC-03` (`S_Vector_GreensTheorem.ptx`), `SRC-CLP4-THM-02` (`clp_integral_theorems.tex`, `L3668–L4294`), & `SRC-MIT1802-VEC-06` (`V6 mult_conectd_reg.pdf`):**
   - Menegaskan definisi intrinsik **orientasi positif batas $\partial D^+$**: jika Anda berjalan sepanjang setiap komponen batas (luar maupun lubang dalam!), **daerah $D$ selalu berada tepat di sebelah kiri Anda** — sehingga batas luar ditempuh **berlawanan arah jarum jam (CCW)** sedangkan setiap batas lubang dalam ditempuh **searah jarum jam (CW)**!
   - Membuktikan **Rumus Umum Multi-Lubang MIT 18.02 V6**: jika $\nabla\times\mathbf{F} = 0$ di luar lubang $H_1, \dots, H_k$ dengan periode sirkulasi $A_i = \oint_{\gamma_i} \mathbf{F}\cdot d\mathbf{r}$, maka untuk kurva tertutup sembarang $C$:
     $$\oint_C \mathbf{F}\cdot d\mathbf{r} = \sum_{i=1}^k n_i A_i,$$
     sehingga integral garis pada **elips miring raksasa rumit** $\frac{(x-0.3)^2}{25} + \frac{(y+0.7)^2}{9} = 1$ untuk medan pusaran $\left\langle \frac{-y}{r^2}, \frac{x}{r^2}\right\rangle$ seketika disederhanakan menjadi lingkaran satuan kecil $\oint_{x^2+y^2=\varepsilon^2} = 2\pi$ tanpa menghitung elips sama sekali!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **Eliminasi Suku Tak-Terintegralkan oleh Turunan Silang:** Pada $\mathbf{F} = \langle e^{\sin x} - y^3, 3x y^2 + 2x + \sqrt{1+y^4}\rangle$ di atas cakram $x^2+y^2 \le 4$, baik $e^{\sin x}$ maupun $\sqrt{1+y^4}$ lenyap identik dan $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 2 + 6y^2$, menghasilkan $\iint_D (2 + 6y^2)\,dA = 2\pi(4) + \frac{3}{2}\pi(16) = 32\pi \approx 100.530964915$ (terverifikasi kuadratur `N=20000` hingga `1e-9`!).
   - **Tiga Rumus Planimeter & Rumus Shoelace Poligon:** $\text{Luas}(D) = \oint_{\partial D^+} x\,dy = -\oint_{\partial D^+} y\,dx = \frac{1}{2}\oint_{\partial D^+} (x\,dy - y\,dx)$ menurunkan luas sikloid satu lengkung $3\pi a^2$, hiposikloid astroid $\frac{3}{8}\pi a^2$, dan rumus Shoelace $\frac{1}{2}\sum_{i=1}^m (x_i y_{i+1} - x_{i+1} y_i)$.
   - **Transfer Lubang Anulus pada Kurva Tak-Beraturan:** Deformasi batas pada $D_\varepsilon = \text{Elips} \setminus B_\varepsilon(0,0)$ membuktikan $\oint_{\text{Elips}^+} \frac{-y\,dx+x\,dy}{x^2+y^2} = \oint_{\partial B_\varepsilon^+} \frac{-y\,dx+x\,dy}{\varepsilon^2} = 2\pi$.
   - **Identitas Pertama & Kedua Green 2D:** Menerapkan Bentuk Divergensi 2D pada $u\nabla v$ menghasilkan $\iint_D (u\nabla^2 v + \nabla u\cdot\nabla v)\,dA = \oint_{\partial D^+} u\frac{\partial v}{\partial n}\,ds$, yang langsung membuktikan ketunggalan masalah Dirichlet persamaan Laplace $\nabla^2 u = 0$!

---

## 3. Rencana Arsitektur 20 Bab (`118 Subbab`) — Buku 26

1. **Bab 1 — Kurva Jordan Sederhana, Daerah Terbatas, dan Konvensi Orientasi Positif "Daerah di Sebelah Kiri" ($\partial D^+$)** (`6` subbab)
2. **Bab 2 — Pernyataan Teorema Green Bentuk Sirkulasi–Curl dan Penurunan Intuitif Petak Persegi Panjang Kecil** (`6` subbab)
3. **Bab 3 — Bukti Lengkap Teorema Green pada Daerah Tipe I, Tipe II, dan Dekomposisi Daerah Umum** (`6` subbab)
4. **Bab 4 — Mengubah Integral Garis Mustahil Menjadi Integral Lipat Dua Mudah (Eliminasi Suku Non-Elementer)** (`6` subbab)
5. **Bab 5 — Arah Sebaliknya: Menghitung Luas Daerah via Integral Garis ($\oint x\,dy$, $-\oint y\,dx$, $\frac{1}{2}\oint x\,dy - y\,dx$)** (`7` subbab)
6. **Bab 6 — Mesin Planimeter Mekanik, Luas Sikloid/Astroid/Folium Descartes, dan Rumus Poligon *Shoelace*** (`6` subbab)
7. **Bab 7 — Pusat Massa (Sentroid) dan Momen Inersia Lamina Datar via Integral Garis Batas** (`5` subbab)
8. **Bab 8 — Teorema Green pada Daerah Berlubang (Anulus & Multi-Lubang): Mengapa Batas Dalam Berputar Searah Jarum Jam?** (`6` subbab)
9. **Bab 9 — Teknik Deformasi Kurva Mengelilingi Singularitas (*Keyhole / Excision Trick*) dan Rumus Periode $\sum n_i A_i$** (`7` subbab)
10. **Bab 10 — Bukti Penutup Janji `Buku 25`: Mengapa $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ pada Domain Simply-Connected Menjamin Konservatif** (`5` subbab)
11. **Bab 11 — Bentuk Kedua Teorema Green: Bentuk Normal–Divergensi 2D $\oint_{\partial D^+} \mathbf{F}\cdot\mathbf{n}\,ds = \iint_D (\nabla\cdot\mathbf{F})\,dA$** (`6` subbab)
12. **Bab 12 — Dua Wajah Satu Teorema: Membandingkan Sirkulasi Tangensial vs Fluks Normal di Bidang Datar** (`6` subbab)
13. **Bab 13 — Identitas Green Pertama & Kedua, Fungsi Harmonik 2D, dan Ketunggalan Solusi Persamaan Laplace** (`6` subbab)
14. **Bab 14 — Kapan Teorema Green DILARANG Dipakai Langsung? (Kurva Memotong Diri Sendiri, Singularitas di Dalam $D$, Orientasi CW)** (`6` subbab)
15. **Bab 15 — Strategi Memilih Arah Penggunaan Teorema Green ($\partial D \to D$ vs $D \to \partial D$ vs Penambahan Segmen Penutup)** (`6` subbab)
16. **Bab 16 — Katalog Kesalahan Umum: Tertukar $Q_x - P_y$ jadi $P_x - Q_y$, Lupa Orientasi CW, dan Mengabaikan Titik Asal $(0,0)$** (`5` subbab)
17. **Bab 17 — Jembatan ke `Buku 27`: Mengangkat Teorema Green dari Bidang Datar ke Permukaan Melengkung di $\mathbb{R}^3$** (`6` subbab)
18. **Bab 18 — Jembatan ke `Buku 28`: Menaikkan Dimensi Bentuk Divergensi 2D Menjadi Teorema Divergensi Gauss 3D** (`5` subbab)
19. **Bab 19 — Latihan Terpadu Lintas Topik: Sirkulasi, Planimeter, Domain Multi-Lubang, Fluks 2D, dan Fungsi Harmonik** (`6` subbab)
20. **Bab 20 — Studi Kasus Komprehensif: Perhitungan Gaya Angkat Sayap Kutta–Joukowski 2D & Audit Luas Kadastral Poligon GPS** (`6` subbab)
