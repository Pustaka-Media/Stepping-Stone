<h1>Panas yang Merambat: Konduksi dan Hukum Fourier</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 03. Konversi Energi dan Termofluida<br>
<strong>Rumpun:</strong> Perpindahan Kalor dan Massa<br>
<strong>Buku:</strong> 37</p>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Mekanisme konduksi: hukum Fourier; konduktivitas termal material (logam, nonlogam, isolasi); konduksi satu dimensi (dinding bidang, silinder, bola) - seri dan paralel; kontak resistance; sumber panas internal (plate with generation); konduksi di sirip milik Buku 38 (Konversi Energi dan Termofluida); resistansi termal dan analogi listrik; insulasi kriogenik dan panas pengantar. <strong>TIDAK</strong> membahas konveksi (milik Buku 39 Konversi Energi dan Termofluida), tidak membahas radiasi (milik Buku 41 Konversi Energi dan Termofluida), dan tidak membahas solusi numerik konduksi (milik Buku 46 Konversi Energi dan Termofluida).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2020). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons.<br>
2. Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill.<br>
3. Lienhard, J. H., V, &amp; Lienhard, J. H., IV (2024). <em>A Heat Transfer Textbook</em> (ed. ke-6). Phlogiston Press.</p>

<details>
<summary><h2>Bab 1: Fondasi Konduksi dan Hukum Fourier</h2></summary>
<p><strong>Catatan:</strong> Pengantar mekanisme rambatan panas dalam zat padat dan ruang lingkup Buku 37.</p>
  <details>
  <summary><h3>A. Pengantar Konduksi dalam Konteks Termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fokus termodinamika (jumlah energi) dan perpindahan panas (laju transfer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan gradien suhu selalu mendorong energi panas dari suhu tinggi ke suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Hukum I &amp; II Termodinamika; perbedaan energi Q (J) vs laju q (W); peran gradien suhu dT/dx.</p>
  <h4>Definisi &amp; notasi</h4><p>Heat Transfer Rate (q): energi termal yang berpindah per satuan waktu (W = J/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fluks panas q'' = q / A (W/m^2) berbanding lurus dengan gradien suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding memindahkan 600 W melewati luas A = 4 m^2 -&gt; q'' = 600 / 4 = 150 W/m^2. Latihan: hitung q bila q'' = 250 W/m^2 dan A = 6 m^2 (kunci: 1.500 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konveksi (Buku 39) maupun radiasi (Buku 41).</p>
  <h4>Keterkaitan</h4><p>Membuka ruang lingkup Buku 37 pada rumpun Perpindahan Kalor dan Massa. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 1; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 1.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Fourier untuk Konduksi Satu Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan laju dasar konduksi Fourier pada media isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna tanda negatif dan satuan SI pada hukum Fourier.</p>
  <h4>Poin bahasan</h4><p>q_x'' = -k x (dT/dx); q_x = -k x A x (dT/dx); kondisi tunak linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Fourier's Law: hukum empiris yang menyatakan fluks panas konduksi sebanding dengan negatif gradien suhu lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dinding datar tunak tebal L: q = k x A x (T1 - T2) / L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding bata (k = 0,72 W/m.K, L = 0,20 m, A = 10 m^2) dengan T1 = 35 C dan T2 = 25 C -&gt; q = 0,72 x 10 x 10 / 0,20 = 360 W. Latihan: hitung q bila tebal dinding digandakan ke 0,40 m (kunci: 180 W).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada media homogen isotropik 1D.</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan inti seluruh Bab 2-17. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2; Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 1.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Fluks Panas dan Arah Vektor</h3></summary>
  <p><strong>Catatan:</strong> Memahami konduksi sebagai besaran vektor dalam sistem koordinat kartesian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar dan arah aliran panas dari komponen gradien suhu.</p>
  <h4>Poin bahasan</h4><p>Vektor q'' = -k grad(T); permukaan isotermal selalu tegak lurus arah aliran panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Isothermal Surface: permukaan fiktif di dalam benda yang seluruh titiknya memiliki suhu sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_x'' = -k (dT/dx), q_y'' = -k (dT/dy), q_z'' = -k (dT/dz).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suhu menurun ke arah +x (dT/dx = -50 K/m) pada pelat baja (k = 50 W/m.K), maka q_x'' = -50 x (-50) = +2.500 W/m^2 ke arah +x. Latihan: tentukan arah aliran panas jika dT/dx = +20 K/m (kunci: arah -x).</p>
  <h4>Batas Cakupan</h4><p>Fokus utama buku ini tetap pada kasus 1D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi interpretasi geometris hukum Fourier 1B. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Difusivitas Termal (alpha) dan Kapasitas Panas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat menghantarkan panas (k) dari kecepatan rambat perubahan suhu (alpha).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung difusivitas termal alpha = k / (rho x c_p) pada logam dan isolator.</p>
  <h4>Poin bahasan</h4><p>Rasio konduksi terhadap penyimpanan energi termal; perbandingan tembaga, baja, beton, dan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Diffusivity (alpha): ukuran seberapa cepat suatu material merespons perubahan suhu lingkungan (m^2/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha = k / (rho x c_p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: aluminium (k = 205 W/m.K, rho = 2700 kg/m^3, c_p = 900 J/kg.K) -&gt; alpha = 205 / (2700 x 900) = 8,44e-5 m^2/s. Latihan: hitung alpha baja (k=50, rho=7850, c_p=450) (kunci: 1,42e-5 m^2/s).</p>
  <h4>Batas Cakupan</h4><p>Analisis konduksi transien penuh bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan respons termal material pada Bab 2. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 2; Bergman dkk. (2020), ed. ke-8, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 37 dan Peta Belajar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas materi konduksi dasar-menengah terhadap buku lain dalam rumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan Buku 37 dengan sirip (Buku 38), konveksi (Buku 39), radiasi (Buku 41), dan numerik (Buku 46).</p>
  <h4>Poin bahasan</h4><p>Cakupan dalam: Fourier, k material, 1D bidang/silinder/bola, seri-paralel, contact resistance, heat generation, insulasi pengantar.</p>
  <h4>Definisi &amp; notasi</h4><p>Conduction Boundary: cakupan analitik 1D tunak tanpa pemecahan numerik diskret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar: Sifat k (Bab 2) -&gt; Dinding Bidang &amp; Resistansi (Bab 3-5) -&gt; Silinder &amp; Bola (Bab 6-8) -&gt; Contact Resistance &amp; Heat Generation (Bab 9-12) -&gt; Insulasi &amp; Kasus Terpadu (Bab 13-18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: desain sirip heat sink berada di Buku 38, sementara solusi beda hingga 2D berada di Buku 46. Latihan: sebutkan 2 topik di luar cakupan Buku 37 (kunci: konveksi Buku 39 dan radiasi Buku 41).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas CFD atau FEA termal 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengantar menuju sifat konduktivitas termal Bab 2. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konduktivitas Termal Material</h2></summary>
<p><strong>Catatan:</strong> Karakteristik k logam, nonlogam, cairan, gas, dan bahan isolasi.</p>
  <details>
  <summary><h3>A. Mekanisme Mikroskopis Konduksi: Elektron Bebas vs Fonon</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan logam jauh lebih konduktif dibanding keramik dan polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran elektron bebas pada logam dan getaran kisi (fonon) pada nonlogam.</p>
  <h4>Poin bahasan</h4><p>Konduktor logam (Cu ~ 400, Al ~ 205 W/m.K); nonlogam/kaca (~1); isolator busa/wool (~0,03-0,04 W/m.K).</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Conductivity (k): sifat termofisika material yang menyatakan kemampuan menghantarkan panas per meter tebal per kelvin (W/m.K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin banyak elektron bebas atau keteraturan kisi kristal, semakin tinggi nilai k material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tembaga (k ~ 400 W/m.K) menghantarkan panas sekitar 10.000 kali lebih baik dari glass wool (k ~ 0,04 W/m.K). Latihan: mengapa udara diam adalah isolator yang baik (kunci: jarak antar molekul jauh dan tidak ada elektron bebas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori kuantum transpor fonon tingkat nano.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan material pada Bab 3 dan Bab 13. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan k Logam, Nonlogam, Cairan, dan Gas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali orde besaran nilai k untuk pengecekan kewajaran perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan material teknik umum ke dalam empat rentang orde nilai k.</p>
  <h4>Poin bahasan</h4><p>Logam murni (15-400 W/m.K); paduan baja tahan karat (~15); air (~0,6); plastik (~0,2); udara (~0,026).</p>
  <h4>Definisi &amp; notasi</h4><p>Property Order-of-Magnitude: patokan cepat untuk mendeteksi kesalahan satuan saat mengambil k dari tabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa pengaruh paduan (mis. baja karbon ~50 W/m.K vs stainless steel 304 ~15 W/m.K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan pipa tembaga (400) vs baja karbon (50) vs PVC (0,2) menunjukkan variasi 2.000x lipat. Latihan: urutkan k dari tertinggi ke terendah untuk air, udara, baja, dan aluminium (kunci: Al &gt; baja &gt; air &gt; udara).</p>
  <h4>Batas Cakupan</h4><p>Data spesifik paduan wajib merujuk tabel properti resmi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan memilih k material di Bab 3-16. Sumber: Bergman dkk. (2020), ed. ke-8, Lampiran A.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan k terhadap Suhu (Linear k(T))</h3></summary>
  <p><strong>Catatan:</strong> Menangani material dengan perubahan k signifikan pada rentang suhu lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai konduktivitas rata-rata efektif pada suhu rata-rata dinding.</p>
  <h4>Poin bahasan</h4><p>Model linear k(T) = k0 x (1 + beta x T); evaluasi pada T_avg = (T1 + T2) / 2; efek pada kurva T(x).</p>
  <h4>Definisi &amp; notasi</h4><p>Temperature-Dependent Conductivity: koreksi nilai k ketika beda suhu melampaui ratusan derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika k(T) = k0(1 + beta*T), maka q = k_avg x A x (T1 - T2) / L dengan k_avg = k(T_avg).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: material memiliki k(T) = 10 + 0,05 T (T dalam C) antara T1 = 200 C dan T2 = 100 C -&gt; T_avg = 150 C -&gt; k_avg = 17,5 W/m.K. Latihan: bila beta &gt; 0, apakah kurva T(x) melengkung ke atas atau ke bawah (kunci: cekung ke bawah / lebih landai di sisi panas).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model konduktivitas kriogenik ekstrem non-linear penuh.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketelitian perhitungan dinding tungku Bab 4. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Isolator Termal dan Peran Udara Terperangkap</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan bahan isolasi dibuat berpori atau berserat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pori mikro menekan konveksi internal sehingga k mendekati k udara diam.</p>
  <h4>Poin bahasan</h4><p>Fiberglass, mineral wool, polyurethane foam, aerogel; bahaya kelembapan/air mengisi pori (k air ~ 23x k udara!).</p>
  <h4>Definisi &amp; notasi</h4><p>Effective Thermal Conductivity (k_eff): nilai k gabungan antara matriks padat dan udara diam di dalam pori isolator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masuknya air (k ~ 0,6 W/m.K) menggantikan udara (k ~ 0,026 W/m.K) merusak performa insulasi secara drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: busa poliuretan kering memiliki k ~ 0,025 W/m.K, namun bila basah oleh kondensasi nilai k melonjak berkali-kali lipat. Latihan: mengapa vapor barrier wajib dipasang pada insulasi dingin (kunci: mencegah uap air mengembun di dalam pori isolator).</p>
  <h4>Batas Cakupan</h4><p>Menjadi pengantar bagi Bab 13 insulasi panas dan kriogenik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat material ke efisiensi energi bangunan dan pipa. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Material Anisotropik (Kayu, Komposit, Grafit) Sekilas</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa beberapa material memiliki nilai k berbeda menurut arah serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan arah sejajar serat (in-plane) dan tegak lurus serat (through-plane).</p>
  <h4>Poin bahasan</h4><p>Kayu, serat karbon (CFRP), lembaran grafit; nilai k_parallel bisa 2-10x lebih besar daripada k_perp.</p>
  <h4>Definisi &amp; notasi</h4><p>Anisotropic Conductivity: sifat material di mana konduktivitas bergantung pada arah orientasi vektor fluks panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai k sesuai arah perpindahan panas aktual yang melintasi pelat atau komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembaran grafit penyebar panas di ponsel menghantarkan panas sangat cepat ke arah samping (in-plane) tetapi jauh lebih lambat menembus tebal (through-plane). Latihan: mengapa arah serat perlu diperiksa pada isolator kayu (kunci: k sejajar serat lebih tinggi daripada melintang serat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks tensor konduktivitas 3x3 penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan material menuju persamaan difusi 1D Bab 3. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Difusi Panas 1D dan Kondisi Batas</h2></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan energi 1D dan mengenal tiga tipe syarat batas klasik.</p>
  <details>
  <summary><h3>A. Persamaan Difusi Panas Umum dalam Koordinat Kartesian</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan neraca energi elemen volume diferensial dx.dy.dz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arti fisis suku konduksi, suku sumber panas q_dot, dan suku penyimpanan energi.</p>
  <h4>Poin bahasan</h4><p>d/dx(k dT/dx) + q_dot = rho x c_p x dT/dt; penyederhanaan kondisi tunak (dT/dt = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Heat Diffusion Equation: persamaan diferensial parsial pengatur distribusi suhu di dalam benda padat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 1D tunak, k konstan, tanpa pembangkitan panas: d^2T/dx^2 = 0 -&gt; profil suhu T(x) berbentuk garis lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mengintegralkan d^2T/dx^2 = 0 menghasilkan T(x) = C1 x + C2; untuk T(0)=100 C dan T(0,2)=20 C -&gt; T(x) = 100 - 400x. Latihan: berapa suhu tepat di tengah dinding x = 0,1 m (kunci: 60 C).</p>
  <h4>Batas Cakupan</h4><p>Penurunan silinder dan bola dibahas khusus pada Bab 6-7.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar semua solusi analitik 1D pada Bab 4-12. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Kondisi Batas Utama (Dirichlet, Neumann, Robin)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dua konstanta integrasi C1 dan C2 dari kondisi fisik di permukaan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan suhu tetap, fluks tetap (termasuk adiabatik), dan batas konveksi lingkungan.</p>
  <h4>Poin bahasan</h4><p>Dirichlet: T(0) = T_s; Neumann: -k dT/dx|_0 = q_s'' (adiabatik = 0); Robin: -k dT/dx|_0 = h(T_inf - T(0)).</p>
  <h4>Definisi &amp; notasi</h4><p>Adiabatic Boundary: kondisi batas terisolasi sempurna di mana fluks panas menembus permukaan bernilai nol (dT/dx = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada bidang simetri benda dengan pemanasan merata, selalu berlaku syarat batas adiabatik dT/dx = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat tebal L dengan sumber panas seragam yang simetris di kedua muka memiliki dT/dx = 0 tepat di bidang tengah x = 0. Latihan: syarat batas mana yang menggambarkan permukaan bersentuhan dengan udara mengalir bersuhu T_inf (kunci: Robin / konveksi).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyebutkan konveksi sebagai kondisi batas luar tanpa membahas korelasi Nu (Buku 39).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk menyelesaikan dinding bidang dan heat generation Bab 10-12. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2; Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Suhu Linear pada Dinding Bidang Tunak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung profil suhu T(x) dan memverifikasi fluks panas konstan di setiap titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa q sama besar di seluruh irisan dinding tunak tanpa sumber panas.</p>
  <h4>Poin bahasan</h4><p>T(x) = T1 + (T2 - T1) x (x / L); gradien konstan (T2 - T1)/L; energi masuk = energi keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Steady-State Equilibrium: keadaan ketika suhu di setiap titik tidak lagi berubah terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>T(x) = T1 - (T1 - T2) x (x / L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding L = 0,25 m dengan T1 = 120 C dan T2 = 40 C memiliki suhu di x = 0,05 m sebesar T = 120 - 80*(0,05/0,25) = 104 C. Latihan: hitung x di mana suhu tepat 80 C (kunci: 0,125 m).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya bila k konstan dan tidak ada sumber panas internal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analogi resistansi listrik Bab 4. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Batas Konveksi dan Radiasi pada Permukaan (Notasi Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ujung konduksi dengan resistansi film luar h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan R_conv = 1 / (h x A) sebagai syarat batas gabungan pada dinding bangunan/pipa.</p>
  <h4>Poin bahasan</h4><p>T_permukaan selalu berada di antara T_fluida_dalam dan T_fluida_luar; definisi U-value ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Convection Boundary Resistance: hambatan permukaan R_conv = 1 / (h x A) dengan satuan K/W.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = (T_inf1 - T_inf2) / (R_conv1 + R_cond + R_conv2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding R_cond = 0,2 K/W diapit udara dalam (R_conv1 = 0,1 K/W) dan luar (R_conv2 = 0,05 K/W) pada delta_T = 14 K -&gt; q = 14 / 0,35 = 40 W. Latihan: hitung suhu permukaan sisi dalam jika T_inf1 = 25 C (kunci: 25 - 40*0,1 = 21 C).</p>
  <h4>Batas Cakupan</h4><p>Korelasi perhitungan nilai h dibahas mendalam pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis dinding komposit Bab 4-5. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Kebenaran Profil Suhu Secara Fisik</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan tanda atau syarat batas dengan inspeksi cepat kurva T(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan suhu selalu monoton turun ke arah aliran panas (tanpa sumber panas).</p>
  <h4>Poin bahasan</h4><p>Kemiringan lebih curam pada material ber-k kecil (isolator); kemiringan landai pada material ber-k besar (logam).</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Gradient Intuition: isolator menahan penurunan suhu paling besar dalam dinding berlapis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada q konstan, |dT/dx| = q'' / k -&gt; makin kecil k, makin besar penurunan suhu per cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dinding gabungan 1 cm baja (k=50) dan 1 cm busa (k=0,04), lebih dari 99,9% penurunan suhu terjadi di dalam lapisan busa. Latihan: mengapa pelat logam tipis pada dinding berisolasi memiliki suhu hampir seragam (kunci: karena k sangat besar sehingga gradiennya hampir nol).</p>
  <h4>Batas Cakupan</h4><p>Menutup fondasi diferensial sebelum analogi listrik Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi dinding komposit Bab 4-5. Sumber: Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Resistansi Termal dan Analogi Listrik</h2></summary>
<p><strong>Catatan:</strong> Pemodelan rambatan panas 1D sebagai rangkaian resistor seri.</p>
  <details>
  <summary><h3>A. Analogi Hukum Ohm untuk Perpindahan Panas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan beda suhu, laju panas, dan hambatan termal ke tegangan, arus, dan resistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan persoalan dinding berlapis menjadi perhitungan rangkaian seri sederhana.</p>
  <h4>Poin bahasan</h4><p>delta_T &lt;-&gt; V; q &lt;-&gt; I; R_th &lt;-&gt; R; R_cond,bidang = L / (k x A) dengan satuan K/W.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Resistance (R_th): rasio selisih suhu terhadap laju perpindahan panas (R_th = delta_T / q, satuan K/W atau C/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = delta_T / R_total; untuk N lapisan seri: R_total = R_1 + R_2 + ... + R_N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding A = 2 m^2 tersusun dari kayu (L=0,02 m, k=0,12 -&gt; R1=0,0833 K/W) dan busa (L=0,05 m, k=0,025 -&gt; R2=1,00 K/W) -&gt; R_tot = 1,0833 K/W. Pada delta_T = 20 K, q = 18,46 W. Latihan: berapa persen total hambatan berasal dari busa (kunci: 92,3%).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi tunak tanpa pembangkitan panas internal.</p>
  <h4>Keterkaitan</h4><p>Fondasi utama seluruh dinding komposit Bab 4-8. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Suhu Antarmuka (Interface Temperature)</h3></summary>
  <p><strong>Catatan:</strong> Mencari suhu tepat di batas antara dua lapisan material menggunakan laju q yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah suhu antarmuka aman dari titik leleh atau kondensasi embun.</p>
  <h4>Poin bahasan</h4><p>q konstan di tiap elemen seri; T_antarmuka = T_1 - q x R_1.</p>
  <h4>Definisi &amp; notasi</h4><p>Temperature Drop Rule: penurunan suhu pada setiap lapisan sebanding lurus dengan resistansi termal lapisan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_mid = T_hot - q x R_1 = T_cold + q x R_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari kasus 4A (T_hot = 30 C, q = 18,46 W, R1 = 0,0833 K/W), suhu batas kayu-busa adalah T_mid = 30 - (18,46 x 0,0833) = 28,46 C. Latihan: verifikasi T_mid dari sisi dingin T_cold = 10 C (kunci: 10 + 18,46 x 1,0 = 28,46 C, cocok!).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan resistansi kontak permukaan (ditambah di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Penting untuk mencegah kerusakan termal lapisan luar tungku. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Perpindahan Panas Keseluruhan (U-Value) dan R-Value Bangunan</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi hambatan termal menjadi angka U-value (W/m^2.K) yang dipakai standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan R_th (K/W) dari R''_th (m^2.K/W) berbasis satuan luas.</p>
  <h4>Poin bahasan</h4><p>U = 1 / (R_total x A) = 1 / R''_total; q = U x A x delta_T; contoh dinding bata vs panel sandwich.</p>
  <h4>Definisi &amp; notasi</h4><p>Overall Heat Transfer Coefficient (U): kebalikan resistansi termal total per satuan luas permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>R''_total = R''_conv1 + sum(L_i / k_i) + R''_conv2; U = 1 / R''_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bila R''_total dinding rumah = 2,5 m^2.K/W, maka U = 1 / 2,5 = 0,40 W/m^2.K. Pada A = 20 m^2 dan delta_T = 10 K, kehilangan panas = 0,40 x 20 x 10 = 80 W. Latihan: hitung U-value bila R''_total = 0,5 m^2.K/W (kunci: 2,0 W/m^2.K).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jembatan termal rangka logam (dibahas di Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori konduksi dengan audit energi bangunan. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Resistansi Dominan dan Strategi Optimasi Dinding</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi lapisan penghambat utama agar anggaran perbaikan insulasi tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa menebalkan lapisan ber-R kecil hampir tidak mengubah kehilangan panas total.</p>
  <h4>Poin bahasan</h4><p>Analisis kontribusi persen R_i / R_total; batas keuntungan menipis (diminishing returns) saat menambah tebal isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Controlling Resistance: elemen dengan nilai resistansi termal terbesar yang paling menentukan laju transfer panas total.</p>
  <h4>Rumus &amp; prosedur</h4><p>q ~ delta_T / R_dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambah tebal pelat baja dari 5 mm ke 20 mm di balik busa 50 mm mengubah q kurang dari 0,1%. Latihan: lapisan mana yang harus diperbaiki untuk menurunkan panas tungku (kunci: lapisan isolator dengan R terbesar).</p>
  <h4>Batas Cakupan</h4><p>Analisis optimasi ketebalan ekonomis isolasi ada di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Membantu pengambilan keputusan desain cepat. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Dinding Tungku 3 Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan analisis penuh dinding refraktori, bata isolasi, dan pelat baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti langkah berurutan dari sketsa rangkaian hingga suhu permukaan luar.</p>
  <h4>Poin bahasan</h4><p>Lapisan 1: refraktori (L=0,15 m, k=1,2); Lapisan 2: isolasi (L=0,10 m, k=0,15); Lapisan 3: baja (L=0,01 m, k=45); T1=800 C, T4=50 C.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-Layer Furnace Wall: kasus industri standar untuk membatasi suhu luar aman disentuh operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>R''_1 = 0,15/1,2 = 0,125; R''_2 = 0,10/0,15 = 0,667; R''_3 = 0,01/45 = 0,00022 m^2.K/W -&gt; R''_tot = 0,792 m^2.K/W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: q'' = (800 - 50) / 0,792 = 947 W/m^2; suhu antara refraktori-isolasi = 800 - 947*0,125 = 681,6 C. Latihan: hitung suhu batas isolasi-baja (kunci: 50 + 947*0,00022 = 50,2 C).</p>
  <h4>Batas Cakupan</h4><p>Menghitung per m^2 tanpa memperhitungkan sudut 2D tungku.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan dinding paralel Bab 5. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>F. Validasi Satuan K/W vs m^2.K/W pada Lembar Hitung</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap suku dalam rangkaian seri memiliki dimensi seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pencampuran resistansi total R (K/W) dengan resistansi per satuan luas R'' (m^2.K/W).</p>
  <h4>Poin bahasan</h4><p>R = L/(kA) dan 1/(hA) [K/W] vs R'' = L/k dan 1/h [m^2.K/W]; konversi U = 1/(R_tot A).</p>
  <h4>Definisi &amp; notasi</h4><p>Unit Consistency Check: aturan bahwa seluruh resistor di dalam satu penjumlahan wajib berdimensi sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = delta_T / sum(R) [W]; q'' = delta_T / sum(R'') [W/m^2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding A = 5 m^2 dengan R''_tot = 2,0 m^2.K/W memiliki R_tot = 2,0 / 5 = 0,40 K/W. Latihan: bila delta_T = 20 K, hitung q dan q'' (kunci: q = 50 W, q'' = 10 W/m^2).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan verifikasi dimensi tanpa menambah geometri baru.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur rangkaian seri Bab 4A-4E. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rangkaian Paralel dan Jembatan Termal</h2></summary>
<p><strong>Catatan:</strong> Menganalisis aliran panas pada dinding berpola gabungan seri-paralel.</p>
  <details>
  <summary><h3>A. Konduksi Paralel dan Aturan Penjumlahan Kebalikan Resistansi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung resistansi ekuivalen ketika beberapa material terletak berdampingan sejajar aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum resistor paralel 1/R_eq = sum(1/R_i) untuk beda suhu ujung sama.</p>
  <h4>Poin bahasan</h4><p>q_total = q_1 + q_2; beda suhu delta_T identik pada setiap jalur paralel; dominasi jalur ber-R kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Parallel Thermal Path: susunan beberapa material dengan panjang L sama yang berbagi beda suhu yang sama namun berbeda konduktivitas dan luas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1 / R_eq = (1/R_1) + (1/R_2) = (k_1 A_1 + k_2 A_2) / L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dinding L=0,1 m terdiri dari 90% busa (A1=0,9 m^2, k=0,04) dan 10% kayu (A2=0,1 m^2, k=0,12) -&gt; 1/R_eq = (0,036 + 0,012)/0,1 = 0,48 W/K -&gt; R_eq = 2,083 K/W. Latihan: berapa persen panas bocor melalui 10% kayu tersebut (kunci: 0,012/0,048 = 25%!).</p>
  <h4>Batas Cakupan</h4><p>Asumsi garis aliran lurus 1D (isotermal pada kedua muka).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep seri Bab 4A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Gabungan Seri-Paralel (Isothermal vs Adiabatic Approximation)</h3></summary>
  <p><strong>Catatan:</strong> Memahami dua batas pendekatan untuk dinding komposit tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas atas (asumsi permukaan isotermal) dan batas bawah (asumsi bidang adiabatik).</p>
  <h4>Poin bahasan</h4><p>Jalur isotermal (seri-paralel klasik); jalur adiabatik (paralel dari jalur seri); nilai aktual selalu berada di antara keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Composite Wall Bounds: dua estimasi analitik 1D yang mengurung nilai resistansi sebenarnya pada struktur bertulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_min (isotermal) &lt;= R_aktual &lt;= R_max (adiabatik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika rangka berupa baja di antara busa, selisih kedua pendekatan bisa cukup besar sehingga desain aman memakai rata-rata atau simulasi 2D (Buku 46). Latihan: pendekatan mana yang menghasilkan estimasi kehilangan panas lebih besar (kunci: isotermal, karena R lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Solusi 2D eksak menggunakan numerik ada di Buku 46.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas akurasi analogi 1D. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Jembatan Termal (Thermal Bridging)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jalur konduktivitas tinggi (stud baja, baut, rangka beton) yang menembus isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan kehilangan panas akibat 2-5% luas penampang logam di dalam dinding.</p>
  <h4>Poin bahasan</h4><p>Risiko kondensasi lokal dan jamur di sisi dingin jembatan termal; mitigasi thermal break pad.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Bridge: jalur berhambatan termal sangat rendah yang memintas lapisan isolasi sehingga mengalirkan panas jauh lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu strip baja (k=50) seluas 1% menembus busa (k=0,04) menghantarkan panas setara 12,5x luas busa sebanding!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada panel busa (A=0,99 m^2, k=0,04) yang ditembus baut baja (A=0,01 m^2, k=50), total kA = 0,0396 + 0,50 = 0,5396 W.m/K -&gt; 92,7% panas bocor lewat 1% baja saja! Latihan: sebutkan 1 solusi praktis memutus jembatan termal (kunci: sisipkan bantalan thermal break ber-k rendah).</p>
  <h4>Batas Cakupan</h4><p>Penting untuk dinding cold storage dan bangunan hemat energi.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung rangkaian paralel Bab 5A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Resistansi Termal Rata-Rata pada Bidang Berongga</h3></summary>
  <p><strong>Catatan:</strong> Menangani dinding bata berlubang (hollow brick) dengan pendekatan seri-paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi R total dinding bata berongga memakai k efektif udara diam.</p>
  <h4>Poin bahasan</h4><p>Pembagian zona solid vs zona rongga udara; catatan konveksi ringan di dalam rongga besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Equivalent Cavity Resistance: penyederhanaan rongga udara tertutup menjadi satu lapisan konduksi dengan k_eff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila rongga sempit dan tertutup, konveksi internal kecil; bila rongga lebar, wajib gunakan k_eff yang mencakup konveksi/radiasi internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan bata penuh (k=0,72) dengan bata berongga yang menyisakan 40% udara diam memangkas laju konduksi dinding secara nyata. Latihan: mengapa mengisi rongga bata dengan busa lebih efektif dari membiarkan rongga kosong besar (kunci: busa mematikan konveksi internal udara).</p>
  <h4>Batas Cakupan</h4><p>Detail konveksi ruang tertutup dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan rangkaian paralel pada konstruksi. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Pembuatan Rangkaian Resistansi Termal</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan topologi seri vs paralel pada soal dinding majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar simpul suhu terlebih dahulu sebelum menulis rumus resistansi.</p>
  <h4>Poin bahasan</h4><p>Tandai simpul T1, T2, ...; tentukan apakah lapisan dilalui arus panas yang sama (seri) atau berbagi beda suhu sama (paralel).</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Network Diagram: sketsa simpul dan resistor yang wajib mendahului perhitungan numerik dinding kompleks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi satuan setiap resistor: pastikan konsisten semua dalam K/W (dengan A) atau semua dalam m^2.K/W (tanpa A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah mencampur R_1 = L/(kA) [K/W] dengan R_2 = 1/h [m^2.K/W] menghasilkan jawaban keliru sebesar faktor A. Latihan: tulis satuan SI untuk L/(kA) dan L/k (kunci: K/W dan m^2.K/W).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok geometri bidang menuju geometri radial Bab 6-7.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi satuan untuk silinder dan bola Bab 6-7. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konduksi Radial 1D pada Silinder Berongga</h2></summary>
<p><strong>Catatan:</strong> Hukum Fourier silinder, distribusi suhu logaritmik, dan pipa berlapis.</p>
  <details>
  <summary><h3>A. Hukum Fourier dalam Koordinat Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus laju panas radial pada dinding pipa panjang berjari-jari r1 dan r2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan luas permukaan A(r) = 2 pi r L terus berubah sepanjang arah radial.</p>
  <h4>Poin bahasan</h4><p>q = -k (2 pi r L) dT/dr; integrasi pemisahan variabel dari r1 ke r2; q konstan tetapi q''(r) menurun ~ 1/r.</p>
  <h4>Definisi &amp; notasi</h4><p>Cylindrical Thermal Resistance: hambatan konduksi dinding pipa R_cyl = ln(r2 / r1) / (2 x pi x k x L).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = (T1 - T2) / [ln(r2/r1) / (2 pi k L)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa baja (k=45, L=10 m, r1=0,05 m, r2=0,06 m) -&gt; R_cyl = ln(1,2) / (2 pi x 45 x 10) = 6,45e-5 K/W. Latihan: mengapa fluks panas q'' paling besar di dinding dalam pipa (kunci: karena luas permukaan dalam 2 pi r1 L paling kecil).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pipa panjang di mana ujung aksial diabaikan.</p>
  <h4>Keterkaitan</h4><p>Memperluas hukum Fourier bidang Bab 1B ke pipa industri. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Suhu Logaritmik T(r)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung profil suhu di dalam dinding pipa dan membedakannya dari garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan penurunan suhu per milimeter lebih curam di dekat radius dalam r1.</p>
  <h4>Poin bahasan</h4><p>T(r) = T1 - (T1 - T2) x [ln(r/r1) / ln(r2/r1)]; perbandingan kurva logaritmik vs linear dinding tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Logarithmic Profile: bentuk khas profil suhu radial silinder akibat penyebaran luas aliran panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pipa berdinding tipis (r2/r1 &lt; 1,1), pendekatan bidang datar cukup akurat (galat kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa tebal r1=2 cm, r2=6 cm dengan T1=100 C dan T2=40 C memiliki suhu di titik tengah r=4 cm sebesar T = 100 - 60*(ln(2)/ln(3)) = 62,1 C (lebih rendah dari rata-rata linear 70 C!). Latihan: hitung T pada r=4 cm jika dipakai aproksimasi linear (kunci: 70 C).</p>
  <h4>Batas Cakupan</h4><p>Asumsi k konstan dan tunak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan suhu antarmuka pipa berinsulasi Bab 6C. Sumber: Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Pipa Komposit Berlapis (Pipa + Insulasi + Konveksi)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan panas per meter pipa uap atau air dingin yang diisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rangkaian resistansi radial seri dari fluida dalam hingga udara luar.</p>
  <h4>Poin bahasan</h4><p>R_tot = 1/(h1*2*pi*r1*L) + ln(r2/r1)/(2*pi*k1*L) + ln(r3/r2)/(2*pi*k2*L) + 1/(h2*2*pi*r3*L).</p>
  <h4>Definisi &amp; notasi</h4><p>Linear Heat Loss (q/L): laju kehilangan panas per meter panjang pipa (W/m), sangat lazim di laporan industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>q / L = (T_inf1 - T_inf2) / [1/(h1*2*pi*r1) + sum(ln(r_{i+1}/r_i)/(2*pi*k_i)) + 1/(h2*2*pi*r_o)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa uap (r1=0,05, r2=0,055 m, k_baja=45) dibungkus wol mineral 5 cm (r3=0,105 m, k=0,04) -&gt; R'_baja = 0,000337 m.K/W, R'_wol = 2,573 m.K/W (insulasi menyumbang &gt;99,9% hambatan!). Latihan: jika delta_T = 150 K (tanpa conv luar), berapa q/L (kunci: 58,3 W/m).</p>
  <h4>Batas Cakupan</h4><p>Konveksi luar tetap memakai nilai h diberikan tanpa menghitung korelasi Nu (Buku 39).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada studi kasus radius kritis Bab 8. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Pipa Tipis Boleh Didekati sebagai Dinding Bidang</h3></summary>
  <p><strong>Catatan:</strong> Mengukur galat aproksimasi L/(k A_avg) dibanding rumus logaritmik eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui batas rasio r2/r1 untuk penyederhanaan hitung cepat.</p>
  <h4>Poin bahasan</h4><p>Bandingkan ln(r2/r1) vs (r2-r1)/r_rata-rata; galat &lt; 1% untuk r2/r1 &lt; 1,35.</p>
  <h4>Definisi &amp; notasi</h4><p>Thin-Wall Approximation: mengganti penampang silinder tipis dengan dinding bidang berluas rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>A_log_mean = 2 pi L (r2 - r1) / ln(r2 / r1) memberikan hasil eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk r2/r1 = 1,2, ln(1,2) = 0,1823 sedangkan (0,2/1,1) = 0,1818 (beda hanya 0,27%!). Latihan: apakah pendekatan dinding tipis akurat untuk insulasi tebal dengan r2/r1 = 3 (kunci: tidak akurat, galat besar).</p>
  <h4>Batas Cakupan</h4><p>Tetap utamakan rumus ln(r2/r1) bila tersedia kalkulator.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efisiensi rekayasa Bab 6A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Pipa Air Panas di Luar Ruang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan panas total untuk 50 m jalur pipa distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan resistansi pipa, insulasi, dan konveksi udara luar.</p>
  <h4>Poin bahasan</h4><p>T_in = 80 C, T_out = 20 C, L = 50 m; verifikasi suhu permukaan luar insulasi aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Safe Touch Temperature: pengecekan suhu luar insulasi agar aman disentuh pekerja (umumnya &lt;= 55-60 C).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_surf_out = T_inf_out + q x R_conv_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika q/L = 25 W/m dan R'_conv_out = 0,15 m.K/W pada T_inf = 20 C -&gt; T_surf = 20 + 25 x 0,15 = 23,75 C (sangat aman!). Total kehilangan 50 m = 1.250 W. Latihan: berapa total kehilangan panas bila insulasi dilepas dan q/L naik ke 400 W/m (kunci: 20.000 W atau 20 kW).</p>
  <h4>Batas Cakupan</h4><p>Menutup bahasan silinder menuju geometri bola Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi teladan untuk tangki bulat Bab 7. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konduksi Radial 1D pada Bola Berongga</h2></summary>
<p><strong>Catatan:</strong> Hukum Fourier bola untuk tangki kriogenik, reaktor bulat, dan kapsul isolasi.</p>
  <details>
  <summary><h3>A. Hukum Fourier dan Resistansi Termal Bola</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hambatan konduksi dinding bola berjari-jari dalam r1 dan luar r2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami ketergantungan luas A(r) = 4 pi r^2 pada arah radial bola.</p>
  <h4>Poin bahasan</h4><p>q = -k (4 pi r^2) dT/dr; integrasi menghasilkan selisih kebalikan radius (1/r1 - 1/r2).</p>
  <h4>Definisi &amp; notasi</h4><p>Spherical Thermal Resistance: R_sph = (r2 - r1) / (4 x pi x k x r1 x r2).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = (T1 - T2) / [(r2 - r1) / (4 pi k r1 r2)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tangki bola (r1=1,0 m, r2=1,1 m, k=0,04 W/m.K) -&gt; R_sph = 0,1 / (4 pi x 0,04 x 1,0 x 1,1) = 0,1809 K/W. Latihan: hitung q jika beda suhu dinding 200 K (kunci: 1.106 W).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk bola utuh isotropik tanpa bukaan pipa besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tiga geometri 1D klasik (bidang, silinder, bola). Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Suhu Hiperbolik T(r) pada Dinding Bola</h3></summary>
  <p><strong>Catatan:</strong> Mengamati kelengkungan suhu radial bola yang lebih tajam dibanding silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu pada jari-jari tengah dinding bola.</p>
  <h4>Poin bahasan</h4><p>T(r) = T1 - (T1 - T2) x (1/r1 - 1/r) / (1/r1 - 1/r2); fluks panas q'' menurun cepat ~ 1/r^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Hyperbolic Temperature Profile: profil suhu 1D bola yang dipengaruhi pertumbuhan luas permukaan kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu jatuh jauh lebih tajam di lapisan dalam dibanding lapisan luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tangki r1=1 m, r2=2 m dengan T1=100 C dan T2=0 C memiliki suhu di r=1,5 m sebesar T = 100 - 100*(1 - 1/1,5)/(1 - 0,5) = 33,3 C. Latihan: mengapa fluks panas di luar r=2 m tepat 1/4 fluks di dalam r=1 m (kunci: karena luas permukaan 4 pi r^2 menjadi 4x lipat).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gangguan dudukan kaki tangki.</p>
  <h4>Keterkaitan</h4><p>Memperkuat perbandingan tiga profil suhu (linear, ln, 1/r). Sumber: Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Tangki Bola Komposit dan Aplikasi Kriogenik (LNG/LN2)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebocoran panas masuk ke tangki bulat berlapis isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju panas masuk (boil-off heat leak) dengan laju penguapan kriogenik sederhana.</p>
  <h4>Poin bahasan</h4><p>R_tot = R_tangki + R_insulasi + R_conv_luar; alasan tangki LNG/LN2 sering berbentuk bola (luas permukaan/volume minimum).</p>
  <h4>Definisi &amp; notasi</h4><p>Surface-to-Volume Ratio: bola memiliki luas permukaan paling kecil untuk volume simpanan tertentu sehingga meminimalkan kebocoran panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>A / V bola = 3 / R (paling kecil di antara seluruh bentuk 3D tertutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tangki bola LN2 (delta_T = 220 K, R_tot = 0,44 K/W) menerima kebocoran panas q = 500 W. Dengan kalor penguapan ~200 kJ/kg, laju boil-off = 0,5 / 200 = 0,0025 kg/s (9 kg/jam). Latihan: mengapa bola dipilih untuk tangki kriogenik tekanan (kunci: sekaligus kuat terhadap tekanan dan paling kecil luas perpindahan panasnya).</p>
  <h4>Batas Cakupan</h4><p>Insulasi vakum kriogenik MLI dibahas sekilas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata dari rumus bola 7A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Bola dalam Media Tak Terhingga (Shape Factor Sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Memahami nilai batas R_sph ketika jari-jari luar r2 menuju tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hambatan konduksi dari tangki/kapsul bulat terpendam di dalam tanah.</p>
  <h4>Poin bahasan</h4><p>Limit r2 -&gt; inf: R_sph = 1 / (4 pi k r1); batas bawah panas yang tetap berhingga!</p>
  <h4>Definisi &amp; notasi</h4><p>Infinite-Medium Resistance: hambatan konduksi tunak bola kecil di dalam media homogen luas.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = 4 x pi x k x r1 x (T1 - T_inf).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: probe bulat r1=0,05 m (T1=60 C) terpendam dalam tanah (k=1,5 W/m.K, T_inf=20 C) melepas q = 4 pi x 1,5 x 0,05 x 40 = 37,7 W. Latihan: apakah silinder panjang memiliki limit berhingga serupa saat r2-&gt;inf (kunci: tidak, ln(inf) menuju tak hingga).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika jauh dari permukaan tanah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perbedaan unik bola vs silinder. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ringkas Tiga Geometri 1D (Bidang, Silinder, Bola)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus R_cond dan profil T(r) dalam satu tabel hafalan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak pernah tertukar rumus antara dinding, pipa, dan tangki bola.</p>
  <h4>Poin bahasan</h4><p>Bidang: L/(kA), profil linear; Silinder: ln(r2/r1)/(2 pi k L), profil ln(r); Bola: (r2-r1)/(4 pi k r1 r2), profil 1/r.</p>
  <h4>Definisi &amp; notasi</h4><p>Geometry Reference Trio: tiga rumus fundamental konduksi tunak 1D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dimensi: ketiga rumus wajib menghasilkan satuan K/W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menukar rumus silinder dan bola langsung menghasilkan galat dimensi m^-1. Latihan: sebutkan geometri mana yang memiliki laju perubahan fluks q'' paling cepat sepanjang r (kunci: bola, karena q'' ~ 1/r^2).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok geometri dasar menuju radius kritis Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi modal utama analisis radius kritis Bab 8. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Radius Kritis Insulasi</h2></summary>
<p><strong>Catatan:</strong> Fenomena unik saat menambah isolasi pada kabel/pipa kecil justru menaikkan kehilangan panas.</p>
  <details>
  <summary><h3>A. Turunan Radius Kritis Silinder (r_cr = k / h)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa resistansi total pipa kecil dapat menurun saat insulasi awal ditambahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus r_cr,cyl = k_ins / h_out dari syarat dR_tot/dr = 0.</p>
  <h4>Poin bahasan</h4><p>Konflik antara kenaikan R_cond (ln(r/r1)) vs penurunan R_conv (1/(h*2*pi*r)); titik maksimum kehilangan panas di r = k/h.</p>
  <h4>Definisi &amp; notasi</h4><p>Critical Radius of Insulation: jari-jari luar insulasi yang menghasilkan laju kehilangan panas maksimum (bukan minimum!).</p>
  <h4>Rumus &amp; prosedur</h4><p>r_cr,cyl = k / h (silinder); untuk insulasi yang diinginkan, pipa harus lebih besar dari r_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: insulasi karet (k = 0,15 W/m.K) di udara alami (h = 10 W/m^2.K) memiliki r_cr = 0,15 / 10 = 0,015 m (15 mm). Kabel berjari-jari 3 mm akan melepas panas LEBIH BANYAK saat dibungkus karet hingga radius 15 mm! Latihan: hitung r_cr untuk k = 0,04 W/m.K dan h = 8 W/m^2.K (kunci: 5 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan pada pipa/kabel kecil; jarang terjadi pada pipa industri besar.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung gabungan konduksi Bab 6C dan batas konveksi. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3; Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Radius Kritis pada Bola (r_cr = 2k / h)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan radius kritis geometri bola terhadap silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung r_cr,sph = 2k / h untuk kapsul atau tangki bulat kecil.</p>
  <h4>Poin bahasan</h4><p>Faktor pengali 2 akibat pertumbuhan luas permukaan bola lebih cepat (4 pi r^2).</p>
  <h4>Definisi &amp; notasi</h4><p>Spherical Critical Radius: r_cr,sph = 2 x k / h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada k dan h identik, radius kritis bola selalu tepat 2x radius kritis silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kapsul kecil dilapisi plastik (k=0,20 W/m.K) di udara h=10 W/m^2.K memiliki r_cr = 2 x 0,20 / 10 = 0,04 m (40 mm). Latihan: hitung r_cr,sph untuk k=0,04 dan h=8 (kunci: 10 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perubahan nilai h terhadap radius.</p>
  <h4>Keterkaitan</h4><p>Melengkapi radius kritis silinder 8A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Kabel Listrik Kecil Diuntungkan oleh r_cr</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fenomena radius kritis untuk mendinginkan kabel arus tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan insulasi tipis PVC pada kabel listrik membantu pembuangan panas sekaligus proteksi sengatan.</p>
  <h4>Poin bahasan</h4><p>Pipa uap (ingin rugi panas minimum -> pakai k kecil dan r1 &gt; r_cr); Kabel listrik (ingin dingin -> r_cr &gt; r1 menguntungkan).</p>
  <h4>Definisi &amp; notasi</h4><p>Beneficial Heat Dissipation: efek positif penambahan luas permukaan konveksi selubung kabel yang melampaui tambahan hambatan konduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika r1 &lt; r_cr, maka menambah insulasi menaikkan q hingga r = r_cr; setelah r &gt; r_cr, q baru mulai turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel tembaga radius 2 mm yang dibungkus selubung PVC (k=0,18, h=12 -&gt; r_cr=15 mm) hingga radius 4 mm menjadi lebih dingin saat dialiri arus penuh. Latihan: apakah pipa uap industri radius 100 mm dengan busa k=0,04 (h=10) terganggu oleh r_cr (kunci: tidak, karena r_cr = 4 mm jauh di bawah 100 mm).</p>
  <h4>Batas Cakupan</h4><p>Asumsi h konstan saat diameter berubah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sisi aplikasi ganda fisika perpindahan panas. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Peran Nilai h dan Angin Luar terhadap r_cr</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bahwa angin kencang memperkecil nilai radius kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran r_cr saat kondisi berubah dari konveksi alami ke konveksi paksa.</p>
  <h4>Poin bahasan</h4><p>Konveksi alami (h ~ 5-15 W/m^2.K -&gt; r_cr besar); konveksi paksa (h ~ 50-100 W/m^2.K -&gt; r_cr sangat kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Convective Shift: kenaikan h luar langsung menekan nilai r_cr = k/h sehingga efek kenaikan rugi panas menghilang pada angin kencang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika h naik 5x, maka r_cr turun menjadi 1/5 nilainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: isolasi k=0,10 W/m.K memberi r_cr = 20 mm di udara tenang (h=5), namun menyusut ke r_cr = 2 mm di angin kencang (h=50). Latihan: kapan r_cr bisa diabaikan sama sekali pada pipa kecil (kunci: ketika terbungkus material ber-k sangat rendah dan terpapar h tinggi).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan nilai h rinci berada di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjaga realitas kondisi lingkungan luar. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Desain Isolasi Pipa Kecil</h3></summary>
  <p><strong>Catatan:</strong> Langkah praktis mengecek apakah penambahan isolasi benar-benar menurunkan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan R_tot sebelum dan sesudah isolasi pada pipa kecil.</p>
  <h4>Poin bahasan</h4><p>Hitung r_cr = k/h -&gt; bandingkan dengan r1 -&gt; bila r1 &lt; r_cr, pastikan r2 cukup besar melewati titik impas.</p>
  <h4>Definisi &amp; notasi</h4><p>Breakeven Radius: radius luar r2 &gt; r_cr di mana laju kehilangan panas akhirnya turun kembali ke nilai pipa telanjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q_telanjang dan q_terisolasi langsung untuk memastikan tujuan penghematan energi tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambah isolasi tipis 2 mm pada pipa kecil yang belum melewati breakeven justru membuang biaya tanpa menghemat panas. Latihan: sebutkan syarat pertama agar setiap tambahan isolasi pasti menurunkan rugi panas (kunci: jari-jari dalam r1 &gt;= r_cr).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok geometri radial sebelum resistansi kontak Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju resistansi kontak termal Bab 9. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Resistansi Kontak Termal</h2></summary>
<p><strong>Catatan:</strong> Hambatan tersembunyi di antarmuka dua permukaan padat yang bersentuhan.</p>
  <details>
  <summary><h3>A. Asal Fisik Resistansi Kontak: Kekasaran Mikro dan Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan dua pelat logam rata tetap mengalami loncatan suhu di bidang kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa kontak nyata hanya terjadi di puncak kekasaran (asperities), sedangkan sisanya terisi udara.</p>
  <h4>Poin bahasan</h4><p>Rasio luas kontak nyata (&lt; 2-5%) terhadap luas semu; loncatan suhu delta_T_c pada antarmuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Contact Resistance (R''_t,c): hambatan panas per satuan luas di sambungan dua benda padat (R''_t,c = delta_T_c / q'').</p>
  <h4>Rumus &amp; prosedur</h4><p>delta_T_c = q'' x R''_t,c; nilai sangat dipengaruhi kekasaran, tekanan jepit, dan jenis fluida pengisi celah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: fluks panas q'' = 100.000 W/m^2 melewati sambungan chip-heatsink dengan R''_t,c = 2,0e-4 m^2.K/W menghasilkan loncatan suhu delta_T_c = 20 K! Latihan: mengapa loncatan suhu terjadi meski kedua permukaan tampak rapat (kunci: celah mikro terisi udara ber-k sangat rendah).</p>
  <h4>Batas Cakupan</h4><p>Menjadi pengantar bagi kontak sirip-basis di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Melengkapi asumsi kontak sempurna pada dinding berlapis Bab 4. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Pengaruh: Tekanan Jepit, Kekasaran, dan Kekerasan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tiga tuas mekanis untuk menurunkan hambatan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui dampak menaikkan tekanan baut dan menghaluskan permukaan.</p>
  <h4>Poin bahasan</h4><p>Tekanan tinggi meratakan puncak mikro; material lunak (Al/Cu) lebih rapat dari baja keras; efek ruang vakum (R_c naik drastis).</p>
  <h4>Definisi &amp; notasi</h4><p>Contact Pressure Effect: semakin besar gaya jepit antarmuka, semakin luas bidang kontak logam-ke-logam sehingga R''_t,c turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada lingkungan vakum (satelit), tidak ada konduksi gas di celah sehingga R''_t,c melonjak berkali-kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua balok aluminium pada vakum memiliki R''_t,c jauh lebih besar dibanding saat berada di udara bertekanan 1 atm. Latihan: sebutkan 2 cara mekanis menurunkan resistansi kontak (kunci: haluskan kekasaran permukaan dan naikkan tekanan jepit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model deformasi plastis kontak Greenwood-Williamson penuh.</p>
  <h4>Keterkaitan</h4><p>Penting untuk pemasangan sensor suhu dan komponen daya. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Material Antarmuka Termal (TIM: Thermal Paste, Pad, Foil)</h3></summary>
  <p><strong>Catatan:</strong> Menggantikan udara pengisi celah dengan bahan konduktif lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan pasta termal tipis justru jauh lebih baik daripada lapisan terlalu tebal.</p>
  <h4>Poin bahasan</h4><p>Thermal grease (pasta silikon), phase-change pad, graphite sheet; peran TIM hanya mengisi celah mikro (k_TIM ~ 1-10 W/m.K &gt;&gt; k_udara 0,026).</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Interface Material (TIM): lapisan tipis fleksibel yang mengusir udara keluar dari lembah kekasaran permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>R''_TIM = L_TIM / k_TIM (ingat: k_TIM tetap lebih kecil dari k tembaga/aluminium sehingga ketebalan berlebih justru menghambat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: lapisan pasta termal tebal 0,05 mm (k=2 W/m.K) memiliki R'' = 2,5e-5 m^2.K/W, sedangkan jika terlalu tebal 0,5 mm melonjak 10x menjadi 2,5e-4 m^2.K/W. Latihan: mengapa olesan pasta termal tebal berbahaya bagi CPU (kunci: k pasta jauh di bawah logam sehingga menambah hambatan konduksi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain heat sink elektronik penuh (milik Buku 47).</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis terbaik dari konsep 9A-9B. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Memasukkan R_c ke Rangkaian Dinding Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan elemen resistor kontak di antara dua lapisan dinding seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi apakah R_c signifikan atau boleh diabaikan.</p>
  <h4>Poin bahasan</h4><p>R_tot = R1 + R_c + R2; signifikan pada sambungan logam-logam, kecil pada dinding isolator tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Contact Significance Check: bandingkan nilai R''_t,c terhadap jumlah L/k seluruh lapisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pelat logam tipis berfluks panas tinggi, R''_t,c sering menjadi penyumbang penurunan suhu terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dua pelat Al 1 cm (L/k masing-masing 5e-5) dijepit dengan R''_t,c = 2e-4 m^2.K/W -&gt; R_tot = 3e-4 (sambungan kontak menyumbang 66,7% total hambatan!). Latihan: apakah R_c perlu diperhitungkan pada dinding busa 20 cm (kunci: biasanya diabaikan karena R_busa = 5-8 m^2.K/W jauh lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Tetap wajib diuji jika ada celah udara makro.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan model dinding seri Bab 4. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Baik Pemasangan Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa sederhana saat merakit sambungan pendinginan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan permukaan bersih, rata, bertekanan cukup, dan memakai TIM tipis.</p>
  <h4>Poin bahasan</h4><p>Bersihkan oksida/minyak; cek kerataan; aplikasikan TIM tipis merata; kencangkan baut merata secara silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Assembly Hygiene: langkah perakitan sederhana yang mencegah lonjakan suhu akibat pemasangan buruk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah perakitan, verifikasi beda suhu delta_T_c dengan termometer IR atau termokopel pada beban uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengencangkan ulang baut pendingin daya secara menyilang menurunkan suhu kerja komponen sebesar 8 C. Latihan: sebutkan 3 penyebab tingginya resistansi kontak pada perakitan baru (kunci: permukaan kotor/tergores, tekanan kurang rata, dan lapisan TIM terlalu tebal).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab kontak menuju sumber panas internal Bab 10-12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar sambungan sirip di Buku 38. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sumber Panas Internal pada Dinding Bidang</h2></summary>
<p><strong>Catatan:</strong> Profil suhu parabolik akibat pemanasan Joule, reaksi eksotermik, atau nuklir.</p>
  <details>
  <summary><h3>A. Persamaan Difusi dengan Pembangkitan Panas Seragam (q_dot)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan distribusi suhu parabolik pada pelat tebal 2L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arti satuan q_dot (W/m^3) dan bentuk solusi umum.</p>
  <h4>Poin bahasan</h4><p>d^2T/dx^2 + q_dot / k = 0; T(x) = -(q_dot / 2k) x^2 + C1 x + C2.</p>
  <h4>Definisi &amp; notasi</h4><p>Volumetric Heat Generation (q_dot): laju energi termal yang lahir di dalam volume benda per detik per meter kubik (W/m^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pelat dengan pemanasan internal simetris: T(x) = T_s + (q_dot x L^2 / (2k)) x [1 - (x/L)^2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat 2L = 0,04 m (L = 0,02 m, k = 20 W/m.K) dengan q_dot = 1,0e6 W/m^3 dan T_s = 100 C memiliki kenaikan puncak delta_T = 1e6 x (0,02)^2 / (2 x 20) = 10 C (T_max = 110 C). Latihan: berapa kenaikan puncak bila q_dot digandakan (kunci: 20 C).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk q_dot seragam, tunak, dan k konstan.</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan difusi Bab 3A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Kasus Batas Simetris dan Lokasi Suhu Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu puncak tepat di bidang tengah pelat x = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa fluks panas keluar di kedua muka sama dengan separuh total daya terbangkit.</p>
  <h4>Poin bahasan</h4><p>dT/dx = 0 di x = 0; T_max = T_s + q_dot L^2 / (2k); q_out_per_muka = q_dot x L x A.</p>
  <h4>Definisi &amp; notasi</h4><p>Symmetric Peak Temperature: titik terpanas benda selalu terjadi pada bidang adiabatik tengah ketika kedua muka bersuhu sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_total = q_dot x (2 L A); masing-masing permukaan membuang tepat q_dot x L x A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari contoh 10A, bila luas satu sisi A = 1 m^2, total daya terbangkit = 1e6 x 0,04 x 1 = 40.000 W (20 kW keluar kiri, 20 kW keluar kanan). Latihan: berapa suhu permukaan T_s bila terpapar fluida T_inf = 40 C dengan h = 500 W/m^2.K (kunci: 40 + 20.000/500 = 80 C).</p>
  <h4>Batas Cakupan</h4><p>Asumsi simetri kedua permukaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan q_dot dengan suhu batas aman material. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Batas Tidak Simetris (T1 != T2)</h3></summary>
  <p><strong>Catatan:</strong> Mencari letak suhu maksimum saat kedua permukaan dinding memiliki suhu berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus lokasi x_max dari syarat dT/dx = 0.</p>
  <h4>Poin bahasan</h4><p>T_max bergeser mendekati sisi yang lebih panas; fraksi panas ke kiri vs kanan tidak lagi 50:50.</p>
  <h4>Definisi &amp; notasi</h4><p>Asymmetric Generation Profile: parabola dengan puncak bergeser menuju permukaan bersuhu lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>dT/dx = 0 -&gt; x_max bergeser sebesar delta = k(T1 - T2) / (q_dot x 2L) dari tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sisi kiri terisolasi sempurna (adiabatik, q=0), maka x_max berada tepat di sisi kiri tersebut dan seluruh panas keluar lewat sisi kanan. Latihan: ke arah mana puncak suhu bergeser jika T_kanan &gt; T_kiri (kunci: bergeser ke kanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemanasan bervariasi menurut posisi q_dot(x).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus simetris 10B. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan q_dot dari Pemanasan Listrik (Efek Joule)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah daya listrik I^2 R menjadi sumber panas volumetrik W/m^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung q_dot pada elemen pemanas pelat, baterai, atau busbar tembaga.</p>
  <h4>Poin bahasan</h4><p>q_dot = (I^2 x R_elec) / Volume = rho_elec x J^2; neraca energi tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Joule Heat Generation: konversi langsung energi listrik menjadi panas di dalam konduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_dot = P_elec / (A x tebal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: elemen pemanas pelat (tebal 2 mm, luas 0,5 m^2 -&gt; Vol = 0,001 m^3) menyerap daya 2.000 W -&gt; q_dot = 2000 / 0,001 = 2,0e6 W/m^3. Latihan: hitung q_dot bila daya 500 W tersebar dalam volume 0,0002 m^3 (kunci: 2,5e6 W/m^3).</p>
  <h4>Batas Cakupan</h4><p>Arahkan konduksi transien pemanasan awal ke buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata pada pemanas listrik dan elektronika daya. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Larangan Memakai Analogi Resistansi Sederhana Saat Ada q_dot</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan fluks panas tidak konstan sepanjang dinding berpembangkitan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan fatal memakai R = L/(kA) dari T_max ke T_s.</p>
  <h4>Poin bahasan</h4><p>q(x) naik linear dari 0 (di tengah) menjadi q_dot*L*A (di permukaan); faktor 1/2 muncul pada profil parabolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-Uniform Flux Warning: analogi resistor seri hanya berlaku ketika q konstan di sepanjang media.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langsung solusi analitik parabolik T_max - T_s = q_dot L^2 / (2k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencoba memakai rumus dinding polos akan meleset tepat 2x lipat karena mengabaikan bahwa sebagian panas lahir dekat permukaan. Latihan: di mana lokasi fluks panas terbesar pada pelat berpembangkitan panas simetris (kunci: tepat di kedua permukaan luar x = +/- L).</p>
  <h4>Batas Cakupan</h4><p>Menutup dinding bidang menuju silinder dan bola ber-q_dot Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemodelan kabel listrik dan bahan bakar nuklir Bab 11. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sumber Panas Internal pada Silinder dan Bola</h2></summary>
<p><strong>Catatan:</strong> Menghitung suhu inti kawat listrik, batang bahan bakar, dan bola berpemanas.</p>
  <details>
  <summary><h3>A. Silinder Pejal dengan Pembangkitan Panas Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suhu inti pusat kawat arus tinggi atau batang bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung T(r) dan kenaikan suhu pusat T_0 - T_s.</p>
  <h4>Poin bahasan</h4><p>T(r) = T_s + (q_dot x R^2 / (4k)) x [1 - (r/R)^2]; total daya = q_dot x pi R^2 L.</p>
  <h4>Definisi &amp; notasi</h4><p>Cylinder Centerline Temperature: T_0 = T_s + q_dot x R^2 / (4k) (pembagi 4, bukan 2 seperti dinding bidang!).</p>
  <h4>Rumus &amp; prosedur</h4><p>q_out = q_dot x pi R^2 L = h x (2 pi R L) x (T_s - T_inf) -&gt; T_s = T_inf + q_dot R / (2h).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kawat tembaga (R=0,005 m, k=400 W/m.K) dengan q_dot = 1,6e7 W/m^3 -&gt; T_0 - T_s = 1,6e7 x 2,5e-5 / 1600 = 0,25 C (hampir seragam!). Latihan: hitung T_0 - T_s bila material diganti baja tahan karat k=16 W/m.K (kunci: 6,25 C).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk silinder panjang tunak tanpa gradien aksial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A pada geometri silinder. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Bola Pejal dengan Pembangkitan Panas Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu pusat buah, pelet reaksi, atau inti bola berpemanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung T_0 - T_s = q_dot R^2 / (6k) dan membandingkan faktor pembagi 2, 4, 6.</p>
  <h4>Poin bahasan</h4><p>T(r) = T_s + (q_dot x R^2 / (6k)) x [1 - (r/R)^2]; pembagi: bidang (2), silinder (4), bola (6).</p>
  <h4>Definisi &amp; notasi</h4><p>Sphere Center Temperature: T_0 = T_s + q_dot x R^2 / (6k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu permukaan: T_s = T_inf + q_dot x R / (3h).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelet bulat R = 0,02 m, k = 1,0 W/m.K, q_dot = 3,0e5 W/m^3 memiliki T_0 - T_s = 3e5 x 0,0004 / 6 = 20 C. Latihan: pada R, k, dan q_dot sama, bentuk mana yang suhu pusatnya paling rendah (kunci: bola, karena pembagi 6 terbesar dan A/V paling baik).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup reaksi kimia bergantung suhu (Arrhenius).</p>
  <h4>Keterkaitan</h4><p>Menyatukan tiga rumus pembangkitan panas klasik. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Silinder Berongga dengan Sumber Panas Internal</h3></summary>
  <p><strong>Catatan:</strong> Memahami konsep batang pipa pemanas yang didinginkan dari dalam dan/atau luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan neraca energi untuk memverifikasi fluks panas masuk dan keluar.</p>
  <h4>Poin bahasan</h4><p>Profil suhu log-parabolik; kasus adiabatik di dalam (panas keluar luar) vs adiabatik di luar (panas keluar dalam).</p>
  <h4>Definisi &amp; notasi</h4><p>Hollow Generating Cylinder: tabung berdinding tebal tempat energi lahir di dalam ketebalan dindingnya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total q terbangkit = q_dot x pi (r2^2 - r1^2) x L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gulungan kumparan motor besar yang didinginkan oleh jaket air luar memodelkan dinding kumparan sebagai silinder berongga berpemanas. Latihan: hitung volume pemanasan per meter untuk r1=2 cm, r2=4 cm (kunci: pi*(0,0016-0,0004) = 0,00377 m^3/m).</p>
  <h4>Batas Cakupan</h4><p>Persamaan log-parabolik rinci dirujuk ke Bergman Lampiran C.</p>
  <h4>Keterkaitan</h4><p>Pengayaan aplikasi motor dan pemanas industri. Sumber: Bergman dkk. (2020), ed. ke-8, Lampiran C.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Batas Suhu Aman Isolasi Kabel dan Inti Baterai</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan termal akibat suhu inti melampaui batas material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung arus maksimum aman dari batas suhu pusat T_max.</p>
  <h4>Poin bahasan</h4><p>T_max = T_inf + q_dot R/(2h) + q_dot R^2/(4k); pengaruh pendinginan luar h terhadap T_max.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Runaway Threshold: batas suhu inti di mana material isolasi atau elektrolit mulai terdegradasi cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenaikan h luar langsung menurunkan T_s dan T_0 secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas pendingin menaikkan h pada sel baterai silinder dari 8 ke 40 W/m^2.K sehingga lonjakan suhu permukaan turun 5x lipat. Latihan: faktor mana yang biasanya paling besar menahan panas pada kabel tembaga tipis (kunci: konveksi luar h, bukan konduksi internal k).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas elektrokimia baterai lithium-ion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 11A dengan rekayasa produk. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Ringkas Perbandingan 2 - 4 - 6 pada Heat Generation</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus T_0 - T_s dan T_s - T_inf untuk tiga geometri simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempermudah pengecekan cepat saat ujian atau estimasi awal desain.</p>
  <h4>Poin bahasan</h4><p>Bidang (2k, h); Silinder (4k, 2h); Bola (6k, 3h); konsistensi dimensi K pada seluruh rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Factor 2-4-6 Rule: pola geometris elegan dari rasio volume terhadap luas permukaan (V/A = L, R/2, R/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_s - T_inf = (q_dot / h) x (V / A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: V/A bola adalah R/3 sehingga langsung memberi T_s - T_inf = q_dot R / (3h). Latihan: verifikasi V/A silinder panjang berjari-jari R (kunci: (pi R^2 L)/(2 pi R L) = R/2).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok pembangkitan panas menuju bab transien singkat &amp; insulasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemodelan termal sebelum Bab 12-13. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Konduksi Tak Tunak (Lumped Capacitance)</h2></summary>
<p><strong>Catatan:</strong> Mengenali batas kapan suhu benda padat dapat dianggap seragam terhadap waktu.</p>
  <details>
  <summary><h3>A. Bilangan Biot (Bi) sebagai Kriteria Keseragaman Suhu</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan tahanan internal benda boleh diabaikan dibanding tahanan konveksi luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Bi = h x L_c / k dan membandingkannya dengan ambang 0,1.</p>
  <h4>Poin bahasan</h4><p>Panjang karakteristik L_c = V / A_s; Bi &lt; 0,1 menandakan galat suhu internal &lt; 5%.</p>
  <h4>Definisi &amp; notasi</h4><p>Biot Number (Bi): perbandingan antara resistansi konduksi di dalam benda terhadap resistansi konveksi di permukaan benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bi = (h x L_c) / k; L_c = Volume / Luas_permukaan_konveksi (bola: R/3, silinder: R/2, pelat 2 sisi: L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bola baja kecil (R = 0,01 m -&gt; L_c = 0,00333 m, k = 45 W/m.K) didinginkan udara h = 30 W/m^2.K memiliki Bi = (30 x 0,00333) / 45 = 0,0022 (&lt;&lt; 0,1, valid!). Latihan: apakah bola kaca (k=1) pada kondisi sama juga valid (kunci: Bi = 0,10, tepat di batas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bagan Heisler atau solusi deret Fourier penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk ringan ke konduksi transien sebelum numerik Buku 46. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Model Peluruhan Eksponensial dan Konstanta Waktu Termal (tau)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu pendinginan atau pemanasan benda padat bila Bi &lt; 0,1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan (T(t) - T_inf)/(T_i - T_inf) = exp(-t / tau).</p>
  <h4>Poin bahasan</h4><p>tau = (rho x V x c_p) / (h x A_s) = R_conv x C_th; setelah t = tau beda suhu tersisa 36,8%.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Time Constant (tau): waktu yang dibutuhkan sistem lumped agar beda suhu awal meluruh sebesar 63,2% (menjadi e^-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>t = -tau x ln[(T(t) - T_inf) / (T_i - T_inf)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: benda dengan tau = 100 s didinginkan dari 100 C di udara 20 C; pada t = 100 s suhunya = 20 + 80*exp(-1) = 49,4 C. Latihan: berapa lama mencapai 28 C (kunci: ln(8/80) = -2,303 -&gt; t ~ 230 s).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila Bi &lt; 0,1 dan h, T_inf konstan.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk menghitung waktu respons termokopel dan pendinginan quenching. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Waktu Respons Sensor Suhu (Termokopel/RTD)</h3></summary>
  <p><strong>Catatan:</strong> Memilih selubung sensor tipis agar pembacaan suhu cepat mengikuti proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ukuran probe D dan kapasitas panas terhadap keterlambatan pembacaan.</p>
  <h4>Poin bahasan</h4><p>Kecilkan massa jenis/volume (probe kecil); besarkan h aliran; aturan praktis 5*tau untuk mencapai 99,3% nilai akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>5-Tau Settling Rule: setelah 5 konstanta waktu, respons sensor telah mencapai 99,3% dari perubahan suhu tangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>exp(-5) = 0,0067 -&gt; kesalahan sisa tinggal 0,67%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: termokopel dengan tau = 2 s membutuhkan waktu sekitar 10 s (5 x 2) untuk benar-benar membaca suhu cairan baru dengan akurat. Latihan: berapa sisa galat persen setelah 3*tau (kunci: exp(-3) ~ 5%).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan desain elektronik pembacaan sensor (Bidang Kontrol/PLC).</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis paling umum model lumped capacitance. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Bilangan Biot (Bi) vs Bilangan Nusselt (Nu)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kekeliruan paling sering antara dua bilangan yang rumusnya terlihat mirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konduktivitas benda padat (k_solid) vs konduktivitas fluida (k_fluid).</p>
  <h4>Poin bahasan</h4><p>Bi = h L / k_solid (rasio dalam benda); Nu = h L / k_fluid (rasio di dalam fluida untuk Buku 39).</p>
  <h4>Definisi &amp; notasi</h4><p>Solid vs Fluid Distinction: satu huruf indeks (s vs f) membedakan apakah kita menganalisis benda padat atau lapisan batas fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bi &lt; 0,1 artinya benda padat isotermal; Nu selalu &gt;= 1 (konveksi mempercepat transfer dibanding konduksi fluida diam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bola tembaga di udara, Bi bisa 0,001 sementara Nu bisa mencapai 50. Latihan: konduktivitas siapa yang dipakai pada bilangan Biot (kunci: benda padat k_solid).</p>
  <h4>Batas Cakupan</h4><p>Detail Nu dibahas tuntas pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan pengingat penting menuju Buku 39. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Beralih ke Solusi Numerik (Buku 46)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari batas analisis analitik 1D saat geometri kompleks atau Bi &gt;= 0,1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan insinyur menggunakan metode beda hingga atau FEA termal.</p>
  <h4>Poin bahasan</h4><p>Geometri 2D/3D tak beraturan; sifat k(T) sangat non-linear; Bi &gt;= 0,1 pada transien cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Numerical Transition Point: titik di mana waktu penurunan rumus analitik jauh lebih besar dari pemodelan numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model analitik untuk validasi orde besaran; gunakan numerik (Buku 46) untuk detail medan suhu kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanasan blok mesin cor berongga memerlukan FEA termal (Buku 46), namun estimasi waktu dingin baut kecil cukup dengan lumped capacitance. Latihan: sebutkan 1 syarat wajib memakai model lumped capacitance (kunci: Bi &lt; 0,1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi matriks beda hingga (milik Buku 46).</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan Buku 37 terhadap Buku 46. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4 &amp; 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Insulasi Panas dan Kriogenik (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Pemilihan bahan isolasi suhu tinggi, dingin, dan pengenalan MLI vakum.</p>
  <details>
  <summary><h3>A. Klasifikasi Isolator Suhu Rendah, Menengah, dan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memilih jenis isolasi sesuai suhu operasi maksimum dan lingkungan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan busa polimer, wol mineral, kalsium silikat, dan bata refraktori.</p>
  <h4>Poin bahasan</h4><p>Cold/HVAC (-50..100 C: PU/elastomer); Menengah (100..600 C: glass/mineral wool); Tinggi (&gt;600 C: ceramic fiber/refraktori).</p>
  <h4>Definisi &amp; notasi</h4><p>Service Temperature Limit: batas suhu maksimum tempat isolator tetap stabil secara struktural tanpa meleleh atau terbakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu beri margin suhu minimal 15-20% di bawah batas atas pabrikan isolator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang busa poliuretan pada pipa uap 250 C akan melelehkannya; gunakan mineral wool atau kalsium silikat. Latihan: sebutkan 1 contoh isolator untuk tungku 1.000 C (kunci: serat keramik atau bata refraktori).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi ketahanan api bangunan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat material Bab 2D ke seleksi lapangan. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Insulasi Kriogenik dan Multilayer Insulation (MLI)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tantangan menjaga gas cair (-150 hingga -269 C) tetap dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan udara biasa harus dikosongkan (vakum) untuk menekan konduksi gas.</p>
  <h4>Poin bahasan</h4><p>Vakum menekan konduksi &amp; konveksi gas; MLI (lapisan foil aluminium + spacer) menekan radiasi; k_eff bisa ~1e-4 W/m.K.</p>
  <h4>Definisi &amp; notasi</h4><p>MLI (Superinsulation): tumpukan puluhan lapis selimut pemantul tipis di ruang vakum untuk menekan ketiga modus perpindahan panas sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tekanan vakum tinggi (&lt; 10^-3 Pa), nilai k_eff MLI bisa ratusan kali lebih rendah daripada busa kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: termos vakum modern dan tangki satelit mengandalkan ruang hampa berlapis reflektif agar nitrogen cair bertahan berhari-hari. Latihan: mengapa busa biasa tidak memadai untuk penyimpanan helium cair (4 K) (kunci: nilai k masih terlalu tinggi dan gas dapat membeku di dalam pori).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan radiasi mendalam milik Buku 41.</p>
  <h4>Keterkaitan</h4><p>Melengkapi studi tangki kriogenik bola Bab 7C. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2 &amp; 3.</p>
  </details>
  <details>
  <summary><h3>C. Ketebalan Ekonomis Insulasi (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Memahami keseimbangan antara biaya investasi isolasi dan nilai penghematan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali titik optimum di mana biaya total (investasi + rugi panas tahunan) mencapai minimum.</p>
  <h4>Poin bahasan</h4><p>Biaya bahan naik linear terhadap tebal; rugi energi turun hiperbolik (1/L); hukum diminishing returns.</p>
  <h4>Definisi &amp; notasi</h4><p>Economic Thickness: ketebalan insulasi di mana penghematan energi tambahan tepat sebanding dengan biaya tambahan lapisan isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya_total(L) = Biaya_modal(L) + Biaya_rugi_energi(L) -&gt; minimum di d(Biaya_total)/dL = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan isolasi pipa uap dari 0 ke 5 cm menghemat 90% rugi panas; dari 5 ke 10 cm hanya menambah hemat 4-5%. Latihan: mengapa isolasi pipa uap tidak dibuat setebal 1 meter (kunci: biaya investasi dan ruang tidak lagi sebanding dengan penghematan energi marjinal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis NPV/IRR finansial lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika Bab 4D dengan keputusan industri. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Kondensasi Permukaan pada Pipa Dingin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tebal isolasi minimum agar suhu permukaan luar di atas titik embun udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak terjadi tetesan air, korosi, atau jamur di sekitar pipa air dingin.</p>
  <h4>Poin bahasan</h4><p>Definisi dew point (T_dp); syarat T_surf_out &gt; T_dp + margin; peran vapor retarder.</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-Condensation Criterion: permukaan luar isolasi harus tetap lebih hangat dari suhu titik embun udara ruang agar uap tidak mengembun.</p>
  <h4>Rumus &amp; prosedur</h4><p>q_max = h_out x A x (T_amb - T_dp) -&gt; tentukan R_min yang menjaga q &lt;= q_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa dingin 5 C di ruang 30 C (T_dp = 24 C) dengan h_out = 10 W/m^2.K boleh memiliki fluks panas luar maks q'' = 10 x (30 - 24) = 60 W/m^2 -&gt; R''_tot &gt;= (30-5)/60 = 0,417 m^2.K/W. Latihan: jika k_ins = 0,035, kira-kira berapa tebal bidang minimum (kunci: ~0,035 x 0,317 = 11 mm, plus margin).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan psikrometrik rinci ada di rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata keamanan bangunan dari Bab 4B. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Terhadap Kelembapan dan Kerusakan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga performa jangka panjang isolasi dengan jaket pelindung aluminium/stainless.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui dampak air, UV, dan benturan fisik terhadap degradasi nilai k isolator.</p>
  <h4>Poin bahasan</h4><p>Cladding logam di luar ruang; penyegelan sambungan (sealant); drainase air hujan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jacketing / Cladding: pelindung luar isolator dari hujan, sinar UV, dan kerusakan mekanik pekerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolator basah bisa kehilangan lebih dari 50-80% efektivitas termalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa uap pabrik di luar ruang selalu dibungkus lembaran aluminium bergelombang agar hujan tidak meresap ke mineral wool. Latihan: sebutkan 1 efek jika jaket aluminium bocor di satu titik (kunci: air meresap, k naik tajam, dan memicu korosi bawah insulasi/CUI).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan insulasi menuju aplikasi shape factor 2D Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan wawasan praktis desain industri. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konduksi Shape Factor Sederhana (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan faktor bentuk S untuk kasus 2D/3D umum tanpa simulasi numerik penuh.</p>
  <details>
  <summary><h3>A. Definisi Konduksi Shape Factor (S)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju panas benda 2D/3D menggunakan satu angka geometri S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami rumus q = k x S x (T1 - T2) dan hubungannya dengan resistansi termal.</p>
  <h4>Poin bahasan</h4><p>Satuan S adalah meter (m); R_th = 1 / (k x S); ketersediaan tabel untuk puluhan geometri standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Conduction Shape Factor (S): parameter geometris murni yang merangkum hasil penyelesaian analitik/numerik 2D-3D tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = k x S x (T1 - T2); R_cond = 1 / (k x S).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa terpendam dengan S = 4,2 m di dalam tanah k = 1,5 W/m.K pada delta_T = 40 K mengalirkan q = 1,5 x 4,2 x 40 = 252 W. Latihan: hitung R_cond untuk kasus tersebut (kunci: 1/(1,5*4,2) = 0,159 K/W).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi tunak isotermal pada dua batas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan praktis antara 1D (Bab 4-7) dan numerik (Buku 46). Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4.</p>
  </details>
  <details>
  <summary><h3>B. Pipa Horizontal Terpendam di Dalam Tanah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan panas jalur pipa bawah tanah pada kedalaman z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus shape factor klasik untuk pipa terkubur sejajar permukaan tanah.</p>
  <h4>Poin bahasan</h4><p>S = 2 pi L / arccosh(2z / D); penyederhanaan S = 2 pi L / ln(4z / D) untuk z &gt; 1,5 D.</p>
  <h4>Definisi &amp; notasi</h4><p>Buried Pipe Heat Loss: estimasi rugi panas jaringan pemanas distrik bawah tanah atau kabel daya terkubur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk z &gt; 1,5 D: S ~ 2 x pi x L / ln(4z / D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa D = 0,2 m, L = 10 m terkubur di z = 1,0 m (tanah k = 1,2, delta_T = 50 K) -&gt; ln(4/0,2) = ln(20) = 2,996 -&gt; S = 20 pi / 2,996 = 20,97 m -&gt; q = 1,2 x 20,97 x 50 = 1.258 W. Latihan: bagaimana q berubah jika pipa dikubur lebih dalam (kunci: sedikit menurun karena resistansi tanah membesar).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanah homogen dengan kadar air merata.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung konsep shape factor 14A. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Bola Terpendam di Dalam Tanah Semi-Tak Terhingga</h3></summary>
  <p><strong>Catatan:</strong> Menaksir transfer panas tangki bulat bawah tanah dekat permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus S = 4 pi r / (1 - r / (2z)) dan mengamati batasnya saat z -&gt; inf.</p>
  <h4>Poin bahasan</h4><p>Saat z sangat dalam, kembali ke hasil Bab 7D (S = 4 pi r); makin dekat permukaan, rugi panas makin besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Near-Surface Sphere Correction: penyesuaian faktor bentuk bola karena keberadaan permukaan tanah isotermal.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = 4 pi r / [1 - r / (2z)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bola r = 0,5 m di kedalaman z = 1,0 m memiliki penyebut 1 - 0,5/2 = 0,75 -&gt; S = 2 pi / 0,75 = 8,38 m (naik 33% dibanding bola sangat dalam 6,28 m). Latihan: berapa S jika z = 2,5 m (kunci: 6,98 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gangguan tutup lubang akses tangki.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hasil Bab 7D untuk kondisi nyata. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4.</p>
  </details>
  <details>
  <summary><h3>D. Sudut dan Tepi Ruang Kotak (Tungku / Cold Room)</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan tambahan kehilangan panas akibat sudut 3D dan tepi 2D pada dinding tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali suku koreksi S_edge = 0,54 D dan S_corner = 0,15 L.</p>
  <h4>Poin bahasan</h4><p>Kotak 6 sisi: 6 bidang + 12 tepi (0,54*panjang) + 8 sudut (0,15*tebal dinding).</p>
  <h4>Definisi &amp; notasi</h4><p>Edge &amp; Corner Effect: tambahan jalur konduksi menyamping yang luput bila dinding kotak hanya dihitung sebagai 6 pelat terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>S_total = sum(A_i / L) + 0,54 x sum(D_edge) + 8 x (0,15 x L).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kotak kubus luar 1 m dengan tebal dinding 0,1 m (dalam 0,8 m) memiliki 12 tepi dalam 0,8 m dan 8 sudut -&gt; tambahan S_edge = 12*0,54*0,8 = 5,18 m, S_corner = 8*0,15*0,1 = 0,12 m. Latihan: mengapa mengabaikan tepi/sudut membuat beban pendingin cold room sedikit kurang (kunci: kehilangan panas aktual lewat sudut lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila dimensi sisi dalam &gt; 0,2 x tebal dinding.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketelitian audit energi ruang tertutup. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4; Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Pelat/Piringan Panas di Atas Permukaan Tanah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebocoran panas dasar tangki silinder yang duduk di atas tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan S = 4 r (atau 2 D) untuk piringan isotermal di atas media semi-tak terhingga.</p>
  <h4>Poin bahasan</h4><p>Aplikasi pondasi tangki panas, pelat pemanas di atas lantai beton.</p>
  <h4>Definisi &amp; notasi</h4><p>Isothermal Disk Shape Factor: S = 2 D (dengan D diameter piringan).</p>
  <h4>Rumus &amp; prosedur</h4><p>q = 2 x D x k_tanah x (T_dasar - T_tanah_jauh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dasar tangki D = 4 m (T_dasar = 60 C) di atas tanah (k = 1,0 W/m.K, T_inf = 20 C) melepas q = 2 x 4 x 1,0 x 40 = 320 W. Latihan: hitung q bila diameter tangki 8 m (kunci: 640 W, naik linear terhadap D bukan D^2!).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanpa lapisan insulasi dasar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunikan geometri 2D/3D terhadap skala panjang. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4.</p>
  </details>
  <details>
  <summary><h3>F. Kapan Shape Factor Tidak Cukup (Arah ke Buku 46)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui keterbatasan tabel shape factor saat ada sumber panas atau lebih dari dua suhu batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode numerik beda hingga bila syarat dua suhu isotermal tidak terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Tidak cocok untuk batas multi-suhu (&gt;2), k(T) ekstrem, atau geometri unik; arah ke metode numerik Buku 46.</p>
  <h4>Definisi &amp; notasi</h4><p>Shape Factor Limit: metode S gagal apabila terdapat 3 atau lebih permukaan dengan suhu berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode numerik (Buku 46) untuk kasus 2D/3D dengan banyak kondisi batas campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok mesin dengan 4 lubang pendingin bersuhu berbeda tidak bisa diselesaikan oleh satu angka S. Latihan: sebutkan syarat utama penggunaan rumus q = k S (T1 - T2) (kunci: tepat dua batas isotermal, tunak, k konstan, tanpa q_dot).</p>
  <h4>Batas Cakupan</h4><p>Menutup pengantar 2D menuju pengukuran k Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjaga batasan disiplin Buku 37 vs Buku 46. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengukuran Konduktivitas Termal (Dasar)</h2></summary>
<p><strong>Catatan:</strong> Prinsip alat ukur k material padat di laboratorium (Guarded Hot Plate &amp; Heat Flow Meter).</p>
  <details>
  <summary><h3>A. Metode Guarded Hot Plate (Pelat Panas Terjaga)</h3></summary>
  <p><strong>Catatan:</strong> Memahami metode standar absolut untuk mengukur k bahan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran pelat penjaga samping untuk memastikan aliran panas murni 1D ke arah vertikal.</p>
  <h4>Poin bahasan</h4><p>Pelat pemanas utama + cincin guard bersuhu identik; dua sampel simetris; pengukuran daya listrik Q dan delta_T.</p>
  <h4>Definisi &amp; notasi</h4><p>Guarded Hot Plate: alat uji standar untuk mengeliminasi kebocoran panas samping sehingga hukum Fourier 1D berlaku ketat.</p>
  <h4>Rumus &amp; prosedur</h4><p>k = (Q x L) / (2 x A x delta_T) (faktor 2 untuk dua sampel identik atas-bawah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dua sampel busa (L=0,04 m, A=0,1 m^2) menerima daya Q = 1,2 W pada delta_T = 6 K -&gt; k = (1,2 x 0,04) / (2 x 0,1 x 6) = 0,040 W/m.K. Latihan: mengapa guard ring harus bersuhu sama persis dengan pemanas utama (kunci: agar tidak ada fluks panas keluar ke arah samping).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail spesifikasi instrumen ASTM C177 penuh.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi nilai k tabel pada Bab 2. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2.</p>
  </details>
  <details>
  <summary><h3>B. Metode Komparatif (Cut-Bar / Batang Referensi)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur k logam dan keramik dengan menempatkan sampel seri bersama bahan referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung k sampel dari perbandingan gradien suhu karena fluks panas sama.</p>
  <h4>Poin bahasan</h4><p>k_sampel / k_ref = (dT/dx)_ref / (dT/dx)_sampel; kebutuhan pasta termal di bidang sambungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Comparative Method: teknik mengukur k material tidak diketahui dengan membandingkannya langsung terhadap material standar yang nilai k-nya pasti.</p>
  <h4>Rumus &amp; prosedur</h4><p>q'' sama -&gt; k_s = k_ref x (delta_T_ref / L_ref) / (delta_T_s / L_s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: batang referensi (k=50, L=0,05 m, delta_T=10 K) dipasang seri dengan sampel (L=0,05 m, delta_T=25 K) -&gt; k_s = 50 x (10 / 25) = 20 W/m.K. Latihan: hitung k_s jika delta_T sampel 5 K (kunci: 100 W/m.K).</p>
  <h4>Batas Cakupan</h4><p>Sensitif terhadap resistansi kontak (lihat Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hukum Fourier seri Bab 4 pada pengukuran. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian Pengukuran dan Kebocoran Panas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sumber galat eksperimen konduktivitas termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan dampak kehilangan panas ke lingkungan, kontak buruk, dan akurasi termokopel.</p>
  <h4>Poin bahasan</h4><p>Akurasi delta_T kecil (kesalahan 0,5 C pada delta_T 5 C = galat 10%); kelembapan sampel; drift waktu belum tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Steady-State Wait Time: menunggu hingga laju perubahan suhu nol sebelum mencatat pembacaan uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbesar delta_T secukupnya (selama k konstan) agar galat relatif sensor suhu mengecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan delta_T dari 4 C menjadi 20 C menurunkan kontribusi galat termokopel +/- 0,2 C dari 5% menjadi hanya 1%. Latihan: sebutkan 2 sumber galat terbesar pada uji batang konduksi logam (kunci: resistansi kontak antarmuka dan kebocoran panas samping).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas propagasi ketidakpastian statistik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek eksperimen menuju studi kasus terpadu Bab 16. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Perkiraan Cepat k dari Data Pengujian Pemanas Bidang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kembali nilai k efektif papan isolasi rumah tangga sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan konversi dari data daya, luas, tebal, dan suhu uji.</p>
  <h4>Poin bahasan</h4><p>Verifikasi satuan; cek kewajaran nilai terhadap tabel Bab 2B.</p>
  <h4>Definisi &amp; notasi</h4><p>Effective Slab k: rata-rata performa seluruh struktur sampel termasuk pengaruh pori dan sambungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_eff = (q x L) / (A x delta_T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: panel A=1 m^2, L=0,05 m dipasang di atas pemanas 30 W dan suhu selisih 30 K -&gt; k_eff = (30 x 0,05) / (1 x 30) = 0,050 W/m.K. Latihan: apakah nilai tersebut masuk kategori isolator baik (kunci: ya, mendekati mineral wool/EPS).</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada rugi samping besar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus 1B untuk evaluasi produk nyata. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Standar Pelaporan Nilai k pada Lembar Data Material</h3></summary>
  <p><strong>Catatan:</strong> Membaca spesifikasi k (atau Lambda) pada datasheet isolator komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa suhu uji rata-rata (mis. 10 C atau 25 C) dan kondisi kepadatan (density).</p>
  <h4>Poin bahasan</h4><p>Notasi Lambda (Eropa) = k (SI); ketergantungan pada density dan kelembapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Declared Thermal Conductivity: nilai k standar yang mencantumkan suhu rata-rata pengujian dan kepadatan material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bandingkan dua produk isolasi pada suhu uji rata-rata yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua produk glass wool memiliki Lambda 0,035 (pada 25 C) dan 0,042 (pada 100 C); belum tentu yang pertama lebih baik di suhu tinggi. Latihan: apa padanan simbol Lambda di Eropa dalam buku teks ASME/AS (kunci: konduktivitas termal k).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab pengukuran menuju studi kasus penuh Bab 16.</p>
  <h4>Keterkaitan</h4><p>Membantu pemilihan isolator nyata di industri. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu Konduksi Industri</h2></summary>
<p><strong>Catatan:</strong> Tiga perhitungan penuh dinding tungku, pipa uap, dan pelat elektronik.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Audit Dinding Oven Pengering 2 Lapisan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju panas hilang dan suhu pelat luar oven sebelum dan sesudah penambahan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rangkaian seri dengan batas konveksi luar.</p>
  <h4>Poin bahasan</h4><p>Dinding A=12 m^2; T_dalam=220 C, T_ruang=30 C; baja 5 mm + mineral wool 80 mm (k=0,04); h_in=25, h_out=10.</p>
  <h4>Definisi &amp; notasi</h4><p>Industrial Oven Audit: kasus nyata penghematan energi listrik dengan mempertebal isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>R''_in = 0,04; R''_baja = 0,0001; R''_wool = 2,00; R''_out = 0,10 -&gt; R''_tot = 2,14 m^2.K/W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: q'' = 190 / 2,14 = 88,8 W/m^2 -&gt; q_tot = 1.066 W; suhu luar = 30 + 88,8 x 0,10 = 38,9 C (aman disentuh!). Latihan: berapa q_tot bila tebal wool dikurangi menjadi 40 mm (kunci: R''_tot = 1,14 -&gt; q_tot ~ 2.000 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kebocoran panas lewat pintu atau rangka engsel.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3D dan Bab 4A-4E. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Kehilangan Panas Jalur Pipa Uap 100 m</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan energi tahunan dari pemasangan isolasi kalsium silikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus silinder berlapis per meter panjang.</p>
  <h4>Poin bahasan</h4><p>r1=0,05 m, r2=0,055 m (baja k=45), r3=0,105 m (insulasi k=0,055); T_uap=180 C, T_amb=25 C; operasi 8.000 jam/tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Steam Pipe Energy Audit: menerjemahkan watt menjadi kWh penghematan energi per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>R'_ins = ln(0,105/0,055) / (2 pi x 0,055) = 1,871 m.K/W (dominan penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: q/L ~ 155 / 1,871 = 82,8 W/m -&gt; untuk 100 m = 8,28 kW -&gt; energi 8,28 x 8.000 = 66.240 kWh/tahun. Latihan: cek apakah r_cr = k/h (0,055/10 = 5,5 mm) membahayakan pipa ini (kunci: tidak, karena r2 = 55 mm jauh lebih besar dari 5,5 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerugian katup dan flens (bisa ditambah faktor ekuivalen).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6C dan Bab 8A. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Jalur Konduksi Modul Daya Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu sambungan (junction) dari daya disipasi melewati alas logam dan TIM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan resistansi seri komponen + pasta termal + alas aluminium.</p>
  <h4>Poin bahasan</h4><p>Daya q = 40 W; luas A = 0,0004 m^2; TIM (R''=2e-5 m^2.K/W); alas Al (L=0,005 m, k=200); T_base_out = 50 C.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Stack-Up: penjumlahan resistansi seri dari chip hingga pelat pendingin luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_TIM = 2e-5 / 4e-4 = 0,05 K/W; R_Al = 0,005 / (200 x 4e-4) = 0,0625 K/W -&gt; R_tot = 0,1125 K/W.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: delta_T = 40 x 0,1125 = 4,5 K -&gt; T_case = 54,5 C. Latihan: berapa T_case bila TIM lupa dipasang dan udara mengisi celah (R'' naik 10x ke 2e-4) (kunci: R_TIM=0,5 -&gt; delta_T = 22,5 K -&gt; T_case = 72,5 C).</p>
  <h4>Batas Cakupan</h4><p>Desain sirip heat sink penuh dibahas pada Buku 38 dan Buku 47.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9C-9D pada perangkat nyata. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Cepat Sensitivitas Tebal vs Nilai k</h3></summary>
  <p><strong>Catatan:</strong> Menentukan mana yang lebih berdampak: menurunkan k atau menaikkan tebal L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat rasio L/k sebagai satu besaran gabungan.</p>
  <h4>Poin bahasan</h4><p>Menurunkan k separuh ekuivalen dengan menggandakan tebal L (pada bidang datar).</p>
  <h4>Definisi &amp; notasi</h4><p>Space-Saving Insulation: bahan ber-k rendah (seperti aerogel) dipakai saat ruang pemasangan sangat sempit.</p>
  <h4>Rumus &amp; prosedur</h4><p>L_baru = L_lama x (k_baru / k_lama) untuk mempertahankan R'' sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk mengganti mineral wool 100 mm (k=0,04) dengan PU foam (k=0,024) berkinerja sama, cukup pakai tebal 100 x (0,024/0,04) = 60 mm. Latihan: hitung tebal ekuivalen untuk aerogel (k=0,016) (kunci: 40 mm).</p>
  <h4>Batas Cakupan</h4><p>Pada pipa kecil/tebal, efek logaritmik ikut berpengaruh.</p>
  <h4>Keterkaitan</h4><p>Membantu pemilihan ruang isolasi di dunia nyata. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Satuan dan Sanity Check</h3></summary>
  <p><strong>Catatan:</strong> Menjaga nol kesalahan konversi mm ke m dan W ke kW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan suhu permukaan dan laju fluks panas.</p>
  <h4>Poin bahasan</h4><p>Konversi selalu ke SI (m, kg, s, K, W); cek T_surf berada di antara T_hot dan T_cold; cek urutan besar nilai q''.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal Sanity Check: verifikasi 20 detik untuk setiap lembar hitungan konduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah R dalam K/W (sudah dibagi A) atau m^2.K/W (belum dibagi A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu antarmuka yang keluar lebih tinggi dari suhu sumber panas menandakan salah tanda atau salah urutan resistor. Latihan: jika tebal tertulis 5 cm dan langsung dimasukkan sebagai 5 ke rumus, berapa kali lipat galatnya (kunci: 100x lipat).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab studi kasus menuju audit kesalahan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memastikan akurasi laporan teknik. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Analisis Konduksi</h2></summary>
<p><strong>Catatan:</strong> Mencegah lima jebakan perhitungan konduksi paling sering di kalangan mahasiswa dan insinyur.</p>
  <details>
  <summary><h3>A. Mencampur Basis R'' (m^2.K/W) dan R (K/W)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh resistor dalam satu penjumlahan memiliki dimensi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penjumlahan langsung L/k dengan 1/(h*A).</p>
  <h4>Poin bahasan</h4><p>R'' digunakan bersama fluks panas q''; R digunakan bersama laju panas total q.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis Mixing Error: kesalahan paling umum pada soal dinding komposit dan pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>q'' = delta_T / sum(R'') vs q = delta_T / sum(R).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjumlahkan L/k = 1,0 m^2.K/W dengan 1/(h*A) = 0,05 K/W adalah salah secara dimensi. Latihan: tulis dua bentuk resistansi konveksi (kunci: 1/h dalam m^2.K/W dan 1/(hA) dalam K/W).</p>
  <h4>Batas Cakupan</h4><p>Selalu tuliskan satuan di setiap suku persamaan.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali checklist Bab 5E. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Memakai Rumus Dinding Bidang pada Silinder Tebal</h3></summary>
  <p><strong>Catatan:</strong> Menghindari galat besar ketika r2/r1 jauh lebih besar dari 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan selalu memakai ln(r2/r1)/(2 pi k L) untuk pipa berinsulasi tebal.</p>
  <h4>Poin bahasan</h4><p>Pada pipa dengan r2/r1 = 2, penggunaan luas dalam atau luas luar memberi kesalahan &gt;30%.</p>
  <h4>Definisi &amp; notasi</h4><p>Curvature Neglect Error: mengabaikan perubahan luas permukaan radial pada pipa/tangki bola.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus eksak silinder dan bola dari Bab 6-7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada insulasi tebal r1=2 cm, r2=8 cm, luas luar 4x lipat luas dalam sehingga asumsi bidang datar benar-benar keliru. Latihan: pada rasio r2/r1 berapa pendekatan bidang datar masih cukup baik (kunci: di bawah ~1,2-1,35).</p>
  <h4>Batas Cakupan</h4><p>Merujuk kembali verifikasi Bab 6D.</p>
  <h4>Keterkaitan</h4><p>Menjaga presisi perhitungan rugi panas pipa. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Analogi Resistor Seri pada Media Ber-q_dot</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan pembagi 2 pada dinding berpembangkitan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu kembali ke solusi analitik parabolik dari persamaan difusi.</p>
  <h4>Poin bahasan</h4><p>Pembagi 2k (bidang), 4k (silinder), 6k (bola).</p>
  <h4>Definisi &amp; notasi</h4><p>Generation Network Trap: menganggap seluruh panas q_dot lahir tepat di titik tengah benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu rumus Bab 10-11 untuk menghitung T_max - T_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat berpemanas seragam, setengah panas lahir lebih dekat ke permukaan sehingga beda suhu maksimum hanya separuh dari hitungan dinding polos. Latihan: sebutkan mengapa fluks panas tidak konstan saat q_dot != 0 (kunci: karena energi terus ditambahkan di sepanjang jalan menuju permukaan).</p>
  <h4>Batas Cakupan</h4><p>Mengulas kembali peringatan Bab 10E.</p>
  <h4>Keterkaitan</h4><p>Menghindari perancangan suhu inti yang meleset. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
  <details>
  <summary><h3>D. Salah Memakai r_cr sebagai Radius Optimal Hemat Energi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mahasiswa tidak mengira radius kritis adalah ketebalan isolasi terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat bahwa pada r = r_cr rugi panas justru MAKSIMUM, bukan minimum.</p>
  <h4>Poin bahasan</h4><p>r_cr = k/h adalah titik puncak kurva q(r), sehingga menghemat energi menuntut r2 jauh di atas r_cr.</p>
  <h4>Definisi &amp; notasi</h4><p>Critical Radius Inversion: salah tafsir makna kata 'kritis' sebagai 'optimal untuk insulasi'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghemat panas pipa: pastikan r1 &gt;= r_cr atau r2 &gt;&gt; r_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membungkus pipa kecil ber-r1 = 5 mm dengan insulasi sampai r = r_cr = 15 mm justru memaksimalkan kehilangan panas. Latihan: tujuan aplikasi mana yang senang bila r = r_cr (kunci: pendinginan kabel listrik).</p>
  <h4>Batas Cakupan</h4><p>Mengulas kembali inti Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghapus salah tafsir klasik dalam mata kuliah perpindahan panas. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Jembatan Termal dan Kontak pada Logam</h3></summary>
  <p><strong>Catatan:</strong> Mencegah estimasi terlalu optimistis pada cold storage dan pendingin elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu memeriksa apakah ada baut/rangka logam atau sambungan mekanis kering.</p>
  <h4>Poin bahasan</h4><p>2% luas logam menembus busa dapat mendominasi aliran panas; sambungan kering meningkatkan T_case.</p>
  <h4>Definisi &amp; notasi</h4><p>Idealization Blind Spot: mengasumsikan seluruh dinding 100% isolator sempurna dan seluruh sambungan 100% menyatu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan elemen paralel rangka dan resistor kontak R_c pada pemodelan kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan faktor jembatan termal dan TIM tipis menutup selisih besar antara prediksi kertas dan pengukuran kamera termal. Latihan: sebutkan 2 fenomena yang sering membuat rugi panas aktual lebih tinggi dari teori ideal 1D (kunci: jembatan termal dan kelembapan isolator).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab audit kesalahan menuju rangkuman akhir Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pelajaran Bab 5C dan Bab 9. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Checklist Desain, dan Transisi</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh konsep konduksi 1D serta arah belajar ke sirip dan konveksi.</p>
  <details>
  <summary><h3>A. Peta Utuh Konduksi dan Hukum Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan Fourier, nilai k, resistansi seri/paralel, radial, kontak, heat generation, dan insulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat satu kerangka berpikir dari persamaan dasar hingga studi kasus industri.</p>
  <h4>Poin bahasan</h4><p>Fourier -&gt; Difusi 1D -&gt; Resistansi Termal -&gt; Komposit/Jembatan Termal -&gt; Silinder/Bola -&gt; Radius Kritis -&gt; Kontak &amp; q_dot -&gt; Shape Factor.</p>
  <h4>Definisi &amp; notasi</h4><p>Conduction Synthesis: rangkuman menyeluruh untuk menangani mayoritas persoalan konduksi dasar-menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai tiga pertanyaan pembuka: (1) Geometri apa? (2) Ada q_dot? (3) Tunak atau transien (Bi)?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembar satu halaman merangkum seluruh rumus R_cond, faktor 2-4-6, r_cr, dan shape factor utama. Latihan: sebutkan 3 rumus resistansi konduksi untuk bidang, silinder, dan bola (kunci: L/kA, ln(r2/r1)/(2 pi k L), (r2-r1)/(4 pi k r1 r2)).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual tanpa menambah rumus baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 hingga Bab 17 Buku 37. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 1-5; Çengel &amp; Ghajar (2020), ed. ke-6, Bab 1-4.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Perhitungan Konduksi Sebelum Finalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa cepat 7 butir untuk verifikasi mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan nol kesalahan satuan, geometri, kontak, atau asumsi k.</p>
  <h4>Poin bahasan</h4><p>Cek satuan SI; cek suhu evaluasi k; cek basis R vs R''; cek geometri bidang/silinder/bola; cek q_dot; cek r_cr; cek kewajaran T_surf.</p>
  <h4>Definisi &amp; notasi</h4><p>Conduction Quality Gate: verifikasi wajib sebelum hasil diserahkan untuk fabrikasi atau pengadaan isolator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh 7 butir wajib terpenuhi pada lembar hitung resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: checklist berhasil menangkap lupa mengonversi tebal 20 mm ke 0,02 m pada rancangan dinding oven. Latihan: sebutkan 3 butir paling kritis checklist untuk pipa uap kecil (kunci: rumus silinder eksak, cek radius kritis, dan suhu aman sentuh luar).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji termal laboratorium atau kode keselamatan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan disiplin Bab 16E dan Bab 17. Sumber: Çengel &amp; Ghajar (2020), ed. ke-6, Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Ringkas Memilih Material dan Ketebalan Awal</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan memilih isolator dan konduktor untuk kasus dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan menahan panas (isolasi) vs membuang panas (konduktor).</p>
  <h4>Poin bahasan</h4><p>Tahan panas: k rendah + tebal cukup + lindung lembap; Buang panas: k tinggi (Al/Cu) + TIM tipis + luas besar (sirip Buku 38).</p>
  <h4>Definisi &amp; notasi</h4><p>Material Strategy: menyelaraskan pilihan material dengan tujuan rekayasa termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Cu/Al untuk penyebaran panas; pilih mineral wool/PU/kalsium silikat untuk penahan panas sesuai suhu kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memperbesar kapasitas buang panas blok aluminium dengan menempelkan sirip tipis menjadi topik utama Buku 38. Latihan: kapan tembaga lebih dipilih dari aluminium meski lebih mahal (kunci: saat ruang sangat sempit dan fluks panas lokal sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi harga bahan baku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 37 langsung ke kebutuhan sirip Buku 38. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 2 &amp; 3.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Latihan Komputasi Ringan (Spreadsheet)</h3></summary>
  <p><strong>Catatan:</strong> Membangun kalkulator konduksi dinding berlapis dan pipa sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sensitivitas tebal, k, dan h secara interaktif.</p>
  <h4>Poin bahasan</h4><p>Buat tabel input L_i, k_i, h1, h2 -&gt; hitung otomatis R''_i, U-value, q'', dan seluruh suhu antarmuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Interactive Thermal Sheet: alat bantu belajar untuk mengamati langsung efek perubahan satu lapisan terhadap profil suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan grafik profil suhu T(x) vs posisi x untuk melihat kemiringan tajam pada lapisan isolator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengubah k satu lapisan dari 0,04 ke 0,80 langsung memperlihatkan pergeseran suhu antarmuka di grafik spreadsheet. Latihan: buat sheet hitung pipa berinsulasi dengan pengecekan otomatis r_cr.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti perangkat lunak CFD/FEA.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi visual Bab 3E dan Bab 4B. Sumber: Lienhard &amp; Lienhard (2024), ed. ke-6, Bab 2.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi Menuju Buku 38 (Sirip) dan Buku 39 (Konveksi)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku lanjutan dalam rumpun Perpindahan Kalor dan Massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana Buku 37 menjadi fondasi langsung untuk Buku 38, 39, 41, dan 46.</p>
  <h4>Poin bahasan</h4><p>Konduksi + konveksi pada permukaan diperluas -&gt; Buku 38 (Sirip); perhitungan koefisien h -&gt; Buku 39 (Konveksi); radiasi -&gt; Buku 41; numerik 2D/3D -&gt; Buku 46.</p>
  <h4>Definisi &amp; notasi</h4><p>Curriculum Bridge: kesinambungan belajar sistematis di rumpun Perpindahan Kalor dan Massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai penuh hukum Fourier dan resistansi termal sebelum melangkah ke persamaan sirip Buku 38.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persamaan energi pada sirip Buku 38 merupakan gabungan langsung hukum Fourier (Buku 37) dan konveksi permukaan (Buku 39). Latihan: tentukan buku mana yang harus dibaca jika Anda ingin menghitung nilai h udara di atas pelat panas (kunci: Buku 39).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci buku-buku di luar Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 37 dengan tuntas dan terarah. Sumber: Bergman dkk. (2020), ed. ke-8, Bab 3 &amp; 6.</p>
  </details>
</details>


<h2>Daftar Pustaka</h2>
<ul>
<li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2020). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). John Wiley &amp; Sons. https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/fundamentals-of-heat-and-mass-transfer-8th-edition-p-9781119353881</li>
<li>Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals and Applications</em> (ed. ke-6). McGraw-Hill.</li>
<li>Lienhard, J. H., V, &amp; Lienhard, J. H., IV (2024). <em>A Heat Transfer Textbook</em> (ed. ke-6). Phlogiston Press. https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf</li>
</ul>
