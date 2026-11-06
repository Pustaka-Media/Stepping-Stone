# Audit Kerangka Awal & Arsitektur Lintas-Buku — Rumpun 03 (`03. Kalkulus Multivariabel`, `Buku 15` s.d. `Buku 21`)

## 1. Ringkasan Eksekutif Audit Non-Destruktif (`Blueprint Buku 15.md` s.d. `Blueprint Buku 21.md`)

Seluruh **7 berkas Blueprint kerangka awal** pada `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/` telah dibaca penuh (`100%` baris) dan dikunci hash `SHA-256` awalnya tanpa menyentuh satu byte pun (`0` diff):

1. `Blueprint Buku 15.md` (`# Buku 15 — Fungsi Multivariabel dan Geometri Ruang`, `159` baris, `22` bab kerangka luar, `0` subbab, `SHA256: 5a8debebe4c751e122faad5edb931fdb4f02981508c1562ef638ff14b68856ae`)
2. `Blueprint Buku 16.md` (`# Buku 16 — Turunan Parsial dan Diferensial Total`, `152` baris, `21` bab kerangka luar, `0` subbab, `SHA256: 10f16640400916d10c0cc351ebe793c518232eabc2d6ba3dedd3b653fa38039c`)
3. `Blueprint Buku 17.md` (`# Buku 17 — Gradien, Turunan Berarah, dan Bidang Singgung`, `132` baris, `18` bab kerangka luar, `0` subbab, `SHA256: 391e0bf708698218a714fab81a144be570a1cb19b908fb622c38728eeaddd365`)
4. `Blueprint Buku 18.md` (`# Buku 18 — Optimasi Multivariabel dan Pengali Lagrange`, `145` baris, `20` bab kerangka luar, `0` subbab, `SHA256: 78e5a062d3e249f8d61e3602aa8617725b412f8cd4236c2e9624e5571809d058`)
5. `Blueprint Buku 19.md` (`# Buku 19 — Integral Lipat Dua dan Tiga`, `166` baris, `23` bab kerangka luar, `0` subbab, `SHA256: 6ba01b16b8753d20b56110a33294c7bb4605d7e240a736ff197b0facf7f81cbe`)
6. `Blueprint Buku 20.md` (`# Buku 20 — Koordinat Polar, Silinder, dan Bola dalam Integrasi`, `139` baris, `19` bab kerangka luar, `0` subbab, `SHA256: 30b1b3e06622d918d0e91b8a386bcf2714b9536fb282da79ac4c19caa0744dc0`)
7. `Blueprint Buku 21.md` (`# Buku 21 — Integral Garis dan Permukaan Fungsi Skalar`, `159` baris, `22` bab kerangka luar, `0` subbab, `SHA256: 52349f7775752e1db6ff436fbc2350ada021cfc3c282bae12332d1b3caa12c71`)

---

## 2. Lima Temuan Struktural Lintas-40-Buku yang Diselesaikan oleh Riset Rumpun 03

1. **Penghapusan Tambalan Darurat "Modul Vektor Tanpa Buku 22" secara Permanen di `Buku 15`, `Buku 17`, dan `Buku 21`:**
   - Pada draf lama, penulis kerangka menunda aljabar vektor dasar ($\mathbf{u}\cdot\mathbf{v}$, proyeksi, $\mathbf{u}\times\mathbf{v}$) ke `Buku 22` (*Medan Vektor*), sehingga terpaksa menambal catatan darurat berulang di `Buku 15` Bab 3–4, `Buku 17` Bab 1–2, dan `Buku 21` Bab 11.
   - Solusi arsitektural kita mengikuti `CLP-3` (`clp_3d_geometry.tex`), `MIT 18.02` (`Lectures 0–5`), `APEX V5` (`Ch. 10`), dan `Active Calculus Vector` (`Ch. 9`): **`Buku 15` Bab 1–5 menuntaskan secara utuh dan mandiri seluruh Geometri Koordinat & Aljabar Vektor $\mathbb{R}^3$** (vektor komponen, hasil kali titik & proyeksi ortogonal, hasil kali silang & volume paralelepiped, persamaan vektor garis & jarak garis bersilangan, serta bidang bervektor normal), sementara **medan vektor $\mathbf{F}(x,y,z)$ dikunci 100% tetap milik `Buku 22`**.
2. **Penyelamatan Kalkulus Kurva Ruang 3D ($\mathbf{r}(t)$, Frenet–Serret $\mathbf{T},\mathbf{N},\mathbf{B}$, Kelengkungan $\kappa$, Torsi $\tau$, Hukum II Kepler) di Paruh Pembuka `Buku 21`:**
   - Hasil pembacaan penuh `Blueprint Buku 22.md` membuktikan bahwa `Buku 22` fokus pada medan vektor $\mathbf{F}(\mathbf{x})$ dan **sama sekali tidak** memuat kalkulus fungsi bernilai vektor satu parameter $\mathbf{r}(t)$, padahal `Buku 13` membatasi diri pada kurva datar 2D.
   - Karena `Buku 21` (*Integral Garis dan Permukaan Fungsi Skalar*) di draf lamanya pun sudah membuka diri dengan parametrisasi kurva 3D dan reparametrisasi panjang busur, maka **Bab 1–5 `Buku 21`** secara alami dan utuh menuntaskan **kalkulus fungsi bernilai vektor $\mathbf{r}(t)$, kecepatan-percepatan 3D & Hukum II Kepler, fungsi panjang busur $s(t)$ & reparametrisasi $\mathbf{r}(s)$, serta kerangka Frenet–Serret ($\mathbf{T},\mathbf{N},\mathbf{B}$), kelengkungan $\kappa$, dan torsi $\tau$** sebelum masuk ke integral garis skalar $\int_C f\,ds$ dan integral permukaan skalar $\iint_S g\,dS$!
