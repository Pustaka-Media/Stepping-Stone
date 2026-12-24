<h1>Lapisan Batas dan Tahanan: Pelat Datar, Badan Tumpul, dan Drag</h1>

<h2>Daftar Bab Buku 9</h2>

<p><strong>Batas Cakupan:</strong> Lapisan batas dan tahanan aerodinamis/hidrodinamis eksternal: konsep Prandtl dan Blasius pelat datar laminar; ketebalan fisik, perpindahan, dan momentum; persamaan integral von Karman; transisi laminar-turbulen dan profil dinding turbulen; gradien tekanan dan separasi aliran; koefisien drag dan lift serta badan tumpul vs aerodinamis; aliran melintasi silinder (pusaran von Karman, Strouhal, krisis drag) dan bola (hukum Stokes hingga bola berlekuk); kekasaran permukaan; drag interferensi dan beban angin dasar; pengendalian lapisan batas; pengujian terowongan angin; estimasi drag kendaraan; serta studi kasus terpadu. Tidak membahas aerodinamika sayap transonik mendalam, tidak membahas perpindahan kalor konveksi mendalam, dan tidak membahas CFD kompleks (Buku 12).</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Lapisan Batas</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan lahirnya lapisan viskos tipis dekat dinding padat pada aliran Reynolds tinggi.</p>
  <details>
  <summary><h3>A. Syarat tanpa selip pada dinding</h3></summary>
  <p><strong>Catatan:</strong> Membahas Syarat tanpa selip pada dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi u=v=0 di permukaan benda padat.</p>
  <h4>Poin bahasan</h4><p>Viskositas memaksa lapisan fluida menempel di dinding sehingga membentuk gradien kecepatan tajam. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>u(x,0) = 0; v(x,0) = 0; tau_w = mu (du/dy)|_{y=0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji profil geser Couette: jika celah h=2 mm, U=4 m/s, mu=0,01 Pa·s, tau_w = mu·U/h = 20 Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat kecepatan 4 m/s di oli menghasilkan tegangan geser 20 Pa; untuk gaya 2 m², F=40 N. Hitung jika h diperkecil 1 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gas sangat encer (slip flow Knudsen &gt; 0,01).</p>
  <h4>Keterkaitan</h4><p>Dasar Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluida tidak viskos menempel di dinding.</p>
  </details>
  <details>
  <summary><h3>B. Aliran potensial luar versus lapisan batas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran potensial luar versus lapisan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan domain solusi inviskos luar dan viskos dalam.</p>
  <h4>Poin bahasan</h4><p>Luar delta efek gesek diabaikan sehingga Bernoulli berlaku; di dalam delta viskositas dominan. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Re_L = (U_inf · L) / nu &gt;&gt; 1; delta / L &lt;&lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p(x) dari aliran luar lalu injeksikan sebagai gradien dP/dx ke persamaan lapisan batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada airfoil L=1 m, U=50 m/s di udara (nu=1,5e-5 m²/s), Re_L=3,33e6 dan delta hanya ~2 cm. Cek nilai delta/L.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku saat terjadi separasi masif di belakang benda tumpul.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Bernoulli langsung hingga permukaan dinding y=0.</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Reynolds lokal dan global</h3></summary>
  <p><strong>Catatan:</strong> Membahas Bilangan Reynolds lokal dan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Re_x lokal sepanjang pelat dari Re_L ujung belakang.</p>
  <h4>Poin bahasan</h4><p>Rasio gaya inersia terhadap viskos menentukan ketebalan dan transisi aliran. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Re_x = rho·U_inf·x / mu = U_inf·x / nu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan lokasi transisi x_tr = Re_crit · nu / U_inf.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 2 m/s (nu=1e-6 m²/s): pada x=0,25 m didapat Re_x=5e5. Udara 2 m/s (nu=1,5e-5 m²/s) butuh x=3,75 m. Bandingkan keduanya.</p>
  <h4>Batas Cakupan</h4><p>Fluida non-Newtonian memakai bilangan Reynolds termodifikasi.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas laminar-turbulen Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Re_L tetap saat mencari ketebalan lokal delta(x) di tengah pelat.</p>
  </details>
  <details>
  <summary><h3>D. Skala kecepatan pada udara dan air</h3></summary>
  <p><strong>Catatan:</strong> Membahas Skala kecepatan pada udara dan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku lapisan batas antara udara dan air di sistem mesin.</p>
  <h4>Poin bahasan</h4><p>Viskositas kinematik air sekitar 15 kali lebih kecil daripada udara pada suhu ruang. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>nu_udara(20 °C) ≈ 1,51e-5 m²/s; nu_air(20 °C) ≈ 1,00e-6 m²/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ukuran L dan U sama, Re air 15 kali lebih tinggi dan lapisan batasnya jauh lebih tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat 0,5 m pada U=3 m/s: udara memberi Re=9,9e4 (laminar), air memberi Re=1,5e6 (sudah turbulen). Hitung rasio delta keduanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluida kompresibel Mach &gt; 0,3 (lihat Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks eksperimen terowongan angin Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar viskositas dinamik mu dengan kinematik nu.</p>
  </details>
  <details>
  <summary><h3>E. Gagasan Prandtl 1904 dan evolusi modern</h3></summary>
  <p><strong>Catatan:</strong> Membahas Gagasan Prandtl 1904 dan evolusi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum terobosan Ludwig Prandtl yang menyatukan hidrodinamika teori dan eksperimen.</p>
  <h4>Poin bahasan</h4><p>Prandtl membagi medan aliran menjadi dua daerah asimtotik yang saling dicocokkan. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan asimtotik orde terdepan: suku geser arah x diabaikan dibanding arah y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan konsep matching saat menyambung tekanan luar ke lapisan dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Model sayap pesawat, lambung kapal, dan penukar kalor modern tetap berpijak pada dekomposisi Prandtl 1904. Sebutkan dua asumsi kuncinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sejarah lengkap mekanika fluida abad ke-19.</p>
  <h4>Keterkaitan</h4><p>Menutup orientasi awal menuju definisi ketebalan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model lapisan batas hanya cocok untuk pelat datar horizontal.</p>
  </details>
  <details>
  <summary><h3>F. Konvensi satuan SI dan batas buku</h3></summary>
  <p><strong>Catatan:</strong> Membahas Konvensi satuan SI dan batas buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan simbol, sifat fluida baku, dan ruang lingkup seluruh 18 bab.</p>
  <h4>Poin bahasan</h4><p>Semua rumus memakai SI dasar (m, kg, s, N, Pa) agar konsisten bebas faktor konversi. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_udara=1,225 kg/m³ (15 °C), g=9,81 m/s², C_D = F_D / (0,5·rho·U²·A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa dimensi tiap suku sebelum memasukkan angka numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu Newton setara 1 kg·m/s²; maka 0,5·rho·U²·A menghasilkan (kg/m³)(m²/s²)(m²) = N. Uji dimensi C_f.</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD turbulensi RANS/LES dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan notasi Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur km/jam dan m/s dalam satu rumus daya drag.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ketebalan Lapisan Batas</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan ukuran fisis delta, perpindahan massa delta_star, dan kehilangan momentum theta.</p>
  <details>
  <summary><h3>A. Ketebalan fisik delta 99 persen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ketebalan fisik delta 99 persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur jarak tegak lurus dinding saat kecepatan mencapai 0,99 U_inf.</p>
  <h4>Poin bahasan</h4><p>Batas lapisan batas bersifat asimtotik sehingga kriteria 99% dipakai seragam. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>u(x, delta) = 0,99 · U_inf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca nilai u/U_inf pada profil kecepatan terukur lalu interpolasi posisi y saat mencapai 0,99.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil linier u/U = y/h mencapai 0,99 pada y=0,99 h. Jika delta terukur 12 mm pada pelat x=1 m, hitung delta/x = 1,2%. Jelaskan mengapa batas 100% sulit diukur.</p>
  <h4>Batas Cakupan</h4><p>Sensitif terhadap derau pengukuran anemometer di dekat tepi luar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan skala delta/L dari Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketebalan delta tetap konstan di sepanjang pelat datar.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan perpindahan delta_star</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ketebalan perpindahan delta_star.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran garis arus luar akibat defisit debit massa di dekat dinding.</p>
  <h4>Poin bahasan</h4><p>Defisit fluks massa dibandingkan aliran potensial inviskos disamakan dengan dinding virtual setebal delta_star. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>delta_star = integral_0^inf (1 - u/U_inf) dy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan (1 - u/U_inf) memakai metode numerik trapesium atau analitik dari profil yang diberikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk profil linier u/U = y/delta: delta_star = integral_0^delta (1 - y/delta) dy = 0,5·delta. Jika delta=10 mm, delta_star=5 mm. Hitung ulang untuk profil kuadratik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk fluida tak termampatkan (rho konstan).</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk koreksi luas inti terowongan angin Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan delta_star dengan ketebalan fisik delta.</p>
  </details>
  <details>
  <summary><h3>C. Ketebalan momentum theta</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ketebalan momentum theta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kehilangan fluks momentum yang langsung berkaitan dengan gaya drag gesekan.</p>
  <h4>Poin bahasan</h4><p>Fluks momentum yang hilang akibat perlambatan viskos disetarakan dengan lapisan setebal theta. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>theta = integral_0^inf (u/U_inf)(1 - u/U_inf) dy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan profil u/U_inf ke integrand lalu hitung integral antara 0 hingga delta.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil linier u/U = y/delta memberi theta = delta/6. Jika delta=12 mm, theta=2 mm. Buktikan nilai drag per satuan lebar D' = rho·U²·theta(L).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kehilangan akibat tekanan bentuk di belakang benda tumpul.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan persamaan von Karman pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai theta lebih besar dari delta_star.</p>
  </details>
  <details>
  <summary><h3>D. Faktor bentuk H sebagai indikator separasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Faktor bentuk H sebagai indikator separasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rasio H = delta_star / theta untuk menilai ketahanan profil terhadap gradien tekanan.</p>
  <h4>Poin bahasan</h4><p>Semakin gemuk profil mendekati dinding (karena perlambatan), semakin besar nilai H. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>H = delta_star / theta. Profil Blasius laminar: H ≈ 2,59; turbulen 1/7: H ≈ 1,29.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kenaikan H sepanjang koordinat x; lonjakan H mendekati 3,5 (laminar) atau 2,2 (turbulen) menandakan separasi dekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika profil memiliki delta_star=3,2 mm dan theta=1,1 mm, H=2,91 yang sangat rentan lepas bila dP/dx positif. Hitung H untuk profil linier (hasil = 3,0).</p>
  <h4>Batas Cakupan</h4><p>Nilai ambang separasi tepat bergantung pada sejarah gradien tekanan.</p>
  <h4>Keterkaitan</h4><p>Dirujuk kembali pada analisis separasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai H lebih kecil berarti gesekan lebih kecil (padahal turbulen punya H kecil namun C_f besar).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan profil linier, kuadratik, dan kubik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perbandingan profil linier, kuadratik, dan kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketelitian integral ketebalan untuk tiga profil pendekatan klasik.</p>
  <h4>Poin bahasan</h4><p>Semakin banyak syarat batas terpenuhi (no-slip, tepi luar, kelengkungan), semakin akurat profil. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Profil kubik: u/U = 1,5(y/delta) - 0,5(y/delta)^3 memenuhi u'(delta)=0 dan u''(0)=0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral delta_star/delta dan theta/delta bagi masing-masing fungsi polinomial lalu susun tabel perbandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil kuadratik memberi delta_star/delta=1/3 dan theta/delta=2/15; profil kubik memberi 3/8 dan 39/280. Hitung selisih persen keduanya terhadap Blasius.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok pada gradien tekanan nol.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih profil linier untuk menurunkan tegangan geser dengan akurasi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Lapisan Batas Prandtl</h2></summary>
<p><strong>Catatan:</strong> Menyederhanakan Navier-Stokes 2D tunak menjadi persamaan parabolik lapisan batas.</p>
  <details>
  <summary><h3>A. Analisis orde besaran suku Navier-Stokes</h3></summary>
  <p><strong>Catatan:</strong> Membahas Analisis orde besaran suku Navier-Stokes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus suku difusi arah aliran yang sangat kecil pada Re tinggi.</p>
  <h4>Poin bahasan</h4><p>Skala x ~ L, y ~ delta, u ~ U, dan v ~ U·delta/L dari kontinuitas. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>d²u/dx² ~ U/L² &lt;&lt; d²u/dy² ~ U/delta².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi seluruh suku dengan U²/L lalu buang suku berorde (delta/L)².</p>
  <h4>Contoh &amp; latihan</h4><p>Jika delta/L = 0,01, rasio difusi arah-x terhadap arah-y hanya 0,0001 sehingga aman diabaikan. Periksa rasio tersebut pada Re=100.</p>
  <h4>Batas Cakupan</h4><p>Gagal ketika Re mendekati 1 (aliran Stokes).</p>
  <h4>Keterkaitan</h4><p>Landasan transformasi Blasius Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghapus suku d²u/dy² saat Re tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan kontinuitas dan momentum arah-x</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan kontinuitas dan momentum arah-x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan sistem persamaan diferensial parsial Prandtl untuk aliran 2D tunak.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan konveksi inersia terhadap gaya tekanan luar dan geser viskos. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>du/dx + dv/dy = 0; u(du/dx) + v(du/dy) = -(1/rho)(dP/dx) + nu(d²u/dy²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan dari hulu ke hilir (marching parabolik) karena tidak ada difusi mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aliran pelat datar tunak dengan dP/dx=0, suku kiri hanya bergantung pada percepatan konvektif fluida yang melambat. Identifikasi suku konveksi non-linier.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran tunak, 2D, inkompresibel, dan tanpa gaya badan.</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh teori Bab 4 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan tetap eliptik sehingga butuh syarat batas hilir di x=L.</p>
  </details>
  <details>
  <summary><h3>C. Gradien tekanan dari aliran potensial luar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Gradien tekanan dari aliran potensial luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan distribusi tekanan luar U_e(x) langsung ke dalam momentum lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Karena lapisan tipis, tekanan merambat melintang hampir konstan dari tepi luar ke dinding. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>dP/dx = -rho · U_e · (dU_e/dx).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan kecepatan luar U_e(x) untuk menentukan apakah daerah mengalami percepatan atau perlambatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sisi depan silinder, U_e naik sehingga dP/dx negatif (menguntungkan); melewati puncak 90°, U_e turun sehingga dP/dx positif (merugikan). Hitung dP/dx jika U_e=10 m/s dan dU_e/dx=-5 s^-1.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku di daerah kelengkungan dinding ekstrem.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada kajian separasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tekanan statis berubah tajam antara dinding dan y=delta.</p>
  </details>
  <details>
  <summary><h3>D. Syarat batas dinding dan tepi luar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Syarat batas dinding dan tepi luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kondisi awal dan tepi yang menjamin solusi PDE lapisan batas bersifat unik.</p>
  <h4>Poin bahasan</h4><p>Tiga syarat batas y diperlukan untuk momentum orde-2 dan kontinuitas orde-1. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>y=0: u=0, v=0; y→inf: u→U_e(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan syarat awal profil u(x_0, y) di tepi masuk sebelum memulai integrasi langkah demi langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dinding berpori diberi penghisapan, syarat v(x,0) berubah menjadi v_w negatif (dibahas singkat di Bab 15C). Tuliskan syarat batas pelat kedap bergerak dengan kecepatan U_w.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup syarat batas loncatan suhu.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada ODE Blasius Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan syarat batas ke-3 sehingga konstanta integrasi tak tertentu.</p>
  </details>
  <details>
  <summary><h3>E. Validitas asumsi dP/dy mendekati nol</h3></summary>
  <p><strong>Catatan:</strong> Membahas Validitas asumsi dP/dy mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kapan persamaan momentum arah-y menghasilkan tekanan melintang konstan.</p>
  <h4>Poin bahasan</h4><p>Seluruh suku momentum-y berorde delta/L atau lebih kecil dibanding arah-x. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>dP/dy ≈ rho · U_e² / R_kelengkungan (diabaikan bila delta &lt;&lt; R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketebalan delta lokal dengan jari-jari kelengkungan permukaan R.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa bundar berjari-jari 10 cm dan delta=1 mm, delta/R=0,01 sehingga tekanan melintang hampir rata. Evaluasi kembali jika dinding memiliki sudut tekuk tajam.</p>
  <h4>Batas Cakupan</h4><p>Gagal pada aliran sangat melengkung (efek sentrifugal Taylor-Görtler).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kelengkapan teori Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai asumsi dP/dy=0 di tepat belakang sudut lancip bangunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Solusi Blasius Pelat Datar Laminar</h2></summary>
<p><strong>Catatan:</strong> Menurunkan solusi keserupaan eksak untuk aliran laminar dP/dx=0 di atas pelat datar.</p>
  <details>
  <summary><h3>A. Variabel keserupaan eta dan fungsi arus psi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Variabel keserupaan eta dan fungsi arus psi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan dua koordinat ruang (x, y) menjadi satu variabel tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>Profil u/U_inf di tiap stasiun x runtuh ke satu kurva tunggal bila diskalakan dengan akar x. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>eta = y · akar(U_inf / (nu·x)); psi = akar(nu·U_inf·x) · f(eta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan u = dpsi/dy = U_inf·f'(eta) dan v = -dpsi/dx memenuhi kontinuitas otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika U_inf=5 m/s, nu=1,5e-5 m²/s, x=0,3 m, dan y=2 mm, maka eta = 0,002 · akar(5/4,5e-6) ≈ 2,11. Hitung eta untuk y=4 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak bila dP/dx = 0 dan pelat tak terhingga tipis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan reduksi ODE pada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen kecepatan vertikal v yang sebenarnya kecil tetapi tidak nol.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi ke ODE Blasius</h3></summary>
  <p><strong>Catatan:</strong> Membahas Transformasi ke ODE Blasius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan diferensial biasa orde tiga non-linier Blasius.</p>
  <h4>Poin bahasan</h4><p>Substitusi turunan berantai dari psi menghilangkan ketergantungan eksplisit pada x dan y. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>2 f''' + f · f'' = 0; f(0)=0, f'(0)=0, f'(inf)=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan secara numerik memakai metode shooting (Runge-Kutta orde 4) untuk mencari f''(0).</p>
  <h4>Contoh &amp; latihan</h4><p>Tebakan awal f''(0) disesuaikan sampai f'(eta→inf) mendekati 1,000; nilai eksak yang dikenal luas adalah f''(0) ≈ 0,33206. Sebutkan tiga kondisi batasnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memiliki solusi tertutup fungsi elementer sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan angka f''(0) yang dipakai di Bab 4D dan 4E.</p>
  <h4>Kesalahan umum</h4><p>Mencari f''(0) dengan asumsi persamaan bersifat linier.</p>
  </details>
  <details>
  <summary><h3>C. Profil kecepatan tak berdimensi dan f''(0)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Profil kecepatan tak berdimensi dan f''(0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tabel solusi numerik Blasius untuk menentukan kecepatan lokal di dalam lapisan.</p>
  <h4>Poin bahasan</h4><p>Profil berbentuk S halus dengan kelengkungan nol di dinding karena dP/dx=0. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>u/U_inf = f'(eta); pada eta=4,91 (sering dibulatkan 5,0), f'(eta)=0,99.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y tertentu, hitung eta lalu interpolasi nilai f'(eta) dari tabel standar Blasius.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada eta=2,0, tabel Blasius memberi f'(2,0) ≈ 0,6298 sehingga kecepatan udara di titik itu sekitar 63% U_inf. Tentukan kecepatan lokal bila U_inf=8 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran laminar tunak bebas gangguan.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur akurasi metode integral Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f'(5,0) tepat sama dengan 1,000.</p>
  </details>
  <details>
  <summary><h3>D. Ketebalan lapisan batas Blasius delta(x)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ketebalan lapisan batas Blasius delta(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pertumbuhan parabolik delta sebanding akar x di atas pelat datar.</p>
  <h4>Poin bahasan</h4><p>Karena delta proporsional akar(x), laju pertumbuhan cepat di tepi depan lalu melandai. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>delta = 5,0 · x / akar(Re_x); delta_star = 1,721 · x / akar(Re_x); theta = 0,664 · x / akar(Re_x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Re_x terlebih dahulu, pastikan Re_x &lt; 5e5, lalu terapkan koefisien 5,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Air 1 m/s (nu=1e-6 m²/s) di x=0,4 m memberi Re_x=4e5 dan delta = 5·0,4/632,5 = 3,16 mm. Hitung delta_star dan theta di lokasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berubah drastis setelah transisi turbulen (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada studi kasus Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketebalan laminar tumbuh linier terhadap x.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien gesek lokal dan rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Membahas Koefisien gesek lokal dan rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan gaya seret kulit total kedua sisi atau satu sisi pelat datar laminar.</p>
  <h4>Poin bahasan</h4><p>Gesekan tertinggi terjadi tepat di tepi depan tempat delta sangat tipis. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>C_f,x = 0,664 / akar(Re_x); C_f,L = 1,328 / akar(Re_L).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya satu sisi F_D = 0,5 · rho · U_inf² · (b · L) · C_f,L; kalikan 2 jika kedua sisi pelat basah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat 0,5 m × 1 m satu sisi di udara 8 m/s (Re_L=2,67e5): C_f,L=0,00257, F_D ≈ 0,050 N. Hitung jika kedua sisi terpapar aliran.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung drag tekanan tepi pelat yang tebal.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan hasil turbulen Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa C_f,L rata-rata bernilai tepat dua kali C_f,x di ujung belakang x=L.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Blasius dekat tepi depan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keterbatasan Blasius dekat tepi depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan singularitas tak berhingga tau_w secara matematis pada x=0.</p>
  <h4>Poin bahasan</h4><p>Saat x menuju nol, persamaan memprediksi tau_w → inf karena asumsi delta/x jauh lebih kecil dari 1 dilanggar. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah tak valid kira-kira untuk Re_x &lt; 100 hingga 1000 di sekitar leading edge.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai integrasi gaya praktis dengan memotong singularitas atau mengingat integral F_D tetap berhingga meski tau_w(0) tak terhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun 1/akar(x) menuju tak hingga di x=0, integralnya dari 0 ke L bernilai 2 akar(L) yang tetap berhingga. Jelaskan makna fisisnya di tepi pelat tumpul nyata.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian Navier-Stokes penuh lokal diperlukan dekat x=0.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi kritis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang nilai x=0 langsung ke rumus tau_w di program perhitungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Persamaan Integral Momentum von Karman</h2></summary>
<p><strong>Catatan:</strong> Memperkirakan gesekan dan ketebalan tanpa menyelesaikan persamaan diferensial parsial penuh.</p>
  <details>
  <summary><h3>A. Penurunan volume atur diferensial dx</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penurunan volume atur diferensial dx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kekekalan massa dan momentum pada irisan tipis sepanjang pelat.</p>
  <h4>Poin bahasan</h4><p>Persamaan menghubungkan tegangan geser dinding langsung dengan laju perubahan ketebalan momentum. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>tau_w / (rho·U_e²) = d(theta)/dx + (2 + H)(theta/U_e)(dU_e/dx).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dP/dx=0 (dU_e/dx=0), sederhanakan menjadi C_f,x / 2 = d(theta)/dx.</p>
  <h4>Contoh &amp; latihan</h4><p>Integrasikan C_f,x/2 dari 0 sampai L untuk membuktikan C_f,L = 2·theta(L)/L. Cek kesesuaian dengan hasil Blasius 2·0,664 = 1,328.</p>
  <h4>Batas Cakupan</h4><p>Persamaan integral eksak meski profil yang dimasukkan hanya pendekatan.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk aliran turbulen Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku faktor bentuk H saat dP/dx tidak nol.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan profil polinomial pendekatan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemilihan profil polinomial pendekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan koefisien profil kuadratik dan kubik agar sesuai kondisi batas fisik.</p>
  <h4>Poin bahasan</h4><p>Syarat dasar: u(0)=0, u(delta)=U, du/dy(delta)=0, dan d²u/dy²(0)=0 (untuk kubik). (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadratik: u/U = 2(y/delta) - (y/delta)^2; Kubik: 1,5(y/delta) - 0,5(y/delta)^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung theta/delta dan tau_w = mu (du/dy)|_0 untuk dimasukkan ke persamaan von Karman.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk profil kubik, gradien dinding (du/dy)|_0 = 1,5·U/delta; sedangkan kuadratik memberi 2,0·U/delta. Tentukan koefisien profil sinus u/U = sin(pi·y/(2·delta)).</p>
  <h4>Batas Cakupan</h4><p>Akurasi sangat bergantung pada kedekatan bentuk profil.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan turunan klasik Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan profil yang gagal memenuhi syarat u'(delta)=0.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi delta/x dan C_f terhadap Blasius</h3></summary>
  <p><strong>Catatan:</strong> Membahas Evaluasi delta/x dan C_f terhadap Blasius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan galat hasil pendekatan integral terhadap solusi eksak Blasius.</p>
  <h4>Poin bahasan</h4><p>Profil kubik sederhana sudah mampu menghasilkan ketelitian gesekan di bawah 3%. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Profil kubik: delta/x = 4,64 / akar(Re_x); C_f,x = 0,646 / akar(Re_x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persen galat = |pendekatan - eksak| / eksak × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>C_f,x kubik 0,646 vs Blasius 0,664 hanya meleset 2,7%! Bandingkan dengan profil sinus (C_f,x = 0,655, galat 1,4%).</p>
  <h4>Batas Cakupan</h4><p>Hanya diuji untuk pelat datar tanpa gradien tekanan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan keyakinan penggunaan integral untuk turbulen.</p>
  <h4>Kesalahan umum</h4><p>Mengira galat profil linier sama kecil dengan profil kubik.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan untuk aliran bergradien tekanan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keunggulan untuk aliran bergradien tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara metode Thwaites atau Pohlhausen memperluas integral ke benda melengkung.</p>
  <h4>Poin bahasan</h4><p>Metode integral cepat dijalankan di lembar hitung sebelum simulasi CFD mahal. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Pohlhausen Lambda = (delta²/nu)(dU_e/dx).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah parameter Lambda turun di bawah -12 (indikasi separasi laminar pada profil kuartik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sisi depan silinder, Lambda positif sehingga profil lebih penuh dan gesekan meningkat; di belakang puncak, Lambda menjadi negatif. Jelaskan arti fisik Lambda=0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu menembus titik separasi aliran balik.</p>
  <h4>Keterkaitan</h4><p>Tersambung dengan analisis separasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan profil pelat datar di daerah perlambatan tekanan berat.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran drag lewat survei wake</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengukuran drag lewat survei wake.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai persamaan momentum integral untuk menghitung drag benda dari profil kecepatan hilir.</p>
  <h4>Poin bahasan</h4><p>Pengukuran kecepatan di belakang benda menggantikan kebutuhan neraca gaya mekanik mahal. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_D' = rho · integral u(U_inf - u) dy di hilir saat tekanan kembali ke P_inf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur profil kecepatan u(y) memakai Pitot di lokasi cukup jauh ke hilir agar P ≈ P_inf.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika survei wake memberi lebar defisit efektif setara theta_wake = 8 mm di udara 20 m/s, F_D' = 1,225·400·0,008 ≈ 3,92 N/m. Hitung jika kecepatan naik 30 m/s.</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat jika tekanan statis wake belum pulih.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan metode uji Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan probe wake terlalu dekat dengan ekor benda tumpul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Transisi Laminar ke Turbulen</h2></summary>
<p><strong>Catatan:</strong> Mengurai kapan dan mengapa lapisan batas berubah sifat dari mulus berlapis menjadi acak berpusar.</p>
  <details>
  <summary><h3>A. Kriteria bilangan Reynolds kritis</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kriteria bilangan Reynolds kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ambang Re_x,crit untuk memperkirakan panjang zona laminar pelat.</p>
  <h4>Poin bahasan</h4><p>Pada pelat datar halus beraliran tenang, transisi teknik standar ditetapkan di 5×10^5. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>x_tr = (5×10^5 · nu) / U_inf (rentang nyata lab 10^5 hingga 3×10^6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bandingkan Re_L total dengan Re_crit sebelum memutuskan memakai rumus laminar atau campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara 15 m/s (nu=1,5e-5 m²/s): x_tr = 5e5·1,5e-5/15 = 0,5 m. Jika pelat sepanjang 2 m, 25% awal laminar dan 75% akhir turbulen. Hitung x_tr untuk air 5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Bukan konstanta universal; sangat dipengaruhi gangguan luar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 6E dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai Re_crit aliran dalam pipa (2300) untuk pelat datar eksternal.</p>
  </details>
  <details>
  <summary><h3>B. Gelombang Tollmien-Schlichting dan spot turbulen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Gelombang Tollmien-Schlichting dan spot turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tahapan awal ketidakstabilan linier sebelum turbulensi penuh.</p>
  <h4>Poin bahasan</h4><p>Gangguan mikro membesar menjadi gelombang TS 2D, berubah 3D, membentuk spot Emmons, lalu menyatu. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Proses transisi terjadi dalam zona berpanjang terbatas, bukan pada satu garis tajam tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva stabilitas netral untuk melihat rentang frekuensi gangguan paling sensitif.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran laminar sangat sensitif pada gelombang berfrekuensi tertentu saat Re melampaui ambang ketidakstabilan primer; penambahan turbulensi luar melompati tahap awal ini. Sebutkan tiga fase transisi.</p>
  <h4>Batas Cakupan</h4><p>Teori stabilitas Orr-Sommerfeld penuh berada pada studi pascasarjana.</p>
  <h4>Keterkaitan</h4><p>Memberi dasar fisik pengaruh kekasaran pada Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menggambarkan transisi sebagai lompatan instan tanpa zona transisi.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kekasaran permukaan terhadap transisi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh kekasaran permukaan terhadap transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana tonjolan kecil memicu transisi dini dan menaikkan gesekan.</p>
  <h4>Poin bahasan</h4><p>Tonjolan setinggi k_s menyuntikkan pusaran wake kecil ke dalam lapisan laminar. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Kasar kritis kira-kira saat Re_k = (U_k · k_s) / nu melampaui beberapa ratus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Haluskan terutama 20% bagian depan permukaan pelat atau airfoil tempat lapisan batas masih sangat tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Debu serangga pada tepi depan sayap pesawat kecil dapat memicu transisi dini yang menaikkan drag gesekan secara nyata. Hitung ketebalan laminar di x=5 cm saat Re_x=10^4.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kekasaran terarah seperti riblets.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis kekasaran Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap goresan kecil di leading edge tak berpengaruh selama bagian belakang mulus.</p>
  </details>
  <details>
  <summary><h3>D. Intensitas turbulensi aliran bebas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Intensitas turbulensi aliran bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran fluktuasi kecepatan datang dalam menggeser titik transisi ke hulu.</p>
  <h4>Poin bahasan</h4><p>Aliran udara bebas pabrik atau belakang rotor memiliki fluktuasi jauh lebih besar dari terowongan angin khusus. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Tu = akar(u'_rms²) / U_inf × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Tu tinggi (&gt; 1%), asumsikan zona laminar sangat pendek dan lakukan uji konservatif turbulen penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Terowongan angin rendah-turbulensi (Tu &lt; 0,05%) bisa menjaga aliran laminar sampai Re ≈ 3×10^6, sedangkan kipas pendingin mesin (Tu ≈ 3%) langsung memicu turbulen. Jelaskan dampaknya pada uji lab.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat pengatur layar honeycomb terowongan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan kalibrasi eksperimen Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kondisi lingkungan luar ruangan dengan terowongan angin riset.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien gesek gabungan laminar-turbulen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Koefisien gesek gabungan laminar-turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung C_f rata-rata pelat penuh yang mengalami transisi di tengah panjang.</p>
  <h4>Poin bahasan</h4><p>Sumbangan gaya dari zona laminar dikurangkan dari model turbulen penuh dari x=0. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_f,L = 0,074 / Re_L^(1/5) - 1742 / Re_L (untuk Re_crit = 5e5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasi 5e5 &lt; Re_L &lt; 1e7 sebelum menerapkan konstanta pengurang 1742 (atau A = 1742).</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat 2 m di udara 10 m/s (Re_L = 1,33e6): C_f,L = 0,074/16,8 - 1742/1,33e6 = 0,00440 - 0,00131 = 0,00309. Bandingkan bila dianggap turbulen penuh (0,00440).</p>
  <h4>Batas Cakupan</h4><p>Galat bertambah bila transisi sebenarnya bergeser jauh dari 5e5.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada studi kasus Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan C_f laminar dan turbulen penuh seakan keduanya berjalan sepanjang seluruh pelat L.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Lapisan Batas Turbulen</h2></summary>
<p><strong>Catatan:</strong> Mengurai struktur tegangan Reynolds, hukum logaritmik dinding, dan korelasi gesek turbulen.</p>
  <details>
  <summary><h3>A. Tegangan geser viskos dan tegangan Reynolds</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tegangan geser viskos dan tegangan Reynolds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kontribusi difusi molekul dari pengangkutan momentum akibat pusaran acak.</p>
  <h4>Poin bahasan</h4><p>Dalam aliran turbulen, pertukaran massa pusaran menghasilkan tegangan geser tampak sangat besar. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>tau_total = mu (du_bar/dy) - rho · rata_rata(u'v').</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dekomposisi Reynolds u = u_bar + u' untuk merata-ratakan persamaan momentum.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski viskositas udara kecil, korelasi negatif antara u' dan v' membuat tegangan Reynolds ratusan kali lebih besar dari tegangan viskos di luar sublapisan dinding. Jelaskan tanda minus pada rumusnya.</p>
  <h4>Batas Cakupan</h4><p>Penutupan model eddy viscosity Boussinesq dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Landasan struktur berlapis Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan Reynolds adalah sifat fisik baru fluida seperti viskositas.</p>
  </details>
  <details>
  <summary><h3>B. Sublapisan viskos, buffer, dan daerah logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Sublapisan viskos, buffer, dan daerah logaritmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga wilayah kecepatan di dekat dinding memakai satuan dinding tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>Pengukuran eksperimental menunjukkan profil rata-rata mengikuti hukum universal di dekat dinding. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>y+ &lt; 5: u+ = y+; 30 &lt; y+ &lt; 500: u+ = (1/0,41)·ln(y+) + 5,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tegangan dinding untuk menentukan skala u_tau, lalu petakan lokasi y yang sesuai tiap lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sublapisan viskos sangat tipis sehingga kekasaran kecil di bawah y+ = 5 tidak dirasakan aliran utama (hidraulik halus). Hitung rasio y+/u+ di y+=30.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku tepat setelah titik separasi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan definisi kekasaran k_s+ Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus logaritmik pada y+ = 1.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan gesek u_tau dan variabel dinding y+</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kecepatan gesek u_tau dan variabel dinding y+.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skala panjang viskos nu/u_tau untuk analisis ketebalan sublapisan.</p>
  <h4>Poin bahasan</h4><p>u_tau memiliki dimensi kecepatan dan mencerminkan kuatnya gesekan dinding lokal. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>u_tau = akar(tau_w / rho); y+ = (y · u_tau) / nu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur atau estimasi tau_w dari C_f, lalu hitung ketebalan fisik sublapisan viskos y = 5·nu/u_tau.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tau_w = 0,25 Pa di udara (rho=1,225 kg/m³, nu=1,5e-5 m²/s), u_tau=0,452 m/s sehingga y+=5 setara y=0,166 mm. Hitung tinggi y+=30.</p>
  <h4>Batas Cakupan</h4><p>Dipakai luas sebagai pedoman tinggi sel grid pertama CFD (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7B dan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan bebas U_inf sebagai pengganti u_tau di rumus y+.</p>
  </details>
  <details>
  <summary><h3>D. Profil hukum pangkat 1/7</h3></summary>
  <p><strong>Catatan:</strong> Membahas Profil hukum pangkat 1/7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai pendekatan aljabar sederhana untuk profil kecepatan turbulen pelat datar.</p>
  <h4>Poin bahasan</h4><p>Profil turbulen jauh lebih penuh dekat dinding dibanding parabola laminar. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>u / U_inf ≈ (y / delta)^(1/7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan profil ini ke integral ketebalan untuk memperoleh delta_star/delta = 1/8 dan theta/delta = 7/72.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak hanya y = 0,1·delta dari dinding, kecepatan turbulen sudah mencapai 0,72 U_inf, jauh lebih cepat daripada laminar Blasius (~0,17 pada eta=0,5). Hitung u/U pada y = 0,5·delta.</p>
  <h4>Batas Cakupan</h4><p>Tidak valid tepat di dinding karena turunan gradiennya tak hingga.</p>
  <h4>Keterkaitan</h4><p>Dasar penurunan korelasi Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Memakai turunan profil pangkat 1/7 di y=0 untuk menghitung tegangan geser dinding.</p>
  </details>
  <details>
  <summary><h3>E. Korelasi Prandtl-Schlichting turbulen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Korelasi Prandtl-Schlichting turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pertumbuhan ketebalan dan koefisien gesek pelat datar turbulen penuh.</p>
  <h4>Poin bahasan</h4><p>Gesekan turbulen meluruh jauh lebih lambat terhadap Re dibanding laminar. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>delta/x ≈ 0,16 / Re_x^(1/7); C_f,x ≈ 0,027 / Re_x^(1/7) (atau 0,059/Re_x^(1/5)); C_f,L ≈ 0,074 / Re_L^(1/5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rentang 5e5 &lt; Re_L &lt; 1e7 untuk rumus pangkat 1/5 atau gunakan rumus logaritmik Schlichting untuk Re lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Re_L = 5e6, C_f,L turbulen ≈ 0,00338 dibanding laminar hipotetis 0,00059 (hampir 6× lebih besar!). Hitung delta pada x=1 m untuk Re_x=5e6.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk permukaan pelat datar hidraulik halus.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan rumus campuran Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 0,074/Re^(1/5) untuk Re = 10^9 yang membutuhkan korelasi logaritmik.</p>
  </details>
  <details>
  <summary><h3>F. Laju pertumbuhan turbulen vs laminar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Laju pertumbuhan turbulen vs laminar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan eksponen pertumbuhan ketebalan dan konsekuensi ruang pada desain saluran.</p>
  <h4>Poin bahasan</h4><p>Lapisan batas turbulen menebal kira-kira sebanding x^0,8 dibanding x^0,5 laminar. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Turbulen: delta ∝ x^(4/5); Laminar: delta ∝ x^(1/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencanakan kelonggaran dinding pada nosel atau saluran udara panjang agar kedua lapisan batas tidak cepat menyatu.</p>
  <h4>Contoh &amp; latihan</h4><p>Di akhir pelat 3 m udara 10 m/s (Re=2e6), delta turbulen mencapai ~6,0 cm sementara proyeksi laminar hanya 1,1 cm. Hitung rasio keduanya.</p>
  <h4>Batas Cakupan</h4><p>Berubah bila ada gradien tekanan kuat.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 7 sebelum bahasan separasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ketebalan lapisan batas tetap tipis beberapa milimeter pada struktur kapal sepanjang 100 meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Gradien Tekanan dan Separasi Aliran</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan sebab fisis lepasnya aliran dari dinding serta pembentukan daerah wake.</p>
  <details>
  <summary><h3>A. Gradien tekanan menguntungkan vs merugikan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Gradien tekanan menguntungkan vs merugikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dampak dP/dx negatif dan positif terhadap percepatan lapisan dekat dinding.</p>
  <h4>Poin bahasan</h4><p>Pada perlambatan aliran luar (dP/dx &gt; 0), tekanan tinggi di hilir mendorong mundur fluida lambat dekat dinding. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Dari momentum di dinding y=0: mu (d²u/dy²)|_0 = dP/dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda kelengkungan profil u(y) di dinding berdasarkan tanda dP/dx.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat air mengalir melewati penyempitan pipa (dP/dx &lt; 0), profil semakin cembung stabil; saat melewati pelebaran diffuser (dP/dx &gt; 0), profil menjadi cekung dan rawan terlepas. Jelaskan artinya pada kurva.</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif memerlukan metode integral/numerik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke titik infleksi Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan tekanan selalu baik untuk efisiensi pompa tanpa memperhitungkan batas sudut diffuser.</p>
  </details>
  <details>
  <summary><h3>B. Titik infleksi dan kriteria separasi tau_w=0</h3></summary>
  <p><strong>Catatan:</strong> Membahas Titik infleksi dan kriteria separasi tau_w=0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi tepat ketika aliran mulai berbalik arah dari permukaan benda.</p>
  <h4>Poin bahasan</h4><p>Separasi terjadi ketika gradien kecepatan tepat di dinding turun menjadi nol. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>(du/dy)|_{y=0} = 0  ⇔  tau_w = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Deteksi perubahan tanda d²u/dy² (titik infleksi) di tengah profil sebagai peringatan awal separasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam diffuser berbentuk kerucut, sudut setengah bukaan di atas 7° hingga 8° umumnya sudah memicu separasi sebelum ujung keluar. Identifikasi lokasi titik separasi pada grafik profil kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Pada aliran 3D tak tunak, kriteria tau_w=0 tidak lagi tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu drag tekanan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran berhenti bergerak total di belakang titik separasi.</p>
  </details>
  <details>
  <summary><h3>C. Aliran balik dan daerah wake bertekanan rendah</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran balik dan daerah wake bertekanan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan struktur pusaran berputar di hilir benda setelah aliran lepas.</p>
  <h4>Poin bahasan</h4><p>Ketidakmampuan tekanan pulih di permukaan belakang menyebabkan perbedaan tekanan depan-belakang besar. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi (P_depan - P_belakang) sepanjang proyeksi frontal membentuk drag tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan visualisasi benang wol atau garis asap untuk memetakan panjang daerah resirkulasi wake.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder bundar dengan separasi dini di ~82°, tekanan permukaan belakang jauh di bawah tekanan stagnasi depan sehingga drag sangat tinggi. Sebutkan efek wake pada benda kedua di belakangnya.</p>
  <h4>Batas Cakupan</h4><p>Rincian spektrum turbulen wake tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan silinder Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyangka tekanan di titik belakang bola selalu kembali pulih sama dengan titik stagnasi depan (paradoks D'Alembert).</p>
  </details>
  <details>
  <summary><h3>D. Kenaikan faktor bentuk H menjelang separasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kenaikan faktor bentuk H menjelang separasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai nilai H sebagai parameter peringatan pada simulasi dan eksperimen lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Ketika delta_star tumbuh jauh lebih cepat dari theta, faktor bentuk H melonjak tajam. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kasar separasi: H ≈ 3,5 (laminar) dan H ≈ 1,8 hingga 2,4 (turbulen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung H di beberapa titik x sepanjang diffuser atau airfoil guna memprediksi risiko stall.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada stasiun uji H berubah dari 1,4 ke 1,9 lalu 2,3 sepanjang 20 cm, separasi turbulen sudah di ambang pintu. Jelaskan mengapa H meningkat.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat pada aliran 2D terpasang sebelum titik lepas.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kenaikan H saat merancang lengkungan ekor bodi.</p>
  </details>
  <details>
  <summary><h3>E. Ketahanan separasi laminar versus turbulen</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ketahanan separasi laminar versus turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan paradoks mengapa aliran turbulen justru menempel lebih lama di benda melengkung.</p>
  <h4>Poin bahasan</h4><p>Momentum tinggi dekat dinding akibat pencampuran pusaran membantu aliran turbulen melawan dP/dx positif. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Separasi silinder: laminar ~82°; turbulen ~120°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta ini untuk menjelaskan trip wire, bola golf, dan vortex generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski gesekan kulit turbulen lebih besar, pergeseran titik separasi dari 82° ke 120° memangkas daerah wake silinder sehingga drag total justru anjlok. Bandingkan keduanya pada pelat datar vs silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguntungkan bagi benda datar tanpa separasi.</p>
  <h4>Keterkaitan</h4><p>Kunci memahami krisis drag Bab 11C dan Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran laminar selalu menghasilkan drag total lebih rendah pada semua bentuk benda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Konsep Dasar Drag dan Lift</h2></summary>
<p><strong>Catatan:</strong> Mengurai komponen gaya fluida total pada benda terendam ke dalam koefisien tak berdimensi.</p>
  <details>
  <summary><h3>A. Integrasi tekanan dan tegangan geser permukaan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Integrasi tekanan dan tegangan geser permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya resultan fluida dari distribusi P dan tau_w lokal.</p>
  <h4>Poin bahasan</h4><p>Gaya total merupakan penjumlahan vektor komponen normal (tekanan) dan tangensial (gesek). (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_D = integral (P cos theta + tau_w sin theta) dA; F_L = integral (-P sin theta + tau_w cos theta) dA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan sumbu sejajar arah datang aliran sebagai drag dan sumbu tegak lurus sebagai lift.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat datar sejajar aliran (theta=90°), seluruh drag murni dari gesekan kulit; pada pelat tegak lurus (theta=0°), seluruh drag murni dari tekanan. Tunjukkan dengan substitusi sinus/kosinus.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup gaya apung hidrostatik murni.</p>
  <h4>Keterkaitan</h4><p>Memetakan dekomposisi gaya untuk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya lift selalu berasal dari perbedaan kecepatan tanpa peran integrasi tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Skin friction drag vs form drag</h3></summary>
  <p><strong>Catatan:</strong> Membahas Skin friction drag vs form drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme kehilangan energi akibat gesekan viskos dan perbedaan tekanan wake.</p>
  <h4>Poin bahasan</h4><p>Total drag adalah jumlah gesekan kulit ditambah drag tekanan bentuk. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D,total = C_D,friction + C_D,pressure.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur profil tekanan sekeliling bodi lalu kurangkan dari drag total timbangan untuk memperoleh porsi gesek.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat datar sejajar aliran, form drag ~0%; pada silinder subkritis, form drag menyumbang &gt; 95% total drag! Sebutkan cara menekan masing-masing komponen.</p>
  <h4>Batas Cakupan</h4><p>Drag induksi sayap terbatas 3D hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perbandingan bentuk Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menurunkan drag pelat tegak lurus dengan memoles permukaannya hingga mengkilap.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien C_D, C_L, dan tekanan dinamik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Koefisien C_D, C_L, dan tekanan dinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menstandarkan hasil uji skala menjadi bilangan tak berdimensi bebas ukuran.</p>
  <h4>Poin bahasan</h4><p>Skalabilitas gaya drag menggunakan tekanan dinamik fluida 0,5·rho·U². (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D = F_D / (0,5·rho·U²·A); C_L = F_L / (0,5·rho·U²·A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kesamaan bilangan Reynolds sebelum memindahkan C_D dari model ke prototipe asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Benda ber-C_D=0,8 dengan A=0,5 m² di udara 20 m/s mengalami F_D = 0,5·1,225·400·0,8·0,5 = 98 N. Hitung jika fluida diganti air pada 2 m/s.</p>
  <h4>Batas Cakupan</h4><p>Koefisien tidak konstan di seluruh rentang Re maupun Mach.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis perhitungan Bab 10 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor 0,5 pada rumus tekanan dinamik.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan luas acuan frontal versus planform</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemilihan luas acuan frontal versus planform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan fatal saat membaca tabel C_D berbagai literatur.</p>
  <h4>Poin bahasan</h4><p>Benda tumpul memakai luas frontal proyeksi A_front; pelat sejajar/sayap memakai luas planform A_plan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D,A · A = tetap sama meski basis luas berbeda; konversi C_D2 = C_D1 · (A1/A2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan jenis luas acuan (frontal, planform, atau basah) di samping setiap angka C_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat datar 1 m × 2 m tegak lurus aliran, A=2 m²; saat miring 30°, selalu periksa apakah tabel memakai luas pelat utuh atau proyeksi tegak lurus. Konversikan nilai C_D jika A berubah 2×.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan basis luas menyebabkan galat gaya drag sebesar beberapa kali lipat.</p>
  <h4>Keterkaitan</h4><p>Sangat penting saat membaca hasil uji Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan luas permukaan total bola (4 pi r²) alih-alih luas frontal (pi r²).</p>
  </details>
  <details>
  <summary><h3>E. Daya propulsi untuk mengatasi drag</h3></summary>
  <p><strong>Catatan:</strong> Membahas Daya propulsi untuk mengatasi drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi per detik yang dibutuhkan penggerak agar bergerak pada kecepatan tetap.</p>
  <h4>Poin bahasan</h4><p>Daya aerodinamis tumbuh sangat tajam sebanding pangkat tiga kecepatan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_D = F_D · U = 0,5 · rho · C_D · A · U³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi P_D dengan efisiensi mekanik dan motor (eta_tot) untuk menentukan daya listrik/mesin input.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan kecepatan robot atau mobil dua kali lipat membutuhkan gaya drag 4× dan daya aerodinamis 8× lebih besar! Hitung P_D bila C_D=0,5, A=1,5 m², dan U=15 m/s.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup hambatan gelinding ban atau akselerasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti kajian kendaraan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan gaya drag (N) dengan daya (W) tanpa mengalikannya dengan kecepatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Badan Tumpul vs Badan Aerodinamis</h2></summary>
<p><strong>Catatan:</strong> Membandingkan strategi perancangan geometri untuk menekan tahanan fluida.</p>
  <details>
  <summary><h3>A. Spektrum koefisien drag geometri standar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Spektrum koefisien drag geometri standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan nilai C_D tipikal dari pelat datar tegak lurus hingga bentuk tetesan air.</p>
  <h4>Poin bahasan</h4><p>Bentuk ekstrem tumpul menciptakan wake terlebar; fairing mulus meminimalkan pemisahan aliran. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai kasar Re~10^5: pelat tegak lurus ≈1,98 (2D); silinder ≈1,2; bola ≈0,5; airfoil ≈0,04 (frontal setara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel referensi hanya setelah memastikan rasio panjang/diameter dan orientasi cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyandingkan silinder berdiameter 10 cm (C_D=1,2) dengan fairing ramping bertebal sama (C_D=0,12) menunjukkan penurunan gaya 10× lipat! Urutkan 4 bentuk umum.</p>
  <h4>Batas Cakupan</h4><p>Bervariasi kuat untuk benda bertepi tajam dan rasio aspek pendek.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan bentuk pada Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Memakai C_D bola (0,5) untuk pelat bundar pipih tegak lurus (1,17).</p>
  </details>
  <details>
  <summary><h3>B. Dominasi form drag pada bluff bodies</h3></summary>
  <p><strong>Catatan:</strong> Membahas Dominasi form drag pada bluff bodies.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa pengurangan luas wake jauh lebih efektif daripada pemolesan dinding.</p>
  <h4>Poin bahasan</h4><p>Pada badan tumpul, perubahan sudut tepi belakang mendominasi tekanan dasar wake. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Porsi tekanan pada silinder subkritis ≈ 95% hingga 98%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan pembulatan tepi masuk (leading edge) dan peruncingan ekor (boattail) daripada penghalusan mikro.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder memiliki panjang proyeksi frontal sama dengan pelat pipih namun tepi melengkungnya membuat C_D turun dari 2,0 ke 1,2. Hitung penghematan gaya pada U=10 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pada Re &lt; 1 (Stokes) gesekan dan tekanan berbagi kontribusi hampir setara.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke strategi streamlining Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan biaya pemolesan cermin pada tiang persegi bertepi tajam.</p>
  </details>
  <details>
  <summary><h3>C. Efek perampingan ekor (streamlining)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Efek perampingan ekor (streamlining).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kontur transisi lambat agar dP/dx positif di bagian belakang tetap terkendali.</p>
  <h4>Poin bahasan</h4><p>Peruncingan bertahap memungkinkan aliran tetap menempel hampir hingga ujung belakang. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kehalusan (fineness ratio) L / t umumnya optimal di kisaran 3 hingga 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga sudut ekor penuh tidak terlalu curam agar wake menyempit drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutup batang penyangga sepeda berbentuk tetesan air sepanjang 4× tebalnya memangkas drag lebih dari 70% dibanding tabung bulat biasa. Jelaskan mengapa ujung depan bulat tetapi ekor lancip.</p>
  <h4>Batas Cakupan</h4><p>Ekor yang terlalu panjang justru menaikkan gesekan kulit total.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan optimum Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Meruncingkan ujung depan tajam namun membiarkan belakang terpotong rata.</p>
  </details>
  <details>
  <summary><h3>D. Rasio panjang-tebal L/t optimum</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rasio panjang-tebal L/t optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik keseimbangan minimum antara penurunan form drag dan kenaikan friction drag.</p>
  <h4>Poin bahasan</h4><p>Menambah panjang fairing menurunkan form drag namun terus menambah luas permukaan basah. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D,min terjadi saat d(C_D,f + C_D,p) / d(L/t) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva C_D total pada rasio L/t = 1, 2, 4, 6, dan 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada benda tipis L/t &gt; 6, kenaikan gesekan kulit mengalahkan penurunan form drag yang sudah sangat kecil. Tentukan pilihan rasio untuk penutup tiang sensor kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Angka tepat bergantung pada Re dan kehalusan permukaan.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam studi kasus Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap makin panjang fairing akan selalu menurunkan drag tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Studi banding pelat, silinder, dan fairing</h3></summary>
  <p><strong>Catatan:</strong> Membahas Studi banding pelat, silinder, dan fairing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan drag nyata pada satu nilai luas frontal identik.</p>
  <h4>Poin bahasan</h4><p>Membandingkan tiga pilihan bentuk komponen mesin yang sama-sama memikul lebar penampang 0,1 m. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan q = 0,5·rho·U² sama bagi ketiga profil agar perbandingan jernih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F_D untuk A=0,1 m² di udara 20 m/s: pelat (C_D=1,98) = 48,5 N; silinder (1,2) = 29,4 N; fairing (0,15) = 3,7 N.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan antara pelat datar dan fairing mencapai lebih dari 13 kali lipat meski tebalnya persis sama! Hitung daya yang dihemat pada kecepatan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Asumsi aliran seragam tegak lurus tanpa angin silang.</p>
  <h4>Keterkaitan</h4><p>Ringkasan praktis Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan bentuk memakai luas basah alih-alih luas frontal yang ditentukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Aliran Melintasi Silinder Lingkaran</h2></summary>
<p><strong>Catatan:</strong> Mempelajari evolusi pola aliran, pelepasan pusaran, dan krisis drag sepanjang rentang Re silinder.</p>
  <details>
  <summary><h3>A. Aliran merayap Stokes dan pusaran Foppl</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran merayap Stokes dan pusaran Foppl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan pola aliran simetris sangat lambat hingga pembentukan dua pusaran stasioner.</p>
  <h4>Poin bahasan</h4><p>Pada Re sangat kecil aliran menempel penuh; sekitar Re=4 hingga 40 muncul pasangan pusaran diam di belakang. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Re_D = (U·D) / nu. Tidak ada pelepasan pusaran periodik di bawah Re ≈ 40.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan korelasi empiris khusus silinder karena tidak ada solusi Stokes analitik 2D murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Kawat sensor halus D=0,1 mm di udara lambat 0,3 m/s memiliki Re=2 sehingga alirannya mulus tanpa getaran. Hitung Re bila kecepatan naik ke 10 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan untuk serat, kawat tipis, atau fluida sangat kental.</p>
  <h4>Keterkaitan</h4><p>Mengawali peta rezim silinder menuju Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pusaran von Karman terbentuk sejak Re=1.</p>
  </details>
  <details>
  <summary><h3>B. Jalan pusaran von Karman dan Strouhal</h3></summary>
  <p><strong>Catatan:</strong> Membahas Jalan pusaran von Karman dan Strouhal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi pelepasan pusaran bergantian pada sisi atas dan bawah silinder.</p>
  <h4>Poin bahasan</h4><p>Untuk rentang lebar 300 hingga 2e5, pelepasan pusaran berlangsung periodik dan memicu gaya angkat bolak-balik. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>St = (f · D) / U; nilai hampir konstan St ≈ 0,20 hingga 0,21 di rezim subkritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f = St·U/D lalu bandingkan dengan frekuensi alami struktur guna menghindari resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel tegangan udara D=2 cm ditiup angin 12 m/s (Re=1,6e4) melepaskan pusaran dengan frekuensi f = 0,20×12/0,02 = 120 Hz. Hitung jika angin naik 18 m/s.</p>
  <h4>Batas Cakupan</h4><p>Di atas krisis drag, pelepasan menjadi lebih acak atau St bergeser ke ~0,27.</p>
  <h4>Keterkaitan</h4><p>Dasar analisis VIV pada Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi pusaran dengan gaya drag sejajar (frekuensi gaya drag adalah 2× f_lift).</p>
  </details>
  <details>
  <summary><h3>C. Krisis drag silinder pada Re tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Krisis drag silinder pada Re tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penurunan tajam C_D dari ~1,2 menjadi ~0,3 di sekitar Re_D = 3e5.</p>
  <h4>Poin bahasan</h4><p>Peralihan laminar-ke-turbulen sebelum titik separasi memperkecil lebar wake secara dramatis. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Subkritis: C_D ≈ 1,2; Transisi (krisis): turun cepat ke ~0,3 pada Re ≈ 3e5 hingga 5e5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi posisi Re_D terhadap zona transisi agar tidak terjadi kesalahan taksiran gaya 4× lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiang lampu halus D=0,3 m saat badai U=20 m/s (Re=4e5) bisa mengalami gaya lebih kecil dibanding saat U=14 m/s (Re=2,8e5)! Hitung kedua gaya drag per meter.</p>
  <h4>Batas Cakupan</h4><p>Lokasi krisis sangat peka terhadap kekasaran dan turbulensi luar.</p>
  <h4>Keterkaitan</h4><p>Dipicu secara langsung oleh prinsip Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linier buta melewati zona krisis drag.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran titik separasi akibat transisi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pergeseran titik separasi akibat transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sudut separasi ~82° ke ~120° dengan kenaikan tekanan belakang.</p>
  <h4>Poin bahasan</h4><p>Lapisan batas turbulen berenergi tinggi mampu bertahan melawan kenaikan tekanan di punggung silinder. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>C_pb (koefisien tekanan dasar) naik tajam dari sekitar -1,1 menjadi sekitar -0,3 saat transisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati pengukuran profil tekanan theta = 0° sampai 180° untuk melokalisasi titik separasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan tekanan di belakang silinder dari -1,1 q menjadi -0,3 q langsung memangkas luas integrasi gaya ke arah aliran. Jelaskan tanda negatif C_pb.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk silinder melingkar 2D tak berujung.</p>
  <h4>Keterkaitan</h4><p>Memperjelas mekanisme Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengurangan drag krisis disebabkan oleh berkurangnya viskositas udara.</p>
  </details>
  <details>
  <summary><h3>E. Getaran terinduksi pusaran (VIV)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Getaran terinduksi pusaran (VIV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi risiko resonansi struktural cerobong, pipa bawah laut, dan kabel panjang.</p>
  <h4>Poin bahasan</h4><p>Penguncian frekuensi (lock-in) terjadi saat f_pusaran mendekati frekuensi alami f_n batang. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Bahaya resonansi saat 0,8 ≤ f_vortex / f_n ≤ 1,2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi standar: pasang helical strakes (sirip spiral) pada cerobong untuk mematahkan koherensi pelepasan pusaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa sensor bawah air memiliki f_n = 4 Hz; pada arus air 1 m/s dan D=5 cm (St=0,2), f_vortex = 4,0 Hz sehingga terjadi resonansi parah! Hitung kecepatan arus aman maksimal.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan amplitudo getaran non-linier penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada pemeriksaan penyangga Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tegangan tekuk statis akibat drag tanpa mengecek resonansi dinamis VIV.</p>
  </details>
  <details>
  <summary><h3>F. Contoh hitungan beban drag dan frekuensi tiang</h3></summary>
  <p><strong>Catatan:</strong> Membahas Contoh hitungan beban drag dan frekuensi tiang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan satu soal perhitungan lengkap beban angin dan frekuensi getar tiang industri.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan kalkulasi Re_D, pemilihan C_D, gaya total, momen pangkal, dan f_vortex. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M_base = F_D · (H / 2) untuk distribusi kecepatan angin seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung Re_D, (2) baca C_D, (3) hitung F_D dan M_base, (4) hitung f_vortex.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiang tinggi H=4 m, D=0,12 m di angin U=18 m/s (Re=1,44e5, C_D=1,2): F_D = 0,5·1,225·324·1,2·(0,12×4) ≈ 114,3 N, M_base ≈ 228,6 N·m, f=30 Hz. Ulangi untuk D=0,25 m.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan profil gradien angin terhadap ketinggian tanah.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan gaya per satuan panjang dengan tinggi total tiang H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aliran Melintasi Bola dan Bola Berlekuk</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan kurva tahanan benda 3D simetri bulat dari partikel debu hingga olahraga dan droplet.</p>
  <details>
  <summary><h3>A. Hukum Stokes untuk partikel bola kecil</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hukum Stokes untuk partikel bola kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya seret eksak pada aliran merayap Re_D &lt; 1.</p>
  <h4>Poin bahasan</h4><p>Pada rezim ini gaya viskos mendominasi sepenuhnya tanpa adanya separasi maupun wake. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_D = 3 · pi · mu · D · U  ⇔  C_D = 24 / Re_D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib Re_D &lt; 1 (atau maksimal beberapa satuan) sebelum menggunakan hukum Stokes.</p>
  <h4>Contoh &amp; latihan</h4><p>Tetesan kabut air D=20 µm turun di udara diam pada U=0,012 m/s (Re=0,016): gaya Stokes tepat mengimbangi berat bersihnya. Hitung nilai C_D-nya.</p>
  <h4>Batas Cakupan</h4><p>Gagal total bila Re_D &gt; 1 tanpa faktor koreksi.</p>
  <h4>Keterkaitan</h4><p>Dasar kecepatan terminal Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus C_D = 24/Re untuk bola sepak yang bergerak cepat.</p>
  </details>
  <details>
  <summary><h3>B. Kurva standar C_D bola halus</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kurva standar C_D bola halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca perubahan drag bola sepanjang rentang 10^-2 &lt; Re &lt; 10^6.</p>
  <h4>Poin bahasan</h4><p>Di rentang 10^3 hingga 2×10^5, C_D bola relatif datar mendekati 0,45 hingga 0,50. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D bola selalu lebih rendah daripada silinder 2D karena aliran 3D mudah mengitari samping.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan nilai Re_D terlebih dahulu lalu cocokkan ke rezim laminar, datar Newton, atau krisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola plastik halus D=0,1 m bergerak 15 m/s di udara (Re=10^5) memiliki C_D≈0,5 dan F_D≈0,54 N. Bandingkan dengan silinder berdiameter dan luas frontal sama.</p>
  <h4>Batas Cakupan</h4><p>Efek putaran bola (efek Magnus) tidak diulas mendalam.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke peran lekukan permukaan Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menghafal satu angka C_D bola 0,5 untuk semua ukuran partikel.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme bola golf berlekuk</h3></summary>
  <p><strong>Catatan:</strong> Membahas Mekanisme bola golf berlekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa permukaan penuh cekungan memperjauh jangkauan terbang bola.</p>
  <h4>Poin bahasan</h4><p>Lekukan memicu transisi turbulen pada Re jauh lebih rendah (~4×10^4 vs ~3×10^5 bola halus). (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Saat krisis terpicu lebih awal, C_D anjlok dari ~0,5 menjadi ~0,25.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konsep pemicu transisi terkendali hanya ketika kecepatan operasi tepat berada di bawah krisis bola halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan pukulan 60 m/s (Re≈1,7e5), bola golf halus masih subkritis (C_D≈0,5) sedangkan bola berlekuk sudah superkritis (C_D≈0,24) sehingga gaya drag turun setengahnya! Jelaskan mengapa lekukan tidak membantu pada 5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Desain kedalaman dan pola geometris dimple berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung konsep Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap permukaan kasar selalu menghasilkan drag lebih rendah di segala kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan terminal jatuh bebas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kecepatan terminal jatuh bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan tunak benda bulat saat gaya drag dan apung menyamai gaya berat.</p>
  <h4>Poin bahasan</h4><p>Ketika percepatan menjadi nol, keseimbangan vertikal memberi rumus eksplisit V_t. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>V_t = akar(4·g·D·(rho_b - rho_f) / (3·rho_f·C_D)); untuk Stokes: V_t = g·D²·(rho_b - rho_f)/(18·mu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi wajib: tebak C_D, hitung V_t, cek ulang Re_D, perbarui C_D sampai konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Butiran baja D=2 mm (rho=7850 kg/m³) jatuh dalam air (rho=998 kg/m³) mencapai kecepatan terminal jauh lebih cepat dari butiran plastik serupa. Hitung V_t menggunakan tebakan awal C_D=0,45 lalu cek Re_D.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk fluida diam tanpa angin vertikal.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi pemisah partikel siklon dan pengendapan.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai rumus Stokes tanpa memverifikasi apakah Re_D &lt; 1.</p>
  </details>
  <details>
  <summary><h3>E. Batasan untuk partikel mikro dan tetesan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batasan untuk partikel mikro dan tetesan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi saat tetesan berubah bentuk atau ukuran mendekati jalur bebas rata-rata gas.</p>
  <h4>Poin bahasan</h4><p>Tetesan hujan besar memipih (oblate) sehingga C_D naik; partikel sub-mikron memerlukan koreksi slip Cunningham. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk debu &lt; 1 µm di udara atmosfer, bilangan Knudsen Kn tidak lagi dapat diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi bentuk hanya jika bilangan Weber tetesan tinggi atau Kn &gt; 0,01.</p>
  <h4>Contoh &amp; latihan</h4><p>Tetesan hujan D=5 mm tampak pipih di sisi bawah sehingga kecepatan terminalnya tertahan di ~9 m/s, lebih rendah dari prediksi bola kaku. Sebutkan penyebab fisisnya.</p>
  <h4>Batas Cakupan</h4><p>Kimia aerosol dan kondensasi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tetesan besar selalu berupa bola kaku sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengaruh Kekasaran Permukaan</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi bagaimana tekstur permukaan memodifikasi gesekan kulit maupun titik krisis drag.</p>
  <details>
  <summary><h3>A. Rezim hidraulik halus, transisional, dan kasar penuh</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rezim hidraulik halus, transisional, dan kasar penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan permukaan berdasarkan rasio tinggi kekasaran terhadap sublapisan viskos.</p>
  <h4>Poin bahasan</h4><p>Jika benjolan terbenam di bawah y+ = 5, permukaan tampak halus secara hidrodinamik. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>k_s+ = (k_s · u_tau) / nu. Halus: k_s+ &lt; 5; Transisi: 5-70; Kasar penuh: k_s+ &gt; 70.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung u_tau terlebih dahulu untuk menentukan apakah pemolesan ekstra benar-benar berdampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat logam mesin di udara berkecepatan tinggi, kekasaran cat 50 µm bisa melampaui y+=5 dan masuk rezim transisional. Hitung batas k_s maksimum bila u_tau=1 m/s dan nu=1,5e-5 m²/s.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kekasaran pasir setara Nikuradse k_s.</p>
  <h4>Keterkaitan</h4><p>Memakai variabel dinding Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan langsung nilai kekasaran Ra mesin dengan k_s tanpa koreksi faktor.</p>
  </details>
  <details>
  <summary><h3>B. Batas kekasaran yang diizinkan di zona laminar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batas kekasaran yang diizinkan di zona laminar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ambang tinggi tonjolan maksimum agar aliran laminar tidak berubah prematur.</p>
  <h4>Poin bahasan</h4><p>Menjaga area 10% hingga 20% terdepan sangat halus memberikan hasil penghematan terbesar. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>k_s_adm ≈ 100 · nu / U_inf (estimasi orde pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi permukaan dekat leading edge terhadap sambungan pelat, kepala sekrup, dan debu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan 30 m/s di udara, tonjolan kecil sekitar 0,1 mm sudah cukup mengganggu aliran laminar dekat tepi depan. Hitung ulang untuk kecepatan 10 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai panduan cepat teknik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan transisi Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sambungan baut menonjol tepat di depan airfoil uji.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran dini krisis drag benda kasar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pergeseran dini krisis drag benda kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pergerakan kurva C_D ke arah Re lebih rendah akibat permukaan kasar.</p>
  <h4>Poin bahasan</h4><p>Kekasaran tinggi dapat menurunkan Re_crit namun kadang membuat nilai minimum C_D sedikit lebih tinggi dari benda halus. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Makin besar rasio k_s/D, makin dini titik krisis muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio k_s/D pada pipa cerobong berkarat atau lambung kapal berlumut.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder berpasir k_s/D = 0,005 mengalami krisis pada Re ≈ 1×10^5 dengan C_D minimum ≈ 0,65 dibanding bola/silinder halus yang turun sampai 0,3 di Re lebih tinggi. Jelaskan komprominya.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk benda persegi bertepi tajam yang titik lepasnya sudah terkunci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11C dan Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan kekasaran secara liar akan selalu memperkecil C_D minimum.</p>
  </details>
  <details>
  <summary><h3>D. Drag parasitik akibat paku keling, celah, dan cat</h3></summary>
  <p><strong>Catatan:</strong> Membahas Drag parasitik akibat paku keling, celah, dan cat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan tambahan drag lokal dari ketidaksempurnaan manufaktur permukaan mesin.</p>
  <h4>Poin bahasan</h4><p>Langkah undakan kecil, sambungan terbuka, dan stiker tebal menciptakan drag lokal berlebih. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_D,total = F_D,ideal + Σ (ΔC_D,j · q · A_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai paku keling benam (flush rivet) vs kepala bulat untuk struktur berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghilangkan celah 3 mm pada panel bodi dan mengganti sekrup menonjol dengan kepala rata dapat menurunkan drag lokal panel hingga beberapa persen. Daftar 3 cacat perakitan yang paling sering menambah drag.</p>
  <h4>Batas Cakupan</h4><p>Analisis detail sambungan pesawat berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan bahasan kendaraan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh celah panel saat mengukur drag model mulus.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan permukaan rotor dan saluran udara</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perawatan permukaan rotor dan saluran udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pedoman praktis menjaga efisiensi mesin dari penumpukan kotoran dan korosi.</p>
  <h4>Poin bahasan</h4><p>Kotoran minyak dan debu menaikkan kekasaran ekuivalen sehingga daya penggerak meningkat perlahan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan daya pemompaan/fan proporsional terhadap kenaikan faktor gesek dan C_D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan pembersihan berkala permukaan impeler kipas dan saluran masuk udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Penumpukan debu 1 mm pada bilah kipas industri menurunkan debit aliran sekaligus menaikkan kebutuhan arus motor listrik. Sebutkan indikator pengukurannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia pelapis anti-fouling kapal laut.</p>
  <h4>Keterkaitan</h4><p>Penutup praktis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kehilangan efisiensi kipas semata-mata berasal dari keausan bantalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Drag Interferensi dan Beban Angin Sekilas</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan interaksi bangun antar-benda berdekatan dan taksiran dasar gaya angin struktur.</p>
  <details>
  <summary><h3>A. Konsep drag interferensi dua benda berdekatan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Konsep drag interferensi dua benda berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa drag total dua komponen bersebelahan sering tidak sama dengan jumlah terpisahnya.</p>
  <h4>Poin bahasan</h4><p>Medan tekanan dan pusaran satu benda mengubah kecepatan datang dan pemisahan benda tetangga. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_D,gabungan = F_D1 + F_D2 + F_D,interferensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri jarak minimal beberapa diameter agar interaksi tetap terkendali, atau bungkus keduanya dalam satu fairing bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kabel sejajar berjarak 1,5 D mengalami interaksi tajam dibanding saat terpisah 10 D. Jelaskan mengapa penyatuan dalam satu penutup ramping justru lebih hemat drag.</p>
  <h4>Batas Cakupan</h4><p>Analisis interferensi 3D kompleks memerlukan CFD (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10 pada sistem banyak komponen.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan drag masing-masing batang rangka secara terpisah tanpa memperhitungkan titik sambungnya.</p>
  </details>
  <details>
  <summary><h3>B. Wake shielding pada dua silinder tandem</h3></summary>
  <p><strong>Catatan:</strong> Membahas Wake shielding pada dua silinder tandem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan efek berkurangnya drag silinder belakang saat berlindung di dalam bangun silinder depan.</p>
  <h4>Poin bahasan</h4><p>Silinder belakang menerima kecepatan udara lebih rendah sehingga gaya dragnya dapat turun drastis bahkan menjadi negatif pada jarak sangat dekat. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter jarak antar pusat L/D mengatur peralihan mode aliran rongga ke pelepasan ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rasio L/D dari 1,2 hingga 5,0 untuk memetakan gaya pada tiap silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak L/D ≈ 2, silinder belakang berada dalam zona tekanan rendah wake depan sehingga mengalami tarikan ke depan, fenomena mirip drafting pada balap sepeda atau truk. Jelaskan risikonya jika angin datang sedikit miring.</p>
  <h4>Batas Cakupan</h4><p>Berubah menjadi beban kejut asimetris saat sudut angin bergeser.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan fenomena wake Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kedua silinder selalu memikul gaya identik 1,2 q D.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi beban angin pada cerobong dan tangki</h3></summary>
  <p><strong>Catatan:</strong> Membahas Estimasi beban angin pada cerobong dan tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya horizontal dasar angin pada elemen luar ruang industri berbentuk silinder atau kotak.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan tekanan dinamik angin puncak dengan C_D bentuk dan faktor tinggi sederhana. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_angin = 0,5 · rho · V_angin² · C_D · A_proyeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai kecepatan angin desain puncak lokasi lalu kalikan faktor keamanan struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki vertikal D=3 m, H=6 m terkena angin 30 m/s (C_D≈0,7): F_angin = 0,5·1,225·900·0,7·18 ≈ 6,95 kN. Hitung momen guling di dasar tangki.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti kode desain angin bangunan nasional penuh (SNI 1727).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung konsep Bab 9 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan angin rata-rata harian alih-alih embusan puncak.</p>
  </details>
  <details>
  <summary><h3>D. Drag pada bank pipa eksternal</h3></summary>
  <p><strong>Catatan:</strong> Membahas Drag pada bank pipa eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan susunan pipa segaris (in-line) dan berselang-seling (staggered) pada penukar kalor.</p>
  <h4>Poin bahasan</h4><p>Susunan berselang-seling menaikkan turbulensi dan perpindahan kalor namun juga menaikkan jatuh tekanan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_bank ≈ N_L · f_bar · (0,5 · rho · V_max²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kecepatan maksimum di celah tersempit antar pipa V_max saat mengevaluasi drag bank pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 6 baris pipa berselang-seling dengan f_bar=0,25 dan V_max=8 m/s di udara (rho=1,225 kg/m³), ΔP_bank = 6×0,25×(0,5×1,225×64) ≈ 58,8 Pa. Hitung ulang jika V_max naik ke 10 m/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien perpindahan kalor konveksi dibahas pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan ke bidang termofluida lain.</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan aliran bebas sebelum pipa masuk tanpa koreksi penyempitan celah.</p>
  </details>
  <details>
  <summary><h3>E. Konversi gaya angin ke momen guling dasar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Konversi gaya angin ke momen guling dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan beban angkur dasar sederhana akibat distribusi gaya drag horizontal.</p>
  <h4>Poin bahasan</h4><p>Untuk aliran seragam, pusat tekanan berada di setengah tinggi struktur H/2. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M_guling = F_angin · y_cp (y_cp = H/2 untuk beban merata).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan berat sendiri dan kekuatan baut angkur mampu menahan momen M_guling dengan margin keamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan reklame 2 m × 1 m pada tiang 3 m di atas tanah (pusat pada y=3,5 m) dengan gaya angin 800 N menghasilkan momen dasar 2,8 kN·m. Hitung jika tinggi tiang ditambah 2 m.</p>
  <h4>Batas Cakupan</h4><p>Desain beton fondasi dibahas pada Bidang 10 Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Penutup aplikasi eksternal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung momen hanya terhadap tepi bawah papan, melupakan panjang lengan tiang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengendalian Lapisan Batas</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan metode pasif dan aktif sederhana untuk menunda separasi dan menurunkan drag.</p>
  <details>
  <summary><h3>A. Vortex generators pasif</h3></summary>
  <p><strong>Catatan:</strong> Membahas Vortex generators pasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara sirip kecil menyuntikkan energi aliran luar ke dekat dinding untuk menunda separasi.</p>
  <h4>Poin bahasan</h4><p>Pusaran longitudinal teratur mencampur fluida cepat dari luar ke lapisan batas yang mulai melambat. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi sirip h_vg umumnya sekitar 0,2 hingga 0,8 kali ketebalan lapisan batas delta lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang berpasangan menyudut (counter-rotating) di hulu titik separasi yang teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan deretan VG di belakang atap kendaraan tertentu mencegah pusaran wake besar dan sedikit meningkatkan kestabilan arah. Jelaskan kapan VG justru menambah drag.</p>
  <h4>Batas Cakupan</h4><p>Optimasi sudut serang VG penuh dilakukan lewat uji terowongan/CFD.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip energi turbulen Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menaruh VG terlalu besar jauh melebihi delta sehingga menambah drag parasitik besar.</p>
  </details>
  <details>
  <summary><h3>B. Trip wire dan strip kekasaran terkendali</h3></summary>
  <p><strong>Catatan:</strong> Membahas Trip wire dan strip kekasaran terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memicu transisi laminar-ke-turbulen di posisi yang direncanakan pada benda uji maupun model skala.</p>
  <h4>Poin bahasan</h4><p>Kawat tipis melintang di sekitar 5% hingga 10% panjang memaksa aliran cepat menempel di kondisi subkritis. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran kawat dipilih cukup besar untuk memicu transisi (Re_k ~ 300-600) namun tidak menciptakan separasi sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi perubahan distribusi tekanan belakang setelah pemasangan trip wire.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada udara U=15 m/s (nu=1,5e-5 m²/s) dan target Re_k=400, diameter kawat trip wire k ≈ 400×1,5e-5/15 = 0,40 mm. Hitung diameter kawat bila U=30 m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok pada aplikasi tertentu yang dibatasi separasi laminar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6C dan uji model Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Memasang strip terlalu belakang setelah aliran laminar sudah terlanjur lepas.</p>
  </details>
  <details>
  <summary><h3>C. Penghisapan lapisan batas (suction)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penghisapan lapisan batas (suction).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep aktif membuang fluida lambat dekat dinding melalui celah atau permukaan berpori.</p>
  <h4>Poin bahasan</h4><p>Menghilangkan bagian momentum terendah langsung mencegah pembentukan profil infleksi dan menjaga aliran laminar. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan hisap normal dinding v_w bernilai negatif kecil (orde ~10^-3 U_inf).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya pompa hisap P_suction terhadap penghematan daya drag ΔP_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Profil hisap seragam asimtotik memiliki ketebalan konstan delta = 5·nu/|v_w| yang tidak lagi tumbuh terhadap x! Hitung energi bersih sebelum menerapkan sistem aktif.</p>
  <h4>Batas Cakupan</h4><p>Kerumitan saluran dan penyumbatan debu membatasi adopsi lapangan.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali syarat batas Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan daya pompa penghisap saat mengklaim pengurangan drag.</p>
  </details>
  <details>
  <summary><h3>D. Injeksi momentum atau blowing celah</h3></summary>
  <p><strong>Catatan:</strong> Membahas Injeksi momentum atau blowing celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan jet tipis berkecepatan tinggi searah aliran untuk menyegarkan momentum lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Digunakan secara klasik pada flap pesawat dan saluran diffuser tajam berdaya dorong tinggi. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien momentum jet C_mu = (m_dot · V_jet) / (0,5·rho·U²·A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan celah tiupan hampir tangensial terhadap permukaan agar aliran menempel (efek Coanda).</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan tiupan tipis pada belakang diffuser ekstrem mampu mengembalikan pemulihan tekanan statis saat metode pasif gagal. Sebutkan kekurangan konsumsi udaranya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain nosel supersonik Coanda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan aktif terhadap suction Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan jet tegak lurus dinding sehingga justru memicu separasi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi untung-rugi metode kontrol drag</h3></summary>
  <p><strong>Catatan:</strong> Membahas Evaluasi untung-rugi metode kontrol drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih apakah pendekatan sederhana fairing pasif lebih ekonomis dibanding sistem aktif.</p>
  <h4>Poin bahasan</h4><p>Efektivitas rekayasa diukur dari penurunan drag bersih dikurangi biaya energi, berat, dan perawatan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio manfaat bersih η_net = (ΔF_D · U - P_aux) / (F_D,0 · U).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulailah selalu dari perubahan bentuk pasif (Bab 10C) sebelum mempertimbangkan komponen aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Fairing plastik sederhana hampir tidak membutuhkan perawatan, sementara sistem suction menuntut kompresor, filter debu, dan sensor kontrol. Bandingkan keduanya untuk mesin konveyor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontrol umpan balik aktif sensorik.</p>
  <h4>Keterkaitan</h4><p>Ringkasan keputusan desain Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teknologi kontrol aktif mahal hanya karena terlihat canggih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengukuran di Terowongan Angin</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan prosedur dasar menguji profil kecepatan dan gaya drag secara eksperimental.</p>
  <details>
  <summary><h3>A. Keserupaan dinamik Reynolds matching</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keserupaan dinamik Reynolds matching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan kecepatan uji model skala kecil agar pola aliran setara prototipe asli.</p>
  <h4>Poin bahasan</h4><p>Rasio gaya inersia dan viskos wajib identik pada model dan benda sebenarnya. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Re_model = Re_proto  ⇒  U_m = U_p · (L_p / L_m) · (nu_m / nu_p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika U_m menjadi terlalu tinggi hingga mendekati Mach 0,3, pertimbangkan menguji dalam air atau udara bertekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Model mobil skala 1:5 diuji untuk meniru kecepatan jalan 20 m/s pada udara sama menuntut U_m = 100 m/s (mendekati batas inkompresibel!). Hitung kecepatan uji bila memakai terowongan air.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian pesawat skala transonik.</p>
  <h4>Keterkaitan</h4><p>Syarat sah pemakaian C_D dari Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menguji model 1:10 pada kecepatan sama dengan prototipe lalu langsung menyalin angka C_D.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran profil u(y) Pitot dan kawat panas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengukuran profil u(y) Pitot dan kawat panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan profil kecepatan di dalam lapisan batas memakai sensor invasif mikro.</p>
  <h4>Poin bahasan</h4><p>Tabung Pitot-statis mengukur perbedaan tekanan stagnasi-statis; anemometer kawat panas menangkap fluktuasi turbulen. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>u = akar(2 · (P_0 - P_s) / rho).</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser probe bertahap menggunakan traverse mikrometer mulai dari dekat dinding ke tepi luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ΔP terukur 150 Pa di udara (rho=1,225 kg/m³), kecepatan lokal u = akar(300/1,225) ≈ 15,65 m/s. Hitung galat jika probe bergetar menggeser ΔP sebesar 5 Pa.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi kawat panas sensitif terhadap perubahan suhu udara ruang.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memverifikasi teori Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabung Pitot terlalu tebal untuk mengukur lapisan batas 2 mm.</p>
  </details>
  <details>
  <summary><h3>C. Neraca gaya (force balance) langsung</h3></summary>
  <p><strong>Catatan:</strong> Membahas Neraca gaya (force balance) langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur gaya drag dan lift total model dengan sel beban terkalibrasi.</p>
  <h4>Poin bahasan</h4><p>Sensor strain gauge memisahkan gaya horizontal dan vertikal sambil mengurangi drag batang penyangga (tare drag). (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_D,model = F_D,total - F_D,penyangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kalibrasi bobot standar dan uji kosong penyangga pada seluruh kecepatan uji sebelum memasang model.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran total mencatat 12,4 N dan uji penyangga saja mencatat 1,8 N sehingga drag murni model adalah 10,6 N. Hitung persen kesalahan jika lupa mengurangi tare drag.</p>
  <h4>Batas Cakupan</h4><p>Interferensi sambungan penyangga-model tetap harus dikoreksi terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode survei wake Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gesekan atau kelenturan mekanik dudukan timbangan.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi halangan dinding (blockage ratio)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Koreksi halangan dinding (blockage ratio).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki pembacaan kecepatan efektif karena model menyempitkan luas penampang uji.</p>
  <h4>Poin bahasan</h4><p>Dinding terowongan memaksa udara mengalir lebih cepat di sekeliling model dibanding udara bebas tak terbatas. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio blockage B = A_model / A_uji (target umum B ≤ 5% hingga 8%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika B melebihi 5%, terapkan koreksi kecepatan efektif U_eff ≈ U_0 · (1 + ε) sesuai literatur uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Model luas 0,08 m² dalam seksi uji 1,0 m × 1,0 m memiliki B = 8% sehingga tekanan dinamik lokal dan gaya drag terukur sedikit membesar. Hitung B untuk model 0,03 m².</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dinding terowongan berlubang adaptif.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat sistematis pembacaan C_D.</p>
  <h4>Kesalahan umum</h4><p>Menaruh model sebesar 30% penampang seksi uji tanpa koreksi dinding.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi aliran Tufts dan asap</h3></summary>
  <p><strong>Catatan:</strong> Membahas Visualisasi aliran Tufts dan asap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat langsung posisi transisi, separasi, dan daerah wake sebelum pengukuran angka.</p>
  <h4>Poin bahasan</h4><p>Benang wol ringan menempel tenang saat aliran terpasang namun bergetar acak di zona separasi. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan panjang tuft: cukup panjang untuk fleksibel namun tidak saling melilit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam video lambat (slow-motion) dengan pencahayaan kontras di samping bodi uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Tufts yang membalik arah mengarah ke depan di sisi belakang bodi segera menandai keberadaan aliran balik wake. Sebutkan keunggulan asap dibanding tufts.</p>
  <h4>Batas Cakupan</h4><p>Bersifat kualitatif sehingga harus didampingi data tekanan atau neraca gaya.</p>
  <h4>Keterkaitan</h4><p>Penutup eksperimen Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan benang terlalu berat sehingga gravitasi menekuknya ke bawah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Estimasi Drag Kendaraan dan Mesin</h2></summary>
<p><strong>Catatan:</strong> Menerapkan hukum drag dan daya kubik pada transportasi darat serta struktur bergerak.</p>
  <details>
  <summary><h3>A. Komponen drag kendaraan darat</h3></summary>
  <p><strong>Catatan:</strong> Membahas Komponen drag kendaraan darat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah kontribusi drag total mobil atau truk menjadi bagian bentuk, kolong, pendinginan, dan roda.</p>
  <h4>Poin bahasan</h4><p>Bagian belakang dan ruang roda terbuka merupakan penyumbang terbesar drag kendaraan modern. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_D,total = C_D,bodi + C_D,bawah + C_D,pendingin + C_D,detail.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan modifikasi pada peredaman celah depan, penutup kolong rata, dan pemandu aliran belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sedan modern ber-C_D=0,28, ruang roda dan aliran pendingin radiator sendiri dapat menyumbang 25% hingga 35% dari drag total. Jelaskan peran penutup bawah rata (underbody tray).</p>
  <h4>Batas Cakupan</h4><p>Analisis gaya tekan ke bawah (downforce) mobil balap berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9 dan Bab 10 ke produk nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperhalus kap mesin depan tanpa memperhatikan pemisahan masif di ekor.</p>
  </details>
  <details>
  <summary><h3>B. Hukum pangkat tiga daya terhadap kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hukum pangkat tiga daya terhadap kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sensitivitas konsumsi energi kendaraan terhadap kenaikan kecil kecepatan jelajah.</p>
  <h4>Poin bahasan</h4><p>Karena P_D proporsional U³, perubahan 10% kecepatan memicu lonjakan ~33% daya aerodinamis. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>P_2 / P_1 = (U_2 / U_1)³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi titik kecepatan ekonomis jelajah berdasarkan rasio drag terhadap hambatan gelinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan laju truk dari 80 km/jam ke 100 km/jam (naik 25%) melipatgandakan daya aerodinamis sebesar 1,25³ ≈ 1,95 kali! Hitung ulang bila kecepatan turun 10%.</p>
  <h4>Batas Cakupan</h4><p>Di kecepatan sangat rendah (&lt; 40 km/jam), hambatan gelinding lebih dominan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rumus daya Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konsumsi bahan bakar naik linier terhadap kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak spion, rak atap, dan spoiler</h3></summary>
  <p><strong>Catatan:</strong> Membahas Dampak spion, rak atap, dan spoiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penambahan luas C_D·A akibat aksesori eksternal kendaraan.</p>
  <h4>Poin bahasan</h4><p>Benda kecil di aliran cepat memiliki faktor interferensi yang memperbesar drag lebih dari ukuran geometrisnya. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔF_D = 0,5 · rho · U² · Δ(C_D·A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepaskan kotak atau rak atap ketika tidak digunakan untuk menghemat energi perjalanan jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah rak sepeda di atap sedan dapat menaikkan C_D·A sekitar 0,15 hingga 0,25 m², memicu lonjakan daya aerodinamis di 100 km/jam lebih dari 2 kW. Hitung gaya tambahnya pada U=28 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh angin silang samping tidak dihitung di sini.</p>
  <h4>Keterkaitan</h4><p>Contoh langsung drag interferensi Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi tambahan drag spion hanya dari luas frontal kacanya.</p>
  </details>
  <details>
  <summary><h3>D. Penghematan energi menurunkan laju jelajah</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penghematan energi menurunkan laju jelajah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi yang dihemat pada rute tetap ketika kecepatan dikurangi.</p>
  <h4>Poin bahasan</h4><p>Meski waktu tempuh sedikit lebih lama, energi aerodinamis per kilometer hanya sebanding U²! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>E_D / jarak = F_D = 0,5 · rho · C_D · A · U².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi per kilometer E_D/s pada dua opsi kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan kecepatan kendaraan pengantar dari 100 km/jam ke 85 km/jam menghemat energi aerodinamis per kilometer sebesar 1 - 0,85² = 27,7%. Hitung penghematan waktu jika jarak 100 km.</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung konsumsi listrik tambahan AC atau lampu selama tambahan waktu tempuh.</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan daya (kW) dan energi (kWh/km).</p>
  <h4>Kesalahan umum</h4><p>Salah memakai rumus U³ untuk menghitung rasio energi per jarak.</p>
  </details>
  <details>
  <summary><h3>E. Drag air pada sensor dan lambung bawah air</h3></summary>
  <p><strong>Catatan:</strong> Membahas Drag air pada sensor dan lambung bawah air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus sama pada densitas air yang ~815 kali lebih besar dari udara.</p>
  <h4>Poin bahasan</h4><p>Kecepatan kecil di dalam air menghasilkan gaya besar sehingga struktur harus sangat ramping. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>rho_air ≈ 998 kg/m³ (tawar) atau 1025 kg/m³ (laut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan faktor keamanan tinggi untuk rangka pengikat sensor sungai atau kapal.</p>
  <h4>Contoh &amp; latihan</h4><p>Drone bawah air dengan A=0,04 m² dan C_D=0,4 yang melaju hanya 2 m/s mengalami F_D = 0,5·1025·4·0,4·0,04 ≈ 32,8 N (daya 65,6 W). Hitung daya jika laju 4 m/s.</p>
  <h4>Batas Cakupan</h4><p>Drag gelombang permukaan lambung kapal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Penutup aplikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan gaya dorong arus air sungai 2 m/s karena mengira kecepatannya pelan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Fairing dan Penyangga</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh teori lapisan batas, transisi, separasi, dan drag pada satu rancangan rekayasa utuh.</p>
  <details>
  <summary><h3>A. Spesifikasi objek dan kondisi operasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Spesifikasi objek dan kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan dimensi fairing penutup instrumen, kecepatan udara, dan sifat fluida standar.</p>
  <h4>Poin bahasan</h4><p>Fairing panjang L=1,2 m, lebar penampang b=0,4 m, tebal t=0,2 m dipasang di atas kendaraan uji U=25 m/s. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>rho=1,225 kg/m³, nu=1,5e-5 m²/s, Re_L = 25·1,2 / 1,5e-5 = 2,0×10^6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tekanan dinamik q = 0,5·1,225·25² = 382,8 Pa sebagai dasar seluruh langkah selanjutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan q=382,8 Pa dan luas frontal A=0,2×0,4=0,08 m², semua kandidat profil dievaluasi pada satu kondisi operasi adil. Verifikasi nilai Re_L.</p>
  <h4>Batas Cakupan</h4><p>Analisis beban angin samping ekstrem tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Memulai penutupan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai sifat fluida udara pada tekanan ruang berbeda tanpa penyesuaian.</p>
  </details>
  <details>
  <summary><h3>B. Pertumbuhan delta dan C_f gabungan pelat</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pertumbuhan delta dan C_f gabungan pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi ketebalan akhir dan gaya gesekan permukaan samping fairing.</p>
  <h4>Poin bahasan</h4><p>Pada Re_L = 2,0×10^6, aliran dimulai laminar lalu transisi di x_tr = 0,30 m. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>C_f,L = 0,074/(2e6)^(1/5) - 1742/2e6 = 0,00406 - 0,00087 = 0,00319.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan C_f,L dengan q dan luas permukaan basah dua sisi samping (A_w ≈ 2×1,2×0,4 = 0,96 m²).</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya gesekan kulit kedua sisi samping fairing mencapai F_f ≈ 382,8×0,96×0,00319 ≈ 1,17 N. Bandingkan dengan proyeksi delta turbulen akhir di x=1,2 m (~2,4 cm).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kelengkungan permukaan 3D kecil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 6E dan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggandakan luas untuk sisi kiri dan kanan fairing.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan drag sebelum dan sesudah perampingan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perbandingan drag sebelum dan sesudah perampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan gaya total dibanding kotak persegi polos berluas frontal identik.</p>
  <h4>Poin bahasan</h4><p>Kotak persegi memiliki C_D ≈ 1,15; fairing halus rasio L/t=6 menekan C_D ≈ 0,18. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_kotak = 382,8 × 0,08 × 1,15 ≈ 35,2 N; F_fairing = 382,8 × 0,08 × 0,18 ≈ 5,5 N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efisiensi penghematan gaya dan daya pada kecepatan operasi 25 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Perampingan memangkas drag sebesar 29,7 N atau menghemat daya aerodinamis sebesar 29,7×25 ≈ 743 W! Hitung nilai daya pada laju 30 m/s.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan berat tambahan cangkang fairing.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10C dan Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur persentase penurunan menggunakan selisih daya absolut alih-alih rasio terhadap nilai awal.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan getaran pusaran batang penyangga</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemeriksaan getaran pusaran batang penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tiang silinder penyangga fairing bebas dari resonansi VIV.</p>
  <h4>Poin bahasan</h4><p>Dua tiang silinder D=0,04 m menopang fairing; Re_D = 25·0,04/1,5e-5 = 6,67e4 (subkritis, St≈0,20). (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>f_vortex = 0,20 × 25 / 0,04 = 125 Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan 125 Hz dengan frekuensi alami penyangga f_n guna memastikan tidak berada di pita lock-in.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika frekuensi alami tiang adalah 40 Hz, rasio f_vortex/f_n = 3,12 sehingga aman dari resonansi pada kecepatan jelajah (tetapi wajib cek saat melewati 8 m/s!). Hitung kecepatan angin saat resonansi tepat terjadi.</p>
  <h4>Batas Cakupan</h4><p>Kekakuan sambungan baut diasumsikan ideal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11B dan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek resonansi pada kecepatan puncak tanpa memindai rentang kecepatan akselerasi.</p>
  </details>
  <details>
  <summary><h3>E. Daya total dan margin keamanan desain</h3></summary>
  <p><strong>Catatan:</strong> Membahas Daya total dan margin keamanan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum total gaya, daya, dan penambahan margin untuk kondisi kekasaran lapangan.</p>
  <h4>Poin bahasan</h4><p>Tambahkan faktor margin 20% atas drag ideal untuk memperhitungkan sambungan, baut, dan debu lapangan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_desain = 1,2 × (F_fairing + F_tiang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel rangkuman seluruh komponen gaya agar mudah ditinjau ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua tiang penyangga setinggi H_tiang = 0,15 m (D=0,04 m, C_D=1,2), F_tiang = 2×(382,8×0,04×0,15×1,2) = 5,5 N, maka F_total = 5,5 + 5,5 = 11,0 N, dan dengan margin 20% menjadi 13,2 N (daya 330 W). Jelaskan keuntungan membungkus kedua tiang ke dalam fairing tipis.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis kelelahan bahan akibat siklus beban.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 13D dan Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka daya teoretis bersih tanpa margin faktor keselamatan.</p>
  </details>
  <details>
  <summary><h3>F. Batas analitik dan transisi ke CFD Buku 12</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batas analitik dan transisi ke CFD Buku 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan perhitungan tangan berhenti memadai dan memerlukan simulasi numerik CFD.</p>
  <h4>Poin bahasan</h4><p>Geometri 3D sangat rumit, angin silang ekstrem, dan interferensi multi-benda diatasi dengan RANS/LES di Buku 12. (Schlichting &amp; Gersten, 2017)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan estimasi analitik Buku 09 sebagai validasi masuk akal (sanity check) sebelum mempercayai hasil CFD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat seluruh parameter baseline (C_f, delta, C_D, f_vortex) untuk memverifikasi akurasi mesh dan model turbulensi saat membuka Buku 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi CFD pelat datar, selalu cek apakah nilai y+ sesuai model dinding (sekitar 1 untuk low-Re) dan cocokkan hasil C_D terhadap Blasius atau Schlichting. Sebutkan 2 tanda simulasi CFD belum konvergen.</p>
  <h4>Batas Cakupan</h4><p>Rincian diskritisasi finite volume sepenuhnya dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Penutup Buku 09 sekaligus penghubung ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai gambar warna-warni CFD tanpa membandingkannya terhadap tolok ukur analitik.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah telah diverifikasi keberadaannya dan dirujuk langsung pada subbab terkait.</p>
<ul>
  <li>Schlichting, H., &amp; Gersten, K. (2017). <em>Boundary-Layer Theory</em> (9th ed.). Springer. ISBN 978-3-662-52917-1.</li>
  <li>White, F. M., &amp; Xue, H. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw-Hill Education. ISBN 978-1-260-25831-8.</li>
</ul>
</details>
