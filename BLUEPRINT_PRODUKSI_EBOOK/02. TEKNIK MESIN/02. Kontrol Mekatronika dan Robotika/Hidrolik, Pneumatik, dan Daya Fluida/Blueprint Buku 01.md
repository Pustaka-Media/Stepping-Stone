<h1>Mendorong dengan Cairan: Prinsip Daya Fluida dan Hukum Pascal</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika | <strong>Rumpun:</strong> Hidrolik, Pneumatik, dan Daya Fluida | <strong>Buku:</strong> 01</p>

<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas ruang lingkup daya fluida dan perbandingannya (hidrolik vs. pneumatik); satuan tekanan (bar, MPa, psi), debit (L/min, m^3/s, GPM), dan konversi praktis; Hukum Pascal dan transmisi tekanan; hubungan gaya, tekanan, dan luas pada silinder; hubungan kecepatan, debit, dan luas (kontinuitas); daya hidraulik (P = pQ/600), efisiensi, dan panas buangan; viskositas fluida tenaga secara fungsional; sifat dasar udara bertekanan (Boyle, FAD, FRL); pengantar keselamatan umum ISO 4413:2010 dan ISO 4414:2010; serta simbol komponen secara ringkas (notasi lengkap dan pembacaan diagram ada di Buku 02). Ketentuan keselamatan diterapkan secara rinci di Buku 12. Buku ini secara tegas <strong>tidak</strong> membahas mekanika fluida penuh dan teorema Bernoulli mendalam (milik rumpun Mekanika Fluida), tidak membahas hidrolik mobile detail, dan tidak membahas pompa serta komponennya secara mendalam (milik Buku 03 dan seterusnya).</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
<li>Esposito, A. (2014). <em>Fluid Power with Applications</em> (ed. ke-7). Pearson Education. (Bab 1-3 &amp; 13).</li>
<li>ISO 4413:2010. <em>Hydraulic fluid power - General rules and safety requirements for systems and their components</em>.</li>
<li>ISO 4414:2010. <em>Pneumatic fluid power - General rules and safety requirements for systems and their components</em>.</li>
</ul>


