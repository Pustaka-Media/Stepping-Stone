<h1>Aliran Saluran Terbuka: Manning dan Energi Spesifik</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Aliran di saluran terbuka bermukaan bebas: geometri penampang (persegi, trapesium, segitiga, lingkaran, majemuk); jari-jari hidraulik R_h dan kedalaman hidraulik D_h; bilangan Froude serta rezim subkritis, kritis, dan superkritis; energi spesifik dan diagram E-y; kedalaman kritis dan choking; persamaan Chezy dan Manning beserta koefisien kekasaran n; penampang hidraulik terbaik; aliran sebagian penuh dalam pipa; transisi lokal undakan dan penyempitan; persamaan GVF dan klasifikasi profil M, S, C, H, A; metode numerik Direct Step dan Standard Step; lompatan hidraulik Belanger dan peredaman energi; pintu sorong, ambang ukur, dan pengantar aliran tak tunak; serta studi kasus terpadu saluran pendingin pabrik. Tidak membahas desain irigasi/drainase kota lengkap, hidrodinamika sungai sedimentasi penuh, maupun pompa hidraulik (Buku 77-78).</p>

<details>
<summary><h2>Bab 1: Karakteristik Aliran Saluran Terbuka</h2></summary>
<p><strong>Catatan:</strong> Membedakan aliran bermukaan bebas yang digerakkan gravitasi dari aliran pipa bertekanan.</p>
  <details>
  <summary><h3>A. Permukaan bebas dan tekanan atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Membahas Permukaan bebas dan tekanan atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran tekanan konstan P_atm di muka air sebagai pembeda utama dari pipa.</p>
  <h4>Poin bahasan</h4><p>Aliran saluran terbuka bergerak akibat kemiringan dasar dan gradien permukaan air. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>P_surface = P_atm = 0 (gage); EGL = z + y + V²/(2g); HGL = z + y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan garis energi EGL dan garis gradien hidraulik HGL berimpit dengan muka air.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran irigasi berlebar 2 m dengan kedalaman y=1 m dan kecepatan V=1,5 m/s memiliki HGL tepat di muka air dan EGL setinggi V²/(2g)=0,115 m di atasnya. Hitung jika V=2,5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran dua fasa bergelembung ekstrem.</p>
  <h4>Keterkaitan</h4><p>Dasar energi spesifik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira aliran di dalam gorong-gorong sebagian penuh adalah aliran pipa bertekanan.</p>
  </details>
  <details>
  <summary><h3>B. Gaya penggerak gravitasi vs gesekan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Gaya penggerak gravitasi vs gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan keseimbangan komponen berat air sejajar dasar terhadap tegangan geser dinding.</p>
  <h4>Poin bahasan</h4><p>Kemiringan dasar S_0 menjadi sumber energi potensial utama pada aliran tunak seragam. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>tau_0 = gamma · R_h · S_0 (dengan gamma = rho · g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan ini untuk menaksir tegangan geser dasar terhadap risiko erosi tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk air (gamma=9810 N/m³), R_h=0,8 m, dan S_0=0,0005, tegangan geser rata-rata dasar tau_0 = 3,92 Pa. Cek apakah tanah lempung lunak tahan terhadap nilai tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak pada kondisi seragam (uniform flow).</p>
  <h4>Keterkaitan</h4><p>Prasyarat persamaan Chezy dan Manning Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai sudut miring sin(theta) saat tan(theta) sudah identik pada saluran landai.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi waktu dan ruang aliran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Klasifikasi waktu dan ruang aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perbedaan aliran tunak-tak tunak serta seragam-berubah lambat/cepat.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan menentukan apakah persamaan Manning cukup atau butuh integrasi profil muka air. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Tunak: dy/dt = 0; Seragam: dy/dx = 0; GVF: berubah lambat; RVF: berubah cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa laju perubahan kedalaman terhadap jarak sebelum memilih metode perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelepasan air bendung mendadak bersifat tak tunak; aliran di kanal panjang lurus seragam; transisi melewati ambang atau lompatan hidraulik bersifat RVF. Kelompokkan tiga contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Gelombang banjir dinamis penuh (Saint-Venant) berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Panduan memilih Bab 8 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus aliran seragam tepat di lokasi lompatan hidraulik.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi kecepatan melintang dan faktor koreksi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Distribusi kecepatan melintang dan faktor koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek profil kecepatan tak seragam terhadap tinggi kecepatan rata-rata.</p>
  <h4>Poin bahasan</h4><p>Kecepatan maksimum umumnya sedikit di bawah muka air akibat gesekan dinding dan udara. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>E_k = alpha · V² / (2g); alpha tipikal 1,05 hingga 1,15 pada saluran prismatik lurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan faktor koreksi Coriolis alpha bila saluran lebar-dangkal atau terbagi dua bantaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila V=2 m/s dan alpha=1,10, tinggi kecepatan sebenarnya 0,224 m dibanding 0,204 m bila alpha=1,0. Hitung selisih energi untuk V=3 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pada perhitungan pengantar umumnya alpha disederhanakan = 1,0.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke definisi energi spesifik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan air di dasar kanal sama dengan kecepatan rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Satuan SI dan batas cakupan buku</h3></summary>
  <p><strong>Catatan:</strong> Membahas Satuan SI dan batas cakupan buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan notasi Q, A, P, R_h, y, dan lingkup rekayasa mekanika fluida saluran terbuka.</p>
  <h4>Poin bahasan</h4><p>Seluruh rumus memakai SI baku (m, s, m³/s, N, Pa) kecuali disebutkan konversi khusus. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = V · A (m³/s); g = 9,81 m/s²; faktor Manning SI = 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi konsistensi dimensi terutama pada rumus empiris Manning.</p>
  <h4>Contoh &amp; latihan</h4><p>Konstanta 1,0 pada persamaan Manning SI tidak berdimensi mutlak tetapi menyerap satuan agar menghasilkan m/s. Sebutkan padanannya dalam sistem US customary (1,486).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan pompa hidraulik (lihat Buku 77-78) atau desain irigasi penuh.</p>
  <h4>Keterkaitan</h4><p>Acuan seluruh Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konstanta 1,486 pada input berdimensi meter.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi teknik mesin pada saluran pendingin</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aplikasi teknik mesin pada saluran pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi contoh pemakaian aliran saluran terbuka pada industri pembangkit dan pabrik.</p>
  <h4>Poin bahasan</h4><p>Parit pendingin kondensor, saluran pembuangan limbah pabrik, dan pelimpah uji hidrolik. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas saluran wajib dirancang dengan jagaan (freeboard) aman terhadap luapan puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan debit maksimum dari kebutuhan pembuangan kalor sebelum mendesain lebar parit.</p>
  <h4>Contoh &amp; latihan</h4><p>Parit pembuangan air pendingin 0,5 m³/s dengan kecepatan target 1 m/s membutuhkan luas penampang basah A = 0,5 m². Tentukan opsi lebar dan kedalaman awal.</p>
  <h4>Batas Cakupan</h4><p>Analisis perpindahan kalor ke udara bebas berada pada rumpun Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 dengan industri Teknik Mesin.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ruang jagaan (freeboard) sehingga air meluap saat terjadi riak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Geometri Penampang Saluran</h2></summary>
<p><strong>Catatan:</strong> Menghitung luas basah A, keliling basah P, lebar atas T, dan jari-jari hidraulik R_h berbagai bentuk.</p>
  <details>
  <summary><h3>A. Penampang persegi panjang</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penampang persegi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan seluruh parameter geometrik saluran berdinding tegak paling sederhana.</p>
  <h4>Poin bahasan</h4><p>Umum dipakai pada kanal beton terbatas ruang dan saluran uji laboratorium. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>A = b·y; P = b + 2y; T = b; R_h = (b·y)/(b + 2y); D_h = y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan nilai lebar dasar b dan kedalaman y ke rumus geometrik secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal beton b=2 m, y=1,2 m: A=2,4 m², P=4,4 m, R_h=0,545 m. Hitung nilai R_h jika kedalaman turun menjadi 0,6 m.</p>
  <h4>Batas Cakupan</h4><p>Dinding samping dianggap vertikal tanpa kemiringan.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan lebar muka atas b ke dalam keliling basah P.</p>
  </details>
  <details>
  <summary><h3>B. Penampang trapesium</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penampang trapesium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter saluran tanah atau beton bermiring yang tahan longsor.</p>
  <h4>Poin bahasan</h4><p>Kemiringan tebing z (horizontal : 1 vertikal) menjaga stabilitas lereng saluran terbuka. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>A = (b + z·y)·y; P = b + 2·y·akar(1 + z²); T = b + 2·z·y; R_h = A/P.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan konvensi z = horizontal per 1 vertikal sebelum memasukkan ke akar(1+z²).</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran trapesium b=3 m, y=1,5 m, z=2: A=(3+3)·1,5=9 m², P=3+3·akar(5)=9,71 m, R_h=0,927 m, T=9 m. Hitung jika z=1.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kemiringan kiri dan kanan simetris.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke efisiensi penampang Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Tertukar rasio z menjadi vertikal:horizontal.</p>
  </details>
  <details>
  <summary><h3>C. Penampang segitiga (V-notch dan parit jalan)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penampang segitiga (V-notch dan parit jalan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani aliran debit sangat kecil dengan ketelitian tinggi pada saluran meruncing.</p>
  <h4>Poin bahasan</h4><p>Lebar muka dan luas tumbuh cepat sehingga variasi kedalaman mudah terukur. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>A = z·y²; P = 2·y·akar(1 + z²); T = 2·z·y; R_h = y / (2·akar(1 + z²)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formula ini saat menghitung selokan jalan raya atau saluran pembuang laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran segitiga z=1,5 dan y=0,4 m: A=0,24 m², P=1,44 m, R_h=0,166 m. Bandingkan dengan saluran persegi berluas sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi tepi tajam ambang ukur weir.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada pengukuran debit Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jari-jari hidraulik segitiga sama dengan setengah y.</p>
  </details>
  <details>
  <summary><h3>D. Penampang lingkaran sebagian penuh</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penampang lingkaran sebagian penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung geometri pipa drainase dan gorong-gorong yang mengalir tanpa tekanan.</p>
  <h4>Poin bahasan</h4><p>Sudut pusat theta (radian) menghubungkan rasio kedalaman y/D terhadap luas dan keliling basah. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>y/D = 0,5(1 - cos(theta/2)); A = (D²/8)(theta - sin theta); P = D·theta/2; R_h = (D/4)(1 - sin theta/theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan theta dalam radian dulu baru evaluasi sin theta dan luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa D=1,0 m terisi setengah penuh (y=0,5 m, theta=pi): A=pi/8=0,393 m², P=pi/2=1,571 m, R_h=D/4=0,25 m. Cek nilai R_h saat pipa terisi penuh (juga D/4!).</p>
  <h4>Batas Cakupan</h4><p>Di atas y/D ≈ 0,82 hingga 0,94 debit bisa melebihi pipa penuh karena tambahan keliling basah.</p>
  <h4>Keterkaitan</h4><p>Menjadi topik khusus Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut derajat di dalam suku (theta - sin theta).</p>
  </details>
  <details>
  <summary><h3>E. Penampang majemuk (compound channel)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penampang majemuk (compound channel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung saluran yang terdiri atas palung utama dan bantaran banjir samping.</p>
  <h4>Poin bahasan</h4><p>Pembagian sub-penampang mencegah kesalahan merata-ratakan kekasaran dasar dan rumput. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Q_total = Σ Q_i dengan membagi bidang pemisah vertikal maya (tidak dihitung ke P_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung luas, keliling basah, dan Manning tiap sub-bagian secara terpisah lalu jumlahkan debitnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Palung beton (n=0,013) berdampingan dengan bantaran rumput (n=0,035) menghasilkan kecepatan sangat berbeda. Jelaskan mengapa satu nilai R_h gabungan sering menipu.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan transfer momentum geser antar-subpenampang.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis kekasaran gabungan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung garis batas air virtual antar-subbagian sebagai bagian keliling basah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Jari-Jari Hidraulik dan Kedalaman Hidraulik</h2></summary>
<p><strong>Catatan:</strong> Membedakan makna fisis R_h untuk gesekan versus D_h untuk gelombang gravitasi.</p>
  <details>
  <summary><h3>A. Pengertian jari-jari hidraulik R_h</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengertian jari-jari hidraulik R_h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan R_h sebagai rasio luas terhadap keliling kontak yang mengendalikan hambatan gesek.</p>
  <h4>Poin bahasan</h4><p>Semakin besar R_h pada luas sama, semakin kecil hambatan dinding relatif terhadap volume fluida. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>R_h = A / P (satuan m). Pada pipa penuh: R_h = D / 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan R_h antar beberapa bentuk kandidat saat mengoptimalkan ukuran saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal persegi lebar b=20 m dan sangat dangkal y=0,5 m memberi R_h = 10/21 = 0,476 m ≈ y. Hitung galat pendekatan R_h ≈ y untuk b/y=40.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok dipakai langsung pada saluran lurus seragam.</p>
  <h4>Keterkaitan</h4><p>Parameter inti persamaan Chezy dan Manning.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jari-jari hidraulik pipa penuh (D/4) dengan jari-jari geometris (D/2).</p>
  </details>
  <details>
  <summary><h3>B. Pengertian kedalaman hidraulik D_h</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengertian kedalaman hidraulik D_h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rasio luas terhadap lebar permukaan atas untuk menghitung cepat rambat gelombang dan Froude.</p>
  <h4>Poin bahasan</h4><p>Untuk penampang non-persegi, D_h menjadi ukuran kedalaman ekuivalen di persamaan kritis. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>D_h = A / T (satuan m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menukar R_h dengan D_h saat menghitung bilangan Froude!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran trapesium b=2 m, y=1 m, z=1: A=3 m², T=4 m, maka D_h=0,75 m (berbeda dengan R_h = 3/4,83 = 0,621 m). Jelaskan perbedaan fungsi keduanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan di dalam persamaan Manning.</p>
  <h4>Keterkaitan</h4><p>Wajib dipakai pada Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan R_h ke dalam rumus bilangan Froude Fr = V / akar(g·D_h).</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan saluran sangat lebar (wide channel)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pendekatan saluran sangat lebar (wide channel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan rumus R_h dan D_h saat lebar dasar melampaui 10 hingga 20 kali kedalaman.</p>
  <h4>Poin bahasan</h4><p>Pada kanal alami lebar, dinding samping memberi kontribusi keliling basah sangat kecil. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b / y lebih dari  10 hingga 20: R_h ≈ y dan D_h ≈ y; debit satuan q = Q / b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio b/y sebelum memakai penyederhanaan debit per meter lebar q.</p>
  <h4>Contoh &amp; latihan</h4><p>Sungai berlebar 50 m dan dalam 2 m (b/y=25) memiliki R_h = 100/54 = 1,85 m (galat 7% terhadap 2,0 m). Evaluasi pada b/y=5.</p>
  <h4>Batas Cakupan</h4><p>Tidak akurat bagi parit beton sempit-dalam.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai pada analisis profil GVF awal.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus saluran lebar pada selokan b=0,5 m dan y=0,8 m.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan diameter hidraulik pipa dan saluran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan diameter hidraulik pipa dan saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi faktor gesek Darcy-Weisbach pipa ke geometri saluran terbuka.</p>
  <h4>Poin bahasan</h4><p>Faktor konversi empat kali menghubungkan diameter ekuivalen terhadap jari-jari hidraulik. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>D_equiv = 4 · R_h; Re_open = (V · 4·R_h) / nu (basis D_equiv) atau Re_open = (V · R_h) / nu (basis R_h; konvensi wajib dicek).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tulis tegas apakah definisi Re saluran memakai R_h (kritis ~500) atau 4·R_h (kritis ~2300).</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran dengan R_h=0,25 m dan air V=0,5 m/s (nu=1e-6 m²/s) memiliki Re(4R_h)=5×10^5 sehingga alirannya turbulen penuh. Jelaskan risiko salah batas Re.</p>
  <h4>Batas Cakupan</h4><p>Konvensi literatur berbeda-beda; selalu cek basis panjang karakteristiknya.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 06 (Aliran Pipa) ke Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampur Re berbasis R_h dengan grafik Moody yang memakai 4R_h.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas perubahan R_h saat kedalaman naik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Sensitivitas perubahan R_h saat kedalaman naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai pertumbuhan kapasitas pengangkutan air saat muka air naik akibat banjir.</p>
  <h4>Poin bahasan</h4><p>Pada saluran persegi atau trapesium, kenaikan y meningkatkan baik luas A maupun jari-jari hidraulik R_h. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator daya angkut (conveyance) K = (1/n) · A · R_h^(2/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot nilai K terhadap y untuk membangun kurva kapasitas saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kanal trapesium, menggandakan kedalaman dari 1 m ke 2 m menaikkan debit jauh lebih dari 2× lipat karena A dan R_h^(2/3) sama-sama membesar. Hitung rasio K(2)/K(1) untuk persegi b=2 m.</p>
  <h4>Batas Cakupan</h4><p>Pada pipa bulat di atas y/D=0,94, kenaikan y justru sedikit menurunkan debit.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira debit saluran berbanding lurus linier dengan kedalaman air.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bilangan Froude dan Rezim Aliran</h2></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan rezim aliran subkritis, kritis, dan superkritis berdasarkan kecepatan gelombang gravitasi.</p>
  <details>
  <summary><h3>A. Cepat rambat gelombang dangkal c</h3></summary>
  <p><strong>Catatan:</strong> Membahas Cepat rambat gelombang dangkal c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kecepatan rambat gangguan permukaan kecil di atas air tenang.</p>
  <h4>Poin bahasan</h4><p>Gelombang gravitasi bergerak dengan kecepatan sebanding akar kedalaman air. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>c = akar(g · D_h) (dengan D_h = y untuk penampang persegi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung c sebagai pembanding langsung kecepatan aliran rata-rata V.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kedalaman y=1,0 m, gelombang kecil merambat c = akar(9,81×1) = 3,13 m/s. Jika air mengalir 1,5 m/s, gelombang masih bisa merambat ke hulu! Hitung c untuk y=0,25 m.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk gelombang amplitudo kecil dan panjang gelombang besar (dangkal).</p>
  <h4>Keterkaitan</h4><p>Inti makna fisik bilangan Froude Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan suara (~1500 m/s di air) sebagai pembanding aliran permukaan bebas.</p>
  </details>
  <details>
  <summary><h3>B. Definisi bilangan Froude Fr</h3></summary>
  <p><strong>Catatan:</strong> Membahas Definisi bilangan Froude Fr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan rasio gaya inersia terhadap gaya gravitasi dalam bentuk tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>Fr menentukan apakah gangguan hilir dapat menjalar naik ke hulu atau tersapu ke hilir. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Fr = V / akar(g · D_h) = Q / akar(g · A³ / T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung D_h terlebih dahulu untuk penampang trapesium atau lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran V=2 m/s pada saluran persegi y=0,5 m memiliki Fr = 2 / akar(9,81×0,5) = 0,903 (subkritis). Hitung Fr jika kedalaman turun ke 0,25 m pada V sama.</p>
  <h4>Batas Cakupan</h4><p>Pada saluran curam, koreksi cos(theta) disertakan bila sudut dasar besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu seluruh Bab 5, 11, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda akar di penyebut rumus Fr.</p>
  </details>
  <details>
  <summary><h3>C. Rezim subkritis, kritis, dan superkritis</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rezim subkritis, kritis, dan superkritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan ciri visual, arah kontrol, dan respons rintangan di ketiga rezim aliran.</p>
  <h4>Poin bahasan</h4><p>Subkritis tenang dan dikontrol dari hilir; superkritis cepat-dangkal dan dikontrol dari hulu. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Fr di bawah 1: subkritis; Fr = 1: kritis; Fr lebih dari  1: superkritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan lokasi titik kontrol batas sesuai rezim sebelum memulai perhitungan profil muka air.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batu jatuh di sungai tenang (Fr di bawah 1), riak menyebar ke hulu dan hilir; pada pelimpah curam (Fr lebih dari  1), seluruh riak tersapu ke hilir. Jelaskan implikasinya pada syarat batas perhitungan.</p>
  <h4>Batas Cakupan</h4><p>Kondisi dekat Fr ≈ 1 sangat labil dan rawan gelombang berdiri.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke diagram E-y Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencari kondisi awal profil subkritis dari ujung hulu alih-alih ujung hilir.</p>
  </details>
  <details>
  <summary><h3>D. Respons muka air terhadap undakan dasar kecil</h3></summary>
  <p><strong>Catatan:</strong> Membahas Respons muka air terhadap undakan dasar kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi apakah air naik atau turun saat melewati gundukan dasar yang halus.</p>
  <h4>Poin bahasan</h4><p>Arah perubahan kedalaman dy/dx berbalik tanda tepat di Fr = 1! (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>dy/dx = -(dz/dx) / (1 - Fr²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah Fr di bawah 1 atau Fr lebih dari  1 sebelum menyimpulkan perubahan muka air.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melewati undakan kecil naik (dz > 0), aliran subkritis (Fr < 1) justru turun dangkal dan mempercepat laju; aliran superkritis (Fr > 1) malah menebal naik! Beri contoh praktisnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila gundukan cukup tinggi hingga memicu kondisi choking.</p>
  <h4>Keterkaitan</h4><p>Dijelaskan tuntas memakai kurva energi spesifik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muka air selalu ikut naik mengikuti tonjolan dasar saluran.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi praktis kendali rezim pada bangunan air</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aplikasi praktis kendali rezim pada bangunan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa insinyur sengaja menciptakan titik kritis di bendung dan saluran ukur.</p>
  <h4>Poin bahasan</h4><p>Aliran kritis menghubungkan kedalaman dan debit secara unik sehingga ideal untuk alat ukur debit. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada titik kritis Fr = 1, Q hanya bergantung pada kedalaman y_c tanpa perlu mengukur kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang pelimpah atau saluran sempit untuk mengunci transisi subkritis ke superkritis secara terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran irigasi lambat subkritis (Fr=0,3) melewati ambang ukur menjadi kritis (Fr=1) lalu meluncur superkritis (Fr=2,5) sebelum diredam oleh lompatan hidraulik. Jelaskan fungsinya.</p>
  <h4>Batas Cakupan</h4><p>Detail desain struktur beton weir mengacu pada panduan hidraulika sipil.</p>
  <h4>Keterkaitan</h4><p>Penghubung menuju Bab 6 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mendesain saluran dekat Fr=1 yang memicu permukaan bergelombang tak stabil.</p>
  </details>
  <details>
  <summary><h3>F. Penerapan batas gelombang pada sungai curam</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penerapan batas gelombang pada sungai curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh kemiringan dasar besar terhadap rumus Froude.</p>
  <h4>Poin bahasan</h4><p>Pada sudut dasar curam theta lebih dari  10°, tekanan hidrostatis berkurang oleh faktor cos(theta). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Fr = V / akar(g · D_h · cos theta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koreksi cos(theta) hanya pada pelimpah sangat curam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sudut 30° (cos=0,866), tinggi tekanan tegak lurus dasar turun 13,4%. Hitung selisih Fr terhadap rumus datar.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila aliran penuh buih udara.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemiringan ekstrem di saluran peluncur bendungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Energi Spesifik dan Diagram E-y</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perubahan energi terhadap kedalaman lokal dengan dasar saluran sebagai acuan.</p>
  <details>
  <summary><h3>A. Definisi energi spesifik E</h3></summary>
  <p><strong>Catatan:</strong> Membahas Definisi energi spesifik E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan jumlah tinggi kedalaman dan tinggi kecepatan relatif terhadap dasar saluran.</p>
  <h4>Poin bahasan</h4><p>E tidak memasukkan elevasi dasar z sehingga cocok untuk menganalisis transisi lokal pendek. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>E = y + V² / (2g) = y + Q² / (2g · A²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk debit tetap Q, nyatakan luas A sebagai fungsi y guna memplot kurva E terhadap y.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran persegi b=2 m membawa Q=4 m³/s (q=2 m²/s). Pada y=1 m, V=2 m/s sehingga E = 1 + 4/(2×9,81) = 1,204 m. Hitung E saat y=0,5 m.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan gesekan pada transisi lokal pendek.</p>
  <h4>Keterkaitan</h4><p>Dasar penemuan kedalaman konjugat/alternatif Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan elevasi dasar z ke dalam rumus energi spesifik.</p>
  </details>
  <details>
  <summary><h3>B. Kurva E-y untuk debit tetap</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kurva E-y untuk debit tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar cabang subkritis (asimtot E=y) dan superkritis (asimtot sumbu E) terhadap titik minimum.</p>
  <h4>Poin bahasan</h4><p>Terdapat tepat satu energi spesifik minimum E_min yang bersesuaian dengan kedalaman kritis y_c. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan dE/dy = 1 - Fr² = 0 tepat saat y = y_c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung y_c dan E_min terlebih dahulu lalu ambil dua titik di atas y_c dan dua titik di bawah y_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q=2 m²/s, y_c = (q²/g)^(1/3) = (4/9,81)^(1/3) = 0,742 m dan E_min = 1,5·y_c = 1,112 m. Tidak ada solusi fisik untuk E di bawah 1,112 m!</p>
  <h4>Batas Cakupan</h4><p>Kurva bergeser ke kanan bila debit Q diperbesar.</p>
  <h4>Keterkaitan</h4><p>Membantu memvisualisasikan seluruh Bab 6 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap nilai energi E selalu menghasilkan tepat satu kedalaman y.</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman alternatif (alternate depths)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kedalaman alternatif (alternate depths).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan pasangan kedalaman subkritis dan superkritis yang memiliki energi spesifik sama.</p>
  <h4>Poin bahasan</h4><p>Setiap nilai E di atas E_min memotong kurva di dua titik sah yang berbeda rezim. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>E(y_1) = E(y_2) dengan y_1 kurang dari  y_c kurang dari  y_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan kubik (pada persegi) secara numerik Newton-Raphson atau tabel/grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada q=2 m²/s dan E=1,204 m, salah satu kedalaman adalah y=1,0 m (subkritis). Carilah kedalaman alternatif superkritisnya (sekitar 0,55 m) dengan mengecek nilai E.</p>
  <h4>Batas Cakupan</h4><p>Jangan tertukar dengan kedalaman konjugat/sequent pada lompatan hidraulik (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada analisis perubahan lebar dan undakan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan momentum untuk mencari kedalaman alternatif tanpa kehilangan energi.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh perubahan debit terhadap keluarga kurva</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh perubahan debit terhadap keluarga kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perpindahan kurva E-y ketika aliran Q membesar atau menyusut.</p>
  <h4>Poin bahasan</h4><p>Debit lebih besar menggeser seluruh kurva menjauhi sumbu asal dan memperbesar E_min. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk energi tetap E, terdapat debit maksimum q_max tepat saat aliran menjadi kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan q_max = akar(g · (2E/3)³) saat mengevaluasi kapasitas penyempitan saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada E tetap sebesar 1,5 m di saluran persegi, debit satuan maksimum yang mungkin lewat adalah q_max = akar(9,81×1³) = 3,13 m²/s. Hitung y_c pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk geometri saluran persegi.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada fenomena choking Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan debit di atas q_max hanya mempercepat aliran tanpa menaikkan muka air hulu.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi energi hilang pada kurva E-y</h3></summary>
  <p><strong>Catatan:</strong> Membahas Interpretasi energi hilang pada kurva E-y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan posisi pergeseran titik ke kiri ketika terjadi kehilangan energi lokal Δh_L.</p>
  <h4>Poin bahasan</h4><p>Gesekan atau rintangan memotong energi dari E_1 menjadi E_2 = E_1 - Δh_L pada debit tetap. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada aliran subkritis, kehilangan energi menurunkan muka air; pada superkritis, justru menaikkan muka air.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksikan nilai E_2 secara vertikal pada kurva E-y untuk membaca kedalaman baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu sorong yang menghasilkan rugi lokal 0,08 m menggeser titik di kurva ke kiri sejauh 0,08 m. Jelaskan perbedaannya dengan undakan dasar Δz.</p>
  <h4>Batas Cakupan</h4><p>Kehilangan ekstrem lompatan hidraulik dianalisis memakai momentum (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menutup konsep energi spesifik sebelum fokus ke kondisi kritis Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira kehilangan energi selalu menyebabkan muka air turun di semua rezim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kedalaman Kritis dan Kondisi Choking</h2></summary>
<p><strong>Catatan:</strong> Menghitung kondisi kritis pada berbagai bentuk penampang dan batas penyempitan aliran.</p>
  <details>
  <summary><h3>A. Persamaan umum kondisi kritis</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan umum kondisi kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan syarat Fr = 1 dalam bentuk hubungan luas A_c dan lebar permukaan atas T_c.</p>
  <h4>Poin bahasan</h4><p>Berlaku universal untuk segala bentuk saluran terbuka prismatik tak bersudut ekstrem. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Q² · T_c / (g · A_c³) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan ekspresi A(y) dan T(y) sebagai fungsi y lalu selesaikan secara eksak atau numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan ini menyatakan tinggi kecepatan V_c²/(2g) tepat sama dengan setengah kedalaman hidraulik D_hc/2. Buktikan dari dE/dy = 0.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan faktor koreksi energi alpha = 1.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada persegi dan non-persegi di Bab 6B-C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus (q²/g)^(1/3) untuk saluran berbentuk trapesium atau lingkaran.</p>
  </details>
  <details>
  <summary><h3>B. Kedalaman kritis dan E_min saluran persegi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kedalaman kritis dan E_min saluran persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus tertutup paling penting dalam analisis aliran saluran terbuka.</p>
  <h4>Poin bahasan</h4><p>Bentuk penampang sederhana menghasilkan persamaan eksplisit untuk y_c, V_c, dan E_min. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>y_c = (q² / g)^(1/3); E_min = (3/2) · y_c; V_c = akar(g · y_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q = Q/b terlebih dahulu lalu substitusi ke akar pangkat tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal b=4 m membawa Q=12 m³/s (q=3 m²/s): y_c = (9/9,81)^(1/3) = 0,972 m, E_min = 1,458 m, V_c = 3,09 m/s. Hitung jika lebar disempitkan jadi 3 m.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak bila dinding tegak lurus dan debit merata.</p>
  <h4>Keterkaitan</h4><p>Digunakan terus di Bab 11 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi Q dengan b sebelum dipangkatkan dua.</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman kritis penampang trapesium dan lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kedalaman kritis penampang trapesium dan lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode iterasi numerik cepat untuk menyelesaikan persamaan kritis non-linier.</p>
  <h4>Poin bahasan</h4><p>Tidak ada rumus aljabar tertutup sederhana untuk trapesium atau lingkaran sebagian penuh. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor penampang kritis: Z_c = A_c · akar(A_c / T_c) = Q / akar(g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung target Z_c terlebih dahulu, lalu coba nilai y (atau gunakan metode bagi-dua/Newton) hingga A·akar(A/T) cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q=6 m³/s pada trapesium b=2 m, z=1, target Z_c = 6/3,132 = 1,916 m^2,5. Uji tebakan y=0,9 m (A=2,61, T=3,8, Z=2,16) lalu perbaiki lebih kecil sampai konvergen.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan ketelitian desimal minimal tiga angka.</p>
  <h4>Keterkaitan</h4><p>Melengkapi geometri Bab 2B dan 2D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembulatan kasar yang meleset dari nilai debit asli.</p>
  </details>
  <details>
  <summary><h3>D. Kemiringan kritis S_c</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kemiringan kritis S_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kemiringan dasar saluran yang tepat menghasilkan aliran seragam pada kondisi kritis.</p>
  <h4>Poin bahasan</h4><p>Saluran terbagi menjadi landai (S_0 kurang dari  S_c), kritis (S_0 = S_c), dan curam (S_0 lebih dari  S_c). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>S_c diperoleh dengan memasukkan y_c ke rumus Manning: S_c = (n·Q / (A_c · R_hc^(2/3)))².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemiringan lapangan aktual S_0 terhadap S_c guna mengklasifikasikan tipe profil muka air (M atau S).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika y_c=0,972 m pada kanal beton b=4 m (n=0,013, A_c=3,89 m², R_hc=0,654 m), didapat S_c ≈ 0,00283. Jika S_0 aktual 0,001, saluran bersifat landai (mild).</p>
  <h4>Batas Cakupan</h4><p>Nilai S_c berubah apabila debit Q berubah.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu klasifikasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S_c hanya bergantung pada bentuk dan kekasaran saluran tanpa Q.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh penyempitan dan ambang tinggi terhadap choking</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh penyempitan dan ambang tinggi terhadap choking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan air hulu terpaksa membendung naik akibat energi minimum tidak lagi mencukupi.</p>
  <h4>Poin bahasan</h4><p>Saat Δz lebih dari  E_1 - E_min (atau lebar b kurang dari  b_min), titik aliran melintasi kritis di ambang dan muka air hulu naik. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Δz_max = E_1 - E_min; b_min diperoleh dari E_1 = 1,5 · (Q² / (g · b_min²))^(1/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas choking sebelum berasumsi muka air hulu tidak terpengaruh rintangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada q=2 m²/s, y_1=1,2 m (E_1=1,342 m), E_min=1,112 m, maka tinggi undakan maksimum tanpa choking adalah 0,23 m. Jika undakan 0,35 m, muka air hulu akan naik menjadi berapa?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan energi masuk ambang.</p>
  <h4>Keterkaitan</h4><p>Diperdalam pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan air tetap melewati undakan di atas Δz_max tanpa perubahan elevasi hulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan Chezy dan Sejarah Aliran Seragam</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan formula empiris pertama untuk aliran tunak seragam sebelum persamaan Manning.</p>
  <details>
  <summary><h3>A. Penurunan persamaan Chezy dari keseimbangan gaya</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penurunan persamaan Chezy dari keseimbangan gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan gaya berat paralel dasar dengan tegangan geser turbulen kuadratik.</p>
  <h4>Poin bahasan</h4><p>Antoine Chezy (1769) menyusun hubungan kecepatan seragam terhadap R_h dan S_0. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>V = C · akar(R_h · S_0); dengan C koefisien Chezy (satuan m^(1/2)/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesetimbangan tau_0 = gamma·R_h·S_0 dan tau_0 = (f/8)·rho·V².</p>
  <h4>Contoh &amp; latihan</h4><p>Membuktikan C = akar(8g / f) menjembatani langsung persamaan aliran pipa Darcy-Weisbach dengan saluran terbuka! Contoh: untuk f=0,020 didapat C = akar(8·9,81/0,020) = 62,6 m^(1/2)/s. Latihan: hitung C bila f=0,015.</p>
  <h4>Batas Cakupan</h4><p>Koefisien C tidak murni tak berdimensi.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung menuju Manning Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien C konstan sama di semua ukuran saluran.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan koefisien Chezy dan Darcy-Weisbach f</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan koefisien Chezy dan Darcy-Weisbach f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi aliran saluran terbuka memakai grafik Moody bila kekasaran relatif tersedia.</p>
  <h4>Poin bahasan</h4><p>Pendekatan fisika murni memakai faktor gesek f lebih umum untuk berbagai fluida termasuk minyak. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>f = 8 · g / C²; epsilon / D_h = k_s / (4 · R_h).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Re berbasis 4R_h dan kekasaran relatif lalu baca f dari Moody atau rumus Colebrook.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika saluran beton halus memiliki f=0,018, maka koefisien Chezy C = akar(8×9,81/0,018) ≈ 66,0 m^(1/2)/s. Hitung V jika R_h=0,5 m dan S_0=0,0004.</p>
  <h4>Batas Cakupan</h4><p>Lebih jarang dipakai di irigasi lapangan dibanding Manning.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 06 ke Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor gesek Fanning (f/4) di dalam rumus akar(8g/f).</p>
  </details>
  <details>
  <summary><h3>C. Formula empiris Bazin dan Kutter ringkas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Formula empiris Bazin dan Kutter ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal upaya abad ke-19 menaksir perubahan koefisien C terhadap kekasaran dan ukuran.</p>
  <h4>Poin bahasan</h4><p>Formula bersejarah ini akhirnya tergeser oleh kepraktisan persamaan Manning. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>C = (1/n) · R_h^(1/6) merupakan penyederhanaan langsung yang menjadi Manning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami konteks sejarahnya agar tetap dapat membaca literatur hidraulika klasik lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_h = 1,0 m, nilai numerik C Chezy tepat sama dengan 1/n Manning! Cek bila R_h naik menjadi 4,0 m (C naik faktor 4^(1/6)=1,26).</p>
  <h4>Batas Cakupan</h4><p>Tidak lagi disarankan untuk perhitungan desain baru dibanding Manning/Darcy.</p>
  <h4>Keterkaitan</h4><p>Memperjelas asal pangkat 2/3 di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus Kutter yang rumit tanpa kebutuhan khusus.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi ideal tercapainya aliran seragam</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kondisi ideal tercapainya aliran seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi syarat fisik yang memungkinkan garis muka air sejajar dengan dasar saluran.</p>
  <h4>Poin bahasan</h4><p>Dibutuhkan penampang prismatik panjang, kekasaran tetap, dan kemiringan konstan jauh dari ujung masuk/keluar. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>S_0 = S_f = S_w (kemiringan dasar = garis energi = muka air).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada bendung, pintu, atau perubahan kemiringan di dekat titik ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal beton lurus sepanjang 500 m mencapai aliran seragam di bagian tengahnya, tetapi beberapa puluh meter dekat ujung hilir mengalami penurunan muka air akibat terjunan bebas. Jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Aliran seragam sejati jarang terjadi di sungai alami berliku.</p>
  <h4>Keterkaitan</h4><p>Landasan definisi kedalaman normal Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Memaksa aliran seragam tepat di belakang pintu air.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan fluida non-air pada formula empiris</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keterbatasan fluida non-air pada formula empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa rumus empiris saluran terbuka klasik dikalibrasi khusus untuk air suhu biasa.</p>
  <h4>Poin bahasan</h4><p>Untuk minyak, bubur, atau gas cair, gunakan hubungan Darcy-Weisbach yang memasukkan viskositas. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Chezy/Manning tidak memuat viskositas mu maupun densitas rho.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alihkan analisis ke f Darcy-Weisbach saat mengalirkan fluida jauh lebih kental dari air.</p>
  <h4>Contoh &amp; latihan</h4><p>Air pada 20 °C cocok memakai Manning, namun minyak pelumas kental pada suhu dingin membutuhkan perhitungan f laminar/transisional penuh. Jelaskan risikonya.</p>
  <h4>Batas Cakupan</h4><p>Fluida non-Newtonian berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Batas penting disiplin sebelum Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai n Manning beton air untuk merancang parit minyak berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Persamaan Manning dan Kekasaran</h2></summary>
<p><strong>Catatan:</strong> Menguasai formula standar praktis desain saluran terbuka untuk menghitung debit, kecepatan, dan kedalaman normal.</p>
  <details>
  <summary><h3>A. Rumus Manning SI dan makna koefisien n</h3></summary>
  <p><strong>Catatan:</strong> Membahas Rumus Manning SI dan makna koefisien n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus standar dunia rekayasa untuk kecepatan dan debit aliran seragam.</p>
  <h4>Poin bahasan</h4><p>Koefisien n mencerminkan kekasaran dinding mulai dari kaca halus hingga sungai berbatu. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>V = (1/n) · R_h^(2/3) · S_0^(1/2); Q = (1/n) · A · R_h^(2/3) · S_0^(1/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih nilai n konservatif sesuai kondisi permukaan setelah beberapa tahun pemakaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal persegi b=2 m, y=1 m, beton (n=0,013), S_0=0,0009: A=2 m², R_h=0,5 m, V=(1/0,013)(0,630)(0,03)=1,45 m/s, Q=2,91 m³/s. Hitung jika n naik jadi 0,018 karena lumut.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aliran turbulen kasar penuh air suhu biasa.</p>
  <h4>Keterkaitan</h4><p>Fondasi perhitungan kapasitas Bab 9, 10, dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menukar pangkat 2/3 dan 1/2 pada R_h dan S_0.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan kedalaman normal y_n</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perhitungan kedalaman normal y_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan tinggi air tunak seragam apabila debit Q, bentuk, n, dan kemiringan S_0 diketahui.</p>
  <h4>Poin bahasan</h4><p>Persamaan non-linier diselesaikan dengan metode numerik atau tabel rasio A·R_h^(2/3). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>A(y_n) · R_h(y_n)^(2/3) = (n · Q) / S_0^(1/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konstanta sisi kanan, lalu iterasi y_n hingga sisi kiri cocok dalam galat di bawah 1%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan n=0,013, Q=2,91 m³/s, S_0=0,0009, sisi kanan = 1,261 m^(8/3). Pada persegi b=2 m, y_n=1,0 m memberi A·R_h^(2/3)=2·0,63=1,260 (cocok!). Uji bila Q digandakan menjadi 5,82 m³/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak eksak pada saluran sangat pendek atau dekat pintu air.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan terhadap y_c untuk klasifikasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedalaman normal y_n selalu sama dengan kedalaman kritis y_c.</p>
  </details>
  <details>
  <summary><h3>C. Tabel nilai tipikal koefisien n Manning</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tabel nilai tipikal koefisien n Manning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih angka n realistis berdasarkan material dinding dan kondisi pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Kaca ~0,010; beton halus ~0,012-0,014; pasangan batu ~0,020-0,025; tanah bersih ~0,022; sungai bervegetasi ~0,035-0,050. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan rentang batas atas untuk uji risiko luapan dan batas bawah untuk uji kecepatan erosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi sensitivitas desain terhadap kenaikan n sebesar ±20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika saluran beton yang dirancang dengan n=0,012 ditumbuhi alga (n=0,016), debit kapasitasnya anjlok 25%! Hitung tambahan tinggi air yang dibutuhkan untuk mempertahankan Q.</p>
  <h4>Batas Cakupan</h4><p>Nilai n bukan sifat tetap melainkan fungsi kondisi musiman.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh soal desain Bab 9 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai n kaca laboratorium untuk memprediksi kapasitas kanal beton pabrik yang kotor.</p>
  </details>
  <details>
  <summary><h3>D. Kekasaran komposit (dinding berbeda material)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kekasaran komposit (dinding berbeda material).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai n ekuivalen saat dasar saluran berbeda bahan dengan dinding samping.</p>
  <h4>Poin bahasan</h4><p>Contoh umum: dasar beton halus tetapi lereng batu kali atau rumput. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Metode Horton-Einstein: n_eq = [ (Σ P_i · n_i^(3/2)) / (Σ P_i) ]^(2/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi keliling basah total ke tiap segmen material P_i dan n_i lalu terapkan rumus bobot.</p>
  <h4>Contoh &amp; latihan</h4><p>Dasar beton (P=2 m, n=0,013) dan dua dinding batu (P=2,4 m, n=0,022): hitung n_eq ≈ 0,0181. Bandingkan dengan rata-rata aritmetika biasa (0,0179).</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat untuk saluran sangat majemuk dengan bantaran lebar.</p>
  <h4>Keterkaitan</h4><p>Pelengkap penampang majemuk Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan n tanpa memperhitungkan panjang masing-masing keliling basah.</p>
  </details>
  <details>
  <summary><h3>E. Batas kecepatan minimum dan maksimum izin</h3></summary>
  <p><strong>Catatan:</strong> Membahas Batas kecepatan minimum dan maksimum izin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga saluran bebas dari pengendapan sedimen maupun gerusan dinding.</p>
  <h4>Poin bahasan</h4><p>Kecepatan terlalu rendah memicu lumpur mengendap; terlalu cepat mengikis beton atau tanah. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan kasar: V_min ≈ 0,6 hingga 0,8 m/s (anti-endap); V_max ≈ 1,5 m/s (tanah) hingga 3-4 m/s (beton).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kecepatan baik pada debit minimum harian maupun debit puncak rencana.</p>
  <h4>Contoh &amp; latihan</h4><p>Parit pembuangan dengan V=0,2 m/s cepat dangkal akibat endapan pasir sehingga kapasitas banjir menyusut. Sebutkan 2 cara menaikkan kecepatan tanpa menambah debit.</p>
  <h4>Batas Cakupan</h4><p>Angka tepat batas erosi bergantung jenis butiran tanah dan mutu beton.</p>
  <h4>Keterkaitan</h4><p>Penting pada perancangan realistis Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek kapasitas debit puncak tanpa mengecek apakah lumpur mengendap saat aliran kecil.</p>
  </details>
  <details>
  <summary><h3>F. Uji sensitivitas kekasaran n pada kapasitas kanal</h3></summary>
  <p><strong>Catatan:</strong> Membahas Uji sensitivitas kekasaran n pada kapasitas kanal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan seberapa cepat debit berubah akibat pertumbuhan lumut musiman.</p>
  <h4>Poin bahasan</h4><p>Karena Q berbanding terbalik dengan n, kenaikan 25% nilai n memangkas 20% debit. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q_2 / Q_1 = n_1 / n_2 (untuk kedalaman tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perhitungan kapasitas dengan n_bersih dan n_kotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal berkapasitas 5 m³/s pada n=0,012 turun menjadi 4 m³/s saat n=0,015. Hitung berapa persen kenaikan y yang diperlukan agar Q kembali 5 m³/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk geometri tetap.</p>
  <h4>Keterkaitan</h4><p>Mendukung strategi perawatan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dinding beton selalu licin selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Penampang Hidraulik Terbaik (Paling Ekonomis)</h2></summary>
<p><strong>Catatan:</strong> Menurunkan proporsi dimensi saluran yang meminimalkan luas galian atau keliling basah pada debit tertentu.</p>
  <details>
  <summary><h3>A. Prinsip keliling basah minimum</h3></summary>
  <p><strong>Catatan:</strong> Membahas Prinsip keliling basah minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa meminimalkan P untuk luas A tetap memaksimumkan R_h dan debit Q.</p>
  <h4>Poin bahasan</h4><p>Pada luas A tertentu, lingkaran terbuka penuh menjadi bentuk paling efisien secara hidraulik. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum P  ⇔  Maksimum R_h  ⇔  Minimum A untuk Q tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kalkulus dP/dy = 0 setelah menyatakan b sebagai fungsi A dan y.</p>
  <h4>Contoh &amp; latihan</h4><p>Setengah lingkaran adalah bentuk saluran terbuka paling efisien secara hidraulik dengan R_h = y/2, namun sulit digali dan dilapisi beton di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Aspek biaya konstruksi dinding kadang mengalahkan efisiensi hidraulik murni.</p>
  <h4>Keterkaitan</h4><p>Diterapkan ke bentuk persegi dan trapesium di Bab 9B-C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk terdalam selalu paling hemat bahan.</p>
  </details>
  <details>
  <summary><h3>B. Proporsi optimum penampang persegi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Proporsi optimum penampang persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan perbandingan lebar dasar dan kedalaman air ideal saluran berdinding tegak.</p>
  <h4>Poin bahasan</h4><p>Saluran persegi terbaik berbentuk setengah bujur sangkar. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>b = 2 · y; A = 2 · y²; P = 4 · y; R_h = y / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi b=2y ke rumus Manning untuk mencari kedalaman y secara langsung dari Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal persegi optimum membawa Q=4 m³/s (n=0,013, S_0=0,0009): y = [(4·0,013)/(0,03·2·(0,5)^(2/3))]^(3/8) ≈ 1,13 m dan b ≈ 2,25 m. Cek R_h ≈ 0,563 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan ruang jagaan tambahan di atas muka air.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur efisiensi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mendesain parit sangat sempit b=0,3 m, y=2 m yang memboroskan dinding beton.</p>
  </details>
  <details>
  <summary><h3>C. Proporsi optimum penampang trapesium</h3></summary>
  <p><strong>Catatan:</strong> Membahas Proporsi optimum penampang trapesium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bentuk setengah heksagon beraturan sebagai saluran trapesium paling efisien.</p>
  <h4>Poin bahasan</h4><p>Dari semua sudut lereng yang bebas dipilih, sudut 60° terhadap horizontal meminimalkan keliling basah. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>z = 1/akar(3) ≈ 0,577 (60°); b = 2y(akar(1+z²) - z); R_h = y / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sudut lereng z dikunci oleh kestabilan tanah (misal z=2), tetap turunkan b optimum dari syarat dP/dy = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saluran trapesium optimum z=1, didapat b = 2y(akar(2)-1) ≈ 0,828·y dan R_h tetap tepat y/2! Hitung lebar atas T untuk y=1 m.</p>
  <h4>Batas Cakupan</h4><p>Sudut 60° terlalu curam bagi saluran tanah biasa tanpa pasangan batu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan sudut 60° pada tanah berpasir lepas yang pasti longsor.</p>
  </details>
  <details>
  <summary><h3>D. Proporsi optimum segitiga dan lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Proporsi optimum segitiga dan lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sudut puncak terbaik segitiga dan rasio isi lingkaran.</p>
  <h4>Poin bahasan</h4><p>Segitiga optimum memiliki sudut puncak 90° (sisi miring 45°); lingkaran memiliki R_h puncak di y/D=0,81. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga terbaik: z = 1 (45°); A = y²; R_h = y / (2 akar(2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio ini untuk parit V kecil di ruang terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Parit segitiga 90° seluas 0,5 m² memiliki y=0,707 m dan R_h=0,25 m. Bandingkan efisiensi P-nya dengan persegi terbaik seluas sama.</p>
  <h4>Batas Cakupan</h4><p>Bukan untuk aliran besar yang membutuhkan stabilitas dasar lebar.</p>
  <h4>Keterkaitan</h4><p>Pengantar menuju Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan debit maksimum pipa bulat terjadi saat y/D = 1,00.</p>
  </details>
  <details>
  <summary><h3>E. Kompromi ruang jagaan dan biaya galian</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kompromi ruang jagaan dan biaya galian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan dimensi praktis di luar perhitungan keliling basah minimum.</p>
  <h4>Poin bahasan</h4><p>Tinggi total dinding = y_n + freeboard (umumnya 15% hingga 30% atau minimal 0,2-0,5 m). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan biaya lahan, bekisting, dan galian seimbang terhadap penghematan n dan R_h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konversikan dimensi optimum menjadi angka konstruksi praktis (misal bulatkan ke kelipatan 5 cm atau 10 cm).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil teoretis b=2,22 m dan y=1,11 m dapat dibangun sebagai b=2,20 m dengan tinggi dinding 1,50 m (menyisakan freeboard 0,39 m). Sebutkan risiko mengurangi freeboard.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi biaya tulangan beton bertulang.</p>
  <h4>Keterkaitan</h4><p>Penutup optimasi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membangun dinding setinggi tepat y_n tanpa cadangan gelombang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aliran Sebagian Penuh dalam Pipa</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perubahan unik kecepatan dan debit sepanjang kedalaman y/D di dalam pipa drainase dan gorong-gorong.</p>
  <details>
  <summary><h3>A. Geometri rasio y/D dan sudut theta</h3></summary>
  <p><strong>Catatan:</strong> Membahas Geometri rasio y/D dan sudut theta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter A/A_full, P/P_full, dan R_h/R_full dari sudut permukaan air.</p>
  <h4>Poin bahasan</h4><p>Kurva elemen hidraulik memudahkan analisis pipa bulat berbagai diameter tanpa rumus ulang. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>y/D = 0,5 · (1 - cos(theta/2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan theta dari y/D lalu gunakan rumus tabel rasio elemen hidraulik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada y/D = 0,75, sudut pusat theta ≈ 4,189 rad (240°), menghasilkan A/A_full = 0,804 dan R_h/R_full = 1,207! Hitung untuk y/D = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pipa bulat mulus prismatik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengira saat y/D = 0,75 luas basah tepat 75% luas lingkaran penuh.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa debit maksimum terjadi di y/D = 0,938</h3></summary>
  <p><strong>Catatan:</strong> Membahas Mengapa debit maksimum terjadi di y/D = 0,938.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena puncak debit pipa sebagian penuh lebih tinggi dari saat penuh.</p>
  <h4>Poin bahasan</h4><p>Di dekat puncak pipa, penambahan tinggi air sangat memperbesar keliling basah namun hampir tidak menambah luas. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q_max ≈ 1,076 · Q_full tepat pada y/D ≈ 0,938.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi pipa drainase pada kondisi desain y/D ≤ 0,80 hingga 0,85 agar bebas transisi bertekanan tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa D=0,8 m membawa debit penuh 0,5 m³/s; secara teoretis pada y/D=0,938 kapasitasnya mencapai 0,538 m³/s! Jelaskan bahaya tersumbat gelombang pada rasio tersebut.</p>
  <h4>Batas Cakupan</h4><p>Nilai puncak sedikit bergeser bila nilai n berubah terhadap kedalaman.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas desain Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran penuh 100% adalah kondisi kapasitas saluran terbuka terbesar.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan maksimum di y/D = 0,81</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kecepatan maksimum di y/D = 0,81.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kedalaman saat kecepatan rata-rata mencapai titik tertinggi.</p>
  <h4>Poin bahasan</h4><p>Pada y/D = 0,81, jari-jari hidraulik R_h mencapai maksimum (~1,22× R_full). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>V_max ≈ 1,14 · V_full tepat pada y/D ≈ 0,81.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva kecepatan parsial untuk memeriksa pembersihan mandiri endapan pada debit rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada debit hanya 10% Q_full, kedalaman air turun sekitar y/D≈0,21 dan kecepatan merosot ke ~0,65 V_full. Cek apakah masih melampaui kecepatan anti-endap.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan variasi n pada kedalaman dangkal (Camp's curve).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan batas V_min Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan aliran konstan sepanjang semua kedalaman y/D.</p>
  </details>
  <details>
  <summary><h3>D. Desain kapasitas gorong-gorong sebagian penuh</h3></summary>
  <p><strong>Catatan:</strong> Membahas Desain kapasitas gorong-gorong sebagian penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan diameter pipa standar D agar mampu menyalurkan debit puncak sambil menyisakan ruang udara atas.</p>
  <h4>Poin bahasan</h4><p>Target operasi aman tanpa menjadi aliran bertekanan adalah y/D sekitar 0,70 hingga 0,85. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>D_full = [ (4^(5/3) · n · Q_target) / (pi · S_0^(1/2)) ]^(3/8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung diameter penuh untuk Q_desain / 0,85 lalu bulatkan ke diameter pipa pabrikan terdekat di atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q=0,4 m³/s, n=0,013, S_0=0,002, dengan batas aman 80%, desain memakai Q_full_eq=0,5 m³/s lalu ambil D standar komersial. Hitung kecepatan aktual pada kondisi 0,4 m³/s.</p>
  <h4>Batas Cakupan</h4><p>Gorong-gorong masuk terendam (inlet control) di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung ke saluran pembuangan pabrik.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter pas tepat pada y/D = 1,00 tanpa ruang udara atas.</p>
  </details>
  <details>
  <summary><h3>E. Catatan koreksi variasi n terhadap kedalaman</h3></summary>
  <p><strong>Catatan:</strong> Membahas Catatan koreksi variasi n terhadap kedalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan aliran riil pada pipa sangat dangkal cenderung lebih lambat dari prediksi n konstan.</p>
  <h4>Poin bahasan</h4><p>Di eksperimen pipa drainase, nilai n aktual naik hingga ~20-30% saat y/D rendah dibanding saat penuh. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio n_partial / n_full dapat mendekati 1,28 pada y/D ≈ 0,25.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor koreksi n bervariasi bila memprediksi kecepatan self-cleansing pada debit sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi ini membuat debit aktual di y/D=0,25 sekitar 20% lebih kecil dari perkiraan Manning konstan. Jelaskan pengaruhnya pada saluran limbah.</p>
  <h4>Batas Cakupan</h4><p>Opsional untuk desain umum tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan hasil uji laboratorium dan kurva n tetap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Transisi Lokal: Undakan dan Penyempitan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan persamaan energi spesifik pada perubahan dasar atau lebar saluran pendek.</p>
  <details>
  <summary><h3>A. Aliran melewati undakan dasar (step up dan step down)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran melewati undakan dasar (step up dan step down).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedalaman y_2 di atas undakan ketika energi hulu dan tinggi step Δz diketahui.</p>
  <h4>Poin bahasan</h4><p>Energi spesifik berkurang saat dasar naik dan bertambah saat dasar turun. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>E_2 = E_1 - Δz (untuk step naik Δz lebih dari  0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_1, cek apakah E_2 ≥ E_min; bila ya, pilih akar y_2 di cabang rezim yang sama dengan hulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal q=1,8 m²/s, y_1=1,2 m (E_1=1,315 m) melewati undakan naik Δz=0,10 m sehingga E_2=1,215 m (di atas E_min=1,038 m). Karena subkritis, muka air justru turun di atas undakan! Hitung y_2.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan transisi mulus tanpa kehilangan gesekan lokal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kurva Bab 5C secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengira permukaan air di atas gundukan selalu lebih tinggi dari muka air hulu.</p>
  </details>
  <details>
  <summary><h3>B. Aliran melewati penyempitan lebar</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran melewati penyempitan lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kedalaman y_2 di dalam tenggorokan saluran persegi saat lebar berkurang dari b_1 ke b_2.</p>
  <h4>Poin bahasan</h4><p>Karena Q tetap, mengecilkan lebar menaikkan debit satuan q_2 sehingga kurva E-y bergeser ke kanan. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>E_1 = E_2; q_2 = Q / b_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung E_min,2 dari q_2, pastikan E_1 ≥ E_min,2, lalu cari y_2 pada cabang rezim yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Q=6 m³/s di b_1=4 m (y_1=1,5 m, E_1=1,551 m) menyempit ke b_2=2,5 m (q_2=2,4 m²/s, E_min,2=1,254 m). Karena E_1 di atas E_min,2, tidak terjadi choking dan y_2 subkritis turun. Tentukan nilai y_2.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk transisi dinding halus bebas separasi tajam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kondisi choking Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap q tetap sama saat lebar saluran menyempit.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung elevasi muka air hulu saat choking</h3></summary>
  <p><strong>Catatan:</strong> Membahas Menghitung elevasi muka air hulu saat choking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seberapa tinggi air hulu terpaksa membendung saat rintangan melampaui batas kritis.</p>
  <h4>Poin bahasan</h4><p>Kondisi kritis tepat di atas ambang/penyempitan mengunci nilai E_2 = E_min,2 sebagai patokan mundur. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>E_1,baru = E_min,2 + Δz  (untuk undakan terlalu tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan E_1,baru = y_1,baru + Q²/(2g·A_1²) untuk memperoleh kedalaman hulu baru di cabang subkritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada q=1,8 m²/s (E_min=1,038 m), bila undakan diperbesar ke Δz=0,40 m, maka E_1,baru = 1,438 m sehingga air hulu membendung naik menjadi sekitar 1,35 m! Cek apakah meluap melewati tanggul.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rugi energi masuk dan keluar yang curam.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung dari Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai nilai y_1 awal saat E_2 hasil hitungan sudah di bawah E_min.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi undakan dan penyempitan sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kombinasi undakan dan penyempitan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani perubahan ganda dasar dan lebar secara serentak menggunakan satu langkah energi.</p>
  <h4>Poin bahasan</h4><p>Perubahan elevasi menggeser nilai E sedangkan perubahan lebar menggeser debit satuan q. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>E_2 = E_1 - Δz; dengan q_2 = Q / b_2 dan E_min,2 = 1,5·(q_2²/g)^(1/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan E_2 terhadap E_min,2 untuk menguji choking sebelum mencari y_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika undakan naik dikombinasikan dengan penyempitan pada pintu ukur, keduanya saling mempercepat aliran subkritis menuju kritis. Cek kasus Δz=0,1 m dan b_2=0,7 b_1.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan aliran terjadi bila sudut penyempitan terlalu mendadak.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada desain saluran ukur Parshall/Venturi.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kedua gangguan terpisah tanpa memperhitungkan efek kumulatifnya.</p>
  </details>
  <details>
  <summary><h3>E. Kehilangan energi lokal minor pada transisi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kehilangan energi lokal minor pada transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan koefisien rugi masuk/keluar pada pelebaran atau penyempitan tajam.</p>
  <h4>Poin bahasan</h4><p>Pelebaran tajam mengalami pemisahan pusaran sehingga rugi energi lebih besar daripada penyempitan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>h_L = K_L · |V_1² - V_2²| / (2g); contoh K_L keluar tajam ≈ 0,5 hingga 1,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan h_L dari energi sisi kiri: E_1 - Δz - h_L = E_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan rugi lokal 0,04 m pada penyempitan sedang membuat muka air hulu sedikit lebih tinggi untuk tetap mengalirkan debit sama. Sebutkan cara meminimalkan K_L.</p>
  <h4>Batas Cakupan</h4><p>Nilai K_L akurat diperoleh dari literatur eksperimen bentuk transisi.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan akurasi Bab 11A-D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan energi saat sudut bukaan transisi di atas 20°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aliran Berubah Lambat (GVF)</h2></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan diferensial perubahan muka air terhadap jarak pada saluran panjang.</p>
  <details>
  <summary><h3>A. Asumsi dasar gradually varied flow</h3></summary>
  <p><strong>Catatan:</strong> Membahas Asumsi dasar gradually varied flow.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi saat kelengkungan muka air cukup kecil sehingga tekanan tetap hidrostatis.</p>
  <h4>Poin bahasan</h4><p>Perubahan kedalaman terjadi perlahan dalam jarak puluhan hingga ratusan kali kedalaman air. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>dy/dx ≪ 1; kemiringan energi S_f didekati lokal memakai rumus Manning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung S_f lokal dari y(x) pada setiap langkah integrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Efek pembendungan waduk di belakang bendungan merambat berkilometer ke hulu sebagai profil GVF landai. Bedakan dengan terjunan bebas yang bersifat RVF.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku di dekat pintu air tajam atau lompatan hidraulik.</p>
  <h4>Keterkaitan</h4><p>Dasar klasifikasi profil Bab 13 dan metode hitung Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai persamaan GVF tepat melintasi loncatan air tajam.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan persamaan diferensial GVF</h3></summary>
  <p><strong>Catatan:</strong> Membahas Penurunan persamaan diferensial GVF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju dy/dx dengan selisih kemiringan dasar-gesek dan bilangan Froude.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi total tinggi energi H = z + y + V²/(2g) terhadap x menghasilkan rumus baku GVF. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>dy/dx = (S_0 - S_f) / (1 - Fr²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda pembilang (S_0 - S_f) dan penyebut (1 - Fr²) untuk menentukan apakah air naik atau turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika y di atas y_n (aliran lambat), maka S_f kurang dari  S_0 (pembilang positif). Bila juga subkritis (Fr di bawah 1), dy/dx positif sehingga muka air makin naik menuju bendungan (kurva M1)! Uji untuk y kurang dari  y_n.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan alpha = 1 dan penampang prismatik seragam.</p>
  <h4>Keterkaitan</h4><p>Alat terpenting untuk membaca seluruh kurva Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda S_0 dan S_f sehingga kemiringan kurva terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Kemiringan garis energi lokal S_f</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kemiringan garis energi lokal S_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerugian gesek per satuan panjang menggunakan Manning pada kedalaman tak seragam.</p>
  <h4>Poin bahasan</h4><p>Pada aliran berubah lambat, garis energi tidak lagi sejajar dasar sehingga S_f ≠ S_0. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>S_f = (n² · V²) / R_h^(4/3) = (n² · Q²) / (A² · R_h^(4/3)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan A dan R_h aktual di stasiun x, bukan nilai kedalaman normalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat air mendekati bendungan dan melambat menjadi setengah V_n, S_f turun menjadi sekitar seperempat S_0 sehingga garis energi mendatar. Contoh: untuk n=0,013, V=1,0 m/s, R_h=0,8 m didapat S_f = (0,013²·1,0²)/0,8^(4/3) ≈ 0,000227. Latihan: hitung S_f bila V=1,5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat di zona separasi cepat.</p>
  <h4>Keterkaitan</h4><p>Masukan utama metode integrasi langkah Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai S_0 sebagai pengganti S_f dalam perhitungan GVF.</p>
  </details>
  <details>
  <summary><h3>D. Tanda asimtotik mendekati y_n, y_c, dan horizontal</h3></summary>
  <p><strong>Catatan:</strong> Membahas Tanda asimtotik mendekati y_n, y_c, dan horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi perilaku ujung kurva secara kualitatif tanpa melakukan satu angka pun.</p>
  <h4>Poin bahasan</h4><p>Saat y→y_n, S_f→S_0 sehingga dy/dx→0 (mendekati paralel dasar); saat y→y_c, Fr→1 sehingga dy/dx→inf. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>y→y_n: asimtotik garis normal; y→y_c: memotong garis kritis secara tegak lurus (tanda zona RVF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan selalu garis y_n dan y_c sebagai panduan batas sebelum membuat sketsa profil air.</p>
  <h4>Contoh &amp; latihan</h4><p>Sketsa profil M2 yang mendekati terjunan bebas berbelok turun tajam ke arah y_c. Jelaskan mengapa bentuk fisik sebenarnya tidak benar-benar 90° vertikal.</p>
  <h4>Batas Cakupan</h4><p>Teori gagal sangat dekat dengan titik singular Fr=1.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk verifikasi visual hasil software.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva GVF memotong garis y_n secara melintang.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh perubahan kekasaran dan debit terhadap profil</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengaruh perubahan kekasaran dan debit terhadap profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pergeseran garis y_n dan y_c ketika parameter saluran berubah di suatu seksi.</p>
  <h4>Poin bahasan</h4><p>Kenaikan n menaikkan y_n namun tidak mengubah y_c; perubahan Q menggeser kedua garis. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Garis y_n naik sebanding n^(3/5) (saluran lebar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang y_n dan y_c tiap kali melintasi perubahan material atau kemiringan saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran landai beton beralih ke saluran tanah berumput di hilir membuat y_n melonjak sehingga memicu pembendungan M1 ke belakang ke arah saluran beton. Jelaskan polanya.</p>
  <h4>Batas Cakupan</h4><p>Transisi mendadak tetap ditangani lewat energi lokal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis y_c ikut berpindah saat saluran menjadi lebih kotor.</p>
  </details>
  <details>
  <summary><h3>F. Hubungan kurva energi dan gaya spesifik pada transisi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Hubungan kurva energi dan gaya spesifik pada transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapan kekekalan E vs kekekalan F_s digunakan dalam satu soal terpadu.</p>
  <h4>Poin bahasan</h4><p>Gunakan energi untuk ambang/penyempitan halus; gunakan momentum untuk pintu/lompatan. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>E_1 = E_2 (tanpa rugi pusaran) vs F_s1 = F_s2 (gaya eksternal nol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dulu apakah ada kehilangan energi besar sebelum memilih persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transisi pintu menuju kolam olak, pakai energi melewati pintu lalu momentum melewati lompatan. Urutkan persamaan keduanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi penuh saat keduanya bercampur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu persamaan sama untuk kedua fenomena berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Klasifikasi Profil Muka Air (M, S, C, H, A)</h2></summary>
<p><strong>Catatan:</strong> Mengenal seluruh kelas profil GVF utama untuk memetakan perilaku sungai dan kanal.</p>
  <details>
  <summary><h3>A. Lima kelas kemiringan dasar saluran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Lima kelas kemiringan dasar saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan saluran menjadi Mild, Steep, Critical, Horizontal, dan Adverse.</p>
  <h4>Poin bahasan</h4><p>Perbandingan posisi relatif antara y_n dan y_c menentukan kelas kemiringan dasar. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>M: S_0 kurang dari  S_c (y_n di atas y_c); S: S_0 lebih dari  S_c (y_n kurang dari  y_c); C: S_0 = S_c; H: S_0 = 0; A: S_0 kurang dari  0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung y_n dan y_c terlebih dahulu untuk menentukan apakah saluran masuk kelas M atau S.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal beton b=3 m, Q=6 m³/s, n=0,013 memiliki y_c=0,74 m; jika S_0=0,0005 memberi y_n≈1,43 m (A=4,29 m², R_h=0,732 m, Q≈6,00 m³/s) (di atas y_c), ia adalah saluran Mild (M). Tentukan kelas jika S_0=0,01.</p>
  <h4>Batas Cakupan</h4><p>Kelas H dan A tidak memiliki kedalaman normal berhingga.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 13B dan 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengklasifikasikan saluran sebagai Steep hanya dari sudut mata tanpa membandingkan S_0 terhadap S_c.</p>
  </details>
  <details>
  <summary><h3>B. Profil tipe Mild: M1, M2, dan M3</h3></summary>
  <p><strong>Catatan:</strong> Membahas Profil tipe Mild: M1, M2, dan M3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga kurva paling umum di kanal irigasi, sungai, dan saluran pabrik landai.</p>
  <h4>Poin bahasan</h4><p>Zona 1 (y di atas y_n di atas y_c), Zona 2 (y_n lebih dari  y di atas y_c), Zona 3 (y kurang dari  y_c kurang dari  y_n). (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>M1: dy/dx lebih dari  0 (pembendungan bendung); M2: dy/dx kurang dari  0 (menuju terjunan bebas); M3: dy/dx lebih dari  0 (keluar bawah pintu air).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati contoh fisik masing-masing agar langsung mengenali arah perhitungan hulu atau hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Di belakang bendung sungai datar terbentuk profil M1 yang memanjang berkilometer; di bawah pintu sorong menuju sungai landai terbentuk profil M3 superkritis yang sering berujung pada lompatan hidraulik. Jelaskan arah hitungan tiap kurva.</p>
  <h4>Batas Cakupan</h4><p>Profil M1 sangat panjang pada kemiringan sangat datar.</p>
  <h4>Keterkaitan</h4><p>Sering ditemui dalam studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghitung profil M3 dari ujung hilir mundur ke hulu.</p>
  </details>
  <details>
  <summary><h3>C. Profil tipe Steep: S1, S2, dan S3</h3></summary>
  <p><strong>Catatan:</strong> Membahas Profil tipe Steep: S1, S2, dan S3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kurva muka air pada pelimpah bendungan dan saluran pembuang curam.</p>
  <h4>Poin bahasan</h4><p>Zona 1 (y di atas y_c di atas y_n), Zona 2 (y_c lebih dari  y di atas y_n), Zona 3 (y kurang dari  y_n kurang dari  y_c). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>S1: dy/dx lebih dari  0 (bendung di saluran curam); S2: dy/dx kurang dari  0 (transisi dari kritis ke normal); S3: dy/dx lebih dari  0 (di bawah pintu sorong curam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi posisi aliran masuk dari waduk menuju saluran curam untuk membentuk kurva S2.</p>
  <h4>Contoh &amp; latihan</h4><p>Air yang melimpah dari waduk ke saluran curam melewati y_c lalu meluncur makin dangkal mengikuti kurva S2 mendekati garis y_n. Sebutkan titik kontrol utamanya.</p>
  <h4>Batas Cakupan</h4><p>Kecepatan sangat tinggi di S2/S3 memicu aerasi udara alami (tidak dihitung di sini).</p>
  <h4>Keterkaitan</h4><p>Pasangan dari profil Mild pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kurva S2 naik menjauhi y_n.</p>
  </details>
  <details>
  <summary><h3>D. Profil tipe Critical, Horizontal, dan Adverse</h3></summary>
  <p><strong>Catatan:</strong> Membahas Profil tipe Critical, Horizontal, dan Adverse.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kurva khusus C, H (datar sempurna), dan A (menanjak melawan gravitasi).</p>
  <h4>Poin bahasan</h4><p>Saluran datar (H) dan menanjak (A) hanya memiliki dua zona kurva karena y_n tak berhingga. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>H2, H3 dan A2, A3 selalu kehilangan energi melawan gesekan sehingga aliran tak mungkin seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva H2 untuk menganalisis aliran di kolam mendatar pendek dan H3 di belakang pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran datar S_0=0 sepanjang 30 m menuju terjunan bebas memiliki kurva H2 yang terus menurun hingga mencapai kedalaman kritis y_c di bibir jatuh. Sebutkan penyebab H1 tidak ada.</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan pada jarak pendek bangunan air.</p>
  <h4>Keterkaitan</h4><p>Melengkapi 12 kemungkinan kurva GVF klasik.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung y_n dengan rumus Manning pada saluran datar S_0=0.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi perubahan kemiringan dan sketsa penuh</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kombinasi perubahan kemiringan dan sketsa penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai beberapa kurva GVF secara berkesinambungan dari hulu ke hilir melintasi pergantian saluran.</p>
  <h4>Poin bahasan</h4><p>Aturan emas: aliran subkritis dihitung dari hilir ke hulu; superkritis dari hulu ke hilir. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan Mild-ke-Steep melintasi titik kritis tepat di tekukan batas; Steep-ke-Mild sering memicu lompatan hidraulik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap titik kontrol (y_c, pintu air, bendung) terlebih dahulu lalu tarik profil ke arah yang benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perubahan M menuju S, profil berubah dari M2 (turun menuju y_c di tekukan) menjadi S2 (turun menuju y_n saluran curam). Gambar sketsa kedua kurva menyambung.</p>
  <h4>Batas Cakupan</h4><p>Lokasi tepat lompatan pada transisi S ke M ditentukan oleh gaya spesifik Bab 15.</p>
  <h4>Keterkaitan</h4><p>Ringkasan sintesis Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggambar perpindahan langsung dari superkritis ke subkritis secara mulus tanpa lompatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Metode Numerik Perhitungan Profil Muka Air</h2></summary>
<p><strong>Catatan:</strong> Menghitung panjang kurva dan kedalaman titik demi titik menggunakan langkah numerik sederhana.</p>
  <details>
  <summary><h3>A. Direct Step Method untuk saluran prismatik</h3></summary>
  <p><strong>Catatan:</strong> Membahas Direct Step Method untuk saluran prismatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak Δx di antara dua kedalaman yang dipilih secara eksplisit tanpa iterasi.</p>
  <h4>Poin bahasan</h4><p>Sangat efisien dan mudah diterapkan pada lembar hitung bagi saluran seragam berbentuk tetap. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Δx = (E_2 - E_1) / (S_0 - S_f,avg); dengan S_f,avg = 0,5 · (S_f1 + S_f2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rentang langkah Δy kecil (misal 5% hingga 10% total perubahan) agar nilai rata-rata S_f akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada profil M1 dari y_1=2,0 m ke y_2=1,8 m dengan E_1=2,05 m, E_2=1,87 m, S_0=0,0005, S_f,avg=0,00025: Δx = (-0,18)/(0,00025) = -720 m (ke arah hulu!). Cek tanda negatifnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk saluran prismatik yang luas penampangnya tetap.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perhitungan panjang pembendungan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai langkah Δy terlalu besar hingga meloncati batas y_n.</p>
  </details>
  <details>
  <summary><h3>B. Standard Step Method untuk saluran alami</h3></summary>
  <p><strong>Catatan:</strong> Membahas Standard Step Method untuk saluran alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari kedalaman y di stasiun jarak x yang sudah ditetapkan di lapangan (peta topografi).</p>
  <h4>Poin bahasan</h4><p>Digunakan luas oleh insinyur sungai dan perangkat lunak HEC-RAS karena jarak stasiun tidak bisa dipilih bebas. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>H_2 = H_1 + h_f + h_local (di mana H = z + y + alpha·V²/(2g)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tebak y_2 di stasiun tujuan, hitung H_2 dari geometri dan energi gesek, ulangi hingga neraca energi seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun sungai dipasang tiap Δx = 100 m; bila tebakan y_2 memberi H_2 terlalu besar, naikkan atau turunkan y_2 sesuai rezim. Sebutkan kelebihan utamanya atas Direct Step.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan data geometri penampang di tiap stasiun.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori dengan praktik pemodelan sungai.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai Direct Step pada sungai yang lebarnya berubah di setiap stasiun.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi Euler dan Runge-Kutta orde 4 sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membahas Integrasi Euler dan Runge-Kutta orde 4 sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ODE dy/dx = (S_0 - S_f)/(1 - Fr²) langsung dengan skrip Python kecil.</p>
  <h4>Poin bahasan</h4><p>RK4 memberi akurasi jauh lebih tinggi dibanding Euler eksplisit pada ukuran langkah yang sama. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>y_{i+1} = y_i + (h/6)(k_1 + 2k_2 + 2k_3 + k_4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arah langkah h bertanda negatif saat menelusuri subkritis ke hulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan langkah h = -10 m pada kode RK4 sepanjang 500 m hanya butuh 50 iterasi dan menyamai solusi analitik dengan galat milimeter. Sebutkan 2 syarat berhenti iterasi.</p>
  <h4>Batas Cakupan</h4><p>Tetap hati-hati agar tidak melintasi singularitas Fr = 1.</p>
  <h4>Keterkaitan</h4><p>Opsi modern untuk mengotomasi tugas Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan integrasi menuju hulu pada aliran superkritis sehingga galat meledak.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan ukuran langkah dan kontrol konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemilihan ukuran langkah dan kontrol konvergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil profil muka air tidak berubah signifikan saat langkah diperkecil.</p>
  <h4>Poin bahasan</h4><p>Selalu uji separuh ukuran langkah (grid refinement check) pada satu profil representatif. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi tercapai bila selisih panjang total saat Δy dibagi 2 kurang dari 1%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhalus ukuran langkah terutama di daerah dekat titik kritis di mana kelengkungan kurva curam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Δy=0,2 m memberi panjang 420 m dan Δy=0,1 m memberi 455 m, perhalus lagi ke 0,05 m hingga angka stabil. Jelaskan penyebab galat terbesar dekat y_c.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi data kekasaran n lapangan.</p>
  <h4>Keterkaitan</h4><p>Menutup prinsip numerik Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka jarak sampai 4 digit di belakang koma dari 1 langkah kasar.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan arah integrasi dan efek batas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kesalahan arah integrasi dan efek batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis hasil numerik aneh akibat salah menentukan awal stasiun perhitungan.</p>
  <h4>Poin bahasan</h4><p>Bila profil dihitung berlawanan arah kontrol fisik, gangguan kecil langsung mengembang tak terkendali. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Subkritis: mulai di hilir (Δx kurang dari  0); Superkritis: mulai di hulu (Δx lebih dari  0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kembali tanda dy/dx dan posisi relatif y_1 terhadap y_n, y_c sebelum menjalankan iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Direct Step memberi nilai Δx bertanda berlawanan dengan arah yang diketahui secara fisik, periksa apakah titik mulai melewati y_n secara keliru. Daftar 2 tanda arah perhitungan salah.</p>
  <h4>Batas Cakupan</h4><p>Catatan diagnostik cepat untuk pemakai spreadsheet.</p>
  <h4>Keterkaitan</h4><p>Pelengkap keamanan Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Memulai profil M1 dari ujung hulu alih-alih bibir bendung hilir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Lompatan Hidraulik (Hydraulic Jump)</h2></summary>
<p><strong>Catatan:</strong> Menganalisis transisi cepat tak terbalikkan dari aliran superkritis ke subkritis beserta peredaman energinya.</p>
  <details>
  <summary><h3>A. Fisika lompatan dan mengapa energi tidak kekal</h3></summary>
  <p><strong>Catatan:</strong> Membahas Fisika lompatan dan mengapa energi tidak kekal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran pusaran turbulen ekstrem yang membuang energi mekanik menjadi panas.</p>
  <h4>Poin bahasan</h4><p>Lompatan hidraulik termasuk aliran berubah cepat (RVF) sehingga momentum (bukan energi) yang kekal. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan momentum: F_s1 = F_s2 (gaya spesifik konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan persamaan momentum untuk mencari kedalaman sesudah lompatan y_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Energi tidak hilang akibat gesekan dinding pendek melainkan akibat pencampuran pusaran roller turbulen yang hebat. Jelaskan mengapa ini justru bermanfaat di kaki bendungan.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan dasar pendek di sepanjang panjang lompatan.</p>
  <h4>Keterkaitan</h4><p>Dasar rumus Belanger Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kekekalan energi E_1 = E_2 untuk menghitung y_2.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Belanger kedalaman konjugat (sequent depths)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Persamaan Belanger kedalaman konjugat (sequent depths).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kedalaman sesudah dan sebelum lompatan pada saluran persegi horizontal.</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung antara rasio y_2/y_1 dengan bilangan Froude datang Fr_1. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>y_2 / y_1 = 0,5 · [ akar(1 + 8 · Fr_1²) - 1 ].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan Fr_1 lebih dari  1 sebelum memakai persamaan Belanger.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran superkritis y_1=0,3 m, V_1=6 m/s memiliki Fr_1 = 6/akar(9,81×0,3) = 3,50. Maka y_2/y_1 = 0,5·(akar(1+98)-1) = 4,47, sehingga y_2 = 1,34 m! Hitung V_2 dan Fr_2.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk saluran persegi datar horizontal.</p>
  <h4>Keterkaitan</h4><p>Digunakan di studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kedalaman konjugat y_2 dengan kedalaman alternatif Bab 5C.</p>
  </details>
  <details>
  <summary><h3>C. Kehilangan energi dan efisiensi peredam</h3></summary>
  <p><strong>Catatan:</strong> Membahas Kehilangan energi dan efisiensi peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seberapa besar daya mekanik yang berhasil diredam oleh lompatan hidraulik.</p>
  <h4>Poin bahasan</h4><p>Semakin tinggi Fr_1, semakin besar persentase energi yang berubah menjadi turbulensi panas. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Δh_L = (y_2 - y_1)³ / (4 · y_1 · y_2); Daya hilang P_loss = gamma · Q · Δh_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi fraksi rugi Δh_L / E_1 untuk menilai efektivitas kolam olak (stilling basin).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh y_1=0,3 m dan y_2=1,34 m, Δh_L = (1,04)³/(4×0,3×1,34) ≈ 0,699 m! Bandingkan dengan E_1 = 0,3 + 1,835 = 2,135 m (32,7% energi hilang!).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk saluran persegi datar.</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi keselamatan kaki pelimpah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kehilangan energi selalu kecil dan bisa diabaikan.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi bentuk lompatan berdasarkan Fr_1</h3></summary>
  <p><strong>Catatan:</strong> Membahas Klasifikasi bentuk lompatan berdasarkan Fr_1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal lima jenis visual lompatan mulai dari beriak halus hingga sangat kuat berpusaran.</p>
  <h4>Poin bahasan</h4><p>USBR membagi lompatan untuk membantu perancangan lantai beton kolam olak. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Fr 1-1,7: undular; 1,7-2,5: lemah; 2,5-4,5: berosilasi; 4,5-9,0: mantap (steady); lebih dari  9,0: kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari rentang berosilasi 2,5-4,5 pada struktur sensitif erosi karena gelombang menjalar jauh ke hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolam olak bendungan besar idealnya bekerja pada rentang mantap Fr_1 = 4,5 hingga 9,0 di mana efisiensi peredaman mencapai 45% hingga 70%. Sebutkan risiko gelombang pada lompatan berosilasi.</p>
  <h4>Batas Cakupan</h4><p>Desain balok penghalang beton (baffle blocks) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Panduan praktis keselamatan struktur Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merancang bangunan peredam dengan mengabaikan rentang osilasi Fr_1.</p>
  </details>
  <details>
  <summary><h3>E. Panjang lompatan dan fungsi kolam olak</h3></summary>
  <p><strong>Catatan:</strong> Membahas Panjang lompatan dan fungsi kolam olak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir panjang lantai beton tahan erosi agar pusaran lompatan selesai di dalam kolam.</p>
  <h4>Poin bahasan</h4><p>Lompatan tidak berlangsung di satu titik nol melainkan memerlukan panjang beberapa kali y_2. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi kasar panjang lompatan steady: L_j ≈ 5 hingga 6 · y_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tinggi air hilir (tailwater) cocok dengan y_2 agar lompatan tidak hanyut ke hilir atau tenggelam penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika y_2 = 1,34 m, panjang kolam pelindung minimum sekitar 7 hingga 8 m. Jelaskan gejala 'sweep-out' jika tailwater lebih rendah dari y_2.</p>
  <h4>Batas Cakupan</h4><p>Pengujian model fisik tetap lazim untuk bendungan besar.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian lompatan hidraulik.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dasar tanah tak berlapis tepat di hilir kaki pintu sorong.</p>
  </details>
  <details>
  <summary><h3>F. Posisi tepat lompatan akibat perubahan S ke M</h3></summary>
  <p><strong>Catatan:</strong> Membahas Posisi tepat lompatan akibat perubahan S ke M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah lompatan terbentuk di saluran curam atau terdorong masuk ke saluran landai.</p>
  <h4>Poin bahasan</h4><p>Bandingkan gaya spesifik F_s dari ujung S terhadap F_s kedalaman normal y_n di saluran M. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>F_s,hil lebih dari  F_s,hulu mendorong lompatan ke hulu (S1); sebaliknya terdorong ke hilir (M3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua nilai F_s menggunakan y_n masing-masing saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila y_n saluran landai lebih tinggi dari y_2 lompatan, lompatan tenggelam mundur ke kaki saluran curam. Cek kedua arah perhitungan profilnya.</p>
  <h4>Batas Cakupan</h4><p>Lokasi presisi memerlukan Direct Step singkat.</p>
  <h4>Keterkaitan</h4><p>Sintesis lanjutan Bab 13E dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lompatan selalu duduk tepat di garis sambungan kemiringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pintu Air dan Pengukuran Debit Dasar</h2></summary>
<p><strong>Catatan:</strong> Menerapkan energi dan momentum pada pintu sorong, ambang tajam, dan venturi flume.</p>
  <details>
  <summary><h3>A. Pintu sorong (sluice gate) dan koefisien kontraksi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pintu sorong (sluice gate) dan koefisien kontraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung debit aliran yang menyembur di bawah pintu gerbang vertikal.</p>
  <h4>Poin bahasan</h4><p>Semburan fluida menyempit hingga titik vena contracta dengan koefisien C_c ≈ 0,61. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = C_d · b · a · akar(2 · g · y_1); dengan a bukaan pintu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah pintu mengalir bebas (free flow) atau terendam oleh muka air hilir (submerged).</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu b=2 m terbuka a=0,3 m menahan hulu y_1=2,0 m dengan C_d≈0,58: Q = 0,58·2·0,3·akar(19,62·2) ≈ 2,18 m³/s. Hitung kecepatan semburan V_2 jika y_2 = 0,61·0,3 = 0,183 m.</p>
  <h4>Batas Cakupan</h4><p>Koefisien C_d turun bila aliran hilir merendam bukaan pintu.</p>
  <h4>Keterkaitan</h4><p>Pemicu klasik profil M3 dan lompatan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai luas bukaan penuh b·a tanpa faktor kontraksi C_c atau C_d.</p>
  </details>
  <details>
  <summary><h3>B. Ambang tajam persegi (sharp-crested weir)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ambang tajam persegi (sharp-crested weir).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur debit saluran kecil memakai hubungan tinggi muka air hulu H di atas mercu.</p>
  <h4>Poin bahasan</h4><p>Bila air melimpah bebas dengan ruang udara bawah (aerated nappe), Q hanya fungsi H. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = (2/3) · C_d · b · akar(2g) · H^(3/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan titik ukur H berada cukup jauh ke hulu (sekitar 3H-4H) agar bebas lengkungan jatuh muka air.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambang lebar b=1,5 m dengan H=0,25 m dan C_d=0,62 mengalirkan Q = 0,667·0,62·1,5·4,429·0,125 ≈ 0,344 m³/s. Hitung kenaikan debit bila H naik menjadi 0,35 m.</p>
  <h4>Batas Cakupan</h4><p>Wajib menyediakan ventilasi udara di bawah tirai air.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dari kontrol titik kritis.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tinggi H tepat di atas bibir ambang yang sedang melengkung turun.</p>
  </details>
  <details>
  <summary><h3>C. Ambang segitiga V-notch untuk debit sangat kecil</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ambang segitiga V-notch untuk debit sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan kepekaan pengukuran pada variasi debit rendah melalui penampang meruncing.</p>
  <h4>Poin bahasan</h4><p>Pangkat 5/2 membuat perubahan kecil debit terbaca sebagai kenaikan H yang cukup besar. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = (8/15) · C_d · tan(theta/2) · akar(2g) · H^(5/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sudut puncak paling umum adalah 90° (tan 45° = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V-notch 90° (C_d=0,58) dan H=0,15 m, Q ≈ 0,0119 m³/s (11,9 L/s). Hitung debit saat H=0,20 m.</p>
  <h4>Batas Cakupan</h4><p>Kurang cocok untuk aliran penuh sampah atau debit sangat besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi geometri segitiga Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi sudut penuh 90° menjadi setengah sudut 45°.</p>
  </details>
  <details>
  <summary><h3>D. Ambang lebar (broad-crested weir)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Ambang lebar (broad-crested weir).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis struktur beton tebal tempat aliran mencapai kedalaman kritis sejajar di atas mercu.</p>
  <h4>Poin bahasan</h4><p>Tahan aus terhadap benda hanyut dan lebih mudah dikonstruksi di kanal pabrik. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q_ideal = b · akar(g) · (2/3 · H)^(3/2) ≈ 1,705 · b · H^(3/2) (SI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan faktor C_d (~0,90-0,95) untuk memperhitungkan gesekan permukaan mercu.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambang lebar b=2 m dengan H=0,4 m mengalirkan Q ≈ 1,705·2·0,253 ≈ 0,86 m³/s (ideal). Bandingkan dengan C_d=0,92.</p>
  <h4>Batas Cakupan</h4><p>Panjang mercu wajib cukup untuk membentuk garis arus paralel tanpa menjadi terlalu panjang.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung E_min = 1,5·y_c Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus ambang tajam pada mercu datar lebar.</p>
  </details>
  <details>
  <summary><h3>E. Saluran ukur Venturi/Parshall sekilas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Saluran ukur Venturi/Parshall sekilas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur debit secara akurat di saluran yang membawa lumpur tanpa menciptakan bendungan penghalang.</p>
  <h4>Poin bahasan</h4><p>Penyempitan lebar terkalibrasi memaksa transisi aliran kritis dengan kehilangan tinggi sangat kecil. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = K · H_a^u (konstanta empiris tergantung lebar tenggorokan W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih ukuran standar Parshall agar langsung memakai tabel kalibrasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran Parshall ideal bagi instalasi pengolahan air limbah karena tidak punya sudut mati tempat endapan menumpuk. Sebutkan dua kelebihannya dibanding ambang tajam.</p>
  <h4>Batas Cakupan</h4><p>Detail dimensi standar Parshall penuh mengacu pada dokumen ISO/ASTM.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 pengukuran debit.</p>
  <h4>Kesalahan umum</h4><p>Mengukur H di tengah tenggorokan alih-alih titik ukur standar hulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Transisi Geometri dan Kehilangan Energi Praktis</h2></summary>
<p><strong>Catatan:</strong> Menangani belokan saluran, perbedaan kekasaran dinding, dan perubahan tampang non-ideal.</p>
  <details>
  <summary><h3>A. Aliran di belokan saluran (superelevation)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran di belokan saluran (superelevation).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan muka air di sisi luar tikungan akibat gaya sentrifugal.</p>
  <h4>Poin bahasan</h4><p>Tekanan tinggi sisi luar mendorong arus sekunder spiral yang mempercepat erosi tebing luar. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Δy_superelev ≈ (V² · b) / (g · R_c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan setengah dari Δy_superelev sebagai tinggi jagaan tambahan pada dinding luar tikungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal lebar b=4 m dengan V=2 m/s berbelok pada jari-jari pusat R_c=15 m: Δy ≈ 16/(9,81×15) ≈ 0,109 m. Hitung jika kecepatan naik menjadi 3,5 m/s.</p>
  <h4>Batas Cakupan</h4><p>Untuk aliran superkritis, belokan memicu gelombang kejut miring (cross waves).</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain dinding aman Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Membangun dinding luar tikungan sama tinggi dengan bagian lurus.</p>
  </details>
  <details>
  <summary><h3>B. Aliran di bawah jembatan dan pilar penyangga</h3></summary>
  <p><strong>Catatan:</strong> Membahas Aliran di bawah jembatan dan pilar penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi penyempitan efektif akibat tiang jembatan terhadap risiko kenaikan banjir hulu.</p>
  <h4>Poin bahasan</h4><p>Pilar menghalangi luas basah dan memicu rugi energi turbulen serta gerusan lokal. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar efektif b_eff = b_total - Σ w_pilar - efek kontraksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi choking memakai prosedur Bab 11B dan 11C pada lebar b_eff.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pilar masing-masing selebar 0,5 m di kanal 10 m menyisakan b_eff ≤ 8,5 m. Jelaskan manfaat menajamkan ujung depan pilar menjadi bentuk aerodinamis.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kedalaman gerusan tanah lokal pilar berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh pilar terhadap kenaikan muka air hulu.</p>
  </details>
  <details>
  <summary><h3>C. Gorong-gorong masuk terendam sekilas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Gorong-gorong masuk terendam sekilas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aliran keluar terbuka dengan pintu masuk terendam mirip lubang orifice.</p>
  <h4>Poin bahasan</h4><p>Saat muka air hulu melewati 1,2-1,5 D, gorong-gorong mulai bekerja sebagai aliran tertekan/orifice. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Q_orifice = C_d · A_pipe · akar(2 · g · h_head).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas headwater maksimum sebelum air melintasi permukaan jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Meluapnya jalan di atas gorong-gorong sering terjadi karena desain hanya memakai Manning terbuka saat air sudah merendam mulut masuk. Sebutkan parameter penentunya.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap inlet vs outlet control mengacu ke panduan drainase jalan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batasan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Manning pipa sebagian penuh ketika mulut masuk sudah terendam jauh.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan sedimen dan desain self-cleansing</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keseimbangan sedimen dan desain self-cleansing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga saluran pembawa partikel tetap bersih tanpa pengerukan berlebih.</p>
  <h4>Poin bahasan</h4><p>Kriteria tegangan geser kritis dasar (Shields) melengkapi batas kecepatan minimum. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>tau_0 = gamma · R_h · S_0 ≥ tau_critical_sediment.</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan kemiringan dasar secara hati-hati bila saluran sering mengalami pengendapan pasir.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran dengan pasir halus umumnya membutuhkan tau_0 minimal sekitar 1 hingga 2 Pa agar butiran ikut terbawa aliran. Cek tau_0 dari data Bab 1B.</p>
  <h4>Batas Cakupan</h4><p>Transpor sedimen penuh (bed-load/suspended) berada pada hidrologi sungai lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1B dan Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peningkatan diameter saluran selalu aman tanpa memeriksa kecepatan debit rendah.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran kecepatan lapangan dengan current meter</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pengukuran kecepatan lapangan dengan current meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur debit aktual kanal menggunakan metode pembagian pias (area-velocity).</p>
  <h4>Poin bahasan</h4><p>Kecepatan diukur pada kedalaman 0,6y (dangkal) atau rata-rata 0,2y dan 0,8y (dalam). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = Σ (v_mean,i · w_i · y_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi lebar sungai/kanal minimal menjadi 10 hingga 20 pias agar distribusi kecepatan tertangkap baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kedalaman 1,2 m, pengukuran pada 0,24 m dan 0,96 m di bawah muka air dirata-ratakan untuk mewakili kecepatan kolom tersebut. Mengapa 0,6y dipilih sebagai pendekatan tunggal?</p>
  <h4>Batas Cakupan</h4><p>Alat akustik ADCP modern hanya disinggung sebagai opsi.</p>
  <h4>Keterkaitan</h4><p>Verifikasi lapangan hasil teori Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kecepatan hanya di tepat tengah permukaan air lalu mengalikannya dengan luas penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengantar Analisis Aliran Tak Tunak dan Gelombang</h2></summary>
<p><strong>Catatan:</strong> Memberikan gambaran singkat tentang gelombang translasi kecil dan penutupan pintu mendadak.</p>
  <details>
  <summary><h3>A. Cepat rambat gelombang lonjakan kecil (surge)</h3></summary>
  <p><strong>Catatan:</strong> Membahas Cepat rambat gelombang lonjakan kecil (surge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan gerak perubahan muka air mendadak saat pintu ditutup atau dibuka.</p>
  <h4>Poin bahasan</h4><p>Transformasi koordinat bergerak dengan kecepatan c membuat aliran menjadi tunak relatif. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>c = akar(g · y_1) · akar[0,5·(y_2/y_1)·(y_2/y_1 + 1)] (mendekati akar(g·y_1) saat Δy kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan arah gerak relatif gelombang terhadap aliran awal V_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Gelombang naik setinggi Δy=0,2 m di kanal tenang dalam y_1=1,5 m merambat sedikit lebih cepat daripada c_0 = 3,84 m/s. Hitung rasionya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan keruntuhan bendungan (dam-break) penuh.</p>
  <h4>Keterkaitan</h4><p>Perluasan dari Bab 4A dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai akar(g·y) untuk gelombang lonjakan sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Banjir sesaat akibat perubahan debit mendadak</h3></summary>
  <p><strong>Catatan:</strong> Membahas Banjir sesaat akibat perubahan debit mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep atenuasi dan pergerakan puncak gelombang banjir di kanal panjang.</p>
  <h4>Poin bahasan</h4><p>Di saluran panjang, gesekan melandaikan puncak gelombang saat menjalar ke hilir. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan lokal dv/dt tidak lagi nol sehingga persamaan Saint-Venant menggantikan Manning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor keamanan ruang jagaan bila saluran menerima buangan pompa on-off besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyalakan pompa 2 m³/s tiba-tiba ke kanal sempit memicu gelombang depan yang berpotensi meluap lokal sebelum terdistribusi merata. Sebutkan cara menghaluskannya.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian numerik Saint-Venant penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan buku.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh panjang kanal seketika terisi merata saat pompa baru menyala.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan analisis 1D dibanding CFD permukaan bebas</h3></summary>
  <p><strong>Catatan:</strong> Membahas Keterbatasan analisis 1D dibanding CFD permukaan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan kasus saluran terbuka memerlukan pemodelan Volume of Fluid (VOF) 3D.</p>
  <h4>Poin bahasan</h4><p>Turbulensi 3D kuat, pusaran sudut tajam, dan pencampuran udara-air melampaui kemampuan 1D. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Tetap jalankan analisis 1D Manning/Belanger terlebih dahulu sebagai verifikasi cepat model 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan simulasi 3D hanya untuk struktur lokal kompleks setelah dimensi global ditetapkan 1D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelimpah bendungan bertingkat, model 1D menentukan panjang dan tinggi dinding awal, lalu CFD VOF memeriksa aliran lintas sudutnya. Berikan satu contoh lain.</p>
  <h4>Batas Cakupan</h4><p>Detail metode VOF dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka simulasi CFD 3D mahal untuk kanal lurus sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Pencatatan data tinggi muka air otomatis</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pencatatan data tinggi muka air otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sensor ultrasonik atau tekanan dasar dengan kurva rating Q(y) lapangan.</p>
  <h4>Poin bahasan</h4><p>Sensor tingkat air kontinu yang dikalibrasi menjadi debit real-time lewat hubungan Q-y. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Q = a · (y - y_0)^b (kurva rating lokal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran debit ulang secara berkala karena erosi atau sedimentasi menggeser kurva rating.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor level ultrasonik di atas ambang V-notch memungkinkan pencatatan debit otomatis harian ke sistem SCADA pabrik. Sebutkan satu sumber noise pengukuran permukaan air.</p>
  <h4>Batas Cakupan</h4><p>Integrasi elektronik sensor dibahas di Buku 61/65.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu kurva rating berlaku abadi meski dasar kanal berubah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pemodelan saluran terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membahas Daftar periksa pemodelan saluran terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum langkah audit cepat agar tidak melewatkan uji rezim, freeboard, maupun kecepatan izin.</p>
  <h4>Poin bahasan</h4><p>Lima cek wajib: (1) rezim Fr, (2) Q dan n konservatif, (3) batas V_min/V_max, (4) risiko choking, (5) freeboard aman. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau seluruh asumsi satuan SI (m, s, m³/s) sebelum menyerahkan desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa ini sebelum masuk ke studi kasus terpadu Bab 19.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan 5 menit menangkap kesalahan umum memakai R_h di rumus Fr atau melupakan freeboard di tikungan. Daftar ulang urutan periksanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan insinyur hidraulika bersertifikat pada bendungan besar.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung ke Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan ukuran saluran hanya berdasarkan satu angka Manning tanpa uji kritis dan erosi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu: Saluran Pendingin Pabrik</h2></summary>
<p><strong>Catatan:</strong> Merangkai desain saluran persegi beton, pengecekan rezim, profil M1, dan lompatan hidraulik dalam satu kasus nyata.</p>
  <details>
  <summary><h3>A. Spesifikasi debit, material, dan kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Membahas Spesifikasi debit, material, dan kemiringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan data awal saluran pembuangan air pendingin kondensor menuju sungai.</p>
  <h4>Poin bahasan</h4><p>Q=6 m³/s, beton (n=0,013), kemiringan S_0=0,0008, lebar dipilih b=3 m, suhu air 25 °C. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Target: hitung y_n, y_c, rezim, batas erosi, profil pembendungan, dan freeboard.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun semua data awal dalam tabel asumsi jelas sebelum memulai kalkulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Debit 6 m³/s dengan b=3 m memberi debit satuan q=2 m²/s. Semua langkah selanjutnya memakai q=2 m²/s secara konsisten. Verifikasi konversi jika Q ditulis 21.600 m³/jam.</p>
  <h4>Batas Cakupan</h4><p>Analisis perpindahan panas pendingin tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Memulai Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampur m³/jam dan m³/s dalam rumus Manning.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan y_n, y_c, dan klasifikasi saluran</h3></summary>
  <p><strong>Catatan:</strong> Membahas Perhitungan y_n, y_c, dan klasifikasi saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kedalaman normal, kedalaman kritis, dan kelas kemiringan saluran.</p>
  <h4>Poin bahasan</h4><p>Dari y_c=(q²/g)^(1/3) didapat y_c=0,742 m; dari Manning b=3 m didapat y_n≈1,20 m (di atas y_c). (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>V_n = 6/(3×1,20) = 1,67 m/s; Fr_n = 1,67/akar(9,81×1,20) = 0,486 (di bawah 1, subkritis!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas kecepatan: 0,7 di bawah 1,67 kurang dari  3,5 m/s sehingga aman dari endapan maupun gerusan beton.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena y_n di atas y_c (S_0 kurang dari  S_c), saluran masuk kelas Mild (M). Hitung juga tinggi energi spesifik normal E_n.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas kenaikan n ke 0,016 harus diuji.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6B, Bab 8B, dan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap saluran pasti superkritis karena V_n = 1,67 m/s terdengar cepat.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi bendung hilir dan panjang profil M1</h3></summary>
  <p><strong>Catatan:</strong> Membahas Evaluasi bendung hilir dan panjang profil M1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan muka air akibat bendung ukur di ujung hilir memakai Direct Step.</p>
  <h4>Poin bahasan</h4><p>Jika bendung menaikkan muka air di ujung hilir ke y=1,80 m (di atas y_n=1,20 m), terbentuk profil pembendungan M1 ke hulu. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan 2-3 langkah Direct Step mundur ke hulu hingga mendekati y=1,25 m (sekitar 4% di atas y_n=1,20 m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanggul saluran cukup tinggi sepanjang seluruh zona pembendungan M1.</p>
  <h4>Contoh &amp; latihan</h4><p>Muka air naik dari 1,20 m ke 1,80 m membutuhkan perpanjangan tanggul ratusan meter ke hulu; gunakan langkah Δy=-0,20 m untuk estimasi cepat panjang total.</p>
  <h4>Batas Cakupan</h4><p>Akurasi penuh dicapai bila memakai langkah kecil Δy=0,05 m.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 13B dan Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Membangun dinding ekstra tinggi hanya di dekat bendung lalu langsung menurunkannya 5 m di hulu.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan lompatan hidraulik di bawah pintu buang</h3></summary>
  <p><strong>Catatan:</strong> Membahas Pemeriksaan lompatan hidraulik di bawah pintu buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi jika sebuah pintu sorong menghasilkan aliran superkritis y_1=0,35 m masuk ke saluran ini.</p>
  <h4>Poin bahasan</h4><p>Cek Fr_1 = (2/0,35)/akar(9,81×0,35) = 3,08 (lebih dari  1); hitung kedalaman konjugat y_2 lewat Belanger. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>y_2 = 0,5·0,35·(akar(1 + 8×3,08²) - 1) ≈ 1,36 m; Δh_L = (1,01)³/(4×0,35×1,36) ≈ 0,54 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan y_2 (1,36 m) terhadap y_n (1,20 m) dan panjang kolam olak minimum 6×1,36 ≈ 8,2 m.</p>
  <h4>Contoh &amp; latihan</h4><p>Daya yang diredam oleh lompatan mencapai P_loss = 9810×6×0,54 ≈ 31,8 kW dalam ruang sepanjang ~8 m! Jelaskan mengapa lantai beton bertulang wajib dipasang di zona ini.</p>
  <h4>Batas Cakupan</h4><p>Fr_1=3,08 berada di rentang berosilasi sehingga butuh perhatian gelombang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 15B, 15C, dan 15E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebutuhan perkuatan kolam olak karena mengira debit 6 m³/s tergolong sedang.</p>
  </details>
  <details>
  <summary><h3>E. Dimensi final, freeboard, dan catatan rilis desain</h3></summary>
  <p><strong>Catatan:</strong> Membahas Dimensi final, freeboard, dan catatan rilis desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum ukuran konstruksi akhir saluran beserta margin keamanan banjir dan kekasaran kotor.</p>
  <h4>Poin bahasan</h4><p>Uji sensitivitas bila beton berlumut (n=0,016) yang menaikkan y_n menjadi sekitar 1,40 m (A=4,20 m², R_h=0,724 m, Q≈5,99 m³/s); tambah freeboard 0,40 m. (Chow, 1959)</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi final: lebar dasar b=3,0 m, tinggi dinding bersih H_wall = 2,20 m (aman di dekat bendung 1,80+0,40 m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ringkasan tabel akhir berisi seluruh nilai Q, y_n, y_c, V_n, Fr_n, n, S_0, dan catatan freeboard.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan dinding 2,20 m di zona pembendungan dan penyesuaian bertahap di hulu, saluran tahan terhadap luapan saat kondisi kotor sekalipun. Jelaskan satu rekomendasi perawatan tahunan.</p>
  <h4>Batas Cakupan</h4><p>Detail tulangan struktural beton mengacu pada Bidang 10 Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ukuran dinding pas pada y_n beton baru tanpa memperhitungkan penuaan permukaan maupun bendung hilir.</p>
  </details>
  <details>
  <summary><h3>F. Audit akhir konsistensi dimensi dan verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas Audit akhir konsistensi dimensi dan verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa ulang angka satuan SI dan kelengkapan rujukan seluruh studi kasus.</p>
  <h4>Poin bahasan</h4><p>Seluruh debit, kecepatan, energi, dan rugi daya harus konsisten dalam m, s, dan kg. (White &amp; Xue, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Cek silang: Q = V·A dan P_loss = gamma·Q·Δh_L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi perhitungan mandiri memakai lembar hitung sebelum menetapkan dimensi konstruksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengecekan balik dimensi langsung menangkap kesalahan lupa faktor 0,5 atau salah unit m³/jam. Sebutkan 3 item verifikasi wajib.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi sipil.</p>
  <h4>Keterkaitan</h4><p>Penutup penuh Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu kali hitungan kalkulator tanpa cek dimensi.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah telah diverifikasi keberadaannya dan dirujuk langsung pada subbab terkait.</p>
<ul>
  <li>Chow, V. T. (1959). <em>Open-Channel Hydraulics</em>. McGraw-Hill. ISBN 978-0-07-085906-7.</li>
  <li>White, F. M., &amp; Xue, H. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw-Hill Education. ISBN 978-1-260-25831-8.</li>
</ul>
</details>
