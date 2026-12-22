<h1>Lighting: Phong, PBR, dan Global Illumination</h1>

<p><strong>Identitas Buku:</strong> Bidang 08 — Ilmu Komputer | Cabang: Grafika, Antarmuka, dan Multimedia | Rumpun: Grafika Komputer dan Rendering | Buku 03.</p>
<p><strong>Ringkasan Cakupan:</strong> Buku ini membahas teori dan rekayasa pencahayaan grafika komputer dari satuan radiometri-fotometri, sumber cahaya analitik, model empiris Phong dan Blinn-Phong, teori microfacet PBR (Cook-Torrance, GGX, Smith, Disney Principled), Image-Based Lighting (IBL) dan Harmonik Sferis, shadow mapping serta bayangan halus (PCF, PCSS, VSM, CSM), persamaan rendering Kajiya, Radiosity dan lightmap baking, AO/GI layar-ruang, GI real-time modern, hingga pemetaan nada HDR dan verifikasi produksi. Cakupan ini berdiri terpisah dari Grafika 2D (Buku 01), Grafika 3D Pipeline (Buku 02), Texture Mapping (Buku 04), Ray Tracing &amp; Path Tracing (Buku 05), dan pemrograman Shader GLSL/HLSL (Buku 06).</p>
<p><strong>Level &amp; Prasyarat Pembaca:</strong> Mahasiswa ilmu komputer/rekayasa perangkat lunak tingkat menengah dan pengembang grafika real-time yang memahami aljabar linier vektor 3D, transformasi matriks, dan pipeline rasterisasi dasar (Buku 02).</p>

<h2>Daftar Bab Buku 03</h2>
<ol>
  <li>Bab 1: Dasar Radiometri dan Fotometri dalam Pencahayaan</li>
  <li>Bab 2: Model Sumber Cahaya Analitik dan Geometri Pencahayaan</li>
  <li>Bab 3: Refleksi Klasik dan Model Pencahayaan Empiris Phong</li>
  <li>Bab 4: Model Blinn-Phong dan Optimasi Pencahayaan Real-Time</li>
  <li>Bab 5: Hukum Fisik Refleksi dan Persamaan BRDF</li>
  <li>Bab 6: Teori Microfacet dan Fungsi Distribusi Normal</li>
  <li>Bab 7: Fungsi Masking-Shadowing Smith dan Formulasi Cook-Torrance</li>
  <li>Bab 8: Alur Kerja Material PBR: Metallic-Roughness dan Specular-Glossiness</li>
  <li>Bab 9: Model Refleksi Difus Fisik dan Transmisi Dasar</li>
  <li>Bab 10: Pencahayaan Berbasis Citra (Image-Based Lighting / IBL)</li>
  <li>Bab 11: Harmonik Sferis (Spherical Harmonics) dan Probe Pencahayaan</li>
  <li>Bab 12: Dasar Bayangan (Shadowing) dan Shadow Mapping Klasik</li>
  <li>Bab 13: Bayangan Halus, PCF, dan Cascaded Shadow Maps (CSM)</li>
  <li>Bab 14: Persamaan Rendering Kajiya dan Konsep Iluminasi Global</li>
  <li>Bab 15: Radiosity dan Iluminasi Global Difus Statis</li>
  <li>Bab 16: Ambient Occlusion dan Indirect Lighting Layar-Ruang</li>
  <li>Bab 17: Iluminasi Global Real-Time Modern dan Voxel/SDF Approaches</li>
  <li>Bab 18: Pemetaan Nada (Tone Mapping), Manajemen Warna, dan HDR</li>
  <li>Bab 19: Evaluasi, Pengujian, dan Optimasi Sistem Pencahayaan Produksi</li>
</ol>

