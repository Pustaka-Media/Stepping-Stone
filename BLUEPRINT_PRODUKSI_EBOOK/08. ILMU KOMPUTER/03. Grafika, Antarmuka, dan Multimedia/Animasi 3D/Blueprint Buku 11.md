<h1>Rendering 3D: Cycles hingga Unreal Engine</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Rendering 3D produksi lintas mesin (Blender Cycles, Blender Eevee Next, Unity URP/HDRP, dan Unreal Engine 5 Nanite/Lumen), pencahayaan fotografi dan sinematografi, atmosfer volumetrik, manajemen warna (Linear, ACES, AgX), AOV dan compositing multi-layer OpenEXR, kamera fisik sinematik, alur kerja film/game/ArchViz, pipeline studio animasi Indonesia, optimasi dan QC, serta integrasi OpenUSD/MaterialX. TIDAK membahas penulisan kode shader tingkat rendah GLSL/HLSL (Buku 01–06), rigging dan keyframe dasar (Buku 07–08), simulasi fisika penuh (Buku 09), maupun akuisisi motion capture (Buku 10).</p>

<details>
<summary><h2>Bab 1: Peta Cakupan dan Evolusi Rendering 3D</h2></summary>

<p><strong>Catatan:</strong> Menetapkan batas cakupan Buku 11 terhadap Buku 01–06 (shader) dan Buku 07–10 (animasi), spektrum offline hingga real-time, serta arsitektur pipeline rendering.</p>

  <details>
  <summary><h3>A. Posisi Rendering 3D terhadap Rumpun Animasi dan Grafika Komputer</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan lingkup Buku 11 pada produksi gambar akhir (Blender Cycles, Eevee, Unity URP/HDRP, Unreal Engine 5) tanpa mengulang teori kode shader Buku 01–06. Pemetaan batas disiplin produksi rendering akhir terhadap rigging, keyframe, simulasi, mocap, dan teori shader tingkat rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aset dari Buku 07–10 masuk ke tahap look-dev, tata cahaya, rendering, dan manajemen warna.</li>
    <li>Buku 11 fokus pada penggunaan mesin render produksi, bukan penulisan kode GLSL/HLSL dasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur produksi: Rigging/Animasi (Buku 07–08) → Simulasi & Mocap (Buku 09–10) → Look-Dev & Lighting → Rendering → Compositing & Color.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan berkas aset geometri/animasi (USD/Alembic) dari berkas lighting scene agar pembaruan aset tidak merusak setup lampu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adegan <code>240 frame</code> @ <code>24 FPS</code> = <code>10 s</code>; jika <code>1 frame</code> Cycles butuh <code>45 s</code>, total render tunggal = <code>240 × 45 = 10.800 s = 3 jam</code>. Latihan: Hitung waktu render <code>180 frame</code> @ <code>30 s/frame</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Posisi Rendering 3D terhadap Rumpun Animasi dan Grafika Komputer (Bab 1: Peta Cakupan dan Evolusi Rendering 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Awal Buku 11 (pasca Buku 07–10); menopang 1.B (Rendering Offline (Path Tracing) vs Real-Time (Rasterisasi & Hybrid)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur revisi kode shader kustom di dalam scene layout final produksi. Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Rendering Offline (Path Tracing) vs Real-Time (Rasterisasi & Hybrid)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan trade-off waktu per frame, akurasi cahaya global, serta target aplikasi film, game, dan arsitektur. Perbedaan fundamental arsitektur komputasi antara akurasi fisik penuh dan anggaran milidetik per frame.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Offline path tracing mengintegralkan jutaan lintasan cahaya per piksel dengan waktu detik hingga jam per frame.</li>
    <li>Real-time menargetkan <code>16,67 ms</code> (60 FPS) atau <code>33,33 ms</code> (30 FPS) memakai rasterisasi, ray tracing selektif, dan denoiser temporal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran waktu frame: <code>T_frame = 1000 / FPS</code> (ms). Contoh: 60 FPS → <code>16,67 ms</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kebutuhan proyek: akurasi fisik penuh → Cycles/Arnold; interaktivitas & iterasi cepat → Eevee/Unity/UE5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target <code>120 FPS</code> memberi anggaran <code>1000 / 120 = 8,33 ms/frame</code>; jika lighting memakan <code>3,5 ms</code>, tersisa <code>4,83 ms</code> untuk geometri, AI, dan post-process. Latihan: Hitung sisa anggaran pada <code>60 FPS</code> bila pass render memakan <code>11,2 ms</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Rendering Offline (Path Tracing) vs Real-Time (Rasterisasi & Hybrid) (Bab 1: Peta Cakupan dan Evolusi Rendering 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.A (Posisi Rendering 3D terhadap Rumpun Animasi dan Grafika Komputer); menopang 1.C (Peta Mesin Render Utama: Cycles, Eevee, Unity URP/HDRP, dan UE5).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menuntut akurasi kaustik tak bias dari rasterisasi tanpa trik aproksimasi. Sumber: <em>Akenine-Möller, Haines & Hoffman (2018), Real-Time Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Peta Mesin Render Utama: Cycles, Eevee, Unity URP/HDRP, dan UE5</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih mesin render yang tepat berdasarkan skala tim, spesifikasi perangkat keras, dan platform distribusi. Karakteristik arsitektur, ekosistem, dan kecocokan produksi empat keluarga mesin render utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blender Cycles unggul untuk path tracing produksi kecil–menengah dengan integrasi langsung ke DCC.</li>
    <li>Eevee dan Unity URP cocok untuk proyek stylized/mobile, sedangkan HDRP dan UE5 (Lumen/Nanite) menyasar visual fotorealistik real-time.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan: Target Platform × Kebutuhan GI Dinamis × Anggaran Perangkat Keras × Waktu Iterasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu hero shot yang sama di dua mesin kandidat sebelum mengunci pipeline produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adegan interior dengan <code>40</code> lampu area pada <code>1080p</code>: Eevee merender <code>0,4 s/frame</code>, Cycles <code>256 spp</code> butuh <code>28 s/frame</code> (rasio <code>70×</code>). Latihan: Bandingkan total waktu <code>300 frame</code> kedua mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Peta Mesin Render Utama: Cycles, Eevee, Unity URP/HDRP, dan UE5 (Bab 1: Peta Cakupan dan Evolusi Rendering 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.B (Rendering Offline (Path Tracing) vs Real-Time (Rasterisasi & Hybrid)); menopang 1.D (Besaran Radiometri Inti untuk Seniman Lighting).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memindahkan scene antara Blender dan UE5 tanpa memverifikasi skala unit (meter vs sentimeter). Sumber: <em>Blender Manual — Render Engines (Cycles & Eevee); Epic Games UE5 Docs.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Besaran Radiometri Inti untuk Seniman Lighting</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan parameter fisik lampu di perangkat lunak render dengan intensitas cahaya dunia nyata. Pemahaman praktis tentang radiant flux, irradiance, radiance, dan satuan fotometrik (lumen, lux, candela).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Flux (<code>Φ</code>, watt atau lumen) mengukur total energi cahaya yang dipancarkan sumber per detik.</li>
    <li>Irradiance (<code>E = dΦ / dA</code>, W/m² atau lux) mengukur cahaya jatuh per luas permukaan; radiance (<code>L</code>) mengukur cahaya per sudut ruang dan luas terproyeksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kuadrat terbalik untuk sumber titik isotropik: <code>E = I / d²</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satuan fisik (lumen/candela/nit) agar pencahayaan tetap konsisten saat jarak kamera dan ukuran lampu berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu titik <code>400 cd</code> pada jarak <code>2 m</code> memberi iluminansi <code>400 / 2² = 100 lux</code>; pada <code>4 m</code> turun menjadi <code>400 / 16 = 25 lux</code>. Latihan: Hitung iluminansi pada jarak <code>5 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Besaran Radiometri Inti untuk Seniman Lighting (Bab 1: Peta Cakupan dan Evolusi Rendering 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.C (Peta Mesin Render Utama: Cycles, Eevee, Unity URP/HDRP, dan UE5); menopang 1.E (Persamaan Rendering Kajiya Secara Intuitif).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan nilai intensitas sembarang sambil mengubah exposure kamera secara acak. Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Rendering Kajiya Secara Intuitif</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran emisi, BRDF, suku kosinus, dan cahaya datang dalam menentukan warna akhir setiap piksel. Makna fisik tiap suku dalam persamaan rendering tanpa terjebak penurunan integral mendalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cahaya keluar <code>L_o</code> adalah jumlah emisi permukaan ditambah integral cahaya datang <code>L_i</code> dikalikan reflektansi <code>f_r</code> dan <code>cos θ_i</code>.</li>
    <li>Mesin path tracing menaksir integral belahan bola tersebut menggunakan sampel acak Monte Carlo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>L_o(x, ω_o) = L_e(x, ω_o) + ∫_Ω f_r(x, ω_i, ω_o) L_i(x, ω_i) (n · ω_i) dω_i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemahaman suku kosinus dan <code>f_r</code> untuk mendiagnosis permukaan yang terlalu gelap atau kehilangan pantulan sudut miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <code>L_e = 0</code>, <code>f_r = 0,2</code> konstan (Lambertian <code>ρ = 0,628</code>), cahaya sejajar <code>L_i = 5</code> pada <code>θ_i = 60°</code> (<code>cos 60° = 0,5</code>), kontribusi langsung = <code>0,2 × 5 × 0,5 = 0,5</code>. Latihan: Hitung ulang untuk <code>θ_i = 0°</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Persamaan Rendering Kajiya Secara Intuitif (Bab 1: Peta Cakupan dan Evolusi Rendering 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.D (Besaran Radiometri Inti untuk Seniman Lighting); menopang 2.A (Penelusuran Sinar Primer, Sekunder, dan Pantulan (Bounces)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan suku kosinus saat mengevaluasi kecerahan lampu yang datang miring. Sumber: <em>Kajiya (1986), The Rendering Equation; Pharr, Jakob & Humphreys (2023).</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dasar Path Tracing dan Sampling Monte Carlo</h2></summary>

<p><strong>Catatan:</strong> Membedah bagaimana mesin render offline menaksir persamaan rendering, mengontrol varians/noise, dan mengoptimalkan bounce cahaya.</p>

  <details>
  <summary><h3>A. Penelusuran Sinar Primer, Sekunder, dan Pantulan (Bounces)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konfigurasi batas bounce (diffuse, glossy, transmission, volume) yang efisien tanpa mengorbankan realisme. Mekanisme penembakan sinar dari kamera menuju scene hingga menemukan sumber cahaya atau batas pantulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinar primer menentukan geometri tampak pertama; sinar sekunder (shadow, diffuse, specular, transmission) menyumbangkan pencahayaan tidak langsung.</li>
    <li>Pantulan berlebih di ruang tertutup memperlama render, tetapi pemangkasan ekstrem membuat sudut ruangan gelap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kontribusi per piksel adalah jumlah rata-rata dari <code>N</code> lintasan (paths) sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan bounce diffuse terlebih dahulu pada adegan interior terang (<code>4–8</code>), dan transmission tinggi (<code>8–12</code>) untuk kaca berlapis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>1920×1080</code> (<code>2.073.600 piksel</code>) dengan <code>128 spp</code>, jumlah sinar primer saja = <code>265.420.800 sinar</code>. Latihan: Hitung sinar primer pada <code>3840×2160</code> @ <code>64 spp</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Penelusuran Sinar Primer, Sekunder, dan Pantulan (Bounces) (Bab 2: Dasar Path Tracing dan Sampling Monte Carlo); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 1.E (Persamaan Rendering Kajiya Secara Intuitif); menopang 2.B (Varians, Noise, dan Konvergensi Monte Carlo).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel max bounces 0 untuk diffuse pada interior yang hanya diterangi cahaya jendela. Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Varians, Noise, dan Konvergensi Monte Carlo</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merencanakan anggaran sampel berdasarkan batas konvergensi statistik sebelum memutuskan memakai denoiser. Hubungan akar kuadrat antara jumlah sampel per piksel (SPP) dan penurunan noise gambar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpangan baku noise Monte Carlo turun sebanding dengan <code>1 / √N</code>.</li>
    <li>Memotong noise hingga separuhnya membutuhkan peningkatan jumlah sampel menjadi <code>4×</code> lipat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>σ(N) = σ_1 / √N</code>; rasio sampel untuk penurunan noise faktor <code>k</code> adalah <code>N_baru = k² × N_awal</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pada <code>64 spp</code> dan <code>256 spp</code> untuk mengukur area paling lambat konvergen sebelum menjalankan render final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>100 spp</code> menghasilkan noise <code>0,08</code>, mencapai noise <code>0,02</code> (turun <code>4×</code>) butuh <code>100 × 4² = 1.600 spp</code>. Latihan: Berapa spp untuk menurunkan noise dari <code>0,06</code> ke <code>0,03</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Varians, Noise, dan Konvergensi Monte Carlo (Bab 2: Dasar Path Tracing dan Sampling Monte Carlo); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.A (Penelusuran Sinar Primer, Sekunder, dan Pantulan (Bounces)); menopang 2.C (Importance Sampling dan Multiple Importance Sampling (MIS)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggandakan sampel dari 1.000 ke 2.000 spp lalu berharap noise turun separuhnya (hanya turun ~29%). Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Importance Sampling dan Multiple Importance Sampling (MIS)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaktifkan dan menyetel sampling adaptif pada lampu area, HDRI lingkungan, dan material mengkilap. Teknik mengarahkan sinar sampel ke arah sumber cahaya atau lobe BRDF yang paling berkontribusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Importance sampling menekan varians dengan menyesuaikan PDF sampling terhadap distribusi energi.</li>
    <li>MIS (Veach) menggabungkan sampling lampu dan sampling BRDF agar permukaan kasar maupun cermin sama-sama bersih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bobot heuristic keseimbangan Veach: <code>w_i(x) = p_i(x) / Σ_j p_j(x)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan opsi Multiple Importance Sampling aktif pada World HDRI berukuran tinggi di Cycles.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dua strategi sampling memberi PDF <code>p_1 = 0,8</code> dan <code>p_2 = 0,2</code>, bobot MIS strategi 1 = <code>0,8 / (0,8 + 0,2) = 0,8</code>. Latihan: Hitung bobot jika <code>p_1 = 0,3</code> dan <code>p_2 = 0,9</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Importance Sampling dan Multiple Importance Sampling (MIS) (Bab 2: Dasar Path Tracing dan Sampling Monte Carlo); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.B (Varians, Noise, dan Konvergensi Monte Carlo); menopang 2.D (Adaptive Sampling dan Ambang Batas Noise).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mematikan MIS pada lampu area besar yang berdekatan dengan permukaan logam kasar. Sumber: <em>Veach (1997), Robust Monte Carlo Methods; Pharr, Jakob & Humphreys (2023).</em>.</p>
  </details>
  <details>
  <summary><h3>D. Adaptive Sampling dan Ambang Batas Noise</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi min samples, max samples, dan noise threshold untuk memangkas waktu render 30–60%. Alokasi sampel dinamis agar area polos cepat berhenti sementara area bayangan kompleks menerima lebih banyak sinar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Adaptive sampling menghentikan penembakan sinar pada piksel yang varians relatifnya sudah di bawah ambang batas.</li>
    <li>Tetapkan min samples (mis. <code>32–64</code>) agar area gelap tidak berhenti prematur karena kebetulan hitam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi berhenti: <code>error_est(x) < threshold</code> setelah <code>N ≥ N_min</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan threshold <code>0,01–0,02</code> untuk render final dan <code>0,05</code> untuk preview look-dev.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>60%</code> piksel berhenti di <code>128 spp</code> dan <code>40%</code> lanjut hingga <code>512 spp</code>, rata-rata sampel = <code>0,6×128 + 0,4×512 = 281,6 spp</code> (hemat <code>45%</code> dibanding <code>512 spp</code> penuh). Latihan: Hitung rata-rata bila rasio <code>70%/30%</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Adaptive Sampling dan Ambang Batas Noise (Bab 2: Dasar Path Tracing dan Sampling Monte Carlo); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.C (Importance Sampling dan Multiple Importance Sampling (MIS)); menopang 2.E (Fireflies, Clamping, dan Pengelolaan Energi Ekstrem).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel noise threshold terlalu tinggi (mis. 0,2) saat merender animasi karena memicu flickering. Sumber: <em>Blender Manual — Cycles Sampling & Adaptive Sampling.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Fireflies, Clamping, dan Pengelolaan Energi Ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menekan fireflies tanpa merusak kontras highlight HDR dan akurasi pantulan specular. Penyebab titik terang tunggal (fireflies) pada jalur reflektif-difus dan teknik penanganannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fireflies muncul ketika sampel berprobabilitas sangat kecil menabrak sumber cahaya super terang.</li>
    <li>Clamping indirect light memangkas energi ekstrem tetapi berpotensi menggelapkan pantulan tidak langsung bila terlalu agresif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>L_clamped = min(L_indirect, C_max)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan penggunaan Filter Glossy kecil (<code>0,1–0,5</code>) dan indirect clamping moderat (<code>5–10</code>) sebelum memotong direct light.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sampel tunggal bernilai <code>120</code> di antara <code>63</code> sampel bernilai <code>1</code> menghasilkan rata-rata <code>(120 + 63)/64 = 2,86</code>; setelah clamp di <code>10</code> menjadi <code>(10 + 63)/64 = 1,14</code>. Latihan: Hitung rata-rata dengan clamp di <code>20</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Fireflies, Clamping, dan Pengelolaan Energi Ekstrem (Bab 2: Dasar Path Tracing dan Sampling Monte Carlo); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.D (Adaptive Sampling dan Ambang Batas Noise); menopang 3.A (Workflow Metallic-Roughness vs Specular-Glossiness).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan clamping direct light terlalu rendah karena memotong detail highlight lampu studio. Sumber: <em>Blender Manual — Light Paths & Clamping.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Pipeline PBR dan Material Produksi</h2></summary>

<p><strong>Catatan:</strong> Membahas alur kerja authoring tekstur dan parameter Principled BSDF / PBR standar tanpa mengulang penulisan kode shader (Buku 01–06).</p>

  <details>
  <summary><h3>A. Workflow Metallic-Roughness vs Specular-Glossiness</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih dan menjaga konsistensi set peta tekstur antara Blender, Substance, Unity, dan Unreal Engine. Dua konvensi tekstur PBR standar industri serta konversi antar mesin render.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metallic-Roughness memakai Base Color, Metallic, dan Roughness sehingga hemat memori dan intuitif untuk material dielektrik maupun logam.</li>
    <li>Specular-Glossiness memberi kontrol warna pantulan F0 eksplisit tetapi lebih rawan melanggar konservasi energi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi konversi: <code>Roughness = 1 - Glossiness</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ruang warna Non-Color/Linear untuk peta Metallic, Roughness, Normal, dan Ambient Occlusion; sRGB hanya untuk Base Color.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta Glossiness <code>0,35</code> (9-bit/8-bit: <code>89/255</code>) dikonversi ke Roughness = <code>1 - 0,35 = 0,65</code> (<code>166/255</code>). Latihan: Konversi nilai 8-bit <code>204</code> pada Glossiness ke nilai Roughness 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Workflow Metallic-Roughness vs Specular-Glossiness (Bab 3: Arsitektur Pipeline PBR dan Material Produksi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 2.E (Fireflies, Clamping, dan Pengelolaan Energi Ekstrem); menopang 3.B (Konservasi Energi dan Pengaturan Principled BSDF).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memuat peta Roughness atau Normal dalam color space sRGB karena merusak kurva gamma material. Sumber: <em>Akenine-Möller, Haines & Hoffman (2018), Real-Time Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Konservasi Energi dan Pengaturan Principled BSDF</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur parameter Base Color, Metallic, Roughness, IOR, Coat, dan Sheen pada Principled BSDF secara realistis. Menjaga jumlah energi pantulan dan transmisi agar tidak melebihi cahaya datang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konservasi energi memastikan material terang tidak tampak menyala sendiri di bawah cahaya normal.</li>
    <li>Albedo realistis dielektrik umumnya berada di rentang <code>0,04–0,85</code> (linier), misalnya arang gelap ~<code>0,04</code> dan salju segar ~<code>0,80</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan albedo aman (sRGB 8-bit): sekitar <code>30–240</code> untuk menghindari kliping atau kehilangan detail bayangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai IOR terukur (air <code>1,333</code>, kaca <code>1,52</code>, plastik <code>1,49</code>) dibanding menebak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Base Color linier <code>0,98</code> memantulkan hampir seluruh cahaya sehingga bayangan lokal hilang dan noise bounce membengkak. Latihan: Ubah sRGB <code>230</code> (<code>230/255 = 0,902</code>) ke linier dengan aproksimasi <code>x^2,2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Konservasi Energi dan Pengaturan Principled BSDF (Bab 3: Arsitektur Pipeline PBR dan Material Produksi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.A (Workflow Metallic-Roughness vs Specular-Glossiness); menopang 3.C (Normal Map, Bump Map, dan Konvensi OpenGL vs DirectX).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai nilai Base Color murni (0,0,0) atau putih murni (1,1,1) pada material realistis. Sumber: <em>Blender Manual — Principled BSDF; Burley (2012), Physically Based Shading at Disney.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Normal Map, Bump Map, dan Konvensi OpenGL vs DirectX</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani orientasi saluran hijau (Y+ OpenGL vs Y- DirectX) saat memindahkan aset antar DCC dan game engine. Perbedaan penyimpanan arah normal permukaan dan dampaknya terhadap bayangan mikro-detail.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blender dan Unity memakai Normal Map OpenGL (<code>Y+</code> atas), sedangkan Unreal Engine secara default memakai DirectX (<code>Y-</code> bawah).</li>
    <li>Salah konvensi saluran hijau membuat detail baut/cekungan tampak terbalik saat disinari dari atas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi saluran hijau 8-bit: <code>G_DX = 255 - G_GL</code> (atau <code>1,0 - G_GL</code> pada float).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan opsi Flip Green Channel pada detail tekstur Unreal Engine jika sumber tekstur diekspor sebagai OpenGL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Piksel normal OpenGL bernilai RGB <code>(128, 200, 230)</code> dikonversi ke DirectX menjadi <code>(128, 55, 230)</code>. Latihan: Konversi RGB <code>(100, 64, 240)</code> dari DirectX ke OpenGL.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Normal Map, Bump Map, dan Konvensi OpenGL vs DirectX (Bab 3: Arsitektur Pipeline PBR dan Material Produksi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.B (Konservasi Energi dan Pengaturan Principled BSDF); menopang 3.D (Subsurface Scattering (SSS) untuk Kulit, Lilin, dan Organik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan sRGB atau kompresi BC1 pada tangent-space normal map (gunakan BC5/Normalmap). Sumber: <em>Unreal Engine Docs — Normal Map Compression & Flip Green Channel.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Subsurface Scattering (SSS) untuk Kulit, Lilin, dan Organik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur skala radius SSS (RGB) dan weight agar telinga, hidung, daun, atau lilin tampak hidup tanpa menjadi buram. Pencahayaan tembus pandang dangkal akibat hamburan cahaya di bawah permukaan material dielektrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kulit manusia, cahaya merah menembus lebih jauh daripada hijau dan biru sehingga pinggir bayangan tampak hangat.</li>
    <li>Skala SSS sangat bergantung pada ukuran fisik objek dalam meter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang jalur rata-rata hamburan: <code>l_mfp = 1 / σ_t</code>; radius SSS harus diskalakan mengikuti ukuran dunia objek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dimensi objek (mis. tinggi kepala ~<code>0,22–0,25 m</code>) sebelum menyetel radius SSS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika radius RGB disetel <code>(1,0, 0,2, 0,1)</code> dengan scale <code>0,01 m</code>, jarak hamburan merah = <code>10 mm</code>, hijau = <code>2 mm</code>, biru = <code>1 mm</code>. Latihan: Hitung jarak hamburan jika scale dinaikkan ke <code>0,02 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Subsurface Scattering (SSS) untuk Kulit, Lilin, dan Organik (Bab 3: Arsitektur Pipeline PBR dan Material Produksi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.C (Normal Map, Bump Map, dan Konvensi OpenGL vs DirectX); menopang 3.E (Material Transmisif, Kaca Tipis vs Tebal, dan Dispersi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa Apply Scale pada objek di Blender sebelum menyetel radius SSS. Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Material Transmisif, Kaca Tipis vs Tebal, dan Dispersi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih shader/opsi Thin Surface vs Volumetric Refraction agar tidak terjadi distorsi lensa atau noise berlebih. Perilaku refraksi cahaya melalui volume solid vs lembar kaca tipis untuk jendela arsitektur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaca tebal membutuhkan ketebalan geometri solid dan dua permukaan agar sinar masuk-keluar sesuai hukum Snell.</li>
    <li>Untuk kaca jendela tipis atau real-time, opsi Thin/Refraction murah menghindari bayangan gelap pekat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Snell: <code>n_1 sin θ_1 = n_2 sin θ_2</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan Shadow Trick/Transparent Shadows untuk kaca jendela arsitektur di Cycles bila caustics penuh tidak diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinar masuk dari udara (<code>n_1 = 1,0</code>) ke kaca (<code>n_2 = 1,5</code>) pada <code>θ_1 = 30°</code> (<code>sin 30° = 0,5</code>): <code>sin θ_2 = 0,5 / 1,5 = 0,333</code> → <code>θ_2 ≈ 19,5°</code>. Latihan: Hitung <code>θ_2</code> untuk air (<code>n_2 = 1,333</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Material Transmisif, Kaca Tipis vs Tebal, dan Dispersi (Bab 3: Arsitektur Pipeline PBR dan Material Produksi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.D (Subsurface Scattering (SSS) untuk Kulit, Lilin, dan Organik); menopang 4.A (Arsitektur Backend Komputasi: CPU, CUDA, OptiX, HIP, dan Metal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaruh kaca jendela satu bidang polos ke material refraksi padat tanpa ketebalan atau mode thin-walled. Sumber: <em>Blender Manual — Glass BSDF & Principled BSDF Transmission.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Blender Cycles untuk Look-Dev dan Produksi Film</h2></summary>

<p><strong>Catatan:</strong> Menguasai konfigurasi praktis Blender Cycles (CPU/GPU/OptiX/HIP/Metal), denoiser, dan pipeline OpenUSD/Alembic.</p>

  <details>
  <summary><h3>A. Arsitektur Backend Komputasi: CPU, CUDA, OptiX, HIP, dan Metal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan pengaturan Render Devices dan memori GPU/VRAM untuk adegan berat. Perbedaan performa akselerasi perangkat keras untuk BVH traversal dan ray intersection di Cycles.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>OptiX (NVIDIA RT Cores) mempercepat penelusuran sinar <code>2–4×</code> dibanding CUDA murni pada adegan geometri kompleks.</li>
    <li>Jika VRAM GPU penuh, gunakan Out-of-Core memory atau optimasi tekstur/instancing untuk mencegah gagal render.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi VRAM tekstur 4K RGBA8 tak terkompresi: <code>4096 × 4096 × 4 B = 67,1 MB</code> per peta (belum termasuk mipmaps ~<code>+33%</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan Persistent Data saat merender turntables atau animasi kamera statis agar BVH tidak dibangun ulang setiap frame.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>20</code> tekstur 4K RGBA8 + mipmaps (<code>1,33×</code>) membutuhkan <code>20 × 67,1 × 1,33 ≈ 1.785 MB ≈ 1,74 GB</code> VRAM. Latihan: Hitung VRAM untuk <code>12</code> tekstur 2K RGBA8 dengan mipmaps.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Arsitektur Backend Komputasi: CPU, CUDA, OptiX, HIP, dan Metal (Bab 4: Blender Cycles untuk Look-Dev dan Produksi Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 3.E (Material Transmisif, Kaca Tipis vs Tebal, dan Dispersi); menopang 4.B (Light Tree dan Pengelolaan Ratusan Lampu).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur CPU + GPU lambat pada sistem GPU cepat karena tile terakhir CPU dapat menjadi bottleneck. Sumber: <em>Blender Manual — Cycles GPU Rendering.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Light Tree dan Pengelolaan Ratusan Lampu</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan kapan mengaktifkan Light Tree di Cycles agar noise lampu banyak turun drastis. Algoritma akselerasi sampling lampu berbasis hierarki bounding volume untuk adegan malam/kota.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Light Tree mengelompokkan sumber cahaya secara spasial dan memilih lampu berdasarkan estimasi kontribusi energi.</li>
    <li>Pada adegan dengan <code>> 10</code> lampu atau emisi mesh kompleks, Light Tree memangkas noise jauh lebih cepat dibanding sampling seragam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas pemilihan lampu turun dari <code>O(N_lights)</code> menuju <code>O(log N_lights)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil waktu dan noise antara Light Tree ON dan OFF pada scene 2–3 lampu (overhead traversal bisa sedikit lebih besar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adegan kota berisi <code>512</code> lampu jalan: traversal pohon biner hanya mengevaluasi ~<code>log₂(512) = 9</code> level dibanding <code>512</code> uji linier. Latihan: Hitung kedalaman logaritmik untuk <code>1.024</code> lampu.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Light Tree dan Pengelolaan Ratusan Lampu (Bab 4: Blender Cycles untuk Look-Dev dan Produksi Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.A (Arsitektur Backend Komputasi: CPU, CUDA, OptiX, HIP, dan Metal); menopang 4.C (Denoising Produksi: OpenImageDenoise (OIDN) vs OptiX Denoiser).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa apakah emissive material disetel Emit sampling Auto/None jika menimbulkan noise di objek kecil. Sumber: <em>Blender Manual — Cycles Light Tree; Conty & Kulla (2018), Importance Sampling of Many Lights.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Denoising Produksi: OpenImageDenoise (OIDN) vs OptiX Denoiser</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan pass Albedo dan Normal sebagai input panduan (guide passes) untuk mempertahankan detail tekstur. Perbandingan denoiser berbasis jaringan saraf untuk preview interaktif vs render final bebas artefak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>OptiX Denoiser sangat cepat untuk preview viewport real-time, sedangkan OIDN (CPU/GPU) umumnya lebih tajam dan stabil untuk frame final.</li>
    <li>Input pass Albedo dan Normal mencegah denoiser mengaburkan garis tepi tekstur dan sudut tajam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipeline ideal: Render noisy <code>128–256 spp</code> + AOV (<code>Albedo, Normal</code>) → OIDN High Quality.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada animasi, lakukan denoising per frame dengan sampel cukup tinggi atau gunakan denoising temporal di Compositor/Nuke untuk mencegah efek mendidih (boiling).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan <code>256 spp</code> + OIDN (<code>1,5 s</code>) menggantikan <code>1.024 spp</code> mentah (<code>4×</code> lebih lama) dengan SNR perseptual setara. Latihan: Hitung penghematan waktu pada <code>120 frame</code> jika <code>256 spp</code> butuh <code>20 s/frame</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Denoising Produksi: OpenImageDenoise (OIDN) vs OptiX Denoiser (Bab 4: Blender Cycles untuk Look-Dev dan Produksi Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.B (Light Tree dan Pengelolaan Ratusan Lampu); menopang 4.D (Light Linking dan Shadow Linking untuk Kontrol Artistik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan merender final 16 spp lalu berharap denoiser dapat merekonstruksi pantulan kaca yang hilang. Sumber: <em>Intel OpenImageDenoise Documentation; Blender Manual — Denoising.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Light Linking dan Shadow Linking untuk Kontrol Artistik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat rim light khusus karakter atau highlight mata tanpa merusak pencahayaan latar belakang. Memilih objek tertentu agar hanya menerima atau memblokir cahaya dari lampu spesifik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Light Linking melanggar hukum fisika murni demi keterbacaan visual ala sinematografi Hollywood.</li>
    <li>Shadow Linking mencegah properti tertentu (mis. lampu gantung atau tiang tipis) melempar bayangan mengganggu ke wajah aktor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur relasi: <code>Light_Group → Include/Exclude Collection</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan koleksi Light Linking agar mudah diaudit saat revisi lighting atau serah terima ke compositor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan rim light <code>800 W</code> khusus ke koleksi karakter tanpa menyentuh dinding latar menjaga rasio kontras latar tetap <code>1:2</code>. Latihan: Susun 3 koleksi Light Linking untuk adegan dialog dua karakter.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Light Linking dan Shadow Linking untuk Kontrol Artistik (Bab 4: Blender Cycles untuk Look-Dev dan Produksi Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.C (Denoising Produksi: OpenImageDenoise (OIDN) vs OptiX Denoiser); menopang 4.E (Optimalisasi Geometri: Instancing, Linked Duplicates, dan Tiling).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengandalkan Light Linking untuk memperbaiki tata letak lampu utama yang secara mendasar salah arah. Sumber: <em>Blender Manual — Light Linking & Shadow Linking.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Optimalisasi Geometri: Instancing, Linked Duplicates, dan Tiling</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan instancing (Alt+D, Collection Instances, Geometry Nodes) dan UV UDIM/tiling tekstur. Menjaga jejak memori rendah saat merender hutan, kerumunan, atau kota dalam Cycles.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Instancing menyimpan satu salinan data mesh di memori dan hanya menyalin matriks transformasi 4×4 untuk tiap salinan.</li>
    <li>Aset yang diberi modifier unik per salinan tidak lagi berbagi memori BVH.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat memori ≈ <code>N_instances × sizeof(mesh) - (sizeof(mesh) + N_instances × 64 B)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Geometry Nodes dengan opsi Realize Instances dimatikan kecuali memang butuh deformasi unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>1.000</code> pohon masing-masing <code>50 MB</code> geometri: unik = <code>50 GB</code> (gagal VRAM); instanced = <code>50 MB + 1.000 × 64 B ≈ 50,06 MB</code>. Latihan: Hitung selisih memori untuk <code>500</code> batu berukuran <code>8 MB</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Optimalisasi Geometri: Instancing, Linked Duplicates, dan Tiling (Bab 4: Blender Cycles untuk Look-Dev dan Produksi Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.D (Light Linking dan Shadow Linking untuk Kontrol Artistik); menopang 5.A (Arsitektur Rasterisasi Eevee Next dan Raytracing Layar).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menekan Apply pada Realize Instances sebelum mengirim scene hutan ke render farm. Sumber: <em>Blender Manual — Instancing & Memory Optimization.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time</h2></summary>

<p><strong>Catatan:</strong> Membahas fitur Eevee Next (raytraced screen-space GI, shadow maps virtual, volumetrik) untuk animasi bergaya dan pratinjau cepat.</p>

  <details>
  <summary><h3>A. Arsitektur Rasterisasi Eevee Next dan Raytracing Layar</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyetel kualitas Screen-Space Reflections/GI agar mendekati hasil Cycles pada waktu render milidetik. Bagaimana Eevee menggabungkan rasterisasi cepat dengan screen-space raytracing dan probe cahaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eevee Next memperluas kemampuan GI melalui penelusuran sinar ruang layar (screen-space) dan virtual shadow maps.</li>
    <li>Karena hanya mengetahui geometri yang tampak di kamera, objek di luar layar memerlukan bantuan light probe.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbatasan utama: informasi di luar frustum kamera tidak tersedia tanpa volume/cube probe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan opsi Fast GI Approximation atau Thickness agar tepi layar tidak bocor cahaya hitam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Frame <code>1920×1080</code> dengan <code>64</code> sampel Eevee selesai dalam <code>0,6 s</code> dibanding <code>24 s</code> di Cycles (percepatan <code>40×</code>). Latihan: Hitung durasi render animasi <code>1.440 frame</code> (<code>1 menit @ 24 FPS</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Arsitektur Rasterisasi Eevee Next dan Raytracing Layar (Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 4.E (Optimalisasi Geometri: Instancing, Linked Duplicates, dan Tiling); menopang 5.B (Light Probes: Irradiance Volume, Reflection Cubemap, dan Plane).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan berharap pantulan sempurna benda di belakang kamera muncul di kaca Eevee tanpa Reflection Probe. Sumber: <em>Blender Manual — Eevee Render Engine.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Light Probes: Irradiance Volume, Reflection Cubemap, dan Plane</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan dan mem-bake Irradiance Volume serta Reflection Plane untuk cermin datar dan ruangan interior. Menangkap pencahayaan tidak langsung dan pantulan lingkungan untuk adegan rasterisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Irradiance Volume menyimpan grid sampel cahaya difus 3D di seluruh ruang interior.</li>
    <li>Reflection Plane memberikan pantulan planar akurat untuk lantai mengkilap atau cermin besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah probe dalam grid: <code>N_probe = N_x × N_y × N_z</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan resolusi grid hanya pada sumbu panjang ruangan dan sisakan margin kecil agar probe tidak terjebak di dalam dinding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grid Irradiance <code>8 × 6 × 4</code> menghasilkan <code>192</code> titik tangkap cahaya; menaikkannya ke <code>16 × 12 × 8</code> menjadi <code>1.536</code> (<code>8×</code> lebih berat). Latihan: Hitung total probe untuk grid <code>10 × 10 × 5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Light Probes: Irradiance Volume, Reflection Cubemap, dan Plane (Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.A (Arsitektur Rasterisasi Eevee Next dan Raytracing Layar); menopang 5.C (Virtual Shadow Maps dan Pengendalian Bias/Jarak Bayangan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan titik probe berada tepat di dalam geometri dinding sehingga menghasilkan bercak hitam. Sumber: <em>Blender Manual — Eevee Light Probes.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Virtual Shadow Maps dan Pengendalian Bias/Jarak Bayangan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyetel resolution scale, jittered shadows, dan ray count pada Eevee untuk menghindari peter-panning. Menghasilkan bayangan tajam dekat kamera sekaligus halus di kejauhan tanpa artefak shadow acne.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Shadow acne terjadi akibat keterbatasan presisi depth buffer sehingga permukaan membayangi dirinya sendiri.</li>
    <li>Jittered shadows menambahkan kehalusan penumbra dengan mengacak posisi sumber cahaya di setiap sampel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan: bias terlalu kecil → shadow acne; bias terlalu besar → peter-panning (bayangan terlepas dari kaki objek).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Shadow Resolution minimal dan sesuaikan filter size agar bayangan kontak tetap menempel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang clip kamera <code>0,01–10.000 m</code> memperburuk presisi kedalaman dibanding <code>0,1–500 m</code> (rentang dinamis turun dari <code>10⁶</code> ke <code>5×10³</code>). Latihan: Bandingkan rasio clip <code>0,05–1.000 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Virtual Shadow Maps dan Pengendalian Bias/Jarak Bayangan (Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.B (Light Probes: Irradiance Volume, Reflection Cubemap, dan Plane); menopang 5.D (Transparansi Alfa: Dithered vs Blended dan Masalah Urutan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan Clip End kamera default 10.000 m untuk adegan close-up ruangan kecil. Sumber: <em>Blender Manual — Eevee Shadows; Akenine-Möller et al. (2018).</em>.</p>
  </details>
  <details>
  <summary><h3>D. Transparansi Alfa: Dithered vs Blended dan Masalah Urutan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode render alfa yang tepat untuk setiap kategori aset di Eevee. Menangani kaca, daun, dan rambut pada pipeline rasterisasi tanpa glitch depth sorting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode Blended membutuhkan pengurutan polygon dari belakang ke depan (berisiko glitch pada rambut/kaca bertumpuk).</li>
    <li>Mode Dithered (Hash) menggunakan depth test normal dan dihaluskan melalui multi-sample anti-aliasing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan Dithered untuk foliasi & rambut; Blended hanya untuk satu lapis kaca atau efek asap UI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan Thickness realistis atau refraction depth untuk kaca yang memerlukan pembiasan visual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>16</code> sampel render, mode Dithered memiliki <code>16</code> tingkat kerapatan efektif per piksel untuk meredam bintik halus. Latihan: Tentukan mode alfa ideal untuk 3 aset (daun pohon, jendela tunggal, asap tipis).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Transparansi Alfa: Dithered vs Blended dan Masalah Urutan (Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.C (Virtual Shadow Maps dan Pengendalian Bias/Jarak Bayangan); menopang 5.E (Post-Processing Layar Real-Time: Bloom, GTAO, dan Depth of Field).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan mode Blended untuk seluruh rambut karakter berlapis karena urutan gambar akan berkedip. Sumber: <em>Blender Manual — Eevee Material Settings.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Post-Processing Layar Real-Time: Bloom, GTAO, dan Depth of Field</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi glare/bloom, ambient occlusion layar, dan bukaan f-stop DoF di Eevee. Menambahkan sentuhan atmosferik dan fokus kamera langsung di viewport sebelum compositing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bloom meniru hamburan cahaya lensa pada area highlight di atas nilai threshold (mis. > <code>1,0</code> linier).</li>
    <li>Bokeh DoF mensimulasikan lingkaran kebingungan (circle of confusion) kamera fisik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Threshold bloom: mulai di <code>1,2–2,0</code> agar warna putih pakaian tidak ikut berpendar seperti neon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Compositor real-time Blender untuk glare presisi dan color grading halus saat merender Eevee.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika objek memiliki emissive <code>4,0</code> dan threshold bloom <code>1,5</code>, kelebihan energi pendar = <code>4,0 - 1,5 = 2,5</code>. Latihan: Hitung kelebihan energi untuk lampu <code>2,8</code> dengan threshold <code>1,0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Post-Processing Layar Real-Time: Bloom, GTAO, dan Depth of Field (Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.D (Transparansi Alfa: Dithered vs Blended dan Masalah Urutan); menopang 5.F (Transisi Aset dan Paritas Visual antara Eevee dan Cycles).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaikkan intensitas bloom berlebihan sampai mengaburkan detail wajah atau tipografi scene. Sumber: <em>Blender Manual — Real-Time Compositor & Eevee Post-Processing.</em>.</p>
  </details>
  <details>
  <summary><h3>F. Transisi Aset dan Paritas Visual antara Eevee dan Cycles</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun shader dan setup lampu dual-engine tanpa merusak tampilan di salah satu mesin. Menjaga konsistensi warna dan pencahayaan ketika menggunakan Eevee untuk animatic dan Cycles untuk render final.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Intensitas lampu dan exposure dapat disamakan memakai Color Management (AgX/Filmic) dan satuan daya fisik identik.</li>
    <li>Beberapa node (mis. Bevel, Ambient Occlusion raytraced) bekerja berbeda atau lebih mahal di Eevee.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist paritas: Warna lampu, Exposure, View Transform, Roughness, dan IOR harus 100% seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji frame kunci (keyframe lighting) setiap 100 frame secara berdampingan antara Cycles dan Eevee.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih pencahayaan rata-rata (mean luminance) di bawah <code>5%</code> antara Eevee dan Cycles menjaga akurasi grading animatic. Latihan: Catat 4 node shader Cycles yang harus diberi fallback ringan di Eevee.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Transisi Aset dan Paritas Visual antara Eevee dan Cycles (Bab 5: Blender Eevee: Rasterisasi Cepat dan Look-Dev Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.E (Post-Processing Layar Real-Time: Bloom, GTAO, dan Depth of Field); menopang 6.A (Arsitektur URP: Forward vs Forward+ vs Deferred Rendering Path).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membuat dua versi pohon material terpisah jika cukup memakai node Mix/Switch berbasis Is Cycles. Sumber: <em>Blender Manual — Shader Nodes Compatibility.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Unity URP: Rendering Efisien untuk Multiplatform dan Mobile</h2></summary>

<p><strong>Catatan:</strong> Memahami pipeline scriptable ringan Unity URP, manajemen lampu, baked GI, dan optimasi GPU mobile.</p>

  <details>
  <summary><h3>A. Arsitektur URP: Forward vs Forward+ vs Deferred Rendering Path</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi Render Pipeline Asset agar performa tetap stabil di perangkat mobile hingga PC. Memilih jalur rendering Unity Universal Render Pipeline sesuai target GPU dan jumlah lampu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Forward rendering ramah bandwidth dan cocok untuk mobile tetapi membatasi jumlah lampu per objek.</li>
    <li>Forward+ memecah ruang pandang menjadi cluster sehingga mendukung banyak lampu sekaligus mempertahankan MSAA.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas klasik Forward: 1 directional main light + hingga 8 additional per-object lights.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Forward+ untuk adegan PC/konsol dengan banyak lampu lokal atau Deferred jika jarang butuh transparansi MSAA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada mobile GPU tile-based dengan <code>4× MSAA</code>, Forward rendering menghindari biaya bandwidth G-buffer <code>4×16 B = 64 B/piksel</code> milik Deferred. Latihan: Hitung ukuran G-buffer pada <code>1920×1080</code> dengan <code>32 B/piksel</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Arsitektur URP: Forward vs Forward+ vs Deferred Rendering Path (Bab 6: Unity URP: Rendering Efisien untuk Multiplatform dan Mobile); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 5.F (Transisi Aset dan Paritas Visual antara Eevee dan Cycles); menopang 6.B (Lightmapping dengan Progressive Lightmapper dan Light Probes).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan Deferred rendering di proyek mobile lawas tanpa mengukur beban thermal throttling. Sumber: <em>Unity Documentation — URP Rendering Paths.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Lightmapping dengan Progressive Lightmapper dan Light Probes</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan UV2 non-overlapping, mode Baked/Mixed, dan penempatan Light Probe Group untuk objek dinamis. Memanggang pencahayaan global statis ke tekstur lightmap untuk performa ultra-cepat di runtime.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lightmap menyimpan irradiance statis sehingga runtime hanya membaca tekstur tanpa menelusuri sinar pantulan.</li>
    <li>Karakter dinamis tidak punya lightmap sehingga mengambil pencahayaan sekitar melalui interpolasi Light Probe tetrahedral.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan texel: <code>Total Texels = Luas Permukaan (m²) × (Texels/m)²</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu centang Generate Lightmap UVs pada impor mesh statis bila aset tidak memiliki UV2 bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lantai <code>10×10 m</code> (<code>100 m²</code>) pada <code>20 texels/m</code> membutuhkan <code>100 × 20² = 40.000 texel</code> (~<code>200×200</code> piksel). Latihan: Hitung texel untuk ruangan total <code>150 m²</code> pada <code>10 texels/m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Lightmapping dengan Progressive Lightmapper dan Light Probes (Bab 6: Unity URP: Rendering Efisien untuk Multiplatform dan Mobile); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.A (Arsitektur URP: Forward vs Forward+ vs Deferred Rendering Path); menopang 6.C (Shadow Cascades, Distance, dan Resolusi Peta Bayangan URP).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaikkan lightmap resolution hingga 4096×4096 untuk seluruh props kecil yang jauh dari kamera. Sumber: <em>Unity Documentation — Progressive Lightmapper & Light Probes.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Shadow Cascades, Distance, dan Resolusi Peta Bayangan URP</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan shadow distance dan cascade splits agar tepi bayangan tidak bergerigi. Mengatur kualitas bayangan matahari (Directional Light) dari dekat kamera hingga cakrawala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Shadow cascades membagi frustum kamera menjadi 2–4 pita kedalaman dengan resolusi texel lebih rapat di pita dekat.</li>
    <li>Memperkecil Max Distance langsung meningkatkan kerapatan texel bayangan pada karakter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan texel kasar pita 1 (<code>2048 px</code>, jarak <code>10 m</code>): <code>2048 / 10 = 204,8 px/m</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 4 cascades untuk adegan outdoor PC dan 1–2 cascades untuk proyek mobile.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Shadow distance <code>100 m</code> dengan split 10% pada peta <code>2048 px</code> mengalokasikan <code>10 m</code> pertama dengan resolusi <code>~205 px/m</code>. Latihan: Hitung kerapatan jika jarak diturunkan ke <code>40 m</code> dengan split 25%.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Shadow Cascades, Distance, dan Resolusi Peta Bayangan URP (Bab 6: Unity URP: Rendering Efisien untuk Multiplatform dan Mobile); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.B (Lightmapping dengan Progressive Lightmapper dan Light Probes); menopang 6.D (GPU Instancing, SRP Batcher, dan Optimasi Draw Calls).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel shadow distance 500 m untuk game interior koridor sempit. Sumber: <em>Unity Documentation — URP Shadows & Cascades.</em>.</p>
  </details>
  <details>
  <summary><h3>D. GPU Instancing, SRP Batcher, dan Optimasi Draw Calls</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga kompatibilitas material dengan SRP Batcher dan menggabungkan geometri statis seperlunya. Mengurangi overhead CPU dengan mengelompokkan pengiriman perintah gambar ke GPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SRP Batcher menjaga data material persisten di memori GPU sehingga pergantian objek memakai shader sama sangat murah.</li>
    <li>GPU Instancing sangat ideal untuk ratusan pohon atau batu identik (seperti rumput dan pagar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kinerja: tekan draw calls dan SetPass calls agar thread render CPU berada di bawah <code>8–10 ms</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau metrik Saved by Batching dan SRP Batcher di Unity Frame Debugger.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memangkas <code>1.200</code> SetPass calls menjadi <code>120</code> dengan shader seragam menurunkan waktu CPU render thread dari <code>11 ms</code> menjadi <code>2,8 ms</code>. Latihan: Hitung selisih persen penghematan waktu tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada GPU Instancing, SRP Batcher, dan Optimasi Draw Calls (Bab 6: Unity URP: Rendering Efisien untuk Multiplatform dan Mobile); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.C (Shadow Cascades, Distance, dan Resolusi Peta Bayangan URP); menopang 6.E (Volume Framework URP untuk Post-Processing Berbasis Ruang).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur puluhan varian shader unik hanya untuk mengganti satu angka warna atau roughness. Sumber: <em>Unity Documentation — SRP Batcher & GPU Instancing.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Volume Framework URP untuk Post-Processing Berbasis Ruang</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai Global Volume dan Local Box/Sphere Volume dengan blend distance halus. Menghubungkan color grading, tonemapping, bloom, dan kabut secara dinamis saat pemain berpindah zona.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume lokal memungkinkan transisi mulus exposure dan color grading ketika kamera masuk dari luar ruangan terang ke gua gelap.</li>
    <li>Gunakan ACES Tonemapping di URP untuk menjaga desaturasi highlight natural.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor interpolasi transisi di dalam Blend Distance: <code>t = clamp(d_edge / d_blend, 0, 1)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan HDR rendering pada URP Asset sebelum memakai Bloom dan Tonemapping ACES.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemain berjarak <code>1,5 m</code> di dalam zona transisi Blend Distance <code>3,0 m</code> menerima campuran <code>t = 1,5 / 3,0 = 0,5</code> (50%) efek gua. Latihan: Hitung <code>t</code> pada jarak <code>2,4 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Volume Framework URP untuk Post-Processing Berbasis Ruang (Bab 6: Unity URP: Rendering Efisien untuk Multiplatform dan Mobile); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.D (GPU Instancing, SRP Batcher, dan Optimasi Draw Calls); menopang 7.A (Pencahayaan Fisik Penuh: Lux, Lumen, EV100, dan Kamera Fisik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mematikan opsi HDR pada URP Asset sambil mengharapkan Bloom bekerja hanya pada lampu terang. Sumber: <em>Unity Documentation — URP Volumes & Post-Processing.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Unity HDRP: Visual Fotorealistik untuk PC, Konsol, dan Film</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan pencahayaan fisik, volumetrik, ray tracing DXR, dan Adaptive Probe Volumes (APV) di Unity HDRP.</p>

  <details>
  <summary><h3>A. Pencahayaan Fisik Penuh: Lux, Lumen, EV100, dan Kamera Fisik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur intensitas matahari (lux), lampu ruang (lumen), dan eksposur kamera (EV100) agar terkalibrasi. Konfigurasi lampu dan kamera berbasis satuan dunia nyata di High Definition Render Pipeline.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siang hari cerah bernilai sekitar <code>100.000 lux</code>; ruangan kantor terang sekitar <code>300–500 lux</code>.</li>
    <li>Kamera fisik mengontrol pencahayaan layar lewat Aperture (f-stop), Shutter Speed, dan ISO.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eksposur: <code>EV100 = log₂(N² / t) - log₂(S / 100)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai EV100 tetap selama look-dev dan hindari auto-exposure saat menyetel rasio lampu dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>f/16</code> (<code>N² = 256</code>), shutter <code>1/125 s</code> (<code>t = 0,008</code>), <code>ISO 100</code>: <code>EV100 = log₂(256 × 125) = log₂(32.000) ≈ 14,97</code> (Sunny 16). Latihan: Hitung EV100 untuk <code>f/2.8</code>, <code>1/60 s</code>, <code>ISO 100</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Pencahayaan Fisik Penuh: Lux, Lumen, EV100, dan Kamera Fisik (Bab 7: Unity HDRP: Visual Fotorealistik untuk PC, Konsol, dan Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 6.E (Volume Framework URP untuk Post-Processing Berbasis Ruang); menopang 7.B (Screen-Space GI, Ambient Occlusion, dan Reflections HDRP).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggabungkan lampu 100.000 lux dengan exposure default 0 karena layar akan terbakar putih. Sumber: <em>Unity Documentation — HDRP Physical Light Units & Exposure.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Screen-Space GI, Ambient Occlusion, dan Reflections HDRP</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur parameter kualitas SSGI dan SSR termasuk max ray steps dan fallback probe. Teknik pencahayaan tidak langsung dinamis dan pantulan mengkilap berbasis depth/normal buffer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SSGI menambahkan pantulan warna (color bleeding) dinamis antar objek tampak di layar.</li>
    <li>Untuk objek di luar layar, HDRP secara otomatis beralih (fallback) ke Reflection Probe atau Sky.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran waktu GPU: periksa pass SSGI/SSR menggunakan HDRP GPU Profiler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Reflection Probe lokal di koridor cermin atau ruangan kecil agar fallback SSR tidak menampakkan langit luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di <code>1440p</code>, pass SSGI resolusi penuh (<code>3,68 juta piksel</code>) memakan <code>~3,2 ms</code>; mode Half Resolution hanya <code>0,92 juta piksel</code> (~<code>1,1 ms</code>). Latihan: Hitung pengurangan jumlah piksel persentase pada mode Half Resolution.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Screen-Space GI, Ambient Occlusion, dan Reflections HDRP (Bab 7: Unity HDRP: Visual Fotorealistik untuk PC, Konsol, dan Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.A (Pencahayaan Fisik Penuh: Lux, Lumen, EV100, dan Kamera Fisik); menopang 7.C (Adaptive Probe Volumes (APV) dan Streaming Cahaya Global).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan kualitas Ultra SSR pada kaca buram roughness > 0,6 di mana Reflection Probe sudah cukup. Sumber: <em>Unity Documentation — HDRP Screen-Space GI & Reflections.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Adaptive Probe Volumes (APV) dan Streaming Cahaya Global</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi kepadatan brick APV dan skenario pencahayaan (Lighting Scenarios) untuk siklus siang–malam. Pengganti grid Light Probe manual dengan struktur octree otomatis untuk adegan besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>APV otomatis menempatkan kepadatan probe lebih tinggi di dekat permukaan geometri dan lebih jarang di udara kosong.</li>
    <li>Mendukung blending antar skenario waktu (mis. Siang vs Malam) tanpa baking ganda seluruh tekstur lightmap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran brick minimal menentukan resolusi spasial minimum penangkapan GI (mis. <code>1 m</code> atau <code>3 m</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan opsi Dilation dan Rendering Layers untuk mencegah kebocoran cahaya dari luar menembus dinding tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adegan luar ruang <code>300×300 m</code> yang menggunakan probe halus hanya di zona bangunan (<code>50×50 m</code>) menghemat memori APV drastis dibanding grid seragam <code>1 m</code> (<code>90.000</code> sel dasar). Latihan: Hitung penghematan rasio area tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Adaptive Probe Volumes (APV) dan Streaming Cahaya Global (Bab 7: Unity HDRP: Visual Fotorealistik untuk PC, Konsol, dan Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.B (Screen-Space GI, Ambient Occlusion, dan Reflections HDRP); menopang 7.D (Volumetric Fog, Clouds, dan Pencahayaan Atmosferik HDRP).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaruh dinding berketebalan 0 (single plane) pada interior yang memakai APV tanpa mengaktifkan Backface Tolerance. Sumber: <em>Unity Documentation — Adaptive Probe Volumes.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Volumetric Fog, Clouds, dan Pencahayaan Atmosferik HDRP</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi Local Volumetric Fog, anisotropi hamburan, dan resolusi frustum voxel kabut. Mensimulasikan kabut berlapis, berkas cahaya matahari (god rays), dan langit fisik Rayleigh/Mie.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volumetric fog dievaluasi pada grid frustum 3D (froxels) dari kamera hingga jarak tertentu.</li>
    <li>Anisotropi positif memusatkan pendaran cahaya ke depan ketika kamera melihat ke arah lampu atau matahari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi froxel tipikal: <code>160 × 90 × 64 = 921.600</code> sel voxel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan kabut lokal pada jendela atau area rawa dengan kepadatan rendah (<code>mean free path</code> puluhan meter) agar tidak memblokir kontras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meningkatkan froxel menjadi <code>320 × 180 × 128</code> menghasilkan <code>7.372.800</code> sel (<code>8×</code> beban memori dan shader). Latihan: Hitung jumlah froxel untuk grid <code>200 × 112 × 64</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Volumetric Fog, Clouds, dan Pencahayaan Atmosferik HDRP (Bab 7: Unity HDRP: Visual Fotorealistik untuk PC, Konsol, dan Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.C (Adaptive Probe Volumes (APV) dan Streaming Cahaya Global); menopang 7.E (Ray Tracing Perangkat Keras (DXR) dan Path Tracer HDRP).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai mean free path 1 meter untuk seluruh ruangan besar kecuali sedang membuat adegan badai kabut ekstrem. Sumber: <em>Unity Documentation — HDRP Volumetric Fog & Physically Based Sky.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Ray Tracing Perangkat Keras (DXR) dan Path Tracer HDRP</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaktifkan DXR pada HDRP Pipeline Asset untuk membandingkan visual real-time vs referensi offline. Integrasi fitur ray tracing hibrida (shadows, GI, reflections) dan mode Path Tracer untuk cinematics.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DXR di HDRP menggantikan efek ruang layar yang rawan artefak dengan pantulan dan bayangan raytraced fisik.</li>
    <li>Path Tracer bawaan HDRP memudahkan seniman film merender frame referensi langsung dari dalam Unity.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ray length menentukan jangkauan penelusuran BVH untuk menahan biaya GPU tetap terprediksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas ray length pendek (<code>10–20 m</code>) pada ruangan interior dan aktifkan Denoiser temporal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengombinasikan HDRP Raytraced Reflections pada cermin + SSR di lantai kasar menjaga waktu frame <code>< 16,6 ms</code> pada GPU RTX. Latihan: Tentukan 3 efek raytraced paling berdampak visual pada interior arsitektur.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Ray Tracing Perangkat Keras (DXR) dan Path Tracer HDRP (Bab 7: Unity HDRP: Visual Fotorealistik untuk PC, Konsol, dan Film); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.D (Volumetric Fog, Clouds, dan Pencahayaan Atmosferik HDRP); menopang 8.A (Konsep Virtualized Geometry dan Klaster Segitiga Nanite).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan Path Tracing interaktif tanpa menargetkan frame accumulation limit pada proyek game. Sumber: <em>Unity Documentation — HDRP Ray Tracing & Path Tracing.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Unreal Engine 5: Geometri Nanite dan Arsitektur Render Modern</h2></summary>

<p><strong>Catatan:</strong> Membahas virtualized micropolygon geometry Nanite, instancing masif, dan implikasinya terhadap pipeline aset 3D.</p>

  <details>
  <summary><h3>A. Konsep Virtualized Geometry dan Klaster Segitiga Nanite</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alur kerja impor aset high-poly film (ZBrush/Megascans) langsung ke UE5 tanpa baking LOD manual. Bagaimana UE5 merender miliaran poligon secara real-time melalui hierarki klaster adaptif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nanite membagi mesh menjadi klaster segitiga kecil (umumnya <code>128</code> segitiga) dalam hierarki DAG.</li>
    <li>Pada runtime, hanya klaster dengan ukuran proyeksi layar relevan yang di-stream dan digambar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompresi penyimpanan Nanite biasanya memangkas ukuran disk dan memori dibanding mesh mentah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan Nanite pada seluruh aset statis padat poligon (batu, patung, gedung), namun evaluasi kecocokan pada foliage transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aset patung <code>10 juta</code> segitiga yang di layar hanya menempati <code>200×200 px</code> (<code>40.000 px</code>) di-render oleh klaster beresolusi sub-piksel tanpa menggambar jutaan segitiga tak terlihat. Latihan: Hitung estimasi jumlah klaster dasar untuk mesh <code>128.000</code> segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Konsep Virtualized Geometry dan Klaster Segitiga Nanite (Bab 8: Unreal Engine 5: Geometri Nanite dan Arsitektur Render Modern); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 7.E (Ray Tracing Perangkat Keras (DXR) dan Path Tracer HDRP); menopang 8.B (Rasterizer Perangkat Lunak vs Perangkat Keras di Nanite).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan Nanite tanpa mengecek apakah material memakai translucent/masked alpha overdraw ekstrem. Sumber: <em>Epic Games Documentation — Nanite Virtualized Geometry.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Rasterizer Perangkat Lunak vs Perangkat Keras di Nanite</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca visualisasi Nanite (Triangles/Clusters/Overdraw) guna menemukan bottleneck rasterisasi. Pemisahan otomatis segitiga kecil (micropolygon) dan segitiga besar untuk efisiensi GPU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segitiga berukuran sub-piksel diproses sangat cepat oleh software rasterizer (compute shader), sedangkan segitiga besar lewat hardware rasterizer.</li>
    <li>Overdraw berlebihan pada jaring atau rumput berlapis tetap dapat menurunkan FPS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan mode debug <code>Nanite Visualization → Overview / Overdraw</code> di viewport UE5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi masking alpha pada daun Nanite dengan memodelkan geometri daun langsung (modeled foliage) alih-alih kartu transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kartu daun alpha masked <code>80%</code> transparan memicu <code>5×</code> overdraw di area kanopi; menggantinya dengan geometri daun padat menghilangkan biaya pixel discard. Latihan: Sebutkan 2 penyebab overdraw tinggi di adegan hutan Nanite.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Rasterizer Perangkat Lunak vs Perangkat Keras di Nanite (Bab 8: Unreal Engine 5: Geometri Nanite dan Arsitektur Render Modern); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.A (Konsep Virtualized Geometry dan Klaster Segitiga Nanite); menopang 8.C (World Position Offset (WPO) dan Animasi Angin pada Nanite).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengandalkan kartu alpha plane tipis raksasa untuk memodelkan dedaunan rapat di UE5. Sumber: <em>Epic Games Documentation — Nanite Visualization & Performance.</em>.</p>
  </details>
  <details>
  <summary><h3>C. World Position Offset (WPO) dan Animasi Angin pada Nanite</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan animasi vegetasi berbasis WPO sehingga performa software rasterizer tetap stabil. Mengatur batas jarak animasi vertex (Max WPO Displacement) agar klaster angin tidak terpotong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Animasi WPO yang terlalu besar memaksa sistem mematikan culling ketat dan memperluas bounding box klaster.</li>
    <li>Menyetel WPO Disable Distance memotong komputasi angin untuk pohon jauh yang tidak terlihat bergoyang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman: aktifkan <code>Evaluate World Position Offset</code> hanya dalam radius <code>30–80 m</code> untuk vegetasi lebat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi nilai Max WPO Displacement serapat mungkin sesuai amplitudo goyangan sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membatasi WPO dalam radius <code>50 m</code> dibanding <code>200 m</code> menurunkan area yang dievaluasi sebesar <code>1 - (50/200)² = 93,75%</code>. Latihan: Hitung persentase penurunan area untuk radius <code>40 m</code> vs <code>100 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada World Position Offset (WPO) dan Animasi Angin pada Nanite (Bab 8: Unreal Engine 5: Geometri Nanite dan Arsitektur Render Modern); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.B (Rasterizer Perangkat Lunak vs Perangkat Keras di Nanite); menopang 8.D (Virtual Shadow Maps (VSM) bersama Nanite).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel Max WPO Displacement 500 cm pada rumput yang hanya bergoyang 5 cm. Sumber: <em>Epic Games Documentation — Nanite World Position Offset.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Virtual Shadow Maps (VSM) bersama Nanite</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatasi penurunan FPS VSM akibat invalidation cache saat objek WPO bergerak di depan matahari. Peta bayangan resolusi ultra-tinggi (hingga 16K virtual) yang terintegrasi dengan klaster Nanite.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>VSM membagi peta bayangan menjadi halaman (pages) <code>128×128 px</code> yang hanya digambar ulang jika berubah (cached).</li>
    <li>Objek bergerak terus-menerus (seperti rumput WPO) memicu invalidation cache halaman bayangan setiap frame.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran virtual VSM penuh: <code>16.384 × 16.384</code> piksel terpetakan dalam halaman <code>128×128</code> (<code>128×128</code> grid halaman).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan debug mode <code>Virtual Shadow Map → Cached Page</code> untuk menemukan objek pemicu warna merah (invalidation konstan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon jauh yang menggoyang bayangan memicu invalidation terus-menerus; mematikan Shadow WPO pada jarak > <code>30 m</code> mengembalikan status halaman ke Cached (hijau). Latihan: Hitung jumlah halaman jika virtual map berukuran <code>8.192×8.192</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Virtual Shadow Maps (VSM) bersama Nanite (Bab 8: Unreal Engine 5: Geometri Nanite dan Arsitektur Render Modern); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.C (World Position Offset (WPO) dan Animasi Angin pada Nanite); menopang 8.E (Keterbatasan Nanite dan Persiapan Aset dari Blender ke UE5).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengabaikan merahnya tampilan Cached Page saat mendiagnosis FPS rendah pada adegan outdoor UE5. Sumber: <em>Epic Games Documentation — Virtual Shadow Maps.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Nanite dan Persiapan Aset dari Blender ke UE5</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan skala unit, pivot, collision, dan opsi Build Nanite saat membawa aset dari Blender ke UE5. Mengenali jenis aset yang tidak cocok untuk Nanite serta praktik ekspor FBX/USD bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nanite mendukung penuh Static Mesh solid, namun material transparan/translucent dan sebagian deformasi kompleks tetap memakai jalur non-Nanite.</li>
    <li>Skala unit Blender menggunakan meter sedangkan Unreal Engine memakai sentimeter (<code>1 m = 100 cm</code>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala ekspor: <code>UE_unit = Blender_unit × 100</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu hero prop di UE5 untuk memastikan collision, normal map DirectX (flip G), dan UV lightmap/texture tidak cacat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dinding setinggi <code>3,2 m</code> di Blender harus terbaca <code>320 cm</code> di UE5 Details Panel. Latihan: Konversi dimensi ruangan <code>6,5 × 4,2 × 2,8 m</code> ke sentimeter UE5.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Keterbatasan Nanite dan Persiapan Aset dari Blender ke UE5 (Bab 8: Unreal Engine 5: Geometri Nanite dan Arsitektur Render Modern); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.D (Virtual Shadow Maps (VSM) bersama Nanite); menopang 9.A (Arsitektur Hibrida Lumen: Mesh Distance Fields & Screen Traces).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa menonaktifkan kompresi destruktif atau memeriksa arah sumbu Z-up/Y-forward saat mengekspor FBX. Sumber: <em>Epic Games Documentation — Importing Assets & Nanite Requirements.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Unreal Engine 5: Global Illumination dan Reflections dengan Lumen</h2></summary>

<p><strong>Catatan:</strong> Membahas pencahayaan global dinamis penuh Lumen (Software vs Hardware Ray Tracing), lumen scene, dan manajemen noise.</p>

  <details>
  <summary><h3>A. Arsitektur Hibrida Lumen: Mesh Distance Fields & Screen Traces</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami lapisan Lumen: Screen Traces, Mesh Distance Fields (Software RT), dan Hardware RT. Bagaimana Lumen menghitung cahaya pantulan tak terbatas tanpa lightmap pre-baked.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lumen memulai penelusuran dari Screen Traces di kedalaman layar untuk menangkap detail kecil secara cepat.</li>
    <li>Sinar yang keluar layar berpindah ke Global/Mesh Distance Fields (SDF) pada mode Software atau BVH pada mode Hardware Ray Tracing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumber informasi warna: Surface Cache menangkap albedo dan iluminansi kartu orientasi 6-sisi (Lumen Cards).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tampilan <code>Lumen Overview</code> untuk memastikan seluruh dinding dan lantai ter-cover Surface Cache dengan benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dinding tebal hanya <code>2 cm</code>, resolusi SDF mungkin melewatkannya dan menyebabkan kebocoran cahaya (light leak); perbesar ketebalan minimum menjadi <code>10–20 cm</code>. Latihan: Sebutkan 3 lapisan penelusuran berurutan Lumen.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Arsitektur Hibrida Lumen: Mesh Distance Fields & Screen Traces (Bab 9: Unreal Engine 5: Global Illumination dan Reflections dengan Lumen); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8.E (Keterbatasan Nanite dan Persiapan Aset dari Blender ke UE5); menopang 9.B (Software Ray Tracing vs Hardware Ray Tracing di Lumen).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membangun dinding interior dari bidang satu sisi (zero thickness) untuk proyek Lumen. Sumber: <em>Epic Games Documentation — Lumen Technical Details.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Software Ray Tracing vs Hardware Ray Tracing di Lumen</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah cermin dan kaca interior membutuhkan Hardware RT + Hit Lighting. Memilih backend penelusuran sinar Lumen berdasarkan target perangkat keras dan akurasi pantulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Software RT berjalan di lebih banyak GPU memakai Distance Fields namun pantulan tampak sedikit teraproksimasi.</li>
    <li>Hardware RT (DXR/Vulkan) menggunakan geometri segitiga aktual sehingga pantulan logam halus dan jendela jauh lebih akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan kualitas refleksi: Surface Cache (cepat) vs Hit Lighting for Reflections (akurat, lebih berat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perbandingan waktu GPU (<code>stat gpu</code>) sebelum mengaktifkan Hit Lighting for Reflections pada game 60 FPS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skenario cermin ruang pamer, Hardware RT Hit Lighting menghilangkan ketiadaan bayangan halus namun dapat menambah <code>~2,5 ms</code> pada GPU RTX kelas menengah. Latihan: Tentukan mode tepat untuk game konsol 60 FPS vs film arsitektur.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Software Ray Tracing vs Hardware Ray Tracing di Lumen (Bab 9: Unreal Engine 5: Global Illumination dan Reflections dengan Lumen); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.A (Arsitektur Hibrida Lumen: Mesh Distance Fields & Screen Traces); menopang 9.C (Menangani Noise, Ghosting, dan Kebocoran Cahaya pada Lumen).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan mesh berlubang kompleks tanpa Hardware RT bila mengharapkan pantulan akurat di cermin besar. Sumber: <em>Epic Games Documentation — Lumen Global Illumination and Reflections.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Menangani Noise, Ghosting, dan Kebocoran Cahaya pada Lumen</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatasi noise berkedip pada celah cahaya sempit, emissive kecil, dan dinding tipis. Diagnosis visual dan penyetelan parameter Final Gather Quality serta Temporal Accumulation.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lumen mengandalkan akumulasi temporal; perubahan lampu sangat cepat dapat menimbulkan jejak ghosting sementara.</li>
    <li>Objek emissive berukuran sangat kecil sulit terkena sinar acak Lumen sehingga menyebabkan noise bercak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi emissive kecil: pasang lampu fisik (Rect/Point Light) di dekatnya alih-alih mengandalkan material emissive murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Post Process Volume untuk menaikkan <code>Lumen Scene Lighting Quality</code> dan <code>Final Gather Quality</code> pada render Movie Render Queue.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel LED tipis <code>2×10 cm</code> menghasilkan noise berat di dinding sekitar; mengganti peran iluminansinya ke Rect Light <code>20×30 cm</code> membersihkan noise instan. Latihan: Sebutkan 2 penyebab utama light leak di Lumen.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Menangani Noise, Ghosting, dan Kebocoran Cahaya pada Lumen (Bab 9: Unreal Engine 5: Global Illumination dan Reflections dengan Lumen); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.B (Software Ray Tracing vs Hardware Ray Tracing di Lumen); menopang 9.D (Emissive Materials dan Interaksi dengan Radiance Cache).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan emissive mesh berukuran milimeter sebagai sumber cahaya utama ruangan. Sumber: <em>Epic Games Documentation — Lumen Troubleshooting & Quality Settings.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Emissive Materials dan Interaksi dengan Radiance Cache</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi nilai Emissive Color dan skala radiansi untuk papan reklame, layar TV, dan lampu neon. Memahami kapan material berpendar berkontribusi ke GI Lumen secara efisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lumen secara otomatis menangkap material emissive ke Surface Cache sebagai sumber cahaya area tanpa biaya lampu terpisah.</li>
    <li>Namun layar atau neon sangat kecil dapat terlewat oleh sampling Radiance Cache yang jarang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan kecerahan: nilai HDR emissive <code>10–50</code> cocok untuk neon aksen, bukan <code>10.000</code> yang merusak bloom.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai aset emissive besar (mis. langit-langit diffuser) dengan <code>Affect Distance Field Lighting</code> agar ikut menerangi ruangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Layar TV <code>1,5×0,8 m</code> dengan emissive <code>8,0</code> menerangi sofa di depannya dengan lembut di Lumen tanpa tambahan Rect Light. Latihan: Hitung luas penampang layar TV tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Emissive Materials dan Interaksi dengan Radiance Cache (Bab 9: Unreal Engine 5: Global Illumination dan Reflections dengan Lumen); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.C (Menangani Noise, Ghosting, dan Kebocoran Cahaya pada Lumen); menopang 9.E (Movie Render Queue (MRQ) untuk Output Sinematik UE5).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel emissive 1.000+ tanpa memeriksa dampaknya pada clipping bloom dan flickering Lumen. Sumber: <em>Epic Games Documentation — Lumen Emissive Lighting.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Movie Render Queue (MRQ) untuk Output Sinematik UE5</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur Spatial/Temporal Sample Count, Warm-Up frames, dan output OpenEXR 16-bit untuk compositing. Merender video/sequence kualitas film dari UE5 dengan anti-aliasing spasial dan temporal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MRQ menonaktifkan batasan waktu 16,6 ms per frame dan melakukan supersampling (akumulasi berulang) tiap frame.</li>
    <li>Engine Warm-Up frames memastikan Lumen, TSR, dan simulasi stabil sebelum frame 1 direkam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total sampel anti-aliasing per frame = <code>Spatial × Temporal</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <code>16–32</code> temporal samples dengan Motion Blur aktif untuk hasil paling bersih tanpa ghosting tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>Spatial = 2</code> dan <code>Temporal = 8</code> menghasilkan <code>2 × 8 = 16</code> subsampel per frame; <code>240 frame</code> = <code>3.840</code> kali evaluasi scene. Latihan: Hitung total subsampel untuk <code>1×16</code> vs <code>4×4</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Movie Render Queue (MRQ) untuk Output Sinematik UE5 (Bab 9: Unreal Engine 5: Global Illumination dan Reflections dengan Lumen); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.D (Emissive Materials dan Interaksi dengan Radiance Cache); menopang 10.A (Three-Point Lighting dan Pengembangan ke Tata Cahaya Bermotivasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel Engine Warm-Up = 0 pada adegan Lumen karena frame awal akan tampak gelap atau ber-noise. Sumber: <em>Epic Games Documentation — Movie Render Queue.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tata Cahaya Fotografi dan Sinematografi 3D</h2></summary>

<p><strong>Catatan:</strong> Menerapkan prinsip tata cahaya dunia nyata (key-fill-rim, rasio kontras, suhu warna Kelvin) pada semua mesin render.</p>

  <details>
  <summary><h3>A. Three-Point Lighting dan Pengembangan ke Tata Cahaya Bermotivasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tata cahaya karakter yang menonjolkan bentuk tiga dimensi dan memiliki alasan cerita yang logis. Struktur Key, Fill, dan Rim sebagai fondasi serta evolusinya menjadi pencahayaan yang termotivasi sumber nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Key light membangun arah bentuk utama; Fill mengisi bayangan agar detail tetap terbaca; Rim memisahkan siluet dari latar belakang.</li>
    <li>Motivated lighting mengaitkan setiap sumber lampu dengan objek fisik di adegan (jendela, lampu meja, neon).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kontras klasik: <code>R = (I_key + I_fill) / I_fill</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai tata cahaya dari satu Key Light dominan sebelum menambahkan lampu sekunder agar hirarki bayangan tidak hancur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Key <code>800 lm</code> dan Fill <code>200 lm</code> di sisi bayangan menghasilkan rasio kontras <code>(800 + 200) / 200 = 5:1</code> (dramatis moderat). Latihan: Hitung rasio kontras jika Fill dinaikkan menjadi <code>400 lm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Three-Point Lighting dan Pengembangan ke Tata Cahaya Bermotivasi (Bab 10: Tata Cahaya Fotografi dan Sinematografi 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 9.E (Movie Render Queue (MRQ) untuk Output Sinematik UE5); menopang 10.B (Suhu Warna (Kelvin) dan Harmoni Kontras Hangat–Dingin).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menempatkan Fill Light sama kuatnya dengan Key Light sehingga subjek tampak datar (flat lighting). Sumber: <em>Birn (2013), Digital Lighting & Rendering, ed. 3.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Suhu Warna (Kelvin) dan Harmoni Kontras Hangat–Dingin</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengombinasikan sumber cahaya hangat (lilin/lampu tungsten) dengan dingin (langit malam/overcast) secara harmonis. Penggunaan skala temperatur warna untuk memandu emosi, waktu, dan kedalaman ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lilin ~<code>1.850–2.000 K</code>, tungsten ~<code>2.700–3.200 K</code>, siang hari ~<code>5.500–6.500 K</code>, langit biru teduh ~<code>7.500–10.000 K</code>.</li>
    <li>Kontras warna (warm key vs cool fill) memisahkan bidang depan dan belakang lebih efektif daripada terang-gelap saja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan white balance kamera: menyetel kamera di <code>4.500 K</code> membuat lampu <code>3.000 K</code> tampak hangat dan <code>6.500 K</code> tampak biru sejuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan parameter Temperature (Kelvin) pada lampu fisik alih-alih memilih warna RGB acak yang rawan terlalu jenuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adegan kafe malam memakai lampu meja <code>2.800 K</code> di sisi wajah kanan dan cahaya jendela <code>7.500 K</code> di sisi kiri (selisih <code>4.700 K</code>). Latihan: Tentukan pasangan Kelvin untuk adegan fajar di hutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Suhu Warna (Kelvin) dan Harmoni Kontras Hangat–Dingin (Bab 10: Tata Cahaya Fotografi dan Sinematografi 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.A (Three-Point Lighting dan Pengembangan ke Tata Cahaya Bermotivasi); menopang 10.C (Ukuran Sumber Cahaya, Penumbra, dan Kualitas Bayangan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel warna lampu biru murni RGB (0,0,1) karena akan mematikan seluruh kanal warna merah kulit aktor. Sumber: <em>Birn (2013), Digital Lighting & Rendering, ed. 3.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Ukuran Sumber Cahaya, Penumbra, dan Kualitas Bayangan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengontrol penumbra menggunakan radius Point/Spot Light atau dimensi Area/Rect Light. Hubungan geometris ukuran relatif lampu terhadap kekerasan atau kelembutan tepi bayangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lampu kecil atau jauh dari subjek menghasilkan bayangan keras (umbral tajam); lampu besar dekat subjek menghasilkan bayangan lembut.</li>
    <li>Sudut tampak (angular diameter) menentukan seberapa lebar zona penumbra.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter sudut pendekatan sudut kecil: <code>α ≈ D / d</code> (radian), dengan <code>D</code> lebar lampu dan <code>d</code> jarak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan ukuran softbox/area light terhadap jarak subjek bila ingin mempertahankan kelembutan bayangan serupa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Softbox lebar <code>1,0 m</code> berjarak <code>2,0 m</code> memberi <code>α = 0,5 rad</code> (<code>~28,6°</code>); jika dijauhkan ke <code>4,0 m</code> menjadi <code>0,25 rad</code> (lebih keras). Latihan: Berapa lebar lampu agar pada <code>4,0 m</code> tetap selembut <code>1,0 m</code> di <code>2,0 m</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Ukuran Sumber Cahaya, Penumbra, dan Kualitas Bayangan (Bab 10: Tata Cahaya Fotografi dan Sinematografi 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.B (Suhu Warna (Kelvin) dan Harmoni Kontras Hangat–Dingin); menopang 10.D (Gobo, Cookies, dan Pembentukan Cahaya (Light Shaping)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengecilkan ukuran Area Light jadi 1 cm saat menaikkan intensitasnya kalau Anda menginginkan bayangan potret lembut. Sumber: <em>Birn (2013), Digital Lighting & Rendering, ed. 3.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Gobo, Cookies, dan Pembentukan Cahaya (Light Shaping)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan tekstur proyeksi pada Spot Light (Blender/UE5/Unity) atau mesh penghalang (flag/gobo). Memproyeksikan pola bayangan daun, kisi jendela, atau tekstur cahaya untuk menambah kompleksitas visual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gobo memecah permukaan dinding polos menjadi area terang-gelap menarik tanpa menambah geometri ruangan.</li>
    <li>Tekstur hitam-putih kontras sedang pada spotlight sangat murah dihitung dibanding memodelkan seluruh pohon di luar jendela.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala ketajaman proyeksi gobo dikontrol oleh rasio jarak gobo-ke-lampu terhadap lampu-ke-dinding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Atur ukuran radius sumber Spot Light agar bayangan gobo tidak tampak terlalu kaku seperti proyektor digital.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cahaya menembus gobo berjarak <code>0,5 m</code> dari lampu ke dinding berjarak <code>5,0 m</code> memperbesar pola sebesar <code>5,0 / 0,5 = 10×</code>. Latihan: Hitung perbesaran pola bila gobo digeser ke <code>1,0 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Gobo, Cookies, dan Pembentukan Cahaya (Light Shaping) (Bab 10: Tata Cahaya Fotografi dan Sinematografi 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.C (Ukuran Sumber Cahaya, Penumbra, dan Kualitas Bayangan); menopang 10.E (Pencahayaan Lingkungan dengan HDRI (Image-Based Lighting)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan gobo resolusi rendah pada close-up sehingga tepi pikselisasi proyeksi terlihat di dinding. Sumber: <em>Birn (2013), Digital Lighting & Rendering, ed. 3.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Pencahayaan Lingkungan dengan HDRI (Image-Based Lighting)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan orientasi, kekuatan, dan sinkronisasi matahari fisik dengan HDRI tanpa bayangan ganda. Memanfaatkan foto panorama 32-bit high dynamic range untuk iluminasi dan pantulan dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>HDRI menyimpan rentang dinamis ekstrem (matahari bisa bernilai > <code>10.000</code> sementara langit hanya <code>1–5</code>).</li>
    <li>Penggabungan HDRI + Directional Sun manual tanpa memotong matahari di HDRI menghasilkan bayangan ganda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan HDRI berformat <code>.exr</code> atau <code>.hdr</code> 32-bit linear, bukan <code>.jpg</code> 8-bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pantulan pada bola krom (chrome ball) dan bola abu-abu 18% (gray ball) untuk memvalidasi arah dan warna HDRI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas JPG 8-bit memangkas kecerahan matahari di <code>255</code> (<code>1,0</code>), sehingga rasio matahari:langit hilang; EXR 32-bit mempertahankan rasio <code>500:1</code> untuk bayangan tajam alami. Latihan: Jelaskan fungsi bola abu-abu 18% saat kalibrasi look-dev.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Pencahayaan Lingkungan dengan HDRI (Image-Based Lighting) (Bab 10: Tata Cahaya Fotografi dan Sinematografi 3D); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.D (Gobo, Cookies, dan Pembentukan Cahaya (Light Shaping)); menopang 11.A (Koefisien Absorpsi, Scattering, dan Fungsi Fase Henyey-Greenstein).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai gambar PNG/JPG biasa sebagai environment map jika Anda membutuhkan bayangan matahari tajam. Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi</h2></summary>

<p><strong>Catatan:</strong> Membahas fog, kabut berlapis, berkas sinar, asap/api dari Buku 09, serta optimasi volume step size.</p>

  <details>
  <summary><h3>A. Koefisien Absorpsi, Scattering, dan Fungsi Fase Henyey-Greenstein</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyetel parameter Density, Albedo, dan Anisotropy (<code>g</code>) untuk menciptakan nuansa asap, susu, atau kabut pagi. Besaran fisik utama yang mengatur bagaimana cahaya hilang, memantul, atau menembus kabut dan asap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien extinction (<code>σ_t = σ_a + σ_s</code>) menentukan seberapa cepat cahaya melemah di dalam volume.</li>
    <li>Anisotropy <code>g > 0</code> (forward scattering) menghasilkan halo terang di sekitar sumber cahaya seperti lampu mobil di kabut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Beer-Lambert: transmitansi <code>T(d) = e^(-σ_t × d)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <code>g ≈ 0,6–0,85</code> untuk kabut dan awan realistis; <code>g ≈ 0</code> untuk asap tebal merata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabut dengan <code>σ_t = 0,05 /m</code> pada jarak <code>20 m</code> meloloskan cahaya <code>T = e^(-0,05 × 20) = e^(-1) ≈ 36,8%</code>. Latihan: Hitung transmitansi pada jarak <code>40 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Koefisien Absorpsi, Scattering, dan Fungsi Fase Henyey-Greenstein (Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 10.E (Pencahayaan Lingkungan dengan HDRI (Image-Based Lighting)); menopang 11.B (Volume Scatter Global vs Bounding Box Lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel anisotropy g = 0,999 karena memicu noise firefly ekstrem pada path tracer. Sumber: <em>Pharr, Jakob & Humphreys (2023), Physically Based Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Volume Scatter Global vs Bounding Box Lokal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan domain box terbatas dibanding World Volume global di Blender Cycles. Efisiensi pemangkasan ruang volume agar kamera tidak menembus kabut tak terbatas yang mematikan cahaya langit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>World Volume tak berhingga menyerap seluruh cahaya matahari/HDRI hingga 0% sebelum mencapai adegan.</li>
    <li>Bounding box volume lokal membatasi perhitungan ray marching hanya di sekitar karakter atau ruangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak penglihatan efektif ~ <code>3,0 / σ_t</code> (di mana cahaya tinggal ~<code>5%</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bungkus kabut interior dalam Cube dengan batas tepat mengelilingi ruangan, bukan di World Shader.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>σ_t = 0,02 /m</code>, cahaya dari langit jarak <code>500 m</code> tersisa <code>e^(-10) ≈ 0,0045%</code> jika memakai World Volume global. Latihan: Hitung jarak di mana transmitansi tinggal <code>~5%</code> untuk <code>σ_t = 0,1 /m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Volume Scatter Global vs Bounding Box Lokal (Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.A (Koefisien Absorpsi, Scattering, dan Fungsi Fase Henyey-Greenstein); menopang 11.C (Step Rate, Max Steps, dan Keseimbangan Noise Volumetrik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memasukkan Volume Scatter langsung ke World Output tanpa node clamping jarak (Map Range/Camera Data). Sumber: <em>Blender Manual — Volume Scatter & World Volumes.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Step Rate, Max Steps, dan Keseimbangan Noise Volumetrik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan artefak banding dan menghemat waktu render saat merender simulasi asap dari Buku 09. Mengontrol jarak langkah ray marching pada volume heterogen (asap, awan OpenVDB).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Step Rate kecil meningkatkan akurasi batas awan/asap tetapi melipatgandakan evaluasi voxel per sinar.</li>
    <li>Batas Volume Bounce <code>0</code> memberi single scattering cepat; <code>2–4</code> menghasilkan pendaran lembut awan putih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah langkah rata-rata <code>N_step ≈ L_box / Δs</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Volume Bounce = 0 saat membuat berkas cahaya tipis (god rays), dan <code>2+</code> untuk awan atau ledakan asap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menembus volume setebal <code>4 m</code> dengan langkah <code>0,1 m</code> butuh <code>40</code> evaluasi; memperhalus ke <code>0,025 m</code> melonjak jadi <code>160</code> evaluasi (<code>4×</code> lebih lama). Latihan: Hitung evaluasi jika tebal volume <code>6 m</code> dengan langkah <code>0,2 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Step Rate, Max Steps, dan Keseimbangan Noise Volumetrik (Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.B (Volume Scatter Global vs Bounding Box Lokal); menopang 11.D (Rendering Data OpenVDB untuk Awan, Asap, dan Api).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaikkan Volume Bounces hingga 12 pada asap hitam pekat karena waktu render membengkak tanpa perubahan visual berarti. Sumber: <em>Blender Manual — Cycles Volumes; OpenVDB Documentation.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Rendering Data OpenVDB untuk Awan, Asap, dan Api</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan suhu (Kelvin) ke kurva Blackbody untuk menghasilkan warna api realistis dari kuning ke merah. Menghubungkan grid density, velocity, dan temperature dari simulasi fisika ke shader volume.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas OpenVDB menyimpan data voxel renggang (sparse) agar memori tidak habis oleh ruang kosong.</li>
    <li>Skala suhu api realistis umumnya berkisar dari <code>1.200 K</code> (bara merah) hingga <code>4.000 K</code> (inti putih kekuningan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan atribut <code>density</code> untuk opasitas dan <code>temperature</code> / <code>flame</code> untuk emisi blackbody.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasikan rentang temperature VDB menggunakan Map Range sebelum masuk ke node Blackbody.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grid temperature berkisar <code>0–1</code> yang langsung masuk ke Kelvin <code>1–10</code> tampak hitam pekat; mengalikan dengan <code>3.500</code> memetakan puncak menjadi api putih hangat <code>3.500 K</code>. Latihan: Tentukan warna perkiraan untuk suhu <code>1.500 K</code>, <code>2.800 K</code>, dan <code>6.500 K</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Rendering Data OpenVDB untuk Awan, Asap, dan Api (Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.C (Step Rate, Max Steps, dan Keseimbangan Noise Volumetrik); menopang 11.E (Aerial Perspective dan Kedalaman Atmosfer Adegan Outdoor).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaruh densitas asap konstan tanpa sedikit noise variasi sehingga awan terlihat seperti balok kapas kaku. Sumber: <em>OpenVDB Specification; Blender Manual — Principled Volume.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Aerial Perspective dan Kedalaman Atmosfer Adegan Outdoor</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memadukan Exponential Height Fog (UE5), Fog (Unity), atau pass Mist (Blender) untuk pemisahan kedalaman. Memanfaatkan hamburan atmosfer agar pegunungan jauh tampak biru pudar dan kontrasnya menurun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aerial perspective meniru kelembaban/debu udara yang menurunkan kontras objek jauh sekaligus menggeser warna menuju langit.</li>
    <li>Menggunakan pass Mist di compositing memberi kontrol kabut instan tanpa noise ray marching.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Mist linier: <code>f = clamp((d - d_start) / (d_depth), 0, 1)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Padukan kabut ketinggian eksponensial agar lembah tampak berkabut sementara puncak gunung tetap tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>d_start = 50 m</code> dan <code>d_depth = 200 m</code>, gunung pada jarak <code>150 m</code> menerima kabut <code>(150 - 50) / 200 = 0,5</code> (50%). Latihan: Hitung faktor Mist pada jarak <code>210 m</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Aerial Perspective dan Kedalaman Atmosfer Adegan Outdoor (Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.D (Rendering Data OpenVDB untuk Awan, Asap, dan Api); menopang 11.F (Pencahayaan Volumetrik Real-Time pada Unity & UE5).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membuat kabut menutupi siluet subjek utama dalam jarak 5–10 m tanpa alasan cerita. Sumber: <em>Epic Games Docs — Exponential Height Fog; Birn (2013).</em>.</p>
  </details>
  <details>
  <summary><h3>F. Pencahayaan Volumetrik Real-Time pada Unity & UE5</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyetel Volumetric Fog View Distance dan Temporal Reprojection agar kabut bebas noise flickering. Teknik aproksimasi god rays dan kabut volumetrik dengan anggaran GPU ketat di game engine.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari ray marching penuh tiap piksel dilakukan lewat grid froxel ter-cache dan reprojection antar frame.</li>
    <li>Pada jarak melampaui View Distance, transisi mulus ke Distance Fog biasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian biaya: batasi jumlah lampu lokal yang disetel <code>Cast Volumetric Shadow = True</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nonaktifkan kontribusi volumetrik pada lampu aksen sangat kecil yang hanya menerangi tombol atau panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hanya <code>2</code> lampu sorot panggung + <code>1</code> matahari yang mengaktifkan Volumetric Scattering Intensity > 0, biaya pass froxel tetap ~<code>0,8 ms</code>. Latihan: Sebutkan 2 cara meredam artefak stepping pada froxel kabut.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Pencahayaan Volumetrik Real-Time pada Unity & UE5 (Bab 11: Teknik Atmosfer, Volumetrik, dan Media Berpartisipasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.E (Aerial Perspective dan Kedalaman Atmosfer Adegan Outdoor); menopang 12.A (Scene-Referred Linear vs Display-Referred Gamma).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan 50 lampu titik di koridor sama-sama memicu bayangan volumetrik di GPU mobile/konsol. Sumber: <em>Epic Games Docs — Volumetric Fog; Unity HDRP Volumetric Fog Docs.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Manajemen Warna: Linear, ACES, dan AgX</h2></summary>

<p><strong>Catatan:</strong> Memahami alur scene-referred linear, perbedaan sRGB vs ACEScg vs AgX, serta pemeliharaan dinamika highlight tanpa clipping.</p>

  <details>
  <summary><h3>A. Scene-Referred Linear vs Display-Referred Gamma</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh proses pencahayaan, tekstur non-warna, dan compositing berjalan di ruang warna linier. Perbedaan fundamental antara menyimpan intensitas cahaya fisik tak terbatas dan nilai layar monitor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan fisik cahaya hanya sah dalam ruang linier; operasi perkalian cahaya di ruang sRGB/gamma menghasilkan bayangan berlumpur.</li>
    <li>Display-referred memampatkan rentang dinamis ke <code>0–1</code> untuk monitor standar (Rec.709/sRGB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi sRGB ke linear aproksimasi: <code>L ≈ sRGB^2,2</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga seluruh alur internal (EXR, tekstur data, compositor) dalam linier dan terapkan View Transform hanya di tahap akhir tampilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai sRGB tengah <code>0,5</code> (<code>128/255</code>) mewakili kecerahan linier hanya <code>0,5^2,2 ≈ 0,218</code> (bukan 50% cahaya fisik). Latihan: Hitung nilai linier dari sRGB <code>0,73</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Scene-Referred Linear vs Display-Referred Gamma (Bab 12: Manajemen Warna: Linear, ACES, dan AgX); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 11.F (Pencahayaan Volumetrik Real-Time pada Unity & UE5); menopang 12.B (ACEScg, Working Space Gamut, dan Kompatibilitas Multi-Studio).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpan render intermediate OpenEXR dengan kurva gamma sRGB terpanggang ke dalam piksel. Sumber: <em>OpenColorIO Documentation; Academy ACES Primer.</em>.</p>
  </details>
  <details>
  <summary><h3>B. ACEScg, Working Space Gamut, dan Kompatibilitas Multi-Studio</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan konfigurasi OpenColorIO (OCIO) agar aset lintas perangkat lunak memiliki warna identik. Peran ruang warna lebar ACEScg dalam menjaga konsistensi warna antara Cycles, Maya, Nuke, dan Unreal Engine.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ACEScg memiliki gamut jauh lebih luas daripada sRGB/Rec.709 sehingga pantulan neon dan matahari tidak cepat terkliping.</li>
    <li>Bekerja dengan standar ACES memudahkan kolaborasi antara tim lighting, VFX, dan colorist di DaVinci Resolve.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur OCIO: <code>Input Transform (IDT) → Working Space (ACEScg) → Output Transform (ODT)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah warna tekstur sRGB ke ACEScg melalui IDT yang sesuai, bukan membiarkannya terbaca sebagai raw ACEScg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tekstur sRGB merah murni yang tidak dikonversi IDT ke ACEScg tampak terlalu jenuh dan menyala tidak wajar saat disinari cahaya putih. Latihan: Sebutkan 3 komponen utama alur ACES.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ACEScg, Working Space Gamut, dan Kompatibilitas Multi-Studio (Bab 12: Manajemen Warna: Linear, ACES, dan AgX); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.A (Scene-Referred Linear vs Display-Referred Gamma); menopang 12.C (View Transform: Standard, Filmic, dan AgX di Blender).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur file EXR dalam Rec.709 linear dengan ACEScg tanpa menandai color space di metadata/nama berkas. Sumber: <em>Academy Color Encoding System (ACES) Documentation.</em>.</p>
  </details>
  <details>
  <summary><h3>C. View Transform: Standard, Filmic, dan AgX di Blender</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih AgX untuk menggantikan Filmic/Standard guna menghindari pergeseran warna (skewing) pada cahaya terang. Perbandingan bagaimana tone mapper menangani highlight ekstrem di atas nilai <code>1,0</code> linier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi Standard memotong nilai di atas <code>1,0</code> secara keras sehingga api kuning berubah jadi kuning datar jelek.</li>
    <li>AgX mendesaturasi highlight ekstrem secara mulus menuju putih layaknya film seluloid tanpa membelokkan hue merah menjadi oranye atau biru menjadi cyan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan dinamis: AgX & Filmic menangani rentang ~<code>16,5 stops</code> (<code>-10</code> hingga <code>+6,5 EV</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tampilan kontras Look (mis. Punchy / Medium High Contrast) di AgX saat menilai hasil akhir, bukan menambah saturasi tekstur mentah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu neon biru intensitas linier <code>16,0</code> (+4 stops) tetap tampak biru bersih dengan inti putih di AgX, bukan blok cyan datar. Latihan: Bandingkan kelebihan AgX terhadap Standard pada adegan api.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada View Transform: Standard, Filmic, dan AgX di Blender (Bab 12: Manajemen Warna: Linear, ACES, dan AgX); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.B (ACEScg, Working Space Gamut, dan Kompatibilitas Multi-Studio); menopang 12.D (Eksposur, Look, dan Pengukuran False Color).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyetel pencahayaan akhir menggunakan View Transform Standard lalu beralih ke AgX di menit terakhir. Sumber: <em>Blender Manual — Color Management (AgX & Filmic).</em>.</p>
  </details>
  <details>
  <summary><h3>D. Eksposur, Look, dan Pengukuran False Color</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkalibrasi kecerahan kulit, bayangan pekat, dan highlight jendela menggunakan peta warna eksposur. Menggunakan mode tampilan False Color sebagai light meter digital untuk mendeteksi over/underexposure.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>False Color memetakan rentang kecerahan linier ke spektrum warna diagnostik (mis. ungu = sangat gelap, abu-abu = mid-tone 18%, merah = terbakar).</li>
    <li>Pengukuran ini tidak tertipu oleh kecerahan layar monitor atau lampu ruangan kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mid-gray 18% terletak pada nilai linier <code>0,18</code> (titik referensi tengah eksposur).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa False Color di awal fase blocking lighting untuk memastikan detail wajah dan latar tidak tenggelam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika area dahi karakter pada False Color berwarna merah (<code>> +6 EV</code>), turunkan Key Light sebesar <code>2 stops</code> (faktor <code>1/4</code> intensitas). Latihan: Berapa faktor perkalian intensitas untuk naik <code>3 stops</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Eksposur, Look, dan Pengukuran False Color (Bab 12: Manajemen Warna: Linear, ACES, dan AgX); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.C (View Transform: Standard, Filmic, dan AgX di Blender); menopang 12.E (LUT, Delivery Formats, dan Perbedaan Rec.709 vs HDR10).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menilai keseimbangan gelap-terang hanya dengan menaikkan kecerahan layar laptop Anda. Sumber: <em>Blender Manual — Color Management & False Color.</em>.</p>
  </details>
  <details>
  <summary><h3>E. LUT, Delivery Formats, dan Perbedaan Rec.709 vs HDR10</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kapan menempelkan LUT kreatif di tahap grading akhir dan menjaga ruang kepala warna (headroom). Menyiapkan gambar akhir untuk layar sRGB web, YouTube, bioskop DCI-P3, dan TV HDR10.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Output SDR (Rec.709) dibatasi puncak kecerahan <code>100 nit</code>, sedangkan HDR10 mendukung hingga <code>1.000–4.000 nit</code>.</li>
    <li>Jangan pernah memanggang LUT kreatif ke dalam master EXR sebelum diserahkan ke klien atau colorist.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan export: Render Master EXR 16-bit half-float → Grading/LUT → Encode MP4/ProRes (Rec.709/HDR10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan label color space pada nama file deliverable (mis. <code>_rec709</code> atau <code>_acescg</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbedaan rasio puncak kecerahan HDR10 (<code>1.000 nit</code>) terhadap SDR (<code>100 nit</code>) adalah <code>10×</code> lipat (sekitar <code>+3,3 stops</code> headroom). Latihan: Hitung selisih stop untuk <code>400 nit</code> terhadap <code>100 nit</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada LUT, Delivery Formats, dan Perbedaan Rec.709 vs HDR10 (Bab 12: Manajemen Warna: Linear, ACES, dan AgX); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.D (Eksposur, Look, dan Pengukuran False Color); menopang 13.A (Dekomposisi Beauty Pass: Direct, Indirect, dan Color).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan merender langsung ke format MP4 8-bit terkompresi untuk sequence VFX yang masih butuh compositing. Sumber: <em>OpenColorIO & DaVinci Resolve Color Management Docs.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: AOV, Render Passes, dan Pipeline Compositing</h2></summary>

<p><strong>Catatan:</strong> Memecah gambar render menjadi lapisan Diffuse, Specular, Emission, Depth, Motion Vector, dan Cryptomatte untuk fleksibilitas revisi.</p>

  <details>
  <summary><h3>A. Dekomposisi Beauty Pass: Direct, Indirect, dan Color</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur ekspor Light Path AOV (DiffDir, DiffInd, DiffCol, GlossDir, GlossInd, GlossCol, Trans, Emit). Rumus rekonstruksi fisik lapisan render sehingga Beauty pass dapat dibangun ulang 100% di compositor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah render menjadi lapisan memungkinkan revisi kontras bayangan atau pantulan tanpa merender ulang 3D.</li>
    <li>Menjaga presisi float 16/32-bit mencegah kesalahan pembulatan saat menjumlahkan kembali komponen cahaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Beauty = (DiffDir + DiffInd) × DiffCol + (GlossDir + GlossInd) × GlossCol + Transmission + Emission + Volume</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hasil penggabungan (rebuild) AOV terhadap Beauty asli dengan mode Difference di compositor; layar harus hitam pekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>DiffDir = 0,8</code>, <code>DiffInd = 0,4</code>, dan <code>DiffCol = 0,5</code>, kontribusi Diffuse = <code>(0,8 + 0,4) × 0,5 = 0,6</code>. Latihan: Hitung ulang jika <code>DiffInd</code> dinaikkan <code>+25%</code> di compositor.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Dekomposisi Beauty Pass: Direct, Indirect, dan Color (Bab 13: AOV, Render Passes, dan Pipeline Compositing); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 12.E (LUT, Delivery Formats, dan Perbedaan Rec.709 vs HDR10); menopang 13.B (Light Groups untuk Re-Lighting Instan di Compositor).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan operasi Color Grade langsung di atas Beauty 8-bit saat hanya pantulan logam yang perlu diredupkan. Sumber: <em>Blender Manual — Render Passes & Light Paths.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Light Groups untuk Re-Lighting Instan di Compositor</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah intensitas dan warna lampu (Key, Fill, Rim, Practicals) secara interaktif setelah render selesai. Menyimpan kontribusi tiap lampu atau kelompok lampu ke saluran terpisah dalam satu kali render.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Light Groups sangat menghemat jam render farm saat klien meminta lampu meja sedikit lebih hangat atau rim light dikurangi.</li>
    <li>Tiap Light Group menambah ukuran memori RAM/EXR sebanding dengan jumlah kanal RGB tambahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Beauty = Σ_k LightGroup_k</code> (selama semua lampu dimasukkan tepat ke satu grup).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan lampu berdasarkan fungsi artistik (mis. Key, Fill, Sun, Practicals, Sky) bukan membuat 50 grup terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>5</code> Light Groups RGB dalam OpenEXR 16-bit half-float (<code>6 B/piksel</code> per grup) pada <code>1080p</code> (<code>2,07 juta piksel</code>) menambah <code>~62 MB</code> tak terkompresi (jauh lebih kecil setelah ZIP/DWAA). Latihan: Hitung overhead mentah untuk <code>4</code> grup pada <code>1080p</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Light Groups untuk Re-Lighting Instan di Compositor (Bab 13: AOV, Render Passes, dan Pipeline Compositing); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.A (Dekomposisi Beauty Pass: Direct, Indirect, dan Color); menopang 13.C (Cryptomatte untuk Masking Objek dan Material Otomatis).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memasukkan Environment/World HDRI ke salah satu Light Group jika ingin mengubah kekuatan langit di compositor. Sumber: <em>Blender Manual — Light Groups.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Cryptomatte untuk Masking Objek dan Material Otomatis</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan Cryptomatte di Blender Compositor, Nuke, atau Fusion untuk koreksi warna terisolasi. Membuat matte anti-aliased akurat untuk objek/material tertentu tanpa repot merender ID pass manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cryptomatte menyandikan ID nama objek/material dengan data cakupan sub-piksel sehingga tepi rambut dan motion blur tetap halus.</li>
    <li>Menyimpan Cryptomatte wajib memakai float 32-bit tak terkompresi/ZIP lossless agar bit ID tidak rusak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan kompresi OpenEXR <code>ZIP</code> (lossless) untuk berkas berisi Cryptomatte, jangan <code>DWAA/DWAB</code> (lossy).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan level <code>6</code> (standar) agar 6 objek bertumpuk dengan transparansi dalam satu piksel tetap terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih hanya helm karakter di kerumunan <code>200</code> objek memakai Cryptomatte memakan waktu detik tanpa membuat 10 material holdout manual. Latihan: Mengapa kompresi lossy JPEG/DWAA merusak Cryptomatte?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Cryptomatte untuk Masking Objek dan Material Otomatis (Bab 13: AOV, Render Passes, dan Pipeline Compositing); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.B (Light Groups untuk Re-Lighting Instan di Compositor); menopang 13.D (Depth (Z-Pass), Mist Pass, dan Motion Vector Pass).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menurunkan Cryptomatte ke 16-bit half-float karena bit hash ID objek akan terpotong dan matte gagal dibaca. Sumber: <em>Psyop Cryptomatte Specification; Blender Manual — Cryptomatte.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Depth (Z-Pass), Mist Pass, dan Motion Vector Pass</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kelebihan pass Mist anti-aliased vs Z-Pass non-anti-aliased serta skala kecepatan vector pass. Pass utilitas geometris untuk menambahkan Depth of Field, kabut, dan Motion Blur di tahap pasca-produksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Z-Pass mentah menyimpan jarak meter eksak namun tidak anti-aliased sehingga berisiko tepi bergerigi saat dipakai langsung untuk bokeh.</li>
    <li>Motion Vector menyimpan kecepatan layar per piksel (X, Y) untuk menghasilkan motion blur pasca-render secara cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan <code>Normalisasi jarak</code> pada Mist Pass tercatat (mis. Start <code>5 m</code>, Depth <code>50 m</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Motion Blur native 3D untuk rotasi cepat/blur kamera besar, dan Vector Blur untuk penyesuaian halus sekunder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Objek bergerak sejauh <code>24 px</code> antar frame pada <code>24 FPS</code> dengan shutter angle <code>180°</code> (<code>0,5 frame</code>) menghasilkan panjang streak blur = <code>24 × 0,5 = 12 px</code>. Latihan: Hitung streak untuk shutter <code>90°</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Depth (Z-Pass), Mist Pass, dan Motion Vector Pass (Bab 13: AOV, Render Passes, dan Pipeline Compositing); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.C (Cryptomatte untuk Masking Objek dan Material Otomatis); menopang 13.E (Format Output Multi-Layer OpenEXR dan Strategi Kompresi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai Z-Pass langsung sebagai faktor warna kabut tanpa membatasi nilai tak terhingga (infinity latar). Sumber: <em>Blender Manual — Render Passes (Z, Mist, Vector).</em>.</p>
  </details>
  <details>
  <summary><h3>E. Format Output Multi-Layer OpenEXR dan Strategi Kompresi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan antara ZIP, PIZ, DWAA, dan DWAB untuk sequence animasi maupun penyimpanan arsip. Memilih codec kompresi EXR yang paling efisien antara kecepatan baca, kualitas lossless, dan ukuran disk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>OpenEXR multi-layer menggabungkan puluhan AOV ke satu berkas per frame sehingga manajemen direktori jauh lebih rapi.</li>
    <li>ZIP sangat ideal untuk data presisi (Cryptomatte, Depth, Normal), sedangkan DWAA memangkas ukuran Beauty hingga 80% dengan sedikit kompresi lossy.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi presisi: <code>32-bit float</code> untuk Cryptomatte/Z/Vector; <code>16-bit half-float</code> untuk Beauty dan Light Passes.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kompresi <code>ZIP (16 scanlines)</code> sebagai standar aman studio untuk keseimbangan kecepatan baca dan rasio kompresi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sequence <code>1.000 frame</code> 4K EXR uncompressed (<code>~132 MB/frame</code>) memakan <code>132 GB</code>; dengan kompresi ZIP lossless rata-rata <code>40%</code> turun menjadi <code>~53 GB</code>. Latihan: Hitung penghematan ruang pada <code>500 frame</code> 1080p (<code>32 MB/frame</code> mentah → rasio <code>35%</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Format Output Multi-Layer OpenEXR dan Strategi Kompresi (Bab 13: AOV, Render Passes, dan Pipeline Compositing); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.D (Depth (Z-Pass), Mist Pass, dan Motion Vector Pass); menopang 14.A (Panjang Fokal, Ukuran Sensor, dan Sudut Pandang (FOV)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai PNG 8-bit untuk menyimpan render master yang akan di-grade berat karena muncul banding di langit. Sumber: <em>Academy OpenEXR Technical Specification.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kamera Sinematik, Lensa, dan Depth of Field</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan fisika kamera dunia nyata (focal length, sensor size, aperture f-stop, shutter angle) ke dalam render 3D.</p>

  <details>
  <summary><h3>A. Panjang Fokal, Ukuran Sensor, dan Sudut Pandang (FOV)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih lensa 24 mm (lingkungan), 50 mm (natural), atau 85 mm+ (potret) sesuai emosi adegan. Hubungan trigonometri antara ukuran sensor (Full Frame 36 mm vs Super 35), panjang fokal, dan distorsi perspektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lensa lebar (wide) melebih-lebihkan jarak depan-belakang; lensa telefoto memampatkan kedalaman ruang.</li>
    <li>Perspektif sebenarnya ditentukan oleh posisi jarak kamera, bukan panjang fokal semata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>FOV_h = 2 × arctan(w_sensor / (2 × f))</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan ukuran sensor di Blender/UE5 (mis. Full Frame <code>36×24 mm</code> atau Super 35 <code>24,89×18,66 mm</code>) agar angka mm akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sensor lebar <code>36 mm</code> dengan lensa <code>50 mm</code> memberi <code>FOV_h = 2 × arctan(36 / 100) ≈ 39,6°</code>. Latihan: Hitung FOV horizontal untuk lensa <code>24 mm</code> pada sensor <code>36 mm</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Panjang Fokal, Ukuran Sensor, dan Sudut Pandang (FOV) (Bab 14: Kamera Sinematik, Lensa, dan Depth of Field); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 13.E (Format Output Multi-Layer OpenEXR dan Strategi Kompresi); menopang 14.B (Aperture (f-stop), Kedalaman Ruang (DoF), dan Bokeh).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai lensa 18 mm jarak dekat untuk close-up wajah hero kecuali memang ingin efek karikatur distorsi hidung. Sumber: <em>Blender Manual — Camera Sensor & Lens; Epic Games Cine Camera Docs.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Aperture (f-stop), Kedalaman Ruang (DoF), dan Bokeh</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyetel f-stop, blade count, dan rasio anamorfik untuk menghasilkan bokeh sinematik. Mengontrol ketajaman latar belakang dan bentuk highlight luar fokus melalui bukaan diafragma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Angka f-stop kecil (<code>f/1.4–f/2.8</code>) menghasilkan bokeh dangkal dramatis; f-stop besar (<code>f/8–f/16</code>) membuat hampir seluruh adegan tajam.</li>
    <li>Rasio anamorfik (<code>2:1</code>) meregangkan bokeh menjadi bentuk oval vertikal khas film layar lebar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter bukaan lensa: <code>D = f / N</code> (<code>f</code> = focal length, <code>N</code> = f-stop).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Empty/Focus Target terikat ke kepala karakter agar titik fokus tidak meleset saat kamera bergerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lensa <code>85 mm</code> pada <code>f/2.0</code> memiliki bukaan efektif <code>85 / 2 = 42,5 mm</code>; pada <code>f/8.0</code> menyusut ke <code>10,6 mm</code>. Latihan: Hitung diameter bukaan untuk lensa <code>50 mm</code> pada <code>f/1.4</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Aperture (f-stop), Kedalaman Ruang (DoF), dan Bokeh (Bab 14: Kamera Sinematik, Lensa, dan Depth of Field); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.A (Panjang Fokal, Ukuran Sensor, dan Sudut Pandang (FOV)); menopang 14.C (Shutter Speed, Shutter Angle, dan Motion Blur Sinematik).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai f/0.2 di adegan skala miniatur tanpa menyadari seluruh kota bisa terlihat seperti mainan plastik (tilt-shift). Sumber: <em>Epic Games Documentation — Cine Camera Depth of Field.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Shutter Speed, Shutter Angle, dan Motion Blur Sinematik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur parameter Shutter di Blender Cycles dan UE5 MRQ selaras dengan frame rate proyek. Penerapan aturan 180-degree shutter agar gerak karakter dan pan kamera tampak halus alami.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan sinema <code>180°</code> menetapkan waktu rana terbuka tepat setengah dari durasi satu frame (<code>1 / (2 × FPS)</code>).</li>
    <li>Shutter kecil (<code>45°–90°</code>) menghasilkan gerakan patah tajam (aksi tegang); shutter lebar (<code>270°–360°</code>) memberi blur mimpi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>t_shutter = (θ / 360°) × (1 / FPS)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan posisi Shutter = <code>Center on Frame</code> saat mengirim data ke pipeline compositing atau tracking.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>24 FPS</code> dan shutter <code>180°</code>: <code>t_shutter = 0,5 × (1/24) = 1/48 s ≈ 0,0208 s</code>. Latihan: Hitung <code>t_shutter</code> untuk <code>30 FPS</code> pada shutter <code>180°</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Shutter Speed, Shutter Angle, dan Motion Blur Sinematik (Bab 14: Kamera Sinematik, Lensa, dan Depth of Field); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.B (Aperture (f-stop), Kedalaman Ruang (DoF), dan Bokeh); menopang 14.D (Komposisi Kamera: Rule of Thirds, Framing, dan Aspect Ratio).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa mengaktifkan Motion Blur sebelum merender adegan lari atau roda berputar cepat (kecuali bergaya stop-motion). Sumber: <em>Birn (2013), Digital Lighting & Rendering, ed. 3.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi Kamera: Rule of Thirds, Framing, dan Aspect Ratio</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaktifkan Safe Areas dan Guide Overlays di Blender/Unity/UE5 guna memposisikan elemen hero. Pemanfaatan panduan grid dan rasio aspek layar (16:9, 2.39:1 Scope, 9:16 Vertikal) untuk penceritaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio <code>2.39:1</code> memperluas narasi lanskap sinematik, sedangkan <code>9:16</code> menuntut pemfokusan vertikal ketat untuk media sosial.</li>
    <li>Ruang pandang (headroom dan lead room) mengarahkan mata penonton ke arah karakter bergerak atau berbicara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi umum 2.39:1 berbasis lebar 4K: <code>3840 × 1606</code> piksel (<code>3840 / 2,39 ≈ 1606</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kamera khusus layout terpisah dengan tanda Safe Title jika video akan dipotong menjadi versi 16:9 dan 9:16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lebar <code>1920 px</code> pada rasio sinema <code>2.39:1</code> memiliki tinggi aktif <code>1920 / 2,39 ≈ 803 px</code> (tersisa <code>138,5 px</code> letterbox atas-bawah di layar 1080p). Latihan: Hitung tinggi untuk rasio <code>1.85:1</code> pada lebar <code>1920 px</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Komposisi Kamera: Rule of Thirds, Framing, dan Aspect Ratio (Bab 14: Kamera Sinematik, Lensa, dan Depth of Field); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.C (Shutter Speed, Shutter Angle, dan Motion Blur Sinematik); menopang 14.E (Efek Optik Lensa: Vignette, Chromatic Aberration, dan Lens Flare).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memotong puncak kepala karakter atau menyentuhkan objek hero tepat di tepi bingkai luar. Sumber: <em>Mascelli (1998), The Five C's of Cinematography.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Efek Optik Lensa: Vignette, Chromatic Aberration, dan Lens Flare</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur intensitas lens distortion, vignette, dan glare streak secara halus pada compositing. Menambahkan ketidaksempurnaan lensa fisik secara terkendali di pasca-produksi agar gambar tidak tampak steril.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Chromatic aberration tipis terjadi di tepi layar akibat perbedaan indeks refraksi warna merah/biru pada kaca lensa.</li>
    <li>Vignette halus mengarahkan perhatian mata penonton dari pojok layar menuju titik fokus tengah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pedoman subtil: chromatic aberration < <code>0,01–0,02</code>; vignette darkening < <code>10–15%</code> di sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan efek lensa di tahap compositing agar tetap dapat dikurangi atau dimatikan sesuai umpan balik sutradara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah vignette halus menggelapkan sudut dari luminansi <code>0,50</code> ke <code>0,43</code> (penurunan <code>14%</code>), menjaga keterbacaan detail bayangan. Latihan: Sebutkan 2 tanda penggunaan efek lensa yang berlebihan pada render amatir.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Efek Optik Lensa: Vignette, Chromatic Aberration, dan Lens Flare (Bab 14: Kamera Sinematik, Lensa, dan Depth of Field); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.D (Komposisi Kamera: Rule of Thirds, Framing, dan Aspect Ratio); menopang 15.A (Master Lighting Rig dan Kontinuitas Antar Shot).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengaktifkan chromatic aberration tebal di seluruh wajah tengah karena menurunkan persepsi ketajaman render. Sumber: <em>Blender Manual — Compositor Lens Distortion & Glare.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Workflow Rendering untuk Film dan Animasi</h2></summary>

<p><strong>Catatan:</strong> Merancang pipeline produksi multi-shot, kontinuitas cahaya antar kamera, render layers, serta strategi manajemen render farm.</p>

  <details>
  <summary><h3>A. Master Lighting Rig dan Kontinuitas Antar Shot</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga konsistensi arah matahari, suhu warna, dan eksposur ketika kamera berganti sudut dalam satu adegan. Membangun satu berkas pencahayaan induk (sequence master) lalu mewariskan override spesifik tiap shot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Master lighting file memastikan seluruh 10–30 shot dalam satu adegan memiliki rasa waktu dan palet warna yang sama.</li>
    <li>Perubahan artistik per shot (mis. geser rim light sedikit pada close-up) disimpan sebagai override lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur hierarki: <code>Master_Env_Light → Shot_010_Override, Shot_020_Override</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bola krom dan abu-abu 18% (look-dev sphere) pada setiap transisi adegan untuk verifikasi keseragaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika adegan berisi <code>15 shot</code> dan butuh revisi suhu cahaya senja, memperbarui Master file menerapkan perubahan serentak di semua shot dalam hitungan detik. Latihan: Susun daftar 4 elemen yang dikunci pada Master Lighting Rig.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Master Lighting Rig dan Kontinuitas Antar Shot (Bab 15: Workflow Rendering untuk Film dan Animasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 14.E (Efek Optik Lensa: Vignette, Chromatic Aberration, dan Lens Flare); menopang 15.B (View Layers / Render Layers untuk Pemisahan FG, MG, BG).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyalin-tempel (duplicate) setup lampu penuh secara manual ke 15 file shot terpisah. Sumber: <em>Pixar OpenUSD Documentation — Layering & Overrides.</em>.</p>
  </details>
  <details>
  <summary><h3>B. View Layers / Render Layers untuk Pemisahan FG, MG, BG</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghemat waktu revisi dengan hanya merender ulang karakter ketika animasi berubah tanpa menyentuh latar. Memecah adegan menjadi lapisan latar depan, karakter utama, dan latar belakang menggunakan Holdout/Indirect Only.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Holdout memotong lubang alfa akurat di tempat objek penutup berada sambil tetap membiarkan bayangan interaktif.</li>
    <li>Indirect Only memastikan karakter tetap menerima pantulan warna dan bayangan dari lingkungan sekitar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga layer klasik animasi: <code>BG (Background) + CH (Character + Shadow Catcher) + FX (Volume/Particles)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan bayangan karakter di lantai ditangkap oleh Shadow Catcher atau layer terpisah agar komposit menempel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Revisi ekspresi wajah pada shot <code>200 frame</code> hanya perlu merender ulang layer CH (<code>12 s/frame</code>) dibanding seluruh scene (<code>60 s/frame</code>), menghemat <code>80%</code> biaya farm (<code>2,67 jam</code>). Latihan: Hitung penghematan waktu untuk <code>150 frame</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada View Layers / Render Layers untuk Pemisahan FG, MG, BG (Bab 15: Workflow Rendering untuk Film dan Animasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.A (Master Lighting Rig dan Kontinuitas Antar Shot); menopang 15.C (Manajemen Render Farm dan Distribusi Frame (Chunking)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mematikan koleksi dinding/lantai seluruhnya pada layer karakter karena hilangnya pantulan warna global. Sumber: <em>Blender Manual — View Layers & Holdout/Indirect Only.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Render Farm dan Distribusi Frame (Chunking)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ukuran chunk, anggaran waktu render, dan estimasi biaya node-hour sebelum meluncurkan job. Membagi beban ratusan hingga ribuan frame ke banyak node komputasi lokal atau cloud farm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah frame menjadi paket kecil (chunk 1–5 frame) mempercepat deteksi kegagalan node tanpa kehilangan progres besar.</li>
    <li>Selalu kirim job uji 3 frame (pertama, tengah, akhir) untuk memverifikasi tekstur hilang atau artefak simulasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Total Waktu = (N_frame × t_frame) / N_node</code> (dengan asumsi overhead startup scene diabaikan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kemas semua jalur tekstur menjadi path relatif atau gunakan Pack/Collect Assets sebelum mengunggah ke cloud farm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Animasi <code>1.200 frame</code> dengan <code>t_frame = 2 menit</code> butuh <code>2.400 menit = 40 jam</code> di 1 mesin, tetapi hanya <code>2,5 jam</code> pada <code>16 node</code> (ditambah overhead ~<code>5–10%</code>). Latihan: Hitung durasi pada <code>10 node</code> untuk <code>900 frame</code> @ <code>3 menit/frame</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Manajemen Render Farm dan Distribusi Frame (Chunking) (Bab 15: Workflow Rendering untuk Film dan Animasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.B (View Layers / Render Layers untuk Pemisahan FG, MG, BG); menopang 15.D (Mengatasi Flickering Temporal pada Animasi Path Traced).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan langsung mengirim seluruh 1.000 frame ke render farm berbayar tanpa uji 3 frame representatif. Sumber: <em>Deadline / Flamenco Render Manager Documentation.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi Flickering Temporal pada Animasi Path Traced</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menstabilkan pola sampling dan pengaturan denoiser agar film animasi bersih dari efek mendidih. Mendiagnosis sumber kedipan antar frame (noise acak, denoiser per-frame, atau adaptive sampling).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seed acak yang berubah tiap frame menyebar noise menjadi film-grain halus; seed statis membuat noise menempel di layar (dirty glass).</li>
    <li>Gunakan nilai sampel dasar cukup tinggi agar denoiser spasial tidak mengubah bentuk tekstur halus tiap frame.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengaturan aman Cycles animasi: aktifkan <code>Animated Seed</code> + noise threshold ketat (<code>0,005–0,01</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi animasi hasil render pada kecepatan penuh <code>24 FPS</code>; artefak temporal sering tidak terlihat pada gambar diam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaikkan sampel dari <code>64 spp</code> ke <code>256 spp</code> menurunkan varians mentah sebesar <code>2×</code> dan menghentikan tekstur batu berkedip pasca-OIDN. Latihan: Mengapa static seed pada Cycles terlihat mengganggu saat kamera bergerak?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Mengatasi Flickering Temporal pada Animasi Path Traced (Bab 15: Workflow Rendering untuk Film dan Animasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.C (Manajemen Render Farm dan Distribusi Frame (Chunking)); menopang 15.E (Keterkaitan dengan Output Simulasi dan Animasi (Buku 07–10)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan hanya memeriksa frame 1, 50, dan 100 sebagai gambar diam untuk meloloskan QC animasi. Sumber: <em>Blender Manual — Cycles Sampling Seed & Temporal Stability.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan dengan Output Simulasi dan Animasi (Buku 07–10)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa atribut motion blur kecepatan (velocity), skala unit, dan variasi FPS agar tidak terjadi loncatan frame. Menjaga sinkronisasi cache Alembic/OpenVDB/USD saat masuk ke tahap rendering akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cache simulasi cairan/kain (Buku 09) membutuhkan atribut kecepatan vertex/voxel agar motion blur Cycles dan UE5 akurat.</li>
    <li>Pastikan seluruh file referensi animasi dikunci pada FPS seragam (mis. <code>24 FPS</code> film atau <code>30 FPS</code> siaran).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pra-render: <code>Frame Range</code>, <code>FPS</code>, <code>Skala Unit</code>, dan <code>Velocity Attribute</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bekukan versi cache (versioning <code>v001, v002</code>) agar render ulang shot lama tetap dapat direproduksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketidakselarasan cache <code>30 FPS</code> di dalam timeline <code>24 FPS</code> membuat simulasi kain berjalan <code>24/30 = 0,8×</code> lebih lambat (slow-motion). Latihan: Sebutkan 2 atribut wajib pada OpenVDB agar api dapat dirender.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Keterkaitan dengan Output Simulasi dan Animasi (Buku 07–10) (Bab 15: Workflow Rendering untuk Film dan Animasi); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.D (Mengatasi Flickering Temporal pada Animasi Path Traced); menopang 16.A (Anggaran Waktu Frame (Frame Budget) dan Profiling Bottleneck).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengarahkan path cache langsung ke folder sementara tanpa mengarsipkannya bersama file master scene. Sumber: <em>Alliance for OpenUSD & Alembic Specification.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Workflow Rendering untuk Game Real-Time</h2></summary>

<p><strong>Catatan:</strong> Menyeimbangkan estetika visual dan stabilitas frame rate (30/60/120 FPS) menggunakan profiling GPU, LOD, dan upscaling.</p>

  <details>
  <summary><h3>A. Anggaran Waktu Frame (Frame Budget) dan Profiling Bottleneck</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca profiler GPU (RenderDoc, Unity Frame Debugger, UE5 GPU Visualizer) secara terstruktur. Memisahkan apakah perlambatan FPS berasal dari CPU (Game/Render thread) atau GPU (Vertex/Pixel shader).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frame time total ditentukan oleh thread paling lambat (CPU atau GPU), bukan penjumlahan langsung keduanya.</li>
    <li>Menurunkan resolusi layar membantu bila GPU pixel-bound, namun tidak berefek bila CPU draw-call-bound.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><code>FPS = 1000 / max(t_CPU, t_GPU)</code> (dalam milidetik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu profil pada build terkompilasi (standalone), bukan di dalam jendela Editor yang penuh overhead UI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>t_CPU = 10 ms</code> dan <code>t_GPU = 20 ms</code>, frame time = <code>20 ms</code> (<code>50 FPS</code>) → game GPU-bound; memangkas GPU ke <code>14 ms</code> langsung menaikkan FPS ke <code>1000/14 ≈ 71,4 FPS</code>. Latihan: Tentukan bottleneck jika <code>t_CPU = 18 ms</code> dan <code>t_GPU = 11 ms</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Anggaran Waktu Frame (Frame Budget) dan Profiling Bottleneck (Bab 16: Workflow Rendering untuk Game Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 15.E (Keterkaitan dengan Output Simulasi dan Animasi (Buku 07–10)); menopang 16.B (Culling: Frustum, Occlusion, dan Distance Culling).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menurunkan ukuran seluruh tekstur saat profiling sebenarnya menunjukkan CPU bottleneck draw calls. Sumber: <em>Akenine-Möller et al. (2018); Epic Games GPU Profiling Docs.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Culling: Frustum, Occlusion, dan Distance Culling</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi Precomputed/Dynamic Occlusion Culling dan Cull Distance Volumes pada game engine. Mencegah GPU membuang waktu menggambar objek di luar kamera atau tertutup dinding padat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frustum culling membuang objek di luar bidang pandang; occlusion culling membuang objek di balik tembok/gunung.</li>
    <li>Distance culling menyembunyikan props kecil (kaleng, kerikil) ketika terlalu kecil untuk terbaca mata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan beban: <code>Draw_aktif = Draw_total - (Culled_frustum + Culled_occlusion + Culled_distance)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ruangan interior memiliki dinding kokoh yang terdaftar sebagai Occluder agar kota di luar tidak ikut dirender.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di kota dengan <code>8.000</code> objek, frustum culling menyisakan <code>2.500</code> objek dan occlusion culling memotongnya menjadi <code>650</code> objek yang benar-benar digambar (turun <code>91,9%</code>). Latihan: Hitung persentase sisa objek jika occlusion hanya menyisakan <code>1.250</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Culling: Frustum, Occlusion, dan Distance Culling (Bab 16: Workflow Rendering untuk Game Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.A (Anggaran Waktu Frame (Frame Budget) dan Profiling Bottleneck); menopang 16.C (Level of Detail (LOD), HLOD, dan Streaming Tekstur (Mipmaps)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa ukuran bounds objek karena bounds terlalu kecil membuat objek mendadak hilang (popping) di tepi layar. Sumber: <em>Unity Documentation — Occlusion Culling; UE5 Visibility Culling Docs.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Level of Detail (LOD), HLOD, dan Streaming Tekstur (Mipmaps)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan rantai LOD0–LOD3 serta memastikan mipmaps aktif guna mencegah shimmer dan boros VRAM. Menurunkan kompleksitas geometri dan resolusi tekstur seiring bertambahnya jarak objek dari kamera.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai LOD memangkas jumlah segitiga <code>~50%</code> di setiap tingkat transisi jarak.</li>
    <li>HLOD menggabungkan sekumpulan gedung jauh menjadi satu mesh tunggal ber-draw call minimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan klasik memori mipmap penuh (setiap tingkat 1/4 luas): faktor total ≈ <code>4/3 ≈ 1,333×</code> tekstur dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bias streaming mipmap konservatif agar hero asset di dekat kamera tetap tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hero asset <code>20.000</code> segitiga di LOD0 turun ke LOD1 (<code>10.000</code>), LOD2 (<code>5.000</code>), dan LOD3 (<code>2.500</code>). Latihan: Hitung ukuran total rantai mipmap untuk tekstur dasar <code>16 MB</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Level of Detail (LOD), HLOD, dan Streaming Tekstur (Mipmaps) (Bab 16: Workflow Rendering untuk Game Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.B (Culling: Frustum, Occlusion, dan Distance Culling); menopang 16.D (Temporal Upscaling: TSR, DLSS, dan FSR).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mematikan mipmaps pada tekstur 3D dunia karena memicu shimmering/aliasing berat dan merusak cache tekstur GPU. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Temporal Upscaling: TSR, DLSS, dan FSR</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih rasio skala internal (Quality, Balanced, Performance) untuk menaikkan FPS secara signifikan. Merender frame internal di resolusi lebih rendah lalu merekonstruksi gambar 4K tajam berbasis riwayat temporal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Merender di <code>1080p</code> (2,07 juta piksel) dan melakukan upscale ke <code>4K</code> (8,29 juta piksel) memangkas jumlah piksel shader hingga <code>75%</code>.</li>
    <li>Upscaler modern mengandalkan Motion Vector akurat agar objek bergerak cepat bebas ghosting.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode Quality tipikal: skala resolusi linear <code>66,7%</code> (luas piksel ≈ <code>44,4%</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh objek bergerak atau ber-WPO mengeluarkan Motion Vector valid untuk mencegah jejak bayangan buram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target <code>4K (3840×2160)</code> pada mode Quality (<code>66,7%</code>) merender secara internal di <code>2560×1440</code> (<code>3,69M</code> piksel alih-alih <code>8,29M</code> piksel). Latihan: Hitung resolusi internal untuk mode Performance (<code>50%</code> linear).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Temporal Upscaling: TSR, DLSS, dan FSR (Bab 16: Workflow Rendering untuk Game Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.C (Level of Detail (LOD), HLOD, dan Streaming Tekstur (Mipmaps)); menopang 16.E (Art Direction Real-Time: Keterbacaan Siluet dan Kontras Value).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menonaktifkan output Velocity/Motion Vector pada material animasi khusus bila memakai TSR atau DLSS. Sumber: <em>Epic Games Docs — Temporal Super Resolution (TSR).</em>.</p>
  </details>
  <details>
  <summary><h3>E. Art Direction Real-Time: Keterbacaan Siluet dan Kontras Value</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi screenshot game dalam mode grayscale (hitam-putih) untuk menguji pemisahan value latar dan subjek. Memastikan karakter, musuh, dan jalur navigasi mudah dikenali di tengah dunia game yang padat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemain memindai level dalam hitungan milidetik; siluet dan kontras nilai (terang-gelap) lebih cepat dibaca daripada warna.</li>
    <li>Pemisahan atmosfer (kabut halus dan desaturasi latar) memandu mata ke pintu keluar atau objek interaksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hierarki visual klasik: Latar (kontras rendah) → Midground (sedang) → Karakter/Interaksi (kontras tinggi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lampu pemandu halus (leading light) untuk menuntun arah gerak pemain tanpa panah UI besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurunkan kontras tekstur dinding latar sebesar <code>30%</code> langsung mengangkat keterbacaan karakter yang memakai jubah kontras tinggi. Latihan: Sebutkan 3 cara memandu mata pemain menggunakan tata cahaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Art Direction Real-Time: Keterbacaan Siluet dan Kontras Value (Bab 16: Workflow Rendering untuk Game Real-Time); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.D (Temporal Upscaling: TSR, DLSS, dan FSR); menopang 17.A (Pencahayaan Alami Interior: Portal Light dan Bounce Jendela).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membuat setiap sudut ruangan sama terang dan sama jenuh sehingga pemain kebingungan mencari tujuan. Sumber: <em>Unity & Unreal Engine Game Lighting Best Practices.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior</h2></summary>

<p><strong>Catatan:</strong> Menerapkan pencahayaan siang/senja akurat, integrasi data CAD/BIM, serta penataan kamera vertikal presisi untuk klien arsitektur.</p>

  <details>
  <summary><h3>A. Pencahayaan Alami Interior: Portal Light dan Bounce Jendela</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonfigurasi Light Portals di Cycles dan rasio eksposur luar–dalam ruangan agar seimbang. Membantu path tracer menemukan celah jendela kecil agar interior cepat bersih dari noise.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa portal, mayoritas sinar dari dalam kamar terbuang menabrak tembok sehingga area sudut ber-noise berat.</li>
    <li>Di dunia nyata, perbedaan eksposur siang luar ruang vs interior mencapai <code>6–8 stops</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tempatkan Area Light mode Portal tepat sejajar di sisi luar kusen jendela menghadap ke dalam ruangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kombinasi cahaya langit biru (cool) lewat jendela dan lampu aksen tungsten hangat (<code>2.700–3.000 K</code>) di interior.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang Portal Light di <code>2</code> jendela besar memangkas varians noise interior hingga <code>~50%</code> pada jumlah sampel sama (setara hemat <code>4×</code> waktu render). Latihan: Sebutkan 2 perbedaan lampu Area biasa vs mode Portal di Cycles.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Pencahayaan Alami Interior: Portal Light dan Bounce Jendela (Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 16.E (Art Direction Real-Time: Keterbacaan Siluet dan Kontras Value); menopang 17.B (Pencahayaan Buatan Arsitektur dan Profil IES).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memberi warna atau daya sendiri pada Area Light yang sudah diaktifkan sebagai Light Portal. Sumber: <em>Blender Manual — Light Portals.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pencahayaan Buatan Arsitektur dan Profil IES</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan profil IES downlight, wall-washer, dan lampu gantung agar presentasi arsitektur meyakinkan. Memakai berkas photometric IES resmi pabrikan lampu untuk menghasilkan pola jatuh cahaya realistis di dinding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berkas <code>.ies</code> menyimpan tabel intensitas candela untuk setiap sudut vertikal dan horizontal lampu nyata.</li>
    <li>Scallop cahaya (lengkungan parabola terang di dinding dekat plafon) menjadi ciri khas visualisasi interior profesional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan jarak offset standar wall-washer dari dinding (mis. <code>30–60 cm</code>) sesuai panduan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan geometri lampu fisik (housing) tidak menutupi titik pancar IES sehingga cahaya terblokir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh downlight IES <code>1.200 lm</code> berjarak <code>0,4 m</code> dari dinding beton memunculkan scallop simetris tajam yang menghidupkan tekstur cat. Latihan: Mengapa berkas IES lebih baik dari Spot Light polos untuk ArchViz?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Pencahayaan Buatan Arsitektur dan Profil IES (Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.A (Pencahayaan Alami Interior: Portal Light dan Bounce Jendela); menopang 17.C (Kamera Arsitektur: Tilt-Shift (Vertical Correction)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggeser sumber cahaya IES terlalu dekat ke dinding (1 cm) yang menciptakan hotspot terbakar tak wajar. Sumber: <em>IES LM-63 Standard; Epic Games Docs — IES Light Profiles.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Kamera Arsitektur: Tilt-Shift (Vertical Correction)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur orientasi kamera mendatar (pitch <code>0°</code>) dan menggeser Lens Shift Y di Blender/UE5. Menjaga garis vertikal tiang, dinding, dan kusen pintu tetap sejajar lurus tegak di gambar render.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menengadahkan kamera ke atas saat memotret gedung membuat dinding tampak miring mengerucut ke dalam.</li>
    <li>Shift vertical menggeser bidang tangkap ke atas tanpa memiringkan sumbu lensa sehingga vertikal tetap tegak 90°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ArchViz: <code>Rotation X = 90°</code> (Blender horizon rata), lalu atur <code>Shift Y</code> (<code>0,05–0,25</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan tinggi kamera interior setinggi mata manusia duduk/berdiri (<code>1,2–1,6 m</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih memiringkan kamera <code>15°</code> ke atas untuk memotret menara <code>40 m</code>, menggeser Shift Y sebesar <code>+0,18</code> meratakan seluruh garis kolom gedung. Latihan: Berapa rentang tinggi kamera nyaman untuk ruang tamu?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Kamera Arsitektur: Tilt-Shift (Vertical Correction) (Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.B (Pencahayaan Buatan Arsitektur dan Profil IES); menopang 17.D (Material Arsitektur Realistis: Kayu, Beton, Kaca, dan Kain).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa mengembalikan Shift Y ke 0 jika berpindah ke sudut bird's-eye view dramatis. Sumber: <em>Blender Manual — Camera Shift; Architectural Photography Guidelines.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Material Arsitektur Realistis: Kayu, Beton, Kaca, dan Kain</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari tampilan 'terlalu bersih seperti plastik CG' lewat peta grunge/imperfection skala besar. Membangun variasi mikro-roughness, bevel tepi, dan ketidaksempurnaan halus agar ruangan tampak nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut dinding dan meja di dunia nyata tidak pernah tajam matematis 90°; bevel <code>1–3 mm</code> menangkap kilau highlight penentu realisme.</li>
    <li>Variasi roughness tipis pada lantai parket kayu mencegah pantulan rata seperti cermin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan skala UV konsisten (real-world scale, mis. <code>1×1 m</code> atau <code>2×2 m</code>) untuk seluruh dinding dan lantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan node Ambient Occlusion halus di sudut pertemuan lantai–dinding untuk menanamkan rasa kontak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memadukan peta Roughness kayu dengan rentang <code>0,25–0,48</code> (bukan nilai konstan <code>0,3</code>) membedakan alur urat kayu matte dari lapisan vernis. Latihan: Sebutkan 3 imperfection halus pada kaca jendela nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Material Arsitektur Realistis: Kayu, Beton, Kaca, dan Kain (Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.C (Kamera Arsitektur: Tilt-Shift (Vertical Correction)); menopang 17.E (Interaktif ArchViz Real-Time: Paket Tur Virtual UE5 & Web).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memasang tekstur kayu raksasa di mana satu urat kayu selebar 50 cm pada bingkai pintu 80 cm. Sumber: <em>Blender & UE5 ArchViz Material Guides.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Interaktif ArchViz Real-Time: Paket Tur Virtual UE5 & Web</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengemas pengalaman eksplorasi real-time lengkap dengan UI pengganti material dan mode waktu (siang/malam). Menyiapkan walkthrough interaktif beresolusi tinggi menggunakan UE5 Lumen/Nanite untuk klien properti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klien properti dapat berpindah ruangan bebas, mengganti warna lantai, atau menguji posisi matahari jam 09.00 vs 17.00.</li>
    <li>Gunakan Pixel Streaming bila klien ingin mengakses tur berat UE5 langsung dari peramban web tanpa GPU mahal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target minimum kenyamanan eksplorasi ArchViz: <code>30–60 FPS</code> stabil di <code>1080p–1440p</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji navigasi collision di tangga dan pintu agar klien tidak menembus dinding saat tur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyediakan <code>3</code> skenario waktu (Pagi, Siang, Senja) via SunSky UE5 menaikkan durasi evaluasi klien tanpa merender <code>30</code> gambar still terpisah. Latihan: Sebutkan 2 kelebihan Pixel Streaming dibanding file exe besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Interaktif ArchViz Real-Time: Paket Tur Virtual UE5 & Web (Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.D (Material Arsitektur Realistis: Kayu, Beton, Kaca, dan Kain); menopang 17.F (Transisi Data CAD/BIM (Revit, SketchUp, Rhino) ke Pipeline Render).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyerahkan paket ArchViz real-time tanpa menguji performa di GPU laptop standar milik klien. Sumber: <em>Epic Games Docs — Architectural Visualization & Pixel Streaming.</em>.</p>
  </details>
  <details>
  <summary><h3>F. Transisi Data CAD/BIM (Revit, SketchUp, Rhino) ke Pipeline Render</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan alur impor Datasmith (UE5) atau FBX/glTF terstruktur guna menjaga hierarki material. Membersihkan topologi berlebih, normal terbalik, dan UV rusak hasil ekspor software arsitektur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model BIM umumnya berisi jutaan poligon tersembunyi (baut dalam pipa) dan segitiga tumpang tindih (z-fighting).</li>
    <li>Gunakan plugin Datasmith untuk membawa metadata Revit/SketchUp dan posisi lampu secara otomatis ke UE5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist bersih CAD: hapus duplikat face, perbaiki normal menghadap luar, dan satukan objek berdasar material.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kembali skala jendela dan tinggi pintu (standar pintu ~<code>2,1 m</code>) sesaat setelah impor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghapus geometri mekanikal tersembunyi di balik plafon memangkas beban segitiga bangunan kantor dari <code>12 juta</code> ke <code>3,5 juta</code> (turun <code>70,8%</code>). Latihan: Sebutkan 2 artefak khas hasil impor SketchUp tanpa cleanup.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Transisi Data CAD/BIM (Revit, SketchUp, Rhino) ke Pipeline Render (Bab 17: Visualisasi Arsitektur (ArchViz) dan Interior); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.E (Interaktif ArchViz Real-Time: Paket Tur Virtual UE5 & Web); menopang 18.A (Ekosistem Studio Animasi Indonesia dan Standar Internasional).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan langsung merender file mentah SketchUp sebelum memeriksa arah backface (normal terbalik). Sumber: <em>Epic Games Docs — Datasmith Workflows.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Workflow Industri Studio Animasi Indonesia dan Global</h2></summary>

<p><strong>Catatan:</strong> Memetakan standar kolaborasi lintas departemen, naming convention, manajemen waktu, dan peluang ekosistem produksi animasi Indonesia.</p>

  <details>
  <summary><h3>A. Ekosistem Studio Animasi Indonesia dan Standar Internasional</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan portofolio lighting/rendering yang memenuhi tolok ukur klien lokal maupun luar negeri. Peta kapabilitas studio animasi lokal (serial TV, IP film layar lebar, layanan outsourcing VFX) terhadap ekspektasi global.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Studio Indonesia aktif memproduksi IP lokal (mis. Visinema Pictures, MSV Pictures, Kumata) sekaligus proyek layanan internasional.</li>
    <li>Standar teknis seperti OpenEXR multi-layer, ACES/OCIO, dan OpenUSD mempermudah kolaborasi lintas negara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fokus keterampilan yang dicari: konsistensi visual shot-ke-shot, ketepatan deadline farm, dan pemahaman color pipeline.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan reel lighting dengan breakdown progresif: Wireframe → Clay/AO → Lighting → Final Comp.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reel berdurasi <code>60–90 detik</code> dengan <code>6–8 shot</code> terkuat jauh lebih efektif daripada 4 menit campuran shot latihan awal. Latihan: Rancang urutan 4 shot unggulan untuk showreel lighting artist.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Ekosistem Studio Animasi Indonesia dan Standar Internasional (Bab 18: Workflow Industri Studio Animasi Indonesia dan Global); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 17.F (Transisi Data CAD/BIM (Revit, SketchUp, Rhino) ke Pipeline Render); menopang 18.B (Konvensi Penamaan, Struktur Folder, dan Versioning Produksi).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan hanya menampilkan gambar diam cantik tanpa membuktikan kemampuan menjaga kontinuitas dalam shot bergerak. Sumber: <em>BEKRAF / Kemenparekraf Subsektor Animasi Reports; Standard VFX Pipeline Guides.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Penamaan, Struktur Folder, dan Versioning Produksi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pola penamaan standar industri untuk scene, render layer, AOV, dan output EXR. Disiplin organisasi berkas agar ratusan shot dan terabyte cache tidak pernah tertimpa atau hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama berkas wajib bebas spasi dan karakter khusus, memuat kode proyek, sequence, shot, departemen, versi, dan padding frame.</li>
    <li>Padding 4 digit (<code>0001</code>) memastikan urutan frame terurut benar di setiap OS dan software compositing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola standar: <code>PRJ_SEQ010_SH020_LGT_v003.####.exr</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan versi naik (<code>v001 → v002</code>) dan pindahkan file usang ke folder <code>_old/</code> alih-alih menimpa file disetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>120 frame</code> pada sequence <code>SH020</code> tersimpan sebagai <code>...v003.1001.exr</code> hingga <code>...v003.1120.exr</code> (mulai frame 1001 standar VFX untuk memberi ruang handle pra-roll). Latihan: Tulis nama berkas render versi 2 untuk shot <code>045</code> sequence <code>02</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Konvensi Penamaan, Struktur Folder, dan Versioning Produksi (Bab 18: Workflow Industri Studio Animasi Indonesia dan Global); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.A (Ekosistem Studio Animasi Indonesia dan Standar Internasional); menopang 18.C (Komunikasi Revisi: Turntable, Contact Sheet, dan Dailies).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menamai berkas dengan <code>Final_Final_Revisi_Fix_Banget.blend</code>. Sumber: <em>VFX Reference Platform & ASWF Guidelines.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Komunikasi Revisi: Turntable, Contact Sheet, dan Dailies</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan materi review yang jelas (overlay metadata nama shot, frame, focal length, warna LUT). Proses review harian tim (dailies) dengan catatan timestamp terukur dan iterasi cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Burn-in metadata pada preview video mempercepat identifikasi shot dan versi ketika sutradara memberi catatan.</li>
    <li>Mulai iterasi dari render resolusi setengah atau clay lighting sebelum mengunci render final penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data burn-in minimal: Nama file, Nomor Frame, Tanggal, Focal Length, dan Nama Artist.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tanggapan revisi dalam daftar poin terukur (mis. '+0,5 stop rim light di frame 1040–1080').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Merender preview dailies pada <code>50%</code> resolusi (<code>960×540</code>) membutuhkan <code>1/4</code> jumlah piksel 1080p sehingga catatan revisi dapat dikumpulkan di hari yang sama. Latihan: Sebutkan 4 informasi wajib pada burn-in dailies.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Komunikasi Revisi: Turntable, Contact Sheet, dan Dailies (Bab 18: Workflow Industri Studio Animasi Indonesia dan Global); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.B (Konvensi Penamaan, Struktur Folder, dan Versioning Produksi); menopang 18.D (Strategi Efisiensi Biaya Cloud Render vs Workstation Lokal).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengirim video preview polos tanpa nomor frame sehingga supervisor kesulitan menunjuk detik kesalahan. Sumber: <em>ShotGrid / ftrack Production Tracking Standards.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Efisiensi Biaya Cloud Render vs Workstation Lokal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung estimasi biaya render proyek skala indie hingga studio menengah sebelum produksi dimulai. Analisis titik impas (break-even) antara menyewa GPU cloud farm per jam vs membeli workstation baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Workstation lokal memberi iterasi look-dev interaktif tanpa latensi upload; cloud farm unggul saat puncak deadline (burst rendering).</li>
    <li>Ukuran aset yang terlalu besar (ratusan GB) bisa membuat biaya waktu unggah/egress mengalahkan keuntungan kecepatan farm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus biaya cloud: <code>Biaya = Total_Frame × (t_frame_jam) × Tarif_per_node_jam</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan kompresi tekstur cerdas dan gunakan instancing sebelum mengunggah proyek ke farm agar waktu muat turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>600 frame</code> @ <code>5 menit/frame</code> (<code>50 node-jam</code>) dengan tarif <code>USD 0,80/node-jam</code> memakan biaya <code>USD 40</code>; lebih hemat dibanding menunda pengiriman proyek seminggu. Latihan: Hitung biaya untuk <code>1.500 frame</code> @ <code>4 menit/frame</code> dengan tarif <code>USD 0,60/node-jam</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Strategi Efisiensi Biaya Cloud Render vs Workstation Lokal (Bab 18: Workflow Industri Studio Animasi Indonesia dan Global); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.C (Komunikasi Revisi: Turntable, Contact Sheet, dan Dailies); menopang 18.E (Kepatuhan Lisensi Aset, Font, HDRI, dan Kode Mesin).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memasukkan biaya margin 20–30% untuk putaran revisi dan render ulang shot gagal. Sumber: <em>Cloud Rendering Economics & Pipeline Benchmarks.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Kepatuhan Lisensi Aset, Font, HDRI, dan Kode Mesin</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lisensi CC0, Royalties Unreal Engine, Unity Pro threshold, dan syarat komersialisasi aset digital. Menghindari risiko hukum pada produksi komersial terkait hak pakai HDRI, tekstur, model, dan mesin render.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blender dan Cycles bersifat open-source GPL untuk perangkat lunaknya, sedangkan karya render akhir sepenuhnya milik pembuat.</li>
    <li>Periksa klausul lisensi HDRI/tekstur (CC0 bebas atribusi vs Non-Commercial yang dilarang untuk klien berbayar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu simpan arsip bukti lisensi/invoice setiap aset berbayar di dalam folder <code>_legal/</code> proyek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit seluruh tekstur pihak ketiga sebelum serah terima master proyek ke publisher atau bioskop.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai HDRI berlisensi CC-BY mengharuskan pencantuman kredit pembuat di layar credits akhir film. Latihan: Mengapa lisensi Non-Commercial tidak boleh dipakai untuk iklan komersial?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Kepatuhan Lisensi Aset, Font, HDRI, dan Kode Mesin (Bab 18: Workflow Industri Studio Animasi Indonesia dan Global); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.D (Strategi Efisiensi Biaya Cloud Render vs Workstation Lokal); menopang 19.A (Diagnosis Crash Out-of-Memory (VRAM & RAM) pada Render Berat).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengunduh tekstur dari pencarian gambar acak tanpa kejelasan status hak cipta. Sumber: <em>Blender GPL Licensing FAQ; Unreal Engine & Unity EULA.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Optimasi, Debugging Visual, dan Quality Control (QC)</h2></summary>

<p><strong>Catatan:</strong> Menyusun protokol sistematis untuk melacak crash VRAM, artefak shading, noise band, dan verifikasi akhir sebelum distribusi.</p>

  <details>
  <summary><h3>A. Diagnosis Crash Out-of-Memory (VRAM & RAM) pada Render Berat</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teknik pangkas memori bertahap agar adegan berhasil dirender tanpa menurunkan kualitas visual dekat kamera. Mengidentifikasi sumber pembengkakan memori (tekstur 8K, subdivision level tinggi, volume VDB padat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek latar yang jauh dari kamera sering menghabiskan ratusan MB VRAM melalui tekstur 4K/8K yang tidak pernah terlihat penuh.</li>
    <li>Adaptive Subdivision (dicing rate) menyesuaikan detail geometri secara otomatis berdasarkan jarak piksel di layar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi memori kasar tekstur RGBA16F (half-float): <code>W × H × 8 B</code>. Untuk 8K (<code>8192×8192</code>) = <code>536,9 MB</code> per peta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skrip audit tekstur untuk menurunkan seluruh peta background > <code>20 m</code> dari 8K ke 2K atau 1K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurunkan <code>10</code> peta RGBA8 8K (<code>268 MB</code> masing-masing = <code>2,68 GB</code>) ke 2K (<code>16,8 MB</code> masing-masing = <code>168 MB</code>) menghemat <code>2,51 GB</code> VRAM. Latihan: Hitung penghematan VRAM untuk <code>4</code> tekstur RGBA8 dari 4K ke 1K.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Diagnosis Crash Out-of-Memory (VRAM & RAM) pada Render Berat (Bab 19: Optimasi, Debugging Visual, dan Quality Control (QC)); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 18.E (Kepatuhan Lisensi Aset, Font, HDRI, dan Kode Mesin); menopang 19.B (Katalog Artefak Umum: Banding, Shadow Acne, Moire, dan Fireflies).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menaikkan level Subdivision Surface ke 4 pada seluruh karakter latar kecil yang hanya menempati 20 piksel. Sumber: <em>Blender Manual — Memory Optimization & Simplify.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Katalog Artefak Umum: Banding, Shadow Acne, Moire, dan Fireflies</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan apakah cacat muncul dari geometri, tekstur, lampu, anti-aliasing, atau kompresi video. Panduan cepat mengenali gejala cacat gambar render beserta penyebab teknis dan perbaikan tepatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Color banding muncul pada gradien langit halus di ruang 8-bit; solusinya adalah menambahkan dithering tipis atau ekspor 16-bit.</li>
    <li>Pola moire terjadi saat pola tekstur garis halus lebih rapat dari resolusi piksel layar tanpa filter mipmap/AA cukup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist diagnostik cepat: <code>Z-fighting</code> (jarak face 0) → <code>Banding</code> (bit depth rendah) → <code>Fireflies</code> (sampel ekstrem).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap artefak pada perbesaran 100% (1:1 piksel), bukan pada preview mengecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua bidang lantai yang bertumpuk pada <code>z = 0,000 m</code> menyebabkan garis bergerigi z-fighting; menggeser salah satu sebesar <code>2 mm</code> menghapus artefak seketika. Latihan: Pasangkan solusi tepat untuk 3 gejala (moire, banding, shadow acne).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Katalog Artefak Umum: Banding, Shadow Acne, Moire, dan Fireflies (Bab 19: Optimasi, Debugging Visual, dan Quality Control (QC)); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.A (Diagnosis Crash Out-of-Memory (VRAM & RAM) pada Render Berat); menopang 19.C (Look-Dev Turntable Terkalibrasi (Macbeth Chart & Chrome/Gray Ball)).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamarkan artefak z-fighting dengan blur di compositor; perbaiki langsung posisi geometrinya. Sumber: <em>Akenine-Möller et al. (2018), Real-Time Rendering, ed. 4.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Look-Dev Turntable Terkalibrasi (Macbeth Chart & Chrome/Gray Ball)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat studio turntable lengkap dengan bola krom, bola abu-abu 18%, dan chart warna Macbeth. Standardisasi lingkungan uji aset agar material dievaluasi secara objektif sebelum masuk ke adegan penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bola krom memverifikasi arah dan ketajaman HDRI; bola abu-abu memvalidasi kecerahan dan keseimbangan warna cahaya.</li>
    <li>ColorChecker Macbeth memastikan reproduksi warna merah, hijau, biru, dan warna kulit tetap akurat di berbagai mesin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Referensi albedo bola abu-abu standar: linier <code>0,18</code>, Roughness <code>0,5</code> (matte), Metallic <code>0,0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap aset hero baru di dalam minimal 2 HDRI kontras berbeda (outdoor siang dan interior lampu hangat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika nilai piksel rata-rata sisi terang bola abu-abu terbaca <code>0,72</code> linier (bukan ~<code>0,18</code>), maka adegan mengalami overexposure sekitar <code>log₂(0,72/0,18) = +2 stops</code>. Latihan: Hitung selisih stop jika terbaca <code>0,09</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Look-Dev Turntable Terkalibrasi (Macbeth Chart & Chrome/Gray Ball) (Bab 19: Optimasi, Debugging Visual, dan Quality Control (QC)); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.B (Katalog Artefak Umum: Banding, Shadow Acne, Moire, dan Fireflies); menopang 19.D (Checklist Quality Control (QC) Akhir Sebelum Rilis).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengunci nilai shader aset di bawah satu lampu biru gelap karena bisa terlihat rusak di adegan siang hari. Sumber: <em>VFX Look-Development Turntable Standards.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Checklist Quality Control (QC) Akhir Sebelum Rilis</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan fatal seperti frame hitam tunggal, watermark tertinggal, atau salah frame rate saat tayang. Prosedur verifikasi menyeluruh gambar/video akhir dari integritas frame hingga audio dan metadata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu frame corrupt/hitam di tengah animasi merusak seluruh pengalaman penonton dan memicu penolakan klien.</li>
    <li>Periksa rentang level aman warna (SDR legal range / clipping check) dan kelengkapan alpha channel jika diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga lapis QC: Teknis (resolusi, FPS, codec, frame drop) → Visual (flicker, clipping, kontinuitas) → Delivery (nama & warna).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putar hasil render akhir utuh dari detik pertama hingga terakhir pada monitor terkalibrasi tanpa melompat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skrip otomatis Python dapat memindai <code>1.000</code> berkas EXR untuk memastikan ukuran berkas > <code>100 KB</code> guna menangkap frame kosong/corrupt dalam hitungan detik. Latihan: Susun 5 poin QC wajib sebelum ekspor MP4 ke klien.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Checklist Quality Control (QC) Akhir Sebelum Rilis (Bab 19: Optimasi, Debugging Visual, dan Quality Control (QC)); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.C (Look-Dev Turntable Terkalibrasi (Macbeth Chart & Chrome/Gray Ball)); menopang 19.E (Arsip Proyek dan Reproduksibilitas Jangka Panjang).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengunggah file ke klien atau platform streaming tanpa memutar ulang file hasil encode final tersebut. Sumber: <em>Netflix & Studio Technical Delivery Specifications.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Arsip Proyek dan Reproduksibilitas Jangka Panjang</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun struktur paket arsip mandiri (cold storage) tanpa ketergantungan path absolut jaringan lokal. Menyimpan versi mesin render, add-on, file tekstur, OCIO config, dan cache agar scene dapat dibuka ulang bertahun-tahun nanti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan versi Blender/UE5 (mis. perubahan node Principled BSDF) dapat mengubah tampilan render proyek lama.</li>
    <li>Catat versi pasti software (mis. <code>Blender 4.2.1 LTS</code>, <code>UE 5.4.3</code>) di dalam file <code>README.txt</code> arsip.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan arsip 3-2-1: 3 salinan data, 2 media berbeda, 1 salinan offsite/cloud.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan master render EXR, file grading/project, dan video referensi H.264/ProRes final di dalam paket arsip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengompres seluruh arsip scene dan cache yang sudah dibersihkan memangkas ukuran proyek dari <code>180 GB</code> ke <code>72 GB</code> (hemat <code>60%</code>). Latihan: Sebutkan 3 item yang wajib dicatat di README arsip proyek.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Arsip Proyek dan Reproduksibilitas Jangka Panjang (Bab 19: Optimasi, Debugging Visual, dan Quality Control (QC)); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.D (Checklist Quality Control (QC) Akhir Sebelum Rilis); menopang 20.A (Peran OpenUSD sebagai Tulang Punggung Scene Description).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan hanya menyimpan file <code>.blend</code> tanpa folder tekstur atau versi mesin yang digunakan. Sumber: <em>ASWF Digital Preservation Best Practices.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Integrasi Lintas Engine: USD, MaterialX, dan Pipeline Hibrida</h2></summary>

<p><strong>Catatan:</strong> Membawa aset, pencahayaan, dan material secara konsisten antara Blender Cycles, Unity, dan Unreal Engine 5.</p>

  <details>
  <summary><h3>A. Peran OpenUSD sebagai Tulang Punggung Scene Description</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan USD untuk menukar tata letak adegan utuh antara Blender, Houdini, dan Unreal Engine. Bagaimana Universal Scene Description menyimpan geometri, animasi, kamera, dan varian dalam lapisan non-destruktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format FBX lawas sering kehilangan parameter kamera, instancing kompleks, dan struktur hierarki besar.</li>
    <li>OpenUSD mendukung kolaborasi paralel di mana animator, lighting artist, dan FX bekerja di lapisan terpisah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur USD: <code>.usd</code> (umum), <code>.usda</code> (teks ASCII dapat dibaca), <code>.usdc</code> (biner cepat), <code>.usdz</code> (arsip AR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konversi skala eksplisit (<code>metersPerUnit</code>) saat membaca USD dari Blender (<code>1,0</code>) ke UE5 (<code>0,01</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu perubahan posisi kamera pada layer <code>cam_override.usda</code> otomatis terbarui di file utama tanpa mengekspor ulang <code>15 GB</code> geometri lingkungan. Latihan: Kapan Anda memilih <code>.usda</code> dibanding <code>.usdc</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Peran OpenUSD sebagai Tulang Punggung Scene Description (Bab 20: Integrasi Lintas Engine: USD, MaterialX, dan Pipeline Hibrida); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 19.E (Arsip Proyek dan Reproduksibilitas Jangka Panjang); menopang 20.B (MaterialX dan Portabilitas Material PBR Lintas Render Engine).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpan seluruh adegan kota raksasa dalam format teks .usda jika ukuran file membengkak ratusan MB. Sumber: <em>Alliance for OpenUSD Documentation.</em>.</p>
  </details>
  <details>
  <summary><h3>B. MaterialX dan Portabilitas Material PBR Lintas Render Engine</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kapan mengandalkan MaterialX vs melakukan baking tekstur PBR standar untuk kompatibilitas. Standar terbuka untuk mendeskripsikan jaringan shader fisik agar tampil konsisten di Cycles, Arnold, dan UE5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MaterialX menyediakan bahasa definisi node standar (mis. OpenPBR/Standard Surface) independen terhadap satu vendor.</li>
    <li>Node prosedural khusus satu software (mis. Blender Musgrave/Voronoi unik) harus di-bake ke gambar bitmap sebelum pindah engine.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah portabilitas: <code>Node prosedural → Bake PBR (Base Color, Roughness, Metallic, Normal) → Hubungkan di Engine Tujuan</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan paket peta PBR 4K/2K di sebelah file aset FBX/USD sebagai jaminan tampilan lintas mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baking <code>5</code> peta PBR untuk <code>1</code> aset hero memakan waktu <code>30 s</code> namun menjamin tampilan identik 100% di Unity, UE5, dan Blender. Latihan: Sebutkan 2 node Blender yang sebaiknya di-bake sebelum ekspor ke Unity.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada MaterialX dan Portabilitas Material PBR Lintas Render Engine (Bab 20: Integrasi Lintas Engine: USD, MaterialX, dan Pipeline Hibrida); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 20.A (Peran OpenUSD sebagai Tulang Punggung Scene Description); menopang 20.C (Baking Cahaya & Normal untuk Transisi Offline ke Real-Time).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengharapkan node shader prosedural kompleks berpindah utuh otomatis lewat file FBX. Sumber: <em>ASWF MaterialX Specification; OpenPBR Standard.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Baking Cahaya & Normal untuk Transisi Offline ke Real-Time</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengeksekusi workflow bake high-to-low poly normal map, ambient occlusion, dan lightmap. Memindahkan detail geometri tinggi dan pencahayaan halus Cycles ke mesh ringan untuk Unity/UE5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal map baking menanamkan jutaan detail pahatan ZBrush ke dalam mesh game berpoligon rendah.</li>
    <li>Margin bleed piksel (<code>4–16 px</code>) pada tepi UV island mencegah munculnya garis hitam tipis (seams) akibat mipmaps.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan margin aman pada peta <code>2048 px</code>: minimal <code>8–12 px</code> di sekeliling tiap UV island.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cage mesh pembungkus yang seragam saat baking high-to-low agar sudut tajam tidak mengalami ray miss.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memangkas mesh patung dari <code>2 juta</code> segitiga ke <code>15.000</code> segitiga + Normal Map 2K menurunkan beban vertex <code>99,25%</code> sambil mempertahankan detail permukaan. Latihan: Mengapa padding margin wajib ada di UV bake?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Baking Cahaya & Normal untuk Transisi Offline ke Real-Time (Bab 20: Integrasi Lintas Engine: USD, MaterialX, dan Pipeline Hibrida); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 20.B (MaterialX dan Portabilitas Material PBR Lintas Render Engine); menopang 20.D (Workflow Hibrida: Previz di Eevee/UE5, Final di Cycles/MRQ).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mem-bake normal map tanpa mengaktifkan Smooth Shading atau Weighted Normals pada low-poly mesh. Sumber: <em>Blender Manual — Render Baking; Unity & UE5 Asset Baking Docs.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Workflow Hibrida: Previz di Eevee/UE5, Final di Cycles/MRQ</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun jembatan aset agar blocking kamera dan lampu dari real-time dapat diteruskan tanpa mengulang kerja. Menggabungkan kecepatan real-time untuk persetujuan sutradara dengan kualitas puncak untuk tayangan akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sutradara dapat meninjau 20 sudut kamera secara interaktif dalam UE5/Eevee dalam satu jam rapat.</li>
    <li>Setelah kamera dikunci (picture lock), data kamera di-ekspor sebagai FBX/USD/Alembic untuk render final path tracing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap hibrida: <code>Previz Real-Time (Camera Lock) → Ekspor USD/Cam → Look-Dev & Final Render</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan angka focal length, sensor size, dan frame rate 100% cocok antara mesin previz dan mesin final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyetujui tata letak <code>8</code> kamera di Eevee dalam <code>2 jam</code> mencegah <code>16 jam</code> render ulang Cycles akibat perubahan sudut kamera mendadak. Latihan: Sebutkan 3 data kamera wajib saat ekspor dari previz ke final.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Workflow Hibrida: Previz di Eevee/UE5, Final di Cycles/MRQ (Bab 20: Integrasi Lintas Engine: USD, MaterialX, dan Pipeline Hibrida); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 20.C (Baking Cahaya & Normal untuk Transisi Offline ke Real-Time); menopang 20.E (Tren Masa Depan: Neural Rendering, 3D Gaussian Splatting, dan AI Denoising).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengubah aspect ratio atau sensor size kamera di mesin final tanpa menyelaraskannya dengan edit previz. Sumber: <em>Epic Games Virtual Production & Previz Docs.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Tren Masa Depan: Neural Rendering, 3D Gaussian Splatting, dan AI Denoising</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi pemanfaatan praktis Gaussian Splatting untuk latar belakang foto-nyata dan AI upscaling/denoising. Meninjau perkembangan mutakhir integrasi pembelajaran mesin dalam pipeline rendering produksi modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>3D Gaussian Splatting merekonstruksi lingkungan dunia nyata dari foto/video menjadi adegan 3D real-time ultra-cepat.</li>
    <li>AI neural denoising dan path guiding terus menurunkan kebutuhan sampel path tracing hingga beberapa kali lipat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan peran: gunakan rekonstruksi AI untuk referensi/latar jauh, dan aset PBR konvensional untuk hero yang butuh relighting dinamis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau perkembangan standar lisensi dan hak cipta saat mengintegrasikan alat generatif dalam produksi komersial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekonstruksi halaman gedung bersejarah via Gaussian Splatting hanya butuh waktu tangkap foto <code>30 menit</code> dibanding <code>2 minggu</code> pemodelan manual untuk latar shot tertentu. Latihan: Sebutkan 1 kelebihan dan 1 keterbatasan Gaussian Splatting dibanding mesh PBR.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Tren Masa Depan: Neural Rendering, 3D Gaussian Splatting, dan AI Denoising (Bab 20: Integrasi Lintas Engine: USD, MaterialX, dan Pipeline Hibrida); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 20.D (Workflow Hibrida: Previz di Eevee/UE5, Final di Cycles/MRQ); menopang 21.A (Perancangan Adegan, Moodboard, dan Target Visual Ganda).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengandalkan aset neural statis untuk objek utama yang memerlukan perubahan cahaya ekstrem atau deformasi animasi. Sumber: <em>Kerbl et al. (2023), 3D Gaussian Splatting for Real-Time Radiance Field Rendering.</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Proyek Akhir Terpadu: Pipeline Produksi dari Cycles ke Unreal Engine</h2></summary>

<p><strong>Catatan:</strong> Merangkum seluruh kompetensi Buku 11 melalui studi kasus praktis merender satu adegan sinematik ganda (offline + real-time).</p>

  <details>
  <summary><h3>A. Perancangan Adegan, Moodboard, dan Target Visual Ganda</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun brief produksi lengkap (resolusi, FPS, view transform, anggaran waktu frame) sebelum menyentuh lampu. Menentukan konsep artistik, palet warna, referensi fotografi, serta spesifikasi teknis output film & real-time.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu adegan interior-eksterior (mis. kafe senja atau lobi arsitektur) menguji hampir seluruh prinsip Buku 11 secara bersamaan.</li>
    <li>Moodboard fotografi nyata memberi patokan objektif untuk rasio kontras, suhu warna Kelvin, dan kualitas pantulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi target: <code>Cycles 1080p/24 FPS</code> (EXR 16-bit AgX) & <code>UE5 Lumen 1080p/60 FPS</code> (atau MRQ 4K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu halaman brief berisi batas waktu render maksimal per frame dan target warna utama sebelum bekerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menetapkan rasio kontras interior <code>4:1</code> dengan Key jendela <code>6.500 K</code> dan lampu gantung <code>2.800 K</code> mengunci arah artistik di kedua mesin sejak awal. Latihan: Tentukan 3 metrik keberhasilan proyek akhir Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Perancangan Adegan, Moodboard, dan Target Visual Ganda (Bab 21: Proyek Akhir Terpadu: Pipeline Produksi dari Cycles ke Unreal Engine); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 20.E (Tren Masa Depan: Neural Rendering, 3D Gaussian Splatting, dan AI Denoising); menopang 21.B (Tahap Produksi 1: Look-Dev & Master Render di Blender Cycles).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mulai menempatkan puluhan lampu dan efek sebelum konsep cerita dan moodboard disetujui. Sumber: <em>Birn (2013), Digital Lighting & Rendering, ed. 3.</em>.</p>
  </details>
  <details>
  <summary><h3>B. Tahap Produksi 1: Look-Dev & Master Render di Blender Cycles</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan satu shot final Cycles yang bersih, akurat secara fisik, dan siap di-grade di Compositor. Menyiapkan aset PBR terkalibrasi, Light Portals, HDRI, Light Groups, dan output OpenEXR multi-layer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi material hero pada turntable Macbeth sebelum dipindahkan ke adegan kafe/lobi.</li>
    <li>Gunakan Adaptive Sampling + OIDN dan ekspor Cryptomatte + Light Groups untuk fleksibilitas pasca-produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target awal uji Cycles: <code>256 spp</code>, noise threshold <code>0,015</code>, View Transform <code>AgX Medium High Contrast</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Render uji 1 frame resolusi penuh terlebih dahulu dan ukur waktu GPU serta puncak pemakaian VRAM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adegan final berisi <code>4</code> Light Groups (<code>Sun, Sky, Interior_Warm, Neon</code>) memungkinkan revisi keseimbangan siang-malam dalam <code>5 menit</code> di compositor. Latihan: Sebutkan 3 AOV wajib yang harus dimasukkan ke master EXR.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Tahap Produksi 1: Look-Dev & Master Render di Blender Cycles (Bab 21: Proyek Akhir Terpadu: Pipeline Produksi dari Cycles ke Unreal Engine); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 21.A (Perancangan Adegan, Moodboard, dan Target Visual Ganda); menopang 21.C (Tahap Produksi 2: Rekonstruksi dan Optimasi di Unreal Engine 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan melakukan grading destruktif di viewport tanpa menyimpan render mentah EXR linier. Sumber: <em>Blender Manual — Cycles & Compositor Workflow.</em>.</p>
  </details>
  <details>
  <summary><h3>C. Tahap Produksi 2: Rekonstruksi dan Optimasi di Unreal Engine 5</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyamakan komposisi, skala unit, normal map DirectX, dan mood pencahayaan agar paritas dengan Cycles terjaga. Memindahkan aset, kamera, dan atmosfer ke UE5 dengan Nanite, Lumen, VSM, serta profil warna ACES/AgX serupa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi seluruh aset statis padat ke Nanite, periksa flipped green channel pada normal map, dan aktifkan Lumen.</li>
    <li>Gunakan kamera Cine Camera dengan sensor dan panjang fokal identik seperti kamera Blender.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi paritas: bandingkan berdampingan frame hero Cycles vs UE5 Lumen dalam tampilan color dan grayscale.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau <code>stat gpu</code> dan debug mode VSM Cached Page agar performa tetap stabil di atas <code>30–60 FPS</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyesuaian Exposure EV100 sebesar <code>+0,3</code> dan intensitas matahari selaras membuat mean luminance UE5 berada dalam <code>5%</code> terhadap referensi Cycles. Latihan: Sebutkan 2 penyesuaian material yang paling sering diperlukan saat impor dari Blender ke UE5.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Tahap Produksi 2: Rekonstruksi dan Optimasi di Unreal Engine 5 (Bab 21: Proyek Akhir Terpadu: Pipeline Produksi dari Cycles ke Unreal Engine); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 21.B (Tahap Produksi 1: Look-Dev & Master Render di Blender Cycles); menopang 21.D (Compositing, Color Grading, dan Perakitan Deliverables).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa apakah dinding interior cukup tebal (> 10 cm) agar Lumen bebas kebocoran cahaya. Sumber: <em>Epic Games Documentation — Lumen, Nanite & Cine Camera.</em>.</p>
  </details>
  <details>
  <summary><h3>D. Compositing, Color Grading, dan Perakitan Deliverables</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan post-processing non-destruktif dan menjalankan QC akhir pada seluruh berkas tayang. Menggabungkan lapisan AOV, koreksi warna halus, grain film tipis, dan mengekspor master serta versi web.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan lens vignette sangat tipis dan glare subtil di highlight jendela untuk mengikat elemen CG menjadi kesatuan film.</li>
    <li>Ekspor minimal 2 format: master arsip (EXR/ProRes 422 HQ) dan versi distribusi (H.264/H.265 MP4 Rec.709).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bitrate aman web 1080p24 H.264: <code>15–25 Mbps</code> agar gradasi dinding gelap tidak memunculkan banding kotak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup proyek dengan membandingkan video hasil encode final di pemutar terpisah guna memastikan warna tidak bergeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Video berdurasi <code>15 s</code> pada bitrate <code>20 Mbps</code> menghasilkan ukuran file ≈ <code>(20 × 15) / 8 = 37,5 MB</code>. Latihan: Hitung ukuran file video <code>60 s</code> pada bitrate <code>16 Mbps</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Compositing, Color Grading, dan Perakitan Deliverables (Bab 21: Proyek Akhir Terpadu: Pipeline Produksi dari Cycles ke Unreal Engine); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 21.C (Tahap Produksi 2: Rekonstruksi dan Optimasi di Unreal Engine 5); menopang 21.E (Evaluasi Akhir, Breakdown Portofolio, dan Arah Pengembangan).</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengandalkan satu format MP4 terkompresi sebagai satu-satunya arsip proyek akhir. Sumber: <em>Academy ACES & OpenEXR Technical Specifications.</em>.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akhir, Breakdown Portofolio, dan Arah Pengembangan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merefleksikan metrik waktu render, penggunaan memori, dan pelajaran kunci selama membangun pipeline ganda. Menyusun dokumentasi teknis dan video breakdown untuk dipamerkan di portofolio profesional atau klien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Breakdown efektif memperlihatkan tahapan Clay → Lighting Only → AOV Passes → Cycles Final vs UE5 Real-Time.</li>
    <li>Catat angka performa nyata (waktu render per frame, jumlah segitiga, VRAM, FPS) sebagai bukti kompetensi teknis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur portofolio: Ringkasan Masalah → Solusi Teknis → Angka Benchmark → Hasil Akhir (Video + Still).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan proyek akhir dalam struktur arsip 3-2-1 agar dapat diperbarui ketika fitur mesin render terbaru dirilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyajikan perbandingan <code>Cycles 32 s/frame</code> vs <code>UE5 Lumen 22 ms/frame</code> (rasio <code>~1.454×</code> lebih cepat) disertai side-by-side frame langsung membuktikan nilai jual artist di mata studio. Latihan: Tulis 3 kalimat ringkasan teknis untuk deskripsi proyek akhir di portofolio Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada Evaluasi Akhir, Breakdown Portofolio, dan Arah Pengembangan (Bab 21: Proyek Akhir Terpadu: Pipeline Produksi dari Cycles ke Unreal Engine); bukan kode shader (Buku 01–06) atau rigging/simulasi/mocap (Buku 07–10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 21.D (Compositing, Color Grading, dan Perakitan Deliverables); menopang Penutup Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memublikasikan hasil render portofolio tanpa kredit lisensi untuk aset atau HDRI pihak ketiga yang dipakai. Sumber: <em>Pharr, Jakob & Humphreys (2023); Akenine-Möller et al. (2018).</em>.</p>
  </details>
</details>
