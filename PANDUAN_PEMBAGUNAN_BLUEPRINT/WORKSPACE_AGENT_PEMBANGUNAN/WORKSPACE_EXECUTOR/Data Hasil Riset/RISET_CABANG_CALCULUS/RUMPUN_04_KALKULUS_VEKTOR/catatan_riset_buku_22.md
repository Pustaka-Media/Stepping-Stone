# Catatan Riset Materi — Buku 22: *Medan Vektor: Definisi, Visualisasi, dan Operasi Dasar*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 22.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 22.md` (`SHA256: 33143696a07164a50a6a043c27e337ff1e38f7f6c25def2d1c58e25cb1867df6`, `145` baris, `20` bab kerangka luar, `0` subbab).
- **Misi Buku 22:** Membuka **Rumpun 04 (`04. Kalkulus Vektor`)** dengan mengubah cara pandang pembaca dari satu vektor tunggal di titik tetap menjadi **pemetaan ruang ke vektor terikat $\mathbf{F} : D \subseteq \mathbb{R}^n \to \mathbb{R}^n$** — mencakup anatomi komponen, skala panah visual agar tidak tumpang-tindih, keluarga kanonik medan fisika (gravitasi Newton, elektrostatika Coulomb, rotasi benda tegar $\boldsymbol{\omega}\times\mathbf{r}$, aliran geser, pusaran, dan medan gradien), aljabar medan titik-demi-titik, serta **garis alir / kurva integral $\mathbf{r}'(t) = \mathbf{F}(\mathbf{r}(t))$ dan ortogonalitasnya terhadap himpunan ekipotensial**.
- **Sinkronisasi Lintas-Buku:** Menerima aljabar vektor statis dari `Buku 15` tanpa pengulangan mekanis namun tetap menjaga Bab 1–3 sebagai penyegaran **vektor terikat pada titik evaluasi $P$**, dan mengunci rapat operator diferensial $\nabla\cdot, \nabla\times$ di `Buku 23`, integral kerja di `Buku 24`, potensial konservatif di `Buku 25`, serta teori umum sistem PDB di `Buku 35 & 37`.

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-CLP4-VF-01` (`clp_vector_fields.tex`, `L5–L848`) & `SRC-ACV-VEC-03` (`S_Vector_VectorFields.ptx`):**
   - Menekankan perbedaan krusial antara **vektor posisi $\mathbf{r} = \langle x, y, z\rangle$** (berpangkal di titik asal) dan **vektor medan $\mathbf{F}(x,y,z)$** (berpangkal di titik evaluasi $(x,y,z)$!), serta teknik penskalaan seragam panjang panah saat menggambar plot medan padat.
   - Menurunkan syarat bebas-parameter kurva alir $\mathbf{r}'(t) \times \mathbf{F}(\mathbf{r}(t)) = \mathbf{0}$ sehingga satu kurva geometri yang sama dapat dilintasi dengan kelajuan berbeda tanpa mengubah pola garis alir (*streamlines*)!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **Medan Rotasi Benda Tegar $\mathbf{F}(\mathbf{r}) = \boldsymbol{\omega}\times\mathbf{r}$:** Identitas $\mathbf{r}\cdot(\boldsymbol{\omega}\times\mathbf{r}) = 0$ membuktikan vektor kecepatan selalu menyinggung bola $\|\mathbf{r}\| = R$ dan tegak lurus sumbu putar $\boldsymbol{\omega}$.
   - **Keluarga Medan Terpusat Pangkat-$p$ $\mathbf{F}_p(\mathbf{r}) = \frac{\mathbf{r}}{\|\mathbf{r}\|^p}$:** Besaran $\|\mathbf{F}_p(\mathbf{r})\| = r^{1-p}$ menyatukan pegas harmonik ($p=0, \|\mathbf{F}\|=r$), medan arah satuan radial ($p=1, \|\mathbf{F}\|=1$), kawat bermuatan 2D ($p=2, \|\mathbf{F}\|=r^{-1}$), dan gravitasi/Coulomb 3D ($p=3, \|\mathbf{F}\|=r^{-2}$).
   - **Garis Alir Hiperbolik vs Elips via Invarian Pertama:** $\mathbf{F}=\langle x,-y\rangle$ mengawetkan $xy = C$, sedangkan $\mathbf{G}=\langle -4y, x\rangle$ memenuhi $\frac{d}{dt}(x^2+4y^2) = 0$ (orbit tertutup elips!).
   - **Ortogonalitas Dipol 2D $\varphi = \frac{x}{x^2+y^2}$ vs Fungsi Arus Konjugat $\psi = \frac{y}{x^2+y^2}$:** Terverifikasi eksak $\nabla\varphi \cdot \nabla\psi = \frac{-2xy(y^2-x^2) + 2xy(y^2-x^2)}{(x^2+y^2)^4} = 0$ di seluruh $\mathbb{R}^2\setminus\{(0,0)\}$!

---

## 3. Rencana Arsitektur 20 Bab (`117 Subbab`) — Buku 22

1. **Bab 1 — Dari Vektor Bebas ke Vektor Terikat di Titik Evaluasi $P \in \mathbb{R}^3$** (`6` subbab)
2. **Bab 2 — Penguraian Tangensial-Normal Titik-Demi-Titik pada Lintasan dan Permukaan** (`5` subbab)
3. **Bab 3 — Definisi Formal Medan Vektor di $\mathbb{R}^2$ dan $\mathbb{R}^3$: Domain, Singularitas, dan Komponen** (`6` subbab)
4. **Bab 4 — Tafsir ganda Medan Vektor dalam Sains: Medan Gaya, Medan Kecepatan Fluida, dan Fluks Panas** (`6` subbab)
5. **Bab 5 — Seni Menggambar dan Penskalaan Plot Panah Medan Vektor 2D dan 3D** (`6` subbab)
6. **Bab 6 — Membaca Rumus dari Gambar dan Mencocokkan Ciri Geometri Medan Vektor** (`6` subbab)
7. **Bab 7 — Medan Seragam, Medan Geser (*Shear Flow*), dan Medan Linear Matriks $\mathbf{F}(\mathbf{x}) = A\mathbf{x}$** (`6` subbab)
8. **Bab 8 — Keluarga Medan Terpusat Pangkat-$p$ ($\frac{\mathbf{r}}{\|\mathbf{r}\|^p}$): Pegas Linear, Kawat 2D, dan Hukum Kuadrat Terbalik** (`7` subbab)
9. **Bab 9 — Medan Sirkular, Medan Rotasi Benda Tegar $\boldsymbol{\omega}\times\mathbf{r}$, dan Pusaran Tak-Seragam** (`6` subbab)
10. **Bab 10 — Medan Gradien $\nabla\varphi$ sebagai Jembatan dari Fungsi Skalar (`Buku 17`) ke Medan Vektor** (`6` subbab)
11. **Bab 11 — Aljabar Titik-Demi-Titik: Kombinasi Linear, Perkalian Fungsi Skalar, Kali Titik, dan Kali Silang Medan** (`5` subbab)
12. **Bab 12 — Medan Vektor Satuan Lokal: Kerangka Basis Polar $(\hat{\mathbf{r}}, \hat{\boldsymbol{\theta}})$, Silinder, dan Bola** (`6` subbab)
13. **Bab 13 — Garis Alir (*Flow Lines / Streamlines*): Persamaan $\mathbf{r}'(t) = \mathbf{F}(\mathbf{r}(t))$ vs Kurva Bebas-Parameter** (`7` subbab)
14. **Bab 14 — Mencari Kurva Alir Sederhana lewat Invarian Pertama dan Ketegaklurusan Ekipotensial–Garis Alir** (`6` subbab)
15. **Bab 15 — Titik Stagnasi ($\mathbf{F}(\mathbf{x}_0)=\mathbf{0}$), Medan Stasioner vs Tak-Stasioner $\mathbf{F}(\mathbf{x}, t)$, dan Garis Jejak** (`5` subbab)
16. **Bab 16 — Kekontinuan dan Keterdiferensialan Medan Vektor Komponen-Demi-Komponen** (`5` subbab)
17. **Bab 17 — Katalog Kesalahan Umum: Mencampur Titik vs Vektor, Lupa Penskalaan Panah, dan Salah Domain Singular** (`6` subbab)
18. **Bab 18 — Pengantar Tiga Pertanyaan Inti Kalkulus Vektor: Sebaran, Putaran, dan Akumulasi Kerja (`Buku 23–25`)** (`5` subbab)
19. **Bab 19 — Latihan Terpadu Lintas Topik: Identifikasi Plot, Aljabar Medan, Superposisi Dipol, dan Garis Alir** (`6` subbab)
20. **Bab 20 — Studi Kasus Komprehensif: Pemodelan Medan Angin Siklon Tropis & Medan Superposisi Dua Muatan Titik** (`6` subbab)