3. **Sinkronisasi Tajam Kuadratur Multidimensi (`Buku 19` vs `Buku 33` Bab 6) & Metode Gradien (`Buku 18` vs `Buku 33` Bab 19):**
   - Pembacaan penuh `Blueprint Buku 33.md` menemukan bahwa `Buku 33` **Bab 6** secara eksplisit mengecualikan kuadratur multidimensi (*"kuadratur multidimensi bukan bagian bab ini"*), sedangkan `Buku 33` **Bab 19** secara eksplisit menampung metode *gradient descent/ascent* penuh (*laju belajar, kondisi henti, galat*).
   - Oleh karena itu, **`Buku 19` Bab 19** menyajikan **aturan titik-tengah & trapesium hasil-kali tensor pada kisi 2D/3D beserta taksiran galatnya secara mandiri**, sedangkan **`Buku 18` Bab 17** menyajikan **intuisi geometri arah penurunan tercuram & pemilihan panjang langkah satu iterasi eksak** sambil mendelegasikan analisis konvergensi iteratif ke **`Buku 33` Bab 19**.
4. **Penghilangan Duplikasi Polar 1D antara `Buku 13` dan `Buku 20` + Pengangkatan Determinan Jacobian Umum 2D/3D:**
   - Draf lama `Buku 20` mengulang 4 bab konversi polar 2D dasar yang sudah tuntas di `Buku 01` & `Buku 13`, sambil meremehkan determinan Jacobian umum menjadi sekadar "pengantar singkat".
   - Rancangan baru `Buku 20` (`20 bab, 117 subbab`) langsung menghubungkan `Buku 13` ke **elemen luas polar $dA = r\,dr\,d\theta$ & integral Gaussian $\int_{-\infty}^\infty e^{-x^2}dx = \sqrt{\pi}$**, **koordinat silinder $r\,dz\,dr\,d\theta$**, **koordinat bola $\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$ & gaya gravitasi cangkang bola Newton (`MIT 18.02 Supp Note G`)**, serta **Teorema Perubahan Peubah Umum 2D & 3D beserta aturan resiprokal Jacobian $\frac{\partial(x,y)}{\partial(u,v)} = \left(\frac{\partial(u,v)}{\partial(x,y)}\right)^{-1}$ (`MIT 18.02 Supp Note CV`)**!
5. **Penggantian Bab Pengisi Generik Akhir Buku menjadi MateriSubstansial Bernilai Komersial Tinggi:**
   - Pada `Buku 16`: ditambahkan **Keterdiferensialan Fréchet vs Sekadar Keberadaan Turunan Parsial** + **Turunan Parsial Peubah Tak-Bebas Termodinamika $(\partial w/\partial x)_y$ & Aturan Siklik `-1` (`MIT 18.02 Supp Note N`)** + **Matriks Jacobian $D\mathbf{f}$ & Sistem Implisit Multi-Persamaan**.
   - Pada `Buku 17` (`18 bab` $\to$ **`19 bab, 112 subbab`**): ditambahkan **Kegagalan Rumus Pintas $D_{\mathbf{u}}f = \nabla f\cdot\mathbf{u}$ pada Fungsi Tak-Terdiferensialkan**, **Garis Singgung Perpotongan Dua Permukaan $\nabla F \times \nabla G$**, serta **Polinomial Taylor Orde-2 & Batas Galat Kuadratik Multivariabel (`CLP-3`)**.
   - Pada `Buku 18`: ditambahkan **Regresi Kuadrat Terkecil (*Ordinary Least Squares*, `MIT 18.02 Supp Note LS`)**, **Kegagalan Kualifikasi Kendala $\nabla g = \mathbf{0}$ (Fenomena Fritz John)**, **Interpretasi Ekonomi Harga Bayangan $\lambda = df^*/dc$**, **Dua Pengali Lagrange Lengkap (Termasuk Jebakan Pembagian Nol $(1-\lambda)$)**, dan **Kendala Ketaksamaan $g(\mathbf{x}) \le c$**.

---

## 3. Rekapitulasi Struktur 7 Buku Rumpun 03 (`147 Bab`, `860 Subbab`)

