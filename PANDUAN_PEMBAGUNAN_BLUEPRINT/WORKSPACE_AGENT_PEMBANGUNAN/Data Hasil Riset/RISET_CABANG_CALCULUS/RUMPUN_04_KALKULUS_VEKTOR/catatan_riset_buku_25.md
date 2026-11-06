# Catatan Riset Materi — Buku 25: *Medan Konservatif dan Potensial Skalar*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 25.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/04. Kalkulus Vektor/Blueprint Buku 25.md` (`SHA256: 845c061f6e3281aa7267371241c6bf916cfddbed09132ff914ee14b8e2be3072`, `131` baris, `18` bab kerangka luar, `0` subbab).
- **Misi Buku 25:** Menguasai **Teorema Dasar Kalkulus untuk Integral Garis (FTCLI)** serta **Teorema Ekuivalensi Empat Sifat Medan Konservatif** ($\mathbf{F}=\nabla\varphi \iff$ bebas lintasan $\iff \oint_C \mathbf{F}\cdot d\mathbf{r} = 0$ untuk setiap loop tertutup $\iff \nabla\times\mathbf{F}=\mathbf{0}$ **PADA DOMAIN TERHUBUNG SEDERHANA**), lengkap dengan **algoritma konstruksi potensial skalar 2D & 3D**, **lawan contoh klasik pusaran berlubang $\mathbf{F} = \left\langle \frac{-y}{r^2}, \frac{x}{r^2}\right\rangle$ beserta potensial bernilai banyak $\theta(x,y)$ & bilangan lilitan $2\pi n$ (`MIT 18.02 V6` & `V14`)**, serta **Hukum Kekekalan Energi Mekanik $E = \frac{1}{2}mv^2 + U(\mathbf{r}) = \text{konstan}$**!

---

## 2. Temuan Sumber Primer & Contoh Emas Terverifikasi Python

1. **`SRC-ACV-VEC-03` (`S_Vector_FTCLI.ptx`), `SRC-CLP4-VF-01` (`clp_vector_fields.tex`, `L850–L2199`), & `SRC-MIT1802-VEC-06` (`V6 mult_conectd_reg.pdf`, `V14 topological_ques.pdf`):**
   - Menurunkan bukti konstruktif $\oint_C \mathbf{F}\cdot d\mathbf{r} = 0 \implies \mathbf{F} = \nabla\varphi$ pada domain terhubung (*path-connected*) dengan mendefinisikan $\varphi(P) = \int_{\mathbf{x}_0}^P \mathbf{F}\cdot d\mathbf{r}$ dan menggunakan lintasan segmen kecil sejajar sumbu koordinat!
   - Membongkar perbedaan topologi mencengangkan antara **2D vs 3D** (`MIT 18.02 V14`):
     - Di $\mathbb{R}^2$, membuang **satu titik** $(0,0)$ membuat domain **tidak terhubung sederhana**, sehingga $\nabla\times\mathbf{F} = 0$ gagal menjamin konservatif ($\oint_{x^2+y^2=1} \frac{-y\,dx+x\,dy}{x^2+y^2} = 2\pi \neq 0$).
     - Di $\mathbb{R}^3$, membuang **satu titik** $(0,0,0)$ **TETAP terhubung sederhana** (setiap tali tertutup dapat digeser melewati titik lubang di ruang 3D!), sehingga semua medan curl-nol di $\mathbb{R}^3\setminus\{\mathbf{0}\}$ **WAJIB konservatif** — sedangkan membuang **satu garis** (mis. sumbu-$z$ pada medan magnet kawat arus lurus Ampere $\mathbf{B} = \frac{\mu_0 I}{2\pi}\frac{\langle -y, x, 0\rangle}{x^2+y^2}$) barulah merusak keterhubungan sederhana 3D ($\oint_C \mathbf{B}\cdot d\mathbf{r} = \mu_0 I \neq 0$)!
