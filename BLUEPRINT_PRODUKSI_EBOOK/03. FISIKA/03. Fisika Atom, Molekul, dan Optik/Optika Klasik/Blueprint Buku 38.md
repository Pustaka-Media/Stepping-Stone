<h1>Aberasi Optik: Sferis, Koma, dan Kromatik</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 03. FISIKA</li>
<li><strong>Cabang:</strong> Fisika Atom, Molekul, dan Optik</li>
<li><strong>Rumpun:</strong> Optika Klasik</li>
<li><strong>Nomor Buku:</strong> Blueprint Buku 38</li>
<li><strong>Level Pembaca:</strong> Mahasiswa Fisika/Teknik Optik tingkat lanjut, peneliti laboratorium, dan perancang optik pemula</li>
<li><strong>Bahasa:</strong> Bahasa Indonesia baku (dengan notasi SI dan istilah teknis internasional)</li>
</ul>

<p><strong>Batas Cakupan:</strong> Aberasi monokromatik Seidel (sferis, koma, astigmatisme, kelengkungan medan Petzval, distorsi), aberasi kromatik (longitudinal dan transversal), dispersi optik dan bilangan Abbe, perancangan dublet akromatik, spektrum sekunder dan koreksi apokromatik, pengaruh bukaan dan pupil, serta kriteria evaluasi kualitas citra dan pengukuran laboratorium. Buku ini <strong>TIDAK</strong> membahas perancangan lensa kamera komersial multi-elemen lengkap (kandidat buku baru), perbesaran instrumen seperti mikroskop, teleskop, dan kamera (dibahas di Buku 39), maupun pemrosesan Fourier optik dan penyaringan spasial (dibahas di Buku 40).</p>

