<h1>Gaya di Setiap Sendi: Analisis Gaya Statik dan Dinamik Mekanisme</h1>

<h2>Daftar Bab Buku 56</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin | <strong>Buku:</strong> 56</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas analisis gaya statik dan dinamik pada mekanisme planar: diagram benda bebas tiap batang, batang dua dan tiga gaya, metode superposisi grafis, metode kerja virtual, prinsip D'Alembert (gaya inersia dan kopel inersia beserta garis aksi offset), metode matriks analitik Newton-Euler 9x9 untuk empat batang, analisis gaya slider-crank (gas + inersia), perbandingan grafis vs. analitik, lingkaran gesek dasar, ekstraksi beban bantalan dan sambungan pin, mekanisme toggle dan quick-return, serta pengantar balancing gaya goyang tautan. Gaya sendi yang dihitung menjadi masukan beban bagi pemilihan bantalan, ulir, dan sambungan di Buku 02, 06, dan 07. Buku ini secara tegas <strong>tidak</strong> membahas analisis multi-body dinamik mendalam (milik Buku 58), tidak membahas perhitungan tegangan FEA (milik rumpun Gambar Teknik, CAD, dan Simulasi), dan tidak membahas rincian pemilihan ukuran bantalan atau las.</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>Norton, R. L. (2020). <em>Design of Machinery: An Introduction to the Synthesis and Analysis of Mechanisms and Machines</em> (ed. ke-6). McGraw-Hill Education. (Bab 10 &amp; 11).</li>
<li>Uicker, J. J., Pennock, G. R., &amp; Shigley, J. E. (2016). <em>Theory of Machines and Mechanisms</em> (ed. ke-5). Oxford University Press. (Bab 11-13).</li>
<li>Beer, F. P., Johnston, E. R., Cornwell, P. J., Self, B. P., &amp; Sanghi, S. (2020). <em>Vector Mechanics for Engineers: Dynamics</em> (ed. ke-12, SI Units). McGraw-Hill. (Bab 16).</li>
</ul>


