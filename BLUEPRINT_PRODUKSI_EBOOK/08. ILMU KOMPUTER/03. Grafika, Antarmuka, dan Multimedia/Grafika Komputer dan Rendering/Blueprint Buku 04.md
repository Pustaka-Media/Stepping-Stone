<h1>Texture Mapping: UV dan Filtering</h1>

<p><strong>Identitas Buku:</strong> Bidang 08 — Ilmu Komputer | Cabang: Grafika, Antarmuka, dan Multimedia | Rumpun: Grafika Komputer dan Rendering | Buku 04.</p>
<p><strong>Ringkasan Cakupan:</strong> Buku ini membahas pemetaan tekstur dari ruang koordinat UV, interpolasi perspektif-koreksi, mode pembungkusan, filtering (point, bilinear, trilinear, anisotropic, SAT, EWA), kompresi blok GPU (BCn/ASTC/KTX2), parameterisasi UV &amp; UDIM, modifikasi permukaan (bump/normal/POM/displacement), proyeksi triplanar, atlas/array/bindless, tekstur prosedural, tekstur data &amp; LUT, render-to-texture, decals/VAT, hingga optimasi cache dan audit produksi. Terpisah tegas dari Buku 01–03 (2D, 3D Pipeline, Lighting/PBR), Buku 05 (Ray Tracing), dan Buku 06 (Shader GLSL/HLSL).</p>
<p><strong>Level &amp; Prasyarat Pembaca:</strong> Mahasiswa ilmu komputer tingkat menengah dan technical artist/pengembang grafika real-time yang memahami aljabar vektor 3D, rasterisasi dasar (Buku 02), dan prinsip pencahayaan PBR (Buku 03).</p>

<h2>Daftar Bab Buku 04</h2>
<ol>
  <li>Bab 1: Konsep Dasar Pemetaan Tekstur dan Ruang Koordinat</li>
  <li>Bab 2: Interpolasi Koordinat Tekstur dan Koreksi Perspektif</li>
  <li>Bab 3: Mode Pembungkusan (Wrapping) dan Border Tekstur</li>
  <li>Bab 4: Dasar Aliasing dan Rekonstruksi Tekstur (Magnification)</li>
  <li>Bab 5: Minification, Mipmapping, dan Trilinear Filtering</li>
  <li>Bab 6: Anisotropic Filtering dan Jejak Piksel Elips</li>
  <li>Bab 7: Format Penyimpanan, Kompresi Tekstur GPU, dan Streaming</li>
  <li>Bab 8: Parameterisasi UV dan Pembentangan Mesh (Unwrapping)</li>
  <li>Bab 9: Kualitas, Pengujian, dan Pemecahan Masalah UV</li>
  <li>Bab 10: Bump, Normal, Parallax, dan Displacement Mapping</li>
  <li>Bab 11: Proyeksi Triplanar dan Pemetaan Tanpa UV</li>
  <li>Bab 12: Texture Atlas, Texture Array, dan Bindless Textures</li>
  <li>Bab 13: Tekstur Prosedural dan Fungsi Noise Koheren</li>
  <li>Bab 14: Tekstur Ruang Warna, Presisi, dan Look-Up Tables (LUT)</li>
  <li>Bab 15: Render-to-Texture (RTT) dan Pemanfaatan Framebuffer</li>
  <li>Bab 16: Decals, Sprite Sheets, dan Teknik Pemetaan Khusus</li>
  <li>Bab 17: Optimasi Performa, Memori, dan Cache Tekstur GPU</li>
  <li>Bab 18: Pengujian, Kalibrasi, dan Alur Kerja Produksi Tekstur</li>
</ol>

