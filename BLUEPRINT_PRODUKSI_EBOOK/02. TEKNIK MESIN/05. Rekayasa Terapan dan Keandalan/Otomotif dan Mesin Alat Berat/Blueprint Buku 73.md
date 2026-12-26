<h1>Blueprint Buku 73: Kendaraan Masa Kini: Sistem dan Arsitektur</h1>

<h2>Daftar Bab Buku 73</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membedah sistem dan arsitektur kendaraan bermotor masa kini dari sudut pandang rekayasa sistem: sasis (<em>chassis</em>), penggerak (<em>powertrain</em>: ICE, hibrida, EV), pengereman, kemudi, suspensi, kelistrikan dasar, klasifikasi kendaraan (penumpang, komersial, khusus), alur pengembangan produk kendaraan, pengantar regulasi dan homologasi, serta konteks pasar dan jalan raya Indonesia. Detail perancangan rem dibahas khusus di Buku 74; sistem kendali elektronik mendalam (<em>ECU/ABS/ESC</em> level algoritma) berada pada bidang 04 KELISTRIKAN.</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
  <li>Gillespie, T. D. (2021). <em>Fundamentals of Vehicle Dynamics</em> (ed. revisi, R-506). Warrendale, PA: SAE International. ISBN 978-1-4686-0176-3.</li>
  <li>Robert Bosch GmbH. (2022). <em>Automotive Handbook</em> (ed. ke-11). Hoboken, NJ: John Wiley & Sons. ISBN 978-1-119-91190-6.</li>
</ul>

<ol>
  <li>Bab 1: Peta Arsitektur Kendaraan Bermotor Modern (6 subbab)</li>
  <li>Bab 2: Klasifikasi Kendaraan, Dimensi, dan Distribusi Bobot (5 subbab)</li>
  <li>Bab 3: Sasis dan Struktur Bodi Kendaraan (5 subbab)</li>
  <li>Bab 4: Arsitektur Powertrain: ICE, Hibrida, dan Listrik (EV) (5 subbab)</li>
  <li>Bab 5: Drivetrain, Transmisi, dan Dinamika Traksi (5 subbab)</li>
  <li>Bab 6: Sistem Suspensi dan Kenyamanan Berkendara (5 subbab)</li>
  <li>Bab 7: Sistem Kemudi (Steering) dan Kestabilan Manuver (5 subbab)</li>
  <li>Bab 8: Pengantar Sistem Rem, Roda, dan Ban (5 subbab)</li>
  <li>Bab 9: Arsitektur Kelistrikan dan Jaringan Data Kendaraan (5 subbab)</li>
  <li>Bab 10: Manajemen Termal, Pendinginan, dan Aerodinamika (5 subbab)</li>
  <li>Bab 11: Keselamatan Pasif, Aktif, dan Pengantar ADAS (5 subbab)</li>
  <li>Bab 12: Alur Pengembangan Produk Kendaraan (V-Model) (5 subbab)</li>
  <li>Bab 13: Pengujian dan Validasi Kendaraan (Proving Ground) (5 subbab)</li>
  <li>Bab 14: Regulasi Teknis dan Homologasi Kendaraan (Pengantar) (5 subbab)</li>
  <li>Bab 15: Rantai Pasok, Manufaktur, dan Standar Mutu Otomotif (5 subbab)</li>
  <li>Bab 16: Kendaraan Komersial, Truk Berat, dan Mesin Alat Berat (5 subbab)</li>
  <li>Bab 17: Pasar Indonesia, Transisi Energi, dan Tantangan Lokal (5 subbab)</li>
  <li>Bab 18: Sintesis Arsitektur Kendaraan Masa Depan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Arsitektur Kendaraan Bermotor Modern</h2></summary>
<p><strong>Catatan:</strong> Bab 1 membedah peta arsitektur kendaraan bermotor modern dalam 6 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Kendaraan sebagai Sistem Rekayasa Terintegrasi</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.A memeriksa memandang mobil, truk, dan bus sebagai satu kesatuan subsistem yang saling bertukar gaya, energi, dan sinyal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memandang mobil, truk, dan bus sebagai satu kesatuan subsistem yang saling bertukar gaya, energi, dan sinyal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Enam subsistem fisik utama: <em>body/chassis</em>, <em>powertrain</em>, <em>drivetrain</em>, <em>suspension</em>, <em>steering</em>, dan <em>braking</em>.</li>
  <li>Lapisan pendukung: kelistrikan tegangan rendah (<code>12 V</code>/<code>24 V</code>), jaringan data (<em>CAN</em>), dan manajemen termal.</li>
  <li>Satu perubahan kecil (mis. ukuran ban lebih besar) memengaruhi torsi roda, akurasi <em>speedometer</em>, dan jarak rem.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip interaksi sistem: ubahan pada satu parameter memicu penyesuaian berantai pada minimal <code>2–3</code> subsistem lain.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Petakan masukan energi dan gaya luar pada kendaraan. (2) Identifikasi antarmuka antar subsistem. (3) Uji dampak perubahan secara menyeluruh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mengganti diameter roda dari <code>630 mm</code> ke <code>693 mm</code> (<code>+10%</code>) menurunkan putaran roda per kilometer sebesar <code>~9,1%</code> (<code>1 - 1/1,1</code>) dan memperbesar beban torsi pada <em>drivetrain</em> serta kaliper rem. Latihan: Jika kecepatan sebenarnya <code>100 km/jam</code> namun <em>speedometer</em> belum dikalibrasi ulang, berapa angka terbaca di dasbor? Jawaban: sekitar <code>90,9 km/jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran makro keterkaitan subsistem kendaraan (rincian tiap subsistem dibahas di Bab 3–9).</p>

<h4>Keterkaitan</h4>
<p>Membuka rangkaian Buku 73 dan mengarah ke Subbab 1.B. Merujuk Bosch (2022) bagian Vehicle Systems dan Gillespie (2021) Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Mempelajari mesin, rem, dan suspensi secara terpisah seolah tidak saling memengaruhi.</p>

</details>

<details>
<summary><h3>B. Evolusi Arsitektur: Murni Mekanis ke Software-Defined Vehicle</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.B memeriksa menjelaskan pergeseran bertahap kendaraan dari tuas mekanis murni menuju sistem <em>mechatronic</em> dan perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pergeseran bertahap kendaraan dari tuas mekanis murni menuju sistem <em>mechatronic</em> dan perangkat lunak.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Era mekanis: kabel gas, kemudi tanpa bantuan, rem tromol tanpa kontrol elektronik.</li>
  <li>Era <em>mechatronic</em>: injeksi bahan bakar elektronik, <em>ABS/ESC</em>, <em>EPS</em> (<em>electric power steering</em>).</li>
  <li>Era <em>EV & Software-Defined</em>: motor listrik terintegrasi, arsitektur kelistrikan terpusat, dan pembaruan fitur berbasis perangkat lunak.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dampak keandalan: kompleksitas mekanis (<em>ICE</em>) berkurang pada <em>EV</em>, namun kompleksitas termal baterai dan perangkat lunak meningkat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bedakan komponen fisik tetap (<em>hardware</em>) dari logika kendali (<em>firmware</em>). (2) Pahami alur sensor -> <em>ECU</em> -> aktuator. (3) Jaga disiplin keamanan siber dan keselamatan fungsional.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil <em>ICE</em> konvensional dapat memiliki <code>~2.000</code> komponen bergerak di dalam <em>powertrain</em>, sedangkan penggerak <em>EV</em> murni hanya sekitar <code>20–30</code> komponen bergerak utama. Latihan: Berapa kira-kira rasio komponen bergerak <em>ICE</em> dibanding <em>EV</em> (<code>25</code> komponen)? Jawaban: <code>2.000 / 25 = 80×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Lintasan evolusi arsitektur kendaraan dari mekanis ke elektronik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A dan menyiapkan dasar menuju Subbab 1.C. Merujuk Bosch (2022) bagian Automotive Electronics & Electromobility.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kendaraan listrik sekadar mobil bensin yang tangki bahan bakarnya diganti baterai.</p>

</details>

