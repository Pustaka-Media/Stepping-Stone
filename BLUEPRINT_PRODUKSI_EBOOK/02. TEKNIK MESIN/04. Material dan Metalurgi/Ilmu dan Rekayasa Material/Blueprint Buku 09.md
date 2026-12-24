<h1>Blueprint Buku 09: Pemilihan Material: Metode Ashby dan Indeks Kinerja</h1>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> Material dan Metalurgi | <strong>Rumpun:</strong> Ilmu dan Rekayasa Material</p>
<p><strong>Versi:</strong> v2 (Upgrade Substantif &amp; Verifikasi Perhitungan Python) | <strong>Tanggal:</strong> 2026-12-25</p>
<p><strong>Batas Cakupan:</strong> Metodologi Ashby: translasi kebutuhan produk, batasan, dan objektif desain (massa, biaya, energi); indeks kinerja (kekuatan/densitas, modulus/densitas); peta bubble Ashby dan screening; trade-off kinerja-biaya-ketersediaan; studi kasus (balok ringan, pegas, wadah tekanan); dokumentasi pemilihan dan komunikasi dengan tim desain. Pembagian peran: buku ini acuan utama untuk topik ini; pasangan wajib rujuk Buku 63 — Memilih Material dengan Cerdas: Metode Ashby (Konstruksi dan Perancangan Mekanikal). TIDAK membahas spesifikasi dan standar komersial material (milik Buku 11 di Material dan Metalurgi), TIDAK membahas audit pemasok penuh (milik Buku 60 di Teknik Produksi dan Manufaktur), dan TIDAK membahas analisis LCA serta daur ulang penuh (milik Buku 10 di Material dan Metalurgi).</p>

<details>
<summary><h2>Peta Sumber Primer &amp; Daftar Pustaka</h2></summary>
<ul>
<li><strong>Ashby, M. F. (2017).</strong> <em>Materials Selection in Mechanical Design</em> (5th ed.). Butterworth-Heinemann / Elsevier. Print ISBN 978-0-08-100599-6 (eBook 978-0-08-100610-8). Digunakan sebagai rujukan utama strategi seleksi 4 tahap, penurunan indeks kinerja, peta bubble log-log, faktor bentuk, fungsi penalti multi-objektif, dan studi kasus rekayasa.</li>
<li><strong>Ashby, M. F. (2021).</strong> <em>Materials and the Environment: Eco-Informed Material Choice</em> (3rd ed.). Butterworth-Heinemann / Elsevier. ISBN 978-0-12-821521-0 (eBook 978-0-12-821526-5). Digunakan untuk pengantar indeks energi terkandung, risiko pasokan material kritis, dan jembatan menuju Buku 10.</li>
<li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-32159-0. Digunakan untuk konteks sifat dasar lintas kelas material, struktur sandwich, ketangguhan retak, dan standar perbandingan mekanis.</li>
<li><strong>Shackelford, J. F. (2021).</strong> <em>Introduction to Materials Science for Engineers</em> (9th ed.). Pearson. ISBN 978-0-13-565012-7. Digunakan untuk hierarki sumber data, metode pembobotan, kompatibilitas manufaktur awal, dan dokumentasi keputusan lintas tim.</li>
</ul>
</details>

<h2>Daftar Bab Buku 09</h2>