<details>
<summary><h2>Bab 1: Konsep Dasar Pemetaan Tekstur dan Ruang Koordinat</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan dasar konseptual pemetaan tekstur sebagai fungsi pembungkus atribut permukaan dari ruang tekstur 2D ke ruang objek dan ruang layar.</p>
  <details>
  <summary><h3>A. Pemetaan Tekstur sebagai Fungsi Atribut Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada pemetaan tekstur sebagai fungsi atribut permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran tekstur untuk menambah kerumitan visual tanpa menambah jumlah segitiga geometri.</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan pemetaan tekstur, texel, dan perbedaan antara piksel layar dan texel sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain tekstur $(u,v) \in [0,1]^2$; array texel $T[i,j]$; peta warna, roughness, metallic, normal, dan opasitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan rantai: $(u,v) \rightarrow (x_o,y_o,z_o) \rightarrow (x_s,y_s)$ dengan koordinat texel kontinu $i = uW - 0,5$, $j = vH - 0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekstur $1024 \times 1024$ piksel, titik $(u,v)=(0,25, 0,5)$ merujuk ke $(i,j)=(255,5, 511,5)$. Latihan: hitung $(i,j)$ untuk tekstur $512 \times 256$ pada $(u,v)=(0,75, 0,25)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pencahayaan PBR Cook-Torrance atau BRDF yang sudah dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi interpolasi perspektif-koreksi pada Bab 2 dan filtering Bab 5. Rujukan: Heckbert (1986).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran piksel layar dengan texel sumber sehingga mengabaikan laju pembesaran dan pengecilan.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Asal Koordinat UV Antar-API Grafis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada konvensi asal koordinat uv antar-api grafis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah gambar terbalik secara vertikal ketika memindahkan aset dari perangkat lunak 3D ke OpenGL, DirectX, atau Vulkan.</p>
  <h4>Poin bahasan</h4><p>Membandingkan letak titik asal $(0,0)$ antara kiri-bawah (OpenGL) dan kiri-atas (DirectX/Vulkan/stb_image).</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu $u$ (kanan), sumbu $v$ (atas atau bawah); operasi `flip_v = 1.0 - v`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi koordinat antar-konvensi: $v_{\text{DX}} = 1 - v_{\text{GL}}$; pada memori berkas PNG/JPG, baris indeks 0 lazim berada di paling atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekstur karakter dengan label teks di atas kepala akan tampil terbalik jika berkas PNG dibaca langsung ke OpenGL tanpa `flip`. Latihan: tentukan nilai $v$ untuk sudut kanan-bawah pada OpenGL dan DirectX.</p>
  <h4>Batas Cakupan</h4><p>Detail pipeline transformasi matriks proyeksi API grafis tetap berada pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konsistensi pemuatan tekstur sebelum masuk ke mode pembungkusan Bab 3. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembalikan vertikal dua kali (sekali di pemuat gambar, sekali di shader) sehingga tekstur justru kembali terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Planar, Silindris, dan Sferis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada proyeksi planar, silindris, dan sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali teknik parameterisasi parametrik cepat untuk objek dasar dan prototipe geometri.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus koordinat UV untuk bidang datar, tabung, dan bola beserta titik singularitas kutubnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat lokal $(x,y,z)$; radius $r$; sudut azimut $\theta = \mathrm{atan2}(z, x)$; sudut polar $\phi = \arccos(y/r)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Silindris: $u = \frac{\theta}{2\pi} + 0,5$, $v = \frac{y - y_{\min}}{y_{\max} - y_{\min}}$. Sferis: $u = \frac{\theta}{2\pi} + 0,5$, $v = 1 - \frac{\phi}{\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder tinggi $2\text{ m}$ ($y \in [0,2]$) dengan titik $(1, 1, 0)$ memetakan $\theta = 0 \Rightarrow (u,v)=(0,5, 0,5)$. Latihan: hitung $(u,v)$ pada titik $(0, 0, 1)$ di bola satuan.</p>
  <h4>Batas Cakupan</h4><p>Parameterisasi parametrik tidak bebas peregangan pada mesh organik rumit; dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan proyeksi Triplanar di Bab 11. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan loncatan nilai $u$ dari $+0,5$ ke $-0,5$ di sambungan belakang silinder sehingga seluruh tekstur terlipat satu segitiga.</p>
  </details>
  <details>
  <summary><h3>D. Tekstur 1D, 2D, 3D (Volume), dan Cubemap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada tekstur 1d, 2d, 3d (volume), dan cubemap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dimensi tekstur paling tepat berdasarkan struktur data yang disampel.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kebutuhan memori, koordinat akses, dan kegunaan praktis tekstur 1D, 2D, 3D, serta cubemap 6 sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur 1D (`u`), 2D (`u,v`), 3D (`u,v,w`), dan cubemap (vektor arah `x,y,z`); kebutuhan byte per texel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Memori 2D: $W \cdot H \cdot B$; memori 3D: $W \cdot H \cdot D \cdot B$; cubemap: $6 \cdot S^2 \cdot B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekstur 3D `RGBA8` berukuran $256^3$ memakan $67.108.864\text{ B}$ ($64\text{ MiB}$) sebelum mipmap—jauh lebih besar dari tekstur 2D $256^2$ ($256\text{ KiB}$). Latihan: hitung memori cubemap $512 \times 512$ berformat `RGBA16F` (8 byte/texel).</p>
  <h4>Batas Cakupan</h4><p>Penerapan konvolusi IBL cubemap sudah dibahas tuntas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tata letak *Texture Array* dan *Atlas* pada Bab 12. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekstur 3D beresolusi tinggi untuk objek yang cukup direpresentasikan memakai proyeksi 2D atau Triplanar.</p>
  </details>
  <details>
  <summary><h3>E. Rasio Aspek dan Kepadatan Texel Dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada rasio aspek dan kepadatan texel dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga proporsi tekstur agar tidak memipih atau memanjang tidak wajar pada model arsitektur dan properti.</p>
  <h4>Poin bahasan</h4><p>Menghitung *texel density* (px/m) dan mendeteksi distorsi aspek pada permukaan persegi panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang tepi dunia $L_x, L_y$ [m]; ukuran UV $\Delta u, \Delta v$; resolusi tekstur $W, H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kepadatan texel: $d_u = \frac{W\,\Delta u}{L_x}$ [px/m], $d_v = \frac{H\,\Delta v}{L_y}$ [px/m]; rasio distorsi aspek $= d_u / d_v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dinding $4\text{ m} \times 2\text{ m}$ diberi tekstur kotak $1024 \times 1024$ dengan UV $[0,1]^2$ menghasilkan $d_u = 256\text{ px/m}$ dan $d_v = 512\text{ px/m}$ (rasio distorsi $2:1$). Latihan: tentukan rentang $u$ agar bata dinding tidak tampak melar.</p>
  <h4>Batas Cakupan</h4><p>Standar *Texel Density* khusus untuk *lightmap baking* sudah diulas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kualitas pemetaan UV di Bab 8 dan Bab 9. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjaga pemetaan UV pas memenuhi kotak $[0,1]^2$ untuk objek memanjang sehingga tekstur menjadi gepeng.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Interpolasi Koordinat Tekstur dan Koreksi Perspektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara aljabar mengapa interpolasi linear koordinat UV di ruang layar melengkungkan garis tekstur serta cara memperbaikinya menggunakan pembagian perspektif.</p>
  <details>
  <summary><h3>A. Artefak Distorsi Interpolasi Affine di Ruang Layar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada artefak distorsi interpolasi affine di ruang layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala tekstur yang bergeser diagonal (*swimming/warping*) pada quad miring.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan penyebab matematis mengapa interpolasi linier koordinat layar $(u,v)$ tidak invarian terhadap proyeksi perspektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat barysentrik layar $(\alpha_s, \beta_s, \gamma_s)$; titik sudut $V_0, V_1, V_2$; kedalaman kamera $z_0, z_1, z_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interpolasi affine salah: $u_{\text{affine}} = \alpha_s u_0 + \beta_s u_1 + \gamma_s u_2$ (mengabaikan bobot kedalaman $1/z$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lantai miring yang menjauh dari kamera, titik tengah layar tidak berada di titik tengah jarak dunia ($z$); sehingga garis papan catur bengkok tajam di diagonal segitiga. Latihan: gambarkan posisi titik tengah perspektif untuk $z_0=1$ dan $z_1=5$.</p>
  <h4>Batas Cakupan</h4><p>Turunan dasar koordinat barysentrik rasterisasi berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Memotivasi koreksi hiperbolik pada Subbab 2.B. Rujukan: Heckbert (1986).</p>
  <h4>Kesalahan umum</h4><p>Mengatasi tekstur lantai melengkung dengan menaikkan resolusi tekstur alih-alih mengaktifkan interpolasi koreksi perspektif.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi Perspektif-Koreksi (Hyperbolic Interpolation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada interpolasi perspektif-koreksi (hyperbolic interpolation).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan interpolasi linear pada $u/z, v/z, 1/z$ di ruang layar lalu memulihkan $(u,v)$ melalui pembagian.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus interpolasi hiperbolik yang digunakan perangkat keras GPU modern.</p>
  <h4>Definisi &amp; notasi</h4><p>Atribut dibagi kedalaman klip $w_c$: $(u/w_c, v/w_c, 1/w_c)$; bobot barysentrik layar $\lambda_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u = \frac{\sum \lambda_i (u_i / w_i)}{\sum \lambda_i (1 / w_i)}$, $v = \frac{\sum \lambda_i (v_i / w_i)}{\sum \lambda_i (1 / w_i)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Segmen garis dengan ujung $(u_0=0, w_0=1)$ dan $(u_1=1, w_1=4)$ pada titik tengah layar ($\lambda_0=\lambda_1=0,5$) menghasilkan $u = (0 + 0,125) / (0,5 + 0,125) = 0,20$ (bukan $0,50$). Latihan: hitung $u$ jika $w_0=2$ dan $w_1=10$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail transformasi *clip-space* ke NDC telah dicakup pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai input turunan layar $\partial u/\partial x$ pada Bab 5. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `noperspective` pada koordinat UV di shader untuk permukaan 3D berperspektif.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Homografi Planar untuk Pemetaan Tekstur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada proyeksi homografi planar untuk pemetaan tekstur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pemetaan segi empat datar di ruang 3D ke layar melalui matriks homografi $3 \times 3$.</p>
  <h4>Poin bahasan</h4><p>Menyusun relasi antara matriks proyeksi bidireksional $[uq, vq, q]$ dan inversnya pada *projective texturing*.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks homografi $\mathbf{H} \in \mathbb{R}^{3 \times 3}$; koordinat homogen layar $[x, y, 1]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{u}_h = \mathbf{H} [x, y, 1]^T$; koordinat akhir $u = u_h / q$, $v = v_h / q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyektor slide virtual atau stiker *decal* planar, hitung $\mathbf{P}_{\text{proj}} \mathbf{V}_{\text{proj}} \mathbf{p}_w$ lalu bagi komponen $xy$ dengan $w$ untuk memperoleh UV proyeksi. Latihan: cek tanda $w \le 0$ agar proyeksi tidak terbalik di belakang proyektor.</p>
  <h4>Batas Cakupan</h4><p>Teknik *decal* berlapis untuk adegan kompleks dibahas singkat pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2.B ke aplikasi proyeksi tekstur. Rujukan: Heckbert (1986).</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan kliping atau masking koordinat proyeksi di luar rentang $[0,1]^2$ sehingga gambar slide berulang ke seluruh dinding.</p>
  </details>
  <details>
  <summary><h3>D. Turunan Layar ($dFdx$, $dFdy$) dan Quad $2 \times 2$ GPU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada turunan layar ($dfdx$, $dfdy$) dan quad $2 \times 2$ gpu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana GPU menaksir laju perubahan koordinat UV per piksel untuk memilih tingkat mipmap secara otomatis.</p>
  <h4>Poin bahasan</h4><p>Menghitung vektor gradien $\mathbf{g}_x = (\partial u/\partial x, \partial v/\partial x)$ dan $\mathbf{g}_y = (\partial u/\partial y, \partial v/\partial y)$ dalam kelompok $2 \times 2$ fragmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien layar $dFdx(uv)$, $dFdy(uv)$; matriks Jacobian $2 \times 2$ $\mathbf{J}$; piksel *helper* di tepi segitiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{J} = \begin{bmatrix} \partial u/\partial x &amp; \partial u/\partial y \\ \partial v/\partial x &amp; \partial v/\partial y \end{bmatrix}$; ukuran jejak layar $\rho = \max(\|\mathbf{g}_x\|, \|\mathbf{g}_y\|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu piksel layar bergerak sejauh $4$ texel pada sumbu $u$ dan $1$ texel pada sumbu $v$, maka $\|\mathbf{g}_x\| = \sqrt{17} \approx 4,12$ texel/piksel. Latihan: hitung tingkat mip $\lambda = \log_2(\rho)$ untuk nilai tersebut.</p>
  <h4>Batas Cakupan</h4><p>Sintaksis instruksi shader `dFdx`/`ddx` dan arsitektur warp GPU dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung pemilihan tingkat LOD mipmap di Bab 5 dan filter anisotropik di Bab 6. Rujukan: Williams (1983).</p>
  <h4>Kesalahan umum</h4><p>Memanggil fungsi sampling tekstur otomatis di dalam percabangan `if` yang divergen antar piksel dalam satu quad $2 \times 2$.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Diskontinuitas UV dan Sambungan (Seam)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada penanganan diskontinuitas uv dan sambungan (seam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah munculnya garis batas mipmap terlalu buram di sepanjang sambungan UV silinder atau bola.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi lonjakan nilai gradien `dFdx/dFdy` ketika koordinat $u$ melompat dari $0,99$ kembali ke $0,01$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lompatan sambungan $\Delta u \approx 1,0$; `textureGrad` / `SampleGrad`; duplikasi simpul (*vertex split*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sambungan yang tidak dipisah simpulnya, $\partial u/\partial x \approx 0,98 \Rightarrow$ GPU mengira tekstur sangat jauh lalu memilih mip paling buram.</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi baku industri adalah memisahkan simpul (*duplicate vertex*) di sepanjang *seam* dengan posisi 3D sama namun koordinat $u$ berbeda ($u=1,0$ di satu sisi, $u=0,0$ di sisi lain). Latihan: hitung pertambahan jumlah simpul pada kisi silinder 32 segmen.</p>
  <h4>Batas Cakupan</h4><p>Strategi pemotongan *seam* organik lanjutan ada di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri vertex (Buku 02) dengan kualitas filtering (Bab 5). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hanya satu nilai `u` per simpul pada bola tertutup sehingga terbentuk garis jahitan kabur membujur dari kutub ke kutub.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Mode Pembungkusan (Wrapping) dan Border Tekstur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perilaku sampling saat koordinat $(u,v)$ melampaui rentang satuan $[0,1]^2$ beserta pencegahan artefak kebocoran tepi.</p>
  <details>
  <summary><h3>A. Repeat, Mirrored Repeat, Clamp to Edge, dan Clamp to Border</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada repeat, mirrored repeat, clamp to edge, dan clamp to border.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontrol pengulangan dan penguncian koordinat tekstur di luar domain dasar.</p>
  <h4>Poin bahasan</h4><p>Menerapkan rumus pemetaan koordinat untuk keempat mode *addressing* GPU standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain asli $[0,1]$; nilai terbungkus $u'$; `fract(u)`; `clamp(u, 0, 1)`; `borderColor`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Repeat: $u' = u - \lfloor u \rfloor$. Mirrored: jika $\lfloor u \rfloor$ genap gunakan $u - \lfloor u \rfloor$, jika ganjil gunakan $1 - (u - \lfloor u \rfloor)$. Clamp: $u' = \min(1, \max(0, u))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u = 1,3$: Repeat memberi $0,3$; Mirrored Repeat memberi $0,7$; Clamp to Edge memberi $1,0$. Latihan: hitung hasil keempat mode untuk $u = -0,2$.</p>
  <h4>Batas Cakupan</h4><p>Implementasi state sampler pada API grafis tertentu dicakup pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Mencegah garis tepi aneh pada *skybox* dan tekstur UI. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `Repeat` untuk tekstur kartu/UI atau LUT BRDF sehingga pinggir kiri bocor menyambung ke pinggir kanan.</p>
  </details>
  <details>
  <summary><h3>B. Seamless Tiling dan Pengurangan Repetisi Visual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada seamless tiling dan pengurangan repetisi visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat permukaan luas (rumput, beton, dinding bata) dapat diulang ratusan kali tanpa pola kisi mencolok.</p>
  <h4>Poin bahasan</h4><p>Mengenali teknik *offset-wrap*, *Wang tiles*, serta *stochastic texture bombing* untuk memecah pengulangan periodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran ubin $T$; rotasi acak/hash per sel; pencampuran *height-blending* antar lapisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran uji sambungan: `T_shift(x, y) = T((x + W/2) mod W, (y + H/2) mod H)`.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggeser tekstur sebesar setengah lebar dan setengah tinggi langsung menempatkan tepi lama di tengah layar agar garis potong terlihat jelas dan dapat dihaluskan. Latihan: sebutkan mengapa *stochastic bombing* menuntut dua kali lipat pembacaan tekstur dibanding ubin biasa.</p>
  <h4>Batas Cakupan</h4><p>Sintesis noise prosedural murni sebagai pengganti ubin dibahas terpisah pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 3.A untuk kebutuhan lingkungan terbuka. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengulang tekstur berukuran kecil dengan noda gelap mencolok di satu sudut sehingga menghasilkan pola catur buatan pada lapangan luas.</p>
  </details>
  <details>
  <summary><h3>C. Artefak Texture Bleeding pada Batas UV dan Atlas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada artefak texture bleeding pada batas uv dan atlas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi warna latar belakang atau tetangga pulau UV yang merembes masuk saat GPU melakukan *bilinear* atau *mipmapping*.</p>
  <h4>Poin bahasan</h4><p>Menghitung ukuran minimum margin (*gutter/padding*) antar pulau tekstur berdasarkan tingkat mip maksimum yang digunakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Padding $p$ piksel; tingkat mip $m$; lebar jejak filter $2^m$ texel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak aman minimum antar pulau tekstur: $p \ge 2^{m_{\max}}$ piksel agar di level mip ke-$m_{\max}$ kedua pulau tetap dipisahkan oleh minimal 1 texel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah atlas memakai rantai mip hingga level $m = 3$, maka margin minimal antar-ubin harus $2^3 = 8$ piksel (masing-masing sisi diperluas $4$ piksel lewat *edge dilation*). Latihan: hitung margin minimum bila mipmap sampai level 4.</p>
  <h4>Batas Cakupan</h4><p>Trik *dilation* khusus lightmap UV2 sudah disinggung singkat pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib penyusunan Texture Atlas pada Bab 12. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ruang kosong di luar pulau UV dengan warna hitam pekat lalu bingung mengapa batas objek menampilkan garis hitam tipis di kejauhan.</p>
  </details>
  <details>
  <summary><h3>D. Half-Texel Correction dan Sampling Titik Akurat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada half-texel correction dan sampling titik akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan sampel texel tepat di pusat elemen gambar agar tidak bergeser setengah piksel.</p>
  <h4>Poin bahasan</h4><p>Menghitung offset koordinat pusat texel $(i + 0,5)/W$ untuk *sprite sheet*, font atlas, dan pass *post-processing*.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks diskrit $i \in [0, W-1]$; batas tepi kiri pulau $u_{\min} = i/W$; pusat texel pertama $u_0 = 0,5/W$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembatasan aman di dalam kotak sprite $[x_0, x_1]$: $u_{\text{safe}} = \mathrm{clamp}(u, (x_0 + 0,5)/W, (x_1 - 0,5)/W)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekstur atlas $1024 \times 1024$, batas tepi kiri sprite yang dimulai di piksel $x_0 = 64$ memiliki pusat texel pertama pada $u = 64,5/1024 \approx 0,06299$. Latihan: hitung rentang $u_{\text{safe}}$ untuk sprite selebar 32 piksel di posisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan `texelFetch` bilangan bulat untuk melewati *filtering* dirujuk ke Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencegahan *bleeding* Subbab 3.C. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membatasi koordinat sprite tepat di tepi luar `x0 / W` sehingga interpolasi bilinear tetap mengambil 50% warna sprite tetangga.</p>
  </details>
  <details>
  <summary><h3>E. Mode Wrapping pada Tekstur Cubemap Seamless</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada mode wrapping pada tekstur cubemap seamless.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan garis sambungan yang terlihat di sepanjang 12 rusuk kubus ketika memfilter cubemap.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan fitur perangkat keras `TEXTURE_CUBE_MAP_SEAMLESS` untuk menyambung texel melintasi muka kubus yang bersebelahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Enam muka $(\pm X, \pm Y, \pm Z)$; rusuk pertemuan muka; interpolasi bilinear lintas-muka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat posisi filter melampaui $u > 1$ di tepi muka $+Z$, GPU otomatis memetakan pembacaan tetangga ke tepi muka $+X$ yang bersesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peta refleksi logam kasar (mip tinggi cubemap), tanpa mode *seamless* terlihat siluet batas kotak gelap tegas di langit. Latihan: sebutkan mengapa *normal/specular cubemap* selalu wajib mengaktifkan *seamless filtering*.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan peta IBL HDR dan konvolusi GGX sudah dibahas penuh di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan mode addressing dan membuka teori *filtering* di Bab 4. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melakukan *blur* 2D terpisah pada masing-masing 6 sisi cubemap tanpa melibatkan texel tetangga antar muka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dasar Aliasing dan Rekonstruksi Tekstur (Magnification)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyebab munculnya tampilan kotak-kotak (*pixelation*) dan *blur* saat satu texel mencakup lebih dari satu piksel layar (*magnification*).</p>
  <details>
  <summary><h3>A. Teorema Sampling Nyquist-Shannon dalam Konteks Tekstur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada teorema sampling nyquist-shannon dalam konteks tekstur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas frekuensi spasial maksimum yang dapat direpresentasikan kisi texel maupun kisi piksel layar.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan terjadinya *aliasing* (pola moire dan bergerigi) ketika frekuensi tekstur melampaui frekuensi Nyquist layar.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sampling $f_s$; frekuensi Nyquist $f_N = f_s / 2$; *pre-filtering* vs *reconstruction filter*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bebas aliasing: $f_{\max} \le f_s / 2$. Pada layar, $f_s = 1\text{ sampel/piksel}$ sehingga pola berulang lebih sempit dari $2$ piksel akan terlipat (*fold*) menjadi pita palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan catur berfrekuensi tinggi yang tampak di lantai kejauhan dengan kepadatan $0,8$ kotak/piksel membentuk gelombang besar palsu (*moire*) saat kamera bergerak pelan. Latihan: hitung rasio texel/piksel tempat aliasing mulai muncul.</p>
  <h4>Batas Cakupan</h4><p>Teori pemrosesan sinyal 2D kontinu penuh hanya dibahas sebatas kebutuhan *texture filtering*.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kebutuhan filtering *magnification* (Subbab 4.B–4.D) dan *minification* (Bab 5). Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan resolusi tekstur $4K \rightarrow 8K$ otomatis menghilangkan *shimmering* di kejauhan tanpa mipmap.</p>
  </details>
  <details>
  <summary><h3>B. Nearest-Neighbor Sampling (Point Filtering)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada nearest-neighbor sampling (point filtering).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi metode rekonstruksi tercepat yang mengembalikan tepat warna texel terdekat.</p>
  <h4>Poin bahasan</h4><p>Menghitung koordinat texel diskrit serta mengidentifikasi skenario di mana tampilan kotak tajam memang diinginkan (*pixel art*, data ID).</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat texel kontinu $(s, t) = (uW, vH)$; pembulatan `floor(s)` dan `floor(t)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C(u,v) = T[\lfloor uW \rfloor, \lfloor vH \rfloor]$ (dengan *clamp* ke $[0, W-1]$).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tekstur $4 \times 4$ dengan $(u,v) = (0,6, 0,3)$, diperoleh $s = 2,4, t = 1,2 \Rightarrow T[2, 1]$. Latihan: hitung keluaran untuk $(u,v) = (0,99, 0,01)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk foto realistis saat diperbesar dekat kamera.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding kecepatan dan ketajaman terhadap interpolasi bilinear (Subbab 4.C). Rujukan: Heckbert (1986).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan *bilinear filtering* pada tekstur peta ID objek atau palet warna diskrit sehingga menghasilkan angka ID campuran palsu.</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi Bilinear (Bilinear Filtering)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada interpolasi bilinear (bilinear filtering).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghaluskan perpindahan warna antar texel melalui bobot linear ganda dari empat tetangga terdekat.</p>
  <h4>Poin bahasan</h4><p>Menurunkan dan mengevaluasi rumus interpolasi bilinear dua tahap (sumbu X lalu sumbu Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Texel sudut $T_{00}, T_{10}, T_{01}, T_{11}$; fraksi jarak $f_x = s - \lfloor s \rfloor$, $f_y = t - \lfloor t \rfloor$ (dengan $s = uW - 0,5$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_0 = (1-f_x)T_{00} + f_x T_{10}$; $C_1 = (1-f_x)T_{01} + f_x T_{11}$; $C = (1-f_y)C_0 + f_y C_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat texel bernilai $T_{00}=0, T_{10}=1, T_{01}=0, T_{11}=1$ pada $(f_x, f_y) = (0,25, 0,6)$ menghasilkan $C_0 = 0,25$, $C_1 = 0,25$, dan $C = 0,25$. Latihan: hitung nilai bila $T_{11}=0$ dan $(f_x, f_y)=(0,5, 0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi bilinear hanya menghaluskan *magnification* dan tidak menyelesaikan *aliasing* saat tekstur mengecil jauh.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu bata utama di dalam trilinear (Bab 5) dan anisotropic filtering (Bab 6). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser $-0,5$ sebelum `floor` sehingga seluruh citra bilinear bergeser setengah texel ke kanan-bawah.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi Bikubik dan Filter Sinc Berjendela</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada rekonstruksi bikubik dan filter sinc berjendela.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi tampilan buram/bentuk wajik dari interpolasi bilinear saat tekstur foto diperbesar jauh.</p>
  <h4>Poin bahasan</h4><p>Membandingkan karakteristik ketajaman, biaya pembacaan ($4 \times 4$ texel), dan risiko *ringing* antara Catmull-Rom, Mitchell-Netravali, dan Lanczos.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel 16-tap (4×4); parameter kubik $(B, C)$; Catmull-Rom $(B=0, C=0,5)$; Mitchell-Netravali $(B=1/3, C=1/3)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bikubik terpisah: $C(s,t) = \sum_{m=-1}^{2} \sum_{n=-1}^{2} T_{i+m, j+n}\,w(f_x - m)\,w(f_y - n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Di perangkat keras GPU modern, Catmull-Rom dapat dipercepat memakai trik *9 bilinear taps* atau *4 bilinear taps* (untuk B-spline) daripada 16 pembacaan mentah. Latihan: sebutkan perbedaan visual utama Catmull-Rom ($C=0,5$) vs B-spline ($B=1, C=0$) pada tepi teks.</p>
  <h4>Batas Cakupan</h4><p>Detail penurunan fungsi sinc ideal dan filter rekonstruksi path tracing penuh berada di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan *magnification* sebelum beralih ke *minification* dan mipmapping (Bab 5). Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan filter Catmull-Rom tajam pada tekstur HDR ber-kontras ekstrem tanpa *clamping* sehingga memunculkan halo negatif (*ringing*).</p>
  </details>
  <details>
  <summary><h3>E. Signed Distance Field (SDF) untuk Teks dan Ikon Tajam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada signed distance field (sdf) untuk teks dan ikon tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan jarak bertanda ke tepi bentuk agar logo/font tetap tajam sempurna meski diperbesar puluhan kali lipat.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan konsep SDF 2D/MSDF (Multi-Channel SDF) sebagai alternatif *magnification* tekstur piksel biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai texel mewakili jarak $d$ ($d=0,5$ tepat di tepi bentuk); lebar anti-aliasing layar berbasis `fwidth(d)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Opasitas tepi: $\alpha = \mathrm{smoothstep}(0,5 - w, 0,5 + w, d)$ dengan $w = 0,7 \cdot \mathrm{fwidth}(d)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Font bitmap $64 \times 64$ langsung pecah buram saat diperbesar 10× di layar 4K, sedangkan SDF $64 \times 64$ tetap membentuk kurva lengkung mulus dengan tepi tipis tajam. Latihan: sebutkan keunggulan MSDF (3 kanal RGB) dibanding SDF 1 kanal pada sudut tajam huruf 'M' atau 'V'.</p>
  <h4>Batas Cakupan</h4><p>Pemakaian SDF 3D untuk GI global sudah dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan aplikasi modern *magnification* grafis UI. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan kompresi *lossy* BC1/DXT1 pada tekstur MSDF sehingga saluran RGB rusak dan sudut huruf berubah tumpul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Minification, Mipmapping, dan Trilinear Filtering</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi pra-filtering piramida mipmap (Williams 1983) untuk menyingkirkan *aliasing* dan meningkatkan efisiensi cache GPU saat tekstur mengecil di kejauhan.</p>
  <details>
  <summary><h3>A. Konstruksi Piramida Mipmap dan Biaya Memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada konstruksi piramida mipmap dan biaya memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun rangkaian tekstur setengah ukuran bertingkat mulai dari level 0 (asli) hingga $1 \times 1$.</p>
  <h4>Poin bahasan</h4><p>Menghitung jumlah total tingkat mipmap serta membuktikan bahwa total memori seluruh rantai mipmap hanya bertambah sekitar $+33,3\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi dasar $W \times H$; level $m \in [0, \lfloor \log_2(\max(W,H)) \rfloor]$; deret geometri rasio $1/4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total texel: $W H \sum_{m=0}^{\infty} (1/4)^m = \frac{4}{3} W H \approx 1,333\,W H$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekstur `1024×1024` (`RGBA8`, `4 MiB`) membutuhkan total $11$ tingkat mip ($1024 \dots 1$) dengan ukuran total $\approx 5,33\text{ MiB}$. Latihan: hitung total tingkat mip dan memori untuk tekstur `2048×2048` `RGBA8`.</p>
  <h4>Batas Cakupan</h4><p>Konvolusi khusus mipmap lingkungan GGX sudah dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama *trilinear filtering* (Subbab 5.C) dan *anisotropic filtering* (Bab 6). Rujukan: Williams (1983).</p>
  <h4>Kesalahan umum</h4><p>Membuat mipmap tekstur warna sRGB dengan merata-ratakan nilai byte non-linier langsung sehingga tekstur tampak menggelap drastis di kejauhan.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Tingkat Detail (LOD) $\lambda$ dari Gradien Layar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada perhitungan tingkat detail (lod) $\lambda$ dari gradien layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara kontinu tingkat mipmap paling tepat agar 1 texel mip setara kurang-lebih 1 piksel layar.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus $\lambda = \log_2(\rho)$ dari vektor turunan $(du/dx, dv/dx)$ dan $(du/dy, dv/dy)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala maksimum sumbu $\rho = \max\left(\sqrt{(du/dx)^2 + (dv/dx)^2}, \sqrt{(du/dy)^2 + (dv/dy)^2}\right)$ (dalam satuan texel); bias LOD $b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda = \log_2(\rho) + b$ (dijepit ke $[0, m_{\max}]$; jika $\lambda < 0$ terjadi *magnification*).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila 1 piksel layar mencakup $8$ texel ke arah $u$ dan $2$ texel ke arah $v$, maka $\rho = \sqrt{64}=8$ sehingga $\lambda = \log_2(8) = 3,0$ (gunakan mip level 3). Latihan: tentukan $\lambda$ jika $\rho = 6$.</p>
  <h4>Batas Cakupan</h4><p>Bias LOD negatif meningkatkan ketajaman tetapi berisiko mengembalikan *shimmering*.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2.D (turunan layar) ke Subbab 5.C (trilinear). Rujukan: Williams (1983).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konversi koordinat $(u,v)$ normalisasi ke satuan texel $(W, H)$ saat menghitung $\rho$ secara manual.</p>
  </details>
  <details>
  <summary><h3>C. Trilinear Filtering (Interpolasi Antar-Level Mip)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada trilinear filtering (interpolasi antar-level mip).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan garis batas perpindahan patah (*mip popping*) antara dua tingkat mipmap yang berdekatan.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi pembacaan bilinear pada level $\lfloor \lambda \rfloor$ dan $\lceil \lambda \rceil$ lalu mencampurnya secara linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Level bawah $m_0 = \lfloor \lambda \rfloor$, level atas $m_1 = m_0 + 1$, fraksi $f_m = \lambda - m_0$; total 8 sampel texel.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_{\text{tri}} = (1 - f_m)\,C_{\text{bi}}(u, v, m_0) + f_m\,C_{\text{bi}}(u, v, m_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\lambda = 2,3$, shader mengambil 4 texel bilinear di mip 2 ($C_2 = 0,8$) dan 4 texel bilinear di mip 3 ($C_3 = 0,4$), menghasilkan $0,7(0,8) + 0,3(0,4) = 0,68$. Latihan: hitung hasil untuk $\lambda = 1,75$.</p>
  <h4>Batas Cakupan</h4><p>Filter trilinear tetap bersifat isotropik (berbentuk bujur sangkar) sehingga masih memburamkan permukaan miring.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan langsung terhadap Anisotropic Filtering (Bab 6). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mode `LINEAR_MIPMAP_NEAREST` sehingga tampak garis pita kabur-tajam melintas di sepanjang lantai saat kamera maju.</p>
  </details>
  <details>
  <summary><h3>D. Pra-Filtering Gamma-Correct dan Alpha Coverage pada Mipmap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada pra-filtering gamma-correct dan alpha coverage pada mipmap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kecerahan rata-rata warna dan ketebalan daun/kawat saat tekstur diperkecil ke mip lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Menerapkan alur *decode sRGB → filter linear → encode sRGB* serta penyesuaian *alpha cutoff* (Castano 2010).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan alfa (*alpha coverage*) $c = \frac{\sum \mathbb{I}(\alpha_i \ge \tau)}{N}$; pengali skala alfa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai texel rata-rata fisik: $C_{\text{mip}} = \mathrm{toSRGB}\left(\frac{1}{4}\sum_{k=1}^4 \mathrm{toLinear}(C_k)\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekstur kisi hitam-putih sRGB (0 dan 1): rata-rata mentah memberi $0,5$ sRGB ($\approx 0,21$ linier, terlalu gelap), sedangkan rata-rata linier $0,5$ memberi $\approx 0,735$ sRGB yang mempertahankan kecerahan asli. Latihan: sebutkan gejala pohon cemara yang gundul di kejauhan akibat hilangnya *alpha coverage*.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan *alpha-to-coverage* dengan MSAA dicatat singkat di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konstruksi mipmap Subbab 5.A. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan mipmap tekstur daun *alpha-cutout* dengan rata-rata alfa polos sehingga tajuk pohon menghilang saat dilihat dari jauh.</p>
  </details>
  <details>
  <summary><h3>E. Filter Pembangkit Mipmap: Box vs Kaiser/Lanczos</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada filter pembangkit mipmap: box vs kaiser/lanczos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketajaman dan pencegahan aliasing dari berbagai kernel pengecilan 2× saat membangun piramida mipmap.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kecepatan *box filter* $2 \times 2$ terhadap *Kaiser-windowed sinc* yang lebih menjaga detail tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel `2×2` Box (rata-rata 4 texel); kernel Kaiser $4 \times 4$ atau $6 \times 6$ (pelemahan *sidelobe* rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi bobot: $\sum w_{ij} = 1,0$ agar energi warna rata-rata tekstur tidak menyusut atau membengkak tiap level mip.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekstur bata/genteng, *box filter* $2 \times 2$ cenderung sedikit cepat mengaburkan sambungan halus pada level 1–2, sedangkan *Kaiser* mempertahankan garis mortar lebih tegas tanpa *ringing* berlebihan. Latihan: mengapa normal map tidak boleh diperkecil memakai rata-rata warna biasa tanpa normalisasi ulang?</p>
  <h4>Batas Cakupan</h4><p>Penyaringan khusus normal map (*Toksvig / Lean mapping*) dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka solusi permukaan miring Bab 6. Rujukan: Williams (1983).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan filter penajaman berlebih saat generate mipmap sehingga muncul artefak *ringing* dan kedipan terang di jarak menengah.</p>
  </details>
  <details>
  <summary><h3>F. Pemangkasan Mipmap (Min/Max LOD) dan Mip Bias Artistik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada pengendalian rentang tingkat mipmap aktif per sampler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan ketajaman tekstur di jarak menengah menggunakan parameter `minLod`, `maxLod`, dan `lodBias` tanpa mengorbankan stabilitas temporal.</p>
  <h4>Poin bahasan</h4><p>Offset bias positif (lebih buram/hemat aliasing) vs bias negatif (lebih tajam dengan risiko shimmering); batas bawah dan atas mipmap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat mip akhir $\lambda_{\text{eff}} = \mathrm{clamp}(\lambda + b_{\text{lod}}, \lambda_{\min}, \lambda_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan `lodBias` negatif kecil (misal $-0,5$) pada pipeline yang memakai TAA/DLSS karena *upscaling* temporal sudah meredam *shimmering* sub-piksel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perhitungan $\lambda = 2,2$ dengan `lodBias = -0,5`, GPU membaca $\lambda_{\text{eff}} = 1,7$ (lebih tajam). Latihan: tentukan rentang `minLod/maxLod` untuk menurunkan resolusi tekstur di opsi grafis *Low* tanpa memuat ulang aset.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan arsitektur *temporal anti-aliasing* penuh berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus $\lambda$ pada Subbab 5.B dan *texture streaming* pada Subbab 7.E. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasang `lodBias = -2,0` pada tekstur frekuensi tinggi tanpa TAA sehingga seluruh latar belakang berkedip parah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Anisotropic Filtering dan Jejak Piksel Elips</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyebab keburaman trilinear pada sudut pandang landai serta mekanisme *Anisotropic Filtering* perangkat keras modern dan *Summed-Area Tables*.</p>
  <details>
  <summary><h3>A. Anisotropi Proyeksi Piksel pada Sudut Pandang Landai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada anisotropi proyeksi piksel pada sudut pandang landai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa piksel layar persegi memetakan menjadi trapesium/elips sangat memanjang di ruang tekstur.</p>
  <h4>Poin bahasan</h4><p>Membandingkan panjang sumbu mayor vs sumbu minor dari Jacobian transformasi $(du/dx, dv/dx)$ dan $(du/dy, dv/dy)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu mayor $L_{\max} = \max(\|\mathbf{g}_x\|, \|\mathbf{g}_y\|)$; sumbu minor $L_{\min} = \min(\|\mathbf{g}_x\|, \|\mathbf{g}_y\|)$; rasio anisotropi $r_a = L_{\max} / L_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mipmap isotropik memilih level dari $L_{\max}$ sehingga arah pendek ikut terburamkan sejauh faktor $r_a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalan raya yang dilihat hampir mendatar, 1 piksel mungkin mencakup $1$ texel lebar ($u$) tetapi $16$ texel memanjang ($v$). Trilinear memilih mip 4 ($16\times$ kabur ke segala arah), membuat marka jalan lenyap. Latihan: hitung rasio anisotropi jika $\|\mathbf{g}_x\|=2$ dan $\|\mathbf{g}_y\|=16$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh transformasi elips EWA dibahas ringkas di Subbab 6.D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5 dan langsung memotivasi *multisample anisotropic filtering* di Subbab 6.B. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan resolusi tekstur kurang besar ketika jalan aspal tampak kabur di depan mata, padahal masalahnya adalah *isotropic mip selection*.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Anisotropic Filtering Multi-Tap (GPU Modern)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada algoritma anisotropic filtering multi-tap (gpu modern).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil beberapa sampel trilinear/bilinear sejajar sumbu mayor elips untuk menjaga ketajaman arah minor.</p>
  <h4>Poin bahasan</h4><p>Menghitung jumlah ketukan sampel $N_{\text{aniso}}$, jarak langkah sepanjang sumbu mayor, dan pemilihan mip dari sumbu minor.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas maksimum perangkat keras $A_{\max} \in \{2, 4, 8, 16\}$; rasio terjepit $N = \min(\lceil L_{\max}/L_{\min} \rceil, A_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkat mip dipilih dari $\lambda_{\text{aniso}} = \log_2(L_{\max} / N)$ (mendekati $\log_2(L_{\min})$), lalu rata-ratakan $N$ sampel di sepanjang vektor mayor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh jalan raya ($L_{\max}=16, L_{\min}=1$) dengan `16× AF`, GPU memilih mip 0 dan merata-ratakan $16$ sampel di sepanjang arah panjang jalan, membuat garis marka jalan tetap tajam hingga cakrawala. Latihan: berapa banyak sampel bilinear jika $N=8$?</p>
  <h4>Batas Cakupan</h4><p>Detail heuristik perangkat keras bervariasi antar vendor GPU (NVIDIA/AMD/Intel).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan trade-off performa Subbab 6.E. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira `16× AF` selalu berarti GPU mengeksekusi 16× lipat lebih lambat di setiap piksel layar (hanya aktif saat $L_{\max}/L_{\min}$ besar).</p>
  </details>
  <details>
  <summary><h3>C. Summed-Area Tables (Crow 1984)</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan tabel jumlah kumulatif 2D untuk menghitung rata-rata kotak persegi panjang sumbu-sejajar secara waktu konstan $O(1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus empat sudut SAT untuk mengintegrasikan seluruh texel di dalam kotak $[x_0, x_1] \times [y_0, y_1]$.</p>
  <h4>Poin bahasan</h4><p>Tabel kumulatif $S(x,y) = \sum_{i \le x} \sum_{j \le y} T(i,j)$; luas kotak $A = (x_1-x_0)(y_1-y_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{C} = \frac{S(x_1,y_1) - S(x_0,y_1) - S(x_1,y_0) + S(x_0,y_0)}{A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan hanya 4 pembacaan tekstur, SAT dapat merata-ratakan area $100 \times 10$ texel sekaligus. Kelemahan utamanya adalah kebutuhan presisi bit tinggi (32-bit float/int) karena angka kumulatif membengkak cepat dan hanya akurat untuk kotak sejajar sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekstur $1024 \times 1024$ 8-bit (maksimum 255), nilai puncak SAT bisa mencapai $1024^2 \times 255 \approx 267$ juta (menuntut minimal 29 bit). Latihan: hitung nilai rata-rata dari 4 nilai sudut yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Dalam grafika modern SAT lebih sering dipakai untuk *Variance Shadow Maps* atau *Depth of Field* daripada tekstur warna.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding algoritmik terhadap EWA (Subbab 6.D). Rujukan: Crow (1984).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tabel SAT dalam format `RGBA16F` sehingga mengalami kehilangan presisi parah (*catastrophic cancellation*) di sudut kanan-bawah tekstur.</p>
  </details>
  <details>
  <summary><h3>D. Elliptical Weighted Average (EWA) Filtering</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada elliptical weighted average (ewa) filtering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan standar emas kualitas filter ruang-varian untuk tekstur miring dan melengkung (Greene &amp; Heckbert 1986).</p>
  <h4>Poin bahasan</h4><p>Menguraikan konsep elips Gaussian 2D yang disesuaikan langsung dengan Jacobian layar-ke-tekstur.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kovarians elips $\mathbf{Q} = \mathbf{J}\mathbf{J}^T$; fungsi bobot Gaussian $w(\mathbf{d}) = \exp(-\alpha \mathbf{d}^T \mathbf{Q}^{-1} \mathbf{d})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi bobot ter-normalisasi atas seluruh texel di dalam kotak pembatas elips pada tingkat mip yang sesuai sumbu minor.</p>
  <h4>Contoh &amp; latihan</h4><p>EWA dipakai luas di renderer produksi film offline (RenderMan, PBRT) karena menghasilkan transisi halus tanpa artefak kotak maupun garis patah pada sudut sangat ekstrem. Latihan: sebutkan mengapa GPU real-time mengganti EWA penuh dengan pendekatan multi-tap Subbab 6.B.</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode penuh EWA untuk ray tracing dijelaskan di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup spektrum teori filter tekstur dari *point* hingga *EWA*. Rujukan: Heckbert (1986); Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk jejak piksel di ruang tekstur selalu berbentuk persegi panjang sejajar sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Trade-Off Bandwidth, Cache Locality, dan Pilihan Filter</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada trade-off bandwidth, cache locality, dan pilihan filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan setelan filter optimal untuk PC, konsol, dan perangkat mobile beranggaran memori ketat.</p>
  <h4>Poin bahasan</h4><p>Menganalisis rasio kualitas visual terhadap *texture cache miss* dan konsumsi daya antara trilinear, `4× AF`, `8× AF`, dan `16× AF`.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran blok cache L1/L2 tekstur; *texel fetch rate*; pemakaian `anisotropy` per material (penting untuk lantai/dinding, tak perlu untuk langit/UI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya relatif: `1×` (trilinear) $<$ `4× AF` $<$ `8× AF` $<$ `16× AF` (hanya melonjak di piksel bersudut landai).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gim PC modern, `8×` atau `16× AF` hampir selalu memberi lonjakan ketajaman visual terbesar per milidetik dibanding efek grafis lain. Di mobile, `2×–4× AF` khusus pada lantai/jalan sudah cukup efektif menjaga baterai. Latihan: kelompokkan 4 tekstur adegan mana yang wajib AF dan mana yang cukup bilinear.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran metrik *cache hit rate* GPU profilers berada di luar bahasan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok filtering (Bab 4–6) sebelum masuk ke kompresi tekstur GPU (Bab 7). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan `16× AF` pada tekstur UI 2D datar yang tidak pernah mengalami sudut kemiringan 3D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Format Penyimpanan, Kompresi Tekstur GPU, dan Streaming</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa PNG/JPEG tidak dipakai langsung di VRAM GPU serta bagaimana kompresi blok tetap (*fixed-rate block compression*) BCn/ASTC bekerja.</p>
  <details>
  <summary><h3>A. Mengapa GPU Membutuhkan Kompresi Blok Tetap (Random Access)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada mengapa gpu membutuhkan kompresi blok tetap (random access).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan mendasar kompresi disk (*variable-rate* seperti PNG/JPEG) dan kompresi memori GPU (*fixed-rate*).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan syarat akses acak waktu konstan $O(1)$ per texel tanpa mendekompresi seluruh gambar.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran blok tetap $4 \times 4$ texel; *bit-rate* (bpp = *bits per pixel*); akses acak langsung melalui indeks blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks blok untuk texel $(x,y)$: $b_x = \lfloor x/4 \rfloor$, $b_y = \lfloor y/4 \rfloor$; alamat memori `base + (b_y * blocks_per_row + b_x) * bytes_per_block`.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekstur `4096×4096` `RGBA8` tak terkompresi memakan $64\text{ MiB}$ VRAM ($85,3\text{ MiB}$ dengan mipmap). PNG memang kecil di disk, namun wajib didekompresi penuh menjadi $64\text{ MiB}$ di VRAM. Format BC1 ($4\text{ bpp}$) langsung menyusutkannya menjadi hanya $8\text{ MiB}$. Latihan: hitung rasio kompresi BC7 ($8\text{ bpp}$) dibanding `RGBA8` ($32\text{ bpp}$).</p>
  <h4>Batas Cakupan</h4><p>Algoritma kompresi Huffman/DEFLATE dan DCT JPEG di luar fokus buku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan keluarga BC (Subbab 7.B) dan ASTC (Subbab 7.C). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan ratusan aset permainan sebagai berkas PNG mentah tanpa mengonversi ke format blok GPU saat build produksi.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga BCn / DXT (BC1, BC3, BC4, BC5, BC6H, BC7)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada keluarga bcn / dxt (bc1, bc3, bc4, bc5, bc6h, bc7).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format blok desktop/konsol yang sesuai jenis data peta material PBR.</p>
  <h4>Poin bahasan</h4><p>Memetakan fungsi tiap format BC berdasarkan jumlah kanal, dukungan alfa, presisi HDR, dan rasio bit per piksel.</p>
  <h4>Definisi &amp; notasi</h4><p>BC1 (`RGB` 4 bpp); BC3 (`RGBA` 8 bpp); BC4 (1 kanal 4 bpp); BC5 (2 kanal normal map 8 bpp); BC6H (`HDR RGB` 8 bpp); BC7 (`RGBA` kualitas tinggi 8 bpp).</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu blok `4×4` BC1 memakan `8 byte` (`64 bit`), sedangkan BC3/BC5/BC6H/BC7 memakan `16 byte` (`128 bit`).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk *albedo* tanpa transparansi gunakan BC1/BC7; untuk *normal map* gunakan BC5 (menyimpan $X, Y$ terpisah lalu merekonstruksi $Z = \sqrt{1-X^2-Y^2}$ di shader); untuk *HDR cubemap* gunakan BC6H. Latihan: pilih format BC paling efisien untuk peta *roughness* satu kanal.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi bit-field encoder BC7 multi-mode dirujuk ke dokumentasi Khronos Data Format.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan format mobile ASTC pada Subbab 7.C. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengompres *normal map* dengan BC1 sehingga artefak kotak berwarna merusak arah pantulan cahaya PBR.</p>
  </details>
  <details>
  <summary><h3>C. Format Kompresi Mobile: ETC2 dan ASTC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada format kompresi mobile: etc2 dan astc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format standar OpenGL ES / Vulkan untuk perangkat Android dan iOS.</p>
  <h4>Poin bahasan</h4><p>Membandingkan fleksibilitas ukuran blok ASTC ($4 \times 4$ hingga $12 \times 12$) terhadap rasio kualitas per bit.</p>
  <h4>Definisi &amp; notasi</h4><p>ETC2 (`RGB` 4 bpp, `RGBA` 8 bpp); ASTC (`128 bit` per blok dengan ukuran blok variabel dari $4 \times 4$ = `8 bpp` hingga $12 \times 12$ = `0,89 bpp`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bit-rate ASTC $= 128 / (B_w \cdot B_h)$ bpp.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekstur rumput latar belakang, ASTC $8 \times 8$ (`2 bpp`) menghemat $4\times$ lipat VRAM dibanding ASTC $4 \times 4$ (`8 bpp`) dengan degradasi visual minim. Untuk wajah karakter utama, pertahankan $4 \times 4$ atau $5 \times 5$. Latihan: hitung bpp untuk blok ASTC $6 \times 6$.</p>
  <h4>Batas Cakupan</h4><p>Transcoding lintas platform memakai *Basis Universal / KTX2* disinggung di Subbab 7.D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7.B untuk strategi produksi lintas platform. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tekstur *normal map* dengan ASTC blok $10 \times 10$ sehingga permukaan batu tampak bergelombang kotak.</p>
  </details>
  <details>
  <summary><h3>D. Wadah Tekstur KTX2, DDS, dan Transcoding Runtime</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada wadah tekstur ktx2, dds, dan transcoding runtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga konsistensi rantai mipmap, format sRGB/linier, dan kompresi lintas sistem operasi.</p>
  <h4>Poin bahasan</h4><p>Membedakan wadah DDS (DirectX/Windows), KTX2 (Khronos/Vulkan/WebGL), serta *Basis Universal* (ETC1S/UASTC).</p>
  <h4>Definisi &amp; notasi</h4><p>Metadata *header* (dimensi, jumlah mip, jenis ruang warna, *array layers*); *supercompression* Zstandard di KTX2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu berkas KTX2 `UASTC` dapat di-*transcode* cepat di saat muat ke BC7 (desktop) atau ASTC (mobile) tanpa menyimpan duplikat aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat merilis aplikasi WebGPU/3D web, penggunaan KTX2 menurunkan ukuran unduhan jaringan drastis sekaligus mengurangi penggunaan VRAM browser dibanding PNG/JPG. Latihan: sebutkan perbedaan skenario penggunaan mode `ETC1S` vs `UASTC`.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi perkakas CLI `toktx`/`basisu` tidak diuraikan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Mendukung arsitektur *Texture Streaming* pada Subbab 7.E. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda ruang warna pada metadata KTX2 sehingga tekstur data diinterpretasikan sebagai sRGB saat dimuat.</p>
  </details>
  <details>
  <summary><h3>E. Texture Streaming dan Virtual Texturing (Mip Residency)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada texture streaming dan virtual texturing (mip residency).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola dunia terbuka berukuran puluhan gigabyte tekstur di dalam GPU berkapasitas VRAM terbatas.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan konsep *mip streaming* (hanya memuat tingkat mip yang dibutuhkan jarak kamera) dan *virtual texturing* berbasis halaman (*pages*).</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran VRAM (*memory pool*); *feedback buffer* (daftar halaman/mip terlihat); halaman *fallback* resolusi rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Memotong hanya 1 tingkat mip teratas ($m=0$) langsung memangkas sekitar $75\%$ penggunaan memori tekstur tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pemain berdiri $50\text{ m}$ dari sebuah gedung, sistem streaming cukup menahan mip $m \ge 2$ (`1/16` memori). Begitu pemain mendekat, mip 1 dan 0 diunggah asinkron ke VRAM. Latihan: jelaskan gejala *texture pop-in* saat kecepatan disk I/O tidak mencukupi.</p>
  <h4>Batas Cakupan</h4><p>Implementasi *Sparse/Tiled Resources* tingkat driver berada pada ranah Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup blok manajemen memori tekstur sebelum masuk ke parameterisasi UV (Bab 8). Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memuat semua tekstur `4K` sekaligus di awal level tanpa batas *streaming pool* sehingga menyebabkan *out-of-memory* pada GPU kelas menengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Parameterisasi UV dan Pembentangan Mesh (Unwrapping)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik mengupas permukaan 3D melengkung menjadi pulau-pulau UV 2D datar dengan meminimalkan peregangan sudut dan luas.</p>
  <details>
  <summary><h3>A. Geometri Pembentangan: Seam, Island, dan Topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada geometri pembentangan: seam, island, dan topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa permukaan tertutup seperti bola atau patung wajib dipotong (*cut/seam*) agar dapat dibentangkan datar.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi lokasi *seam* yang tidak mengganggu secara visual (lipatan kain, bawah dagu, belakang lengan).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva pemotong (*seam*), pulau UV (*UV island/shell*), orientasi muka (*winding order* depan vs terbalik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pemetaan valid lokal: determinan Jacobian $\det(\mathbf{J}_{UV}) > 0$ (mencegah pulau UV terbalik / *flipped*).</p>
  <h4>Contoh &amp; latihan</h4><p>Menaruh *seam* tepat di tengah dahi karakter akan meninggalkan bekas garis tekstur saat di-filter; memindahkannya ke balik batas rambut menyamarkan sambungan sepenuhnya. Latihan: tentukan jumlah minimal potongan untuk membentangkan sebuah kubus dan sebuah torus.</p>
  <h4>Batas Cakupan</h4><p>Teorema Gauss (*Theorema Egregium*) tentang kelengkungan intrinsik disajikan secara intuitif tanpa pembuktian panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar metode pembentangan otomatis LSCM dan ABF pada Subbab 8.B–8.C. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sebagian pulau UV memiliki normal terbalik (*flipped UV*) sehingga pola huruf atau *normal map* tampil cermin.</p>
  </details>
  <details>
  <summary><h3>B. Konformal vs Authalik: Distorsi Sudut dan Luas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada konformal vs authalik: distorsi sudut dan luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua target optimasi utama pembentangan: menjaga bentuk sudut lokal (konformal) vs menjaga kesetaraan luas (authalik).</p>
  <h4>Poin bahasan</h4><p>Menganalisis matriks nilai singular $(\sigma_1, \sigma_2)$ dari Jacobian pemetaan segitiga 3D ke UV 2D.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai singular maksimum $\sigma_1$ dan minimum $\sigma_2$; distorsi sudut $\sigma_1/\sigma_2$; distorsi luas $\sigma_1 \sigma_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ideal (isometrik): $\sigma_1 = \sigma_2 = 1$; konformal: $\sigma_1 = \sigma_2$; authalik (luas tetap): $\sigma_1 \sigma_2 = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bata berbentuk persegi pada wajah manusia sebaiknya tidak berubah jadi belah ketupat (butuh konformal), sedangkan area dahi dan pipi tetap proporsional luasnya agar tidak ada bagian tekstur yang terlalu buram. Latihan: tafsirkan kasus $\sigma_1 = 4, \sigma_2 = 0,25$ pada sebuah segitiga.</p>
  <h4>Batas Cakupan</h4><p>Metode *As-Rigid-As-Possible* (ARAP) menggabungkan keduanya melalui iterasi non-linier.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar matematis LSCM (Subbab 8.C) dan uji papan catur (Bab 9). Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengejar distorsi sudut nol pada bentuk sangat melengkung (seperti kepala penuh tanpa potongan) sehingga ukuran area telinga membesar 10× lipat.</p>
  </details>
  <details>
  <summary><h3>C. Least Squares Conformal Maps (LSCM) dan ABF</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada least squares conformal maps (lscm) dan abf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau prinsip kerja algoritma pembentangan otomatis standar yang tertanam di Blender, Maya, dan Houdini.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan persamaan Cauchy-Riemann diskrit pada LSCM yang meminimalkan energi distorsi sudut secara linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat UV segitiga $(u_i, v_i)$; pin dua simpul agar sistem memiliki solusi unik; *Angle-Based Flattening* (ABF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimasi energi konformal: $E_{\text{LSCM}} = \sum_{T} A_T \| \nabla v - \nabla u^\perp \|^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>LSCM dapat membentangkan mesh berpuluh ribu segitiga secara sangat cepat karena berbentuk sistem linear jarang (*sparse linear system*), walau tidak selalu menjamin bebas *self-overlap* tanpa pengecekan tambahan. Latihan: sebutkan perbedaan hasil LSCM saat menggunakan 1 potongan vertikal vs 2 potongan simetris.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh matriks *sparse* tidak dirinci di sini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8.B ke penataan tata letak (*packing*) di Subbab 8.D. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan unwrap otomatis tanpa mengunci (*pin*) atau memeriksa tumpang tindih antar pulau yang terlalu rapat.</p>
  </details>
  <details>
  <summary><h3>D. Penataan Ulang Pulau UV (UV Packing) dan Efisiensi Ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada penataan ulang pulau uv (uv packing) dan efisiensi ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaksimalkan persentase area kotak $[0,1]^2$ yang terisi pulau tekstur tanpa melanggar jarak *padding*.</p>
  <h4>Poin bahasan</h4><p>Membandingkan strategi *bounding-box packing* sederhana terhadap *shape-aware non-convex packing* dengan rotasi sudut bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi ruang (*fill ratio*); rotasi `0/90°` vs bebas; margin *padding* minimum (lihat Subbab 3.C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi packing $= \frac{\sum \text{Luas}(I_k)}{1,0}$ (target produksi lazim $65\%\text{–}82\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyelipkan tombol-tombol kecil ke dalam celah kosong pulau jaket dapat menaikkan efisiensi dari $48\%$ menjadi $74\%$, setara peningkatan ketajaman tekstur gratis tanpa memperbesar resolusi berkas. Latihan: jelaskan kapan orientasi pulau sebaiknya dikunci vertikal (bukan diputar bebas).</p>
  <h4>Batas Cakupan</h4><p>Tata letak khusus multi-ubin (*UDIM*) dibahas pada Subbab 8.E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas *padding* Bab 3 dengan alur kerja produksi Bab 9. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk pulau UV untuk properti pahlawan yang kemudian memerlukan *normal map baking* unik atau *lightmap*.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Multi-Ubin UDIM untuk Film dan Aset Hero</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada alur kerja multi-ubin udim untuk film dan aset hero.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi batas resolusi satu kotak tekstur tunggal dengan membentangkan pulau UV ke beberapa ubin bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Menggunakan skema penomoran resmi UDIM (`1001, 1002, ...`) untuk memetakan koordinat $(u, v)$ ke berkas tekstur terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks ubin integer $(u_i, v_i) = (\lfloor u \rfloor, \lfloor v \rfloor)$ dengan $u_i \in [0, 9]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nomor UDIM $= 1001 + u_i + 10\,v_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah karakter utama dengan pulau wajah di ubin $(0,0)$ dan tubuh di $(1,0)$ memakai berkas `char.1001.exr` dan `char.1002.exr`, masing-masing beresolusi $4K$ penuh. Latihan: tentukan nomor UDIM untuk koordinat UV $(2,4, 1,7)$.</p>
  <h4>Batas Cakupan</h4><p>Pada gim real-time, UDIM umumnya digabung ulang ke *texture array* atau *virtual texturing* (Subbab 7.E).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan parameterisasi UV (Bab 8) menuju inspeksi mutu (Bab 9). Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan satu pulau UV melintasi batas bilangan bulat (misal $u$ dari $0,8$ ke $1,2$) sehingga satu potongan tubuh terbelah ke dua berkas UDIM berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kualitas, Pengujian, dan Pemecahan Masalah UV</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan protokol inspeksi praktis untuk mendeteksi peregangan, tumpang tindih, dan ketidakseragaman kepadatan texel sebelum tekstur masuk ke tahap *baking* atau *shading*.</p>
  <details>
  <summary><h3>A. Pengujian Peregangan dengan Tekstur Papan Catur (Checkerboard)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada pengujian peregangan dengan tekstur papan catur (checkerboard).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi distorsi sudut dan luas secara instan melalui umpan balik visual kotak berpola.</p>
  <h4>Poin bahasan</h4><p>Menggunakan tekstur *UV Grid* bernomor dan berwarna untuk membaca arah orientasi, peregangan, serta pemotongan *seam*.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola `UV Color Grid`; kotak persegi sempurna ($1:1$); huruf/angka untuk cek orientasi terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator lulus: seluruh kotak tampak persegi seragam dengan ukuran relatif konsisten pada permukaan yang setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kotak pada lengan tampak lonjong memanjang, rasio $\sigma_1/\sigma_2$ terlalu tinggi; lakukan relaksasi ulang atau tambah *seam* melingkar di pergelangan. Latihan: identifikasi gejala UV *flipped* saat melihat angka '3' pada tekstur grid.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuatan tekstur prosedural grid itu sendiri.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan uji analitik Bab 8.B ke inspeksi cepat artis. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui pemetaan UV hanya karena tidak ada warna merah/overlap di editor tanpa mengecek proporsi kotak papan catur.</p>
  </details>
  <details>
  <summary><h3>B. Penyelarasan Texel Density Lintas Aset Adegan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada penyelarasan texel density lintas aset adegan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kontras aneh di mana meja kayu tampak sangat tajam sementara lantai tepat di bawahnya terlihat buram kotak-kotak.</p>
  <h4>Poin bahasan</h4><p>Menghitung dan menyamakan target `px/m` berdasarkan kategori jarak pandang kamera.</p>
  <h4>Definisi &amp; notasi</h4><p>Target standar indikatif: *First-person hero* (`1024 px/m`), *Props* (`512 px/m`), *Environment/Terrain* (`256 px/m`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala pulau UV: $s = \frac{d_{\text{target}}}{d_{\text{saat\_ini}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pintu kayu memiliki kepadatan $256\text{ px/m}$ dan target adegan adalah $512\text{ px/m}$, skalakan pulau UV pintu sebesar $2\times$ lipat (atau naikkan resolusi teksturnya dari $1024$ ke $2048$). Latihan: tentukan resolusi yang tepat untuk peti $1\text{ m}^3$ (luas $\approx 6\text{ m}^2$) pada target $512\text{ px/m}$ dengan efisiensi packing $75\%$.</p>
  <h4>Batas Cakupan</h4><p>Penyetelan kepadatan khusus *lightmap* UV2 telah dirinci di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.E dengan kualitas aset produksi akhir. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai resolusi `4K` pada kaleng minuman kecil di sudut ruangan sementara dinding utama hanya beresolusi `1K`.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Overlap UV dan Penggunaan Simetri/Mirroring</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada deteksi overlap uv dan penggunaan simetri/mirroring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tumpang tindih UV yang disengaja (simetri hemat memori) vs tumpang tindih tak sengaja yang merusak *bake*.</p>
  <h4>Poin bahasan</h4><p>Menerapkan teknik *offset* `+1.0` pada sumbu $u$ bagi sisi simetris saat melakukan *baking* normal map atau AO.</p>
  <h4>Definisi &amp; notasi</h4><p>Pulau cermin (*mirrored UV*); *shift* `+1` ke ubin luar `[1,2]` saat *bake* agar tidak saling menimpa piksel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama *runtime*, GPU memakai mode `REPEAT` sehingga $u \in [1,2]$ otomatis membaca tekstur utama $[0,1]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada karakter simetris (kiri dan kanan wajah sama), menumpuk kedua sisi saat *baking* menyebabkan artefak hitam dan belang; menggeser sisi kanan ke $u+1$ saat *bake* menghilangkan konflik tanpa menambah VRAM. Latihan: sebutkan mengapa teknik cermin tidak boleh dipakai pada tekstur `UV2` lightmap.</p>
  <h4>Batas Cakupan</h4><p>Konflik orientasi tangen pada sambungan *mirrored UV* dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan *padding* Subbab 3.C dan packing Subbab 8.D. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan overlap pada UV unik yang dipakai bersama peta *ambient occlusion*.</p>
  </details>
  <details>
  <summary><h3>D. Menyembunyikan Seam melalui Blending dan Triplanar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada menyembunyikan seam melalui blending dan triplanar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi kasus di mana bekas sambungan UV tetap terlihat pada objek organik atau tebing curam.</p>
  <h4>Poin bahasan</h4><p>Menggunakan kuas *3D projection painting* atau *shader blending* saat batas texel tetap tampak.</p>
  <h4>Definisi &amp; notasi</h4><p>Lukisan tekstur 3D (*Substance/Blender 3D viewport*); sambungan tepi normal map.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah warna di kedua sisi sambungan identik serta apakah arah vektor tangen konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Terkadang garis tipis putih/hitam pada sambungan bukan disebabkan oleh warna tekstur yang berbeda, melainkan oleh ketidaksesuaian vektor normal *hard edge* atau ruang tangen *normal map*. Latihan: urutkan 3 langkah cepat mendiagnosis garis hitam di sepanjang sambungan UV.</p>
  <h4>Batas Cakupan</h4><p>Teknik lengkap proyeksi Triplanar diuraikan khusus di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemeriksaan UV (Bab 9) ke ruang tangen *normal mapping* (Bab 10). Rujukan: Mikkelsen (2008).</p>
  <h4>Kesalahan umum</h4><p>Mencat ulang berulang-ulang warna albedo untuk menghapus garis *seam* yang sebenarnya berasal dari saluran *normal map* terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi UV Sebelum Eksport Aset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada daftar periksa validasi uv sebelum eksport aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan gerbang kendali mutu singkat agar seluruh mesh siap diimpor ke game engine tanpa revisi ulang.</p>
  <h4>Poin bahasan</h4><p>Memeriksa 5 kriteria wajib: rentang UV, *flipped islands*, *padding*, *texel density*, dan saluran UV2 bila diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Saluran `UV0/UV1` (material PBR), `UV2` (opsional lightmap non-overlapping); batas koordinat; skala transformasi objek `1,1,1`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh skala *object transform* dibekukan (*applied*) sebelum menghitung kepadatan texel agar dimensi dunia akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Objek dengan skala non-seragam `(1, 3, 1)` yang belum di-*apply* akan terlihat normal di editor UV tetapi memipih 3× saat dibentangkan ulang. Latihan: susun urutan validasi UV untuk sebuah set properti ruangan.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok UV (Bab 8–9) sebelum beralih ke manipulasi permukaan (*normal/parallax/displacement*) di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kualitas antara pemodelan aset dan shading. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengekspor mesh dengan *UV channel* kosong sehingga seluruh objek tampil berwarna solid dari texel $(0,0)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Bump, Normal, Parallax, dan Displacement Mapping</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik menciptakan ilusi kedalaman permukaan mulai dari gangguan normal murah hingga pergeseran geometri nyata.</p>
  <details>
  <summary><h3>A. Bump Mapping (Blinn 1978) dari Peta Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada bump mapping (blinn 1978) dari peta tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan data ketinggian (*height map*) 1 kanal untuk menggoyangkan normal permukaan saat evaluasi pencahayaan.</p>
  <h4>Poin bahasan</h4><p>Menurunkan aproksimasi gangguan normal berbasis gradien turunan parsial $\partial h/\partial u$ dan $\partial h/\partial v$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta tinggi $h(u,v) \in [0,1]$; skala kekuatan $k_b$; turunan permukaan $\mathbf{p}_u, \mathbf{p}_v$; normal asli $\mathbf{n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{n}' = \mathrm{normalize}\left(\mathbf{n} + k_b (\mathbf{n} \times \mathbf{p}_v) \frac{\partial h}{\partial u} - k_b (\mathbf{n} \times \mathbf{p}_u) \frac{\partial h}{\partial v}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta tinggi batu bata yang menyimpan kedalaman celah mortar membutuhkan hanya 1 kanal tekstur (setengah ukuran normal map) namun harus menghitung dua pembacaan tambahan (*finite difference*) di shader untuk memperoleh kemiringan. Latihan: jelaskan mengapa *bump mapping* tidak mengubah siluet tepi objek.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gangguan normal; implementasi kode GLSL/HLSL dicakup di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendahulu langsung dari *Normal Mapping* pada Subbab 10.B. Rujukan: Blinn (1978).</p>
  <h4>Kesalahan umum</h4><p>Mengira *bump map* mampu menampilkan bayangan mandiri antar-batu atau mengubah kontur siluet bola.</p>
  </details>
  <details>
  <summary><h3>B. Normal Mapping Ruang Tangen (Tangent-Space) dan MikkTSpace</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada normal mapping ruang tangen (tangent-space) dan mikktspace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan vektor normal terperturbasi secara langsung dalam kanal RGB $(n_x, n_y, n_z)$ agar mendukung deformasi karakter.</p>
  <h4>Poin bahasan</h4><p>Mengonversi texel `[0,1]` ke vektor `[-1,1]`, membedakan standar OpenGL (`+Y`) vs DirectX (`-Y`), dan membangun matriks TBN.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis ortonormal Tangen $\mathbf{T}$, Bitangen $\mathbf{B}$, Normal $\mathbf{N}$; format MikkTSpace (Mikkelsen 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{n}_{\text{ts}} = 2\,\mathbf{c}_{\text{tex}} - 1$; $\mathbf{n}_{\text{world}} = \mathrm{normalize}(\mathbf{T} n_x + \mathbf{B} n_y + \mathbf{N} n_z)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Normal datar menghadap lurus ke luar menyimpan `(0, 0, 1)` $\rightarrow$ warna sRGB/linier `(0,5, 0,5, 1,0)` (biru keunguan khas *normal map*). Jika aset di-bake untuk DirectX (`-Y`) namun dimuat di OpenGL (`+Y`), lekukan tampak terbalik menjadi benjolan. Latihan: hitung vektor normal yang tersimpan pada texel `(0,5, 0,75, 0,933)`.</p>
  <h4>Batas Cakupan</h4><p>Konversi *normal map* ke ruang objek (*object-space*) dibatasi hanya untuk objek statis kaku.</p>
  <h4>Keterkaitan</h4><p>Memerlukan konsistensi tangen MikkTSpace di antara *baker* dan *engine*. Rujukan: Mikkelsen (2008); Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menandai berkas *normal map* sebagai tekstur sRGB sehingga kemiringan permukaan hancur dan tampak terlalu curam/berbelang.</p>
  </details>
  <details>
  <summary><h3>C. Filtering Normal Map dan Masalah Specular Aliasing (Toksvig)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada filtering normal map dan masalah specular aliasing (toksvig).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi munculnya kilau berkedip (*specular shimmering*) pada logam kasar ketika *normal map* diperkecil di kejauhan.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa merata-ratakan vektor normal di mipmap memendekkan panjang vektor ($\|\bar{\mathbf{n}}\| < 1$) dan bagaimana hal itu mengonversi variasi normal ke *roughness*.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang vektor normal rata-rata $\|\bar{\mathbf{n}}\|$; variansi kemiringan $\sigma_n^2$; pemetaan ke roughness efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada metode Toksvig, jika mip normal map memiliki panjang rata-rata memendek karena dua arah normal berlawanan tercampur, *roughness* efektif dinaikkan agar pantulan PBR tetap melebar halus alih-alih berkedip tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pagar kawat bertekstur *normal map* mengilap yang dilihat dari jauh akan berkedip parah bila memakai mip biasa; pemetaan variansi normal ke *roughness* (*specular antialiasing*) menghilangkan kerlipan tersebut. Latihan: hitung panjang rata-rata dua normal satuan yang bersudut $90^\circ$ satu sama lain.</p>
  <h4>Batas Cakupan</h4><p>Teknik penuh LEAN/LEADR mapping dirujuk ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mipmapping (Bab 5) dengan *roughness* PBR (Buku 03). Rujukan: Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi ulang setiap texel mip normal map saat build tanpa menyimpan informasi kehilangan panjang ke dalam peta *roughness*.</p>
  </details>
  <details>
  <summary><h3>D. Parallax Mapping dan Parallax Occlusion Mapping (POM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada parallax mapping dan parallax occlusion mapping (pom).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggeser koordinat UV berdasarkan sudut pandang kamera dan kedalaman *height map* agar celah tampak memiliki volume 3D nyata.</p>
  <h4>Poin bahasan</h4><p>Membandingkan *Simple Parallax*, *Steep Parallax*, dan *Parallax Occlusion Mapping* (ray marching lapisan tinggi + interpolasi linier).</p>
  <h4>Definisi &amp; notasi</h4><p>Arah pandang ruang tangen $\mathbf{v}_{\text{ts}}$; skala tinggi $h_{\text{scale}}$; jumlah lapisan `numLayers`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simple Parallax: $\mathbf{uv}' = \mathbf{uv} - \frac{\mathbf{v}_{\text{ts},xy}}{v_{\text{ts},z}} (h(\mathbf{uv}) \cdot h_{\text{scale}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada POM, shader menelusuri $8\text{–}32$ lapisan kedalaman (lebih banyak di sudut miring, lebih sedikit di sudut tegak) hingga sinar menembus permukaan *height map*, lalu menginterpolasi titik potongnya. Hasilnya, batu bulat terlihat saling menutupi satu sama lain. Latihan: jelaskan mengapa *silhouette* tepi objek datar tetap lurus pada POM.</p>
  <h4>Batas Cakupan</h4><p>Teknik *silhouette clipping* khusus untuk sudut pandang ekstrem di luar fokus dasar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 10.A menuju pergeseran geometri sejati Subbab 10.E. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `v_ts.z` tanpa pembatas minimum (*limit/offset*) sehingga koordinat UV melesat jauh saat permukaan dilihat hampir sejajar.</p>
  </details>
  <details>
  <summary><h3>E. Displacement Mapping dan Tessellation</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada displacement mapping dan tessellation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggeser posisi simpul geometri sebenarnya sepanjang arah normal berdasarkan nilai *height map*.</p>
  <h4>Poin bahasan</h4><p>Menimbang ketepatan siluet dan bayangan mandiri *displacement* terhadap lonjakan jumlah segitiga GPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi baru $\mathbf{p}' = \mathbf{p} + \mathbf{n} \cdot h(\mathbf{uv}) \cdot s$; faktor *tessellation* adaptif berbasis jarak kamera.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penggunaan `tessellation` memecah segitiga kasar menjadi grid rapat di dekat kamera sebelum digeser di tahap evaluasi domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari normal/POM, *displacement mapping* benar-benar mengubah siluet tebing berbatu dan melemparkan bayangan tajam dari setiap tonjolan batu ke lantai di bawahnya. Latihan: bandingkan jumlah segitiga yang dibutuhkan antara *normal map* dan *displacement* pada lantai selebar $10 \times 10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Pipa geometri *Mesh Shaders / Nanite* dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup blok modifikasi permukaan (Bab 10) dan membuka metode bebas-UV di Bab 11. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan *displacement map* pada mesh bersegitiga sangat besar tanpa *tessellation* sehingga permukaan tampak bergerigi kasar dan retak di tepi.</p>
  </details>
  <details>
  <summary><h3>F. Rekonstruksi Kanal Z dan Konversi Ruang Normal Map</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada penyimpanan 2 kanal hemat memori dan pemulihan komponen kedalaman normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memulihkan komponen $n_z$ dari tekstur normal map dua kanal (`BC5`/`RG`) secara akurat dan aman secara numerik.</p>
  <h4>Poin bahasan</h4><p>Sifat normal satuan ruang tangen ($n_z \ge 0$); penjaga nilai akar negatif; konversi OpenGL `+Y` vs DirectX `-Y`.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen terdekode $n_x, n_y \in [-1, 1]$; panjang kuadrat $r^2 = n_x^2 + n_y^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$n_z = \sqrt{\max(0, 1 - (n_x^2 + n_y^2))}$. Untuk beralih antar standar OpenGL dan DirectX, cukup balik tanda $n_y \leftarrow -n_y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk texel `RG` yang menghasilkan $(n_x, n_y) = (0,6, 0,0)$, diperoleh $n_z = \sqrt{1 - 0,36} = 0,8$. Latihan: hitung $n_z$ ketika $(n_x, n_y) = (0,5, 0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuatan *normal map* *high-to-low poly* di perangkat lunak pahat 3D.</p>
  <h4>Keterkaitan</h4><p>Mendukung kompresi `BC5` (Subbab 7.B) dan ruang tangen MikkTSpace (Subbab 10.B). Rujukan: Mikkelsen (2008).</p>
  <h4>Kesalahan umum</h4><p>Melupakan `max(0, ...)` di dalam `sqrt` sehingga artefak presisi kompresi memicu nilai `NaN` hitam pada piksel miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Proyeksi Triplanar dan Pemetaan Tanpa UV</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi pemetaan tekstur bebas peregangan pada tebing vertikal, medan berbukit (*terrain*), dan geometri prosedural tanpa membuat koordinat UV manual.</p>
  <details>
  <summary><h3>A. Prinsip Proyeksi Triplanar dari Ruang Dunia</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada prinsip proyeksi triplanar dari ruang dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil tiga sampel tekstur 2D sejajar bidang proyeksi XY, YZ, dan ZX lalu memadukannya berdasarkan arah normal permukaan.</p>
  <h4>Poin bahasan</h4><p>Menghitung bobot campuran $\mathbf{w} = (w_x, w_y, w_z)$ yang halus namun tetap tajam di zona transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi dunia $\mathbf{p} = (x,y,z)$; skala ubin $s$; normal dunia $\mathbf{n}$; eksponen ketajaman $p \in [2, 8]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{w}' = |\mathbf{n}|^p$; $\mathbf{w} = \mathbf{w}' / (w'_x + w'_y + w'_z)$; $C = w_x T(s y, s z) + w_y T(s x, s z) + w_z T(s x, s y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dinding vertikal menghadap $+X$ ($\mathbf{n}=(1,0,0)$), bobot $w_x = 1$, sehingga hanya proyeksi `YZ` yang tampak dan tidak ada peregangan vertikal seperti pada proyeksi atas (*planar XZ*). Latihan: hitung bobot untuk $\mathbf{n}=(0,707, 0,707, 0)$ saat $p=1$ vs $p=4$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan untuk medan *voxel/marching cubes* yang berubah dinamis tidak memerlukan *UV unwrap* sama sekali.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan proyeksi parametrik dasar (Subbab 1.C). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai ruang posisi dunia (*world space*) pada objek yang bergerak/berputar sehingga tekstur tampak 'berenang' (*sliding*) melintasi permukaan objek.</p>
  </details>
  <details>
  <summary><h3>B. Normal Mapping pada Proyeksi Triplanar (Whiteout &amp; RNM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada normal mapping pada proyeksi triplanar (whiteout &amp; rnm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan tiga sampel *normal map* dari sumbu X, Y, Z secara benar tanpa meratakan relief permukaan.</p>
  <h4>Poin bahasan</h4><p>Membandingkan pencampuran linier naif (salah arah) terhadap metode *Whiteout blending* dan *Reoriented Normal Mapping*.</p>
  <h4>Definisi &amp; notasi</h4><p>Sampel normal ruang tangen $\mathbf{t}_x, \mathbf{t}_y, \mathbf{t}_z$; normal geometri dunia $\mathbf{n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Whiteout: gabungkan $(t_x.xy + n.zy, t_x.z \cdot n.x)$ sesuai sumbu proyeksi, bobotkan dengan $\mathbf{w}$, lalu normalisasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencampurkan langsung tiga normal dunia dengan penjumlahan biasa dapat menghancurkan orientasi sisi negatif ($-X, -Y, -Z$) dan membuat sisi gua tampak terbalik pencahayaannya. *Whiteout blending* menjaga arah relief akurat dengan biaya ALU rendah. Latihan: sebutkan perbedaan antara *Whiteout* dan *UDN blending*.</p>
  <h4>Batas Cakupan</h4><p>Detail *Reoriented Normal Mapping* (RNM) penuh hanya disinggung sebagai standar tertinggi akurasi sudut.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan proyeksi warna Subbab 11.A untuk material PBR lengkap. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda sumbu normal (`sign(n.x)`) sehingga normal pada tebing menghadap barat tampak berlawanan arah dengan tebing timur.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Komputasi 3× Sampling dan Optimasi Triplanar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada biaya komputasi 3× sampling dan optimasi triplanar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan lonjakan bandwidth memori karena triplanar membaca tekstur tiga kali lipat lebih banyak per piksel.</p>
  <h4>Poin bahasan</h4><p>Menerapkan percabangan dinamis (lewati sampel jika $w_i < \epsilon$) serta *stochastic/biplanar mapping* (Quilez).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang pemangkasan bobot $\epsilon \approx 0,01$; *biplanar mapping* (hanya proyeksi 2 sumbu terkuat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan sampel: pada permukaan datar atas, $w_y \approx 1,0$ sehingga cabang sumbu X dan Z dapat dilewati seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi jumlah sampel dari 3 ke 2 (*biplanar*) memangkas $33\%$ bandwidth pembacaan tekstur pada setiap piksel permukaan melengkung sambil tetap menyamarkan transisi sudut secara meyakinkan. Latihan: hitung penghematan pembacaan tekstur bila satu material PBR memuat 4 peta (*albedo, normal, roughness, AO*).</p>
  <h4>Batas Cakupan</h4><p>Optimasi penggunaan register di GLSL/HLSL dicakup di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan biaya bandwidth Bab 6.E dengan pilihan desain *shader*. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan triplanar pada seluruh aset arsitektur kotak sederhana yang sebenarnya sangat mudah diberi UV standar.</p>
  </details>
  <details>
  <summary><h3>D. Texture Splatting untuk Terrain Multi-Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada texture splatting untuk terrain multi-lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencampurkan beberapa material alam (rumput, tanah, batu, pasir) di atas medan luas memakai peta bobot (*splatmap*).</p>
  <h4>Poin bahasan</h4><p>Menyusun bobot campuran ternormalisasi dan meningkatkan ketajaman tepi dengan *height-based blending*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur kontrol `RGBA` (*splatmap*) menyimpan 4 bobot material; tinggi mikro $h_k$ tiap material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bobot *height-blend*: $w'_k = \max(0, w_k + h_k - \max_j(w_j + h_j) + \delta)$ (dengan parameter kontras $\delta$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pencampuran linear polos antara batu dan pasir membuat pasir terlihat transparan buram di atas batu; *height-blending* menumpuk pasir terlebih dahulu di celah-celah rendah batu sehingga terlihat sangat realistis. Latihan: mengapa `splatmap` 4 kanal lebih hemat dibanding 4 tekstur grayscale terpisah?</p>
  <h4>Batas Cakupan</h4><p>Sistem *virtual terrain texturing* untuk peta dunia terbuka besar disinggung di Subbab 7.E.</p>
  <h4>Keterkaitan</h4><p>Memadukan triplanar tebing curam dengan ubin datar rumput (*terrain shading*). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jumlah bobot *splatmap* tidak sama dengan $1,0$ sehingga muncul zona hitam gelap atau terlalu terang.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Pemetaan Tanpa UV dan Kapan Kembali ke UV</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada keterbatasan pemetaan tanpa uv dan kapan kembali ke uv.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara objektif apakah sebuah aset sebaiknya memakai triplanar, *splatmap*, atau *UV unwrap* tradisional.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kualitas detail unik (karakter, logo, goresan tepi spesifik) vs kemudahan produksi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Aset organik berdetail unik (wajah, kendaraan) vs aset alami modular/berulang (tebing, batu besar, jalan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah praktis: pakai UV untuk aset unik/berperan utama; pakai triplanar/splatmap untuk medan luas dan geometri prosedural.</p>
  <h4>Contoh &amp; latihan</h4><p>Logo perusahaan atau tato karakter tidak bisa digambarkan secara presisi dengan triplanar karena proyeksi sumbu saling bertumpuk di sudut miring. Latihan: pilih metode pemetaan terbaik untuk (a) dinding gua prosedural, (b) helm astronot, dan (c) lantai tanah hutan.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok bebas-UV sebelum memasuki pengemasan *Texture Atlas* &amp; *Array* (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan kembali keputusan produksi dari Bab 8 dan Bab 11. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai proyeksi triplanar untuk membungkus karakter animasi yang bergerak melengkung sehingga tekstur tergelincir saat sendi ditekuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Texture Atlas, Texture Array, dan Bindless Textures</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pengelompokan ratusan tekstur ke satu ikatan memori agar mengurangi pergantian state GPU (*draw call batching*).</p>
  <details>
  <summary><h3>A. Texture Atlas dan Pengurangan Draw Call</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada texture atlas dan pengurangan draw call.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan banyak gambar kecil ke dalam satu kanvas besar untuk digambar dalam satu kali *draw call*.</p>
  <h4>Poin bahasan</h4><p>Menyusun pemetaan sub-persegi panjang $(x,y,w,h)$ ke koordinat UV ter-normalisasi beserta pencegahan *bleeding*.</p>
  <h4>Definisi &amp; notasi</h4><p>Sub-rect `(u0, v0, du, dv)`; ukuran atlas `W×H`; masalah *wrapping* internal (mode `Repeat` tidak bekerja langsung di dalam atlas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi UV: $u_{\text{atlas}} = u_0 + u \cdot du$, $v_{\text{atlas}} = v_0 + v \cdot dv$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyatukan 64 ikon antarmuka $64 \times 64$ ke dalam satu atlas $512 \times 512$ memangkas 64 *draw call* menjadi hanya 1 *draw call*. Latihan: sebutkan kendala utama jika salah satu ubin di dalam atlas harus berulang (`repeat`) di permukaan dinding.</p>
  <h4>Batas Cakupan</h4><p>Aturan margin *padding* mipmap sudah dibuktikan pada Subbab 3.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap *Texture Array* pada Subbab 12.B. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `Repeat` shader tanpa fungsi `fract()` manual saat mengambil ubin di dalam *texture atlas* sehingga ubin tetangga ikut tampil.</p>
  </details>
  <details>
  <summary><h3>B. Texture2DArray dan Keunggulan Filtering Murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada texture2darray dan keunggulan filtering murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menumpuk puluhan tekstur beresolusi sama sebagai irisan lapisan (`slice`) terpisah tanpa risiko *bleeding* antar-ubin.</p>
  <h4>Poin bahasan</h4><p>Membandingkan keleluasaan `Repeat` dan mipmapping penuh tiap irisan pada `Texture2DArray` terhadap keterbatasan *atlas*.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat tiga komponen `(u, v, sliceIndex)`; syarat seluruh irisan memiliki dimensi dan format blok identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan irisan dilakukan secara diskrit (tanpa interpolasi antar `slice`), sedangkan `u,v` menikmati mipmap serta `Repeat`/`AF` perangkat keras penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 16 material medan (rumput, salju, batu, aspal) beresolusi $1024 \times 1024$ sangat ideal ditaruh di satu `Texture2DArray` agar setiap lapisan bebas diulang tanpa perlu *padding* manual. Latihan: sebutkan satu kekurangan *Texture2DArray* bila ukuran aset sangat bervariasi (misal ikon $32^2$ dan tembok $2048^2$).</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan batas maksimum jumlah *array layers* bergantung pada kapabilitas GPU.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan keterbatasan Subbab 12.A. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan satu tekstur kecil $64 \times 64$ ke *array* beresolusi $2048 \times 2048$ yang membuang memori lebih dari $1.000\times$ lipat.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Bindless Textures dan Descriptor Indexing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada konsep bindless textures dan descriptor indexing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan batas slot ikatan tekstur tetap di API grafis modern (Vulkan/DX12/OpenGL ARB) melalui array indeks deskriptor raksasa.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan keuntungan *bindless* bagi *material batching* dan *mega-scene* dengan ribuan tekstur berdimensi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks tekstur 32-bit per material; tabel deskriptor (*descriptor heap*); *non-uniform indexing* di shader.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengambilan tekstur langsung melalui ID material: `sample(textures[nonuniformEXT(texID)], uv)`.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan *bindless textures*, seluruh pemandangan kota berisi ribuan papan reklame beraneka ukuran dapat digambar dalam satu perintah *indirect draw* tanpa perlu *atlas* maupun *array* berukuran seragam. Latihan: mengapa kualifikasi `nonuniformEXT` wajib saat `texID` berbeda antar piksel dalam satu quad GPU?</p>
  <h4>Batas Cakupan</h4><p>Implementasi *descriptor set* Vulkan/DX12 dibahas khusus pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup evolusi manajemen koleksi tekstur dari *Atlas* hingga *Bindless*. Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai `texID` dinamis di dalam loop tanpa menandainya *non-uniform* sehingga menyebabkan artefak korupsi warna di sebagian GPU.</p>
  </details>
  <details>
  <summary><h3>D. Packing Kanal Grayscale (ORM / Mask Map)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada packing kanal grayscale (orm / mask map).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan beberapa peta satu kanal ke dalam satu berkas tekstur RGBA untuk memangkas pembacaan tekstur dan VRAM.</p>
  <h4>Poin bahasan</h4><p>Memetakan konvensi kanal industri: `R = Ambient Occlusion`, `G = Roughness`, `B = Metallic` (ORM) serta opsi `A = Height/Mask`.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur `ORM` (linear); kompresi BC1/BC7/ASTC; penghematan 3 pembacaan tekstur menjadi cukup 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penurunan *texture fetch* sebesar $66\%$ (dari 3 sampel menjadi 1 sampel) sekaligus penghematan deskriptor slot.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih mengikat tiga berkas terpisah (`ao.png`, `rough.png`, `metal.png`), penggabungan ke `orm.dds` membuat GPU mengambil ketiganya dalam satu transaksi cache. Latihan: mengapa kanal `Roughness` sering ditempatkan di saluran **Green (G)** pada format BC1/DXT1?</p>
  <h4>Batas Cakupan</h4><p>Pemisahan `metallic` dan `roughness` secara matematis di PBR sudah dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efisiensi memori (Bab 7) dengan material produksi. Rujukan: Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menandai tekstur gabungan `ORM` sebagai format warna `sRGB` sehingga nilai `roughness` dan `metallic` terdistorsi oleh kurva gamma.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Memilih Atlas vs Array vs Bindless</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada strategi memilih atlas vs array vs bindless.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pola pengelompokan tekstur paling tepat untuk target platform spesifik.</p>
  <h4>Poin bahasan</h4><p>Menimbang fleksibilitas ukuran, dukungan *wrapping*, risiko *bleeding*, dan kompatibilitas API grafis (WebGL vs Vulkan/DX12).</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan arsitektur: Atlas (UI/Sprite 2D), Array (Terrain/Tiling), Bindless (Desktop/Console modern AAA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target WebGL/OpenGL ES lama umumnya tidak mendukung *bindless*, sehingga mengandalkan kombinasi *Atlas* dan *Texture2DArray*.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim indie lintas platform (PC + Mobile + Web) paling aman memakai *Atlas* untuk UI dan `Texture2DArray` untuk ubin medan, sedangkan mesin AA/AAA PC memakai *Bindless*. Latihan: rancang strategi tekstur untuk gim balapan lintas negara.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok manajemen koleksi tekstur sebelum memasuki tekstur prosedural Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bahasan Bab 7 dan Bab 12. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai arsitektur *bindless* penuh tanpa *fallback* untuk proyek yang menargetkan browser mobile lama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Tekstur Prosedural dan Fungsi Noise Koheren</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembangkitan detail permukaan secara matematis di waktu jalan atau pra-komputasi menggunakan fungsi *value/gradient noise*, *fBM*, dan *Worley/Voronoi*.</p>
  <details>
  <summary><h3>A. Value Noise vs Gradient (Perlin) Noise</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada value noise vs gradient (perlin) noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan kualitas visual antara interpolasi angka acak skalar vs interpolasi gradien vektor acak di sudut kisi.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan keunggulan *Improved Perlin Noise* (Perlin 2002) dengan kurva *fade* orde lima untuk menghilangkan lipatan garis kisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kisi bilangan bulat; fraksi $(f_x, f_y)$; fungsi penghalus kubik $3t^2-2t^3$ vs kuintik $6t^5-15t^4+10t^3$; vektor gradien sudut $\mathbf{g}_{ij}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perlin 2002 fade: $u(t) = 6t^5 - 15t^4 + 10t^3$ (memiliki turunan ke-1 dan ke-2 bernilai nol di $t=0$ dan $t=1$).</p>
  <h4>Contoh &amp; latihan</h4><p>*Value noise* sering tampak sedikit bergumpal kotak (*blocky*), sedangkan *Perlin/Simplex noise* menghasilkan bukit dan awan jauh lebih organik dengan turunan mulus di perbatasan sel. Latihan: verifikasi bahwa $u'(0)=0$ dan $u''(0)=0$ pada kurva kuintik Perlin.</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas $O(2^n)$ vs Simplex noise $O(n^2)$ dibatasi pada konsep inti.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan baku fraktal fBM pada Subbab 13.C. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan turunan *noise* berbasis kurva kubik lama untuk *bump/normal map* sehingga terlihat garis kotak samar di tiap batas integer.</p>
  </details>
  <details>
  <summary><h3>B. Simplex Noise dan Pengurangan Artefak Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada simplex noise dan pengurangan artefak sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki kelemahan orientasi sumbu kisi persegi Perlin serta menurunkan biaya komputasi di dimensi tinggi (3D/4D).</p>
  <h4>Poin bahasan</h4><p>Membandingkan jumlah sudut interpolasi hiperkubus ($2^n$) terhadap simpleks ($n+1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sel segitiga (2D) dan tetrahedron (3D); jumlah sudut: 2D butuh 3 titik (vs 4), 3D butuh 4 titik (vs 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dimensi $n$, Simplex noise menggunakan $n+1$ sudut dengan kernel atenuasi radial bulat yang bebas arah sumbu dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada animasi asap 3D berbasis waktu (noise 4D), Perlin klasik menuntut $16$ sudut evaluasi per sampel sedangkan Simplex cukup $5$ sudut—jauh lebih cepat dan bebas pita vertikal-horizontal. Latihan: sebutkan mengapa versi `OpenSimplex` atau `Simplex2` dikembangkan di proyek sumber terbuka.</p>
  <h4>Batas Cakupan</h4><p>Detail paten historis yang telah kedaluwarsa tidak diuraikan panjang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 13.A. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih fungsi `hash` trigonometri `sin(dot(...))` sederhana di shader mobile yang memicu artefak pita presisi buruk saat koordinat besar.</p>
  </details>
  <details>
  <summary><h3>C. Fractional Brownian Motion (fBM) dan Turbulence</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada fractional brownian motion (fbm) dan turbulence.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menumpuk beberapa lapis *noise* (*octaves*) pada frekuensi naik dan amplitudo turun untuk membentuk tekstur awan, batu, dan marmer.</p>
  <h4>Poin bahasan</h4><p>Mengatur parameter *octaves*, *lacunarity* (pengali frekuensi), dan *persistence/gain* (pengali amplitudo).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah oktaf $K$; *lacunarity* $L \approx 2,0$; *gain/persistence* $G \approx 0,5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{\text{fBM}}(\mathbf{p}) = \sum_{k=0}^{K-1} G^k\,\mathrm{noise}(L^k \mathbf{p})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 4 oktaf ($L=2, G=0,5$), kontribusi oktaf terakhir hanya $12,5\%$ amplitudo tetapi menyumbang detail halus tajam pada permukaan batu. Untuk efek asap bergelombang (*turbulence*), gunakan `abs(noise)`. Latihan: hitung batas atas teoritis jumlah amplitudo tak terhingga untuk $G=0,5$ dan $G=0,6$.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian *aliasing* frekuensi tinggi fBM pada jarak jauh dibahas melalui *clamping octaves* di Subbab 13.E.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 13.A–13.B. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 10 oktaf fBM pada objek jauh sehingga detail frekuensi tertinggi berubah menjadi *shimmering noise* acak.</p>
  </details>
  <details>
  <summary><h3>D. Worley / Cellular (Voronoi) Noise</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada worley / cellular (voronoi) noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk pola seluler organik seperti sisik reptil, retakan tanah kering, buih air, dan batu kerikil.</p>
  <h4>Poin bahasan</h4><p>Menghitung jarak ke titik fitur acak terdekat $F_1$ dan kedua terdekat $F_2$ di dalam sel tetangga $3 \times 3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik fitur acak per sel $\mathbf{c}_{ij}$; jarak Euclidean $d_1, d_2$; kombinasi pola $F_1$, $F_2$, atau $F_2 - F_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Garis retakan tajam terbentuk pada lokasi di mana $F_2 - F_1 \approx 0$ (batas sel Voronoi).</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan nilai $F_1$ menghasilkan kubah membulat seperti kerikil atau gelembung, sedangkan `smoothstep(0, 0.08, F2 - F1)` menghasilkan jaringan retakan lumpur kering yang tajam. Latihan: sebutkan perbedaan hasil memakai jarak Euclidean vs Manhattan pada pola sel.</p>
  <h4>Batas Cakupan</h4><p>Varian 3D (*27 sel tetangga*) umumnya dipra-hitung ke tekstur 3D untuk efek awan volumetrik real-time.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pustaka pola prosedural Bab 13. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa sel tempat titik berada tanpa mengecek 8 sel tetangga sehingga muncul garis potong kotak patah di tepi setiap sel.</p>
  </details>
  <details>
  <summary><h3>E. Anti-Aliasing Tekstur Prosedural dan Domain Warping</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada anti-aliasing tekstur prosedural dan domain warping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat pola prosedural tetap bebas derau saat menjauh sekaligus menambah kekayaan bentuk melalui distorsi koordinat.</p>
  <h4>Poin bahasan</h4><p>Menggunakan teknik *domain warping* $\mathbf{p}' = \mathbf{p} + w\,\text{fBM}(\mathbf{p})$ serta meredam oktaf frekuensi tinggi berdasarkan lebar jejak piksel (`fwidth`).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan distorsi $w$; lebar jejak layar $d = \|\mathbf{g}_{uv}\|$; *smooth frequency clamp*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bobot oktaf ke-$k$: `fade = 1.0 - smoothstep(0.2, 0.5, freq_k * d)` sehingga frekuensi melebihi batas Nyquist memudar mulus ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekstur kayu atau marmer, membelokkan koordinat masuk memakai fBM kedua (*domain warping*) menciptakan pusaran urat yang jauh lebih alami daripada pita gelombang sinus lurus. Latihan: jelaskan mengapa *mipmapping* perangkat keras tidak otomatis melindungi tekstur prosedural murni.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan peta prosedural *offline* (Substance Designer) disinggung sebagai alternatif efisien.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan prosedural dan menghubungkan kembali ke Nyquist Bab 4. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan oktaf berfrekuensi sangat tinggi dievaluasi penuh di cakrawala sehingga menghasilkan kerlipan bintik semut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tekstur Ruang Warna, Presisi, dan Look-Up Tables (LUT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti peran tekstur sebagai media penyimpanan data non-warna (linier, HDR, tabel fungsi) yang menuntut disiplin presisi dan ruang warna ketat.</p>
  <details>
  <summary><h3>A. Tekstur Warna (sRGB) vs Tekstur Data (Linier)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada tekstur warna (srgb) vs tekstur data (linier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan fisik akibat GPU melakukan *gamma decode* pada peta data yang tidak seharusnya.</p>
  <h4>Poin bahasan</h4><p>Mengklasifikasikan seluruh peta PBR: Albedo/Emisi (sRGB) vs Normal/Roughness/Metallic/AO/Height/Mask (Linier).</p>
  <h4>Definisi &amp; notasi</h4><p>Format `SRGB8_ALPHA8` vs `RGBA8_UNORM`; transformasi otomatis *hardware decode* saat sampling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hanya tekstur persepsi warna manusia yang disimpan ter-enkode gamma sRGB; seluruh vektor dan koefisien matematis wajib linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peta `roughness = 0,5` keliru ditandai sRGB, GPU akan membaca $0,5^{2,2} \approx 0,217$, membuat permukaan plastik buram mendadak terlihat mengilap seperti kaca. Latihan: periksa tabel 6 jenis peta PBR dan tentukan tanda ruang warnanya.</p>
  <h4>Batas Cakupan</h4><p>Alur *tone mapping* akhir dan ACES tetap dibahas tuntas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi dari Bab 5 (mipmap linier) dan Bab 10 (normal map). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan gambar *normal map* dalam mode sRGB di editor aset sehingga sumbu X/Y mengalami pergeseran tajam.</p>
  </details>
  <details>
  <summary><h3>B. Presisi Format Tekstur: UNORM, SNORM, Half-Float, dan Float32</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada presisi format tekstur: unorm, snorm, half-float, dan float32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe penyimpanan angka per kanal untuk menjaga keseimbangan antara rentang dinamis, akurasi, dan bandwidth.</p>
  <h4>Poin bahasan</h4><p>Membandingkan kapasitas bit `RGBA8` (256 tingkat/kanal), `R11G11B10F` (HDR ringan), `RGBA16F` (presisi sedang), dan `RGBA32F` (penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang `UNORM` $[0,1]$; `SNORM` $[-1,1]$; `FP16` (~3 desimal, maks `65504`); `FP32` (~7 desimal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penggunaan memori: `RGBA8` (4 B/texel), `RGBA16F` (8 B/texel), `RGBA32F` (16 B/texel).</p>
  <h4>Contoh &amp; latihan</h4><p>Peta tinggi (*height map*) `8-bit` hanya punya 256 tangga nilai sehingga lereng landai tampak berundak (*banding/stair-stepping*); menaikkan ke `R16_UNORM` memberi 65.536 tingkat halus. Latihan: pilih format paling hemat untuk *color grading LUT* dan *variance shadow map*.</p>
  <h4>Batas Cakupan</h4><p>Format HDR *environment map* `.hdr`/`.exr` sudah diulas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keputusan kompresi blok Bab 7. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan format `RGBA8` untuk menyimpan *height map* displacement berskala besar sehingga permukaan pegunungan tampak seperti terasering.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Banding melalui Dithering</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada pencegahan banding melalui dithering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyembunyikan tangga warna diskrit pada gradien halus (langit senja, bayangan lembut) tanpa menggandakan ukuran bit tekstur.</p>
  <h4>Poin bahasan</h4><p>Menambahkan derau tipis beramplitudo kecil ($\pm 0,5/255$) pada sinyal linier sebelum kuantisasi 8-bit akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Derau putih vs *Blue Noise* / *Interleaved Gradient Noise*; kuantisasi `255` tingkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>$c_q = \mathrm{floor}(255 c + 0,5 + \text{noise})$ dengan $\text{noise} \in [-0,5, +0,5]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan *blue noise dithering* pada gradien langit gelap membuat pita-pita kontur 8-bit lenyap seketika di mata manusia tanpa menaikkan bandwidth memori tampilan. Latihan: jelaskan mengapa *blue noise* tampak lebih halus daripada *white noise* acak murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas *ordered dithering* artistik bergaya retro 1-bit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 14.B pada tahap penyimpanan dan tampilan akhir. Rujukan: Akenine-Möller et al. (2018), Bab 23.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan amplitudo *dithering* terlalu besar sehingga layar justru terlihat kotor berpasir.</p>
  </details>
  <details>
  <summary><h3>D. Color Grading Look-Up Table (3D LUT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada color grading look-up table (3d lut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi warna sinematik kompleks dalam satu kali pembacaan tekstur 3D cepat.</p>
  <h4>Poin bahasan</h4><p>Memetakan warna masukan `(R, G, B)` langsung sebagai koordinat `(u, v, w)` pada kubus LUT $32^3$ atau $64^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur 3D `32×32×32` (disimpan juga sebagai strip 2D `1024×32`); koreksi offset setengah texel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinat sampel: $\mathbf{uvw} = \mathbf{c} \cdot \frac{N-1}{N} + \frac{0,5}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyesuaikan offset `(N-1)/N + 0.5/N` menjamin warna hitam `(0,0,0)` membaca tepat pusat texel sudut pertama dan putih `(1,1,1)` membaca tepat pusat sudut terakhir. Latihan: hitung skala dan bias koordinat untuk LUT $32^3$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan LUT untuk *BRDF Integration* telah dijelaskan khusus pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tekstur 3D (Subbab 1.D) dengan pemrosesan warna. Rujukan: Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membaca 3D LUT tanpa koreksi setengah texel sehingga warna hitam pekat sedikit terangkat menjadi abu-abu gelap.</p>
  </details>
  <details>
  <summary><h3>E. Tekstur Vektor Aliran (Flow Maps) dan Distorsi Animasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada tekstur vektor aliran (flow maps) dan distorsi animasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tekstur 2D untuk menyimpan arah dan kecepatan gerakan permukaan cair seperti sungai atau lava.</p>
  <h4>Poin bahasan</h4><p>Menerapkan *dual-phase blending* agar pola tekstur yang ditarik sepanjang vektor kecepatan tidak semakin melar hancur.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor kecepatan $\mathbf{v} = 2 \cdot T_{\text{flow}}.rg - 1$; dua fase waktu $p_0 = \mathrm{fract}(t)$ dan $p_1 = \mathrm{fract}(t + 0,5)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bobot segitiga: $w = |1 - 2 p_0|$; warna akhir $= \mathrm{mix}(T(\mathbf{uv} - p_0 \mathbf{v}), T(\mathbf{uv} - p_1 \mathbf{v}), w)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mencampur dua fase yang berbeda setengah siklus, saat satu lapisan mulai meregang jauh, lapisan kedua mengambil alih dengan kondisi bersih segar secara tak kasatmata. Latihan: sebutkan syarat mode wrapping agar *flow map* bekerja mulus.</p>
  <h4>Batas Cakupan</h4><p>Simulasi dinamika fluida penuh berada di luar lingkup pemetaan tekstur.</p>
  <h4>Keterkaitan</h4><p>Menutup blok tekstur data non-warna (Bab 14). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan format tekstur sRGB untuk *flow map* sehingga arus air berbelok miring ke arah positif semua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Render-to-Texture (RTT) dan Pemanfaatan Framebuffer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara GPU mengubah hasil gambarnya sendiri menjadi tekstur aktif yang dapat dibaca ulang untuk refleksi cermin, portal, dan efek pasca-proses.</p>
  <details>
  <summary><h3>A. Arsitektur Framebuffer Object (FBO) / Render Target</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada arsitektur framebuffer object (fbo) / render target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengalihkan keluaran rasterisasi dari layar monitor menuju tekstur `RGBA16F` atau `D32F` di memori GPU.</p>
  <h4>Poin bahasan</h4><p>Memahami lampiran (*attachments*) warna, kedalaman, dan stensil serta status kelengkapan framebuffer.</p>
  <h4>Definisi &amp; notasi</h4><p>Render target; `color attachment 0..N`; `depth attachment`; batas ukuran *viewport* render target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pipeline dua lintasan: Pass 1 (gambar adegan ke tekstur `RTT`) $\rightarrow$ Pass 2 (baca `RTT` pada layar utama).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kamera pengawas CCTV di dalam gim merender sudut pandangnya ke tekstur `512×512`, lalu tekstur itu dipasang ke layar monitor 3D di meja keamanan. Latihan: sebutkan konsekuensi lupa memanggil ulang `glViewport` saat kembali ke layar utama.</p>
  <h4>Batas Cakupan</h4><p>Rincian API perintah pembuatan FBO di OpenGL/Vulkan dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teknis bagi refleksi planar (Subbab 15.B) dan *ping-pong post-processing* (Subbab 15.C). Rujukan: Akenine-Möller et al. (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membaca dan menulis ke objek tekstur yang **sama persis** secara bersamaan dalam satu *draw call* (*feedback loop* tak terdefinisi).</p>
  </details>
  <details>
  <summary><h3>B. Refleksi Planar dan Kamera Portal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada refleksi planar dan kamera portal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menciptakan pantulan air datar atau cermin nyata dengan merender ulang adegan dari kamera cermin yang dipantulkan.</p>
  <h4>Poin bahasan</h4><p>Menyusun bidang *clipping* miring (*oblique near-plane*) agar objek di belakang cermin tidak ikut masuk ke tekstur pantulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks refleksi terhadap bidang cermin; *oblique clip plane*; proyeksi koordinat layar *screen-space UV*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekstur pantulan disampel menggunakan koordinat layar `(gl_FragCoord.xy / screenSize)` (dengan pembalikan sumbu sesuai orientasi cermin).</p>
  <h4>Contoh &amp; latihan</h4><p>Merender pantulan cermin setengah resolusi layar memangkas $75\%$ biaya *fill-rate* sambil tetap tampil meyakinkan setelah diberi sedikit riak *normal map* air. Latihan: mengapa objek yang berada di belakang permukaan cermin wajib di-*clip*?</p>
  <h4>Batas Cakupan</h4><p>Alternatif pantulan SSR dan cubemap lokal sudah dibahas tuntas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 15.A. Rujukan: Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan cermin itu sendiri digambar pada Pass 1 sehingga menutupi kamera pantul dengan warna hitam atau abu-abu.</p>
  </details>
  <details>
  <summary><h3>C. Ping-Pong Buffering untuk Filter Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada ping-pong buffering untuk filter terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan efek *blur* beradius besar atau penyaringan iteratif dengan menukar dua render target secara bergantian.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan penghematan operasi kernel terpisah 2D ($K^2$) menjadi dua lintasan 1D ($2K$).</p>
  <h4>Definisi &amp; notasi</h4><p>Target `RTT_A` dan `RTT_B`; lintasan horizontal (`A -> B`), lintasan vertikal (`B -> A`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk radius kernel $K=15$: 2D langsung butuh $225$ sampel/piksel, sedangkan terpisah butuh hanya $15 + 15 = 30$ sampel/piksel ($7,5\times$ lebih cepat).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mengulang *ping-pong* `A <-> B` sebanyak 3 kali menggunakan filter *downsample*, radius sebaran cahaya halus dapat meluas ke ratusan piksel dalam sepersekian milidetik. Latihan: hitung rasio penghematan untuk kernel $K=21$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan khusus *bloom* fisik HDR dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik RTT dasar Subbab 15.A. Rujukan: Akenine-Möller et al. (2018), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan sepuluh tekstur target baru terpisah padahal cukup dua buffer *ping-pong* yang dipakai ulang bergantian.</p>
  </details>
  <details>
  <summary><h3>D. Mipmap Generation pada Render Target Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada mipmap generation pada render target dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun rantai mipmap ulang setiap frame untuk pantulan lantai kabur atau piramida kedalaman Hi-Z.</p>
  <h4>Poin bahasan</h4><p>Membandingkan fungsi otomatis driver (`generateMipmap`) terhadap *compute shader downsample* kustom.</p>
  <h4>Definisi &amp; notasi</h4><p>Piramida *Hierarchical-Z* (`min/max depth`); *downsample* warna HDR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Hi-Z *occlusion culling*, setiap tingkat mip menyimpan nilai **maksimum** (terjauh) dari 4 piksel di bawahnya, bukan nilai rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menggunakan *render target* berwarna untuk refleksi air beriak, menghasilkan mipmap memungkinkan shader mengambil tekstur lebih buram di bagian air keruh secara instan. Latihan: jelaskan mengapa *max depth* wajib dipakai (bukan *average*) pada *Hi-Z culling*.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur GPU *compute shader* untuk *downsample* dibahas pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan piramida mipmap (Bab 5) dengan RTT dinamis. Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira driver otomatis membuat ulang mipmap tiap kali sebuah *render target* selesai ditulis.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran Memori dan Manajemen Siklus Hidup Render Target</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada anggaran memori dan manajemen siklus hidup render target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pemborosan VRAM akibat terlalu banyak tekstur *off-screen* resolusi penuh yang dibiarkan hidup sepanjang frame.</p>
  <h4>Poin bahasan</h4><p>Menerapkan konsep *transient resource aliasing* (memakai ulang blok memori yang sama untuk target yang tidak hidup bersamaan).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran target `RGBA16F` $1920 \times 1080$ ($\approx 16,6\text{ MB}$); waktu hidup (*lifetime*) per *pass* di *Render Graph*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika target *bloom* hanya aktif sesudah tahap *lighting*, memorinya dapat menumpang di blok fisik target *G-Buffer* atau *SSAO* yang sudah selesai dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin modern seperti UE5 dan Frostbite menggunakan *Frame/Render Graph* otomatis untuk meminimalkan puncak penggunaan VRAM hingga $40\%\text{–}60\%$. Latihan: hitung total VRAM 4 render target `RGBA16F` pada resolusi `3840×2160` (4K).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan membuka teknik proyeksi khusus (*Decals*, *Sprites*) di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan anggaran memori Bab 7 dengan struktur pipeline. Rujukan: Akenine-Möller et al. (2018), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan ulang ukuran *render target* setiap frame di dalam loop gambar sehingga menyebabkan GPU stall parah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Decals, Sprite Sheets, dan Teknik Pemetaan Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan tekstur khusus pada permainan dan visualisasi interaktif: stiker lubang peluru (*decals*), animasi *flipbook*, dan tekstur animasi kerumunan.</p>
  <details>
  <summary><h3>A. Projected Decals (Deferred Decals)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada projected decals (deferred decals).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempelkan noda darah, jejak ban, atau poster ke permukaan tak beraturan tanpa memotong ulang geometri dasar.</p>
  <h4>Poin bahasan</h4><p>Merekontruksi posisi dunia piksel dari *depth buffer* lalu memproyeksikannya ke dalam kotak pembatas (*OBB*) *decal*.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks invers *view-projection* $\mathbf{M}_{vp}^{-1}$; matriks lokal kotak decal $\mathbf{M}_{\text{decal}}^{-1}$; koordinat lokal `[-0.5, 0.5]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinat UV decal: `uv = localPos.xz + 0.5` (membuang fragmen di luar `[-0.5, 0.5]^3`).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak *decal* yang ditempatkan menyentuh sudut dinding dan lantai secara otomatis memproyeksikan grafiti mengikuti patahan sudut tanpa celah mengambang. Latihan: sebutkan mengapa *normal angle fade* diperlukan agar stiker tidak memanjang di sisi samping kotak.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi G-Buffer pada *deferred pipeline* dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan *projective texturing* Subbab 2.C. Rujukan: Akenine-Möller et al. (2018), Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan *decal* memproyeksi ke dinding sangat miring tanpa memudarkan opasitas berdasarkan `dot(surfaceNormal, decalForward)`.</p>
  </details>
  <details>
  <summary><h3>B. Flipbook / Sprite Sheet Animation</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada flipbook / sprite sheet animation.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutar urutan frame animasi ledakan, api, atau asap dari satu grid tekstur 2D statis.</p>
  <h4>Poin bahasan</h4><p>Menghitung indeks frame $(c, r)$ berdasarkan waktu serta mencampur antar dua frame berdekatan (*motion blend*).</p>
  <h4>Definisi &amp; notasi</h4><p>Grid `cols × rows`; indeks integer $f = \lfloor t \cdot \text{fps} \rfloor \bmod N$; fraksi antar-frame $\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom $c = f \bmod \text{cols}$, baris $r = \lfloor f / \text{cols} \rfloor$; UV lokal dipetakan ke kotak sel tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta ledakan $8 \times 8$ (`64 frame`) yang diputar pada `30 fps` selesai dalam $\approx 2,13$ detik. Dengan tambahan *optical flow* atau interpolasi dua frame, `15 fps` tetap tampak halus seperti `60 fps`. Latihan: hitung $(c, r)$ untuk frame indeks $19$ pada grid $8 \times 8$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan `Texture2DArray` menghilangkan risiko *bleeding* antar sel flipbook (Subbab 12.B).</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi *Texture Atlas* (Subbab 12.A). Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Tidak membatasi koordinat lokal ke margin `0,5 px` di dalam sel sehingga muncul kilatan tepi gambar ledakan frame sebelah.</p>
  </details>
  <details>
  <summary><h3>C. Vertex Animation Textures (VAT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada vertex animation textures (vat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan animasi tulang (*skinning*) atau simulasi kain/air ke dalam tekstur float agar ribuan objek dapat bergerak di GPU.</p>
  <h4>Poin bahasan</h4><p>Memetakan indeks simpul ke sumbu $u$ dan indeks waktu frame ke sumbu $v$ pada tekstur posisi dan normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekstur posisi (`RGBA16F/32F`, lebar = jumlah simpul, tinggi = jumlah frame); tekstur normal (`RGBA8`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di *vertex shader*, baca `texel(u_vertexID, v_time)` untuk menggeser simpul tanpa menghitung puluhan matriks tulang di CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kawanan 5.000 burung atau kerumunan penonton stadion dapat dianimasikan dalam 1 *instanced draw call* menggunakan VAT dengan biaya CPU hampir nol. Latihan: hitung ukuran tekstur posisi `RGBA16F` untuk mesh 2.000 simpul sepanjang 120 frame animasi.</p>
  <h4>Batas Cakupan</h4><p>Batas jumlah simpul maksimum dibatasi oleh `MAX_TEXTURE_SIZE` GPU (umumnya `16384`).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data tekstur float (Subbab 14.B) dengan animasi GPU. Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kompresi *lossy* BC1/BC7 aktif pada tekstur posisi VAT sehingga bentuk tubuh karakter hancur bergetar.</p>
  </details>
  <details>
  <summary><h3>D. Texture Masking untuk Variasi Warna dan Kustomisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada texture masking untuk variasi warna dan kustomisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memungkinkan pemain mengganti warna baju, rambut, dan pola armor tanpa menduplikasi set tekstur penuh.</p>
  <h4>Poin bahasan</h4><p>Menyimpan ID area warna pada kanal RGBA terpisah lalu mengalikan warna pilihan pemain di shader.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta *color ID mask* (`R=kain`, `G=kulit`, `B=logam`); `baseColor` abu-abu netral sebagai pengali detail lipatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_{\text{final}} = C_{\text{detail}} \cdot \left(m_R C_1 + m_G C_2 + m_B C_3\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu set baju zirah beresolusi `2K` dapat berubah menjadi ratusan kombinasi tim olahraga atau *faction* hanya dengan mengganti 3 vektor warna uniform RGB. Latihan: sebutkan syarat agar detail bayangan kain tetap tampak saat warna kustomisasi sangat gelap atau sangat terang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem *UI color picker* di lapisan aplikasi.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan efisiensi kanal packing Subbab 12.D. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kompresi BC1 agresif pada batas tepi *mask* warna tajam sehingga warna tim saling bocor berbintik.</p>
  </details>
  <details>
  <summary><h3>E. MatCap (Material Capture) untuk Preview dan UI 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada matcap (material capture) untuk preview dan ui 3d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan tampilan material mengilap lengkap dengan pencahayaan studio hanya dari satu gambar bola referensi 2D.</p>
  <h4>Poin bahasan</h4><p>Memetakan komponen XY normal ruang kamera (*view space*) langsung ke koordinat UV tekstur bola MatCap.</p>
  <h4>Definisi &amp; notasi</h4><p>Normal ruang pandangan ter-normalisasi $\mathbf{n}_{\text{view}} = (n_x, n_y, n_z)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u = 0,5 n_x + 0,5$, $v = 0,5 n_y + 0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hampir seluruh perangkat lunak pahat digital (*ZBrush, Blender Sculpt*) memakai MatCap karena sangat cepat (1 pembacaan tekstur tanpa menghitung lampu) serta mempermudah seniman melihat lekukan permukaan. Latihan: sebutkan mengapa MatCap tidak dapat menangkap pergerakan lampu dinamis di dunia 3D.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari PBR penuh karena pencahayaan sudah terkunci di dalam tekstur bola.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teknik khusus Bab 16 sebelum masuk ke optimasi produksi Bab 17. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan normal ruang dunia (*world space*) alih-alih ruang pandangan sehingga arah cahaya tampak menempel statis saat kamera berputar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Optimasi Performa, Memori, dan Cache Tekstur GPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum praktik terbaik optimasi kecepatan pembacaan tekstur, efisiensi cache blok 2D (*swizzling*), dan penghematan bandwidth VRAM.</p>
  <details>
  <summary><h3>A. Tata Letak Memori Swizzling / Morton Order (Z-Order Curve)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada tata letak memori swizzling / morton order (z-order curve).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa kartu grafis tidak menyimpan baris gambar secara linier di VRAM melainkan dalam ubin ruang 2D (*tiled/swizzled*).</p>
  <h4>Poin bahasan</h4><p>Menjelaskan keuntungan lokalitas spasial dua dimensi ketika 4 piksel dalam satu quad $2 \times 2$ membaca tekstur di arah diagonal/vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Linear scanline layout vs *Z-Order / Morton curve*; penggabungan indeks bit $(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada *Morton order*, dua koordinat texel tetangga secara horizontal **dan** vertikal memiliki alamat memori yang saling berdekatan di satu *cache line*.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa *swizzling*, membaca satu kolom vertikal selebar 4 piksel akan memicu 4 *cache miss* terpisah di VRAM; dengan *swizzling* `4×4`, keempatnya terbaca dalam 1 transaksi memori. Latihan: tuliskan urutan indeks 2D `(0,0)` hingga `(3,3)` dalam pola Z-order.</p>
  <h4>Batas Cakupan</h4><p>Tata letak *swizzling* internal diatur otomatis oleh driver GPU saat tekstur diunggah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa akses tekstur acak (*dependent read*) merusak performa. Rujukan: Akenine-Möller et al. (2018), Bab 23.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pembacaan tekstur dari kode shader memiliki kecepatan yang sama persis di setiap pola loncatan UV.</p>
  </details>
  <details>
  <summary><h3>B. Minimisasi Dependent Texture Reads</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada minimisasi dependent texture reads.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi latensi *stall* GPU ketika koordinat UV pembacaan tekstur kedua bergantung pada hasil pembacaan tekstur pertama.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi pola *dependent read* (seperti pada POM, *flow map*, dan *lookup* bertingkat) serta cara meringankannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi memori (~ratusan siklus GPU); *independent fetch* (UV berasal langsung dari *vertex interpolator*); *dependent fetch*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Upayakan memuat seluruh peta PBR utama (*albedo, normal, ORM*) memakai UV interpolasi yang sama agar GPU dapat mengantrekan permintaannya secara paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perangkat mobile berbasis *tile-based GPU*, mengubah koordinat UV secara dinamis memakai *flow map* atau *parallax* dapat mematikan fitur *early prefetch* tekstur perangkat keras. Latihan: klasifikasikan 3 pembacaan tekstur berikut sebagai independen atau dependen.</p>
  <h4>Batas Cakupan</h4><p>Detail *instruction scheduling* shader berada pada cakupan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 17.A tentang lokalitas cache GPU. Rujukan: Akenine-Möller et al. (2018), Bab 23.</p>
  <h4>Kesalahan umum</h4><p>Melakukan 10 pembacaan berantai untuk *parallax* dengan skala sangat kecil yang hampir tidak terlihat secara visual di layar.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Mipmapping terhadap Kecepatan Rendering</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada dampak mipmapping terhadap kecepatan rendering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan paradoks grafika bahwa **menambah** `+33%` memori mipmap justru **mempercepat** waktu rendering secara drastis.</p>
  <h4>Poin bahasan</h4><p>Menghitung peningkatan *texture cache hit rate* ketika objek jauh membaca mip beresolusi kecil alih-alih melompat acak di mip 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran cache tekstur L1; rasio piksel/texel; *cache thrashing* saat mipmap dimatikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa mipmap, objek berjarak jauh memicu lompatan alamat memori selebar puluhan texel antar piksel tetangga sehingga hampir seluruh pembacaan berakhir sebagai *cache miss*.</p>
  <h4>Contoh &amp; latihan</h4><p>Di sebuah uji adegan hutan penuh, mematikan mipmap dapat menjatuhkan *frame rate* hingga lebih dari $50\%$ karena GPU tercekik bandwidth pembacaan memori acak mip 0. Latihan: jelaskan mengapa mipmap wajib tetap aktif bahkan pada tekstur UI yang bisa di-zoom keluar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi geometri LOD.</p>
  <h4>Keterkaitan</h4><p>Menekankan kembali nilai praktis Bab 5 (Mipmapping). Rujukan: Williams (1983).</p>
  <h4>Kesalahan umum</h4><p>Mematikan *mipmap* demi menghemat $33\%$ VRAM sehingga justru membuat *frame time* membengkak dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Memori Tekstur dan Audit Resolusi Aset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada anggaran memori tekstur dan audit resolusi aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas VRAM tekstur per platform serta mengidentifikasi aset beresolusi berlebih (*over-sized*).</p>
  <h4>Poin bahasan</h4><p>Menerapkan formula estimasi VRAM total dan audit rasio ukuran layar terhadap resolusi tekstur.</p>
  <h4>Definisi &amp; notasi</h4><p>Total VRAM GPU target (mis. Mobile `2 GB`, Desktop `6–8 GB`); proporsi tekstur lazim `50–70%` total VRAM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total estimasi memori (termasuk mipmap): $M = \sum_k \frac{4}{3} \cdot W_k H_k \cdot \frac{\text{bpp}_k}{8}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu aset meja sederhana dengan 3 tekstur `4K` `RGBA8` memakan $3 \times 85,3 = 256\text{ MiB}$; mengompresnya ke BC7/BC1 dan menurunkan ke `1K` memotongnya menjadi hanya $\approx 3,3\text{ MiB}$ ($77\times$ lebih kecil). Latihan: hitung total anggaran untuk 100 material `2K` terkompresi (BC1 + BC5 + BC7).</p>
  <h4>Batas Cakupan</h4><p>Angka anggaran bervariasi sesuai target genre dan perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7 (kompresi) dan Bab 9 (texel density). Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan tekstur `4K` untuk benda kecil seperti sendok atau mur yang tidak pernah menempati lebih dari 20 piksel di layar.</p>
  </details>
  <details>
  <summary><h3>E. Debugging Tekstur dengan GPU Frame Capture</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada debugging tekstur dengan gpu frame capture.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan RenderDoc, PIX, atau Nsight untuk memverifikasi format, mip aktif, dan ruang warna secara langsung.</p>
  <h4>Poin bahasan</h4><p>Menelusuri inspeksi tekstur per *draw call* untuk menemukan *format mismatch*, *sRGB error*, atau *mip bias* keliru.</p>
  <h4>Definisi &amp; notasi</h4><p>Alat inspeksi *frame capture*; *pixel history*; visualisasi tingkat mipmap (*LOD heatmap*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan investigasi: periksa *resource view* (dimensi/format/mip) $\rightarrow$ periksa *sampler state* (filter/wrap/AF) $\rightarrow$ periksa *pixel shader inputs*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pewarnaan *LOD heatmap* (mis. merah = terlalu tinggi/boros, hijau = ideal, biru = terlalu buram) langsung menyoroti aset mana yang resolusinya berlebihan atau kekurangan. Latihan: sebutkan 3 informasi kunci yang wajib diperiksa saat tekstur tampil hitam pekat di RenderDoc.</p>
  <h4>Batas Cakupan</h4><p>Langkah pengoperasian GUI tiap alat mengikuti dokumentasi vendor masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup blok optimasi sebelum penjaminan mutu akhir Bab 18. Rujukan: Akenine-Möller et al. (2018), Bab 23.</p>
  <h4>Kesalahan umum</h4><p>Menebak penyebab artefak tekstur hanya dari tangkapan layar tanpa memeriksa *sampler state* dan *mipmap* sebenarnya di GPU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengujian, Kalibrasi, dan Alur Kerja Produksi Tekstur</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa lengkap penjaminan mutu pemetaan tekstur serta membatasi transisi jelas ke Ray Tracing (Buku 05) dan pemrograman Shader (Buku 06).</p>
  <details>
  <summary><h3>A. Pengujian Kualitas Filtering dengan Adegan Uji Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada pengujian kualitas filtering dengan adegan uji standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun adegan uji terkendali berisi lantai papan catur memanjang, bola normal map, dan garis teks tajam.</p>
  <h4>Poin bahasan</h4><p>Membandingkan secara berdampingan perilaku *Nearest*, *Bilinear*, *Trilinear*, `4×–16× AF`, serta bias LOD.</p>
  <h4>Definisi &amp; notasi</h4><p>Adegan uji standar: bidang horisontal jauh (cek *anisotropy*), deret garis miring (cek *aliasing*), bola PBR (cek *Toksvig*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pergerakan kamera lambat maju-mundur untuk memastikan tidak ada *mip popping*, *shimmering*, atau *seam* terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan satu lantai papan catur sepanjang $100\text{ m}$ dengan kemiringan rendah langsung membuktikan perbedaan drastis antara trilinear buram dan `16× AF` tajam dalam satu detik. Latihan: rancang 1 parameter uji tambahan untuk mendeteksi kebocoran *atlas*.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji mutu visual tekstur, bukan akurasi *tone mapping* (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi gabungan Bab 4, 5, 6, dan 10. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menguji kualitas *texture filtering* hanya dari satu gambar diam jarak dekat tanpa gerakan kamera.</p>
  </details>
  <details>
  <summary><h3>B. Penamaan Berkas dan Konvensi Suffix Otomatisasi Pipeline</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada penamaan berkas dan konvensi suffix otomatisasi pipeline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menstandarkan penamaan aset agar skrip impor otomatis mengatur format kompresi, ruang warna, dan mipmap tanpa kesalahan manusia.</p>
  <h4>Poin bahasan</h4><p>Menerapkan pola sufiks resmi (`_BC`/`_Albedo`, `_N`, `_ORM`, `_E`, `_H`, `_M`) pada seluruh repositori aset.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola nama `T_<Kategori>_<Nama>_<Tipe>.<ext>` (contoh: `T_Prop_Crate_ORM.png`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan otomatis importer: `_BC` $\rightarrow$ `sRGB/BC7`, `_N` $\rightarrow$ `Linear/BC5`, `_ORM` $\rightarrow$ `Linear/BC1/BC7`.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvensi sufiks memotong ribuan klik manual di editor mesin dan mencegah kesalahan kritis seperti lupa mematikan `sRGB` pada tekstur `_N` atau `_ORM`. Latihan: tuliskan 4 nama berkas konsisten untuk satu aset tembok bata PBR lengkap.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan skrip build CI/CD proyek tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan disiplin ruang warna Bab 14 dengan manajemen tim. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memberi nama berkas generik seperti `texture1.png` atau `final_new.png` yang menyulitkan audit otomatis.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Ruang Warna, Kompresi, dan Channel Packing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada validasi ruang warna, kompresi, dan channel packing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kepatuhan seluruh aset sebelum paket rilis (*build*) dikirim ke pengguna akhir.</p>
  <h4>Poin bahasan</h4><p>Membangun daftar uji otomatis untuk mendeteksi tekstur *uncompressed*, ukuran bukan pangkat dua (*non-POT*), dan *missing mipmaps*.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar cek otomatis: ukuran POT/kelipatan 4 (untuk BCn/ASTC), bendera `sRGB`, jumlah tingkat mip, format blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekstur BCn wajib memiliki lebar dan tinggi kelipatan $4$ (atau POT untuk mipmap lengkap yang rapi).</p>
  <h4>Contoh &amp; latihan</h4><p>Tekstur `1023×1023` dapat gagal dikompresi BCn di sebagian perangkat atau memicu *padding* boros; memeriksa kelipatan 4 di skrip prabangun langsung menangkap masalah sejak awal. Latihan: sebutkan mengapa *non-POT* masih bisa dipakai pada UI *clamp-to-edge* tanpa mipmap.</p>
  <h4>Batas Cakupan</h4><p>Rincian format khusus iOS/Android toko aplikasi mengikuti panduan platform terkait.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kembali Bab 7, Bab 12, dan Bab 14. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan *fallback* perangkat lunak ketika tekstur gagal memenuhi kelipatan ukuran blok kompresi.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Keterbatasan dan Transisi ke Ray Tracing &amp; Shader</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada dokumentasi keterbatasan dan transisi ke ray tracing &amp; shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas kompetensi pemetaan tekstur berbasis rasterisasi dan menunjuk materi lanjutan pada buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan perbedaan pemilihan tingkat mipmap pada rasterisasi (`dFdx/dFdy` quad $2 \times 2$) dibanding *ray differentials* pada Ray Tracing (Buku 05).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep *ray differentials* (Igehy 1999); implementasi sintaksis sampler GLSL/HLSL (Buku 06).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ray tracing, tidak ada quad $2 \times 2$ layar sehingga ukuran jejak tekstur dihitung dari penyebaran sinar (*ray cone/differentials*).</p>
  <h4>Contoh &amp; latihan</h4><p>Transisi yang bersih menghindari pengulangan materi: Buku 04 menuntaskan **bagaimana** tekstur dipetakan, disaring, dan dikelola; Buku 05 membahas **penelusuran sinar**; dan Buku 06 membahas **kode shader**. Latihan: petakan tiga topik lanjutan yang berada di luar cakupan Buku 04.</p>
  <h4>Batas Cakupan</h4><p>Batas antar-buku menjaga orisinalitas seluruh rumpun *Grafika Komputer dan Rendering*.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan struktur Buku 04. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan penurunan *Monte Carlo path tracing* ke dalam bab *texture filtering* dasar.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Akhir Kesiapan Produksi Texture Pipeline</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan pada daftar periksa akhir kesiapan produksi texture pipeline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan ringkasan kendali mutu satu halaman bagi *technical artist* dan *graphics programmer*.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi enam gerbang akhir: UV bebas distorsi, *texel density* seragam, *padding* aman, format blok &amp; sRGB benar, mipmap &amp; AF aktif, dan lolos inspeksi RenderDoc.</p>
  <h4>Definisi &amp; notasi</h4><p>Keenam kategori lulus audit; laporan ringkas ukuran VRAM akhir per level adegan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kategori diberi tanda `Lulus` atau `Tindak Lanjut` disertai nama berkas terdampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum mengunci versi rilis, tim mengekspor laporan total ukuran tekstur, memverifikasi 10 aset terbesar, serta memastikan tidak ada artefak *bleeding*, *moire*, maupun *pop-in*. Latihan: susun prioritas perbaikan bila anggaran VRAM terlampaui $25\%$.</p>
  <h4>Batas Cakupan</h4><p>Merangkum seluruh alur kerja Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komprehensif Bab 1–18. Rujukan: Akenine-Möller et al. (2018), Bab 6 &amp; 19.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan aset tanpa audit tekstur akhir sehingga menimbulkan *out-of-memory* pada perangkat berspesifikasi minimum.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh persamaan, definisi, dan standar teknis pada buku ini merujuk pada publikasi akademik dan buku teks primer berikut.</p>
<ul>
  <li>Akenine-Möller, T., Haines, E., Hoffman, N., Pesce, A., Iwanicki, M., &amp; Hillaire, S. (2018). <em>Real-Time Rendering</em> (4th ed.). CRC Press. ISBN 978-1-1386-2700-0.</li>
  <li>Pharr, M., Jakob, W., &amp; Humphreys, G. (2023). <em>Physically Based Rendering: From Theory to Implementation</em> (4th ed.). The MIT Press. https://pbr-book.org/4ed/</li>
  <li>Heckbert, P. S. (1986). Survey of Texture Mapping. <em>IEEE Computer Graphics and Applications</em>, 6(11), 56–67.</li>
  <li>Williams, L. (1983). Pyramidal Parametrics. <em>ACM SIGGRAPH Computer Graphics</em>, 17(3), 1–11.</li>
  <li>Crow, F. C. (1984). Summed-Area Tables for Texture Mapping. <em>SIGGRAPH '84 Proceedings</em>, 207–212.</li>
  <li>Blinn, J. F. (1978). Simulation of Wrinkled Surfaces. <em>SIGGRAPH '78 Proceedings</em>, 286–292.</li>
  <li>Mikkelsen, M. S. (2008). <em>Simulation of Wrinkled Surfaces Revisited</em>. Master's Thesis, University of Copenhagen (MikkTSpace).</li>
</ul>
</details>
