# Catatan Riset Materi — Buku 15: *Fungsi Multivariabel dan Geometri Ruang*

## 1. Posisi Strategis & Audit Kerangka Awal (`Blueprint Buku 15.md`)

- **Identitas Baseline Terkunci:** `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/03. Kalkulus Multivariabel/Blueprint Buku 15.md` (`SHA256: 5a8debebe4c751e122faad5edb931fdb4f02981508c1562ef638ff14b68856ae`, `159` baris, `22` bab kerangka luar, `0` subbab).
- **Misi Buku 15:** Menjadi pintu gerbang tunggal seluruh **Rumpun 03 (`03. Kalkulus Multivariabel`)** dengan membangun secara utuh dan mandiri: (1) sistem koordinat & aljabar vektor ruang $\mathbb{R}^3$ ($\mathbf{u}\cdot\mathbf{v}$, proyeksi ortogonal, $\mathbf{u}\times\mathbf{v}$, hasil kali skalar rangkap, garis, dan bidang), (2) anatomi silinder, permukaan kuadrik, fungsi multivariabel, irisan melintang (*traces*), kurva kontur, dan permukaan ketinggian, serta (3) topologi elementer $\mathbb{R}^n$ dan teori limit serta kekontinuan multivariabel.
- **Perbaikan Struktural Utama dari Draf Lama (`22 bab` dipertahankan $\to$ **`22 bab, 129 subbab`**):**
  1. **Menghapus Permanen Tambalan Darurat "Modul Vektor Tanpa Buku 22":** Memasukkan secara resmi dan lengkap **Aljabar Vektor Ruang, Hasil Kali Titik & Proyeksi, serta Hasil Kali Silang & Hasil Kali Skalar Rangkap** di Bab 2–4 sehingga `Buku 15`, `Buku 17`, dan `Buku 21` berdiri 100% kokoh tanpa tambalan darurat, sementara medan vektor $\mathbf{F}(\mathbf{x})$ tetap murni milik `Buku 22`.
  2. **Mengisi Kekosongan Topologi Dasar $\mathbb{R}^n$ & Jebakan Limit Multivariabel Tingkat Tinggi:** Menambahkan himpunan terbuka, tertutup, titik batas, terbatas, dan kompak (fondasi wajib Teorema Nilai Ekstrem di `Buku 18` & Teorema Fubini di `Buku 19`), serta menyajikan lawan contoh legendaris `CLP-3` di mana limit bernilai $0$ sepanjang **setiap garis lurus** melalui $(0,0)$ namun tetap **tidak ada**!

---

## 2. Temuan Sumber Primer & Presisi Teoretis

1. **`SRC-CLP3-GEOM-01` (`clp_3d_geometry.tex`, `L1–L4407`) & `SRC-APEX5-MV-05` (`10_Cross_Product.tex`, `10_Planes.tex`):**
   - Menurunkan aturan kaidah tangan kanan sistem koordinat $\mathbb{R}^3$, jarak titik ke garis $d = \frac{\|\overrightarrow{PQ}\times\mathbf{v}\|}{\|\mathbf{v}\|}$, jarak titik ke bidang $d = \frac{|ax_0+by_0+cz_0-d_0|}{\sqrt{a^2+b^2+c^2}}$, serta jarak terpendek dua garis bersilangan (*skew lines*) sebagai proyeksi penghubung pada normal bersama $\mathbf{n} = \mathbf{d}_1 \times \mathbf{d}_2$.
   - Mengajarkan pembacaan keenam keluarga **permukaan kuadrik** (elipsoida, paraboloida eliptik, paraboloida hiperbolik pelana, kerucut eliptik, hiperboloida berdaun satu, dan hiperboloida berdaun dua) **tanpa hafalan buta**, murni melalui irisan bidang $x=k, y=k, z=k$ dan hitung tanda koefisien bentuk baku setelah melengkapkan kuadrat!