<details>
<summary><h2>Bab 1: Batas Optika Paraksial dan Kelahiran Aberasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun transisi dari pendekatan sinar paraksial Gaussian menuju kegagalan hampiran orde pertama yang melahirkan aberasi pada permukaan sferis nyata.</p>
  <details>
  <summary><h3>A. Hampiran Sinus Kecil dan Deret Taylor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan suku orde pertama dan orde ketiga pada ekspansi trigonometri pembiasan Snellius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis galat sudut ketika hukum Snellius diperluas melampaui orde pertama untuk sinar non-paraksial [S-1].</p>
  <h4>Poin bahasan</h4><p>Ekspansi Maclaurin fungsi sinus dan tangen; perbandingan sin θ terhadap θ; asal fisik suku orde ketiga dalam pembiasan antarmuka sferis [S-1], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut sinar θ (rad), indeks bias n_1 dan n_2 (tanpa satuan), galat pemotongan Δθ (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sin\theta = \theta - \frac{\theta^3}{6} + \frac{\theta^5}{120} - \cdots$. Hitung suku pertama dan kedua pada θ dalam radian untuk mengevaluasi ambang penyimpangan terhadap model paraksial [S-1], [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada θ = 0,10 rad (5,73°), sin(0,10) = 0,099833 sehingga galat relatif ≈ 0,17%; pada θ = 0,35 rad (20,05°), sin(0,35) = 0,342898 sehingga galat melonjak ke 2,07%. Latihan: hitung θ maksimum agar galat relatif ≤ 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk media isotropik homogen; tidak membahas anisotropi birefringence atau dispersi kromatik yang dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Prasyarat hukum Snellius dan pencitraan lensa tipis; menjadi landasan ekspansi gelombang Seidel di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut θ dalam derajat langsung ke dalam deret Taylor alih-alih radian.</p>
  </details>
  <details>
  <summary><h3>B. Pencitraan Gaussian dan Ruang Konjugat Ideal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tolok ukur ideal tempat semua sinar dari satu titik objek bertemu di satu titik citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan sistem pencitraan stigmik ideal sebagai pembanding kuantitatif untuk seluruh bentuk aberasi [S-1], [S-2].</p>
  <h4>Poin bahasan</h4><p>Bidang utama H dan H', titik fokus F dan F', hubungan objek-citra Gauss, perbesaran lateral konstan m [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak objek s_o (m), jarak citra s_i (m), jarak fokus f (m), perbesaran lateral m = -s_i/s_o.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{s_o} + \frac{1}{s_i} = \frac{1}{f}$. Verifikasi bahwa tinggi citra h_i = m·h_o bersifat linear terhadap h_o di seluruh bidang objek ideal [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa f = 100 mm dengan s_o = 300 mm menghasilkan s_i = 150 mm dan m = -0,50. Latihan: tentukan pergeseran s_i bila objek digeser 5,0 mm menjauhi lensa.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sinar paraksial dan ketebalan lensa diabaikan; tidak membahas elemen multi-lensa tebal seperti mikroskop di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan referensi nol-aberasi untuk perhitungan LSA dan TSA di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lensa tipis bebas aberasi hanya karena memenuhi persamaan Gauss.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Tanda Kartesius dan Koordinat Sinar</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan tanda jari-jari kelengkungan, tinggi objek, dan koordinat pupil untuk seluruh analisis buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari ketidakkonsistenan tanda ketika menjumlahkan kontribusi aberasi dari beberapa permukaan [S-4], [S-6].</p>
  <h4>Poin bahasan</h4><p>Arah rambat cahaya positif ke kanan; tanda R_1 dan R_2 untuk lensa bikonveks, plano-konveks, dan meniskus; koordinat ternormalisasi pupil ρ dan tinggi bidang ternormalisasi H [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kelengkungan R (m), koordinat pupil (r, θ) atau ternormalisasi ρ = r/r_p, sudut bidang ω (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pembuat lensa: $\frac{1}{f} = (n - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$ dengan R_1 > 0 jika pusat kelengkungan di kanan simpul permukaan [S-1], [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa bikonveks simetris kaca N-BK7 (n_d = 1,51680) dengan R_1 = +100 mm dan R_2 = -100 mm memberikan f = 96,75 mm [S-5]. Latihan: hitung f untuk lensa meniskus R_1 = +60 mm, R_2 = +120 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk lensa tipis di udara (n_0 = 1,000); sistem terendam cairan memerlukan faktor indeks medium sekitar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konvensi tanda yang dipakai langsung pada faktor Coddington di Bab 4 dan jumlah Petzval di Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Sinar Paraksial, Sinar Marginal, dan Sinar Utama</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga kelas sinar penentu dalam evaluasi aberasi aksial dan luar-sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lintasan sinar kunci untuk mengukur aberasi sferis, koma, dan distorsi secara terpisah [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Sinar marginal dari titik objek aksial menuju tepi bukaan; sinar utama (chief ray) melalui pusat pupil masuk; sinar paraksial dekat sumbu optik [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi sinar marginal y_m (m), sudut bidang utama u_c (rad), diameter pupil masuk D (m), f-number N = f/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak sinar marginal pada y_m = D/2 dan sinar utama pada y_c = 0 di bidang stop untuk memisahkan komponen aksial dari luar-sumbu [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lensa f = 80 mm dan f/2, pupil masuk D = 40 mm sehingga y_m = 20 mm; jika medan setengah sudut 10°, tinggi objek sudut tan(10°) = 0,1763. Latihan: tentukan y_m untuk f/4 dan f/8.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difraksi tepi bukaan dibatasi pada pengantar di Bab 18, bukan optika Fourier lengkap Buku 40.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke definisi posisi stop dan pupil di Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Taksonomi Aberasi: Monokromatik dan Kromatik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan asal fisik antara cacat geometris monokromatik dan cacat dispersi warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan ketujuh aberasi primer (5 Seidel + 2 kromatik) berdasarkan ketergantungannya pada bukaan dan medan [S-2], [S-7].</p>
  <h4>Poin bahasan</h4><p>Aberasi monokromatik (sferis, koma, astigmatisme, kelengkungan medan, distorsi); aberasi kromatik (aksial dan lateral); pembedaan cacat pengabur citra terhadap cacat geometri [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suku Seidel (W_040, W_131, W_222, W_220, W_311); aberasi kromatik aksial Δf_ch dan lateral Δh_ch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan kebergantungan eksponen (H^a ρ^b cos^c θ) agar setiap aberasi dapat diisolasi secara eksperimental maupun analitis [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Aberasi sferis tetap muncul pada H = 0 (objek tepat di sumbu), sedangkan distorsi berbanding lurus H^3 sehingga tidak mengaburkan titik citra. Latihan: buat matriks klasifikasi ke-7 aberasi terhadap penghentian bukaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aberasi orde kelima atau ketujuh maupun aberasi termal akibat gradien suhu.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta konsep menyeluruh untuk Bab 3 sampai Bab 12.</p>
  </details>
  <details>
  <summary><h3>F. Simetri Rotasi dan Ketiadaan Suku Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fungsi aberasi hanya mengandung kombinasi tertentu dari ρ, H, dan cos θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan struktur suku yang diizinkan pada sistem optik bersimetri aksial [S-4].</p>
  <h4>Poin bahasan</h4><p>Invariansi terhadap rotasi dan refleksi bidang meridional; pembentukan invarian vektorial H·H, ρ·ρ, dan H·ρ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor bidang ternormalisasi **H** = (0, H), vektor pupil **ρ** = (ρ sin θ, ρ cos θ), hasil titik **H·ρ** = Hρ cos θ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun polinomial dari invarian skalar (H^2, ρ^2, Hρ cos θ) derajat 2 (paraksial) dan derajat 4 (aberasi primer Seidel) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi derajat 4 yang mungkin hanya H^4 (piston medan), H^2ρ^2 (kelengkungan), (Hρ cos θ)^2 (astigmatisme), Hρ^3 cos θ (koma), H^3ρ cos θ (distorsi), dan ρ^4 (sferis). Latihan: buktikan mengapa suku ρ^3 tidak muncul.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk sistem bersimetri rotasi koaksial sempurna; sistem miring atau decentered memerlukan aberasi nodal tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis langsung menuju Bab 2 tentang polinomial gelombang Seidel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi Aberasi Muka Gelombang dan Polinomial Seidel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan deskripsi berbasis beda lintasan optik (OPD) antara muka gelombang nyata dan bola referensi Gaussian.</p>
  <details>
  <summary><h3>A. Beda Lintasan Optik (OPD) dan Bola Referensi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan fungsi aberasi muka gelombang W(x_p, y_p) terhadap bola referensi yang berpusat di titik citra Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penyimpangan fasa muka gelombang dalam satuan panjang gelombang λ [S-4].</p>
  <h4>Poin bahasan</h4><p>Panjang lintasan optik OPL = ∫n ds; bola referensi Gaussian; hubungan OPD dengan deviasi fasa Δφ = (2π/λ)W [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aberasi gelombang W (m atau λ), indeks bias n, panjang gelombang λ (m), fasa Δφ (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(r,\theta;\eta) = \text{OPL}_{\text{nyata}} - \text{OPL}_{\text{ref}}$ dan $\Delta\phi = \frac{2\pi}{\lambda} W$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 550 nm, aberasi seperempat gelombang (W = λ/4) setara OPD = 137,5 nm dan pergeseran fasa π/2 rad. Latihan: ubah W = 0,08 λ menjadi nanometer pada λ = 632,8 nm.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan skalar optika gelombang; tidak membahas efek polarisasi tepi bukaan numerik sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke hubungan gradien W terhadap aberasi sinar transversal di subbab 2C.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Orde Keempat W_040 hingga W_311</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan lima koefisien Seidel utama pada fungsi aberasi muka gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan setiap koefisien W_klm dengan pola blur fisik yang tampak pada bidang citra [S-4], [S-6].</p>
  <h4>Poin bahasan</h4><p>Suku sferis W_040 ρ^4, koma W_131 Hρ^3 cos θ, astigmatisme W_222 H^2ρ^2 cos^2 θ, kelengkungan medan W_220 H^2ρ^2, distorsi W_311 H^3ρ cos θ [S-4], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien puncak Seidel W_klm (m atau λ), tinggi bidang ternormalisasi H ∈ [0,1], jejari pupil ternormalisasi ρ ∈ [0,1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(H,\rho,\theta) = W_{040}\rho^4 + W_{131}H\rho^3\cos\theta + W_{222}H^2\rho^2\cos^2\theta + W_{220}H^2\rho^2 + W_{311}H^3\rho\cos\theta$ [S-4], [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah lensa memiliki W_040 = 2,0 λ pada tepi pupil (ρ = 1), maka pada zona tengah ρ = 0,5 kontribusinya hanya 2,0 × (0,5)^4 = 0,125 λ. Latihan: hitung rasio W_131 terhadap W_040 pada H = 0,5 dan ρ = 0,8.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat aberasi orde ketiga (gelombang orde keempat); suku aberasi sekunder W_060 tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi notasi terpadu bagi Bab 3 sampai Bab 9 dan kriteria Maréchal di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan orde polinomial gelombang (4) dengan orde aberasi sinar transversal (3).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Gradien Muka Gelombang dan Aberasi Sinar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pergeseran sinar transversal (ε_x, ε_y) dari turunan parsial fungsi W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi deskripsi muka gelombang ke bentuk sebaran titik (spot diagram) geometris [S-4].</p>
  <h4>Poin bahasan</h4><p>Arah normal muka gelombang; relasi ray aberration terhadap f-number; faktor R/n' pada medium citra [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aberasi sinar transversal ε_x, ε_y (m), jarak pupil keluar ke bidang citra R_xp (m), indeks medium citra n'.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\epsilon_x = -\frac{R_{xp}}{n'}\frac{\partial W}{\partial x_p}, \quad \epsilon_y = -\frac{R_{xp}}{n'}\frac{\partial W}{\partial y_p}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aberasi sferis W = W_040 (r/r_p)^4 di udara (n' = 1), turunan radial menghasilkan ε_r = -4 (R_xp/r_p) W_040 ρ^3 = -8 N W_040 ρ^3. Pada N = 4 dan W_040 = 1 λ (550 nm), ε_r(1) = -17,6 μm. Latihan: hitung ε_r saat bukaan dipersempit ke N = 8.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan suku deviasi besar ketika sudut kemiringan sinar sangat curam (pendekatan paraksial pupil keluar).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis mengapa blur sferis transversal sebanding dengan 1/N^3 pada Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Sifat Penjumlahan Permukaan pada Sistem Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa koefisien Seidel total adalah jumlah aljabar kontribusi tiap permukaan refraksi atau refleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memungkinkan perancang menyeimbangkan aberasi positif satu permukaan dengan aberasi negatif permukaan lain [S-4].</p>
  <h4>Poin bahasan</h4><p>Invarian Lagrange-Helmholtz; kontribusi permukaan tunggal S_I hingga S_V; prinsip pembatalan bertanda berlawanan [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah Seidel S_I (sferis), S_II (koma), S_III (astigmatisme), S_IV (Petzval), S_V (distorsi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_k = \sum_{j=1}^{M} S_{k,j}$ untuk seluruh M permukaan optik koaksial pada urutan lintasan sinar [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permukaan depan kaca positif menyumbang S_I = +4,5 unit dan permukaan belakang menyumbang S_I = -1,2 unit, maka totalnya +3,3 unit. Latihan: jelaskan bagaimana elemen negatif pada dublet meredam S_I positif.</p>
  <h4>Batas Cakupan</h4><p>Sah secara aditif pada orde ketiga; interaksi orde tinggi (induced aberrations) tidak tercakup dalam penjumlahan linear murni.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada desain dublet akromatik dan penyeimbangan Seidel di Bab 13 dan Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Suku Defokus W_020 untuk Penyeimbangan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran pergeseran fokus aksial dalam menekan kesalahan RMS muka gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defokus optimum yang meminimalkan varian OPD pada keberadaan aberasi sferis [S-4].</p>
  <h4>Poin bahasan</h4><p>Bentuk kuadratik W_020 ρ^2; pergeseran fokus terbaik versus fokus paraksial; perbandingan P-V dan RMS wavefront error [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien defokus W_020 (λ), pergeseran fokus longitudinal Δz (m), galat P-V dan RMS (λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(\rho) = W_{040}\rho^4 + W_{020}\rho^2$. Minimum P-V dicapai saat $W_{020} = -W_{040}$ (fokus tengah), menurunkan galat P-V sebesar faktor 4 [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan W_040 = 1,0 λ tanpa defokus, galat P-V = 1,0 λ; pada fokus tengah W_020 = -1,0 λ, nilai minimum terjadi di ρ = 1/√2 sebesar -0,25 λ sehingga P-V turun menjadi 0,25 λ [S-4]. Latihan: hitung RMS pada kedua posisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengoptimalkan satu jenis aberasi pada sumbu; kombinasi dengan koma memerlukan bobot bidang.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman lingkaran kebingungan terkecil (Bab 3) dan kriteria Strehl (Bab 18).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aberasi Sferis Longitudinal, Transversal, dan Lingkaran Kebingungan Terkecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas satu-satunya aberasi Seidel yang tetap hadir tepat pada sumbu optik, lengkap dengan besaran aksial, transversal, dan lokus fokus terbaik.</p>
  <details>
  <summary><h3>A. Definisi LSA dan TSA pada Lensa Positif dan Negatif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pergeseran fokus aksial (LSA) dari radius/diameter kabur lateral (TSA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar LSA dan TSA dari posisi fokus paraksial dan marginal [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Undercorrected vs overcorrected spherical aberration; tanda LSA pada lensa cembung dan cekung; relasi geometri TSA = LSA × tan u' [S-2], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>LSA = s'_m - s'_p (m), TSA = ε_r (m), sudut sinar marginal citra u' (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{LSA} = s'_m - s'_p$ dan $\text{TSA} \approx \text{LSA}\cdot \tan u' \approx \frac{\text{LSA}\cdot D}{2f}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lensa positif f = 100 mm dengan D = 25 mm (f/4), bila sinar marginal fokus 1,6 mm lebih dekat (LSA = -1,6 mm), maka |TSA| ≈ 1,6 × 0,125 = 0,20 mm (diameter blur paraksial 0,40 mm). Latihan: hitung LSA lensa negatif bila s'_m lebih dekat ke lensa.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan difraksi Airy; relevan ketika blur geometris jauh lebih besar daripada diameter disk Airy.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri sinar di Bab 1 dengan optimasi bentuk lensa Coddington di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara jari-jari blur (TSA) dan diameter blur pada fokus paraksial.</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan Terhadap Bukaan dan f-Number</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hukum kuadrat untuk LSA dan hukum pangkat tiga untuk TSA terhadap diameter pupil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi dampak penghentian diafragma (stopping down) terhadap ketajaman citra sferis [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Skalabilitas LSA ∝ y_m^2 ∝ 1/N^2; skalabilitas TSA ∝ y_m^3 ∝ 1/N^3; efek penurunan dua stop bukaan terhadap ukuran blur [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi sinar marginal ternormalisasi ρ, f-number N = f/D, faktor skala stop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk objek jauh: $\text{LSA}(\rho) \propto \frac{D\rho^2}{32N}$ dan $\text{TSA}(\rho) \propto \frac{D\rho^3}{32N^2}$ (diameter blur ∝ 1/N^3 untuk f tetap) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Menutup diafragma dari f/2 ke f/4 (N berlipat 2) memangkas LSA menjadi 1/4 kali dan mengecilkan TSA sebesar 1/8 kali (87,5% lebih kecil) [S-4]. Latihan: berapa faktor reduksi TSA jika lensa dihentikan dari f/2,8 ke f/5,6?</p>
  <h4>Batas Cakupan</h4><p>Pemangkasan bukaan tidak dapat menghilangkan aberasi sferis sepenuhnya dan mulai dibatasi difraksi pada f-number besar.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pembahasan tradeoff difraksi vs aberasi pada Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Lingkaran Kebingungan Terkecil (Circle of Least Confusion)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bidang fokus aksial yang menghasilkan diameter blur geometris paling rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi dan ukuran lingkaran kebingungan terkecil relatif terhadap fokus paraksial dan marginal [S-4].</p>
  <h4>Poin bahasan</h4><p>Kaustik sinar sferis; lokasi 3/4 LSA dari fokus paraksial menuju fokus marginal; reduksi diameter blur sebesar faktor 1/4 dibandingkan fokus paraksial [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak defokus Λ = z/LSA (ternormalisasi), diameter blur d_min (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lokasi minimum geometris terjadi pada $z_{\min} = \frac{3}{4}\text{LSA}$ ($\Lambda = 1,5$), dengan $d_{\min} = \frac{1}{4} d_{\text{paraksial}} = \frac{1}{2}|\text{TSA}|$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh 3A (LSA = -1,6 mm, d_paraksial = 0,40 mm), lingkaran kebingungan terkecil terletak 1,2 mm di depan fokus paraksial dengan diameter 0,10 mm [S-4]. Latihan: hitung lokasi fokus RMS minimum (Λ = 1,0).</p>
  <h4>Batas Cakupan</h4><p>Fokus terbaik berbasis ketajaman RMS muka gelombang (Λ = 1,0) berbeda sedikit dari fokus blur geometris minimum (Λ = 1,5).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis defokus W_020 dari Bab 2E dan dibandingkan dengan Strehl ratio pada Bab 18.</p>
  </details>
  <details>
  <summary><h3>D. Kurva Aberasi Sinar Transversal dan Kaustik</h3></summary>
  <p><strong>Catatan:</strong> Membaca plot ε_y versus ρ serta pola selubung sinar kaustik tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis keberadaan aberasi sferis murni dari bentuk kurva S kubik pada ray fan [S-4].</p>
  <h4>Poin bahasan</h4><p>Kurva kubik ε_r ∝ ρ^3; selubung kaustik berbentuk tanduk; profil distribusi intensitas lingkaran halo vs inti terang [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat ray fan (ρ, ε_r), kemiringan titik asal dε_r/dρ yang menunjukkan defokus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi $\epsilon_r(\rho) = c_3 \rho^3 + c_1 \rho$, di mana c_1 adalah defokus linear dan c_3 adalah aberasi sferis orde ketiga [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ray fan memotong sumbu ρ di ρ = ±0,866 dan memiliki kemiringan negatif di titik asal, maka sistem berada di fokus minimum geometris. Latihan: sketsa kurva ray fan untuk c_3 = -20 μm dan c_1 = +15 μm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ray fan orde kelima (bentuk kurva yang berbalik arah di tepi ρ > 0,9).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membedakan sferis dari koma di Bab 6 dan diagnosis laboratorium di Bab 19.</p>
  </details>
  <details>
  <summary><h3>E. Aberasi Sferis pada Cermin Sferis Cekung</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi aberasi sferis elemen reflektif yang bebas dispersi warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung LSA dan TSA cermin sferis cekung untuk objek di tak hingga [S-4].</p>
  <h4>Poin bahasan</h4><p>Cermin sferis memiliki K = 0 sehingga LSA_max = D^2/(32f); perbandingan dengan cermin parabola (K = -1) yang bebas sferis pada sumbu [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kelengkungan cermin R = 2f (m), diameter bukaan D (m), rasio fokus N = f/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk objek jauh dan stop pada cermin: $W_{040} = -\frac{D^4}{256 f^3} = -\frac{D}{256 N^3}$, dengan $\text{LSA} = -\frac{D^2}{32f}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Cermin sferis D = 100 mm, f = 500 mm (N = 5) menghasilkan LSA = -0,625 mm pada tepi bukaan; menaikkan fokus menjadi f = 1000 mm (N = 10) memangkas LSA menjadi -0,3125 mm [S-4]. Latihan: hitung rasio f/D minimum agar W_040 ≤ λ/4 pada λ = 550 nm.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas cermin tunggal pada sumbu; sistem dua cermin Cassegrain/Newtonian lengkap dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke pembahasan konstanta konik K di Bab 5.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Indeks Bias terhadap Sferisitas Lensa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kaca berindeks bias tinggi memperkecil kelengkungan permukaan dan aberasi sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan penurunan koefisien sferis terhadap kenaikan indeks bias n untuk jarak fokus tetap [S-2], [S-6].</p>
  <h4>Poin bahasan</h4><p>Kelengkungan permukaan lebih landai pada n tinggi; perbandingan lensa bikonveks n = 1,5 versus n = 1,75 dan lensa kristal germanum di inframerah [S-2], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks bias n, koefisien sferis c_s(n), kelengkungan c = 1/R (m^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada lensa plano-konveks terbaik di tak hingga, $W_{040}$ turun seiring faktor $\frac{n^3}{(n-1)^2}$ yang mengecil saat n meningkat [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa f = 100 mm dari kaca n = 1,50 membutuhkan R = 50,0 mm (plano-konveks), sedangkan kaca n = 1,80 cukup memakai R = 80,0 mm sehingga sudut datang sinar tepi turun drastis. Latihan: bandingkan faktor n^3/(n-1)^2 pada n = 1,50 dan n = 1,80.</p>
  <h4>Batas Cakupan</h4><p>Kaca berindeks tinggi sering kali memiliki dispersi tinggi (V_d rendah), sehingga memicu kompromi kromatik di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan optimasi bentuk Coddington di Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Faktor Bentuk Coddington dan Pembengkokan Lensa Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik klasik pembengkokan lensa (lens bending) untuk meminimalkan aberasi sferis dan koma tanpa mengubah panjang fokus paraksial.</p>
  <details>
  <summary><h3>A. Definisi Faktor Bentuk q dan Faktor Posisi p</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dua parameter tak berdimensi untuk mendeskripsikan geometri dan konjugat lensa tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai q dan p bagi konfigurasi bikonveks, plano-konveks, dan meniskus [S-2], [S-6].</p>
  <h4>Poin bahasan</h4><p>Rumus Coddington shape factor q dan position factor p; nilai q = 0 (ekui-konveks), q = +1 (plano-konveks melengkung menghadap objek), q = -1 (datar menghadap objek) [S-2], [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor bentuk q = (R_2+R_1)/(R_2-R_1), faktor posisi p = (s_i - s_o)/(s_i + s_o) = 1 - 2f/s_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q = \frac{R_2 + R_1}{R_2 - R_1}, \quad p = \frac{s_i - s_o}{s_i + s_o}$ dengan konvensi objek nyata s_o > 0, citra nyata s_i > 0 [S-2], [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk objek di tak hingga (s_o = ∞, s_i = f), p = -1. Pada pencitraan 1:1 (s_o = s_i = 2f), p = 0 dan lensa terbaik bersifat simetris q = 0 [S-6]. Latihan: tentukan q bagi lensa R_1 = +40 mm, R_2 = -120 mm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pendekatan lensa tipis; lensa tebal memerlukan koreksi pergeseran bidang utama seperti dianalisis pada [S-6].</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan penurunan q_opt pada subbab 4B.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Minimum Aberasi Sferis q_opt(n, p)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk lensa optimal melalui diferensiasi koefisien gelombang C_s terhadap q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jari-jari kelengkungan lensa tunggal beraberasi sferis paling rendah untuk nilai n dan p tertentu [S-2], [S-6].</p>
  <h4>Poin bahasan</h4><p>Turunan parsial ∂C_s/∂q = 0; nilai q_opt = +0,71 untuk n = 1,5 dan objek di tak hingga; transisi ke bentuk meniskus pada n > 1,686 [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk optimum q_opt, indeks bias n, faktor posisi p.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q_{\text{opt}} = -\frac{2(n^2 - 1)}{n + 2}\,p$ [S-2], [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kaca N-BK7 (n_d = 1,51680) [S-5] dan objek jauh (p = -1): q_opt = +2(2,30068 - 1)/3,51680 = +0,7397. Untuk f = 100 mm, ini menghasilkan R_1 = +59,4 mm dan R_2 = -397,1 mm. Latihan: hitung q_opt untuk kaca n = 1,75 dan p = -1.</p>
  <h4>Batas Cakupan</h4><p>Hanya meminimalkan aberasi sferis; tidak menjamin koma maupun astigmatisme sama dengan nol.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa lensa plano-konveks (q = +1) sering dipakai sebagai alternatif praktis dari q_opt = 0,74.</p>
  </details>
  <details>
  <summary><h3>C. Orientasi Lensa Plano-Konveks untuk Berkas Kolimasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dampak dramatis membalik orientasi lensa plano-konveks terhadap pembagian sudut bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih orientasi pemasangan lensa plano-konveks yang meminimalkan sudut deviasi per permukaan [S-4], [S-6].</p>
  <h4>Poin bahasan</h4><p>Perbandingan q = +1 (sisi cembung menghadap berkas kolimasi) vs q = -1 (sisi datar menghadap berkas kolimasi); aturan praktis pembagian refraksi setara [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien s_L(q), rasio aberasi q=-1 terhadap q=+1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi q = ±1 dan p = -1 ke rumus Seidel sferis $s_L \propto [n^3 + (n+2)q^2 + (3n+2)(n-1)^2 - 4(n^2-1)q]$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 1,50, kurva s_L memberi rasio aberasi sferis (q = -1)/(q = +1) ≈ 4,0 kali lebih besar bila sisi datar menghadap berkas sejajar [S-4]. Latihan: verifikasi angka tersebut pada n = 1,51680 (N-BK7).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dua arah berlawanan jika objek berada di titik fokus (pengkolimasi): sisi datar harus menghadap sumber titik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan praktik pemasangan lensa di bangku optik yang diuji pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang sisi datar lensa plano-konveks menghadap berkas laser kolimasi sehingga aberasi melonjak 4 kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Pembengkokan untuk Menghilangkan Koma (Zero-Coma Lens)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan faktor bentuk minimum sferis (q_opt) terhadap faktor bentuk nol-koma (q_zc).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai q_zc untuk suatu indeks bias n dan faktor posisi p [S-6].</p>
  <h4>Poin bahasan</h4><p>Koefisien koma C_c(q, p); kondisi C_c = 0; kedekatan nilai q_zc dengan q_opt pada kaca crown n ≈ 1,5 [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor bentuk nol-koma q_zc, koefisien koma C_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q_{zc} = -\frac{(2n + 1)(n - 1)}{n + 1}\,p$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 1,51680 dan p = -1: q_zc = (4,0336 × 0,51680)/2,51680 = +0,828, sangat dekat dengan q_opt = +0,740 [S-5], [S-6]. Latihan: cari nilai indeks bias n saat q_opt = q_zc secara eksak.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghapus koma orde ketiga ketika pupil berada tepat di lensa tipis.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pembahasan kondisi sinus Abbe pada Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Pembengkokan Lensa Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lensa sferis tunggal tidak pernah mampu menghapus seluruh lima aberasi Seidel secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum batas fundamental derajat kebebasan (satu parameter q) untuk lima target koreksi [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Ketidakbergantungan jumlah Petzval terhadap q; konflik posisi stop untuk astigmatisme dan distorsi; alasan perancangan beralih ke asferis atau dublet [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat kebebasan DOF, residu aberasi sferis minimum W_040,min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah variabel (q) terhadap jumlah syarat (S_I = S_II = S_III = S_IV = S_V = 0) untuk menunjukkan sistem kelebihan kendala (overdetermined) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan pada bentuk terbaik q_opt = 0,74, lensa tunggal N-BK7 f = 100 mm, f/4 masih memiliki aberasi sferis residual besar yang melampaui batas difraksi λ/4. Latihan: sebutkan minimal dua cara menambah DOF tanpa mengubah f.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi numerik ray tracing multi-elemen komersial (di luar cakupan Buku 38).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi Bab 5 (asferis) dan Bab 13 (dublet).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Permukaan Asferis dan Pengaruh Konstanta Konik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara memodifikasi profil permukaan dari bola sempurna menjadi irisan kerucut atau polinomial asferis guna menekan aberasi sferis.</p>
  <details>
  <summary><h3>A. Persamaan Sagita Irisan Kerucut dan Konstanta Konik K</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter K untuk membedakan parabola, elips, hiperbola, dan bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman sagita z(r) suatu permukaan konik untuk jari-jari paraksial R tertentu [S-4].</p>
  <h4>Poin bahasan</h4><p>Klasifikasi K = 0 (bola), K = -1 (parabola), -1 < K < 0 (elips prolat), K < -1 (hiperbola), K > 0 (elips oblat) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sagita z (m), koordinat radial r (m), kelengkungan puncak c = 1/R (m^-1), konstanta konik K (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>$z(r) = \frac{c r^2}{1 + \sqrt{1 - (1 + K) c^2 r^2}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cermin R = 1000 mm dan r = 100 mm, sagita bola (K = 0) adalah 5,0126 mm, sedangkan parabola (K = -1) tepat 5,0000 mm; selisih kaca yang harus diasah adalah 12,6 μm. Latihan: hitung selisih sagita pada r = 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan suku polinomial asferis orde tinggi (A_4 r^4, A_6 r^6).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghapusan aberasi sferis cermin di subbab 5B.</p>
  </details>
  <details>
  <summary><h3>B. Cermin Parabola dan Koma Luar-Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan mutlak parabola untuk objek aksial jauh beserta harga yang dibayar di luar sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reduksi sferis ke nol pada K = -1 dan besaran koma sisa untuk bintang di luar sumbu [S-4].</p>
  <h4>Poin bahasan</h4><p>Fokus eksak sinar sejajar pada parabola; ketiadaan pembatalan koma orde ketiga; kemunculan koma sebanding sudut bidang ω dan 1/N^2 [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut medan ω (rad), f-number N, ukuran sudut koma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang sagital koma cermin parabola: $\text{Coma}_T = \frac{3 \omega}{16 N^2}$ (radian sudut citra) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Cermin parabola f/4 (N = 4) memiliki panjang koma tangensial ≈ 0,01172·ω; pada sudut medan ω = 0,5° (8,73 mrad), koma tangensial sebesar 0,102 mrad. Latihan: bandingkan dengan cermin f/8 pada sudut yang sama.</p>
  <h4>Batas Cakupan</h4><p>Analisis sistem Schmidt atau Ritchey-Chrétien dua cermin lengkap dibahas pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan analisis koma pada Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Lensa Asferis Tunggal dan Pemangkasan Aberasi Sferis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu permukaan asferis untuk mengimbangi aberasi sferis refraktif sebuah singlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan diameter disk kabur ketika konstanta konik K dioptimalkan pada muka depan lensa [S-1], [S-4].</p>
  <h4>Poin bahasan</h4><p>Polinomial asferis genap z(r) = z_conic(r) + A_4 r^4 + A_6 r^6; perbandingan kinerja singlet sferis vs asferis; kompromi koma luar-sumbu [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien deformasi asferis A_4 (m^-3), A_6 (m^-5), diameter disk blur d (μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih konstanta konik K atau koefisien A_4 agar turunan selisih lintasan optik pada seluruh bukaan nol terhadap fokus paraksial [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu singlet f ≈ 59,4 mm dengan bukaan lebar, menambahkan konstanta konik optimal K pada muka depan dapat memangkas diameter disk blur dari ratusan mikrometer menjadi di bawah 10 μm tanpa menggeser fokus paraksial. Latihan: jelaskan mengapa lensa asferis tetap memiliki aberasi kromatik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik manufaktur CNC/molding kaca asferis.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke pemakaian lensa hiperbolik dan kompromi biaya produksi.</p>
  </details>
  <details>
  <summary><h3>D. Kontribusi Orde Tinggi dan Aberasi Sferis Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kapan koreksi konik orde ketiga masih menyisakan residu orde kelima (W_060).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis profil muka gelombang berbentuk W ketika W_040 dan W_060 saling menyeimbangkan [S-4].</p>
  <h4>Poin bahasan</h4><p>Interaksi suku ρ^4 dan ρ^6; titik nol zona pada ρ ≈ 0,8–0,9; peningkatan sensitivitas pemusatan sumbu (centration tolerance) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien sferis sekunder W_060 (λ), rasio penyeimbangan W_040/W_060.</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(\rho) = W_{060}\rho^6 + W_{040}\rho^4 + W_{020}\rho^2$ dengan penyeimbangan Chebyshev untuk meminimalkan deviasi puncak [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bukaan sangat cepat (f/1,0), hanya menghilangkan W_040 menyisakan kesalahan fasa tepi yang menuntut suku A_4 dan A_6 sekaligus. Latihan: cari nilai ρ ekstrem dari fungsi ρ^6 - 1,5 ρ^4.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan analitis terbatas hingga orde keenam gelombang.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan anggaran toleransi di Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Konsekuensi Aberasi Kromatik dan Sensitivitas Kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Menilai apa yang tidak dapat diselesaikan oleh permukaan asferis pada cahaya polikromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur pengaruh kemiringan elemen (tilt) dan pergeseran sumbu (decenter) terhadap asferis kuat [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Independensi dispersi warna dari bentuk permukaan; kelahiran koma aksial saat elemen asferis bergeser; kebutuhan kaca dispersi rendah pada desain lebar [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran lateral decenter δx (μm), kemiringan tilt α (mrad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan OPL pada sumbu ketika pusat kelengkungan konik bergeser δx dari sumbu mekanis sistem [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pergeseran sumbu sebesar 50 μm pada lensa asferis cepat f/1,2 dapat menimbulkan koma aksial lebih besar daripada toleransi difraksi λ/4. Latihan: rangkum kapan asferis unggul dibanding dublet.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penyelarasan interferometrik otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan koma di Bab 6 dan aberasi kromatik di Bab 10.</p>
  </details>
  <details>
  <summary><h3>F. Pelat Korektor Schmidt dan Penyeimbangan Zona</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan prinsip elemen refraktif asferis tipis yang ditempatkan di pusat kelengkungan cermin sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pembatalan sferis dan astigmatisme dengan stop pada pelat korektor [S-4].</p>
  <h4>Poin bahasan</h4><p>Profil orde keempat tipis r^4 - k r_p^2 r^2; penempatan di pusat kelengkungan 2f untuk menghapus koma dan astigmatisme; sedikit aberasi kromatik dari pelat [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak stop z_s = 2f (m), profil ketebalan t(r), koefisien zona k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketebalan korektor $t(r) = t_0 + \frac{r^4 - k r_p^2 r^2}{4(n-1)R^3}$ dengan $k = 1,5$ (minimum blur kromatik) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menempatkan pelat di 2f dari cermin sferis, sinar miring hanya mengalami efek sferis serupa namun dengan bidang melengkung Petzval yang masih tersisa. Latihan: hitung tanda ketebalan relatif t(r) di tepi dibandingkan di r = 0,866 r_p.</p>
  <h4>Batas Cakupan</h4><p>Implementasi kamera Schmidt astronomi dibahas sebagai instrumen pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian koreksi sferis tunggal sebelum masuk ke koma di Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Koma dan Kondisi Sinus Abbe</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji aberasi monokromatik luar-sumbu yang tumbuh linear terhadap tinggi bidang dan kubik terhadap bukaan pupil, menghasilkan citra berbentuk komet.</p>
  <details>
  <summary><h3>A. Geometri Pembentukan Citra Komet</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana zona pupil konsentris berbeda memetakan citra ke perbesaran yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan geometri lingkaran koma (radius ρ^2 dan pusat bergeser 2ρ^2) dengan sudut kerucut 60° [S-4].</p>
  <h4>Poin bahasan</h4><p>Koma tangensial dan sagital; rasio panjang 3:1 antara koma tangensial dan sagital; orientasi ekor komet menuju atau menjauhi sumbu (koma positif vs negatif) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien koma W_131 (λ), koma tangensial C_T = 3·C_S (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\epsilon_y = -C_S(2 + \cos 2\theta)\rho^2 H, \quad \epsilon_x = -C_S(\sin 2\theta)\rho^2 H$ sehingga selubung membentuk sudut setengah 30° (sudut total 60°) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu titik luar-sumbu, lingkaran dari tepi pupil (ρ = 1) memiliki pusat pada y = 2C_S H dan radius C_S H, membentang dari C_S H hingga 3C_S H. Latihan: hitung posisi dan radius lingkaran untuk zona ρ = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat koma primer W_131; koma bidang tinggi W_331 tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perumusan kuantitatif kondisi sinus Abbe di subbab 6C.</p>
  </details>
  <details>
  <summary><h3>B. Kebergantungan Koma terhadap Medan dan Bukaan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis skalabilitas koma W_131 ∝ H ρ^3 dan ε ∝ H/N^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju pertumbuhan koma terhadap aberasi sferis ketika f-number atau sudut bidang berubah [S-4].</p>
  <h4>Poin bahasan</h4><p>Koma hilang tepat di sumbu (H = 0); variasi linear terhadap ω; variasi kuadrat terhadap kebalikan f-number [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi bidang ternormalisasi H, sudut medan ω (rad), f-number N = f/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koma transversal ε_coma ∝ H/N^2, sedangkan koma gelombang W_131 ∝ H/N^3 [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan bukaan dari f/2 ke f/4 mengecilkan panjang fisik koma menjadi 1/4 kali lipat (75% lebih kecil), lebih lambat dibandingkan penyusutan aberasi sferis transversal (1/8 kali). Latihan: bandingkan ε_coma saat sudut medan digandakan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem koaksial simetris tanpa kesalahan decenter.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan eksponen bukaan-medan dengan Bab 3 dan Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Sinus Abbe dan Sistem Aplanatik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat matematis bagi sistem optik agar bebas sferis sekaligus bebas koma di sekitar sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kondisi sinus Abbe untuk menguji sifat aplanatik suatu lensa atau objektif [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Hubungan n·y·sin u = n'·y'·sin u' (perbesaran konstan); bentuk khusus objek tak hingga h/sin u' = f = konstan; definisi aplanat [S-2], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut sinar ruang objek u dan citra u' (rad), tinggi sinar masuk h (m), jarak fokus ekuivalen f (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$n\,y\,\sin u = n'\,y'\,\sin u'$ (konjugat hingga) dan $\frac{h}{\sin u'} = f$ (konjugat tak hingga) [S-2], [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lensa f = 100 mm bebas sferis, sinar marginal pada h = 25 mm harus memenuhi sin u' = 0,25 (u' = 14,478°). Jika sinar aktual keluar pada u' = 14,60°, maka penyimpangan kondisi sinus Δ(h/sin u')/f = -0,83% menghasilkan koma signifikan. Latihan: hitung galat OSC untuk u' = 14,50°.</p>
  <h4>Batas Cakupan</h4><p>Aplanat hanya menghapus sferis dan koma; tidak otomatis menghapus astigmatisme maupun kelengkungan medan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat istilah anastigmat (Bab 7) dan tujuan objektif mikroskop (Buku 39).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Posisi Stop terhadap Koma (Stop Shift)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana menggeser aperture stop dapat menghapus koma bila aberasi sferis tidak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien koma hasil pergeseran stop menggunakan persamaan Seidel stop-shift [S-4].</p>
  <h4>Poin bahasan</h4><p>Hubungan S_II* = S_II + Q·S_I; koma dapat dimodifikasi lewat stop hanya jika S_I ≠ 0; kasus sistem aplanatik kebal terhadap geseran stop [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pergeseran stop Q = H_bar_shift / H_marg, koefisien sferis S_I dan koma S_II.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_{II}^* = S_{II} + \bar{Q}\,S_I$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah lensa memiliki S_I = +4,0 dan S_II = -2,0, menggeser stop sebesar Q = +0,5 tepat membatalkan koma (S_II* = 0) meskipun aberasi sferis tetap +4,0. Latihan: tentukan efek geseran stop jika S_I = 0.</p>
  <h4>Batas Cakupan</h4><p>Menggeser stop ikut mengubah astigmatisme dan distorsi (dibahas pada Bab 7 dan Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemanfaatan stop pada Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Pembatalan Koma pada Sistem Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip optik mengapa susunan lensa simetris di sekitar stop pusat secara alami bebas koma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pembatalan kontribusi koma ganjil antara kelompok lensa depan dan belakang pada perbesaran 1:1 [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Sifat antisimetri koma terhadap pembalikan sinar; kebebasan alami dari koma, distorsi, dan warna lateral pada perbesaran unit m = -1 [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbesaran lateral m = -1, simetri pupil depan dan belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa untuk dua setengah sistem identik mengapit stop pada m = -1, S_II,belakang = -S_II,depan sehingga total S_II = 0 [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Arsitektur dublet simetris digunakan sebagai prinsip dasar lensa reprografi 1:1 karena tiga aberasi ganjil (koma, distorsi, TCA) saling menghilangkan otomatis. Latihan: mengapa pembatalan ini tidak sempurna pada objek di tak hingga (m → 0)?</p>
  <h4>Batas Cakupan</h4><p>Hanya menghapus aberasi ganjil (koma, distorsi, lateral color); sferis dan Petzval tetap terjumlah.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 9 (distorsi) dan Bab 12 (warna lateral).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Astigmatisme Oblik dan Fokus Tangensial-Sagital</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji cacat luar-sumbu yang memisahkan fokus berkas sinar bidang meridional (tangensial) dari bidang tegak lurusnya (sagital).</p>
  <details>
  <summary><h3>A. Bidang Tangensial (Meridional) dan Bidang Sagital</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan dua bidang ortogonal yang mengatur pembentukan garis fokus astigmatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan orientasi fokus garis tangensial dan sagital untuk suatu titik objek luar-sumbu [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi bidang meridional (memuat sumbu optik dan sinar utama) serta bidang sagital (tegak lurus meridional memuat sinar utama); bentuk fokus garis saling tegak lurus [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak fokus tangensial z_T, sagital z_S, dan selisih astigmatis Δz_ast = z_T - z_S (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada permukaan astigmatis, sinar pada θ = 0, π (tangensial) fokus pada z_T, sedangkan sinar pada θ = ±π/2 (sagital) fokus pada z_S [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Objek berupa tanda '+' di sudut bingkai foto akan menampakkan garis radial tajam di fokus sagital dan garis melingkar (konsentris) tajam di fokus tangensial. Latihan: jelaskan ciri citra tepat di tengah antara z_T dan z_S.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari astigmatisme aksial kornea mata yang disebabkan oleh permukaan silindris tak simetris.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan kelengkungan medan pada Bab 8.</p>
  </details>
  <details>
  <summary><h3>B. Kebergantungan Kuadrat terhadap Medan (W_222 H^2 ρ^2 cos^2 θ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa astigmatisme meningkat jauh lebih cepat dibanding koma ketika sudut pandang melebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pembesaran celah astigmatis terhadap perubahan sudut medan ω dan f-number [S-4].</p>
  <h4>Poin bahasan</h4><p>Pola pertumbuhan H^2; garis fokus sepanjang proporsi H^2/N; pengaruh posisi lensa dan pupil [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien astigmatisme W_222 (λ), sudut medan ω (rad), f-number N.</p>
  <h4>Rumus &amp; prosedur</h4><p>$W_{\text{ast}} = W_{222}\,H^2\rho^2\cos^2\theta$, dengan selisih aksial $\Delta z_{\text{ast}} = z_T - z_S \propto H^2$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sudut medan digandakan dari 5° ke 10°, astigmatisme membesar 4 kali lipat (proporsional ω^2). Menutup bukaan dari f/2 ke f/4 mengecilkan panjang garis fokus sebesar setengahnya. Latihan: bandingkan laju pertumbuhan H antara koma dan astigmatisme.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat astigmatisme orde ketiga; astigmatisme medan tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian integral dari penentuan fokus medial di Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Rasio 3:1 Permukaan Tangensial, Sagital, dan Petzval</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan geometris universal antara ketiga permukaan medan lengkung pada sistem optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelengkungan permukaan tangensial (1/R_T) dan sagital (1/R_S) dari kelengkungan Petzval (1/R_P) dan astigmatisme [S-4].</p>
  <h4>Poin bahasan</h4><p>Permukaan sagital selalu terletak di antara Petzval dan tangensial dengan perbandingan jarak 1:3; sifat invariant posisi Petzval [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kelengkungan R_P, R_S, R_T, dan medial R_M (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{R_S} = \frac{1}{R_P} + \frac{2 a_s}{n'\omega^2}, \quad \frac{1}{R_T} = \frac{1}{R_P} + \frac{6 a_s}{n'\omega^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lensa tipis tunggal di udara dengan stop pada lensa dan indeks n = 1,5, diketahui 1/R_S = -(1 + n)/(nf) dan 1/R_T = -(1 + 3n)/(nf) [S-4]. Pada f = 100 mm, diperoleh R_S = -60,0 mm dan R_T = -27,3 mm. Latihan: verifikasi jarak dari R_P = -150,0 mm ke R_S dan R_T.</p>
  <h4>Batas Cakupan</h4><p>Rasio 3:1 eksak untuk astigmatisme orde ketiga saja.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan langsung dengan syarat medan datar anastigmat pada Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Lingkaran Kebingungan Terbaik (Medial Focus)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bidang fokus paling tajam saat astigmatisme hadir dengan meminimalkan eksentrisitas elips blur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi kelengkungan medial R_M sebagai rata-rata kelengkungan tangensial dan sagital [S-4].</p>
  <h4>Poin bahasan</h4><p>Rumus 1/R_M = (1/R_S + 1/R_T)/2; bentuk blur melingkar di antara garis fokus tangensial dan sagital [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kelengkungan medial R_M (m), diameter blur medial d_M (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{R_M} = \frac{1}{2}\left(\frac{1}{R_S} + \frac{1}{R_T}\right) = \frac{1}{R_P} + \frac{4 a_s}{n'\omega^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan angka subbab 7C (R_S = -60,0 mm, R_T = -27,3 mm), 1/R_M = 0,5(-1/60 - 1/27,3) = -0,02665 mm^-1 sehingga R_M ≈ -37,5 mm. Latihan: hitung nilai R_M jika astigmatisme dikoreksi menjadi nol.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan bidang datar (sensor digital) akan meninggalkan defokus residual di tepi medan sebesar h^2/(2R_M).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perancangan field flattener di Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Lensa Anastigmat dan Pergeseran Stop</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi penggabungan elemen positif-negatif dan penempatan stop untuk menghilangkan astigmatisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan syarat koreksi S_III = 0 untuk menghasilkan sistem anastigmat [S-1], [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi anastigmat (bebas sferis, koma, astigmatisme); ketergantungan stop shift S_III* = S_III + 2Q·S_II + Q^2·S_I [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter stop shift Q, jumlah Seidel astigmatisme S_III*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_{III}^* = S_{III} + 2\bar{Q}\,S_{II} + \bar{Q}^2\,S_I$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem yang memiliki S_I = 0 dan S_II = 0, menggeser stop tidak dapat mengubah astigmatisme sama sekali; dibutuhkan kombinasi elemen dengan daya positif dan negatif seperti pada triplet klasik. Latihan: hitung Q yang meminimalkan S_III* ketika S_I = +2, S_II = -4, S_III = +5.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain lensa kamera komersial anastigmat modern berada di luar cakupan Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis blur luar-sumbu sebelum membahas geometri kelengkungan di Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kelengkungan Medan dan Teorema Petzval</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa bahkan setelah astigmatisme dihapus, bidang citra terbaik suatu lensa tunggal tetap berupa permukaan lengkung paraboloida/sferis.</p>
  <details>
  <summary><h3>A. Definisi Kelengkungan Medan dan Permukaan Petzval</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep permukaan citra ideal ketika astigmatisme bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sagita deviasi bidang citra lengkung terhadap sensor datar pada tinggi citra h [S-4], [S-7].</p>
  <h4>Poin bahasan</h4><p>Beda antara kelengkungan medan dan blur sferis; konkavitas permukaan Petzval menghadap lensa positif; bentuk kuadratik W_220 H^2 ρ^2 [S-4], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari Petzval R_P (m), tinggi citra h (m), defokus tepi Δz_P (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta z_P \approx \frac{h^2}{2 R_P}$ dan untuk lensa tipis di udara $R_P = -n f$ [S-4], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa f = 100 mm dari N-BK7 (n_d = 1,51680) [S-5] memiliki R_P = -151,68 mm. Pada sudut medan 10° (h ≈ 17,6 mm), deviasi bidang Petzval sebesar 17,6^2 / (2 × 151,68) ≈ 1,02 mm. Latihan: hitung deviasi pada h = 21,6 mm (sudut sensor full-frame).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur defokus paraksial medan; interaksi dengan astigmatisme dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan jumlah Petzval di subbab 8B.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah Petzval (Petzval Sum) Lintas Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hukum penjumlahan permukaan Petzval yang tidak bergantung pada bentuk lensa maupun posisi stop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah Petzval total P untuk sistem refraksi multi-permukaan dan sistem cermin [S-4], [S-7].</p>
  <h4>Poin bahasan</h4><p>Sifat invariansi Petzval terhadap pembengkokan lensa dan pergeseran stop; kasus cermin cekung R_P = R/2 = f [S-4], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah Petzval P = 1/R_P (m^-1), jari-jari kelengkungan r_i (m), indeks n_i dan n_{i+1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P = \sum_i \frac{n_{i+1} - n_i}{r_i\,n_{i+1}\,n_i}$ atau untuk lensa tipis $P = \sum_j \frac{\phi_j}{n_j} = \sum_j \frac{1}{n_j f_j}$ [S-4], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua cermin atau satu cermin cekung dengan f = 500 mm (R = 1000 mm, n = 1, n' = -1), R_P = R/2 = 500 mm [S-4]. Latihan: hitung P untuk lensa bikonveks f = 80 mm dari kaca n = 1,62.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi astigmatisme terhadap fokus medial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri permukaan Bab 1 dengan kondisi perataan medan subbab 8C.</p>
  </details>
  <details>
  <summary><h3>C. Kondisi Petzval untuk Medan Datar (Flat Field)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat agar permukaan Petzval menjadi datar sempurna (P = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kondisi n_1 f_1 + n_2 f_2 = 0 pada pasangan lensa positif-negatif [S-7].</p>
  <h4>Poin bahasan</h4><p>Peran lensa negatif dalam mengimbangi Petzval positif; keunggulan memakai kaca indeks tinggi pada lensa positif dan indeks rendah pada lensa negatif [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya optik φ_1, φ_2 (dioptri), indeks bias n_1, n_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{n_1 f_1} + \frac{1}{n_2 f_2} = 0 \iff n_1 f_1 + n_2 f_2 = 0$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lensa positif memakai kaca crown indeks tinggi n_1 = 1,70 dan f_1 = +50 mm, maka agar medan datar dengan kaca negatif n_2 = 1,50 diperlukan f_2 = -56,7 mm; daya total menjadi positif karena pemisahan udara. Latihan: tunjukkan mengapa dublet tersemen tipis tak dapat sekaligus positif dan memenuhi P = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik optika pemisahan penuh triplet Cooke secara komprehensif.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perancangan lensa perata medan (field flattener) di subbab 8D.</p>
  </details>
  <details>
  <summary><h3>D. Lensa Perata Medan (Field Flattener)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penempatan elemen negatif lemah tepat di dekat bidang fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak fokus dan daya field flattener agar meminimalkan gangguan terhadap aberasi lain [S-7].</p>
  <h4>Poin bahasan</h4><p>Penempatan dekat citra (y_marginal kecil sehingga tidak merusak S_I dan akromasi); penerapan pada astrofotografi dan sensor datar [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak fokus flattener f_ff (m), jari-jari Petzval sistem awal R_P (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $f_{ff} \approx -\frac{R_P}{n_{ff}}$ untuk menetralkan jumlah Petzval sistem utama [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Teleskop dengan R_P = 500 mm membutuhkan field flattener kaca N-BK7 (n ≈ 1,52) dengan daya sekitar -1,52 / 0,50 = -3,04 dioptri (f_ff ≈ -328,9 mm) dekat bidang fokus. Latihan: jelaskan mengapa elemen ini hampir tidak mengubah panjang fokus efektif.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan elemen sangat dekat sensor dapat menonjolkan debu pada permukaan kaca.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pembahasan instrumen teleskop pada Buku 39.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Penghentian Bukaan dan Sensor Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi pasif memperbesar kedalaman fokus dengan pendekatan sensor melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kompromi antara reduksi defokus tepi via stopping down dan kehilangan intensitas cahaya [S-7].</p>
  <h4>Poin bahasan</h4><p>Iris mengecilkan diameter circle of confusion akibat Petzval namun tidak meluruskan bidang fokus; analogi retina mata manusia [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman fokus DOF ≈ 2 N c (m), diameter lingkaran kebingungan c (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas defokus diterima: $\frac{h^2}{2|R_P|} \le \text{DOF}/2 \approx N\,c$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_P = 150 mm dan sensor h = 15 mm (sagita 0,75 mm) dengan c = 30 μm, dibutuhkan bukaan f/25 untuk menyembunyikan kelengkungan medan secara murni via kedalaman fokus. Latihan: bandingkan waktu paparan f/25 terhadap f/4.</p>
  <h4>Batas Cakupan</h4><p>Difraksi mulai membatasi ketajaman pada bukaan f/25 (lihat Bab 16 dan 18).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan kelengkungan medan sebelum memasuki distorsi di Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Distorsi Barel dan Bantal Jarum serta Posisi Stop</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji satu-satunya aberasi Seidel yang tidak mengaburkan ketajaman titik citra, melainkan mengubah bentuk geometri persegi panjang menjadi melengkung.</p>
  <details>
  <summary><h3>A. Definisi Distorsi Persentase dan Hukum Kubik Medan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pergeseran radial tinggi citra relatif terhadap tinggi citra Gaussian ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase distorsi barel (negatif) dan bantal jarum (positif) [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Distorsi barel (perbesaran menurun di tepi) vs pincushion (perbesaran meningkat di tepi); pertumbuhan sebanding H^3 [S-2], [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi citra aktual h_aktual (m), tinggi ideal h_ideal (m), distorsi persentase D (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>$D(\%) = \frac{h_{\text{aktual}} - h_{\text{ideal}}}{h_{\text{ideal}}} \times 100\% \propto H^2$ (karena $\Delta h \propto H^3$) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika titik sudut ideal berada di h = 20,0 mm namun terpetakan di 19,4 mm, maka distorsi sebesar -3,0% (barel). Pada setengah tinggi h = 10,0 mm, persentase distorsi hanya -0,75% (turun faktor 4). Latihan: hitung posisi tepi jika D = +2,5% pada h_ideal = 16,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengaburkan ketajaman titik (PSF tetap stigmik); hanya memindahkan posisi pusat PSF.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan peta ke-5 aberasi Seidel sebelum beralih ke dispersi warna di Bab 10.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Posisi Aperture Stop terhadap Distorsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa stop di depan lensa menimbulkan barel dan stop di belakang menimbulkan pincushion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi tanda distorsi pada lensa positif dan negatif berdasarkan letak diafragma [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Pergeseran lintasan sinar utama (chief ray) melalui bagian pinggir lensa; hubungan stop-shift S_V*; titik nol distorsi di dalam kaca singlet tebal [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien distorsi S_V, jarak stop z_s (m), parameter stop-shift Q.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_V^* = S_V + \bar{Q}(3S_{III} + S_{IV}) + 3\bar{Q}^2 S_{II} + \bar{Q}^3 S_I$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lensa positif tipis dengan stop tepat di lensa, sinar utama melewati pusat optik sehingga distorsi orde ketiga nol; menggeser stop ke depan memaksa sinar tepi melewati zona pinggir belakang lensa sehingga terjadi distorsi barel. Latihan: tentukan tanda distorsi untuk lensa negatif dengan stop di depan.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan distorsi gelombang (wave/mustache distortion) pada lensa sudut sangat lebar.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pembahasan pupil pada Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Independensi Distorsi terhadap Penghentian Bukaan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa mengecilkan iris (f-number besar) sama sekali tidak mengubah distorsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa suku W_311 H^3 ρ cos θ hanya menggeser kemiringan wavefront secara linear terhadap pupil [S-4].</p>
  <h4>Poin bahasan</h4><p>Turunan ∂(W_311 H^3 ρ cos θ)/∂ρ tidak bergantung pada ρ; pergeseran seluruh bundel sinar secara seragam tanpa menyebarkan energi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Suku gelombang W_311 (λ), posisi sudut bidang ω (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\epsilon_y = -\frac{R_{xp}}{n' r_p} W_{311} H^3$ (independen terhadap diameter pupil r_p dan ρ) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Foto arsitektur yang melengkung barel pada f/2,8 akan memiliki persentase kelengkungan persis sama ketika dipotret ulang pada f/16. Latihan: bedakan sifat ini dengan perubahan blur sferis pada Bab 3B.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi geometris berbasis perangkat lunak (domain Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan aberasi kromatik lateral yang juga kebal terhadap stopping down (Bab 12).</p>
  </details>
  <details>
  <summary><h3>D. Pembatalan Distorsi pada Arsitektur Lensa Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan prinsip klasik lensa doublet/triplet simetris di sekitar diafragma pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pembatalan kontribusi S_V antara kelompok lensa depan dan belakang pada m = -1 [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Sifat ganjil S_V terhadap orientasi sinar; pemakaian pada lensa pemetaan, fotogrametri, dan lensa makro 1:1 [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbesaran lateral m, selisih koefisien S_V depan dan belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sistem simetris terhadap stop dengan m = -1, $S_{V,\text{total}} = S_{V,\text{depan}} + (-S_{V,\text{depan}}) = 0$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa reprografi simetris menghasilkan distorsi mendekati 0,0% pada rasio 1:1. Latihan: mengapa distorsi kecil mulai muncul saat objek dijauhkan ke tak hingga?</p>
  <h4>Batas Cakupan</h4><p>Koreksi sempurna hanya tepat pada satu perbesaran desain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat simetris koma dari Bab 6E.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Mustache dan Kombinasi Orde Ketiga-Kelima</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala distorsi kompleks ketika suku negatif dan positif saling berkompetisi sepanjang radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis fungsi Δh = k_3 H^3 + k_5 H^5 yang memiliki titik nol di luar sumbu [S-4].</p>
  <h4>Poin bahasan</h4><p>Bentuk gelombang (barel di tengah, pincushion di sudut atau sebaliknya); tantangan koreksi dibandingkan distorsi murni H^3 [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien distorsi orde ketiga k_3 dan kelima k_5.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{\Delta h}{h_{\text{ideal}}} = c_2 H^2 + c_4 H^4$, nol pada $H_0 = \sqrt{-c_2/c_4}$ bila tanda berlawanan [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c_2 = +2,0% dan c_4 = -3,2%, distorsi mencapai maksimum positif pada H = √(2/6,4) = 0,56 lalu kembali nol pada H = 0,79 dan negatif -1,2% di sudut (H = 1,0). Latihan: hitung titik nol untuk c_2 = -4,0% dan c_4 = +5,0%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan proyeksi fisheye (equidistant/stereographic).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok aberasi monokromatik Seidel dan membuka bagian kromatik di Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dispersi Optik, Garis Fraunhofer, dan Bilangan Abbe</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan penyebab fisik aberasi kromatik, yakni ketergantungan indeks bias material optik terhadap panjang gelombang cahaya.</p>
  <details>
  <summary><h3>A. Dispersi Normal dan Persamaan Cauchy serta Sellmeier</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan variasi indeks bias n(λ) di seluruh spektrum tampak dan inframerah dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks bias kaca optik pada panjang gelombang tertentu memakai persamaan Sellmeier [S-3], [S-5].</p>
  <h4>Poin bahasan</h4><p>Ciri dispersi normal (dn/dλ < 0); keterbatasan deret Cauchy; koefisien Sellmeier B_i dan C_i katalog SCHOTT [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang λ (μm), koefisien Sellmeier B_1..B_3 dan C_1..C_3 (μm^2), indeks bias n(λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>$n^2(\lambda) - 1 = \frac{B_1\lambda^2}{\lambda^2 - C_1} + \frac{B_2\lambda^2}{\lambda^2 - C_2} + \frac{B_3\lambda^2}{\lambda^2 - C_3}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kaca N-BK7 pada λ_d = 587,6 nm, n_d = 1,51680; pada λ_F = 486,1 nm (biru), n_F = 1,52238; sedangkan pada λ_g = 435,8 nm (ungu), n_g = 1,52668 [S-5]. Latihan: hitung selisih n_g - n_d.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk daerah transparansi di luar pita serapan resonansi UV dan IR jauh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis definisi bilangan Abbe di subbab 10C.</p>
  </details>
  <details>
  <summary><h3>B. Garis Spektrum Fraunhofer Standar (C, d, e, F, g)</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan panjang gelombang acuan dalam karakterisasi optik kaca komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi panjang gelombang dan unsur asal garis Fraunhofer yang digunakan untuk spektrum tampak [S-3], [S-5].</p>
  <h4>Poin bahasan</h4><p>Garis C (656,3 nm, Hα), d (587,6 nm, He), e (546,1 nm, Hg), F (486,1 nm, Hβ), F' (480,0 nm, Cd), C' (643,8 nm, Cd), g (435,8 nm, Hg) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks acuan n_C, n_d, n_F, n_e, dispersi utama n_F - n_C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dispersi utama: $\Delta n_{FC} = n_F - n_C$ (rentang 486,1 nm hingga 656,3 nm) [S-3], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada SCHOTT N-BK7, n_F - n_C = 0,008054 dan n_e = 1,51872 dengan n_F' - n_C' = 0,008110 [S-5]. Latihan: cari nilai perkiraan n_C dari data n_F dan n_F - n_C tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pita laser atau inframerah dekat memerlukan definisi rentang panjang gelombang tersendiri (mis. t-line 1014 nm).</p>
  <h4>Keterkaitan</h4><p>Dipakai konsisten dalam rumus dublet akromatik di Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Abbe (V-Number) dan Klasifikasi Kaca Crown-Flint</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter dispersi relatif kaca dan peta Abbe (diagram kaca).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Abbe V_d dan mengklasifikasikan kaca ke dalam kelompok crown atau flint [S-3], [S-5].</p>
  <h4>Poin bahasan</h4><p>Definisi V_d = (n_d - 1)/(n_F - n_C); batas konvensional crown (V_d > 50–55) vs flint (V_d < 50); pembacaan kode kaca 6-digit [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Abbe V_d dan V_e (tanpa satuan), kode kaca (tiga digit pertama n_d - 1, tiga digit berikutnya V_d).</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_d = \frac{n_d - 1}{n_F - n_C}, \quad V_e = \frac{n_e - 1}{n_{F'} - n_{C'}}$ [S-3], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk SCHOTT N-BK7 (kode 517642): V_d = (1,51680 - 1)/0,008054 = 64,17 (kaca crown borosilikat) [S-5]. Latihan: hitung V_d sebuah kaca flint dengan n_d = 1,6200 dan n_F - n_C = 0,01705.</p>
  <h4>Batas Cakupan</h4><p>Bilangan Abbe hanya mengukur kemiringan dispersi linear antara C dan F; tidak merinci kelengkungan dispersi parsial.</p>
  <h4>Keterkaitan</h4><p>Menjadi variabel utama perhitungan aberasi kromatik longitudinal (Bab 11) dan dublet (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan V_d dengan V_e atau mengira V_d besar berarti dispersi tinggi (padahal V_d besar = dispersi rendah).</p>
  </details>
  <details>
  <summary><h3>D. Dispersi Parsial Relatif (P_g,F)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kelengkungan kurva n(λ) di luar tren linear untuk memahami spektrum sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dispersi parsial relatif P_g,F dan deviasinya ΔP_g,F dari garis kaca normal [S-5].</p>
  <h4>Poin bahasan</h4><p>Definisi P_g,F = (n_g - n_F)/(n_F - n_C); pentingnya ΔP_g,F dalam koreksi tiga panjang gelombang (apokromat) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Dispersi parsial P_g,F, deviasi dispersi parsial ΔP_g,F (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{g,F} = \frac{n_g - n_F}{n_F - n_C}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N-BK7, n_g = 1,52668, n_F = 1,52238, n_F - n_C = 0,008054 sehingga P_g,F = (0,00430)/(0,008054) = 0,5339 (kaca normal) [S-5]. Latihan: jelaskan makna fisik jika dua kaca memiliki P_g,F identik namun V_d sangat berbeda.</p>
  <h4>Batas Cakupan</h4><p>Data presisi 5–6 angka di belakang koma wajib diambil dari katalog pabrikan resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat utama Bab 14 (spektrum sekunder) dan Bab 15 (apokromat).</p>
  </details>
  <details>
  <summary><h3>E. Ketidakbergantungan Kromatik terhadap Pembengkokan dan Asferis</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan mengapa teknik geometri lensa tunggal tidak dapat menghapus aberasi kromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dari persamaan pembuat lensa bahwa perubahan fokus Δf/f murni ditentukan oleh V_d material [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>Faktor geometri (1/R_1 - 1/R_2) saling meniadakan dalam rasio Δf/f; ketiadaan pengaruh konstanta konik K terhadap dispersi [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan fokus fraksional Δf/f, daya optik φ(λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{d\phi}{\phi} = \frac{dn}{n - 1} = \frac{1}{V_d} \implies \frac{\Delta f_{CF}}{f_d} \approx -\frac{1}{V_d}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah lensa N-BK7 f = 100 mm dari bikonveks ke plano-konveks atau menambahkan permukaan asferis sama sekali tidak mengubah selisih fokus merah-biru sebesar ≈ 1,56 mm. Latihan: mengapa kaca ber-V_d tinggi (seperti fluorit V_d ≈ 95) sangat berharga?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada lensa tipis murni refraktif; elemen optika difraktif (DOE) memiliki dispersi negatif efektif.</p>
  <h4>Keterkaitan</h4><p>Memotivasi penggabungan dua kaca berbeda pada Bab 13.</p>
  </details>
  <details>
  <summary><h3>F. Dispersi pada Elemen Cermin vs Elemen Refraktif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keuntungan mutlak optika reflektif dalam hal ketiadaan aberasi kromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hukum pemantulan θ_i = θ_r tidak bergantung pada panjang gelombang cahaya [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Ketiadaan dispersi material pada cermin permukaan depan; sumber kromatik minor pada lensa pelapis/korrektor atau cermin belakang [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut pantul θ_r, panjang fokus cermin f = R/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena indeks medium pemantulan tetap sama (n_1 = n_2), df/dλ = 0 untuk cermin depan di seluruh spektrum UV hingga IR.</p>
  <h4>Contoh &amp; latihan</h4><p>Teleskop reflektor Newtonian bebas warna primer sehingga dapat mengobservasi UV hingga inframerah tanpa penggantian lensa. Latihan: mengapa cermin rias rumah (pelapis perak di belakang kaca) masih menghasilkan sedikit bayangan pelangi tipis?</p>
  <h4>Batas Cakupan</h4><p>Pelapis dielektrik reflektif dapat memicu pergeseran fasa kromatik minor pada pulsa femtosecond.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan penting terhadap sistem refraktif di Bab 11–13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aberasi Kromatik Longitudinal (Aksial)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi pergeseran posisi fokus sepanjang sumbu optik antara panjang gelombang biru (F) dan merah (C).</p>
  <details>
  <summary><h3>A. Rumus Fokus Aksial terhadap Bilangan Abbe</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selisih jarak fokus s'_C - s'_F bagi lensa tipis tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar aberasi kromatik longitudinal (LCA) untuk setiap lensa positif maupun negatif [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>Posisi fokus biru F selalu lebih dekat ke lensa dibandingkan merah C untuk kedua jenis lensa; besaran tipikal 1,5%–3% dari fokus pada kaca V_d = 30–70 [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>LCA = f_C - f_F (m), jarak fokus rata-rata f_d (m), bilangan Abbe V_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{LCA} = f_C - f_F \approx \frac{f_d}{V_d}$ (untuk objek di tak hingga) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa tunggal N-BK7 (V_d = 64,17) dengan f_d = 200 mm memiliki LCA = 200 / 64,17 = 3,12 mm antara sinar merah C dan biru F [S-3], [S-5]. Latihan: hitung LCA jika kaca diganti flint V_d = 36,0.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku tepat untuk lensa tipis di udara dengan objek di tak hingga.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perhitungan diameter blur kromatik transversal akibat defokus di subbab 11B.</p>
  </details>
  <details>
  <summary><h3>B. Diameter Blur Kromatik Aksial pada Fokus Tengah</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi selisih fokus aksial Δf menjadi ukuran fisik lingkaran kabur warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter disk blur kromatik pada posisi fokus kuning-hijau terbaik [S-3].</p>
  <h4>Poin bahasan</h4><p>Proporsionalitas diameter blur terhadap diameter bukaan lensa D dan 1/V_d; independensi terhadap jarak fokus untuk D tetap [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter blur d_ch (m), diameter bukaan D (m), f-number N = f/D.</p>
  <h4>Rumus &amp; prosedur</h4><p>$d_{ch} \approx \frac{D}{2 V_d} = \frac{f_d}{2 N V_d}$ (pada fokus tengah di antara F dan C) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lensa N-BK7 D = 50 mm (f = 200 mm, f/4, V_d = 64,17), diameter lingkaran kabur kromatik pada fokus d adalah 50 / (2 × 64,17) = 0,390 mm (390 μm) [S-3], [S-5]. Latihan: hitung d_ch jika bukaan dipersempit ke f/8 (D = 25 mm).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan faktor sensitivitas fotopik mata manusia (puncak di ≈ 555 nm).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis mengapa objektif teleskop refraktor lensa tunggal harus memiliki rasio f/D sangat besar.</p>
  </details>
  <details>
  <summary><h3>C. Efek Penghentian Bukaan (Stopping Down) terhadap LCA</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku jarak fokus Δf (tetap) terhadap diameter blur warna (mengecil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan kedalaman fokus yang membesar cukup untuk menyamarkan aberasi kromatik aksial [S-7].</p>
  <h4>Poin bahasan</h4><p>Posisi fokus biru dan merah tidak berubah saat diafragma ditutup; peningkatan kedalaman fokus DOF menyembunyikan halo warna [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas defokus warna vs kedalaman fokus DOF.</p>
  <h4>Rumus &amp; prosedur</h4><p>LCA tetap $f_d/V_d$, sedangkan rasio terhadap kedalaman fokus $\text{LCA}/\text{DOF} \propto 1/N^2$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Menutup diafragma dari f/2 ke f/4 memangkas diameter blur kromatik menjadi setengahnya dan memperpanjang DOF 4 kali lipat sehingga halo ungu/hijau berkurang tajam. Latihan: bandingkan efek ini dengan TCA pada Bab 12.</p>
  <h4>Batas Cakupan</h4><p>Hanya membantu meredam gejala; tidak menghilangkan ketidaksejajaran fokus warna sebenarnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan penting terhadap TCA yang kebal stopping down di Bab 12.</p>
  </details>
  <details>
  <summary><h3>D. Gejala Halo Warna (Bokeh Fringing) pada Citra Digital</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda LCA dengan munculnya tepi ungu di depan fokus dan hijau di belakang fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis keberadaan aberasi kromatik aksial pada objek berkontras tinggi di luar bidang fokus [S-7].</p>
  <h4>Poin bahasan</h4><p>Warna halo pada sisi depan dan belakang bidang fokus; kesulitan penghapusan pasca-pemrosesan dibandingkan TCA [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kanal warna R, G, B pada sensor Bayer; rasio pergeseran defokus per kanal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kanal hijau G berada di fokus (Δz_G = 0), kanal merah R dan biru B memiliki defokus berlawanan tanda sehingga blur tidak dapat disejajarkan dengan skala radial sederhana [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada foto dengan lensa cepat f/1,4, bayangan tepi cabang pohon di depan bidang fokus tampak kehijauan sedangkan di belakang tampak keunguan (magenta). Latihan: mengapa hal ini lebih sulit dikoreksi secara perangkat lunak dibanding TCA?</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan digital pasca-tangkapan tidak menjadi topik utama Buku 38.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman sensor warna pada Bab 12 dan instrumen kamera di Buku 39.</p>
  </details>
  <details>
  <summary><h3>E. Aberasi Kromatik Aksial untuk Konjugat Hingga</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus LCA ketika jarak objek s_o berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran posisi citra s'_C - s'_F pada perbesaran lateral m ≠ 0 [S-3].</p>
  <h4>Poin bahasan</h4><p>Penurunan dari diferensiasi persamaan lensa tipis 1/s' - 1/s = 1/f; faktor (1 - m)^2 [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak objek s_o (m), jarak citra s_i (m), perbesaran m = -s_i/s_o.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta s' = s'_C - s'_F \approx \frac{s_i^2}{f_d V_d} = \frac{f_d(1 - m)^2}{V_d}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pencitraan 1:1 (m = -1, s_i = 2f_d), pergeseran fokus aksial melonjak menjadi 4 f_d / V_d (empat kali lipat dibandingkan objek di tak hingga). Latihan: hitung Δs' untuk lensa N-BK7 f = 100 mm pada m = -0,5.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan objek bersifat akromatik dan tidak bergeser.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam evaluasi sistem proyeksi dan relay optik.</p>
  </details>
  <details>
  <summary><h3>F. Sferokromatisitas (Variasi Aberasi Sferis terhadap Warna)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kopling antara aberasi sferis orde ketiga dan panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa dublet yang bebas LCA paraksial masih dapat mengalami sferis berbeda pada biru dan merah [S-4].</p>
  <h4>Poin bahasan</h4><p>Overcorrected spherical di warna biru vs undercorrected di warna merah; kompromi penyeimbangan zona 0,707 bukaan [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih sferis ΔLSA_FC = LSA(F) - LSA(C) (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva LSA(ρ) terpisah untuk garis C, d, dan F guna memastikan ketiga kurva berpotongan rapat pada zona optimum [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dublet akromatik yang disetel nol untuk warna kuning d di zona 0,7 sering kali masih memiliki sedikit overcorrection pada biru F dan undercorrection pada merah C. Latihan: sebutkan dampak sferokromatisitas pada uji bintang (star test) Bab 19.</p>
  <h4>Batas Cakupan</h4><p>Analisis penuh sferokromatisitas membutuhkan ray tracing komputer di luar rumus lensa tipis.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keterbatasan dublet akromatik pada Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aberasi Kromatik Transversal (Lateral)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji cacat perbedaan perbesaran citra antar panjang gelombang pada objek di luar sumbu optik.</p>
  <details>
  <summary><h3>A. Perbedaan Perbesaran Lateral dan Tinggi Citra</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan aberasi kromatik lateral (TCA) sebagai pergeseran radial titik fokus warna pada bidang citra yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar TCA dari selisih tinggi sinar utama (chief ray) warna biru dan merah [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>Gejala pelangi radial di sudut bingkai foto; pertumbuhan linear terhadap tinggi bidang h; ketiadaan TCA tepat di sumbu optik [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>TCA = h_F - h_C (m), tinggi citra rata-rata h (m), perbedaan perbesaran relatif Δm/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{TCA} = h_F - h_C = \frac{\Delta m}{m}\,h$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah titik tepi ideal berada di h = 20,0 mm dan citra biru 0,15% lebih besar dari merah, maka TCA = 30 μm (sekitar 5–6 piksel pada sensor kamera dengan ukuran piksel 5–6 μm). Latihan: hitung TCA pada setengah tinggi bidang h = 10,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengaburkan citra di pusat bidang (H = 0).</p>
  <h4>Keterkaitan</h4><p>Melengkapi LCA dari Bab 11 sebagai pasangan dua aberasi kromatik primer.</p>
  </details>
  <details>
  <summary><h3>B. Peran Posisi Aperture Stop terhadap TCA</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa TCA merupakan aberasi sinar utama (chief ray aberration) yang sangat peka terhadap lokasi stop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan TCA saat stop digeser terhadap sebuah lensa tipis [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>TCA = 0 pada lensa tipis ketika stop berada tepat di lensa; kemunculan TCA segera setelah stop dipisahkan dari lensa [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak stop z_s (m), tinggi sinar utama y_c pada lensa (m), bilangan Abbe V_d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu lensa tipis berdaya φ dan stop terpisah sehingga sinar utama memotong lensa pada y_c: TCA proporsional terhadap y_c · φ / V_d [S-3], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem lensa tunggal dengan stop jauh di depan lensa, sinar utama biru dibiaskan lebih tajam daripada merah sehingga citra merah lebih tinggi dari biru di sudut medan. Latihan: mengapa dua lensa identik mengapit stop di tengah bebas TCA pada m = -1?</p>
  <h4>Batas Cakupan</h4><p>Lensa tebal selalu memiliki TCA minor walaupun stop berada dekat pusat elemen.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan lensa okuler Huygens/Ramsden pada subbab 12C.</p>
  </details>
  <details>
  <summary><h3>C. Dublet Akromatik Terpisah (Kondisi d = (f_1 + f_2)/2)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana dua lensa tipis dari kaca yang SAMA dapat menghilangkan TCA jika dipisahkan pada jarak tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menerapkan syarat jarak pemisahan optimum agar panjang fokus efektif independen terhadap indeks bias [S-3].</p>
  <h4>Poin bahasan</h4><p>Persamaan jarak fokus efektif 1/f_eff = 1/f_1 + 1/f_2 - d/(f_1 f_2); turunan d(1/f_eff)/dn = 0 menghasilkan d = (f_1 + f_2)/2 [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak fokus kedua lensa f_1, f_2 (m), jarak pisah udara d (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bebas TCA (dua lensa kaca sama): $d = \frac{f_1 + f_2}{2}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua lensa N-BK7 masing-masing f_1 = 60 mm dan f_2 = 20 mm yang dipisahkan sejauh d = (60 + 20)/2 = 40 mm memiliki panjang fokus efektif ekuivalen 30 mm yang bebas aberasi kromatik lateral [S-3]. Latihan: verifikasi df_eff/dn = 0 untuk f_1 = 50 mm, f_2 = 30 mm, d = 40 mm.</p>
  <h4>Batas Cakupan</h4><p>Meskipun TCA nol, kombinasi dua lensa kaca sama ini tetap tidak menghapus aberasi kromatik aksial (LCA)!</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep okuler Huygens dan Ramsden pada instrumen teleskop/mikroskop di Buku 39.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakberpengaruhannya terhadap Diameter Bukaan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan alasan fisis mengapa menutup diafragma tidak mengurangi lebar garis pelangi lateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan respons stopping down antara TCA dan LCA [S-7].</p>
  <h4>Poin bahasan</h4><p>TCA ditentukan oleh perbedaan arah sinar utama (chief ray) yang selalu melewati pusat stop berapa pun diameter bukaannya [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi sinar utama y_c, f-number N.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{TCA}$ independen terhadap f-number N, sama seperti sifat distorsi pada Bab 9C [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada foto tepi bingkai yang menampakkan pinggiran merah-sian selebar 25 μm di f/2, menutup bukaan ke f/11 tetap menghasilkan pergeseran warna 25 μm. Latihan: buat tabel perbandingan respons 7 aberasi primer terhadap f-number.</p>
  <h4>Batas Cakupan</h4><p>Pada bukaan sangat besar, TCA sering tertutupi oleh blur astigmatisme atau koma.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kontras konseptual terhadap Bab 11C.</p>
  </details>
  <details>
  <summary><h3>E. Alasan TCA Lebih Mudah Dikompensasi daripada LCA</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan koreksi optik dan koreksi geometris radial untuk warna lateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara TCA dan pembesaran radial kanal warna [S-7].</p>
  <h4>Poin bahasan</h4><p>Kesejajaran bidang fokus G, R, B tetap terjaga pada TCA; koreksi dengan penskalaan radial citra atau kelompok lensa simetris [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor skala radial s_R = h_G/h_R, s_B = h_G/h_B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penskalaan radial linier: $r'_{\lambda} = r_{\lambda} \cdot \frac{m_{\text{ref}}}{m_{\lambda}}$ menyatukan kembali tiga kanal warna tanpa mengorbankan ketajaman fokus [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika citra merah 0,20% lebih kecil dan citra biru 0,15% lebih besar dari hijau, penskalaan radial 1,0020× (R) dan 0,9985× (B) menyelaraskan tepi kontras. Latihan: sebutkan mengapa metode ini tidak bisa memperbaiki LCA.</p>
  <h4>Batas Cakupan</h4><p>Penskalaan digital hanya efektif pada sensor warna terpisah; tidak memperbaiki aberasi di okuler mata manusia.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian aberasi kromatik dasar sebelum masuk ke desain dublet di Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perancangan Dublet Akromatik Tersemen dan Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi klasik abad ke-18 yang menyatukan dua panjang gelombang (merah C dan biru F) ke satu titik fokus bersama.</p>
  <details>
  <summary><h3>A. Kondisi Akromatik Dublet Tipis Bersentuhan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pasangan persamaan simultan daya total dan pembatalan dispersi kromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fokus f_1 (kaca crown) dan f_2 (kaca flint) untuk target fokus efektif f tertentu [S-7].</p>
  <h4>Poin bahasan</h4><p>Dua syarat simultan: φ_1 + φ_2 = φ dan φ_1/V_1 + φ_2/V_2 = 0; alasan lensa positif harus memiliki V lebih besar (dispersi lebih rendah) [S-3], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya optik φ_1, φ_2 (dioptri), bilangan Abbe V_1, V_2, fokus total f (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{1}{f_1} + \frac{1}{f_2} = \frac{1}{f}, \qquad \frac{1}{f_1 V_1} + \frac{1}{f_2 V_2} = 0 \implies f_1 = f\frac{V_1 - V_2}{V_1},\; f_2 = f\frac{V_2 - V_1}{V_2}$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = +100 mm memakai crown N-BK7 (V_1 = 64,17) [S-5] dan flint (V_2 = 36,0): f_1 = 100 × (28,17/64,17) = +43,90 mm dan f_2 = 100 × (-28,17/36,0) = -78,25 mm. Cek: 1/43,90 - 1/78,25 = 0,01000 mm^-1 (f = 100 mm). Latihan: hitung f_1 dan f_2 bila f = +250 mm.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan lensa tipis bersentuhan; ketebalan nyata dan jarak udara memerlukan optimasi iteratif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung bilangan Abbe dari Bab 10C.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Pasangan Kaca Crown dan Flint</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh selisih bilangan Abbe (V_1 - V_2) terhadap kelengkungan permukaan lensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa selisih ΔV yang besar mengurangi kelengkungan internal dan aberasi sferis orde tinggi [S-3], [S-5].</p>
  <h4>Poin bahasan</h4><p>Rasio daya φ_1/φ = V_1/(V_1 - V_2); efek pemakaian ΔV terlalu sempit (daya positif dan negatif menjadi terlalu kuat dan curam) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih Abbe ΔV = V_1 - V_2, rasio daya penguatan |φ_1/φ|.</p>
  <h4>Rumus &amp; prosedur</h4><p>$|\phi_1/\phi| = \frac{V_1}{V_1 - V_2}$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ΔV = 28 (crown 64 vs flint 36), lensa crown memiliki daya 2,28× daya dublet. Jika ΔV hanya 10 (crown 64 vs flint 54), daya crown melonjak 6,4× sehingga permukaan sangat curam dan sarat aberasi sferis. Latihan: bandingkan rasio daya memakai kaca fluorit V_1 = 95 dan flint V_2 = 36.</p>
  <h4>Batas Cakupan</h4><p>Kaca ber-ΔV sangat besar kadang memiliki deviasi dispersi parsial ΔP_g,F yang tinggi.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan spektrum sekunder pada Bab 14.</p>
  </details>
  <details>
  <summary><h3>C. Dublet Tersemen (Cemented Doublet) vs Berjarak Udara</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan mekanis dan derajat kebebasan optik kedua arsitektur dublet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off antara pengurangan refleksi permukaan dan tambahan kelengkungan R_2 ≠ R_3 [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Syarat R_2 = R_3 pada dublet tersemen; kemudahan penyelarasan dan nol pantulan internal; tambahan satu derajat kebebasan pada dublet Fraunhofer/air-spaced [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari kelengkungan R_1, R_2, R_3, R_4 (m), jumlah derajat kebebasan DOF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dublet tersemen: 3 kelengkungan (R_1, R_2=R_3, R_4) untuk memenuhi f, akromasi, dan koreksi sferis/koma; dublet berjarak udara: 4 kelengkungan + spasi d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada objektif teleskop besar (D > 100 mm), perbedaan ekspansi termal kaca crown dan flint membuat semen optik rentan retak sehingga hampir selalu dipilih desain berjarak udara. Latihan: sebutkan dua keuntungan dublet tersemen untuk lensa laboratorium kecil D = 25 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik aplikasi dan pengeringan perekat UV optik.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan struktur objektif refraktor pada Buku 39.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Sferis dan Koma Serentak (Dublet Aplanatik)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembengkokan bersama (bending) kedua elemen untuk menghapus S_I dan S_II secara simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip desain dublet Fraunhofer yang bebas sferis sekaligus memenuhi kondisi sinus Abbe [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengaturan bentuk kaca crown dan flint untuk menyeimbangkan S_I positif dan negatif; pemenuhan kondisi S_I = 0 dan S_II = 0 pada panjang gelombang d [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor bentuk q_1 dan q_2, jumlah Seidel S_I dan S_II total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan sistem non-linear $S_I(q_1, q_2) = 0$ dan $S_{II}(q_1, q_2) = 0$ setelah f_1 dan f_2 terkunci oleh syarat akromatik [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dublet akromatik Fraunhofer standar, lensa crown bikonveks menghadap objek dan flint meniskus cekung di belakangnya sehingga kedua syarat aplanatik dapat dicapai bersamaan. Latihan: mengapa menukar orientasi dublet merusak koreksi sferis secara drastis?</p>
  <h4>Batas Cakupan</h4><p>Koma tetap nol hanya untuk sudut medan kecil; astigmatisme dan Petzval masih tersisa.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 4 (Coddington), Bab 6 (Abbe), dan Bab 13A.</p>
  </details>
  <details>
  <summary><h3>E. Dublet Akromatik dengan Pemisahan Udara (Dialyte)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kondisi akromatik ketika kedua elemen kaca berbeda dipisahkan sejauh jarak d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodifikasi syarat pembatalan kromatik aksial ketika jarak d tidak dapat diabaikan [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>Pengurangan ukuran lensa flint belakang karena tinggi sinar marginal mengecil; penghematan biaya kaca eksotis [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pisah d (m), daya φ_1, φ_2 (dioptri), fokus belakang (BFL).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya total: $\phi = \phi_1 + \phi_2 - d\phi_1\phi_2$, syarat akromatik aksial: $\frac{\phi_1}{V_1} + \frac{\phi_2}{V_2}\left(1 - d\phi_1\right)^2 = 0$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f_1 = 100 mm dan d = 50 mm, maka (1 - dφ_1)^2 = 0,25 sehingga elemen belakang hanya menyumbang 25% bobot kromatiknya dibandingkan saat bersentuhan. Latihan: hitung f_2 yang diperlukan jika V_1 = 64 dan V_2 = 36.</p>
  <h4>Batas Cakupan</h4><p>Meningkatkan sensitivitas toleransi kemiringan (tilt) antar kedua elemen.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan dublet ke keterbatasan spektrum sekunder di Bab 14.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Perhitungan Lengkap Dublet Tipis N-BK7 / F2</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur perhitungan analitis lengkap dari pemilihan kaca hingga verifikasi fokus tiga warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa fokus F dan C berimpit sambil mendeteksi sisa pergeseran fokus hijau d (spektrum sekunder) [S-5], [S-7].</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tentukan f_target; Langkah 2: hitung f_1, f_2 dari V_d; Langkah 3: hitung daya aktual pada λ_C, λ_d, λ_F menggunakan indeks katalog; Langkah 4: evaluasi Δf_sekunder [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya aktual φ(C), φ(d), φ(F), residu spektrum sekunder f_d - f_FC (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi $\phi(\lambda) = \frac{n_1(\lambda)-1}{n_{1,d}-1}\phi_1 + \frac{n_2(\lambda)-1}{n_{2,d}-1}\phi_2$ pada λ = C, d, dan F [S-3], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dublet N-BK7/F2 standar dengan f = 1000 mm, fokus merah C dan biru F disatukan tepat, tetapi cahaya kuning-hijau d tetap jatuh sekitar 0,55 mm lebih pendek dari fokus bersama C-F (sekitar f/1800). Latihan: bandingkan 0,55 mm ini terhadap LCA singlet N-BK7 sepanjang 15,6 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji sumbu optik paraksial tanpa sferokromatisitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kuantitatif langsung ke pembahasan spektrum sekunder di Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Spektrum Sekunder dan Kaca Dispersi Anomali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa dua warna yang dikoreksi pada dublet akromatik tetap menyisakan pergeseran fokus pada warna hijau dan ungu (spektrum sekunder).</p>
  <details>
  <summary><h3>A. Asal Fisik Spektrum Sekunder pada Dublet Standar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk kurva parabola fokus terhadap panjang gelombang setelah titik C dan F disatukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar defokus sisa antara garis d (587,6 nm) dan fokus bersama C-F [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>Perbedaan kelengkungan kurva dispersi relatif P_g,F antara crown dan flint normal; bentuk kurva fokus berbentuk huruf U [S-3], [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih dispersi parsial ΔP = P_1 - P_2, selisih Abbe ΔV = V_1 - V_2, spektrum sekunder Δf_sec (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{\Delta f_{\text{sec}}}{f} = -\frac{P_1 - P_2}{V_1 - V_2}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kaca normal dengan P_1 - P_2 ≈ 0,015 dan V_1 - V_2 ≈ 28, spektrum sekunder bernilai sekitar f/1867 (≈ 0,54 mm untuk f = 1000 mm). Latihan: bandingkan reduksi warna ini (sekitar 29× lebih baik) dibandingkan singlet N-BK7.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak bergantung pada tabel dispersi katalog masing-masing pasangan kaca.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hasil verifikasi dublet di Bab 13F.</p>
  </details>
  <details>
  <summary><h3>B. Peta P_g,F versus V_d dan Garis Kaca Normal</h3></summary>
  <p><strong>Catatan:</strong> Membaca grafik dispersi parsial terhadap bilangan Abbe untuk memilih material apokromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kaca yang menyimpang jauh dari garis kaca normal (ΔP_g,F besar) [S-5].</p>
  <h4>Poin bahasan</h4><p>Kaca normal pada garis lurus P_g,F(V_d); kaca anomali seperti ED/fluorit (ΔP_g,F positif besar) dan kaca short flint (ΔP_g,F negatif) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi dispersi parsial ΔP_g,F terhadap garis kaca normal SCHOTT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pasangan minim spektrum sekunder: $\frac{\Delta P}{\Delta V} \to 0$ (P_1 ≈ P_2 dengan V_1 ≠ V_2) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Kristal CaF_2 (fluorit) memiliki bilangan Abbe sangat tinggi (~95) dan deviasi ΔP_g,F positif besar sehingga jika dipasangkan dengan kaca flint pendek yang sesuai, ΔP mendekati nol. Latihan: jelaskan mengapa dua kaca pada garis normal miring tidak pernah dapat menghapus spektrum sekunder.</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan kaca anomali dibatasi oleh stabilitas kimia, biaya produksi, dan ketahanan termal.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan material pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Ambang Batas Difraksi terhadap Spektrum Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan sisa warna dublet akromatik masih tampak sebagai halo ungu (violet fringing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fokus minimum dublet akromatik untuk bukaan D tertentu agar memenuhi kriteria toleransi [S-4].</p>
  <h4>Poin bahasan</h4><p>Kriteria Conrady/Sidgwick klasik untuk refraktor akromatik (rasio f/D ≥ 0,12 × D_mm); perbandingan fokus λ/4 untuk warna ekstrem [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter bukaan D (mm), rasio fokus N = f/D, kedalaman fokus difraksi ±2λN^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar Δf_sec ≤ 2λN^2 pada λ = 550 nm: $\frac{f}{1800} \le 2\lambda N^2 \implies N \ge \frac{D_{\text{mm}}}{3600\cdot 5,5\times 10^{-4}} = \frac{D_{\text{mm}}}{1,98} \approx 0,505\,D_{\text{mm}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Objektif D = 100 mm dengan rasio f/5 (f = 500 mm) memiliki spektrum sekunder ≈ 0,28 mm, sepuluh kali lipat lebih besar daripada toleransi kedalaman fokus difraksi ±0,028 mm (550 nm). Latihan: hitung N minimum untuk D = 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Ambang ketajaman visual juga dipengaruhi oleh sensitivitas mata terhadap garis g (435,8 nm) yang rendah.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke kriteria Rayleigh pada Bab 18.</p>
  </details>
  <details>
  <summary><h3>D. Kaca ED (Extra-low Dispersion) dan Kristal Fluorit (CaF_2)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sifat optik dan mekanis kaca fluorofosfat sintetis terhadap kristal fluorit alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kompromi kinerja optik, koefisien ekspansi termal, dan kerentanan gores [S-5], [S-7].</p>
  <h4>Poin bahasan</h4><p>Karakteristik dispersi anomal rendah CaF_2 dan kaca seri FPL-51/FPL-53; kepekaan termal kristal fluorit [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien ekspansi termal α (K^-1), kekerasan Knoop, perubahan indeks termal dn/dT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai ΔP_g,F/|V_1 - V_2| antara pasangan N-BK7/F2 (standar) terhadap CaF_2/kaca pasangannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan satu elemen ED pada dublet mampu memangkas spektrum sekunder hingga 4–6 kali lipat sehingga objektif f/7 sudah tampak hampir bebas halo ungu. Latihan: sebutkan dua tantangan manufaktur pada kristal CaF_2.</p>
  <h4>Batas Cakupan</h4><p>Data komposisi hak milik pabrikan kaca spesifik berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan dublet ke triplet apokromatik di Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Elemen Optika Difraktif Hibrida (DOE)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sifat dispersi efektif negatif ekstrem dari kisi difraksi mikrostruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana satu permukaan difraktif tipis mengimbangi dispersi kaca refraktif tanpa kaca flint tebal [S-7].</p>
  <h4>Poin bahasan</h4><p>Bilangan Abbe efektif DOE (V_DOE ≈ -3,45 untuk rentang C-F); pengurangan berat dan jumlah elemen pada lensa telefoto modern [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Abbe efektif V_DOE = λ_d / (λ_F - λ_C).</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{DOE} = \frac{\lambda_d}{\lambda_F - \lambda_C} = \frac{587,6}{486,1 - 656,3} \approx -3,45$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Karena V_DOE bernilai negatif dan sangat kecil, daya difraktif yang sangat lemah (≈ 5% dari daya total) sudah cukup untuk menetralkan dispersi lensa positif N-BK7. Latihan: sebutkan kelemahan utama elemen difraktif terkait cahaya pantul/flare antar orde.</p>
  <h4>Batas Cakupan</h4><p>Teori efisiensi difraksi multi-orde tidak dibahas di sini (lihat Optika Fourier di Buku 40).</p>
  <h4>Keterkaitan</h4><p>Menutup kajian spektrum sekunder sebelum koreksi tiga warna di Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Koreksi Apokromatik dan Superakromatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi penggabungan tiga atau lebih elemen kaca untuk menyatukan tiga hingga empat panjang gelombang pada satu titik fokus bersama.</p>
  <details>
  <summary><h3>A. Definisi Resmi Apokromat (Tiga Warna & Sferis Dua Warna)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan istilah apokromat sejati terhadap istilah pemasaran lensa 'semi-APO'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tiga syarat ketat lensa apokromat menurut definisi klasik Abbe [S-7].</p>
  <h4>Poin bahasan</h4><p>Penyatuan tiga panjang gelombang (biasanya merah, hijau, biru) pada satu fokus; koreksi aberasi sferis pada dua panjang gelombang; koreksi koma [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang acuan λ_1 (merah), λ_2 (hijau), λ_3 (biru); deviasi sferokromatisitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penuhi secara simultan $\phi(\lambda_1) = \phi(\lambda_2) = \phi(\lambda_3)$ serta $S_I(\lambda_1) \approx S_I(\lambda_2) \approx 0$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada grafik fokus versus λ, lensa apokromat memperlihatkan kurva berbentuk huruf S miring (tiga kali memotong garis fokus nominal) dibandingkan kurva parabola U pada akromat. Latihan: bandingkan sketsa kurva fokus singlet, akromat, dan apokromat.</p>
  <h4>Batas Cakupan</h4><p>Sebagian lensa komersial memakai label 'APO' hanya karena memiliki satu elemen ED tanpa memenuhi koreksi sferis dua warna.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman definisi dari Bab 13 dan Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Persamaan Triplet Apokromatik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem tiga persamaan linear untuk tiga elemen kaca tipis bersentuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya masing-masing elemen φ_1, φ_2, φ_3 berdasarkan V_d dan dispersi parsial P_g,F [S-3], [S-7].</p>
  <h4>Poin bahasan</h4><p>Syarat daya total φ = φ_1 + φ_2 + φ_3; syarat dispersi utama Σ(φ_i/V_i) = 0; syarat dispersi parsial Σ(φ_i P_i/V_i) = 0 [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan matriks dispersi D_M, daya elemen φ_1, φ_2, φ_3 (dioptri).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\begin{pmatrix} 1 & 1 & 1 \\ 1/V_1 & 1/V_2 & 1/V_3 \\ P_1/V_1 & P_2/V_2 & P_3/V_3 \end{pmatrix} \begin{pmatrix} \phi_1 \\ \phi_2 \\ \phi_3 \end{pmatrix} = \begin{pmatrix} \phi \\ 0 \\ 0 \end{pmatrix}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila ketiga titik kaca (V_i, P_i) hampir segaris pada peta kaca, determinan matriks mendekati nol sehingga daya individu φ_1, φ_2, φ_3 meledak sangat besar dan tidak dapat dibuat. Latihan: jelaskan makna geometris luas segitiga ketiga kaca pada grafik P vs V.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan titik awal paraksial; optimasi ketebalan dan spasi udara dilakukan terpisah.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung parameter P_g,F yang diperkenalkan pada Bab 10D.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off Termal dan Waktu Pendinginan Triplet</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi konsekuensi praktis penambahan elemen ketiga kaca tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas pergeseran fokus terhadap suhu ruang dan gradien pendinginan kaca [S-5].</p>
  <h4>Poin bahasan</h4><p>Peningkatan massa dan waktu ekuilibrasi termal; kebutuhan penyangga opto-mekanik bebas tegangan agar tidak memicu astigmatisme termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta termo-optik γ = dn/dT / (n - 1) - α_g (K^-1), perubahan fokus Δf_T (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran fokus termal: $\Delta f_T = -f \cdot \gamma \cdot \Delta T$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perubahan suhu lingkungan ΔT = 20 °C, selisih laju kontraksi tabung aluminium terhadap sel kaca dapat menggeser posisi fokus dan memicu pinching jika ruang bebas cincin terlalu sempit. Latihan: mengapa triplet membutuhkan waktu adaptasi termal lebih lama daripada dublet?</p>
  <h4>Batas Cakupan</h4><p>Pemodelan elemen hingga termomekanis penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan praktis pada eksperimen kalibrasi Bab 19.</p>
  </details>
  <details>
  <summary><h3>D. Superakromat (Koreksi Empat Panjang Gelombang)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep Herzberger untuk memperluas akromasi hingga inframerah dekat (0,4–1,0 μm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat penggabungan empat kaca atau tiga kaca dengan indeks dispersi kuadratik khusus [S-7].</p>
  <h4>Poin bahasan</h4><p>Kurva fokus bergelombang empat titik potong; penerapan khusus pada instrumen multispektral dan satelit penginderaan jauh [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang spektrum lebar 400–1000 nm, panjang gelombang potong λ_1..λ_4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Memenuhi $\phi(\lambda_1) = \phi(\lambda_2) = \phi(\lambda_3) = \phi(\lambda_4)$ melalui kombinasi material yang meminimalkan suku orde tinggi kurva Herzberger [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Superakromat memungkinkan pengambilan citra UV dekat, tampak, dan inframerah dekat secara bersamaan tanpa perlu menggeser fokus mekanis. Latihan: bandingkan jumlah elemen minimum akromat, apokromat, dan superakromat.</p>
  <h4>Batas Cakupan</h4><p>Sangat jarang digunakan untuk fotografi konsumen karena biaya material dan kompleksitas toleransi.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian eskalasi koreksi kromatik.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi Kromatik pada Lensa Katadioptrik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan cermin bebas warna dengan elemen refraktif korektor lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa sistem cermin+korektor memiliki sisa warna jauh lebih kecil dari refraktor murni [S-4].</p>
  <h4>Poin bahasan</h4><p>Cermin utama menyumbang sebagian besar daya optik tanpa dispersi; korektor refraktif berdaya kecil sehingga Δf_ch sangat minim [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio daya refraktif terhadap daya total φ_ref / φ_total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $\Delta f_{ch} \propto \sum \phi_{\text{ref},i} / V_i$, mempertahankan φ_ref kecil otomatis menekan aberasi kromatik longitudinal ke dekat nol [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem Maksutov atau Schmidt, hampir 100% daya pemfokusan berasal dari cermin utama sehingga residu warna aksial jauh di bawah batas difraksi bahkan pada rasio f/2 hingga f/4. Latihan: mengapa lensa korektor tebal pada cermin datar berjarak masih menyisakan sedikit warna lateral?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi instrumen katadioptrik spesifik dibahas pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis antara Bab 10F (cermin) dan Bab 15 (koreksi warna).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengaruh Bukaan (Aperture Stop, f-Number, dan Pupil)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan pembahasan pada peran diafragma bukaan dalam mengendalikan geometri berkas sinar, iluminasi, dan pembagian porsi aberasi.</p>
  <details>
  <summary><h3>A. Aperture Stop, Pupil Masuk, dan Pupil Keluar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga elemen pengendali berkas cahaya pada sistem optik majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan letak dan ukuran pupil masuk serta pupil keluar dengan melacak bayangan aperture stop [S-1], [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi aperture stop fisik; pupil masuk sebagai citra stop dilihat dari sisi objek; pupil keluar dilihat dari sisi citra; perbedaan dengan field stop [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter pupil masuk D_ep (m), diameter pupil keluar D_xp (m), sudut bidang penuh FOV (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak citra stop melalui seluruh elemen di depannya untuk menemukan D_ep dan posisinya, dan elemen di belakangnya untuk D_xp [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lensa ganda dengan iris di antara dua kelompok lensa, posisi pupil keluar menentukan jarak mata (eye relief) dan sudut datang sinar utama pada sensor digital. Latihan: jelaskan mengapa field stop mengendalikan vignetting sudut bukan kecerahan pusat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem koaksial simetris; efek pencahayaan bidang tepi dibahas di subbab 16D.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi perumusan f-number efektif dan stop shift.</p>
  </details>
  <details>
  <summary><h3>B. f-Number, Bukaan Numerik (NA), dan Rasio Fokus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter ukuran bukaan untuk sistem objek jauh (f/#) dan sistem objek dekat (NA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi antara f-number tak hingga N, f-number kerja N_w, dan NA [S-1].</p>
  <h4>Poin bahasan</h4><p>Definisi N = f/D_ep; NA = n sin θ_max; hubungan N_w = N(1 - m) pada perbesaran hingga m [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>f-number N, f-number kerja N_w, bukaan numerik NA (tanpa satuan), indeks medium objek n.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{NA} = n \sin\theta_{\max}, \qquad N \approx \frac{1}{2\,\text{NA}}$ (di udara, pendekatan paraksial) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa f/2 di udara memiliki NA ≈ 0,25. Jika dipakai untuk pencitraan makro 1:1 (m = -1), maka f-number kerja melonjak menjadi N_w = 2 × (1 - (-1)) = f/4 sehingga intensitas turun 4 kali lipat. Latihan: hitung N jika NA = 0,40.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi NA sangat tinggi (NA > 0,9 dengan minyak imersi) menjadi bahasan mikroskop di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam rumus skala aberasi dan diameter disk Airy di Bab 18.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Laju Reduksi Ketujuh Aberasi saat Stopping Down</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hukum skala seluruh aberasi primer terhadap f-number dalam satu kerangka analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi dampak penghentian bukaan dari f/2 ke f/4 atau f/8 bagi ketujuh aberasi primer secara serentak [S-2], [S-4], [S-7].</p>
  <h4>Poin bahasan</h4><p>Sferis transversal (∝ 1/N^3), koma (∝ 1/N^2), astigmatisme dan Petzval/LCA blur (∝ 1/N), distorsi dan TCA (independen N) [S-4], [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen bukaan b pada diameter blur ∝ N^-b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun hukum skala: $d_{\text{sferis}} \propto N^{-3},\; d_{\text{koma}} \propto N^{-2},\; d_{\text{ast, Petzval, LCA}} \propto N^{-1},\; d_{\text{dist, TCA}} \propto N^0$ [S-4], [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat N digandakan (mis. f/2 ke f/4), blur sferis turun 87,5%, koma turun 75%, astigmatisme dan blur kromatik aksial turun 50%, sedangkan distorsi dan TCA tidak berubah (0%). Latihan: tentukan f-number agar sferis turun 98% dibanding f/2.</p>
  <h4>Batas Cakupan</h4><p>Penurunan blur geometris akan berhenti membaik setelah bersilangan dengan batas difraksi (lihat subbab 16E).</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan Bab 3, 6, 7, 8, 9, 11, dan 12.</p>
  </details>
  <details>
  <summary><h3>D. Vignetting Geometris dan Hukum cos^4 θ</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemotongan sebagian berkas sinar tepi oleh cincin mekanis lensa pada sudut medan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan iluminasi relatif di tepi bidang akibat efek sudut dan vignetting [S-1].</p>
  <h4>Poin bahasan</h4><p>Iluminasi tepi alami cos^4 θ; efek mata kucing (cat's eye) pemotongan sinar marginal yang kadang sengaja dipakai membuang koma terburuk [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut medan ω (rad), rasio iluminasi E(ω)/E(0).</p>
  <h4>Rumus &amp; prosedur</h4><p>$E(\omega) = E(0) \cos^4\omega$ (tanpa vignetting mekanis tambahan) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sudut setengah medan ω = 30° (sudut penuh 60°), cos(30°) = 0,866 sehingga iluminasi tepi alami turun menjadi (0,866)^4 = 0,5625 (56,25% dari pusat, hampir -1 stop). Latihan: hitung penurunan iluminasi pada ω = 20°.</p>
  <h4>Batas Cakupan</h4><p>Lensa telefoto/retrofokus modern memodifikasi rasio pupil sehingga deviasi sedikit dari cos^4 θ.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dampak batas bukaan terhadap performa sudut bidang di Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Titik Optimum (Sweet Spot) Antara Aberasi dan Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menemukan f-number yang meminimalkan ukuran total PSF dengan menimbang penurunan aberasi vs pelebaran difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bukaan optimum ketika diameter disk Airy setara dengan diameter blur aberasi geometris [S-4].</p>
  <h4>Poin bahasan</h4><p>Airy disk diameter d_Airy = 2,44 λ N; kenaikan linear terhadap N vs penurunan geometris 1/N^3; fenomena difraksi mulai mendominasi di atas f/8–f/16 [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter disk Airy d_Airy (m), panjang gelombang λ (m), f-number optimum N_opt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi kuadratur total: $d_{\text{tot}}(N) \approx \sqrt{\left(\frac{C}{N^3}\right)^2 + \left(2,44\lambda N\right)^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 550 nm, d_Airy = 1,342 × N (μm): di f/4 hanya 5,37 μm, di f/8 menjadi 10,74 μm, di f/16 mencapai 21,5 μm. Jika sebuah lensa masih memiliki blur sferis 8 μm di f/4, titik ketajaman terbaik biasanya tercapai sekitar f/5,6 hingga f/8. Latihan: turunkan persamaan N_opt dari d(d_tot)/dN = 0.</p>
  <h4>Batas Cakupan</h4><p>Teori fungsi transfer modulasi (MTF) penuh berada dalam ranah Optika Fourier di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke kriteria Rayleigh dan Maréchal di Bab 18.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Stop Shift terhadap Simetri Aberasi Orde Ketiga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum persamaan transformasi lengkap untuk S_I hingga S_V ketika stop digeser sepanjang sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi aberasi mana yang berubah dan mana yang tetap kebal saat stop dipindah [S-4].</p>
  <h4>Poin bahasan</h4><p>Invariansi S_I (sferis) dan S_IV (Petzval) terhadap posisi stop; keteraturan kaskade stop shift dari S_I ke S_II, S_III, dan S_V [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter stop shift Q, koefisien Seidel sebelum (S_k) dan sesudah (S_k*) pergeseran.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_I^* = S_I,\quad S_{II}^* = S_{II} + \bar{Q}S_I,\quad S_{IV}^* = S_{IV}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila suatu sistem sudah memiliki S_I = 0 dan S_II = 0, maka S_III dan S_IV tidak berubah akibat geseran stop, tetapi S_V tetap berubah sebesar Q·S_IV sehingga distorsi masih bisa diatur! Latihan: tulis rangkuman perubahan kelima suku Seidel saat stop dipindah.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sistem orde ketiga sebelum vignetting mekanis muncul.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada desain penyeimbangan anggaran aberasi di Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Anggaran Aberasi pada Sistem Lensa Ganda Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesiskan seluruh teori monokromatik dan kromatik ke dalam alur kerja penentuan anggaran toleransi pada sistem optik sederhana.</p>
  <details>
  <summary><h3>A. Alur Kerja Penyeimbangan Aberasi Multi-Objektif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan prioritas ketika mengoreksi tujuh aberasi primer secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana optimasi sistematis mulai dari fokus paraksial, kromatik, sferis, koma, hingga medan datar [S-4].</p>
  <h4>Poin bahasan</h4><p>Urutan kerja: spesifikasi fokus/f# -> pemilihan kaca (LCA) -> pembengkokan elemen (S_I, S_II) -> spasi/stop (S_III, S_V) -> balancing defokus [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor bobot kinerja, target toleransi RMS (λ) dan distorsi (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun fungsi merit sederhana $M = \sum w_k (A_k - A_{k,\text{target}})^2$ sebagai dasar evaluasi kuantitatif keseimbangan [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada objektif teleskop sudut sempit (medan < 1°), bobot S_I, S_II, dan LCA diberi prioritas tertinggi, sementara kelengkungan medan dan distorsi bisa diabaikan. Latihan: buat urutan prioritas bobot untuk lensa pemetaan fotogrametri.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengoperasian perangkat lunak komersial tertentu seperti Zemax atau Code V.</p>
  <h4>Keterkaitan</h4><p>Menerapkan semua prinsip Bab 3 sampai Bab 16 dalam satu kerangka desain.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Konseptual: Lensa Lanskap Meniskus dengan Stop Depan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lensa tunggal klasik dengan posisi stop optimal untuk memperluas sudut pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa menempatkan stop di depan lensa meniskus dapat meratakan medan astigmatis [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengorbanan distorsi barel kecil demi menghilangkan astigmatisme tepi; batas bukaan kerja sekitar f/8 hingga f/11.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak stop z_s, sudut medan efektif, f-number kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan stop shift untuk menyetel $S_{III}^* = -\frac{1}{2} S_{IV}$ sehingga permukaan tangensial dan sagital mengapit bidang datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan sedikit distorsi barel dan f/11, satu lensa meniskus tunggal mampu menghasilkan citra cukup tajam hingga sudut medan ±20°. Latihan: bandingkan jumlah elemen dan biaya terhadap dublet.</p>
  <h4>Batas Cakupan</h4><p>Tetap menyimpan aberasi kromatik longitudinal karena hanya memakai satu jenis kaca.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh nyata penggunaan persamaan stop-shift Bab 16F.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Kerja Triplet Cooke Sebagai Solusi Minimum Anastigmat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa tiga elemen lensa terpisah merupakan jumlah minimum untuk mengoreksi seluruh tujuh aberasi primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung derajat kebebasan (6 jari-jari + 2 spasi udara) untuk mengendalikan 7 aberasi primer plus panjang fokus [S-2], [S-4].</p>
  <h4>Poin bahasan</h4><p>Arsitektur positif-negatif-positif (crown-flint-crown) dengan stop di dekat elemen negatif tengah; pemenuhan kondisi Petzval mendekati nol [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parameter geometri (8 parameter) vs syarat Seidel + kromatik + fokus (8 syarat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian derajat kebebasan: 6 kelengkungan R_1..R_6 + 2 jarak pisah udara d_1, d_2 = 8 parameter untuk 8 kendala utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menempatkan kaca flint negatif kuat di tengah, daya positif terbagi ke dua kaca crown sehingga Petzval dan kromatik aksial keduanya dapat dinetralkan bersamaan. Latihan: mengapa triplet masih menyisakan sedikit spektrum sekunder?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian ray tracing optimasi penuh triplet Cooke atau turunannya (Tessar).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan puncak kapasitas koreksi sistem lensa dasar sebelum ranah komersial.</p>
  </details>
  <details>
  <summary><h3>D. Penjumlahan Galat Muka Gelombang (RSS Budget)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kontribusi sisa berbagai aberasi dan kesalahan manufaktur dalam satu anggaran galat total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat RMS total sistem memakai penjumlahan akar jumlah kuadrat (RSS) [S-4].</p>
  <h4>Poin bahasan</h4><p>Sumber galat independen: desain nominal, ketidaksempurnaan pemolesan permukaan, kesalahan ketebalan, decenter, dan gradien termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat RMS komponen ω_i (λ), galat RMS total ω_tot (λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\omega_{\text{tot}} = \sqrt{\sum_{i=1}^{m} \omega_i^2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika galat desain 0,035 λ, galat pemolesan 0,040 λ, kesalahan pemasangan/decenter 0,030 λ, dan efek termal 0,025 λ, maka ω_tot = √(0,001225 + 0,0016 + 0,0009 + 0,000625) = 0,066 λ (di bawah ambang batas difraksi Maréchal 0,071 λ). Latihan: berapa galat maksimum satu komponen baru agar ω_tot ≤ 0,071 λ?</p>
  <h4>Batas Cakupan</h4><p>Asumsi RSS hanya sah jika sumber-sumber galat bersifat tak berkorelasi secara statistik.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke batas toleransi Maréchal di Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sensitivitas Toleransi Permukaan dan Kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Menilai parameter manufaktur mana yang paling berisiko merusak kinerja optik ketika meleset dari nilai nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi elemen berdaya kuat atau permukaan berjari-jari curam sebagai titik sensitivitas kritis [S-4].</p>
  <h4>Poin bahasan</h4><p>Toleransi ketidakrataan permukaan (fringe/λ), wedge kaca, pergeseran lateral decenter, dan kemiringan tilt.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas ∂ω/∂x_i (λ/μm atau λ/mrad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan biaya manufaktur dan pengetatan toleransi pada parameter dengan nilai |∂ω/∂x_i| terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dublet terpisah udara dengan ruang tipis, kemiringan elemen depan sebesar 1 menit busur sering kali menyebabkan koma aksial yang jauh lebih parah dibandingkan kesalahan jarak spasi sebesar 50 μm. Latihan: sebutkan strategi mengurangi sensitivitas tilt pada dudukan lensa.</p>
  <h4>Batas Cakupan</h4><p>Protokol pengujian metrologi interferometriknya dijelaskan pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju standar kualitas citra di Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kriteria Kualitas Citra: Rayleigh, Maréchal, dan Strehl</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metrik optika gelombang standar untuk menilai apakah sisa aberasi suatu sistem dapat dianggap 'terbatas difraksi' (diffraction-limited).</p>
  <details>
  <summary><h3>A. Kriteria Seperempat Gelombang Rayleigh (P-V ≤ λ/4)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tolok ukur klasik puncak-ke-lembah (Peak-to-Valley) muka gelombang terhadap bola referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria P-V ≤ λ/4 untuk mengevaluasi aberasi sferis dan defokus [S-4].</p>
  <h4>Poin bahasan</h4><p>Asal historis kriteria Rayleigh pada teleskop bintang; keterbatasan P-V karena sensitif terhadap cacat lokal kecil; kecukupan untuk aberasi halus orde rendah [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat muka gelombang puncak-ke-lembah P-V (λ), intensitas puncak PSF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria Rayleigh: $W_{PV} = W_{\max} - W_{\min} \le \frac{\lambda}{4}$ (setara Strehl ≈ 0,80 untuk aberasi sferis terfokus optimal) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 550 nm, toleransi P-V seperempat gelombang adalah 137,5 nm. Untuk defokus murni, batas ini setara pergeseran aksial Δz = ±2λN^2 (±0,0176 mm pada f/4). Latihan: hitung toleransi Δz pada f/8.</p>
  <h4>Batas Cakupan</h4><p>P-V tidak menggambarkan proporsi luas pupil yang mengalami cacat sehingga RMS lebih andal untuk permukaan nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman beda lintasan optik dari Bab 2A.</p>
  </details>
  <details>
  <summary><h3>B. Galat RMS Muka Gelombang dan Kriteria Maréchal (RMS ≤ λ/14)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan standar statistik yang merata-ratakan kuadrat penyimpangan fasa di seluruh luas pupil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi galat P-V aberasi Seidel tertentu menjadi nilai RMS menggunakan faktor geometris standar [S-4].</p>
  <h4>Poin bahasan</h4><p>Hubungan RMS terhadap P-V: sferis terfokus terbaik (P-V/√180 terhadap paraksial atau P-V/3,35 terhadap fokus terbaik); batas Maréchal ω_RMS ≤ λ/14 ≈ 0,071 λ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat RMS muka gelombang ω (λ), deviasi fasa σ_φ = 2π ω (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\omega_{\text{RMS}} = \sqrt{\langle W^2 \rangle - \langle W \rangle^2} \le \frac{\lambda}{14} \approx 0,0714\,\lambda$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aberasi sferis murni dengan koefisien puncak paraksial W_040 = 1,0 λ yang difokus ulang ke fokus terbaik (W_020 = -1,0 λ), P-V turun ke 0,25 λ dan RMS menjadi 1,0 / √180 = 0,0745 λ (tepat di sekitar ambang Maréchal) [S-4]. Latihan: hitung RMS untuk W_040 = 0,5 λ.</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk aberasi kecil (ω ≤ 0,10 λ).</p>
  <h4>Keterkaitan</h4><p>Dihubungkan langsung dengan angka Strehl ratio pada subbab 18C.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Strehl dan Aproksimasi Eksponensial Mahajan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio intensitas puncak PSF nyata terhadap PSF sistem ideal bebas aberasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi Strehl ratio S dari galat RMS muka gelombang ω [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi S = I_nyata / I_ideal (0 ≤ S ≤ 1); batas 'diffraction-limited' S ≥ 0,80; perbandingan rumus kuadratik Maréchal vs eksponensial Mahajan [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio Strehl S (tanpa satuan), variansi fasa σ_φ^2 = (2π ω)^2 (rad^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi Maréchal: $S \approx 1 - (2\pi\omega)^2$; aproksimasi Mahajan: $S \approx \exp\!\left[-(2\pi\omega)^2\right]$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ω = λ/14 (0,0714 λ), σ_φ = 0,449 rad sehingga σ_φ^2 = 0,201; rumus Maréchal memberi S ≈ 0,799 dan Mahajan memberi S ≈ 0,818. Pada ω = 0,035 λ, S melonjak ke ≈ 0,953. Latihan: hitung Strehl untuk ω = 0,10 λ menggunakan kedua rumus.</p>
  <h4>Batas Cakupan</h4><p>Strehl tidak mencerminkan distorsi geometri atau aberasi kromatik lateral karena hanya mengukur puncak energi PSF.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan evaluatif terhadap fungsi transfer modulasi (MTF) di Buku 40.</p>
  </details>
  <details>
  <summary><h3>D. Polinomial Zernike sebagai Basis Ortogonal Pupil Bundar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan muka gelombang terukur menjadi suku-suku ortogonal di atas cakram satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan suku Zernike primer (defokus, astigmatisme, koma, sferis) dengan koefisien Seidel seimbang [S-4].</p>
  <h4>Poin bahasan</h4><p>Sifat ortogonalitas pada lingkaran satuan (ρ ≤ 1); keunggulan meminimalkan RMS secara otomatis karena setiap suku sudah memuat penyeimbangan orde rendah [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial Zernike Z_n^m(ρ, θ), koefisien c_n^m (λ).</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(\rho,\theta) = \sum_{n,m} c_n^m Z_n^m(\rho,\theta)$ sehingga $\omega_{\text{RMS}}^2 = \sum_{(n,m)\neq(0,0)} (c_n^m)^2$ (normalisasi ortonormal Noll/ANSI) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Suku sferis Z_11 = √5 (6ρ^4 - 6ρ^2 + 1) otomatis menyertakan defokus optimum (-6ρ^2) dan piston (+1) sehingga setiap koefisien c_11 langsung menyatakan sumbangan RMS-nya terhadap Strehl. Latihan: hitung RMS jika c_ast = 0,03 λ dan c_coma = 0,04 λ.</p>
  <h4>Batas Cakupan</h4><p>Daftar indeks lengkap seluruh 36+ suku Fringe Zernike dan penerapan optika adaptif lanjutan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada laporan interferometri laboratorium di Bab 19.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Berbasis Energi Terkungkung (Encircled Energy)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali metrik praktis ketika bentuk distribusi sayap PSF lebih penting daripada intensitas puncak semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi energi optik yang masuk ke dalam lingkaran detektor radius tertentu [S-4].</p>
  <h4>Poin bahasan</h4><p>Perbandingan PSF ideal (83,8% energi di dalam cincin gelap pertama Airy) vs PSF beraberasi sferis yang melempar energi ke halo luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius detektor r_d (μm), fraksi energi terkungkung EE(r_d) ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{EE}(r_d) = \frac{\int_0^{r_d} I(r)\,2\pi r\,dr}{\int_0^{\infty} I(r)\,2\pi r\,dr}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem astronomi fotometri mungkin tetap memiliki kinerja memadai jika 80% energi terkungkung dalam diameter 15 μm meskipun puncak Strehl-nya sedikit di bawah 0,80 akibat kekasaran mikro permukaan. Latihan: jelaskan kasus ketika Strehl lebih relevan daripada EE.</p>
  <h4>Batas Cakupan</h4><p>Hubungan antara PSF dan MTF dibahas lebih mendalam pada Optika Fourier (Buku 40).</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka evaluasi kualitas sebelum masuk ke teknik uji fisik di Bab 19.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pengukuran Aberasi Laboratorium dan Kalibrasi Optika</h2></summary>
<p><strong>Catatan:</strong> Bab terakhir menguraikan protokol eksperimental untuk mendeteksi, mengukur, dan memverifikasi jenis serta besaran aberasi pada bangku optik nyata.</p>
  <details>
  <summary><h3>A. Uji Bintang (Star Test) Intra- dan Ekstra-Fokal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan citra sumber titik jauh di kedua sisi bidang fokus untuk mendiagnosis aberasi secara kualitatif dan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tanda tangan visual aberasi sferis, koma, astigmatisme, dan defokus termal melalui uji bintang [S-4].</p>
  <h4>Poin bahasan</h4><p>Simetri pola difraksi dalam-fokus vs luar-fokus pada sistem sempurna; cincin luar terang satu sisi pada sferis; bentuk elips berputar 90° pada astigmatisme; bentuk kipas tidak simetris pada koma [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran defokus simetris ±Δz (mm), rasio ukuran bayangan sentral (bila ada obstruksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengamatan pada defokus setara sekitar ±10λ (biasanya ±40 N^2 λ) di kedua sisi fokus terbaik sambil membandingkan kekontrasan cincin terluar [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bayangan tampak oval vertikal di dalam fokus dan berputar menjadi oval horizontal di luar fokus, sistem mengalami astigmatisme dominan; jika cincin luar tajam di satu sisi dan kabur berbulu di sisi lain, terdapat aberasi sferis orde ketiga. Latihan: jelaskan tanda bintang yang menandakan lensa belum ekuilibrasi suhu.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan pembesaran tinggi dan kondisi udara stabil tanpa turbulensi termal.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi langsung pola visual dari Bab 3, 6, dan 7.</p>
  </details>
  <details>
  <summary><h3>B. Uji Pisau Foucault dan Uji Ronchi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kesalahan zona fokus longitudinal menggunakan masker pemotong sinar di dekat bidang fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi kelengkungan zona radial dari pergeseran posisi pisau saat bayangan meredup serentak [S-4].</p>
  <h4>Poin bahasan</h4><p>Uji Foucault: deteksi kontras tinggi tanpa skala absolut awal; uji Ronchi: pembacaan bentuk lengkung kisi garis (lurus = bebas sferis, barel/pincushion = sferis positif/negatif) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran aksial pisau Δz_zone (mm), radius zona r (m), frekuensi kisi Ronchi (lp/mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada uji di pusat kelengkungan cermin, selisih posisi pisau antar zona paraksial dan marginal ideal untuk parabola (K = -1) adalah $\Delta z = r^2 / R$ (sumber bergerak bersama pisau).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika garis kisi Ronchi 4 lp/mm melengkung ke luar di bagian tengah saat diletakkan di dalam fokus cermin cekung, permukaan masih berbentuk bola (undercorrected) dibandingkan parabola. Latihan: hitung Δz target untuk zona r = 100 mm pada cermin R = 2000 mm.</p>
  <h4>Batas Cakupan</h4><p>Uji Foucault kurang ideal untuk mengukur aberasi kromatik atau lensa multi-elemen miring tanpa filter monokromatik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri kaustik Bab 3D dengan pengukuran meja optik.</p>
  </details>
  <details>
  <summary><h3>C. Sensor Muka Gelombang Shack-Hartmann</h3></summary>
  <p><strong>Catatan:</strong> Mengukur gradien lokal muka gelombang secara kuantitatif melalui larik lensa mikro (lenslet array).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi pergeseran titik fokus tiap lenslet (Δx_i, Δy_i) menjadi peta kemiringan muka gelombang dan koefisien Zernike [S-4].</p>
  <h4>Poin bahasan</h4><p>Larik mikrolensa pada fokus f_ml di depan sensor CMOS/CCD; rekonstruksi integral gradien ∂W/∂x, ∂W/∂y; pencocokan ke basis Zernike [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak fokus mikrolensa f_ml (m), pergeseran centroid Δx_i (m), kemiringan lokal θ_x = Δx_i/f_ml (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{\partial W}{\partial x}\Big|_i = \frac{\Delta x_i}{f_{ml}}, \qquad \frac{\partial W}{\partial y}\Big|_i = \frac{\Delta y_i}{f_{ml}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f_ml = 10 mm dan piksel sensor mendeteksi pergeseran centroid Δx = 20 μm, maka kemiringan lokal muka gelombang adalah 2,0 mrad (setara 2,0 μm per mm lebar sub-bukaan). Latihan: hitung batas rentang dinamis kemiringan jika jarak antar lenslet (pitch) adalah 300 μm.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas tinggi membutuhkan kalibrasi referensi muka gelombang datar awal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hubungan gradien gelombang Bab 2C dan basis Zernike Bab 18D.</p>
  </details>
  <details>
  <summary><h3>D. Interferometri Fizeau dan Pembacaan Frinji</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aberasi gelombang dengan akurasi fraksi panjang gelombang melalui pola interferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pola frinji interferogram untuk defokus, koma, sferis, dan astigmatisme [S-4].</p>
  <h4>Poin bahasan</h4><p>Jarak antar frinji = λ/2 pada konfigurasi refleksi dua lintasan (double pass); interferometri penggeseran fasa (PSI) untuk ekstraksi otomatis peta P-V dan RMS [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gelombang laser uji λ (umumnya He-Ne 632,8 nm), orde frinji m, beda lintasan OPD (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada uji refleksi lintasan ganda: satu lompatan frinji penuh setara deviasi permukaan $\Delta h = \frac{\lambda}{2}$ (316,4 nm untuk laser He-Ne 632,8 nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika interferogram memperlihatkan deviasi lengkung frinji maksimum sebesar 0,40 frinji dibandingkan garis lurus acuan, maka kesalahan permukaan P-V sebesar 0,40 × 316,4 nm = 126,6 nm (≈ λ/5). Latihan: hitung P-V muka gelombang yang melewati cermin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan meja optik peredam getaran dan isolasi aliran udara.</p>
  <h4>Keterkaitan</h4><p>Menjadi verifikasi akhir terhadap standar Rayleigh dan Maréchal Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pelaporan Ketidakpastian Pengukuran Aberasi</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan dokumentasi hasil pengujian optik agar dapat dibandingkan secara akurat antar laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar hasil uji aberasi lengkap dengan satuan SI, suhu, panjang gelombang, ukuran bukaan, dan estimasi ketidakpastian [S-4], [S-5].</p>
  <h4>Poin bahasan</h4><p>Pelaporan wajib λ pengujian, diameter pupil terukur, metode pemotongan piston/tilt/defokus, suhu ruang laboratorium, dan pemisahan galat desain vs galat uji [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian gabungan u_c (λ), faktor cakupan k = 2 (tingkat kepercayaan ≈ 95%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan nilai terbaik dan rentang $W_{RMS} \pm k\,u_c$ beserta kondisi konjugat (tak hingga atau rasio m tertentu).</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan 'W_RMS = 0,045 λ ± 0,006 λ pada λ = 632,8 nm, D = 50,0 mm, T = 22,0 °C (piston, tilt, dan defokus dihapus)' memungkinkan replikasi dan audit langsung tanpa ambiguitas. Latihan: sebutkan dampak jika informasi penghapusan defokus tidak dicantumkan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur sertifikasi formal ISO 10110 lengkap berada di luar lingkup ringkas buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 38 dari teori paraksial hingga validasi laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Terverifikasi</h2></summary>
<p>Seluruh sitasi [S-x] di dalam Brief merujuk pada sumber primer dan referensi akademik terverifikasi berikut:</p>
<ul>
<li><strong>[S-1]</strong> Ling, S. J., Sanny, J., & Moebs, W. (2016; pembaruan 2026). University Physics Volume 3, Bab 2: Geometric Optics and Image Formation. OpenStax, Rice University. https://openstax.org/books/university-physics-volume-3/pages/2-introduction</li>
<li><strong>[S-2]</strong> Nave, C. R. HyperPhysics: Lens Aberration Concepts dan Spherical Aberration. Georgia State University. http://hyperphysics.phy-astr.gsu.edu/hbase/geoopt/aberrcon.html dan http://hyperphysics.phy-astr.gsu.edu/hbase/geoopt/aber.html</li>
<li><strong>[S-3]</strong> Greivenkamp, J. E. Section 20: Chromatic Effects. College of Optical Sciences, University of Arizona. https://wp.optics.arizona.edu/jgreivenkamp/wp-content/uploads/sites/11/2019/08/502-20-Chromatic-Effects.pdf</li>
<li><strong>[S-4]</strong> Sacek, V. Amateur Telescope Optics: Seidel Aberrations, Wavefront Aberration Function, dan Image Field Curvature. https://www.telescope-optics.net/Seidel_aberrations.htm dan https://www.telescope-optics.net/curvature.htm</li>
<li><strong>[S-5]</strong> SCHOTT AG. Optical Glass Datasheet SCHOTT N-BK7 (n_d = 1,51680; V_d = 64,17; n_F - n_C = 0,008054). https://us.shop.schott.com/advanced-optics/en/Optical-Glass/SCHOTT-N-BK7/c/glass-SCHOTT%20N-BK7%C2%AE</li>
<li><strong>[S-6]</strong> Farsakoglu, O. F., Zengin, M., & Kocabas, C. (2001). A Correlation of Thin Lens Approximation to Thick Lens Design by Coddington Factors. Turkish Journal of Physics, 25, 269-278. https://journals.tubitak.gov.tr/cgi/viewcontent.cgi?article=1962&context=physics</li>
<li><strong>[S-7]</strong> Wikipedia (referensi optika terstruktur). Chromatic aberration dan Petzval field curvature. https://en.wikipedia.org/wiki/Chromatic_aberration dan https://en.wikipedia.org/wiki/Petzval_field_curvature</li>
</ul>
</details>