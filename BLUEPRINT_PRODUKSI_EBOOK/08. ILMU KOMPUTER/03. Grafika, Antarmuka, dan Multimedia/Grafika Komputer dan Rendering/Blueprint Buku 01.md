<h1>Grafika 2D: Koordinat, Transformasi, dan Antialiasing</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Grafika 2D (sistem koordinat Cartesian, screen, NDC, dan HiDPI; vektor 2D; transformasi afin 3×3 dan scene graph; rasterisasi garis, lingkaran, elips, dan poligon; clipping 2D; teori sampling, aliasing, dan antialiasing Xiaolin Wu/SSAA/MSAA/SDF; kurva Bézier; tipografi digital dan glyph atlas; compositing Porter-Duff dan warna linier; sprite, tilemap, dan 9-slice; arsitektur UI, SVG/Canvas 2D, performa software vs GPU, geometri komputasional 2D, serta debugging/golden testing). TIDAK membahas transformasi matriks 4×4, frustum, dan z-buffer 3D (Buku 02) maupun shading/rendering 3D (Buku 05).</p>

<details>
<summary><h2>Bab 1: Peta Cakupan dan Fondasi Grafika 2D</h2></summary>

<p><strong>Catatan:</strong> Menetapkan batas Buku 01 terhadap Grafika 3D (Buku 02), membedakan grafika raster dan vektor, serta menguraikan representasi piksel dan framebuffer.</p>

  <details>
  <summary><h3>A. Posisi Grafika 2D terhadap Grafika 3D dan Pipeline Rendering</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kompetensi grafika 2D dari transformasi matriks 4×4 serta z-buffer pada Buku 02. Memetakan ruang lingkup Buku 01 pada geometri, transformasi, rasterisasi, clipping, dan antialiasing 2D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Grafika 2D menjadi fondasi antarmuka (UI), visualisasi data, desain vektor, tipografi digital, dan game 2D.</li>
    <li>Konsep koordinat homogen, clipping, dan sampling yang dikuasai di 2D langsung dipakai ulang di ruang 3D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur dasar 2D: Model Space → World Space → Viewport/Screen Space → Clipping → Rasterisasi → Compositing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelajari pemetaan koordinat dan transformasi afin terlebih dahulu sebelum masuk ke interpolasi piksel dan antialiasing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kanvas <code>1920×1080</code> berisi <code>2.073.600</code> piksel yang masing-masing dievaluasi dari koordinat kontinu. Latihan: Hitung total piksel pada layar <code>1280×720</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Posisi Grafika 2D terhadap Grafika 3D dan Pipeline Rendering; tidak mengulang pengantar awal, menyerahkan kelanjutan ke 1.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Fondasi awal grafika 2D; menopang 1.B (Grafika Raster vs Grafika Vektor).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan langsung melompat ke matriks proyeksi perspektif 3D sebelum memahami perkalian matriks homogen 3×3 di 2D. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>B. Grafika Raster vs Grafika Vektor</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih format raster atau vektor sesuai kebutuhan skalabilitas, memori, dan performa render. Perbedaan fundamental penyimpanan gambar berbasis grid piksel dibanding deskripsi geometris matematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Raster menyimpan nilai warna diskrit per piksel; pembesaran di atas resolusi asli memicu pikselisasi/blur.</li>
    <li>Vektor menyimpan perintah garis, kurva Bézier, dan fill sehingga tajam pada pembesaran berapa pun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran raster tak terkompresi: <code>Bytes = W × H × C</code> (<code>C</code> = byte per piksel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan vektor (SVG/PDF) untuk ikon, logo, dan font; gunakan raster (PNG/WebP) untuk foto dan sprite kompleks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ikon <code>512×512</code> RGBA8 tak terkompresi memakan <code>512 × 512 × 4 = 1.048.576 B = 1,00 MiB</code>, sedangkan SVG bintang sederhana hanya ~<code>400 B</code>. Latihan: Hitung ukuran raster <code>2048×2048</code> RGBA8.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Grafika Raster vs Grafika Vektor; tidak mengulang 1.A, menyerahkan kelanjutan ke 1.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.A (Posisi Grafika 2D terhadap Grafika 3D dan Pipeline Rendering); menopang 1.C (Konsep Piksel, Sampel Titik, dan Resolusi Spasial).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpan logo geometris sederhana sebagai JPEG terkompresi karena artefak blok mudah terlihat. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Konsep Piksel, Sampel Titik, dan Resolusi Spasial</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kerapatan piksel (PPI/DPI) serta hubungannya dengan ketajaman cetak dan tampilan layar. Memahami piksel sebagai sampel titik pada kisi kontinu alih-alih kotak fisik kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurut teorema sampling, piksel mewakili nilai intensitas sinyal terfilter di titik sampel kisi 2D.</li>
    <li>Kerapatan PPI tinggi memperkecil jarak antar sampel sehingga efek tangga (aliasing) kurang terlihat mata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>PPI = √(W_px² + H_px²) / diagonal_inci</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan resolusi desain berbasis satuan logis (dp/pt) agar ukuran fisik elemen UI konsisten lintas layar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Monitor <code>1920×1080</code> berukuran diagonal <code>24 inci</code> memiliki <code>PPI = √(1920² + 1080²) / 24 = 2202,9 / 24 ≈ 91,8 PPI</code>. Latihan: Hitung PPI layar <code>2560×1440</code> diagonal <code>27 inci</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Konsep Piksel, Sampel Titik, dan Resolusi Spasial; tidak mengulang 1.B, menyerahkan kelanjutan ke 1.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.B (Grafika Raster vs Grafika Vektor); menopang 1.D (Framebuffer, Kedalaman Bit, dan Double Buffering).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap piksel benar-benar berbentuk persegi padat saat merancang filter rekonstruksi antialiasing. Sumber: <em>Smith (1995), A Pixel Is Not a Little Square.</em></p>
  </details>
  <details>
  <summary><h3>D. Framebuffer, Kedalaman Bit, dan Double Buffering</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran VRAM framebuffer dan menjelaskan alur pertukaran front buffer vs back buffer. Struktur memori penampung gambar siap tayang beserta mekanisme pencegahan layar berkedip (tearing).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Depth bit (24-bit RGB, 32-bit RGBA) menentukan jumlah kombinasi warna dan ada tidaknya saluran alfa.</li>
    <li>Double buffering menggambar frame baru di back buffer lalu menukarnya saat vertical blank (VSync).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Ukuran_FB = W × H × (bpp / 8)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format 8-bit/kanal untuk UI standar dan 16-bit half-float saat melakukan blending linier HDR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Double buffer <code>1920×1080</code> RGBA 32-bit (<code>4 B/px</code>) memerlukan <code>2 × 1920 × 1080 × 4 = 16.588.800 B ≈ 16,59 MB</code> (desimal). Latihan: Hitung kebutuhan triple buffer <code>1280×720</code> RGBA 32-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Framebuffer, Kedalaman Bit, dan Double Buffering; tidak mengulang 1.C, menyerahkan kelanjutan ke 1.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.C (Konsep Piksel, Sampel Titik, dan Resolusi Spasial); menopang 1.E (Anatomi Pipeline Render 2D dari Perintah hingga Layar).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggambar langsung ke front buffer yang sedang dipindai monitor karena memicu screen tearing. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Anatomi Pipeline Render 2D dari Perintah hingga Layar</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bottleneck CPU/GPU pada tahap pemrosesan geometri, clipping, rasterisasi, dan blending. Urutan tahap komputasi saat aplikasi mengirim perintah gambar garis, poligon, atau teks ke layar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perintah gambar dikumpulkan (batching), ditransformasi ke ruang layar, dipotong ke viewport, lalu di-rasterisasi menjadi fragmen.</li>
    <li>Fragmen akhir melewati uji alfa/mask dan ditulis ke framebuffer sesuai mode blending.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap: Input Path/Mesh → Transformasi 3×3 → Clipping → Rasterisasi/AA → Alpha Compositing → Present.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan perintah gambar bermaterial/warna sama agar overhead pergantian state minimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggambar <code>1.000</code> kotak UI dalam 1 batch vertex (<code>4.000</code> vertex) jauh lebih cepat dibanding <code>1.000</code> draw call terpisah. Latihan: Urutkan 5 tahap utama pipeline grafika 2D.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Anatomi Pipeline Render 2D dari Perintah hingga Layar; tidak mengulang 1.D, menyerahkan kelanjutan ke 2.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.D (Framebuffer, Kedalaman Bit, dan Double Buffering); menopang 2.A (Koordinat Cartesian (Y-up) vs Screen Space (Y-down)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menjalankan operasi blending mahal pada area piksel transparan penuh di luar viewport. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Koordinat 2D: Cartesian, Screen, dan NDC</h2></summary>

<p><strong>Catatan:</strong> Membahas konvensi sumbu Y-up vs Y-down, normalisasi NDC, pemetaan viewport, dan penanganan DPI layar modern.</p>

  <details>
  <summary><h3>A. Koordinat Cartesian (Y-up) vs Screen Space (Y-down)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi titik dan sudut rotasi secara akurat antara ruang Cartesian dan ruang layar. Perbedaan titik asal dan arah sumbu vertikal antara matematika klasik dan memori framebuffer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matematika, CAD, dan OpenGL umumnya meletakkan asal di kiri-bawah atau tengah dengan sumbu <code>Y</code> naik.</li>
    <li>Canvas 2D, SVG, dan sebagian besar toolkit UI meletakkan asal <code>(0,0)</code> di kiri-atas dengan sumbu <code>Y</code> turun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi tinggi kanvas <code>H</code>: <code>y_screen = H - y_cart</code> (atau <code>(H - 1) - y_cart</code> untuk indeks piksel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan konvensi sumbu tunggal di layer arsitektur mesin dan konversi hanya di batas input/output.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kanvas tinggi <code>600 px</code>, titik Cartesian <code>(120, 150)</code> jatuh ke koordinat layar <code>(120, 600 - 150) = (120, 450)</code>. Latihan: Konversi <code>(300, 420)</code> dari layar <code>800×600</code> ke Cartesian.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Koordinat Cartesian (Y-up) vs Screen Space (Y-down); tidak mengulang 1.E, menyerahkan kelanjutan ke 2.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.E (Anatomi Pipeline Render 2D dari Perintah hingga Layar); menopang 2.B (Koordinat Normalisasi (NDC) dan Kemandirian Resolusi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa bahwa arah rotasi positif tampak searah jarum jam pada ruang layar Y-down. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>B. Koordinat Normalisasi (NDC) dan Kemandirian Resolusi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konversi dari World Window ke NDC dan sebaliknya tanpa mendistorsi proporsi. Memetakan ruang pandang arbitrer ke rentang standar <code>[-1, 1]</code> agar independen dari ukuran layar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NDC menyeragamkan rentang koordinat menjadi <code>x, y ∈ [-1, 1]</code> (atau <code>[0, 1]</code> pada beberapa API).</li>
    <li>Penggunaan NDC mempermudah algoritma clipping generik sebelum dimensi layar diketahui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x_ndc = 2 × (x - x_min) / (x_max - x_min) - 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga rasio aspek jendela dunia sama dengan rasio aspek viewport agar lingkaran tidak berubah menjadi elips.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jendela <code>x ∈ [0, 800]</code> memetakan titik <code>x = 600</code> ke <code>x_ndc = 2 × (600/800) - 1 = 0,5</code>. Latihan: Hitung <code>x_ndc</code> untuk <code>x = 200</code> pada rentang <code>[-100, 900]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Koordinat Normalisasi (NDC) dan Kemandirian Resolusi; tidak mengulang 2.A, menyerahkan kelanjutan ke 2.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.A (Koordinat Cartesian (Y-up) vs Screen Space (Y-down)); menopang 2.C (Transformasi Window-to-Viewport).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memetakan sumbu X dan Y memakai rentang tak proporsional jika ingin mempertahankan bentuk persegi. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Transformasi Window-to-Viewport</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan rumus skala serta translasi window-to-viewport termasuk penanganan letterbox. Pemetaan afin dari area persegi panjang dunia (world window) ke persegi panjang layar (viewport).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio skala horizontal <code>s_x = (v_max - v_min) / (w_max - w_min)</code> mengontrol pembesaran.</li>
    <li>Untuk menjaga aspect ratio, pakai <code>s = min(s_x, s_y)</code> (fit) atau <code>s = max(s_x, s_y)</code> (cover).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x_v = v_xmin + (x_w - w_xmin) × s_x</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan offset pemusatan <code>0,5 × (viewport - scaled_world)</code> saat memakai mode fit/letterbox.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dunia <code>100×100</code> ke viewport <code>400×200</code>: <code>s_x = 4</code>, <code>s_y = 2</code>; mode fit memilih <code>s = 2</code> sehingga gambar menempati <code>200×200 px</code> di tengah dengan margin kiri-kanan <code>100 px</code>. Latihan: Hitung skala fit dari <code>1920×1080</code> ke <code>1280×1024</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Transformasi Window-to-Viewport; tidak mengulang 2.B, menyerahkan kelanjutan ke 2.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.B (Koordinat Normalisasi (NDC) dan Kemandirian Resolusi); menopang 2.D (Pusat Piksel (Half-Pixel Offset) dan Penyelarasan Grid).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membagi dengan nol saat tinggi atau lebar window dunia belum terinisialisasi. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>D. Pusat Piksel (Half-Pixel Offset) dan Penyelarasan Grid</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan offset <code>+0,5</code> untuk merender garis horizontal/vertikal setajam pisau pada Canvas/SVG. Alasan teknis garis tipis 1 px tampak buram ketika ditaruh di koordinat integer tepat di batas piksel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada model pusat piksel <code>(i + 0,5, j + 0,5)</code>, garis selebar <code>1 px</code> di <code>x = 10</code> terbagi dua ke kolom 9 dan 10.</li>
    <li>Menggesernya ke <code>x = 10,5</code> memusatkan cakupan 100% di kolom piksel 10 sehingga tampak tajam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah garis ganjil tajam: <code>coord_tajam = floor(coord) + 0,5</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koordinat integer untuk tepi kotak fill (rect), dan offset <code>+0,5</code> untuk stroke ganjil (<code>1 px, 3 px</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Stroke <code>1 px</code> pada garis vertikal <code>x = 10,0</code> memicu dua piksel masing-masing <code>50%</code> opasitas (abu-abu blur); di <code>x = 10,5</code> tepat satu piksel <code>100%</code> opasitas. Latihan: Di koordinat mana stroke <code>2 px</code> paling tajam?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Pusat Piksel (Half-Pixel Offset) dan Penyelarasan Grid; tidak mengulang 2.C, menyerahkan kelanjutan ke 2.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.C (Transformasi Window-to-Viewport); menopang 2.E (Piksel Logis, Device Pixel Ratio (DPR), dan Layar HiDPI).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menambahkan offset 0,5 pada garis berlebar genap karena justru membuatnya blur di dua piksel tepi. Sumber: <em>W3C HTML5 Canvas 2D Context Specification.</em></p>
  </details>
  <details>
  <summary><h3>E. Piksel Logis, Device Pixel Ratio (DPR), dan Layar HiDPI</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menskalakan backing store kanvas dengan <code>devicePixelRatio</code> tanpa mengacaukan koordinat pointer mouse. Menjaga ukuran fisik UI tetap sama sembari memanfaatkan resolusi tinggi layar Retina/4K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Layar DPR <code>2,0</code> memetakan <code>1×1</code> piksel CSS ke <code>2×2</code> (4) piksel fisik.</li>
    <li>Event mouse/touch tetap dilaporkan dalam piksel logis sehingga harus dikalikan DPR saat membaca piksel raster.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>backing_W = css_W × DPR</code>; lalu panggil <code>ctx.scale(DPR, DPR)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau perubahan DPR ketika jendela aplikasi digeser dari monitor standar ke monitor HiDPI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kanvas CSS <code>800×600</code> pada DPR <code>2,0</code> memakai backing store <code>1600×1200</code> (<code>4×</code> jumlah piksel fisik). Latihan: Hitung dimensi backing store untuk <code>390×844</code> pada DPR <code>3,0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Piksel Logis, Device Pixel Ratio (DPR), dan Layar HiDPI; tidak mengulang 2.D, menyerahkan kelanjutan ke 3.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.D (Pusat Piksel (Half-Pixel Offset) dan Penyelarasan Grid); menopang 3.A (Representasi Titik vs Vektor dan Normalisasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggambar ke kanvas HiDPI tanpa menskalakan backing store karena teks dan ikon akan tampak pecah. Sumber: <em>W3C CSSOM View & Canvas 2D Specification.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Vektor 2D dan Aljabar Linear untuk Grafika</h2></summary>

<p><strong>Catatan:</strong> Membekali pembaca dengan operasi vektor 2D (panjang, normalisasi, dot product, cross/perp product) yang langsung dipakai di transformasi dan clipping.</p>

  <details>
  <summary><h3>A. Representasi Titik vs Vektor dan Normalisasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung panjang Euclidean dan mengubah vektor menjadi vektor satuan untuk arah dan normal garis. Perbedaan semantik antara lokasi posisi (titik) dan arah/perpindahan (vektor).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua titik menghasilkan vektor perpindahan; menambahkan vektor ke titik menghasilkan titik baru.</li>
    <li>Vektor satuan memiliki panjang tepat <code>1</code> sehingga memudahkan proyeksi dan perhitungan sudut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>||v|| = √(x² + y²)</code>; <code>v̂ = v / ||v||</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji <code>||v|| > ε</code> sebelum membagi agar terhindar dari pembagian nol (<code>NaN</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor <code>v = (3, 4)</code> memiliki panjang <code>√(9 + 16) = 5</code> dan normalisasi <code>v̂ = (0,6, 0,8)</code>. Latihan: Normalisasi vektor <code>(5, 12)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Representasi Titik vs Vektor dan Normalisasi; tidak mengulang 2.E, menyerahkan kelanjutan ke 3.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.E (Piksel Logis, Device Pixel Ratio (DPR), dan Layar HiDPI); menopang 3.B (Dot Product untuk Sudut, Proyeksi, dan Uji Hadap).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menjumlahkan dua titik secara langsung tanpa makna kombinasi afin (bobot jumlah = 1). Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>B. Dot Product untuk Sudut, Proyeksi, dan Uji Hadap</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sudut antar garis, proyeksi titik ke segmen, dan uji apakah permukaan menghadap sumber cahaya. Memanfaatkan perkalian titik dua vektor untuk mengukur kemiripan arah dan jarak proyeksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika kedua vektor satuan, <code>û · v̂ = cos θ</code>.</li>
    <li>Tanda dot product cepat membedakan sudut lancip (<code>> 0</code>), tegak lurus (<code>= 0</code>), dan tumpul (<code>< 0</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>u · v = u_x v_x + u_y v_y = ||u|| ||v|| cos θ</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai <code>u · v</code> langsung tanpa memanggil <code>arccos</code> bila hanya butuh membandingkan tanda arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor <code>u = (1, 0)</code> dan <code>v = (0,707, 0,707)</code> memberi <code>u · v = 0,707</code> → sudut <code>45°</code>. Latihan: Hitung dot product <code>(2, -3) · (4, 1)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Dot Product untuk Sudut, Proyeksi, dan Uji Hadap; tidak mengulang 3.A, menyerahkan kelanjutan ke 3.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.A (Representasi Titik vs Vektor dan Normalisasi); menopang 3.C (Perp Dot Product (Cross Product 2D) dan Uji Orientasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai <code>arccos</code> pada nilai sedikit di luar <code>[-1, 1]</code> akibat galat float tanpa di-clamp dulu. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Perp Dot Product (Cross Product 2D) dan Uji Orientasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah suatu titik berada di sebelah kiri, kanan, atau tepat di atas garis berarah. Determinan 2×2 dua vektor untuk mengetahui arah putaran kiri/kanan (CCW/CW) dan luas segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cross product 2D menghasilkan skalar bertanda yang setara dengan komponen Z dari cross product 3D.</li>
    <li>Luas segitiga bertanda adalah tepat setengah dari hasil perp dot product kedua sisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>u × v = u_x v_y - u_y v_x</code>; <code>Luas = 0,5 × |u × v|</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda determinan untuk memastikan urutan vertex poligon seragam (CCW) guna keperluan winding rule.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>u = (4, 0)</code> dan <code>v = (2, 3)</code>, <code>u × v = 4×3 - 0×2 = +12</code> (berlawanan jarum jam), luas segitiga = <code>6</code>. Latihan: Hitung orientasi <code>u = (0, 5)</code> dan <code>v = (3, 0)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Perp Dot Product (Cross Product 2D) dan Uji Orientasi; tidak mengulang 3.B, menyerahkan kelanjutan ke 3.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.B (Dot Product untuk Sudut, Proyeksi, dan Uji Hadap); menopang 3.D (Normal Garis 2D dan Jarak Titik ke Garis).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menguji hasil cross product sama persis dengan <code>0.0</code> pada float; gunakan toleransi kecil <code>ε</code>. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>D. Normal Garis 2D dan Jarak Titik ke Garis</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak tegak lurus terpendek dari titik uji ke garis tak hingga maupun segmen terbatas. Menurunkan vektor tegak lurus garis untuk keperluan offset outline, stroke, dan uji tabrakan 2D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal tegak lurus kiri dari <code>(dx, dy)</code> adalah <code>(-dy, dx)</code> (perlu dinormalisasi untuk jarak sebenarnya).</li>
    <li>Pada segmen terbatas, parameter proyeksi <code>t</code> di-clamp ke <code>[0, 1]</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>d = |n̂ · (P - A)|</code> (dengan <code>n̂</code> normal satuan garis melalui titik <code>A</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan proyeksi segmen saat menghitung distance field (SDF) untuk antialiasing garis dan kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis sumbu X (<code>A = (0,0)</code>, <code>n̂ = (0,1)</code>) memiliki jarak dari titik <code>P = (7, -3)</code> sebesar <code>|-3| = 3</code>. Latihan: Hitung jarak <code>P = (2, 5)</code> ke garis <code>y = 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Normal Garis 2D dan Jarak Titik ke Garis; tidak mengulang 3.C, menyerahkan kelanjutan ke 3.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.C (Perp Dot Product (Cross Product 2D) dan Uji Orientasi); menopang 3.E (Interpolasi Linear (Lerp) dan Koordinat Barisentrik 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa menormalisasi vektor normal jika ingin membaca jarak aktual dalam satuan piksel. Sumber: <em>Akenine-Möller, Haines & Hoffman (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Interpolasi Linear (Lerp) dan Koordinat Barisentrik 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bobot barisentrik <code>(α, β, γ)</code> untuk uji titik-dalam-segitiga dan interpolasi atribut. Teknik mencampur posisi, warna, dan UV secara halus di sepanjang garis maupun di dalam segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik berada di dalam segitiga jika dan hanya jika <code>α ≥ 0, β ≥ 0, γ ≥ 0</code> dengan <code>α + β + γ = 1</code>.</li>
    <li>Lerp bersifat sederhana dan bebas lonjakan di antara dua titik ujung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>lerp(a, b, t) = a + t(b - a) = (1 - t)a + tb</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koordinat barisentrik untuk menggambar segitiga berwarna gradien mulus saat rasterisasi 2D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>t = 0,25</code>, interpolasi antara warna merah <code>(255, 0, 0)</code> dan biru <code>(0, 0, 255)</code> menghasilkan <code>(191,25, 0, 63,75)</code>. Latihan: Hitung <code>lerp(20, 100, 0,6)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Interpolasi Linear (Lerp) dan Koordinat Barisentrik 2D; tidak mengulang 3.D, menyerahkan kelanjutan ke 4.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.D (Normal Garis 2D dan Jarak Titik ke Garis); menopang 4.A (Translasi (Pergeseran) dan Alasan Butuh Koordinat Homogen).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan <code>t</code> keluar dari <code>[0, 1]</code> bila tidak menginginkan ekstrapolasi di luar segmen. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Transformasi Afin 2D: Translasi, Rotasi, Skala, dan Shear</h2></summary>

<p><strong>Catatan:</strong> Membahas bentuk geometris dan aljabar keempat transformasi afin dasar serta koordinat homogen 3×3.</p>

  <details>
  <summary><h3>A. Translasi (Pergeseran) dan Alasan Butuh Koordinat Homogen</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan translasi dalam matriks homogen 3×3 agar seluruh transformasi dapat digabung lewat perkalian matriks. Menggeser titik 2D dengan vektor <code>(t_x, t_y)</code> dan kendala tidak dapat ditulis sebagai matriks 2×2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Translasi menambahkan offset ke tiap koordinat tanpa mengubah ukuran, sudut, atau orientasi objek.</li>
    <li>Dengan menambahkan komponen ketiga <code>w = 1</code> untuk titik dan <code>w = 0</code> untuk vektor, translasi menjadi linier.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>[x', y', 1]^T = T(t_x, t_y) [x, y, 1]^T</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan <code>w = 0</code> untuk vektor arah/normal agar translasi tidak menggeser arah vektor tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggeser titik <code>(3, 5)</code> sebesar <code>(t_x, t_y) = (10, -2)</code> menghasilkan <code>(13, 3)</code>. Latihan: Berapa hasil translasi vektor arah <code>(1, 0, 0)</code> oleh <code>T(10, -2)</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Translasi (Pergeseran) dan Alasan Butuh Koordinat Homogen; tidak mengulang 3.E, menyerahkan kelanjutan ke 4.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.E (Interpolasi Linear (Lerp) dan Koordinat Barisentrik 2D); menopang 4.B (Skala (Scaling) Seragam, Non-Seragam, dan Refleksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengalikan vektor normal dengan <code>w = 1</code> karena offset translasi akan merusak arah normal. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>B. Skala (Scaling) Seragam, Non-Seragam, dan Refleksi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan matriks skala <code>S(s_x, s_y)</code> dan mengantisipasi pembalikan orientasi saat nilai skala negatif. Memperbesar, memperkecil, atau mencerminkan objek terhadap titik asal maupun titik pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala seragam (<code>s_x = s_y</code>) menjaga rasio bentuk; skala non-seragam mengubah sudut dan rasio.</li>
    <li>Nilai negatif (mis. <code>s_x = -1</code>) melakukan pencerminan (flip) dan membalik urutan vertex CCW menjadi CW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x' = s_x · x</code>, <code>y' = s_y · y</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda determinan matriks (<code>s_x · s_y < 0</code>) saat melakukan refleksi agar winding order tidak terbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik <code>(4, 3)</code> diskalakan <code>S(2, 0,5)</code> menjadi <code>(8, 1,5)</code>; refleksi sumbu Y <code>S(-1, 1)</code> menjadi <code>(-4, 3)</code>. Latihan: Hitung hasil <code>S(3, -2)</code> pada <code>(2, 5)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Skala (Scaling) Seragam, Non-Seragam, dan Refleksi; tidak mengulang 4.A, menyerahkan kelanjutan ke 4.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.A (Translasi (Pergeseran) dan Alasan Butuh Koordinat Homogen); menopang 4.C (Rotasi 2D terhadap Titik Asal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan skala non-seragam pada objek lalu lupa mengoreksi arah normal garis. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>C. Rotasi 2D terhadap Titik Asal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutar titik dan vektor secara presisi dengan sudut positif CCW (Y-up) atau CW (Y-down). Penurunan matriks rotasi sudut <code>θ</code> menggunakan identitas trigonometri penjumlahan sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks rotasi bersifat ortogonal: inversnya sama dengan transposenya (<code>R⁻¹ = Rᵀ = R(-θ)</code>).</li>
    <li>Panjang vektor dan sudut antar garis tidak berubah setelah rotasi (transformasi kaku/rigid).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x' = x cos θ - y sin θ</code>; <code>y' = x sin θ + y cos θ</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi derajat ke radian (<code>rad = deg × π / 180</code>) sebelum memanggil fungsi trigonometri bahasa pemrograman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memutar <code>(1, 0)</code> sebesar <code>90°</code> (<code>cos 90° = 0, sin 90° = 1</code>) menghasilkan <code>(0, 1)</code>. Latihan: Putar titik <code>(2, 0)</code> sebesar <code>60°</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Rotasi 2D terhadap Titik Asal; tidak mengulang 4.B, menyerahkan kelanjutan ke 4.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.B (Skala (Scaling) Seragam, Non-Seragam, dan Refleksi); menopang 4.D (Shear (Skew) 2D untuk Efek Miring dan Isometrik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan nilai derajat langsung ke fungsi <code>sin/cos</code> yang menuntut radian. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>D. Shear (Skew) 2D untuk Efek Miring dan Isometrik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan matriks shear horizontal <code>sh_x</code> atau vertikal <code>sh_y</code> untuk tipografi miring dan bayangan 2D. Transformasi geser sejajar sumbu yang mengubah persegi panjang menjadi jajaran genjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Shear mempertahankan luas bangun karena determinan matriks shear tepat bernilai <code>1</code>.</li>
    <li>Banyak dipakai untuk mensimulasikan teks miring (oblique) atau bayangan jatuh datar pada game 2D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x' = x + sh_x · y</code>, <code>y' = y + sh_y · x</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan shear sebelum translasi ke posisi akhir jika ingin titik dasar objek tetap menempel di tempat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persegi ujung <code>(0, 10)</code> diberi shear horizontal <code>sh_x = 0,3</code> bergeser menjadi <code>(3, 10)</code>. Latihan: Hitung sudut kemiringan vertikal untuk <code>sh_x = 1,0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Shear (Skew) 2D untuk Efek Miring dan Isometrik; tidak mengulang 4.C, menyerahkan kelanjutan ke 4.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.C (Rotasi 2D terhadap Titik Asal); menopang 4.E (Matriks Koordinat Homogen 3×3 dan Sifat Afin).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan bingung antara shear horizontal dan rotasi karena shear mendistorsi sudut siku-siku persegi. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Matriks Koordinat Homogen 3×3 dan Sifat Afin</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca baris dan kolom matriks afin 3×3 untuk mengenali vektor basis lokal serta posisi pivot. Menyatukan translasi, rotasi, skala, dan shear ke dalam satu matriks 3×3 tunggal yang efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris terakhir matriks afin 2D selalu <code>[0, 0, 1]</code>; sifat kesejajaran garis selalu dipertahankan.</li>
    <li>Enam angka bebas (<code>a, b, c, d, t_x, t_y</code>) identik dengan format <code>setTransform(a, b, c, d, e, f)</code> di Canvas/SVG.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>[a, c, t_x; b, d, t_y; 0, 0, 1]</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan matriks transformasi tunggal 6-parameter per simpul scene untuk menghemat memori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks identitas memiliki <code>a=1, b=0, c=0, d=1, t_x=0, t_y=0</code>. Latihan: Tulis 6 parameter untuk translasi <code>(50, 20)</code> diikuti skala <code>2×</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Matriks Koordinat Homogen 3×3 dan Sifat Afin; tidak mengulang 4.D, menyerahkan kelanjutan ke 4.F, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.D (Shear (Skew) 2D untuk Efek Miring dan Isometrik); menopang 4.F (Invers Matriks Afin dan Transformasi Vektor Normal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur konvensi kolom-major (OpenGL) dan baris-major tanpa memverifikasi urutan perkalian matriks. Sumber: <em>W3C SVG 2 Specification — Coordinate Systems & Transforms.</em></p>
  </details>
  <details>
  <summary><h3>F. Invers Matriks Afin dan Transformasi Vektor Normal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung invers matriks 3×3 dan menerapkan transpose-invers untuk vektor normal pada skala non-seragam. Mengubah koordinat layar (mis. klik mouse) kembali ke ruang lokal objek serta menjaga tegak lurus normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk menguji apakah klik mouse mengenai tombol yang diputar dan diskalakan, transformasikan klik memakai <code>M⁻¹</code>.</li>
    <li>Vektor normal garis berubah tegak lurus benar jika dikalikan <code>(M_2×2⁻¹)ᵀ</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>det(M_2×2) = ad - bc</code>; jika <code>det = 0</code> matriks singular (tidak punya invers).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jaga <code>|det| > ε</code> sebelum menginvers matriks untuk hit-testing UI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skala <code>(2, 1)</code> memiringkan normal garis diagonal jika langsung dikalikan <code>M</code>; transpose-invers <code>(0,5, 1)</code> menjaga normal tetap tegak lurus garis. Latihan: Hitung determinan <code>a=3, b=1, c=2, d=4</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Invers Matriks Afin dan Transformasi Vektor Normal; tidak mengulang 4.E, menyerahkan kelanjutan ke 5.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.E (Matriks Koordinat Homogen 3×3 dan Sifat Afin); menopang 5.A (Sifat Non-Komutatif Urutan Transformasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengalikan vektor normal dengan matriks skala non-seragam secara langsung. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Komposisi Matriks, Pivot, dan Hierarki Scene Graph</h2></summary>

<p><strong>Catatan:</strong> Membahas urutan perkalian non-komutatif, rotasi/skala terhadap titik sembarang (pivot), dan pohon transformasi UI/game 2D.</p>

  <details>
  <summary><h3>A. Sifat Non-Komutatif Urutan Transformasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi dan memverifikasi urutan perkalian matriks <code>M = M_akhir · ... · M_awal</code>. Mengapa Translasi lalu Rotasi menghasilkan posisi berbeda jauh dibanding Rotasi lalu Translasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada vektor kolom, transformasi paling kanan dieksekusi pertama terhadap titik objek.</li>
    <li>Konvensi standar TRS (Translate × Rotate × Scale) menskalakan dulu, memutar di titik asal, lalu memindahkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>p' = (T · R · S) · p</code> (skala → rotasi → translasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan selalu TRS untuk penempatan sprite dan elemen UI agar perilaku pivot dapat diprediksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik <code>(1, 0)</code> digeser <code>T(5,0)</code> lalu diputar <code>90°</code> berakhir di <code>(0, 6)</code>; tetapi diputar <code>90°</code> dulu lalu digeser <code>T(5,0)</code> berakhir di <code>(5, 1)</code>. Latihan: Uji urutan terbalik pada titik <code>(2, 0)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Sifat Non-Komutatif Urutan Transformasi; tidak mengulang 4.F, menyerahkan kelanjutan ke 5.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.F (Invers Matriks Afin dan Transformasi Vektor Normal); menopang 5.B (Transformasi terhadap Titik Pivot Sembarang).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menukar urutan T dan R saat memutar objek yang berada jauh dari titik asal. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>B. Transformasi terhadap Titik Pivot Sembarang</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun rangkaian <code>T(pivot) · R(θ) · T(-pivot)</code> untuk memutar objek di tempat. Memutar atau menskalakan kartu/sprite tepat di pusatnya atau di engsel pintu, bukan di sudut kiri-atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah inti: geser pivot ke titik asal, lakukan rotasi/skala, lalu kembalikan pivot ke posisi semula.</li>
    <li>Menentukan anchor point <code>(0,5, 0,5)</code> menaruh pivot tepat di tengah elemen UI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>M_pivot = T(p_x, p_y) · R(θ) · T(-p_x, -p_y)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan nilai anchor/origin pada struktur komponen sprite agar pembaruan ukuran tidak menggeser pivot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persegi berpusat di <code>(100, 100)</code> diputar <code>90°</code> di pusatnya menggeser sudut <code>(150, 100)</code> menjadi <code>(100, 150)</code>. Latihan: Hitung posisi sudut <code>(120, 100)</code> setelah rotasi <code>180°</code> di pivot <code>(100, 100)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Transformasi terhadap Titik Pivot Sembarang; tidak mengulang 5.A, menyerahkan kelanjutan ke 5.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.A (Sifat Non-Komutatif Urutan Transformasi); menopang 5.C (Hierarki Transformasi (Parent–Child) dan Scene Graph).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan langsung memanggil rotate tanpa menggeser pusat objek ke asal terlebih dahulu. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>C. Hierarki Transformasi (Parent–Child) dan Scene Graph</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung matriks dunia tiap node lewat rekursi traversal pohon dari akar (root) ke daun. Menghubungkan node induk dan anak sehingga pergerakan lengan otomatis membawa tangan dan pedang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks lokal anak bersifat relatif terhadap sistem koordinat induknya.</li>
    <li>Pohon scene graph sangat efisien di UI (panel → tombol → teks) maupun karakter bersegmen 2D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>M_world(child) = M_world(parent) × M_local(child)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai node yang berubah dengan dirty flag sehingga matriks dunia hanya dihitung ulang bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induk bergeser <code>(100, 50)</code> dan anak memiliki posisi lokal <code>(20, 10)</code> → posisi dunia anak <code>(120, 60)</code>. Latihan: Tentukan posisi dunia cucu jika lokalnya <code>(0, 15)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Hierarki Transformasi (Parent–Child) dan Scene Graph; tidak mengulang 5.B, menyerahkan kelanjutan ke 5.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.B (Transformasi terhadap Titik Pivot Sembarang); menopang 5.D (Transform Stack (Save/Restore) pada Canvas 2D & SVG).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpan hanya posisi dunia lalu menghitung ulang posisi relatif tiap frame karena memicu drift float. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>D. Transform Stack (Save/Restore) pada Canvas 2D & SVG</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai pasangan <code>save()/restore()</code> (Canvas) atau grup <code>&lt;g transform&gt;</code> (SVG) secara disiplin. Pola eksekusi state mesin untuk menerapkan transformasi bersarang tanpa mengotori elemen berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap <code>save()</code> mendorong salinan matriks saat ini ke tumpukan (stack); <code>restore()</code> mengembalikannya.</li>
    <li>Kedalaman stack yang tidak seimbang menyebabkan kebocoran transformasi ke seluruh gambar berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian disiplin: jumlah <code>save()</code> harus tepat sama dengan jumlah <code>restore()</code> di setiap fungsi render.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan blok try/finally atau RAII wrapper saat melakukan save/restore di kode produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggambar <code>4</code> roda mobil memakai 4 pasang <code>save → translate → rotate → draw → restore</code> menjaga bodi mobil tetap tegak. Latihan: Apa akibat jika satu <code>restore()</code> terlewat dalam loop 60 FPS?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Transform Stack (Save/Restore) pada Canvas 2D & SVG; tidak mengulang 5.C, menyerahkan kelanjutan ke 5.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.C (Hierarki Transformasi (Parent–Child) dan Scene Graph); menopang 5.E (Kamera 2D (View Matrix) untuk Pan, Zoom, dan Screen Shake).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menumpuk transformasi kumulatif di dalam loop frame tanpa mereset atau memulihkan state stack. Sumber: <em>W3C HTML5 Canvas 2D Context Specification.</em></p>
  </details>
  <details>
  <summary><h3>E. Kamera 2D (View Matrix) untuk Pan, Zoom, dan Screen Shake</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun matriks View 2D dan menghitung inversnya untuk picking/klik layar di dalam game 2D. Mewujudkan efek kamera bergerak dengan memindahkan seluruh dunia secara berlawanan arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggeser kamera ke kanan sebesar <code>+100 px</code> sama dengan menggeser semua objek dunia ke kiri <code>-100 px</code>.</li>
    <li>Zoom ke posisi kursor mouse memakai pola pivot yang sama seperti rotasi terhadap titik sembarang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>V = T(viewport/2) · S(zoom) · R(-cam_rot) · T(-cam_x, -cam_y)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi nilai <code>zoom</code> minimum/maksimum (mis. <code>0,25–4,0</code>) agar koordinat tidak meledak atau menjadi singular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kamera di <code>(200, 100)</code> dengan zoom <code>2×</code> dan viewport <code>800×600</code> (pusat <code>400, 300</code>) memetakan objek di <code>(200, 100)</code> tepat ke pusat layar <code>(400, 300)</code>. Latihan: Hitung posisi layar objek di <code>(250, 100)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Kamera 2D (View Matrix) untuk Pan, Zoom, dan Screen Shake; tidak mengulang 5.D, menyerahkan kelanjutan ke 6.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.D (Transform Stack (Save/Restore) pada Canvas 2D & SVG); menopang 6.A (Algoritma DDA (Digital Differential Analyzer) untuk Garis).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa menggunakan <code>V⁻¹</code> saat menerjemahkan koordinat klik mouse kembali ke koordinat dunia game. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Rasterisasi Garis dan Lingkaran</h2></summary>

<p><strong>Catatan:</strong> Membedah algoritma klasik konversi bentuk matematis kontinu ke piksel diskrit: DDA, Bresenham garis, dan Midpoint lingkaran.</p>

  <details>
  <summary><h3>A. Algoritma DDA (Digital Differential Analyzer) untuk Garis</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung step, increment <code>dx/steps</code> dan <code>dy/steps</code>, lalu membulatkan ke piksel terdekat. Pendekatan rasterisasi garis paling intuitif dengan menambah langkah floating-point konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah langkah dipilih dari nilai terbesar antara <code>|Δx|</code> dan <code>|Δy|</code> agar garis tidak terputus.</li>
    <li>Mudah ditulis namun lebih lambat di perangkat keras lama karena operasi pembulatan dan float tiap piksel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>steps = max(|x_2 - x_1|, |y_2 - y_1|)</code>; <code>x_inc = Δx / steps</code>, <code>y_inc = Δy / steps</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tangani kasus titik awal sama dengan titik akhir (<code>steps = 0</code>) dengan menggambar satu piksel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis dari <code>(0, 0)</code> ke <code>(4, 2)</code> memiliki <code>steps = 4</code>, <code>x_inc = 1</code>, <code>y_inc = 0,5</code> → piksel <code>(0,0), (1,1), (2,1), (3,2), (4,2)</code>. Latihan: Tuliskan 4 titik pertama garis <code>(0,0) → (6,3)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma DDA (Digital Differential Analyzer) untuk Garis; tidak mengulang 5.E, menyerahkan kelanjutan ke 6.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.E (Kamera 2D (View Matrix) untuk Pan, Zoom, dan Screen Shake); menopang 6.B (Algoritma Garis Bresenham (Integer Murni)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membagi <code>Δy/Δx</code> pada garis vertikal (<code>Δx = 0</code>) karena memicu pembagian nol. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>B. Algoritma Garis Bresenham (Integer Murni)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan variabel keputusan <code>p_k</code> untuk memilih piksel timur (E) atau timur-laut (NE) di oktan pertama. Rasterisasi garis ultra-cepat tanpa satu pun pembagian atau floating-point di dalam loop utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan hanya menguji tanda integer <code>p_k < 0</code> sehingga hemat siklus CPU di mikrokontroler dan GPU.</li>
    <li>Dengan pertukaran sumbu dan tanda langkah, satu loop Bresenham menangani seluruh 8 oktan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Oktan 1 (<code>0 ≤ m ≤ 1</code>): <code>p_0 = 2Δy - Δx</code>; jika <code>p < 0</code> tambah <code>2Δy</code>, else naikkan <code>y</code> & tambah <code>2(Δy - Δx)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji implementasi pada garis horizontal, vertikal, diagonal 45°, dan kedua arah terbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis <code>(0, 0) → (5, 2)</code> (<code>Δx=5, Δy=2</code>): <code>p_0 = 4-5 = -1</code> → <code>(1,0)</code>, <code>p_1 = -1+4 = 3</code> → <code>(2,1)</code>, <code>p_2 = 3-6 = -3</code> → <code>(3,1)</code>. Latihan: Lanjutkan hingga <code>x = 5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma Garis Bresenham (Integer Murni); tidak mengulang 6.A, menyerahkan kelanjutan ke 6.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.A (Algoritma DDA (Digital Differential Analyzer) untuk Garis); menopang 6.C (Algoritma Midpoint Lingkaran dan Simetri 8-Oktan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa menginisialisasi kondisi oktan bila kemiringan <code>|m| > 1</code> (swap peran X dan Y). Sumber: <em>Bresenham (1965), Algorithm for Computer Control of a Digital Plotter.</em></p>
  </details>
  <details>
  <summary><h3>C. Algoritma Midpoint Lingkaran dan Simetri 8-Oktan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan parameter keputusan integer <code>d</code> untuk menentukan titik tengah berada di dalam atau luar lingkaran. Memanfaatkan sifat simetri lingkaran untuk menghitung hanya 1/8 keliling lalu mencerminkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap satu titik <code>(x, y)</code> pada oktan pertama menghasilkan 8 piksel sekaligus lewat simetri tanda dan tukar sumbu.</li>
    <li>Menghemat <code>87,5%</code> komputasi dibanding mengevaluasi keliling penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>d_0 = 1 - r</code>; jika <code>d < 0</code>: <code>d += 2x + 3</code>; else <code>y -= 1, d += 2(x - y) + 5</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan titik duplikat pada sumbu (<code>x = 0</code> atau <code>x = y</code>) tidak ditimpa dua kali saat menggunakan mode alpha blend.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>r = 5</code>, mulai di <code>(0, 5)</code> dengan <code>d_0 = 1 - 5 = -4</code> (< 0) → titik berikut <code>(1, 5)</code> dengan <code>d_1 = -4 + 2(0) + 3 = -1</code>. Latihan: Hitung titik ke-3 dan <code>d_2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma Midpoint Lingkaran dan Simetri 8-Oktan; tidak mengulang 6.B, menyerahkan kelanjutan ke 6.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.B (Algoritma Garis Bresenham (Integer Murni)); menopang 6.D (Algoritma Midpoint Elips (2 Region)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai fungsi <code>sqrt</code> di setiap iterasi X karena lambat dan memicu celah di sisi curam lingkaran. Sumber: <em>Foley et al. (1995), Computer Graphics: Principles and Practice, ed. 2.</em></p>
  </details>
  <details>
  <summary><h3>D. Algoritma Midpoint Elips (2 Region)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan syarat pindah dari Region 1 (<code>|dy/dx| < 1</code>) ke Region 2 (<code>|dy/dx| ≥ 1</code>). Ekstensi metode titik tengah ke elips dengan memecah kuadran pertama menjadi dua wilayah kemiringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elips hanya memiliki simetri 4-kuadran, bukan 8-oktan seperti lingkaran.</li>
    <li>Transisi region terjadi saat <code>2 r_y² x ≥ 2 r_x² y</code> agar tidak ada piksel renggang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan implisit: <code>f(x, y) = r_y² x² + r_x² y² - r_x² r_y²</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tipe integer 64-bit saat jari-jari besar agar hasil perkalian kuadrat <code>r_x² r_y²</code> tidak overflow.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips <code>r_x = 10, r_y = 6</code> mulai di <code>(0, 6)</code>; batas Region 1 terjadi ketika <code>2(36)x ≥ 2(100)y</code> atau <code>72x ≥ 200y</code>. Latihan: Hitung nilai <code>x</code> minimal saat <code>y = 3</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma Midpoint Elips (2 Region); tidak mengulang 6.C, menyerahkan kelanjutan ke 6.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.C (Algoritma Midpoint Lingkaran dan Simetri 8-Oktan); menopang 6.E (Ketebalan Garis (Line Width), Line Cap, dan Line Join).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melewatkan batas pindah Region 1 ke 2 karena sisi vertikal elips akan tampak putus-putus. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Ketebalan Garis (Line Width), Line Cap, dan Line Join</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih gaya ujung (butt, round, square) dan sambungan sudut (miter, bevel, round) sesuai standar vektor. Mengubah segmen tipis 1 px menjadi poligon pita tebal dengan ujung dan sudut yang rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Miter limit mencegah sudut sangat lancip membentuk duri panjang yang memanjang ke luar kanvas.</li>
    <li>Pola polyline modern mengonversi garis tebal menjadi triangle strip menggunakan normal satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio miter: <code>miter_length / stroke_width = 1 / sin(θ / 2)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan miter limit standar (umumnya <code>4,0</code>) agar sambungan otomatis jatuh ke bevel saat sudut terlalu tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sudut sambungan <code>θ = 30°</code> menghasilkan rasio miter <code>1 / sin(15°) ≈ 3,86</code> (masih di bawah limit <code>4,0</code>). Latihan: Hitung rasio miter untuk sudut tajam <code>10°</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Ketebalan Garis (Line Width), Line Cap, dan Line Join; tidak mengulang 6.D, menyerahkan kelanjutan ke 7.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.D (Algoritma Midpoint Elips (2 Region)); menopang 7.A (Rasterisasi Scan-Line dengan Edge Table (ET & AET)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan garis berujung butt tumpang tindih tanpa join pada polyline tebal karena muncul celah segitiga. Sumber: <em>W3C SVG 2 Specification — Stroke Properties.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengisian Poligon (Polygon Fill) dan Aturan Winding</h2></summary>

<p><strong>Catatan:</strong> Membahas rasterisasi area tertutup melalui scan-line, edge table, flood fill, serta penentuan bagian dalam poligon kompleks (even-odd vs nonzero).</p>

  <details>
  <summary><h3>A. Rasterisasi Scan-Line dengan Edge Table (ET & AET)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelola Active Edge Table (AET) untuk memperbarui koordinat <code>x</code> perpotongan memakai kemiringan terbalik <code>1/m</code>. Pengisian poligon cepat baris demi baris dengan mengurutkan perpotongan sisi secara inkremental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi horizontal diabaikan karena tidak membentuk pasangan batas kiri-kanan antar baris.</li>
    <li>Aturan setengah-terbuka (<code>y_min ≤ y < y_max</code>) mencegah titik puncak bersama dihitung ganda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembaruan inkremental: <code>x_(k+1) = x_k + (1 / m)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus sisi dari AET segera saat <code>y == y_max</code> agar batas atas segitiga tetap tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sisi dari <code>(2, 2)</code> ke <code>(6, 10)</code> memiliki <code>1/m = (6-2)/(10-2) = 0,5</code>; setiap naik 1 baris <code>y</code>, <code>x</code> bertambah <code>0,5</code>. Latihan: Tentukan nilai <code>x</code> pada <code>y = 5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Rasterisasi Scan-Line dengan Edge Table (ET & AET); tidak mengulang 6.E, menyerahkan kelanjutan ke 7.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.E (Ketebalan Garis (Line Width), Line Cap, dan Line Join); menopang 7.B (Aturan Even-Odd vs Nonzero Winding Rule).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menghitung titik puncak bersama dua kali karena membuat sisa baris terbalik (diisi jadi kosong). Sumber: <em>Foley et al. (1995), Computer Graphics: Principles and Practice, ed. 2.</em></p>
  </details>
  <details>
  <summary><h3>B. Aturan Even-Odd vs Nonzero Winding Rule</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih fill rule tepat saat menggambar ikon donat, bintang lima, dan glif tipografi. Dua standar industri untuk menentukan titik berada di dalam atau di luar poligon berlubang/berpotongan sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Even-Odd menghitung jumlah potongan sinar uji: ganjil = di dalam, genap = di luar.</li>
    <li>Nonzero menjumlah arah lintas (<code>+1</code> naik, <code>-1</code> turun): selain nol = di dalam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bintang 5 klasik (pentagram): tengah terisi penuh pada Nonzero, tetapi berlubang pada Even-Odd.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Nonzero untuk ikon/huruf dengan arah kontur terbalik (luar CCW, lubang CW) agar konsisten di font engine.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua persegi konsentris searah jarum jam sama-sama mengisi tengah pada Nonzero (winding = <code>+2</code>), namun membentuk bingkai berlubang pada Even-Odd (<code>2</code> genap). Latihan: Sebutkan arah kontur lubang agar berlubang di Nonzero.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Aturan Even-Odd vs Nonzero Winding Rule; tidak mengulang 7.A, menyerahkan kelanjutan ke 7.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.A (Rasterisasi Scan-Line dengan Edge Table (ET & AET)); menopang 7.C (Boundary Fill dan Flood Fill Berbasis Queue (Non-Rekursif)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengandalkan fill default tanpa memeriksa fill-rule saat mengimpor path SVG kompleks. Sumber: <em>W3C SVG 2 Specification — Fill Properties.</em></p>
  </details>
  <details>
  <summary><h3>C. Boundary Fill dan Flood Fill Berbasis Queue (Non-Rekursif)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan konektivitas 4-arah vs 8-arah dan mengganti rekursi naif dengan stack/queue eksplisit. Algoritma pengisian area piksel bertetangga (alat ember cat) beserta mitigasi stack overflow.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konektivitas 4-arah gagal menyeberang celah diagonal; 8-arah mampu menembus batas tipis diagonal.</li>
    <li>Rekursi dalam pada gambar <code>1024×1024</code> cepat menghabiskan call stack CPU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur BFS (queue) atau scan-line flood fill memproses rentang horizontal penuh dalam satu iterasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan toleransi warna (Euclidean RGB delta) ketika menerapkan flood fill pada gambar ber-antialiasing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengisi kotak <code>500×500</code> membutuhkan <code>250.000</code> piksel; rekursi naif dapat melebihi batas stack Python default (<code>1.000</code> frame). Latihan: Sebutkan 2 keunggulan scan-line flood fill.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Boundary Fill dan Flood Fill Berbasis Queue (Non-Rekursif); tidak mengulang 7.B, menyerahkan kelanjutan ke 7.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.B (Aturan Even-Odd vs Nonzero Winding Rule); menopang 7.D (Konvensi Top-Left Fill Rule untuk Segitiga Berdampingan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan flood fill rekursif di aplikasi produksi pengguna pada gambar beresolusi layar penuh. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>D. Konvensi Top-Left Fill Rule untuk Segitiga Berdampingan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria tepi atas (horizontal ke kanan/kiri) dan tepi kiri saat merasterisasi mesh segitiga 2D. Aturan perangkat keras GPU agar dua segitiga yang berbagi sisi tidak meninggalkan celah atau double-draw.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika tepi bersama digambar kedua segitiga, mode semi-transparan akan tampak memiliki garis ganda gelap.</li>
    <li>Top-Left Rule memastikan setiap piksel tepat di sisi bersama hanya dimiliki tepat satu segitiga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Piksel tepat pada tepi digambar hanya jika tepi tersebut termasuk <code>top edge</code> atau <code>left edge</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan konsisten di seluruh segitiga mesh agar tekstur sprite atau gradien bebas garis sambungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua segitiga persegi <code>10×10</code> berbagi diagonal; tanpa top-left rule, <code>10</code> piksel diagonal tergambar dua kali dan tampak 2× lebih pekat saat alfa <code>0,5</code>. Latihan: Mengapa celah 1 px muncul di layar bila aturan ini diabaikan?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Konvensi Top-Left Fill Rule untuk Segitiga Berdampingan; tidak mengulang 7.C, menyerahkan kelanjutan ke 7.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.C (Boundary Fill dan Flood Fill Berbasis Queue (Non-Rekursif)); menopang 7.E (Triangulasi Poligon 2D (Ear Clipping)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa konsistensi winding CCW saat membangun triangle strip di GPU. Sumber: <em>Akenine-Möller, Haines & Hoffman (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Triangulasi Poligon 2D (Ear Clipping)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami syarat suatu vertex membentuk 'telinga' (ear) valid dan kompleksitasnya. Memecah poligon sembarang (termasuk cekung) menjadi kumpulan segitiga agar dapat digambar GPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Poligon sederhana <code>n</code> sisi selalu dapat dipecah tepat menjadi <code>n - 2</code> segitiga.</li>
    <li>Vertex membentuk ear bila sudut dalamnya cembung dan tidak ada vertex lain di dalam segitiga telinga tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah segitiga keluaran: <code>N_tri = n - 2</code> (kompleksitas naif <code>O(n²)</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan titik kolinear atau duplikat berjarak 0 sebelum menjalankan algoritma ear clipping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poligon huruf L berjumlah <code>8</code> vertex selalu dipecah menjadi <code>8 - 2 = 6</code> segitiga tanpa tumpang tindih. Latihan: Berapa segitiga hasil triangulasi heksagon 6 sisi?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Triangulasi Poligon 2D (Ear Clipping); tidak mengulang 7.D, menyerahkan kelanjutan ke 8.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.D (Konvensi Top-Left Fill Rule untuk Segitiga Berdampingan); menopang 8.A (Algoritma Cohen-Sutherland dengan Region Outcodes).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menjalankan ear clipping langsung pada poligon berpotongan sendiri tanpa memecah perpotongan terlebih dulu. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Clipping 2D: Garis, Poligon, dan Scissor Rect</h2></summary>

<p><strong>Catatan:</strong> Memotong geometri di luar batas viewport secara cepat sebelum rasterisasi menggunakan Cohen-Sutherland, Liang-Barsky, dan Sutherland-Hodgman.</p>

  <details>
  <summary><h3>A. Algoritma Cohen-Sutherland dengan Region Outcodes</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan trivial accept, trivial reject, dan pemotongan iteratif terhadap batas jendela persegi. Memanfaatkan bitmask 4-bit (Top, Bottom, Right, Left) untuk menerima atau menolak garis dalam hitungan bit-op.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Outcode <code>0000</code> berarti titik berada di dalam jendela; <code>(code1 | code2) == 0</code> → trivial accept.</li>
    <li>Jika <code>(code1 & code2) != 0</code>, kedua ujung berada di sisi luar sama → trivial reject instan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit outcode: <code>Top=1000 (8), Bottom=0100 (4), Right=0010 (2), Left=0001 (1)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan Cohen-Sutherland pada adegan padat garis di mana mayoritas segmen sepenuhnya di dalam atau di luar layar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>code1 = 1001</code> (kiri-atas) dan <code>code2 = 1000</code> (atas), maka <code>code1 & code2 = 1000 ≠ 0</code> → langsung ditolak tanpa hitung potong. Latihan: Evaluasi <code>code1 = 0100</code> dan <code>code2 = 0010</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma Cohen-Sutherland dengan Region Outcodes; tidak mengulang 7.E, menyerahkan kelanjutan ke 8.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.E (Triangulasi Poligon 2D (Ear Clipping)); menopang 8.B (Algoritma Liang-Barsky (Parametrik)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memperbarui outcode titik potong pada setiap iterasi loop. Sumber: <em>Foley et al. (1995), Computer Graphics: Principles and Practice, ed. 2.</em></p>
  </details>
  <details>
  <summary><h3>B. Algoritma Liang-Barsky (Parametrik)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi ketidaksamaan <code>u · p_k ≤ q_k</code> untuk menyempitkan rentang parameter <code>[u_1, u_2]</code>. Pemotongan garis parametrik lebih efisien dibanding Cohen-Sutherland karena minim iterasi potong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen garis ditulis <code>P(u) = P_0 + u(P_1 - P_0)</code> untuk <code>u ∈ [0, 1]</code>.</li>
    <li>Hanya memerlukan maksimal 4 uji ketidaksamaan dan satu perhitungan titik akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>p_k < 0</code> menaikkan batas masuk <code>u_1 = max(u_1, q_k / p_k)</code>; <code>p_k > 0</code> menurunkan batas keluar <code>u_2 = min(u_2, q_k / p_k)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tangani kasus garis sejajar batas (<code>p_k == 0</code>) dengan menolak garis jika <code>q_k < 0</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hasil uji memberi <code>u_1 = 0,2</code> dan <code>u_2 = 0,7</code>, garis dipotong ke segmen <code>P(0,2)</code> hingga <code>P(0,7)</code> (<code>50%</code> panjang awal). Latihan: Apa artinya jika <code>u_1 > u_2</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma Liang-Barsky (Parametrik); tidak mengulang 8.A, menyerahkan kelanjutan ke 8.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.A (Algoritma Cohen-Sutherland dengan Region Outcodes); menopang 8.C (Clipping Poligon Sutherland-Hodgman).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membagi <code>q_k / p_k</code> sebelum memastikan <code>p_k ≠ 0</code>. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Clipping Poligon Sutherland-Hodgman</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan 4 kasus aturan sambungan vertex (in-in, in-out, out-out, out-in) di tiap tahap tepi. Memotong seluruh poligon cembung atau cekung secara berurutan terhadap empat tepi jendela.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap tahap menerima daftar vertex dari tepi sebelumnya dan mengeluarkan daftar vertex baru.</li>
    <li>Sangat rapi untuk diimplementasikan sebagai pipeline 4 tahap (Left → Right → Bottom → Top).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>4 kasus transisi <code>(S → P)</code>: In→In simpan <code>P</code>; In→Out simpan potong; Out→Out buang; Out→In simpan potong lalu <code>P</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waspadai kasus poligon cekung yang terbelah menjadi dua area karena menghasilkan garis penghubung tipis di tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memotong satu segitiga dengan sudut mencuat melewati tepi kanan sering mengubahnya menjadi segiempat (<code>4</code> vertex). Latihan: Berapa maksimal vertex hasil potong poligon <code>n</code> sisi oleh persegi?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Clipping Poligon Sutherland-Hodgman; tidak mengulang 8.B, menyerahkan kelanjutan ke 8.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.B (Algoritma Liang-Barsky (Parametrik)); menopang 8.D (Clip Path Sembarang vs Scissor Rect Berbasis Hardware).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melewatkan kasus Out→In yang harus mengeluarkan dua titik (titik potong terlebih dahulu, lalu <code>P</code>). Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>D. Clip Path Sembarang vs Scissor Rect Berbasis Hardware</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai Scissor Test untuk kontainer scroll UI dan Stencil/Alpha Mask untuk sudut melengkung. Perbedaan kecepatan antara pemotongan persegi panjang sejajar sumbu GPU dan masker bentuk bebas (rounded rect/lingkaran).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Scissor Rect dieksekusi gratis di tahap rasterisasi GPU tanpa menulis memori tambahan.</li>
    <li>Masking bentuk bebas membutuhkan pass stencil buffer atau alpha mask terpisah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah UI cepat: gunakan Scissor Rect untuk 90% panel/tabel gulir biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu simpan dan pulihkan rectangle scissor lama saat menggambar komponen UI bersarang (irisan rect).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontainer induk <code>[0,0,400,300]</code> dan anak <code>[200,100,500,400]</code> menghasilkan scissor aktif berupa irisan <code>[200,100,400,300]</code>. Latihan: Hitung irisan <code>[10,10,100,100]</code> dan <code>[120,20,200,80]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Clip Path Sembarang vs Scissor Rect Berbasis Hardware; tidak mengulang 8.C, menyerahkan kelanjutan ke 8.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.C (Clipping Poligon Sutherland-Hodgman); menopang 8.E (Hit-Testing dan Bounding Box (AABB) untuk Pra-Clipping).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengganti scissor rect anak langsung tanpa mengirisnya terhadap rect induk (membuat elemen bocor keluar). Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Hit-Testing dan Bounding Box (AABB) untuk Pra-Clipping</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis uji tumpang tindih AABB-ke-AABB yang sangat ringan untuk culling ribuan elemen peta atau game 2D. Menggunakan Axis-Aligned Bounding Box untuk membuang objek di luar layar sebelum menjalankan algoritma potong mahal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji irisan AABB hanya memerlukan 4 perbandingan skalar tanpa perkalian atau akar kuadrat.</li>
    <li>Berguna baik untuk pra-clipping grafis maupun deteksi klik/tabrakan UI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beririsan jika: <code>a.minX ≤ b.maxX && a.maxX ≥ b.minX && a.minY ≤ b.maxY && a.maxY ≥ b.minY</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dan cache AABB objek setiap kali posisi/transformasinya berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta berisi <code>5.000</code> ikon kota; uji AABB terhadap kamera membuang <code>4.850</code> ikon dalam < <code>0,1 ms</code>. Latihan: Uji apakah <code>[0,0,10,10]</code> beririsan dengan <code>[12,5,20,15]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Hit-Testing dan Bounding Box (AABB) untuk Pra-Clipping; tidak mengulang 8.D, menyerahkan kelanjutan ke 9.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.D (Clip Path Sembarang vs Scissor Rect Berbasis Hardware); menopang 9.A (Akar Terjadinya Aliasing: Jaggies, Moire, dan Shimmering).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai AABB tanpa mengupdate batasnya setelah objek diputar 45° (kotak harus diperluas). Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teori Sampling, Aliasing, dan Rekonstruksi</h2></summary>

<p><strong>Catatan:</strong> Membedah akar matematis efek tangga (jaggies), teorema Nyquist-Shannon, serta konsep pre-filtering dan kernel rekonstruksi.</p>

  <details>
  <summary><h3>A. Akar Terjadinya Aliasing: Jaggies, Moire, dan Shimmering</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali tiga gejala utama aliasing di grafika 2D: tepi bergerigi, pola moire pada kisi, dan kedipan animasi. Mengapa sinyal frekuensi tinggi yang disampling terlalu jarang menyamar menjadi pola palsu frekuensi rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tepi poligon tajam secara matematis mengandung frekuensi spektrum tak terbatas.</li>
    <li>Aliasing spasial tampak sebagai jaggies pada garis miring; aliasing temporal tampak sebagai roda berputar mundur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi Nyquist: <code>f_max ≤ f_s / 2</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan antara aliasing tepi geometri (perlu AA/SDF) dan aliasing tekstur/skala kecil (perlu mipmap/filtering).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pola garis hitam-putih bergantian selebar <code>0,5 px</code> (frekuensi <code>1 siklus/px</code>) melebihi batas Nyquist kisi layar <code>0,5 siklus/px</code> sehingga tampak abu-abu berkedip. Latihan: Hitung batas Nyquist untuk laju sampel <code>60 Hz</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Akar Terjadinya Aliasing: Jaggies, Moire, dan Shimmering; tidak mengulang 8.E, menyerahkan kelanjutan ke 9.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.E (Hit-Testing dan Bounding Box (AABB) untuk Pra-Clipping); menopang 9.B (Konvolusi dan Filter Kernel 2D (Box, Tent, Gaussian, Mitchell)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencoba menghilangkan moire dengan menaikkan resolusi monitor sedikit saja tanpa melakukan pre-filtering sinyal. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>B. Konvolusi dan Filter Kernel 2D (Box, Tent, Gaussian, Mitchell)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ketajaman vs risiko ringing antar kernel rekonstruksi gambar 2D. Cara kerja rata-rata berbobot tetangga piksel untuk menghaluskan tepi dan memperkecil gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Box filter cepat tetapi kurang halus; Tent (bilinear) lebih halus namun sedikit mengaburkan detail.</li>
    <li>Mitchell-Netravali dan Lanczos memberi ketajaman sangat baik pada downsampling foto maupun UI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi bobot kernel: <code>Σ w_i = 1,0</code> agar kecerahan keseluruhan gambar tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan filter separable (pass horizontal lalu vertikal) untuk menekan biaya komputasi 2D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kernel Gaussian 1D ukuran <code>5</code> diikuti vertikal hanya butuh <code>5 + 5 = 10</code> perkalian/piksel dibanding kernel 2D langsung <code>5 × 5 = 25</code> perkalian (hemat <code>60%</code>). Latihan: Hitung penghematan pada kernel ukuran <code>9</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Konvolusi dan Filter Kernel 2D (Box, Tent, Gaussian, Mitchell); tidak mengulang 9.A, menyerahkan kelanjutan ke 9.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.A (Akar Terjadinya Aliasing: Jaggies, Moire, dan Shimmering); menopang 9.C (Bilinear vs Bicubic Interpolation pada Resampling Gambar).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa menormalisasi bobot kernel agar area putih tidak menjadi redup atau terbakar. Sumber: <em>Heckbert (1989), Fundamentals of Texture Mapping and Image Warping.</em></p>
  </details>
  <details>
  <summary><h3>C. Bilinear vs Bicubic Interpolation pada Resampling Gambar</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bobot bilinear dari jarak fraksional <code>(u, v)</code> empat piksel tetangga terdekat. Membandingkan kecepatan dan mutu interpolasi piksel saat gambar diperbesar atau diputar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nearest-neighbor menghasilkan gaya pixel-art tajam; bilinear menginterpolasi <code>2×2</code> piksel tetangga.</li>
    <li>Bicubic mengevaluasi <code>4×4 = 16</code> piksel tetangga sehingga tepi kurva lebih halus saat upscaling foto.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>p = (1-u)(1-v)p_00 + u(1-v)p_10 + (1-u)vp_01 + uvp_11</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Nearest-neighbor khusus untuk pixel art, dan bilinear/bicubic untuk foto serta sprite HD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <code>u = 0,5, v = 0,5</code> dan keempat piksel bernilai <code>(0, 100, 100, 200)</code>, hasil bilinear = <code>0,25×(0+100+100+200) = 100</code>. Latihan: Hitung nilai jika <code>u = 0,25, v = 0,0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Bilinear vs Bicubic Interpolation pada Resampling Gambar; tidak mengulang 9.B, menyerahkan kelanjutan ke 9.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.B (Konvolusi dan Filter Kernel 2D (Box, Tent, Gaussian, Mitchell)); menopang 9.D (Mipmapping untuk Mencegah Shimmering saat Pengecilan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menerapkan blur bilinear pada sprite pixel-art retro yang sengaja didesain tajam berkotak. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>D. Mipmapping untuk Mencegah Shimmering saat Pengecilan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tingkat mipmap berdasarkan laju perubahan koordinat UV layar serta menghitung overhead memori. Menyimpan piramida versi kecil gambar (1/2, 1/4, 1/8) agar tekstur jauh tidak mengalami aliasing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat sprite <code>512×512</code> ditampilkan sebesar <code>32×32 px</code>, satu piksel layar mencakup <code>256</code> texel sekaligus.</li>
    <li>Mipmap level 4 (<code>32×32</code>) sudah merata-ratakan texel tersebut lebih awal sehingga gambar stabil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Level mipmap ideal: <code>LOD = log₂(skala_pengecilan)</code>; memori total ≈ <code>1,333×</code> tekstur dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan trilinear filtering (interpolasi antar dua level mip) untuk menghindari garis transisi patah saat zoom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tekstur <code>1024×1024</code> yang digambar selebar <code>128×128 px</code> mengecil <code>8×</code> sehingga idealnya membaca mip level <code>log₂(8) = 3</code>. Latihan: Berapa ukuran mip level 2 dari tekstur <code>512×512</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Mipmapping untuk Mencegah Shimmering saat Pengecilan; tidak mengulang 9.C, menyerahkan kelanjutan ke 9.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.C (Bilinear vs Bicubic Interpolation pada Resampling Gambar); menopang 9.E (Gamma-Correct Filtering dan Resampling Warna).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa mengaktifkan gamma-correct mipmap generation (sRGB → linear → downsample → sRGB). Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Gamma-Correct Filtering dan Resampling Warna</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan seluruh operasi blur, mipmap, dan antialiasing pada ruang linier sebelum dikembalikan ke sRGB. Mengapa rata-rata dua warna komplementer di ruang sRGB menghasilkan pita abu-abu gelap yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sRGB memampatkan nilai gelap sehingga rata-rata linier <code>0,5</code> tampak sebagai <code>0,73</code> di sRGB.</li>
    <li>Merata-ratakan putih <code>(1,0)</code> dan hitam <code>(0,0)</code> secara sRGB menghasilkan abu-abu <code>0,5</code> sRGB (~<code>21,8%</code> cahaya asli!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi sRGB aproksimasi: <code>L = s^2,2</code>; <code>s = L^(1/2,2)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi piksel ke linier sebelum konvolusi/blending untuk mencegah pinggiran gelap (dark fringing) pada teks dan ikon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rata-rata hitam (<code>0</code>) dan putih (<code>1</code>) linier adalah <code>0,5</code> → kembali ke sRGB ≈ <code>0,5^(1/2,2) ≈ 0,73</code> (<code>186/255</code>), bukan <code>128/255</code>. Latihan: Konversi nilai sRGB <code>0,4</code> ke linier.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Gamma-Correct Filtering dan Resampling Warna; tidak mengulang 9.D, menyerahkan kelanjutan ke 10.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.D (Mipmapping untuk Mencegah Shimmering saat Pengecilan); menopang 10.A (Algoritma Garis Antialiased Xiaolin Wu).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan downsampling pola kotak hitam-putih langsung di sRGB karena hasilnya akan tampak terlalu gelap. Sumber: <em>IEC 61966-2-1 (sRGB Standard); Hughes et al. (2013).</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teknik Antialiasing 2D: Xiaolin Wu, SSAA, MSAA, dan SDF</h2></summary>

<p><strong>Catatan:</strong> Mengimplementasikan berbagai teknik penghalusan tepi garis, poligon, dan tipografi dari CPU hingga GPU modern.</p>

  <details>
  <summary><h3>A. Algoritma Garis Antialiased Xiaolin Wu</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bagian fraksional <code>fpart(y)</code> untuk menentukan opasitas piksel atas dan bawah. Menghaluskan garis 1 px dengan membagi cakupan piksel secara proporsional ke dua piksel vertikal bertetangga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jauh lebih rapi daripada Bresenham biner sambil tetap berjalan sangat cepat pada CPU.</li>
    <li>Intensitas total kedua piksel selalu tepat berjumlah <code>1,0</code> (linear) sehingga ketebalan tampak seragam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>w_bawah = 1 - fpart(y)</code>; <code>w_atas = fpart(y)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan blending dalam ruang linier agar garis diagonal tidak tampak sedikit meredup dibanding garis lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika posisi garis pada kolom <code>x</code> adalah <code>y = 3,3</code>, piksel <code>(x, 3)</code> diberi bobot <code>0,7</code> dan piksel <code>(x, 4)</code> diberi bobot <code>0,3</code>. Latihan: Hitung bobot kedua piksel pada <code>y = 7,85</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma Garis Antialiased Xiaolin Wu; tidak mengulang 9.E, menyerahkan kelanjutan ke 10.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.E (Gamma-Correct Filtering dan Resampling Warna); menopang 10.B (Supersampling (SSAA) dan Pola Sampel Grid vs Rotated Grid).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggambar dua garis berpotongan memakai alpha override polos; pakai compositing/alpha-max agar tidak menggerogoti piksel. Sumber: <em>Wu (1991), An Efficient Antialiasing Technique (SIGGRAPH).</em></p>
  </details>
  <details>
  <summary><h3>B. Supersampling (SSAA) dan Pola Sampel Grid vs Rotated Grid</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kualitas tepi diagonal hampir horizontal antara regular grid vs rotated grid (RGSS). Merender gambar pada resolusi lebih tinggi (2×2 atau 4×4) lalu melakukan downsampling ke layar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SSAA menghasilkan kualitas paling tinggi karena menghaluskan geometri sekaligus isi tekstur.</li>
    <li>Rotated grid menggeser titik sampel sehingga 4 sampel tidak sejajar sumbu, memberi 4 tingkat gradasi garis hampir datar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya memori dan pixel shader SSAA <code>N×N</code> meningkat kuadratik (<code>4×</code> untuk <code>2×2</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan SSAA untuk render ikon/asset offline atau ekspor poster vektor resolusi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kanvas <code>1920×1080</code> dengan SSAA <code>2×2</code> merender <code>3840×2160 = 8.294.400</code> piksel sebelum disusutkan kembali. Latihan: Hitung jumlah piksel SSAA <code>4×4</code> untuk <code>1000×1000</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Supersampling (SSAA) dan Pola Sampel Grid vs Rotated Grid; tidak mengulang 10.A, menyerahkan kelanjutan ke 10.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.A (Algoritma Garis Antialiased Xiaolin Wu); menopang 10.C (Multisampling (MSAA) dan Efisiensi Tepi Geometri).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyalakan SSAA 4×4 pada perangkat mobile real-time tanpa memeriksa lonjakan suhu GPU. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>C. Multisampling (MSAA) dan Efisiensi Tepi Geometri</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa MSAA jauh lebih hemat daripada SSAA sekaligus batasannya terhadap tekstur transparan. Menguji cakupan geometri pada beberapa subsampel namun mengevaluasi warna shader hanya satu kali per piksel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MSAA sangat efektif menghaluskan tepi poligon 2D/3D dengan biaya pixel shader tetap mendekati 1×.</li>
    <li>Untuk tepi sprite berbasis tekstur alfa, MSAA standar tidak bekerja kecuali ditambah Alpha-to-Coverage.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>4× MSAA menyimpan 4 sampel cakupan/kedalaman per piksel, lalu resolve rata-rata di akhir frame.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 4× MSAA sebagai standar seimbang untuk UI vektor dan game 2D berbasis mesh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 3 dari 4 subsampel jatuh di dalam poligon merah di atas latar putih, warna hasil resolve linier = <code>0,75×merah + 0,25×putih</code>. Latihan: Hitung warna resolve bila 1 subsampel saja masuk poligon.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Multisampling (MSAA) dan Efisiensi Tepi Geometri; tidak mengulang 10.B, menyerahkan kelanjutan ke 10.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.B (Supersampling (SSAA) dan Pola Sampel Grid vs Rotated Grid); menopang 10.D (Signed Distance Field (SDF) untuk Garis, Ikon, dan Font).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengharapkan MSAA menghaluskan garis tepi tipis di dalam gambar PNG transparan. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>D. Signed Distance Field (SDF) untuk Garis, Ikon, dan Font</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi nilai jarak <code>d</code> menjadi opasitas memakai fungsi <code>smoothstep</code> berbasis turunan layar. Menyimpan jarak terdekat bertanda ke tepi bentuk agar dapat diperbesar tanpa pecah dan diberi AA halus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi umum: <code>d < 0</code> di dalam bentuk, <code>d = 0</code> tepat di tepi, <code>d > 0</code> di luar.</li>
    <li>SDF sangat ideal untuk teks dan ikon UI pada game/peta digital karena mendukung outline dan glow gratis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>alpha = clamp(0,5 - d / w_aa, 0, 1)</code> (dengan <code>w_aa ≈ 1 px</code> lebar transisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan MSDF (Multi-channel SDF) untuk mempertahankan sudut tajam huruf dan ikon geometris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Piksel berjarak <code>d = -0,25 px</code> (di dalam) dengan lebar AA <code>1,0 px</code> menghasilkan <code>alpha = 0,5 - (-0,25) = 0,75</code>. Latihan: Hitung alpha pada <code>d = +0,4 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Signed Distance Field (SDF) untuk Garis, Ikon, dan Font; tidak mengulang 10.C, menyerahkan kelanjutan ke 10.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.C (Multisampling (MSAA) dan Efisiensi Tepi Geometri); menopang 10.E (Analytic Coverage Antialiasing untuk Garis dan Kotak).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memetakan rentang SDF 8-bit <code>[0, 255]</code> kembali ke rentang bertanda dengan tepat. Sumber: <em>Green (2007), Improved Alpha-Tested Magnification for Vector Textures (Valve).</em></p>
  </details>
  <details>
  <summary><h3>E. Analytic Coverage Antialiasing untuk Garis dan Kotak</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus coverage cepat berbasis jarak tepi untuk menggambar grafik UI super bersih. Menghitung eksak luas perpotongan piksel dengan persegi atau garis tanpa memakai banyak subsampel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analytic AA memberi gradasi mulus tak terbatas tingkat pada biaya satu evaluasi per piksel.</li>
    <li>Sangat populer pada library grafika vektor 2D modern seperti Skia, Cairo, dan Pathfinder.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan tepi horizontal kotak <code>[x_0, x_1]</code> pada piksel <code>[i, i+1]</code>: <code>cov = max(0, min(x_1, i+1) - max(x_0, i))</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Padukan analytic coverage untuk garis/kotak dengan SDF untuk kurva dan tipografi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kotak berawal di <code>x_0 = 4,3</code> dan berakhir di <code>x_1 = 6,8</code> mencakup piksel 4 sebesar <code>5,0 - 4,3 = 0,7</code>, piksel 5 sebesar <code>1,0</code>, dan piksel 6 sebesar <code>0,8</code>. Latihan: Hitung cakupan total (harus sama dengan lebar kotak <code>2,5</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Analytic Coverage Antialiasing untuk Garis dan Kotak; tidak mengulang 10.D, menyerahkan kelanjutan ke 10.F, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.D (Signed Distance Field (SDF) untuk Garis, Ikon, dan Font); menopang 10.F (Pemilihan Metode Antialiasing untuk UI, Game 2D, dan Desain).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan normalisasi ketika dua tepi sempit (< 1 px) sama-sama masuk ke satu piksel. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>F. Pemilihan Metode Antialiasing untuk UI, Game 2D, dan Desain</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan ketajaman tepi, penggunaan memori VRAM, dan latensi frame render. Matriks keputusan praktis memilih teknik AA berdasarkan target perangkat keras dan jenis konten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada satu teknik AA terbaik untuk semua skenario; aplikasi peta, editor vektor, dan game pixel-art berbeda kebutuhan.</li>
    <li>Pada teks UI berukuran kecil (< 12 px), subpixel LCD rendering (ClearType) dapat menambah ketajaman horizontal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panduan ringkas: Garis CPU → Xiaolin Wu; Mesh GPU → MSAA 4×; Teks/Ikon Zoomable → SDF/MSDF; Ekspor Cetak → SSAA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji keterbacaan hasil AA pada monitor 96 PPI standar sekaligus layar HiDPI ponsel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aplikasi peta dengan zoom <code>1×–16×</code>, mengganti bitmap ikon <code>64×64</code> ke atlas SDF <code>32×32</code> memangkas memori <code>75%</code> sekaligus menjaga tepi tetap tajam. Latihan: Pilih teknik AA paling tepat untuk 3 kasus (pixel-art game, diagram CAD, poster SVG).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Pemilihan Metode Antialiasing untuk UI, Game 2D, dan Desain; tidak mengulang 10.E, menyerahkan kelanjutan ke 11.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.E (Analytic Coverage Antialiasing untuk Garis dan Kotak); menopang 11.A (Kurva Bézier Linear dan Kuadratik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan subpixel rendering LCD pada tekstur yang akan diputar atau diskalakan. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kurva Parametrik dan Jalur Vektor (Bézier)</h2></summary>

<p><strong>Catatan:</strong> Membahas dasar matematis kurva Bézier linear, kuadratik, dan kubik, algoritma de Casteljau, serta perataan jalur menjadi poligonal.</p>

  <details>
  <summary><h3>A. Kurva Bézier Linear dan Kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi titik di sepanjang kurva kuadratik <code>B(t)</code> serta memahami peran titik kontrol penarik. Bentuk parametrik kurva 3 titik kontrol yang menjadi standar font TrueType dan perintah Q pada SVG.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva selalu bermula di <code>P_0</code> (<code>t = 0</code>), berakhir di <code>P_2</code> (<code>t = 1</code>), dan ditarik ke arah <code>P_1</code> tanpa harus menyentuhnya.</li>
    <li>Sifat convex hull menjamin seluruh kurva berada di dalam segitiga <code>P_0 P_1 P_2</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>B(t) = (1-t)² P_0 + 2(1-t)t P_1 + t² P_2</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat convex hull untuk menghitung bounding box cepat saat pra-clipping kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>P_0=(0,0), P_1=(5,10), P_2=(10,0)</code> pada <code>t = 0,5</code>: <code>B(0,5) = 0,25(0,0) + 0,5(5,10) + 0,25(10,0) = (5, 5)</code>. Latihan: Hitung <code>B(0,25)</code> pada kurva yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Kurva Bézier Linear dan Kuadratik; tidak mengulang 10.F, menyerahkan kelanjutan ke 11.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.F (Pemilihan Metode Antialiasing untuk UI, Game 2D, dan Desain); menopang 11.B (Kurva Bézier Kubik dan Kontinuitas Sambungan (C0, G1, C1)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap puncak kurva kuadratik berada tepat di titik kontrol <code>P_1</code>. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>B. Kurva Bézier Kubik dan Kontinuitas Sambungan (C0, G1, C1)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan dua segmen kurva agar sambungannya mulus tanpa patahan sudut. Standar utama desain vektor (Illustrator, Figma, SVG C, font PostScript/CFF) dengan 4 titik kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas <code>C0</code> hanya menjamin ujung bersentuhan; <code>G1</code> menjamin arah tangen sama; <code>C1</code> menjamin arah dan panjang tangen sama.</li>
    <li>Untuk sambungan mulus di <code>P_3 = Q_0</code>, titik <code>P_2, P_3, Q_1</code> harus segaris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>B(t) = (1-t)³P_0 + 3(1-t)²t P_1 + 3(1-t)t² P_2 + t³P_3</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membuat kurva tertutup melingkar, kunci rasio pegangan kontrol (handle) di <code>k ≈ 0,5523 × r</code> per kuadran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lingkaran jari-jari <code>100</code> di kuadran kanan-atas menggunakan handle sebesar <code>0,5523 × 100 ≈ 55,23</code> dari masing-masing titik sumbu. Latihan: Hitung panjang handle untuk lingkaran berjari-jari <code>50</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Kurva Bézier Kubik dan Kontinuitas Sambungan (C0, G1, C1); tidak mengulang 11.A, menyerahkan kelanjutan ke 11.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.A (Kurva Bézier Linear dan Kuadratik); menopang 11.C (Algoritma de Casteljau dan Pembagian Subdivisi Kurva).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menarik handle melintasi satu sama lain karena membentuk simpul loop tajam yang merusak stroke. Sumber: <em>Foley et al. (1995), Computer Graphics: Principles and Practice, ed. 2.</em></p>
  </details>
  <details>
  <summary><h3>C. Algoritma de Casteljau dan Pembagian Subdivisi Kurva</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membelah satu kurva Bézier pada <code>t = 0,5</code> menjadi dua kurva baru yang identik secara bentuk. Evaluasi geometris stabil secara numerik memakai lerp berulang untuk menentukan titik dan membelah kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma de Casteljau menghindari pemangkatan tinggi <code>t³</code> yang rawan galat pembulatan.</li>
    <li>Subdivisi adaptif berhenti ketika jarak titik kontrol ke tali busur sudah di bawah toleransi piksel (mis. <code>0,25 px</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat 1: <code>P_i^(1) = lerp(P_i, P_(i+1), t)</code>; ulang hingga tersisa satu titik <code>P_0^(n)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan syarat kerataan (flatness test) sebagai pemicu berhenti saat merasterisasi kurva ke segmen garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kurva kuadratik <code>(0,0), (4,8), (8,0)</code> di <code>t = 0,5</code>: tingkat 1 = <code>(2,4)</code> dan <code>(6,4)</code>; tingkat 2 = <code>(4,4)</code>. Latihan: Tentukan tiga titik kontrol paruh kiri hasil subdivisi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Algoritma de Casteljau dan Pembagian Subdivisi Kurva; tidak mengulang 11.B, menyerahkan kelanjutan ke 11.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.B (Kurva Bézier Kubik dan Kontinuitas Sambungan (C0, G1, C1)); menopang 11.D (Pendekatan Vektor Bulat (Flattening Tolerance) ke Segmen Garis).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membagi kurva menjadi jumlah segmen tetap (mis. 100 garis) karena boros pada garis lurus dan kasar di lengkungan tajam. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Vektor Bulat (Flattening Tolerance) ke Segmen Garis</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak simpangan maksimum terhadap toleransi piksel agar lengkungan tampak mulus pada zoom tertentu. Mengonversi jalur kurva menjadi polyline yang aman dikirim ke rasterizer atau GPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi <code>0,25–0,5 px</code> pada ruang layar sudah tidak dapat dibedakan mata dari kurva analitik sempurna.</li>
    <li>Ketika pengguna melakukan zoom <code>4×</code>, toleransi dunia harus diperketat menjadi <code>1/4</code> kali semula.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kerataan Wang/de Casteljau: cek jarak tegak lurus <code>P_1, P_2</code> ke garis <code>P_0–P_3</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang flattening hanya saat skala zoom berubah melewati ambang tertentu (mis. <code>±25%</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada zoom <code>1×</code> toleransi = <code>0,5</code> unit; pada zoom <code>8×</code> agar simpangan layar tetap <code>≤ 0,5 px</code>, toleransi dunia turun ke <code>0,5 / 8 = 0,0625</code> unit. Latihan: Hitung toleransi untuk zoom <code>5×</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Pendekatan Vektor Bulat (Flattening Tolerance) ke Segmen Garis; tidak mengulang 11.C, menyerahkan kelanjutan ke 11.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.C (Algoritma de Casteljau dan Pembagian Subdivisi Kurva); menopang 11.E (Panjang Busur (Arc-Length) dan Gerak Kecepatan Konstan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan meng-cache polyline hasil flattening resolusi rendah lalu memperbesarnya 10× tanpa subdivisi ulang. Sumber: <em>W3C SVG 2 Specification — Paths & Curves.</em></p>
  </details>
  <details>
  <summary><h3>E. Panjang Busur (Arc-Length) dan Gerak Kecepatan Konstan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun tabel lookup (LUT) panjang busur kumulatif untuk animasi UI/game 2D berkecepatan merata. Mengapa menaikkan parameter <code>t</code> secara seragam tidak membuat objek bergerak dengan kecepatan konstan di kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kurva Bézier, titik lebih rapat di dekat titik kontrol yang berdekatan sehingga parameter <code>t</code> bersifat non-linier terhadap jarak.</li>
    <li>LUT menyimpan pasangan <code>(t_i, s_i)</code> lalu mencari nilai <code>t</code> memakai interpolasi/binary search berdasarkan jarak target <code>s</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>s(t_k) ≈ Σ_(i=1..k) ||B(t_i) - B(t_(i-1))||</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup sampling <code>32–64</code> segmen per kurva kubik untuk akurasi tabel panjang busur animasi UI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika total panjang kurva <code>400 px</code> dan animasi berdurasi <code>2 s</code>, pada detik ke-<code>0,5</code> objek wajib berada di jarak kumulatif <code>100 px</code> (dicari lewat LUT, bukan otomatis <code>t = 0,25</code>). Latihan: Mengapa gerak berbasis <code>t</code> polos tampak melambat dan melompat?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Panjang Busur (Arc-Length) dan Gerak Kecepatan Konstan; tidak mengulang 11.D, menyerahkan kelanjutan ke 12.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.D (Pendekatan Vektor Bulat (Flattening Tolerance) ke Segmen Garis); menopang 12.A (Metrik Font: Baseline, Ascender, Descender, dan Advance Width).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan langsung mengikat progres waktu <code>t = elapsed / duration</code> ke kurva Bézier tanpa LUT bila butuh kecepatan konstan. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tipografi Digital dan Rendering Glif 2D</h2></summary>

<p><strong>Catatan:</strong> Membahas anatomi metrik font, kontur TrueType/OpenType, hinting, glyph atlas, serta keterbacaan teks pada ukuran kecil.</p>

  <details>
  <summary><h3>A. Metrik Font: Baseline, Ascender, Descender, dan Advance Width</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi kotak pembatas (bounding box) serta tinggi baris dari parameter font. Sistem koordinat internal glif huruf agar susunan baris teks rapi, rata dasar, dan tidak bertabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baseline adalah garis tumpu utama huruf; descender (g, y, p) turun di bawahnya dan ascender (b, h, l) naik ke atas.</li>
    <li>Advance width menentukan berapa piksel kursor teks maju ke huruf berikutnya setelah satu glif digambar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Line Height = Ascender - Descender + LineGap</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kerning pair (penyesuaian jarak seperti pasangan 'AV' atau 'To') agar spasi optik huruf proporsional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Font <code>1000 UPM</code> dengan Ascender <code>800</code>, Descender <code>-200</code>, LineGap <code>200</code> memiliki tinggi baris <code>800 - (-200) + 200 = 1200</code> unit (<code>1,2×</code> ukuran font). Pada ukuran <code>20 px</code>, tinggi baris = <code>24 px</code>. Latihan: Hitung tinggi baris pada ukuran <code>15 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Metrik Font: Baseline, Ascender, Descender, dan Advance Width; tidak mengulang 11.E, menyerahkan kelanjutan ke 12.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.E (Panjang Busur (Arc-Length) dan Gerak Kecepatan Konstan); menopang 12.B (Kontur TrueType (Kuadratik) vs OpenType CFF (Kubik)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memosisikan teks berdasarkan tinggi kotak bounding box glif tunggal karena kata 'aa' dan 'gp' akan loncat-loncat. Sumber: <em>Microsoft OpenType Specification — Horizontal Header & Metrics.</em></p>
  </details>
  <details>
  <summary><h3>B. Kontur TrueType (Kuadratik) vs OpenType CFF (Kubik)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan struktur kurva dan arah kontur luar vs lubang pada font modern. Perbedaan format penyimpanan bentuk huruf vektor dan implikasinya terhadap rasterizer 2D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TrueType (<code>.ttf</code>) memakai kurva Bézier kuadratik dengan orientasi luar CW; OpenType CFF (<code>.otf</code>) memakai kurva kubik.</li>
    <li>Rasterizer huruf (seperti FreeType atau HarfBuzz) mengonversi kontur menjadi bitmap cakupan alfa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran piksel dari em-square: <code>px = (koordinat_font / UPM) × font_size_px</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih mesin text shaping seperti HarfBuzz untuk bahasa dengan ligatur kompleks (mis. Arab, Devanagari, atau aksara Nusantara).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik font di <code>x = 500</code> pada font <code>2048 UPM</code> yang dirender ukuran <code>32 px</code> berada di <code>(500 / 2048) × 32 ≈ 7,81 px</code>. Latihan: Hitung posisi untuk font <code>1000 UPM</code> pada ukuran <code>24 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Kontur TrueType (Kuadratik) vs OpenType CFF (Kubik); tidak mengulang 12.A, menyerahkan kelanjutan ke 12.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.A (Metrik Font: Baseline, Ascender, Descender, dan Advance Width); menopang 12.C (Hinting (Grid-Fitting) dan Subpixel Rendering LCD).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggambar teks Arab atau aksara kompleks huruf-demi-huruf tanpa tahap shaping ligatur. Sumber: <em>TrueType Reference Manual (Apple) & OpenType Specification.</em></p>
  </details>
  <details>
  <summary><h3>C. Hinting (Grid-Fitting) dan Subpixel Rendering LCD</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pertukaran antara ketajaman grid-fitting vs keakuratan bentuk desain asli huruf. Menjaga batang huruf tetap tajam pada ukuran kecil (9–14 px) pada monitor ber-PPI rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hinting menggeser garis batang vertikal/horizontal huruf agar tepat sejajar batas piksel layar.</li>
    <li>Subpixel LCD rendering (RGB stripes) menaikkan resolusi horizontal efektif hingga <code>3×</code> namun dapat memunculkan pinggiran warna tipis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan modern: pada layar DPR ≥ 2×, hinting dimatikan agar bentuk asli huruf terjaga halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari subpixel RGB rendering untuk teks yang bergerak halus atau berputar di atas kanvas game.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Layar <code>1080p</code> dengan 3 subpiksel R-G-B per piksel menyediakan <code>1920 × 3 = 5.760</code> sampel posisi horizontal untuk tepi batang teks vertikal. Latihan: Mengapa subpixel RGB gagal jika layar diputar 90° (mode potret)?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Hinting (Grid-Fitting) dan Subpixel Rendering LCD; tidak mengulang 12.B, menyerahkan kelanjutan ke 12.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.B (Kontur TrueType (Kuadratik) vs OpenType CFF (Kubik)); menopang 12.D (Glyph Atlas dan Strategi Cache Teks pada GPU).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan caching teks hasil subpixel LCD ke tekstur yang nantinya diberi transformasi rotasi. Sumber: <em>FreeType Documentation — Hinting & Subpixel Rendering.</em></p>
  </details>
  <details>
  <summary><h3>D. Glyph Atlas dan Strategi Cache Teks pada GPU</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang penempatan baris (shelf packing) dan margin padding agar huruf bertetangga tidak bocor warna. Menyimpan ratusan huruf raster/SDF ke dalam satu tekstur atlas besar untuk menekan draw calls.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggambar satu kalimat panjang dari Glyph Atlas hanya memakan <code>1</code> draw call instanced/quad.</li>
    <li>Padding minimal <code>2–4 px</code> antar glif mencegah texture bleeding saat interpolasi bilinear.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas minimal atlas untuk <code>96</code> ASCII glif rata-rata <code>24×32 px</code> + padding <code>4 px</code>: <code>96 × 28 × 36 ≈ 96.768 px²</code> (muat nyaman di <code>512×256</code> = <code>131.072 px²</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan LRU cache dinamis jika aplikasi mendukung ribuan aksara CJK/Unicode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atlas <code>512×512</code> 8-bit grayscale (<code>1 B/px</code>) hanya membutuhkan memori <code>262.144 B = 256 KiB</code> VRAM. Latihan: Hitung ukuran VRAM untuk atlas <code>1024×1024</code> MSDF RGB8 (<code>3 B/px</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Glyph Atlas dan Strategi Cache Teks pada GPU; tidak mengulang 12.C, menyerahkan kelanjutan ke 12.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.C (Hinting (Grid-Fitting) dan Subpixel Rendering LCD); menopang 12.E (Keterbacaan, Kontras WCAG, dan Rendering Teks Multiskala).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaruh glif tanpa padding di dalam atlas karena garis tepi huruf sebelah akan ikut tersampling. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Keterbacaan, Kontras WCAG, dan Rendering Teks Multiskala</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio kontras luminansi relatif menurut pedoman W3C WCAG agar teks nyaman dibaca. Menghubungkan kualitas rendering 2D dengan standar aksesibilitas kontras latar–teks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teks tubuh normal menuntut rasio kontras minimal <code>4,5:1</code> (WCAG AA); teks besar (<code>≥ 18 pt</code>) minimal <code>3:1</code>.</li>
    <li>Menambahkan bayangan halus atau stroke SDF tipis membantu keterbacaan teks di atas gambar/video ramai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>CR = (L_terang + 0,05) / (L_gelap + 0,05)</code> (<code>L</code> = luminansi relatif linear <code>0–1</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selalu keterbacaan teks putih/hitam menggunakan kalkulator kontras sebelum mengunci palet UI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Putih murni (<code>L = 1,0</code>) di atas abu-abu gelap (<code>L = 0,1</code>) memberi <code>CR = 1,05 / 0,15 = 7,0:1</code> (lulus AA dan AAA). Latihan: Hitung rasio kontras antara <code>L = 0,8</code> dan <code>L = 0,2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Keterbacaan, Kontras WCAG, dan Rendering Teks Multiskala; tidak mengulang 12.D, menyerahkan kelanjutan ke 13.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.D (Glyph Atlas dan Strategi Cache Teks pada GPU); menopang 13.A (Model Warna RGB, HSL/HSV, dan Konversi sRGB–Linear).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai warna teks abu-abu terang di atas latar putih hanya demi tampilan estetis minimalis. Sumber: <em>W3C WCAG 2.2 Specification — Contrast Ratio.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Ruang Warna 2D, Alfa, dan Compositing Porter-Duff</h2></summary>

<p><strong>Catatan:</strong> Membahas pencampuran lapisan transparan, perbedaan straight vs premultiplied alpha, serta mode blending standar desain grafis.</p>

  <details>
  <summary><h3>A. Model Warna RGB, HSL/HSV, dan Konversi sRGB–Linear</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih ruang warna yang tepat untuk blending fisik, pemilihan gradien, dan penyesuaian kecerahan. Perbedaan representasi warna untuk perangkat keras layar vs manipulasi intuitif oleh desainer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RGB sesuai langsung dengan emisi fosfor/OLED layar; HSL/HSV memudahkan pengaturan Hue, Saturation, dan Lightness.</li>
    <li>Luminansi relatif mengutamakan hijau (<code>0,7152</code>) karena mata manusia paling peka terhadap panjang gelombang hijau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>L = 0,2126 R_lin + 0,7152 G_lin + 0,0722 B_lin</code> (Rec.709 / sRGB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konversi linier sebelum menghitung rata-rata warna gradien agar bagian tengah tidak tampak keruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Warna hijau murni linier <code>(0, 1, 0)</code> memiliki luminansi <code>0,7152</code>, sedangkan biru murni <code>(0, 0, 1)</code> hanya <code>0,0722</code> (hampir <code>10×</code> lebih redup). Latihan: Hitung luminansi untuk abu-abu linier <code>(0,5, 0,5, 0,5)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Model Warna RGB, HSL/HSV, dan Konversi sRGB–Linear; tidak mengulang 12.E, menyerahkan kelanjutan ke 13.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.E (Keterbacaan, Kontras WCAG, dan Rendering Teks Multiskala); menopang 13.B (Straight Alpha vs Premultiplied Alpha).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai rumus rata-rata polos <code>(R+G+B)/3</code> untuk mengubah gambar warna menjadi grayscale perseptual. Sumber: <em>IEC 61966-2-1 (sRGB Standard).</em></p>
  </details>
  <details>
  <summary><h3>B. Straight Alpha vs Premultiplied Alpha</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi dan merender sprite/layer memakai format premultiplied alpha agar filtering selalu bersih. Alasan teknis munculnya lingkaran gelap (dark halo) di sekitar tepi ikon transparan saat diinterpolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada straight alpha, warna tersimpan utuh <code>(R, G, B, α)</code>; area transparan hitam <code>(0,0,0,0)</code> mencemari interpolasi tepi.</li>
    <li>Pada premultiplied alpha, warna disimpan sebagai <code>(R·α, G·α, B·α, α)</code> sehingga interpolasi bilinear tetap akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi ke premultiplied: <code>C_p = C × α</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan premultiplied alpha sebagai standar internal tekstur GPU dan compositor 2D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Warna merah <code>(1, 0, 0)</code> dengan alfa <code>0,4</code> disimpan sebagai premultiplied <code>(0,4, 0, 0, 0,4)</code>. Latihan: Kembalikan nilai straight RGB dari premultiplied <code>(0,2, 0,6, 0, 0,5)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Straight Alpha vs Premultiplied Alpha; tidak mengulang 13.A, menyerahkan kelanjutan ke 13.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.A (Model Warna RGB, HSL/HSV, dan Konversi sRGB–Linear); menopang 13.C (Operator Compositing Porter-Duff (Source-Over, In, Out, Xor)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan perkalian alfa kedua kali (double-premultiply) pada shader jika tekstur sudah premultiplied. Sumber: <em>Porter & Duff (1984), Compositing Digital Images (SIGGRAPH).</em></p>
  </details>
  <details>
  <summary><h3>C. Operator Compositing Porter-Duff (Source-Over, In, Out, Xor)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus Source-Over standar dan memilih operator masker seperti Source-In atau Destination-Out. Aljabar pencampuran dua lapisan transparan <code>S</code> (source) dan <code>D</code> (destination) secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Source-Over menumpuk lapisan depan di atas latar belakang sambil mempertahankan transparansi gabungan yang benar.</li>
    <li>Destination-Out dipakai untuk menghapus bentuk (eraser) dari lapisan gambar di bawahnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Source-Over (premultiplied): <code>C_out = C_s + C_d(1 - α_s)</code>; <code>α_out = α_s + α_d(1 - α_s)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selalu kasus tepi <code>α_d = 0</code> (menulis ke kanvas kosong) dan <code>α_s = 1</code> (lapisan pekat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua lapisan transparan dengan <code>α_s = 0,5</code> dan <code>α_d = 0,5</code> menghasilkan <code>α_out = 0,5 + 0,5(1 - 0,5) = 0,75</code> (bukan <code>1,0</code>). Latihan: Hitung <code>α_out</code> untuk <code>α_s = 0,4</code> dan <code>α_d = 0,5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Operator Compositing Porter-Duff (Source-Over, In, Out, Xor); tidak mengulang 13.B, menyerahkan kelanjutan ke 13.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.B (Straight Alpha vs Premultiplied Alpha); menopang 13.D (Blend Modes Desain: Multiply, Screen, Overlay, dan Additive).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai rumus straight alpha naif untuk lapisan bertumpuk transparan di atas kanvas kosong karena warna latar bocor. Sumber: <em>Porter & Duff (1984), Compositing Digital Images; W3C Compositing Level 1.</em></p>
  </details>
  <details>
  <summary><h3>D. Blend Modes Desain: Multiply, Screen, Overlay, dan Additive</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi hasil warna perkalian dan layar untuk efek bayangan, pendar cahaya, dan kontras. Mode campuran populer pada perangkat lunak desain (Photoshop/Figma/SVG) dan game VFX 2D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Multiply selalu menghasilkan warna lebih gelap (cocok untuk bayangan); putih bersifat netral (<code>1 × C = C</code>).</li>
    <li>Screen dan Additive selalu menerangkan (cocok untuk ledakan/percikan); hitam bersifat netral.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiply: <code>C_s · C_d</code>; Screen: <code>1 - (1 - C_s)(1 - C_d)</code>; Additive: <code>min(1, C_s + C_d)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Additive blending pada partikel api/laser 2D agar tumpang tindih otomatis memuncak putih hangat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Warna abu <code>0,5</code> di-Multiply dengan <code>0,8</code> memberi <code>0,4</code>; di-Screen memberi <code>1 - (0,5)(0,2) = 0,9</code>. Latihan: Hitung hasil Screen untuk <code>0,6</code> dan <code>0,5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Blend Modes Desain: Multiply, Screen, Overlay, dan Additive; tidak mengulang 13.C, menyerahkan kelanjutan ke 13.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.C (Operator Compositing Porter-Duff (Source-Over, In, Out, Xor)); menopang 13.E (Gradien Linear, Radial, dan Pencegahan Color Banding).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai mode Additive pada partikel asap hitam karena nilai 0 tidak pernah menggelapkan latar. Sumber: <em>W3C Compositing and Blending Level 1 Specification.</em></p>
  </details>
  <details>
  <summary><h3>E. Gradien Linear, Radial, dan Pencegahan Color Banding</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teknik dithering halus (noise ±0,5 LSB) agar gradien langit 8-bit tampak seperti 10-bit. Membuat transisi warna halus tanpa pita-pita garis kasar pada kedalaman warna 8-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang sRGB 8-bit hanya menyediakan <code>256</code> tingkat intensitas per kanal; gradien halus di rentang lebar mudah memunculkan garis tangga (banding).</li>
    <li>Dithering acak mikro atau blue-noise menyamarkan lonjakan antar tingkat integer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter gradien linear: <code>t = clamp(((P - A) · (B - A)) / ||B - A||², 0, 1)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan evaluasi warna gradien di ruang linier atau OKLab agar saturasi tidak anjlok di tengah transisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gradien selebar <code>1000 px</code> yang hanya berubah <code>20</code> tingkat abu-abu (mis. 40→60) membentuk 20 pita selebar <code>50 px</code> tanpa dithering. Latihan: Berapa lebar tiap pita bila rentang <code>800 px</code> berubah <code>16</code> tingkat?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Gradien Linear, Radial, dan Pencegahan Color Banding; tidak mengulang 13.D, menyerahkan kelanjutan ke 14.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.D (Blend Modes Desain: Multiply, Screen, Overlay, dan Additive); menopang 14.A (Sprite Sheet, Texture Atlas, dan Koordinat UV 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa menambahkan dithering ringan pada gradien layar penuh aplikasi mobile/web bertema gelap. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Arsitektur Sprite, Texture Atlas, dan Animasi 2D</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan teori rasterisasi dan koordinat 2D dengan pipeline aset game 2D: sprite sheet, UV, 9-slice scaling, dan tiling.</p>

  <details>
  <summary><h3>A. Sprite Sheet, Texture Atlas, dan Koordinat UV 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koordinat UV ternormalisasi <code>(u, v) ∈ [0, 1]</code> untuk memotong satu sel sprite. Menggabungkan puluhan frame animasi karakter ke satu tekstur tunggal untuk efisiensi GPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergantian tekstur (texture bind) mahal di GPU; atlas menurunkan ratusan draw call menjadi beberapa batch saja.</li>
    <li>Gunakan daya-dua (POT: 512, 1024, 2048) untuk kompatibilitas kompresi tekstur mobile lawas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>u = x_px / W_atlas</code>, <code>v = y_px / H_atlas</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan ekstrusi tepi (edge extrusion / bleeding <code>2 px</code>) agar garis tepi tile tetangga tidak muncul saat scrolling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atlas <code>1024×512</code> berisi sprite <code>64×64</code> di posisi <code>(256, 128)</code> memiliki UV sudut kiri-atas <code>(0,25, 0,25)</code> dan kanan-bawah <code>(0,3125, 0,375)</code>. Latihan: Hitung UV untuk sprite <code>128×128</code> di posisi <code>(512, 256)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Sprite Sheet, Texture Atlas, dan Koordinat UV 2D; tidak mengulang 13.E, menyerahkan kelanjutan ke 14.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.E (Gradien Linear, Radial, dan Pencegahan Color Banding); menopang 14.B (Half-Texel Inset untuk Mencegah Texture Bleeding pada Tilemap).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melupakan margin padding antar frame sprite sheet ketika memakai linear texture filtering. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>B. Half-Texel Inset untuk Mencegah Texture Bleeding pada Tilemap</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggeser UV batas sprite masuk sejauh <code>0,5 / W</code> dan <code>0,5 / H</code> dari tepi luar. Mencegah munculnya garis tipis 1 px antar kotak ubin lantai akibat presisi float sampling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat interpolasi linear membaca tepat di batas <code>u = 0,25</code>, galat float <code>0,24999</code> ikut menarik warna tile sebelah.</li>
    <li>Snapping posisi kamera ke piksel bulat juga mencegah celah berkedip (subpixel seam) saat karakter berjalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>u_min = (x + 0,5) / W</code>; <code>u_max = (x + w - 0,5) / W</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan half-texel inset dengan ekstrusi piksel 1–2 px di sekeliling setiap tile.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada atlas lebar <code>512 px</code>, inset setengah texel sebesar <code>0,5 / 512 ≈ 0,000977</code> di tiap sisi. Latihan: Hitung offset untuk atlas lebar <code>2048 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Half-Texel Inset untuk Mencegah Texture Bleeding pada Tilemap; tidak mengulang 14.A, menyerahkan kelanjutan ke 14.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.A (Sprite Sheet, Texture Atlas, dan Koordinat UV 2D); menopang 14.C (9-Slice (Nine-Patch) Scaling untuk Panel UI Adaptif).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan langsung menempatkan koordinat UV di tepi integer piksel untuk tilemap yang bergerak di atas kamera float. Sumber: <em>Heckbert (1989), Fundamentals of Texture Mapping and Image Warping.</em></p>
  </details>
  <details>
  <summary><h3>C. 9-Slice (Nine-Patch) Scaling untuk Panel UI Adaptif</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membagi sprite panel menjadi 9 area: 4 sudut tetap, 4 tepi diregangkan satu sumbu, dan 1 tengah penuh. Memperbesar kotak tombol atau jendela dialog tanpa mendistorsi sudut melengkung atau bingkai tepi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut 1×1 mempertahankan radius lengkung asli meskipun tombol dilebarkan 10× lipat.</li>
    <li>Sangat menghemat memori atlas karena satu sprite <code>64×64</code> dapat melayani semua ukuran tombol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat ukuran minimal: <code>W_target ≥ left + right</code>; <code>H_target ≥ top + bottom</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan isi area tengah dan tepi berupa pola polos atau tileable yang rapi saat diregangkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel <code>64×64</code> dengan margin sudut <code>16 px</code> per sisi dapat diperbesar menjadi <code>400×200 px</code>: keempat sudut tetap <code>16×16</code>, lebar tengah menjadi <code>400 - 32 = 368 px</code>. Latihan: Hitung ukuran area tengah untuk target <code>300×120 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada 9-Slice (Nine-Patch) Scaling untuk Panel UI Adaptif; tidak mengulang 14.B, menyerahkan kelanjutan ke 14.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.B (Half-Texel Inset untuk Mencegah Texture Bleeding pada Tilemap); menopang 14.D (Parallax Scrolling dan Kedalaman Semu 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan meregangkan panel UI bersudut bulat memakai skala uniform/non-uniform biasa sehingga sudut menjadi lonjong. Sumber: <em>W3C CSS Border-Image & Game UI Pipeline Standards.</em></p>
  </details>
  <details>
  <summary><h3>D. Parallax Scrolling dan Kedalaman Semu 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi offset setiap layer berdasarkan faktor kecepatan parallax <code>k_i</code>. Menciptakan ilusi ruang jauh dengan menggerakkan lapisan latar lebih lambat dari lapisan depan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Layer langit jauh memakai <code>k ≈ 0,05–0,2</code>; pegunungan tengah <code>0,4–0,6</code>; pijakan pemain <code>1,0</code>.</li>
    <li>Pola tekstur horizontal seamless (tileable) memungkinkan gulir tak terbatas dengan dua salinan berdampingan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>offset_layer = -cam_x × k_i (mod W_layer)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai kontras dan saturasi lebih rendah pada layer jauh untuk meniru aerial perspective.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika kamera bergeser <code>1.000 px</code> ke kanan, pijakan (<code>k=1,0</code>) bergeser <code>-1.000 px</code>, awan (<code>k=0,15</code>) hanya bergeser <code>-150 px</code>. Latihan: Hitung posisi layer hutan (<code>k=0,55</code>) saat kamera di <code>2.000 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Parallax Scrolling dan Kedalaman Semu 2D; tidak mengulang 14.C, menyerahkan kelanjutan ke 14.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.C (9-Slice (Nine-Patch) Scaling untuk Panel UI Adaptif); menopang 14.E (Sprite Batching dan Sort Order (Painter's Algorithm)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa bahwa tepi kiri dan kanan gambar latar benar-benar seamless sebelum mengulangnya. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Sprite Batching dan Sort Order (Painter's Algorithm)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan urutan lapisan (Z-layer), Y-sorting untuk perspektif top-down 2.5D, dan kunci material. Mengurutkan ratusan sprite agar tumpang tindih benar sekaligus tetap dapat digambar dalam satu draw call.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Painter's Algorithm menggambar objek dari paling belakang ke paling depan sehingga yang dekat menutupi yang jauh.</li>
    <li>Pada game top-down/isometrik, Y-sorting menempatkan karakter dengan koordinat kaki lebih rendah (Y lebih besar di Y-down) di depan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci urut komposit: <code>(Layer_ID, Y_baseline, Texture_ID)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan jumlah tekstur berbeda dalam satu layer agar batcher tidak sering memutus draw call.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>200</code> karakter memakai 1 sprite atlas sama tergambar dalam <code>1</code> draw call (800 vertex), jauh lebih cepat dibanding <code>200</code> draw call. Latihan: Sebutkan 2 alasan mengapa Y-sorting gagal bila pivot sprite di tengah badan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Sprite Batching dan Sort Order (Painter's Algorithm); tidak mengulang 14.D, menyerahkan kelanjutan ke 15.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.D (Parallax Scrolling dan Kedalaman Semu 2D); menopang 15.A (Box Model UI: Content, Padding, Border, dan Margin).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaruh pivot sprite game isometrik di pusat kepala bila Anda mengurutkan gambar berdasarkan sumbu Y. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Arsitektur Aplikasi UI, Layout, dan Grafika Desain</h2></summary>

<p><strong>Catatan:</strong> Menerapkan prinsip grafika 2D ke mesin antarmuka modern (layout box model, responsivitas, event hit-testing, dan invalidation rect).</p>

  <details>
  <summary><h3>A. Box Model UI: Content, Padding, Border, dan Margin</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ukuran dalam (content-box) vs luar (border-box) saat merender panel antarmuka. Menghitung posisi serta dimensi kotak layar dari aturan tata letak deklaratif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Padding memberi jarak dalam antara tepi kotak dan teks; margin memberi jarak luar terhadap elemen tetangga.</li>
    <li>Mode border-box menjaga total lebar visual tetap stabil meskipun ketebalan border berubah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Border-box: <code>W_content = W_total - (pad_L + pad_R + border_L + border_R)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pembulatan (pixel snapping) koordinat batas kotak UI agar tepi panel tidak tampak kabur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kotak border-box <code>200 px</code> dengan padding <code>12 px</code> kiri-kanan dan border <code>2 px</code> kiri-kanan menyisakan lebar konten <code>200 - 24 - 4 = 172 px</code>. Latihan: Hitung lebar total jika mode content-box dengan angka sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Box Model UI: Content, Padding, Border, dan Margin; tidak mengulang 14.E, menyerahkan kelanjutan ke 15.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.E (Sprite Batching dan Sort Order (Painter's Algorithm)); menopang 15.B (Constraint Layout & Anchoring untuk Layar Responsif).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur satuan float tidak bulat pada border 1 px sehingga garis tepi kanan dan kiri berbeda ketebalan. Sumber: <em>W3C CSS Box Model Level 3 Specification.</em></p>
  </details>
  <details>
  <summary><h3>B. Constraint Layout & Anchoring untuk Layar Responsif</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan jangkar relatif (anchor min/max) dan offset piksel absolut. Mempertahankan proporsi tombol dan HUD saat ukuran jendela berubah dari ponsel hingga ultrawide.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anchoring menetapkan sudut elemen menempel relatif pada persentase container induk (<code>0–1</code>).</li>
    <li>Pengaturan anchor kiri+kanan otomatis meregangkan elemen mengikuti lebar layar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>x_left = parent_W × anchor_minX + offset_L</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selalu tata letak pada tiga rasio ekstrem: <code>16:9</code> desktop, <code>4:3</code> tablet, dan <code>9:16</code> ponsel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tombol melayang kanan-bawah dengan anchor <code>(1, 1)</code> dan offset <code>(-24, -24)</code> tetap berjarak tepat <code>24 px</code> dari tepi layar pada resolusi apa pun. Latihan: Di mana posisi horizontal elemen ber-anchor <code>0,5</code> dan offset <code>0</code> pada lebar <code>1440 px</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Constraint Layout & Anchoring untuk Layar Responsif; tidak mengulang 15.A, menyerahkan kelanjutan ke 15.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.A (Box Model UI: Content, Padding, Border, dan Margin); menopang 15.C (Dirty Rectangles dan Partial Redraw Optimization).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengunci posisi absolut seluruh elemen HUD pada resolusi tetap 1920×1080. Sumber: <em>W3C CSS Flexible Box Layout Module.</em></p>
  </details>
  <details>
  <summary><h3>C. Dirty Rectangles dan Partial Redraw Optimization</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung gabungan (union) kotak kotor agar konsumsi baterai aplikasi desktop/embedded turun drastis. Hanya menggambar ulang area kecil layar yang berubah dibanding membersihkan seluruh piksel setiap frame.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sangat efektif pada editor dokumen, dashboard, atau aplikasi e-reader di mana 95% layar diam.</li>
    <li>Saat menggunakan triple buffering, wilayah kotor dari beberapa frame terakhir harus di-merge.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Union(A, B) = [min(A.x0,B.x0), min(A.y0,B.y0), max(A.x1,B.x1), max(A.y1,B.y1)]</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan scissor rect ke area dirty rect sebelum memanggil rutinitas gambar ulang UI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hanya kursor berkedip <code>4×20 px</code> (<code>80 px</code>) yang berubah di layar <code>1920×1080</code> (<code>2,07 juta px</code>) → menghemat <code>99,996%</code> piksel render. Latihan: Hitung union kotak <code>[10,10,50,50]</code> dan <code>[40,20,80,70]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Dirty Rectangles dan Partial Redraw Optimization; tidak mengulang 15.B, menyerahkan kelanjutan ke 15.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.B (Constraint Layout & Anchoring untuk Layar Responsif); menopang 15.D (Event Hit-Testing pada Elemen UI Bertransformasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melupakan area posisi lama (previous bounds) elemen bergerak saat menandai dirty rect. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>D. Event Hit-Testing pada Elemen UI Bertransformasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan traversal terbalik (front-to-back) menggunakan matriks invers lokal setiap node. Menerjemahkan koordinat pointer mouse/sentuhan melintasi pohon scene graph untuk memilih tombol teratas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Traversal hit-testing berjalan kebalikan urutan gambar: node anak paling depan diuji lebih dahulu.</li>
    <li>Jika sebuah tombol diputar atau diskalakan, ubah titik klik memakai <code>M_world⁻¹</code> ke ruang lokal kotak sebelum menguji AABB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>p_local = M_world⁻¹ × [x_mouse, y_mouse, 1]ᵀ</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak cabang subtree segera bila titik klik berada di luar clip/scissor rect induknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tombol selebar <code>100×40</code> yang diputar <code>45°</code> tidak akurat diuji dengan AABB layar; mengalikan klik dengan <code>M⁻¹</code> memulihkannya ke uji persegi <code>[0..100, 0..40]</code> sederhana. Latihan: Mengapa traversal harus dari belakang ke depan saat menggambar, namun depan ke belakang saat klik?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Event Hit-Testing pada Elemen UI Bertransformasi; tidak mengulang 15.C, menyerahkan kelanjutan ke 15.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.C (Dirty Rectangles dan Partial Redraw Optimization); menopang 15.E (Standar Grafik Vektor Web: SVG vs HTML5 Canvas 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan elemen tersembunyi (visible=false) atau terpotong clip rect tetap menerima klik. Sumber: <em>W3C DOM & UI Events Specification.</em></p>
  </details>
  <details>
  <summary><h3>E. Standar Grafik Vektor Web: SVG vs HTML5 Canvas 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menimbang kemudahan aksesibilitas DOM vs kecepatan render ribuan objek bergerak. Memilih pendekatan retained-mode (SVG) vs immediate-mode (Canvas 2D) untuk aplikasi web.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SVG menyimpan setiap bentuk sebagai simpul DOM sehingga mudah di-styling CSS dan dibaca screen reader.</li>
    <li>Canvas 2D bersifat immediate-mode tanpa overhead DOM sehingga jauh lebih cepat untuk animasi partikel dan grafik padat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Patokan cepat: < <code>500</code> objek statis/interaktif → SVG; > <code>1.000</code> objek bergerak per frame → Canvas 2D/WebGL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan SVG untuk ikon, diagram, dan grafik bisnis; beralih ke Canvas saat animasi mulai melewati 16 ms/frame.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grafik scatter plot <code>10.000</code> titik di SVG membebani DOM browser berat; merendernya di Canvas 2D selesai dalam ~<code>3 ms</code>. Latihan: Pilih antara SVG atau Canvas untuk 2 kasus (logo interaktif responsif vs game peluru 2D).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Standar Grafik Vektor Web: SVG vs HTML5 Canvas 2D; tidak mengulang 15.D, menyerahkan kelanjutan ke 15.F, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.D (Event Hit-Testing pada Elemen UI Bertransformasi); menopang 15.F (Aksesibilitas Grafika 2D dan Dukungan High-Contrast Mode).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menambahkan ribuan elemen SVG bergerak tiap frame pada aplikasi web produksi. Sumber: <em>W3C SVG 2 & HTML5 Canvas 2D Specifications.</em></p>
  </details>
  <details>
  <summary><h3>F. Aksesibilitas Grafika 2D dan Dukungan High-Contrast Mode</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan status visual memakai bentuk/ikon selain warna serta memeriksa simulasi protanopia/deuteranopia. Menjaga produk desain dan UI dapat dinikmati pengguna buta warna maupun gangguan penglihatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sekitar 8% laki-laki mengalami defisiensi penglihatan warna merah-hijau.</li>
    <li>Kombinasi warna + pola garis + label teks membuat grafik dan status game tetap terbaca universal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji selalu grafik garis dengan mengubah tampilan menjadi grayscale; tiap seri harus tetap dapat dibedakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan opsi high-contrast dan teks alternatif (ARIA) pada visualisasi data SVG.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti indikator 'Merah = Gagal, Hijau = Lulus' menjadi 'Silang Merah = Gagal, Centang Hijau = Lulus' menaikkan keterbacaan instan bagi pengguna buta warna. Latihan: Sebutkan 2 cara membedakan 3 kurva grafik selain warna.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Aksesibilitas Grafika 2D dan Dukungan High-Contrast Mode; tidak mengulang 15.E, menyerahkan kelanjutan ke 16.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.E (Standar Grafik Vektor Web: SVG vs HTML5 Canvas 2D); menopang 16.A (Rasterizer CPU (Scanline/SIMD) vs GPU (Triangle/Compute)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyampaikan informasi kritis hanya melalui perubahan nuansa warna merah dan hijau. Sumber: <em>W3C WCAG 2.2 Specification — Use of Color.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Arsitektur Software Renderer vs Hardware GPU 2D</h2></summary>

<p><strong>Catatan:</strong> Membandingkan jalur eksekusi CPU (Skia/Cairo) terhadap akselerasi GPU 2D, termasuk manajemen memory alignment dan caching.</p>

  <details>
  <summary><h3>A. Rasterizer CPU (Scanline/SIMD) vs GPU (Triangle/Compute)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan jalur CPU lebih efisien (path kecil/dinamis) vs GPU (sprite masif/zoom halus). Kekuatan dan kelemahan masing-masing pendekatan dalam memproses path vektor kompleks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPU rasterizer menangani logika percabangan path dan curve flattening sangat luwes dan bebas overhead transfer bus.</li>
    <li>GPU unggul ribuan kali lipat pada fill rate tinggi, transformasi tekstur masif, dan blending paralel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Overhead transfer CPU→GPU sering mendominasi bila hanya menggambar beberapa garis kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan library produksi teruji (Skia, Cairo, Vello) untuk menggambar vektor kualitas cetak di produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengirim satu buffer bitmap <code>1920×1080</code> RGBA (<code>8,29 MB</code>) dari RAM ke VRAM setiap frame @ 60 FPS memakan bandwidth <code>497,7 MB/s</code>. Latihan: Hitung bandwidth per detik untuk <code>1280×720</code> RGBA @ 60 FPS.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Rasterizer CPU (Scanline/SIMD) vs GPU (Triangle/Compute); tidak mengulang 15.F, menyerahkan kelanjutan ke 16.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.F (Aksesibilitas Grafika 2D dan Dukungan High-Contrast Mode); menopang 16.B (Stride, Memory Alignment, dan Layout Baris Framebuffer).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengunggah ulang tekstur penuh tiap frame jika hanya sebagian kecil wilayah yang berubah. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>B. Stride, Memory Alignment, dan Layout Baris Framebuffer</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung indeks offset byte piksel <code>(x, y)</code> dengan memperhitungkan padding byte akhir baris (stride/pitch). Cara sebenarnya gambar 2D tersimpan linier dalam memori komputer satu dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyak API grafis menyelaraskan panjang baris ke kelipatan <code>4, 16, atau 256 byte</code> demi kecepatan SIMD/DMA.</li>
    <li>Asumsi bahwa stride selalu sama dengan <code>W × bpp</code> menyebabkan gambar tampak miring diagonal (skewed).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>offset(x, y) = y × stride + x × bytes_per_pixel</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan properti <code>pitch/stride/bytesPerRow</code> yang dikembalikan API alih-alih menghitung lebar sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gambar lebar <code>101 px</code> RGB24 (<code>303 B</code>) diselaraskan ke kelipatan 4 byte memiliki stride <code>304 B</code> (<code>1 byte</code> padding per baris). Latihan: Hitung offset piksel <code>(10, 5)</code> pada gambar tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Stride, Memory Alignment, dan Layout Baris Framebuffer; tidak mengulang 16.A, menyerahkan kelanjutan ke 16.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.A (Rasterizer CPU (Scanline/SIMD) vs GPU (Triangle/Compute)); menopang 16.C (Fixed-Point Arithmetic untuk Sistem Embedded Ringan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai fungsi <code>memcpy</code> satu blok raksasa saat menyalin gambar jika stride sumber dan tujuan berbeda. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Fixed-Point Arithmetic untuk Sistem Embedded Ringan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan penjumlahan, perkalian, dan konversi format <code>Q16.16</code> secara presisi dan cepat. Mengganti floating-point dengan integer berskala pada mikrokontroler tanpa unit FPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format <code>Q16.16</code> menyimpan 16 bit bagian bulat dan 16 bit pecahan (presisi <code>1/65.536 ≈ 0,000015</code>).</li>
    <li>Sangat berguna untuk jam tangan pintar, layar IoT, dan software rasterizer retro.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian Q16.16: <code>c = (int32)((int64(a) × int64(b)) >> 16)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cast sementara ke 64-bit saat mengalikan dua angka Q16.16 agar tidak terjadi overflow.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai float <code>3,5</code> dalam Q16.16 disimpan sebagai <code>3,5 × 65.536 = 229.376</code>. Latihan: Ubah angka <code>1,25</code> ke representasi integer Q16.16.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Fixed-Point Arithmetic untuk Sistem Embedded Ringan; tidak mengulang 16.B, menyerahkan kelanjutan ke 16.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.B (Stride, Memory Alignment, dan Layout Baris Framebuffer); menopang 16.D (Cache Locality dan Traversal Baris (Row-Major)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengalikan langsung dua integer 32-bit Q16.16 tanpa promosi 64-bit terlebih dahulu. Sumber: <em>Bresenham (1965) & Embedded Graphics Optimization Guides.</em></p>
  </details>
  <details>
  <summary><h3>D. Cache Locality dan Traversal Baris (Row-Major)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari cache miss parah saat memproses jutaan piksel filter atau fill gambar. Dampak urutan loop bersarang <code>for y / for x</code> terhadap kecepatan CPU L1/L2 cache.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPU membaca memori dalam blok cache line (umumnya <code>64 byte</code>); akses berurutan sepanjang baris memanfaatkan penuh blok tersebut.</li>
    <li>Mengiterasi kolom terlebih dahulu (<code>for x / for y</code>) melompat sebesar stride di tiap piksel sehingga memicu cache thrashing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu taruh sumbu <code>x</code> di loop paling dalam untuk array gambar row-major.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk filter 2D konvolusi separable, periksa apakah ukuran buffer melebihi L2 cache untuk menerapkan tiling blok kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gambar lebar <code>4096 px</code> RGBA (<code>16 KB/baris</code>), traversal kolom melompat <code>16 KB</code> di setiap langkah sehingga kecepatan bisa anjlok <code>5–10×</code> lebih lambat. Latihan: Urutkan loop paling cepat untuk array <code>img[y][x]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Cache Locality dan Traversal Baris (Row-Major); tidak mengulang 16.C, menyerahkan kelanjutan ke 16.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.C (Fixed-Point Arithmetic untuk Sistem Embedded Ringan); menopang 16.E (Profiling dan Pengukuran Kinerja Pipeline 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengiterasi sumbu vertikal di loop terdalam tanpa alasan pemrosesan memori khusus. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>E. Profiling dan Pengukuran Kinerja Pipeline 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca jumlah overdraw layar dan memisahkan batas CPU vs GPU pada aplikasi grafika 2D. Menetapkan metrik objektif (frame time ms, draw calls, fill rate, overdraw) sebelum melakukan optimasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Overdraw terjadi ketika piksel yang sama ditimpa berulang kali oleh lapisan semi-transparan penuh layar.</li>
    <li>Pada layar 1080p, <code>10</code> lapis background transparan berarti <code>20,7 juta</code> piksel dievaluasi setiap frame.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Fill_Load = W × H × faktor_overdraw × FPS</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkas area transparan kosong di sekitar sprite (tight mesh cropping) untuk memangkas fill rate terbuang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sprite <code>512×512</code> yang <code>60%</code> sudutnya transparan bila digambar dengan kotak polos membuang <code>~157.000</code> operasi shader per salinan. Latihan: Hitung jumlah evaluasi piksel per detik untuk <code>1280×720</code> @ <code>60 FPS</code> dengan overdraw <code>4×</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Profiling dan Pengukuran Kinerja Pipeline 2D; tidak mengulang 16.D, menyerahkan kelanjutan ke 17.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.D (Cache Locality dan Traversal Baris (Row-Major)); menopang 17.A (Uji Perpotongan Dua Segmen Garis 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan optimasi mikro loop CPU sebelum profiler membuktikan bahwa loop itu memang bottleneck. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Geometri Komputasional 2D Dasar untuk Grafika</h2></summary>

<p><strong>Catatan:</strong> Membahas uji perpotongan segmen, titik-dalam-poligon, serta convex hull sederhana yang menopang tool desain dan clipping.</p>

  <details>
  <summary><h3>A. Uji Perpotongan Dua Segmen Garis 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi parameter <code>t, u ∈ [0, 1]</code> dan menangani kasus khusus garis sejajar/kolinear. Menentukan apakah dan di mana dua segmen terbatas saling bersilangan menggunakan cross product.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua segmen berpotongan tepat jika kedua parameter persilangan berada di rentang tertutup <code>[0, 1]</code>.</li>
    <li>Lakukan uji AABB cepat terlebih dahulu untuk menolak pasangan yang jelas berjauhan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Denominator <code>D = (p2 - p1) × (q2 - q1)</code>; jika <code>|D| < ε</code> kedua segmen sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tangani kasus kolinear tumpang tindih memakai proyeksi sumbu terpanjang agar tidak melewatkan tabrakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Segmen <code>(0,0)–(4,4)</code> dan <code>(0,4)–(4,0)</code> memiliki <code>t = 0,5, u = 0,5</code> → berpotongan di <code>(2, 2)</code>. Latihan: Apakah <code>(0,0)–(2,2)</code> berpotongan dengan <code>(0,4)–(4,0)</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Uji Perpotongan Dua Segmen Garis 2D; tidak mengulang 16.E, menyerahkan kelanjutan ke 17.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.E (Profiling dan Pengukuran Kinerja Pipeline 2D); menopang 17.B (Uji Titik-dalam-Poligon (Ray Casting & Winding Number)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa toleransi float saat membandingkan titik ujung tepat di perpotongan. Sumber: <em>de Berg et al. (2008), Computational Geometry, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>B. Uji Titik-dalam-Poligon (Ray Casting & Winding Number)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode Ray Casting cepat vs Winding Number yang lebih tangguh untuk kasus tepi/vertex. Mendeteksi klik mouse atau tabrakan di dalam bentuk poligon tak beraturan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ray casting menembakkan sinar horizontal ke kanan dan menghitung jumlah sisi yang dipotong.</li>
    <li>Kasus rawan terjadi saat sinar tepat melewati titik puncak poligon; aturan setengah-terbuka mencegah hitungan ganda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan batas vertikal: uji <code>(y_1 > p_y) != (y_2 > p_y)</code> agar puncak tidak pernah terhitung dua kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan uji AABB bounding box poligon terlebih dahulu sebelum menguji tiap sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Poligon kotak <code>[0,10]×[0,10]</code> dengan titik uji <code>(5,5)</code> memotong tepat <code>1</code> sisi kanan (ganjil → di dalam). Latihan: Berapa sisi terpotong untuk titik <code>(-2,5)</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Uji Titik-dalam-Poligon (Ray Casting & Winding Number); tidak mengulang 17.A, menyerahkan kelanjutan ke 17.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.A (Uji Perpotongan Dua Segmen Garis 2D); menopang 17.C (Convex Hull 2D (Andrew's Monotone Chain)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan gunakan operator <code>≥</code> di kedua ujung sisi vertikal karena sinar di puncak akan menghitung 2 sisi sekaligus. Sumber: <em>de Berg et al. (2008), Computational Geometry, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Convex Hull 2D (Andrew's Monotone Chain)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan titik berdasarkan X lalu Y dan menyapu rantai bawah serta atas memakai uji belok kiri. Mencari pembungkus cembung terkecil dari sekumpulan titik untuk bounding shape atau seleksi vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Convex hull mengeliminasi cekungan sehingga sangat mempercepat uji tabrakan dan clipping kasar.</li>
    <li>Kompleksitas didominasi langkah pengurutan titik <code>O(n log n)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buang titik tengah dari stack selama <code>cross(p_akhir2, p_akhir1, p_baru) ≤ 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus titik duplikat terlebih dahulu agar hasil akhir tidak menyimpan vertex berimpit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari <code>5</code> titik <code>(0,0), (4,0), (4,4), (0,4), (2,2)</code>, titik tengah <code>(2,2)</code> dibuang sehingga tersisa <code>4</code> titik sudut persegi. Latihan: Apa urutan kompleksitas langkah penyapuan setelah pengurutan selesai?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Convex Hull 2D (Andrew's Monotone Chain); tidak mengulang 17.B, menyerahkan kelanjutan ke 17.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.B (Uji Titik-dalam-Poligon (Ray Casting & Winding Number)); menopang 17.D (Distance Field & Jarak Terpendek ke Poligon).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa bahwa ukuran stack ≥ 2 sebelum memanggil fungsi cross product saat pop. Sumber: <em>de Berg et al. (2008), Computational Geometry, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>D. Distance Field & Jarak Terpendek ke Poligon</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan proyeksi segmen terbatas dengan tanda titik-dalam-poligon untuk membangun peta jarak. Menghitung jarak absolut bertanda dari piksel mana pun ke batas poligon atau segmen garis untuk SDF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta jarak bertanda negatif di dalam bentuk dan positif di luar (atau terbalik sesuai konvensi).</li>
    <li>Sangat bermanfaat untuk membuat efek outline dinamis, shadow jatuh, dan glow di sekitar logo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>d_seg = ||P - (A + clamp(t, 0, 1) × (B - A))||</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasikan jarak ke kisaran spread (mis. <code>±16 px</code>) saat menyimpan ke tekstur SDF 8-bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik <code>P = (3, 4)</code> terhadap segmen <code>A=(0,0) → B=(10,0)</code> memproyeksi di <code>t = 0,3</code> titik <code>(3,0)</code> dengan jarak <code>4,0</code>. Latihan: Hitung jarak untuk <code>P = (-3, 4)</code> terhadap segmen sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Distance Field & Jarak Terpendek ke Poligon; tidak mengulang 17.C, menyerahkan kelanjutan ke 17.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.C (Convex Hull 2D (Andrew's Monotone Chain)); menopang 17.E (Penyederhanaan Polyline (Ramer-Douglas-Peucker)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan nilai parameter proyeksi <code>t</code> di luar <code>[0, 1]</code> saat menghitung jarak ke segmen terbatas. Sumber: <em>Green (2007), Improved Alpha-Tested Magnification for Vector Textures.</em></p>
  </details>
  <details>
  <summary><h3>E. Penyederhanaan Polyline (Ramer-Douglas-Peucker)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pembagian rekursif berbasis jarak tegak lurus maksimum terhadap ambang toleransi <code>ε</code>. Mengurangi ribuan titik coretan stylus/mouse menjadi beberapa puluh titik tanpa merusak bentuk asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sangat penting di aplikasi menggambar digital, peta GIS, dan ekspor SVG ringan.</li>
    <li>Toleransi <code>ε</code> lebih besar memangkas lebih banyak titik dengan risiko hilangnya detail sudut kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>d_max > ε</code>, pecah di titik terjauh dan rekursi kedua belah pihak; selain itu buang seluruh titik tengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan iterasi stack eksplisit atau batasi kedalaman rekursi untuk goresan stylus super panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>5</code> titik membentuk garis lurus dengan simpangan maksimum <code>0,3 px</code> dan toleransi <code>ε = 1,0 px</code> langsung disederhanakan menjadi <code>2</code> titik ujung saja (hemat <code>60%</code>). Latihan: Sebutkan 1 kasus kapan <code>ε = 0,5 px</code> terlalu besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Penyederhanaan Polyline (Ramer-Douglas-Peucker); tidak mengulang 17.D, menyerahkan kelanjutan ke 18.A, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.D (Distance Field & Jarak Terpendek ke Poligon); menopang 18.A (Galat Presisi Floating-Point dan Toleransi Epsilon).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyederhanakan jalur tertutup tanpa menandai titik mulai dan akhir sebagai terkunci. Sumber: <em>Douglas & Peucker (1973), Algorithms for the Reduction of the Number of Points.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Presisi Numerik, Debugging Visual, dan Pengujian Grafika 2D</h2></summary>

<p><strong>Catatan:</strong> Menyusun praktik rekayasa untuk mengatasi galat floating-point, memvisualisasikan grid piksel, dan menguji hasil rasterisasi.</p>

  <details>
  <summary><h3>A. Galat Presisi Floating-Point dan Toleransi Epsilon</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan perbandingan <code>|a - b| < ε</code> dan menjaga besar koordinat dekat asal. Mengapa perhitungan geometris eksak di atas kertas sering meleset 1 piksel di dalam program komputer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Float 32-bit hanya menyimpan sekitar <code>7</code> digit desimal signifikan; koordinat dunia <code>10⁷</code> kehilangan presisi sub-piksel.</li>
    <li>Untuk peta berskala global atau CAD presisi tinggi, hitung transformasi relatif terhadap kamera dalam 64-bit double.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi klasik 2D piksel: <code>ε = 10⁻⁴</code> s.d. <code>10⁻⁶</code> (untuk unit meter/dunia sesuaikan skala).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi posisi kamera dari posisi objek di CPU (double) sebelum mengirim ke shader GPU (float).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada koordinat float32 <code>x = 16.777.216 (2²⁴)</code>, jarak antar dua angka float bersebelahan membengkak menjadi <code>1,0</code> penuh sehingga gerak halus <code>0,5 px</code> membeku total! Latihan: Mengapa double64 (<code>53</code> bit mantissa) kebal pada skala peta bumi?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Galat Presisi Floating-Point dan Toleransi Epsilon; tidak mengulang 17.E, menyerahkan kelanjutan ke 18.B, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.E (Penyederhanaan Polyline (Ramer-Douglas-Peucker)); menopang 18.B (Katalog Bug Visual 2D dan Cara Mendiagnosisnya).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menguji persamaan geometris menggunakan operator <code>==</code> pada bilangan floating-point. Sumber: <em>Goldberg (1991), What Every Computer Scientist Should Know About Floating-Point Arithmetic.</em></p>
  </details>
  <details>
  <summary><h3>B. Katalog Bug Visual 2D dan Cara Mendiagnosisnya</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menautkan tiap gejala visual langsung ke langkah pipeline penyebabnya. Panduan cepat mengenali sumber artefak klasik: teks blur, dark fringe, garis terputus, dan seam tile.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Halo gelap di sekitar ikon transparan menandakan interpolasi straight alpha yang belum di-premultiply.</li>
    <li>Garis tipis 1 px abu-abu kusam menandakan kurangnya half-pixel offset <code>+0,5</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan gejala → akar: <code>Blur 1 px</code> → Offset; <code>Dark Fringe</code> → Alpha; <code>Seam Tile</code> → Inset UV; <code>Pita Langit</code> → Banding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tampilan perbesaran 800% (pixel inspector) untuk memeriksa nilai RGBA tiap piksel di tepi artefak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tepi garis horizontal selebar 1 px yang bernilai alfa <code>128</code> di dua baris bersebelahan adalah bukti klasik tidak adanya offset <code>+0,5</code>. Latihan: Apa penyebab utama gambar hasil baca memori tampak miring diagonal 1 piksel per baris?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Katalog Bug Visual 2D dan Cara Mendiagnosisnya; tidak mengulang 18.A, menyerahkan kelanjutan ke 18.C, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.A (Galat Presisi Floating-Point dan Toleransi Epsilon); menopang 18.C (Golden Image Testing dan Pengukuran Galat (PSNR / Diff)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menebak perbaikan dengan blur acak sebelum memeriksa nilai numerik RGBA piksel bermasalah. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>C. Golden Image Testing dan Pengukuran Galat (PSNR / Diff)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan gambar keluaran terhadap referensi (golden image) menggunakan toleransi per-piksel dan metrik PSNR. Pengujian regresi otomatis agar perubahan kode transformasi atau AA tidak merusak tampilan lama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda pembulatan float lintas GPU kadang menyebabkan perbedaan <code>±1/255</code> yang tetap layak diterima.</li>
    <li>Membuat gambar selisih (diff map) yang diperkuat <code>10×</code> membantu mata langsung melihat perubahan kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>MSE = (1/N) Σ (I - R)²</code>; <code>PSNR = 10 log₁₀(255² / MSE)</code> (dB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan golden test pada renderer perangkat lunak deterministik di CI agar tidak terpengaruh perbedaan driver GPU.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika MSE = <code>1,0</code> (rata-rata error 1 nilai 8-bit), <code>PSNR = 10 × log₁₀(65025) ≈ 48,13 dB</code> (sangat mirip secara visual). Latihan: Hitung PSNR jika MSE = <code>4,0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Golden Image Testing dan Pengukuran Galat (PSNR / Diff); tidak mengulang 18.B, menyerahkan kelanjutan ke 18.D, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.B (Katalog Bug Visual 2D dan Cara Mendiagnosisnya); menopang 18.D (Visualisasi Debug: Grid Piksel, Bounding Box, dan Normal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai perbandingan hash byte mentah PNG pada uji lintas sistem operasi tanpa toleransi kompresi/rounding. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>D. Visualisasi Debug: Grid Piksel, Bounding Box, dan Normal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar titik pivot, AABB, batas scissor, serta arah normal garis di atas kanvas produksi. Membuat overlay diagnostik sementara untuk memverifikasi akurasi transformasi, pivot, dan clipping.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Overlay warna kontras tinggi mempercepat debugging kesalahan urutan TRS atau hierarki parent-child.</li>
    <li>Tampilkan koordinat logis dan fisik kursor secara langsung di sudut layar saat mengkalibrasi DPR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Layer debug dirender paling akhir tanpa terpengaruh clip rect elemen yang sedang diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kemas seluruh fitur debug di balik toggle flag build agar tidak pernah bocor ke rilis pengguna akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggambar silang hijau tepat di titik pivot dan garis merah untuk AABB langsung menampakkan bila objek berputar terhadap sudut kiri-atas alih-alih pusat. Latihan: Sebutkan 3 overlay debug paling membantu pada editor vektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Visualisasi Debug: Grid Piksel, Bounding Box, dan Normal; tidak mengulang 18.C, menyerahkan kelanjutan ke 18.E, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.C (Golden Image Testing dan Pengukuran Galat (PSNR / Diff)); menopang 18.E (Kesiapan Transisi ke Grafika 3D (Buku 02)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melupakan pemulihan state warna/transform stack setelah selesai menggambar overlay debug. Sumber: <em>Hearn, Baker & Carithers (2010), Computer Graphics with OpenGL, ed. 4.</em></p>
  </details>
  <details>
  <summary><h3>E. Kesiapan Transisi ke Grafika 3D (Buku 02)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan padanan koordinat homogen 3×3 ke 4×4, perp dot ke cross product 3D, dan clipping ke frustum. Merangkum konsep 2D yang langsung meluas ke dimensi ketiga tanpa mengubah logika inti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks homogen 2D <code>3×3</code> naik satu dimensi menjadi <code>4×4</code> untuk Model, View, dan Projection 3D.</li>
    <li>Top-left fill rule, barisentrik, AA, dan compositing alfa tetap berlaku identik di tahap rasterisasi 3D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Padanan: <code>(x,y,1) → (x,y,z,1)</code>; <code>AABB 2D → AABB/Frustum 3D</code>; <code>Painter's Algo → Z-Buffer</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan penguasaan komposisi matriks TRS dan konversi sRGB–linear sudah solid sebelum memulai Buku 02.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2D matriks 3×3 punya <code>6</code> elemen bebas transformasi afin; pada 3D matriks 4×4 punya <code>12</code> elemen bebas afin. Latihan: Sebutkan 1 kelemahan Painter's Algorithm yang diselesaikan Z-buffer pada Buku 02.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Kesiapan Transisi ke Grafika 3D (Buku 02); tidak mengulang 18.D, menyerahkan kelanjutan ke 19.A, dan tidak membahas matriks 4×4/z-buffer 3D (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.D (Visualisasi Debug: Grid Piksel, Bounding Box, dan Normal); menopang 19.A (Arsitektur dan Spesifikasi Engine Mini 2D).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melompati konsep koordinat homogen dan premultiplied alpha karena keduanya sangat menentukan kualitas render 3D. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Proyek Akhir Terpadu: Engine Mini Vektor & Kanvas 2D</h2></summary>

<p><strong>Catatan:</strong> Merangkum seluruh materi Buku 01 dalam satu proyek bertahap: membangun renderer 2D terintegrasi lengkap dengan transformasi, clipping, dan antialiasing.</p>

  <details>
  <summary><h3>A. Arsitektur dan Spesifikasi Engine Mini 2D</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konvensi koordinat tunggal (Y-down atau Y-up), format piksel premultiplied RGBA, dan antarmuka perintah. Merancang struktur modul inti: Buffer Piksel, Matriks 3×3, Clipping, Rasterizer AA, dan Compositor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur bersih memisahkan logika matematis murni dari antarmuka tampilan (window/file PNG).</li>
    <li>Penggunaan format internal premultiplied RGBA linier menyederhanakan seluruh operator Porter-Duff.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target spesifikasi: kanvas <code>800×600</code> (<code>1,92 MB</code> RGBA8), DPR-aware, eksport PNG/PPM untuk verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun modul matematika (vektor 2D + matriks 3×3) terlebih dahulu lengkap dengan unit test determinan dan invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu frame <code>800×600</code> RGBA8 membutuhkan <code>800 × 600 × 4 = 1.920.000 B</code> (<code>1,92 MB</code> desimal). Latihan: Hitung ukuran buffer untuk <code>1024×768</code> RGBA8.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Arsitektur dan Spesifikasi Engine Mini 2D; tidak mengulang 18.E, menyerahkan kelanjutan ke 19.B, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.E (Kesiapan Transisi ke Grafika 3D (Buku 02)); menopang 19.B (Implementasi Primitif: Garis Wu, Lingkaran, dan Poligon Filled).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggabungkan logika perkalian matriks, clipping, dan penulisan piksel menjadi satu fungsi raksasa. Sumber: <em>Hughes et al. (2013), Computer Graphics: Principles and Practice, ed. 3.</em></p>
  </details>
  <details>
  <summary><h3>B. Implementasi Primitif: Garis Wu, Lingkaran, dan Poligon Filled</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kesesuaian sambungan tepi, aturan even-odd/nonzero, serta konsistensi ketebalan garis. Menggabungkan algoritma Bresenham/Xiaolin Wu, Midpoint lingkaran, dan scan-line poligon ke dalam API tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sediakan saklar pembanding antara rasterisasi biner (Bresenham) dan antialiased (Xiaolin Wu) untuk validasi visual.</li>
    <li>Integrasikan pemotongan Cohen-Sutherland/Liang-Barsky sebelum piksel garis digambar ke buffer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur panggilan: <code>transform(M) → clip(viewport) → rasterize(AA) → blend(Porter-Duff)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan tes batas ekstrem: garis vertikal, garis panjang di luar layar, dan poligon cekung berbentuk bintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggambar bintang 5 dengan radius luar <code>100 px</code> menguji transformasi rotasi <code>72°</code> (<code>360°/5</code>), clipping tepi, dan perbedaan Even-Odd vs Nonzero. Latihan: Sebutkan sudut kelipatan untuk heksagon beraturan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Implementasi Primitif: Garis Wu, Lingkaran, dan Poligon Filled; tidak mengulang 19.A, menyerahkan kelanjutan ke 19.C, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.A (Arsitektur dan Spesifikasi Engine Mini 2D); menopang 19.C (Integrasi Scene Graph, Kamera 2D, dan Kurva Bézier).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menulis piksel langsung ke indeks array tanpa verifikasi batas <code>0 ≤ x < W</code> dan <code>0 ≤ y < H</code>. Sumber: <em>Wu (1991); Bresenham (1965); Foley et al. (1995).</em></p>
  </details>
  <details>
  <summary><h3>C. Integrasi Scene Graph, Kamera 2D, dan Kurva Bézier</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pembagian subdivisi de Casteljau dan tumpukan matriks <code>save()/restore()</code>. Menghidupkan hierarki parent-child (mis. jam analog/lengan robot 2D) lengkap dengan zoom kamera dan kurva.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu adegan uji berupa panel UI berlogo vektor dan karakter lengan bersegmen membuktikan seluruh fitur bekerja serasi.</li>
    <li>Interaksi zoom-to-cursor memvalidasi invers matriks View 2D secara langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tes integrasi: putar bahu <code>+30°</code> dan siku <code>-45°</code> sehingga ujung jari berada di posisi dunia yang sesuai perhitungan manual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan toleransi flattening kurva sebagai parameter dinamis agar kualitas tetap tajam saat zoom <code>4×</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lengan atas panjang <code>100</code> di sudut <code>0°</code> dan lengan bawah panjang <code>80</code> di sudut relatif <code>90°</code> menempatkan ujung jari di <code>(100, 80)</code>. Latihan: Hitung posisi ujung jari bila lengan atas diputar ke <code>90°</code> (lengan bawah tetap relatif <code>90°</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Integrasi Scene Graph, Kamera 2D, dan Kurva Bézier; tidak mengulang 19.B, menyerahkan kelanjutan ke 19.D, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.B (Implementasi Primitif: Garis Wu, Lingkaran, dan Poligon Filled); menopang 19.D (Pencampuran Lapisan, Gamma Correction, dan Teks SDF).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa mereset matriks tumpukan setelah setiap frame selesai dirender. Sumber: <em>Marschner & Shirley (2021), Fundamentals of Computer Graphics, ed. 5.</em></p>
  </details>
  <details>
  <summary><h3>D. Pencampuran Lapisan, Gamma Correction, dan Teks SDF</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kualitas tepi teks dan gradien sebelum dan sesudah koreksi gamma diterapkan. Menyempurnakan hasil akhir dengan blending Source-Over linier, label teks SDF tajam, dan ekspor sRGB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menampilkan dua panel berdampingan (sRGB blending vs Linear blending) memperlihatkan bukti nyata manfaat ruang linier.</li>
    <li>Tambahkan dithering halus pada latar gradien agar bebas pita banding 8-bit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur akhir: buffer linier float → konversi <code>sRGB</code> → dithering <code>±0,5 LSB</code> → kuantisasi <code>uint8</code> → simpan PNG.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur rasio kontras teks terhadap latar menggunakan rumus WCAG 2.2 (≥ <code>4,5:1</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transisi warna merah ke hijau di ruang linier mempertahankan kecerahan tengah yang hidup, bukan pita cokelat kusam seperti pada ruang sRGB naif. Latihan: Sebutkan 2 uji visual wajib untuk memverifikasi premultiplied alpha.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Pencampuran Lapisan, Gamma Correction, dan Teks SDF; tidak mengulang 19.C, menyerahkan kelanjutan ke 19.E, dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.C (Integrasi Scene Graph, Kamera 2D, dan Kurva Bézier); menopang 19.E (Benchmark, Golden Test, dan Dokumentasi Portofolio).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan kuantisasi 8-bit sebelum operasi dithering dan konversi sRGB selesai. Sumber: <em>IEC 61966-2-1; Porter & Duff (1984); Green (2007).</em></p>
  </details>
  <details>
  <summary><h3>E. Benchmark, Golden Test, dan Dokumentasi Portofolio</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun laporan pengujian berisi angka ms/frame, hasil diff test PSNR, dan tangkapan layar perbandingan. Mengevaluasi performa frame time, akurasi terhadap gambar referensi, serta merangkum pelajaran kunci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat waktu per tahap pipeline (transform, clip, raster, blend) untuk melihat area optimasi paling bernilai.</li>
    <li>Sertakan tangkapan layar pembesaran 800% tepi garis Bresenham vs Xiaolin Wu sebagai dokumentasi teknis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target awal CPU single-thread: adegan uji <code>500</code> primitif <code>800×600</code> selesai <code>< 16,67 ms</code> (setara 60 FPS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan kode sumber, berkas golden PNG, dan skrip tes regresi agar siap dikembangkan menuju proyek 3D Buku 02.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tahap rasterisasi memakan <code>12 ms</code> dari total <code>14 ms</code> (<code>85,7%</code>), optimasi SIMD/fixed-point layak difokuskan ke sana dibanding memoles kode clipping (<code>0,3 ms</code>). Latihan: Tulis 3 metrik utama yang wajib dicantumkan di laporan portofolio Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Benchmark, Golden Test, dan Dokumentasi Portofolio; tidak mengulang 19.D, menyerahkan kelanjutan ke Buku 02 (Grafika 3D), dan tidak membahas shader/rendering 3D (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.D (Pencampuran Lapisan, Gamma Correction, dan Teks SDF); menopang Jembatan menuju Buku 02 (Grafika 3D: Vertex, Matrix, dan Pipeline).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan merilis kode tanpa minimal satu pengujian otomatis PSNR terhadap golden image. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em></p>
  </details>
</details>