<details>
<summary><h2>Bab 1: Ruang Lingkup Daya Fluida: Hidrolik vs. Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan konsep transmisi daya menggunakan fluida cair dan gas bertekanan.</p>
  <details>
  <summary><h3>A. Pengertian Daya Fluida dan Posisinya di Antara Listrik dan Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan hidrolik dan pneumatik sebagai satu dari tiga metode transmisi daya utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan kerapatan daya, fleksibilitas jalur, dan kendali gaya fluida.</p>
  <h4>Poin bahasan</h4><p>Perbandingan daya listrik, mekanik, dan fluida; fluida meneruskan tenaga, bukan menciptakannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya fluida = transmisi dan kendali tenaga menggunakan cairan (hidrolik) atau gas (pneumatik) bertekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi sumber tenaga primer (motor listrik/diesel). Langkah 2: konversi menjadi energi fluida bertekanan. Langkah 3: ubah kembali menjadi kerja mekanis linear atau putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ekskavator memanfaatkan pompa hidrolik bertekanan > 250 bar untuk menghasilkan gaya puluhan ton dalam ruang silinder sangat ringkas. Latihan: apakah sistem hidrolik merupakan sumber energi primer (kunci: tidak, ia hanya meneruskan dan mengubah daya dari penggerak utama).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pompa detail (Buku 03) maupun mekanika fluida Bernoulli penuh.</p>
  <h4>Keterkaitan</h4><p>Membuka keseluruhan seri Hidrolik, Pneumatik, dan Daya Fluida. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pompa hidrolik menghasilkan energi sendiri tanpa mempertimbangkan daya motor penggeraknya.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Teknis Hidrolik vs. Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tekanan kerja, kompresibilitas, kecepatan, dan kebersihan kedua sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara hidrolik dan pneumatik berdasarkan gaya, kecepatan, dan lingkungan kerja.</p>
  <h4>Poin bahasan</h4><p>Hidrolik: 100-350 bar, hampir tak termampatkan, gaya besar. Pneumatik: 6-8 bar, termampatkan, cepat & bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Oli hidrolik memiliki bulk modulus ~1,4 GPa; udara bertekanan mengikuti hukum gas ideal (sangat lentur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek kebutuhan gaya maksimum dan presisi posisi. Langkah 2: bila butuh gaya puluhan kN dan posisi kaku, pilih hidrolik; bila butuh gerak cepat ringan dan bersih, pilih pneumatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresi 200 bar (20 MPa) hanya menyusutkan volume oli hidrolik sekitar 1,43%, sehingga posisi silinder sangat kaku. Latihan: mengapa pneumatik jarang dipakai untuk mengunci beban berat pada posisi tengah presisi (kunci: udara sangat mudah termampatkan/membal).</p>
  <h4>Batas Cakupan</h4><p>Pengantar perbandingan; detail rangkaian pneumatik dibahas di buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan teknologi aktuasi. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih silinder pneumatik 6 bar untuk press berat tanpa memeriksa besarnya diameter silinder yang diperlukan.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Industri Utama Hidrolik dan Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sektor pemakaian nyata di pabrik dan alat berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan contoh pemakaian khas untuk hidrolik stasioner, mobile, dan pneumatik otomasi.</p>
  <h4>Poin bahasan</h4><p>Press logam, injection molding, ekskavator, pick-and-place makanan, rem udara truk.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan aplikasi berbasis gaya, kecepatan, dan standar kebersihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kenali lingkungan kerja (pabrik pangan vs tambang). Langkah 2: cocokkan dengan keunggulan fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini pengemasan minuman memakai pneumatik agar tidak mencemari produk bila terjadi kebocoran ringan udara. Latihan: sebutkan satu keunggulan utama hidrolik untuk mesin press logam (kunci: rasio gaya terhadap ukuran silinder sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hidrolik mobile secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Konteks industri nyata Buku 01. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memasang sistem hidrolik terbuka tanpa penampung bocor di atas jalur pengemasan makanan.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Dasar Sistem Daya Fluida (4 Sub-Sistem)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan empat bagian fungsional yang selalu ada pada setiap rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi unit sumber daya, kendali, aktuator, dan pengondisi/jalur fluida.</p>
  <h4>Poin bahasan</h4><p>1) Penggerak & pompa/kompresor; 2) Katup pengarah/tekanan/aliran; 3) Silinder/motor; 4) Pipa, tangki, filter.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur energi: Energi mekanik -> Energi fluida -> Kerja mekanik beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: telusuri aliran dari tangki/kompresor menuju pompa. Langkah 2: ikuti katup pengatur. Langkah 3: berakhir di aktuator kerja dan kembali ke tangki/buang udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem pneumatik, udara dibuang kembali ke atmosfer (siklus terbuka), sedangkan oli hidrolik selalu dikembalikan ke tangki (siklus tertutup). Latihan: sebutkan bagian yang mengembalikan tekanan kerja menjadi gaya dorong linear (kunci: silinder/aktuator linear).</p>
  <h4>Batas Cakupan</h4><p>Notasi simbol ISO 1219 penuh berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Peta fisik untuk seluruh buku seri ini. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mencari gangguan aktuator lambat hanya pada silinder sambil melupakan filter dan katup aliran.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengantar Keselamatan Umum ISO 4413 & ISO 4414</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan kesadaran bahaya fluida bertekanan sejak bab pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dua standar keselamatan pokok dan bahaya injeksi oli serta pecahnya selang.</p>
  <h4>Poin bahasan</h4><p>Bahaya pancaran oli bertekanan tinggi (fluid injection injury); bahaya ledakan tabung udara; isolasi energi (LOTO).</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 (hidrolik) dan ISO 4414:2010 (pneumatik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selalu buang tekanan tersimpan (bleed down) sebelum membuka sambungan. Langkah 2: jangan pernah meraba kebocoran selang hidrolik dengan tangan telanjang. Langkah 3: gunakan kacamata dan APD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pancaran oli dari lubang jarum pada 150 bar dapat menembus kulit dan menyebabkan cedera medis serius. Latihan: sebutkan satu prosedur wajib sebelum melepas selang hidrolik (kunci: turunkan beban dan buang tekanan tersisa hingga manometer menunjukkan 0 bar).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar; penerapan rinci keselamatan ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Kesadaran keselamatan wajib. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components; ISO 4414:2010, Pneumatic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Mencari lokasi kebocoran mikro selang hidrolik 200 bar menggunakan jari tangan.</p>
  </details>
  <details>
  <summary><h3>F. Peta Urutan Belajar dan Batas Cakupan Buku</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan navigasi 18 bab prinsip daya fluida dan Hukum Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur dari satuan, Pascal, gaya/luas, debit/kecepatan, daya/efisiensi, hingga viskositas.</p>
  <h4>Poin bahasan</h4><p>Empat blok: pengantar & satuan (Bab 1-3), Hukum Pascal & gaya/kecepatan (Bab 4-8), daya, efisiensi & viskositas (Bab 9-12), simbol ringkas, soal & studi kasus (Bab 13-18).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi baku: p (tekanan), A (luas), F (gaya), Q (debit), v (kecepatan), P (daya), eta (efisiensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kuasai konversi satuan bar/MPa/psi dan L/min. Langkah 2: terapkan F = p A dan Q = v A. Langkah 3: hitung daya hidraulik P = p Q / 600.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam satu buku ini Anda mampu merancang ukuran dasar silinder, memilih debit pompa, dan menghitung daya motor penggerak. Latihan: di buku mana simbol lengkap ISO 1219 dibahas (kunci: Buku 02).</p>
  <h4>Batas Cakupan</h4><p>Peta belajar buku.</p>
  <h4>Keterkaitan</h4><p>Membuka keseluruhan Buku 01. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar skema katup rumit sebelum menguasai konversi satuan tekanan dan debit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Satuan Tekanan, Debit, dan Konversi Praktis</h2></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada galat faktor sepuluh atau seribu saat menghitung besaran fluida.</p>
  <details>
  <summary><h3>A. Satuan Tekanan: Pascal, bar, MPa, dan psi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah dengan cepat antar empat satuan paling populer di katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi tekanan dari bar ke MPa, kPa, Pa, dan psi secara presisi.</p>
  <h4>Poin bahasan</h4><p>1 bar = 100.000 Pa = 100 kPa = 0,1 MPa ~ 14,50 psi.</p>
  <h4>Definisi &amp; notasi</h4><p>p(Pa) = p(bar) * 10^5; p(MPa) = p(bar) / 10; p(psi) = p(bar) * 14,5038.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tulis satuan asal dan satuan target. Langkah 2: kalikan faktor konversi yang sesuai. Langkah 3: cek kewajaran (angka psi selalu ~14,5x angka bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tekanan 100 bar sama dengan 10,0 MPa atau 1.450,4 psi. Latihan: konversi 250 bar ke MPa dan psi (kunci: 25,0 MPa dan 3.626 psi).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satuan daya fluida industri.</p>
  <h4>Keterkaitan</h4><p>Keterampilan dasar wajib seluruh seri. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1 MPa sama dengan 1 bar (meleset 10 kali lipat!).</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Gauge (bar g) vs. Tekanan Absolut (bar a)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pembacaan manometer dari tekanan nol vakum sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi tekanan gauge ke absolut menggunakan p_abs = p_gauge + p_atm.</p>
  <h4>Poin bahasan</h4><p>p_atm standar ~1,013 bar (~1 bar).</p>
  <h4>Definisi &amp; notasi</h4><p>p_abs = p_gauge + 1,013 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: baca manometer (selalu tekanan gauge). Langkah 2: tambahkan 1,013 bar jika menghitung hukum gas pneumatik!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor dengan pembacaan manometer 7,0 bar g memiliki tekanan absolut 8,01 bar a. Latihan: pada sistem hidrolik bertekanan tinggi 200 bar, mengapa p_gauge umumnya langsung dipakai untuk F = p A (kunci: tekanan atmosfer luar saling meniadakan dengan bagian luar silinder).</p>
  <h4>Batas Cakupan</h4><p>Wajib dibedakan pada perhitungan kompresi gas pneumatik.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat hukum gas ideal. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tekanan gauge 6 bar langsung ke rumus hukum Boyle p_1 V_1 = p_2 V_2 tanpa menambah 1 bar.</p>
  </details>
  <details>
  <summary><h3>C. Satuan Debit: L/min, m^3/s, dan GPM</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan satuan katalog pompa ke satuan SI perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi debit dari L/min ke m^3/s dan US GPM.</p>
  <h4>Poin bahasan</h4><p>1 L/min = 1/60.000 m^3/s; 1 US GPM ~ 3,785 L/min.</p>
  <h4>Definisi &amp; notasi</h4><p>Q(m^3/s) = Q(L/min) / 60.000; Q(L/min) = Q(GPM) * 3,785.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan satuan waktu (detik vs menit) dan volume (m^3 vs liter). Langkah 2: konversi sebelum memasukkan ke Q = v A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 30 L/min setara dengan 0,0005 m^3/s atau 7,93 US GPM. Latihan: konversi 10 US GPM ke L/min (kunci: 37,85 L/min).</p>
  <h4>Batas Cakupan</h4><p>Fokus konversi debit volumetrik.</p>
  <h4>Keterkaitan</h4><p>Pelengkap Subbab 2.A. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membagi L/min hanya dengan 60 untuk mendapatkan m^3/s (lupa faktor 1.000 liter per m^3).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Luas Penampang Silinder dalam m^2 dan cm^2</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan pangkat dua pada konversi mm ke m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas sisi piston A_cap dan sisi annulus A_ann secara akurat.</p>
  <h4>Poin bahasan</h4><p>1 cm^2 = 10^-4 m^2; 1 mm^2 = 10^-6 m^2.</p>
  <h4>Definisi &amp; notasi</h4><p>A_cap = pi * D^2 / 4; A_ann = pi * (D^2 - d^2) / 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah diameter bore D dan batang d ke meter lebih dulu. Langkah 2: baru hitung luas pi D^2 / 4 dalam m^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bore D = 80 mm (0,08 m) dan batang d = 36 mm (0,036 m) memberi A_cap = 50,27 cm^2 (0,005027 m^2) dan A_ann = 40,09 cm^2. Latihan: mengapa A_ann selalu lebih kecil daripada A_cap (kunci: terpotong luas batang piston).</p>
  <h4>Batas Cakupan</h4><p>Dasar hitungan gaya dan kecepatan silinder.</p>
  <h4>Keterkaitan</h4><p>Kunci mencegah galat orde magnitudo. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira 1 m^2 = 100 cm^2 (sebenarnya 10.000 cm^2!).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Tabel Konversi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua faktor konversi penting di satu tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek ulang konsistensi dimensi setiap rumus hidrolik.</p>
  <h4>Poin bahasan</h4><p>bar-MPa-psi; L/min-m^3/s-GPM; cm^2-m^2; N-kN.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas praktis: F(N) = p(bar) * 10 * A(cm^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hafalkan pintasan F(N) = 10 * p(bar) * A(cm^2). Langkah 2: selalu verifikasi balik dengan SI murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 100 bar dan A = 50 cm^2, pintasan memberi F = 10 * 100 * 50 = 50.000 N = 50 kN. Latihan: hitung gaya bila p = 80 bar dan A = 25 cm^2 (kunci: 20 kN).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 2.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat lintas bab. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan cm^2 dengan MPa tanpa faktor konversi 100.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hukum Pascal dan Transmisi Tekanan</h2></summary>
<p><strong>Catatan:</strong> Memahami prinsip dasar bagaimana tekanan menyebar sama rata di dalam ruang fluida tertutup.</p>
  <details>
  <summary><h3>A. Pernyataan Fisis Hukum Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transmisi tekanan ke segala arah tanpa kehilangan pada fluida diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan kesetaraan tekanan p_1 = p_2 dan mekanisme pelipatan gaya.</p>
  <h4>Poin bahasan</h4><p>Fluida diam tertutup tak termampatkan; tekanan sama di setiap titik (abaikan beda tinggi kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>p = F_1 / A_1 = F_2 / A_2 -> F_2 = F_1 * (A_2 / A_1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan fluida dalam keadaan tertutup dan hampir diam. Langkah 2: hitung rasio luas A_2 / A_1 = (d_2 / d_1)^2. Langkah 3: kalikan dengan gaya input F_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dongkrak hidrolik dengan d_1 = 25 mm dan d_2 = 100 mm memiliki rasio luas (100/25)^2 = 16; gaya tangan 200 N menghasilkan gaya angkat 3.200 N! Latihan: berapa gaya angkat jika d_2 diganti 150 mm (kunci: rasio 36, gaya 7.200 N).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan beda tekanan hidrostatis kecil rho g h (untuk oli 1 m ~ 0,085 bar).</p>
  <h4>Keterkaitan</h4><p>Pondasi utama seluruh teknik hidrolik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira rasio gaya sama dengan rasio diameter d_2 / d_1 alih-alih kuadratnya.</p>
  </details>
  <details>
  <summary><h3>B. Konservasi Energi pada Pelipatan Gaya (Jarak Langkah)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan harga yang dibayar untuk gaya besar: jarak gerak lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan terbalik langkah s_1 dan s_2 berdasarkan volume perpindahan tetap.</p>
  <h4>Poin bahasan</h4><p>V_1 = V_2 -> A_1 s_1 = A_2 s_2; Kerja W_1 = W_2 (ideal).</p>
  <h4>Definisi &amp; notasi</h4><p>s_2 = s_1 * (A_1 / A_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung volume oli yang didorong piston kecil A_1 s_1. Langkah 2: bagi dengan luas piston besar A_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dongkrak rasio luas 16 di atas, untuk mengangkat mobil setinggi 100 mm, piston tangan kecil wajib dipompa dengan total langkah 1.600 mm (1,6 m). Latihan: apakah Hukum Pascal menciptakan energi gratis (kunci: tidak, gaya besar ditebus oleh langkah kecil).</p>
  <h4>Batas Cakupan</h4><p>Model ideal tanpa kerugian gesekan seal.</p>
  <h4>Keterkaitan</h4><p>Menjaga pemahaman hukum kekekalan energi. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka silinder besar sekaligus memberikan gaya lebih besar dan gerak lebih cepat.</p>
  </details>
  <details>
  <summary><h3>C. Tekanan Lahir dari Hambatan (Beban), Bukan dari Pompa</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham terbesar pemula di bidang hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa pompa menciptakan aliran Q, sedangkan beban menghasilkan tekanan p.</p>
  <h4>Poin bahasan</h4><p>Pompa mengalirkan oli ke saluran terbuka -> tekanan mendekati nol; tahan aliran -> tekanan naik.</p>
  <h4>Definisi &amp; notasi</h4><p>p = F_beban / A (dibatasi setelan katup relief!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa beban aktual atau hambatan aliran. Langkah 2: hitung tekanan yang dibutuhkan beban. Langkah 3: setel katup relief di atas tekanan beban kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa berkapasitas 300 bar yang dipompa ke silinder tanpa beban hanya akan menunjukkan tekanan ~3-5 bar di manometer (sekadar melawan gesekan). Latihan: apa yang terjadi bila silinder mentok di ujung langkah sementara pompa terus berjalan (kunci: tekanan melonjak hingga membuka katup relief).</p>
  <h4>Batas Cakupan</h4><p>Konsep fisis paling penting bagi teknisi.</p>
  <h4>Keterkaitan</h4><p>Dasar diagnosis masalah tekanan rendah. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pompa baru ketika tekanan turun akibat kebocoran internal di silinder atau katup relief terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Tekanan Hidrostatis Kecil Akibat Perbedaan Ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan kolom oli vertikal rho g h masih relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beda tekanan statik kolom oli vertikal (rho ~870 kg/m^3).</p>
  <h4>Poin bahasan</h4><p>p = rho * g * h.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap 1 meter kolom oli hanya ~0,085 bar (8,5 kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung rho * g * h dalam Pascal. Langkah 2: ubah ke bar dengan membagi 10^5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolom oli setinggi 3 m hanya menghasilkan tekanan statik 0,256 bar, dapat diabaikan dibanding tekanan kerja 160 bar namun penting pada saluran isap pompa! Latihan: mengapa tinggi tangki berpengaruh pada saluran isap pompa (kunci: tekanan absolut di sisi isap sangat rendah sehingga rawan kavitasi).</p>
  <h4>Batas Cakupan</h4><p>Bukan pembahasan mekanika fluida penuh.</p>
  <h4>Keterkaitan</h4><p>Batas wajar pengabaian rho g h dalam Hukum Pascal. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai rho air (1.000 kg/m^3) alih-alih rho oli (~870 kg/m^3).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Aplikasi Hukum Pascal pada Penguat Tekanan (Intensifier)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dua piston berbeda luas terhubung satu batang untuk melipatgandakan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan keluar p_2 dari tekanan masuk p_1 dan rasio luas.</p>
  <h4>Poin bahasan</h4><p>p_2 = p_1 * (A_1 / A_2).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penguatan tekanan = (D_1 / D_2)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan gaya batang seimbang p_1 A_1 = p_2 A_2. Langkah 2: hitung rasio luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara pneumatik 6 bar mendorong piston 100 mm yang terhubung ke piston oli 20 mm (rasio luas 25) menghasilkan tekanan oli 150 bar! Latihan: apakah debit oli keluar juga naik 25 kali (kunci: tidak, debit turun menjadi 1/25 kali).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 3.</p>
  <h4>Keterkaitan</h4><p>Aplikasi gabungan pneumatik-hidrolik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira intensifier dapat mempertahankan tekanan tinggi pada debit besar secara terus-menerus tanpa sumber daya lebih besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hubungan Gaya, Tekanan, dan Luas pada Aktuator</h2></summary>
<p><strong>Catatan:</strong> Menerapkan F = p A secara nyata pada silinder kerja tunggal dan kerja ganda.</p>
  <details>
  <summary><h3>A. Gaya Dorong (Extend) vs. Gaya Tarik (Retract) Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perbedaan gaya kedua arah akibat luas penampang batang piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan F_ext dan F_ret teoretis untuk silinder kerja ganda.</p>
  <h4>Poin bahasan</h4><p>Arah maju (extend): luas penuh A_cap. Arah mundur (retract): luas cincin A_ann = A_cap - A_rod.</p>
  <h4>Definisi &amp; notasi</h4><p>F_ext = p * A_cap; F_ret = p * (A_cap - A_rod).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung A_cap dan A_rod dalam m^2. Langkah 2: hitung F_ext dan F_ret. Langkah 3: kalikan faktor efisiensi mekanis (~0,90-0,95) untuk gaya aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder D = 80 mm, d = 36 mm pada p = 160 bar menghasilkan F_ext = 80,4 kN dan F_ret = 64,1 kN. Latihan: mengapa gaya tarik selalu lebih kecil dari gaya dorong pada tekanan sama (kunci: karena luas tertekan berkurang oleh luas batang piston).</p>
  <h4>Batas Cakupan</h4><p>Silinder standar satu batang (single-rod).</p>
  <h4>Keterkaitan</h4><p>Perhitungan wajib pemilihan silinder. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai luas A_cap untuk menghitung gaya tarik saat silinder memendek.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Diameter Bore Minimum dari Kebutuhan Beban</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus F = p A untuk memilih ukuran silinder katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung D_min dari gaya beban F dan tekanan kerja p yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Tambahkan faktor efisiensi seal/gesekan (0,85-0,90) agar tidak kurang daya.</p>
  <h4>Definisi &amp; notasi</h4><p>A_req = F / (p * eta_m); D_min = sqrt(4 * A_req / pi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tetapkan beban kerja dan tekanan maksimum aman. Langkah 2: hitung A_req dengan faktor efisiensi. Langkah 3: pilih ukuran bore standar katalog terdekat di atas D_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mendorong beban 50 kN pada p = 140 bar dan eta_m = 0,90 dibutuhkan A_req = 39,7 cm^2 sehingga D_min = 71,1 mm -> pilih bore standar 80 mm. Latihan: bolehkah memilih bore 63 mm dari hasil hitungan 71,1 mm (kunci: tidak, tekanan akan kurang atau harus naik di atas 140 bar).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan ukuran batang/buckling dibahas terpisah di buku aktuator.</p>
  <h4>Keterkaitan</h4><p>Langkah desain awal silinder. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah hasil D_min saat memilih ukuran standar katalog.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Tekanan Balik (Back Pressure) di Sisi Keluar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengurangan gaya bersih akibat hambatan katup di sisi buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya bersih F_net = p_1 A_1 - p_2 A_2.</p>
  <h4>Poin bahasan</h4><p>Hambatan katup pengatur aliran atau filter balik menimbulkan p_2 > 0.</p>
  <h4>Definisi &amp; notasi</h4><p>F_net = p_1 A_cap - p_2 A_ann (saat maju).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ketahui tekanan suplai p_1 dan tekanan balik p_2. Langkah 2: hitung kedua gaya berlawanan. Langkah 3: kurangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila p_1 = 100 bar di A_cap = 50 cm^2 dan p_2 = 15 bar di A_ann = 40 cm^2, gaya bersih menjadi 50.000 - 6.000 = 44.000 N (bukan 50.000 N). Latihan: kapan back pressure justru sengaja dipakai (kunci: untuk mengontrol laju gerak beban jatuh/negatif agar tidak lari).</p>
  <h4>Batas Cakupan</h4><p>Fokus gaya bersih sesaat.</p>
  <h4>Keterkaitan</h4><p>Realitas operasional rangkaian hidrolik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tekanan balik pada rangkaian meter-out yang tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Gaya pada Silinder Pneumatik Praktis</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan faktor gesekan lebih besar dan batas tekanan 6 bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya kerja aman silinder udara bertekanan 6 bar.</p>
  <h4>Poin bahasan</h4><p>Faktor beban efektif pneumatik umumnya 0,70-0,80 karena kompresibilitas dan gesekan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_aktual = eta * p * A (dengan p = 6 bar = 0,6 MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung gaya teoretis F = p * A. Langkah 2: kalikan dengan 0,75 untuk margin gerak lancar dan gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder pneumatik bore 50 mm (19,63 cm^2) pada 6 bar memberi gaya teoretis 1.178 N; gaya kerja aman (~75%) adalah 884 N. Latihan: berapa diameter bore untuk gaya teoretis serupa pada 100 bar hidrolik (kunci: hanya ~12,2 mm).</p>
  <h4>Batas Cakupan</h4><p>Pembanding praktis hidrolik vs pneumatik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung otomasi pabrik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai gaya teoretis 100% tanpa cadangan margin pada silinder pneumatik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengaruh Beban Sudut (Inclined Cylinder)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya efektif ketika silinder mendorong miring terhadap lintasan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan gaya silinder F_cyl = F_beban / cos(theta).</p>
  <h4>Poin bahasan</h4><p>Semakin besar sudut miring theta, semakin besar gaya silinder dan gaya samping bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_cyl = W / cos(theta) (untuk beban vertikal W miring theta dari vertikal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gambar sudut theta antara sumbu silinder dan arah gerak beban. Langkah 2: bagi beban dengan cos(theta).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendorong beban vertikal 10 kN dengan silinder miring 30 deg dari vertikal butuh F_cyl = 10 / cos 30 = 11,55 kN. Latihan: mengapa kemiringan ekstrem > 60 deg perlu dihindari (kunci: kebutuhan gaya membengkak di atas 2x lipat).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 4.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Bab 5 (Debit dan Kecepatan). Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sudut kemiringan silinder saat menghitung beban dorong maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hubungan Kecepatan, Debit, dan Luas (Persamaan Kontinuitas)</h2></summary>
<p><strong>Catatan:</strong> Menghitung seberapa cepat silinder bergerak dan kecepatan oli di dalam pipa.</p>
  <details>
  <summary><h3>A. Persamaan Debit dan Kecepatan Aktuator (Q = v A)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aliran pompa ke kecepatan gerak maju dan mundur silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_ext dan v_ret untuk debit pompa Q konstan.</p>
  <h4>Poin bahasan</h4><p>Pada debit masuk sama, langkah mundur selalu lebih cepat dari langkah maju karena A_ann < A_cap.</p>
  <h4>Definisi &amp; notasi</h4><p>v = Q / A (m/s) dengan Q dalam m^3/s dan A dalam m^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah Q (L/min) ke m^3/s. Langkah 2: bagi dengan A_cap untuk v_ext. Langkah 3: bagi dengan A_ann untuk v_ret.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: debit Q = 24 L/min pada silinder D = 80 mm, d = 36 mm menghasilkan v_ext = 79,6 mm/s dan v_ret = 99,8 mm/s (lebih cepat 25%). Latihan: mengapa waktu siklus maju selalu lebih lama daripada mundur pada debit pompa tetap (kunci: volume isi sisi cap lebih besar dari sisi annulus).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kebocoran dalam pompa dan silinder.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan waktu siklus produksi. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan luas A_cap untuk menghitung kecepatan tarik mundur silinder.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Kebutuhan Debit Pompa dari Waktu Siklus</h3></summary>
  <p><strong>Catatan:</strong> Membalik Q = v A untuk menentukan ukuran pompa yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung debit Q (L/min) dari panjang langkah s dan waktu tempuh t.</p>
  <h4>Poin bahasan</h4><p>V_langkah = A * s; Q = V_langkah / t.</p>
  <h4>Definisi &amp; notasi</h4><p>Q(L/min) = [A(cm^2) * s(cm) / t(s)] * 0,06.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung volume silinder dalam liter (1 L = 1.000 cm^3). Langkah 2: bagi dengan waktu detik lalu kali 60.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder A_cap = 50 cm^2 dengan langkah 40 cm (volume 2,0 L) harus maju dalam 5 detik -> Q = (2,0 / 5) * 60 = 24 L/min. Latihan: berapa debit yang dibutuhkan jika waktu maju dipercepat menjadi 2,5 detik (kunci: 48 L/min).</p>
  <h4>Batas Cakupan</h4><p>Kebutuhan rata-rata tanpa memperhitungkan percepatan transien.</p>
  <h4>Keterkaitan</h4><p>Langkah desain awal pompa. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menentukan debit pompa hanya dari langkah mundur sehingga langkah maju terlalu lambat.</p>
  </details>
  <details>
  <summary><h3>C. Debit Balik yang Lebih Besar saat Langkah Mundur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa oli keluar dari sisi cap melebihi debit pompa saat retract.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q_balik = Q_masuk * (A_cap / A_ann).</p>
  <h4>Poin bahasan</h4><p>Rasio amplifikasi debit sama dengan rasio luas silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_out = v_ret * A_cap = Q_in * (A_cap / A_ann).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung rasio area A_cap / A_ann (lazim 1,25 hingga 2,0). Langkah 2: kalikan dengan debit masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pompa memberi 24 L/min ke sisi annulus (rasio luas 2:1), oli yang keluar dari sisi cap mencapai 48 L/min! Latihan: mengapa katup pengarah dan filter balik wajib diukur untuk Q_out maksimum (kunci: mencegah hambatan berlebih dan lonjakan tekanan balik).</p>
  <h4>Batas Cakupan</h4><p>Konsep penting untuk sizing filter dan selang balik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan ukuran katup balik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas filter jalur balik hanya sama dengan debit pompa.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Aliran Fluida di Dalam Pipa (v_pipe)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pipa terlalu sempit yang memicu rugi tekanan dan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan oli dalam pipa/selang dari debit Q dan diameter dalam ID.</p>
  <h4>Poin bahasan</h4><p>Batas praktis: saluran isap 0,5-1,2 m/s; saluran balik 2-3 m/s; saluran tekan 4-6 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>v_pipe = Q / (pi * ID^2 / 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: konversi Q ke m^3/s dan ID pipa ke meter. Langkah 2: hitung v_pipe. Langkah 3: cocokkan dengan batas aman jenis saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: debit Q = 30 L/min melewati pipa berdiameter dalam 16 mm menghasilkan kecepatan v = 2,49 m/s (aman untuk jalur tekan!). Latihan: apakah ID 16 mm aman untuk jalur isap pompa 30 L/min (kunci: tidak, 2,49 m/s terlalu cepat, rawan kavitasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus rugi gesek Darcy-Weisbach penuh.</p>
  <h4>Keterkaitan</h4><p>Panduan praktis pemilihan ukuran selang. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai ukuran pipa jalur isap sama kecilnya dengan pipa jalur tekan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Alur Desain Dasar Silinder-Pompa</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan Bab 4 dan Bab 5 menjadi satu urutan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan langkah dari beban/waktu siklus ke bore, tekanan, dan debit.</p>
  <h4>Poin bahasan</h4><p>Beban -> D_bore & p -> waktu siklus -> Q pompa -> ID pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan bore dari gaya dan tekanan. Langkah 2: tentukan debit dari volume/waktu. Langkah 3: tentukan ukuran pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengikuti urutan ini mencegah ketimpangan antara gaya besar namun gerak sangat lambat. Latihan: besaran mana yang menentukan kecepatan maju silinder, tekanan atau debit (kunci: debit).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 5.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Bab 6 (Daya & Efisiensi). Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan tekanan relief dengan harapan mempercepat gerak silinder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Daya Hidraulik, Efisiensi, dan Rugi Energi</h2></summary>
<p><strong>Catatan:</strong> Menghitung kebutuhan daya motor penggerak dan panas buangan sistem hidrolik.</p>
  <details>
  <summary><h3>A. Rumus Daya Hidraulik (P_h = p Q / 600)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus praktis daya fluida dalam kilowatt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya fluida P_h dari tekanan (bar) dan debit (L/min).</p>
  <h4>Poin bahasan</h4><p>Konversi SI: 1 bar = 10^5 Pa; 1 L/min = 1/60.000 m^3/s -> p*Q / 600 = kW.</p>
  <h4>Definisi &amp; notasi</h4><p>P_h (kW) = [p(bar) * Q(L/min)] / 600.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gunakan tekanan kerja dalam bar dan debit dalam L/min. Langkah 2: kalikan keduanya lalu bagi 600.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem pada p = 160 bar dan Q = 24 L/min menghasilkan daya hidraulik P_h = 6,40 kW. Latihan: berapa daya hidraulik bila p = 200 bar dan Q = 30 L/min (kunci: 10,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Rumus paling sering dipakai insinyur hidrolik.</p>
  <h4>Keterkaitan</h4><p>Fondasi pemilihan motor penggerak. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membagi p(MPa) * Q(L/min) dengan 600 sehingga hasil daya meleset faktor 10.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi Volumetrik, Mekanis, dan Total</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rugi kebocoran dalam (volumetrik) dari rugi gesekan (mekanis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi total eta_t = eta_v * eta_m.</p>
  <h4>Poin bahasan</h4><p>eta_v = Q_aktual / Q_teoretis; eta_m = T_teoretis / T_aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>eta_total = eta_v * eta_m (pompa roda gigi ~0,80-0,85; piston ~0,88-0,92).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil eta_v dan eta_m dari grafik katalog pompa. Langkah 2: kalikan keduanya. Langkah 3: bagi daya hidraulik dengan eta_total untuk daya poros motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada P_h = 6,40 kW dan eta_total = 0,80, daya motor penggerak yang dibutuhkan adalah P_motor = 8,0 kW (pilih motor standar 11 kW). Latihan: jika eta_v = 0,90 dan eta_m = 0,88, hitung eta_total (kunci: 0,792 atau 79,2%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kurva efisiensi pompa di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menentukan daya motor nyata. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan atau merata-ratakan eta_v dan eta_m alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>C. Daya Rugi yang Berubah Menjadi Panas Oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa semua penurunan tekanan tanpa kerja berubah menjadi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban panas P_panas = P_input * (1 - eta_sistem).</p>
  <h4>Poin bahasan</h4><p>Rugi di katup relief, katup pengatur aliran, gesekan pipa, dan kebocoran pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>P_panas = delta_p(bar) * Q(L/min) / 600 (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung daya input motor dan daya kerja berguna di aktuator. Langkah 2: selisihnya adalah panas buangan ke tangki oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran 30 L/min yang dibuang terus-menerus melewati katup relief 100 bar menghasilkan panas 5,0 kW (setara 5 pemanas air!). Latihan: mengapa tangki hidrolik dilengkapi pendingin oli (kunci: menjaga suhu oli stabil di bawah ~60 degC).</p>
  <h4>Batas Cakupan</h4><p>Dasar kebutuhan penukar panas tangki.</p>
  <h4>Keterkaitan</h4><p>Kaitan erat daya dengan keandalan oli. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh debit pompa terus melewati katup relief saat mesin dalam posisi diam (idle).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Daya Mekanik Keluaran Silinder vs. Daya Input</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa efisiensi keseluruhan dari poros motor hingga beban kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung P_out = F_beban * v_beban dan membandingkannya dengan P_in.</p>
  <h4>Poin bahasan</h4><p>eta_sistem = P_out / P_in.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung rugi kumulatif pompa, katup, pipa, dan silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung P_out = F * v (Watt atau kW). Langkah 2: hitung P_in listrik/poros. Langkah 3: hitung rasio efisiensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika motor menyerap 10 kW sementara beban 40 kN bergerak 0,15 m/s (P_out = 6,0 kW), efisiensi sistem total adalah 60%. Latihan: ke mana hilangnya 4,0 kW sisa daya (kunci: menjadi panas pada oli, pipa, dan katup).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi energi tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Kesadaran efisiensi energi industri. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi 85% pompa sama dengan efisiensi keseluruhan sistem hidrolik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Daya Motor Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab daya dengan aturan praktis margin motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran motor listrik standar IEC di atas kebutuhan daya puncak.</p>
  <h4>Poin bahasan</h4><p>Ukuran standar: 1,5; 2,2; 3; 4; 5,5; 7,5; 11; 15; 18,5; 22 kW.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu bulatkan ke atas ke rating motor standar berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung P_motor = p Q / (600 * eta_t). Langkah 2: pilih rating motor IEC di atas hasil hitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebutuhan 8,0 kW wajib memakai motor 11 kW (bukan 7,5 kW). Latihan: bila P_motor = 4,6 kW, motor standar berapa yang dipilih (kunci: 5,5 kW).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Transisi ke Bab 7 (Viskositas Fluida). Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan turun kapasitas motor listrik standar di bawah kebutuhan puncak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Viskositas Fluida Tenaga secara Fungsional</h2></summary>
<p><strong>Catatan:</strong> Memahami peran kekentalan oli dalam menyegel celah internal dan menjaga kelancaran aliran.</p>
  <details>
  <summary><h3>A. Pengertian Viskositas Dinamik vs. Kinematik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tahanan geser fluida dari rasio terhadap massa jenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan satuan Pa.s (cP) dan m^2/s (cSt) serta hubungan keduanya.</p>
  <h4>Poin bahasan</h4><p>Viskositas dinamik mu (Pa.s); kinematik nu = mu / rho (cSt = mm^2/s).</p>
  <h4>Definisi &amp; notasi</h4><p>1 cSt = 1 mm^2/s = 10^-6 m^2/s; nu(cSt) = mu(cP) / rho(g/cm^3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: baca nilai viskositas kinematik cSt pada TDS oli hidrolik. Langkah 2: gunakan massa jenis ~0,87 g/cm^3 bila perlu konversi ke dinamik cP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oli hidrolik ISO VG 46 (46 cSt @ 40 degC) dengan rho = 0,87 g/cm^3 memiliki viskositas dinamik ~40,0 cP. Latihan: satuan apa yang selalu dipakai oleh kode ISO VG (kunci: cSt atau mm^2/s pada 40 degC).</p>
  <h4>Batas Cakupan</h4><p>Fokus fungsional; tidak membahas reologi fluida non-Newtonian.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan fluida kerja. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan satuan cP dan cSt saat menghitung kehilangan tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Viskositas Terlalu Rendah vs. Terlalu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jendela operasi kekentalan optimal pompa hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi konsekuensi kebocoran dalam saat encer dan kavitasi saat kental.</p>
  <h4>Poin bahasan</h4><p>Rentang operasi ideal pompa hidrolik umumnya 16-100 cSt (maks start dingin ~800-1.000 cSt).</p>
  <h4>Definisi &amp; notasi</h4><p>Terlalu encer (< 12 cSt): kebocoran dalam naik, film aus tipis. Terlalu kental (> 100 cSt): rugi gesek dan kavitasi isap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek rentang suhu kerja minimum dan maksimum mesin. Langkah 2: pastikan viskositas oli tetap di jendela aman pompa sepanjang rentang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oli VG 46 bekerja ideal pada 40-60 degC; bila suhu oli melonjak ke 85 degC, kekentalannya turun di bawah 12 cSt sehingga efisiensi volumetrik jatuh. Latihan: apa risiko terbesar start pompa pada suhu sangat dingin saat oli terlalu kental (kunci: kavitasi dan kerusakan isap pompa).</p>
  <h4>Batas Cakupan</h4><p>Kaitan langsung dengan batas pompa Buku 03.</p>
  <h4>Keterkaitan</h4><p>Praktik penting perawatan sistem hidrolik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai oli yang terlalu kental di mesin dingin dengan alasan ingin mengurangi kebocoran.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Viskositas (VI) dan Stabilitas terhadap Suhu</h3></summary>
  <p><strong>Catatan:</strong> Memilih fluida yang tidak cepat encer saat mesin memanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan makna angka VI tinggi vs rendah pada operasi luar ruangan.</p>
  <h4>Poin bahasan</h4><p>Mineral standar VI ~95-105; HVI (High VI) >= 140.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi VI, semakin landai kurva perubahan viskositas terhadap suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa variasi suhu siang-malam lingkungan kerja. Langkah 2: untuk alat luar ruangan atau variasi suhu lebar, pilih oli HVI (VI >= 140).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ekskavator bekerja di pegunungan dingin pagi hari lalu panas terik siang hari wajib memakai oli hidrolik HVI. Latihan: oli mana yang kekentalannya paling stabil terhadap kenaikan suhu: VI 95 atau VI 150 (kunci: VI 150).</p>
  <h4>Batas Cakupan</h4><p>Pemahaman fungsional TDS.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7.B. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek angka VG 46 di 40 degC tanpa memeriksa VI ketika rentang suhu sangat lebar.</p>
  </details>
  <details>
  <summary><h3>D. Kebersihan dan Kompatibilitas Seal Fluida Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa fluida hidrolik bekerja dalam celah beberapa mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan jenis fluida tahan api (HFC, HFD) dan pengaruhnya terhadap seal.</p>
  <h4>Poin bahasan</h4><p>Oli mineral cocok dengan NBR/Viton; ester fosfat (HFD) merusak NBR sehingga butuh Viton/PTFE.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu cocokkan fluida dengan jenis elastomer seal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi apakah area kerja punya risiko kebakaran (pabrik baja/pengecoran). Langkah 2: bila memakai fluida tahan api, verifikasi ulang material seal dan cat tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti oli mineral ke ester fosfat tanpa mengganti seal NBR langsung membuat seluruh seal mengembang dan bocor dalam hitungan minggu. Latihan: jenis seal apa yang umum dipakai bersama oli mineral standar (kunci: NBR / nitril).</p>
  <h4>Batas Cakupan</h4><p>Pengantar kompatibilitas dasar.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kegagalan kimiawi seal. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengganti jenis fluida hidrolik tahan api tanpa memeriksa tabel kompatibilitas seal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sifat Ideal Fluida Tenaga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum lima sifat wajib oli hidrolik bermutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi viskositas, anti-aus, anti-busa, tahan oksidasi, dan pemisahan air.</p>
  <h4>Poin bahasan</h4><p>Lima pilar kualitas fluida hidrolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa kelas VG dan VI. Langkah 2: pastikan memiliki aditif AW dan antifoam. Langkah 3: jaga kebersihan tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oli hidrolik kelas HM (ISO 6743-4) adalah standar industri serba guna yang sudah memenuhi sifat AW, anti-karat, dan anti-oksidasi. Latihan: mengapa fluida hidrolik wajib cepat memisahkan air (demulsibility) (kunci: agar air dapat dikuras dari dasar tangki sebelum terisap pompa).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Transisi ke pengantar simbol ringkas (Bab 8). Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oli motor biasa yang kurang aditif anti-busa dan demulsifier untuk hidrolik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengantar Ringkas Simbol Komponen Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Mengenali lambang fungsional dasar sebelum mempelajari diagram penuh ISO 1219 di Buku 02.</p>
  <details>
  <summary><h3>A. Simbol Dasar Pompa, Motor, dan Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah segitiga aliran masuk vs keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali segitiga hitam penuh (hidrolik cair) vs segitiga putih kosong (pneumatik gas).</p>
  <h4>Poin bahasan</h4><p>Lingkaran dengan segitiga menghadap keluar = pompa/kompresor; menghadap masuk = motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol fungsi, bukan gambar bentuk fisik komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: lihat warna segitiga (hitam = cair, putih = gas). Langkah 2: lihat arah ujung segitiga (keluar = sumber energi fluida, masuk = penyerap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lingkaran bersegitiga hitam menunjuk ke luar melambangkan pompa hidrolik. Latihan: apa makna lingkaran bersegitiga putih menunjuk ke dalam (kunci: motor pneumatik).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar; notasi lengkap dan pembacaan diagram ada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Pintu masuk ke Buku 02. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol gambar hidrolik menggambarkan letak fisik atau ukuran komponen sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Simbol Dasar Silinder Kerja Tunggal dan Ganda</h3></summary>
  <p><strong>Catatan:</strong> Membedakan silinder berpegas kembali dari silinder dua port aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan membaca simbol kotak piston sederhana beserta batang.</p>
  <h4>Poin bahasan</h4><p>Satu port + garis zig-zag pegas = kerja tunggal; dua port aktif = kerja ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol silinder selalu menunjukkan fungsi gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung jumlah garis sambungan port. Langkah 2: cek apakah terdapat pegas pengembali di sisi batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder klem pneumatik kecil yang balik sendiri saat udara dilepas memakai simbol kerja tunggal berpegas. Latihan: berapa jumlah port aktif pada silinder kerja ganda standar (kunci: dua port).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan simbol lengkap di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Pelengkap Bab 4. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara simbol pegas pengembali dan peredam ujung (cushioning).</p>
  </details>
  <details>
  <summary><h3>C. Simbol Dasar Katup Pengarah (Contoh 4/2 dan 4/3)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti dua angka pada penamaan katup pengarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca arti angka pertama (jumlah port) dan angka kedua (jumlah posisi kotak).</p>
  <h4>Poin bahasan</h4><p>Kotak = posisi; panah = arah aliran; huruf T = jalur tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Format: (Jumlah Port)/(Jumlah Posisi), mis. 4/3 = 4 port, 3 posisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung jumlah kotak untuk angka kedua. Langkah 2: hitung jumlah garis sambungan pada satu kotak normal untuk angka pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup dengan 3 kotak dan 4 sambungan (P, T, A, B) disebut katup 4/3. Latihan: katup pneumatik dengan 5 port dan 2 kotak disebut katup (kunci: 5/2).</p>
  <h4>Batas Cakupan</h4><p>Rincian pusat tertutup/terbuka dibahas di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Pengenalan cepat skema industri. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung port pada seluruh kotak sekaligus alih-alih hanya pada satu kotak aktif.</p>
  </details>
  <details>
  <summary><h3>D. Simbol Dasar Pengaman Tekanan (Relief Valve) dan Filter</h3></summary>
  <p><strong>Catatan:</strong> Mengenali katup pengaman paling penting dalam sistem hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan posisi normal tertutup katup relief dan lambang filter berlapis belah ketupat.</p>
  <h4>Poin bahasan</h4><p>Relief valve: normally closed, terhubung paralel antara jalur tekan dan tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>Panah bergeser membuka saat tekanan melebihi gaya pegas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cari kotak bertanda pegas dan garis pilot masuk di depan katup. Langkah 2: pastikan jalur buang langsung menuju simbol tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap sistem pompa perpindahan positif wajib memiliki relief valve tepat setelah pompa sebagai pengaman tekanan puncak. Latihan: ke mana keluaran katup relief selalu bermuara (kunci: kembali ke tangki).</p>
  <h4>Batas Cakupan</h4><p>Pengantar keamanan skema.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan ISO 4413. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup relief secara seri di jalur utama alih-alih paralel ke tangki.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jembatan ke Pembacaan Skema Lengkap (Buku 02)</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab simbol ringkas dengan peta rujukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui komponen dasar dan batas cakupan Buku 01.</p>
  <h4>Poin bahasan</h4><p>Garis padat = jalur tekan/kerja utama; garis putus-putus = jalur pilot/drain.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kenali keempat kelompok simbol dasar di atas. Langkah 2: lanjutkan ke Buku 02 untuk pembacaan rangkaian kompleks ISO 1219.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membedakan garis putus-putus pilot dari garis kerja padat mencegah kebingungan membaca relief valve. Latihan: di buku mana simbol ISO 1219 dibahas penuh (kunci: Buku 02).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Transisi ke pengantar keselamatan dan udara (Bab 9). Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis putus-putus pilot memiliki fungsi sama dengan garis kerja utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sifat Dasar Udara Bertekanan dalam Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Memahami perbedaan kompresibilitas gas dengan oli cair menggunakan hukum gas ideal sederhana.</p>
  <details>
  <summary><h3>A. Hukum Boyle (Kompresi Isotermal Udara)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume udara bebas yang dibutuhkan untuk mengisi tangki bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan p_1 V_1 = p_2 V_2 memakai tekanan absolut.</p>
  <h4>Poin bahasan</h4><p>Tekanan wajib absolut (bar a = bar g + 1,013)!</p>
  <h4>Definisi &amp; notasi</h4><p>p_1 * V_1 = p_2 * V_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tambahkan 1,013 bar pada tekanan gauge. Langkah 2: pecahkan volume udara bebas (FAD) atau tekanan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memampatkan udara ruang 1 bar a menjadi 7 bar a (6 bar g) memperkecil volumenya menjadi tepat 1/7 volume awal. Latihan: berapa liter udara bebas dibutuhkan untuk mengisi tabung 50 L hingga 6 bar g (kunci: 50 * 7,013 / 1,013 = ~346 L).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengantar gas pneumatik.</p>
  <h4>Keterkaitan</h4><p>Dasar pemahaman kapasitas kompresor. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai tekanan gauge 6 bar di rumus Boyle sehingga volume terhitung kurang 14%.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Free Air Delivery (FAD) dan Kelembapan Udara</h3></summary>
  <p><strong>Catatan:</strong> Memahami satuan konsumsi udara silinder pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi udara bebas per menit untuk beberapa siklus silinder.</p>
  <h4>Poin bahasan</h4><p>Udara sekitar mengandung uap air yang mengembun saat dikompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_FAD = V_silinder * (p_abs / p_atm) * siklus/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung volume langkah silinder (maju + mundur). Langkah 2: kalikan rasio tekanan absolut. Langkah 3: kalikan frekuensi siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder bervolume total 0,2 L per siklus bekerja 30 siklus/menit pada 6 bar g (rasio ~6,92) mengonsumsi ~41,5 L/min FAD. Latihan: mengapa tangki udara pneumatik wajib dikuras air kondensat secara rutin (kunci: uap air mengembun dan dapat memicu karat katup/silinder).</p>
  <h4>Batas Cakupan</h4><p>Batas pengantar pneumatik.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan persiapan udara ISO 4414. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung konsumsi kompresor memakai volume fisik silinder saja tanpa rasio kompresi tekanan.</p>
  </details>
  <details>
  <summary><h3>C. Unit FRL (Filter, Regulator, Lubricator) Secara Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga udara bersih, tekanan stabil, dan pelumasan bila perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan fungsi F -> R -> L pada saluran masuk mesin pneumatik.</p>
  <h4>Poin bahasan</h4><p>Filter menyaring air/debu; Regulator menstabilkan tekanan; Lubricator memberi kabut oli (opsional).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan wajib: Filter -> Regulator -> Lubricator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: selalu pasang filter pertama untuk melindungi regulator. Langkah 2: setel tekanan sesuai kebutuhan gaya (hemat energi!). Langkah 3: pasang lubricator hanya jika aktuator membutuhkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan setelan regulator dari 8 bar ke 6 bar bila cukup untuk beban dapat menghemat energi listrik kompresor secara signifikan. Latihan: mengapa filter selalu dipasang sebelum regulator (kunci: agar air dan kotoran tidak menyumbat katup diafragma regulator).</p>
  <h4>Batas Cakupan</h4><p>Pengantar komponen udara.</p>
  <h4>Keterkaitan</h4><p>Dasar keandalan pneumatik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyetel regulator ke tekanan maksimum jaringan meski beban hanya butuh 4 bar.</p>
  </details>
  <details>
  <summary><h3>D. Bising Gas Buang dan Pengamanan Kebocoran Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kerugian energi terbesar dalam sistem pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi peredam suara (silencer/muffler) dan deteksi kebocoran udara.</p>
  <h4>Poin bahasan</h4><p>Kebocoran kecil terus-menerus membuang daya listrik besar tanpa tampak genangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan suara desis saat mesin berhenti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pasang silencer di port buang katup. Langkah 2: lakukan jalan inspeksi saat pabrik sepi untuk mendeteksi suara desis kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu lubang bocor berdiameter 3 mm pada jaringan 7 bar dapat membuang ratusan liter/menit udara dan menghabiskan ribuan kWh/tahun. Latihan: mengapa kebocoran pneumatik sering lebih lama terdeteksi daripada hidrolik (kunci: tidak meninggalkan genangan oli visual di lantai).</p>
  <h4>Batas Cakupan</h4><p>Kesadaran efisiensi energi pabrik.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan ISO 4414. Sumber: ISO 4414:2010, Pneumatic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran udara kecil 'tidak berbahaya' sehingga dibiarkan berbulan-bulan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Energi Hidrolik vs. Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 9 dengan perspektif biaya dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pneumatik lebih boros listrik namun unggul dalam kebersihan dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Efisiensi kompresor udara lebih rendah akibat panas buangan kompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tinjau biaya energi listrik jangka panjang sebelum memilih udara untuk beban kontinu berat. Langkah 2: minimalkan kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjepit benda kerja ringan berkecepatan tinggi sangat cocok memakai pneumatik, sementara memeras beban 50 ton selalu memakai hidrolik. Latihan: sebutkan satu alasan efisiensi sistem hidrolik umumnya lebih baik daripada pneumatik (kunci: fluida cair tidak banyak menyerap rugi panas kompresi).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Transisi ke katalog kesalahan dan latihan. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memilih pneumatik bertekanan tinggi untuk gaya tonase besar tanpa meninjau biaya listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar Keselamatan Sistem Hidrolik dan Pneumatik (ISO 4413/4414)</h2></summary>
<p><strong>Catatan:</strong> Merangkum aturan keselamatan inti yang wajib diketahui sebelum menyentuh sistem bertekanan.</p>
  <details>
  <summary><h3>A. Bahaya Injeksi Fluida Bertekanan Tinggi (Hidrolik)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cedera serius dari semprotan mikro selang hidrolik bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan cara aman mendeteksi kebocoran tanpa menyentuh selang.</p>
  <h4>Poin bahasan</h4><p>Gunakan kertas karton atau potongan kayu, bukan tangan telanjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai pedoman keselamatan ISO 4413:2010.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: matikan unit dan buang tekanan bila dicurigai bocor. Langkah 2: bila perlu melacak semprotan halus, gerakkan potongan karton dari jarak aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran sebesar lubang jarum pada 180 bar dapat melesatkan oli ratusan m/s. Latihan: benda apa yang aman dipakai untuk memeriksa lokasi semprotan mikro hidrolik (kunci: potongan karton atau papan kayu).</p>
  <h4>Batas Cakupan</h4><p>Pengantar; penerapan rinci di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Keselamatan kerja wajib. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Mengelap sambungan selang yang masih bertekanan memakai kain lap tipis di tangan.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya Energi Tersimpan dan Akumulator</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahaya tekanan tetap ada meski motor listrik sudah dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur pengurasan tekanan (depressurization) sebelum perawatan.</p>
  <h4>Poin bahasan</h4><p>Beban tergantung, pegas tertekan, dan akumulator gas nitrogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Manometer wajib membaca tepat 0 bar sebelum baut sambungan dibuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: turunkan seluruh beban fisik ke penyangga mekanis aman. Langkah 2: matikan daya dan kunci (LOTO). Langkah 3: buka katup buang akumulator dan verifikasi 0 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang teknisi yang melepas selang silinder pengangkat tanpa menopang boom mekanis berisiko tertimpa beban jatuh bebas. Latihan: mengapa mematikan sakelar listrik saja tidak cukup mengamankan sistem hidrolik (kunci: tekanan masih dapat tersimpan pada akumulator atau ditahan oleh beban berat).</p>
  <h4>Batas Cakupan</h4><p>Pengantar keselamatan; detail di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kecelakaan fatal. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Langsung melonggarkan fitting pipa tepat setelah menekan tombol OFF motor pompa.</p>
  </details>
  <details>
  <summary><h3>C. Keselamatan Udara Bertekanan (ISO 4414)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cedera akibat selang udara cambuk (hose whip) dan semprotan ke tubuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan dilarang menyemprot debu di pakaian atau kulit memakai udara bertekanan.</p>
  <h4>Poin bahasan</h4><p>Risiko emboli udara dan benda asing masuk mata; klem pengaman selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai prinsip umum ISO 4414:2010.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: gunakan kacamata pengaman. Langkah 2: pasang pengait pengaman (whip check) pada selang udara besar. Langkah 3: gunakan pistol udara berujung aman bila membersihkan debu mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selang kompresor 7 bar yang terlepas dari kopling cepat dapat melesat tak terkendali seperti cambuk. Latihan: mengapa meniup debu dari baju menggunakan angin kompresor dilarang (kunci: berisiko mendorong partikel ke mata atau udara masuk lewat luka kecil kulit).</p>
  <h4>Batas Cakupan</h4><p>Pengantar; detail lengkap di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Aturan K3 dasar pneumatik. Sumber: ISO 4414:2010, Pneumatic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Melepas kopling selang udara bertekanan tinggi tanpa menahannya dengan kuat.</p>
  </details>
  <details>
  <summary><h3>D. Batas Tekanan Kerja Maksimum (MAWP) Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh komponen jaringan dinilai cukup kuat terhadap setelan katup relief.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tekanan kerja maksimum pipa, selang, dan katup terhadap p_relief.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai terlemah: kapasitas sistem ditentukan komponen bertekanan paling rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>p_relief <= min(MAWP seluruh komponen jalur tekan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek label tekanan maksimum setiap selang dan fitting. Langkah 2: pastikan setelan relief valve selalu di bawah nilai terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang selang berating 100 bar pada sistem ber-relief valve 200 bar menciptakan bahaya pecah seketika saat beban puncak. Latihan: komponen apa yang membatasi tekanan puncak maksimum rangkaian hidrolik (kunci: katup relief).</p>
  <h4>Batas Cakupan</h4><p>Pengantar keamanan desain.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan ISO 4413. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Mengganti selang hidrolik rusak dengan selang bertekanan kerja lebih rendah karena hanya melihat kesamaan diameter.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Budaya Keselamatan Daya Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 10 dengan tiga prinsip: topang, buang tekanan, lindungi mata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menanamkan disiplin keselamatan sebelum mulai bekerja dengan rangkaian nyata.</p>
  <h4>Poin bahasan</h4><p>Topang beban -> LOTO -> buang tekanan 0 bar -> APD lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa tanda peringatan tekanan. Langkah 2: pastikan SOP pembuangan tekanan dipahami semua operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima menit ekstra untuk verifikasi 0 bar mencegah kecelakaan parah yang memakan biaya jauh lebih besar. Latihan: di buku mana keselamatan ISO 4413 dan 4414 diterapkan secara rinci (kunci: Buku 12).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Transisi ke katalog kesalahan dan latihan Bab 11-18. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components; ISO 4414:2010, Pneumatic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah verifikasi 0 bar pada manometer sebelum melonggarkan fitting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Katalog Kesalahan Umum Perhitungan Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Mencegah galat satuan, tanda, dan salah konsep dasar sebelum melangkah ke buku komponen.</p>
  <details>
  <summary><h3>A. Salah Konsep: Pompa Menghasilkan Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menekankan kembali pompa hanya menghasilkan debit Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa sistem tidak bertekanan ketika terjadi kebocoran besar terbuka.</p>
  <h4>Poin bahasan</h4><p>Aliran tanpa hambatan -> p ~ 0 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>p timbul akibat perlawanan beban/hambatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: saat tekanan hilang, periksa dulu apakah ada jalur pintas terbuka atau katup relief macet terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa sehat tetap akan membaca 0 bar jika tuas katup pengarah berada di posisi tengah netral tandem terbuka ke tangki. Latihan: apa yang benar-benar diciptakan oleh pompa perpindahan positif (kunci: aliran/debit Q).</p>
  <h4>Batas Cakupan</h4><p>Koreksi miskonsepsi utama.</p>
  <h4>Keterkaitan</h4><p>Katalog kesalahan utama. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti pompa ketika manometer turun tanpa memeriksa kebocoran katup relief.</p>
  </details>
  <details>
  <summary><h3>B. Mencampuradukkan Satuan bar, MPa, dan psi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan faktor 10 atau 14,5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan cek kewajaran angka hasil gaya dan daya.</p>
  <h4>Poin bahasan</h4><p>1 MPa = 10 bar = 145 psi.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu tulis satuan berdampingan dengan setiap angka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: konversi seluruh tekanan ke Pa (atau bar) secara konsisten di awal soal. Langkah 2: periksa apakah hasilnya masuk akal secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: salah memasukkan 16 MPa sebagai 16 bar membuat gaya silinder terhitung 10 kali lebih kecil! Latihan: berapa bar yang setara dengan 21 MPa (kunci: 210 bar).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan galat aritmetika.</p>
  <h4>Keterkaitan</h4><p>Disiplin hitung rekayasa. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya kW dengan memasukkan p dalam psi ke rumus p Q / 600.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Diameter Penuh sebagai Rasio Gaya Pascal</h3></summary>
  <p><strong>Catatan:</strong> Mengingat luas lingkaran berbanding kuadrat dengan diameternya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung (D_2 / D_1)^2 dengan tepat.</p>
  <h4>Poin bahasan</h4><p>A_2 / A_1 = (D_2 / D_1)^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika diameter naik 2x, gaya naik 4x dan kecepatan turun 1/4x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung dulu luas masing-masing lingkaran, atau kuadratkan rasio diameternya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan bore silinder dari 50 mm menjadi 100 mm meningkatkan gaya 4 kali lipat (bukan 2 kali). Latihan: bila diameter diperbesar 3 kali, berapa kali lipat gaya dorongnya (kunci: 9 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan sangat umum pemula.</p>
  <h4>Keterkaitan</h4><p>Penguatan Hukum Pascal. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira silinder bore 100 mm hanya dua kali lebih kuat dari bore 50 mm.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan Luas Batang Piston saat Langkah Mundur</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah prediksi gaya tarik dan kecepatan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu membedakan A_cap (maju) dan A_ann (mundur).</p>
  <h4>Poin bahasan</h4><p>F_ret < F_ext; v_ret > v_ext.</p>
  <h4>Definisi &amp; notasi</h4><p>A_ann = A_cap - A_rod.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung kedua luas di baris awal perhitungan. Langkah 2: beri label jelas 'maju' dan 'mundur'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silinder berbatang tebal (rasio luas 2:1), gaya tarik hanya setengah dari gaya dorong namun kecepatannya dua kali lipat! Latihan: besaran mana yang lebih besar saat langkah mundur dibanding maju: gaya atau kecepatan (kunci: kecepatan).</p>
  <h4>Batas Cakupan</h4><p>Penguatan Bab 4 dan 5.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah sizing silinder tarik. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gaya dorong maksimum untuk menarik beban berat pada langkah retract.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Tabel Rumus Inti Daya Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua rumus pokok Buku 01 dalam satu tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengakses cepat F = pA, Q = vA, P = pQ/600, dan Boyle.</p>
  <h4>Poin bahasan</h4><p>Daftar lengkap berserta satuan wajibnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekapitulasi operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek satuan sebelum substitusi. Langkah 2: gunakan pintasan praktis hanya untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 100 bar, Q = 30 L/min memberi P_h = 5,0 kW tepat seketika. Latihan: sebutkan rumus efisiensi total pompa (kunci: eta_v * eta_m).</p>
  <h4>Batas Cakupan</h4><p>Penutup katalog kesalahan.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat Buku 01. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus praktis tanpa memastikan satuan masukannya sesuai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Bank Soal Terbimbing: Satuan dan Hukum Pascal</h2></summary>
<p><strong>Catatan:</strong> Latihan perhitungan tangan bertahap untuk konversi dan pelipatan gaya.</p>
  <details>
  <summary><h3>A. Soal 1: Konversi Tekanan dan Debit Campuran</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan satuan katalog AS dan Eropa ke SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi 2.900 psi ke bar/MPa dan 12 US GPM ke L/min.</p>
  <h4>Poin bahasan</h4><p>1 bar = 14,50 psi; 1 US GPM = 3,785 L/min.</p>
  <h4>Definisi &amp; notasi</h4><p>p(bar) = psi / 14,50; Q(L/min) = GPM * 3,785.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bagi 2.900 dengan 14,50. Langkah 2: kalikan 12 dengan 3,785.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: 2.900 psi = 200 bar (20,0 MPa); 12 GPM = 45,4 L/min. Latihan mandiri: konversi 1.450 psi ke bar (kunci: 100 bar).</p>
  <h4>Batas Cakupan</h4><p>Konversi standar industri.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 2. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan psi dengan 14,5 alih-alih membaginya.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Dongkrak Hidrolik Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya angkat dan rasio jarak langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan F_2 dan langkah piston besar s_2.</p>
  <h4>Poin bahasan</h4><p>d_1 = 20 mm, d_2 = 80 mm, F_1 = 250 N, s_1 = 160 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>A_2/A_1 = (80/20)^2 = 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kuadratkan rasio diameter. Langkah 2: kalikan F_1 dengan 16 dan bagi s_1 dengan 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_2 = 4.000 N; s_2 = 10 mm. Latihan mandiri: cek apakah kerja W_1 = W_2 (kunci: ya, 250*0,16 = 40 J dan 4.000*0,01 = 40 J).</p>
  <h4>Batas Cakupan</h4><p>Ideal tanpa rugi gesek.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.A-3.B. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menulis gaya angkat 1.000 N karena hanya memakai rasio diameter 4.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Penguat Tekanan Udara-Oli (Intensifier)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tekanan oli keluar dari penggerak pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan p_2 bila p_1 = 6 bar, D_1 = 120 mm, D_2 = 30 mm.</p>
  <h4>Poin bahasan</h4><p>Rasio luas = (120/30)^2 = 16.</p>
  <h4>Definisi &amp; notasi</h4><p>p_2 = p_1 * 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung kuadrat rasio diameter. Langkah 2: kalikan dengan p_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: p_2 = 96 bar. Latihan mandiri: berapa diameter D_2 agar mendapat 150 bar dari 6 bar dan D_1 = 120 mm (kunci: 24 mm).</p>
  <h4>Batas Cakupan</h4><p>Tekanan gauge ideal.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.E. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan akar kuadrat dari rasio tekanan secara terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Tekanan Hidrostatis Kolom Oli</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tekanan statik di dasar tangki oli tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan p = rho g h dalam bar.</p>
  <h4>Poin bahasan</h4><p>rho = 870 kg/m^3, g = 9,81 m/s^2, h = 4,0 m.</p>
  <h4>Definisi &amp; notasi</h4><p>p(Pa) = 870 * 9,81 * 4,0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung dalam Pa. Langkah 2: bagi 10^5 untuk bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: p = 34.139 Pa = 0,341 bar. Latihan mandiri: berapa tinggi kolom air untuk tekanan serupa (kunci: ~3,48 m).</p>
  <h4>Batas Cakupan</h4><p>Fluida diam.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3.D. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan 1.000 alih-alih membagi 100.000 saat mengubah Pa ke bar.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Tekanan Absolut pada Hukum Boyle</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume udara bebas untuk tabung pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan p_1 V_1 = p_2 V_2 dengan p_abs.</p>
  <h4>Poin bahasan</h4><p>Tabung 100 L pada 6 bar g (~7,013 bar a), p_atm = 1,013 bar a.</p>
  <h4>Definisi &amp; notasi</h4><p>V_bebas = 100 * 7,013 / 1,013.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah tekanan ke absolut. Langkah 2: hitung rasio tekanan dikali volume.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: V_bebas = 692,3 L udara bebas. Latihan mandiri: jika tekanan naik menjadi 8 bar g (9,013 bar a), berapa udara bebasnya (kunci: ~890 L).</p>
  <h4>Batas Cakupan</h4><p>Kompresi isotermal ideal.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 9.A. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan p = 6 bar langsung tanpa menambah tekanan atmosfer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bank Soal Terbimbing: Silinder, Debit, dan Daya</h2></summary>
<p><strong>Catatan:</strong> Latihan terintegrasi ukuran silinder, kecepatan, daya hidraulik, dan motor.</p>
  <details>
  <summary><h3>A. Soal 1: Gaya Maju dan Mundur Silinder Kerja Ganda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung F_ext dan F_ret dengan efisiensi mekanis 0,90.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan gaya aktual pada D = 100 mm, d = 50 mm, p = 150 bar.</p>
  <h4>Poin bahasan</h4><p>A_cap = 78,54 cm^2; A_rod = 19,63 cm^2; A_ann = 58,90 cm^2.</p>
  <h4>Definisi &amp; notasi</h4><p>F_akt = 0,90 * 10 * p(bar) * A(cm^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung A_cap dan A_ann. Langkah 2: hitung gaya teoretis lalu kalikan 0,90.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: F_ext = 106,0 kN; F_ret = 79,5 kN. Latihan mandiri: berapa F_ext teoretis tanpa rugi gesek (kunci: 117,8 kN).</p>
  <h4>Batas Cakupan</h4><p>Silinder kerja ganda standar.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 4.A. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor efisiensi 0,90 atau lupa mengurangi luas batang pada arah mundur.</p>
  </details>
  <details>
  <summary><h3>B. Soal 2: Pemilihan Bore Minimum untuk Beban 35 kN</h3></summary>
  <p><strong>Catatan:</strong> Menentukan diameter silinder katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung D_min pada p = 120 bar dan eta_m = 0,90.</p>
  <h4>Poin bahasan</h4><p>A_req = 35.000 / (12e6 * 0,90) = 0,00324 m^2 (32,4 cm^2).</p>
  <h4>Definisi &amp; notasi</h4><p>D_min = sqrt(4 * A_req / pi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung luas minimum. Langkah 2: tarik akar diameter lalu bulatkan ke ukuran standar katalog (mis. 63, 80, 100 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: D_min = 64,2 mm -> pilih bore standar 80 mm (jangan 63 mm). Latihan mandiri: berapa tekanan kerja aktual dengan bore 80 mm untuk mendorong 35 kN (eta=0,9) (kunci: ~77,4 bar).</p>
  <h4>Batas Cakupan</h4><p>Ukuran standar ISO.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 4.B. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memilih bore 63 mm yang terlalu kecil dari batas 64,2 mm.</p>
  </details>
  <details>
  <summary><h3>C. Soal 3: Kecepatan Maju/Mundur dan Debit Balik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dinamika aliran silinder berbatang tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan v_ext, v_ret, dan Q_out saat mundur.</p>
  <h4>Poin bahasan</h4><p>Q = 30 L/min (0,0005 m^3/s), D = 100 mm, d = 50 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>v = Q / A; Q_out = Q * (A_cap / A_ann).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bagi Q dengan A_cap (0,007854 m^2) dan A_ann (0,005890 m^2). Langkah 2: hitung rasio debit balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: v_ext = 63,7 mm/s; v_ret = 84,9 mm/s; Q_out balik = 40,0 L/min. Latihan mandiri: berapa detik maju untuk langkah 500 mm (kunci: 7,85 detik).</p>
  <h4>Batas Cakupan</h4><p>Aliran ideal tanpa bocor.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 5.A dan 5.C. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap debit balik keluar sama dengan debit pompa 30 L/min.</p>
  </details>
  <details>
  <summary><h3>D. Soal 4: Daya Hidraulik dan Pemilihan Motor Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan daya motor IEC dari data pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung P_h, P_motor, dan panas buangan pada eta_v = 0,90, eta_m = 0,85.</p>
  <h4>Poin bahasan</h4><p>p = 180 bar, Q = 20 L/min.</p>
  <h4>Definisi &amp; notasi</h4><p>P_h = p Q / 600; eta_t = eta_v * eta_m = 0,765.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung P_h = 6,0 kW. Langkah 2: bagi dengan 0,765. Langkah 3: pilih rating IEC di atas hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: P_motor = 7,84 kW -> pilih motor standar 11 kW; rugi panas ~1,84 kW. Latihan mandiri: mengapa motor 7,5 kW tidak boleh dipilih (kunci: beban melampaui kapasitas nominalnya).</p>
  <h4>Batas Cakupan</h4><p>Rating kontinu S1.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 6.A-6.E. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan turun ke 7,5 kW karena dianggap 'cukup dekat'.</p>
  </details>
  <details>
  <summary><h3>E. Soal 5: Ukuran Minimum Diameter Dalam Pipa Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ID pipa agar kecepatan oli <= 5 m/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ID_min untuk Q = 45 L/min (0,00075 m^3/s).</p>
  <h4>Poin bahasan</h4><p>A_min = Q / 5,0 = 0,00015 m^2.</p>
  <h4>Definisi &amp; notasi</h4><p>ID_min = sqrt(4 * A_min / pi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ubah Q ke m^3/s. Langkah 2: bagi dengan kecepatan izin 5 m/s. Langkah 3: hitung diameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawab: ID_min = 13,8 mm (pilih pipa standar dengan ID >= 14 mm). Latihan mandiri: berapa ID minimum jika itu adalah jalur isap dengan batas 1,0 m/s (kunci: 30,9 mm).</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis kecepatan.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 5.D. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai ukuran ID yang sama untuk jalur isap dan tekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Awal Perbandingan Biaya Sistem Hidrolik vs. Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi pertimbangan praktis pemilihan teknologi bagi proyek otomasi.</p>
  <details>
  <summary><h3>A. Investasi Awal vs. Biaya Energi Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hidrolik lebih hemat listrik pada gaya kontinu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan daya listrik yang dibutuhkan untuk gaya sedang-berat.</p>
  <h4>Poin bahasan</h4><p>Kompresor udara menghasilkan banyak panas buangan sehingga efisiensi total rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>P_hid = P_kerja / 0,75; P_pneu sering jauh lebih boros untuk gaya besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung biaya listrik tahunan dari jam kerja dan tarif kWh. Langkah 2: bandingkan terhadap biaya investasi unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk gaya dorong 20 kN berulang, unit hidrolik kompak hanya butuh ~3 kW dibanding kompresor udara besar > 10 kW. Latihan: kondisi apa yang membuat pneumatik justru lebih ekonomis (kunci: banyak aktuator kecil ringan cepat dalam satu jaringan pabrik).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan kualitatif-kuantitatif dasar.</p>
  <h4>Keterkaitan</h4><p>Membantu keputusan desain awal. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memilih teknologi hanya dari harga silinder tunggal tanpa menghitung biaya unit kompresor atau pompa.</p>
  </details>
  <details>
  <summary><h3>B. Pertimbangan Perawatan dan Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan risiko bocor oli vs bocor udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak lingkungan, kebersihan produk, dan kemudahan perbaikan.</p>
  <h4>Poin bahasan</h4><p>Hidrolik: butuh kelola oli, filter, seal. Pneumatik: bersih namun rawan bocor tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi kondisi ruang kerja (bersih/kotor/panas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek risiko kebakaran atau kontaminasi pangan. Langkah 2: pilih opsi paling aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: industri farmasi lebih memilih pneumatik bersih atau aktuator listrik dibanding oli hidrolik. Latihan: sebutkan satu keunggulan perawatan sistem pneumatik (kunci: tidak perlu mengelola pengurasan oli bekas atau tumpahan lantai).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi praktis.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan ISO 4413 dan 4414. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketersediaan udara kering bersih saat merancang sistem pneumatik baru.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Lingkungan Suhu Tinggi dan Percikan Api</h3></summary>
  <p><strong>Catatan:</strong> Menangani risiko kebakaran oli mineral di dekat tungku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan opsi fluida tahan api atau udara bertekanan.</p>
  <h4>Poin bahasan</h4><p>Oli mineral biasa mudah menyala bila menyemprot ke permukaan > 300 degC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih fluida tahan api (HFC/HFD) atau pneumatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi sumber api terbuka di sekitar mesin. Langkah 2: pastikan keamanan fluida kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mekanisme pintu tungku peleburan memakai fluida tahan api atau pneumatik, bukan oli mineral standar. Latihan: mengapa kebocoran kabut oli di dekat tungku sangat berbahaya (kunci: kabut bertekanan mudah terbakar seketika menjadi semburan api).</p>
  <h4>Batas Cakupan</h4><p>Pengantar keamanan desain.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan ISO 4413. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Memasang selang oli mineral tepat di samping pipa uap panas tanpa pelindung.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi Hibrida Hidro-Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kecepatan udara dengan kekakuan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep silinder udara-oli untuk gerak potong halus.</p>
  <h4>Poin bahasan</h4><p>Udara mendorong cepat; oli terkunci katup aliran memberi umpan halus tanpa lompatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi ekonomis untuk beban menengah tanpa unit pompa listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: kenali kebutuhan gerak cepat mendekat lalu melambat kaku saat menyentuh benda. Langkah 2: terapkan sistem penguat atau kontrol oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin bor meja otomatis sering memakai dorongan udara yang diredam sirkuit oli tertutup agar mata bor tidak melonjak saat tembus. Latihan: apa kelemahan pneumatik murni yang diatasi oleh bagian oli ini (kunci: gerak patah-patah / stick-slip akibat kompresibilitas udara).</p>
  <h4>Batas Cakupan</h4><p>Konsep hibrida singkat.</p>
  <h4>Keterkaitan</h4><p>Wawasan aplikasi lanjutan. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem hibrida tidak memerlukan pemeriksaan kebocoran seal antara sisi udara dan oli.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Teknologi Aktuasi</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab evaluasi teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks keputusan 4 kriteria: gaya, kecepatan, presisi, kebersihan.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu teknologi unggul mutlak di semua kondisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: beri bobot keempat kriteria sesuai proyek. Langkah 2: pilih teknologi paling seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem presisi bersih berdaya kecil dapat beralih ke servo listrik; daya raksasa selalu hidrolik. Latihan: sebutkan satu keunggulan terkuat daya fluida hidrolik (kunci: kepadatan gaya sangat tinggi).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 14.</p>
  <h4>Keterkaitan</h4><p>Transisi ke pengenalan kontrol & aliran dasar. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memilih sistem hanya berdasarkan harga beli awal tanpa menghitung biaya operasional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Memahami Rangkaian Dasar: Kecepatan dan Pengaturan Tekanan</h2></summary>
<p><strong>Catatan:</strong> Memberi gambaran intuitif tentang cara kerja katup pembatas tekanan dan aliran.</p>
  <details>
  <summary><h3>A. Fungsi Katup Pembatas Tekanan (Pressure Relief Valve)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pegas yang menjaga batas aman sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel tekanan cracking dan full-flow secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Dipasang paralel di jalur keluar pompa; mulai membuka pada tekanan setelan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelan umum: 10-15% di atas tekanan kerja maksimum beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur tekanan kerja aktual saat beban penuh. Langkah 2: tambahkan margin 10-15% untuk setelan katup relief.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika beban kerja maksimum membutuhkan 140 bar, setel katup relief di sekitar 155-160 bar agar tidak sering bocor panas saat kerja normal. Latihan: apa akibatnya bila katup relief disetel terlalu rendah di bawah tekanan beban (kunci: beban tidak terangkat karena seluruh oli terbuang ke tangki).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail katup ada di buku komponen berikutnya.</p>
  <h4>Keterkaitan</h4><p>Kaitan langsung dengan ISO 4413. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Menyetel katup relief terlalu tinggi untuk 'memaksa' silinder kecil mengangkat beban berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Pengaturan Kecepatan Meter-In vs. Meter-Out</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara katup cekik (throttle) mengatur debit masuk atau keluar silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih meter-out untuk menahan beban yang cenderung menarik maju (overrunning).</p>
  <h4>Poin bahasan</h4><p>Meter-in: mengontrol oli masuk. Meter-out: mengontrol oli keluar (lebih kaku).</p>
  <h4>Definisi &amp; notasi</h4><p>Katup cek paralel memungkinkan aliran balik cepat satu arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: identifikasi apakah beban selalu melawan (resistive) atau bisa menarik maju (mis. turun akibat gravitasi). Langkah 2: pilih meter-out bila ada beban menarik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pahat bor yang menembus pelat akan melonjak jika memakai meter-in, namun tetap terkendali halus dengan meter-out. Latihan: mengapa meter-out lebih stabil pada beban vertikal turun (kunci: menciptakan bantalan tekanan balik penahan).</p>
  <h4>Batas Cakupan</h4><p>Pengantar prinsip kendali aliran.</p>
  <h4>Keterkaitan</h4><p>Dasar rangkaian lanjutan di buku berikutnya. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai meter-in untuk menurunkan beban berat vertikal sehingga beban jatuh bebas tak terkendali.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Posisi Tengah Katup 4/3 (Tandem vs. Closed Center)</h3></summary>
  <p><strong>Catatan:</strong> Memahami apa yang dilakukan pompa saat aktuator sedang berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sirkulasi ringan ke tangki (tandem/open) dari penahanan penuh (closed).</p>
  <h4>Poin bahasan</h4><p>Tandem: hemat daya dan panas saat pompa tetap jalan. Closed: menahan tekanan akumulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tandem, port P terhubung T (oli bebas balik ke tangki bertekanan rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek jenis pompa yang digunakan (tetap vs variabel). Langkah 2: untuk pompa tetap tunggal, pilih pusat tandem atau open center agar tidak memanaskan oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai katup pusat tertutup dengan pompa tetap memaksa seluruh debit melompati katup relief saat diam sehingga oli cepat mendidih! Latihan: mengapa katup pusat tandem cocok untuk pompa tetap (kunci: membiarkan oli bersirkulasi kembali ke tangki hampir tanpa tekanan saat diam).</p>
  <h4>Batas Cakupan</h4><p>Pengantar fungsi; detail lengkap di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Pencegahan panas berlebih sejak desain dasar. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup 4/3 closed-center pada pompa roda gigi tetap tanpa katup unloading.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Pengaruh Rugi Tekanan Katup pada Daya</h3></summary>
  <p><strong>Catatan:</strong> Melihat energi terbuang saat mencekik debit besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung P_rugi = delta_p * Q / 600.</p>
  <h4>Poin bahasan</h4><p>delta_p = beda tekanan di antara sisi masuk dan keluar katup cekik.</p>
  <h4>Definisi &amp; notasi</h4><p>P_rugi (kW) = delta_p(bar) * Q(L/min) / 600.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ukur selisih tekanan melintasi katup pengatur aliran. Langkah 2: kalikan dengan debit yang tercekik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencekik 20 L/min dengan penurunan tekanan 45 bar menghasilkan panas lokal 1,5 kW langsung di dalam oli. Latihan: berapa panas jika delta_p turun menjadi 15 bar (kunci: 0,5 kW).</p>
  <h4>Batas Cakupan</h4><p>Kaitan langsung dengan Bab 6.C.</p>
  <h4>Keterkaitan</h4><p>Kesadaran efisiensi rangkaian. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panas dari penurunan tekanan katup pengatur saat menghitung ukuran pendingin.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jembatan ke Buku Komponen (Buku 02 & 03)</h3></summary>
  <p><strong>Catatan:</strong> Menutup pengenalan rangkaian dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui peta belajar lanjutan seri Hidrolik & Pneumatik.</p>
  <h4>Poin bahasan</h4><p>Buku 01: prinsip & Pascal. Buku 02: simbol ISO 1219 & skema. Buku 03+: pompa & komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan paham F = pA, Q = vA, P = pQ/600, dan relief paralel. Langkah 2: lanjutkan ke Buku 02.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fondasi kuat di Buku 01 membuat pembacaan skema rumit 20 katup menjadi logis dan mudah ditelusuri. Latihan: di buku mana pompa dibahas mendalam (kunci: Buku 03).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 15.</p>
  <h4>Keterkaitan</h4><p>Arah estafet seri daya fluida. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan desain skema besar tanpa memahami fungsi dasar katup relief dan meter-out.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Troubleshooting Awal Sistem Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Menerapkan hukum Pascal dan kontinuitas untuk melacak gangguan dasar di lapangan.</p>
  <details>
  <summary><h3>A. Aktuator Bergerak Lambat meski Tekanan Normal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Q = v A untuk menyimpulkan sumber masalah adalah debit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bukaan katup aliran, filter, atau keausan pompa.</p>
  <h4>Poin bahasan</h4><p>Tekanan cukup berarti beban terangkat, namun aliran berkurang.</p>
  <h4>Definisi &amp; notasi</h4><p>v turun -> Q turun -> cek penyempitan atau kebocoran internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa setelan katup pengatur aliran. Langkah 2: cek indikator sumbatan filter. Langkah 3: ukur waktu siklus vs spesifikasi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder maju dua kali lebih lambat dari normal pada tekanan penuh sering disebabkan katup throttle terputar sebagian tertutup. Latihan: bila tekanan penuh tetapi kecepatan turun, besaran mana yang bermasalah (kunci: debit Q).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis dasar tingkat prinsip.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 5. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan katup relief untuk mempercepat gerak silinder yang lambat.</p>
  </details>
  <details>
  <summary><h3>B. Aktuator Tidak Mampu Mengangkat Beban (Tekanan Rendah)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan F = p A untuk mendiagnosis kurangnya tekanan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan beban terlalu berat dari bocornya katup relief atau seal piston.</p>
  <h4>Poin bahasan</h4><p>p tidak mencapai nilai kebutuhan F / A.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa manometer saat beban ditahan penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: bandingkan beban aktual dengan F = p A maksimum sistem. Langkah 2: periksa apakah oli terdengar mendesis melewati relief valve atau seal piston dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika seal piston silinder bocor parah, oli berpindah langsung ke sisi buang tanpa membangun tekanan penuh. Latihan: apa fungsi utama manometer saat melacak masalah tidak kuat angkat (kunci: membuktikan apakah tekanan mencapai setelan relief atau tidak).</p>
  <h4>Batas Cakupan</h4><p>Langkah logis tanpa membongkar acak.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 3 dan 4. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembacaan manometer lalu langsung mengganti silinder atau pompa.</p>
  </details>
  <details>
  <summary><h3>C. Gerak Silinder Terpatah-Patah (Jerky / Spongy)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali masuknya udara pada sistem hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak kompresibilitas udara terperangkap pada kekakuan gerak.</p>
  <h4>Poin bahasan</h4><p>Udara menyebabkan efek pegas dan getaran awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan pembuangan udara (bleeding) dari titik tertinggi silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa level oli dan kebocoran pipa isap. Langkah 2: jalankan siklus maju-mundur lambat untuk mengeluarkan udara terjebak ke tangki. Langkah 3: pastikan oli tidak berbusa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah perbaikan selang silinder, gerakan terasa membal seperti pegas hingga seluruh udara dikeluarkan lewat port tertinggi. Latihan: mengapa sedikit udara langsung membuat sistem hidrolik terasa lembek (kunci: udara jauh lebih mudah dimampatkan dibanding oli).</p>
  <h4>Batas Cakupan</h4><p>Gejala klasik pasca-servis.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan Bab 1.B dan 7. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memaksa beban berat pada silinder baru dipasang sebelum melakukan bleeding udara.</p>
  </details>
  <details>
  <summary><h3>D. Oli Cepat Panas pada Sistem Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus P_panas = delta_p * Q / 600.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi sumber penurunan tekanan tak berguna (relief, filter mampet).</p>
  <h4>Poin bahasan</h4><p>Raba perbedaan suhu dengan termometer IR (hati-hati luka bakar!).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen yang paling panas biasanya lokasi kebocoran internal atau penyempitan terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek level oli dan kebersihan sirip pendingin. Langkah 2: ukur suhu di sekitar katup relief dan katup pengarah saat diam. Langkah 3: perbaiki kebocoran internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup relief yang bocor halus saat diam akan terasa jauh lebih panas daripada pipa lain di sekitarnya. Latihan: mengapa mengukur beda suhu di kedua sisi katup membantu menemukan kebocoran dalam (kunci: energi tekanan yang hilang langsung menjadi panas di titik bocor).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis termal dasar.</p>
  <h4>Keterkaitan</h4><p>Kaitan dengan Bab 6.C. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Menambah kipas pendingin besar tanpa memperbaiki katup relief yang terus bocor.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Alur Cek Cepat 4 Gejala</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tabel cepat lambat, lemah, membal, dan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan setiap gejala langsung ke besaran fisika (Q, p, udara, delta_p).</p>
  <h4>Poin bahasan</h4><p>Lambat -> Q. Lemah -> p. Membal -> udara. Panas -> delta_p * Q.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: amati gejala utama. Langkah 2: kaitkan ke besaran fisika terkait. Langkah 3: uji secara terukur sebelum membongkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat hukum sederhana dari Buku 01 sudah cukup untuk memandu diagnosis mayoritas gangguan hidrolik dasar. Latihan: gejala apa yang muncul bila udara masuk ke jalur hidrolik (kunci: gerak membal/terpatah-patah).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Transisi ke pengenalan industri & pemeliharaan dasar Bab 17. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membongkar pompa terlebih dulu saat masalah sebenarnya hanyalah katup aliran tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemilihan Awal Ukuran Komponen di Katalog Pabrikan</h2></summary>
<p><strong>Catatan:</strong> Membaca angka kunci di brosur silinder, pompa, dan katup secara cerdas.</p>
  <details>
  <summary><h3>A. Membaca Spesifikasi Dasar Silinder Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kode bore, rod, stroke, dan tekanan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih silinder yang tepat dari tabel ukuran katalog ISO.</p>
  <h4>Poin bahasan</h4><p>Format umum: D x d - S (mis. 80/45 - 400 mm), tekanan kerja 160 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa rasio area A_cap / A_ann dan gaya tarik maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cocokkan D_min hasil hitungan. Langkah 2: pilih diameter batang yang cukup kaku. Langkah 3: pastikan rating tekanan >= p_relief.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: silinder 80/45-400 mm memiliki bore 80 mm, batang 45 mm, dan panjang langkah 400 mm. Latihan: mengapa dua silinder dengan bore sama tetapi diameter batang berbeda memiliki gaya tarik berbeda (kunci: luas annulus berkurang saat batang lebih tebal).</p>
  <h4>Batas Cakupan</h4><p>Bukan pembahasan rinci perhitungan tekuk Euler batang.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke buku katalog komponen. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memesan silinder hanya dengan menyebutkan bore dan langkah tanpa rating tekanan dan jenis pemasangan.</p>
  </details>
  <details>
  <summary><h3>B. Membaca Spesifikasi Dasar Pompa (cc/rev dan Rating)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kapasitas perpindahan pompa ke debit Q dan RPM motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Q = V_d * n / 1.000 (L/min).</p>
  <h4>Poin bahasan</h4><p>V_d = displacement dalam cm^3/rev (cc/rev); n = RPM motor (lazim 1.450 rpm untuk 50 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>Q_teoretis (L/min) = [V_d (cc/rev) * n (rpm)] / 1.000; Q_aktual = Q_teoretis * eta_v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ketahui RPM motor penggerak. Langkah 2: hitung V_d = (Q * 1.000) / (n * eta_v). Langkah 3: pilih kode cc/rev standar di katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 20 cc/rev diputar motor 1.450 rpm dengan eta_v = 0,90 menghasilkan Q_aktual = (20 * 1.450 / 1.000) * 0,90 = 26,1 L/min. Latihan: berapa cc/rev teoretis untuk 30 L/min pada 1.500 rpm (kunci: 20 cc/rev).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan dasar; detail pompa ada di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Keterampilan wajib saat memesan pompa. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu pompa cc/rev selalu menghasilkan debit tetap tanpa melihat RPM motor penggeraknya.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Ukuran Katup (NG6/NG10) dan Kapasitas Debit</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan ukuran nominal port katup dengan debit Q maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pemilihan katup terlalu kecil yang memicu penurunan tekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>CETOP 3 (NG6) lazim hingga ~40-60 L/min; CETOP 5 (NG10) hingga ~100-120 L/min.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu cek grafik delta_p vs Q di lembar katalog katup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: ambil debit balik puncak Q_out (Bab 5.C). Langkah 2: pilih ukuran NG yang memberi rugi delta_p rendah (< 5-10 bar). Langkah 3: periksa batas tekanan maksimum katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: debit balik 55 L/min melewati katup kecil NG6 bisa memicu rugi tekanan tinggi dan panas; lebih aman naik ke NG10. Latihan: debit mana yang wajib dipakai saat mengecek ukuran katup pengarah: debit masuk atau debit balik puncak (kunci: debit balik puncak yang lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Pengantar katalog standar.</p>
  <h4>Keterkaitan</h4><p>Mencegah rugi tekanan berlebih. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran katup hanya dari kesamaan ukuran ulir pipa.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Ukuran Dasar Tangki Oli (Reservoir)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan praktis 3 sampai 5 kali debit pompa per menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas tangki agar oli cukup waktu mendingin dan melepas udara.</p>
  <h4>Poin bahasan</h4><p>V_tangki ~ (3 hingga 5) * Q(L/min).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: pompa 24 L/min -> tangki sekitar 75-120 L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung 3 * Q sebagai batas minimum. Langkah 2: perbesar ke 5 * Q bila sistem bekerja berat kontinu di ruang panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa 30 L/min membutuhkan tangki kerja 90-150 L untuk memberi waktu tinggal oli ~3-5 menit guna pelepasan gelembung udara. Latihan: mengapa tangki terlalu kecil memicu foaming dan panas berlebih (kunci: oli terlalu cepat berputar balik tanpa sempat melepas udara dan panas).</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis sistem hidrolik industri stasioner.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan awal unit daya. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Membuat tangki hanya seukuran volume langkah silinder sehingga oli terus mendidih.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Spesifikasi Unit Daya Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua pilihan awal dalam satu tabel pembelian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum D/d/S silinder, cc/rev pompa, kW motor, ukuran NG katup, dan liter tangki.</p>
  <h4>Poin bahasan</h4><p>Satu lembar spesifikasi lengkap untuk penawaran vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa konsistensi seluruh angka dan rating tekanan. Langkah 2: cantumkan jenis oli (ISO VG 46) dan syarat kebersihan (18/16/13).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi lengkap memudahkan vendor memberi harga akurat tanpa revisi berulang. Latihan: berapa kapasitas tangki awal untuk pompa 20 L/min (kunci: 60-100 L).</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 17.</p>
  <h4>Keterkaitan</h4><p>Transisi ke studi kasus terpadu Bab 18. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memesan komponen tanpa memeriksa kesesuaian tekanan maksimum dan ukuran tangki.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Perancangan Dasar Mesin Press Hidrolik 10 Ton</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh materi Buku 01 dari kebutuhan gaya hingga ukuran komponen dan motor.</p>
  <details>
  <summary><h3>A. Spesifikasi Beban dan Penentuan Diameter Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan target gaya 10 ton (~100 kN) pada tekanan kerja 160 bar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bore minimum dan memilih ukuran standar ISO.</p>
  <h4>Poin bahasan</h4><p>F = 100 kN, p_kerja = 160 bar (16 MPa), eta_m = 0,90, panjang langkah 300 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>A_req = 100.000 / (16e6 * 0,90) = 0,00694 m^2 (69,4 cm^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung D_min = sqrt(4 * 69,4 / pi) = 94,0 mm. Langkah 2: bulatkan ke atas ke bore standar 100 mm. Langkah 3: pilih batang standar d = 50 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil tahap 1: silinder terpilih 100/50-300 mm (A_cap = 78,54 cm^2, A_ann = 58,90 cm^2). Tekanan kerja aktual untuk 100 kN turun menjadi 141,5 bar! Latihan: mengapa bore 100 mm lebih aman daripada 90 mm (kunci: tekanan aktual di bawah 160 bar memberi margin aman).</p>
  <h4>Batas Cakupan</h4><p>Data terpadu lengkap.</p>
  <h4>Keterkaitan</h4><p>Tahap 1 studi kasus. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai p = 160 bar tanpa efisiensi mekanis sehingga memilih bore terlalu sempit.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Siklus, Debit Pompa, dan Kecepatan Mundur</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Q yang dibutuhkan untuk langkah maju 6 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan debit pompa, V_d (cc/rev), kecepatan mundur, dan debit balik.</p>
  <h4>Poin bahasan</h4><p>V_cap = 78,54 cm^2 * 30 cm = 2,356 L; t_maju = 6 s.</p>
  <h4>Definisi &amp; notasi</h4><p>Q = (2,356 / 6) * 60 = 23,56 L/min (~24 L/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung volume maju dalam liter. Langkah 2: tentukan Q pompa. Langkah 3: hitung kecepatan mundur dan debit balik Q_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil tahap 2: pada Q = 24 L/min, v_ext = 50,9 mm/s, v_ret = 67,9 mm/s (waktu mundur 4,4 s), dan debit balik puncak Q_out = 32,0 L/min. Pompa 18 cc/rev @ 1.450 rpm (eta_v 0,92) memberi tepat 24,0 L/min. Latihan: total waktu satu siklus penuh maju+mundur tanpa jeda (kunci: 10,4 detik).</p>
  <h4>Batas Cakupan</h4><p>Langkah maju dan mundur ideal.</p>
  <h4>Keterkaitan</h4><p>Tahap 2 studi kasus. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan debit balik 32 L/min saat memilih ukuran filter balik.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Daya Motor, Tangki, dan Ukuran Pipa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan kW motor listrik pada tekanan kerja puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan motor standar IEC, volume tangki, dan ID pipa tekan/isap.</p>
  <h4>Poin bahasan</h4><p>p_relief = 160 bar (~13% di atas 141,5 bar), Q = 24 L/min, eta_total = 0,80.</p>
  <h4>Definisi &amp; notasi</h4><p>P_h = 160 * 24 / 600 = 6,4 kW; P_motor = 6,4 / 0,80 = 8,0 kW.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: hitung daya puncak pada setelan relief. Langkah 2: pilih motor IEC di atas 8,0 kW (11 kW). Langkah 3: tetapkan tangki 3-5 * Q dan ID pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil tahap 3: pilih motor listrik 11 kW, tangki 100 L (4,2x Q), pipa tekan ID >= 12 mm (v ~3,5 m/s), dan pipa isap ID >= 25 mm (v ~0,8 m/s). Latihan: mengapa motor 11 kW jauh lebih aman dari 7,5 kW (kunci: tidak akan trip saat tekanan mencapai relief 160 bar).</p>
  <h4>Batas Cakupan</h4><p>Sistem stasioner industri.</p>
  <h4>Keterkaitan</h4><p>Tahap 3 studi kasus. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Memakai ukuran pipa sama untuk saluran isap dan saluran tekan.</p>
  </details>
  <details>
  <summary><h3>D. Spesifikasi Fluida, Kebersihan, dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi rancangan dengan syarat oli dan standar keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ISO VG 46, kode kebersihan 18/16/13, dan ketentuan ISO 4413.</p>
  <h4>Poin bahasan</h4><p>Oli hidrolik AW HM ISO VG 46; katup relief paralel; manometer 0-250 bar; penandaan LOTO.</p>
  <h4>Definisi &amp; notasi</h4><p>Rating selang dan fitting wajib >= 200 bar (> p_relief 160 bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pilih oli VG 46 untuk ruang kerja normal. Langkah 2: pastikan semua komponen tekan berating di atas 160 bar. Langkah 3: cantumkan prosedur buang tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil tahap 4: penggunaan oli VG 46 yang disaring hingga 18/16/13 menjaga umur pompa, sementara margin selang 250 bar mencegah pecah mendadak. Latihan: sebutkan dua standar keselamatan dasar yang dirujuk pengantar Buku 01 (kunci: ISO 4413:2010 untuk hidrolik dan ISO 4414:2010 untuk pneumatik).</p>
  <h4>Batas Cakupan</h4><p>Pengantar keselamatan saja (detail di Buku 12).</p>
  <h4>Keterkaitan</h4><p>Tahap 4 studi kasus. Sumber: ISO 4413:2010, Hydraulic fluid power - General rules and safety requirements for systems and their components.</p>
  <h4>Kesalahan umum</h4><p>Memasang manometer berbatas 160 bar tepat pada sistem yang tekanan relief-nya 160 bar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Desain Akhir dan Langkah Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus dan keseluruhan Buku 01.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh spesifikasi press 10 ton siap serah ke gambar skema Buku 02.</p>
  <h4>Poin bahasan</h4><p>Silinder 100/50-300; pompa 18 cc/rev; motor 11 kW; relief 160 bar; tangki 100 L; oli VG 46.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh perhitungan telah diverifikasi dari gaya, debit, hingga daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: periksa konsistensi ulang seluruh satuan. Langkah 2: serahkan spesifikasi dasar ini ke Buku 02 untuk menggambar skema lengkap ISO 1219.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil akhir: satu alur utuh mengubah kebutuhan 'press 10 ton, 6 detik' menjadi daftar spesifikasi komponen lengkap dan aman. Latihan: di buku mana detail komponen pompa dan katup akan dipelajari selanjutnya (kunci: Buku 02 untuk simbol/diagram dan Buku 03+ untuk pompa dan komponen).</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 01.</p>
  <h4>Keterkaitan</h4><p>Penutup studi kasus terpadu. Sumber: Esposito, A. (2014), Fluid Power with Applications, ed. ke-7, Bab 1-3.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli komponen sebelum memverifikasi konsistensi tekanan relief, daya motor, dan kapasitas tangki.</p>
  </details>
</details>
