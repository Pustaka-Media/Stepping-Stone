# Catatan Riset Materi — Buku 16: *Turunan Parsial dan Diferensial Total*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 16.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 16.md` (`SHA256: 10f16640400916d10c0cc351ebe793c518232eabc2d6ba3dedd3b653fa38039c`, `152` baris, `21` bab kerangka luar, `0` subbab).
- **Misi Buku 16:** Membangun mesin diferensiasi multivariabel yang ketat secara analitik sekaligus tangkas secara komputasional: turunan parsial segala orde, simetri turunan campuran Schwarz–Clairaut & lawan contoh Peano, **keterdiferensialan Fréchet (lokal-linearitas sejati) vs sekadar adanya $f_x, f_y$**, diferensial total & perambatan galat pengukuran, aturan rantai multivariabel & matriks Jacobian $D\mathbf{f}$, sistem fungsi implisit, serta **turunan parsial dengan peubah tak-bebas dalam termodinamika & ekonomi (`MIT 18.02 Supp Note N`)**.
- **Perbaikan Struktural dari Draf Lama (`21 bab` dipertahankan $\to$ **`21 bab, 123 subbab`**):**
  1. **Memformalkan Hirarki Logika $C^1 \implies \text{Terdiferensialkan Fréchet} \implies \text{Kontinu & } f_x,f_y \text{ Ada}$** (beserta lawan contoh arah balik pada setiap panah!).
  2. **Mengangkat Matriks Jacobian $D\mathbf{f}(\mathbf{a}) \in \mathbb{R}^{m\times n}$** sehingga aturan rantai multivariabel tersaji baik lewat diagram pohon (`CLP-3`) maupun lewat perkalian matriks turunan linear $D(\mathbf{g}\circ\mathbf{f}) = D\mathbf{g}\cdot D\mathbf{f}$ (`mathlib4`, `Active Calculus Vector`).
  3. **Memperkaya Bab Peubah Tak-Bebas Termodinamika (`MIT 18.02 Supp Note N`):** Membedakan turunan parsial formal $f_x$ vs turunan parsial aktual berindeks kendala $\left(\frac{\partial w}{\partial x}\right)_y \neq \left(\frac{\partial w}{\partial x}\right)_z$ beserta **Aturan Resiprokal, Aturan Rantai Terkendala, dan Aturan Siklik Bertanda Minus `-1`**.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP3-PD-02` (`clp_partial_derivs.tex`, `L1395–L1646`) & `SRC-MATHLIB4-MV-06` (`Symmetric.lean`):**
   - Membuktikan Teorema Clairaut via penerapan dua kali Teorema Nilai Rata-Rata 1D pada selisih terbagi rangkap $\Delta_h \Delta_k f(x_0,y_0)$, lalu membuktikan ketajaman hipotesis kekontinuan melalui fungsi Peano $f(x,y) = xy\frac{x^2-y^2}{x^2+y^2}$ ($f(0,0)=0$) yang kontinu beserta $f_x, f_y$ di seluruh $\mathbb{R}^2$ namun memiliki $f_{xy}(0,0) = +1 \neq -1 = f_{yx}(0,0)$!
2. **`SRC-ACV-MV-04` (`S_mv_deriv_linearization.ptx`, `L1123–L1236`) & `SRC-APEX5-MV-05` (`12_Total_Differential.tex`):**
   - Mendefinisikan keterdiferensialan di $(a,b)$ melalui syarat sisa sub-linear $\lim_{(h,k)\to(0,0)} \frac{f(a+h,b+k) - f(a,b) - f_x(a,b)h - f_y(a,b)k}{\sqrt{h^2+k^2}} = 0$ — menjelaskan mengapa keberadaan garis singgung hanya sepanjang arah Barat-Timur dan Utara-Selatan **tidak menjamin** permukaan mulus di arah Tenggara/Barat-Laut!
3. **`SRC-MIT1802-MV-07` (`8515a1da4c8e0b043740c8b7e32775f1_non_ind_variable.pdf`, 9 halaman penuh):**
   - Menurunkan metode diferensial aljabar (memperlakukan $dx, dy, dz$ pada ruang singgung linear: eliminasi diferensial peubah terikat lalu samakan koefisien diferensial peubah bebas) dan membuktikan **Triple Product / Cyclic Rule**:
     $$\left(\frac{\partial x}{\partial y}\right)_z \left(\frac{\partial y}{\partial z}\right)_x \left(\frac{\partial z}{\partial x}\right)_y = -1.$$

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Lawan Contoh Peano $f_{xy}(0,0) = +1 \neq -1 = f_{yx}(0,0)$:**
   - Pada $f(x,y) = \frac{xy(x^2-y^2)}{x^2+y^2}$, evaluasi sumbu memberi $f_y(x,0) = x \implies f_{xy}(0,0) = +1$ dan $f_x(0,y) = -y \implies f_{yx}(0,0) = -1$.
2. **Kontras Tajam Peubah Bebas di Titik $P(1,0,1)$ pada $w = x^2 + y^2 + z^2$ dengan $z = x^2 + y^2$ (`MIT 18.02 Supp Note N`):**
   - Jika $(x,y)$ bebas, titik bergerak sepanjang paraboloida di bidang $y=0$ sehingga $\left(\frac{\partial w}{\partial x}\right)_y\big|_P = 6$; jika $(x,z)$ bebas, titik bergerak sepanjang lingkaran horizontal $x^2+y^2 = 1, z = 1$ berjarak konstan dari titik asal sehingga $\left(\frac{\partial w}{\partial x}\right)_z\big|_P = 0$!
3. **Kontras Sistem Fungsi Implisit Reguler vs Singular Tepat di Titik $(1,2,3)$ yang Sama:**
   - Pada perpotongan bola $x^2+y^2+z^2 = 14$ dan bidang $x + y + z = 6$ di $(1,2,3)$, determinan Jacobian $\frac{\partial(F,G)}{\partial(y,z)} = \det\begin{pmatrix}4 & 6\\ 1 & 1\end{pmatrix} = -2 \neq 0$, menghasilkan kurva mulus dengan $\frac{dy}{dx}(1) = -2$ dan $\frac{dz}{dx}(1) = +1$ (terverifikasi numerik `dx = 1e-7` tepat `-2.000000` dan `+1.000000`).
   - Sebaliknya, pada bola $x^2+y^2+z^2 = 14$ dan bidang singgung $x + 2y + 3z = 14$ di titik $(1,2,3)$ yang sama, $\frac{\partial(F,G)}{\partial(y,z)} = \det\begin{pmatrix}4 & 6\\ 2 & 3\end{pmatrix} = 0$ — himpunan solusinya menyusut menjadi **satu titik terisolasi tunggal** sehingga fungsi implisit $(y(x), z(x))$ secara geometris memang tidak ada!
4. **Perambatan Galat Maksimum pada Pengukuran Tabung Reaktor / Hukum Gas Ideal:**
   - Dari $V = \pi r^2 h$, diferensial total relatif memberi $\frac{|dV|}{V} \le 2\frac{|dr|}{r} + \frac{|dh|}{h}$, membuktikan secara transparan mengapa galat persentase pengukuran jari-jari $r$ berkontribusi **dua kali lebih berat** daripada galat persentase pengukuran tinggi $h$!

---

## 4. Rencana Arsitektur 21 Bab (`123 Subbab`) — Buku 16

1. **Bab 1 — Makna Turunan Parsial: Laju Perubahan dengan Membekukan Peubah Lain** (`6` subbab)
2. **Bab 2 — Tafsir Geometris $f_x(a,b)$ dan $f_y(a,b)$ sebagai Kemiringan Kurva Irisan Vertikal** (`6` subbab)
3. **Bab 3 — Teknik Komputasi Turunan Parsial Fungsi Aljabar, Eksponensial, Logaritma, dan Trigonometri** (`5` subbab)
4. **Bab 4 — Turunan Parsial Fungsi Tiga dan $n$ Peubah serta Taksiran Selisih Terhingga dari Tabel Data** (`6` subbab)
5. **Bab 5 — Turunan Parsial di Titik Sambungan Sepotong-Sepotong: Wajib Kembali ke Definisi Limit** (`7` subbab)
6. **Bab 6 — Turunan Parsial Orde Kedua dan Lebih Tinggi: Notasi Subskrip vs Leibniz dan Tafsir Kelengkungan** (`6` subbab)
7. **Bab 7 — Teorema Simetri Turunan Campuran Schwarz–Clairaut dan Lawan Contoh Klasik Peano** (`6` subbab)
8. **Bab 8 — Pengantar Persamaan Diferensial Parsial Klasik: Persamaan Panas, Gelombang, dan Laplace** (`6` subbab)
9. **Bab 9 — Keterdiferensialan Fréchet, Lokal-Linearitas Permukaan, dan Hirarki Kekontinuan $C^1$** (`7` subbab)
10. **Bab 10 — Aproksimasi Linear Multivariabel dan Diferensial Total $df = f_x\,dx + f_y\,dy + f_z\,dz$** (`6` subbab)
11. **Bab 11 — Perambatan Galat Pengukuran Mutlak, Relatif, dan Persentase dalam Sains-Rekayasa** (`6` subbab)
12. **Bab 12 — Aturan Rantai Multivariabel Kasus I: Lintasan Satu Parameter $\frac{d}{dt}f(\mathbf{r}(t))$** (`6` subbab)
13. **Bab 13 — Aturan Rantai Multivariabel Kasus II & Umum: Multi-Parameter dan Diagram Pohon Ketergantungan** (`5` subbab)
14. **Bab 14 — Turunan Pemetaan $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$, Matriks Jacobian $D\mathbf{f}$, dan Komposisi Matriks** (`6` subbab)
15. **Bab 15 — Teorema Fungsi Implisit pada $F(x,y)=0$ dan $F(x,y,z)=0$ beserta Syarat $\partial F/\partial z \neq 0$** (`6` subbab)
16. **Bab 16 — Diferensiasi Implisit Sistem Persamaan Simultan dan Determinan Jacobian Terikat** (`5` subbab)
17. **Bab 17 — Turunan Parsial dengan Peubah Tak-Bebas: Notasi Subskrip Kendala dan Metode Diferensial** (`6` subbab)
18. **Bab 18 — Identitas Termodinamika & Ekonomi: Aturan Resiprokal, Aturan Siklik `-1`, dan Fungsi Homogen Euler** (`5` subbab)
19. **Bab 19 — Katalog Kesalahan Umum: Mencampur $df/dt$ vs $\partial f/\partial t$ dan Membatalkan Simbol $\partial$ secara Palsu** (`6` subbab)
20. **Bab 20 — Latihan Terpadu Lintas Topik: Aturan Rantai, Jacobian, Sistem Implisit, dan Peubah Terikat** (`5` subbab)
21. **Bab 21 — Studi Kasus Komprehensif: Sensitivitas Keadaan Gas Nyata van der Waals dan Audit Galat Kalorimetri** (`6` subbab)
