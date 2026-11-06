# Catatan Riset Materi — Buku 23: *Divergensi dan Curl: Definisi dan Interpretasi*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 23.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 23.md` (`SHA256: 066ef2a7cdd1524e1f81006878e954359fe0cff0feaf593c32749ad13ff7c0f6`, `138` baris, `19` bab kerangka luar, `0` subbab).
- **Misi Buku 23:** Menguasai secara aljabar, geometris, dan fisis seluruh **kalkulus diferensial medan vektor**: operator divergensi $\nabla\cdot\mathbf{F}$ (kerapatan laju ekspansi sumber/serapan), operator curl $\nabla\times\mathbf{F}$ (vektor vortisitas/kerapatan sirkulasi roda kayuh mikroskopis), operator Laplacian skalar & vektor $\nabla^2$, sepuluh identitas fundamental kalkulus vektor orde-1 & orde-2, **potensial vektor $\mathbf{B} = \nabla\times\mathbf{A}$ beserta kebebasan tera (*gauge invariance*)**, serta bentuk ekspresi $\nabla\cdot\mathbf{F}$ dan $\nabla\times\mathbf{F}$ dalam koordinat kutub/silinder/bola!

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-ACV-VEC-03` (`S_Vector_Div.ptx`, `S_Vector_Curl.ptx`) & `SRC-CLP4-THM-02` (`clp_integral_theorems.tex`, `L4–L1849`):**
   - Membongkar miskonsepsi visual terbesar mahasiswa pada curl (**Paradoks Roda Kayuh Ganda**):
     - Garis alir lurus sejajar sumbu-$x$ $\mathbf{F} = \langle y^2, 0, 0\rangle$ memiliki **curl tak-nol** $\nabla\times\mathbf{F} = \langle 0, 0, -2y\rangle$ karena gradien kelajuan melintang memutar roda kayuh!
     - Sebaliknya, pusaran melingkar $\mathbf{G} = \left\langle \frac{-y}{x^2+y^2}, \frac{x}{x^2+y^2}, 0\right\rangle$ memiliki **curl nol identik** $\nabla\times\mathbf{G} = \mathbf{0}$ di luar sumbu-$z$ karena percepatan sudut daun dalam tepat dinetralkan oleh kelengkungan lintasan daun luar!
   - Menyajikan **Teorema Potensial Vektor & Pilhan Tera `A_3 = 0` (`CLP-4 L868–L935`)**: jika $\nabla\cdot\mathbf{B} = 0$ pada kotak/ruang penuh $\mathbb{R}^3$, terdapat potensial vektor eksplisit $\mathbf{A}$ dengan $A_3 = 0$ yang dapat dikonstruksi murni lewat dua integrasi terhadap $z$ dan satu terhadap $x$ atau $y$!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **Ambang Dimensi $p = n$ pada Divergensi Medan Terpusat:** $\nabla\cdot\left(\frac{\mathbf{r}}{\|\mathbf{r}\|^p}\right) = \frac{n - p}{\|\mathbf{r}\|^p}$ (terverifikasi pecahan eksak di $(3,4,12)$ dengan $r=13$ untuk $p=0,1,2,3,4$ — menjelaskan mengapa hukum kuadrat terbalik $p=3$ bebas sumber di ruang kosong 3D!).
   - **Tiga Tolok Ukur Vortisitas:** $\nabla\times(\boldsymbol{\omega}\times\mathbf{r}) = 2\boldsymbol{\omega}$ (rotasi benda tegar), $\nabla\times\langle y^2,0,0\rangle = \langle 0,0,-2y\rangle$ (geser lurus), dan $\nabla\times\langle -y/r^2, x/r^2, 0\rangle = \mathbf{0}$ (pusaran irrotasional).
   - **Identitas Orde-2 Lengkap:** $\nabla\times(\nabla\varphi) = \mathbf{0}$, $\nabla\cdot(\nabla\times\mathbf{F}) = 0$, dan $\nabla\times(\nabla\times\mathbf{F}) = \nabla(\nabla\cdot\mathbf{F}) - \nabla^2\mathbf{F}$ (terverifikasi eksak pada polinomial tak-simetris derajat-5!).
   - **Konstruksi Eksak Potensial Vektor Tera $A_3 = 0$ (`CLP-4`):** Untuk $\mathbf{B} = \langle yz, zx, xy\rangle$, diperoleh $\mathbf{A} = \left\langle \frac{1}{2}x z^2 - \frac{1}{2}x y^2, -\frac{1}{2}y z^2, 0\right\rangle$ dengan verifikasi $\nabla\times\mathbf{A} = \langle yz, zx, xy\rangle$ tepat 100%!

---

## 3. Rencana Arsitektur 19 Bab (`112 Subbab`) — Buku 23

1. **Bab 1 — Operator Simbolik Del ($\nabla$) dan Tiga Cara Mengoperasikannya: Gradien, Divergensi, dan Curl** (`6` subbab)
2. **Bab 2 — Divergensi Medan Vektor ($\nabla\cdot\mathbf{F}$): Definisi Komponen Kartesius dan Sifat Linearitas** (`6` subbab)
3. **Bab 3 — Tafsir Fisis dan Visual Divergensi: Laju Ekspansi Volume, Sumber (*Source*), Serapan (*Sink*), dan Aliran Tak-Termampatkan** (`6` subbab)
4. **Bab 4 — Divergensi Keluarga Medan Radial $\frac{\mathbf{r}}{\|\mathbf{r}\|^p}$ dan Keistimewaan Hukum Kuadrat Terbalik ($p = 3$ di $\mathbb{R}^3$)** (`6` subbab)
5. **Bab 5 — Aturan Perkalian Divergensi $\nabla\cdot(\varphi\mathbf{F})$ dan $\nabla\cdot(\mathbf{F}\times\mathbf{G})$** (`5` subbab)
6. **Bab 6 — Curl Skalar 2D ($\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}$) dan Curl Vektor 3D ($\nabla\times\mathbf{F}$) via Determinan Kofaktor** (`6` subbab)
7. **Bab 7 — Tafsir Fisis Curl: Eksperimen Roda Kayuh Mikroskopis, Sumbu Putar, dan Vektor Vortisitas $2\boldsymbol{\omega}$** (`6` subbab)
8. **Bab 8 — Paradoks Visual Curl: Aliran Lurus Ber-Curl Tak-Nol vs Pusaran Melingkar Bebas-Curl (*Irrotational Vortex*)** (`7` subbab)
9. **Bab 9 — Aturan Perkalian Curl $\nabla\times(\varphi\mathbf{F})$ dan Identitas Aljabar Diferensial Vektor Orde Pertama** (`5` subbab)
10. **Bab 10 — Dua Identitas Nol Fundamental ($\nabla\times(\nabla\varphi) = \mathbf{0}$ dan $\nabla\cdot(\nabla\times\mathbf{F}) = 0$) serta Syarat $C^2$ Clairaut** (`6` subbab)
11. **Bab 11 — Potensial Vektor ($\mathbf{B} = \nabla\times\mathbf{A}$), Uji Saring $\nabla\cdot\mathbf{B}=0$, dan Konstruksi Tera $A_3 = 0$** (`6` subbab)
12. **Bab 12 — Operator Laplacian Skalar $\nabla^2\varphi$, Fungsi Harmonik, dan Identitas $\nabla\times(\nabla\times\mathbf{F}) = \nabla(\nabla\cdot\mathbf{F}) - \nabla^2\mathbf{F}$** (`7` subbab)
13. **Bab 13 — Divergensi, Curl, dan Laplacian dalam Koordinat Kutub, Silinder, dan Bola** (`6` subbab)
14. **Bab 14 — Aplikasi Fisika Divergensi: Persamaan Kontinuitas Massa/Muatan dan Deteksi Kebocoran Fluida** (`5` subbab)
15. **Bab 15 — Aplikasi Fisika Curl: Vortisitas Aerodinamika, Gelombang Elektromagnetik Vakum, dan Geostropik** (`6` subbab)
16. **Bab 16 — Katalog Kesalahan Umum: Tanda Minus Komponen $\mathbf{j}$ Determinan, Salah Tulis Tipe Skalar/Vektor, dan Operasi Tak Terdefinisi** (`6` subbab)
17. **Bab 17 — Peta Besar Menuju Teorema Integral Vektor: Bagaimana Turunan Lokal Menentukan Integral Batas (`Buku 25–28`)** (`5` subbab)
18. **Bab 18 — Latihan Terpadu Lintas Topik: Identitas Del, Diagnostik Visual Plot, Potensial Vektor, dan Fungsi Harmonik** (`6` subbab)
19. **Bab 19 — Studi Kasus Komprehensif: Audit Kinematika Pusaran Rankine Siklon (Inti Kaku Ber-Curl Konstan vs Ekor Bebas-Curl)** (`6` subbab)