2. **`SRC-CLP3-PD-02` (`clp_partial_derivs.tex`, `L442–L540`):**
   - Menyajikan lawan contoh pamungkas $f(x,y) = \frac{(2x-y)^2}{x-y}$ ($x\neq y$), $f(x,x)=0$: dalam koordinat polar $f(r\cos\theta,r\sin\theta) = r\frac{(2\cos\theta-\sin\theta)^2}{\cos\theta-\sin\theta} \to 0$ untuk **setiap sudut tetap $\theta$**, namun sepanjang kurva kubik $y = x - x^3$ berlaku $f(x, x-x^3) = \frac{(1+x^2)^2}{x} \to \pm\infty$, bahkan pada setiap lingkaran $x^2+y^2 = r^2$ fungsi memetakan ke seluruh $(-\infty,+\infty)$!
3. **`SRC-ACV-MV-04` (`S_mv_deriv_functions.ptx`, `S_mv_deriv_limits.ptx`):**
   - Menekankan pembacaan **kerapatan garis kontur**: kontur rapat menandakan kemiringan terjal, kontur renggang menandakan lereng landai, kontur konsentris tertutup menandakan puncak/cekungan, dan kontur hiperbolik berpotongan menandakan celah pelana (*saddle pass*).

---

## 3. Contoh Emas Komersial & Verifikasi Matematika Lokal (`DERIVASI_LOKAL_TERVERIFIKASI_PYTHON`)

1. **Volume Paralelepiped & Verifikasi Ganda Jarak Dua Garis Bersilangan:**
   - Vektor rusuk $\mathbf{u}=(2,-1,3), \mathbf{v}=(1,4,-2), \mathbf{w}=(3,0,5)$ memiliki $\mathbf{v}\times\mathbf{w} = (20,-11,-12)$ dan volume $|\mathbf{u}\cdot(\mathbf{v}\times\mathbf{w})| = 15$.
   - Dua garis bersilangan $\mathbf{r}_1(t)=(1,0,2)+t(2,-1,2)$ dan $\mathbf{r}_2(s)=(3,3,0)+s(1,2,-2)$ memiliki normal bersama $\mathbf{n} = \mathbf{d}_1\times\mathbf{d}_2 = (-2,6,5)$ dan kuadrat jarak terpendek eksak $\frac{(2(-2)+3(6)+(-2)(5))^2}{4+36+25} = \frac{16}{65}$ ($d = \frac{4}{\sqrt{65}}$), cocok 100% eksak dengan minimisasi langsung $\|\mathbf{r}_1(t)-\mathbf{r}_2(s)\|^2$.
2. **Reduksi Bentuk Baku Permukaan Kuadrik Teracak:**
   - Persamaan $4x^2 - y^2 + 2z^2 - 8x + 6y + 4z - 7 = 0$ direduksi lewat melengkapkan kuadrat menjadi $(x-1)^2 - \frac{(y-3)^2}{4} + \frac{(z+1)^2}{2} = 1$, mengidentifikasinya secara pasti sebagai **hiperboloida berdaun satu** berpusat di $(1,3,-1)$ dengan sumbu simetri sejajar sumbu-$y$.
3. **Jebakan Sinar Lurus `CLP-3` vs Parabolik Derajat Tak-Seimbang:**
   - Membandingkan $h(x,y) = \frac{x^2 y}{x^4+y^2}$ (nol pada semua garis $y=mx$, bernilai $\frac{1}{2}$ pada $y=x^2$, tetapi terbatas di $[-1/2, 1/2]$) dengan $f(x,y) = \frac{(2x-y)^2}{x-y}$ (nol pada semua sinar lurus **dan** semua parabola $y = cx^2$ dengan $c\neq 0$, namun tak terbatas di setiap lingkungan $(0,0)$ sepanjang $y = x - x^3$).
4. **Bukti Konvergensi Limit Seragam Sudut via Polar & Teorema Apit:**
   - Untuk $g(x,y) = \frac{3x^2 y}{x^2+y^2}$, ketaksamaan $x^2 \le x^2+y^2$ langsung memberi $|g(x,y) - 0| \le 3|y| \le 3\sqrt{x^2+y^2}$, membuktikan $\lim_{(x,y)\to(0,0)} g(x,y) = 0$ secara eksak dengan pemilihan $\delta = \varepsilon/3$.