<details>
<summary><h2>Bab 1: Dasar Radiometri dan Fotometri dalam Pencahayaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi besaran fisis radiometri dan fotometri sebagai satuan kerja pencahayaan modern agar seluruh model refleksi, sumber cahaya, dan eksposur pada bab berikutnya memiliki dimensi yang konsisten.</p>
  <details>
  <summary><h3>A. Fluks Radian, Iradiansi, dan Radiansi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan hierarkis antara daya total sumber cahaya, energi per satuan luas permukaan, dan energi per sudut ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan definisi, satuan SI, dan peran fisis fluks radian, intensitas radian, iradiansi, serta radiansi dalam perhitungan pencahayaan permukaan.</p>
  <h4>Poin bahasan</h4><p>Energi radian $Q$; fluks radian $\Phi$; sudut ruang $\omega$ (steradian); intensitas radian $I = d\Phi/d\omega$; iradiansi $E = d\Phi/dA$; radiansi $L = d^2\Phi/(dA\,\cos\theta\,d\omega)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q$ [J], $\Phi$ [W], $I$ [W/sr], $E$ [W/m$^2$], $L$ [W/(sr$\cdot$m$^2$)], sudut polar $\theta$ antara normal permukaan $\mathbf{n}$ dan arah datang cahaya $\mathbf{l}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung radiansi konstan permukaan difus pemancar seragam dari fluks terukur: $E = \int_{\Omega} L_i(\omega_i)\cos\theta_i\,d\omega_i$. Untuk sumber bola uniform berdaya $\Phi$, intensitasnya $I = \Phi/(4\pi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu titik memancarkan $\Phi = 125,66\text{ W}$ secara isotropik. Intensitasnya $I \approx 10\text{ W/sr}$. Pada jarak $2\text{ m}$ dengan permukaan tegak lurus, iradiansi $E = I/r^2 = 2,5\text{ W/m}^2$. Latihan: hitung iradiansi jika permukaan miring $60^\circ$ dari arah sinar.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas besaran radiometri monokromatik atau terintegrasi pita tampak tanpa penurunan spektral panjang gelombang rinci maupun kalibrasi spektrofotometer.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi satuan fotometri pada Subbab 1.B, pelemahan sumber cahaya pada Bab 2, serta persamaan refleksi BRDF pada Bab 5. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4; Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan radiansi (besaran yang masuk ke sensor kamera dan invarian sepanjang sinar di vakum) dengan iradiansi (total cahaya yang tiba di sebuah titik permukaan).</p>
  </details>
  <details>
  <summary><h3>B. Satuan Fotometri: Lumen, Kandela, Lux, dan Nit</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani besaran daya optik fisis dengan persepsi kecerahan mata manusia melalui kurva sensitivitas fotopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara tepat antara parameter lampu pabrik (lumen, kandela) dan parameter pencahayaan mesin render berbasis fisika.</p>
  <h4>Poin bahasan</h4><p>Fungsi efisiensi luminous fotopik CIE $V(\lambda)$; konstanta puncak $683\text{ lm/W}$ pada $555\text{ nm}$; fluks luminous (lumen, lm); intensitas luminous (kandela, cd); iluminansi (lux, lx); luminansi (nit, cd/m$^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Phi_v$ [lm], $I_v$ [cd = lm/sr], $E_v$ [lx = lm/m$^2$], $L_v$ [cd/m$^2$ = nit].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Phi_v = 683 \int V(\lambda)\,\Phi_{e,\lambda}(\lambda)\,d\lambda$. Untuk lampu titik isotropik: $I_v = \Phi_v/(4\pi)$. Untuk permukaan menghadap sumber pada jarak $r$: $E_v = (I_v / r^2)\cos\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bohlam rumah tangga $800\text{ lm}$ isotropik memiliki $I_v = 800/(4\pi) \approx 63,66\text{ cd}$. Pada meja sejauh $1,5\text{ m}$ tepat di bawahnya, iluminansi $E_v = 63,66/2,25 \approx 28,29\text{ lx}$. Latihan: tentukan lumen minimum untuk menghasilkan $300\text{ lx}$ pada jarak $2\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penglihatan skotopik/mesopik atau fotometri ultraviolet dan inframerah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1.A dan dipakai langsung pada kalibrasi eksposur EV100 di Bab 18. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4; Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka lumen langsung ke variabel intensitas lampu titik tanpa membagi $4\pi$, sehingga adegan menjadi sekitar $12,57$ kali terlalu terang.</p>
  </details>
  <details>
  <summary><h3>C. Sudut Ruang, Hemisfer, dan Hukum Kosinus Lambert</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan geometri proyeksi berkas cahaya yang jatuh miring pada elemen permukaan datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal-usul faktor $\cos\theta$ dan teknik integrasi dasar pada hemisfer satuan $\Omega$.</p>
  <h4>Poin bahasan</h4><p>Elemen sudut ruang bola $d\omega = \sin\theta\,d\theta\,d\phi$; hemisfer atas $\Omega = \{\omega : \mathbf{n}\cdot\omega > 0\}$; proyeksi luas $dA_\perp = dA\cos\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta \in [0, \pi/2]$, $\phi \in [0, 2\pi)$, $d\omega$ [sr], total sudut ruang hemisfer $2\pi\text{ sr}$, bola penuh $4\pi\text{ sr}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E = \int_0^{2\pi} \int_0^{\pi/2} L_i(\theta,\phi)\cos\theta\sin\theta\,d\theta\,d\phi$. Jika $L_i$ seragam konstan $L_0$, maka $E = \pi L_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika langit mendung memancarkan radiansi seragam $L_0 = 100\text{ cd/m}^2$, maka iluminansi pada tanah datar adalah $E = \pi \times 100 \approx 314,16\text{ lx}$. Latihan: buktikan faktor $\pi$ dengan mengevaluasi $\int_0^{\pi/2} \cos\theta\sin\theta\,d\theta$.</p>
  <h4>Batas Cakupan</h4><p>Integrasi dihitung secara analitik untuk fungsi sederhana; pengambilan sampel Monte Carlo atas hemisfer diserahkan ke Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan Lambertian (Bab 3), normalisasi BRDF (Bab 5), dan konvolusi peta iradiansi IBL (Bab 10). Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4; Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira integral kosinus atas hemisfer menghasilkan $2\pi$ (luas sudut ruang hemisfer) alih-alih $\pi$.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Kuadrat Terbalik dan Invariansi Radiansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa iluminansi meluruh terhadap kuadrat jarak sementara kecerahan permukaan yang dilihat kamera tetap konstan di ruang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hukum kuadrat terbalik untuk sumber titik dan menjelaskan invariansi radiansi sepanjang lintasan sinar bebas halangan.</p>
  <h4>Poin bahasan</h4><p>Luas permukaan bola $A(r)=4\pi r^2$; faktor atenuasi jarak $1/r^2$; invariansi $L(x_1 \to x_2) = L(x_2 \leftarrow x_1)$ dalam medium tanpa penyerapan/hamburan.</p>
  <h4>Definisi &amp; notasi</h4><p>$r = \|\mathbf{p}_{\text{light}} - \mathbf{p}\|$ [m], $E(r) = I/r^2$ [W/m$^2$].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat jarak digandakan ($r_2 = 2r_1$), energi yang sama tersebar pada luas $4\times$ lipat sehingga $E(r_2) = E(r_1)/4$. Untuk radiansi permukaan, sudut ruang piksel mengecil sebanding $1/r^2$ sehingga meniadakan pertambahan luas area yang tercakup piksel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lampu sorot menghasilkan $1000\text{ lx}$ pada $1\text{ m}$, maka pada $5\text{ m}$ nilainya turun menjadi $1000/25 = 40\text{ lx}$. Latihan: tentukan jarak agar iluminansi turun tepat menjadi $10\text{ lx}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan medium vakum/udara jernih tanpa kabut volumetrik atau atenuasi atmosfer Beer-Lambert.</p>
  <h4>Keterkaitan</h4><p>Mendasari kurva peluruhan lampu titik dan sorot di Bab 2 serta persamaan transportasi cahaya Kajiya di Bab 14. Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4; Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peluruhan linear $1/r$ atau kuadratik arbitrer yang mematahkan keseimbangan energi saat mengubah skala adegan.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Spektral vs Representasi Warna Tristimulus RGB</h3></summary>
  <p><strong>Catatan:</strong> Mengulas batasan penggantian spektrum panjang gelombang penuh dengan tiga kanal warna RGB linier pada sistem pencahayaan grafika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi ketika perkalian kanal RGB akurat dan kapan menimbulkan galat metamerisme pada pantulan berulang.</p>
  <h4>Poin bahasan</h4><p>Distribusi daya spektral (SPD) $S(\lambda)$; fungsi pencocokan warna CIE XYZ; ruang warna linier sRGB / Rec.709 (primer D65); efek metamerisme.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda \in [380, 780]\text{ nm}$; vektor warna linier $\mathbf{c} = (R, G, B)^T \in [0, \infty)^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan radiansi ideal dilakukan per $\lambda$: $L_o(\lambda) = \int f_r(\lambda) L_i(\lambda)\cos\theta\,d\omega$. Pipeline real-time mengaproksimasi dengan perkalian komponenwise $\mathbf{L}_o \approx \mathbf{f}_r \odot \mathbf{L}_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cahaya natrium monokromatik (kuning sempit) mengenai daun hijau terlihat kelabu kusam di dunia nyata, tetapi dapat terlihat hijau terang jika disederhanakan memakai vektor RGB lebar. Latihan: bandingkan hasil perkalian kanal $\mathbf{c}_{\text{light}}=(1,0,0)$ dengan albedo $(0,1,0)$.</p>
  <h4>Batas Cakupan</h4><p>Manajemen gamma, pemetaan nada, dan ruang kerja ACEScg dibahas rinci di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konvensi warna linier yang wajib dipatuhi mulai Bab 3 (Phong) hingga Bab 10 (IBL). Rujukan: Pharr, Jakob, &amp; Humphreys (2023), Bab 4; Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perkalian cahaya dan albedo di ruang warna sRGB non-linier sehingga bayangan menjadi terlalu gelap dan saturasi bergeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Sumber Cahaya Analitik dan Geometri Pencahayaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan tipe sumber cahaya analitik paling umum dalam mesin render—direksional, titik, sorot, dan area—beserta teknik peluruhan berjendela yang aman secara numerik.</p>
  <details>
  <summary><h3>A. Cahaya Direksional (Distant Light)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sumber cahaya yang berada sangat jauh seperti matahari atau bulan sehingga seluruh sinar tiba sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun vektor arah cahaya, iradiansi konstan, dan pemetaan parameter sudut cakram matahari untuk bayangan lunak.</p>
  <h4>Poin bahasan</h4><p>Arah cahaya satuan $\mathbf{l}$ (menuju sumber); iradiansi tegak lurus $E_\perp$; sudut bukaan cakram $\theta_s$ (matahari $\approx 0,53^\circ$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{l} = -\hat{\mathbf{d}}_{\text{ray}}$, $E = E_\perp \max(0, \mathbf{n}\cdot\mathbf{l})$ [lux atau W/m$^2$].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak memiliki posisi dunia maupun atenuasi jarak $1/r^2$. Untuk matahari cerah siang hari, $E_\perp$ lazim berkisar $80.000\text{–}100.000\text{ lx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan atap miring $30^\circ$ menerima matahari tegak dari atas ($E_\perp = 90.000\text{ lx}$): $E = 90.000\cos 30^\circ \approx 77.942\text{ lx}$. Latihan: hitung iradiansi saat sudut elevasi matahari hanya $15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan hamburan Rayleigh/Mie atmosfer untuk warna langit; fokus hanya pada geometri berkas sejajar.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama bagi shadow mapping arah dan Cascaded Shadow Maps (CSM) pada Bab 12–13. Rujukan: Lagarde &amp; de Rousiers (2014); Karis (2013); Akenine-Möller et al. (2018), Bab 5 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi atau membalik tanda vektor arah sehingga cahaya tampak menembus dari belakang permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Cahaya Titik (Point Light) dan Peluruhan Berjendela</h3></summary>
  <p><strong>Catatan:</strong> Menangani singularitas pembagian nol saat $r \to 0$ sekaligus membatasi radius jangkauan untuk optimasi performa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum kuadrat terbalik dengan fungsi jendela halus (Karis 2013 / Frostbite) agar lampu berhenti mulus di radius maksimum $r_{\text{max}}$.</p>
  <h4>Poin bahasan</h4><p>Vektor tidak ternormalisasi $\mathbf{v} = \mathbf{p}_l - \mathbf{p}$; jarak $d = \|\mathbf{v}\|$; radius sumber minimum $r_0$; radius potong $r_{\text{max}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{win}}(d) = \mathrm{saturate}\left(1 - \left(\frac{d}{r_{\text{max}}}\right)^4\right)^2$; $a(d) = \frac{f_{\text{win}}(d)}{\max(d^2, r_0^2)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $d^2 = \mathbf{v}\cdot\mathbf{v}$, evaluasi $f_{\text{win}}$ dengan dua perkalian cepat, lalu kalikan $I_v \cdot a(d)$ untuk mendapatkan iradiansi efektif sebelum faktor kosinus permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu $I_v = 100\text{ cd}$, $r_{\text{max}} = 10\text{ m}$: pada $d = 5\text{ m}$, $(5/10)^4 = 0,0625$, sehingga $f_{\text{win}} = (0,9375)^2 \approx 0,8789$, dan $E = 100 \times 0,8789 / 25 \approx 3,52\text{ lx}$. Latihan: evaluasi pada $d = 9\text{ m}$ dan $d = 10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Memangkas jangkauan cahaya dengan fungsi jendela adalah kompromi real-time, bukan hukum fisika ketat; dapat menimbulkan sedikit kehilangan energi di pinggiran.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar lampu sorot (Subbab 2.C) dan strategi culling lampu pada Forward+/Deferred rendering (Bab 19). Rujukan: Lagarde &amp; de Rousiers (2014); Karis (2013); Akenine-Möller et al. (2018), Bab 5 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pemotongan keras `if (d > r_max) return 0;` tanpa fungsi jendela sehingga terlihat batas lingkaran tajam pada dinding.</p>
  </details>
  <details>
  <summary><h3>C. Cahaya Sorot (Spot Light) dan Profil Kerucut</h3></summary>
  <p><strong>Catatan:</strong> Membentuk berkas cahaya terarah berbentuk kerucut dengan transisi mulus antara umbra dalam dan penumbra luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan atenuasi sudut sorot berbasis nilai kosinus sudut dalam dan luar tanpa memakai fungsi `acos` yang mahal di GPU.</p>
  <h4>Poin bahasan</h4><p>Arah sumbu sorot $\hat{\mathbf{s}}$; sudut setengah kerucut dalam $\theta_{\text{in}}$ dan luar $\theta_{\text{out}}$; $\cos\theta_{\text{spot}} = (-\mathbf{l})\cdot\hat{\mathbf{s}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$s = \mathrm{saturate}\left(\frac{\cos\theta_{\text{spot}} - \cos\theta_{\text{out}}}{\cos\theta_{\text{in}} - \cos\theta_{\text{out}}}\right)$; faktor halus $a_{\text{ang}} = s^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prakomputasi skala dan bias di CPU: $\text{scale} = 1 / \max(0,001, \cos\theta_{\text{in}} - \cos\theta_{\text{out}})$ dan $\text{offset} = -\cos\theta_{\text{out}} \cdot \text{scale}$ agar shader hanya menghitung satu `mad` dan `saturate`.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\theta_{\text{in}} = 20^\circ$ ($\cos\approx 0,9397$) dan $\theta_{\text{out}} = 30^\circ$ ($\cos\approx 0,8660$), sebuah titik pada sudut $25^\circ$ ($\cos\approx 0,9063$) menghasilkan $s = (0,9063-0,8660)/(0,9397-0,8660) \approx 0,5468$, dan $a_{\text{ang}} = s^2 \approx 0,299$. Latihan: cek nilai pada $15^\circ$ dan $35^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gobo/IES profile masking berbasis tekstur; proyeksi tekstur cahaya ditautkan ke Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menggunakan atenuasi jarak Subbab 2.B dan mendukung proyeksi perspektif shadow map pada Bab 12. Rujukan: Lagarde &amp; de Rousiers (2014); Karis (2013); Akenine-Möller et al. (2018), Bab 5 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi linier sudut langsung alih-alih nilai kosinus atau lupa mengkuadratkan $s$, menghasilkan tepi kerucut patah.</p>
  </details>
  <details>
  <summary><h3>D. Cahaya Area (Sphere, Disk, dan Rectangular Area Lights)</h3></summary>
  <p><strong>Catatan:</strong> Menangani sumber cahaya berdimensi nyata yang menghasilkan pantulan spekular melebar dan transisi terang-gelap alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan konsep representasi titik terdekat (representative point) dan pengantar LTC (Linearly Transformed Cosines) untuk cahaya area persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Radius bola lampu $R$; lebar dan tinggi panel $W, H$; luminansi pemancar $L_e = \Phi_v / (\pi A)$ untuk pemancar Lambertian satu sisi; sudut ruang proyeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_e$ [nit]; untuk bola uniform dua sisi $A_{\text{bola}} = 4\pi R^2$, sehingga $L_e = \Phi_v / (4\pi^2 R^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pendekatan representative point (Karis 2013), arah sinar spekular ditarik menuju titik pada bola lampu yang paling dekat dengan sinar pantul cermin $\mathbf{r}$, lalu roughness efektif dikompensasi sesuai sudut cakupan sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Panel LED $1\text{ m} \times 0,5\text{ m}$ ($A = 0,5\text{ m}^2$) dengan keluaran $\Phi_v = 1570,8\text{ lm}$ memancarkan luminansi Lambertian $L_e = 1570,8 / (\pi \cdot 0,5) \approx 1000\text{ cd/m}^2$. Latihan: hitung $L_e$ jika luas panel diperbesar dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Implementasi penuh tabel integrasi LTC dan integrasi Monte Carlo cahaya area berada di ranah path tracing Buku 05.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spekular PBR Cook-Torrance (Bab 7) dan menghilangkan pantulan titik tajam tak realistis pada logam halus. Rujukan: Lagarde &amp; de Rousiers (2014); Karis (2013); Akenine-Möller et al. (2018), Bab 5 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumber lampu neon atau jendela besar sebagai titik tak berdimensi sehingga pantulan pada lantai mengilap tampak seperti bintik jarum.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Jangkauan, Kumpulan Cahaya, dan Anggaran Performa</h3></summary>
  <p><strong>Catatan:</strong> Meringkas trade-off biaya komputasi, memori parameter, dan kualitas bayangan dari setiap tipe sumber cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe sumber cahaya yang sesuai antara adegan interior, eksterior, dan aplikasi real-time beranggaran terbatas.</p>
  <h4>Poin bahasan</h4><p>Struktur data lampu terpadu (posisi, warna, intensitas, arah, jenis, radius); kompleksitas evaluasi $O(N_{\text{pixel}} \cdot N_{\text{light}})$ pada forward rendering naif.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio jumlah lampu terhadap anggaran frame GPU; biaya bandwidth memori per lampu ($\approx 64\text{–}96\text{ byte}$ per struct GPU).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun hierarki adegan: satu lampu direksional utama untuk matahari, sejumlah kecil lampu area/sorot penting sebagai pencahayaan utama (key/fill), dan sisanya dipanggang ke lightmap atau di-cull secara spasial.</p>
  <h4>Contoh &amp; latihan</h4><p>Adegan beresolusi $1920\times 1080$ ($\approx 2,07$ juta piksel) dengan $100$ lampu tanpa culling menuntut $>207$ juta evaluasi BRDF per frame. Latihan: estimasi penghematan jika culling tile $16\times 16$ menurunkan rata-rata lampu per piksel menjadi $8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma shading cluster atau implementasi compute shader GLSL/HLSL (dibahas pada Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan sumber cahaya dan menyiapkan jembatan ke Bab 3 (model empiris Phong) serta Bab 19 (optimasi produksi). Rujukan: Lagarde &amp; de Rousiers (2014); Karis (2013); Akenine-Möller et al. (2018), Bab 5 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh puluhan lampu area berbayangan penuh dalam adegan mobile tanpa pemanggangan pencahayaan tak langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Refleksi Klasik dan Model Pencahayaan Empiris Phong</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model pencahayaan empiris klasik yang menjadi fondasi historis grafika 3D, sekaligus membuktikan keterbatasan konservasi energi yang mendorong lahirnya PBR.</p>
  <details>
  <summary><h3>A. Dekomposisi Ambien, Difus, dan Spekular</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemisahan heuristik cahaya menjadi tiga komponen aditif pada model Phong (1975).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan makna visual dan keterbatasan fisik masing-masing suku ambien, difus, dan spekular.</p>
  <h4>Poin bahasan</h4><p>Komponen ambien $L_a$, difus $L_d$, spekular $L_s$; koefisien reflektansi $k_a, k_d, k_s$; konstanta intensitas global.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_o = k_a I_a + \sum_j \left(k_d I_{d,j} \max(0, \mathbf{n}\cdot\mathbf{l}_j) + k_s I_{s,j} \max(0, \mathbf{r}_j\cdot\mathbf{v})^n\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi suku ambien sekali per fragmen sebagai tiruan kasar cahaya pantul ruangan, lalu akumulasi suku difus dan spekular untuk setiap lampu langsung di atas horizon permukaan ($\mathbf{n}\cdot\mathbf{l}_j > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $k_a = 0,1$, $I_a = 1$, $k_d = 0,7$, $I_d = 1$, $\mathbf{n}\cdot\mathbf{l} = 0,5$, dan spekular nol, maka $L_o = 0,1 + 0,35 = 0,45$. Latihan: hitung keluaran jika cahaya datang dari balik permukaan ($\mathbf{n}\cdot\mathbf{l} = -0,3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemetaan tekstur albedo atau peta spekular; hanya model warna per-material konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding konseptual langsung bagi model Blinn-Phong (Bab 4) dan BRDF berbasis fisika (Bab 5). Rujukan: Phong (1975); Akenine-Möller et al. (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira suku ambien konstan mampu merepresentasikan bayangan kontak atau oklusi sudut ruangan secara akurat.</p>
  </details>
  <details>
  <summary><h3>B. Model Difus Lambertian dan Perilaku Arah Pandang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat permukaan matte ideal yang tampak sama terang dari semua sudut pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan independensi sudut pandang model Lambertian dan merumuskan hubungan antara albedo $\rho$ dan BRDF konstan $\rho/\pi$.</p>
  <h4>Poin bahasan</h4><p>Albedo difus $\rho \in [0, 1]$; vektor normal satuan $\mathbf{n}$; vektor ke lampu satuan $\mathbf{l}$; hukum Lambert.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_d(\mathbf{l}, \mathbf{v}) = \frac{\rho}{\pi}$; radiansi pantul $L_d = \frac{\rho}{\pi} E_\perp \max(0, \mathbf{n}\cdot\mathbf{l})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian $\pi$ menjaga konservasi energi: saat diintegrasikan atas hemisfer dengan radiansi datang seragam $L_i$, keluaran $L_o = \int_\Omega (\rho/\pi) L_i \cos\theta\,d\omega = \rho L_i \le L_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kertas matte putih ($\rho = 0,85$) disinari matahari $E_\perp = 1000\text{ W/m}^2$ pada sudut $0^\circ$ menghasilkan $L_d = 0,85 \times 1000 / \pi \approx 270,56\text{ W/(sr}\cdot\text{m}^2)$. Latihan: hitung $L_d$ saat sudut datang $60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Permukaan nyata sangat kasar (bulan, plester kapur) menyimpang dari Lambertian di sudut datang landai; dibahas pada Oren-Nayar di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang sebagai komponen difus utama dalam alur PBR real-time (Bab 8). Rujukan: Phong (1975); Akenine-Möller et al. (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor pembagi $1/\pi$ saat mencampur difus Lambertian dengan lampu berintensitas radiometrik/fotometrik.</p>
  </details>
  <details>
  <summary><h3>C. Vektor Pantul Cermin dan Lobus Spekular Phong</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan konstruksi vektor pantul sempurna $\mathbf{r}$ serta pengaruh eksponen kekilapan $n$ terhadap lebar kilau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus vektor pantul dari vektor normal dan vektor cahaya, lalu mengevaluasi bentuk lobus spekular Phong.</p>
  <h4>Poin bahasan</h4><p>Vektor pantul $\mathbf{r}$; vektor menuju pengamat $\mathbf{v}$; eksponen kilap (shininess) $n > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{r} = 2(\mathbf{n}\cdot\mathbf{l})\mathbf{n} - \mathbf{l}$; suku spekular $s = \max(0, \mathbf{r}\cdot\mathbf{v})^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $\mathbf{n}$ dan $\mathbf{l}$ sudah ternormalisasi sehingga $\|\mathbf{r}\| = 1$. Semakin besar $n$ (misal $n=64$ vs $n=8$), semakin sempit dan tajam sorotan kilap yang muncul di sekitar arah pantul cermin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathbf{n}=(0,1,0)$ dan $\mathbf{l}=(0,6, 0,8, 0)$, diperoleh $\mathbf{r} = (-0,6, 0,8, 0)$. Jika $\mathbf{v} = (-0,6, 0,8, 0)$, maka $\mathbf{r}\cdot\mathbf{v} = 1$. Latihan: hitung $\max(0,\mathbf{r}\cdot\mathbf{v})^{32}$ jika sudut antara $\mathbf{r}$ dan $\mathbf{v}$ adalah $15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan efek Fresnel maupun kekasaran mikroskopis permukaan.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung secara geometris dan performa dengan half-vector Blinn-Phong di Subbab 4.A. Rujukan: Phong (1975); Akenine-Möller et al. (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan sorotan spekular yang menembus ke sisi belakang ketika $\mathbf{n}\cdot\mathbf{l} \le 0$ karena lupa memberi guard kondisi.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Konservasi Energi dan Resiprositas pada Phong</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi secara kritis mengapa model Phong murni tidak dapat lolos uji fisis energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana Phong melanggar konservasi energi saat $k_d + k_s > 1$ dan saat $n$ berubah tanpa faktor normalisasi.</p>
  <h4>Poin bahasan</h4><p>Integral reflektansi arah-hemisfer $\rho_{hd}(\mathbf{l}) = \int_\Omega f_r(\mathbf{l},\mathbf{v})\cos\theta_v\,d\omega_v \le 1$; sifat resiprositas Helmholtz.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Phong ternormalisasi sederhana: $f_s = k_s \frac{n+2}{2\pi} (\mathbf{r}\cdot\mathbf{v})^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji jumlah energi pantul total: jika seorang seniman menaikkan $k_d = 0,8$ dan $k_s = 0,8$ pada material kayu, permukaan secara magis memantulkan $160\%$ cahaya yang masuk. Model klasik juga memotong lobus spekular secara tak simetris di sudut landai ($\mathbf{n}\cdot\mathbf{v} \to 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Phong tanpa normalisasi dengan $n=100$, puncak intensitas spekular tidak bertambah lebih terang dibanding $n=4$ padahal luas sorotannya menyusut drastis. Latihan: bandingkan faktor $(n+2)/(2\pi)$ untuk $n=4$ dan $n=100$.</p>
  <h4>Batas Cakupan</h4><p>Uji tungku (furnace test) praktis dan verifikasi visual dibahas tuntas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama beralih ke formulasi microfacet Cook-Torrance di Bab 5–7. Rujukan: Phong (1975); Akenine-Möller et al. (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyesuaikan warna lampu berulang-ulang di setiap sudut kamera untuk menutupi kilau yang terlalu redup atau terlalu terang.</p>
  </details>
  <details>
  <summary><h3>E. Konteks Historis dan Relevansi Phong di Era Modern</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan karya Bui Tuong Phong (1975) dalam lintasan sejarah grafika komputer dan menjelaskan di mana model ini masih masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan Phong cukup memadai (visualisasi teknis, UI 3D, perangkat sangat terbatas) dan kapan PBR wajib dipilih.</p>
  <h4>Poin bahasan</h4><p>Makalah Phong (1975) *Illumination for Computer Generated Pictures*; shading non-fotorealistik (NPR); batasan siklus instruksi shader.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan jumlah operasi perkalian-titik dan fungsi eksponensial per piksel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks keputusan sederhana: bila target artistik adalah realisme material di berbagai lingkungan pencahayaan, pilih PBR; bila target adalah kejelasan bentuk skematik CAD atau gaya retro ringan, Phong tetap efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi peninjau model medis atau CAD yang hanya memakai satu lampu pengikut kamera sering memilih Phong/Blinn-Phong karena kontras tepi mudah dikontrol. Latihan: daftarkan tiga kasus di mana Phong justru menguntungkan dibanding PBR.</p>
  <h4>Batas Cakupan</h4><p>Gaya kartun/cel-shading lanjutan dan shader sintaksis GLSL/HLSL berada di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka optimasi Blinn-Phong pada Bab 4. Rujukan: Phong (1975); Akenine-Möller et al. (2018), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Phong tidak berguna sama sekali atau sebaliknya memaksakannya untuk proyek simulasi arsitektur fotorealistik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Model Blinn-Phong dan Optimasi Pencahayaan Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyempurnaan Phong oleh Jim Blinn (1977) menggunakan half-vector, perbandingan interpolasi Gouraud vs Phong, serta kewajiban pencahayaan di ruang linier.</p>
  <details>
  <summary><h3>A. Konstruksi Half-Vector dan Formulasi Blinn-Phong</h3></summary>
  <p><strong>Catatan:</strong> Mengganti perhitungan vektor pantul $\mathbf{r}$ dengan vektor setengah $\mathbf{h}$ di antara arah cahaya dan arah pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus Blinn-Phong serta menjelaskan sifat simetri dan perilaku lobus di sudut landai.</p>
  <h4>Poin bahasan</h4><p>Half-vector $\mathbf{h} = \mathrm{normalize}(\mathbf{l} + \mathbf{v})$; eksponen kekilapan Blinn-Phong $n_B$.</p>
  <h4>Definisi &amp; notasi</h4><p>$s_B = \max(0, \mathbf{n}\cdot\mathbf{h})^{n_B}$; saat $\mathbf{v}$ hampir sejajar permukaan, $\mathbf{n}\cdot\mathbf{h} \ge 0$ tetap terdefinisi mulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berbeda dari Phong yang memotong kilau ketika $\mathbf{r}\cdot\mathbf{v} < 0$ (menghasilkan artefak tepi patah pada sudut landai), Blinn-Phong tetap memanjang mengikuti permukaan fisik nyata sehingga menjadi jembatan menuju teori microfacet (karena $\mathbf{h}$ adalah normal microfacet).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\mathbf{l}=(0, 1, 0)$ dan $\mathbf{v}=(0,8, 0,6, 0)$, maka $\mathbf{l}+\mathbf{v}=(0,8, 1,6, 0)$ dengan panjang $\sqrt{3,2} \approx 1,7889$, sehingga $\mathbf{h}\approx(0,4472, 0,8944, 0)$. Latihan: hitung $\mathbf{n}\cdot\mathbf{h}$ untuk $\mathbf{n}=(0,1,0)$.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan bahwa Blinn-Phong cocok dengan data eksperimen cermin hanya berlaku untuk sebagian sudut; belum mencakup distribusi ekor panjang GGX.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan langsung ke konsep normal microfacet $\mathbf{h}$ pada Bab 6. Rujukan: Blinn (1977); Akenine-Möller et al. (2018), Bab 5 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka eksponen $n$ Phong langsung di Blinn-Phong tanpa penyesuaian sehingga kilau tampak jauh lebih lebar dan buram.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Eksponen dan Normalisasi Energi Blinn-Phong</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan lebar sorotan Phong dan Blinn-Phong serta menjaga konservasi energi ketika kekilapan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan aproksimasi eksponen $n_B \approx 4 n_P$ dan faktor normalisasi $(n_B + 8)/(8\pi)$.</p>
  <h4>Poin bahasan</h4><p>Eksponen Phong $n_P$; eksponen Blinn-Phong $n_B$; faktor normalisasi energi $c(n_B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_B \approx 4 n_P$ (pada konfigurasi puncak normal); $f_s(\mathbf{l},\mathbf{v}) = \frac{n_B + 8}{8\pi} k_s \max(0, \mathbf{n}\cdot\mathbf{h})^{n_B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meniru kilau Phong $n_P = 32$, gunakan $n_B \approx 128$ lalu kalikan faktor normalisasi $(128+8)/(8\pi) \approx 5,41$. Pastikan faktor difus ikut dibobot $(1-k_s)$ atau dikendalikan secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat seorang artis menaikkan $n_B$ dari $8$ menjadi $128$, faktor $(n_B+8)/(8\pi)$ naik dari $0,6366$ menjadi $5,411$, menjaga energi pantul tetap seimbang dan kilau makin fokus tajam. Latihan: hitung rasio puncak kecerahan keduanya.</p>
  <h4>Batas Cakupan</h4><p>Faktor $(n_B+8)/(8\pi)$ adalah aproksimasi analitik untuk BRDF standar; pada sudut ekstrem masih terdapat sedikit penyimpangan dari 1,0.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4.A dan dibandingkan terhadap normalisasi GGX di Bab 6. Rujukan: Blinn (1977); Akenine-Möller et al. (2018), Bab 5 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $n_B = 128$ tanpa normalisasi sehingga sorotan terlihat redup di dalam adegan berintensitas tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi Shading: Flat, Gouraud, dan Phong Shading</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lokasi evaluasi persamaan pencahayaan (per-segitiga, per-vertex, atau per-fragmen) dan dampak visualnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa pencahayaan per-vertex (Gouraud) gagal menangkap sorotan spekular tajam di tengah segitiga besar.</p>
  <h4>Poin bahasan</h4><p>Flat shading (normal wajah konstan); Gouraud shading (interpolasi warna vertex); Phong shading (interpolasi normal lalu evaluasi per-piksel).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rasterisasi perspektif, normal terinterpolasi wajib dinormalisasi ulang di tahap fragmen: $\mathbf{n} = \mathrm{normalize}(\mathbf{n}_{\text{interp}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kepadatan mesh: untuk objek bersegitiga besar dengan lampu sorot tepat di tengah muka, Gouraud menghasilkan tiga sudut gelap yang diinterpolasi gelap pula sehingga sorotan lenyap total. Phong shading memulihkan sorotan bulat penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lantai datar terdiri dari hanya 2 segitiga dengan lampu titik tepat di tengah ruangan: Gouraud tidak menampilkan lingkaran terang di tengah lantai, sedangkan Phong shading menampilkannya tajam. Latihan: jelaskan kapan Gouraud masih cukup baik.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi matriks normal (*inverse-transpose*) telah dibahas di Buku 02; di sini hanya fokus pada tahap evaluasi iluminasi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan rasterisasi barysentrik Buku 02 dengan kualitas visual pencahayaan di seluruh bab selanjutnya. Rujukan: Blinn (1977); Akenine-Möller et al. (2018), Bab 5 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan normalisasi ulang $\mathbf{n}_{\text{interp}}$ pada shader fragmen sehingga bagian tengah segitiga tampak sedikit meredup.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Loop Multi-Lampu pada Forward Rendering</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi akumulasi iradiansi dari beberapa sumber cahaya dalam satu lintasan shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan operasi pencahayaan aditif dengan mengisolasi suku ambien agar tidak tergandakan oleh jumlah lampu.</p>
  <h4>Poin bahasan</h4><p>Akumulator keluaran $\mathbf{L}_{\text{out}}$; kontribusi ambien/IBL sekali; loop `for i in lights` untuk kontribusi langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{L}_{\text{out}} = \mathbf{L}_{\text{ambien}} + \sum_{i=1}^{N} \mathbf{f}_r(\mathbf{l}_i, \mathbf{v})\,\mathbf{L}_i\,\max(0,\mathbf{n}\cdot\mathbf{l}_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan fungsi `evaluateLight()` memeriksa jarak atau kontribusi $> 0$ sebelum melakukan evaluasi eksponensial. Pemisahan komponen difus dan spekular memudahkan debug visual di layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika adegan memiliki 4 lampu titik dan suku ambien $0,2$ ditaruh di dalam loop, kecerahan dasar naik menjadi $0,8$ (terlalu putih). Latihan: tulis ulang struktur pseudokode untuk 1 matahari + $N$ lampu titik.</p>
  <h4>Batas Cakupan</h4><p>Batas jumlah lampu maksimum dan optimasi register GPU dibahas di Bab 19 serta Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola eksekusi umum untuk seluruh model BRDF pada Bab 5–9. Rujukan: Blinn (1977); Akenine-Möller et al. (2018), Bab 5 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan kontribusi cahaya ambien atau emisi objek pada setiap iterasi lampu dalam loop forward.</p>
  </details>
  <details>
  <summary><h3>E. Alur Warna Linier vs sRGB pada Pencahayaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak matematis penjumlahan dan perkalian cahaya dalam ruang gamma sRGB yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi perbedaan hasil numerik antara dua lampu berintensitas $0,5$ di ruang linier versus ruang gamma $2,2$.</p>
  <h4>Poin bahasan</h4><p>Kurva elektro-optik transfer sRGB ($\gamma \approx 2,2$); tekstur albedo (encoded sRGB) vs peta data normal/roughness/metallic (linier).</p>
  <h4>Definisi &amp; notasi</h4><p>$c_{\text{lin}} \approx c_{\text{srgb}}^{2,2}$; $c_{\text{srgb}} \approx c_{\text{lin}}^{1/2,2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ubah tekstur warna (albedo/emisi) ke linier saat sampling GPU (`SRGB_ALPHA` format), lakukan seluruh penjumlahan/perkalian cahaya di ruang linier, dan konversi balik ke sRGB hanya satu kali pada tahap akhir tampilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua lampu identik masing-masing memberi kontribusi linier $0,25$ menghasilkan jumlah linier $0,50$ (nilai sRGB $\approx 0,73$). Bila dijumlahkan langsung di ruang gamma $0,5$, hasilnya tampak terlalu terang dan rasio bayangan rusak. Latihan: hitung galat warna saat albedo $0,5$ dikalikan cahaya $0,5$ tanpa dekode gamma.</p>
  <h4>Batas Cakupan</h4><p>Detail kurva ACES dan transformasi display gamut dibahas mendalam di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan fisik seluruh persamaan PBR mulai Bab 5 ke atas. Rujukan: Blinn (1977); Akenine-Möller et al. (2018), Bab 5 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menandai tekstur roughness atau normal map sebagai sRGB sehingga distribusi kekasaran dan arah normal melenceng drastis.</p>
  </details>
  <details>
  <summary><h3>F. Batas Penerapan Blinn-Phong dan Jalur Transisi ke PBR</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesenjangan kualitas Blinn-Phong dibanding PBR saat dihadapkan pada variasi pencahayaan dinamis dan material nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa migrasi shader dari alur kerja Blinn-Phong klasik ke parameter PBR Metallic-Roughness.</p>
  <h4>Poin bahasan</h4><p>Parameter lama (`diffuse`, `specular`, `shininess`) vs parameter fisik (`baseColor`, `metallic`, `roughness`).</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi pemetaan awal: $n_B \approx \frac{2}{\alpha^2} - 2$ (dengan $\alpha = r^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan aset albedo dengan melepas bayangan panggang dari tekstur warna, konversi peta glossiness ke roughness ($r = 1 - g$), dan tetapkan $F_0 = 0,04$ bagi permukaan non-logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Glossiness $g = 0,5$ setara roughness $r = 0,5$ ($\alpha = 0,25$), yang mendekati eksponen Blinn-Phong $n_B \approx 2/0,0625 - 2 = 30$. Latihan: hitung $n_B$ untuk $r = 0,2$ dan $r = 0,8$.</p>
  <h4>Batas Cakupan</h4><p>Migrasi artistik membutuhkan kalibrasi ulang pencahayaan adegan; bukan sekadar konversi rumus otomatis.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian model klasik dan mengantar masuk ke fondasi fisika Bab 5. Rujukan: Blinn (1977); Akenine-Möller et al. (2018), Bab 5 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tekstur difus lama yang sudah mengandung *baked ambient occlusion* gelap langsung menjadi albedo PBR sehingga bagian sudut menghitam dua kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hukum Fisik Refleksi dan Persamaan BRDF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan matematis yang wajib dipenuhi setiap model permukaan fisik melalui BRDF, prinsip resiprositas, konservasi energi, dan hukum Fresnel.</p>
  <details>
  <summary><h3>A. Definisi Formal Bidirectional Reflectance Distribution Function (BRDF)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan BRDF sebagai fungsi kerapatan rasio radiansi pantul terhadap iradiansi diferensial datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi domain, satuan, dan peran BRDF di dalam integral pantulan permukaan.</p>
  <h4>Poin bahasan</h4><p>Arah datang $\omega_i$ (atau $\mathbf{l}$), arah pantul/pandang $\omega_o$ (atau $\mathbf{v}$), radiansi pantul $dL_o$, iradiansi datang $dE_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_r(x, \omega_i, \omega_o) = \frac{dL_o(x, \omega_o)}{dE_i(x, \omega_i)} = \frac{dL_o(x, \omega_o)}{L_i(x, \omega_i)\cos\theta_i\,d\omega_i}$ [sr$^{-1}$].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi persamaan pantulan lokal dengan mengintegrasikan perkalian BRDF, radiansi datang, dan faktor kosinus atas hemisfer atas $\Omega$: $L_o(\omega_o) = \int_\Omega f_r(\omega_i,\omega_o) L_i(\omega_i) (\mathbf{n}\cdot\omega_i)\,d\omega_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk cermin sempurna, BRDF berbentuk fungsi delta Dirac karena semua energi datang hanya keluar di satu arah pantul. Untuk Lambertian, $f_r = \rho/\pi$ konstan bernilai $\le 1/\pi \approx 0,3183\text{ sr}^{-1}$. Latihan: verifikasi satuan [sr$^{-1}$] pada kedua sisi persamaan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas refleksi permukaan lokal (tanpa perpindahan titik masuk-keluar seperti subsurface scattering BSSRDF).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa matematis tunggal bagi Bab 6 (NDF), Bab 7 (Cook-Torrance), Bab 8 (PBR), dan Bab 14 (Kajiya). Rujukan: Cook &amp; Torrance (1982); Pharr, Jakob, &amp; Humphreys (2023), Bab 4 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai BRDF selalu harus kurang dari $1,0$—padahal sebagai kerapatan per steradian, nilai puncak spekular logam halus bisa jauh melampaui $1$ selama integralnya $\le 1$.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Sifat Wajib: Non-Negativitas, Resiprositas, dan Konservasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan fisik setiap model refleksi yang dirancang atau diunduh dari literatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga pengujian analitis (non-negatif, simetri Helmholtz, dan integral energi $\le 1$).</p>
  <h4>Poin bahasan</h4><p>Non-negativitas: $f_r \ge 0$; Resiprositas Helmholtz: $f_r(\omega_i,\omega_o) = f_r(\omega_o,\omega_i)$; Konservasi energi: $\forall \omega_o, \int_\Omega f_r(\omega_i,\omega_o)\cos\theta_i\,d\omega_i \le 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Reflektansi direksional-hemisfer $\rho_{dh}(\omega_o) = \int_\Omega f_r(\omega_i,\omega_o)\cos\theta_i\,d\omega_i \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji integrasi numerik sederhana dengan menyapu sudut datang $\theta_i$ dan azimut $\phi_i$ pada lingkungan putih seragam $L_i = 1$. Jika permukaan keluar lebih terang dari $1,0$, model tersebut menciptakan energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Model Phong asli gagal pada konservasi energi saat tidak dinormalisasi, dan gagal pada resiprositas ketika memakai lobus tak simetris tertentu. Latihan: buktikan BRDF Lambertian memenuhi ketiga sifat untuk $\rho \in [0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian kecil untuk fluoresensi atau bahan berpendar tidak masuk ranah BRDF elastis standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat lulus *furnace test* pada Bab 19 dan pemilihan model mikrofaset di Bab 6–7. Rujukan: Cook &amp; Torrance (1982); Pharr, Jakob, &amp; Humphreys (2023), Bab 4 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai puncak BRDF dengan total energi yang dipantulkan sehingga menolak formula microfacet yang benar.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Fresnel Fisik untuk Dielektrik dan Konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pantulan pada air, kaca, dan plastik menguat drastis saat dilihat dari sudut pandang landai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku Fresnel tanpa penyerapan (dielektrik, indeks bias real $\eta$) dan Fresnel dengan penyerapan (konduktor/logam, indeks bias kompleks $\eta + i\kappa$).</p>
  <h4>Poin bahasan</h4><p>Indeks bias $n_1, n_2$; koefisien ekstingsi $\kappa$ (untuk logam); polarisasi sejajar $R_p$ dan tegak lurus $R_s$; cahaya tak terpolarisasi $F = \frac{1}{2}(R_s + R_p)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada datang normal ($\theta = 0$): $F_0 = \left(\frac{n_2 - n_1}{n_2 + n_1}\right)^2$ untuk dielektrik; $F_0 = \frac{(n-1)^2 + \kappa^2}{(n+1)^2 + \kappa^2}$ untuk logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk udara ke kaca ($n_1=1,0, n_2=1,5$), hitung $F_0 = (0,5/2,5)^2 = 0,04$ ($4\%$). Pada sudut $90^\circ$ (grazing), seluruh material fisik memantulkan mendekati $100\%$ ($F \to 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Air ($n=1,333$) memiliki $F_0 \approx 0,02$ ($2\%$). Berlian ($n=2,42$) memiliki $F_0 \approx 0,17$ ($17\%$). Latihan: hitung $F_0$ untuk kristal kuarsa dengan $n = 1,54$.</p>
  <h4>Batas Cakupan</h4><p>Polarisasi gelombang tidak dilacak penuh di mesin render real-time; hanya rata-rata tak terpolarisasi yang digunakan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar warna spekular logam berwarna ($F_0$ RGB) pada Bab 8 dan aproksimasi Schlick pada Subbab 5.D. Rujukan: Cook &amp; Torrance (1982); Pharr, Jakob, &amp; Humphreys (2023), Bab 4 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan warna pantulan Fresnel berwarna pada plastik atau cat non-logam; secara fisis pantulan permukaan dielektrik bersifat akromatik (putih/kelabu).</p>
  </details>
  <details>
  <summary><h3>D. Aproksimasi Schlick dan Efisiensi Evaluasi di GPU</h3></summary>
  <p><strong>Catatan:</strong> Mengganti persamaan Fresnel kompleks yang lambat dengan polinomial derajat lima yang sangat akurat untuk produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Schlick (1994) serta varian Spherical Gaussian (Karis 2013) untuk menekan biaya instruksi GPU.</p>
  <h4>Poin bahasan</h4><p>Reflektansi normal $F_0$; kosinus sudut pandang terhadap half-vector $\mathbf{v}\cdot\mathbf{h}$ (atau $\mathbf{n}\cdot\mathbf{v}$ untuk IBL).</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{Schlick}}(\mathbf{v}, \mathbf{h}) = F_0 + (1 - F_0)(1 - \max(0,\mathbf{v}\cdot\mathbf{h}))^5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $x = 1 - \max(0,\mathbf{v}\cdot\mathbf{h})$, lalu $x_2 = x\cdot x$ dan $x_5 = x_2\cdot x_2\cdot x$ (hanya tiga perkalian tanpa fungsi `pow`). Gunakan $F_0$ vektor RGB untuk logam agar pantulan berwarna akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk plastik ($F_0 = 0,04$): pada sudut tegak ($\mathbf{v}\cdot\mathbf{h} = 1$), $F = 0,04$; pada sudut landai ($\mathbf{v}\cdot\mathbf{h} = 0,2$), $x^5 = 0,8^5 = 0,32768$, sehingga $F = 0,04 + 0,96(0,32768) \approx 0,3546$. Latihan: hitung $F$ saat $\mathbf{v}\cdot\mathbf{h} = 0,5$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi Schlick sedikit menyimpang untuk konduktor dengan kurva penurunan tajam (*dip*) sebelum sudut landai seperti emas murni di sudut menengah.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara langsung sebagai suku $F$ pada Cook-Torrance di Bab 7 dan integrasi LUT IBL di Bab 10. Rujukan: Cook &amp; Torrance (1982); Pharr, Jakob, &amp; Humphreys (2023), Bab 4 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\mathbf{n}\cdot\mathbf{v}$ alih-alih $\mathbf{v}\cdot\mathbf{h}$ untuk cahaya langsung microfacet sehingga tepi objek bersinar terlalu putih pada permukaan kasar.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Nilai Fisik $F_0$ untuk Dielektrik dan Konduktor Umum</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan angka terverifikasi bagi penyusunan pustaka material agar artist tidak menebak nilai pantulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan rentang $F_0$ linier untuk air, kaca, plastik, besi, perak, emas, dan tembaga.</p>
  <h4>Poin bahasan</h4><p>Nilai $F_0$ pada ruang linier; konversi indeks bias ke $F_0$ standar `dielectric = 0.04`.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang dielektrik umum: $0,02\text{–}0,08$; rentang konduktor murni: $0,50\text{–}1,00$ (kanal RGB berbeda-beda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Acuan linier standar industri: Air $(0,02)$, Plastik/Kaca $(0,04\text{–}0,05)$, Besi $(0,56, 0,57, 0,58)$, Tembaga $(0,95, 0,64, 0,54)$, Emas $(1,00, 0,71, 0,29)$, Perak $(0,97, 0,96, 0,91)$. Gunakan nilai ini sebagai nilai awal sebelum kalibrasi foto referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seorang seniman menggambar warna albedo tembaga di sRGB dan memakai nilai linier $(0,95, 0,64, 0,54)$ dengan `metallic = 1`, difus otomatis nol dan pantulan spekular berwarna jingga metalik hangat. Latihan: hitung $F_0$ jika $n=1,8$.</p>
  <h4>Batas Cakupan</h4><p>Angka konduktor bervariasi antar pengukuran laboratorium bergantung pada kemurnian paduan dan lapisan oksidasi permukaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka pada alur Metallic-Roughness di Bab 8 dan uji kalibrasi look-dev di Bab 19. Rujukan: Cook &amp; Torrance (1982); Pharr, Jakob, &amp; Humphreys (2023), Bab 4 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $F_0$ di bawah $0,5$ untuk logam telanjang sehingga logam tampak seperti plastik berwarna kusam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Teori Microfacet dan Fungsi Distribusi Normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana permukaan kasar dimodelkan secara statistik sebagai jutaan cermin datar mikroskopis melalui fungsi distribusi normal (NDF) Beckmann dan GGX.</p>
  <details>
  <summary><h3>A. Intuisi Mikrofaset dan Normal Efektif Half-Vector</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara kekasaran mikroskopis permukaan dengan sebaran pantulan cahaya makroskopis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa hanya mikrofaset yang normalnya sejajar dengan half-vector $\mathbf{h}$ yang memantulkan sinar dari $\mathbf{l}$ ke $\mathbf{v}$.</p>
  <h4>Poin bahasan</h4><p>Normal makro $\mathbf{n}$; normal mikro $\mathbf{m}$; half-vector $\mathbf{h} = \mathrm{normalize}(\mathbf{l}+\mathbf{v})$; fraksi mikrofaset aktif $D(\mathbf{m})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat normalisasi NDF: $\int_\Omega D(\mathbf{m})(\mathbf{n}\cdot\mathbf{m})\,d\omega_m = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bayangkan permukaan logam disikat atau pasir: permukaan halus memiliki hampir seluruh $\mathbf{m}$ mengarah dekat $\mathbf{n}$, sementara permukaan kasar menyebarkan $\mathbf{m}$ melebar sehingga pantulan menjadi kabur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permukaan benar-benar datar (cermin sempurna), $D(\mathbf{m})$ hanya bernilai tak nol tepat saat $\mathbf{m} = \mathbf{n}$. Latihan: verifikasi bahwa jika $\mathbf{m} = \mathbf{h}$, hukum pantul lokal terpenuhi antara $\mathbf{l}$ dan $\mathbf{v}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan difraksi gelombang dan interferensi lapisan tipis (skala kekasaran jauh lebih besar dari panjang gelombang cahaya tampak).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dua NDF utama pada Subbab 6.B–6.C serta suku masking-shadowing pada Bab 7. Rujukan: Walter et al. (2007); Burley (2012); Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $D(\mathbf{h})$ dengan fungsi peluang biasa tanpa menyertakan Jacobian proyeksi $1/(4\mathbf{v}\cdot\mathbf{h})$ saat diturunkan menjadi BRDF.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Distribusi Normal Beckmann</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari model NDF berbasis distribusi Gaussian kemiringan permukaan dari literatur optika klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi bentuk persamaan Beckmann dan memahami mengapa ekor distribusinya jatuh terlalu cepat untuk sebagian besar logam dan cat nyata.</p>
  <h4>Poin bahasan</h4><p>Parameter kekasaran $\alpha_b$; sudut $\theta_h = \arccos(\mathbf{n}\cdot\mathbf{h})$; kemiringan $\tan^2\theta_h = \frac{1 - (\mathbf{n}\cdot\mathbf{h})^2}{(\mathbf{n}\cdot\mathbf{h})^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{Beckmann}}(\mathbf{h}) = \frac{1}{\pi \alpha_b^2 (\mathbf{n}\cdot\mathbf{h})^4} \exp\left(\frac{(\mathbf{n}\cdot\mathbf{h})^2 - 1}{\alpha_b^2 (\mathbf{n}\cdot\mathbf{h})^2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi `ndoth2 = ndoth * ndoth`, hitung eksponensial negatifnya, dan jaga penyebut agar tidak nol pada sudut landai ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada puncak ($\mathbf{n}\cdot\mathbf{h} = 1$) dengan $\alpha_b = 0,5$, $D = 1/(\pi \cdot 0,25) \approx 1,273$. Pada $\theta_h = 45^\circ$ ($\mathbf{n}\cdot\mathbf{h} \approx 0,7071$), nilainya anjlok drastis akibat faktor eksponensial. Latihan: bandingkan penurunan terhadap GGX.</p>
  <h4>Batas Cakupan</h4><p>Fungsi `exp` pada Beckmann cenderung sedikit lebih lambat pada beberapa GPU dibanding pembagian rasional GGX.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap GGX / Trowbridge-Reitz pada Subbab 6.C. Rujukan: Walter et al. (2007); Burley (2012); Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Beckmann untuk meniru logam industri atau aspal basah sehingga halo lembut di sekitar sorotan utama tidak tampak.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi GGX (Trowbridge-Reitz) dan Ekor Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan GGX (Walter et al., 2007) menjadi standar industri film maupun game modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus GGX yang ringan secara komputasi dan membandingkan ekor cahayanya terhadap Beckmann dan data terukur.</p>
  <h4>Poin bahasan</h4><p>Parameter kekasaran $\alpha \in (0, 1]$; $\cos\theta_h = \mathbf{n}\cdot\mathbf{h}$; referensi Trowbridge-Reitz (1975) dan Walter et al. (2007).</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{GGX}}(\mathbf{h}) = \frac{\alpha^2}{\pi\left((\mathbf{n}\cdot\mathbf{h})^2(\alpha^2 - 1) + 1\right)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung `a2 = alpha * alpha`, `d = (ndoth * ndoth) * (a2 - 1.0) + 1.0`, lalu kembalikan `a2 / (PI * d * d)`. Jaga agar $\alpha$ memiliki batas bawah (mis. $0,002\text{–}0,02$) agar kilau tidak hilang karena presisi floating-point.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada puncak ($\mathbf{n}\cdot\mathbf{h}=1$) dengan $\alpha = 0,5$ ($\alpha^2 = 0,25$), $D = 0,25 / (\pi \cdot 0,25^2) \approx 1,273$ — sama di puncak dengan Beckmann, namun ekornya jauh lebih lebar di sudut $45^\circ$: $d = 0,5(-0,75)+1=0,625 \Rightarrow D \approx 0,2037$. Latihan: hitung $D_{\text{GGX}}$ pada $\alpha=0,25$.</p>
  <h4>Batas Cakupan</h4><p>Varian GTR (Generalized Trowbridge-Reitz) dengan parameter eksponen ekor tambahan hanya disinggung sebagai perluasan Disney.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam formulasi penuh Cook-Torrance di Bab 7 dan prefiltering cubemap IBL di Bab 10. Rujukan: Walter et al. (2007); Burley (2012); Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan $\alpha = 0,0$ persis sehingga terjadi pembagian nol (`NaN`) pada shader saat permukaan disetel benar-benar licin.</p>
  </details>
  <details>
  <summary><h3>D. Reparameterisasi Kekasaran Perseptual $\alpha = r^2$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa nilai slider *roughness* seniman perlu dikuadratkan sebelum masuk ke persamaan GGX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan transisi visual linear slider `roughness` vs `alpha` dan menjamin stabilitas kurva di seluruh rentang $[0,1]$.</p>
  <h4>Poin bahasan</h4><p>Roughness perseptual $r \in [0, 1]$ (dari tekstur/UI); roughness fisis $\alpha = r^2$ (Burley 2012; Karis 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan standar Disney/UE4/glTF 2.0: $\alpha = r^2$; batas minimum aman `r_clamped = max(r, 0.045)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan tekstur kekasaran dalam rentang perseptual linier $[0,1]$, lalu kuadratkan di shader sebelum menghitung $D_{\text{GGX}}$ dan $G_{\text{Smith}}$. Ini mencegah permukaan tampak terlalu mengilap di $r=0,1\text{–}0,3$ dan terlalu datar di atas $r=0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $r=0,5$, $\alpha = 0,25$ dan $\alpha^2 = 0,0625$ menghasilkan sorotan satin yang tampak tepat di tengah antara cermin ($r=0$) dan kapur ($r=1$). Latihan: hitung $\alpha$ dan $\alpha^2$ untuk $r=0,2, 0,5, 0,8$.</p>
  <h4>Batas Cakupan</h4><p>Beberapa mesin offline lawas memakai pemetaan linier $\alpha = r$; selalu cek dokumentasi aset saat menukar tekstur antar-engine.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar tunggal bagi Bab 7 (Smith GGX) dan Bab 8 (Metallic-Roughness). Rujukan: Walter et al. (2007); Burley (2012); Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguadratkan $r$ sehingga material bertekstur `roughness = 0,5` tampil sekasar beton berdebu.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi GGX Anisotropik untuk Logam Sikat dan Kain</h3></summary>
  <p><strong>Catatan:</strong> Memperluas NDF isotropik ke kasus ketika alur goresan mikro sejajar satu arah tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan GGX anisotropik berbasis basis lokal tangen-bitangen $(\mathbf{t}, \mathbf{b}, \mathbf{n})$.</p>
  <h4>Poin bahasan</h4><p>Kekasaran arah tangen $\alpha_x$ dan bitangen $\alpha_y$; parameter anisotropi $a \in [-1, 1]$; aspek $\text{aspect} = \sqrt{1 - 0,9\,a}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{aniso}}(\mathbf{h}) = \frac{1}{\pi \alpha_x \alpha_y \left((\mathbf{t}\cdot\mathbf{h})^2/\alpha_x^2 + (\mathbf{b}\cdot\mathbf{h})^2/\alpha_y^2 + (\mathbf{n}\cdot\mathbf{h})^2\right)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun vektor tangen kontinu dari UV atau sumbu objek (perhatikan kutub bola), pisahkan $\alpha_x = \alpha/\text{aspect}$ dan $\alpha_y = \alpha\cdot\text{aspect}$, lalu evaluasi persamaan dengan proyeksi $\mathbf{h}$ ke $\mathbf{t}, \mathbf{b}, \mathbf{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Panci baja tahan karat yang disikat melingkar memiliki $\alpha_x = 0,1$ dan $\alpha_y = 0,6$, memanjangkan garis kilau tegak lurus arah goresan. Latihan: verifikasi rumus kembali menjadi GGX isotropik ketika $\alpha_x = \alpha_y = \alpha$.</p>
  <h4>Batas Cakupan</h4><p>Pembangunan peta aliran tangen (tangent flow map) berada pada cakupan Texture Mapping Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi artistik di luar PBR dasar pada Bab 8 (Principled BRDF). Rujukan: Walter et al. (2007); Burley (2012); Akenine-Möller et al. (2018), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tangen yang patah di sepanjang jahitan UV sehingga garis kilau anisotropik terputus secara mencolok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fungsi Masking-Shadowing Smith dan Formulasi Cook-Torrance</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan NDF (Bab 6), Fresnel (Bab 5), dan faktor atenuasi geometris Smith ke dalam BRDF spekular Cook-Torrance lengkap beserta koreksi kehilangan energi *multi-scattering*.</p>
  <details>
  <summary><h3>A. Fenomena Shadowing dan Masking pada Mikrofaset</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa sebagian mikrofaset yang menghadap $\mathbf{h}$ tetap tidak menyumbang cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kejadian *shadowing* (sinar datang terhalang punggung mikrofaset lain) dan *masking* (sinar pantul terhalang sebelum mencapai kamera).</p>
  <h4>Poin bahasan</h4><p>Arah cahaya $\mathbf{l}$; arah pengamat $\mathbf{v}$; fungsi shadowing-masking monomikro $G_1(\mathbf{v})$; fungsi gabungan $G_2(\mathbf{l}, \mathbf{v})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi normalisasi area mikrofaset memaksa $G_2 \in [0, 1]$ dan memastikan $G_2 \to 0$ bila salah satu arah sejajar permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sudut pandang sangat landai, mikrofaset yang saling menutupi mencegah energi BRDF meledak menjadi tak terhingga akibat penyebut $4(\mathbf{n}\cdot\mathbf{l})(\mathbf{n}\cdot\mathbf{v})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bayangkan dinding bata mikro: dari atas ($\theta=0^\circ$) semua dasar celah terlihat ($G_2 \approx 1$), sedangkan dari samping rendah ($\theta=85^\circ$) hampir seluruh dasar celah terhalang ($G_2 \ll 1$). Latihan: jelaskan efek pada kecerahan permukaan kasar di sudut landai.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada pendekatan statistik tinggi permukaan tak berkorelasi hingga berkorelasi tinggi (Smith).</p>
  <h4>Keterkaitan</h4><p>Melengkapi penyebut BRDF Cook-Torrance pada Subbab 7.D. Rujukan: Heitz (2014); Karis (2013); Kulla &amp; Conty (2017).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $G$ dengan menetapkannya $=1$ sehingga tepi bola kasar bercahaya putih menyala secara tidak realistis.</p>
  </details>
  <details>
  <summary><h3>B. Model Smith Separable vs Height-Correlated GGX</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi dua bentuk $G_2$ standar untuk distribusi GGX (Heitz 2014).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan faktor visibilitas $V(\mathbf{l}, \mathbf{v}) = \frac{G_2}{4(\mathbf{n}\cdot\mathbf{l})(\mathbf{n}\cdot\mathbf{v})}$ yang menyederhanakan perkalian di shader.</p>
  <h4>Poin bahasan</h4><p>Fungsi bantu Smith-GGX $\Lambda(\omega) = \frac{-1 + \sqrt{1 + \alpha^2 \tan^2\theta}}{2}$; bentuk terpisah $G_2 = G_1(\mathbf{l}) G_1(\mathbf{v})$; bentuk height-correlated $G_2 = \frac{1}{1 + \Lambda(\mathbf{l}) + \Lambda(\mathbf{v})}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{GGX-corr}} = \frac{0,5}{(\mathbf{n}\cdot\mathbf{l})\sqrt{(\mathbf{n}\cdot\mathbf{v})^2(1-\alpha^2)+\alpha^2} + (\mathbf{n}\cdot\mathbf{v})\sqrt{(\mathbf{n}\cdot\mathbf{l})^2(1-\alpha^2)+\alpha^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk *height-correlated* memperhitungkan fakta bahwa permukaan tinggi lebih jarang tertutup dibanding lembah dalam, sehingga menghemat energi berlebih dan menghilangkan penyebut $4(\mathbf{n}\cdot\mathbf{l})(\mathbf{n}\cdot\mathbf{v})$ langsung di rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus $\mathbf{n}\cdot\mathbf{l} = \mathbf{n}\cdot\mathbf{v} = 0,5$ dengan $\alpha = 0,5$, $G_2$ terpisah menghasilkan sedikit nilai lebih kecil (terlalu gelap di sudut grazing) dibanding $G_2$ height-correlated. Latihan: evaluasi $G_1$ saat $\theta = 0^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Varian masking-shadowing anisotropik Smith tidak diturunkan penuh di sini; hanya dirujuk ke Heitz (2014).</p>
  <h4>Keterkaitan</h4><p>Menjadi inti implementasi akurat pada Filament, Frostbite, dan Godot modern. Rujukan: Heitz (2014); Karis (2013); Kulla &amp; Conty (2017).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $G_2$ separabel lalu lupa bahwa model tersebut melebih-lebihkan penggelapan pada roughness tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Schlick-GGX (Unreal Engine 4 / Karis 2013)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan penyederhanaan aritmetika $G_1$ cepat yang sangat populer di industri game.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rumus faktor kekasaran $k$ untuk pencahayaan langsung versus pencahayaan berbasis citra (IBL).</p>
  <h4>Poin bahasan</h4><p>Parameter kekasaran remapped untuk cahaya langsung: $k_{\text{direct}} = \frac{(r + 1)^2}{8}$; untuk IBL: $k_{\text{IBL}} = \frac{r^2}{2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_1(\mathbf{v}) = \frac{\mathbf{n}\cdot\mathbf{v}}{(\mathbf{n}\cdot\mathbf{v})(1 - k) + k}$; $G_2(\mathbf{l}, \mathbf{v}) = G_1(\mathbf{l}) G_1(\mathbf{v})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `k_direct` saat mengevaluasi lampu analitik agar mengurangi *hotness* berlebih di dekat sudut pantul normal, dan gunakan `k_ibl` saat membangun LUT BRDF IBL di Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r = 0,5$: $k_{\text{direct}} = (1,5)^2 / 8 = 0,28125$, sedangkan $k_{\text{IBL}} = 0,25 / 2 = 0,125$. Pada $\mathbf{n}\cdot\mathbf{v} = 0,5$, $G_1$ langsung bernilai $0,5 / (0,5\cdot 0,71875 + 0,28125) = 0,7805$. Latihan: hitung $G_1$ untuk $r=1,0$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi ini memiliki sedikit deviasi terhadap Smith height-correlated Heitz (2014) pada sudut sangat rendah.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan split-sum approximation Karis (2013) pada Bab 10. Rujukan: Heitz (2014); Karis (2013); Kulla &amp; Conty (2017).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $k_{\text{direct}}$ di dalam pembangun LUT IBL atau sebaliknya sehingga pantulan logam di lingkungan HDR tampak terlalu gelap.</p>
  </details>
  <details>
  <summary><h3>D. Formulasi Lengkap Cook-Torrance Specular BRDF</h3></summary>
  <p><strong>Catatan:</strong> Merangkai seluruh komponen fisik ke dalam satu persamaan spekular terpadu yang siap diimplementasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perkalian $D$, $F$, $G$ serta penyebut Jacobian dan menjaga stabilitas numerik untuk $\mathbf{n}\cdot\mathbf{l}, \mathbf{n}\cdot\mathbf{v} \to 0$.</p>
  <h4>Poin bahasan</h4><p>NDF $D(\mathbf{h})$; Fresnel $F(\mathbf{v}, \mathbf{h})$; Shadowing-masking $G(\mathbf{l}, \mathbf{v})$ (atau visibilitas $V$).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{spec}}(\mathbf{l}, \mathbf{v}) = \frac{D(\mathbf{h})\,F(\mathbf{v}, \mathbf{h})\,G(\mathbf{l}, \mathbf{v})}{4(\mathbf{n}\cdot\mathbf{l})(\mathbf{n}\cdot\mathbf{v})} = D(\mathbf{h})\,F(\mathbf{v}, \mathbf{h})\,V(\mathbf{l}, \mathbf{v})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan penjaga epsilon kecil pada penyebut (`max(4.0 * ndotl * ndotv, 1e-5)`), lalu gabungkan dengan suku difus yang sudah dikalikan $(1 - F)(1 - m)$ agar energi total terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah dielektrik kasar ($m=0, r=0,6$) menerima cahaya tegak lurus ($\mathbf{n}\cdot\mathbf{l}=\mathbf{n}\cdot\mathbf{v}=1$), $D_{\text{GGX}}$ bernilai $\approx 2,457$, $F = 0,04$, $G = 1$, sehingga $f_{\text{spec}} \approx 0,0246\text{ sr}^{-1}$. Latihan: hitung $f_{\text{spec}}$ untuk emas ($F_0 = (1,00, 0,71, 0,29)$) dengan konfigurasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi spekular dari lingkungan penuh (dibahas di Bab 10) maupun kode HLSL/GLSL spesifik (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus pusat seluruh model material PBR pada Bab 8. Rujukan: Heitz (2014); Karis (2013); Kulla &amp; Conty (2017).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan lagi $f_{\text{spec}}$ dengan faktor $(1-F)$ secara tidak sengaja atau lupa mengalikan keluaran akhir BRDF dengan $\max(0,\mathbf{n}\cdot\mathbf{l})$.</p>
  </details>
  <details>
  <summary><h3>E. Kehilangan Energi Single-Scattering dan Koreksi Multi-Scattering</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kelemahan klasik Cook-Torrance di mana logam sangat kasar tampak terlalu gelap dibanding dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konsep kompensasi energi Kulla-Conty (2017) / Fdez-Agüera (2019) berbasis integral LUT.</p>
  <h4>Poin bahasan</h4><p>Albedo terarah $E(\mu) = \int_\Omega f_{\text{ss}}(\omega_i,\omega_o)\cos\theta_i\,d\omega_i$; kehilangan energi $(1 - E(\mu))$; faktor penguat $1 + F_0\left(\frac{1}{E_{\text{ss}}} - 1\right)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada logam ideal ($F_0 = 1$), uji tungku putih menuntut total pantulan $= 1,0$ di semua roughness.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa koreksi, cahaya yang memantul antar-mikrofaset dianggap terserap hilang sehingga bola perak dengan $r=1,0$ bisa kehilangan lebih dari $30\%$ kecerahan. Tambahkan suku kompensasi *multi-scattering* memakai nilai $E_{\text{ss}}$ yang sudah tersimpan di LUT BRDF IBL.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola emas kasar ($r=0,9$) dengan single-scattering Cook-Torrance tampak cokelat tua gelap; setelah diberi kompensasi multi-scattering, kecerahannya pulih mendekati emas pasir asli. Latihan: jelaskan mengapa efek ini jauh lebih tampak pada logam daripada dielektrik.</p>
  <h4>Batas Cakupan</h4><p>Koreksi multi-scattering ini adalah aproksimasi energi terarah, bukan simulasi penelusuran pantulan mikro penuh.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan generator BRDF Integration LUT di Subbab 10.E dan uji tungku di Bab 19. Rujukan: Heitz (2014); Karis (2013); Kulla &amp; Conty (2017).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan intensitas lampu global secara manual untuk mengatasi logam kasar yang gelap, sehingga material lain ikut meledak terang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Alur Kerja Material PBR: Metallic-Roughness dan Specular-Glossiness</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan persamaan Cook-Torrance ke parameter artistik standar industri (Disney Principled, glTF 2.0, UE4/Unity/Godot) serta perluasan lapisan material khusus.</p>
  <details>
  <summary><h3>A. Parameterisasi Metallic-Roughness (glTF 2.0 / UE4)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana empat parameter kompak mampu merepresentasikan hampir seluruh material padat sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pembagian warna difus $c_{\text{diff}}$ dan reflektansi spekular $F_0$ sebagai fungsi biner-kontinu dari nilai `metallic`.</p>
  <h4>Poin bahasan</h4><p>Warna dasar `baseColor` $\mathbf{c}_b$; `metallic` $m \in [0, 1]$; `roughness` $r \in [0, 1]$; $F_{0,\text{diel}} = 0,04$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{c}_{\text{diff}} = (1 - m)\,\mathbf{c}_b$; $\mathbf{F}_0 = \mathrm{mix}(0,04,\, \mathbf{c}_b,\, m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai `metallic` dianjurkan hampir selalu $0$ (dielektrik) atau $1$ (konduktor murni); nilai antara hanya digunakan untuk transisi tepi oksidasi/karat atau debu tipis di atas logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tembaga ($m=1$, $\mathbf{c}_b=(0,95, 0,64, 0,54)$), $\mathbf{c}_{\text{diff}} = (0,0,0)$ dan $\mathbf{F}_0 = (0,95, 0,64, 0,54)$. Untuk plastik merah ($m=0$, $\mathbf{c}_b=(0,8, 0,1, 0,1)$), $\mathbf{c}_{\text{diff}} = (0,8, 0,1, 0,1)$ dan $\mathbf{F}_0 = (0,04, 0,04, 0,04)$. Latihan: hitung keduanya saat $m=0,5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan perubahan indeks bias dielektrik kecuali melalui ekstensi `specular` atau `IOR`.</p>
  <h4>Keterkaitan</h4><p>Menjadi antarmuka utama yang mengumpan data ke Bab 7 (Cook-Torrance) dan Bab 10 (IBL). Rujukan: Burley (2012); Karis (2013); Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Menaruh nilai warna putih murni $(1,1,1)$ atau hitam murni $(0,0,0)$ pada `baseColor` dielektrik padahal batasan fisik alaminya berada sekitar $0,02\text{–}0,90$.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Metallic-Roughness vs Specular-Glossiness</h3></summary>
  <p><strong>Catatan:</strong> Menelaah keunggulan, konsumsi memori, dan artefak tepi kedua alur kerja PBR utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan kanal tekstur dan kemungkinan membuat material tak realistis di tiap alur.</p>
  <h4>Poin bahasan</h4><p>Alur `Specular-Glossiness`: `diffuse` (RGB), `specular` ($F_0$ RGB), `glossiness` ($g = 1 - r$).</p>
  <h4>Definisi &amp; notasi</h4><p>Memori per piksel: Metallic-Roughness memakai `baseColor` (3 kanal) + `metallic` (1) + `roughness` (1) = 5 kanal; Specular-Glossiness memakai `diffuse` (3) + `specular` (3) + `glossiness` (1) = 7 kanal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Metallic-Roughness untuk efisiensi memori dan konsistensi fisik ketat (standar glTF 2.0, UE5, Godot). Gunakan Specular-Glossiness hanya bila proyek membutuhkan kontrol warna spekular bebas untuk dielektrik eksotis atau konversi aset warisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perbatasan tekstur antara cat ($m=0$) dan logam ($m=1$), interpolasi linier Metallic-Roughness dapat memunculkan garis tipis abu-abu (nilai $m \approx 0,5$); resolusi tekstur memadai meminimalkan artefak ini. Latihan: hitung penghematan VRAM untuk tekstur $4096\times 4096$ RGBA8.</p>
  <h4>Batas Cakupan</h4><p>Konversi shader antar-engine di luar pemetaan parameter tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.A dan membantu evaluasi kompatibilitas aset produksi. Rujukan: Burley (2012); Karis (2013); Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Membuat warna `diffuse` terang sekaligus `specular` terang pada alur Specular-Glossiness sehingga melanggar konservasi energi.</p>
  </details>
  <details>
  <summary><h3>C. Ikhtisar Disney Principled BRDF (Burley 2012)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau prinsip desain material terpadu dari produksi film fitur yang mengilhami PBR real-time modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lima prinsip Burley (2012): parameter intuitif, jumlah sedikit, rentang $[0,1]$, perilaku ekstrem tetap masuk akal, dan bebas kombinasi merusak.</p>
  <h4>Poin bahasan</h4><p>Parameter tambahan khas Disney: `subsurface`, `specularTint`, `anisotropic`, `sheen`, `sheenTint`, `clearcoat`, `clearcoatGloss`.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan `clearcoat` mengevaluasi lobus GGX kedua yang terpisah (biasanya $F_0 = 0,04$ tetap) di atas material dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan komponen dasar (metal/dielektrik) lalu tambahkan lapisan bening (`clearcoat`) dengan mengatenuasi cahaya yang menembus ke lapisan bawah berdasarkan Fresnel lapisan atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Cat mobil metalik dimodelkan dengan `baseColor` biru tua, `metallic = 0,85`, `roughness = 0,35`, lalu `clearcoat = 1,0` dan `clearcoatRoughness = 0,05` agar menghasilkan dua sorotan sekaligus. Latihan: identifikasi pasangan parameter untuk kayu pernis.</p>
  <h4>Batas Cakupan</h4><p>Model lengkap Disney BSDF 2015 yang mencakup refraksi transparan penuh dirujuk ke Bab 9 dan Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori NDF Bab 6 dengan material berlapis praktis pada Subbab 8.D. Rujukan: Burley (2012); Karis (2013); Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan seluruh parameter Disney sekaligus di setiap material sehingga merusak anggaran performa GPU tanpa perubahan visual berarti.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan Lapisan Material: Clearcoat, Sheen, dan Iridescence</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan fenomena mikroskopis yang tidak tercakup oleh satu lobus Cook-Torrance tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi `clearcoat` (pernis/mobil), `sheen` (serat kain beludru), dan lapisan tipis (*thin-film iridescence*).</p>
  <h4>Poin bahasan</h4><p>Faktor lapisan `clearcoat` $c_c \in [0,1]$; lobus retro-refleksi Charlie/Ashikhmin untuk `sheen`; ketebalan film nanometer $d$ untuk iridesensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada `clearcoat`: $L_o = (1 - c_c F_{\text{coat}}) L_{\text{base}} + c_c F_{\text{coat}} L_{\text{coat}}$ (dengan penyesuaian skala).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `sheen` pada sudut pandang landai untuk meniru pantulan serat benang kain (warna lembut keputihan), dan `clearcoat` untuk permukaan basah atau dipernis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaket beludru hijau tanpa `sheen` tampak seperti plastik buram hijau; tambahan `sheen = 1,0` dengan kekasaran tinggi memberi kilau tepi lembut khas kain. Latihan: jelaskan mengapa air hujan di atas aspal dapat dimodelkan memakai `clearcoat`.</p>
  <h4>Batas Cakupan</h4><p>Penurunan interferensi optik thin-film gelombang penuh (Matriks Transfer) dibatasi hanya pada prinsip ketebalan film.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 8.C dan mendukung variasi aset karakter/kendaraan. Rujukan: Burley (2012); Karis (2013); Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan `specular` tinggi biasa untuk meniru kain beludru sehingga kain justru terlihat seperti lateks atau kulit mengilap.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Rentang Albedo dan Material Referensi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebocoran cahaya dan kontras berlebih akibat nilai tekstur albedo yang melanggar batas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rentang kecerahan albedo terukur untuk batu, kayu, tanah, salju, aspal, dan logam murni.</p>
  <h4>Poin bahasan</h4><p>Nilai sRGB vs linier untuk albedo; referensi *chart* Macbeth / ColorChecker 24-patch.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang fisik aman dielektrik: arang/aspal basah $\approx 0,02\text{–}0,05$ linier ($\text{sRGB } 40\text{–}60$); salju segar $\approx 0,80\text{–}0,90$ linier ($\text{sRGB } 230\text{–}242$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan penjagaan pada pipeline aset: tidak ada permukaan dielektrik alami yang bernilai sRGB di bawah $30$ (hitam pekat) atau di atas $243$ (putih sempurna), agar cahaya masih mampu membentuk gradasi bayangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tembok beton terang umumnya berada di sekitar albedo linier $0,35\text{–}0,55$; memakai putih $(1,0,1,0,1,0)$ membuatnya memantulkan $100\%$ energi dan membuat interior terlalu silau. Latihan: ukur kecerahan rata-rata sampel albedo kayu ek dan bandingkan terhadap rentang aman.</p>
  <h4>Batas Cakupan</h4><p>Fotogrametri dan penghapusan bayangan *de-lighting* tekstur dibahas terpisah pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi uji look-dev bola abu-abu dan krom pada Bab 19. Rujukan: Burley (2012); Karis (2013); Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Menilai albedo hanya di bawah satu lampu kuat yang tidak terkalibrasi lalu mengira warna tersebut sudah akurat secara fisis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Model Refleksi Difus Fisik dan Transmisi Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi model permukaan di luar difus Lambertian sederhana dengan meninjau permukaan sangat kasar (Oren-Nayar, Burley) serta dasar refraksi transparan dan translusensi.</p>
  <details>
  <summary><h3>A. Difus Oren-Nayar untuk Permukaan Sangat Kasar</h3></summary>
  <p><strong>Catatan:</strong> Menangani penyimpangan permukaan berbutir (plester, pasir, bulan) dari hukum Lambertian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi aproksimasi Oren-Nayar (1994) berbasis simpangan baku kemiringan mikrofaset $\sigma$.</p>
  <h4>Poin bahasan</h4><p>Sudut datang/pandang $(\theta_i, \phi_i)$ dan $(\theta_r, \phi_r)$; simpangan baku sudut kemiringan $\sigma$ (radian).</p>
  <h4>Definisi &amp; notasi</h4><p>$A = 1 - 0,5\frac{\sigma^2}{\sigma^2 + 0,33}$; $B = 0,45\frac{\sigma^2}{\sigma^2 + 0,09}$; $f_{r} = \frac{\rho}{\pi}(A + B\max(0,\cos(\phi_i-\phi_r))\sin\alpha\tan\beta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $\alpha = \max(\theta_i, \theta_r)$ dan $\beta = \min(\theta_i, \theta_r)$, Oren-Nayar meningkatkan kecerahan ketika cahaya datang dari belakang kamera (retro-refleksi), meratakan gradasi tepi bola sehingga tampak kering berdebu.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $\sigma = 0$, diperoleh $A=1, B=0$ sehingga kembali tepat ke model Lambertian. Pada $\sigma = 0,5\text{ rad}$, $A \approx 0,784$ dan $B \approx 0,331$. Latihan: jelaskan mengapa permukaan bulan purnama terlihat rata seperti cakram dibanding bola Lambertian.</p>
  <h4>Batas Cakupan</h4><p>Variasi Oren-Nayar *qualitative* (mengabaikan inter-refleksi) tidak menjamin konservasi energi $100\%$ di semua sudut ekstrem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi difus selain Lambertian (Bab 3) dan dibandingkan terhadap Burley diffuse pada Subbab 9.B. Rujukan: Walter et al. (2007); Burley (2012); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai Oren-Nayar pada plastik halus sehingga permukaan kehilangan gradasi terminator bayangan yang tajam.</p>
  </details>
  <details>
  <summary><h3>B. Model Difus Burley (Disney) dan Trade-Off Real-Time</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari model difus yang memadukan Fresnel dan retro-refleksi grazing yang cocok untuk data terukur MERL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang selisih kualitas visual vs biaya komputasi antara Burley diffuse dan Lambertian.</p>
  <h4>Poin bahasan</h4><p>Parameter retro-refleksi $F_{D90} = 0,5 + 2 r (\mathbf{v}\cdot\mathbf{h})^2$; roughness perseptual $r$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_d = \frac{\rho}{\pi}\left(1 + (F_{D90}-1)(1-\mathbf{n}\cdot\mathbf{l})^5\right)\left(1 + (F_{D90}-1)(1-\mathbf{n}\cdot\mathbf{v})^5\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suku Fresnel sudut datang dan pandang menggunakan perkalian cepat tanpa `pow`. Karena pengaruhnya ringan pada adegan game ramai dan rumit untuk IBL, mesin seperti UE4 memilih tetap memakai Lambertian (Karis 2013), sementara Filament dan Frostbite menyediakan varian ternormalisasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk permukaan sangat kasar ($r=1$) di sudut grazing ($\mathbf{v}\cdot\mathbf{h}=1$), $F_{D90} = 2,5$ meningkatkan tepi terang secara lembut. Untuk permukaan halus ($r=0$), $F_{D90}=0,5$ sedikit menggelapkan tepi. Latihan: hitung $F_{D90}$ saat $r=0,5$ dan $\mathbf{v}\cdot\mathbf{h}=0,8$.</p>
  <h4>Batas Cakupan</h4><p>Varian Burley tanpa normalisasi sedikit melampaui energi $1,0$; gunakan versi koreksi energi Frostbite bila dipakai dalam sistem terkalibrasi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Subbab 8.C (Disney Principled) dengan keputusan performa rendering real-time. Rujukan: Walter et al. (2007); Burley (2012); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Burley diffuse pada pencahayaan langsung sementara IBL memakai konvolusi Lambertian murni tanpa menyadari selisih tepi tipisnya.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Snellius dan Refraksi pada Dielektrik Halus</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan arah pembelokan cahaya yang menembus kaca, air, atau lensa transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor refraksi $\mathbf{t}$, rasio indeks bias $\eta = n_i/n_t$, dan syarat pemantulan dalam total (TIR).</p>
  <h4>Poin bahasan</h4><p>Indeks bias medium asal $n_i$ dan tujuan $n_t$; sudut datang $\theta_i$ dan bias $\theta_t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_i \sin\theta_i = n_t \sin\theta_t$; diskriminan $k = 1 - \eta^2(1 - (\mathbf{n}\cdot\omega_i)^2)$. Jika $k < 0$, terjadi Total Internal Reflection (TIR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda $k$: bila $k \ge 0$, vektor refraksi dihitung sebagai $\mathbf{t} = \eta(-\omega_i) + (\eta(\mathbf{n}\cdot\omega_i) - \sqrt{k})\mathbf{n}$. Padukan cahaya pantul dan bias menggunakan bobot Fresnel $F$ dan $(1-F)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar keluar dari air ($n_i=1,333$) ke udara ($n_t=1,0$), sehingga $\eta = 1,333$. Sudut kritis terjadi saat $\sin\theta_c = 1/1,333 \approx 0,750 \Rightarrow \theta_c \approx 48,6^\circ$. Latihan: hitung sudut bias sinar yang datang dari udara ke kaca ($n_t=1,5$) pada sudut $30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dispersi kromatik panjang gelombang maupun kaustik foton; penelusuran berkas refraktif mendalam ada di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi mikrofaset transmisi kasar (Subbab 9.D) dan translusensi (Subbab 9.E). Rujukan: Walter et al. (2007); Burley (2012); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik normal $\mathbf{n}$ dan rasio $\eta$ saat sinar keluar dari dalam medium kaca kembali ke udara.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran Umum BTDF Mikrofaset Kasar (Walter et al. 2007)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teori mikrofaset dari refleksi (BRDF) ke transmisi melalui permukaan kasar seperti kaca buram (frosted glass).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi half-vector transmisi $\mathbf{h}_t$ dan perbedaan Jacobian dibanding pantulan.</p>
  <h4>Poin bahasan</h4><p>Half-vector transmisi $\mathbf{h}_t = -\mathrm{normalize}(n_i \mathbf{l} + n_t \mathbf{v})$; fungsi BSDF total $f = f_r + f_t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_t(\mathbf{l}, \mathbf{v}) = \frac{|\mathbf{l}\cdot\mathbf{h}_t|\,|\mathbf{v}\cdot\mathbf{h}_t|}{(\mathbf{n}\cdot\mathbf{l})(\mathbf{n}\cdot\mathbf{v})} \frac{n_t^2 (1 - F(\mathbf{l},\mathbf{h}_t))\,G(\mathbf{l},\mathbf{v})\,D(\mathbf{h}_t)}{(n_i(\mathbf{l}\cdot\mathbf{h}_t) + n_t(\mathbf{v}\cdot\mathbf{h}_t))^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berbeda dari refleksi yang simetris terhadap $n_i, n_t$, transmisi menuntut faktor skala radiansi $(n_t / n_i)^2$ saat sinar berpindah medium agar mematuhi hukum etendue optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kaca buram ($r=0,4$), objek di belakangnya tampak kabur sekaligus sorotan di belakangnya melebar bergeser menuju sudut landai akibat refraksi mikrofaset. Latihan: jelaskan mengapa arah $\mathbf{h}_t$ tidak sekadar $\mathrm{normalize}(\mathbf{l}+\mathbf{v})$.</p>
  <h4>Batas Cakupan</h4><p>Importance sampling dan evaluasi Monte Carlo penuh untuk BSDF Walter et al. (2007) dibahas rinci di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup teori mikrofaset terpadu yang dimulai pada Bab 6. Rujukan: Walter et al. (2007); Burley (2012); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor penyesuaian indeks bias pada penyebut BTDF atau memakai faktor $1/2$ sembarang antara pantul dan bias.</p>
  </details>
  <details>
  <summary><h3>E. Translusensi Tipis, Hukum Beer-Lambert, dan Pemisahan Energi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan penyerapan warna pada kaca/cairan berwarna dan tembus cahaya pada daun atau kertas tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum penyerapan Beer-Lambert berdasarkan jarak tempuh sinar di dalam medium $d$.</p>
  <h4>Poin bahasan</h4><p>Koefisien penyerapan $\sigma_a$ [m$^{-1}$]; jarak tempuh $d$ [m]; transmitansi $T(d) = e^{-\sigma_a d}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk objek tipis satu lapis (daun/kain tirai): $L_{\text{trans}} = c_{\text{trans}} \cdot L_i \cdot \max(0, (-\mathbf{n})\cdot\mathbf{l})$ (dengan sedikit pembengkokan normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan warna transmisi pada jarak referensi tertentu ($d_{\text{ref}}$), lalu turunkan $\sigma_a = -\ln(T_{\text{ref}})/d_{\text{ref}}$ agar bagian kaca tipis tetap bening sedangkan bagian tebal tampak pekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kaca hijau menyerap sehingga pada ketebalan $0,1\text{ m}$ cahaya merah tersisa $0,2$ ($T=0,2$), maka $\sigma_{a,R} = -\ln(0,2)/0,1 \approx 16,09\text{ m}^{-1}$. Latihan: hitung transmitansi cahaya merah pada ketebalan $0,2\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi BSSRDF subsurface scattering penuh untuk kulit manusia atau lilin padat (hanya ranah tipis dan pengantar).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan interaksi permukaan lokal (Bab 5–9) sebelum beralih ke pencahayaan lingkungan (Bab 10). Rujukan: Walter et al. (2007); Burley (2012); Pharr, Jakob, &amp; Humphreys (2023), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan transparansi alpha blending biasa untuk kaca bening sehingga sorotan spekular permukaan ikut memudar transparan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pencahayaan Berbasis Citra (Image-Based Lighting / IBL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik menerangi objek 3D memakai foto panorama HDR lingkungan melalui konvolusi difus, aproksimasi split-sum Karis (2013), serta koreksi paralaks untuk ruangan tertutup.</p>
  <details>
  <summary><h3>A. Peta Lingkungan HDR: Equirectangular dan Cubemap</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan data pencahayaan sekeliling bola penuh ($4\pi\text{ sr}$) dalam rentang dinamis tinggi tanpa pemotongan putih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi koordinat arah 3D $\mathbf{d}=(x,y,z)$ ke koordinat UV equirectangular maupun enam muka cubemap.</p>
  <h4>Poin bahasan</h4><p>Format float/half-float (`RGBA16F`, `.hdr` Radiance RGBE, `.exr`); proyeksi equirectangular vs cubemap (6 sisi).</p>
  <h4>Definisi &amp; notasi</h4><p>$u = \frac{\mathrm{atan2}(z, x)}{2\pi} + 0,5$, $v = \frac{\arcsin(y)}{\pi} + 0,5$ untuk arah satuan $\mathbf{d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih equirectangular sebagai format penyimpanan/impor aset panorama, lalu konversi satu kali ke cubemap GPU untuk sampling perangkat keras cepat dan bebas distorsi kutub maupun artefak garis batas *mipmap*.</p>
  <h4>Contoh &amp; latihan</h4><p>Langit siang cerah memiliki rasio radiansi matahari terhadap area teduh hingga ribuan banding satu; berkas PNG/JPG 8-bit memotong puncak matahari ke `1.0` sehingga bayangan kehilangan kontras. Latihan: hitung memori cubemap $512\times 512$ per muka dalam format `RGBA16F` (8 byte/piksel).</p>
  <h4>Batas Cakupan</h4><p>Detail kompresi GPU BC6H dan mipmapping manual dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama bagi konvolusi difus (Subbab 10.B) dan spekular (Subbab 10.C–10.E). Rujukan: Karis (2013); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peta lingkungan LDR 8-bit untuk IBL sehingga pantulan logam tampak pudar dan kusam.</p>
  </details>
  <details>
  <summary><h3>B. Konvolusi Peta Iradiansi Difus</h3></summary>
  <p><strong>Catatan:</strong> Meringkas seluruh integral difus hemisfer menjadi satu kali pembacaan tekstur di runtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peta cubemap iradiansi resolusi rendah dengan mengintegrasikan $L_i(\omega_i)\cos\theta_i$ atas hemisfer tiap arah normal $\mathbf{n}$.</p>
  <h4>Poin bahasan</h4><p>Peta iradiansi $E(\mathbf{n}) = \int_\Omega L_i(\omega_i)\cos\theta_i\,d\omega_i$; resolusi kecil ($16\times 16$ atau $32\times 32$ per muka).</p>
  <h4>Definisi &amp; notasi</h4><p>Sampling difus runtime: $\mathbf{L}_{d,\text{IBL}} = k_d \cdot \frac{\mathbf{c}_{\text{diff}}}{\pi} \cdot E(\mathbf{n})$ (atau tanpa $/\pi$ bila peta sudah menyimpan $E/\pi$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan konvolusi satu kali pada waktu pemuatan aset atau *offline*. Karena energi difus berubah sangat halus terhadap sudut normal, resolusi cubemap sangat rendah sudah cukup mulus dengan interpolasi trilinear perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika cubemap input seluruhnya putih bernilai $L_i = 1,0$, maka peta iradiansi harus menyimpan nilai $\pi \approx 3,14159$ (atau $1,0$ bila sudah dinormalisasi $/\pi$). Latihan: verifikasi konsistensi faktor $\pi$ agar tidak membagi dua kali.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan berbasis Harmonik Sferis sebagai alternatif penyimpanan lebih ringkas dibahas khusus di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen difus langsung (Bab 3 &amp; 8) untuk pencahayaan lingkungan tak langsung. Rujukan: Karis (2013); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membangun peta iradiansi beresolusi $1024\times 1024$ yang membuang VRAM dan waktu pra-komputasi tanpa peningkatan visual apa pun.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Split-Sum untuk IBL Spekular (Karis 2013)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan integral pantulan spekular Cook-Torrance menjadi dua faktor terpisah agar dapat dievaluasi dalam milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asumsi pemisahan integral lingkungan terfilter dari integral BRDF serta keterbatasannya pada sudut landai.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi Epic Games (Karis 2013): $\int_\Omega f_r L_i \cos\theta_i\,d\omega_i \approx \left(\frac{1}{N}\sum L_i(\mathbf{l}_k)\right) \left(\int_\Omega f_r \cos\theta_i\,d\omega_i\right)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua tekstur terpisah: *prefiltered environment map* (berdasarkan $\mathbf{r}$ dan roughness $r$) + *BRDF integration LUT* 2D (berdasarkan $\mathbf{n}\cdot\mathbf{v}$ dan $r$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan asumsi penyederhanaan $\mathbf{v} = \mathbf{n} = \mathbf{r}$ saat memfilter peta lingkungan (menghilangkan lobus memanjang *grazing*), lalu kalikan hasilnya dengan faktor skala $A$ dan bias $B$ dari LUT BRDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Di runtime, seluruh integral ribuan sinar spekular berubah menjadi cukup 1 lookup cubemap + 1 lookup tekstur 2D + 1 perkalian `F0 * A + B`. Latihan: sebutkan perbedaan visual utama akibat asumsi $\mathbf{v}=\mathbf{n}$ pada lantai sangat kasar dilihat sangat landai.</p>
  <h4>Batas Cakupan</h4><p>Untuk pantulan *grazing* ekstrem yang sangat akurat, metode LTC atau ray tracing (Buku 05) tetap unggul.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja gabungan bagi Subbab 10.D (prefiltered map) dan Subbab 10.E (BRDF LUT). Rujukan: Karis (2013); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira prefiltered environment map bisa dipakai ulang untuk bentuk BRDF non-GGX tanpa memfilter ulang sesuai NDF-nya.</p>
  </details>
  <details>
  <summary><h3>D. Prefiltered Specular Environment Map dan Rantai Mipmap</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan hasil konvolusi GGX pada berbagai tingkat kekasaran ke dalam tingkat mipmap cubemap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan *importance sampling* GGX dengan *filtered importance sampling* untuk menekan bintik *firefly* HDR saat pra-komputasi.</p>
  <h4>Poin bahasan</h4><p>Tingkat mip $m \in [0, M-1]$ dipetakan ke kekasaran $r = m/(M-1)$; vektor pantul $\mathbf{r} = \mathrm{reflect}(-\mathbf{v}, \mathbf{n})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Mip $0$ menyimpan pantulan tajam ($r = 0$); mip tertinggi menyimpan pantulan sangat buram ($r = 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan quasi-random (Hammersley/Sobol) untuk membangkitkan sampel $\mathbf{h}$, turunkan $\mathbf{l} = \mathrm{reflect}(-\mathbf{v}, \mathbf{h})$, lalu bobot warna dengan $\max(0, \mathbf{n}\cdot\mathbf{l})$. Manfaatkan mipmap sumber saat `pdf` kecil guna menghindari bintik terang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 5–6 tingkat mip (`roughness = 0; 0,2; 0,4; 0,6; 0,8; 1,0`), shader cukup memanggil `textureLod(prefilterMap, R, r * MAX_REFLECTION_LOD)`. Latihan: tentukan mip efektif saat $r = 0,35$ dan $M = 6$.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan cubemap *on-the-fly* untuk refleksi probe dinamis memperhatikan anggaran GPU per frame.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 10.C dan dipasangkan dengan LUT Subbab 10.E. Rujukan: Karis (2013); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi *blur Gaussian* gambar 2D standar alih-alih konvolusi sudut ruang GGX sehingga energi dan arah pantulan menyimpang.</p>
  </details>
  <details>
  <summary><h3>E. BRDF Integration Look-Up Table (LUT)</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan faktor skala dan bias integral Fresnel Schlick ke dalam tekstur 2D kecil yang berlaku universal bagi semua adegan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pasangan nilai $(A, B)$ sehingga integral spekular dapat ditulis sebagai $F_0 \cdot A + B$.</p>
  <h4>Poin bahasan</h4><p>Sumbu mendatar LUT: $\mathbf{n}\cdot\mathbf{v} \in [0,1]$; sumbu tegak LUT: roughness $r \in [0,1]$; format tekstur `RG16F`.</p>
  <h4>Definisi &amp; notasi</h4><p>$A = \int_\Omega \frac{G(\mathbf{l},\mathbf{v})(\mathbf{v}\cdot\mathbf{h})}{(\mathbf{n}\cdot\mathbf{h})(\mathbf{n}\cdot\mathbf{v})} (1 - (1-\mathbf{v}\cdot\mathbf{h})^5)\,d\omega_l$; $B = \int_\Omega \dots (1-\mathbf{v}\cdot\mathbf{h})^5\,d\omega_l$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekstur $256\times 256$ atau $512\times 512$ berformat `RG16F` bersifat independen dari adegan dan hanya perlu dibuat satu kali. Pastikan mode wrap disetel `CLAMP_TO_EDGE` agar tepi $\mathbf{n}\cdot\mathbf{v}=0$ tidak bocor ke $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $r=0$ (cermin ideal) di seluruh $\mathbf{n}\cdot\mathbf{v}$, nilai $A \approx 1$ dan $B \approx 0$ ketika dilihat tegak, lalu $A$ turun dan $B$ naik menuju $1$ pada sudut landai (efek Fresnel penuh). Latihan: hitung refleksi akhir bila $F_0=0,04, A=0,6, B=0,35$.</p>
  <h4>Batas Cakupan</h4><p>Dapat diperluas untuk menyimpan suku kompensasi *multi-scattering* Kulla-Conty pada kanal ke-3 (RGB).</p>
  <h4>Keterkaitan</h4><p>Menutup rumus split-sum Karis (2013) dan langsung dihubungkan dengan uji kompensasi energi di Bab 19. Rujukan: Karis (2013); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengatur filter wrap tekstur LUT menjadi `REPEAT` sehingga muncul garis batas terang aneh pada siluet bola logam.</p>
  </details>
  <details>
  <summary><h3>F. Koreksi Paralaks Cubemap Lokal dan Blending Probe</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi distorsi pantulan ketika cubemap lingkungan tak terhingga dipakai di dalam ruangan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan perpotongan sinar pantul terhadap kotak pembatas (*box-projected cubemap*) agar pantulan pintu/jendela tepat menempel di lantai.</p>
  <h4>Poin bahasan</h4><p>Pusat probe $\mathbf{p}_c$; kotak pembatas ruangan $(\mathbf{b}_{\min}, \mathbf{b}_{\max})$; titik permukaan $\mathbf{p}$; sinar pantul $\mathbf{r}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung jarak perpotongan sinar $t = \min_{x,y,z} \max\left(\frac{b_{\min,i}-p_i}{r_i}, \frac{b_{\max,i}-p_i}{r_i}\right)$; arah sampel baru $\mathbf{r}' = (\mathbf{p} + t\mathbf{r}) - \mathbf{p}_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan satu probe per ruangan atau zona arsitektur dengan kotak pengaruh (*box volume*) yang sesuai batas dinding, lalu gabungkan secara halus dengan bobot jarak di area transisi pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lorong panjang $4\times 3\times 10\text{ m}$, tanpa koreksi paralaks pantulan lampu gantung akan melayang tidak tepat di lantai saat kamera berjalan; dengan *box projection*, bayangan pantul mengunci tepat di bawah lampu. Latihan: cek kasus ketika sinar sejajar sumbu X ($r_x = 0$).</p>
  <h4>Batas Cakupan</h4><p>Untuk refleksi detail objek dinamis yang bergerak cepat, diperlukan SSR (Bab 16) atau Ray Tracing (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menyiapkan jembatan ke pencampuran grid probe Harmonik Sferis pada Bab 11. Rujukan: Karis (2013); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan satu cubemap global besar untuk seluruh gedung bertingkat sehingga pantulan langit luar bocor di dalam ruang bawah tanah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Harmonik Sferis (Spherical Harmonics) dan Probe Pencahayaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pengkodean frekuensi rendah untuk iradiansi difus menggunakan Harmonik Sferis (SH) agar pencahayaan lingkungan tak langsung dapat disimpan ringkas di grid probe 3D.</p>
  <details>
  <summary><h3>A. Fungsi Basis Harmonik Sferis (SH) Orde 0 hingga Orde 2</h3></summary>
  <p><strong>Catatan:</strong> Mengompresi fungsi pencahayaan di seluruh permukaan bola ($4\pi\text{ sr}$) menjadi hanya 9 koefisien warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan sifat ortonormalitas basis SH nyata $Y_l^m(\mathbf{d})$ untuk pita $l=0$ (konstan), $l=1$ (linier/arah), dan $l=2$ (kuadratik).</p>
  <h4>Poin bahasan</h4><p>Indeks pita $l \ge 0$ dan orde $m \in [-l, l]$; jumlah koefisien $(l_{\max}+1)^2$; $l=2$ membutuhkan $9$ koefisien RGB ($27$ float).</p>
  <h4>Definisi &amp; notasi</h4><p>Ortonormalitas: $\int_{S^2} Y_l^m(\omega) Y_{l'}^{m'}(\omega)\,d\omega = \delta_{ll'}\delta_{mm'}$; $Y_0^0 = \frac{1}{2\sqrt{\pi}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Basis SH bekerja layaknya transformasi Fourier di permukaan bola: pita rendah menangkap warna langit rata-rata dan arah utama terang-gelap ruangan, cocok sempurna untuk pantulan difus yang secara alami bekerja seperti filter *low-pass*.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvolusi kosinus Lambertian meredam $99\%$ energi pada pita $l > 2$ (Ramamoorthi &amp; Hanrahan 2001), sehingga 9 koefisien SH merekonstruksi iradiansi difus dengan galat rata-rata $< 1\%$. Latihan: hitung jumlah byte memori untuk 1 probe SH orde 2 dalam format `float32` vs `float16`.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk pantulan spekular tajam yang membutuhkan pita SH sangat tinggi (gunakan prefiltered cubemap Bab 10).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta iradiansi cubemap (Subbab 10.B) menuju efisiensi probe 3D. Rujukan: Ramamoorthi &amp; Hanrahan (2001); Sloan (2008).</p>
  <h4>Kesalahan umum</h4><p>Mencoba merekonstruksi bayangan keras atau pantulan cermin tajam menggunakan SH orde 2.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi dan Rekonstruksi Iradiansi Difus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien SH dari cubemap HDR lalu mengevaluasinya kembali per piksel di shader.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan integrasi proyeksi dan konvolusi faktor lobe kosinus $A_l$ (Ramamoorthi &amp; Hanrahan 2001).</p>
  <h4>Poin bahasan</h4><p>Koefisien cahaya $L_l^m = \int_{S^2} L_i(\omega) Y_l^m(\omega)\,d\omega$; faktor atenuasi konvolusi Lambertian: $A_0 = \pi$, $A_1 = \frac{2\pi}{3}$, $A_2 = \frac{\pi}{4}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\mathbf{n}) \approx \sum_{l=0}^{2} \sum_{m=-l}^{l} A_l L_l^m Y_l^m(\mathbf{n})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lipat konstanta $A_l$ dan faktor normalisasi basis SH ke dalam koefisien pra-komputasi saat *bake* agar shader runtime cukup mengevaluasi kombinasi linier singkat dari $(1, n_x, n_y, n_z, n_x n_y, n_y n_z, n_x n_z, n_z^2, n_x^2 - n_y^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan luar ruangan cerah (langit biru atas, tanah cokelat bawah), suku $L_0^0$ menyimpan kecerahan rata-rata sementara $L_1^0$ mengkodekan gradien vertikal langit-ke-tanah. Latihan: verifikasi hasil rekonstruksi untuk fungsi konstan $L_i(\omega)=1$ ($E = \pi$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi konvolusi berlaku pada permukaan konveks tak teroklusi; oklusi ruangan ditangani oleh grid probe atau AO.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi iradiansi objek dinamis pada game engine (Unity Light Probes, Unreal Volumetric Lightmap). Rujukan: Ramamoorthi &amp; Hanrahan (2001); Sloan (2008).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan bobot sudut ruang (*solid angle weight*) texel cubemap saat memproyeksikan ke SH sehingga arah sudut kubus terhitung berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Grid Probe Cahaya dan Volume Iradiansi</h3></summary>
  <p><strong>Catatan:</strong> Menyebarkan titik ukur SH ke seluruh ruang 3D agar karakter bergerak menerima perubahan cahaya halus saat melewati lorong ke ruang terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penempatan probe adaptif vs grid seragam beserta interpolasi trilinear 8 tetangga terdekat.</p>
  <h4>Poin bahasan</h4><p>Kisi voxel probe berjarak $\Delta x$; berat interpolasi trilinear $(w_x, w_y, w_z)$; tetrahedralisasi Delaunay untuk probe tak seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}(\mathbf{p}) = \sum_{k=1}^{8} w_k \mathbf{E}_k(\mathbf{n})$, dengan $\sum_{k=1}^8 w_k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan grid padat di dekat bukaan jendela, ambang pintu, dan sumber cahaya kuat, sementara ruang terbuka seragam cukup memakai jarak probe lebar untuk menghemat memori.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bangunan $40\times 20\times 10\text{ m}$ dengan jarak probe $2\text{ m}$ memerlukan $21\times 11\times 6 = 1.386$ probe SH orde 2 ($\approx 150\text{ KB}$ dalam `float32`). Latihan: hitung ukuran memori jika jarak probe diperapat menjadi $1\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup struktur octree adaptif penuh maupun penelusuran visibilitas sinar probe-ke-piksel (lihat DDGI Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan objek dinamis dengan *static lightmap* pada Bab 15. Rujukan: Ramamoorthi &amp; Hanrahan (2001); Sloan (2008).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan probe menembus ke dalam dinding tebal sehingga warna gelap bagian dalam dinding bocor ke luar.</p>
  </details>
  <details>
  <summary><h3>D. Artefak Ringing Gibbs dan Teknik Penekanannya</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi munculnya nilai iradiansi negatif pada sisi belakang permukaan akibat pemotongan deret SH di lingkungan berkontras ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan filter jendela *Lanczos/Hanning* (Sloan 2008) atau *deringing* terarah sebelum menyimpan koefisien.</p>
  <h4>Poin bahasan</h4><p>Fenomena Gibbs pada SH; nilai radiansi negatif ($E < 0$); fungsi evaluasi *Geomerics* / ZH-SH non-negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot filter jendela orde $l$: $w_l = \mathrm{sinc}(l / (l_{\max}+1))$ atau reduksi skala pita $l=1,2$ hingga minimum bola $\ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila sebuah matahari sangat terang berada di satu arah cubemap HDR, pita $l=2$ dapat menghasilkan lobus negatif di sisi berlawanan (tampak sebagai bercak hitam atau warna komplemen). Terapkan *clamping* `max(E, 0)` di shader sebagai pengaman akhir ditambah *deringing* saat pra-komputasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinar lampu sorot tunggal berintensitas $1000$ pada latar belakang hitam sering memicu nilai rekonstruksi $-50$ pada sisi belakang bola SH tanpa jendela *deringing*. Latihan: bandingkan hasil clamping di shader vs pengurangan bobot $l=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi *quadratic programming* penuh untuk memaksa non-negativitas ketat di seluruh bola.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kualitas produksi probe dari Subbab 11.B–11.C. Rujukan: Ramamoorthi &amp; Hanrahan (2001); Sloan (2008).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan iradiansi negatif masuk ke penjumlahan warna sehingga menghasilkan piksel `NaN` atau bintik hitam pada tahap *bloom*.</p>
  </details>
  <details>
  <summary><h3>E. Pencampuran Probe, Kebocoran Cahaya, dan Normal Bias</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah kebocoran cahaya (*light leaking*) ketika objek di balik dinding menginterpolasi probe dari sisi lain dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan bobot arah normal ($\mathbf{n}\cdot\hat{\mathbf{d}}_{\text{probe}}$), pergeseran *normal offset*, dan visibilitas Chebyshev sederhana.</p>
  <h4>Poin bahasan</h4><p>Vektor dari titik permukaan ke probe $\mathbf{d}_k = \mathbf{p}_k - \mathbf{p}$; bobot komposit $w_k = w_{\text{trilinear},k} \cdot \max(0,0001, \frac{1 + \mathbf{n}\cdot\hat{\mathbf{d}}_k}{2})^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran posisi sampel: $\mathbf{p}' = \mathbf{p} + \beta \mathbf{n}$ (mencegah pengambilan probe di dalam dinding).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila dinding pemisah lebih tipis dari jarak antar-probe, beri bobot rendah pada probe yang terletak di belakang bidang normal permukaan. Pada mesin modern, data jarak per-probe digunakan untuk memangkas bobot probe yang terhalang dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Karakter berdiri di ruang gelap tepat di belakang dinding luar yang terkena matahari terik: interpolasi trilinear polos akan membuatnya tampak terang keoranyean akibat probe luar; bobot normal + offset menekan kebocoran tersebut. Latihan: jelaskan keterbatasan normal bias di sudut cekung $90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Solusi dinamis penuh DDGI berbasis ray tracing dibahas pada tingkat konseptual di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan SH dan mengantar ke penentuan visibilitas bayangan langsung (Bab 12). Rujukan: Ramamoorthi &amp; Hanrahan (2001); Sloan (2008).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan solusi kebocoran dinding tipis dengan menaikkan jumlah sampel SH tanpa memperbaiki posisi atau bobot visibilitas probe.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dasar Bayangan (Shadowing) dan Shadow Mapping Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode penentuan visibilitas cahaya langsung melalui *shadow mapping* dua lintasan, transformasi ruang cahaya, penanganan bias *shadow acne*, serta penyesuaian frustum.</p>
  <details>
  <summary><h3>A. Bayangan Keras vs Lunak dan Peran Visibilitas Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan fungsi visibilitas biner $V(x, \mathbf{l}) \in \{0, 1\}$ atau lunak $[0,1]$ dalam persamaan pencahayaan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan wilayah *umbra* (terhalang penuh), *penumbra* (terhalang sebagian akibat sumber berdimensi), dan area terang penuh.</p>
  <h4>Poin bahasan</h4><p>Faktor visibilitas $V$; ukuran sudut sumber cahaya; perbedaan bayangan analitik (shadow volume) vs berbasis citra (shadow map).</p>
  <h4>Definisi &amp; notasi</h4><p>$L_o = L_{\text{ambien}} + \sum_j V_j\,f_r(\mathbf{l}_j, \mathbf{v})\,L_j\,\max(0, \mathbf{n}\cdot\mathbf{l}_j)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cahaya titik ideal hanya menghasilkan bayangan keras biner ($0$ atau $1$), sementara sumber nyata seperti jendela atau cakram matahari $0,53^\circ$ menghasilkan penumbra yang makin melebar seiring bertambahnya jarak penghalang ke penerima bayangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bayangan tiang lampu pada pagi hari terlihat tajam tepat di pangkal kaki tiang lalu mengabur lembut di ujung bayangan puluhan meter jauhnya. Latihan: jelaskan mengapa *shadow volume* jarang dipakai dibanding *shadow map* pada game modern bergeometri padat.</p>
  <h4>Batas Cakupan</h4><p>Detail filter penumbra PCSS dibahas pada Bab 13; penelusuran sinar bayangan penuh dibahas pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menyisipkan faktor visibilitas fisik ke dalam loop multi-lampu Bab 4 dan Cook-Torrance Bab 7. Rujukan: Akenine-Möller et al. (2018), Bab 7; Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Menghapus komponen ambien/IBL di area berbayang sehingga bayangan tampak hitam pekat tak realistis.</p>
  </details>
  <details>
  <summary><h3>B. Pass Generasi Shadow Map dan Matriks Ruang Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta kedalaman (*depth texture*) dari sudut pandang lampu pada lintasan pertama rendering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks transformasi *light view-projection* $\mathbf{M}_{\text{light}}$ baik ortografis (direksional) maupun perspektif (sorot).</p>
  <h4>Poin bahasan</h4><p>Tekstur kedalaman `D32F` atau `D24`; matriks pandangan lampu $\mathbf{V}_l$ dan proyeksi $\mathbf{P}_l$; proyeksi ruang klip cahaya $\mathbf{p}_l = \mathbf{P}_l \mathbf{V}_l \mathbf{p}_w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi NDC $[-1,1]$ ke koordinat UV tekstur $[0,1]$: $u = 0,5 x_{\text{ndc}} + 0,5$, $v = 0,5 y_{\text{ndc}} + 0,5$, $z_{\text{ref}} = 0,5 z_{\text{ndc}} + 0,5$ (OpenGL) atau $[0,1]$ langsung (DirectX/Vulkan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nonaktifkan penulisan warna (color write mask) pada lintasan shadow map agar GPU hanya menyimpan kedalaman tercepat dari penghalang cahaya (*depth-only pass*).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lampu sorot bersudut luar $60^\circ$, gunakan proyeksi perspektif `fov = 60°` dengan aspek `1.0` dan bidang `near/far` yang ketat agar presisi bit kedalaman terpakai maksimal. Latihan: tentukan perbedaan proyeksi ortografis untuk matahari vs perspektif untuk senter.</p>
  <h4>Batas Cakupan</h4><p>Konvensi sumbu NDC API grafis rinci (OpenGL vs Vulkan/DirectX) sudah dicakup pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi uji kedalaman Subbab 12.C dan seluruh teknik Bab 13. Rujukan: Akenine-Möller et al. (2018), Bab 7; Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Mengatur bidang `near` terlalu kecil (misal $0,001$) pada lampu sorot perspektif sehingga menguras habis presisi kedalaman jarak jauh.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Kedalaman dan Resolusi Texel</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apakah sebuah fragmen berada di depan penghalang terdekat (terang) atau di belakangnya (berbayang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ukuran dunia satu texel bayangan dengan ketajaman tepi bayangan bergerigi (*aliasing*).</p>
  <h4>Poin bahasan</h4><p>Kedalaman tersimpan $z_{\text{map}} = \mathrm{sample}(u, v)$; kedalaman fragmen $z_{\text{frag}}$; ukuran frustum ortografis $W_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Terang bila $z_{\text{frag}} - \text{bias} \le z_{\text{map}}$, berbayang bila sebaliknya (konvensi kedalaman standar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ukuran dunia satu texel: $\Delta s = W_f / N_{\text{res}}$. Menggandakan resolusi dari $1024$ ke $2048$ membagi dua ukuran gerigi, namun menaikkan pemakaian memori VRAM dan bandwidth $4\times$ lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Shadow map ortografis $2048\times 2048$ yang mencakup area lapangan $100\times 100\text{ m}$ memiliki ukuran texel $\approx 4,88\text{ cm}$. Objek kecil seperti gagang pintu akan tampak bergerigi kasar. Latihan: hitung resolusi minimum untuk memperoleh ketajaman $\le 1\text{ cm}$ pada area $20\times 20\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik *shadow texel snapping* untuk mengurangi kerlipan saat kamera bergerak disinggung pada Bab 13 (CSM).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 12.B dan menjadi alasan kuat hadirnya CSM di Subbab 13.D. Rujukan: Akenine-Möller et al. (2018), Bab 7; Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan koordinat UV melampaui $[0,1]$ tanpa border warna putih (`CLAMP_TO_BORDER = 1.0`) sehingga seluruh dunia di luar frustum lampu menjadi berbayang.</p>
  </details>
  <details>
  <summary><h3>D. Artefak Shadow Acne dan Peter-Panning serta Penyetelan Bias</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akar geometris pola belang moire (*shadow acne*) dan terlepasnya bayangan (*peter-panning*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kombinasi *constant depth bias*, *slope-scaled bias*, *normal offset bias*, dan *front-face culling*.</p>
  <h4>Poin bahasan</h4><p>Bias konstan $b_0$; bias kemiringan $b_s \propto \sqrt{1 - (\mathbf{n}\cdot\mathbf{l})^2}$ (atau `slopeScaleDepthBias`); offset normal $d_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$b = \max(b_s (1 - \mathbf{n}\cdot\mathbf{l}), b_0)$ atau pergeseran posisi dunia $\mathbf{p}' = \mathbf{p} + \Delta s \cdot c \cdot \mathbf{n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu texel shadow map datar memotong permukaan miring menjadi separuh di atas dan separuh di bawah bidang sebenarnya sehingga permukaan membayangi dirinya sendiri (*acne*). Menaikkan bias berlebih memang menghapus *acne*, namun melepaskan kaki objek dari bayangannya (*peter-panning*). *Normal offset bias* memberi solusi jauh lebih stabil pada permukaan miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk objek padat tertutup (*watertight*), merender sisi belakang (*front-face culling*) saat generasi shadow map mendorong *acne* ke sisi yang tak terlihat kamera—tetapi rentan bocor pada dinding tipis satu lapis. Latihan: jelaskan mengapa permukaan sejajar arah sinar matahari membutuhkan bias jauh lebih besar dibanding permukaan tegak lurus.</p>
  <h4>Batas Cakupan</h4><p>Penyetelan akhir bias tetap bergantung pada skala dunia dan presisi format kedalaman adegan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan perbandingan kedalaman Subbab 12.C sebelum masuk ke penyaringan halus Bab 13. Rujukan: Akenine-Möller et al. (2018), Bab 7; Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai bias konstan tunggal yang besar untuk menutupi semua sudut sehingga tiang dan meja tampak melayang di atas lantai.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Frustum (Frustum Fitting) dan Stabilisasi</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan pemanfaatan resolusi peta kedalaman hanya pada volume yang benar-benar terlihat oleh kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kotak pembatas selaras arah cahaya (*tight AABB*) dari delapan sudut frustum kamera dan *texel snapping*.</p>
  <h4>Poin bahasan</h4><p>Kedelapan sudut frustum kamera $\mathbf{c}_1 \dots \mathbf{c}_8$; transformasi ke ruang pandangan lampu; pembulatan pusat frustum ke kelipatan $\Delta s$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{p}_{\text{snap}} = \lfloor \mathbf{p}_{\text{center}} / \Delta s \rfloor \cdot \Delta s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa *texel snapping*, bayangan statis akan berkedip-kedip (*shimmering*) setiap kali kamera bergerak setengah piksel karena batas kotak texel bergeser terhadap geometri. Bulatkan batas kotak ortografis ke kelipatan ukuran texel dunia.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kamera dengan jarak pandang $100\text{ m}$ namun lantai aktif hanya selebar $20\text{ m}$, membatasi frustum lampu agar pas memeluk area terlihat menaikkan kepadatan bayangan efektif hingga $25\times$ lipat. Latihan: mengapa ukuran kotak pembatas yang berubah saat kamera berputar juga dapat memicu kerlipan tepi?</p>
  <h4>Batas Cakupan</h4><p>Solusi pembagian jarak menjadi beberapa kaskade diperinci pada Subbab 13.D (CSM).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka teknik penyaringan bayangan halus Bab 13. Rujukan: Akenine-Möller et al. (2018), Bab 7; Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Memasang frustum bayangan matahari tetap meliputi seluruh peta permainan $2\text{ km} \times 2\text{ km}$ meski pemain hanya melihat area $50\text{ m}$ di depannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bayangan Halus, PCF, dan Cascaded Shadow Maps (CSM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meningkatkan kualitas bayangan dasar Bab 12 menjadi bayangan tepi halus (PCF/PCSS), distribusi momen (VSM), jangkauan luas (CSM), dan lampu titik segala arah.</p>
  <details>
  <summary><h3>A. Percentage-Closer Filtering (PCF)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan tepi bayangan bergerigi kaku dengan merata-ratakan hasil perbandingan kedalaman beberapa texel tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas bahwa PCF memfilter **hasil uji biner** (0 atau 1), bukan memblur nilai kedalaman mentah sebelum dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Kernel tetangga $K\times K$ (mis. $3\times 3$ atau Poisson disk); ukuran langkah $\Delta u = 1/W_{\text{map}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{PCF}} = \frac{1}{N} \sum_{k=1}^{N} \mathbb{I}(z_{\text{frag}} - \text{bias} \le z_{\text{map}}(\mathbf{u} + \mathbf{o}_k))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perangkat keras *shadow sampler* (`sampler2DShadow`) yang sudah melakukan interpolasi bilinear $2\times 2$ hasil uji perbandingan dalam 1 instruksi, lalu kombinasikan $4\text{–}9$ titik pola Poisson terputar (*interleaved gradient noise*) untuk tepi halus tanpa pola grid.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kernel $3\times 3$ ($N=9$), piksel di tepat tepi bayangan dengan $5$ texel terang dan $4$ texel gelap menghasilkan nilai visibilitas $5/9 \approx 0,556$. Latihan: jelaskan mengapa melakukan *blur* nilai kedalaman terlebih dahulu sebelum perbandingan menghasilkan bayangan yang salah.</p>
  <h4>Batas Cakupan</h4><p>PCF polos menghasilkan lebar penumbra konstan tanpa mempedulikan jarak penghalang dari penerima bayangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi bayangan berpenumbra dinamis PCSS pada Subbab 13.B. Rujukan: Fernando (2005); Donnelly &amp; Lauritzen (2006); Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata angka kedalaman 9 tetangga lalu membandingkannya sekali dengan $z_{\text{frag}}$, yang menyebabkan tepi bayangan patah di sambungan objek.</p>
  </details>
  <details>
  <summary><h3>B. Percentage-Closer Soft Shadows (PCSS)</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan penumbra alami yang tajam di dekat kontak objek dan melebar kabur jauh dari penghalang (Fernando 2005).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tiga tahap berurutan: *blocker search*, estimasi lebar penumbra, dan PCF beradius variabel.</p>
  <h4>Poin bahasan</h4><p>Ukuran efektif sumber cahaya $w_{\text{light}}$; jarak rata-rata penghalang $d_{\text{blocker}}$; jarak penerima $d_{\text{receiver}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$w_{\text{penumbra}} = \frac{(d_{\text{receiver}} - d_{\text{blocker}}) \cdot w_{\text{light}}}{d_{\text{blocker}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap 1: sampel area kecil untuk mencari kedalaman rata-rata texel yang lebih dekat dari $z_{\text{frag}}$ (bila tidak ada *blocker*, langsung kembalikan terang $1,0$). Tahap 2: hitung $w_{\text{penumbra}}$. Tahap 3: jalankan PCF dengan radius sebanding $w_{\text{penumbra}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah pohon setinggi $10\text{ m}$ ($d_{\text{receiver}}-d_{\text{blocker}}=10\text{ m}$ dari pangkal) terkena matahari berdiameter efektif $w_{\text{light}}$, ujung bayangan jauh lebih lebar dibanding bayangan tepat di akar ($d_{\text{receiver}}\approx d_{\text{blocker}}\Rightarrow w_{\text{penumbra}}\approx 0$). Latihan: cek kasus ketika tidak ditemukan satupun *blocker*.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan banyak pembacaan tekstur per piksel sehingga lebih mahal dari PCF sederhana dan biasanya dikombinasikan dengan *denoiser* temporal.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 13.A ke kualitas mendekati cahaya area ray-traced. Rujukan: Fernando (2005); Donnelly &amp; Lauritzen (2006); Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan *blocker search* terlalu sempit pada bayangan sangat jauh sehingga gagal menemukan penghalang dan memotong tepi penumbra.</p>
  </details>
  <details>
  <summary><h3>C. Variance Shadow Maps (VSM) dan Masalah Light Bleeding</h3></summary>
  <p><strong>Catatan:</strong> Memungkinkan pra-filtering *Gaussian blur* dan mipmapping langsung pada peta bayangan melalui statistik distribusi kedalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pertidaksamaan Chebyshev dari momen pertama ($\mu = E[z]$) dan momen kedua ($E[z^2]$).</p>
  <h4>Poin bahasan</h4><p>Tekstur dua kanal `RG32F` menyimpan $(z, z^2)$; variansi $\sigma^2 = \max(E[z^2] - \mu^2, \sigma_{\min}^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(z \ge t) \le p_{\max}(t) = \frac{\sigma^2}{\sigma^2 + (t - \mu)^2}$ untuk $t > \mu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berbeda dari shadow map standar, VSM bersifat dapat difilter secara linier (mipmapping, anisotropic, blur terpisah horizontal-vertikal) sehingga tepi lunak sangat cepat diperoleh. Namun, pada situasi beberapa penghalang bertumpuk di kedalaman berbeda, variansi besar memicu kebocoran cahaya terang (*light bleeding*).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengaplikasikan fungsi `smoothstep(bleed_threshold, 1.0, p_max)` memotong ekor terang palsu yang bocor di bawah kursi atau mobil, meski terlalu besar dapat menggelapkan tepi penumbra asli. Latihan: sebutkan syarat agar VSM memakai format `RG32F` dibanding `RG16F`.</p>
  <h4>Batas Cakupan</h4><p>Varian ESM (Exponential Shadow Maps) dan MSM (Moment Shadow Maps) hanya dicatat sebagai alternatif pereduksi *light bleeding*.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif statistik bagi PCF/PCSS pada Subbab 13.A–13.B. Rujukan: Fernando (2005); Donnelly &amp; Lauritzen (2006); Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan format presisi rendah (`RG16F`) pada frustum jarak jauh sehingga nilai $z^2 - \mu^2$ mengalami *cancellation error* dan menghasilkan bayangan negatif/bercak.</p>
  </details>
  <details>
  <summary><h3>D. Cascaded Shadow Maps (CSM) untuk Adegan Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ketimpangan resolusi antara objek dekat kamera (memerlukan detail milimeter) dan pegunungan jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi frustum kamera menjadi 3–4 kaskade berurutan menggunakan skema pembelahan logaritmik-linier praktis (Engel 2007 / GPU Gems 3).</p>
  <h4>Poin bahasan</h4><p>Jarak `near` $n$, `far` $f$, jumlah kaskade $C$, indeks $i$, faktor campuran $\lambda \in [0, 1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_i = \lambda \left(n \left(\frac{f}{n}\right)^{i/C}\right) + (1 - \lambda)\left(n + (f - n)\frac{i}{C}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $\lambda \approx 0,5\text{–}0,75$ agar kaskade pertama sangat rapat di dekat kamera (resolusi tinggi per sentimeter) sementara kaskade akhir mencakup jarak jauh. Sediakan zona tumpang tindih (*cascade blend band*) agar garis transisi tidak tampak mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk `near = 0,1 m`, `far = 100 m`, $C = 4$, dan $\lambda = 0,5$: pembagian pertama ($i=1$) menghasilkan $d_1 = 0,5(0,1\cdot 1000^{0,25}) + 0,5(25,075) \approx 12,82\text{ m}$ (atau $\approx 3,01\text{ m}$ pada $\lambda=0,9$). Latihan: bandingkan kepadatan texel kaskade 0 vs kaskade 3 dengan peta $2048\times 2048$ tiap kaskade.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan *caching* kaskade statis untuk memangkas biaya draw call CPU tidak dirinci kode implementasinya.</p>
  <h4>Keterkaitan</h4><p>Menerapkan *frustum fitting* Subbab 12.E secara berjenjang untuk adegan luar ruangan berskala kilometer. Rujukan: Fernando (2005); Donnelly &amp; Lauritzen (2006); Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Memilih pembelahan linier murni ($\lambda = 0$) sehingga kaskade terdekat tetap meliputi $25\text{ m}$ dan tampak bergerigi tepat di depan wajah karakter.</p>
  </details>
  <details>
  <summary><h3>E. Bayangan Omnidireksional untuk Lampu Titik (Cubemap Shadow)</h3></summary>
  <p><strong>Catatan:</strong> Menangani sumber cahaya yang memancarkan sinar ke seluruh arah $4\pi\text{ sr}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun 6 sisi cubemap kedalaman linier dengan FOV $90^\circ$ per muka atau menggunakan alternatif *dual-paraboloid*.</p>
  <h4>Poin bahasan</h4><p>Enam arah ortogonal $(\pm X, \pm Y, \pm Z)$; jarak Euclidean linier $\|\mathbf{p} - \mathbf{p}_l\| / r_{\text{max}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan jarak fragmen ter-normalisasi terhadap nilai kedalaman yang tersimpan pada arah vektor $\mathbf{p} - \mathbf{p}_l$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan jarak linier ternormalisasi `[0, 1]` ke cubemap agar pemeriksaan di shader fragmen bebas transformasi matriks per muka dan mudah diterapkan PCF 3D. Untuk efisiensi, pangkas (*frustum cull*) objek per muka berdasarkan `r_max` lampu.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lampu titik di tengah ruangan memakan 6 lintasan gambar objek; pada resolusi $512\times 512$ per muka dalam `D16`, total memorinya $6 \times 512^2 \times 2\text{ B} \approx 3\text{ MB}$. Latihan: hitung total memori bila menggunakan 8 lampu titik berbayangan sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan *shadow atlas* dinamis dan *virtual shadow maps* (VSM UE5) dirujuk sebagai pengembangan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan bayangan langsung (Bab 12–13) sebelum memasuki iluminasi global (Bab 14). Rujukan: Fernando (2005); Donnelly &amp; Lauritzen (2006); Engel (2007).</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan terlalu banyak lampu titik berbayangan aktif tanpa jarak potong maupun *atlas budgeting*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Persamaan Rendering Kajiya dan Konsep Iluminasi Global</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan formulasi integral Kajiya (1986) yang menjadi dasar matematis seluruh metode iluminasi global (GI), baik offline maupun real-time.</p>
  <details>
  <summary><h3>A. Persamaan Rendering Kajiya (1986)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh peristiwa emisi dan pantulan permukaan dalam satu persamaan integral rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan makna fisik setiap suku: radiansi keluar, emisi mandiri, fungsi BRDF, radiansi masuk melalui operator *ray cast*, dan faktor kosinus.</p>
  <h4>Poin bahasan</h4><p>Titik permukaan $x$; radiansi emisi $L_e$; operator perpindahan sinar $r(x, \omega_i)$ (titik terdekat terlihat dari $x$ ke arah $\omega_i$).</p>
  <h4>Definisi &amp; notasi</h4><p>$L_o(x, \omega_o) = L_e(x, \omega_o) + \int_\Omega f_r(x, \omega_i, \omega_o)\,L_o(r(x, \omega_i), -\omega_i)\,(\mathbf{n}\cdot\omega_i)\,d\omega_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan sifat rekursifnya: radiansi yang tiba di $x$ berasal dari radiansi yang keluar dari permukaan lain $x' = r(x, \omega_i)$, yang juga memenuhi persamaan yang sama. Inilah yang menghasilkan pantulan warna tak langsung (*color bleeding*).</p>
  <h4>Contoh &amp; latihan</h4><p>Bola putih diletakkan di sebelah dinding merah terang: cahaya matahari memantul dari dinding merah ($x'$) menuju sisi bayangan bola putih ($x$), sehingga sisi gelap bola memancarkan rona merah muda lembut. Latihan: tuliskan persamaan bentuk tiga titik (*area formulation*) memakai faktor visibilitas $V(x, x')$ dan faktor geometri $G(x, x')$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan permukaan ini mengabaikan media partisipatif (asap/kabut) yang memerlukan *Radiative Transfer Equation*.</p>
  <h4>Keterkaitan</h4><p>Menjadi payung konseptual bagi Radiosity (Bab 15), GI layar-ruang (Bab 16), GI real-time (Bab 17), serta path tracing penuh di Buku 05. Rujukan: Kajiya (1986); Pharr, Jakob, &amp; Humphreys (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan rendering langsung memiliki solusi analitik tertutup untuk adegan 3D umum.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi Pencahayaan Langsung vs Tak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan suku pertama (1 pantulan dari sumber cahaya) dari seluruh pantulan lanjutan untuk dikerjakan oleh algoritma berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pemisahan linier integral untuk memadukan *shadow map* akurat bagi cahaya langsung dengan aproksimasi murah bagi cahaya tak langsung.</p>
  <h4>Poin bahasan</h4><p>Radiansi langsung $L_{\text{direct}}$ (emisi dari lampu); radiansi tak langsung $L_{\text{indirect}}$ (1+ pantulan permukaan).</p>
  <h4>Definisi &amp; notasi</h4><p>$L_o = L_e + L_{\text{direct}} + L_{\text{indirect}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pipeline real-time, $L_{\text{direct}}$ dievaluasi setiap frame memakai lampu analitik + shadow map (Bab 2–13), sedangkan $L_{\text{indirect}}$ dipenuhi gabungan *lightmap* (Bab 15), AO/SSAO (Bab 16), atau grid probe/SDF (Bab 17).</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruangan tertutup dengan satu jendela kecil menghadap matahari, $> 60\%$ kecerahan lantai yang jauh dari jendela berasal dari pantulan difus langit-dinding ($L_{\text{indirect}}$). Latihan: gambarkan kontribusi tiap suku pada bola putih di ruang berlampu.</p>
  <h4>Batas Cakupan</h4><p>Menjaga agar kontribusi langsung tidak dihitung ganda di dalam *lightmap* maupun probe saat memakai mode *mixed lighting*.</p>
  <h4>Keterkaitan</h4><p>Menentukan pembagian arsitektur utama antara Bab 12–13 dan Bab 15–17. Rujukan: Kajiya (1986); Pharr, Jakob, &amp; Humphreys (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan *baked indirect* dan lampu ambien konstan bersamaan sehingga ruangan kehilangan kedalaman bayangan.</p>
  </details>
  <details>
  <summary><h3>C. Notasi Ekspresi Lintasan Cahaya (Heckbert 1990)</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jalur pantulan cahaya antara sumber lampu (`L`) dan kamera (`E`) melalui simbol difus (`D`) dan spekular (`S`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menuliskan fenomena optik penting seperti bayangan difus, pantulan cermin, dan kaustik.</p>
  <h4>Poin bahasan</h4><p>Alfabet ekspresi reguler: `L` (cahaya), `E` (mata/kamera), `D` (pantulan difus), `S` (pantulan/bias spekular); operator `*` (0+), `+` (1+).</p>
  <h4>Definisi &amp; notasi</h4><p>Pencahayaan lokal: `L(D|S)E`; difus tak langsung (*color bleeding*): `LD+E`; kaustik air/kaca: `LS+DE`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan notasi ini saat mengevaluasi kemampuan mesin render: rasterisasi + shadow map menangani `L(D|S)E`; Radiosity menangani `LD*E`; sedangkan *caustics* `LS+DE` hampir selalu membutuhkan *photon mapping* atau bidirectional path tracing.</p>
  <h4>Contoh &amp; latihan</h4><p>Cahaya matahari menembus gelas air lalu membentuk garis terang melengkung di atas meja kayu bukan memiliki lintasan `LSSE`, melainkan menembus kaca (`S`), mengenai meja difus (`D`), lalu masuk ke mata (`E`): `LS+DE`. Latihan: tuliskan lintasan pantulan gedung pada kaca jendela di layar kamera.</p>
  <h4>Batas Cakupan</h4><p>Notasi asli diperluas dalam literatur path tracing untuk memisahkan transmisi dan media volumetrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat komunikasi ringkas untuk membandingkan batas kemampuan Bab 15 (Radiosity), Bab 17 (GI real-time), dan Buku 05. Rujukan: Kajiya (1986); Pharr, Jakob, &amp; Humphreys (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira algoritma radiosity mampu merender kaustik fokus kaca pembesar.</p>
  </details>
  <details>
  <summary><h3>D. Deret Neumann dan Peluruhan Energi Pantulan Berulang</h3></summary>
  <p><strong>Catatan:</strong> Memahami persamaan rendering secara operator fungsional $L = L_e + \mathcal{T}L$ sebagai deret pantulan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa seri tak terhingga $L = L_e + \mathcal{T}L_e + \mathcal{T}^2 L_e + \dots$ konvergen selama albedo fisik $< 1$.</p>
  <h4>Poin bahasan</h4><p>Operator transportasi linier $\mathcal{T}$; jumlah pantulan (*bounce*) $k$; norma energi albedo maksimum $\rho_{\max} < 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L = (I - \mathcal{T})^{-1} L_e = \sum_{k=0}^{\infty} \mathcal{T}^k L_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi rata-rata berkurang setidaknya faktor $\rho_{\max}$ pada setiap pantulan tambahan. Bila seluruh ruangan rata-rata memiliki albedo $0,5$, pantulan ke-4 hanya menyisakan $\approx 6,25\%$ energi awal, sehingga memotong pada 3–5 *bounces* sering kali sudah mencukupi secara visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada adegan salju atau ruangan serba putih ($\rho \approx 0,85$), pantulan ke-4 masih membawa $0,85^4 \approx 52\%$ energi sehingga membutuhkan lebih banyak pantulan agar bayangan tidak tampak terlalu gelap. Latihan: hitung sisa energi pada pantulan ke-3 untuk $\rho = 0,4$ vs $\rho = 0,8$.</p>
  <h4>Batas Cakupan</h4><p>Bukti ketat norma operator di ruang fungsi Hilbert tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Mendasari metode *progressive refinement* Radiosity (Bab 15) dan penetapan *max bounces* pada mesin *baking*. Rujukan: Kajiya (1986); Pharr, Jakob, &amp; Humphreys (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasang jumlah *bounce* = 1 pada interior terang lalu bingung mengapa sudut plafon tampak jauh lebih gelap daripada foto referensi.</p>
  </details>
  <details>
  <summary><h3>E. Bias vs Variansi dalam Aproksimasi Iluminasi Global</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kerangka evaluasi galat sebelum memilih antara metode GI berbasis kisi/cache (bias) versus Monte Carlo (variansi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *bias* (galat sistematis seperti *light leaking* atau kaburnya bayangan) dari *variansi* (derau berbintik acak / *noise*).</p>
  <h4>Poin bahasan</h4><p>Estimator $\hat{I}$; nilai eksak $I$; bias $B = \mathbb{E}[\hat{I}] - I$; variansi $\mathrm{Var}(\hat{I})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Mean Squared Error: $\mathrm{MSE} = \mathrm{Bias}^2 + \mathrm{Variansi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode *biased* seperti Radiosity, Irradiance Cache, dan VCT memberikan gambar mulus bebas bintik sejak frame pertama namun dapat menyamarkan detail kontak atau membocorkan cahaya. Metode *unbiased* (path tracing Buku 05) konvergen ke kebenaran namun memunculkan derau jika sampel rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Lightmap beresolusi rendah menampilkan gradasi halus tanpa noise tetapi meluberkan bayangan tiang tipis (*bias*). Path tracer 2 sampel per piksel memiliki rata-rata benar tetapi penuh bintik terang-gelap (*variansi*). Latihan: posisikan SSAO, Radiosity, dan path tracing pada sumbu bias-variansi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci estimator Monte Carlo, importance sampling, dan denoiser ditempatkan di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur perbandingan metode GI pada Bab 15, 16, dan 17. Rujukan: Kajiya (1986); Pharr, Jakob, &amp; Humphreys (2023), Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menilai sebuah gambar halus bebas noise secara otomatis lebih akurat secara fisis dibanding gambar sedikit berderau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Radiosity dan Iluminasi Global Difus Statis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik klasik Radiosity (Goral et al., 1984) untuk pencahayaan difus penuh `LD*E` serta implementasi modernnya dalam bentuk *lightmap baking*.</p>
  <details>
  <summary><h3>A. Diskretisasi Permukaan menjadi Patch Difus</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan integral Kajiya menjadi sistem persamaan aljabar linier berukuran $N\times N$ untuk adegan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asumsi dasar bahwa setiap patch memancarkan radiansi seragam ke seluruh arah (ideal Lambertian).</p>
  <h4>Poin bahasan</h4><p>Jumlah patch $N$; radiositas patch $B_i$ [W/m$^2$]; emisi $E_i$; reflektansi difus $\rho_i$; luas $A_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>$B_i = E_i + \rho_i \sum_{j=1}^{N} F_{ij} B_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Asumsi independensi arah pandang membuat hasil Radiosity hanya perlu dihitung sekali (*view-independent*) untuk arsitektur diam, sehingga kamera dapat bergerak bebas di dalam adegan tanpa menghitung ulang pencahayaan difus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruangan sederhana berupa *Cornell Box* yang terbagi menjadi $100$ patch menghasilkan sistem linier $100\times 100$ yang dapat diselesaikan dalam milidetik. Latihan: sebutkan mengapa permukaan cermin tidak dapat masuk langsung ke sistem Radiosity klasik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan pantulan spekular mengilap; gunakan *reflection probe* (Bab 10) untuk elemen tersebut.</p>
  <h4>Keterkaitan</h4><p>Meneruskan persamaan Kajiya (Subbab 14.A) ke formulasi aljabar praktis. Rujukan: Goral et al. (1984); Cohen &amp; Greenberg (1985).</p>
  <h4>Kesalahan umum</h4><p>Membagi dinding luas dan bingkai jendela kecil dengan jumlah patch sama sehingga gradasi bayangan jendela pecah kasar.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Bentuk (Form Factor) dan Sifat Resiprositas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur fraksi energi yang meninggalkan patch $i$ dan langsung mendarat pada patch $j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan integral ganda *form factor* serta relasi simetri resiprositas $A_i F_{ij} = A_j F_{ji}$.</p>
  <h4>Poin bahasan</h4><p>Vektor penghubung $\mathbf{r}_{ij}$ berjarak $r$; sudut normal $\theta_i, \theta_j$; visibilitas $V(x,y) \in \{0,1\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{ij} = \frac{1}{A_i} \int_{A_i} \int_{A_j} \frac{\cos\theta_i \cos\theta_j}{\pi r^2} V(x, y)\,dA_j\,dA_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ruangan tertutup sempurna, jumlah seluruh *form factor* keluar dari sebuah patch sama dengan $1,0$ ($\sum_j F_{ij} = 1$). Properti resiprositas memungkinkan pemangkasan separuh waktu komputasi matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kubus tertutup berukuran identik terdiri dari 6 muka persegi memiliki $F_{ii} = 0$ (permukaan datar tidak melihat dirinya sendiri) dan oleh simetri, $F_{ij} = 1/5 = 0,20$ ke masing-masing 5 muka lainnya. Latihan: hitung $F_{ji}$ bila luas $A_i = 4\text{ m}^2$, $A_j = 1\text{ m}^2$, dan $F_{ij} = 0,1$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi analitik *form factor* hanya mungkin untuk geometri sederhana tanpa penghalang di antaranya.</p>
  <h4>Keterkaitan</h4><p>Menjadi beban komputasi utama yang diselesaikan secara cepat oleh *hemicube* pada Subbab 15.C. Rujukan: Goral et al. (1984); Cohen &amp; Greenberg (1985).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor visibilitas $V(x,y)$ sehingga dua ruangan yang terpisah dinding tetap saling memantulkan cahaya.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Hemicube (Cohen &amp; Greenberg 1985)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perangkat keras rasterisasi untuk menghitung jutaan *form factor* beserta halangannya secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memproyeksikan seluruh patch lain ke lima sisi setengah kubus (atas, kiri, kanan, depan, belakang) di atas pusat patch $i$.</p>
  <h4>Poin bahasan</h4><p>Matriks piksel *hemicube*; bobot *delta form factor* $\Delta F_q$ berdasarkan lokasi piksel pada muka atas atau samping.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{ij} \approx \sum_{q \in \text{ID}_j} \Delta F_q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Render adegan dari posisi patch $i$ dengan menuliskan ID patch $j$ sebagai warna datar ke *z-buffer*. Setiap piksel yang menang uji kedalaman otomatis memiliki visibilitas $V = 1$, lalu jumlahkan bobot $\Delta F_q$ per ID untuk memperoleh baris ke-$i$ matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Hemicube beresolusi rendah $128\times 128$ pada sisi atas jauh lebih cepat dibanding evaluasi analitik tersarang, walau terkadang memicu aliasing kecil untuk patch sumber cahaya yang amat sempit. Latihan: jelaskan mengapa *bottom half* bola tidak perlu digambar untuk permukaan datar tak transparan.</p>
  <h4>Batas Cakupan</h4><p>Metode modern banyak mengganti hemicube dengan *ray casting* GPU cepat (OptiX/DXR) atau path-traced baking.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasterisasi z-buffer (Buku 02) dengan pemecahan Radiosity klasik. Rujukan: Goral et al. (1984); Cohen &amp; Greenberg (1985).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan antialiasing aktif saat merender ID *hemicube* sehingga warna ID tercampur menjadi nomor patch palsu.</p>
  </details>
  <details>
  <summary><h3>D. Progressive Refinement (Shooting) vs Matrix Gathering</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan pencahayaan adegan secara bertahap dimulai dari sumber cahaya paling terang tanpa menyimpan seluruh matriks $N\times N$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pendekatan *gathering* (Gauss-Seidel penuh) dan *shooting* (memancarkan energi residu terbesar terlebih dahulu).</p>
  <h4>Poin bahasan</h4><p>Energi belum terpancar (unshot radiosity) $\Delta B_i$; total energi $A_i \Delta B_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih patch $k$ dengan $A_k \Delta B_k$ terbesar, tembakkan energinya ke semua patch $j$: $\Delta B_j \mathrel{+}= \rho_j F_{jk} \Delta B_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode *shooting* menghemat memori drastis dari $O(N^2)$ menjadi $O(N)$ karena hanya 1 kolom *form factor* yang dihitung sementara tiap iterasi. Ditambah kompensasi *ambient term* sementara, adegan langsung terlihat terang dalam beberapa detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu langit-langit berkekuatan tinggi langsung menerangi seluruh ruangan pada tembakan pertama, lalu lantai merah memantulkan rona lembut pada tembakan berikutnya. Latihan: jelaskan mengapa pengurutan berdasarkan daya total $A_k \Delta B_k$ lebih baik daripada $\Delta B_k$ saja.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi sangat cepat di awal lalu melambat asimtotik pada pantulan energi rendah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 15.B–15.C menuju arsitektur *lightmap baking* praktis pada Subbab 15.E. Rujukan: Goral et al. (1984); Cohen &amp; Greenberg (1985).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan matriks $F_{ij}$ padat penuh untuk $N = 100.000$ patch yang langsung menghabiskan $40\text{ GB}$ RAM.</p>
  </details>
  <details>
  <summary><h3>E. Lightmap Baking dan Kepadatan Texel (Texel Density)</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan hasil iradiansi difus statis ke dalam tekstur 2D unik (*lightmap*) agar di runtime cukup 1 pembacaan tekstur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran resolusi lightmap berdasarkan kepadatan texel per meter serta kebutuhan *UV gutter/padding*.</p>
  <h4>Poin bahasan</h4><p>Saluran UV kedua (`UV2` non-overlapping); kepadatan texel (mis. `16 texels/m`); padding tepi pulau UV ($\ge 2\text{–}4$ piksel).</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi peta $\approx \sqrt{\text{total luas permukaan}} \times \text{texel/m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur kepadatan texel seragam di seluruh permukaan arsitektur yang terlihat sejajar: objek latar belakang jauh cukup $2\text{–}4\text{ texel/m}$, sedangkan dinding ruang utama memakai $16\text{–}32\text{ texel/m}$. Beri margin aman (*dilation*) agar *bilinear filtering* tidak menarik warna hitam dari luar pulau UV.</p>
  <h4>Contoh &amp; latihan</h4><p>Lantai aula $10\times 10\text{ m}$ ($100\text{ m}^2$) pada kerapatan $16\text{ texel/m}$ membutuhkan $160\times 160 = 25.600$ texel; dalam atlas $1024\times 1024$ (`RGBA16F`), ini hanya memakai $\approx 2,4\%$ ruang atlas. Latihan: estimasi resolusi untuk rumah $300\text{ m}^2$ pada kerapatan $20\text{ texel/m}$.</p>
  <h4>Batas Cakupan</h4><p>Aturan pembentangan UV dan *packing* atlas rinci berada pada cakupan Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori Radiosity dengan praktik industri di Unity, Unreal, dan Godot. Rujukan: Goral et al. (1984); Cohen &amp; Greenberg (1985).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koordinat UV tekstur ubin (*tiling UV1*) untuk lightmap sehingga seluruh dinding bertumpuk dan berbagi bayangan yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan GI Statis dan Penggabungan Objek Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kompromi waktu *bake*, ketidakmampuan merespons pintu bergerak, serta strategi menyatukan karakter dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara *baked indirect*, *mixed/subtractive lighting*, dan pengumpanan cahaya dari light probe SH (Bab 11).</p>
  <h4>Poin bahasan</h4><p>Status objek: statis (menerima lightmap) vs dinamis (mengambil sampel grid SH / *reflection probe*).</p>
  <h4>Definisi &amp; notasi</h4><p>Penyelarasan warna: pastikan kurva eksposur dan sumber langit *bake* identik dengan shader dinamis runtime.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci geometri berat dan pencahayaan lingkungan pada lightmap statis, lalu simpan lampu utama matahari sebagai dinamis (memakai CSM) agar karakter bergerak tetap melemparkan bayangan tajam ke lantai ber-lightmap.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sebuah pintu kayu besar dibuka di dalam rumah ber-lightmap, lantai di balik pintu tetap menyimpan bayangan hitam bekas pintu tertutup kecuali pintu tersebut dikecualikan dari *static casters*. Latihan: susun daftar properti mana yang sebaiknya statis vs dinamis pada adegan ruang kelas.</p>
  <h4>Batas Cakupan</h4><p>Mengakhiri pembahasan GI statis sebelum memasuki teknik *real-time* layar-ruang pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan kembali Bab 11 (SH probes) dan Bab 13 (CSM) dalam satu adegan terpadu. Rujukan: Goral et al. (1984); Cohen &amp; Greenberg (1985).</p>
  <h4>Kesalahan umum</h4><p>Memanggang bayangan matahari langsung dari objek kecil sementara bayangan karakter utama bersifat dinamis dengan warna berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ambient Occlusion dan Indirect Lighting Layar-Ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode penyempurnaan kontras kontak dan pantulan lokal secara real-time menggunakan buffer kedalaman serta normal layar-ruang (SSAO, HBAO/GTAO, dan SSR).</p>
  <details>
  <summary><h3>A. Integral Oklusi Ambien (Ambient Occlusion / AO)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa terhalang sebuah titik permukaan dari cahaya langit hemisfer oleh geometri sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan integral visibilitas terboboti kosinus dan memahami mengapa AO bukan substitusi sempurna untuk iluminasi global.</p>
  <h4>Poin bahasan</h4><p>Fungsi biner oklusi $V(x, \omega) \in \{0,1\}$; jarak maksimum oklusi $r_{\text{max}}$; nilai AO $\in [0, 1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A(x) = \frac{1}{\pi} \int_\Omega V(x, \omega)\,\max(0, \mathbf{n}\cdot\omega)\,d\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>AO mengalikan komponen pencahayaan difus tak langsung ($\mathbf{L}_{d,\text{IBL}} \cdot A(x)$) untuk menggelapkan sudut dinding, celah lantai, dan lipatan pakaian. Jangan pernah mengalikan AO ke komponen cahaya langsung matahari yang sudah punya shadow map.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sudut pertemuan dua dinding tegak lurus ($90^\circ$) yang menjulang panjang, sekitar setengah hemisfer langit tertutup sehingga nilai AO mendekati $0,5$. Latihan: hitung nilai AO teoretis di dasar sumur yang sangat dalam.</p>
  <h4>Batas Cakupan</h4><p>Ray-traced AO penuh berada pada cakupan Buku 05; bab ini menekankan pendekatan layar-ruang cepat.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kurangnya bayangan kontak halus pada probe SH (Bab 11) dan lightmap rendah. Rujukan: Jimenez et al. (2016); Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan nilai AO pada pantulan spekular logam halus atau pada sorotan langsung matahari.</p>
  </details>
  <details>
  <summary><h3>B. Screen-Space Ambient Occlusion (SSAO)</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi oklusi dari satu frame *depth buffer* (dan *normal buffer*) tanpa menelusuri geometri dunia penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kernel sampel hemisfer berorientasi normal yang diputar acak per piksel lalu dihaluskan dengan *bilateral blur*.</p>
  <h4>Poin bahasan</h4><p>Kernel sampel $K$ titik acak di dalam hemisfer radius $r$; matriks TBN dari tekstur noise $4\times 4$; *range check* jarak.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik dianggap teroklusi bila kedalaman sampel `z_buffer > z_sample + bias` dan selisih jarak $\le r$ (*range check*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila selisih kedalaman melampaui radius `r`, aktifkan *range check* (penurunan halus `smoothstep`) agar objek di latar depan (misal karakter berdiri di dekat kamera) tidak membentuk lingkaran bayangan halo hitam pada dinding jauh di belakangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>SSAO dengan $16$ sampel acak berpola noise $4\times 4$ menghasilkan pola bintik tajam sebelum di-blur; *bilateral blur* (peka normal &amp; kedalaman) menghapus bintik tanpa memburamkan tepi siluet meja. Latihan: sebutkan mengapa *normal-oriented hemisphere* lebih baik dari *sphere kernel* Crytek awal.</p>
  <h4>Batas Cakupan</h4><p>Resolusi setengah layar (*half-res SSAO*) umum dipakai pada perangkat terbatas untuk menghemat $4\times$ bandwidth.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju teknik horizon yang lebih akurat secara fisik pada Subbab 16.C. Rujukan: Jimenez et al. (2016); Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melakukan *Gaussian blur* polos pada hasil SSAO sehingga warna gelap dinding bocor melintasi tepi foreground ke objek terang.</p>
  </details>
  <details>
  <summary><h3>C. HBAO dan GTAO (Horizon-Based Ambient Occlusion)</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan akurasi AO layar-ruang dengan langsung mencari sudut elevasi tertinggi penghalang (*horizon angle*) di beberapa arah sinar layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip *Horizon-Based AO* (Bavoil et al. 2008) dan peningkatan *Ground-Truth AO* (Jimenez et al. 2016) berbasis integral analitik.</p>
  <h4>Poin bahasan</h4><p>Sudut horizon $\theta_1, \theta_2$ di sepanjang irisan vertikal $\phi$; sudut normal terproyeksi $n$; visibilitas irisan analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{slice}} = \frac{1}{4}\left(-\cos(2\theta_1 - n) + \cos n + 2\theta_1\sin n\right) + \frac{1}{4}\left(-\cos(2\theta_2 - n) + \cos n + 2\theta_2\sin n\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daripada menguji titik acak 3D yang boros, GTAO menyapu beberapa arah 2D (*slices*) di layar, menyimpan sudut penghalang maksimum di kiri dan kanan, lalu menghitung solusi tertutup integral kosinusnya agar tepat cocok dengan hasil ray-traced AO di kasus dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan hanya 2–3 arah irisan (*slices*) dan filter temporal TAA, GTAO menghasilkan kontak lantai dan lekukan otot yang bersih serta akurat tanpa *over-darkening* berlebih seperti SSAO tradisional. Latihan: jelaskan mengapa GTAO tidak membutuhkan bias tinggi di permukaan miring.</p>
  <h4>Batas Cakupan</h4><p>Opsi *specular occlusion* turunan AO (Lagarde/Frostbite) hanya disinggung sebagai catatan pencegahan bocornya pantulan di celah gelap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi kualitas Subbab 16.B. Rujukan: Jimenez et al. (2016); Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor *power/contrast* AO berlebih untuk menutupi kurangnya *lightmap* sehingga seluruh celah adegan menjadi hitam kusam.</p>
  </details>
  <details>
  <summary><h3>D. Screen-Space Reflections (SSR) Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pantulan lokal tajam (mis. genangan air, lantai marmer) memakai *ray marching* pada *color* dan *depth buffer* yang sudah tergambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang langkah penelusuran sinar ruang pandang/layar dengan *binary refinement* serta ketebalan permukaan (*thickness*).</p>
  <h4>Poin bahasan</h4><p>Sinar pantul $\mathbf{r} = \mathrm{reflect}(-\mathbf{v}, \mathbf{n})$; langkah penelusuran `stepSize`; batas `maxThickness`; *Hi-Z acceleration*.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji tabrakan: `ray_z > scene_depth` dan `ray_z - scene_depth < maxThickness`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai penelusuran dari posisi fragmen dengan sedikit *offset* normal agar tidak menabrak dirinya sendiri. Setelah mendeteksi persilangan kedalaman, lakukan $4\text{–}6$ langkah pembagian biner (*binary search*) untuk mengunci titik temu yang mulus. Untuk efisiensi tinggi, percepat dengan struktur piramida *Hierarchical-Z* (Hi-Z).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah genangan air di jalanan kota menampilkan pantulan jendela toko yang tepat menyentuh tepi air tanpa membuat cubemap baru; saat kamera menunduk dan jendela keluar dari tepi atas layar, SSR memudar mulus ke *prefiltered cubemap* IBL. Latihan: jelaskan dampak pengaturan `maxThickness` terlalu besar vs terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>SSR permukaan kasar (*stochastic SSR*) dan *ray-traced reflections* dibahas terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Melengkapi *box-projected cubemap* (Subbab 10.F) untuk pantulan lantai mengilap. Rujukan: Jimenez et al. (2016); Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memotong keras keluaran SSR di tepi layar ($u=0,1; v=0,1$) sehingga muncul batas persegi panjang hitam pada pantulan lantai.</p>
  </details>
  <details>
  <summary><h3>E. Artefak Layar-Ruang dan Strategi Blending Fallback</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi keterbatasan inheren teknik layar-ruang dan membangun lapisan cadangan yang mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi *disocclusion*, hilangnya objek di luar frustum kamera, dan sisi belakang objek yang tidak tergambar.</p>
  <h4>Poin bahasan</h4><p>Bobot pudar tepi layar (*screen-edge fade*); *fallback* IBL / probe cubemap; stabilisasi temporal (reprojection).</p>
  <h4>Definisi &amp; notasi</h4><p>$w_{\text{final}} = w_{\text{edge}} \cdot w_{\text{roughness}} \cdot w_{\text{hit}}$; warna akhir $\mathrm{mix}(L_{\text{IBL}}, L_{\text{SSR}}, w_{\text{final}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pemudaran halus ketika koordinat tabrakan mendekati batas pinggir layar, ketika sinar pantul mengarah ke belakang kamera ($\mathbf{r}\cdot\mathbf{v} > 0$), atau saat roughness permukaan tinggi sehingga pantulan kabur tidak lagi membutuhkan ketajaman SSR.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiang vertikal tipis berdiri tepat di depan cermin lantai, bagian belakang tiang tidak ada dalam *depth buffer* sehingga tampak celah kosong memanjang; memadukan bobot `hit` dengan IBL membuat celah tersamar alami. Latihan: rancang kurva `smoothstep` untuk `w_edge` pada margin $10\%$ tepi layar.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan alasan mengapa metode ruang dunia (Voxel/SDF/DDGI pada Bab 17) diperlukan untuk GI dinamis penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjembatani ke Bab 17. Rujukan: Jimenez et al. (2016); Akenine-Möller et al. (2018), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan teknik layar-ruang saja untuk cahaya tak langsung utama ruangan sehingga kecerahan layar berubah drastis setiap kali kamera mendongak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Iluminasi Global Real-Time Modern dan Voxel/SDF Approaches</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metode GI dinamis ruang-dunia modern yang mampu merespons perubahan matahari, pintu terbuka, dan lampu bergerak tanpa waktu *baking* panjang.</p>
  <details>
  <summary><h3>A. Light Propagation Volumes (LPV)</h3></summary>
  <p><strong>Catatan:</strong> Menyebarkan cahaya pantul langsung di dalam kisi 3D resolusi kasar menggunakan koefisien Harmonik Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tiga tahap LPV (Kaplanyan &amp; Dachsbacher 2010): *reflective shadow map* (RSM), injeksi SH ke kisi, dan propagasi iteratif antar-voxel tetangga.</p>
  <h4>Poin bahasan</h4><p>Reflective Shadow Map (posisi, normal, fluks warna); kisi voxel 3D (mis. $32^3$); jumlah iterasi propagasi $K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap iterasi propagasi mengirimkan energi SH dari sel pusat ke 6 wajah sel tetangganya berdasarkan proyeksi sudut ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>LPV sangat ringan dan tidak membutuhkan ray tracing perangkat keras, sehingga cocok untuk adegan terbuka dinamis. Karena propagasi tidak mengenal geometri dinding lebih tipis dari 1 voxel, *geometry volume occlusion* opsional diperlukan guna meredam kebocoran cahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat jendela ruang tengah dibuka di siang hari, cahaya yang mendarat pada lantai di RSM langsung disuntikkan ke kisi voxel lalu menyebar memantul ke plafon dalam beberapa iterasi. Latihan: hitung rasio biaya memori antara kisi $32^3$ dan $64^3$ voxel SH orde 1.</p>
  <h4>Batas Cakupan</h4><p>LPV modern jarang dipakai pada produksi AAA baru karena kalah tajam dibanding VCT, SDFGI, atau DDGI.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan representasi SH Bab 11 pada ruang 3D dinamis. Rujukan: Kaplanyan &amp; Dachsbacher (2010); Crassin et al. (2011); Majercik et al. (2019).</p>
  <h4>Kesalahan umum</h4><p>Memperbesar ukuran sel voxel tanpa menambah lapisan *occlusion volume* sehingga cahaya matahari tembus ke dalam gua bawah tanah.</p>
  </details>
  <details>
  <summary><h3>B. Voxel Cone Tracing (VCT)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi iluminasi difus dan spekular tak langsung dengan melacak beberapa kerucut lebar di dalam struktur *3D mipmapped voxel* (Crassin et al. 2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tahap *voxelization* konservatif, pembentukan rantai *anisotropic mipmap* opasitas-warna, dan penelusuran kerucut (*cone marching*).</p>
  <h4>Poin bahasan</h4><p>Pohon voxel 3D (`sparse voxel octree` atau *clipmap* bersarang); bukaan sudut kerucut $\theta_{\text{cone}}$; sampling tingkat mip $m = \log_2(\text{diameter})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran diameter kerucut pada jarak tempuh $t$: $d(t) = 2 t \tan(\theta_{\text{cone}}/2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pantulan difus, tembakkan $5\text{–}9$ kerucut lebar mencakup hemisfer atas permukaan; untuk pantulan spekular mengilap, tembakkan $1$ kerucut sempit mengikuti vektor pantul $\mathbf{r}$ dengan sudut bukaan sebanding roughness.</p>
  <h4>Contoh &amp; latihan</h4><p>Adegan ruangan dinamis dengan objek merah yang didorong melintasi lantai putih langsung mewarnai lantai secara real-time saat *voxelization* diperbarui. Latihan: jelaskan mengapa *anisotropic voxel* menyimpan 6 arah nilai terpisah dibanding 1 warna isotropik.</p>
  <h4>Batas Cakupan</h4><p>Implementasi *sparse voxel octree* penuh di compute shader sangat kompleks dan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Membandingkan kualitas difus/spekular dinamis terhadap LPV (Subbab 17.A). Rujukan: Kaplanyan &amp; Dachsbacher (2010); Crassin et al. (2011); Majercik et al. (2019).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan voxelisasi standar tanpa *conservative rasterization* sehingga dinding tipis yang sejajar sumbu menghilang menjadi berlubang.</p>
  </details>
  <details>
  <summary><h3>C. Signed Distance Field (SDF) Diffuse GI</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fungsi jarak bertanda global untuk menelusuri jarak aman penghalang secara cepat (*sphere tracing*) tanpa struktur voxel raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ide dasar SDFGI (seperti pada Godot 4 dan fondasi Lumen UE5) menggunakan *clipmap* SDF bertingkat dan *cascaded radiance probes*.</p>
  <h4>Poin bahasan</h4><p>Fungsi jarak bertanda $d(\mathbf{p})$ (negatif di dalam objek, positif di luar); teknik *sphere tracing*; *surface cache* untuk warna albedo permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah maju penelusuran aman sepanjang sinar: $\mathbf{p}_{k+1} = \mathbf{p}_k + d(\mathbf{p}_k)\hat{\mathbf{r}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena setiap titik menyimpan jarak terdekat ke permukaan mana pun, sinar GI dapat melompati ruang kosong raksasa dalam sedikit langkah dibanding *voxel marching* seragam. Dikombinasikan dengan *screen-space traces* jarak dekat, SDFGI menyatukan detail halus dan pantulan jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu obor yang dibawa berlari melintasi gua batu langsung menerangi tebing di seberangnya dengan *soft indirect bounce* tanpa menunggu *bake*. Latihan: sebutkan mengapa *thin foliage* (daun tipis) menjadi tantangan khusus bagi representasi SDF kasar.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur produksi penuh Lumen (virtual geometry + hardware RT + radiance cache) hanya diuraikan pada level konsep.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pemikiran grid probe (Bab 11) dengan geometri implisit jarak jauh. Rujukan: Kaplanyan &amp; Dachsbacher (2010); Crassin et al. (2011); Majercik et al. (2019).</p>
  <h4>Kesalahan umum</h4><p>Menganggap SDF resolusi rendah mampu menggantikan pantulan cermin tajam tanpa bantuan SSR atau ray tracing segitiga.</p>
  </details>
  <details>
  <summary><h3>D. Ikhtisar Probe GI Dinamis Berbasis Ray Tracing (DDGI)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana *Dynamic Diffuse Global Illumination* (Majercik et al. 2019) menggabungkan grid probe ruang dunia dengan *hardware ray tracing* berjumlah sinar kecil per frame.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyimpanan *octahedral atlas* warna iradiansi dan jarak kedalaman Chebyshev (momen rata-rata &amp; kuadrat) pada tiap probe.</p>
  <h4>Poin bahasan</h4><p>Pemetaan oktahedral 2D (hemat piksel dibanding cubemap); bobot *hysteresis* temporal $\alpha \in [0,95, 0,99]$; uji visibilitas Chebyshev.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan temporal eksponensial: $\mathbf{E}_t = \alpha \mathbf{E}_{t-1} + (1 - \alpha) \mathbf{E}_{\text{baru}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alih-alih melacak sinar mahal untuk setiap piksel layar, DDGI melacak mis. $128\text{–}256$ sinar per probe setiap frame lalu menyaring hasilnya melintasi waktu (*hysteresis*). Data jarak memungkinkan bobot probe memangkas otomatis cahaya bocor dari balik dinding tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Grid $16\times 8\times 16$ ($2.048$ probe) dengan $128$ sinar/probe hanya membutuhkan $262.144$ sinar per frame—jauh lebih murah daripada $2$ juta+ piksel penuh pada layar $1080\text{p}$. Latihan: sebutkan efek visual jika faktor *hysteresis* disetel terlalu tinggi ($0,998$) saat lampu mendadak dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Detail API ray tracing perangkat keras (DXR/Vulkan Ray Query) dan denoising path tracing dibahas penuh di Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup evolusi grid probe yang dimulai dari SH (Bab 11). Rujukan: Kaplanyan &amp; Dachsbacher (2010); Crassin et al. (2011); Majercik et al. (2019).</p>
  <h4>Kesalahan umum</h4><p>Menghapus penyimpanan tekstur jarak Chebyshev pada DDGI sehingga kembali memicu *light leaking* di balik dinding tipis.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran GI Hibrida untuk Produksi Lintas Platform</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta keputusan pemilihan kombinasi GI berdasarkan perangkat keras target (mobile, konsol, PC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan kekuatan teknik statis, layar-ruang, dan ruang-dunia ke dalam arsitektur hibrida yang seimbang.</p>
  <h4>Poin bahasan</h4><p>Tingkatan kualitas (*scalability tiers*): Low (Lightmap + SH), Medium (Lightmap + GTAO + SSR), High (SDFGI/VCT + SSR), Ultra (DDGI/RT).</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasi biaya GPU lazim untuk GI dinamis + AO pada target $60\text{ fps}$ ($16,6\text{ ms}$): sekitar $2,0\text{–}4,5\text{ ms}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan *fallback* terkalibrasi agar tampilan artistik tetap konsisten lintas perangkat: gunakan warna *ambient/sky* dan eksposur acuan yang sama saat berpindah dari *baked lightmap* ke GI dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Gim multi-platform dapat memakai *baked lightmap* + grid probe untuk Nintendo Switch/mobile, lalu mengaktifkan SDFGI/DDGI dan refleksi RT pada PC modern. Latihan: pilih tumpukan GI terbaik untuk aplikasi simulasi interior arsitektur berjalan di laptop grafis terintegrasi.</p>
  <h4>Batas Cakupan</h4><p>Tolok ukur angka pasti bervariasi antar generasi GPU; verifikasi selalu lewat GPU profiler.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Iluminasi Global (Bab 14–17) sebelum beralih ke pemetaan nada HDR (Bab 18). Rujukan: Kaplanyan &amp; Dachsbacher (2010); Crassin et al. (2011); Majercik et al. (2019).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu metode GI paling berat di seluruh platform tanpa merancang *fallback* terukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemetaan Nada (Tone Mapping), Manajemen Warna, dan HDR</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup jalur fisik cahaya dengan memetakan rentang radiansi linier tak terbatas ke layar standar SDR/HDR melalui kontrol eksposur, kurva *tone mapping* filmis, dan transfer sRGB.</p>
  <details>
  <summary><h3>A. Rentang Dinamis Tinggi (HDR) dan Eksposur EV100</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan rentang nilai lampu fisik nyata (ribuan lux matahari vs beberapa lux lampu malam) ke jendela kepekaan kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai eksposur kamera nyata (aperture $N$, shutter $t$, ISO $S$) untuk menghitung faktor pengali linier $E_{\text{exp}}$.</p>
  <h4>Poin bahasan</h4><p>Frame buffer `RGBA16F`/`R11G11B10F`; indeks eksposur $\mathrm{EV}_{100}$; kalibrasi ISO standar (Lagarde &amp; de Rousiers 2014).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{EV}_{100} = \log_2\left(\frac{N^2}{t} \cdot \frac{100}{S}\right)$; $L_{\text{max}} = \frac{78}{q S} \cdot 2^{\mathrm{EV}_{100}} \approx 1,2 \cdot 2^{\mathrm{EV}_{100}}$; pengali eksposur $1 / L_{\text{max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada siang hari cerah (aturan *Sunny 16*: $N=16, t=1/125, S=100$), diperoleh $\mathrm{EV}_{100} \approx 15$. Saat kamera masuk dari halaman terik ke ruang gelap ($\mathrm{EV}_{100} \approx 6$), eksposur naik halus (*auto-exposure* beradaptasi mata).</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruangan dengan lampu rumah $100\text{ lux}$, jika eksposur dikunci ke $\mathrm{EV}_{100}=15$ (siang bolong), layar akan terlihat hitam gulita—bukan karena lampu salah, tetapi karena rana kamera virtual terlalu cepat. Latihan: hitung nilai $\mathrm{EV}_{100}$ untuk $N=2,8$, $t=1/60\text{ s}$, dan $S=400$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eksposur tunggal terpusat; penggabungan multi-eksposur fotografi (*exposure bracketing*) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan satuan fotometri nyata (Bab 1) langsung dengan tahapan akhir sebelum *tone mapping*. Rujukan: Narkowicz (2015); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan intensitas matahari di siang hari menjadi `2.0` secara sembarang alih-alih menyesuaikan eksposur kamera virtual.</p>
  </details>
  <details>
  <summary><h3>B. Operator Tone Mapping Reinhard dan Luminance Scaling</h3></summary>
  <p><strong>Catatan:</strong> Memahami operator pemetaan kompresi sederhana yang memetakan domain $[0, \infty)$ secara mulus ke rentang $[0, 1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penerapan Reinhard per-kanal (memudarkan saturasi) vs penerapan berbasis luminansi (mempertahankan warna).</p>
  <h4>Poin bahasan</h4><p>Luminansi relatif Rec.709: $Y = 0,2126 R + 0,7152 G + 0,0722 B$; parameter titik putih $L_{\text{white}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Reinhard dasar: $c_{\text{out}} = \frac{c}{1 + c}$; Reinhard diperluas: $Y_{\text{out}} = \frac{Y(1 + Y/L_{\text{white}}^2)}{1 + Y}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila diterapkan per kanal pada warna oranye terang $(4,0, 1,0, 0,0)$, saluran merah dan hijau sama-sama mendekati putih pudar (desaturasi alami seperti film). Sebaliknya, skala luminansi $c_{\text{out}} = c \cdot (Y_{\text{out}} / Y)$ menjaga saturasi namun terkadang membuat warna neon terlalu mencolok.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk piksel HDR $c = 4,0$, Reinhard dasar mengompresnya menjadi $4 / 5 = 0,80$, menyisakan ruang untuk nilai yang lebih terang lagi ($c=10 \Rightarrow 0,909$). Latihan: bandingkan hasil Reinhard dasar pada warna $(10, 2, 0)$ per-kanal vs luminansi.</p>
  <h4>Batas Cakupan</h4><p>Reinhard cenderung membuat bayangan tengah sedikit datar/abu-abu dibanding kurva berbentuk huruf-S filmis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding matematis terhadap kurva filmis ACES pada Subbab 18.C. Rujukan: Narkowicz (2015); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melakukan *clamping* keras `clamp(color, 0.0, 1.0)` tanpa tone mapping sehingga semua sorotan terang terpotong rata menjadi putih datar.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Filmis dan Standar ACES (Academy Color Encoding System)</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan kontras tegas pada nada tengah dan pemudaran lembut di puncak sorotan (*highlight roll-off*) menyerupai film sinema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aproksimasi Narkowicz (2015) untuk ACES Filmic yang cepat di GPU serta mengenali perbedaan *gamut* sRGB vs ACEScg.</p>
  <h4>Poin bahasan</h4><p>Kurva berbentuk huruf-S (*toe*, *linear slope*, *shoulder*); koefisien Narkowicz $(a=2,51, b=0,03, c=2,43, d=0,59, e=0,14)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{ACES}}(x) = \mathrm{saturate}\left(\frac{x(a x + b)}{x(c x + d) + e}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memetakan nilai, pahami bahwa ACES RRT/ODT penuh mencakup transformasi matriks ruang warna (menggeser primer biru/merah neon agar tidak terpotong buruk di layar). Aproksimasi Narkowicz mengasumsikan input sudah berada di ruang linier Rec.709 dan tetap memberikan lonjakan kontras dramatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada input linier $x = 0,18$ (abu-abu tengah), Reinhard dasar menghasilkan $0,1525$ sementara ACES Narkowicz menghasilkan $f_{\text{ACES}}(0,18) \approx 0,2669$ (mengangkat nada tengah), lalu menahan area rendah $x = 0,05$ di sekitar $0,0442$ serta puncak $x = 5,0$ di sekitar $0,9649$ tanpa kliping kasar. Latihan: evaluasi $f_{\text{ACES}}(x)$ untuk $x = 0,1, 1,0, 10,0$.</p>
  <h4>Batas Cakupan</h4><p>Referensi penuh *AgX* dan *Khronos PBR Neutral* disinggung sebagai alternatif terbaru yang menjaga warna produk tetap netral.</p>
  <h4>Keterkaitan</h4><p>Menggantikan Reinhard (Subbab 18.B) sebagai standar produksi game dan film modern. Rujukan: Narkowicz (2015); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menguji dan mengunci kecerahan lampu menggunakan tampilan *non-tone-mapped*, lalu mengaktifkan ACES di akhir proyek sehingga semua suasana adegan menjadi terlalu kontras.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Transfer sRGB/BT.709 dan Keluaran Display</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi citra hasil *tone mapping* dari ruang kerja linier ke sinyal tegangan yang diharapkan monitor standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kurva potongan (*piecewise*) resmi sRGB dan menghindari penerapan konversi ganda (*double gamma*).</p>
  <h4>Poin bahasan</h4><p>Fungsi transfer elektro-optik terbalik (OETF) sRGB; *hardware framebuffer* `GL_FRAMEBUFFER_SRGB` vs konversi manual di shader.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $c \le 0,0031308$: $c_{\text{srgb}} = 12,92 c$; lainnya: $c_{\text{srgb}} = 1,055 c^{1/2,4} - 0,055$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih salah satu jalur saja: aktifkan *sRGB framebuffer* perangkat keras dan keluarkan warna linier dari shader, **atau** biarkan framebuffer linier dan tulis kurva sRGB secara manual satu kali di akhir *post-processing*.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai abu-abu linier $0,18$ berubah menjadi $0,461$ di ruang sRGB ($\approx 118$ pada skala 8-bit $0\text{–}255$), tepat di tengah kecerahan perseptual mata manusia. Latihan: sebutkan ciri visual yang langsung tampak bila konversi gamma diterapkan dua kali.</p>
  <h4>Batas Cakupan</h4><p>Display HDR10 (PQ ST.2084 / Rec.2020) dan HLG tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran ruang warna linier yang dibuka sejak Subbab 1.E dan 4.E. Rujukan: Narkowicz (2015); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan `pow(color, 1/2.2)` secara manual di shader sementara flag framebuffer sRGB GPU juga dalam keadaan aktif.</p>
  </details>
  <details>
  <summary><h3>E. Bloom dan Glare Berbasis Energi Fisik</h3></summary>
  <p><strong>Catatan:</strong> Memberikan isyarat visual bagi mata saat sebuah objek jauh melampaui kecerahan maksimum layar (misal matahari, lampu mobil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun piramida *downsample/upsample* energi terboboti sebelum *tone mapping* agar efek pendar menyebar mulus tanpa memotong kecerahan.</p>
  <h4>Poin bahasan</h4><p>Piramida mipmap *bloom* (Call of Duty: Advanced Warfare / Jimenez 2014); energi *blend* kecil ($0,02\text{–}0,08$); *Karis average* penekan kedip piksel terang.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_{\text{hdr}}' = \mathrm{mix}(c_{\text{hdr}}, c_{\text{bloom}}, k_{\text{bloom}})$ sebelum tahap *tone mapping*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menggunakan ambang batas pemotongan (*hard threshold*) ekstrem yang menghasilkan kedipan (*popping*) ketika kamera bergerak; gunakan perpaduan tipis terkalibrasi dari seluruh citra HDR yang dikendalikan oleh *Karis average* saat downsample pertama agar satu piksel `1000.0` tidak berkedip.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada foto malam hari, lampu jalanan berdaya $500\text{ nit}$ pada latar langit $0,05\text{ nit}$ memancarkan halo lembut akibat hamburan lensa/kornea; *bloom* fisik meniru efek itu secara proporsional. Latihan: jelaskan mengapa *bloom* wajib dilakukan **sebelum** *tone mapping*.</p>
  <h4>Batas Cakupan</h4><p>Efek lensa artistik tambahan seperti *chromatic aberration* dan *anamorphic lens flare* berada di luar fokus pencahayaan fisis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tahap akhir pemrosesan citra Bab 18. Rujukan: Narkowicz (2015); Lagarde &amp; de Rousiers (2014); Akenine-Möller et al. (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan *bloom* sesudah *tone mapping* pada nilai LDR $[0,1]$ sehingga kertas putih biasa ikut berpendar kabur seperti lampu neon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Evaluasi, Pengujian, dan Optimasi Sistem Pencahayaan Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab terakhir ini menyatukan seluruh materi melalui protokol verifikasi fisik (*furnace test*, bola kalibrasi), pemilihan arsitektur *Deferred* vs *Forward+*, dan audit performa.</p>
  <details>
  <summary><h3>A. Uji Tungku (Furnace Test) untuk Konservasi Energi BRDF</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara matematis dan visual apakah implementasi shader PBR kehilangan atau menciptakan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan bola dielektrik dan logam di dalam lingkungan putih seragam ($L_i = 1,0$) tanpa *tone mapping* untuk membandingkan kecerahannya terhadap latar.</p>
  <h4>Poin bahasan</h4><p>Lingkungan bola penuh konstan $L_i(\omega) = (1, 1, 1)$; logam ideal (`metallic=1, baseColor=(1,1,1)`); tanpa eksposur/ACES.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat lulus ideal: seluruh bola logam $F_0 = 1$ menghilang menyatu dengan latar putih (nilai piksel keluar $= 1,0$) di seluruh tingkat kekasaran $r \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matikan lampu langsung, matikan AO, dan matikan *tone mapping*, lalu amati bola logam putih di dalam latar putih. Jika bola tampak lebih gelap dari latar di roughness tinggi, koreksi *multi-scattering* belum bekerja; jika tampak bersinar lebih terang ($> 1,0$), BRDF menciptakan energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji *single-scattering* Cook-Torrance klasik akan menunjukkan bola logam putih pada $r = 1,0$ meredup menjadi abu-abu terang ($\approx 0,68$), sementara versi kompensasi Kulla-Conty (Subbab 7.E) kembali menyatu putih $1,0$. Latihan: apa yang terjadi jika bola memiliki `metallic=0` dan `baseColor=(1,1,1)`?</p>
  <h4>Batas Cakupan</h4><p>Menguji respons energi integral lingkungan, bukan ketepatan detail artistik satu lampu sorot.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi implementasi gabungan Bab 5, 6, 7, dan 10. Rujukan: Akenine-Möller et al. (2018), Bab 9 &amp; 20; Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji tungku dengan *tone mapping* ACES atau *auto-exposure* menyala sehingga nilai putih latar ikut terkompresi dan menyembunyikan galat.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi Look-Dev: Bola Krom, Bola Abu-Abu, dan Macbeth Chart</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan pencahayaan adegan 3D agar sesuai dengan foto referensi dunia nyata sebelum seniman mulai menata aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pasangan bola referensi 18% gray, bola krom ($r=0$), dan *ColorChecker* untuk memvalidasi intensitas, arah, serta keseimbangan putih lampu.</p>
  <h4>Poin bahasan</h4><p>Bola abu-abu matte (`baseColor = 0,18` linier, `metallic = 0`, `roughness = 0,8`); bola krom (`baseColor = 1,0`, `metallic = 1`, `roughness = 0,0`); *Macbeth chart* 24 warna.</p>
  <h4>Definisi &amp; notasi</h4><p>Target nilai piksel eksposur tengah bola abu-abu di bawah penerangan standar berada dekat $\approx 0,18$ linier sebelum *tone mapping*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan ketiga alat referensi tersebut tepat di posisi subjek utama. Periksa arah dan warna pantulan sumber cahaya pada bola krom, bandingkan kontras sisi terang-bayangan pada bola abu-abu, dan pastikan warna netral pada *Macbeth chart* tidak bergeser menjadi hijau atau magenta.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada produksi efek visual film, kru kamera merekam bola krom dan abu-abu langsung di lokasi syuting agar tim pencahayaan 3D dapat mencocokkan posisi lampu digital secara persis. Latihan: sebutkan gejala apa yang terdeteksi lebih mudah oleh bola abu-abu dibanding bola krom.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur fotografi RAW atau kalibrasi monitor perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Menjadi validasi praktis dari kalibrasi albedo (Subbab 8.E) dan eksposur (Subbab 18.A). Rujukan: Akenine-Möller et al. (2018), Bab 9 &amp; 20; Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi kecerahan lampu menggunakan permukaan tembok acak yang nilai albedo fisiknya belum pernah diverifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Arsitektur: Forward, Forward+, dan Deferred Shading</h3></summary>
  <p><strong>Catatan:</strong> Memilih pipeline eksekusi pencahayaan berdasarkan jumlah lampu aktif, kebutuhan transparansi, dan dukungan *anti-aliasing* MSAA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan alokasi bandwidth memori G-Buffer pada *Deferred Shading* terhadap *tile/cluster light culling* pada *Forward+*.</p>
  <h4>Poin bahasan</h4><p>G-Buffer (Albedo, Normal, Roughness/Metallic, Emissive/Depth); jumlah lampu simultan; MSAA vs TAA; material transparan &amp; multifaset.</p>
  <h4>Definisi &amp; notasi</h4><p>Forward+: kompleksitas cahaya per piksel $O(N_{\text{local}})$ via daftar lampu per *tile* ($16\times 16$) atau *cluster* 3D; Deferred: $O(N_{\text{light}})$ hanya untuk fragmen yang terlihat di layar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih **Forward+** bila proyek mengutamakan MSAA tajam, banyak model shader berbeda (kulit, kain, rambut, kaca), dan hemat bandwidth pada perangkat mobile (*tile-based*). Pilih **Deferred** bila adegan padat geometri memiliki puluhan hingga ratusan lampu dinamis dengan model material PBR yang seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada resolusi $2560\times 1440$ (`3,68M` piksel), G-Buffer 4 target `RGBA8/16F` ($\approx 20\text{–}32\text{ byte/piksel}$) memakan $> 75\text{–}115\text{ MB}$ VRAM sekali jalan hanya untuk geometri buram (objek transparan tetap membutuhkan lintasan forward terpisah). Latihan: bandingkan jumlah pembacaan lampu untuk 150 lampu di adegan dengan *overdraw* rata-rata $3\times$.</p>
  <h4>Batas Cakupan</h4><p>Variasi *Deferred Visibility Buffer* (Nanite/UE5) hanya disinggung sebagai perkembangan lanjut di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menyatukan loop multi-lampu (Bab 4), evaluasi jangkauan lampu (Bab 2), dan kebutuhan memori G-Buffer. Rujukan: Akenine-Möller et al. (2018), Bab 9 &amp; 20; Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan *Deferred Shading* pada gim VR beranggaran bandwidth ketat tanpa memikirkan mahalnya biaya *resolve* MSAA.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Waktu Frame (Frame-Time Budgeting) dan Bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Memecah anggaran milidetik per frame untuk setiap tahap pencahayaan guna menjaga kelancaran 60 atau 120 fps.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dan mengoptimalkan *fill-rate*, *shadow pass draw calls*, resolusi AO/SSR, serta biaya *tone mapping* melalui GPU profiler.</p>
  <h4>Poin bahasan</h4><p>Target $60\text{ fps} = 16,67\text{ ms}$; target $30\text{ fps} = 33,33\text{ ms}$; penalti *overdraw* &amp; *bandwidth* baca/tulis tekstur.</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasi indikatif tahap pencahayaan pada $16,67\text{ ms}$: Shadow Map $1,5\text{–}3,0\text{ ms}$, Lighting/IBL $2,5\text{–}4,5\text{ ms}$, GI/AO/SSR $2,0\text{–}4,0\text{ ms}$, Post/ToneMap $0,8\text{–}1,5\text{ ms}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tiap tahap menggunakan penanda waktu (*GPU timestamp queries*) di RenderDoc/PIX/Nsight. Bila biaya bayangan membengkak, aktifkan *distance culling*, kurangi pembaruan kaskade terjauh menjadi tiap 2–4 frame, atau turunkan resolusi AO/SSR menjadi *half-res* dengan *temporal upsampling*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tahap SSAO resolusi penuh memakan $2,8\text{ ms}$ di GPU kelas menengah; menurunkannya ke *half-res* ($1/4$ jumlah piksel) memangkas waktu menjadi $\approx 0,75\text{ ms}$ dengan penurunan visual hampir tak kasatmata sesudah TAA. Latihan: susun ulang anggaran jika target dinaikkan ke $120\text{ fps}$ ($8,33\text{ ms}$).</p>
  <h4>Batas Cakupan</h4><p>Angka waktu merupakan kisaran perencanaan awal, bukan patokan universal semua chip GPU.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan performa dari Bab 2 (lampu), Bab 13 (CSM), Bab 16 (AO/SSR), dan Bab 17 (GI). Rujukan: Akenine-Möller et al. (2018), Bab 9 &amp; 20; Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan kode ALU perkalian matematika di shader padahal leher botol sebenarnya adalah bandwidth memori tekstur beresolusi terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi Pencahayaan Lintas Adegan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur penjaminan mutu akhir sebelum sebuah sistem pencahayaan dirilis ke tim produksi aset atau pemain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi konsistensi ruang linier, konservasi energi, batas albedo, bias bayangan, kebocoran probe, dan stabilitas eksposur di berbagai sudut pandang.</p>
  <h4>Poin bahasan</h4><p>Uji *sanity check*: mode `linear/sRGB`, *debug view* (albedo, normal, roughness, metallic, AO, shadows, indirect GI).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh pemeriksaan dilakukan secara bertahap: terisolasi per komponen $\rightarrow$ gabungan langsung + IBL $\rightarrow$ dengan GI &amp; *post-processing*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkai daftar periksa otomatis/visual sebelum rilis: (1) pastikan tidak ada tekstur data bertanda sRGB; (2) lolos uji tungku $F_0=1$; (3) cek tidak ada albedo dielektrik murni `0` atau `1`; (4) periksa transisi CSM dan *texel snapping*; (5) konfirmasi tidak ada kebocoran cahaya antar-ruangan; (6) uji transisi *auto-exposure* ruang gelap-ke-terang.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat seorang artis melaporkan kulit karakter tampak seperti plastik berminyak di ruangan gelap, isolasi *debug view* roughness dan IBL langsung mengungkap apakah sumber masalah ada di nilai tekstur, parameter `F0`, atau kebocoran probe. Latihan: susun 3 *debug view* prioritas pertama ketika menangani keluhan bayangan terlalu terang di dalam ruangan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Merangkum cakupan seluruh Buku 03 sekaligus menutup batasnya dari Texture Mapping (Buku 04), Ray Tracing (Buku 05), dan Shader (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komprehensif seluruh rangkaian Bab 1–19. Rujukan: Akenine-Möller et al. (2018), Bab 9 &amp; 20; Lagarde &amp; de Rousiers (2014).</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kualitas pencahayaan hanya dari satu tangkapan layar *beauty pass* yang sudah tertutup *bloom* dan *color grading*.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh persamaan, definisi fisis, dan batas penerapan pada buku ini merujuk pada publikasi akademik, buku teks standar, dan dokumentasi industri primer berikut.</p>
<ul>
  <li>Akenine-Möller, T., Haines, E., Hoffman, N., Pesce, A., Iwanicki, M., &amp; Hillaire, S. (2018). <em>Real-Time Rendering</em> (4th ed.). CRC Press. ISBN 978-1-1386-2700-0.</li>
  <li>Pharr, M., Jakob, W., &amp; Humphreys, G. (2023). <em>Physically Based Rendering: From Theory to Implementation</em> (4th ed.). The MIT Press. ISBN 978-0-262-04802-6. https://pbr-book.org/4ed/</li>
  <li>Phong, B. T. (1975). Illumination for Computer Generated Pictures. <em>Communications of the ACM</em>, 18(6), 311–317.</li>
  <li>Blinn, J. F. (1977). Models of Light Reflection for Computer Synthesized Pictures. <em>SIGGRAPH '77 Proceedings</em>, 192–198.</li>
  <li>Cook, R. L., &amp; Torrance, K. E. (1982). A Reflectance Model for Computer Graphics. <em>ACM Transactions on Graphics</em>, 1(1), 7–24.</li>
  <li>Kajiya, J. T. (1986). The Rendering Equation. <em>SIGGRAPH '86 Proceedings</em>, 143–150.</li>
  <li>Walter, B., Marschner, S. R., Li, H., &amp; Torrance, K. E. (2007). Microfacet Models for Refraction through Rough Surfaces. <em>Eurographics Symposium on Rendering (EGSR)</em>, 195–206.</li>
  <li>Burley, B. (2012). Physically-Based Shading at Disney. <em>SIGGRAPH 2012 Course: Practical Physically Based Shading in Film and Game Production</em>.</li>
  <li>Karis, B. (2013). Real Shading in Unreal Engine 4. <em>SIGGRAPH 2013 Course: Physically Based Shading in Theory and Practice</em>.</li>
  <li>Heitz, E. (2014). Understanding the Masking-Shadowing Function in Microfacet-Based BRDFs. <em>Journal of Computer Graphics Techniques (JCGT)</em>, 3(2), 32–91.</li>
  <li>Lagarde, S., &amp; de Rousiers, C. (2014). Moving Frostbite to Physically Based Rendering 3.0. <em>SIGGRAPH 2014 Course</em>.</li>
  <li>Kulla, C., &amp; Conty, A. (2017). Revisiting Physically Based Shading at Imageworks. <em>SIGGRAPH 2017 Course</em>.</li>
  <li>Ramamoorthi, R., &amp; Hanrahan, P. (2001). An Efficient Representation for Irradiance Environment Maps. <em>SIGGRAPH '01 Proceedings</em>, 497–500.</li>
  <li>Sloan, P.-P. (2008). Stupid Spherical Harmonics (SH) Tricks. <em>Game Developers Conference (GDC)</em>.</li>
  <li>Fernando, R. (2005). Percentage-Closer Soft Shadows. <em>SIGGRAPH 2005 Sketches</em>.</li>
  <li>Donnelly, W., &amp; Lauritzen, A. (2006). Variance Shadow Maps. <em>I3D '06 Proceedings</em>, 161–165.</li>
  <li>Engel, W. (2007). Cascaded Shadow Maps. <em>ShaderX5</em> / DirectX SDK Documentation.</li>
  <li>Goral, C. M., Torrance, K. E., Greenberg, D. P., &amp; Battaile, B. (1984). Modeling the Interaction of Light Between Diffuse Surfaces. <em>SIGGRAPH '84</em>, 213–222.</li>
  <li>Cohen, M. F., &amp; Greenberg, D. P. (1985). The Hemi-Cube: A Radiosity Solution for Complex Environments. <em>SIGGRAPH '85</em>, 31–40.</li>
  <li>Jimenez, J., Wu, X., Pesce, A., &amp; Jarabo, A. (2016). Practical Real-Time Strategies for Accurate Indirect Occlusion. <em>SIGGRAPH 2016 Course</em>.</li>
  <li>Kaplanyan, A., &amp; Dachsbacher, C. (2010). Cascaded Light Propagation Volumes for Real-Time Indirect Illumination. <em>I3D '10</em>, 99–107.</li>
  <li>Crassin, C., Neyret, F., Sainz, M., Green, S., &amp; Eisemann, E. (2011). Interactive Indirect Illumination Using Voxel Cone Tracing. <em>Computer Graphics Forum</em>, 30(7), 1921–1930.</li>
  <li>Majercik, Z., Guertin, J.-P., Nowrouzezahrai, D., &amp; McGuire, M. (2019). Dynamic Diffuse Global Illumination with Ray-Traced Irradiance Fields. <em>JCGT</em>, 8(2), 1–30.</li>
  <li>Narkowicz, K. (2015). ACES Filmic Tone Mapping Curve. Technical Note.</li>
</ul>
</details>