<details>
<summary><h3>C. Koordinat Kendaraan dan Bahasa Dasar Gaya Dinamik (ISO 8855)</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.C memeriksa menetapkan sumbu acuan standar agar arah gerak, gaya, dan momen selalu dibaca secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan sumbu acuan standar agar arah gerak, gaya, dan momen selalu dibaca secara konsisten.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sumbu <code>X</code> (<em>longitudinal</em>): maju-mundur (akselerasi dan pengereman).</li>
  <li>Sumbu <code>Y</code> (<em>lateral</em>): kiri-kanan (menikung dan gaya sentrifugal).</li>
  <li>Sumbu <code>Z</code> (<em>vertical</em>): atas-bawah (kenyamanan suspensi dan beban roda).</li>
  <li>Tiga rotasi: <em>roll</em> (mengitari <code>X</code>), <em>pitch</em> (mengitari <code>Y</code>), dan <em>yaw</em> (mengitari <code>Z</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Titik berat (<em>CG/Center of Gravity</em>): posisi tinggi $h$ terhadap jarak sumbu roda $L$ menentukan perpindahan beban saat mengerem dan menikung.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gambarkan diagram benda bebas pada pusat massa (<em>CG</em>). (2) Nyatakan arah positif sumbu sebelum menghitung gaya. (3) Hubungkan momen <em>pitch</em> ke pengereman dan <em>roll</em> ke menikung.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kendaraan bermassa <code>1.500 kg</code> dengan tinggi <em>CG</em> <code>0,55 m</code> dan jarak sumbu roda <code>2,75 m</code> mengalami deselerasi <code>6 m/s²</code>. Perpindahan beban ke roda depan adalah <code>ΔW = (1.500 × 6 × 0,55) / 2,75 = 1.800 N</code>. Latihan: Berapa persen dari berat total (<code>W = 1.500 × 9,81 = 14.715 N</code>)? Jawaban: <code>1.800 / 14.715 = 12,2%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Standar sistem sumbu dan notasi dasar dinamika kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.B dan menyiapkan dasar menuju Subbab 1.D. Merujuk Gillespie (2021) Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Menukar istilah <em>roll</em> (miring samping) dengan <em>pitch</em> (menukik depan-belakang).</p>

</details>

<details>
<summary><h3>D. Perbedaan Kebutuhan Arsitektur: Penumpang vs Komersial vs Khusus</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.D memeriksa membandingkan prioritas desain utama antara mobil keluarga, truk logistik, dan alat berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan prioritas desain utama antara mobil keluarga, truk logistik, dan alat berat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Penumpang: kenyamanan, kebisingan rendah (<em>NVH</em>), keselamatan kabin, dan efisiensi bahan bakar.</li>
  <li>Komersial (<em>truk/bus</em>): daya angkut (<em>payload</em>), ketahanan jangka panjang, kemudahan perawatan, dan <em>TCO</em> rendah.</li>
  <li>Kendaraan khusus (<em>tambang/pemadam</em>): torsi rendah ekstrem, traksi segala medan, dan perlindungan struktur berat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio <em>payload</em> komersial: perbandingan berat muatan maksimum terhadap berat kosong (<em>curb weight</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Definisikan misi utama kendaraan (<em>duty cycle</em>). (2) Prioritaskan bobot desain (<em>nyaman vs kuat vs hemat</em>). (3) Pilih tipe sasis (<em>monocoque</em> vs <em>ladder frame</em>) yang sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil penumpang berbobot kosong <code>1.400 kg</code> biasanya mengangkut muatan <code>400 kg</code> (rasio <code>0,29</code>), sedangkan truk ringan berbobot kosong <code>2.800 kg</code> dapat mengangkut <code>3.500 kg</code> (rasio <code>1,25</code>). Latihan: Berapa total berat kotor (<em>GVW</em>) truk ringan tersebut? Jawaban: <code>2.800 + 3.500 = 6.300 kg</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengantar komparasi prioritas rekayasa lintas kategori kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.C dan menyiapkan dasar menuju Subbab 1.E. Merujuk Bosch (2022) bagian Vehicle Types.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan standar suspensi empuk mobil kota pada truk pengangkut muatan berat.</p>

</details>

<details>
<summary><h3>E. Konteks Spesifik Pasar dan Infrastruktur Jalan di Indonesia</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.E memeriksa menyoroti faktor lokal Indonesia yang wajib dipertimbangkan dalam arsitektur kendaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyoroti faktor lokal Indonesia yang wajib dipertimbangkan dalam arsitektur kendaraan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kondisi jalan: kombinasi tol mulus, jalan bergelombang, polisi tidur tinggi, dan tanjakan curam pegunungan.</li>
  <li>Iklim tropis: suhu tinggi, kelembapan tinggi, serta risiko genangan banjir musiman (<em>ground clearance & intake height</em>).</li>
  <li>Pola penggunaan: dominasi <em>MPV</em> <code>7-penumpang</code> penuh dan lalu lintas <em>stop-and-go</em> perkotaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kesiapan lokal: <em>ground clearance</em> tinggi (<code>180–220 mm</code>) dan kapasitas pendinginan tropis menjadi syarat penting pasar Indonesia.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Uji kendaraan pada profil jalan lokal (<em>rough road & flood test</em>). (2) Perbesar margin pendinginan radiator dan <em>AC</em> kabin. (3) Sesuaikan rasio gigi akhir untuk tanjakan beban penuh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah <em>MPV</em> dirancang dengan <em>ground clearance</em> <code>200 mm</code>, sedangkan sedan impor <code>135 mm</code>. Selisih aman melintasi genangan dan polisi tidur adalah <code>65 mm</code> (<code>+48,1%</code>). Latihan: Berapa persen lebih rendah posisi kolong sedan dibanding <em>MPV</em>? Jawaban: <code>65 / 200 = 32,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Faktor adaptasi lokal pasar dan kondisi jalan raya Indonesia.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.D dan menyiapkan dasar menuju Subbab 1.F. Merujuk konteks teknik otomotif regional dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Mengimpor setelan pegas dan ketinggian bodi pasar Eropa tanpa penyesuaian beban <code>7-penumpang</code> dan jalan bergelombang.</p>

</details>

<details>
<summary><h3>F. Peta Jalur Baca Buku 73 (Bab 2 hingga Bab 18)</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.F memeriksa menjelaskan susunan sistematis buku dari arsitektur fisik, klasifikasi, pengembangan produk, hingga tren masa depan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan susunan sistematis buku dari arsitektur fisik, klasifikasi, pengembangan produk, hingga tren masa depan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Blok 1 (<code>Bab 2–4</code>): <em>Klasifikasi & Segmentasi</em>, <em>Sasis & Struktur Bodi</em>, serta <em>Powertrain ICE, Hibrida & EV</em>.</li>
  <li>Blok 2 (<code>Bab 5–8</code>): <em>Drivetrain & Transmisi</em>, <em>Sistem Suspensi</em>, <em>Sistem Kemudi</em>, serta <em>Pengantar Sistem Rem & Roda/Ban</em>.</li>
  <li>Blok 3 (<code>Bab 9–11</code>): <em>Kelistrikan & Jaringan Data CAN</em>, <em>Manajemen Termal & Aerodinamika</em>, serta <em>Keselamatan Pasif & Aktif</em>.</li>
  <li>Blok 4 (<code>Bab 12–15</code>): <em>Alur Pengembangan Produk (V-Model)</em>, <em>Pengujian & Validasi</em>, <em>Regulasi & Homologasi</em>, serta <em>Rantai Pasok & Manufaktur</em>.</li>
  <li>Blok 5 (<code>Bab 16–18</code>): <em>Kendaraan Komersial & Alat Berat</em>, <em>Pasar Indonesia & Transisi Energi</em>, serta <em>Sintesis Arsitektur Masa Depan</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Struktur buku: <code>18 bab</code> dan <code>91 subbab</code> (<code>6</code> subbab pada Bab 1; <code>5</code> subbab pada Bab 2–18).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pelajari Blok 1–2 untuk menguasai fisika dan perangkat keras utama. (2) Lanjutkan ke Blok 3 untuk integrasi sistem. (3) Gunakan Blok 4–5 guna memahami proses industri nyata dan regulasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>17</code> bab lanjutan (Bab 2–18), <code>7</code> bab berada pada Blok 1–2 (<code>41,2%</code>) yang fokus pada subsistem mekanis utama. Latihan: Berapa persen bab yang berada pada Blok 4–5 (<code>7</code> bab)? Jawaban: <code>7 / 17 = 41,2%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Peta navigasi struktur aktual Bab 2 hingga Bab 18.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.E dan menyiapkan dasar menuju Subbab 2.A. Merujuk Bosch (2022) dan Gillespie (2021).</p>

<h4>Kesalahan umum</h4>
<p>Langsung mendalami regulasi homologasi (Bab 14) tanpa memahami komponen fisik sasis dan <em>powertrain</em>.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Klasifikasi Kendaraan, Dimensi, dan Distribusi Bobot</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah klasifikasi kendaraan, dimensi, dan distribusi bobot dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Segmentasi Kendaraan Penumpang (Sedan, Hatchback, MPV, SUV)</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.A memeriksa membedakan karakteristik tata letak ruang, ketinggian <em>CG</em>, dan fungsi masing-masing tipe bodi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan karakteristik tata letak ruang, ketinggian <em>CG</em>, dan fungsi masing-masing tipe bodi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Sedan/Hatchback</em>: <em>CG</em> rendah, aerodinamika baik, ruang penumpang efisien.</li>
  <li><em>MPV</em> (<em>Multi-Purpose Vehicle</em>): lantai rata, kapasitas <code>7</code> penumpang, sangat populer di Asia Tenggara.</li>
  <li><em>SUV</em>: <em>ground clearance</em> tinggi, struktur kuat, ban lebih besar, <em>CG</em> sedikit lebih tinggi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Trade-off utama: ruang kabin tinggi dan <em>ground clearance</em> besar meningkatkan hambatan udara ($C_d A$) dan kecenderungan <em>body roll</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan panjang, lebar, tinggi, dan jarak sumbu roda (<em>wheelbase</em>). (2) Nilai rasio tinggi/lebar bodi sebagai indikator awal kestabilan samping. (3) Sesuaikan tipe suspensi dengan karakter bodi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sedan memiliki tinggi <code>1,45 m</code> dan lebar <code>1,80 m</code> (rasio <code>0,81</code>), sedangkan <em>SUV</em> tinggi <code>1,75 m</code> dan lebar <code>1,85 m</code> (rasio <code>0,95</code>). Rasio lebih tinggi pada <em>SUV</em> menuntut penyesuaian <em>anti-roll bar</em> lebih kaku. Latihan: Berapa selisih tinggi kedua kendaraan tersebut? Jawaban: <code>1,75 - 1,45 = 0,30 m</code> (<code>30 cm</code>).</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan geometri dan ergonomi tipe kendaraan penumpang.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.F dan menyiapkan dasar menuju Subbab 2.B. Merujuk Bosch (2022) bagian Vehicle Types.</p>

<h4>Kesalahan umum</h4>
<p>Memilih <em>SUV</em> semata untuk efisiensi tol kecepatan tinggi tanpa menyadari penalti hambatan udaranya.</p>

</details>

<details>
<summary><h3>B. Kendaraan Komersial Ringan, Truk Berat, dan Bus</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.B memeriksa menjelaskan pengelompokan kendaraan niaga berdasarkan konfigurasi sumbu (<em>axle</em>) dan <em>GVW</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pengelompokan kendaraan niaga berdasarkan konfigurasi sumbu (<em>axle</em>) dan <em>GVW</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Konfigurasi umum: <code>4×2</code> (engkel), <code>6×2</code>/<code>6×4</code> (tronton), <em>tractor-trailer</em> untuk muatan berat jarak jauh.</li>
  <li>Distribusi beban sumbu dibatasi aturan jalan raya untuk mencegah kerusakan aspal dan jembatan.</li>
  <li>Bus menggunakan rangka <em>chassis</em> panjang dengan fokus kenyamanan penumpang dan kapasitas bagasi bawah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Batas muatan sumbu: jumlah beban seluruh sumbu wajib $\le$ <em>GVW</em> desain kendaraan maupun batas kelas jalan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Identifikasi jumlah roda penggerak vs total roda (format <code>A×B</code>). (2) Cek <em>wheelbase</em> dan <em>overhang</em> belakang untuk radius putar. (3) Verifikasi beban sumbu saat kosong dan penuh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Truk <code>6×4</code> memiliki <code>6</code> posisi roda (dengan <code>4</code> posisi digerakkan) dan beban maksimum total <code>24 ton</code>. Jika beban kosong <code>8 ton</code>, kapasitas muatan bersihnya adalah <code>24 - 8 = 16 ton</code>. Latihan: Jika beban terbagi <code>6 ton</code> sumbu depan dan <code>18 ton</code> tandem belakang, berapa rata-rata per sumbu belakang? Jawaban: <code>18 / 2 = 9 ton/sumbu</code>.</p>

<h4>Batas Cakupan</h4>
<p>Klasifikasi kendaraan komersial dan konfigurasi penggerak.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.A dan menyiapkan dasar menuju Subbab 2.C. Merujuk Bosch (2022) bagian Commercial Vehicles.</p>

<h4>Kesalahan umum</h4>
<p>Menumpuk seluruh muatan berat di ujung belakang bak truk sehingga sumbu depan terangkat dan kemudi kehilangan traksi.</p>

</details>

<details>
<summary><h3>C. Dimensi Kritis: Wheelbase, Track Width, Overhang, dan Turning Radius</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.C memeriksa menghubungkan ukuran luar kendaraan dengan kestabilan lurus, ruang kabin, dan kelincahan manuver.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan ukuran luar kendaraan dengan kestabilan lurus, ruang kabin, dan kelincahan manuver.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Wheelbase</em> ($L$): jarak pusat roda depan ke belakang; makin panjang makin stabil di jalan lurus.</li>
  <li><em>Track width</em> ($t$): jarak pusat ban kiri ke kanan; makin lebar makin stabil saat menikung.</li>
  <li><em>Overhang</em> depan/belakang: memengaruhi sudut masuk (<em>approach</em>) dan sudut keluar (<em>departure</em>) tanjakan.</li>
  <li><em>Turning radius</em>: menentukan kemampuan putar balik di jalan sempit perkotaan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio kestabilan statis sederhana: $$SSF = \frac{t}{2h}$$ dengan tinggi titik berat $h &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ukur sudut <em>approach/departure</em> dari ban ke ujung bumper. (2) Cek perbandingan <em>wheelbase</em> terhadap panjang total. (3) Evaluasi <em>turning radius</em> terhadap lebar jalan lokal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah <em>SUV</em> memiliki <em>track width</em> <code>1,60 m</code> dan tinggi <em>CG</em> <code>0,72 m</code>. Nilai <code>SSF = 1,60 / (2 × 0,72) = 1,11</code>. Jika <em>CG</em> diturunkan ke <code>0,60 m</code>, <code>SSF</code> naik menjadi <code>1,33</code> (jauh lebih tahan terguling). Latihan: Hitung persentase kenaikan nilai <code>SSF</code> tersebut! Jawaban: <code>(1,33 - 1,11) / 1,11 = 19,8%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Geometri utama kendaraan dan pengaruhnya pada manuver.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.B dan menyiapkan dasar menuju Subbab 2.D. Merujuk Gillespie (2021) Bab 9 dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Memasang <em>lift kit</em> tinggi tanpa memperlebar <em>track width</em> sehingga risiko terguling meningkat tajam.</p>

</details>

<details>
<summary><h3>D. Distribusi Beban Statis Depan-Belakang dan Pengaruh Muatan</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.D memeriksa menghitung pembagian berat kendaraan pada sumbu depan dan belakang untuk desain rem dan suspensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pembagian berat kendaraan pada sumbu depan dan belakang untuk desain rem dan suspensi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sedan penggerak depan (<em>FWD</em>) umumnya <code>60%</code> depan / <code>40%</code> belakang saat kosong.</li>
  <li>Mobil listrik (<em>EV</em>) dengan baterai lantai mendekati <code>50% / 50%</code>.</li>
  <li>Saat kabin penuh dan bagasi terisi, proporsi beban bergeser nyata ke sumbu belakang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan jarak <em>CG</em> dari sumbu depan $a$ dan sumbu belakang $b$ ($a + b = L &gt; 0$): $$W_f = W\frac{b}{L}, \quad W_r = W\frac{a}{L}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Timbang masing-masing sumbu di jembatan timbang portabel. (2) Hitung posisi longitudinal <em>CG</em> (<code>a</code> dan <code>b</code>). (3) Ulangi untuk kondisi muatan penuh (<em>GVW</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Kendaraan berbobot <code>1.600 kg</code> dengan <code>L = 2,80 m</code> memiliki <code>W_f = 920 kg</code> dan <code>W_r = 680 kg</code>. Rasio depan adalah <code>920 / 1.600 = 57,5%</code>, sehingga jarak <code>CG</code> dari sumbu belakang <code>b = 0,575 × 2,80 = 1,61 m</code>. Latihan: Berapa jarak <code>a</code> dari sumbu depan? Jawaban: <code>2,80 - 1,61 = 1,19 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Statika distribusi bobot kendaraan kondisi kosong dan bermuatan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.C dan menyiapkan dasar menuju Subbab 2.E. Merujuk Gillespie (2021) Bab 1.</p>

<h4>Kesalahan umum</h4>
<p>Merancang distribusi gaya rem hanya memakai berat kosong tanpa mengecek kondisi muatan penuh.</p>

</details>

<details>
<summary><h3>E. Strategi Pengurangan Bobot (Lightweighting) dan Efisiensi Energi</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.E memeriksa menunjukkan dampak langsung pengurangan massa kendaraan terhadap akselerasi, pengereman, dan konsumsi energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan dampak langsung pengurangan massa kendaraan terhadap akselerasi, pengereman, dan konsumsi energi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Massa lebih ringan menurunkan gaya inersia saat akselerasi dan energi kinetik saat pengereman.</li>
  <li>Material utama: baja berkekuatan tinggi (<em>AHSS</em>), paduan aluminium, dan polimer komposit.</li>
  <li>Pengurangan <code>100 kg</code> pada mobil penumpang biasanya menghemat <code>~0,3–0,5 L/100 km</code> bensin.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Energi kinetik linear: $$E_k = \frac{1}{2} m v^2$$ (sebanding lurus dengan massa $m$).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Prioritaskan pengurangan <em>unsprung mass</em> (pelek, rem, lengan suspensi) untuk kenyamanan dan cengkeraman. (2) Evaluasi rasio biaya per kilogram yang dihemat. (3) Pertahankan kekakuan bodi dan keselamatan tabrakan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Menurunkan massa mobil dari <code>1.500 kg</code> ke <code>1.350 kg</code> (<code>-10%</code>) pada kecepatan <code>108 km/jam</code> (<code>30 m/s</code>) menurunkan energi kinetik dari <code>675 kJ</code> menjadi <code>607,5 kJ</code> (<code>-67,5 kJ</code>). Latihan: Berapa persen pengurangan energi kinetik yang harus diserap rem? Jawaban: <code>67,5 / 675 = 10,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prinsip dasar pengurangan bobot dan pemilihan material makro.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.D dan menyiapkan dasar menuju Subbab 3.A. Merujuk Bosch (2022) bagian Vehicle Bodies & Materials.</p>

<h4>Kesalahan umum</h4>
<p>Mengurangi bobot dengan menipiskan struktur keselamatan utama tanpa menguji kekakuan puntir bodi.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Sasis dan Struktur Bodi Kendaraan</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membedah sasis dan struktur bodi kendaraan dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Perbandingan Monocoque (Unibody) vs Ladder Frame</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.A memeriksa membedakan dua arsitektur struktur dasar kendaraan yang mendominasi industri otomotif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan dua arsitektur struktur dasar kendaraan yang mendominasi industri otomotif.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Monocoque/Unibody</em>: bodi dan rangka menyatu menjadi satu kulit penahan beban; ringan, kaku puntir, <em>CG</em> rendah, nyaman.</li>
  <li><em>Ladder Frame</em>: bodi terpisah di atas rangka baja menyerupai tangga; sangat kuat menahan beban angkut dan puntiran medan <em>off-road</em>.</li>
  <li><em>Monocoque</em> unggul pada mobil penumpang/kota; <em>ladder frame</em> unggul pada truk dan <em>SUV</em> berat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kekakuan puntir (<em>torsional stiffness</em>): momen puntir per derajat deformasi bodi ($\text{kNm/deg}$).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan kemudahan perbaikan pasca-kecelakaan. (2) Evaluasi bobot total dan ruang kabin. (3) Cocokkan dengan <em>duty cycle</em> (jalan raya vs tambang).</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil <em>monocoque</em> modern dapat mencapai kekakuan puntir <code>25–35 kNm/deg</code> dengan bobot bodi kosong (<code>Body-in-White</code>) sekitar <code>320 kg</code>, memungkinkan suspensi bekerja presisi. Latihan: Berapa persen lebih ringan bodi <code>320 kg</code> dibanding kombinasi rangka + bodi <code>450 kg</code>? Jawaban: <code>(450 - 320) / 450 = 28,9%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Komparasi struktur <em>monocoque</em> dan <em>ladder frame</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.E dan menyiapkan dasar menuju Subbab 3.B. Merujuk Bosch (2022) bagian Vehicle Bodies.</p>

<h4>Kesalahan umum</h4>
<p>Memilih <em>ladder frame</em> semata untuk kenyamanan jalan tol tanpa mempertimbangkan bobot dan tinggi lantai kabin.</p>

</details>

<details>
<summary><h3>B. Arsitektur Skateboard pada Kendaraan Listrik (EV)</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.B memeriksa menjelaskan tata letak sasis khusus <em>EV</em> yang menempatkan paket baterai rata di bawah lantai kabin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tata letak sasis khusus <em>EV</em> yang menempatkan paket baterai rata di bawah lantai kabin.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Paket baterai berfungsi ganda: penyimpan energi sekaligus penambah kekakuan struktural bawah bodi.</li>
  <li>Menurunkan titik berat (<em>CG</em>) secara drastis dibanding <em>ICE</em>.</li>
  <li>Membebaskan ruang kabin lebih lapang karena tidak ada terowongan transmisi/knalpot.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Syarat keselamatan baterai: struktur pelindung samping (<em>side sill</em>) wajib menyerap benturan samping sebelum menyentuh sel.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Lindungi dasar baterai dengan pelat bawah anti-tusuk. (2) Jaga jarak bebas tanah memadai untuk genangan. (3) Rancang jalur pemutus tegangan tinggi (<em>HV disconnect</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Paket baterai <code>450 kg</code> yang dipasang di lantai menurunkan <em>CG</em> kendaraan dari <code>0,60 m</code> (versi <em>ICE</em>) menjadi <code>0,49 m</code> (<code>-11 cm</code>). Nilai stabilitas <em>SSF</em> dengan <em>track</em> <code>1,60 m</code> naik dari <code>1,33</code> menjadi <code>1,63</code>. Latihan: Hitung persentase kenaikan <code>SSF</code> tersebut! Jawaban: <code>(1,63 - 1,33) / 1,33 = 22,6%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Tata letak dan integrasi baterai pada platform <em>skateboard EV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.A dan menyiapkan dasar menuju Subbab 3.C. Merujuk Bosch (2022) bagian Electromobility.</p>

<h4>Kesalahan umum</h4>
<p>Mengubah platform <em>ICE</em> menjadi <em>EV</em> secara darurat dengan menaruh baterai di bagasi belakang sehingga distribusi bobot rusak.</p>

</details>

<details>
<summary><h3>C. Zona Remuk (Crumple Zone) dan Sel Keselamatan Kabin</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.C memeriksa menjelaskan bagaimana struktur bodi mengelola energi tabrakan agar penumpang tetap aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana struktur bodi mengelola energi tabrakan agar penumpang tetap aman.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bagian depan/belakang dirancang terlipat terkendali (<em>crumple zone</em>) untuk memperpanjang waktu perlambatan.</li>
  <li>Kabina penumpang (<em>safety cell</em>) dibuat sangat kaku memakai baja berkekuatan tinggi (<em>hot-stamped steel</em>).</li>
  <li>Kombinasi ini menurunkan gaya puncak yang diterima tubuh penumpang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Gaya rata-rata tabrakan (dengan jarak remuk $d &gt; 0$): $$F_{\text{rata}} = \frac{\frac{1}{2} m v^2}{d}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan jalur beban (<em>load path</em>) terarah lurus melewati balok longitudinal dan pilar A/B. (2) Hindari modifikasi bemper kaku ekstrem yang membatalkan kerja <em>crumple zone</em>. (3) Padukan dengan <em>airbag</em> dan sabuk pengaman.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil bermassa <code>1.400 kg</code> menabrak pada kecepatan <code>54 km/jam</code> (<code>15 m/s</code>; energi kinetik <code>157,5 kJ</code>). Dengan jarak remuk efektif <code>0,60 m</code>, gaya perlambatan rata-rata <code>262,5 kN</code> (<code>~19,1 g</code>). Jika jarak remuk hanya <code>0,30 m</code>, gaya melonjak dua kali lipat (<code>525 kN</code>). Latihan: Berapa gaya rata-rata jika jarak remuk diperpanjang menjadi <code>0,75 m</code>? Jawaban: <code>157.500 / 0,75 = 210 kN</code>.</p>

<h4>Batas Cakupan</h4>
<p>Mekanisme penyerapan energi benturan pada struktur bodi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.B dan menyiapkan dasar menuju Subbab 3.D. Merujuk Bosch (2022) bagian Passive Safety.</p>

<h4>Kesalahan umum</h4>
<p>Memasang <em>bull bar</em> besi terlalu kaku di depan mobil yang justru meneruskan gaya tabrak langsung ke kabin dan mengganggu sensor <em>airbag</em>.</p>

</details>

<details>
<summary><h3>D. Kekakuan Bodi, NVH (Noise, Vibration, Harshness), dan Subframe</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.D memeriksa menghubungkan kualitas kekakuan rangka dengan keheningan kabin dan presisi pengendalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan kualitas kekakuan rangka dengan keheningan kabin dan presisi pengendalian.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Subframe</em> depan/belakang memegang mesin dan suspensi lewat <em>bushing</em> karet untuk meredam getaran jalan.</li>
  <li>Frekuensi alami bodi yang tinggi mencegah resonansi mengganggu kenyamanan.</li>
  <li>Pengurangan kebisingan kabin menggunakan peredam akustik, karet pintu ganda, dan kaca berlapis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target frekuensi lentur/puntir bodi umumnya dirancang <code>&gt; 25–30 Hz</code> agar terpisah dari getaran roda (<code>10–15 Hz</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa titik ikat suspensi ke bodi (<em>hard points</em>). (2) Isolasi getaran mesin dengan <em>engine mount</em> sesuai frekuensi. (3) Gunakan uji <em>NVH</em> di jalan kasar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika getaran roda pada kecepatan tol muncul di <code>12 Hz</code> dan frekuensi alami bodi <code>30 Hz</code>, rasio pemisahan frekuensi adalah <code>30 / 12 = 2,5×</code>, cukup jauh untuk menghindari resonansi besar. Latihan: Berapa frekuensi alami minimum bodi agar tetap <code>&gt;= 2,0×</code> di atas getaran roda <code>14 Hz</code>? Jawaban: <code>2,0 × 14 = 28 Hz</code>.</p>

<h4>Batas Cakupan</h4>
<p>Peran kekakuan sasis dan <em>subframe</em> dalam kualitas <em>NVH</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.C dan menyiapkan dasar menuju Subbab 3.E. Merujuk Gillespie (2021) Bab 5 dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Mengganti seluruh <em>bushing</em> karet harian dengan logam padat hingga getaran dan suara bising masuk penuh ke kabin.</p>

</details>

<details>
<summary><h3>E. Perlindungan Korosi dan Umur Pakai Struktur di Iklim Lembap</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.E memeriksa menjamin rangka kendaraan tidak rapuh dimakan karat selama masa pakai <code>10–15 tahun</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjamin rangka kendaraan tidak rapuh dimakan karat selama masa pakai <code>10–15 tahun</code>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tahap pelapisan pabrik: <em>phosphating</em>, <em>ED-coat</em> (<em>electro-deposition</em>), <em>sealer</em> sambungan, dan pelapis kolong anti-kerikil.</li>
  <li>Drainase air wajib terbuka di pintu, <em>side sill</em>, dan rangka <em>ladder frame</em>.</li>
  <li>Baut baja tahan karat atau pelapis seng-nikel mencegah korosi galvanik di sekitar aluminium.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Titik rawan korosi: lipatan las bawah pintu, rumah roda belakang, dan area tumpukan lumpur basah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan lubang pembuangan air bebas kotoran. (2) Inspeksi kolong secara berkala di daerah pesisir bergaram. (3) Perbaiki segera goresan cat yang menembus pelat baja.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada iklim tropis lembap dengan udara pesisir, rangka tanpa pelapisan <em>ED-coat</em> sempurna dapat kehilangan <code>10–15%</code> ketebalan efektif dalam <code>5–7 tahun</code> pada titik genangan. Latihan: Jika pelat awal <code>2,0 mm</code> kehilangan <code>15%</code> ketebalan, berapa sisa ketebalannya? Jawaban: <code>2,0 × 0,85 = 1,70 mm</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pencegahan korosi jangka panjang pada struktur bodi kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.D dan menyiapkan dasar menuju Subbab 4.A. Merujuk Bosch (2022) bagian Corrosion Protection.</p>

<h4>Kesalahan umum</h4>
<p>Menutup lubang drainase bawah rangka dengan dempul atau pelapis kolong tebal sehingga air terjebak di dalam.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Arsitektur Powertrain: ICE, Hibrida, dan Listrik (EV)</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membedah arsitektur powertrain: ice, hibrida, dan listrik (ev) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Tata Letak Penggerak: FWD, RWD, dan AWD/4WD</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.A memeriksa membandingkan keunggulan mekanis, ruang kabin, dan perilaku traksi tiga tata letak utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan keunggulan mekanis, ruang kabin, dan perilaku traksi tiga tata letak utama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>FWD</em> (penggerak depan): kompak, ringan, efisien ruang kabin, traksi baik di jalan basah ringan.</li>
  <li><em>RWD</em> (penggerak belakang): distribusi beban merata saat akselerasi, kuat menarik beban dan tanjakan curam.</li>
  <li><em>AWD/4WD</em>: traksi keempat roda untuk jalan licin/off-road, namun lebih berat dan rugi gesek sedikit lebih tinggi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Efisiensi transmisi tipikal: <em>FWD</em> (<code>~90–93%</code>), <em>RWD</em> (<code>~88–91%</code>), <em>AWD</em> (<code>~85–88%</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih <em>FWD</em> untuk mobil kota hemat ruang. (2) Pilih <em>RWD</em> untuk truk, <em>MPV</em> muatan berat, atau performa. (3) Pilih <em>AWD/4WD</em> untuk medan licin dan tambang.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada mesin bertenaga <code>120 kW</code>, tata letak <em>FWD</em> (efisiensi <code>92%</code>) menyalurkan <code>110,4 kW</code> ke roda, sedangkan <em>AWD</em> (efisiensi <code>86%</code>) menyalurkan <code>103,2 kW</code> (<code>-7,2 kW</code>). Latihan: Berapa persen selisih daya di roda <em>FWD</em> dibanding <em>AWD</em> tersebut? Jawaban: <code>(110,4 - 103,2) / 103,2 = 7,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan arsitektur penggerak <em>FWD, RWD,</em> dan <em>AWD/4WD</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.E dan menyiapkan dasar menuju Subbab 4.B. Merujuk Gillespie (2021) Bab 2 dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Memilih <em>4WD</em> permanen untuk mobil kota mulus tanpa menyadari penalti bobot dan konsumsi bahan bakar.</p>

</details>

<details>
<summary><h3>B. Karakteristik Mesin Pembakaran Dalam (Bensin & Diesel)</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.B memeriksa merangkum kurva torsi, efisiensi termal, dan peran masing-masing jenis <em>ICE</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum kurva torsi, efisiensi termal, dan peran masing-masing jenis <em>ICE</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bensin (<em>SI</em>): putaran tinggi, halus, lebih ringan, efisiensi puncak <code>~35–40%</code> (siklus <em>Atkinson</em> modern hingga <code>&gt;40%</code>).</li>
  <li>Diesel (<em>CI</em>): rasio kompresi tinggi, torsi besar di putaran rendah, efisiensi <code>~40–45%</code>, sangat cocok untuk kendaraan niaga.</li>
  <li>Emisi gas buang (<em>NOx, PM, CO</em>) dikendalikan melalui <em>catalytic converter</em>, <em>DPF</em>, dan <em>SCR/AdBlue</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hubungan daya, torsi, dan putaran: $$P\text{ (kW)} = \frac{T\text{ (Nm)} \times n\text{ (rpm)}}{9.549}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Baca grafik <em>torsi vs rpm</em> sesuai kebutuhan muatan. (2) Gunakan <em>turbocharger</em> untuk memperkecil kapasitas mesin (<em>downsizing</em>). (3) Jaga disiplin kualitas bahan bakar dan perawatan filter.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin diesel menghasilkan torsi <code>400 Nm</code> pada <code>2.000 rpm</code>. Dayanya adalah <code>(400 × 2.000) / 9.549 = 83,8 kW</code> (<code>~112 hp</code>). Latihan: Jika torsi tetap <code>400 Nm</code> pada <code>3.000 rpm</code>, berapa daya yang dihasilkan? Jawaban: <code>(400 × 3.000) / 9.549 = 125,7 kW</code>.</p>

<h4>Batas Cakupan</h4>
<p>Karakter makro performa mesin bensin dan diesel.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.A dan menyiapkan dasar menuju Subbab 4.C. Merujuk Bosch (2022) bagian Internal Combustion Engines.</p>

<h4>Kesalahan umum</h4>
<p>Memilih mesin hanya dari angka tenaga puncak (<em>hp</em>) di <code>6.000 rpm</code> padahal truk bekerja di <code>1.800–2.500 rpm</code>.</p>

</details>

<details>
<summary><h3>C. Arsitektur Hibrida: Mild, Full (HEV), dan Plug-in (PHEV)</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.C memeriksa menjelaskan cara menggabungkan mesin <em>ICE</em> dan motor listrik untuk menekan konsumsi bahan bakar perkotaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara menggabungkan mesin <em>ICE</em> dan motor listrik untuk menekan konsumsi bahan bakar perkotaan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Mild Hybrid (MHEV, 48 V)</em>: hanya membantu akselerasi ringan dan <em>start-stop</em> halus.</li>
  <li><em>Full Hybrid (HEV)</em>: motor listrik dapat menggerakkan roda sendiri pada kecepatan rendah + pengereman regeneratif.</li>
  <li><em>Plug-in Hybrid (PHEV)</em>: baterai lebih besar yang bisa diisi colokan listrik rumah untuk jarak harian <code>40–80 km</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sumber hemat terbesar <em>HEV</em> di kota macet: mematikan <em>ICE</em> saat diam dan memulihkan energi saat pengereman (<em>regenerative braking</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tentukan porsi perjalanan kota vs tol. (2) Evaluasi kompromi bobot ganda (<em>ICE + baterai</em>). (3) Pastikan pendinginan baterai terintegrasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah <em>HEV</em> melaju di kota dengan konsumsi <code>4,5 L/100 km</code> dibanding versi <em>ICE</em> murni <code>7,5 L/100 km</code>. Untuk jarak <code>15.000 km/tahun</code>, pemakaian turun dari <code>1.125 L</code> menjadi <code>675 L</code> (hemat <code>450 L/tahun</code>). Latihan: Berapa persen penghematan bahan bakarnya? Jawaban: <code>(7,5 - 4,5) / 7,5 = 40,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbedaan arsitektur <em>MHEV, HEV,</em> dan <em>PHEV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.B dan menyiapkan dasar menuju Subbab 4.D. Merujuk Bosch (2022) bagian Hybrid Drives.</p>

<h4>Kesalahan umum</h4>
<p>Membeli <em>PHEV</em> tanpa pernah mengisi daya listriknya sehingga mobil hanya membawa bobot baterai mati.</p>

</details>

<details>
<summary><h3>D. Arsitektur Kendaraan Listrik Murni (BEV)</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.D memeriksa membedakan komponen utama <em>BEV</em>: paket baterai tegangan tinggi, <em>inverter</em>, <em>e-motor</em>, dan <em>on-board charger</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan komponen utama <em>BEV</em>: paket baterai tegangan tinggi, <em>inverter</em>, <em>e-motor</em>, dan <em>on-board charger</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tegangan kerja umum: <code>400 V</code> (standar) atau <code>800 V</code> (pengisian cepat arus lebih rendah).</li>
  <li>Motor listrik memberikan torsi puncak instan sejak <code>0 rpm</code> dengan efisiensi puncak <code>~90–95%</code>.</li>
  <li>Energi baterai diukur dalam <code>kWh</code>; efisiensi konsumsi dalam <code>kWh/100 km</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Estimasi jarak tempuh praktis (dengan konsumsi $c &gt; 0$): $$R\text{ (km)} = \frac{E_{\text{usable}}\text{ (kWh)}}{c\text{ (kWh/km)}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan kapasitas baterai <em>usable</em>, bukan kapasitas kotor. (2) Sisakan cadangan <code>10–15%</code> saat merencanakan rute. (3) Perhatikan kecepatan pengisian puncak (<em>kW</em>) dan kurva pengisian.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah <em>BEV</em> dengan baterai <em>usable</em> <code>60 kWh</code> dan konsumsi <code>15 kWh/100 km</code> (<code>0,15 kWh/km</code>) memiliki jarak tempuh <code>60 / 0,15 = 400 km</code>. Jika melaju cepat di tol (<code>20 kWh/100 km</code>), jarak turun menjadi <code>300 km</code>. Latihan: Berapa persen penurunan jarak akibat gaya berkendara tol tersebut? Jawaban: <code>(400 - 300) / 400 = 25,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dasar komponen dan hitungan jarak <em>BEV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.C dan menyiapkan dasar menuju Subbab 4.E. Merujuk Bosch (2022) bagian Electric Drives.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan jarak tempuh tol kecepatan tinggi sama persis dengan angka uji laboratorium perkotaan.</p>

</details>

<details>
<summary><h3>E. Perbandingan Efisiensi Well-to-Wheel Antar Powertrain</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.E memeriksa memberikan pandangan objektif mengenai efisiensi energi dari sumber hingga putaran roda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberikan pandangan objektif mengenai efisiensi energi dari sumber hingga putaran roda.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>ICE</em> bensin tipikal: efisiensi <em>tank-to-wheel</em> sekitar <code>20–30%</code> pada penggunaan campuran nyata.</li>
  <li><em>BEV</em>: efisiensi <em>grid/battery-to-wheel</em> sekitar <code>65–75%</code> (setelah rugi pengisian, <em>inverter</em>, motor).</li>
  <li>Dampak karbon total <em>BEV</em> tetap sangat bergantung pada bauran pembangkit listrik daerah setempat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Efisiensi rantai berurutan: $$\eta_{\text{total}} = \eta_1 \times \eta_2 \times \cdots \times \eta_k$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kalikan efisiensi tiap tahap secara jujur. (2) Bandingkan emisi siklus hidup (<em>well-to-wheel</em> dan manufaktur baterai). (3) Sesuaikan rekomendasi dengan ketersediaan infrastruktur lokal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <em>EV</em> memiliki efisiensi <em>charger</em> <code>0,90</code>, baterai <code>0,95</code>, <em>inverter</em> <code>0,96</code>, dan motor <code>0,92</code>, efisiensi <em>plug-to-wheel</em> adalah <code>0,90 × 0,95 × 0,96 × 0,92 = 75,5%</code>. Latihan: Jika ada <code>100 kWh</code> energi dari stasiun pengisian, berapa <code>kWh</code> yang benar-benar sampai ke roda? Jawaban: <code>75,5 kWh</code>.</p>

<h4>Batas Cakupan</h4>
<p>Analisis efisiensi rantai energi lintas arsitektur penggerak.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.D dan menyiapkan dasar menuju Subbab 5.A. Merujuk Bosch (2022) bagian Energy & Emissions.</p>

<h4>Kesalahan umum</h4>
<p>Membandingkan efisiensi puncak mesin <em>ICE</em> di laboratorium dengan efisiensi <em>rata-rata</em> listrik di jalan.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Drivetrain, Transmisi, dan Dinamika Traksi</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membedah drivetrain, transmisi, dan dinamika traksi dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Fungsi Transmisi dan Rasio Gigi Akhir (Final Drive)</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.A memeriksa menjelaskan bagaimana transmisi menyesuaikan torsi dan putaran mesin terhadap kebutuhan jalan raya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana transmisi menyesuaikan torsi dan putaran mesin terhadap kebutuhan jalan raya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gigi rendah: rasio besar -> torsi roda tinggi untuk menanjak dan <em>start</em> awal.</li>
  <li>Gigi tinggi (<em>overdrive</em>): rasio kecil -> putaran mesin rendah agar hemat dan senyap di tol.</li>
  <li>Kendaraan listrik umumnya cukup memakai <code>1</code> gigi reduksi tetap karena torsi motor tersedia sangat lebar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Torsi di roda penggerak: $$T_{\text{roda}} = T_{\text{mesin}} \times i_{\text{gigi}} \times i_{\text{final}} \times \eta_{\text{trans}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung rasio total (<code>i_gigi × i_final</code>). (2) Kalikan dengan torsi mesin dan efisiensi transmisi. (3) Bagi dengan jari-jari efektif ban untuk memperoleh gaya traksi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin menghasilkan <code>200 Nm</code> pada gigi 1 (<code>i_1 = 3,5</code>), <em>final drive</em> <code>4,0</code>, efisiensi <code>0,92</code>, dan jari-jari ban <code>0,32 m</code>. Torsi roda adalah <code>200 × 3,5 × 4,0 × 0,92 = 2.576 Nm</code>, menghasilkan gaya traksi <code>2.576 / 0,32 = 8.050 N</code>. Latihan: Jika berpindah ke gigi 4 (<code>i_4 = 1,0</code>), berapa torsi roda pada torsi mesin sama? Jawaban: <code>200 × 1,0 × 4,0 × 0,92 = 736 Nm</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan perkalian torsi transmisi dan gaya traksi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.E dan menyiapkan dasar menuju Subbab 5.B. Merujuk Gillespie (2021) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan akselerasi cepat di tanjakan sambil tetap memakai gigi <em>overdrive</em>.</p>

</details>

<details>
<summary><h3>B. Jenis Transmisi: MT, AT Torque Converter, CVT, dan DCT</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.B memeriksa membandingkan kelebihan mekanis dan kenyamanan empat jenis transmisi mobil modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan kelebihan mekanis dan kenyamanan empat jenis transmisi mobil modern.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>MT</em> (manual): sederhana, murah, ringan, kontrol penuh pengemudi.</li>
  <li><em>AT</em> (<em>torque converter</em>): sangat halus saat merayap macet, kuat menahan beban berat.</li>
  <li><em>CVT</em> (sabuk/pulley variabel): menjaga mesin di titik paling hemat, halus, namun batas torsi lebih kecil.</li>
  <li><em>DCT</em> (<em>dual-clutch</em>): perpindahan sangat cepat dan efisien seperti manual tanpa jeda.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan perawatan: oli transmisi <em>CVT/DCT</em> sangat sensitif terhadap suhu berlebih dan harus memakai spesifikasi pabrikan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cocokkan jenis transmisi dengan profil pemakaian (<em>macet vs tol vs muatan</em>). (2) Sediakan pendingin oli tambahan untuk daerah panas. (3) Ikuti jadwal kuras oli ketat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah <em>CVT</em> dapat mengubah rasio kontinu dari <code>2,5</code> ke <code>0,45</code> (<em>ratio spread</em> = <code>2,5 / 0,45 = 5,56</code>), memungkinkan mesin beroperasi halus di <code>1.800 rpm</code> pada <code>100 km/jam</code>. Latihan: Berapa <em>ratio spread</em> transmisi manual 5-percepatan dari <code>3,6</code> ke <code>0,8</code>? Jawaban: <code>3,6 / 0,8 = 4,50</code>.</p>

<h4>Batas Cakupan</h4>
<p>Komparasi empat arsitektur transmisi modern.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.A dan menyiapkan dasar menuju Subbab 5.C. Merujuk Bosch (2022) bagian Transmissions.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti oli <em>CVT</em> dengan oli transmisi <em>AT</em> biasa yang langsung merusak gesekan sabuk baja.</p>

</details>

<details>
<summary><h3>C. Diferensial Terbuka, LSD, dan Penguncian Diferensial</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.C memeriksa menjelaskan mengapa roda kiri dan kanan harus berputar beda kecepatan saat menikung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa roda kiri dan kanan harus berputar beda kecepatan saat menikung.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Roda luar menempuh lintasan lebih panjang daripada roda dalam saat berbelok.</li>
  <li><em>Open differential</em>: membagi torsi sama, tetapi jika satu roda selip di lumpur, tenaga habis di roda selip tersebut.</li>
  <li><em>LSD</em> (<em>Limited-Slip</em>) dan <em>Diff Lock</em>: memaksa sebagian/seluruh tenaga tetap mengalir ke roda yang masih mencengkeram.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip kinematika belok: selisih kecepatan sudut berbanding lurus dengan <em>track width</em> dan kelengkungan tikungan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan <em>open differential</em> untuk jalan aspal normal. (2) Gunakan <em>LSD</em> untuk stabilitas sporty/licin. (3) Gunakan <em>diff lock</em> hanya di lumpur/pasir lurus, bukan di aspal kering.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat berbelok dengan radius pusat <code>10 m</code> dan <em>track width</em> <code>1,6 m</code>, lintasan roda dalam berjari-jari <code>9,2 m</code> dan roda luar <code>10,8 m</code>. Roda luar berputar <code>10,8 / 9,2 = 1,174×</code> (<code>+17,4%</code>) lebih cepat. Latihan: Jika roda dalam berputar <code>100 rpm</code>, berapa putaran roda luar? Jawaban: <code>117,4 rpm</code>.</p>

<h4>Batas Cakupan</h4>
<p>Fungsi diferensial dan mitigasi selip roda.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.B dan menyiapkan dasar menuju Subbab 5.D. Merujuk Bosch (2022) bagian Differentials.</p>

<h4>Kesalahan umum</h4>
<p>Menyalakan <em>diff lock</em> penuh di jalan aspal kering berbelok hingga merusak as roda dan ban.</p>

</details>

<details>
<summary><h3>D. Gaya Hambatan Gerak: Rolling, Aerodinamika, dan Tanjakan</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.D memeriksa menghitung beban total yang wajib dilawan mesin agar kendaraan dapat melaju atau mendaki.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung beban total yang wajib dilawan mesin agar kendaraan dapat melaju atau mendaki.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Hambatan gelinding (<em>rolling resistance</em>): $F_r = C_{rr} m g \cos\theta$.</li>
  <li>Hambatan udara (<em>aerodynamic drag</em>): $F_d = \frac{1}{2} \rho C_d A v^2$ (melonjak kuadratik terhadap kecepatan).</li>
  <li>Hambatan tanjakan (<em>grade resistance</em>): $F_g = m g \sin\theta$.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Total gaya traksi kondisi kecepatan tetap: $$F_{\text{traksi}} = F_r + F_d + F_g$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan satuan SI (<code>kg, m/s, m², kg/m³</code>). (2) Perhatikan dominasi <em>rolling</em> di kota dan dominasi <em>aero</em> di tol. (3) Gunakan $P = F_{\text{traksi}} \times v$ untuk daya roda.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil <code>1.500 kg</code> (<code>C_rr = 0,012</code>, <code>C_d = 0,30</code>, <code>A = 2,2 m²</code>, <code>ρ = 1,2 kg/m³</code>) di jalan datar pada <code>108 km/jam</code> (<code>30 m/s</code>): <code>F_r = 0,012 × 1.500 × 9,81 = 176,6 N</code>; <code>F_d = 0,5 × 1,2 × 0,30 × 2,2 × 900 = 356,4 N</code>. Total gaya <code>533 N</code>; daya roda <code>533 × 30 = 16,0 kW</code>. Latihan: Jika kecepatan naik ke <code>36 m/s</code>, berapa <code>F_d</code> baru? Jawaban: <code>0,5 × 1,2 × 0,30 × 2,2 × 1.296 = 513,2 N</code>.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan dasar gaya hambat gerak kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.C dan menyiapkan dasar menuju Subbab 5.E. Merujuk Gillespie (2021) Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan lonjakan hambatan udara saat memperkirakan konsumsi energi kendaraan di kecepatan tinggi.</p>

</details>

<details>
<summary><h3>E. Batas Traksi Ban-Jalan dan Kemampuan Menanjak (Gradeability)</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.E memeriksa menjelaskan kapan kendaraan berhenti maju karena ban selip meski torsi mesin masih tersisa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kapan kendaraan berhenti maju karena ban selip meski torsi mesin masih tersisa.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gaya traksi maksimum dibatasi koefisien gesek ban-aspal (<code>μ</code>): $F_{\max} = \mu W_{\text{penggerak}}$.</li>
  <li>Aspal kering: <code>μ ≈ 0,8–1,0</code>; aspal basah: <code>μ ≈ 0,4–0,6</code>; lumpur/kerikil: <code>μ ≈ 0,2–0,4</code>.</li>
  <li>Tanjakan curam memindahkan beban ke belakang, menguntungkan <em>RWD</em> dan merugikan <em>FWD</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sudut tanjakan maksimum traksi: $\tan\theta_{\max} \approx \mu \times (W_{\text{penggerak}} / W_{\text{total}})$ (abaikan hambatan kecil).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa beban pada sumbu penggerak saat di tanjakan. (2) Bandingkan gaya traksi mesin vs batas gesek ban. (3) Gunakan gigi rendah dan jaga tekanan ban sesuai standar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada jalan basah (<code>μ = 0,5</code>), mobil <em>FWD</em> dengan <code>55%</code> beban di roda depan saat menanjak hanya sanggup menghasilkan traksi maksimum <code>0,5 × 0,55 = 0,275</code> dari berat total (sekitar <code>27,5%</code> <em>grade</em>). Latihan: Jika memakai <em>AWD</em> (<code>100%</code> beban digerakkan), berapa batas traksi pada kondisi sama? Jawaban: <code>0,5 × 1,0 = 0,50</code> (<code>50%</code> <em>grade</em>).</p>

<h4>Batas Cakupan</h4>
<p>Keseimbangan torsi penggerak terhadap batas gesek ban-jalan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.D dan menyiapkan dasar menuju Subbab 6.A. Merujuk Gillespie (2021) Bab 2 dan 10.</p>

<h4>Kesalahan umum</h4>
<p>Mengira memperbesar tenaga mesin otomatis memperbaiki kemampuan menanjak di jalan licin ketika ban sudah selip.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Sistem Suspensi dan Kenyamanan Berkendara</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membedah sistem suspensi dan kenyamanan berkendara dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Arsitektur Suspensi: MacPherson, Double Wishbone, Multi-Link, Torsion Beam</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.A memeriksa membandingkan geometri, ruang mesin, dan presisi pengendalian empat jenis suspensi umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan geometri, ruang mesin, dan presisi pengendalian empat jenis suspensi umum.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>MacPherson strut</em>: ringan, murah, hemat ruang; sangat umum di roda depan mobil kompak.</li>
  <li><em>Double wishbone</em>: kendali sudut <em>camber</em> unggul saat menikung tajam; butuh ruang lebih besar.</li>
  <li><em>Multi-link</em>: kombinasi kenyamanan dan stabilitas terbaik di roda belakang.</li>
  <li><em>Torsion beam</em>: sangat ringkas dan murah untuk belakang mobil kota, namun kurang independen di jalan berlubang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Faktor penentu kualitas gerak: menjaga bidang kontak ban selalu tegak lurus terhadap permukaan aspal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Evaluasi ruang kemasan (<em>packaging</em>). (2) Tentukan prioritas (<em>biaya vs kenyamanan vs handling</em>). (3) Periksa kemudahan penyetelan <em>wheel alignment</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Suspensi belakang <em>torsion beam</em> hanya memakai <code>~6</code> komponen utama per sisi dibanding <em>multi-link</em> yang dapat mencapai <code>12–16</code> komponen sambungan, sehingga menekan biaya manufaktur dan memperluas lantai bagasi. Latihan: Berapa kira-kira rasio jumlah komponen sambungan <em>multi-link</em> (<code>15</code>) dibanding <em>torsion beam</em> (<code>6</code>)? Jawaban: <code>15 / 6 = 2,5×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan tata letak mekanis suspensi depan dan belakang.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.E dan menyiapkan dasar menuju Subbab 6.B. Merujuk Gillespie (2021) Bab 7 dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Menyalahkan ban keras semata ketika pantulan belakang sebenarnya berasal dari sifat <em>torsion beam</em> di jalan bergelombang.</p>

</details>

<details>
<summary><h3>B. Peran Pegas, Peredam Kejut (Damper), dan Anti-Roll Bar</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.B memeriksa membedakan tugas tiga komponen utama yang bekerja bersama meredam guncangan jalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tugas tiga komponen utama yang bekerja bersama meredam guncangan jalan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pegas (<em>spring</em>): menopang berat kendaraan dan menyimpan energi benturan.</li>
  <li>Peredam kejut (<em>damper/shock absorber</em>): mengubah energi osilasi pegas menjadi panas agar mobil tidak memantul terus.</li>
  <li><em>Anti-roll bar</em> (<em>stabilizer</em>): menghubungkan roda kiri dan kanan untuk mengurangi kemiringan bodi (<em>roll</em>) saat menikung.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Frekuensi alami suspensi (dengan kekakuan pegas $k$ dan massa tersangga $m_s &gt; 0$): $$f_n = \frac{1}{2\pi}\sqrt{\frac{k}{m_s}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih kekakuan pegas untuk kenyamanan (<code>1,0–1,4 Hz</code> penumpang; <code>1,5–2,0 Hz</code> sport). (2) Setel rasio redaman <code>ζ ≈ 0,25–0,40</code> agar ayunan cepat tenang. (3) Tambahkan <em>anti-roll bar</em> untuk menekan <em>roll</em> tanpa membuat bodi terlalu keras di jalan lurus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu sudut mobil menopang <code>m_s = 350 kg</code> dengan kekakuan pegas efektif <code>k = 24.500 N/m</code>. Frekuensi alaminya adalah <code>(1 / 6,283) × sqrt(24.500 / 350) = 0,159 × 8,367 = 1,33 Hz</code> (nyaman untuk jalan raya). Latihan: Jika pegas diganti <code>2×</code> lebih kaku (<code>49.000 N/m</code>), berapa frekuensi alami baru? Jawaban: <code>1,33 × sqrt(2) = 1,88 Hz</code>.</p>

<h4>Batas Cakupan</h4>
<p>Fisika dasar pegas, <em>damper</em>, dan <em>anti-roll bar</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.A dan menyiapkan dasar menuju Subbab 6.C. Merujuk Gillespie (2021) Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Memotong pegas asli untuk menceperkan mobil tanpa mengganti <em>damper</em> sehingga suspensi memantul liar.</p>

</details>

<details>
<summary><h3>C. Geometri Roda: Camber, Caster, dan Toe</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.C memeriksa menjelaskan tiga sudut penyetelan roda yang menjaga kestabilan lurus dan keawetan ban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tiga sudut penyetelan roda yang menjaga kestabilan lurus dan keawetan ban.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Camber</em>: kemiringan vertikal roda (negatif ringan memperbaiki cengkeraman tikungan; berlebih mengauskan ban sisi dalam).</li>
  <li><em>Caster</em>: kemiringan sumbu putar kemudi ke belakang; membantu setir kembali lurus otomatis (<em>self-centering</em>).</li>
  <li><em>Toe</em>: sudut roda mengarah sedikit ke dalam (<em>toe-in</em>) atau ke luar (<em>toe-out</em>) dilihat dari atas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sensitivitas aus: kesalahan kecil pada <em>toe</em> (<code>&gt; 0,2°</code>) mengikis tapak ban jauh lebih cepat dibanding kesalahan <em>camber</em> ringan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Lakukan <em>spooring</em> setiap <code>10.000–20.000 km</code> atau setelah menghantam lubang keras. (2) Cek keausan tidak rata pada bahu ban. (3) Setel sesuai spesifikasi pabrikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penyimpangan <em>toe</em> sebesar <code>0,5°</code> memaksa ban menyeret menyamping sekitar <code>8,7 m</code> setiap <code>1 km</code> jarak tempuh (<code>tan(0,5°) × 1.000 m</code>), memicu keausan bulu halus dan boros energi. Latihan: Berapa meter seretan samping pada jarak <code>100 km</code>? Jawaban: <code>8,7 × 100 = 870 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengaruh sudut <em>wheel alignment</em> terhadap stabilitas dan umur ban.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.B dan menyiapkan dasar menuju Subbab 6.D. Merujuk Gillespie (2021) Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Menyetel <em>camber</em> negatif ekstrem untuk tampilan modifikasi pada mobil harian hingga ban cepat habis.</p>

</details>

<details>
<summary><h3>D. Rasio Sprung vs Unsprung Mass dan Pengaruh Ukuran Pelek</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.D memeriksa menunjukkan mengapa mengganti pelek terlalu berat memperburuk kenyamanan dan cengkeraman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan mengapa mengganti pelek terlalu berat memperburuk kenyamanan dan cengkeraman.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Sprung mass</em>: seluruh bagian bodi dan penumpang di atas pegas.</li>
  <li><em>Unsprung mass</em>: ban, pelek, kaliper rem, dan sebagian lengan suspensi di bawah pegas.</li>
  <li>Makin kecil <em>unsprung mass</em>, makin cepat ban mengikuti kontur lubang jalan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Target perancangan: usahakan rasio <em>sprung : unsprung</em> setinggi mungkin (umumnya <code>&gt; 10 : 1</code> pada mobil penumpang).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Timbang pelek dan ban baru sebelum mengganti ukuran standar. (2) Hindari pelek besi/cor terlalu berat meski terlihat besar. (3) Jaga dinding samping (<em>sidewall</em>) ban tetap cukup untuk meredam jalan rusak.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu roda depan memiliki <em>unsprung mass</em> awal <code>32 kg</code> melawan <em>sprung mass</em> <code>360 kg</code> (rasio <code>11,25 : 1</code>). Jika diganti pelek besar berat sehingga <em>unsprung mass</em> naik ke <code>40 kg</code> (<code>+25%</code>), rasio turun ke <code>360 / 40 = 9,0 : 1</code>. Latihan: Berapa selisih kenaikan massa tak terpegas untuk keempat roda? Jawaban: <code>4 × 8 = +32 kg</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dampak dinamik bobot roda dan pelek terhadap kenyamanan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.C dan menyiapkan dasar menuju Subbab 6.E. Merujuk Gillespie (2021) Bab 5.</p>

<h4>Kesalahan umum</h4>
<p>Memasang pelek diameter jauh lebih besar dengan ban sangat tipis untuk jalan raya bergelombang.</p>

</details>

<details>
<summary><h3>E. Suspensi Udara (Air Suspension) dan Peredam Adaptif</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.E memeriksa memperkenalkan teknologi suspensi aktif yang menyesuaikan ketinggian dan kekerasan secara otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan teknologi suspensi aktif yang menyesuaikan ketinggian dan kekerasan secara otomatis.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Air spring</em>: mengganti pegas baja dengan kantong udara bertekanan yang bisa diatur tingginya (<em>auto-leveling</em>).</li>
  <li><em>Adaptive damper</em>: mengubah aliran oli internal via katup solenoid dalam milidetik.</li>
  <li>Kelemahan: biaya komponen lebih mahal dan rawan kebocoran selang/kompresor pada usia tua.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keunggulan <em>auto-leveling</em>: menjaga <em>ground clearance</em> dan sudut sorot lampu tetap rata saat bus atau <em>SUV</em> penuh muatan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa suara kompresor dan kebocoran kantong udara secara berkala. (2) Gunakan <em>mode</em> lembut di jalan rusak dan <em>mode</em> kaku di tol cepat. (3) Siapkan anggaran pemeliharaan lebih tinggi untuk kendaraan premium.</p>

<h4>Contoh &amp; latihan</h4>
<p>Suspensi udara menjaga jarak bebas tanah tetap <code>200 mm</code> baik saat kosong (<code>1.900 kg</code>) maupun penuh (<code>2.500 kg</code>) dengan menaikkan tekanan udara sekitar <code>31,6%</code>. Latihan: Hitung persentase kenaikan beban tersebut! Jawaban: <code>(2.500 - 1.900) / 1.900 = 31,6%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran umum suspensi udara dan <em>adaptive damping</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.D dan menyiapkan dasar menuju Subbab 7.A. Merujuk Bosch (2022) bagian Suspension Systems.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan kantong udara yang mulai bocor terus bekerja hingga kompresor listrik terbakar.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Sistem Kemudi (Steering) dan Kestabilan Manuver</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membedah sistem kemudi (steering) dan kestabilan manuver dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Mekanisme Rack-and-Pinion vs Recirculating Ball</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.A memeriksa membedakan dua desain kotak gigi kemudi utama pada mobil penumpang dan truk berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan dua desain kotak gigi kemudi utama pada mobil penumpang dan truk berat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Rack-and-pinion</em>: sederhana, ringan, umpan balik jalan tajam; standar pada hampir semua mobil penumpang.</li>
  <li><em>Recirculating ball</em>: sangat kuat menahan beban roda besar dan benturan jalan rusak; umum pada truk dan <em>SUV ladder frame</em>.</li>
  <li>Rasio kemudi umum: <code>14:1</code> hingga <code>18:1</code> (mobil penumpang) dan <code>20:1</code> hingga <code>26:1</code> (truk).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hubungan sudut setir dan roda: $$\delta_{\text{roda}} = \frac{\delta_{\text{setir}}}{i_{\text{kemudi}}}$$ dengan $i_{\text{kemudi}} &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tentukan rasio sesuai kelincahan kota vs kestabilan tol. (2) Periksa kelonggaran (<em>free play</em>) berkala. (3) Pastikan karet <em>boot rack</em> tidak sobek agar debu tak masuk.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan rasio kemudi <code>16:1</code>, memutar setir <code>160°</code> menghasilkan sudut belok rata-rata roda depan sebesar <code>160 / 16 = 10,0°</code>. Latihan: Untuk membelokkan roda <code>15°</code>, berapa derajat setir harus diputar? Jawaban: <code>15 × 16 = 240°</code>.</p>

<h4>Batas Cakupan</h4>
<p>Arsitektur mekanis dasar kotak gigi kemudi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.E dan menyiapkan dasar menuju Subbab 7.B. Merujuk Bosch (2022) bagian Steering Systems.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan karet <em>boot rack</em> sobek hingga pasir masuk dan merusak batang gigi kemudi.</p>

</details>

<details>
<summary><h3>B. Bantuan Tenaga Kemudi: Hidrolik (HPS) vs Elektrik (EPS)</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.B memeriksa menjelaskan keuntungan efisiensi <em>EPS</em> dibandingkan pompa hidrolik bertenaga mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan keuntungan efisiensi <em>EPS</em> dibandingkan pompa hidrolik bertenaga mesin.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>HPS</em> (<em>Hydraulic Power Steering</em>): pompa selalu berputar meski jalan lurus, sehingga sedikit memakan tenaga mesin.</li>
  <li><em>EPS</em> (<em>Electric Power Steering</em>): motor listrik hanya menarik arus saat setir diputar, menghemat bahan bakar <code>~0,1–0,3 L/100 km</code>.</li>
  <li><em>EPS</em> memudahkan integrasi fitur <em>lane-keeping assist</em> dan parkir otomatis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keunggulan ergonomi <em>EPS</em>: gaya putar ringan saat parkir dan otomatis memberat saat kecepatan tinggi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan kemudahan perawatan (<em>tanpa oli/selang bocor</em> pada <em>EPS</em>). (2) Pahami peran sensor torsi pada kolom kemudi. (3) Uji kembali kerja <em>EPS</em> jika tegangan aki turun.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pompa <em>HPS</em> yang menarik rata-rata <code>1,2 kW</code> kontinu selama <code>2 jam</code> perjalanan memakan <code>2,4 kWh</code>, sementara <em>EPS</em> yang hanya bekerja <code>15%</code> waktu efektif pada <code>0,8 kW</code> hanya memakan <code>0,24 kWh</code>. Latihan: Berapa persen penghematan energi bantuan kemudi tersebut? Jawaban: <code>(2,4 - 0,24) / 2,4 = 90,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan teknis <em>HPS</em> dan <em>EPS</em> modern.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan menyiapkan dasar menuju Subbab 7.C. Merujuk Bosch (2022) bagian Electric Power Steering.</p>

<h4>Kesalahan umum</h4>
<p>Menahan setir mentok penuh di ujung (<em>full lock</em>) terlalu lama pada <em>HPS</em> hingga pompa cepat panas.</p>

</details>

<details>
<summary><h3>C. Geometri Ackermann dan Radius Putar Kendaraan</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.C memeriksa menjelaskan mengapa roda depan dalam harus berbelok lebih tajam dibanding roda depan luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa roda depan dalam harus berbelok lebih tajam dibanding roda depan luar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Agar keempat ban tidak menyeret menyamping saat belok kecepatan rendah, sumbu semua roda idealnya bertemu di satu titik pusat belok.</li>
  <li>Roda dalam menempuh radius lebih kecil sehingga sudut beloknya lebih besar (<em>Ackermann</em>).</li>
  <li>Radius putar minimum sangat penting bagi kelincahan jalan sempit dan area parkir.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Perkiraan radius putar (dengan <em>wheelbase</em> $L$ dan sudut belok rata-rata $\delta$): $$R \approx \frac{L}{\sin\delta}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cek kesesuaian sudut belok maksimum kiri dan kanan. (2) Evaluasi ruang putar balik terhadap lebar jalan. (3) Pastikan selang rem dan ban tidak bergesekan di sudut penuh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil dengan <code>L = 2,70 m</code> dan sudut belok maksimum rata-rata <code>32°</code> (<code>sin 32° ≈ 0,530</code>) memiliki radius putar teoritis <code>2,70 / 0,530 = 5,09 m</code>. Latihan: Jika <code>L</code> dipanjangkan menjadi <code>3,00 m</code> pada sudut sama, berapa radius putar barunya? Jawaban: <code>3,00 / 0,530 = 5,66 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dasar kinematika <em>Ackermann</em> dan radius putar.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.B dan menyiapkan dasar menuju Subbab 7.D. Merujuk Gillespie (2021) Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Menyetel sudut <em>toe</em> atau mengganti lengan kemudi tanpa mempertimbangkan tabrakan ban ke liner spakbor.</p>

</details>

<details>
<summary><h3>D. Perilaku Understeer vs Oversteer Secara Intuitif</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.D memeriksa memahami kecenderungan arah kendaraan saat menikung cepat agar desain sasis aman bagi pengemudi umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami kecenderungan arah kendaraan saat menikung cepat agar desain sasis aman bagi pengemudi umum.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Understeer</em>: roda depan kehilangan traksi lebih dulu sehingga kendaraan melebar keluar tikungan.</li>
  <li><em>Oversteer</em>: roda belakang kehilangan traksi lebih dulu sehingga bagian belakang mengayun (<em>fishtailing</em>).</li>
  <li>Pabrikan merancang mobil penumpang sedikit <em>understeer</em> karena lebih mudah dikoreksi pengemudi awam (cukup kurangi gas).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pengaruh distribusi bobot: mobil berat di depan cenderung <em>understeer</em>; beban berat di belakang/tekanan ban belakang kurang cenderung <em>oversteer</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jaga keseimbangan tekanan ban depan-belakang. (2) Pastikan ban dengan alur lebih dalam dipasang di belakang agar mencegah <em>oversteer</em> di jalan basah. (3) Pahami peran <em>ESC</em> mengoreksi kedua kondisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada uji tikungan, jika sudut slip roda depan <code>6°</code> dan roda belakang <code>4°</code>, selisih <code>α_f - α_r = +2°</code> menunjukkan karakteristik <em>understeer</em> aman. Latihan: Apa kondisi bila <code>α_f = 4°</code> dan <code>α_r = 6°</code>? Jawaban: <em>oversteer</em> (<code>-2°</code>).</p>

<h4>Batas Cakupan</h4>
<p>Konsep dasar keseimbangan menikung kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.C dan menyiapkan dasar menuju Subbab 7.E. Merujuk Gillespie (2021) Bab 6.</p>

<h4>Kesalahan umum</h4>
<p>Memasang ban baru yang paling bagus di roda depan dan membiarkan ban gundul di belakang pada jalan licin.</p>

</details>

<details>
<summary><h3>E. Pengantar Steer-by-Wire dan Rear-Wheel Steering</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.E memeriksa memperkenalkan tren kemudi masa depan yang menghilangkan sambungan poros mekanis atau menggerakkan roda belakang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan tren kemudi masa depan yang menghilangkan sambungan poros mekanis atau menggerakkan roda belakang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Rear-wheel steering</em> (<em>RWS</em>): pada kecepatan rendah berbelok berlawanan arah (memperkecil radius putar); pada kecepatan tinggi searah (menambah stabilitas pindah jalur).</li>
  <li><em>Steer-by-wire</em>: sinyal elektrik murni dari setir ke motor aktuator roda, menuntut sistem cadangan ganda (<em>redundancy</em>).</li>
  <li>Kedua teknologi mulai diadopsi pada <em>SUV</em> listrik dan sedan panjang modern.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Manfaat <em>RWS</em>: sudut belok belakang <code>3–5°</code> dapat memangkas radius putar hingga <code>0,5–1,0 m</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pahami persyaratan keselamatan fungsional <em>redundancy</em> pada <em>by-wire</em>. (2) Tinjau beban tambahan pada baterai tegangan rendah. (3) Ketahui keunggulan manuver untuk bodi panjang.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sedan listrik sepanjang <code>5,1 m</code> memiliki radius putar awal <code>6,0 m</code>. Setelah dilengkapi <em>RWS</em> belakang hingga <code>4°</code>, radius putar turun ke <code>5,2 m</code> (<code>-13,3%</code>). Latihan: Berapa meter pengurangan radius putarnya? Jawaban: <code>6,0 - 5,2 = 0,8 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengenalan teknologi kemudi lanjut (<em>RWS</em> dan <em>steer-by-wire</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.D dan menyiapkan dasar menuju Subbab 8.A. Merujuk Bosch (2022) bagian Steering Systems.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap sistem <em>steer-by-wire</em> aman dijalankan dengan satu sensor tunggal tanpa jalur cadangan.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Pengantar Sistem Rem, Roda, dan Ban</h2></summary>
<p><strong>Catatan:</strong> Bab 8 membedah pengantar sistem rem, roda, dan ban dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Prinsip Kerja Sistem Rem: Energi Kinetik ke Panas</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.A memeriksa menjelaskan tugas dasar pengereman sebagai pengubah energi gerak menjadi panas secara aman dan terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tugas dasar pengereman sebagai pengubah energi gerak menjadi panas secara aman dan terkendali.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Gesekan antara kampas (<em>pad/shoe</em>) dan cakram/tromol mengubah energi kinetik menjadi panas.</li>
  <li>Energi panas harus cepat dibuang ke udara agar tidak memicu <em>brake fade</em>.</li>
  <li>Pada <em>EV/HEV</em>, motor listrik ikut menyerap energi gerak (<em>regenerative braking</em>) sebelum rem gesek bekerja penuh.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jarak henti dasar (kecepatan $v$, deselerasi konstan $a &gt; 0$): $$s = \frac{v^2}{2a}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Konversikan kecepatan dari <code>km/jam</code> ke <code>m/s</code> (bagi <code>3,6</code>). (2) Perhatikan jarak henti meningkat kuadratik (<code>4×</code> saat kecepatan <code>2×</code>). (3) Gunakan Buku 74 untuk perancangan rinci rem.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil melaju <code>72 km/jam</code> (<code>20 m/s</code>) dengan deselerasi <code>8 m/s²</code>: jarak rem murni <code>s = 400 / (2 × 8) = 25,0 m</code>. Jika kecepatan naik menjadi <code>108 km/jam</code> (<code>30 m/s</code>), jarak henti melonjak ke <code>900 / 16 = 56,25 m</code>. Latihan: Hitung selisih kenaikan jarak rem tersebut! Jawaban: <code>56,25 - 25,0 = +31,25 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran pengantar sistem pengereman (rincian lengkap desain rem ada di Buku 74).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.E dan menyiapkan dasar menuju Subbab 8.B. Merujuk Bosch (2022) bagian Braking Systems dan Gillespie (2021) Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Memperlakukan jarak henti sebagai garis lurus sebanding kecepatan, padahal sebenarnya kuadratik.</p>

</details>

<details>
<summary><h3>B. Konstruksi Ban Radial, Kode Ukuran, dan Indeks Beban</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.B memeriksa membaca kode teknis dinding samping ban agar pemilihan pengganti tepat dan aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca kode teknis dinding samping ban agar pemilihan pengganti tepat dan aman.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Contoh kode <code>205/55 R16 91V</code>: lebar <code>205 mm</code>, rasio tinggi dinding <code>55%</code>, radial (<code>R</code>), diameter pelek <code>16 inci</code>, indeks beban <code>91</code> (<code>615 kg</code>), indeks kecepatan <code>V</code> (<code>240 km/jam</code>).</li>
  <li>Konstruksi <em>radial</em> memakai sabuk baja melingkar untuk kestabilan tapak dan efisiensi gelinding.</li>
  <li>Keausan tapak dibatasi indikator <em>TWI</em> (<em>tread wear indicator</em>, minimum umum <code>1,6 mm</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tinggi dinding samping (<em>sidewall</em>): $$H = W \times \frac{\text{rasio}}{100}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Verifikasi indeks beban dan kecepatan ban pengganti minimal setara standar pabrik. (2) Pertahankan diameter luar total dalam toleransi <code>±2–3%</code>. (3) Periksa tanggal produksi (<em>DOT code</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada ban <code>205/55 R16</code>, tinggi dinding samping <code>H = 205 × 0,55 = 112,75 mm</code>. Diameter pelek <code>16 × 25,4 = 406,4 mm</code>, sehingga diameter luar total adalah <code>406,4 + 2 × 112,75 = 631,9 mm</code>. Latihan: Berapa keliling ban untuk satu putaran penuh? Jawaban: <code>3,1416 × 0,6319 ≈ 1,985 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pembacaan kode ukuran dan geometri dasar ban radial.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.A dan menyiapkan dasar menuju Subbab 8.C. Merujuk Bosch (2022) bagian Tires dan Gillespie (2021) Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti ban dengan indeks beban lebih rendah demi harga murah pada mobil <em>MPV</em> bermuatan penuh.</p>

</details>

<details>
<summary><h3>C. Pengaruh Tekanan Angin Ban pada Keselamatan dan Efisiensi</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.C memeriksa menjelaskan akibat langsung ban kurang angin maupun kelebihan tekanan terhadap bidang kontak dan suhu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan akibat langsung ban kurang angin maupun kelebihan tekanan terhadap bidang kontak dan suhu.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kurang angin: dinding ban menekuk berlebihan -> panas naik, boros bahan bakar, aus di kedua bahu, rawan pecah di tol.</li>
  <li>Terlalu keras: bagian tengah tapak menonjol -> cengkeraman berkurang di jalan basah dan bantingan keras.</li>
  <li>Sistem <em>TPMS</em> (<em>Tire Pressure Monitoring System</em>) membantu memantau tekanan langsung dari dasbor.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan praktis: periksa tekanan ban saat kondisi dingin (<em>sebelum berkendara jauh</em>), termasuk ban cadangan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ikuti stiker tekanan resmi di pilar B pintu pengemudi. (2) Sesuaikan bila kendaraan membawa muatan penuh. (3) Jangan menurunkan tekanan ban yang baru panas setelah keluar tol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penurunan tekanan sebesar <code>20%</code> di bawah rekomendasi dapat meningkatkan hambatan gelinding sekitar <code>10%</code> dan memperpendek umur pakai ban hingga <code>15–20%</code>. Latihan: Jika rekomendasi pabrik <code>32 psi</code>, berapa tekanan ketika turun <code>20%</code>? Jawaban: <code>32 × 0,80 = 25,6 psi</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dampak operasional tekanan angin ban dan peran <em>TPMS</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.B dan menyiapkan dasar menuju Subbab 8.D. Merujuk Bosch (2022) bagian Tires.</p>

<h4>Kesalahan umum</h4>
<p>Mengisi seluruh ban dengan angka tebakan <code>35 psi</code> tanpa melihat rekomendasi pabrik untuk depan dan belakang.</p>

</details>

<details>
<summary><h3>D. Aquaplaning dan Peran Alur Tapak di Jalan Basah Indonesia</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.D memeriksa menjelaskan mengapa kendaraan tiba-tiba kehilangan kendali saat melintasi genangan air kecepatan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa kendaraan tiba-tiba kehilangan kendali saat melintasi genangan air kecepatan tinggi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Alur ban bertugas membuang air ke samping agar karet tetap menyentuh aspal.</li>
  <li>Bila kedalaman air dan kecepatan melebihi daya buang alur, ban mengambang di atas lapisan air (<em>aquaplaning</em>).</li>
  <li>Ban tipis/gundul meningkatkan risiko <em>aquaplaning</em> pada kecepatan jauh lebih rendah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pengaruh kecepatan: semakin tinggi kecepatan dan semakin dangkal alur ban, semakin cepat cengkeraman hilang total.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ganti ban sebelum alur mencapai batas <code>TWI</code> (<code>1,6 mm</code>), idealnya <code>&lt;= 2,5–3 mm</code> di daerah hujan lebat. (2) Kurangi kecepatan <code>20–30%</code> saat hujan deras. (3) Hindari pengereman panik atau belokan mendadak di atas genangan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ban baru beralur <code>8 mm</code> mampu menyalurkan jauh lebih banyak air per detik dibanding ban aus <code>2 mm</code> (<code>75%</code> kedalaman alur sudah hilang). Latihan: Berapa milimeter kedalaman alur efektif yang telah hilang? Jawaban: <code>8 - 2 = 6 mm</code>.</p>

<h4>Batas Cakupan</h4>
<p>Mekanisme <em>aquaplaning</em> dan ambang aman kedalaman alur ban.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.C dan menyiapkan dasar menuju Subbab 8.E. Merujuk Gillespie (2021) Bab 10.</p>

<h4>Kesalahan umum</h4>
<p>Tetap memacu kendaraan di atas <code>100 km/jam</code> saat hujan deras di tol dengan ban mendekati botak.</p>

</details>

<details>
<summary><h3>E. Hubungan Rem Gesek dan Pengereman Regeneratif pada EV/HEV</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.E memeriksa menunjukkan bagaimana kendaraan elektrifikasi memadukan dua sumber deselerasi dalam satu pedal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana kendaraan elektrifikasi memadukan dua sumber deselerasi dalam satu pedal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Saat pengemudi melepas gas atau menekan rem ringan, motor listrik berubah menjadi generator mengisi baterai.</li>
  <li>Saat dibutuhkan deselerasi kuat, rem hidrolik gesek masuk secara mulus (<em>blended braking</em>).</li>
  <li>Keuntungan tambahan: umur kampas rem <em>EV/HEV</em> dapat <code>2–3×</code> lebih panjang daripada <em>ICE</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Potensi pemulihan: pengereman regeneratif tipikal memulihkan <code>~50–65%</code> energi kinetik menjadi listrik kembali di baterai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pahami pentingnya tetap melakukan pengereman ringan sesekali agar cakram <em>EV</em> tidak berkarat. (2) Rasakan transisi halus antara regen dan hidrolik. (3) Rujuk Buku 74 untuk detail teknis sistem rem.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil <em>EV</em> berhenti dari energi kinetik <code>200 kJ</code>. Jika efisiensi pemulihan regeneratif total <code>60%</code>, sebanyak <code>120 kJ</code> (<code>0,033 kWh</code>) kembali tersimpan ke baterai dan hanya <code>80 kJ</code> terbuang sebagai panas di rem gesek. Latihan: Berapa persen energi yang menjadi panas pada rem gesek? Jawaban: <code>80 / 200 = 40%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengantar koordinasi rem regeneratif dan rem gesek (detail desain rem di Buku 74).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.D dan menyiapkan dasar menuju Subbab 9.A. Merujuk Bosch (2022) bagian Regenerative Braking.</p>

<h4>Kesalahan umum</h4>
<p>Mengira rem cakram fisik tidak lagi diperlukan pada mobil listrik modern.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Arsitektur Kelistrikan dan Jaringan Data Kendaraan</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membedah arsitektur kelistrikan dan jaringan data kendaraan dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Sistem Tegangan Rendah 12 V / 24 V dan Beban Aksesoris</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.A memeriksa memetakan fungsi aki, alternator/<em>DC-DC converter</em>, dan sekring pada kelistrikan bodi kendaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan fungsi aki, alternator/<em>DC-DC converter</em>, dan sekring pada kelistrikan bodi kendaraan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mobil penumpang memakai <code>12 V</code>; truk/bus besar memakai <code>24 V</code> (dua aki <code>12 V</code> seri) untuk torsi <em>starter</em> tinggi.</li>
  <li>Pada <em>EV</em>, tegangan rendah <code>12 V</code> tetap ada untuk lampu, <em>ECU</em>, dan <em>airbag</em>, diisi oleh <em>DC-DC converter</em> dari baterai utama.</li>
  <li>Sekring dan <em>relay</em> melindungi kabel dari arus pendek dan risiko kebakaran.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hubungan daya, tegangan, dan arus: $$I = \frac{P}{V}$$ dengan tegangan $V &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jumlahkan beban daya lampu, audio, <em>AC</em>, dan kipas. (2) Pilih ukuran penampang kabel sesuai arus dan jarak. (3) Gunakan sekring sesuai rating asli.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kipas radiator <code>240 W</code> pada sistem <code>12 V</code> menarik arus <code>240 / 12 = 20 A</code>, sehingga memerlukan sekring sekitar <code>25–30 A</code>. Pada truk <code>24 V</code>, daya sama hanya menarik <code>10 A</code>. Latihan: Berapa persen lebih kecil arus pada sistem <code>24 V</code>? Jawaban: <code>(20 - 10) / 20 = 50%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dasar distribusi daya tegangan rendah pada kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.E dan menyiapkan dasar menuju Subbab 9.B. Merujuk Bosch (2022) bagian Vehicle Electrical Systems.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti sekring <code>10 A</code> yang sering putus dengan sekring <code>30 A</code> sehingga kabel meleleh.</p>

</details>

<details>
<summary><h3>B. Jaringan Komunikasi Data: CAN Bus, LIN, dan Automotive Ethernet</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.B memeriksa menjelaskan bagaimana puluhan <em>ECU</em> saling berbagi data sensor secara cepat tanpa ribuan kabel terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana puluhan <em>ECU</em> saling berbagi data sensor secara cepat tanpa ribuan kabel terpisah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>CAN Bus</em> (<em>Controller Area Network</em>): standar tulang punggung komunikasi cepat (<code>500 kbps – 1 Mbps</code>, <em>CAN-FD</em> lebih tinggi) memakai <code>2</code> kabel terpilin.</li>
  <li><em>LIN Bus</em>: jalur murah berkecepatan rendah (<code>&lt;= 20 kbps</code>) untuk <em>power window</em>, spion, dan lampu kabin.</li>
  <li><em>Automotive Ethernet</em>: jalur <em>bandwidth</em> sangat tinggi (<code>100 Mbps – 1 Gbps+</code>) untuk kamera <em>ADAS</em> dan pembaruan <em>OTA</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Manfaat <em>multiplexing</em>: memangkas panjang dan bobot <em>wiring harness</em> secara signifikan dibanding kabel titik-ke-titik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan jaringan sesuai kebutuhan kecepatan dan kekritisan keselamatan. (2) Pisahkan <em>CAN powertrain/chassis</em> dari <em>infotainment</em> untuk keamanan. (3) Lakukan diagnosis memakai alat <em>scan OBD-II</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu <em>wiring harness</em> mobil modern dapat berbobot <code>30–50 kg</code> meski sudah memakai <em>CAN/LIN</em>. Tanpa jaringan data, bobot tembaga bisa membengkak puluhan kilogram lagi dan rawan gangguan sambungan. Latihan: Mengapa kabel <em>CAN</em> dipilin (<em>twisted pair</em>)? Jawaban: untuk meredam gangguan elektromagnetik secara simetris.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran umum arsitektur jaringan komunikasi internal kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.A dan menyiapkan dasar menuju Subbab 9.C. Merujuk Bosch (2022) bagian Automotive Networking.</p>

<h4>Kesalahan umum</h4>
<p>Menyambung aksesoris sembarangan ke kabel <em>CAN</em> sehingga mengganggu sinyal rem dan transmisi.</p>

</details>

<details>
<summary><h3>C. Arsitektur E/E: Terdistribusi, Domain, dan Zonal</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.C memeriksa menunjukkan arah desain elektronika kendaraan terbaru guna menyederhanakan ratusan <em>ECU</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan arah desain elektronika kendaraan terbaru guna menyederhanakan ratusan <em>ECU</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Terdistribusi (klasik): <code>70–100+</code> kotak <em>ECU</em> kecil tersebar di seluruh mobil.</li>
  <li><em>Domain architecture</em>: mengelompokkan fungsi (<em>powertrain, chassis, ADAS, infotainment</em>) ke <code>4–5</code> komputer utama.</li>
  <li><em>Zonal architecture</em>: memusatkan komputer tinggi di tengah dan memakai pengendali zona fisik (kiri/kanan/belakang) untuk memotong kabel.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Arah industri: menurunkan jumlah kabel sekaligus mempermudah pembaruan perangkat lunak <em>over-the-air</em> (<em>OTA</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pahami perbedaan lokasi <em>controller</em> saat merancang perbaikan bodi. (2) Pisahkan domain kritis keselamatan dari hiburan. (3) Pastikan suplai daya cadangan pada komputer pusat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pergeseran dari <code>80</code> <em>ECU</em> terdistribusi menjadi <code>4</code> komputer domain + <code>4</code> pengendali zona menurunkan jumlah unit kendali dari <code>80</code> menjadi <code>8</code> (<code>-90%</code>). Latihan: Berapa rasio pengurangan jumlah kotak kendali tersebut? Jawaban: <code>80 / 8 = 10×</code> lebih ringkas.</p>

<h4>Batas Cakupan</h4>
<p>Evolusi arsitektur <em>Electrical/Electronic (E/E)</em> kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.B dan menyiapkan dasar menuju Subbab 9.D. Merujuk Bosch (2022) bagian E/E Architecture.</p>

<h4>Kesalahan umum</h4>
<p>Mengira mobil modern masih memiliki <code>1</code> kabel langsung terpisah dari sakelar ke setiap lampu.</p>

</details>

<details>
<summary><h3>D. Keselamatan Tegangan Tinggi (HV) pada Hibrida dan EV</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.D memeriksa mengenali aturan dasar penandaan dan isolasi tegangan tinggi (<code>&gt; 60 V DC</code>) untuk keamanan bengkel dan tabrakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali aturan dasar penandaan dan isolasi tegangan tinggi (<code>&gt; 60 V DC</code>) untuk keamanan bengkel dan tabrakan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Seluruh kabel tegangan tinggi wajib berwarna oranye terang agar mudah dikenali.</li>
  <li>Sistem dilengkapi <em>MSD</em> (<em>Manual Service Disconnect</em>) atau pemutus otomatis saat tabrakan terdeteksi.</li>
  <li>Pemantauan resistansi isolasi kontinu melindungi pengguna dari kebocoran arus ke sasis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kerja aman: wajib mengenakan sarung tangan isolasi <em>Class 0</em> (<code>1.000 V</code>) dan memverifikasi tegangan nol sebelum menyentuh komponen <em>HV</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Matikan kontak dan cabut <em>MSD</em> sesuai prosedur pabrikan. (2) Tunggu waktu pengosongan kapasitor (<code>5–10 menit</code>). (3) Ukur tegangan sisa dengan multimeter terkalibrasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Baterai <em>EV</em> <code>400 V</code> menyimpan energi <code>60 kWh</code>, jauh di atas ambang bahaya sengatan listrik fatal bila isolasi rusak. Seluruh konektor <em>HV</em> memakai <em>interlock loop</em> agar arus terputus otomatis saat soket dibuka. Latihan: Mengapa kabel <em>HV</em> berwarna oranye standar? Jawaban: sebagai peringatan visual seragam bagi teknisi dan petugas penyelamat.</p>

<h4>Batas Cakupan</h4>
<p>Pengantar keselamatan kelistrikan tegangan tinggi <em>HEV/EV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.C dan menyiapkan dasar menuju Subbab 9.E. Merujuk Bosch (2022) bagian High-Voltage Safety.</p>

<h4>Kesalahan umum</h4>
<p>Mencoba memotong atau memperbaiki kabel oranye saat kendaraan dalam kondisi aktif.</p>

</details>

<details>
<summary><h3>E. Diagnosis Sistem Melalui OBD-II dan Kode DTC</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.E memeriksa memahami peran port diagnostik standar dalam menemukan kerusakan sensor dan <em>ECU</em> dengan cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami peran port diagnostik standar dalam menemukan kerusakan sensor dan <em>ECU</em> dengan cepat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>OBD-II</em> adalah standar antarmuka baca data kesalahan mesin/emisi (<code>DTC: Diagnostic Trouble Code</code>).</li>
  <li>Awalan kode: <code>P</code> (<em>Powertrain</em>), <code>B</code> (<em>Body</em>), <code>C</code> (<em>Chassis</em>), <code>U</code> (<em>Network/Communication</em>).</li>
  <li>Kode <code>DTC</code> menunjukkan <em>gejala/rangkaian</em>, bukan selalu komponen yang harus langsung diganti.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Alur cerdas bengkel: baca <code>DTC</code> -> periksa data hidup (<em>live data</em>) -> ukur tegangan/kabel -> simpulkan akar masalah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat kode beserta kondisi <em>freeze frame</em> sebelum menghapus. (2) Verifikasi kebocoran vakum atau kabel putus dulu sebelum mengganti sensor mahal. (3) Lakukan uji jalan ulang setelah perbaikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika muncul kode <code>U0100</code> (hilang komunikasi dengan <em>ECM</em>), mengganti <em>ECM</em> secara gegabah sangat berisiko salah karena penyebabnya sering kali hanya sekring putus atau soket korosi. Latihan: Sistem utama mana yang diwakili huruf awalan <code>C</code> pada kode <code>C0035</code>? Jawaban: <em>Chassis</em> (mis. sensor kecepatan roda <em>ABS</em>).</p>

<h4>Batas Cakupan</h4>
<p>Prinsip dasar pembacaan diagnostik <em>OBD-II</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.D dan menyiapkan dasar menuju Subbab 10.A. Merujuk Bosch (2022) bagian Diagnostics.</p>

<h4>Kesalahan umum</h4>
<p>Menghapus kode kesalahan lalu mengembalikan mobil tanpa memperbaiki akar masalahnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Manajemen Termal, Pendinginan, dan Aerodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membedah manajemen termal, pendinginan, dan aerodinamika dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Arsitektur Pendinginan Mesin ICE di Iklim Tropis</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.A memeriksa menjelaskan jalur pembuangan panas mesin bensin/diesel agar tetap berada pada suhu kerja optimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan jalur pembuangan panas mesin bensin/diesel agar tetap berada pada suhu kerja optimum.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Suhu kerja ideal <em>ICE</em>: <code>85–100 °C</code> untuk efisiensi pembakaran dan keausan rendah.</li>
  <li>Komponen inti: radiator, <em>water pump</em>, <em>thermostat</em>, kipas listrik/viskus, dan <em>expansion tank</em>.</li>
  <li>Sekitar <code>25–30%</code> energi bahan bakar terbuang melalui sistem pendingin cair.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan perpindahan panas cairan: $$\dot{Q} = \dot{m} c_p \Delta T$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan <em>coolant</em> sesuai rasio pabrikan (bukan air sumur yang memicu kerak). (2) Jaga kisi radiator bersih dari debu dan serangga. (3) Pastikan tutup radiator bertekanan sesuai standar untuk menaikkan titik didih.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika mesin membuang panas <code>60 kW</code> ke <em>coolant</em> (<code>c_p ≈ 3,8 kJ/kg·K</code>) dengan kenaikan suhu <code>ΔT = 8 K</code>, laju aliran massa <em>coolant</em> yang dibutuhkan adalah <code>60 / (3,8 × 8) = 1,97 kg/s</code> (<code>~1,9 L/s</code>). Latihan: Jika <code>ΔT</code> turun ke <code>6 K</code>, berapa aliran massa yang dibutuhkan? Jawaban: <code>60 / (3,8 × 6) = 2,63 kg/s</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prinsip dasar sistem pendingin cair <em>ICE</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.E dan menyiapkan dasar menuju Subbab 10.B. Merujuk Bosch (2022) bagian Engine Cooling.</p>

<h4>Kesalahan umum</h4>
<p>Melepas <em>thermostat</em> di daerah tropis sehingga mesin terlalu dingin dan konsumsi bahan bakar meningkat.</p>

</details>

<details>
<summary><h3>B. Manajemen Termal Baterai dan Inverter pada EV</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.B memeriksa menjelaskan mengapa baterai <em>lithium-ion</em> membutuhkan suhu jauh lebih ketat daripada mesin <em>ICE</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa baterai <em>lithium-ion</em> membutuhkan suhu jauh lebih ketat daripada mesin <em>ICE</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rentang suhu ideal baterai <em>EV</em>: sekitar <code>20–40 °C</code> (jauh lebih sempit dari <em>ICE</em>).</li>
  <li>Terlalu panas mempercepat degradasi sel dan berisiko <em>thermal runaway</em>.</li>
  <li>Terlalu dingin (tidak umum di dataran rendah Indonesia) menurunkan kemampuan pengisian cepat dan jarak tempuh.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Perbandingan pendinginan: pendinginan cair (<em>liquid-cooled plate</em>) jauh lebih stabil daripada udara untuk pengisian cepat <em>DC</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jaga suhu baterai merata antar sel (<code>ΔT &lt; 3–5 °C</code>). (2) Integrasikan <em>chiller</em> <em>AC</em> kabin untuk mendinginkan baterai saat <em>fast charging</em>. (3) Lindungi jalur pipa <em>coolant</em> dari benturan bawah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat pengisian cepat <em>DC</em> <code>100 kW</code> dengan efisiensi <code>95%</code>, panas buang di dalam baterai mencapai <code>5 kW</code> (<code>5.000 W</code>) yang wajib segera disingkirkan <em>chiller</em>. Latihan: Berapa watt panas buang jika daya pengisian <code>150 kW</code> pada efisiensi sama <code>95%</code>? Jawaban: <code>0,05 × 150.000 = 7.500 W</code> (<code>7,5 kW</code>).</p>

<h4>Batas Cakupan</h4>
<p>Dasar pengelolaan suhu paket baterai <em>EV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.A dan menyiapkan dasar menuju Subbab 10.C. Merujuk Bosch (2022) bagian Thermal Management for EVs.</p>

<h4>Kesalahan umum</h4>
<p>Mengira baterai listrik tidak memerlukan radiator maupun sistem pendingin cair.</p>

</details>

<details>
<summary><h3>C. Aerodinamika Bodi: Drag Coefficient (Cd) dan Luas Frontal (A)</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.C memeriksa menghubungkan bentuk luar kendaraan dengan efisiensi bahan bakar dan kesenyapan suara angin di tol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan bentuk luar kendaraan dengan efisiensi bahan bakar dan kesenyapan suara angin di tol.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Faktor penentu gaya hambat udara: perkalian $C_d \times A$.</li>
  <li>Sedan modern: <code>C_d ≈ 0,25–0,30</code>; <em>EV</em> aerodinamis: <code>0,20–0,24</code>; <em>SUV/MPV</em>: <code>0,32–0,38</code>; truk boks: <code>0,60–0,80</code>.</li>
  <li>Penutup kolong rata, <em>grille shutter</em> aktif, dan bentuk ekor rapi memotong turbulensi belakang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Daya untuk melawan angin meningkat <strong>pangkat tiga</strong> terhadap kecepatan: $$P_d = \frac{1}{2} \rho C_d A v^3$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kurangi aksesori atap (<em>roof box/rack</em>) saat tidak dipakai. (2) Tutup kaca jendela pada kecepatan tol (<code>&gt; 80 km/jam</code>). (3) Pertimbangkan <em>EV</em> aerodinamis untuk rute jarak jauh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika kecepatan naik dari <code>80 km/jam</code> ke <code>120 km/jam</code> (<code>1,5×</code>), daya yang dibutuhkan khusus melawan hambatan udara melonjak <code>1,5³ = 3,375×</code> lipat! Latihan: Jika pada <code>80 km/jam</code> daya <em>aero</em> <code>6 kW</code>, berapa daya <em>aero</em> pada <code>120 km/jam</code>? Jawaban: <code>6 × 3,375 = 20,25 kW</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengaruh bentuk aerodinamika terhadap daya dan konsumsi tol.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.B dan menyiapkan dasar menuju Subbab 10.D. Merujuk Gillespie (2021) Bab 4 dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Memasang <em>roof rack</em> besar permanen di atap mobil lalu heran mengapa konsumsi bensin tol memburuk.</p>

</details>

<details>
<summary><h3>D. HVAC Kabin dan Beban Energi pada Iklim Panas Lembap</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.D memeriksa menunjukkan porsi besar energi <em>AC</em> di kota tropis Indonesia dan cara meningkatkannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan porsi besar energi <em>AC</em> di kota tropis Indonesia dan cara meningkatkannya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Di iklim tropis macet, kompresor <em>AC</em> dapat menambah konsumsi energi <code>10–25%</code>.</li>
  <li>Penggunaan kaca film penolak inframerah (<em>UV/IR</em>) memangkas beban panas matahari ke kabin.</li>
  <li><em>Heat pump</em> modern mulai dipakai pada <em>EV</em> untuk efisiensi pemanas/pendingin terintegrasi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kunci nyaman tropis: kombinasi sirkulasi ulang (<em>recirculation</em>) dengan filter kabin bersih mencegah bau dan menjaga suhu cepat turun.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Parkir di tempat teduh bila memungkinkan. (2) Buka kaca sebentar <code>1 menit</code> awal untuk membuang udara panas terjebak. (3) Servis filter kabin tiap <code>10.000 km</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada mobil <em>EV</em> yang merayap macet dengan konsumsi penggerak <code>12 kW</code> dan beban <em>AC</em> <code>2 kW</code>, <em>AC</em> menyumbang <code>2 / 14 = 14,3%</code> total konsumsi baterai. Latihan: Berapa persen jika beban <em>AC</em> turun menjadi <code>1,2 kW</code> berkat kaca film baik? Jawaban: <code>1,2 / (12 + 1,2) = 9,1%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Peran <em>HVAC</em> kabin terhadap kenyamanan dan beban energi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.C dan menyiapkan dasar menuju Subbab 10.E. Merujuk Bosch (2022) bagian Air Conditioning.</p>

<h4>Kesalahan umum</h4>
<p>Menyalakan <em>AC</em> maksimum dengan kaca sedikit terbuka di siang terik sehingga kompresor bekerja terus tanpa henti.</p>

</details>

<details>
<summary><h3>E. Pendinginan Udara Rem, Oli Transmisi, dan Komponen Bawah Kap</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.E memeriksa menjaga agar komponen panas selain mesin tidak mengalami penuaan dini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga agar komponen panas selain mesin tidak mengalami penuaan dini.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Cakram rem berventilasi membuang panas lewat sirip internal.</li>
  <li>Penukar panas oli transmisi (<em>oil cooler</em>) menjaga suhu oli <code>&lt; 110–120 °C</code> saat macet tanjakan.</li>
  <li>Karet selang, kabel, dan <em>ECU</em> di ruang mesin dirancang tahan suhu panas lokal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip usia komponen karet: setiap kenaikan suhu kerja <code>10 °C</code> dapat memangkas umur elastisitas karet dan oli sekitar separuhnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Arahkan saluran udara dingin alami ke cakram depan dan radiator transmisi. (2) Pasang pelindung panas (<em>heat shield</em>) dekat knalpot. (3) Jangan menutup penuh <em>grille</em> depan dengan aksesori.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran pendingin oli transmisi menjaga suhu dari <code>130 °C</code> turun ke <code>95 °C</code> (<code>ΔT = 35 °C</code>) saat truk kecil mendaki membawa muatan penuh, memperpanjang umur oli dan sil secara drastis. Latihan: Berapa selisih suhu penurunan tersebut? Jawaban: <code>35 °C</code>.</p>

<h4>Batas Cakupan</h4>
<p>Tata kelola suhu komponen pendukung ruang mesin.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.D dan menyiapkan dasar menuju Subbab 11.A. Merujuk Bosch (2022) bagian Thermal Management.</p>

<h4>Kesalahan umum</h4>
<p>Memasang pelat nomor lebar tepat di depan lubang udara utama radiator atau <em>intercooler</em>.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Keselamatan Pasif, Aktif, dan Pengantar ADAS</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membedah keselamatan pasif, aktif, dan pengantar adas dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Keselamatan Pasif: Sabuk Pengaman, Airbag, dan Sandaran Kepala</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.A memeriksa menjelaskan bagaimana perangkat pasif melindungi penumpang setelah tabrakan tak terhindarkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana perangkat pasif melindungi penumpang setelah tabrakan tak terhindarkan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sabuk pengaman (<em>pretensioner & load limiter</em>) adalah pertahanan utama (<code>~80%</code> perlindungan) menahan tubuh tetap di kursi.</li>
  <li><em>Airbag</em> bekerja sebagai bantalan tambahan yang hanya efektif bila sabuk pengaman terpasang.</li>
  <li>Sandaran kepala (<em>headrest</em>) yang tepat sejajar puncak kepala mencegah cedera leher (<em>whiplash</em>) akibat tabrakan belakang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu kembang <em>airbag</em>: seluruh proses deteksi hingga mengembang penuh terjadi dalam <code>~30–50 milidetik</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Wajib gunakan sabuk pengaman di kursi depan maupun belakang. (2) Jaga jarak dada ke setir minimal <code>25 cm</code>. (3) Jangan menaruh benda keras di atas penutup <em>airbag</em> dasbor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada tabrakan <code>50 km/jam</code> yang berhenti dalam <code>100 ms</code>, <em>airbag</em> mulai mengembang pada <code>15–20 ms</code> dan penuh pada <code>45 ms</code>, tepat sebelum kepala pengemudi menyentuh bantal udara. Latihan: Berapa sisa waktu persiapan (<code>ms</code>) dari pengisian penuh hingga akhir tabrakan <code>100 ms</code>? Jawaban: <code>100 - 45 = 55 ms</code>.</p>

<h4>Batas Cakupan</h4>
<p>Integrasi perlindungan pasif di dalam kabin.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.E dan menyiapkan dasar menuju Subbab 11.B. Merujuk Bosch (2022) bagian Occupant Protection Systems.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan pengunci sabuk palsu (<em>dummy buckle</em>) agar alarm mati tanpa menyadari <em>airbag</em> dapat melukai penumpang tak terikat.</p>

</details>

<details>
<summary><h3>B. Keselamatan Aktif: ABS, EBD, BA, dan ESC</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.B memeriksa membedakan peran masing-masing sistem elektronik pencegah kecelakaan sebelum benturan terjadi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan peran masing-masing sistem elektronik pencegah kecelakaan sebelum benturan terjadi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>ABS</em> (<em>Anti-lock Braking System</em>): mencegah roda terkunci saat rem mendadak agar setir tetap bisa menghindar.</li>
  <li><em>EBD</em> (<em>Electronic Brakeforce Distribution</em>): membagi tekanan rem depan-belakang sesuai beban.</li>
  <li><em>ESC</em> (<em>Electronic Stability Control</em>): mengerem satu roda spesifik secara otomatis untuk meluruskan gejala <em>understeer/oversteer</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dampak keselamatan: studi industri menunjukkan <em>ESC</em> secara nyata menurunkan risiko kecelakaan tunggal akibat tergelincir.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Injak rem penuh dan mantap saat darurat pada mobil <em>ABS</em> (jangan dikocok manual). (2) Tetap arahkan setir menghindari rintangan. (3) Jangan mematikan <em>ESC</em> di jalan raya umum.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat roda kanan belakang mulai kehilangan traksi di tikungan basah, <em>ESC</em> mengerem halus roda depan kiri dalam hitungan milidetik untuk menghasilkan momen lawan (<em>yaw torque</em>) yang meluruskan mobil kembali. Latihan: Apa perbedaan mendasar <em>ABS</em> dan <em>ESC</em>? Jawaban: <em>ABS</em> mencegah ban mengunci saat mengerem; <em>ESC</em> menjaga arah lintasan mobil saat menikung.</p>

<h4>Batas Cakupan</h4>
<p>Ringkasan fungsi keselamatan aktif sasis (detail rem di Buku 74; algoritma kontrol di bidang 04).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.A dan menyiapkan dasar menuju Subbab 11.C. Merujuk Bosch (2022) bagian Active Safety Systems.</p>

<h4>Kesalahan umum</h4>
<p>Mengocok pedal rem secara manual pada mobil ber-<em>ABS</em> sehingga jarak henti justru memanjang.</p>

</details>

<details>
<summary><h3>C. Pengantar ADAS: AEB, LKA, ACC, dan BSM</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.C memeriksa memperkenalkan fitur bantu pengemudi tingkat awal yang mulai menjadi standar pada mobil modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan fitur bantu pengemudi tingkat awal yang mulai menjadi standar pada mobil modern.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>AEB</em> (<em>Autonomous Emergency Braking</em>): mengerem otomatis bila mendeteksi risiko tabrakan depan.</li>
  <li><em>ACC</em> (<em>Adaptive Cruise Control</em>): menjaga kecepatan sekaligus jarak aman ke mobil di depan.</li>
  <li><em>LKA</em> (<em>Lane-Keeping Assist</em>) dan <em>BSM</em> (<em>Blind-Spot Monitoring</em>): membantu tetap di jalur dan memperingatkan kendaraan di titik buta.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Batas penting <em>Level 1–2</em>: pengemudi tetap <strong>100%</strong> bertanggung jawab memegang setir dan memantau jalan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kenali lokasi sensor radar/kamera di kaca depan dan bumper. (2) Jaga kaca depan bersih dari lumpur dan stiker di area kamera. (3) Lakukan kalibrasi ulang sensor setelah ganti kaca depan atau <em>spooring</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada kecepatan <code>50 km/jam</code> (<code>13,9 m/s</code>), waktu reaksi manusia <code>1,5 detik</code> menghabiskan <code>20,8 m</code> sebelum rem mulai bekerja. <em>AEB</em> yang bereaksi dalam <code>0,3 detik</code> menghemat <code>16,7 m</code> jarak tempuh berbahaya. Latihan: Hitung selisih jarak <code>1,5 - 0,3 = 1,2 detik</code> pada kecepatan <code>13,9 m/s</code>! Jawaban: <code>1,2 × 13,9 = 16,7 m</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran umum sensor dan fungsi <em>ADAS</em> pengemudi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.B dan menyiapkan dasar menuju Subbab 11.D. Merujuk Bosch (2022) bagian Driver Assistance Systems.</p>

<h4>Kesalahan umum</h4>
<p>Melepas setir dan mengalihkan perhatian ke ponsel karena merasa fitur <em>ACC + LKA</em> dapat menyetir sendiri.</p>

</details>

<details>
<summary><h3>D. Tingkatan Otomasi Mengemudi SAE Level 0 hingga 5</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.D memeriksa menggunakan klasifikasi resmi <em>SAE J3016</em> agar tidak salah menilai kemampuan fitur kendaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan klasifikasi resmi <em>SAE J3016</em> agar tidak salah menilai kemampuan fitur kendaraan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Level <code>0</code>: tanpa otomasi (hanya peringatan). Level <code>1</code>: bantu kemudi <em>atau</em> gas/rem. Level <code>2</code>: keduanya bersamaan, pengemudi tetap mengawasi penuh.</li>
  <li>Level <code>3</code>: mobil bisa menyetir di kondisi tertentu (<em>conditional</em>), pengemudi siap mengambil alih saat diminta.</li>
  <li>Level <code>4–5</code>: otomasi penuh di area terbatas (<em>geofenced</em>) hingga segala kondisi tanpa setir.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Realitas pasar Indonesia saat ini: mayoritas mobil baru berada pada <code>Level 0</code> hingga <code>Level 2</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Baca buku manual pemilik untuk memahami batas fitur. (2) Jangan terpancing istilah pemasaran 'autopilot'. (3) Perhatikan kondisi hujan deras yang dapat membatasi kamera <em>Level 2</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil dengan <em>ACC</em> dan <em>LKA</em> bekerja bersamaan berada pada <strong>Level 2</strong>, bukan Level 3 atau 4. Pengemudi tetap wajib mengawasi jalan sepanjang waktu. Latihan: Pada level <em>SAE</em> berapa pengemudi pertama kali diizinkan tidak memantau jalan secara terus-menerus pada kondisi tertentu? Jawaban: Level <code>3</code>.</p>

<h4>Batas Cakupan</h4>
<p>Klasifikasi resmi tingkat otomasi mengemudi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.C dan menyiapkan dasar menuju Subbab 11.E. Merujuk Bosch (2022) bagian Automated Driving.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap fitur <em>Level 2</em> setara dengan kendaraan otonom penuh yang bebas pengawasan.</p>

</details>

<details>
<summary><h3>E. Pengantar Keselamatan Fungsional (ISO 26262)</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.E memeriksa memperkenalkan standar industri untuk mencegah kegagalan berbahaya pada sistem elektronik dan perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan standar industri untuk mencegah kegagalan berbahaya pada sistem elektronik dan perangkat lunak.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mengklasifikasikan risiko menggunakan <em>ASIL</em> (<em>Automotive Safety Integrity Level</em>): <code>A</code> (terendah) hingga <code>D</code> (tertinggi).</li>
  <li>Fungsi kemudi, rem, dan <em>airbag</em> umumnya menuntut tingkat keandalan tertinggi <code>ASIL D</code>.</li>
  <li>Mencakup seluruh siklus hidup: konsep, desain perangkat keras/lunak, pengujian, hingga produksi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tiga faktor penentu <em>ASIL</em>: tingkat keparahan cedera (<em>Severity</em>), peluang paparan (<em>Exposure</em>), dan kemampuan kendali pengemudi (<em>Controllability</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Identifikasi potensi bahaya elektronik sejak tahap konsep. (2) Terapkan arsitektur pengawasan silang (<em>watchdogs/redundancy</em>). (3) Lakukan pengujian ketat terhadap kondisi gagal sensor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lampu baca kabin memiliki <code>Severity = 0</code> (<em>QM</em>, tidak butuh <em>ASIL</em>), sedangkan pengaktifan rem sepihak tanpa perintah saat melaju <code>100 km/jam</code> masuk kategori <code>ASIL D</code>. Latihan: Mengapa <em>ASIL</em> memakai pengujian dan dokumentasi jauh lebih ketat pada <em>ASIL D</em>? Jawaban: karena kegagalannya berpotensi menyebabkan cedera fatal dengan peluang kendali rendah.</p>

<h4>Batas Cakupan</h4>
<p>Pengantar konsep keselamatan fungsional elektronik otomotif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.D dan menyiapkan dasar menuju Subbab 12.A. Merujuk Bosch (2022) bagian Functional Safety (ISO 26262).</p>

<h4>Kesalahan umum</h4>
<p>Mengubah perangkat lunak kontrol mesin atau rem dengan modifikasi liar tanpa uji keselamatan sistem.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Alur Pengembangan Produk Kendaraan (V-Model)</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah alur pengembangan produk kendaraan (v-model) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Siklus Hidup Konsep hingga Produksi Massal (SOP)</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.A memeriksa memetakan perjalanan <code>3–4 tahun</code> merancang kendaraan baru dari sketsa awal hingga pabrik berjalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan perjalanan <code>3–4 tahun</code> merancang kendaraan baru dari sketsa awal hingga pabrik berjalan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tahap 1: riset pasar, konsep target biaya, dan <em>clay model/styling</em>.</li>
  <li>Tahap 2: desain rekayasa <em>CAD</em>, simulasi <em>CAE</em>, dan pembangunan prototipe (<em>mule/alpha/beta</em>).</li>
  <li>Tahap 3: validasi jalan raya, uji tabrak, dan sertifikasi homologasi.</li>
  <li>Tahap 4: persiapan lini pabrik (<em>tooling/trial</em>) menuju <em>Start of Production (SOP)</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Biaya perubahan desain: memperbaiki masalah di tahap konsep jauh (<code>10–100×</code>) lebih murah daripada setelah <em>tooling</em> baja pabrik dibuat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kunci spesifikasi target sejak awal (<em>design freeze</em>). (2) Gunakan <em>stage-gate review</em> di tiap fase. (3) Libatkan tim manufaktur sejak tahap desain (<em>DFM</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Program kendaraan baru membutuhkan <code>36 bulan</code> dari konsep hingga <em>SOP</em>: <code>9 bulan</code> konsep, <code>15 bulan</code> desain & simulasi, <code>8 bulan</code> uji & homologasi, serta <code>4 bulan</code> percobaan lini pabrik. Latihan: Berapa persen waktu proyek yang dihabiskan pada fase desain & simulasi? Jawaban: <code>15 / 36 = 41,7%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Tahapan makro siklus pengembangan kendaraan bermotor.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.E dan menyiapkan dasar menuju Subbab 12.B. Merujuk Bosch (2022) bagian Vehicle Development.</p>

<h4>Kesalahan umum</h4>
<p>Mengubah bentuk pintu atau bodi setelah cetakan baja (<em>stamping die</em>) bernilai miliaran rupiah sudah selesai dibuat.</p>

</details>

<details>
<summary><h3>B. Simulasi Virtual CAD dan CAE Sebelum Membuat Prototipe</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.B memeriksa menjelaskan bagaimana perangkat lunak memangkas jumlah unit uji fisik mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana perangkat lunak memangkas jumlah unit uji fisik mahal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>CAD</em> (<em>Computer-Aided Design</em>): pemodelan 3D akurat dan pengecekan benturan ruang kemasan (<em>packaging</em>).</li>
  <li><em>CAE</em> (<em>Computer-Aided Engineering</em>): simulasi kekuatan struktur (<em>FEA</em>), aliran udara (<em>CFD</em>), dan uji tabrak virtual.</li>
  <li>Memungkinkan puluhan iterasi perbaikan dalam hitungan hari dibanding menunggu prototipe berbulan-bulan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip bijak simulasi: <em>CAE</em> mempercepat penyaringan desain, namun validasi fisik akhir tetap wajib sebelum produksi massal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Validasi model simulasi menggunakan data uji komponen nyata. (2) Uji berbagai skenario beban ekstrem secara virtual. (3) Cetak prototipe hanya untuk desain pemenang.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrikan memangkas jumlah mobil prototipe uji tabrak awal dari <code>24</code> unit (nilai <code>Rp24 miliar</code>) menjadi <code>10</code> unit (<code>Rp10 miliar</code>) berkat korelasi simulasi <em>FEA</em> yang baik. Latihan: Berapa persen penghematan biaya prototipe uji awal? Jawaban: <code>(24 - 10) / 24 = 58,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Peran rekayasa digital dalam mempercepat pengembangan produk.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.A dan menyiapkan dasar menuju Subbab 12.C. Merujuk Bosch (2022) bagian Simulation & Development Methods.</p>

<h4>Kesalahan umum</h4>
<p>Mengandalkan hasil simulasi komputer <code>100%</code> tanpa memverifikasi dengan uji jalan dan uji tabrak nyata.</p>

</details>

<details>
<summary><h3>C. Manajemen Persyaratan dan Pengendalian Perubahan (ECO)</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.C memeriksa menjaga agar ratusan insinyur lintas disiplin tetap bekerja pada spesifikasi versi yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga agar ratusan insinyur lintas disiplin tetap bekerja pada spesifikasi versi yang sama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap keputusan desain dicatat melalui <em>Engineering Change Order (ECO)</em>.</li>
  <li>Periksa dampak berantai: perubahan <code>1</code> braket dapat mengubah jalur kabel, bobot, biaya, dan <em>tooling</em>.</li>
  <li>Klasifikasikan perubahan: minor (tidak memengaruhi keamanan/regulasi) vs mayor (wajib uji ulang).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip pengendalian: tidak boleh ada perubahan komponen produksi tanpa persetujuan lintas fungsi dan nomor <em>ECO</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan sistem <em>PLM</em> (<em>Product Lifecycle Management</em>) terpusat. (2) Evaluasi biaya dan jadwal sebelum menyetujui <em>ECO</em>. (3) Komunikasikan tanggal potong produksi (<em>cut-off date</em>) ke pemasok.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam <code>1</code> tahun menjelang <em>SOP</em>, proyek menerima <code>400</code> usulan <em>ECO</em>; <code>320</code> disetujui setelah kajian dampak, sedangkan <code>80</code> ditolak atau ditunda ke versi <em>facelift</em> agar jadwal peluncuran tidak molor. Latihan: Berapa persen tingkat penerimaan <em>ECO</em> tersebut? Jawaban: <code>320 / 400 = 80,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Tata kelola perubahan desain di industri otomotif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.B dan menyiapkan dasar menuju Subbab 12.D. Merujuk Bosch (2022) bagian Quality & Project Management.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan insinyur mengubah desain di lantai pabrik secara lisan tanpa mencatatkannya di <em>ECO</em>.</p>

</details>

<details>
<summary><h3>D. Peran Model-V dalam Integrasi Hardware dan Software</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.D memeriksa memvisualisasikan keseimbangan antara dekomposisi desain (sisi kiri) dan verifikasi pengujian (sisi kanan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memvisualisasikan keseimbangan antara dekomposisi desain (sisi kiri) dan verifikasi pengujian (sisi kanan).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sisi kiri turun dari kebutuhan kendaraan -> arsitektur sistem -> komponen detail.</li>
  <li>Sisi kanan naik dari uji komponen -> uji subsistem -> uji integrasi kendaraan penuh.</li>
  <li>Setiap tingkat desain memiliki pasangan uji langsung untuk membuktikan kesesuaiannya.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keunggulan <em>Model-V</em>: mencegah penemuan kesalahan spesifikasi besar tepat saat mobil sudah siap jual.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tulis kriteria lulus uji bersamaan saat menulis kebutuhan desain. (2) Uji <em>HIL</em> (<em>Hardware-in-the-Loop</em>) untuk <em>ECU</em> sebelum masuk mobil nyata. (3) Tutup semua temuan sebelum rilis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pengujian <em>ECU</em> rem memakai <em>HIL</em> dapat mensimulasikan <code>500</code> skenario jalan licin dalam <code>1</code> malam secara aman sebelum diuji di trek fisik berisiko. Latihan: Sisi mana dari <em>Model-V</em> yang mencakup uji jalan kendaraan penuh? Jawaban: bagian paling atas sisi kanan (<em>validation</em>).</p>

<h4>Batas Cakupan</h4>
<p>Kerangka kerja integrasi <em>systems engineering Model-V</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.C dan menyiapkan dasar menuju Subbab 12.E. Merujuk Bosch (2022) bagian Systems Engineering.</p>

<h4>Kesalahan umum</h4>
<p>Menunda penulisan rencana pengujian sampai seluruh perangkat lunak selesai dibuat.</p>

</details>

<details>
<summary><h3>E. Design for Manufacturing (DFM) dan Kesiapan Lini Perakitan</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.E memeriksa memastikan kendaraan yang dirancang indah di komputer juga mudah, cepat, dan konsisten dirakit di pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan kendaraan yang dirancang indah di komputer juga mudah, cepat, dan konsisten dirakit di pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kurangi jumlah variasi baut dan jenis pengikat (<em>fastener standardisation</em>).</li>
  <li>Rancang soket listrik anti-terbalik (<em>poka-yoke</em>) agar operator tak salah colok.</li>
  <li>Pastikan ruang tangan dan alat torsi cukup untuk menjangkau titik perakitan dalam waktu <em>takt time</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ukuran efisiensi perakitan: penurunan waktu <em>takt time</em> beberapa detik per mobil menghemat ribuan jam kerja setahun.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Lakukan simulasi ergonomi perakitan virtual. (2) Uji rakit percontohan (<em>pilot build</em>) bersama operator garis produksi. (3) Standarkan torsi dan alat pengencang.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika pabrik merakit <code>100.000</code> mobil/tahun, memangkas <code>1</code> buah klip dan <code>10 detik</code> kerja per mobil menghemat <code>1.000.000 detik</code> (<code>≈ 278 jam kerja</code>) per tahun serta biaya material ratusan juta rupiah. Latihan: Berapa menit total waktu yang dihemat pada <code>100.000</code> unit? Jawaban: <code>278 × 60 ≈ 16.667 menit</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prinsip kemudahan manufaktur dan pencegahan salah rakit.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.D dan menyiapkan dasar menuju Subbab 13.A. Merujuk Bosch (2022) bagian Production.</p>

<h4>Kesalahan umum</h4>
<p>Merancang komponen indah yang mustahil dijangkau kunci torsi di jalur perakitan cepat.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Pengujian dan Validasi Kendaraan (Proving Ground)</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah pengujian dan validasi kendaraan (proving ground) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Pengujian Ketahanan (Durability) dan Jalan Rusak</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.A memeriksa membuktikan kendaraan sanggup bertahan <code>150.000–250.000 km</code> tanpa retak rangka maupun kegagalan dini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kendaraan sanggup bertahan <code>150.000–250.000 km</code> tanpa retak rangka maupun kegagalan dini.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji dipercepat (<em>accelerated durability</em>) di lintasan berbatu, bergelombang, dan tanjakan curam.</li>
  <li>Simulasi <em>4-post shaker rig</em> menggetarkan suspensi ribuan jam di laboratorium.</li>
  <li>Sasaran utama: mengungkap kelelahan las (<em>fatigue</em>) sasis sebelum mobil dijual ke konsumen.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Faktor percepatan uji: <code>1 km</code> di lintasan uji berat setara <code>5–10 km</code> jalan raya kota normal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pasang <em>strain gauge</em> pada titik kritis sasis. (2) Jalankan siklus beban penuh berulang. (3) Periksa retak awal menggunakan uji <em>dye penetrant</em> setiap interval tertentu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebanyak <code>20.000 km</code> di lintasan rusak berfaktor percepatan <code>8×</code> mensimulasikan beban lelah setara <code>160.000 km</code> penggunaan normal. Latihan: Berapa jarak uji yang dibutuhkan untuk mensimulasikan <code>200.000 km</code> pada faktor <code>8×</code>? Jawaban: <code>200.000 / 8 = 25.000 km</code>.</p>

<h4>Batas Cakupan</h4>
<p>Metode pengujian ketahanan struktur dan suspensi kendaraan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.E dan menyiapkan dasar menuju Subbab 13.B. Merujuk Bosch (2022) bagian Testing & Validation.</p>

<h4>Kesalahan umum</h4>
<p>Menjual kendaraan baru hanya setelah uji jalan mulus <code>5.000 km</code> di sekitar pabrik.</p>

</details>

<details>
<summary><h3>B. Uji Iklim Ekstrem: Panas Tropis, Hujan Deras, dan Genangan</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.B memeriksa memastikan sistem pendinginan, <em>AC</em>, dan kelistrikan tahan menghadapi kondisi alam berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan sistem pendinginan, <em>AC</em>, dan kelistrikan tahan menghadapi kondisi alam berat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji <em>heat soak</em>: memarkir mobil di terik matahari lalu langsung menyalakan <em>AC</em> di kemacetan tanjakan.</li>
  <li>Uji hujan buatan (<em>shower test</em>): memverifikasi tidak ada kebocoran air ke kabin atau kotak sekring.</li>
  <li>Uji <em>wading</em> (lintas genangan): menguji batas ketinggian air aman untuk <em>intake</em> udara dan baterai <em>EV</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ambang genangan aman mobil penumpang <em>MPV/SUV</em>: umumnya <code>300–500 mm</code> pada kecepatan sangat pelan (<code>&lt; 10 km/jam</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pantau suhu <em>coolant</em>, oli transmisi, dan baterai saat uji tanjakan suhu ambien <code>40 °C</code>. (2) Periksa kekedapan pintu dan bagasi setelah semprotan air bertekanan. (3) Catat tegangan isolasi <em>EV</em> pasca-uji genangan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat uji <em>wading</em> kedalaman <code>400 mm</code>, mobil dengan <em>ground clearance</em> <code>200 mm</code> merendam setengah bodi bawah (<code>200 mm</code> di atas lantai kolong). Semua konektor bawah wajib bertingkat proteksi tinggi (<code>IP67/IP6K9K</code>). Latihan: Berapa selisih aman bila tinggi lubang udara <em>intake</em> berada di <code>700 mm</code>? Jawaban: <code>700 - 400 = 300 mm</code>.</p>

<h4>Batas Cakupan</h4>
<p>Validasi ketahanan kendaraan terhadap iklim dan genangan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.A dan menyiapkan dasar menuju Subbab 13.C. Merujuk Bosch (2022) bagian Environmental Testing.</p>

<h4>Kesalahan umum</h4>
<p>Melakukan uji lintas banjir dengan kecepatan tinggi sehingga gelombang air menerobos masuk ruang mesin.</p>

</details>

<details>
<summary><h3>C. Uji Dinamika Kendaraan: Slalom, Moose Test, dan Pengereman</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.C memeriksa menguji batas kendali kendaraan pada manuver darurat untuk mencegah tergelincir atau terguling.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji batas kendali kendaraan pada manuver darurat untuk mencegah tergelincir atau terguling.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Moose test</em> (<em>ISO 3888-2</em>): manuver pindah jalur ganda mendadak menghindari rintangan.</li>
  <li>Uji pengereman lurus dan tikungan: mengukur jarak henti, kestabilan arah, serta suhu <em>brake fade</em>.</li>
  <li>Uji <em>steady-state circle</em>: mengonfirmasi karakter <em>understeer</em> aman.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Batas lulus praktis <em>moose test</em> mobil penumpang modern umumnya sekitar <code>&gt;= 72–77 km/jam</code> tanpa melintir atau mengangkat dua roda berlebihan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Lakukan uji di lintasan tertutup bersama pengemudi uji terlatih. (2) Pasang penyangga anti-guling (<em>outrigger</em>) saat menguji <em>SUV</em> tinggi. (3) Kalibrasi <em>ESC</em> berdasarkan data sensor <em>yaw/lateral</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua <em>SUV</em> diuji <em>moose test</em>: Model A stabil pada <code>76 km/jam</code>, sedangkan Model B mulai kehilangan kendali pada <code>66 km/jam</code> (<code>-10 km/jam</code>). Tuning <em>anti-roll bar</em> dan <em>ESC</em> wajib diperbaiki pada Model B sebelum <em>SOP</em>. Latihan: Hitung selisih persentase kecepatan lulus Model A dibanding B! Jawaban: <code>(76 - 66) / 66 = 15,2%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Metode uji keselamatan aktif dan manuver darurat.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.B dan menyiapkan dasar menuju Subbab 13.D. Merujuk Gillespie (2021) Bab 6 dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan uji pindah jalur mendadak saat kondisi muatan penuh penumpang.</p>

</details>

<details>
<summary><h3>D. Uji Tabrak (Crash Test) dan Penilaian Bintang Keselamatan</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.D memeriksa mengukur kinerja nyata <em>crumple zone</em>, sabuk pengaman, dan <em>airbag</em> melindungi boneka uji (<em>dummy</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur kinerja nyata <em>crumple zone</em>, sabuk pengaman, dan <em>airbag</em> melindungi boneka uji (<em>dummy</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji standar <em>NCAP</em> (<em>ASEAN NCAP, Euro NCAP</em>): tabrak depan (<em>frontal offset</em>), samping (<em>side impact</em>), tiang samping, dan pejalan kaki.</li>
  <li>Sensor di dalam <em>dummy</em> mencatat gaya tekan kepala, leher, dada, dan kaki.</li>
  <li>Penilaian bintang (1 hingga 5 bintang) menggabungkan perlindungan dewasa, anak, dan fitur <em>ADAS</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Skor tinggi (<em>5 bintang</em>) menuntut keseimbangan antara struktur bodi kaku-terkendali dan fitur pencegah tabrakan aktif.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jalankan uji awal di pabrik (<em>in-house</em>) untuk korelasi <em>CAE</em>. (2) Lakukan uji resmi lembaga independen. (3) Pastikan tidak ada kebocoran bahan bakar atau api baterai pasca-benturan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Uji <em>frontal offset</em> <em>ASEAN NCAP</em> dilakukan pada kecepatan <code>64 km/jam</code> (<code>17,8 m/s</code>) menabrak penghalang deformasi yang mewakili mobil lain. Energi kinetik mobil <code>1.500 kg</code> adalah <code>0,5 × 1.500 × 17,8² ≈ 237,6 kJ</code>. Latihan: Berapa persen lebih tinggi energi pada <code>64 km/jam</code> dibanding <code>50 km/jam</code>? Jawaban: <code>(64/50)² - 1 = +63,8%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prosedur dan makna penilaian uji tabrak <em>NCAP</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.C dan menyiapkan dasar menuju Subbab 13.E. Merujuk Bosch (2022) bagian Passive Safety Testing.</p>

<h4>Kesalahan umum</h4>
<p>Menilai keamanan mobil hanya dari ketebalan bunyi ketokan pelat pintu bagian luar.</p>

</details>

<details>
<summary><h3>E. Uji Emisi, Konsumsi Energi, dan Korelasi Dunia Nyata</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.E memeriksa mengukur gas buang dan konsumsi energi memakai siklus uji standar untuk transparansi konsumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur gas buang dan konsumsi energi memakai siklus uji standar untuk transparansi konsumen.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Siklus uji global umum: <em>WLTP</em> (lebih realistis dan dinamis), <em>NEDC</em> (lama), atau <em>EPA</em>.</li>
  <li>Dilakukan di atas <em>chassis dynamometer</em> dalam ruangan suhu terkendali.</li>
  <li>Pada <em>EV</em>, uji mengukur jarak tempuh sekaligus efisiensi pengisian ulang.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Perbedaan nyata: konsumsi jalan tol/macet harian umumnya <code>10–20%</code> lebih boros dari angka laboratorium.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan bobot dan <em>C_d</em> sesuai varian produksi. (2) Uji sampel berkala dari lini pabrik (<em>Conformity of Production</em>). (3) Edukasi konsumen soal variasi akibat gaya berkendara dan <em>AC</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil yang mencatat konsumsi <code>18 km/L</code> di laboratorium <em>WLTP</em> biasanya menghasilkan <code>14,5–16,0 km/L</code> di kemacetan Jakarta (<code>-11%</code> hingga <code>-19%</code>). Latihan: Jika konsumsi nyata <code>15 km/L</code> dan tangki <code>45 L</code>, berapa estimasi jarak maksimum sebelum kosong? Jawaban: <code>45 × 15 = 675 km</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prosedur pengujian standar konsumsi bahan bakar dan emisi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.D dan menyiapkan dasar menuju Subbab 14.A. Merujuk Bosch (2022) bagian Exhaust Emissions.</p>

<h4>Kesalahan umum</h4>
<p>Mengharapkan angka konsumsi iklan laboratorium tercapai saat mobil macet total dengan <em>AC</em> penuh.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Regulasi Teknis dan Homologasi Kendaraan (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab 14 membedah regulasi teknis dan homologasi kendaraan (pengantar) dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Apa Itu Homologasi (Type Approval) Sebelum Kendaraan Dijual</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.A memeriksa menjelaskan kewajiban pembuktian resmi bahwa setiap model baru memenuhi aturan keselamatan dan lingkungan negara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kewajiban pembuktian resmi bahwa setiap model baru memenuhi aturan keselamatan dan lingkungan negara.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Type Approval</em>: sertifikasi satu tipe kendaraan mewakili seluruh unit produksi massal berikutnya.</li>
  <li>Mencakup puluhan item: rem, lampu, sabuk pengaman, kaca, klakson, spion, dimensi, dan emisi.</li>
  <li>Tanpa sertifikat lulus uji tipe, kendaraan tidak diizinkan didaftarkan untuk jalan raya umum.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pengawasan berkelanjutan: pabrikan juga wajib menjaga kesesuaian unit pabrik (<em>Conformity of Production/CoP</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Petakan daftar regulasi negara tujuan sejak tahap konsep. (2) Jadwalkan uji resmi <code>6–9 bulan</code> sebelum peluncuran. (3) Simpan berkas bukti teknis seluruh komponen bersertifikat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bila satu model kendaraan harus memenuhi <code>40</code> butir uji teknis wajib dan <code>38</code> sudah lulus, persentase kesiapan dokumen adalah <code>38 / 40 = 95,0%</code>. Peluncuran tetap tertunda sampai <code>2</code> butir tersisa lulus penuh. Latihan: Mengapa <code>95%</code> tidak cukup untuk izin edar? Jawaban: karena seluruh syarat keselamatan wajib bersifat mutlak (<code>100%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Konsep dasar sertifikasi kelaikan tipe kendaraan bermotor.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.E dan menyiapkan dasar menuju Subbab 14.B. Merujuk Bosch (2022) bagian Legal Requirements & Regulations.</p>

<h4>Kesalahan umum</h4>
<p>Merancang kendaraan tanpa memeriksa aturan tinggi lampu atau lebar maksimum hingga gagal uji tipe.</p>

</details>

<details>
<summary><h3>B. Standar Emisi Euro dan Transisi Bahan Bakar</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.B memeriksa merangkum perkembangan batas gas buang kendaraan bermotor (<em>CO, HC, NOx, PM</em>) di industri global dan Indonesia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum perkembangan batas gas buang kendaraan bermotor (<em>CO, HC, NOx, PM</em>) di industri global dan Indonesia.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap lonjakan tingkat <em>Euro</em> (<em>Euro 2 -> Euro 4 -> Euro 5/6</em>) memangkas tajam batas polutan beracun.</li>
  <li>Pemenuhan <em>Euro 4+</em> menuntut kualitas bahan bakar sulfur rendah agar <em>catalytic converter</em> dan <em>DPF</em> tidak cepat rusak.</li>
  <li>Transisi bertahap menyesuaikan kesiapan kilang minyak dan armada niaga nasional.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kaitan bahan bakar dan mesin: sulfur tinggi dalam solar dapat menyumbat dan meracuni komponen pengolah gas buang modern.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Selaraskan spesifikasi mesin dengan kualitas bahan bakar lokal. (2) Pastikan program perawatan filter (<em>DPF/AdBlue</em>) mudah diakses. (3) Pantau regulasi lokal terbaru.</p>

<h4>Contoh &amp; latihan</h4>
<p>Penurunan batas sulfur bahan bakar diesel dari <code>500 ppm</code> menjadi <code>50 ppm</code> memangkas kandungan sulfur sebesar <code>(500 - 50) / 500 = 90,0%</code>, memungkinkan sistem penyaring modern bekerja awet. Latihan: Berapa kali lebih rendah kadar <code>50 ppm</code> dibanding <code>500 ppm</code>? Jawaban: <code>10×</code> lebih rendah.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran umum standar emisi dan kesesuaian bahan bakar.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.A dan menyiapkan dasar menuju Subbab 14.C. Merujuk Bosch (2022) bagian Exhaust Emissions Legislation.</p>

<h4>Kesalahan umum</h4>
<p>Memakai solar bersulfur tinggi berulang kali pada mesin diesel <em>Euro 4</em> hingga sistem <em>exhaust</em> mampat.</p>

</details>

<details>
<summary><h3>C. Uji Tipe (SUT) dan Uji Berkala (KIR) di Konteks Indonesia</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.C memeriksa memperkenalkan perbedaan pengujian awal model baru dengan pengujian kelaikan jalan armada niaga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan perbedaan pengujian awal model baru dengan pengujian kelaikan jalan armada niaga.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sertifikat Uji Tipe (<em>SUT</em>): dilakukan sekali per varian model baru oleh pemerintah sebelum dipasarkan.</li>
  <li>Uji Berkala (<em>KIR</em>): wajib tiap <code>6 bulan</code> untuk angkutan barang dan penumpang umum demi menjaga rem, lampu, dan emisi.</li>
  <li>Modifikasi dimensi bak truk atau <em>over-dimension/over-load</em> (<em>ODOL</em>) melanggar kelaikan jalan dan membahayakan pengereman.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tujuan bersama: memastikan tidak hanya mobil baru yang aman, tetapi juga kendaraan niaga berumur <code>&gt; 5 tahun</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Simpan salinan <em>SUT/SRUT</em> untuk registrasi kendaraan. (2) Jadwalkan uji <em>KIR</em> jauh sebelum masa berlaku habis. (3) Patuhi batas beban maksimum (<em>JBI</em>) di jalan raya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Truk yang memaksakan muatan <code>50%</code> di atas batas <em>JBI</em> meningkatkan energi kinetik pengereman sebesar <code>50%</code> sekaligus melipatgandakan keausan kampas dan risiko pecah ban. Latihan: Jika batas muatan resmi <code>8 ton</code> dan truk membawa <code>12 ton</code>, berapa persen kelebihan muatan (<em>overload</em>)? Jawaban: <code>(12 - 8) / 8 = 50,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Konteks pengantar uji tipe dan uji berkala di Indonesia.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.B dan menyiapkan dasar menuju Subbab 14.D. Merujuk konteks regulasi transportasi jalan raya Indonesia (periksa aturan terbaru Kemenhub).</p>

<h4>Kesalahan umum</h4>
<p>Mengubah sasis atau menambah panjang bak truk tanpa proses uji tipe ulang yang sah.</p>

</details>

<details>
<summary><h3>D. Standar Keselamatan Baterai dan Pengisian EV</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.D memeriksa menjelaskan syarat khusus keselamatan kendaraan listrik terkait benturan, air, dan bahaya termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan syarat khusus keselamatan kendaraan listrik terkait benturan, air, dan bahaya termal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Uji keselamatan baterai meliputi: getaran, guncangan mekanis, api eksternal, <em>overcharge</em>, hubung singkat, dan perendaman air.</li>
  <li>Konektor pengisian (<em>Type 2 AC / CCS2 DC</em>) dilengkapi penguncian komunikasi sebelum arus besar mengalir.</li>
  <li>Peringatan suara buatan (<em>AVAS</em>) wajib di kecepatan rendah (<code>&lt; 20–30 km/jam</code>) agar pejalan kaki sadar ada <em>EV</em> melintas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip aman <em>charging</em>: tidak ada tegangan berbahaya pada pin colokan sampai mobil dan <em>charger</em> selesai <em>handshake</em> digital.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan <em>wallbox</em> bersertifikat dengan <em>grounding</em> baik. (2) Hindari menggunakan kabel ekstensi rumah biasa untuk arus tinggi kontinu. (3) Pastikan label peringatan <em>EV</em> jelas bagi petugas pemadam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pengisian cepat <em>DC</em> pada <code>400 V</code> dan daya <code>100 kW</code> mengalirkan arus sebesar <code>100.000 / 400 = 250 A</code>. Dengan arsitektur <code>800 V</code>, arus yang sama turun setengahnya menjadi <code>125 A</code>, mengurangi panas kabel hingga <code>4×</code> lipat (<code>I²R</code>). Latihan: Berapa perbandingan rugi panas kabel <code>800 V</code> vs <code>400 V</code>? Jawaban: <code>(125/250)² = 0,25</code> (<code>75%</code> lebih rendah).</p>

<h4>Batas Cakupan</h4>
<p>Pengantar regulasi dan keselamatan pengisian <em>EV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.C dan menyiapkan dasar menuju Subbab 14.E. Merujuk Bosch (2022) bagian Electromobility Safety.</p>

<h4>Kesalahan umum</h4>
<p>Mengisi daya mobil listrik berjam-jam memakai stopkontak rumah longgar tanpa pengaman arus bocor.</p>

</details>

<details>
<summary><h3>E. Penarikan Kembali Produk (Recall) dan Tanggung Jawab Pabrikan</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.E memeriksa menunjukkan bagaimana sistem mutu industri menangani cacat keselamatan yang ditemukan setelah mobil beredar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana sistem mutu industri menangani cacat keselamatan yang ditemukan setelah mobil beredar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Safety recall</em>: perbaikan gratis oleh pabrikan untuk masalah yang mengancam keselamatan meski garansi sudah habis.</li>
  <li>Nomor rangka (<em>VIN</em>) melacak tepat kelompok produksi yang terdampak.</li>
  <li>Transparansi <em>recall</em> menandakan kematangan sistem mutu, bukan kelemahan semata.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Cakupan perbaikan: diukur dari <em>completion rate</em> (persentase unit beredar yang sudah datang diperbaiki).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa status <em>VIN</em> secara berkala di situs resmi merek. (2) Lakukan pembaruan perangkat lunak/perangkat keras segera saat dipanggil. (3) Dokumentasikan perbaikan untuk riwayat jual kembali.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>10.000</code> unit terdampak kampanye <em>recall</em> pompa bahan bakar, <code>8.500</code> unit sudah diperbaiki dalam <code>12 bulan</code> (<code>completion rate = 85,0%</code>). Latihan: Berapa unit yang masih perlu dihubungi ulang? Jawaban: <code>10.000 - 8.500 = 1.500</code> unit.</p>

<h4>Batas Cakupan</h4>
<p>Mekanisme kampanye <em>recall</em> dan ketertelusuran <em>VIN</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.D dan menyiapkan dasar menuju Subbab 15.A. Merujuk Bosch (2022) bagian Quality Management.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan surat panggilan <em>recall</em> keselamatan karena mobil terasa masih nyaman dipakai.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Rantai Pasok, Manufaktur, dan Standar Mutu Otomotif</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membedah rantai pasok, manufaktur, dan standar mutu otomotif dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Empat Bengkel Utama di Pabrik Perakitan Kendaraan</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.A memeriksa memetakan alur fisik pembentukan mobil dari lembaran baja hingga kendaraan siap uji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan alur fisik pembentukan mobil dari lembaran baja hingga kendaraan siap uji.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Stamping (Press Shop)</em>: mencetak pelat baja menjadi panel pintu, atap, dan kap.</li>
  <li><em>Welding (Body Shop)</em>: menyambung ratusan panel dengan robot las menjadi <em>Body-in-White</em>.</li>
  <li><em>Painting (Paint Shop)</em>: pelapisan anti-karat (<em>ED-coat</em>) dan pengecatan akhir.</li>
  <li><em>Final Assembly</em>: memasang kabel, mesin, kursi, roda, serta mengisi cairan lalu uji akhir (<em>EOL</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Urutan tak terbalik: setiap cacat di <em>stamping/welding</em> yang lolos ke <em>assembly</em> berbiaya jauh lebih mahal untuk diperbaiki.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Terapkan kendali mutu di gerbang keluar tiap bengkel. (2) Sinkronkan aliran ban berjalan (<em>conveyor</em>) tanpa penumpukan berlebih. (3) Jalankan <em>end-of-line test</em> (<code>rem, lampu, spooring, bocor air</code>) pada <code>100%</code> mobil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah pabrik dengan <em>takt time</em> <code>60 detik</code> menghasilkan <code>60</code> mobil/jam. Dalam <code>2 shift</code> (<code>15 jam</code> efektif/hari), kapasitas hariannya adalah <code>60 × 15 = 900</code> mobil/hari. Latihan: Berapa produksi tahunan bila beroperasi <code>250 hari/tahun</code>? Jawaban: <code>900 × 250 = 225.000</code> mobil/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Alur proses inti pabrik perakitan otomotif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.E dan menyiapkan dasar menuju Subbab 15.B. Merujuk Bosch (2022) bagian Manufacturing Processes.</p>

<h4>Kesalahan umum</h4>
<p>Memaksa lini <em>final assembly</em> terus berjalan saat cacat las struktural terdeteksi tanpa menghentikan jalur.</p>

</details>

<details>
<summary><h3>B. Konsep CKD, IKD, dan CBU pada Industri Otomotif Indonesia</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.B memeriksa membedakan tiga skema perakitan dan impor kendaraan beserta dampaknya pada tingkat kandungan lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tiga skema perakitan dan impor kendaraan beserta dampaknya pada tingkat kandungan lokal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>CBU</em> (<em>Completely Built Up</em>): diimpor utuh siap jalan dari luar negeri.</li>
  <li><em>CKD</em> (<em>Completely Knocked Down</em>): diimpor terurai penuh lalu dilas, dicat, dan dirakit di Indonesia.</li>
  <li><em>IKD</em> (<em>Incompletely Knocked Down</em>): sebagian modul datang terakit untuk meringkas proses lokal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dampak industri: produksi <em>CKD</em> mendorong tumbuhnya pemasok lokal (<em>Tier 1–3</em>), lapangan kerja, dan ketersediaan suku cadang lebih murah.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan struktur tarif dan biaya logistik tiap skema. (2) Evaluasi tingkat kandungan dalam negeri (<em>TKDN</em>) yang dicapai. (3) Pastikan kualitas lokal setara standar global merek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kontainer <code>40 ft</code> umumnya hanya muat <code>2–3</code> mobil utuh (<em>CBU</em>), sedangkan dalam bentuk terurai (<em>CKD</em>) dapat memuat setara <code>12–16</code> set bodi/komponen. Latihan: Berapa rasio efisiensi volume angkut <em>CKD</em> (<code>14</code> set) dibanding <em>CBU</em> (<code>2,5</code> unit)? Jawaban: <code>14 / 2,5 = 5,6×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Model rantai pasok <em>CBU, CKD,</em> dan <em>IKD</em> di Indonesia.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.A dan menyiapkan dasar menuju Subbab 15.C. Merujuk konteks manufaktur otomotif Indonesia dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Menganggap kendaraan rakitan lokal (<em>CKD</em>) otomatis kalah mutu dibanding impor utuh (<em>CBU</em>).</p>

</details>

<details>
<summary><h3>C. Struktur Pemasok Tier 1, Tier 2, dan Tier 3</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.C memeriksa menjelaskan pembagian kerja antara pabrikan kendaraan (<em>OEM</em>) dan jaringan pemasok komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pembagian kerja antara pabrikan kendaraan (<em>OEM</em>) dan jaringan pemasok komponen.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>OEM</em>: merancang arsitektur, merakit akhir, memvalidasi, dan memegang merek.</li>
  <li><em>Tier 1</em>: memasok modul besar langsung ke <em>OEM</em> (mis. sistem rem, lampu, kursi, baterai).</li>
  <li><em>Tier 2 & 3</em>: memasok sub-komponen (baut, <em>chip</em>, kabel) serta bahan baku (baja, karet, plastik).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip keterikatan mutu: satu cacat kecil di pemasok <em>Tier 3</em> (mis. karet sil) dapat melumpuhkan jalur produksi <em>OEM</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan standar mutu otomotif <em>IATF 16949</em> di seluruh rantai. (2) Terapkan jadwal <em>Just-in-Time</em> dengan cadangan aman komponen langka (<em>chip/semikonduktor</em>). (3) Lakukan audit berkala pemasok kritis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>1</code> mobil membutuhkan <code>30.000</code> bagian yang dipasok dari <code>150</code> pemasok <em>Tier 1</em>, keterlambatan <code>1</code> komponen sederhana saja cukup menghentikan pengiriman seluruh mobil bernilai ratusan juta rupiah. Latihan: Berapa rata-rata komponen per pemasok <em>Tier 1</em> (<code>30.000 / 150</code>)? Jawaban: <code>200</code> bagian/pemasok.</p>

<h4>Batas Cakupan</h4>
<p>Ekosistem pemasok berjenjang industri otomotif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.B dan menyiapkan dasar menuju Subbab 15.D. Merujuk Bosch (2022) bagian Supply Chain & Quality.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti pemasok komponen keselamatan hanya berdasarkan harga termurah tanpa audit mutu.</p>

</details>

<details>
<summary><h3>D. Peran Sistem Mutu IATF 16949 dan Traceability Suku Cadang</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.D memeriksa menjamin setiap unit komponen memiliki identitas asal <em>batch</em> bila terjadi investigasi lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjamin setiap unit komponen memiliki identitas asal <em>batch</em> bila terjadi investigasi lapangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>IATF 16949</em>: standar sistem manajemen mutu khusus rantai pasok otomotif (berbasis <em>ISO 9001</em>).</li>
  <li>Alat utama: <em>APQP, PPAP, FMEA, SPC,</em> dan <em>MSA</em>.</li>
  <li><em>Traceability</em>: menghubungkan <em>lot</em> bahan baku ke nomor seri <em>VIN</em> kendaraan tertentu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keuntungan <em>traceability</em>: mempersempit jumlah unit yang harus ditarik saat ditemukan cacat material pada satu <em>shift</em> pemasok.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat kode <em>batch</em> pada setiap paket pengiriman. (2) Gunakan <em>barcode/QR</em> saat pemasangan di jalur rakit. (3) Simpan rekaman minimal selama masa pakai kendaraan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <em>traceability</em> yang baik, cacat pengerasan baut pada <code>1</code> hari produksi hanya memicu <em>recall</em> <code>400</code> mobil yang benar-benar memakai <em>batch</em> itu, bukan seluruh <code>50.000</code> mobil produksi setahun. Latihan: Berapa persen pengurangan cakupan penarikan? Jawaban: <code>(50.000 - 400) / 50.000 = 99,2%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dasar manajemen mutu dan ketertelusuran produksi otomotif.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.C dan menyiapkan dasar menuju Subbab 15.E. Merujuk Bosch (2022) bagian Quality Assurance.</p>

<h4>Kesalahan umum</h4>
<p>Mencampur beberapa <em>batch</em> produksi tanpa label pemisah di gudang perakitan.</p>

</details>

<details>
<summary><h3>E. Ekonomi Sirkular, Daur Ulang Baterai, dan Akhir Masa Pakai (ELV)</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.E memeriksa menjelaskan tanggung jawab daur ulang material logam, plastik, dan baterai kendaraan bekas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan tanggung jawab daur ulang material logam, plastik, dan baterai kendaraan bekas.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kendaraan <em>ICE</em> modern memiliki tingkat daur ulang material logam dan kaca <code>&gt; 85%</code>.</li>
  <li>Baterai <em>EV</em> bekas tetap memiliki kapasitas <code>~70–80%</code> sehingga cocok dipakai ulang (<em>second life</em>) untuk penyimpanan listrik surya statis sebelum dilebur.</li>
  <li>Pemulihan <em>lithium, nikel,</em> dan <em>kobalt</em> mengurangi ketergantungan pada tambang baru.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Konsep desain ramah lingkungan: <em>Design for Disassembly</em> memudahkan pelepasan baterai dan pemilahan plastik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Rancang modul baterai dengan sambungan baut (hindari lem permanen berlebih). (2) Gunakan penanda jenis plastik di setiap panel. (3) Salurkan aki dan oli bekas ke pengolah berizin.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu baterai <em>EV</em> <code>60 kWh</code> yang turun ke kesehatan <code>75%</code> masih menyimpan <code>45 kWh</code>, cukup menyuplai listrik malam hari untuk sekitar <code>3–4</code> rumah tangga sederhana selama satu malam. Latihan: Berapa <code>kWh</code> kapasitas tersisa pada <code>75%</code> dari <code>60 kWh</code>? Jawaban: <code>0,75 × 60 = 45 kWh</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prinsip daur ulang dan penggunaan kedua baterai <em>EV</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.D dan menyiapkan dasar menuju Subbab 16.A. Merujuk Bosch (2022) bagian Sustainability & Recycling.</p>

<h4>Kesalahan umum</h4>
<p>Membuang aki asam-timbal atau baterai <em>lithium</em> bekas bersama sampah rumah tangga biasa.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Kendaraan Komersial, Truk Berat, dan Mesin Alat Berat</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membedah kendaraan komersial, truk berat, dan mesin alat berat dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Arsitektur Truk Berat: Sasis, Suspensi Daun, dan Rem Udara</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.A memeriksa membedakan struktur tangguh truk logistik dari mobil penumpang harian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan struktur tangguh truk logistik dari mobil penumpang harian.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sasis <em>ladder frame</em> profil <code>C</code> baja tebal untuk menahan lentur muatan puluhan ton.</li>
  <li>Suspensi <em>leaf spring</em> (pegas daun) tahan beban berat dan mudah diperbaiki di daerah terpencil.</li>
  <li>Rem udara tekan (<em>air brake</em>): memakai kompresor mesin; sangat kuat dan otomatis mengunci (<em>spring brake</em>) saat tekanan udara habis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Beda keselamatan <em>air brake</em>: pada mobil biasa, kehilangan tekanan hidrolik menghilangkan rem; pada truk, kehilangan udara justru mengerem roda agar aman.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa kekeringan tangki udara (<em>drain</em> air kondensasi rutin). (2) Pantau ketebalan kampas dan setelan <em>slack adjuster</em>. (3) Jaga disiplin distribusi beban sumbu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Truk menggunakan tekanan kerja udara <code>8–10 bar</code>. Jika tekanan jatuh di bawah <code>4,5 bar</code>, pegas pengunci darurat otomatis menekan rem roda belakang. Latihan: Berapa selisih tekanan kerja normal (<code>8,5 bar</code>) ke batas kunci darurat (<code>4,5 bar</code>)? Jawaban: <code>8,5 - 4,5 = 4,0 bar</code>.</p>

<h4>Batas Cakupan</h4>
<p>Fitur teknis inti arsitektur truk niaga berat.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.E dan menyiapkan dasar menuju Subbab 16.B. Merujuk Bosch (2022) bagian Commercial Vehicles.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan pembuangan air kondensasi dari tangki udara rem truk hingga katup berkarat dan macet.</p>

</details>

<details>
<summary><h3>B. Mesin Alat Berat: Ekskavator, Dozer, dan Dump Truck Tambang</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.B memeriksa memperkenalkan peran sistem hidrolik tekanan tinggi dan penggerak rantai pada alat berat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan peran sistem hidrolik tekanan tinggi dan penggerak rantai pada alat berat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Ekskavator memakai mesin diesel penggerak pompa hidrolik tekanan tinggi (<code>300–350 bar</code>) untuk menggerakkan <em>boom, arm, bucket</em> dan motor <em>travel</em>.</li>
  <li>Sistem <em>undercarriage</em> rantai (<em>crawler track</em>) menyebarkan beban puluhan ton ke area tanah luas agar tidak amblas.</li>
  <li><em>Dump truck</em> tambang raksasa kerap memakai penggerak <em>diesel-electric</em> (mesin diesel memutar generator untuk motor roda).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tekanan tanah (<em>ground pressure</em>): $$p = \frac{W}{A_{\text{kontak}}}$$ dengan luas tapak $A &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa selang hidrolik dari retak/rembesan (bahaya injeksi kulit tekanan tinggi). (2) Pantau kebersihan oli hidrolik lewat analisis berkala. (3) Jaga ketegangan rantai <em>track</em> sesuai medan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ekskavator bermassa <code>20 ton</code> (<code>196.200 N</code>) memiliki dua <em>track</em> dengan luas kontak total <code>4,0 m²</code>. Tekanan tanahnya hanya <code>49,1 kPa</code> (<code>~0,49 bar</code>), lebih kecil daripada tekanan injakan kaki manusia dewasa! Latihan: Jika lebar <em>track</em> dipersempit sehingga luas kontak turun jadi <code>3,0 m²</code>, berapa tekanan tanah barunya? Jawaban: <code>196.200 / 3,0 = 65,4 kPa</code>.</p>

<h4>Batas Cakupan</h4>
<p>Gambaran umum arsitektur hidrolik dan <em>undercarriage</em> alat berat.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.A dan menyiapkan dasar menuju Subbab 16.C. Merujuk konteks teknik alat berat dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Memeriksa kebocoran selang hidrolik <code>350 bar</code> memakai tangan telanjang.</p>

</details>

<details>
<summary><h3>C. Power Take-Off (PTO) dan Integrasi Karoseri Khusus</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.C memeriksa menjelaskan bagaimana kendaraan niaga menyalurkan tenaga mesin untuk memutar alat tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana kendaraan niaga menyalurkan tenaga mesin untuk memutar alat tambahan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>PTO</em> (<em>Power Take-Off</em>): mengambil torsi dari transmisi atau mesin untuk pompa hidrolik <em>dump truck</em>, <em>mixer</em> beton, atau pemadam.</li>
  <li>Desain <em>chassis cab</em> menyediakan ruang dan titik baut standar bagi pembuat karoseri.</li>
  <li>Batas torsi <em>PTO</em> dan bobot karoseri wajib mematuhi panduan <em>body builder</em> resmi pabrikan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan instalasi: pembuat karoseri dilarang mengebor atau mengelas flens atas/bawah rangka utama di zona tegangan tinggi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Baca buku panduan <em>body builder</em> pabrikan truk. (2) Hitung ulang distribusi beban sumbu setelah bodi dipasang. (3) Pastikan pengaman kecepatan berlebih (<em>engine rpm limiter</em>) saat <em>PTO</em> aktif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pompa hidrolik <em>dump truck</em> bekerja pada <code>1.200 rpm</code> dan membutuhkan daya <code>30 kW</code>. Torsi minimum yang ditarik melalui <em>PTO</em> adalah <code>T = (30 × 9.549) / 1.200 = 238,7 Nm</code>. Latihan: Berapa torsi bila putaran <em>PTO</em> dinaikkan ke <code>1.500 rpm</code> pada daya sama? Jawaban: <code>(30 × 9.549) / 1.500 = 191,0 Nm</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prinsip penyaluran daya bantu <em>PTO</em> dan pemasangan karoseri.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.B dan menyiapkan dasar menuju Subbab 16.D. Merujuk Bosch (2022) bagian Commercial Vehicles.</p>

<h4>Kesalahan umum</h4>
<p>Memotong rangka utama truk untuk memanjangkan bodi tanpa penguatan pelat sesuai pedoman resmi.</p>

</details>

<details>
<summary><h3>D. Total Cost of Ownership (TCO) pada Armada Komersial</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.D memeriksa menunjukkan mengapa pembeli truk/bus lebih peduli biaya per kilometer daripada harga beli awal semata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan mengapa pembeli truk/bus lebih peduli biaya per kilometer daripada harga beli awal semata.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Komponen <em>TCO</em> armada: bahan bakar (<code>~35–45%</code>), perawatan & ban (<code>~15–20%</code>), pengemudi (<code>~20–30%</code>), serta penyusutan/modal.</li>
  <li>Selisih efisiensi bahan bakar <code>5%</code> sangat besar efeknya pada truk yang menempuh <code>120.000 km/tahun</code>.</li>
  <li>Ketersediaan bengkel dan suku cadang menentukan lamanya <em>downtime</em> armada.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Biaya per kilometer: $$c_{\text{km}} = \frac{\text{Total Biaya Tahunan}}{\text{Jarak Tahunan (km)}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan dua truk pada siklus <code>5 tahun</code> penuh. (2) Sertakan nilai jual kembali (<em>residual value</em>). (3) Pantau konsumsi per rute memakai <em>telematics/GPS</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Truk menempuh <code>120.000 km/tahun</code> dengan konsumsi <code>3 km/L</code> (<code>40.000 L/tahun</code>). Menghemat <code>5%</code> solar menghemat <code>2.000 L/tahun</code> per truk (pada <code>Rp12.000/L</code> = <code>Rp24 juta/tahun</code>). Untuk armada <code>20</code> truk, penghematan mencapai <code>Rp480 juta/tahun</code>. Latihan: Berapa penghematan dalam <code>5 tahun</code> untuk armada tersebut? Jawaban: <code>5 × 480 = Rp2,4 miliar</code>.</p>

<h4>Batas Cakupan</h4>
<p>Analisis <em>TCO</em> dasar pengoperasian armada komersial.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.C dan menyiapkan dasar menuju Subbab 16.E. Merujuk prinsip manajemen aset dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Membeli truk termurah yang boros solar dan sulit dicari suku cadangnya.</p>

</details>

<details>
<summary><h3>E. Elektrifikasi Bus Kota dan Truk Logistik Jarak Pendek</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.E memeriksa menilai kapan <em>EV</em> niaga sudah sangat masuk akal secara teknis maupun ekonomi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai kapan <em>EV</em> niaga sudah sangat masuk akal secara teknis maupun ekonomi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bus kota dan truk pengantar (<em>last-mile delivery</em>) punya rute tetap dan berhenti malam di <em>depot</em> (<em>depot charging</em>).</li>
  <li>Pola <em>stop-and-go</em> memaksimalkan pemulihan pengereman regeneratif.</li>
  <li>Tantangan utama: berat paket baterai mengurangi sedikit ruang <em>payload</em> dan menuntut kapasitas listrik <em>depot</em> besar.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kesesuaian misi: <em>EV</em> niaga paling unggul untuk rute <code>&lt; 250 km/hari</code>; truk berat jarak jauh masih menghadapi tantangan bobot baterai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Petakan panjang rute harian dan waktu parkir malam. (2) Hitung biaya <em>upgrade</em> gardu <em>depot</em>. (3) Bandingkan <em>TCO</em> 8 tahun vs bus diesel.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bus listrik kota menempuh <code>200 km/hari</code> dengan konsumsi <code>1,2 kWh/km</code>, sehingga membutuhkan energi <code>240 kWh/hari</code>. Dengan baterai <code>320 kWh</code>, tersisa cadangan <code>80 kWh</code> (<code>25%</code>) saat kembali ke <em>depot</em>. Latihan: Berapa lama mengisi kembali <code>240 kWh</code> menggunakan <em>charger</em> <code>60 kW</code>? Jawaban: <code>240 / 60 = 4 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Evaluasi penerapan <em>EV</em> pada armada komersial.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.D dan menyiapkan dasar menuju Subbab 17.A. Merujuk Bosch (2022) bagian Electric Commercial Vehicles.</p>

<h4>Kesalahan umum</h4>
<p>Menerapkan truk baterai kecil pada rute lintas provinsi tanpa perhitungan stasiun pengisian cepat di jalan.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Pasar Indonesia, Transisi Energi, dan Tantangan Lokal</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membedah pasar indonesia, transisi energi, dan tantangan lokal dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Mengapa MPV 7-Penumpang Mendominasi Jalanan Indonesia</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.A memeriksa menjelaskan hubungan antara struktur sosial, kondisi jalan, dan efisiensi ruang pada mobil paling laris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan antara struktur sosial, kondisi jalan, dan efisiensi ruang pada mobil paling laris.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kebutuhan keluarga besar untuk mudik dan perjalanan akhir pekan dalam satu mobil.</li>
  <li><em>Ground clearance</em> tinggi (<code>~200 mm</code>) aman menghadapi jalan bergelombang dan genangan.</li>
  <li>Jaringan bengkel luas dan harga jual kembali kuat menjadi pertimbangan ekonomi utama.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tantangan desain <em>MPV</em>: harus nyaman untuk <code>1–2</code> orang di kota namun tetap kuat menanjak membawa <code>7</code> penumpang + barang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Rancang suspensi belakang progresif agar tidak amblas saat penuh. (2) Pastikan <em>AC double blower</em> menjangkau baris ketiga. (3) Pertahankan konsumsi bahan bakar bersahabat.</p>

<h4>Contoh &amp; latihan</h4>
<p><em>MPV</em> bermassa kosong <code>1.150 kg</code> ketika mengangkut <code>7</code> penumpang dewasa (<code>7 × 65 kg = 455 kg</code>) ditambah barang (<code>95 kg</code>) melonjak ke <code>1.700 kg</code> (<code>+47,8%</code> bobot!). Rasio gigi dan rem wajib dirancang untuk kondisi <code>1.700 kg</code> ini. Latihan: Berapa persen kenaikan berat muatan terhadap berat kosong? Jawaban: <code>550 / 1.150 = 47,8%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Kesesuaian arsitektur <em>MPV</em> terhadap kebutuhan nyata Indonesia.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.E dan menyiapkan dasar menuju Subbab 17.B. Merujuk konteks otomotif pasar Indonesia.</p>

<h4>Kesalahan umum</h4>
<p>Menguji akselerasi dan pengereman <em>MPV</em> hanya saat diisi satu pengemudi tanpa beban penuh.</p>

</details>

<details>
<summary><h3>B. Kesiapan Bahan Bakar Nabati (Biodiesel B35/B40 & Etanol)</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.B memeriksa menjelaskan dampak teknis pencampuran biodiesel sawit (<em>FAME</em>) dan bioetanol pada sistem bahan bakar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan dampak teknis pencampuran biodiesel sawit (<em>FAME</em>) dan bioetanol pada sistem bahan bakar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Biodiesel</em> bersifat lebih higroskopis (mudah menyerap air) dan pelarut alami yang bisa melunakkan karet tua.</li>
  <li>Menuntut filter bahan bakar lebih disiplin diganti agar <em>injector</em> bertekanan tinggi tidak tersumbat.</li>
  <li>Membantu menurunkan impor solar dan menekan emisi karbon siklus tumbuh tanaman.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan operasional armada diesel: periksa <em>water separator</em> lebih sering dan ganti filter solar sesuai jadwal ketat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan material selang dan <em>O-ring</em> kompatibel biodiesel (<em>Viton/FKM</em>). (2) Jaga tangki solar tetap penuh untuk mengurangi kondensasi air malam hari. (3) Periksa kondisi oli mesin dari pengenceran bahan bakar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada truk yang biasanya mengganti filter solar tiap <code>20.000 km</code>, penggunaan campuran biodiesel tinggi umumnya menyarankan pengecekan lebih disiplin atau penggantian tiap <code>10.000–15.000 km</code>. Latihan: Jika jarak tempuh <code>60.000 km/tahun</code>, berapa kali penggantian pada interval <code>15.000 km</code>? Jawaban: <code>4</code> kali/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Implikasi teknis penggunaan biodiesel pada mesin diesel modern.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.A dan menyiapkan dasar menuju Subbab 17.C. Merujuk Bosch (2022) bagian Alternative Fuels.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan bahan bakar biodiesel mengendap berbulan-bulan di tangki cadangan tanpa sirkulasi.</p>

</details>

<details>
<summary><h3>C. Tantangan Infrastruktur Pengisian EV Lintas Pulau</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.C memeriksa mengidentifikasi kendala nyata jarak antar <em>SPKLU</em>, keandalan jaringan listrik, dan kepadatan mudik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kendala nyata jarak antar <em>SPKLU</em>, keandalan jaringan listrik, dan kepadatan mudik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Di kota besar, pengisian rumah (<em>home charging</em>) cukup untuk <code>85–90%</code> kebutuhan harian.</li>
  <li>Pada perjalanan jarak jauh (<em>tol Trans-Jawa / mudik</em>), kepadatan antrean <em>SPKLU</em> menjadi tantangan utama.</li>
  <li>Hibrida (<em>HEV</em>) menjadi jembatan praktis sementara jaringan pengisian cepat terus tumbuh.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Perhitungan waktu antre + isi: jika <code>1</code> mobil butuh <code>35 menit</code> di <code>1</code> port <code>DC</code>, antrean <code>3</code> mobil berarti waktu tunggu <code>~105 menit</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan <em>charger</em> rumah <code>7–11 kW</code> untuk pemakaian rutin. (2) Rencanakan cadangan jarak <code>&gt;= 20%</code> di rute luar kota. (3) Pantau status aktif stasiun pengisian sebelum berangkat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>SPKLU</code> hanya memiliki <code>2</code> port aktif dengan waktu isi rata-rata <code>30 menit/mobil</code>, kapasitas maksimalnya hanya <code>4 mobil/jam</code>. Bila <code>12</code> mobil tiba bersamaan, mobil terakhir harus menunggu sekitar <code>1,5 jam</code>. Latihan: Berapa port yang dibutuhkan agar <code>12</code> mobil selesai dalam <code>1 jam</code>? Jawaban: <code>12 / 2 = 6</code> port.</p>

<h4>Batas Cakupan</h4>
<p>Realitas infrastruktur pengisian kendaraan listrik di Indonesia.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.B dan menyiapkan dasar menuju Subbab 17.D. Merujuk konteks infrastruktur energi Indonesia.</p>

<h4>Kesalahan umum</h4>
<p>Merencanakan perjalanan jauh <em>EV</em> dengan target tiba di <em>SPKLU</em> pada sisa baterai <code>2%</code>.</p>

</details>

<details>
<summary><h3>D. Perawatan Kendaraan di Daerah Tropis Macet dan Berdebu</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.D memeriksa menjelaskan penyesuaian jadwal servis kondisi berat (<em>severe duty</em>) dibanding buku manual negara empat musim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan penyesuaian jadwal servis kondisi berat (<em>severe duty</em>) dibanding buku manual negara empat musim.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kemacetan membuat mesin menyala lama sementara angka kilometer tidak bertambah (<em>jam kerja tinggi</em>).</li>
  <li>Debu halus dan kelembapan mempercepat kejenuhan filter udara dan korosi rem.</li>
  <li>Buku manual biasanya menyarankan pemendekan interval ganti oli dari <code>10.000 km</code> ke <code>5.000–7.500 km</code> untuk kondisi macet berat.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Indikator sebenarnya: untuk kendaraan kota macet, <code>jam operasi mesin</code> (<em>engine hours</em>) lebih jujur daripada kilometer semata.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pantau kondisi warna oli dan filter udara secara visual. (2) Bersihkan kisi kondensor <em>AC</em> dan radiator rutin. (3) Periksa keausan kampas rem lebih sering.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mobil yang merayap dengan kecepatan rata-rata <code>15 km/jam</code> menempuh <code>5.000 km</code> dalam <code>333 jam</code> operasi mesin, setara dengan <code>20.000 km</code> melaju lancar di tol pada <code>60 km/jam</code>! Latihan: Berapa jam mesin bekerja untuk <code>10.000 km</code> pada kecepatan rata-rata <code>20 km/jam</code>? Jawaban: <code>10.000 / 20 = 500 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Adaptasi pemeliharaan kendaraan untuk iklim dan macet tropis.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.C dan menyiapkan dasar menuju Subbab 17.E. Merujuk Bosch (2022) bagian Maintenance.</p>

<h4>Kesalahan umum</h4>
<p>Menunggu <code>15.000 km</code> untuk ganti oli pada mobil yang setiap hari terjebak macet parah.</p>

</details>

<details>
<summary><h3>E. Peta Kompetensi Insinyur Otomotif Lokal Masa Depan</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.E memeriksa merangkum keahlian lintas disiplin yang paling dicari industri otomotif di dekade mendatang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum keahlian lintas disiplin yang paling dicari industri otomotif di dekade mendatang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dasar kuat mekanika kendaraan (<em>dinamika, termal, kekuatan struktur</em>) tetap menjadi fondasi tak tergantikan.</li>
  <li>Keterampilan baru wajib: elektronika daya, manajemen baterai <em>BMS</em>, pemrograman <em>ECU/embedded</em>, dan analisis data uji.</li>
  <li>Pemahaman regulasi keselamatan (<em>ISO 26262</em>) dan keterampilan pengujian praktis.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Nilai tambah profesional: insinyur yang mengerti mekanis sekaligus dasar elektronik dan perangkat lunak (<em>mechatronics</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kuasai dasar fisika di Buku 73–74 terlebih dahulu. (2) Pelajari simulasi <em>CAD/CAE</em> serta dasar komunikasi <em>CAN</em>. (3) Bangun pengalaman langsung lewat proyek prototipe atau bengkel.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebanyak <code>3</code> disiplin utama (<em>mekanis + elektrik/baterai + perangkat lunak</em>) kini bertemu di hampir setiap subsistem kendaraan modern (seperti <em>regenerative braking</em> dan <em>EPS</em>). Latihan: Mengapa insinyur mekanik tetap wajib memahami <em>CAN bus</em>? Jawaban: karena aktuator mekanis modern dikendalikan dan didiagnosis melalui pesan data digital tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Arah pengembangan kompetensi teknik otomotif modern.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.D dan menyiapkan dasar menuju Subbab 18.A. Merujuk Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Mempelajari hanya satu disiplin sempit tanpa memahami interaksi subsistem kendaraan secara utuh.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Arsitektur Kendaraan Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Bab 18 membedah sintesis arsitektur kendaraan masa depan dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Arsitektur Terintegrasi: Sasis, Energi, dan Perangkat Lunak</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.A memeriksa menyatukan kembali seluruh bab buku ke dalam satu gambaran sistem kendaraan yang kohesif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatukan kembali seluruh bab buku ke dalam satu gambaran sistem kendaraan yang kohesif.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Struktur (<em>sasis/bodi</em>) menopang dan melindungi; <em>powertrain</em> memberi gerak; <em>suspensi/kemudi/rem</em> mengendalikan arah dan berhenti.</li>
  <li>Kelistrikan dan perangkat lunak (<em>E/E</em>) menyinkronkan seluruh subsistem dalam hitungan milidetik.</li>
  <li>Keseimbangan rekayasa selalu berupa kompromi cerdas antara biaya, bobot, kenyamanan, efisiensi, dan keselamatan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip sintesis: tidak ada satu subsistem yang paling hebat sendirian; keberhasilan ditentukan oleh harmoni antar subsistem.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Saat mengevaluasi mobil baru, tinjau <code>5</code> pilar sekaligus (<em>keselamatan, efisiensi, kenyamanan, keandalan, TCO</em>). (2) Hindari menilai dari satu angka brosur saja. (3) Pahami interaksi efek samping dari setiap modifikasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mengganti <em>ICE</em> ke <em>EV</em> mengubah <code>4</code> subsistem sekaligus: bobot/distribusi <em>CG</em>, sistem pendingin, koordinasi pengereman regeneratif, dan kebutuhan arsitektur kelistrikan <em>HV</em>. Latihan: Sebutkan <code>2</code> keuntungan langsung <em>CG</em> lebih rendah pada <em>EV skateboard</em>! Jawaban: <em>SSF</em> lebih tinggi (tahan terguling) dan <em>body roll</em> lebih kecil saat menikung.</p>

<h4>Batas Cakupan</h4>
<p>Rangkuman keterpaduan seluruh subsistem Buku 73.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.E dan menyiapkan dasar menuju Subbab 18.B. Merujuk Gillespie (2021) dan Bosch (2022).</p>

<h4>Kesalahan umum</h4>
<p>Melihat spesifikasi puncak tenaga mesin di brosur sebagai satu-satunya ukuran kualitas sebuah kendaraan.</p>

</details>

<details>
<summary><h3>B. Menilai Modifikasi Kendaraan Secara Ilmiah dan Aman</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.B memeriksa memberikan alat cek rasional sebelum mengubah ban, suspensi, rem, atau lampu kendaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberikan alat cek rasional sebelum mengubah ban, suspensi, rem, atau lampu kendaraan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Selalu tanya: subsistem mana lagi yang ikut terbebani oleh modifikasi ini?</li>
  <li>Contoh: memperbesar tenaga mesin wajib diiringi peningkatan kapasitas rem dan pendinginan.</li>
  <li>Pastikan perubahan tetap mematuhi regulasi jalan raya dan tidak membatalkan fitur keselamatan (<em>airbag/ADAS</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Uji keamanan cepat: modifikasi yang mengganggu sudut <em>alignment</em>, jarak rem, atau jarak pandang pengemudi lain tidak layak jalan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung ulang perubahan diameter roda (<code>&lt;= ±3%</code>) dan distribusi beban. (2) Lakukan <em>spooring</em> dan uji pengereman bertahap setelah perubahan suspensi. (3) Simpan komponen asli untuk perbandingan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Menaikkan tenaga mesin <code>30%</code> tanpa memperkuat rem membuat kendaraan mudah menembus kecepatan lebih tinggi dengan kapasitas serap panas cakram standar. Jika kecepatan akhir naik dari <code>100</code> ke <code>115 km/jam</code>, energi kinetik naik <code>32,3%</code> (<code>1,15² - 1</code>). Latihan: Mengapa rem wajib dievaluasi bersama? Jawaban: karena rem harus membuang <code>32,3%</code> panas lebih besar.</p>

<h4>Batas Cakupan</h4>
<p>Kerangka pikir rekayasa dalam mengevaluasi modifikasi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.A dan menyiapkan dasar menuju Subbab 18.C. Merujuk Gillespie (2021) Bab 1–7.</p>

<h4>Kesalahan umum</h4>
<p>Memodifikasi tampilan ekstrem dengan mengorbankan keselamatan pengereman dan kestabilan belok.</p>

</details>

<details>
<summary><h3>C. Tren 10 Tahun ke Depan: Baterai Solid-State, Zonal E/E, dan V2X</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.C memeriksa memperkenalkan tiga inovasi paling menjanjikan yang akan mengubah arsitektur generasi berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan tiga inovasi paling menjanjikan yang akan mengubah arsitektur generasi berikutnya.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Baterai <em>solid-state</em>: kepadatan energi lebih tinggi, risiko api lebih rendah, pengisian lebih cepat.</li>
  <li><em>Zonal E/E + Software-Defined</em>: mempermudah pembaruan fitur jarak jauh (<em>OTA</em>) dan memangkas bobot kabel.</li>
  <li><em>V2X</em> (<em>Vehicle-to-Everything</em>): kendaraan saling berkomunikasi dengan lampu lalu lintas dan rumah (<em>V2H</em> sebagai cadangan listrik).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Arah masa depan: kendaraan bertransformasi menjadi simpul energi bergerak dan sistem komputer beroda yang aman.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pisahkan teknologi yang sudah matang produksi massal dari riset laboratorium. (2) Pantau perkembangan harga baterai per <code>kWh</code>. (3) Tetap pegang teguh prinsip dasar fisika kendaraan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika kepadatan energi baterai meningkat dari <code>160 Wh/kg</code> menjadi <code>240 Wh/kg</code> (<code>+50%</code>), paket baterai <code>60 kWh</code> yang semula berbobot <code>375 kg</code> menyusut menjadi <code>250 kg</code> (<code>-125 kg</code>). Latihan: Berapa persen pengurangan bobot paket baterai tersebut? Jawaban: <code>125 / 375 = 33,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pandangan makro inovasi arsitektur kendaraan dekade mendatang.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.B dan menyiapkan dasar menuju Subbab 18.D. Merujuk Bosch (2022) bagian Future Trends.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap teknologi prototipe laboratorium otomatis langsung tersedia murah tahun depan.</p>

</details>

<details>
<summary><h3>D. Jembatan Menuju Buku 74: Sistem Rem Modern</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.D memeriksa menyiapkan pembaca melanjutkan pendalaman dari arsitektur umum kendaraan ke rekayasa pengereman rinci.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyiapkan pembaca melanjutkan pendalaman dari arsitektur umum kendaraan ke rekayasa pengereman rinci.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Buku 73 memberikan fondasi <em>CG</em>, perpindahan beban, traksi ban, dan peran <em>ABS/ESC</em> tingkat sistem.</li>
  <li>Buku 74 membedah khusus: fisika gesekan kampas/cakram, rem hidrolik/pneumatik, distribusi gaya rem, <em>brake fade</em>, <em>ABS/EBD</em>, dan rem parkir.</li>
  <li>Seluruh angka <em>CG</em> dan kecepatan dari Buku 73 langsung dipakai sebagai input hitungan di Buku 74.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Alur belajar seri: kuasai sistem keseluruhan (Buku 73) -> dalami keselamatan berhenti (Buku 74).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tinjau ulang rumus perpindahan beban di Bab 1.C dan jarak henti di Bab 8.A. (2) Catat jenis rem yang dipakai pada mobil penumpang vs truk berat. (3) Lanjutkan membaca Buku 74.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan massa <code>1.500 kg</code>, <em>CG</em> <code>0,55 m</code>, dan <code>L = 2,75 m</code> (dari Bab 1.C), deselerasi <code>8 m/s²</code> memindahkan <code>ΔW = (1.500 × 8 × 0,55) / 2,75 = 2.400 N</code> beban ke roda depan, dasar langsung perhitungan porsi rem depan vs belakang di Buku 74. Latihan: Berapa persen kenaikan beban perpindahan itu dibanding <code>6 m/s²</code> (<code>1.800 N</code>)? Jawaban: <code>(2.400 - 1.800) / 1.800 = 33,3%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Transisi langsung dari Buku 73 menuju pendalaman rem di Buku 74.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.C dan menyiapkan dasar menuju Subbab 18.E. Merujuk Gillespie (2021) Bab 3 dan Limpert (2011).</p>

<h4>Kesalahan umum</h4>
<p>Langsung mendesain ukuran cakram rem di Buku 74 tanpa memahami perpindahan beban statis/dinamis.</p>

</details>

<details>
<summary><h3>E. Daftar Periksa Analisis Cepat Arsitektur Sebuah Kendaraan</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.E memeriksa menyediakan lembar kerja ringkas <code>1</code> halaman untuk membedah spesifikasi teknis kendaraan apa pun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan lembar kerja ringkas <code>1</code> halaman untuk membedah spesifikasi teknis kendaraan apa pun.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dimensi & bobot: <em>wheelbase, track width, ground clearance, curb weight, GVW</em>, dan estimasi rasio <em>SSF</em>.</li>
  <li>Struktur & <em>powertrain</em>: <em>monocoque/ladder/skateboard</em>, <em>FWD/RWD/AWD</em>, torsi/daya, dan jenis transmisi.</li>
  <li>Sasis & keselamatan: tipe suspensi depan/belakang, ukuran ban/indeks beban, <em>ABS/ESC/airbag/ADAS</em>, dan hasil <em>NCAP</em>.</li>
  <li>Konteks lokal: kesiapan bahan bakar, tinggi genangan aman, jaringan bengkel, dan <em>TCO</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Alat bantu praktis: isi <code>4</code> blok ini dalam <code>10 menit</code> sebelum membandingkan dua model kendaraan secara objektif.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kumpulkan lembar spesifikasi resmi pabrikan. (2) Tandai angka kosong yang perlu diverifikasi di diler. (3) Bandingkan <em>trade-off</em> secara adil sesuai kebutuhan pemakaian nyata.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saat membandingkan dua <em>MPV</em> keluarga, pengisian daftar cek mengungkap bahwa Model X unggul <code>15%</code> di efisiensi kota, tetapi Model Y unggul <code>25 mm</code> <em>ground clearance</em> dan memiliki <code>6 airbag</code> vs <code>2 airbag</code>. Keputusan menjadi jernih dan berbasis fakta. Latihan: Berapa selisih jumlah <em>airbag</em> kedua model tersebut? Jawaban: <code>4 airbag</code>.</p>

<h4>Batas Cakupan</h4>
<p>Daftar periksa penutup untuk mengevaluasi arsitektur kendaraan secara sistematis.</p>

<h4>Keterkaitan</h4>
<p>Menutup rangkaian Buku 73 setelah seluruh bahasan sejak Subbab 18.D. Merujuk Bosch (2022) dan Gillespie (2021).</p>

<h4>Kesalahan umum</h4>
<p>Memilih atau menilai kendaraan hanya berdasarkan bentuk lampu dan ukuran layar hiburan kabin.</p>

</details>

</details>
