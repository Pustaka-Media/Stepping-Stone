<h1>Kriteria Kegagalan Statik: Rankine sampai von Mises</h1>
<h2>Daftar Bab Buku 38</h2>
<p><strong>Batas Cakupan:</strong> Teori kegagalan statik: tegangan normal maksimum (Rankine), regangan normal maksimum (Saint-Venant), tegangan geser maksimum (Tresca/Guest), energi regangan maksimum (Beltrami-Haigh), energi distorsi maksimum (Hencky-von Mises), dan Coulomb-Mohr untuk material rapuh; pemilihan teori menurut jenis material dan keadaan tegangan; sifat konservatif masing-masing teori. teori tegangan normal maksimum (Rankine); teori regangan normal maksimum (Saint-Venant); teori tegangan geser maksimum (Tresca/Guest); teori energi distorsi maksimum (Hencky-von Mises); kriteria Coulomb-Mohr untuk material rapuh; pemilihan teori menurut jenis material dan jenis pembebanan; penerapan pada komponen: poros, balok, dan sambungan. TIDAK membahas kelelahan (milik Buku 42 dan 43 (Konstruksi dan Perancangan Mekanikal)), patahan retak (milik Buku 46 (Konstruksi dan Perancangan Mekanikal)), dan kegagalan creep (milik Buku 45 (Konstruksi dan Perancangan Mekanikal)).</p>
<details><summary><h2>Bab 1: Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan luluh pada material liat dari patah pada material rapuh sebagai dasar memilih kriteria kegagalan statik. Pembahasan menghubungkan pengamatan di bengkel, perhitungan tegangan, dan keputusan desain tanpa memasuki kelelahan, perambatan retak, atau creep.</p>
<details><summary><h3>A. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan ketika tanda kerusakan fisik langsung dianggap sebagai bukti aman atau gagal.</p>
<h4>Poin bahasan</h4><ul><li>Material liat dapat mengalami deformasi permanen sebelum patah.</li><li>Material rapuh dapat patah dengan deformasi terlihat yang kecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kegagalan statik ialah kondisi ketika beban tetap atau berubah perlahan menimbulkan luluh, patah, atau fungsi yang tidak dapat diterima.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan Rankine pada tegangan utama, σ₁ ≤ Sut dan σ₃ ≥ −Suc; faktor aman tarik atau tekan dihitung terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Baja liat dengan Sy = 250 MPa dan σ₁ = 210 MPa belum luluh menurut perbandingan sederhana, tetapi takikan tetap perlu diperiksa. Latihan: untuk besi rapuh, Sut = 180 MPa dan σ₁ = 90 MPa, berapa rasio tarik? (kunci: 2,0).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini bukan analisis retak, kelelahan, atau creep; jangan menyimpulkan kondisi seluruh komponen dari satu pengukuran.</p>
<h4>Keterkaitan</h4><p>Salah memilih sifat material atau mengabaikan tanda tekan dapat mengubah keputusan inspeksi bengkel.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8.</p>
</details>
<details><summary><h3>B. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pilihan teori berdasarkan respons material dan keadaan tegangan yang dihitung.</p>
<h4>Poin bahasan</h4><ul><li>Material liat lazim diperiksa dengan Tresca atau von Mises.</li><li>Material rapuh memerlukan pertimbangan kekuatan tarik dan tekan yang berlainan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir menyatakan kriteria penerimaan komponen beserta alasan mekanika dan sifat material yang mendasarinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca memakai n = Sy/(σ₁ − σ₃); von Mises memakai n = Sy/σ′, dengan σ′ = √(σ₁² − σ₁σ₂ + σ₂²) pada keadaan tegangan bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 315 MPa dan tegangan utama 120, 25, −70 MPa, Tresca memberi n = 315/190 = 1,66. Latihan: jika σ′ = 140 MPa dan Sy = 280 MPa, tentukan n. (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Perbandingan antarkriteria bukan pengganti validasi beban, mutu bahan, atau pemeriksaan sambungan.</p>
<h4>Keterkaitan</h4><p>Pada poros liat yang menerima puntir dan lentur, tegangan gabungan mendukung penggunaan kriteria luluh multiaaksial.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, edisi ke-8; Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>C. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan arti simbol sebelum pembaca memakai tabel bahan atau memasukkan data ke persamaan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan MPa secara konsisten untuk tegangan dan kekuatan.</li><li>Tegangan utama diurutkan σ₁ ≥ σ₂ ≥ σ₃.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ₁, σ₂, dan σ₃ ialah tegangan normal utama; τ ialah tegangan geser; Sy menyatakan kekuatan luluh, sedangkan Sut dan Suc masing-masing kekuatan tarik dan tekan ultimit.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan geser murni, τmaks = (σ₁ − σ₃)/2; batas Tresca ialah τmaks ≤ Sy/2 dan Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Sy = 286 MPa, Sys = 143 MPa. Latihan: sebuah keadaan memiliki σ₁ = 96 MPa dan σ₃ = −44 MPa; hitung τmaks. (kunci: 70 MPa).</p>
<h4>Batas Cakupan</h4><p>Pastikan kekuatan bahan dan tegangan dinyatakan pada satuan yang sama; jangan mencampur MPa dengan Pa tanpa konversi.</p>
<h4>Keterkaitan</h4><p>Notasi yang tertib mencegah pertukaran tegangan luluh dengan kekuatan tarik saat menyusun lembar hitung.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; ASTM E8.</p>
</details>
<details><summary><h3>D. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan yang selaras dengan teori dan menyebutkan asumsi yang membatasi pemakaiannya.</p>
<h4>Poin bahasan</h4><ul><li>Rankine membandingkan tegangan utama dengan kekuatan searah.</li><li>Saint-Venant membandingkan regangan normal maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja ialah hubungan kuantitatif yang mengubah keadaan tegangan menjadi ukuran penerimaan menurut teori kegagalan tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan bidang, von Mises memberi σ′ = √(σx² + 3τxy²); kondisi luluh idealnya σ′ ≤ Sy, dengan Sys = 0,577·Sy pada geser murni.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σx = 74 MPa, τxy = 38 MPa, σ′ = √(5476 + 4332) ≈ 99,0 MPa. Latihan: untuk Sy = 330 MPa, tentukan Sys. (kunci: 190,41 MPa).</p>
<h4>Batas Cakupan</h4><p>Anggap material homogen, isotropik, dan respons elastis hingga batas luluh; kondisi lokal dekat takikan mungkin memerlukan analisis rinci.</p>
<h4>Keterkaitan</h4><p>Perbedaan asumsi menjelaskan mengapa teori energi distorsi tidak otomatis menjadi pilihan bagi bahan rapuh.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, edisi ke-9; Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>E. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan kerja yang dapat diaudit dari data masukan hingga keputusan aman.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan material dan kekuatan desain dari data yang relevan.</li><li>Hitung tegangan pada titik kritis serta tegangan utamanya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung ialah urutan operasi yang menjaga konsistensi antara model beban, tegangan, teori kegagalan, dan syarat penerimaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Coulomb-Mohr pada tarik-tekan campuran, σ₁/Sut − σ₃/Suc = 1/n, dengan σ₁ > 0 dan σ₃ < 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk material rapuh, Sut = 205 MPa, Suc = 615 MPa, σ₁ = 82 MPa, σ₃ = −123 MPa; 1/n = 0,4 + 0,2 = 0,6, maka n = 1,67. Latihan: rasio 1/n = 0,5; tentukan n. (kunci: 2).</p>
<h4>Batas Cakupan</h4><p>Persamaan ini tidak mewakili semua kurva eksperimen; verifikasi rentang tegangan dan jenis material yang sesuai.</p>
<h4>Keterkaitan</h4><p>Langkah tertulis memudahkan pemeriksaan ulang ketika dimensi poros atau sambungan berubah.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; ASME BPVC Section VIII, Division 1.</p>
</details>
<details><summary><h3>F. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data material dan diagram kegagalan dengan memperhatikan definisi serta kondisi pengujiannya.</p>
<h4>Poin bahasan</h4><ul><li>Periksa satuan, kondisi perlakuan, dan spesifikasi produk.</li><li>Bedakan data minimum yang disyaratkan dari nilai rata-rata uji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel standar menyajikan sifat atau persyaratan bahan; grafik kegagalan memetakan batas penerimaan terhadap kombinasi tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada diagram Rankine, batas tarik dan tekan diperiksa terpisah: σ₁ ≤ Sut serta σ₃ ≥ −Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ASTM A36 menetapkan Sy = 250 MPa untuk pemeriksaan awal, tegangan tarik 100 MPa memberi rasio Sy/σ = 2,5, bukan jaminan desain lengkap. Latihan: σ₃ = −72 MPa dan Suc = 360 MPa; berapa rasio tekan? (kunci: 5).</p>
<h4>Batas Cakupan</h4><p>Nilai tabel bergantung pada produk, ketebalan, dan edisi standar; gunakan dokumen kontraktual yang berlaku.</p>
<h4>Keterkaitan</h4><p>Diagram membantu mengenali wilayah aman, tetapi faktor beban dan aturan konstruksi tetap harus diperiksa.</p>
<p><strong>Sumber:</strong> ASTM A36/A36M; AISC 360; AWS D1.1.</p>
</details>
<details><summary><h3>G. Makna Kegagalan Statik: Luluh pada Material Liat dan Patah pada Material Rapuh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan batas aman dan menetapkan faktor keamanan secara transparan.</p>
<h4>Poin bahasan</h4><ul><li>Batas aman bergantung pada kriteria, mutu data, dan konsekuensi kegagalan.</li><li>Faktor keamanan membandingkan kapasitas dengan tuntutan yang dihitung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n ialah rasio kapasitas menurut model terhadap tuntutan kerja; n lebih besar dari satu menunjukkan tuntutan berada di bawah batas model.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Tresca, n = Sy/(σ₁ − σ₃); nilai Sys = 0,50·Sy menyatakan kekuatan luluh geser menurut pendekatan ini.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sy = 372 MPa, σ₁ = 91 MPa, dan σ₃ = −33 MPa, n = 372/124 = 3,00. Latihan: Sy = 264 MPa dan σ₁ − σ₃ = 132 MPa; tentukan n. (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Tidak ada satu angka n yang berlaku universal; ikuti peraturan, ketidakpastian, dan tingkat akibat kegagalan.</p>
<h4>Keterkaitan</h4><p>Balok, poros, serta sambungan memerlukan pemeriksaan pada lokasi dan mode beban yang relevan.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII, Division 2; AISC 360; Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
</details>
<details><summary><h2>Bab 2: Kriteria Tegangan Normal Maksimum Rankine untuk Material Rapuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan penggunaan kriteria Rankine untuk menilai komponen dari tegangan utama tarik dan tekan, terutama pada material rapuh. Urutan pembahasan bergerak dari persamaan dan prosedur hitung menuju interpretasi data, batas aman, serta pencegahan mode gagal.</p>
<details><summary><h3>A. Kriteria Tegangan Normal Maksimum Rankine untuk Material Rapuh: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan hubungan antara tegangan utama dan kekuatan material rapuh sebagai dasar pemeriksaan statik.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan tarik dibandingkan dengan kekuatan tarik ultimit, Sut.</li><li>Tegangan tekan dibandingkan dengan magnitudo kekuatan tekan, Suc.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Rankine menyatakan bahwa kegagalan dimulai ketika salah satu tegangan normal utama mencapai kekuatan tarik atau tekan yang bersesuaian. Tegangan tarik dianggap positif, sedangkan tegangan tekan bernilai negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat aman: σ1 ≤ Sut dan σ3 ≥ −Suc. Faktor keamanan dapat dinilai dari n = min(Sut/σ1, Suc/|σ3|) untuk tegangan yang tidak nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ1 = 42 MPa, σ3 = −68 MPa, Sut = 126 MPa, dan Suc = 204 MPa, n = min(3,00; 3,00) = 3,00. Latihan: σ1 = 35 MPa, σ3 = −54 MPa, Sut = 105 MPa, Suc = 162 MPa; tentukan n (kunci: 3,00).</p>
<h4>Batas Cakupan</h4><p>Asumsi utamanya ialah keadaan tegangan dapat diwakili tegangan utama dan kekuatan tarik serta tekan diketahui. Kriteria ini tidak memodelkan interaksi geser secara eksplisit.</p>
<h4>Keterkaitan</h4><p>Gunakan untuk penilaian awal kaca, besi tuang, atau material rapuh lain; jangan menggantikannya dengan kriteria logam ulet tanpa alasan material yang memadai.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASTM E8 untuk pengujian tarik material logam.</p>
</details>
<details><summary><h3>B. Kriteria Tegangan Normal Maksimum Rankine untuk Material Rapuh: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan evaluasi tegangan agar pemeriksaan Rankine dapat diulang dan ditelusuri.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan tanda tegangan dan sumbu koordinat sebelum menghitung nilai utama.</li><li>Bandingkan hasil tarik serta tekan secara terpisah dengan kapasitas terkait.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama adalah tegangan normal pada bidang yang tidak mengalami tegangan geser. Untuk kondisi tegangan bidang, dua nilai utama diperoleh dari komponen normal dan geser; tegangan ketiga biasanya nol.</p>
<h4>Rumus &amp; prosedur</h4><p>σ1, σ3 = (σx + σy)/2 ± √[((σx − σy)/2)² + τxy²]. Lalu periksa σ1 ≤ Sut serta σ3 ≥ −Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σx = 60 MPa, σy = 20 MPa, τxy = 15 MPa, diperoleh σ_rata = 40 MPa, R = 25 MPa, sehingga σ1 = 65 MPa dan σ3 = 15 MPa. Jika Sut = 140 MPa, faktor tariknya 2,15. Latihan: σx = 52 MPa, σy = 20 MPa, τxy = 12 MPa; hitung σ1 (kunci: 56 MPa).</p>
<h4>Batas Cakupan</h4><p>Pastikan semua komponen berasal dari lokasi dan kombinasi beban yang sama. Ketelitian hasil bergantung pada tanda, satuan, serta representasi kondisi tegangan.</p>
<h4>Keterkaitan</h4><p>Pada balok, gabungkan tegangan lentur dan geser setempat; pada poros, evaluasi titik kritis akibat torsi dan lentur sebelum memilih teori yang sesuai.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, 10th ed.; Gere & Goodno, Mechanics of Materials, 9th ed.</p>
</details>
<details><summary><h3>C. Kriteria Tegangan Normal Maksimum Rankine untuk Material Rapuh: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantu pembaca memperoleh parameter kekuatan dan mengenali batas aman pada representasi data teknik.</p>
<h4>Poin bahasan</h4><ul><li>Periksa jenis material, kondisi pengujian, serta satuan pada kepala tabel.</li><li>Baca tegangan utama terhadap batas tarik dan tekan yang berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel sifat material merangkum nilai kekuatan dari spesimen dan kondisi tertentu. Grafik Rankine dapat menampilkan daerah aman di antara batas tegangan tarik positif dan batas tekan negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan satu arah, batas aman ialah −Suc ≤ σ ≤ Sut. Dalam bidang σ1-σ3, titik kerja harus memenuhi σ1 ≤ Sut dan σ3 ≥ −Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Material dengan Sut = 118 MPa dan Suc = 236 MPa menerima σ1 = 47 MPa serta σ3 = −94 MPa; rasio kapasitas minimum adalah 2,51. Latihan: batas tekan Suc = 189 MPa, σ3 = −63 MPa; berapa rasio tekan (kunci: 3,00).</p>
<h4>Batas Cakupan</h4><p>Nilai tabel bukan jaminan kapasitas komponen aktual; perbedaan proses, temperatur, ukuran spesimen, dan mutu dapat mengubah kekuatan yang tersedia.</p>
<h4>Keterkaitan</h4><p>Gunakan legenda grafik dan definisi tanda sumbu sebelum menafsirkan posisi titik, khususnya saat membandingkan data uji tarik dengan data uji tekan.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, 8th ed.; ASTM A36 untuk persyaratan material baja struktural.</p>
</details>
<details><summary><h3>D. Kriteria Tegangan Normal Maksimum Rankine untuk Material Rapuh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan penerimaan desain berdasarkan kapasitas tarik dan tekan serta margin terhadap kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Evaluasi kedua batas, meskipun salah satu tegangan utama kecil.</li><li>Gunakan kapasitas terendah sebagai pengendali faktor keamanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan menyatakan perbandingan kapasitas yang diizinkan terhadap tuntutan tegangan. Pada Rankine, mode tarik dan tekan menghasilkan rasio tersendiri, lalu nilai paling kecil mengendalikan keputusan.</p>
<h4>Rumus &amp; prosedur</h4><p>n = min(Sut/σ1, Suc/|σ3|), dengan rasio hanya dihitung untuk tegangan yang bersesuaian dan tidak nol. Desain memenuhi target bila n ≥ ntarget.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sut = 132 MPa, Suc = 220 MPa, σ1 = 44 MPa, dan σ3 = −110 MPa, n = min(3,00; 2,00) = 2,00. Latihan: Sut = 156 MPa dan σ1 = 52 MPa; cari rasio tarik (kunci: 3,00).</p>
<h4>Batas Cakupan</h4><p>Target keamanan harus ditetapkan sesuai konsekuensi kegagalan, ketidakpastian beban, dan aturan desain yang berlaku; Rankine sendiri tidak menentukan nilai target.</p>
<h4>Keterkaitan</h4><p>Untuk bejana tekan atau sambungan struktural, pastikan pemeriksaan mengikuti kode yang berlaku dan mencakup geometri serta konsentrasi tegangan.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII, Division 1 dan Division 2; AISC 360 untuk desain struktur baja.</p>
</details>
<details><summary><h3>E. Kriteria Tegangan Normal Maksimum Rankine untuk Material Rapuh: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan hasil pemeriksaan tegangan utama dengan tindakan pencegahan kegagalan material rapuh.</p>
<h4>Poin bahasan</h4><ul><li>Cegah tegangan tarik lokal melampaui kapasitas tarik material.</li><li>Periksa tekanan kontak dan konsentrasi tegangan di sekitar sambungan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kegagalan rapuh dapat muncul sebagai patahan mendadak ketika tegangan normal utama melampaui kekuatan bersesuaian. Retak, cacat produksi, perubahan penampang, dan pemasangan dapat memperbesar tegangan lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>Kriteria pencegahannya tetap σ1 ≤ Sut serta σ3 ≥ −Suc. Penilaian perlu memakai tegangan setempat yang mewakili kondisi desain, bukan hanya nilai nominal penampang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sambungan, σ1 = 39 MPa dan σ3 = −72 MPa; dengan Sut = 117 MPa serta Suc = 216 MPa, rasio minimum 3,00. Latihan: σ1 = 48 MPa, Sut = 144 MPa; hitung rasio tarik (kunci: 3,00).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak memprediksi rambatan retak, kelelahan, atau creep. Hindari menyimpulkan umur pakai dari hasil tegangan statik saja.</p>
<h4>Keterkaitan</h4><p>Kurangi takik tajam, kendalikan mutu pengerjaan, dan tinjau beban eksentrik pada poros, balok, maupun sambungan; verifikasi detail las menurut ketentuan terkait.</p>
<p><strong>Sumber:</strong> AWS D1.1 untuk sambungan las baja; Shigley's Mechanical Engineering Design, 11th ed., Ch. 5.</p>
</details>
</details>
<details><summary><h2>Bab 3: Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan kriteria Saint-Venant sebagai pemeriksaan berbasis regangan utama, lalu menautkannya dengan keputusan pemilihan komponen dan pemeriksaan praktik. Setiap hasil perlu dibaca bersama asumsi elastisitas, sifat material, serta batas penggunaan kriteria tersebut.</p>
<details><summary><h3>A. Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas aman dengan membandingkan regangan utama terhadap regangan luluh hasil uji tarik satu sumbu.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan regangan utama, bukan regangan geser maksimum.</li><li>Pisahkan batas tarik dan tekan bila kekuatan berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Saint-Venant menyatakan keadaan aman apabila regangan normal utama terbesar tidak melampaui regangan saat material mulai luluh pada pengujian satu sumbu. Pendekatan ini mengandaikan perilaku elastis linier dan bahan isotropik.</p>
<h4>Rumus &amp; prosedur</h4><p>εi = [σi − ν(σj + σk)]/E; n = (Sy/E)/εmaks untuk batas tarik.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk E = 200 GPa, ν = 0,30, Sy = 250 MPa, dan tegangan utama 120, 40, −20 MPa, εmaks = 114/200.000 = 0,000570; εluluh = 0,00125 sehingga n = 2,19. Latihan: E = 200 GPa, ν = 0,28, Sy = 280 MPa, tegangan utama 90, 10, −30 MPa; tentukan n (kunci: εmaks = 0,000478; n = 2,93).</p>
<h4>Batas Cakupan</h4><p>Faktor keamanan ini tidak menjamin keselamatan terhadap kelelahan, retak, atau creep; ketiganya berada di luar cakupan bab.</p>
<h4>Keterkaitan</h4><p>Nilai n hanya bermakna jika kondisi tumpuan, arah tegangan, dan data material sesuai dengan komponen yang dinilai.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, 9th ed.; ASTM E8/E8M.</p>
</details>
<details><summary><h3>B. Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi respons yang perlu dicegah saat pemeriksaan regangan normal maksimum digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Tinjau luluh tarik maupun tekan secara terpisah.</li><li>Periksa deformasi yang mengganggu fungsi sebelum batas material tercapai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode yang relevan ialah regangan utama yang mencapai ambang luluh tarik atau tekan, disertai perubahan bentuk yang membuat komponen tidak lagi menjalankan fungsinya. Kriteria ini tidak memprediksi seluruh mekanisme kerusakan.</p>
<h4>Rumus &amp; prosedur</h4><p>εi = [σi − ν(σj + σk)]/E; syarat tarik: ε1 ≤ Sy/E.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk E = 210 GPa, ν = 0,27, Sy = 315 MPa, dan tegangan utama 150, 35, −45 MPa, ε1 = [150 − 0,27(−10)]/210.000 = 0,000727, di bawah Sy/E = 0,00150. Latihan: E = 190 GPa, ν = 0,25, Sy = 285 MPa, tegangan utama 130, 20, −40 MPa; apakah aman menurut batas tarik? (kunci: ε1 = 0,000711; Sy/E = 0,00150, aman).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini dapat luput dari pengaruh konsentrasi tegangan lokal, ketidaklinieran, dan ketidakseragaman material.</p>
<h4>Keterkaitan</h4><p>Pada sambungan, deformasi berlebihan dapat menggeser beban ke baut atau daerah kontak meskipun nilai regangan nominal masih rendah.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, 10th ed.; Shigley's Mechanical Engineering Design, 11th ed., Ch. 5.</p>
</details>
<details><summary><h3>C. Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pemeriksaan regangan ketika memilih komponen berdasarkan informasi katalog dan lembar data material.</p>
<h4>Poin bahasan</h4><ul><li>Samakan satuan dan basis tegangan katalog dengan model hitungan.</li><li>Pastikan nilai E, ν, dan Sy sesuai kondisi material.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog harus membedakan tegangan izin, kekuatan luluh, serta batas beban yang dinyatakan pabrikan. Kriteria Saint-Venant memerlukan sifat elastis material, bukan sekadar kapasitas nominal komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tarik satu sumbu, ε = σ/E; pada keadaan multiaaksial, gunakan εi = [σi − ν(σj + σk)]/E.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah batang katalog menerima 18 kN dengan luas 120 mm²; E = 205 GPa, ν = 0,29, dan Sy = 300 MPa. Tegangan aksial 150 MPa memberi ε = 0,000732, sedangkan εluluh = 0,001463, sehingga rasio batas regangan sekitar 2,00. Latihan: gaya 14 kN, luas 100 mm², E = 200 GPa, Sy = 260 MPa; hitung n (kunci: σ = 140 MPa; n = 1,86).</p>
<h4>Batas Cakupan</h4><p>Jangan menganggap angka katalog sebagai izin universal; suhu, perlakuan, ukuran, dan kondisi pemasangan dapat mengubah kapasitas.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil sebagai penyaring awal, lalu verifikasi sambungan, tumpuan, dan ketentuan desain yang berlaku.</p>
<p><strong>Sumber:</strong> ASTM A36/A36M; ASTM E8/E8M; ASME BPVC Section VIII, Division 1.</p>
</details>
<details><summary><h3>D. Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kewajaran hasil perangkat lunak melalui perhitungan independen yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><ul><li>Periksa tanda tegangan utama dan konsistensi unit.</li><li>Bandingkan besaran regangan, bukan hanya faktor keamanan akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang menghitung regangan utama dari tegangan hasil analisis, kemudian membandingkannya dengan regangan batas berbasis uji tarik. Kesepakatan angka tidak menghapus kewajiban memeriksa model dan kondisi batas.</p>
<h4>Rumus &amp; prosedur</h4><p>ε1 = [σ1 − ν(σ2 + σ3)]/E; n = (Sy/E)/ε1.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil E = 195 GPa, ν = 0,31, Sy = 275 MPa, serta σ1 = 105 MPa, σ2 = 25 MPa, σ3 = −15 MPa. Diperoleh ε1 = 101,9/195.000 = 0,000523; εluluh = 0,001410 dan n = 2,70. Latihan: dengan E = 205 GPa, ν = 0,30, Sy = 290 MPa, serta tegangan 88, 18, −22 MPa, cari ε1 (kunci: 89,2/205.000 = 0,000435).</p>
<h4>Batas Cakupan</h4><p>Hitungan tangan sederhana mungkin tidak menangkap gradien tegangan tajam, kontak, atau geometri lokal yang dimodelkan secara rinci.</p>
<h4>Keterkaitan</h4><p>Selisih besar antara dua pendekatan menuntut peninjauan ulang masukan, mesh, satuan, dan pemilihan titik evaluasi.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, 8th ed.; Gere & Goodno, Mechanics of Materials, 9th ed.</p>
</details>
<details><summary><h3>E. Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan pengukuran dan interpretasi saat hasil desain diterapkan dalam pekerjaan bengkel.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan tegangan nominal dengan tegangan lokal.</li><li>Catat arah beban, kondisi penjepitan, dan satuan alat ukur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan muncul ketika tegangan satu sumbu dipakai untuk keadaan gabungan, tanda tekan diabaikan, atau sifat bahan yang berbeda dianggap setara. Kesalahan dimensi dan pemasangan juga mengubah distribusi tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>ε1 = [σ1 − ν(σ2 + σ3)]/E; untuk tarik sederhana, ε = σ/E.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pelat dengan E = 198 GPa, ν = 0,32, Sy = 265 MPa dan tegangan utama 82, 12, −28 MPa, ε1 = 87,12/198.000 = 0,000440. Latihan: E = 215 GPa, ν = 0,26, Sy = 310 MPa, tegangan 96, 16, −24 MPa; hitung ε1 (kunci: 98,08/215.000 = 0,000456).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini bukan pengganti inspeksi dimensi, mutu sambungan las, atau verifikasi bahan yang benar-benar terpasang.</p>
<h4>Keterkaitan</h4><p>Jika komponen menunjukkan perubahan bentuk, hentikan pemakaian dan cocokkan temuan dengan beban serta gambar kerja sebelum koreksi.</p>
<p><strong>Sumber:</strong> AWS D1.1/D1.1M; AISC 360; ASTM E8/E8M.</p>
</details>
<details><summary><h3>F. Kriteria Regangan Normal Maksimum Saint-Venant dan Batas Pemakaiannya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan keputusan desain dengan menyatakan dasar pemilihan kriteria dan batas penerapannya.</p>
<h4>Poin bahasan</h4><ul><li>Dokumentasikan sifat material serta keadaan tegangan yang mengendalikan.</li><li>Pilih kriteria sesuai jenis bahan dan mekanisme yang ditinjau.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan akhir menerima rancangan hanya setelah nilai regangan utama, faktor keamanan, dan kesesuaian asumsi material ditinjau bersama. Saint-Venant layak sebagai pembanding, tetapi bukan pilihan universal untuk semua bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>εmaks ≤ εbatas; untuk tarik elastis satu sumbu, εbatas = Sy/E.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk komponen baja dengan E = 207 GPa, ν = 0,30, Sy = 285 MPa dan tegangan utama 112, 32, −18 MPa, ε1 = 107,8/207.000 = 0,000521; εluluh = 0,001377 sehingga n = 2,64. Latihan: E = 200 GPa, Sy = 320 MPa, σ = 128 MPa; hitung n (kunci: ε = 0,000640; εluluh = 0,00160; n = 2,50).</p>
<h4>Batas Cakupan</h4><p>Untuk logam ulet, bandingkan pula hasil dengan kriteria luluh yang sesuai; material rapuh memerlukan penilaian kekuatan tarik dan tekan.</p>
<h4>Keterkaitan</h4><p>Catatan desain sebaiknya memuat beban, data bahan, hasil pemeriksaan, toleransi, dan alasan kriteria dipilih.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASME BPVC Section VIII, Division 2.</p>
</details>
</details>
<details><summary><h2>Bab 4: Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan luluh material liat dengan kriteria Tresca, dari validasi hitungan manual hingga keputusan desain. Contoh memakai keadaan tegangan dan dimensi yang berbeda; seluruh hasil berlaku dalam asumsi elastisitas linier dan beban statik.</p>
<details><summary><h3>A. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan evaluasi Tresca dari tegangan utama konsisten dengan pemeriksaan berbasis tegangan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan tegangan utama sebagai σ1 ≥ σ2 ≥ σ3.</li><li>Bandingkan selisih terbesar dengan kekuatan luluh geser.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tresca memprediksi luluh saat tegangan geser maksimum mencapai setengah kekuatan luluh tarik, Sys = 0,50·Sy.</p>
<h4>Rumus &amp; prosedur</h4><p>τmaks = (σ1 − σ3)/2 ≤ Sy/2; n = Sy/(σ1 − σ3). Untuk tegangan bidang, σ3 = 0 bila tegangan luar bidang memang nol.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σ1 = 126 MPa, σ2 = 31 MPa, σ3 = −54 MPa, dan Sy = 220 MPa, τmaks = 90 MPa dan n = 220/180 = 1,22. Latihan: σ1 = 104 MPa, σ3 = −36 MPa, Sy = 196 MPa; hitung n (kunci: 1,40).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan tidak mencakup konsentrasi tegangan lokal, plastisitas pascaluluh, atau beban berubah terhadap waktu.</p>
<h4>Keterkaitan</h4><p>Hitungan tangan menjadi pembanding untuk keluaran perangkat lunak dan dasar evaluasi poros atau balok.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>B. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan saat data ukur, tanda tegangan, dan geometri komponen diterjemahkan menjadi pemeriksaan luluh.</p>
<h4>Poin bahasan</h4><ul><li>Jangan mengabaikan tegangan utama bernilai negatif.</li><li>Pastikan tegangan lentur dan puntir digabungkan sebelum evaluasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama ekstrem adalah nilai terbesar dan terkecil setelah tensor tegangan diuraikan; selisih keduanya menentukan rentang Tresca.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan bidang, σ1,2 = (σx + σy)/2 ± √[((σx − σy)/2)² + τxy²], dengan σ3 = 0 jika tidak ada tegangan luar bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Poros dengan σx = 82 MPa, σy = 18 MPa, τxy = 47 MPa memberi σ1 ≈ 106,9 MPa dan σ2 ≈ −6,9 MPa; rentang terhadap σ3 = 0 ialah 122,0 MPa. Latihan: σx = 68 MPa, σy = 12 MPa, τxy = 30 MPa; tentukan σ1 (kunci: ≈ 81,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai ukur permukaan belum tentu mewakili tegangan tiga dimensi di akar alur atau sambungan.</p>
<h4>Keterkaitan</h4><p>Penelusuran sumber kesalahan membantu menetapkan kebutuhan pengukuran ulang dan pemeriksaan geometri aktual.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, edisi ke-8; ASTM E8/E8M untuk uji tarik material.</p>
</details>
<details><summary><h3>C. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendukung keputusan menerima, memperbesar, atau mengubah komponen berdasarkan margin terhadap luluh.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan Sy dari spesifikasi material dan kondisi produk.</li><li>Pilih faktor keamanan sesuai konsekuensi kegagalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan Tresca adalah rasio kekuatan luluh tarik terhadap selisih tegangan utama ekstrem pada keadaan kerja.</p>
<h4>Rumus &amp; prosedur</h4><p>n = Sy/(σ1 − σ3); syarat desain adalah n ≥ ntarget, dengan ntarget ditentukan oleh aturan proyek dan ketidakpastian.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan baja dengan Sy = 275 MPa, σ1 = 143 MPa, dan σ3 = −29 MPa menghasilkan n = 275/172 = 1,60. Jika target 1,50, pemeriksaan luluh terpenuhi. Latihan: Sy = 248 MPa, σ1 = 121 MPa, σ3 = −43 MPa; hitung n (kunci: 1,51).</p>
<h4>Batas Cakupan</h4><p>Penerimaan menurut luluh statik tidak membuktikan kecukupan terhadap kelelahan, patahan, creep, atau persyaratan kode lain.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir perlu mencatat material, kombinasi beban, target keselamatan, serta pemeriksaan sambungan dan penampang.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII, Divisi 1 dan Divisi 2; AISC 360, Specification for Structural Steel Buildings.</p>
</details>
<details><summary><h3>D. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi agar lembar hitung, gambar kerja, dan laporan desain dapat ditinjau silang.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan MPa untuk tegangan dan N·m untuk momen.</li><li>Bedakan Sy dari tegangan kerja hasil analisis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ1, σ2, dan σ3 menyatakan tegangan utama berurutan menurun; τmaks adalah geser maksimum, Sy kekuatan luluh tarik, dan n faktor keamanan tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>τmaks = (σ1 − σ3)/2; Sys = 0,50·Sy. Jika seluruh tegangan dimasukkan dalam MPa, hasil τmaks dan Sys juga dalam MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 312 MPa serta σ1 = 167 MPa dan σ3 = −41 MPa, τmaks = 104 MPa, Sys = 156 MPa, sehingga n = 312/208 = 1,50. Latihan: Sy = 286 MPa, σ1 = 152 MPa, σ3 = −38 MPa; tentukan n (kunci: 1,51).</p>
<h4>Batas Cakupan</h4><p>Simbol yang sama kadang memiliki arti berbeda antardisiplin; daftar simbol proyek harus mengendalikan pemakaian.</p>
<h4>Keterkaitan</h4><p>Notasi yang tetap memudahkan audit persamaan serta mencegah salah baca tanda tegangan tekan.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, edisi ke-9; ASTM A36/A36M untuk persyaratan baja struktural.</p>
</details>
<details><summary><h3>E. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan yang sesuai untuk keadaan tegangan umum sebelum analisis numerik dilakukan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan tiga tegangan utama pada keadaan tiga dimensi.</li><li>Masukkan nol sebagai tegangan utama hanya untuk tegangan bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Permukaan luluh Tresca ditentukan oleh pasangan tegangan utama dengan selisih absolut terbesar; kriteria ini umumnya lebih konservatif daripada von Mises untuk banyak keadaan beban.</p>
<h4>Rumus &amp; prosedur</h4><p>τmaks = max(|σ1 − σ2|, |σ2 − σ3|, |σ3 − σ1|)/2 ≤ Sy/2. Setelah pengurutan σ1 ≥ σ2 ≥ σ3, bentuknya menjadi (σ1 − σ3)/2 ≤ Sy/2.</p>
<h4>Contoh &amp; latihan</h4><p>Keadaan tegangan σ1 = 188 MPa, σ2 = 72 MPa, σ3 = −64 MPa memberi τmaks = 126 MPa. Untuk Sy = 270 MPa, batasnya 135 MPa dan n = 270/252 = 1,07. Latihan: σ1 = 161 MPa, σ3 = −59 MPa, Sy = 250 MPa; cari n (kunci: 1,14).</p>
<h4>Batas Cakupan</h4><p>Asumsi meliputi material homogen, isotropik, respons elastis sebelum luluh, dan pembebanan statik.</p>
<h4>Keterkaitan</h4><p>Pemilihan kriteria perlu mempertimbangkan jenis material dan keadaan tegangan; Tresca lazim dipakai sebagai pendekatan konservatif bagi material liat.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>F. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan kerja yang dapat diterapkan pada poros, balok, dan sambungan tanpa melewatkan pemeriksaan penting.</p>
<h4>Poin bahasan</h4><ul><li>Susun diagram benda bebas dan kombinasi beban.</li><li>Hitung komponen tegangan pada lokasi kritis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lokasi kritis adalah titik pada komponen dengan kombinasi tegangan yang menghasilkan rentang tegangan utama terbesar untuk kasus beban yang ditinjau.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari tensor tegangan, tentukan σ1 ≥ σ2 ≥ σ3; hitung n = Sy/(σ1 − σ3), lalu bandingkan terhadap target desain.</p>
<h4>Contoh &amp; latihan</h4><p>Balok menerima M = 1,8 kN·m dan T = 0,62 kN·m pada poros pejal berdiameter d = 48 mm. Di permukaan, σ = 32M/(πd³) ≈ 165,8 MPa dan τ = 16T/(πd³) ≈ 28,6 MPa; σ1 ≈ 56,0 MPa, σ3 ≈ −14,6 MPa. Dengan Sy = 235 MPa, n ≈ 3,31. Latihan: σ1 = 93 MPa, σ3 = −27 MPa, Sy = 210 MPa; cari n (kunci: 1,75).</p>
<h4>Batas Cakupan</h4><p>Contoh memakai satu penampang ideal; faktor konsentrasi, sambungan, dan variasi beban memerlukan evaluasi tersendiri.</p>
<h4>Keterkaitan</h4><p>Untuk sambungan, gabungkan tegangan relevan pada bidang kritis sebelum menentukan tegangan utama.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, edisi ke-8; AWS D1.1/D1.1M, Structural Welding Code, Steel.</p>
</details>
<details><summary><h3>G. Kriteria Tegangan Geser Maksimum Tresca untuk Material Liat: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data kekuatan dan representasi grafis secara benar saat memeriksa kelayakan desain.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan tabel dengan jenis, kondisi, dan ketebalan material.</li><li>Baca sumbu serta satuan pada diagram luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diagram Tresca pada bidang tegangan utama memperlihatkan batas luluh berbentuk heksagon; setiap sisi berkaitan dengan batas selisih dua tegangan utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Batas luluh berlaku ketika salah satu pasangan memenuhi |σi − σj| = Sy; ekuivalen dengan τmaks = Sy/2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy tabel = 205 MPa, pasangan σ1 = 118 MPa dan σ3 = −52 MPa menghasilkan rentang 170 MPa, di bawah batas 205 MPa; n = 205/170 = 1,21. Latihan: Sy = 230 MPa, σ1 = 139 MPa, σ3 = −51 MPa; putuskan apakah mencapai luluh (kunci: tidak, rentang 190 MPa < 230 MPa).</p>
<h4>Batas Cakupan</h4><p>Grafik skematis tidak menggantikan nilai sertifikat material atau persyaratan desain yang mengikat.</p>
<h4>Keterkaitan</h4><p>Gunakan standar material untuk memperoleh Sy, lalu pakai teori Tresca pada keadaan tegangan hasil analisis.</p>
<p><strong>Sumber:</strong> ASTM A36/A36M dan ASTM E8/E8M; ASME BPVC Section VIII, Divisi 2.</p>
</details>
</details>
<details><summary><h2>Bab 5: Kriteria Energi Regangan Maksimum Beltrami-Haigh Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kriteria Beltrami-Haigh melalui notasi, persamaan, prosedur evaluasi, penggunaan grafik, dan penetapan batas aman. Kriteria ini membandingkan energi regangan total dengan nilai acuan pada keadaan tarik uniaksial, sehingga pengaruh tegangan hidrostatik ikut diperhitungkan.</p>
<details><summary><h3>A. Kriteria Energi Regangan Maksimum Beltrami-Haigh Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali besaran yang diperlukan untuk menghitung energi regangan total dalam keadaan tegangan tiga sumbu.</p>
<h4>Poin bahasan</h4><ul><li>σ1, σ2, σ3 menyatakan tegangan utama dalam MPa.</li><li>E adalah modulus elastisitas dalam MPa; ν adalah rasio Poisson tanpa satuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Beltrami-Haigh menyatakan kegagalan mulai terjadi ketika energi regangan total per volume mencapai nilai energi pada batas luluh tarik uniaksial. Energi total ini mencakup kontribusi perubahan volume dan distorsi.</p>
<h4>Rumus &amp; prosedur</h4><p>U = [σ1² + σ2² + σ3² − 2ν(σ1σ2 + σ2σ3 + σ3σ1)]/(2E). Jika tegangan dalam MPa dan E dalam MPa, U diperoleh dalam MPa, setara dengan MJ/m³.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk E = 205.000 MPa, ν = 0,29, serta tegangan utama 120, 35, dan −15 MPa, U = [15.850 − 0,58(1.875)]/410.000 = 0,0360 MJ/m³. Latihan: hitung U untuk E = 200.000 MPa, ν = 0,30, dan tegangan utama 80, 20, 0 MPa (kunci: 0,0146 MJ/m³).</p>
<h4>Batas Cakupan</h4><p>Gunakan tanda positif untuk tarik dan negatif untuk tekan; campuran satuan dapat menghasilkan nilai energi yang keliru.</p>
<h4>Keterkaitan</h4><p>Besaran U menjadi dasar pembandingan dengan energi acuan dan penetapan faktor keamanan pada subbab E.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; Gere & Goodno, Mechanics of Materials, edisi ke-9.</p>
</details>
<details><summary><h3>B. Kriteria Energi Regangan Maksimum Beltrami-Haigh Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan kriteria pada bahan elastis dalam pembebanan statik.</p>
<h4>Poin bahasan</h4><ul><li>Energi acuan dihitung dari uji tarik uniaksial saat luluh.</li><li>Kriteria memakai energi total, bukan hanya energi distorsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada tarik uniaksial, energi regangan saat tegangan mencapai Sy adalah Uacuan = Sy²/(2E). Keadaan kerja dinilai aman menurut kriteria ini apabila energi totalnya tidak melebihi nilai acuan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>σBH = √[σ1² + σ2² + σ3² − 2ν(σ1σ2 + σ2σ3 + σ3σ1)]; syarat σBH ≤ Sy. Persamaan mengandaikan elastisitas linear, deformasi kecil, dan pembebanan statik.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil Sy = 310 MPa, ν = 0,27, serta σ1 = 145 MPa, σ2 = 40 MPa, σ3 = 0. Maka σBH = √(22.625 − 3.132) = 139,6 MPa, di bawah Sy. Latihan: untuk Sy = 275 MPa dan tegangan utama 110, 30, 0 MPa dengan ν = 0,25, tentukan status (kunci: σBH = √(13.000 − 1.650) = 106,5 MPa, aman).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini sensitif terhadap tegangan hidrostatik; hasilnya dapat berbeda dari kriteria energi distorsi, khususnya bagi bahan ulet.</p>
<h4>Keterkaitan</h4><p>Persamaan ini menjadi dasar urutan penghitungan dan interpretasi hasil pada subbab C dan D.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Beer & Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>C. Kriteria Energi Regangan Maksimum Beltrami-Haigh Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur evaluasi yang dapat diterapkan pada komponen dengan keadaan tegangan gabungan.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan tegangan pada titik kritis dan konvensi tandanya.</li><li>Ubah keadaan tegangan ke tegangan utama bila diperlukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur dimulai dari kondisi pembebanan statik, dilanjutkan dengan penentuan sifat elastis bahan, lalu evaluasi besaran Beltrami-Haigh. Tegangan utama dapat diperoleh dari transformasi tegangan atau analisis elemen hingga yang tervalidasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Q = σ1² + σ2² + σ3² − 2ν(σ1σ2 + σ2σ3 + σ3σ1), lalu σBH = √Q. Faktor keamanan terhadap luluh adalah n = Sy/σBH.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 360 MPa, ν = 0,28, dan tegangan utama 160, 55, −20 MPa, Q = 29.025 − 0,56(4.500) = 27.113 MPa²; σBH = 164,7 MPa dan n = 2,19. Latihan: Sy = 295 MPa, ν = 0,31, tegangan 125, 25, −10 MPa; tentukan n (kunci: Q = 16.350 − 0,62(1.875) = 13.987,5; σBH = 118,3 MPa; n = 2,49).</p>
<h4>Batas Cakupan</h4><p>Periksa titik kritis, kombinasi beban, serta validitas tegangan lokal; konsentrasi tegangan memerlukan pemodelan yang sesuai.</p>
<h4>Keterkaitan</h4><p>Nilai σBH dan n yang diperoleh dapat dipetakan pada grafik tegangan utama untuk pemeriksaan visual.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM A36 dan ASTM E8 untuk konteks sifat material.</p>
</details>
<details><summary><h3>D. Kriteria Energi Regangan Maksimum Beltrami-Haigh Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca representasi kriteria tanpa mengabaikan parameter elastis dan konvensi tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Tabel sifat bahan menyediakan Sy, E, dan ν sesuai kondisi material.</li><li>Diagram bidang tegangan utama memperlihatkan batas aman dan batas gagal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Permukaan batas Beltrami-Haigh dalam ruang tegangan utama ditentukan oleh ν dan Sy. Pada irisan σ3 = 0, batasnya berupa elips; titik di dalam permukaan memenuhi kriteria, sedangkan titik di luarnya melampaui energi acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ3 = 0, batas memenuhi σ1² + σ2² − 2νσ1σ2 = Sy². Bila grafik menormalisasi sumbu, gunakan koordinat σ1/Sy dan σ2/Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sy = 285 MPa, ν = 0,26, σ1 = 170 MPa, σ2 = 65 MPa, σ3 = 0, nilai Q = 28.900 + 4.225 − 0,52(11.050) = 27.379 MPa²; σBH = 165,5 MPa, sehingga titik berada di dalam batas. Latihan: untuk Sy = 330 MPa, ν = 0,24, dan koordinat 210, 70, 0 MPa, tentukan status (kunci: Q = 41.944 MPa²; σBH = 217,3 MPa, di dalam batas).</p>
<h4>Batas Cakupan</h4><p>Grafik standar mungkin memakai normalisasi, skala berbeda, atau asumsi bahan tertentu; cocokkan legenda sebelum membaca titik.</p>
<h4>Keterkaitan</h4><p>Pembacaan batas pada diagram melengkapi hitungan numerik dan mendukung pemeriksaan desain secara cepat.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, edisi ke-9; ASME BPVC Section VIII Division 2.</p>
</details>
<details><summary><h3>E. Kriteria Energi Regangan Maksimum Beltrami-Haigh Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah kondisi kerja memenuhi batas energi dan menetapkan margin terhadap luluh.</p>
<h4>Poin bahasan</h4><ul><li>Status aman mensyaratkan σBH tidak melampaui Sy.</li><li>Faktor keamanan membandingkan kekuatan luluh dengan tegangan ekuivalen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman menurut Beltrami-Haigh tercapai ketika energi regangan kerja sama dengan energi acuan pada luluh tarik. Untuk desain, faktor keamanan menyatakan rasio Sy terhadap σBH; persyaratan minimum ditetapkan berdasarkan konsekuensi kegagalan dan standar terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>σBH ≤ Sy; n = Sy/σBH. Untuk n yang disyaratkan, batas kerja ekuivalen menjadi σBH ≤ Sy/n.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 420 MPa, ν = 0,30, serta σ1 = 190 MPa, σ2 = 60 MPa, σ3 = −25 MPa, Q = 40.325 − 0,60(5.150) = 36.545 MPa²; σBH = 191,2 MPa dan n = 2,20. Latihan: Sy = 350 MPa, σBH hasil evaluasi 175 MPa; hitung n (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Jangan menyamakan faktor keamanan hasil kriteria ini dengan faktor yang diwajibkan standar; verifikasi jenis beban, material, dan batas desain.</p>
<h4>Keterkaitan</h4><p>Pemilihan kriteria kegagalan untuk poros, balok, atau sambungan perlu mempertimbangkan jenis material dan keadaan tegangan.</p>
<p><strong>Sumber:</strong> AISC 360; AWS D1.1; ASME BPVC Section VIII Division 1.</p>
</details>
</details>
<details><summary><h2>Bab 6: Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan kriteria Hencky-von Mises untuk menilai luluh material liat, mulai dari pembacaan data hingga pemeriksaan praktik bengkel. Fokusnya ialah tegangan ekuivalen, batas aman, dan konsistensi keputusan desain tanpa membahas kelelahan, patahan retak, atau creep.</p>
<details><summary><h3>A. Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca tabel dan grafik von Mises untuk menghubungkan keadaan tegangan dengan kecenderungan luluh material liat.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan tegangan utama atau komponen tegangan sesuai sumbu grafik.</li><li>Bandingkan tegangan ekuivalen dengan kekuatan luluh Sy pada kondisi material yang sesuai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria energi distorsi menyatakan bahwa luluh mulai terjadi ketika tegangan ekuivalen mencapai Sy. Untuk tegangan utama bidang, σ' = √(σ1² − σ1σ2 + σ2²); untuk tegangan normal dan geser pada bidang, σ' = √(σx² + 3τxy²). Grafik standar biasanya menampilkan batas luluh sebagai elips pada bidang tegangan utama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan bidang: σ' = √(σ1² − σ1σ2 + σ2²); batas luluh: σ' = Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ1 = 120 MPa, σ2 = −20 MPa, dan Sy = 250 MPa, maka σ' = √17.200 = 131,15 MPa, sehingga titik berada di dalam batas luluh. Latihan: σ1 = 90 MPa, σ2 = 30 MPa, Sy = 200 MPa; tentukan σ' (kunci: 79,37 MPa).</p>
<h4>Batas Cakupan</h4><p>Pastikan grafik menggunakan konvensi tanda, satuan, dan jenis tegangan yang sama dengan data komponen; kriteria ini menilai luluh, bukan patah rapuh.</p>
<h4>Keterkaitan</h4><p>Hasil pembacaan menjadi masukan untuk menghitung faktor keamanan pada Subbab B.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; Gere & Goodno, Mechanics of Materials, 9th ed.</p>
</details>
<details><summary><h3>B. Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas aman dengan membandingkan tegangan ekuivalen terhadap kekuatan luluh material.</p>
<h4>Poin bahasan</h4><ul><li>Pilih Sy dari spesifikasi material dan kondisi perlakuan yang relevan.</li><li>Tentukan faktor keamanan dari rasio Sy terhadap σ'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada desain berbasis luluh, kondisi aman mensyaratkan σ' ≤ Sy. Faktor keamanan terhadap luluh didefinisikan sebagai n = Sy/σ'. Nilai n yang disyaratkan ditentukan oleh standar, ketidakpastian beban, mutu produksi, dan konsekuensi kegagalan; karena itu, satu angka tidak berlaku untuk semua aplikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>σ' ≤ Sy; n = Sy/σ'.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 300 MPa dan σ' = 125 MPa, n = 300/125 = 2,40, sehingga komponen memenuhi batas luluh apabila n minimum desain tidak melebihi 2,40. Latihan: Sy = 280 MPa dan σ' = 140 MPa; hitung n (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Jangan menyamakan batas aman terhadap luluh dengan jaminan terhadap tekuk, patah, keausan, atau beban berulang.</p>
<h4>Keterkaitan</h4><p>Nilai n harus dipasangkan dengan identifikasi mode kegagalan yang dibahas pada Subbab C.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASME BPVC Section VIII, Division 2.</p>
</details>
<details><summary><h3>C. Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi mode kegagalan statik yang perlu diperiksa selain luluh menurut von Mises.</p>
<h4>Poin bahasan</h4><ul><li>Periksa luluh lokal pada daerah konsentrasi tegangan dan perubahan geometri.</li><li>Nilai kestabilan, deformasi berlebih, serta kapasitas sambungan secara terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria von Mises memperkirakan awal luluh pada material liat, tetapi bukan satu-satunya pemeriksaan desain. Komponen dapat gagal fungsi akibat deformasi berlebihan, kehilangan kestabilan, atau kerusakan sambungan sebelum tegangan ekuivalennya mencapai Sy. Penilaian perlu memasukkan kondisi tumpuan, arah beban, dan kemungkinan konsentrasi tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk geser murni, σ' = √3τ; faktor keamanan luluh n = Sy/σ'.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan τ = 70 MPa dan Sy = 240 MPa, σ' = 121,24 MPa dan n = 1,98. Latihan: τ = 50 MPa, Sy = 220 MPa; hitung σ' dan n (kunci: 86,60 MPa; 2,54).</p>
<h4>Batas Cakupan</h4><p>Nilai tegangan nominal tidak selalu mewakili tegangan puncak dekat takik, lubang, las, atau perubahan penampang.</p>
<h4>Keterkaitan</h4><p>Mode yang teridentifikasi menjadi persyaratan saat memilih produk katalog pada Subbab D.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, 10th ed.; AISC 360; AWS D1.1.</p>
</details>
<details><summary><h3>D. Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog secara kritis ketika memilih komponen yang menerima kombinasi beban.</p>
<h4>Poin bahasan</h4><ul><li>Periksa bahan, dimensi, batas beban, dan kondisi pemasangan yang dinyatakan produsen.</li><li>Hitung tegangan ekuivalen dari beban kerja sebelum membandingkannya dengan Sy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data katalog dapat mencantumkan kapasitas nominal, bukan tegangan luluh atau kapasitas untuk semua konfigurasi. Pemilihan yang dapat dipertanggungjawabkan memerlukan verifikasi bahan, geometri, kondisi tumpuan, dan faktor reduksi yang berlaku. Untuk poros bulat pejal dalam puntir, tegangan geser permukaan dapat dihitung sebelum dikonversi menjadi tegangan von Mises.</p>
<h4>Rumus &amp; prosedur</h4><p>Poros pejal: τmaks = 16T/(πd³); σ' = √3τmaks.</p>
<h4>Contoh &amp; latihan</h4><p>Poros katalog berdiameter d = 32 mm menerima T = 420 N·m. τmaks = 65,27 MPa dan σ' = 113,06 MPa; untuk Sy = 275 MPa, n = 2,43. Latihan: d = 28 mm, T = 300 N·m, Sy = 250 MPa; hitung n (kunci: τ = 69,63 MPa; σ' = 120,61 MPa; n = 2,07).</p>
<h4>Batas Cakupan</h4><p>Hitungan puntir ini mengabaikan lentur, alur pasak, sambungan, dan faktor konsentrasi tegangan.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan manual atas asumsi katalog dijelaskan pada Subbab E.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASTM A36; ASTM E8.</p>
</details>
<details><summary><h3>E. Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa hasil perangkat lunak atau lembar kerja menggunakan perhitungan sederhana yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><ul><li>Samakan satuan dan konvensi tanda sebelum menghitung tegangan ekuivalen.</li><li>Uji hasil dengan kasus sederhana yang memiliki solusi langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang membandingkan hasil analisis numerik dengan persamaan von Mises dan data masukan yang sama. Perbedaan besar dapat menunjukkan salah satuan, salah komponen tegangan, atau penggunaan teori yang tidak sesuai. Untuk tegangan normal σx dan geser τxy pada bidang, tegangan ekuivalen dapat dihitung langsung tanpa pemodelan numerik.</p>
<h4>Rumus &amp; prosedur</h4><p>σ' = √(σx² + 3τxy²); n = Sy/σ'.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σx = 80 MPa, τxy = 45 MPa, dan Sy = 260 MPa, maka σ' = √12.475 = 111,69 MPa dan n = 2,33. Latihan: σx = 60 MPa, τxy = 40 MPa, Sy = 240 MPa; tentukan σ' (kunci: 91,65 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan bidang tersebut tidak mencakup seluruh komponen tegangan tiga dimensi; gunakan persamaan umum bila keadaan tegangan lengkap tersedia.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan silang membantu menemukan kekeliruan input yang sering muncul saat pekerjaan bengkel pada Subbab F.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, 8th ed.; Gere & Goodno, Mechanics of Materials, 9th ed.</p>
</details>
<details><summary><h3>F. Kriteria Energi Distorsi Maksimum Hencky-von Mises untuk Material Liat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan penerapan kriteria von Mises dalam pengukuran, pencatatan, dan evaluasi komponen nyata.</p>
<h4>Poin bahasan</h4><ul><li>Hindari mencampur satuan tegangan atau menggunakan Sy dari bahan yang berbeda.</li><li>Jangan mengabaikan pengaruh geometri, pemasangan, dan gabungan beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan praktis kerap bermula dari pembacaan ukuran yang keliru, pencatatan torsi tanpa konversi, atau anggapan bahwa tegangan nominal sama dengan tegangan lokal. Nilai Sy harus cocok dengan spesifikasi bahan aktual; nilai kekuatan tarik Sut tidak dapat menggantikannya dalam pemeriksaan luluh von Mises.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σx dan τxy: σ' = √(σx² + 3τxy²); penerimaan luluh mensyaratkan σ' ≤ Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σx = 95 MPa, τxy = 35 MPa, dan Sy = 230 MPa, σ' = √12.700 = 112,69 MPa; n = 2,04. Latihan: σx = 70 MPa, τxy = 30 MPa, Sy = 210 MPa; hitung n (kunci: σ' = 87,18 MPa; n = 2,41).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan visual di bengkel tidak menggantikan verifikasi dimensi, mutu material, atau analisis beban yang terdokumentasi.</p>
<h4>Keterkaitan</h4><p>Gunakan daftar pemeriksaan ini bersama hasil hitungan silang dan data katalog sebelum komponen disetujui.</p>
<p><strong>Sumber:</strong> ASTM E8; ASTM A36; Shigley's Mechanical Engineering Design, 11th ed., Ch. 5.</p>
</details>
</details>
<details><summary><h2>Bab 7: Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penerapan kriteria Coulomb-Mohr pada material rapuh dengan kekuatan tarik dan tekan yang berbeda. Pembahasan bergerak dari pemilihan komponen hingga keputusan desain, dengan pemeriksaan hitung dan batas pemakaian yang dinyatakan secara eksplisit.</p>
<details><summary><h3>A. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring komponen katalog berdasarkan kekuatan tarik dan tekan yang tidak sama, lalu menilai kecocokannya terhadap keadaan tegangan kerja.</p>
<h4>Poin bahasan</h4><ul><li>Periksa bahan, proses produksi, dan arah pembebanan pada lembar data.</li><li>Gunakan kekuatan tarik dan tekan yang dapat ditelusuri ke standar uji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Coulomb-Mohr membandingkan kontribusi tegangan utama tarik terhadap kekuatan tarik ultimit dan tegangan utama tekan terhadap kekuatan tekan ultimit.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ₁ > 0 dan σ₃ < 0, 1/n = σ₁/Sut − σ₃/Suc. Gunakan nilai tegangan utama aljabar, bukan besar mutlak keduanya.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen memiliki Sut = 72 MPa, Suc = 210 MPa, σ₁ = 18 MPa, dan σ₃ = −42 MPa. Maka 1/n = 18/72 − (−42/210) = 0,45, sehingga n = 2,22. Latihan: Sut = 90 MPa, Suc = 240 MPa, σ₁ = 27 MPa, σ₃ = −48 MPa (kunci: 1/n = 0,50; n = 2,00).</p>
<h4>Batas Cakupan</h4><p>Katalog mungkin hanya mencantumkan kekuatan tekan atau nilai rata-rata. Jangan menganggapnya sebagai kekuatan desain tanpa faktor keselamatan dan verifikasi kondisi layanan.</p>
<h4>Keterkaitan</h4><p>Penyaringan ini mendahului pemeriksaan tangan pada Subbab B serta keputusan desain pada Subbab D.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM A36 dan ASTM E8 untuk konteks spesifikasi serta pengujian material.</p>
</details>
<details><summary><h3>B. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan hasil perangkat lunak atau katalog konsisten dengan perhitungan manual tegangan utama dan indeks kegagalan Coulomb-Mohr.</p>
<h4>Poin bahasan</h4><ul><li>Samakan sistem koordinat, tanda tegangan, dan satuan sebelum membandingkan hasil.</li><li>Telusuri tegangan utama dari keadaan tegangan bidang atau ruang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan independen menggunakan masukan yang sama, sehingga kesalahan tanda, satuan, atau pemilihan cabang kriteria dapat ditemukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada cabang tarik-tekan, 1/n = σ₁/Sut − σ₃/Suc. Nilai σ₁ dan σ₃ merupakan tegangan utama terbesar dan terkecil secara aljabar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sut = 105 MPa, Suc = 315 MPa, σ₁ = 35 MPa, dan σ₃ = −63 MPa, diperoleh 1/n = 35/105 + 63/315 = 0,5333; n = 1,875. Latihan: Sut = 84 MPa, Suc = 280 MPa, σ₁ = 21 MPa, σ₃ = −70 MPa (kunci: 1/n = 0,50; n = 2,00).</p>
<h4>Batas Cakupan</h4><p>Perbandingan tidak sah jika model numerik memuat konsentrasi tegangan, kontak, atau kondisi batas yang tidak termasuk hitungan tangan.</p>
<h4>Keterkaitan</h4><p>Bila selisih hasil melampaui toleransi pembulatan, teliti ulang tegangan masukan sebelum menetapkan margin desain.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Beer & Johnston, edisi ke-8.</p>
</details>
<details><summary><h3>C. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan praktik yang dapat menghasilkan penilaian aman palsu ketika komponen rapuh menerima kombinasi tarik dan tekan.</p>
<h4>Poin bahasan</h4><ul><li>Jangan memasukkan tegangan tekan sebagai bilangan positif pada cabang campuran.</li><li>Hindari menyamakan kekuatan tarik dan kekuatan tekan tanpa data pendukung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penerapan keliru terjadi ketika konvensi tanda, sifat bahan, atau kondisi beban yang mendasari kriteria diabaikan saat menghitung margin.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ₁ > 0 dan σ₃ < 0, periksa 1/n = σ₁/Sut − σ₃/Suc; hasil positif yang lebih kecil dari satu menunjukkan n > 1.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sut = 64 MPa, Suc = 192 MPa, σ₁ = 16 MPa, dan σ₃ = −32 MPa, 1/n = 0,25 + 0,167 = 0,417, jadi n ≈ 2,40. Latihan: Sut = 110 MPa, Suc = 330 MPa, σ₁ = 44 MPa, σ₃ = −66 MPa (kunci: 1/n = 0,60; n ≈ 1,67).</p>
<h4>Batas Cakupan</h4><p>Nilai n di atas satu tidak membuktikan ketahanan terhadap cacat, benturan, kelelahan, atau degradasi lingkungan; hal tersebut memerlukan evaluasi terpisah.</p>
<h4>Keterkaitan</h4><p>Temuan bengkel perlu dicatat sebagai masukan untuk revisi prosedur hitung dan inspeksi komponen.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, edisi ke-9; ASME BPVC Section VIII, Divisi 1 dan Divisi 2.</p>
</details>
<details><summary><h3>D. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan menerima, mengubah, atau menolak rancangan berdasarkan margin Coulomb-Mohr serta mutu data material.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan faktor keselamatan sasaran sesuai konsekuensi kegagalan dan ketentuan proyek.</li><li>Pilih perubahan geometri atau bahan yang mengurangi kontribusi tegangan dominan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah persetujuan teknis terdokumentasi yang menghubungkan hasil analisis, kriteria penerimaan, dan ketidakpastian data.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk cabang campuran, n = 1/(σ₁/Sut − σ₃/Suc). Rancangan memenuhi sasaran bila n sekurang-kurangnya sama dengan faktor keselamatan yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil Sut = 125 MPa, Suc = 250 MPa, σ₁ = 25 MPa, dan σ₃ = −50 MPa. Didapatkan 1/n = 0,40 dan n = 2,50; rancangan lolos sasaran n = 2,2. Latihan: Sut = 96 MPa, Suc = 288 MPa, σ₁ = 24 MPa, σ₃ = −72 MPa (kunci: n = 2,00; tidak lolos sasaran 2,1).</p>
<h4>Batas Cakupan</h4><p>Persetujuan ini hanya mencakup kegagalan statik menurut model yang dipilih, bukan umur lelah atau pertumbuhan retak.</p>
<h4>Keterkaitan</h4><p>Catat revisi bahan, geometri, beban, dan versi data agar keputusan dapat diaudit.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; AISC 360 untuk konteks desain struktur baja.</p>
</details>
<details><summary><h3>E. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi dan satuan agar perhitungan, gambar teknik, serta komunikasi antara perancang dan pelaksana tidak ambigu.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan tegangan tarik positif dan tegangan tekan negatif.</li><li>Gunakan satuan tegangan yang sama bagi kekuatan dan tegangan kerja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ₁ adalah tegangan utama aljabar terbesar, σ₃ terkecil, Sut kekuatan tarik ultimit, Suc kekuatan tekan ultimit, dan n faktor keselamatan tak berdimensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Cabang tarik-tekan: 1/n = σ₁/Sut − σ₃/Suc. Tegangan serta kedua kekuatan dapat dinyatakan dalam MPa, dengan 1 MPa = 1 N/mm².</p>
<h4>Contoh &amp; latihan</h4><p>Jika Sut = 150 MPa, Suc = 360 MPa, σ₁ = 30 MPa, dan σ₃ = −72 MPa, maka 1/n = 0,20 + 0,20 = 0,40; n = 2,50. Latihan: Sut = 100 MPa, Suc = 400 MPa, σ₁ = 20 MPa, σ₃ = −80 MPa (kunci: n = 2,50).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur MPa dengan Pa tanpa konversi; angka kekuatan harus sesuai kondisi material dan metode uji yang dinyatakan.</p>
<h4>Keterkaitan</h4><p>Definisi ini menjadi rujukan simbol bagi persamaan dan prosedur pada Subbab F dan G.</p>
<p><strong>Sumber:</strong> ASTM E8 untuk pengujian tarik; Beer & Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>F. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan kerja untuk tegangan utama campuran dan menjelaskan asumsi yang membatasi interpretasi hasil.</p>
<h4>Poin bahasan</h4><ul><li>Model menganggap material rapuh memiliki kekuatan tarik dan tekan berbeda.</li><li>Tegangan utama harus mewakili kondisi lokal yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja menggabungkan rasio tegangan utama ekstrem terhadap kekuatan ultimit sejenis pada keadaan tarik-tekan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika σ₁ > 0 dan σ₃ < 0, 1/n = σ₁/Sut − σ₃/Suc. Pada tegangan seluruhnya tarik, batasnya σ₁/Sut; pada keadaan seluruhnya tekan, batasnya |σ₃|/Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sut = 88 MPa, Suc = 220 MPa, σ₁ = 22 MPa, dan σ₃ = −55 MPa, 1/n = 0,25 + 0,25 = 0,50; n = 2. Latihan: Sut = 132 MPa, Suc = 330 MPa, σ₁ = 33 MPa, σ₃ = −66 MPa (kunci: 1/n = 0,45; n ≈ 2,22).</p>
<h4>Batas Cakupan</h4><p>Anggapan material homogen, pembebanan statik, serta data kekuatan representatif harus diperiksa. Kriteria ini bukan model patahan retak.</p>
<h4>Keterkaitan</h4><p>Pemilihan cabang persamaan dilakukan setelah tegangan utama dihitung menurut prosedur pada Subbab G.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; Gere & Goodno, Mechanics of Materials, edisi ke-9.</p>
</details>
<details><summary><h3>G. Kriteria Coulomb-Mohr untuk Material Rapuh Tarik Tekan Tak Simetris: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan kerja yang dapat diulang untuk memperoleh faktor keselamatan Coulomb-Mohr dari data material dan pembebanan.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi satuan dan konvensi tanda sebelum menentukan nilai ekstrem.</li><li>Hitung tegangan utama, pilih cabang kriteria, lalu bandingkan margin dengan sasaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian operasi dari pengumpulan data hingga dokumentasi keputusan, dengan setiap masukan dapat ditelusuri.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ₁ > 0 dan σ₃ < 0, hitung q = σ₁/Sut − σ₃/Suc, kemudian n = 1/q. Kriteria lolos bila q ≤ 1/n sasaran.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Sut = 175 MPa, Suc = 350 MPa, σ₁ = 35 MPa, dan σ₃ = −70 MPa. q = 0,20 + 0,20 = 0,40, sehingga n = 2,50. Latihan: Sut = 120 MPa, Suc = 300 MPa, σ₁ = 30 MPa, σ₃ = −60 MPa (kunci: q = 0,45; n ≈ 2,22).</p>
<h4>Batas Cakupan</h4><p>Jika tegangan utama sama-sama tarik atau sama-sama tekan, gunakan cabang tegangan sejenis, bukan persamaan campuran secara otomatis.</p>
<h4>Keterkaitan</h4><p>Simpan sumber data, kombinasi beban, hasil antara, dan asumsi agar hitungan dapat ditinjau ulang.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; ASME BPVC Section VIII, Divisi 1 dan Divisi 2.</p>
</details>
</details>
<details><summary><h2>Bab 8: Perbandingan Peta Aman Tresca dan von Mises pada Bidang Tegangan Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan batas aman Tresca dan von Mises pada bidang tegangan utama, lalu menghubungkan hasilnya dengan keputusan desain. Perbedaan prediksi ditafsirkan sebagai konsekuensi model, bukan sebagai pengganti pemeriksaan kondisi layanan dan ketentuan desain yang berlaku.</p>
<details><summary><h3>A. Perbandingan Peta Aman Tresca dan von Mises pada Bidang Tegangan Utama: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kriteria desain yang sesuai setelah kedua peta aman dibandingkan.</p>
<h4>Poin bahasan</h4><ul><li>Tresca umumnya lebih konservatif untuk logam ulet.</li><li>Von Mises mewakili energi distorsi dan lazim digunakan untuk material ulet isotropik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta aman adalah himpunan pasangan tegangan utama yang memenuhi batas luluh menurut kriteria terpilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: σ1 − σ3 ≤ Sy. Von Mises: σ' = √(σ1² − σ1σ2 + σ2²) ≤ Sy untuk tegangan bidang dengan σ3 = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 280 MPa, σ1 = 140 MPa, σ2 = 20 MPa, σ3 = 0: Tresca memberi n = 280/140 = 2,00; von Mises memberi σ' = √17200 = 131,15 MPa dan n = 2,14. Latihan: Sy = 330 MPa, σ1 = 165 MPa, σ2 = 45 MPa, σ3 = 0; tentukan n Tresca (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Pilih nilai desain berdasarkan material, ketidakpastian, konsekuensi kegagalan, dan aturan proyek; jangan menganggap selisih prediksi sebagai faktor keselamatan tambahan.</p>
<h4>Keterkaitan</h4><p>Keputusan ini menjadi dasar pemeriksaan poros, balok, dan sambungan pada bab penerapan komponen.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM A36/E8.</p>
</details>
<details><summary><h3>B. Perbandingan Peta Aman Tresca dan von Mises pada Bidang Tegangan Utama: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi agar batas kedua kriteria dapat diplot dan dibandingkan tanpa mencampur besaran.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan utama diurutkan σ1 ≥ σ2 ≥ σ3.</li><li>Semua tegangan dan kekuatan harus dinyatakan dalam satuan konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sy adalah kekuatan luluh; n menyatakan rasio kapasitas terhadap tuntutan, sedangkan σ' adalah tegangan ekuivalen von Mises.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada bidang tegangan, σ3 = 0; batas Tresca memakai rentang utama σ1 − σ3, sedangkan batas von Mises memakai σ' = √(σ1² − σ1σ2 + σ2²). Satuan keduanya sama dengan Sy, misalnya MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sy = 315 MPa, σ1 = 126 MPa, σ2 = −42 MPa, σ3 = 0, rentang Tresca 168 MPa menghasilkan n = 1,875; σ' = √22932 = 151,43 MPa memberi n ≈ 2,08. Latihan: Sy = 294 MPa, σ1 = 98 MPa, σ2 = 14 MPa, σ3 = 0; cari rentang utama (kunci: 98 MPa).</p>
<h4>Batas Cakupan</h4><p>Tanda tekan harus dipertahankan; jangan mengubah semua nilai menjadi magnitudo sebelum menentukan tegangan utama.</p>
<h4>Keterkaitan</h4><p>Notasi ini digunakan dalam persamaan, prosedur hitung, dan pembacaan grafik berikutnya.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Gere & Goodno, edisi ke-9.</p>
</details>
<details><summary><h3>C. Perbandingan Peta Aman Tresca dan von Mises pada Bidang Tegangan Utama: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memaparkan persamaan yang membentuk batas aman serta asumsi material yang mendasarinya.</p>
<h4>Poin bahasan</h4><ul><li>Tresca mengaitkan luluh dengan tegangan geser maksimum.</li><li>Von Mises mengaitkan luluh dengan energi distorsi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja mengubah keadaan tegangan menjadi ukuran pembanding terhadap Sy untuk material ulet.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan bidang, Tresca mensyaratkan σ1 − σ3 ≤ Sy. Von Mises dapat dihitung dari komponen sebagai σ' = √(σx² + 3τxy²), dengan tegangan utama diperoleh dari keadaan yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil Sy = 265 MPa, σx = 92 MPa, σy = 0, τxy = 48 MPa. Von Mises menghasilkan √(92² + 3·48²) = 124,00 MPa, sehingga n ≈ 2,14. Latihan: Sy = 310 MPa, σx = 80 MPa, τxy = 30 MPa; hitung σ' (kunci: √9100 ≈ 95,39 MPa).</p>
<h4>Batas Cakupan</h4><p>Asumsi umum meliputi material ulet homogen, isotropik, dan respons luluh yang dapat diwakili Sy; ketidakseragaman atau anisotropi memerlukan evaluasi lain.</p>
<h4>Keterkaitan</h4><p>Pemilihan kriteria mengarahkan pembacaan peta pada keadaan tegangan komponen nyata.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, edisi ke-8; Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>D. Perbandingan Peta Aman Tresca dan von Mises pada Bidang Tegangan Utama: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan perhitungan yang dapat diterapkan secara konsisten pada data desain.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan tanda dan urutan tegangan utama sebelum menguji batas.</li><li>Bandingkan faktor keamanan dari kedua kriteria.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah kekuatan luluh dibagi ukuran tegangan ekuivalen atau rentang utama yang relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiga tegangan utama, σ' = √[½((σ1−σ2)² + (σ2−σ3)² + (σ3−σ1)²)]; nVM = Sy/σ'. Untuk Tresca, nT = Sy/(σ1−σ3).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sy = 350 MPa dan (σ1, σ2, σ3) = (175, 35, −15) MPa, nT = 350/190 = 1,84; σ' = √29.100 ≈ 170,59 MPa, sehingga nVM ≈ 2,13. Latihan: Sy = 320 MPa, (σ1, σ2, σ3) = (160, 40, 0) MPa; hitung nT (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Urutan kerja: verifikasi satuan, tentukan tegangan utama, hitung ukuran ekuivalen, lalu periksa n terhadap sasaran desain.</p>
<h4>Keterkaitan</h4><p>Urutan ini mengurangi kesalahan saat mengevaluasi tegangan gabungan pada poros atau balok.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, edisi ke-9; AISC 360.</p>
</details>
<details><summary><h3>E. Perbandingan Peta Aman Tresca dan von Mises pada Bidang Tegangan Utama: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca batas peta secara benar tanpa mencampur kurva, sumbu, dan konvensi tanda.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi skala sumbu σ1 dan σ2 serta nilai Sy yang dipakai.</li><li>Daerah di dalam kurva memenuhi kriteria yang diplot.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta aman menggambarkan kombinasi tegangan yang tidak melampaui batas luluh menurut model tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada bidang σ3 = 0, batas Tresca membentuk sisi-sisi poligonal dari |σ1| ≤ Sy dan |σ2| ≤ Sy serta |σ1−σ2| ≤ Sy; von Mises mengikuti σ1² − σ1σ2 + σ2² = Sy².</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 240 MPa, σ1 = 96 MPa, σ2 = 24 MPa, σ3 = 0, nT = 240/96 = 2,50; σ' = √7488 ≈ 86,53 MPa, sehingga nVM ≈ 2,77. Latihan: Sy = 270 MPa, σ1 = 90 MPa, σ2 = 30 MPa, σ3 = 0; hitung nVM (kunci: 270/√6300 ≈ 3,40).</p>
<h4>Batas Cakupan</h4><p>Periksa apakah grafik memakai tegangan ternormalisasi, apakah tekan bernilai negatif, dan apakah batas menunjukkan luluh awal atau faktor keamanan tertentu.</p>
<h4>Keterkaitan</h4><p>Pembacaan peta melengkapi perhitungan numerik dan mendukung dokumentasi keputusan desain.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII, Divisions 1 dan 2; AWS D1.1.</p>
</details>
</details>
<details><summary><h2>Bab 9: Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tingkat konservatisme kriteria kegagalan statik dan dampaknya terhadap dimensi serta pemilihan komponen. Setiap keputusan ukuran perlu ditautkan dengan material, keadaan tegangan, batas aman, dan pemeriksaan yang dapat ditelusuri.</p>
<details><summary><h3>A. Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan perhitungan agar pilihan kriteria dan ukuran komponen konsisten dengan sifat material serta tegangan yang bekerja.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan material ulet atau rapuh dan ambil sifat tarik maupun tekan yang relevan.</li><li>Hitung tegangan utama; evaluasi kriteria yang sesuai, lalu ubah hasilnya menjadi ukuran atau faktor keamanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konservatisme menyatakan kecenderungan suatu kriteria memprediksi kegagalan lebih awal dibandingkan kriteria lain untuk keadaan tegangan dan material yang sama. Rankine membatasi tegangan utama tarik dan tekan secara terpisah; penerapannya memerlukan Sut serta Suc.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ1 ≤ Sut dan σ3 ≥ −Suc. Untuk tegangan proporsional dengan faktor keamanan n, syaratnya nσ1 ≤ Sut dan −nσ3 ≤ Suc bila tegangan terkait bertanda tarik dan tekan.</p>
<h4>Contoh &amp; latihan</h4><p>Poros rapuh memiliki Sut = 250 MPa, Suc = 150 MPa, σ1 = 120 MPa, dan σ3 = −40 MPa. Batas tarik memberi n = 250/120 = 2,08; batas tekan memberi n = 150/40 = 3,75. Nilai pengendali 2,08. Latihan: Sut = 200 MPa, Suc = 120 MPa, σ1 = 80 MPa, σ3 = −30 MPa; tentukan n minimum (kunci: min(2,50; 4,00) = 2,50).</p>
<h4>Batas Cakupan</h4><p>Jangan menyamakan kekuatan tarik dan tekan untuk bahan rapuh. Perhitungan ini tidak menggantikan pemeriksaan tekuk, sambungan, atau batas layanan.</p>
<h4>Keterkaitan</h4><p>Nilai n pengendali dapat dipakai untuk memperbesar diameter atau mengubah geometri, kemudian diverifikasi terhadap standar dan kondisi pemasangan.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASTM E8 untuk pengujian tarik.</p>
</details>
<details><summary><h3>B. Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan tabel dan diagram kriteria dengan benar sebelum menetapkan dimensi komponen ulet.</p>
<h4>Poin bahasan</h4><ul><li>Periksa satuan, konvensi tanda, kondisi pembebanan, dan definisi kekuatan luluh pada sumber data.</li><li>Bedakan kurva Tresca yang bersudut dari batas von Mises yang melengkung; jangan membaca skala tanpa memeriksa legenda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Teori tegangan geser maksimum Tresca, juga dikenal sebagai Guest, menganggap luluh mulai terjadi ketika tegangan geser maksimum mencapai setengah kekuatan luluh tarik. Pada tegangan utama, rentang terbesar antara pasangan tegangan menentukan responsnya.</p>
<h4>Rumus &amp; prosedur</h4><p>τmaks = (σ1 − σ3)/2 ≤ Sy/2; n = Sy/(σ1 − σ3); Sys = 0,50·Sy. Ambil nilai terbesar di antara selisih pasangan tegangan utama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 300 MPa, σ1 = 110 MPa dan σ3 = −70 MPa, τmaks = 90 MPa, sedangkan Sy/2 = 150 MPa. Faktor keamanan n = 300/180 = 1,67. Latihan: Sy = 280 MPa, σ1 = 95 MPa, σ3 = −45 MPa; hitung n Tresca (kunci: 280/140 = 2,00).</p>
<h4>Batas Cakupan</h4><p>Tabel kekuatan luluh harus sesuai kondisi material, perlakuan, dan ketebalan. Tresca cenderung memberi prediksi lebih konservatif daripada von Mises untuk banyak keadaan tegangan ulet, tetapi bukan pengganti data material.</p>
<h4>Keterkaitan</h4><p>Selisih tegangan utama yang terbaca dari analisis dapat dipetakan ke batas luluh untuk memperoleh ukuran awal poros atau balok.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, 8th ed.; Gere & Goodno, Mechanics of Materials, 9th ed.; ASTM A36.</p>
</details>
<details><summary><h3>C. Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan ukuran berdasarkan batas luluh yang dipilih serta menafsirkan faktor keamanan tanpa mencampuradukkan kriteria.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan sifat material dan keadaan tegangan yang sepadan dengan model perhitungan.</li><li>Bandingkan tegangan ekuivalen dengan Sy; ukuran memenuhi syarat bila nilai desain tidak melampaui batas yang diizinkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Energi distorsi maksimum, atau Hencky-von Mises, mereduksi keadaan tegangan menjadi satu tegangan ekuivalen untuk menilai luluh bahan ulet. Batas aman bergantung pada kekuatan luluh dan faktor keamanan yang ditetapkan untuk penggunaan terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>σ′ = √(σx² + 3τxy²) untuk tegangan bidang dengan σy = 0; n = Sy/σ′; Sys = 0,577·Sy. Bentuk tegangan utama dua sumbu: σ′ = √(σ1² − σ1σ2 + σ2²).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sy = 360 MPa, σx = 150 MPa, dan τxy = 80 MPa, σ′ = √(22.500 + 19.200) = 204,2 MPa; n = 360/204,2 = 1,76. Latihan: Sy = 325 MPa, σx = 120 MPa, τxy = 70 MPa; cari n (kunci: σ′ = √29.100 = 170,6 MPa; n = 1,91).</p>
<h4>Batas Cakupan</h4><p>Persamaan dua komponen tersebut mengandaikan σy = 0 dan kondisi tegangan bidang. Nilai n yang memadai tetap harus ditentukan menurut ketidakpastian, konsekuensi kegagalan, serta ketentuan proyek.</p>
<h4>Keterkaitan</h4><p>Untuk komponen ulet, ukuran yang memenuhi batas von Mises dapat dibandingkan dengan hasil Tresca sebagai pemeriksaan konservatisme.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; Hibbeler, Mechanics of Materials, 10th ed.</p>
</details>
<details><summary><h3>D. Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan kriteria kegagalan dengan mode yang mungkin terjadi pada material rapuh dan komponen nyata.</p>
<h4>Poin bahasan</h4><ul><li>Periksa kegagalan tarik, remuk tekan, luluh geser, dan deformasi berlebihan sesuai material serta geometri.</li><li>Jangan menganggap satu kriteria mencakup seluruh risiko komponen atau sambungan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Coulomb-Mohr memperhitungkan perbedaan kekuatan tarik dan tekan pada material rapuh. Untuk tegangan utama campuran dengan σ1 positif dan σ3 negatif, kontribusi kedua sisi kekuatan menentukan batas aman.</p>
<h4>Rumus &amp; prosedur</h4><p>σ1/Sut − σ3/Suc = 1/n, untuk σ1 > 0 dan σ3 < 0. Rankine juga dapat dipakai sebagai pembanding batas tegangan utama, tetapi tidak memodelkan interaksi tarik-tekan dengan bentuk yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Bahan memiliki Sut = 420 MPa, Suc = 600 MPa, σ1 = 90 MPa, dan σ3 = −60 MPa. Maka 1/n = 90/420 + 60/600 = 0,3143, sehingga n = 3,18. Latihan: Sut = 360 MPa, Suc = 540 MPa, σ1 = 72 MPa, σ3 = −54 MPa; hitung n (kunci: 1/n = 0,30; n = 3,33).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini tidak memprediksi perambatan retak, kelelahan, atau creep. Retak dan cacat harus ditangani dengan metode khusus di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Pada balok dan sambungan, evaluasi tegangan lokal serta konsentrasi geometri agar mode tarik atau tekan yang mengendalikan tidak terlewat.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; AWS D1.1 untuk sambungan las; ASME BPVC Sec VIII Div 1/2.</p>
</details>
<details><summary><h3>E. Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih komponen katalog yang memenuhi kebutuhan desain setelah hasil analisis dibandingkan dengan data pabrikan.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan material, kelas, ukuran, kondisi tumpuan, dan kapasitas yang dinyatakan pabrikan.</li><li>Periksa apakah nilai katalog berupa beban kerja, beban ultimit, atau kapasitas nominal sebelum menerapkannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog adalah pencocokan kebutuhan mekanis hasil perhitungan dengan kapasitas produk yang terdokumentasi. Kesesuaian tidak hanya ditentukan oleh diameter, tetapi juga oleh bahan, sambungan, kondisi pemasangan, dan aturan penggunaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Saint-Venant, ε1 = (σ1 − νσ2)/E dalam kondisi tegangan bidang dengan σ3 = 0. Bandingkan regangan normal terbesar dengan Sy/E sebagai pendekatan batas luluh uniaxial; gunakan data elastisitas dan kekuatan material yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Pada pelat katalog dengan E = 200 GPa, ν = 0,29, Sy = 250 MPa, σ1 = 100 MPa, dan σ2 = 20 MPa, ε1 = (100 − 5,8)/200.000 = 0,000471. Batas Sy/E = 0,00125, sehingga rasio batas terhadap respons = 2,65. Latihan: E = 190 GPa, ν = 0,28, Sy = 240 MPa, σ1 = 84 MPa, σ2 = 15 MPa; tentukan rasio (kunci: ε1 = 0,000420; Sy/E = 0,001263; rasio ≈ 3,01).</p>
<h4>Batas Cakupan</h4><p>Pendekatan Saint-Venant berbasis regangan normal maksimum tidak selalu mewakili luluh logam ulet pada geser gabungan. Ikuti batas kapasitas, faktor reduksi, dan petunjuk pemasangan katalog.</p>
<h4>Keterkaitan</h4><p>Komponen terpilih perlu diuji lagi terhadap tegangan aktual pada poros, balok, atau sambungan, bukan hanya terhadap angka kapasitas umum.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, 10th ed.; ASTM E8; AISC 360.</p>
</details>
<details><summary><h3>F. Sifat Konservatif Tiap Kriteria dan Konsekuensinya pada Ukuran Komponen: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan hasil perangkat lunak atau lembar kerja sejalan dengan evaluasi independen dan asumsi kriteria yang digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan tegangan utama, tegangan ekuivalen, serta faktor keamanan dengan perhitungan manual sederhana.</li><li>Telusuri satuan, tanda, kondisi batas, dan titik evaluasi jika hasil berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi terpisah terhadap model, masukan, dan hasil desain. Perbandingan Tresca dengan von Mises pada bahan ulet dapat mengungkap salah baca tegangan utama atau penerapan batas luluh yang tidak tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: n = Sy/(σ1 − σ3). Von Mises tiga sumbu: σ′ = √[σ1² + σ2² + σ3² − σ1σ2 − σ2σ3 − σ3σ1], lalu n = Sy/σ′. Sys = 0,577·Sy untuk batas geser luluh von Mises.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Sy = 310 MPa dan tegangan utama 130, 25, serta −55 MPa, σ′ = √25.825 = 160,7 MPa, sehingga n von Mises = 2,30. Tresca memberi n = 310/185 = 1,68. Latihan: Sy = 270 MPa, σ1 = 88 MPa, σ2 = 12 MPa, σ3 = −38 MPa; hitung n von Mises (kunci: σ′ = √12.076 = 109,9 MPa; n ≈ 2,82).</p>
<h4>Batas Cakupan</h4><p>Perbedaan kedua hasil bukan otomatis kesalahan: Tresca umumnya lebih konservatif bagi logam ulet. Pastikan tegangan berasal dari lokasi dan kombinasi beban yang sama.</p>
<h4>Keterkaitan</h4><p>Untuk poros, bandingkan tegangan akibat lentur dan torsi; untuk balok atau sambungan, pastikan tegangan lokal tidak disamarkan oleh nilai rata-rata.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; Gere & Goodno, Mechanics of Materials, 9th ed.; ASME BPVC Sec VIII Div 2.</p>
</details>
</details>
<details><summary><h2>Bab 10: Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun cara memilih kriteria kegagalan statik berdasarkan sifat material, keadaan tegangan, dan fungsi komponen. Setiap keputusan perlu ditopang pemeriksaan hitungan, data material yang sesuai, serta batas pemakaian yang dinyatakan dengan jelas.</p>
<details><summary><h3>A. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan mode kegagalan yang menjadi dasar pemilihan kriteria, bukan sekadar memilih persamaan yang paling mudah dihitung.</p>
<h4>Poin bahasan</h4><ul><li>Material ulet umumnya diperiksa terhadap luluh menggunakan Tresca atau von Mises.</li><li>Material rapuh perlu diperiksa terhadap batas tarik dan tekan, misalnya dengan Rankine atau Coulomb-Mohr.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah respons yang membatasi fungsi komponen, seperti luluh plastis pada baja ulet atau pecah pada besi tuang rapuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ₁ ≤ Sut dan σ₃ ≥ −Suc. Untuk keadaan campuran tarik-tekan, Coulomb-Mohr: σ₁/Sut − σ₃/Suc = 1/n, dengan σ₁ > 0 dan σ₃ < 0.</p>
<h4>Contoh &amp; latihan</h4><p>Besi tuang dengan Sut = 180 MPa, Suc = 600 MPa, σ₁ = 60 MPa, dan σ₃ = −240 MPa memberi 60/180 − (−240/600) = 0,733, sehingga n = 1/0,733 = 1,36. Latihan: σ₁ = 45 MPa, σ₃ = −150 MPa, Sut = 150 MPa, Suc = 500 MPa; hitung n (kunci: 1,67).</p>
<h4>Batas Cakupan</h4><p>Kriteria statik ini tidak menilai kelelahan, retak, atau creep; nilai kekuatan harus sesuai kondisi material dan proses produksi.</p>
<h4>Keterkaitan</h4><p>Pilihan mode gagal menjadi masukan bagi spesifikasi material dan pemeriksaan komponen pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASTM A36; ASTM E8.</p>
</details>
<details><summary><h3>B. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan kriteria kegagalan dengan data katalog sebelum menetapkan ukuran atau kelas komponen siap pakai.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan katalog menyebut mutu, kondisi perlakuan, geometri, dan dasar nilai kekuatan.</li><li>Untuk komponen ulet, bandingkan tegangan ekuivalen dengan kekuatan luluh yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog adalah pencocokan kebutuhan desain dengan kapasitas terbitan pabrikan, setelah satuan, faktor layanan, dan batas penggunaan diverifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bahan ulet dengan pendekatan von Mises pada tegangan bidang, σ′ = √(σx² + 3τxy²), lalu n = Sy/σ′.</p>
<h4>Contoh &amp; latihan</h4><p>Baut baja dengan Sy = 420 MPa menerima σx = 72 MPa dan τxy = 38 MPa. Maka σ′ = √(72² + 3·38²) = 97,55 MPa dan n = 4,31. Latihan: Sy = 360 MPa, σx = 55 MPa, τxy = 24 MPa; tentukan σ′ (kunci: 69,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Kapasitas katalog tidak otomatis berlaku untuk eksentrisitas, konsentrasi tegangan lokal, atau sambungan yang berbeda dari konfigurasi pabrikan.</p>
<h4>Keterkaitan</h4><p>Hasil penyaringan katalog perlu diuji mandiri dengan hitungan tangan dan asumsi beban yang sama.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; ASME BPVC Sec VIII Div 1; ASTM E8.</p>
</details>
<details><summary><h3>C. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji konsistensi pilihan kriteria melalui perhitungan independen dan pemeriksaan satuan serta tanda tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Hitung tegangan utama atau komponen tegangan dari model beban yang sama.</li><li>Bandingkan hasil dua kriteria yang sesuai dengan perilaku material.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi hasil desain melalui jalur hitung kedua yang tidak bergantung pada keluaran perangkat lunak atau tabel katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: τmaks = (σ₁ − σ₃)/2 ≤ Sy/2; faktor keamanan n = Sy/(σ₁ − σ₃), dengan Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk baja dengan Sy = 300 MPa, σ₁ = 125 MPa, dan σ₃ = −35 MPa, n Tresca = 300/(125 − (−35)) = 1,875. Latihan: Sy = 270 MPa, σ₁ = 96 MPa, σ₃ = −24 MPa; hitung n (kunci: 2,25).</p>
<h4>Batas Cakupan</h4><p>Kesepakatan dua hitungan tidak membuktikan bahwa model beban atau sifat material yang dimasukkan sudah benar.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan numerik ini membantu menemukan salah penerapan yang sering muncul saat hasil dihitung atau diperiksa di bengkel.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, 10th ed.; Beer & Johnston, 8th ed.; Shigley's Mechanical Engineering Design, 11th ed., Ch. 5.</p>
</details>
<details><summary><h3>D. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah penggunaan kriteria dan data kekuatan yang tidak sepadan dengan bahan serta keadaan tegangan aktual.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan kekuatan luluh dengan kekuatan tarik ultimit.</li><li>Jangan mengabaikan tegangan tekan pada material rapuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika asumsi kriteria, nilai kekuatan, atau kondisi batas hitungan tidak mewakili komponen yang dibuat dan dipasang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Rankine, pemeriksaan perlu mencakup σ₁ ≤ Sut dan σ₃ ≥ −Suc; tanda negatif menunjukkan tegangan tekan dalam konvensi tarik positif.</p>
<h4>Contoh &amp; latihan</h4><p>Bahan rapuh dengan Sut = 95 MPa dan Suc = 285 MPa mengalami σ₁ = 80 MPa serta σ₃ = −310 MPa. Tarik lolos, tetapi tekan gagal karena −310 < −285 MPa. Latihan: Suc = 240 MPa dan σ₃ = −220 MPa; apakah syarat tekan lolos? (kunci: ya, −220 ≥ −240 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan sederhana ini tidak menggantikan inspeksi dimensi, kualitas sambungan, atau verifikasi cacat produksi.</p>
<h4>Keterkaitan</h4><p>Daftar kesalahan menjadi bahan koreksi sebelum keputusan desain akhir disahkan.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, 9th ed.; ASTM A36; ASTM E8.</p>
</details>
<details><summary><h3>E. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan keputusan desain yang dapat ditelusuri dari mode gagal, sifat bahan, dan keadaan tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Pilih kriteria berdasarkan perilaku material, bukan kebiasaan menghitung semata.</li><li>Nyatakan faktor keamanan dan sumber nilai kekuatan secara eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penetapan kriteria penerimaan, bahan, dan dimensi yang disertai dasar teknis serta batas penerapannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bahan ulet, von Mises: σ′ = √(σ₁² − σ₁σ₂ + σ₂²), dengan n = Sy/σ′ dan Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat ulet dengan Sy = 250 MPa, σ₁ = 110 MPa, dan σ₂ = 30 MPa menghasilkan σ′ = √(12100 − 3300 + 900) = 98,5 MPa; n = 2,54. Latihan: Sy = 330 MPa, σ₁ = 84 MPa, σ₂ = 21 MPa; hitung σ′ (kunci: 75,72 MPa).</p>
<h4>Batas Cakupan</h4><p>Keputusan statik tidak mencakup penurunan kapasitas akibat siklus beban, perambatan retak, maupun deformasi jangka panjang.</p>
<h4>Keterkaitan</h4><p>Alasan teknis perlu didukung notasi dan satuan yang tidak ambigu dalam gambar maupun lembar perhitungan.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; AISC 360; ASME BPVC Sec VIII Div 2.</p>
</details>
<details><summary><h3>F. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol agar pembaca dapat mengulang perhitungan tanpa menebak konvensi atau satuan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σ untuk tegangan normal dan τ untuk tegangan geser.</li><li>Bedakan Sy, Sut, dan Suc sebagai luluh, tarik ultimit, dan tekan ultimit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi teknik adalah sistem lambang dan satuan yang menjelaskan besaran, arah, serta sifat material dalam analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk geser murni pada bahan ulet, von Mises memberi σ′ = √3·|τxy|; faktor keamanan n = Sy/σ′.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sy = 315 MPa dan τxy = 42 MPa, σ′ = √3·42 = 72,7 MPa, sehingga n = 4,33. Latihan: Sy = 280 MPa dan τxy = 35 MPa; hitung σ′ (kunci: 60,6 MPa).</p>
<h4>Batas Cakupan</h4><p>Satuan MPa setara dengan N/mm²; pencampuran dimensi dalam satu lembar hitung dapat menghasilkan keluaran yang tampak wajar tetapi keliru.</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten memudahkan penerapan persamaan kerja beserta asumsi validitasnya.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, 8th ed.; Hibbeler, Mechanics of Materials, 10th ed.; ASTM E8.</p>
</details>
<details><summary><h3>G. Pemilihan Kriteria menurut Jenis Material dan Keadaan Tegangan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum persamaan yang dipakai dalam evaluasi statik serta menyatakan asumsi yang membatasi pemakaiannya.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan keadaan tegangan utama yang benar untuk kriteria terpilih.</li><li>Pastikan bahan dan tingkat beban sesuai asumsi elastisitas serta homogenitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan kuantitatif untuk membandingkan keadaan tegangan komponen dengan batas kekuatan material yang relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca memakai n = Sy/(σ₁ − σ₃); von Mises memakai n = Sy/σ′. Untuk Coulomb-Mohr pada σ₁ > 0 dan σ₃ < 0, σ₁/Sut − σ₃/Suc = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Bahan ulet dengan Sy = 225 MPa, σ₁ = 90 MPa, dan σ₃ = −30 MPa memberi n Tresca = 225/120 = 1,875. Latihan: Sy = 240 MPa, σ₁ = 75 MPa, σ₃ = −25 MPa; tentukan n (kunci: 2,40).</p>
<h4>Batas Cakupan</h4><p>Persamaan tersebut mengandaikan data kekuatan mewakili material dan tegangan yang dihitung mencerminkan pembebanan statik; efek dinamik tidak tercakup.</p>
<h4>Keterkaitan</h4><p>Penerapan yang terdokumentasi menutup alur pemilihan dari identifikasi mode gagal hingga justifikasi desain.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, 11th ed., Ch. 5; Gere & Goodno, Mechanics of Materials, 9th ed.; AWS D1.1.</p>
</details>
</details>
<details><summary><h2>Bab 11: Penerapan Kriteria pada Poros dengan Lentur dan Torsi Gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kriteria kegagalan statik pada poros yang menerima lentur dan torsi secara bersamaan. Urutan pembahasan bergerak dari pemeriksaan praktik bengkel hingga prosedur hitung untuk mendukung keputusan desain yang dapat ditelusuri.</p>
<details><summary><h3>A. Penerapan Kriteria pada Poros dengan Lentur dan Torsi Gabungan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan yang dapat membuat pemeriksaan kekuatan poros tidak mewakili kondisi kerjanya.</p>
<h4>Poin bahasan</h4><ul><li>Periksa satuan momen dan diameter sebelum menghitung tegangan.</li><li>Jangan membandingkan tegangan ekuivalen dengan kekuatan luluh tanpa faktor keamanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk poros bulat pejal, lentur menghasilkan tegangan normal dan torsi menghasilkan tegangan geser; keduanya harus dievaluasi sebagai keadaan tegangan gabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan tegangan lentur σx dan geser τxy, kriteria von Mises untuk tegangan bidang ialah σ' = √(σx² + 3τxy²), lalu n = Sy/σ'.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σx = 84 MPa, τxy = 36 MPa, dan Sy = 250 MPa, σ' = √(7.056 + 3.888) = 104,61 MPa dan n = 2,39. Latihan: σx = 70 MPa, τxy = 30 MPa, Sy = 210 MPa; tentukan σ' (kunci: 87,18 MPa).</p>
<h4>Batas Cakupan</h4><p>Model ini mengandaikan bahan ulet, respons elastis, dan tegangan nominal pada penampang; konsentrasi tegangan perlu dinilai terpisah.</p>
<h4>Keterkaitan</h4><p>Kesalahan memakai hanya tegangan lentur dapat dihindari dengan menggabungkan kontribusi torsi sebelum menetapkan ukuran poros.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8.</p>
</details>
<details><summary><h3>B. Penerapan Kriteria pada Poros dengan Lentur dan Torsi Gabungan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan dasar pemilihan kriteria dan keputusan ukuran poros berdasarkan jenis bahan serta hasil pemeriksaan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk baja ulet, Tresca memberi batas konservatif terhadap awal luluh.</li><li>Catat faktor keamanan dan kriteria yang mendasari keputusan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir menerima geometri hanya bila tegangan hasil gabungan memenuhi batas material dengan faktor keamanan yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca mensyaratkan τmaks = (σ1 − σ3)/2 ≤ Sy/2; faktor keamanannya n = Sy/(σ1 − σ3), dengan Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Pada σx = 96 MPa dan τxy = 40 MPa, tegangan utama ekstrem adalah 110,48 MPa dan −14,48 MPa. Untuk Sy = 310 MPa, n = 310/124,96 = 2,48. Latihan: σ1 = 125 MPa, σ3 = −25 MPa, Sy = 300 MPa; cari n (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Tresca sesuai untuk penilaian luluh bahan ulet; kriteria ini tidak menggantikan verifikasi deformasi, sambungan, atau kestabilan.</p>
<h4>Keterkaitan</h4><p>Bila bahan rapuh, pertimbangkan kuat tarik dan kuat tekan secara terpisah melalui Rankine atau Coulomb-Mohr, bukan hanya batas luluh.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, edisi ke-8; Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>C. Penerapan Kriteria pada Poros dengan Lentur dan Torsi Gabungan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol dan satuan agar perhitungan serta komunikasi antarperancang dan bengkel tidak ambigu.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan MPa untuk tegangan dan N·mm untuk momen bila dimensi dinyatakan dalam mm.</li><li>Tandai tegangan tarik positif dan tegangan tekan negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ1, σ2, dan σ3 menyatakan tegangan utama berurutan dari terbesar hingga terkecil; Sy adalah kekuatan luluh tarik bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan Rankine, syaratnya σ1 ≤ Sut dan σ3 ≥ −Suc. Faktor keamanan terhadap tarik dapat dinyatakan n = Sut/σ1 bila σ1 positif.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σ1 = 132 MPa, σ3 = −48 MPa, Sut = 400 MPa, dan Suc = 260 MPa. Pemeriksaan memberi 132 ≤ 400 dan −48 ≥ −260, sehingga kedua batas terpenuhi. Latihan: σ1 = 155 MPa, σ3 = −60 MPa, Sut = 350 MPa, Suc = 240 MPa; apakah syarat Rankine terpenuhi? (kunci: ya).</p>
<h4>Batas Cakupan</h4><p>Notasi ini tidak menetapkan nilai sifat bahan; nilainya harus diambil dari spesifikasi material dan kondisi pasokan yang sesuai.</p>
<h4>Keterkaitan</h4><p>Pencatatan konsisten memungkinkan nilai dari analisis poros dibandingkan dengan data uji tanpa mencampur kekuatan luluh dan kekuatan tarik.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; ASTM A36; ASTM E8.</p>
</details>
<details><summary><h3>D. Penerapan Kriteria pada Poros dengan Lentur dan Torsi Gabungan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan persamaan kerja yang sesuai untuk menilai poros berdasarkan keadaan tegangan dan karakter bahan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan tegangan utama untuk kriteria berbasis tegangan normal.</li><li>Pastikan bahan, pembebanan, dan asumsi elastis sesuai dengan kriteria terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Coulomb-Mohr membandingkan tegangan utama tarik dan tekan terhadap kekuatan tarik serta tekan material rapuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ1 > 0 dan σ3 < 0, Coulomb-Mohr memenuhi σ1/Sut − σ3/Suc = 1/n. Untuk keadaan lain, gunakan cabang kriteria yang sesuai, bukan persamaan campuran ini.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σ1 = 90 MPa, σ3 = −30 MPa, Sut = 180 MPa, dan Suc = 300 MPa, 1/n = 0,50 + 0,10 = 0,60, sehingga n = 1,67. Latihan: σ1 = 72 MPa, σ3 = −24 MPa, Sut = 144 MPa, Suc = 240 MPa; tentukan n (kunci: 1,67).</p>
<h4>Batas Cakupan</h4><p>Persamaan tersebut ditujukan bagi material rapuh pada kombinasi tarik-tekan yang dinyatakan; bukan model kelelahan atau pertumbuhan retak.</p>
<h4>Keterkaitan</h4><p>Pada poros dari bahan rapuh, lentur dapat menimbulkan tarik di satu sisi dan tekan di sisi berlawanan, sehingga kedua kekuatan perlu diperiksa.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials, edisi ke-9; Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>E. Penerapan Kriteria pada Poros dengan Lentur dan Torsi Gabungan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur hitung yang dapat diulang untuk mengevaluasi poros bulat pejal di bawah lentur dan torsi.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan penampang kritis serta momen lentur dan torsi pada penampang itu.</li><li>Hitung tegangan, pilih kriteria, lalu bandingkan faktor keamanan dengan sasaran desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur dimulai dari beban dan geometri, kemudian mengubahnya menjadi komponen tegangan sebelum pemeriksaan kegagalan statik.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk poros pejal berdiameter d, σx = 32M/(πd³) dan τxy = 16T/(πd³). Untuk bahan ulet dengan von Mises, σ' = √(σx² + 3τxy²), n = Sy/σ', dan Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil d = 42 mm, M = 0,72 kN·m, T = 0,36 kN·m, dan Sy = 280 MPa. Diperoleh σx = 98,95 MPa, τxy = 24,74 MPa, σ' = 107,87 MPa, serta n = 2,59. Latihan: σx = 88 MPa, τxy = 26 MPa; hitung σ' (kunci: 98,87 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus mengandaikan poros pejal, penampang bulat, dan tegangan elastis nominal; alur pasak atau perubahan diameter dapat menaikkan tegangan lokal.</p>
<h4>Keterkaitan</h4><p>Jika faktor keamanan tidak memadai, revisi diameter atau geometri, lalu ulangi pemeriksaan dengan beban dan sifat material yang sama.</p>
<p><strong>Sumber:</strong> Shigley's Mechanical Engineering Design, edisi ke-11, Bab 5; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
</details>
<details><summary><h2>Bab 12: Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemeriksaan statik pada balok dan pelat berlubang, dengan perhatian pada tegangan lokal, asumsi model, serta pemilihan komponen. Hasil hitung perlu ditafsirkan bersama batas material, mutu sambungan, dan data pabrikan.</p>
<details><summary><h3>A. Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan model tegangan yang sesuai sebelum kriteria kegagalan diterapkan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk balok, hitung tegangan lentur dari momen dan modulus penampang; periksa pula geser bila relevan.</li><li>Di tepi lubang, gunakan tegangan lokal, bukan tegangan nominal saja; faktor konsentrasi bergantung geometri dan pembebanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan nominal ialah nilai dari model penampang tanpa gangguan geometri; tegangan lokal memperhitungkan pengaruh lubang.</p>
<h4>Rumus &amp; prosedur</h4><p>σx = M y/I; untuk keadaan tegangan bidang, σ1, σ3 diperoleh dari σx, σy, dan τxy. Rankine mensyaratkan σ1 ≤ Sut dan σ3 ≥ −Suc. Asumsi: elastisitas linier, material homogen, serta geometri dan beban terdefinisi.</p>
<h4>Contoh &amp; latihan</h4><p>Balok dengan σx = 80 MPa dan τxy = 30 MPa memiliki σ' von Mises = √(80² + 3·30²) = 95,4 MPa. Latihan: σx = 60 MPa, τxy = 20 MPa; cari σ'. (kunci: 69,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Model ini tidak mewakili plastisitas luas, retak, kelelahan, atau creep; tegangan di sudut tajam dapat bergantung pada idealisasi geometri.</p>
<h4>Keterkaitan</h4><p>Lanjutkan dengan prosedur hitung agar tegangan nominal dan lokal tidak tertukar.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; Beer & Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>B. Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan evaluasi yang dapat diperiksa ulang untuk komponen bertegangan gabungan.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan beban, tumpuan, dimensi, bahan, lalu cari lokasi kritis pada penampang dan sekitar lubang.</li><li>Hitung komponen tegangan, bentuk tegangan utama, pilih kriteria sesuai perilaku bahan, kemudian evaluasi faktor keamanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik kritis adalah lokasi yang menghasilkan ukuran kegagalan terbesar menurut kriteria yang dipilih, bukan selalu lokasi momen maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bahan ulet, Tresca memakai n = Sy/(σ1 − σ3), dengan Sys = 0,50·Sy; von Mises memakai σ' = √(σ1² − σ1σ2 + σ2²), n = Sy/σ', dan Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Sy = 250 MPa serta σ1 = 120 MPa dan σ3 = −40 MPa, n Tresca = 250/160 = 1,56. Latihan: Sy = 300 MPa, selisih tegangan utama 150 MPa; tentukan n Tresca. (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Nilai faktor konsentrasi harus sesuai bentuk lubang, rasio dimensi, dan jenis pembebanan; jangan mengalikan tegangan dua kali dengan faktor yang sama.</p>
<h4>Keterkaitan</h4><p>Sesudah hitung, verifikasi parameter geometri melalui tabel atau grafik yang berlaku.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>C. Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data konsentrasi tegangan dan sifat bahan secara konsisten dengan konvensi sumbernya.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi rasio geometri pada sumbu grafik, misalnya diameter lubang terhadap lebar pelat, sebelum mengambil faktor.</li><li>Periksa apakah tabel menyajikan tegangan nominal, tegangan puncak elastis, satuan, kondisi tepi, serta jenis beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor konsentrasi tegangan Kt adalah perbandingan tegangan elastis maksimum lokal dengan tegangan nominal yang didefinisikan sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>σlokal = Ktσnom untuk besaran nominal yang cocok dengan definisi Kt. Untuk lembaran tarik berhingga, pastikan penggunaan lebar bruto atau netto mengikuti keterangan grafik.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σnom = 50 MPa dan Kt = 2,4, σlokal = 120 MPa. Latihan: σnom = 42 MPa, Kt = 1,8; tentukan σlokal. (kunci: 75,6 MPa).</p>
<h4>Batas Cakupan</h4><p>Kt elastis bukan faktor reduksi kekuatan dan tidak dengan sendirinya memprediksi tegangan setelah luluh; interpolasi hanya layak dalam rentang data.</p>
<h4>Keterkaitan</h4><p>Nilai lokal yang diperoleh menjadi masukan pemeriksaan batas aman pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Peterson’s Stress Concentration Factors, edisi ke-4; ASTM A36 dan ASTM E8/E8M untuk identifikasi bahan serta uji tarik.</p>
</details>
<details><summary><h3>D. Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan tuntutan tegangan dengan kapasitas bahan menggunakan kriteria yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Untuk material ulet, nilai von Mises atau Tresca dibandingkan dengan tegangan luluh yang relevan.</li><li>Bagi material rapuh, periksa batas tarik dan tekan secara terpisah; jangan menganggap kekuatan tarik dan tekan sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n menyatakan rasio kapasitas yang dipakai terhadap tuntutan menurut kriteria tertentu, dengan basis desain yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kondisi σ1 > 0 dan σ3 < 0, Coulomb-Mohr memberi σ1/Sut − σ3/Suc = 1/n. Rankine memeriksa σ1 ≤ Sut dan σ3 ≥ −Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan Sut = 180 MPa, Suc = 600 MPa, σ1 = 60 MPa, σ3 = −120 MPa, 1/n = 0,333 + 0,200 = 0,533, sehingga n = 1,88. Latihan: Sut = 200 MPa, Suc = 500 MPa, σ1 = 50 MPa, σ3 = −100 MPa. (kunci: n = 2,50).</p>
<h4>Batas Cakupan</h4><p>Ambang penerimaan ditetapkan kode, spesifikasi, dan konsekuensi kegagalan; angka n tunggal tidak menggantikan verifikasi beban layanan maupun faktor beban.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan margin aman harus disertai identifikasi mekanisme kerusakan yang mungkin terjadi.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASME BPVC Section VIII, Division 1.</p>
</details>
<details><summary><h3>E. Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kegagalan yang dapat muncul selain luluh atau patah pada satu titik hitung.</p>
<h4>Poin bahasan</h4><ul><li>Pada balok, periksa luluh lentur, tekuk lokal, deformasi berlebih, dan kegagalan geser sesuai bentuk penampang.</li><li>Pada pelat berlubang, tinjau robek netto, tekan tumpu, sobek tepi, serta kegagalan sambungan di sekitar pengikat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme hilangnya fungsi atau kapasitas komponen, baik pada bahan dasar maupun pada sambungan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sambungan baut, tegangan tumpu nominal dapat diperkirakan σb = P/(t d), dengan P beban, t tebal pelat, dan d diameter baut; cocokkan kapasitas dengan ketentuan desain yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>P = 24 kN, t = 6 mm, d = 10 mm menghasilkan σb = 400 MPa. Latihan: P = 18 kN, t = 5 mm, d = 12 mm; hitung σb. (kunci: 300 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan tumpu sederhana bukan pemeriksaan lengkap sambungan; jarak tepi, jumlah baut, eksentrisitas, dan mutu pengerjaan turut menentukan.</p>
<h4>Keterkaitan</h4><p>Pencegahan mode gagal memberi dasar untuk menetapkan spesifikasi komponen dan sambungannya.</p>
<p><strong>Sumber:</strong> AISC 360, Specification for Structural Steel Buildings; AWS D1.1, Structural Welding Code, Steel.</p>
</details>
<details><summary><h3>F. Penerapan Kriteria pada Balok dan Pelat Berlubang Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih komponen katalog berdasarkan kapasitas, dimensi, material, dan batas penggunaannya.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan profil atau pelat dengan beban, panjang bentang, kondisi tumpuan, mutu bahan, serta toleransi dimensi.</li><li>Untuk komponen berlubang atau sambungan, pastikan kapasitas katalog berlaku pada konfigurasi aktual, bukan sekadar ukuran nominal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas katalog adalah nilai yang dinyatakan pabrikan untuk kondisi pemasangan dan pembebanan yang ditentukan; nilainya bukan otomatis tegangan izin universal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan awal balok, bandingkan Mlayanan dengan kapasitas lentur terpublikasi pada basis desain yang sama; periksa pula lendutan terhadap batas proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitas lentur katalog 4,0 kN·m melebihi tuntutan 3,2 kN·m, sehingga rasio kapasitas terhadap tuntutan 1,25. Latihan: kapasitas 5,4 kN·m dan tuntutan 4,5 kN·m; hitung rasio. (kunci: 1,20).</p>
<h4>Batas Cakupan</h4><p>Konfirmasi revisi katalog, sertifikat bahan, kondisi korosi, sambungan, dan persyaratan kode; jangan mengubah nilai ASD menjadi LRFD tanpa aturan konversi.</p>
<h4>Keterkaitan</h4><p>Pilihan akhir perlu didokumentasikan bersama asumsi analisis dan seluruh pemeriksaan mode gagal.</p>
<p><strong>Sumber:</strong> AISC 360; katalog teknis pabrikan yang disetujui; ASTM A36 dan ASTM E8/E8M untuk rujukan material.</p>
</details>
</details>
<details><summary><h2>Bab 13: Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kriteria kegagalan statik pada sambungan baut dan pasak, dengan perhatian pada batas aman, mode kegagalan, serta pemilihan komponen. Pemeriksaan tetap perlu disesuaikan dengan bahan, geometri, jenis beban, dan ketentuan standar yang berlaku.</p>
<details><summary><h3>A. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menilai keamanan awal sambungan terhadap luluh atau patah statik.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan gaya, luas efektif, sifat bahan, dan keadaan tegangan pada bagian kritis.</li><li>Gunakan kriteria yang sesuai: Tresca atau von Mises untuk logam ulet, sedangkan Rankine atau Coulomb-Mohr dapat dipertimbangkan untuk bahan rapuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio kapasitas terhadap respons kerja menurut kriteria yang dipilih; n lebih besar dari satu menunjukkan margin terhadap batas ideal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk von Mises, σ′ = √(σx² + 3τxy²), n = Sy/σ′. Untuk Tresca, n = Sy/(σ1 − σ3).</p>
<h4>Contoh &amp; latihan</h4><p>Baut baja dengan Sy = 240 MPa mengalami σx = 60 MPa dan τxy = 40 MPa. σ′ = √(60² + 3·40²) = 91,65 MPa, sehingga n = 240/91,65 = 2,62. Latihan: jika Sy = 300 MPa dan σ′ = 100 MPa, tentukan n (kunci: n = 3,00).</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini tidak menggantikan pemeriksaan prategang, pengendoran, kelelahan, atau ketentuan sambungan khusus.</p>
<h4>Keterkaitan</h4><p>Nilai n menjadi dasar pemeriksaan mode gagal dan pemilihan ukuran komponen pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASME BPVC Section VIII.</p>
</details>
<details><summary><h3>B. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi respons kritis agar pemeriksaan tidak terbatas pada tegangan nominal tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Baut dapat luluh dalam tarik, geser, atau kombinasi keduanya; lubang juga dapat mengalami tekan tumpu dan sobek tepi.</li><li>Pasak dapat gagal karena geser pada bidang pemotongan atau tekanan tumpu pada sisi kontak.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme batas yang menyebabkan fungsi sambungan hilang, misalnya luluh lokal, geser, atau patah penampang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan utama, Tresca memberi τmaks = (σ1 − σ3)/2 ≤ Sy/2; batas luluh geser yang dipakai ialah Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Pasak dengan Sy = 200 MPa menerima σ1 = 30 MPa dan σ3 = −10 MPa. τmaks = (30 − (−10))/2 = 20 MPa, sedangkan Sy/2 = 100 MPa; pemeriksaan ini aman. Latihan: Sy = 180 MPa, σ1 = 50 MPa, σ3 = −10 MPa; tentukan τmaks dan batasnya (kunci: 30 MPa dan 90 MPa).</p>
<h4>Batas Cakupan</h4><p>Hasil tersebut hanya memeriksa luluh Tresca pada keadaan tegangan yang dinyatakan, bukan kapasitas sobek atau tumpu.</p>
<h4>Keterkaitan</h4><p>Setelah mode kritis dikenali, dimensi dan mutu komponen dapat dicocokkan dengan data produk.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>C. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan hasil analisis dengan ukuran dan sifat komponen yang tersedia secara komersial.</p>
<h4>Poin bahasan</h4><ul><li>Catat kelas baut, diameter, luas tarik efektif, material pasak, toleransi, serta kondisi pemasangan.</li><li>Gunakan tegangan izin dan kapasitas katalog hanya sesuai definisi serta konfigurasi yang diterbitkan pabrikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog adalah pencocokan tuntutan desain terhadap spesifikasi komponen terstandar, bukan sekadar memilih diameter terdekat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan normal, Rankine mensyaratkan σ1 ≤ Sut dan σ3 ≥ −Suc. Faktor keamanan tarik sederhana dapat dinilai sebagai Sut/σ1 bila σ1 positif.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat baja dengan Sut = 400 MPa menerima σ1 = 100 MPa dan σ3 = −20 MPa. Rankine memenuhi 100 ≤ 400 dan −20 ≥ −Suc untuk Suc = 350 MPa; rasio tariknya 4. Latihan: Sut = 360 MPa, σ1 = 90 MPa, Suc = 300 MPa, σ3 = −30 MPa; apakah syarat terpenuhi? (kunci: ya, kedua ketaksamaan terpenuhi).</p>
<h4>Batas Cakupan</h4><p>Kekuatan katalog tidak otomatis mencakup pengaruh korosi, temperatur, atau prosedur pengencangan.</p>
<h4>Keterkaitan</h4><p>Data katalog terpilih perlu diuji kembali melalui hitungan independen sebelum keputusan desain.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM A36 dan ASTM E8/E8M.</p>
</details>
<details><summary><h3>D. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun pemeriksaan independen yang mudah ditelusuri untuk hasil analisis sambungan.</p>
<h4>Poin bahasan</h4><ul><li>Hitung ulang gaya per komponen dan luas yang benar-benar menahan beban.</li><li>Bandingkan tegangan nominal dengan hasil kriteria kegagalan, bukan hanya dengan nilai luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi menggunakan jalur hitung atau penyajian berbeda untuk mendeteksi kesalahan input dan asumsi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bidang tegangan dengan σy = 0, von Mises memberi σ′ = √(σx² + 3τxy²), lalu n = Sy/σ′; batas geser ekuivalennya Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Baut memiliki Sy = 260 MPa, σx = 80 MPa, dan τxy = 30 MPa. σ′ = √(6400 + 2700) = 95,39 MPa; n = 2,73. Latihan: Sy = 231 MPa, σx = 70 MPa, τxy = 20 MPa (kunci: σ′ = √6100 = 78,10 MPa; n = 2,96).</p>
<h4>Batas Cakupan</h4><p>Persamaan ini mengasumsikan keadaan tegangan bidang dan bahan isotropik yang berperilaku ulet.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan numerik yang konsisten membantu mencegah kesalahan bengkel yang mengubah kondisi batas atau geometri.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Beer dan Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>E. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kekeliruan praktis ketika hasil perancangan diterjemahkan menjadi pekerjaan fabrikasi dan perakitan.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan diameter nominal baut dengan luas tarik efektif ulir.</li><li>Hindari mengabaikan eksentrisitas, celah, ketidakselarasan, atau pembagian beban yang tidak merata.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan antara model perhitungan dan geometri, bahan, atau pemasangan aktual.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada bahan rapuh dengan σ1 > 0 dan σ3 < 0, Coulomb-Mohr menggunakan σ1/Sut − σ3/Suc = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen rapuh memiliki Sut = 120 MPa, Suc = 300 MPa, σ1 = 24 MPa, σ3 = −60 MPa. 1/n = 24/120 − (−60/300) = 0,40, sehingga n = 2,50. Latihan: Sut = 150 MPa, Suc = 450 MPa, σ1 = 30 MPa, σ3 = −45 MPa (kunci: 1/n = 0,30; n = 3,33).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini tidak menilai cacat retak, kelelahan, maupun perilaku waktu panjang.</p>
<h4>Keterkaitan</h4><p>Inspeksi dimensi dan material memastikan asumsi hitungan cocok dengan komponen terpasang.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8/E8M.</p>
</details>
<details><summary><h3>F. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan desain yang dapat dipertanggungjawabkan berdasarkan mode kritis dan kebutuhan operasi.</p>
<h4>Poin bahasan</h4><ul><li>Pilih teori berdasarkan perilaku bahan: von Mises atau Tresca untuk logam ulet, Coulomb-Mohr untuk bahan rapuh dengan data tarik dan tekan.</li><li>Bandingkan seluruh mode gagal, lalu tetapkan dimensi berdasarkan mode yang memberi margin terkecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pilihan geometri dan komponen yang memenuhi seluruh batas relevan dengan margin yang disyaratkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk von Mises, σ′ = √(σ1² − σ1σ2 + σ2²), dengan σ3 = 0 pada keadaan tegangan bidang; syarat luluh menggunakan n = Sy/σ′.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan menunjukkan σ1 = 90 MPa, σ2 = 30 MPa, dan Sy = 240 MPa. σ′ = √(8100 − 2700 + 900) = 79,37 MPa; n = 3,02. Latihan: σ1 = 80 MPa, σ2 = 20 MPa, Sy = 200 MPa (kunci: σ′ = √5200 = 72,11 MPa; n = 2,77).</p>
<h4>Batas Cakupan</h4><p>Kriteria statik tidak menentukan umur pakai atau kelayakan terhadap beban berulang.</p>
<h4>Keterkaitan</h4><p>Keputusan yang dipilih harus disertai notasi dan satuan konsisten agar dapat direproduksi.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; AISC 360; AWS D1.1.</p>
</details>
<details><summary><h3>G. Penerapan Kriteria pada Sambungan Baut dan Pasak Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan cara menulis besaran agar komunikasi desain, pemeriksaan, dan produksi tidak ambigu.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan MPa atau N/mm² untuk tegangan, mm untuk panjang, N untuk gaya, dan N·m untuk momen.</li><li>Bedakan Sy sebagai kekuatan luluh, Sut sebagai kekuatan tarik ultimit, serta Suc sebagai kekuatan tekan ultimit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi teknis adalah lambang terdefinisi yang menghubungkan besaran fisik, satuan, dan konvensi tanda dalam perhitungan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = P/A, τ = V/A, dan untuk Rankine MNS: σ1 ≤ Sut serta σ3 ≥ −Suc. Tegangan utama diurutkan σ1 ≥ σ2 ≥ σ3.</p>
<h4>Contoh &amp; latihan</h4><p>Gaya P = 12 000 N pada luas A = 200 mm² menghasilkan σ = 60 N/mm² = 60 MPa. Latihan: P = 9 000 N dan A = 150 mm², tentukan σ (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur MPa dengan Pa tanpa konversi; 1 MPa = 10⁶ Pa = 1 N/mm².</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten menutup rangkaian dari analisis hingga spesifikasi gambar kerja.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; ASTM A36; AISC 360.</p>
</details>
</details>
<details><summary><h2>Bab 14: Faktor Keamanan terhadap Kuat Luluh dan Kuat Maksimum dalam Kriteria Statik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan faktor keamanan terhadap luluh dan kekuatan maksimum melalui pemeriksaan hitungan, pemilihan kriteria, serta penetapan asumsi yang dapat ditelusuri. Penerapannya dibatasi pada kegagalan statik; kelelahan, patahan retak, dan creep tidak dibahas.</p>
<details><summary><h3>A. Faktor Keamanan terhadap Kuat Luluh dan Kuat Maksimum dalam Kriteria Statik: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan hasil analisis tegangan ekuivalen dan faktor keamanan tidak bergantung pada satu jalur hitung saja.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan tegangan utama sebagai σ1 ≥ σ2 ≥ σ3 sebelum menerapkan kriteria.</li><li>Bandingkan hitungan langsung dengan hasil perangkat lunak memakai masukan dan satuan yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah penghitungan ulang independen untuk mendeteksi kesalahan tanda, satuan, atau pemilihan persamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk von Mises pada tegangan bidang, σ' = √(σx² + 3τxy²), lalu n = Sy/σ'.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil Sy = 250 MPa, σx = 120 MPa, τxy = 30 MPa, dan σy = 0 MPa. Tegangan ekuivalen adalah √(120² + 3·30²) = 130,0 MPa, sehingga n = 250/130,0 = 1,92. Latihan: untuk Sy = 210 MPa dan tegangan utama 90 MPa, 0 MPa, −30 MPa, hitung n Tresca (kunci: 210/[90−(−30)] = 1,75).</p>
<h4>Batas Cakupan</h4><p>Hasil ini mengandaikan bahan isotropik, respons elastik, dan tegangan statik; konsentrasi tegangan lokal perlu dianalisis terpisah.</p>
<h4>Keterkaitan</h4><p>Nilai yang lolos pemeriksaan menjadi masukan keputusan desain, bukan pengganti verifikasi geometri maupun kondisi tumpuan.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; Beer & Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>B. Faktor Keamanan terhadap Kuat Luluh dan Kuat Maksimum dalam Kriteria Statik: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan saat hasil uji bahan dan pengukuran komponen diterjemahkan menjadi keputusan aman atau tidak aman.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan kuat luluh Sy dari kuat tarik maksimum Sut; keduanya bukan nilai yang dapat dipertukarkan.</li><li>Jangan mengabaikan tanda tegangan tekan ketika memeriksa batas kekuatan material rapuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah perbandingan kapasitas yang relevan dengan tuntutan; kapasitasnya harus sesuai mekanisme kegagalan yang ditinjau.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine mensyaratkan σ1 ≤ Sut dan σ3 ≥ −Suc. Tresca memakai τmaks = (σ1−σ3)/2 ≤ Sy/2, dengan n = Sy/(σ1−σ3) dan Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen rapuh memiliki Sut = 180 MPa, Suc = 540 MPa, σ1 = 45 MPa, dan σ3 = −90 MPa. Pemeriksaan Rankine lulus karena 45 ≤ 180 dan −90 ≥ −540. Latihan: Sy = 240 MPa, σ1 = 100 MPa, σ3 = −20 MPa; cari n Tresca (kunci: 240/120 = 2,00).</p>
<h4>Batas Cakupan</h4><p>Nilai kekuatan harus berasal dari spesifikasi material dan kondisi pengolahan yang sesuai; cacat las atau dimensi salah dapat mengubah kapasitas.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi inspeksi bengkel terhadap orientasi beban, ukuran aktual, serta identifikasi bahan sebelum komponen disetujui.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; ASTM A36 dan ASTM E8; AWS D1.1.</p>
</details>
<details><summary><h3>C. Faktor Keamanan terhadap Kuat Luluh dan Kuat Maksimum dalam Kriteria Statik: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan kriteria penerimaan yang sejalan dengan sifat bahan dan keadaan tegangan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Bahan ulet lazimnya dinilai dengan Tresca atau von Mises terhadap Sy.</li><li>Material rapuh memerlukan pemeriksaan tarik dan tekan yang mempertimbangkan Sut serta Suc.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir menyatakan kriteria pengendali, faktor keamanan, dan alasan pemilihannya berdasarkan mekanisme yang diperkirakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kondisi σ1 > 0 dan σ3 < 0, Coulomb-Mohr memberi σ1/Sut − σ3/Suc = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Bahan rapuh mempunyai Sut = 160 MPa, Suc = 400 MPa, σ1 = 40 MPa, dan σ3 = −80 MPa. Maka 1/n = 40/160 − (−80/400) = 0,45, sehingga n = 2,22. Latihan: Sut = 200 MPa, Suc = 500 MPa, σ1 = 50 MPa, σ3 = −100 MPa (kunci: 1/n = 0,45; n = 2,22).</p>
<h4>Batas Cakupan</h4><p>Persamaan tersebut berlaku pada cabang tegangan campuran; untuk keadaan tarik murni atau tekan murni gunakan cabang kriteria yang sesuai.</p>
<h4>Keterkaitan</h4><p>Pada poros dan balok ulet, von Mises sering dipilih; sambungan harus ditinjau menurut bahan, arah beban, serta standar konstruksinya.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASME BPVC Section VIII; AISC 360.</p>
</details>
<details><summary><h3>D. Faktor Keamanan terhadap Kuat Luluh dan Kuat Maksimum dalam Kriteria Statik: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan penulisan besaran agar pembaca dapat menelusuri asal nilai dan memeriksa konsistensi dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan dan kuat bahan dinyatakan dalam satuan yang sama, umumnya MPa.</li><li>Faktor keamanan n tidak berdimensi; regangan ε juga tidak berdimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σx dan τxy adalah komponen tegangan, σi tegangan utama, Sy kuat luluh, sedangkan Sut dan Suc masing-masing kuat tarik dan tekan maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk energi distorsi, σ' = √(σ1² − σ1σ2 + σ2²) pada tegangan bidang utama, dan n = Sy/σ'; Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Pada keadaan σ1 = 100 MPa, σ2 = 20 MPa, σ3 = 0, diperoleh σ' = √(10000 − 2000 + 400) = 91,65 MPa. Jika Sy = 220 MPa, n = 2,40. Latihan: Sy = 200 MPa dan σ' = 125 MPa (kunci: n = 200/125 = 1,60).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur MPa dengan Pa tanpa konversi; M dalam N·m dan T dalam N·m menghasilkan tegangan dalam Pa bila dimensi konsisten.</p>
<h4>Keterkaitan</h4><p>Notasi seragam mendukung pemeriksaan rumus poros yang menerima torsi T dan balok dengan momen lentur M.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials, edisi ke-8; ASTM E8; ASME BPVC Section VIII.</p>
</details>
<details><summary><h3>E. Faktor Keamanan terhadap Kuat Luluh dan Kuat Maksimum dalam Kriteria Statik: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum hubungan kapasitas, tuntutan, dan asumsi yang diperlukan sebelum persamaan dipakai dalam desain.</p>
<h4>Poin bahasan</h4><ul><li>Pilih teori berdasarkan keuletan bahan serta komponen tarik, tekan, geser, atau kombinasi.</li><li>Hitung tegangan utama dari keadaan tegangan lengkap, termasuk kontribusi τxy bila relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja ialah hubungan operasional untuk menilai apakah tuntutan statik berada di bawah batas kriteria yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ1 ≤ Sut dan σ3 ≥ −Suc. Tresca: n = Sy/(σ1−σ3). von Mises: n = Sy/σ', dengan σ' = √(σ1² − σ1σ2 + σ2²) atau √(σx² + 3τxy²).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx = 80 MPa dan τxy = 40 MPa, σ' = √(80² + 3·40²) = 107,7 MPa; bila Sy = 280 MPa, n = 2,60. Latihan: σ1 = 70 MPa, σ3 = −50 MPa, Sy = 240 MPa (kunci: n Tresca = 240/120 = 2,00).</p>
<h4>Batas Cakupan</h4><p>Asumsikan beban tidak berubah terhadap waktu, bahan homogen, dan tegangan elastik; sambungan nyata dapat memerlukan faktor konsentrasi atau ketentuan kode.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil sebagai dasar iterasi dimensi poros, balok, dan sambungan, lalu dokumentasikan kriteria pengendali beserta sumber kekuatan bahan.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; AISC 360; AWS D1.1.</p>
</details>
</details>
<details><summary><h2>Bab 15: Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan mengapa kriteria luluh untuk material liat dapat memberi penilaian yang keliru bila diterapkan pada besi cor rapuh. Pembaca akan membedakan pemeriksaan tegangan, asumsi, dan mode gagal sebelum menetapkan kriteria desain.</p>
<details><summary><h3>A. Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali besaran yang diperlukan untuk menilai besi cor dan memahami mengapa parameter luluh material liat tidak otomatis mewakili kekuatan material rapuh.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan utama diurutkan sebagai σ1 ≥ σ2 ≥ σ3; tandanya positif untuk tarik dan negatif untuk tekan.</li><li>Sut menyatakan kekuatan tarik ultimit, sedangkan Suc menyatakan kekuatan tekan ultimit; keduanya bersatuan MPa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rankine membandingkan tegangan utama dengan kekuatan tarik dan tekan; Coulomb-Mohr membedakan kedua kekuatan tersebut. Besi cor kelabu umumnya lebih lemah dalam tarik daripada tekan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ1 ≤ Sut dan σ3 ≥ −Suc. Untuk keadaan σ1 > 0 dan σ3 < 0, Coulomb-Mohr: σ1/Sut − σ3/Suc = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ1 = 70 MPa, σ3 = −140 MPa, Sut = 140 MPa, dan Suc = 420 MPa, indeks Rankine tarik ialah 0,50; sisi tekan memenuhi 140 ≤ 420 MPa. Latihan: besi cor Sut = 200 MPa, Suc = 700 MPa menerima σ1 = 100 MPa dan σ3 = -140 MPa; hitung n Coulomb-Mohr (kunci: 1/(100/200 + 140/700) = 1,43).</p>
<h4>Batas Cakupan</h4><p>Nilai Sy dari baja tidak boleh dipakai sebagai pengganti Sut atau Suc besi cor. Sifat aktual bergantung pada mutu, proses, dan arah pembebanan.</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten menjadi dasar pemilihan teori pada subbab berikutnya; salah menentukan tanda tegangan dapat membalik kesimpulan keselamatan.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8/E8M untuk uji tarik logam, dengan penerapan spesimen dan mutu yang sesuai.</p>
</details>
<details><summary><h3>B. Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan persamaan kriteria liat dari model rapuh, serta menilai asumsi yang membuat penggunaan Tresca atau von Mises tidak tepat untuk besi cor.</p>
<h4>Poin bahasan</h4><ul><li>Tresca dan von Mises meramalkan awal luluh pada bahan liat melalui tegangan geser maksimum atau energi distorsi.</li><li>Besi cor rapuh lazimnya gagal akibat tegangan normal tarik, cacat mikro, dan kuat tarik yang tidak sebanding dengan kuat tekannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Asumsi kriteria luluh liat mencakup respons kontinu tanpa patah tarik prematur; pemakaian pada material rapuh mengabaikan perbedaan Sut dan Suc.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: τmaks = (σ1 − σ3)/2 ≤ Sy/2; n = Sy/(σ1 − σ3), Sys = 0,50·Sy. Von Mises: σ′ = √(σ1² − σ1σ2 + σ2²) atau √(σx² + 3τxy²), n = Sy/σ′; Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx = 60 MPa, τxy = 40 MPa, dan Sy = 240 MPa, σ′ = √(3600 + 4800) = 91,65 MPa, sehingga n liat = 2,62; hasil itu bukan verifikasi besi cor. Latihan: jika σ1 = 120 MPa, σ3 = 0, Sut = 240 MPa, berapa faktor keamanan Rankine? (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Persamaan bidang tegangan von Mises yang dicantumkan berlaku untuk σy = 0; keadaan tegangan umum memerlukan bentuk tiga dimensi.</p>
<h4>Keterkaitan</h4><p>Setelah mengenali asumsi, prosedur hitung perlu menguji model rapuh lebih dahulu sebelum memakai keluaran kriteria liat.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials, edisi ke-8; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>C. Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan urutan pemeriksaan yang mencegah faktor keamanan Tresca disalahartikan sebagai bukti aman bagi komponen besi cor.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan geometri, tumpuan, beban, dan mutu material; hitung tegangan dengan model elastik yang sesuai.</li><li>Susun tegangan utama secara menurun, kemudian gunakan kekuatan tarik dan tekan hasil data material.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio batas kekuatan terhadap ukuran tuntutan menurut kriteria tertentu; nilainya bergantung pada model yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Tresca, n = Sy/(σ1 − σ3), dengan σ1 − σ3 positif. Untuk besi cor pada tarik-tekan campuran, hitung pula n dari persamaan Coulomb-Mohr.</p>
<h4>Contoh &amp; latihan</h4><p>Poros menerima σ1 = 90 MPa dan σ3 = −30 MPa. Jika Sy = 300 MPa, Tresca memberi n = 300/120 = 2,50. Dengan Sut = 120 MPa dan Suc = 360 MPa, Coulomb-Mohr memberi 90/120 + 30/360 = 0,833, sehingga n = 1,20. Latihan: mengapa kriteria von Mises tidak boleh dipakai pada besi cor kelabu (%EL < 1%)? (kunci: karena gagal patah rapuh sebelum luluh).</p>
<h4>Batas Cakupan</h4><p>Contoh menganggap tegangan nominal dan material homogen; konsentrasi tegangan, ukuran coran, serta cacat permukaan memerlukan evaluasi tambahan.</p>
<h4>Keterkaitan</h4><p>Perbedaan n memperlihatkan bahaya menerima angka kriteria liat tanpa memeriksa kekuatan tarik material rapuh.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8/E8M untuk pengujian tarik bahan logam.</p>
</details>
<details><summary><h3>D. Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data dan diagram desain secara kritis agar kurva luluh material liat tidak tertukar dengan batas patah besi cor.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel menyatakan mutu, kondisi cor, satuan, orientasi spesimen, serta apakah nilai merupakan minimum, tipikal, atau hasil uji.</li><li>Pada diagram σ1-σ3, batas Rankine berupa batas tarik dan tekan; batas Coulomb-Mohr memperhitungkan Sut dan Suc yang berlainan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Grafik kegagalan adalah representasi batas tegangan menurut model dan parameter material tertentu; pembaca harus mencocokkan legendanya dengan kondisi desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pembebanan tarik-tekan campuran, garis Coulomb-Mohr dinyatakan σ1/Sut − σ3/Suc = 1/n saat σ1 > 0 dan σ3 < 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada grafik dengan Sut = 150 MPa dan Suc = 450 MPa, titik σ1 = 60 MPa, σ3 = −90 MPa memberi 60/150 + 90/450 = 0,60, jadi n = 1,67. Latihan: besi cor Sut = 180 MPa, Suc = 600 MPa menerima σ1 = 90 MPa, σ3 = -180 MPa; hitung n Coulomb-Mohr (kunci: 1/(0,50 + 0,30) = 1,25).</p>
<h4>Batas Cakupan</h4><p>Jangan mengekstrapolasi tabel melampaui rentang suhu, ukuran, atau mutu yang dinyatakan; grafik skematis bukan pengganti data tersertifikasi.</p>
<h4>Keterkaitan</h4><p>Penafsiran data yang benar menyediakan parameter bagi pemeriksaan batas aman dan pemilihan faktor keamanan.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; ASME BPVC Section VIII, Division 1, untuk aturan bejana tekan dalam lingkup kode; AISC 360 untuk struktur baja, bukan kriteria besi cor.</p>
</details>
<details><summary><h3>E. Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menyatakan batas aman besi cor tanpa mengandalkan faktor keamanan luluh sebagai satu-satunya ukuran penerimaan.</p>
<h4>Poin bahasan</h4><ul><li>Pilih kekuatan desain dari data yang relevan terhadap mutu, proses produksi, dan kondisi kerja.</li><li>Periksa tarik dan tekan secara terpisah dengan Rankine, atau gunakan Coulomb-Mohr ketika kedua tanda tegangan hadir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas aman mensyaratkan tuntutan berada di bawah kapasitas yang dipilih; faktor keamanan mengukur jarak relatif dari batas tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ1 > 0 dan σ3 < 0, Coulomb-Mohr memberi σ1/Sut − σ3/Suc = 1/n; penerimaan mensyaratkan n sekurang-kurangnya nilai desain yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen dengan σ1 = 50 MPa, σ3 = −100 MPa, Sut = 125 MPa, dan Suc = 375 MPa menghasilkan 0,40 + 0,267 = 0,667, sehingga n = 1,50. Latihan: bila tegangan tekan murni σ3 = -400 MPa pada Suc = 800 MPa, berapa n Rankine tekan? (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Tidak ada satu nilai n yang berlaku untuk semua coran. Persyaratan proyek dan kode harus diutamakan; data kekuatan rata-rata tidak otomatis menjadi nilai desain.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan batas aman mengarahkan perhatian dari angka luluh semu menuju mode patah yang relevan pada komponen.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII untuk bejana tekan sesuai lingkupnya; ASTM E8/E8M untuk pengujian tarik; Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>F. Kesalahan Memakai Kriteria Liat untuk Besi Cor Rapuh: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi mode kegagalan yang dapat tersembunyi ketika desain besi cor hanya diperiksa dengan Tresca atau von Mises.</p>
<h4>Poin bahasan</h4><ul><li>Tarikan lokal di takik, perubahan penampang, lubang, dan ulir dapat memicu patah sebelum kriteria luluh tercapai.</li><li>Pembebanan lentur dan puntir menghasilkan kombinasi tegangan; evaluasi tegangan utama tetap diperlukan untuk material rapuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Patah getas adalah keruntuhan dengan deformasi plastis terbatas; kriteria luluh liat dapat gagal menandai bahaya tegangan tarik dominan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk puntir poros bulat padat, τ = 16T/(πd³); untuk lentur, σ = 32M/(πd³). Gabungkan keadaan tegangan untuk memperoleh tegangan utama sebelum pemeriksaan rapuh.</p>
<h4>Contoh &amp; latihan</h4><p>Poros besi cor dengan T = 180 N·m dan d = 30 mm memiliki τ ≈ 33,95 MPa. Pada model puntir murni, tegangan utama tarik bernilai sekitar 33,95 MPa, sehingga perlu dibandingkan dengan Sut, bukan Sy saja. Latihan: komponen rapuh (%EL = 0,5%) bekerja di kuadran IV (σ1 > 0, σ3 < 0); kriteria mana yang tepat? (kunci: Coulomb-Mohr atau Modified Mohr).</p>
<h4>Batas Cakupan</h4><p>Rumus poros menganggap penampang bulat padat dan beban nominal; retak, kelelahan, serta creep berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Inspeksi geometri, mutu cor, dan konsentrasi tegangan melengkapi pemilihan kriteria agar patah tarik tidak luput dari desain.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; AWS D1.1 untuk sambungan baja yang dicakupnya, bukan sebagai kriteria penerimaan besi cor.</p>
</details>
</details>
<details><summary><h2>Bab 16: Hubungan Kriteria Statik dengan Kelelahan Buku 42</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana kriteria kegagalan statik dipakai sebagai pemeriksaan kekuatan awal ketika hasilnya akan diteruskan ke perancangan kelelahan dalam Buku 42. Pembahasan dibatasi pada interpretasi data, batas aman, dan keputusan komponen; perhitungan umur lelah tidak dibahas di sini.</p>
<details><summary><h3>A. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data bahan dan hasil analisis statik secara benar sebelum meneruskan informasi yang diperlukan untuk kajian kelelahan di Buku 42.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan satuan, kondisi perlakuan panas, arah spesimen, dan definisi kekuatan pada tabel cocok dengan komponen.</li><li>Bedakan kekuatan luluh Sy dari kekuatan tarik Sut; data statik bukan kurva umur lelah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria Rankine membatasi tegangan utama tarik oleh Sut dan tegangan utama tekan oleh Suc; kriteria ini lazim untuk bahan rapuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ1 ≤ Sut dan σ3 ≥ −Suc. Untuk kondisi tegangan bidang, tegangan utama dihitung dari σx, σy, dan τxy.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ1 = 120 MPa, σ3 = −80 MPa, Sut = 240 MPa, dan Suc = 400 MPa, kedua batas terpenuhi. Latihan: σ1 = 150 MPa, σ3 = −60 MPa, Sut = 300 MPa, Suc = 250 MPa; (kunci: aman menurut Rankine, sebab 150 ≤ 300 dan −60 ≥ −250).</p>
<h4>Batas Cakupan</h4><p>Grafik atau tabel hanya berlaku pada rentang bahan dan kondisi uji yang dinyatakan penerbit.</p>
<h4>Keterkaitan</h4><p>Catat nilai tegangan statik dan sumber material sebagai masukan terpisah; penilaian lelah mengikuti cakupan Buku 42.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8/E8M.</p>
</details>
<details><summary><h3>B. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan faktor keamanan statik yang jelas, tanpa menyamakan pemeriksaan statik dengan penilaian umur lelah.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan Sy untuk bahan ulet yang dirancang agar tidak luluh, dengan kriteria yang sesuai keadaan tegangan.</li><li>Periksa asumsi beban, mutu bahan, geometri, dan konsekuensi kegagalan sebelum menetapkan batas desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tresca atau Guest membatasi tegangan geser maksimum; teori ini umumnya lebih konservatif daripada von Mises untuk bahan ulet.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: τmaks = (σ1 − σ3)/2 ≤ Sy/2; n = Sy/(σ1 − σ3); Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Sy = 300 MPa dan tegangan utama ekstrem 140 MPa serta −40 MPa, n = 300/(140 − (−40)) = 1,67. Latihan: Sy = 360 MPa, σ1 = 180 MPa, σ3 = −60 MPa; (kunci: n = 1,50; τmaks = 120 MPa, sama dengan Sy/2).</p>
<h4>Batas Cakupan</h4><p>Faktor keamanan bukan pengganti pemeriksaan beban berubah-ubah, sambungan, atau ketidakpastian produksi.</p>
<h4>Keterkaitan</h4><p>Nilai statik yang lolos menjadi pemeriksaan awal sebelum metode khusus Buku 42 diterapkan.</p>
<p><strong>Sumber:</strong> Beer, Johnston, DeWolf, dan Mazurek, Mechanics of Materials, edisi ke-8; Shigley, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>C. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kemungkinan luluh atau patah statik yang perlu ditangani sebelum evaluasi lanjutan di Buku 42.</p>
<h4>Poin bahasan</h4><ul><li>Untuk bahan ulet, periksa luluh akibat kombinasi tegangan normal dan geser, bukan tegangan tarik saja.</li><li>Untuk bahan rapuh, telaah tegangan utama tarik dan tekan serta perbedaan kekuatan kedua arah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Von Mises atau Hencky menggunakan energi distorsi untuk menilai luluh bahan ulet; bentuk bidang tegangan memakai σx dan τxy.</p>
<h4>Rumus &amp; prosedur</h4><p>σ′ = √(σx² + 3τxy²); n = Sy/σ′; tegangan luluh geser ekuivalen Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Pada σx = 90 MPa, τxy = 40 MPa, dan Sy = 250 MPa, σ′ = √(8100 + 4800) = 113,58 MPa, sehingga n = 2,20. Latihan: σx = 120 MPa, τxy = 30 MPa, Sy = 240 MPa; (kunci: σ′ = √17100 = 130,8 MPa; n = 1,83).</p>
<h4>Batas Cakupan</h4><p>Model ini tidak meramalkan pertumbuhan retak, patahan, ataupun deformasi creep.</p>
<h4>Keterkaitan</h4><p>Catatan mode gagal statik membantu menetapkan apa yang harus dicegah; evaluasi kelelahan tetap berada di Buku 42.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Shigley, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>D. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih komponen katalog dengan data bahan, kapasitas, dan batas pemakaian yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan diameter, mutu bahan, kondisi permukaan, jenis tumpuan, serta kapasitas beban katalog dengan rancangan.</li><li>Jangan memakai nilai kapasitas nominal tanpa memeriksa faktor koreksi dan ketentuan pemasangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Coulomb-Mohr menggabungkan kekuatan tarik dan tekan untuk bahan rapuh ketika keadaan tegangan melibatkan tarik dan tekan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ1 > 0 dan σ3 < 0: σ1/Sut − σ3/Suc = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ1 = 30 MPa, σ3 = −20 MPa, Sut = 120 MPa, dan Suc = 200 MPa, 1/n = 0,25 + 0,10 = 0,35, sehingga n = 2,86. Latihan: σ1 = 40 MPa, σ3 = −30 MPa, Sut = 160 MPa, Suc = 240 MPa; (kunci: 1/n = 0,375; n = 2,67).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini tidak menggantikan persyaratan khusus pabrikan atau kode untuk komponen bertekanan.</p>
<h4>Keterkaitan</h4><p>Simpan identitas katalog dan data bahan agar pemeriksaan Buku 42 memakai komponen yang benar-benar dipilih.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII; AISC 360; katalog pabrikan terkait.</p>
</details>
<details><summary><h3>E. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi hasil analisis statik dengan estimasi manual yang transparan sebelum data diserahkan untuk kajian berikutnya.</p>
<h4>Poin bahasan</h4><ul><li>Periksa keseimbangan, satuan, tanda tegangan, dan urutan tegangan utama sebelum menghitung kriteria.</li><li>Bandingkan hasil perangkat lunak dengan kasus sederhana yang dapat diselesaikan secara analitis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan normal maksimum Rankine membandingkan tegangan utama ekstrem dengan kekuatan tarik dan tekan bahan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ1 ≤ Sut dan σ3 ≥ −Suc. Untuk puntir poros pejal, τ = 16T/(πd³); tegangan ini dapat dipakai untuk memperoleh tegangan utama.</p>
<h4>Contoh &amp; latihan</h4><p>Poros dengan T = 120 N·m dan d = 30 mm mengalami τ = 16(120000)/(π·30³) = 22,6 MPa. Latihan: T = 90 N·m, d = 25 mm; (kunci: τ = 29,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus poros mengasumsikan penampang bulat pejal dan puntir Saint-Venant; alur pasak memerlukan pemeriksaan tambahan.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan tangan menguji kewajaran keluaran analisis, bukan menggantikan metode Buku 42.</p>
<p><strong>Sumber:</strong> Hibbeler, edisi ke-10; Beer dan Johnston, edisi ke-8; Shigley, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>F. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan penafsiran hasil statik saat gambar, material, dan kondisi aktual komponen berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Jangan mencampur satuan MPa dengan Pa atau menganggap kekuatan tarik sama dengan kekuatan luluh.</li><li>Jangan mengabaikan radius sudut, lubang, sambungan, ketidaksejajaran, atau perubahan dimensi hasil pemesinan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saint-Venant mengaitkan regangan normal maksimum dengan batas regangan bahan; Beltrami-Haigh memakai energi regangan total, dengan asumsi elastisitas yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk elastisitas isotropik, εx = (σx − νσy)/E; energi regangan per volume u = (σxεx + σyεy + τxyγxy)/2.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σx = 100 MPa, σy = 20 MPa, ν = 0,30, E = 200000 MPa, εx = (100 − 6)/200000 = 0,00047. Latihan: σx = 80 MPa, σy = 10 MPa, ν = 0,25, E = 200000 MPa; (kunci: εx = 0,0003875).</p>
<h4>Batas Cakupan</h4><p>Jangan menerapkan hubungan elastis linier setelah luluh atau pada kondisi material yang tidak isotropik tanpa dasar.</p>
<h4>Keterkaitan</h4><p>Dokumentasikan kondisi bengkel agar masukan statik dan data rujukan untuk Buku 42 tidak keliru.</p>
<p><strong>Sumber:</strong> ASTM A36; ASTM E8/E8M; Beer dan Johnston, edisi ke-8.</p>
</details>
<details><summary><h3>G. Hubungan Kriteria Statik dengan Kelelahan Buku 42: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum dasar pemilihan desain statik dan menetapkan tindak lanjut yang diperlukan di luar cakupan bab ini.</p>
<h4>Poin bahasan</h4><ul><li>Pilih teori berdasarkan sifat bahan: von Mises atau Tresca untuk bahan ulet, Rankine atau Coulomb-Mohr untuk bahan rapuh.</li><li>Untuk balok dan sambungan, gabungkan tegangan akibat lentur, geser, tarik, atau tekan sesuai geometri aktual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria statik adalah pemeriksaan terhadap batas kekuatan pada keadaan beban yang dianalisis, bukan jaminan ketahanan terhadap semua riwayat pembebanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Von Mises dalam tegangan utama bidang: σ′ = √(σ1² − σ1σ2 + σ2²); n = Sy/σ′.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ1 = 100 MPa, σ2 = 20 MPa, dan Sy = 250 MPa, σ′ = √(10000 − 2000 + 400) = 91,7 MPa; n = 2,73. Latihan: σ1 = 80 MPa, σ2 = 30 MPa, Sy = 220 MPa; (kunci: σ′ = √4900 = 70 MPa; n = 3,14).</p>
<h4>Batas Cakupan</h4><p>Keputusan ini tidak menyatakan umur lelah, ketahanan retak, atau ketahanan creep.</p>
<h4>Keterkaitan</h4><p>Teruskan geometri, bahan, tegangan, dan asumsi beban kepada prosedur Buku 42 untuk evaluasi yang memang menjadi cakupannya.</p>
<p><strong>Sumber:</strong> Shigley, edisi ke-11, Bab 5; AISC 360; AWS D1.1.</p>
</details>
</details>
<details><summary><h2>Bab 17: Studi Penutup: Satu Poros Dinilai dengan Tresca, von Mises, dan Rankine</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup pembahasan melalui penilaian satu poros dengan tiga kriteria dan pemeriksaan keputusan desain. Angka contoh bersifat ilustratif; data katalog, kondisi tumpuan, serta asumsi pembebanan harus diverifikasi sebelum digunakan pada komponen nyata.</p>
<details><summary><h3>A. Studi Penutup: Satu Poros Dinilai dengan Tresca, von Mises, dan Rankine: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara menyaring poros katalog berdasarkan bahan, ukuran, dan tegangan izin tanpa menganggap data produk sebagai pengganti analisis.</p>
<h4>Poin bahasan</h4><ul><li>Catat mutu baja, diameter, kondisi pasokan, dan kekuatan luluh yang dinyatakan pabrikan.</li><li>Untuk poros ulet, bandingkan hasil Tresca dan von Mises; Rankine dapat menjadi pemeriksaan tegangan utama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan utama, σ₁ dan σ₃, adalah nilai ekstrem hasil transformasi keadaan tegangan; Sᵧ ialah kekuatan luluh, sedangkan Sᵤₜ dan Sᵤ꜀ menyatakan kekuatan tarik dan tekan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ₁ ≤ Sᵤₜ dan σ₃ ≥ −Sᵤ꜀. Faktor keamanan terhadap tarik dan tekan masing-masing Sᵤₜ/σ₁ dan Sᵤ꜀/|σ₃| untuk nilai yang relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Poros katalog memiliki Sᵤₜ = 600 MPa dan menerima σ₁ = 120 MPa serta σ₃ = −40 MPa. Batas Rankine terpenuhi; faktor keamanan tarik 5 dan tekan 15. Latihan: bila σ₁ = 150 MPa, berapa faktor keamanan tarik? (kunci: 4).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak mencakup konsentrasi tegangan alur pasak, kelelahan, retak, maupun creep.</p>
<h4>Keterkaitan</h4><p>Sesudah kandidat terpilih, hitungan tangan pada Subbab B menjadi pemeriksaan independen atas kecukupan model.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM A36; ASTM E8.</p>
</details>
<details><summary><h3>B. Studi Penutup: Satu Poros Dinilai dengan Tresca, von Mises, dan Rankine: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji konsistensi penilaian poros melalui hitungan tegangan utama dan kriteria Tresca sebelum hasil dibandingkan dengan perangkat lunak.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan satuan konsisten untuk tegangan dan kekuatan luluh.</li><li>Periksa selisih tegangan utama, bukan hanya tegangan geser pada satu bidang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tresca, atau teori tegangan geser maksimum, memprediksi luluh ketika tegangan geser maksimum mencapai setengah kekuatan luluh tarik.</p>
<h4>Rumus &amp; prosedur</h4><p>τmaks = (σ₁ − σ₃)/2 ≤ Sᵧ/2; n = Sᵧ/(σ₁ − σ₃); Sᵧs = 0,50·Sᵧ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ₁ = 90 MPa, σ₃ = −30 MPa, dan Sᵧ = 240 MPa, τmaks = 60 MPa, batasnya 120 MPa, sehingga n = 240/120 = 2. Latihan: σ₁ = 110 MPa, σ₃ = −10 MPa, Sᵧ = 360 MPa; tentukan n. (kunci: n = 3).</p>
<h4>Batas Cakupan</h4><p>Rumus ini memakai tegangan utama ekstrem dan tidak dengan sendirinya memasukkan pengaruh sambungan, takik, atau kondisi permukaan.</p>
<h4>Keterkaitan</h4><p>Perbedaan terhadap von Mises membantu mengenali pilihan kriteria yang lebih konservatif bagi logam ulet.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Beer dan Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>C. Studi Penutup: Satu Poros Dinilai dengan Tresca, von Mises, dan Rankine: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan umum saat mengubah ukuran dan beban komponen menjadi penilaian luluh von Mises.</p>
<h4>Poin bahasan</h4><ul><li>Jangan mencampur tegangan normal dalam MPa dengan torsi dalam N·m tanpa konversi geometri.</li><li>Pastikan tegangan geser yang digunakan sesuai bidang dan keadaan tegangan yang dianalisis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria energi distorsi von Mises menilai kombinasi tegangan yang berkaitan dengan perubahan bentuk, bukan perubahan volume saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan bidang, σ′ = √(σₓ² + 3τₓᵧ²); faktor keamanan luluh n = Sᵧ/σ′ dan Sᵧs = 0,577·Sᵧ.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σₓ = 80 MPa, τₓᵧ = 40 MPa, dan Sᵧ = 275 MPa, σ′ = √11.200 = 106,53 MPa, maka n ≈ 2,60. Latihan: σₓ = 60 MPa, τₓᵧ = 20 MPa, Sᵧ = 240 MPa; hitung σ′. (kunci: √6.000 ≈ 77,46 MPa).</p>
<h4>Batas Cakupan</h4><p>Hasil tidak menilai kelelahan, patahan retak, atau deformasi waktu panjang akibat creep.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan satuan dan geometri ini melengkapi pembandingan kriteria sebelum keputusan desain ditetapkan.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASME BPVC Section VIII; AISC 360.</p>
</details>
<details><summary><h3>D. Studi Penutup: Satu Poros Dinilai dengan Tresca, von Mises, dan Rankine: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan dasar pemilihan kriteria dan menjelaskan alasan teknis keputusan ukuran poros pada pembebanan gabungan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk baja ulet, jadikan Tresca atau von Mises dasar pemeriksaan luluh; Tresca umumnya memberi hasil lebih konservatif.</li><li>Gunakan Rankine sebagai pemeriksaan batas tegangan normal, bukan pengganti otomatis kriteria luluh ulet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain yang dapat ditelusuri menghubungkan data bahan, keadaan tegangan, faktor keamanan sasaran, serta batas pemakaian komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada keadaan tegangan bidang, σᵥₘ = √(σ₁² − σ₁σ₂ + σ₂²). Tresca memberi n = Sᵧ/(σ₁ − σ₃).</p>
<h4>Contoh &amp; latihan</h4><p>Ambil σ₁ = 150 MPa, σ₂ = 0, σ₃ = −50 MPa, dan Sᵧ = 300 MPa. Tresca menghasilkan n = 1,50; von Mises memberi σᵥₘ = √32.500 ≈ 180,28 MPa dan n ≈ 1,66. Untuk sasaran n = 1,5, kedua kriteria lolos; Tresca mengendalikan pilihan. Latihan: jika selisih ekstrem 240 MPa dan Sᵧ = 360 MPa, berapa n Tresca? (kunci: 1,50).</p>
<h4>Batas Cakupan</h4><p>Keputusan berlaku hanya untuk data dan beban yang dinyatakan; verifikasi dimensi aktual tetap diperlukan.</p>
<h4>Keterkaitan</h4><p>Dokumentasikan asumsi agar peninjau dapat mengulang pemeriksaan simbolik dan numerik.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; AWS D1.1; ASTM A36.</p>
</details>
<details><summary><h3>E. Studi Penutup: Satu Poros Dinilai dengan Tresca, von Mises, dan Rankine: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi yang dipakai dalam lembar hitung poros dan mencegah salah tafsir besaran mekanika.</p>
<h4>Poin bahasan</h4><ul><li>Tulis indeks sumbu secara konsisten serta tandai tegangan tarik dan tekan dengan tanda yang sesuai.</li><li>Cantumkan satuan pada data masukan, hasil antara, dan faktor keamanan tanpa satuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ menyatakan tegangan normal, τ tegangan geser, ε regangan normal, dan ν rasio Poisson; M ialah momen lentur, T torsi, P gaya, dan d diameter.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk material rapuh pada σ₁ > 0 dan σ₃ < 0, Coulomb-Mohr: σ₁/Sᵤₜ − σ₃/Sᵤ꜀ = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Jika σ₁ = 60 MPa, σ₃ = −90 MPa, Sᵤₜ = 300 MPa, dan Sᵤ꜀ = 600 MPa, maka 1/n = 0,20 + 0,15 = 0,35, sehingga n ≈ 2,86. Latihan: σ₁ = 80 MPa, σ₃ = −40 MPa, Sᵤₜ = 400 MPa, Sᵤ꜀ = 800 MPa; tentukan n. (kunci: 1/n = 0,25; n = 4).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini ditujukan bagi material rapuh dengan kekuatan tarik dan tekan berbeda; jangan menerapkannya tanpa data kekuatan yang sesuai.</p>
<h4>Keterkaitan</h4><p>Notasi yang seragam membuat keputusan pada Subbab D dapat diaudit dan direproduksi.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
</details>
<details><summary><h2>Bab 18: Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan keruntuhan tekan dan tekuk lokal sebagai pemeriksaan tambahan yang tidak dapat digantikan oleh kriteria kegagalan statik berbasis tegangan. Pembahasan dibatasi pada keputusan desain, persamaan pendekatan, prosedur evaluasi, serta penggunaan acuan standar.</p>
<details><summary><h3>A. Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alasan pemeriksaan kestabilan dan kapasitas tekan perlu melengkapi evaluasi tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Kriteria tegangan menilai keadaan material, tetapi tidak selalu menangkap hilangnya kestabilan bentuk.</li><li>Desain akhir memeriksa tekan material, tekuk elemen, sambungan, serta batas layanan yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tekuk lokal ialah ketidakstabilan pada bagian pelat atau dinding penampang, sementara tekuk batang melibatkan deformasi global komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang ideal: Pcr = π²EI/(KL)². Persamaan ini memberi beban kritis elastik, bukan kapasitas desain langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Batang sendi-sendi dengan E = 200 GPa, I = 8 × 10⁻⁶ m⁴, dan L = 2 m memiliki Pcr ≈ 3,95 MN. Latihan: jika panjang efektif menjadi 3 m, tentukan Pcr (kunci: ≈ 1,75 MN).</p>
<h4>Batas Cakupan</h4><p>Rumus Euler mengandaikan batang lurus, elastik, dan beban sentris; eksentrisitas atau plastisitas memerlukan evaluasi lain.</p>
<h4>Keterkaitan</h4><p>Hasil pemeriksaan ini melengkapi, bukan mengganti, kriteria Rankine, Tresca, von Mises, atau Coulomb-Mohr.</p>
<p><strong>Sumber:</strong> AISC 360, Bab E; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>B. Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan notasi agar persamaan tekuk dan kapasitas tekan diterapkan dengan dimensi konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan satu sistem satuan secara konsisten untuk geometri, gaya, dan sifat bahan.</li><li>Bedakan panjang efektif batang dari panjang fisik dan lebar pelat dari tebalnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E adalah modulus elastisitas (Pa); I momen inersia luas (m⁴); K faktor panjang efektif; L panjang batang (m); P gaya tekan (N); ν rasio Poisson tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tegangan rata-rata tekan σc = P/A, dengan A dalam m² dan σc dalam Pa. Kelangsingan geometrik pelat dapat dinyatakan sebagai b/t.</p>
<h4>Contoh &amp; latihan</h4><p>Gaya 180 kN pada luas 2.400 mm² menghasilkan σc = 75 MPa. Latihan: P = 96 kN dan A = 1.600 mm²; cari σc (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Tegangan rata-rata tidak menunjukkan distribusi lokal akibat lubang, tumpuan, atau ketidaksempurnaan bentuk.</p>
<h4>Keterkaitan</h4><p>Notasi yang seragam memudahkan perbandingan kapasitas hitung dengan nilai izin pada standar.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; ASTM E8/E8M.</p>
</details>
<details><summary><h3>C. Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memaparkan model elastik untuk memperkirakan awal tekuk lokal pelat tekan.</p>
<h4>Poin bahasan</h4><ul><li>Koefisien k mencerminkan kondisi tepi dan bentuk dukungan elemen.</li><li>Nilai kritis elastik perlu ditafsirkan sesuai rentang kelangsingan dan ketentuan desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tekuk pelat adalah ketidakstabilan elemen pelat yang menerima tegangan tekan dalam bidangnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pelat ideal, σcr = kπ²E/[12(1 − ν²)](t/b)². Di sini t tebal pelat dan b lebar rata-rata elemen.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan k = 4, E = 200 GPa, ν = 0,30, dan t/b = 0,01, diperoleh σcr ≈ 72,3 MPa. Latihan: jika t/b = 0,02 dengan parameter lain tetap, tentukan σcr (kunci: ≈ 289 MPa).</p>
<h4>Batas Cakupan</h4><p>Model mengandaikan pelat datar, homogen, elastik, serta batas yang sesuai; tegangan sisa dan cacat dapat menurunkan kapasitas.</p>
<h4>Keterkaitan</h4><p>Nilai ini membantu mengenali elemen langsing, tetapi pemeriksaan desain harus mengikuti aturan standar yang berlaku.</p>
<p><strong>Sumber:</strong> AISC 360, Bab B dan F; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>D. Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan pemeriksaan praktis dari penentuan gaya hingga keputusan kelayakan.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan kombinasi beban dan kondisi tumpuan sebelum menghitung kapasitas.</li><li>Periksa elemen penampang, batang keseluruhan, serta jalur penyaluran gaya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio pemanfaatan membandingkan tuntutan beban dengan kapasitas desain yang ditetapkan oleh metode standar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan sederhana, U = P/Pizin; syarat penerimaan adalah U ≤ 1. Kapasitas izin wajib berasal dari metode yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Jika P = 240 kN dan Pizin = 300 kN, U = 0,80 sehingga lolos pemeriksaan tersebut. Latihan: P = 315 kN, Pizin = 280 kN (kunci: U = 1,125, tidak memenuhi).</p>
<h4>Batas Cakupan</h4><p>Rasio ini tidak mencakup interaksi lentur-tekan, kecuali persamaan interaksi standar turut diterapkan.</p>
<h4>Keterkaitan</h4><p>Jika hasil gagal, perbesar penampang, kurangi panjang tak terkekang, atau perbaiki pengekangan dan sambungan.</p>
<p><strong>Sumber:</strong> AISC 360, Bab E; ASME BPVC Section VIII, Division 1.</p>
</details>
<details><summary><h3>E. Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pembacaan batas elemen dan kapasitas dalam dokumen desain resmi.</p>
<h4>Poin bahasan</h4><ul><li>Pilih tabel berdasarkan jenis elemen, kondisi batas, serta metode desain.</li><li>Pastikan satuan, edisi, dan catatan kaki cocok dengan kasus yang dianalisis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio lebar terhadap tebal b/t digunakan standar untuk mengelompokkan elemen penampang menurut kelangsingannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan b/t aktual dengan batas λr atau λp yang didefinisikan standar; simbol dan penerapannya mengikuti ketentuan dokumen terkait.</p>
<h4>Contoh &amp; latihan</h4><p>Jika b/t = 28 dan tabel menetapkan λr = 34, elemen berada di bawah batas langsing λr. Latihan: b/t = 41 dengan λr = 36 (kunci: melampaui λr; perlakukan menurut ketentuan elemen langsing).</p>
<h4>Batas Cakupan</h4><p>Angka tabel tidak boleh dipindahkan ke geometri atau material di luar ruang lingkup standarnya.</p>
<h4>Keterkaitan</h4><p>Pembacaan tepat mencegah penggunaan tegangan kritis teoritis sebagai kapasitas desain tanpa faktor dan pemeriksaan tambahan.</p>
<p><strong>Sumber:</strong> AISC 360, Bab B; AWS D1.1, Structural Welding Code, Steel.</p>
</details>
<details><summary><h3>F. Kegagalan Tekan dan Tekuk Lokal sebagai Batas di Luar Kriteria Tegangan Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum keputusan penerimaan dengan mempertimbangkan ketidakpastian dan faktor desain.</p>
<h4>Poin bahasan</h4><ul><li>Kapasitas nominal bukan nilai kerja yang otomatis boleh digunakan.</li><li>Faktor reduksi atau faktor keamanan harus diambil dari pendekatan desain yang dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah perbandingan kapasitas acuan terhadap tuntutan, sedangkan faktor reduksi mengubah kapasitas nominal menjadi kapasitas desain.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam format tegangan izin sederhana, n = Pcr/P; penerimaan mensyaratkan n ≥ nmin yang ditentukan dasar desain.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitas acuan 510 kN terhadap beban 170 kN memberi n = 3,00. Latihan: kapasitas 420 kN dan tuntutan 210 kN (kunci: n = 2,00; diterima hanya bila nmin ≤ 2,00).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur faktor beban, faktor reduksi, dan faktor keamanan dari format desain berbeda.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir juga perlu memastikan sambungan mampu menyalurkan gaya tanpa kegagalan tekan lokal.</p>
<p><strong>Sumber:</strong> AISC 360, Bab B dan E; ASME BPVC Section VIII, Division 1.</p>
</details>
</details>
<details><summary><h2>Bab 19: Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kriteria kegagalan statik pada sambungan las melalui alur pemeriksaan yang dapat ditelusuri dari geometri hingga keputusan desain. Perhitungan dibatasi pada pembebanan statik; kelelahan, patahan retak, dan creep tidak dibahas.</p>
<details><summary><h3>A. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan pemeriksaan sambungan las dari data geometri dan beban sampai penilaian terhadap batas luluh.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan jenis las, panjang efektif, ukuran kaki, dan tebal tenggorok efektif.</li><li>Uraikan gaya serta momen menjadi komponen tegangan pada bidang las.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan tenggorok nominal adalah gaya yang ditahan dibagi luas efektif las, bukan luas penampang kaki las.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk las sudut, a = 0,707z dan A = aL; untuk geser sederhana, τ = P/A. Tresca memberi n = Sy/(σ1 − σ3).</p>
<h4>Contoh &amp; latihan</h4><p>Las dengan z = 4 mm dan L = 100 mm memiliki A = 282,8 mm². Jika P = 5,66 kN, τ = 20,0 MPa; dengan Sy = 240 MPa dan keadaan geser murni, σ1 − σ3 = 40 MPa sehingga n = 6,00. Latihan: z = 5 mm, L = 80 mm, P = 5,66 kN (kunci: A = 282,8 mm²; τ = 20,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Model ini menganggap distribusi tegangan nominal merata dan tidak menggantikan pemeriksaan detail geometri atau ketentuan kode.</p>
<h4>Keterkaitan</h4><p>Hasil prosedur menjadi masukan untuk membaca nilai izin, menentukan faktor keamanan, dan membandingkan hitungan independen.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; AWS D1.1; AISC 360.</p>
</details>
<details><summary><h3>B. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data material dan ketentuan standar tanpa mencampur nilai minimum, nilai nominal, serta tegangan izin.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan satuan dan kondisi produk cocok dengan dokumen sumber.</li><li>Bedakan kekuatan tarik, kekuatan luluh, serta nilai desain yang telah dikalikan faktor kode.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan tarik ultimit Sut dan tegangan tekan ultimit Suc adalah batas kekuatan material yang dipakai dalam evaluasi Rankine atau Coulomb-Mohr.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine: σ1 ≤ Sut dan σ3 ≥ −Suc. Untuk kasus σ1 > 0 dan σ3 < 0, Coulomb-Mohr memberi σ1/Sut − σ3/Suc = 1/n.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data material, ambil Sut = 300 MPa dan Suc = 240 MPa; tegangan utama las adalah σ1 = 75 MPa serta σ3 = −30 MPa. Rankine memberi rasio maksimum 75/300 = 0,25, sehingga n = 4,00. Latihan: Sut = 280 MPa, Suc = 200 MPa, σ1 = 56 MPa, σ3 = −20 MPa (kunci: rasio Rankine = 0,28; n = 3,57).</p>
<h4>Batas Cakupan</h4><p>Nilai tabel tidak otomatis menjadi tegangan izin; periksa edisi standar, kategori sambungan, dan persyaratan inspeksi yang berlaku.</p>
<h4>Keterkaitan</h4><p>Pembacaan yang benar menghubungkan sifat material dengan kriteria batas aman pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> ASTM A36; ASTM E8/E8M; AWS D1.1; ASME BPVC Section VIII, Division 1.</p>
</details>
<details><summary><h3>C. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan keputusan aman atau tidak aman dengan membandingkan tuntutan tegangan terhadap kapasitas material.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan kriteria yang digunakan sebelum menghitung margin.</li><li>Tentukan apakah Sy merujuk pada logam las atau material dasar yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n menyatakan perbandingan kapasitas terhadap tuntutan menurut model kegagalan yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: τmaks = (σ1 − σ3)/2 ≤ Sy/2; n = Sy/(σ1 − σ3); Sy_s = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σ1 = 100 MPa dan σ3 = −20 MPa, selisih tegangan utama ialah 120 MPa. Dengan Sy = 300 MPa, τmaks = 60 MPa, sedangkan Sy_s = 150 MPa; faktor keamanan Tresca n = 300/120 = 2,50. Latihan: σ1 = 90 MPa, σ3 = −30 MPa, Sy = 240 MPa (kunci: τmaks = 60 MPa; n = 2,00).</p>
<h4>Batas Cakupan</h4><p>Angka n yang memadai bergantung pada konsekuensi kegagalan, ketidakpastian beban, dan aturan desain; jangan menetapkan ambang universal.</p>
<h4>Keterkaitan</h4><p>Nilai keamanan perlu ditafsirkan bersama kemungkinan mode gagal fisik pada sambungan.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; AWS D1.1; ASME BPVC Section VIII.</p>
</details>
<details><summary><h3>D. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kerusakan statik yang mungkin terjadi dan mengaitkannya dengan pemeriksaan tegangan yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Periksa luluh pada tenggorok las dan material dasar.</li><li>Tinjau kapasitas tarik, tekan, serta geser menurut arah beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Energi distorsi mengukur bagian energi regangan yang mengubah bentuk tanpa mengubah volume; kriterianya lazim digunakan untuk material ulet.</p>
<h4>Rumus &amp; prosedur</h4><p>von Mises: σ′ = √(σ1² − σ1σ2 + σ2²) untuk σ3 = 0; n = Sy/σ′; Sy_s = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Pada keadaan σx = 80 MPa dan τxy = 30 MPa, σ′ = √(80² + 3·30²) = 95,39 MPa. Jika Sy = 250 MPa, n = 2,62. Latihan: σx = 60 MPa, τxy = 40 MPa, Sy = 275 MPa (kunci: σ′ = 91,65 MPa; n = 3,00).</p>
<h4>Batas Cakupan</h4><p>Persamaan tersebut mengasumsikan tegangan bidang dengan komponen yang dinyatakan; tegangan lokal pada ujung las memerlukan evaluasi tersendiri.</p>
<h4>Keterkaitan</h4><p>Mode yang teridentifikasi menentukan apakah pemeriksaan perlu berfokus pada luluh, patah rapuh, atau kapasitas sambungan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Beer dan Johnston, Mechanics of Materials, edisi ke-8; AWS D1.1.</p>
</details>
<details><summary><h3>E. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih komponen pendukung sambungan berdasarkan data katalog yang dapat diverifikasi dan cocok dengan kondisi kerja.</p>
<h4>Poin bahasan</h4><ul><li>Periksa kapasitas terukur, bahan, dimensi, dan konfigurasi pemasangan.</li><li>Pastikan rating berlaku untuk arah beban dan kondisi tumpuan yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas katalog adalah nilai yang dinyatakan pabrikan untuk konfigurasi tertentu; nilai itu tidak boleh dianggap berlaku bagi pemasangan berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio pemanfaatan u = P_d/P_r; penerimaan memerlukan u ≤ 1 jika P_r merupakan kapasitas desain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah braket katalog memiliki kapasitas desain P_r = 8 kN pada arah tarik yang sesuai. Beban statik P_d = 5 kN menghasilkan u = 5/8 = 0,625, sehingga pemanfaatan kapasitas sebesar 62,5% (di bawah batas 100%). Latihan: P_r = 6 kN dan P_d = 4,5 kN (kunci: u = 0,75; memenuhi batas katalog).</p>
<h4>Batas Cakupan</h4><p>Rating produk tidak membuktikan kekuatan las yang menyatukannya; sambungan tetap perlu dihitung dengan sifat material dan geometri aktual.</p>
<h4>Keterkaitan</h4><p>Pemilihan komponen melengkapi analisis sambungan, sedangkan pengecekan tangan membantu menemukan salah baca data katalog.</p>
<p><strong>Sumber:</strong> Katalog teknis pabrikan yang berlaku; AWS D1.1; AISC 360; ASTM A36.</p>
</details>
<details><summary><h3>F. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonfirmasi hasil perhitungan dengan estimasi independen yang transparan dan konsisten satuan.</p>
<h4>Poin bahasan</h4><ul><li>Hitung ulang luas tenggorok dari ukuran serta panjang efektif.</li><li>Bandingkan tegangan nominal dengan hasil perangkat lunak atau tabel desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah evaluasi kedua dengan pendekatan sederhana untuk menguji kewajaran hasil utama, bukan pengganti analisis lengkap.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk gaya geser langsung, τ = P/(0,707zL); untuk pembebanan gabungan, komponen tegangan harus digabung sesuai kriteria material.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan z = 6 mm, L = 120 mm, dan P = 7,2 kN, luas efektif A = 509,0 mm² sehingga τ = 14,15 MPa. Hasil ini dapat dibandingkan dengan model numerik pada lokasi dan definisi tegangan yang setara. Latihan: z = 8 mm, L = 90 mm, P = 6,0 kN (kunci: A = 509,0 mm²; τ = 11,79 MPa).</p>
<h4>Batas Cakupan</h4><p>Kesamaan angka tidak menjamin model benar jika pembagian beban, eksentrisitas, atau kekangan dimodelkan keliru.</p>
<h4>Keterkaitan</h4><p>Selisih yang besar mengarahkan pemeriksa kembali ke asumsi, sebelum kesimpulan keselamatan dibuat.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; Hibbeler, Mechanics of Materials, edisi ke-10; AWS D1.1.</p>
</details>
<details><summary><h3>G. Kriteria Kegagalan untuk Sambungan Las Sekilas Penerapan Kriteria Statik: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kekeliruan pengukuran dan penerapan rumus saat pemeriksaan sambungan dalam pekerjaan fabrikasi.</p>
<h4>Poin bahasan</h4><ul><li>Jangan memakai ukuran kaki las sebagai tebal tenggorok efektif.</li><li>Hindari mencampur N, kN, mm, dan m dalam satu hitungan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tebal tenggorok efektif las sudut ideal adalah jarak terpendek melalui bidang las yang memindahkan beban.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kaki z, gunakan a = 0,707z; luas efektif satu jalur ialah A = aL, dengan z dan L dalam satuan yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Jika z = 5 mm dan L = 100 mm, maka a = 3,535 mm dan A = 353,5 mm². Beban P = 8 kN menghasilkan τ = 22,63 MPa. Latihan: z = 6 mm, L = 80 mm, P = 6 kN (kunci: A = 339,4 mm²; τ = 17,68 MPa).</p>
<h4>Batas Cakupan</h4><p>Faktor 0,707 berlaku untuk las sudut ideal dengan kaki sama; bentuk aktual, penetrasi, dan ketentuan kode dapat mengubah evaluasi.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan lapangan menutup alur bab dengan menghubungkan ukuran aktual dan hasil desain statik.</p>
<p><strong>Sumber:</strong> AWS D1.1; AISC 360; ASTM A36; ASTM E8/E8M.</p>
</details>
</details>
<details><summary><h2>Bab 20: Pengaruh Tegangan Tiga Sumbu terhadap Pilihan Kriteria Material Liat Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah bagaimana keadaan tegangan tiga sumbu memengaruhi pemilihan kriteria luluh pada material liat, lalu menghubungkan analisis tersebut dengan pemilihan komponen dan pemeriksaan desain. Fokusnya adalah kegagalan statik; kelelahan, patahan retak, dan creep berada di luar cakupan.</p>
<details><summary><h3>A. Pengaruh Tegangan Tiga Sumbu terhadap Pilihan Kriteria Material Liat Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan luluh akibat distorsi dari pengaruh tekanan hidrostatik pada material liat.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan utama perlu diurutkan sebagai σ1 ≥ σ2 ≥ σ3.</li><li>Tresca dan von Mises menilai luluh, bukan umur lelah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan tiga sumbu berarti tiga tegangan utama bekerja pada titik yang sama; komponen hidrostatik seragam tidak menimbulkan distorsi menurut von Mises.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: n = Sy/(σ1 − σ3). von Mises: σ' = √(σ1² − σ1σ2 + σ2²), dengan σ3 = 0 pada keadaan tegangan bidang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada σ1 = 150 MPa, σ2 = 40 MPa, σ3 = −20 MPa, Tresca memberi n = 250/170 = 1,47 untuk Sy = 250 MPa; von Mises memberi σ' = √21.100 = 145,3 MPa dan n = 1,72. Latihan: σ1 = 120, σ2 = 30, σ3 = −10 MPa, Sy = 240 MPa; hitung n Tresca (kunci: 240/130 = 1,85).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini tidak menggantikan pemeriksaan retak, kelelahan, atau ketidakstabilan.</p>
<h4>Keterkaitan</h4><p>Gunakan mode luluh yang relevan sebelum memilih dimensi atau komponen.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, bab 5; Beer & Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>B. Pengaruh Tegangan Tiga Sumbu terhadap Pilihan Kriteria Material Liat Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan hasil kriteria luluh dengan data katalog serta batas pemakaian komponen.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan nilai Sy, kondisi perlakuan, dan satuan cocok dengan produk.</li><li>Beban katalog bukan otomatis tegangan izin untuk semua keadaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan komponen katalog ialah pencocokan kapasitas terbitan pabrikan dengan beban, geometri, material, dan kondisi pemasangan yang diperkirakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan von Mises, n = Sy/σ'; untuk Tresca, Sys = 0,50·Sy. Faktor keamanan harus memenuhi ketentuan desain yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder hidrolik katalog dengan Sy = 355 MPa bekerja pada tegangan radial σr = -40 MPa, tangensial σθ = 160 MPa, dan aksial σz = 60 MPa. Tegangan von Mises 3D σ' = √[0,5×((160-60)² + (60+40)² + (-40-160)²)] = √[0,5×(10000+10000+40000)] = 175,72 MPa, sehingga n = 355/173,2 = 2,05. Latihan: hitung τmaks Tresca untuk σ1 = 160 MPa dan σ3 = -40 MPa (kunci: 100,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Data katalog tidak membuktikan kapasitas sambungan, mutu aktual, atau kesesuaian lingkungan kerja.</p>
<h4>Keterkaitan</h4><p>Periksa lembar data, toleransi, sertifikasi, dan syarat pemasangan sebelum menetapkan nomor komponen.</p>
<p><strong>Sumber:</strong> ASME BPVC Section VIII; AISC 360; ASTM A36; ASTM E8.</p>
</details>
<details><summary><h3>C. Pengaruh Tegangan Tiga Sumbu terhadap Pilihan Kriteria Material Liat Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan pemeriksaan independen terhadap hasil analisis tegangan dan faktor keamanan.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan tegangan ekuivalen dengan batas luluh yang sesuai.</li><li>Periksa tanda, urutan tegangan utama, dan konsistensi satuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah penghitungan ulang dengan pendekatan berbeda untuk mendeteksi kesalahan pemodelan, aritmetika, atau interpretasi hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada geser bidang: σ' = √(σx² + 3τxy²). Tresca memakai selisih tegangan utama; Sys = 0,50·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Elemen ruang menerima σ1 = 180 MPa, σ2 = 90 MPa, dan σ3 = 30 MPa. Hitungan tangan von Mises 3D menghasilkan σ' = √[0,5×((180-90)² + (90-30)² + (30-180)²)] = √[0,5×(8100+3600+22500)] = 130,8 MPa; sedangkan Tresca memberi σ1 - σ3 = 150,0 MPa (14,7% lebih konservatif). Latihan: hitung σ' bila σ1 = 120, σ2 = 120, σ3 = 20 MPa (kunci: 100,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus keadaan tegangan bidang tidak boleh dipakai tanpa memeriksa apakah σy dan tegangan keluar bidang memang nol.</p>
<h4>Keterkaitan</h4><p>Bandingkan hitungan tangan dengan keluaran perangkat lunak pada titik kritis yang sama.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Shigley, edisi ke-11, bab 5.</p>
</details>
<details><summary><h3>D. Pengaruh Tegangan Tiga Sumbu terhadap Pilihan Kriteria Material Liat Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan pemeriksaan material dan pelaksanaan yang dapat mengubah kondisi tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan tegangan geser maksimum dengan tegangan ekuivalen von Mises.</li><li>Tandai arah sumbu, lokasi ukur, dan nilai beban secara jelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika asumsi analisis tidak sesuai dengan geometri, bahan, atau cara komponen dipasang dan dibebani.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine memeriksa σ1 ≤ Sut dan σ3 ≥ −Suc; untuk luluh material liat, evaluasi Tresca atau von Mises sesuai dasar desain.</p>
<h4>Contoh &amp; latihan</h4><p>Blok baja pada kedalaman laut menerima tegangan tekan hidrostatik murni σ1 = σ2 = σ3 = -150 MPa. Teknisi sering mengira material akan luluh, padahal tegangan von Mises σ' = √[0,5×(0²+0²+0²)] = 0 MPa dan τmaks Tresca = 0 MPa (tidak terjadi luluh distorsi). Latihan: berapa σ' bila σ1 = σ2 = σ3 = -220 MPa? (kunci: 0 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan statik ini tidak menilai cacat las, keausan, atau beban berulang.</p>
<h4>Keterkaitan</h4><p>Verifikasi pemasangan dan kondisi aktual sebelum menerima hasil hitungan sebagai dasar kerja.</p>
<p><strong>Sumber:</strong> AWS D1.1; ASTM E8; AISC 360.</p>
</details>
<details><summary><h3>E. Pengaruh Tegangan Tiga Sumbu terhadap Pilihan Kriteria Material Liat Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan pilihan kriteria dan keputusan desain berdasarkan bukti perhitungan serta penggunaan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Untuk logam liat, pilih Tresca atau von Mises sesuai ketentuan proyek.</li><li>Gunakan Rankine atau Coulomb-Mohr terutama saat material rapuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir mendokumentasikan kriteria yang dipilih, hasil pemeriksaan, asumsi, dan alasan teknis penerimaannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ1 > 0 dan σ3 < 0, Coulomb-Mohr: σ1/Sut − σ3/Suc = 1/n; kriteria tersebut ditujukan bagi material rapuh.</p>
<h4>Contoh &amp; latihan</h4><p>Blok hidrolik baja (Sy = 400 MPa) memiliki σ1 = 220 MPa, σ2 = 100 MPa, σ3 = -20 MPa. Kriteria von Mises memberi σ' = √[0,5×(120²+120²+240²)] = 207,8 MPa (n = 1,92), sedangkan Tresca memberi σ1 - σ3 = 240 MPa (n = 1,67); desainer memilih von Mises untuk efisiensi bobot atau Tresca untuk margin ekstra. Latihan: hitung n Tresca jika Sy = 360 MPa dan σ1 - σ3 = 240 MPa (kunci: 1,50).</p>
<h4>Batas Cakupan</h4><p>Penerimaan tetap tunduk pada kode, faktor keamanan, dan persyaratan mutu proyek.</p>
<h4>Keterkaitan</h4><p>Catat dasar pemilihan, lalu pastikan komponen poros, balok, atau sambungan memenuhi kondisi beban nyata.</p>
<p><strong>Sumber:</strong> Shigley, edisi ke-11, bab 5; ASME BPVC Section VIII; AWS D1.1.</p>
</details>
</details>
<details><summary><h2>Bab 21: Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemilihan kriteria kegagalan statik yang mengendalikan ukuran komponen pada tiga keadaan pembebanan. Setiap keputusan menghubungkan model tegangan, sifat material, faktor keamanan, serta batas penggunaan standar.</p>
<details><summary><h3>A. Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan saat menerjemahkan hasil ukur atau hitung menjadi keputusan ukuran komponen.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan tegangan utama dari tegangan geser pada poros berputar statik.</li><li>Jangan menganggap baja ulet dan besi tuang memiliki kriteria identik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kriteria pengendali ialah teori kegagalan yang menghasilkan batas ukuran paling ketat untuk material dan keadaan tegangan yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tresca: n = Sy/(σ1 − σ3), dengan Sys = 0,50·Sy. Rankine memeriksa σ1 ≤ Sut dan σ3 ≥ −Suc.</p>
<h4>Contoh &amp; latihan</h4><p>Poros ulet memiliki σ1 = 90 MPa, σ3 = −30 MPa, Sy = 150 MPa; n Tresca = 150/120 = 1,25. Latihan: bila σ1 = 70 MPa, σ3 = −50 MPa, Sy = 180 MPa, tentukan n (kunci: 1,50).</p>
<h4>Batas Cakupan</h4><p>Nilai tegangan harus mewakili titik kritis dan mencakup kombinasi beban statik yang relevan; kelelahan tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Gunakan pemeriksaan ini sebelum menetapkan diameter poros, dimensi balok, atau ukuran sambungan.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5; ASTM E8/E8M.</p>
</details>
<details><summary><h3>B. Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan teori yang sesuai setelah material, pembebanan, dan mode tegangan dikenali.</p>
<h4>Poin bahasan</h4><ul><li>Untuk baja ulet dengan gabungan tegangan normal dan geser, bandingkan Tresca dan von Mises.</li><li>Untuk material rapuh, periksa kekuatan tarik serta tekan secara terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir memilih kriteria yang sesuai dengan perilaku material, bukan sekadar teori yang menghasilkan ukuran terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada tegangan bidang, σ′ = √(σx² + 3τxy²), lalu n = Sy/σ′; von Mises memakai Sys = 0,577·Sy.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk σx = 80 MPa, τxy = 30 MPa, Sy = 180 MPa, σ′ = √9100 = 95,39 MPa dan n = 1,89. Latihan: σx = 60 MPa, τxy = 40 MPa, Sy = 200 MPa (kunci: σ′ = 91,65 MPa; n = 2,18).</p>
<h4>Batas Cakupan</h4><p>Nilai von Mises ini berlaku bagi material ulet isotropik dalam pendekatan elastis linier; verifikasi faktor keamanan rancangan tetap diperlukan.</p>
<h4>Keterkaitan</h4><p>Keputusan tersebut diterapkan pada poros, balok, dan sambungan setelah kondisi tumpuan serta jalur beban dipastikan.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; Hibbeler, Mechanics of Materials, edisi ke-10.</p>
</details>
<details><summary><h3>C. Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca simbol kekuatan dan tegangan tanpa tertukar antara besaran material dan hasil analisis.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan MPa atau N/mm² secara konsisten untuk tegangan.</li><li>Tentukan tanda tarik positif dan tekan negatif sebelum mengevaluasi kriteria.</li></ul>
<h4>Definisi &amp; notasi</h4><p>σ1 dan σ3 ialah tegangan utama terbesar dan terkecil; Sut menyatakan kekuatan tarik ultimit, sedangkan Suc menyatakan kekuatan tekan ultimit.</p>
<h4>Rumus &amp; prosedur</h4><p>Rankine mensyaratkan σ1 ≤ Sut serta σ3 ≥ −Suc. Faktor keamanan terhadap tarik atau tekan diperoleh dari kekuatan terkait dibagi tegangan mutlak terkait.</p>
<h4>Contoh &amp; latihan</h4><p>Material rapuh memiliki σ1 = 40 MPa, σ3 = −100 MPa, Sut = 120 MPa, Suc = 160 MPa. Faktor tarik 3,00 dan tekan 1,60, sehingga n pengendali = 1,60. Latihan: σ1 = 30 MPa, σ3 = −90 MPa, Sut = 150 MPa, Suc = 180 MPa (kunci: n = 2,00).</p>
<h4>Batas Cakupan</h4><p>Simbol Sy berarti kekuatan luluh; jangan menggantinya dengan Sut tanpa alasan berbasis spesifikasi material.</p>
<h4>Keterkaitan</h4><p>Notasi yang seragam memudahkan pencatatan beban, hasil pengukuran, dan pemeriksaan ukuran pada gambar kerja.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Shigley, Mechanical Engineering Design, edisi ke-11, Bab 5.</p>
</details>
<details><summary><h3>D. Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan kerja dengan memahami wilayah tegangan yang mendasari kriteria.</p>
<h4>Poin bahasan</h4><ul><li>Coulomb-Mohr menggabungkan kekuatan tarik dan tekan bagi material rapuh.</li><li>Tresca dan energi distorsi lazim dipakai untuk penilaian luluh material ulet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja menghubungkan tegangan utama pada titik evaluasi dengan batas kegagalan yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk σ1 > 0 dan σ3 < 0, Coulomb-Mohr: σ1/Sut − σ3/Suc = 1/n. Tresca mensyaratkan (σ1 − σ3)/2 ≤ Sy/2.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan σ1 = 50 MPa, σ3 = −70 MPa, Sut = 200 MPa, Suc = 140 MPa, 1/n = 0,25 + 0,50 = 0,75, sehingga n = 1,33. Latihan: σ1 = 40 MPa, σ3 = −60 MPa, Sut = 160 MPa, Suc = 120 MPa (kunci: n = 1,33).</p>
<h4>Batas Cakupan</h4><p>Persamaan campuran tersebut digunakan hanya ketika tegangan utama bertanda berlawanan; keadaan lain memerlukan cabang kriteria yang sesuai.</p>
<h4>Keterkaitan</h4><p>Asumsi elastis linier dan sifat material perlu selaras dengan data uji sebelum persamaan dipakai untuk menentukan dimensi.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, edisi ke-10; Beer dan Johnston, Mechanics of Materials, edisi ke-8.</p>
</details>
<details><summary><h3>E. Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan hitung yang dapat ditelusuri dari beban hingga faktor keamanan.</p>
<h4>Poin bahasan</h4><ul><li>Gambarkan benda bebas dan tentukan resultan gaya serta momen.</li><li>Evaluasi titik dengan kombinasi tegangan yang paling menuntut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian kerja untuk memperoleh tegangan, menerapkan kriteria, lalu memeriksa kecukupan ukuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan tegangan utama bidang, σ′ = √(σ1² − σ1σ2 + σ2²), dan n = Sy/σ′.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui σ1 = 60 MPa, σ2 = 20 MPa, Sy = 160 MPa. Maka σ′ = √2800 = 52,92 MPa dan n = 3,02. Latihan: σ1 = 75 MPa, σ2 = 15 MPa, Sy = 180 MPa (kunci: σ′ = 67,08 MPa; n = 2,68).</p>
<h4>Batas Cakupan</h4><p>Jangan memasukkan tegangan dari lokasi berbeda ke satu pasangan utama; pastikan komponen tegangan berasal dari titik yang sama.</p>
<h4>Keterkaitan</h4><p>Pada poros, masukkan pengaruh momen lentur dan torsi; pada balok dan sambungan, tentukan titik kritis dari distribusi tegangan.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, edisi ke-8; AISC 360; AWS D1.1.</p>
</details>
<details><summary><h3>F. Latihan Menentukan Kriteria yang Menentukan Ukuran pada Tiga Kasus Beban: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data material dan dokumen standar secara benar untuk mendukung keputusan ukuran.</p>
<h4>Poin bahasan</h4><ul><li>Periksa mutu, kondisi, dan satuan material pada tabel sebelum mengambil Sy atau Sut.</li><li>Bedakan persyaratan desain standar dari kriteria kegagalan teori.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel standar memberi nilai atau ketentuan yang berlaku pada material, geometri, dan lingkup tertentu; grafik membantu membaca hubungan yang dinyatakan dokumen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan luluh sederhana dengan tegangan normal tarik, n = Sy/σ. Penerimaan tetap bergantung pada faktor keamanan dan ketentuan desain yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Baja A36 dengan Sy nominal 250 MPa menerima σ = 125 MPa; rasio Sy/σ = 2,00. Latihan: gunakan Sy = 250 MPa dan σ = 100 MPa (kunci: rasio = 2,50).</p>
<h4>Batas Cakupan</h4><p>Nilai nominal tidak menggantikan verifikasi edisi standar, ketebalan produk, sambungan, atau persyaratan kode yang relevan.</p>
<h4>Keterkaitan</h4><p>Untuk bejana tekan, rangka baja, dan las, rujuk kode terkait; teori statik saja bukan bukti kepatuhan desain.</p>
<p><strong>Sumber:</strong> ASTM A36/A36M; ASME BPVC Section VIII; AISC 360; AWS D1.1.</p>
</details>
</details>