- **Buku 15 — *Fungsi Multivariabel dan Geometri Ruang***: **`22` bab**, **`129` subbab** (sebaran `{5, 6, 7}`)
- **Buku 16 — *Turunan Parsial dan Diferensial Total***: **`21` bab**, **`123` subbab** (sebaran `{5, 6, 7}`)
- **Buku 17 — *Gradien, Turunan Berarah, dan Bidang Singgung***: **`19` bab**, **`112` subbab** (sebaran `{5, 6, 7}`)
- **Buku 18 — *Optimasi Multivariabel dan Pengali Lagrange***: **`20` bab**, **`118` subbab** (sebaran `{5, 6, 7}`)
- **Buku 19 — *Integral Lipat Dua dan Tiga***: **`23` bab**, **`134` subbab** (sebaran `{5, 6, 7}`)
- **Buku 20 — *Koordinat Polar, Silinder, dan Bola dalam Integrasi***: **`20` bab**, **`117` subbab** (sebaran `{5, 6, 7}`)
- **Buku 21 — *Integral Garis dan Permukaan Fungsi Skalar***: **`22` bab**, **`127` subbab** (sebaran `{5, 6, 7}`)

---

## 4. Matriks Penguncian Batas Lintas Rumpun (`Buku 15–21` terhadap `Buku 01–40`)

- **`Buku 15` vs `Buku 03` & `Buku 22` & `Buku 39`:** Membangun aljabar vektor statis $\mathbb{R}^3$, garis, bidang, permukaan kuadrik, peta kontur, topologi elementer himpunan terbuka/tertutup/terbatas/kompak di $\mathbb{R}^n$, serta limit & kekontinuan multivariabel; **dilarang** membahas medan vektor $\mathbf{F}(\mathbf{x})$ (`Buku 22`) maupun bukti kekompakan abstrak ruang metrik Heine–Borel (`Buku 39`).
- **`Buku 16` vs `Buku 07–08` & `Buku 17–18`:** Menuntaskan turunan parsial segala orde, simetri Clairaut & lawan contoh Peano, keterdiferensialan Fréchet, diferensial total, aturan rantai & matriks Jacobian, sistem fungsi implisit, serta peubah terikat termodinamika; gradien/turunan berarah milik `Buku 17` dan optimasi milik `Buku 18`.
- **`Buku 17` vs `Buku 16`, `Buku 18`, & `Buku 22–25`:** Menuntaskan operator gradien $\nabla f$, turunan berarah $D_{\mathbf{u}}f$, ortogonalitas terhadap kurva/permukaan ketinggian, bidang singgung & garis normal eksplisit/implisit, garis singgung perpotongan dua permukaan, dan sisa Taylor kuadratik; **dilarang** membahas uji potensial konservatif/integral garis medan gradien (`Buku 25`).
- **`Buku 18` vs `Buku 05` & `Buku 33`:** Menuntaskan optimasi tak-terkendala (Hessian, OLS), nilai ekstrem pada himpunan kompak, satu & dua pengali Lagrange, sensitivitas harga bayangan $\lambda = df^*/dc$, kualifikasi kendala $\nabla g \neq \mathbf{0}$, dan kendala ketaksamaan $g \le c$; konvergensi algoritme *gradient descent* multi-iterasi dikunci di `Buku 33` Bab 19.
- **`Buku 19` vs `Buku 13–14`, `Buku 20`, & `Buku 33`:** Menuntaskan jumlah Riemann 2D/3D Kartesius, Teorema Fubini & lawan contoh Fichtenholz, pembalikan urutan integrasi, 6 permutasi urutan $dz\,dy\,dx$, massa/pusat massa/momen inersia 2D & 3D berkerapatan umum $\rho(x,y,z)$, rapat peluang gabungan 2D, serta kuadratur hasil-kali tensor pada kisi kotak; koordinat lengkung & Jacobian umum dikunci di `Buku 20`.
- **`Buku 20` vs `Buku 13`, `Buku 19`, & `Buku 21`:** Menuntaskan transformasi integral lipat ke koordinat polar (termasuk integral Gaussian $\sqrt{\pi}$), silinder, bola (termasuk tarikan gravitasi Newton), irisan kerucut fokus polar dalam mekanika orbit, serta Teorema Perubahan Peubah Umum 2D & 3D berdeterminan Jacobian $\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|$.
- **`Buku 21` vs `Buku 13` & `Buku 22–28`:** Menuntaskan kalkulus kurva ruang $\mathbf{r}(t)$ (panjang busur, kerangka Frenet–Serret $\mathbf{T},\mathbf{N},\mathbf{B}$, kelengkungan, torsi, Hukum II Kepler), integral garis **fungsi skalar** $\int_C f\,ds$, parametrisasi permukaan reguler $\mathbf{r}(u,v)$, luas permukaan $\iint_D \|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv$, dan integral permukaan **fungsi skalar** $\iint_S g\,dS$; **seluruh integral garis kerja vektor $\int_C \mathbf{F}\cdot d\mathbf{r}$, fluks permukaan berorientasi $\iint_S \mathbf{F}\cdot\mathbf{n}\,dS$, serta Teorema Green, Stokes, dan Divergensi Gauss dikunci mutlak milik `Buku 24`–`Buku 28`**.