<details>
<summary><h2>Bab 1: Dasar Analisis Gaya Statik pada Mekanisme</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi pemisahan diagram benda bebas, syarat kesetimbangan planar, dan klasifikasi batang.</p>
  <details>
  <summary><h3>A. Pengertian Analisis Gaya Statik vs. Dinamik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan gaya inersia dapat diabaikan dibanding beban eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan syarat keberlakuan analisis statik dan analisis dinamik pada mekanisme mesin.</p>
  <h4>Poin bahasan</h4><p>Bandingkan m*a_G terhadap gaya kerja F_ext; mesin lambat/beban berat vs mesin cepat/ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Statik: sum F = 0 dan sum M = 0 (massa/percepatan diabaikan). Dinamik: sum F = m a_G dan sum M_G = I_G alpha.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung percepatan puncak dari kinematika. Langkah 2: kalikan dengan massa batang untuk estimasi m a_G. Langkah 3: bila m a_G < 5% gaya kerja, analisis statik cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dongkrak ulir tangan bekerja sangat lambat sehingga gaya inersia nyaris nol; mesin cetak kecepatan tinggi wajib dianalisis dinamik. Latihan: bila gaya kerja 2.000 N dan gaya inersia 300 N, analisis mana yang wajib dipakai (kunci: dinamik, karena 15% > 5%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis multi-body 3D (milik Buku 58) ataupun FEA (milik CAD & Simulasi).</p>
  <h4>Keterkaitan</h4><p>Membuka rangkaian gaya sendi Buku 56. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi statik pada mekanisme berkecepatan tinggi sehingga beban bantalan terhitung terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Benda Bebas (FBD) Tiap Batang Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi setiap taut dari sambungannya untuk menampakkan gaya dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar FBD lengkap untuk batang biner, terner, dan rangka tetap dengan konvensi aksi-reaksi Newton ketiga.</p>
  <h4>Poin bahasan</h4><p>Tiga persamaan skalar planar per batang bergerak; F_23 = -F_32; notasi subskrip 'oleh pada'.</p>
  <h4>Definisi &amp; notasi</h4><p>F_ij adalah gaya yang dikerjakan batang i pada batang j; berlaku F_ij = -F_ji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pisahkan tiap batang bergerak dari pin dan rangka. Langkah 2: ganti setiap pin dengan dua komponen tak diketahui F_x dan F_y. Langkah 3: tambahkan gaya luar, berat, dan torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme empat batang memiliki 3 batang bergerak (2, 3, 4), sehingga menghasilkan 3 x 3 = 9 persamaan skalar untuk 9 variabel tak diketahui (8 komponen pin + 1 torsi input). Latihan: berapa total persamaan statik planar untuk satu batang bebas (kunci: 3 persamaan).</p>
  <h4>Batas Cakupan</h4><p>Sambungan pin ideal tanpa gesekan pada pemodelan dasar.</p>
  <h4>Keterkaitan</h4><p>Keterampilan wajib seluruh bab Buku 56. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif aksi-reaksi saat memindahkan gaya pin dari satu FBD ke FBD batang tetangga.</p>
  </details>
  <details>
  <summary><h3>C. Batang Dua Gaya (Two-Force Member)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan arah garis kerja gaya dari dua sendi pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa gaya pada batang dua gaya selalu segaris dengan garis hubung kedua pinnya.</p>
  <h4>Poin bahasan</h4><p>Syarat tanpa beban tengah dan tanpa torsi luar; batang lurus maupun melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika hanya dua pin bekerja pada batang biner tanpa torsi: F_A = -F_B dan keduanya kolinear sepanjang garis AB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa apakah ada gaya atau torsi di luar kedua pin. Langkah 2: jika tidak ada, tarik garis lurus penghubung kedua pin. Langkah 3: arah gaya pada pin pasti berada di sepanjang garis tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: coupler batang 3 pada mekanisme empat batang tanpa beban luar merupakan batang dua gaya; jumlah variabel di kedua pin menyusut dari 4 menjadi 1 magnitudo. Latihan: apakah lengan engkol bertorsi input termasuk batang dua gaya (kunci: tidak, karena ada torsi luar).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila berat sendiri atau gaya inersia batang diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Alat penyederhanaan terkuat dalam statika mekanisme. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira batang melengkung dua gaya memiliki garis kerja mengikuti lengkungan batang, padahal tetap garis lurus AB.</p>
  </details>
  <details>
  <summary><h3>D. Batang Tiga Gaya (Three-Force Member) dan Titik Konkuren</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan syarat kesetimbangan momen agar tiga garis kerja berpotongan di satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan arah gaya ketiga yang belum diketahui menggunakan titik perpotongan (konkuren) dua gaya lain.</p>
  <h4>Poin bahasan</h4><p>Jika dua gaya berpotongan di titik P, garis kerja gaya ketiga wajib lewat titik P; kasus khusus sejajar.</p>
  <h4>Definisi &amp; notasi</h4><p>sum M_P = 0 memaksa lengan momen gaya ketiga terhadap P sama dengan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: perpanjang garis kerja dua gaya yang arahnya sudah diketahui hingga bertemu di P. Langkah 2: hubungkan titik aplikasi gaya ketiga ke P. Langkah 3: tutup segitiga gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan ayun (rocker) dengan gaya coupler F_34 diketahui arahnya dan gaya kerja luar F_ext diketahui arahnya, garis kerja reaksi rangka F_14 wajib menuju titik temu keduanya. Latihan: bagaimana jika dua gaya sejajar (kunci: gaya ketiga wajib sejajar pula).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada batang dengan tepat tiga gaya tanpa torsi murni.</p>
  <h4>Keterkaitan</h4><p>Dasar metode grafis statik. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai titik konkuren ketika terdapat torsi murni T pada batang.</p>
  </details>
  <details>
  <summary><h3>E. Hitung Jumlah Variabel Tak Diketahui dan Keterpecahan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem mekanisme statis tertentu (determinate) sebelum berhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan jumlah persamaan kesetimbangan (3n) dengan jumlah gaya/torsi tak diketahui.</p>
  <h4>Poin bahasan</h4><p>Mekanisme 1-DOF dengan 1 input torsi dan 1 beban luar selalu solvable secara unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n batang bergerak: total persamaan = 3n; tiap pin memberi 2 variabel (F_x, F_y), tiap slider tanpa gesekan memberi 1 gaya normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung jumlah batang bergerak n. Langkah 2: jumlahkan variabel di seluruh sambungan dan torsi input T_2. Langkah 3: pastikan jumlah variabel = 3n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme slider-crank ideal memiliki 8 persamaan bebas (karena persamaan momen piston menjadi 0 = 0 bila gaya normal dinding melewati pusat pin torak tanpa offset) dengan 8 variabel tak diketahui: 6 komponen pin (F_12, F_32, F_43), 1 gaya normal dinding, dan 1 torsi input T_12. Latihan: bila ada 12 variabel untuk 3 batang, apa artinya (kunci: statis tak tentu, perlu analisis elastisitas).</p>
  <h4>Batas Cakupan</h4><p>Fokus mekanisme planar ideal 1-DOF.</p>
  <h4>Keterkaitan</h4><p>Cek konsistensi sebelum menyusun matriks Bab 5. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyusun persamaan tanpa mengecek apakah jumlah variabel cocok dengan 3n.</p>
  </details>
  <details>
  <summary><h3>F. Peta Urutan Belajar dan Batas Cakupan Buku</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan navigasi 18 bab analisis gaya statik dan dinamik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur belajar dari statik dasar, superposisi, D'Alembert, matriks analitik, hingga beban bantalan.</p>
  <h4>Poin bahasan</h4><p>Tiga blok: statik & grafis (Bab 1-4), matriks & D'Alembert (Bab 5-9), slider-crank, empat batang, beban bantalan & soal (Bab 10-18).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi konsisten: F_ij (gaya dari i ke j), F_i (gaya inersia), T_i (kopel inersia), T_12 (torsi input dari rangka ke batang 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kuasai FBD dan superposisi statik. Langkah 2: terapkan prinsip D'Alembert. Langkah 3: bandingkan metode grafis dan analitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil gaya pin F_12 dan F_14 dari buku ini menjadi input beban untuk memilih ukuran bantalan di Buku 02. Latihan: sebutkan buku lanjutan untuk analisis FEA tegangan (kunci: rumpun Gambar Teknik, CAD, dan Simulasi).</p>
  <h4>Batas Cakupan</h4><p>Peta konseptual buku.</p>
  <h4>Keterkaitan</h4><p>Membuka keseluruhan materi Buku 56. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoba memilih ukuran bantalan sebelum menyelesaikan gaya puncak dinamis sepanjang siklus 360 derajat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Superposisi Grafis untuk Analisis Gaya</h2></summary>
<p><strong>Catatan:</strong> Memecah masalah multi-beban menjadi beberapa sub-kasus sederhana yang dapat dijumlahkan secara vektor.</p>
  <details>
  <summary><h3>A. Konsep Linearitas dan Prinsip Superposisi Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa efek dari beberapa gaya eksternal boleh dianalisis satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keabsahan superposisi pada mekanisme benda kaku linear tanpa gesekan Coulomb.</p>
  <h4>Poin bahasan</h4><p>Sub-kasus hanya satu beban aktif pada satu waktu; penjumlahan vektor hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>F_total = sum(F_k) dan T_total = sum(T_k) untuk seluruh k beban eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: sisakan satu beban luar aktif, nolkan beban lain. Langkah 2: selesaikan seluruh gaya sendi untuk sub-kasus tersebut. Langkah 3: ulangi untuk beban berikutnya lalu jumlahkan secara vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika empat batang diberi beban luar di batang 3 dan torsi beban di batang 4, selesaikan masing-masing terpisah lalu jumlahkan F_12 = F_12(A) + F_12(B). Latihan: kapan superposisi tidak sah dipakai (kunci: saat terdapat gesekan kering non-linear yang bergantung pada magnitudo gaya normal).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sambungan ideal tanpa gesekan atau dengan gesekan kental linear.</p>
  <h4>Keterkaitan</h4><p>Inti metode klasik grafis. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan superposisi ketika mekanisme memiliki rem atau gesekan kering tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Langkah Superposisi pada Mekanisme Empat Batang Berbeban Ganda</h3></summary>
  <p><strong>Catatan:</strong> Mengubah dua beban simultan menjadi dua sub-masalah batang dua dan tiga gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan F_12, F_23, F_34, F_14, dan T_12 pada mekanisme empat batang dengan beban di coupler dan rocker.</p>
  <h4>Poin bahasan</h4><p>Sub-kasus A: hanya beban coupler aktif (batang 4 menjadi dua gaya? tidak jika ada torsi, atau nolkan T_4). Sub-kasus B: hanya T_4 aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>T_12 = T_12(A) + T_12(B).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: analisis sub-kasus A (F_3 aktif, T_4 = 0). Langkah 2: analisis sub-kasus B (T_4 aktif, F_3 = 0). Langkah 3: jumlahkan seluruh vektor reaksi pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sub-kasus A memberi F_12(A) = 200 N @ 0 deg dan sub-kasus B memberi F_12(B) = 150 N @ 90 deg, total F_12 = 250 N @ 36,9 deg. Latihan: bolehkah kedua magnitudo dijumlahkan langsung 200 + 150 = 350 N (kunci: tidak, wajib penjumlahan vektor).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk analisis satu posisi sesaat.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 2.A. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan magnitudo gaya antar sub-kasus secara skalar tanpa memperhatikan perbedaan sudut.</p>
  </details>
  <details>
  <summary><h3>C. Poligon Gaya Tertutup untuk Batang Tiga Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan magnitudo dua gaya yang arahnya telah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar segitiga gaya skala untuk mencari besar gaya dari titik konkuren.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan ujung ke pangkal; panjang segmen proporsional dengan Newton.</p>
  <h4>Definisi &amp; notasi</h4><p>F_A + F_B + F_ext = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar vektor diketahui F_ext sesuai skala. Langkah 2: tarik garis sejajar arah F_A dari pangkal dan garis sejajar F_B dari ujung. Langkah 3: ukur panjang kedua sisi pertemuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga siku-siku dengan F_ext = 300 N horizontal dan sudut F_A 60 deg dari horizontal, besar F_A = 300 / cos 60 = 600 N dan F_B = 519,6 N vertikal. Latihan: apa makna jika segitiga tidak tertutup (kunci: arah gaya atau tanda belum seimbang).</p>
  <h4>Batas Cakupan</h4><p>Ketelitian terbatas oleh skala gambar manual (kecuali memakai CAD).</p>
  <h4>Keterkaitan</h4><p>Teknik grafis standar. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Salah menentukan urutan tanda panah sehingga gaya reaksi terbalik 180 derajat.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan Gaya Statik dan Gaya Inersia lewat Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan analisis dinamik semudah statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlakukan setiap gaya inersia D'Alembert sebagai beban eksternal tambahan dalam superposisi.</p>
  <h4>Poin bahasan</h4><p>Satu sub-kasus untuk beban luar kerja, sub-kasus terpisah untuk inersia tiap batang.</p>
  <h4>Definisi &amp; notasi</h4><p>F_pin,din = F_pin,stat + F_pin,inersia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selesaikan beban luar tanpa inersia. Langkah 2: nolkan beban luar, selesaikan inersia tiap batang. Langkah 3: jumlahkan seluruh hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin press cepat, sub-kasus inersia membantu insinyur melihat porsi beban bantalan yang berasal dari kecepatan saja. Latihan: apakah superposisi ini sah untuk kecepatan konstan maupun berubah (kunci: ya, selama posisi mekanisme tetap sama).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual menuju Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjembatani statika ke dinamika. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai percepatan dari sudut engkol yang berbeda saat menjumlahkan sub-kasus.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kelebihan dan Batas Superposisi Grafis</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan superposisi grafis masih berguna di era komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kejelasan intuisi fisis grafis vs. kecepatan hitung matriks analitik.</p>
  <h4>Poin bahasan</h4><p>Cepat untuk 1 posisi cek cepat; lambat untuk 360 posisi siklus penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru; evaluasi metode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gunakan grafis/CAD untuk memvalidasi satu posisi kunci. Langkah 2: gunakan matriks Python/spreadsheet untuk siklus penuh 0-360 deg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengecekan satu posisi grafis di atas kertas sering langsung mengungkap salah tanda minus di kode Python. Latihan: sebutkan satu keunggulan utama metode superposisi grafis (kunci: memberi intuisi visual arah garis kerja gaya tiap sendi).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 2.</p>
  <h4>Keterkaitan</h4><p>Transisi ke metode kerja virtual dan matriks. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gambar grafis berulang kali untuk 360 sudut sehingga memicu akumulasi galat skala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Metode Kerja Virtual untuk Torsi Input Cepat</h2></summary>
<p><strong>Catatan:</strong> Menghitung torsi penggerak atau keuntungan mekanis tanpa mencari gaya reaksi pin dalam.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Virtual dan Daya Virtual</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa reaksi pin ideal tidak melakukan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan daya input sama dengan jumlah daya beban luar pada mekanisme ideal.</p>
  <h4>Poin bahasan</h4><p>Vektor gaya F dan kecepatan v; produk titik F . v dan T * omega.</p>
  <h4>Definisi &amp; notasi</h4><p>T_in * omega_in + sum(F_ext . v) + sum(T_ext * omega) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selesaikan analisis kecepatan dari kinematika. Langkah 2: hitung daya tiap beban luar (F . v atau T omega). Langkah 3: bagi total negatifnya dengan omega_in untuk memperoleh T_in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat batang dengan omega_2 = 10 rad/s, omega_4 = 4 rad/s, dan torsi beban T_4 = -25 N.m memerlukan torsi input T_2 = 10,0 N.m. Latihan: mengapa reaksi pin F_12 dan F_23 tidak muncul dalam persamaan daya (kunci: karena pasangan aksi-reaksi pada titik kecepatan sama saling menghapus kerja).</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi torsi input/output; tidak memberi gaya pin bantalan.</p>
  <h4>Keterkaitan</h4><p>Alat cek cepat hasil analisis gaya Bab 5. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gaya reaksi pin diam atau dalam ke dalam persamaan daya virtual.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Keuntungan Mekanis (Mechanical Advantage)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan rasio gaya keluaran terhadap masukan dengan rasio kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keuntungan mekanis sesaat MA dari rasio kecepatan sudut atau linear.</p>
  <h4>Poin bahasan</h4><p>MA = F_out / F_in = v_in / v_out (efisiensi 100%).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika v_out mendekati nol (posisi toggle), MA melonjak sangat tinggi secara teoretis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung v_in dan v_out sesaat. Langkah 2: ambil rasio v_in / v_out. Langkah 3: kalikan dengan efisiensi mekanis bila ada gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mekanisme penjepit (toggle clamp), v_out = 0,02 m/s saat v_in = 0,40 m/s sehingga MA = 20 kali lipat. Latihan: apa kelemahan mekanis posisi toggle yang terlalu dekat singularitas (kunci: gaya pin membengkak sangat besar dan rentan selip/kunci).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan elastisitas rangka.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung kerja virtual. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan keuntungan mekanis konstan sepanjang langkah gerak mekanisme.</p>
  </details>
  <details>
  <summary><h3>C. Tanda Positif dan Negatif dalam Produk Titik Daya</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah tanda pada torsi penggerak (motor vs rem).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah gaya luar menambah energi ke sistem atau menyerap energi.</p>
  <h4>Poin bahasan</h4><p>Searah kecepatan = daya positif (penggerak); berlawanan = daya negatif (beban).</p>
  <h4>Definisi &amp; notasi</h4><p>F . v = |F| |v| cos(alpha).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa sudut antara vektor F dan v. Langkah 2: bila lancip (< 90 deg) tandai positif; bila tumpul (> 90 deg) tandai negatif. Langkah 3: jumlahkan aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya beban 400 N melawan arah gerak torak v = 1,5 m/s (sudut 180 deg) memberi daya -600 W sehingga motor wajib menyuplai +600 W. Latihan: berapa daya bila gaya 400 N tegak lurus kecepatan (kunci: 0 W).</p>
  <h4>Batas Cakupan</h4><p>Fokus konsistensi tanda.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah arah torsi T_12. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai magnitudo F*v tanpa memeriksa apakah gaya searah atau melawan kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Menyertakan Daya Inersia dalam Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Memperluas cek daya ke kasus dinamik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan suku -m a_G . v_G dan -I_G alpha * omega ke persamaan daya virtual.</p>
  <h4>Poin bahasan</h4><p>Daya total input + beban luar + daya inersia = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>T_12 omega_2 + sum(F_ext . v - m a_G . v_G) + sum(T_ext omega - I_G alpha omega) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung percepatan pusat massa dan percepatan sudut tiap batang. Langkah 2: hitung suku inersia dan produk titiknya dengan kecepatan. Langkah 3: selesaikan T_12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu beban luar F_ext = 200 N melawan v = 0,5 m/s (-100 W), inersia m a_G . v_G = +40 W, dan I_G alpha omega = +10 W pada omega_2 = 10 rad/s, maka T_12 = (100 + 40 + 10)/10 = 15,0 N.m. Latihan: apakah tanda suku -m a_G . v_G selalu negatif bila benda sedang dipercepat (kunci: ya, karena energi kinetik sedang bertambah).</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan gaya bantalan.</p>
  <h4>Keterkaitan</h4><p>Alat validasi wajib kode Python dinamik. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan suku rotasi -I_G alpha omega ketika memeriksa torsi input batang berat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peran Kerja Virtual sebagai Validator</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan metode kerja virtual sebagai pengecek silang cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan menggunakan kerja virtual vs. FBD lengkap.</p>
  <h4>Poin bahasan</h4><p>Kerja virtual = cari T_in cepat & verifikasi hasil FBD; FBD/matriks = cari semua beban bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selesaikan matriks FBD untuk seluruh gaya sendi dan T_12. Langkah 2: hitung ulang T_12 dengan kerja virtual. Langkah 3: pastikan kedua angka cocok persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih T_12 matriks dan kerja virtual kurang dari 0,01% memastikan tidak ada salah tanda dalam 9 persamaan. Latihan: sebutkan besaran apa yang tidak bisa diperoleh dari kerja virtual sederhana (kunci: gaya reaksi pin bantalan).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metode energi ke dinamika. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan metode kerja virtual ketika perancang justru membutuhkan nilai beban radial pin bantalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Prinsip D'Alembert dan Gaya Inersia</h2></summary>
<p><strong>Catatan:</strong> Mengubah masalah dinamika Newton-Euler menjadi masalah kesetimbangan statik semu.</p>
  <details>
  <summary><h3>A. Gaya Inersia dan Kopel Inersia (Kinetostatika)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gaya efektif terbalik -m a_G dan kopel terbalik -I_G alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis persamaan kesetimbangan dinamik dalam bentuk D'Alembert.</p>
  <h4>Poin bahasan</h4><p>F_i = -m a_G; T_i = -I_G alpha; kesetimbangan semu sum(F + F_i) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>sum F_ext + (-m a_G) = 0; sum M_G,ext + (-I_G alpha) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan vektor percepatan pusat massa a_G dan percepatan sudut alpha. Langkah 2: gambar vektor F_i berlawanan arah a_G. Langkah 3: gambar kopel T_i berlawanan arah alpha.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang m = 2,0 kg, r_G = 0,15 m, omega = 20 rad/s, alpha = 50 rad/s^2 memiliki a_Gn = 60,0 m/s^2 dan a_Gt = 7,5 m/s^2 sehingga F_in = 120 N dan F_it = 15 N ke arah berlawanan. Latihan: berapakah kopel inersia bila I_G = 0,0150 kg.m^2 (kunci: 0,75 N.m berlawanan alpha).</p>
  <h4>Batas Cakupan</h4><p>Wajib menggunakan momen inersia terhadap pusat massa I_G (bukan pin sembarang) pada persamaan momen di G.</p>
  <h4>Keterkaitan</h4><p>Inti konseptual seluruh analisis dinamik Buku 56. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menggambar arah gaya inersia searah percepatan a_G padahal D'Alembert wajib berlawanan arah.</p>
  </details>
  <details>
  <summary><h3>B. Garis Aksi Offset Gaya Inersia (h = I_G alpha / F_i)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan gaya F_i dan kopel T_i menjadi satu vektor tunggal yang digeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak geser tegak lurus h agar metode grafis tiga gaya tetap dapat dipakai.</p>
  <h4>Poin bahasan</h4><p>Pergeseran garis aksi sejajar sehingga menciptakan momen yang sama dengan T_i.</p>
  <h4>Definisi &amp; notasi</h4><p>h = |T_i| / |F_i| = (I_G |alpha|) / (m |a_G|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung magnitudo F_i dan T_i. Langkah 2: hitung h = |T_i| / |F_i|. Langkah 3: geser F_i sejajar menjauhi G sejauh h ke sisi yang menghasilkan momen searah T_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Subbab 4.A, |F_i| = 120,9 N dan |T_i| = 0,75 N.m, memberi jarak offset h = 6,2 mm dari G. Latihan: apa yang terjadi pada h jika alpha = 0 (kecepatan sudut konstan) (kunci: h = 0, garis aksi melewati tepat di G).</p>
  <h4>Batas Cakupan</h4><p>Digunakan khusus pada metode grafis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan D'Alembert ke grafis tiga gaya. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menggeser garis aksi F_i ke sisi yang salah sehingga menghasilkan momen searah alpha alih-alih melawannya.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Satu Batang Berputar Murni pada Sumbu Tetap</h3></summary>
  <p><strong>Catatan:</strong> Kasus paling sederhana kinetostatika sebelum masuk mekanisme majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi poros T_12 dan gaya bantalan F_12 pada satu lengan berputar.</p>
  <h4>Poin bahasan</h4><p>Teorema sumbu sejajar I_O = I_G + m r_G^2; gaya bantalan normal dan tangensial.</p>
  <h4>Definisi &amp; notasi</h4><p>T_12 = I_O alpha (bila tanpa beban luar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung a_Gn = r_G omega^2 dan a_Gt = r_G alpha. Langkah 2: hitung reaksi F_12 = m a_G. Langkah 3: hitung T_12 = I_O alpha (atau dari momen di O).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang ramping L = 0,30 m, m = 2,0 kg diputar di ujung O dengan alpha = 50 rad/s^2 memiliki I_O = 0,060 kg.m^2 sehingga butuh T_12 = 3,00 N.m. Latihan: hitung gaya sentrifugal bantalan O pada omega = 20 rad/s (kunci: 120 N).</p>
  <h4>Batas Cakupan</h4><p>Abaikan berat statik untuk contoh ini; tambahkan F_y = +mg bila vertikal.</p>
  <h4>Keterkaitan</h4><p>Langkah awal kinetostatika. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai I_G di rumus T_12 = I alpha terhadap poros O tanpa menerapkan teorema sumbu sejajar.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Pusat Massa dan Momen Inersia Batang</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan parameter fisik batang sebelum menghitung gaya inersia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung I_G untuk batang segmen majemuk memakai teorema sumbu sejajar.</p>
  <h4>Poin bahasan</h4><p>I_total = sum(I_Gi + m_i d_i^2); satuan wajib kg.m^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Batang seragam ramping: I_G = m L^2 / 12; cakram silinder: I_G = m R^2 / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pecah batang rumit menjadi bentuk geometri sederhana (persegi, silinder). Langkah 2: cari pusat massa gabungan G. Langkah 3: terapkan teorema sumbu sejajar ke G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk batang baja 2 kg, L = 0,30 m, I_G = 2 * 0,09 / 12 = 0,015 kg.m^2. Latihan: hitung I_O terhadap salah satu ujungnya (kunci: 0,015 + 2 * 0,15^2 = 0,060 kg.m^2).</p>
  <h4>Batas Cakupan</h4><p>Pada praktiknya nilai ini sering diambil langsung dari perangkat lunak CAD.</p>
  <h4>Keterkaitan</h4><p>Data masukan wajib analisis dinamik. Sumber: Beer, Johnston, Cornwell, Self, & Sanghi (2020), Vector Mechanics for Engineers: Dynamics, ed. ke-12, Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan g.mm^2 tanpa mengonversi ke kg.m^2 (faktor 10^-9!).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Langkah Transformasi ke Kinetostatika</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan aturan tanda sebelum membangun sistem persamaan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap batang bergerak memiliki tiga besaran: a_Gx, a_Gy, dan alpha.</p>
  <h4>Poin bahasan</h4><p>Notasi konsisten: F_i = (-m a_Gx, -m a_Gy), T_i = -I_G alpha.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem siap dipecahkan baik dengan metode grafis (Bab 2) maupun matriks (Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selesaikan kinematika untuk seluruh posisi theta. Langkah 2: hitung F_i dan T_i tiap batang. Langkah 3: jalankan penyelesaian gaya sendi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan 3 batang bergerak pada empat batang, tersedia 9 input kinetik (a_Gx, a_Gy, alpha untuk batang 2, 3, 4). Latihan: kapan gaya inersia nol meski kecepatan besar (kunci: pada pusat massa yang percepatan totalnya nol).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 4.</p>
  <h4>Keterkaitan</h4><p>Transisi ke metode analitik matriks. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah kinematika percepatan pusat massa sebelum membangun vektor ruas kanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode Matriks Analitik untuk Mekanisme Empat Batang</h2></summary>
<p><strong>Catatan:</strong> Menyusun sembilan persamaan linear Newton-Euler dalam bentuk matriks A x = b siap komputer.</p>
  <details>
  <summary><h3>A. Penulisan Tiga Persamaan Newton-Euler per Batang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan komponen x, y, dan momen terhadap pusat massa G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan kesetimbangan dinamik untuk batang 2, 3, dan 4 dengan notasi vektor posisi R.</p>
  <h4>Poin bahasan</h4><p>R_ij adalah vektor dari pusat massa G_i menuju pin j; perkalian silang 2D: R_x F_y - R_y F_x.</p>
  <h4>Definisi &amp; notasi</h4><p>sum F_x = m a_Gx; sum F_y = m a_Gy; sum (R_x F_y - R_y F_x) + T = I_G alpha.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: definisikan vektor posisi R dari G ke tiap pin di koordinat global. Langkah 2: tulis jumlah gaya x dan y. Langkah 3: tulis jumlah momen terhadap G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila R_12 = (-0,05, 0) m, R_32 = (0,05, 0) m, F_12y = -100 N, F_32y = +100 N, dan I_2 alpha_2 = 2,0 N.m, maka momen (-0,05)(-100) + (0,05)(100) + T_12 = 2,0 -> T_12 = -8,0 N.m. Latihan: mengapa memakai pusat massa G lebih rapi daripada pin acak (kunci: mencegah suku silang m a_G x R muncul di persamaan momen).</p>
  <h4>Batas Cakupan</h4><p>Fokus mekanisme planar 2D.</p>
  <h4>Keterkaitan</h4><p>Standar industri analisis gaya modern (Norton). Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Salah mengurangkan arah vektor posisi R (dari pin ke G bukan dari G ke pin) sehingga tanda momen terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Vektor Variabel Tak Diketahui {x}</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan sembilan variabel skalar agar matriks koefisien terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan vektor {x} = [F_12x, F_12y, F_32x, F_32y, F_43x, F_43y, F_14x, F_14y, T_12]^T.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan hukum ketiga Newton (F_23 = -F_32 dan F_34 = -F_43) untuk memangkas variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tepat 9 persamaan dan 9 variabel untuk satu mekanisme empat batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pilih satu arah baku untuk tiap pasangan pin internal (mis. F_32 dan F_43). Langkah 2: gunakan tanda minus di FBD batang pasangan. Langkah 3: susun kolom ke-9 untuk T_12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F_23x pada batang 3 langsung diganti -F_32x sehingga tidak butuh variabel baru. Latihan: mengapa T_12 hanya muncul pada persamaan momen batang 2 (kunci: karena torsi motor penggerak bekerja langsung pada batang input 2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada empat batang 1-DOF dengan torsi input di batang 2.</p>
  <h4>Keterkaitan</h4><p>Langkah kunci penyusunan kode. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis F_23 dan F_32 sebagai dua variabel bebas terpisah tanpa memasukkan hubungan negatifnya.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Matriks Koefisien [A] 9x9 dan Vektor Ruas Kanan {b}</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi koefisien 1, -1, dan lengan R ke matriks blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks [A] dan memindahkan seluruh suku diketahui (m a_G, I_G alpha, beban luar) ke vektor {b}.</p>
  <h4>Poin bahasan</h4><p>Tiga baris teratas untuk batang 2, tiga baris tengah untuk batang 3, tiga baris bawah untuk batang 4.</p>
  <h4>Definisi &amp; notasi</h4><p>[A]{x} = {b} -> {x} = [A]^-1 {b}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: isi baris gaya dengan koefisien +1 atau -1. Langkah 2: isi baris momen dengan komponen -R_y dan +R_x. Langkah 3: kumpulkan semua suku inersia dan beban luar di {b}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baris 1 (sum F_x batang 2), koefisiennya [1, 0, 1, 0, 0, 0, 0, 0, 0]; bila m_2 = 1,2 kg, a_G2x = -20 m/s^2, dan F_ext2x = 10 N, maka b_1 = (1,2)(-20) - 10 = -34,0 N. Latihan: apakah determinan [A] bergantung pada posisi sudut engkol theta_2 (kunci: ya, karena vektor lengan R berubah di setiap sudut).</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan penurunan manual inversi 9x9; selesaikan dengan numpy.linalg.solve atau spreadsheet.</p>
  <h4>Keterkaitan</h4><p>Metode baku buku teks Norton Bab 11. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan gaya eksternal ke ruas kanan {b} tanpa membalik tandanya.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Numerik Solusi Matriks dengan Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada bug indeks pada matriks 9x9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil T_12 dari {x} terhadap rumus daya virtual Subbab 3.D.</p>
  <h4>Poin bahasan</h4><p>Selisih mutlak |T_12,matriks - T_12,daya| harus mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi balik [A]{x} - {b} = {0} wajib diperiksa pula.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan solver linear. Langkah 2: hitung residu vektor [A]{x} - {b}. Langkah 3: cek ulang T_12 memakai persamaan daya virtual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika residu < 10^-10 dan T_12 cocok sampai 4 angka desimal, solusi sah secara numerik. Latihan: apa yang terjadi jika determinan [A] nol di suatu sudut (kunci: mekanisme berada di posisi toggle/singular).</p>
  <h4>Batas Cakupan</h4><p>Praktik baik komputasi rekayasa.</p>
  <h4>Keterkaitan</h4><p>Penjamin mutu simulasi numerik. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai output angka solver tanpa memeriksa residu atau cek daya.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Magnitudo, Sudut, dan Beban Puncak Sepanjang Siklus</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keluaran 360 posisi menjadi grafik desain siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F_ij = hypot(F_ijx, F_ijy) dan mencari nilai maksimum absolut untuk pemilihan bantalan.</p>
  <h4>Poin bahasan</h4><p>Pola loop 0-360 deg tiap 1 atau 5 derajat; identifikasi sudut beban puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>F_maks = max(F_ij(theta_2)) untuk theta_2 dalam [0, 360 deg].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ulangi penyelesaian [A]{x} = {b} untuk satu putaran penuh. Langkah 2: hitung magnitudo tiap pin. Langkah 3: catat F_maks, F_rata-rata, dan T_maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sering kali gaya puncak pin terjadi bukan saat beban kerja maksimum, melainkan saat percepatan puncak engkol. Latihan: mengapa memilih bantalan hanya dari posisi theta_2 = 0 deg berbahaya (kunci: beban puncak bisa 3 kali lebih besar di sudut lain).</p>
  <h4>Batas Cakupan</h4><p>Input langsung ke Buku 02 (bantalan) dan Buku 07 (sambungan pin).</p>
  <h4>Keterkaitan</h4><p>Jembatan ke perancangan elemen mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sudut posisi beban puncak sehingga salah memprediksi umur bantalan gelinding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Analisis Gaya Mekanisme Slider-Crank Dinamik</h2></summary>
<p><strong>Catatan:</strong> Memadukan gaya tekanan gas dan gaya inersia torak menjadi gaya batang hubung, dinding silinder, dan torsi engkol.</p>
  <details>
  <summary><h3>A. Gaya Bersih Torak: Gabungan Gaya Gas dan Inersia</h3></summary>
  <p><strong>Catatan:</strong> Menentukan gaya aksial bersih yang bekerja pada pena torak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F_net = F_gas - F_in sepanjang langkah kerja.</p>
  <h4>Poin bahasan</h4><p>Arah positif menuju sumbu engkol; tekanan gas selalu mendorong torak ke bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>F_in = m_rec r omega^2 [cos theta + cos(2 theta)/lambda]; F_net = F_gas - F_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_gas = p_gas * A_piston. Langkah 2: hitung gaya inersia bolak-balik F_in. Langkah 3: kurangkan F_in dari F_gas sesuai arah positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di TMA (theta = 0 deg) dengan r = 0,05 m, l = 0,20 m, m_rec = 0,60 kg, n = 1.800 rpm, percepatan puncak adalah 2.221 m/s^2 sehingga F_in = 1.332 N. Latihan: pada langkah isap/buang saat F_gas kecil, apa yang mendominasi F_net di putaran tinggi (kunci: gaya inersia F_in).</p>
  <h4>Batas Cakupan</h4><p>Fokus satu silinder segaris (inline slider-crank).</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik mesin torak dan kompresor. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan gaya gas dan gaya inersia di TMA saat langkah ekspansi padahal gaya inersia menarik torak ke atas (mengurangi gaya bersih ke engkol).</p>
  </details>
  <details>
  <summary><h3>B. Gaya Tekan Dinding Silinder (Normal) dan Gaya Batang Hubung</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan F_net berdasarkan sudut kemiringan batang hubung phi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F_rod sepanjang sumbu batang dan gaya samping F_wall pada dinding silinder.</p>
  <h4>Poin bahasan</h4><p>sin(phi) = (r/l) sin(theta); F_rod = F_net / cos(phi); F_wall = F_net tan(phi).</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin pendek batang hubung (lambda kecil), semakin besar sudut phi dan gaya gesek samping F_wall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung sudut phi dari sudut engkol theta. Langkah 2: bagi F_net dengan cos(phi) untuk gaya batang. Langkah 3: kalikan dengan tan(phi) untuk gaya samping dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di theta = 30 deg dengan F_gas = 5.000 N dan data Subbab 6.A, F_in = 1.056 N, F_net = 3.944 N, sudut phi = 7,18 deg, memberi F_rod = 3.975 N dan F_wall = 497 N. Latihan: berapa F_wall tepat di TMA (0 deg) (kunci: 0 N karena sin(0) = 0).</p>
  <h4>Batas Cakupan</h4><p>Abaikan gesekan cincin torak terhadap dinding.</p>
  <h4>Keterkaitan</h4><p>Beban dasar analisis keausan liner dan tekuk batang. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan F_net dengan cos(phi) alih-alih membaginya sehingga gaya batang terhitung lebih kecil dari F_net.</p>
  </details>
  <details>
  <summary><h3>C. Torsi Keluaran pada Poros Engkol (T_crank)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi sesaat dari gaya batang hubung dan lengan efektif engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung T_crank = F_rod * r * sin(theta + phi).</p>
  <h4>Poin bahasan</h4><p>Bentuk ekuivalen: T_crank = F_net * r * [sin theta + sin(2 theta)/(2 sqrt(lambda^2 - sin^2 theta))].</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi bernilai nol tepat di TMA (0 deg) dan TMB (180 deg) berapa pun besar tekanan gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung sudut (theta + phi). Langkah 2: kalikan F_rod dengan jari-jari r dan sin(theta + phi). Langkah 3: periksa tanda apakah searah putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data Subbab 6.B, T_crank = 3.975 * 0,05 * sin(37,18 deg) = 120,1 N.m. Latihan: kapan torsi keluaran mencapai puncak mendekati sekitar 70-80 deg setelah TMA untuk gas konstan (kunci: saat lengan efektif r sin(theta+phi) mendekati maksimum).</p>
  <h4>Batas Cakupan</h4><p>Torsi keluaran sesaat; perataan torsi memakai roda gila di Buku 57.</p>
  <h4>Keterkaitan</h4><p>Inti desain poros engkol dan roda gila. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan r sin(theta) biasa tanpa menambahkan sudut batang hubung phi.</p>
  </details>
  <details>
  <summary><h3>D. Menyertakan Gaya dan Kopel Inersia Batang Penghubung</h3></summary>
  <p><strong>Catatan:</strong> Beralih dari model torak saja ke model lengkap Newton-Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan m_rod a_G3 dan I_G3 alpha_3 ke sistem matriks 8x8/9x9 slider-crank.</p>
  <h4>Poin bahasan</h4><p>Model dua massa ekuivalen (m_A, m_B) seperti Buku 55 vs matriks penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban pena engkol merupakan jumlah vektor bagian gas, inersia torak, dan bagian rotasi batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan percepatan pusat massa G_3 dan alpha_3. Langkah 2: susun tiga persamaan Newton-Euler untuk torak, batang hubung, dan engkol. Langkah 3: selesaikan beban pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model dua massa memberi aproksimasi cepat 95%+ akurat untuk beban pena engkol; matriks penuh diperlukan untuk tegangan lentur batang hubung. Latihan: bagian mana yang paling terpengaruh oleh inersia lateral batang hubung (kunci: momen lentur di tengah batang hubung).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis FEA tekuk batang (milik CAD/Simulasi).</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh dengan Buku 55. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beban bantalan pena engkol hanya dari tekanan gas tanpa komponen gaya sentrifugal ujung besar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Gaya Bantalan Utama dan Pena Engkol</h3></summary>
  <p><strong>Catatan:</strong> Memetakan gaya maksimum untuk pemilihan dimensi bantalan jurnal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi posisi puncak gaya tekan (gas) vs gaya tarik (inersia TMA langkah isap).</p>
  <h4>Poin bahasan</h4><p>Beban puncak tarik pada langkah isap di RPM tinggi; beban puncak tekan di pembakaran RPM rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa kedua ekstrem siklus (torsi puncak RPM rendah dan daya puncak RPM tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan simulasi pada kondisi torsi puncak dan RPM merah (redline). Langkah 2: ambil amplop beban maksimum tiap bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak kegagalan baut batang hubung terjadi pada langkah isap di RPM puncak ketika F_in menarik pena tanpa ditahan tekanan gas! Latihan: kondisi mana yang paling berbahaya bagi baut big-end (kunci: RPM maksimum tanpa beban gas).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Penghubung ke Buku 02 dan Buku 06. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji beban pada kondisi pembakaran puncak sambil melewatkan tarik inersia pada langkah isap RPM maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perbandingan Metode Grafis vs. Analitik Matriks</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi keunggulan, akurasi, dan skenario pemakaian kedua metode utama Buku 56.</p>
  <details>
  <summary><h3>A. Tabel Perbandingan Aspek Akurasi, Kecepatan, dan Intuisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keduanya pada lima kriteria rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode yang paling efisien sesuai fase perancangan.</p>
  <h4>Poin bahasan</h4><p>Akurasi, waktu siklus penuh 360 deg, visibilitas vektor, kemudahan otomatisasi, risiko galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafis: intuisi tinggi, akurasi ~1-2% (kertas), lambat untuk banyak posisi. Analitik: akurasi mesin, cepat untuk 360 posisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gunakan grafis/CAD pada konsep awal untuk memahami arah gaya. Langkah 2: beralih ke matriks Python/MATLAB untuk desain akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memutar mekanisme di Python 360 langkah hanya butuh < 0,05 detik dibanding berjam-jam menggambar manual. Latihan: mengapa pendidikan teknik tetap mengajarkan grafis (kunci: membangun intuisi garis kerja dan pengecekan silang visual).</p>
  <h4>Batas Cakupan</h4><p>Tidak memihak satu perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 2 dan Bab 5. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gambar tangan beresolusi rendah untuk menentukan faktor keamanan desain akhir yang ketat.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Kesalahan Tanda dalam Perbandingan Hasil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa nilai F_32 grafis dan F_23 analitik berbeda 180 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyamakan konvensi subskrip 'oleh pada' saat mencocokkan dua metode.</p>
  <h4>Poin bahasan</h4><p>F_32 = -F_23 selalu bernilai sama magnitudo tetapi berlawanan arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan baku: F_ij selalu berarti gaya oleh batang i pada batang j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan magnitudo kedua metode sama. Langkah 2: jika sudut berbeda tepat 180 deg, periksa urutan indeks subskrip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya 450 N @ 30 deg oleh batang 3 pada 2 tepat sama dengan 450 N @ 210 deg oleh batang 2 pada 3. Latihan: bagaimana cara menulis gaya dari rangka 1 ke engkol 2 (kunci: F_12).</p>
  <h4>Batas Cakupan</h4><p>Mencakup seluruh sistem mekanisme planar.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kebingungan lintas metode. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka perhitungan salah padahal hanya terbalik menulis indeks aksi-reaksi.</p>
  </details>
  <details>
  <summary><h3>C. Kesesuaian dengan Verifikasi Energi (Kerja Virtual)</h3></summary>
  <p><strong>Catatan:</strong> Memadukan ketiga metode dalam segitiga verifikasi rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur verifikasi: Matriks -> Cek Kerja Virtual -> Cek 1 Posisi Grafis.</p>
  <h4>Poin bahasan</h4><p>Memangkas hampir seluruh risiko galat analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga cek independen memberi keyakinan desain tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan matriks untuk seluruh siklus. Langkah 2: validasi T_12 dengan kerja virtual. Langkah 3: cek arah panah 1 posisi ekstrem secara grafis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan tanda satu elemen lengan R biasanya terdeteksi seketika oleh perbedaan T_12 kerja virtual. Latihan: apakah kerja virtual dapat menggantikan pengecekan beban bantalan (kunci: tidak).</p>
  <h4>Batas Cakupan</h4><p>Standar kendali mutu perhitungan teknik.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan data beban bantalan. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah validasi independen sebelum menyerahkan data beban ke tim manufaktur.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Gesekan Kering pada Perbandingan Metode</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat bagaimana gesekan sendi mengubah kedua pendekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep lingkaran gesek (friction circle) pada pin.</p>
  <h4>Poin bahasan</h4><p>Jari-jari lingkaran gesek r_f = mu * r_pin; gaya geser menggeser garis kerja menyinggung lingkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pin berjari-jari r_pin dengan koefisien gesek mu, r_f = mu * r_pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung r_f = mu * r_pin. Langkah 2: gambar lingkaran gesek di pusat pin. Langkah 3: geser garis gaya menyinggung lingkaran sesuai arah gerak relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin berdiameter 40 mm (r_pin = 20 mm) dengan mu = 0,10 memiliki lingkaran gesek r_f = 2 mm; jika lengan batang 200 mm, rugi efisiensi sekitar 1%. Latihan: ke sisi mana gaya pin bergeser (kunci: selalu melawan arah putar relatif pin).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dasar non-iteratif; analisis gesekan lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ideal ke kondisi nyata. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gesekan pin pada mekanisme bertekanan sangat tinggi dengan pelumasan terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Metode di Dunia Industri</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan praktis berbasis skala proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metode tercepat untuk cek lapangan vs. perancangan produk baru.</p>
  <h4>Poin bahasan</h4><p>Lapangan: rumus tertutup slider-crank/virtual work. Produk baru: matriks Python/CAD motion.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan tingkat akurasi yang diperlukan. Langkah 2: pilih alat sesuai kompleksitas mekanisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cek cepat torsi penggerak konveyor di lantai pabrik cukup memakai kerja virtual. Latihan: sebutkan dua keuntungan memakai skrip matriks Python dibanding manual (kunci: bebas galat aritmetika berulang dan mudah diuji untuk perubahan panjang batang).</p>
  <h4>Batas Cakupan</h4><p>Penutup perbandingan metode.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke aplikasi beban bantalan Bab 8. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perhitungan tangan panjang untuk optimasi desain berulang padahal skrip matriks jauh lebih akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ekstraksi Beban Bantalan dan Sambungan Pin</h2></summary>
<p><strong>Catatan:</strong> Mengubah vektor gaya sendi menjadi data masukan terstruktur bagi perancangan elemen mesin.</p>
  <details>
  <summary><h3>A. Vektor Gaya Radial dan Sudut Beban pada Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak komponen F_x dan F_y bantalan sepanjang satu siklus putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan beban radial puncak F_r,maks, minimum, dan gaya rata-rata RMS.</p>
  <h4>Poin bahasan</h4><p>F_r = hypot(F_x, F_y); kurva polar beban bantalan (bearing load diagram).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban ekuivalen rata-rata waktu untuk kecepatan tetap: F_avg = [mean(F_r^p)]^(1/p) (p = 3 untuk bantalan bola, 10/3 untuk rol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ekspor F_x(theta) dan F_y(theta) dari simulasi matriks. Langkah 2: hitung F_r(theta). Langkah 3: hitung F_maks dan F_avg kubik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gaya bantalan melonjak ke 2.000 N sesaat namun 90% siklus hanya 400 N, beban kubik jauh lebih rendah dari 2.000 N namun tetap wajib cek beban statik C_0. Latihan: mengapa kedua nilai (F_maks dan F_avg) harus diserahkan ke perancang bantalan (kunci: F_maks untuk cek statik C_0, F_avg untuk umur lelah L_10).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan kode bantalan berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Keluaran utama Buku 56 bagi tim desain elemen. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyerahkan nilai rata-rata aritmetika biasa untuk pemilihan umur bantalan gelinding.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Bantalan Diam vs. Gaya Bantalan Berputar</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bagian cincin dalam atau luar yang mengalami beban lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi beban rotasi vs beban tetap pada bantalan rol/bola.</p>
  <h4>Poin bahasan</h4><p>Tinjauan polar beban relatif terhadap rangka tetap dan relatif terhadap batang berputar.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi koordinat dari global ke lokal batang: putar vektor gaya sebesar -theta_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: plot arah beban dalam koordinat rangka (untuk cincin luar). Langkah 2: putar koordinat ikut batang (untuk cincin dalam). Langkah 3: tandai apakah beban berputar atau diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya tidak seimbang rotor menghasilkan beban berputar relatif terhadap rumah bantalan (cincin luar diam), tetapi beban diam relatif terhadap poros (cincin dalam). Latihan: mengapa arah beban relatif terhadap cincin penting (kunci: menentukan cincin mana yang wajib diberi suaian press-fit).</p>
  <h4>Batas Cakupan</h4><p>Detail suaian bantalan ada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Wawasan penting integrasi kinetika-desain. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan beban diam vs berputar sehingga salah menentukan toleransi rumah bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Geser Pin dan Tekanan Tumpu (Bearing Stress) Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan data gaya untuk pengecekan awal ukuran pin sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban geser tunggal/ganda dari magnitudo F_maks.</p>
  <h4>Poin bahasan</h4><p>Geser tunggal V = F_maks; geser ganda (clevis) V = F_maks / 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Data serah terima: F_maks, jumlah bidang geser, arah siklus (bolak-balik atau satu arah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil F_maks dari siklus 360 deg. Langkah 2: tentukan jenis sambungan (tunggal atau garpu clevis). Langkah 3: teruskan ke Buku 07 untuk perhitungan tegangan pin dan las.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pin coupler berbeban F_maks = 4.000 N dalam garpu ganda hanya mengalami gaya geser 2.000 N per penampang. Latihan: apakah gaya pin mekanisme empat batang umumnya statik atau siklik (kunci: siklik berulang tiap putaran engkol).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan detail berada di Buku 07 dan rumpun Kekuatan Material.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke perancangan sambungan. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sifat bolak-balik (fatik) beban pin saat meneruskan angka ke tim struktur.</p>
  </details>
  <details>
  <summary><h3>D. Gaya Goyang (Shaking Force) ke Fondasi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh gaya reaksi yang masuk ke rangka tetap (ground link 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total F_shaking = -(F_12 + F_14) dan momen goyang terhadap fondasi.</p>
  <h4>Poin bahasan</h4><p>Rangka tetap menanggung jumlah negatif dari seluruh reaksi bantalan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>F_shaking = F_21 + F_41 = -(F_12 + F_14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil F_12 dan F_14 hasil matriks untuk seluruh sudut theta_2. Langkah 2: jumlahkan komponen x dan y dengan tanda negatif. Langkah 3: plot orbit gaya goyang fondasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila F_12 = (300, 400) N dan F_14 = (-100, 200) N, maka gaya goyang ke fondasi adalah (-200, -600) N (magnitudo 632 N). Latihan: mengapa mengetahui F_shaking penting sebelum mengecor baut fondasi (kunci: mencegah getaran dan retak dudukan mesin).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas balancing tautan penuh (pengantar di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Evaluasi beban struktural dudukan mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya reaksi bantalan O_2 dan O_4 selalu saling menghapus di rangka.</p>
  </details>
  <details>
  <summary><h3>E. Format Lembar Serah Terima Beban Desain</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan data beban standar bagi insinyur Buku 02, 06, dan 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tabel beban puncak, rata-rata kubik, rentang sudut, dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Metadata lengkap: RPM kerja, massa batang, geometri, asumsi gesekan, kurva torsi input.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 5 item wajib pada dokumen serah terima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: catat asumsi kecepatan dan beban kerja. Langkah 2: sajikan tabel F_maks, F_min, F_avg tiap sendi. Langkah 3: lampirkan grafik torsi input T_12(theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lembar serah terima rapi mencegah revisi berulang antara tim kinematika dan tim elemen mesin. Latihan: sebutkan dua buku tujuan data gaya Buku 56 (kunci: Buku 02 untuk bantalan dan Buku 07 untuk sambungan).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan Buku 56. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengirim angka gaya puncak mentah ke tim bantalan tanpa menyertakan RPM kerja dan beban rata-rata kubik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Katalog Kesalahan Umum dan Tabel Rumus Inti</h2></summary>
<p><strong>Catatan:</strong> Merangkum rumus utama dan jebakan klasik analisis gaya statik dan dinamik.</p>
  <details>
  <summary><h3>A. Tabel Rumus Inti Buku 56</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua persamaan kunci dalam satu halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengakses rumus D'Alembert, offset garis aksi, kerja virtual, dan slider-crank secara cepat.</p>
  <h4>Poin bahasan</h4><p>Semua rumus memakai satuan SI konsisten (N, m, kg, rad/s).</p>
  <h4>Definisi &amp; notasi</h4><p>F_i = -m a_G; T_i = -I_G alpha; h = |T_i|/|F_i|; T_in w_in + sum(F.v) = 0; F_rod = F_net/cos(phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan satuan konsisten. Langkah 2: pilih rumus sesuai jenis analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cepat periksa offset garis aksi h saat alpha = 0 harus bernilai tepat 0 m. Latihan: sebutkan rumus gaya dinding silinder (kunci: F_wall = F_net tan phi).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan operasional lintas bab.</p>
  <h4>Keterkaitan</h4><p>Acuan cepat ujian dan proyek. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka derajat pada fungsi trigonometri di skrip Python tanpa fungsi radians().</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Klasik: Momen Inersia terhadap Titik yang Salah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemakaian I_G dan I_O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan saat menerapkan persamaan momen Euler.</p>
  <h4>Poin bahasan</h4><p>I_G wajib dipakai bila pusat momen di G; I_O hanya sah bila titik O diam tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>sum M_G = I_G alpha (selalu sah!); sum M_O = I_O alpha (hanya bila O titik tetap atau a_O sejajar r_OG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa apakah titik pusat momen memiliki percepatan nol. Langkah 2: jika tidak, selalu ambil momen di pusat massa G dengan I_G.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada coupler batang 3 yang bergerak umum, titik A bukan titik tetap sehingga sum M_A != I_A alpha! Latihan: titik mana yang selalu aman dipakai pada batang bergerak umum (kunci: pusat massa G).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan galat konseptual paling sering di dinamika.</p>
  <h4>Keterkaitan</h4><p>Koreksi penting mekanika teknik. Sumber: Beer, Johnston, Cornwell, Self, & Sanghi (2020), Vector Mechanics for Engineers: Dynamics, ed. ke-12, Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis sum M_A = I_A alpha pada pin bergerak A tanpa menambahkan suku r_AG x m a_A.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Klasik: Melupakan Arah Negatif Perkalian Silang 2D</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tanda momen R_x F_y - R_y F_x benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi momen berlawanan arah jarum jam bernilai positif.</p>
  <h4>Poin bahasan</h4><p>Aturan tangan kanan sumbu +z keluar kertas.</p>
  <h4>Definisi &amp; notasi</h4><p>M_z = R_x F_y - R_y F_x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa arah vektor R dari titik pusat momen G menuju titik gaya F. Langkah 2: gunakan rumus determinan 2x2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = (0,2, 0) m dan F = (0, 50) N memberi M_z = +10 N.m (CCW positif). Latihan: berapa momen jika R = (0, 0,2) dan F = (50, 0) (kunci: -10 N.m, searah jarum jam).</p>
  <h4>Batas Cakupan</h4><p>Khusus bidang xy standar.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan galat tanda pada matriks Bab 5. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis R_y F_x - R_x F_y sehingga seluruh persamaan momen terbalik tanda.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Klasik: Mengabaikan Berat Sendiri pada Mekanisme Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan berat mg signifikan dibanding gaya inersia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan vektor berat (0, -mg) dengan tepat pada komponen y.</p>
  <h4>Poin bahasan</h4><p>Bila percepatan vertikal < 5g, berat sendiri tetap memberi porsi besar pada beban bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>sum F_y - mg = m a_Gy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa orientasi bidang kerja mekanisme (horizontal atau vertikal). Langkah 2: jika vertikal, selalu masukkan -mg pada vektor ruas kanan {b}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan angkat robot bermassa 10 kg (berat 98,1 N) yang berakselerasi 2 m/s^2 memiliki gaya inersia 20 N (< 21% beratnya). Latihan: kapan berat boleh diabaikan pada mekanisme cepat (kunci: bila bidang kerja horizontal atau a_G >> g).</p>
  <h4>Batas Cakupan</h4><p>Fokus kesetimbangan gaya vertikal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi FBD realistis. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan berat batang pada mekanisme pengangkat berat berkecepatan rendah.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Klasik: Mengira Gaya Inersia Berlawanan dengan Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah kecepatan v dari arah percepatan a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat gaya inersia selalu melawan percepatan, bukan melawan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Saat benda melambat (deselerasi), arah percepatan berlawanan gerak sehingga gaya inersia justru searah gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>F_i = -m a_G (selalu berlawanan a_G!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar dulu vektor percepatan a_G (normal menuju pusat putar + tangensial). Langkah 2: balik 180 deg untuk mendapat F_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: torak mendekati TMA masih bergerak ke atas (v > 0), tetapi sedang diperlambat (a < 0) sehingga gaya inersia menarik ke atas (searah v!). Latihan: ke mana arah gaya sentrifugal F_in terhadap sumbu putar (kunci: selalu menjauhi pusat putar).</p>
  <h4>Batas Cakupan</h4><p>Penutup katalog kesalahan umum.</p>
  <h4>Keterkaitan</h4><p>Pencegahan miskonsepsi dasar. Sumber: Beer, Johnston, Cornwell, Self, & Sanghi (2020), Vector Mechanics for Engineers: Dynamics, ed. ke-12, Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggambar gaya inersia berlawanan arah gerak saat benda melambat padahal seharusnya berlawanan percepatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Analisis Gaya pada Mekanisme Pengunci dan Toggle</h2></summary>
<p><strong>Catatan:</strong> Menerapkan analisis statik pada mekanisme berkeuntungan mekanis sangat tinggi.</p>
  <details>
  <summary><h3>A. Geometri Mekanisme Toggle dan Sudut Mendekati 180 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan gaya batang ketika dua lengan hampir lurus segaris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya tekan pada kedua taut saat sudut deviasi alpha sangat kecil.</p>
  <h4>Poin bahasan</h4><p>F_taut = F_in / (2 sin alpha); lonjakan tajam saat alpha < 5 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk toggle simetris dengan gaya dorong F_in tegak lurus garis lurus: F_taut = F_in / (2 sin alpha).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan sudut kecil alpha dari garis lurus. Langkah 2: evaluasi sin(alpha). Langkah 3: bagi gaya dorong dengan 2 sin(alpha).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada F_in = 100 N dan alpha = 5 deg, gaya tekan tiap taut mencapai 573,7 N (MA = 5,74 kali). Latihan: berapa gaya taut jika alpha turun menjadi 2 deg (kunci: 1.432 N).</p>
  <h4>Batas Cakupan</h4><p>Di bawah 1 deg, elastisitas pin dan rangka mulai membatasi gaya aktual.</p>
  <h4>Keterkaitan</h4><p>Aplikasi industri mesin pres dan klem. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan gaya pin tetap aman tanpa mengecek lonjakan saat sudut mendekati nol.</p>
  </details>
  <details>
  <summary><h3>B. Efek Self-Locking Over-Center pada Klem Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa klem toggle tetap mengunci walau gaya tangan dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan posisi pusat mati (over-center) menahan beban balik secara geometris.</p>
  <h4>Poin bahasan</h4><p>Penyetopan fisik (mechanical stop) sedikit melewati garis lurus 180 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila alpha < 0 (lewat garis lurus), beban kerja justru menekan lengan makin rapat ke stop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi arah beban kerja balik. Langkah 2: pastikan titik pin melewati garis lurus sejauh 1-3 deg. Langkah 3: beri bantalan stop kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tang jepit (vise-grip) dan roda pendaratan pesawat memakai prinsip over-center ini agar tetap terkunci saat daya hilang. Latihan: mengapa celah longgar pin mengurangi keandalan penguncian (kunci: memungkinkan pin bergeser kembali melewati garis lurus).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan geometris statik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik desain mekanisme. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Merancang toggle tepat di 180 deg tanpa margin over-center dan stop fisik.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Pin pada Mekanisme Pengangkat Gunting (Scissor Lift)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis lonjakan gaya saat platform berada di posisi terendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya dorong silinder hidraulik minimum di sudut kemiringan kecil.</p>
  <h4>Poin bahasan</h4><p>Titik terberat selalu saat scissor lift mulai terangkat dari posisi paling datar.</p>
  <h4>Definisi &amp; notasi</h4><p>F_silinder bergantung kuat pada 1/tan(theta) untuk susunan silinder horizontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan sudut minimum theta_min di posisi terbawah. Langkah 2: hitung gaya angkat memakai kerja virtual atau FBD. Langkah 3: cek beban geser pin tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengangkat beban W = 5.000 N dengan satu tahap scissor lift dorong horizontal di tengah (rasio virtual W / tan theta), pada sudut 15 deg dibutuhkan gaya dorong 5.000 / tan(15 deg) = 18.660 N, sedangkan pada 45 deg hanya 5.000 N. Latihan: pada sudut berapa gaya dorong silinder paling kritis (kunci: saat posisi paling rendah/datar).</p>
  <h4>Batas Cakupan</h4><p>Analisis satu tahap statik ideal.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis alat angkat industri. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran silinder berdasarkan gaya di ketinggian kerja tengah, bukan posisi terendah.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Gaya Cepat dengan Metode Kerja Virtual di Toggle</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembagian angka kecil pada diagram segitiga manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio gaya dari turunan posisi analitik dx_out / dx_in.</p>
  <h4>Poin bahasan</h4><p>Keakuratan tinggi pada sudut ekstrem tanpa kehilangan presisi gambar.</p>
  <h4>Definisi &amp; notasi</h4><p>MA = |dx_in / dx_out|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis rumus kinematika x_out(x_in). Langkah 2: turunkan secara analitik. Langkah 3: evaluasi tepat di sudut kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turunan y = L sin(alpha) memberi dy/dalpha = L cos(alpha) sehingga rasio kecepatan mudah dihitung tanpa menggambar segitiga tipis. Latihan: mengapa gambar manual tidak akurat pada sudut 2 deg (kunci: garis perpotongan hampir sejajar sehingga titik temu kabur).</p>
  <h4>Batas Cakupan</h4><p>Fokus metode hitung.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 3 dan Bab 10. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan protraktor manual untuk mengukur sudut toggle di bawah 3 derajat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Desain Aman Mekanisme Berkeuntungan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 10 dengan batasan keandalan beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pin dan rangka tahan lonjakan gaya pada posisi mendekati singular.</p>
  <h4>Poin bahasan</h4><p>Faktor keamanan ekstra; stop mekanis; cek defleksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung gaya puncak di sudut paling kritis. Langkah 2: periksa apakah ada komponen yang mendekati tekuk atau luluh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang pegas pengaman atau katup pelepas tekanan hidraulik melindungi lengan toggle dari patah saat benda terlalu tebal terjepit. Latihan: sebutkan satu risiko utama mekanisme toggle tanpa pembatas beban (kunci: patahnya pin atau melengkungnya lengan akibat lonjakan gaya menuju tak hingga).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Buku 07. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemasangan stop mekanis atau pembatas gaya pada mekanisme toggle berkeuntungan mekanis tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Gaya pada Mekanisme Quick-Return dan Shaper</h2></summary>
<p><strong>Catatan:</strong> Mempelajari gaya pemotongan dan inersia pada mekanisme langkah kerja lambat dan kembali cepat.</p>
  <details>
  <summary><h3>A. Karakteristik Gaya Langkah Potong vs. Langkah Balik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan beban kerja berat pada langkah maju dari beban inersia pada langkah balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan torsi input maksimum pada kedua fase siklus quick-return.</p>
  <h4>Poin bahasan</h4><p>Langkah potong: gaya alat berat, kecepatan rendah. Langkah balik: gaya alat nol, percepatan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio waktu QRR = beta / alpha (> 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung gaya kerja saat langkah potong. Langkah 2: hitung gaya inersia saat langkah balik. Langkah 3: bandingkan torsi puncak kedua fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin sekrap (shaper), langkah potong berjalan lambat di atas 220 deg putaran engkol sementara langkah balik hanya 140 deg sehingga percepatan balik ~2,5 kali lebih tinggi. Latihan: mengapa langkah balik tanpa beban tetap bisa menimbulkan torsi motor puncak (kunci: karena percepatan inersia jauh lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Analisis planar ideal.</p>
  <h4>Keterkaitan</h4><p>Aplikasi klasik permesinan. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan analisis fase balik hanya karena tidak ada gaya pemotongan.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Normal dan Gaya Geser pada Balok Luncur (Slotted Link)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis gaya kontak tegak lurus alur yang menimbulkan gaya Coriolis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah gaya normal balok luncur terhadap lengan berayun.</p>
  <h4>Poin bahasan</h4><p>Garis kerja kontak tegak lurus permukaan alur; posisi eksentrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sambungan prismatik tanpa gesekan, hanya gaya normal F_n yang dapat dipindahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar garis normal tegak lurus alur slotted link. Langkah 2: susun persamaan kesetimbangan momen terhadap engsel bawah. Langkah 3: hitung reaksi pin dan F_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sudut lengan 30 deg, gaya normal F_n menguraikan sebagian ke torsi ayun dan sebagian ke gaya aksial engsel bawah. Latihan: mengapa komponen percepatan Coriolis memengaruhi gaya normal di mekanisme ini (kunci: karena balok meluncur di atas lengan yang sekaligus berputar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gesekan kering alur secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Keterampilan unik mekanisme slot. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan gaya reaksi balok luncur miring sembarang alih-alih tegak lurus permukaan alur.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Torsi Engkol Penggerak dengan Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Mencari torsi engkol cepat pada posisi pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan T_2 menggunakan rasio kecepatan sudut engkol dan kecepatan pahat.</p>
  <h4>Poin bahasan</h4><p>T_2 omega_2 = F_potong * v_pahat (tanpa inersia).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada saat pahat mencapai kecepatan puncak, torsi input mencapai puncaknya pula.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan v_pahat dari kinematika. Langkah 2: kalikan dengan gaya potong F_potong. Langkah 3: bagi dengan omega_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: F_potong = 1.500 N pada v_pahat = 0,40 m/s dengan omega_2 = 5 rad/s membutuhkan T_2 = 120 N.m. Latihan: berapa daya motor minimum (efisiensi 80%) untuk kasus ini (kunci: 600 / 0,80 = 750 W).</p>
  <h4>Batas Cakupan</h4><p>Abaikan kerugian gesek luncuran.</p>
  <h4>Keterkaitan</h4><p>Penerapan Bab 3 pada quick-return. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi daya dengan efisiensi mekanis saat memperkirakan ukuran motor.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Beban Bantalan Lengan Ayun</h3></summary>
  <p><strong>Catatan:</strong> Menentukan gaya puncak pada engsel tetap lengan berayun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan vektor gaya potong melalui coupler dan gaya normal balok luncur.</p>
  <h4>Poin bahasan</h4><p>FBD terpisah untuk slotted link.</p>
  <h4>Definisi &amp; notasi</h4><p>sum F = m a_G untuk lengan ayun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selesaikan gaya di pin ujung atas (coupler) dan gaya normal balok luncur. Langkah 2: hitung reaksi engsel bawah. Langkah 3: evaluasi terhadap posisi puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pahat mengenai benda kerja dengan gaya 1.500 N di ujung lengan 0,6 m dan balok luncur berada di r = 0,3 m, gaya normal di slot mencapai ~3.000 N (efek tuas 2:1!). Latihan: mengapa efek tuas membuat engsel bawah menerima beban besar (kunci: karena posisi balok luncur lebih dekat ke engsel bawah dibanding ujung atas).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan beban dasar.</p>
  <h4>Keterkaitan</h4><p>Masukan desain bantalan Buku 02. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menyangka gaya pada engsel bawah sama dengan gaya potong pahat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Desain Dinamik Quick-Return</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 11 dengan evaluasi kompromi rasio QRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rasio quick-return jarang dipilih terlalu ekstrem (> 2:1).</p>
  <h4>Poin bahasan</h4><p>QRR tinggi -> langkah balik sangat cepat -> lonjakan gaya inersia dan kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pilih QRR moderat (1,4-1,8). Langkah 2: periksa gaya inersia langkah balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: QRR 1,6 memberi produktivitas baik tanpa memicu getaran kejut hebat di ujung balik. Latihan: dampak negatif jika QRR dinaikkan ke 3,0 (kunci: lonjakan percepatan dan beban bantalan sangat besar pada langkah balik).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Wawasan desain mesin produksi. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rasio quick-return terlalu besar tanpa mengecek lonjakan gaya kejut di langkah balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Balancing Gaya Goyang pada Mekanisme Tautan</h2></summary>
<p><strong>Catatan:</strong> Melihat secara ringkas bagaimana redistribusi massa batang menekan gaya ke fondasi.</p>
  <details>
  <summary><h3>A. Pengertian Balancing Gaya Goyang (Shaking Force) pada Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Menggeser pusat massa total mekanisme agar diam di satu titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip Berkof-Lowen untuk menghapus resultan gaya goyang ke rangka.</p>
  <h4>Poin bahasan</h4><p>Jika pusat massa gabungan seluruh batang tetap diam (v_Gtot = 0), maka F_shaking = 0!</p>
  <h4>Definisi &amp; notasi</h4><p>x_Gtot = (m_2 x_G2 + m_3 x_G3 + m_4 x_G4) / m_tot = konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: nyatakan koordinat pusat massa tiap batang dalam sudut engkol. Langkah 2: tambah bobot lawan pada batang 2 dan 4 agar suku bergantung sudut hilang. Langkah 3: konfirmasi F_shaking = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan bobot penyeimbang di belakang pin O_2 dan O_4 dapat menghilangkan seluruh gaya goyang linier ke lantai. Latihan: apakah balancing gaya goyang juga otomatis menolkan torsi goyang (kunci: tidak, momen goyang bahkan sering naik).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; optimasi detail di luar cakupan dasar.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Buku 54 & 55. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menyangka menghapus gaya goyang otomatis membuat mekanisme benar-benar bebas getaran di rangka.</p>
  </details>
  <details>
  <summary><h3>B. Trade-Off Kenaikan Gaya Pin dan Torsi Input</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan harga yang harus dibayar saat menambah bobot penyeimbang tautan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari mengapa penambahan bobot memperbesar inersia putar dan beban bantalan dalam.</p>
  <h4>Poin bahasan</h4><p>Massa ekstra menaikkan I_2 dan I_4 sehingga T_12 puncak serta F_12/F_14 sering bertambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi perbandingan F_shaking vs F_pin sebelum dan sesudah balancing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan simulasi matriks tanpa bobot. Langkah 2: tambahkan bobot Berkof-Lowen. Langkah 3: bandingkan perubahan F_shaking, F_pin, dan T_12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada banyak kasus, penurunan gaya goyang 100% dibayar oleh kenaikan torsi puncak 30-60% dan kenaikan beban pin bantalan. Latihan: mengapa desainer kadang memilih balancing parsial saja (kunci: mencari kompromi antara getaran fondasi dan ukuran motor/bantalan).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi desain sistem.</p>
  <h4>Keterkaitan</h4><p>Pelajaran penting dinamika mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang bobot penyeimbang penuh tanpa memeriksa ulang kenaikan beban bantalan dan torsi motor.</p>
  </details>
  <details>
  <summary><h3>C. Balancing Batang Berputar (Engkol) Saja</h3></summary>
  <p><strong>Catatan:</strong> Alternatif murah yang cukup efektif pada banyak mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung counterweight sederhana untuk menggeser pusat massa engkol ke O_2.</p>
  <h4>Poin bahasan</h4><p>m_cw r_cw = m_2 r_G2; menghilangkan gaya goyang dari batang 2 penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup menggunakan rumus keseimbangan statik satu bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan m_2 dan jarak r_G2. Langkah 2: pasang bobot penyeimbang di sisi lawan O_2. Langkah 3: ulangi analisis matriks untuk melihat penurunan F_shaking.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila batang 2 bermassa m_2 = 1,5 kg dengan r_G2 = 0,08 m, penambahan counterweight pada jari-jari lawan r_cw = 0,04 m membutuhkan m_cw = (1,5 * 0,08) / 0,04 = 3,0 kg agar gaya goyang batang 2 tepat 0 N. Latihan: berapa gaya goyang dari batang 2 jika pusat massanya tepat di O_2 (kunci: 0 N).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan praktis industri.</p>
  <h4>Keterkaitan</h4><p>Penghubung dengan Buku 54. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa memutakhirkan nilai I_2 baru ke dalam kode matriks setelah menambah counterweight.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Mekanisme Slider-Crank sebagai Kasus Khusus</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan analisis gaya Buku 56 dengan balancing Buku 55.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dampak bobot engkol parsial c = 0,5 pada gaya reaksi bantalan utama O_2.</p>
  <h4>Poin bahasan</h4><p>Mengurangi gaya puncak horizontal atau vertikal pada rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi poros engkol tidak berubah oleh penambahan counterweight konstan (omega tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: evaluasi gaya bantalan O_2 tanpa bobot. Langkah 2: terapkan bobot c = 0,5. Langkah 3: bandingkan diagram polar beban O_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diagram polar beban bantalan utama menyusut drastis di arah vertikal saat counterweight ditambahkan. Latihan: apakah counterweight engkol memengaruhi gaya gas di dinding silinder (kunci: tidak).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan ringkas lintas buku.</p>
  <h4>Keterkaitan</h4><p>Integrasi Buku 55 dan 56. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira bobot penyeimbang engkol turut mengubah gaya tekan samping dinding silinder.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Strategi Pengurangan Gaya Goyang</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 12 dengan aturan praktis rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengutamakan penurunan massa batang bergerak sebelum menambah bobot penyeimbang.</p>
  <h4>Poin bahasan</h4><p>Massa ringan -> gaya inersia kecil tanpa trade-off torsi!</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan material ringan (aluminium/komposit) dan penampang I-beam pada coupler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kurangi massa bergerak (terutama coupler). Langkah 2: evaluasi sisa gaya goyang. Langkah 3: baru pertimbangkan counterweight terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti coupler baja menjadi aluminium memangkas gaya inersia lebih dari separuh tanpa menaikkan torsi input. Latihan: mana yang lebih baik terlebih dulu: meringankan coupler atau menambah bobot penyeimbang (kunci: meringankan coupler).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 12.</p>
  <h4>Keterkaitan</h4><p>Prinsip terbaik perancangan dinamis. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambahkan bobot penyeimbang besar pada tautan sebelum mencoba meringankan massa coupler.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bank Soal Terbimbing: Statika dan Kerja Virtual</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan tangan mekanisme berkecepatan rendah dan cek daya.</p>
  <details>
  <summary><h3>A. Soal 1: Batang Dua Gaya dan Tiga Gaya Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Latihan menemukan gaya pin dari titik konkuren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reaksi di pin O_4 dan gaya coupler F_34.</p>
  <h4>Poin bahasan</h4><p>Rocker 4 vertikal 0,40 m, gaya kerja horizontal 600 N di tengah (0,20 m), coupler horizontal di ujung atas.</p>
  <h4>Definisi &amp; notasi</h4><p>sum M_O4 = 0 -> F_34 * 0,40 = 600 * 0,20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil momen di engsel O_4. Langkah 2: selesaikan F_34. Langkah 3: hitung reaksi F_14 dari sum F = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_34 = 300 N; F_14 = 300 N berlawanan arah (sejajar horizontal). Gaya terbagi rata karena beban tepat di tengah. Latihan mandiri: berapa F_34 bila beban 600 N digeser ke jarak 0,30 m dari O_4 (kunci: 450 N).</p>
  <h4>Batas Cakupan</h4><p>Beban statik murni.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 1.C-1.D. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi lengan momen 0,20 / 0,40 sehingga menulis F_34 = 600 N.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Superposisi Dua Beban Saling Tegak Lurus</h3></summary>
  <p><strong>Catatan:</strong> Latihan penjumlahan vektor hasil dua sub-kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan magnitudo dan sudut total F_12.</p>
  <h4>Poin bahasan</h4><p>Sub-kasus A: F_12(A) = 240 N @ 0 deg; sub-kasus B: F_12(B) = 180 N @ 90 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>F_tot = hypot(F_x, F_y); theta = atan2(F_y, F_x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jumlahkan komponen x (240 N) dan y (180 N). Langkah 2: hitung hipotenusa dan sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_12 = 300 N pada sudut 36,9 deg (segitiga Pythagoras 3-4-5!). Latihan mandiri: hitung magnitudo bila F_12(A) = 120 N @ 0 deg dan F_12(B) = 90 N @ 90 deg (kunci: 150 N).</p>
  <h4>Batas Cakupan</h4><p>Sistem linear tanpa gesekan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 2.B. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan 240 + 180 = 420 N secara skalar.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Torsi Input dengan Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Latihan cepat menghitung torsi motor tanpa FBD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan T_2 pada mekanisme empat batang.</p>
  <h4>Poin bahasan</h4><p>omega_2 = 15 rad/s, gaya beban F_3 = 500 N dengan v_3 = 0,6 m/s (sudut 120 deg terhadap v_3).</p>
  <h4>Definisi &amp; notasi</h4><p>T_2 * omega_2 + F_3 * v_3 * cos(120 deg) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung daya beban 500 * 0,6 * (-0,5) = -150 W. Langkah 2: bagi +150 W oleh omega_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: T_2 = 150 / 15 = 10,0 N.m searah omega_2. Latihan mandiri: hitung T_2 jika omega_2 = 30 rad/s dengan daya beban sama (kunci: 5,0 N.m).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi ideal 100%.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.A. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cos(120 deg) = -0,5 sehingga mendapat T_2 = 20 N.m.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Gaya Tekan Lengan Toggle</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan gaya pada sudut kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan gaya tekan batang dan MA pada alpha = 4 deg.</p>
  <h4>Poin bahasan</h4><p>Gaya dorong vertikal 200 N pada toggle simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>F_taut = F_in / (2 sin alpha).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung sin(4 deg) = 0,06976. Langkah 2: bagi 200 dengan 2 * 0,06976.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_taut = 1.434 N; keuntungan mekanis MA = 7,17 kali. Latihan mandiri: hitung F_taut pada alpha = 10 deg (kunci: 576 N).</p>
  <h4>Batas Cakupan</h4><p>Pin ideal tanpa gesekan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 10.A. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 di penyebut untuk dua tautan simetris.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Cek Jumlah Persamaan dan Variabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan memastikan mekanisme determinate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa keterpecahan mekanisme 6 batang bergerak (Watt) planar.</p>
  <h4>Poin bahasan</h4><p>n = 5 batang bergerak, 7 pin (tiap pin 2 variabel), 1 torsi input diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Total persamaan = 3n = 15; total variabel = 7*2 + 1 = 15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung jumlah batang bergerak (total - 1 rangka). Langkah 2: hitung semua reaksi sambungan + torsi dicari.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: 15 persamaan = 15 variabel, sehingga dapat dipecahkan secara unik (statis tertentu). Latihan mandiri: berapa persamaan untuk mekanisme 4 batang planar (kunci: 9 persamaan).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan planar ideal.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 1.E. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Ikut menghitung rangka tetap (ground) sebagai batang bergerak sehingga mendapat 18 persamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Bank Soal Terbimbing: D'Alembert dan Slider-Crank</h2></summary>
<p><strong>Catatan:</strong> Latihan perhitungan gaya inersia, offset garis aksi, dan torsi engkol.</p>
  <details>
  <summary><h3>A. Soal 1: Gaya dan Kopel Inersia Batang Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban bantalan dan torsi poros dari satu batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan F_in, F_it, T_O, dan offset h.</p>
  <h4>Poin bahasan</h4><p>m = 3,0 kg, L = 0,40 m, r_G = 0,20 m, omega = 10 rad/s, alpha = 25 rad/s^2.</p>
  <h4>Definisi &amp; notasi</h4><p>I_G = m L^2/12 = 0,04 kg.m^2; I_O = 0,16 kg.m^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung a_Gn = 20 m/s^2 dan a_Gt = 5 m/s^2. Langkah 2: hitung F_in, F_it, dan |F_i|. Langkah 3: hitung T_O = I_O alpha dan h = I_G alpha / |F_i|.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_in = 60 N, F_it = 15 N, |F_i| = 61,85 N; T_O = 4,0 N.m; offset h = 1,0 / 61,85 = 16,2 mm. Latihan mandiri: hitung T_O bila alpha naik menjadi 50 rad/s^2 (kunci: 8,0 N.m).</p>
  <h4>Batas Cakupan</h4><p>Bidang horizontal tanpa gravitasi.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 4.A-4.C. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai I_O = 0,16 bukan I_G = 0,04 saat menghitung jarak offset h.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Gaya Bersih Torak pada Langkah Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tekanan gas dan gaya inersia di TMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan F_net saat pembakaran pada putaran sedang.</p>
  <h4>Poin bahasan</h4><p>Diameter torak 80 mm (A = 50,27 cm^2), p_gas = 4,0 MPa, m_rec = 0,50 kg, r = 0,04 m, l = 0,16 m, n = 3.000 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>F_gas = p * A; F_in = m_rec r omega^2 (1 + 1/lambda).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung F_gas = 4e6 * 50,27e-4 = 20.106 N. Langkah 2: hitung F_in = 0,50 * 0,04 * 314,16^2 * 1,25 = 2.467 N. Langkah 3: kurangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_net = 20.106 - 2.467 = 17.639 N menekan ke bawah. Latihan mandiri: hitung F_in bila putaran turun separuh ke 1.500 rpm (kunci: 617 N).</p>
  <h4>Batas Cakupan</h4><p>Tepat di TMA (0 deg).</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 6.A. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Salah mengonversi MPa dan cm^2 sehingga F_gas meleset faktor 100 atau 1.000.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Gaya Batang Hubung dan Dinding Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan F_net pada theta = 45 deg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut phi, F_rod, dan F_wall.</p>
  <h4>Poin bahasan</h4><p>r = 0,04 m, l = 0,16 m (r/l = 0,25), F_net = 10.000 N.</p>
  <h4>Definisi &amp; notasi</h4><p>sin(phi) = 0,25 * sin(45 deg) = 0,1768 -> phi = 10,18 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cari sudut phi. Langkah 2: bagi F_net dengan cos(phi). Langkah 3: kalikan dengan tan(phi).</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_rod = 10.000 / cos(10,18) = 10.160 N; F_wall = 10.000 * tan(10,18) = 1.796 N. Latihan mandiri: hitung F_wall jika F_net = 5.000 N pada sudut phi sama (kunci: 898 N).</p>
  <h4>Batas Cakupan</h4><p>Abaikan gesekan cincin torak.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 6.B. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut engkol 45 deg langsung untuk F_wall alih-alih sudut batang phi.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Torsi Poros Engkol Sesaat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan torsi keluaran dari data Soal 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung T_crank pada theta = 45 deg.</p>
  <h4>Poin bahasan</h4><p>F_rod = 10.160 N, r = 0,04 m, theta + phi = 55,18 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>T_crank = F_rod * r * sin(theta + phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jumlahkan theta + phi. Langkah 2: kalikan F_rod * r * sin(55,18).</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: T_crank = 10.160 * 0,04 * 0,8210 = 333,7 N.m. Latihan mandiri: hitung T_crank bila jari-jari engkol r = 0,05 m dengan F_rod dan sudut sama (kunci: 417,1 N.m).</p>
  <h4>Batas Cakupan</h4><p>Satu silinder sesaat.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 6.C. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan F_net * r * cos(theta) sehingga keliru proyeksi lengannya.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Daya Inersia pada Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi percepatan dari prinsip energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan T_in untuk mempercepat roda dan lengan.</p>
  <h4>Poin bahasan</h4><p>omega = 12 rad/s, alpha = 40 rad/s^2, I_O = 0,25 kg.m^2, beban luar T_L = -15 N.m.</p>
  <h4>Definisi &amp; notasi</h4><p>T_in * omega + T_L * omega - I_O * alpha * omega = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: coret omega (karena tak nol). Langkah 2: hitung T_in = I_O alpha - T_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: T_in = (0,25 * 40) + 15 = 25,0 N.m. Latihan mandiri: hitung T_in bila alpha = 0 (kecepatan konstan) (kunci: 15,0 N.m).</p>
  <h4>Batas Cakupan</h4><p>Sistem satu derajat kebebasan rotasi.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.D. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan beban luar T_L dari torsi inersia sehingga hasil menjadi terlalu kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bank Soal Terbimbing: Matriks dan Beban Bantalan</h2></summary>
<p><strong>Catatan:</strong> Latihan menyusun elemen matriks 9x9 serta mengolah data beban siklus.</p>
  <details>
  <summary><h3>A. Soal 1: Menulis Elemen Baris Momen Batang 3</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengisi baris ke-6 matriks [A].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan momen terhadap pusat massa G_3.</p>
  <h4>Poin bahasan</h4><p>R_23 = (-0,10, -0,05) m; R_43 = (0,10, 0,05) m; pakai variabel F_32 dan F_43.</p>
  <h4>Definisi &amp; notasi</h4><p>sum M_G3 = (R_23 x (-F_32)) + (R_43 x F_43) = I_3 alpha_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ganti F_23 = -F_32. Langkah 2: uraikan perkalian silang 2D. Langkah 3: kumpulkan koefisien di baris ke-6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: -0,05 F_32x + 0,10 F_32y - 0,05 F_43x + 0,10 F_43y = I_3 alpha_3. Latihan mandiri: apa tanda koefisien F_32y bila R_23x berubah dari -0,10 menjadi +0,10 (kunci: -0,10 F_32y).</p>
  <h4>Batas Cakupan</h4><p>Tanpa gaya luar pada batang 3.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 5.C. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Salah membalik tanda R_23 x (-F_32).</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Menentukan Beban Rata-Rata Kubik Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengolah 4 titik data beban radial satu siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F_avg (p = 3) dan membandingkannya dengan F_maks.</p>
  <h4>Poin bahasan</h4><p>F = [200, 300, 1.000, 500] N pada interval sudut sama.</p>
  <h4>Definisi &amp; notasi</h4><p>F_avg = [(200^3 + 300^3 + 1000^3 + 500^3) / 4]^(1/3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pangkat tiga setiap angka. Langkah 2: rata-ratakan. Langkah 3: tarik akar pangkat tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: (8e6 + 27e6 + 1e9 + 125e6)/4 = 290e6 -> F_avg = 661,9 N (bandingkan dengan rata-rata biasa 500 N!). Latihan mandiri: hitung F_avg bila seluruh 4 beban bernilai sama 500 N (kunci: 500,0 N).</p>
  <h4>Batas Cakupan</h4><p>Untuk bantalan bola (eksponen p = 3).</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 8.A. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata aritmetika biasa 500 N sehingga umur bantalan dihitung 2,3 kali terlalu lama.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Menghitung Gaya Goyang ke Fondasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan total F_shaking dari dua reaksi rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung magnitudo dan arah F_shaking.</p>
  <h4>Poin bahasan</h4><p>F_12 = (420, -180) N; F_14 = (-120, 580) N.</p>
  <h4>Definisi &amp; notasi</h4><p>F_shaking = -(F_12 + F_14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jumlahkan komponen x dan y. Langkah 2: balik tandanya untuk gaya yang diterima fondasi. Langkah 3: hitung magnitudo.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_12 + F_14 = (300, 400) N -> F_shaking = (-300, -400) N (magnitudo 500 N @ 233,1 deg). Latihan mandiri: berapa F_shaking bila F_14 = -F_12 (kunci: 0 N).</p>
  <h4>Batas Cakupan</h4><p>Tidak ada beban luar tambahan pada rangka.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 8.D. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda negatif saat mengubah gaya rangka-pada-batang menjadi batang-pada-rangka.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Gaya Geser Ganda pada Pin Clevis</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan gaya geser penampang dari beban puncak matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan gaya geser tiap bidang dan arah beban siklik.</p>
  <h4>Poin bahasan</h4><p>F_34 maks = 3.200 N pada sambungan garpu ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>V = F_maks / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bagi F_maks dengan dua bidang geser. Langkah 2: catat untuk perhitungan tegangan di Buku 07.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: V = 1.600 N per penampang geser. Latihan mandiri: berapa gaya geser bila sambungan berupa geser tunggal (kunci: 3.200 N).</p>
  <h4>Batas Cakupan</h4><p>Asumsi pembagian beban simetris pada kedua telinga garpu.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 8.C. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 sehingga memilih diameter pin terlalu besar atau salah asumsi tunggal pada clevis.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Jari-Jari Lingkaran Gesek Pin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung offset garis gaya akibat gesekan Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan r_f dan persen penurunan efisiensi mekanis.</p>
  <h4>Poin bahasan</h4><p>Diameter pin 30 mm (r_pin = 15 mm), mu = 0,12, panjang lengan 180 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>r_f = mu * r_pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung r_f. Langkah 2: bandingkan dengan panjang lengan efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: r_f = 0,12 * 15 = 1,8 mm (sekitar 1,0% dari panjang lengan). Latihan mandiri: hitung r_f jika mu turun menjadi 0,06 (pelumasan lebih baik) (kunci: 0,9 mm).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan gesekan kering sederhana.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 7.D. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter pin bukan jari-jari pin dalam rumus r_f = mu * r_pin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Implementasi Komputasi: Spreadsheet dan Python</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan persamaan matriks ke templat praktis yang mudah dipakai ulang.</p>
  <details>
  <summary><h3>A. Struktur Alur Program Analisis Gaya 360 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan modul kinematika, perakitan matriks, dan pasca-proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang arsitektur skrip analisis gaya mekanisme planar yang bersih.</p>
  <h4>Poin bahasan</h4><p>3 fungsi utama: kinematika(theta) -> build_matrix() -> solve_and_log().</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan array NumPy berukuran (360, 9) untuk menyimpan hasil penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: simpan seluruh parameter geometri dan massa di satu kamus konfigurasi. Langkah 2: lakukan iterasi theta dari 0 sampai 359 deg. Langkah 3: simpan array hasil ke CSV.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memisahkan fungsi kinematika memungkinkan Anda menguji perubahan panjang batang dalam hitungan detik. Latihan: mengapa array hasil wajib menyimpan komponen (Fx, Fy), bukan hanya magnitudo (kunci: agar bisa dipakai untuk mencari F_shaking dan beban relatif cincin).</p>
  <h4>Batas Cakupan</h4><p>Bukan kursus pemrograman dasar.</p>
  <h4>Keterkaitan</h4><p>Otomasi modern bagi perancang mesin. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis konstanta geometri tersebar di banyak baris kode sehingga rawan lupa diperbarui.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Otomatis dengan Assert Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan pemeriksaan energi di dalam loop setiap derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan pengecekan otomatis |T_12 - T_daya| < toleransi pada skrip.</p>
  <h4>Poin bahasan</h4><p>Menangkap kesalahan indeks seketika sebelum membuat grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>assert abs(T12 - T_vw) < 1e-4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung T_vw pada setiap iterasi. Langkah 2: bandingkan dengan elemen terakhir vektor {x}. Langkah 3: cetak peringatan bila selisih melewati batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu assert sederhana dalam loop menghemat berjam-jam pencarian bug tanda minus. Latihan: apa artinya jika assert gagal di seluruh 360 sudut (kunci: ada kesalahan tanda/indeks sistematik di matriks [A] atau {b}).</p>
  <h4>Batas Cakupan</h4><p>Praktik pengujian rekayasa.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 3 dan Bab 5. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi penuh 360 posisi tanpa satu pun pengecekan residu atau energi.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Grafik Torsi Input dan Energi Fluktuasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti puncak positif dan negatif pada kurva T_12(theta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan motor bertindak menggerakkan dan kapan ia direm oleh inersia mekanisme.</p>
  <h4>Poin bahasan</h4><p>Luas area di atas rata-rata = energi lebih untuk roda gila (Buku 57).</p>
  <h4>Definisi &amp; notasi</h4><p>T_avg = mean(T_12(theta)); daya rata-rata P_avg = T_avg * omega_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: plot T_12 terhadap sudut engkol 0-360 deg. Langkah 2: hitung nilai rata-rata T_avg dan puncak absolut T_maks. Langkah 3: tandai rasio T_maks / T_avg.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila T_12(theta) memiliki T_maks = 75 N.m sementara T_avg = 15 N.m pada omega_2 = 20 rad/s, daya rata-rata motor hanya P_avg = 15 * 20 = 300 W, jauh di bawah daya puncak sesaat 1.500 W. Latihan: apa makna jika T_12 bernilai negatif pada sebagian sudut (kunci: mekanisme sedang melepaskan energi kinetik kembali ke poros).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran roda gila berada di Buku 57.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke dinamika roda gila. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor hanya dari daya rata-rata tanpa memeriksa torsi puncak.</p>
  </details>
  <details>
  <summary><h3>D. Export Data Beban ke Perangkat Lunak Bantalan / FEA</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan berkas CSV rapi untuk analisis lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menformat tabel sudut, komponen gaya, dan beban puncak tanpa ambiguitas satuan.</p>
  <h4>Poin bahasan</h4><p>Header jelas: theta_deg, F12x_N, F12y_N, F12_mag_N, T12_Nm.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu gunakan satuan SI murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: sertakan nama satuan di judul setiap kolom. Langkah 2: bulatkan tampilan secukupnya tanpa menghilangkan presisi file mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkas CSV dengan header bersatuan memudahkan impor langsung ke FEA statik/transien di tim struktur. Latihan: mengapa satuan wajib dicantumkan di header CSV (kunci: mencegah kesalahan impor mm vs m atau N vs kN).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas langkah meshing FEA.</p>
  <h4>Keterkaitan</h4><p>Alur kerja tim rekayasa kolaboratif. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan tabel angka polos tanpa keterangan satuan dan konvensi sumbu.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Baik Komputasi Gaya Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Checklist validasi sebelum merilis data simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil komputer telah melewati uji batas statik, residu, dan energi.</p>
  <h4>Poin bahasan</h4><p>Uji nol kecepatan (omega=alpha=0) harus menyamai solusi statik tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat uji wajib: statik, residu, daya virtual, dan simetri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan uji kecepatan nol. Langkah 2: jalankan uji kecepatan tinggi tanpa beban luar. Langkah 3: cek grafik mulus tanpa lonjakan patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan patah mendadak pada kurva gaya biasanya menandakan cabang konfigurasi kinematika (elbow-up/down) tertukar. Latihan: bagaimana menguji apakah inersia sudah benar di kode (kunci: naikkan omega dua kali lipat dan cek apakah gaya inersia naik empat kali).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Standar verifikasi simulasi numerik. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Memercayai grafik hasil komputasi yang memiliki lompatan patah tanpa memeriksa cabang kinematika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Dinamik Mekanisme Pengumpan dan Pengemas</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh konsep buku pada mesin industri berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Pemodelan Lengan Pemindah Botol Berbasis Empat Batang</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan lengan nyata ke model kinematik ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan massa, pusat massa, dan momen inersia tiap lengan dari spesifikasi awal.</p>
  <h4>Poin bahasan</h4><p>Mesin pengemas 120 botol/menit (2 Hz = 120 rpm); beban isap vakum di coupler.</p>
  <h4>Definisi &amp; notasi</h4><p>Ubah geometri kompleks ke vektor R_ij dan parameter (m, I_G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi panjang tautan r_1..r_4. Langkah 2: masukkan massa beban botol di ujung coupler. Langkah 3: tetapkan omega_2 = 12,57 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 120 siklus/menit, botol 0,5 kg dapat mengalami percepatan puncak > 20 m/s^2 sehingga gaya jepit vakum wajib menahan > 10 N inersia plus beratnya. Latihan: berapa gaya vakum minimum bila botol 0,8 kg dan percepatan puncak 25 m/s^2 (kunci: > 20 N, biasanya beri faktor keamanan 2x menjadi 40 N).</p>
  <h4>Batas Cakupan</h4><p>Abaikan dinamika udara sistem vakum.</p>
  <h4>Keterkaitan</h4><p>Studi aplikasi manufaktur modern. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Merancang mangkuk vakum hanya berdasarkan berat statik botol tanpa gaya inersia puncak.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi Beban Puncak Selama Siklus Pengambilan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sudut saat mengambil botol vs saat membawa cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan sudut engkol di mana gaya pin F_23 dan F_34 mencapai maksimum.</p>
  <h4>Poin bahasan</h4><p>Gaya inersia mendominasi pada fase akselerasi tengah lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi amplop maksimum sepanjang 0-360 deg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: jalankan matriks 9x9 sepanjang siklus. Langkah 2: catat nilai dan sudut puncak F_12, F_23, F_34, dan F_14. Langkah 3: periksa apakah ada lonjakan akibat posisi mendekati toggle.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika batas kecepatan dinaikkan dari 120 ke 180 siklus/menit (+50%), komponen gaya inersia melonjak 2,25 kali lipat! Latihan: mengapa percepatan puncak mesin pengemas sering memaksa pergantian lengan baja ke aluminium (kunci: menekan lonjakan gaya pin dan getaran rangka).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan servo motor detail.</p>
  <h4>Keterkaitan</h4><p>Analisis sensitivitas kecepatan produksi. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan target kecepatan mesin kemasan tanpa mengevaluasi ulang beban bantalan dan baut.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Torsi Geser dan Beban Kejut</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan faktor beban kejut (shock factor) pada kontak mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan margin beban untuk kontak mekanis mendadak saat berhenti.</p>
  <h4>Poin bahasan</h4><p>Faktor dinamis praktis 1,2-1,5 kali puncak teoretis kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>F_desain = K_d * F_maks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil F_maks dari simulasi benda kaku. Langkah 2: kalikan dengan faktor layanan/kejut sesuai jenis beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika F_maks = 600 N dan ada kontak benturan ringan (K_d = 1,3), gunakan 780 N sebagai beban desain bantalan. Latihan: mengapa model benda kaku selalu sedikit meremehkan gaya puncak saat terjadi kelonggaran pin (kunci: karena kelonggaran menciptakan impak tumbukan sesaat).</p>
  <h4>Batas Cakupan</h4><p>Fokus aturan praktis rekayasa.</p>
  <h4>Keterkaitan</h4><p>Jembatan dari model ideal ke lapangan nyata. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan F_maks teoretis mentah dengan faktor keamanan 1,0 pada mesin berbenturan.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Gaya Goyang pada Rangka Mesin Ringan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah mesin akan bergeser atau bergetar di meja kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung F_shaking puncak relatif terhadap berat total rangka mesin.</p>
  <h4>Poin bahasan</h4><p>Bila F_shaking > 20% berat mesin, rangka wajib dibaut kuat ke lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>F_shaking = -(F_12 + F_14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung magnitudo F_shaking maksimum. Langkah 2: bandingkan dengan massa total rangka * g. Langkah 3: tentukan jenis pengikatan dudukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengemas meja berbobot 40 kg (392 N) dengan F_shaking puncak 150 N (38%) akan merambat bila hanya diletakkan di atas kaki karet biasa. Latihan: sebutkan dua cara mengurangi F_shaking tanpa menambah berat meja (kunci: ringankan lengan bergerak atau seimbangkan batang engkol).</p>
  <h4>Batas Cakupan</h4><p>Penutup evaluasi mesin kemasan.</p>
  <h4>Keterkaitan</h4><p>Kaitan praktis dengan Bab 12. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gaya goyang horizontal saat merancang meja mesin portabel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Optimasi Kecepatan vs. Beban</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan temuan optimasi pada mesin pengemas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dampak profil kecepatan halus terhadap penurunan beban puncak.</p>
  <h4>Poin bahasan</h4><p>Kombinasi material ringan + profil gerak mulus.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa massa tautan paling cepat. Langkah 2: evaluasi penggunaan counterweight sederhana pada batang 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengoptimalkan massa dan sudut transmisi sering menaikkan kapasitas produksi 20-30% tanpa mengubah rangka utama. Latihan: sebutkan satu perubahan paling efektif untuk menurunkan beban pin pada 180 botol/menit (kunci: menurunkan massa coupler).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Transisi ke studi kasus terpadu Bab 18. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan laju produksi mesin kemasan tanpa mengevaluasi kenaikan kuadratik gaya inersia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Mesin Press Mekanis Satu Silinder</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh metode statik, dinamik, kerja virtual, dan serah terima beban dalam satu kasus lengkap.</p>
  <details>
  <summary><h3>A. Spesifikasi Mesin Press dan Input Kinematika</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan geometri, massa komponen, dan profil gaya pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan data lengkap slider-crank vertikal untuk analisis satu siklus 360 derajat.</p>
  <h4>Poin bahasan</h4><p>r = 0,06 m, l = 0,24 m (lambda = 4,0), m_ram = 12 kg, F_press = 8.000 N (aktif di 150-180 deg), n = 120 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>omega = 12,57 rad/s; a_maks (TMA) = r omega^2 (1 + 0,25) = 11,85 m/s^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: konversi n ke omega. Langkah 2: hitung gaya inersia puncak m_ram * a_maks. Langkah 3: bandingkan terhadap gaya press 8.000 N.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: F_in,maks = 12 * 11,85 = 142 N (hanya 1,8% dari F_press = 8.000 N!), disertai berat ram 117,7 N. Latihan: apakah analisis statik sudah memadai pada 120 rpm (kunci: ya, karena inersia hanya 1,8%).</p>
  <h4>Batas Cakupan</h4><p>Analisis mesin press lambat vs cepat.</p>
  <h4>Keterkaitan</h4><p>Tahap 1 studi kasus. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Melakukan analisis dinamik rumit padahal inersia < 2%, atau sebaliknya mengabaikannya bila RPM naik 5x.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Beban pada Putaran Tinggi (600 rpm)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan gaya inersia melesat menjadi komponen signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ulang F_in,maks bila kecepatan dinaikkan 5 kali lipat menjadi 600 rpm.</p>
  <h4>Poin bahasan</h4><p>F_in naik 25 kali lipat (5^2 = 25).</p>
  <h4>Definisi &amp; notasi</h4><p>F_in,600 = 25 * 142 = 3.550 N (44,4% dari F_press!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kalikan F_in awal dengan rasio kuadrat putaran. Langkah 2: gabungkan dengan berat ram dan F_press.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: pada 600 rpm analisis dinamik wajib dilakukan karena F_in mencapai 3,55 kN (~44% gaya potong). Latihan: berapa gaya inersia di TMB (180 deg) pada 600 rpm (kunci: 3.550 * (0,75/1,25) = 2.130 N).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan kriteria 5% Bab 1.A.</p>
  <h4>Keterkaitan</h4><p>Tahap 2 studi kasus. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan mesin press dari 120 rpm ke 600 rpm tanpa menghitung ulang beban bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Batang Hubung dan Dinding Panduan pada Sudut 160 Derajat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi posisi kerja berat tepat sebelum TMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut phi, F_rod, dan F_wall saat F_press = 8.000 N aktif.</p>
  <h4>Poin bahasan</h4><p>sin(phi) = 0,25 * sin(160 deg) = 0,0855 -> phi = 4,90 deg.</p>
  <h4>Definisi &amp; notasi</h4><p>F_rod = F_net / cos(phi); F_wall = F_net tan(phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung sudut phi. Langkah 2: evaluasi F_net (8.000 N). Langkah 3: hitung F_rod dan F_wall.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: F_rod = 8.000 / cos(4,90) = 8.029 N; F_wall = 8.000 * tan(4,90) = 686 N. Latihan: mengapa gaya dinding panduan mesin press sangat kecil dekat TMB (kunci: karena sudut phi mendekati nol).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan statik dominan.</p>
  <h4>Keterkaitan</h4><p>Tahap 3 studi kasus. Sumber: Uicker, Pennock, & Shigley (2016), Theory of Machines and Mechanisms, ed. ke-5, Bab 11-13.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya samping panduan mencapai puncaknya dekat TMB.</p>
  </details>
  <details>
  <summary><h3>D. Validasi Torsi Engkol dengan Kerja Virtual</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi yang dibutuhkan dari roda gila pada theta = 160 deg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan T_crank secara analitik dan memvalidasinya dengan daya virtual.</p>
  <h4>Poin bahasan</h4><p>theta + phi = 164,9 deg; sin(164,9) = 0,2605.</p>
  <h4>Definisi &amp; notasi</h4><p>T_crank = F_rod * r * sin(theta + phi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung T_crank dari F_rod. Langkah 2: cek silang dengan F_net * v_ram / omega.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: T_crank = 8.029 * 0,06 * 0,2605 = 125,5 N.m (jauh lebih kecil dari F*r = 480 N.m karena efek toggle dekat TMB!). Latihan: mengapa mesin press melakukan pemotongan dekat TMB (kunci: memanfaatkan keuntungan mekanis sangat besar sehingga torsi motor kecil).</p>
  <h4>Batas Cakupan</h4><p>Torsi sesaat pada satu sudut kerja.</p>
  <h4>Keterkaitan</h4><p>Tahap 4 studi kasus. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan F * r = 480 N.m untuk memilih motor press tanpa memperhitungkan keuntungan mekanis dekat TMB.</p>
  </details>
  <details>
  <summary><h3>E. Lembar Serah Terima Beban Desain Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh studi kasus dan Buku 56.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan data beban untuk bantalan (Buku 02), ulir (Buku 06), dan pin (Buku 07).</p>
  <h4>Poin bahasan</h4><p>F_rod puncak = 8.029 N (geser ganda clevis -> 4.015 N/sisi), F_wall maks = 686 N, T_crank = 125,5 N.m.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh keluaran ditandai satuan SI dan faktor beban kejut K_d = 1,3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: serahkan beban puncak + F_avg kubik ke Buku 02. Langkah 2: serahkan gaya geser pin ke Buku 07. Langkah 3: serahkan kurva torsi ke Buku 57 untuk ukuran roda gila.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: seluruh rangkaian dari kinematika dasar hingga data beban elemen mesin selesai dengan verifikasi silang lengkap. Latihan: sebutkan dua topik yang sengaja tidak dibahas di Buku 56 (kunci: analisis multi-body dinamik mendalam di Buku 58 dan FEA tegangan di rumpun CAD & Simulasi).</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 56.</p>
  <h4>Keterkaitan</h4><p>Penutup studi kasus terpadu. Sumber: Norton (2020), Design of Machinery, ed. ke-6, Bab 10 & 11.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan data beban akhir tanpa faktor layanan kejut dan tanpa memisahkan beban rata-rata kubik dari beban puncak.</p>
  </details>
</details>
