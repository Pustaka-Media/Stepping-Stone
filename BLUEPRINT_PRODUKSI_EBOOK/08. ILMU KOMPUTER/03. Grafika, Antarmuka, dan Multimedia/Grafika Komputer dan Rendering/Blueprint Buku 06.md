<h1>Shader: GLSL dan HLSL</h1>

<p><strong>Identitas Buku:</strong> Bidang 08 (Ilmu Komputer) — Cabang 03 (Grafika, Antarmuka, dan Multimedia) — Kelompok Grafika Komputer dan Rendering (Buku 06).</p>
<p><strong>Batas Cakupan:</strong> Pemrograman shader waktu nyata (vertex shader, fragment/pixel shader, geometry/tessellation/mesh shader, compute shader; bahasa GLSL, HLSL, dan SPIR-V; uniform/cbuffer/SSBO, alignment std140/430, tekstur bindless, PBR/IBL real-time, prosedural/noise, SDF raymarching, VFX, post-processing, portabilitas lintas-API, optimasi GPU, dan debugging RenderDoc). Aplikasi utama: game, visualisasi real-time, dan komputasi GPU. TIDAK membahas teori penurunan rasterisasi penuh (Buku 02), PBR/IBL teoretis mendalam (Buku 03), UV unwrapping/filtering (Buku 04), maupun path tracing offline (Buku 05).</p>

<h2>Daftar Bab Buku 06</h2>