2. **Empat Bukti Matematika Lokal Terverifikasi (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`):**
   - **FTCLI pada Lintasan Berpilin Non-Elementer:** $\mathbf{F} = \nabla(x^2 y e^z + \sin(xy) + y z^2)$ sepanjang $\mathbf{r}(t) = \langle t^3, \cos(\pi t/2)+\sin(\pi t/2), t^2 e^{t-1}\rangle$ ($0 \le t \le 1$) memberi tepat $\varphi(1,1,1) - \varphi(0,1,0) = e + \sin(1) + 1 \approx 4.559752813$ (terverifikasi kuadratur `N=20000` hingga `1e-9`!).
   - **Lawan Contoh Pusaran Berlubang & Bilangan Lilitan (`MIT 18.02 V6`):** $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 0$ identik di $\mathbb{R}^2\setminus\{(0,0)\}$, namun $\oint_{C_1} = +2\pi$ (mengelilingi asal $n=+1$), $\oint_{C_2} = -4\pi$ ($n=-2$), dan $\oint_{C_3} = 0$ pada lingkaran $(3+\cos t, \sin t)$ yang tidak melingkupi asal!
   - **Konstruksi Potensial Eksak Hukum Kuadrat Terbalik Umum:** Untuk $\mathbf{F}(\mathbf{r}) = -\frac{GMm}{\|\mathbf{r}\|^3}\mathbf{r}$, potensial energi $U(\mathbf{r}) = -\frac{GMm}{\|\mathbf{r}\|}$ memenuhi $-\nabla U = \mathbf{F}$ dan kekekalan energi mekanik $\frac{d}{dt}\left(\frac{1}{2}m\|\mathbf{r}'(t)\|^2 + U(\mathbf{r}(t))\right) = 0$ sepanjang solusi $\mathbf{r}'' = \mathbf{F}/m$.
   - **Koneksi Bentuk Diferensial Eksak 1-Form:** $M\,dx + N\,dy + K\,dz = d\varphi$ berkaitan murni dengan persamaan diferensial eksak orde-1 (`Buku 34`)!

---

## 3. Rencana Arsitektur 20 Bab (`118 Subbab`) — Buku 25

1. **Bab 1 — Motivasi Fisika dan Komputasi: Kapan Integral Garis Hanya Bergantung pada Titik Awal dan Akhir?** (`6` subbab)
2. **Bab 2 — Definisi Medan Vektor Konservatif ($\mathbf{F} = \nabla\varphi$) vs Konvensi Tanda Potensial Fisika ($\mathbf{F} = -\nabla U$)** (`6` subbab)
3. **Bab 3 — Teorema Dasar Kalkulus untuk Integral Garis (FTCLI): Bukti Aturan Rantai dan Contoh Berpilin** (`6` subbab)
4. **Bab 4 — Kebebasan Lintasan $\iff$ Integral Nol pada Setiap Lintasan Tertutup $\oint_C \mathbf{F}\cdot d\mathbf{r} = 0$** (`6` subbab)
5. **Bab 5 — Bukti Konstruktif $\text{Bebas Lintasan} \implies \mathbf{F} = \nabla\varphi$ pada Domain Terhubung Lintasan** (`6` subbab)
6. **Bab 6 — Uji Saring Turunan Silang (*Screening Test*): Syarat Perlu $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ dan $\nabla\times\mathbf{F} = \mathbf{0}$** (`6` subbab)
7. **Bab 7 — Algoritma Rekonstruksi Fungsi Potensial Skalar $\varphi(x, y)$ di $\mathbb{R}^2$ Langkah Demi Langkah** (`6` subbab)
8. **Bab 8 — Algoritma Rekonstruksi Fungsi Potensial Skalar $\varphi(x, y, z)$ di $\mathbb{R}^3$ (Integrasi Bertahap & Metode Garis)** (`6` subbab)
9. **Bab 9 — Topologi Domain di $\mathbb{R}^2$: Himpunan Terbuka, Terhubung, dan Terhubung Sederhana (*Simply-Connected*)** (`6` subbab)
10. **Bab 10 — Lawan Contoh Klasik Pusaran Berlubang $\left\langle \frac{-y}{r^2}, \frac{x}{r^2}\right\rangle$, Sudut Bernilai Banyak, dan Bilangan Lilitan $2\pi n$** (`7` subbab)
11. **Bab 11 — Kejutan Topologi Ruang 3D: Mengapa Lubang Titik $\mathbb{R}^3\setminus\{\mathbf{0}\}$ Tetap Simply-Connected sedangkan Lubang Garis Tidak!** (`6` subbab)
12. **Bab 12 — Strategi Semi-Konservatif: Memecah Medan $\mathbf{F} = \mathbf{F}_{\text{konservatif}} + \mathbf{F}_{\text{sisa}}$ untuk Menyederhanakan Integral Garis** (`6` subbab)
13. **Bab 13 — Bentuk Diferensial Eksak $P\,dx + Q\,dy + R\,dz = d\varphi$ dan Jembatan ke PDB Eksak (`Buku 34`)** (`5` subbab)
14. **Bab 14 — Hukum Kekekalan Energi Mekanik 3D ($K + U = E_0$) dan Kecepatan Lepas (*Escape Velocity*) Planet** (`6` subbab)
15. **Bab 15 — Membaca Medan Konservatif secara Visual dari Plot Panah dan Kontur Ekipotensial** (`5` subbab)
16. **Bab 16 — Katalog Kesalahan Umum: Menjumlahkan Duplikat Suku Potensial, Lupa Cek Lubang Domain, dan Salah Tanda $-U$** (`6` subbab)
17. **Bab 17 — Ringkasan Pohon Keputusan Lengkap: Bagaimana Menghadapi Integral Garis Apa Pun dalam 30 Detik** (`5` subbab)
18. **Bab 18 — Jembatan ke `Buku 26`: Membuktikan kecukupan $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ lewat Teorema Green** (`6` subbab)
19. **Bab 19 — Latihan Terpadu Lintas Topik: Uji Saring, Potensial 3D, Domain Berlubang, dan Semi-Konservatif** (`6` subbab)
20. **Bab 20 — Studi Kasus Komprehensif: Analisis Energi Bandul Non-Linear Sudut Besar & Orbit Satelit Elips** (`6` subbab)
