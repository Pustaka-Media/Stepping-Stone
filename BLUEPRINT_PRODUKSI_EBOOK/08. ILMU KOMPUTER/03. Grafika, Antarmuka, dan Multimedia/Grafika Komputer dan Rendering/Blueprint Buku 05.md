<h1>Ray Tracing: Monte Carlo dan Path Tracing</h1>

<p><strong>Identitas Buku:</strong> Bidang 08 (Ilmu Komputer) — Cabang 03 (Grafika, Antarmuka, dan Multimedia) — Kelompok Grafika Komputer dan Rendering (Buku 05).</p>
<p><strong>Batas Cakupan:</strong> Ray tracing (Whitted, path tracing, Monte Carlo, NEE/MIS, BSDF mikrofaset GGX, volume rendering, denoising, spectral rendering, BDPT/photon mapping); aplikasi industri (film: Pixar RenderMan/OpenUSD; visualisasi arsitektur dan mesin: Blender Cycles, OctaneRender). TIDAK membahas pipeline rasterisasi (Buku 02), PBR/IBL real-time (Buku 03), pemetaan UV dan filtering tekstur (Buku 04), maupun sintaksis pemrograman shader GLSL/HLSL (Buku 06).</p>

<h2>Daftar Bab Buku 05</h2>

<details>
<summary><h2>Bab 1: Fondasi Geometri Sinar dan Pembangkitan Sinar Kamera</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan representasi matematis sinar 3D serta cara membangkitkan sinar primer dari model kamera pinhole maupun lensa tipis.</p>
  <details>
  <summary><h3>A. Persamaan Parametrik Sinar dan Interval Valid</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan sinar sebagai garis setengah berarah beserta rentang parameter jarak perpotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan representasi sinar 3D beserta pencegahan self-intersection menggunakan offset jarak minimum.</p>
  <h4>Poin bahasan</h4><p>Titik asal sinar, vektor arah ternormalisasi, serta interval parameter valid untuk uji perpotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinar $\mathbf{r}(t) = \mathbf{o} + t\mathbf{d}$ dengan $\mathbf{o} \in \mathbb{R}^3$, $\|\mathbf{d}\|=1$, dan $t \in [t_{\min}, t_{\max}]$ ($t_{\min} = \epsilon > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: normalisasi arah $\mathbf{d} = \mathrm{normalize}(\mathbf{d}_0)$. Langkah 2: evaluasi titik pada jarak $t$ via $\mathbf{p} = \mathbf{o} + t\mathbf{d}$. Langkah 3: terima hit hanya jika $t_{\min} \le t \le t_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\mathbf{o}=(0,1,0)$, $\mathbf{d}=(0,0,-1)$, dan $t=5$, titik hit adalah $\mathbf{p}=(0,1,-5)$. Latihan: hitung $\mathbf{p}$ bila $\mathbf{o}=(1,2,3)$, $\mathbf{d}=(0,6;\, 0;\, 0,8)$, dan $t=10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi matriks klip dan NDC pada pipeline rasterisasi (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh uji perpotongan Bab 2 dan penelusuran jalur Bab 6. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $t_{\min} = 0$ sehingga sinar pantulan memotong kembali segitiga asalnya (<em>shadow acne</em>).</p>
  </details>
  <details>
  <summary><h3>B. Model Kamera Pinhole dan Rasio Aspek</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pembangkitan sinar primer dari posisi piksel layar ke ruang dunia melalui basis ortonormal kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangkitkan arah sinar primer untuk resolusi dan sudut pandang vertikal (FOV) tertentu.</p>
  <h4>Poin bahasan</h4><p>Basis kamera $(u, v, w)$, tinggi viewport, lebar viewport, dan posisi piksel terpusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut pandang vertikal $\theta_v$; $h = 2\tan(\theta_v/2)$; $w_{\text{vp}} = h \cdot \text{aspect}$; koordinat layar ternormalisasi $(s, t) \in [0,1]^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik sampel piksel $(i+0,5, j+0,5)$ dipetakan ke $s=(i+0,5)/W$, $t=(j+0,5)/H$; arah sinar $\mathbf{d}=\mathrm{normalize}(\mathbf{c}_{\text{lower}} + s\mathbf{H}_{\text{vp}} + t\mathbf{V}_{\text{vp}} - \mathbf{o})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\theta_v = 90^\circ$ dan rasio aspek $16:9$, tinggi viewport pada jarak $1$ adalah $h = 2\tan(45^\circ) = 2,0$ dan lebar $w_{\text{vp}} = 2,0 \times 16/9 \approx 3,556$. Latihan: hitung $h$ dan $w_{\text{vp}}$ untuk $\theta_v = 60^\circ$ pada layar $4:3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi optik lensa multi-elemen kompleks di luar model lensa tipis.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke efek kedalaman bidang pada Subbab 1.C. Rujukan: Shirley (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor rasio aspek sehingga gambar hasil render menjadi gepeng atau melebar.</p>
  </details>
  <details>
  <summary><h3>C. Kamera Lensa Tipis dan Depth of Field (DoF)</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan efek buram optik berdasarkan bukaan diafragma dan jarak fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan sinar sekunder dari cakram bukaan menuju bidang fokus untuk efek bokeh alami.</p>
  <h4>Poin bahasan</h4><p>Diameter bukaan (aperture), jarak fokus, dan sampling titik acak seragam pada cakram satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari lensa $R = A/2$; jarak fokus $f$; titik fokus $\mathbf{p}_f = \mathbf{o} + f\mathbf{d}_{\text{pinhole}}$; offset lensa $\mathbf{o}' = \mathbf{o} + R(u_1\mathbf{u} + u_2\mathbf{v})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan $\mathbf{p}_f$ di bidang fokus. Langkah 2: sampel titik $(u_1, u_2)$ di dalam cakram satuan ($u_1^2+u_2^2 \le 1$). Langkah 3: arahkan sinar baru $\mathbf{d}' = \mathrm{normalize}(\mathbf{p}_f - \mathbf{o}')$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R = 0,05$, $f = 10$, $\mathbf{o}=(0,0,0)$, $\mathbf{d}_{\text{pinhole}}=(0,0,-1)$, dan sampel cakram $(1,0)$ sepanjang sumbu $+X$, maka $\mathbf{o}'=(0,05,0,0)$ dan $\mathbf{p}_f=(0,0,-10)$, sehingga $\mathbf{d}' = \mathrm{normalize}(-0,05, 0, -10) \approx (-0,0050, 0, -1,0000)$. Latihan: hitung $\mathbf{d}'$ bila $R=0,2$ dan $f=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aberasi kromatik spektral berbasis ray tracing multi-panjang gelombang secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik sampling cakram Bab 5. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sampel acak seragam di kotak $[-1,1]^2$ lalu menormalisasi tanpa menggeser jari-jari sehingga bentuk bokeh berubah menjadi belah ketupat.</p>
  </details>
  <details>
  <summary><h3>D. Motion Blur Melalui Interval Waktu Rana (Shutter)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan dimensi waktu pada setiap sinar untuk menangkap pergerakan objek dan kamera secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan stempel waktu acak pada setiap sinar kamera selama bukaan rana.</p>
  <h4>Poin bahasan</h4><p>Waktu buka rana $t_0$, waktu tutup $t_1$, dan interpolasi transformasi objek pada waktu sinar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinar bertanda waktu $\mathbf{r}(t, \tau)$ dengan $\tau = t_0 + \xi (t_1 - t_0)$, $\xi \in [0,1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat uji perpotongan, posisi pusat objek dievaluasi dengan interpolasi linear $\mathbf{c}(\tau) = (1-\alpha)\mathbf{c}_0 + \alpha\mathbf{c}_1$ dengan $\alpha = (\tau - t_0)/(t_1 - t_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola bergerak dari $x=0$ pada $t_0=0$ ke $x=2$ pada $t_1=1$. Untuk sampel acak $\xi=0,35$, sinar menguji bola pada posisi $x(0,35) = 0,70$. Latihan: tentukan posisi bola saat $\xi=0,8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika benda tegar atau animasi tulang (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menggunakan bilangan acak strata Bab 5 agar jejak blur lebih halus. Rujukan: Cook, Porter, &amp; Carpenter (1984).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu waktu rana yang sama untuk seluruh sampel dalam satu piksel sehingga motion blur hilang.</p>
  </details>
  <details>
  <summary><h3>E. Ray Differentials untuk Estimasi Jejak Tekstur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menaksir laju perubahan koordinat UV di sepanjang sinar pada perender non-rasterisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggantikan turunan quad 2x2 layar dengan perambatan pasangan sinar pendamping.</p>
  <h4>Poin bahasan</h4><p>Sinar bantu offset satu piksel pada sumbu $x$ dan $y$; proyeksi ke bidang singgung titik perpotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan posisi $\partial \mathbf{p}/\partial x, \partial \mathbf{p}/\partial y$; turunan UV $(\partial u/\partial x, \partial v/\partial x)$ untuk pemilihan LOD tekstur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: lacak sinar utama dan dua sinar diferensial $\mathbf{r}_x, \mathbf{r}_y$. Langkah 2: potongkan $\mathbf{r}_x, \mathbf{r}_y$ dengan bidang tangen di $\mathbf{p}$. Langkah 3: hitung selisih UV sebagai masukan filter tekstur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika selisih posisi $\mathbf{p}_x - \mathbf{p} = (0,02, 0, 0)$ dan skala UV adalah $50\text{ unit/m}$, maka $\Delta u = 1,0$ unit UV per piksel (memicu mipmap pada tekstur resolusi $1024$ setara $\log_2(1024) = 10$ bila tidak dijepit). Latihan: hitung tingkat mip jika $\Delta u = 0,0078125$ pada tekstur $1024 \times 1024$.</p>
  <h4>Batas Cakupan</h4><p>Teori piramida mipmap dan filter EWA telah dituntaskan pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas akhir Buku 04 dengan kebutuhan tekstur path tracer. Rujukan: Igehy (1999); Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran jejak sinar pada pantulan kasar sehingga tekstur kejauhan berkedip tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Uji Perpotongan Sinar dengan Primitif Geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus analitik perpotongan sinar terhadap bola, bidang, segitiga (Möller-Trumbore), dan kotak pembatas sejajar sumbu.</p>
  <details>
  <summary><h3>A. Perpotongan Sinar dengan Bola Analitik</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan kuadrat untuk mencari titik temu terdekat sinar pada permukaan bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan diskriminan perpotongan sinar-bola beserta normal keluarnya.</p>
  <h4>Poin bahasan</h4><p>Pusat bola $\mathbf{c}$, jari-jari $R$, vektor $\mathbf{oc} = \mathbf{o} - \mathbf{c}$, serta parameter kuadrat $a, h, c$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a = \mathbf{d}\cdot\mathbf{d}$, $h = \mathbf{d}\cdot\mathbf{oc}$, $c = \mathbf{oc}\cdot\mathbf{oc} - R^2$; diskriminan $\Delta = h^2 - ac$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\Delta < 0$, tidak ada perpotongan. Jika $\Delta \ge 0$, evaluasi akar terdekat $t = (-h - \sqrt{\Delta})/a$; jika di luar $[t_{\min}, t_{\max}]$, coba akar $(-h + \sqrt{\Delta})/a$. Normal keluar: $\mathbf{n} = (\mathbf{p} - \mathbf{c})/R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathbf{o}=(0,0,5)$, $\mathbf{d}=(0,0,-1)$, $\mathbf{c}=(0,0,0)$, $R=2$: $a=1$, $h=-5$, $c=25-4=21$, $\Delta = 25-21=4$, sehingga $t_1 = (5-2)/1 = 3$ dan $t_2 = 7$. Latihan: hitung $t$ terdekat jika $R=1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bentuk implisit CSG kompleks di luar bola.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk bounding sphere dan adegan uji cepat. Rujukan: Shirley (2020), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguji akar kedua ketika sinar dimulai di dalam bola transparan (kaca) sehingga refraksi gagal.</p>
  </details>
  <details>
  <summary><h3>B. Perpotongan Sinar dengan Bidang Datar dan Cakram</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik potong sinar terhadap bidang tak hingga serta membatasinya ke cakram atau persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kasus sinar sejajar bidang untuk menghindari pembagian dengan nol.</p>
  <h4>Poin bahasan</h4><p>Titik acuan bidang $\mathbf{p}_0$, normal satuan $\mathbf{n}$, penyebut $d = \mathbf{d} \cdot \mathbf{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$t = \frac{(\mathbf{p}_0 - \mathbf{o}) \cdot \mathbf{n}}{\mathbf{d} \cdot \mathbf{n}}$ (sah bila $|\mathbf{d}\cdot\mathbf{n}| > \epsilon$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa $|\mathbf{d}\cdot\mathbf{n}| > 10^{-6}$. Langkah 2: hitung $t$. Langkah 3: untuk cakram berjari-jari $R$, pastikan $\|\mathbf{p} - \mathbf{p}_0\|^2 \le R^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bidang $y=0$ ($\mathbf{p}_0=(0,0,0)$, $\mathbf{n}=(0,1,0)$) dengan $\mathbf{o}=(0,4,0)$ dan $\mathbf{d}=(0,-0,8,0,6)$, diperoleh $t = -4 / (-0,8) = 5,0$ dan titik hit $(0,0,3)$. Latihan: hitung $t$ jika $\mathbf{o}=(0,4,0)$ dan $\mathbf{d}=(1,0,0)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemotongan poligon konveks umum multi-sisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengujian lantai dan lampu area cakram. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tidak mengecek nilai absolut $|\mathbf{d}\cdot\mathbf{n}|$ sehingga sinar sejajar memicu nilai <code>Inf</code> atau <code>NaN</code>.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma Möller-Trumbore untuk Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perpotongan sinar-segitiga sekaligus koordinat barysentrik tanpa membentuk persamaan bidang eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji Möller-Trumbore yang hemat memori dan cepat pada jutaan segitiga.</p>
  <h4>Poin bahasan</h4><p>Simpul segitiga $\mathbf{v}_0, \mathbf{v}_1, \mathbf{v}_2$; tepi $\mathbf{e}_1 = \mathbf{v}_1 - \mathbf{v}_0$, $\mathbf{e}_2 = \mathbf{v}_2 - \mathbf{v}_0$; koordinat $(u, v)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{h} = \mathbf{d} \times \mathbf{e}_2$; $a = \mathbf{e}_1 \cdot \mathbf{h}$; $f = 1/a$; $\mathbf{s} = \mathbf{o} - \mathbf{v}_0$; $u = f(\mathbf{s}\cdot\mathbf{h})$; $\mathbf{q} = \mathbf{s} \times \mathbf{e}_1$; $v = f(\mathbf{d}\cdot\mathbf{q})$; $t = f(\mathbf{e}_2\cdot\mathbf{q})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak segera bila $|a| < \epsilon$, $u < 0$ atau $u > 1$, $v < 0$ atau $u + v > 1$, atau $t \notin [t_{\min}, t_{\max}]$. Jika lolos, kembalikan $(t, u, v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga $\mathbf{v}_0=(0,0,0), \mathbf{v}_1=(2,0,0), \mathbf{v}_2=(0,2,0)$ ditembak oleh $\mathbf{o}=(0,5,0,5,3)$, $\mathbf{d}=(0,0,-1)$: $\mathbf{e}_1=(2,0,0), \mathbf{e}_2=(0,2,0)$, $\mathbf{h}=(2,0,0)$, $a=4$, $f=0,25$, $\mathbf{s}=(0,5,0,5,3)$, $u=0,25$, $v=0,25$, $t=3,0$. Latihan: uji apakah titik asal $(1,5, 1,5, 3)$ mengenai segitiga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma watertight berbasis shear untuk tepi presisi mutlak.</p>
  <h4>Keterkaitan</h4><p>Output barysentrik $(1-u-v, u, v)$ dipakai menginterpolasi normal dan UV. Rujukan: Möller &amp; Trumbore (1997).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji <em>backface culling</em> saat memproses objek kaca tertutup sehingga membuang perpotongan sinar keluar.</p>
  </details>
  <details>
  <summary><h3>D. Perpotongan Sinar dengan AABB (Metode Slab)</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah sinar menembus kotak pembatas sejajar sumbu sebagai tulang punggung struktur akselerasi BVH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perkalian kebalikan arah sinar untuk mempercepat pengujian jutaan kotak.</p>
  <h4>Poin bahasan</h4><p>Titik minimum $\mathbf{b}_{\min}$, maksimum $\mathbf{b}_{\max}$, dan kebalikan arah $1/d_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{0k} = (b_{\min,k} - o_k)/d_k$, $t_{1k} = (b_{\max,k} - o_k)/d_k$; perbarui $t_{\text{enter}} = \max_k \min(t_{0k}, t_{1k})$ dan $t_{\text{exit}} = \min_k \max(t_{0k}, t_{1k})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinar memotong kotak bila $t_{\text{enter}} \le t_{\text{exit}}$ dan $t_{\text{exit}} \ge t_{\min}$ serta $t_{\text{enter}} \le t_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak $[1,3]^3$ dengan $\mathbf{o}=(0,2,2)$ dan $\mathbf{d}=(1,0,0)$: sumbu $x$ memberi $[1, 3]$; sumbu $y, z$ sejajar di dalam rentang $(-\infty, +\infty)$, sehingga $t_{\text{enter}} = 1 \le 3 = t_{\text{exit}}$ (HIT). Latihan: uji hasil untuk $\mathbf{o}=(0,4,2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembatasan robust IEEE-754 ULP di luar prinsip slab standar.</p>
  <h4>Keterkaitan</h4><p>Digunakan ratusan kali per sinar pada traversal BVH Bab 3. Rujukan: Williams et al. (2005).</p>
  <h4>Kesalahan umum</h4><p>Tidak menukar $t_{0k}$ dan $t_{1k}$ saat komponen arah sinar $d_k$ bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Penghindaran Self-Intersection dan Normal Menghadap Sinar</h3></summary>
  <p><strong>Catatan:</strong> Menjaga stabilitas numerik saat meluncurkan sinar pantulan atau bayangan dari titik perpotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengorientasikan normal selalu berlawanan arah sinar masuk untuk membedakan sisi depan dan belakang.</p>
  <h4>Poin bahasan</h4><p>Normal geometri $\mathbf{n}_g$, flag <code>front_face</code>, dan offset normal adaptif.</p>
  <h4>Definisi &amp; notasi</h4><p><code>front_face</code> $= (\mathbf{d} \cdot \mathbf{n}_g < 0)$; jika salah, balik $\mathbf{n} = -\mathbf{n}_g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memulai sinar sekunder, geser asal titik sedikit searah normal sisi keluar (<code>sign(d·n)</code>) atau gunakan $t_{\min} = 10^{-4}$ sesuai skala adegan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar masuk $\mathbf{d}=(0,-1,0)$ mengenai bidang dengan $\mathbf{n}_g=(0,1,0)$: $\mathbf{d}\cdot\mathbf{n}_g = -1 < 0$ (sisi depan). Jika sinar datang dari bawah $\mathbf{d}=(0,1,0)$, hasil $+1$ (sisi belakang), maka $\mathbf{n}$ dibalik ke $(0,-1,0)$. Latihan: tentukan nilai <code>front_face</code> untuk sinar refraksi keluar dari kaca.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan detail integer-offset ulp penuh untuk adegan skala planet.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keandalan pencahayaan langsung dan kaca Bab 4 &amp; Bab 7. Rujukan: Wächter &amp; Binder (2019).</p>
  <h4>Kesalahan umum</h4><p>Selalu menggeser titik asal ke arah $+\mathbf{n}$ saat sinar justru menembus ke sisi dalam kaca (refraksi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Struktur Akselerasi Spasial dan BVH</h2></summary>
<p><strong>Catatan:</strong> Bab ini memangkas kompleksitas pencarian perpotongan dari linier $O(N)$ menjadi logaritmik $O(\log N)$ memakai Bounding Volume Hierarchy.</p>
  <details>
  <summary><h3>A. Konsep Bounding Volume Hierarchy (BVH)</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi primitif adegan ke dalam pohon biner kotak pembatas bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan BVH mengungguli pengujian brute-force pada adegan jutaan segitiga.</p>
  <h4>Poin bahasan</h4><p>Node internal (kiri, kanan, AABB) dan node daun (daftar indeks primitif).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas traversal rata-rata $O(\log N)$ dibanding pengujian linier $O(N)$ per sinar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: uji sinar terhadap AABB akar. Langkah 2: jika hit dan node internal, kunjungi anak kiri dan kanan secara rekursif atau memakai stack. Langkah 3: jika daun, uji semua primitif di dalamnya dan perbarui $t_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan $1.000.000$ segitiga, brute-force butuh $1.000.000$ uji segitiga per sinar, sedangkan BVH biner seimbang ber-kedalaman $\log_2(10^6) \approx 20$ hanya mengecek sekitar $20$–$60$ node AABB dan beberapa segitiga daun. Latihan: hitung kedalaman ideal pohon BVH untuk $262.144$ primitif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur k-d tree atau octree secara mendalam selain pembanding singkat.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan uji AABB Slab Subbab 2.D. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penggabungan AABB anak saat membangun kotak induk sehingga beberapa segitiga hilang terpotong.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Median vs Tengah Ruang (Spatial Split)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan heuristik sederhana pembentukan BVH berbasis titik tengah primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih titik belah berdasarkan sumbu terpanjang kotak induk untuk mengurangi tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Sumbu rentang terbesar $\arg\max_k (b_{\max,k} - b_{\min,k})$, centroid primitif, dan jumlah primitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian tengah jumlah (median count): $N_{\text{kiri}} = N_{\text{kanan}} = \lfloor N/2 \rfloor$; pembagian tengah ruang: $x_{\text{split}} = (b_{\min,k} + b_{\max,k})/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sumbu terpanjang; urutkan atau partisi primitif menggunakan centroid; hentikan rekursi saat jumlah primitif $\le 4$ atau kedalaman maksimum tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila 8 segitiga terkumpul di $[0, 1]$ dan 1 segitiga raksasa membentang di $[1, 100]$, pembagian tengah ruang mengisolasi segitiga raksasa di satu sisi sementara 8 segitiga kecil masuk ke anak lainnya. Latihan: kapan pembagian median jumlah justru membuat kotak anak jauh tumpang tindih?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyalinan primitif (SBVH) yang melintasi bidang belah.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar menuju pembagian optimal SAH pada Subbab 3.C. Rujukan: Wald et al. (2007).</p>
  <h4>Kesalahan umum</h4><p>Memilih sumbu X secara tetap pada adegan vertikal seperti gedung pencakar langit sehingga pohon menjadi sangat tipis dan lambat.</p>
  </details>
  <details>
  <summary><h3>C. Surface Area Heuristic (SAH) dan Binned SAH</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan biaya ekspektasi traversal sinar memakai proporsi luas permukaan kotak pembatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fungsi biaya SAH untuk memilih bidang belah paling efisien.</p>
  <h4>Poin bahasan</h4><p>Luas permukaan kotak induk $S(P)$, anak kiri $S(L)$, kanan $S(R)$, biaya traversal $C_T$, dan biaya uji primitif $C_I$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Cost}(L, R) = C_T + \frac{S(L)}{S(P)} N_L C_I + \frac{S(R)}{S(P)} N_R C_I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 8–16 <em>bin</em> merata sepanjang sumbu terpanjang; hitung prefix/suffix luas dan jumlah primitif; pilih batas bin yang meminimalkan biaya; hentikan jika biaya split $\ge N C_I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $C_T=1$, $C_I=1$, $S(P)=100$, $N=10$ (tanpa split biaya $=10$). Split A memberi $S(L)=50, N_L=5, S(R)=50, N_R=5 \Rightarrow 1 + 0,5(5) + 0,5(5) = 6,0$. Split B memberi $S(L)=20, N_L=9, S(R)=80, N_R=1 \Rightarrow 1 + 0,2(9) + 0,8(1) = 3,6$. Maka Split B jauh lebih unggul. Latihan: hitung biaya bila $S(L)=80, N_L=8, S(R)=20, N_R=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma konstruksi SAH penuh $O(N \log N)$ berbasis sweep di GPU.</p>
  <h4>Keterkaitan</h4><p>Dipakai standar oleh Embree, Cycles, dan PBRT. Rujukan: MacDonald &amp; Booth (1990); Wald (2007).</p>
  <h4>Kesalahan umum</h4><p>Menganggap volume (bukan luas permukaan) sebagai peluang perpotongan sinar pada objek 3D.</p>
  </details>
  <details>
  <summary><h3>D. Tata Letak Linear BVH dan Traversal Berurut Jarak</h3></summary>
  <p><strong>Catatan:</strong> Memampatkan pointer pohon ke larik kontinu ramah-cache serta mengurutkan kunjungan anak berdasarkan jarak masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari rekursi fungsi dengan stack kecil statis dan mempercepat pemangkasan $t_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Indeks anak kanan dalam larik datar (LBVH/flat node 32 byte); jarak $t_{\text{enter,kiri}}$ dan $t_{\text{enter,kanan}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Anak kiri selalu berada tepat di <code>idx + 1</code>; node hanya menyimpan offset <code>second_child</code> atau jumlah primitif daun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat kedua anak terpotong, dorong anak yang <strong>lebih jauh</strong> ke stack terlebih dahulu, lalu proses anak yang <strong>lebih dekat</strong> agar $t_{\max}$ segera menyusut dan memotong kunjungan anak jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sinar memotong anak kiri di $t=2,0$ dan anak kanan di $t=8,0$, lalu menemukan segitiga daun kiri di $t=3,5$, maka saat anak kanan dikeluarkan dari stack, syarat $t_{\text{enter}} \le t_{\max}$ ($8,0 \le 3,5$) gagal sehingga seluruh subpohon kanan langsung dilewati. Latihan: berapa byte ukuran satu node datar jika AABB memakai 6 float (24 B) dan 2 int (8 B)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangunan BVH paralel berbasis kode Morton (HLBVH).</p>
  <h4>Keterkaitan</h4><p>Menutup pengoptimalan traversal CPU sebelum masuk ke akselerasi GPU RT Core. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan pointer 64-bit dan array segitiga penuh di dalam tiap node sehingga menghancurkan kinerja cache L1/L2.</p>
  </details>
  <details>
  <summary><h3>E. Instancing dan Dua Tingkat Struktur (TLAS/BLAS)</h3></summary>
  <p><strong>Catatan:</strong> Mendukung ribuan salinan objek identik dengan transformasi berbeda tanpa menggandakan geometri di memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mentransformasikan sinar ke ruang lokal objek menggunakan matriks invers untuk menelusuri BLAS.</p>
  <h4>Poin bahasan</h4><p>Top-Level Acceleration Structure (TLAS), Bottom-Level Acceleration Structure (BLAS), matriks transformasi $M$, dan inversnya $M^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinar ruang lokal: $\mathbf{o}_l = M^{-1}\mathbf{o}_w$, $\mathbf{d}_l = M^{-1}\mathbf{d}_w$ (tanpa dinormalisasi agar jarak $t$ tetap konsisten); normal balik: $\mathbf{n}_w = \mathrm{normalize}((M^{-1})^T \mathbf{n}_l)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: uji TLAS. Langkah 2: bawa sinar ke ruang lokal via $M^{-1}$. Langkah 3: uji BLAS. Langkah 4: kembalikan normal dengan transpos invers.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah meja diskalakan $(2, 1, 1)$ di dunia, titik hit $\mathbf{p}_l=(1,1,0)$ bertransformasi ke $(2,1,0)$, sementara normal lokal $(1,0,0)$ melalui $(M^{-1})^T = \mathrm{diag}(0,5, 1, 1)$ tetap menghadap $(1,0,0)$ setelah normalisasi. Latihan: hitung normal dunia untuk normal lokal $(0,707, 0,707, 0)$ pada skala $(2, 1, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas API panggilan spesifik DXR/Vulkan Ray Tracing (cakupan Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri instanced pada perender film seperti Cycles dan Octane. Rujukan: Akenine-Möller et al. (2018), Bab 26.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi arah sinar ruang lokal $\mathbf{d}_l$ saat objek berskala tidak seragam sehingga nilai jarak $t$ tidak lagi sebanding antar-objek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Whitted-Style Ray Tracing Rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan model ray tracing klasik Turner Whitted (1980) sebagai jembatan konseptual menuju path tracing penuh.</p>
  <details>
  <summary><h3>A. Arsitektur Whitted Ray Tracing dan Sinar Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Membedakan empat jenis sinar: primer, bayangan, pantulan cermin, dan pembiasan kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur rekursi kedalaman terbatas untuk menghitung warna piksel.</p>
  <h4>Poin bahasan</h4><p>Warna lokal (Phong/Blinn), konstanta pantul $k_r$, konstanta bias $k_t$, dan batas kedalaman <code>max_depth</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$L = L_{\text{lokal}} + k_r L_{\text{pantul}} + k_t L_{\text{bias}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat sinar primer mengenai objek: tembak sinar bayangan ke setiap lampu titik; jika material reflektif/transparan dan kedalaman $>0$, tembak sinar pantulan dan/atau refraksi secara rekursif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $L_{\text{lokal}}=(0,2,0,2,0,2)$, $k_r=0,5$, $L_{\text{pantul}}=(0,8,0,6,0,4)$, dan $k_t=0$, nilai akhir piksel adalah $(0,6,0,5,0,4)$. Latihan: hitung warna akhir jika ditambahkan $k_t=0,3$ dan $L_{\text{bias}}=(0,1,0,4,0,6)$ (anggap $k_r=0,5, L_{\text{lokal}}$ diskalakan sisa $0,2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencahayaan tidak langsung difus (color bleeding).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding historis sebelum Persamaan Rendering Kajiya Bab 6. Rujukan: Whitted (1980).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rekursi tanpa batas <code>max_depth</code> di antara dua cermin sejajar sehingga memicu stack overflow.</p>
  </details>
  <details>
  <summary><h3>B. Sinar Bayangan (Shadow Rays) dan Bayangan Keras</h3></summary>
  <p><strong>Catatan:</strong> Menguji visibilitas langsung antara titik permukaan dan sumber cahaya titik atau berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pengujian <em>any-hit</em> yang berhenti pada penghalang pertama untuk menghemat waktu.</p>
  <h4>Poin bahasan</h4><p>Vektor arah ke lampu $\mathbf{l}$, jarak lampu $d_L$, dan syarat jarak penghalang $t \in [\epsilon, d_L - \epsilon]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V(\mathbf{p}, \mathbf{l}) = 0$ jika ada objek memotong pada $t \in [\epsilon, d_L - \epsilon]$, dan $1$ jika bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung $\mathbf{l} = \mathbf{p}_L - \mathbf{p}$ dan $d_L = \|\mathbf{l}\|$. Langkah 2: normalisasi $\hat{\mathbf{l}}$. Langkah 3: hentikan traversal BVH begitu satu hit valid ditemukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu berada di $d_L = 10$. Bila sebuah dinding ditemukan di $t = 6,5$, visibilitas $V=0$ (bayangan). Bila penghalang ada di $t = 12,0$ (di belakang lampu), maka $V=1$ (terang). Latihan: sebutkan mengapa bayangan Whitted selalu bertepi tajam.</p>
  <h4>Batas Cakupan</h4><p>Bayangan lembut dari lampu area dibahas pada Bab 7 (Next Event Estimation).</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk paling sederhana dari uji visibilitas $V(x, x')$ pada Bab 6. Rujukan: Whitted (1980).</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi $t_{\max}$ ke jarak lampu $d_L$ sehingga dinding di belakang lampu ikut memblokir cahaya.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Pemantulan Sempurna (Specular Reflection)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arah pantulan cermin berdasarkan normal permukaan dan arah sinar datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus vektor pantulan yang cepat dan simetris terhadap normal.</p>
  <h4>Poin bahasan</h4><p>Arah sinar datang ternormalisasi $\mathbf{d}$, normal permukaan $\mathbf{n}$ yang menghadap keluar terhadap sinar.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{r} = \mathbf{d} - 2(\mathbf{d}\cdot\mathbf{n})\mathbf{n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $\mathbf{d}$ dan $\mathbf{n}$ telah ternormalisasi serta $\mathbf{d}\cdot\mathbf{n} < 0$ sebelum evaluasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathbf{d}=(0,6, -0,8, 0)$ dan $\mathbf{n}=(0,1,0)$, diperoleh $\mathbf{d}\cdot\mathbf{n} = -0,8$, sehingga $\mathbf{r} = (0,6, -0,8, 0) - 2(-0,8)(0,1,0) = (0,6, 0,8, 0)$. Latihan: hitung $\mathbf{r}$ bila $\mathbf{d}=(0, -1, 0)$ mengenai bidang miring dengan $\mathbf{n}=(0,7071, 0,7071, 0)$.</p>
  <h4>Batas Cakupan</h4><p>Pantulan kasar (microfacet GGX) dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali untuk material dielektrik dan logam sempurna. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai vektor arah menuju mata $\omega_o = -\mathbf{d}$ ke dalam rumus $\mathbf{d} - 2(\mathbf{d}\cdot\mathbf{n})\mathbf{n}$ tanpa membalik tanda.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Snell, Pembiasan, dan Total Internal Reflection</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan arah sinar refraksi saat berpindah medium optik berbeda indeks bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kondisi pemantulan internal sempurna (TIR) ketika sinar keluar dari medium rapat ke renggang.</p>
  <h4>Poin bahasan</h4><p>Rasio indeks bias $\eta = \eta_i / \eta_t$; kosinus sudut datang $\cos\theta_i = -\mathbf{d}\cdot\mathbf{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k = 1 - \eta^2 (1 - \cos^2\theta_i)$. Jika $k < 0$, terjadi TIR (pantulkan). Jika $k \ge 0$, arah bias: $\mathbf{t} = \eta\mathbf{d} + (\eta\cos\theta_i - \sqrt{k})\mathbf{n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan $\eta = 1/\text{IOR}$ saat masuk, atau $\eta = \text{IOR}$ saat keluar. Langkah 2: hitung $k$. Langkah 3: jika $k<0$ gunakan vektor pantul Subbab 4.C; jika tidak gunakan rumus bias.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar keluar dari kaca ($\text{IOR}=1,5 \Rightarrow \eta=1,5$) ke udara pada $\cos\theta_i = 0,6$ ($\sin\theta_i = 0,8$): $k = 1 - 1,5^2(0,64) = 1 - 1,44 = -0,44 < 0$, sehingga terjadi Total Internal Reflection. Latihan: hitung sudut kritis kaca ke udara ($\sin\theta_c = 1/1,5$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dispersi warna prisma multi-spektral secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Dipadukan dengan faktor Fresnel Schlick pada Subbab 4.E. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik rasio $\eta$ saat sinar keluar dari dalam kaca menuju udara sehingga gambar di balik bola kaca terdistorsi.</p>
  </details>
  <details>
  <summary><h3>E. Aproksimasi Fresnel Schlick untuk Kaca dan Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan peluang/proporsi cahaya yang dipantulkan vs dibiaskan berdasarkan sudut datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reflektansi Fresnel menggunakan rumus Schlick yang hemat ALU.</p>
  <h4>Poin bahasan</h4><p>Reflektansi normal $F_0 = \left(\frac{\eta_i - \eta_t}{\eta_i + \eta_t}\right)^2$; kosinus sudut datang $\cos\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F(\theta) = F_0 + (1 - F_0)(1 - \cos\theta)^5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kaca dengan $\text{IOR}=1,5$, hitung $F_0 = ((1-1,5)/(1+1,5))^2 = 0,04$. Pada path tracer, gunakan $F(\theta)$ sebagai peluang memilih pantulan vs pembiasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\cos\theta = 0,2$ dan $F_0 = 0,04$: $(1-0,2)^5 = 0,8^5 = 0,32768$, sehingga $F = 0,04 + 0,96(0,32768) \approx 0,3546$. Pada sudut tegak lurus ($\cos\theta=1$), $F=0,04$. Latihan: hitung $F_0$ untuk air ($\text{IOR}=1,333$).</p>
  <h4>Batas Cakupan</h4><p>Persamaan Fresnel dielektrik dan konduktor kompleks penuh dibahas ringkas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Whitted klasik menuju integrasi Monte Carlo Bab 5. Rujukan: Schlick (1994).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan penuh warna pantulan dan bias tanpa bobot Fresnel sehingga kaca melanggar konservasi energi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teori Probabilitas dan Integrasi Monte Carlo</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan statistik integral Monte Carlo, PDF, penurunan variansi, serta teknik sampling sekuens rendah-diskrepansi.</p>
  <details>
  <summary><h3>A. Variabel Acak, PDF, CDF, dan Nilai Ekspektasi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan aturan dasar distribusi probabilitas kontinu yang menjadi pondasi estimator path tracing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi syarat normalisasi PDF serta menurunkan fungsi invers CDF untuk sampling.</p>
  <h4>Poin bahasan</h4><p>Fungsi kepadatan peluang $p(x) \ge 0$, fungsi distribusi kumulatif $P(x) = \int_{-\infty}^{x} p(t)\,dt$, dan nilai ekspektasi $E[f]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\int_\Omega p(x)\,dx = 1$; $E[g(X)] = \int_\Omega g(x)\,p(x)\,dx$; $\mathrm{Var}(X) = E[X^2] - (E[X])^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan $\int p(x)\,dx = 1$. Langkah 2: integralkan $p(t)$ untuk memperoleh CDF $P(x)$. Langkah 3: balik $x = P^{-1}(\xi)$ untuk $\xi \sim U[0,1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p(x) = 2x$ pada $[0,1]$, cek $\int_0^1 2x\,dx = 1$. CDF-nya $P(x) = x^2$, sehingga inversnya $x = \sqrt{\xi}$. Untuk $\xi = 0,25$, sampel adalah $x = 0,5$. Latihan: turunkan invers CDF untuk $p(x) = 3x^2$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teorema limit pusat ukuran-teoretis penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar Bab 6, 7, dan 8. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi $p(x)$ yang tidak ter-normalisasi (integral $\ne 1$) sebagai pembagi estimator.</p>
  </details>
  <details>
  <summary><h3>B. Estimator Monte Carlo dan Laju Konvergensi $O(N^{-1/2})$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan estimator tak bias untuk mengaproksimasi integral berdimensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketakbiasan estimator serta memahami implikasi biaya kuadratik untuk memangkas derau.</p>
  <h4>Poin bahasan</h4><p>Integral $I = \int_\Omega f(x)\,dx$, sampel $X_i \sim p(x)$, dan ukuran sampel $N$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{I}_N = \frac{1}{N} \sum_{i=1}^N \frac{f(X_i)}{p(X_i)}$; simpangan baku galat $\sigma(\hat{I}_N) = \frac{\sigma_1}{\sqrt{N}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik $N$ sampel acak independen dari $p(x)$, evaluasi $f(X_i)/p(X_i)$ (bila $p(X_i)>0$), lalu rata-ratakan. Untuk menurunkan derau menjadi setengahnya, naikkan $N$ sebesar $4\times$.</p>
  <h4>Contoh &amp; latihan</h4><p>Estimasikan $I = \int_0^1 x^2\,dx = 1/3$ dengan sampling seragam ($p=1$) pada $X = \{0,2, 0,5, 0,8, 0,9\}$: $(0,04+0,25+0,64+0,81)/4 = 1,74/4 = 0,435$. Menaikkan sampel dari $16$ ke $64$ spp memangkas simpangan baku derau sebesar $2\times$. Latihan: berapa spp dibutuhkan untuk memangkas derau $4\times$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Quasi-Monte Carlo teracak secara mendalam selain Subbab 5.F.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung ke Persamaan Rendering pada Bab 6. Rujukan: Veach (1997), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $p(X_i)=0$ di wilayah di mana $f(X_i) \ne 0$ sehingga menghasilkan nilai <code>Inf</code> atau estimator bias.</p>
  </details>
  <details>
  <summary><h3>C. Metode Inversi CDF untuk Sampling Diskrit dan Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan transformasi invers pada pemilihan lampu acak diskrit serta sudut pantulan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel CDF diskrit dan mencari indeks sampel memakai binary search.</p>
  <h4>Poin bahasan</h4><p>Bobot diskrit tak ternormalisasi $w_i$, peluang $p_i = w_i / \sum w_j$, dan CDF kumulatif $P_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih indeks $k$ terkecil sedemikian sehingga $P_k \ge \xi$ untuk $\xi \sim U[0,1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: normalisasi bobot menjadi $p_i$. Langkah 2: susun array jumlah kumulatif $P_i$. Langkah 3: tarik $\xi \in [0,1)$ dan lakukan pencarian biner.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga lampu memiliki daya $(2, 3, 5)$ (total $10$), sehingga $p=(0,2, 0,3, 0,5)$ dan CDF $P=(0,2, 0,5, 1,0)$. Untuk $\xi=0,42$, lampu terpilih adalah lampu ke-2 ($0,2 < 0,42 \le 0,5$). Latihan: lampu mana terpilih jika $\xi=0,78$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alias method $O(1)$ secara penuh.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk pemilihan lampu berbasis daya pada Bab 7. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat ulang peluang diskrit $p_k$ saat membagi kontribusi cahaya sehingga estimator menjadi bias.</p>
  </details>
  <details>
  <summary><h3>D. Importance Sampling dan Pemilihan PDF Ideal</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan variansi estimator dengan mengkonsentrasikan sampel di daerah berenergi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa variansi mencapai nol bila PDF sebanding dengan nilai mutlak integrand.</p>
  <h4>Poin bahasan</h4><p>Integrand $f(x)$, PDF ideal $p^*(x) = |f(x)| / \int |f(t)|\,dt$, dan rasio $f(x)/p(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $p(x) = c f(x)$ untuk konstanta $c > 0$, maka $f(x)/p(x) = 1/c$ konstan sehingga $\mathrm{Var}(\hat{I}_N) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan bentuk $p(x)$ sedekat mungkin dengan komponen dominan integrand (misalnya $\cos\theta$ untuk permukaan difus atau distribusi GGX untuk logam mengilap).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan estimasi $\int_0^1 x^2\,dx = 1/3$: dengan $p(x)=1$ pada $x=0,5$, $f/p = 0,25$; dengan $p(x)=2x$, $f/p = 0,5x$ (variansi jauh lebih kecil); dengan $p(x)=3x^2$, $f/p = 1/3$ tepat (variansi $0$). Latihan: mengapa PDF yang terlalu kecil di ekor fungsi menimbulkan <em>fireflies</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas adaptive Markov Chain Monte Carlo.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip inti sampling BRDF Bab 8 dan NEE Bab 7. Rujukan: Veach (1997), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai PDF yang hanya cocok untuk puncak tajam specular sehingga sampel ekor menghasilkan bobot raksasa (<em>fireflies</em>).</p>
  </details>
  <details>
  <summary><h3>E. Stratified Sampling dan Jittering</h3></summary>
  <p><strong>Catatan:</strong> Membagi domain sampling menjadi sub-sel tak tumpang tindih agar sebaran sampel tidak menggumpal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi variansi terutama pada komponen frekuensi rendah dibandingkan random murni.</p>
  <h4>Poin bahasan</h4><p>Jumlah strata $M = K \times K$, koordinat sel $(i, j)$, dan offset acak lokal $(\xi_x, \xi_y) \in [0,1)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$x_{ij} = \frac{i + \xi_x}{K}$, $y_{ij} = \frac{j + \xi_y}{K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bagi piksel menjadi kisi $K \times K$. Langkah 2: tarik satu sampel acak di dalam setiap sub-sel. Langkah 3: rata-ratakan seluruh $K^2$ kontribusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $K=2$ ($4$ spp), sampel pertama di $[0, 0,5)^2$, kedua di $[0,5, 1) \times [0, 0,5)$, dst., sehingga mustahil keempat sampel jatuh berdekatan di satu sudut piksel. Latihan: berapa total sampel jika dimensi 2D distrata menjadi $4 \times 4$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah kutukan dimensi penuh pada strata ortogonal 10+ pantulan.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk anti-aliasing piksel dan cakram lensa Bab 1. Rujukan: Cook (1986).</p>
  <h4>Kesalahan umum</h4><p>Memakai pusat sel tetap $(i+0,5)/K$ tanpa jittering sehingga memunculkan pola aliasing kisi teratur.</p>
  </details>
  <details>
  <summary><h3>F. Sekuens Rendah-Diskrepansi (Halton dan Sobol)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Quasi-Monte Carlo (QMC) untuk mempercepat konvergensi secara visual di sampel rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai deret Halton berbasis bilangan prima (radix inverse) pada basis 2 dan 3.</p>
  <h4>Poin bahasan</h4><p>Basis prima $b$, digit basis-$b$ dari indeks $i$, dan fungsi $\Phi_b(i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Phi_b(i) = \sum_{k=0}^{m} d_k(i)\,b^{-(k+1)}$ dengan $i = \sum d_k(i)\,b^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah indeks sampel $i$ ke basis prima $b$, balik urutan digitnya setelah koma desimal. Gunakan basis berbeda ($2, 3, 5, 7, \dots$) per dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk basis $b=2$: $i=1=(1)_2 \Rightarrow 0,5$; $i=2=(10)_2 \Rightarrow 0,25$; $i=3=(11)_2 \Rightarrow 0,75$; $i=4=(100)_2 \Rightarrow 0,125$. Pada 4 sampel sudah tersebar sangat merata. Latihan: hitung nilai Halton basis $b=3$ untuk $i=1, 2, 3, 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi matriks pembangkit Sobol 32-bit secara aljabar penuh.</p>
  <h4>Keterkaitan</h4><p>Dipakai standar oleh Blender Cycles (Sobol/Burley) untuk konvergensi lebih cepat. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan basis yang sama atau pasangan indeks identik pada dimensi berbeda sehingga seluruh sampel menempel di garis diagonal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persamaan Rendering Kajiya dan Path Tracing</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan inti fisika transpor cahaya (Kajiya 1986) dan mengimplementasikan integrator path tracing tak bias.</p>
  <details>
  <summary><h3>A. Radiometri Inti: Radiansi, Irradiansi, dan Sudut Padat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan besaran fisis energi cahaya yang dipakai di seluruh persamaan perender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan konsistensi satuan radiometrik pada interaksi permukaan dan cahaya.</p>
  <h4>Poin bahasan</h4><p>Fluks $\Phi$ [W], irradiansi $E$ [W/m²], sudut padat $\omega$ [sr], dan radiansi $L$ [W/(m²·sr)].</p>
  <h4>Definisi &amp; notasi</h4><p>$E = \frac{d\Phi}{dA}$; $d\omega = \sin\theta\,d\theta\,d\phi$; $L(x, \omega) = \frac{d^2\Phi}{d\omega\,dA\cos\theta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat bahwa radiansi $L$ bersifat invarian sepanjang sinar di ruang hampa; kamera mengukur $L$ di sepanjang sinar primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bola satuan penuh memiliki sudut padat $4\pi \approx 12,566\text{ sr}$, sedangkan belahan bola (hemisphere) atas bernilai $2\pi \approx 6,283\text{ sr}$. Jika irradiansi pada lantai adalah $10\text{ W/m}^2$ dari permukaan Lambertian $\rho=0,5$, radiansi keluarnya $L = (\rho/\pi)E = 5/\pi \approx 1,592\text{ W/(m}^2\cdot\text{sr)}$. Latihan: hitung sudut padat kerucut setengah-sudut $60^\circ$ ($2\pi(1-\cos 60^\circ)$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fotometri persepsi lumen/candela secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi satuan baku pada Persamaan Rendering Subbab 6.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi albedo Lambertian dengan $\pi$ sehingga permukaan memancarkan energi $3,14\times$ lebih besar dari cahaya datang.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Rendering Kajiya (1986) Bentuk Hemisfer</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan emisi mandiri, BRDF, faktor kosinus, dan radiansi masuk menjadi satu persamaan integral rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran setiap suku dalam Persamaan Rendering.</p>
  <h4>Poin bahasan</h4><p>Radiansi keluar $L_o$, emisi $L_e$, BRDF $f_r$, radiansi masuk $L_i$, dan suku proyeksi $\cos\theta_i = |\mathbf{n}\cdot\omega_i|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_o(\mathbf{x}, \omega_o) = L_e(\mathbf{x}, \omega_o) + \int_{\Omega^+} f_r(\mathbf{x}, \omega_i, \omega_o)\,L_i(\mathbf{x}, \omega_i)\,(\mathbf{n}\cdot\omega_i)\,d\omega_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi emisi di titik hit; integralkan pantulan seluruh arah belahan atas menggunakan fungsi penelusuran sinar <code>ray_trace(x, wi)</code> sebagai aproksimasi $L_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk permukaan Lambertian seragam ($f_r = \rho/\pi$) di bawah langit konstan $L_i = 1,0$: $L_o = \frac{\rho}{\pi} \int_0^{2\pi}\int_0^{\pi/2} 1 \cdot \cos\theta\sin\theta\,d\theta\,d\phi = \frac{\rho}{\pi}(\pi) = \rho$. Jadi permukaan putih ($\rho=1$) tampak bernilai $1,0$ tepat. Latihan: hitung $L_o$ bila $\rho=0,4$ dan $L_i=2,5$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk ruang-lintasan (path integral) Veach dirujuk pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung algoritma path tracing Subbab 6.C–6.E. Rujukan: Kajiya (1986).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pembagi $1/\pi$ ganda di dalam BRDF dan di dalam estimator sampel sehingga hasil menjadi $3,14\times$ terlalu gelap.</p>
  </details>
  <details>
  <summary><h3>C. Sampling Belahan Bola: Seragam vs Cosine-Weighted</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan membandingkan dua metode dasar sampling arah pantulan difus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sampling berbobot kosinus menghilangkan faktor $\cos\theta$ pada estimator Lambertian.</p>
  <h4>Poin bahasan</h4><p>Dua angka acak $(\xi_1, \xi_2) \in [0,1)^2$; PDF seragam $p = 1/(2\pi)$; PDF kosinus $p = \cos\theta / \pi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Cosine-weighted: $r = \sqrt{\xi_1}$, $\phi = 2\pi\xi_2$, $(x, y, z) = (r\cos\phi, r\sin\phi, \sqrt{1 - \xi_1})$. Bobot throughput Lambertian: $\frac{(\rho/\pi)\cos\theta}{\cos\theta/\pi} = \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun basis ortonormal $(\mathbf{t}, \mathbf{b}, \mathbf{n})$ di titik hit; ubah vektor lokal $(x,y,z)$ ke ruang dunia via $x\mathbf{t} + y\mathbf{b} + z\mathbf{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\xi_1 = 0,25$ dan $\xi_2 = 0,0$: $r = 0,5$, $\phi = 0$, sehingga vektor lokal adalah $(0,5, 0,0, \sqrt{0,75}) \approx (0,5, 0,0, 0,866)$ dengan $\text{PDF} = 0,866/\pi \approx 0,2757\text{ sr}^{-1}$. Latihan: hitung vektor lokal untuk $\xi_1=0,64, \xi_2=0,25$.</p>
  <h4>Batas Cakupan</h4><p>Sampling arah khusus mikrofaset GGX dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Dipakai di loop utama path tracer Subbab 6.D. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tetap mengalikan kontribusi dengan $\cos\theta$ dan membagi $1/(2\pi)$ padahal arah sudah dibangkitkan dengan PDF kosinus.</p>
  </details>
  <details>
  <summary><h3>D. Loop Path Tracing Iteratif dan Throughput</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekursi Kajiya menjadi perulangan <code>for</code> iteratif dengan akumulator throughput untuk efisiensi memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri satu jalur cahaya per sampel tanpa risiko stack overflow pada GPU/CPU.</p>
  <h4>Poin bahasan</h4><p>Radiansi akumulasi $L$, pengali jalur (throughput) $\beta$ awal $(1,1,1)$, dan batas pantulan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Di setiap pantulan $k$: $L \leftarrow L + \beta \cdot L_e$; sampel arah $\omega_i$ dari BSDF; perbarui $\beta \leftarrow \beta \cdot \frac{f_r(\omega_i, \omega_o)\,|\mathbf{n}\cdot\omega_i|}{p(\omega_i)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: inisialisasi $L=0, \beta=1$. Langkah 2: loop hingga <code>max_bounces</code>. Langkah 3: jika meleset ke langit, $L \leftarrow L + \beta \cdot L_{\text{env}}$ lalu berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3 pantulan difus berturut-turut di permukaan abu-abu $\rho=0,5$ menuju langit $L_{\text{env}}=2,0$: setelah pantulan ke-3, $\beta = 0,5^3 = 0,125$, sehingga kontribusi langit adalah $0,125 \times 2,0 = 0,25$. Latihan: hitung kontribusi langit setelah 4 pantulan jika $\rho=0,8$ dan $L_{\text{env}}=1,0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan cahaya langsung NEE (ditambahkan pada Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Russian Roulette Subbab 6.E. Rujukan: Kajiya (1986); Shirley (2020), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghentikan loop saat $\beta = (0,0,0)$ sehingga membuang jutaan sinar mati sia-sia.</p>
  </details>
  <details>
  <summary><h3>E. Terminasi Jalur dengan Russian Roulette Tak Bias</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan jalur cahaya lemah secara probabilistik tanpa memotong kontribusi rata-rata (unbiased).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peluang lanjut jalur $q$ berdasarkan komponen terbesar throughput lalu membagi sisa jalur dengan $q$.</p>
  <h4>Poin bahasan</h4><p>Peluang bertahan $q = \min(0,95, \max(\beta_r, \beta_g, \beta_b))$ dan angka acak $\xi \in [0,1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\xi > q$, hentikan jalur. Jika $\xi \le q$, lanjutkan dengan throughput baru $\beta' = \beta / q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunggu beberapa pantulan awal (misalnya mulai pantulan ke-3) agar sinar penting tidak terputus terlalu dini, lalu terapkan Russian Roulette di setiap pantulan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\beta = (0,2, 0,1, 0,05)$, maka $q = 0,2$. Peluang berhenti adalah $80\%$. Jika bertahan ($\xi \le 0,2$), throughput dinaikkan menjadi $\beta' = (0,2/0,2, 0,1/0,2, 0,05/0,2) = (1,0, 0,5, 0,25)$, sehingga ekspektasi tetap $0,2(1,0, 0,5, 0,25) + 0,8(0) = \beta$. Latihan: mengapa $q$ dijepit maksimum $0,95$ (atau $<1$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode optimal Russian Roulette berbasis adjoint.</p>
  <h4>Keterkaitan</h4><p>Menjaga path tracer tetap tak bias tanpa batas pantulan buatan keras. Rujukan: Arvo &amp; Kirk (1990).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Russian Roulette terlalu dini di pantulan ke-1 pada permukaan gelap sehingga menimbulkan <em>fireflies</em> besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pencahayaan Langsung, Next Event Estimation, dan MIS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memangkas derau path tracer secara drastis dengan mengambil sampel lampu secara eksplisit (NEE) dan menggabungkan strategi secara optimal via MIS.</p>
  <details>
  <summary><h3>A. Sampling Langsung Sumber Cahaya Area (NEE)</h3></summary>
  <p><strong>Catatan:</strong> Menembakkan sinar bayangan langsung ke titik acak pada lampu area alih-alih berharap pantulan acak menabraknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah ukuran PDF dari satuan luas permukaan lampu ($dA$) ke sudut padat ($d\omega$).</p>
  <h4>Poin bahasan</h4><p>Titik di permukaan $\mathbf{x}$, titik di lampu $\mathbf{y}$, jarak $r = \|\mathbf{y}-\mathbf{x}\|$, normal lampu $\mathbf{n}_L$, dan luas lampu $A_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_\omega(\omega) = \frac{r^2}{A_L\,|\mathbf{n}_L \cdot (-\omega)|}$. Kontribusi: $L_{\text{dir}} = f_r\,L_e\,V(\mathbf{x},\mathbf{y})\,\frac{|\mathbf{n}\cdot\omega|\,|\mathbf{n}_L\cdot(-\omega)|}{r^2\,p_A(\mathbf{y})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: sampel titik $\mathbf{y}$ dengan $p_A = 1/A_L$. Langkah 2: uji visibilitas $V(\mathbf{x},\mathbf{y})$. Langkah 3: hitung suku geometri $G$ dan evaluasi kontribusi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu persegi $2\text{ m} \times 2\text{ m}$ ($A_L=4\text{ m}^2$) berada $4\text{ m}$ tepat di atas lantai ($\cos\theta=\cos\theta_L=1$). Maka $p_\omega = 4^2 / (4 \cdot 1) = 4,0\text{ sr}^{-1}$. Dengan $L_e=10$ dan $f_r=0,5/\pi$, $L_{\text{dir}} = (0,5/\pi)\cdot 10 \cdot 1 \cdot (1/4) \approx 0,398$. Latihan: hitung $p_\omega$ jika jarak lampu digandakan menjadi $8\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Sampling lampu segitiga/bola padat merujuk pada pustaka PBRT.</p>
  <h4>Keterkaitan</h4><p>Mencegah penghitungan ganda lewat strategi Subbab 7.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mematikan penambahan $L_e$ saat pantulan difus juga menabrak lampu sehingga ruangan menjadi $2\times$ terlalu terang.</p>
  </details>
  <details>
  <summary><h3>B. Multiple Importance Sampling (Veach &amp; Guibas 1995)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua strategi sampling (sampling BRDF dan sampling lampu) agar tangguh di semua kekasaran permukaan dan ukuran lampu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan balance heuristic dan power heuristic untuk menghitung bobot MIS tanpa bias.</p>
  <h4>Poin bahasan</h4><p>Dua PDF pada ruang yang sama: $p_A$ (lampu) dan $p_B$ (BSDF); parameter pangkat $\beta$ ($\beta=1$ balance, $\beta=2$ power).</p>
  <h4>Definisi &amp; notasi</h4><p>$w_A(x) = \frac{(n_A p_A)^\beta}{(n_A p_A)^\beta + (n_B p_B)^\beta}$; $w_A + w_B = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menghitung NEE, kalikan kontribusi dengan $w_{\text{light}}(p_{\text{light}}, p_{\text{bsdf}})$. Saat pantulan BSDF menabrak lampu, kalikan emisi $L_e$ dengan $w_{\text{bsdf}}(p_{\text{bsdf}}, p_{\text{light}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $n_A=n_B=1$, $p_A=4$, $p_B=1$: balance heuristic memberi $w_A = 4/5 = 0,80$ dan $w_B = 0,20$. Power heuristic ($\beta=2$) memberi $w_A = 16/17 \approx 0,941$ dan $w_B = 1/17 \approx 0,059$. Latihan: hitung $w_A, w_B$ power heuristic jika $p_A=p_B=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi bobot MIS adaptif Kondapaneni.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar mutlak seluruh path tracer produksi modern. Rujukan: Veach &amp; Guibas (1995).</p>
  <h4>Kesalahan umum</h4><p>Mencampur $p_A$ dalam satuan luas ($dA$) dengan $p_B$ dalam satuan sudut padat ($d\omega$) tanpa konversi Jacobian $r^2/\cos\theta_L$.</p>
  </details>
  <details>
  <summary><h3>C. Sampling Environment Map (HDRI) via CDF 2D</h3></summary>
  <p><strong>Catatan:</strong> Mengambil sampel arah pencahayaan langit beresolusi tinggi dengan bobot luminansi dan faktor $\sin\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun distribusi marginal $p(v)$ dan kondisional $p(u|v)$ dari peta equirectangular HDR.</p>
  <h4>Poin bahasan</h4><p>Luminansi piksel $Y(i, j)$, faktor proyeksi bola $\sin\theta_j$, dan Jacobian equirectangular $2\pi^2 \sin\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot piksel: $w(i, j) = Y(i, j)\,\sin\theta_j$; $p(\omega) = \frac{p(u, v)}{2\pi^2 \sin\theta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tarik $\xi_1$ untuk memilih baris $v$ dari CDF marginal. Langkah 2: tarik $\xi_2$ untuk memilih kolom $u$ dari CDF kondisional baris $v$. Langkah 3: konversi $(u,v)$ ke arah dunia $\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada piksel ekuator ($\theta=\pi/2, \sin\theta=1$) dan piksel dekat kutub ($\theta=0,1, \sin\theta\approx 0,1$) dengan luminansi sama, piksel ekuator diberi bobot $10\times$ lebih besar karena mencakup luas sudut padat lebih besar. Latihan: sebutkan mengapa baris kutub bisa menyebabkan <code>0/0</code> tanpa guard epsilon.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan peta IBL split-sum real-time telah dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Dipadukan dengan MIS terhadap sampling BSDF pada Subbab 7.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan luminansi piksel dengan $\sin\theta$ sehingga sampel terbuang menumpuk di sekitar kutub utara/selatan langit.</p>
  </details>
  <details>
  <summary><h3>D. Seleksi Banyak Lampu (Light BVH dan Resampling Dasar)</h3></summary>
  <p><strong>Catatan:</strong> Menangani adegan dengan ratusan hingga ribuan lampu tanpa menembakkan ribuan shadow ray per titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih satu lampu representatif per sampel secara proporsional terhadap daya atau jarak.</p>
  <h4>Poin bahasan</h4><p>Bobot pemilihan lampu $p_L(k)$, nilai kompensasi $1/p_L(k)$, dan hierarki kluster lampu.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator total untuk $M$ lampu: $\hat{L}_{\text{dir}} = \frac{L_{\text{dir}, k}}{p_L(k)}$ dengan lampu $k$ dipilih acak dari distribusi $p_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jumlah lampu sedang, bangun CDF berbasis daya emisi lampu. Untuk ribuan lampu, telusuri pohon Light BVH berbasis perkiraan kontribusi cone.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika terdapat 100 lampu identik ($p_L = 0,01$), kita cukup menembak 1 sinar bayangan ke 1 lampu acak lalu mengalikan hasilnya dengan $100\times$ agar tetap tak bias. Latihan: mengapa memilih berdasarkan daya saja tetap berderau di adegan gedung bertingkat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma ReSTIR DI/GI real-time secara menyeluruh (dirujuk pada literatur lanjutan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi blok pencahayaan langsung sebelum beralih ke BSDF Bab 8. Rujukan: Estevez &amp; Kulla (2018).</p>
  <h4>Kesalahan umum</h4><p>Memilih satu lampu acak tanpa membagi kontribusi dengan peluang pilihnya $p_L(k)$ sehingga adegan $100\times$ terlalu gelap.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Lampu Delta (Point/Directional) pada MIS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lampu titik dan sinar matahari ideal tidak bisa dikenai sampling BRDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pembagian nol dan menetapkan bobot MIS tetap $1,0$ pada lampu delta.</p>
  <h4>Poin bahasan</h4><p>Indikator lampu delta (<code>is_delta = true</code>), arah tunggal $\omega_L$, dan intensitas $I$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $p_{\text{bsdf}}(\omega_L) = 0$ secara kontinu untuk satu titik infinitesimal, maka bobot MIS NEE $= 1,0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lewati evaluasi pantulan emisi untuk lampu delta; hanya evaluasi saat langkah NEE dengan bobot $1,0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu titik ber-intensitas $I=100\text{ W/sr}$ pada jarak $r=5\text{ m}$ menghasilkan irradiansi $E = I/r^2 = 100/25 = 4\text{ W/m}^2$ tepat tanpa perlu sampling area maupun MIS. Latihan: hitung irradiansi jika jarak lampu diperdekat menjadi $2\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi otomatis lampu titik ke bola radius kecil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan aturan praktis seluruh jenis lampu produksi. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasukkan lampu titik ideal ke dalam rumus balance heuristic bersama PDF BRDF sehingga terjadi bias.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model BSDF Mikrofaset dan Sampling GGX</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan evaluasi dan importance sampling material PBR modern berbasis teori mikrofaset GGX/Trowbridge-Reitz.</p>
  <details>
  <summary><h3>A. Fungsi Distribusi Normal GGX dan Masking-Shadowing Smith</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan BRDF konduktor/dielektrik kasar secara konsisten untuk path tracing fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen distribusi normal $D$, masking-shadowing $G$, dan Fresnel $F$.</p>
  <h4>Poin bahasan</h4><p>Kekasaran linier $\alpha = \text{roughness}^2$, vektor setengah $\mathbf{h} = \mathrm{normalize}(\omega_o + \omega_i)$, serta $N\cdot H$, $N\cdot V$, $N\cdot L$.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{GGX}}(\mathbf{h}) = \frac{\alpha^2}{\pi \left((\mathbf{n}\cdot\mathbf{h})^2(\alpha^2 - 1) + 1\right)^2}$; $f_r = \frac{D\,G\,F}{4\,(\mathbf{n}\cdot\omega_o)\,(\mathbf{n}\cdot\omega_i)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk Smith terpisah $G = G_1(\omega_o)\,G_1(\omega_i)$ (atau height-correlated) agar hemat dan bebas singularitas pada sudut landai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk permukaan $\text{roughness}=0,5$ ($\alpha=0,25, \alpha^2=0,0625$) tepat di puncak pantulan ($\mathbf{n}\cdot\mathbf{h}=1$): $D_{\text{GGX}} = 0,0625 / (\pi \cdot 0,0625^2) = 1 / (0,0625\pi) \approx 5,093$. Latihan: hitung $D_{\text{GGX}}$ puncak bila $\text{roughness}=1,0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan split-sum IBL real-time (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sampling mikrofaset pada Subbab 8.B dan 8.C. Rujukan: Walter et al. (2007).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai <code>roughness</code> mentah langsung sebagai $\alpha$ sehingga permukaan terasa jauh lebih kasar dari standar Disney/Cycles.</p>
  </details>
  <details>
  <summary><h3>B. Importance Sampling Setengah-Vektor GGX Standar</h3></summary>
  <p><strong>Catatan:</strong> Membangkitkan arah pantulan acak mengikuti distribusi normal mikrofaset $D(\mathbf{h})\cos\theta_h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus sudut polar $\theta_h$ dan PDF sudut padat arah pantulan $\omega_i$.</p>
  <h4>Poin bahasan</h4><p>Dua angka acak $(\xi_1, \xi_2)$, sudut azimuth $\phi = 2\pi\xi_2$, dan Jacobian refleksi $4(\omega_o\cdot\mathbf{h})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\cos\theta_h = \sqrt{\frac{1 - \xi_1}{\xi_1(\alpha^2 - 1) + 1}}$; $p(\omega_i) = \frac{D(\mathbf{h})\,(\mathbf{n}\cdot\mathbf{h})}{4\,(\omega_o\cdot\mathbf{h})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: sampel $\mathbf{h}$ lokal. Langkah 2: ubah ke ruang dunia. Langkah 3: pantulkan $\omega_i = \mathrm{reflect}(-\omega_o, \mathbf{h})$. Langkah 4: tolak jika $\mathbf{n}\cdot\omega_i \le 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\alpha=0,5$ ($\alpha^2=0,25$) dan $\xi_1=0,5$: $\cos\theta_h = \sqrt{0,5 / (0,5(-0,75) + 1)} = \sqrt{0,5 / 0,625} = \sqrt{0,8} \approx 0,8944$. Latihan: hitung $\cos\theta_h$ untuk $\xi_1=0,0$ (puncak) dan $\xi_1=1,0$ (cakrawala).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi energi multi-pantulan secara penuh di luar prinsip.</p>
  <h4>Keterkaitan</h4><p>Disempurnakan oleh sampling VNDF pada Subbab 8.C. Rujukan: Walter et al. (2007).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi PDF dengan Jacobian refleksi $4(\omega_o\cdot\mathbf{h})$ sehingga logam tampak sangat terang tak wajar.</p>
  </details>
  <details>
  <summary><h3>C. Sampling Visible Normal Distribution Function (VNDF)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi tingkat penolakan sampel di sudut landai dengan hanya mensampel mikrofaset yang benar-benar terlihat oleh kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan metode Heitz (2018) atas sampling $D(\mathbf{h})$ biasa.</p>
  <h4>Poin bahasan</h4><p>Distribusi normal terlihat $D_{\omega_o}(\mathbf{h}) = \frac{G_1(\omega_o)\,\max(0, \omega_o\cdot\mathbf{h})\,D(\mathbf{h})}{\mathbf{n}\cdot\omega_o}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sampling VNDF, bobot akhir BSDF $\frac{f_r (\mathbf{n}\cdot\omega_i)}{p(\omega_i)}$ menyederhana menjadi $F \cdot G_2(\omega_o, \omega_i) / G_1(\omega_o)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: regangkan vektor pandang $\omega_o$ ke ruang bola satuan. Langkah 2: sampel cakram terproyeksi. Langkah 3: regangkan kembali ke elipsoid lalu pantulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sudut datang sangat landai ($\mathbf{n}\cdot\omega_o = 0,1$), sampling GGX biasa membuang lebih dari separuh sampel karena normal mikrofaset menghadap belakang kamera, sedangkan VNDF hampir selalu menghasilkan $\omega_o\cdot\mathbf{h} > 0$ dengan bobot halus $\le 1$. Latihan: sebutkan mengapa bobot $G_2/G_1$ mencegah munculnya <em>fireflies</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas varian VNDF bounded terbaru secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Dipakai luas di Blender Cycles, Unreal Path Tracer, dan PBRT v4. Rujukan: Heitz (2018).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus PDF GGX standar $D(\mathbf{h})\cos\theta_h/(4\omega_o\cdot\mathbf{h})$ untuk arah yang dibangkitkan oleh VNDF.</p>
  </details>
  <details>
  <summary><h3>D. Komponen Dielektrik Kasar (BTDF) dan Fresnel Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teori mikrofaset ke kaca buram (rough glass) serta logam berwarna dengan indeks bias kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Jacobian transmisi serta membedakan perilaku logam vs dielektrik.</p>
  <h4>Poin bahasan</h4><p>Indeks bias kompleks logam $\eta + ik$; Jacobian refraksi BTDF $\frac{\eta_t^2|\omega_i\cdot\mathbf{h}|}{(\eta_i(\omega_i\cdot\mathbf{h}) + \eta_t(\omega_o\cdot\mathbf{h}))^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk konduktor (emas, tembaga), semua energi masuk diserap tanpa difus ($k_d = 0$) dan $F_0$ berwarna. Untuk kaca kasar, gunakan peluang Fresnel untuk memilih cabang refleksi vs transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sampel normal mikrofaset $\mathbf{h}$ dengan VNDF, evaluasi $F(\omega_o\cdot\mathbf{h})$, lalu pilih pantul jika $\xi < F$ atau bias jika $\xi \ge F$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aluminium/emas, reflektansi normal $F_0$ di kanal merah jauh lebih tinggi daripada biru (mis. emas $F_0 \approx (1,0, 0,71, 0,29)$), membuat pantulan tampak keemasan hangat. Latihan: sebutkan perbedaan antara dielektrik ($\text{IOR}=1,5$) dan logam ketika sudut mendekati $90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lapisan tipis interferensi (thin-film iridescence).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pustaka BSDF untuk material kompleks Subbab 8.E. Rujukan: Walter et al. (2007); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor refleksi $4(\omega_o\cdot\mathbf{h})$ pada cabang transmisi kaca kasar sehingga terjadi kehilangan atau lonjakan energi.</p>
  </details>
  <details>
  <summary><h3>E. Layered BSDF: Clearcoat dan Principled BSDF</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa lobe (difus, specular logam, clearcoat, transmisi) ke dalam satu antarmuka shader produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur bobot pemilihan lobe secara probabilistik sambil mempertahankan konservasi energi.</p>
  <h4>Poin bahasan</h4><p>Lapisan pernis (clearcoat) $\text{IOR}=1,5$, lobe difus/metalik dasar, dan peluang pemilihan lobe $p_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelapisan atas-bawah: $L_{\text{total}} = L_{\text{coat}} + (1 - F_{\text{coat}}(\omega_o))(1 - F_{\text{coat}}(\omega_i))\,L_{\text{base}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi bobot perkiraan tiap lobe menjadi $p_k$; tarik $\xi$ untuk memilih satu lobe untuk ditembakkan, lalu evaluasi seluruh lobe pada arah terpilih untuk PDF campuran (one-sample model).</p>
  <h4>Contoh &amp; latihan</h4><p>Cat mobil memakai lapisan pernis halus ($\text{roughness}=0,05$) di atas logam kasar ($\text{roughness}=0,4$). Memakai PDF campuran $p_{\text{mix}} = p_{\text{coat}} p_c + p_{\text{base}} p_b$ menghilangkan derau drastis saat kedua lobe tumpang tindih. Latihan: hitung total bobot bila dua lobe bernilai $p_c=0,3, p_b=0,7$ dengan $p_{\text{coat}}=0,8, p_{\text{base}}=0,2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi acak multi-lapisan penuh (Jakob et al. 2014).</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi permukaan padat menuju medium partisipasi Bab 9. Rujukan: Burley (2012).</p>
  <h4>Kesalahan umum</h4><p>Mencampur warna difus dan pantulan secara linier tanpa meredam energi difus sebesar $(1-F)(1-\text{metallic})$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Volume Rendering, Media Berpartisipasi, dan SSS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan rendering ke asap, kabut, awan, dan subsurface scattering kulit atau lilin.</p>
  <details>
  <summary><h3>A. Hukum Beer-Lambert dan Transmitansi Medium</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pelemahan sinar cahaya saat melewati medium homogen penyerap dan penghambur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan transmitansi eksponensial dari koefisien absorpsi dan scattering.</p>
  <h4>Poin bahasan</h4><p>Koefisien absorpsi $\sigma_a$, hamburan $\sigma_s$, ekstinsi $\sigma_t = \sigma_a + \sigma_s$ [m⁻¹], dan jarak $d$ [m].</p>
  <h4>Definisi &amp; notasi</h4><p>$T(d) = \exp(-\sigma_t d)$; albedo hamburan tunggal $\alpha_s = \sigma_s / \sigma_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk medium homogen, evaluasi langsung $\exp(-\sigma_t d)$ pada setiap segmen sinar di antara dua perpotongan permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kabut dengan $\sigma_t = 0,2\text{ m}^{-1}$, cahaya menempuh jarak $d = 5\text{ m}$ melemah menjadi $T(5) = e^{-1,0} \approx 0,3679$ ($36,8\%$ tersisa). Latihan: hitung $T(d)$ untuk $d = 10\text{ m}$ pada $\sigma_t = 0,2\text{ m}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Medium heterogen memakai delta tracking pada Subbab 9.D.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar simulasi jarak bebas acak pada Subbab 9.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai satuan $\sigma_t$ untuk skala sentimeter pada adegan bermeter sehingga kabut menjadi pekat hitam.</p>
  </details>
  <details>
  <summary><h3>B. Free-Flight Distance Sampling pada Medium Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menarik jarak acak tempat sinar bertumbukan dengan partikel kabut sebelum mencapai permukaan padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan invers CDF eksponensial untuk mensampel jarak interaksi volume.</p>
  <h4>Poin bahasan</h4><p>Angka acak $\xi \in (0, 1)$, jarak ke permukaan terdekat $t_{\max}$, dan jarak bebas $t_v$.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_v = -\frac{\ln(1 - \xi)}{\sigma_t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $t_v$ dengan $t_{\max}$: jika $t_v < t_{\max}$, terjadi hamburan volume di $\mathbf{p} = \mathbf{o} + t_v\mathbf{d}$; jika tidak, lanjutkan ke permukaan padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\sigma_t = 0,5\text{ m}^{-1}$ dan $\xi = 0,5$, diperoleh $t_v = -\ln(0,5)/0,5 = 0,6931 / 0,5 \approx 1,386\text{ m}$. Jika dinding ada di $t_{\max}=4\text{ m}$, maka terjadi hamburan di tengah ruangan. Latihan: hitung $t_v$ jika $\xi = 0,75$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas equiprobable/spectral hero wavelength tracking untuk medium berwarna ekstrem.</p>
  <h4>Keterkaitan</h4><p>Dipadukan dengan fungsi fase Henyey-Greenstein pada Subbab 9.C. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\xi = 1,0$ langsung ke $\ln(1 - \xi)$ sehingga menghasilkan nilai <code>-Inf</code>.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Fase Henyey-Greenstein (Anisotropi Kabut)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan distribusi sudut arah hamburan partikel di udara, asap, atau awan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran parameter asimetri $g \in (-1, 1)$ untuk hamburan depan vs belakang.</p>
  <h4>Poin bahasan</h4><p>Parameter asimetri $g$ ($g=0$ isotropik, $g>0$ maju seperti kabut/awan, $g<0$ mundur); sudut $\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{HG}}(\cos\theta) = \frac{1 - g^2}{4\pi(1 + g^2 - 2g\cos\theta)^{3/2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $g \ne 0$, tarik $\xi_1$ lalu hitung $\cos\theta = \frac{1}{2g}\left(1 + g^2 - \left(\frac{1-g^2}{1 - g + 2g\xi_1}\right)^2\right)$ dan $\phi = 2\pi\xi_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kabut isotropik ($g=0$), $p_{\text{HG}} = 1/(4\pi) \approx 0,0796\text{ sr}^{-1}$ sama ke segala arah. Untuk awan depan kuat ($g=0,8$) pada $\cos\theta=1$, $p_{\text{HG}} = 0,36 / (4\pi \cdot 0,2^3) = 0,36 / (0,10053) \approx 3,581\text{ sr}^{-1}$ (puncak sinar <em>god rays</em>). Latihan: sebutkan mengapa $g=1$ menyebabkan pembagian nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva fase Mie penuh untuk tetesan air hujan.</p>
  <h4>Keterkaitan</h4><p>Digunakan oleh volume path tracer di Cycles dan Octane. Rujukan: Henyey &amp; Greenstein (1941).</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi arah hamburan ke belahan bola atas alih-alih bola penuh $4\pi$.</p>
  </details>
  <details>
  <summary><h3>D. Delta Tracking (Woodcock) untuk Medium Heterogen</h3></summary>
  <p><strong>Catatan:</strong> Menangani kepadatan awan/asap yang berubah terhadap posisi $(x, y, z)$ menggunakan grid VDB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan partikel fiktif (null collision) sehingga total ekstinsi menjadi konstan sebesar batas maksimum $\sigma_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Koefisien ekstinsi lokal $\sigma_t(\mathbf{p})$, batas atas mayoran $\sigma_{\max} \ge \sigma_t(\mathbf{p})$, dan jarak langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah diusulkan: $t \leftarrow t - \ln(1-\xi)/\sigma_{\max}$. Peluang tumbukan nyata: $P_{\text{real}} = \sigma_t(\mathbf{p})/\sigma_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: maju sejauh langkah acak. Langkah 2: evaluasi kepadatan lokal $\sigma_t(\mathbf{p})$. Langkah 3: terima sebagai interaksi nyata bila $\xi_2 < P_{\text{real}}$, atau anggap null collision dan lanjut berjalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batas mayoran $\sigma_{\max}=2,0$ dan kepadatan lokal di titik uji adalah $\sigma_t=0,5$, peluang tumbukan nyata hanya $25\%$; dalam $75\%$ kasus sinar terus melaju tanpa mengubah throughput. Latihan: sebutkan dampak performa jika $\sigma_{\max}$ disetel $100\times$ lebih tinggi dari kepadatan asli.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ratio tracking atau decomposition tracking lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data OpenVDB dengan renderer film Bab 17. Rujukan: Woodcock et al. (1965).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $\sigma_{\max}$ lebih kecil daripada puncak kepadatan lokal sehingga probabilitas melampaui $1$ dan hasil menjadi bias.</p>
  </details>
  <details>
  <summary><h3>E. Subsurface Scattering (Random Walk SSS)</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan cahaya yang masuk ke bawah permukaan kulit, lilin, atau marmer lalu keluar di titik berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pendekatan difusi BSSRDF klasik terhadap Random Walk path tracing di dalam mesh.</p>
  <h4>Poin bahasan</h4><p>Jarak bebas rata-rata (mean free path) $l = 1/\sigma_t$, albedo hamburan tunggal, dan batas pantulan internal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_t = 1/l$ per kanal RGB (mis. kulit manusia: merah paling jauh menembus sehingga $l_R > l_G > l_B$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat sinar masuk ke objek SSS, lakukan random walk volume di dalam batas mesh dengan jarak bebas dan fungsi fase hingga sinar menembus kembali keluar permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kulit memiliki $l = (1,0, 0,35, 0,20)\text{ cm}$, kanal merah menembus hampir $3\times$ lebih jauh daripada hijau dan $5\times$ lebih jauh daripada biru, memunculkan rona merah hangat di telinga saat terkena lampu belakang. Latihan: hitung $\sigma_t$ untuk masing-masing kanal RGB tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aproksimasi screen-space SSS real-time.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kapabilitas material organik Blender Cycles/Arnold. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap BSSRDF difusi akurat pada geometri tipis seperti kelopak bunga atau cuping telinga tanpa random walk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Denoising untuk Path Tracing (Spatial &amp; Temporal)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah cara memangkas derau Monte Carlo pada sampel rendah memakai filter tepi-sadar (edge-stopping) serta denoiser pembelajaran mesin seperti OIDN dan OptiX.</p>
  <details>
  <summary><h3>A. Karakteristik Derau Monte Carlo vs Fireflies</h3></summary>
  <p><strong>Catatan:</strong> Membedakan derau frekuensi tinggi variansi merata dari piksel ekstrem berenergi sangat tinggi (fireflies).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab lonjakan satu piksel putih terang yang merusak rata-rata filter spasial.</p>
  <h4>Poin bahasan</h4><p>Rasio $f/p$ ekstrem, clamping radiansi tidak langsung (indirect clamp), dan filter median lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Clamping lunak: $L' = \min(L, L_{\max})$ (dengan kompensasi energi atau batas cukup tinggi seperti $L_{\max}=10$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kanal langsung dan tidak langsung; terapkan <em>indirect clamping</em> hanya pada pantulan $\ge 2$ untuk menekan <em>fireflies</em> tanpa meredam lampu utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu piksel memiliki nilai $1000$ di antara $99$ piksel tetangga bernilai $1,0$, rata-ratanya melonjak menjadi $10,99$ (noda terang). Dengan clamp $L_{\max}=10$, rata-ratanya menjadi $1,09$ jauh lebih bersih. Latihan: sebutkan mengapa <em>clamping</em> membuat estimator secara teknis sedikit bias.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter spektral wavelet penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pra-pemrosesan wajib sebelum denoiser Subbab 10.B–10.E. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyetel clamp terlalu rendah (mis. $1,0$) pada adegan HDR sehingga pantulan kaca dan logam tampak kusam datar.</p>
  </details>
  <details>
  <summary><h3>B. Cross-Bilateral Filter Berpandu AOV (Albedo &amp; Normal)</h3></summary>
  <p><strong>Catatan:</strong> Mengaburkan derau warna sambil menjaga ketajaman tepi objek dengan memandu bobot memakai buffer geometri bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus bobot bilateral gabungan antara jarak ruang, warna, normal, dan kedalaman.</p>
  <h4>Poin bahasan</h4><p>Buffer fitur pemandu (AOV): Albedo difus $\mathbf{a}$, normal dunia $\mathbf{n}$, kedalaman $z$, serta parameter lebar $\sigma_s, \sigma_c, \sigma_n, \sigma_z$.</p>
  <h4>Definisi &amp; notasi</h4><p>$w(p, q) = \exp\left(-\frac{\|p-q\|^2}{2\sigma_s^2}\right) \exp\left(-\frac{\|c_p - c_q\|^2}{2\sigma_c^2}\right) \exp\left(-\frac{\|\mathbf{n}_p - \mathbf{n}_q\|^2}{2\sigma_n^2}\right) \exp\left(-\frac{|z_p - z_q|^2}{2\sigma_z^2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tiap piksel $p$, rata-ratakan tetangga $q$ dalam jendela $(2r+1)\times(2r+1)$ memakai bobot $w(p,q)$ lalu bagi dengan $\sum_q w(p,q)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila dua piksel berdekatan ($p,q$) berada di sudut kubus sehingga normal berbeda tegak lurus ($\|\mathbf{n}_p - \mathbf{n}_q\|^2 = 2$) dengan $\sigma_n = 0,2$, maka bobot normalnya $\exp(-2/0,08) = e^{-25} \approx 1,4\times 10^{-11}$, menjaga tepi kubus tetap sangat tajam. Latihan: hitung bobot spasial untuk jarak $\|p-q\|=2$ dan $\sigma_s=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan saraf konvolusi (lihat Subbab 10.E).</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep inti bagi filter À-Trous SVGF pada Subbab 10.C. Rujukan: Dammertz et al. (2010).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan blur Gaussian biasa tanpa panduan normal/kedalaman sehingga bayangan dan tepi objek melebur kabur.</p>
  </details>
  <details>
  <summary><h3>C. Filter À-Trous Wavelet dan Reprojeksi Temporal (SVGF)</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat radius blur besar secara bertahap dengan spasi kernel berlipat dua (1, 2, 4, 8, 16) sekaligus memanfaatkan frame sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jangkauan efektif multi-pass À-Trous dibanding konvolusi langsung $65\times 65$.</p>
  <h4>Poin bahasan</h4><p>Kernel $5\times 5$ bertingkat, vektor gerak layar (motion vectors), dan bobot akumulasi temporal $\alpha$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_t = (1 - \alpha)\,C_{t-1}(\mathbf{p} - \mathbf{v}) + \alpha\,C_{\text{raw},t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: reproyeksikan frame lama via vektor gerak; tolak riwayat jika normal/kedalaman berubah drastis (disocclusion). Langkah 2: estimasi variansi lokal. Langkah 3: jalankan 5 pass À-Trous dengan langkah $2^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima pass kernel $5\times 5$ À-Trous ($5\times 5\times 5 = 125$ bacaan/piksel) mencapai jangkauan radius efektif $\pm 32$ piksel (setara $65\times 65 = 4225$ bacaan langsung), atau sekitar $33,8\times$ lebih hemat. Latihan: berapa total bacaan untuk 4 pass À-Trous $5\times 5$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi compute shader HLSL/GLSL secara rinci (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Standar industri denoiser real-time DXR dan game modern. Rujukan: Schied et al. (2017).</p>
  <h4>Kesalahan umum</h4><p>Tidak memvalidasi kedalaman/normal saat reproyeksi temporal sehingga meninggalkan jejak bayangan kabur (<em>ghosting</em>) di belakang objek bergerak.</p>
  </details>
  <details>
  <summary><h3>D. Adaptive Sampling Berbasis Estimasi Variansi Piksel</h3></summary>
  <p><strong>Catatan:</strong> Menghemat waktu render dengan menghentikan penambahan sampel pada piksel polos yang sudah bersih dan memfokuskannya ke area berderau tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan galat relatif antara dua buffer (genap/ganjil atau total vs kuadrat) sebagai kriteria berhenti.</p>
  <h4>Poin bahasan</h4><p>Rata-rata piksel $\mu$, variansi sampel $\sigma^2$, galat baku $e = \sigma / \sqrt{N}$, dan ambang derau $\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria konvergensi relatif: $\frac{\sigma}{\mu\sqrt{N}} < \tau$ (dengan guard penyebut kecil untuk area gelap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap blok (mis. kelipatan 16 spp); bekukan piksel yang memenuhi ambang $\tau$ dan alihkan anggaran sampel ke tepi bayangan lembut atau kaustik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah adegan interior dengan ambang $\tau = 0,01$ sering selesai pada $64$ spp di dinding polos terang namun memakai $1024$ spp di sudut gelap di belakang lemari, memangkas total waktu render hingga $3\times$–$5\times$ tanpa penurunan mutu visual. Latihan: berapa kali lipat sampel diperlukan untuk menurunkan $e$ dari $0,04$ ke $0,01$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma adaptive sampling berbasis gradien ruang-citra.</p>
  <h4>Keterkaitan</h4><p>Terpasang bawaan pada Blender Cycles dan OctaneRender. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menguji ambang $\tau$ sebelum jumlah sampel minimum (mis. $\ge 16$ spp) sehingga piksel kebetulan seragam gelap berhenti terlalu dini.</p>
  </details>
  <details>
  <summary><h3>E. Denoiser Pembelajaran Mesin (OIDN &amp; OptiX)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jaringan saraf U-Net yang dilatih pada pasangan citra render berderau dan referensi ribuan spp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan saluran input albedo/normal bersih (non-berderau) untuk hasil terbaik tanpa artefak tekstur kabur.</p>
  <h4>Poin bahasan</h4><p>Input tensor: warna HDR berderau, albedo, normal ruang kamera; output: warna HDR bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Pra-demodulasi albedo: $\hat{L} = \text{alb} \cdot \mathrm{UNet}(L_{\text{noisy}} / \max(\text{alb}, \epsilon), \text{alb}, \mathbf{n})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga agar AOV albedo dan normal dihasilkan pada jalur sinar pertama bebas derau atau dirata-ratakan lintas spp; simpan output HDR sebelum tone mapping.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Open Image Denoise (OIDN) atau NVIDIA OptiX Denoiser, adegan arsitektur $32$–$64$ spp sering tampil setara secara visual dengan $1024+$ spp mentah dalam waktu kurang dari 1 detik pada GPU modern. Latihan: mengapa denoiser AI sebaiknya selalu menerima citra linier HDR <em>sebelum</em> tone mapping?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur pelatihan ulang U-Net PyTorch dari nol.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada pipeline produksi film dan arsitektur Bab 17. Rujukan: Chaitanya et al. (2017).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gambar yang sudah di-tone-map sRGB ke dalam denoiser HDR sehingga sorotan terang kehilangan detail dan tampak buram berkabut.</p>
  </details>
  <details>
  <summary><h3>F. Validasi Kualitas Denoiser: Bias, Detail Halus, dan RMSE</h3></summary>
  <p><strong>Catatan:</strong> Mengukur mutu denoiser secara objektif terhadap citra referensi (ground truth) tanpa tertipu tampilan yang sekadar mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung metrik MSE, RMSE, dan SSIM serta mendeteksi hilangnya detail mikro atau efek cat minyak.</p>
  <h4>Poin bahasan</h4><p>Citra referensi $R$, citra uji $I$, dan jumlah piksel $M$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MSE} = \frac{1}{M}\sum (I_k - R_k)^2$; $\text{RMSE} = \sqrt{\text{MSE}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tidak hanya pada gambar penuh tetapi juga crop 200% di area rambut, tulisan kecil, pantulan logam bertekstur, dan sudut kontak bayangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika galat piksel pada 4 sampel uji adalah $(0,1, -0,1, 0,2, 0,0)$, maka $\text{MSE} = (0,01+0,01+0,04+0)/4 = 0,015$ dan $\text{RMSE} = \sqrt{0,015} \approx 0,1225$. Latihan: hitung RMSE bila semua galat bernilai $\pm 0,05$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik persepsi penuh seperti FLIP secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum masuk ke topik lanjutan cahaya &amp; kaustik Bab 11–12. Rujukan: Andersson et al. (2020).</p>
  <h4>Kesalahan umum</h4><p>Menilai denoiser hanya dari kehalusan dinding polos tanpa memeriksa apakah tekstur kayu halus ikut terhapus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Spectral Rendering dan Efek Optik Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batasan model warna RGB tristimulus dan pengantar path tracing berbasis panjang gelombang untuk kaca, prisma, dan warna akurat.</p>
  <details>
  <summary><h3>A. Keterbatasan RGB vs Path Tracing Spektral</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perkalian warna RGB tidak selalu akurat secara fisik dibanding integrasi panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep metamerisme, distribusi daya spektral (SPD), dan ruang warna CIE XYZ.</p>
  <h4>Poin bahasan</h4><p>Panjang gelombang tampak $\lambda \in [380, 780]\text{ nm}$, fungsi pencocokan warna $\bar{x}(\lambda), \bar{y}(\lambda), \bar{z}(\lambda)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$X = \int_{380}^{780} L(\lambda)\,\bar{x}(\lambda)\,d\lambda$ (serupa untuk $Y, Z$), lalu ubah ke RGB linier via matriks $3\times 3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model spektral ketika merender lampu natrium sempit, kaca prisma, fluoresensi, atau standar pencahayaan arsitektur akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah spektrum cahaya kuning monokromatik ($580\text{ nm}$) dan campuran lampu merah+hijau tampak identik bagi mata manusia (metamer), tetapi ketika menyinari kain biru-hijau, hasil pantulan spektralnya berbeda drastis. Latihan: sebutkan mengapa 3 kanal RGB tidak mampu menyimpan puncak spektrum sempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi tabel reflektan spektral penuh Jakub/Hanika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar sampling Hero Wavelength pada Subbab 11.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan warna sRGB perangkat layar langsung dengan energi spektral fisik absolut.</p>
  </details>
  <details>
  <summary><h3>B. Hero Wavelength Spectral Sampling (HWSS)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lonjakan derau kromatik pada ray tracing spektral dengan melacak 4 panjang gelombang terstratifikasi secara bersamaan per jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak seragam antar 4 panjang gelombang pendamping dari satu hero wavelength.</p>
  <h4>Poin bahasan</h4><p>Rentang spektrum $\Lambda = 400\text{ nm}$ (380–780 nm), hero $\lambda_0$, dan tiga panjang gelombang pendamping $\lambda_1, \lambda_2, \lambda_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_j = \lambda_{\min} + \big((\lambda_0 - \lambda_{\min} + j\,\Lambda/4) \bmod \Lambda\big)$ untuk $j=0,1,2,3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hero $\lambda_0$ untuk menentukan arah pembiasan dispersif kaca; evaluasi absorpsi dan refleksi keempat panjang gelombang secara paralel di sepanjang jalur yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\lambda_{\min}=380\text{ nm}, \Lambda=400\text{ nm}$, dan hero $\lambda_0=420\text{ nm}$, maka keempat sampel adalah $(420, 520, 620, 720)\text{ nm}$ yang merata melintasi biru, hijau, oranye, dan merah. Latihan: tentukan keempat sampel jika $\lambda_0=650\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi MIS khusus antar-panjang gelombang untuk dispersi ekstrem.</p>
  <h4>Keterkaitan</h4><p>Digunakan oleh renderer spektral modern termasuk PBRT v4 dan Octane. Rujukan: Wilkie et al. (2014).</p>
  <h4>Kesalahan umum</h4><p>Melacak hanya 1 panjang gelombang acak per sinar sehingga gambar berderau warna pelangi (chromatic noise) sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Dispersi Kaca (Persamaan Cauchy dan Angka Abbe)</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan pemisahan warna pelangi saat cahaya melewati prisma atau berlian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung variasi indeks bias $\eta(\lambda)$ terhadap panjang gelombang cahaya.</p>
  <h4>Poin bahasan</h4><p>Koefisien Cauchy $A, B$ dan angka Abbe $V_d$ (makin kecil $V_d$, makin kuat dispersi).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta(\lambda) = A + \frac{B}{\lambda^2}$ (dengan $\lambda$ dalam mikrometer $\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\eta(\lambda_0)$ memakai hero wavelength saat menerapkan hukum Snell Subbab 4.D pada batas kaca dispersif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kaca flint dengan $A=1,60$ dan $B=0,012$: pada merah ($\lambda=0,65\mu\text{m}$), $\eta \approx 1,628$; pada biru ($\lambda=0,45\mu\text{m}$), $\eta \approx 1,659$. Selisih $0,031$ inilah yang memisahkan sinar merah dan biru di prisma. Latihan: hitung $\eta$ untuk hijau ($\lambda=0,55\mu\text{m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek polarisasi gelombang atau birefringensi kristal.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung sampling Hero Wavelength Subbab 11.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $\lambda$ dalam nanometer (mis. 550) ke koefisien Cauchy yang dikalibrasi dalam mikrometer (0,55).</p>
  </details>
  <details>
  <summary><h3>D. Kaustik dan Mengapa Path Tracer Biasa Gagal Menangkapnya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kesulitan jalur SDS (Specular-Diffuse-Specular) pada lampu kecil di balik kaca atau permukaan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterbatasan NEE biasa saat sumber cahaya terhalang bola kaca dielektrik.</p>
  <h4>Poin bahasan</h4><p>Notasi lintasan Heckbert (<code>L</code> lampu, <code>D</code> difus, <code>S</code> specular, <code>E</code> mata).</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur kaustik: <code>LSDE</code> (lampu $\to$ kaca $\to$ meja $\to$ mata).</p>
  <h4>Rumus &amp; prosedur</h4><p>Path tracer searah dari kamera harus secara kebetulan memantul dari meja ke sudut kaca sempit yang lalu tepat mengenai lampu kecil—peluangnya mendekati nol pada lampu titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam adegan gelas air di bawah matahari terik, path tracing standar $1024$ spp tetap menampilkan bintik putih jarang (fireflies) di area bayangan gelas alih-alih pola terang melengkung yang halus. Latihan: mengapa strategi Photon Mapping atau BDPT jauh lebih efektif untuk pola <code>LSDE</code>?</p>
  <h4>Batas Cakupan</h4><p>Algoritma Photon Mapping dan BDPT dirinci di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Memotivasi metode transpor cahaya dua arah pada Bab 12. Rujukan: Veach (1997), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas <code>max_bounces</code> ke 64 berharap kaustik muncul lebih bersih tanpa mengganti strategi integrator.</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan Bias Kaustik Praktis: Filter Glossy dan Caustic Clamp</h3></summary>
  <p><strong>Catatan:</strong> Meninjau trik industri pada Cycles dan Octane untuk meredam bintik kaustik ekstrem dalam tenggat produksi film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel parameter <code>filter_glossy</code> untuk memperlebar kekasaran efektif pantulan setelah interaksi difus.</p>
  <h4>Poin bahasan</h4><p>Kekasaran efektif $\alpha'$, parameter blur kaustik, dan toggle mematikan kaustik reflektif/refraktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jalur setelah pantulan difus: $\alpha' = \sqrt{\alpha^2 + k_{\text{blur}}^2}$ (membatasi puncak tajam PDF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan <em>filter glossy</em> kecil (mis. $0,2$–$1,0$) pada render produksi untuk menukar sedikit ketajaman kaustik dengan gambar bersih jauh lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam render interior dapur di Blender Cycles, menyetel <code>filter_glossy = 0,5</code> sering menghilangkan ratusan titik api dari sendok logam di atas meja kayu hanya pada $128$ spp. Latihan: sebutkan kerugian fisik jika <code>filter_glossy</code> disetel terlalu besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Manifold Next Event Estimation (MNEE) penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan praktik industri Bab 17 dengan teori kaustik. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mematikan seluruh pantulan kaca tanpa mengganti bayangan kaca (<em>transparent shadows</em>) sehingga dasar gelas menjadi bayangan hitam pekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transpor Cahaya Dua Arah dan Photon Mapping</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan formulasi integral lintasan Veach dan algoritma dua arah (BDPT, Photon Mapping) untuk adegan pencahayaan ekstrem.</p>
  <details>
  <summary><h3>A. Formulasi Integral Lintasan (Path Integral) Veach</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua jenis algoritma transpor cahaya ke dalam satu domain himpunan seluruh jalur dari lampu ke kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bobot throughput lintasan $f(\bar{x})$ menggunakan suku geometri simetris $G$.</p>
  <h4>Poin bahasan</h4><p>Lintasan $\bar{x} = (x_0, x_1, \dots, x_k)$, fungsi pengukuran $W_e$, emisi $L_e$, dan suku geometri $G(x_i, x_{i+1})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$G(x, y) = V(x, y)\,\frac{|\cos\theta_x|\,|\cos\theta_y|}{\|x - y\|^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pandang setiap strategi (path tracing, light tracing, BDPT) sebagai cara berbeda membangkitkan simpul-simpul jalur $\bar{x}$ dan menggabungkannya dengan bobot MIS.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua titik permukaan terpisah jarak $d=2\text{ m}$, saling terlihat ($V=1$), menghadap langsung ($\cos\theta_x=\cos\theta_y=1$) memiliki $G = 1 / 4 = 0,25\text{ m}^{-2}$. Jika jarak digandakan ke $4\text{ m}$, $G$ turun $4\times$ ke $0,0625\text{ m}^{-2}$. Latihan: hitung $G$ bila $\cos\theta_x=0,5$, $\cos\theta_y=1,0$, dan $d=2\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian operator integral Fredholm penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa pemersatu BDPT, VCM, dan Metropolis Light Transport. Rujukan: Veach (1997), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampur bobot kerapatan sudut padat tanpa mengubah ke kerapatan luas permukaan saat menggabungkan sub-lintasan BDPT.</p>
  </details>
  <details>
  <summary><h3>B. Light Tracing dan Bidirectional Path Tracing (BDPT)</h3></summary>
  <p><strong>Catatan:</strong> Menembakkan sub-lintasan baik dari kamera maupun dari lampu secara bersamaan lalu menyambungkan setiap pasangan simpulnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi $(s, t)$ sebagai jumlah simpul dari lampu ($s$) dan dari kamera ($t$).</p>
  <h4>Poin bahasan</h4><p>Sub-lintasan lampu $y_0, \dots, y_{s-1}$; sub-lintasan kamera $z_0, \dots, z_{t-1}$; bobot MIS antar $(s, t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisikan $k$ sebagai jumlah segmen (edge) lintasan sehingga total simpul memenuhi $s + t = k + 1$, dengan $k + 2$ kombinasi strategi $(s, t)$ untuk $s \in \{0, \dots, k+1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun sub-lintasan cahaya dan kamera; hubungkan setiap pasangan $(y_{s-1}, z_{t-1})$ yang tidak bersifat delta dengan sinar bayangan; bobotkan dengan MIS power heuristic.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lintasan 1 pantulan tidak langsung (kamera $\to p_1 \to p_2 \to$ lampu, yaitu $k = 3$ segmen dan $s+t = 4$ simpul), tersedia $k+2 = 5$ strategi: $(0,4), (1,3), (2,2), (3,1)$ dan $(4,0)$. Strategi $(1,3)$ setara dengan NEE standar, sedangkan $(3,1)$ sangat efektif saat lampu berada di balik kaca. Latihan: berapa banyak strategi BDPT untuk lintasan dengan 2 pantulan ($s+t=5$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi efisiensi GPU waveform untuk BDPT.</p>
  <h4>Keterkaitan</h4><p>Merupakan integrator referensi utama pada PBRT v4. Rujukan: Lafortune &amp; Willems (1993); Veach &amp; Guibas (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan dua simpul permukaan yang masing-masing bertipe specular delta sempurna sehingga kontribusinya selalu nol.</p>
  </details>
  <details>
  <summary><h3>C. Photon Mapping Dua Tahap (Jensen 1996)</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan paket energi (foton) dari lampu ke dalam struktur spasial k-d tree sebelum diestimasi di tahap render kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi kerapatan foton di sekitar titik hit memakai $K$ foton terdekat.</p>
  <h4>Poin bahasan</h4><p>Peta foton global &amp; kaustik, daya tiap foton $\Phi_p$, dan radius bola/cakram pencari $r$ mencakup $K$ foton.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{L}_r(\mathbf{x}, \omega_o) \approx \frac{1}{\pi r^2} \sum_{p=1}^{K} f_r(\mathbf{x}, \omega_p, \omega_o)\,\Phi_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap 1: tembakkan jutaan foton dari lampu, simpan titik tumbukan difus ke k-d tree. Tahap 2: saat kamera mengenai permukaan difus, cari $K$ foton terdekat dan bagi jumlah daya terboboti BRDF dengan luas cakram $\pi r^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $K=100$ foton masing-masing berdaya $\Phi_p = 0,02\text{ W}$ terkumpul di cakram radius $r=0,1\text{ m}$ (luas $\pi \cdot 0,01 \approx 0,03142\text{ m}^2$) pada permukaan difus $f_r = 0,5/\pi$, maka $\hat{L}_r = \frac{1}{0,03142}\cdot 100 \cdot (0,5/\pi) \cdot 0,02 \approx 10,13\text{ W/(m}^2\cdot\text{sr)}$. Latihan: apa yang terjadi bila $r$ diperkecil sambil menambah jutaan foton?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap Progressive Photon Mapping (PPM) berbasis teori kepadatan.</p>
  <h4>Keterkaitan</h4><p>Sangat ampuh merender kaustik dasar kolam dan lensa kaca. Rujukan: Jensen (1996).</p>
  <h4>Kesalahan umum</h4><p>Mengestimasi radiansi langsung dari cakram foton di sudut ruangan sehingga menghasilkan efek cahaya merembes melalui dinding (<em>light leaking</em>).</p>
  </details>
  <details>
  <summary><h3>D. Stochastic Progressive Photon Mapping (SPPM)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan batas memori peta foton besar dan membuat estimasi konsisten (konvergen ke nilai benar saat iterasi $\to \infty$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui radius pencarian $R$ pada setiap putaran iterasi memakai faktor $\alpha \approx 2/3$.</p>
  <h4>Poin bahasan</h4><p>Parameter $\alpha \in (0, 1)$, jumlah foton terkumpul $N_i$, dan jumlah foton baru $M_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{i+1} = N_i + \alpha M_i$; $R_{i+1} = R_i \sqrt{\frac{N_i + \alpha M_i}{N_i + M_i}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tiap pass: lacak ulang sinar kamera untuk menandai titik pengamatan, tembakkan satu batch foton baru, perbarui radius menyusut dan akumulator fluks.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada awal iterasi dengan $N_0=100$, $M_0=100$, $\alpha=2/3$, dan $R_0=0,10$: diperoleh $N_1 = 166,67$ dan $R_1 = 0,10 \sqrt{166,67 / 200} \approx 0,0913\text{ m}$. Seiring iterasi, radius menyusut ke nol sehingga bias hilang. Latihan: sebutkan keunggulan SPPM dibanding menyimpan 100 juta foton sekaligus di RAM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyatuan penuh VCM (Vertex Connection and Merging).</p>
  <h4>Keterkaitan</h4><p>Melengkapi blok integrator lanjut untuk skenario kaustik ekstrem. Rujukan: Hachisuka &amp; Jensen (2009).</p>
  <h4>Kesalahan umum</h4><p>Memilih $\alpha = 1,0$ sehingga radius tidak pernah menyusut dan gambar tetap kabur permanen.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Metropolis Light Transport (MLT)</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi ruang lintasan cahaya menggunakan rantai Markov (MCMC) untuk menembus celah pintu sempit atau adegan sangat sulit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami gagasan mutasi lintasan lokal serta rasio penerimaan Metropolis-Hastings.</p>
  <h4>Poin bahasan</h4><p>Lintasan aktif $x$, usulan mutasi $x'$, fungsi kontribusi skalar $I(x)$, dan peluang terima $a(x \to x')$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a(x \to x') = \min\left(1, \frac{I(x')\,T(x' \to x)}{I(x)\,T(x \to x')}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat sebuah jalur berhasil menembus celah pintu gelap menuju lampu, MLT memutasi sedikit sudut jalurnya untuk menggali ribuan jalur terang di sekitarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mutasi simetris ($T(x\to x')=T(x'\to x)$) menemukan lintasan dengan kontribusi $I(x')=0,8$ dari lintasan lama $I(x)=0,4$, rasio $2,0 \Rightarrow$ peluang terima $100\%$. Jika $I(x')=0,1$, peluang terima adalah $25\%$. Latihan: sebutkan kelemahan utama MLT untuk animasi film.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Primary Sample Space MLT secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Menutup keluarga metode transpor lanjut Bab 12. Rujukan: Veach &amp; Guibas (1997).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan MLT untuk adegan terbuka sederhana di mana path tracing + NEE standar justru jauh lebih cepat dan bebas korelasi derau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arsitektur Performa Tinggi: CPU SIMD dan Wavefront GPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengeksekusi jutaan sinar per detik secara efisien pada arsitektur CPU modern maupun GPU paralel.</p>
  <details>
  <summary><h3>A. Arsitektur Ray Tracing Berbasis Tile (Megakernel vs Wavefront)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan model satu kernel besar rekursif melawan antrean sinar terpisah berbasis tahap (Wavefront Path Tracing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan divergensi warp/SIMD pada GPU ketika sinar mengalami pantulan berbeda.</p>
  <h4>Poin bahasan</h4><p>Antrean sinar (ray queues) per tahap: <code>RayGen</code>, <code>Intersect</code>, <code>ShadeDiffuse</code>, <code>ShadeSpecular</code>, <code>Shadow</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi warp GPU turun tajam bila hanya 2 dari 32 thread aktif dalam satu warp akibat percabangan material berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan eksekusi menjadi kernel-kernel kompak yang membaca/menulis buffer terstruktur (SoA) dan mengelompokkan material sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GPU berlebar warp 32 thread, jika megakernel memaksa 30 thread menganggur sementara 2 thread mengevaluasi kaca kompleks, utilisasi turun menjadi $6,25\%$. Wavefront memadatkan kembali antrean sehingga hampir seluruh 32 lane aktif bekerja. Latihan: sebutkan trade-off utama Wavefront terkait trafik memori VRAM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode HLSL/GLSL/CUDA secara baris-demi-baris (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan arsitektur inti PBRT v4 GPU dan Cycles X. Rujukan: Laine, Karras, &amp; Aila (2013).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rekursi dalam di dalam shader GPU tanpa mengetahui batas ukuran stack per thread.</p>
  </details>
  <details>
  <summary><h3>B. Parallelisasi CPU Multi-Core dan Paket SIMD</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan ray tracer CPU memakai pembagian ubin layar (tile-based threading) dan instruksi vektor AVX2/SSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran ubin untuk menyeimbangkan beban kerja inti CPU serta menjaga lokalitas cache.</p>
  <h4>Poin bahasan</h4><p>Ukuran ubin (mis. $16\times 16$ atau $32\times 32$ piksel), lebar SIMD (4/8/16 sinar), dan pola tata letak SoA.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada BVH lebar (BVH4/BVH8), satu instruksi SIMD menguji 4 atau 8 kotak pembatas AABB anak secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan antrean kerja dinamis (work-stealing) agar inti CPU yang selesai mengerjakan ubin langit cepat mengambil ubin kaca yang berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layar $1920\times 1080$ dengan ubin $32\times 32$, terdapat $60 \times 34 = 2040$ tugas ubin independen—sangat ideal dibagi merata ke CPU 16–32 thread tanpa penguncian mutex berat. Latihan: mengapa tata letak SoA (<code>ox[], oy[], oz[]</code>) lebih ramah SIMD dibanding AoS (<code>Ray[N]</code>)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintaksis intrinsics AVX-512 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Merupakan dasar kinerja Intel Embree pada Blender Cycles CPU. Rujukan: Wald et al. (2014).</p>
  <h4>Kesalahan umum</h4><p>Memakai pembagian statis baris layar per thread sehingga satu thread terjebak lama di ubin tengah objek kaca sementara inti lain selesai menganggur.</p>
  </details>
  <details>
  <summary><h3>C. Koherensi Sinar, Memory Layout, dan BVH Lebar (QBVH)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana koherensi sinar primer vs pantulan difus memengaruhi kinerja cache memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penurunan drastis koherensi setelah pantulan difus pertama.</p>
  <h4>Poin bahasan</h4><p>Koherensi arah sinar, cache line 64 byte, serta faktor percabangan pohon BVH2 vs BVH4/BVH8.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengubah pohon biner menjadi BVH8 memangkas kedalaman pohon sebesar $\log_2(8) = 3\times$ (mis. kedalaman 24 menjadi 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinar sekunder acak yang tidak koheren, andalkan pengujian satu-sinar terhadap banyak anak AABB (single-ray vs BVH4/8) alih-alih paket sinar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar primer memiliki koherensi sangat tinggi karena piksel bertetangga menuju bagian layar berdekatan. Setelah pantulan difus acak $2\pi\text{ sr}$, 32 sinar dalam satu warp tersebar ke seluruh penjuru adegan. Latihan: sebutkan mengapa <em>BVH widening</em> menguntungkan bahkan untuk sinar yang tersebar acak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hardware fixed-function ray tracing unit transistor-level.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dengan praktik GPU modern Subbab 13.D. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksa pengujian paket sinar $4\times 4$ untuk pantulan difus acak sehingga sebagian besar kotak uji di paket terbuang kosong.</p>
  </details>
  <details>
  <summary><h3>D. Akselerasi Perangkat Keras: RT Cores dan Pipeline DXR/OptiX</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tugas yang didelegasikan ke unit silikon khusus RT Core pada GPU modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran Shader Binding Table (SBT), TLAS/BLAS, dan pembagian kerja ALU vs RT Core.</p>
  <h4>Poin bahasan</h4><p>Unit uji perpotongan kotak-segitiga perangkat keras, <em>hit groups</em>, <em>miss shaders</em>, dan <em>any-hit/closest-hit</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>RT Core mempercepat langkah traversal BVH dan perpotongan sinar-segitiga hingga $5\times$–$10\times$ dibanding emulasi shader murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari memanggil <em>any-hit shader</em> berat pada segitiga transparan massal kecuali benar-benar diperlukan (mis. dedaunan), karena hal itu menghentikan sementara perangkat keras RT Core.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan arsitektur besar, pemindahan traversal BVH ke RT Core (mis. di Blender Cycles OptiX atau Octane) membebaskan inti CUDA/ALU untuk fokus mengevaluasi BSDF dan denoising AI. Latihan: sebutkan perbedaan antara <em>closest-hit</em> dan <em>any-hit</em> pada uji sinar bayangan.</p>
  <h4>Batas Cakupan</h4><p>Sintaksis kode shader DXR/Vulkan/HLSL lengkap berada di cakupan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke perbandingan mesin produksi Bab 17. Rujukan: Akenine-Möller et al. (2018), Bab 26.</p>
  <h4>Kesalahan umum</h4><p>Memakai terlalu banyak geometri <em>alpha-tested</em> di dalam BLAS tanpa tanda opaque sehingga membekukan akselerasi perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Memori Adegan Besar (Out-of-Core &amp; Texture Cache)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar adegan produksi film ratusan gigabita tetap dapat dirender pada GPU ber-VRAM terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan teknik streaming tekstur ber-ubin (UDIM/MIP) dan instancing agresif.</p>
  <h4>Poin bahasan</h4><p>Ubin tekstur (tile cache, mis. $64\times 64$ px), kebijakan eviksi LRU, serta transfer PCIe.</p>
  <h4>Definisi &amp; notasi</h4><p>Total memori geometri instanced $\approx M_{\text{unik}} + N_{\text{inst}} \cdot 64\text{ B}$ (hanya matriks transformasi $4\times 4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mipmap otomatis dan ray differentials (Subbab 1.E) untuk memuat hanya level resolusi ubin tekstur yang benar-benar dibutuhkan sinar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah hutan berisi $50.000$ pohon identik ($100.000$ segitiga/pohon) akan memakan ratusan gigabita jika digandakan mentah, tetapi dengan TLAS/BLAS instancing hanya memerlukan 1 mesh BLAS + $50.000 \times 64\text{ B} = 3.200.000\text{ B} = 3,2\text{ MB}$ ($\approx 3,05\text{ MiB}$) matriks transformasi. Latihan: hitung penghematan bila setiap pohon aslinya berukuran $5\text{ MiB}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian format kompresi tekstur BCn telah dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjaga efisiensi memori pada mesin produksi Bab 17. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mematikan kompresi atau mipmapping saat mengekspor adegan arsitektur besar sehingga VRAM langsung penuh (<em>out-of-memory</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Filter Rekonstruksi Piksel, Warna, dan Post-Processing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan sampel sinar sub-piksel menjadi gambar akhir HDR yang bersih dan siap ditampilkan pada layar.</p>
  <details>
  <summary><h3>A. Filter Rekonstruksi Piksel (Box, Tent, Gaussian, Mitchell)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sampel kontinu $(x, y)$ di sekitar piksel menjadi bobot nilai warna akhir piksel diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih filter rekonstruksi untuk menyeimbangkan ketajaman tepi terhadap pencegahan aliasing dan ringing.</p>
  <h4>Poin bahasan</h4><p>Bobot filter $k(dx, dy)$, radius dukungan $r$, dan akumulator terboboti $\sum w_i c_i / \sum w_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter kotak (box): $k(d)=1$ untuk $|d|\le 0,5$. Filter tent: $k(d)=\max(0, 1-|d|/r)$. Gaussian: $k(d)=\max(0, e^{-\alpha d^2} - e^{-\alpha r^2})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sampel, tambahkan $k(\Delta x)k(\Delta y)L_i$ ke warna piksel tetangga dalam jendela radius $r$ dan jumlahkan bobot ke penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada filter tent dengan radius $r=1,0$, sebuah sampel di posisi $\Delta x=0,25, \Delta y=0,5$ memberi bobot $(1-0,25)(1-0,5) = 0,375$. Bila dipakai $4$ sampel dengan jumlah bobot $2,0$, bagi total warna terboboti dengan $2,0$. Latihan: mengapa bobot sampel wajib dinormalisasi ulang di akhir render?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter bikubik upscaling tekstur layar (Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menentukan ketajaman akhir keluaran path tracer. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter penajaman berlobus negatif (Lanczos) pada sampel berderau tanpa clamp sehingga muncul cincin hitam negatif di tepi lampu terang.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Warna Linier HDR dan Output OpenEXR</h3></summary>
  <p><strong>Catatan:</strong> Menjaga seluruh proses perhitungan cahaya di dalam ruang warna linier mengambang tanpa memotong nilai di atas $1,0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format file output yang tepat untuk compositing produksi film maupun arsitektur.</p>
  <h4>Poin bahasan</h4><p>Format <code>EXR</code> 16-bit half-float (<code>RGBA16F</code>) atau 32-bit float (<code>RGBA32F</code>) multi-layer.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang dinamis half-float mencapai $\approx 65.504$ dengan presisi tinggi untuk nilai mendekati nol maupun sangat terang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan master render sebagai OpenEXR linier HDR multi-pass; lakukan color grading dan konversi sRGB hanya di tahap akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Cahaya matahari langsung sering bernilai $L = 100$–$1000$ relatif terhadap kertas putih ($L \approx 1$). Bila disimpan sebagai PNG 8-bit, seluruh nilai $>1,0$ langsung terpotong menjadi $255$ permanen. Latihan: berapa byte ukuran satu citra $1920\times 1080$ <code>RGBA16F</code> tanpa kompresi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kompresi entropi internal OpenEXR ZIP/DWAA.</p>
  <h4>Keterkaitan</h4><p>Mendukung workflow AOV compositing Subbab 14.D. Rujukan: Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan gamma sRGB 2,2 sebelum menyimpan file OpenEXR linier sehingga hasil compositing menjadi pucat terlalu terang.</p>
  </details>
  <details>
  <summary><h3>C. Tone Mapping: Reinhard, Filmic, dan AgX/ACES</h3></summary>
  <p><strong>Catatan:</strong> Memampatkan rentang dinamis tinggi HDR ke layar LDR $[0, 1]$ tanpa membuat sorotan terang terlihat patah atau pudar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku saturasi dan bahu sorotan (highlight roll-off) antar operator tone mapping.</p>
  <h4>Poin bahasan</h4><p>Luminansi input $L$, operator Reinhard $L/(1+L)$, serta transformasi tampilan AgX (Blender) dan ACES.</p>
  <h4>Definisi &amp; notasi</h4><p>Reinhard sederhana: $L_d = \frac{L}{1 + L}$. Reinhard diperpanjang: $L_d = \frac{L(1 + L/L_{\text{white}}^2)}{1 + L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan AgX atau ACES sebagai default produksi karena keduanya memudarkan saturasi warna ekstrem secara alami menuju putih saat energi melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Reinhard sederhana pada $L = 0,5$, $L_d = 0,5/1,5 \approx 0,333$; pada $L=4,0$, $L_d = 4/5 = 0,80$; pada $L=99$, $L_d = 99/100 = 0,99$. Latihan: hitung $L_d$ bila $L=9,0$ pada Reinhard sederhana dan pada versi diperpanjang dengan $L_{\text{white}}=3,0$.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan kurva OCIO penuh sudah disinggung pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat pratinjau Cycles, Octane, dan Unreal. Rujukan: Reinhard et al. (2002).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kurva Reinhard terpisah per kanal RGB pada lampu neon terang sehingga warna merah pekat berubah menjadi oranye-kuning tajam tak alami.</p>
  </details>
  <details>
  <summary><h3>D. Render Passes / AOV (Arbitrary Output Variables)</h3></summary>
  <p><strong>Catatan:</strong> Memecah hasil render akhir menjadi lapisan independen agar seniman dapat menyesuaikan warna tanpa merender ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ulang kontribusi pencahayaan difus, specular, transmisi, dan emisi dari AOV linier.</p>
  <h4>Poin bahasan</h4><p>AOV warna (<code>Diffuse Direct/Indirect</code>, <code>Glossy Direct/Indirect</code>, <code>Transmission</code>, <code>Emission</code>) serta AOV data (<code>Depth</code>, <code>Normal</code>, <code>Cryptomatte</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{final}} = (D_{\text{dir}} + D_{\text{ind}}) \cdot \text{alb}_D + (G_{\text{dir}} + G_{\text{ind}}) \cdot \text{alb}_G + T + E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh AOV data (Normal, Depth, Motion Vector) menggunakan filter tanpa pencampuran tepi atau AA khusus agar tidak merusak seleksi mask.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruang compositing film, bila dinding terasa terlalu gelap oleh pantulan cahaya indirect, seniman cukup menaikkan pengali <code>Diffuse Indirect</code> sebesar $1,2\times$ tanpa menunggu render 3D ulang selama berjam-jam. Latihan: mengapa perkalian <code>Diffuse Color</code> dilakukan setelah denoising?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas node graph perangkat lunak compositing Nuke/Fusion secara spesifik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung buffer pemandu denoiser Bab 10. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan AOV <code>Normal</code> atau <code>Z-Depth</code> ke format 8-bit terpotong sehingga pemrosesan <em>depth of field</em> pasca-render menjadi berundak.</p>
  </details>
  <details>
  <summary><h3>E. Dithering dan Pencegahan Color Banding pada 8-bit</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan garis tangga halus (banding) saat gradasi langit lembut diturunkan dari HDR float ke layar 8-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan derau amplitudo kecil ($\pm 0,5$ LSB) sebelum kuantisasi bulat.</p>
  <h4>Poin bahasan</h4><p>Ukuran langkah kuantisasi $\Delta = 1/255$, derau segitiga (TPDF) rentang $[-1, 1]/255$.</p>
  <h4>Definisi &amp; notasi</h4><p>$q = \mathrm{round}\big(255 \cdot \mathrm{clamp}(c + \xi_{\text{tpdf}}, 0, 1)\big) / 255$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan dithering paling akhir tepat sebelum menulis gambar PNG/JPEG 8-bit atau buffer layar LDR.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gradasi langit senja yang bergerak pelan dari $0,10$ ke $0,12$ ($5$ langkah nilai byte $26\dots 31$) sepanjang $1000$ piksel, tanpa dithering terbentuk 5 pita vertikal tegas selebar $200$ piksel. Penambahan derau $\pm 0,5/255$ memecah batas pita menjadi halus tak kasatmata. Latihan: berapa nilai $\Delta$ langkah kuantisasi untuk citra 10-bit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas blue-noise masking penuh secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pembentukan citra akhir Bab 14. Rujukan: Akenine-Möller et al. (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan dithering sebelum proses denoiser atau tone mapping sehingga derau ikut membesar tidak wajar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Verifikasi Kebenaran, Pengujian Bias, dan Debugging</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan protokol teknis sistematis untuk membuktikan apakah sebuah implementasi path tracer bebas galat matematis dan energi.</p>
  <details>
  <summary><h3>A. Uji Furnace (Konservasi Energi Mutlak)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa integrator tidak kehilangan atau menciptakan energi cahaya palsu di dalam ruang tertutup seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji material difus, logam, dan kaca menggunakan bola putih seragam di bawah langit konstan.</p>
  <h4>Poin bahasan</h4><p>Langit seragam $L_{\text{env}} = 1,0$, bola uji ber-albedo $\rho = 1,0$ (atau konduktor $F_0 = 1,0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika material tidak menyerap energi, hasil render bola harus <strong>menyatu lenyap sempurna</strong> dengan latar belakang ($L_o = 1,000$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan tone mapping (tampilkan nilai mentah linier); jika bola tampak sedikit lebih gelap ($<1,0$), berarti ada kehilangan energi (mis. single-scattering GGX kasar); jika lebih terang ($>1,0$), berarti PDF atau $\pi$ salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji furnace pada permukaan GGX kasar ($\text{roughness}=0,8$, $F_0=1,0$) tanpa kompensasi multi-pantulan biasanya menunjukkan nilai jatuh ke $\approx 0,75$ (gelap) karena pantulan ganda antar-mikrofaset hilang. Latihan: apa artinya bila bola Lambertian $\rho=1,0$ menghasilkan warna $0,318$ ($1/\pi$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap Kulla-Conty LUT.</p>
  <h4>Keterkaitan</h4><p>Alat diagnostik wajib pertama setiap programmer path tracer. Rujukan: Heitz (2018); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji furnace dengan tone mapping ACES/Filmic aktif sehingga perbedaan energi linear $0,9$ vs $1,0$ sulit dibaca tepat.</p>
  </details>
  <details>
  <summary><h3>B. Uji Simetri Resiprositas Helmholtz dan Uji PDF</h3></summary>
  <p><strong>Catatan:</strong> Memastikan fungsi BSDF dan PDF yang diimplementasikan konsisten satu sama lain secara numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegralkan PDF secara numerik menggunakan Monte Carlo di atas bola untuk mengecek hasil $= 1,0$.</p>
  <h4>Poin bahasan</h4><p>Integral numerik $\hat{I}_p = \frac{1}{N} \sum p(\omega_i) / (1/4\pi)$ atau uji kesesuaian dengan sampling invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap PDF sah: $\int_{\Omega} p(\omega)\,d\omega = 1,0 \pm \epsilon$. Resiprositas: $f_r(\omega_i, \omega_o) = f_r(\omega_o, \omega_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan skrip uji unit acak $10^5$–$10^6$ sampel di luar scene untuk memverifikasi nilai rata-rata, selisih maksimum, serta ketiadaan nilai <code>NaN</code>/negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sampel PDF belahan bola dikembalikan bernilai $p(\omega) = 1/\pi$ konstan (padahal seharusnya $1/(2\pi)$), integral numeriknya akan keluar $\approx 0,5$ atau $2,0$—langsung membongkar galat faktor $2$. Latihan: mengapa uji PDF harus dijalankan terpisah dari adegan lengkap?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian statistik formal chi-square atau Kolmogorov-Smirnov penuh.</p>
  <h4>Keterkaitan</h4><p>Menjamin kebenaran implementasi BSDF Bab 8. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa hasil visual Cornell Box tanpa pernah mengecek apakah integral PDF benar-benar bernilai $1,0$.</p>
  </details>
  <details>
  <summary><h3>C. Adegan Uji Standar Cornell Box</h3></summary>
  <p><strong>Catatan:</strong> Memakai geometri standar klasik untuk memverifikasi color bleeding difus, bayangan lembut, dan perbandingan antar strategi sampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kesesuaian energi antara brute-force path tracing, NEE, dan MIS di dalam kotak tertutup.</p>
  <h4>Poin bahasan</h4><p>Dinding kiri merah, kanan hijau, lantai/atap/belakang putih, satu lampu area di plafon, dan dua balok di dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih rata-rata luminansi antar estimator tak bias (mis. path tracing murni vs NEE+MIS) harus menuju $0$ seiring bertambahnya spp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Render citra referensi 4096 spp dengan path tracing murni (tanpa NEE/MIS), lalu bandingkan citra NEE+MIS 64 spp memakai metrik MSE atau gambar selisih (difference image).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika implementasi NEE + MIS Anda memiliki bias $2\times$ pada lampu area, gambar selisih terhadap path tracing murni akan langsung menyala terang di area yang terkena sinar langsung lampu plafon. Latihan: sebutkan mengapa warna pantulan merah di dinding kanan putih membuktikan jalannya pantulan tidak langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinat spesifik mesh Stanford Bunny atau Dragon.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pembuktian lintas bab dari Bab 6 sampai Bab 12. Rujukan: Goral et al. (1984).</p>
  <h4>Kesalahan umum</h4><p>Mengubah skala lampu atau mengaktifkan <em>indirect clamping</em> saat melakukan uji banding kesamaan energi antar-integrator.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi dan Isolasi NaN, Inf, serta Sinar Buntu</h3></summary>
  <p><strong>Catatan:</strong> Mencegah satu piksel <code>NaN</code> menyebar merusak seluruh gambar ketika terkena filter blur atau denoiser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang sanitasi nilai radiansi serta menggambar piksel bermasalah dengan warna magenta terang saat mode debug.</p>
  <h4>Poin bahasan</h4><p>Fungsi uji <code>isfinite(x)</code> dan penanda warna diagnostik <code>(1, 0, 1)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <code>!isfinite(L)</code> atau <code>L &lt; 0</code>, catat koordinat piksel, jenis material, dan nilai $p(\omega_i)$ terakhir sebelum dikembalikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga sumber tersering: pembagian $p(\omega)=0$, akar bilangan negatif pada normal/Snell tanpa <code>max(0, ...)</code>, dan normal nol akibat segitiga merosot.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu render 4K yang diproses denoiser Gaussian/U-Net, satu saja piksel <code>NaN</code> dapat menyebar membentuk blok hitam besar selebar $64\times 64$ piksel di sekitar objek. Latihan: sebutkan langkah pertama ketika melihat kotak hitam sempurna di sekitar pantulan logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debugger GPU vendor spesifik seperti Nsight.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan pipeline denoiser Bab 10. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan <code>NaN</code> dengan menggantinya ke nol tanpa memperbaiki akar bug pembagian nol.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Diagnostik: Normal, Depth, Bounce Heatmap</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tampilan AOV khusus untuk mempercepat pelacakan bug geometri, UV, dan biaya performa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi daerah adegan yang menghabiskan waktu render terbanyak lewat heatmap waktu atau jumlah pantulan.</p>
  <h4>Poin bahasan</h4><p>Tampilan normal RGB <code>0.5*n + 0.5</code>, peta kedalaman ter-normalisasi, dan heatmap perpotongan BVH.</p>
  <h4>Definisi &amp; notasi</h4><p>Warna normal menghadap $+Z$ tampak biru-ungu, $+X$ merah, $+Y$ hijau; jika hitam penuh berarti normal terbalik atau nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan heatmap jumlah uji kotak AABB untuk menemukan mesh padat tersembunyi atau struktur BVH yang terlalu dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian BVH, bila sebuah area dinding kaca menunjukkan warna merah pekat di heatmap ($>200$ uji kotak/sinar dibanding rata-rata $35$), langsung terlihat di mana perlu mengaktifkan batas pantulan atau menyederhanakan geometri. Latihan: apa tanda visual di peta normal jika segitiga mesh memiliki orientasi terbalik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat profiling CPU perf/VTune secara teknis mendalam.</p>
  <h4>Keterkaitan</h4><p>Mempercepat tuning performa sebelum produksi akhir Bab 17. Rujukan: Akenine-Möller et al. (2018), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menilai bottleneck performa hanya dari waktu total render tanpa memeriksa peta biaya per piksel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Alur Kerja Produksi Film (Pixar RenderMan &amp; OpenUSD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau penerapan nyata path tracing pada skala industri animasi dan efek visual film layar lebar.</p>
  <details>
  <summary><h3>A. Evolusi dari Reyes Rasterization ke RIS Path Tracing</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan historis studio seperti Pixar beralih ke path tracing fisik penuh untuk film modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi kerja seniman antara trik shadow map/AO palsu vs pencahayaan global fisik otomatis.</p>
  <h4>Poin bahasan</h4><p>Arsitektur <em>RenderMan Integrator System</em> (RIS), model material terpadu, dan waktu iterasi pencahayaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya komputasi per frame memang naik, tetapi waktu jam kerja seniman untuk menambal pantulan palsu turun drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu sumber cahaya fisik kini menghasilkan bayangan lembut, pantulan cermin, dan color bleeding otomatis secara konsisten antar adegan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mulai era <em>Monsters University</em> (2013) hingga <em>Finding Dory</em>, <em>Coco</em>, dan seterusnya, transisi industri ke ray tracing memungkinkan ribuan lampu kecil neon/lilin menyinari karakter tanpa ratusan pass shadow map manual. Latihan: sebutkan satu keunggulan dan satu tantangan terbesar path tracing penuh dalam film fitur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian arsitektur studio internal yang bersifat rahasia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 05 dengan konteks aplikasi industri film. Rujukan: Christensen et al. (2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasterisasi sudah sepenuhnya usang padahal tetap dipakai luas untuk viewport interaktif dan pratinjau.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan Render Farm dan Checkpointing Progresif</h3></summary>
  <p><strong>Catatan:</strong> Membagi satu gambar film beresolusi 4K ke puluhan node komputer sekaligus tanpa membuang hasil bila terjadi kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan penggabungan citra terboboti berdasarkan jumlah sampel (sample-weighted merge).</p>
  <h4>Poin bahasan</h4><p>Node render $1\dots K$, jumlah sampel per node $N_k$, dan citra hasil node $I_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{gabung}} = \frac{\sum_{k=1}^K N_k I_k}{\sum_{k=1}^K N_k}$ (dengan syarat setiap node memakai seed acak berbeda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan checkpoint periodik dalam format OpenEXR float; jika satu node mati di tengah jalan, node lain tetap menghasilkan citra yang bisa digabungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga mesin merender adegan yang sama dengan seed berbeda: Mesin A ($100$ spp), Mesin B ($200$ spp), dan Mesin C ($500$ spp). Hasil akhir digabung dengan bobot $(100, 200, 500)/800 = (0,125, 0,25, 0,625)$ setara render $800$ spp. Latihan: mengapa dua mesin tidak boleh memakai seed RNG identik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi orkestrasi Slurm/Tractor secara detail.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik produksi skala besar bersama Bab 17. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan citra dari dua mesin yang memakai seed acak sama sehingga derau tidak berkurang sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Adegan Berbasis OpenUSD dan Hydra</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara studio bertukar geometri, material, dan pengaturan lampu antar perangkat lunak secara non-destruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran lapisan USD (layering) dan antarmuka render delegate Hydra.</p>
  <h4>Poin bahasan</h4><p>Berkas <code>.usd/.usda/.usdc</code>, layer override, dan render delegate (Storm, RenderMan, Cycles Hydra).</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur hierarki USD memisahkan aset (mesh, material MaterialX) dari tata letak adegan (layout) dan pencahayaan (lighting).</p>
  <h4>Rumus &amp; prosedur</h4><p>Render delegate Hydra memungkinkan seniman melihat pratinjau langsung memakai path tracer akhir tanpa mengekspor ulang seluruh berkas adegan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam produksi bersama multi-departemen, tim tata cahaya dapat mengubah intensitas lampu pada layer <code>lighting.usd</code> tanpa menyentuh atau menyalin ulang geometri kota berukuran $50\text{ GB}$ di <code>city.usd</code>. Latihan: sebutkan perbedaan antara format teks <code>.usda</code> dan biner <code>.usdc</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman API C++ Pixar OpenUSD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pipeline film modern dengan aplikasi Blender/Octane Bab 17. Rujukan: Christensen et al. (2018).</p>
  <h4>Kesalahan umum</h4><p>Menyalin penuh aset mentah di setiap versi file adegan sehingga ruang penyimpanan meledak puluhan terabita.</p>
  </details>
  <details>
  <summary><h3>D. Volume Atmosfer dan Karakteristik Bulu/Rambut di Film</h3></summary>
  <p><strong>Catatan:</strong> Menangani jutaan helai rambut karakter dan awan masif dengan model hamburan khusus berbasis kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan rambut tidak dimodelkan memakai poligon segitiga biasa maupun BRDF standar.</p>
  <h4>Poin bahasan</h4><p>Geometri kurva B-spline, model BSDF rambut Marschner/Chiang (lobe R, TT, TRT), dan data volume OpenVDB.</p>
  <h4>Definisi &amp; notasi</h4><p>Model Marschner memisahkan pantulan luar (R), transmisi dalam tunggal (TT), dan pantulan internal ganda (TRT) pada serat silinder dielektrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan struktur akselerasi khusus kurva pada BVH untuk menghemat memori dan menghindari pecahnya bayangan antar-helai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan rambut pirang terkena sinar matahari belakang, lobe TT dan TRT inilah yang memunculkan kilau emas transparan khas di tepi kepala karakter, yang mustahil dihasilkan dengan shader Lambertian biasa. Latihan: sebutkan ketiga lobe optik pada model rambut Marschner.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi fisika dinamika helai rambut (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fitur utama path tracer produksi film. Rujukan: Marschner et al. (2003).</p>
  <h4>Kesalahan umum</h4><p>Merender jutaan helai rambut dengan jumlah pantulan maksimum terlalu rendah (mis. 1–2) sehingga rambut tampak kusam gelap mati.</p>
  </details>
  <details>
  <summary><h3>E. Pipeline Warna ACES dan Konsistensi Layar Bioskop vs Web</h3></summary>
  <p><strong>Catatan:</strong> Menjaga tampilan warna hasil path tracing konsisten di monitor sRGB, layar HDR bioskop DCI-P3, dan perangkat seluler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ruang kerja linier ACEScg dari transformasi tampilan output (ODT).</p>
  <h4>Poin bahasan</h4><p>Ruang kerja <code>ACEScg</code> (gamut lebar AP1), RRT (Reference Rendering Transform), dan ODT (Output Device Transform).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur baku: Tekstur sRGB $\to$ ACEScg Linier $\to$ Path Tracing $\to$ RRT + ODT $\to$ Monitor/Bioskop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengganti ruang kerja warna di tengah proses produksi setelah aset pencahayaan mulai dikunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lampu neon merah tajam atau langit senja ekstrem, ruang ACEScg mencegah pemotongan kanal warna negatif selama kalkulasi pantulan tidak langsung sebelum dipetakan dengan lembut ke gamut sRGB. Latihan: mengapa konversi gamut tekstur harus dilakukan <em>sebelum</em> path tracing dimulai?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi profil ICC percetakan.</p>
  <h4>Keterkaitan</h4><p>Menutup konteks industri film menuju aplikasi komersial Bab 17. Rujukan: Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>color grading</em> langsung di layar sRGB lalu heran mengapa warnanya berubah tajam saat diekspor ke proyektor HDR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Visualisasi Arsitektur dan Mesin Industri (Cycles &amp; Octane)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas praktik terbaik produksi realistik menggunakan Blender Cycles dan OctaneRender untuk arsitektur, interior, serta produk.</p>
  <details>
  <summary><h3>A. Light Portals pada Jendela Interior Arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Membantu path tracer menemukan celah jendela sempit saat ruang interior hanya disinari cahaya langit HDRI dari luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan bidang portal tepat di luar bukaan jendela untuk memfokuskan sampel arah langit.</p>
  <h4>Poin bahasan</h4><p>Bidang portal (<code>is_portal = true</code>), rasio bukaan jendela terhadap luas dinding, dan arah normal portal.</p>
  <h4>Definisi &amp; notasi</h4><p>Light portal tidak memancarkan energi sendiri; ia hanya membimbing PDF sampling langit agar diarahkan ke bukaan jendela.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup seluruh celah jendela utama dengan bidang portal menghadap ke <strong>dalam ruangan</strong>; padukan dengan denoiser OIDN/OptiX dan adaptive sampling.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruangan apartemen dengan satu jendela kecil, tanpa portal $80\%$+ sampel langit terbuang menghantam tembok luar bangunan. Penambahan portal sering memangkas derau langit interior sebesar $3\times$–$6\times$ pada jumlah spp yang sama. Latihan: sebutkan dampak bila normal bidang portal terbalik menghadap keluar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode bidirectional caching khusus V-Ray.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung importance sampling Bab 5 &amp; 7. Rujukan: Blender Foundation (2024).</p>
  <h4>Kesalahan umum</h4><p>Memakai lampu area biasa tanpa mengetahui perbedaan bahwa portal hanya menyalurkan cahaya lingkungan tanpa menambah energi ganda.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Blender Cycles (Cycles X, Principled BSDF, AgX)</h3></summary>
  <p><strong>Catatan:</strong> Membedah alur kerja produksi bawaan Blender Cycles modern yang memadukan Light Tree, Path Guiding, dan OptiX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan fitur utama Cycles X untuk mempercepat iterasi pencahayaan interior dan produk.</p>
  <h4>Poin bahasan</h4><p>Light Tree (Light BVH), OpenPGL Path Guiding (CPU), Principled BSDF v2, serta manajemen warna AgX.</p>
  <h4>Definisi &amp; notasi</h4><p>Path Guiding belajar distribusi arah cahaya lokal selama render untuk membimbing pantulan selanjutnya di ruangan tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan <code>Light Tree</code> pada adegan banyak lampu, pilih <code>OptiX</code> atau <code>HIP-RT</code> untuk akselerasi GPU, dan gunakan <code>AgX</code> sebagai default view transform.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan kafe malam dengan 40 lampu gantung, mengaktifkan Light Tree di Cycles memangkas derau secara drastis pada jumlah sampel sama dibanding pemilihan lampu seragam acak. Latihan: sebutkan fungsi utama <em>Path Guiding</em> di adegan ruang berlampu pantul tersembunyi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan geometri atau node Geometry Nodes Blender.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 05 dengan salah satu mesin produksi terpopuler. Rujukan: Blender Foundation (2024).</p>
  <h4>Kesalahan umum</h4><p>Menyetel jumlah pantulan difus ke 0 saat merender interior sehingga ruangan terlihat hitam pekat tanpa cahaya tidak langsung.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur OctaneRender (Spektral GPU &amp; Kernel Render)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fitur unggulan OctaneRender sebagai perender GPU bias-maupun-tak-bias berbasis spektral penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kernel yang tepat (Direct Lighting, Path Tracing, PMC) sesuai jenis adegan.</p>
  <h4>Poin bahasan</h4><p>Kernel <code>Path Tracing</code>, <code>PMC</code> (Population Monte Carlo untuk kaustik sulit), dan <code>Photon Tracing</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Octane mengevaluasi cahaya secara spektral internal, menghasilkan dispersi kaca, warna SSS, dan suhu lampu Kelvin yang sangat akurat secara fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>Path Tracing</code> untuk mayoritas adegan arsitektur/produk; beralih ke <code>Photon Tracing</code> atau <code>PMC</code> saat fokus utama adalah perhiasan berlian atau kolam kaca.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk render botol parfum kaca dengan sinar matahari rendah, mengaktifkan Photon Tracing pada Octane menghasilkan pola kaustik tajam dan akurat dalam hitungan detik pada GPU modern dibanding menunggu ribuan spp di path tracing biasa. Latihan: kapan sebaiknya menghindari kernel <code>Direct Lighting</code> pada visualisasi arsitektur?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi plugin komersial Octane di Cinema 4D/Houdini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan mesin produksi Bab 17. Rujukan: OTOY Inc. (2024).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai <em>Coherent Ratio</em> terlalu tinggi pada animasi sehingga memunculkan bercak pola derau berpindah-pindah antar-frame.</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan Batas Pantulan (Max Bounces) untuk Interior vs Produk</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan anggaran pantulan per jenis interaksi (diffuse, glossy, transmission, volume) agar cepat namun tetap akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi adegan yang menuntut batas pantulan tinggi dibanding yang cukup rendah.</p>
  <h4>Poin bahasan</h4><p>Anggaran pantulan: <code>total</code>, <code>diffuse</code>, <code>glossy</code>, <code>transmission</code>, <code>transparent</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Interior terang: diffuse 4–6, glossy 4, transmission 8. Perhiasan kaca/cairan: transmission 12–16, total 16+.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari profil konservatif rendah saat uji pencahayaan (look-dev), lalu naikkan khusus kanal <code>transmission</code> bila kaca terlihat kehitaman di bagian dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tumpukan 8 lapis daun pohon transparan membutuhkan <code>transparent bounces</code> minimal 8–12 agar daun bagian belakang tidak berubah menjadi siluet hitam pekat. Latihan: berapa batas pantulan transmisi minimum untuk cahaya menembus dua gelas kaca berair berdampingan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi shader tree material spesifik perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan biaya loop throughput Subbab 6.D. Rujukan: Blender Foundation (2024).</p>
  <h4>Kesalahan umum</h4><p>Menyetel seluruh batas pantulan ke 128 secara seragam sehingga waktu render melonjak tanpa perbaikan visual nyata.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Fisik Lampu (IES Profiles, Kelvin, dan Skala Adegan)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin hasil visualisasi arsitektur konsisten dengan data pencahayaan dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan berkas fotometrik IES dan suhu warna Blackbody (Kelvin) pada skala unit meter yang benar.</p>
  <h4>Poin bahasan</h4><p>Profil distribusi intensitas <code>.ies</code>, suhu warna Kelvin (2700K hangat, 5500K siang, 7500K mendung), dan skala <code>1 unit = 1 m</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelemahan hukum kuadrat terbalik $E = I/r^2$ sangat peka terhadap kesalahan skala adegan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ukuran objek sesuai dunia nyata (tinggi pintu $\approx 2,1\text{ m}$, meja $\approx 0,75\text{ m}$) sebelum menyesuaikan eksposur kamera.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ruang tamu salah dimodelkan $10\times$ terlalu besar (tinggi pintu $21\text{ m}$), hukum $1/r^2$ membuat intensitas lampu turun $100\times$ lipat sehingga seniman terpaksa memasang daya lampu ribuan kali tidak realistis. Latihan: berapa kelipatan jatuhnya irradiansi bila ruangan salah diskalakan $5\times$ terlalu besar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar peraturan pencahayaan bangunan nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi praktis sebelum bab sintesis akhir. Rujukan: OTOY Inc. (2024); Pharr, Jakob, &amp; Humphreys (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan lampu berdaya sangat tinggi dengan kamera otomatis tanpa mengunci nilai eksposur (EV).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Proyek Akhir, Checklist Audit, dan Transisi ke Shader</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh komponen path tracer CPU/GPU ke dalam satu proyek utuh yang dapat diuji, beserta batas tegas menuju Buku 06.</p>
  <details>
  <summary><h3>A. Arsitektur Proyek Mini Path Tracer Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun modul-modul inti path tracer dari pembacaan adegan hingga penulisan gambar HDR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan kamera, BVH, integrator NEE+MIS, material GGX, serta rekonstruksi piksel dalam satu alur kerja rapi.</p>
  <h4>Poin bahasan</h4><p>Daftar modul: <code>ray.h</code>, <code>bvh.h</code>, <code>material.h</code>, <code>sampler.h</code>, <code>integrator.h</code>, <code>film.h</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan eksekusi: muat adegan $\to$ bangun BVH SAH $\to$ loop tile/piksel $\to$ loop sampel QMC $\to$ evaluasi path + NEE/MIS + RR $\to$ tulis OpenEXR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan logika sampling RNG per piksel/sampel agar hasil deterministik dan aman dijalankan multi-thread tanpa race condition.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyek referensi Cornell Box beresolusi $800\times 800$ dengan $64$ spp + NEE/MIS + BVH SAH biasanya selesai dalam hitungan detik di CPU multi-core modern. Latihan: susun diagram alir panggilan fungsi mulai dari <code>generate_ray</code> hingga <code>add_sample</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antarmuka pengguna GUI desktop.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 hingga Bab 14 ke dalam satu implementasi nyata. Rujukan: Shirley (2020); Pharr, Jakob, &amp; Humphreys (2023).</p>
  <h4>Kesalahan umum</h4><p>Mencampur kode RNG global tak terlindung di dalam loop multi-thread sehingga hasil gambar korup acak.</p>
  </details>
  <details>
  <summary><h3>B. Rencana Tolok Ukur Kinerja dan Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur efisiensi implementasi baru secara kuantitatif terhadap versi dasar (baseline).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat metrik sinar per detik (MRays/s), waktu bangun BVH, penggunaan RAM, dan nilai RMSE pada waktu tetap (equal-time).</p>
  <h4>Poin bahasan</h4><p>Metrik: <code>MRays/s</code>, waktu per frame, RMSE terhadap referensi, dan memori puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MRays/s} = \frac{\text{Total Sinar Dilacak}}{10^6 \times \text{Waktu Render [detik]}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan <em>equal-time</em> (mis. 10 detik) alih-alih <em>equal-sample</em> ketika membandingkan metode mahal seperti VNDF atau MIS.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah render melacak $120.000.000$ sinar dalam $4,0$ detik, kinerjanya adalah $30\text{ MRays/s}$. Meskipun NEE menambah waktu per sampel sebesar $20\%$, bila RMSE turun $4\times$ lebih cepat pada waktu yang sama, NEE jauh lebih unggul. Latihan: hitung MRays/s bila $450$ juta sinar selesai dalam $15$ detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem CI/CD benchmarking otomatis penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian Bab 15 dengan target performa Bab 13. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua algoritma hanya dari jumlah spp tanpa mencatat waktu dinding nyata yang dihabiskan.</p>
  </details>
  <details>
  <summary><h3>C. Checklist Audit Kebenaran dan Kesiapan Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa akhir enam kategori sebelum naskah, kode, atau aset render dianggap tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada bug fisik, kebocoran energi, atau artefak <code>NaN</code> yang terlewat.</p>
  <h4>Poin bahasan</h4><p>Enam kategori: Geometri/BVH, Kamera/Sampling, Integrator/MIS, BSDF/Energi, Denoiser/Warna, dan Output HDR.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kategori wajib berstatus <code>Lulus</code> (berbasis bukti uji furnace, PDF, Cornell Box, dan sanitasi nilai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan versi seed, batas pantulan, serta jumlah sampel untuk setiap hasil render tolok ukur agar dapat direproduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist akhir mencakup verifikasi: (1) uji furnace $= 1,00$, (2) integral PDF $= 1,00$, (3) selisih Cornell Box NEE+MIS vs brute-force mendekati nol, (4) nol piksel <code>NaN</code>, (5) format EXR linier terjaga, dan (6) tone mapping akhir rapi. Latihan: tambahkan satu pemeriksaan khusus jika proyek mencakup volume asap heterogen.</p>
  <h4>Batas Cakupan</h4><p>Merangkum seluruh standar kualitas Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup praktis sebelum transisi Buku 06. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji furnace setelah menambahkan fitur baru (mis. clearcoat atau volume) sehingga bug energi tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Path Tracing Offline vs Real-Time Hybrid</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi path tracing fisik murni di samping rasterisasi modern dan hybrid ray tracing di game.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pendekatan terbaik berdasarkan anggaran milidetik per frame.</p>
  <h4>Poin bahasan</h4><p>Anggaran waktu: game 60 FPS ($16,67\text{ ms}$), pratinjau interaktif ($100\text{ ms}$–$1\text{ s}$), film offline (menit–jam).</p>
  <h4>Definisi &amp; notasi</h4><p>Real-time hybrid memadukan G-buffer rasterisasi dengan 1–2 spp ray-traced reflection/shadow + denoiser temporal agresif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan offline path tracing untuk kualitas referensi puncak tanpa kompromi; gunakan hybrid untuk interaksi waktu nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 60 FPS ($16,67\text{ ms/frame}$), tahap ray tracing + denoising sering hanya diberi jatah $3$–$5\text{ ms}$, sehingga mustahil menembakkan $100+$ spp tanpa kombinasi SVGF/ReSTIR. Latihan: hitung jatah waktu total per frame pada target 120 FPS.</p>
  <h4>Batas Cakupan</h4><p>Detail teknik hybrid shader waktu nyata dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 02 (rasterisasi), Buku 05 (path tracing), dan Buku 06 (shader). Rujukan: Akenine-Möller et al. (2018), Bab 26.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan denoiser temporal game mampu menyembunyikan seluruh derau 1 spp tanpa artefak ghosting saat kamera bergerak cepat.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kompetensi dan Transisi ke Buku 06 (Shader: GLSL &amp; HLSL)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan materi antar-buku dalam cabang Grafika Komputer dan Rendering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan topik apa yang tuntas di Buku 05 dan mana yang dilanjutkan pada Buku 06.</p>
  <h4>Poin bahasan</h4><p>Pembagian ruang lingkup: rasterisasi (Buku 02), PBR/IBL (Buku 03), UV/filtering (Buku 04), path tracing (Buku 05), GLSL/HLSL (Buku 06).</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 05 berfokus pada fisika dan algoritma transpor sinar; Buku 06 berfokus pada bahasa pemrograman GPU, stage shader, dan implementasi API waktu nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemahaman ray tracing dari Buku 05 sebagai landasan konseptual saat menulis <em>compute shader</em>, <em>ray generation shader</em>, dan <em>fragment shader</em> di Buku 06.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Anda ingin membangun perender interaktif di Vulkan/DirectX 12, seluruh rumus BVH, GGX, dan MIS dari Buku 05 tetap dipakai persis sama—hanya syntax implementasinya yang pindah ke HLSL/GLSL di Buku 06. Latihan: petakan tiga konsep Buku 05 yang paling langsung diterjemahkan ke <em>compute shader</em>.</p>
  <h4>Batas Cakupan</h4><p>Menutup batas cakupan keseluruhan Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menyambung mulus ke Blueprint Buku 06. Rujukan: Akenine-Möller et al. (2018), Bab 26.</p>
  <h4>Kesalahan umum</h4><p>Mencampur sintaksis spesifik API grafis (binding descriptor set Vulkan atau root signature DX12) ke dalam buku teori transpor cahaya.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh persamaan, definisi, algoritma, dan rujukan industri pada buku ini mengacu pada publikasi akademik dan dokumentasi resmi primer berikut.</p>
<ul>
  <li>Pharr, M., Jakob, W., &amp; Humphreys, G. (2023). <em>Physically Based Rendering: From Theory to Implementation</em> (4th ed.). The MIT Press. https://pbr-book.org/4ed/</li>
  <li>Akenine-Möller, T., Haines, E., Hoffman, N., Pesce, A., Iwanicki, M., &amp; Hillaire, S. (2018). <em>Real-Time Rendering</em> (4th ed.). CRC Press. ISBN 978-1-1386-2700-0.</li>
  <li>Kajiya, J. T. (1986). The Rendering Equation. <em>SIGGRAPH '86 Proceedings</em>, 143–150.</li>
  <li>Whitted, T. (1980). An Improved Illumination Model for Shaded Display. <em>Communications of the ACM</em>, 23(6), 343–349.</li>
  <li>Veach, E. (1997). <em>Robust Monte Carlo Methods for Light Transport Simulation</em>. PhD Thesis, Stanford University.</li>
  <li>Veach, E., &amp; Guibas, L. J. (1995). Optimally Combining Sampling Techniques for Monte Carlo Rendering. <em>SIGGRAPH '95 Proceedings</em>, 419–428.</li>
  <li>Veach, E., &amp; Guibas, L. J. (1997). Metropolis Light Transport. <em>SIGGRAPH '97 Proceedings</em>, 65–76.</li>
  <li>Shirley, P. (2020). <em>Ray Tracing in One Weekend</em>. https://raytracing.github.io/</li>
  <li>Möller, T., &amp; Trumbore, B. (1997). Fast, Minimum Storage Ray-Triangle Intersection. <em>Journal of Graphics Tools</em>, 2(1), 21–28.</li>
  <li>Williams, A., Barrus, S., Morley, R. K., &amp; Shirley, P. (2005). An Efficient and Robust Ray-Box Intersection Algorithm. <em>Journal of Graphics Tools</em>, 10(1), 49–54.</li>
  <li>Wächter, C., &amp; Binder, N. (2019). A Fast and Robust Method for Avoiding Self-Intersection. In <em>Ray Tracing Gems</em> (pp. 77–85). Apress.</li>
  <li>MacDonald, J. D., &amp; Booth, K. S. (1990). Heuristics for Ray Tracing Using Space Subdivision. <em>The Visual Computer</em>, 6(3), 153–166.</li>
  <li>Wald, I. (2007). On Fast Construction of SAH-based Bounding Volume Hierarchies. <em>IEEE Symposium on Interactive Ray Tracing</em>, 33–40.</li>
  <li>Wald, I., Boulos, S., &amp; Shirley, P. (2007). Ray Tracing Deformable Scenes Using Dynamic Bounding Volume Hierarchies. <em>ACM TOG</em>, 26(1).</li>
  <li>Wald, I., Woop, S., Benthin, C., Johnson, G. S., &amp; Ernst, M. (2014). Embree: A Kernel Framework for Efficient CPU Ray Tracing. <em>ACM TOG</em>, 33(4).</li>
  <li>Cook, R. L., Porter, T., &amp; Carpenter, L. (1984). Distributed Ray Tracing. <em>SIGGRAPH '84 Proceedings</em>, 137–145.</li>
  <li>Cook, R. L. (1986). Stochastic Sampling in Computer Graphics. <em>ACM TOG</em>, 5(1), 51–72.</li>
  <li>Igehy, H. (1999). Tracing Ray Differentials. <em>SIGGRAPH '99 Proceedings</em>, 179–186.</li>
  <li>Schlick, C. (1994). An Inexpensive BRDF Model for Physically-Based Rendering. <em>Computer Graphics Forum</em>, 13(3), 233–246.</li>
  <li>Arvo, J., &amp; Kirk, D. (1990). Particle Transport and Image Synthesis. <em>SIGGRAPH '90 Proceedings</em>, 63–66.</li>
  <li>Estevez, A. C., &amp; Kulla, C. (2018). Importance Sampling of Many Lights with Adaptive Tree Splitting. <em>Proceedings of the ACM on Computer Graphics and Interactive Techniques</em>, 1(2).</li>
  <li>Walter, B., Marschner, S. R., Li, H., &amp; Torrance, K. E. (2007). Microfacet Models for Refraction through Rough Surfaces. <em>EGSR '07</em>, 195–206.</li>
  <li>Heitz, E. (2018). Sampling the GGX Distribution of Visible Normals. <em>Journal of Computer Graphics Techniques</em>, 7(4), 1–13.</li>
  <li>Burley, B. (2012). Physically-Based Shading at Disney. <em>SIGGRAPH '12 Course Notes</em>.</li>
  <li>Henyey, L. G., &amp; Greenstein, J. L. (1941). Diffuse Radiation in the Galaxy. <em>Astrophysical Journal</em>, 93, 70–83.</li>
  <li>Woodcock, E., Murphy, T., Hemmings, P., &amp; Longworth, S. (1965). Techniques Used in the GEM Code for Monte Carlo Neutronics Calculations. <em>Proceedings of the Conference on the Application of Computing Methods to Reactor Problems</em>.</li>
  <li>Dammertz, H., Sewtz, D., Hanika, J., &amp; Lensch, H. P. A. (2010). Edge-Avoiding À-Trous Wavelet Transform for Fast Global Illumination Filtering. <em>HPG '10</em>, 67–75.</li>
  <li>Schied, C., et al. (2017). Spatiotemporal Variance-Guided Filtering: Real-Time Reconstruction for Path-Traced Global Illumination. <em>HPG '17</em>.</li>
  <li>Chaitanya, C. R. A., et al. (2017). Interactive Reconstruction of Monte Carlo Image Sequences Using a Recurrent Denoising Autoencoder. <em>ACM TOG</em>, 36(4).</li>
  <li>Andersson, P., et al. (2020). FLIP: A Difference Evaluator for Alternating Images. <em>PACMCGIT</em>, 3(2).</li>
  <li>Wilkie, A., et al. (2014). Hero Wavelength Spectral Sampling. <em>Computer Graphics Forum</em>, 33(4), 123–131.</li>
  <li>Lafortune, E. P., &amp; Willems, Y. D. (1993). Bi-directional Path Tracing. <em>Compugraphics '93</em>, 145–153.</li>
  <li>Jensen, H. W. (1996). Global Illumination Using Photon Maps. <em>Eurographics Workshop on Rendering</em>, 21–30.</li>
  <li>Hachisuka, T., &amp; Jensen, H. W. (2009). Stochastic Progressive Photon Mapping. <em>ACM TOG</em>, 28(5).</li>
  <li>Laine, S., Karras, T., &amp; Aila, T. (2013). Megakernels Considered Harmful: Wavefront Path Tracing on GPUs. <em>HPG '13</em>, 137–143.</li>
  <li>Reinhard, E., Stark, M., Shirley, P., &amp; Ferwerda, J. (2002). Photographic Tone Reproduction for Digital Images. <em>ACM TOG</em>, 21(3), 267–276.</li>
  <li>Goral, C. M., Torrance, K. E., Greenberg, D. P., &amp; Battaile, B. (1984). Modeling the Interaction of Light Between Diffuse Surfaces. <em>SIGGRAPH '84 Proceedings</em>, 213–222.</li>
  <li>Christensen, P., et al. (2018). The Design of Pixar's RenderMan. <em>ACM TOG</em>, 37(3).</li>
  <li>Marschner, S. R., et al. (2003). Light Scattering from Human Hair Fibers. <em>ACM TOG</em>, 22(3), 780–791.</li>
  <li>Blender Foundation (2024). <em>Blender Cycles Manual</em>. https://docs.blender.org/manual/en/latest/render/cycles/</li>
  <li>OTOY Inc. (2024). <em>OctaneRender Documentation</em>. https://docs.otoy.com/</li>
</ul>
</details>
