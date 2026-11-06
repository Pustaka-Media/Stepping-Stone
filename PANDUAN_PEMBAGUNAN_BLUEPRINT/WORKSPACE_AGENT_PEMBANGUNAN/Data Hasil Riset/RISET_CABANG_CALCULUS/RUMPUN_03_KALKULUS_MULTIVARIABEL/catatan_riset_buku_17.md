# Catatan Riset Materi — Buku 17: *Gradien, Turunan Berarah, dan Bidang Singgung*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 17.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 17.md` (`SHA256: 391e0bf708698218a714fab81a144be570a1cb19b908fb622c38728eeaddd365`, `132` baris, `18` bab kerangka luar, `0` subbab).
- **Misi Buku 17:** Menyatukan aljabar turunan parsial dari `Buku 16` dengan geometri ruang dari `Buku 15` melalui satu objek sentral: **vektor gradien $\nabla f$** sebagai representasi Riesz dari turunan linear Fréchet (`mathlib4 Gradient/Basic.lean`), pengukur laju perubahan ke sebarang arah satuan $\mathbf{u}$, penunjuk arah pendakian tercuram, vektor normal alami kurva kontur & permukaan implisit $F(x,y,z)=0$, pembangun bidang singgung & garis normal, serta penghasil garis singgung perpotongan dua permukaan via $\nabla F \times \nabla G$.
- **Perbaikan Struktural dari Draf Lama (`18 bab` $\to$ **`19 bab, 112 subbab`**):**
  1. **Menaikkan Jumlah Bab ke `19 Bab` (Aman di Atas Ambang Bawah Pasal 8)** sambil membuang tambalan vektor dasar yang kini sudah tuntas 100% di `Buku 15` Bab 2–4.
  2. **Menambahkan Bab Kritis Syarat Sahnya Rumus $D_{\mathbf{u}}f = \nabla f\cdot\mathbf{u}$:** Menunjukkan secara tajam kapan turunan berarah ada di **semua arah** menurut definisi limit satu peubah $\lim_{t\to 0}\frac{f(\mathbf{a}+t\mathbf{u})-f(\mathbf{a})}{t}$ tetapi **tidak linear terhadap $\mathbf{u}$** sehingga rumus $\nabla f\cdot\mathbf{u}$ memberikan jawaban palsu!
  3. **Menambahkan Bab Garis Singgung Kurva Perpotongan Dua Permukaan Implisit ($\nabla F \times \nabla G$) & Polinomial Taylor Kuadratik Beserta Batas Galatnya (`CLP-3`)** sebagai jembatan mulus menuju Hessian & Pengali Lagrange di `Buku 18`!

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-MATHLIB4-MV-06` (`Gradient/Basic.lean`, `L95–L149`) & `SRC-ACV-MV-04` (`S_mv_deriv_directional_deriv.ptx`):**
   - Menegaskan identitas fundamental $df_{\mathbf{a}}(\mathbf{v}) = \langle \nabla f(\mathbf{a}), \mathbf{v}\rangle$ ketika $f$ terdiferensialkan Fréchet di $\mathbf{a}$; khususnya untuk vektor satuan $\|\mathbf{u}\| = 1$, $D_{\mathbf{u}}f(\mathbf{a}) = \|\nabla f(\mathbf{a})\|\cos\theta$ yang langsung memurunkan serentak **empat fakta geometri utama**:
     - maksimum $+\|\nabla f\|$ saat $\theta = 0$ ($\mathbf{u} = +\frac{\nabla f}{\|\nabla f\|}$),
     - minimum $-\|\nabla f\|$ saat $\theta = \pi$ ($\mathbf{u} = -\frac{\nabla f}{\|\nabla f\|}$),
     - nol saat $\theta = \pm\frac{\pi}{2}$ (tegak lurus kurva/permukaan ketinggian), dan
     - **wajibnya menormalisasi $\mathbf{u}$** (lupa membagi $\|\mathbf{v}\|$ memperbesar hasil sebesar faktor $\|\mathbf{v}\|$!).
2. **`SRC-CLP3-PD-02` (`clp_partial_derivs.tex`, `L2338–L4530`):**
   - Menyajikan penyatuan mulus antara bidang singgung grafik eksplisit $z = f(x,y)$ dan permukaan implisit $G(x,y,z)=0$ cukup dengan menulis $G(x,y,z) = f(x,y) - z = 0 \implies \nabla G = \langle f_x, f_y, -1\rangle$, lengkap dengan diagnosis **titik singular kerucut** $x^2 + y^2 - z^2 = 0$ di $(0,0,0)$ tempat $\nabla G = \mathbf{0}$ dan bidang singgung gagal ada!
   - Menurunkan hampiran kuadratik $Q(\mathbf{x}) = f(\mathbf{a}) + \nabla f(\mathbf{a})\cdot(\mathbf{x}-\mathbf{a}) + \frac{1}{2}(\mathbf{x}-\mathbf{a})^T H_f(\mathbf{a})(\mathbf{x}-\mathbf{a})$ beserta batas galat sisa kubik Lagrange.

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Runtuhnya Rumus Pintas $\nabla f\cdot\mathbf{u}$ Tanpa Keterdiferensialan Fréchet:**
   - Pada $f(x,y) = \frac{x^2 y}{x^2+y^2}$ ($f(0,0)=0$), definisi limit sejati menghasilkan $D_{\langle\cos\theta,\sin\theta\rangle}f(0,0) = \cos^2\theta\sin\theta$, sedangkan $\nabla f(0,0) = \langle 0,0\rangle \implies \nabla f(0,0)\cdot\mathbf{u} = 0$ — gagal total di setiap arah di luar sumbu koordinat!
2. **Navigasi Medan Termal Anisotropik $T(x,y,z) = 100 e^{-(x^2+2y^2+3z^2)}$ di $P(1,1,1)$:**
   - $\nabla T(P) = -200 e^{-6}\langle 1,2,3\rangle$; arah pendakian suhu tercepat adalah $\mathbf{u}^* = -\frac{1}{\sqrt{14}}\langle 1,2,3\rangle$ dengan laju maksimum $200\sqrt{14}\,e^{-6}$, sedangkan sebarang vektor dalam bidang $x + 2y + 3z = 6$ memberikan laju perubahan suhu sesaat tepat $0$ (bidang singgung permukaan isotermal!).
3. **Garis Singgung Kurva Perpotongan Elipsoida dan Paraboloida di $P(1,1,1)$:**
   - Untuk $F(x,y,z) = x^2 + 2y^2 + 3z^2 - 6 = 0$ dan $G(x,y,z) = z - x^2 - y^2 + 1 = 0$, $\nabla F(P)\times\nabla G(P) = \langle 2,4,6\rangle\times\langle -2,-2,1\rangle = \langle 16,-14,4\rangle = 2\langle 8,-7,2\rangle$, menghasilkan garis singgung $\mathbf{r}(t) = \langle 1+8t, 1-7t, 1+2t\rangle$.
4. **Penyusutan Galat Linear vs Kuadratik `>16x` pada $f(x,y) = e^x\cos y$ di $(0.1, 0.2)$:**
   - Nilai sejati $f(0.1, 0.2) \approx 1.0832200$; linearisasi $L(0.1,0.2) = 1.1000000$ bergalat $1.678\times 10^{-2}$, sedangkan hampiran kuadratik $Q(0.1,0.2) = 1 + 0.1 + \frac{0.01}{2} - \frac{0.04}{2} = 1.0850000$ menyusutkan galat hingga $1.78\times 10^{-3}$ (dan pada skala setengahnya $(0.05, 0.10)$ menyusut $8\times$ sesuai orde kubik $O(\|\mathbf{h}\|^3)$!).

---

## 4. Rencana Arsitektur 19 Bab (`112 Subbab`) — Buku 17

1. **Bab 1 — Definisi Limit Turunan Berarah $D_{\mathbf{u}}f$ dan Pentingnya Vektor Arah Satuan** (`6` subbab)
2. **Bab 2 — Vektor Gradien $\nabla f$ di $\mathbb{R}^2$, $\mathbb{R}^3$, dan $\mathbb{R}^n$ serta Aturan Aljabar Operator $\nabla$** (`6` subbab)
3. **Bab 3 — Teorema $D_{\mathbf{u}}f(\mathbf{a}) = \nabla f(\mathbf{a})\cdot\mathbf{u}$ di Bawah Keterdiferensialan Fréchet** (`6` subbab)
4. **Bab 4 — Ketika Rumus Pintas Gagal: Fungsi dengan Turunan Berarah di Semua Arah namun Tak Terdiferensialkan** (`7` subbab)
5. **Bab 5 — Geometri Sudut $D_{\mathbf{u}}f = \|\nabla f\|\cos\theta$: Arah Pendakian dan Penurunan Tercuram** (`6` subbab)
6. **Bab 6 — Ortogonalitas Gradien terhadap Kurva Ketinggian $f(x,y) = c$ dan Lintasan Pendakian Ortogonal** (`6` subbab)
7. **Bab 7 — Membaca dan Menaksir Vektor Gradien serta Turunan Berarah Langsung dari Peta Kontur** (`5` subbab)
8. **Bab 8 — Gradien dalam Tiga Peubah dan Ortogonalitas terhadap Permukaan Ketinggian $F(x,y,z) = c$** (`6` subbab)
9. **Bab 9 — Bidang Singgung dan Garis Normal pada Grafik Permukaan Eksplisit $z = f(x,y)$** (`6` subbab)
10. **Bab 10 — Bidang Singgung dan Garis Normal pada Permukaan Implisit $F(x,y,z) = 0$ serta Titik Singular $\nabla F = \mathbf{0}$** (`7` subbab)
11. **Bab 11 — Sudut Perpotongan Antarpermukaan dan Garis Singgung Kurva Potong via $\nabla F \times \nabla G$** (`6` subbab)
12. **Bab 12 — Hampiran Kuadratik, Matriks Hessian $H_f(\mathbf{a})$, dan Bentuk Kuadratik Lokal Permukaan** (`6` subbab)
13. **Bab 13 — Polinomial Taylor Multivariabel Orde-2 dan Orde-$k$ beserta Taksiran Galat Sisa Lagrange** (`5` subbab)
14. **Bab 14 — Hukum Fisika Berbasis Negatif Gradien: Konduksi Panas Fourier, Difusi Fick, dan Medan Elektrostatik** (`6` subbab)
15. **Bab 15 — Gradien Fungsi Jarak, Bentuk Kuadratik Matriks $\nabla(\mathbf{x}^T A \mathbf{x})$, dan Fondasi Kalkulus Matriks** (`6` subbab)
16. **Bab 16 — Katalog Kesalahan Umum: Lupa Normalisasi Vektor Arah, Mencampur Skalar vs Vektor, dan Jebakan Puncak Kerucut** (`5` subbab)
17. **Bab 17 — Pengantar Geometri Keterjajajaran $\nabla f = \lambda \nabla g$ Menuju Pengali Lagrange di `Buku 18`** (`6` subbab)
18. **Bab 18 — Latihan Terpadu Lintas Topik: Gradien, Kurva Potong Permukaan, dan Hampiran Kuadratik** (`5` subbab)
19. **Bab 19 — Studi Kasus Komprehensif: Perancangan Jalur Drainase & Kemiringan Aman Jalan Pegunungan pada Peta Kontur** (`6` subbab)
