# Catatan Riset Materi — Buku 20: *Koordinat Polar, Silinder, dan Bola dalam Integrasi*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 20.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 20.md` (`SHA256: 30b1b3e06622d918d0e91b8a386bcf2714b9536fb282da79ac4c19caa0744dc0`, `139` baris, `19` bab kerangka luar, `0` subbab).
- **Misi Buku 20:** Mengubah integral lipat dua dan tiga yang menyiksa dalam koordinat Kartesius menjadi integral elementer yang jernih melalui keselarasan geometri domain-integran dan **Teorema Perubahan Peubah Umum Multivariabel**: koordinat polar 2D ($dA = r\,dr\,d\theta$, termasuk penurunan legendaris **integral Gaussian $\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}$**), persamaan fokus polar irisan kerucut dalam mekanika orbit, koordinat silinder 3D ($dV = r\,dz\,dr\,d\theta$), koordinat bola 3D ($dV = \rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$, termasuk **gaya gravitasi cangkang & bola pejal Newton**), serta **Determinan Jacobian Umum 2D & 3D $\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|$ beserta aturan resiprokal Jacobian (`MIT 18.02 Supp Note CV`)**.

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-MIT1802-MV-07` (`05f51f37ac3bb5801af56e6879728f68_multipl_integrls.pdf` & `759e65e66759922ddcb596c3c9e392e1_gravitnl_attracn.pdf`):**
   - Menurunkan faktor skala luas umum $dA = \left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv$ dari luas jajargenjang singgung $|\overrightarrow{PQ}\times\overrightarrow{PR}|$ pada kisi kontur $u=u_0, v=v_0$, membuktikan **identitas resiprokal Jacobian** $\frac{\partial(x,y)}{\partial(u,v)}\cdot\frac{\partial(u,v)}{\partial(x,y)} = 1$ (sangat ampuh ketika transformasi diberikan maju $u(x,y), v(x,y)$ dan sukar dibalik eksplisit!), serta merumuskan dua metode sistematis memasang batas integrasi $(u,v)$.
   - Membuktikan bahwa dalam koordinat bola, faktor $\frac{1}{\rho^2}$ pada Hukum Gravitasi Kuadrat Terbalik Newton **saling meniadakan secara ajaib** dengan faktor $\rho^2$ pada elemen volume $dV = \rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$, menyederhanakan tarikan sumbu-$z$ menjadi $F_z = G\iiint_V \delta\cos\varphi\sin\varphi\,d\rho\,d\varphi\,d\theta$ (sehingga integral tak wajar di titik asal sekalipun menjadi integral wajar mulus!).
2. **`SRC-CLP3-INT-03` (`clp3_integrals.tex`, `L2120–L2550` & `L5406–L7114`) & `SRC-MATHLIB4-MV-06` (`Jacobian.lean`):**
   - Menekankan disiplin **konvensi baku sudut bola matematika** ($\theta \in [0, 2\pi]$ azimut, $\varphi \in [0, \pi]$ sudut zenit/kolatitude dari sumbu-$z$ positif sehingga $\sin\varphi \ge 0$ identik) **sekaligus memperingatkan konvensi terbalik fisika/ISO** agar pembaca kebal dari kebingungan lintas buku teks!

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Bukti Ketat Apit Cakram untuk Integral Gaussian $\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}$ (`CLP-3`):**
   - Mengapit kotak $[-R,R]^2$ di antara cakram $D_R$ dan $D_{\sqrt{2}R}$ menghasilkan ketaksamaan ketat $\pi(1 - e^{-R^2}) \le \left(\int_{-R}^R e^{-x^2}dx\right)^2 \le \pi(1 - e^{-2R^2})$ untuk setiap $R>0$ tanpa celah logika sedikit pun.
2. **Wajibnya Nilai Mutlak Jacobian & Kekuatan Resiprokal Jacobian (`MIT 18.02 Supp Note CV` Ex 2 & Ex 3):**
   - Pada $u = x+y, v = x-y$ di $|x+y|\le 1, |x-y|\le 1$: $\frac{\partial(x,y)}{\partial(u,v)} = -\frac{1}{2} \implies dA = +\frac{1}{2}du\,dv$, menghasilkan $\iint_R \left(\frac{x-y}{x+y+2}\right)^2 dA = \frac{2}{9}$ (terverifikasi kuadratur `N=400`: `0.22222016 vs 0.22222222`).
   - Pada $u = x^2-y^2, v = y/x$ di $1\le x^2-y^2\le 4, 0\le y\le x/2$: tanpa menginverskan $x(u,v), y(u,v)$, resiprokal $\frac{\partial(u,v)}{\partial(x,y)} = 2(1-v^2)$ langsung memberi $\iint_R \frac{y}{x}\,dA = \frac{3}{4}\ln\frac{4}{3}$.
3. **Volume & Inersia Bola Pejal vs Elipsoida Skala Jacobian 3D:**
   - Transformasi $x=au, y=bu, z=cw$ ber-Jacobian $abc$ menghasilkan volume elipsoida $\frac{4}{3}\pi abc$ dan momen inersia bola pejal homogen $I_z = \frac{2}{5}MR^2$; volume kerucut es krim $\varphi \le \frac{\pi}{6}, \rho \le R$ bernilai $\frac{2-\sqrt{3}}{3}\pi R^3$.
4. **Tarikan Gravitasi Tudung Bola & Setengah Bola (`MIT 18.02 Supp Note G`):**
   - Setengah bola berkerapatan $\delta = \sqrt{x^2+y^2}$ menarik massa satuan di pusat sebesar $F_z = \frac{\pi G a^2}{3}$, sedangkan tudung bola $a/\cos\varphi \le \rho \le a\sqrt{2}$ ($0\le\varphi\le\pi/4$) menghasilkan $F_z = 2\pi G a\left(\frac{3\sqrt{2}}{4}-1\right)$.

---

## 4. Rencana Arsitektur 20 Bab (`117 Subbab`) — Buku 20

1. **Bab 1 — Dari Kisi Persegi ke Kisi Melingkar: Penyegaran Koordinat Polar dan Elemen Luas $dA = r\,dr\,d\theta$** (`6` subbab)
2. **Bab 2 — Integral Lipat Dua Polar pada Juring, Cincin, dan Cakram Tak-Berpusat ($r = 2a\cos\theta$)** (`6` subbab)
3. **Bab 3 — Daerah Polar Umum $r_1(\theta) \le r \le r_2(\theta)$ dan Urutan Integrasi Terbalik $d\theta\,dr$** (`5` subbab)
4. **Bab 4 — Volume, Massa Lamina Tak-Homogen, dan Momen Inersia Cakram-Baling dalam Koordinat Polar** (`6` subbab)
5. **Bab 5 — Permata Analisis Klasik: Bukti Apit Polar Integral Gaussian $\int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt{\pi}$ dan Rapat Normal Bivariat** (`7` subbab)
6. **Bab 6 — Persamaan Fokus Polar Irisan Kerucut $r = \frac{ed}{1 + e\cos\theta}$ dan Geometri Orbit Satelit** (`6` subbab)
7. **Bab 7 — Geometri Koordinat Silinder $(r, \theta, z)$ dan Permukaan Baku Silinder-Paraboloida-Kerucut** (`6` subbab)
8. **Bab 8 — Integral Lipat Tiga dalam Koordinat Silinder ($dV = r\,dz\,dr\,d\theta$) dan Strategi Urutan Integrasi** (`6` subbab)
9. **Bab 9 — Massa, Sentroid, dan Momen Inersia Rotasi Poros-Turbin-Roda Gila dalam Koordinat Silinder** (`5` subbab)
10. **Bab 10 — Geometri Koordinat Bola $(\rho, \theta, \varphi)$ dan Disiplin Konvensi Sudut Matematika vs Fisika** (`7` subbab)
11. **Bab 11 — Penurunan Geometri & Jacobian Elemen Volume Bola $dV = \rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$** (`6` subbab)
12. **Bab 12 — Integral Lipat Tiga Bola pada Bola Berongga, Juring Kerucut Es Krim, dan Bola Terpancung Bidang** (`6` subbab)
13. **Bab 13 — Aplikasi Fisika Koordinat Bola: Inersia Planet Berlapis, Rapat Muatan Atom, dan Gravitasi Newton** (`5` subbab)
14. **Bab 14 — Pemetaan Transformasi Bidang $(u,v) \mapsto (x,y)$, Kisi Kurva Kontur, dan Distorsi Jajargenjang Lokal** (`6` subbab)
15. **Bab 15 — Determinan Jacobian Dua Dimensi $\frac{\partial(x,y)}{\partial(u,v)}$ dan Teorema Perubahan Peubah Integral Lipat Dua** (`6` subbab)
16. **Bab 16 — Aturan Resiprokal Jacobian $\frac{\partial(x,y)}{\partial(u,v)} = \left(\frac{\partial(u,v)}{\partial(x,y)}\right)^{-1}$ dan Teknik Transformasi Batas** (`5` subbab)
17. **Bab 17 — Teorema Perubahan Peubah Tiga Dimensi $\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|$ dan Geometri Elipsoida Umum** (`6` subbab)
18. **Bab 18 — Pohon Keputusan Pemilihan Sistem Koordinat: Kartesius vs Polar vs Silinder vs Bola vs $(u,v,w)$ Kustom** (`5` subbab)
19. **Bab 19 — Katalog Kesalahan Umum: Lupa Faktor Jacobian, Menghilangkan Nilai Mutlak, dan Salah Rentang $\varphi\in[0,\pi]$** (`6` subbab)
20. **Bab 20 — Studi Kasus Komprehensif: Pemodelan Medan Gravitasi Bumi Berlapis PREM dan Desain Lensa Akustik** (`6` subbab)