<details>
<summary><h2>Bab 1: Strategi Pemilihan Material dan Peta Metode Ashby</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alur empat tahap metode Ashby (translasi, penyaringan, pemeringkatan, dan dokumentasi) serta batas cakupan buku terhadap Buku 11 dan pasangan rujukannya Buku 63.</p>
  <details>
  <summary><h3>A. Empat Tahap Utama Metodologi Ashby</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan urutan logis translasi kebutuhan produk, screening batas atribut, pemeringkatan indeks kinerja, dan verifikasi dokumentasi pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan logis translasi kebutuhan produk, screening batas atribut, pemeringkatan indeks kinerja, dan verifikasi dokumentasi pendukung.</p>
  <h4>Poin bahasan</h4><p>Fungsi, batasan, tujuan, dan variabel bebas sebagai kerangka terstruktur untuk menyaring ribuan material rekayasa menjadi segelintir kandidat.</p>
  <h4>Definisi &amp; notasi</h4><p>4 tahap: Translation → Screening → Ranking → Documentation; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) terjemahkan syarat desain ke bahasa sifat material, 2) buang kandidat yang melanggar batas mutlak, 3) urutkan sisa kandidat memakai indeks kinerja, 4) cek dokumentasi pasokan dan proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memilih material gagang perkakas listrik dimulai dari syarat ringan, isolator listrik, dan tahan jatuh sebelum mengurutkan biaya per unit. Latihan: sebutkan mengapa langkah pemeringkatan tidak boleh mendahului tahap penyaringan (screening).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembelian kontrak pemasok atau penerimaan sertifikat pabrik (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan konseptual bagi seluruh Bab 2–19.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih material favorit berdasarkan kebiasaan tanpa memeriksa alternatif lintas kelas.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Peran dengan Buku 63 dan Batas Cakupan Buku 11</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan posisi Buku 09 sebagai acuan utama metodologi Ashby di rumpun Ilmu dan Rekayasa Material beserta hubungannya dengan Buku 63 dan Buku 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan posisi Buku 09 sebagai acuan utama metodologi Ashby di rumpun Ilmu dan Rekayasa Material beserta hubungannya dengan Buku 63 dan Buku 11.</p>
  <h4>Poin bahasan</h4><p>Sinergi dengan Buku 63 (Konstruksi dan Perancangan Mekanikal) serta pengecualian tegas standar grade/MTC (Buku 11) dan audit pemasok (Buku 60).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas lintas-rumpun: konsep &amp; indeks Ashby di sini, spesifikasi komersial di Buku 11; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan Buku 09 untuk menyusun indeks kinerja dan peta Ashby, 2) konsultasikan Buku 63 untuk integrasi detail desain mesin, 3) rujuk Buku 11 saat menulis spesifikasi grade pengadaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah metode Ashby menetapkan aluminium seri 6000 sebagai pemenang desain balok ringan, insinyur beralih ke Buku 11 untuk memeriksa kode EN/ASTM dan sertifikat 3.1. Latihan: ke buku mana verifikasi heat number dan mill certificate harus dirujuk?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail audit mutu pemasok atau verifikasi kimia MTC.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin antarmuka antar-buku dalam cabang Material dan Metalurgi.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemilihan kelas material otomatis menggantikan kebutuhan spesifikasi komersial resmi.</p>
  </details>
  <details>
  <summary><h3>C. Enam Keluarga Besar Material Rekayasa dalam Peta Ashby</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengelompokkan ribuan material teknik ke dalam enam keluarga utama (logam, polimer, elastomer, keramik, kaca, hibrida/komposit) beserta rentang properti khasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan ribuan material teknik ke dalam enam keluarga utama (logam, polimer, elastomer, keramik, kaca, hibrida/komposit) beserta rentang properti khasnya.</p>
  <h4>Poin bahasan</h4><p>Ciri khas klaster densitas, modulus, kekuatan, dan ketangguhan tiap keluarga pada ruang properti dua dimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi Ashby: Metals, Polymers, Elastomers, Ceramics, Glasses, Hybrids; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali posisi klaster utama tiap keluarga, 2) identifikasi ruang kosong yang belum terisi material tunggal, 3) pertimbangkan hibrida atau busa bila kebutuhan jatuh di ruang kosong tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keramik menawarkan kekakuan dan tahan suhu tinggi namun rapuh, sementara elastomer menempati sudut kekakuan sangat rendah dengan regangan pulih besar. Latihan: keluarga material mana yang umumnya menggabungkan densitas rendah dan kekakuan spesifik tinggi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme ikatan atom mendalam (lihat Buku 01–02).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan peta bubble Ashby pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencari material tunggal tanpa mempertimbangkan komposit ketika syarat desain berada di ruang kosong.</p>
  </details>
  <details>
  <summary><h3>D. Peran Variabel Bebas dalam Pengoptimalan Indeks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan parameter geometri yang dikunci spesifikasi (seperti panjang L) dari variabel bebas yang boleh diubah perancang (seperti luas A atau tebal t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan parameter geometri yang dikunci spesifikasi (seperti panjang L) dari variabel bebas yang boleh diubah perancang (seperti luas A atau tebal t).</p>
  <h4>Poin bahasan</h4><p>Alasan variabel bebas wajib dieliminasi melalui persamaan batasan sebelum indeks kinerja material dapat diisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel bebas = dimensi penampang yang dapat disesuaikan untuk memenuhi batasan fungsi; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis daftar semua variabel pada persamaan tujuan, 2) kenali mana yang tetap oleh fungsi dan mana yang bebas, 3) substitusi variabel bebas dari persamaan batasan ke persamaan tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batang tarik panjang L yang memikul gaya F, luas penampang A bebas diubah sehingga massa dapat dioptimalkan dengan menghilangkan A lewat persamaan kekakuan atau kekuatan. Latihan: pada balok kantilever berpenampang kotak padat, apa variabel bebas umumnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi topologi numerik elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik aljabar penurunan indeks kinerja di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan variabel bebas tetap berada di dalam rumus indeks kinerja sehingga perbandingan tidak adil.</p>
  </details>
  <details>
  <summary><h3>E. Bias Umum dalam Seleksi Material Berbasis Kebiasaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi tiga perangkap psikologis insinyur saat memilih bahan (status quo, melihat satu properti, dan mengabaikan biaya proses).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga perangkap psikologis insinyur saat memilih bahan (status quo, melihat satu properti, dan mengabaikan biaya proses).</p>
  <h4>Poin bahasan</h4><p>Cara metode sistematis Ashby mencegah ketergantungan pada 'yang biasa dipakai di pabrik' sekaligus tetap menghormati kendala manufaktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa objektivitas: bandingkan minimal 3 kelas material berbeda sebelum mengerucut; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis batasan fungsi murni tanpa menyebut nama bahan, 2) jalankan penyaringan objektif, 3) baru pertimbangkan ketersediaan lokal dan biaya peralihan proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: desainer yang langsung menulis 'pakai baja karbon' di draf awal bisa melewatkan penghematan massa 60% dari aluminium ekstrusi pada bingkai non-las. Latihan: sebutkan dua risiko jika nama material dimasukkan terlalu cepat dalam pernyataan fungsi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip seleksi teknis, bukan psikologi organisasi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pentingnya tahap Translasi pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan nama material tertentu di dalam definisi fungsi komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Translasi Kebutuhan Produk: Fungsi, Batasan, Tujuan, dan Variabel Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan spesifikasi produk bahasa sehari-hari ke dalam tabel empat kolom Ashby yang presisi dan bebas bias.</p>
  <details>
  <summary><h3>A. Menyusun Tabel Translasi Empat Kolom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan deskripsi kebutuhan komponen rekayasa menjadi kolom Fungsi, Batasan (Constraints), Tujuan (Objectives), dan Variabel Bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan deskripsi kebutuhan komponen rekayasa menjadi kolom Fungsi, Batasan (Constraints), Tujuan (Objectives), dan Variabel Bebas.</p>
  <h4>Poin bahasan</h4><p>Pola kalimat tepat untuk tiap kolom dan cara membedakan syarat wajib (pass/fail) dari sasaran yang ingin dioptimalkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Template Ashby: Function, Constraints, Objectives, Free Variables; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan fungsi dalam frasa kerja pendek ('menopang beban lentur'), 2) daftarkan syarat wajib non-negosiasi, 3) tetapkan sasaran optimasi (minimalkan massa/biaya/energi), 4) catat dimensi bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk batang tarik ringan rangka sepeda, Fungsi = memikul beban tarik aksial; Batasan = panjang L tetap, tidak luluh pada F, suhu ruang; Tujuan = minimalkan massa; Variabel bebas = luas penampang A dan pilihan material. Latihan: susun 4 kolom translasi untuk pegas pengembali katup kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen proyek atau spesifikasi kontraktual pengadaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input wajib untuk seluruh penurunan indeks di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'harus kuat dan murah' di kolom batasan tanpa angka batas atau sasaran optimasi jelas.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Batasan Negosiasi vs Batasan Mutlak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengklasifikasikan syarat desain menjadi batasan keras (keselamatan, hukum, geometri tetap) dan batasan lunak (preferensi estetika atau target biaya awal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan syarat desain menjadi batasan keras (keselamatan, hukum, geometri tetap) dan batasan lunak (preferensi estetika atau target biaya awal).</p>
  <h4>Poin bahasan</h4><p>Mengapa batasan keras yang terlalu ketat sejak awal dapat membuang material berpotensi besar di tahap screening.</p>
  <h4>Definisi &amp; notasi</h4><p>Hard constraints (wajib lulus) vs soft constraints (dipertimbangkan di trade-off); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) uji setiap syarat: 'apakah produk gagal total jika melanggarnya?', 2) masukkan yang mutlak ke tahap screening, 3) pindahkan yang bisa dinegosiasi ke tahap pemeringkatan trade-off.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu operasi maksimum 200 °C pada ruang mesin adalah batasan keras yang langsung mencoret banyak termoplastik umum, sedangkan warna permukaan dapat disesuaikan lewat pelapisan. Latihan: klasifikasikan 'ketahanan korosi air laut' dan 'tampilan mengilap' pada poros baling-baling kapal.</p>
  <h4>Batas Cakupan</h4><p>Keputusan batas keselamatan hukum tetap mengacu kode resmi (ASME, SNI, AISC).</p>
  <h4>Keterkaitan</h4><p>Mencegah over-constraining saat proses screening di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target biaya bahan baku per kg sebagai batas keras sebelum menghitung efisiensi massa.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Objektif Utama: Massa, Biaya, Volume, dan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan fungsi objektif tunggal atau ganda yang paling relevan dengan sektor industri (dirgantara, otomotif, konsumen, konstruksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan fungsi objektif tunggal atau ganda yang paling relevan dengan sektor industri (dirgantara, otomotif, konsumen, konstruksi).</p>
  <h4>Poin bahasan</h4><p>Alasan dirgantara meminimalkan massa, barang konsumen meminimalkan biaya, dan industri berkelanjutan meminimalkan energi terkandung/CO2.</p>
  <h4>Definisi &amp; notasi</h4><p>Objektif umum: min(m), min(C), min(V), min(E_embodied); rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali sektor pemakai produk, 2) pilih satu objektif dominan untuk putaran awal, 3) tambahkan objektif kedua di Bab 9 bila terjadi konflik nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada satelit, biaya peluncuran per kg sangat mahal sehingga objektif min(m) mengalahkan biaya bahan mentah; sebaliknya pada tiang pagar, min(C) menjadi penentu utama. Latihan: tentukan objektif utama untuk rangka laptop portabel dan jembatan jalan raya.</p>
  <h4>Batas Cakupan</h4><p>Analisis LCA mendalam dan daur ulang penuh dibahas pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menentukan persamaan pembuka ketika menurunkan indeks kinerja di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai objektif min(massa) untuk produk stasioner berbiaya sangat sensitif.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Over-Specification dalam Penerjemahan Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah meluruskan kebiasaan mengonversi syarat umum menjadi batas angka berlebihan yang menyingkirkan kandidat kompetitif secara tidak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kebiasaan mengonversi syarat umum menjadi batas angka berlebihan yang menyingkirkan kandidat kompetitif secara tidak perlu.</p>
  <h4>Poin bahasan</h4><p>Uji sensitivitas sederhana pada angka batas (mis. apakah suhu kerja benar-benar 300 °C atau hanya 120 °C saat beban puncak?).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip batas realistis berbasis kondisi operasi nyata; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa asal tiap angka pada dokumen spesifikasi, 2) bedakan kondisi puncak sesaat vs operasi kontinu, 3) dokumentasikan asumsi di balik setiap angka batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menuliskan syarat 'tahan 500 °C' pada casing motor yang suhu kerjanya hanya 85 °C akan membuang semua aluminium dan polimer rekayasa murah tanpa alasan teknis. Latihan: sebutkan dampak biaya akibat salah menaikkan batas suhu operasi 2 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit keselamatan pabrik atau sertifikasi termal.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas input tahap Screening di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai batas dari proyek lain yang kondisi lingkungannya berbeda jauh.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Translasi: Wadah Minuman, Poros, dan Isolator Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan tiga tabel translasi singkat untuk komponen lintas disiplin guna mengokohkan pemahaman pola translasi Ashby.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga tabel translasi singkat untuk komponen lintas disiplin guna mengokohkan pemahaman pola translasi Ashby.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat pengendali pada kemasan sekali pakai (biaya + penghalang gas), poros transmisi (torsi + kekakuan), dan dinding termos (konduktivitas termal rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Aplikasi multi-domain: mekanis, termal, dan biaya; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kerjakan translasi tiap komponen secara terpisah, 2) bandingkan perbedaan kolom batasan dan objektif, 3) pastikan tak ada nama material tertulis di tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dinding termos, tujuan utama bukan kekuatan melainkan meminimalkan fluks panas sehingga variabel bebas tebal dinding diikat oleh syarat kekakuan minimum wadah. Latihan: tulis satu batasan utama non-mekanis untuk wadah penyimpanan bahan kimia asam.</p>
  <h4>Batas Cakupan</h4><p>Hanya merumuskan translasi; pemilihan akhir dihitung di Bab 11–14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju tahap Screening dan Indeks Kinerja.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 'botol kaca' atau 'poros baja' sebelum tabel translasi selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Penyaringan (Screening) dengan Batas Atribut Mutlak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengeliminasi kandidat yang tidak memenuhi syarat wajib menggunakan batas atribut numerik dan biner (lolos/gagal).</p>
  <details>
  <summary><h3>A. Batas Atribut Numerik: Kekakuan, Suhu, dan Densitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan filter batas bawah dan atas pada sifat fisik terukur untuk menyaring basis data material secara objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan filter batas bawah dan atas pada sifat fisik terukur untuk menyaring basis data material secara objektif.</p>
  <h4>Poin bahasan</h4><p>Contoh batas numerik: T_service,maks ≥ 150 °C, E ≥ 50 GPa, atau ρ ≤ 3,0 Mg/m³ sesuai kebutuhan aplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Screening: M_atribut ≥ M_batas atau M_atribut ≤ M_batas; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ubah tiap batasan keras numerik dari Bab 2 menjadi pertidaksamaan, 2) saring kandidat yang gagal pada salah satu syarat, 3) catat jumlah kandidat tersisa beserta alasan eliminasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat T_maks ≥ 200 °C pada ruang mesin langsung mengeliminasi polimer PE, PP, dan ABS sehingga tersisa logam, keramik, serta polimer suhu tinggi (PEEK, PTFE). Latihan: jika komponen wajib E ≥ 60 GPa dan ρ ≤ 3,0 Mg/m³, kelas material mana yang lolos?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup verifikasi sertifikat laboratorium lot spesifik (Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang penyaring sebelum pemeringkatan indeks di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan ketika menerapkan filter batas suhu (°C vs K) atau modulus (GPa vs MPa).</p>
  </details>
  <details>
  <summary><h3>B. Batas Atribut Biner: Ketahanan Korosi, Mampu Las, dan Toksisitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan kondisi lulus/gagal kualitatif seperti aman pangan (food-safe), tahan air laut, isolator listrik, atau mampu didaur ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kondisi lulus/gagal kualitatif seperti aman pangan (food-safe), tahan air laut, isolator listrik, atau mampu didaur ulang.</p>
  <h4>Poin bahasan</h4><p>Peran kondisi biner dalam mempersempit daftar secara tajam tanpa harus membandingkan angka indeks pada material yang tidak mungkin dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter biner: Ya / Tidak (Pass / Fail); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi syarat kualitatif wajib dari regulasi atau lingkungan, 2) periksa status ketahanan tiap kandidat (sangat baik, cukup, buruk), 3) coret kandidat berstatus buruk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk peralatan bedah medis yang harus disterilisasi berulang dan tahan korosi tubuh, filter biokompatibilitas menyisakan baja tahan karat 316L, paduan titanium, dan Co-Cr. Latihan: sebutkan dua filter biner wajib untuk tangki penyimpanan air minum.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail uji korosi elektrokimia atau sertifikasi FDA penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi filter numerik di subbab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menyaring material dengan label 'tahan korosi' umum tanpa menyebut jenis medium lingkungannya.</p>
  </details>
  <details>
  <summary><h3>C. Filter Kompatibilitas Proses Manufaktur Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai apakah suatu material yang unggul secara sifat dapat dibentuk ke geometri komponen dengan metode produksi yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah suatu material yang unggul secara sifat dapat dibentuk ke geometri komponen dengan metode produksi yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Kaitan antara kelas material dengan kemampuan cor, tempa, ekstrusi, cetak injeksi, permesinan, dan pengelasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kompatibilitas: Material × Bentuk/Ukuran × Proses; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan bentuk umum (pelat, rongga kompleks, batang) dan target volume produksi, 2) cek apakah kandidat dapat diproses dengan biaya wajar, 3) tandai bila memerlukan proses khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk volume 500.000 unit wadah kecil berdinding tipis, pencetakan injeksi polimer langsung mengungguli permesinan CNC logam meski kekuatan logam lebih tinggi. Latihan: mengapa keramik padat tidak cocok dipilih untuk rangka mobil yang harus dilas titik?</p>
  <h4>Batas Cakupan</h4><p>Parameter detail proses produksi dibahas di bidang Teknik Produksi dan Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Mencegah kandidat bagus di atas kertas namun mustahil diproduksi lolos ke tahap akhir.</p>
  <h4>Kesalahan umum</h4><p>Memilih material super-keras tanpa memeriksa apakah bengkel memiliki alat pemotongnya.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Bertahap Saat Kandidat Nol (Over-Constrained)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelesaikan kebuntuan ketika seluruh material dalam basis data tereliminasi akibat batasan yang terlalu ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kebuntuan ketika seluruh material dalam basis data tereliminasi akibat batasan yang terlalu ekstrem.</p>
  <h4>Poin bahasan</h4><p>Prosedur melonggarkan batasan lunak, meninjau ulang geometri penampang, atau berpindah ke material hibrida/komposit/pelapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur pemulihan: cek satuan → cek asumsi puncak → longgarkan batas → solusi hibrida; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) audit ulang apakah ada salah ketik satuan batas, 2) evaluasi ulang apakah beban puncak bisa diturunkan lewat desain bentuk, 3) jika tetap buntu, pertimbangkan pelapisan permukaan atau komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika komponen menuntut sekaligus sangat kaku, sangat ringan, tahan korosi, dan sangat murah, pelapisan tipis tahan korosi di atas inti ringan dapat memecahkan kebuntuan. Latihan: sebutkan dua langkah pertama saat screening menghasilkan nol kandidat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis material baru tingkat riset laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke bahaya over-specification di Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggugurkan proyek atau mengabaikan batasan keselamatan demi meloloskan satu material.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Daftar Lolos Screening (Shortlist Awal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel ringkas hasil screening yang mencantumkan kandidat lolos, kandidat tereliminasi terbesar, dan alasan teknis terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas hasil screening yang mencantumkan kandidat lolos, kandidat tereliminasi terbesar, dan alasan teknis terukur.</p>
  <h4>Poin bahasan</h4><p>Pentingnya transparansi keputusan agar peninjau desain memahami mengapa material populer tertentu tidak dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel jejak audit screening: Kandidat | Status | Alasan Utama; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kelompokkan kandidat tersisa (ideal 5–15 bahan lintas kelas), 2) tulis ringkas 1 baris alasan gugurnya bahan utama yang dicoret, 3) lanjutkan ke pemeringkatan Bab 4–7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proyek penukar panas air laut, baja karbon dicoret dengan alasan 'korosi klorida cepat', sedangkan titanium dan paduan tembaga-nikel masuk shortlist. Latihan: mengapa penting mencatat alasan penolakan kandidat populer?</p>
  <h4>Batas Cakupan</h4><p>Format laporan final lengkap dijelaskan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap kedua metode Ashby menuju penurunan indeks kinerja.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan nama satu pemenang akhir tanpa menyertakan jejak kandidat yang disaring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penurunan Indeks Kinerja Dasar: Kekakuan (Stiffness-Limited)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara aljabar indeks kinerja Ashby untuk meminimalkan massa komponen tarik, balok lentur, dan pelat panel yang dibatasi lendutan elastis.</p>
  <details>
  <summary><h3>A. Indeks Batang Tarik Ringan (Tie, Stiffness-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M1 = E/ρ untuk memaksimalkan kekakuan tarik per satuan massa ketika panjang L dan gaya F dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M1 = E/ρ untuk memaksimalkan kekakuan tarik per satuan massa ketika panjang L dan gaya F dikunci.</p>
  <h4>Poin bahasan</h4><p>Langkah substitusi luas penampang A dari persamaan kekakuan S = AE/L ke persamaan massa m = A·L·ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>M_1 = E / ρ (satuan GPa·m³/Mg; maksimalkan M_1 untuk min massa); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis objektif m = A·L·ρ, 2) tulis batasan kekakuan S* = A·E/L sehingga A = S*·L/E, 3) substitusi A ke m sehingga diperoleh m = (S*·L²)·(ρ/E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai E/ρ baja karbon (26,37), Al 6061-T6 (25,56), dan Ti-6Al-4V (25,73) hampir sama, sedangkan CFRP kuasi-isotropik unggul jauh di 45,16. Latihan: hitung indeks E/ρ untuk GFRP (E = 25 GPa, ρ = 1,85 Mg/m³) (kunci: 13,51).</p>
  <h4>Batas Cakupan</h4><p>Asumsi beban aksial sentris elastis tanpa risiko tekuk atau luluh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola dasar penurunan aljabar semua indeks di Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja selalu lebih berat daripada aluminium untuk batang tarik berbatas kekakuan.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Balok Lentur Ringan (Beam, Stiffness-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M2 = E^(1/2)/ρ untuk meminimalkan massa balok berpenampang padat sebangun yang dibatasi lendutan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M2 = E^(1/2)/ρ untuk meminimalkan massa balok berpenampang padat sebangun yang dibatasi lendutan maksimum.</p>
  <h4>Poin bahasan</h4><p>Alasan eksponen modulus berubah menjadi 1/2 karena momen inersia I proporsional terhadap A² pada penampang geometris sebangun.</p>
  <h4>Definisi &amp; notasi</h4><p>M_2 = E^(1/2) / ρ (berlaku untuk balok penampang sebangun bebas ubah ukuran); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan I = C_1·A², 2) tulis batasan kekakuan lentur S* = C_2·E·I/L³ lalu pecahkan untuk A = √[S*·L³/(C_1·C_2·E)], 3) substitusi ke m = A·L·ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai E^(1/2)/ρ baja hanya 1,83, aluminium naik ke 3,08, CFRP ke 5,40, dan kayu pinus sejajar serat bahkan mencapai 6,03. Latihan: hitung E^(1/2)/ρ untuk Ti-6Al-4V (E = 114 GPa, ρ = 4,43 Mg/m³) (kunci: 2,41).</p>
  <h4>Batas Cakupan</h4><p>Berubah bila bentuk penampang berubah bebas (dibahas lewat faktor bentuk φ di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis mengapa kayu dan aluminium efisien sebagai balok ringan.</p>
  <h4>Kesalahan umum</h4><p>Memakai indeks E/ρ untuk memilih material balok lentur sehingga salah mengurutkan pemenang.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Pelat/Panel Datar Ringan (Panel, Stiffness-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M3 = E^(1/3)/ρ untuk meminimalkan massa pelat persegi panjang dengan lebar b dan panjang L tetap tetapi tebal t bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M3 = E^(1/3)/ρ untuk meminimalkan massa pelat persegi panjang dengan lebar b dan panjang L tetap tetapi tebal t bebas.</p>
  <h4>Poin bahasan</h4><p>Peran tebal t dalam kekakuan lentur pelat (I = b·t³/12) yang menghasilkan pangkat 1/3 pada modulus elastisitas E.</p>
  <h4>Definisi &amp; notasi</h4><p>M_3 = E^(1/3) / ρ (variabel bebas tebal t, panjang dan lebar tetap); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis objektif m = b·L·t·ρ, 2) nyatakan kekakuan pelat sebanding E·b·t³/L³ lalu pecahkan untuk t ∝ E^(-1/3), 3) substitusi t ke m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pelat lantai atau sayap datar, Al 6061-T6 (1,52) mengungguli baja (0,75) dua kali lipat, GFRP (1,58) sebanding aluminium, dan kayu (4,04) sangat efisien. Latihan: hitung E^(1/3)/ρ untuk CFRP (E = 70 GPa, ρ = 1,55 Mg/m³) (kunci: 2,66).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk panel tipis pejal; struktur sandwich inti sarang lebah dibahas terpisah di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pola pergeseran eksponen E dari 1 → 1/2 → 1/3 (tie → beam → panel).</p>
  <h4>Kesalahan umum</h4><p>Memakai indeks balok E^(1/2)/ρ pada pelat datar yang lebarnya tidak ikut membesar.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Kolom Tekuk Elastis Euler (Column, Buckling-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa kolom bulat langsing yang dibatasi tekuk Euler menggunakan indeks kekakuan sama dengan balok lentur, yaitu E^(1/2)/ρ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kolom bulat langsing yang dibatasi tekuk Euler menggunakan indeks kekakuan sama dengan balok lentur, yaitu E^(1/2)/ρ.</p>
  <h4>Poin bahasan</h4><p>Substitusi luas A dari rumus beban tekuk kritis Euler F_crit = π²·E·I / (K·L)² ke persamaan massa kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>M_buckling = E^(1/2) / ρ (syarat kolom langsing elastis); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis beban tekuk kritis dengan I = C_1·A², 2) selesaikan untuk A ∝ E^(-1/2), 3) substitusi ke m = A·L·ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka kaki meja tinggi atau tiang penopang ringan yang rentan menekuk lebih efisien dibuat dari tabung aluminium atau bambu/kayu dibanding batang baja pejal. Latihan: mengapa kekuatan luluh σ_y tidak muncul dalam indeks tekuk elastis Euler?</p>
  <h4>Batas Cakupan</h4><p>Untuk kolom pendek gemuk, kegagalan beralih ke luluh tekan sehingga dipakai indeks σ_y/ρ.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan indeks kekakuan Bab 4 dengan isu stabilitas struktur.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan kekuatan luluh baja untuk mencegah kolom langsing menekuk elastis.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan Rasio Massa Komponen dari Indeks Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan perbandingan langsung nilai indeks M untuk memprediksi rasio massa akhir antara dua kandidat material tanpa menghitung ulang geometri penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perbandingan langsung nilai indeks M untuk memprediksi rasio massa akhir antara dua kandidat material tanpa menghitung ulang geometri penuh.</p>
  <h4>Poin bahasan</h4><p>Rumus cepat m_B / m_A = M_A / M_B ketika geometri dasar, fungsi, dan batasan kedua kandidat identik.</p>
  <h4>Definisi &amp; notasi</h4><p>m_2 / m_1 = M_1 / M_2 (untuk indeks yang dimaksimalkan); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan kedua material dievaluasi pada indeks M yang sama, 2) bagi indeks material acuan dengan indeks material baru, 3) interpretasikan apakah massa turun atau naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti balok baja (M_2 = 1,83) dengan Al 6061-T6 (M_2 = 3,08) pada kekakuan lentur identik menurunkan massa balok menjadi 1,83/3,08 = 59,4% (hemat 40,6%!). Latihan: berapa rasio massa panel CFRP (2,66) terhadap panel baja (0,75)? (kunci: 0,28 atau hemat 72%).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan penampang dapat diubah ukuran secara kontinu sesuai kebutuhan rumus.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pengambilan keputusan komparatif di tahap Ranking.</p>
  <h4>Kesalahan umum</h4><p>Membagi indeks terbalik sehingga menyimpulkan material berindeks tinggi justru lebih berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penurunan Indeks Kinerja Kekuatan (Strength-Limited)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan indeks kinerja untuk meminimalkan massa komponen tarik, balok lentur, panel, poros torsi, dan bejana tekan yang dibatasi tegangan luluh atau patah.</p>
  <details>
  <summary><h3>A. Batang Tarik Kekuatan Maksimum (Tie, Strength-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M = σ_y/ρ untuk meminimalkan massa batang tarik yang dibatasi tegangan luluh material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M = σ_y/ρ untuk meminimalkan massa batang tarik yang dibatasi tegangan luluh material.</p>
  <h4>Poin bahasan</h4><p>Langkah eliminasi luas penampang A dari σ_y = F/A ke persamaan massa m = A·L·ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>M = σ_y / ρ (satuan MPa·m³/Mg; maksimalkan M); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis objektif m = A·L·ρ, 2) nyatakan syarat beban aman A ≥ F·SF/σ_y, 3) substitusi A ke m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai σ_y/ρ baja karbon 275 MPa adalah 35,0; Al 6061-T6 mencapai 102,2; Ti-6Al-4V mencapai 198,6; dan CFRP kuasi-isotropik 354,8. Latihan: hitung indeks σ_y/ρ untuk GFRP (σ_y = 200 MPa, ρ = 1,85 Mg/m³) (kunci: 108,1).</p>
  <h4>Batas Cakupan</h4><p>Untuk material getas, ganti σ_y dengan kekuatan patah tarik σ_f yang disertai SF lebih besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi indeks kekakuan tarik Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks E/ρ ketika syarat kegagalan yang kritis adalah luluh plastis bukan lendutan.</p>
  </details>
  <details>
  <summary><h3>B. Balok Lentur Kekuatan Maksimum (Beam, Strength-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M = σ_y^(2/3)/ρ untuk meminimalkan massa balok berpenampang sebangun yang dibatasi kegagalan luluh serat terluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M = σ_y^(2/3)/ρ untuk meminimalkan massa balok berpenampang sebangun yang dibatasi kegagalan luluh serat terluar.</p>
  <h4>Poin bahasan</h4><p>Turunan dari modulus penampang Z = I/y_maks yang proporsional terhadap A^(3/2) sehingga menghasilkan eksponen 2/3.</p>
  <h4>Definisi &amp; notasi</h4><p>M = σ_y^(2/3) / ρ (syarat penampang geometris sebangun); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan tegangan lentur σ = M·y/I = C_1·M/A^(3/2), 2) pecahkan A ∝ σ_y^(-2/3), 3) substitusi ke persamaan massa m = A·L·ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai σ_y^(2/3)/ρ baja karbon hanya 5,39, Al 6061-T6 sebesar 15,70, Ti-6Al-4V sebesar 20,73, dan CFRP mencapai 43,31. Latihan: hitung σ_y^(2/3)/ρ untuk kayu pinus (σ_y = 40 MPa, ρ = 0,55 Mg/m³) (kunci: 21,27).</p>
  <h4>Batas Cakupan</h4><p>Untuk balok dengan tinggi tetap dan hanya lebar bebas, indeks berubah menjadi σ_y/ρ.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perubahan eksponen pada kekuatan dibanding kekakuan di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan indeks balok lentur kekuatan σ_y^(2/3)/ρ dengan indeks balok kekakuan E^(1/2)/ρ.</p>
  </details>
  <details>
  <summary><h3>C. Pelat/Panel Kekuatan Maksimum (Panel, Strength-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M = σ_y^(1/2)/ρ untuk pelat datar tipis dengan tebal t bebas yang memikul beban lentur merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M = σ_y^(1/2)/ρ untuk pelat datar tipis dengan tebal t bebas yang memikul beban lentur merata.</p>
  <h4>Poin bahasan</h4><p>Perbedaan modulus penampang pelat Z = b·t²/6 yang menghasilkan pangkat 1/2 pada kekuatan luluh.</p>
  <h4>Definisi &amp; notasi</h4><p>M = σ_y^(1/2) / ρ (lebar dan panjang tetap, tebal bebas); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis m = b·L·t·ρ, 2) nyatakan tegangan maksimum ∝ M_lentur/(b·t²), 3) pecahkan t ∝ σ_y^(-1/2) lalu substitusi ke m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penutup tangki atau pelat lantai ringan, penurunan massa sangat peka terhadap densitas rendah dibanding kenaikan kekuatan kecil. Latihan: hitung σ_y^(1/2)/ρ untuk Al 6061-T6 (276 MPa, 2,70) vs baja 4140 (655 MPa, 7,85) (kunci: 6,15 vs 3,26).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tekuk lokal pelat tipis (buckling web).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pasangan indeks kekakuan-kekuatan untuk tie, beam, dan panel.</p>
  <h4>Kesalahan umum</h4><p>Mengira eksponen pada panel selalu sama dengan eksponen pada balok.</p>
  </details>
  <details>
  <summary><h3>D. Poros Torsi Ringan (Shaft, Strength-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks M = σ_y^(2/3)/ρ (melalui hubungan τ_y ≈ c·σ_y) untuk poros bulat padat ringan yang dibatasi tegangan geser luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks M = σ_y^(2/3)/ρ (melalui hubungan τ_y ≈ c·σ_y) untuk poros bulat padat ringan yang dibatasi tegangan geser luluh.</p>
  <h4>Poin bahasan</h4><p>Momen inersia polar J/c = π·r³/2 ∝ A^(3/2) sehingga struktur eksponennya identik dengan balok lentur.</p>
  <h4>Definisi &amp; notasi</h4><p>M_shaft = σ_y^(2/3) / ρ (atau τ_y^(2/3) / ρ); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan τ = 2·T/(π·r³), 2) pecahkan jari-jari r ∝ τ_y^(-1/3), 3) substitusi luas π·r² ∝ τ_y^(-2/3) ke massa poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti poros bulat padat baja menjadi tabung CFRP berdiameter besar (dengan dukungan faktor bentuk) memberikan penurunan massa drastis pada mobil balap. Latihan: jika syarat poros berubah menjadi batas sudut puntir elastis, indeks apa yang muncul? (kunci: G^(1/2)/ρ).</p>
  <h4>Batas Cakupan</h4><p>Poros tipis berongga tunduk pada batasan tekuk dinding torsi (torsional buckling).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus torsi Buku 05 Bab 3D dengan metode Ashby.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2/3 dan memakai σ_y/ρ untuk poros padat.</p>
  </details>
  <details>
  <summary><h3>E. Bejana Tekan Dinding Tipis Ringan (Yield-Limited)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks σ_y/ρ untuk meminimalkan massa cangkang silinder berdinding tipis di bawah tekanan dalam p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks σ_y/ρ untuk meminimalkan massa cangkang silinder berdinding tipis di bawah tekanan dalam p.</p>
  <h4>Poin bahasan</h4><p>Persamaan tegangan hoop σ_h = p·R/t sehingga tebal t = p·R/σ_y dan massa cangkang m = 2·π·R²·L·p·(ρ/σ_y).</p>
  <h4>Definisi &amp; notasi</h4><p>M_yield = σ_y / ρ (syarat t/R kurang dari 0,1); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis massa sel silinder m = 2·π·R·L·t·ρ, 2) substitusikan tebal aman t = p·R/σ_y, 3) isolasi rasio sifat material σ_y/ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p = 10 MPa, R = 0,25 m, L = 1,0 m, massa cangkang baja 4140 (655 MPa) adalah 47,06 kg (t = 3,82 mm), Al 6061-T6 adalah 38,42 kg (t = 9,06 mm), dan Ti-6Al-4V hanya 19,77 kg (t = 2,84 mm). Latihan: mengapa bejana tekan roket sering memakai titanium atau komposit?</p>
  <h4>Batas Cakupan</h4><p>Untuk keamanan retak sebelum pecah (leak-before-break), digunakan indeks K_Ic²/σ_y (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar studi kasus bejana tekan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks luluh saja tanpa mengecek ketangguhan retak pada tangki bertekanan gas tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Rangkuman Matriks Eksponen Indeks Kekakuan vs Kekuatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel perbandingan cepat untuk 6 geometri pembebanan utama agar pembaca terhindar dari salah pilih eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan cepat untuk 6 geometri pembebanan utama agar pembaca terhindar dari salah pilih eksponen.</p>
  <h4>Poin bahasan</h4><p>Pola sistematis tie (E/ρ &amp; σ_y/ρ), beam (E^(1/2)/ρ &amp; σ_y^(2/3)/ρ), panel (E^(1/3)/ρ &amp; σ_y^(1/2)/ρ).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel pemetaan Geometri × Batasan × Indeks × Kemiringan garis log-log; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan mode kegagalan dominan (lendutan vs luluh), 2) pilih baris geometri yang cocok, 3) baca indeks dan kemiringan garis panduan di peta Ashby.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kemiringan garis panduan pada grafik log E vs log ρ adalah 1 untuk tie, 2 untuk beam, dan 3 untuk panel karena log E = s·log ρ + konstanta. Latihan: berapa kemiringan garis panduan pada grafik log σ_y vs log ρ untuk balok lentur kuat? (kunci: 3/2 atau 1,5).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penampang geometris seragam pejal sebelum faktor bentuk ditambahkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 4–5 ke pembacaan peta bubble Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kemiringan garis grafik log-log terbalik (mis. 1/2 alih-alih 2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Indeks Kinerja Berbasis Biaya, Energi, dan Aplikasi Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas penurunan indeks ke objektif biaya minimum, energi terkandung minimum, pegas, roda gila (flywheel), serta bejana tekan aman retak.</p>
  <details>
  <summary><h3>A. Indeks Minimalkan Biaya Bahan (Cost-Limited Tie &amp; Beam)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengganti densitas ρ pada indeks massa dengan produk (C_m · ρ) untuk mengoptimalkan biaya material per unit kinerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti densitas ρ pada indeks massa dengan produk (C_m · ρ) untuk mengoptimalkan biaya material per unit kinerja.</p>
  <h4>Poin bahasan</h4><p>Mengapa baja struktural murah hampir selalu menjuarai indeks biaya E/(C_m·ρ) dan σ_y/(C_m·ρ) pada konstruksi sipil dan mesin umum.</p>
  <h4>Definisi &amp; notasi</h4><p>M_cost,tie = E / (C_m · ρ); M_cost,beam = E^(1/2) / (C_m · ρ); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan objektif biaya C = C_m · m = C_m · A · L · ρ, 2) substitusi variabel bebas A seperti di Bab 4–5, 3) urutkan kandidat memakai indeks biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada indeks biaya batang tarik E/(C_m·ρ), baja karbon mencapai 32,96 dan Al 6061-T6 sebesar 10,22, sedangkan Ti-6Al-4V turun drastis ke 0,86 dan CFRP ke 1,00. Latihan: hitung indeks biaya tie untuk kayu pinus (E=11, ρ=0,55, C_m=1,2 $/kg) (kunci: 16,67).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan biaya pembentukan, permesinan, dan pengelasan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif dominasi baja pada jembatan dan rangka pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga bahan baku per kilogram ($/kg) tanpa mengalikan densitas dan membagi kekuatannya.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Pegas dan Penyimpan Energi Elastis (Spring Index)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks σ_y²/E (volume minimum) dan σ_y²/(E·ρ) (massa minimum) untuk memilih material pegas dan engsel elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks σ_y²/E (volume minimum) dan σ_y²/(E·ρ) (massa minimum) untuk memilih material pegas dan engsel elastis.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung dengan modulus resiliensi Buku 05 Bab 10 serta perbedaan syarat pegas kompak vs pegas ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>M_vol = σ_y² / E; M_mass = σ_y² / (E · ρ); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis energi elastis tersimpan U = (σ_y² / 2E) · V, 2) minimalkan volume V dengan memaksimalkan σ_y²/E, 3) minimalkan massa m = ρ·V dengan memaksimalkan σ_y²/(E·ρ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk massa pegas minimum, baja karbon lunak hanya 46,5 J/kg, Al 6061-T6 mencapai 408,9 J/kg, GFRP 864,9 J/kg, Ti-6Al-4V 1.533,4 J/kg, dan CFRP 2.788,0 J/kg. Latihan: mengapa baja pegas khusus dikeraskan hingga σ_y tinggi?</p>
  <h4>Batas Cakupan</h4><p>Analisis umur lelah siklus tinggi pegas dirujuk ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori resiliensi Buku 05 dengan strategi pemilihan Ashby.</p>
  <h4>Kesalahan umum</h4><p>Memilih material ber-modulus E tinggi untuk membuat pegas ringan.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Roda Gila Penyimpan Energi Kinetik (Flywheel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks energi kinetik maksimum per satuan massa roda gila yang dibatasi kekuatan tegangan sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks energi kinetik maksimum per satuan massa roda gila yang dibatasi kekuatan tegangan sentrifugal.</p>
  <h4>Poin bahasan</h4><p>Hubungan energi kinetik spesifik U/m = c · (σ_y / ρ) sehingga material ringan-kuat mengungguli baja berat.</p>
  <h4>Definisi &amp; notasi</h4><p>M_flywheel = σ_y / ρ (satuan kJ/kg); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan energi rotasi E_k = 0,5·I·ω², 2) batasi kecepatan sudut ω oleh tegangan sentrifugal σ_maks ≈ C·ρ·R²·ω² ≤ σ_y, 3) substitusi ω² sehingga diperoleh E_k/m ∝ σ_y/ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: flywheel komposit serat karbon (σ_y/ρ tinggi) dapat berputar jauh lebih cepat dan menyimpan energi jauh lebih besar per kg dibanding flywheel besi cor. Latihan: mengapa densitas besar justru merugikan kapasitas energi per massa flywheel berbatas luluh?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk batas massa; jika ruang diameter sangat sempit, kriteria volume bergeser ke σ_y absolut.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kasus non-intuitif hasil penurunan indeks Ashby.</p>
  <h4>Kesalahan umum</h4><p>Mengira flywheel terbaik untuk energi maksimum per kg adalah logam terberat seperti timbal atau baja.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Bejana Tekan Aman Retak (Leak-Before-Break)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan indeks K_Ic/σ_y dan K_Ic²/σ_y untuk memastikan cacat retak di dinding tangki bocor terkendali sebelum pecah eksplosif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan indeks K_Ic/σ_y dan K_Ic²/σ_y untuk memastikan cacat retak di dinding tangki bocor terkendali sebelum pecah eksplosif.</p>
  <h4>Poin bahasan</h4><p>Perbedaan syarat batas desain 'yield before break' (K_Ic/σ_y) dan 'leak-before-break' (K_Ic²/σ_y) menggunakan ketangguhan retak.</p>
  <h4>Definisi &amp; notasi</h4><p>M_LBB = K_Ic² / σ_y (satuan mm atau m); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan ukuran retak kritis minimal sama dengan tebal dinding a_c ≥ t, 2) substitusikan a_c ∝ (K_Ic/σ_y)² dan t = p·R/σ_y, 3) maksimalkan K_Ic²/σ_y untuk toleransi retak maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja tahan karat austenitik dan aluminium ulet memiliki K_Ic²/σ_y jauh lebih besar daripada keramik atau baja ultra-keras sehingga aman dipakai pada tabung gas bertekanan. Latihan: mengapa menaikkan σ_y secara ekstrem dapat mempersempit ukuran retak kritis?</p>
  <h4>Batas Cakupan</h4><p>Mekanika patah penuh LEFM dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Melengkapi indeks luluh bejana tekan di Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menilai keamanan tangki bertekanan tinggi hanya dari rasio σ_y/ρ.</p>
  </details>
  <details>
  <summary><h3>E. Indeks Minimalkan Energi Terkandung (Pengantar Eco-Selection)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks E/(H_m·ρ) dan σ_y/(H_m·ρ) dengan mengganti biaya C_m menjadi energi terkandung per kg (H_m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks E/(H_m·ρ) dan σ_y/(H_m·ρ) dengan mengganti biaya C_m menjadi energi terkandung per kg (H_m).</p>
  <h4>Poin bahasan</h4><p>Pengenalan singkat bahwa metode Ashby identik untuk sasaran ramah lingkungan sebelum diperdalam di Buku 10.</p>
  <h4>Definisi &amp; notasi</h4><p>M_eco,tie = E / (H_m · ρ); M_eco,beam = E^(1/2) / (H_m · ρ); rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil data embodied energy H_m (MJ/kg) tiap kandidat, 2) ganti C_m pada rumus Bab 6A dengan H_m, 3) bandingkan efisiensi energi produksi antar-bahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena aluminium primer membutuhkan energi sangat tinggi (~200 MJ/kg) dibanding baja primer (~25 MJ/kg), penggantian ke aluminium baru menguntungkan secara energi jika menghemat bahan bakar pada fase pakai. Latihan: mengapa aluminium daur ulang (15 MJ/kg) mengubah drastis peringkat indeks M_eco?</p>
  <h4>Batas Cakupan</h4><p>Audit siklus hidup (LCA) dan daur ulang dibahas penuh di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kurikuler ke Buku 10 (*Keberlanjutan dan Daur Ulang Material*).</p>
  <h4>Kesalahan umum</h4><p>Menilai ramah lingkungan hanya dari bobot komponen tanpa menghitung energi produksinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Membaca dan Menggunakan Peta Bubble Ashby</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan teknik grafis memplot garis panduan pada peta log-log Ashby untuk menyaring kandidat terbaik secara visual dan cepat.</p>
  <details>
  <summary><h3>A. Anatomi Grafik Log-Log dan Gelembung (Bubble) Rentang Properti</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami mengapa peta Ashby memakai skala logaritmik dan menampilkan elips gelembung alih-alih satu titik tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa peta Ashby memakai skala logaritmik dan menampilkan elips gelembung alih-alih satu titik tunggal.</p>
  <h4>Poin bahasan</h4><p>Rentang sifat yang melintasi 5–6 orde besaran (mis. ρ dari 0,01 ke 20 Mg/m³, E dari 0,001 ke 1.000 GPa) serta variabilitas antar-paduan dalam satu keluarga.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala logaritmik basis 10; elips = rentang min–maks sub-kelas material; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca satuan dan eksponen sumbu horizontal dan vertikal, 2) kenali garis batas keluarga besar, 3) perhatikan lebar elips sebagai ketidakpastian variasi paduan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja tidak berupa satu titik pada grafik E vs σ_y karena σ_y bervariasi dari 200 MPa (baja lunak) hingga 2.000 MPa (baja perkakas), membentuk elips vertikal sempit. Latihan: mengapa sumbu linier tidak cocok memplot karet dan intan pada satu grafik?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembacaan grafik cetak maupun digital.</p>
  <h4>Keterkaitan</h4><p>Menerapkan indeks Bab 4–6 secara grafis.</p>
  <h4>Kesalahan umum</h4><p>Membaca jarak dua titik pada skala logaritmik seakan-akan jarak selisih linier.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan Kemiringan Garis Panduan (Guide Line) dari Indeks M</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah rumus indeks kinerja aljabar menjadi persamaan garis lurus y = m·x + c pada sumbu logaritmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah rumus indeks kinerja aljabar menjadi persamaan garis lurus y = m·x + c pada sumbu logaritmik.</p>
  <h4>Poin bahasan</h4><p>Cara mengambil logaritma pada M = E^(1/2)/ρ menjadi log E = 2·log ρ + 2·log M sehingga kemiringan garis tepat sama dengan 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk M = y^(1/s) / x → log y = s · log x + s · log M (kemiringan = s); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi variabel sumbu y dan sumbu x peta, 2) ambil logaritma kedua ruas persamaan indeks, 3) pisahkan koefisien log x sebagai kemiringan garis panduan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada grafik log E (sumbu y) terhadap log ρ (sumbu x), tie (E/ρ) memiliki kemiringan 1, beam (E^(1/2)/ρ) memiliki kemiringan 2, dan panel (E^(1/3)/ρ) memiliki kemiringan 3. Latihan: berapa kemiringan garis panduan pada grafik log E vs log ρ untuk M = E^(2/3)/ρ? (kunci: 1,5).</p>
  <h4>Batas Cakupan</h4><p>Berlaku apabila sumbu y dan x grafik memakai rasio dekade skala 1:1 (atau ukur memakai segitiga kemiringan cetak).</p>
  <h4>Keterkaitan</h4><p>Menjamin garis seleksi tidak salah sudut saat digeser.</p>
  <h4>Kesalahan umum</h4><p>Memakai busur derajat 45° untuk garis kemiringan 1 pada peta yang skala dekade sumbu x dan y-nya tidak sama panjang.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Menggeser Garis Pencarian ke Sudut Optimal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih penempatan penggaris sejajar garis panduan lalu menggesernya menuju arah kenaikan nilai indeks M hingga menyisakan 3–5 kandidat teratas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penempatan penggaris sejajar garis panduan lalu menggesernya menuju arah kenaikan nilai indeks M hingga menyisakan 3–5 kandidat teratas.</p>
  <h4>Poin bahasan</h4><p>Interpretasi area di atas garis vs di bawah garis: semua titik di atas garis memiliki indeks lebih tinggi (lebih baik) daripada titik di atas garis tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah geser = arah naiknya konstanta M pada peta; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) sejajarkan penggaris dengan garis panduan di sudut peta, 2) geser sejajar menuju wilayah indeks lebih tinggi (biasanya kiri atas), 3) hentikan ketika tersisa 5–10 elips kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggeser garis kemiringan 2 pada peta E–ρ ke kiri atas akan menyaring baja terlebih dahulu, lalu titanium, lalu aluminium, hingga menyisakan CFRP dan kayu rekayasa di puncak. Latihan: jika garis batas ditaruh tepat pada aluminium, di sisi mana letak material yang lebih ringan dari aluminium?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma perangkat lunak komersial Ansys Granta Selector.</p>
  <h4>Keterkaitan</h4><p>Menyatukan indeks matematis Bab 4–5 ke dalam alat visual praktis.</p>
  <h4>Kesalahan umum</h4><p>Menggeser garis ke kanan bawah sehingga justru memilih material terberat dan terburuk.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan Kotak Batas Screening ke Atas Peta Bubble</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan garis vertikal/horizontal batas atribut mutlak bersamaan dengan garis indeks miring pada satu peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan garis vertikal/horizontal batas atribut mutlak bersamaan dengan garis indeks miring pada satu peta.</p>
  <h4>Poin bahasan</h4><p>Wilayah layak (feasible region) berupa irisan di atas batas horizontal E_min, di kiri batas vertikal ρ_maks, dan di atas garis indeks miring.</p>
  <h4>Definisi &amp; notasi</h4><p>Search region = irisan kendala Screening dan garis Ranking; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tarik garis lurus batas minimum atribut (arsir sisi yang ditolak), 2) tambahkan garis indeks miring sesuai objektif, 3) baca nama material di area terbuka yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila balok ringan juga dibatasi E ≥ 50 GPa, maka kayu pinus dan busa meski berada di atas garis kemiringan 2 langsung gugur karena berada di bawah garis horizontal 50 GPa. Latihan: arsirlah sisi yang ditolak untuk batasan ρ ≤ 4,5 Mg/m³.</p>
  <h4>Batas Cakupan</h4><p>Untuk batasan lebih dari 2 dimensi, screening dilakukan pada tabel atau dua peta berurutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 (Screening) dan Bab 7C (Ranking grafis).</p>
  <h4>Kesalahan umum</h4><p>Memilih pemenang dari puncak garis miring sambil lupa memeriksa apakah ia melanggar batas horizontal E_min.</p>
  </details>
  <details>
  <summary><h3>E. Peta Kunci Lain: Kekuatan–Ketangguhan dan Modulus–Biaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan dua peta pendamping penting untuk menyeimbangkan keandalan patah dan anggaran proyek selain peta E–ρ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan dua peta pendamping penting untuk menyeimbangkan keandalan patah dan anggaran proyek selain peta E–ρ.</p>
  <h4>Poin bahasan</h4><p>Peta σ_y vs K_Ic (mendeteksi risiko patah getas dan menghitung zona plastis) serta peta E vs C_m·ρ (menekan biaya per satuan kekakuan).</p>
  <h4>Definisi &amp; notasi</h4><p>Multimap screening: minimal 2 peta berbeda untuk verifikasi silang; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih kandidat dari peta utama E–ρ atau σ_y–ρ, 2) proyeksikan kandidat yang sama ke peta σ_y–K_Ic untuk memastikan tidak rapuh, 3) cek peta biaya E–(C_m·ρ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keramik teknis tampak luar biasa pada peta E–ρ tetapi langsung terlihat rentan patah ketika diproyeksikan ke peta ketangguhan retak K_Ic. Latihan: pasangan peta apa yang tepat untuk memilih rangka sepeda balap sekaligus tahan benturan kecil?</p>
  <h4>Batas Cakupan</h4><p>Parameter K_Ic terperinci dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan trade-off multi-objektif pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan final hanya dari satu peta properti tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Geometri dan Faktor Bentuk (Shape Factor)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan pemilihan material dengan efisiensi penampang (tabung, profil I, kotak berongga) agar komponen makin ringan.</p>
  <details>
  <summary><h3>A. Definisi Faktor Bentuk Elastis (φ_B^e)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur seberapa jauh lebih kaku sebuah penampang berongga/profil I dibandingkan penampang persegi atau bulat padat berluas sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa jauh lebih kaku sebuah penampang berongga/profil I dibandingkan penampang persegi atau bulat padat berluas sama.</p>
  <h4>Poin bahasan</h4><p>Persamaan φ_B^e = 4·π·I / A² (bernilai 1 untuk lingkaran padat, meningkat drastis pada pipa tipis dan balok I).</p>
  <h4>Definisi &amp; notasi</h4><p>φ_B^e = 4·π·I / A² (tak berdimensi, ≥ 1 untuk profil simetris efisien); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung luas penampang A dan momen inersia I profil, 2) substitusikan ke rumus φ_B^e, 3) bandingkan dengan nilai 1 milik batang bulat padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja berdiameter luar 50 mm dan tebal dinding 2 mm (A = 301,6 mm², I = 87.000 mm⁴) memiliki φ_B^e ≈ 12,0 — dua belas kali lebih kaku saat lentur dibanding batang baja pejal bermassa sama. Latihan: berapa nilai φ_B^e untuk poros bulat padat? (kunci: 1,0).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi oleh tekuk dinding lokal (local buckling) saat dinding dibuat terlalu tipis.</p>
  <h4>Keterkaitan</h4><p>Mengubah indeks kekakuan balok di Bab 4B menjadi bentuk gabungan material-bentuk.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan pipa baja dengan batang aluminium padat lalu menyimpulkan baja selalu lebih kaku karena materialnya.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Gabungan Material–Bentuk untuk Balok Lentur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memasukkan faktor bentuk φ_B^e ke dalam indeks kinerja Ashby sehingga keadilan perbandingan antar-material dan profil terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan faktor bentuk φ_B^e ke dalam indeks kinerja Ashby sehingga keadilan perbandingan antar-material dan profil terjaga.</p>
  <h4>Poin bahasan</h4><p>Rumus M_shape = (φ_B^e · E)^(1/2) / ρ (kekakuan) dan M_shape,str = (φ_B^f · σ_y)^(2/3) / ρ (kekuatan).</p>
  <h4>Definisi &amp; notasi</h4><p>M_eff = (φ_B^e · E)^(1/2) / ρ; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan nilai φ_B^e maksimum yang bisa diproduksi untuk tiap material, 2) kalikan dengan E sebelum diakarkan, 3) bagi dengan ρ untuk pemeringkatan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja yang mudah digulung menjadi profil I tinggi ber-φ_B^e = 30 bisa menyamai atau mengungguli kayu padat (φ_B^e = 1) meski indeks material polos kayu lebih tinggi. Latihan: mengapa kemampuan manufaktur membentuk dinding tipis ikut menaikkan efisiensi material?</p>
  <h4>Batas Cakupan</h4><p>Pembatasan tekuk dinding tipis merujuk standar konstruksi baja AISC/SNI.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan paradoks mengapa gedung tinggi tetap memakai baja profil I, bukan kayu pejal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kemampuan proses ekstrusi/gulung saat memasukkan nilai φ_B^e ideal ke rumus.</p>
  </details>
  <details>
  <summary><h3>C. Batas Tekuk Lokal (Local Buckling) dan Efisiensi Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan batas fisis mengapa dinding pipa atau pelat tidak dapat ditipiskan tanpa batas demi mengejar φ_B^e tak terhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas fisis mengapa dinding pipa atau pelat tidak dapat ditipiskan tanpa batas demi mengejar φ_B^e tak terhingga.</p>
  <h4>Poin bahasan</h4><p>Hubungan batas rasio jari-jari terhadap tebal (r/t) dengan rasio kekuatan terhadap modulus (σ_y/E) agar dinding tidak penyok sebelum luluh.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis φ_B^e,maks dibatasi oleh proses manufaktur dan tekuk lokal; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio kelangsingan dinding r/t profil tipis, 2) bandingkan dengan batas aman lokal bahan, 3) pangkas φ_B^e teoretis pada nilai batas aman tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaleng minuman aluminium berdinding sangat tipis sangat efisien menahan tekanan dalam namun mudah remuk saat ditekan miring dari luar akibat tekuk lokal dinding. Latihan: mengapa material ber-σ_y/E sangat rendah cenderung menekuk lebih awal?</p>
  <h4>Batas Cakupan</h4><p>Analisis tekuk pelat non-linier penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 8A–B dengan batas realistik.</p>
  <h4>Kesalahan umum</h4><p>Mengejar dinding super-tipis 0,2 mm pada balok utama jembatan demi memaksimalkan angka φ_B^e.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Sandwich Ringan untuk Panel Lentur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan prinsip pemisahan kulit tipis kuat (face sheet) dan inti ringan tebal (core) untuk memaksimalkan kekakuan panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan prinsip pemisahan kulit tipis kuat (face sheet) dan inti ringan tebal (core) untuk memaksimalkan kekakuan panel.</p>
  <h4>Poin bahasan</h4><p>Peran jarak kulit terhadap sumbu netral dalam mendongkrak momen inersia I panel dengan tambahan massa sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Face sheet (Al/CFRP) + Core (busa/honeycomb); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih kulit kaku-kuat untuk memikul tarik dan tekan lentur, 2) pilih inti ringan tahan geser untuk menjaga jarak kulit, 3) verifikasi lekatan lem antar-muka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lantai pesawat dan pintu komposit memakai inti sarang lebah (honeycomb) aluminium/Nomex di antara dua kulit tipis serat karbon untuk kekakuan luar biasa. Latihan: mengapa inti sarang lebah yang lemah saat ditarik tetap sangat berguna di tengah panel?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan delaminasi atau geser inti secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan solusi ruang kosong peta Ashby lewat hibrida struktural.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kekuatan rekat lem antara kulit dan inti sehingga panel terkelupas saat dilenturkan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Material vs Perubahan Bentuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberikan pedoman praktis kapan insinyur harus mengganti jenis material dan kapan cukup mengubah penampang geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan pedoman praktis kapan insinyur harus mengganti jenis material dan kapan cukup mengubah penampang geometri.</p>
  <h4>Poin bahasan</h4><p>Aturan biaya: mengganti geometri dari batang pejal ke tabung berongga sering jauh lebih murah daripada mengganti baja ke titanium.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki efisiensi: bentuk (gratis secara bahan) → material → komposit/hibrida; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) optimalkan bentuk penampang terlebih dahulu pada material standar murah, 2) jika masih kurang ringan atau kaku, naikkan kelas material, 3) evaluasi solusi komposit jika batas masih terlampaui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengubah rangka sepeda dari pipa pejal menjadi pipa berongga tipis memangkas lebih dari separuh berat bahkan sebelum mempertimbangkan penggantian baja ke karbon. Latihan: sebutkan satu kasus ketika perubahan bentuk saja tidak dapat dilakukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi CAD parametrik otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup sebelum menghadapi konflik multi-objektif di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengusulkan material eksotis mahal padahal perubahan bentuk penampang sederhana sudah cukup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Multi-Batasan dan Konflik Tujuan (Trade-Off Surface)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyelesaikan keputusan desain ketika dua atau lebih syarat bertentangan, seperti meminimalkan massa sekaligus meminimalkan biaya.</p>
  <details>
  <summary><h3>A. Konflik Tujuan Klasik: Ringan vs Murah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan mengapa hampir semua peningkatan performa mekanis (massa turun) diikuti kenaikan biaya material dan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan mengapa hampir semua peningkatan performa mekanis (massa turun) diikuti kenaikan biaya material dan proses.</p>
  <h4>Poin bahasan</h4><p>Konsep dominasi Pareto: membuang kandidat yang sekaligus lebih berat DAN lebih mahal daripada kandidat lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi non-terdominasi (front Pareto) pada bidang Massa vs Biaya; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot seluruh kandidat lolos screening pada sumbu Biaya (y) dan Massa (x), 2) tandai kurva batas kiri-bawah (front Pareto), 3) buang semua kandidat di sebelah kanan atas front.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suatu baja paduan lebih mahal sekaligus lebih berat daripada aluminium untuk kekuatan yang sama, baja tersebut terdominasi dan langsung dicoret dari front Pareto. Latihan: apakah dua kandidat berbeda di sepanjang front Pareto saling mengalahkan secara mutlak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi genetika multi-objektif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode fungsi penalti kuantitatif di subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari satu material ajaib yang selalu paling ringan sekaligus paling murah.</p>
  </details>
  <details>
  <summary><h3>B. Metode Fungsi Penalti (Penalty Function Z)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah dua objektif berbeda satuan (kg dan $) menjadi satu angka nilai Z memakai faktor tukar (exchange constant) α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah dua objektif berbeda satuan (kg dan $) menjadi satu angka nilai Z memakai faktor tukar (exchange constant) α.</p>
  <h4>Poin bahasan</h4><p>Makna fisik α₁ ($/kg yang dihemat sepanjang umur produk, mis. tinggi di pesawat, rendah di truk, sangat kecil di bangunan).</p>
  <h4>Definisi &amp; notasi</h4><p>Z = α_1 · m + C (minimalkan Z; α_1 dalam $/kg); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan nilai ekonomis penghematan 1 kg massa α_1 di industri terkait, 2) hitung massa m dan biaya C tiap kandidat, 3) evaluasi Z = α_1·m + C dan pilih Z terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batang tarik 100 kN (L = 1 m, SF = 2) dengan nilai tukar pesawat α_1 = 100 $/kg, baja menghasilkan Z = $575,48 (m = 5,709 kg, C = $4,57), Al 6061-T6 Z = $200,54, Ti-6Al-4V Z = $130,89, dan CFRP menang dengan Z = $81,73! Latihan: jika α_1 turun menjadi 1 $/kg (alat berat stasioner), siapa pemenangnya? (kunci: baja, Z = $10,28).</p>
  <h4>Batas Cakupan</h4><p>Faktor α_1 bergantung kuat pada harga bahan bakar, payload, dan skenario pasar.</p>
  <h4>Keterkaitan</h4><p>Memberi solusi numerik objektif atas front Pareto Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai kilogram dan dolar secara langsung tanpa konstanta tukar α_1.</p>
  </details>
  <details>
  <summary><h3>C. Metode Multi-Batasan Aktif (Indeks Coupling)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelesaikan kasus ketika dua batasan bekerja bersamaan (mis. kekakuan DAN kekuatan) dengan mengidentifikasi batasan mana yang lebih kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan kasus ketika dua batasan bekerja bersamaan (mis. kekakuan DAN kekuatan) dengan mengidentifikasi batasan mana yang lebih kritis.</p>
  <h4>Poin bahasan</h4><p>Garis transisi coupling pada peta Ashby tempat satu batasan menyerahkan kendali desain ke batasan kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>m = maks(m_stiffness, m_strength); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung massa minimum untuk batasan 1 dan batasan 2 secara terpisah bagi tiap material, 2) ambil nilai terbesar (yang mengendalikan keamanan), 3) pilih material dengan massa pengikat terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang tarik ringan yang harus sekaligus kaku dan kuat akan dikendalikan oleh kekakuan pada baja kuat (σ_y tinggi) tetapi dikendalikan oleh kekuatan pada baja lunak. Latihan: mengapa rumus batas harus diuji keduanya dan diambil yang terbesar?</p>
  <h4>Batas Cakupan</h4><p>Untuk 3+ batasan aktif digunakan perangkat lunak atau tabel spreadsheet terstruktur.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan mendesain komponen hanya dari satu batasan tunggal.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai massa terkecil dari dua batasan berbeda sehingga melanggar salah satu syarat.</p>
  </details>
  <details>
  <summary><h3>D. Metode Pembobotan (Weighted Property Method) dan Jebakannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengulas cara pakai metode bobot-skor (digital logic / AHP) serta memaparkan kelemahan utamanya dibanding metode Ashby berbasis fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas cara pakai metode bobot-skor (digital logic / AHP) serta memaparkan kelemahan utamanya dibanding metode Ashby berbasis fisika.</p>
  <h4>Poin bahasan</h4><p>Masalah sensitivitas skala normalisasi dan potensi material gagal syarat mutlak lolos karena skor tinggi di sifat lain.</p>
  <h4>Definisi &amp; notasi</h4><p>B = Σ (w_i · S_i), hanya dipakai sebagai penyaringan akhir setelah Screening ketat; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan semua kandidat sudah lulus screening batas keras terlebih dulu, 2) tetapkan bobot berjumlah 1,0 dengan alasan jelas, 3) uji sensitivitas bila bobot digeser ±10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam metode bobot naif tanpa screening, kayu murah bisa menang atas titanium untuk turbin jet hanya karena skor biaya dan massanya sempurna meski langsung terbakar. Latihan: sebutkan syarat wajib sebelum metode pembobotan boleh dijalankan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matematis penuh matriks eigenvalue AHP.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan fisis fungsi penalti Bab 9B di atas skor subjektif.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pembobotan sebelum menyingkirkan material yang gagal memenuhi batas suhu atau keselamatan.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Sensitivitas Nilai Tukar (α1) Antar-Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan pemenang desain komponen identik pada tiga industri berbeda: sipil (α1 kecil), otomotif (menengah), dan dirgantara (besar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pemenang desain komponen identik pada tiga industri berbeda: sipil (α1 kecil), otomotif (menengah), dan dirgantara (besar).</p>
  <h4>Poin bahasan</h4><p>Pemahaman bahwa tidak ada satu material terbaik universal tanpa menyertakan konteks nilai ekonomis penghematan massa.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang ilustratif α_1: sipil ~$0,5–2/kg, otomotif ~$5–20/kg, dirgantara ~$100–500/kg; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil data massa dan biaya dari front Pareto, 2) evaluasi Z pada tiga nilai α_1 berbeda, 3) tandai titik balik harga di mana pemenang bergeser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data tie rod 100 kN subbab 9B, titik balik antara baja dan Al 6061-T6 terjadi tepat saat α_1 = ($4,89 - $4,57)/(5,709 - 1,957) ≈ $0,09/kg! Latihan: mengapa industri mobil listrik kini bersedia membayar α_1 lebih tinggi daripada mobil biasa? (kunci: jarak tempuh baterai).</p>
  <h4>Batas Cakupan</h4><p>Angka α_1 bersifat ilustratif; angka aktual proyek dihitung dari analisis bisnis siklus hidup.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 9 ke dalam logika keputusan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan material pesawat selalu lebih unggul secara rekayasa untuk truk tambang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ketersediaan, Risiko Pasokan, dan Aspek Lokal (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas faktor non-fisika penentu kelayakan akhir desain: ukuran stok standar, lead time, ketersediaan lokal, dan ketahanan rantai pasok.</p>
  <details>
  <summary><h3>A. Panjang Stok, Ukuran Standar, dan Kemudahan Pengadaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa hasil diameter perhitungan harus selalu disesuaikan ke ukuran stok standar katalog pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hasil diameter perhitungan harus selalu disesuaikan ke ukuran stok standar katalog pasar.</p>
  <h4>Poin bahasan</h4><p>Risiko biaya melonjak dan waktu tunggu berbulan-bulan bila merancang dimensi ganjil atau grade eksotis non-stok.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyesuaian akhir: bulatkan ukuran ke atas ke stok standar terdekat; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa katalog distributor lokal setelah hitungan ukuran selesai, 2) pilih ukuran terdekat di atas nilai minimum, 3) perbarui perhitungan massa dan biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hitungan menghasilkan poros diameter 27,64 mm, memesan stok standar Ø28 mm atau Ø30 mm jauh lebih hemat dan cepat dibanding membubut khusus dari bahan Ø35 mm. Latihan: sebutkan dua kerugian merancang pelat dengan tebal non-standar 7,3 mm.</p>
  <h4>Batas Cakupan</h4><p>Kode grade dan standar komersial dibahas lengkap pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hasil desain ideal Bab 4–9 ke realitas bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menulis ukuran gambar kerja 27,64 mm tanpa memeriksa ketersediaan bahan baku di pasar.</p>
  </details>
  <details>
  <summary><h3>B. Lead Time dan Minimum Order Quantity (MOQ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memasukkan batasan jadwal produksi dan volume pembelian ke dalam tahap akhir verifikasi kandidat material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan batasan jadwal produksi dan volume pembelian ke dalam tahap akhir verifikasi kandidat material.</p>
  <h4>Poin bahasan</h4><p>Perbedaan material siap gudang (off-the-shelf) vs pesanan pabrik peleburan (mill order) yang bisa memakan waktu 8–16 minggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pengadaan: lead time (minggu) dan MOQ (kg atau lembar); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cocokkan volume kebutuhan proyek dengan MOQ pemasok, 2) verifikasi waktu tunggu terhadap jadwal peluncuran produk, 3) siapkan kandidat cadangan (alternate grade).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prototipe 5 unit menggunakan paduan magnesium khusus mungkin gagal karena MOQ pabrik mencapai 1 ton, sehingga aluminium 6061-T6 stok lokal lebih realistis. Latihan: mengapa tim desain prototipe sering memilih material yang sedikit lebih berat daripada menunggu impor 3 bulan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik negosiasi pengadaan atau kontrak rantai pasok.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tahap Documentation dalam metode Ashby.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan MOQ saat memilih paduan langka untuk proyek skala kecil atau UKM.</p>
  </details>
  <details>
  <summary><h3>C. Kandidat Cadangan (Backup / Second-Source Material)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan minimal satu material alternatif teruji sejak tahap desain agar produksi tidak berhenti saat pasokan utama terganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan minimal satu material alternatif teruji sejak tahap desain agar produksi tidak berhenti saat pasokan utama terganggu.</p>
  <h4>Poin bahasan</h4><p>Syarat kesetaraan fungsional, kecocokan alat proses, dan verifikasi ulang faktor keamanan pada material cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi dual-material: Primary + Approved Alternate; rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil peringkat 2 dari hasil pemeringkatan Ashby, 2) periksa apakah memerlukan perubahan dimensi kecil atau proses berbeda, 3) catat keduanya dalam dokumen desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: produsen sepeda dapat mendaftarkan aluminium 6061-T6 sebagai material utama dan 6069 atau 7005 sebagai alternatif disetujui saat harga billet tertentu melonjak. Latihan: sebutkan satu risiko jika tidak memiliki material cadangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kualifikasi pemasok resmi (Buku 60).</p>
  <h4>Keterkaitan</h4><p>Mengurangi risiko rantai pasok di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui bahan cadangan di lantai pabrik secara dadakan tanpa hitungan ulang kekuatan.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Material Kritis dan Geopolitik Pasokan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali risiko ketergantungan pada unsur jarang (cobalt, lithium, rare earths) yang terkonsentrasi di segelintir wilayah dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko ketergantungan pada unsur jarang (cobalt, lithium, rare earths) yang terkonsentrasi di segelintir wilayah dunia.</p>
  <h4>Poin bahasan</h4><p>Indikator risiko pasokan kualitatif: konsentrasi tambang, substitusi sulit, dan fluktuasi harga historis.</p>
  <h4>Definisi &amp; notasi</h4><p>Topik diperdalam pada Buku 10 (*Keberlanjutan dan Daur Ulang Material*); rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah paduan mengandung unsur kritis dalam porsi besar, 2) evaluasi ketersediaan jalur daur ulang atau substitusi, 3) dokumentasikan eksposur risiko biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: magnet permanen berkinerja tinggi NdFeB bergantung pada unsur tanah jarang sehingga beberapa motor industri menyiapkan opsi desain alternatif ferit atau reluktansi terswitch. Latihan: sebutkan dua alasan mengapa unsur kobalt dikategorikan berisiko tinggi.</p>
  <h4>Batas Cakupan</h4><p>Analisis keberlanjutan penuh dan LCA dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Memberikan sinyal awal ke Bab Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih paduan mengandung unsur eksotis tanpa mengecek tren kestabilan harganya.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan Material Lokal dan Ekosistem Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai keuntungan memakai standar dan kelas material yang umum dikuasai pemasok serta bengkel permesinan domestik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keuntungan memakai standar dan kelas material yang umum dikuasai pemasok serta bengkel permesinan domestik.</p>
  <h4>Poin bahasan</h4><p>Kemudahan memperoleh tukang las tersertifikasi, suku cadang pengganti, serta dukungan perbaikan di lokasi proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan ekosistem lokal = bahan + proses + perawatan; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa standar populer wilayah operasi (mis. SNI/JIS di Indonesia), 2) konfirmasi ketersediaan bengkel pengelasan/perlakuan panas untuk grade tersebut, 3) utamakan opsi mudah dirawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin pertanian di daerah pedesaan, rangka baja karbon standar yang mudah dilas di bengkel lokal jauh lebih andal dioperasikan daripada rangka aluminium paduan khusus. Latihan: sebutkan satu faktor pemeliharaan yang sering terlewat saat memilih komposit untuk alat lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan kebijakan TKDN secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menutup separuh pertama buku sebelum masuk ke 5 studi kasus mendalam Bab 11–15.</p>
  <h4>Kesalahan umum</h4><p>Mendesain komponen di negara berkembang dengan standar eksotis yang sulit dicari saat perbaikan.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Verifikasi Ketersediaan Sebelum Finalisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyediakan 5 pertanyaan gerbang akhir sebelum kandidat pemenang Ashby dinaikkan ke tahap penulisan spesifikasi gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 5 pertanyaan gerbang akhir sebelum kandidat pemenang Ashby dinaikkan ke tahap penulisan spesifikasi gambar kerja.</p>
  <h4>Poin bahasan</h4><p>Cek stok lokal, cek MOQ &amp; lead time, cek kecocokan proses, cek kandidat cadangan, dan cek kelengkapan dokumen sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist kelayakan komersial 5 butir; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) verifikasi kelima butir lewat konfirmasi pemasok nyata, 2) tandai bila ada butir merah, 3) lakukan penyesuaian kandidat bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kandidat dengan indeks kinerja nomor 1 namun gagal di 3 butir ketersediaan untuk proyek mendesak wajib digantikan kandidat nomor 2 yang langsung tersedia. Latihan: urutkan prioritas antara 'performa 5% lebih tinggi' vs 'ketersediaan stok siap kirim' pada perbaikan mesin berhenti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum kontrak pembelian.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penutup bagi setiap studi kasus di Bab 11–15.</p>
  <h4>Kesalahan umum</h4><p>Mengunci gambar kerja produksi sebelum mengonfirmasi ketersediaan bahan baku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus 1: Balok Ringan dan Lengan Robot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh alur Ashby secara penuh pada perancangan balok penopang dan lengan robot ringan yang dikendalikan kekakuan lentur serta batas getaran.</p>
  <details>
  <summary><h3>A. Translasi Kebutuhan Balok Penopang Ringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel translasi 4 kolom lengkap untuk balok sepanjang L = 1,5 m yang harus kaku menahan beban ujung tanpa melendut berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel translasi 4 kolom lengkap untuk balok sepanjang L = 1,5 m yang harus kaku menahan beban ujung tanpa melendut berlebihan.</p>
  <h4>Poin bahasan</h4><p>Fungsi memikul beban lentur; batasan L tetap, lendutan maksimum δ_maks ≤ 2 mm, tidak luluh; tujuan min massa; variabel bebas dimensi penampang.</p>
  <h4>Definisi &amp; notasi</h4><p>Objektif: min m = A·L·ρ; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan beban F dan batas lendutan δ_maks, 2) kunci panjang L dan suhu ruang, 3) bebaskan luas penampang A dan tipe material.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengan pengangkat ringan pada mesin pengemas otomatis menuntut massa ujung minimal agar inersia motor rendah dan waktu siklus cepat. Latihan: sebutkan dua batasan keras selain kekakuan pada lengan robot tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran modal multi-derajat kebebasan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan metode Translasi Bab 2 ke kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan target 'harus aluminium' di dalam kolom fungsi sebelum analisis dimulai.</p>
  </details>
  <details>
  <summary><h3>B. Screening Batas Kekakuan dan Lingkungan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyaring material yang melanggar batas lingkungan pabrik (minyak, kelembapan) atau ketersediaan bentuk profil ekstrusi/tabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring material yang melanggar batas lingkungan pabrik (minyak, kelembapan) atau ketersediaan bentuk profil ekstrusi/tabung.</p>
  <h4>Poin bahasan</h4><p>Alasan kayu rekayasa unggul di indeks E^(1/2)/ρ tetapi tersingkir pada area basah berminyak presisi tinggi tanpa pelapisan khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter biner: tahan oli, stabil secara dimensi, mudah disambung; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) buang kandidat yang menyerap lembap atau memuai tinggi, 2) periksa kemampuan manufaktur profil berongga, 3) sisakan 4 kandidat terkuat (baja, Al 6061-T6, Ti-6Al-4V, CFRP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski kayu pinus memiliki E^(1/2)/ρ = 6,03 (paling tinggi), stabilitas dimensinya buruk di ruang produksi lembap sehingga gugur di tahap screening. Latihan: mengapa GFRP perlu dicek kelenturannya terhadap batas getaran?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail pelapisan cat atau anodizing.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran penting Bab 3 dalam menyaring pemenang indeks mentah.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih kayu pinus untuk lengan robot industri hanya karena angka indeksnya tertinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pemeringkatan Indeks M2 dan Pengaruh Faktor Bentuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan rasio massa antara baja, aluminium, titanium, dan CFRP baik pada penampang padat maupun tabung berongga tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rasio massa antara baja, aluminium, titanium, dan CFRP baik pada penampang padat maupun tabung berongga tipis.</p>
  <h4>Poin bahasan</h4><p>Perhitungan M_2 = E^(1/2)/ρ dan modifikasi (φ_B^e·E)^(1/2)/ρ pada profil kotak berongga komersial.</p>
  <h4>Definisi &amp; notasi</h4><p>Baja 1,83; Ti 2,41; Al 3,08; CFRP 5,40 (penampang padat sebangun); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung rasio massa teoretis m_Al/m_baja = 1,83/3,08 = 0,59, 2) cek ukuran tabung standar lokal, 3) bandingkan massa final profil komersial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti balok padat baja dengan Al 6061-T6 memangkas berat 40,6%, sementara tabung CFRP dapat memangkas hingga 66% massa pada kekakuan sama. Latihan: berapa rasio massa teoretis CFRP terhadap Al 6061-T6 untuk balok padat? (kunci: 0,57 atau hemat 43%).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tekuk lokal dinding tipis ekstrem.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4B dan Bab 8B secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan ukuran standar tabung saat membandingkan hasil indeks padat.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Trade-Off Biaya dengan Fungsi Penalti</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan titik balik pemilihan antara aluminium 6061-T6 dan komposit CFRP untuk dua segmen berbeda (mesin umum vs robot kecepatan tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik balik pemilihan antara aluminium 6061-T6 dan komposit CFRP untuk dua segmen berbeda (mesin umum vs robot kecepatan tinggi).</p>
  <h4>Poin bahasan</h4><p>Penggunaan Z = α_1·m + C dengan nilai tukar penghematan massa inersia α_1 rendah vs tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keputusan: pilih kandidat dengan Z terendah; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) taksir biaya bahan plus manufaktur sambungan, 2) masukkan α_1 sesuai penghematan daya motor/siklus, 3) evaluasi nilai Z masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lengan kecepatan rendah (α_1 kecil), Al 6061-T6 jauh lebih ekonomis karena biaya bahan dan perakitan bautnya rendah dibanding CFRP. Latihan: pada kondisi apa harga CFRP yang 15 kali lebih mahal per kg menjadi masuk akal?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ROI motor servo listrik lengkap di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9B pada studi kasus konkret.</p>
  <h4>Kesalahan umum</h4><p>Memilih CFRP untuk mesin pengangkat lambat hanya karena terlihat lebih canggih.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Rekomendasi dan Kandidat Cadangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun ringkasan rekomendasi akhir studi kasus balok ringan lengkap dengan alasan eliminasi pesaing dan opsi cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan rekomendasi akhir studi kasus balok ringan lengkap dengan alasan eliminasi pesaing dan opsi cadangan.</p>
  <h4>Poin bahasan</h4><p>Al 6061-T6 sebagai pemenang seimbang; CFRP sebagai opsi performa tinggi; baja profil tipis sebagai cadangan biaya rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Format ringkasan 1 paragraf + 1 tabel keputusan; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan pemenang beserta angka indeksnya, 2) catat asumsi lingkungan dan batas tekuk, 3) cantumkan satu kandidat cadangan beserta pemicu peralihannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dokumentasi mencatat Al 6061-T6 terpilih untuk prototipe dan produksi awal karena menghemat 40% massa dari baja dengan stok lokal melimpah. Latihan: tulis satu kalimat alasan menolak Ti-6Al-4V pada studi kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun gambar kerja detail sambungan baut/las.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 1 sesuai format dokumentasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil tanpa mencatat asumsi faktor bentuk penampang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus 2: Wadah Tekan (Pressure Vessel) Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode Ashby untuk menyeleksi material bejana tekan silinder dengan menyeimbangkan massa ringan, batas luluh, dan ketangguhan retak (LBB).</p>
  <details>
  <summary><h3>A. Translasi Fungsi dan Batasan Bejana Tekan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel translasi 4 kolom untuk silinder bertekanan p = 10 MPa, R = 0,25 m, dan L = 1,0 m dengan dua skenario: stasioner vs portabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel translasi 4 kolom untuk silinder bertekanan p = 10 MPa, R = 0,25 m, dan L = 1,0 m dengan dua skenario: stasioner vs portabel.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tajam objektif: min biaya (tangki pabrik) vs min massa (tangki gas portabel/roket).</p>
  <h4>Definisi &amp; notasi</h4><p>σ_h = p·R / t; syarat keamanan ganda: tidak luluh &amp; aman retak; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kunci tekanan kerja, jari-jari, dan panjang tangki, 2) pisahkan syarat mutlak korosi/suhu, 3) tetapkan objektif utama sesuai lokasi pemakaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung oksigen selam portabel mengutamakan massa minimum dan tahan korosi air laut, sedangkan tangki kompresor bengkel mengutamakan biaya terendah. Latihan: sebutkan satu batasan biner penting untuk tangki gas hidrogen bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tebal desain resmi wajib merujuk kode ASME Boiler and Pressure Vessel Code Sec. VIII.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara konteks aplikasi mengubah objektif Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat keselamatan kode ASME ketika merancang tangki bertekanan nyata.</p>
  </details>
  <details>
  <summary><h3>B. Screening Ketangguhan Retak dan Ketahanan Korosi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyaring material rapuh (keramik, besi cor kelabu, kaca) agar tangki tidak pernah meledak getas akibat goresan mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring material rapuh (keramik, besi cor kelabu, kaca) agar tangki tidak pernah meledak getas akibat goresan mikro.</p>
  <h4>Poin bahasan</h4><p>Pemakaian batas minimum K_Ic dan %EL pada tahap screening untuk menyingkirkan material tak toleran cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter aman: K_Ic tinggi + %EL ≥ 10% + tahan media isi; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan media fluida di dalam tangki, 2) buang seluruh kelas keramik dan besi cor getas, 3) periksa kompatibilitas las untuk sambungan tutup ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski kaca atau SiC kuat tekan, nilainya di peta K_Ic sangat rendah sehingga langsung dicoret dari kandidat bejana tekan logam. Latihan: mengapa kemampuan las (weldability) menjadi filter penting untuk tangki silinder baja?</p>
  <h4>Batas Cakupan</h4><p>Analisis perambatan retak siklik tangki dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan filter biner Bab 3B dengan peta K_Ic Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Meneruskan material ber-rasio σ_y/ρ tinggi namun rapuh ke tahap final tangki gas.</p>
  </details>
  <details>
  <summary><h3>C. Pemeringkatan Luluh (σy/ρ) vs Leak-Before-Break (KIc²/σy)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan kandidat baja 4140, Al 6061-T6, dan Ti-6Al-4V menggunakan indeks massa luluh sekaligus toleransi ukuran retak kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kandidat baja 4140, Al 6061-T6, dan Ti-6Al-4V menggunakan indeks massa luluh sekaligus toleransi ukuran retak kritis.</p>
  <h4>Poin bahasan</h4><p>Mengapa baja kekuatan ultra-tinggi bisa berisiko pecah mendadak bila ukuran retak kritis a_c lebih kecil daripada tebal dinding t.</p>
  <h4>Definisi &amp; notasi</h4><p>M_yield = σ_y / ρ; M_LBB = K_Ic² / σ_y; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung tebal t = p·R/σ_y dan massa cangkang tiap kandidat, 2) periksa rasio K_Ic²/σ_y pada peta σ_y–K_Ic, 3) pastikan syarat bocor-sebelum-pecah terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p = 10 MPa, R = 0,25 m, L = 1 m, Ti-6Al-4V menghasilkan massa sel teringan 19,77 kg (t = 2,84 mm), dibanding Al 6061-T6 (38,42 kg, t = 9,06 mm) dan baja 4140 (47,06 kg, t = 3,82 mm). Latihan: hitung penghematan massa persen beralih dari baja 4140 ke Ti-6Al-4V (kunci: 58,0%).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan dinding tipis (t/R kurang dari 0,1) tanpa memasukkan massa tutup bola/elips.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5E dan Bab 6D secara berpasangan.</p>
  <h4>Kesalahan umum</h4><p>Memilih dinding paling tipis hasil rumus luluh tanpa mengecek ketangguhan retak.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Skenario Stasioner (Biaya) vs Dirgantara (Massa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa tangki kompresor pabrik tetap memakai baja karbon sementara tangki roket memakai titanium atau komposit COPV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa tangki kompresor pabrik tetap memakai baja karbon sementara tangki roket memakai titanium atau komposit COPV.</p>
  <h4>Poin bahasan</h4><p>Evaluasi indeks biaya σ_y/(C_m·ρ) dibanding indeks massa σ_y/ρ.</p>
  <h4>Definisi &amp; notasi</h4><p>M_cost = σ_y / (C_m · ρ); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung estimasi biaya bahan baku sel (m × C_m), 2) bandingkan selisih biaya dengan nilai ekonomis penghematan berat, 3) tentukan pemenang tiap skenario.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika baja $1/kg berbiaya ~$47 untuk sel 47 kg sementara titanium $30/kg berbiaya ~$593 untuk sel 19,8 kg, pabrik stasioner pasti memilih baja tetapi pesawat ruang angkasa memilih titanium. Latihan: sebutkan satu contoh aplikasi perantara (bukan pabrik, bukan roket) yang memilih aluminium.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup biaya inspeksi NDT radiografi sambungan las.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pelajaran trade-off harga vs massa dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan baja merupakan pilihan buruk untuk tangki tekan hanya karena paling berat.</p>
  </details>
  <details>
  <summary><h3>E. Pengecekan Akhir: Aspek Pengujian dan Sertifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum bahwa hasil seleksi Ashby tangki tekan harus dilanjutkan ke pemeriksaan kode tekan, uji hidrostatik, dan verifikasi MTC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum bahwa hasil seleksi Ashby tangki tekan harus dilanjutkan ke pemeriksaan kode tekan, uji hidrostatik, dan verifikasi MTC.</p>
  <h4>Poin bahasan</h4><p>Rujukan ke Buku 11 untuk verifikasi sertifikat EN 10204 tipe 3.2 pada bejana tekan kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang akhir: Ashby → Kode Desain → Spesifikasi/MTC (Buku 11); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kunci kelas material pemenang, 2) serahkan ke tahap perhitungan ASME/EN lengkap, 3) wajibkan sertifikat inspeksi independen saat pengadaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki penyimpanan LPG tidak boleh menerima baja pelat biasa tanpa sertifikat pengujian kimia dan impak sesuai standar. Latihan: mengapa tangki bertekanan sering mensyaratkan sertifikat uji lebih ketat daripada meja kerja?</p>
  <h4>Batas Cakupan</h4><p>Detail isi sertifikat 3.1 dan 3.2 dijelaskan pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kurikuler ke Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laporan seleksi Ashby saja cukup untuk memproduksi tabung gas aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 3: Pegas Ringan dan Komponen Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan indeks resiliensi Ashby untuk memilih material pegas berkapasitas energi tinggi pada aplikasi industri otomotif, dirgantara, dan alat presisi.</p>
  <details>
  <summary><h3>A. Translasi Kebutuhan Pegas Penyimpan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan fungsi, batasan, dan objektif untuk pegas koil maupun pegas daun yang harus menyimpan energi elastis U tanpa deformasi permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi, batasan, dan objektif untuk pegas koil maupun pegas daun yang harus menyimpan energi elastis U tanpa deformasi permanen.</p>
  <h4>Poin bahasan</h4><p>Pembedaan antara tujuan volume minimum (ruang sempit) vs massa minimum (komponen bergerak cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>U = 0,5 · k · x²; objektif min(V) atau min(m); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan energi elastis target dan batas panjang kerja, 2) kunci syarat tidak luluh dan tahan korosi ruang kerja, 3) pilih min(V) atau min(m) sebagai objektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas katup mesin balap mengutamakan massa kecil agar tidak mengalami resonansi (valve float), sedangkan pegas jam mekanik mengutamakan volume ringkas. Latihan: tulis dua batasan utama untuk pegas suspensi kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus konstanta pegas lilitan heliks secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 dan Bab 6B secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mencari material pegas berdasarkan modulus E tinggi alih-alih rasio σ_y²/E.</p>
  </details>
  <details>
  <summary><h3>B. Pemeringkatan Indeks Volume (σy²/E) vs Massa (σy²/(Eρ))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung dan membandingkan posisi baja pegas, perunggu fosfor, titanium Ti-6Al-4V, GFRP, dan elastomer pada kedua indeks pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan posisi baja pegas, perunggu fosfor, titanium Ti-6Al-4V, GFRP, dan elastomer pada kedua indeks pegas.</p>
  <h4>Poin bahasan</h4><p>Alasan baja pegas ber-σ_y tinggi unggul dalam volume ringkas, sedangkan CFRP, GFRP, dan titanium mendominasi massa minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>M_vol = σ_y² / E; M_mass = σ_y² / (E · ρ); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ambil σ_y dan E yang tepat (termasuk kondisi temper/perlakuan panas), 2) hitung indeks volume dan massa secara terpisah, 3) urutkan pemenang kedua skenario.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari hitungan Bab 6B, nilai massa pegas Ti-6Al-4V (1.533,4 J/kg) lebih dari tiga kali lipat Al 6061-T6 (408,9 J/kg) dan lebih dari 30 kali baja lunak (46,5 J/kg). Latihan: hitung indeks massa bila baja pegas khusus memiliki σ_y = 1.400 MPa, E = 207 GPa, ρ = 7,85 Mg/m³ (kunci: 1.206 J/kg).</p>
  <h4>Batas Cakupan</h4><p>Elastomer cocok untuk peredaman besar tetapi tidak akurat untuk pegas presisi linier.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kenapa pegas daun truk komposit serat kaca mulai menggantikan baja.</p>
  <h4>Kesalahan umum</h4><p>Memakai data σ_y baja lunak 275 MPa saat menilai potensi keluarga baja pegas.</p>
  </details>
  <details>
  <summary><h3>C. Peta Ashby σy vs E untuk Seleksi Visual Pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memplot garis panduan kemiringan 1/2 (log σ_y = 0,5·log E + c) pada peta kekuatan terhadap modulus untuk memvisualisasikan kandidat pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memplot garis panduan kemiringan 1/2 (log σ_y = 0,5·log E + c) pada peta kekuatan terhadap modulus untuk memvisualisasikan kandidat pegas.</p>
  <h4>Poin bahasan</h4><p>Pembuktian singkat kemiringan garis panduan M_vol = σ_y²/E → log σ_y = 0,5·log E + 0,5·log M_vol.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis panduan pada peta log σ_y vs log E memiliki kemiringan 1/2; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) sejajarkan penggaris pada kemiringan 0,5 di peta σ_y–E, 2) geser ke arah kiri atas (σ_y tinggi, E rendah), 3) baca keluarga material yang tersentuh terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat garis digeser ke kiri atas, elastomer, CFRP, baja pegas dikeraskan, dan paduan titanium muncul di garis terdepan sementara besi cor dan keramik tertinggal jauh. Latihan: mengapa garis digeser ke kiri atas bukan kanan bawah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpangan modulus akibat suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan teknik garis miring Bab 7B pada peta selain E–ρ.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kemiringan 2 alih-alih 0,5 pada sumbu log σ_y vs log E.</p>
  </details>
  <details>
  <summary><h3>D. Peran Ketahanan Lelah dan Korosi Tegangan pada Pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa kandidat unggul statik tetap harus lolos uji lelah siklus tinggi dan relaksasi tegangan sebelum dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kandidat unggul statik tetap harus lolos uji lelah siklus tinggi dan relaksasi tegangan sebelum dipilih.</p>
  <h4>Poin bahasan</h4><p>Pengantar singkat batas endurance baja pegas (shot peening) dan risiko patah lelah pada pegas katup atau suspensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan batas cakupan: analisis umur lelah S-N dirujuk ke Buku 07; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek apakah pegas menerima ribuan atau jutaan siklus beban, 2) pertimbangkan lingkungan lembap atau panas, 3) utamakan material dengan data batas lelah teruji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perunggu fosfor dan baja tahan karat 302 dipilih pada pegas kontak listrik dan alat laut meski indeks massanya di bawah Ti-6Al-4V karena ketahanan korosinya andal. Latihan: sebutkan satu kerugian pegas baja karbon biasa jika dipakai di ruang terbuka tepi pantai.</p>
  <h4>Batas Cakupan</h4><p>Kurva S-N dan mekanisme lelah penuh dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pembaca tentang batas seleksi statik.</p>
  <h4>Kesalahan umum</h4><p>Memilih komposit atau logam tanpa memeriksa ketahanannya terhadap jutaan siklus beban.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi Akhir untuk Tiga Kategori Pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun keputusan ringkas pemenang Ashby untuk pegas industri murah, pegas dirgantara ringan, dan pegas alat laut presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keputusan ringkas pemenang Ashby untuk pegas industri murah, pegas dirgantara ringan, dan pegas alat laut presisi.</p>
  <h4>Poin bahasan</h4><p>Baja pegas (industri massal), Ti-6Al-4V / GFRP (ringan), perunggu fosfor / SS 316 (tahan korosi).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel keputusan 3 skenario; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pasangkan tiap skenario dengan objektif dominannya, 2) verifikasi ketersediaan ukuran kawat/lembar, 3) catat perlunya uji lelah lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pegas koil mobil penumpang tetap memilih baja pegas karena biaya kawatnya sangat efisien dan mudah diproduksi massal dalam jutaan unit per tahun. Latihan: mengapa pegas jam tangan sering memakai paduan Elinvar atau baja tahan karat khusus?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain dimensi ulir kawat pegas.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 3 dengan format komparatif bersih.</p>
  <h4>Kesalahan umum</h4><p>Mengusulkan titanium mahal untuk pegas penjepit kertas atau klip rumah tangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 4: Penukar Kalor dan Aplikasi Termal Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa metode Ashby juga bekerja mulus pada seleksi sifat non-mekanis seperti konduktivitas termal dan ekspansi termal presisi.</p>
  <details>
  <summary><h3>A. Indeks Konduktivitas Termal untuk Heatsink Komponen Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks sederhana untuk memaksimalkan perpindahan panas melalui pelat pendingin dengan batas isolasi atau bobot ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks sederhana untuk memaksimalkan perpindahan panas melalui pelat pendingin dengan batas isolasi atau bobot ringan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tembaga (k ≈ 390 W/m·K), aluminium 6061 (k ≈ 167 W/m·K), dan aluminium nitride (isolator listrik konduktif panas).</p>
  <h4>Definisi &amp; notasi</h4><p>M_thermal = k / ρ (bobot ringan) atau k / C_m·ρ (murah); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan apakah pendingin harus terisolasi listrik dari chip, 2) bandingkan rasio k/ρ dan k/(C_m·ρ), 3) periksa kemudahan ekstrusi sirip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski konduktivitas tembaga lebih dari 2 kali aluminium, densitas tembaga 3,3 kali lebih besar sehingga aluminium lebih unggul pada pendingin ringan (k/ρ = 61,9 vs 43,5). Latihan: kapan heatsink tembaga tetap dipilih daripada aluminium?</p>
  <h4>Batas Cakupan</h4><p>Analisis konveksi sirip penuh dibahas pada rumpun Perpindahan Kalor dan Massa.</p>
  <h4>Keterkaitan</h4><p>Memperluas penerapan metode Ashby melampaui batas mekanis Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Memilih tembaga untuk pendingin udara laptop hanya karena k absolutnya paling tinggi tanpa mengecek berat.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Insulasi Termal untuk Dinding Tungku dan Termos</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih material berkonduktivitas termal serendah mungkin sekaligus tahan suhu kerja tanpa meluluh atau terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih material berkonduktivitas termal serendah mungkin sekaligus tahan suhu kerja tanpa meluluh atau terbakar.</p>
  <h4>Poin bahasan</h4><p>Perbandingan busa polimer (suhu rendah), wol mineral/serat kaca (menengah), dan batu bata tahan api keramik (suhu tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Minimalkan k (atau maksimalkan 1/k) dengan syarat T_service ≥ T_operasi; rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) saring kandidat berdasarkan suhu kerja maksimum, 2) urutkan sisa kandidat berdasarkan k terkecil, 3) verifikasi densitas dan kekuatan tekan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: busa poliuretan sangat efektif mengisolasi kulkas pada suhu ruang, tetapi terbakar pada dinding tungku 900 °C sehingga digantikan serat keramik alumina-silika. Latihan: mengapa udara tenang merupakan isolator termal yang sangat baik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan koefisien perpindahan panas total U.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan efektivitas screening suhu Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Memilih insulator berdasarkan k terendah tanpa memeriksa batas suhu nyalanya.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Minimalkan Distorsi Termal pada Instrumen Presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan indeks k/α untuk meminimalkan perubahan bentuk komponen optik atau mesin presisi ketika terkena gradien panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan indeks k/α untuk meminimalkan perubahan bentuk komponen optik atau mesin presisi ketika terkena gradien panas.</p>
  <h4>Poin bahasan</h4><p>Peran konduktivitas tinggi k (meratakan suhu cepat) dan koefisien muai α rendah (mengurangi perubahan panjang).</p>
  <h4>Definisi &amp; notasi</h4><p>M_distortion = k / α (maksimalkan M); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi bahwa sumber galat adalah pemuaian tak merata, 2) cari bahan dengan α sangat kecil (Invar, Zerodur) atau k sangat tinggi (SiC, Cu), 3) hitung rasio k/α.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cermin teleskop ruang angkasa menggunakan kaca keramik Zerodur atau silikon karbida (SiC) karena nilai distorsi termalnya sangat rendah dibanding aluminium biasa. Latihan: mengapa rangka aluminium murni sulit dipakai untuk tolok ukur kalibrasi mikrometer presisi tinggi?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan elemen hingga termo-mekanis tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat termal dasar dari Buku 08 dalam seleksi Ashby.</p>
  <h4>Kesalahan umum</h4><p>Hanya meminimalkan nilai α tanpa mempertimbangkan kemampuan bahan meratakan panas lewat k.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Kejutan Termal (Thermal Shock Resistance)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan indeks σ_f/(E·α) untuk memilih keramik dan kaca tahan retak saat didinginkan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan indeks σ_f/(E·α) untuk memilih keramik dan kaca tahan retak saat didinginkan mendadak.</p>
  <h4>Poin bahasan</h4><p>Alasan kaca borosilikat (Pyrex) jauh lebih tahan air panas mendadak dibanding kaca jendela biasa karena nilai α-nya jauh lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>M_shock = σ_f / (E · α); rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung tegangan termal saat perubahan suhu ΔT terkekang σ = E·α·ΔT, 2) bandingkan dengan kekuatan patah tarik σ_f, 3) maksimalkan σ_f/(E·α).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca kuarsa lebur dan borosilikat mampu menahan siraman dingin mendadak pada alat laboratorium karena koefisien muai termal yang sangat rendah. Latihan: mengapa modulus E yang terlalu besar justru memperbesar tegangan kejutan termal?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktor Biot dan laju pendinginan konveksi transien.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat mekanis Buku 05 dengan sifat termal Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahan keramik yang sangat keras otomatis tahan dituangi air dingin saat masih panas.</p>
  </details>
  <details>
  <summary><h3>E. Peta Konduktivitas vs Resistivitas untuk Desain Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengilustrasikan penggunaan peta Ashby non-mekanis untuk menemukan material langka yang menghantarkan panas tetapi menyekat arus listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengilustrasikan penggunaan peta Ashby non-mekanis untuk menemukan material langka yang menghantarkan panas tetapi menyekat arus listrik.</p>
  <h4>Poin bahasan</h4><p>Ruang kosong unik yang ditempati oleh keramik oksida/nitrida seperti Al2O3, AlN, dan BeO sebagai substrat modul daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter ganda: k tinggi DAN ρ_listrik tinggi; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tandai batas minimum resistivitas listrik isolator, 2) geser batas k setinggi mungkin, 3) evaluasi pilihan keramik teknis di kuadran tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: modul transistor daya kendaraan listrik memakai substrat keramik AlN atau Al2O3 untuk membuang panas ke heatsink tanpa menimbulkan hubung singkat. Latihan: mengapa logam murni gugur pada peta seleksi isolator-pendingin ini?</p>
  <h4>Batas Cakupan</h4><p>Aspek manufaktur pengemasan semikonduktor berada di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 4 dengan contoh lintas bidang Teknik Mesin–Elektro.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lembar tembaga langsung di bawah kaki komponen listrik bertegangan tanpa isolator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 5: Memilih Material Produk Konsumen &amp; Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pemilihan material berbasis biaya rendah, volume besar, estetika, dan solusi komposit untuk produk konsumen sehari-hari.</p>
  <details>
  <summary><h3>A. Translasi Produk Konsumen: Rangka Sepeda dan Casing Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan prioritas desain produk massal (harga kompetitif, tampilan, ringan, tahan jatuh) dari mesin industri berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prioritas desain produk massal (harga kompetitif, tampilan, ringan, tahan jatuh) dari mesin industri berat.</p>
  <h4>Poin bahasan</h4><p>Pentingnya memasukkan faktor pengalaman sentuh, warna permukaan, dan kemampuan cetak massal ke tahap translasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Objektif ganda: min(C_total) dan min(m) dengan syarat estetika; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan target harga jual dan volume produksi tahunan, 2) masukkan syarat tahan gores atau tahan benturan jatuh, 3) bebaskan opsi logam vs polimer vs komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: casing laptop tipis mengutamakan kekakuan panel E^(1/3)/ρ sekaligus tampilan premium sehingga aluminium CNC, paduan magnesium die-cast, dan serat karbon bersaing ketat. Latihan: sebutkan satu faktor non-mekanis penting pada casing ponsel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup riset pasar atau ergonomi pengguna secara psikologis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2 dan Bab 9 dalam produk konsumen nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan volume produksi saat memilih metode pembentukan casing plastik vs aluminium.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Tiga Kelas Rangka Sepeda: Baja, Aluminium, CFRP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan trade-off kekakuan, berat, kenyamanan redaman getaran, kemudahan perbaikan, dan harga dari ketiga rangka populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off kekakuan, berat, kenyamanan redaman getaran, kemudahan perbaikan, dan harga dari ketiga rangka populer.</p>
  <h4>Poin bahasan</h4><p>Mengapa baja cromoly masih digemari sepeda touring, aluminium mendominasi kelas menengah, dan karbon mendominasi balap.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks komparasi 3 kandidat lintas kelas; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan keunggulan masing-masing memakai indeks balok E^(1/2)/ρ dan kekuatan σ_y^(2/3)/ρ, 2) tambahkan kriteria mudah las/perbaikan di lapangan, 3) sesuaikan dengan profil pengguna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangka baja dapat dilas di bengkel sederhana saat ekspedisi jarak jauh, sedangkan rangka karbon memerlukan inspeksi NDT khusus setelah jatuh keras. Latihan: kelas rangka mana yang paling optimal untuk sepeda balap profesional beranggaran tinggi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail geometri sudut rangka atau aerodinamika.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus pembanding populer metode Ashby.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sepeda karbon selalu pilihan terbaik untuk semua jenis pengendara dan anggaran.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Material Kemasan: Botol Kaca vs Aluminium vs PET</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bagaimana fungsi penghalang gas, berat kirim, dan kekuatan benturan menghasilkan pemenang berbeda untuk minuman ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana fungsi penghalang gas, berat kirim, dan kekuatan benturan menghasilkan pemenang berbeda untuk minuman ringan.</p>
  <h4>Poin bahasan</h4><p>Analisis ringkas mengapa botol kaca tahan gores tetapi berat, kaleng aluminium sangat ringan dan tahan tekanan CO2, serta PET murah dan tak mudah pecah.</p>
  <h4>Definisi &amp; notasi</h4><p>Objektif: min massa &amp; biaya per liter minuman dengan batas permeasi gas; rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan syarat penghalang oksigen/CO2 dan daya tahan jatuh, 2) bandingkan massa wadah kosong terhadap massa isi, 3) tambahkan pertimbangan daur ulang awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaleng aluminium dapat menampung minuman berkarbonasi dengan berat hanya ~13 gram karena memanfaatkan sifat ulet logam untuk bentuk kubah tipis tahan tekanan. Latihan: mengapa botol PET kurang cocok untuk minuman yang sangat peka terhadap difusi oksigen?</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap energi daur ulang dan LCA botol dibahas pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju Buku 10 (*Keberlanjutan dan Daur Ulang Material*).</p>
  <h4>Kesalahan umum</h4><p>Memilih kemasan hanya dari harga bahan baku tanpa menghitung ongkos angkut beratnya.</p>
  </details>
  <details>
  <summary><h3>D. Solusi Material Hibrida dan Pelapisan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kapan dua material digabungkan (lapisan anti-karat di atas inti murah, atau inti karet di balik pegangan keras) untuk menembus batas bahan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan dua material digabungkan (lapisan anti-karat di atas inti murah, atau inti karet di balik pegangan keras) untuk menembus batas bahan tunggal.</p>
  <h4>Poin bahasan</h4><p>Contoh praktis baja galvanis, bimetal termostat, dan pegangan obeng two-shot molding (PP + TPE).</p>
  <h4>Definisi &amp; notasi</h4><p>Hibrida = kombinasi sifat dua kelas dalam satu komponen; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi dua syarat permukaan vs inti yang saling bertolak belakang, 2) pilih bahan inti murah untuk kekakuan/kekuatan, 3) tambahkan lapisan luar tipis untuk korosi, gesekan, atau kenyamanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gagang palu modern memakai inti baja/fiberglass kuat yang dibungkus selubung elastomer lunak untuk menyerap getaran dan mencegah selip di tangan. Latihan: sebutkan satu contoh produk rumah tangga yang memisahkan material inti dan permukaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia elektroplating atau proses adhesi polimer penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup keterbatasan bahan tunggal yang ditemui di Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Membeli paduan utuh sangat mahal padahal kebutuhan tahan korosi hanya terjadi di lapisan permukaan 0,1 mm.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Volume Produksi terhadap Biaya Total Komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bagaimana biaya cetakan (tooling) yang tinggi membuat cetak injeksi murah pada 100.000 unit namun mahal pada 100 unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana biaya cetakan (tooling) yang tinggi membuat cetak injeksi murah pada 100.000 unit namun mahal pada 100 unit.</p>
  <h4>Poin bahasan</h4><p>Kurva biaya per unit C = C_material + C_proses + C_tooling/N dan titik potong antar-metode produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total / unit = C_var + C_fixed / N (syarat N lebih besar dari 0); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) taksir biaya cetakan tetap dan biaya per unit variabel, 2) bagi biaya cetakan dengan rencana volume produksi N, 3) bandingkan dua opsi proses pada titik N tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan injeksi plastik $20.000 berbiaya $200/unit jika hanya mencetak 100 buah, tetapi hanya $0,20/unit jika mencetak 100.000 buah — jauh lebih murah dari 3D printing. Latihan: pada volume N berapa cetakan $20.000 (variabel $1) menjadi lebih murah dari permesinan tanpa cetakan ($21/unit)? (kunci: N = 1.000 unit).</p>
  <h4>Batas Cakupan</h4><p>Estimasi akuntansi manufaktur penuh dibahas di Teknik Produksi dan Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis biaya bahan Bab 6A dengan biaya cetakan nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih cetak injeksi logam/plastik untuk produksi prototipe 10 unit.</p>
  </details>
  <details>
  <summary><h3>F. Kesimpulan Seleksi Produk Massal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum bahwa desain produk konsumen berhasil ketika indeks Ashby selaras dengan strategi manufaktur, estetika, dan keberlanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum bahwa desain produk konsumen berhasil ketika indeks Ashby selaras dengan strategi manufaktur, estetika, dan keberlanjutan.</p>
  <h4>Poin bahasan</h4><p>Integrasi akhir fungsi mekanis, biaya total per unit, dan kemudahan daur ulang akhir masa pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist produk konsumen: Indeks + Proses + Estetika + Daur Ulang; rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan syarat keselamatan dan fungsi lulus, 2) optimalkan biaya per unit di volume target, 3) periksa kemudahan pembongkaran komponen di akhir umur produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: casing elektronik modern mulai beralih dari sekrup tertutup lem ke klip lepas-pasang demi kemudahan servis dan daur ulang. Latihan: sebutkan satu faktor desain yang mempermudah daur ulang produk konsumen di akhir masa pakainya.</p>
  <h4>Batas Cakupan</h4><p>Prinsip Design for Disassembly dibahas mendalam di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian 5 studi kasus utama Bab 11–15.</p>
  <h4>Kesalahan umum</h4><p>Menutup seleksi produk konsumen tanpa memperhitungkan biaya perkakas cetak dan skenario akhir umur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Verifikasi Data Material dan Risiko Sumber Informasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara memeriksa keandalan data properti material sebelum dimasukkan ke rumus indeks Ashby agar keputusan tidak dibangun di atas angka cacat.</p>
  <details>
  <summary><h3>A. Hierarki Keandalan Sumber Data Properti Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengurutkan sumber data dari yang paling tepercaya (standar ASTM/ISO/SNI, MTC, buku referensi akademik) hingga brosur pemasaran tak terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan sumber data dari yang paling tepercaya (standar ASTM/ISO/SNI, MTC, buku referensi akademik) hingga brosur pemasaran tak terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan status data untuk seleksi awal (rentang nilai peta Ashby) vs perhitungan final keselamatan (nilai minimum tersertifikasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Tier data: Standar Resmi / MTC &gt; Database Validated &gt; Katalog Pemasok &gt; Blog Bebas; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selalu cek asal angka yang dimasukkan ke spreadsheet, 2) pakai rentang tipikal hanya di tahap screening awal, 3) verifikasi dengan nilai minimum standar sebelum mengunci desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: brosur pemasok plastik yang hanya menampilkan kekuatan uji ideal kering pada suhu 23 °C dapat menyesatkan bila komponen beroperasi di udara lembap 60 °C. Latihan: mengapa data blog anonim tidak boleh dipakai sebagai dasar perhitungan faktor keamanan?</p>
  <h4>Batas Cakupan</h4><p>Tata cara audit sertifikat pabrik dibahas lengkap pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Melindungi validitas semua perhitungan indeks Bab 4–15.</p>
  <h4>Kesalahan umum</h4><p>Menyalin satu angka acak dari internet tanpa mencatat standar uji maupun kondisi suhunya.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa Satuan, Kondisi Uji, dan Rentang Variasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih pengecekan konsistensi satuan SI/imperial serta kesamaan kondisi temper, laju uji, dan kelembapan antar-kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengecekan konsistensi satuan SI/imperial serta kesamaan kondisi temper, laju uji, dan kelembapan antar-kandidat.</p>
  <h4>Poin bahasan</h4><p>Kesalahan fatal membandingkan baja kondisi anil dengan aluminium kondisi T6, atau mencampur satuan ksi dan MPa.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit apel-ke-apel: satuan seragam + suhu sama + standar uji sepadan; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi semua kandidat ke satu tabel satuan SI (Mg/m³, GPa, MPa), 2) tulis kode temper/perlakuan panas lengkap di samping nama paduan, 3) beri tanda bila ada kondisi uji berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis 'aluminium' saja sangat menyesatkan karena σ_y 1100-O hanya 35 MPa sedangkan 7075-T6 mencapai 503 MPa — selisih lebih dari 14 kali lipat! Latihan: sebutkan dua bahaya mencampur satuan ksi dan MPa pada satu rumus indeks.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail kode temper dan grade ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga keadilan komparasi pada seluruh peta dan tabel Ashby.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 'baja' atau 'aluminium' tanpa menyebut grade dan temper spesifik.</p>
  </details>
  <details>
  <summary><h3>C. Uji Sensitivitas: Seberapa Stabil Peringkat Pemenang?</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa apakah peringkat 1 tetap menang apabila data input properti atau harga berubah ±10–20%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah peringkat 1 tetap menang apabila data input properti atau harga berubah ±10–20%.</p>
  <h4>Poin bahasan</h4><p>Peran ketidakpastian data dalam menentukan apakah selisih indeks 3% benar-benar bermakna secara rekayasa atau hanya derau statistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang praktis: selisih indeks di bawah 5% dianggap seri; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung ulang indeks dengan nilai bawah dan nilai atas rentang elips, 2) lihat apakah urutan peringkat 1 dan 2 bertukar posisi, 3) jika bertukar, gunakan faktor sekunder (biaya/stok) untuk memutus seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada indeks E/ρ, baja (26,37), Al (25,56), dan Ti (25,73) terpaut kurang dari 4% — secara praktis ketiganya seri sehingga biaya dan bentuk penampanglah penentu akhir. Latihan: bila dua kandidat berselisih indeks hanya 2%, tindakan apa yang paling bijak?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo probabilistik penuh.</p>
  <h4>Keterkaitan</h4><p>Mencegah kepercayaan palsu pada angka desimal berlebih.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kandidat A mutlak lebih unggul dari B hanya karena indeksnya unggul 0,5%.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Penggunaan Data Ekstrapolasi Tanpa Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi peringatan terhadap ekstrapolasi sifat suhu ruang ke suhu ekstrem atau pemakaian data tarik untuk memprediksi beban impak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi peringatan terhadap ekstrapolasi sifat suhu ruang ke suhu ekstrem atau pemakaian data tarik untuk memprediksi beban impak.</p>
  <h4>Poin bahasan</h4><p>Kapan insinyur wajib menghentikan seleksi berbasis tabel dan meminta pengujian prototipe nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan hati-hati: verifikasi eksperimen untuk operasi kritis atau suhu/lingkungan baru; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tandai setiap angka yang diperoleh dari tebakan atau suhu berbeda, 2) nilai konsekuensi bila angka tersebut meleset 30%, 3) jadwalkan uji kupon atau prototipe bila risiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data kekakuan termoplastik pada 23 °C tidak boleh diekstrapolasi lurus ke 90 °C karena dekat suhu transisi gelas modulusnya dapat anjlok drastis. Latihan: sebutkan dua kondisi operasi ketika uji prototipe fisik mutlak dibutuhkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol manajemen uji laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin integritas data sebelum masuk tahap Dokumentasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sifat mekanis turun secara garis lurus terhadap suhu hingga titik leleh.</p>
  </details>
  <details>
  <summary><h3>E. Audit Cepat Tabel Seleksi Sebelum Rapat Desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyediakan 5 pemeriksaan cepat untuk memastikan seluruh tabel perbandingan bebas dari salah ketik, salah satuan, atau perbandingan tak adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 5 pemeriksaan cepat untuk memastikan seluruh tabel perbandingan bebas dari salah ketik, salah satuan, atau perbandingan tak adil.</p>
  <h4>Poin bahasan</h4><p>Cek sumber, cek satuan, cek grade/temper, cek rumus indeks, dan cek selisih sensitivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist audit tabel 5 poin; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca ulang tiap baris tabel terhadap sumber asli, 2) hitung ulang minimal satu baris secara manual/Python, 3) pastikan semua asumsi tertulis di catatan kaki tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemeriksaan satu baris manual langsung menangkap kesalahan umum lupa mengkuadratkan/mengakarkan modulus saat memakai indeks balok atau panel. Latihan: mana yang lebih berbahaya: salah ketik biaya 10% atau lupa mengonversi satuan kN ke N?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemeriksaan internal dokumen tim desain.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan materi matang untuk presentasi dan laporan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membawa tabel spreadsheet hasil salin-tempel tanpa satu pun verifikasi ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dokumentasi Keputusan dan Komunikasi dengan Tim Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyusun laporan pemilihan material satu hingga dua halaman yang ringkas, transparan, dan mudah disetujui oleh manajer, bagian pembelian, serta manufaktur.</p>
  <details>
  <summary><h3>A. Struktur Standar Laporan Pemilihan Material (Selection Memo)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun format dokumen keputusan yang mencakup tujuan, tabel translasi, hasil screening, pemeringkatan indeks, trade-off, dan rekomendasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format dokumen keputusan yang mencakup tujuan, tabel translasi, hasil screening, pemeringkatan indeks, trade-off, dan rekomendasi akhir.</p>
  <h4>Poin bahasan</h4><p>Prinsip satu pesan utama di atas: nyatakan pemenang dan alasan kunci dalam 3 kalimat pembuka sebelum menampilkan tabel rincian.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur memo: Ringkasan → Translasi → Screening → Indeks/Peta → Trade-Off → Rekomendasi &amp; Cadangan; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis ringkasan eksekutif di awal, 2) lampirkan tabel dan peta Ashby inti sebagai bukti, 3) tutup dengan kandidat cadangan serta langkah verifikasi lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: manajer proyek dapat langsung menyetujui penggantian baja ke Al 6061-T6 dalam 2 menit saat melihat tabel ringkas menunjukkan penghematan 40,6% massa dengan kenaikan biaya bahan hanya $0,32. Latihan: sebutkan bagian mana yang paling pertama dibaca oleh tim pengadaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format dokumen tender legal perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mengubah seluruh hasil teknis Bab 1–16 menjadi keputusan bisnis yang dapat dijalankan.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan puluhan halaman grafik mentah tanpa satu halaman ringkasan keputusan jelas.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Alasan Penolakan Kandidat secara Transparan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menuliskan justifikasi objektif mengapa kandidat populer tertentu tidak dipilih agar perdebatan yang sama tidak diulang di rapat berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan justifikasi objektif mengapa kandidat populer tertentu tidak dipilih agar perdebatan yang sama tidak diulang di rapat berikutnya.</p>
  <h4>Poin bahasan</h4><p>Pola kalimat faktual berbasis data (bukan opini pribadi) untuk mencatat kandidat yang gagal di screening atau kalah di fungsi penalti.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak keputusan = Pemenang + Kandidat Ditolak + Bukti Angka; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih 2–3 alternatif utama yang paling mungkin ditanyakan pemangku kepentingan, 2) catat alasan numerik penolakannya dalam 1 baris masing-masing, 3) simpan di arsip revisi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis 'Ti-6Al-4V ditolak karena biaya bahan 6,6 kali lebih tinggi per unit dengan pengurangan massa tak sepadan pada α_1 = $2/kg' jauh lebih meyakinkan daripada 'titanium terlalu mahal'. Latihan: ubah pernyataan 'plastik kurang kuat' menjadi alasan penolakan berbasis data.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada komunikasi teknis internal lintas tim.</p>
  <h4>Keterkaitan</h4><p>Mencegah pengulangan diskusi desain (rework) saat pergantian anggota tim.</p>
  <h4>Kesalahan umum</h4><p>Hanya mendokumentasikan pemenang tanpa menyimpan jejak alasan gugurnya kandidat lain.</p>
  </details>
  <details>
  <summary><h3>C. Menyampaikan Hasil ke Tiga Audiens Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan bahasa penyajian keputusan material untuk tim manufaktur, tim pengadaan, dan manajemen puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan bahasa penyajian keputusan material untuk tim manufaktur, tim pengadaan, dan manajemen puncak.</p>
  <h4>Poin bahasan</h4><p>Manufaktur peduli proses &amp; toleransi; pengadaan peduli harga, MOQ, &amp; lead time; manajemen peduli risiko, ROI, &amp; jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Adaptasi pesan berbasis kebutuhan audiens; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) siapkan 1 halaman teknis lengkap untuk arsip, 2) soroti dampak proses untuk bengkel, 3) soroti biaya/lead time untuk pembelian dan risiko untuk manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat berbicara ke bagian pembelian, tekankan standar setara yang tersedia lokal dan kandidat cadangan agar mereka punya posisi tawar baik dengan pemasok. Latihan: pertanyaan utama apa yang biasanya diajukan insinyur pengelasan terhadap rekomendasi baja baru?</p>
  <h4>Batas Cakupan</h4><p>Bukan modul pelatihan presentasi umum.</p>
  <h4>Keterkaitan</h4><p>Menjamin keputusan seleksi Ashby diterima dan dijalankan tanpa hambatan.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan rumus eksponen indeks panjang di hadapan rapat direksi yang hanya butuh angka dampak biaya.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan Memo Seleksi dengan Gambar Kerja dan Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjamin konsistensi antara nama material di laporan pemilihan, daftar material (BOM), dan catatan gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin konsistensi antara nama material di laporan pemilihan, daftar material (BOM), dan catatan gambar teknik.</p>
  <h4>Poin bahasan</h4><p>Pentingnya menyertakan standar resmi lengkap (mis. ASTM, EN, JIS) dan kode temper, bukan nama dagang umum semata.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai dokumen: Memo Ashby → BOM → Gambar Kerja → PO &amp; MTC (Buku 11); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) terjemahkan pemenang Ashby ke kode standar resmi yang akurat, 2) periksa kesamaan kode di BOM dan gambar kerja, 3) catat persyaratan inspeksi penerimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada menulis 'baja tahan karat' di gambar kerja, tulis 'AISI 316L / EN 1.4404, kondisi anil, sertifikat EN 10204 3.1'. Latihan: apa risiko menulis hanya 'aluminium keras' pada dokumen BOM?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan lengkap standar grade &amp; sertifikat ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi serah terima resmi dari Buku 09 ke Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai nama merek dagang tertutup sehingga mengunci pembelian ke satu pemasok tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Revisi Saat Terjadi Perubahan Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan alur perubahan rekayasa (ECO) singkat ketika material terpaksa diganti di tengah proyek akibat kelangkaan stok atau lonjakan harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan alur perubahan rekayasa (ECO) singkat ketika material terpaksa diganti di tengah proyek akibat kelangkaan stok atau lonjakan harga.</p>
  <h4>Poin bahasan</h4><p>Wajib mengulang pemeriksaan screening dan indeks pada material pengganti sebelum menyetujui perubahan di lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pengendalian perubahan: verifikasi ulang → catat alasan → perbarui BOM; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ajukan alasan perubahan secara tertulis, 2) jalankan cek ulang cepat terhadap batasan mutlak dan faktor keamanan, 3) perbarui memo seleksi dan riwayat revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti baut kelas 8.8 yang habis stok dengan kelas 4.6 tanpa tinjauan ulang dapat menyebabkan luluh fatal saat pengencangan. Latihan: sebutkan dua pemeriksaan wajib sebelum menyetujui penggantian darurat material.</p>
  <h4>Batas Cakupan</h4><p>Sistem manajemen mutu ISO 9001 penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup dokumen pemilihan material.</p>
  <h4>Kesalahan umum</h4><p>Mengganti grade material di gudang secara lisan tanpa pembaruan dokumen desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemilihan Material untuk Kondisi Khusus (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara ringkas penyesuaian metode Ashby ketika komponen menghadapi suhu sangat tinggi, lingkungan korosif berat, atau beban gesekan/aus.</p>
  <details>
  <summary><h3>A. Lingkungan Suhu Tinggi (Rangkak &amp; Oksidasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan pergeseran fokus seleksi dari σ_y suhu ruang menuju kekuatan rangkak (creep) dan kestabilan oksida pelindung saat T di atas 0,4·T_m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran fokus seleksi dari σ_y suhu ruang menuju kekuatan rangkak (creep) dan kestabilan oksida pelindung saat T di atas 0,4·T_m.</p>
  <h4>Poin bahasan</h4><p>Keluarga material tahan panas: baja tahan karat austenitik, superpaduan berbasis nikel, serta keramik tahan api.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan batas suhu homolog T_h = T/T_m; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi suhu operasi ke Kelvin, 2) periksa apakah rasio T/T_m melampaui 0,4, 3) gunakan data tegangan pecah rangkak (creep rupture) bukan σ_y suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sudu turbin gas bekerja di suhu di atas 80% titik leleh sehingga memerlukan superpaduan nikel berbutir tunggal alih-alih baja atau titanium. Latihan: mengapa aluminium tidak dipakai untuk blok penukar panas gas buang 600 °C?</p>
  <h4>Batas Cakupan</h4><p>Analisis kurva creep penuh dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Melengkapi filter suhu Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan data σ_y suhu ruang untuk merancang pipa uap panas 550 °C.</p>
  </details>
  <details>
  <summary><h3>B. Lingkungan Korosif dan Kelautan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenalkan pendekatan pemisahan material tahan korosi curah (Ti, SS 316L, Cu-Ni) vs pelapisan permukaan pelindung di atas baja murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan pendekatan pemisahan material tahan korosi curah (Ti, SS 316L, Cu-Ni) vs pelapisan permukaan pelindung di atas baja murah.</p>
  <h4>Poin bahasan</h4><p>Bahaya korosi lokal (pitting, galvanic) akibat menggabungkan dua logam berbeda potensial elektroda dalam satu elektrolit.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan berbasis pasangan media–suhu–material; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali zat kimia, pH, dan suhu fluida, 2) hindari kontak langsung dua logam jauh di deret galvanik tanpa isolator, 3) bandingkan biaya pelapisan ulang vs bahan tahan karat utuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sekrup baja karbon yang dipasang langsung pada pelat aluminium di udara laut akan mempercepat korosi galvanik di daerah sambungan. Latihan: sebutkan satu cara mencegah korosi galvanik pada sambungan dua logam berbeda.</p>
  <h4>Batas Cakupan</h4><p>Kimia elektrokimia korosi penuh dibahas pada rumpun Korosi dan Proteksi.</p>
  <h4>Keterkaitan</h4><p>Memperluas filter biner korosi di Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja tahan karat tipe 304 otomatis kebal terhadap segala jenis air laut dan klorida.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Gesekan, Aus, dan Bantalan Luncur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan indeks sederhana PV (tekanan × kecepatan) untuk memilih pasangan material bantalan luncur agar tidak cepat aus atau meleleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan indeks sederhana PV (tekanan × kecepatan) untuk memilih pasangan material bantalan luncur agar tidak cepat aus atau meleleh.</p>
  <h4>Poin bahasan</h4><p>Peran koefisien gesek rendah dan ketahanan aus permukaan tanpa mengorbankan ketangguhan inti komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas PV = P · V (satuan MPa·m/s); rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan tekanan kontak P dan kecepatan luncur V, 2) bandingkan hasil kali PV terhadap katalog material bantalan (PTFE, nilon, perunggu), 3) periksa kebutuhan pelumasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bushing polimer PTFE-berisi cocok untuk gerakan lambat tanpa pelumas, sedangkan bantalan perunggu berpelumas oli menangani beban jauh lebih berat. Latihan: mengapa dua permukaan baja lunak identik cenderung mengalami macet (galling) saat bergesekan kering?</p>
  <h4>Batas Cakupan</h4><p>Tribologi lanjutan berada di rumpun Pelumasan dan Tribologi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sifat permukaan sebagai komplemen seleksi curah.</p>
  <h4>Kesalahan umum</h4><p>Memilih pasangan material keras-dengan-keras tanpa memeriksa gesekan dan pelumasan.</p>
  </details>
  <details>
  <summary><h3>D. Komponen Tahan Benturan Berulang dan Energi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan batas ketangguhan retak dan energi impak dengan strategi perlindungan lapisan luar tahan benturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan batas ketangguhan retak dan energi impak dengan strategi perlindungan lapisan luar tahan benturan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kebutuhan penyerapan energi sekali pakai (zona remuk) vs ketahanan benturan berulang tanpa retak mikro.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi σ_y memadai + K_Ic tinggi + daktilitas baik; rujukan Askeland &amp; Wright (2016).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bedakan beban kejut sekali vs siklik, 2) singkirkan material getas pada tahap screening, 3) verifikasi uji impak (Buku 06) pada suhu operasi terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bemper dan helm keselamatan memadukan kulit luar polikarbonat/ABS tangguh dengan lapisan busa EPS penyerap energi tumbukan. Latihan: mengapa polikarbonat dipilih daripada akrilik untuk pelindung wajah industri?</p>
  <h4>Batas Cakupan</h4><p>Uji impak Charpy dibahas penuh pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjaga keterkaitan dengan Buku 06 dan Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kekerasan permukaan sebagai satu-satunya syarat memilih pelindung benturan.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Meminta Kajian Spesialis Material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan indikator batas kompetensi ketika kompleksitas risiko mengharuskan keterlibatan insinyur korosi, metalurgis, atau analis patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan indikator batas kompetensi ketika kompleksitas risiko mengharuskan keterlibatan insinyur korosi, metalurgis, atau analis patah.</p>
  <h4>Poin bahasan</h4><p>Kombinasi berisiko tinggi: suhu sangat tinggi, fluida berbahaya/beracun, tekanan ekstrem, atau komponen keselamatan nyawa (pesawat/medis).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kehati-hatian rekayasa profesional; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi bendera merah risiko tinggi sejak translasi awal, 2) jadwalkan peninjauan sejawat spesialis, 3) dokumentasikan semua standar keselamatan resmi yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan paduan untuk implan tulang manusia atau bejana reaktor kimia memerlukan pengujian biokompatibilitas atau korosi tegangan oleh spesialis bersertifikat. Latihan: sebutkan dua kondisi lingkungan yang wajib melibatkan tinjauan spesialis material.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur perizinan profesi insinyur.</p>
  <h4>Keterkaitan</h4><p>Menetapkan batas penggunaan praktis metode Ashby dasar.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan seleksi material komponen nyawa berisiko ekstrem sendirian tanpa verifikasi kode dan spesialis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Metode Ashby, Latihan Terpadu, dan Jembatan Buku Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh tahapan metode Ashby dalam satu daftar periksa kerja lengkap sekaligus menghubungkannya ke Buku 10 (Keberlanjutan) dan Buku 11 (Standar &amp; MTC).</p>
  <details>
  <summary><h3>A. Daftar Periksa Utama 10 Langkah Metode Ashby</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum seluruh proses dari translasi hingga dokumentasi akhir ke dalam satu panduan operasional ringkas yang siap dicetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh proses dari translasi hingga dokumentasi akhir ke dalam satu panduan operasional ringkas yang siap dicetak.</p>
  <h4>Poin bahasan</h4><p>Cek fungsi, batasan, objektif, variabel bebas, screening, penurunan indeks, peta Ashby, faktor bentuk, fungsi penalti, dan verifikasi sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>10 langkah terurut bebas lompatan; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ikuti urutan 1–10 tanpa melompati tahap screening, 2) perbarui hasil bila muncul batasan baru dari tim manufaktur, 3) arsipkan tabel keputusan final.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada proyek perancangan rangka drone ringan, daftar periksa 10 langkah mencegah tim langsung membeli serat karbon mahal sebelum mengecek apakah aluminium tipis sudah mencukupi. Latihan: langkah mana dalam daftar 10 langkah yang paling sering dilupakan insinyur pemula?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian kode keselamatan khusus industri.</p>
  <h4>Keterkaitan</h4><p>Merangkum keseluruhan isi Bab 1–18 dalam satu format praktis.</p>
  <h4>Kesalahan umum</h4><p>Melompat dari definisi kebutuhan langsung ke daftar harga pemasok.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Kinerja Ringkas Siap Pakai (Lembar Referensi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengompilasi indeks kinerja paling sering dipakai di teknik mesin beserta syarat geometri dan kemiringan garis peta log-log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengompilasi indeks kinerja paling sering dipakai di teknik mesin beserta syarat geometri dan kemiringan garis peta log-log.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi tie, beam, panel, column, shaft, pressure vessel, spring, flywheel, heatsink, dan thermal distortion.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu tabel acuan terverifikasi; rujukan Ashby (2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali geometri dan mode kegagalan komponen, 2) ambil indeks yang tepat dari lembar referensi, 3) verifikasi ulang asumsi variabel bebasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum membuat sketsa, insinyur dapat langsung memeriksa bahwa untuk panel kaku ringan digunakan E^(1/3)/ρ dengan kemiringan garis 3 pada peta E–ρ. Latihan: indeks mana yang cocok untuk memilih poros torsi ringan berbatas kekakuan? (kunci: G^(1/2)/ρ).</p>
  <h4>Batas Cakupan</h4><p>Untuk kondisi kombinasi kompleks, lakukan penurunan aljabar ulang seperti di Bab 4–6.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi cepat sepanjang karier pembaca.</p>
  <h4>Kesalahan umum</h4><p>Mengambil indeks kekuatan untuk masalah yang ternyata dikendalikan oleh lendutan elastis.</p>
  </details>
  <details>
  <summary><h3>C. Proyek Mandiri Penutup: Seleksi Satu Komponen Pilihan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menugaskan pembaca menjalankan seluruh alur Ashby dari nol sampai rekomendasi satu halaman untuk komponen nyata di sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menugaskan pembaca menjalankan seluruh alur Ashby dari nol sampai rekomendasi satu halaman untuk komponen nyata di sekitarnya.</p>
  <h4>Poin bahasan</h4><p>Panduan pengerjaan: pilih 1 komponen (mis. kaki tripod kamera, engsel lipat, tangki kompresor mini), kerjakan 4 kolom translasi, bandingkan minimal 3 kelas material, dan hitung trade-off.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria selesai: ada tabel translasi, alasan screening, perhitungan indeks Python/manual, dan rekomendasi + cadangan; rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih komponen sederhana dengan beban jelas, 2) ambil data terverifikasi dari minimal 1 buku referensi, 3) tulis memo keputusan 1 halaman lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: studi kasus kaki tripod kamera membandingkan tabung aluminium 6061-T6 vs CFRP vs magnesium menggunakan indeks balok/kolom langsing E^(1/2)/ρ dan biaya per unit. Latihan: sebutkan komponen pilihan Anda beserta satu objektif utamanya.</p>
  <h4>Batas Cakupan</h4><p>Latihan mandiri edukatif sebelum masuk ke proyek industri penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan terpadu Bab 1–18.</p>
  <h4>Kesalahan umum</h4><p>Menulis proyek akhir tanpa menyertakan angka indeks maupun kandidat cadangan.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 10: Memasukkan Keberlanjutan dan LCA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana metode Ashby di buku ini akan diperluas pada Buku 10 dengan metrik energi terkandung, jejak karbon, dan daur ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana metode Ashby di buku ini akan diperluas pada Buku 10 dengan metrik energi terkandung, jejak karbon, dan daur ulang.</p>
  <h4>Poin bahasan</h4><p>Pergeseran objektif dari sekadar min(m) dan min(C) menuju min(E_embodied) dan min(CO2) sepanjang siklus hidup produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi: Kinerja &amp; Biaya (Buku 09) → Energi &amp; Daur Ulang (Buku 10); rujukan Ashby (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan indeks eco-selection sebagai penyaring awal dampak lingkungan, 2) lanjutkan ke perhitungan audit energi siklus hidup di Buku 10, 3) seimbangkan performa teknis dan tanggung jawab lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua kandidat memiliki indeks biaya dan massa hampir sama, data energi terkandung dan kemudahan daur ulang di Buku 10 akan menjadi pemutus seri yang bertanggung jawab. Latihan: mengapa material ringan belum tentu otomatis paling ramah lingkungan?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail LCA sesuai ISO 14040/14044 dibahas pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akhir Buku 09 dengan awal Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira metode Ashby hanya mampu mengoptimasi kekuatan dan harga saja.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 11: Menerjemahkan Pemenang ke Standar &amp; MTC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan langkah lanjutan setelah kelas material pemenang ditemukan, yaitu menulis spesifikasi standar resmi dan memverifikasi sertifikat pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan langkah lanjutan setelah kelas material pemenang ditemukan, yaitu menulis spesifikasi standar resmi dan memverifikasi sertifikat pabrik.</p>
  <h4>Poin bahasan</h4><p>Rangkuman keterkaitan: kelas material Ashby (mis. 'aluminium seri 6000') → grade komersial (6061-T6 / ASTM B221) → inspeksi MTC dan heat number.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi: Pemilihan Konseptual (Buku 09) → Spesifikasi &amp; Traceability (Buku 11); rujukan Shackelford (2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kunci pemenang dari memo Ashby, 2) buka Buku 11 untuk memadankan kode AISI/JIS/EN/SNI, 3) siapkan syarat inspeksi penerimaan material di gudang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keputusan memilih baja struktural berkekuatan luluh ≥355 MPa di Buku 09 diterjemahkan di Buku 11 menjadi EN 10025-2 S355J2 dengan sertifikat EN 10204 tipe 3.1. Latihan: sebutkan dua dokumen penting yang dibahas pada Buku 11.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isi teknis verifikasi komposisi kimia MTC di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian koneksi kurikulum Buku 09 → 10 → 11.</p>
  <h4>Kesalahan umum</h4><p>Berhenti setelah memilih nama umum material tanpa menguncinya ke standar resmi pengadaan.</p>
  </details>
</details>
