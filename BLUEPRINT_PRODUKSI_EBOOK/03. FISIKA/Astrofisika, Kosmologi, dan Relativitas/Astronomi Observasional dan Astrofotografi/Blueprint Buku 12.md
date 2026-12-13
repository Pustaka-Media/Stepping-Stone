<h1>Astrofotografi: Menangkap Langit dengan Kamera</h1>
<h2>Daftar Bab Buku 12</h2>
<p><strong>Batas Cakupan:</strong> Setup rig astrofotografi: mount khatulistiwa dan polar alignment; autoguiding; eksposur panjang dan fokus; panorama langit (mozaik); pengolahan dasar (stretching, stacking pengantar); bingkai untuk objek terang (M31, Orion Nebula); tips pemula dan perencanaan sesi lapangan. <strong>TIDAK</strong> membahas kamera dan sensor secara detail (milik Buku 11 (Astrofisika, Kosmologi, dan Relativitas)), <strong>TIDAK</strong> membahas optika teleskop dasar (milik Buku 10 (Astrofisika, Kosmologi, dan Relativitas)), <strong>TIDAK</strong> membahas spektroskopi (milik Buku 13 (Astrofisika, Kosmologi, dan Relativitas)), dan <strong>TIDAK</strong> membahas pengolahan data citra ilmiah tingkat lanjut dan katalog (milik Buku 15 (Astrofisika, Kosmologi, dan Relativitas)).</p>
<details>
<summary><h2>Bab 1: Peta Rig Astrofotografi dan Perencanaan Sesi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Keberhasilan sesi astrofotografi bergantung pada kesesuaian antara jenis rig, target langit, anggaran daya listrik, dan kendali embun sebelum eksposur pertama dimulai.</p>
<details>
<summary><h3>A. Klasifikasi Rig: Tripod Tetap, Star Tracker, dan Mount Khatulistiwa</h3></summary>
<p><strong>Catatan:</strong> Setiap kelas rig menentukan batas panjang fokus, durasi eksposur tunggal, dan tingkat portabilitas di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kapabilitas tripod tetap, star tracker satu-sumbu, dan mount khatulistiwa Jerman (GEM) untuk memilih rig sesuai target.</p>
<h4>Poin bahasan</h4><p>Tripod tetap mengandalkan eksposur singkat tanpa pelacakan. Star tracker mengkompensasi rotasi Bumi pada sumbu asensio rekta (RA) untuk lensa sudut lebar hingga telefoto pendek. Mount khatulistiwa bermotor ganda mendukung pemanduan aktif (autoguiding) dan teleskop berfokus panjang.</p>
<h4>Definisi &amp; notasi</h4><p>f: panjang fokus optik (mm); m<sub>maks</sub>: kapasitas muatan maksimum mount (kg); m<sub>rig</sub>: massa total kamera, optik, dan aksesori (kg); η<sub>beban</sub> = m<sub>rig</sub>/m<sub>maks</sub>: rasio beban kerja.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung massa total rig m<sub>rig</sub> = m<sub>kamera</sub> + m<sub>optik</sub> + m<sub>aksesori</sub>. 2) Untuk astrofotografi deep-sky yang stabil, jaga η<sub>beban</sub> ≤ 0,50–0,65 dari kapasitas visual pabrikan. 3) Cocokkan kelas rig dengan panjang fokus: tripod tetap (14–50 mm), star tracker (14–200 mm), dan GEM dengan autoguiding (200–1.500 mm).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah mount GEM memiliki kapasitas maksimum m<sub>maks</sub> = 12 kg. Jika teleskop 4,2 kg, kamera dan filter 1,1 kg, serta pemandu dan dovetail 0,9 kg, maka m<sub>rig</sub> = 6,2 kg dan η<sub>beban</sub> = 6,2/12 ≈ 0,517 (51,7%), masih masuk batas aman ≤ 65%. Latihan meniru: Hitung η<sub>beban</sub> jika mount berkapasitas 20 kg memikul rig seberat 11,4 kg. Latihan mengubah: Mengapa batas massa fotografi lebih ketat daripada batas pengamatan visual pada mount yang sama?</p>
<h4>Batas Cakupan</h4><p>Membahas arsitektur sistem dan pemilihan kelas rig astrofotografi, bukan perancangan mekanis roda gigi maupun fisika sensor kamera.</p>
<h4>Keterkaitan</h4><p>Menjadi peta awal sebelum membahas teknik tripod tetap pada Bab 2 serta mekanika star tracker dan GEM pada Bab 3.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 1, §§1.6–1.7; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Choosing and using a mount).</p>
</details>
<details>
<summary><h3>B. Perencanaan Target, Altitud, Meridian, dan Jendela Airmass</h3></summary>
<p><strong>Catatan:</strong> Pengambilan citra pada altitud tinggi meminimalkan ketebalan atmosfer, pembiasan, dan degradasi seeing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jendela waktu optimal pemotretan target berdasarkan altitud minimum, lintasan meridian, dan massa udara (airmass).</p>
<h4>Poin bahasan</h4><p>Cahaya bintang menempuh lintasan atmosfer lebih panjang saat target rendah di ufuk. Airmass meningkat tajam di bawah altitud 30°. Perencanaan sesi memaksimalkan jam integrasi saat target melintasi meridian lokal pada altitud tertinggi.</p>
<h4>Definisi &amp; notasi</h4><p>h: sudut altitud target di atas horizon (°); z = 90° − h: sudut zenit (°); X: massa udara relatif (airmass, X = 1 pada zenit); Δt<sub>sesi</sub>: durasi jendela pengamatan di atas altitud ambang (jam).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk h ≥ 20°, dekati airmass bidang-sejajar X ≈ 1 / cos(z) = 1 / sin(h). 2) Tentukan waktu terbit, kulminasi atas (meridian transit), dan terbenam target pada tanggal sesi. 3) Jadwalkan integrasi utama selama target berada pada h ≥ 30° (X ≤ 2,00).</p>
<h4>Contoh &amp; latihan</h4><p>Pada altitud h = 30°, z = 60°, sehingga X ≈ 1 / cos(60°) = 2,00. Jika target naik ke h = 60° saat kulminasi, z = 30° dan X ≈ 1 / cos(30°) ≈ 1,155, mengurangi ketebalan atmosfer yang dilalui sebesar (2,00 − 1,155)/2,00 ≈ 42,3%. Latihan meniru: Hitung perkiraan airmass untuk target pada altitud h = 45°. Latihan mengubah: Mengapa pemotretan di bawah h = 20° selain memperburuk ketajaman juga menyulitkan koreksi warna dan gradien?</p>
<h4>Batas Cakupan</h4><p>Mencakup perencanaan geometri pengamatan lapangan, bukan pemodelan ekstingsi fotometrik presisi (Buku 18 dari Buku 11/15).</p>
<h4>Keterkaitan</h4><p>Menentukan jadwal meridian flip pada Bab 3E dan urutan panel mosaik pada Bab 12C.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Site and Image Planning; Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
<details>
<summary><h3>C. Pemilihan Skala Medan (FOV) dan Framing Awal Objek</h3></summary>
<p><strong>Catatan:</strong> Kesesuaian ukuran sudut objek dengan bidang pandang sensor mencegah objek terpotong atau terlalu kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bidang pandang sudut (FOV) kamera-optik dan mengatur rotasi bingkai sebelum akuisisi.</p>
<h4>Poin bahasan</h4><p>Bidang pandang bergantung pada dimensi fisik sensor dan panjang fokus efektif. Objek luas seperti M31 membutuhkan medan beberapa derajat, sedangkan galaksi kecil memerlukan panjang fokus lebih tinggi. Rotasi kamera menyelaraskan sumbu panjang objek dengan sisi sensor.</p>
<h4>Definisi &amp; notasi</h4><p>W<sub>s</sub>, H<sub>s</sub>: lebar dan tinggi fisik sensor (mm); f: panjang fokus efektif (mm); FOV<sub>x</sub>, FOV<sub>y</sub>: bidang pandang horizontal dan vertikal (°); s<sub>diag</sub>: ukuran sudut diagonal (°).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung sudut tiap sumbu dalam derajat: FOV<sub>x</sub> = 2 × arctan(W<sub>s</sub> / (2f)) × (180/π), atau gunakan pendekatan sudut kecil FOV<sub>x</sub> ≈ 57,296 × (W<sub>s</sub> / f). 2) Bandingkan FOV dengan diameter sudut target d<sub>obj</sub> (menit busur atau derajat). 3) Sisakan margin latar minimal 20–30% di sekeliling target untuk gradien dan dithering.</p>
<h4>Contoh &amp; latihan</h4><p>Sensor APS-C (W<sub>s</sub> = 23,5 mm, H<sub>s</sub> = 15,6 mm) dengan refraktor f = 400 mm menghasilkan FOV<sub>x</sub> = 2 × arctan(23,5/800) × 57,296 ≈ 3,365° dan FOV<sub>y</sub> ≈ 2,234°. Objek berdiameter 1,5° mengisi 1,5/2,234 ≈ 67,1% tinggi bingkai dengan margin cukup. Latihan meniru: Hitung FOV<sub>x</sub> dan FOV<sub>y</sub> untuk sensor full-frame (36 × 24 mm) pada f = 600 mm. Latihan mengubah: Apa risiko margin kurang dari 5% di tepi bingkai saat stacking dengan dithering?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri framing dan bidang pandang rig, bukan desain elemen lensa teleskop (Buku 10) atau pencuplikan Nyquist sensor mendalam (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar perhitungan kisi panel mosaik pada Bab 12A serta framing M31/M42 pada Bab 16–17.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Sensor size and field of view); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 14, §14.1.1.</p>
</details>
<details>
<summary><h3>D. Manajemen Daya Lapangan, Baterai, dan Anggaran Arus DC</h3></summary>
<p><strong>Catatan:</strong> Pasokan daya yang gagal tengah malam menghentikan pelacakan, pendinginan, dan seluruh rangkaian sub-eksposur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun anggaran energi (Wh) semua perangkat rig dan memilih kapasitas baterai lapangan dengan margin suhu dingin.</p>
<h4>Poin bahasan</h4><p>Mount GEM saat slew, kamera berpendingin, pemanas embun, dan komputer mini menarik arus DC kontinu bersamaan. Suhu malam dingin menurunkan kapasitas efektif baterai timbal-asam lebih drastis daripada LiFePO4. Tegangan di bawah 11,5 V sering memicu reset mount.</p>
<h4>Definisi &amp; notasi</h4><p>I<sub>i</sub>: arus perangkat ke-i (A); V: tegangan nominal sistem (12 V DC); P<sub>tot</sub> = V × ΣI<sub>i</sub>: daya total (W); t<sub>sesi</sub>: durasi operasi (jam); C<sub>Wh</sub>: kapasitas energi baterai (Wh); k<sub>dingin</sub>: faktor derating suhu (0,70–0,85).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan arus rata-rata komponen: I<sub>tot</sub> = I<sub>mount</sub> + I<sub>kamera</sub> + I<sub>pemanas</sub> + I<sub>komputer</sub>. 2) Hitung energi bersih: E<sub>butuh</sub> = V × I<sub>tot</sub> × t<sub>sesi</sub>. 3) Kapasitas baterai minimum: C<sub>Wh,min</sub> = E<sub>butuh</sub> / (k<sub>dingin</sub> × DoD<sub>maks</sub>), dengan DoD<sub>maks</sub> ≤ 0,80 untuk LiFePO4.</p>
<h4>Contoh &amp; latihan</h4><p>Rig 12 V dengan arus rata-rata I<sub>mount</sub> = 0,8 A, I<sub>kamera</sub> = 1,5 A, I<sub>pemanas</sub> = 1,2 A, dan I<sub>miniPC</sub> = 1,0 A menghasilkan I<sub>tot</sub> = 4,5 A (P<sub>tot</sub> = 54 W). Untuk t<sub>sesi</sub> = 6 jam, E<sub>butuh</sub> = 54 × 6 = 324 Wh. Dengan k<sub>dingin</sub> = 0,85 dan DoD = 0,80, C<sub>Wh,min</sub> = 324 / (0,85 × 0,80) ≈ 476,5 Wh (sekitar baterai 12 V 40 Ah LiFePO4). Latihan meniru: Hitung kapasitas Wh minimum untuk beban 3,2 A pada 12 V selama 5 jam dengan k<sub>dingin</sub> = 0,80 dan DoD = 0,80. Latihan mengubah: Mengapa kabel daya terlalu tipis dan panjang dapat membuat mount gagal slew meskipun baterai masih penuh?</p>
<h4>Batas Cakupan</h4><p>Membahas anggaran daya dan distribusi 12 V DC lapangan untuk rig astrofotografi, bukan teknik tenaga listrik atau desain rangkaian konverter.</p>
<h4>Keterkaitan</h4><p>Menjamin operasi autoguider pada Bab 6–7 dan pemanas embun pada Bab 1E.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 10, §§10.1.4–10.1.5; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Portable Systems.</p>
</details>
<details>
<summary><h3>E. Pengendalian Embun Lapangan (Dew Heater) dan Stabilitas Termal Rig</h3></summary>
<p><strong>Catatan:</strong> Kondensasi pada elemen optik depan menyebarkan cahaya bintang menjadi halo dan menghentikan sesi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan titik embun malam serta memasang pelindung embun (dew shield) dan pita pemanas secara proporsional.</p>
<h4>Poin bahasan</h4><p>Kaca yang menghadap langit dingin kehilangan panas lewat radiasi hingga suhunya di bawah suhu udara. Saat suhu optik menyentuh titik embun, uap air mengembun. Pelindung embun pasif memperlambat pendinginan radiatif, sementara pita pemanas menjaga suhu sedikit di atas titik embun.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>ud</sub>: suhu udara ambien (°C); RH: kelembapan relatif (%); T<sub>d</sub>: titik embun (°C); ΔT<sub>margin</sub>: selisih aman suhu optik di atas T<sub>d</sub> (umumnya +2 hingga +4 °C); P<sub>pita</sub>: daya termal pita pemanas (W).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Perkirakan titik embun untuk RH ≥ 50%: T<sub>d</sub> ≈ T<sub>ud</sub> − (100 − RH)/5. 2) Pasang dew shield sepanjang 1,5–2 kali diameter bukaan optik untuk mengurangi sudut pandang ke langit dingin. 3) Atur PWM pita pemanas serendah mungkin agar optik tetap kering dan arus konveksi termal di depan lensa tidak terpicu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada T<sub>ud</sub> = 18 °C dan RH = 80%, perkiraan titik embun T<sub>d</sub> ≈ 18 − (100 − 80)/5 = 14 °C. Jaga lensa minimal 16–18 °C agar bebas embun. Pita pemanas 12 V dengan hambatan 16 Ω pada siklus kerja PWM 40% menghasilkan daya rata-rata (12<sup>2</sup>/16) × 0,40 = 3,6 W. Latihan meniru: Hitung perkiraan T<sub>d</sub> bila T<sub>ud</sub> = 22 °C dan RH = 85%. Latihan mengubah: Apa dampak negatif daya dew heater pada 100% terus-menerus terhadap ketajaman citra bintang?</p>
<h4>Batas Cakupan</h4><p>Membahas mitigasi embun pada optik eksternal rig lapangan, bukan pengendalian jendela sensor vakum di dalam kamera (Buku 11).</p>
<h4>Keterkaitan</h4><p>Terhubung dengan anggaran daya DC pada Bab 1D dan kestabilan fokus termal pada Bab 9D.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 10, §10.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Astrofotografi Tanpa Teleskop (Tripod Tetap & Starscapes)</h2></summary>
<p><strong>Catatan:</strong> Memotret langit dengan kamera di atas tripod statis menuntut keseimbangan ketat antara batas waktu eksposur sebelum bintang memanjang dan pengumpulan cahaya.</p>
<details>
<summary><h3>A. Aturan 500 vs Aturan NPF untuk Batas Jejak Bintang</h3></summary>
<p><strong>Catatan:</strong> Aturan 500 terlalu longgar untuk sensor modern beresolusi tinggi; NPF memperhitungkan piksel, bukaan, dan deklinasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung eksposur maksimum pada tripod tetap dengan Aturan 500 dan NPF agar bintang tetap berupa titik.</p>
<h4>Poin bahasan</h4><p>Bintang bergerak 15,04 detik busur per detik di ekuator langit. Aturan 500 memakai panjang fokus efektif dan faktor potong; NPF memasukkan bukaan (N), pitch piksel (p), panjang fokus (f), dan deklinasi untuk membatasi pergeseran sub-piksel.</p>
<h4>Definisi &amp; notasi</h4><p>f: panjang fokus (mm); c<sub>f</sub>: faktor potong sensor (crop factor, 1,0 untuk full-frame); N: angka f-stop bukaan; p: pitch piksel (μm); δ: deklinasi target (°); t<sub>maks</sub>: eksposur maksimum (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Aturan 500: t<sub>500</sub> = 500 / (f × c<sub>f</sub>). 2) Aturan NPF (k = 1 untuk jejak ≤ 1 piksel; k = 2 untuk toleransi lebih longgar): t<sub>NPF</sub> = k × (35N + 30p) / (f × cos δ) ... koreksi: bentuk baku NPF ialah t<sub>NPF</sub> = k × (16,9N + 0,10f + 13,7p) / (f × cos δ) dalam detik. 3) Untuk perbesaran 100%, gunakan nilai lebih konservatif.</p>
<h4>Contoh &amp; latihan</h4><p>Kamera full-frame (c<sub>f</sub> = 1, p = 4,5 μm), lensa f = 24 mm pada N = 2,8, memotret Bima Sakti dekat ekuator (δ = 0°, cos δ = 1). Aturan 500: t<sub>500</sub> = 500 / 24 ≈ 20,8 s. NPF (k = 1): t<sub>NPF</sub> = (16,9 × 2,8 + 0,10 × 24 + 13,7 × 4,5) / 24 = (47,32 + 2,4 + 61,65) / 24 = 111,37 / 24 ≈ 4,64 s (atau ≈ 9,28 s untuk k = 2). Latihan meniru: Hitung t<sub>500</sub> dan t<sub>NPF</sub> (k = 1) untuk f = 35 mm, N = 2,0, p = 3,8 μm, c<sub>f</sub> = 1,5, dan δ = 0°. Latihan mengubah: Mengapa bintang dekat kutub langit (|δ| = 80°) dapat diekspos jauh lebih lama tanpa memanjang daripada bintang di ekuator langit?</p>
<h4>Batas Cakupan</h4><p>Membahas kinematika laju sudut langit pada tripod statis, bukan pelacakan motoris atau optika lensa secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menentukan batas eksposur tunggal sebelum beralih ke star tracker pada Bab 3.</p>
<p><strong>Sumber:</strong> Thierry Legault, <em>Astrophotography</em> (2014), Bab 1 (Increasing the Exposure Time); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>B. Pemilihan Lensa Sudut Lebar, Bukaan Efektif, dan Koma Tepi</h3></summary>
<p><strong>Catatan:</strong> Menutup bukaan satu stop sering memperbaiki bentuk bintang di sudut bingkai, tetapi mengurangi cahaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi rasio fokal, diameter bukaan efektif, koma sagital, dan vinyet tepi lensa sudut lebar.</p>
<h4>Poin bahasan</h4><p>Lensa cepat f/1,4–f/2,0 mengumpulkan banyak cahaya, tetapi pada bukaan penuh kerap menampilkan koma seperti sayap burung di sudut bingkai. Menutup diafragma 1–2 stop (misalnya f/1,4 ke f/2,0 atau f/2,8) mengurangi sinar tepi dan mempertajam bintang. Bukaan lebih kecil juga mengurangi vinyet mekanis.</p>
<h4>Definisi &amp; notasi</h4><p>N: angka f-stop; f: panjang fokus (mm); D<sub>ef</sub> = f / N: diameter bukaan masuk efektif (mm); L<sub>rel</sub> ∝ (N<sub>1</sub>/N<sub>2</sub>)<sup>2</sup>: rasio laju pengumpulan cahaya per piksel untuk dua bukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung D<sub>ef</sub> = f / N untuk membandingkan luas pengumpul cahaya. 2) Saat bukaan ditutup dari N<sub>1</sub> ke N<sub>2</sub> (N<sub>2</sub> &gt; N<sub>1</sub>), faktor penurunan fluks per detik ialah (N<sub>1</sub>/N<sub>2</sub>)<sup>2</sup>. 3) Uji bidikan 10 s pada bintang terang di pusat dan sudut dengan tiga setelan f-stop untuk mencari kompromi ketajaman dan sinyal.</p>
<h4>Contoh &amp; latihan</h4><p>Lensa 24 mm ditutup dari N<sub>1</sub> = 1,4 ke N<sub>2</sub> = 2,0. Diameter efektif turun dari 24/1,4 ≈ 17,1 mm menjadi 24/2,0 = 12,0 mm. Fluks cahaya menjadi (1,4/2,0)<sup>2</sup> = 0,49 (49%, sekitar 1 stop lebih redup), tetapi koma di sudut biasanya menyusut tajam. Latihan meniru: Hitung rasio fluks lensa 35 mm yang ditutup dari f/1,8 ke f/2,8. Latihan mengubah: Mengapa lensa zoom standar f/3,5–5,6 kurang efisien untuk starscapes dengan tripod tetap dibanding lensa prime f/2,0?</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan bukaan dan uji lapangan lensa komersial, bukan perancangan sistem optik.</p>
<h4>Keterkaitan</h4><p>Menentukan waktu eksposur pada Bab 2A dan kualitas bingkai mosaik wide-field Bab 12E.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 7, §§7.2.1 dan 7.5.1; Thierry Legault, <em>Astrophotography</em> (2014), Bab 1.</p>
</details>
<details>
<summary><h3>C. Komposisi Bima Sakti, Foreground, dan Waktu Biru/Astronomis</h3></summary>
<p><strong>Catatan:</strong> Memisahkan pemotretan latar depan dan langit menghasilkan foto lanskap malam bersih tanpa noise berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merencanakan komposisi lanskap astrofotografi berdasarkan senja astronomis, ketinggian inti Bima Sakti, dan pencahayaan latar depan.</p>
<h4>Poin bahasan</h4><p>Langit benar-benar gelap setelah Matahari berada lebih dari 18° di bawah ufuk (senja astronomis) dan Bulan tidak menyinari atmosfer. Foreground di tripod dapat dipotret saat waktu biru (blue hour), memakai ISO rendah dan eksposur panjang. Potret langit saat gelap penuh, lalu gabungkan secara selaras.</p>
<h4>Definisi &amp; notasi</h4><p>h<sub>☉</sub>: elevasi Matahari di bawah ufuk (°); senja sipil (−6°), nautika (−12°), astronomis (−18°); θ<sub>az</sub>: azimut inti Bima Sakti (°); t<sub>fg</sub>: waktu eksposur foreground (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Verifikasi akhir senja astronomis (h<sub>☉</sub> &lt; −18°) dan fase/terbit Bulan di lokasi sesi. 2) Tentukan azimut dan elevasi inti Bima Sakti agar sejajar dengan siluet latar depan. 3) Untuk memotret foreground dan langit terpisah dari posisi tripod sama, pertahankan posisi kamera dan panjang fokus agar perspektif cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Matahari terbenam pukul 18.15 dan laju turun vertikal efektif sekitar 14° per jam, senja astronomis (−18°) tercapai sekitar 18 / 14 ≈ 1,29 jam (77 menit) kemudian, yakni pukul 19.32. Jika Bulan terbit pukul 22.10, jendela langit gelap murni berdurasi 2 jam 38 menit. Latihan meniru: Hitung lama jendela gelap jika senja astronomis berakhir pukul 19.45 dan Bulan terbit pukul 23.15. Latihan mengubah: Mengapa senter terlalu terang pada foreground merusak kesan alami foto lanskap malam?</p>
<h4>Batas Cakupan</h4><p>Membahas perencanaan waktu, komposisi, dan teknik akuisisi lanskap malam di lapangan, bukan manipulasi digital atau komposit fiktif.</p>
<h4>Keterkaitan</h4><p>Melengkapi teknik tripod tetap Bab 2A dan berlanjut ke mosaik Bima Sakti pada Bab 12E.</p>
<p><strong>Sumber:</strong> Thierry Legault, <em>Astrophotography</em> (2014), Bab 1 (Constellations and the Milky Way); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 1, §1.8.4.</p>
</details>
<details>
<summary><h3>D. Star Trails: Eksposur Beruntun vs Penggabungan Maksimum</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan ratusan eksposur singkat dengan mode Maximum/Lighten menghindari saturasi langit dan overheating sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sudut busur jejak bintang serta merancang jeda intervalometer agar garis jejak tampak mulus tanpa celah.</p>
<h4>Poin bahasan</h4><p>Satu eksposur 1 jam di tripod menjenuhkan cahaya latar kota dan memicu derau termal ekstrem. Metode modern memotret puluhan hingga ratusan frame berurutan 20–30 detik dengan jeda antar-frame ≤ 1 detik, lalu mengambil nilai piksel maksimum di setiap posisi untuk membentuk busur kontinu.</p>
<h4>Definisi &amp; notasi</h4><p>ω<sub>⊕</sub> ≈ 15,04°/jam: laju rotasi langit tampak; T<sub>tot</sub>: total durasi sesi (jam); t<sub>sub</sub>: durasi tiap frame (s); t<sub>jeda</sub>: jeda antareksposur (s); Δθ = ω<sub>⊕</sub> × T<sub>tot</sub>: panjang busur sudut (°).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung panjang busur bintang: Δθ = 15,04° × T<sub>tot</sub>. 2) Hitung jumlah frame N<sub>f</sub> = (T<sub>tot</sub> × 3.600) / (t<sub>sub</sub> + t<sub>jeda</sub>). 3) Jaga t<sub>jeda</sub> ≤ 1 s (matikan Long Exposure Noise Reduction di kamera) agar celah antar-segmen jejak lebih kecil dari 1 piksel.</p>
<h4>Contoh &amp; latihan</h4><p>Sesi star trails selama T<sub>tot</sub> = 2,0 jam menghasilkan busur sudut Δθ = 15,04° × 2,0 = 30,08°. Dengan t<sub>sub</sub> = 29 s dan t<sub>jeda</sub> = 1 s (siklus 30 s), jumlah frame yang terekam ialah (2,0 × 3.600) / 30 = 240 frame. Jika Long Exposure Noise Reduction aktif, kamera mengambil dark 29 s setelah tiap frame sehingga jejak bintang terputus-putus selebar hampir setengah segmen. Latihan meniru: Hitung panjang busur dan jumlah frame untuk sesi 1,5 jam dengan siklus 20 s. Latihan mengubah: Mengapa arah lengkungan star trails tampak berbeda saat kamera diarahkan ke utara/selatan dibandingkan ke timur/barat?</p>
<h4>Batas Cakupan</h4><p>Membahas akuisisi intervalometer dan prinsip penggabungan Lighten/Maximum untuk star trails, bukan pelacakan bintang aktif.</p>
<h4>Keterkaitan</h4><p>Menjelaskan fitur kamera lapangan sebelum masuk ke manajemen shutter pada Bab 9E.</p>
<p><strong>Sumber:</strong> Thierry Legault, <em>Astrophotography</em> (2014), Bab 1 (Planetary Conjunctions and Star Trails); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>E. Pengurangan Derau Termal dan Dark Frame Sederhana di Lapangan</h3></summary>
<p><strong>Catatan:</strong> Pilihan LENR kamera atau dark frame terpisah menentukan efisiensi waktu langit gelap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan Long Exposure Noise Reduction (LENR) bawaan kamera dengan dark frame manual setelah sesi tripod.</p>
<h4>Poin bahasan</h4><p>LENR otomatis memotret satu dark frame berdurasi sama setelah tiap light frame, memangkas waktu efektif langit menjadi setengah. Dark frame terpisah di akhir sesi menjaga efisiensi akuisisi 100%, jika suhu sekitar tidak banyak berubah.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>L</sub>: jumlah light frame; t<sub>sub</sub>: durasi eksposur tunggal (s); η<sub>aku</sub> = T<sub>cahaya</sub> / T<sub>total</sub>: efisiensi waktu langit gelap; N<sub>D</sub>: jumlah dark frame terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) LENR aktif: T<sub>total</sub> = 2 × N<sub>L</sub> × t<sub>sub</sub>, sehingga η<sub>aku</sub> = 0,50 (50%). 2) Tanpa LENR (dark terpisah): T<sub>langit</sub> = N<sub>L</sub> × t<sub>sub</sub> selama jendela gelap; setelahnya, ambil N<sub>D</sub> ≈ 10–20 dark frame dengan lensa tertutup. 3) Gunakan LENR hanya untuk starscape tunggal yang sangat sedikit (1–3 bingkai).</p>
<h4>Contoh &amp; latihan</h4><p>Dalam jendela gelap 60 menit (3.600 s) dengan t<sub>sub</sub> = 15 s (tanpa jeda berarti), mode tanpa LENR merekam N<sub>L</sub> = 3.600 / 15 = 240 light frame (η<sub>aku</sub> = 100%), lalu 20 dark frame dalam 5 menit setelah fajar mulai muncul. LENR aktif hanya menangkap 120 light frame dalam 60 menit. Latihan meniru: Hitung selisih light frame dalam jendela 45 menit untuk t<sub>sub</sub> = 20 s, dengan LENR aktif dan nonaktif. Latihan mengubah: Kapan LENR lebih menguntungkan daripada dark frame terpisah saat memotret di lapangan?</p>
<h4>Batas Cakupan</h4><p>Membahas praktik lapangan kamera DSLR/mirrorless pada tripod, bukan karakterisasi arus gelap laboratorium (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menjembatani ke prosedur akuisisi kalibrasi lapangan lengkap pada Bab 11.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 11, §11.2.5; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Calibration frames).</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Star Tracker Portabel dan Mount Alt-Az vs Khatulistiwa</h2></summary>
<p><strong>Catatan:</strong> Mengimbangi rotasi Bumi membutuhkan sumbu mekanis yang sejajar dengan sumbu rotasi Bumi agar bingkai tidak mengalami rotasi medan.</p>
<details>
<summary><h3>A. Kinematika Rotasi Bumi dan Masalah Rotasi Medan pada Alt-Az</h3></summary>
<p><strong>Catatan:</strong> Mount alt-azimuth melacak bintang, tetapi orientasi konstelasi berputar dalam bingkai seiring waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung laju rotasi medan mount alt-azimuth dan menjelaskan batas durasi eksposur.</p>
<h4>Poin bahasan</h4><p>Mount alt-azimuth menggerakkan dua sumbu tegak lurus horizon lokal. Karena bola langit berotasi mengelilingi kutub langit, sudut paralaktik target berubah. Bintang di pusat tetap diam, sedangkan bintang di sudut bingkai membentuk busur melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>φ: lintang pengamat (°); A: azimut target (° dari utara ke timur); h: altitud target (°); ω<sub>⊕</sub> ≈ 15,041″/s = 0,2507°/menit; ω<sub>rot</sub>: laju rotasi medan (°/menit atau ″/menit).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Laju rotasi medan sesaat pada mount alt-az: ω<sub>rot</sub> = ω<sub>⊕</sub> × (cos φ × cos A) / cos h. 2) Pergeseran sudut bingkai selama eksposur t: Δψ = ω<sub>rot</sub> × t. 3) Pergeseran linier di tepi sensor berjarak r<sub>pik</sub> dari pusat: Δx = r<sub>pik</sub> × Δψ (Δψ dalam radian).</p>
<h4>Contoh &amp; latihan</h4><p>Pada lintang φ = −7° (cos φ ≈ 0,9925), target di altitud h = 60° (cos h = 0,50) dan azimut A = 90° (timur, cos A = 0) memiliki ω<sub>rot</sub> = 0. Pada A = 30° (cos 30° ≈ 0,866), ω<sub>rot</sub> = 0,2507 × (0,9925 × 0,866) / 0,50 ≈ 0,431°/menit (0,00752 rad/menit). Pada sensor berjarak sudut r<sub>pik</sub> = 3.000 piksel dari pusat, eksposur 1 menit menggeser bintang tepi 3.000 × 0,00752 ≈ 22,6 piksel. Latihan meniru: Hitung ω<sub>rot</sub> pada lintang φ = 0°, h = 45°, dan A = 45°. Latihan mengubah: Mengapa rotasi medan ekstrem di dekat zenit bagi pengamat dekat ekuator?</p>
<h4>Batas Cakupan</h4><p>Membahas kinematika geometri pelacakan mount alt-az, bukan mekanika benda tegar atau kontrol servo.</p>
<h4>Keterkaitan</h4><p>Menjelaskan alasan beralih ke star tracker atau mount khatulistiwa pada subbab B dan C.</p>
<p><strong>Sumber:</strong> Thierry Legault, <em>Astrophotography</em> (2014), Bab 4 (Equatorial vs Alt-Azimuth); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §8.1.</p>
</details>
<details>
<summary><h3>B. Geometri Star Tracker Satu-Sumbu dan Batas Panjang Fokus</h3></summary>
<p><strong>Catatan:</strong> Star tracker melacak langit dengan satu motor asensio rekta, tetapi rentan salah menyelaraskan kutub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas panjang fokus dan durasi sub-frame star tracker tanpa koreksi deklinasi aktif.</p>
<h4>Poin bahasan</h4><p>Star tracker portabel memutar kepala kamera pada laju sidereal 15,04″/s di sekitar sumbu kutub. Tanpa motor deklinasi, alat tak bisa mengoreksi drift akibat polar alignment error atau periodic error besar. Ball head memudahkan framing, tetapi pusat gravitasi tak seimbang menambah torsi.</p>
<h4>Definisi &amp; notasi</h4><p>f: panjang fokus lensa (mm); t<sub>sub</sub>: durasi eksposur (s); σ<sub>PE</sub>: amplitudo kesalahan periodik tracker (″); Δ<sub>max</sub>: batas pergeseran bintang pada sensor (piksel); s<sub>p</sub>: skala piksel (″/piksel).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Skala piksel: s<sub>p</sub> = 206,265 × p(μm) / f(mm). 2) Batas pergeseran sudut: Δθ<sub>tol</sub> = Δ<sub>max</sub> × s<sub>p</sub>. 3) Tanpa autoguiding, jaga t<sub>sub</sub> di bawah separuh periode roda gigi cacing jika amplitudo PE melebihi Δθ<sub>tol</sub>; umumnya 60–180 s untuk f ≤ 200 mm.</p>
<h4>Contoh &amp; latihan</h4><p>Kamera berpiksel p = 4,0 μm dengan lensa f = 135 mm memiliki skala s<sub>p</sub> = 206,265 × 4,0 / 135 ≈ 6,11″/piksel. Untuk toleransi elongasi Δ<sub>max</sub> = 1,5 piksel, Δθ<sub>tol</sub> = 1,5 × 6,11 ≈ 9,17″. Jika PE tracker ±15″ selama siklus 600 s, eksposur 120 s umumnya menjaga sebagian besar frame di bawah 9″. Namun, pada f = 400 mm (s<sub>p</sub> = 2,06″/piksel), frame terbuang melonjak drastis. Latihan meniru: Hitung s<sub>p</sub> dan Δθ<sub>tol</sub> (Δ<sub>max</sub> = 1,5 piksel) untuk p = 3,76 μm dan f = 200 mm. Latihan mengubah: Bagaimana counterweight bar mengurangi beban motor RA?</p>
<h4>Batas Cakupan</h4><p>Membahas batas operasional star tracker portabel di lapangan, bukan modifikasi rangkaian motor stepper.</p>
<h4>Keterkaitan</h4><p>Menghubungkan tripod tetap (Bab 2) dengan mount GEM penuh pada subbab C.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §8.2; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Types of mounts).</p>
</details>
<details>
<summary><h3>C. German Equatorial Mount (GEM) dan Harmonic/Strain-Wave Drive</h3></summary>
<p><strong>Catatan:</strong> GEM mengandalkan penyeimbang beban; strain-wave drive menawarkan torsi tinggi tanpa counterweight berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan karakteristik mekanis GEM konvensional dan mount harmonic/strain-wave untuk rig lapangan.</p>
<h4>Poin bahasan</h4><p>GEM memakai roda gigi cacing dan poros penyeimbang (counterweight) agar beban tidak membebani motor. Mount strain-wave (harmonic drive) berasio reduksi tinggi, berbodi ringkas dan backlash sangat rendah. Namun, kurva periodic error-nya curam sehingga wajib dipandu (guided) dengan eksposur pemandu cepat.</p>
<h4>Definisi &amp; notasi</h4><p>τ<sub>beban</sub> = m<sub>rig</sub> × g × d<sub>lengan</sub>: torsi statis beban (N·m); PE<sub>rate</sub>: laju perubahan kesalahan periodik (″/s); T<sub>worm</sub>: periode putaran roda gigi (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada GEM, atur counterweight agar torsi bersih mendekati nol (m<sub>rig</sub>·d<sub>rig</sub> ≈ m<sub>cw</sub>·d<sub>cw</sub>). 2) Pada strain-wave drive, periksa batas torsi tanpa counterweight pada spesifikasi pabrikan. 3) PE<sub>rate</sub> strain-wave bisa mencapai 0,5–1,5″/s; atur eksposur autoguider singkat (0,5–1,5 s) agar loop koreksi mengikuti kemiringan kurva.</p>
<h4>Contoh &amp; latihan</h4><p>Rig bermassa m<sub>rig</sub> = 7 kg pada lengan d<sub>rig</sub> = 0,25 m dari sumbu RA menghasilkan torsi m<sub>rig</sub>·d<sub>rig</sub> = 1,75 kg·m. Untuk menyeimbangkan counterweight m<sub>cw</sub> = 5 kg, pasang pada jarak d<sub>cw</sub> = 1,75 / 5 = 0,35 m di sisi berlawanan. Latihan meniru: Hitung jarak counterweight 6 kg untuk menyeimbangkan rig 9 kg pada lengan 0,20 m. Latihan mengubah: Mengapa mount strain-wave tanpa autoguiding sering menghasilkan bintang memanjang meski kapasitas bebannya besar?</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan dan perilaku operasional mount GEM vs strain-wave di lapangan, bukan analisis struktur mekanika elemen mesin.</p>
<h4>Keterkaitan</h4><p>Dasar prosedur balancing pada subbab D dan penyetelan kecepatan guiding pada Bab 7C.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Choosing and using a GEM); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §8.3.</p>
</details>
<details>
<summary><h3>D. Penyeimbangan Beban (Balancing) Sumbu RA dan Deklinasi</h3></summary>
<p><strong>Catatan:</strong> Penyeimbangan dilakukan pada kedua sumbu secara berurutan bersama seluruh kabel dan aksesori terpasang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan prosedur penyeimbangan sumbu Deklinasi (Dec) dan Asensio Rekta (RA) yang aman dan akurat sebelum sesi.</p>
<h4>Poin bahasan</h4><p>Lakukan balancing setelah kamera, filter wheel, pemandu, dew heater, dan kabel terhubung dalam posisi siap pakai. Selalu mulai dari sumbu Deklinasi terlebih dahulu sebelum menyeimbangkan sumbu RA. Pastikan kopling dilepas perlahan sambil menahan tabung optik agar tidak terbentur tripod.</p>
<h4>Definisi &amp; notasi</h4><p>d<sub>Dec</sub>: pergeseran dovetail pada klem sadel (cm); d<sub>RA</sub>: pergeseran counterweight pada batang (cm); Δm<sub>timur</sub>: bias beban ringan sisi timur untuk meredam backlash (kg).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Arahkan batang counterweight horizontal, posisikan tabung optik horizontal, lalu geser dovetail di sadel hingga sumbu Dec diam di segala sudut. 2) Kunci Dec, arahkan batang counterweight horizontal, lalu geser counterweight hingga sumbu RA seimbang. 3) Tambahkan sedikit ketidakseimbangan berat-timur (sekitar 2–5% torsi) pada GEM konvensional agar gigi cacing selalu menempel di satu sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah teleskop bergeser titik beratnya ke belakang setelah pemasangan kamera 1,2 kg sejauh 18 cm di belakang pusat sadel. Untuk mengembalikan titik seimbang pada tabung bermassa total 6,0 kg (termasuk kamera), dovetail harus digeser ke depan sejauh (1,2 × 18) / 6,0 = 3,6 cm di dalam sadel. Latihan meniru: Hitung pergeseran dovetail jika kamera 0,9 kg ditambahkan 20 cm di belakang pusat massa sistem total 4,5 kg. Latihan mengubah: Mengapa balancing harus dilakukan dalam kondisi kabel terpasang dan tutup lensa dilepas?</p>
<h4>Batas Cakupan</h4><p>Membahas prosedur praktis penyeimbangan mekanis rig di lapangan, bukan dinamika rotasi lanjut.</p>
<h4>Keterkaitan</h4><p>Mencegah selip motor dan mendukung teknik anti-backlash pada Bab 5C.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Balancing a mount); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup.</p>
</details>
<details>
<summary><h3>E. Meridian Flip: Geometri Tabrakan Pier dan Penjadwalan Balik</h3></summary>
<p><strong>Catatan:</strong> Melintasi meridian tanpa meridian flip dapat membuat kamera atau tabung optik membentur kaki tripod atau pier.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung waktu aman sebelum tabrakan pier dan menjadwalkan meridian flip otomatis melalui perangkat lunak akuisisi.</p>
<h4>Poin bahasan</h4><p>Pada GEM, saat target melintasi meridian langit dari timur ke barat, tabung turun ke sisi barat pier. Meridian flip memutar sumbu RA 180° dan memindahkan tabung ke sisi timur pier, dengan kamera terbalik 180°. Setelah flip, autoguider perlu dikalibrasi ulang atau arah koreksi Deklinasi dibalik.</p>
<h4>Definisi &amp; notasi</h4><p>HA: sudut jam target (Hour Angle, jam atau °; negatif sebelum meridian, positif sesudahnya); Δt<sub>aman</sub>: batas waktu lewat meridian sebelum tabrakan pier (menit); θ<sub>balik</sub> = 180°: rotasi bingkai setelah flip.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Amati jarak terdekat antara belakang kamera/filter wheel dan kaki tripod saat tabung melewati meridian pada deklinasi target. 2) Ubah sudut aman ΔHA<sub>aman</sub> menjadi waktu: Δt<sub>aman</sub> = 4 × ΔHA<sub>aman</sub>(°) menit. 3) Atur perangkat lunak akuisisi untuk menjeda eksposur beberapa menit sebelum batas Δt<sub>aman</sub>, melakukan slew flip dan plate-solving ulang, lalu melanjutkan guiding.</p>
<h4>Contoh &amp; latihan</h4><p>Jika rig aman hingga target melewati meridian sejauh ΔHA<sub>aman</sub> = 7,5°, waktu aman ialah 4 × 7,5 = 30 menit pasca-meridian. Dengan durasi sub-frame t<sub>sub</sub> = 5 menit dan margin jeda 5 menit, batas mulai eksposur terakhir sebelum flip adalah +20 menit lewat meridian. Setelah flip, citra terbalik 180° otomatis diselaraskan saat registrasi. Latihan meniru: Hitung Δt<sub>aman</sub> dalam menit untuk batas sudut 5,0° lewat meridian. Latihan mengubah: Mengapa bintang pemandu dan kalibrasi guiding perlu ditangani ulang setelah meridian flip?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri operasional meridian flip dan pengamanan fisik rig, bukan algoritma plate-solving.</p>
<h4>Keterkaitan</h4><p>Menggunakan jadwal kulminasi Bab 1B dan memengaruhi kalibrasi guiding Bab 7A.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Meridian flip); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Sequencing, Automation and Scripting.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Penyelarasan Kutub (Polar Alignment) dan Metode Drift</h2></summary>
<p><strong>Catatan:</strong> Seberapa dekat sumbu RA mount dengan kutub langit sejati menentukan seberapa kecil drift deklinasi dan rotasi medan selama eksposur panjang.</p>
<details>
<summary><h3>A. Kesalahan Kutub (PAE) dan Rotasi Medan di Sekitar Bintang Pemandu</h3></summary>
<p><strong>Catatan:</strong> Autoguiding menahan bintang pemandu di satu titik, tetapi polar misalignment tetap memutar medan di sekitarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dua akibat kesalahan penyelarasan kutub (PAE): drift sumbu Deklinasi dan rotasi medan di sekitar bintang pemandu.</p>
<h4>Poin bahasan</h4><p>Jika sumbu RA menyimpang ε dari kutub langit, bintang bergeser perlahan pada sumbu Deklinasi dan asensio rekta. Autoguiding mengoreksi posisi bintang pemandu, bukan rotasi kamera. Akibatnya, bintang yang lebih jauh mengalami elongasi melingkar.</p>
<h4>Definisi &amp; notasi</h4><p>ε: kesalahan penyelarasan kutub total (Polar Alignment Error, menit busur atau rad); ω<sub>⊕</sub> = 0,2507°/menit; r<sub>θ</sub>: jarak sudut tepi sensor dari bintang pemandu (′); Δ<sub>rot</sub>: pergeseran akibat rotasi medan (″).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Laju drift Deklinasi maksimum di ekuator akibat komponen azimut PAE (ε<sub>az</sub>): dδ/dt ≈ ω<sub>⊕</sub> × ε<sub>az</sub>. 2) Laju rotasi medan di sekitar bintang pemandu pada deklinasi δ: ω<sub>m</sub> ≈ ω<sub>⊕</sub> × ε(rad) × cos(δ<sub>?</sub>) ... secara umum ω<sub>m</sub> ≤ ω<sub>⊕</sub> × ε(rad) / cos(δ). 3) Pergeseran tepi sensor berjarak sudut r<sub>θ</sub> selama t: Δ<sub>rot</sub> ≈ r<sub>θ</sub>(″) × ω<sub>⊕</sub>(rad/menit) × ε(rad) × t(menit) / cos(δ).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk PAE ε = 30′ = 0,00873 rad, target δ = 0° (cos δ = 1), eksposur t = 10 menit, bintang pemandu OAG berjarak r<sub>θ</sub> = 1.800″ (0,5°) dari sudut terjauh sensor, dan ω<sub>⊕</sub> = 0,004375 rad/menit, pergeseran rotasi medan di sudut sensor mencapai Δ<sub>rot</sub> ≈ 1.800 × 0,004375 × 0,00873 × 10 ≈ 0,688″. Jika PAE ditekan menjadi ε = 2′, pergeseran turun 15 kali lipat menjadi 0,046″. Latihan meniru: Hitung Δ<sub>rot</sub> pada δ = 0° untuk ε = 15′, r<sub>θ</sub> = 1.200″, dan t = 5 menit. Latihan mengubah: Mengapa bintang pemandu guide scope yang terpusat mengurangi rotasi medan di sudut sensor dibandingkan bintang pemandu OAG di tepi?</p>
<h4>Batas Cakupan</h4><p>Membahas dampak geometris PAE pada citra, bukan kalibrasi optik sensor.</p>
<h4>Keterkaitan</h4><p>Menjelaskan perlunya polar alignment presisi pada subbab B–D serta pemilihan OAG atau guide scope di Bab 6B.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Impact of polar alignment error on tracking); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §8.6.</p>
</details>
<details>
<summary><h3>B. Penyelarasan Polar Scope dan Koreksi Sudut Jam Polaris/Octans</h3></summary>
<p><strong>Catatan:</strong> Polaris tidak tepat di kutub langit utara, jadi retikel polar scope harus menempatkannya pada sudut jam yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelaraskan kutub awal dengan polar scope optik serta memahami koreksi posisi Polaris dan Sigma Octantis.</p>
<h4>Poin bahasan</h4><p>Kutub Langit Utara berjarak sekitar 0,65° dari Polaris; Kutub Langit Selatan dekat bintang redup Sigma Octantis (~1°). Retikel polar scope memiliki lingkaran berjari-jari sudut yang sesuai. Aplikasi sudut jam menunjukkan posisi Polaris pada lingkaran menurut waktu lokal dan bujur pengamat.</p>
<h4>Definisi &amp; notasi</h4><p>r<sub>pol</sub> ≈ 39′: jarak sudut Polaris dari Kutub Langit Utara (NCP); HA<sub>pol</sub>: sudut jam Polaris (jam atau sudut jam pada pelat jam); Δ<sub>ret</sub>: kesalahan konsentrisitas retikel polar scope (′).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Levelkan tripod dan arahkan sumbu RA secara kasar ke kutub langit sesuai lintang pengamat φ. 2) Jika perlu jenis retikel, putar sumbu RA hingga indeks lingkaran vertikal (posisi jam 12 di atas). 3) Baca sudut jam Polaris dari aplikasi, lalu atur baut azimut dan altitud mount hingga Polaris tepat pada tanda lingkaran.</p>
<h4>Contoh &amp; latihan</h4><p>Jika aplikasi menunjukkan Polaris pada arah jam 04:30 di lingkaran berjari-jari 39′, menempatkannya di pusat silang (0′) menyisakan PAE 39′. Menempatkannya di tanda jam 04:30 dengan ketelitian retikel ±2′ memangkas PAE menjadi 2–5′. Latihan meniru: Berapa PAE minimum jika Polaris diarahkan tepat ke tengah sumbu RA tanpa koreksi offset kutub? Latihan mengubah: Bagaimana pengamat di belahan Bumi selatan (misalnya Indonesia selatan ekuator) melakukan polar alignment jika Sigma Octantis terlalu redup atau terhalang pepohonan?</p>
<h4>Batas Cakupan</h4><p>Membahas prosedur lapangan dengan polar scope optik, bukan astrometri presisi katalog bintang.</p>
<h4>Keterkaitan</h4><p>Langkah awal cepat sebelum penyempurnaan dengan metode drift (subbab C) atau kamera (subbab D).</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §§8.6.1–8.6.2; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Polar alignment).</p>
</details>
<details>
<summary><h3>C. Metode Drift (Deklinasi Timur dan Meridian) untuk Akurasi Tinggi</h3></summary>
<p><strong>Catatan:</strong> Metode drift tak perlu pandangan langsung ke kutub langit dan memisahkan kesalahan azimut dari altitud.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan metode drift dua arah (meridian dan ufuk timur/barat) untuk mengoreksi kesalahan azimut dan altitud sumbu RA.</p>
<h4>Poin bahasan</h4><p>Pada bintang dekat perpotongan meridian dan ekuator langit (δ ≈ 0°), drift utara/selatan hanya disebabkan kesalahan azimut mount. Pada bintang dekat ufuk timur/barat (altitud ~20–30°, δ ≈ 0°), drift utara/selatan hanya mencerminkan kesalahan altitud. Setel kedua sumbu bergantian hingga drift hilang selama 3–5 menit.</p>
<h4>Definisi &amp; notasi</h4><p>ε<sub>az</sub>: kesalahan azimut mount (′); ε<sub>alt</sub>: kesalahan altitud mount (′); v<sub>δ</sub>: laju drift Deklinasi terukur (″/menit); Δt<sub>uji</sub>: durasi pengamatan drift (menit).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Arahkan ke bintang dekat meridian dan ekuator (HA ≈ 0°, δ ≈ 0°); ukur drift utara/selatan v<sub>δ,mer</sub>. Perkiraan: ε<sub>az</sub>(′) ≈ v<sub>δ,mer</sub>(″/menit) / 0,262. 2) Putar baut azimut hingga drift berhenti. 3) Arahkan ke bintang timur/barat (h ≈ 25°, δ ≈ 0°); ukur v<sub>δ,tim</sub> dan setel baut altitud hingga drift berhenti.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam uji meridian Δt<sub>uji</sub> = 4 menit, bintang bergeser 6,3″ pada sumbu Deklinasi; v<sub>δ,mer</sub> = 6,3 / 4 = 1,575″/menit. Perkiraan kesalahan azimut: ε<sub>az</sub> ≈ 1,575 / 0,262 ≈ 6,0′. Setelah baut azimut diputar, uji ulang menunjukkan pergeseran kurang dari 0,5″ dalam 4 menit (ε<sub>az</sub> &lt; 0,5′). Latihan meniru: Hitung perkiraan ε<sub>az</sub> jika bintang di meridian bergeser 4,2″ dalam 3 menit. Latihan mengubah: Mengapa koreksi azimut dilakukan pada bintang di meridian, sedangkan koreksi altitud pada bintang timur atau barat?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip dan prosedur metode drift klasik maupun berbantuan pemandu, bukan penurunan lengkap transformasi koordinat sferis.</p>
<h4>Keterkaitan</h4><p>Solusi wajib di wilayah lintang rendah/ekuator saat kutub langit terhalang ufuk atau bangunan.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §§8.6.3–8.6.4; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Drift alignment).</p>
</details>
<details>
<summary><h3>D. Penyelarasan Berbantuan Kamera (Three-Point & Plate-Solve Polar Alignment)</h3></summary>
<p><strong>Catatan:</strong> Penyelarasan plate-solving menentukan sumbu putar RA sebenarnya dari tiga posisi langit dalam hitungan menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami polar alignment berbantuan kamera (metode 3-titik / NINA TPPA / SharpCap) dan syarat akurasinya.</p>
<h4>Poin bahasan</h4><p>Perangkat lunak mengambil citra bintang pada tiga sudut putar RA (misalnya berjarak 10–15°), melakukan plate-solving untuk menemukan pusat putaran mekanis RA di bola langit, lalu membandingkannya dengan koordinat kutub sejati. Hasilnya berupa vektor koreksi azimut dan altitud yang diperbarui saat baut penyetel diputar.</p>
<h4>Definisi &amp; notasi</h4><p>Δθ<sub>RA</sub>: langkah rotasi sumbu RA antar-sampel (°); (α<sub>c</sub>, δ<sub>c</sub>): pusat putaran sumbu RA hasil fitting lingkaran; (α<sub>p</sub>, δ<sub>p</sub>): posisi kutub langit sejati; ε<sub>tot</sub> = √(ε<sub>az</sub><sup>2</sup> + ε<sub>alt</sub><sup>2</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Fokuskan kamera hingga mendeteksi 15+ bintang. 2) Putar sumbu RA ke dua atau tiga titik (misalnya −15°, 0°, +15° di dekat deklinasi sedang). 3) Ikuti panah koreksi azimut dan altitud hingga ε<sub>tot</sub> ≤ 1–2′, lalu kunci baut tanpa menggeser arah.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah rotasi 3 titik, perangkat lunak melaporkan kesalahan azimut ε<sub>az</sub> = 3,6′ ke timur dan altitud ε<sub>alt</sub> = 4,8′ terlalu tinggi. Total PAE sebelum koreksi: ε<sub>tot</sub> = √(3,6<sup>2</sup> + 4,8<sup>2</sup>) = 6,0′. Setelah penyetelan bertahap pada kedua baut, kesalahan akhir ε<sub>az</sub> = 0,4′ dan ε<sub>alt</sub> = 0,3′, sehingga ε<sub>tot</sub> = 0,5′. Latihan meniru: Hitung ε<sub>tot</sub> jika ε<sub>az</sub> = 1,2′ dan ε<sub>alt</sub> = 1,6′. Latihan mengubah: Mengapa penyelarasan three-point tetap bekerja di langit mana pun tanpa melihat bintang Polaris?</p>
<h4>Batas Cakupan</h4><p>Membahas alur penggunaan perangkat lunak PA berbasis kamera di lapangan, bukan implementasi algoritma pencocokan segitiga bintang.</p>
<h4>Keterkaitan</h4><p>Memberikan akurasi tinggi dengan cepat sebelum kalibrasi autoguider pada Bab 7.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Pointing and Tracking Models; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
<details>
<summary><h3>E. Toleransi Polar Alignment Berdasarkan Panjang Fokus dan Durasi Sub-Eksposur</h3></summary>
<p><strong>Catatan:</strong> Mengejar PAE 5 detik busur selama 30 menit belum tentu bermanfaat jika autoguiding aktif dan sub-frame pendek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan target PAE realistis dan efisien sesuai mode operasi (unguided vs guided) dan skala piksel.</p>
<h4>Poin bahasan</h4><p>Pada mode unguided, PAE harus cukup kecil agar drift Deklinasi per sub-frame tetap di bawah batas elongasi bintang (~1 piksel). Pada mode guided, motor Deklinasi aktif mengoreksi drift, sehingga batas PAE ditentukan rotasi medan dan frekuensi pulsa koreksi balik di dekat backlash.</p>
<h4>Definisi &amp; notasi</h4><p>ε<sub>maks</sub>: batas toleransi PAE (′); s<sub>p</sub>: skala piksel (″/piksel); t<sub>sub</sub>: durasi sub-frame (s); v<sub>δ,maks</sub>: laju drift Deklinasi maksimum di ekuator (″/menit).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk unguided, drift ≤ 1 piksel dalam t<sub>sub</sub>: v<sub>δ,maks</sub> ≤ 60·s<sub>p</sub> / t<sub>sub</sub>. 2) Dari v<sub>δ,maks</sub>(″/menit) ≈ 0,262 × ε<sub>maks</sub>(′), diperoleh ε<sub>maks</sub> ≈ v<sub>δ,maks</sub> / 0,262. 3) Untuk guided, targetkan ε<sub>maks</sub> ≈ 1–2′ agar koreksi Deklinasi searah dan rotasi medan sub-piksel.</p>
<h4>Contoh &amp; latihan</h4><p>Rig unguided dengan skala piksel s<sub>p</sub> = 3,0″/piksel dan eksposur t<sub>sub</sub> = 120 s (2 menit) menoleransi drift Deklinasi maksimum v<sub>δ,maks</sub> = 3,0 / 2 = 1,5″/menit. Ini menuntut PAE ε<sub>maks</sub> ≤ 1,5 / 0,262 ≈ 5,7′. Dengan autoguiding pada f = 800 mm, target 1–2′ memadai untuk sub-frame 300 s. Latihan meniru: Hitung ε<sub>maks</sub> untuk rig unguided dengan s<sub>p</sub> = 2,0″/piksel dan t<sub>sub</sub> = 90 s. Latihan mengubah: Mengapa sedikit kesalahan kutub (sekitar 1′) terkadang membantu pada mount dengan backlash Deklinasi besar saat guiding?</p>
<h4>Batas Cakupan</h4><p>Membahas toleransi PAE operasional untuk efisiensi sesi lapangan.</p>
<h4>Keterkaitan</h4><p>Menjadi acuan toleransi periodic error pada Bab 5 dan penyetelan Deklinasi autoguider pada Bab 7D.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Tracking error); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §8.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kesalahan Pelacakan Mekanis (Periodic Error) dan Backlash</h2></summary>
<p><strong>Catatan:</strong> Sekalipun polar alignment sempurna, ketidaksempurnaan roda gigi cacing dan kelenturan mekanis tetap menggeser bintang di sensor.</p>
<details>
<summary><h3>A. Sumber Kesalahan Periodik pada Roda Gigi Cacing (Worm Gear)</h3></summary>
<p><strong>Catatan:</strong> Satu putaran penuh poros cacing menghasilkan siklus percepatan dan perlambatan pelacakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami asal mekanis Periodic Error (PE) dan menghitung periode putaran roda cacing dari jumlah gigi roda utama.</p>
<h4>Poin bahasan</h4><p>Mount khatulistiwa memutar sumbu RA satu putaran per hari sidereal (86.164 detik). Eksentrisitas poros cacing, ketidakrataan ulir, dan bantalan menimbulkan osilasi sinusoidal atau harmonik pada laju pelacakan. Amplitudo puncak-ke-puncak berkisar ±3″ pada mount kelas atas hingga ±30″ pada mount pemula.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>gigi</sub>: jumlah gigi roda cacing (worm wheel); T<sub>sid</sub> = 86.164 s: panjang hari sidereal; T<sub>worm</sub> = T<sub>sid</sub> / N<sub>gigi</sub>: periode satu putaran poros cacing (s); A<sub>PE</sub>: amplitudo puncak-ke-puncak PE (″).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Periode cacing: T<sub>worm</sub> = 86.164 / N<sub>gigi</sub>. 2) Perkiraan laju perubahan PE maksimum untuk kurva mendekati sinus A<sub>PE</sub>/2 × sin(2πt/T<sub>worm</sub>): v<sub>PE,maks</sub> = π·A<sub>PE</sub> / T<sub>worm</sub> (″/s). 3) Bandingkan v<sub>PE,maks</sub> dengan skala piksel dan durasi eksposur.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N<sub>gigi</sub> = 144 gigi, periode cacing T<sub>worm</sub> = 86.164 / 144 ≈ 598,4 s (sekitar 10 menit). Dengan amplitudo puncak-ke-puncak A<sub>PE</sub> = 24″ (±12″), laju penyimpangan maksimum v<sub>PE,maks</sub> = π × 24 / 598,4 ≈ 0,126″/s. Dalam 60 s pada bagian paling curam, bintang dapat bergeser ~7,5″ tanpa guiding. Latihan meniru: Hitung T<sub>worm</sub> dan v<sub>PE,maks</sub> untuk mount dengan N<sub>gigi</sub> = 180 gigi dan A<sub>PE</sub> = 18″. Latihan mengubah: Mengapa autoguider lebih mudah mengoreksi kurva PE halus berperiode panjang daripada lonjakan tajam berfrekuensi tinggi?</p>
<h4>Batas Cakupan</h4><p>Membahas karakteristik kesalahan pelacakan periodik mount astronomi, bukan desain manufaktur roda gigi.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar perekaman PEC pada subbab B dan kebutuhan autoguiding di Bab 6.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 8, §8.3; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian On the Right Track.</p>
</details>
<details>
<summary><h3>B. Kurva Periodic Error (PE) dan Pelatihan Periodic Error Correction (PEC)</h3></summary>
<p><strong>Catatan:</strong> PEC merekam kesalahan mekanis berulang dan memutarnya sebagai umpan maju untuk mengurangi beban autoguider.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur kurva PE dari log pemandu dan menerapkan pelatihan Periodic Error Correction (PEC/PPEC).</p>
<h4>Poin bahasan</h4><p>Matikan keluaran koreksi RA selama beberapa siklus cacing sambil mencatat posisi bintang pemandu untuk memetakan kurva PE aktual. Rata-ratakan data dan unggah ke memori mount sebagai tabel PEC. Mount mempercepat atau memperlambat motor RA secara proaktif mengikuti siklus cacing.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>siklus</sub>: jumlah siklus cacing yang direkam (minimal 3–5 siklus); PE<sub>awal</sub>: amplitudo PE sebelum PEC (″); PE<sub>akhir</sub>: amplitudo sisa setelah PEC (″); η<sub>PEC</sub> = (PE<sub>awal</sub> − PE<sub>akhir</sub>) / PE<sub>awal</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Lakukan PA akurat, arahkan ke bintang dekat meridian dan ekuator, lalu rekam posisi RA unguided selama 3–5 × T<sub>worm</sub>. 2) Buang tren drift linier dan rata-ratakan kurva per fase cacing. 3) Aktifkan PEC dan verifikasi amplitudo sisa; aktifkan ulang PEC hanya jika sensor indeks posisi cacing (home/index) sinkron.</p>
<h4>Contoh &amp; latihan</h4><p>Mount dengan PE<sub>awal</sub> = 28″ puncak-ke-puncak direkam selama 4 siklus (4 × 480 s = 32 menit). Setelah kurva rata-rata diunggah sebagai PPEC, amplitudo sisa turun menjadi PE<sub>akhir</sub> = 7″. Efisiensi reduksi η<sub>PEC</sub> = (28 − 7) / 28 = 0,75 (75%), sehingga autoguider hanya menghadapi koreksi ringan. Latihan meniru: Hitung η<sub>PEC</sub> bila PE turun dari 32″ menjadi 8″. Latihan mengubah: Mengapa PEC tidak dapat mengoreksi kesalahan akibat hembusan angin atau ketukan kaki tripod?</p>
<h4>Batas Cakupan</h4><p>Membahas pelatihan dan evaluasi PEC pada mount lapangan, bukan pemrograman firmware mikrokontroler.</p>
<h4>Keterkaitan</h4><p>Bekerja bersama autoguiding pada Bab 6–7 untuk menenangkan kurva guiding.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
<details>
<summary><h3>C. Backlash Sumbu Deklinasi dan Teknik Penyeimbangan Sedikit Berat-Timur</h3></summary>
<p><strong>Catatan:</strong> Jeda mekanis saat motor berbalik arah menunda gerak teleskop setelah perintah koreksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur backlash sumbu Deklinasi serta menerapkan bias beban ringan dan koreksi searah.</p>
<h4>Poin bahasan</h4><p>Roda gigi cacing perlu sedikit celah agar tidak macet, tetapi celah menimbulkan backlash saat arah putaran berbalik. Pada sumbu RA, motor terus berputar ke barat sehingga gigi tetap menempel, kecuali beban terlalu seimbang atau angin menggoyang tabung. Pada sumbu Deklinasi, pembalikan arah koreksi sangat sensitif terhadap backlash.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>bl</sub>: waktu jeda backlash saat arah dibalik pada kecepatan guiding v<sub>g</sub> (s); d<sub>bl</sub> = v<sub>g</sub> × t<sub>bl</sub>: jarak sudut backlash (″); v<sub>g</sub>: laju guiding (umumnya 0,5× sidereal ≈ 7,52″/s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Saat kalibrasi, perintahkan gerak utara lalu balik ke selatan; ukur t<sub>bl</sub> hingga bintang mulai bergerak balik. 2) Hitung d<sub>bl</sub> = v<sub>g</sub> × t<sub>bl</sub>. 3) Untuk RA, geser counterweight sedikit ke timur (berat-timur) agar motor terus mendorong beban. Untuk Dec, gunakan guiding searah atau kompensasi backlash terkontrol.</p>
<h4>Contoh &amp; latihan</h4><p>Pada v<sub>g</sub> = 0,5 × 15,04 = 7,52″/s, bintang baru merespons gerak balik sumbu Deklinasi setelah t<sub>bl</sub> = 2,4 s perintah pulsa dikirim. Jarak backlash mekanisnya d<sub>bl</sub> = 7,52 × 2,4 ≈ 18,0″. Jika arah koreksi terus dibolak-balik, bintang tertinggal hingga 18″ sebelum bergerak. Latihan meniru: Hitung d<sub>bl</sub> untuk v<sub>g</sub> = 0,75× sidereal (11,28″/s) dan t<sub>bl</sub> = 1,6 s. Latihan mengubah: Mengapa teknik berat-timur pada sumbu RA tidak menghilangkan backlash sumbu Deklinasi?</p>
<h4>Batas Cakupan</h4><p>Membahas diagnosis operasional dan kompensasi backlash di lapangan, bukan pembongkaran atau penyetelan ulang gearbox.</p>
<h4>Keterkaitan</h4><p>Menentukan mode koreksi Deklinasi (North/South Only) pada Bab 7D.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 9, §9.7.4; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Balancing a mount).</p>
</details>
<details>
<summary><h3>D. Lenturan Diferensial (Differential Flexure) antara Teleskop Utama dan Guider</h3></summary>
<p><strong>Catatan:</strong> Jika kamera pemandu bergeser relatif terhadap kamera utama akibat gravitasi, grafik guiding tetap mulus, tetapi bintang pada foto utama lonjong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi lenturan diferensial dan memilih pengikatan mekanis kaku atau OAG.</p>
<h4>Poin bahasan</h4><p>Saat teleskop bergerak melintasi langit, arah gravitasi berubah pada dudukan guide scope, focuser, atau cermin primer. Guide scope mengunci bintang pemandu sempurna (RMS &lt; 0,5″), tetapi citra utama bergeser perlahan antarsub-frame. Lenturan diferensial meningkat tajam pada panjang fokus di atas 600–800 mm.</p>
<h4>Definisi &amp; notasi</h4><p>v<sub>flex</sub>: laju pergeseran posisi bintang antarsubframe pada kamera utama (piksel/jam atau ″/menit); Δ<sub>flex</sub> = v<sub>flex</sub> × t<sub>sub</sub>: elongasi bintang akibat lenturan dalam satu sub-frame.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bandingkan posisi bintang pada citra utama frame ke-1 hingga ke-10 (tanpa dithering). 2) Pergeseran searah saat grafik autoguider rata di nol menandakan lenturan diferensial. 3) Kencangkan cincin guide scope, rapikan kabel, atau gunakan Off-Axis Guider (OAG).</p>
<h4>Contoh &amp; latihan</h4><p>Grafik autoguider menunjukkan RMS total 0,45″ selama 1 jam, tetapi penumpukan 12 frame berurutan berdurasi 5 menit tanpa registrasi menunjukkan bintang kamera utama bergeser total 18″ (v<sub>flex</sub> = 0,30″/menit). Dalam satu sub-frame 5 menit, bintang memanjang 0,30 × 5 = 1,50″ selain efek guiding. Latihan meniru: Jika pergeseran 12″ terukur dalam 40 menit tanpa dithering, berapa elongasi per sub-frame berdurasi 4 menit? Latihan mengubah: Mengapa Off-Axis Guider hampir sepenuhnya kebal terhadap lenturan antara tabung guide scope dan tabung utama?</p>
<h4>Batas Cakupan</h4><p>Membahas diagnosis dan solusi pemasangan mekanis lapangan untuk flexure, bukan analisis elemen hingga struktur tabung.</p>
<h4>Keterkaitan</h4><p>Menjadi pertimbangan utama saat memilih guide scope atau OAG pada Bab 6B.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding).</p>
</details>
<details>
<summary><h3>E. Evaluasi Anggaran Galat Pelacakan Total (RMS) terhadap Skala Piksel</h3></summary>
<p><strong>Catatan:</strong> Kualitas bintang ditentukan oleh total kesalahan pelacakan RMS, seeing atmosfer, dan skala piksel kamera utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kecukupan RMS autoguiding (detik busur) agar FWHM bintang tidak melebar signifikan.</p>
<h4>Poin bahasan</h4><p>Ketajaman bintang merupakan gabungan kuadrat seeing atmosfer, difraksi/optika, dan galat pelacakan RMS. Jika galat RMS jauh di bawah setengah skala piksel dan seeing lokal, citra tidak dibatasi mount. Rasio RMS RA dan Dec yang timpang menandakan masalah pada satu sumbu.</p>
<h4>Definisi &amp; notasi</h4><p>σ<sub>RA</sub>, σ<sub>Dec</sub>: galat RMS sumbu RA dan Deklinasi (″); σ<sub>tot</sub> = √(σ<sub>RA</sub><sup>2</sup> + σ<sub>Dec</sub><sup>2</sup>): galat RMS total (″); s<sub>p</sub>: skala piksel kamera utama (″/piksel); FWHM<sub>seeing</sub>: ukuran seeing atmosfer (″).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung σ<sub>tot</sub> = √(σ<sub>RA</sub><sup>2</sup> + σ<sub>Dec</sub><sup>2</sup>). 2) Bandingkan σ<sub>tot</sub> dengan s<sub>p</sub>: target ideal σ<sub>tot</sub> ≤ 0,5 × s<sub>p</sub> (atau ≤ 1/3 × FWHM<sub>seeing</sub>). 3) Periksa rasio σ<sub>RA</sub>/σ<sub>Dec</sub>: rasio 0,7–1,4 menghasilkan bintang bulat, sedangkan rasio &gt; 2 menghasilkan bintang lonjong.</p>
<h4>Contoh &amp; latihan</h4><p>Rig berskala piksel s<sub>p</sub> = 1,2″/piksel bekerja pada seeing 2,4″. Log autoguider mencatat σ<sub>RA</sub> = 0,48″ dan σ<sub>Dec</sub> = 0,36″, sehingga σ<sub>tot</sub> = √(0,48<sup>2</sup> + 0,36<sup>2</sup>) = 0,60″. Nilai ini tepat 0,5 × s<sub>p</sub> dan seperempat seeing; rasio σ<sub>RA</sub>/σ<sub>Dec</sub> = 1,33 menghasilkan bintang bulat dan tajam. Latihan meniru: Hitung σ<sub>tot</sub> dan rasio sumbu jika σ<sub>RA</sub> = 0,80″ dan σ<sub>Dec</sub> = 0,60″ pada s<sub>p</sub> = 1,5″/piksel. Latihan mengubah: Apa dampak pada bentuk bintang jika σ<sub>tot</sub> = 0,60″, σ<sub>RA</sub> = 0,59″, dan σ<sub>Dec</sub> = 0,10″?</p>
<h4>Batas Cakupan</h4><p>Membahas evaluasi statistik pelacakan lapangan dalam detik busur, bukan pengolahan citra lanjutan.</p>
<h4>Keterkaitan</h4><p>Menjadi tolok ukur penyetelan autoguider pada Bab 6–7 dan analisis bentuk bintang pada Bab 18A.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Tracking error); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Prinsip Autoguiding dan Arsitektur Perangkat Keras</h2></summary>
<p><strong>Catatan:</strong> Autoguiding menutup celah mekanis mount dengan mengukur posisi bintang secara berkala dan mengirim pulsa koreksi kecil secara otomatis.</p>
<details>
<summary><h3>A. Loop Umpan Balik Tertutup: Kamera Pemandu, Perangkat Lunak, dan Mount</h3></summary>
<p><strong>Catatan:</strong> Kecepatan dan kestabilan loop kontrol bergantung pada jeda paparan, perhitungan sentroid, dan respons mekanis mount.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alur kerja tertutup autoguiding dari akuisisi citra pemandu hingga pengiriman perintah gerak ke motor mount.</p>
<h4>Poin bahasan</h4><p>Kamera pemandu mengambil eksposur singkat (1–4 s) secara berulang. Perangkat lunak menghitung pusat massa cahaya (sentroid) bintang pemandu hingga ketelitian sub-piksel (~0,05–0,1 piksel). Selisih posisi dari titik kunci diubah melalui matriks kalibrasi menjadi durasi pulsa koreksi RA dan Deklinasi.</p>
<h4>Definisi &amp; notasi</h4><p>Δx, Δy: pergeseran sentroid di sensor pemandu (piksel); Δα, Δδ: galat sudut pada sumbu langit (″); t<sub>pulsa</sub>: durasi perintah gerak motor (ms); v<sub>g</sub>: laju guiding mount (″/s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur pergeseran sentroid sub-piksel Δx, Δy dan konversi ke sumbu RA/Dec memakai sudut rotasi hasil kalibrasi. 2) Hitung koreksi mentah t<sub>pulsa</sub>(ms) = 1.000 × (galat_sudut / v<sub>g</sub>). 3) Kalikan dengan faktor aggressiveness (0,5–0,8) agar loop tidak berosilasi akibat seeing.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kecepatan guiding v<sub>g</sub> = 0,5 × 15,04 = 7,52″/s, bintang pemandu menyimpang sejauh 1,13″ di sumbu RA. Koreksi penuh memerlukan 1.000 × (1,13 / 7,52) ≈ 150 ms. Dengan aggressiveness 0,70, perangkat lunak mengirim pulsa t<sub>pulsa</sub> = 0,70 × 150 = 105 ms agar gerakan lebih teredam. Latihan meniru: Hitung durasi pulsa dengan aggressiveness 0,60 untuk galat 1,50″ pada v<sub>g</sub> = 7,52″/s. Latihan mengubah: Mengapa koreksi penuh 100% (aggressiveness 1,0) sering memperburuk grafik guiding di malam ber-seeing buruk?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip sistem kendali operasional autoguiding di lapangan, bukan teori kontrol PID matematis lanjut.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan pemilihan perangkat keras subbab B–E dan penyetelan parameter pada Bab 7.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 9, §9.7; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
<details>
<summary><h3>B. Guide Scope Paralel vs Off-Axis Guider (OAG)</h3></summary>
<p><strong>Catatan:</strong> Guide scope luas memudahkan menemukan bintang; OAG memantau optik utama langsung tanpa lenturan diferensial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kelebihan, keterbatasan, dan kriteria memilih guide scope paralel atau Off-Axis Guider (OAG).</p>
<h4>Poin bahasan</h4><p>Guide scope dipasang paralel di atas atau samping teleskop utama. Ringan dan berfokus pendek, alat ini mudah menemukan bintang terang, tetapi rentan lenturan diferensial. OAG mengambil sedikit cahaya dari tepi kerucut optik teleskop utama melalui prisma kecil. Bebas lenturan diferensial dan pergeseran cermin, tetapi medannya sempit.</p>
<h4>Definisi &amp; notasi</h4><p>f<sub>utama</sub>: panjang fokus teleskop utama (mm); f<sub>g</sub>: panjang fokus pemandu (mm); FOV<sub>OAG</sub>: bidang pandang prisma OAG; B<sub>prisma</sub>: ukuran sisi prisma OAG (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Evaluasi f<sub>utama</sub> dan tipe teleskop: refraktor pendek (f ≤ 600 mm) cocok dengan guide scope kaku; SCT/RC bercermin bergerak atau f ≥ 800 mm sangat disarankan memakai OAG. 2) Pada OAG, posisikan prisma sejajar sisi panjang sensor utama dan sedekat mungkin ke sumbu optik tanpa membayangi sensor. 3) Pastikan jarak optik kamera pemandu dan utama parfokal pada OAG.</p>
<h4>Contoh &amp; latihan</h4><p>Teleskop SCT dengan f<sub>utama</sub> = 2.000 mm memiliki cermin primer yang perlahan bergeser saat sudut elevasi berubah. Guide scope paralel 200 mm tidak mendeteksi pergeseran ini, sedangkan OAG yang menerima cahaya tepat di belakang korektor/reducer langsung menangkap dan mengoreksinya. Latihan meniru: Pada prisma OAG 8 × 8 mm dengan f<sub>utama</sub> = 1.000 mm, berapa perkiraan sudut medan (dalam menit busur) yang dipantau prisma? Latihan mengubah: Mengapa bintang pada prisma OAG di tepi medan sering berbentuk koma atau astigmatisme, dan apakah itu mengganggu sentroid?</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan arsitektur sistem pemandu lapangan, bukan rancangan optik prisma atau korektor teleskop.</p>
<h4>Keterkaitan</h4><p>Menjawab masalah lenturan diferensial Bab 5D dan memengaruhi skala piksel pemandu di subbab C.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding).</p>
</details>
<details>
<summary><h3>C. Pemilihan Kamera Pemandu dan Skala Piksel Pemandu vs Utama</h3></summary>
<p><strong>Catatan:</strong> Kamera pemandu monokrom lebih peka daripada kamera berwarna untuk menangkap bintang redup pada OAG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio skala piksel pemandu terhadap utama agar sentroid tetap teliti.</p>
<h4>Poin bahasan</h4><p>Kamera pemandu monokrom tanpa matriks Bayer mengumpulkan cahaya di seluruh piksel tanpa kehilangan transmisi filter warna. Perangkat lunak modern menentukan sentroid hingga 0,1 piksel, sehingga skala piksel pemandu boleh lebih kasar daripada kamera utama selama rasionya wajar (umumnya ≤ 4:1 hingga 5:1).</p>
<h4>Definisi &amp; notasi</h4><p>s<sub>utama</sub> = 206,265 × p<sub>u</sub> / f<sub>u</sub>: skala piksel kamera utama (″/piksel); s<sub>g</sub> = 206,265 × p<sub>g</sub> / f<sub>g</sub>: skala piksel kamera pemandu (″/piksel); R<sub>skala</sub> = s<sub>g</sub> / s<sub>utama</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung s<sub>utama</sub> dan s<sub>g</sub>. 2) Hitung R<sub>skala</sub> = s<sub>g</sub> / s<sub>utama</sub>; jaga R<sub>skala</sub> ≤ 4–5 (atau ≤ 3 bila fokus utama sangat panjang). 3) Dengan akurasi sentroid ε<sub>cent</sub> ≈ 0,1 piksel, batas resolusi deteksi langit adalah ε<sub>cent</sub> × s<sub>g</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Kamera utama (p<sub>u</sub> = 3,76 μm) pada teleskop f<sub>u</sub> = 500 mm memiliki s<sub>utama</sub> = 206,265 × 3,76 / 500 ≈ 1,55″/piksel. Guide scope f<sub>g</sub> = 160 mm dengan kamera pemandu p<sub>g</sub> = 3,75 μm memiliki s<sub>g</sub> = 206,265 × 3,75 / 160 ≈ 4,83″/piksel. Rasio R<sub>skala</sub> = 4,83 / 1,55 ≈ 3,12 : 1; akurasi sentroid 0,1 piksel setara 0,48″ (kurang dari sepertiga piksel utama). Latihan meniru: Hitung s<sub>utama</sub>, s<sub>g</sub>, dan R<sub>skala</sub> jika f<sub>u</sub> = 800 mm (p<sub>u</sub> = 4,5 μm) dipandu guide scope f<sub>g</sub> = 240 mm (p<sub>g</sub> = 3,75 μm). Latihan mengubah: Mengapa binning 2×2 pada kamera pemandu OAG membantu meskipun skala piksel dua kali lebih kasar?</p>
<h4>Batas Cakupan</h4><p>Membahas kesesuaian skala piksel pemandu dan utama di lapangan, bukan fisika internal sensor kamera (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menentukan pemilihan bintang pemandu pada subbab D.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Parameters of common sensors & Autoguiding); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 9, §9.7.</p>
</details>
<details>
<summary><h3>D. Syarat Bintang Pemandu: SNR, Saturasi, dan Pemilihan Multi-Star</h3></summary>
<p><strong>Catatan:</strong> Bintang pemandu yang terlalu redup hilang oleh derau, sedangkan yang jenuh menggeser posisi sentroid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih bintang pemandu dengan SNR memadai tanpa saturasi serta memanfaatkan fitur multi-star guiding.</p>
<h4>Poin bahasan</h4><p>Bintang pemandu ideal memiliki SNR di atas 15–20 dan puncak ADU di bawah batas jenuh kamera agar profilnya simetris untuk perhitungan sentroid. Multi-star guiding melacak hingga selusin bintang sekaligus dan merata-ratakan pergeseran posisi sehingga fluktuasi seeing acak tiap bintang saling meniadakan.</p>
<h4>Definisi &amp; notasi</h4><p>SNR<sub>g</sub>: rasio sinyal-terhadap-derau bintang pemandu; N<sub>*</sub>: jumlah bintang yang dilacak serentak pada multi-star guiding; σ<sub>seeing</sub>: jitter posisi satu bintang akibat seeing (″).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan pustaka dark atau bad-pixel map pada perangkat lunak pemandu agar hot pixel tidak terkira bintang. 2) Pilih bintang dengan SNR<sub>g</sub> ≥ 15 dan tidak mencapai puncak saturasi (flat-top). 3) Aktifkan multi-star guiding bila tersedia; untuk N<sub>*</sub> bintang independen, pengurangan jitter seeing mendekati faktor 1 / √N<sub>*</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika seeing atmosfer menggeser sentroid satu bintang pemandu secara acak dengan simpangan baku σ<sub>seeing</sub> = 0,60″ dari frame ke frame, penggunaan multi-star guiding dengan N<sub>*</sub> = 9 bintang independen menekan kontribusi jitter seeing rata-rata menjadi ≈ 0,60 / √9 = 0,20″, mencegah autoguider mengejar turbulensi udara. Latihan meniru: Berapa penurunan jitter seeing jika jumlah bintang pemandu naik dari 1 menjadi 16 bintang? Latihan mengubah: Mengapa mengambil dark library kamera pemandu penting sebelum memilih bintang pemandu otomatis?</p>
<h4>Batas Cakupan</h4><p>Membahas kriteria pemilihan bintang dan konfigurasi perangkat lunak pemandu di lapangan.</p>
<h4>Keterkaitan</h4><p>Berkaitan langsung dengan pengaturan waktu eksposur pemandu pada Bab 7C.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 9, §§9.7.1–9.7.2; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking.</p>
</details>
<details>
<summary><h3>E. Kabel ST-4 vs Pulse Guiding (ASCOM/INDI) dan Latensi Perintah</h3></summary>
<p><strong>Catatan:</strong> Pulse guiding lewat komputer otomatis mengetahui koordinat deklinasi dan sisi pier tanpa kabel tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan perangkat keras ST-4 dengan Pulse Guiding berbasis perangkat lunak serta dampaknya pada kalibrasi.</p>
<h4>Poin bahasan</h4><p>Port ST-4 mengirim sinyal kontak opto-isolator empat arah langsung ke mount tanpa umpan balik posisi langit. Karena itu, pemandu tidak mengetahui deklinasi target atau kejadian meridian flip. Pulse guiding mengirim perintah durasi lewat kabel USB/serial yang sama dengan kendali mount, membaca deklinasi secara real-time, lalu menskalakan kecepatan RA.</p>
<h4>Definisi &amp; notasi</h4><p>v<sub>RA</sub>(δ) = v<sub>g</sub> × cos(δ): kecepatan sudut tampak koreksi RA di langit pada deklinasi δ; t<sub>lat</sub>: latensi komunikasi perintah (ms).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada ST-4, perpindahan ke target dengan deklinasi δ sangat berbeda menuntut kalibrasi ulang karena perangkat lunak tidak membaca δ. 2) Pulse Guiding otomatis mengompensasi faktor cos(δ) dan status meridian flip dari driver mount. 3) Hindari memakai kabel ST-4 dan Pulse Guiding bersamaan agar perintah tidak konflik.</p>
<h4>Contoh &amp; latihan</h4><p>Kalibrasi di ekuator (δ = 0°, cos 0° = 1) dengan kecepatan 7,52″/s, lalu rig diarahkan ke target berdeklinasi δ = 60° (cos 60° = 0,50). Kecepatan sudut tampak di langit turun setengah menjadi 3,76″/s. Pulse guiding otomatis menggandakan durasi pulsa RA (faktor 1/cos 60° = 2), sedangkan ST-4 tanpa data deklinasi under-correct sebesar 50%. Latihan meniru: Berapa faktor penskalaan durasi pulsa RA saat berpindah dari δ = 0° ke δ = 45°? Latihan mengubah: Apa risiko fisik dan perangkat lunak jika kabel ST-4 tetap terpasang saat driver Pulse Guiding aktif?</p>
<h4>Batas Cakupan</h4><p>Membahas antarmuka sinyal pengendalian mount lapangan, bukan protokol komunikasi serial tingkat rendah.</p>
<h4>Keterkaitan</h4><p>Menentukan prosedur kalibrasi autoguider pada Bab 7A.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 9, §9.7.3; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Kalibrasi Autoguider dan Penyetelan Parameter Kontrol</h2></summary>
<p><strong>Catatan:</strong> Kalibrasi yang akurat dan penyetelan parameter kontrol menjaga koreksi pemanduan tetap stabil tanpa mengejar turbulensi atmosfer.</p>
<details>
<summary><h3>A. Prosedur Kalibrasi Sumbu RA dan Deklinasi</h3></summary>
<p><strong>Catatan:</strong> Perangkat lunak pemandu mengukur sudut rotasi kamera pemandu dan laju respons mount pada kedua sumbu sebelum koreksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkalibrasi autoguider agar perintah pulsa akurat memetakan pergerakan bintang pada sensor pemandu.</p>
<h4>Poin bahasan</h4><p>Kalibrasi menggerakkan mount ke timur, barat, utara, dan selatan dengan langkah pulsa terukur. Lokasi ideal dekat ekuator langit dan meridian lokal. Sudut ortogonalitas jauh dari 90° menandakan backlash deklinasi atau gangguan angin.</p>
<h4>Definisi &amp; notasi</h4><p>L<sub>langkah</sub>: pergeseran bintang per langkah kalibrasi (piksel); N<sub>langkah</sub>: jumlah langkah kalibrasi per arah; θ<sub>ort</sub>: sudut antara vektor kalibrasi RA dan Dec (°); v<sub>guide</sub>: laju pemanduan (kelipatan laju sideris).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih laju pemanduan v<sub>guide</sub> = 0,5× hingga 0,75× laju sideris. 2) Arahkan teleskop ke deklinasi |Dec| ≤ 20° dekat meridian untuk memaksimalkan pergerakan RA. 3) Atur durasi langkah agar pergeseran total 15–25 piksel dalam 8–12 langkah, lalu pastikan θ<sub>ort</sub> mendekati 90°.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan skala piksel pemandu 2,5"/piksel dan v<sub>guide</sub> = 0,5× (7,5"/s), pergeseran per detik 7,5 / 2,5 = 3,0 piksel/s. Untuk 21 piksel dalam 10 langkah, dibutuhkan 2,1 piksel/langkah atau durasi 2,1 / 3,0 = 0,70 s (700 ms). Latihan meniru: Hitung durasi langkah kalibrasi dengan skala piksel pemandu 3,0"/piksel, v<sub>guide</sub> = 0,5×, dan target 24 piksel dalam 12 langkah. Latihan mengubah: Mengapa kalibrasi dekat kutub langit (|Dec| &gt; 75°) sering gagal atau menghasilkan vektor RA sangat pendek?</p>
<h4>Batas Cakupan</h4><p>Membahas kalibrasi perangkat lunak pemandu lapangan, bukan teori kontrol PID industri.</p>
<h4>Keterkaitan</h4><p>Melanjutkan arsitektur perangkat keras pemandu Bab 6 dan mendasari penyetelan parameter kontrol pada subbab B.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking.</p>
</details>
<details>
<summary><h3>B. Parameter Kontrol: Aggressiveness, Hysteresis, dan Min Motion</h3></summary>
<p><strong>Catatan:</strong> Koreksi yang terlalu agresif membuat mount berosilasi, sedangkan koreksi terlalu lemah membiarkan error menumpuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyetel aggressiveness, hysteresis, dan ambang gerak minimum agar respons pemandu halus dan teredam.</p>
<h4>Poin bahasan</h4><p>Aggressiveness menentukan persentase kesalahan terukur yang langsung dikoreksi pada siklus berikutnya. Hysteresis mempertahankan sebagian riwayat koreksi sebelumnya untuk meredam reaksi berlebihan. Min motion mencegah mount bereaksi terhadap fluktuasi acak kecil.</p>
<h4>Definisi &amp; notasi</h4><p>A<sub>gg</sub>: aggressiveness (0–100%); H<sub>ys</sub>: bobot hysteresis (0–100%); d<sub>min</sub>: ambang gerak minimum (piksel); e<sub>k</sub>: deviasi posisi bintang pada langkah ke-k (piksel).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Mulai dengan A<sub>gg</sub> = 60–75% dan H<sub>ys</sub> = 10–20%. 2) Hitung koreksi dasar: K<sub>k</sub> = A<sub>gg</sub> · [(1 − H<sub>ys</sub>) · e<sub>k</sub> + H<sub>ys</sub> · K<sub>k−1</sub>]. 3) Terapkan koreksi hanya jika |e<sub>k</sub>| &gt; d<sub>min</sub>, dengan d<sub>min</sub> sedikit di bawah 0,15–0,25 piksel tergantung skala.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A<sub>gg</sub> = 70%, H<sub>ys</sub> = 10%, koreksi sebelumnya K<sub>k−1</sub> = 0,30 piksel, dan error terukur e<sub>k</sub> = 0,50 piksel (di atas d<sub>min</sub> = 0,15 piksel), maka K<sub>k</sub> = 0,70 · (0,90 · 0,50 + 0,10 · 0,30) = 0,70 · 0,48 = 0,336 piksel. Latihan meniru: Hitung K<sub>k</sub> bila A<sub>gg</sub> = 60%, H<sub>ys</sub> = 20%, e<sub>k</sub> = 0,40 piksel, dan K<sub>k−1</sub> = 0,25 piksel. Latihan mengubah: Apa gejala pada grafik pemandu jika A<sub>gg</sub> disetel 100% pada mount dengan backlash atau seeing buruk?</p>
<h4>Batas Cakupan</h4><p>Membahas parameter standar perangkat lunak pemandu amatir (seperti PHD2), bukan desain penggerak servo.</p>
<h4>Keterkaitan</h4><p>Berkaitan langsung dengan pemilihan durasi eksposur pemandu pada subbab C agar seeing tidak mendominasi e<sub>k</sub>.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 9, §9.7.</p>
</details>
<details>
<summary><h3>C. Pengaruh Seeing terhadap Eksposur Pemandu (1–4 Detik)</h3></summary>
<p><strong>Catatan:</strong> Eksposur pemandu yang terlalu singkat mengejar kilauan atmosfer, bukan pergeseran mekanis mount.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih durasi eksposur kamera pemandu antara 1–4 detik untuk merata-ratakan efek seeing tanpa memperlambat koreksi.</p>
<h4>Poin bahasan</h4><p>Turbulensi atmosfer menggeser centroid bintang dalam skala waktu sepersekian detik. Eksposur pemandu 0,5 detik menangkap lonjakan seeing tersebut dan memicu koreksi palsu. Eksposur 2–3 detik merata-ratakan seeing, namun eksposur terlalu lama dapat terlambat mengoreksi error periodik cepat.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>guide</sub>: durasi eksposur pemandu (s); σ<sub>seeing</sub>: simpangan baku centroid akibat seeing ("); SNR<sub>g</sub>: rasio sinyal-terhadap-derau bintang pemandu.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk worm-gear mount konvensional, gunakan t<sub>guide</sub> = 2,0–3,5 s. 2) Untuk harmonic-drive mount dengan error cepat namun halus, gunakan t<sub>guide</sub> = 0,5–1,5 s dengan multi-star guiding. 3) Pastikan SNR<sub>g</sub> ≥ 15–20 tanpa membuat bintang jenuh.</p>
<h4>Contoh &amp; latihan</h4><p>Pada langit dengan seeing 2,5", eksposur 0,5 s menghasilkan RMS pemandu 1,15" karena mengejar atmosfer. Setelah t<sub>guide</sub> dinaikkan ke 2,5 s, fluktuasi seeing terata-ratakan sehingga RMS turun menjadi 0,68". Latihan meniru: Kapan Anda memilih t<sub>guide</sub> = 1,0 s dibanding 3,0 s saat melihat grafik RA bergelombang cepat vs acak simetris? Latihan mengubah: Mengapa multi-star guiding memperbolehkan eksposur pemandu sedikit lebih pendek daripada pemanduan bintang tunggal?</p>
<h4>Batas Cakupan</h4><p>Membahas pengaruh praktis seeing pada pemanduan, bukan teori optika adaptif profesional.</p>
<h4>Keterkaitan</h4><p>Melengkapi parameter kontrol subbab B dan menjadi syarat sebelum mengatur strategi deklinasi pada subbab D.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking.</p>
</details>
<details>
<summary><h3>D. Koreksi Deklinasi: North/South Only vs Resist Switch</h3></summary>
<p><strong>Catatan:</strong> Karena penyimpangan deklinasi berasal dari kesalahan polar alignment, arah drift cenderung konsisten ke satu sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih mode koreksi deklinasi searah atau resist-switch untuk meminimalkan dampak backlash roda gigi deklinasi.</p>
<h4>Poin bahasan</h4><p>Sumbu deklinasi diam selama pelacakan ideal dan hanya bergerak mengoreksi polar alignment error (PAE). Jika koreksi berbalik arah terus-menerus, mount menghabiskan waktu di celah backlash. Mode Resist Switch hanya membalik arah setelah beberapa deviasi berturut-turut melewati ambang.</p>
<h4>Definisi &amp; notasi</h4><p>PAE: kesalahan penyelarasan kutub ('); t<sub>bl</sub>: waktu jeda untuk melintasi backlash (s); mode Dec: Auto, North Only, South Only, Resist Switch.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Amati grafik Dec selama 2 menit dengan koreksi Dec dimatikan untuk melihat arah drift murni. 2) Jika drift konsisten ke utara dan berbalik ke selatan hanya akibat seeing, aktifkan koreksi satu arah atau Resist Switch. 3) Nilai kecenderungan arah: hanya balik arah jika 3 sampel berurutan menyimpang &gt; d<sub>min</sub> ke sisi berlawanan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika polar alignment meleset 3', bintang pemandu drift ke utara secara konstan. Menggunakan mode Auto membuat hembusan angin ke selatan memicu pulsa selatan yang masuk celah backlash 1,5 s. Mengunci ke North Only menghilangkan osilasi balik sehingga RMS Dec turun dari 0,95" ke 0,42". Latihan meniru: Bagaimana langkah menentukan apakah harus memilih North Only atau South Only di lapangan? Latihan mengubah: Mengapa setelah meridian flip arah drift deklinasi yang memerlukan koreksi dapat berbalik?</p>
<h4>Batas Cakupan</h4><p>Berfokus pada strategi perangkat lunak mengatasi backlash deklinasi, bukan pembongkaran mekanis mount (Bab 5).</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan konsep backlash dari Bab 5D ke pengaturan pemandu dan berlanjut ke dithering pada subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Autoguiding and Tracking; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding).</p>
</details>
<details>
<summary><h3>E. Dithering Antar-Subframe untuk Meredam Noise Pola Tetap</h3></summary>
<p><strong>Catatan:</strong> Menggeser bidikan beberapa piksel antar-subframe memutus korelasi posisi bintang dengan cacat tetap sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan amplitudo, frekuensi, dan waktu tenang (settle time) dithering untuk menghilangkan fixed-pattern noise saat stacking.</p>
<h4>Poin bahasan</h4><p>Piksel panas dan walking noise membentuk garis sejajar jika kamera tidak bergeser antar-eksposur. Dithering menggeser mount secara acak beberapa piksel kamera utama setiap 1–5 subframe. Tunggu hingga error pemandu kembali di bawah ambang sebelum eksposur berikutnya.</p>
<h4>Definisi &amp; notasi</h4><p>Δp<sub>main</sub>: geseran dither kamera utama (piksel); Δp<sub>guide</sub>: geseran ekuivalen kamera pemandu (piksel); s<sub>main</sub>, s<sub>guide</sub>: skala piksel masing-masing kamera ("/piksel); t<sub>settle</sub>: waktu tunggu stabil (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Rasio skala: Δp<sub>guide</sub> = Δp<sub>main</sub> · (s<sub>main</sub> / s<sub>guide</sub>). 2) Pilih Δp<sub>main</sub> 8–15 piksel untuk sensor berwarna (OSC) agar pola Bayer ikut bergeser. 3) Tetapkan batas settle, misalnya &lt; 0,5 piksel pemandu selama minimal 5–8 s.</p>
<h4>Contoh &amp; latihan</h4><p>Kamera utama memiliki s<sub>main</sub> = 1,2"/piksel dan kamera pemandu s<sub>guide</sub> = 3,6"/piksel. Untuk Δp<sub>main</sub> = 12 piksel (14,4"), perintah dither pemandu sebesar Δp<sub>guide</sub> = 12 · (1,2 / 3,6) = 4,0 piksel. Latihan meniru: Hitung Δp<sub>guide</sub> untuk Δp<sub>main</sub> = 10 piksel, s<sub>main</sub> = 1,5"/piksel, dan s<sub>guide</sub> = 3,0"/piksel. Latihan mengubah: Apa kerugian dither setiap subframe pendek 15 detik dibanding setiap 4–5 subframe?</p>
<h4>Batas Cakupan</h4><p>Membahas dithering di sisi akuisisi rig, bukan algoritma sigma clipping saat pengolahan (Bab 14C).</p>
<h4>Keterkaitan</h4><p>Menutup bahasan autoguiding (Bab 6–7) dan menjadi prasyarat mengurangi walking noise saat stacking di Bab 14.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Autoguiding); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Sequencing, Automation and Scripting.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Koneksi Optik, Backfocus, dan Korektor Medan</h2></summary>
<p><strong>Catatan:</strong> Koneksi mekanis yang kaku dan jarak backfocus yang presisi menentukan apakah bintang di sudut bingkai tetap bulat atau melar.</p>
<details>
<summary><h3>A. T-Ring, Adapter Bayonet, dan Standar Ulir M42/M48/M54</h3></summary>
<p><strong>Catatan:</strong> Diameter ulir yang tepat mencegah vignetting mekanis pada sensor APS-C dan full-frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih standar ulir T-ring, M42, M48, atau M54 dan menyusun rantai adapter optik bebas selip.</p>
<h4>Poin bahasan</h4><p>DSLR memakai T-ring bayonet dengan jarak flensa tetap. Kamera astro dedikasi memakai spacer berulir M42 (T2), M48, atau M54. Sensor full-frame berdiagonal 43,3 mm memerlukan bukaan bersih minimal M48 atau M54 agar tepi ulir tidak membayangi.</p>
<h4>Definisi &amp; notasi</h4><p>D<sub>ulir</sub>: diameter nominal ulir (mm); D<sub>clear</sub>: diameter bukaan bersih internal (mm); d<sub>diag</sub>: diagonal sensor (mm); BFD<sub>cam</sub>: jarak flensa ke sensor kamera (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan D<sub>clear</sub> &gt; d<sub>diag</sub> dekat sensor. 2) Untuk DSLR, gunakan BFD<sub>cam</sub> standar (misal Canon EF 44,0 mm, Nikon F 46,5 mm) ditambah ketebalan T-ring (umumnya 11,0 mm, total 55,0 mm untuk M42/M48 T-mount). 3) Hindari nosepiece licin dengan satu sekrup pengunci jika tersedia sambungan berulir.</p>
<h4>Contoh &amp; latihan</h4><p>Kamera Canon EF (BFD<sub>cam</sub> = 44,0 mm) dengan T-ring M48 setebal 11,0 mm menghasilkan jarak mekanis 44,0 + 11,0 = 55,0 mm. Pada sensor full-frame (d<sub>diag</sub> = 43,3 mm), ulir M42 (D<sub>clear</sub> ≈ 38 mm) memicu vignetting keras; pilih M48 (D<sub>clear</sub> ≈ 44 mm) atau M54. Latihan meniru: Berapa ketebalan T-ring standar untuk kamera Nikon F (BFD = 46,5 mm) agar jarak total ke ulir T2 mencapai 55,0 mm? Latihan mengubah: Mengapa sambungan ulir lebih tahan terhadap pergeseran sumbu optik (tilt) daripada nosepiece 2 inci bersekrup?</p>
<h4>Batas Cakupan</h4><p>Membahas antarmuka mekanis standar rangkaian kamera-teleskop, bukan pembuatan optik lensa.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar ukuran mekanis sebelum menghitung backfocus korektor pada subbab B dan pergeseran kaca filter pada subbab D.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 1, §1.5 &amp; Bab 7, §7.5; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup.</p>
</details>
<details>
<summary><h3>B. Jarak Backfocus Field Flattener dan Coma Corrector</h3></summary>
<p><strong>Catatan:</strong> Korektor medan dirancang bekerja pada satu jarak spesifik dari bidang belakangnya ke permukaan sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dan merakit susunan spacer agar jarak optik dari korektor ke sensor tepat memenuhi spesifikasi pabrik.</p>
<h4>Poin bahasan</h4><p>Refraktor mengalami kelengkungan medan, sedangkan reflektor Newton mengalami koma di tepi bingkai. Field flattener dan coma corrector membutuhkan jarak backfocus spesifik, umumnya 55 mm atau lebih. Kesalahan jarak 1–2 mm saja sudah mendistorsi bintang di keempat sudut.</p>
<h4>Definisi &amp; notasi</h4><p>BFD<sub>spec</sub>: jarak backfocus target korektor (mm); BFD<sub>cam</sub>: jarak sensor dari muka kamera (mm); L<sub>acc</sub>: panjang optik aksesori seperti OAG dan filter wheel (mm); L<sub>spacer</sub>: panjang total cincin ekstensi (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun persamaan jarak mekanis: BFD<sub>target</sub> = BFD<sub>cam</sub> + L<sub>acc</sub> + L<sub>spacer</sub>. 2) Hitung kebutuhan spacer: L<sub>spacer</sub> = BFD<sub>target</sub> − (BFD<sub>cam</sub> + L<sub>acc</sub>). 3) Tambahkan koreksi ketebalan kaca filter bila ada (lihat subbab D).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah field flattener mensyaratkan BFD<sub>spec</sub> = 55,0 mm. Kamera astro memiliki BFD<sub>cam</sub> = 17,5 mm, OAG setebal 16,5 mm, dan filter drawer 17,0 mm, total terpakai 51,0 mm, maka L<sub>spacer</sub> = 55,0 − 51,0 = 4,0 mm. Latihan meniru: Hitung L<sub>spacer</sub> jika BFD<sub>spec</sub> = 55,0 mm, BFD<sub>cam</sub> = 6,5 mm, filter wheel 20,0 mm, dan OAG 16,5 mm. Latihan mengubah: Apa yang terjadi pada fokus bintang sudut jika Anda memasang spacer lebih panjang 3 mm dari spesifikasi?</p>
<h4>Batas Cakupan</h4><p>Membahas perakitan jarak kerja korektor medan komersial, bukan perancangan optik multi-elemen (Buku 10).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk mendiagnosis kesalahan jarak pada subbab C dan pengaruh kaca filter pada subbab D.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Sensor size and field of view).</p>
</details>
<details>
<summary><h3>C. Diagnosis Backfocus Terlalu Dekat vs Terlalu Jauh dari Bentuk Bintang Sudut</h3></summary>
<p><strong>Catatan:</strong> Arah pemanjangan bintang di keempat sudut bingkai langsung memberi tahu apakah sensor terlalu dekat atau terlalu jauh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca pola bintang sudut untuk menentukan arah dan besar penyesuaian jarak backfocus.</p>
<h4>Poin bahasan</h4><p>Bintang tengah bingkai tetap bulat saat fokus terbaik, tetapi bintang sudut menunjukkan pola simetris jika backfocus meleset. Jika sensor terlalu dekat ke flattener, bintang sudut memanjang secara radial mengarah ke pusat bingkai. Jika sensor terlalu jauh, bintang sudut membentuk busur melingkar (tangensial) mengelilingi pusat.</p>
<h4>Definisi &amp; notasi</h4><p>Pola radial: sumbu panjang bintang mengarah ke pusat sensor; Pola tangensial: sumbu panjang bintang tegak lurus jari-jari dari pusat; ΔL: koreksi tebal spacer (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Fokuskan bintang tepat di pusat bingkai lalu ambil eksposur uji 10–15 s. 2) Periksa keempat sudut pada pembesaran 100%. 3) Jika semua sudut memanjang radial (seperti masuk ke terowongan): tambah spacer (+0,5 hingga +1,0 mm); jika semua sudut memanjang melingkar/tangensial: kurangi spacer (−0,5 hingga −1,0 mm).</p>
<h4>Contoh &amp; latihan</h4><p>Pada uji bingkai refraktor f/6 dengan flattener, bintang di pusat memiliki FWHM 2,2 piksel, tetapi keempat sudut menunjukkan bintang melengkung tangensial mengelilingi tengah. Sesuai kaidah diagnosis, jarak sensor terlalu jauh, sehingga cincin spacer 1,0 mm dilepas dan diganti 0,5 mm hingga sudut bulat. Latihan meniru: Jika keempat sudut memanjang menunjuk ke pusat bingkai, tindakan mekanis apa yang harus dilakukan? Latihan mengubah: Bagaimana membedakan masalah backfocus murni dari tracking error pada satu uji eksposur?</p>
<h4>Batas Cakupan</h4><p>Membahas diagnosis visual simetris di empat sudut, bukan analisis interferometri gelombang.</p>
<h4>Keterkaitan</h4><p>Memvalidasi perakitan subbab B dan membedakannya dari masalah kemiringan bidang (tilt) pada subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
<details>
<summary><h3>D. Filter Wheel, Filter Drawer, dan Pergeseran Fokus Akibat Kaca Filter</h3></summary>
<p><strong>Catatan:</strong> Memasukkan substrat kaca filter ke dalam berkas cahaya konvergen menggeser titik fokus ke belakang sekitar sepertiga ketebalan kaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tambahan panjang backfocus mekanis yang diperlukan akibat ketebalan kaca filter dalam rangkaian optik.</p>
<h4>Poin bahasan</h4><p>Cahaya yang menembus kaca paralel mengalami pembiasan yang memanjangkan jalur fokus geometris. Oleh karena itu, jarak mekanis backfocus harus ditambah sekitar 1/3 ketebalan kaca filter. Penggantian filter dengan ketebalan berbeda juga menggeser fokus sehingga membutuhkan offset fokus.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>f</sub>: ketebalan fisik kaca filter (mm); n<sub>f</sub>: indeks bias kaca filter (sekitar 1,50); ΔBFD<sub>f</sub>: pergeseran titik fokus ke belakang (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan rumus pendekatan pergeseran fokus kaca sejajar: ΔBFD<sub>f</sub> = t<sub>f</sub> · (1 − 1/n<sub>f</sub>). 2) Untuk kaca optik standar n<sub>f</sub> ≈ 1,5, ΔBFD<sub>f</sub> ≈ t<sub>f</sub> / 3. 3) Tambahkan ΔBFD<sub>f</sub> ke BFD<sub>target</sub> mekanis saat memasang filter.</p>
<h4>Contoh &amp; latihan</h4><p>Filter Astronomik atau Baader dengan ketebalan t<sub>f</sub> = 2,0 mm dan n<sub>f</sub> = 1,52 menghasilkan ΔBFD<sub>f</sub> = 2,0 · (1 − 1/1,52) ≈ 0,68 mm (mendekati 2,0/3 = 0,67 mm). Jadi, jika BFD<sub>spec</sub> korektor adalah 55,0 mm tanpa filter, jarak mekanis optimal saat filter terpasang menjadi 55,0 + 0,68 = 55,68 mm. Latihan meniru: Hitung tambahan backfocus untuk filter setebal 3,0 mm dengan indeks bias 1,50. Latihan mengubah: Apa akibatnya terhadap posisi fokus jika Anda beralih dari filter 2 mm ke filter 3 mm tanpa melakukan refokus?</p>
<h4>Batas Cakupan</h4><p>Membahas pergeseran fokus aksial dan kompensasi backfocus filter, bukan kurva transmisi spektral filter.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan perhitungan spacer pada subbab B dan menjelaskan kebutuhan filter focus offset pada Bab 9.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Focusing).</p>
</details>
<details>
<summary><h3>E. Sensor Tilt, Kelenturan Focuser, dan Pemeriksaan Kerataan Bidang</h3></summary>
<p><strong>Catatan:</strong> Jika hanya satu sisi atau sudut bingkai tidak fokus sementara sisi berlawanan tajam, masalahnya tilt, bukan backfocus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi dan mengoreksi sensor tilt atau kelenturan mekanis focuser melalui peta FWHM sudut.</p>
<h4>Poin bahasan</h4><p>Backfocus salah bersifat simetris radial di keempat sudut; tilt asimetris dari satu tepi ke tepi lain. Penyebab tilt meliputi drawtube focuser kendur, sambungan adapter berat, atau muka sensor tidak sejajar. Pelat pengatur tilt (tilt plate) dengan 3 pasang sekrup dorong-tarik meratakan bidang.</p>
<h4>Definisi &amp; notasi</h4><p>FWHM&lt;sub&gt;sudut&lt;/sub&gt;: lebar penuh setengah maksimum bintang di sudut bingkai (\"); ΔFWHM: selisih ketajaman antar-sudut berlawanan; tilt: sudut kemiringan bidang sensor terhadap bidang fokus (°).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil citra uji; ukur FWHM di pusat dan keempat sudut. 2) Jika satu sisi (misal kiri) tajam dan sisi berlawanan (kanan) buram, buat kurva fokus tiap sisi untuk mengetahui arah kemiringan. 3) Putar sekrup pelat tilt pada sudut yang lebih buram sedikit demi sedikit, lalu uji ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Uji medan menunjukkan sudut kiri atas dan bawah memiliki FWHM 2,1\", sedangkan kanan atas dan bawah 3,8\". Memutar focuser masuk 100 mikron membuat sisi kanan menjadi 2,2\" dan kiri memburuk ke 3,6\", membuktikan sensor miring asimetris dan perlu penyesuaian tilt plate. Latihan meniru: Mengapa memutar kamera 90° dalam focuser membantu menentukan apakah tilt berasal dari kamera atau focuser teleskop? Latihan mengubah: Mengapa sistem optik cepat f/2,8 sangat sensitif terhadap tilt beberapa puluh mikron dibanding f/8?</p>
<h4>Batas Cakupan</h4><p>Membahas identifikasi dan koreksi tilt lapangan, bukan kalibrasi penuh kolimasi cermin primer reflektor (Buku 10).</p>
<h4>Keterkaitan</h4><p>Melengkapi diagnosis backfocus subbab C dan menjadi syarat sebelum automasi kurva-V autofocuser pada Bab 9.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Teknik Pemfokusan Presisi dan Stabilitas Fokus Termal</h2></summary>
<p><strong>Catatan:</strong> Ketajaman citra deep-sky bergantung pada pemfokusan awal yang presisi serta kompensasi pergeseran fokus akibat penurunan suhu malam.</p>
<details>
<summary><h3>A. Masker Bahtinov dan Pola Difraksi Fokus</h3></summary>
<p><strong>Catatan:</strong> Masker Bahtinov mengubah tugas mencari titik terkecil yang subjektif menjadi penyelarasan simetri tiga garis difraksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan masker Bahtinov pada bintang terang untuk mencapai titik fokus kritis secara cepat dan presisi.</p>
<h4>Poin bahasan</h4><p>Masker Bahtinov memiliki tiga kelompok celah dengan sudut berbeda yang menghasilkan pola X dan satu garis tengah. Saat posisi fokus tepat, garis difraksi tengah membelah persis simetris di tengah persilangan X. Kesalahan fokus menggeser garis tengah ke satu sisi dari titik potong.</p>
<h4>Definisi &amp; notasi</h4><p>CFZ: zona fokus kritis (μm); f/N: rasio fokal optik; λ: panjang gelombang acuan (~550 nm); p<sub>B</sub>: pergeseran garis tengah pola Bahtinov (piksel).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung batas zona fokus kritis: CFZ ≈ 2,2 · λ · N<sup>2</sup> (dengan λ dalam μm, hasil dalam μm). 2) Arahkan ke bintang bermagnitudo 1–3 dekat target, pasang masker, dan gunakan eksposur 1–3 s. 3) Putar focuser hingga garis tengah tepat simetris memotong X, lalu lepas masker sebelum akuisisi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada teleskop f/5 dengan λ = 0,55 μm, CFZ ≈ 2,2 · 0,55 · 5<sup>2</sup> = 30,25 μm. Mata telanjang di layar kamera sulit membedakan pergeseran 15 μm, tetapi pergeseran garis tengah pola Bahtinov langsung terlihat asimetris dengan resolusi lebih tajam dari CFZ. Latihan meniru: Hitung CFZ untuk teleskop f/4 dan f/8 pada λ = 0,55 μm. Latihan mengubah: Apa bencana sesi yang paling sering terjadi jika astrofotografer lupa melepas masker Bahtinov setelah selesai fokus?</p>
<h4>Batas Cakupan</h4><p>Membahas penggunaan praktis masker difraksi fokus, bukan teori difraksi Fraunhofer lengkap (Buku 10).</p>
<h4>Keterkaitan</h4><p>Menjadi metode fokus manual paling andal sebelum beralih ke metrik kuantitatif FWHM/HFR pada subbab B.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 3, §3.6; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Focusing).</p>
</details>
<details>
<summary><h3>B. Pemfokusan Kuantitatif dengan FWHM dan HFR</h3></summary>
<p><strong>Catatan:</strong> Mengukur diameter profil bintang secara matematis memungkinkan pemfokusan langsung pada medan target tanpa berpindah ke bintang terang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan metrik FWHM dan HFR dalam perangkat lunak akuisisi untuk menemukan titik fokus minimum.</p>
<h4>Poin bahasan</h4><p>FWHM mengukur lebar profil kecerahan bintang pada setengah nilai puncaknya. HFR mengukur jari-jari lingkaran yang memuat separuh fluks total bintang dan lebih tahan terhadap seeing serta bintang agak jenuh. Titik fokus optimal dicapai saat nilai rata-rata FWHM atau HFR seluruh bintang mencapai minimum.</p>
<h4>Definisi &amp; notasi</h4><p>FWHM: Full Width at Half Maximum (piksel atau "); HFR: Half-Flux Radius (piksel); CFD: diameter bintang yang terukur; PSF: fungsi sebaran titik bintang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil eksposur uji 3–5 s pada target dengan bintang tak jenuh. 2) Catat nilai median HFR (atau FWHM) puluhan bintang. 3) Geser focuser sedikit ke dalam dan keluar hingga ditemukan nilai HFR minimum yang konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Pada posisi focuser 12.400 langkah, HFR terukur 3,10 piksel. Setelah digeser ke 12.450 langkah, HFR turun ke 1,95 piksel, dan di 12.500 langkah naik lagi menjadi 2,85 piksel. Titik fokus terbaik berada dekat 12.450 langkah. Latihan meniru: Mengapa bintang yang sudah jenuh (flat-top) membuat perhitungan FWHM menjadi salah dan terlihat lebih lebar dari sebenarnya? Latihan mengubah: Apa keunggulan HFR dibanding FWHM ketika fokus masih jauh meleset hingga bintang berbentuk donat?</p>
<h4>Batas Cakupan</h4><p>Membahas metrik ketajaman untuk pemfokusan lapangan, bukan fotometri PSF ilmiah (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menjadi metrik input utama untuk algoritma kurva-V autofocuser pada subbab C.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Focusing; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Focusing).</p>
</details>
<details>
<summary><h3>C. Kurva V Autofocuser, Penentuan Step Size, dan Backlash Focuser</h3></summary>
<p><strong>Catatan:</strong> Autofocuser bermotor memetakan kurva hiperbola HFR terhadap posisi motor untuk menghitung puncak fokus dengan presisi sub-CFZ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ukuran langkah (step size) dan kompensasi backlash agar kurva-V atau hiperbola autofokus konvergen akurat.</p>
<h4>Poin bahasan</h4><p>Di luar fokus, HFR bertambah linear terhadap jarak defokus, membentuk huruf V atau hiperbola. Step size harus cukup besar agar HFR di tepi kurva mencapai 3–4× HFR terbaik, tetapi cukup kecil untuk memuat 7–9 titik ukur. Kompensasi backlash (overshoot) memastikan focuser mengakhiri gerakan melawan gravitasi.</p>
<h4>Definisi &amp; notasi</h4><p>S<sub>step</sub>: ukuran langkah penggerak kurva autofokus (step motor); CFZ<sub>step</sub>: jumlah step motor dalam satu CFZ; HFR<sub>min</sub>: HFR terbaik pada fokus (piksel); N<sub>titik</sub>: jumlah titik sampel kurva.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ukur mikron per step motor focuser, lalu konversi CFZ menjadi CFZ<sub>step</sub>. 2) Pilih S<sub>step</sub> sekitar 1,0–1,5 × CFZ<sub>step</sub>, agar 4 langkah dari pusat menaikkan HFR menjadi 2,5–3,5 × HFR<sub>min</sub>. 3) Aktifkan overshoot backlash satu arah (gerakan masuk) sebesar 2–3× backlash mekanis.</p>
<h4>Contoh &amp; latihan</h4><p>Focuser beresolusi 2,5 μm/step pada teleskop f/5 (CFZ = 30,25 μm ≈ 12 step). Dengan S<sub>step</sub> = 18 step dan 4 titik di tiap sisi pusat, rentang sapuan 8 × 18 = 144 step menghasilkan kurva hiperbola bersih dengan HFR tepi ~3,2× HFR<sub>min</sub>. Latihan meniru: Hitung S<sub>step</sub> awal jika CFZ = 48 μm dan motor focuser bergerak 2,0 μm/step. Latihan mengubah: Mengapa kurva V yang datar di salah satu ujung menandakan masalah backlash focuser?</p>
<h4>Batas Cakupan</h4><p>Membahas konfigurasi perangkat lunak autofocuser lapangan, bukan rangkaian driver motor stepper.</p>
<h4>Keterkaitan</h4><p>Mengotomatiskan metode HFR subbab B dan mendukung pemicu refokus termal subbab D.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Focusing; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Focusing).</p>
</details>
<details>
<summary><h3>D. Pergeseran Fokus Termal (Thermal Drift) dan Jadwal Refokus</h3></summary>
<p><strong>Catatan:</strong> Tabung teleskop menyusut saat suhu udara turun sepanjang malam sehingga posisi fokus bergeser keluar dari CFZ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan laju pergeseran fokus termal dan menyusun aturan refokus otomatis berbasis waktu, suhu, atau kenaikan HFR.</p>
<h4>Poin bahasan</h4><p>Tabung aluminium dan lensa optik berubah panjang fokusnya seiring perubahan suhu lingkungan. Di awal malam ketika suhu turun cepat, fokus dapat meleset dalam 30–45 menit. Refokus otomatis dipicu oleh perubahan suhu ΔT ≥ 1–2 °C, kenaikan HFR &gt; 10%, atau setiap 45–60 menit.</p>
<h4>Definisi &amp; notasi</h4><p>α<sub>tabung</sub>: koefisien muai termal tabung (m/(m·°C)); ΔT: perubahan suhu ambien (°C); Δf<sub>termal</sub>: pergeseran titik fokus (μm); f<sub>drift</sub>: laju pergeseran fokus (step/°C).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Estimasi penyusutan tabung logam sepanjang L: ΔL = L · α<sub>tabung</sub> · ΔT. 2) Bandingkan |Δf<sub>termal</sub>| dengan setengah lebar CFZ. 3) Atur pemicu autofokus jika |ΔT| ≥ 1,0–1,5 °C atau setiap selang 45 menit di awal malam.</p>
<h4>Contoh &amp; latihan</h4><p>Tabung refraktor aluminium (α ≈ 23 × 10<sup>−6</sup> /°C) sepanjang L = 0,50 m menyusut ΔL = 0,50 · 23 × 10<sup>−6</sup> · 4 = 46 μm saat suhu turun 4 °C. Karena CFZ teleskop f/5 hanya 30,25 μm, penyusutan ini sudah melampaui batas fokus kritis jika tidak direfokus. Latihan meniru: Berapa penyusutan tabung aluminium 0,80 m jika suhu malam turun 5 °C? Latihan mengubah: Mengapa tabung serat karbon (carbon fiber) memiliki thermal drift jauh lebih kecil daripada aluminium, dan apakah pergeseran lensa kaca tetap ada?</p>
<h4>Batas Cakupan</h4><p>Membahas pengelolaan stabilitas fokus di lapangan, bukan perancangan material komposit teleskop.</p>
<h4>Keterkaitan</h4><p>Menjelaskan kapan jadwal autofokus subbab C harus dijalankan ulang selama sesi panjang.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Focusing; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
<details>
<summary><h3>E. Mirror Lock-Up, Electronic First-Curtain Shutter (EFCS), dan Peredaman Getaran</h3></summary>
<p><strong>Catatan:</strong> Getaran mekanis cermin atau tirai rana DSLR dapat memburamkan citra meski pelacakan mount sudah sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengeliminasi getaran mekanis kamera saat memulai eksposur menggunakan mirror lock-up, jeda antar-bidikan, atau rana elektronik.</p>
<h4>Poin bahasan</h4><p>Pada DSLR, bantingan cermin refleks menggetarkan rig selama 1–3 detik. Pada kamera mirrorless dan DSLR modern, Electronic First-Curtain Shutter (EFCS) memulai eksposur secara elektronik tanpa bantingan tirai depan. Kamera astro dedikasi menggunakan rana elektronik penuh sehingga bebas getaran rana.</p>
<h4>Definisi &amp; notasi</h4><p>MLU: Mirror Lock-Up; EFCS: Electronic First-Curtain Shutter; t<sub>damp</sub>: waktu redam getaran mekanis setelah cermin naik (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk DSLR tanpa EFCS, aktifkan MLU dengan jeda t<sub>damp</sub> = 2–3 s sebelum rana terbuka. 2) Jika kamera mendukung EFCS, aktifkan EFCS untuk menghilangkan getaran pembukaan rana. 3) Hindari berjalan di dekat tripod atau menyentuh kabel selama eksposur berlangsung.</p>
<h4>Contoh &amp; latihan</h4><p>Pengambilan citra Bulan dengan lensa 600 mm pada eksposur 1/60 s menghasilkan bintang dan kawah ganda akibat bantingan cermin DSLR. Mengaktifkan MLU dengan jeda 3 detik menghilangkan getaran seluruhnya sehingga kawah kecil terlihat tajam. Latihan meniru: Mengapa getaran cermin lebih merusak pada eksposur 0,5–2 detik dibanding eksposur 300 detik? Latihan mengubah: Kapan EFCS pada kamera mirrorless berpotensi menimbulkan artefak bayangan atau pencahayaan tak merata pada kecepatan rana sangat tinggi (misal 1/4.000 s)?</p>
<h4>Batas Cakupan</h4><p>Membahas praktik pengendalian getaran kamera di atas rig, bukan mekanika rana kamera secara mendalam (Buku 11).</p>
<h4>Keterkaitan</h4><p>Melengkapi langkah stabilitas fokus dan ketajaman sebelum menentukan panjang eksposur pada Bab 10.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 3, §§3.2, 3.5; Thierry Legault, <em>Astrophotography</em> (2014), Bab 2 &amp; Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Strategi Eksposur Panjang dan Optimasi Sub-Eksposur</h2></summary>
<p><strong>Catatan:</strong> Membagi total waktu integrasi menjadi sejumlah sub-eksposur optimal menyeimbangkan penekanan read noise dengan batas saturasi dan risiko kehilangan frame.</p>
<details>
<summary><h3>A. Membagi Total Integrasi ke dalam Sub-Frame (Sub-Exposure)</h3></summary>
<p><strong>Catatan:</strong> Satu eksposur 3 jam rentan gagal akibat satelit atau angin, sedangkan banyak sub-frame lebih tahan dan fleksibel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alasan membagi waktu integrasi menjadi banyak sub-frame serta menghitung jumlah frame dan total waktu.</p>
<h4>Poin bahasan</h4><p>Dalam astrofotografi digital, total sinyal target bergantung pada waktu integrasi kumulatif, bukan durasi satu frame, selama read noise teratasi. Banyak sub-frame memudahkan penolakan jejak pesawat atau satelit saat stacking. Namun, sub-frame terlalu pendek memperbesar proporsi read noise dan waktu mati (download dan dither).</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>total</sub>: waktu integrasi efektif (menit atau jam); t<sub>sub</sub>: durasi satu sub-frame (s); N<sub>sub</sub>: jumlah sub-frame; η<sub>ef</sub>: efisiensi sesi terhadap waktu mati.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jumlah sub-frame: N<sub>sub</sub> = T<sub>total</sub> / t<sub>sub</sub>. 2) Waktu jam dinding dengan jeda dither dan baca t<sub>dead</sub> per frame: T<sub>sesi</sub> = N<sub>sub</sub> · (t<sub>sub</sub> + t<sub>dead</sub>). 3) Jaga efisiensi η<sub>ef</sub> = t<sub>sub</sub> / (t<sub>sub</sub> + t<sub>dead</sub>) ≥ 0,85.</p>
<h4>Contoh &amp; latihan</h4><p>Target T<sub>total</sub> = 3 jam (10.800 s), t<sub>sub</sub> = 180 s, memerlukan N<sub>sub</sub> = 10.800 / 180 = 60 frame. Jika unduh dan dither rata-rata t<sub>dead</sub> = 12 s per frame, sesi berlangsung 60 · 192 = 11.520 s (3 jam 12 menit), dengan efisiensi η<sub>ef</sub> = 180 / 192 = 93,75%. Latihan meniru: Hitung N<sub>sub</sub> dan η<sub>ef</sub> untuk T<sub>total</sub> = 4 jam, t<sub>sub</sub> = 120 s, dan t<sub>dead</sub> = 15 s. Latihan mengubah: Mengapa 120 frame × 120 s umumnya lebih aman untuk hasil akhir daripada 8 frame × 1.800 s?</p>
<h4>Batas Cakupan</h4><p>Membahas penjadwalan dan pemilihan durasi sub-eksposur, bukan matematika statistik SNR sensor secara mendalam (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menjadi kerangka dasar sebelum menghitung batas minimum durasi sub-frame pada subbab B.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Exposure and calibration frames); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 5, §5.2.</p>
</details>
<details>
<summary><h3>B. Kriteria Sky-Background Limited (Mengatasi Read Noise)</h3></summary>
<p><strong>Catatan:</strong> Sub-eksposur cukup panjang saat derau latar langit jauh melampaui read noise kamera.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan durasi minimum sub-eksposur agar citra berada pada rezim sky-background limited (swamping read noise).</p>
<h4>Poin bahasan</h4><p>Setiap eksposur memuat read noise tetap dari sensor dan shot noise cahaya latar langit. Jika sinyal latar langit terlalu rendah, read noise mencemari tiap sub-frame. Kriteria praktis: varian latar langit minimal 5–10 kali varian read noise (rule of 5× hingga 10× RN²).</p>
<h4>Definisi &amp; notasi</h4><p>RN: read noise kamera (e<sup>−</sup>); S<sub>sky</sub>: sinyal latar langit per piksel per sub-frame (e<sup>−</sup>); C<sub>swamp</sub>: faktor swamp terhadap RN<sup>2</sup> (umumnya 5–10); R<sub>sky</sub>: laju foton latar langit (e<sup>−</sup>/s/piksel).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Batas bawah sinyal latar langit: S<sub>sky</sub> ≥ C<sub>swamp</sub> · RN<sup>2</sup>. 2) Durasi minimum sub-frame: t<sub>min</sub> = (C<sub>swamp</sub> · RN<sup>2</sup>) / R<sub>sky</sub>. 3) Pilih t<sub>sub</sub> ≥ t<sub>min</sub> jika pelacakan dan saturasi mengizinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Kamera dengan RN = 2,0 e<sup>−</sup> memiliki laju latar langit pada optik f/5 di pinggiran kota R<sub>sky</sub> = 0,80 e<sup>−</sup>/s/piksel. Dengan C<sub>swamp</sub> = 10, diperlukan S<sub>sky</sub> = 10 · (2,0)<sup>2</sup> = 40 e<sup>−</sup>, sehingga t<sub>min</sub> = 40 / 0,80 = 50 s. Latihan meniru: Hitung t<sub>min</sub> untuk RN = 1,5 e<sup>−</sup>, C<sub>swamp</sub> = 10, dan R<sub>sky</sub> = 0,25 e<sup>−</sup>/s/piksel (langit gelap atau narrowband). Latihan mengubah: Apa pengaruh penurunan read noise sensor dari 6 e<sup>−</sup> ke 1,5 e<sup>−</sup> terhadap t<sub>min</sub>?</p>
<h4>Batas Cakupan</h4><p>Menggunakan kriteria praktis lapangan untuk memilih t<sub>sub</sub>, bukan model SNR piksel kompleks (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menentukan batas bawah t<sub>sub</sub>, yang dibatasi batas atas saturasi pada subbab C.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Exposure and calibration frames); Steve B. Howell, <em>Handbook of CCD Astronomy</em>, edisi ke-2 (2006), Bab 4, §4.4.</p>
</details>
<details>
<summary><h3>C. Batas Atas Sub-Eksposur: Saturasi Inti, Bintang, dan Gangguan</h3></summary>
<p><strong>Catatan:</strong> Eksposur terlalu lama memutihkan inti bintang dan nebula terang, menghilangkan warna serta detail permanen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi batas atas durasi sub-eksposur berdasarkan piksel jenuh, kinerja mount, dan risiko gangguan lintasan.</p>
<h4>Poin bahasan</h4><p>Saat piksel mencapai kapasitas sumur, sinyal terpotong (clipping) dan warna bintang menjadi putih pekat. Batas atas juga ditentukan kemampuan mount memandu dengan RMS baik. Risiko kehilangan frame akibat pesawat, awan, atau embun membatasi t<sub>sub</sub> praktis pada 120–600 detik.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>sat</sub>: jumlah piksel bernilai maksimum ADU (misal 65.535 pada 16-bit); f<sub>sat</sub>: fraksi piksel jenuh yang dapat ditoleransi; t<sub>max</sub>: batas atas durasi sub-frame (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Periksa statistik citra uji dan hitung piksel pada ADU maksimum. 2) Jaga bintang utama dan inti nebula target agar tidak jenuh (N<sub>sat</sub> &lt; beberapa ratus piksel, hanya untuk bintang latar sangat terang). 3) Jika inti target jenuh, kurangi t<sub>sub</sub> menjadi setengah atau siapkan seri eksposur HDR.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pemotretan M42 dengan t<sub>sub</sub> = 180 s, statistik menunjukkan 4.200 piksel jenuh pada 65.535 ADU di daerah Trapezium. Menurunkan t<sub>sub</sub> utama ke 60 s mengurangi piksel jenuh menjadi 180; seri 15 s menyelamatkan inti Trapezium sepenuhnya. Latihan meniru: Jika t<sub>sub</sub> dinaikkan dari 60 s ke 240 s di bawah polusi cahaya sedang, apa dua risiko utama selain saturasi bintang? Latihan mengubah: Bagaimana memeriksa saturasi pada histogram DSLR jika layar kamera tidak menampilkan angka ADU mentah?</p>
<h4>Batas Cakupan</h4><p>Membahas pengendalian saturasi saat akuisisi, bukan penggabungan HDR saat pengolahan (Bab 16–17).</p>
<h4>Keterkaitan</h4><p>Menjepit jendela optimal t<sub>sub</sub> bersama batas bawah subbab B dan menerapkannya pada kondisi Bortle di subbab D.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 5, §5.2.</p>
</details>
<details>
<summary><h3>D. Adaptasi Eksposur untuk Langit Gelap (Bortle 1–3) vs Kota (Bortle 6–9)</h3></summary>
<p><strong>Catatan:</strong> Polusi cahaya mempercepat tercapainya kriteria sky-limited dan saturasi latar, sehingga sub-eksposur di kota lebih singkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan durasi sub-frame, filter, dan total integrasi berdasarkan polusi cahaya skala Bortle.</p>
<h4>Poin bahasan</h4><p>Di Bortle 7–9, laju foton latar langit R<sub>sky</sub> bisa 10–30 kali lebih tinggi daripada di Bortle 2. Akibatnya, t<sub>min</sub> di kota tercapai dalam 15–45 detik, tetapi SNR memerlukan total integrasi lebih lama untuk mengompensasi shot noise polusi cahaya. Di langit gelap Bortle 1–3, sub-eksposur broadband bisa 180–300 detik.</p>
<h4>Definisi &amp; notasi</h4><p>Bortle: skala kecerahan langit malam (1 tergelap hingga 9 pusat kota); SQM: kecerahan langit (mag/arcsec<sup>2</sup>); k<sub>int</sub>: rasio kebutuhan total waktu integrasi untuk mencapai SNR setara.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bortle 1–3 (broadband): gunakan t<sub>sub</sub> = 180–300 s agar read noise terlampaui. 2) Bortle 6–9 (broadband): gunakan t<sub>sub</sub> = 30–90 s agar tidak jenuh. 3) Untuk mengimbangi langit 4 kali lebih terang, tingkatkan total integrasi mendekati faktor 4× agar SNR latar setara.</p>
<h4>Contoh &amp; latihan</h4><p>Di Bortle 2 (R<sub>sky</sub> = 0,15 e<sup>−</sup>/s), t<sub>min</sub> untuk melampaui RN = 2 e<sup>−</sup> (10× RN<sup>2</sup>) adalah 40 / 0,15 ≈ 267 s (~4,5 menit). Di Bortle 8 (R<sub>sky</sub> = 3,0 e<sup>−</sup>/s), t<sub>min</sub> turun menjadi 40 / 3,0 ≈ 13,3 s; t<sub>sub</sub> = 45 s sudah aman, tetapi total jam integrasi perlu ditambah. Latihan meniru: Hitung t<sub>min</sub> di Bortle 3 (R<sub>sky</sub> = 0,25 e<sup>−</sup>/s) vs Bortle 7 (R<sub>sky</sub> = 2,0 e<sup>−</sup>/s) untuk RN = 1,8 e<sup>−</sup> dengan C<sub>swamp</sub> = 10. Latihan mengubah: Mengapa filter dual-narrowband memungkinkan sub-eksposur tetap panjang (180–300 s) saat memotret dari halaman rumah Bortle 8?</p>
<h4>Batas Cakupan</h4><p>Membahas strategi praktis skala Bortle bagi astrofotografer, bukan fotometri kecerahan langit profesional.</p>
<h4>Keterkaitan</h4><p>Menghubungkan lokasi lapangan dengan aturan eksposur subbab B–C dan pemilihan ISO/gain pada subbab E.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Exposure and calibration frames); Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
<details>
<summary><h3>E. Pengaturan ISO atau Gain Lapangan untuk Keseimbangan Dynamic Range</h3></summary>
<p><strong>Catatan:</strong> Memilih ISO atau gain tepat menjaga read noise rendah tanpa mengorbankan rentang dinamis bintang terang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ISO (DSLR) atau gain/offset (kamera astro) seimbang untuk pemotretan lapangan.</p>
<h4>Poin bahasan</h4><p>Menaikkan ISO atau gain menurunkan read noise efektif hingga titik tertentu, tetapi memperkecil kapasitas sumur penuh efektif (ADU) atau rentang dinamis (stop). Banyak sensor modern ISO-invariant di atas ambang tertentu (misal ISO 800–1.600) atau memiliki titik loncatan HCG (High Conversion Gain). Atur offset agar histogram kalibrasi tidak menyentuh nol.</p>
<h4>Definisi &amp; notasi</h4><p>Gain: faktor konversi elektron ke ADU (e<sup>−</sup>/ADU); DR: rentang dinamis (stop atau bit); Offset: pedestal digital untuk mencegah nilai negatif akibat noise.</p>
<h4>Rumus &amp; prosedur</h4><p>1) DSLR/mirrorless umum: pilih ISO 800 atau 1.600 untuk menyeimbangkan read noise rendah dan dynamic range lebar. 2) Kamera astro CMOS: pilih unity gain atau awal mode HCG. 3) Atur offset agar piksel tergelap pada frame bias di atas nol (umumnya median 300–1.000 ADU pada 16-bit).</p>
<h4>Contoh &amp; latihan</h4><p>Kamera CMOS astro mengaktifkan HCG pada gain 100; read noise turun dari 3,5 e<sup>−</sup> menjadi 1,5 e<sup>−</sup>, sementara rentang dinamis 13,5 stop. Gain 100 dan offset 50 memberi read noise rendah serta menjaga bintang terang agar tidak mudah clipping dibanding gain 300. Latihan meniru: Jika read noise DSLR konstan mulai ISO 800 hingga 6.400, mengapa ISO 800 lebih disarankan untuk target bintang terang? Latihan mengubah: Apa bahaya offset = 0 saat kamera astro CMOS mengambil frame bias dan dark?</p>
<h4>Batas Cakupan</h4><p>Membahas setelan praktis lapangan, bukan kurva karakterisasi PTC dan fisika amplifier sensor (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menentukan parameter akuisisi yang harus tetap identik saat mengambil frame kalibrasi di Bab 11.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 5, §5.2 &amp; Bab 15, §15.3; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 1 &amp; Bagian 2.</p>
</details>
<details>
<summary><h3>F. Filter Broadband vs Dual-Narrowband untuk Strategi Eksposur di Kota</h3></summary>
<p><strong>Catatan:</strong> Filter dual-narrowband memblokir sebagian besar polusi cahaya, memungkinkan sub-eksposur lebih panjang pada nebula emisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih filter UV/IR cut broadband atau dual-narrowband (Hα + OIII), serta menyesuaikan durasi sub-eksposur lapangan.</p>
<h4>Poin bahasan</h4><p>Filter broadband meneruskan spektrum tampak penuh, cocok untuk galaksi dan gugus bintang, tetapi cepat jenuh di langit kota. Filter dual-narrowband hanya meloloskan pita sempit Hα (656,3 nm) dan [OIII] (500,7 nm), memotong cahaya lampu jalan hingga &gt;90%. Laju foton latar yang turun drastis mengharuskan durasi sub-eksposur lebih panjang agar tetap sky-background limited.</p>
<h4>Definisi &amp; notasi</h4><p>FWHM<sub>filter</sub>: lebar pita lolos filter (nm, misal 3–12 nm); T<sub>bg</sub>: fraksi transmisi polusi cahaya; t<sub>sub,NB</sub>: durasi sub-eksposur filter pita sempit (s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan filter UV/IR cut untuk galaksi (M31), gugus bintang, dan nebula refleksi (M45). 2) Gunakan filter dual-narrowband hanya untuk nebula emisi (M42, M8, Veil) dengan kamera OSC. 3) Karena laju latar R<sub>sky</sub> turun 5–15×, naikkan t<sub>sub,NB</sub> menjadi 180–300 s (syarat sky-limited Bab 10B).</p>
<h4>Contoh &amp; latihan</h4><p>Di langit Bortle 7, filter UV/IR cut menghasilkan R<sub>sky</sub> = 2,0 e<sup>−</sup>/s/piksel dan t<sub>min</sub> = 20 s (RN = 2 e<sup>−</sup>, C<sub>swamp</sub> = 10). Filter dual-narrowband 7 nm menurunkan R<sub>sky</sub> menjadi 0,18 e<sup>−</sup>/s/piksel, sehingga t<sub>min</sub> naik menjadi 40 / 0,18 ≈ 222 s; sub-frame 240–300 s ideal. Latihan meniru: Hitung t<sub>min</sub> jika filter dual-narrowband 3 nm menurunkan R<sub>sky</sub> menjadi 0,10 e<sup>−</sup>/s/piksel, dengan RN = 1,5 e<sup>−</sup> dan C<sub>swamp</sub> = 10. Latihan mengubah: Mengapa filter dual-narrowband tidak disarankan untuk memotret seluruh Galaksi Andromeda (M31)?</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan filter lapangan untuk strategi eksposur rig OSC, bukan fisika interferensi lapisan tipis optik (Buku 10).</p>
<h4>Keterkaitan</h4><p>Melengkapi adaptasi skala Bortle pada subbab D dan menjadi dasar pemilihan filter dalam studi kasus M45 dan M8 di Bab 17E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Exposure and calibration frames).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Akuisisi Kalibrasi Lapangan untuk Rig Astrofotografi</h2></summary>
<p><strong>Catatan:</strong> Frame kalibrasi yang diambil dengan benar membersihkan vignetting, bayangan debu, sinyal termal, dan pola bias sensor sebelum citra ditumpuk.</p>
<details>
<summary><h3>A. Fungsi Empat Jenis Frame: Light, Dark, Bias/Dark-Flat, dan Flat</h3></summary>
<p><strong>Catatan:</strong> Setiap jenis frame kalibrasi menyasar komponen sinyal atau cacat optik yang berbeda dalam rantai akuisisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan fungsi operasional light, dark, bias, dark-flat, dan flat dalam sesi akuisisi lapangan.</p>
<h4>Poin bahasan</h4><p>Light menangkap foton target bersama seluruh noise dan cacat optik. Dark merekam sinyal termal dan amp glow pada durasi serta suhu sama dengan light. Bias (atau dark-flat untuk durasi flat) merekam offset pembacaan elektronik, sedangkan flat memetakan vignetting dan debu optik.</p>
<h4>Definisi &amp; notasi</h4><p>L: frame target (light); D: frame gelap seukuran durasi light (dark); B: frame eksposur terpendek (bias); DF: frame gelap berdurasi sama dengan flat (dark-flat); F: frame bidang merata (flat).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hubungan dasar kalibrasi piksel: L<sub>kal</sub> = (L − D) / norm(F − B<sub>atau DF</sub>). 2) Ambil minimal 20–30 frame per jenis kalibrasi agar master kalibrasi tidak menyuntikkan noise acak tambahan. 3) Gunakan dark-flat sebagai pengganti bias jika kamera memiliki perilaku non-linear pada eksposur sangat singkat atau memiliki amp glow.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sesi mengambil 50 light berdurasi 180 s. Untuk kalibrasi lengkap di lapangan, fotografer menyiapkan 25 dark (180 s, tutup terpasang), 30 flat (misal 1,5 s menghadap sumber merata), dan 30 dark-flat (1,5 s, tutup terpasang) dengan ISO/gain serta orientasi kamera identik. Latihan meniru: Komponen kesalahan apa yang dihilangkan oleh pembagian dengan master flat yang tidak bisa dihilangkan oleh pengurangan master dark? Latihan mengubah: Mengapa Anda tidak boleh memutar kamera di focuser sebelum mengambil flat frame setelah sesi selesai?</p>
<h4>Batas Cakupan</h4><p>Membahas prosedur pengambilan di lapangan untuk keempat jenis frame, bukan penurunan statistik derau pembacaan sensor (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menyiapkan bahan baku bagi tahap pra-pengolahan matematis pada Bab 13A.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 11, §11.2 &amp; Bab 12, §12.2; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Exposure and calibration frames).</p>
</details>
<details>
<summary><h3>B. Teknik Pengambilan Flat Frame: T-Shirt Senja vs Panel EL/LED</h3></summary>
<p><strong>Catatan:</strong> Flat frame menuntut pencahayaan seragam di seluruh bukaan teleskop, dengan kecerahan di zona linear sensor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengambil flat frame berkualitas tinggi di lapangan dengan sky flat saat senja atau panel cahaya portabel.</p>
<h4>Poin bahasan</h4><p>Sky flat memakai kain putih tegang di depan bukaan teleskop yang diarahkan menjauhi matahari saat fajar atau senja. Panel electroluminescent (EL) atau tablet LED berperedup dapat digunakan kapan saja. Eksposur flat harus menempatkan puncak histogram pada 30–50% rentang linear.</p>
<h4>Definisi &amp; notasi</h4><p>ADU<sub>flat</sub>: median kecerahan flat frame; ADU<sub>maks</sub>: batas atas bit depth (65.535 pada 16-bit); R<sub>lin</sub>: rasio keterisian histogram (ADU<sub>flat</sub> / ADU<sub>maks</sub>).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Atur intensitas panel atau waktu senja agar eksposur flat 0,5–3,0 s (hindari eksposur &lt; 0,1 s yang rentan bayangan rana atau kedip PWM LED). 2) Targetkan R<sub>lin</sub> ≈ 0,35–0,50 (23.000–33.000 ADU pada 16-bit). 3) Samakan kamera, posisi fokus, dan filter wheel dengan saat mengambil light.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kamera 16-bit (ADU<sub>maks</sub> = 65.535), panel LED dengan dua lembar akrilik difuser pada durasi 1,2 s menghasilkan median 28.500 ADU. Rasio R<sub>lin</sub> = 28.500 / 65.535 ≈ 43,5%, di tengah zona ideal 35–50% tanpa saturasi kanal warna. Latihan meniru: Hitung rentang ADU target (35–50%) untuk file RAW DSLR 14-bit (ADU<sub>maks</sub> = 16.383). Latihan mengubah: Mengapa panel LED murah berperedup PWM pada eksposur 1/500 s sering menghasilkan pita gelap-terang pada flat frame?</p>
<h4>Batas Cakupan</h4><p>Membahas pengambilan flat frame di lapangan, bukan pembuatan ruang kalibrasi laboratorium.</p>
<h4>Keterkaitan</h4><p>Menjamin validitas flat frame untuk Bab 13A dan mencegah kesalahan flat pada subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 11, §11.2.</p>
</details>
<details>
<summary><h3>C. Kecocokan Suhu Dark Frame pada DSLR Non-Cooled dan Pustaka Dark</h3></summary>
<p><strong>Catatan:</strong> Pada kamera tanpa pendingin aktif, arus gelap berlipat ganda tiap kenaikan suhu sekitar 6 °C. Suhu dark harus sesuai suhu sesi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengelola dark frame kamera tanpa pendingin (DSLR/mirrorless) dan membangun pustaka dark untuk kamera berpendingin.</p>
<h4>Poin bahasan</h4><p>Kamera astro berpendingin menjaga suhu sensor konstan (misal −10 °C), sehingga master dark dapat dipakai berbulan-bulan. Suhu DSLR non-cooled berubah mengikuti malam dan pemanasan sensor. Pada DSLR modern dengan noise termal rendah, dithering agresif sering menggantikan dark penuh jika selisih suhu terlalu jauh.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>sensor</sub>: suhu sensor saat akuisisi (°C); T<sub>double</sub>: interval penggandaan arus gelap (~5–7 °C); ΔT<sub>tol</sub>: toleransi selisih suhu dark-light (°C).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk kamera berpendingin, buat pustaka dark pada suhu set-point standar (misal −10 °C), berdurasi 60, 120, 180, dan 300 s. 2) Untuk DSLR, jaga |T<sub>dark</sub> − T<sub>light</sub>| ≤ 2–3 °C dengan mengambil dark di sela atau akhir sesi, atau gunakan dark scaling. 3) Catat suhu sensor tiap frame di log EXIF.</p>
<h4>Contoh &amp; latihan</h4><p>Suhu udara turun dari 24 °C di awal sesi menjadi 17 °C menjelang subuh, sementara T<sub>sensor</sub> DSLR turun dari 29 °C ke 21 °C. Dark yang hanya diambil saat subuh (21 °C) tidak akurat mengurangi sinyal termal frame awal (29 °C) tanpa dark scaling; diperlukan pengelompokan suhu atau dark optimization. Latihan meniru: Jika arus gelap berlipat ganda tiap kenaikan 6 °C, berapa kali lipat arus gelap pada T<sub>sensor</sub> = 28 °C dibanding 16 °C? Latihan mengubah: Mengapa kamera CMOS berpendingin tidak perlu mengambil dark baru tiap malam jika suhu set-point, gain, dan durasinya sama?</p>
<h4>Batas Cakupan</h4><p>Membahas manajemen pengambilan dan kecocokan suhu dark di lapangan, bukan fisika arus gelap silikon (Buku 11).</p>
<h4>Keterkaitan</h4><p>Menghubungkan data suhu EXIF dengan opsi dark scaling di Bab 13A.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 11, §11.2 (Calibration Methods &amp; Dark Scaling); Thierry Legault, <em>Astrophotography</em> (2014), Bab 3.</p>
</details>
<details>
<summary><h3>D. Rencana Akuisisi dan Konvensi Penamaan Berkas Sesi</h3></summary>
<p><strong>Catatan:</strong> Struktur folder dan nama berkas yang teratur mencegah pencampuran frame antar-malam, antar-filter, atau antar-suhu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun rencana urutan akuisisi otomatis dan konvensi penamaan berkas yang rapi untuk beberapa malam pengamatan.</p>
<h4>Poin bahasan</h4><p>Sesi multi-malam menghasilkan ratusan hingga ribuan berkas RAW atau FITS. Penamaan otomatis harus menyertakan nama target, jenis frame, filter, durasi eksposur, gain/ISO, suhu sensor, dan nomor urut. Urutan sesi yang baik menempatkan pengambilan light saat target tinggi dan flat saat senja atau sebelum membongkar rig.</p>
<h4>Definisi &amp; notasi</h4><p>FITS: Flexible Image Transport System dengan header metadata standar; RAW: berkas mentah kamera; SessionID: penanda tanggal malam pengamatan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan pola folder: Target / Tanggal_Sesi / Jenis_Frame (LIGHT, DARK, FLAT, DARKFLAT). 2) Gunakan pola nama: Target_Jenis_Filter_Durasi_Gain_Suhu_Urut.fits. 3) Verifikasi ketersediaan ruang penyimpanan minimal 2× perkiraan ukuran sesi sebelum berangkat.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah sesi menghasilkan 80 file FITS berukuran 32 MB per file untuk light dan 90 file kalibrasi berukuran sama: total 170 × 32 MB = 5.440 MB (~5,44 GB) data mentah, sehingga penyimpanan kosong minimal 15 GB disiapkan agar hasil stack sementara muat. Latihan meniru: Hitung total kapasitas data mentah untuk 120 light dan 60 kalibrasi jika tiap file RAW berukuran 26 MB. Latihan mengubah: Mengapa menaruh tanggal sesi dalam format YYYY-MM-DD pada folder penting saat menggabungkan data target yang sama dari dua bulan berbeda?</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola berkas lapangan astrofotografer, bukan skema basis data arsip observatorium (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menyiapkan berkas terstruktur agar mudah dimuat ke alur batch preprocessing pada Bab 13.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Sequencing, Automation and Scripting; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 3, §3.8.</p>
</details>
<details>
<summary><h3>E. Kesalahan Umum Kalibrasi: Kebocoran Cahaya dan Flat Terlalu Gelap atau Terang</h3></summary>
<p><strong>Catatan:</strong> Kebocoran kecil pada frame dark atau flat overexposed dapat merusak tumpukan ratusan light frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi dan mencegah kebocoran cahaya kamera/teleskop serta kegagalan kalibrasi akibat flat cacat.</p>
<h4>Poin bahasan</h4><p>Viewfinder DSLR yang terbuka membiarkan cahaya sekitar mencapai sensor saat mengambil dark atau light. Celah belakang sel cermin Newton juga dapat membocorkan cahaya senter merah ke tabung. Flat terlalu gelap memiliki SNR buruk, sedangkan flat terlalu terang keluar dari zona linear dan menyebabkan koreksi vignetting berlebih (overcorrection).</p>
<h4>Definisi &amp; notasi</h4><p>Overcorrection: sudut citra lebih terang daripada pusat setelah dibagi flat; Undercorrection: sudut tetap gelap; Light leak: cahaya liar masuk di luar jalur optik depan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tutup viewfinder DSLR dengan penutup karet sebelum mengambil dark dan light. 2) Bungkus celah belakang cermin primer dengan penutup kain hitam (shower cap/shroud). 3) Periksa statistik piksel maksimum flat: pastikan kanal warna tidak menyentuh 90% batas atas saat mengambil flat OSC.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah stacking, sudut citra M31 terlalu terang (overcorrection) dan satu sisi berpita cahaya. Pemeriksaan menunjukkan dark frame diambil di ruang tamu dengan tutup teleskop plastik yang sedikit tembus inframerah/cahaya lampu. Mengulang dark dalam kotak gelap dan menutup celah cermin memulihkan latar rata. Latihan meniru: Bagaimana membedakan overcorrection akibat lupa mengurangi bias/dark-flat dari kebocoran cahaya pada dark frame? Latihan mengubah: Mengapa tutup depan teleskop berbahan plastik tipis belum tentu kedap cahaya untuk mengambil dark frame di siang hari?</p>
<h4>Batas Cakupan</h4><p>Membahas pencegahan cacat fisik akuisisi kalibrasi, bukan pemodelan gradien matematis (Bab 15–16).</p>
<h4>Keterkaitan</h4><p>Menjadi gerbang kontrol kualitas sebelum data dibawa ke mosaik (Bab 12) dan pengolahan dasar (Bab 13–15).</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 11, §11.2; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Panorama Langit dan Mosaik Multi-Panel</h2></summary>
<p><strong>Catatan:</strong> Objek langit yang lebih luas dari bidang pandang sensor direkam dengan membagi target menjadi kisi panel bertumpuk yang dijahit mulus.</p>
<details>
<summary><h3>A. Perancangan Kisi Panel Mosaik dan Rasio Overlap 15–25%</h3></summary>
<p><strong>Catatan:</strong> Overlap memadai menyediakan bintang bersama di daerah irisan untuk registrasi geometris dan pencocokan kecerahan antar-panel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung ukuran kisi panel (N<sub>x</sub> × N<sub>y</sub>) dan koordinat pusat tiap panel dengan overlap 15–25%.</p>
<h4>Poin bahasan</h4><p>Jika FOV satu bingkai lebih kecil dari target, bagi target menjadi kisi, misalnya 2×2 atau 3×2 panel. Overlap di bawah 10% berisiko menggagalkan registrasi saat dithering atau kesalahan framing menggeser tepi. Overlap 15–25% memastikan transisi gradien mulus dan efisiensi waktu baik.</p>
<h4>Definisi &amp; notasi</h4><p>FOV<sub>x</sub>, FOV<sub>y</sub>: lebar dan tinggi bidang pandang satu panel (°); f<sub>ov</sub>: fraksi overlap antar-panel (0,15–0,25); W<sub>tot</sub>, H<sub>tot</sub>: cakupan total mosaik (°).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Langkah geser efektif antar-pusat panel: Δx = FOV<sub>x</sub> · (1 − f<sub>ov</sub>) dan Δy = FOV<sub>y</sub> · (1 − f<sub>ov</sub>). 2) Cakupan total kisi N<sub>x</sub> × N<sub>y</sub>: W<sub>tot</sub> = FOV<sub>x</sub> · [1 + (N<sub>x</sub> − 1)(1 − f<sub>ov</sub>)]. 3) Pastikan W<sub>tot</sub> dan H<sub>tot</sub> mencakup objek serta margin latar.</p>
<h4>Contoh &amp; latihan</h4><p>FOV satu bingkai = 2,0° × 1,33°. Untuk mosaik 2 × 2 dengan overlap f<sub>ov</sub> = 20% (0,20), langkah geser antar-pusat: Δx = 2,0 · 0,80 = 1,60° dan Δy = 1,33 · 0,80 = 1,064°. Cakupan total: W<sub>tot</sub> = 2,0 · (1 + 0,80) = 3,60° dan H<sub>tot</sub> = 1,33 · (1 + 0,80) = 2,394°. Latihan meniru: Hitung W<sub>tot</sub> × H<sub>tot</sub> untuk kisi 3 × 2, FOV = 1,5° × 1,0°, dan f<sub>ov</sub> = 20%. Latihan mengubah: Mengapa menaikkan overlap dari 20% menjadi 45% memboroskan jam malam tanpa keuntungan registrasi sepadan?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri perencanaan kisi mosaik di perangkat lunak planetarium atau akuisisi, bukan proyeksi kartografi lanjutan.</p>
<h4>Keterkaitan</h4><p>Menerapkan hitungan FOV Bab 1C dan berlanjut ke koreksi rotasi serta proyeksi pada subbab B.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Mosaics; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Sensor size and field of view).</p>
</details>
<details>
<summary><h3>B. Proyeksi Tangent Plane dan Keselarasan Rotasi Antar-Panel</h3></summary>
<p><strong>Catatan:</strong> Bola langit melengkung, sehingga panel berdekatan mengalami perubahan kecil sudut posisi dan distorsi perspektif di tepi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kelengkungan bola langit (proyeksi gnomonik) dan menjaga keselarasan sudut rotasi kamera antar-panel.</p>
<h4>Poin bahasan</h4><p>Pada sensor datar, garis deklinasi konstan tampak sedikit melengkung menjauhi ekuator. Tanpa penyesuaian sudut posisi kamera di deklinasi tinggi, tepi antar-panel membentuk pola tangga dan area overlap berkurang. Perangkat lunak mosaik memproyeksikan ulang panel ke satu bidang acuan.</p>
<h4>Definisi &amp; notasi</h4><p>PA: Position Angle (sudut rotasi kamera relatif terhadap utara langit, °); ΔRA: selisih asensio rekta antar-pusat panel; θ&lt;sub&gt;sky&lt;/sub&gt;: jarak sudut di langit (°).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi jarak sudut horizontal ke selisih asensio rekta: ΔRA = Δx / cos(Dec). 2) Gunakan rotator atau penanda tetap pada focuser agar sudut PA kamera tidak bergeser sepanjang malam. 3) Untuk proyeksi mosaik, gunakan model registrasi distorsi polinomial (thin-plate splines / distortion model), bukan sekadar geser-putar kaku.</p>
<h4>Contoh &amp; latihan</h4><p>Pada deklinasi Dec = 60° (cos 60° = 0,50), langkah sudut horizontal Δx = 1,5° memerlukan selisih koordinat ΔRA = 1,5° / 0,50 = 3,0° di langit (setara 12 menit waktu RA). Jika 1,5° langsung diterapkan pada koordinat RA, overlap terlalu besar (60%) dan tepi target tidak tercakup. Latihan meniru: Hitung ΔRA untuk langkah horizontal Δx = 2,0° pada deklinasi Dec = 45°. Latihan mengubah: Mengapa penjahitan mosaik medan sangat lebar (misal 20° × 20°) gagal jika hanya memakai transformasi translasi dan rotasi datar (affine)?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri praktis bola langit untuk mosaik, bukan penurunan penuh transformasi WCS FITS (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menjelaskan cara menjaga kisi subbab A tetap sejajar sebelum penjadwalan urutan pengambilan pada subbab C.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Mosaics; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 18, §18.4.</p>
</details>
<details>
<summary><h3>C. Penjadwalan Pengambilan Panel pada Altitud dan Airmass Serupa</h3></summary>
<p><strong>Catatan:</strong> Mengambil satu panel saat rendah di timur dan panel sebelahnya saat tinggi di zenit menimbulkan perbedaan kontras, ketajaman, dan gradien tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun rotasi antar-panel agar kondisi airmass, transparansi, dan seeing seluruh panel seimbang.</p>
<h4>Poin bahasan</h4><p>Jika panel 1 diselesaikan selama 3 jam di awal malam dan panel 2 di penghujung malam, keduanya mengalami gradien langit dan FWHM berbeda. Penjadwalan bergilir (interleaving), misalnya 5–10 sub-frame per panel tiap siklus, meratakan perubahan kondisi langit. Ini memudahkan pencocokan kecerahan saat penjahitan.</p>
<h4>Definisi &amp; notasi</h4><p>N<sub>siklus</sub>: jumlah putaran antar-panel per malam; t<sub>panel</sub>: waktu integrasi per kunjungan panel; ΔX: perbedaan airmass antar-panel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ambil panel hanya saat altitud target h ≥ 30° (X ≤ 2,0). 2) Alih-alih menuntaskan satu panel per malam, rotasikan akuisisi tiap 30–45 menit (misal 10 frame panel 1, lalu 10 frame panel 2). 3) Seimbangkan jumlah frame per panel di akhir proyek (selisih SNR &lt; 10%).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mosaik 2 × 2 dengan target 2 jam per panel, fotografer memutar Panel 1 → 2 → 3 → 4, masing-masing 10 frame × 180 s (30 menit per panel), selama 4 siklus penuh. Tiap panel pun mendapat data merata dari kondisi altitud rendah, tengah, dan tinggi. Latihan meniru: Susun jadwal putaran mosaik 3 panel jika jendela efektif target hanya 4,5 jam per malam. Latihan mengubah: Apa kelemahan teknis jika satu panel dituntaskan pada malam berbulan purnama dan panel sebelahnya pada malam bulan baru?</p>
<h4>Batas Cakupan</h4><p>Membahas penjadwalan sesi multi-panel lapangan, bukan optimasi penjadwalan observatorium robotik.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep airmass Bab 1B pada mosaik dan menyederhanakan penyamaran gradien di subbab D.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Mosaics &amp; Bagian Site and Image Planning; Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
<details>
<summary><h3>D. Penyamaran Gradien dan Pencocokan Kecerahan Antar-Panel</h3></summary>
<p><strong>Catatan:</strong> Garis sambungan (seam) tampak jika latar dan skala kontras kedua panel tidak disamakan sebelum digabung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan gradien langit tiap panel dan menyamakan tingkat latar (linear fit) agar batas jahitan tak terlihat.</p>
<h4>Poin bahasan</h4><p>Sebelum digabung, ekstrak gradien ringan tiap panel untuk membuang kemiringan polusi cahaya yang berbeda arah. Pencocokan linear (linear fit) menyesuaikan offset dan pengali kecerahan antar-irisan overlap. Blending gradien di zona overlap menghaluskan transisi piksel.</p>
<h4>Definisi &amp; notasi</h4><p>a<sub>i</sub>, b<sub>i</sub>: koefisien pengali (scale) dan geser (offset) untuk mencocokkan panel i ke panel acuan; zona overlap: irisan dua panel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hilangkan gradien lokal tiap panel dalam keadaan linear sebelum menjahit. 2) Untuk dua panel di zona overlap, cocokkan intensitas piksel: I<sub>cocok</sub> = a · I<sub>panel</sub> + b agar median dan deviasi irisan identik dengan panel acuan. 3) Terapkan fungsi bobot halus (gradient merge / feathering) sepanjang lebar overlap.</p>
<h4>Contoh &amp; latihan</h4><p>Median latar Panel A 1.240 ADU dan Panel B 1.380 ADU pada zona overlap 20%. Setelah ekstraksi gradien linear dan pencocokan dengan offset −140 ADU serta pengali 0,98, sambungan pada peta hasil stretch hilang tanpa garis batas. Latihan meniru: Jika intensitas bintang pada zona overlap 5.200 ADU di Panel A dan 5.600 ADU di Panel B, sementara latarnya 1.200 dan 1.400 ADU, hitung faktor pengali a sederhana dari selisih (bintang − latar). Latihan mengubah: Mengapa peregangan (stretching) non-linear tidak boleh dilakukan sebelum panel mosaik dijahit?</p>
<h4>Batas Cakupan</h4><p>Membahas pencocokan linear dan blending dasar mosaik, bukan algoritma lanjut HDR multifrekuensi (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menghubungkan akuisisi mosaik Bab 12 dengan pengolahan linear dan stretching pada Bab 13–15.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Mosaics &amp; Bagian Linear Image Processing; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3.</p>
</details>
<details>
<summary><h3>E. Studi Kasus: Mosaik Bima Sakti Lensa Lebar vs Mosaik Nebula dengan Teleskop</h3></summary>
<p><strong>Catatan:</strong> Mosaik kamera menghadapi distorsi optik kuat; mosaik teleskop membutuhkan koordinat akurat dan integrasi lebih lama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan panorama Bima Sakti bidang lebar dengan mosaik nebula deep-sky menggunakan teleskop.</p>
<h4>Poin bahasan</h4><p>Panorama Bima Sakti memakai lensa 35–50 mm untuk memotret pita galaksi hingga puluhan derajat, sering menggabungkan latar depan bumi yang diam dengan langit bergerak. Mosaik nebula (seperti Cygnus Loop atau Heart &amp; Soul) memakai teleskop dan plate solving untuk memosisikan panel dengan presisi sub-menit busur. Keduanya memerlukan eksposur konsisten dan overlap memadai.</p>
<h4>Definisi &amp; notasi</h4><p>Plate solving: mencocokkan pola bintang dengan katalog untuk menentukan koordinat langit eksak (RA, Dec, PA). Panorama landscape-astro: gabungan strip langit dan bentang alam.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Mosaik lensa lebar (35–50 mm): gunakan overlap lebih besar (25–30%) karena distorsi tepi lensa kamera lebih kuat daripada refraktor koreksi datar. 2) Mosaik teleskop: aktifkan plate solving sebelum tiap panel agar kesalahan pointing &lt; 1 menit busur. 3) Hitung total jam: T<sub>mosaik</sub> = N<sub>panel</sub> × T<sub>per_panel</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>Mosaik 2 × 2 kompleks Nebula Orion-Barnard dengan lensa 135 mm (FOV 9,5° × 6,3°) dan target 2 jam per panel memerlukan 8 jam integrasi bersih, cukup dalam 2 malam. Mosaik 3 × 3 dengan teleskop 600 mm dan 3 jam per panel memerlukan 27 jam selama beberapa minggu. Latihan meniru: Berapa malam pengamatan (asumsi 4,5 jam efektif per malam) untuk menyelesaikan mosaik 2 × 3 dengan target 3 jam per panel? Latihan mengubah: Mengapa lensa 24 mm di atas ballhead memerlukan kepala panorama atau pelacakan hati-hati saat menyusun mosaik Bima Sakti dekat horizon?</p>
<h4>Batas Cakupan</h4><p>Membahas perencanaan dan eksekusi dua skala mosaik lapangan, bukan komposit lanskap malam artistik.</p>
<h4>Keterkaitan</h4><p>Menutup akuisisi lapangan (Bab 1–12) dan mengantar ke pengolahan dasar Bab 13.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 4, §4.4 &amp; Bab 18, §18.4; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Mosaics.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Pengolahan Dasar: Kalibrasi dan Registrasi (Alignment)</h2></summary>
<p><strong>Catatan:</strong> Sebelum menumpuk citra, setiap sub-frame harus dibersihkan dari cacat detektor, disaring kualitasnya, lalu disejajarkan ke satu grid bintang acuan.</p>
<details>
<summary><h3>A. Alur Pra-Pengolahan: Pembentukan Master Bias, Master Dark, dan Master Flat</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan puluhan frame kalibrasi menjadi master frame menghasilkan koreksi bersih tanpa menyuntikkan noise acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan urutan pembentukan master kalibrasi serta menerapkannya pada seluruh light frame secara matematis benar.</p>
<h4>Poin bahasan</h4><p>Master bias atau master dark-flat dibuat lebih dulu dengan merata-ratakan frame bias/dark-flat. Master dark dibuat dengan menumpuk dark frame; bila memakai dark scaling, bias dikurangkan dari dark. Flat frame dikurangi master bias/dark-flat sebelum ditumpuk dan dinormalisasi menjadi master flat.</p>
<h4>Definisi &amp; notasi</h4><p>MB: Master Bias; MDF: Master Dark-Flat; MD: Master Dark; MF: Master Flat; L<sub>kal</sub>: Light frame terkalibrasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bentuk MF = norm(stack(F<sub>i</sub> − MDF)). 2) Hitung setiap light terkalibrasi: L<sub>kal,i</sub> = (L<sub>i</sub> − MD) / MF. 3) Tambahkan pedestal digital kecil (misal 100–500 ADU pada 16-bit) bila pengurangan dark berpotensi menghasilkan nilai negatif pada piksel gelap.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah piksel light memiliki nilai L = 2.400 ADU, nilai pada posisi yang sama di master dark MD = 400 ADU, dan nilai ternormalisasi di master flat MF = 0,80 (karena vignetting tepi). Nilai terkalibrasinya adalah L<sub>kal</sub> = (2.400 − 400) / 0,80 = 2.500 ADU, memulihkan kecerahan tepi yang meredup. Latihan meniru: Hitung L<sub>kal</sub> jika L = 1.850 ADU, MD = 350 ADU, dan MF = 0,75. Latihan mengubah: Apa yang terjadi secara matematis pada koreksi vignetting jika Anda lupa mengurangi master bias/dark-flat dari flat frame sebelum menormalisasi MF?</p>
<h4>Batas Cakupan</h4><p>Membahas alur kerja pra-pengolahan standar pemula-menengah, bukan kalibrasi pipeline fotometri observatorium (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menggunakan berkas yang diakuisisi pada Bab 11 dan menyiapkan frame bersih untuk seleksi subbab B.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 12, §12.2; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Image processing applications).</p>
</details>
<details>
<summary><h3>B. Seleksi Sub-Frame (Blink) dan Kriteria Penolakan Frame Buruk</h3></summary>
<p><strong>Catatan:</strong> Membuang frame kabur atau terseret angin lebih baik daripada membiarkannya mengurangi ketajaman stack.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring sub-frame lewat inspeksi visual (blink) dan metrik kualitas, seperti FWHM serta eksentrisitas bintang.</p>
<h4>Poin bahasan</h4><p>Blink memutar citra terkalibrasi berurutan seperti animasi agar frame berawan, tergeser angin, atau kehilangan pemanduan terlihat. Seleksi kuantitatif mengukur median FWHM dan kebulatan (eccentricity) bintang tiap frame. Buang frame berbintang sangat lonjong atau tertutup awan tebal sebelum registrasi.</p>
<h4>Definisi &amp; notasi</h4><p>FWHM<sub>f</sub>: median lebar bintang dalam satu sub-frame ("); e<sub>bintang</sub>: eksentrisitas bintang (0 bulat sempurna); N<sub>terima</sub>: jumlah frame yang lolos seleksi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan blink untuk membuang frame dengan jejak gerak panjang, fokus sangat meleset, atau awan tebal. 2) Tetapkan ambang: buang frame jika FWHM<sub>f</sub> &gt; 1,4 × median FWHM sesi atau e<sub>bintang</sub> &gt; 0,60. 3) Pertahankan frame tajam dengan jejak satelit tipis; gunakan sigma clipping (Bab 14C).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 80 light frame, 74 memiliki FWHM 2,4"–3,0" dan eksentrisitas ≤ 0,48. Empat frame terdampak hembusan angin (e<sub>bintang</sub> = 0,75, FWHM = 4,6") dan 2 tertutup awan tebal. Membuang 6 frame buruk nyata meningkatkan ketajaman stack meski waktu total berkurang 7,5%. Latihan meniru: Jika median FWHM sesi 2,5", berapa ambang maksimum FWHM<sub>f</sub> menurut aturan 1,4×? Latihan mengubah: Mengapa frame dengan satu garis satelit melintas tetapi bintang sangat tajam tidak perlu dibuang?</p>
<h4>Batas Cakupan</h4><p>Membahas penyaringan kualitas sub-frame sebelum stacking, bukan analisis statistik otomatis berbasis database besar (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menyaring keluaran kalibrasi subbab A sebelum disejajarkan pada subbab C.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking.</p>
</details>
<details>
<summary><h3>C. Deteksi Bintang, Pemilihan Frame Acuan, dan Transformasi Registrasi</h3></summary>
<p><strong>Catatan:</strong> Registrasi mencocokkan pola segitiga bintang antar-frame untuk menyelaraskan pergeseran dithering, drift, dan rotasi medan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih frame acuan terbaik dan memahami model transformasi geometris yang menyelaraskan seluruh sub-frame.</p>
<h4>Poin bahasan</h4><p>Frame acuan (reference frame) dipilih dari sub-frame berketajaman tertinggi (FWHM terkecil) dan bebas gradien ekstrem. Algoritma mendeteksi puluhan hingga ratusan bintang di setiap frame lalu mencocokkan pola geometrisnya terhadap acuan. Transformasi affine atau projektif menghitung geseran (Δx, Δy), rotasi, dan skala.</p>
<h4>Definisi &amp; notasi</h4><p>Frame acuan: citra target tempat semua frame lain dipetakan; (Δx, Δy): translasi piksel; Δθ: rotasi sudut antar-frame (°); Residual registrasi: sisa kesalahan posisi bintang (piksel).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih frame acuan dengan FWHM terendah dan SNR tertinggi (idealnya dekat meridian). 2) Terapkan transformasi koordinat 2D (translasi + rotasi + skala/distorsi tipis) agar residual registrasi &lt; 0,2 piksel. 3) Simpan citra terregistrasi ke format floating-point 32-bit sebelum stacking.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sesi alt-az atau polar alignment yang sedikit meleset, frame terakhir bergeser Δx = +18,4 piksel, Δy = −11,2 piksel, dan berotasi Δθ = 0,85° relatif terhadap frame acuan. Pencocokan berbasis 140 bintang bersama menghasilkan residual rata-rata 0,09 piksel di seluruh bidang. Latihan meniru: Apa kriteria memilih satu sub-frame terbaik sebagai frame acuan saat registrasi? Latihan mengubah: Mengapa residual registrasi sebesar 1,5 piksel pada sebagian tepi bingkai menghasilkan bintang ganda atau buram di sudut hasil stack?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip registrasi citra astrofotografi standar, bukan aljabar matriks pencocokan katalog astrometri presisi (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menghubungkan frame terfilter subbab B dengan proses interpolasi piksel pada subbab D.</p>
<p><strong>Sumber:</strong> Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 7; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking.</p>
</details>
<details>
<summary><h3>D. Interpolasi Piksel Sub-Piksel: Bilinear, Bicubic, dan Lanczos</h3></summary>
<p><strong>Catatan:</strong> Pergeseran citra pecahan piksel memerlukan interpolasi intensitas baru yang menyeimbangkan ketajaman dan artefak dering.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih interpolasi piksel tepat untuk registrasi sub-frame.</p>
<h4>Poin bahasan</h4><p>Pergeseran dithering atau drift hampir selalu pecahan piksel (misal 4,37 piksel). Nearest-neighbor tidak cocok karena melompatkan posisi bintang hingga 0,5 piksel. Bilinear menghaluskan citra; Bicubic dan Lanczos lebih menjaga ketajaman bintang, tetapi Lanczos berpotensi menimbulkan cincin gelap tipis di sekitar bintang sangat tajam (undersampling).</p>
<h4>Definisi &amp; notasi</h4><p>Kernel interpolasi: fungsi bobot piksel tetangga; Bilinear: rata-rata berbobot 2×2 piksel; Bicubic: polinomial kubik 4×4 piksel; Lanczos-3: fungsi sinc terjendela 6×6 piksel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk citra tercuplik baik (FWHM ≥ 2,5 piksel), gunakan Lanczos-3 atau Bicubic/Mitchell-Netravali untuk mempertahankan ketajaman. 2) Untuk bintang sangat tajam/undersampled (FWHM &lt; 1,8 piksel), gunakan Bilinear atau Bicubic Clamped untuk mencegah cincin gelap (ringing) di sekitar inti bintang. 3) Hindari interpolasi berulang pada file yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada teleskop pendek berskala 3,5"/piksel dengan bintang tajam ber-FWHM 1,6 piksel, registrasi Lanczos-4 memunculkan cincin gelap sempit di sekitar bintang terang. Bicubic Spline (atau Mitchell-Netravali) menghilangkan artefak tersebut dengan ketajaman tetap tinggi. Latihan meniru: Kapan interpolasi Bilinear lebih aman dipakai dibanding Lanczos-3? Latihan mengubah: Mengapa dithering dan registrasi sub-piksel pada citra undersampled dapat membantu memulihkan detail halus (prinsip drizzle)?</p>
<h4>Batas Cakupan</h4><p>Membahas pemilihan kernel interpolasi pada perangkat lunak stacking, bukan teori sampling Fourier (Buku 11 &amp; 15).</p>
<h4>Keterkaitan</h4><p>Menyelesaikan registrasi subbab C sebelum debayering OSC pada subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 7.</p>
</details>
<details>
<summary><h3>E. Debayering Pengantar untuk Kamera Berwarna Sekali Bidik (OSC/DSLR)</h3></summary>
<p><strong>Catatan:</strong> Sensor berwarna merekam satu warna per piksel melalui filter Bayer, lalu direkonstruksi menjadi citra RGB setelah kalibrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan debayering pada urutan tepat dalam alur kerja DSLR dan kamera CMOS berwarna.</p>
<h4>Poin bahasan</h4><p>Matriks Bayer umumnya berpola RGGB: tiap blok 2×2 memuat 1 piksel merah, 2 hijau, dan 1 biru. Kalibrasi bias, dark, dan flat wajib diterapkan pada data mentah monokrom sebelum debayering agar pengurangan dark dan pembagian flat tepat per piksel fisik. Setelah kalibrasi, debayer citra ke RGB sebelum registrasi dan stacking.</p>
<h4>Definisi &amp; notasi</h4><p>CFA: Color Filter Array (pola Bayer seperti RGGB, BGGR); Debayer / Demosaicing: interpolasi kanal R, G, dan B penuh pada tiap piksel.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutan baku kamera OSC/DSLR: Kalibrasi (CFA mentah) → Debayer (ke RGB) → Registrasi → Stacking. 2) Gunakan algoritma VNG atau PPG/AHD untuk gambar astrofotografi umum. 3) Verifikasi pola Bayer yang benar (misal RGGB) pada satu frame uji dengan memeriksa warna bintang dan nebula merah seperti M42.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang pemula keliru mendebayer file RAW DSLR dengan peranti lunak foto biasa sebelum kalibrasi flat frame, sehingga pembagian flat gagal mengoreksi debu dan pola warna menjadi hijau-ungu. Membalik urutan, yaitu mengalibrasi CFA mentah terlebih dahulu lalu mendebayer RGGB, menghasilkan warna langit netral dan menghilangkan debu. Latihan meniru: Sebutkan urutan empat langkah pengolahan awal kamera DSLR/OSC dari file mentah hingga siap stack. Latihan mengubah: Mengapa pola Bayer tertukar (misal memilih BGGR padahal sensornya RGGB) langsung terlihat pada warna objek langit seperti Nebula Orion?</p>
<h4>Batas Cakupan</h4><p>Membahas alur praktis debayering dalam pipeline awal astrofotografi, bukan matematika interpolasi warna citra digital (Buku 11).</p>
<h4>Keterkaitan</h4><p>Melengkapi persiapan sub-frame sebelum integrasi/stacking pada Bab 14.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 2, §2.3 &amp; Bab 12, §12.4; Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 4.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Pengolahan Dasar: Stacking (Integrasi) Pengantar</h2></summary>
<p><strong>Catatan:</strong> Menumpuk puluhan hingga ratusan sub-frame meningkatkan rasio sinyal-terhadap-derau dan menolak gangguan acak seperti jejak satelit serta sinar kosmik.</p>
<details>
<summary><h3>A. Hukum √N Peningkatan Rasio Sinyal-terhadap-Derau (SNR)</h3></summary>
<p><strong>Catatan:</strong> Menumpuk N frame identik menekan simpangan baku derau acak sebanding akar kuadrat jumlah frame.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peningkatan SNR teoretis dari penumpukan N sub-frame serta memahami hukum hasil yang makin berkurang (diminishing returns).</p>
<h4>Poin bahasan</h4><p>Ketika N citra identik dirata-ratakan, sinyal target tetap konstan sedangkan noise acak turun sebesar faktor 1/√N (atau bila dijumlahkan, sinyal naik N kali dan noise naik √N kali). Oleh sebab itu, menggandakan SNR membutuhkan empat kali lipat jumlah frame. Pemahaman ini membantu menetapkan target jam integrasi yang realistis.</p>
<h4>Definisi &amp; notasi</h4><p>N: jumlah sub-frame yang ditumpuk; SNR<sub>1</sub>: SNR satu sub-frame; SNR<sub>N</sub>: SNR hasil stack; σ<sub>N</sub>: simpangan baku noise acak setelah stacking.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Peningkatan SNR akibat stacking: SNR<sub>N</sub> = √N · SNR<sub>1</sub>. 2) Untuk menggandakan SNR (faktor 2×), jumlah frame harus dinaikkan menjadi 4×. 3) Penambahan frame dari 1 ke 16 menaikkan SNR 4×, sedangkan dari 16 ke 32 hanya menaikkan √2 ≈ 1,41×.</p>
<h4>Contoh &amp; latihan</h4><p>Jika 1 sub-frame berdurasi 180 s memiliki SNR<sub>1</sub> = 3,0 pada lengan redup galaksi, menumpuk N = 25 frame menaikkan SNR menjadi √25 · 3,0 = 5 · 3,0 = 15,0. Untuk mencapai SNR = 30,0 (dua kali lipat lagi), dibutuhkan N = 100 frame (total 5 jam). Latihan meniru: Berapa kenaikan faktor SNR jika Anda menumpuk 64 frame dibanding hanya 4 frame? Latihan mengubah: Mengapa hukum √N tidak lagi berlaku sempurna jika seluruh frame memiliki fixed-pattern noise yang tidak di-dither?</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip dasar peningkatan SNR melalui stacking, bukan analisis kovarians derau terkorelasi (Buku 11 &amp; 15).</p>
<h4>Keterkaitan</h4><p>Menjelaskan landasan teoretis bagi metode penggabungan piksel pada subbab B dan C.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3; Thierry Legault, <em>Astrophotography</em> (2014), Bab 3.</p>
</details>
<details>
<summary><h3>B. Metode Penggabungan: Average vs Median Stacking</h3></summary>
<p><strong>Catatan:</strong> Average memaksimalkan SNR, tetapi rentan jejak satelit; Median menolak outlier, tetapi sedikit lebih berisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kelebihan dan keterbatasan Average dan Median pada berbagai ukuran tumpukan frame.</p>
<h4>Poin bahasan</h4><p>Average (rata-rata aritmetika) memakai seluruh sampel merata sehingga mencapai SNR teoretis terbaik √N. Namun satu piksel ekstrem dari satelit atau hot pixel mengotori hasil. Median mengambil nilai tengah, kebal terhadap outlier tunggal, tetapi efisiensi SNR-nya hanya sekitar √(2N/π) ≈ 0,80 × √N.</p>
<h4>Definisi &amp; notasi</h4><p>Average (Mean): rata-rata intensitas seluruh N frame pada satu koordinat piksel; Median: persentil ke-50 dari intensitas terurut.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Average tanpa penolakan: I<sub>avg</sub> = (1/N) · Σ I<sub>i</sub>, faktor SNR = √N. 2) Median untuk N besar: faktor SNR ≈ √(2/π) · √N ≈ 0,798 · √N (butuh ~57% lebih banyak frame untuk menyamai SNR Average). 3) Gunakan Median hanya untuk sedikit frame (3–6 frame) atau master kalibrasi kecil; light frame gunakan Average dengan pixel rejection (subbab C).</p>
<h4>Contoh &amp; latihan</h4><p>Pada tumpukan 100 frame, Average memberi penguatan SNR = 10,0×, sedangkan Median ~7,98× (setara Average 64 frame). Jika satu frame dilewati pesawat bernilai 50.000 ADU di atas latar 1.000 ADU, Average murni menaikkan piksel ke ~1.490 ADU sehingga jejak samar tetap terlihat, sementara Median mengabaikannya. Latihan meniru: Berapa frame yang dibutuhkan Median stacking untuk menyamai SNR Average 25 frame? Latihan mengubah: Mengapa pada tumpukan hanya 4 frame, Median belum tentu menghilangkan pesawat jika dua frame memiliki jejak berdekatan?</p>
<h4>Batas Cakupan</h4><p>Membahas dasar pemilihan metode kombinasi piksel untuk pemula, bukan estimator statistik robust tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Menjembatani kombinasi dasar dengan metode terbaik, yaitu Average setelah Sigma Clipping pada subbab C.</p>
<p><strong>Sumber:</strong> Richard Berry &amp; James Burnell, <em>The Handbook of Astronomical Image Processing</em>, edisi ke-2 (2005), Bab 7; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking.</p>
</details>
<details>
<summary><h3>C. Penolakan Outlier (Sigma Clipping dan Winsorized Sigma) untuk Jejak Satelit</h3></summary>
<p><strong>Catatan:</strong> Sigma clipping menolak piksel menyimpang di tiap tumpukan, lalu merata-ratakan sisanya untuk SNR optimal dan gambar bebas satelit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Atur sigma clipping untuk menghapus jejak satelit, pesawat, dan sinar kosmik tanpa mengikis inti bintang.</p>
<h4>Poin bahasan</h4><p>Sebelum merata-ratakan piksel, algoritma mengukur median dan deviasi standar (σ) antar-frame pada posisi itu. Piksel yang menyimpang lebih dari κ · σ (biasanya κ = 2,5–3,5) ditolak. Winsorized sigma clipping sementara mengganti outlier ekstrem saat menghitung median/σ awal agar pesawat terang tidak menggelembungkan σ.</p>
<h4>Definisi &amp; notasi</h4><p>σ: deviasi standar nilai piksel antar-frame; κ<sub>high</sub>, κ<sub>low</sub>: ambang penolakan atas dan bawah (satuan σ); Winsorized: penggantian sementara nilai ekstrem sebelum iterasi clipping.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk N ≥ 15–20 frame, pilih Winsorized Sigma Clipping dengan κ<sub>high</sub> = 3,0 dan κ<sub>low</sub> = 3,0–4,0. 2) Untuk N = 8–14 frame, gunakan Percentile Clipping atau Sigma Clipping dengan κ ≈ 3,0. 3) Periksa peta penolakan (rejection map): jika inti bintang terang terpotong, naikkan κ<sub>high</sub> menjadi 3,5–4,0.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam tumpukan 40 frame pada satu piksel latar, 39 frame bernilai sekitar 1.000 ± 25 ADU dan 1 terkena jejak satelit 18.000 ADU. Pada sigma clipping biasa, lonjakan 18.000 ADU menggelembungkan σ menjadi ~2.680 ADU, sehingga satelit berisiko lolos (18.000 &lt; 1.000 + 3×2.680? Tidak, tetapi hampir lolos jika κ terlalu tinggi). Dengan Winsorized Sigma Clipping, σ tetap ~25 ADU, sehingga 18.000 ADU langsung ditolak dan 39 frame bersih dirata-ratakan. Latihan meniru: Apa arti bentuk-bentuk bintang terang dalam gambar 'high rejection map' hasil stacking? Latihan mengubah: Mengapa dithering antar-subframe wajib agar sigma clipping membersihkan hot pixel?</p>
<h4>Batas Cakupan</h4><p>Membahas parameter clipping standar secara praktis, bukan penurunan statistik distribusi terpotong.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan metode kombinasi subbab B dan memaksimalkan manfaat dithering dari Bab 7E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3.</p>
</details>
<details>
<summary><h3>D. Normalisasi Kecerahan dan Pembobotan Sub-Frame (SNR/FWHM)</h3></summary>
<p><strong>Catatan:</strong> Frame saat target tinggi dan seeing tenang lebih berbobot daripada saat target rendah atau berkabut tipis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami normalisasi kecerahan sebelum penolakan outlier dan pembobotan kualitas.</p>
<h4>Poin bahasan</h4><p>Kecerahan latar berubah sepanjang malam akibat posisi Bulan atau polusi cahaya horizon. Tanpa normalisasi (additive/multiplicative scaling), sigma clipping dapat menganggap frame lebih terang sebagai outlier seluruh bidang. Pembobotan (weighting) meningkatkan kontribusi frame ber-SNR tinggi dan FWHM kecil.</p>
<h4>Definisi &amp; notasi</h4><p>w<sub>i</sub>: bobot normalisasi sub-frame ke-i; Scale / Offset: faktor penyesuaian skala sinyal dan latar antar-frame sebelum clipping.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Aktifkan normalisasi (Scale + Offset) saat stacking untuk menyamakan latar dan transmisi awan tipis sebelum clipping. 2) Gunakan pembobotan otomatis berdasarkan estimasi SNR noise latar (misal w<sub>i</sub> ∝ 1/σ<sub>bg,i</sub><sup>2</sup>) atau gabungan SNR dan kebulatan bintang. 3) Pastikan jumlah bobot ternormalisasi Σ w<sub>i</sub> = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Frame awal malam sebelum Bulan terbit memiliki latar 800 ADU dan noise σ = 18 ADU; frame tengah malam setelah Bulan terbit memiliki latar 1.800 ADU dan noise σ = 28 ADU. Normalisasi menyamakan latar sebelum clipping, lalu pembobotan SNR memberi frame bebas Bulan bobot (28/18)<sup>2</sup> ≈ 2,42× lebih besar. Latihan meniru: Hitung rasio bobot w<sub>1</sub>/w<sub>2</sub> berdasarkan varians latar jika σ<sub>bg</sub> frame 1 = 15 ADU dan frame 2 = 30 ADU. Latihan mengubah: Apa yang terjadi pada peta penolakan jika normalisasi latar dimatikan saat menumpuk data dari dua malam dengan kecerahan langit berbeda?</p>
<h4>Batas Cakupan</h4><p>Membahas normalisasi dan pembobotan praktis pada perangkat lunak stacking, bukan pemodelan fotometri absolut (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menjamin integrasi subbab C akurat pada data multi-jam dan multi-malam sebelum evaluasi subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Image Calibration and Stacking; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3.</p>
</details>
<details>
<summary><h3>E. Evaluasi Hasil Stack: Pemeriksaan Sisa Gradien, Jejak, dan Tepi Dithering</h3></summary>
<p><strong>Catatan:</strong> Sebelum peregangan permanen, periksa hasil stack mentah secara agresif dengan auto-stretch sementara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kualitas master light hasil stacking dan mendeteksi cacat tersembunyi sebelum stretching.</p>
<h4>Poin bahasan</h4><p>Hasil stack masih linear sehingga tampak hampir hitam pekat tanpa pratinjau STF (Screen Transfer Function). Periksa tepi bingkai yang tidak terisi penuh akibat dithering atau registrasi (stacking artifacts). Tangani sisa jejak satelit, debu yang gagal dikoreksi flat, atau gradien kuat sebelum peregangan.</p>
<h4>Definisi &amp; notasi</h4><p>Stacking artifact: pita gelap atau bergaris di tepi bingkai akibat pergeseran antar-frame; STF: peregangan pratinjau layar non-destruktif.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Terapkan STF sementara pada master light untuk melihat isi tersembunyi. 2) Potong (crop) tepi bingkai yang menunjukkan garis patah atau penurunan SNR akibat pergeseran dithering/meridian. 3) Periksa donat debu (flat gagal) atau jejak satelit (perlu pengetatan κ&lt;sub&gt;high&lt;/sub&gt;) sebelum Bab 15.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah menumpuk 60 frame dengan dithering 15 piksel, tepi kiri dan bawah master light menunjukkan jalur gelap selebar 20 piksel dengan pola noise tinggi. Pemotongan tepi (dynamic crop) sebesar 25 piksel di keempat sisi membuang area rendah SNR agar ekstraksi gradien dan histogram tidak terkecoh tepi hitam. Latihan meniru: Mengapa tepi stacking artifact wajib dipotong (crop) sebelum menjalankan alat penghapus gradien atau Auto-Stretch? Latihan mengubah: Jika donat debu gelap tetap tampak pada master light meski sudah memakai flat frame, apa dua penyebab paling mungkin?</p>
<h4>Batas Cakupan</h4><p>Membahas kontrol kualitas hasil stack pengantar, bukan penulisan skrip diagnostik lanjutan.</p>
<h4>Keterkaitan</h4><p>Menjembatani proses stacking (Bab 14) dengan peregangan citra (Bab 15).</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Linear Image Processing.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pengolahan Dasar: Stretching (Linear ke Non-Linear)</h2></summary>
<p><strong>Catatan:</strong> Data sensor bersifat linear sehingga sebagian besar detail nebula tersembunyi di nilai piksel sangat rendah dan harus diregangkan secara non-linear agar tampak oleh mata.</p>
<details>
<summary><h3>A. Memahami Citra Linear dan Membaca Histogram 16-Bit/32-Bit</h3></summary>
<p><strong>Catatan:</strong> Dalam citra linear hasil stack, 99% informasi nebula redup menumpuk di sisi paling kiri histogram.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca bentuk histogram citra linear serta memahami perbedaan skala linear dan persepsi kecerahan mata manusia.</p>
<h4>Poin bahasan</h4><p>Sensor kamera mencatat foton secara proporsional linear: dua kali lipat foton menghasilkan dua kali lipat nilai piksel. Sebaliknya, mata manusia dan layar monitor merespons kecerahan secara logaritmik atau kurva gamma. Pada citra linear 16-bit (0–65.535), latar langit dan nebula redup sering berada di rentang 200–1.500 ADU saja, tampak hitam di layar.</p>
<h4>Definisi &amp; notasi</h4><p>Citra linear: data intensitas sebanding langsung dengan jumlah foton masuk; Histogram: grafik sebaran frekuensi nilai piksel dari hitam (0) ke putih (1 atau 65.535); Black point: batas titik hitam.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi nilai 16-bit ke skala ternormalisasi [0, 1]: x = ADU / 65.535. 2) Periksa posisi puncak latar langit (sky peak) pada histogram linear: idealnya terpisah jelas dari sumbu nol (x ≈ 0,005–0,03) sebelum stretching. 3) Simpan salinan arsip hasil stack linear sebelum melakukan modifikasi non-linear.</p>
<h4>Contoh &amp; latihan</h4><p>Pada hasil stack linear 16-bit, latar langit berada di 950 ADU (x ≈ 0,0145) dan nebula redup di 1.250 ADU (x ≈ 0,0191). Selisih keduanya hanya 0,46% dari rentang penuh sehingga terlihat gelap gulita di monitor tanpa stretch, padahal sinyal nebula sebenarnya 300 ADU di atas latar. Latihan meniru: Nyatakan nilai 1.966 ADU dan 32.768 ADU (16-bit) dalam skala ternormalisasi [0, 1]. Latihan mengubah: Mengapa langkah koreksi warna latar dan penghapusan gradien paling akurat dilakukan saat citra masih berstatus linear?</p>
<h4>Batas Cakupan</h4><p>Membahas pembacaan histogram linear untuk astrofotografi dasar, bukan teori kolorimetri ICC penuh.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar konseptual untuk membedakan pratinjau STF dari peregangan permanen pada subbab B.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Stretching); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Linear Image Processing.</p>
</details>
<details>
<summary><h3>B. Screen Transfer Function (STF) vs Peregangan Permanen</h3></summary>
<p><strong>Catatan:</strong> STF hanya mengubah tampilan layar, bukan nilai piksel asli, sedangkan peregangan permanen mengubah data citra secara ireversibel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan STF saat pengolahan linear, lalu menerapkan peregangan permanen dengan urutan benar.</p>
<h4>Poin bahasan</h4><p>Selama citra masih linear, aktifkan pratinjau STF untuk melihat gradien, warna, dan ketajaman tanpa merusak data. Jika diekspor ke JPEG/PNG saat linear dengan STF menyala, file tetap gelap gulita. Jalankan peregangan permanen (Histogram Transformation atau Curves), lalu matikan STF.</p>
<h4>Definisi &amp; notasi</h4><p>STF (Auto-Stretch): fungsi transfer layar non-destruktif; MTF (Midtones Transfer Function): kurva matematis pemetaan nilai tengah (midtone); Peregangan permanen: penulisan ulang nilai piksel ke skala non-linear.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Nyalakan STF sebagai kaca pembesar selama tahap linear (crop, background extraction, color calibration). 2) Sebelum ekspor atau pengeditan non-linear, matikan STF dan terapkan peregangan permanen. 3) Jangan biarkan STF aktif saat menjalankan Histogram Transformation, karena citra tampak teregang ganda (putih silau).</p>
<h4>Contoh &amp; latihan</h4><p>Pemula menerapkan kurva STF ke Histogram Transformation, lalu layar hampir putih seluruhnya dan ia mengira data rusak. Padahal pratinjau STF masih aktif di jendela tampilan, di atas data yang sudah diregangkan permanen. Tekan tombol reset STF untuk menampilkan hasil stretch yang kontras dan seimbang. Latihan meniru: Bagaimana memeriksa apakah citra di ruang kerja masih linear atau sudah di-stretch permanen? Latihan mengubah: Apa akibatnya jika ekstraksi gradien atau kalibrasi warna berbasis bintang dijalankan setelah citra di-stretch permanen?</p>
<h4>Batas Cakupan</h4><p>Membahas pemisahan alur linear dan non-linear, bukan pemrograman shader tampilan GPU.</p>
<h4>Keterkaitan</h4><p>Mengantarkan langsung ke mekanika pengendalian Histogram Transformation pada subbab C.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Stretching); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Non-Linear Image Processing.</p>
</details>
<details>
<summary><h3>C. Histogram Transformation: Mengatur Black Point dan Midtone Slider</h3></summary>
<p><strong>Catatan:</strong> Menggeser midtone ke kiri mengangkat sinyal redup ke rentang tampak; menggeser black point menjadikan latar abu-abu gelap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan peregangan bertahap pada shadows (black point), midtones, dan highlights dengan Histogram Transformation.</p>
<h4>Poin bahasan</h4><p>Beberapa iterasi kecil lebih mudah dikontrol daripada satu peregangan agresif. Menggeser slider midtone (m) ke nilai kecil (misal 0,10–0,25) meningkatkan kecerahan bagian gelap dan tengah tanpa langsung menjenuhkan bagian terang. Slider shadows (s) menggeser titik hitam ke kaki kiri puncak histogram.</p>
<h4>Definisi &amp; notasi</h4><p>m: parameter midtones pada MTF (0 &lt; m &lt; 1; m = 0,5 berarti linear); s: shadows/black point; h: highlights/white point; MTF(m, x): fungsi transfer midtones.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Fungsi MTF baku: MTF(m, x) = (m − 1)·x / ((2m − 1)·x − m) untuk x ∈ [0, 1]. 2) Lakukan 2–4 putaran kecil: turunkan m ke ~0,20, terapkan, lalu geser s mendekati kaki kiri puncak histogram dengan sedikit ruang agar tidak terpotong. 3) Targetkan puncak latar langit akhir pada 10–15% kecerahan (x ≈ 0,10–0,15, bukan 0,00 hitam pekat).</p>
<h4>Contoh &amp; latihan</h4><p>Pada piksel nebula x = 0,02 dan peregangan midtone m = 0,10, nilai baru MTF(0,10; 0,02) = (−0,90 · 0,02) / (−0,80 · 0,02 − 0,10) = −0,018 / (−0,116) ≈ 0,155. Bintang agak terang pada x = 0,40 naik menjadi (−0,90 · 0,40) / (−0,80 · 0,40 − 0,10) = 0,36 / 0,42 ≈ 0,857, belum mencapai 1,0. Latihan meniru: Hitung MTF(m, x) untuk latar x = 0,01 dengan m = 0,10. Latihan mengubah: Mengapa puncak latar langit tepat di nilai 0 (hitam mutlak) membuat foto astrofotografi tampak tidak alami dan menghilangkan debu redup?</p>
<h4>Batas Cakupan</h4><p>Membahas teknik dasar Histogram Transformation pada rentang 0–1, bukan algoritma peregangan otomatis kompleks.</p>
<h4>Keterkaitan</h4><p>Teknik inti stretching ini diperluas dengan Curves dan Arcsinh pada subbab D.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Stretching); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 4, §4.3.</p>
</details>
<details>
<summary><h3>D. Peregangan Lanjutan Pengantar: Curves Transformation dan Arcsinh Stretch</h3></summary>
<p><strong>Catatan:</strong> Curves mengatur kontras lokal, sedangkan Arcsinh stretch menjaga rasio warna bintang dan nebula saat peregangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai Curves Transformation untuk menyempurnakan kontras non-linear dan Arcsinh stretch untuk menjaga saturasi bintang.</p>
<h4>Poin bahasan</h4><p>Setelah peregangan awal dengan histogram, Curves berbentuk S lembut mencerahkan nebula dan menahan latar tetap gelap. Peregangan biasa cenderung memutihkan inti bintang karena tiap kanal RGB mendekati 1 secara terpisah. Arcsinh stretch menghitung faktor skala dari luminansi total untuk menjaga rasio R:G:B dan warna bintang.</p>
<h4>Definisi &amp; notasi</h4><p>Curves: pemetaan input-ke-output berbasis titik kontrol polinomial/spline; Arcsinh stretch: peregangan dengan fungsi sinus hiperbolik invers; S-curve: kurva penguat kontras daerah tengah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jaga warna bintang dengan peregangan awal Arcsinh (faktor stretch 10–100); naikkan black point secukupnya agar latar tidak memerah atau berubah warna. 2) Sempurnakan dengan Curves: pasang 1 titik jangkar di puncak latar langit dan naikkan sedikit titik pada level nebula. 3) Jaga kurva tetap monoton naik untuk mencegah inversi nada.</p>
<h4>Contoh &amp; latihan</h4><p>Saat gugus bintang M45 diregangkan hanya dengan Histogram Transformation, inti bintang biru Pleiades hampir putih. Gabungkan Arcsinh stretch awal faktor 50×, Histogram, dan Curves S lembut untuk menjaga rona biru cemerlang bintang serta nebula refleksi di sekitarnya. Latihan meniru: Di bagian kurva mana titik jangkar ditempatkan agar latar langit tidak ikut terang saat nebula diangkat? Latihan mengubah: Mengapa kurva yang sempat turun (kemiringan negatif) menghasilkan artefak cincin gelap di sekitar inti galaksi?</p>
<h4>Batas Cakupan</h4><p>Pengantar Curves dan Arcsinh untuk pemula, bukan teknik masking multi-skala atau Generalized Hyperbolic Stretch mendalam (Buku 15).</p>
<h4>Keterkaitan</h4><p>Melengkapi Histogram Transformation subbab C sebelum memeriksa batas kliping pada subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Non-Linear Image Processing; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Stretching).</p>
</details>
<details>
<summary><h3>E. Pengendalian Kliping (Clipping), Posterisasi, dan Penjagaan Warna Bintang</h3></summary>
<p><strong>Catatan:</strong> Peregangan berlebihan memotong data di ujung hitam atau putih dan menimbulkan pita patah (posterisasi) jika kedalaman bit tidak dijaga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi dan mencegah shadow clipping, highlight clipping, dan posterisasi saat stretching.</p>
<h4>Poin bahasan</h4><p>Shadow clipping terjadi saat black point melewati kaki kiri histogram, mengubah detail debu redup dan noise latar menjadi nol. Highlight clipping memotong inti nebula atau bintang menjadi putih mati bernilai 1,0. Mengolah citra dalam mode 8-bit sebelum stretching selesai mempercepat posterisasi (tangga warna patah).</p>
<h4>Definisi &amp; notasi</h4><p>Shadow clipping: persentase piksel bernilai 0 akibat black point terlalu tinggi; Highlight clipping: persentase piksel bernilai maksimum (1,0 atau 255); Posterisasi: gradasi halus menjadi pita diskrit.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Olah dan regangkan citra dalam ruang 16-bit atau 32-bit floating point; konversi ke 8-bit JPEG saat ekspor. 2) Cek statistik clipping; jaga shadow clipping ≤ 0,01%–0,05% (mendekati nol). 3) Pantau highlight clipping di inti objek terang; kurangi agresivitas stretch jika area putih melebar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada histogram akhir, menggeser black point dari 0,008 ke 0,025 menaikkan shadow clipping dari 0,002% ke 12,4%, menghapus halo redup galaksi M31 dan membuat latar seperti guntingan kertas hitam. Mengembalikan black point ke 0,010 memulihkan transisi halo dengan clipping 0,01%. Latihan meniru: Berapa batas aman shadow clipping saat menyelesaikan Histogram Transformation? Latihan mengubah: Mengapa peregangan besar pada perangkat lunak penyunting foto mode 8-bit memicu pita melingkar (banding/posterisasi) di gradien langit?</p>
<h4>Batas Cakupan</h4><p>Membahas pencegahan artefak dasar peregangan citra, bukan kalibrasi profil cetak atau manajemen warna lanjut.</p>
<h4>Keterkaitan</h4><p>Menutup materi pengolahan dasar (Bab 13–15) dan membekali studi kasus objek terang M31 dan M42 (Bab 16–17).</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Stretching); Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 4, §4.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus Objek Terang I: Galaksi Andromeda (M31)</h2></summary>
<p><strong>Catatan:</strong> Galaksi Andromeda merupakan target paling populer bagi pemula, namun rentang dinamis ekstrem antara inti yang sangat terang dan lengan spiral redup menuntut teknik khusus.</p>
<details>
<summary><h3>A. Karakteristik Fisik di Bingkai: Rentang Dinamis Inti vs Lengan Luar</h3></summary>
<p><strong>Catatan:</strong> M31 membentang lebih dari 3° di langit (enam kali lebar Bulan purnama), dengan inti ribuan kali lebih terang daripada tepi halo.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kontras kecerahan dan bentang sudut Galaksi Andromeda serta satelitnya (M32 dan M110) untuk merencanakan bidikan.</p>
<h4>Poin bahasan</h4><p>Pemula sering terkejut M31 terlalu besar untuk teleskop berfokus panjang, sehingga hanya intinya yang muat. Inti mudah jenuh dalam hitungan menit, sedangkan pita debu dan lengan luar perlu integrasi berjam-jam. Bingkai yang baik menyertakan M32 di tepi piringan dan M110 di sisi seberangnya.</p>
<h4>Definisi &amp; notasi</h4><p>d<sub>M31</sub>: bentang sudut M31 (~3,2° × 1,0°); M32 &amp; M110: dua galaksi eliptis kerdil pendamping M31; Rentang dinamis objek: rasio fluks inti terhadap lengan terluar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan dimensi sudut acuan 3,2° × 1,0° (190' × 60') dan margin latar 20–30%. 2) Untuk satu bingkai, pastikan panjang fokus efektif memberi diagonal FOV minimal 3,8°–4,2°. 3) Rencanakan eksposur cukup panjang untuk menampakkan jalur debu gelap di antara lengan spiral.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sensor APS-C (23,5 × 15,6 mm, diagonal 28,2 mm), teleskop f = 800 mm memberi FOV diagonal ≈ 2,02°, sehingga hampir separuh bentang 3,2° M31 terpotong. Refraktor f = 360–400 mm menghasilkan FOV diagonal ~4,0°–4,5° dan menampung M31, M32, serta M110. Latihan meniru: Hitung FOV diagonal sensor full-frame (diagonal 43,3 mm) pada panjang fokus 600 mm, lalu tentukan apakah M31 muat dalam satu bingkai. Latihan mengubah: Mengapa lengan luar M31 tetap memerlukan total integrasi berjam-jam meski magnitudo tampak totalnya +3,4?</p>
<h4>Batas Cakupan</h4><p>Membahas karakter pengamatan dan framing M31 untuk astrofotografi, bukan dinamika galaksi.</p>
<h4>Keterkaitan</h4><p>Menerapkan hitungan FOV Bab 1C pada target nyata dan mendasari pilihan panjang fokus subbab B.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 1, §1.6 &amp; Bab 5, §5.2; Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
<details>
<summary><h3>B. Framing M31 pada Panjang Fokus 200–600 mm dan Orientasi Rotasi</h3></summary>
<p><strong>Catatan:</strong> Memutar kamera agar sumbu panjang galaksi sejajar diagonal sensor memaksimalkan ruang tanpa lensa lebih pendek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan panjang fokus ideal 200–600 mm dan sudut rotasi kamera (Position Angle) untuk komposisi M31.</p>
<h4>Poin bahasan</h4><p>Piringan M31 membentang miring sekitar PA ≈ 35°–40° terhadap utara langit. Menyelaraskan diagonal sensor persegi panjang (rasio 3:2) dengan sumbu panjang M31 memungkinkan galaksi utuh dimuat pada panjang fokus hingga 500–600 mm (full-frame) atau 350–450 mm (APS-C). Jika panjang fokus lebih besar, gunakan mosaik 2 panel (Bab 12).</p>
<h4>Definisi &amp; notasi</h4><p>PA<sub>obj</sub>: sudut orientasi sumbu mayor galaksi di langit (°); Framing diagonal: menyelaraskan objek sepanjang diagonal sensor d<sub>diag</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada sensor rasio 3:2, panjang diagonal = √(1,5<sup>2</sup> + 1<sup>2</sup>)/1,5 = 1,20× lebar sisi panjang sensor. 2) Putar kamera hingga sisi panjang atau diagonal mendekati PA ≈ 35° (atau cek M32 dan M110 dengan perangkat lunak framing planetarium). 3) Jika FOV kurang, rancang mosaik 1×2 panel sepanjang sumbu mayor M31.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan sensor APS-C (23,5 × 15,6 mm) dan lensa telefoto/refraktor f = 420 mm, FOV horizontal 3,20°, vertikal 2,13°, dan diagonal 3,84°. Pada posisi mendatar (0°), ujung M31 hampir menyentuh tepi kiri-kanan; rotasi kamera ~35° agar sejajar diagonal menyisakan margin ~0,32° di kedua ujung. Latihan meniru: Hitung FOV diagonal sensor Micro Four Thirds (17,3 × 13,0 mm, diagonal 21,6 mm) pada f = 300 mm. Latihan mengubah: Apa yang perlu dipertimbangkan terkait pengambilan flat frame jika kamera diputar untuk framing sebelum sesi?</p>
<h4>Batas Cakupan</h4><p>Membahas geometri komposisi M31 pada rig kamera-teleskop, bukan estetika seni rupa umum.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan framing subbab A sebelum menentukan strategi eksposur ganda pada subbab C.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Site and Image Planning; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Sensor size and field of view).</p>
</details>
<details>
<summary><h3>C. Strategi Eksposur Ganda: Seri Core Pendek dan Seri Halo Panjang</h3></summary>
<p><strong>Catatan:</strong> Dua durasi eksposur menjaga inti galaksi tajam dan merekam lengan terluar yang redup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun akuisisi dua tingkat eksposur (misal 30 s dan 180 s) untuk mengatasi saturasi inti M31.</p>
<h4>Poin bahasan</h4><p>Pada optik cepat f/4–f/5, eksposur 180–300 s sering menjenuhkan pusat inti M31 pada 65.535 ADU, sedangkan 30 s kurang untuk mengangkat lengan terluar dan aliran bintang di atas read noise. Integrasi utama dengan eksposur panjang (misal 3–4 jam × 180 s), ditambah 20–30 menit eksposur pendek (30 s), menghasilkan data lengkap untuk HDR.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>long</sub>: durasi sub-frame utama untuk halo dan jalur debu (s); t<sub>short</sub>: durasi sub-frame pendek untuk inti tak jenuh (s); R<sub>exp</sub> = t<sub>long</sub> / t<sub>short</sub>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Uji sub-frame panjang (misal 120–180 s), lalu cek piksel jenuh di pusat inti M31. 2) Jika jenuh, turunkan durasi t<sub>short</sub> menjadi 1/4 hingga 1/6 t<sub>long</sub> sampai piksel inti maksimal ≤ 60–70% kapasitas penuh. 3) Samakan ISO/gain kedua set agar kalibrasi flat mudah, lalu ambil dark untuk tiap durasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada refraktor f/4,8 dengan gain 100, uji t<sub>long</sub> = 180 s menampakkan lengan luar, tetapi 450 piksel inti M31 jenuh pada 65.535 ADU. Fotografer mengambil 60 × 180 s (3 jam) untuk halo dan 40 × 30 s (20 menit) di akhir sesi. Pada 30 s, puncak inti hanya ~18.500 ADU (28% penuh), tanpa saturasi. Latihan meniru: Jika Anda mengambil 50 × 180 s dan 30 × 30 s pada suhu sama, frame kalibrasi tambahan apa yang diperlukan agar set 30 s terkalibrasi penuh? Latihan mengubah: Kapan M31 bisa dipotret dengan satu durasi eksposur tanpa seri HDR?</p>
<h4>Batas Cakupan</h4><p>Membahas akuisisi dua tingkat eksposur untuk M31, bukan pencitraan high-speed lucky imaging.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip batas atas saturasi Bab 10C dan menyiapkan dua master stack untuk HDR pada subbab D.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 13, §13.6; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Exposure and calibration frames).</p>
</details>
<details>
<summary><h3>D. Penggabungan HDR Composition Sederhana dan Peregangan Terkendali</h3></summary>
<p><strong>Catatan:</strong> Penggabungan master stack pendek dan panjang menghasilkan struktur inti kuning-emas M31 tanpa memudarkan lengan biru luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan dua master light hasil stacking, pendek dan panjang, menjadi citra berentang dinamis tinggi, lalu meregangkannya.</p>
<h4>Poin bahasan</h4><p>Kedua master stack harus diregistrasi sejajar sempurna dan disamakan latar belakangnya. Algoritma HDR Composition mengganti piksel master panjang yang mendekati atau melewati ambang saturasi (misal &gt; 80% penuh) dengan nilai master pendek dikalikan rasio durasi. Alternatifnya, regangkan keduanya terpisah dan padukan memakai layer mask lembut.</p>
<h4>Definisi &amp; notasi</h4><p>Binarizing threshold: ambang nilai piksel saat data panjang mulai diganti data pendek; Mask feathering: penghalusan tepi masker perpaduan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kalibrasi, registrasi ke frame acuan, lalu stack master panjang (M<sub>long</sub>) dan pendek (M<sub>short</sub>). 2) Hapus gradien saat keduanya masih linear. 3) Jalankan HDR Composition (ganti area di atas 0,80 pada M<sub>long</sub> dengan M<sub>short</sub> terskala) atau padukan hasil stretch memakai masker gradien radial halus pada inti.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah M<sub>long</sub> (180 s) dan M<sub>short</sub> (30 s, faktor skala 6×) digabung dengan ambang saturasi 0,80 dan radius feather 50 piksel, inti M31 menampilkan gradasi hangat hingga titik pusat, bukan bercak putih datar. Rasio SNR lengan luar tetap sepenuhnya berasal dari data 3 jam. Latihan meniru: Mengapa kedua master harus diregistrasi ke satu frame acuan sebelum digabung? Latihan mengubah: Apa artefak visual jika gambar dipadukan dengan masker terlalu tajam tanpa feathering?</p>
<h4>Batas Cakupan</h4><p>Membahas penggabungan HDR dua tingkat untuk pemula, bukan algoritma HDR multiscale wavelet kompleks (Buku 15).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti akuisisi subbab C dan menerapkan teknik stretching Bab 15 pada studi kasus nyata.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 13, §13.6; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Non-Linear Image Processing.</p>
</details>
<details>
<summary><h3>E. Keseimbangan Warna Galaksi dan Penanganan Gradien Ringan pada M31</h3></summary>
<p><strong>Catatan:</strong> M31 memenuhi hampir seluruh bingkai, menyamarkan batas halo asli dan gradien polusi cahaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghilangkan gradien langit sekitar M31 tanpa mengikis halo, serta menyeimbangkan warna inti hangat dan lengan biru.</p>
<h4>Poin bahasan</h4><p>Kesalahan klasik saat memproses M31 ialah menaruh sampel ekstraksi gradien di atas halo redup, sehingga perangkat lunak menganggapnya polusi cahaya lalu menghapusnya. Letakkan sampel latar hanya di sudut bingkai yang bebas dari piringan M31. Setelah gradien bersih, kalibrasi warna menyeimbangkan inti tua kekuningan dan lengan pembentukan bintang kebiruan.</p>
<h4>Definisi &amp; notasi</h4><p>Sample points: titik sampel latar murni untuk memodelkan gradien; Background neutralization: menyamakan nilai R, G, B pada latar langit gelap.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Nyalakan STF kuat untuk melihat batas terluar halo M31 sebelum menaruh sampel gradien. 2) Tempatkan sampel hanya di sudut kosong dan gunakan model polinomial berderajat rendah (derajat 1 atau 2). 3) Lakukan background neutralization, lalu color calibration dengan bintang medan atau seluruh galaksi sebagai acuan putih seimbang.</p>
<h4>Contoh &amp; latihan</h4><p>Ekstraksi gradien otomatis tanpa pengecekan menaruh 8 sampel di tepi piringan M31, menciptakan cincin gelap. Hapus sampel di atas halo; gunakan 12 titik di keempat sudut terluar dengan model derajat 1 (linear). Gradien lampu jalan terangkat bersih, sementara halo M31 tetap menyatu mulus dengan latar. Latihan meniru: Mengapa model gradien berderajat tinggi (misal derajat 4) berbahaya untuk objek yang memenuhi hampir seluruh bidang pandang seperti M31? Latihan mengubah: Warna alami apa yang tampak pada inti M31 dibanding lengan spiral luar setelah kalibrasi warna tepat?</p>
<h4>Batas Cakupan</h4><p>Membahas koreksi gradien dan keseimbangan warna praktis untuk M31, bukan spektrofotometri galaksi.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus M31 (Bab 16) dan menjadi pembanding tantangan nebula emisi di Bab 17.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3 (Color in digital images); Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Linear Image Processing.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Objek Terang II: Nebula Orion (M42) dan Trapezium</h2></summary>
<p><strong>Catatan:</strong> Nebula Orion sangat cerah dan kaya struktur debu, namun inti Trapezium yang amat terang jauh lebih cepat jenuh daripada inti M31.</p>
<details>
<summary><h3>A. Kontras Ekstrem: Gugus Bintang Trapezium vs Debu Molekuler Redup</h3></summary>
<p><strong>Catatan:</strong> Empat bintang utama Trapezium di jantung M42 bersinar ratusan kali lebih terang daripada filamen debu cokelat di sekitarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami kecerahan M42, dari Trapezium hingga M43 dan awan debu latar, untuk merencanakan eksposur.</p>
<h4>Poin bahasan</h4><p>M42 terlihat dengan mata telanjang. Inti Huygensian di sekitar gugus Trapezium memutih dalam 30–60 detik pada optik cepat, sedangkan awan debu molekuler kemerahan-cokelat di sekelilingnya memerlukan integrasi berjam-jam. Keberhasilan memotret M42 diukur dari kemampuan memisahkan empat bintang Trapezium (θ¹ Orionis A–D).</p>
<h4>Definisi &amp; notasi</h4><p>Trapezium (θ¹ Orionis): gugus bintang muda bermagnitudo ~5–8 di pusat M42, terpisah ~8"–21"; M43: nebula pendamping di utara M42; Running Man (NGC 1977): nebula refleksi biru di dekatnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk memotret M42, M43, dan Running Man, gunakan FOV minimal 1,5°–2,0° (misal f = 350–600 mm pada APS-C). 2) Periksa resolusi skala piksel ("/piksel) agar jarak pisah bintang Trapezium (~8,7" terkecil antar-komponen utama) tercuplik minimal 3–5 piksel. 3) Siapkan dua hingga tiga durasi eksposur.</p>
<h4>Contoh &amp; latihan</h4><p>Pada refraktor f = 480 mm dengan kamera berpiksel 3,76 μm, skala piksel adalah (3,76 / 480) · 206,265 ≈ 1,62"/piksel. Jarak pisah terkecil dua bintang utama Trapezium (8,7") terbentang 8,7 / 1,62 ≈ 5,4 piksel, cukup terpisah jika inti tidak jenuh dan fokus akurat. Latihan meniru: Hitung skala piksel dan jumlah piksel pemisah komponen Trapezium (8,7") jika f = 600 mm dan ukuran piksel 4,3 μm. Latihan mengubah: Mengapa tanpa sub-eksposur pendek, keempat bintang Trapezium melebur menjadi satu gumpalan putih meskipun resolusi skala piksel mencukupi?</p>
<h4>Batas Cakupan</h4><p>Membahas anatomi pengamatan dan tantangan framing M42 bagi astrofotografer, bukan fisika daerah H II.</p>
<h4>Keterkaitan</h4><p>Melanjutkan studi kasus objek terang Bab 16 ke nebula emisi, lalu mengarahkan ke strategi multi-eksposur subbab B.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 5, §5.2 &amp; Bab 13, §13.6; Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
<details>
<summary><h3>B. Pengaturan Sub-Frame Pendek (10–30 s) dan Panjang (120–300 s)</h3></summary>
<p><strong>Catatan:</strong> M42 kerap memerlukan tiga lapisan eksposur: 10–20 detik untuk Trapezium dan 120–240 detik untuk debu luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan durasi dan jumlah frame tiap tingkatan eksposur M42 sesuai kecepatan optik (f-number) rig.</p>
<h4>Poin bahasan</h4><p>Pada f/4–f/5, 15 detik biasanya menjaga Trapezium jauh di bawah saturasi, 60 detik merekam struktur tengah, dan 180–240 detik menampakkan debu redup. Karena M42 sering difoto pemula tanpa filter atau dengan filter broadband/dual-band, batasi durasi panjang agar bintang terang Orion tidak mekar lebar. Tiap kelompok durasi memerlukan frame kalibrasi yang sesuai.</p>
<h4>Definisi &amp; notasi</h4><p>t<sub>core</sub>: eksposur sangat pendek untuk menyelamatkan Trapezium (5–30 s); t<sub>mid</sub>: eksposur menengah (45–90 s); t<sub>dust</sub>: eksposur panjang untuk debu redup (120–300 s).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Uji t<sub>core</sub> pada 10–15 s; pastikan ADU piksel puncak di sekitar θ¹ Orionis C &lt; 60% penuh. 2) Ambil 30–50 frame t<sub>core</sub> agar inti bebas noise saat dicangkokkan. 3) Gunakan 70–85% waktu sesi untuk t<sub>dust</sub> guna mengangkat SNR debu redup.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sesi 3 jam dengan teleskop f/5, fotografer mengambil 45 frame × 15 s (11,25 menit) untuk Trapezium, 20 frame × 60 s (20 menit) untuk wilayah tengah, dan 50 frame × 180 s (2,5 jam) untuk debu luar. Sisa ~18 menit untuk dithering dan dark 15 s serta 60 s (dark 180 s dari pustaka). Latihan meniru: Jika hanya mengambil dua set eksposur pada rig f/6 (15 s dan 180 s) dalam 2 jam bersih, bagaimana pembagian frame yang masuk akal? Latihan mengubah: Mengapa seri t<sub>core</sub> cukup 10–15 menit, dibanding 2 jam untuk seri t<sub>dust</sub>?</p>
<h4>Batas Cakupan</h4><p>Membahas pembagian waktu eksposur M42, bukan skrip otomasi kompleks.</p>
<h4>Keterkaitan</h4><p>Menerapkan batasan saturasi Bab 10C dan menyiapkan data untuk masking dan blending pada subbab C.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 13, §13.6; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2.</p>
</details>
<details>
<summary><h3>C. Masking dan Layer Blending HDR Dasar untuk Menyelamatkan Trapezium</h3></summary>
<p><strong>Catatan:</strong> Memadukan inti tumpukan pendek ke tumpukan panjang dengan masker lembut menjaga struktur pusat tanpa cincin gelap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan masking dan blending sederhana, melalui HDR otomatis atau lapisan manual, untuk memadukan Trapezium.</p>
<h4>Poin bahasan</h4><p>Setelah master stack (15 s dan 180 s) diregangkan dengan keseimbangan warna serupa, tempatkan master pendek di atas master panjang. Masker luminansi atau kuas radial lembut hanya menyingkap inti Trapezium dari lapisan pendek. Buat transisi sangat halus agar kontras atau warna inti dan sayap nebula tampak seragam.</p>
<h4>Definisi &amp; notasi</h4><p>Luminance mask: masker abu-abu yang putihnya membuka lapisan atas sesuai kecerahan piksel; Layer blending: penggabungan dua lapisan melalui transparansi α(x, y).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Samakan ukuran, registrasi, dan gradien kedua master sebelum blending. 2) Perpaduan piksel: I<sub>akhir</sub> = α · I<sub>pendek</sub> + (1 − α) · I<sub>panjang</sub>, dengan α ∈ [0, 1] mendekati 1 hanya di inti jenuh. 3) Haluskan masker (Gaussian blur radius 20–50 piksel) agar transisi tak terlihat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada batas transisi inti M42, master panjang bernilai 0,92, master pendek 0,72, dan masker α = 0,50. Hasilnya I<sub>akhir</sub> = 0,50 · 0,72 + 0,50 · 0,92 = 0,82, menghasilkan transisi mulus tanpa batas patahan. Latihan meniru: Hitung I<sub>akhir</sub> jika I<sub>panjang</sub> = 0,98, I<sub>pendek</sub> = 0,68, dan α = 0,75. Latihan mengubah: Apa gejala visual jika lapisan pendek diregangkan terlalu gelap sebelum ditempel ke lapisan panjang?</p>
<h4>Batas Cakupan</h4><p>Membahas blending HDR dasar untuk nebula terang, bukan retouching artistik berlebih.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pengolahan spesifik M42 dari akuisisi subbab B ke penanganan bintang terang subbab D.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 3; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Non-Linear Image Processing.</p>
</details>
<details>
<summary><h3>D. Penanganan Bintang Terang dan Refleksi Filter (Halo) di Sekitar Orion</h3></summary>
<p><strong>Catatan:</strong> Rasi Orion memiliki bintang bermagnitudo 1–3 yang mudah memicu halo pantulan pada kaca filter dan adapter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi penyebab halo bintang terang dan difraksi di Orion, serta meminimalkannya di lapangan.</p>
<h4>Poin bahasan</h4><p>Alnitak, Rigel, atau Iota Orionis sering memunculkan cakram halo besar saat memakai filter murah atau berpelapis antirefleksi (AR) kurang baik. Halo juga muncul jika filter terpasang terbalik, dengan sisi memantul menghadap sensor. Mengurangi eksposur dan mendekatkan filter ke sensor memperkecil diameter halo.</p>
<h4>Definisi &amp; notasi</h4><p>Filter halo: pantulan internal cahaya bintang antara permukaan kaca filter dan jendela sensor; Diffraction spike: garis cahaya bintang akibat penyangga cermin sekunder reflektor atau bilah diafragma lensa.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pasang filter, terutama narrowband, sedekat mungkin ke sensor dengan jarak kerja minimal agar pantulan terfokus kecil. 2) Pada lensa kamera, hindari menutup diafragma secara ekstrem jika tak menginginkan banyak cabang bintang dari bilah iris; gunakan step-down ring di depan lensa. 3) Pastikan orientasi filter sesuai instruksi pabrik.</p>
<h4>Contoh &amp; latihan</h4><p>Saat memotret Horsehead dan Flame Nebula dekat Alnitak dengan filter 2 inci berjarak 40 mm dari sensor, muncul halo biru berdiameter 180 piksel. Memindahkan filter ke filter drawer berjarak 18 mm dari sensor mengecilkan halo hingga kurang dari separuh dan melemahkan intensitasnya. Latihan meniru: Mengapa mendekatkan filter ke sensor mengecilkan diameter lingkaran halo pantulan? Latihan mengubah: Bagaimana membedakan halo pantulan filter dari nebula refleksi asli, seperti kabut biru di sekitar Pleiades M45?</p>
<h4>Batas Cakupan</h4><p>Membahas mitigasi fisik refleksi optik pada rig lapangan, bukan desain lapisan tipis antirefleksi (Buku 10).</p>
<h4>Keterkaitan</h4><p>Melengkapi studi kasus Orion sebelum memperkenalkan target pemula lain pada subbab E.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup; Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 7, §7.2.</p>
</details>
<details>
<summary><h3>E. Target Pemula Lain yang Mudah: Pleiades (M45) dan Nebula Laguna (M8)</h3></summary>
<p><strong>Catatan:</strong> Setelah M31 dan M42, gugus terbuka berdebu M45 dan nebula terang M8 menambah variasi warna dan musim pengamatan sepanjang tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merencanakan bingkai dan eksposur M45 dan M8 bagi pemula berdasarkan waktu orbitnya.</p>
<h4>Poin bahasan</h4><p>Pleiades (M45, ukuran ~1,8°) berjaya pada musim penghujan/akhir tahun bersama Orion, dengan nebula refleksi biru halus. Filter narrowband Hα/OIII tidak cocok karena cahayanya berspektrum kontinu. Nebula Laguna (M8, ukuran ~1,5° × 0,7°) terbit tinggi pada pertengahan tahun, kaya emisi Hα merah dan gugus bintang muda. Keduanya cocok untuk rig star tracker 200–400 mm.</p>
<h4>Definisi &amp; notasi</h4><p>Nebula refleksi: awan debu yang memantulkan cahaya biru dari bintang terdekat (spektrum lebar kontinu). Nebula emisi: awan gas terionisasi yang memancarkan garis spektrum spesifik, seperti Hα (656,3 nm).</p>
<h4>Rumus &amp; prosedur</h4><p>1) M45 (nebula refleksi): gunakan filter broadband/UV-IR cut dari langit segelap mungkin, dengan t&lt;sub&gt;sub&lt;/sub&gt; sedang (60–120 s) agar bintang Seven Sisters tidak terlalu mekar. 2) M8 (nebula emisi): gunakan DSLR modifikasi atau filter dual-narrowband, dengan t&lt;sub&gt;sub&lt;/sub&gt; 120–240 s. 3) Gunakan FOV minimal 2,2° × 1,5° agar M45 dan debu sekitarnya leluasa.</p>
<h4>Contoh &amp; latihan</h4><p>Selama 2 jam memotret M45 dari kota dengan filter dual-narrowband Hα/OIII, bintang Pleiades terlihat, tetapi kabut biru Merope nyaris hilang karena pantulannya tersaring celah pita sempit. Filter UV/IR cut biasa dan langit Bortle 4 memunculkan sulur kabut biru lembut M45. Latihan meniru: Mengapa filter narrowband membantu Nebula Laguna (M8), tetapi merugikan Pleiades (M45)? Latihan mengubah: Dari lokasi di Indonesia (lintang sekitar 6° LS hingga 5° LU), pada bulan apa saja M8 berada tinggi dekat zenit dibandingkan M42 dan M31?</p>
<h4>Batas Cakupan</h4><p>Membahas perencanaan rig dan filter bagi pemula lintas musim, bukan katalog lengkap objek langit.</p>
<h4>Keterkaitan</h4><p>Menutup studi kasus objek terang (Bab 16–17) dan mengantar ke panduan diagnosis lapangan serta peta jalan pemula pada Bab 18.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 5, §5.2; Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Tips Pemula, Diagnosis Masalah Lapangan, dan Daftar Periksa Sesi</h2></summary>
<p><strong>Catatan:</strong> Kemampuan membaca gejala cacat pada citra pertama di lapangan menghemat waktu malam berharga dan mempercepat peningkatan kualitas rig.</p>
<details>
<summary><h3>A. Diagnosis Cepat Bentuk Bintang: Coma, Tilt, Polar Alignment, dan Guiding</h3></summary>
<p><strong>Catatan:</strong> Pola bintang di pusat dan empat sudut bingkai membedakan masalah optik dari mekanis mount dalam satu menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendiagnosis cacat bentuk bintang dari satu subframe uji di pusat dan keempat sudut.</p>
<h4>Poin bahasan</h4><p>Jika bintang di pusat dan sudut memanjang searah, sejajar sumbu RA atau Dec, penyebabnya pelacakan, angin, atau getaran. Jika pusat bulat, tetapi keempat sudut memanjang simetris ke arah pusat atau melingkar, penyebabnya backfocus atau koma/kurvatur tanpa korektor. Jika hanya satu sisi buram, penyebabnya tilt.</p>
<h4>Definisi &amp; notasi</h4><p>Pola seragam global: semua bintang memanjang searah; Pola simetris radial/tangensial: pusat bulat, sudut berubah; Pola asimetris tepi: satu sisi tajam, sisi lawan buram.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek bintang pusat: jika lonjong, periksa arah elongation terhadap sumbu RA/Dec (sejajar RA = error periodik/guiding RA; sejajar Dec = polar alignment/stiction Dec). 2) Jika pusat bulat tetapi sudut cacat simetris, periksa backfocus (Bab 8C). 3) Jika satu sisi bingkai buram, periksa kelenturan focuser dan tilt (Bab 8E).</p>
<h4>Contoh &amp; latihan</h4><p>Pada eksposur uji 120 s, bintang di pusat dan keempat sudut sama-sama berupa garis pendek timur-barat (sumbu RA) sepanjang 6 piksel. Bentuk identik di seluruh bingkai menunjukkan optik dan backfocus benar; masalahnya pelacakan sumbu RA (keseimbangan atau parameter guiding RA). Latihan meniru: Apa diagnosis jika bintang di pusat bulat tajam 2,0", sudut kiri atas dan kiri bawah 2,1", tetapi sudut kanan atas dan kanan bawah melar 3,9"? Latihan mengubah: Mengapa bintang tampak segitiga atau berujung runcing pada malam sangat dingin, segera setelah teleskop dibawa keluar dari rumah hangat?</p>
<h4>Batas Cakupan</h4><p>Membahas triase visual cacat citra di lapangan, bukan analisis aberasi Zernike tingkat lanjut (Buku 10).</p>
<h4>Keterkaitan</h4><p>Menggabungkan mekanika mount (Bab 3–7) dan koneksi optik (Bab 8–9) menjadi bagan alir diagnosis.</p>
<p><strong>Sumber:</strong> Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Hardware Setup &amp; Bagian Autoguiding and Tracking; Thierry Legault, <em>Astrophotography</em> (2014), Bab 4.</p>
</details>
<details>
<summary><h3>B. Masalah Teknis Lapangan: Kabel Tersangkut, Embun Optik, dan Kegagalan Guider</h3></summary>
<p><strong>Catatan:</strong> Kegagalan sesi lapangan sering disebabkan hal sederhana, seperti kabel tertarik saat meridian flip atau embun pada lensa pemandu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah dan menangani tiga gangguan lapangan tersering: kabel buruk, kondensasi embun, dan hilangnya bintang pemandu.</p>
<h4>Poin bahasan</h4><p>Kabel menjuntai dapat tersangkut di kenop mount atau tertarik saat teleskop melewati meridian. Embun pada lensa utama atau guide scope menurunkan kontras hingga bintang pemandu hilang. Ikat kabel dalam selubung fleksibel menuju poros deklinasi (through-mount atau saddle loop) agar tidak tertarik.</p>
<h4>Definisi &amp; notasi</h4><p>Cable snag: kabel tersangkut hingga menghambat gerak mount atau memutus port USB; Dew point: suhu titik embun udara (°C); Guide star lost: peringatan perangkat lunak saat fluks bintang pemandu di bawah ambang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Sebelum malam gelap, uji putar penuh (slew test) ke kedua sisi meridian untuk memastikan kabel longgar. 2) Pasang sabuk pemanas embun (dew heater) sebelum matahari terbenam agar suhu kaca tetap 2–3 °C di atas titik embun. 3) Jika guider kehilangan bintang, periksa awan tipis, tutup lensa, atau embun pada lensa pemandu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pukul 01.15, grafik autoguider melonjak ke 5" lalu berhenti dengan pesan 'Star Lost'. Sabuk pemanas pemandu terlepas dari colokan daya sehingga lensa guide scope 30 mm berembun pekat, sementara lensa utama tetap jernih karena pemanas aktif. Memasang kembali kabel pemanas memulihkan pemanduan dalam 5 menit. Latihan meniru: Mengapa hub USB dan distribusi daya (power box) di atas teleskop/saddle lebih aman daripada 5 kabel terpisah yang menjuntai ke tanah? Latihan mengubah: Apa akibatnya pada soket USB kamera atau papan kontrol mount jika kelonggaran kabel tidak diperiksa sebelum meridian flip otomatis?</p>
<h4>Batas Cakupan</h4><p>Membahas gangguan teknis operasional lapangan, bukan perbaikan sirkuit elektronik kamera.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perencanaan daya dan embun Bab 1 serta meridian flip Bab 3E.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 10, §10.1; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Portable Systems.</p>
</details>
<details>
<summary><h3>C. Ekspektasi Realistis Waktu Integrasi Total dan Perbandingan Hasil Pemula</h3></summary>
<p><strong>Catatan:</strong> Kualitas foto langit dalam lebih ditentukan total jam pengumpulan cahaya daripada harga kamera.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun ekspektasi realistis tentang perbedaan hasil citra pada integrasi 15 menit, 1 jam, 4 jam, dan 12+ jam.</p>
<h4>Poin bahasan</h4><p>Pemula sering kecewa karena hasil integrasi 20 menit masih berbintik dan datar, padahal foto referensi internet kerap berdurasi 10–30 jam. Sesuai hukum √N (Bab 14A), beralih dari 15 menit ke 1 jam menggandakan SNR, begitu pula dari 1 jam ke 4 jam. Menghabiskan satu malam penuh (3–5 jam) pada satu target lebih memuaskan daripada berpindah ke 5 target semalam.</p>
<h4>Definisi &amp; notasi</h4><p>T<sub>int</sub>: total waktu integrasi kumulatif pada satu target (jam); Budget malam: jam efektif gelap astronomis tanpa awan dalam satu malam.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk objek terang (M31, M42, M45, M8) di langit pedesaan: targetkan minimal 1,5–3 jam agar struktur utama bersih. 2) Untuk nebula redup atau langit kota (Bortle 7–9): targetkan 5–12 jam lintas beberapa malam. 3) Aturan praktis: lebih baik 1 foto tajam 4 jam daripada 4 foto berbintik masing-masing 1 jam.</p>
<h4>Contoh &amp; latihan</h4><p>Di langit Bortle 5, sesi 30 menit pada Nebula Veil hanya menampilkan filamen utama berpasir saat di-stretch. Melanjutkan akuisisi target yang sama hingga total 4 jam (waktu naik 8×, SNR naik √8 ≈ 2,83×) menghaluskan latar dan menampakkan filamen biru oksigen tipis di pusat lengkungan. Latihan meniru: Jika 1 jam integrasi pada suatu target memberi SNR = 6, berapa jam total yang dibutuhkan untuk mencapai SNR = 18 di lokasi dan kondisi langit sama? Latihan mengubah: Mengapa hasil 2 jam di lokasi Bortle 2 jauh lebih bersih daripada 2 jam di Bortle 7 dengan peralatan persis sama?</p>
<h4>Batas Cakupan</h4><p>Membahas perencanaan alokasi waktu integrasi bagi pemula, bukan kalkulator paparan fotometrik observatorium.</p>
<h4>Keterkaitan</h4><p>Menerapkan hukum √N Bab 14A pada strategi pemilihan target di lapangan.</p>
<p><strong>Sumber:</strong> Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 &amp; Bagian 3; Thierry Legault, <em>Astrophotography</em> (2014), Bab 7.</p>
</details>
<details>
<summary><h3>D. Daftar Periksa Lengkap Pra-Sesi, Saat Sesi, dan Pasca-Sesi</h3></summary>
<p><strong>Catatan:</strong> Daftar periksa tertulis mencegah komponen kecil tertinggal, seperti kabel rana, baterai pemanas, atau penutup flat, yang bisa menggagalkan perjalanan ke lokasi gelap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dan menjalankan daftar periksa sebelum berangkat, saat menyetel di lapangan, dan saat membongkar rig.</p>
<h4>Poin bahasan</h4><p>Perjalanan satu hingga dua jam ke lokasi gelap tak memberi ruang untuk kabel atau adaptor tertinggal. Daftar pra-sesi memeriksa baterai, kartu memori, kabel, adaptor ulir, dan cuaca. Saat sesi, verifikasi leveling, balancing, polar alignment, fokus, kalibrasi guider, dan batas meridian. Pasca-sesi, pastikan flat diambil dan data aman.</p>
<h4>Definisi &amp; notasi</h4><p>Checklist pra-sesi: verifikasi perlengkapan dan daya sebelum berangkat; Checklist akuisisi: urutan penyetelan di lapangan; Checklist pasca-sesi: kalibrasi akhir dan pengamanan rig.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pra-sesi: isi penuh baterai, cek ruang penyimpanan, uji koneksi rig di rumah, bungkus adaptor terpisah. 2) Saat sesi: pasang tripod sejajar utara → seimbangkan RA/Dec → polar alignment → fokus → kalibrasi guider → mulai sekuens + cek sub-frame pertama. 3) Pasca-sesi: ambil flat &amp; dark-flat sebelum membongkar optik, lalu simpan penutup lensa kering.</p>
<h4>Contoh &amp; latihan</h4><p>Sore sebelum ke gunung, seorang astrofotografer menguji kabel dan koneksi laptop di rumah. Ia menemukan kabel kontrol mount putus di ujung konektor dan menggantinya dengan kabel cadangan. Di lokasi gelap, checklist 6 langkah selesai dalam 25 menit sebelum senja astronomi berakhir. Latihan meniru: Urutkan lima langkah kritis di lapangan, dari mendirikan mount hingga memulai eksposur light pertama. Latihan mengubah: Mengapa flat frame diambil pasca-sesi sebelum kamera dilepas dari teleskop, bukan setelah tiba di rumah?</p>
<h4>Batas Cakupan</h4><p>Membahas prosedur operasional standar pemula di lapangan, bukan protokol keselamatan umum ekspedisi pegunungan.</p>
<h4>Keterkaitan</h4><p>Merangkum alur operasional Bab 1 hingga Bab 17 sebagai prosedur siap pakai.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 3, §3.8 &amp; Bab 10, §10.1; Chris Woodhouse, <em>The Astrophotography Manual</em>, edisi ke-2 (2017), Bagian Portable Systems.</p>
</details>
<details>
<summary><h3>E. Peta Jalan Peningkatan Rig Bertahap (Dari Tripod Tetap hingga Rig Terotomasi)</h3></summary>
<p><strong>Catatan:</strong> Mount kokoh dan kemampuan mengolah data lebih meningkatkan kualitas daripada langsung mengganti kamera dengan model mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang tahapan peningkatan perangkat keras astrofotografi sesuai anggaran dan penguasaan teknik.</p>
<h4>Poin bahasan</h4><p>Kesalahan mahal pemula ialah memasang teleskop panjang dan kamera mahal pada mount lemah. Mulailah dengan tripod kokoh, kamera dan lensa lebar yang dimiliki, lalu tambahkan star tracker. Berikutnya, gunakan mount khatulistiwa GoTo (GEM/harmonic) dan autoguiding, lalu refraktor apokromatik kecil, kamera berpendingin, serta autofocuser.</p>
<h4>Definisi &amp; notasi</h4><p>Rig Tingkat 1: tripod tetap + DSLR/lensa lebar; Rig Tingkat 2: star tracker + telefoto 135–200 mm; Rig Tingkat 3: mount khatulistiwa + pemandu + refraktor 60–80 mm; Rig Tingkat 4: rig terotomasi penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Prioritas #1: stabilitas mount (alokasikan 40–50% anggaran untuk mount yang mampu memandu sub-detik busur). 2) Prioritas #2: autoguiding dan pembantu fokus (Bahtinov/EAF). 3) Prioritas #3: teleskop koreksi datar dan kamera astro berpendingin, setelah menguasai kalibrasi dan pengolahan dasar.</p>
<h4>Contoh &amp; latihan</h4><p>Pemula beranggaran terbatas dengan DSLR dan lensa 50 mm f/1,8 sebaiknya membeli star tracker portabel dan lensa 135 mm f/2 bekas, bukan teleskop 200 mm bermount tipis. Kuasai polar alignment, kalibrasi, dan stacking pada target luas seperti M31, Cygnus, serta Orion sebelum beralih ke mount GEM. Latihan meniru: Jelaskan mengapa beralih dari tripod tetap ke star tracker memperpanjang waktu eksposur lebih besar daripada mengganti DSLR lama dengan model terbaru. Latihan mengubah: Setelah menguasai rig Tingkat 3 (mount GEM + refraktor 72 mm + autoguiding + DSLR), mana yang diprioritaskan untuk kenyamanan sesi semalam suntuk, kamera astro berpendingin atau autofocuser bermotor, dan mengapa?</p>
<h4>Batas Cakupan</h4><p>Membahas strategi umum pengembangan rig astrofotografi, bukan rekomendasi merek atau harga pasar tertentu.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 12 dengan peta evolusi yang terhubung ke klasifikasi rig pada Bab 1A.</p>
<p><strong>Sumber:</strong> Michael A. Covington, <em>Digital SLR Astrophotography</em>, edisi ke-2 (2018), Bab 1, §§1.6–1.8; Charles Bracken, <em>The Deep-sky Imaging Primer</em>, edisi ke-2 (2017), Bagian 2 (Choosing and using a mount).</p>
</details>
</details>
