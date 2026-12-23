<h1>Navigasi Lingkaran Besar: Jarak dan Jalur Pelayaran</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> penerapan jarak dan jalur lingkaran besar untuk pelayaran dan penerbangan — rumus haversine, hukum kosinus sferis, haluan awal dan akhir, titik puncak lintasan (vertex), pelayaran gabungan (composite sailing), perbandingan loxodrom (rhumb line), proyeksi Gnomonik dan Mercator, tabel waypoint, estimasi waktu tempuh (ETA), serta audit rencana lintasan di atas model bumi bola; definisi dan teorema dasar segitiga sferis menjadi milik Buku 20–22, sistem koordinat polar bidang menjadi milik Geometri Buku 12, vektor bidang menjadi milik Buku 18, sedangkan koordinat langit dan astronomi posisi menjadi milik Buku 24.</p>

<details>
<summary><h2>Bab 1: Landasan Navigasi Lingkaran Besar di Permukaan Bola</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi geometris mengapa lintasan terpendek antara dua titik di bumi berupa busur lingkaran besar (ortodrom), bukan garis lurus pada peta datar.</p>
  <details>
  <summary><h3>A. Pengertian lingkaran besar dan lingkaran kecil</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perpotongan bidang melalui pusat bumi dengan bidang yang tidak melalui pusat bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lingkaran besar dan lingkaran kecil pada bola bumi beserta implikasinya bagi panjang lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang potong melalui pusat bumi menghasilkan lingkaran besar berjari-jari R.</li>
    <li>Equator dan seluruh pasang meridian berlawanan termasuk lingkaran besar.</li>
    <li>Garis lintang paralel selain khatulistiwa merupakan lingkaran kecil berjari-jari R cos φ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran besar adalah irisan permukaan bola oleh bidang yang melewati titik pusat bola, sehingga membagi bumi menjadi dua belahan sama besar. Lingkaran kecil adalah irisan bidang yang tidak melewati pusat bumi. Jari-jari paralel pada lintang φ memenuhi r = R cos φ. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah pusat bola berada pada bidang kurva. 2. Hitung jari-jari paralel r = R cos φ menggunakan R = 6.371,0 km atau 3.440,1 mil laut. 3. Bandingkan keliling paralel 2πr terhadap keliling khatulistiwa 2πR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintang φ = 60° LU, jari-jari paralel r = 6.371,0 × cos(60°) = 3.185,5 km, sehingga kelilingnya tepat setengah keliling khatulistiwa (20.015,1 km berbanding 40.030,2 km). Latihan: Hitung jari-jari dan keliling lingkaran paralel pada lintang φ = 45° LS dalam satuan km dan mil laut.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan bumi berupa bola sempurna berjari-jari rata-rata R = 6.371,0088 km (3.440,065 mil laut), belum mencakup koreksi elipsoid WGS 84.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh bab navigasi jarak dan jalur di Buku 23, merujuk kembali sifat lingkaran besar dari Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua garis lintang adalah lingkaran besar karena tampak lurus mendatar pada proyeksi Mercator.</p>
  </details>
  <details>
  <summary><h3>B. Ortodrom sebagai lintasan geodesik terpendek</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua titik tidak antipodal dihubungkan secara unik oleh satu busur minor lingkaran besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sifat keunikan dan panjang minimum busur minor ortodrom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik tidak antipodal menentukan tepat satu lingkaran besar melalui pusat bumi.</li>
    <li>Busur terpendek (busur minor) memiliki sudut pusat σ di antara 0 dan π radian.</li>
    <li>Pasangan titik antipodal memiliki tak terhingga banyak jalur terpendek sepanjang setengah keliling bola.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ortodrom (great-circle track) adalah busur minor lingkaran besar yang menghubungkan dua posisi geografis dengan jarak tempuh paling singkat di permukaan bola. Untuk sudut pusat σ (radian), panjang busur s = R·σ. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan vektor posisi satuan kedua titik di pusat bumi. 2. Pastikan kedua titik tidak antipodal (dot product ≠ −1). 3. Pilih busur dengan σ ≤ π radian (≤ 180°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Tokyo (35,68° LU, 139,77° BT) menuju San Francisco (37,77° LU, 122,42° BB) melengkung ke utara mendekati Kepulauan Aleut dengan sudut pusat σ = 74,34°, panjang 4.463,2 mil laut (8.265,8 km). Latihan: Jelaskan mengapa pada bola tidak ada rute tunggal terpendek dari (0°, 0°) ke (0°, 180°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian kalkulus variasi persamaan Euler-Lagrange pada permukaan lengkung umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang dengan pemilihan jalur kapal samudra dan penerbangan jarak jauh di Bab 8 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih busur mayor (360° − σ) ketika mengonversi hasil sudut pusat dari fungsi trigonometri invers.</p>
  </details>
  <details>
  <summary><h3>C. Satuan sudut, radian, dan mil laut</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan konversi derajat-menit-detik (DMS), derajat desimal, radian, mil laut internasional, dan kilometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi sudut pusat ke mil laut dan kilometer secara akurat tanpa galat pembulatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi 1 mil laut (nm) internasional tepat 1.852 meter.</li>
    <li>Satu menit busur pada lingkaran besar setara sekitar 1 mil laut (60 nm per derajat).</li>
    <li>Hubungan radian σ (rad) = σ (°) × π/180 untuk seluruh rumus trigonometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mil laut internasional (nm atau M) ditetapkan tepat 1.852 m. Pada model bola rata-rata dengan R = 6.371,0088 km (3.440,065 nm), 1° busur lingkaran besar setara 60,04 nm (sering dibulatkan 60 nm untuk estimasi cepat pelayaran) atau 111,195 km. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah format DMS ke derajat desimal: DD = D + M/60 + S/3600. 2. Konversi derajat ke radian: rad = DD × π/180. 3. Hitung jarak: s = 6.371,0088 × rad (km) atau 3.440,065 × rad (nm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak sudut Surabaya–Makassar σ = 6,97° = 418,1 menit busur, menghasilkan jarak akurat s = 774,8 km (418,3 nm). Estimasi cepat 60 nm/derajat memberi 418,1 nm. Latihan: Konversi 52° 22' 12" menjadi derajat desimal, radian, dan mil laut busur lingkaran besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mil laut geografis historis atau mil darat (statute mile = 1.609,344 m) secara mendalam selain sebagai pembanding konversi.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan di setiap perhitungan jarak Bab 4–18 sehingga bebas dari galat satuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka derajat langsung ke fungsi sinus/kosinus dalam mode radian atau memakai faktor 1,609 km alih-alih 1,852 km untuk mil laut.</p>
  </details>
  <details>
  <summary><h3>D. Peran navigasi lingkaran besar dalam pelayaran dan penerbangan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan penghematan jarak ortodrom dengan efisiensi bahan bakar serta batasan cuaca dan wilayah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keuntungan praktis ortodrom pada rute jarak pendek, menengah, dan antarbenua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute kurang dari 500 nm menunjukkan selisih jarak sangat kecil terhadap garis haluan tetap.</li>
    <li>Rute lintas samudra pada lintang menengah-tinggi menghemat ratusan mil laut.</li>
    <li>Kendala es, angin, arus laut, dan koridor lalu lintas dapat memaksa modifikasi jalur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan jarak Δs = s_lox − s_ort meningkat cepat terhadap bentang bujur Δλ dan lintang rata-rata φ. Pada rute pendek di sekitar khatulistiwa, ortodrom dan loxodrom hampir berimpit. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak ortodrom s_ort dan jarak loxodrom s_lox. 2. Hitung selisih absolut Δs = s_lox − s_ort. 3. Hitung persentase penghematan (Δs / s_lox) × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Amsterdam–Tokyo memiliki ortodrom 9.292,3 km dan loxodrom 10.833,1 km sehingga menghemat 1.540,8 km (14,2%). Sebaliknya Jakarta–Singapura (902,4 km) selisihnya kurang dari 0,1 km. Latihan: Hitung persentase penghematan rute London–New York dari data ortodrom 5.570,5 km dan loxodrom 5.794,4 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan optimasi cuaca dinamis, angin jet stream, atau tarif navigasi udara.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan loxodrom vs ortodrom secara rinci pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kapal laut selalu dapat berlayar tepat di jalur ortodrom tanpa memeriksa batas es lintang tinggi atau pulau penghalang.</p>
  </details>
  <details>
  <summary><h3>E. Pengertian segitiga navigasi P-A-B di bola bumi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan titik keberangkatan A, tujuan B, dan kutub terdekat P menjadi satu segitiga sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melabeli seluruh sisi dan sudut segitiga navigasi kutub P-A-B secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik P adalah kutub terdekat (kutub utara untuk rute belahan utara).</li>
    <li>Sisi PA dan PB adalah kolintang (90° − φA) dan (90° − φB).</li>
    <li>Sudut di kutub P adalah selisih bujur Δλ (0° hingga 180°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga navigasi P-A-B dibentuk oleh tiga busur lingkaran besar: meridian A ke P (sisi b = 90° − φA), meridian B ke P (sisi a = 90° − φB), dan jalur ortodrom AB (sisi c = σ). Sudut di A memberi haluan awal, sedangkan sudut di P sama dengan |Δλ|. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kutub acuan P. 2. Ubah lintang selatan menjadi bertanda negatif (sehingga kolintang = 90° − (−|φ|) lebih dari 90°). 3. Hitung sudut kutub Δλ paling besar 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk London (51,51° LU, 0,13° BB) ke New York (40,71° LU, 74,01° BB), sisi PA = 38,49°, sisi PB = 49,29°, dan sudut kutub P = Δλ = 73,88°. Latihan: Tuliskan sisi PA, PB, dan sudut P untuk rute Cape Town (33,92° LS, 18,42° BT) ke Perth (31,95° LS, 115,86° BT) dengan P = kutub utara.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri bola standar; tidak membahas proyeksi stereografik segitiga kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari teorema segitiga sferis Buku 20–21 ke perhitungan haluan Bab 5–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai kolintang sebagai lintang langsung φA alih-alih 90° − φA.</p>
  </details>
  <details>
  <summary><h3>F. Peta jalan komputasi dan verifikasi mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja standar dari input koordinat mentah hingga tabel waypoint siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan langkah hitung dan uji konsistensi bagi setiap soal navigasi di buku ini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi rentang lintang (−90° hingga +90°) dan bujur (−180° hingga +180°).</li>
    <li>Pemilihan rumus haversine untuk jarak serta aturan atan2 untuk haluan.</li>
    <li>Uji balik jarak (A ke B sama dengan B ke A) dan batas ketidaksamaan segitiga sferis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur verifikasi navigasi menjamin tidak ada galat tanda kuadran, pembulatan dini, atau kesalahan penyeberangan meridian tanggal 180°. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi koordinat ke derajat desimal bertanda. 2. Hitung σ dan s via haversine. 3. Hitung haluan awal dan akhir via atan2. 4. Cek simetri jarak d(A,B) = d(B,A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Jakarta (−6,20°, 106,80°) dan Singapura (1,35°, 103,82°), d(A,B) = d(B,A) = 902,4 km dan haluan awal dari Jakarta (338,4°) hampir berlawanan 180° dengan haluan awal dari Singapura (158,5°). Latihan: Sebutkan tiga uji kewajaran sebelum menyetujui rencana pelayaran antarbenua.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman GIS atau pustaka perangkat lunak berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan yang akan diaudit penuh pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan nilai antara trigonometri menjadi 2 angka desimal sebelum menyelesaikan perhitungan sudut balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Koordinat Geografis dan Konvensi Tanda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan penulisan lintang, bujur, selisih bujur terpendek, dan penanganan meridian penanggalan internasional 180°.</p>
  <details>
  <summary><h3>A. Lintang geografis dan kolintang</h3></summary>
  <p><strong>Catatan:</strong> Mengatur konvensi tanda positif utara, negatif selatan, serta hubungan kolintang dengan kutub utara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan lintang dalam format DMS, DD bertanda, dan kolintang secara bebas galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintang utara (LU/N) bernilai positif dari 0° hingga +90°.</li>
    <li>Lintang selatan (LS/S) bernilai negatif dari 0° hingga −90°.</li>
    <li>Kolintang kutub utara ψ = 90° − φ berada dalam rentang [0°, 180°].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintang geografis φ adalah sudut yang dibentuk garis jari-jari dari pusat bumi ke titik permukaan terhadap bidang khatulistiwa. Kolintang ψ = 90° − φ menyatakan jarak sudut dari Kutub Utara. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri tanda + untuk LU dan − untuk LS. 2. Hitung ψ = 90° − φ. 3. Pastikan 0° ≤ ψ ≤ 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sydney terletak di 33° 52' 12" LS = −33,87°, sehingga kolintangnya terhadap Kutub Utara adalah ψ = 90° − (−33,87°) = 123,87°. Latihan: Ubah 6° 12' 00" LS dan 52° 22' 12" LU ke format desimal dan tentukan kolintang masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membedakan lintang geodetik dan lintang geosentrik pada elipsoid bumi.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan dua sisi segitiga navigasi P-A-B yang diperkenalkan di Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif pada lintang selatan saat mensubstitusi ke sin φ atau cos φ.</p>
  </details>
  <details>
  <summary><h3>B. Bujur geografis dan meridian utama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi Greenwich sebagai bujur 0° serta rentang bujur timur (+) dan bujur barat (−).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi penulisan bujur BT/BB ke format angka bertanda dalam rentang [−180°, +180°].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meridian Greenwich berperan sebagai garis acuan bujur λ = 0°.</li>
    <li>Bujur timur (BT/E) bernilai positif hingga +180°.</li>
    <li>Bujur barat (BB/W) bernilai negatif hingga −180°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bujur geografis λ adalah sudut dihedral antara bidang meridian Greenwich dan bidang meridian titik tersebut, diukur sepanjang khatulistiwa. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi arah BT (+) atau BB (−). 2. Konversi DMS ke desimal. 3. Pastikan hasil berada dalam [−180°, +180°].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: San Francisco berada di 122° 25' 12" BB = −122,42°, sedangkan Tokyo berada di 139° 46' 12" BT = +139,77°. Latihan: Konversi 74° 00' 36" BB dan 151° 12' 36" BT menjadi bujur bertanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem bujur astronomis atau konvensi 0°–360° ke arah barat masa lampau.</p>
  <h4>Keterkaitan</h4>
  <p>Diperlukan sebelum menghitung selisih bujur Δλ pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung dua bujur berbeda belahan tanpa memperhatikan tanda positif/negatif.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung selisih bujur Δλ terpendek</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus pelintasan antimeridian 180° agar |Δλ| tidak melebihi 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan Δλ bertanda (arah timur/barat) dan besar sudut kutub |Δλ| ≤ 180°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih mentah Δλ = λ₂ − λ₁ dapat keluar dari rentang [−180°, +180°].</li>
    <li>Jika Δλ lebih dari +180°, kurangkan 360° (lintasan lebih pendek lewat barat).</li>
    <li>Jika Δλ kurang dari −180°, tambahkan 360° (lintasan lebih pendek lewat timur).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih bujur terpendek (DLo) antara λ₁ dan λ₂ selalu memenuhi −180° ≤ Δλ ≤ +180°. Tanda positif berarti perjalanan ke arah timur, negatif berarti ke barat. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = λ₂ − λ₁. 2. Jika d lebih dari 180°, ganti dengan d − 360°. 3. Jika d kurang dari −180°, ganti dengan d + 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tokyo (+139,77°) ke San Francisco (−122,42°): d = −122,42° − 139,77° = −262,19°. Karena kurang dari −180°, tambahkan 360° menjadi Δλ = +97,81° (ke timur melintasi Samudra Pasifik!). Latihan: Tentukan Δλ terpendek dari Los Angeles (−118,24°) ke Sydney (+151,21°).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bumi bola; belum memperhitungkan larangan lintas zona udara tertentu di Samudra Pasifik.</p>
  <h4>Keterkaitan</h4>
  <p>Kritis untuk menentukan arah awal lintasan di Bab 5 dan mencegah rute memutar bumi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan Δλ = −262,19° sehingga arah awal kapal menghadap ke barat melintasi Eurasia alih-alih ke timur melintasi Pasifik.</p>
  </details>
  <details>
  <summary><h3>D. Lintang tengah dan konversi format koordinat</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian penukaran format DMS, DM (derajat-menit desimal yang umum di GPS laut), dan DD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menukar format posisi maritim DM ke DD tanpa kehilangan presisi menit busur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format navigator laut umumnya memakai derajat dan menit desimal (contoh: 06° 12,5' LS).</li>
    <li>1 menit desimal = 0,1' ≈ 0,1 nm ≈ 185,2 m di permukaan bumi.</li>
    <li>Pembulatan berlebihan pada menit desimal menimbulkan geseran posisi beberapa kilometer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi presisi antarformat: DD = D + M/60 (untuk DM) dan M = (DD − D) × 60. Di laut, posisi wajib dicatat minimal sampai 0,1 menit busur. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan bagian derajat bulat D dan menit M. 2. Bagi M dengan 60 dan gabungkan dengan D. 3. Terapkan tanda belahan bumi di akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Posisi kapal 07° 15,6' LS, 112° 45,3' BT menjadi φ = −(7 + 15,6/60) = −7,260° dan λ = +(112 + 45,3/60) = +112,755°. Latihan: Ubah (−33,920°, +18,420°) ke format DM dengan ketelitian 0,1'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem koordinat proyeksi UTM atau MGRS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input bersih untuk seluruh contoh komputasi di Bab 4 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 07° 30' sama dengan 7,30° alih-alih 7,50°.</p>
  </details>
  <details>
  <summary><h3>E. Titik antipodal dan kasus batas kutub</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi keunikan koordinat titik berseberangan bumi serta sifat singularitas di kutub.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat antipoda dan mengenali singularitas haluan di φ = ±90°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antipoda dari (φ, λ) adalah (−φ, λ ± 180°).</li>
    <li>Di Kutub Utara, seluruh arah meninggalkan kutub bernilai haluan 180° (Selatan).</li>
    <li>Jarak antara dua titik antipodal tepat πR ≈ 20.015,1 km (10.807,3 nm).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua titik disebut antipodal apabila vektor posisi keduanya saling berlawanan di pusat bumi, sehingga sudut pusat σ = 180° dan pembagi pada rumus haluan awal menjadi tidak terdefinisi. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Balik tanda lintang: φ_ant = −φ. 2. Geser bujur 180° agar tetap dalam [−180°, +180°]. 3. Periksa jarak σ harus mendekati 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Antipoda Jakarta (−6,20°, +106,80°) berada di (+6,20°, −73,20°), dekat perbatasan Kolombia. Jaraknya tepat π × 6.371,01 = 20.015,1 km. Latihan: Tentukan koordinat antipoda London (51,51° LU, 0,13° BB).</p>
  <h4>Batas Cakupan</h4>
  <p>Model bola mengabaikan perbedaan kecil radius kutub dan khatulistiwa pada elipsoid.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kegagalan pembagian nol saat merancang perangkat hitung di Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus haluan biasa untuk titik awal tepat di Kutub Utara atau Kutub Selatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arah Mata Angin, Azimut, dan Konvensi Haluan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan notasi haluan kuadran maritim tradisional dengan notasi haluan tiga angka (000°–360°) yang dipakai pada perhitungan modern.</p>
  <details>
  <summary><h3>A. Haluan sejati, magnetik, dan pedoman</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah acuan utara geografis (sejati) dari koreksi variasi magnetik dan deviasi kompas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan koreksi variasi dan deviasi untuk memperoleh haluan sejati sebelum menghitung ortodrom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh rumus trigonometri sferis selalu memakai haluan sejati (True Bearing).</li>
    <li>Variasi magnetik bergantung pada lokasi dan waktu (declination).</li>
    <li>Deviasi pedoman disebabkan oleh medan magnet logam di atas kapal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan konversi arah: Haluan Sejati (T) = Haluan Magnetik (M) + Variasi (E+, W−) = Haluan Pedoman (C) + Deviasi (E+, W−) + Variasi (E+, W−). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca haluan kompas (C). 2. Tambahkan deviasi bertanda (timur +, barat −) menjadi haluan magnetik (M). 3. Tambahkan variasi bertanda menjadi haluan sejati (T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kapal berlayar dengan haluan pedoman C = 085°, deviasi 3° E (+3°), dan variasi 2° W (−2°). Maka haluan magnetiknya 088° dan haluan sejatinya T = 085° + 3° − 2° = 086°. Latihan: Hitung haluan sejati bila C = 242°, deviasi 4° W, dan variasi 6° E.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan peta isogonik global atau perubahan variasi magnetik tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin arah hasil perhitungan Bab 5–6 diterjemahkan dengan benar oleh juru mudi di anjungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan variasi barat sebagai angka positif sehingga kapal menyimpang dua kali lipat nilai variasi.</p>
  </details>
  <details>
  <summary><h3>B. Konversi haluan kuadran ke format tiga angka</h3></summary>
  <p><strong>Catatan:</strong> Menukar penulisan N 54° E atau S 60° W menjadi format standar azimut 000°–360°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi kedua notasi arah secara cepat dan akurat di keempat kuadran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadran I (N θ E): azimut = θ.</li>
    <li>Kuadran II (S θ E): azimut = 180° − θ.</li>
    <li>Kuadran III (S θ W): azimut = 180° + θ; Kuadran IV (N θ W): azimut = 360° − θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi haluan kuadran mengukur sudut lancip θ (0° hingga 90°) dari sumbu Utara (N) atau Selatan (S) ke arah Timur (E) atau Barat (W). Notasi tiga angka mengukur searah jarum jam dari Utara Sejati (000°). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali huruf awal (N/S) dan akhir (E/W). 2. Terapkan aturan penjumlahan/pengurangan dari 0°, 180°, atau 360°. 3. Tulis selalu dalam 3 digit (misal 054°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Haluan awal Tokyo–San Francisco N 54,4° E setara 054,4°, sedangkan haluan akhir S 56,7° E setara 180° − 56,7° = 123,3°. Latihan: Konversi N 71,7° W dan S 51,2° W ke format tiga angka.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas azimut geografis searah jarum jam dari utara, bukan sudut kartesian standar dari sumbu-x timur.</p>
  <h4>Keterkaitan</h4>
  <p>Esensial saat menafsirkan hasil tabel Bowditch maupun fungsi trigonometri invers pada Bab 5–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus 180° + θ untuk kuadran II (S θ E) sehingga arah berbalik ke barat daya.</p>
  </details>
  <details>
  <summary><h3>C. Haluan resiprokal dan simetri arah</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan arah maju dengan arah berlawanan tepat 180° pada titik yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arah balik lokal dan memahami mengapa haluan akhir tidak sama dengan resiprokal haluan awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di titik yang sama, haluan resiprokal = (B + 180°) mod 360°.</li>
    <li>Pada loxodrom, haluan A ke B tepat resiprokal haluan B ke A.</li>
    <li>Pada ortodrom, konvergensi meridian membuat haluan akhir berbeda dari haluan awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk suatu azimut awal B_AB di A, azimut balik di A adalah (B_AB + 180°) mod 360°. Sebaliknya, di B, haluan kedatangan ortodrom memenuhi B_akhir = (B_BA + 180°) mod 360°. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika B kurang dari 180°, tambahkan 180°. 2. Jika B paling sedikit 180°, kurangkan 180°. 3. Gunakan relasi ini untuk menghitung haluan akhir dari B_BA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York, haluan awal dari New York ke London adalah 051,2°; maka haluan kedatangan (final bearing) dari London ke New York adalah (051,2° + 180°) = 231,2°, jauh berubah dari haluan awal 288,3°. Latihan: Hitung haluan resiprokal dari 288,3° dan 035,4°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas haluan relatif terhadap lunas kapal (relative bearing).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk mengekstrak haluan akhir di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira haluan tiba di pelabuhan tujuan selalu sama dengan haluan keberangkatan seperti pada rute garis lurus.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi meridian di lintang tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif dan kuantitatif mengapa arah ortodrom terus berputar saat memotong meridian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir perubahan sudut haluan per derajat pergeseran bujur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis meridian tidak sejajar, melainkan bertemu di kutub.</li>
    <li>Perubahan azimut mendekati Δλ·sin(φ_rata-rata) untuk segmen pendek.</li>
    <li>Di khatulistiwa (φ = 0°), konvergensi nol sehingga ortodrom timur-barat memiliki haluan tetap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi meridian γ ≈ Δλ·sin(φ_m) mengukur selisih arah utara sejati di dua titik yang berdekatan pada lintang tengah φ_m. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung lintang tengah φ_m = (φ₁ + φ₂)/2. 2. Hitung Δλ. 3. Taksir γ ≈ Δλ·sin(φ_m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintang tengah 46,1° LU antara London dan New York dengan Δλ = 73,88°, taksiran konvergensi ≈ 73,88° × sin(46,1°) ≈ 53,2° (dibandingkan selisih eksak haluan awal dan akhir |288,3° − 231,2°| = 57,1°). Latihan: Hitung taksiran konvergensi untuk dua titik berjarak bujur 20° pada lintang 30° LU.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus pendekatan γ ≈ Δλ·sin(φ_m) paling akurat untuk segmen Δλ kecil hingga sedang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan intuitif Bab 5, Bab 6, dan perubahan haluan per waypoint di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan haluan selalu nol pada jalur timur-barat di luar khatulistiwa.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tanda kuadran atan2 dalam navigasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur penggunaan fungsi atan2(y, x) agar tidak pernah kehilangan informasi kuadran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan argumen atan2(y, x) yang tepat dan menormalisasi keluarannya ke [0°, 360°).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi arctan biasa hanya mengembalikan sudut pada (−90°, +90°).</li>
    <li>Fungsi atan2(y, x) otomatis memeriksa tanda pembilang dan penyebut.</li>
    <li>Normalisasi modulo: B = (deg(atan2(y, x)) + 360°) mod 360°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan sumbu-x mengarah ke utara dan sumbu-y mengarah ke timur, azimut memenuhi tan B = y/x sehingga B = atan2(y, x) (dalam derajat, lalu dimodulo 360°). Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung komponen timur y dan komponen utara x. 2. Evaluasi θ = deg(atan2(y, x)). 3. Jika θ negatif, tambahkan 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila y = −0,80 dan x = +0,27, maka atan2(−0,80; 0,27) = −71,3°, setelah ditambah 360° menjadi haluan 288,7° (barat-barat laut). Latihan: Tentukan haluan tiga angka untuk pasangan (y, x) = (+0,5; −0,5) dan (−0,5; −0,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan argumen terbalik pada beberapa perangkat lunak lembar kerja (Excel memakai atan2(x, y)).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bug kuadran paling sering pada Bab 5, Bab 6, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan x dan y pada fungsi atan2 atau lupa menambahkan 360° untuk sudut negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menghitung Jarak Lingkaran Besar dengan Hukum Kosinus dan Haversine</h2></summary>
<p><strong>Catatan:</strong> Bab inti ini membandingkan hukum kosinus sferis dengan rumus haversine yang jauh lebih stabil secara numerik untuk jarak pendek.</p>
  <details>
  <summary><h3>A. Hukum kosinus sferis untuk jarak sudut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan jarak sudut σ langsung dari segitiga navigasi kutub P-A-B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hukum kosinus sferis untuk menghitung jarak ortodrom jarak jauh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>cos σ = sin φ₁ sin φ₂ + cos φ₁ cos φ₂ cos Δλ.</li>
    <li>Panjang busur s = R·σ dengan σ dalam radian.</li>
    <li>Sangat ringkas untuk kalkulator ilmiah dengan presisi tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari hukum kosinus segitiga sferis pada sisi c = σ dengan kolintang b = 90° − φ₁ dan a = 90° − φ₂, diperoleh cos σ = sin φ₁ sin φ₂ + cos φ₁ cos φ₂ cos Δλ. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi φ₁, φ₂, dan Δλ ke radian. 2. Evaluasi nilai cos σ. 3. Pastikan nilai dijepit pada [−1, +1] sebelum arccos. 4. Kalikan σ (radian) dengan R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tokyo (35,68°, 139,77°) ke San Francisco (37,77°, −122,42°) memiliki Δλ = +97,81°. Diperoleh cos σ = 0,2700, σ = 1,2974 rad (74,34°), sehingga s = 8.265,8 km (4.463,2 nm). Latihan: Hitung jarak Surabaya (−7,25°, 112,75°) ke Makassar (−5,14°, 119,43°) dengan hukum kosinus sferis.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentan kehilangan angka bermakna (cancellation) untuk jarak sangat pendek di bawah beberapa kilometer bila memakai presisi tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pembanding langsung bagi rumus haversine pada subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan hasil cos σ = 1,0000002 akibat galat pembulatan masuk ke arccos sehingga menghasilkan NaN.</p>
  </details>
  <details>
  <summary><h3>B. Rumus haversine dan kestabilan numerik</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan fungsi half-versed-sine hav(θ) = sin²(θ/2) agar jarak pendek tetap presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus haversine untuk menghitung jarak dari skala meter hingga antarbenua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi hav(θ) = (1 − cos θ)/2 = sin²(θ/2).</li>
    <li>Bentuk standar: hav(σ) = hav(Δφ) + cos φ₁ cos φ₂ hav(Δλ).</li>
    <li>Menghindari pengurangan dua bilangan hampir sama ketika σ mendekati nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus haversine menyatakan a = sin²(Δφ/2) + cos φ₁ cos φ₂ sin²(Δλ/2), lalu σ = 2 arcsin(√a) atau σ = 2 atan2(√a, √(1 − a)). Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δφ = φ₂ − φ₁ dan Δλ = λ₂ − λ₁ dalam radian. 2. Evaluasi a = sin²(Δφ/2) + cos φ₁ cos φ₂ sin²(Δλ/2). 3. Hitung σ = 2 arcsin(√a). 4. Kalikan s = R·σ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jakarta (−6,20°, 106,80°) ke Singapura (1,35°, 103,82°): Δφ = +7,55°, Δλ = −2,98°, a = 0,004998, σ = 0,1416 rad (8,12°), jarak s = 902,4 km (487,2 nm). Latihan: Verifikasi jarak London (51,51°, −0,13°) ke New York (40,71°, −74,01°) menggunakan rumus haversine.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk 2 arcsin(√a) masih memiliki sedikit galat untuk titik hampir antipodal (a ≈ 1); gunakan 2 atan2(√a, √(1 − a)) bila dibutuhkan ketelitian ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode perhitungan jarak utama di seluruh Bab 10, Bab 12, Bab 14, dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi Δφ dan Δλ dengan 2 di dalam fungsi sinus kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Vincenty sferis untuk jarak antipodal</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alternatif berbasis atan2 yang stabil di kedua ekstrem (jarak nol maupun antipodal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus jarak sferis berdasarkan posisi relatif kedua titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum kosinus bermasalah di dekat σ = 0°.</li>
    <li>Haversine arcsin sensitif di dekat σ = 180°.</li>
    <li>Bentuk atan2 menjaga akurasi penuh pada seluruh rentang [0°, 180°].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus jarak sferis berbasis atan2 menghitung σ = atan2(√[(cos φ₂ sin Δλ)² + (cos φ₁ sin φ₂ − sin φ₁ cos φ₂ cos Δλ)²], sin φ₁ sin φ₂ + cos φ₁ cos φ₂ cos Δλ). Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung penyebut d = sin φ₁ sin φ₂ + cos φ₁ cos φ₂ cos Δλ. 2. Hitung pembilang n sebagai akar jumlah kuadrat komponen ortogonal. 3. Evaluasi σ = atan2(n, d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dua titik hampir antipodal (0°, 0°) dan (0,01°, 179,99°), nilai d = −1,0000 dan n ≈ 0,0002468, memberi σ ≈ 179,9859° (jarak ≈ 20.013,5 km) tanpa risiko error domain. Latihan: Sebutkan kondisi kapan Anda memilih haversine sederhana dibandingkan bentuk atan2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma elipsoid iteratif Vincenty (1975) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keandalan numerik Bab 4 sebelum memasuki perhitungan haluan di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi antipodal saat menguji perangkat hitung otomatis.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir galat pendekatan bola vs elipsoid WGS 84</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan seberapa besar penyimpangan jarak akibat pengabaian kegepengan bumi f ≈ 1/298,257.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir batas ketidakpastian model bola pada rute pendek maupun panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jari-jari khatulistiwa a = 6.378,137 km; jari-jari kutub b = 6.356,752 km.</li>
    <li>Galat maksimum model bola rata-rata terhadap elipsoid WGS 84 sekitar 0,3% hingga 0,5%.</li>
    <li>Untuk rute 10.000 km, galat bisa mencapai 30–50 km.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan bola rata-rata IUGG menggunakan R = (2a + b)/3 = 6.371,0088 km (3.440,065 nm). Selisih terhadap geodesik elipsoid dapat diabaikan untuk perencanaan awal, namun diperhitungkan pada survei presisi. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak bola s_bola. 2. Taksir batas ketidakpastian ±0,5% × s_bola. 3. Catat bila proyek membutuhkan koreksi elipsoid penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York (5.570,5 km), batas galat 0,5% model bola paling besar sekitar ±27,9 km. Latihan: Berapa batas ketidakpastian dalam mil laut untuk rute Tokyo–San Francisco (4.463,2 nm) bila galat maksimum diambil 0,3%?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan penurunan matematis rumus geodesik Karney atau Vincenty elipsoid.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kesadaran batas asumsi yang wajib ditulis pada setiap pemeriksaan rencana lintasan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jarak model bola sampai ketelitian 1 meter seolah bumi merupakan bola sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat cek kewajaran jarak</h3></summary>
  <p><strong>Catatan:</strong> Melatih teknik estimasi mental jarak sudut untuk segera menangkap salah ketik koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek apakah hasil perhitungan haversine masuk akal dengan aturan 60 nm per derajat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada meridian sama: s ≈ 60 × |Δφ| nm.</li>
    <li>Pada khatulistiwa sama: s ≈ 60 × |Δλ| nm.</li>
    <li>Pada lintang φ sama (jarak pendek): s ≈ 60 × |Δλ| × cos φ nm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis maritim menyatakan setiap 1° sudut pusat sama dengan 60 mil laut atau sekitar 111,2 km. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir selisih lintang dan bujur terkoreksi cos φ_m. 2. Terapkan teorema Pythagoras kasar untuk jarak pendek. 3. Bandingkan dengan hasil eksak haversine.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Surabaya–Makassar memiliki Δφ = +2,11° dan Δλ = +6,68° pada φ_m ≈ −6,2°. Estimasi: √(2,11² + (6,68 cos 6,2°)²) × 60 ≈ √(4,45 + 44,10) × 60 ≈ 418 nm (hasil eksak 418,3 nm). Latihan: Taksir jarak antara dua pelabuhan di lintang 40° LU dengan Δφ = 0° dan Δλ = 5°.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi Pythagoras datar hanya valid untuk jarak pendek di bawah sekitar 500–600 nm.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi uji cepat yang diwajibkan pada Bab 12 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aproksimasi bujur datar tanpa faktor pengali cos φ di lintang tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Menentukan Arah Awal (Initial Bearing) Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menghitung sudut keberangkatan ortodrom yang harus diambil kapal atau pesawat dari titik awal A menuju titik tujuan B.</p>
  <details>
  <summary><h3>A. Rumus haluan awal dari segitiga P-A-B</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sudut A (initial bearing) menggunakan hukum kosinus dan sinus sferis serta bentuk atan2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung haluan awal tiga angka dengan rumus bebas ambiguitas kuadran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>y = sin(Δλ) · cos(φ₂).</li>
    <li>x = cos(φ₁) · sin(φ₂) − sin(φ₁) · cos(φ₂) · cos(Δλ).</li>
    <li>θ_awal = (deg(atan2(y, x)) + 360°) mod 360°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari aturan sinus dan kosinus segitiga navigasi P-A-B, sudut azimut keberangkatan θ_awal memenuhi tan θ_awal = y/x dengan vektor arah lokal (utara = x, timur = y). Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan Δλ terpendek bertanda (+ timur, − barat). 2. Evaluasi y dan x dalam radian. 3. Hitung θ = deg(atan2(y, x)). 4. Normalisasi ke [0°, 360°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Tokyo (35,68°, 139,77°) ke San Francisco (37,77°, −122,42°) memiliki Δλ = +97,81°. Diperoleh haluan awal θ_awal = 54,4° (timur laut, bukan timur lurus!). Latihan: Hitung haluan awal dari Surabaya (−7,25°, 112,75°) ke Makassar (−5,14°, 119,43°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak terdefinisi jika titik awal tepat berada di kutub atau kedua titik berimpit/antipodal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penentuan titik puncak lintasan di Bab 7 dan penyusunan waypoint di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda positif/negatif Δλ sehingga arah keberangkatan terbalik timur-barat.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan haluan awal melengkung ke kutub</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa rute timur-barat selalu berangkat condong ke kutub di belahan bumi masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi arah lengkungan awal sebelum menjalankan perhitungan numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di belahan bumi utara, ortodrom melengkung ke utara (menuju kutub utara).</li>
    <li>Di belahan bumi selatan, ortodrom melengkung ke selatan (menuju kutub selatan).</li>
    <li>Rute khatulistiwa tetap lurus ke timur (090°) atau barat (270°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena lingkaran besar selalu harus memotong belahan bumi sama rata, jalur terpendek antara dua titik berlintang sama φ ≠ 0° bergeser menjauhi khatulistiwa ke arah kutub terdekat. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda lintang kedua titik. 2. Bandingkan haluan awal ortodrom terhadap haluan tetap loxodrom. 3. Pastikan selisih arah mengarah ke kutub.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York, arah loxodrom adalah 258,0° (barat-barat daya), tetapi haluan awal ortodrom adalah 288,3° (barat-barat laut) karena melengkung ke utara. Latihan: Prediksi apakah haluan awal Cape Town ke Perth lebih kecil atau lebih besar dari 090°.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi prediksi kualitatif arah lengkungan, bukan besar sudut eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk deteksi kesalahan kuadran pada Bab 13 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rute barat-timur di belahan bumi selatan harus berangkat ke utara karena peta datar terlihat melengkung ke atas.</p>
  </details>
  <details>
  <summary><h3>C. Haluan awal dengan metode kuadran klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali rumus kotangen/kosinus yang tercantum dalam tabel navigasi tradisional Bowditch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami dan memverifikasi rumus haluan awal buku navigasi klasik terhadap atan2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>cos C = (sin φ₂ − sin φ₁ cos σ) / (cos φ₁ sin σ).</li>
    <li>Beri awalan N/S sesuai posisi relatif dan akhiran E/W sesuai tanda Δλ.</li>
    <li>Peka terhadap pembulatan saat σ sangat kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam tabel klasik, sudut haluan kuadran C dihitung dari hukum kosinus sisi PB pada segitiga navigasi: cos C = (sin φ₂ − sin φ₁ cos σ)/(cos φ₁ sin σ). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak sudut σ terlebih dahulu. 2. Evaluasi cos C dan jepit ke [−1, +1]. 3. Tentukan awalan N jika φ₁ di utara atau dari rumus sudut positif; akhiran E bila Δλ lebih dari 0, W bila kurang dari 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Cape Town (−33,92°, 18,42°) ke Perth (−31,95°, 115,86°), Δλ = +97,44°, hasil kuadran adalah S 59,3° E yang setara 120,7°. Latihan: Jelaskan mengapa hasil C harus selalu dilengkapi arah E atau W berdasarkan Δλ.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang disarankan untuk pemrograman otomatis karena rentan galat saat σ mendekati 0° atau 180°.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca yang menggunakan tabel tercetak Pub. No. 9 selain kalkulator ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil awalan N secara otomatis tanpa memeriksa tanda pembilang cos C ketika kapal berbelok ke selatan.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus: meridian sama dan khatulistiwa</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan haluan awal pada lintasan utara-selatan murni dan lintasan sepanjang khatulistiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rute khusus ini secara instan tanpa rumus umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meridian sama (Δλ = 0°): menuju utara = 000°, menuju selatan = 180°.</li>
    <li>Khatulistiwa sama (φ₁ = φ₂ = 0°): menuju timur = 090°, menuju barat = 270°.</li>
    <li>Berlaku pula untuk lintasan melewati kutub (Δλ = 180°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus degenerasi di mana segitiga navigasi meruntuh menjadi satu garis busur lingkaran besar, arah haluan bernilai konstan tepat pada empat arah kardinal. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah Δλ = 0° atau φ₁ = φ₂ = 0°. 2. Tentukan arah kardinal langsung. 3. Lewati evaluasi pembagian oleh sin σ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari (10° LU, 110° BT) ke (30° LS, 110° BT) sepanjang meridian yang sama, haluan awal dan akhir konstan 180° dengan jarak 40° × 60 = 2.400 nm. Latihan: Tentukan haluan awal dan jarak dari (0°, 120° BT) ke (0°, 135° BT).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika Δλ = 180° di luar khatulistiwa, jalur terpendek melewati salah satu kutub terdekat (arah 000° atau 180°).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus uji unit untuk memeriksa kebenaran perangkat hitung di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus hukum sinus saat sin Δλ = 0 tanpa memeriksa tanda cos φ.</p>
  </details>
  <details>
  <summary><h3>E. Latihan singkat penentuan haluan awal lintas samudra</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan konversi koordinat, Δλ terpendek, dan atan2 untuk rute antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu perhitungan haluan awal utuh tanpa kesalahan tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi tanda φ dan λ kedua kota.</li>
    <li>Periksa apakah rute melintasi meridian 180°.</li>
    <li>Uji hasil terhadap prediksi arah lengkungan ke kutub.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi uji kualitatif dan komputasi atan2 merupakan praktik baku sebelum menyusun daftar titik belok pelayaran. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi koordinat. 2. Hitung Δλ. 3. Evaluasi y dan x lalu atan2(y, x). 4. Uji apakah arah condong ke kutub.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Amsterdam (52,37°, 4,90°) ke Tokyo (35,68°, 139,77°) memiliki Δλ = +134,87° dan menghasilkan haluan awal 35,4° (timur laut melewati Rusia utara). Latihan: Hitung haluan awal untuk rute Sydney (−33,87°, 151,21°) ke Los Angeles (34,05°, −118,24°).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan penghindaran wilayah udara terlarang atau perairan dangkal.</p>
  <h4>Keterkaitan</h4>
  <p>Diteruskan langsung ke perhitungan haluan akhir di Bab 6 dan titik puncak di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa rute Amsterdam–Tokyo berangkat jauh ke utara (035°) bukan ke timur (090°).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menentukan Arah Akhir (Final Bearing) Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menghitung sudut kedatangan di pelabuhan tujuan serta mengkuantifikasi total perputaran haluan sepanjang rute.</p>
  <details>
  <summary><h3>A. Metode balik dari titik tujuan B ke A</h3></summary>
  <p><strong>Catatan:</strong> Menghitung haluan akhir sebagai arah resiprokal dari haluan awal yang diukur dari B kembali ke A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung haluan akhir ortodrom secara konsisten menggunakan kembali fungsi haluan awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung θ_BA = haluan awal dari tujuan B menuju asal A.</li>
    <li>Tambahkan 180° lalu ambil modulo 360°.</li>
    <li>Berlaku umum di kedua belahan bumi tanpa rumus tambahan baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena jalur ortodrom AB dan BA terletak pada lingkaran besar yang sama, sudut kedatangan di B adalah arah berlawanan dari arah keberangkatan B menuju A: θ_akhir = (θ_BA + 180°) mod 360°. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tukar posisi (φ₁, λ₁) dan (φ₂, λ₂). 2. Hitung Δλ_balik = −Δλ. 3. Evaluasi θ_BA dengan atan2. 4. Hitung θ_akhir = (θ_BA + 180°) mod 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Tokyo ke San Francisco, θ_BA (San Francisco ke Tokyo) adalah 303,3°; sehingga haluan tiba di San Francisco adalah (303,3° + 180°) mod 360° = 123,3° (tenggara!). Latihan: Hitung haluan akhir untuk rute Amsterdam–Tokyo jika haluan awal dari Tokyo ke Amsterdam diketahui 334,2°.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini memerlukan dua kali pemanggilan rumus haluan awal (satu maju, satu balik).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung perhitungan Bab 5 dengan profil perubahan arah sepanjang jalur di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil langsung θ_BA sebagai haluan kedatangan tanpa memutarnya 180°.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung total perubahan haluan sepanjang rute</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih sudut terpendek antara haluan awal dan haluan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai seberapa besar kapal atau pesawat harus terus membelok saat mengikuti jalur terpendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih arah ΔB = θ_akhir − θ_awal (dinormalisasi ke [−180°, +180°]).</li>
    <li>Tanda positif berarti berbelok ke kanan (searah jarum jam).</li>
    <li>Tanda negatif berarti berbelok ke kiri (berlawanan arah jarum jam).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besarnya perputaran total ΔB sepanjang busur ortodrom mencerminkan kuatnya efek konvergensi meridian yang dilalui lintasan tersebut. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung θ_awal dan θ_akhir. 2. Hitung d = θ_akhir − θ_awal. 3. Sesuaikan ke [−180°, +180°].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tokyo–San Francisco berubah dari 54,4° ke 123,3°, artinya pesawat membelok ke kanan sebesar +68,9°. Sebaliknya Cape Town–Perth berubah dari 120,7° ke 57,2° (berbelok ke kiri -63,5°). Latihan: Hitung besar dan arah perputaran haluan rute Amsterdam–Tokyo.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan belokan lokal saat menghindari badai atau pulau.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembagian jumlah waypoint: semakin besar |ΔB|, semakin rapat titik belok yang diperlukan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan selisih mutlak tanpa normalisasi 360° ketika rute melintasi arah Utara (misal 355° ke 010° dianggap berubah 345°).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan haluan awal, akhir, dan lokasi titik puncak</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah titik lintang tertinggi (vertex) berada di dalam atau di luar segmen AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi keberadaan titik puncak di antara A dan B cukup dari kuadran θ_awal dan θ_akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika haluan melewati 090° atau 270° sepanjang perjalanan, maka vertex terletak di antara A dan B.</li>
    <li>Jika kedua haluan sama-sama di kuadran utara atau sama-sama di selatan, vertex berada di luar segmen.</li>
    <li>Uji cepat yang sangat efektif untuk rute lintang menengah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik puncak (vertex) di belahan bumi utara, jalur ortodrom berjalan tepat mendatar ke timur (090°) atau ke barat (270°). Oleh karena itu, perubahan komponen haluan utara-selatan menandai keberadaan vertex internal. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan cos(θ_awal) dan cos(θ_akhir). 2. Jika tandanya berlawanan (misal satu menuju utara, satu menuju selatan), vertex berada di antara A dan B. 3. Jika tandanya sama, vertex berada di perpanjangan lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tokyo–San Francisco berangkat pada 54,4° (utara, cos lebih dari 0) dan tiba pada 123,3° (selatan, cos kurang dari 0), sehingga vertex berada di antara kedua kota. Sebaliknya Jakarta–Singapura berangkat 338,4° dan tiba 338,5° (keduanya utara). Latihan: Uji apakah rute Amsterdam–Tokyo memuat vertex di dalam segmen AB.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan lokasi relatif vertex terhadap segmen AB, belum menghitung koordinat pastinya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah seleksi wajib sebelum menerapkan aturan Napier pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap rute jarak jauh pasti melewati titik puncak di tengah perjalanan.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan haluan per 100 mil laut</h3></summary>
  <p><strong>Catatan:</strong> Menaksir laju perubahan arah rata-rata untuk membantu perwira jaga mengatur frekuensi koreksi kemudi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju belok rata-rata (°/100 nm dan °/jam).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju belok jarak = |ΔB| / (s_nm / 100).</li>
    <li>Laju belok waktu = laju belok jarak × (kecepatan dalam knot / 100).</li>
    <li>Menentukan apakah sistem autopilot perlu penyesuaian tiap jam atau tiap jaga 4 jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pelayaran laut nyata, kapal tidak terus-menerus memutar kemudi secara kontinu, melainkan memotong ortodrom menjadi segmen loxodrom pendek dengan perubahan haluan berkala. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total |ΔB| dan jarak s_nm. 2. Bagi |ΔB| dengan (s_nm/100). 3. Kalikan dengan V/100 untuk laju per jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York (|ΔB| = 57,1°, s = 3.007,8 nm), laju perubahan rata-rata adalah 1,90° per 100 nm. Untuk kapal 20 knot, arah berubah hanya sekitar 0,38° per jam. Latihan: Hitung perubahan haluan per jam untuk kapal 15 knot pada rute Tokyo–San Francisco.</p>
  <h4>Batas Cakupan</h4>
  <p>Laju perubahan sebenarnya tidak seragam; paling cepat terjadi di dekat lintang tertinggi (vertex).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung saat merancang interval waypoint pada Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jarak dalam kilometer saat menghitung kecepatan dalam satuan knot.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan uji silang arah awal dan akhir</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi simetri aturan sinus sferis: cos φ₁ sin θ_awal = cos φ₂ sin θ_akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketepatan haluan awal dan akhir menggunakan invariansi Clairaut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi Clairaut: cos φ₁ sin θ_awal = cos φ₂ sin θ_akhir = konstan = cos φ_vertex.</li>
    <li>Dapat dipakai untuk mendeteksi kesalahan hitung satu angka pun.</li>
    <li>Berlaku sepanjang seluruh titik pada satu lingkaran besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi Clairaut menyatakan bahwa pada setiap titik (φ, λ) sepanjang suatu ortodrom dengan sudut haluan lokal θ, hasil kali cos φ · |sin θ| bernilai tetap dan sama dengan kosinus lintang titik puncaknya. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung K₁ = cos φ₁ · sin θ_awal. 2. Hitung K₂ = cos φ₂ · sin θ_akhir. 3. Pastikan |K₁ − K₂| mendekati nol (dalam batas pembulatan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: London–New York: cos(51,51°) sin(288,3°) ≈ −0,591 dan cos(40,71°) sin(231,2°) ≈ −0,591 (identik!). Latihan: Gunakan invariansi Clairaut untuk memeriksa pasangan θ_awal = 54,4° dan θ_akhir = 123,3° pada rute Tokyo–San Francisco.</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji besar sinus, sehingga tidak membedakan θ dari 180° − θ (tetap butuh cek kuadran).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung melahirkan rumus lintang titik puncak pada Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sinus haluan tanpa memeriksa kesesuaian tanda timur (+) dan barat (−).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Titik Puncak Lintasan (Vertex) dan Pelayaran Gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan titik lintang paling utara atau paling selatan pada ortodrom beserta penerapannya untuk menghindari batas es kutub.</p>
  <details>
  <summary><h3>A. Menentukan lintang vertex dengan aturan Napier</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintang tertinggi |φ_v| menggunakan segitiga siku-siku sferis di titik puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lintang vertex secara cepat langsung dari titik awal dan haluan awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada vertex V, sudut jalur terhadap meridian tepat 90°.</li>
    <li>Dari aturan Napier / Clairaut: cos φ_v = |cos φ₁ · sin θ_awal|.</li>
    <li>Makin kecil |sin θ_awal|, makin dekat jalur melintas ke kutub.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga sferis P-A-V memiliki sudut siku-siku di V (karena ortodrom tegak lurus meridian di puncaknya). Menurut aturan Napier, sin(90° − φ_v) = cos φ_v = cos φ₁ · |sin θ_awal|. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi k = |cos φ₁ · sin θ_awal|. 2. Hitung |φ_v| = arccos(k). 3. Beri tanda sesuai kutub terdekat yang dilengkungi lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rute London–New York (φ₁ = 51,51°, θ_awal = 288,3°), diperoleh cos φ_v = 0,6224 × 0,9494 = 0,5909, sehingga φ_v = 53,78° LU. Latihan: Hitung lintang vertex untuk rute Tokyo (35,68° LU) ke San Francisco (θ_awal = 54,4°).</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap lingkaran besar selalu memiliki dua vertex antipodal (satu di utara, satu di selatan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pembatasan lintang es pada subbab pelayaran gabungan (7.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar cos φ₁ dengan sin φ₁ sehingga lintang puncak jatuh jauh di bawah lintang kota asal.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan bujur vertex</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih bujur Δλ_v dari titik keberangkatan A menuju titik puncak V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan koordinat penuh (φ_v, λ_v) dari titik puncak ortodrom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari aturan Napier: cos Δλ_v = tan φ₁ / tan φ_v (dengan tanda kutub yang sesuai).</li>
    <li>Jika perjalanan ke timur (sin θ_awal lebih dari 0), λ_v = λ₁ + Δλ_v.</li>
    <li>Jika perjalanan ke barat (sin θ_awal kurang dari 0), λ_v = λ₁ − Δλ_v.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada segitiga siku-siku P-A-V, sudut di kutub Δλ_v memenuhi cos Δλ_v = tan φ₁ · cot φ_v. Normalisasi akhir memastikan λ_v berada dalam [−180°, +180°]. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan φ_v ≠ 0° dan bukan jalur meridian murni. 2. Evaluasi Δλ_v = arccos(tan φ₁ / tan φ_v). 3. Tambahkan ke λ₁ untuk haluan timur atau kurangkan untuk haluan barat, lalu normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rute London (51,51° LU, −0,13°) menuju New York dengan φ_v = 53,78° LU dan haluan ke barat: Δλ_v = arccos(tan 51,51° / tan 53,78°) = 22,87°. Jadi λ_v = −0,13° − 22,87° = −23,00° (23° BB, di Atlantik Utara!). Latihan: Hitung bujur vertex untuk rute Amsterdam–Tokyo.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada rute tepat di khatulistiwa, rumus tidak berlaku karena tan φ₁ / tan φ_v = 0/0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik patokan utama untuk menghitung koordinat titik-titik antara (waypoints) di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menambahkan Δλ_v tanpa memperhatikan apakah kapal berlayar ke timur atau ke barat.</p>
  </details>
  <details>
  <summary><h3>C. Titik persilangan khatulistiwa (nodes)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bujur tempat suatu lingkaran besar lintas belahan memotong garis khatulistiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi lintang 0° yang dilalui jalur penerbangan antarbelahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap lingkaran besar memotong khatulistiwa di dua titik bujur berjarak tepat 180°.</li>
    <li>Titik potong khatulistiwa selalu berjarak bujur tepat 90° dari bujur vertex.</li>
    <li>Arah jalur di khatulistiwa berimpit dengan sudut inklinasi i = |φ_v|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Node (simpul khatulistiwa) terletak tepat pada λ_node = λ_v ± 90° (dinormalisasi ke [−180°, +180°]). Sudut potongnya terhadap khatulistiwa adalah inklinasi i = φ_v. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung bujur vertex λ_v. 2. Tambahkan dan kurangkan 90° untuk memperoleh dua bujur node. 3. Pilih node yang berada di antara λ₁ dan λ₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila vertex suatu penerbangan terletak pada (52° LU, 140° BT), kedua titik potong khatulistiwanya berada di bujur 50° BT dan 130° BB. Latihan: Tentukan kedua bujur node apabila vertex sebuah rute berada di bujur 23° BB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi jalur ortodrom yang seluruhnya berada tepat di atas khatulistiwa.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan penentuan pergantian belahan bumi serta konversi zona waktu di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik potong khatulistiwa selalu berada di tengah-tengah rata-rata aritmetika λ₁ dan λ₂.</p>
  </details>
  <details>
  <summary><h3>D. Pelayaran gabungan (composite sailing)</h3></summary>
  <p><strong>Catatan:</strong> Membatasi lintang maksimum pelayaran kapal laut dengan menyisipkan segmen paralel di antara dua busur ortodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun strategi rute gabungan ketika vertex asli melewati batas es atau cuaca ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terdiri atas tiga segmen: ortodrom A ke V₁, paralel batas φ_max dari V₁ ke V₂, dan ortodrom V₂ ke B.</li>
    <li>Pada V₁ dan V₂, jalur ortodrom menyinggung tepat paralel φ_max (haluan 090° atau 270°).</li>
    <li>Lebih pendek dari loxodrom penuh, namun lebih aman daripada ortodrom murni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelayaran gabungan (composite great-circle sailing) ditetapkan ketika |φ_v| melebihi batas lintang aman φ_max. Jarak total s_gab = s(A→V₁) + R·cos(φ_max)·|Δλ(V₁→V₂)| + s(V₂→B). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cos(Δλ₁) = tan φ₁ / tan φ_max dan cos(σ₁) = sin φ₁ / sin φ_max. 2. Lakukan hal yang sama untuk tujuan B (memperoleh Δλ₂ dan σ₂). 3. Hitung sisa selisih bujur paralel Δλ_p = |Δλ| − Δλ₁ − Δλ₂ dan jaraknya = R·cos(φ_max)·Δλ_p. 4. Jumlahkan ketiga segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kapal bertolak dari φ₁ = 40° LU ke φ₂ = 40° LU dengan Δλ = 90° tetapi dibatasi φ_max = 45° LU, maka tiap sisi ortodrom memiliki Δλ₁ = arccos(tan 40°/tan 45°) = 32,96° dan σ₁ = arccos(sin 40°/sin 45°) = 24,62° (1.477 nm), menyisakan paralel Δλ_p = 24,08° sepanjang 1.022 nm. Total s_gab = 3.976 nm. Latihan: Jelaskan syarat agar segmen paralel V₁V₂ benar-benar muncul.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi batas lintang konstan (sederhana); rute es nyata mengikuti batas musiman yang melengkung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori ortodrom murni dengan kajian kasus rencana pelayaran di Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan Δλ_p dengan cos(φ_max) ketika menghitung panjang segmen lintasan paralel.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan vertex internal vs eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat membaca posisi vertex terhadap rentang rute perjalanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah φ_max memengaruhi rute suatu pasangan kota.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Vertex internal: lintang tertinggi dicapai di tengah rute.</li>
    <li>Vertex eksternal: lintang tertinggi dicapai di salah satu ujung (A atau B).</li>
    <li>Bila |φ_max| lebih besar dari |φ_v|, jalur gabungan tidak diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai lintang puncak rute pada segmen AB adalah maksimum antara |φ₁|, |φ₂|, dan (bila vertex internal) |φ_v|. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji keberadaan vertex internal via tanda cos θ_awal dan cos θ_akhir. 2. Bandingkan nilai maksimum tersebut dengan φ_max. 3. Pilih ortodrom murni atau pelayaran gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Sydney (−33,87°) ke Los Angeles (+34,05°), kedua titik di belahan berbeda sehingga tidak pernah mencapai lintang kutub di atas 34,1° selama di antara kedua kota. Latihan: Sebutkan dua contoh pasangan pelabuhan di Atlantik Utara atau Pasifik Utara yang paling sering memakai pelayaran gabungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembatasan kedalaman laut atau arus samudra.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cek awal sebelum menyusun tabel rute di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan pelayaran gabungan padahal |φ_v| masih di bawah batas lintang aman φ_max.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Loxodrom (Rhumb Line) dan Perbandingannya dengan Ortodrom</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkontraskan lintasan haluan tetap (loxodrom) yang tampak lurus di peta Mercator dengan lintasan terpendek (ortodrom).</p>
  <details>
  <summary><h3>A. Pengertian loxodrom dan sifat sudut tetap</h3></summary>
  <p><strong>Catatan:</strong> Memahami kurva spiral yang memotong setiap meridian pada sudut haluan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan geometris dan operasional antara loxodrom dan ortodrom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Loxodrom memotong semua meridian pada sudut haluan C yang sama.</li>
    <li>Tampak sebagai garis lurus pada proyeksi peta Mercator.</li>
    <li>Selain khatulistiwa dan meridian, loxodrom selalu lebih panjang daripada ortodrom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loxodrom (rhumb line) adalah kurva pada permukaan bola yang menjaga azimut sejati konstan. Di lintang tinggi, kurva ini membentuk spiral menuju kutub (loxodromic spiral). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan lintasan pada globe: ortodrom melengkung ke kutub, loxodrom melengkung ke arah khatulistiwa relatif terhadap ortodrom. 2. Tentukan apakah kesederhanaan kemudi lebih penting daripada penghematan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Tokyo–San Francisco via loxodrom menempuh haluan tetap 88,5° sepanjang 4.708,1 nm, lebih panjang 244,9 nm dibandingkan ortodrom (4.463,2 nm). Latihan: Sebutkan dua jenis garis di bumi yang sekaligus merupakan ortodrom dan loxodrom.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada loxodrom di model bola; mengabaikan koreksi meridional parts elipsoid.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman mengapa navigator memakai Mercator untuk segmen pendek namun ortodrom untuk lintas samudra.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira garis lurus yang ditarik dengan penggaris di peta Mercator selalu merupakan jarak terpendek di bumi.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung selisih lintang isometrik dan haluan loxodrom</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus bagian meridian (meridional parts) bola untuk menghitung haluan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung azimut tetap loxodrom antara dua koordinat geografis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih lintang terproyeksi Δψ = ln[tan(π/4 + φ₂/2) / tan(π/4 + φ₁/2)].</li>
    <li>Haluan loxodrom C = atan2(Δλ, Δψ) dengan Δλ dan Δψ dalam radian.</li>
    <li>Di khatulistiwa, Δψ = 0 sehingga C = 090° atau 270°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proyeksi Mercator bola, koordinat vertikal isometrik ψ = ln tan(π/4 + φ/2) meregangkan skala lintang sebesar sec φ agar sudut lokal terjaga (konformal). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah φ₁, φ₂, dan Δλ terpendek ke radian. 2. Hitung Δψ = ln[tan(π/4 + φ₂/2) / tan(π/4 + φ₁/2)]. 3. Evaluasi C = (deg(atan2(Δλ, Δψ)) + 360°) mod 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London (51,51°, −0,13°) ke New York (40,71°, −74,01°), Δψ = −0,2757 rad dan Δλ = −1,2895 rad, menghasilkan haluan tetap loxodrom C = 258,0°. Latihan: Hitung haluan loxodrom dari Cape Town (−33,92°, 18,42°) ke Perth (−31,95°, 115,86°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel meridional parts WGS 84 yang mengandung suku eksentrisitas e.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung setiap kaki (leg) loxodrom pendek pada tabel rute di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Δφ biasa menggantikan Δψ pada pembagi atan2 sehingga sudut haluan meleset di lintang tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung jarak loxodrom (Mercator sailing)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang kurva haluan tetap menggunakan faktor skala lintang q = Δφ / Δψ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak loxodrom bola secara akurat termasuk kasus lintang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umumnya q = Δφ / Δψ; bila φ₁ = φ₂ (Δψ = 0), gunakan limit q = cos φ₁.</li>
    <li>Jarak sudut loxodrom σ_lox = √(Δφ² + (q·Δλ)²).</li>
    <li>Jarak fisik s_lox = R · σ_lox.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode pelayaran Mercator menentukan jarak loxodrom s_lox = R·√(Δφ² + (q·Δλ)²), dengan q sebagai faktor kosinus lintang efektif rata-rata. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δφ, Δλ (radian), dan Δψ. 2. Tentukan q = Δφ/Δψ (atau cos φ₁ bila |Δψ| mendekati nol). 3. Hitung s_lox = R·√(Δφ² + (q·Δλ)²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Amsterdam–Tokyo, s_lox = 10.833,1 km (5.849,4 nm) berbanding ortodrom 9.292,3 km (5.017,4 nm). Latihan: Hitung jarak loxodrom dan ortodrom sepanjang paralel 60° LU dari bujur 0° ke bujur 60° BT.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus garis lurus paralel (φ₁ = φ₂) adalah batas matematis di mana q = cos φ₁.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan tolok ukur efisiensi rute di Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi Δφ dengan Δψ saat kedua kota memiliki lintang sama persis (pembagian nol).</p>
  </details>
  <details>
  <summary><h3>D. Kapan selisih ortodrom-loxodrom dapat diabaikan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria keputusan praktis berdasarkan jarak tempuh dan lintang rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan cukup memakai loxodrom tanpa merugikan bahan bakar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di lintang rendah (|φ| kurang dari 15°) atau jarak kurang dari 500 nm, selisihnya sangat tipis.</li>
    <li>Pada rute utara-selatan murni, selisihnya tepat nol.</li>
    <li>Pada lintang menengah-tinggi dengan Δλ besar, ortodrom unggul mutlak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih jarak ortodrom terhadap loxodrom kira-kira proporsional terhadap kuadrat Δλ dan kuadrat sin φ, sehingga melonjak drastis di lintang di atas 35° untuk rute timur-barat. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jarak kasar s dan lintang tengah φ_m. 2. Hitung selisih s_lox − s_ort. 3. Jika penghematan kurang dari 1–5 nm, loxodrom praktis sudah memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Jakarta–Singapura (487,2 nm), s_lox dan s_ort identik sampai satu desimal km (902,4 km). Namun pada Amsterdam–Tokyo, selisihnya melonjak menjadi 831,9 nm (1.540,8 km)! Latihan: Jelaskan mengapa kapal pesisir pendek di Indonesia hampir selalu memakai haluan tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang ekonomis bahan bakar bergantung pada jenis kapal atau pesawat dan kondisi arus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan pertimbangan efisiensi pada soal perencanaan pelayaran di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tabel ortodrom rumit untuk pelayaran antarpulau sejauh 40 nm.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan sifat kedua lintasan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum beda jarak, haluan, tampilan di peta Mercator, dan penggunaan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kedua jalur secara sistematis tanpa tertukar rumus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak: ortodrom paling pendek; loxodrom selalu sama atau lebih panjang.</li>
    <li>Haluan: ortodrom terus berubah; loxodrom konstan.</li>
    <li>Peta Mercator: ortodrom melengkung ke kutub; loxodrom garis lurus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi navigasi modern memadukan keduanya: menentukan rute makro sebagai busur ortodrom lalu menjalankannya sebagai rangkaian kaki loxodrom pendek antar-waypoint. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan koordinat waypoint di atas ortodrom. 2. Hubungkan pasangan waypoint berurutan dengan loxodrom. 3. Bandingkan total kaki loxodrom terhadap ortodrom eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memecah rute London–New York menjadi 6 kaki loxodrom sepanjang 500 nm menghasilkan total jarak hanya berselisih kurang dari 2 nm dari ortodrom murni. Latihan: Sebutkan 3 perbedaan utama ortodrom dan loxodrom dalam satu ringkasan poin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas navigasi parabola atau lintasan minimum waktu dalam arus kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep penghubung menuju peta proyeksi (Bab 9) dan tabel rute (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap segmen penghubung dua waypoint ortodrom harus selalu mengikuti rumus ortodrom ulang meskipun jaraknya sangat pendek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Peta, Proyeksi, dan Representasi Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa bentuk jalur ortodrom berubah drastis pada proyeksi Mercator, Gnomonik, dan Polar Stereografik.</p>
  <details>
  <summary><h3>A. Distorsi peta Mercator dan tampilan ortodrom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat konformal Mercator dan pelebaran skala lintang sebesar sec φ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca mengapa rute Greenland tampak memutar di peta dinding kelas padahal terpendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mercator menjaga sudut lokal (konformal) tetapi mendistorsi luas di lintang tinggi.</li>
    <li>Garis lurus di Mercator adalah loxodrom, bukan ortodrom.</li>
    <li>Ortodrom selalu tampak melengkung menjauhi khatulistiwa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada peta Mercator, faktor skala lokal membesar sebanding dengan sec φ = 1/cos φ, sehingga Greenland tampak hampir seukuran Afrika. Konsekuensinya, garis lurus visual di peta bukan jarak terpendek di bola. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jarak visual di peta terhadap jarak hitung sferis. 2. Periksa lintang tempat kedua kota berada. 3. Ingat bahwa busur yang tampak lebih panjang di lintang tinggi bisa jauh lebih pendek secara fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintang 60°, faktor skala Mercator adalah sec(60°) = 2,00 (panjang membengkak 2 kali lipat, luas membengkak 4 kali lipat). Latihan: Hitung faktor pembesaran skala Mercator linear dan luas pada lintang 45° LU dan 70° LU.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan integral transformasi konformal Mercator dengan kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan salah paham visual sebelum siswa membuat sketsa proyeksi Gnomonik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penggaris di peta Mercator untuk mengukur jarak lintas samudra dengan satu skala khatulistiwa.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Gnomonik untuk perencanaan ortodrom</h3></summary>
  <p><strong>Catatan:</strong> Memahami proyeksi sentral dari pusat bumi yang memetakan setiap lingkaran besar menjadi garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan peta Gnomonik untuk memetakan jalur ortodrom lalu memindahkannya ke peta Mercator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pandang proyeksi berada tepat di pusat bola bumi.</li>
    <li>Semua lingkaran besar (termasuk ortodrom) tergambar sebagai garis lurus.</li>
    <li>Tidak mampu memetakan seluruh belahan bumi dalam satu lembar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi Gnomonik memproyeksikan titik permukaan bola dari pusat O ke bidang singgung. Karena bidang yang melalui O selalu memotong bidang singgung pada satu garis lurus, setiap ortodrom menjadi garis lurus di peta Gnomonik. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot titik awal A dan tujuan B pada peta Gnomonik. 2. Tarik satu garis lurus dari A ke B. 3. Baca koordinat titik-titik potong meridian setiap 5° atau 10° bujur. 4. Pindahkan koordinat tersebut ke peta Mercator untuk eksekusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada peta Gnomonik Atlantik Utara, garis lurus London–New York terlihat memotong dekat pantai selatan Irlandia, melintasi selatan Greenland/Islandia menuju Newfoundland. Latihan: Jelaskan mengapa peta Gnomonik jarang dipakai sebagai peta kemudi langsung di anjungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Distorsi sudut dan jarak sangat ekstrem di tepi peta sehingga tidak konformal.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan cara grafis klasik bagi tabel waypoint numerik yang akan dibangun di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sudut haluan langsung dari peta Gnomonik menggunakan busur derajat biasa.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Polar dan rute lintang tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kemudahan pemetaan rute lintas Kutub Utara atau Selatan pada proyeksi azimuthal polar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan alasan penerbangan Eurasia–Amerika Utara melintasi wilayah Arktik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meridian tergambar sebagai jari-jari lurus memancar dari kutub.</li>
    <li>Paralel tergambar sebagai lingkaran konsentris.</li>
    <li>Rute lintas kutub terlihat hampir lurus dan pendek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proyeksi azimuthal polar yang berpusat di Kutub Utara, simetri radial menghilangkan ilusi jarak panjang antar-meridian di lintang tinggi. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan kedua kota pada koordinat polar (r = fungsi kolintang, sudut = bujur). 2. Hubungkan secara dekat melintasi pusat kutub bila |Δλ| mendekati 180°. 3. Verifikasi jarak dengan rumus haversine.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Amsterdam (52,37° LU, 4,90° BT) ke Tokyo (35,68° LU, 139,77° BT) hanya berbeda bujur 134,87° sehingga sangat efisien memotong belahan Arktik sepanjang 9.292,3 km. Latihan: Gambarkan secara sketsa posisi London (0°), New York (74° BB), dan Tokyo (140° BT) di lingkaran kutub.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas politis jalur penerbangan kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman kajian kasus penerbangan antarbenua di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur bujur secara searah jarum jam tanpa memeriksa aturan pandangan dari atas Kutub Utara.</p>
  </details>
  <details>
  <summary><h3>D. Skala lokal dan distorsi jarak di peta</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan skala utama (nominal) dan faktor skala lokal di luar titik/garis singgung peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai skala lintang setempat di tepi peta Mercator secara benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala tepi peta Mercator berubah seiring naiknya lintang.</li>
    <li>Ukur jarak pendek selalu menggunakan skala lintang tepat di samping jalur kapal.</li>
    <li>1 menit lintang setempat ≈ 1 mil laut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena jarak antar-paralel meregang seiring sec φ, navigator hanya boleh mengambil ukuran jangka dari garis lintang yang berhadapan langsung dengan segmen pelayaran. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan lintang rata-rata segmen pendek di peta. 2. Pindahkan bukaan jangka ke skala tepi kiri/kanan pada lintang tersebut. 3. Baca panjang dalam menit busur (mil laut).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukaan jangka selebar 1 cm di dekat khatulistiwa dapat mewakili 60 nm, sedangkan bukaan 1 cm yang sama pada lintang 60° LU hanya mewakili sekitar 30 nm. Latihan: Jelaskan galat yang terjadi bila seorang navigator mengukur rute di dekat Islandia memakai skala khatulistiwa.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat untuk pembacaan jarak grafis pada peta kertas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi praktik keselamatan penting saat melakukan pemeriksaan visual rute di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak pada peta Mercator menggunakan garis bujur bawah peta alih-alih garis lintang samping.</p>
  </details>
  <details>
  <summary><h3>E. Transfer waypoint dari peta Gnomonik ke Mercator</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur kolaboratif antara kedua jenis peta klasik untuk keselamatan navigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata urutan pemeriksaan saat memindahkan koordinat dari peta perencanaan ke peta kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan batas es atau gosong karang di peta Mercator.</li>
    <li>Tandai garis lurus di peta Gnomonik dan cek apakah menabrak bahaya.</li>
    <li>Salin titik koordinat per 5° bujur ke peta Mercator dan hubungkan dengan garis lurus loxodrom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknik gabungan Gnomonik-Mercator mengubah masalah kurva lengkung di bola menjadi serangkaian garis lurus mudah diikuti di anjungan kapal. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot A dan B di Gnomonik. 2. Ambil minimal 5–8 titik koordinat perantara. 3. Plot titik tersebut di Mercator. 4. Hitung ulang jarak & haluan tiap kaki secara numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Tokyo–San Francisco (Δλ = 97,81°), memilih waypoint setiap 10° bujur menghasilkan 9 hingga 10 titik antara yang menjaga penyimpangan terhadap ortodrom eksak sangat kecil. Latihan: Urutkan empat langkah memindahkan rute kapal dari peta Gnomonik ke peta kerja Mercator.</p>
  <h4>Batas Cakupan</h4>
  <p>Saat ini banyak diotomatisasi oleh ECDIS, namun prinsip kerjanya wajib dipahami untuk cadangan darurat.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembangunan tabel rute numerik penuh pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin koordinat dengan tertukar bujur timur dan barat ketika melintasi meridian tanggal 180°.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Menyusun Tabel Rute dan Titik Antara (Waypoints)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur sistematis untuk membagi satu ortodrom panjang menjadi daftar titik koordinat (waypoints), jarak tiap segmen, haluan, dan estimasi akumulasi jarak.</p>
  <details>
  <summary><h3>A. Interpolasi titik antara menurut pecahan jarak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus interpolasi bola (slerp) untuk menentukan posisi tepat pada fraksi f ∈ [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat titik antara pada sembarang persentase jarak tempuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel fraksi f dari 0 (asal A) hingga 1 (tujuan B).</li>
    <li>a = sin((1 − f)σ) / sin σ dan b = sin(fσ) / sin σ.</li>
    <li>Ubah kembali vektor kartesian (x, y, z) ke (φ, λ).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi sferis linear (slerp) menjamin setiap titik antara berada tepat di atas busur lingkaran besar AB dengan jarak tepat f·σ dari A. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak sudut σ. 2. Evaluasi bobot a dan b. 3. Hitung x = a cos φ₁ cos λ₁ + b cos φ₂ cos λ₂; y = a cos φ₁ sin λ₁ + b cos φ₂ sin λ₂; z = a sin φ₁ + b sin φ₂. 4. Kembalikan φ = atan2(z, √(x²+y²)) dan λ = atan2(y, x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik tengah (f = 0,5) pada rute London–New York menghasilkan koordinat sekitar (51,7° LU, 39,9° BB), jauh di utara garis lintang rata-rata (46,1° LU). Latihan: Jelaskan mengapa rata-rata linier ((φ₁+φ₂)/2, (λ₁+λ₂)/2) meleset jauh dari jalur ortodrom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak terdefinisi jika σ = 0° atau tepat 180° (sin σ = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan metode paling seragam untuk membagi rute ke dalam segmen sama panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan interpolasi linear langsung pada lintang dan bujur sehingga jalur keluar jauh dari lingkaran besar.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi waypoint per interval bujur tetap</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lintang ortodrom φ pada bujur λ yang dipilih menggunakan titik puncak (vertex).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi tabel titik potong tiap 5° atau 10° bujur dengan satu rumus pendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan koordinat vertex (φ_v, λ_v) dari Bab 7.</li>
    <li>Rumus: tan φ = tan φ_v · cos(λ − λ_v).</li>
    <li>Sangat populer dalam buku navigasi laut tradisional Bowditch.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap meridian bujur λ, lintang titik di atas ortodrom memenuhi persamaan tangen tan φ = tan φ_v · cos(λ − λ_v). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan φ_v dan λ_v telah diketahui akurat. 2. Pilih deret bujur λ tiap kelipatan 5° atau 10°. 3. Evaluasi φ = arctan(tan φ_v · cos(λ − λ_v)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rute London–New York dengan vertex (53,78° LU, 23,00° BB), tepat di bujur λ = 50° BB diperoleh tan φ = tan(53,78°) × cos(−27°) = 1,2166, sehingga φ = 50,58° LU. Latihan: Hitung lintang titik rute London–New York pada bujur 40° BB dan 60° BB.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang ideal untuk rute yang berjalan hampir utara-selatan karena jarak antar-waypoint menjadi terlalu renggang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil Bab 7 langsung ke penyusunan tabel navigasi siap pakai.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memakai tanda negatif pada lintang belahan selatan saat mengonversi tan φ.</p>
  </details>
  <details>
  <summary><h3>C. Memilih spasi segmen waypoint yang optimal</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan beban kerja perubahan haluan terhadap ketepatan mendekati jarak minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jumlah segmen ideal agar selisih loxodrom bertingkat mendekati nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute pendek (kurang dari 1.000 nm): 2–3 segmen sudah memadai.</li>
    <li>Rute samudra (3.000–5.000 nm): segmen sekitar 300–500 nm atau tiap 5°–10° bujur.</li>
    <li>Di sekitar vertex, perapat interval karena perubahan haluan paling cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan busur ortodrom menjadi segmen loxodrom pendek sebesar 300–500 nm menjaga kehilangan efisiensi jarak di bawah 0,1%. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total jarak s dan perubahan arah |ΔB|. 2. Pilih spasi sehingga perubahan haluan antar-kaki paling banyak 5°–8°. 3. Buat baris titik awal, waypoint, hingga tujuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Tokyo–San Francisco (4.463,2 nm, |ΔB| = 68,9°) membutuhkan sekitar 9–10 waypoint dengan spasi ±450 nm sehingga setiap belokan haluan rata-rata hanya 6°–7°. Latihan: Usulkan jumlah segmen yang masuk akal untuk rute Sydney–Los Angeles (6.519,3 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan operasional nyata tetap menyesuaikan titik laporan ATC atau posisi suar.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah tabel rute yang terlalu padat maupun terlalu kasar pada Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi rute 5.000 nm hanya menjadi 2 kaki loxodrom sehingga efisiensi jalur terpendek hilang.</p>
  </details>
  <details>
  <summary><h3>D. Struktur kolom tabel rencana pelayaran standar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kolom wajib: Nomor, Koordinat Waypoint, Jarak Segmen, Jarak Kumulatif, Sisa Jarak, dan Haluan Kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun satu tabel navigasi lengkap yang siap dibaca di anjungan atau kokpit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sertakan lintang/bujur dalam format desimal maupun DM.</li>
    <li>Kolom jarak segmen dan kumulatif memastikan jumlah akhir sama dengan total rute.</li>
    <li>Kolom haluan kaki mencatat azimut loxodrom antar-waypoint berurutan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel rencana pelayaran baku memuat identitas titik, koordinat terverifikasi, jarak tiap kaki (leg), jarak kumulatif, sisa jarak (DTG), dan haluan loxodrom sejati antar-titik. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan koordinat seluruh waypoint terurut dari asal ke tujuan. 2. Hitung jarak dan haluan tiap pasangan berurutan (i ke i+1). 3. Jumlahkan jarak kumulatif dan pastikan cocok dengan jarak ortodrom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute 3.008 nm yang terbagi atas 6 kaki sekitar 501 nm, pada titik ke-3 jarak kumulatif mencapai ~1.504 nm dan sisa jarak (DTG) tepat ~1.504 nm. Latihan: Sebutkan 5 kolom informasi minimum yang harus ada di tabel pelayaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup kolom ETA (Estimated Time of Arrival) yang dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format luaran standar untuk seluruh proyek studi kasus Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan jumlah total jarak kumulatif untuk uji konsistensi terhadap jarak langsung.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kesesuaian jumlah kaki loxodrom vs ortodrom</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ketidaksamaan segitiga bola sebagai penguji integritas tabel waypoint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa tidak ada waypoint yang melenceng jauh keluar jalur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total panjang kaki loxodrom harus sedikit lebih besar daripada ortodrom murni.</li>
    <li>Selisih wajar untuk spasi 500 nm biasanya kurang dari 0,1% hingga 0,2%.</li>
    <li>Jika total jauh lebih besar (misal +5%), pasti ada salah ketik koordinat satu waypoint.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut sifat geodesik bola, jumlah panjang rangkaian garis hubung antar-waypoint pada ortodrom harus memenuhi s_ort ≤ Σ s_kaki dengan selisih mendekati nol bila partisi diperhalus. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan Σ s_kaki dengan s_ort. 2. Jika Σ s_kaki kurang dari s_ort, periksa galat pembulatan atau rumus jarak. 3. Jika kelebihan lebih dari 1%, periksa ulang koordinat tiap waypoint.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila ortodrom London–New York adalah 3.007,8 nm dan hasil jumlah 6 kaki loxodrom adalah 3.009,1 nm (selisih +0,04%), tabel dinyatakan konsisten dan efisien. Latihan: Jika tabel rute menghasilkan total 2.980 nm padahal ortodrom eksaknya 3.008 nm, apa diagnosis kesalahan yang paling mungkin?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji apakah waypoint berada di daratan atau perairan dangkal (perlu overlay peta).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur audit utama pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil total kaki loxodrom yang lebih pendek daripada jarak ortodrom eksak akibat salah rumus.</p>
  </details>
  <details>
  <summary><h3>F. Contoh tabel waypoint lengkap: London ke New York</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan satu contoh numerik utuh hasil interpolasi bujur dari Bab 10.B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereplikasi setiap baris tabel waypoint lintas samudra secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan vertex (53,78° LU, 23,00° BB).</li>
    <li>Daftar titik antara setiap kelipatan 15° bujur dari −0,13° hingga −74,01°.</li>
    <li>Mencatat haluan kaki yang bergeser halus dari barat-barat laut ke barat daya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan lengkap rumus tan φ = tan φ_v cos(λ − λ_v) menghasilkan koridor jalur terpendek melewati selatan Islandia menuju pesisir timur Kanada dan New York. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi φ untuk λ = −15°, −30°, −45°, −60°. 2. Hitung jarak haversine dan haluan loxodrom untuk 5 segmen. 3. Verifikasi total jarak dan perubahan haluan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik perantara utama meliputi (−15°: 53,2° LU), (−30°: 53,6° LU), (−45°: 52,0° LU), dan (−60°: 47,4° LU), memperlihatkan jelas puncak busur terjadi di antara bujur 15° BB dan 30° BB sebelum turun menuju New York (40,7° LU). Latihan: Tambahkan satu waypoint tambahan pada bujur 23° BB (vertex) dan hitung jaraknya dari titik −15°.</p>
  <h4>Batas Cakupan</h4>
  <p>Jalur udara nyata dapat bergeser sedikit mengikuti Organized Track System (NAT-OTS) Atlantik Utara.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prototipe langsung bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan titik puncak di dalam daftar waypoint saat melewati wilayah lintang tertinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum dan Diagnosis Galat Navigasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima sumber galat paling sering muncul dalam perhitungan jarak serta haluan lingkaran besar agar pembaca mampu mendeteksinya secara dini.</p>
  <details>
  <summary><h3>A. Salah satuan derajat dan radian pada kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak memasukkan nilai derajat langsung ke mode radian dan sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki keluaran jarak atau haluan yang tidak masuk akal akibat salah mode sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala khas: nilai jarak negatif, di luar [0, 20.015] km, atau nol semu.</li>
    <li>Pencegahan: selalu tulis label satuan (° atau rad) pada setiap baris langkah kerja.</li>
    <li>Uji cepat: bandingkan dengan aturan 60 nm/derajat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat mode sudut adalah penyebab kegagalan komputasi paling umum. Setiap fungsi trigonometri standar pada perangkat lunak membutuhkan masukan radian (rad = deg × π/180). Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa mode DEG/RAD sebelum evaluasi pertama. 2. Lakukan uji sanity sin(30°) = 0,5000. 3. Pastikan sudut pusat σ berada di antara 0 dan π radian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Jakarta–Singapura dengan Δφ = 7,55°, bila dimasukkan langsung sebagai 7,55 rad (≈ 432,6°) ke rumus haversine, hasil jarak meleset menjadi ribuan kilometer yang sama sekali tidak wajar. Latihan: Sebutkan satu uji cepat untuk memastikan kalkulator atau lembar kerja sedang berada dalam mode derajat atau radian.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas galat satuan sudut; tidak membahas bug tipe data floating-point bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin verifikasi yang dimulai di Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi SIN/COS pada spreadsheet otomatis menerima nilai derajat.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan tanda belahan bumi (LS dan BB)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dampak melupakan tanda negatif pada lintang selatan atau bujur barat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi tertukarnya tanda lintang/bujur dengan memetakan rute kasar di kepala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menukar −6,2° menjadi +6,2° memindahkan Jakarta ke utara khatulistiwa.</li>
    <li>Menukar −74,0° menjadi +74,0° memindahkan New York ke Samudra Hindia.</li>
    <li>Uji selisih lintang kasar mencegah galat belahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi tanda baku (+LU/−LS dan +BT/−BB) wajib diterapkan seragam di seluruh variabel sebelum evaluasi trigonometri. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis tabel koordinat bertanda lengkap di baris pertama. 2. Cek kuadran geografis masing-masing kota (NW, NE, SW, SE). 3. Uji apakah selisih lintang sesuai jarak selatan-utara sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Sydney (−33,87°) keliru ditulis +33,87° untuk rute ke Los Angeles (+34,05°), jarak turun drastis dari 12.073,7 km menjadi hanya ~8.260 km (hampir sama dengan Tokyo–San Francisco!). Latihan: Jelaskan bagaimana perubahan tanda bujur dari −0,13° menjadi +0,13° memengaruhi jarak London–New York.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup koreksi kesalahan penulisan basis koordinat (datum shift).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan input dari Bab 2 sebelum masuk ke rumus Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin huruf 'S' atau 'W' tetapi membuang tanda negatif ketika mengetik angka ke kalkulator.</p>
  </details>
  <details>
  <summary><h3>C. Melupakan penyesuaian meridian tanggal 180°</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan rute memutar bumi akibat tidak menormalisasi Δλ ke rentang [−180°, +180°].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung menangkap kasus |Δλ| lebih dari 180° dan mengoreksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute lintas Samudra Pasifik hampir selalu melintasi meridian 180°.</li>
    <li>Normalisasi Δλ: tambah atau kurang 360° hingga masuk rentang [−180°, +180°].</li>
    <li>Periksa apakah arah awal mengarah ke Pasifik (bukan memutar lewat Eurasia).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan penyeberangan antimeridian tidak selalu merusak hasil jarak (karena cos Δλ simetris), namun membalikkan tanda haluan awal sehingga pesawat atau kapal berangkat ke arah sebaliknya! Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δλ = λ₂ − λ₁. 2. Uji kondisi |Δλ| ≤ 180°. 3. Jika gagal, geser ±360° hingga terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Tokyo (+139,77°) ke San Francisco (−122,42°), tanpa koreksi Δλ = −262,19°, sehingga sin(Δλ) bertanda positif dan fungsi haluan dapat mengarah terbalik atau memberi urutan waypoint melewati Eropa. Dengan koreksi, Δλ = +97,81° ke timur. Latihan: Koreksi selisih bujur mentah +250,5° dan −215,0° agar berada pada rentang terpendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rumus haluan dan interpolasi waypoint; jarak haversine tetap tahan terhadap pergeseran 360°.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan Bab 2.C dan Bab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil jarak benar otomatis menjamin arah awal juga benar tanpa menguji Δλ.</p>
  </details>
  <details>
  <summary><h3>D. Kekeliruan membaca haluan kuadran dan atan2</h3></summary>
  <p><strong>Catatan:</strong> Menangani kesalahan penempatan kuadran II/III/IV saat mengonversi sudut lancip ke format tiga angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan memperbaiki kesalahan 180° atau pencerminan terhadap sumbu Utara-Selatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi arctan biasa tidak pernah membedakan kuadran I dari III maupun II dari IV.</li>
    <li>Kesalahan menukar argumen atan2(x, y) menghasilkan cerminan terhadap garis 045°.</li>
    <li>Lupa menambahkan 360° pada keluaran negatif menimbulkan haluan −71° yang tidak baku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap azimut sejati wajib berada dalam rentang [000°, 360°). Pengujian tanda komponen timur (y) dan utara (x) adalah kunci verifikasi kuadran. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda x (utara + / selatan −) dan y (timur + / barat −). 2. Cocokkan kuadran fisik dengan arah mata angin. 3. Pastikan hasil akhir dalam [000°, 360°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari London ke New York, x bernilai positif (lintasan melengkung sedikit ke utara!) dan y bernilai negatif (bergerak ke barat), sehingga arah wajib di kuadran IV (270°–360°, eksak 288,3°). Jika hasil tertulis 108,3°, pasti tanda x dan y terbalik! Latihan: Tentukan kuadran arah yang benar apabila x negatif dan y positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konversi haluan sejati ke magnetik (lihat Bab 3.A).</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi akurasi latihan haluan Bab 5, Bab 6, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil sudut 108° saat kapal seharusnya berlayar ke arah barat.</p>
  </details>
  <details>
  <summary><h3>E. Pembulatan dini pada langkah antara</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana membulatkan sin/cos terlalu awal mengacaukan jarak hingga puluhan kilometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan presisi minimum 6 angka di belakang koma untuk langkah antara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di dekat puncak gelombang cos σ ≈ 1, selisih 0,001 mengubah jarak hingga 280 km!</li>
    <li>Pertahankan minimal 6–8 desimal pada seluruh nilai trigonometri antara.</li>
    <li>Bulatkan hasil akhir saja sesuai keperluan operasional (misal 0,1 nm atau 0,1°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas turunan fungsi invers arccos(u) membesar tak terbatas saat |u| mendekati 1 (du = −sin σ dσ), sehingga pembulatan kecil di langkah antara berakibat fatal pada jarak pendek. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan semua variabel antara di memori kalkulator atau sel spreadsheet penuh. 2. Gunakan haversine agar tidak peka terhadap pembulatan kecil. 3. Bulatkan hanya pada baris laporan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika cos σ sebenarnya 0,9995 (σ ≈ 1,81° ≈ 201 km) dibulatkan menjadi 1,000, maka hasil jarak runtuh menjadi 0 km (galat 100%!). Latihan: Hitung selisih jarak sudut akibat mengubah cos σ dari 0,990 ke 0,995.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis galat floating-point IEEE 754 secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan teknis wajib bagi seluruh latihan hitung manual di Bab 12–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan nilai antara sin φ dan cos Δλ menjadi hanya dua angka desimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur: Perhitungan Jarak Lingkaran Besar</h2></summary>
<p><strong>Catatan:</strong> Bab latihan ini menyajikan lima set perhitungan jarak berjenjang dari rute regional pendek hingga lintas samudra beserta kunci jawaban terverifikasi.</p>
  <details>
  <summary><h3>A. Latihan rute domestik dan regional Asia Tenggara</h3></summary>
  <p><strong>Catatan:</strong> Melatih haversine pada jarak pendek di sekitar khatulistiwa dengan konversi kilometer dan mil laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak pendek lintas laut dengan presisi hingga 0,1 nm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute 1: Jakarta (−6,20°, 106,80°) ke Singapura (1,35°, 103,82°).</li>
    <li>Rute 2: Singapura (1,35°, 103,82°) ke Hong Kong (22,32°, 114,17°).</li>
    <li>Bandingkan hasil eksak terhadap estimasi cepat 60 nm/derajat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintang rendah sekitar khatulistiwa, faktor cos φ mendekati 1 sehingga perhitungan estimasi cepat bekerja sangat akurat. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δφ dan Δλ dalam radian. 2. Evaluasi nilai a dan σ via haversine. 3. Konversi ke nm dan km. 4. Bandingkan dengan kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Singapura ke Hong Kong menghasilkan σ = 23,26°, jarak 2.586,4 km (1.396,6 nm). Latihan: Verifikasi jarak Jakarta–Singapura (902,4 km / 487,2 nm) dan hitung selisihnya terhadap estimasi Pythagoras datar.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinat berupa titik referensi pusat kota, bukan koordinat ambang landasan atau pelabuhan spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan penguasaan rumus Bab 4 sebelum berpindah ke rute lintas samudra.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 1,609 km untuk mengonversi mil laut ke kilometer.</p>
  </details>
  <details>
  <summary><h3>B. Latihan rute lintas Atlantik Utara</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak lintas samudra dengan beda lintang dan bujur besar pada lintang menengah-tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji konsistensi hukum kosinus terhadap haversine pada rute antarbenua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute utama: London (51,51° LU, 0,13° BB) ke New York (40,71° LU, 74,01° BB).</li>
    <li>Uji balik dari New York ke London untuk memverifikasi simetri.</li>
    <li>Bandingkan dengan jarak loxodrom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute Atlantik Utara merupakan contoh klasik efisiensi ortodrom karena berada di lintang 40°–54° LU dengan bentang bujur lebih dari 70°. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah koordinat menjadi bertanda. 2. Hitung Δλ = −73,88°. 3. Evaluasi jarak haversine dan hukum kosinus. 4. Catat selisihnya terhadap loxodrom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak ortodrom London–New York adalah 5.570,5 km (3.007,8 nm, σ = 50,10°), selisih kurang dari 0,01 km antara metode kosinus dan haversine. Latihan: Hitung estimasi penghematan jarak absolut jika dibandingkan loxodrom sepanjang 5.794,4 km (3.128,7 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan rute udara terjadwal harian (North Atlantic Tracks).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan numerik bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan bujur New York sebagai positif sehingga jarak melesat ke atas 11.000 km.</p>
  </details>
  <details>
  <summary><h3>C. Latihan rute lintas Pasifik dan antimeridian 180°</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak dua rute panjang yang memotong garis penanggalan internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menormalisasi Δλ lintas 180° tanpa galat tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute 1: Tokyo (35,68° LU, 139,77° BT) ke San Francisco (37,77° LU, 122,42° BB).</li>
    <li>Rute 2: Sydney (33,87° LS, 151,21° BT) ke Los Angeles (34,05° LU, 118,24° BB).</li>
    <li>Periksa apakah rute kedua melintasi khatulistiwa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyeberangan meridian 180° mengharuskan konversi Δλ ke busur minor ≤ 180° sebelum mencari haluan dan waypoint. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δλ mentah lalu sesuaikan ±360°. 2. Hitung jarak sudut σ dan s. 3. Bandingkan dengan separuh keliling bumi (20.015 km).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak Sydney–Los Angeles mencapai σ = 108,58°, s = 12.073,7 km (6.519,3 nm). Latihan: Verifikasi jarak Tokyo–San Francisco sebesar 8.265,8 km (4.463,2 nm) menggunakan kedua rumus Bab 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Model bola mengabaikan selisih elipsoid sekitar ±35–50 km pada rute di atas 10.000 km.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji ketangguhan konvensi tanda dari Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jarak lintas barat dan lintas timur saat menyusun estimasi bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Latihan rute belahan bumi selatan (Samudra Hindia)</h3></summary>
  <p><strong>Catatan:</strong> Menguji kelancaran komputasi ketika kedua lintang bernilai negatif (LS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak antarbenua di belahan selatan tanpa terganggu tanda negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute utama: Cape Town (33,92° LS, 18,42° BT) ke Perth (31,95° LS, 115,86° BT).</li>
    <li>Perhatikan bahwa kedua suku sin φ₁ dan sin φ₂ negatif sehingga hasil kalinya positif.</li>
    <li>Bandingkan efisiensi ortodrom terhadap loxodrom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute Cape Town–Perth pada lintang 32°–34° LS sangat menggambarkan manfaat ortodrom di Samudra Hindia Selatan yang sering dibatasi lintang es. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan φ₁ = −33,92° dan φ₂ = −31,95°. 2. Hitung jarak haversine. 3. Hitung penghematan jarak terhadap loxodrom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak ortodrom Cape Town–Perth adalah 8.697,9 km (4.696,5 nm), sedangkan loxodromnya 9.095,4 km (4.911,1 nm), memberi penghematan 397,5 km (214,6 nm). Latihan: Hitung persentase penghematan jarak pada rute tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Jalur pelayaran selatan nyata perlu menghindari zona es musim dingin di bawah 45° LS.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis rute gabungan (composite sailing) pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda negatif pada kedua lintang lalu mengira jaraknya berbeda (sebenarnya sama, namun arah haluan terbalik!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan deteksi jarak ekstrem dan uji antipodal</h3></summary>
  <p><strong>Catatan:</strong> Menguji rumus pada pasangan titik sangat dekat maupun hampir berseberangan bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian haversine/atan2 yang tepat untuk ekstrem jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus dekat: dua pelampung berjarak kurang dari 2 km.</li>
    <li>Kasus hampir antipodal: selisih lintang dan bujur hampir (0°, 180°).</li>
    <li>Verifikasi kestabilan angka pada keduanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian di kedua titik ekstrem memastikan metode komputasi tidak mengalami division by zero maupun domain error arccos. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan rumus pada pasangan titik selisih 0,01°. 2. Jalankan pada pasangan berjarak hampir 180°. 3. Bandingkan keluaran haversine vs Vincenty sferis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Antara (0,00°, 100,00°) dan (0,01°, 100,01°), haversine memberi σ = 0,01414° atau jarak 1,57 km tanpa kehilangan presisi. Latihan: Tentukan jarak antara (6,20° LS, 106,80° BT) dan antipoda dekatnya (6,15° LU, 73,25° BB).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus galat floating-point tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup paket latihan jarak sebelum beralih ke paket latihan arah di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hukum kosinus sederhana pada dua titik yang berjarak hanya beberapa ratus meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur: Haluan Awal, Haluan Akhir, dan Vertex</h2></summary>
<p><strong>Catatan:</strong> Bab latihan ini memfokuskan keterampilan menghitung azimut keberangkatan, kedatangan, perubahan total arah, serta koordinat titik puncak.</p>
  <details>
  <summary><h3>A. Latihan haluan awal lintas kuadran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arah berangkat menggunakan atan2 pada keempat kuadran geografis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan haluan awal tiga angka dengan akurasi ±0,1°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadran I: Singapura ke Hong Kong.</li>
    <li>Kuadran II: Cape Town ke Perth.</li>
    <li>Kuadran IV: London ke New York dan Jakarta ke Singapura.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan atan2(y, x) dengan normalisasi modulo 360° memastikan seluruh kuadran ditangani tanpa aturan percabangan manual. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δλ terpendek bertanda. 2. Evaluasi y dan x dalam radian. 3. Hitung deg(atan2(y, x)) dan normalisasi ke [0°, 360°).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari Singapura (1,35°, 103,82°) ke Hong Kong (22,32°, 114,17°), diperoleh haluan awal 24,9° (kuadran I). Latihan: Verifikasi haluan awal London–New York (288,3°) dan Cape Town–Perth (120,7°).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan haluan sejati; belum dikoreksi variasi magnetik kompas lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan jarak Bab 12 untuk merencanakan arah keberangkatan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembalikan hasil −71,7° alih-alih 288,3°.</p>
  </details>
  <details>
  <summary><h3>B. Latihan haluan akhir dan total perputaran</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan metode balik (resiprokal θ_BA) dan menghitung total perubahan haluan ΔB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kedatangan dan seberapa besar kapal harus membelok sepanjang rute.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan rute Amsterdam–Tokyo, Tokyo–San Francisco, dan Cape Town–Perth.</li>
    <li>Tentukan tanda belok (kanan + atau kiri −).</li>
    <li>Bandingkan |ΔB| terhadap panjang rute.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Haluan akhir θ_akhir = (θ_BA + 180°) mod 360° memberi sudut tepat saat tiba di tujuan. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung θ_awal dari A ke B. 2. Hitung θ_BA dari B ke A. 3. Putar 180° menjadi θ_akhir. 4. Hitung selisih ΔB dalam [−180°, +180°].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Amsterdam–Tokyo memiliki θ_awal = 35,4° dan θ_akhir = 154,2° sehingga total belokan ke kanan mencapai +118,8°! Latihan: Hitung θ_akhir dan ΔB untuk rute Cape Town–Perth.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan koreksi angin samping (drift angle) bagi pesawat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama penentuan jumlah waypoint pada Bab 10.C dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap belokan sebesar 118,8° pada rute Amsterdam–Tokyo sebagai kesalahan hitung karena terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Latihan verifikasi dengan invariansi Clairaut</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan relasi cos φ₁ sin θ_awal = cos φ₂ sin θ_akhir untuk mengaudit jawaban sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keabsahan pasangan haluan awal dan akhir dalam hitungan detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung K₁ = cos φ₁ sin θ_awal.</li>
    <li>Hitung K₂ = cos φ₂ sin θ_akhir.</li>
    <li>Pastikan |K₁ − K₂| kurang dari 0,002.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap lingkaran besar memiliki nilai Clairaut konstan sepanjang lintasan, setiap kesalahan hitung sudut dapat segera terungkap. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil θ_awal dan θ_akhir hasil Bab 13.A–B. 2. Hitung K₁ dan K₂. 3. Jika berbeda, telusuri kembali Δλ atau tanda lintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Amsterdam–Tokyo, cos(52,37°) sin(35,4°) = 0,3536 dan cos(35,68°) sin(154,2°) = 0,3536 (cocok penuh!). Latihan: Audit kebenaran haluan rute Sydney–Los Angeles (θ_awal = 60,9°, θ_akhir = 61,2°) menggunakan invariansi Clairaut.</p>
  <h4>Batas Cakupan</h4>
  <p>Invariansi ini hanya menguji besaran sinus, bukan membedakan arah utara-selatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi cepat dalam ujian maupun pemeriksaan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan cosinus haluan alih-alih sinus haluan dalam rumus Clairaut.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menentukan koordinat vertex</h3></summary>
  <p><strong>Catatan:</strong> Menghitung (φ_v, λ_v) dari beberapa rute lintang menengah dan memastikan apakah vertex internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan lintang paling ekstrem sebuah rute antarbenua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung cos φ_v = |cos φ₁ sin θ_awal|.</li>
    <li>Hitung Δλ_v = arccos(tan φ₁ / tan φ_v).</li>
    <li>Tentukan posisi vertex terhadap rentang bujur asal dan tujuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik puncak (vertex) merupakan batas tertinggi lengkungan ortodrom yang wajib diperiksa terhadap jalur es atau larangan terbang kutub. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan apakah vertex internal (tanda cos θ_awal berlawanan dengan cos θ_akhir). 2. Evaluasi φ_v dan λ_v. 3. Verifikasi bujur berada di antara λ₁ dan λ₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rute Amsterdam–Tokyo (φ₁ = 52,37°, θ_awal = 35,4°), cos φ_v = 0,3536 sehingga φ_v = 69,3° LU (di atas Lingkaran Arktik!). Latihan: Tentukan apakah vertex rute Jakarta–Singapura terletak di dalam atau di luar segmen perjalanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada rute di dekat khatulistiwa, vertex berada di luar segmen dengan inklinasi kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menentukan apakah pelayaran gabungan diperlukan pada soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa arah timur/barat ketika menjumlahkan Δλ_v ke λ₁.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menaksir arah dari konvergensi meridian</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan memperkirakan perubahan haluan cepat tanpa kalkulator penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menebak besar ΔB secara kasar untuk menguji hasil presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan rumus pendekatan ΔB ≈ Δλ·sin(φ_m).</li>
    <li>Bandingkan estimasi terhadap nilai eksak Bab 13.B.</li>
    <li>Identifikasi kasus di mana aproksimasi kurang akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi konvergensi meridian memberi pengecekan intuitif terhadap efek lengkungan bumi pada setiap rute timur-barat. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung lintang tengah φ_m = (φ₁ + φ₂)/2. 2. Kalikan |Δλ| dengan |sin φ_m|. 3. Bandingkan dengan |ΔB| eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Tokyo–San Francisco (φ_m ≈ 36,7°, Δλ = 97,8°), taksiran ΔB ≈ 97,8° × 0,598 ≈ 58,5° (hasil eksak 68,9°, cukup dekat untuk uji kewajaran!). Latihan: Taksir konvergensi rute Surabaya–Makassar (Δλ = 6,68°, φ_m ≈ −6,2°).</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi menjadi makin kasar untuk Δλ sangat besar (di atas 90°).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi intuisi navigasi praktis sebelum masuk ke soal cerita utuh Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa di belahan selatan arah belokan berlawanan dengan belahan utara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal Cerita Rencana Pelayaran Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima skenario pelayaran samudra yang menggabungkan jarak, haluan, titik puncak, pelayaran gabungan, dan efisiensi terhadap loxodrom.</p>
  <details>
  <summary><h3>A. Skenario kapal kargo lintas Atlantik Utara</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan rute dari pelabuhan Eropa Barat ke Amerika Utara dengan pertimbangan jarak vs cuaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penghematan jarak dan menentukan titik antara penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal London/Southampton sekitar (51,51°, −0,13°) ke New York (40,71°, −74,01°).</li>
    <li>Hitung jarak ortodrom vs loxodrom dan selisih jam pada laju 18 knot.</li>
    <li>Identifikasi perlunya pengawasan es di selatan Greenland.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pelayaran dagang, penghematan jarak 120 nm pada kecepatan 18 knot memangkas waktu layar hampir 7 jam beserta konsumsi bahan bakar harian yang signifikan. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s_ort dan s_lox. 2. Hitung penghematan waktu Δt = Δs / V. 3. Periksa lintang tertinggi (vertex).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute London–New York menghemat 3.128,7 − 3.007,8 = 120,9 nm; pada kecepatan 18 knot menghemat 6,7 jam pelayaran. Latihan: Jika konsumsi bahan bakar kapal 40 ton/hari, taksir berapa ton bahan bakar yang dihemat per pelayaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kecepatan konstan tanpa pengaruh angin dan arus Gulf Stream.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 8, Bab 10, dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek arus laut berlawanan yang terkadang membuat jalur sedikit lebih panjang lebih cepat ditempuh.</p>
  </details>
  <details>
  <summary><h3>B. Skenario kapal laut dibatasi batas es lintang selatan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pelayaran gabungan (composite sailing) pada rute Cape Town ke Perth.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan jarak ortodrom murni, gabungan, dan loxodrom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute Cape Town (−33,92°, 18,42°) ke Perth (−31,95°, 115,86°).</li>
    <li>Batas lintang es aman misalnya φ_max = −40° LS.</li>
    <li>Hitung perbandingan ketiga opsi lintasan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelayaran gabungan di Samudra Hindia Selatan adalah contoh klasik buku ajar Bowditch untuk menghindari badai Roaring Forties dan gunung es. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa vertex ortodrom murni (apakah melebihi −40° LS). 2. Hitung dua kaki ortodrom menuju/dari paralel −40° LS. 3. Hitung panjang segmen paralel di −40° LS dan jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vertex ortodrom murni Cape Town–Perth mencapai sekitar 44,5° LS; bila dibatasi pada 40° LS, kapal terhindar dari zona berisiko tinggi sembari tetap lebih singkat dibandingkan loxodrom penuh (4.911,1 nm). Latihan: Sebutkan dua alasan keselamatan mengapa nakhoda memilih pelayaran gabungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas es musiman berubah setiap bulan dan perlu peta cuaca terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus Bab 7.D secara langsung pada skenario dunia nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai ortodrom murni ketika lintang puncak berada jauh di dalam zona peringatan es.</p>
  </details>
  <details>
  <summary><h3>C. Skenario pelayaran antarpulau Nusantara</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan secara rasional kapan memakai loxodrom saja pada rute jarak pendek-menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara numerik bahwa haluan tetap sudah optimal di dekat khatulistiwa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute Surabaya–Makassar (418,3 nm) dan Jakarta–Singapura (487,2 nm).</li>
    <li>Bandingkan selisih jarak terhadap kesalahan kemudi dan arus lokal.</li>
    <li>Buat rekomendasi rute praktis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di kepulauan khatulistiwa seperti Indonesia, selisih ortodrom terhadap loxodrom lebih kecil daripada lebar koridor alur laut kepulauan (ALKI). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak ortodrom dan loxodrom. 2. Bandingkan Δs terhadap toleransi navigasi harian (±1–2 nm). 3. Rekomendasikan haluan tetap sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Jakarta–Singapura, jarak ortodrom dan loxodrom sama-sama 487,2 nm (selisih kurang dari 0,05 nm), sehingga pelayaran memakai segmen loxodrom pendek menghindari pulau-pulau Selat Bangka dan Karimata. Latihan: Jelaskan mengapa penentuan jarak di Selat Malaka lebih didominasi peta batimetri daripada rumus ortodrom.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan metode matematis, bukan aturan lalu lintas laut (TSS).</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas kriteria praktis Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan perhitungan vertex untuk pelayaran antarpulau jarak 400 nm di lintang rendah.</p>
  </details>
  <details>
  <summary><h3>D. Skenario rute penyeberangan Samudra Pasifik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pelintasan antimeridian 180°, pergantian tanggal, dan rencana waypoint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan bujur yang kontinu saat melewati 180° BT/BB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute Tokyo (139,77° BT) menuju San Francisco (122,42° BB).</li>
    <li>Catat urutan bujur: 140° BT → 160° BT → 180° → 160° BB → 140° BB → 122,4° BB.</li>
    <li>Pastikan tidak ada loncatan indeks waktu atau tanggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat melintasi meridian 180° dari barat ke timur, tanggal kalender lokal umumnya mundur satu hari menurut batas Garis Tanggal Internasional. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δλ = +97,81°. 2. Tentukan jarak total dan waktu tempuh. 3. Susun daftar bujur waypoint terurut melintasi 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapal kontainer 20 knot menempuh rute Tokyo–San Francisco (4.463,2 nm) dalam 223,2 jam (9 hari 7 jam) dengan melintasi bujur 180° sekitar pertengahan pelayaran. Latihan: Hitung estimasi waktu tempuh dalam hari dan jam jika kapal berlayar dengan kecepatan rata-rata 15 knot.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan zona waktu pelabuhan tujuan secara spesifik (dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan konsep Bab 2.C, Bab 10, dan Bab 15 dalam satu studi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat dari 170° BT ke 170° BB dengan menganggap selisih bujurnya 340° alih-alih 20°.</p>
  </details>
  <details>
  <summary><h3>E. Skenario audit bahan bakar rute alternatif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua rencana pelayaran dari sisi jarak, waktu, dan estimasi konsumsi bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen kuantitatif pemilihan rute terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi A: ortodrom murni.</li>
    <li>Opsi B: loxodrom garis lurus Mercator.</li>
    <li>Opsi C: pelayaran gabungan dengan pembatasan lintang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis biaya-jarak menggunakan konsumsi spesifik bahan bakar (ton/nm atau kg/km) untuk menilai nilai ekonomi dari setiap penghematan sudut ortodrom. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak ketiga opsi dalam nm. 2. Kalikan jarak dengan konsumsi bahan bakar per nm. 3. Bandingkan penghematan biaya terhadap faktor keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute Amsterdam–Tokyo, ortodrom (5.017,4 nm) menghemat 831,9 nm dibandingkan loxodrom (5.849,4 nm); jika konsumsi bahan bakar 50 kg/nm, penghematannya mencapai 41,6 ton! Latihan: Hitung penghematan bahan bakar dalam ton untuk rute London–New York (selisih 120,9 nm) dengan konsumsi 0,12 ton/nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya tarif izin terbang (overflight fees) atau asuransi perang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi persiapan akhir sebelum kalkulasi waktu tempuh dan ETA pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi dua rute dengan satuan berbeda (satu dalam km, satu lagi dalam mil laut).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir Waktu Tempuh, Kecepatan, dan Zona Waktu (ETA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan jarak lingkaran besar menjadi jadwal perjalanan nyata, termasuk perhitungan knot, Mach, dan perbedaan zona waktu UTC.</p>
  <details>
  <summary><h3>A. Hubungan jarak mil laut, knot, dan waktu tempuh</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keselarasan satuan dasar navigasi laut dan udara: 1 knot = 1 mil laut/jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tempuh (t = s/V) dan kecepatan rata-rata tanpa konversi rumit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1 knot (kn) = 1 nm/jam = 1,852 km/jam.</li>
    <li>Waktu tempuh dalam jam: t = s_nm / V_kn.</li>
    <li>Konversi desimal jam ke jam-menit: menit = (t − floor(t)) × 60.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi knot dirancang selaras dengan mil laut sehingga pembagian jarak (nm) oleh kecepatan (knot) langsung menghasilkan waktu tempuh dalam jam. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan jarak dalam satuan mil laut (nm). 2. Bagi dengan kecepatan rata-rata dalam knot. 3. Ubah sisa desimal jam menjadi menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapal berkecepatan 16 knot menempuh jarak Surabaya–Makassar (418,3 nm) dalam t = 26,15 jam = 26 jam 9 menit. Latihan: Hitung waktu tempuh sebuah kapal 22 knot untuk rute Jakarta–Singapura (487,2 nm).</p>
  <h4>Batas Cakupan</h4>
  <p>Menganggap kecepatan terhadap dasar bumi (SOG) konstan tanpa arus/angin.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel rencana pelayaran Bab 10.D dengan kolom durasi tiap kaki.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi jarak dalam kilometer langsung dengan kecepatan dalam satuan knot.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung ETA dan konversi zona waktu UTC</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan waktu universal terkoordinasi (UTC) sebagai acuan bebas bingung lintas benua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jam tiba lokal (LT) dari waktu berangkat lokal dan durasi terbang/layar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah jam berangkat lokal ke UTC: UTC = LT − offset zona waktu asal.</li>
    <li>Tambahkan durasi perjalanan t dalam UTC.</li>
    <li>Ubah kembali ke waktu lokal tujuan: LT_tiba = UTC_tiba + offset zona waktu tujuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem UTC meniadakan ambiguitas perbedaan zona waktu serta pergeseran tanggal ketika melintasi batas belahan timur-barat. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi ETD lokal ke UTC. 2. Jumlahkan dengan ETE (durasi). 3. Konversi hasil ke zona waktu tujuan (contoh WIB = UTC+7, JST = UTC+9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pesawat berangkat dari Singapura (UTC+8) pukul 10:00 waktu lokal menuju Hong Kong (UTC+8) dengan durasi 3 jam 20 menit. Maka ETA adalah 13:20 waktu lokal. Bila berangkat dari London (UTC+0) pukul 09:00 menuju New York (UTC−5) selama 7 jam 15 menit, maka UTC tiba = 16:15, dan LT New York = 11:15. Latihan: Hitung ETA lokal di Tokyo (UTC+9) jika penerbangan dari Amsterdam (UTC+1) berangkat 14:00 LT dengan durasi 11 jam 30 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mempertimbangkan perubahan Daylight Saving Time (DST) musiman.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian wajib kajian kasus penerbangan antarbenua pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan durasi langsung pada jam lokal tanpa mengonversi selisih zona waktu asal dan tujuan.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kecepatan terhadap dasar (SOG) dan angin/arus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kecepatan terhadap air/udara (STW/TAS) dari kecepatan nyata terhadap permukaan bumi (SOG/GS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan durasi perjalanan akibat angin depan atau angin belakang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Headwind/arus lawan mengurangi kecepatan nyata (GS = TAS − komponen lawan).</li>
    <li>Tailwind/arus dukung menambah kecepatan nyata (GS = TAS + komponen dukung).</li>
    <li>Durasi tidak berubah linear melainkan berbanding terbalik dengan GS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lintasan sepanjang s tanpa komponen angin silang, waktu tempuh terkoreksi adalah t = s / (TAS ± v_angin). Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kecepatan udara sejati (TAS) dan komponen angin sejajar jalur. 2. Hitung GS = TAS + komponen ekor (atau − komponen lawan). 3. Evaluasi t = s / GS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York (3.007,8 nm) dengan TAS 480 knot, angin lawan (headwind) 60 knot menurunkan GS menjadi 420 knot sehingga waktu tempuh naik dari 6,27 jam menjadi 7,16 jam (+54 menit!). Latihan: Hitung waktu tempuh pulang New York–London bila angin yang sama menjadi angin belakang (tailwind) 60 knot.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyederhanakan vektor segitiga angin penuh menjadi komponen satu dimensi sejajar jalur.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan selisih waktu terbang pergi vs pulang pada rute Atlantik dan Pasifik di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angin lawan 50 knot diikuti angin belakang 50 knot saling meniadakan pada rata-rata waktu pulang-pergi.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir titik kritis (ETP) dan jarak aman bahan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik di jalur ortodrom di mana waktu tempuh kembali ke asal sama dengan lanjut ke tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung posisi Equal Time Point (ETP) secara cepat untuk kondisi tanpa angin maupun berangin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa angin: ETP berada tepat di tengah jarak (s/2).</li>
    <li>Dengan angin: d_ETP = s · GS_pulang / (GS_lanjut + GS_pulang).</li>
    <li>Sangat penting bagi keselamatan operasi lintas samudra (ETOPS).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Equal Time Point (ETP) adalah lokasi pada jalur lintasan di mana durasi penerbangan kembali ke bandara asal sama dengan durasi melanjutkan ke bandara tujuan. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jarak total s, kecepatan lanjut (GS_out), dan kecepatan kembali (GS_home). 2. Evaluasi d_ETP = s × GS_home / (GS_out + GS_home). 3. Cari koordinat titik tersebut dengan interpolasi slerp (Bab 10.A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York (3.007,8 nm) dengan GS_out = 420 knot dan GS_home = 540 knot, d_ETP = 3.007,8 × 540 / (420 + 540) = 1.691,9 nm dari London (lebih dekat ke New York karena kembali melawan angin lebih lambat? Tidak: kembali mendapat angin belakang lebih cepat sehingga titik setimbang bergeser maju!). Latihan: Hitung d_ETP apabila GS_out = 500 knot dan GS_home = 400 knot pada rute 4.500 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Model dua kecepatan tetap; operasi nyata memakai profil angin per segmen ketinggian.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan interpolasi titik antara Bab 10.A dengan manajemen risiko penerbangan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ETP selalu berada tepat di setengah jarak (s/2) meskipun angin bertiup kencang searah jalur.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan jadwal kumulatif dan waktu jaga</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh estimasi durasi tiap segmen waypoint menjadi tabel jadwal kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan kolom ETE dan ETA per waypoint pada tabel rencana pelayaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kaki memiliki jarak s_i dan kecepatan rencana V_i.</li>
    <li>Waktu segmen t_i = s_i / V_i.</li>
    <li>Jumlah seluruh t_i harus sama dengan total durasi rute.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjadwalan berbasis waypoint memudahkan kru memantau ketepatan waktu (on-schedule check) pada setiap titik laporan perjalanan. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari waktu berangkat t₀ = 0. 2. Tambahkan t_i secara kumulatif untuk setiap baris tabel. 3. Cocokkan total akhir terhadap total waktu langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute 3.008 nm yang dibagi 6 kaki masing-masing ~501 nm dengan laju 20 knot, setiap titik laporan tercapai tiap ±25 jam 3 menit dengan total 150 jam 23 menit. Latihan: Susun estimasi waktu tiba kumulatif untuk 3 kaki berjarak 400 nm, 500 nm, dan 600 nm pada kecepatan kapal 15 knot.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup waktu perlambatan masuk alur pelabuhan atau penundaan cuaca.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel rencana rute dari Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan estimasi waktu tiap segmen dengan mengabaikan perubahan kecepatan rencana di tiap zona perairan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Navigasi dan Geometri Sferis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan masalah navigasi praktis dengan konsep lanjutan geometri bola seperti jarak titik ke lintasan dan perpotongan dua lingkaran besar.</p>
  <details>
  <summary><h3>A. Jarak menyamping dari jalur (cross-track distance)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa jauh posisi kapal aktual C menyimpang tegak lurus dari rencana ortodrom AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur deviasi jalur ke kiri atau kanan rencana ortodrom dalam mil laut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung jarak sudut δ_AC dan selisih haluan (θ_AC − θ_AB).</li>
    <li>Rumus: δ_xt = arcsin(sin δ_AC · sin(θ_AC − θ_AB)).</li>
    <li>Tanda positif berarti di kanan jalur, negatif di kiri jalur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cross-track distance (XTD) adalah jarak busur terpendek (tegak lurus) dari suatu posisi aktual C menuju lingkaran besar AB. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak sudut δ_AC dan haluan awal θ_AC. 2. Hitung θ_AB. 3. Evaluasi δ_xt = arcsin(sin δ_AC · sin(θ_AC − θ_AB)). 4. Kalikan dengan R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kapal berada δ_AC = 1,0° (60 nm) dari titik awal A dan melenceng 10° ke kanan dari rencana jalur AB, maka simpangan tegak lurusnya adalah R·arcsin(sin 1° · sin 10°) ≈ 10,4 nm di sebelah kanan jalur. Latihan: Jelaskan arti tanda negatif pada hasil cross-track distance.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus mengasumsikan bola sempurna; akurat untuk deviasi kecil hingga sedang.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan jembatan langsung antara aturan sinus sferis Buku 20 dan koreksi haluan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur deviasi jalur dengan mengurangi jarak AC dan AB alih-alih menggunakan sinus sudut simpangan.</p>
  </details>
  <details>
  <summary><h3>B. Jarak sepanjang jalur (along-track distance)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan proyeksi posisi kapal saat ini pada rencana ortodrom untuk menghitung kemajuan rute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sudah berapa mil laut kapal melaju di sepanjang koridor AB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: δ_at = arccos(cos δ_AC / cos δ_xt).</li>
    <li>Proyeksi titik jatuh tepat pada sudut siku-siku terhadap ortodrom.</li>
    <li>Dapat dipakai memantau sisa jarak (DTG) secara akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Along-track distance (ATD) adalah jarak sepanjang busur ortodrom dari titik awal A ke proyeksi tegak lurus titik aktual C pada jalur AB. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung δ_AC dan δ_xt terlebih dahulu. 2. Evaluasi δ_at = arccos(cos δ_AC / cos δ_xt). 3. Kalikan dengan R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus δ_AC = 1,0° dan δ_xt ≈ 0,174° (10,4 nm), diperoleh cos δ_at = cos(1°)/cos(0,174°) = 0,999852, memberi δ_at ≈ 0,985° (59,1 nm di sepanjang jalur!). Latihan: Jelaskan mengapa dalam segitiga siku-siku kecil ini δ_at sedikit lebih pendek daripada δ_AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila sudut simpangan melebihi 90°, posisi kapal berada di belakang titik keberangkatan A.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan cross-track distance (Bab 16.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pembagian cos δ_AC / cos δ_xt dapat melewati 1 bila pembulatan terlalu dini.</p>
  </details>
  <details>
  <summary><h3>C. Titik tengah akurat pada lingkaran besar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik tepat setengah perjalanan tanpa bias lintang peta datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat titik tengah dua kota menggunakan vektor satuan 3D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah A dan B ke vektor kartesian satuan di bola.</li>
    <li>Jumlahkan kedua vektor dan normalisasi ulang.</li>
    <li>Ubah kembali menjadi (φ_mid, λ_mid).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tengah geometris dua titik tidak antipodal di permukaan bola diperoleh dari rata-rata arah vektor posisi 3D yang dinormalisasi ulang ke jari-jari R = 1. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung v₁ dan v₂ dalam (x, y, z). 2. Jumlahkan v_m = v₁ + v₂. 3. Kembalikan φ_m = atan2(z_m, √(x_m²+y_m²)) dan λ_m = atan2(y_m, x_m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik tengah rute London–New York berada di sekitar 51,7° LU, 39,9° BB (lebih utara daripada lintang London sendiri!), jauh berbeda dari rata-rata aritmetika lintang (46,1° LU). Latihan: Sebutkan kondisi khusus ketika metode vektor v₁ + v₂ gagal (menghasilkan vektor nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi sepasang titik antipodal tepat karena v₁ + v₂ = (0, 0, 0).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kasus khusus f = 0,5 dari interpolasi slerp Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata aritmetika lintang dan bujur sebagai titik tengah rute lintas samudra.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung titik tujuan dari titik awal, haluan, dan jarak</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah navigasi maju (direct geodesic problem) untuk menghitung koordinat posisi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari posisi kapal setelah berlayar sejauh s pada haluan awal θ₁.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>φ₂ = arcsin(sin φ₁ cos σ + cos φ₁ sin σ cos θ₁).</li>
    <li>λ₂ = λ₁ + atan2(sin θ₁ sin σ cos φ₁, cos σ − sin φ₁ sin φ₂).</li>
    <li>Normalisasi λ₂ ke [−180°, +180°].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah navigasi maju (direct problem) mencari titik ujung B jika posisi awal A, sudut pusat σ = s/R, dan haluan awal θ₁ diketahui. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung σ = s / R (radian). 2. Evaluasi φ₂. 3. Evaluasi Δλ dengan atan2. 4. Hitung λ₂ = λ₁ + Δλ lalu normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berangkat dari titik (0°, 0°) tepat ke utara (θ₁ = 0°) sejauh 600 nm (σ = 10°), diperoleh φ₂ = 10° LU dan λ₂ = 0°. Latihan: Jelaskan kegunaan masalah maju ini untuk memprediksi posisi kapal 6 jam mendatang (dead reckoning).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan arus dan angin (hanya jalur geometris bola).</p>
  <h4>Keterkaitan</h4>
  <p>Kebalikan langsung dari masalah jarak dan haluan (inverse problem) di Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi λ₂ ketika perjalanan melewati meridian 180°.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan alat bantu geometri sferis lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menutup integrasi teori-praktik dengan memetakan batas materi menuju astronomi sferis (Buku 24).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan segitiga navigasi kutub P-A-B dengan segitiga paralaktik astronomi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kutub bumi ↔ Kutub langit.</li>
    <li>Posisi tujuan ↔ Posisi benda langit (deklinasi & sudut waktu).</li>
    <li>Haluan awal ↔ Azimut benda langit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga navigasi P-A-B secara matematis identik strukturnya dengan segitiga paralaktik Z-P-X pada bola langit di astronomi sferis. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan lintang geografis φ ke lintang pengamat. 2. Petakan lintang tujuan φ₂ ke deklinasi δ. 3. Petakan selisih bujur Δλ ke sudut waktu lokal H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus jarak sudut cos σ = sin φ₁ sin φ₂ + cos φ₁ cos φ₂ cos Δλ berubah bentuk persis menjadi rumus ketinggian bintang sin h = sin φ sin δ + cos φ cos δ cos H di Buku 24. Latihan: Sebutkan dua perbedaan tujuan pemakaian segitiga sferis di Buku 23 dan Buku 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan lengkap koordinat langit dan segitiga paralaktik menjadi milik penuh Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan kurikuler resmi menuju buku penutup rumpun Trigonometri Sferis (Buku 24).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap navigasi laut dan astronomi sferis menggunakan hukum trigonometri bola yang berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemeriksaan dan Audit Rencana Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun daftar periksa verifikasi independen untuk mengaudit setiap rencana rute sebelum dieksekusi atau diserahkan sebagai laporan.</p>
  <details>
  <summary><h3>A. Daftar periksa validasi koordinat dan satuan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan input sebelum mengevaluasi satu pun rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi seluruh koordinat masukan tanpa meninggalkan celah galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan −90° ≤ φ ≤ +90° dan −180° ≤ λ ≤ +180°.</li>
    <li>Verifikasi tanda belahan (+LU/−LS, +BT/−BB).</li>
    <li>Verifikasi konversi DMS/DM ke derajat desimal serta satuan jarak (nm atau km).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan input merupakan lini pertahanan pertama terhadap kesalahan klasik garbage-in, garbage-out pada perhitungan navigasi. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek rentang numerik tiap koordinat. 2. Pastikan konsistensi tanda terhadap peta dunia. 3. Catat mode sudut kalkulator (DEG/RAD).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menghitung rute Australia–AS, pastikan lintang Sydney negatif (−33,87°) dan bujur Los Angeles negatif (−118,24°). Latihan: Identifikasi tiga potensi galat pada masukan posisi "35,68° LU, 192,4° BT".</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memvalidasi konsistensi matematis koordinat, bukan kebenaran lokasi dermaga fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan aturan Bab 2 dan Bab 11.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan rumus haversine dari koordinat hasil salin-tempel tanpa mengecek belahan bumi.</p>
  </details>
  <details>
  <summary><h3>B. Uji silang jarak dua metode independen</h3></summary>
  <p><strong>Catatan:</strong> Mewajibkan perhitungan ulang jarak memakai rumus kedua (kosinus atau Vincenty sferis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bebas dari salah ketik rumus melalui perbandingan dua metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan hasil haversine dengan hukum kosinus sferis.</li>
    <li>Pada jarak pendek-jauh normal, selisihnya wajib di bawah 0,05 km.</li>
    <li>Lakukan uji balik d(A, B) = d(B, A).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan dua algoritma independen secara tajam menurunkan peluang lolosnya galat aljabar maupun salah tanda. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s₁ via haversine. 2. Hitung s₂ via hukum kosinus (atau atan2 Vincenty sferis). 3. Verifikasi |s₁ − s₂| ≈ 0 dan d(A, B) = d(B, A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute Tokyo–San Francisco menghasilkan 8.265,8 km pada haversine dan 8.265,8 km pada hukum kosinus (selisih 0,00 km). Latihan: Sebutkan mengapa uji d(A, B) = d(B, A) belum cukup untuk menangkap salah tanda lintang pada kedua kota sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendeteksi kesalahan input apabila kedua rumus memakai input koordinat yang sama-sama salah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar audit numerik yang wajib diterapkan di kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil benar hanya karena angka keluar tanpa pembanding independen.</p>
  </details>
  <details>
  <summary><h3>C. Uji silang arah menggunakan Clairaut dan loxodrom</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan haluan awal dan akhir menggunakan invariansi Clairaut serta perbandingan terhadap arah loxodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi lonjakan arah aneh pada hasil haluan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa |cos φ₁ sin θ_awal − cos φ₂ sin θ_akhir| ≈ 0.</li>
    <li>Pastikan haluan awal ortodrom melengkung ke arah kutub dibanding haluan tetap loxodrom.</li>
    <li>Uji haluan balik θ_BA terhadap resiprokal θ_akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi Clairaut bersama prediksi kualitatif arah kutub memastikan kebenaran sudut maupun kuadran haluan. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung loxodrom C sebagai patokan kasar. 2. Uji apakah θ_awal lebih dekat ke arah kutub daripada C. 3. Hitung nilai Clairaut K₁ dan K₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute London–New York, C = 258,0°, sedangkan θ_awal = 288,3° (lebih condong ke utara/kutub), dan K₁ = K₂ = −0,591. Latihan: Jika untuk rute di belahan utara Anda memperoleh θ_awal lebih selatan dari haluan loxodrom C, apa yang harus diperiksa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tetap memerlukan konversi ke haluan magnetik/pedoman bila dipakai langsung di atas kompas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian verifikasi Bab 5, Bab 6, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji kuadran dan hanya memeriksa kesamaan besar nilai mutlak sudut.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi tabel waypoint dan ketidaksamaan jarak</h3></summary>
  <p><strong>Catatan:</strong> Memastikan urutan waypoint bebas loncatan, haluan kaki berubah halus, dan Σ s_kaki ≈ s_ort.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meloloskan atau menolak satu lembar tabel rute hanya dalam satu menit audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah jarak kaki loxodrom harus sedikit lebih besar daripada s_ort.</li>
    <li>Bujur waypoint harus bergerak monoton (kecuali melewati meridian 180° dengan mulus).</li>
    <li>Lintang tertinggi pada tabel tidak boleh melebihi |φ_v|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip ketidaksamaan segitiga bola membatasi penyimpangan jarak dan mendeteksi secara instan adanya salah ketik satu titik antara. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan kolom jarak segmen. 2. Bandingkan dengan s_ort. 3. Periksa tren perubahan lintang dan bujur serta perubahan haluan tiap kaki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel London–New York 6 kaki, selisih Σ s_kaki − s_ort hanya sekitar +0,04% hingga +0,1%, menandakan tidak ada titik yang keluar jalur. Latihan: Diagnosa kesalahan bila pada salah satu baris bujur tiba-tiba melompat dari 45° BB ke 45° BT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pemeriksaan visual terhadap garis pantai, gosong karang, atau ruang udara terlarang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas tabel hasil Bab 10 sebelum digunakan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan jarak kumulatif tanpa memeriksa selisih tiap segmen terhadap jarak langsung.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas asumsi model dan laporan audit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh catatan asumsi (bola rata-rata, tanpa arus/angin, tanpa larangan wilayah) dalam satu blok dokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan rencana rute lengkap beserta batas berlakunya secara transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan jari-jari bola yang dipakai (R = 6.371,01 km / 3.440,07 nm).</li>
    <li>Catat estimasi galat pendekatan bola ±0,3%–0,5% terhadap elipsoid WGS 84.</li>
    <li>Tegaskan kebutuhan pengecekan cuaca dan peta terbaru sebelum berangkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi asumsi yang jujur merupakan bagian tak terpisahkan dari keselamatan pelayaran dan profesionalisme teknis. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis spesifikasi model. 2. Cantumkan batas galat elipsoid. 3. Tambahkan catatan koreksi operasional yang belum dimodelkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rute 5.017 nm (Amsterdam–Tokyo), catat ketidakpastian bola ±25 nm serta perlunya koordinasi jalur kutub dan cuaca musiman. Latihan: Buatlah satu paragraf pendek berisi daftar asumsi wajib bagi sebuah laporan rute laut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan publikasi resmi Notice to Mariners atau aeronautical charts.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penulisan laporan kajian kasus terpadu di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil perhitungan bola seolah-olah bebas dari koreksi elipsoid dan kondisi operasional nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Penerbangan Antarbenua</h2></summary>
<p><strong>Catatan:</strong> Bab puncak ini mendemonstrasikan seluruh alur navigasi lingkaran besar pada dua rute ikonik antarbenua dari input koordinat hingga jadwal UTC dan audit akhir.</p>
  <details>
  <summary><h3>A. Profil kasus: Amsterdam ke Tokyo lintas Arktik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan data awal rute Eropa–Asia Timur yang melintasi lintang tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan seluruh parameter input bersih untuk rute lintas benua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberangkatan: Amsterdam (52,37° LU, 4,90° BT).</li>
    <li>Tujuan: Tokyo (35,68° LU, 139,77° BT).</li>
    <li>Asumsi kecepatan jelajah rata-rata 480 knot (889 km/jam).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute Eropa Utara ke Jepang menunjukkan penghematan ekstrem jalur ortodrom karena bentang bujur besar di lintang menengah-tinggi. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Validasi koordinat kedua bandara. 2. Hitung Δλ = +134,87°. 3. Cek bahwa rute tidak melintasi meridian 180°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selisih bujur Δλ = 139,77° − 4,90° = +134,87° (sudah dalam [−180°, +180°]). Latihan: Hitung estimasi waktu tempuh tanpa angin jika jaraknya sekitar 5.017 nm pada kecepatan 480 knot.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan penutupan wilayah udara geopolitik tertentu yang dapat memaksa pengalihan rute selatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin validasi Bab 2 dan Bab 17.A pada studi kasus utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka jalur Amsterdam–Tokyo terpendek melewati India dan Asia Tenggara seperti tampilan garis datar di peta dinding.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan jarak, efisiensi, dan perbandingan loxodrom</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak ortodrom, loxodrom, dan besar penghematan jarak serta waktu terbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi keunggulan ortodrom pada rute Amsterdam–Tokyo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi jarak haversine dan hukum kosinus.</li>
    <li>Evaluasi jarak loxodrom (Mercator sailing).</li>
    <li>Konversikan penghematan jarak ke jam terbang dan bahan bakar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan kuantitatif ortodrom terhadap loxodrom menegaskan alasan teknis penerbangan jarak jauh memilih rute lintang tinggi. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s_ort via haversine. 2. Hitung s_lox via Mercator sailing. 3. Hitung Δs = s_lox − s_ort dan persentase penghematannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ortodrom Amsterdam–Tokyo adalah 9.292,3 km (5.017,4 nm), sedangkan loxodromnya mencapai 10.833,1 km (5.849,4 nm). Penghematannya 1.540,8 km (831,9 nm, atau 14,2%), menghemat 1,73 jam terbang pada 480 knot! Latihan: Jika konsumsi bahan bakar pesawat 7 ton/jam, taksir berapa ton bahan bakar yang dihemat.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup penyesuaian jalur terhadap jet stream barat-ke-timur.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan metode Bab 4 dan Bab 8 dalam satu kasus utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai loxodrom sebagai referensi dasar waktu tempuh tanpa menjelaskan besarnya inefisiensi.</p>
  </details>
  <details>
  <summary><h3>C. Haluan awal, haluan akhir, dan koordinat vertex</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seluruh sudut arah dan menentukan lintang puncak lintasan Arktik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi mengapa pesawat berangkat hampir ke utara-timur laut dari Amsterdam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Haluan awal θ_awal dari Amsterdam.</li>
    <li>Haluan akhir θ_akhir saat tiba di Tokyo.</li>
    <li>Koordinat vertex (φ_v, λ_v) dan uji invariansi Clairaut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingginya lintang vertex membuktikan mengapa penerbangan ini secara geometris mendekati Lingkaran Arktik sebelum turun kembali menuju Jepang. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung θ_awal dan θ_akhir via atan2. 2. Periksa invariansi Clairaut. 3. Evaluasi φ_v dan λ_v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diperoleh θ_awal = 35,4° (timur laut utara), θ_akhir = 154,2° (tenggara selatan), dengan total perubahan haluan +118,8° dan vertex mencapai sekitar 69,3° LU! Latihan: Jelaskan mengapa cos θ_awal positif sementara cos θ_akhir negatif menunjukkan vertex berada di antara Amsterdam dan Tokyo.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan gangguan navigasi kompas magnetik di dekat kutub (perlu kompas giro/INS).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penuh materi Bab 5, Bab 6, dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan besarnya perubahan arah hampir 119° sepanjang satu penerbangan.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan tabel waypoint dan profil jalur</h3></summary>
  <p><strong>Catatan:</strong> Membagi rute sepanjang 5.017 nm menjadi segmen-segmen waypoint praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar titik antara yang dapat diikuti oleh sistem manajemen penerbangan (FMS).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan interpolasi bola (slerp) pada fraksi f = 0,2; 0,4; 0,6; 0,8.</li>
    <li>Catat koordinat, jarak kaki, jarak kumulatif, dan sisa jarak.</li>
    <li>Periksa kesesuaian jumlah kaki terhadap ortodrom eksak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian rute menjadi 5 segmen sekitar 1.000 nm (atau 10 segmen @500 nm untuk FMS nyata) menjaga jalannya pesawat selalu dekat dengan lingkaran besar. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi titik pada fraksi f = 0,2; 0,4; 0,6; 0,8. 2. Hitung jarak haversine tiap pasangan titik. 3. Pastikan total jarak = 5.017 nm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada laju jelajah 480 knot, tiap segmen 20% (1.003,5 nm) ditempuh dalam ~2,09 jam, dengan total durasi tanpa angin 10,45 jam (10 jam 27 menit). Latihan: Sebutkan berapa jumlah segmen yang disarankan jika batas perubahan haluan maksimum antar-waypoint adalah 10°.</p>
  <h4>Batas Cakupan</h4>
  <p>Titik laporan nyata mengikuti struktur jaringan rute ATS dan FIR.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh langkah Bab 10 ke dalam studi kasus akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih interval bujur terlalu lebar sehingga pesawat memotong jalur jauh di selatan lintang optimal.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal perjalanan UTC dan perbandingan pergi-pulang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ETA lokal serta membandingkan pengaruh angin barat-timur (jet stream).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal pergi-pulang antarbenua beserta koreksi zona waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amsterdam (UTC+1 saat musim dingin) dan Tokyo (UTC+9).</li>
    <li>Beda zona waktu 8 jam.</li>
    <li>Pengaruh angin belakang vs angin lawan 40 knot.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintang menengah belahan utara, angin jet stream umumnya bertiup dari barat ke timur sehingga mempercepat rute Amsterdam–Tokyo dan memperlambat rute sebaliknya. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung durasi pergi (GS = 520 kn) dan pulang (GS = 440 kn). 2. Konversi jam berangkat ke UTC. 3. Tambahkan durasi dan ubah ke zona waktu tujuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa angin, durasi 10,45 jam; dengan angin ekor +40 kn (GS = 520 kn), durasi turun ke 9 jam 39 menit. Sebaliknya saat pulang melawan 40 kn (GS = 440 kn), durasi naik menjadi 11 jam 24 menit (beda 1 jam 45 menit!). Latihan: Bila pesawat berangkat dari Amsterdam pukul 15:00 CET (UTC+1) dengan durasi 9 jam 39 menit, jam berapakah tiba di Tokyo (JST, UTC+9)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan Daylight Saving Time musim panas (CEST = UTC+2).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 15 dengan hasil perhitungan jarak Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan 8 jam perbedaan zona waktu sehingga jadwal kedatangan terlihat terlalu dini.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan audit akhir dan batas operasional</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus dengan laporan pemeriksaan silang menyeluruh sesuai Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memproduksi satu lembar verifikasi akhir yang kredibel dan transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfirmasi hasil haversine cocok dengan hukum kosinus.</li>
    <li>Konfirmasi invariansi Clairaut lulus pada haluan awal dan akhir.</li>
    <li>Catat batas galat bola (±25–45 km) dan faktor wilayah udara nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit penutup memastikan tidak ada galat satuan, tanda belahan, kuadran, maupun klaim akurasi berlebihan di atas kemampuan model bola. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji silang dua rumus jarak. 2. Lakukan uji Clairaut. 3. Cantumkan pernyataan batas model bola dan operasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak Amsterdam–Tokyo 9.292,3 km (±0,5% = ±46 km model bola vs elipsoid WGS 84); haluan awal 35,4° dan akhir 154,2° lolos uji Clairaut (K ≈ 0,354). Latihan: Sebutkan satu faktor dunia nyata yang dapat menambah jarak terbang aktual di atas angka 9.292,3 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi matematis model bola sebagai dasar perencanaan penerbangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup komprehensif kajian kasus sebelum sintesis akhir di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jarak dalam satuan meter presisi tunggal padahal model yang digunakan masih bola rata-rata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Ringkasan Terpadu dan Transisi ke Astronomi Sferis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta rumus navigasi lingkaran besar, membandingkan batas disiplin antar-buku, dan mengarahkan pembaca menuju Buku 24.</p>
  <details>
  <summary><h3>A. Peta rumus inti navigasi lingkaran besar</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun persamaan jarak, haluan, vertex, loxodrom, dan interpolasi dalam satu lembar acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus tepat seketika saat menghadapi soal navigasi baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak: haversine (utama) dan hukum kosinus (pembanding).</li>
    <li>Arah: atan2 untuk initial bearing dan metode resiprokal untuk final bearing.</li>
    <li>Vertex & gabungan: aturan Napier; perbandingan rute: Mercator sailing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan terpusat mencegah pembaca menghafal rumus terpisah-pisah tanpa memahami hubungan geometris satu segitiga navigasi P-A-B. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi masalah (jarak, arah, vertex, waypoint, atau waktu). 2. Pilih rumus dari kelompok yang tepat. 3. Pasangkan dengan uji verifikasi pasangannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Masalah jarak selalu memakai haversine lalu diverifikasi hukum kosinus; masalah arah memakai atan2 lalu diverifikasi invariansi Clairaut. Latihan: Kelompokkan lima rumus utama buku ini ke dalam dua kategori: 'menghitung jarak' dan 'menghitung arah'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat rumus pada model bola; rumus elipsoid berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi ringkas saat pembaca beralih ke proyek praktis atau ujian akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hukum kosinus sederhana untuk jarak beberapa kilometer tanpa menyiapkan haversine.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur standar pemecahan masalah navigasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja 6 langkah dari pembacaan soal cerita hingga pelaporan audit akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi setiap proyek pelayaran baru secara konsisten dan rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1–2: Validasi koordinat bertanda & Δλ terpendek.</li>
    <li>Langkah 3–4: Hitung jarak (haversine) dan haluan (atan2).</li>
    <li>Langkah 5–6: Susun waypoint/ETA dan lakukan uji silang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja terstandar secara drastis menurunkan risiko kesalahan ceroboh seperti tertukarnya tanda belahan atau mode derajat-radian. Sumber: (Sinnott, 1984), "Virtues of the Haversine" (Sky & Telescope, 68(2), hlm. 159).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis data input bertanda. 2. Hitung Δλ. 3. Hitung σ dan jarak. 4. Hitung haluan awal/akhir. 5. Susun tabel waypoint/waktu. 6. Audit silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menerapkan 6 langkah ini pada rute Surabaya–Makassar atau Tokyo–San Francisco menghasilkan laporan konsisten yang dapat diaudit ulang oleh pihak ketiga. Latihan: Sebutkan langkah mana yang paling sering dilupakan dalam perhitungan lintas Pasifik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada perencanaan jalur deterministik tanpa pengaruh dinamika badai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan belajar akhir bagi seluruh isi Buku 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke langkah kalkulasi tanpa memeriksa rentang Δλ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Batas cakupan menuju geodesi dan elipsoid modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan pembaca perlu naik tingkat dari model bola ke geodesi elipsoid (WGS 84).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah akurasi ±0,3%–0,5% bola sudah cukup bagi pekerjaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model bola memadai untuk edukasi, estimasi awal, dan perencanaan rute makro.</li>
    <li>Survei hidrografi, pemetaan batas laut, dan sistem GNSS memerlukan elipsoid WGS 84.</li>
    <li>Metode modern meliputi algoritma Vincenty elipsoid atau Karney.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengenalan batas model menjaga kejujuran ilmiah bahwa bumi sesungguhnya sedikit pipih di kutub dengan kegepengan f ≈ 1/298,257223563. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kebutuhan toleransi galat proyek. 2. Jika toleransi kurang dari 0,5% jarak, wajib beralih ke pustaka geodesik elipsoid. 3. Gunakan model bola sebagai uji kewajaran hasil elipsoid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rute jarak jauh 10.000 km, perbedaan bola terhadap elipsoid dapat mencapai 30–50 km sehingga sistem FMS pesawat dan ECDIS kapal selalu mengoreksinya ke datum WGS 84. Latihan: Berikan satu contoh aplikasi yang cukup memakai model bola dan satu contoh yang wajib memakai elipsoid.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus geodesik elipsoid secara aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antara Buku 23 (geometri bola terapan) dan buku geodesi lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan 0,3% tidak penting dalam penetapan batas zona ekonomi eksklusif (ZEE) negara.</p>
  </details>
  <details>
  <summary><h3>D. Batas cakupan dengan Buku 20–22 dan Buku 24</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi unik Buku 23 di dalam rumpun 05. Trigonometri Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami apa yang dipelajari pada buku tetangga tanpa tumpang tindih materi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 20–22 membahas teori dasar bola, hukum kosinus/sinus sferis, dan aturan Napier.</li>
    <li>Buku 23 fokus pada navigasi permukaan bumi (jarak, haluan, waypoint, loxodrom).</li>
    <li>Buku 24 memindahkan segitiga yang sama ke bola langit untuk astronomi sferis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur berjenjang dalam rumpun Trigonometri Sferis memungkinkan pembaca membangun pemahaman dari aksioma bola hingga navigasi bumi dan langit secara utuh. Sumber: (Todhunter, 1886), Spherical Trigonometry (Macmillan, Hukum Kosinus & Aturan Napier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Review rumus dasar dari Buku 20 bila lupa penurunan kosinus sferis. 2. Gunakan keterampilan numerik Buku 23. 3. Siapkan konversi lintang/bujur menuju koordinat langit di Buku 24.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah terampil menghitung jarak dan azimut antar-kota di Buku 23, pembaca hanya perlu mengganti tujuan B menjadi bintang X untuk menghitung ketinggian dan azimut benda langit di Buku 24. Latihan: Sebutkan dua perbedaan istilah utama antara segitiga navigasi bumi dan segitiga paralaktik langit.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinat ekuator, sudut waktu, dan penentuan lintang dari bintang dibahas penuh di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup secara rapi peran Buku 23 dalam rangkaian kurikulum Matematika Stepping-Stone.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari penurunan lengkap astronomi posisi matahari di dalam buku navigasi pelayaran ini.</p>
  </details>
  <details>
  <summary><h3>E. Latihan refleksi akhir dan kesiapan menuju Buku 24</h3></summary>
  <p><strong>Catatan:</strong> Memberikan satu latihan evaluasi konseptual penutup sebelum melangkah ke astronomi sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kesiapan konseptual dan komputasionalnya di akhir Buku 23.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji mandiri: hitung satu rute bebas antar dua kota di belahan bumi berbeda.</li>
    <li>Lengkapi jarak, haluan awal/akhir, uji Clairaut, dan perbandingan loxodrom.</li>
    <li>Tulis catatan batas model dan estimasi durasi perjalanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi proyek mini mandiri adalah ukuran terbaik penguasaan navigasi lingkaran besar secara menyeluruh. Sumber: (Bowditch, 2019), The American Practical Navigator (Pub. No. 9, NGA, Bab The Sailings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih dua kota berjarak lebih dari 3.000 km. 2. Jalankan alur 6 langkah Bab 19.B. 3. Bandingkan hasil terhadap kalkulator geodesik daring sebagai verifikasi akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan kota pilihan di Indonesia (misal Makassar, −5,14°, 119,43°) dengan kota di luar negeri (misal Tokyo, 35,68°, 139,77°) melatih seluruh keterampilan lintang lintas khatulistiwa sekaligus. Latihan: Selesaikan seluruh 6 langkah audit untuk pasangan kota Makassar–Tokyo tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek mini mandiri dirancang sebagai penilaian formatif pribadi pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 23 sekaligus membuka langkah pertama menuju Buku 24.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap uji silang ketika mengerjakan latihan proyek mandiri.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bowditch, N. (2019). <em>The American Practical Navigator: An Epitome of Navigation</em> (Pub. No. 9, ed. National Geospatial-Intelligence Agency, Volume I, Bab The Sailings: Great Circle, Composite, &amp; Rhumb Line Sailing).</li>
  <li>Sinnott, R. W. (1984). "Virtues of the Haversine." <em>Sky and Telescope</em>, 68(2), hlm. 159.</li>
  <li>Todhunter, I. (1886). <em>Spherical Trigonometry: For the Use of Colleges and Schools</em>. London: Macmillan and Co.</li>
</ul>