---

## 4. Rencana Arsitektur 22 Bab (`129 Subbab`) — Buku 15

1. **Bab 1 — Sistem Koordinat Ruang $\mathbb{R}^3$, Jarak Euclid, dan Persamaan Bola** (`6` subbab)
2. **Bab 2 — Vektor di $\mathbb{R}^2$ dan $\mathbb{R}^3$: Komponen, Norma, Vektor Satuan, dan Kombinasi Linear** (`6` subbab)
3. **Bab 3 — Hasil Kali Titik (*Dot Product*), Sudut Antarvektor, Proyeksi Ortogonal, dan Penguraian Gaya** (`6` subbab)
4. **Bab 4 — Hasil Kali Silang (*Cross Product*), Luas Jajargenjang, dan Volume Paralelepiped** (`7` subbab)
5. **Bab 5 — Persamaan Vektor Garis, Garis Bersilangan (*Skew Lines*), dan Bidang dalam Ruang** (`6` subbab)
6. **Bab 6 — Jarak dan Sudut Geometri Ruang: Titik-Garis, Titik-Bidang, dan Perpotongan Dua Bidang** (`5` subbab)
7. **Bab 7 — Permukaan Silindris dan Prinsip Irisan Melintang (*Traces*) di Ruang Tiga Dimensi** (`6` subbab)
8. **Bab 8 — Klasifikasi Enam Keluarga Permukaan Kuadrik dan Teknik Melengkapkan Kuadrat** (`6` subbab)
9. **Bab 9 — Fungsi Dua dan Lebih Peubah: Domain Alami, Jangkauan, dan Representasi Tabel-Aljabar** (`6` subbab)
10. **Bab 10 — Grafik Permukaan $z = f(x,y)$ dan Pembacaan Profil Penampang Vertikal** (`5` subbab)
11. **Bab 11 — Kurva Ketinggian (*Level Curves*), Peta Kontur Topografi, dan Isokuan Ekonomi** (`6` subbab)
12. **Bab 12 — Fungsi Tiga Peubah $w = f(x,y,z)$ dan Permukaan Ketinggian (*Isosurfaces*)** (`6` subbab)
13. **Bab 13 — Topologi Dasar $\mathbb{R}^n$: Bola Terbuka, Titik Batas, Himpunan Terbuka, Tertutup, dan Kompak** (`7` subbab)
14. **Bab 14 — Konsep Limit Fungsi Multivariabel dan Mengapa Pendekatan Dua Arah Tidak Lagi Cukup** (`6` subbab)
15. **Bab 15 — Hukum Limit Multivariabel, Bentuk Tak Tentu Aljabar, dan Teorema Apit (*Squeeze Theorem*)** (`6` subbab)
16. **Bab 16 — Membuktikan Limit Tidak Ada: Uji Dua Lintasan, Kurva Parabolik, dan Jebakan Sinar Lurus `CLP-3`** (`5` subbab)
17. **Bab 17 — Limit dalam Koordinat Polar dan Kriteria Konvergensi Seragam terhadap Sudut $\theta$** (`6` subbab)
18. **Bab 18 — Kekontinuan Fungsi Multivariabel, Fungsi Komposisi, dan Perluasan Kontinu di Titik Berlubang** (`6` subbab)
19. **Bab 19 — Katalog Kesalahan Umum: Domain Tersembunyi, Ilusi Garis Lurus $y=mx$, dan Salah Klasifikasi Kuadrik** (`5` subbab)
20. **Bab 20 — Pemodelan Ruang Keadaan Multivariabel dalam Fisika Termal, Geodesi, dan Ekonomi Produksi** (`6` subbab)
21. **Bab 21 — Latihan Terpadu Lintas Topik: Vektor, Bidang, Kuadrik, Kontur, dan Diagnostik Limit** (`5` subbab)
22. **Bab 22 — Studi Kasus Komprehensif: Rekonstruksi Medan Ketinggian Topografi dan Audit Keterbatasan Lereng** (`6` subbab)
