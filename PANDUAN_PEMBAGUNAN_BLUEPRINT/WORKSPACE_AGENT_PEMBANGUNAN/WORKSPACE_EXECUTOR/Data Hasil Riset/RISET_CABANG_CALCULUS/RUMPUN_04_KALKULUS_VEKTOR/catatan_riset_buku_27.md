# Catatan Riset Materi — Buku 27: *Teorema Stokes*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 27.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 27.md` (`SHA256: 69edc7d2e0175e403f6cd4c63fa5086c8edfd4ac998ab18e96eb1738f69d74ac` -> tepat pada baseline: `69edc7d2e0175e403f6cd4c63fa5086c8edfd4ac998ab18e96eb1738f69d72ac`, `131` baris, `18` bab kerangka luar, `0` subbab).
- **Perbaikan Struktural Krusial (`18 bab` $\to$ **`21 bab, 124 subbab`**):**
  - Sesuai catatan audit internal di draf `Buku 27` Bab 8 sendiri (*"urutan bab memastikan bahwa perkenalan fluks beserta evaluasi langsung mendahului teorema"*), `Buku 21` hanya membahas integral permukaan **skalar** $\iint_S g\,dS$, sehingga **Bab 1–4 `Buku 27` kini secara resmi menjadi rumah utama bagi Orientasi Permukaan, Bukti Ketakberorientasian Pita Möbius, Definisi & Evaluasi Langsung Integral Fluks Medan Vektor $\iint_S \mathbf{F}\cdot d\mathbf{S}$, serta Kecocokan Kaidah Tangan Kanan $(S, \partial S)$** sebelum memasuki Teorema Stokes di Bab 5!

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-CLP4-VF-01` (`clp_surface_integrals.tex`, `L1956–L2690`), `SRC-CLP4-THM-02` (`clp_integral_theorems.tex`, `L4295–L5689`), `SRC-ACV-VEC-03` (`S_Vector_FluxIntegrals.ptx`, `S_Vector_StokesTheorem.ptx`), & `SRC-MIT1802-VEC-06` (`V14`, `V15`):**
   - **Pembatalan Ajaib Kedua dalam Kalkulus Vektor (Paralel Persis dengan `Buku 24`!):**
     $$\iint_S \mathbf{F}\cdot\mathbf{n}\,dS = \iint_D \mathbf{F}(\mathbf{r}(u,v))\cdot\frac{\mathbf{r}_u \times \mathbf{r}_v}{\|\mathbf{r}_u \times \mathbf{r}_v\|}\,\|\mathbf{r}_u \times \mathbf{r}_v\|\,du\,dv = \iint_D \mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$$
     (khusus pada grafik $z = g(x,y)$ berorientasi ke atas: **$d\mathbf{S} = \langle -g_x, -g_y, 1\rangle\,dx\,dy$** tanpa akar kuadrat $\sqrt{1+g_x^2+g_y^2}$!).
   - **Bukti Analitik Ketakberorientasian Pita Möbius (`CLP-4 L2565–L2678`):** Sepanjang lingkaran tengah $\theta \in [0, 2\pi]$ pada parametrisasi $\mathbf{r}(u, \theta) = \left\langle (R + u\cos\frac{\theta}{2})\cos\theta, (R + u\cos\frac{\theta}{2})\sin\theta, u\sin\frac{\theta}{2}\right\rangle$, vektor normal satuan kontinu memenuhi $\mathbf{n}(0, 2\pi) = -\mathbf{n}(0, 0)$ — berbalik arah $180^\circ$ setelah satu putaran penuh!
   - **Kebebasan Permukaan (*Surface Independence*) & Hukum Induksi Faraday (`CLP-4` & `MIT 18.02 V15`):** Dua permukaan berorientasi mana pun $S_1, S_2$ dengan batas berorientasi sama $\partial S_1 = \partial S_2 = C$ **WAJIB memiliki fluks curl yang identik** $\iint_{S_1} (\nabla\times\mathbf{F})\cdot d\mathbf{S} = \iint_{S_2} (\nabla\times\mathbf{F})\cdot d\mathbf{S}$ — memungkinkan penggantian kubah paraboloida/kantong botol bergelombang menjadi **cakram datar sederhana** dalam 2 baris hitungan!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **Pembalikan Normal Pita Möbius $\mathbf{n}(0, 2\pi) = -\mathbf{n}(0,0)$:** Terverifikasi eksak komponen demi komponen!
   - **Tiga Cara Setara Menghitung $\oint_C \mathbf{F}\cdot d\mathbf{r}$ pada $\mathbf{F} = \langle -y^2, x, z^2\rangle$ di Perpotongan Silinder $x^2+y^2=1$ dan Bidang Miring $x+z=2$:** Integral garis langsung, integral fluks curl pada elips miring, dan integral fluks curl via proyeksi $d\mathbf{S} = \langle 1, 0, 1\rangle\,dx\,dy$ **ketiganya menghasilkan tepat $\pi \approx 3.141592654$**!
   - **Kebebasan Permukaan (Kubah Paraboloida $z = 4 - x^2 - y^2$ vs Cakram Datar $z = 0$):** Fluks $\nabla\times\mathbf{F}$ menembus kubah sama persis dengan fluks $\nabla\times\mathbf{F}$ menembus cakram datar di bawahnya!
   - **Ekuivalensi Bentuk Integral $\iff$ Bentuk Diferensial Hukum Induksi Faraday (`MIT 18.02 V15`):** $\oint_{\partial S} \mathbf{E}\cdot d\mathbf{r} = -\frac{d}{dt}\iint_S \mathbf{B}\cdot d\mathbf{S} \iff \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$ lewat argumen cakram menyusut!

---

## 3. Rencana Arsitektur 21 Bab (`124 Subbab`) — Buku 27

1. **Bab 1 — Orientasi Permukaan di $\mathbb{R}^3$: Dua Pilihan Medan Normal Satuan $\pm\mathbf{n}$, Permukaan Tertutup, dan Bukti Analitik Pita Möbius** (`7` subbab)
2. **Bab 2 — Integral Fluks Medan Vektor $\iint_S \mathbf{F}\cdot d\mathbf{S}$: Penurunan Fisika Laju Aliran Fluida dan Pembatalan $\|\mathbf{r}_u\times\mathbf{r}_v\|$** (`6` subbab)
3. **Bab 3 — Rumus Praktis Evaluasi Langsung Fluks pada Grafik $z=g(x,y)$, Silinder, Bola, dan Permukaan Parametrik Umum** (`6` subbab)
4. **Bab 4 — Orientasi Terinduksi pada Kurva Batas $\partial S$: Tiga Rumus Pegangan Kaidah Tangan Kanan yang Anti-Terbalik** (`6` subbab)
5. **Bab 5 — Pernyataan Teorema Stokes $\oint_{\partial S}\mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S}$ dan Teorema Green sebagai Kasus Datar** (`6` subbab)
6. **Bab 6 — Bukti Analitik Teorema Stokes via Penarikan Balik (*Pullback*) Permukaan Parametrik ke Teorema Green di Domain $(u,v)$** (`6` subbab)
7. **Bab 7 — Menghitung Integral Garis Ruang 3D Rumit dengan Mengubahnya Menjadi Fluks Curl Permukaan** (`6` subbab)
8. **Bab 8 — Prinsip Kebebasan Permukaan (*Surface Independence*): Mengganti Kubah Rumit dengan Cakram Penutup Datar** (`7` subbab)
9. **Bab 9 — Arah Sebaliknya: Menghitung Fluks $\iint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S}$ hanya lewat Satu Integral Garis Batas $\partial S$** (`6` subbab)
10. **Bab 10 — Fluks Curl pada Permukaan Tertutup Tanpa Batas ($\partial S = \emptyset \implies \oiint_S (\nabla\times\mathbf{F})\cdot d\mathbf{S} = 0$)** (`5` subbab)
11. **Bab 11 — Permukaan Berlubang Banyak (Tabung Silinder Terbuka & Selaput Kerucut Terpancung): Transfer Sirkulasi Antar-Batas** (`6` subbab)
12. **Bab 12 — Definisi Intrinsik Komponen Curl $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}} = \lim_{|S|\to 0} \frac{1}{|S|}\oint_{\partial S}\mathbf{F}\cdot d\mathbf{r}$ (Bebas Koordinat!)** (`6` subbab)
13. **Bab 13 — Bukti Topologi 3D: Mengapa $\nabla\times\mathbf{F}=\mathbf{0}$ pada Domain Simply-Connected 3D Menjamin $\mathbf{F}=\nabla\varphi$** (`6` subbab)
14. **Bab 14 — Rintangan Kawat Singular & Simpul Semanggi (*Trefoil Knot*): Hukum Ampere $\oint_C \mathbf{B}\cdot d\mathbf{r} = \mu_0 I_{\text{terkurung}}$** (`6` subbab)
15. **Bab 15 — Hukum Induksi Elektromagnetik Faraday–Maxwell: Dari Eksperimen Kumparan ke $\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$** (`6` subbab)
16. **Bab 16 — Teorema Sirkulasi Kelvin dan Tabung Vorteks Helmholtz dalam Dinamika Fluida Ideal** (`5` subbab)
17. **Bab 17 — Kapan Teorema Stokes Gagal? (Permukaan Tak-Berorientasi Pita Möbius, Garis Singular Menembus $S$, Orientasi Terbalik)** (`6` subbab)
18. **Bab 18 — Katalog Kesalahan Umum: Normal Mengarah ke Bawah Padahal Batas CCW, Salah Proyeksi Bidang, dan Lupa Cek $\nabla\cdot\mathbf{G}=0$** (`5` subbab)
19. **Bab 19 — Jembatan ke `Buku 28`: Dari Batas Permukaan 2D ($\partial S$) Naik ke Batas Benda Pejal 3D ($\partial E$)** (`5` subbab)
20. **Bab 20 — Latihan Terpadu Lintas Topik: Fluks Langsung, Stokes Dua Arah, Pergantian Permukaan, dan Hukum Ampere-Faraday** (`6` subbab)
21. **Bab 21 — Studi Kasus Komprehensif: Desain Generator Induksi Magnetik & Audit Sirkulasi Cincin Vorteks Udara** (`6` subbab)
