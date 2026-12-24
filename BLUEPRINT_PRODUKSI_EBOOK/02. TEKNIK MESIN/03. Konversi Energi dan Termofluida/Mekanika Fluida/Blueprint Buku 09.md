<h1>Lapisan Batas dan Tahanan: Pelat Datar, Badan Tumpul, dan Drag</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 03. Konversi Energi dan Termofluida<br>
<strong>Rumpun:</strong> Mekanika Fluida<br>
<strong>Buku:</strong> 09</p>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Lapisan batas: konsep Blasius tingkat pengantar; pertumbuhan lapisan batas laminar dan turbulen di atas pelat datar; perpindahan aliran (separasi) pada badan tumpul; koefisien drag dan lift; badan aerodinamis versus badan tumpul; drag pada pipa eksternal dan bangunan sekilas; pengaruh bilangan Reynolds pada drag. <strong>TIDAK</strong> membahas aerodinamika sayap mendalam (di luar cakupan seri ini), tidak membahas perpindahan kalor konveksi mendalam (milik rumpun Perpindahan Kalor dan Massa), dan tidak membahas CFD untuk badan kompleks (milik Buku 12 Konversi Energi dan Termofluida).</p>

<p><strong>Rujukan Utama:</strong><br>
1. White, F. M. (2011). <em>Fluid Mechanics</em> (ed. ke-7). McGraw-Hill (Bab 7: Flow Past Immersed Bodies).<br>
2. Çengel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (ed. ke-4). McGraw-Hill (Bab 11: External Flow: Drag and Lift).<br>
3. Munson, B. R., Okiishi, T. H., Huebsch, W. W., &amp; Rothmayer, A. P. (2013). <em>Fundamentals of Fluid Mechanics</em> (ed. ke-7). John Wiley &amp; Sons (Bab 9: Flow Over Immersed Bodies).</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Aliran Eksternal dan Lapisan Batas</h2></summary>
<p><strong>Catatan:</strong> Pengantar aliran di sekitar benda terendam, kondisi tanpa slip, dan ruang lingkup buku.</p>
  <details>
  <summary><h3>A. Aliran Internal vs Aliran Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aliran di dalam saluran tertutup dengan aliran melintasi permukaan benda luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan lapisan batas pada aliran eksternal tumbuh bebas tanpa dibatasi dinding seberang.</p>
  <h4>Poin bahasan</h4><p>Aliran eksternal (pelat datar, silinder, bola, bangunan); aliran bebas (free-stream U_inf); pengaruh viskositas hanya dominan dekat dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Free-Stream Velocity (U_inf): kecepatan seragam fluida jauh dari pengaruh gangguan benda padat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daerah aliran eksternal dibagi menjadi dua: lapisan tipis viskos dekat dinding (lapisan batas) dan aliran luar yang hampir tak-viskos (potensial).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara 15 m/s melintasi pelat surya atap membentuk lapisan batas tipis di permukaan panel sementara udara di atasnya tetap 15 m/s. Latihan: sebutkan 1 perbedaan utama aliran pipa vs aliran pelat datar (kunci: aliran pipa akhirnya menjadi fully developed terbatas radius D, sedangkan lapisan batas pelat datar terus menebal ke arah x).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran internal pipa (dibahas pada buku sebelumnya dalam rumpun Mekanika Fluida).</p>
  <h4>Keterkaitan</h4><p>Membuka cakupan Buku 09 mengenai lapisan batas dan gaya hambat. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Tanpa Slip dan Tegangan Geser Dinding</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal gaya gesek fluida pada permukaan padat akibat viskositas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan geser dinding dari gradien kecepatan menggunakan hukum Newton tentang viskositas.</p>
  <h4>Poin bahasan</h4><p>No-slip condition u(x, 0) = 0; gradien kecepatan du/dy di y = 0; viskositas dinamik mu dan kinematik nu = mu/rho.</p>
  <h4>Definisi &amp; notasi</h4><p>Wall Shear Stress (tau_w): gaya geser per satuan luas yang diberikan fluida pada permukaan padat tepat di dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>tau_w = mu x (du/dy)|_{y=0}; koefisien gesek lokal C_f,x = tau_w / (0,5 x rho x U_inf^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika udara (mu = 1,81e-5 Pa.s) memiliki gradien kecepatan di dinding 2.000 s^-1, maka tau_w = 1,81e-5 x 2.000 = 0,0362 Pa. Latihan: hitung tau_w jika air (mu = 1,0e-3 Pa.s) memiliki du/dy = 500 s^-1 (kunci: 0,50 Pa).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk fluida Newtonian inkompresibel.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan gaya hambat gesek di Bab 2-5. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Gagasan Prandtl dan Tebal Lapisan Batas (delta_99)</h3></summary>
  <p><strong>Catatan:</strong> Memahami terobosan Prandtl (1904) yang menyederhanakan persamaan Navier-Stokes di dekat dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan tebal lapisan batas 99% sebagai ukuran fungsional daerah viskos.</p>
  <h4>Poin bahasan</h4><p>Asumsi lapisan batas tipis (delta &lt;&lt; x); definisi y = delta saat u = 0,99 U_inf; gradien arah-x jauh lebih kecil dari arah-y.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary Layer Thickness (delta atau delta_99): jarak normal dari dinding ke titik di mana kecepatan lokal u mencapai 99% dari U_inf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keabsahan pendekatan lapisan batas tipis: Re_x &gt;&gt; 1 (praktisnya Re_x &gt;= 1.000) sehingga delta/x &lt;&lt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada aliran dengan U_inf = 10 m/s, titik di mana u = 9,9 m/s menandai tepi lapisan batas delta_99. Latihan: mengapa definisi 99% dipilih alih-alih 100% (kunci: karena profil kecepatan mendekati U_inf secara asimtotik sehingga tidak pernah tepat 100% pada jarak berhingga).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perpindahan kalor konveksi mendalam (rumpun Perpindahan Kalor dan Massa).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat solusi Blasius di Bab 3. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Reynolds Lokal dan Global</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan Reynolds sebagai penentu utama rezim lapisan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Re_x lokal di posisi x dari Re_L global pada panjang total benda L.</p>
  <h4>Poin bahasan</h4><p>Rasio gaya inersia terhadap gaya viskos; satuan konsisten SI; pengaruh suhu terhadap viskositas kinematik nu.</p>
  <h4>Definisi &amp; notasi</h4><p>Local Reynolds Number (Re_x): bilangan tak berdimensi Re_x = (rho x U_inf x x) / mu = (U_inf x x) / nu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Re_x = U_inf x x / nu; Re_L = U_inf x L / nu; Re_D = U_inf x D / nu (untuk silinder/bola berdiameter D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: udara (nu = 1,5e-5 m^2/s) mengalir 6 m/s di atas pelat sepanjang L = 1,5 m -> Re_L = (6 x 1,5) / 1,5e-5 = 6,0e5. Latihan: hitung Re_x di posisi x = 0,5 m pada aliran yang sama (kunci: 2,0e5).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fluida inkompresibel (bilangan Mach &lt; 0,3).</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan korelasi laminar vs turbulen di Bab 3-6. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 09 dan Peta Bahasan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas materi lapisan batas dan tahanan eksternal untuk tingkat dasar-menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antar bab dari pelat datar, separasi, drag/lift, hingga pipa eksternal dan bangunan.</p>
  <h4>Poin bahasan</h4><p>Cakupan dalam (Blasius, laminar/turbulen pelat datar, separasi, Cd/Cl, streamlined vs bluff, pipa/bangunan, efek Re); luar cakupan (aerodinamika sayap mendalam, konveksi kalor mendalam, CFD kompleks Buku 12).</p>
  <h4>Definisi &amp; notasi</h4><p>Aerodynamic Resistance: total gaya fluida yang menahan gerak relatif benda (gesekan + tekanan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar: Pelat Datar &amp; Blasius (Bab 2-6) -&gt; Separasi &amp; Gaya Drag/Lift (Bab 7-10) -&gt; Badan Tumpul, Pipa, Bangunan (Bab 11-15) -&gt; Studi Kasus &amp; Evaluasi (Bab 16-18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: desain drag truk atau cerobong asap termasuk cakupan Buku 09, sedangkan simulasi CFD bodi mobil kompleks berada di Buku 12. Latihan: sebutkan 2 topik di luar cakupan Buku 09 (kunci: aerodinamika sayap mendalam dan CFD untuk badan kompleks).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sayap pesawat atau dinamika gas supersonik.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengantar menuju ketebalan integral di Bab 2. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tebal Perpindahan, Momentum, dan Persamaan Integral</h2></summary>
<p><strong>Catatan:</strong> Ukuran integral lapisan batas dan metode pendekatan von Karman.</p>
  <details>
  <summary><h3>A. Tebal Perpindahan (Displacement Thickness, delta*)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pergeseran garis arus luar akibat perlambatan fluida di dekat dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defisit laju aliran massa yang disebabkan adanya lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Makna fisik delta*; integral defisit kecepatan; kegunaan praktis dalam perancangan terowongan angin dan saluran masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Displacement Thickness (delta*): jarak perpindahan fiktif dinding ke arah luar agar laju massa aliran bebas setara aliran viskos aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta* = integral_0^inf (1 - u/U_inf) dy; untuk aliran laminar Blasius: delta*/x = 1,721 / sqrt(Re_x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada pelat laminar dengan x = 0,4 m dan Re_x = 1,0e5, sqrt(Re_x) = 316,23 sehingga delta* = 1,721 x 0,4 / 316,23 = 0,00218 m (2,18 mm). Latihan: berapa delta* jika x = 1,0 m dan Re_x = 4,0e5 (kunci: 1,721 / 632,46 = 2,72 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran 2D inkompresibel.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung koreksi penyempitan saluran. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Tebal Momentum (Momentum Thickness, theta)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur defisit fluks momentum yang langsung berhubungan dengan gaya gesek total pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung theta dan menghubungkannya dengan gaya drag pada pelat datar.</p>
  <h4>Poin bahasan</h4><p>Makna fisik theta; perbandingan besaran delta &gt; delta* &gt; theta; hubungan langsung dengan koefisien drag rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Momentum Thickness (theta): ketebalan lapisan fluida bebas yang momentumnya hilang akibat adanya lapisan batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>theta = integral_0^inf (u/U_inf) x (1 - u/U_inf) dy; untuk pelat datar tanpa gradien tekanan: C_D,avg = 2 x theta(L) / L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada pelat laminar Blasius, theta/x = 0,664 / sqrt(Re_x); maka C_D,avg = 2 x (0,664 / sqrt(Re_L)) = 1,328 / sqrt(Re_L). Latihan: jika L = 1 m dan theta(L) = 0,0015 m pada satu sisi pelat datar, hitung C_D,avg (kunci: 0,0030).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada gradien tekanan nol (pelat datar sejajar aliran).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan profil kecepatan langsung ke rumus drag Bab 3-4. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Bentuk (Shape Factor, H = delta*/theta)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rasio H untuk membedakan lapisan batas laminar, turbulen, dan yang mendekati separasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan nilai faktor bentuk H pada berbagai profil kecepatan.</p>
  <h4>Poin bahasan</h4><p>Nilai H laminar Blasius (~2,59); nilai H turbulen (~1,3-1,4); kenaikan tajam H (&gt; 3,5) menandakan risiko separasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Shape Factor (H): perbandingan tak berdimensi antara tebal perpindahan dan tebal momentum (H = delta* / theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>H = delta* / theta; profil lebih penuh (turbulen) memiliki nilai H lebih kecil dan lebih tahan separasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk Blasius laminar delta*/x = 1,721/sqrt(Re_x) dan theta/x = 0,664/sqrt(Re_x), sehingga H = 1,721 / 0,664 = 2,59. Latihan: jika suatu profil memiliki delta* = 3,9 mm dan theta = 3,0 mm, tentukan H dan rezimnya (kunci: H = 1,30, turbulen).</p>
  <h4>Batas Cakupan</h4><p>Sebagai indikator kualitatif-kuantitatif awal sebelum analisis separasi Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke ketahanan separasi lapisan batas turbulen Bab 7. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Momentum Integral von Karman (Pelat Datar)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara pertumbuhan tebal momentum dan tegangan geser dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan keseimbangan momentum kontrol volume untuk memperkirakan delta(x) dan C_f,x.</p>
  <h4>Poin bahasan</h4><p>Neraca fluks momentum; kasus pelat datar (dp/dx = 0); keunggulan metode integral untuk profil kecepatan pendekatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Karman Momentum Integral: tau_w / (rho x U_inf^2) = d(theta)/dx untuk pelat datar tanpa gradien tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pilih profil u/U_inf = g(y/delta) -&gt; hitung theta(delta) dan tau_w(delta) -&gt; integralkan ODE untuk memperoleh delta(x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: memakai profil parabolik sederhana u/U = 2(y/delta) - (y/delta)^2 menghasilkan delta/x = 5,48 / sqrt(Re_x) (hanya ~9,6% dari nilai eksak Blasius 5,0). Latihan: mengapa hasil integral berbeda tipis dari solusi eksak (kunci: karena bergantung pada ketepatan profil pendekatan yang dipilih).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti solusi numerik persamaan Navier-Stokes penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif analitik cepat pendamping solusi Blasius Bab 3. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9; White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Pendekatan Integral Profil Linear vs Parabolik vs Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi sensitivitas ketelitian perkiraan gesekan terhadap bentuk profil kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih profil pendekatan yang memenuhi syarat batas dinding dan tepi lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Profil linear (delta/x ~ 3,46/sqrt(Re_x)); parabolik (5,48); kubik (4,64); sinusoidal (4,79); eksak Blasius (5,00).</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary Condition Matching: syarat minimal agar profil pendekatan akurat yaitu u(0)=0, u(delta)=U_inf, dan du/dy(delta)=0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil yang makin banyak memenuhi syarat batas (seperti d^2u/dy^2 = 0 di dinding) mendekati angka Blasius 0,664 untuk C_f,x x sqrt(Re_x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profil linear memberi C_f,x x sqrt(Re_x) = 0,577 (galat ~13% dari 0,664), sedangkan profil sinusoidal memberi 0,655 (galat hanya ~1,4%). Latihan: sebutkan mengapa profil parabolik lebih akurat dari profil linear (kunci: karena memenuhi kemiringan du/dy = 0 di tepi y = delta).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode komputasi CFD berbasis mesh (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi integral sebelum solusi eksak Blasius Bab 3. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Lapisan Batas Laminar dan Solusi Blasius</h2></summary>
<p><strong>Catatan:</strong> Solusi kesamaan diri Blasius tingkat pengantar untuk pelat datar laminar.</p>
  <details>
  <summary><h3>A. Persamaan Lapisan Batas 2D Inkompresibel (dp/dx = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan kontinuitas dan momentum x pada pelat datar sejajar aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan gradien tekanan sepanjang aliran nol pada pelat datar tipis.</p>
  <h4>Poin bahasan</h4><p>Persamaan kontinuitas du/dx + dv/dy = 0; momentum x u*du/dx + v*du/dy = nu*d^2u/dy^2; syarat batas dinding dan free-stream.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary Layer Equations: bentuk tereduksi Navier-Stokes yang mengabaikan difusi viskos arah-x (d^2u/dx^2 &lt;&lt; d^2u/dy^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena U_inf konstan sepanjang pelat datar, persamaan Bernoulli di luar lapisan batas memberi dp/dx = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Re_x = 10^4, rasio tebal lapisan batas terhadap panjang x hanya ~0,05 (5%), sehingga asumsi lapisan batas tipis sangat akurat. Latihan: sebutkan tiga syarat batas klasik untuk u dan v pada pelat datar (kunci: u(x,0)=0, v(x,0)=0, dan u(x,inf)=U_inf).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran tunak, 2D, inkompresibel, dan tanpa separasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar transformasi kesamaan diri Blasius 3B. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Variabel Kesamaan Diri (eta) dan Persamaan Blasius</h3></summary>
  <p><strong>Catatan:</strong> Memahami gagasan jenius Blasius (1908) mengubah PDE menjadi ODE tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui makna fisik profil kecepatan tak berdimensi yang seragam di setiap stasiun x.</p>
  <h4>Poin bahasan</h4><p>Variabel eta = y x sqrt(U_inf / (nu x x)); fungsi arus f(eta); ODE 2f''' + f*f'' = 0; sifat self-similar.</p>
  <h4>Definisi &amp; notasi</h4><p>Self-Similarity: bentuk kurva u/U_inf terhadap y/delta selalu identik pada setiap posisi x sepanjang pelat datar laminar.</p>
  <h4>Rumus &amp; prosedur</h4><p>2 f'''(eta) + f(eta) f''(eta) = 0, dengan syarat batas f(0)=0, f'(0)=0, dan f'(inf)=1; nilai numerik dinding f''(0) = 0,33206.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat u/U_inf mencapai 0,99 pada solusi numerik Blasius, nilai eta adalah ~4,91 (sering dibulatkan 5,0 dalam buku teks teknik). Latihan: bagaimana hubungan u/U_inf dengan turunan f(eta) (kunci: u/U_inf = f'(eta)).</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; tidak membahas penurunan deret pangkat atau metode shooting numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Menurunkan langsung tiga rumus kunci pada subbab 3C-3D. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Tebal Lapisan Batas Laminar (delta = 5,0 x / sqrt(Re_x))</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pertumbuhan ketebalan lapisan batas laminar di sepanjang pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati sifat pertumbuhan parabolik delta sebanding dengan akar x.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari eta = 5,0; perbandingan ketebalan pada beberapa posisi x; pengaruh kecepatan U_inf terhadap delta.</p>
  <h4>Definisi &amp; notasi</h4><p>Blasius Thickness Scaling: delta_99(x) = 5,0 x / sqrt(Re_x) = 5,0 sqrt(nu x / U_inf).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika U_inf diperbesar 4 kali, tebal lapisan batas di posisi x yang sama menyusut menjadi separuhnya (1/sqrt(4) = 0,5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: udara (nu = 1,5e-5 m^2/s) pada U_inf = 3 m/s di x = 0,5 m memiliki Re_x = (3 x 0,5)/1,5e-5 = 1,0e5, sehingga delta = 5,0 x 0,5 / sqrt(1,0e5) = 0,00791 m (7,91 mm). Latihan: hitung delta di x = 2,0 m pada aliran yang sama (kunci: Re_x = 4,0e5, delta = 15,8 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid sebelum titik transisi (Re_x &lt; 5,0e5).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan dengan tebal turbulen Bab 4B. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien Gesek Lokal dan Rata-Rata Laminar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tegangan geser lokal dan total gaya drag gesek pada pelat datar laminar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan C_f,x lokal di ujung x dari C_f,avg (atau C_D) rata-rata seluruh panjang pelat L.</p>
  <h4>Poin bahasan</h4><p>C_f,x = 0,664 / sqrt(Re_x); C_f,avg = 1,328 / sqrt(Re_L) = 2 x C_f,x(L); gaya drag satu sisi vs dua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Skin-Friction Drag (F_D): F_D = C_f,avg x 0,5 x rho x U_inf^2 x A_wetted (kalikan 2 jika kedua sisi pelat terkena aliran).</p>
  <h4>Rumus &amp; prosedur</h4><p>C_f,x = 0,664 / Re_x^0,5; C_f,avg = 1,328 / Re_L^0,5; tau_w(x) berbanding terbalik dengan sqrt(x) (terbesar di tepi depan!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat 1 m x 1 m (1 sisi, A = 1 m^2) dalam udara (rho = 1,2 kg/m^3, nu = 1,5e-5 m^2/s) pada 3 m/s memiliki Re_L = 2,0e5; C_f,avg = 1,328 / sqrt(2,0e5) = 2,97e-3; F_D = 2,97e-3 x 0,5 x 1,2 x 9 x 1 = 0,0160 N. Latihan: berapa F_D jika kedua sisi terkena aliran (kunci: 0,0321 N).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada pelat halus laminar Re_L &lt;= 5,0e5.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan efisiensi drag laminar vs turbulen Bab 4-5. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 2 untuk pelat datar tipis yang kedua sisinya (atas dan bawah) dialiri fluida.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Tegangan Geser dan Singularitas Tepi Depan</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan gaya gesek terpusat paling tinggi di dekat leading edge pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa bagian depan pelat menyumbang porsi drag lebih besar dari bagian belakang.</p>
  <h4>Poin bahasan</h4><p>Sifat tau_w ~ x^-0,5; integrasi drag separuh depan vs separuh belakang; batas fisik di x sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Leading-Edge Effect: pada separuh depan pelat laminar (0..L/2), porsi gaya drag yang timbul mencapai sqrt(0,5) = 70,7% dari total drag seluruh pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_D(0..x) / F_D(0..L) = sqrt(x / L) untuk aliran laminar murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dari total drag pelat laminar 0,020 N sepanjang L = 2 m, drag pada 0,5 m pertama saja mencapai 0,020 x sqrt(0,5/2) = 0,010 N (50% dari total drag hanya dari 25% panjang!). Latihan: berapa persen drag berasal dari separuh belakang pelat laminar (kunci: 29,3%).</p>
  <h4>Batas Cakupan</h4><p>Pada x = 0 teoretis tau_w menuju tak hingga, namun di realitas terbatas oleh ketebalan tepi depan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis transisi dan aliran turbulen Bab 4. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Transisi dan Lapisan Batas Turbulen pada Pelat Datar</h2></summary>
<p><strong>Catatan:</strong> Mekanisme transisi menuju turbulen dan korelasi empiris pelat datar turbulen.</p>
  <details>
  <summary><h3>A. Transisi Laminar ke Turbulen (Re_cr ~ 5 x 10^5)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan lapisan batas akibat pertumbuhan ketidakstabilan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi titik transisi x_cr di atas pelat datar berdasarkan Re_cr.</p>
  <h4>Poin bahasan</h4><p>Bilangan Reynolds kritis tipikal 5,0e5 (bisa turun ke 2e5 pada permukaan kasar/turbulensi tinggi, naik ke 3e6 pada pelat sangat halus); gelombang Tollmien-Schlichting sekilas.</p>
  <h4>Definisi &amp; notasi</h4><p>Transition Point (x_cr): lokasi sepanjang pelat di mana aliran berubah dari laminar halus menjadi turbulen acak dan tebal.</p>
  <h4>Rumus &amp; prosedur</h4><p>x_cr = (Re_cr x nu) / U_inf; umumnya dipakai Re_cr = 5,0e5 untuk perhitungan teknik standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: udara (nu = 1,5e-5 m^2/s) mengalir 15 m/s di atas pelat datar -> x_cr = (5,0e5 x 1,5e-5) / 15 = 0,50 m. Latihan: hitung x_cr jika kecepatan turun menjadi 7,5 m/s (kunci: 1,00 m).</p>
  <h4>Batas Cakupan</h4><p>Nilai Re_cr sangat sensitif terhadap kekasaran dan getaran aliran datang.</p>
  <h4>Keterkaitan</h4><p>Menentukan kapan rumus Bab 3 diganti rumus turbulen Bab 4-5. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Tebal Lapisan Batas Turbulen (delta = 0,37 x / Re_x^0,2)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pertumbuhan tebal lapisan batas turbulen menggunakan hukum pangkat 1/7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju pertumbuhan delta laminar (x^0,5) terhadap turbulen (x^0,8).</p>
  <h4>Poin bahasan</h4><p>Profil 1/7-power-law; rumus delta = 0,37 x / Re_x^0,2 (atau 0,16 x / Re_x^(1/7)); lapisan batas turbulen tumbuh jauh lebih cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Turbulent Boundary Layer Scaling: delta(x) ~ 0,37 x / Re_x^0,2 (valid pada pelat halus hingga Re_x ~ 10^7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena delta turbulen sebanding x^0,8 sedangkan laminar x^0,5, tebal turbulen cepat melampaui laminar setelah titik transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada x = 1,5 m dan Re_x = 1,5e6, Re_x^0,2 = 17,19 sehingga delta_turb = 0,37 x 1,5 / 17,19 = 0,0323 m (32,3 mm). Latihan: hitung delta_turb pada x = 3,0 m dan Re_x = 3,0e6 (kunci: ~56,2 mm).</p>
  <h4>Batas Cakupan</h4><p>Hanya perkiraan empiris pelat halus tanpa gradien tekanan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam studi kasus gabungan Bab 5 dan Bab 16. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Sub-Lapisan Turbulen (Viscous Sublayer, Buffer, Log-Law)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali struktur berlapis di dekat dinding saat aliran menjadi turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan gradien kecepatan tepat di dinding turbulen jauh lebih curam daripada laminar.</p>
  <h4>Poin bahasan</h4><p>Sub-lapisan viskos (didominasi geser molekuler); buffer layer; log-law/overlap layer; outer wake region.</p>
  <h4>Definisi &amp; notasi</h4><p>Viscous Sublayer: lapisan sangat tipis tepat menempel di dinding turbulen di mana efek viskositas tetap mengalahkan pusaran turbulen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena pencampuran turbulen membawa fluida berkecepatan tinggi mendekati dinding, gradien (du/dy)|_0 melonjak sehingga tau_w jauh lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pelat identik pada Re_L = 10^6 menunjukkan tegangan geser lokal turbulen hampir 4x lebih besar dibanding bila aliran dipertahankan laminar. Latihan: mengapa profil kecepatan turbulen tampak lebih penuh daripada laminar (kunci: akibat pencampuran momentum oleh pusaran turbulen).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail persamaan Reynolds-averaged Navier-Stokes (RANS) atau k-epsilon (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa turbulen tahan separasi (Bab 7). Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien Gesek Lokal dan Rata-Rata Turbulen Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya hambat gesek apabila seluruh pelat dianggap turbulen sejak tepi depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan korelasi empiris C_f,x dan C_f,avg pada 5e5 &lt;= Re_L &lt;= 10^7.</p>
  <h4>Poin bahasan</h4><p>C_f,x = 0,0592 / Re_x^0,2; C_f,avg = 0,074 / Re_L^0,2; rasio C_f,avg / C_f,x(L) = 1,25 (bukan 2 seperti laminar).</p>
  <h4>Definisi &amp; notasi</h4><p>Fully Turbulent Flat-Plate Formula: C_f,avg = 0,074 x Re_L^(-0,2) ketika lapisan batas dipicu turbulen tepat di x = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi C_f,x = 0,0592 x^(-0,2) menghasilkan rata-rata 0,0592 / 0,8 = 0,074.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada Re_L = 2,0e6, Re_L^0,2 = 18,21 -> C_f,avg = 0,074 / 18,21 = 4,06e-3. Bandingkan dengan laminar teoretis 1,328 / sqrt(2e6) = 0,94e-3 (lebih dari 4x lebih kecil!). Latihan: hitung C_f,avg turbulen penuh pada Re_L = 1,0e6 (kunci: ~4,67e-3).</p>
  <h4>Batas Cakupan</h4><p>Korelasi 0,074/Re_L^0,2 valid pada pelat halus hingga Re_L ~ 10^7.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar rumus pelat campuran (laminar + turbulen) Bab 5. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kekasaran Permukaan pada Gesekan Turbulen</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan tonjolan kekasaran mikro dapat memperbesar gaya drag bila menembus sub-lapisan viskos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pelat halus secara hidrodinamis vs kasar secara hidrodinamis.</p>
  <h4>Poin bahasan</h4><p>Tinggi kekasaran e; rasio kekasaran relatif e/L; kondisi fully rough di mana C_f hampir tidak bergantung lagi pada Re.</p>
  <h4>Definisi &amp; notasi</h4><p>Hydraulically Smooth Surface: permukaan di mana seluruh elemen kekasaran terkubur aman di dalam sub-lapisan viskos.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin tinggi kecepatan U_inf, sub-lapisan viskos menipis sehingga kekasaran kecil pun mulai menimbulkan drag tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lumut dan teritip pada lambung kapal menembus sub-lapisan viskos dan menaikkan tahanan gesek secara drastis sehingga boros bahan bakar. Latihan: kapan pengecatan lebih halus tidak lagi menurunkan drag (kunci: saat kekasaran sudah berada jauh di dalam sub-lapisan viskos).</p>
  <h4>Batas Cakupan</h4><p>Korelasi detail papan pasir Nikuradse/Schlichting disajikan hanya secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi faktor kekasaran pelat datar sebelum studi kasus campuran Bab 5. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Aliran Campuran pada Pelat Datar</h2></summary>
<p><strong>Catatan:</strong> Menghitung tahanan pelat nyata ketika bagian depan laminar dan bagian belakang turbulen.</p>
  <details>
  <summary><h3>A. Penggabungan Bagian Laminar dan Turbulen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun integrasi gaya gesek total melintasi titik transisi x_cr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan memakai rumus turbulen penuh saja bisa melebih-lebihkan drag pada pelat sedang.</p>
  <h4>Poin bahasan</h4><p>F_D,total = F_D,lam(0..x_cr) + F_D,turb(x_cr..L); pemakaian Re_cr = 5,0e5.</p>
  <h4>Definisi &amp; notasi</h4><p>Mixed Boundary Layer: kondisi realistis pelat datar dengan Re_L &gt; 5,0e5 yang diawali lapisan batas laminar lalu berlanjut turbulen.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_f,avg = 0,074 / Re_L^0,2 - 1742 / Re_L (untuk Re_cr = 5,0e5 dan 5,0e5 &lt;= Re_L &lt;= 10^7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada Re_L = 1,0e6, suku turbulen penuh = 4,67e-3 dan koreksi laminar = 1742/1e6 = 1,74e-3 -&gt; C_f,avg = 2,93e-3. Latihan: hitung C_f,avg campuran pada Re_L = 2,0e6 (kunci: 4,06e-3 - 0,87e-3 = 3,19e-3).</p>
  <h4>Batas Cakupan</h4><p>Konstanta 1742 berubah bila nilai Re_cr berbeda dari 5,0e5.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus standar untuk pelat datar industri pada Bab 16. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; White (2011), ed. ke-7, Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 0,074/Re_L^0,2 tanpa pengurangan 1742/Re_L pada pelat halus ber-Re sekitar 10^6 sehingga drag meleset jauh terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Konstanta Koreksi untuk Re_cr Lain</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus umum apabila titik transisi berbeda dari 5,0e5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien koreksi A pada persamaan C_f,avg = 0,074/Re_L^0,2 - A/Re_L.</p>
  <h4>Poin bahasan</h4><p>Rumus A = 0,074 x Re_cr^0,8 - 1,328 x Re_cr^0,5; verifikasi untuk Re_cr = 5,0e5.</p>
  <h4>Definisi &amp; notasi</h4><p>Transition Correction Constant (A): pengurangan gesekan karena zona depan sepanjang x_cr tetap laminar, bukan turbulen.</p>
  <h4>Rumus &amp; prosedur</h4><p>A = Re_cr x (C_f,avg,turb(Re_cr) - C_f,avg,lam(Re_cr)) = 0,074 Re_cr^0,8 - 1,328 Re_cr^0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada Re_cr = 5,0e5, 0,074*(5e5)^0,8 = 2681 dan 1,328*sqrt(5e5) = 939 -&gt; A = 2681 - 939 = 1742! Latihan: hitung A jika Re_cr = 3,0e5 (kunci: 1782 - 727 ~ 1055).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model transisi intermitensi spasial rinci.</p>
  <h4>Keterkaitan</h4><p>Memperdalam rumus campuran 5A untuk aliran lapangan nyata. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Panjang Dominasi Laminar vs Turbulen</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan porsi laminar boleh diabaikan demi penyederhanaan hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan suku pengurang 1742/Re_L terhadap suku utama 0,074/Re_L^0,2.</p>
  <h4>Poin bahasan</h4><p>Fraksi galat mengabaikan bagian laminar; ambang praktis Re_L &gt; 10^7 untuk menganggap seluruh pelat turbulen.</p>
  <h4>Definisi &amp; notasi</h4><p>Transition Negligibility: pada Re_L sangat besar, panjang zona laminar x_cr sangat pendek dibanding total L sehingga efeknya kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat relatif = (1742 / Re_L) / (0,074 / Re_L^0,2) = 23.541 x Re_L^(-0,8).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada Re_L = 1,0e7, suku turbulen = 2,95e-3 sedangkan suku koreksi = 0,17e-3 (hanya ~5,9%). Pada Re_L = 1,0e6, suku koreksi mencapai 37,3% (wajib dipakai!). Latihan: apakah zona laminar boleh diabaikan pada Re_L = 8,0e5 (kunci: tidak boleh, koreksi masih sangat besar).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada permukaan halus dengan Re_cr ~ 5,0e5.</p>
  <h4>Keterkaitan</h4><p>Menentukan kapan rumus turbulen penuh Bab 4D aman dipakai langsung. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Daya untuk Mengatasi Drag Gesek</h3></summary>
  <p><strong>Catatan:</strong> Mengubah gaya hambat pelat menjadi kebutuhan daya dorong mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya P = F_D x U_inf dan mengamati sensitivitas kubik terhadap kecepatan.</p>
  <h4>Poin bahasan</h4><p>Hubungan F_D ~ U_inf^2 (atau U_inf^1,8 untuk turbulen); P_drag = F_D x U_inf ~ U_inf^2,8 hingga U_inf^3.</p>
  <h4>Definisi &amp; notasi</h4><p>Drag Power Requirement: energi per detik yang wajib disediakan mesin untuk menarik benda melawan gaya hambat fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_D = F_D x U_inf = C_f,avg x 0,5 x rho x A_wetted x U_inf^3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika F_D = 120 N pada kecepatan kapal 5 m/s, daya hambat = 120 x 5 = 600 W; pada 10 m/s daya melonjak mendekati 4.800 W (~8x lipat!). Latihan: hitung P_D jika F_D = 45 N dan U_inf = 12 m/s (kunci: 540 W).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan efisiensi propeler atau drag gelombang air.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan implikasi energi nyata dari lapisan batas. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung Lengkap: Pelat Datar Dua Sisi pada Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan satu kasus perhitungan penuh dari Re_L hingga daya hambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti langkah berurutan: cek properti -&gt; hitung Re_L -&gt; tentukan rezim -&gt; hitung x_cr -&gt; hitung C_f,avg -&gt; hitung F_D dan P_D.</p>
  <h4>Poin bahasan</h4><p>Pengecekan satuan SI; pemisahan luas 1 sisi vs 2 sisi; pemeriksaan kewajaran hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Standard Calculation Workflow: urutan wajib lima langkah untuk setiap soal aliran pelat datar eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Re_L = U_inf L / nu; 2) Cek Re_L vs 5e5; 3) Hitung C_f,avg; 4) F_D = C_f,avg (0,5 rho U^2) A_total; 5) P_D = F_D U_inf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pelat 2 m x 1 m (2 sisi -> A = 4 m^2), udara (rho=1,2, nu=1,5e-5), U=12 m/s -&gt; Re_L = 1,6e6 (&gt; 5e5, campuran); C_f,avg = 0,074/(1,6e6)^0,2 - 1742/1,6e6 = 4,25e-3 - 1,09e-3 = 3,16e-3; F_D = 3,16e-3 x 0,5 x 1,2 x 144 x 4 = 1,09 N; P_D = 13,1 W. Latihan: berapa x_cr pelat tersebut (kunci: 0,625 m).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pelat tipis dan sejajar aliran.</p>
  <h4>Keterkaitan</h4><p>Menjadi template penyelesaian untuk studi kasus Bab 16. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>F. Kontrol Transisi Pasif dan Tripping Lapisan Batas</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan insinyur terkadang sengaja memicu transisi ke turbulen lebih awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemakaian trip wire atau permukaan berlesung (dimple) untuk mencegah separasi dini.</p>
  <h4>Poin bahasan</h4><p>Trade-off kenaikan gesek kulit kecil vs penurunan besar drag tekanan; aplikasi bola golf dan uji model terowongan angin.</p>
  <h4>Definisi &amp; notasi</h4><p>Boundary Layer Trip: gangguan kecil terencana (kawat tipis atau pita kasar) yang mengubah aliran laminar menjadi turbulen untuk memperkaya momentum dekat dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pelat datar murni, tripping selalu menaikkan drag; namun pada badan tumpul, tripping dapat menurunkan total drag secara drastis (crisis drag).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lesung bola golf memicu lapisan batas turbulen yang menunda separasi sehingga drag turun hampir separuh dan jarak terbang jauh lebih jauh. Latihan: mengapa trip wire tidak pernah dipasang pada sayap glider laminar yang tidak mengalami separasi (kunci: karena hanya menaikkan gesek kulit tanpa mengurangi drag tekanan).</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan intuisi untuk fenomena drag crisis pada bola/silinder Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke topik separasi aliran di Bab 7. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengantar Gradien Tekanan pada Lapisan Batas</h2></summary>
<p><strong>Catatan:</strong> Pengaruh percepatan dan perlambatan aliran luar terhadap bentuk profil kecepatan.</p>
  <details>
  <summary><h3>A. Gradien Tekanan Menguntungkan (dp/dx &lt; 0) vs Merugikan (dp/dx &gt; 0)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana bentuk geometri lengkung mengubah tekanan luar sepanjang permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan persamaan Bernoulli luar dengan percepatan fluida di dalam lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Sisi depan silinder/airfoil (tekanan turun, aliran dipercepat, profil penuh); sisi belakang (tekanan naik, aliran diperlambat, risiko balik).</p>
  <h4>Definisi &amp; notasi</h4><p>Adverse Pressure Gradient (APG): kondisi dp/dx &gt; 0 di mana tekanan meningkat ke arah aliran sehingga menekan mundur fluida lambat dekat dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Bernoulli luar: U_e x dU_e/dx = -(1/rho) x dp/dx; jika U_e turun maka dp/dx positif (merugikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara yang melewati puncak punggung bola mulai melambat di sisi belakang; tekanan yang naik memperlambat lapisan batas hingga akhirnya lepas. Latihan: tentukan tanda dp/dx pada nosel konvergen vs diffuser divergen (kunci: nosel negatif/menguntungkan, diffuser positif/merugikan).</p>
  <h4>Batas Cakupan</h4><p>Hanya kualitatif dan tingkat pengantar sebelum bahasan separasi Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab utama mengapa badan tumpul memiliki drag jauh lebih besar dari pelat datar. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Perubahan Kelengkungan Profil Kecepatan dan Titik Belok</h3></summary>
  <p><strong>Catatan:</strong> Mengamati tanda matematis awal munculnya ancaman separasi pada profil kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tanda turunan kedua d^2u/dy^2 di dinding dari persamaan momentum lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Saat y=0, u=v=0 -&gt; mu x d^2u/dy^2|_0 = dp/dx; munculnya inflection point (titik belok) saat dp/dx &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Inflection Point: titik pada profil kecepatan di mana kelengkungan berubah tanda, menandakan ketidakstabilan menuju separasi aliran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada dp/dx &gt; 0, d^2u/dy^2|_0 &gt; 0 di dinding namun negatif di tepi luar, sehingga pasti ada titik belok di tengah lapisan batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profil pada pelat datar (dp/dx = 0) selalu cekung ke kanan tanpa titik belok sehingga tidak pernah mengalami separasi sendiri. Latihan: apakah aliran dalam nosel konvergen (dp/dx &lt; 0) rentan separasi (kunci: tidak, profil sangat penuh dan stabil).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas hidrodinamik Orr-Sommerfeld.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kriteria separasi pada Bab 7A. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Lapisan Batas Menebal Cepat pada Zona APG</h3></summary>
  <p><strong>Catatan:</strong> Memahami interaksi antara perlambatan kecepatan luar dan penebalan daerah viskos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan diffuser sudut lebar selalu kehilangan efisiensi akibat penebalan dan separasi.</p>
  <h4>Poin bahasan</h4><p>Kelebihan defisit momentum; pengurangan kecepatan efektif inti; batas praktis sudut setengah diffuser (~7-8 derajat).</p>
  <h4>Definisi &amp; notasi</h4><p>Diffuser Stall: kehilangan tekanan akibat lapisan batas menebal tajam dan terpisah pada saluran divergen terlalu curam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga sudut pelebaran bertahap agar dp/dx tidak melampaui kemampuan lapisan batas mempertahankan aliran maju.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saluran udara AC yang melebar mendadak mengalami separasi dan pusaran rugi yang membuang tekanan kipas. Latihan: mengapa ekor mobil sport aerodinamis melandai perlahan (kunci: untuk menjaga dp/dx kecil agar aliran tidak lepas terlalu awal).</p>
  <h4>Batas Cakupan</h4><p>Analisis diffuser rinci dibahas pada aplikasi mekanika fluida internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri ke besarnya daerah wake pada Bab 7-10. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Eksternal Geometri terhadap Transisi</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bahwa gradien tekanan positif mempercepat transisi laminar menjadi turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan stabilitas aliran laminar di zona dp/dx &lt; 0 vs dp/dx &gt; 0.</p>
  <h4>Poin bahasan</h4><p>Perbedaan profil stabil (penuh) vs tak stabil (bertitik belok); efek gabungan kekasaran + APG.</p>
  <h4>Definisi &amp; notasi</h4><p>Pressure-Induced Transition: percepatan perubahan aliran dari laminar ke turbulen yang dipicu perlambatan aliran luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kualitatif: dp/dx &lt; 0 menunda transisi (menjaga laminar); dp/dx &gt; 0 mempercepat transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: desain fuselage ramping menempatkan penampang maksimum lebih ke belakang agar sebagian besar panjang depan berada di zona dp/dx &lt; 0 yang hemat gesek. Latihan: mengapa transisi terjadi lebih awal di sisi belakang silinder (kunci: karena adanya gradien tekanan merugikan).</p>
  <h4>Batas Cakupan</h4><p>Korelasi empiris transisi e^N berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan transisi Bab 4A. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbedaan Pelat Datar vs Badan Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alasan model Blasius tidak cukup untuk menghitung tahanan badan tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dua sumber drag utama: gesek kulit (skin friction) dan tekanan/bentuk (pressure/form drag).</p>
  <h4>Poin bahasan</h4><p>Pelat datar sejajar: ~100% drag gesek; pelat datar tegak lurus: ~100% drag tekanan; silinder/bola: kombinasi keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Drag Decomposition: F_D = F_D,friction + F_D,pressure.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pelat sejajar dp/dx = 0 tidak ada separasi; pada badan lengkung dp/dx &gt; 0 memicu separasi dan wake bertekanan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selembar pelat tipis yang diputar dari posisi sejajar ke posisi tegak lurus mengalami lonjakan gaya hambat puluhan hingga ratusan kali lipat akibat lahirnya drag tekanan. Latihan: komponen drag mana yang dominan pada pelat tipis tegak lurus aliran (kunci: drag tekanan/bentuk).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok teori pelat datar menuju fenomena separasi Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk langsung ke separasi dan wake di Bab 7. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Separasi Aliran dan Pembentukan Wake pada Badan Tumpul</h2></summary>
<p><strong>Catatan:</strong> Mekanisme lepasnya aliran dari permukaan dan lahirnya daerah olakan bertekanan rendah.</p>
  <details>
  <summary><h3>A. Kriteria Matematis Titik Separasi (tau_w = 0)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik eksak pada permukaan tempat aliran mulai terlepas dan berbalik arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perkembangan profil kecepatan sebelum, tepat di, dan sesudah titik separasi.</p>
  <h4>Poin bahasan</h4><p>Gradien dinding menurun -&gt; tepat nol (du/dy|_0 = 0) -&gt; negatif (aliran balik / backflow) di belakang titik separasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Separation Point: lokasi di dinding saat tegangan geser menjadi nol (tau_w = 0) dan aliran utama terangkat meninggalkan permukaan benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat separasi 2D tunak: (du/dy)|_{y=0} = 0 dan tau_w = 0; sesudahnya u &lt; 0 dekat dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silinder halus dengan lapisan batas laminar, separasi terjadi lebih awal sekitar sudut theta ~ 82 derajat dari titik stagnasi depan. Latihan: bagaimana arah aliran fluida tepat di dekat dinding setelah titik separasi (kunci: berbalik arah melawan aliran bebas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas separasi 3D kompleks atau stall dinamik sayap.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep gradien tekanan merugikan Bab 6A. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Wake dan Penurunan Tekanan Belakang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana daerah olakan di belakang benda menciptakan gaya hambat bentuk yang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ukuran wake terhadap selisih tekanan depan-belakang (P_depan - P_belakang).</p>
  <h4>Poin bahasan</h4><p>Titik stagnasi depan (P_max = P_inf + 0,5 rho U^2); daerah wake bertekanan rendah; pusaran terlepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Wake: zona aliran berolak dan lambat di belakang titik separasi di mana energi kinetik terdisipasi dan tekanan gagal pulih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Makin lebar penampang wake di belakang benda, makin rendah tekanan rata-rata belakang sehingga drag tekanan makin besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bola golf, memindahkan titik separasi ke belakang memperkecil lebar wake dan memangkas drag tekanan hampir separuh. Latihan: mengapa tekanan tinggi di depan tidak dibatalkan oleh tekanan belakang pada badan tumpul (kunci: karena separasi mencegah pemulihan tekanan di sisi belakang).</p>
  <h4>Batas Cakupan</h4><p>Visualisasi wake turbulen penuh biasanya memerlukan uji terowongan angin atau CFD.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci memahami drag crisis Bab 11 dan streamlining Bab 10. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan Separasi: Lapisan Batas Laminar vs Turbulen</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan posisi titik separasi antara dua rezim lapisan batas pada silinder/bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan aliran turbulen mampu menempel lebih lama melawan tekanan merugikan.</p>
  <h4>Poin bahasan</h4><p>Momentum dekat dinding lebih tinggi pada turbulen; posisi separasi silinder: ~82 deg (laminar) vs ~120 deg (turbulen).</p>
  <h4>Definisi &amp; notasi</h4><p>Delayed Separation: penundaan pelepasan aliran ke belakang permukaan karena pencampuran momentum turbulen mengisi ulang energi fluida dekat dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut separasi turbulen (~120 deg) &gt; sudut separasi laminar (~82 deg) pada silinder/bola.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih ~38 derajat tersebut memotong lebar wake secara drastis sehingga koefisien drag silinder terjun dari ~1,2 menjadi ~0,3! Latihan: mengapa aliran laminar lebih cepat lepas dibanding turbulen (kunci: karena momentum di dekat dindingnya jauh lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Catatan: pada pelat datar tanpa separasi, turbulen tetap ber-drag lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fenomena drag crisis pada Bab 11. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Pelepasan Pusaran Karman (Vortex Shedding) dan Bilangan Strouhal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pelepasan pusaran bergantian pada silinder/tiang yang berpotensi memicu getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi pelepasan pusaran dari bilangan Strouhal.</p>
  <h4>Poin bahasan</h4><p>Karman vortex street (pada rentang Re tertentu); frekuensi f; rumus St = f*D/U_inf (~0,20 untuk silinder); risiko resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Strouhal Number (St): bilangan tak berdimensi yang menyatakan frekuensi pelepasan pusaran bergantian di belakang badan tumpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>f = (St x U_inf) / D; untuk silinder pada Re ~ 10^3..10^5, St ~ 0,20.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: angin 10 m/s menerpa kabel/cerobong berdiameter D = 0,25 m (St = 0,20) menghasilkan frekuensi pusaran f = (0,20 x 10) / 0,25 = 8,0 Hz. Latihan: hitung frekuensi jika angin naik ke 15 m/s (kunci: 12,0 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kelelahan getaran struktur elastis penuh.</p>
  <h4>Keterkaitan</h4><p>Penting untuk aplikasi pipa eksternal, kabel listrik, dan cerobong di Bab 13-14. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Dasar Mengendalikan Separasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga pendekatan rekayasa sederhana untuk menekan kerugian separasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan streamlining bentuk, pemicu turbulen (dimple/vortex generator), dan celah/hisap batas.</p>
  <h4>Poin bahasan</h4><p>Meruncingkan ekor (mengurangi APG); trip wire/dimple (menambah momentum dekat dinding); splitter plate di belakang silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Flow Control: modifikasi geometri pasif atau aktif guna menggeser titik separasi ke belakang dan memperkecil wake.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih strategi pasif (streamlining/strakes) terlebih dahulu karena hemat biaya dan tanpa konsumsi daya tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirip spiral (helical strakes) pada cerobong industri memecah pelepasan pusaran Karman sehingga cerobong tidak bergoyang hebat saat angin kencang. Latihan: sebutkan 1 metode pasif pengurang separasi pada bodi truk (kunci: fairing atap atau boat-tail belakang).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol aliran aktif plasma atau aktuator piezoelektrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori separasi ke desain badan aerodinamis Bab 10. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Koefisien Drag dan Luas Acuan</h2></summary>
<p><strong>Catatan:</strong> Definisi gaya hambat total, pemilihan luas acuan, dan penjumlahan drag komponen.</p>
  <details>
  <summary><h3>A. Persamaan Gaya Drag dan Bilangan Tak Berdimensi C_D</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus standar gaya drag untuk menghitung tahanan benda dalam fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan C_D (drag total) dari C_f (khusus gesek kulit) dan menghitung gaya dari tekanan dinamis.</p>
  <h4>Poin bahasan</h4><p>Tekanan dinamis q = 0,5 rho U_inf^2; F_D = C_D x q x A; satuan konsisten (N, kg/m^3, m/s, m^2).</p>
  <h4>Definisi &amp; notasi</h4><p>Drag Coefficient (C_D): rasio tak berdimensi gaya drag total terhadap gaya tekanan dinamis dikalikan luas acuan A.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_D = F_D / (0,5 x rho x U_inf^2 x A) -&gt; F_D = C_D x 0,5 x rho x U_inf^2 x A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mobil dengan C_D = 0,30 dan luas frontal A = 2,2 m^2 melaju 30 m/s di udara (rho = 1,2 kg/m^3) mengalami F_D = 0,30 x 0,5 x 1,2 x 900 x 2,2 = 356,4 N. Latihan: hitung F_D jika kecepatan turun ke 15 m/s (kunci: 89,1 N, tepat 1/4-nya!).</p>
  <h4>Batas Cakupan</h4><p>Koefisien C_D selalu terikat pada definisi luas acuan A yang digunakan.</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan inti Bab 8 hingga Bab 16. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Luas Acuan: Frontal Area vs Wetted Area vs Planform Area</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan fatal mencampur nilai C_D dari tabel dengan definisi luas yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih luas proyeksi frontal untuk badan tumpul dan luas basah untuk benda ramping/pelat.</p>
  <h4>Poin bahasan</h4><p>Frontal area (mobil, bola, silinder, gedung: A = D*L atau pi*D^2/4); Wetted area (lambung kapal, pelat datar); Planform area (sayap).</p>
  <h4>Definisi &amp; notasi</h4><p>Reference Area (A): luas proyeksi konvensi yang dipakai saat koefisien C_D diukur di terowongan angin.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_D,1 x A_1 = C_D,2 x A_2 (gaya fisik F_D selalu sama, hanya angka koefisien berubah sesuai basis luasnya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: C_D silinder melintang ~1,2 dihitung terhadap luas frontal A = D x L, bukan terhadap luas selimut pi x D x L. Latihan: jika C_D = 0,40 terhadap frontal 2 m^2, berapa nilai C_D ekuivalen terhadap wetted area 8 m^2 (kunci: 0,10).</p>
  <h4>Batas Cakupan</h4><p>Selalu periksa keterangan basis luas pada setiap tabel referensi.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan paling umum dalam perhitungan drag rekayasa. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan luas permukaan total (pi D L) untuk silinder dengan nilai C_D = 1,2 sehingga hasil gaya drag menjadi pi kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Drag Gesek (C_D,f) dan Drag Tekanan (C_D,p)</h3></summary>
  <p><strong>Catatan:</strong> Memahami porsi kedua mekanisme tahanan pada berbagai rasio ketebalan/panjang benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat pergeseran dominasi dari pelat datar menuju pelat tegak lurus.</p>
  <h4>Poin bahasan</h4><p>C_D = C_D,f + C_D,p; pelat sejajar (0% tekanan, 100% gesek); airfoil tipis (~80-90% gesek); silinder (~97% tekanan, ~3% gesek pada Re tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Form Drag (C_D,p): tahanan akibat ketidaksimetrisan distribusi tekanan antara bagian depan dan wake belakang benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Makin tumpul benda (rasio tebal/panjang besar), makin dominan porsi C_D,p terhadap C_D total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silinder ber-Re 10^5, gaya gesek permukaan hanya menyumbang ~3% drag sementara tekanan wake menyumbang ~97%. Latihan: jika sebuah benda memiliki C_D = 0,80 dan C_D,f = 0,08, berapa persen porsi drag tekanannya (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Pada kecepatan supersonik muncul wave drag (di luar cakupan Buku 09).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sintesis Bab 6E untuk perbandingan bentuk Bab 10. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Terminal Benda Jatuh dalam Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan gaya berat, gaya apung, dan gaya drag untuk menghitung kecepatan akhir stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus kecepatan terminal bola atau benda jatuh bebas di udara/air.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan W = F_B + F_D; kecepatan konstan saat percepatan nol; aplikasi parasut, hujan, dan sedimentasi partikel.</p>
  <h4>Definisi &amp; notasi</h4><p>Terminal Velocity (V_t): kecepatan konstan maksimum benda jatuh ketika gaya hambat ke atas ditambah gaya apung tepat mengimbangi berat benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_t = sqrt(2 x (rho_b - rho_f) x g x Vol / (C_D x rho_f x A)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bola jatuh di udara (F_B diabaikan) dengan massa 0,15 kg, C_D = 0,50, A = 0,0042 m^2, rho = 1,2 kg/m^3 -> V_t = sqrt(2 x 0,15 x 9,81 / (0,50 x 1,2 x 0,0042)) = sqrt(2,943 / 0,00252) ~ 34,2 m/s. Latihan: jika luas parasut diperbesar 4x dengan C_D sama, bagaimana V_t berubah (kunci: turun menjadi separuhnya).</p>
  <h4>Batas Cakupan</h4><p>Jika nilai Re berubah jauh selama jatuh, C_D perlu diiterasi.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung persamaan drag Bab 8A. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Penjumlahan Drag Komponen dan Pengaruh Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Menaksir drag total sistem gabungan (mis. sepeda, truk + kaca spion, tiang + antena).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep drag area (C_D x A) yang dapat dijumlahkan untuk estimasi awal.</p>
  <h4>Poin bahasan</h4><p>F_D,total = q x sum(C_D,i x A_i); efek interferensi saat dua komponen saling menutupi (drafting) atau saling mengganggu wake.</p>
  <h4>Definisi &amp; notasi</h4><p>Drag Area (C_D A): hasil kali koefisien drag dan luas acuan dalam satuan m^2 yang praktis untuk menjumlahkan kontribusi tiap bagian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan awal: (C_D A)_total ~ sum(C_D,i A_i) x faktor_interferensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bodi mesin memiliki C_D A = 1,2 m^2 dan dua cermin/sensor tambahan masing-masing C_D = 1,1 dan A = 0,05 m^2 -&gt; tambahan C_D A = 0,11 m^2 -&gt; total ~ 1,31 m^2 (+9,2%). Latihan: hitung total C_D A jika ada 4 batang penopang (C_D = 1,2, A = 0,02 m^2) ditambahkan ke bodi 0,8 m^2 (kunci: 0,896 m^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji terowongan angin untuk interaksi jarak sangat dekat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode estimasi cepat untuk pipa dan struktur Bab 13-14. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Gaya Lift dan Koefisien Lift (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Definisi gaya tegak lurus aliran, rasio lift-to-drag, dan efek Magnus dasar.</p>
  <details>
  <summary><h3>A. Definisi Gaya Lift (F_L) dan Koefisien Lift (C_L)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa lift adalah komponen gaya fluida yang tegak lurus terhadap arah aliran datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F_L memakai rumus tak berdimensi serupa drag.</p>
  <h4>Poin bahasan</h4><p>Orientasi gaya (Drag sejajar aliran, Lift tegak lurus aliran); downforce sebagai lift negatif pada mobil; asal beda tekanan atas-bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Lift Force (F_L): gaya bersih tegak lurus terhadap vektor kecepatan free-stream U_inf akibat ketidaksimetrisan distribusi tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_L = C_L x 0,5 x rho x U_inf^2 x A; besarnya sangat bergantung pada sudut serang (angle of attack) dan bentuk benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: spoiler belakang mobil (A = 0,4 m^2) pada 30 m/s (rho = 1,2 kg/m^3) dengan C_L = -0,80 menghasilkan downforce F_L = -0,80 x 0,5 x 1,2 x 900 x 0,4 = -172,8 N. Latihan: hitung besar F_L jika kecepatan mobil menjadi 20 m/s (kunci: -76,8 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori aerodinamika sayap 3D Prandtl atau kompresibilitas mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan gaya utama fluida selain drag Bab 8. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Lift-to-Drag (L/D) sebagai Ukuran Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi bentuk pengangkat fluida melalui perbandingan gaya guna terhadap gaya rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan perancang mencari nilai L/D tinggi untuk efisiensi energi.</p>
  <h4>Poin bahasan</h4><p>Definisi L/D = C_L / C_D; aplikasi pada baling-baling kipas, turbin angin, dan glider; penurunan tajam saat stall.</p>
  <h4>Definisi &amp; notasi</h4><p>Glide / Efficiency Ratio (L/D): ukuran seberapa banyak gaya angkat yang diperoleh per satuan gaya hambat yang harus dilawan.</p>
  <h4>Rumus &amp; prosedur</h4><p>L/D = F_L / F_D = C_L / C_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: profil pengangkat menghasilkan F_L = 800 N dan F_D = 40 N maka L/D = 20. Jika C_L = 0,90 dan C_D = 0,06 maka L/D = 15. Latihan: jika L/D = 12 dan lift 600 N, berapa drag yang timbul (kunci: 50 N).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kurva polar sayap mendalam berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dan Bab 9 secara kuantitatif. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Stall secara Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan drastis gaya lift dan lonjakan drag saat sudut serang terlalu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan stall dengan separasi lapisan batas dari sisi atas permukaan lengkung.</p>
  <h4>Poin bahasan</h4><p>Kenaikan C_L linear pada sudut kecil -&gt; sudut kritis -&gt; separasi besar -&gt; C_L jatuh dan C_D melompat tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Stall: kondisi kehilangan gaya angkat mendadak akibat aliran udara tidak lagi mampu menempel di permukaan atas karena APG ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari pengoperasian sudu kipas, pompa, atau turbin di luar batas sudut serang aman sebelum sudut stall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas aksial ventilasi yang sudut sudunya terlalu curam mengalami stall sehingga suara bising naik tetapi aliran udara justru turun drastis. Latihan: apa yang terjadi pada lebar wake tepat saat stall terjadi (kunci: melebar tajam sehingga drag tekanan melonjak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stall dinamik helikopter atau kontrol pesawat.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung teori separasi Bab 7A-7B. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Efek Magnus pada Silinder dan Bola Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya gaya lift pada benda simetris ketika benda tersebut berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui pengaruh kecepatan putar permukaan omega*R terhadap asimetri tekanan.</p>
  <h4>Poin bahasan</h4><p>Putaran mempercepat udara di satu sisi (tekanan turun) dan memperlambat sisi lain (tekanan naik); rasio kecepatan omega R / U_inf.</p>
  <h4>Definisi &amp; notasi</h4><p>Magnus Effect: pembangkitan gaya tegak lurus aliran pada bola atau silinder berputar akibat ketidaksimetrisan sirkulasi udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah gaya Magnus menuju sisi tempat kecepatan putar permukaan searah dengan aliran bebas (tekanan lebih rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola tendangan pisang di sepak bola atau rotor Flettner pada kapal modern memanfaatkan efek Magnus untuk menghasilkan gaya samping/dorong. Latihan: mengapa bola ping-pong ber-topspin menukik lebih cepat ke bawah (kunci: karena tekanan udara di atas lebih tinggi daripada di bawah).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus sirkulasi Kutta-Joukowski kompleks.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara sederhana membentuk lift tanpa sayap lengkung. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Umum Membaca Arah Gaya Lift dan Drag</h3></summary>
  <p><strong>Catatan:</strong> Memastikan proyeksi gaya terhadap sumbu aliran dan sumbu benda tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen vertikal dan horizontal jika aliran datang miring terhadap benda.</p>
  <h4>Poin bahasan</h4><p>Drag selalu sejajar V relatif; Lift selalu tegak lurus V relatif; transformasi ke sumbu gravitasi/kendaraan.</p>
  <h4>Definisi &amp; notasi</h4><p>Relative Wind Vector: arah kecepatan fluida yang dirasakan benda (kebalikan vektor gerak benda di udara diam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sudut datang theta: F_x = F_D cos(theta) - F_L sin(theta); F_y = F_D sin(theta) + F_L cos(theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat angin samping bertiup miring pada mobil, gaya hambat aerodinamis tidak murni ke belakang melainkan memiliki komponen gaya geser samping. Latihan: pada arah mana gaya drag bekerja bagi benda yang jatuh lurus ke bawah (kunci: lurus ke atas melawan arah jatuh).</p>
  <h4>Batas Cakupan</h4><p>Menutup pengantar lift sebelum perbandingan badan aerodinamis vs tumpul Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi diagram benda bebas pada studi kasus Bab 16. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Badan Aerodinamis vs Badan Tumpul</h2></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi bentuk untuk menekan tahanan fluida di berbagai kecepatan.</p>
  <details>
  <summary><h3>A. Definisi Geometri dan Rasio Kehalusan (Fineness Ratio)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bentuk memanjang meruncing dari bentuk pendek tumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak memanjangkan ekor terhadap penurunan drag tekanan.</p>
  <h4>Poin bahasan</h4><p>Fineness ratio L/t (panjang dibagi tebal maksimum); profil tetes air (teardrop); nilai optimal L/t ~ 3-4 untuk udara subsonik.</p>
  <h4>Definisi &amp; notasi</h4><p>Streamlined Body: badan yang dirancang melengkung halus agar aliran tetap menempel hampir sampai ekor sehingga wake sangat kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Makin kecil wake akibat streamlining, makin rendah C_D,p; tetapi bila terlalu panjang, C_D,f mulai naik karena luas basah membesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder berdiameter D dan airfoil berketebalan D yang sama memiliki gaya drag sangat berbeda  -  drag airfoil bisa lebih dari 10x lebih kecil! Latihan: mengapa ekor ikan berbentuk meruncing ke belakang (kunci: menekan APG dan memperkecil wake).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi bentuk numerik adjoint CFD.</p>
  <h4>Keterkaitan</h4><p>Menerapkan komposisi drag Bab 8C. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Langsung: Silinder Diameter D vs Badan Ramping Tebal D</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan drag benda berpenampang frontal sama pada kecepatan identical.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan drag nyata untuk menyadarkan besarnya penalti bentuk tumpul.</p>
  <h4>Poin bahasan</h4><p>Silinder C_D ~ 1,2 vs teardrop C_D ~ 0,04-0,08 (berbasis tebal D); bahkan kawat tipis bisa ber-drag sama dengan airfoil besar!</p>
  <h4>Definisi &amp; notasi</h4><p>Drag Equivalence: perbandingan klasik buku teks antara silinder kecil berdiameter d dan strut aerodinamis jauh lebih besar yang menghasilkan drag identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika C_D,sil = 1,2 dan C_D,str = 0,06, maka pada drag sama berlaku d_sil x 1,2 = t_str x 0,06 -&gt; t_str = 20 x d_sil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: satu strut aerodinamis setebal 20 cm (C_D = 0,06) memiliki drag yang tepat sama dengan satu batang kawat bulat berdiameter 1 cm (C_D = 1,2)! Latihan: hitung rasio tebal terhadap diameter jika C_D,str = 0,10 dan C_D,sil = 1,2 (kunci: 12 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bilangan Reynolds menengah-tinggi (Re ~ 10^4..10^6).</p>
  <h4>Keterkaitan</h4><p>Bukti kuantitatif paling kuat pentingnya perampingan bentuk. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Trade-Off antara Pengurangan Drag Tekanan dan Kenaikan Drag Gesek</h3></summary>
  <p><strong>Catatan:</strong> Menemukan titik optimum perampingan agar benda tidak terlalu panjang dan berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan ekor ramping tak terhingga justru menaikkan total drag.</p>
  <h4>Poin bahasan</h4><p>Kurva C_D total vs rasio L/t; dominasi tekanan pada L/t kecil; dominasi gesek kulit pada L/t sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Optimal Fineness Ratio: rasio L/t di mana jumlah penurunan drag tekanan dan kenaikan drag gesek mencapai nilai drag total minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk badan aksisimetris di fluida inkompresibel, titik optimum klasik berada di kisaran L/t ~ 3 hingga 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bodi kapal selam dan mobil tenaga surya tidak dibuat runcing tak berujung, melainkan memilih rasio L/t sekitar 4-6 demi efisiensi drag dan ruang dalam. Latihan: komponen drag mana yang meningkat jika benda terus dipanjangkan melampaui optimum (kunci: drag gesek kulit karena luas basah membesar).</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan ruang kabin dan struktur tetap menjadi kendala nyata desain.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8C dan Bab 10A. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Streamlining Tidak Efektif (Re Sangat Rendah)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa pada aliran merayap (Stokes flow, Re &lt;&lt; 1), drag tekanan kecil dan bentuk ramping justru merugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kembali intuisi desain untuk partikel mikro, bakteri, atau oli kental.</p>
  <h4>Poin bahasan</h4><p>Aliran merayap (creeping flow); tidak ada wake separasi pada Re &lt; 1; drag didominasi gesekan viskos murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Creeping Flow (Re &lt; 1): rezim di mana gaya viskos jauh melampaui inersia sehingga aliran melilit benda simetris depan-belakang tanpa separasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola pada Re &lt;&lt; 1 berlaku Hukum Stokes: F_D = 3 x pi x mu x U_inf x D (C_D = 24 / Re_D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: partikel debu halus di udara dengan Re_D = 0,2 memiliki C_D = 24 / 0,2 = 120. Merampingkan bentuk partikel hanya menambah luas permukaan dan memperbesar drag. Latihan: hitung C_D bola pada Re_D = 0,5 (kunci: 48).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pengaruh Re lengkap diperdalam pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga agar pembaca tidak menggeneralisasi streamlining untuk semua rezim Re. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Aplikasi Perampingan pada Kendaraan dan Peralatan Industri</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip streamlined pada bodi truk, helm balap, dan kisi pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali modifikasi kecil yang paling besar dampak penghematan energinya.</p>
  <h4>Poin bahasan</h4><p>Deflektor kabin truk; pembulatan ujung depan (nose radius); penutup roda; peruncingan belakang (boat-tail).</p>
  <h4>Definisi &amp; notasi</h4><p>Drag Reduction ROI: perubahan bagian depan bertekanan tinggi dan area wake belakang memberi pengurangan drag terbesar per rupiah modifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bulatkan tepi masuk (radius &gt; 0,1 D) untuk mencegah separasi dini di ujung depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan pembulatan sederhana pada tepi depan truk kotak memangkas C_D dari ~1,1 menjadi ~0,75 sehingga konsumsi BBM di jalan tol turun nyata. Latihan: mengapa meruncingkan bagian belakang mobil tidak selalu sepanjang profil tetes air (kunci: dibatasi panjang parkir, biaya, dan keamanan tabrakan).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain aerodinamika kendaraan balap F1 detail.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar aplikasi bangunan dan struktur Bab 14. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengaruh Bilangan Reynolds terhadap Drag</h2></summary>
<p><strong>Catatan:</strong> Perubahan drastis C_D pada silinder dan bola dari Re rendah hingga Re superkritis.</p>
  <details>
  <summary><h3>A. Rezim Stokes / Creeping Flow (Re &lt; 1)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya hambat linier terhadap kecepatan pada partikel mikro dan fluida sangat kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan C_D berbanding terbalik dengan Re pada Re sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Hukum Stokes F_D = 3 pi mu U D; C_D = 24 / Re_D; ketiadaan wake.</p>
  <h4>Definisi &amp; notasi</h4><p>Linear Drag Regime: rezim di mana gaya hambat berbanding lurus dengan kecepatan U (bukan U^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola: C_D = 24 / Re_D; pada Re_D &lt;= 1, galat Hukum Stokes masih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tetesan oli (rho = 900 kg/m^3, D = 0,001 m) jatuh lambat dalam fluida kental (mu = 0,5 Pa.s) dengan U = 0,01 m/s -> Re_D = (900 x 0,01 x 0,001)/0,5 = 0,018; F_D = 3 x pi x 0,5 x 0,01 x 0,001 = 4,71e-5 N. Latihan: hitung C_D pada Re_D = 0,018 (kunci: 1.333).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku saat efek inersia mulai tumbuh (Re &gt; 1).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pengantar Bab 10D. Sumber: White (2011), ed. ke-7, Bab 7; Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Rezim Menengah dan Subkritis (10^3 &lt; Re &lt; 2 x 10^5)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dataran tinggi (plateau) nilai C_D hampir konstan pada bola dan silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai C_D baku untuk perkiraan cepat drag silinder (~1,2) dan bola (~0,47-0,50).</p>
  <h4>Poin bahasan</h4><p>Wake turbulen lebar; separasi laminar stabil di ~82 deg; C_D hampir independen terhadap Re.</p>
  <h4>Definisi &amp; notasi</h4><p>Subcritical Plateau: rentang Re luas di mana C_D silinder bertahan sekitar 1,0-1,2 dan bola sekitar 0,45-0,50.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rezim ini berlaku ketat hukum kuadratik: F_D berbanding lurus dengan U_inf^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bola halus (D = 0,1 m, C_D = 0,47) dalam udara (rho = 1,2 kg/m^3, nu = 1,5e-5 m^2/s) pada 15 m/s memiliki Re_D = 1,0e5 (subkritis); A = pi*(0,1)^2/4 = 0,00785 m^2; F_D = 0,47 x 0,5 x 1,2 x 225 x 0,00785 = 0,50 N. Latihan: sebutkan nilai tipikal C_D silinder halus pada Re = 5e4 (kunci: ~1,2).</p>
  <h4>Batas Cakupan</h4><p>Nilai sedikit berubah menurut rasio panjang/diameter (L/D) silinder.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada kasus pipa eksternal Bab 13. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Drag Crisis (Re ~ 2 x 10^5 - 5 x 10^5)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan tiba-tiba C_D bola dan silinder ketika lapisan batas berubah turbulen sebelum separasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pergeseran sudut separasi Bab 7C ke terjunnya gaya hambat secara dramatis.</p>
  <h4>Poin bahasan</h4><p>Bola halus: C_D turun dari ~0,50 menjadi ~0,10-0,20; Silinder halus: C_D turun dari ~1,2 menjadi ~0,30.</p>
  <h4>Definisi &amp; notasi</h4><p>Drag Crisis: penurunan tajam koefisien drag pada badan tumpul melengkung akibat transisi lapisan batas ke turbulen menunda titik separasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibat C_D anjlok ~60-75%, gaya drag total F_D bisa justru lebih kecil pada kecepatan lebih tinggi di sekitar titik kritis!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bola berdiameter 0,2 m dalam udara di sekitar Re_D = 2e5 (C_D = 0,50) dibandingkan pada Re_D = 4e5 (C_D = 0,15): rasio gaya drag = (0,15 x 4^2) / (0,50 x 2^2) = 2,4 / 2,0 = hanya naik 20% padahal kecepatan berlipat ganda! Latihan: mengapa titik krisis terjadi pada Re lebih rendah jika permukaan kasar (kunci: kekasaran mempercepat transisi lapisan batas menjadi turbulen).</p>
  <h4>Batas Cakupan</h4><p>Terutama terjadi pada permukaan melengkung tanpa sudut tajam.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan teori Bab 4A, 5F, dan 7C. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Benda Bersudut Tajam (Pelat Tegak Lurus, Balok): Independen terhadap Re</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan benda bertepi tajam tidak mengalami fenomena drag crisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa sudut tajam mengunci posisi titik separasi sejak awal.</p>
  <h4>Poin bahasan</h4><p>Separasi selalu terpaku di tepi tajam; lebar wake konstan; C_D pelat datar tegak lurus 3D ~ 1,1-1,2 (2D ~ 2,0).</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed Separation Edge: kondisi geometri bersudut tajam di mana posisi lepasnya aliran tidak bergeser meskipun bilangan Reynolds berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada drag crisis pada balok persegi atau rambu lalu lintas datar pada Re &gt; 10^4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baik angin berkecepatan 5 m/s maupun 30 m/s menerpa papan reklame persegi panjang, nilai C_D tetap sekitar ~1,2-1,9 (sesuai rasio aspek). Latihan: mengapa permukaan kasar tidak menurunkan drag sebuah pelat tegak lurus (kunci: karena titik separasi sudah terkunci mati di tepi tajam).</p>
  <h4>Batas Cakupan</h4><p>Penting sebagai dasar perhitungan beban angin gedung Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda jelas antara badan melengkung vs bangunan bersudut. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Cara Membaca Grafik C_D vs Re untuk Perhitungan Rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan interpolasi sumbu logaritmik ganda saat mencari C_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca urutan logaritma (10^2, 10^3, 10^4, ...) dan memperhitungkan ketidakpastian sekitar 5-10%.</p>
  <h4>Poin bahasan</h4><p>Langkah: hitung Re -&gt; cari posisi pada sumbu log Re -&gt; pilih kurva bentuk &amp; kekasaran sesuai -&gt; baca C_D -&gt; hitung F_D.</p>
  <h4>Definisi &amp; notasi</h4><p>Log-Log Drag Chart: grafik standar mekanika fluida yang memadatkan 8 orde magnitudo bilangan Reynolds dalam satu gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib konversi pangkat sepuluh secara teliti (mis. 3 x 10^5 terletak di sekitar separuh jarak antara 10^5 dan 10^6 pada skala log!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk bola halus pada Re = 10^5, titik berada tepat di garis vertikal 10^5 dengan C_D ~ 0,47. Latihan: sebutkan dua parameter geometri yang menentukan kurva mana yang dipilih pada balok/pelat (kunci: rasio aspek panjang/lebar dan orientasi terhadap arah angin).</p>
  <h4>Batas Cakupan</h4><p>Selalu dokumentasikan asumsi nilai C_D yang dipilih pada laporan hitung.</p>
  <h4>Keterkaitan</h4><p>Menutup bab efek Re menuju katalog bentuk 2D/3D Bab 12. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tahanan Berbagai Bentuk 2D dan 3D</h2></summary>
<p><strong>Catatan:</strong> Pengaruh rasio aspek dan orientasi terhadap koefisien drag benda teknik.</p>
  <details>
  <summary><h3>A. Pengaruh Rasio Aspek (L/D) pada Silinder dan Pelat</h3></summary>
  <p><strong>Catatan:</strong> Memahami penurunan nilai C_D benda berujung bebas akibat aliran bocor di sekitar ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan benda 2D tak hingga dengan benda 3D berhingga.</p>
  <h4>Poin bahasan</h4><p>Silinder L/D = inf (C_D ~ 1,2) vs L/D = 5 (~0,74) vs L/D = 1 (~0,63); pelat persegi (1,17) vs strip panjang (~2,0).</p>
  <h4>Definisi &amp; notasi</h4><p>Aspect Ratio Effect: efek tiga dimensi ketika fluida dapat mengalir memutar melewati ujung atas/bawah benda sehingga menaikkan tekanan belakang dan menurunkan C_D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor reduksi rasio aspek saat menghitung tiang pendek, rambu, atau balok berujung bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa panjang membentang penuh antar dinding (2D) memiliki C_D ~ 1,2, jauh lebih tinggi dari tiang bendera pendek (L/D = 5, C_D ~ 0,74). Latihan: mengapa aliran bocor di ujung menurunkan drag tekanan (kunci: karena udara masuk ke daerah wake belakang sehingga tekanan negatif melemah).</p>
  <h4>Batas Cakupan</h4><p>Hanya ringkasan angka referensi untuk Re &gt; 10^4.</p>
  <h4>Keterkaitan</h4><p>Mencegah pemakaian nilai 2D untuk benda pendek 3D. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11; White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Benda Cembung vs Cekung (Hemisphere Cup / Anemometer)</h3></summary>
  <p><strong>Catatan:</strong> Melihat besarnya pengaruh arah hadap lengkungan terhadap koefisien drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip kerja anemometer cangkir yang memanfaatkan perbedaan C_D depan dan belakang.</p>
  <h4>Poin bahasan</h4><p>Cangkir menghadap angin (cekung, C_D ~ 1,42) vs menghadap belakang (cembung, C_D ~ 0,38-0,42).</p>
  <h4>Definisi &amp; notasi</h4><p>Directional Drag Asymmetry: perbedaan lebih dari 3x lipat koefisien drag tergantung sisi mana yang menyambut aliran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio gaya pada kecepatan angin sama: F_cekung / F_cembung ~ 1,42 / 0,40 ~ 3,55.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cangkir anemometer memanfaatkan sisi cekung yang menangkap angin (C_D = 1,42) dan sisi cembung yang mudah kembali melawan angin (C_D = 0,40) sehingga terus berputar. Latihan: berapa gaya pada mangkok A = 0,01 m^2 di angin 10 m/s (rho = 1,2) saat menghadap cekung (kunci: 0,85 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aerodinamika turbin angin tipe Savonius detail.</p>
  <h4>Keterkaitan</h4><p>Ilustrasi nyata pentingnya bentuk terhadap separasi wake. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien Drag Persegi, Segitiga, dan Elips</h3></summary>
  <p><strong>Catatan:</strong> Memilih penampang batang struktural yang lebih hemat tahanan angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan drag penampang persegi, persegi diputar 45 derajat (belah ketupat), dan elips.</p>
  <h4>Poin bahasan</h4><p>Persegi normal (~2,0); belah ketupat (~1,6); silinder (~1,2); elips 2:1 (~0,6); elips 4:1 (~0,35).</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-Section Sensitivity: pemilihan orientasi dan bentuk profil penampang batang dapat memangkas beban angin hingga lebih dari 50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mengganti tiang penampang kotak menjadi elips atau bulat secara nyata menurunkan gaya geser angin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada menara luar ruang berkecepatan angin tinggi, penggunaan pipa bulat (C_D = 1,2) jauh lebih ekonomis untuk fondasi dibanding balok kotak (C_D = 2,0). Latihan: hitung penghematan persen drag jika profil kotak (2,0) diganti elips 2:1 (0,6) pada lebar D sama (kunci: turun 70%).</p>
  <h4>Batas Cakupan</h4><p>Angka merupakan pendekatan 2D pada Re ~ 10^4 - 10^5.</p>
  <h4>Keterkaitan</h4><p>Membantu estimasi awal struktur rangka Bab 14. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Efek Dinding dan Tanah (Ground Effect Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali perubahan drag saat benda berada sangat dekat dengan permukaan lantai atau tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penyempitan celah bawah pada kendaraan dan bangunan.</p>
  <h4>Poin bahasan</h4><p>Aliran dipercepat di celah sempit; perubahan distribusi tekanan bawah; aplikasi mobil, pipa dekat lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground Proximity Effect: perubahan pola wake dan tekanan akibat kehadiran batas padat di dekat sisi bawah benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran terowongan angin untuk kendaraan darat wajib mempertimbangkan batas lantai (moving belt).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa minyak yang diletakkan menempel tepat di atas dasar laut mengalami distribusi gaya drag dan lift yang berbeda dibanding pipa melayang jauh dari dasar. Latihan: sebutkan mengapa uji mobil di terowongan angin memerlukan lantai bergerak (kunci: agar tidak tumbuh lapisan batas palsu di bawah roda mobil).</p>
  <h4>Batas Cakupan</h4><p>Bukan pembahasan aerodinamika sayap ground effect penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data tabel terowongan angin dengan kondisi nyata lapangan. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Efek Porositas (Kawat Kasa, Pagar, Jaring)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir pengurangan beban angin bila suatu permukaan memiliki lubang tembus udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan rasio soliditas terhadap koefisien drag efektif.</p>
  <h4>Poin bahasan</h4><p>Soliditas (beta = luas padat / luas total); aliran menembus lubang menaikkan tekanan belakang dan meredam wake.</p>
  <h4>Definisi &amp; notasi</h4><p>Porous Drag Reduction: pagar berlubang atau layar jaring mengalami gaya drag lebih rendah daripada dinding penuh namun tetap meredam angin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pagar solid penuh (beta = 1) memberi gaya maksimum; menurunkan soliditas mengurangi gaya drag secara signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: papan reklame besar di daerah berangin kencang terkadang memakai bahan vinyl berlubang (mesh) agar beban tiang penyangga jauh lebih aman. Latihan: apa efek utama menambahkan lubang teratur pada penghalang angin terhadap wake belakang (kunci: menaikkan tekanan dasar wake sehingga memperkecil drag).</p>
  <h4>Batas Cakupan</h4><p>Korelasi detail jaring bergantung pada geometri tenunan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi katalog bentuk sebelum bahasan pipa eksternal Bab 13. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Drag pada Pipa Eksternal dan Susunan Tabung</h2></summary>
<p><strong>Catatan:</strong> Aplikasi langsung koefisien drag silinder pada pipa melintang angin atau air.</p>
  <details>
  <summary><h3>A. Gaya Drag pada Satu Pipa Tunggal Melintang Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya hambat lateral pada pipa terbuka atau kabel tegangan melintang angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan A = D x L, menghitung Re_D, memilih C_D, dan mencari gaya total serta gaya per meter.</p>
  <h4>Poin bahasan</h4><p>Pipa berinsulasi vs tanpa insulasi; beban angin lateral; momen lentur pada tumpuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Drag per Unit Length (F_D'): gaya hambat per meter panjang pipa (F_D' = C_D x 0,5 x rho x U_inf^2 x D).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_D' = C_D x 0,5 x rho x U_inf^2 x D; F_D,total = F_D' x L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa D = 0,20 m panjang L = 6 m diterpa angin 20 m/s (rho = 1,2 kg/m^3, nu = 1,5e-5) -> Re_D = 2,67e5 (kritis/transisi, konservatif ambil C_D = 1,0) -> F_D' = 1,0 x 0,5 x 1,2 x 400 x 0,20 = 48 N/m -> total 288 N. Latihan: hitung gaya total bila panjang pipa 10 m (kunci: 480 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perpindahan kalor penukar kalor bank tabung (rumpun Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata dari data silinder Bab 11B. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Efek Susunan Pipa Berjejer (Tandem dan Staggered)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali efek bayangan wake (shielding) saat dua atau lebih pipa berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan pipa belakang dalam susunan tandem mengalami drag lebih kecil dibanding pipa depan.</p>
  <h4>Poin bahasan</h4><p>Susunan segaris (tandem) vs selang-seling (staggered); jarak pusat-ke-pusat S/D; efek percepatan aliran pada celah sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>Wake Shielding: penurunan kecepatan efektif yang mengenai pipa belakang karena berada di dalam daerah wake pipa depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jarak rapat tandem (S/D &lt; 3), drag pipa kedua turun tajam bahkan bisa mendekati nol; pada jarak sangat jauh (S/D &gt; 6) pulih mendekati pipa tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua tiang kabel sejajar searah angin mengurangi beban pipa belakang namun tetap perlu dicek terhadap potensi getaran wake-induced. Latihan: susunan mana yang memberi hambatan aliran lebih besar pada kerapatan sama (kunci: staggered/selang-seling karena menghalangi jalur lurus aliran).</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan hanya sekilas; penurunan tekanan bank tabung rinci ada di Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Memperluas kasus pipa tunggal 13A. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Pipa Bawah Laut dan Beban Arus Air</h3></summary>
  <p><strong>Catatan:</strong> Menyadari besarnya gaya drag dalam air dibanding udara karena rapat massa ~800x lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan gaya drag pipa pada kecepatan kecil di air terhadap kecepatan besar di udara.</p>
  <h4>Poin bahasan</h4><p>rho_air ~ 1.000-1.025 kg/m^3 vs rho_udara ~ 1,2 kg/m^3; tambahan kekasaran biota laut (marine growth).</p>
  <h4>Definisi &amp; notasi</h4><p>Density Multiplier: pada kecepatan dan ukuran yang sama, gaya drag air laut sekitar 850 kali lebih besar daripada udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_D,air / F_D,udara ~ rho_air / rho_udara ~ 850 (pada C_D sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa D = 0,20 m dalam arus laut 1 m/s (rho = 1025 kg/m^3, C_D = 1,2) mengalami F_D' = 1,2 x 0,5 x 1025 x 1 x 0,20 = 123 N/m (setara angin ~30 m/s!). Latihan: mengapa pertumbuhan teritip pada pipa bawah laut menaikkan drag dua kali lipat secara tidak langsung (kunci: menaikkan diameter efektif D dan menambah kekasaran permukaan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas beban gelombang osilasi Morison tingkat kelautan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menekankan peran rho pada rumus drag Bab 8A. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Cepat Getaran Vortex-Induced pada Pipa Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah frekuensi pelepasan pusaran Karman mendekati frekuensi alami pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi shedding f dan membandingkannya dengan ambang bahaya struktur.</p>
  <h4>Poin bahasan</h4><p>Bilangan Strouhal St ~ 0,20; risiko lock-in saat f_vortex ~ f_natural; mitigasi dengan klem penyangga atau strakes.</p>
  <h4>Definisi &amp; notasi</h4><p>Vortex Lock-In: fenomena resonansi ketika frekuensi pelepasan pusaran terkunci pada frekuensi alami getaran pipa sehingga amplitudo melonjak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman awal: jauhkan f_vortex = St x U / D dari rentang 0,7-1,3 x f_natural pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pipa D = 0,10 m dalam angin 12 m/s memiliki f_vortex = 0,20 x 12 / 0,10 = 24 Hz; jika frekuensi alami bentang pipa adalah 23 Hz, perlu dipasang penyangga tambahan agar aman. Latihan: bagaimana cara sederhana menaikkan frekuensi alami pipa (kunci: perpendek jarak antar penyangga/klem).</p>
  <h4>Batas Cakupan</h4><p>Analisis modal elemen hingga (FEA) di luar cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Strouhal dari Bab 7D. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Estimasi Drag Pipa Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah periksa singkat saat menghitung beban fluida eksternal pada jalur pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kesalahan diameter insulasi, rapat massa, atau basis luas.</p>
  <h4>Poin bahasan</h4><p>Pakai diameter luar insulasi (bukan ID pipa); cek suhu fluida luar; cek faktor keamanan desain.</p>
  <h4>Definisi &amp; notasi</h4><p>External Pipe Check: verifikasi wajib sebelum angka beban diteruskan ke tim perancang penyangga struktural.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu laporkan nilai F_D (N), C_D yang dipakai, nilai Re_D, dan kondisi puncak angin/arus yang diasumsikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja 4 inci (OD 114 mm) yang dibungkus insulasi 50 mm memiliki diameter luar aerodinamis D = 214 mm (hampir 2x lipat!). Latihan: mengapa lupa memasukkan tebal insulasi menyebabkan desain penyangga tidak aman (kunci: gaya drag terhitung menjadi hampir separuh dari beban aktual).</p>
  <h4>Batas Cakupan</h4><p>Menutup aplikasi pipa eksternal menuju beban angin bangunan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode serupa untuk struktur bangunan Bab 14. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Drag pada Bangunan dan Struktur Luar (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Estimasi dasar gaya dan momen guling angin pada gedung, papan reklame, dan menara.</p>
  <details>
  <summary><h3>A. Gaya Angin pada Dinding Tegak dan Papan Reklame</h3></summary>
  <p><strong>Catatan:</strong> Menaksir beban angin frontal pada permukaan datar besar yang berdiri di ruang terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan dinamis angin dan mengalikan dengan C_D serta luas frontal.</p>
  <h4>Poin bahasan</h4><p>C_D pelat/papan datar sekitar 1,2-1,9 (sesuai rasio aspek dan jarak dari tanah); peran titik berat beban di setengah tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Wind Load Estimation: pendekatan mekanika fluida dasar untuk menghitung gaya horizontal angin F_W = C_D x 0,5 x rho x U^2 x A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk angin badai kencang 30 m/s (108 km/jam) dan rho = 1,2 kg/m^3, tekanan dinamis q = 0,5 x 1,2 x 900 = 540 Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: papan reklame 4 m x 2 m (A = 8 m^2, C_D = 1,3) diterpa angin 25 m/s (q = 375 Pa) mengalami F_W = 1,3 x 375 x 8 = 3.900 N. Latihan: hitung F_W jika kecepatan angin meningkat ke 35 m/s (kunci: q = 735 Pa, F_W = 7.644 N).</p>
  <h4>Batas Cakupan</h4><p>Untuk desain sipil resmi wajib mengikuti kode standar beban angin gedung nasional (di luar cakupan Buku 09).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung data benda bertepi tajam Bab 11D. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Drag pada Bangunan Kotak Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola tekanan angin pada gedung berbentuk balok: sisi depan positif, atap dan belakang negatif (isap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya geser dasar dan memahami bahaya tekanan isap pada atap datar.</p>
  <h4>Poin bahasan</h4><p>Koefisien drag total gedung kotak ~ 1,2-1,4 (tergantung rasio tinggi/lebar); tekanan isap pada sisi belakang dan atap datar.</p>
  <h4>Definisi &amp; notasi</h4><p>Roof Suction Effect: percepatan aliran di tepi atas atap memicu tekanan negatif (isap) yang dapat mengangkat lembaran atap ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya geser dasar total F_base ~ C_D x 0,5 x rho x U_ref^2 x (B x H).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: gudang setinggi H = 8 m dan lebar depan B = 20 m (A = 160 m^2, C_D = 1,3) pada angin 20 m/s (q = 240 Pa) menahan gaya total F_base ~ 1,3 x 240 x 160 = 49.920 N (~50 kN). Latihan: mengapa jendela sisi belakang gedung bisa pecah keluar saat badai (kunci: akibat tekanan isap negatif di daerah wake).</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat pengantar konseptual; perhitungan sipil lengkap ada di bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan wake bertekanan rendah Bab 7B ke struktur nyata. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>C. Momen Guling Dasar (Overturning Moment) oleh Angin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung momen lentur pada dasar tiang atau gedung akibat gaya drag angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengasumsikan garis kerja beban seragam di H/2 untuk estimasi awal momen pangkal.</p>
  <h4>Poin bahasan</h4><p>M_base = F_W x L_lengan; perbandingan tiang papan tinggi vs pendek; bahaya kenaikan eksponensial akibat tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Overturning Moment: hasil kali gaya drag angin dengan jarak titik tangkap gaya terhadap fondasi dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kecepatan angin seragam pada papan setinggi H yang menempel lantai: M_base ~ F_W x (H / 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: papan 3.900 N dengan pusat bidang pada ketinggian 6 m dari tanah menghasilkan momen guling M_base = 3.900 x 6 = 23.400 N.m. Latihan: berapa momen guling jika pusat papan dinaikkan ke ketinggian 9 m (kunci: 35.100 N.m).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan profil kecepatan lapisan batas atmosfer penuh (kecuali ringkasan di 14D).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya fluida dengan mekanika dasar fondasi. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Profil Kecepatan Angin terhadap Ketinggian (Lapisan Batas Atmosfer)</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan angin jauh lebih kencang di puncak gedung tinggi dibanding dekat tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan hukum pangkat sederhana untuk memperkirakan kenaikan kecepatan terhadap ketinggian z.</p>
  <h4>Poin bahasan</h4><p>Kekasaran medan (pantai terbuka vs perkotaan padat); rumus U(z) = U_ref x (z / z_ref)^alpha.</p>
  <h4>Definisi &amp; notasi</h4><p>Atmospheric Boundary Layer: lapisan batas skala besar di atas permukaan bumi di mana vegetasi dan bangunan memperlambat angin dekat tanah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai tipikal eksponen alpha ~ 0,14 (medan terbuka/pantai) hingga 0,30 (pusat kota penuh gedung tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada medan terbuka (alpha = 0,14), jika angin di z_ref = 10 m adalah 15 m/s, maka di puncak gedung z = 40 m adalah U = 15 x (40/10)^0,14 ~ 15 x 1,214 = 18,2 m/s (tekanan dinamis naik 47%!). Latihan: mengapa angin kencang lebih berbahaya di lantai 20 dibanding lantai 1 (kunci: karena kecepatan dan tekanan dinamis meningkat terhadap ketinggian).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permodelan cuaca meteorologi.</p>
  <h4>Keterkaitan</h4><p>Menjadikan estimasi drag struktur jauh lebih realistis dibanding asumsi angin seragam. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Pengurangan Beban Angin pada Cerobong dan Menara Rangka</h3></summary>
  <p><strong>Catatan:</strong> Mengenal penggunaan bentuk silinder dan rangka terbuka untuk menekan gaya dan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan drag cerobong bulat vs kotak serta menara kisi berongga.</p>
  <h4>Poin bahasan</h4><p>Penggunaan sirip spiral (helical strakes) pada cerobong; porositas menara transmisi listrik; beban angin es/hujan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aero-Structural Mitigation: penggabungan bentuk penampang hemat drag dan peredam pusaran untuk keselamatan struktur tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cerobong silinder ber-strakes mengurangi risiko resonansi pusaran meskipun sedikit menaikkan nilai C_D rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menara BTS memakai rangka kisi baja berongga (bukan dinding padat) sehingga sebagian besar angin lewat tanpa menghasilkan wake masif. Latihan: sebutkan 1 kelemahan kecil memasang sirip spiral pada cerobong (kunci: sedikit menaikkan koefisien drag statis rata-rata).</p>
  <h4>Batas Cakupan</h4><p>Detail kode baja menara di luar cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7E, Bab 12E, dan Bab 13D. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>F. Batas Pendekatan Fluida Sederhana vs Uji Terowongan Angin</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan angka C_D buku teks cukup dan kapan struktur wajib diuji model/CFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterbatasan asumsi angin tunak seragam di lingkungan perkotaan padat.</p>
  <h4>Poin bahasan</h4><p>Efek lorong angin antar gedung tinggi (channeling); turbulensi hembusan (gust); rekomendasi beralih ke CFD (Buku 12) atau uji fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Engineering Judgment Threshold: kesadaran akan batas model analitik satu parameter sebelum digunakan pada bangunan ikonik atau kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perhitungan buku teks untuk studi awal/struktur sederhana; gunakan uji model atau CFD untuk geometri kompleks dan bangunan sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua gedung pencakar langit berdekatan dapat menciptakan lorong angin lokal yang kecepatannya jauh melebihi angin terbuka sekitarnya. Latihan: sebutkan 1 alasan mengapa CFD kompleks tidak dibahas di Buku 09 (kunci: merupakan cakupan khusus Buku 12).</p>
  <h4>Batas Cakupan</h4><p>Menutup aplikasi struktur sebelum metode eksperimen Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan Buku 09 terhadap Buku 12. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengukuran Lapisan Batas dan Drag (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Dasar eksperimen kecepatan, gaya hambat, dan keserupaan dinamis model skala.</p>
  <details>
  <summary><h3>A. Keserupaan Dinamis (Scaling Bilangan Reynolds) pada Uji Model</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan pengujian model skala kecil wajib menjaga kesamaan bilangan Reynolds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan uji terowongan angin untuk model skala 1:k.</p>
  <h4>Poin bahasan</h4><p>Syarat Re_model = Re_prototipe; rumus U_model = U_proto x (L_proto / L_model) jika fluida sama; batas kompresibilitas udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic Similarity: kesamaan pola aliran dan koefisien drag antara model skala dan benda nyata ketika bilangan tak berdimensi kuncinya (Re) bernilai identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada fluida sama (udara): U_model = k x U_proto (dengan k = skala pengecilan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: model mobil skala 1:5 diuji di udara yang sama untuk mewakili kecepatan jalan 20 m/s membutuhkan U_model = 5 x 20 = 100 m/s (~Mach 0,3, batas atas inkompresibel). Latihan: mengapa uji model di air terkadang menghemat kecepatan uji (kunci: karena viskositas kinematik air sekitar 15x lebih kecil dari udara).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji skala supersonik atau nomor Froude kapal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan makna bilangan Reynolds Bab 1D dalam eksperimen. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9; White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Profil Kecepatan dengan Tabung Pitot-Statis</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketebalan lapisan batas delta(x) secara eksperimen melintasi arah y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan lokal u(y) dari beda tekanan stagnasi dan tekanan statis.</p>
  <h4>Poin bahasan</h4><p>Prinsip Bernoulli lokal; posisi probe traversing arah-y; keterbatasan ukuran fisik tabung di dekat dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Pitot-Static Probe: sensor pengukur tekanan total dikurangi tekanan statis untuk menentukan kecepatan fluida lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>u = sqrt(2 x (P_total - P_statis) / rho).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: manometer membaca beda tekanan 150 Pa pada udara (rho = 1,2 kg/m^3) -> u = sqrt(2 x 150 / 1,2) = sqrt(250) = 15,81 m/s. Latihan: hitung beda tekanan jika kecepatan u = 10 m/s (kunci: 60 Pa).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hot-wire anemometry atau PIV laser secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan teori profil Blasius Bab 3 ke validasi uji. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Gaya Drag Total: Timbangan Gaya vs Wake Survey</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode eksperimen memperoleh koefisien drag C_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep neraca gaya langsung dan integrasi defisit momentum di belakang benda.</p>
  <h4>Poin bahasan</h4><p>Load cell / sting balance di dasar model; koreksi drag tiang penyangga (tare drag); metode wake traverse untuk pelat/airfoil.</p>
  <h4>Definisi &amp; notasi</h4><p>Tare Drag: gaya hambat tambahan yang muncul dari tiang/penyangga model yang harus dikurangkan dari pembacaan total.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_D,model = F_D,terukur - F_D,penyangga; lalu C_D = F_D,model / (0,5 rho U^2 A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: timbangan membaca 4,80 N saat model terpasang dan 0,60 N saat hanya penyangga kosong -> gaya drag model murni adalah 4,20 N. Latihan: mengapa tare drag wajib diukur terpisah (kunci: agar nilai C_D model tidak tergelembung oleh hambatan penyangga).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi sensor strain-gauge elektronik.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi angka tabel C_D Bab 8 dan Bab 12. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Efek Blockage Terowongan Angin</h3></summary>
  <p><strong>Catatan:</strong> Menyadari kenaikan kecepatan buatan apabila ukuran model terlalu besar relatif terhadap penampang uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga rasio luas frontal model terhadap luas terowongan tetap kecil (umumnya &lt; 5-10%).</p>
  <h4>Poin bahasan</h4><p>Kontinuitas mempercepat aliran di celah antara model dan dinding; pembacaan drag menjadi terlalu besar jika tidak dikoreksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Blockage Ratio (BR): perbandingan luas frontal model terhadap luas penampang ruang uji terowongan angin (BR = A_model / A_tunnel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis desain uji: jaga BR &lt;= 0,05 - 0,10 (5% hingga 10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: model mobil berluas frontal 0,25 m^2 di ruang uji 2 m x 1,5 m (A = 3,0 m^2) memiliki BR = 0,25 / 3,0 = 8,3% (masih dalam batas praktis). Latihan: apa akibatnya jika BR mencapai 30% (kunci: percepatan aliran palsu membuat nilai C_D terukur terlalu tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus koreksi blockage dinding berpori lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip kontinuitas dengan kualitas data eksperimen. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Aliran: Benang (Tuft), Asap, dan Pewarna</h3></summary>
  <p><strong>Catatan:</strong> Mengamati lokasi titik separasi dan lebar wake secara visual sebelum menghitung angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode visualisasi sesuai fluida uji (asap untuk udara, pewarna untuk air, benang tuft di permukaan).</p>
  <h4>Poin bahasan</h4><p>Pola benang diam sejajar (menempel) vs benang bergetar/terbalik (separasi); jejak asap di daerah wake.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuft Visualization: menempelkan benang pendek ringan pada permukaan model untuk memetakan daerah aliran menempel vs separasi secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik awal benang mulai melambai tidak teratur atau mengarah ke depan menandai zona separasi lapisan batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan baris benang pada kaca belakang mobil menunjukkan secara cepat area pusaran balik dan efektivitas spoiler. Latihan: mengapa asap efektif untuk mengamati lebar wake di udara berkecepatan rendah (kunci: memperlihatkan batas nyata daerah olakan bertekanan rendah).</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian pengukuran menuju studi kasus integratif Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi visual separasi Bab 7. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Pelat, Pipa, dan Kendaraan</h2></summary>
<p><strong>Catatan:</strong> Tiga contoh hitungan penuh yang memadukan seluruh konsep Buku 09.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Panel Surya Atap Rata (Aliran Campuran)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya hambat gesek dan ketebalan lapisan batas ujung panel pada angin kencang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan baku: Re_L -&gt; x_cr -&gt; C_f,avg -&gt; delta_ujung -&gt; F_D.</p>
  <h4>Poin bahasan</h4><p>Panel 3 m x 1,5 m (1 sisi atas terkena angin sejajar); udara rho=1,2 kg/m^3, nu=1,5e-5 m^2/s; U=10 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrated Flat-Plate Case: gabungan lengkap rumus transisi Bab 4A, ketebalan Bab 4B, dan drag campuran Bab 5A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Re_L = (10 x 3)/1,5e-5 = 2,0e6; x_cr = (5e5 x 1,5e-5)/10 = 0,75 m; C_f,avg = 0,074/(2e6)^0,2 - 1742/2e6 = 4,06e-3 - 0,87e-3 = 3,19e-3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: F_D = 3,19e-3 x 0,5 x 1,2 x 100 x (3 x 1,5) = 0,86 N; delta_ujung turbulen = 0,37 x 3 / (2e6)^0,2 = 0,061 m (61 mm). Latihan: berapa daya angin hilang di permukaan panel (kunci: 8,6 W).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengasumsikan angin sejajar penuh tanpa sudut miring panel.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh alur Bab 3-5. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Tiang Pipa Lampu Jalan dan Risiko Getaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya drag lateral, momen lentur pangkal, dan frekuensi pelepasan pusaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa aspek statis (beban &amp; momen) sekaligus aspek dinamis (Strouhal).</p>
  <h4>Poin bahasan</h4><p>Tiang silinder D = 0,15 m, tinggi H = 8 m; angin U = 18 m/s (rho = 1,2, nu = 1,5e-5); St = 0,20.</p>
  <h4>Definisi &amp; notasi</h4><p>Combined Aero-Static &amp; Shedding Check: verifikasi ganda beban puncak dan potensi resonansi pusaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Re_D = (18 x 0,15)/1,5e-5 = 1,8e5 (subkritis, C_D = 1,2); A = 0,15 x 8 = 1,2 m^2; q = 0,5 x 1,2 x 324 = 194,4 Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: F_D = 1,2 x 194,4 x 1,2 = 279,9 N; M_base ~ 279,9 x 4 = 1.120 N.m; f_vortex = 0,20 x 18 / 0,15 = 24 Hz. Latihan: jika kecepatan angin naik ke 36 m/s (Re_D = 3,6e5, masuk drag crisis), mengapa beban mungkin tidak naik 4x lipat (kunci: karena C_D turun tajam di zona superkritis).</p>
  <h4>Batas Cakupan</h4><p>Profil angin dianggap seragam sebagai estimasi konservatif awal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7D, Bab 11B, Bab 13A, dan Bab 14C. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Perbandingan Drag Boks Truk Sebelum dan Sesudah Deflektor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan daya dan estimasi BBM dari penurunan koefisien drag C_D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah penurunan C_D menjadi angka watt/kW penghematan nyata di jalan tol.</p>
  <h4>Poin bahasan</h4><p>Luas frontal A = 8,5 m^2; U = 25 m/s (90 km/jam); rho = 1,2 kg/m^3; C_D turun dari 0,95 menjadi 0,72.</p>
  <h4>Definisi &amp; notasi</h4><p>Power Saving Analysis: delta_P = (C_D,lama - C_D,baru) x 0,5 x rho x A x U^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>q = 0,5 x 1,2 x 625 = 375 Pa; delta_C_D = 0,23.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: delta_F_D = 0,23 x 375 x 8,5 = 733,1 N; penghematan daya aerodinamis delta_P = 733,1 x 25 = 18.328 W (~18,3 kW!). Latihan: hitung persen pengurangan gaya drag (kunci: 0,23 / 0,95 = 24,2%).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan hambatan gulir ban dan efisiensi termal mesin.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak energi nyata dari streamlining Bab 10E. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Cepat Sensitivitas Parameter (U, D, rho, C_D)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui variabel mana yang paling besar mengubah gaya dan daya hambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan analisis penskalaan untuk mengambil keputusan desain tercepat.</p>
  <h4>Poin bahasan</h4><p>F_D linear terhadap rho, A, C_D namun kuadratik terhadap U; P_D kubik terhadap U (pengaruh paling dominan!).</p>
  <h4>Definisi &amp; notasi</h4><p>Power Law Scaling: perubahan 10% pada kecepatan U menaikkan gaya drag sebesar ~21% dan daya hambat sebesar ~33%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1,1)^2 = 1,21 (+21%); (1,1)^3 = 1,331 (+33,1%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan kecepatan jelajah truk sebesar 10% menghemat sekitar 27% daya aerodinamis ((0,9)^3 = 0,729). Latihan: berapa persen kenaikan daya jika kecepatan bertambah 20% pada C_D tetap (kunci: (1,2)^3 - 1 = +72,8%).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku selama C_D tidak melintasi zona drag crisis.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan praktis bagi insinyur energi dan transportasi. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Verifikasi Kewajaran Angka (Sanity Check)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi salah ketik pangkat, satuan, atau luas acuan dalam laporan perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil hitung terhadap kisaran orde besaran fisik yang masuk akal.</p>
  <h4>Poin bahasan</h4><p>Cek Re_L konsisten; cek C_D berada di 0,04-2,0 (kecuali Re &lt; 1); cek satuan N vs kN; cek tekanan dinamis wajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensional Sanity Check: pemeriksaan cepat 30 detik sebelum angka drag diserahkan untuk desain manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk udara darat pada 10 m/s, q = 60 Pa; pada 20 m/s, q = 240 Pa; pada 30 m/s, q = 540 Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika perhitungan papan kecil 1 m^2 di angin sepoi-sepoi menghasilkan 50.000 N, pasti ada salah titik desimal atau salah satuan rho. Latihan: cek kewajaran nilai F_D = 120 N untuk spion mobil 0,02 m^2 pada 20 m/s (kunci: tidak wajar, seharusnya ~5-6 N).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab studi kasus menuju panduan kesalahan umum Bab 17.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan perhitungan teknik sehari-hari. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Audit Kesalahan Umum Lapisan Batas dan Drag</h2></summary>
<p><strong>Catatan:</strong> Mencegah kekeliruan yang paling sering muncul pada soal dan desain eksternal.</p>
  <details>
  <summary><h3>A. Salah Menggunakan Rumus Laminar pada Re_L &gt; 5 x 10^5</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kesalahan mengabaikan transisi turbulen pada pelat panjang atau berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan langkah pertama selalu menghitung Re_L dan membandingkannya dengan Re_cr.</p>
  <h4>Poin bahasan</h4><p>Under-prediction drag hingga 3-4x lipat bila memakai 1,328/sqrt(Re_L) pada pelat ber-Re jutaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Regime Mismatch Error: memakai korelasi laminar di luar batas keabsahan fisiknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib hitung Re_L: jika &lt;= 5e5 pakai Blasius; jika 5e5 &lt; Re_L &lt;= 1e7 pakai campuran (-1742/Re_L) atau turbulen penuh jika ditrip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Re_L = 4e6, rumus laminar salah memberi 0,66e-3 padahal rumus campuran memberi 3,10e-3 (melenceng hampir 5x!). Latihan: rumus mana yang tepat untuk pelat halus pada Re_L = 1,2e6 (kunci: rumus campuran 0,074/Re^0,2 - 1742/Re).</p>
  <h4>Batas Cakupan</h4><p>Catatan: apabila pelat diberi trip wire di x=0, langsung gunakan 0,074/Re^0,2.</p>
  <h4>Keterkaitan</h4><p>Merangkum disiplin Bab 3-5. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Tertukar Antara C_f,x Lokal dan C_f,avg Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan menghitung gaya total pelat dari koefisien gesek ujung lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat pengali exact antara nilai ujung x=L dan nilai rata-rata seluruh panjang L.</p>
  <h4>Poin bahasan</h4><p>Laminar: C_f,avg = 2,0 x C_f,x(L); Turbulen: C_f,avg = 1,25 x C_f,x(L).</p>
  <h4>Definisi &amp; notasi</h4><p>Local vs Average Confusion: memakai tegangan geser satu titik (di ujung x=L) seolah seragam di seluruh permukaan pelat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari F_D total wajib memakai C_f,avg; untuk mencari tau_w di titik tertentu x wajib memakai C_f,x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat laminar, memakai C_f,x(L) = 0,664/sqrt(Re_L) sebagai nilai rata-rata membuat gaya drag meleset tepat separuhnya (kurang 50%). Latihan: jika C_f,x(L) turbulen = 0,0040, berapa C_f,avg-nya (kunci: 0,0050).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pelat datar halus tanpa gradien tekanan.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian Bab 3D dan Bab 4D. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Lupa Mengalikan Dua Sisi Pelat Datar Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menyadari perbedaan luas basah antara satu sisi (panel atap) vs dua sisi (sirip/pelat bebas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa sketsa aliran fisik sebelum menentukan nilai A.</p>
  <h4>Poin bahasan</h4><p>A_total = 2 x (b x L) bila kedua muka dialiri fluida; A_total = b x L bila hanya satu muka terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Wetted Side Count: kesalahan faktor 2 paling sering terjadi saat menghitung drag sirip atau papan tipis sejajar aliran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis eksplisit `(1 sisi)` atau `(2 sisi)` di samping angka luas A pada setiap lembar hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat pemanas tipis digantung di tengah saluran angin memiliki dua muka terbuka sehingga gaya dragnya tepat 2x pelat menempel dinding. Latihan: berapa luas basah pelat 0,5 m x 2 m yang kedua sisinya terkena aliran (kunci: 2,0 m^2).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan luas frontal pada benda tegak lurus aliran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kehati-hatian Bab 3D dan Bab 5E. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Salah Memilih Basis Luas Acuan pada Tabel C_D</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pencampuran C_D frontal dengan luas permukaan selimut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan definisi A cocok 100% dengan keterangan sumber tabel C_D.</p>
  <h4>Poin bahasan</h4><p>Frontal area (D*L atau pi*D^2/4) untuk badan tumpul; wetted area untuk pelat sejajar/kapal.</p>
  <h4>Definisi &amp; notasi</h4><p>Area Basis Mismatch: memakai nilai C_D silinder = 1,2 tetapi mengalikannya dengan luas selimut pi*D*L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ragu, selalu periksa kembali definisi A di catatan kaki grafik atau tabel referensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai luas selimut pada silinder menghasilkan nilai gaya drag 3,14 kali lebih besar dari nilai sebenarnya. Latihan: sebutkan luas acuan standar untuk menghitung C_D bola (kunci: luas proyeksi lingkaran pi*D^2/4).</p>
  <h4>Batas Cakupan</h4><p>Merangkum peringatan penting Bab 8B.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi konversi data tabel ke gaya nyata. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan Perubahan Properti Fluida terhadap Suhu</h3></summary>
  <p><strong>Catatan:</strong> Memastikan rho dan nu diambil pada suhu operasi yang tepat (bukan selalu 20 C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat pengaruh suhu terhadap rapat massa udara dan viskositas air/oli.</p>
  <h4>Poin bahasan</h4><p>Udara panas (rho turun ~25% di 100 C dibanding 20 C); air panas (viskositas turun tajam sehingga Re melonjak).</p>
  <h4>Definisi &amp; notasi</h4><p>Property Temperature Sensitivity: kesalahan memasukkan nu udara dingin untuk menghitung Re pada gas buang panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan suhu acuan fluida T saat mengambil nilai rho, mu, dan nu dari tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: viskositas dinamik air turun dari 1,0e-3 Pa.s (20 C) menjadi 0,28e-3 Pa.s (100 C), sehingga Re melonjak lebih dari 3,5x lipat pada kecepatan sama! Latihan: mengapa gaya drag udara pada suhu 100 C lebih kecil dari 20 C pada kecepatan dan C_D sama (kunci: karena rapat massa udara rho menurun).</p>
  <h4>Batas Cakupan</h4><p>Untuk variasi suhu ekstrem permukaan dengan kalor, rujuk rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menutup bab audit menuju sintesis akhir Bab 18. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Checklist Desain, dan Transisi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh konsep lapisan batas dan drag serta arah belajar ke depan.</p>
  <details>
  <summary><h3>A. Peta Utuh Lapisan Batas dan Tahanan Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan konsep kondisi tanpa slip, Blasius, turbulen, separasi, drag/lift, dan efek Re.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat benang merah antara mekanisme mikro (geser dinding) dan gaya makro (beban angin/daya dorong).</p>
  <h4>Poin bahasan</h4><p>No-slip -&gt; Lapisan Batas (delta, Re) -&gt; Pelat Datar (Blasius/Turbulen/Campuran) -&gt; Gradien Tekanan -&gt; Separasi &amp; Wake -&gt; C_D/C_L -&gt; Aplikasi Industri.</p>
  <h4>Definisi &amp; notasi</h4><p>External Flow Synthesis: kerangka mental tunggal untuk membedah hampir semua masalah aliran eksternal kecepatan rendah-menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total Drag = Gesek Kulit (dominan di pelat sejajar &amp; benda ramping) + Drag Tekanan/Bentuk (dominan di benda tumpul).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu halaman ringkasan rumus memuat delta laminar/turbulen, C_f,avg laminar/turbulen/campuran, F_D, F_L, dan Strouhal sebagai pegangan cepat. Latihan: sebutkan 2 faktor geometris utama yang menurunkan drag tekanan pada badan tumpul (kunci: memperkecil lebar wake lewat streamlining dan menunda separasi).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan tanpa menambah rumus atau korelasi baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 hingga Bab 17 Buku 09. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Perhitungan Tahanan Fluida Sebelum Desain</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa biner sebelum angka drag diserahkan ke tim struktur atau energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketepatan satuan, rezim Re, basis luas, sisi basah, dan asumsi kekasaran.</p>
  <h4>Poin bahasan</h4><p>Cek properti fluida pada suhu T; cek satuan SI; cek nilai Re_L/Re_D; cek basis luas A; cek sisi basah 1 vs 2; cek potensi drag crisis dan vortex shedding.</p>
  <h4>Definisi &amp; notasi</h4><p>Calculation Quality Gate: verifikasi 7 langkah untuk menjamin tidak ada kesalahan elementer pada laporan teknik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh butir kritis wajib diberi tanda LULUS dan mencantumkan sumber nilai C_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: checklist berhasil menangkap lupa memasukkan tebal insulasi pipa 50 mm sebelum penyangga baja difabrikasi. Latihan: sebutkan 3 butir checklist paling kritis saat menghitung beban angin cerobong (kunci: cek Re_D/drag crisis, cek diameter luar total, dan cek frekuensi shedding Strouhal).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kode desain struktur bangunan resmi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan peringatan Bab 16E dan Bab 17. Sumber: Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Ringkas Memilih Strategi Pengurangan Drag</h3></summary>
  <p><strong>Catatan:</strong> Memilih intervensi desain paling hemat biaya sesuai jenis benda yang dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan benda dominan gesek vs benda dominan tekanan.</p>
  <h4>Poin bahasan</h4><p>Dominan gesek (pelat/lambung kapal/pipa panjang): haluskan permukaan &amp; jaga laminar; Dominan tekanan (truk/silinder/bola): streamlining &amp; kontrol separasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Targeted Drag Reduction: memfokuskan usaha perbaikan tepat pada komponen drag terbesar agar hasil maksimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rasio C_D,p / C_D total terlebih dahulu sebelum memutuskan menghaluskan permukaan atau merampingkan bentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memoles permukaan boks truk hingga mengilap hampir tidak menurunkan drag dibanding memasang deflektor atap seharga sama. Latihan: tindakan mana yang lebih efektif untuk mengurangi drag lambung kapal tanker panjang (kunci: menjaga permukaan halus bebas teritip untuk menekan drag gesek).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis biaya siklus hidup komersial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 8C dan Bab 10E ke keputusan praktis. Sumber: White (2011), ed. ke-7, Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Eksperimen dan Latihan Hitung Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ide pengamatan sederhana untuk memperkuat intuisi lapisan batas dan drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencoba perbandingan bentuk di udara/air dan verifikasi numerik dengan spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Uji bola halus vs bola bertekstur saat jatuh/bergerak; plotter kurva delta(x) laminar vs turbulen di spreadsheet; uji kertas sejajar vs tegak lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Intuition Building: memadukan grafik analitik dengan pengamatan fisik sehari-hari agar konsep separasi mudah diingat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot delta_lam(x) = 5,0*x/sqrt(Re_x) dan delta_turb(x) = 0,37*x/Re_x^0,2 dari x = 0,05 hingga 3,0 m pada spreadsheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik spreadsheet memperlihatkan jelas bagaimana kurva turbulen melonjak jauh di atas kurva laminar setelah titik transisi x_cr. Latihan: buat tabel perbandingan F_D untuk kecepatan 5, 10, 15, 20, 25 m/s pada satu bola.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti praktikum terowongan angin terkalibrasi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman Bab 3-5 dan Bab 11. Sumber: Munson dkk. (2013), ed. ke-7, Bab 9.</p>
  </details>
  <details>
  <summary><h3>E. Peta Transisi ke Topik Konveksi, Buku 12 (CFD), dan Rumpun Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca menuju buku terkait berikutnya dalam cabang Konversi Energi dan Termofluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan Buku 09 sebagai fondasi bagi perpindahan kalor konveksi dan simulasi CFD.</p>
  <h4>Poin bahasan</h4><p>Konveksi kalor eksternal memakai lapisan batas termal (rumpun Perpindahan Kalor dan Massa); CFD badan kompleks (Buku 12); aerodinamika sayap lanjutan (di luar seri ini).</p>
  <h4>Definisi &amp; notasi</h4><p>Curriculum Bridge: kelanjutan belajar dari analitik lapisan batas menuju simulasi numerik dan pertukaran energi termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuasai penuh konsep Re, delta, separasi, dan C_D di Buku 09 sebelum masuk pemodelan turbulensi CFD pada Buku 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemahaman struktur lapisan batas di Buku 09 langsung membantu menentukan ketebalan inflation layer mesh saat belajar CFD di Buku 12. Latihan: sebutkan 1 alasan mengapa lapisan batas sangat penting bagi perpindahan kalor konveksi (kunci: karena laju perpindahan kalor sangat dipengaruhi tebal dan rezim lapisan batas di dekat dinding).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi rinci Buku 12 maupun rumpun Perpindahan Kalor dan Massa.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 09 secara tuntas dan terarah. Sumber: White (2011), ed. ke-7, Bab 7; Çengel &amp; Cimbala (2018), ed. ke-4, Bab 11.</p>
  </details>
</details>


<h2>Daftar Pustaka</h2>
<ul>
<li>Çengel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (ed. ke-4). McGraw-Hill.</li>
<li>Munson, B. R., Okiishi, T. H., Huebsch, W. W., &amp; Rothmayer, A. P. (2013). <em>Fundamentals of Fluid Mechanics</em> (ed. ke-7). John Wiley &amp; Sons.</li>
<li>White, F. M. (2011). <em>Fluid Mechanics</em> (ed. ke-7). McGraw-Hill. http://ftp.demec.ufpr.br/disciplinas/TM240/Marchi/Bibliografia/White_2011_7ed_Fluid-Mechanics.pdf</li>
</ul>