<details>
<summary><h2>Bab 1: Arsitektur Pipeline Shader Modern dan Model Eksekusi GPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran program shader di dalam alur grafika GPU modern serta perbedaan antara tahap tetap dan tahap dapat diprogram.</p>
  <details>
  <summary><h3>A. Tahap Pipeline Dapat Diprogram vs Tahap Tetap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan shader vertex, fragment, geometry, tessellation, dan compute terhadap unit tetap seperti rasterizer dan depth test.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur data dari buffer simpul CPU hingga piksel layar framebuffer.</p>
  <h4>Poin bahasan</h4><p>Tahap <em>vertex shader</em>, <em>rasterizer</em>, <em>fragment/pixel shader</em>, dan <em>output merger</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran data: $V_{\text{buffer}} \to \text{VS} \to \text{Clipping/Raster} \to \text{FS} \to \text{Blend/Depth} \to \text{Framebuffer}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan komputasi per-objek ke CPU, per-simpul ke vertex shader, dan per-piksel ke fragment shader agar beban kerja minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak berisi 12 segitiga (36 indeks simpul) pada layar $1920\times 1080$ yang menutup penuh layar menjalankan 36 eksekusi vertex shader namun $2.073.600$ eksekusi fragment shader (rasio $1:57.600$). Latihan: mengapa optimasi satu operasi pembagian jauh lebih berdampak di fragment shader?</p>
  <h4>Batas Cakupan</h4><p>Transformasi matematis matriks MVP penuh telah dibahas pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta dasar seluruh bab pemrograman shader Buku 06. Rujukan: Akenine-Möller et al. (2018), Bab 2 &amp; 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung transformasi matriks cahaya yang sama jutaan kali di dalam fragment shader alih-alih di CPU atau vertex shader.</p>
  </details>
  <details>
  <summary><h3>B. Model Eksekusi SIMT GPU: Warp, Wavefront, dan Divergensi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana GPU mengeksekusi kelompok thread (32 di NVIDIA, 32/64 di AMD) secara serempak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab turunnya efisiensi eksekusi akibat percabangan <code>if/else</code> yang divergen.</p>
  <h4>Poin bahasan</h4><p>Ukuran warp/wavefront $W_s$ (32 atau 64 thread), masking lane aktif, dan latensi memori.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi warp saat divergensi: $\eta = \frac{N_{\text{aktif}}}{W_s}$ (bila dua cabang dieksekusi serial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari percabangan berbasis nilai acak per-piksel; gunakan percabangan seragam berbasis <code>uniform</code> atau instruksi tanpa cabang seperti <code>mix</code>/<code>lerp</code> dan <code>step</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dalam satu warp 32 thread terdapat 16 thread masuk cabang <code>if</code> dan 16 thread masuk cabang <code>else</code>, kedua jalur dijalankan berurutan sehingga waktu eksekusi total setara jumlah kedua cabang ($\approx 2\times$ lebih lambat). Latihan: kapan percabangan <code>if</code> justru tidak menyebabkan divergensi sama sekali?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur RT Core atau ray tracing offline (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan aturan optimasi performa shader Bab 16. Rujukan: NVIDIA (2024).</p>
  <h4>Kesalahan umum</h4><p>Menganggap percabangan <code>if (cond)</code> selalu melewati instruksi cabang yang salah meskipun ada 1 piksel saja di warp yang bernilai benar.</p>
  </details>
  <details>
  <summary><h3>C. Ekosistem Bahasa Shader: GLSL, HLSL, dan SPIR-V</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sintaksis, konvensi API, dan jalur kompilasi antara ekosistem OpenGL/Vulkan dan Direct3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan tipe data dasar, entri fungsi, serta representasi perantara biner.</p>
  <h4>Poin bahasan</h4><p>GLSL (OpenGL/Vulkan), HLSL (DirectX 11/12 &amp; Vulkan), SPIR-V, serta DXIL.</p>
  <h4>Definisi &amp; notasi</h4><p>GLSL: <code>vec3, mat4, mix, fract</code>; HLSL: <code>float3, float4x4, lerp, frac</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satu sumber HLSL/GLSL lalu kompilasi <em>offline</em> menggunakan <code>dxc</code> atau <code>glslangValidator</code> menjadi biner SPIR-V/DXIL sebelum distribusi aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Perkalian matriks-vektor ditulis <code>M * v</code> pada GLSL standar (kolom-mayor) dan <code>mul(M, v)</code> pada HLSL. Kesalahan konvensi matriks menghasilkan objek tergepeng atau hilang di luar layar. Latihan: sebutkan 3 fungsi bawaan yang namanya berbeda antara GLSL dan HLSL.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bahasa shader khusus WebGPU WGSL secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan translasi lintas-API pada Bab 2 dan Bab 15. Rujukan: Khronos Group (2023); Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Mengompilasi teks mentah ribuan shader di perangkat pengguna saat game pertama kali dibuka sehingga memicu <em>shader compilation stutter</em>.</p>
  </details>
  <details>
  <summary><h3>D. Kompilasi, Refleksi, dan Validasi Shader Offline</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tahap pra-kompilasi dari kode sumber hingga biner GPU beserta ekstraksi otomatis metadata binding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tidak ada galat sintaksis, ketidakcocokan lokasi register, atau pemborosan instruksi sebelum runtime.</p>
  <h4>Poin bahasan</h4><p>Kompiler <code>glslangValidator</code>, <code>dxc</code>, alat refleksi <code>SPIRV-Reflect</code>, dan validasi biner.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahap: Sumber (.glsl/.hlsl) $\to$ IR (SPIR-V/DXIL) $\to$ Optimasi Driver $\to$ ISA Perangkat Keras.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kompilasi otomatis di skrip build dengan flag optimasi dan peringatan ketat (<code>-WX</code> atau validasi <code>spirv-val</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan alat refleksi pada SPIR-V, engine secara otomatis mengetahui bahwa <code>uniform sampler2D uAlbedo</code> berada di <code>set=1, binding=0</code> tanpa menulis angka magic ganda di kode C++. Latihan: sebutkan keuntungan validasi shader di waktu build dibanding saat aplikasi berjalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan compiler backend LLVM/SPIR-V dari nol.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama sistem binding Bab 5. Rujukan: Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan jumlah slot binding antara stage vertex dan fragment hingga menyebabkan layar hitam diam-diam.</p>
  </details>
  <details>
  <summary><h3>E. Quad 2x2 Helper Lanes dan Turunan Layar (dFdx/ddx)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana GPU menghitung laju perubahan variabel antar piksel bertetangga di dalam kelompok 2x2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan fungsi turunan layar secara aman untuk anti-aliasing prosedural dan normal datar.</p>
  <h4>Poin bahasan</h4><p>Instruksi GLSL <code>dFdx/dFdy/fwidth</code> dan HLSL <code>ddx/ddy/fwidth</code>; piksel bayangan (helper lanes).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{fwidth}(x) = |\mathrm{dFdx}(x)| + |\mathrm{dFdy}(x)|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>dFdxFine</code>/<code>ddx_fine</code> bila membutuhkan gradien tajam per-pasangan piksel, dan jangan memanggilnya di dalam percabangan divergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila nilai koordinat garis $d$ berubah sebesar $0,05$ ke kanan dan $0,03$ ke bawah, maka <code>fwidth(d) = 0,08</code> sehingga lebar anti-aliasing tepi garis selebar 1 piksel cukup memakai <code>smoothstep(0.5 - 0.08, 0.5 + 0.08, d)</code>. Latihan: sebutkan fungsi <em>helper lane</em> pada tepi segitiga tipis.</p>
  <h4>Batas Cakupan</h4><p>Teori pemilihan tingkat mipmap dari turunan layar telah dituntaskan pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk teknik AA prosedural Bab 10. Rujukan: Akenine-Möller et al. (2018), Bab 5 &amp; 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung <code>texture()</code> implisit atau <code>dFdx()</code> di dalam cabang <code>if</code> yang divergen antar 4 piksel satu quad.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dasar Bahasa GLSL dan HLSL: Tipe Data, Swizzling, dan Kontrol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sintaksis inti pemrograman shader vektor/matriks termasuk swizzling, kualifikator presisi, serta ekspresi branchless.</p>
  <details>
  <summary><h3>A. Tipe Vektor, Matriks, dan Kualifikator Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menguasai deklarasi variabel skalar, vektor 2–4 komponen, dan matriks 2x2–4x4 di GLSL serta HLSL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih presisi float 32-bit vs 16-bit half untuk menghemat register di GPU seluler.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>float, vec2..4, mat2..4, highp/mediump/lowp</code>; HLSL <code>float, float2..4, min16float</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu register vektor GPU selebar 128-bit menampung tepat 4 nilai <code>float</code> (32-bit) atau 8 nilai <code>half</code> (16-bit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>float</code> (highp) untuk posisi dunia dan UV besar; gunakan <code>half</code> (mediump) pada GPU mobile untuk warna akhir dan vektor normal satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah 8 variabel warna lokal dari <code>float4</code> ke <code>half4</code> pada GPU mobile memangkas penggunaan register warna hingga $50\%$, berpotensi menaikkan jumlah warp aktif (<em>occupancy</em>). Latihan: berapa byte ukuran satu matriks <code>mat4</code> berpresisi 32-bit?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur ALU perangkat keras spesifik vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa kerja harian seluruh bab berikutnya. Rujukan: Khronos Group (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai presisi <code>lowp/half</code> untuk koordinat waktu <code>uTime</code> yang terus membesar sehingga animasi tersendat setelah beberapa menit.</p>
  </details>
  <details>
  <summary><h3>B. Swizzling dan Pengindeksan Komponen Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menulis manipulasi dan pertukaran kanal vektor secara ringkas dalam satu instruksi bebas biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan notasi <code>.xyzw</code>, <code>.rgba</code>, dan <code>.stpq</code> secara konsisten tanpa mencampur set.</p>
  <h4>Poin bahasan</h4><p>Himpunan komponen: posisi (<code>xyzw</code>), warna (<code>rgba</code>), tekstur (<code>stpq</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: <code>vec4 a = v.zyxw;</code>, <code>v.rgb *= 0.5;</code>, <code>vec2 uv = p.xy;</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan swizzling untuk mengubah ukuran vektor atau menginversi urutan sumbu tanpa membuat variabel sementara berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>c = vec4(0.2, 0.4, 0.8, 1.0)</code>, maka <code>c.bgr</code> menghasilkan <code>vec3(0.8, 0.4, 0.2)</code> dan <code>c.xxz</code> menghasilkan <code>vec3(0.2, 0.2, 0.8)</code>. Latihan: tuliskan ekspresi swizzle untuk mengubah warna <code>vec3 rgb</code> menjadi <code>vec4(rgb, 1.0)</code> atau menduplikasi kanal merah ke tiga kanal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas SIMD intrinsics CPU (C++ SSE/AVX).</p>
  <h4>Keterkaitan</h4><p>Dipakai di hampir setiap baris shader vertex dan fragment. Rujukan: Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Mencampur himpunan nama dalam satu ekspresi seperti <code>v.xr</code> (tidak valid secara sintaksis pada GLSL maupun HLSL).</p>
  </details>
  <details>
  <summary><h3>C. Operator Vektor dan Fungsi Matematika Bawaan Esensial</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan fungsi intrinsik akselerasi perangkat keras untuk kalkulasi grafika cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan <code>dot, cross, normalize, clamp, saturate, mix/lerp, step, smoothstep</code> secara tepat.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>mix(a,b,t)</code>, <code>clamp(x,0,1)</code>, <code>fract(x)</code>; HLSL <code>lerp(a,b,t)</code>, <code>saturate(x)</code>, <code>frac(x)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p><code>smoothstep(e0, e1, x)</code>: $t = \mathrm{clamp}((x-e_0)/(e_1-e_0), 0, 1)$, keluaran $t^2(3 - 2t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>saturate(x)</code> (HLSL) atau <code>clamp(x, 0.0, 1.0)</code> (GLSL) untuk mengunci nilai di rentang $[0,1]$ dengan biaya nol/sangat rendah pada perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi <code>smoothstep(0.0, 1.0, 0.25)</code>: $t = 0,25$, sehingga $0,25^2(3 - 0,5) = 0,0625 \times 2,5 = 0,15625$. Bandingkan dengan interpolasi linear $0,25$. Latihan: hitung <code>smoothstep(0.2, 0.6, 0.4)</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar kurva kubik Hermite secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok bangunan logika shader tanpa cabang Subbab 2.D. Rujukan: Khronos Group (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memanggil <code>normalize(vec3(0.0))</code> yang menghasilkan <code>NaN</code> karena pembagian dengan nol.</p>
  </details>
  <details>
  <summary><h3>D. Pemrograman Branchless (Tanpa Percabangan) dengan Step &amp; Mix</h3></summary>
  <p><strong>Catatan:</strong> Mengganti blok <code>if/else</code> pendek dengan operasi aritmetika paralel agar warp tetap efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis logika seleksi tepi, masking, dan batas menggunakan <code>step</code>, <code>smoothstep</code>, dan <code>mix</code>.</p>
  <h4>Poin bahasan</h4><p>Fungsi <code>step(edge, x)</code> mengembalikan $0$ jika $x &lt; \text{edge}$ dan $1$ jika $x \ge \text{edge}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk branchless <code>if (x &gt;= e) r = a; else r = b;</code> menjadi <code>mix(b, a, step(e, x))</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan branchless untuk logika murah (&lt; 10 instruksi); gunakan <code>if</code> hanya bila cabang yang dilewati sangat mahal (mis. loop banyak pembacaan tekstur).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memilih warna merah <code>(1,0,0)</code> bila <code>d &lt; 0.5</code> dan biru <code>(0,0,1)</code> selainnya, tulis <code>mix(vec3(1,0,0), vec3(0,0,1), step(0.5, d))</code>. Pada <code>d = 0.3</code>, <code>step = 0</code> sehingga keluar merah; pada <code>d = 0.7</code>, keluar biru. Latihan: ubah <code>if (h &gt; 0.2) c *= 2.0;</code> menjadi bentuk branchless.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik prediksi kompilasi tingkat ISA.</p>
  <h4>Keterkaitan</h4><p>Mencegah divergensi warp Subbab 1.B. Rujukan: Akenine-Möller et al. (2018), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tetap mengevaluasi pembacaan tekstur mahal di kedua sisi <code>mix(sampleA(), sampleB(), mask)</code> padahal satu sisi tidak terpakai.</p>
  </details>
  <details>
  <summary><h3>E. Struct, Fungsi, Antarmuka Input/Output, dan Semantik HLSL</h3></summary>
  <p><strong>Catatan:</strong> Merapikan kode shader kompleks ke dalam struktur terorganisasi beserta penandaan semantik antar-stage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan keluaran vertex shader ke masukan fragment shader secara aman di GLSL maupun HLSL.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>layout(location = N) in/out</code>; HLSL semantik <code>POSITION, NORMAL, TEXCOORD0, SV_Position, SV_Target</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap output <code>VS</code> wajib cocok tipe dan lokasi/semantiknya dengan input <code>FS</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan data simpul dan interpolator di dalam <code>struct</code> agar kode mudah dibaca, dipelihara, dan dibagikan antar file <code>#include</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HLSL, posisi klip keluaran vertex shader <strong>wajib</strong> diberi semantik sistem <code>SV_Position</code> agar rasterizer mengetahuinya; sementara di GLSL ditulis ke variabel bawaan <code>gl_Position</code>. Latihan: sebutkan padanan HLSL dari <code>gl_FragCoord</code> dan <code>out vec4 FragColor</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas macro preprocessor kompleks lintas platform secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan struktur lengkap untuk Vertex Shader Bab 3 dan Fragment Shader Bab 4. Rujukan: Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan lokasi <code>location=1</code> untuk <code>vec3 normal</code> di vertex shader tetapi membacanya sebagai <code>vec2 uv</code> di fragment shader.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Vertex Shader dan Transformasi Geometri Waktu Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan penulisan vertex shader untuk transformasi ruang, deformasi gelombang/angin, animasi tulang GPU, dan instancing.</p>
  <details>
  <summary><h3>A. Atribut Simpul (VAO/Input Layout) dan Transformasi Ruang</h3></summary>
  <p><strong>Catatan:</strong> Membaca posisi, normal, tangen, dan UV dari buffer lalu mengubahnya ke ruang dunia dan ruang klip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun transformasi normal bebas distorsi skala memakai matriks transpos invers $3\times 3$.</p>
  <h4>Poin bahasan</h4><p>Matriks <code>uModel</code>, <code>uView</code>, <code>uProj</code>, serta <code>uNormalMatrix = transpose(inverse(mat3(uModel)))</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{p}_{\text{clip}} = \mathbf{P}\mathbf{V}\mathbf{M}\mathbf{p}_{\text{obj}}$; $\mathbf{n}_w = \mathrm{normalize}(\mathbf{N}_{\text{mat}}\,\mathbf{n}_{\text{obj}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>MVP</code> dan <code>NormalMatrix</code> sekali per objek di CPU, lalu kirim sebagai uniform/constant buffer ke vertex shader.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika objek diskalakan $(2, 1, 1)$, matriks normalnya adalah $\mathrm{diag}(0,5, 1, 1)$. Normal lokal $(0,8, 0,6, 0)$ berubah menjadi $(0,4, 0,6, 0)$ dan setelah normalisasi menjadi $(0,5547, 0,8321, 0)$—tetap tegak lurus permukaan miring. Latihan: hitung normal dunia untuk skala $(1, 3, 1)$ dan normal lokal $(0,6, 0,8, 0)$.</p>
  <h4>Batas Cakupan</h4><p>Teori penurunan matriks proyeksi perspektif sudah dicakup pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Keluaran posisi dunia dan normal dikirim ke fragment shader Bab 4. Rujukan: Akenine-Möller et al. (2018), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan normal dengan matriks model yang memiliki skala tak seragam tanpa invers-transpos sehingga pencahayaan tampak miring.</p>
  </details>
  <details>
  <summary><h3>B. Interpolator Varying dan Kualifikator flat / noperspective</h3></summary>
  <p><strong>Catatan:</strong> Mengontrol cara rasterizer menginterpolasi keluaran vertex shader melintasi permukaan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih interpolasi perspektif-koreksi (default), <code>flat</code>, atau <code>noperspective</code> sesuai jenis data.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>smooth</code> (default), <code>flat</code>, <code>noperspective</code>; HLSL <code>nointerpolation</code>, <code>noperspective</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Data integer (mis. indeks material atau <code>gl_VertexID</code>) wajib memakai kualifikator <code>flat</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>flat</code> untuk ID objek atau normal permukaan datar (*flat shading*) agar menghemat bandwith interpolasi perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga low-poly bergaya faceted, memberi tanda <code>flat out vec3 vNormal;</code> membuat seluruh piksel segitiga menerima tepat normal satu simpul pemicu (<em>provoking vertex</em>) tanpa perlu menduplikasi seluruh simpul mesh. Latihan: kapan <code>noperspective</code> aman digunakan?</p>
  <h4>Batas Cakupan</h4><p>Rumus aljabar interpolasi hiperbolik telah dituntaskan pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran Bab 3 ke masukan Bab 4. Rujukan: Khronos Group (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>noperspective</code> pada koordinat UV lantai 3D sehingga tekstur melengkung diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Deformasi Prosedural di Vertex Shader (Gelombang Gerstner &amp; Angin)</h3></summary>
  <p><strong>Catatan:</strong> Menganimasikan air laut, bendera, dan dedaunan langsung di GPU tanpa memperbarui vertex buffer CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pergeseran posisi dan vektor normal analitik untuk gelombang sinus sederhana maupun Gerstner.</p>
  <h4>Poin bahasan</h4><p>Parameter waktu <code>uTime</code>, frekuensi $k$, amplitudo $A$, kecepatan fasa $\omega$, dan steepness $Q$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang sinus 1D: $y(x,t) = A\sin(kx - \omega t)$; turunan $dy/dx = Ak\cos(kx - \omega t)$; normal $\mathbf{n} = \mathrm{normalize}(-dy/dx, 1, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi fungsi gelombang per-simpul; perbarui selalu vektor normal secara analitik atau beda hingga agar pantulan cahaya ikut bergelombang realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $A=0,5$, $k=2,0$, dan pada fase $kx-\omega t = 0$: posisi $y=0$, kemiringan $dy/dx = 0,5 \times 2,0 \times 1 = 1,0$, sehingga normal adalah $\mathrm{normalize}(-1, 1, 0) \approx (-0,707, 0,707, 0)$. Latihan: hitung normal saat $kx-\omega t = \pi/2$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi fluida FFT penuh berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan komputasi vertex shader interaktif. Rujukan: Finch (2004).</p>
  <h4>Kesalahan umum</h4><p>Menggeser posisi simpul air tanpa memperbarui vektor normal sehingga cahaya memantul seolah permukaan air tetap datar.</p>
  </details>
  <details>
  <summary><h3>D. Linear Blend Skinning (Animasi Tulang pada GPU)</h3></summary>
  <p><strong>Catatan:</strong> Mendekode deformasi karakter 3D memakai hingga 4 bobot tulang per simpul langsung di vertex shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan matriks transformasi tulang dengan bobot ternormalisasi.</p>
  <h4>Poin bahasan</h4><p>Indeks tulang <code>uvec4 aJoints</code>, bobot <code>vec4 aWeights</code> ($\sum w_i = 1$), dan larik matriks <code>uBoneMatrices[]</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{M}_{\text{skin}} = \sum_{i=0}^{3} w_i\,\mathbf{M}_{\text{bone}}[\text{joint}_i]$; $\mathbf{p}' = \mathbf{M}_{\text{skin}}\,\mathbf{p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas umum buffer uniform/SSBO menampung 64–256 matriks tulang per karakter; lakukan transformasi normal memakai sub-matriks $3\times 3$ yang sama (asumsi tulang tanpa skala miring).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah simpul siku dipengaruhi $60\%$ oleh tulang lengan atas ($x_{\text{atas}}=1,0$) dan $40\%$ oleh lengan bawah ($x_{\text{bawah}}=2,0$), posisi terdeformasi adalah $0,6(1,0) + 0,4(2,0) = 1,4$. Latihan: apa yang terjadi bila total bobot keempat tulang adalah $0,8$ alih-alih $1,0$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Dual Quaternion Skinning penuh atau pembuatan rig di Blender.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik standar karakter game waktu nyata. Rujukan: Akenine-Möller et al. (2018), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memastikan bobot <code>aWeights</code> berjumlah tepat $1,0$ sehingga simpul karakter menyusut atau melar ke arah titik asal $(0,0,0)$.</p>
  </details>
  <details>
  <summary><h3>E. Hardware Instancing dan Vertex Pulling Tanpa VAO</h3></summary>
  <p><strong>Catatan:</strong> Menggambar ribuan objek sejenis dalam satu <em>draw call</em> memakai indeks instance atau buffer SSBO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan <code>gl_InstanceID</code> / <code>SV_InstanceID</code> untuk mengambil matriks transformasi per-instance.</p>
  <h4>Poin bahasan</h4><p>Indeks instance <code>id = gl_InstanceID</code>, larik buffer matriks per-instance, dan <em>draw call</em> instanced.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{p}_w = \mathbf{M}_{\text{inst}}[\text{id}] \cdot \mathbf{p}_{\text{obj}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan matriks transformasi dan warna variasi tiap instance di dalam SSBO/StructuredBuffer; panggil satu <code>DrawIndexedInstanced</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggambar 10.000 batang rumput memakai 10.000 draw call terpisah mudah mengunci CPU di bawah 20 FPS, sedangkan 1 instanced draw call membaca matriks dari SSBO selesai dalam hitungan mikrodetik di GPU. Latihan: sebutkan manfaat <em>vertex pulling</em> dengan <code>gl_VertexID</code> untuk geometri kustom.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas multi-draw indirect GPU-driven culling secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berpadu erat dengan pengelolaan buffer Bab 5 dan optimasi Bab 16. Rujukan: Akenine-Möller et al. (2018), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengirim 10.000 matriks via uniform array konstan berukuran kecil yang melampaui batas kapasitas UBO 16–64 KB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fragment / Pixel Shader dan Operasi Layar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas eksekusi per-piksel, pembuangan fragmen, blending, MRT (Multiple Render Targets), serta manipulasi kedalaman.</p>
  <details>
  <summary><h3>A. Anatomi Fragment Shader, gl_FragCoord, dan Target Warna</h3></summary>
  <p><strong>Catatan:</strong> Membaca posisi piksel layar serta mengembalikan warna RGBA ke framebuffer target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sistem koordinat fragmen dan penulisan multiple output target.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>gl_FragCoord</code> (XY piksel, Z kedalaman $[0,1]$, W $= 1/w_{\text{clip}}$); HLSL <code>SV_Position</code> dan <code>SV_Target0</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>UV layar ternormalisasi: $\mathbf{uv}_{\text{screen}} = \text{gl\_FragCoord.xy} / \text{uResolution}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>out vec4 FragColor</code> (GLSL) atau kembalikan <code>float4 : SV_Target</code> (HLSL) dalam ruang warna linier sebelum pass tone mapping.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layar $1280\times 720$, piksel tepat di tengah memiliki <code>gl_FragCoord.xy = (640.5, 360.5)</code>, sehingga <code>uv_screen = (0.5004, 0.5007)</code>. Latihan: hitung <code>uv_screen</code> untuk piksel sudut kiri-bawah pada resolusi $1920\times 1080$.</p>
  <h4>Batas Cakupan</h4><p>Tahap output merger depth/stencil test tetap ditangani unit perangkat keras tetap.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh shader material dan post-processing Bab 7–12. Rujukan: Khronos Group (2023), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membagi posisi layar dengan resolusi sebagai <code>ivec2</code> bilangan bulat sehingga seluruh hasil terpotong menjadi nol.</p>
  </details>
  <details>
  <summary><h3>B. Discard / Clip dan Dampak Early-Z Rejection</h3></summary>
  <p><strong>Catatan:</strong> Menghapus piksel transparan (alpha cutout) serta memahami dampak performanya terhadap optimasi kedalaman perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pematian <em>Early-Z</em> yang tidak perlu pada material padat.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>discard;</code>; HLSL <code>clip(alpha - cutoff);</code>; atribut GLSL <code>layout(early_fragment_tests) in;</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\alpha &lt; \tau$, fragmen dibuang tanpa menulis ke color maupun depth buffer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan draw call objek padat (opaque) terlebih dahulu agar Early-Z membuang piksel tertutup sebelum objek alpha-cutout dijalankan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah pohon daun 1000 segitiga memakai <code>discard</code> di bagian depan layar, GPU tidak boleh membuang piksel di belakang daun menggunakan Early-Z sampai fragment shader selesai dieksekusi—meningkatkan beban <em>overdraw</em> secara signifikan. Latihan: mengapa material kaca semi-transparan sebaiknya memakai blending alih-alih <code>discard</code>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik alpha-to-coverage MSAA secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan optimasi overdraw Bab 16. Rujukan: Akenine-Möller et al. (2018), Bab 23.</p>
  <h4>Kesalahan umum</h4><p>Memasang perintah <code>discard</code> yang sebenarnya tidak pernah tercapai di dalam shader objek padat sehingga tetap mematikan Early-Z di beberapa driver.</p>
  </details>
  <details>
  <summary><h3>C. Alpha Blending, Premultiplied Alpha, dan Order-Independent Issues</h3></summary>
  <p><strong>Catatan:</strong> Mencampurkan warna fragmen baru dengan warna yang sudah ada di framebuffer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan blending standar terhadap premultiplied alpha untuk mencegah garis halo hitam di tepi tekstur.</p>
  <h4>Poin bahasan</h4><p>Warna sumber $(C_s, A_s)$ dan tujuan $(C_d, A_d)$; faktor blending standar vs premultiplied.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar: $C_{\text{out}} = C_s A_s + C_d (1 - A_s)$. Premultiplied: $C_{\text{out}} = C_s' + C_d (1 - A_s)$ dengan $C_s' = C_s A_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu urutkan gambar objek transparan dari belakang ke depan (back-to-front); gunakan premultiplied alpha untuk partikel asap dan api agar transisi aditif maupun alfa berjalan mulus dalam satu draw call.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk piksel hijau terang $(0, 1, 0)$ dengan $\alpha=0,5$ di atas latar putih $(1, 1, 1)$: blending standar menghasilkan $0,5(0,1,0) + 0,5(1,1,1) = (0,5, 1,0, 0,5)$. Latihan: hitung hasil bila memakai mode aditif ($C_{\text{out}} = C_s + C_d$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik OIT berbasis linked-list penuh per-piksel.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada shader UI, partikel, dan efek kaca tipis. Rujukan: Porter &amp; Duff (1984).</p>
  <h4>Kesalahan umum</h4><p>Menggambar kaca transparan tanpa mematikan <em>depth write</em> sehingga objek di belakang kaca hilang terpotong oleh kotak kedalaman.</p>
  </details>
  <details>
  <summary><h3>D. Multiple Render Targets (MRT) dan Tata Letak G-Buffer</h3></summary>
  <p><strong>Catatan:</strong> Menulis banyak atribut permukaan sekaligus dalam satu pass fragment shader untuk deferred rendering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas posisi/kedalaman, normal, albedo, serta parameter PBR ke beberapa tekstur target berwarna.</p>
  <h4>Poin bahasan</h4><p>Keluaran ganda <code>layout(location = 0)</code>..<code>3</code> (GLSL) atau struct <code>SV_Target0</code>..<code>3</code> (HLSL).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan bandwidth: 1 geometri pass mengisi 3–4 render target sekaligus alih-alih merender adegan 4 kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kemas parameter skalar (roughness, metallic, AO) ke kanal RGBA satu tekstur <code>RGBA8</code> dan gunakan <code>RGBA16F</code> hanya untuk normal atau emisi HDR.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah G-Buffer ramping pada layar $1920\times 1080$ dengan 3 target <code>RGBA8</code> (12 byte/piksel) + Depth <code>D32F</code> (4 B) = 16 B/piksel hanya memakan $33,18\text{ MB}$ VRAM. Menambahkan <code>RGBA32F</code> untuk posisi dunia menambah $33,18\text{ MB}$ ekstra yang sebenarnya bisa direkonstruksi gratis dari Depth buffer! Latihan: berapa MB dihemat jika posisi dunia direkonstruksi dari depth?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur Clustered/Forward+ penuh selain perbandingan singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi deferred lighting dan post-processing Bab 7 &amp; Bab 12. Rujukan: Akenine-Möller et al. (2018), Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan posisi dunia 32-bit penuh di G-buffer sehingga menggandakan penggunaan bandwidth memori frame.</p>
  </details>
  <details>
  <summary><h3>E. Penulisan Kedalaman Kustom (gl_FragDepth / SV_Depth) dan Reversed-Z</h3></summary>
  <p><strong>Catatan:</strong> Mengubah nilai kedalaman fragmen secara manual dari shader serta memahami keuntungan presisi Reversed-Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah z-fighting di adegan jarak jauh dengan membalik rentang depth buffer dari $[0,1]$ menjadi $[1,0]$.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>gl_FragDepth</code>; HLSL <code>SV_Depth</code>; format depth floating-point <code>D32F</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <em>reversed-Z</em> dengan matriks proyeksi far tak hingga: $z_{\text{ndc}} = z_{\text{near}} / z_{\text{view}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>depth_unchanged</code> atau <code>layout(depth_greater)</code> bila memodifikasi kedalaman hanya satu arah agar Early-Z tetap aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <code>D32F</code> standar (near $=0$, far $=1$), presisi float terbuang menumpuk dekat kamera sementara objek di jarak $500\text{ m}$–$1000\text{ m}$ mudah berkedip (z-fighting). Reversed-Z (near $=1$, far $=0$) meratakan presisi eksponen float hingga jarak berkilometer. Latihan: sebutkan mengapa <em>reversed-Z</em> sebaiknya dipadukan dengan format <code>D32F</code> ketimbang <code>D24</code> integer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap pembagian presisi IEEE-754 mantissa.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan praktik kedalaman modern GPU. Rujukan: Upchurch &amp; Desbrun (2012).</p>
  <h4>Kesalahan umum</h4><p>Menulis <code>gl_FragDepth</code> untuk teknik raymarching tanpa menguji apakah nilainya tetap berada di dalam rentang $[0,1]$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Uniform, Constant Buffer, SSBO, dan Aturan Alignment Memori</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan data CPU yang dikirim ke GPU terbaca tanpa pergeseran byte dengan menguasai aturan alignment std140, std430, dan cbuffer.</p>
  <details>
  <summary><h3>A. Uniform Variabel Tunggal vs Uniform Buffer Objects (UBO / cbuffer)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengiriman parameter satu-per-satu melawan pengelompokan data di dalam blok buffer terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi overhead panggilan API dengan memperbarui blok konstanta per-frame atau per-material sekaligus.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>layout(std140, binding = 0) uniform FrameData</code>; HLSL <code>cbuffer FrameData : register(b0)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas minimum UBO/cbuffer dijamin sebesar $64\text{ KiB}$ ($16\text{ KiB}$ di beberapa spesifikasi OpenGL ES).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan buffer berdasarkan frekuensi pembaruan: <em>Per-Frame</em> (kamera, waktu), <em>Per-Material</em> (warna, roughness), dan <em>Per-Object</em> (matriks model).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 500 objek berbagi satu kamera yang sama, mengganti uniform tunggal <code>uViewProj</code> 500 kali membuang overhead CPU; satu blok <code>FrameData</code> cukup di-upload 1 kali per frame dan dipakai bersama. Latihan: berapa byte sisa di cbuffer 64 KB setelah menyimpan 1 matriks <code>mat4</code> (64 B) dan 1 <code>vec4</code> (16 B)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas API Vulkan Descriptor Set secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pengiriman data ke shader Bab 6–14. Rujukan: Khronos Group (2023), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan parameter per-frame dan per-objek di satu cbuffer sehingga seluruh buffer harus di-upload ulang pada setiap draw call.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Packing std140 (GLSL) dan Batas 16-Byte (HLSL cbuffer)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bug data korup diam-diam akibat padding otomatis antara struct C++ dan struct GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran dan offset byte tepat untuk tipe <code>float, vec2, vec3, vec4, mat4</code> di bawah aturan <code>std140</code>.</p>
  <h4>Poin bahasan</h4><p>Alignment dasar: skalar 4 B, <code>vec2</code> 8 B, <code>vec3/vec4</code> 16 B; setiap elemen array dibulatkan ke kelipatan 16 B.</p>
  <h4>Definisi &amp; notasi</h4><p>Total ukuran struct dibulatkan ke kelipatan anggota ber-alignment terbesar (biasanya 16 B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu urutkan field dari ukuran terbesar ke terkecil (<code>mat4 → vec4 → vec2 → float</code>), dan hindari <code>vec3</code> langsung diikuti <code>float</code> tanpa padding eksplisit pada array.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada struct berisi <code>float a; vec3 b;</code>: di bawah <code>std140</code>, <code>a</code> berada di offset <code>0</code> (4 B), diikuti <strong>12 byte padding</strong>, sehingga <code>b</code> mulai di offset <code>16</code> (total ukuran 32 B). Sebaliknya, <code>vec3 b; float a;</code> menempatkan <code>b</code> di offset <code>0</code> dan <code>a</code> di offset <code>12</code> (total hanya 16 B!). Latihan: hitung total ukuran <code>std140</code> untuk array <code>float arr[4]</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak packoffset manual HLSL secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug paling klasik saat menghubungkan C++ dengan GPU. Rujukan: Khronos Group (2023), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengirim struct C++ berisi <code>float[4]</code> (16 B) langsung ke array <code>std140</code> GPU (64 B) tanpa padding sehingga 3 nilai terakhir terbaca nol.</p>
  </details>
  <details>
  <summary><h3>C. Shader Storage Buffer Objects (SSBO) dan StructuredBuffer</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan dan memodifikasi larik data berukuran megabita hingga gigabita secara acak dari dalam shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih <code>std430</code> (SSBO) atau <code>RWStructuredBuffer</code> saat data melampaui batas UBO/cbuffer.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>layout(std430, binding = 1) buffer Particles</code>; HLSL <code>RWStructuredBuffer&lt;Particle&gt; : register(u0)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Di bawah <code>std430</code>, elemen <code>float[4]</code> dikemas rapat hanya 4 B/elemen (total 16 B, tanpa padding 16 B tiap elemen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan SSBO untuk daftar lampu dinamis, ribuan matriks instancing, atau buffer partikel compute shader.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyimpan $10.000$ nilai float, <code>std140</code> akan memakan $160.000\text{ B}$ (4× boros padding), sedangkan <code>std430</code> hanya memakan $40.000\text{ B}$ tepat. Latihan: sebutkan dua perbedaan utama antara UBO/cbuffer dan SSBO/StructuredBuffer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bindless buffer device address penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung Compute Shader Bab 13 dan 14. Rujukan: Microsoft (2024); Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang <em>memory barrier</em> setelah menulis ke SSBO sebelum dibaca kembali oleh pass render berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Push Constants dan Root Constants untuk Data Ultra-Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengirim beberapa nilai kecil per-draw-call tanpa mengalokasikan atau mengikat objek buffer memori GPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan batas kapasitas kecil (minimal 128 byte) untuk indeks material atau matriks model.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>layout(push_constant) uniform PC</code>; HLSL <code>cbuffer : register(b0)</code> sebagai root constants DX12.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas minimum yang dijamin spesifikasi Vulkan untuk push constants adalah $128\text{ byte}$ (cukup untuk 2 matriks <code>mat4</code> atau 1 <code>mat4</code> + 4 <code>vec4</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan hanya nilai yang berubah sangat sering (seperti indeks objek ke SSBO besar) di dalam push constants.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu <code>mat4</code> (64 B) ditambah <code>uint materialID</code> (4 B) dan <code>float time</code> (4 B) berukuran 72 B—masuk rapi di dalam satu blok push constant 128 B dengan latensi pembaruan terendah. Latihan: berapa maksimal nilai <code>float</code> yang muat dalam push constant 128 B?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur pipeline layout Vulkan penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hierarki penyimpanan memori GPU Bab 5. Rujukan: Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh larik lampu adegan ke dalam push constants sehingga melampaui batas perangkat keras 128 B.</p>
  </details>
  <details>
  <summary><h3>E. Sampler Terpisah vs Combined Image Sampler</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara mengikat tekstur dan konfigurasi filter di OpenGL melawan DirectX 12/Vulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kembali satu objek sampler (linear clamp, nearest wrap) untuk puluhan tekstur guna menghemat slot.</p>
  <h4>Poin bahasan</h4><p>GLSL OpenGL: <code>sampler2D</code>; HLSL: <code>Texture2D</code> + <code>SamplerState</code> terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Di HLSL: <code>float4 c = albedoTex.Sample(linearSampler, uv);</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan tekstur dari sampler pada API modern agar bisa membagikan 4–8 sampler global ke ratusan tekstur berbeda secara fleksibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah material PBR dengan 5 tekstur (albedo, normal, metallic, roughness, AO) dapat menggunakan satu <code>linearWrapSampler</code> bersama, memangkas jumlah objek sampler dari 5 menjadi 1. Latihan: sebutkan mengapa <code>texelFetch</code>/<code>Load</code> tidak membutuhkan objek sampler.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma filter bilinear/trilinear/anisotropik (sudah tuntas di Buku 04).</p>
  <h4>Keterkaitan</h4><p>Digunakan saat melakukan sampling tekstur pada seluruh shader Bab 6–12. Rujukan: Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Mencampur konfigurasi filter di dalam kode C++ dan lupa mengikat <code>SamplerState</code> pada slot register yang dirujuk HLSL.</p>
  </details>
  <details>
  <summary><h3>F. Sinkronisasi Memori: Read-After-Write dan Memory Barrier</h3></summary>
  <p><strong>Catatan:</strong> Menjamin urutan eksekusi penulisan SSBO/gambar dari satu shader telah selesai terlihat oleh shader berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan barrier yang tepat untuk mencegah data balap (<em>race condition</em>) dan kedipan acak.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>memoryBarrierBuffer()</code>, <code>glMemoryBarrier</code>; HLSL <code>GroupMemoryBarrierWithGroupSync()</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe sinkronisasi: antar-thread dalam satu workgroup (<code>barrier()</code>) vs antar-dispatch penuh pada API host.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menganggap eksekusi GPU selesai berurutan hanya karena urutan baris kode dispatch berurutan; selalu pasang barrier pada perpindahan status <em>Write → Read</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat compute shader A memperbarui posisi 100.000 partikel di SSBO dan vertex shader B langsung menggambarnya, tanpa <code>SHADER_STORAGE_BARRIER_BIT</code> sebagian partikel akan dibaca di posisi lama atau nol (berkedip). Latihan: bedakan fungsi <code>barrier()</code> dan <code>memoryBarrierShared()</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi queue async-compute multi-engine penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib keamanan Compute Shader Bab 13–14. Rujukan: Khronos Group (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memanggil <code>barrier()</code> di dalam cabang <code>if</code> yang hanya dijalankan sebagian thread workgroup sehingga menyebabkan GPU hang (deadlock).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tekstur di dalam Shader: Sampling, Atlas, dan Bindless</h2></summary>
<p><strong>Catatan:</strong> Bab ini berfokus pada sintaksis shader saat membaca berbagai jenis tekstur, termasuk LOD eksplisit, triplanar, dan array tekstur.</p>
  <details>
  <summary><h3>A. Fungsi Sampling GLSL vs HLSL (Sample, SampleLevel, SampleGrad)</h3></summary>
  <p><strong>Catatan:</strong> Memilih fungsi pembacaan tekstur yang tepat berdasarkan keberadaan turunan quad 2x2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari artefak LOD rusak dengan memakai <code>textureLod</code> atau <code>SampleLevel</code> di dalam vertex/compute shader.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>texture, textureLod, textureGrad, texelFetch</code>; HLSL <code>Sample, SampleLevel, SampleGrad, Load</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Vertex shader dan compute shader <strong>tidak memiliki quad 2x2</strong> sehingga fungsi sampling otomatis (<code>texture/Sample</code>) dilarang atau dikembalikan mip 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>SampleLevel(s, uv, 0)</code> untuk pembacaan tekstur tinggi (displacement) di vertex shader dan <code>Load(int3(x,y,0))</code> untuk post-processing 1:1.</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam fragment shader, membaca <em>shadow map</em> atau <em>LUT BRDF</em> memakai <code>texelFetch</code>/<code>Load</code> melewati interpolasi dan filter mipmap sekaligus sehingga lebih akurat untuk nilai diskrit. Latihan: sebutkan fungsi GLSL dan HLSL untuk membaca tekstur dengan turunan UV manual.</p>
  <h4>Batas Cakupan</h4><p>Teori piramida mipmap dan wrapping telah dibahas tuntas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada shader material Bab 7–8 dan post-processing Bab 12. Rujukan: Khronos Group (2023); Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Memanggil <code>texture()</code> biasa di dalam percabangan divergen atau loop yang berubah panjang tiap piksel.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Texture Array, Cubemap, dan Volume 3D</h3></summary>
  <p><strong>Catatan:</strong> Mengakses sumber daya tekstur multi-layer, kubus lingkungan, dan voxel 3D dari kode shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan dimensi vektor koordinat untuk setiap jenis tekstur.</p>
  <h4>Poin bahasan</h4><p><code>sampler2DArray</code> (<code>vec3(u,v,layer)</code>), <code>samplerCube</code> (<code>vec3 dir</code>), <code>sampler3D</code> (<code>vec3 uvw</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk <code>Texture2DArray</code>, indeks lapisan dibulatkan ke bilangan bulat terdekat: <code>layer = floor(w + 0.5)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih <code>Texture2DArray</code> dibanding atlas 2D untuk tekstur medan (terrain) karena setiap lapisan mendukung mipmapping dan repeating penuh tanpa artefak <em>texture bleeding</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skybox cubemap, gunakan arah pandang <code>normalize(vWorldDir)</code> langsung sebagai koordinat sampling <code>texture(uSkyCube, dir)</code> tanpa perlu menghitung proyeksi UV equirectangular di shader. Latihan: mengapa lapisan pada <code>Texture2DArray</code> tetap membutuhkan resolusi identik?</p>
  <h4>Batas Cakupan</h4><p>Pembuatan dan konvolusi IBL cubemap telah dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk shader terrain dan skybox Bab 7–9. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi atau mengalikan indeks lapisan array dengan <code>1/N</code> seperti koordinat UV padahal lapisan diindeks integer $0, 1, \dots, N-1$.</p>
  </details>
  <details>
  <summary><h3>C. Dekode Normal Map dan Pembangunan Basis TBN di Shader</h3></summary>
  <p><strong>Catatan:</strong> Mengubah warna normal map ruang tangen menjadi normal dunia tanpa artefak akibat normalisasi ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ortogonalisasi Gram-Schmidt pada vektor tangen dan normal terinterpolasi.</p>
  <h4>Poin bahasan</h4><p>Vektor <code>vNormal</code>, <code>vTangent</code>, tanda handedness <code>vTangent.w</code>, dan matriks <code>mat3(T, B, N)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{n}_{\text{ts}} = 2\,\mathbf{c}_{\text{tex}} - 1$; $\mathbf{T} = \mathrm{normalize}(\mathbf{T}_0 - (\mathbf{T}_0\cdot\mathbf{N})\mathbf{N})$; $\mathbf{B} = (\mathbf{N} \times \mathbf{T})\cdot\text{sign}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dekode kanal tekstur ruang linier, kalikan skala kekuatan normal pada komponen XY saja (<code>n.xy *= strength</code>), lalu normalisasi ulang sebelum dikalikan matriks TBN.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk texel normal map netral <code>(0.5, 0.5, 1.0)</code>, dekode menghasilkan <code>(0.0, 0.0, 1.0)</code>. Jika skala <code>strength = 2.0</code> diterapkan pada texel miring <code>(0.6, 0.5, 0.98)</code> $\to$ <code>(0.2, 0.0, 0.96)</code>, setelah diskalakan menjadi <code>normalize(0.4, 0.0, 0.96)</code> $\approx$ <code>(0.385, 0.0, 0.923)</code>. Latihan: sebutkan dampak lupa memakai tanda <code>tangent.w</code> pada mesh karakter simetris (mirrored UV).</p>
  <h4>Batas Cakupan</h4><p>Detail format BC5/RG dan MikkTSpace telah dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan langsung ke shader PBR Bab 7. Rujukan: Mikkelsen (2008).</p>
  <h4>Kesalahan umum</h4><p>Melakukan transformasi normal map dengan matriks TBN yang tidak ortogonal pada permukaan lengkung tajam sehingga pencahayaan miring.</p>
  </details>
  <details>
  <summary><h3>D. Implementasi Triplanar Mapping di Fragment Shader</h3></summary>
  <p><strong>Catatan:</strong> Membungkus tekstur pada tebing vertikal dan mesh prosedural tanpa memerlukan koordinat UV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bobot sumbu X, Y, Z dari normal dunia yang dipangkatkan ketajaman blending.</p>
  <h4>Poin bahasan</h4><p>Posisi dunia <code>p</code>, normal dunia <code>n</code>, skala <code>s</code>, dan eksponen ketajaman <code>k</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{w} = \frac{|\mathbf{n}|^k}{|\mathbf{n}_x|^k + |\mathbf{n}_y|^k + |\mathbf{n}_z|^k}$; warna $= w_x T(p_{zy}\cdot s) + w_y T(p_{xz}\cdot s) + w_z T(p_{xy}\cdot s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $k = 4$–$8$ untuk transisi tegas antar muka batu tanpa efek bayangan buram ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada normal dinding miring $45^\circ$ yaitu $\mathbf{n}=(0,707, 0,707, 0)$ dengan ketajaman $k=4$: $|\mathbf{n}|^4 = (0,25, 0,25, 0)$, setelah dibagi jumlah total $0,5$ diperoleh bobot $(0,5, 0,5, 0,0)$. Latihan: hitung bobot untuk $\mathbf{n}=(0,6, 0,8, 0)$ dengan $k=2$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan Whiteout vs RNM secara teori telah dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk shader lingkungan/terrain Bab 11. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai koordinat lokal tanpa transformasi saat objek berputar/berpindah (atau sebaliknya memakai posisi dunia pada objek bergerak sehingga tekstur terlihat meluncur).</p>
  </details>
  <details>
  <summary><h3>E. Tekstur Bindless (Descriptor Indexing) untuk Draw Call Massif</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan batas slot tekstur tradisional (16–32 slot) dengan mengakses ribuan tekstur lewat indeks array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara penyimpanan <code>uTextures[]</code> global beserta ekstensi <code>nonuniformEXT</code>.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>GL_EXT_nonuniform_qualifier</code>; HLSL <code>NonUniformResourceIndex(id)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemanggilan aman: <code>texture(uTextures[nonuniformEXT(matID)], uv)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bungkus indeks tekstur yang berpotensi berbeda antar piksel dalam satu warp memakai <code>nonuniformEXT</code> / <code>NonUniformResourceIndex</code> agar driver melakukan iterasi serial aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu draw call besar yang menggambar 200 properti gedung berbeda memakai tekstur berbeda, pendekatan tradisional terpaksa memecah menjadi 200 draw call; pendekatan bindless cukup 1 draw call dengan membaca <code>matID</code> per objek. Latihan: sebutkan risiko jika lupa menulis <code>nonuniformEXT</code> saat <code>matID</code> bervariasi di dalam satu warp.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen descriptor pool tingkat rendah Vulkan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik instancing Subbab 3.E. Rujukan: Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan <em>descriptor indexing</em> tanpa mengecek dukungan kapabilitas perangkat keras terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Shader Pencahayaan Klasik dan PBR Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengimplementasikan model pencahayaan Blinn-Phong dan PBR Cook-Torrance GGX lengkap di dalam fragment shader.</p>
  <details>
  <summary><h3>A. Implementasi Shader Blinn-Phong (Ambient, Diffuse, Specular)</h3></summary>
  <p><strong>Catatan:</strong> Menulis model pencahayaan ringan klasik sebagai titik awal sebelum beralih ke PBR fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung setengah-vektor <code>H</code>, suku Lambertian, dan kilau specular ber-eksponen shininess.</p>
  <h4>Poin bahasan</h4><p>Arah cahaya <code>L</code>, arah pandang <code>V</code>, normal <code>N</code>, setengah-vektor <code>H = normalize(L + V)</code>, dan eksponen $p$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C = k_a L_a + \max(N\cdot L, 0)\,k_d L_d + \big(\max(N\cdot H, 0)\big)^p\,k_s L_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi ulang vektor <code>vNormal</code> di awal fragment shader karena interpolasi linear antar-simpul memperpendek panjang vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $N=(0,1,0)$, $L=(0,1,0)$, $V=(0,1,0)$ ($N\cdot L = N\cdot H = 1$), $k_a=0,1$, $k_d=0,6$, $k_s=0,3$, dan $L_a=L_d=L_s=1$: warna akhir $= 0,1 + 0,6 + 0,3 = 1,0$. Latihan: hitung nilai specular jika $N\cdot H = 0,9$ dan eksponen $p=32$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan fisika mikrofaset (lihat Subbab 7.B).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembanding menuju PBR Subbab 7.B. Rujukan: Blinn (1977).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan normalisasi <code>vNormal</code> hasil interpolasi sehingga permukaan lengkung menampilkan pita gelap palsu.</p>
  </details>
  <details>
  <summary><h3>B. Shader PBR Cook-Torrance GGX Lengkap (Direct Lighting)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan model fisik metal-roughness PBR ke kode GLSL/HLSL yang hemat ALU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan fungsi <code>D_GGX</code>, <code>G_Smith</code>, dan <code>F_Schlick</code> dengan konservasi energi.</p>
  <h4>Poin bahasan</h4><p>Albedo linier, <code>metallic</code>, <code>roughness</code> ($\alpha = r^2$), dan $F_0 = \mathrm{mix}(0,04, \text{albedo}, \text{metallic})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_o = \left(k_d \frac{\text{albedo}}{\pi} + \frac{D\,G\,F}{4\,(N\cdot V)(N\cdot L) + \epsilon}\right) L_i\,(N\cdot L)$ dengan $k_d = (1 - F)(1 - \text{metallic})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga nilai penyebut dengan tambahan epsilon kecil (mis. $10^{-4}$) serta jepit <code>roughness</code> minimal (mis. $0,045$) agar puncak specular tidak meledak <code>Inf</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada logam murni (<code>metallic=1.0</code>) dengan albedo emas <code>(1.0, 0.71, 0.29)</code>, diperoleh $k_d = 0$ (tidak ada komponen difus sama sekali) dan $F_0 = (1.0, 0.71, 0.29)$. Pada plastik merah (<code>metallic=0.0</code>), $F_0 = (0.04, 0.04, 0.04)$ (kilau putih netral). Latihan: hitung $F_0$ untuk material transisi <code>metallic=0.5</code> dengan albedo $(0,8, 0,4, 0,2)$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan teoretis penuh PBR dan IBL telah dituntaskan pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti shader material game modern. Rujukan: Karis (2013); Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan epsilon pada penyebut $4(N\cdot V)(N\cdot L)$ sehingga piksel tepat di siluet berubah menjadi blok hitam <code>NaN</code>.</p>
  </details>
  <details>
  <summary><h3>C. Attenuasi Lampu Titik, Lampu Sorot (Spot), dan Multi-Lampu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pelemahan jarak fisik kuadrat terbalik beserta kerucut halus untuk lampu sorot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan fungsi <em>smooth falloff</em> berjangkauan terbatas (range windowing) agar lampu tidak bercahaya tak hingga.</p>
  <h4>Poin bahasan</h4><p>Jarak lampu $d$, radius batas $R$, sudut dalam $\cos\theta_{\text{in}}$, dan sudut luar $\cos\theta_{\text{out}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A(d) = \frac{\mathrm{clamp}(1 - (d/R)^4, 0, 1)^2}{d^2 + 1}$; $I_{\text{spot}} = \mathrm{clamp}\left(\frac{\cos\theta - \cos\theta_{\text{out}}}{\cos\theta_{\text{in}} - \cos\theta_{\text{out}}}, 0, 1\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi loop lampu per fragmen atau gunakan pembagian kluster layar (tiled/clustered) agar biaya shader tidak meledak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lampu titik radius $R=10\text{ m}$ pada jarak $d=5\text{ m}$: $(d/R)^4 = 0,0625$, pembilang $(1-0,0625)^2 \approx 0,8789$, penyebut $25+1=26$, sehingga $A \approx 0,0338$. Latihan: berapa nilai attenuasi tepat di $d = R = 10\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Culling Clustered Forward+ sisi CPU.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada loop cahaya fragment shader. Rujukan: Karis (2013).</p>
  <h4>Kesalahan umum</h4><p>Memakai attenuasi linear $1 - d/R$ polos untuk lampu PBR sehingga cahaya terasa datar buatan dan tidak realistis.</p>
  </details>
  <details>
  <summary><h3>D. Shader Pencahayaan Lingkungan (IBL Sampling Split-Sum)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hasil PBR cahaya langsung dengan refleksi langit melalui irradiance map, prefiltered cubemap, dan BRDF LUT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tingkat mipmap refleksi dari nilai roughness serta menghitung kontribusi Fresnel dengan kekasaran.</p>
  <h4>Poin bahasan</h4><p>Vektor pantul $\mathbf{R} = \mathrm{reflect}(-\mathbf{V}, \mathbf{N})$, <code>uIrradianceMap</code>, <code>uPrefilterMap</code>, dan <code>uBRDFLut</code>.</p>
  <h4>Definisi &amp; notasi</h4><p><code>lod = roughness * MAX_REFLECTION_LOD;</code> <code>specular = prefiltered * (F * envBRDF.x + envBRDF.y);</code></p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>F_SchlickRoughness</code> agar permukaan kasar tidak memancarkan rim refleksi putih menyilaukan pada sudut pandang miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>MAX_REFLECTION_LOD = 4.0</code> dan material memiliki <code>roughness = 0.75</code>, shader mengambil sampel refleksi pada <code>lod = 3.0</code> (sangat kabur halus). Pada cermin (<code>roughness = 0.0</code>), shader mengambil mip <code>0.0</code> paling tajam. Latihan: mengapa <code>envBRDF</code> dibaca memakai koordinat <code>(NdotV, roughness)</code>?</p>
  <h4>Batas Cakupan</h4><p>Pra-perhitungan konvolusi cubemap GGX telah dibahas penuh di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan realisme logam dan plastik di shader PBR. Rujukan: Karis (2013).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai mipmap konstan <code>0.0</code> untuk refleksi semua benda sehingga dinding beton kasar tampak seperti cermin berkabut.</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan Artefak Shadow Acne dan Sampling PCF di Shader</h3></summary>
  <p><strong>Catatan:</strong> Membaca peta kedalaman bayangan (shadow map) secara aman dan menghaluskan tepi bayangan bertangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan normal bias dan kernel Percentage-Closer Filtering (PCF) $3\times 3$.</p>
  <h4>Poin bahasan</h4><p>Koordinat ruang lampu <code>projCoords</code>, bias kemiringan $\max(b_1(1 - N\cdot L), b_0)$, dan <code>sampler2DShadow</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji bayangan: <code>shadow = currentDepth - bias &gt; closestDepth ? 1.0 : 0.0;</code> lalu rata-ratakan 9 sampel tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mode <code>Clamp to Border</code> dengan warna putih $(1,0)$ pada tekstur shadow map agar objek di luar frustum lampu tidak selalu berada di dalam bayangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kernel PCF $3\times 3$, jika 6 dari 9 sampel berada di luar bayangan dan 3 tertutup, faktor kecerahan adalah $6/9 \approx 0,667$ (tepi bayangan lembut). Latihan: mengapa bias harus dinaikkan saat sudut datang sinar semakin sejajar permukaan ($N\cdot L \to 0$)?</p>
  <h4>Batas Cakupan</h4><p>Detail pembuatan Cascaded Shadow Maps (CSM) sisi CPU dicakup pada literatur rendering lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi integrasi cahaya langsung dan bayangan pada Bab 7. Rujukan: Akenine-Möller et al. (2018), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan bias tetap terlalu besar sehingga bayangan terpisah melayang dari kaki karakter (<em>peter panning</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Shader Prosedural, Noise, dan Pola Matematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi pembuatan tekstur sintetis murni dari kode matematika di GPU untuk efek awan, api, marmer, dan perisai energi.</p>
  <details>
  <summary><h3>A. Fungsi Hash GPU Deterministik Tanpa Tekstur</h3></summary>
  <p><strong>Catatan:</strong> Membangkitkan bilangan acak semu cepat dan bebas pola kisi per piksel langsung di ALU shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penggunaan fungsi <code>sin</code> ber-frekuensi tinggi yang presisinya pecah pada perangkat GPU seluler.</p>
  <h4>Poin bahasan</h4><p>Hash integer PCG/Wang atau hash pecahan bebas-sinus (Dave Hoskins).</p>
  <h4>Definisi &amp; notasi</h4><p><code>p = fract(p * 0.1031); p += dot(p, p.yzx + 33.33); return fract((p.x + p.y) * p.z);</code></p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hash integer berbasis bitwise (<code>^, *, &gt;&gt;</code>) bila target shader mendukung instruksi integer 32-bit cepat untuk hasil identik lintas vendor GPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi hash klasik <code>fract(sin(dot(uv, vec2(12.9898, 78.233))) * 43758.5453)</code> sering menampilkan pita belang pada GPU mobile berpresisi 16-bit akibat error periodik <code>sin</code> besar. Versi bebas-sinus bekerja stabil di mana pun. Latihan: sebutkan mengapa RNG berbasis <code>uTime</code> mentah tidak boleh dikalikan angka jutaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkit angka kriptografi aman.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan baku seluruh noise Bab 8. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan <code>sin(x * 1e5)</code> sebagai hash acak sehingga visual hancur menjadi garis-garis kotak di GPU AMD/Apple/Adreno.</p>
  </details>
  <details>
  <summary><h3>B. Implementasi Value Noise, Gradient Noise, dan Simplex di Shader</h3></summary>
  <p><strong>Catatan:</strong> Menyusun blok noise 2D/3D mulus di GLSL/HLSL dengan biaya pembacaan ALU terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan interpolasi kuintik Perlin dengan hash sudut kisi.</p>
  <h4>Poin bahasan</h4><p>Indeks sel <code>i = floor(p)</code>, fraksi <code>f = fract(p)</code>, dan kurva fade <code>f*f*f*(f*(f*6-15)+10)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva fade di $t=0,5$ bernilai $0,5$; turunannya di $t=0$ dan $t=1$ sama-sama bernilai $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 2D noise di fragment shader untuk pola datar; untuk 3D noise beroktaf banyak, pertimbangkan memanggangnya (bake) ke tekstur 3D sekali di awal aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t=0,2$, kurva kubik lama ($3t^2-2t^3$) memberi $0,104$, sedangkan kurva kuintik Perlin ($6t^5-15t^4+10t^3$) memberi $0,05792$—menjaga kelengkungan batas sel jauh lebih lembut. Latihan: hitung nilai kurva kuintik pada $t=0,5$ dan $t=0,8$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan teori noise murni telah diulas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi fBM dan domain warping pada Subbab 8.C dan 8.D. Rujukan: Perlin (2002).</p>
  <h4>Kesalahan umum</h4><p>Memakai koordinat integer tak dibungkus sehingga indeks melampaui presisi float saat kamera berjalan sangat jauh.</p>
  </details>
  <details>
  <summary><h3>C. Fractal Brownian Motion (fBM) dan Pengaturan Oktaf</h3></summary>
  <p><strong>Catatan:</strong> Menumpuk beberapa lapis noise berfrekuensi naik dan amplitudo turun untuk membentuk awan, asap, atau kontur gunung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel parameter <em>lacunarity</em> ($\approx 2$) dan <em>gain/persistence</em> ($\approx 0,5$).</p>
  <h4>Poin bahasan</h4><p>Jumlah oktaf $N$, amplitudo awal $a_0$, frekuensi awal $f_0$, pengali frekuensi $L$, dan pengali amplitudo $g$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{fBM}(p) = \sum_{i=0}^{N-1} a_0 g^i\,\mathrm{noise}(f_0 L^i p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar sedikit arah koordinat dengan matriks rotasi $2\times 2$ di antara tiap oktaf untuk menyamarkan pola sumbu kisi ortogonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $a_0=0,5$ dan $g=0,5$ untuk 4 oktaf, jumlah amplitudo maksimumnya adalah $0,5 + 0,25 + 0,125 + 0,0625 = 0,9375$ (selalu terbatas di bawah $1,0$). Latihan: hitung batas jumlah amplitudo maksimum untuk 5 oktaf dengan $a_0=0,5, g=0,5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis medan tinggi erosi hidrolik CPU.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada efek atmosfer dan perisai Bab 8–11. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 10–12 oktaf fBM pada jarak jauh sehingga frekuensi paling tinggi memicu <em>aliasing</em> berkedip (<em>shimmering</em>).</p>
  </details>
  <details>
  <summary><h3>D. Domain Warping untuk Pola Organik (Marmer, Lava, Nebula)</h3></summary>
  <p><strong>Catatan:</strong> Menggeser koordinat input sebuah fBM menggunakan keluaran fBM lainnya untuk menghasilkan bentuk pusaran organik kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun komposisi berjenjang $f(p + w \cdot q(p))$ yang memikat secara visual.</p>
  <h4>Poin bahasan</h4><p>Kekuatan distorsi <code>warpStrength</code>, vektor offset <code>q = vec2(fbm(p), fbm(p + c))</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{hasil} = \mathrm{fBM}\big(p + w \cdot [\mathrm{fBM}(p), \mathrm{fBM}(p + (5,2, 1,3))]\big)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Animasikan offset konstan dengan <code>uTime</code> lambat agar lava atau kabut magis tampak mengalir hidup tanpa berpindah batas kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika evaluasi luar memanggil 2 fBM (masing-masing 4 oktaf) dan evaluasi akhir 4 oktaf, total biaya adalah $12$ evaluasi noise per piksel—sehingga ideal dipakai untuk efek fokus utama atau resolusi setengah layar. Latihan: berapa kali evaluasi noise jika dilakukan <em>domain warping</em> dua tingkat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi fluida Navier-Stokes fisik (lihat Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik favorit shader artist dan demoscene. Rujukan: Quilez (2020).</p>
  <h4>Kesalahan umum</h4><p>Memakai koordinat konstan sama persis untuk kedua komponen <code>q.x</code> dan <code>q.y</code> sehingga seluruh pola hanya tertarik miring di diagonal $45^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Pola Geometris Tajam dan Tiling Ulang Berbasis Fract</h3></summary>
  <p><strong>Catatan:</strong> Membentuk kisi kotak, lingkaran berulang, pola heksagonal, dan radar antarmuka tanpa tekstur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan indeks sel (<code>floor</code>) dari koordinat lokal terpusat (<code>fract - 0.5</code>).</p>
  <h4>Poin bahasan</h4><p>Koordinat berulang <code>id = floor(uv * N)</code>; <code>local = fract(uv * N) - 0.5</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak lingkaran di dalam sel: <code>d = length(local) - r;</code>; tepi tajam AA: <code>smoothstep(w, -w, d)</code> dengan <code>w = fwidth(d)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>id</code> sebagai masukan hash agar setiap ubin dalam kisi memiliki warna, rotasi, atau fase kedipan unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pola titik $10\times 10$ pada UV $[0,1]^2$, titik $(0,35, 0,72)$ jatuh di sel <code>id = (3, 7)</code> dengan koordinat lokal <code>(0.5 - 0.5, 0.2 - 0.5) = (0.0, -0.3)</code> sehingga berjarak $0,3$ dari pusat sel. Latihan: hitung <code>id</code> dan <code>local</code> untuk titik $(0,81, 0,14)$ pada kisi $5\times 5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis SVG vektor di luar prinsip SDF.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jalan masuk ke Signed Distance Fields Bab 9. Rujukan: Quilez (2020).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ambang tetap seperti <code>step(0.25, d)</code> tanpa <code>fwidth</code> sehingga tepi pola terlihat bergerigi parah saat diperkecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Signed Distance Fields (SDF) 2D dan Raymarching 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi jarak bertanda untuk merender bentuk geometris tajam tanpa poligon maupun teknik Sphere Tracing di dalam fragment shader.</p>
  <details>
  <summary><h3>A. Primitif SDF 2D dan Anti-Aliasing Berbasis fwidth</h3></summary>
  <p><strong>Catatan:</strong> Menulis rumus jarak bertanda tepat untuk lingkaran, kotak bersudut bulat, dan segmen garis di 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merender bentuk tajam resolusi-independen lengkap dengan garis tepi (outline) dan bayangan lembut.</p>
  <h4>Poin bahasan</h4><p>Nilai jarak $d$: $d &lt; 0$ di dalam bentuk, $d = 0$ di tepi, $d &gt; 0$ di luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran: $d = \|\mathbf{p}\| - r$. Kotak: $\mathbf{q} = |\mathbf{p}| - \mathbf{b}$; $d = \|\max(\mathbf{q}, 0)\| + \min(\max(q_x, q_y), 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>w = fwidth(d)</code> lalu pakai <code>smoothstep(w, -w, d)</code> untuk isian tajam, dan <code>smoothstep(w, -w, abs(d) - t)</code> untuk garis tepi setebal $2t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kotak setengah-ukuran $\mathbf{b} = (2, 1)$: titik uji $(3, 1)$ memberi $\mathbf{q}=(1,0) \Rightarrow d=1,0$ (di luar 1 unit). Titik $(0, 0)$ memberi $\mathbf{q}=(-2,-1) \Rightarrow d=-1,0$ (di dalam 1 unit dari tepi atas/bawah). Latihan: hitung $d$ untuk titik $(2, 2)$ pada kotak yang sama.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan tekstur MSDF untuk font telah dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penggabungan CSG 2D/3D pada Subbab 9.B dan 9.C. Rujukan: Quilez (2020).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan <code>smoothstep</code> tanpa memanfaatkan <code>fwidth</code> sehingga tebal garis tepi berubah drastis pada layar beresolusi berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Operasi Boolean CSG dan Smooth Minimum (smin)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan, memotong, dan mengiris bentuk-bentuk SDF secara aljabar maupun meleburnya dengan transisi halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan operator <code>min</code> (union), <code>max</code> (intersect), dan <code>smin</code> polinomial.</p>
  <h4>Poin bahasan</h4><p>Dua jarak $d_1, d_2$ dan parameter kehalusan $k &gt; 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Union: $\min(d_1, d_2)$; Subtract: $\max(d_1, -d_2)$; Intersect: $\max(d_1, d_2)$. Smooth union: $h = \mathrm{clamp}(0,5 + 0,5(d_2-d_1)/k, 0, 1)$, $\mathrm{smin} = \mathrm{mix}(d_2, d_1, h) - k\,h(1-h)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa <code>smin</code> menghasilkan jarak yang sedikit lebih kecil dari jarak Euclidean sebenarnya; kecilkan langkah raymarching bila $k$ sangat besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila dua lingkaran sama jaraknya ($d_1=d_2=0,1$) dengan $k=0,2$: maka $h=0,5$, sehingga $\mathrm{smin} = 0,1 - 0,2(0,25) = 0,05$ (permukaan melebur maju sejauh $0,05$ unit membentuk leher mulus). Latihan: hitung <code>smin</code> saat $d_1=0,0, d_2=0,4, k=0,2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas CSG pohon poligon mesh B-Rep.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada raymarching efek cairan/organik Subbab 9.C. Rujukan: Quilez (2020).</p>
  <h4>Kesalahan umum</h4><p>Menyusun operasi <em>smooth union</em> dengan parameter $k = 0$ sehingga terjadi pembagian dengan nol.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma Sphere Tracing (Raymarching SDF 3D)</h3></summary>
  <p><strong>Catatan:</strong> Melacak sinar di dalam fragment shader fullscreen quad menggunakan batas aman jarak dari fungsi SDF adegan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melangkah maju tepat sejauh jarak aman $d(\mathbf{p})$ hingga mengenai permukaan atau melampaui batas maksimum.</p>
  <h4>Poin bahasan</h4><p>Asal sinar <code>ro</code>, arah <code>rd</code>, jarak tempuh <code>t</code>, batas <code>MAX_STEPS</code>, dan ambang hit <code>EPS</code>.</p>
  <h4>Definisi &amp; notasi</h4><p><code>for (int i=0; i&lt;MAX_STEPS; i++) { float d = map(ro + rd * t); if (d &lt; EPS) break; t += d; if (t &gt; MAX_DIST) break; }</code></p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi langkah maksimum (mis. 64–128) dan jarak potong <code>MAX_DIST</code> agar sinar yang meleset tipis di tepi objek tidak memperlambat GPU secara ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar menuju bola radius $1,0$ di jarak $5,0$ dari kamera: pada $t=0$, $d = 4,0$ sehingga langsung melompat ke $t=4,0$. Di sana $d = 0,0 &lt; \text{EPS}$—tepat menyentuh permukaan hanya dalam <strong>2 iterasi</strong>! Latihan: sebutkan kasus di mana sphere tracing membutuhkan puluhan langkah kecil berurutan.</p>
  <h4>Batas Cakupan</h4><p>Ray tracing BVH segitiga offline telah dibahas pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar estimasi normal &amp; bayangan lembut SDF Subbab 9.D–9.E. Rujukan: Hart (1996).</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi jarak yang melebih-lebihkan jarak sebenarnya (mis. akibat skala non-seragam) sehingga sinar menembus menembusi dinding tipis.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Normal Analitik vs Tetrahedron Beda Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung normal permukaan pada titik temu raymarching untuk keperluan pencahayaan PBR/Blinn-Phong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode 4-sampel tetrahedron yang lebih hemat dibanding 6-sampel beda hingga tengah.</p>
  <h4>Poin bahasan</h4><p>Ukuran langkah kecil $h \approx 0,001$ dan empat vektor sudut tetrahedron $\mathbf{k}_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{n} = \mathrm{normalize}\big(\sum_{i=0}^3 \mathbf{k}_i\,d(\mathbf{p} + h\mathbf{k}_i)\big)$ dengan $\mathbf{k} \in \{(1,-1,-1),(-1,-1,1),(-1,1,-1),(1,1,1)\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan trik kompilator untuk mencegah inlining berlebihan pada loop agar ukuran kode instruksi tetap ringkas di GPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Dibanding metode central difference 6 pembacaan ($+x,-x,+y,-y,+z,-z$), metode tetrahedron hanya mengevaluasi fungsi <code>map()</code> sebanyak <strong>4 kali</strong> (hemat $33\%$) dengan akurasi visual setara. Latihan: mengapa $h$ yang terlalu besar (mis. $0,5$) membuat sudut kotak raymarching tampak membulat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan gradien otomatis dual numbers.</p>
  <h4>Keterkaitan</h4><p>Mengaktifkan pencahayaan lengkap pada hasil raymarching Subbab 9.C. Rujukan: Quilez (2020).</p>
  <h4>Kesalahan umum</h4><p>Memilih $h$ terlalu kecil (mis. $10^{-8}$) pada float 32-bit sehingga terjadi pembatalan angka desimal dan normal berubah acak berbintik.</p>
  </details>
  <details>
  <summary><h3>E. Soft Shadows dan Ambient Occlusion Murah pada SDF</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan bayangan bertepi lembut dan peneduhan sudut celah hanya dengan beberapa sampel tambahan di sekitar titik hit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus jarak-ke-lebar sinar pada penelusuran bayangan SDF.</p>
  <h4>Poin bahasan</h4><p>Faktor ketajaman bayangan <code>k</code>, jarak tempuh <code>t</code>, dan radius bola pengecekan AO.</p>
  <h4>Definisi &amp; notasi</h4><p>Soft shadow: $\mathrm{res} = \min\big(\mathrm{res}, k \cdot d(\mathbf{p} + t\mathbf{l}) / t\big)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi langkah bayangan lembut (mis. 16–32 langkah) serta tambahkan offset awal <code>t = 0.02</code> agar tidak langsung terhalang permukaan sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $t = 2,0$ dari titik hit, bila sinar bayangan melewati jarak $d = 0,25$ dari bola penghalang dengan ketajaman $k = 4$, rasio $k\cdot d/t = 4(0,25)/2 = 0,5$ (setengah terang / penumbra lembut). Latihan: apa dampak menaikkan nilai $k$ dari $4$ ke $32$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Screen-Space Ambient Occlusion (SSAO) rasterisasi penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup blok shader prosedural dan SDF Bab 8–9. Rujukan: Quilez (2020).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <code>d</code> negatif tanpa memutus loop bayangan segera ke $0,0$ sehingga bayangan merembes terang di dalam objek padat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Efek Visual Real-Time (VFX) dan Shader Gaya Artistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik shader populer untuk game modern seperti efek Fresnel hologram, dissolve noise, outline, dan cel-shading.</p>
  <details>
  <summary><h3>A. Efek Fresnel Rim Light dan Perisai Energi Hologram</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti tepi siluet objek menghadap miring ke kamera untuk efek magis, kaca, atau energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor rim dari sudut antara normal dunia dan arah pandang kamera.</p>
  <h4>Poin bahasan</h4><p>Normal satuan $\mathbf{N}$, arah pandang $\mathbf{V}$, serta eksponen ketajaman $p$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{rim} = \big(1 - \mathrm{saturate}(\mathbf{N}\cdot\mathbf{V})\big)^p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan faktor rim dengan warna emisi terang dan garis pindai (<em>scanlines</em>) berbasis <code>sin(pos.y * freq - uTime)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathbf{N}\cdot\mathbf{V} = 0,2$ dengan $p=3$: rim $= 0,8^3 = 0,512$. Pada bagian tengah bola ($\mathbf{N}\cdot\mathbf{V} = 1,0$), rim $= 0,0$. Latihan: hitung nilai rim pada $\mathbf{N}\cdot\mathbf{V}=0,5$ untuk $p=2$ dan $p=4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Fresnel Schlick fisik PBR untuk logam (lihat Bab 7).</p>
  <h4>Keterkaitan</h4><p>Teknik cepat untuk perisai sci-fi dan penanda seleksi objek. Rujukan: Akenine-Möller et al. (2018), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan <code>saturate/clamp</code> sebelum memangkatkan nilai negatif sehingga muncul bercak hitam <code>NaN</code> di tepi siluet.</p>
  </details>
  <details>
  <summary><h3>B. Efek Dissolve (Terbakar/Melebur) Berbasis Tekstur Noise</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan objek secara bertahap dengan tepi bara menyala memakai ambang pemotongan pada noise 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan nilai noise dengan parameter <code>uThreshold</code> dan menyalakan pita emisi di sekitar tepi.</p>
  <h4>Poin bahasan</h4><p>Nilai noise $n \in [0,1]$, ambang batas $t \in [0,1]$, dan lebar tepi bara $w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Buang fragmen jika $n &lt; t$; nyalakan tepi bara jika $t \le n \le t + w$ memakai <code>smoothstep(t + w, t, n)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan warna emisi tepi ($&gt;1,0$) agar memicu efek glow <em>bloom</em> pada tahap post-processing Bab 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $t = 0,4$ dan $w = 0,1$: piksel dengan $n = 0,35$ dibuang, piksel dengan $n = 0,45$ menyala $50\%$ bara oranye, dan piksel $n = 0,70$ tampil utuh. Latihan: sebutkan mengapa <code>discard</code> pada efek dissolve dapat menurunkan efisiensi Early-Z.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi partikel abu setelah objek terbakar.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan fungsi <code>discard/clip</code> Subbab 4.B. Rujukan: Akenine-Möller et al. (2018), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai tekstur noise berformat sRGB tanpa penyesuaian sehingga laju kecepatan melebur terasa melambat di akhir animasi.</p>
  </details>
  <details>
  <summary><h3>C. Cel-Shading (Toon Shading) dan Deteksi Garis Tepi (Outline)</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan gaya animasi kartun/anime dengan mengkuantisasi pencahayaan difus dan menggambar kontur luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik <em>inverted hull</em> di vertex shader maupun deteksi tepi Sobel di layar.</p>
  <h4>Poin bahasan</h4><p>Intensitas $N\cdot L$, fungsi tangga <code>floor/step</code> atau ramp 1D, dan lebar outline.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantisasi 3 tingkat: $I = \mathrm{floor}(\mathrm{saturate}(N\cdot L) \cdot 3) / 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>inverted hull</em>: gambar pass pertama dengan <em>front-face culling</em> sambil mendorong simpul sedikit searah normal (<code>pos += normal * thickness</code>) berwarna hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kuantisasi 3 tingkat, nilai $N\cdot L = 0,2$ turun ke $0,0$ (bayangan gelap), $0,5$ menjadi $0,5$ (midtone), dan $0,9$ menjadi $1,0$ (terang). Latihan: sebutkan kelemahan teknik <em>inverted hull</em> pada kotak bersudut $90^\circ$ tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rigging ekspresi wajah 2D khusus anime.</p>
  <h4>Keterkaitan</h4><p>Digunakan luas pada game bergaya NPR (Non-Photorealistic Rendering). Rujukan: Akenine-Möller et al. (2018), Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mendorong simpul sepanjang normal wajah datar yang belum di-smooth sehingga sudut kotak terpisah berlubang.</p>
  </details>
  <details>
  <summary><h3>D. Shader Air Interaktif Sederhana (Depth Intersection &amp; Refleksi)</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan busa putih di garis pantai dangkal serta refraksi warna air berdasarkan kedalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kedalaman layar di belakang air dengan kedalaman permukaan air itu sendiri.</p>
  <h4>Poin bahasan</h4><p>Kedalaman dasar <code>sceneDepth</code> (linier), kedalaman air <code>waterDepth</code>, dan selisih <code>depthDiff</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{foam} = 1 - \mathrm{smoothstep}(0, w_{\text{foam}}, \text{sceneDepth} - \text{waterDepth})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan depth non-linier $[0,1]$ ke jarak kamera linier dalam meter terlebih dahulu sebelum dikurangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dasar kolam berada $5,2\text{ m}$ dari kamera dan permukaan air di $5,0\text{ m}$, selisihnya $0,2\text{ m}$; dengan lebar busa $0,5\text{ m}$, garis tepi pantai menyala putih terang. Latihan: sebutkan masalah visual jika membandingkan depth buffer non-linier mentah secara langsung.</p>
  <h4>Batas Cakupan</h4><p>Simulasi gelombang FFT dan caustics volume penuh berada di luar bab ini.</p>
  <h4>Keterkaitan</h4><p>Berpadu dengan pembacaan depth Subbab 4.E dan post-processing Bab 12. Rujukan: Finch (2004).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membaca color framebuffer target yang sama yang sedang ditulis saat menggambar air transparan.</p>
  </details>
  <details>
  <summary><h3>E. Efek Distorsi Layar, Kaca Buram, dan Chromatic Aberration</h3></summary>
  <p><strong>Catatan:</strong> Menggeser koordinat UV pembacaan layar untuk efek panas api, gelombang ledakan, atau lensa kaca tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai normal/noise sebagai offset kecil $\Delta uv$ lalu memisahkan kanal RGB untuk dispersi ringan.</p>
  <h4>Poin bahasan</h4><p>Vektor offset distorsi $d$, kekuatan refraksi $s$, dan tiga pembacaan warna kanal R, G, B.</p>
  <h4>Definisi &amp; notasi</h4><p>$R = T(uv + d\cdot s_R)$, $G = T(uv)$, $B = T(uv - d\cdot s_B)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan mode <code>Clamp to Edge</code> pada render target layar agar offset tepi tidak menarik piksel dari sisi berseberangan layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layar $1920\times 1080$, pergeseran $s_R = 0,002$ menggeser kanal merah sejauh $3,84$ piksel ke kanan dan biru $3,84$ piksel ke kiri—cukup untuk efek kaca sci-fi halus tanpa membuat mata pusing. Latihan: mengapa distorsi tepi layar harus diredam di dekat batas $[0,1]$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas refraksi spektral fisik kaca tebal (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju rantai Post-Processing penuh Bab 12. Rujukan: Akenine-Möller et al. (2018), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pergeseran chromatic aberration berlebihan ke seluruh layar sehingga teks antarmuka pengguna menjadi kabur ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Geometry Shader dan Tessellation Pipeline</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tahap pemrosesan geometri dinamis GPU seperti amplifikasi primitif serta subdivisi permukaan adaptif di hardware.</p>
  <details>
  <summary><h3>A. Arsitektur dan Keterbatasan Performa Geometry Shader</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara geometry shader menerima satu primitif utuh lalu memancarkan primitif baru (mis. billboard atau garis normal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari biaya serialisasi buffer perangkat keras yang membuat geometry shader dihindari untuk beban tinggi.</p>
  <h4>Poin bahasan</h4><p>Deklarasi <code>layout(triangles) in; layout(triangle_strip, max_vertices = N) out;</code> dan <code>EmitVertex()</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap tambahan output puncak memperbesar trafik memori internal antar-stage rasterizer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan geometry shader hanya untuk visualisasi debug (garis vektor normal) atau efek kecil; untuk partikel besar gunakan <em>instancing</em> atau <em>compute shader</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memvisualisasikan 2 simpul garis per vertex normal dari sebuah mesh 10.000 segitiga mudah dilakukan di 1 geometry shader debug tanpa membangun buffer garis terpisah di CPU. Latihan: mengapa <em>geometry shader</em> jarang digunakan untuk menghasilkan jutaan helai rumput pada game modern?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur Mesh Shader / Amplification Shader generasi terbaru secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding performa terhadap instancing Subbab 3.E. Rujukan: Khronos Group (2023), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyetel <code>max_vertices</code> ratusan kali lipat melebihi kebutuhan nyata sehingga performa turun drastis di semua GPU.</p>
  </details>
  <details>
  <summary><h3>B. Tessellation Control / Hull Shader dan Faktor Subdivisi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara dinamis seberapa halus sebuah patch segitiga atau quad akan dipecah berdasarkan jarak kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur nilai <code>gl_TessLevelOuter</code> dan <code>gl_TessLevelInner</code> dari jarak patch ke kamera.</p>
  <h4>Poin bahasan</h4><p>Patch 4 simpul (quad) atau 3 simpul (triangle), tingkat luar (outer), dan tingkat dalam (inner).</p>
  <h4>Definisi &amp; notasi</h4><p>Level dinamis: $L = \mathrm{mix}(L_{\max}, L_{\min}, \mathrm{clamp}(d / d_{\max}, 0, 1))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung level tepi (outer) berdasarkan posisi titik tengah tepi yang dibagi bersama dua patch bertetangga agar tidak terbentuk retakan (<em>cracks</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bidang terrain yang dekat kamera ($d=5\text{ m}$) diberi level subdivisi $16$ ($16\times 16 \times 2 = 512$ segitiga), sedangkan di kejauhan ($d=100\text{ m}$) turun ke level $1$ ($2$ segitiga saja). Latihan: sebutkan penyebab munculnya garis celah tipis antar dua patch terrain saat berdekatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva NURBS kompleks atau subdivisi Catmull-Clark penuh.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan langsung dengan tahap Tessellation Evaluation Subbab 11.C. Rujukan: Akenine-Möller et al. (2018), Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung faktor tessellation luar menggunakan titik pusat patch alih-alih titik tengah masing-masing tepi sehingga patch tetangga tidak menyambung rapat.</p>
  </details>
  <details>
  <summary><h3>C. Tessellation Evaluation / Domain Shader dan Displacement Mapping</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi posisi akhir dan normal simpul hasil pecahan subdivisi serta mendorongnya memakai peta ketinggian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpolasi koordinat barysentrik atau bilinear patch <code>gl_TessCoord</code>.</p>
  <h4>Poin bahasan</h4><p>Koordinat patch <code>(u, v)</code>, sampel <code>textureLod(uHeightMap, uv, 0)</code>, dan faktor skala tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{p}' = \mathbf{p} + \mathbf{n} \cdot h(u, v) \cdot s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>textureLod</code> pada level 0 (atau kalkulasi mip manual) karena tahap evaluasi tessellation tidak memiliki quad layar 2x2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada terrain seluas $100\text{ m}\times 100\text{ m}$ dengan peta tinggi $s = 12\text{ m}$, piksel putih ($h=1,0$) naik tepat $12\text{ m}$ membentuk puncak bukit nyata yang mengubah siluet cakrawala. Latihan: sebutkan perbedaan visual utama <em>displacement mapping</em> dibanding <em>bump/normal mapping</em>.</p>
  <h4>Batas Cakupan</h4><p>Teori sampling peta tinggi dan normal map dasar telah dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi blok tessellation terrain Subbab 11.B. Rujukan: Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung ulang normal map atau gradien peta tinggi setelah posisi simpul terangkat sehingga gunung tampak datar pencahayaannya.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Mesh Shader dan Task/Amplification Shader</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pengganti modern pipeline vertex-geometry-tessellation berbasis kelompok thread mirip compute shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep pengelompokan mesh kecil (meshlets: mis. 64 simpul / 126 segitiga).</p>
  <h4>Poin bahasan</h4><p>Meshlet, <em>Task/Amplification Shader</em> (culling per-meshlet), dan <em>Mesh Shader</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu workgroup Task Shader dapat membuang seluruh meshlet terhalang (frustum/occlusion/backface cone culling) sebelum masuk tahap rasterisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan meshlet untuk aset ber-detail ekstrem (ratusan juta poligon) pada DirectX 12 Ultimate atau Vulkan modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah patung berisi $100.000$ segitiga dipecah menjadi $\approx 800$ meshlet berukuran 126 segitiga, satu tahap Task Shader dapat langsung melompati separuh belakang patung yang membelakangi kamera. Latihan: sebutkan dua keuntungan mesh shader dibanding pipeline klasik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma virtual geometry Nanite secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup evolusi tahap geometri modern GPU. Rujukan: NVIDIA (2024).</p>
  <h4>Kesalahan umum</h4><p>Membuat ukuran meshlet terlalu besar melampaui kapasitas shared memory workgroup perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Strategi LOD Geometri dan Frustum Culling Berbasis Shader</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepadatan segitiga per piksel layar tetap seimbang agar rasterizer tidak kewalahan oleh sub-pixel triangles.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan batas jarak kamera dengan uji kotak AABB terhadap 6 bidang frustum kamera.</p>
  <h4>Poin bahasan</h4><p>Enam bidang frustum $\mathbf{n}_i \cdot \mathbf{p} + d_i \ge 0$ dan radius bola pembatas $R$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola berada di luar bidang $i$ bila $\mathbf{n}_i \cdot \mathbf{c} + d_i &lt; -R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan culling di CPU untuk jumlah objek kecil (&lt; 1000) dan pindah ke Compute Shader + <code>DrawIndirect</code> untuk puluhan ribu objek dunia terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan kota dengan 20.000 tiang lampu dan pohon, frustum culling di compute shader membuang rata-rata $60\%$–$75\%$ objek di belakang kamera hanya dalam hitungan puluhan mikrodetik sebelum draw call dikirim. Latihan: sebutkan masalah performa rasterizer jika banyak segitiga berukuran lebih kecil dari $1\times 1$ piksel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hierarchical Z-buffer occlusion culling penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Bab 11 dengan Compute Shader Bab 13. Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai bounding box yang terlalu ketat tanpa margin saat vertex shader melakukan animasi angin/gelombang sehingga objek berkedip hilang di tepi layar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Post-Processing Pass dan Fullscreen Shader</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan penulisan shader layar penuh untuk efek kamera modern seperti Bloom, Gaussian Blur terpisah, SSAO, serta Tone Mapping.</p>
  <details>
  <summary><h3>A. Fullscreen Triangle vs Fullscreen Quad</h3></summary>
  <p><strong>Catatan:</strong> Menggambar satu segitiga raksasa menutup layar tanpa vertex buffer untuk efisiensi pass post-processing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi klip dan UV langsung dari <code>gl_VertexID</code> / <code>SV_VertexID</code>.</p>
  <h4>Poin bahasan</h4><p>Tiga simpul: $(-1,-1)$, $(3,-1)$, dan $(-1,3)$ dengan UV $(0,0)$, $(2,0)$, $(0,2)$.</p>
  <h4>Definisi &amp; notasi</h4><p><code>uv = vec2((id &lt;&lt; 1) &amp; 2, id &amp; 2); gl_Position = vec4(uv * 2.0 - 1.0, 0.0, 1.0);</code></p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu segitiga besar daripada dua segitiga quad agar tidak terjadi garis diagonal tempat dua quad tumpang tindih membuang efisiensi quad 2x2 GPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <code>id = 0, 1, 2</code>, keluaran posisi klip adalah $(-1,-1)$, $(3,-1)$, dan $(-1,3)$; setelah di-clip perangkat keras ke kotak $[-1,1]^2$, seluruh layar tertutup tepat 100% dengan UV $[0,1]^2$. Latihan: hitung nilai <code>uv</code> dan <code>gl_Position</code> untuk <code>id = 1</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbedaan orientasi sumbu Y framebuffer (lihat Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi pola standar seluruh efek Subbab 12.B–12.E. Rujukan: Akenine-Möller et al. (2018), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>backface culling</em> tanpa memperhatikan urutan lilitan simpul (winding order) segitiga layar penuh sehingga layar tampak hitam kosong.</p>
  </details>
  <details>
  <summary><h3>B. Gaussian Blur Terpisah (Separable Two-Pass Blur)</h3></summary>
  <p><strong>Catatan:</strong> Memangkas kompleksitas konvolusi 2D dari kuadratik $O(N^2)$ menjadi linier $O(2N)$ melalui pemisahan pass horizontal dan vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bobot Gaussian ternormalisasi serta optimasi <em>bilinear tap</em> di GPU.</p>
  <h4>Poin bahasan</h4><p>Kernel 1D selebar $2r+1$, standar deviasi $\sigma$, dan dua render target ping-pong.</p>
  <h4>Definisi &amp; notasi</h4><p>$G(x) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{x^2}{2\sigma^2}\right)$; total bobot dinormalisasi agar $\sum G_i = 1,0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pass 1: konvolusi horizontal dari RT A ke RT B. Pass 2: konvolusi vertikal dari RT B kembali ke RT A.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk radius $r=5$ (kernel $11\times 11$): konvolusi 2D langsung butuh $121$ pembacaan tekstur/piksel, sedangkan blur terpisah hanya butuh $11 + 11 = 22$ pembacaan (<strong>$5,5\times$ lebih cepat</strong>). Dengan trik offset bilinear, jumlah itu turun lagi menjadi $\approx 12$ pembacaan! Latihan: berapa penghematan rasio untuk kernel $15\times 15$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter bilateral pemandu normal untuk denoising ray tracing (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk bloom Subbab 12.C dan Depth of Field. Rujukan: Akenine-Möller et al. (2018), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi ulang bobot kernel Gaussian terpotong sehingga gambar secara bertahap menjadi semakin gelap setiap kali di-blur.</p>
  </details>
  <details>
  <summary><h3>C. Efek Bloom Modern (Threshold, Downsample, dan Upsample)</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan pendar cahaya alami lensa kamera pada permukaan sangat terang ($L &gt; 1,0$) memakai rantai mipmap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan <em>soft threshold</em> serta filter Kawase/13-tap downsample bebas kedipan (<em>Karis average</em>).</p>
  <h4>Poin bahasan</h4><p>Luminansi HDR, kurva soft-knee threshold, rantai 5–6 tingkat mip setengah ukuran, dan pencampuran aditif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencampuran akhir: $C_{\text{out}} = \mathrm{mix}(C_{\text{scene}}, C_{\text{bloom}}, k_{\text{strength}})$ atau aditif berbobot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan bobot kebalikan luminansi ($1/(1+Y)$) pada downsample tingkat pertama agar satu piksel kilau terang tidak berkedip meledak menjadi kotak besar (firefly shimmer).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lampu neon bernilai HDR $8,0$ dan ambang bloom adalah $1,0$, rantai 5 level downsample menghasilkan pendaran lebar merata hingga radius puluhan piksel di layar tanpa biaya kernel blur raksasa. Latihan: mengapa efek bloom sebaiknya dievaluasi <em>sebelum</em> tone mapping LDR?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvolusi FFT lensa fisik kompleks.</p>
  <h4>Keterkaitan</h4><p>Terpadu langsung dengan tahap tone mapping Subbab 12.D. Rujukan: Jimenez (2014).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan bloom di atas warna LDR yang sudah terpotong di $[0,1]$ sehingga kertas putih biasa ikut bercahaya buram.</p>
  </details>
  <details>
  <summary><h3>D. Tone Mapping Shader, Koreksi Gamma, dan Color Grading (LUT 3D)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi buffer HDR linier menjadi sinyal LDR layar sambil menerapkan gaya warna sinematik melalui tabel 3D LUT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan operator ACES/Reinhard di fragment shader lalu mengonversi ke sRGB.</p>
  <h4>Poin bahasan</h4><p>Tekstur <code>sampler3D uColorLUT</code> ($32^3$ atau $64^3$), eksposur <code>uExposure</code>, dan gamma sRGB.</p>
  <h4>Definisi &amp; notasi</h4><p><code>c = vec3(1.0) - exp(-hdrColor * uExposure);</code> atau kurva aproksimasi Narkowicz ACES; lalu <code>texture(uColorLUT, clamp(c, 0.0, 1.0))</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perkalian eksposur terlebih dahulu, baru tone mapping, baru LUT 3D, dan terakhir konversi/dithering ke layar 8-bit.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menaikkan <code>uExposure</code> sebesar $+1\text{ EV}$, pengali linier menjadi $2^1 = 2,0\times$ lebih terang; menurunkan $-2\text{ EV}$ menjadi $0,25\times$. Satu LUT 3D $32^3$ hanya membutuhkan $128\text{ KiB}$ VRAM (RGBA8) namun mampu merepresentasikan kurva kontras dan gradasi warna apa pun dalam 1 bacaan tekstur! Latihan: hitung pengali linier untuk $+3\text{ EV}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian matematis ruang warna ACEScg penuh dicakup pada Buku 03 dan Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup urutan visual akhir sebelum tampil ke monitor. Rujukan: Akenine-Möller et al. (2018), Bab 8 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan gamma sRGB ganda (sekali manual <code>pow(c, 1/2.2)</code> dan sekali lagi lewat framebuffer <code>GL_FRAMEBUFFER_SRGB</code>) sehingga seluruh gambar tampak pucat berkabut.</p>
  </details>
  <details>
  <summary><h3>E. Screen-Space Ambient Occlusion (SSAO) Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menaksir peneduhan sudut sempit secara waktu nyata dengan membandingkan kedalaman sampel belahan bola sekitar piksel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutar kernel sampel menggunakan tekstur noise $4\times 4$ untuk mengubah pola pita menjadi derau halus yang mudah di-blur.</p>
  <h4>Poin bahasan</h4><p>Posisi ruang kamera $\mathbf{p}_v$, normal $\mathbf{n}_v$, radius uji $R$, dan 16–32 sampel kernel acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiap sampel $\mathbf{s}_i$: proyeksikan ke UV layar, baca depth, hitung kontribusi penutupan bila sampel berada di depan permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan <em>range check</em> berbasis <code>smoothstep</code> agar objek latar belakang yang sangat jauh tidak ikut memancarkan halo gelap di tepi karakter depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan 16 sampel kernel ber-radius $0,5\text{ m}$ pada resolusi setengah layar diikuti pass blur tepi-sadar hanya memakan sebagian kecil milidetik tetapi langsung menegaskan kedalaman setiap sudut dinding dan bawah meja. Latihan: sebutkan penyebab munculnya halo hitam tipis di sekitar siluet karakter pada SSAO polos.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik GTAO penuh atau ray-traced AO (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Melengkapi fitur kualitas visual pass layar penuh Bab 12. Rujukan: Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan radius uji dengan vektor normal sehingga bagian dalam dinding datar ikut mengalami peneduhan palsu sebesar $50\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Compute Shader: Arsitektur Dispatch dan Shared Memory</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka pintu pemrograman GPU serbaguna (GPGPU) memakai compute shader untuk memproses gambar, buffer, dan data paralel.</p>
  <details>
  <summary><h3>A. Anatomi Compute Shader: Workgroup, Local Size, dan ID Global</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ruang masalah 1D/2D/3D menjadi kelompok thread (workgroups) yang dieksekusi paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah dispatch workgroup dengan pembulatan ke atas agar seluruh elemen tercakup.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>layout(local_size_x=16, local_size_y=16) in;</code>; HLSL <code>[numthreads(16,16,1)]</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah grup: $G_x = \lceil W / L_x \rceil = \lfloor (W + L_x - 1) / L_x \rfloor$. Global ID: <code>gl_GlobalInvocationID</code> / <code>SV_DispatchThreadID</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasang penjaga batas (<code>if (id.x &gt;= width || id.y &gt;= height) return;</code>) di baris awal kernel bila dimensi input bukan kelipatan bulat <code>local_size</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memproses gambar $1920\times 1080$ dengan <code>local_size = (16, 16, 1)</code>: $G_x = \lceil 1920/16 \rceil = 120$ dan $G_y = \lceil 1080/16 \rceil = 68$ (total $8.160$ workgroup; $1088$ baris diproses dengan 8 baris ekstra dijaga <code>return</code>). Latihan: hitung $(G_x, G_y)$ untuk resolusi $1280\times 720$ dengan grup $8\times 8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas CUDA/OpenCL khusus komputasi ilmiah luar grafika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh aplikasi paralel Bab 13 dan 14. Rujukan: Khronos Group (2023); Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan guard batas ketika $1080$ tidak habis dibagi $16$ sehingga menulis ke memori di luar batas tekstur (crash GPU).</p>
  </details>
  <details>
  <summary><h3>B. Shared Memory (groupshared) dan Pengurangan Latensi Global</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan data bersama berkecepatan tinggi di dalam chip SRAM workgroup agar tidak membaca tekstur/VRAM berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pola <em>tiling</em> pada filter gambar untuk memuat ubin sekali per workgroup.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>shared vec4 tile[18][18];</code>; HLSL <code>groupshared float4 tile[18][18];</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi akses shared memory puluhan kali lebih cepat daripada global memory VRAM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tiap thread memuat elemen (plus 1 piksel <em>halo</em> tepi) ke shared memory. Langkah 2: panggil <code>barrier()</code>. Langkah 3: hitung filter dari array SRAM lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada filter blur $3\times 3$ di atas blok $16\times 16$ (256 piksel): tanpa shared memory terjadi $256\times 9 = 2.304$ bacaan tekstur global; dengan ubin $18\times 18$ di SRAM hanya dibutuhkan $324$ bacaan global (<strong>$7,1\times$ lebih hemat</strong>)! Latihan: berapa ukuran array shared memory bila filter selebar $5\times 5$ (radius 2) pada grup $16\times 16$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi <em>bank conflicts</em> tingkat rendah secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik kunci performa compute shader Bab 13–14. Rujukan: NVIDIA (2024).</p>
  <h4>Kesalahan umum</h4><p>Membaca data milik thread tetangga dari <code>shared</code> sebelum seluruh thread menyelesaikan penulisan dan melewati <code>barrier()</code>.</p>
  </details>
  <details>
  <summary><h3>C. Operasi Atomik (AtomicAdd, AtomicMax) dan Histogram GPU</h3></summary>
  <p><strong>Catatan:</strong> Menangani penulisan bersamaan ke satu lokasi memori yang sama secara aman dari ribuan thread sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun histogram luminansi 256-bin untuk sistem auto-exposure menggunakan shared memory privat.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>atomicAdd(dst, val)</code>; HLSL <code>InterlockedAdd(dst, val)</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan histogram lokal per-workgroup di <code>shared uint bins[256]</code>, baru gabungkan sekali ke buffer global di akhir shader untuk mengurangi kemacetan atomik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari atomik langsung ke satu alamat global dari jutaan piksel secara serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada layar 1080p (2 juta piksel), melakukan <code>atomicAdd</code> langsung ke 256 bin global memicu jutaan antrean tabrakan; memakainya di shared memory lokal lalu menggabung hanya $8.160$ hasil grup memangkas kontensi global lebih dari $200\times$. Latihan: mengapa auto-exposure kamera memerlukan histogram luminansi logaritmik alih-alih linier?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma prefix-sum scan penuh multi-level.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk sistem HDR auto-exposure dan culling Bab 14. Rujukan: Akenine-Möller et al. (2018), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <code>bins[i] += 1</code> biasa pada buffer bersama sehingga hasil hitungan hilang akibat <em>race condition</em>.</p>
  </details>
  <details>
  <summary><h3>D. Image Load/Store (RWTexture2D) dan Pemrosesan Citra Tanpa Rasterizer</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan menulis piksel langsung pada objek tekstur berformat eksplisit di dalam compute shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kualifikator akses (<code>readonly/writeonly</code>) dan format (<code>rgba16f</code>) yang tepat.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>layout(rgba16f, binding=0) uniform image2D</code> + <code>imageLoad/imageStore</code>; HLSL <code>RWTexture2D&lt;float4&gt;</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi baca/tulis memakai indeks bilangan bulat <code>ivec2</code>, bukan UV $[0,1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan compute shader untuk downsample mipmap kustom, kompresi tekstur runtime, atau konvolusi IBL karena lebih fleksibel dibanding membuat pass render framebuffer penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembuatan rantai mipmap untuk tekstur $1024\times 1024$ bisa diselesaikan hanya dengan satu dispatch compute shader SPD (Single Pass Downsampler) memakai shared memory daripada 10 kali ganti target framebuffer. Latihan: sebutkan syarat format tekstur agar dapat dipakai sebagai <code>image2D</code> tulis-baca.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi driver format aliasing tingkat rendah.</p>
  <h4>Keterkaitan</h4><p>Dipakai bersama simulasi grid fluida Bab 14. Rujukan: Khronos Group (2023), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengikat tekstur berformat <code>SRGB</code> langsung ke <code>imageStore</code> di OpenGL yang tidak mengizinkannya.</p>
  </details>
  <details>
  <summary><h3>E. Indirect Dispatch dan Pipeline GPU-Driven Rendering</h3></summary>
  <p><strong>Catatan:</strong> Membiarkan compute shader menghitung jumlah objek yang lolos uji dan langsung mengisi argumen <em>draw call</em> untuk GPU sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari sinkronisasi baca-balik (<em>CPU readback</em>) yang memutus paralelisme CPU-GPU.</p>
  <h4>Poin bahasan</h4><p>Struct argumen <code>DrawIndexedIndirectCommand</code> (<code>indexCount, instanceCount, firstIndex, ...</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Compute shader melakukan <code>atomicAdd(cmd.instanceCount, 1)</code> setiap kali objek lolos frustum/occlusion culling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menaruh argumen draw di buffer GPU, CPU cukup mengirim satu perintah <code>DrawIndirect</code> tanpa pernah menunggu hasil perhitungan culling.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan hutan 50.000 pohon, pipeline GPU-driven menghemat jutaan baris overhead CPU dan menghilangkan <em>pipeline stall</em> akibat <code>glGetBufferSubData</code>. Latihan: sebutkan bahaya performa dari melakukan readback buffer hasil culling kembali ke CPU di setiap frame.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail orkestrasi Vulkan ExecuteCommands penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka simulasi GPU interaktif Bab 14. Rujukan: Akenine-Möller et al. (2018), Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa mereset <code>instanceCount = 0</code> di awal setiap frame sehingga jumlah objek yang digambar terus mengganda tanpa henti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Simulasi Partikel GPU dan Efek Interaktif Compute</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan Compute Shader, SSBO, dan Instancing untuk menjalankan ratusan ribu partikel dan simulasi grid 2D secara waktu nyata.</p>
  <details>
  <summary><h3>A. Sistem Partikel GPU dengan Double-Buffered SSBO</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui posisi, kecepatan, dan umur ratusan ribu partikel paralel tanpa menyentuh CPU per-frame.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan teknik <em>ping-pong buffer</em> agar penulisan state baru tidak mengganggu pembacaan state lama.</p>
  <h4>Poin bahasan</h4><p>Struct <code>Particle { vec4 posAge; vec4 velLife; }</code> (32 byte) pada buffer A dan B.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi Euler semi-implisit: $\mathbf{v}_{t+\Delta t} = \mathbf{v}_t + \mathbf{g}\,\Delta t$; $\mathbf{p}_{t+\Delta t} = \mathbf{p}_t + \mathbf{v}_{t+\Delta t}\,\Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di setiap frame, tukar peran buffer baca dan buffer tulis setelah compute shader selesai lalu gambar langsung sebagai billboard instanced.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan $1.000.000$ partikel berformat 32 byte/partikel hanya membutuhkan $32\text{ MB}$ VRAM per buffer ($64\text{ MB}$ ping-pong)—sangat ringan bagi GPU modern dan jauh lebih cepat dari loop CPU. Latihan: hitung posisi jatuh bebas $y$ setelah $2$ langkah $\Delta t=0,1\text{ s}$ bila $y_0=10, v_0=0, g=-10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solver tumbukan kain/benda lunak penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan SSBO Subbab 5.C dan Instancing Subbab 3.E. Rujukan: Akenine-Möller et al. (2018), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai <code>deltaTime</code> mentah tak dibatasi sehingga saat frame tersendat ($\Delta t = 1\text{ s}$), seluruh partikel langsung meledak menembus lantai.</p>
  </details>
  <details>
  <summary><h3>B. Billboard Partikel dan Animasi Flipbook (Sprite Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Mengorientasikan setiap partikel quad agar selalu menghadap kamera serta memutar urutan frame ledakan/asap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor sumbu kanan dan atas kamera dari matriks View langsung di vertex shader.</p>
  <h4>Poin bahasan</h4><p>Vektor <code>camRight = vec3(view[0][0], view[1][0], view[2][0])</code>; indeks frame sprite <code>idx</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi sudut quad: $\mathbf{p}_w = \mathbf{c} + (q_x\cdot\text{camRight} + q_y\cdot\text{camUp})\cdot \text{size}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan interpolasi halus (<em>frame blending</em>) antara frame <code>idx</code> dan <code>idx+1</code> agar animasi asap lambat tidak tampak patah-patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada flipbook $4\times 4$ (16 frame), frame ke-6 (indeks mulai 0) berada di kolom <code>6 % 4 = 2</code> dan baris <code>6 / 4 = 1</code> dengan ukuran sel $(0,25, 0,25)$, sehingga rentang UV adalah $u \in [0,50, 0,75]$. Latihan: tentukan rentang kolom dan baris untuk frame ke-11.</p>
  <h4>Batas Cakupan</h4><p>Penanganan gutter/half-texel correction atlas telah dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Dipadukan dengan pembaruan posisi Subbab 14.A. Rujukan: Akenine-Möller et al. (2018), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>depth write off</em> pada partikel asap semi-transparan sehingga muncul garis batas kotak hitam di sekitar partikel.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi Grid 2D (Game of Life &amp; Difusi Reaksi) di GPU</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pembaruan status selular atau efek kimia Gray-Scott secara paralel memakai dua tekstur ping-pong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi rumus Laplacian 2D diskrit 5-titik/9-titik ke dalam compute shader.</p>
  <h4>Poin bahasan</h4><p>Tekstur status A dan B, bobot tetangga ortogonal $0,2$ dan diagonal $0,05$, pusat $-1,0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\nabla^2 u \approx \sum w_i u(\mathbf{x}_i) - u(\mathbf{x})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bungkus akses koordinat tepi memakai mode <code>Repeat</code> (atau clamp) agar gelombang pola mengalir mulus melintasi pinggiran layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi Gray-Scott, jika nilai tengah $u=0,8$ dan rata-rata terboboti 8 tetangganya bernilai $0,6$, maka nilai Laplacian $\nabla^2 u = 0,6 - 0,8 = -0,2$ (zat mulai menyusut berdifusi ke luar). Latihan: pastikan jumlah seluruh bobot kernel 9-titik sama dengan $0,0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solver CFD tekanan Poisson 3D penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Image Load/Store Subbab 13.D. Rujukan: Akenine-Möller et al. (2018), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membaca dan menulis ke tekstur yang sama di dalam satu pass compute shader sehingga pola menjadi asimetris tidak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Riak Air Interaktif (Wave Equation 2D Ping-Pong)</h3></summary>
  <p><strong>Catatan:</strong> Membuat efek gelombang air di kolam atau jejak kaki karakter di salju dengan tekstur tinggi dua frame sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus beda hingga waktu eksplisit dengan faktor redaman kecil.</p>
  <h4>Poin bahasan</h4><p>Buffer tinggi saat ini $H_t$, sebelumnya $H_{t-1}$, tetangga $(N,S,E,W)$, dan redaman $d \approx 0,99$.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{t+1} = \Big(\frac{H_N + H_S + H_E + H_W}{2} - H_{t-1}\Big) \cdot d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah turunan spasial dari tekstur tinggi akhir menjadi normal map dinamis saat merender permukaan air.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik datar ($H_N=H_S=H_E=H_W=H_{t-1}=0$), hasil tetap $0$. Saat hujan menetes ($H_t=1,0$ di satu piksel), pada frame berikutnya energi menyebar ke 4 tetangga sebesar $0,5 \times 0,99 = 0,495$. Latihan: apa yang terjadi bila faktor redaman disetel $d = 1,05$ (&gt;1)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi fluida SPH partikel penuh.</p>
  <h4>Keterkaitan</h4><p>Berpadu dengan shader air Subbab 10.D. Rujukan: Finch (2004).</p>
  <h4>Kesalahan umum</h4><p>Memakai format tekstur <code>RGBA8</code> terpotong $[0,1]$ yang tidak mampu menyimpan amplitudo gelombang negatif.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Boids / Flocking Massal di Compute Shader</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan perilaku kawanan burung atau ikan menggunakan tiga aturan lokal: kohesi, pemisahan, dan penyelarasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan kompleksitas brute-force $O(N^2)$ terhadap percepatan kisi spasial (spatial hashing).</p>
  <h4>Poin bahasan</h4><p>Radius tetangga $R$, bobot pisah/lurus/kumpul, dan batas kecepatan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{v}' = \mathrm{clamp\_len}(\mathbf{v} + w_s\mathbf{F}_{\text{sep}} + w_a\mathbf{F}_{\text{align}} + w_c\mathbf{F}_{\text{coh}}, v_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan shared memory tiling untuk jumlah sedang (&lt; 4.096 agen) atau <em>spatial hash grid</em> untuk puluhan ribu agen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 10.000 boids, metode brute-force memerlukan $10^8$ pengecekan jarak per frame, sedangkan membagi ruang menjadi kisi $32\times 32$ memangkas pengecekan tetangga puluhan kali lipat. Latihan: sebutkan dampak bila bobot pemisahan (<code>separation</code>) terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi navigasi A* pathfinding CPU.</p>
  <h4>Keterkaitan</h4><p>Menutup blok simulasi interaktif GPU Bab 14. Rujukan: Akenine-Möller et al. (2018), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Tidak membatasi percepatan atau jarak minimum sehingga dua agen bertumpuk tepat dan memicu pembagian nol saat menghitung arah tolak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Portabilitas Lintas-API: Translasi GLSL, HLSL, dan SPIR-V</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan praktis memelihara satu basis kode shader yang dapat berjalan mulus di OpenGL, DirectX 12, Vulkan, dan WebGL.</p>
  <details>
  <summary><h3>A. Tabel Pemetaan Sintaksis &amp; Fungsi GLSL vs HLSL</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kode shader secara cepat tanpa tersandung perbedaan nama tipe, intrinsik, maupun urutan argumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa padanan fungsi <code>mix/lerp</code>, <code>fract/frac</code>, <code>mod/fmod</code>, dan <code>mat4/float4x4</code>.</p>
  <h4>Poin bahasan</h4><p>GLSL <code>vec2..4, ivec, mix, fract, inversesqrt</code>; HLSL <code>float2..4, int2..4, lerp, frac, rsqrt</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hati-hati pada <code>mod(x, y)</code> (GLSL selalu positif untuk $y&gt;0$) vs <code>fmod(x, y)</code> (HLSL mengikuti tanda $x$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fungsi pembungkus portabel seperti <code>glsl_mod(x,y) = x - y * floor(x / y)</code> saat menerjemahkan kode prosedural.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk input negatif $x = -0,2, y = 1,0$: GLSL <code>mod(-0.2, 1.0)</code> menghasilkan <code>0.8</code>, sedangkan HLSL <code>fmod(-0.2, 1.0)</code> menghasilkan <code>-0.2</code>—memicu bug pola kisi rusak! Latihan: tulis ekspresi HLSL yang selalu menghasilkan nilai positif seperti GLSL <code>mod</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas translator lintas-bahasa seperti Naga/Tint secara internal.</p>
  <h4>Keterkaitan</h4><p>Mendukung porting lintas-API Subbab 15.B–15.C. Rujukan: Khronos Group (2023); Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Mengganti <code>mod</code> langsung dengan <code>fmod</code> tanpa menguji perilaku nilai koordinat negatif.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Perkalian Matriks: Column-Major vs Row-Major</h3></summary>
  <p><strong>Catatan:</strong> Mencegah objek hilang atau terbalik akibat perbedaan urutan penyimpanan matriks antara OpenGL/GLSL dan DirectX/HLSL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan urutan argumen <code>M * v</code> vs <code>mul(v, M)</code> sesuai tata letak memori CPU.</p>
  <h4>Poin bahasan</h4><p>Konvensi matriks kolom-mayor vs baris-mayor; direktif HLSL <code>row_major/column_major</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian di GLSL: <code>gl_Position = uProj * uView * uModel * vec4(pos, 1.0);</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi satu titik uji asimetris $(1, 2, 3)$ saat menghubungkan pustaka matematika CPU (GLM/DirectXMath) ke shader.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah matriks translasi $(10, 0, 0)$ disimpan secara row-major tetapi dibaca sebagai column-major tanpa transpos, elemen $(10, 0, 0)$ jatuh ke baris ke-4 sehingga mengacaukan pembagi perspektif $w$ dan membuat mesh menghilang. Latihan: sebutkan mengapa <code>#pragma pack_matrix(row_major)</code> berguna pada HLSL.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar proyeksi ruang klip.</p>
  <h4>Keterkaitan</h4><p>Menghindari bug paling sering saat porting engine lintas-API. Rujukan: Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Melakukan transpos dua kali (sekali di CPU dan sekali lagi di flag kompiler) sehingga kembali salah arah.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Ruang Klip NDC: OpenGL [-1,1] vs Vulkan/DirectX [0,1]</h3></summary>
  <p><strong>Catatan:</strong> Menangani perbedaan rentang sumbu kedalaman Z serta arah sumbu Y layar antar API grafis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan proyeksi matriks dan fungsi rekonstruksi posisi dari depth buffer.</p>
  <h4>Poin bahasan</h4><p>OpenGL: $z \in [-1, 1]$, $+Y$ ke atas; DirectX: $z \in [0, 1]$, $+Y$ ke atas (UV $+Y$ ke bawah); Vulkan: $z \in [0, 1]$, $+Y$ ke bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi NDC OpenGL ke DirectX/Vulkan: $z_{\text{dx}} = 0,5 z_{\text{gl}} + 0,5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan makro/uniform penanda API untuk memilih rumus konversi saat merekonstruksi posisi dunia dari <code>gl_FragCoord.z</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika depth buffer Vulkan $[0,1]$ keliru dibaca dengan rumus OpenGL ($z \cdot 2 - 1$), objek di dekat kamera ($z=0,1$) akan dianggap di $-0,8$ belakang bidang tengah, merusak SSAO dan bayangan. Latihan: hitung nilai $z_{\text{gl}}$ yang setara dengan $z_{\text{dx}} = 0,25$.</p>
  <h4>Batas Cakupan</h4><p>Rincian asal UV tekstur telah dituntaskan pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan portabilitas Bab 15. Rujukan: Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan arah sumbu Y layar di Vulkan sehingga seluruh efek post-processing tampil terbalik vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Alur HLSL → SPIR-V via DXC dan SPIRV-Cross</h3></summary>
  <p><strong>Catatan:</strong> Mengelola satu basis kode shader tunggal HLSL yang dikompilasi ke DirectX 12 (DXIL), Vulkan (SPIR-V), dan Metal (MSL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan atribut <code>[[vk::binding(b, s)]]</code> dan alat <code>dxc</code> + <code>SPIRV-Cross</code>.</p>
  <h4>Poin bahasan</h4><p>Kompiler Microsoft <code>dxc -spirv</code>, SPIR-V, dan SPIRV-Cross untuk menghasilkan GLSL/MSL.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu sumber <code>.hlsl</code> $\to$ <code>DXIL</code> (DX12), <code>SPIR-V</code> (Vulkan), dan <code>MSL/GLSL</code> via SPIRV-Cross.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan konvensi slot binding konsisten (mis. <code>b</code> cbuffer, <code>t</code> texture, <code>s</code> sampler, <code>u</code> UAV) di seluruh proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Studio game lintas-platform menghemat separuh biaya pemeliharaan shader karena perbaikan bug pencahayaan cukup dilakukan di satu berkas <code>pbr.hlsl</code> sebelum dikompilasi ulang ke semua platform. Latihan: sebutkan mengapa <em>shader permutation</em> tetap perlu dikendalikan agar ukuran binary tidak membengkak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pipeline kompilasi Slang modern secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar industri produksi game modern. Rujukan: Microsoft (2024); Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Memakai ekstensi vendor-spesifik yang tidak memiliki padanan di target SPIR-V sehingga gagal saat ekspor lintas-platform.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Varian (Permutations / #define) dan Uber-Shader</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi ledakan kombinatorial varian shader akibat banyaknya opsi material (fog, shadow, normal map, skinning).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah total permutasi dan memangkasnya memakai <em>branching</em> seragam atau <em>specialization constants</em>.</p>
  <h4>Poin bahasan</h4><p>Fitur opsional $K$ (boolean); jumlah permutasi maksimum $2^K$; SPIR-V specialization constants.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat $12$ sakelar boolean independen, jumlah varian mencapai $2^{12} = 4.096$ program shader berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah fitur murah menjadi cabang <code>uniform</code>/<code>specialization constant</code> dan hanya pakai <code>#define</code> untuk perubahan struktur besar (seperti skinning tulang).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi jumlah <code>#define</code> dari 12 menjadi 6 memangkas permutasi dari $4.096$ menjadi $64$ ($64\times$ lebih sedikit waktu kompilasi dan penggunaan RAM driver). Latihan: hitung total permutasi bila ada 10 sakelar boolean.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem caching PSO disk-level API secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum optimasi dan profiling Bab 16. Rujukan: Akenine-Möller et al. (2018), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan semua kombinasi makro tanpa daftar pengecualian sehingga waktu build shader membengkak hingga berjam-jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Optimasi Performa Shader dan Profiling GPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih cara membaca bottleneck shader (ALU-bound vs bandwidth-bound), menekan tekanan register, serta memangkas overdraw.</p>
  <details>
  <summary><h3>A. Membedakan Bottleneck: ALU-Bound vs Bandwidth/Texture-Bound</h3></summary>
  <p><strong>Catatan:</strong> Mengukur apakah sebuah shader terhambat oleh hitungan matematika atau antrean pembacaan memori/tekstur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis metrik throughput tekstur, register, dan utilisasi ALU memakai GPU profiler.</p>
  <h4>Poin bahasan</h4><p>Metrik <em>Arithmetic Intensity</em> (FLOP per byte dibaca dari memori).</p>
  <h4>Definisi &amp; notasi</h4><p>Shader dengan banyak bacaan tekstur tapi sedikit operasi disebut <em>bandwidth-bound</em>; banyak fungsi <code>pow/sin/loop</code> disebut <em>ALU-bound</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji hipotesis cepat: turunkan resolusi render setengahnya atau ganti tekstur dengan warna konstan lalu ukur perubahan milidetik frame.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah pass post-processing membutuhkan $4,0\text{ ms}$ pada 4K dan turun tepat $4\times$ ke $1,0\text{ ms}$ pada 1080p, pass tersebut terikat kuat oleh <em>fillrate / bandwidth</em> fragment shader. Latihan: optimasi mana yang lebih tepat untuk shader <em>texture-bound</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas profiling CPU draw call secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan utama diagnosis Bab 16–17. Rujukan: NVIDIA (2024).</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan rumus aritmetika kecil saat GPU sebenarnya sedang menunggu pembacaan 12 tekstur 4K.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Register (Register Pressure) dan Occupancy</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana jumlah variabel lokal hidup secara bersamaan membatasi jumlah warp yang dapat bersembunyi dari latensi memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas masa hidup variabel (variable lifetime) serta memakai tipe 16-bit <code>half</code> bila presisi memadai.</p>
  <h4>Poin bahasan</h4><p>Jumlah register 32-bit per thread (VGPR/SGPR) dan persentase <em>occupancy</em> GPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu inti SM memiliki $65.536$ register dan satu shader memakai $64$ register/thread, maksimum thread aktif adalah $1024$ (32 warp). Jika melonjak ke $128$ register, occupancy jatuh setengahnya menjadi $16$ warp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari deklarasi array lokal besar yang diindeks dinamis karena akan meluap ke memori lokal lambat (<em>register spilling</em> ke VRAM).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah shader yang mengalami <em>register spilling</em> 16 byte per thread pada layar 1080p dapat melambat $3\times$–$5\times$ karena setiap pembacaan variabel lokal mendadak melintasi cache VRAM. Latihan: sebutkan dampak memindahkan sampel tekstur awal ke baris paling atas sebelum diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail hardware scheduler tiap generasi arsitektur GPU.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan penggunaan presisi Subbab 2.A. Rujukan: NVIDIA (2024).</p>
  <h4>Kesalahan umum</h4><p>Menganggap menambah banyak variabel sementara agar kode terbaca rapi tidak pernah memengaruhi alokasi register driver.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Instruksi Mahal: pow, sin, exp, dan MAD/FMA</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan instruksi <em>Fused Multiply-Add</em> (FMA) 1 siklus serta mengganti fungsi transendental mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah <code>pow(x, 2.0)</code> atau <code>pow(x, 4.0)</code> menjadi perkalian berantai.</p>
  <h4>Poin bahasan</h4><p>Instruksi 1 siklus: <code>a*b + c</code> (FMA), <code>dot</code>, <code>saturate</code>; instruksi SFU lebih lambat: <code>sin, cos, exp, log, pow</code>.</p>
  <h4>Definisi &amp; notasi</h4><p><code>pow(x, 5.0)</code> = <code>x2 = x*x; x2*x2*x;</code> (hanya 3 perkalian tanpa pemanggilan <code>exp2(5*log2(x))</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>rsqrt(x)</code> bila hanya membutuhkan $1/\sqrt{x}$; hindari memanggil <code>sqrt(x)</code> lalu membagi <code>1.0 / s</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aproksimasi Fresnel Schlick $(1 - \cos\theta)^5$, menulis perkalian berantai <code>t2=t*t; t2*t2*t;</code> lebih cepat sekaligus terhindar dari kasus tak terdefinisi <code>pow(0.0, 5.0)</code> pada beberapa driver lama. Latihan: tuliskan bentuk perkalian cepat untuk <code>pow(x, 8.0)</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kode assembly SASS/GCN manual.</p>
  <h4>Keterkaitan</h4><p>Berpadu erat dengan shader PBR Bab 7. Rujukan: Akenine-Möller et al. (2018), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai <code>pow(x, 2.2)</code> di dalam loop per-lampu alih-alih melinierisasi tekstur sekali saja via format sRGB.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi Overdraw dan Urutan Gambar (Front-to-Back Sorting)</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan jumlah eksekusi fragment shader yang akhirnya tertimpa oleh piksel lebih dekat di depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan draw call objek padat dari depan ke belakang agar unit Early-Z bekerja optimal.</p>
  <h4>Poin bahasan</h4><p>Rasio <em>Overdraw</em> $= \frac{\text{Total Fragmen Dieksekusi}}{\text{Total Piksel Layar}}$ (ideal mendekati $1,0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan mode debug additive overdraw (tiap piksel menambah $(0,1, 0, 0)$) untuk mendeteksi titik merah menyala tempat 10+ lapis daun menumpuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan <em>Z-prepass</em> (gambar kedalaman saja terlebih dahulu) bila fragment shader PBR sangat mahal dan adegan memiliki overdraw tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan hutan rimbun dengan 5 lapis pohon transparan ber-<code>discard</code>, layar 1080p bisa mengeksekusi $10+$ juta fragmen per frame (overdraw $5\times$). Memangkas area transparan kosong pada mesh daun langsung memulihkan framerate. Latihan: mengapa objek transparan tetap harus diurutkan <em>back-to-front</em>?</p>
  <h4>Batas Cakupan</h4><p>Detail pengurutan draw call sisi CPU dibahas pada buku engine grafika.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis performa fragment shader bersama Subbab 4.B. Rujukan: Akenine-Möller et al. (2018), Bab 23.</p>
  <h4>Kesalahan umum</h4><p>Menggambar dinding langit (skybox) di awal frame sebelum objek padat sehingga seluruh piksel langit yang tertutup bangunan tetap dieksekusi sia-sia.</p>
  </details>
  <details>
  <summary><h3>E. Memanfaatkan Precision Lowering dan Packed Formats</h3></summary>
  <p><strong>Catatan:</strong> Menghemat bandwidth memori tekstur dan register dengan mengemas atribut skalar ke format ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan Roughness, Metallic, dan AO ke dalam satu tekstur <code>ORM</code> (3 kanal dalam 1 bacaan).</p>
  <h4>Poin bahasan</h4><p>Tekstur gabungan <code>ORM</code> (R=AO, G=Roughness, B=Metallic) dan kompresi <code>BC7/BC5/ASTC</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan: dari 3 panggilan <code>texture()</code> terpisah (3× slot &amp; latensi cache) menjadi tepat <strong>1 panggilan</strong> <code>texture(uORM, uv)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk nilai warna HDR yang tak perlu negatif, pertimbangkan format terkompresi <code>R11G11B10F</code> (4 byte/piksel, separuh ukuran <code>RGBA16F</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah render target bloom dan refleksi dari <code>RGBA16F</code> (8 B/piksel) ke <code>R11G11B10F</code> (4 B/piksel) pada layar 4K menghemat $33,18\text{ MB}$ per target sekaligus memangkas trafik bandwidth baca/tulis sebesar $50\%$! Latihan: hitung penghematan VRAM untuk 2 target ping-pong bloom pada 1080p.</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma kompresi blok BCn/ASTC telah dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan optimasi praktis produksi game. Rujukan: Akenine-Möller et al. (2018), Bab 6 &amp; 18.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan peta data linear seperti <code>ORM</code> ke format sRGB atau mengorbankan kanal Normal Map ke format BC1 yang rendah presisinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Debugging dan Inspeksi Shader dengan RenderDoc</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan alur kerja teknis melacak bug visual shader seperti layar hitam, piksel NaN, dan kesalahan binding.</p>
  <details>
  <summary><h3>A. Menangkap Frame dan Memeriksa Pipeline State di RenderDoc</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan capture frame untuk melihat persis daftar draw call, buffer terikat, dan output tiap render target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak sumber layar hitam dari input layout vertex hingga depth/blend state.</p>
  <h4>Poin bahasan</h4><p>Alat <em>RenderDoc</em> (open-source), tab <em>Event Browser</em>, <em>Pipeline State</em>, dan <em>Texture Viewer</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa berurutan: (1) Mesh Viewer VS Input/Output, (2) Texture &amp; Sampler bindings, (3) Depth/Stencil/Blend state, (4) Pixel History.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan keluaran vertex post-transform terhadap kamera frustum; jika semua simpul berada di luar $[-1,1]$, periksa urutan matriks MVP.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah objek yang hilang misterius sering terungkap dalam 10 detik lewat tab <em>Pipeline State → Rasterizer</em> di RenderDoc ketika terlihat opsi <code>Cull Mode: Front</code> atau <code>Depth Func: Greater</code> keliru aktif. Latihan: sebutkan manfaat panel <em>Pixel History</em> untuk melacak piksel tertentu yang tampak salah warna.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas plugin profiling komersial vendor spesifik secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pemecahan masalah harian seluruh bab buku. Rujukan: RenderDoc Documentation (2024).</p>
  <h4>Kesalahan umum</h4><p>Menebak-nebak bug dengan mengubah puluhan baris shader secara acak tanpa pernah mengambil satu frame capture.</p>
  </details>
  <details>
  <summary><h3>B. Visualisasi Warna Debug untuk Vektor, UV, dan Nilai di Luar Rentang</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan variabel perantara langsung ke layar agar kesalahan matematika segera terlihat oleh mata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengembalikan <code>vec4(N * 0.5 + 0.5, 1.0)</code> untuk normal, <code>vec4(uv, 0.0, 1.0)</code> untuk UV, dan <code>fract</code> untuk jarak.</p>
  <h4>Poin bahasan</h4><p>Pewarnaan diagnostik sementara: Normal, UV, <code>NdotL</code>, Shadow mask, dan deteksi <code>NaN/Inf</code>.</p>
  <h4>Definisi &amp; notasi</h4><p><code>if (isnan(c.r) || isinf(c.r)) return vec4(1.0, 0.0, 1.0, 1.0);</code> (magenta mencolok).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu isolasi komponen satu per satu (<em>divide and conquer</em>): tampilkan albedo saja, lalu normal saja, lalu cahaya langsung saja, lalu IBL.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil visualisasi <code>vec4(vNormal * 0.5 + 0.5, 1.0)</code> menampilkan warna hitam gelap di satu sisi kotak, berarti normal belum dinormalisasi atau mengarah berlawanan ke dalam objek. Latihan: warna apa yang tampak di layar bila normal mengarah lurus ke kanan $(+1, 0, 0)$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debuggers printf perangkat keras khusus.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan metode debugging dengan uji kualitas Buku 05. Rujukan: Akenine-Möller et al. (2018), Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melihat warna debug dengan tone mapping ACES aktif sehingga nilai linear $0,5$ dan $1,0$ sulit dibedakan secara visual.</p>
  </details>
  <details>
  <summary><h3>C. Single-Step Debugging Kode Shader per Piksel</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan eksekusi satu fragmen baris demi baris di debugger GPU untuk menginspeksi nilai tepat setiap variabel lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pembagian nol, nilai negatif sebelum <code>sqrt/pow</code>, atau indeks tekstur salah.</p>
  <h4>Poin bahasan</h4><p>Breakpoints shader, daftar variabel Watch, dan perbandingan nilai sebelum/sesudah optimasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Di RenderDoc, klik kanan piksel bermasalah pada Texture Viewer lalu pilih <em>Debug Pixel</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa khusus nilai <code>NdotL</code>, penyebut Fresnel/GGX, serta hasil bacaan tekstur mentah tepat sebelum baris yang memicu perubahan aneh.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika satu piksel di sudut logam tampak berubah menjadi kotak hitam pasca-bloom, debug piksel tunggal langsung memperlihatkan bahwa <code>NdotV = 0.0</code> menghasilkan <code>0.0 / 0.0 = NaN</code> pada evaluasi BRDF. Latihan: sebutkan mengapa menyertakan debug info (<code>-Zi</code> atau <code>-g</code>) saat kompilasi shader sangat membantu debugging.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas debugging assembly ISA level instruksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi inspeksi visual Subbab 17.B. Rujukan: RenderDoc Documentation (2024).</p>
  <h4>Kesalahan umum</h4><p>Lupa mematikan optimasi ekstrem saat membutuhkan pelacakan nilai variabel sementara lokal yang sudah dilipat kompiler.</p>
  </details>
  <details>
  <summary><h3>D. Mendeteksi dan Mencegah Galat NaN, Inf, dan Presisi Float</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada piksel korup yang dapat merusak seluruh hasil efek blur atau temporal TAA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan guard numerik murah di sekitar fungsi rentan (<code>sqrt, pow, log, normalize, div</code>).</p>
  <h4>Poin bahasan</h4><p>Fungsi <code>max(x, 0.0)</code>, epsilon <code>1e-4</code>, dan sanitasi keluaran akhir.</p>
  <h4>Definisi &amp; notasi</h4><p><code>float safeSqrt(float x) { return sqrt(max(x, 0.0)); }</code>; <code>vec3 safeNorm(vec3 v) { return v / max(length(v), 1e-5); }</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji juga seluruh shader dengan sudut kamera ekstrem, jarak sangat dekat, serta objek berskala nol atau sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu piksel <code>Inf</code> di dalam input tekstur bloom akan menyebar melalui rantai 5 pass downsample menjadi blok putih pekat seluas ratusan piksel di tengah layar. Latihan: tuliskan ekspresi aman untuk menghitung <code>pow(NdotH, shininess)</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur floating-point subnormal IEEE-754 mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas seluruh rantai Post-Processing Bab 12. Rujukan: Khronos Group (2023).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan <code>if (isnan(c)) c = 0;</code> di akhir pass namun tidak memperbaiki akar rumus penyebabnya.</p>
  </details>
  <details>
  <summary><h3>E. Validasi API &amp; Shader Lintas-Vendor (NVIDIA, AMD, Intel, Mobile)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kode yang kebetulan berjalan di satu driver GPU tetapi gagal atau hitam pada vendor lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaktifkan validation layers (Vulkan Validation, D3D12 Debug Layer, OpenGL Debug Output).</p>
  <h4>Poin bahasan</h4><p>Aturan ketat spesifikasi: inisialisasi eksplisit variabel lokal, tidak ada nilai default asumsi, serta kesesuaian tipe presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel lokal tak diinisialisasi bisa berisi <code>0</code> di GPU NVIDIA namun berisi sampah memori acak di GPU AMD/Intel/Adreno.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan build pengujian di minimal dua arsitektur GPU berbeda (mis. desktop diskrit dan grafis terintegrasi/mobile) dengan <em>debug layer</em> aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada driver OpenGL/Vulkan ketat, mendeklarasikan <code>float sum;</code> tanpa <code>= 0.0;</code> di awal loop fBM dapat membuat warna berubah berkedip acak di ponsel meski tampak sempurna di PC pengembangan. Latihan: sebutkan dua kesalahan sintaksis GLSL yang sering dimaafkan satu vendor tetapi ditolak vendor lain.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi kepatuhan Khronos CTS.</p>
  <h4>Keterkaitan</h4><p>Menutup blok kualitas dan keandalan sebelum proyek akhir Bab 18. Rujukan: Khronos Group (2023); Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pesan <em>warning</em> dari validation layer selama seluruh pengembangan proyek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Proyek Akhir: Pustaka Shader PBR + Post-Processing Lintas-API</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh keterampilan Buku 06 ke dalam satu proyek mini yang terukur, teruji, dan siap diperluas.</p>
  <details>
  <summary><h3>A. Arsitektur Proyek Pustaka Shader Modular (#include &amp; Konvensi)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur folder shader yang rapi, mudah digunakan kembali, dan bebas duplikasi kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan berkas konstanta bersama, fungsi matematika/noise, PBR BRDF, serta entry point tiap stage.</p>
  <h4>Poin bahasan</h4><p>Struktur: <code>common/math.hlsli</code>, <code>common/pbr.hlsli</code>, <code>pbr_opaque.vert/frag</code>, <code>post_bloom.comp</code>, <code>tonemap.frag</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua buffer dan slot binding dideklarasikan seragam di satu berkas header yang dibagikan antar CPU dan GPU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan gaya penulisan konsisten: prefiks <code>u</code> untuk uniform/global, <code>v</code> untuk interpolator varying, dan komentar satuan (linear vs sRGB).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memusatkan fungsi <code>D_GGX</code>, <code>G_Smith</code>, dan <code>F_Schlick</code> di satu file <code>pbr.hlsli</code>, pembaruan perbaikan epsilon cukup dilakukan sekali dan otomatis terpakai di seluruh shader karakter, properti, maupun terrain. Latihan: rancang daftar 4 file inti untuk pustaka shader proyek game kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan engine grafika C++ penuh.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh isi Bab 1–17 ke satu arsitektur rapi. Rujukan: Akenine-Möller et al. (2018); Microsoft (2024).</p>
  <h4>Kesalahan umum</h4><p>Menyalin-tempel blok kode PBR 80 baris ke 15 file shader berbeda sehingga pembaruan parameter selalu tidak sinkron.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Shader PBR + IBL + Shadow + Post-Processing</h3></summary>
  <p><strong>Catatan:</strong> Merangkaikan seluruh pass menjadi satu frame lengkap mulai dari geometri hingga layar akhir LDR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan transisi ruang warna dan format tekstur antar-pass benar tanpa kehilangan HDR.</p>
  <h4>Poin bahasan</h4><p>Urutan pass: (1) Shadow Map, (2) Opaque PBR + IBL + Skybox ke HDR RT, (3) Bloom Down/Up, (4) Tone Map ACES + LUT + Gamma.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua pass pencahayaan dan bloom beroperasi pada <code>RGBA16F</code> / <code>R11G11B10F</code> linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang memory/layout barrier eksplisit di antara tiap perpindahan render target tulis menuju tekstur baca.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada resolusi 1080p di GPU kelas menengah, seluruh rangkaian 4 pass ini lazim tuntas di bawah $4$–$6\text{ ms}$ (menyisakan ruang lega untuk target $60$ FPS / $16,67\text{ ms}$). Latihan: sebutkan pass mana yang harus dipindahkan posisinya bila ingin menambahkan efek <em>screen-space outline</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi ray tracing hybrid DXR penuh.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4, 6, 7, 12, dan 13. Rujukan: Karis (2013); Jimenez (2014).</p>
  <h4>Kesalahan umum</h4><p>Menggambar antarmuka UI teks sebelum pass Bloom/Tone Mapping sehingga teks putih tajam ikut berpendar kabur.</p>
  </details>
  <details>
  <summary><h3>C. Rencana Tolok Ukur Performa GPU (Frame Budget &amp; Timestamp)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur waktu eksekusi nyata per pass menggunakan GPU timestamp queries (bukan sekadar FPS rata-rata).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan anggaran milidetik per kategori efek untuk target 60 FPS atau 120 FPS.</p>
  <h4>Poin bahasan</h4><p>Metrik: waktu pass GPU [ms], jumlah draw call, rasio overdraw, dan memori VRAM render target.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran 60 FPS $= 16,67\text{ ms}$; contoh pembagian: Shadow $2\text{ ms}$, Opaque PBR $6\text{ ms}$, Compute/Partikel $2\text{ ms}$, Post-Processing $1,5\text{ ms}$, cadangan $5,17\text{ ms}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil rata-rata beberapa puluh frame setelah pemanasan driver (warm-up) agar hasil benchmark tidak terdistorsi lonjakan kompilasi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan GPU timestamp query, jika total frame mendadak naik dari $10\text{ ms}$ ke $19\text{ ms}$, kita langsung tahu secara akurat bahwa pass SSAO yang melonjak $9\text{ ms}$—bukan shader karakter. Latihan: hitung anggaran waktu per frame pada target 120 FPS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas benchmarking daya termal ponsel jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik optimasi Bab 16. Rujukan: NVIDIA (2024).</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu eksekusi GPU dengan timer CPU <code>std::chrono</code> tepat setelah memanggil <code>glDrawElements</code> tanpa menyadari sifat asinkron GPU.</p>
  </details>
  <details>
  <summary><h3>D. Checklist Audit Kebenaran dan Kesiapan Produksi Shader</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa akhir enam kategori sebelum seluruh berkas shader dinyatakan siap produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bebas galat kompilasi, bebas <code>NaN</code>, patuh alignment <code>std140/430</code>, serta lolos inspeksi RenderDoc.</p>
  <h4>Poin bahasan</h4><p>Enam kategori: Kompilasi Offline, Alignment Buffer, Ruang Warna/PBR, Stabilitas NaN, Overdraw/Performa, dan Lintas-Vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kategori wajib berstatus <code>Lulus</code> disertai bukti capture frame dan catatan waktu GPU timestamp.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu set adegan uji (bola metallic/roughness grid, lantai shadow, dan lampu HDR terang) untuk pengujian regresi setiap kali shader diubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Grid bola $5\times 5$ (variasi <code>metallic</code> vs <code>roughness</code>) langsung membuktikan dalam satu pandangan apakah shader PBR konservasi energi, IBL, dan fresnel berfungsi benar di semua kombinasi parameter. Latihan: tambahkan satu pemeriksaan khusus jika proyek memakai compute shader partikel.</p>
  <h4>Batas Cakupan</h4><p>Merangkum seluruh standar mutu Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komprehensif Bab 1–18. Rujukan: Khronos Group (2023); RenderDoc Documentation (2024).</p>
  <h4>Kesalahan umum</h4><p>Melepas shader ke rilis produksi tanpa pernah menguji build release dengan validation layer aktif.</p>
  </details>
  <details>
  <summary><h3>E. Penutup Rumpun Grafika Komputer dan Transisi ke Bidang Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan penyelesaian menyeluruh seri 6 buku Grafika Komputer dan Rendering beserta arah pembelajaran selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum peran Buku 01–06 sebagai fondasi utuh menuju animasi 3D, UI/UX, atau engine game lanjutan.</p>
  <h4>Poin bahasan</h4><p>Peta seri: Buku 01 (Matematika &amp; Dasar), 02 (Rasterisasi), 03 (PBR/IBL), 04 (UV/Filtering), 05 (Ray Tracing), 06 (GLSL/HLSL).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menguasai pemrograman shader GLSL/HLSL, seluruh teori dari Buku 01–05 kini dapat dieksekusi langsung di atas perangkat keras GPU modern.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lanjutan yang direkomendasikan adalah menerapkan shader waktu nyata ini ke dalam antarmuka interaktif (cabang IMK/UX), animasi karakter (cabang Animasi 3D), atau perancangan engine game.</p>
  <h4>Contoh &amp; latihan</h4><p>Keterampilan menulis dan mengoptimalkan shader <code>pbr.hlsl</code>, <code>post_bloom.comp</code>, serta <code>particles.comp</code> menjadi modal langsung untuk membangun aplikasi visualisasi ilmiah, demo teknologi, hingga game komersial. Latihan: tentukan satu proyek mini akhir yang menggabungkan materi minimal dari tiga buku dalam rumpun ini.</p>
  <h4>Batas Cakupan</h4><p>Menutup batas cakupan keseluruhan Buku 06 dan kelompok Grafika Komputer dan Rendering.</p>
  <h4>Keterkaitan</h4><p>Menyambung mulus ke cabang berikutnya pada Bidang 08. Rujukan: Akenine-Möller et al. (2018), Bab 1 &amp; 26.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari sintaksis API grafis tanpa menjaga pemahaman matematika ruang koordinat dan fisika cahaya dari buku pendamping.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh sintaksis bahasa, aturan alignment memori, persamaan shader, dan panduan optimasi pada buku ini merujuk pada spesifikasi resmi dan literatur primer berikut.</p>
<ul>
  <li>Akenine-Möller, T., Haines, E., Hoffman, N., Pesce, A., Iwanicki, M., &amp; Hillaire, S. (2018). <em>Real-Time Rendering</em> (4th ed.). CRC Press. ISBN 978-1-1386-2700-0.</li>
  <li>Khronos Group. (2023). <em>The OpenGL Shading Language (GLSL) Specification, Version 4.60</em> &amp; <em>SPIR-V Specification</em>. https://registry.khronos.org/OpenGL/specs/gl/GLSLangSpec.4.60.pdf</li>
  <li>Microsoft. (2024). <em>High-Level Shading Language (HLSL) &amp; DirectX Shader Compiler (DXC) Documentation</em>. https://learn.microsoft.com/en-us/windows/win32/direct3dhlsl/dx-graphics-hlsl</li>
  <li>NVIDIA. (2024). <em>GPU Programming &amp; Shader Performance Optimization Guide</em>. https://docs.nvidia.com/</li>
  <li>Blinn, J. F. (1977). Models of Light Reflection for Computer Synthesized Pictures. <em>SIGGRAPH '77 Proceedings</em>, 192–198.</li>
  <li>Karis, B. (2013). Real Shading in Unreal Engine 4. <em>SIGGRAPH '13 Course Notes</em> (Physically Based Shading in Theory and Practice).</li>
  <li>Jimenez, J. (2014). Next Generation Post Processing in Call of Duty: Advanced Warfare. <em>SIGGRAPH '14 Course Notes</em>.</li>
  <li>Mikkelsen, M. S. (2008). <em>Simulation of Wrinkled Surfaces Revisited</em>. Master's Thesis, University of Copenhagen (MikkTSpace).</li>
  <li>Porter, T., &amp; Duff, T. (1984). Compositing Digital Images. <em>SIGGRAPH '84 Proceedings</em>, 253–259.</li>
  <li>Upchurch, P., &amp; Desbrun, M. (2012). Tightening the Precision of Perspective Rendering. <em>Journal of Graphics Tools</em>, 16(1), 40–56.</li>
  <li>Finch, M. (2004). Effective Water Simulation from Physical Models. In <em>GPU Gems</em> (Ch. 1). Addison-Wesley.</li>
  <li>Perlin, K. (2002). Improving Noise. <em>ACM Transactions on Graphics (SIGGRAPH '02)</em>, 21(3), 681–682.</li>
  <li>Hart, J. C. (1996). Sphere Tracing: A Geometric Method for the Antialiased Ray Tracing of Implicit Surfaces. <em>The Visual Computer</em>, 12(10), 527–545.</li>
  <li>Quilez, I. (2020). <em>Distance Functions, Domain Warping, and Shader Articles</em>. https://iquilezles.org/articles/</li>
  <li>RenderDoc Documentation. (2024). <em>RenderDoc User Guide — Frame Capture and Shader Debugging</em>. https://renderdoc.org/docs/</li>
</ul>
</details>
