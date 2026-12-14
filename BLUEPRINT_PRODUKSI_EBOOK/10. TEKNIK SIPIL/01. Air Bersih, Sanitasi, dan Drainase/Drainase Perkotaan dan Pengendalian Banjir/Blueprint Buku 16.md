<h1>Drainase Perkotaan: Konsep hingga Perencanaan</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Drainase perkotaan dari konsep siklus hidrologi kota, kerangka regulasi Permen PU No. 12/PRT/M/2014 dan SNI 2415:2016, analisis hujan dan delineasi daerah tangkapan, prinsip hidraulika saluran terbuka dan tertutup, perencanaan drainase jalan, gorong-gorong, bangunan pelengkap, tampungan sementara konvensional, hingga tata letak jaringan, kualitas limpasan awal, aspek geoteknik-struktural, serta operasi dan pemeliharaan di Indonesia. TIDAK membahas penurunan lengkap Metode Rasional lanjutan hingga HSPW (dibahas di Buku 17), pemodelan hidraulik dinamis EPA SWMM hingga InfoWorks ICM (dibahas di Buku 18), perancangan detail biopori dan sumur resapan (dibahas di Buku 19), sistem SuDS dan infrastruktur hijau perkotaan (dibahas di Buku 20), serta pengendalian rob kota pesisir dengan pompa polder dan tanggul laut (dibahas di Buku 21).</p>

<details>
<summary><h2>Bab 1: Ruang Lingkup, Sejarah, dan Sistem Drainase Perkotaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas fungsi, bentuk, hierarki, dan keterpaduan drainase; desain rinci serta pemodelan dibahas terpisah.</p>

<details>
<summary><h3>A. Definisi, fungsi utama, dan prioritas drainase perkotaan</h3></summary>

<p><strong>Catatan:</strong> Tetapkan tujuan layanan, batas daerah tangkapan, dan prioritas sebelum menghitung kapasitas saluran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menetapkan tiga fungsi layanan, membatasi tangkapan dalam hektare, dan memilih prioritas berdasarkan risiko, keselamatan, serta dampak lingkungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Drainase mengelola kelebihan air hujan dan aliran permukaan melalui jaringan alami atau buatan.</li>
<li>Prioritaskan genangan, penduduk terpapar, aset, dan fungsi fasilitas.</li>
<li><strong>Sumber:</strong> Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 1, ISBN 979-731-137-6; Butler, Digman, Makropoulos, &amp; Davies (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 1 §1.1–1.8, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Q ialah debit aliran dalam m³/s; A luas penampang aliran dalam m²; v kecepatan rata-rata dalam m/s. Daerah tangkapan mengalirkan air ke satu titik kendali. Prioritas risiko bukan pengganti kriteria desain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan dasar Q = A × v berlaku untuk aliran terukur pada penampang. Syarat: A &gt; 0 dan v ≥ 0. Langkah: 1) petakan batas tangkapan dan penerima; 2) inventarisasi genangan serta aset; 3) urutkan lokasi menurut risiko dan tetapkan tingkat layanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran dengan A = 0,40 m² dan v = 0,75 m/s mengalirkan Q = 0,40 × 0,75 = 0,30 m³/s. A positif dan debit masuk akal untuk saluran lokal kecil; hasil ini tidak membuktikan kapasitas saat puncak hujan. Latihan: hitung Q jika A = 0,55 m² dan v = 0,60 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Subbab menetapkan tujuan dan prioritas, bukan hidrograf atau dimensi final. Debit rencana: Buku 17 Metode Rasional/HSPW; pemodelan: Buku 18 SWMM/InfoWorks; tampungan dan infiltrasi: Buku 19 Biopori/Sumur Resapan serta Buku 20 SuDS; pasang: Buku 21 Rob Pesisir.</p>
<h4>Keterkaitan</h4>
<p>Definisi layanan mendasari penilaian limpasan pada Subbab B dan pemilihan jaringan pada Subbab C.</p>

</details>

<details>
<summary><h3>B. Dampak urbanisasi terhadap siklus hidrologi dan limpasan kota</h3></summary>

<p><strong>Catatan:</strong> Telusuri perubahan tutupan lahan, infiltrasi, penyimpanan, waktu konsentrasi, dan debit puncak akibat pembangunan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membandingkan volume limpasan dua kondisi lahan, menyatakan asumsi, dan mengenali data untuk analisis lanjut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permukaan kedap mengurangi infiltrasi dan intersepsi serta mempercepat aliran.</li>
<li>Pemadatan dan hilangnya ruang terbuka dapat meningkatkan debit puncak.</li>
<li><strong>Sumber:</strong> Chow, Maidment, &amp; Mays (1988), <i>Applied Hydrology</i>, Bab 1–6, ISBN 0-07-010810-2; Butler, Digman, Makropoulos, &amp; Davies (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 5 §5.1–5.4, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>P ialah kedalaman hujan dalam mm; A luas daerah dalam m²; C koefisien limpasan tanpa satuan; V perkiraan volume limpasan dalam m³. C merupakan pendekatan agregat, bukan konstanta universal untuk semua hujan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan volume: V = C × (P ÷ 1000) × A. Syarat: A ≥ 0, P ≥ 0, dan 0 ≤ C ≤ 1. Langkah: 1) klasifikasikan tutupan lahan; 2) tentukan C sesuai metode dan kondisi; 3) hitung volume dan evaluasi perubahan terhadap kondisi awal. Persamaan ini tidak menghasilkan debit puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 20.000 m², P = 40 mm, C awal = 0,30: V = 0,30 × 0,040 × 20.000 = 240 m³. Setelah pembangunan, C = 0,65: V = 0,65 × 0,040 × 20.000 = 520 m³. Kenaikan 280 m³ atau sekitar 117% menunjukkan tambahan volume, bukan debit puncak. Latihan: hitung volume untuk A = 12.000 m², P = 55 mm, C = 0,50.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini penyaringan awal, bukan analisis hujan-limpasan rinci. Debit rencana: Buku 17 Metode Rasional/HSPW; simulasi temporal: Buku 18 SWMM/InfoWorks; infiltrasi: Buku 19 Biopori/Sumur Resapan dan Buku 20 SuDS; pesisir: Buku 21 Rob Pesisir.</p>
<h4>Keterkaitan</h4>
<p>Perubahan volume limpasan menjadi masukan untuk membandingkan konfigurasi jaringan pada Subbab C.</p>

</details>

<details>
<summary><h3>C. Evolusi dan perbandingan sistem terpisah, tercampur, serta hibrida</h3></summary>

<p><strong>Catatan:</strong> Bandingkan jalur air hujan dan limbah, kapasitas, risiko luapan, serta kendala adaptasi jaringan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengklasifikasikan jaringan dan memilih konfigurasi awal berdasarkan layanan serta risiko pencemaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sistem tercampur mengalirkan hujan dan limbah dalam satu jaringan.</li>
<li>Sistem terpisah atau hibrida memerlukan pemeriksaan sambungan silang dan titik transisi.</li>
<li><strong>Sumber:</strong> Butler, Digman, Makropoulos, &amp; Davies (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 6 §6.1–6.2 dan Bab 9 §9.1–9.4, ISBN 978-1-4987-5058-5; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 2, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Qh ialah debit air hujan, Ql debit air limbah, dan Qt debit total dalam m³/s. Pada jaringan tercampur, Qt = Qh + Ql di titik gabung, dengan asumsi keduanya mengalir bersamaan. Jaringan terpisah mengarahkan aliran ke saluran berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk titik gabung, Qt = Qh + Ql; syarat Qh ≥ 0 dan Ql ≥ 0. Langkah: 1) telusuri pipa dan titik buang; 2) verifikasi fungsi melalui inspeksi serta uji sambungan; 3) bandingkan kapasitas, risiko limpasan tercemar, dan biaya peningkatan. Kapasitas jaringan tidak dapat diputuskan dari penjumlahan debit saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jaringan tercampur menerima Qh = 0,18 m³/s dan Ql = 0,04 m³/s. Qt = 0,18 + 0,04 = 0,22 m³/s. Jika kapasitas pipa 0,20 m³/s, kekurangan kapasitas 0,02 m³/s; jumlah debit positif dan satuannya konsisten. Latihan: hitung Qt bila Qh = 0,12 m³/s dan Ql = 0,035 m³/s, lalu bandingkan dengan kapasitas 0,16 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Subbab membahas klasifikasi dan pilihan sistem, bukan desain rinci saluran limbah atau pengolahan. Hujan rencana: Buku 17 Metode Rasional/HSPW; simulasi: Buku 18 SWMM/InfoWorks; pengendalian sumber: Buku 19 Biopori/Sumur Resapan dan Buku 20 SuDS; muka laut: Buku 21 Rob Pesisir.</p>
<h4>Keterkaitan</h4>
<p>Konfigurasi menentukan pembagian aliran pada jaringan mikro dan makro di Subbab D.</p>

</details>

<details>
<summary><h3>D. Hirarki jaringan drainase mikro dan makro menurut Permen PU No. 12/PRT/M/2014</h3></summary>

<p><strong>Catatan:</strong> Periksa keterhubungan mikro-makro, batas layanan, kapasitas penerima, dan kesesuaian dengan ketentuan drainase.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menelusuri aliran mikro-makro, mengenali titik kendali, dan mencatat verifikasi rencana induk serta penerima.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jaringan mikro mengumpulkan aliran lingkungan melalui permukaan dan saluran lokal.</li>
<li>Jaringan makro mengalirkan debit menuju badan air atau penerima.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <i>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</i>, Pasal 7 dan Lampiran I Kriteria Hidrolika; ISBN tidak berlaku untuk peraturan. Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 2, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Q ialah debit dalam m³/s; A luas basah dalam m²; R jari-jari hidraulis dalam m; S₀ kemiringan dasar tanpa satuan; n koefisien kekasaran Manning; v kecepatan dalam m/s. Mikro dan makro menyatakan peran jaringan, bukan ukuran baku pengganti penetapan daerah layanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemeriksaan aliran seragam, rumus Manning: Q = (1 ÷ n) × A × R<sup>2/3</sup> × √S₀. Syarat n &gt; 0, A &gt; 0, R &gt; 0, dan S₀ ≥ 0; untuk aliran gravitasi, S₀ umumnya positif. Langkah: 1) petakan lintasan mikro-makro; 2) survei dimensi dan elevasi; 3) uji kapasitas serta hambatan di hilir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran dengan n = 0,015, A = 0,30 m², R = 0,20 m, S₀ = 0,001: Q = (1 ÷ 0,015) × 0,30 × 0,20<sup>2/3</sup> × √0,001 ≈ 0,216 m³/s. Semua nilai domain positif dan hasil setara sekitar 216 L/s. Latihan: hitung Q untuk n = 0,013, A = 0,25 m², R = 0,18 m, S₀ = 0,002.</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini memeriksa aliran seragam, bukan aliran balik, kehilangan energi, atau banjir. Debit rencana: Buku 17 Metode Rasional/HSPW; simulasi jaringan: Buku 18 SWMM/InfoWorks; resapan: Buku 19 Biopori/Sumur Resapan dan Buku 20 SuDS; rob: Buku 21 Rob Pesisir.</p>
<h4>Keterkaitan</h4>
<p>Hirarki menghubungkan pilihan sistem pada Subbab C dengan tata ruang dan kapasitas penerima pada Subbab E.</p>

</details>

<details>
<summary><h3>E. Keterpaduan sistem drainase dengan tata ruang dan sistem air kota</h3></summary>

<p><strong>Catatan:</strong> Periksa koridor aliran, ruang tampung, akses pemeliharaan, air limbah, dan hubungan aman dengan badan penerima.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun pemeriksaan kawasan meliputi tangkapan, ruang biru-hijau, jalur limpasan, titik buang, dan konflik utilitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tata ruang menjaga jalur alami, sempadan, daerah rendah, dan ruang tampungan.</li>
<li>Drainase dikoordinasikan dengan air, limbah, persampahan, jalan, dan badan penerima.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <i>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</i>, Pasal 7 dan Lampiran I; ISBN tidak berlaku untuk peraturan. Butler, Digman, Makropoulos, &amp; Davies (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 6 §6.1–6.2, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>A<sub>t</sub> ialah luas tangkapan dalam m²; A<sub>r</sub> luas ruang retensi dalam m²; h kedalaman genangan atau tampungan dalam m. V ialah volume tampungan dalam m³. Keterpaduan berarti kesesuaian fungsi, lokasi, kapasitas, dan pengelolaan antarsistem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tampungan sederhana, V = A<sub>r</sub> × h. Syarat A<sub>r</sub> ≥ 0 dan h ≥ 0. Langkah: 1) tumpangtindihkan peta tata ruang, kontur, dan utilitas; 2) tentukan tampungan serta jalur limpasan aman; 3) cantumkan titik buang, tanggung jawab operasi, dan tahapan pelaksanaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ruang terbuka 1.200 m² menyediakan tampungan efektif sedalam 0,25 m. V = 1.200 × 0,25 = 300 m³. Luas dan kedalaman positif; volume hanya kapasitas geometris, belum memperhitungkan ruang bebas atau kehilangan. Latihan: hitung volume untuk ruang 850 m² dengan kedalaman efektif 0,30 m.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan kecukupan tampungan terhadap hujan rencana. Debit: Buku 17 Metode Rasional/HSPW; model: Buku 18 SWMM/InfoWorks; infiltrasi: Buku 19 Biopori/Sumur Resapan dan Buku 20 SuDS; pasang dan rob: Buku 21 Rob Pesisir.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan layanan A, limpasan B, konfigurasi C, dan jaringan bertingkat D.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Kerangka Regulasi, Rencana Induk, dan Kriteria Layanan Drainase</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum perencanaan, kelayakan, kriteria layanan, dan risiko; verifikasi tetap memerlukan data serta persetujuan setempat.</p>

<details>
<summary><h3>A. Penyusunan Rencana Induk Sistem Drainase Perkotaan 25 tahun</h3></summary>

<p><strong>Catatan:</strong> Periksa cakupan wilayah, horizon 25 tahun, skenario lahan, tahapan investasi, tata ruang, dan sistem penerima.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun rencana induk 25 tahun, menetapkan layanan, tahapan, keluaran teknis, biaya, dan kebutuhan pemeliharaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan DAS, sub-DAS, outlet, aset, dan wilayah administrasi.</li>
<li>Susun proyeksi, alternatif, tahapan, lahan, pembiayaan, dan indikator layanan.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan, Pasal 7 dan Lampiran I, edisi peraturan; ISBN tidak tersedia. Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 1–2, Yogyakarta: Penerbit Andi, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rencana induk adalah rencana menyeluruh sistem drainase perkotaan untuk horizon perencanaan yang ditetapkan. DAS ialah daerah tangkapan yang mengalir menuju outlet tertentu; Q adalah debit dalam m³/s, A luas dalam m², dan Δt selang waktu dalam tahun atau detik sesuai penggunaannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Indeks cakupan layanan = luas wilayah yang dilayani ÷ luas wilayah sasaran × 100%. Pastikan penyebut &gt; 0. Langkah: 1) inventarisasi aset dan masalah; 2) susun proyeksi dan alternatif jaringan; 3) bandingkan manfaat, biaya, risiko, serta kemampuan operasi, lalu tetapkan tahapan 0–5, 6–10, 11–15, 16–20, dan 21–25 tahun.</p>
<h4>Contoh &amp; latihan</h4>
<p>Wilayah sasaran 1.200 ha; tahap pertama melayani 360 ha. Cakupan = 360 ÷ 1.200 × 100% = 30%. Penyebut 1.200 ha &gt; 0 dan hasil tidak melebihi 100%, sehingga wajar. Latihan: hitung cakupan jika tahap kedua menambah layanan 225 ha pada wilayah sasaran 1.500 ha.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan kerangka investasi, bukan ukuran saluran; rincian metode tersedia pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Rencana induk Subbab A menjadi dasar pemeriksaan kelayakan dan desain terinci pada Subbab B.</p>

</details>

<details>
<summary><h3>B. Tahapan studi kelayakan dan perencanaan teknik terinci (DED)</h3></summary>

<p><strong>Catatan:</strong> Pastikan kebutuhan, alternatif, biaya siklus hidup, risiko lahan, dan data memadai sebelum menyetujui desain konstruksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan studi kelayakan dan DED, memverifikasi data, serta mengidentifikasi parameter sebelum menerbitkan dokumen desain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelayakan menilai kebutuhan, alternatif, manfaat, biaya, dampak, risiko, dan kesiapan.</li>
<li>DED memerlukan survei, perhitungan, gambar, spesifikasi, volume, dan koordinasi aset.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan, Lampiran I, edisi peraturan; ISBN tidak tersedia. Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, edisi pertama, Bab 3 dan Bab 6–8, New York: McGraw-Hill, ISBN 978-0-07-135471-4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Studi kelayakan membandingkan alternatif sebelum keputusan investasi; DED adalah perencanaan teknik terinci untuk pelaksanaan. Q adalah debit desain (m³/s), A luas penampang aliran (m²), v kecepatan (m/s), dan R jari-jari hidraulis (m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemeriksaan aliran, Q = A × v; syarat A &gt; 0 dan v ≥ 0. Langkah: 1) validasi survei dan kebutuhan; 2) bandingkan alternatif berdasarkan kinerja, biaya, dampak, dan risiko; 3) kunci alternatif terpilih, lalu hitung dimensi, koordinasikan utilitas, dan terbitkan gambar serta spesifikasi DED.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tahap DED mengevaluasi saluran segiempat lebar b = 1,20 m dan kedalaman rencana y = 0,80 m (A = 1,20 × 0,80 = 0,96 m²) untuk debit Q = 1,15 m³/s, sehingga v = 1,15 ÷ 0,96 = 1,20 m/s. A positif dan v berada di antara batas endapan 0,60 m/s dan batas izin beton 2,00 m/s. Latihan: hitung v jika b = 1,00 m, y = 0,75 m, dan Q = 0,90 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini merangkum gerbang keputusan, bukan pengadaan atau persetujuan lingkungan; rincian teknis tersedia pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab B mematangkan alternatif Subbab A; parameter hidrologi DED menjadi dasar periode ulang Subbab C.</p>

</details>

<details>
<summary><h3>C. Penetapan periode ulang rencana berdasarkan tipologi kota dan SNI 2415:2016</h3></summary>

<p><strong>Catatan:</strong> Tipologi dan konsekuensi kegagalan menentukan kriteria; SNI 2415:2016 mengatur perhitungan debit banjir rencana.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menetapkan periode ulang berdasarkan tipologi, luas tangkapan, risiko, dan ketentuan tanpa menganggap kejadian berjadwal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Catat skala kawasan, fungsi aset, dampak genangan, dan konsekuensi kegagalan.</li>
<li>Uji data hujan atau debit, asumsi, ketidakpastian, dan ketentuan periode ulang.</li>
<li><strong>Sumber:</strong> Badan Standardisasi Nasional (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, edisi 2016, bagian tata cara perhitungan; ISBN tidak tersedia. Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 7–8, Yogyakarta: Penerbit Andi, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Periode ulang T (tahun) adalah ukuran peluang tahunan terlampaui, bukan jadwal kejadian. Untuk peluang tahunan p = 1 ÷ T, Q<sub>T</sub> ialah debit banjir rencana (m³/s), dan n ialah panjang data tahunan (tahun).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Peluang terlampaui sekurang-kurangnya sekali dalam n tahun = 1 − (1 − 1/T)<sup>n</sup>. Syarat T ≥ 1 dan n ≥ 1. Langkah: 1) tentukan tipologi serta konsekuensi; 2) pilih T menurut kriteria sah dan dokumentasikan; 3) hitung Q<sub>T</sub> mengikuti SNI 2415:2016 dan evaluasi kecukupan data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk T = 10 tahun dan n = 20 tahun, peluang = 1 − (1 − 1/10)<sup>20</sup> = 1 − 0,9²⁰ ≈ 0,878 atau 87,8%. T dan n memenuhi domain; artinya ada peluang terlampaui dalam rentang tersebut, bukan bahwa banjir pasti datang tepat sekali tiap 10 tahun. Latihan: hitung peluang untuk T = 5 tahun selama n = 10 tahun.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menghitung peluang, bukan debit lokasi; rincian hujan, jaringan, resapan, dan pasang tersedia pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menghubungkan kriteria DED dengan debit rencana untuk mengevaluasi genangan pada Subbab D.</p>

</details>

<details>
<summary><h3>D. Kriteria batas tinggi dan lama genangan yang diizinkan di kawasan perkotaan</h3></summary>

<p><strong>Catatan:</strong> Tetapkan batas genangan terukur berdasarkan ketentuan atau keputusan pemilik, bukan asumsi seragam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca merumuskan batas tinggi dan durasi, menentukan titik ukur serta skenario, lalu membandingkan hasil dengan ambang disahkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan ambang menurut fungsi jalan, akses darurat, keselamatan, dan durasi gangguan.</li>
<li>Catat lokasi, datum, frekuensi, sumber data, dan kondisi muka air hilir.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan, Lampiran I, edisi peraturan; ISBN tidak tersedia. Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 11 §11.5, Boca Raton: CRC Press/Taylor &amp; Francis, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tinggi genangan h (m) adalah selisih elevasi muka air dengan elevasi permukaan pada titik yang dinilai; durasi t<sub>g</sub> (jam) ialah waktu saat h melampaui ambang layanan yang ditentukan. Q (m³/s) menyatakan debit dan Δt (s) interval waktu perhitungan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>h = z<sub>air</sub> − z<sub>permukaan</sub>; durasi terlampaui t<sub>g</sub> = jumlah Δt dengan h &gt; h<sub>ambang</sub>. Syarat Δt &gt; 0; gunakan datum elevasi yang sama. Langkah: 1) tetapkan ambang resmi dan titik ukur; 2) hitung atau ukur h per interval; 3) jumlahkan durasi terlampaui dan bandingkan dengan kriteria.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika z<sub>air</sub> = 12,18 m dan z<sub>permukaan</sub> = 12,00 m, maka h = 0,18 m = 18 cm. Pada data 15-menitan, tinggi melampaui ambang proyek selama 6 interval: t<sub>g</sub> = 6 × 15 = 90 menit. Interval positif dan hasil konsisten; kelulusan ditentukan oleh ambang yang telah disahkan, bukan angka contoh ini. Latihan: hitung h jika elevasi air 8,42 m dan permukaan 8,25 m.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan ambang universal atau menggantikan model dinamis; rincian teknis tersedia pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab D mengubah skenario Subbab C menjadi kinerja genangan untuk pemetaan risiko dan prioritas Subbab E.</p>

</details>

<details>
<summary><h3>E. Pemetaan zonasi risiko genangan dan prioritas penanganan kawasan</h3></summary>

<p><strong>Catatan:</strong> Bedakan bahaya, paparan, dan kerentanan; gunakan data sesuai skala untuk menetapkan prioritas terukur.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun zonasi risiko dari indikator terukur, mencatat data, mengelompokkan kawasan, dan memperbarui prioritas transparan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Petakan tinggi, durasi, frekuensi, aliran, kapasitas saluran, dan outlet.</li>
<li>Tambahkan paparan, kerentanan, sistem koordinat, resolusi, dan validasi lapangan.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 11 §11.5, Boca Raton: CRC Press/Taylor &amp; Francis, ISBN 978-1-4987-5058-5. Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan, Pasal 7 dan Lampiran I, edisi peraturan; ISBN tidak tersedia.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahaya ialah karakteristik kejadian genangan; paparan ialah manusia atau aset yang berada di lokasi terdampak; kerentanan ialah tingkat potensi dampak. R adalah skor risiko tanpa satuan, E skor paparan, V skor kerentanan, dan H skor bahaya pada skala yang dinormalisasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor indeks sederhana R = H × E × V; syarat setiap skor berada pada rentang 0 hingga 1. Langkah: 1) normalisasi indikator dan tetapkan bobot yang disetujui; 2) hitung skor setiap zona dan uji sensitivitas; 3) klasifikasikan, validasi lapangan, lalu urutkan intervensi dengan mempertimbangkan manfaat, biaya, dan kesiapan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Zona memiliki H = 0,8, E = 0,6, dan V = 0,75. R = 0,8 × 0,6 × 0,75 = 0,36. Semua skor dalam rentang 0–1 dan hasilnya juga 0–1; kategori risiko tetap memerlukan ambang klasifikasi yang disepakati. Latihan: hitung R untuk H = 0,5, E = 0,9, dan V = 0,4.</p>
<h4>Batas Cakupan</h4>
<p>Indeks ini alat penyaringan, bukan probabilitas kerugian; analisis rinci dan opsi teknis tersedia pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab E menggabungkan genangan, paparan, dan kerentanan untuk memprioritaskan penanganan serta memperbarui rencana induk.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Karakteristik Hujan Perkotaan dan Analisis Data Curah Hujan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hujan perkotaan, mutu data, hujan wilayah, dan frekuensi ekstrem untuk mendukung masukan hidrologi drainase.</p>

<details>
<summary><h3>A. Mekanisme presipitasi konvektif perkotaan dan jaringan stasiun penakar hujan</h3></summary>

<p><strong>Catatan:</strong> Periksa variasi hujan konvektif serta kemampuan jaringan penakar merekam hujan daerah tangkapan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menjelaskan hujan konvektif, menilai resolusi dan cakupan stasiun, serta menentukan kecukupan data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hujan konvektif berintensitas tinggi, singkat, dan lokal; satu penakar mungkin tidak mewakili kota.</li>
<li>Inventarisasi stasiun, interval, metadata, kekosongan spasial, dan perubahan alat sebelum memilih metode.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 4, §4.3–4.5, ISBN 978-1-4987-5058-5; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Presipitasi ialah air jatuh dari atmosfer. Curah hujan R ialah kedalaman akumulasi air (mm); intensitas i ialah kedalaman per waktu (misalnya mm/jam). Stasiun mengukur R di lokasi tertentu. A ialah luas tangkapan (km²); t ialah durasi (jam).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Intensitas rata-rata: i = ΔR ÷ Δt. Syarat Δt &gt; 0. Langkah: 1) tetapkan tangkapan dan durasi; 2) inventarisasi stasiun, interval, dan mutu; 3) bandingkan sebaran dengan batas tangkapan dan tandai keterbatasan. Jangan mengubah data harian menjadi intensitas menit tanpa informasi distribusi temporal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Penakar mencatat 18 mm dalam 30 menit. Δt = 30 ÷ 60 = 0,5 jam; i = 18 ÷ 0,5 = 36 mm/jam. Δt positif; hasil konsisten dengan 18 mm selama setengah jam, bukan sehari. Tiga stasiun di barat kota dan tangkapan di timur menunjukkan keterwakilan spasial lemah. Latihan: penakar mencatat 12 mm dalam 20 menit; hitung i dalam mm/jam.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan intensitas-durasi-frekuensi, hujan spasial, limpasan, atau kapasitas saluran.</p>
<h4>Keterkaitan</h4>
<p>Inventarisasi ini mendukung uji konsistensi seri pada Subbab B dan penilaian kelayakan data.</p>

</details>

<details>
<summary><h3>B. Uji konsistensi data curah hujan dengan metode kurva massa ganda</h3></summary>

<p><strong>Catatan:</strong> Periksa perubahan kemiringan kurva akumulasi hujan dan dokumentasikan dasar koreksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menyusun kurva massa ganda, mengenali perubahan kemiringan, dan menghitung faktor koreksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih stasiun pembanding dengan periode tumpang tindih dan lingkungan hujan sebanding.</li>
<li>Selidiki metadata sebelum koreksi; jangan otomatis mengoreksi perubahan iklim atau pola hujan nyata.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <i>Applied Hydrology</i>, Bab 7–12: Hydrologic Analysis, ISBN 0-07-010810-2; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pᵢ ialah hujan periode ke-i di stasiun sasaran (mm); Cᵢ ialah rerata hujan periode ke-i dari pembanding (mm). ΣP dan ΣC ialah akumulasi seri. m₁ dan m₂ ialah kemiringan sebelum dan sesudah perubahan; K ialah faktor koreksi tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>m = Δ(ΣP) ÷ Δ(ΣC); K = m₁ ÷ m₂; Pᵢ,koreksi = K × Pᵢ. Syarat Δ(ΣC) &gt; 0 dan m₂ &gt; 0. Langkah: 1) samakan periode dan hitung Cᵢ; 2) bentuk akumulasi dan identifikasi perubahan; 3) hitung K, koreksi periode terdampak, lalu arsipkan seri asli dan alasan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebelum perubahan, kenaikan pembanding 100 mm berpasangan dengan kenaikan sasaran 120 mm: m₁ = 120 ÷ 100 = 1,20. Sesudahnya, pembanding 100 mm berpasangan dengan sasaran 90 mm: m₂ = 90 ÷ 100 = 0,90. K = 1,20 ÷ 0,90 = 1,333. Catatan pascaperubahan 60 mm menjadi 1,333 × 60 = 80,0 mm. Penyebut positif; koreksi masuk akal hanya jika perubahan alat atau lokasi mendukungnya. Latihan: m₁ = 1,10 dan m₂ = 0,88; hitung K serta koreksi catatan 44 mm.</p>
<h4>Batas Cakupan</h4>
<p>Kurva massa ganda tidak membuktikan penyebab perubahan atau mengisi data hilang; pelengkapan dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai jaringan Subbab A; seri konsisten yang berlubang dapat dilengkapi pada Subbab C.</p>

</details>

<details>
<summary><h3>C. Pengisian data hujan yang hilang menggunakan metode rasio normal</h3></summary>

<p><strong>Catatan:</strong> Estimasikan catatan hilang dari stasiun sekitar, memeriksa normal klimatologis dan kelengkapan pembanding.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung hujan hilang dengan rasio normal serta menandai hasil sebagai estimasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Normal stasiun sasaran dan pembanding harus memakai periode acuan serta satuan sebanding.</li>
<li>Catat ketersediaan data pembanding; estimasi bukan pengukuran dan perlu evaluasi sebelum analisis ekstrem.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <i>Applied Hydrology</i>, Bab 7–12: Hydrologic Analysis, ISBN 0-07-010810-2; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pₓ ialah hujan hilang pada stasiun x (mm); Nₓ ialah normal hujan stasiun x (mm). Pᵢ dan Nᵢ ialah hujan periode terkait dan normal pembanding ke-i. k ialah jumlah pembanding; bobot rasio normal ialah Nₓ ÷ Nᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pₓ = (Nₓ ÷ k) × Σ(Pᵢ ÷ Nᵢ). Syarat k ≥ 1, Nᵢ &gt; 0 untuk semua i, dan Nₓ ≥ 0. Langkah: 1) pastikan periode normal dan satuan sama; 2) kumpulkan Pᵢ dan Nᵢ; 3) hitung dan jumlahkan rasio, kalikan Nₓ ÷ k, lalu tandai estimasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Normal sasaran Nₓ = 1.200 mm. Dua stasiun memiliki (P₁, N₁) = (40, 1.000 mm) dan (P₂, N₂) = (50, 1.250 mm). Pₓ = (1.200 ÷ 2) × [(40 ÷ 1.000) + (50 ÷ 1.250)] = 600 × (0,04 + 0,04) = 48 mm. Kedua normal positif; estimasi di antara 40 dan 50 mm. Latihan: Nₓ = 900 mm; pembanding memiliki P₁ = 30 mm, N₁ = 750 mm dan P₂ = 42 mm, N₂ = 1.050 mm. Hitung Pₓ.</p>
<h4>Batas Cakupan</h4>
<p>Metode ini tidak memeriksa alat, mengestimasi pola intrahari, atau menjamin akurasi untuk hujan konvektif lokal.</p>
<h4>Keterkaitan</h4>
<p>Gunakan seri teruji dari Subbab B; data lengkap dan estimasi bertanda menjadi masukan hujan wilayah Subbab D.</p>

</details>

<details>
<summary><h3>D. Perhitungan hujan rerata wilayah dengan metode poligon Thiessen dan isohyet</h3></summary>

<p><strong>Catatan:</strong> Periksa batas tangkapan, luas pengaruh, bobot, satuan, dan perbedaan asumsi representasi spasial.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung hujan wilayah dengan Thiessen dan isohyet serta memeriksa luas dan bobot.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Thiessen membagi wilayah menjadi poligon stasiun berbobot luas poligon terhadap luas total.</li>
<li>Isohyet memakai luas pita hujan; hasilnya bergantung pada kecukupan peta spasial.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <i>Applied Hydrology</i>, Bab 7–12: Hydrologic Analysis, ISBN 0-07-010810-2; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pᵢ ialah hujan stasiun ke-i (mm); Aᵢ ialah luas pengaruh (km²); A ialah luas total; R̄ ialah hujan rerata wilayah (mm). Untuk isohyet, Aⱼ ialah luas pita dan Rⱼ ialah hujan representatif pita (mm).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Thiessen: R̄ = Σ(AᵢPᵢ) ÷ A, dengan A = ΣAᵢ. Isohyet: R̄ = Σ(AⱼRⱼ) ÷ ΣAⱼ. Syarat A &gt; 0 dan luas setiap pita ≥ 0. Langkah: 1) tetapkan batas dan hitung luas; 2) tentukan poligon atau pita; 3) jumlahkan hasil kali hujan-luas, lalu bagi luas total. Samakan satuan luas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua poligon Thiessen memiliki luas 2 km² dan 3 km², dengan hujan 40 mm dan 60 mm. A = 2 + 3 = 5 km²; R̄ = [(2 × 40) + (3 × 60)] ÷ 5 = 260 ÷ 5 = 52 mm. Luas positif; hasil di antara 40 dan 60 mm. Latihan: tiga poligon seluas 1, 2, dan 3 km² mencatat 30, 45, dan 60 mm; hitung R̄.</p>
<h4>Batas Cakupan</h4>
<p>Hasilnya kedalaman rerata satu interval, bukan intensitas puncak atau debit; pemilihan hujan rancangan dibahas pada Subbab E.</p>
<h4>Keterkaitan</h4>
<p>Gunakan data teruji dan terlengkapi dari Subbab B dan C sebagai seri wilayah untuk analisis frekuensi.</p>

</details>

<details>
<summary><h3>E. Analisis frekuensi curah hujan ekstrem dengan distribusi Gumbel dan Log-Pearson Tipe III</h3></summary>

<p><strong>Catatan:</strong> Periksa seri maksimum tahunan berdurasi seragam, asumsi distribusi, kuantil, dan ketidakpastian ekstrapolasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kuantil Gumbel dan Log-Pearson Tipe III serta menilai keterbatasan hasil.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan maksimum tahunan berdurasi sama; jangan campur hujan harian dan 1 jam.</li>
<li>Uji kewajaran, pencilan, dan distribusi; kala ulang bukan jadwal kejadian.</li>
<li><strong>Sumber:</strong> Badan Standardisasi Nasional (2016), <i>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</i>, bagian analisis hidrologi dan hujan rancangan, ISBN tidak dicantumkan dalam daftar rujukan terverifikasi; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Xₜ ialah kuantil hujan kala ulang T tahun (mm); x̄ ialah rerata sampel; s ialah simpangan baku sampel; Kₜ ialah faktor frekuensi (dan Kₚ untuk Log-Pearson III); yₜ = −ln[−ln(1 − 1/T)] ialah variat tereduksi Gumbel. Untuk Log-Pearson III, Y = log₁₀X, dengan rerata Ȳ, simpangan baku Sᵧ, dan koefisien kemencengan Cₛ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gumbel: Xₜ = x̄ + Kₜs, dengan Kₜ = (yₜ − ȳₙ) ÷ Sₙ; ȳₙ dan Sₙ ialah konstanta tabel bergantung ukuran sampel n. Log-Pearson III: log₁₀Xₜ = Ȳ + KₚSᵧ; Kₚ diperoleh dari tabel/fungsi sesuai Cₛ dan peluang. Syarat T &gt; 1, n ≥ 2, s &gt; 0, serta syarat domain logaritma X &gt; 0. Langkah: 1) susun maksimum tahunan; 2) hitung statistik dan faktor; 3) transformasikan balik Xₜ = 10^(log₁₀Xₜ) untuk Log-Pearson III.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh Gumbel, n cukup besar: x̄ = 80 mm, s = 15 mm, T = 10 tahun, yₜ = −ln[−ln(0,9)] = 2,250. Gunakan konstanta pendekatan ȳₙ = 0,577 dan Sₙ = 1,283: Kₜ = (2,250 − 0,577) ÷ 1,283 = 1,304; X₁₀ = 80 + (1,304 × 15) = 99,6 mm. T &gt; 1 dan s positif; nilai di atas rerata wajar untuk kuantil 10 tahunan, tetapi pekerjaan resmi perlu konstanta tabel sesuai n. Latihan: x̄ = 70 mm, s = 12 mm, Kₜ = 1,20; hitung Xₜ.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengubah kuantil menjadi intensitas atau debit, maupun memilih distribusi tanpa uji data.</p>
<h4>Keterkaitan</h4>
<p>Analisis memakai seri konsisten, terlengkapi, dan mewakili wilayah dari Subbab B sampai D; kuantil menjadi masukan hujan rancangan.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Konsep Intensitas–Durasi–Frekuensi (IDF) dan Hujan Rencana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengolah hujan rencana menjadi intensitas, kurva IDF, hietograf, dan pertimbangan skala wilayah serta durasi. Mononobe mengestimasi hujan durasi pendek dari hujan harian, bukan menggantikan data hujan pendek atau ketentuan setempat; contoh bersifat ilustratif.</p>

<details>
<summary><h3>A. Konsep kurva Intensitas–Durasi–Frekuensi (IDF) dan parameter fisik hujan</h3></summary>

<p><strong>Catatan:</strong> Periksa satuan, periode ulang, durasi, dan makna fisik setiap titik kurva IDF.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membaca kurva IDF dan menentukan intensitas mm/jam untuk durasi serta periode ulang tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Intensitas membagi kedalaman hujan dengan durasi; durasi pendek dapat menghasilkan intensitas tinggi.</li>
<li>Kurva IDF harus konsisten lokasi, rekaman, metode, dan rentang durasinya.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018). <em>Urban Drainage</em>, edisi ke-4, Bab 4 §4.3–4.5. CRC Press. ISBN 978-1-4987-5058-5; Suripin (2004). <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan. Penerbit Andi. ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>i adalah intensitas hujan (mm/jam), d durasi (menit atau jam), P kedalaman hujan (mm), T periode ulang (tahun), dan p peluang terlampaui tahunan (tak berdimensi). Jika asumsi stasioner berlaku, T = 1 ÷ p. Volume pada luas A (m²) adalah V = P × A setelah P dikonversi ke meter; debit Q bersatuan m³/s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Intensitas rata-rata i = P ÷ d, dengan satuan waktu konsisten dan d &gt; 0. Untuk setiap T, susun pasangan (d, i), lalu plot d mendatar dan i tegak. Langkah: 1) tetapkan lokasi dan T; 2) pilih data hujan berdurasi memadai; 3) hitung intensitas tiap durasi dan periksa tren menurun saat durasi bertambah. Untuk kurva empiris i = a ÷ (d + b)ⁿ, kalibrasikan a, b, n dan pastikan d + b &gt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hujan 24 mm selama 30 menit memberi i = 24 mm ÷ 0,5 jam = 48 mm/jam = 0,8 mm/menit. Durasi positif; nilai ini rata-rata 30 menit, bukan intensitas sesaat. Latihan: hujan 36 mm selama 45 menit; hitung intensitas rata-rata dalam mm/jam.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pembacaan dan satuan IDF, bukan pemodelan debit puncak; aplikasi metode rasional/HSPW, simulasi, infiltrasi, tampungan, dan rob dibahas di Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab A mengenalkan konsep IDF; Subbab B membentuknya dari hujan harian, sedangkan Subbab C menyusun pola waktunya.</p>

</details>

<details>
<summary><h3>B. Penurunan kurva IDF dari data hujan harian menggunakan rumus Mononobe</h3></summary>

<p><strong>Catatan:</strong> Periksa kedalaman hujan harian rencana, satuan durasi, dan batas estimasi Mononobe.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengubah hujan harian rencana menjadi intensitas beberapa durasi positif dan menyajikan kurva IDF awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>R24 adalah hujan maksimum harian rencana (mm) untuk lokasi dan periode ulang tertentu.</li>
<li>Mononobe mengestimasi intensitas durasi pendek, bukan mengukur langsung hujan subharian.</li>
<li><strong>Sumber:</strong> Suripin (2004). <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 7: Analisis Statistik dan Analisis Intensitas Hujan. Penerbit Andi. ISBN 979-731-137-6; Akan, A. O., &amp; Houghtalen, R. J. (2003). <em>Urban Hydrology, Hydraulics, and Stormwater Quality: Engineering Applications and Computer Modeling</em>, Bab 2 §2.1–2.2. John Wiley &amp; Sons. ISBN 978-0-471-43158-9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>R24 adalah kedalaman hujan 24 jam (mm); t durasi (jam); i intensitas (mm/jam). Bentuk Mononobe ini berlaku untuk 0 &lt; t &le; 24 jam dan mengestimasi intensitas rata-rata, bukan pola temporal lengkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus Mononobe: i = (R24 ÷ 24) × (24 ÷ t)^(2/3). Kedalaman selama t adalah Pₜ = i × t. Langkah: 1) tentukan R24 untuk T terpilih; 2) ubah menit ke jam dan pastikan t &gt; 0; 3) hitung i tiap durasi dan periksa intensitas menurun saat t bertambah. Pangkat 2/3 diterapkan pada rasio tak berdimensi 24 ÷ t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan R24 = 120 mm dan t = 2 jam. i = (120 ÷ 24) × (24 ÷ 2)^(2/3) = 5 × 12^(2/3) ≈ 26,2 mm/jam. Kedalaman dua jam Pₜ = 26,2 × 2 ≈ 52,4 mm, kurang dari R24; durasi memenuhi domain. Latihan: gunakan R24 = 90 mm untuk menghitung i pada t = 1 jam dan 3 jam, lalu bandingkan.</p>
<h4>Batas Cakupan</h4>
<p>Mononobe mengestimasi IDF dari data harian; analisis frekuensi, kualitas data, dan kriteria resmi mengikuti pedoman proyek, sedangkan pemodelan terkait Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan IDF; Subbab ini menghitung intensitas dari R24 untuk masukan hietograf Subbab C.</p>

</details>

<details>
<summary><h3>C. Penyusunan hietograf hujan rencana dan pola distribusi temporal hujan</h3></summary>

<p><strong>Catatan:</strong> Periksa kedalaman total, interval waktu, dan penempatan blok agar hietograf dapat ditelusuri.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun hietograf diskret, menjaga total kedalaman, dan menyatakan pola distribusinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hietograf menampilkan intensitas atau kedalaman hujan per interval; interval memengaruhi masukan model.</li>
<li>Metode blok bergantian menempatkan blok terbesar dekat puncak waktu yang ditetapkan.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018). <em>Urban Drainage</em>, edisi ke-4, Bab 4 §4.3–4.5. CRC Press. ISBN 978-1-4987-5058-5; Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988). <em>Applied Hydrology</em>, edisi pertama, Bab 13–15: Hydrologic Design. McGraw-Hill. ISBN 0-07-010810-2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Δt adalah interval waktu (jam), Pₖ kedalaman interval ke-k (mm), iₖ = Pₖ ÷ Δt intensitas interval (mm/jam), dan Ptotal = ΣPₖ. Waktu badai D = N × Δt, dengan N jumlah interval bilangan bulat positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari kedalaman kumulatif F(t), kedalaman interval Pₖ = F(tₖ) − F(tₖ₋₁), dengan tₖ &gt; tₖ₋₁. Langkah: 1) tentukan D, Δt, dan Ptotal; 2) hitung tiap blok dari kurva kumulatif atau pola terpilih; 3) susun blok menurut aturan dan verifikasi ΣPₖ = Ptotal serta iₖ = Pₖ ÷ Δt. Pₖ tidak boleh negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk badai 1 jam dengan Δt = 15 menit, tetapkan kedalaman ilustratif 5, 15, 30, dan 10 mm; total 60 mm. Susunan puncak interval kedua: 5, 30, 15, 10 mm. Intensitasnya 20, 120, 60, 40 mm/jam karena Δt = 0,25 jam. Jumlah tetap 60 mm dan semua kedalaman tidak negatif. Latihan: susun blok 4, 12, 20, 8 mm dengan blok terbesar pada interval ketiga; hitung intensitas tiap interval 15 menit.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menunjukkan aritmetika, bukan distribusi baku; analisis dampak terhadap debit, sistem, tampungan, infiltrasi, dan rob terkait Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menyediakan intensitas rencana; Subbab ini mengatur sebaran waktunya, lalu Subbab D mempertimbangkan luas tangkapan.</p>

</details>

<details>
<summary><h3>D. Faktor reduksi luas wilayah (Area Reduction Factor) untuk daerah tangkapan kota</h3></summary>

<p><strong>Catatan:</strong> Pastikan reduksi luas bersumber relevan, diterapkan tepat, dan tidak menggandakan koreksi metode lain.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung hujan areal dari hujan titik menggunakan faktor reduksi dan mengenali batas validitasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hujan titik dan areal berbeda karena cakupan badai tidak seragam.</li>
<li>ARF bergantung pada luas dan durasi, bukan faktor universal.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988). <em>Applied Hydrology</em>, edisi pertama, Bab 7–12: Hydrologic Analysis. McGraw-Hill. ISBN 0-07-010810-2; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018). <em>Urban Drainage</em>, edisi ke-4, Bab 4 §4.3–4.5. CRC Press. ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ARF adalah faktor tak berdimensi, lazimnya 0 &lt; ARF &le; 1 bila hujan areal tidak melebihi hujan titik pembanding. Pₐ adalah hujan areal (mm), Pₚ hujan titik (mm), dan A luas tangkapan (m² atau km²); ARF bergantung pada A dan durasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pₐ = ARF × Pₚ. Langkah: 1) tentukan luas tangkapan dan durasi; 2) pilih ARF dari sumber sesuai skala dan kondisi; 3) kalikan hujan titik dan catat koreksi areal metode lanjutan. Syarat pemeriksaan: 0 &lt; ARF &le; 1 dan Pₚ &ge; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Pₚ = 60 mm dan ARF ilustratif 0,90, Pₐ = 0,90 × 60 = 54 mm. Syarat faktor terpenuhi; reduksi 6 mm atau 10% konsisten dengan ARF di bawah satu. Angka 0,90 bukan rekomendasi kota tanpa rujukan. Latihan: Pₚ = 75 mm dan ARF proyek 0,84; hitung Pₐ dan selisihnya dari hujan titik.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas koreksi hujan areal, bukan ARF resmi semua kota; analisis limpasan, model, infiltrasi, tampungan, dan rob terkait Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab C membentuk distribusi waktu; faktor areal dapat diterapkan pada kedalaman konsisten dengan urutan terdokumentasi, sebelum Subbab E memilih durasi uji.</p>

</details>

<details>
<summary><h3>E. Pemilihan durasi hujan kritis pada tahap praperencanaan drainase</h3></summary>

<p><strong>Catatan:</strong> Pertimbangkan waktu respons tangkapan dan sistem; uji durasi terpilih sebagai kandidat, bukan angka otomatis.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memilih rentang durasi kandidat, membandingkan intensitas dan debit, serta mendokumentasikan durasi uji lanjutan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Durasi sekitar waktu konsentrasi sering diperiksa, tetapi belum tentu mengendalikan sistem bertampungan atau aliran balik.</li>
<li>Uji beberapa durasi pada kurva IDF dan kondisi batas sama untuk mengenali respons puncak.</li>
<li><strong>Sumber:</strong> Suripin (2004). <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 8: Analisis Hidrograf. Penerbit Andi. ISBN 979-731-137-6; Akan, A. O., &amp; Houghtalen, R. J. (2003). <em>Urban Hydrology, Hydraulics, and Stormwater Quality: Engineering Applications and Computer Modeling</em>, Bab 2 §2.1–2.2. John Wiley &amp; Sons. ISBN 978-0-471-43158-9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>tᶜ adalah waktu konsentrasi (jam), tᵣ durasi hujan uji (jam), i(tᵣ) intensitas IDF (mm/jam), A luas tangkapan (km²), C koefisien limpasan tak berdimensi, dan Q debit estimasi (m³/s). Durasi kritis menghasilkan respons desain terbesar di antara skenario yang diuji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Saringan awal metode rasional: Q = 0,00278 × C × i × A, untuk i dalam mm/jam dan A dalam km². Langkah: 1) perkirakan tᶜ; 2) pilih durasi di bawah, sekitar, dan di atas tᶜ; 3) hitung Q tiap durasi dengan C dan A tetap, lalu pilih kandidat maksimum untuk pemeriksaan model. Syarat: A &gt; 0, i &ge; 0, dan 0 &le; C &le; 1. Rumus ini bukan pengganti routing hidrograf.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil A = 0,50 km², C = 0,60, dan tᶜ = 0,50 jam. Untuk durasi 0,50 jam dan i = 50 mm/jam, Q = 0,00278 × 0,60 × 50 × 0,50 = 0,0417 m³/s. Untuk durasi 1 jam dan i = 35 mm/jam, Q = 0,0292 m³/s. Nilai durasi pertama lebih besar pada saringan berasumsi tetap; domain terpenuhi. Latihan: hitung Q untuk A = 0,80 km², C = 0,55, dan i = 42 mm/jam.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan kapasitas saluran atau durasi final; debit, simulasi, resapan, tampungan, dan rob diteruskan ke Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D menyediakan IDF, estimasi Mononobe, pola waktu, dan pertimbangan luas; Subbab ini memilih durasi kandidat untuk pengujian lanjutan.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Delineasi Daerah Tangkapan Air (DTA) dan Karakteristik Lahan Kota</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batas DTA, karakter permukaan, geometri aliran, kehilangan awal, dan infiltrasi untuk analisis hidrologi.</p>

<details>
<summary><h3>A. Penentuan batas Daerah Tangkapan Air (DTA) dari peta kontur dan kemiringan jalan</h3></summary>

<p><strong>Catatan:</strong> Periksa titik keluaran, arah aliran dari kontur, serta jalan, tanggul, dan saluran yang mengubah aliran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Petakan poligon DTA menuju satu titik kendali, hitung luasnya, dan tandai batas yang perlu diverifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan keluaran, datum elevasi, skala, dan resolusi peta.</li>
<li>Periksa kontur, kemiringan jalan, gorong-gorong, tanggul, dan saluran.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 5 §5.1–5.4, ISBN 978-1-4987-5058-5; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 5, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DTA ialah wilayah yang limpasan permukaannya menuju satu keluaran. Elevasi z dalam m; luas A dalam m² atau ha; kemiringan i ialah perubahan elevasi dibagi jarak horizontal, dalam m/m atau persen. Batas mengikuti punggung topografi, kecuali jaringan buatan menunjukkan lintasan berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kemiringan ruas i = Δz ÷ L, dengan L &gt; 0. Langkah: 1) tandai keluaran dan kontur; 2) tarik garis punggung tegak lurus kontur ke hulu, koreksi menurut jalan dan saluran; 3) tutup poligon, hitung A, verifikasi titik rendah dan gorong-gorong. Jika Δz = 0, i = 0, bukan arah aliran yang pasti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua kontur berjarak vertikal 1,0 m dan horizontal 50 m memberi i = 1,0 ÷ 50 = 0,020 m/m = 2%. Jalan berkelerengan memanjang 3% menuju inlet dapat memindahkan batas. Nilai 2% memenuhi L &gt; 0 dan masuk akal untuk lahan landai. Latihan: dua kontur berselisih 0,8 m dengan jarak 32 m; hitung i dalam persen.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan batas DTA; debit, jaringan, fasilitas resapan, SuDS, dan pasang dibahas di Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Batas DTA menjadi kerangka pemetaan TIA dan DCIA pada Subbab B serta pengukuran pada Subbab C.</p>

</details>

<details>
<summary><h3>B. Klasifikasi permukaan kedap air total (TIA) dan tersambung langsung (DCIA)</h3></summary>

<p><strong>Catatan:</strong> Bedakan seluruh tutupan kedap dari bagian yang tersambung hidraulis langsung ke saluran atau keluaran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung luas dan persentase TIA serta DCIA dalam DTA, dengan asumsi konektivitas yang dapat diperiksa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Petakan atap, jalan, trotoar, pelataran beton, dan permukaan kedap lain.</li>
<li>Telusuri jalur limpasan menuju inlet, talang, saluran, atau tanah bervegetasi.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 5 §5.1–5.4, ISBN 978-1-4987-5058-5; Suripin (2004), <i>Sistem Drainase Perkotaan yang Berkelanjutan</i>, edisi ke-1, Bab 5, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>TIA ialah luas total permukaan kedap dalam DTA; DCIA ialah bagian TIA yang terhubung langsung ke drainase tanpa melewati permukaan pervious bermakna. A<sub>DTA</sub>, A<sub>TIA</sub>, dan A<sub>DCIA</sub> dalam m² atau ha; f<sub>TIA</sub> dan f<sub>DCIA</sub> ialah fraksi tanpa satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>f<sub>TIA</sub> = A<sub>TIA</sub> ÷ A<sub>DTA</sub>; f<sub>DCIA</sub> = A<sub>DCIA</sub> ÷ A<sub>DTA</sub>. Syarat: A<sub>DTA</sub> &gt; 0 dan 0 &le; A<sub>DCIA</sub> &le; A<sub>TIA</sub> &le; A<sub>DTA</sub>. Langkah: 1) klasifikasikan poligon; 2) telusuri dan tandai sambungan; 3) jumlahkan luas, hitung fraksi, dan catat kelas serta tanggal citra.</p>
<h4>Contoh &amp; latihan</h4>
<p>DTA 2,0 ha memiliki atap 0,35 ha dan jalan kedap 0,25 ha, sehingga A<sub>TIA</sub> = 0,60 ha. Survei menemukan 0,45 ha tersambung langsung; f<sub>TIA</sub> = 0,60 ÷ 2,0 = 0,30 atau 30%, sedangkan f<sub>DCIA</sub> = 0,45 ÷ 2,0 = 0,225 atau 22,5%. Syarat luas terpenuhi dan DCIA lebih kecil daripada TIA. Latihan: DTA 1,5 ha, TIA 0,42 ha, dan DCIA 0,31 ha; hitung kedua fraksi.</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi ini bukan perhitungan debit atau desain; metode debit, pemodelan, fasilitas, SuDS, dan pasang dibahas di Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan penyebut fraksi; pemetaan permukaan menyediakan kelas area untuk pengukuran geometris Subbab C.</p>

</details>

<details>
<summary><h3>C. Pengukuran luas tangkapan, panjang lintasan aliran, dan kemiringan lahan rata-rata</h3></summary>

<p><strong>Catatan:</strong> Gunakan datum dan skala konsisten untuk luas, lintasan aliran, serta beda elevasi; catat metode pengukuran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung A dalam ha, L dalam m, dan S dalam m/m bagi setiap sub-DTA dengan satu keluaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hitung luas poligon tertutup pada proyeksi peta metrik.</li>
<li>Ukur lintasan hidraulis representatif menuju keluaran, termasuk saluran dan ruas jalan.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <i>Applied Hydrology</i>, Bab 1–6, ISBN 0-07-010810-2; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 5 §5.1–5.4, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>A ialah luas tangkapan; L ialah lintasan aliran terpanjang atau lintasan representatif yang dinyatakan; z<sub>h</sub> dan z<sub>o</sub> ialah elevasi hulu dan keluaran; S ialah kemiringan rata-rata tanpa satuan. Q ialah debit dalam m³/s, tetapi belum dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>S = (z<sub>h</sub> − z<sub>o</sub>) ÷ L, dengan L &gt; 0 dan z<sub>h</sub> &ge; z<sub>o</sub> untuk lintasan menurun. Langkah: 1) ukur A pada proyeksi metrik; 2) telusuri lintasan utama dan ukur L; 3) ambil elevasi ujung lintasan, hitung S, catat sumber elevasi dan resolusi. Jika lintasan naik-turun, gunakan profil dan segmen; beda elevasi bersih bukan seluruh profil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poligon memiliki A = 12.000 m² = 1,20 ha. Lintasan sepanjang 600 m memiliki elevasi hulu 18,0 m dan keluaran 6,0 m. S = (18,0 − 6,0) ÷ 600 = 0,020 m/m = 2%. L &gt; 0 dan elevasi hulu lebih tinggi; hasil konsisten. Ini kemiringan rata-rata, bukan tiap ruas. Latihan: A = 0,85 ha, L = 420 m, z<sub>h</sub> = 14,6 m, z<sub>o</sub> = 8,3 m; hitung S.</p>
<h4>Batas Cakupan</h4>
<p>Parameter geometris menjadi masukan hidrologi, bukan kapasitas saluran; debit, simulasi, fasilitas, SuDS, dan pasang dibahas di Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Pengukuran memakai batas DTA Subbab A dan kelas permukaan Subbab B; geometri memberi konteks bagi kehilangan awal Subbab D.</p>

</details>

<details>
<summary><h3>D. Perhitungan kehilangan awal berupa intersepsi vegetasi dan tampungan cekungan</h3></summary>

<p><strong>Catatan:</strong> Kehilangan awal mencakup air tertahan pada tajuk dan cekungan mikro; nyatakan asumsi kondisi vegetasi, permukaan, dan kejenuhan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung volume kehilangan awal dan kedalaman ekuivalen per kejadian hujan, terpisah menurut komponen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Intersepsi tajuk menahan hujan sementara; air dapat menguap atau menetes kemudian.</li>
<li>Tampungan cekungan mengisi depresi sebelum limpasan keluar; nilainya bergantung kerataan dan kondisi awal.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <i>Applied Hydrology</i>, Bab 1–6, ISBN 0-07-010810-2; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 5 §5.1–5.4, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>P<sub>I</sub> ialah kedalaman intersepsi, P<sub>D</sub> tampungan cekungan, dan P<sub>0</sub> kehilangan awal total, semuanya dalam mm per kejadian. V<sub>0</sub> ialah volume dalam m³; A ialah luas dalam m². Kehilangan awal berbeda dari infiltrasi kumulatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>P<sub>0</sub> = P<sub>I</sub> + P<sub>D</sub>; V<sub>0</sub> = (P<sub>0</sub> ÷ 1000) × A. Syarat: A &gt; 0 dan P<sub>I</sub>, P<sub>D</sub> &ge; 0. Langkah: 1) tentukan kelas permukaan dan kondisi awal; 2) tetapkan kedalaman tiap komponen dari pengukuran atau asumsi terdokumentasi; 3) hitung volume, tanpa mengurangkan kehilangan melebihi hujan tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Taman 1.200 m², dengan intersepsi 0,8 mm dan cekungan 1,2 mm, memberi P<sub>0</sub> = 2,0 mm. V<sub>0</sub> = (2,0 ÷ 1000) × 1.200 = 2,4 m³. Jika hujan hanya 1,5 mm, kehilangan aktual maksimum 1,5 mm atau 1,8 m³ pada luas seragam. Kedalaman dan luas positif; 2,0 mm ialah kapasitas asumsi, bukan selalu kehilangan aktual. Latihan: atap 900 m² memiliki tampungan awal 0,6 mm; hitung volumenya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi intersepsi dan tampungan awal; infiltrasi, debit, pemodelan, fasilitas resapan, SuDS, dan pasang dibahas di Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Luas dan kelas Subbab B serta geometri Subbab C mendasari pembobotan kehilangan; Subbab E membahas infiltrasi tanah.</p>

</details>

<details>
<summary><h3>E. Konsep dasar laju infiltrasi tanah perkotaan dan pengaruh pemadatan lahan</h3></summary>

<p><strong>Catatan:</strong> Nilai infiltrasi lapangan harus mewakili lokasi serta mencatat kelembapan, tekstur, tutupan, pemadatan, dan metode uji.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung infiltrasi potensial selama durasi tertentu, nilai asumsi laju konstan, dan kenali indikasi pemadatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Laju infiltrasi dapat berubah terhadap waktu dan kadar air awal.</li>
<li>Pemadatan mengurangi pori dan dapat menurunkan infiltrasi pada tanah terbuka.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <i>Applied Hydrology</i>, Bab 1–6, ISBN 0-07-010810-2; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <i>Urban Drainage</i>, edisi ke-4, Bab 5 §5.1–5.4, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>f ialah laju infiltrasi dalam mm/jam; F ialah kedalaman kumulatif dalam mm; t ialah durasi dalam jam. Untuk tanah homogen dan laju konstan, f terukur merupakan pendekatan setempat, bukan sifat seluruh DTA. n pada rumus Manning ialah koefisien kekasaran, bukan porositas tanah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan pendekatan laju konstan, F = f × t. Jika hujan tersedia P dalam mm, infiltrasi aktual tidak melebihi P, sehingga F aktual &le; P. Syarat: f &ge; 0 dan t &ge; 0. Langkah: 1) catat tanah, pemadatan, kelembapan, dan metode uji; 2) ukur f di beberapa titik; 3) gunakan nilai representatif secara konservatif dan batasi oleh air tersedia. Jangan gunakan rumus konstan bila laju berubah nyata tanpa model waktu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji tanah taman padat menunjukkan f = 6 mm/jam selama 2 jam. F potensial = 6 × 2 = 12 mm. Jika hujan tersedia 9 mm, infiltrasi aktual maksimum 9 mm, bukan 12 mm. Satuan konsisten dan f, t nonnegatif; laju konstan hanya asumsi ilustrasi. Latihan: f = 4,5 mm/jam selama 90 menit dengan hujan 10 mm; hitung F potensial dan batas infiltrasi aktual.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini bukan uji kelayakan atau desain resapan; debit, pemodelan, fasilitas, SuDS, dan pasang dibahas di Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab D memisahkan kehilangan awal dari infiltrasi tanah; hasil uji melengkapi karakteristik lahan Subbab B dan C.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Konsep Pembentukan Limpasan Permukaan dan Waktu Konsentrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelusuri limpasan, waktu tempuh, dan koefisien komposit; rumus empiris mengikuti batas kondisi serta satuan.</p>

<details>
<summary><h3>A. Mekanisme aliran permukaan (overland flow) dan aliran dangkal terpusat</h3></summary>

<p><strong>Catatan:</strong> Telusuri perubahan limpasan dan catat jalur serta kondisi permukaan agar waktu tempuh tidak diasumsikan seragam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Identifikasi jalur limpasan dan bagi lintasan menjadi segmen lembaran serta aliran dangkal terpusat sebelum menetapkan waktu masuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Limpasan terbentuk setelah infiltrasi dan simpanan permukaan terlampaui; kemiringan, kekasaran, dan hambatan memengaruhi aliran.</li>
<li>Aliran lembaran menyebar; aliran terpusat mengikuti alur, sambungan perkerasan, atau tepi jalan.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 5, §5.1–5.4, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 5, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Limpasan permukaan ialah bagian hujan yang mengalir di lahan. L: panjang lintasan (m); S₀: kemiringan dasar (m/m); n: koefisien kekasaran Manning; v: kecepatan rata-rata (m/s); t: waktu tempuh (s atau menit); A: luas tangkapan (m²); Q: debit (m³/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika v terukur atau dimodelkan, t = L ÷ v. Syarat: L ≥ 0, v &gt; 0. Langkah: 1. Petakan lintasan terjauh ke saluran. 2. Pisahkan perubahan bentuk atau kekasaran. 3. Catat L, S₀, dan permukaan tiap segmen; bedakan aliran lembaran dan terpusat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lintasan halaman L = 18 m, v = 0,06 m/s. t = 18 ÷ 0,06 = 300 s = 5 menit. L positif dan v &gt; 0; durasi masuk akal untuk lintasan pendek, tetapi periksa kecepatan saat hujan rencana. Latihan: lintasan beraspal 24 m, v = 0,12 m/s; hitung waktu tempuh dalam menit.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengklasifikasikan lintasan, bukan debit banjir atau kapasitas saluran; pembebanan, pemodelan, resapan, SuDS, dan rob dibahas terpisah.</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi lintasan menjadi masukan waktu masuk Subbab B dan pembagian segmen waktu alir Subbab C.</p>

</details>

<details>
<summary><h3>B. Penentuan waktu masuk (inlet time) dari atap, halaman, dan badan jalan</h3></summary>

<p><strong>Catatan:</strong> Telusuri waktu dari titik limpasan terjauh hingga inlet melalui jalur nyata, termasuk talang, pipa, dan tepi jalan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung estimasi waktu masuk dalam menit untuk atap, halaman, dan jalan dengan menjumlahkan waktu segmen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atap: periksa talang, pipa tegak, dan pelepasan; waktu talang berbeda dari waktu aliran atap.</li>
<li>Halaman dan jalan: identifikasi permukaan, kemiringan, panjang, inlet, serta perubahan jalur akibat sumbatan.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 5, §5.1–5.9, ISBN 978-0-07-135471-4; Badan Standardisasi Nasional (1994), <em>SNI 03-3424-1994 Tata Cara Perencanaan Drainase Permukaan Jalan</em>, bagian perencanaan drainase permukaan jalan, tanpa ISBN.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Waktu masuk tᵢ ialah waktu dari titik terjauh bidang permukaan ke inlet (menit). Lᵢ: panjang segmen (m); vᵢ: kecepatan (m/s); tᵢ = Σ(Lᵢ ÷ vᵢ) ÷ 60 bila L dalam m dan v dalam m/s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Per segmen, tᵢⱼ = Lᵢⱼ ÷ vᵢⱼ; waktu total = Σtᵢⱼ. Syarat: Lᵢⱼ ≥ 0, vᵢⱼ &gt; 0. Langkah: 1. Tentukan titik terjauh dan inlet. 2. Ukur serta kelompokkan lintasan menurut permukaan atau saluran. 3. Tetapkan kecepatan yang dapat dipertanggungjawabkan, hitung tiap segmen, lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Atap menuju talang: 12 m pada v = 0,20 m/s, lalu 8 m pada v = 0,40 m/s. tᵢ = (12 ÷ 0,20 + 8 ÷ 0,40) ÷ 60 = (60 + 20) ÷ 60 = 1,33 menit. Panjang dan kecepatan positif; nilai singkat sesuai lintasan dekat. Latihan: halaman 30 m pada v = 0,10 m/s; hitung waktu masuk.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan berhenti di inlet, tanpa kapasitas, genangan, atau debit puncak; pembebanan, pemodelan, resapan, SuDS, dan rob dirujuk terpisah.</p>
<h4>Keterkaitan</h4>
<p>Subbab A mengklasifikasikan lintasan; waktu masuk ini melengkapi waktu alir saluran Subbab C.</p>

</details>

<details>
<summary><h3>C. Penentuan waktu alir dalam saluran (channel flow time) hingga titik tinjau</h3></summary>

<p><strong>Catatan:</strong> Tentukan waktu dari inlet atau simpul hulu ke titik tinjau dengan memperhitungkan perubahan ruas dan pertemuan cabang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung waktu alir kumulatif (menit) pada beberapa ruas dan identifikasi lintasan pengendali menuju titik tinjau.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Waktu ruas dihitung dari panjang dibagi kecepatan rata-rata sesuai kondisi hidraulika.</li>
<li>Pada jaringan bercabang, pilih lintasan hulu terlama; jangan menjumlahkan waktu semua cabang.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, prinsip aliran seragam dan aliran berubah, ISBN 978-0-07-085906-7; Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, kriteria hidraulika, tanpa ISBN.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Channel flow time t꜀ₕ: waktu saluran (s atau menit); L: panjang ruas (m); v: kecepatan rata-rata (m/s); Q: debit (m³/s); A: luas penampang basah (m²); R: jari-jari hidraulik (m); n: koefisien Manning; S₀: kemiringan dasar (m/m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>t꜀ₕ = Σ(Lⱼ ÷ vⱼ) ÷ 60 menit. Aliran seragam: v = (1 ÷ n) × R^(2/3) × √S₀. Syarat: Lⱼ ≥ 0, vⱼ &gt; 0, n &gt; 0, R ≥ 0, S₀ ≥ 0; Manning memerlukan R &gt; 0 dan aliran sesuai asumsi. Langkah: 1. Tetapkan ruas ke titik tinjau. 2. Hitung hidraulika untuk memperoleh v tiap ruas. 3. Jumlahkan waktu tiap lintasan dan pilih lintasan hulu terlama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua ruas: L₁ = 120 m, v₁ = 0,60 m/s; L₂ = 180 m, v₂ = 0,90 m/s. t꜀ₕ = (120 ÷ 0,60 + 180 ÷ 0,90) ÷ 60 = (200 + 200) ÷ 60 = 6,67 menit. Semua v positif; lintasan setara 300 m dengan dua waktu ruas. Latihan: ruas 240 m, v = 0,80 m/s; hitung waktu alir.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menghitung waktu tempuh, bukan kapasitas, profil muka air, atau aliran tak tunak; hidraulika rinci dirujuk ke pemodelan jaringan.</p>
<h4>Keterkaitan</h4>
<p>Jumlahkan waktu masuk Subbab B dan waktu ruas ini pada Subbab D untuk memperoleh waktu konsentrasi.</p>

</details>

<details>
<summary><h3>D. Perhitungan waktu konsentrasi (tc) dengan rumus Kirpich dan Kerby beserta syaratnya</h3></summary>

<p><strong>Catatan:</strong> Periksa definisi panjang, kemiringan, kesesuaian daerah tangkapan, serta satuan; rumus empiris bukan nilai universal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung tc dalam menit, periksa domain dan satuan, serta bandingkan rumus empiris dengan jumlah waktu lintasan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kirpich lazim untuk daerah kecil dan curam, bukan otomatis kawasan perkotaan kompleks atau datar.</li>
<li>Kerby memakai panjang lintasan dan retardasi permukaan; ikuti rentang rujukan teknis.</li>
<li><strong>Sumber:</strong> Chow, V. T., Maidment, D. R., &amp; Mays, L. W. (1988), <em>Applied Hydrology</em>, Bab 7–12, ISBN 0-07-010810-2; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 5 dan Bab 8, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>tc: waktu konsentrasi (menit); L: lintasan hidraulik terjauh (m); H: beda elevasi (m); S = H ÷ L: kemiringan tak berdimensi; nₖ: indeks kekasaran Kerby. Jangan samakan nₖ dengan koefisien Manning tanpa rujukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kirpich SI: tc = 0,0195 × L^0,77 × S^−0,385, L dalam m dan tc dalam menit, untuk daerah kecil-curam sesuai kalibrasi asal. Kerby-Hathaway: tc = 1,44 × (L × nₖ ÷ √S)^0,467 menit; satuan dan rentang nₖ mengikuti pedoman. Syarat kedua rumus: L &gt; 0, S &gt; 0, √S ≥ 0; pangkat negatif memerlukan S &gt; 0. Langkah: 1. Ukur L dan H, hitung S. 2. Pilih rumus sesuai kondisi. 3. Hitung tc dan bandingkan dengan jumlah waktu segmen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lintasan curam: L = 300 m, H = 6 m, sehingga S = 6 ÷ 300 = 0,020. Kirpich: tc = 0,0195 × 300^0,77 × 0,020^−0,385 ≈ 7,1 menit. L dan S positif; bandingkan hasil dengan waktu terukur dan kondisi nyata. Latihan: L = 500 m, H = 5 m; hitung tc Kirpich dan nyatakan apakah syarat S terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan hujan, debit puncak, atau kapasitas; pembebanan dan pemodelan jaringan memerlukan analisis tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Waktu segmen Subbab B dan C menjadi pembanding; tc terpilih mendasari pembebanan awal Subbab E.</p>

</details>

<details>
<summary><h3>E. Konsep koefisien pengaliran komposit untuk pembebanan awal jaringan drainase</h3></summary>

<p><strong>Catatan:</strong> Pasangkan setiap koefisien dengan luasnya, hindari tumpang tindih, dan gunakan nilai komposit pada skala sesuai.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung koefisien pengaliran komposit tanpa satuan untuk pembebanan awal area dengan beberapa jenis permukaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koefisien C memperkirakan proporsi limpasan efektif; nilai dipengaruhi permukaan, kondisi, dan asumsi.</li>
<li>Gabungkan area dengan rata-rata berbobot luas; jangan merata-ratakan C tanpa bobot.</li>
<li><strong>Sumber:</strong> Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 5, ISBN 979-731-137-6; Akan, A. O., &amp; Houghtalen, R. J. (2003), <em>Urban Hydrology, Hydraulics, and Stormwater Quality: Engineering Applications and Computer Modeling</em>, Bab 1–2, ISBN 978-0-471-43158-9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>C: koefisien pengaliran tak berdimensi; Cᵢ: koefisien komponen ke-i; Aᵢ: luas komponen (m² atau ha); Aₜ = ΣAᵢ: luas total; Q: debit (m³/s); i: intensitas hujan (mm/jam).</p>
<h4>Rumus &amp; prosedur</h4>
<p>C₍komp₎ = Σ(Cᵢ × Aᵢ) ÷ ΣAᵢ. Syarat: Aᵢ ≥ 0, ΣAᵢ &gt; 0; Cᵢ mengikuti pedoman, umumnya 0–1. Langkah: 1. Petakan batas hidrologis sama. 2. Ukur kategori dan pilih C dari pedoman desain. 3. Hitung rata-rata berbobot, dokumentasikan asumsi. Konversi debit dan intensitas metode rasional dibahas pada Buku 17.</p>
<h4>Contoh &amp; latihan</h4>
<p>Atap 0,20 ha, C = 0,90; taman 0,30 ha, C = 0,25. C₍komp₎ = [(0,90 × 0,20) + (0,25 × 0,30)] ÷ 0,50 = (0,18 + 0,075) ÷ 0,50 = 0,51. Luas total positif dan nilai 0–1; dominasi taman menurunkan nilai dari C atap. Latihan: jalan 0,15 ha, C = 0,85; ruang hijau 0,25 ha, C = 0,20; hitung C komposit.</p>
<h4>Batas Cakupan</h4>
<p>Nilai ini pembebanan awal, bukan pengganti standar lokal, analisis tata guna lahan, atau simulasi hidrograf; analisis lanjutan diperlukan.</p>
<h4>Keterkaitan</h4>
<p>Koefisien menggabungkan permukaan Subbab A dan B; bersama tc Subbab D, menjadi masukan awal pembebanan.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Prinsip Dasar Hidraulika Saluran Terbuka untuk Drainase</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum klasifikasi aliran, perhitungan dasar saluran terbuka, dan tegangan geser batas untuk drainase.</p>

<details>
<summary><h3>A. Klasifikasi aliran tetap, seragam, berubah lambat, dan berubah cepat</h3></summary>

<p><strong>Catatan:</strong> Klasifikasi berdasarkan perubahan kedalaman dan kecepatan terhadap waktu serta jarak membantu memilih model analisis.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mengklasifikasikan aliran berdasarkan waktu dan ruang serta memilih pendekatan awal dari debit dan profil muka air.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aliran tetap tidak berubah terhadap waktu; debit tetap tidak otomatis berarti aliran seragam.</li>
<li>Aliran seragam memiliki kedalaman, luas basah, dan kecepatan konstan; perubahan lambat mempertahankan tekanan hidrostatik.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bab tentang aliran seragam dan aliran berubah lambat, ISBN 978-0-07-085906-7; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3, “Hydraulics of Open-Channel Flow” §3.1–3.7, ISBN 978-0-07-135471-4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Debit Q dalam m³/s, kedalaman y dalam m, luas basah A dalam m², dan kecepatan rata-rata V dalam m/s. Koordinat x mengikuti aliran; t adalah waktu dalam s. Aliran tetap: ∂y/∂t = 0; aliran seragam: ∂y/∂x = 0 dan, pada geometri tetap, ∂V/∂x = 0. Aliran berubah lambat dan cepat dibedakan terutama dari skala jarak perubahan kedalaman.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kontinuitas lokal: ∂A/∂t + ∂Q/∂x = qₗ, dengan qₗ aliran lateral per satuan panjang dalam m²/s. Tanpa aliran lateral dan pada kondisi tetap, Q konstan sepanjang x. Langkah pemeriksaan: 1) tentukan perubahan data selama pengamatan; 2) bandingkan kedalaman beberapa penampang; 3) kedalaman hampir konstan menunjukkan aliran seragam, sedangkan perubahan gradual atau tajam memerlukan analisis berubah lambat atau cepat. Gunakan profil dan kondisi batas, bukan satu pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran prismatik segiempat lebar b = 1,60 m tanpa aliran lateral memiliki debit Q = 0,80 m³/s dan kedalaman y = 0,60 m konstan di tiga penampang berjarak 20 m selama 10 menit. Diperoleh A = 1,60 × 0,60 = 0,96 m² dan V = 0,80 ÷ 0,96 = 0,83 m/s di ketiga titik. Syarat domain Q &gt; 0 dan A &gt; 0 terpenuhi; karena y dan V konstan terhadap waktu serta jarak, alirannya diklasifikasikan sebagai aliran tetap seragam. Latihan: debit 1,2 m³/s tetap, tetapi kedalaman berubah dari 0,45 m menjadi 0,80 m dalam 5 m di hilir ambang. Klasifikasikan perubahan dan sebutkan data tambahan yang diperlukan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi klasifikasi konseptual; profil muka air, loncatan hidraulik, dan rancangan ambang memerlukan kajian tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi menentukan penggunaan kontinuitas dan energi pada Subbab B serta penafsiran Froude pada Subbab C.</p>

</details>

<details>
<summary><h3>B. Hukum kontinuitas dan konsep energi spesifik pada penampang saluran</h3></summary>

<p><strong>Catatan:</strong> Subbab ini membahas kekekalan massa dan hubungan kedalaman, kecepatan, serta energi pada satu penampang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung kecepatan rata-rata dan energi spesifik pada penampang sederhana dengan datum dasar saluran jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan debit antarpotongan dijelaskan oleh penyimpanan atau aliran lateral dalam neraca kontinuitas.</li>
<li>Energi spesifik terhadap dasar mencakup kedalaman dan tinggi kecepatan; debit tertentu dapat memiliki kedalaman alternatif.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bab tentang prinsip dasar aliran terbuka dan energi spesifik, ISBN 978-0-07-085906-7; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3, “Hydraulics of Open-Channel Flow” §3.1–3.7, ISBN 978-0-07-135471-4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk aliran satu dimensi, Q = AV; A adalah luas basah dalam m² dan V kecepatan rata-rata dalam m/s. Energi spesifik terhadap dasar setempat: E = y + αV²/(2g), dengan y dalam m dan g sekitar 9,81 m/s². Untuk distribusi kecepatan sederhana, α sering diambil 1; nilai aktual dapat berbeda bila distribusi tidak seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada penampang persegi panjang, A = by, V = Q/(by), dan E = y + αQ²/(2g b²y²); b adalah lebar dasar dalam m. Langkah: 1) tetapkan penampang dan satuan konsisten; 2) hitung A, V, dan tinggi kecepatan; 3) jumlahkan dengan y dan nyatakan datum. Penyebut b, y, dan g harus positif. Perbandingan energi dua penampang memasukkan elevasi dasar, koefisien energi, dan kehilangan energi bila kondisi tidak ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran persegi panjang memiliki b = 2,0 m, y = 0,50 m, Q = 1,0 m³/s, α = 1, dan g = 9,81 m/s². Luas A = 2,0 × 0,50 = 1,0 m²; V = 1,0/1,0 = 1,0 m/s; E = 0,50 + 1,0²/(2 × 9,81) = 0,551 m (pembulatan). Domain terpenuhi karena b, y, dan g positif. Latihan: hitung V dan E untuk b = 1,5 m, y = 0,40 m, Q = 0,72 m³/s, dan α = 1.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan membahas energi spesifik satu penampang, bukan garis energi sistem atau kehilangan pada tikungan, inlet, dan bangunan.</p>
<h4>Keterkaitan</h4>
<p>Kontinuitas menyediakan V untuk energi; Subbab C menggunakan bilangan Froude untuk mengidentifikasi rezim aliran.</p>

</details>

<details>
<summary><h3>C. Bilangan Froude serta identifikasi rezim aliran subkritis, kritis, dan superkritis</h3></summary>

<p><strong>Catatan:</strong> Bilangan Froude membandingkan inersia dan gravitasi, menggunakan kedalaman hidraulik sesuai geometri saluran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung bilangan Froude, menggolongkan rezim, serta menyatakan kedalaman hidraulik dan batas asumsi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bilangan Froude membandingkan kecepatan aliran dengan rambat gelombang gravitasi dangkal.</li>
<li>Fr &lt; 1 subkritis, Fr = 1 kritis, dan Fr &gt; 1 superkritis; perhatikan toleransi dekat satu.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bab tentang prinsip dasar aliran terbuka dan aliran berubah, ISBN 978-0-07-085906-7; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7, “Hydraulics” §7.3–7.5, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bilangan Froude Fr tidak berdimensi; penampang umum: Fr = V/√(gD). D adalah kedalaman hidraulik dalam m, bukan selalu kedalaman aliran y; A adalah luas basah dan T lebar permukaan. Pada penampang persegi panjang, D = y sehingga Fr = V/√(gy). Rumus berlaku untuk aliran dangkal dengan permukaan bebas dan pendekatan satu dimensi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: 1) hitung A dan T pada kedalaman terukur, lalu D = A/T; 2) hitung V = Q/A; 3) hitung Fr = V/√(gD) dan bandingkan dengan satu. Syarat domain: A, T, D, dan g positif, sehingga gD positif. Jika Fr mendekati satu, laporkan ketidakpastian debit dan kedalaman; selisih kecil dari satu belum memastikan rezim.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran persegi panjang memiliki b = 2,0 m, y = 0,50 m, dan Q = 1,0 m³/s. A = by = 1,0 m²; V = Q/A = 1,0 m/s; D = A/T = 1,0/2,0 = 0,50 m. Fr = 1,0/√(9,81 × 0,50) = 0,452; karena Fr kurang dari satu, alirannya subkritis. Domain terpenuhi karena A, T, D, dan g positif. Latihan: tentukan Fr dan rezim untuk b = 1,2 m, y = 0,30 m, dan Q = 0,90 m³/s.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengidentifikasi rezim lokal, bukan menghitung profil muka air, kedalaman normal, kritis, atau desain peredam energi lengkap.</p>
<h4>Keterkaitan</h4>
<p>Energi spesifik pada Subbab B memberi konteks keadaan kritis; Subbab D memeriksa viskositas dan turbulensi.</p>

</details>

<details>
<summary><h3>D. Bilangan Reynolds dan pengaruh kekasaran dinding terhadap rezim turbulen</h3></summary>

<p><strong>Catatan:</strong> Reynolds menilai pengaruh viskositas; kekasaran memengaruhi hambatan dan distribusi kecepatan, bukan definisi rezim.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca menghitung Reynolds dengan panjang karakteristik sesuai dan menjelaskan pengaruh kekasaran terhadap kehilangan energi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Reynolds membandingkan inersia dan viskositas; konvensi umum saluran terbuka memakai jari-jari hidraulik R = A/P.</li>
<li>Kekasaran menambah hambatan, terutama pada aliran turbulen; batas rezim bergantung definisi dan geometri.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bab tentang prinsip dasar aliran terbuka dan aliran seragam, ISBN 978-0-07-085906-7; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3, “Hydraulics of Open-Channel Flow” §3.1–3.7, ISBN 978-0-07-135471-4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Reynolds saluran terbuka sering ditulis Re = VR/ν, dengan V dalam m/s, R dalam m, dan ν viskositas kinematik dalam m²/s. Pada saluran persegi panjang lebar, R mendekati kedalaman, tetapi hanya sebagai pendekatan. Kekasaran absolut ε berdimensi panjang; koefisien Manning n bersatuan SI s·m⁻¹ᐟ³. Keduanya tidak dapat dipertukarkan tanpa hubungan dan asumsi sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung R = A/P, lalu Re = VR/ν. Langkah: 1) tentukan A dan keliling basah P; 2) hitung V dan R; 3) gunakan ν pada suhu air relevan dan nyatakan konvensi klasifikasi. P dan ν harus positif; Re tidak terdefinisi bila ν = 0. Re besar menunjukkan dominasi inersia terhadap viskositas, tetapi penilaian turbulensi praktis mempertimbangkan geometri dan permukaan. Periksa kekasaran terpisah melalui model hambatan yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran persegi panjang memiliki b = 2,0 m, y = 0,50 m, Q = 1,0 m³/s, dan air dengan ν = 1,0 × 10⁻⁶ m²/s. A = 1,0 m²; P = b + 2y = 3,0 m; R = 1,0/3,0 = 0,333 m; V = 1,0 m/s. Re = 1,0 × 0,333/(1,0 × 10⁻⁶) = 3,33 × 10⁵. Penyebut positif; nilai ini menunjukkan dominasi inersia kuat dan umumnya konsisten dengan aliran turbulen pada saluran teknik. Latihan: hitung R dan Re untuk A = 0,48 m², P = 2,4 m, V = 0,75 m/s, dan ν = 1,2 × 10⁻⁶ m²/s.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan n desain, faktor gesek, atau kalibrasi kekasaran; pemilihan parameter memerlukan kondisi material dan pemeliharaan aktual.</p>
<h4>Keterkaitan</h4>
<p>Froude pada Subbab C berkaitan dengan gravitasi, sedangkan Reynolds menilai viskositas; kekasaran membantu menjelaskan tegangan geser pada Subbab E.</p>

</details>

<details>
<summary><h3>E. Distribusi kecepatan rata-rata dan konsep tegangan geser batas saluran</h3></summary>

<p><strong>Catatan:</strong> Subbab ini membedakan kecepatan titik dan rata-rata serta memakai tegangan geser sebagai indikator hambatan batas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca membedakan kecepatan lokal dan rata-rata, menghitung tegangan geser batas aliran seragam, serta menyatakan keterbatasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gesekan dasar dan dinding menyebabkan variasi kecepatan; profil dipengaruhi bentuk, kekasaran, tikungan, dan kondisi aliran.</li>
<li>Kecepatan rata-rata adalah debit dibagi luas basah; tegangan geser rata-rata berbeda dari distribusi lokal.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bab tentang aliran seragam dan prinsip dasar aliran terbuka, ISBN 978-0-07-085906-7; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7, “Hydraulics” §7.3–7.5, ISBN 978-1-4987-5058-5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan rata-rata V = Q/A dalam m/s; kecepatan lokal u dapat berbeda menurut posisi. Tegangan geser batas rata-rata τ₀ dalam Pa atau N/m². Untuk saluran terbuka prismatik dengan aliran seragam, τ₀ = ρgRS_f; ρ adalah massa jenis air dalam kg/m³, R jari-jari hidraulik dalam m, dan S_f kemiringan garis energi tanpa dimensi. Pada aliran seragam, S_f sama dengan kemiringan dasar hanya jika asumsi dan kondisi aliran terpenuhi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: 1) hitung V = Q/A; 2) hitung R = A/P; 3) untuk aliran seragam dan berkembang, hitung τ₀ = ρgRS_f. Gunakan ρ dan g positif serta P lebih dari nol; bila S_f = 0, model memberi tegangan geser rata-rata nol dan tidak mewakili aliran yang didorong kondisi lain. Rumus menghasilkan nilai rata-rata ekuivalen, bukan tegangan lokal. Untuk aliran berubah cepat, jangan gunakan tanpa analisis momentum dan kehilangan lokal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran persegi panjang memiliki b = 2,0 m, y = 0,50 m, Q = 1,0 m³/s, S_f = 0,001, ρ = 1000 kg/m³, dan g = 9,81 m/s². A = 1,0 m²; P = 2,0 + 2(0,50) = 3,0 m; R = 0,333 m; V = 1,0 m/s. Maka τ₀ = 1000 × 9,81 × 0,333 × 0,001 = 3,27 Pa. Domain terpenuhi karena P dan S_f positif; hasil adalah tegangan rata-rata dengan asumsi aliran seragam. Latihan: hitung V dan τ₀ untuk A = 0,60 m², P = 2,0 m, Q = 0,90 m³/s, S_f = 0,002, ρ = 1000 kg/m³, dan g = 9,81 m/s².</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memeriksa stabilitas butir, gerusan, erosi, atau tegangan kritis; penilaian memerlukan data material dan kriteria desain.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan luas dan kecepatan dari B serta menghubungkan kekasaran dan turbulensi D dengan gaya batas saluran.</p>

</details>

</details>

<details><summary><h2>Bab 8: Perencanaan Saluran Terbuka Seragam dengan Rumus Manning dan Chézy</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang saluran prismatis seragam; verifikasi hidrologi, aliran tak seragam, sedimentasi, gerusan, stabilitas, dan standar tetap diperlukan.</p>
<details><summary><h3>A. Penerapan rumus Manning dan Chézy sesuai Lampiran I Permen PU No. 12/PRT/M/2014</h3></summary>
<p><strong>Catatan:</strong> Periksa satuan, kemiringan energi, jari-jari hidraulik, dan asumsi aliran seragam.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung kecepatan dan kapasitas dengan Manning atau Chézy dalam SI, lalu bandingkan debit rencana.</p>
<h4>Poin bahasan</h4><ul><li>Lampiran I mencantumkan Chézy, Manning, dan Strickler; sesuaikan rumus, kekasaran, serta satuan.</li><li>Aliran seragam: S = S₀; kesetaraan tidak otomatis berlaku pada aliran berubah, balik, atau dekat bangunan.</li><li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, Kriteria Hidrolika, tanpa ISBN; Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam, ISBN 978-0-07-085906-7.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Q = debit (m³/s), V = kecepatan rata-rata (m/s), A = luas basah (m²), P = keliling basah (m), R = jari-jari hidraulik (m), S = kemiringan energi (m/m, tak berdimensi), n = koefisien Manning (s/m¹ᐟ³), C = koefisien Chézy (m¹ᐟ²/s). Q = AV; R = A/P.</p>
<h4>Rumus &amp; prosedur</h4><p>Manning SI: V = (1/n)R²ᐟ³S¹ᐟ²; Q = (A/n)R²ᐟ³S¹ᐟ². Chézy: V = C√(RS); Q = AC√(RS). Kesetaraan SI: C = R¹ᐟ⁶/n; C bukan konstanta universal. Domain: A, P, R, n, C, S positif. Langkah: 1) hitung A dan P pada muka air rencana; 2) hitung R dan pilih S garis energi; 3) hitung V dan Q, bandingkan Q dengan debit rencana, periksa batas kecepatan.</p>
<h4>Contoh &amp; latihan</h4><p>Persegi panjang: lebar 1,20 m, kedalaman 0,80 m, n = 0,015, S = 0,001. A = 1,20 × 0,80 = 0,96 m²; P = 1,20 + 2(0,80) = 2,80 m; R = 0,96/2,80 = 0,343 m. V = (1/0,015)(0,343)²ᐟ³(0,001)¹ᐟ² = 1,033 m/s; Q = 0,96 × 1,033 = 0,992 m³/s. Domain terpenuhi: A, P, R, n, S positif. Latihan: hitung Q untuk A = 1,50 m², R = 0,40 m, n = 0,017, S = 0,0008.</p>
<h4>Batas Cakupan</h4><p>Perhitungan terbatas pada aliran seragam, bukan debit banjir rencana, inlet, atau desain jaringan lengkap.</p>
<h4>Keterkaitan</h4><p>Kapasitas memakai n dari B dan geometri C; hasil mendasari optimasi D serta pemeriksaan E.</p>
</details>
<details><summary><h3>B. Penentuan koefisien kekasaran Manning (n) untuk beton, pasangan batu, dan tanah</h3></summary>
<p><strong>Catatan:</strong> Pilih n sesuai kondisi operasi, termasuk sambungan, ketidakrataan, vegetasi, dan pemeliharaan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pilih n awal, catat kondisinya, dan uji dampaknya terhadap kapasitas; cocokkan dengan acuan atau data lapangan.</p>
<h4>Poin bahasan</h4><ul><li>Beton halus umumnya bernilai n lebih kecil daripada permukaan kasar atau bersambungan menonjol.</li><li>Pasangan batu dipengaruhi ukuran dan sambungan; tanah dipengaruhi jenis, erosi, vegetasi, kelokan, serta endapan.</li><li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, Kriteria Hidrolika, tanpa ISBN; Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam dan koefisien kekasaran, ISBN 978-0-07-085906-7.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n adalah koefisien empiris Manning untuk tahanan batas saluran, SI s/m¹ᐟ³. Kisaran orientatif: beton halus 0,012–0,015, pasangan batu 0,020–0,035, tanah 0,020–0,035; bukan ketentuan tunggal, kondisi aktual dapat di luar kisaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Q = (A/n)R²ᐟ³S¹ᐟ²; kapasitas berbanding terbalik dengan n jika A, R, S tetap. Langkah: 1) identifikasi bahan, tekstur, sambungan, vegetasi, pemeliharaan; 2) pilih n konservatif dan catat alasan; 3) hitung kapasitas, uji n lebih kecil dan besar. Domain: n, A, R, S positif.</p>
<h4>Contoh &amp; latihan</h4><p>A = 0,96 m², R = 0,343 m, S = 0,001. Beton rapi n = 0,013: V = (1/0,013)(0,343)²ᐟ³(0,001)¹ᐟ² = 1,192 m/s; Q = 1,144 m³/s. Sambungan kasar n = 0,015: V = 1,033 m/s; Q = 0,992 m³/s. Domain terpenuhi karena n, geometri, dan kemiringan positif. Latihan: hitung Q untuk pasangan batu, n = 0,025, A = 1,10 m², R = 0,37 m, S = 0,0012.</p>
<h4>Batas Cakupan</h4><p>Kisaran hanya panduan awal, bukan pengganti tabel resmi, pengujian, atau evaluasi lapangan.</p>
<h4>Keterkaitan</h4><p>n digunakan untuk kapasitas A dan bentuk C–D; kekasaran memengaruhi kecepatan yang diperiksa di E.</p>
</details>
<details><summary><h3>C. Geometri elemen hidraulik penampang trapesium, segiempat, dan segitiga</h3></summary>
<p><strong>Catatan:</strong> Rumus berlaku untuk penampang ideal; gunakan dimensi basah pada kedalaman aliran.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Hitung luas, keliling basah, lebar muka air, dan jari-jari hidraulik tiga bentuk penampang.</p>
<h4>Poin bahasan</h4><ul><li>Trapesium ditentukan b, y, dan z (horizontal per vertikal); T = b + 2zy.</li><li>Segiempat bersisi vertikal; segitiga simetris memiliki z banding satu dan b = 0.</li><li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam dan geometri penampang, ISBN 978-0-07-085906-7; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3, “Hydraulics of Open-Channel Flow” §§3.1–3.7, ISBN 978-0-07-135471-4.</li></ul>
<h4>Definisi &amp; notasi</h4><p>b = lebar dasar (m), y = kedalaman air (m), z = kemiringan sisi horizontal per vertikal (tak berdimensi), T = lebar muka air (m), A = luas basah (m²), P = keliling basah (m), R = A/P (m). Segitiga simetris b = 0; z positif untuk bentuk melebar ke atas.</p>
<h4>Rumus &amp; prosedur</h4><p>Trapesium: A = y(b + zy), P = b + 2y√(1 + z²), T = b + 2zy. Segiempat: A = by, P = b + 2y, T = b. Segitiga simetris: A = zy², P = 2y√(1 + z²), T = 2zy. Semua: R = A/P; P tidak memasukkan lebar muka air. Langkah: 1) tentukan bentuk dan dimensi basah; 2) hitung A, P dengan satuan konsisten; 3) hitung R. Domain: y dan P positif; trapesium atau segitiga z positif; √(1 + z²) nyata untuk z riil.</p>
<h4>Contoh &amp; latihan</h4><p>Trapesium b = 1,00 m, y = 0,80 m, z = 1,5. A = 0,80(1,00 + 1,5 × 0,80) = 1,76 m²; P = 1,00 + 2(0,80)√(1 + 1,5²) = 3,884 m; T = 1,00 + 2(1,5)(0,80) = 3,40 m; R = 1,76/3,884 = 0,453 m. Dimensi positif dan radikan 3,25 positif, domain terpenuhi. Latihan: tentukan A, P, T, R untuk segiempat b = 1,40 m dan y = 0,65 m.</p>
<h4>Batas Cakupan</h4><p>Geometri ideal tidak mencakup talud berundak, penampang majemuk, perubahan dimensi, atau struktur.</p>
<h4>Keterkaitan</h4><p>Geometri memberi A dan R untuk A; b, y, z dievaluasi di D, sedangkan ruang vertikal diperiksa di E.</p>
</details>
<details><summary><h3>D. Perancangan penampang hidraulik paling ekonomis (best hydraulic section)</h3></summary>
<p><strong>Catatan:</strong> Optimum hidraulik belum tentu paling murah atau mudah dibangun.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kenali geometri optimum teoritis dan hitung kapasitas; pertimbangkan lahan, material, jagaan, konstruksi, serta pemeliharaan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk A, n, S tetap, R = A/P; keliling basah minimum memaksimalkan kapasitas Manning.</li><li>Trapesium optimum: T/2 = y√(1 + z²); untuk z tertentu, b = 2y(√(1 + z²) − z).</li><li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam dan penampang paling ekonomis, ISBN 978-0-07-085906-7; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3, “Hydraulics of Open-Channel Flow” §§3.1–3.7, ISBN 978-0-07-135471-4.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penampang paling ekonomis memiliki keliling basah minimum untuk luas tertentu atau kapasitas maksimum untuk luas, n, S tertentu. Pada trapesium b, y, z seperti C; optimum bukan biaya siklus hidup minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Trapesium optimum pada z tertentu: b = 2y(√(1 + z²) − z), A = y²(2√(1 + z²) − z), P = 2y(2√(1 + z²) − z), R = y/2. Persegi panjang optimum: b = 2y dan R = y/2. Langkah: 1) tetapkan z yang dapat dibangun dan debit rencana; 2) gunakan Manning dan hubungan optimum mencari y, lalu b, A, P, Q; 3) verifikasi ruang, kecepatan, jagaan, kestabilan. Domain: radikan 1 + z² tidak negatif; secara fisik z, y, n, S positif dan b tidak negatif.</p>
<h4>Contoh &amp; latihan</h4><p>Trapesium optimum z = 1, b = 2,00 m, n = 0,015, S = 0,001. Dari b = 2y(√2 − 1), y = 2,00/[2(1,4142 − 1)] = 2,414 m. A = y(b + zy) = 2,414(2,00 + 2,414) = 10,657 m²; R = y/2 = 1,207 m. V = (1/0,015)(1,207)²ᐟ³(0,001)¹ᐟ² = 2,39 m/s; Q = 10,657 × 2,39 = 25,5 m³/s. Domain terpenuhi: y, b, R, n, S positif; radikan 2 positif. Latihan: z = 1,5, y = 1,20 m, n = 0,020, S = 0,0009; hitung b optimum dan Q.</p>
<h4>Batas Cakupan</h4><p>Optimasi hanya membandingkan efisiensi hidraulik penampang ideal, bukan biaya, lahan, struktur, atau keterbangunan.</p>
<h4>Keterkaitan</h4><p>Optimasi memakai geometri C, kapasitas A, dan n dari B; tambahkan jagaan serta pemeriksaan E.</p>
</details>
<details><summary><h3>E. Penentuan tinggi jagaan (freeboard) dan kemiringan memanjang minimum saluran</h3></summary>
<p><strong>Catatan:</strong> Jagaan dan kemiringan bergantung debit, lokasi, material, risiko limpasan, serta kriteria otoritas.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pisahkan kedalaman hidraulik dari tinggi total, hitung jagaan, dan periksa kemiringan terhadap kapasitas serta kecepatan.</p>
<h4>Poin bahasan</h4><ul><li>Jagaan adalah jarak muka air rencana ke puncak dinding atau tepi, bukan kedalaman aliran.</li><li>S memengaruhi V dan Q; kemiringan minimum juga bergantung endapan, material, kecepatan, hilir, dan ketentuan teknis.</li><li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, Kriteria Hidrolika dan Operasi &amp; Pemeliharaan, tanpa ISBN; Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam, ISBN 978-0-07-085906-7.</li></ul>
<h4>Definisi &amp; notasi</h4><p>y = kedalaman aliran rencana (m), f = tinggi jagaan (m), H = kedalaman total sampai puncak (m), S₀ = kemiringan memanjang dasar (m/m). Saluran tanpa tekanan: H = y + f; f memberi ruang terhadap gelombang, ketidakpastian debit, dan kenaikan muka air.</p>
<h4>Rumus &amp; prosedur</h4><p>f = H − y, dengan f positif; kapasitas memakai y, bukan H. Untuk A, R, n, Q diketahui, Manning memberi S = [Qn/(A R²ᐟ³)]². Langkah: 1) tentukan debit dan kedalaman yang memenuhi kapasitas; 2) pilih f menurut standar dan lokasi, lalu H = y + f; 3) hitung S, cek kecepatan, endapan/gerusan, elevasi hilir, keterbangunan. Domain: A, R, n, Q positif; penyebut A R²ᐟ³ tidak nol. S hasil hitungan bukan pengganti batas kemiringan proyek.</p>
<h4>Contoh &amp; latihan</h4><p>Q = 1,00 m³/s, A = 1,20 m², R = 0,40 m, n = 0,015: S = [1,00 × 0,015/(1,20 × 0,40²ᐟ³)]² = 0,000530, atau sekitar 0,053%. Jika y = 0,80 m dan kriteria proyek menetapkan f = 0,20 m, H = 0,80 + 0,20 = 1,00 m. Domain terpenuhi: Q, A, R, n positif, penyebut tidak nol, S positif. f adalah asumsi contoh, bukan angka baku peraturan. Latihan: Q = 0,75 m³/s, A = 0,90 m², R = 0,32 m, n = 0,017; hitung S. Jika y = 0,70 m dan f proyek = 0,25 m, tentukan H.</p>
<h4>Batas Cakupan</h4><p>Tidak ada nilai jagaan atau kemiringan minimum universal; keputusan bergantung standar, lokasi, dan fungsi.</p>
<h4>Keterkaitan</h4><p>y berasal dari geometri C atau optimasi D; Q dan V dari A, dengan n dari B.</p>
</details>
<details><summary><h3>F. Perencanaan saluran majemuk (compound channel) dan bantaran luapan</h3></summary>
<p><strong>Catatan:</strong> Kapasitas saluran majemuk memperhitungkan kekasaran saluran utama dan bantaran luapan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bagi penampang menjadi saluran utama dan bantaran, lalu hitung kapasitas total dengan konveyans Manning.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi saluran utama, bantaran, elevasi limpasan, geometri, serta keliling basah tiap subseksi.</li><li>Hitung konveyans subseksi dengan n masing-masing, jumlahkan pada kemiringan energi sama, lalu periksa jagaan.</li><li><strong>Sumber:</strong> Chow, V. T. (1959). <em>Open-Channel Hydraulics</em>. New York: McGraw-Hill. Bagian tentang aliran seragam dan aliran berubah lambat; ISBN 978-0-07-085906-7. Mays, L. W. (Ed.) (2001). <em>Stormwater Collection Systems Design Handbook</em>. New York: McGraw-Hill. Bab 3, “Hydraulics of Open-Channel Flow,” §3.1–3.7; ISBN 978-0-07-135471-4.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saluran majemuk terdiri atas saluran utama dan bantaran luapan yang teraliri saat muka air melampaui tepi utama. Subseksi i: Aᵢ = luas aliran (m²), Pᵢ = keliling basah (m), Rᵢ = Aᵢ/Pᵢ (m), nᵢ = kekasaran Manning (s·m⁻¹ᐟ³), Kᵢ = konveyans (m³/s), S = kemiringan energi (m/m), Q = debit total (m³/s). Batas imajiner bukan keliling basah.</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap subseksi: Kᵢ = (1/nᵢ)AᵢRᵢ^(2/3); Q = (ΣKᵢ)√S. Berlaku untuk aliran seragam atau pendekatan dengan satu kemiringan energi bersama; gunakan SI konsisten dan n dalam s·m⁻¹ᐟ³. Langkah: 1) tetapkan muka air, geometri, subseksi, n; 2) hitung Aᵢ, Pᵢ, Rᵢ, Kᵢ tiap subseksi terbasahi; 3) jumlahkan Kᵢ, hitung Q, bandingkan debit rencana, periksa jagaan terpisah. Pertukaran momentum dan aliran tak seragam mungkin memerlukan analisis lanjut.</p>
<h4>Contoh &amp; latihan</h4><p>Saluran utama persegi panjang: lebar dasar 4 m, kedalaman 1 m sampai elevasi bantaran; dua bantaran masing-masing lebar 3 m dan kedalaman aliran 0,5 m. n utama = 0,030, n bantaran = 0,050, S = 0,001. Utama: A₁ = 4 × 1 = 4 m², P₁ = 4 + 2(1) = 6 m, R₁ = 4/6 = 0,667 m, K₁ = (1/0,030) × 4 × 0,667^(2/3) ≈ 101,7 m³/s. Tiap bantaran: A₂ = 3 × 0,5 = 1,5 m², P₂ = 3 + 0,5 = 3,5 m, R₂ = 1,5/3,5 = 0,429 m, K₂ = (1/0,050) × 1,5 × 0,429^(2/3) ≈ 17,1 m³/s. ΣKᵢ ≈ 101,7 + 2(17,1) = 135,9 m³/s; Q ≈ 135,9√0,001 = 4,30 m³/s. Asumsi: geometri terbasahi, bantaran teraliri 0,5 m, kemiringan energi bersama 0,001 m/m; kapasitas pendekatan, bukan pemeriksaan lengkap aliran tak seragam. Latihan: hitung debit untuk geometri sama jika n bantaran = 0,040 dan S = 0,0008; nyatakan dalam m³/s.</p>
<h4>Batas Cakupan</h4><p>Konveyans Manning mengestimasi kapasitas, bukan debit banjir rencana, pemodelan dua dimensi, tanggul, atau analisis rinci transisi dan struktur.</p>
<h4>Keterkaitan</h4><p>Subbab menerapkan kemiringan dan jagaan E pada penampang berbantaran; muka air rencana tetap memperhatikan jagaan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Batasan Kecepatan Aliran, Erosi, dan Pengendapan Sedimen</h2></summary>

<p><strong>Catatan:</strong> Nilai contoh bersifat ilustratif; desain akhir memerlukan data setempat, ketentuan teknis, dan pemeriksaan operasi-pemeliharaan.</p>

<details>
<summary><h3>A. Kecepatan minimum pembersihan diri (self-cleansing velocity) untuk mencegah endapan</h3></summary>

<p><strong>Catatan:</strong> Periksa kemampuan debit operasi mengangkut partikel sasaran tanpa menganggap satu nilai minimum berlaku universal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Bandingkan kecepatan rata-rata debit rendah dengan kriteria pengangkutan sedimen untuk menentukan kebutuhan perubahan desain atau pembersihan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan debit operasi aktual dan tentukan kondisi saluran.</li>
<li>Periksa karakter sedimen, kedalaman, dan titik berkecepatan rendah.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7: Hydraulics, §7.3–7.5; ISBN 978-1-4987-5058-5. Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3: Hydraulics of Open-Channel Flow, §3.1–3.7; ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kecepatan rata-rata V adalah debit dibagi luas basah, dalam m/s. Q dinyatakan dalam m³/s; A dalam m²; jari-jari hidraulik R = A/P, dengan P sebagai keliling basah dalam m. Kecepatan pembersihan diri Vsc ialah kriteria untuk mengurangi pengendapan pada kondisi operasi tertentu, bukan konstanta universal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk aliran seragam, persamaan Manning: V = (1/n) × R^(2/3) × S^(1/2), dengan n koefisien kekasaran Manning dan S kemiringan garis energi, tak berdimensi. Debit Q = V × A. Langkah: 1) tetapkan debit operasi dan geometri basah; 2) hitung R dan V, lalu bandingkan V dengan Vsc berdasarkan data atau standar proyek; 3) jika tidak memenuhi, evaluasi sedimen, pengendapan, desain, atau pemeliharaan. Manning memerlukan n lebih dari nol, R lebih dari nol, dan S tidak negatif; aliran seragam harus dibenarkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran beton pada debit rendah mempunyai A = 0,30 m², P = 1,10 m, n = 0,015, dan S = 0,0003. R = 0,30/1,10 = 0,273 m; V = (1/0,015) × 0,273^(2/3) × 0,0003^(1/2) ≈ 0,486 m/s; Q ≈ 0,486 × 0,30 = 0,146 m³/s. Domain terpenuhi: n dan R positif, S positif. Jika kriteria proyek 0,60 m/s, hasil belum memenuhi; nilai itu bukan batas universal. Latihan: hitung V untuk A = 0,24 m², P = 0,90 m, n = 0,014, dan S = 0,002, lalu bandingkan dengan kriteria proyek 0,50 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan terbatas pada pengangkutan sedimen, bukan desain pengurasan atau pemeliharaan rinci; topik terkait mengikuti pembagian Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Debit operasi menjadi masukan pemilihan batas kecepatan material pada Subbab B dan kebutuhan penangkapan sedimen pada Subbab D.</p>

</details>

<details>
<summary><h3>B. Kecepatan maksimum izin berdasarkan jenis material pelapis dinding saluran</h3></summary>

<p><strong>Catatan:</strong> Pastikan kecepatan rencana tidak melampaui kemampuan pelapis dan sambungannya pada kondisi material aktual.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Bandingkan kecepatan dan tegangan aliran dengan kriteria pelapis untuk mengidentifikasi kebutuhan perubahan desain atau perlindungan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan material pelapis dan periksa mutu, ketebalan, sambungan, serta kondisi dasar.</li>
<li>Gunakan debit rencana dan periksa perubahan lokal pada geometri.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam dan aliran berubah cepat; ISBN 978-0-07-085906-7. Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3: Hydraulics of Open-Channel Flow, §3.1–3.7; ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>V ialah kecepatan rata-rata dalam m/s; Vizin ialah batas berdasarkan spesifikasi material dan pedoman desain. τ ialah tegangan geser aliran dalam N/m²; γ ialah berat isi air dalam N/m³; R dalam m; S ialah kemiringan energi tak berdimensi. Kecepatan lokal dapat melebihi rata-rata, terutama pada perubahan geometri.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk aliran seragam, V = (1/n) × R^(2/3) × S^(1/2), dan τ = γ × R × S. Langkah: 1) tetapkan geometri, debit, kekasaran, serta material; 2) hitung V dan τ pada kondisi pengendali; 3) bandingkan dengan Vizin dan kriteria material, lalu periksa sambungan serta transisi. Manning mensyaratkan n lebih dari nol, R lebih dari nol, dan S tidak negatif; persamaan τ merupakan pendekatan aliran seragam, bukan pemeriksaan gaya lokal lengkap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran berlapis beton memiliki A = 0,80 m², P = 2,00 m, n = 0,015, dan S = 0,004. R = 0,80/2,00 = 0,40 m; V = (1/0,015) × 0,40^(2/3) × 0,004^(1/2) ≈ 2,29 m/s. Bila dokumen proyek menetapkan Vizin = 2,0 m/s, hasil V melampaui Vizin sehingga kemiringan perlu diturunkan atau pelapis diperkuat. Untuk γ = 9.810 N/m³, τ = 9.810 × 0,40 × 0,004 ≈ 15,7 N/m². Domain terpenuhi karena n dan R positif serta S positif; tegangan harus dibandingkan dengan kriteria sesuai, bukan angka kecepatan semata. Latihan: hitung V untuk R = 0,35 m, n = 0,014, dan S = 0,006, lalu bandingkan dengan Vizin proyek 1,8 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan tidak menentukan mutu produksi atau penulangan pelapis; spesifikasi struktur mengikuti pembagian Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Subbab C membahas tegangan geser saluran tanah, sedangkan Subbab E memeriksa aliran cepat dan gerusan.</p>

</details>

<details>
<summary><h3>C. Metode tegangan geser kritis (tractive force) untuk stabilitas saluran tanah</h3></summary>

<p><strong>Catatan:</strong> Bandingkan tegangan geser aliran rencana dengan tegangan kritis tanah untuk menilai kestabilan saluran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Nilai tegangan geser batas saluran terhadap ketahanan tanah untuk mengidentifikasi risiko erosi dan mitigasi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tentukan tegangan kritis berdasarkan gradasi, kohesi, kepadatan, vegetasi, dan kondisi tanah.</li>
<li>Periksa dasar, tebing, serta kemungkinan konsentrasi tegangan lokal secara terpisah.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam dan aliran berubah lambat; ISBN 978-0-07-085906-7. Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi pertama, Bab 6: Bangunan Pengontrolan Drainase Perkotaan; ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>τ₀ adalah tegangan geser rata-rata dalam N/m²; τc adalah tegangan geser kritis tanah dalam N/m²; R ialah jari-jari hidraulik dalam m; S ialah kemiringan garis energi; γ ialah berat isi air dalam N/m³. Rasio U = τ₀/τc tidak berdimensi. U kurang dari satu memenuhi syarat rata-rata menurut parameter yang dipakai, bukan jaminan bebas erosi lokal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk aliran seragam, τ₀ = γ × R × S. Langkah: 1) tentukan debit rencana, lalu hitung R dan S; 2) hitung τ₀ dan bandingkan dengan τc dari data atau metode desain; 3) jika τ₀ melampaui τc, evaluasi kemiringan, pelindung, vegetasi, atau pengendalian energi serta kondisi lokal. Persamaan memerlukan γ positif, R lebih dari nol, S tidak negatif, dan τc positif. Pada aliran kompleks, distribusi tegangan tidak seragam dan perlu metode lebih rinci.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran tanah mempunyai R = 0,45 m dan S = 0,0015. Dengan γ = 9.810 N/m³, τ₀ = 9.810 × 0,45 × 0,0015 ≈ 6,62 N/m². Misalkan data uji atau kriteria desain tanah memberikan τc = 8,0 N/m². U = 6,62/8,0 ≈ 0,83, sehingga pemeriksaan rata-rata memenuhi τ₀ kurang dari τc. Domain terpenuhi: R dan γ positif, S positif, dan τc positif. Latihan: untuk R = 0,60 m, S = 0,002, γ = 9.810 N/m³, dan τc = 10 N/m², hitung τ₀ dan U serta nyatakan apakah syarat rata-rata terpenuhi.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan τc generik; penentuan parameter tanah, stabilitas tebing geoteknik, dan perlindungan rinci mengikuti pembagian Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Hasil melengkapi batas kecepatan pelapis pada Subbab B; material erosi dapat menjadi beban sedimen Subbab D.</p>

</details>

<details>
<summary><h3>D. Perencanaan kantong lumpur (sediment trap) pada ruas hulu saluran utama</h3></summary>

<p><strong>Catatan:</strong> Hubungkan ukuran partikel, debit, waktu tinggal, kapasitas tampung, akses pembersihan, dan jalur limpasan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Tentukan ukuran awal kantong lumpur dan volume simpan sedimen dengan tetap menjaga kapasitas saluran utama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan ukuran, berat jenis, dan sumber sedimen sebelum memperkirakan efisiensi.</li>
<li>Periksa kecepatan jatuh, beban permukaan, waktu tinggal, kapasitas, dan akses pembersihan.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 2: Water quality, §2.1–2.7; ISBN 978-1-4987-5058-5. Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi pertama, Bab 6: Bangunan Pengontrolan Drainase Perkotaan; ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q ialah debit masuk dalam m³/s; Aplan ialah luas permukaan efektif dalam m²; vs ialah kecepatan jatuh partikel dalam m/s; H ialah kedalaman air dalam m; t ialah waktu tinggal dalam s; Vt ialah volume air efektif dalam m³; Vsimp ialah volume simpan sedimen dalam m³. Beban permukaan qₛ = Q/Aplan memiliki satuan m/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pendekatan ideal: t = Vt/Q dan waktu jatuh partikel tf = H/vs. Syarat awal t sekurang-kurangnya tf, atau qₛ tidak melebihi vs jika bentuk dan aliran mendukung. Langkah: 1) tentukan debit, partikel sasaran, dan vs; 2) pilih kedalaman serta luas efektif, lalu cek t terhadap tf; 3) tambahkan kapasitas sedimen berdasarkan beban dan interval pembersihan, kemudian periksa aliran dan akses. Q, Aplan, dan vs harus positif; model ideal tidak mewakili turbulensi, penggumpalan, atau arus pendek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Kantong awal direncanakan pada Q = 0,20 m³/s, luas permukaan efektif Aplan = 100 m², dan kedalaman H = 1,5 m. Ambil vs = 0,003 m/s sebagai data ilustratif partikel sasaran. Vt = 100 × 1,5 = 150 m³; t = 150/0,20 = 750 s; tf = 1,5/0,003 = 500 s. Beban permukaan qₛ = 0,20/100 = 0,002 m/s, lebih kecil daripada vs. Domain terpenuhi karena semua pembagi positif; hasil hanya pemeriksaan ideal dan belum memasukkan turbulensi. Jika laju akumulasi sedimen 0,40 m³/hari dan pembersihan tiap 30 hari, ruang simpan minimum awal = 0,40 × 30 = 12 m³, sebelum cadangan proyek. Latihan: untuk Q = 0,15 m³/s, Aplan = 60 m², H = 1,2 m, dan vs = 0,002 m/s, hitung qₛ, t, serta tf.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan merupakan ukuran awal, bukan model efisiensi lengkap atau desain pengeringan dan pembuangan sedimen; topik tersebut mengikuti Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Kantong menerima sedimen dari ruas hulu, termasuk erosi Subbab C; limpasan keluar perlu aman terhadap gerusan Subbab E.</p>

</details>

<details>
<summary><h3>E. Pengendalian gerusan lokal di hilir gorong-gorong dan bangunan terjunan</h3></summary>

<p><strong>Catatan:</strong> Identifikasi aliran berkecepatan tinggi dan pastikan perlindungan sesuai tanah, debit, serta geometri bangunan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Nilai potensi gerusan di keluaran gorong-gorong dan terjunan, termasuk kebutuhan perlindungan hilir.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Periksa kecepatan keluaran, kedalaman hilir, kondisi terendam, dan beda elevasi dasar.</li>
<li>Tinjau loncatan, pusaran, gerusan kaki, erosi tebing, dan kestabilan ujung perlindungan.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran berubah cepat; ISBN 978-0-07-085906-7. Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3: Hydraulics of Open-Channel Flow, §3.1–3.7; ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>V₁ dan V₂ adalah kecepatan rata-rata penampang 1 dan 2 dalam m/s; z ialah elevasi dasar dalam m; y ialah kedalaman air dalam m; g = 9,81 m/s²; Fr = V/√(g × y) ialah bilangan Froude untuk saluran persegi panjang. Fr lebih dari satu menunjukkan aliran superkritis pada pendekatan tersebut. Energi spesifik terhadap dasar lokal E = y + V²/(2g), dalam m.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan persamaan energi E = y + V²/(2g) untuk membandingkan kondisi hulu-hilir dengan kehilangan energi dan perubahan elevasi. Hitung Fr = V/√(g × y) untuk memeriksa rezim aliran. Langkah: 1) tetapkan debit rencana, geometri keluaran, dan muka air hilir; 2) hitung kecepatan, kedalaman, Fr, serta perubahan energi; 3) periksa gerusan dan rancang perlindungan berdasarkan pedoman serta data tanah. Rumus Froude mensyaratkan g positif dan y lebih dari nol; persamaan energi sederhana tidak menggantikan analisis loncatan, pusaran tiga dimensi, atau kedalaman gerusan terukur.</p>

<h4>Contoh &amp; latihan</h4>
<p>Keluaran persegi panjang mempunyai lebar 1,0 m, debit 1,2 m³/s, dan kedalaman pemeriksaan 0,40 m. A = 1,0 × 0,40 = 0,40 m²; V = 1,2/0,40 = 3,0 m/s. Fr = 3,0/√(9,81 × 0,40) ≈ 1,51, sehingga aliran superkritis menurut pendekatan tersebut. E = 0,40 + 3,0²/(2 × 9,81) ≈ 0,86 m. Domain terpenuhi karena g dan y positif. Angka ini menunjukkan perlunya pemeriksaan disipasi energi dan kestabilan hilir, bukan ukuran langsung kedalaman gerusan atau batu pelindung. Latihan: untuk Q = 0,90 m³/s, lebar 1,2 m, dan y = 0,50 m, hitung V dan Fr serta tentukan rezim alirannya.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan dimensi kolam olak, ukuran batu, atau kedalaman gerusan; penentuan memerlukan pedoman, data tanah, dan kondisi hilir.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan kecepatan dan energi Subbab B dengan stabilitas material Subbab C serta keluaran kantong Subbab D.</p>

</details>
</details>

<details>
<summary><h2>Bab 10: Hidraulika Aliran Saluran Tertutup dan Aliran Sebagian Penuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas geometri, kapasitas pipa sebagian penuh maupun penuh, serta pemeriksaan awal diameter dan kemiringan.</p>

  <details>
  <summary><h3>A. Geometri elemen hidraulik aliran sebagian penuh pada pipa penampang lingkaran</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan menurunkan elemen geometri berdasarkan kedalaman aliran relatif terhadap diameter pipa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan luas basah, keliling basah, jari-jari hidraulik, dan lebar muka air berdasarkan kedalaman aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut pusat basah dan konversi sudut.</li>
    <li>Luas, keliling basah, jari-jari hidraulik, dan lebar muka air.</li>
    <li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3 §3.1–3.7, ISBN 978-0-07-135471-4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D ialah diameter dalam pipa (m), y kedalaman air dari dasar (m), θ sudut pusat bagian basah (rad), A luas basah (m²), P keliling basah (m), R jari-jari hidraulik (m), dan T lebar muka air (m). Rasio y/D tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 0 ≤ y/D ≤ 1: θ = 2 arccos(1 − 2y/D); A = D²(θ − sin θ)/8; P = Dθ/2; R = A/P; T = D sin(θ/2). Sudut θ harus dalam radian pada rumus luas; syaratnya D &gt; 0 dan P &gt; 0. Langkah: hitung y/D, cari θ, lalu hitung A, P, R, dan T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa D = 0,60 m terisi y = 0,30 m: y/D = 0,50, θ = π rad; A = 0,60²(π − 0)/8 = 0,1414 m²; P = 0,60π/2 = 0,9425 m; R = 0,150 m; T = 0,600 m. Domain 0 ≤ 0,50 ≤ 1 terpenuhi. Latihan: hitung A dan R untuk D = 0,80 m dan y = 0,20 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan geometri penampang, bukan kehilangan energi lokal, transisi, atau desain jaringan rinci Buku 17–21.</p>
  <h4>Keterkaitan</h4>
  <p>Elemen geometri menjadi masukan untuk menghitung kecepatan dan debit relatif pada Subbab B.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan rasio kedalaman terhadap diameter (y/D) dengan debit dan kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan menilai perubahan kapasitas dan kecepatan terhadap y/D pada kemiringan serta kekasaran yang ditetapkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung debit dan kecepatan sebagian penuh, lalu membandingkannya dengan kondisi pipa penuh yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Manning untuk penampang lingkaran.</li>
    <li>Perbandingan debit dan kecepatan relatif.</li>
    <li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3 §3.1–3.7 dan Bab 6 §6.1–6.10, ISBN 978-0-07-135471-4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q ialah debit (m³/s), V kecepatan rata-rata (m/s), n koefisien Manning (s/m¹ᐟ³), dan S kemiringan garis energi (m/m). Untuk perbandingan, Q₀ dan V₀ menyatakan debit dan kecepatan saat pipa penuh pada D, n, dan S yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q = A R^(2/3) S^(1/2)/n; V = Q/A. Untuk pipa penuh, A₀ = πD²/4 dan R₀ = D/4; hitung Q₀ dengan rumus yang sama. Rasio debit Q/Q₀ = (A/A₀)(R/R₀)^(2/3), sedangkan V/V₀ = (R/R₀)^(2/3). Syarat: n &gt; 0, S ≥ 0, A &gt; 0, R &gt; 0; aliran seragam dan kemiringan garis energi dianggap sama dengan S. Langkah: tentukan geometri, hitung Q dan V, lalu bandingkan terhadap nilai penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan D = 0,60 m, y/D = 0,50, n = 0,013, dan S = 0,002, diperoleh A = 0,1414 m² dan R = 0,150 m. Q = 0,1414(0,150)^(2/3)(0,002)^(1/2)/0,013 = 0,137 m³/s; V = 0,137/0,1414 = 0,970 m/s. Semua penyebut positif dan radikan S tidak negatif. Latihan: hitung Q untuk D = 0,45 m, y/D = 0,60, n = 0,013, S = 0,003.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan mengasumsikan aliran seragam; aliran tak tunak, struktur kontrol, dan pemodelan jaringan berada di luar cakupan Buku 17–21.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil rasio kapasitas menjadi dasar membaca grafik proporsi hidraulik pada Subbab C.</p>

  </details>

  <details>
  <summary><h3>C. Penggunaan grafik proporsi hidraulik (Butler-Pinkerton) dalam desain pipa</h3></summary>

  <p><strong>Catatan:</strong> Grafik proporsi membantu membaca rasio, tetapi tidak menggantikan pemeriksaan persamaan dan kondisi batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan y/D untuk memperoleh rasio Q/Q₀ dan V/V₀, lalu menghitung debit serta kecepatan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna rasio terhadap kapasitas penuh.</li>
    <li>Interpolasi grafik dan verifikasi dengan Manning.</li>
    <li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 6 §6.1–6.10, ISBN 978-0-07-135471-4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Q/Q₀ ialah rasio debit aliran sebagian penuh terhadap debit penuh, dan V/V₀ ialah rasio kecepatannya. Grafik Butler-Pinkerton menyajikan proporsi hidraulik terhadap y/D; nilai yang dibaca bergantung pada edisi, skala, dan asumsi grafik yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Q = (Q/Q₀)Q₀ dan V = (V/V₀)V₀. Tentukan y/D pada sumbu grafik, baca rasio terkait dengan interpolasi bila perlu, lalu kalikan dengan nilai kondisi penuh. Pastikan Q₀ dan V₀ berasal dari D, n, S, dan sistem satuan yang sama; domain grafik umumnya 0 ≤ y/D ≤ 1. Periksa hasil dengan persamaan Manning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva Manning untuk y/D = 0,70 diperoleh Q/Q₀ ≈ 0,84; untuk Q₀ = 0,120 m³/s, Q ≈ 0,84 × 0,120 = 0,101 m³/s. Rasio kedalaman 0,70 berada dalam domain 0–1; angka grafik wajib dicocokkan dengan edisi sumber dan dihitung ulang secara hidraulik. Latihan: bila V₀ = 1,20 m/s dan V/V₀ = 1,08, tentukan V.</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik tidak menetapkan debit rencana, diameter minimum, atau kriteria penerimaan; penetapan memerlukan data, standar, dan materi Buku 17–21.</p>
  <h4>Keterkaitan</h4>
  <p>Rasio grafik membantu menilai kapasitas sebelum kondisi aliran penuh dan surcharge diperiksa pada Subbab D.</p>

  </details>

  <details>
  <summary><h3>D. Kondisi aliran penuh dan pencegahan tekanan berlebih (surcharge) pada jaringan</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan membedakan pipa penuh tanpa tekanan berlebih dari surcharge ketika garis energi melampaui batas kendali.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi surcharge melalui elevasi muka air atau HGL, lalu memeriksa kapasitas dan risiko jaringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pipa penuh dan pipa bertekanan.</li>
    <li>Elevasi HGL terhadap mahkota pipa.</li>
    <li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5 dan Bab 10 §10.1–10.2, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 6 §6.1–6.10, ISBN 978-0-07-135471-4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HGL ialah hydraulic grade line atau garis tinggi hidraulik (m), dihitung sebagai elevasi dasar ditambah tinggi tekanan. Pipa penuh berarti penampang terisi air; surcharge terjadi ketika HGL naik di atas mahkota pipa sehingga tekanan relatif terhadap atmosfer menjadi positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>HGL = z + p/(ρg), dengan z elevasi (m), p tekanan ukur (Pa), ρ massa jenis (kg/m³), dan g percepatan gravitasi (m/s²). Tekanan ukur p = ρg(HGL − z), berlaku untuk ρ &gt; 0 dan g &gt; 0. Langkah: tetapkan elevasi mahkota dan batas limpasan, hitung atau modelkan HGL pada beban rencana, lalu tinjau kapasitas, kehilangan energi, dan titik rawan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mahkota pipa berada pada z = 12,0 m dan HGL hasil pemeriksaan pada 12,4 m. Dengan ρ = 1.000 kg/m³ dan g = 9,81 m/s², p = 1.000 × 9,81 × (12,4 − 12,0) = 3.924 Pa = 3,92 kPa; selisih elevasi 0,4 m menunjukkan surcharge. Penyebut dan satuan valid. Latihan: hitung tekanan jika HGL 0,25 m di atas mahkota.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tekanan merupakan pemeriksaan lokal, bukan pengganti simulasi jaringan, analisis transien, risiko banjir, atau desain Buku 17–21.</p>
  <h4>Keterkaitan</h4>
  <p>Setelah risiko surcharge ditinjau, Subbab E memilih awal diameter dan kemiringan berdasarkan kapasitas serta kriteria lokal.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan diameter minimum pipa drainase kota dan kemiringan pemasangannya</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan awal diameter dan kemiringan mempertimbangkan debit rencana, kekasaran, kapasitas, serta batas minimum otoritas setempat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih diameter komersial dan kemiringan yang memenuhi kapasitas, batas kecepatan, serta ketentuan minimum proyek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Debit rencana dan koefisien kekasaran.</li>
    <li>Uji kapasitas Manning untuk kandidat diameter.</li>
    <li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 10 §10.1–10.2 dan Bab 7 §7.3–7.5, ISBN 978-1-4987-5058-5; Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Pasal 7 dan Lampiran I, kriteria hidrolika, ISBN tidak dicantumkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D ialah diameter dalam pipa (m), Qᵣ debit rencana (m³/s), n koefisien Manning, S kemiringan (m/m), dan V kecepatan (m/s). Diameter minimum bukan angka universal; nilainya mengikuti standar, material, fungsi jaringan, kebutuhan pemeliharaan, dan ketentuan pemilik sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pipa penuh, Q₀ = (πD²/4)(D/4)^(2/3)S^(1/2)/n dan V₀ = Q₀/(πD²/4). Selesaikan Q₀ ≥ Qᵣ untuk kandidat D atau S, dengan n &gt; 0, D &gt; 0, dan S ≥ 0; radikan S tidak negatif. Langkah: tetapkan Qᵣ dan n, uji ukuran komersial serta kemiringan, lalu verifikasi kondisi sebagian penuh, kecepatan, elevasi, dan batas minimum setempat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Qᵣ = 0,10 m³/s, n = 0,013, dan S = 0,003, uji D = 0,40 m: A₀ = π(0,40)²/4 = 0,1257 m²; R₀ = 0,10 m; Q₀ = 0,1257(0,10)^(2/3)(0,003)^(1/2)/0,013 = 0,114 m³/s. Karena Q₀ &gt; Qᵣ dan domain positif terpenuhi, kandidat lolos kapasitas penuh awal, tetapi tetap harus lolos kriteria lokal. Latihan: uji D = 0,35 m pada debit dan kemiringan sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tidak menetapkan diameter minimum nasional atau kemiringan wajib; periksa ketentuan proyek, profil elevasi, sedimentasi, kapasitas hilir, dan Buku 17–21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum geometri, rasio kapasitas, dan surcharge untuk pemilihan awal ukuran pipa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perencanaan Drainase Permukaan Jalan dan Mulut Air (Gully/Inlet)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas limpasan tepi jalan, genangan, penangkapan air, dan sambungan inlet ke saluran utama.</p>

<details>
<summary><h3>A. Aliran pada talang tepi jalan (gutter flow) dengan persamaan Manning modifikasi</h3></summary>

<p><strong>Catatan:</strong> Periksa kapasitas dan lebar aliran berdasarkan geometri, kemiringan, kekasaran, serta debit rencana.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan kedalaman dan lebar genangan talang, lalu menguji kapasitasnya sebelum air mencapai inlet berikutnya.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Geometri talang segitiga dan kemiringan melintang</li>
<li>Iterasi lebar aliran dan pemeriksaan kapasitas</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 3 §3.1–3.7 dan Bab 5 §5.1–5.9, ISBN 978-0-07-135471-4; Chow, V. T., 1959, <em>Open-Channel Hydraulics</em>, bagian aliran seragam, ISBN 978-0-07-085906-7.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q ialah debit talang (m³/s), n koefisien Manning (s/m⅓), S₀ kemiringan memanjang (m/m), Sₓ kemiringan melintang (m/m), T lebar aliran (m), dan y kedalaman maksimum tepi (m). Talang segitiga ideal memiliki y = SₓT.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Persamaan Manning modifikasi Izzard/HEC-22 untuk talang segitiga (asumsi Sₓ kecil): Q = (0,376 ÷ n) × Sₓ^(5/3) × S₀^(1/2) × T^(8/3). Domain: n, S₀, Sₓ, T positif; satuan SI konsisten.</p>
<p>Langkah: 1) hitung debit masuk; 2) masukkan parameter dan iterasikan T; 3) hitung y = SₓT dan bandingkan T dengan batas genangan. Persamaan mengasumsikan aliran seragam dan penampang representatif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Q = 0,020 m³/s, n = 0,016, S₀ = 0,005, dan Sₓ = 0,03, diperoleh T ≈ 1,70 m dan y = 0,03 × 1,70 = 0,051 m. Penyebut n positif dan S₀, Sₓ positif; kapasitas pada T = 1,70 m tepat sekitar 0,020 m³/s.</p>
<p>Latihan: hitung T untuk Q = 0,030 m³/s, n = 0,015, S₀ = 0,006, dan Sₓ = 0,025; periksa kedalaman serta perubahan lebar jika kemiringan memanjang turun 20%.</p>

<h4>Batas Cakupan</h4>
<p>Bahasan terbatas pada aliran talang, bukan analisis hujan-rencana, jaringan, atau struktur jalan; sistem kawasan dibahas di Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Hasil T dan y memeriksa batas genangan pada Subbab B serta debit tangkapan inlet pada Subbab C.</p>

</details>

<details>
<summary><h3>B. Batas lebar genangan izin pada bahu dan lajur lalu lintas menurut SNI 03-3424-1994</h3></summary>

<p><strong>Catatan:</strong> Pastikan genangan tidak mengganggu fungsi bahu, lajur yang dapat dilalui, atau keselamatan pengguna jalan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan lebar genangan desain berdasarkan kelas dan fungsi jalan serta ketentuan SNI 03-3424-1994.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi kelas, fungsi, dan penampang jalan</li>
<li>Bandingkan sebaran air dengan kriteria standar</li>
<li><strong>Sumber:</strong> Badan Standardisasi Nasional, 1994, <em>SNI 03-3424-1994 Tata Cara Perencanaan Drainase Permukaan Jalan</em>, ketentuan perencanaan permukaan jalan, ISBN tidak dicantumkan; Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 5 §5.1–5.9, ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>W ialah lebar genangan dari muka kerb (m), Bₑ lebar bahu efektif (m), dan Lₐ lebar lajur aktif (m). Tetapkan batas izin dari kelas jalan dan standar, bukan asumsi universal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk talang segitiga, W = T dan y = SₓW; domain Sₓ positif dan W tidak melebihi penampang tersedia. Kriteria lulus: W ≤ Wizin; ambil Wizin dari SNI dan dokumen otoritas jalan terkait.</p>
<p>Langkah: 1) verifikasi kelas jalan, bahu, dan lajur; 2) ambil batas dari standar sah; 3) bandingkan W hasil Subbab A dan tentukan kebutuhan inlet. Gunakan kriteria lokal jika lebih ketat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hasil talang W = 0,90 m, sedangkan Wizin = 0,75 m; desain tidak lulus karena 0,90 m lebih besar dari 0,75 m. Satuan sama; perbandingan tidak memerlukan akar atau penyebut.</p>
<p>Latihan: ruas dengan Wizin terverifikasi 0,80 m menghasilkan W = 0,68 m; nyatakan kelulusan dan hitung sisa toleransi dalam meter.</p>

<h4>Batas Cakupan</h4>
<p>Nilai izin tidak universal; kutip tabel atau pasal standar resmi sesuai klasifikasi, penampang, dan persyaratan pemilik jalan.</p>

<h4>Keterkaitan</h4>
<p>Batas Wizin mengubah kapasitas talang menjadi kebutuhan penangkapan pada Subbab C dan jarak inlet pada Subbab D.</p>

</details>

<details>
<summary><h3>C. Efisiensi penangkapan mulut air tipe kisi (grate), bukaan kerb, dan kombinasi</h3></summary>

<p><strong>Catatan:</strong> Bedakan debit tertangkap dan bypass; periksa kemiringan, tipe inlet, sumbatan, serta kondisi aliran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung debit tertangkap dan bypass untuk kisi, bukaan kerb, atau kombinasi dengan efisiensi desain terbuka.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Efisiensi ialah rasio debit tertangkap terhadap debit datang</li>
<li>Pilih inlet sesuai lokasi dan pemeliharaan</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 5 §5.1–5.9, ISBN 978-0-07-135471-4; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W., 2018, <em>Urban Drainage</em>, edisi ke-4, Bab 8 §8.1–8.5, ISBN 978-1-4987-5058-5.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Qᵢ ialah debit datang (m³/s), Qₜ debit tertangkap (m³/s), Qᵦ debit bypass (m³/s), dan E efisiensi tanpa satuan. Gunakan kurva atau koefisien uji sesuai geometri serta kondisi pemasangan untuk kisi, bukaan kerb, dan kombinasi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>E = Qₜ/Qᵢ; Qₜ = EQᵢ; Qᵦ = Qᵢ(1−E). Domain Qᵢ positif dan 0 ≤ E ≤ 1; penyebut Qᵢ tidak nol. Untuk kombinasi, gunakan efisiensi gabungan teruji, bukan penjumlahan efisiensi.</p>
<p>Langkah: 1) tentukan Qᵢ dan kondisi aliran; 2) pilih data efisiensi sesuai tipe, dimensi, kemiringan, dan sumbatan; 3) hitung Qₜ dan Qᵦ, lalu teruskan bypass ke inlet hilir. Pertimbangkan keselamatan roda dan akses pembersihan kisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Qᵢ = 0,040 m³/s dan E desain = 0,70, Qₜ = 0,70 × 0,040 = 0,028 m³/s dan Qᵦ = 0,012 m³/s. Domain terpenuhi karena Qᵢ positif dan E antara nol dan satu.</p>
<p>Latihan: inlet bukaan kerb menerima 0,055 m³/s dengan efisiensi terverifikasi 0,62; hitung debit tertangkap dan bypass, lalu debit ke inlet berikutnya.</p>

<h4>Batas Cakupan</h4>
<p>Efisiensi bukan nilai universal; gunakan data uji, kurva desain, atau metode sah sesuai konfigurasi proyek.</p>

<h4>Keterkaitan</h4>
<p>Masukkan debit bypass sebagai debit datang berikutnya saat menentukan jarak inlet pada Subbab D.</p>

</details>

<details>
<summary><h3>D. Penentuan jarak antar-mulut air pada jalan berlereng dan titik cekungan (sag)</h3></summary>

<p><strong>Catatan:</strong> Tentukan jarak inlet dari akumulasi debit dan batas genangan; perlakukan khusus titik rendah tanpa jalur gravitasi keluar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan jarak maksimum inlet di ruas berlereng dan kapasitas tangkapan sag untuk debit rencana serta sumbatan desain.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bagi ruas menurut kemiringan dan daerah tangkapan</li>
<li>Periksa sag terhadap sumbatan dan jalur darurat</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 5 §5.1–5.9, ISBN 978-0-07-135471-4; Kementerian Pekerjaan Umum RI, 2014, <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Pasal 7 dan Lampiran I, ISBN tidak dicantumkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>L ialah jarak antar-inlet (m), qₗ debit limpasan lateral per panjang (m³/s/m), Qₐ debit akumulasi (m³/s), dan E efisiensi tangkapan. Sag ialah titik elevasi rendah tempat aliran berkumpul; jalur limpasan darurat ditentukan terpisah dari kapasitas inlet.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk ruas seragam, Qₐ = qₗL dan debit tertangkap = EQₐ; syarat qₗ, L positif serta 0 ≤ E ≤ 1. Jika kapasitas tangkap Qreq diketahui, batas awal Lmaks = Qreq/(Eqₗ), dengan penyebut Eqₗ positif.</p>
<p>Langkah: 1) tentukan debit per panjang dan batas Wizin; 2) hitung jarak agar talang tidak melampaui batas dan alokasikan bypass; 3) pada sag, periksa kapasitas dengan skenario sumbatan serta rute limpasan saat kapasitas terlampaui. Koreksi jarak pada perubahan geometri atau daerah tangkapan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk qₗ = 0,00020 m³/s/m, E = 0,75, dan Qreq = 0,030 m³/s; Lmaks = 0,030/(0,75 × 0,00020) = 200 m. Penyebut 0,00015 m²/s positif; hasil batas hitung awal dan tetap harus lolos uji genangan talang.</p>
<p>Latihan: untuk qₗ = 0,00015 m³/s/m, E = 0,60, dan Qreq = 0,027 m³/s, hitung Lmaks; jelaskan pemeriksaan tambahan wajib pada sag.</p>

<h4>Batas Cakupan</h4>
<p>Rumus jarak awal tidak menggantikan analisis hidrologi, hidraulika inlet teruji, atau jalur limpasan darurat.</p>

<h4>Keterkaitan</h4>
<p>Jarak dan debit desain menjadi dasar dimensi bak penangkap serta pipa lateral pada Subbab E.</p>

</details>

<details>
<summary><h3>E. Perancangan bak penangkap (catch basin) dan pipa lateral menuju saluran utama</h3></summary>

<p><strong>Catatan:</strong> Periksa kapasitas inlet, bak, dan lateral, termasuk elevasi, kehilangan energi, pemeliharaan, serta sambungan aman.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan kapasitas awal pipa lateral dan parameter bak agar debit inlet mencapai saluran utama dengan aman.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Volume bak, endapan, keranjang, dan akses pembersihan</li>
<li>Diameter, kemiringan, kapasitas, serta elevasi pipa</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W., 2018, <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5 dan Bab 8 §8.1–8.5, ISBN 978-1-4987-5058-5; Kementerian Pekerjaan Umum RI, 2014, <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I kriteria hidrolika serta operasi dan pemeliharaan, ISBN tidak dicantumkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>D ialah diameter dalam pipa (m), A luas penampang (m²), V kecepatan rata-rata (m/s), S kemiringan hidraulik (m/m), n koefisien Manning, dan hL kehilangan energi (m). Bak menyediakan akses inspeksi dan ruang endapan berdasarkan beban sedimen serta jadwal pemeliharaan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk pipa lingkaran penuh, A = πD²/4 dan V = Q/A; domain D positif. Kapasitas Manning penuh: Q = (1/n)A(D/4)⅔√S; n, D, dan S positif, radikan S tidak negatif, serta asumsi aliran penuh sesuai kondisi hidraulik.</p>
<p>Langkah: 1) gunakan debit inlet termasuk bypass relevan; 2) pilih D dan S, periksa kapasitas, kecepatan, elevasi, dan kehilangan lokal; 3) tetapkan ukuran bak, ruang sedimen, penutup, akses, dan sambungan. Periksa garis energi serta kondisi hilir, bukan kapasitas pipa saja.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Q = 0,030 m³/s, D = 0,30 m, n = 0,013, dan S = 0,005, A = π(0,30)²/4 = 0,0707 m² dan V = 0,030/0,0707 = 0,424 m/s. Kapasitas Manning penuh sekitar 0,068 m³/s, lebih besar dari debit rencana; D dan S positif sehingga √S terdefinisi.</p>
<p>Latihan: pipa D = 0,25 m, n = 0,013, S = 0,004 membawa Q = 0,020 m³/s; hitung kapasitas penuh dan kecepatan, lalu nyatakan pemeriksaan elevasi atau kehilangan yang diperlukan.</p>

<h4>Batas Cakupan</h4>
<p>Contoh pipa penuh belum membuktikan kecukupan garis energi, struktur, beban lalu lintas, atau ketahanan material.</p>

<h4>Keterkaitan</h4>
<p>Debit tertangkap dan jarak inlet dari Subbab C–D menjadi debit masuk bak dan lateral ini.</p>

</details>
</details>

<details>
<summary><h2>Bab 12: Perencanaan Gorong-Gorong (Culvert) dan Persilangan Saluran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan hidraulika dan perlindungan gerusan pada gorong-gorong persilangan saluran.</p>

<details>
<summary><h3>A. Klasifikasi aliran gorong-gorong kendali masuk (inlet control) dan kendali keluar</h3></summary>

<p><strong>Catatan:</strong> Identifikasi kontrol kapasitas berdasarkan geometri inlet, aliran dalam laras, dan kondisi hilir.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Tentukan apakah inlet atau outlet membatasi kapasitas, lalu pilih persamaan dan pemeriksaan sesuai debit rencana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa bentuk bibir, tepi, dan entrance.</li>
<li>Bandingkan headwater untuk inlet control dan outlet control.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8 §8.1–8.5, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>Inlet control</em> terjadi saat bukaan masuk membatasi debit dan kondisi hilir belum cukup memengaruhi aliran masuk. <em>Outlet control</em> dipengaruhi inlet, gesekan laras, elevasi outlet, dan muka air hilir. Q dalam m³/s, D dalam m, A dalam m², serta HW dan TW adalah tinggi muka air dalam m terhadap invert terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk laras penuh, A = πD²/4 dan V = Q/A. Perkirakan HW inlet memakai kurva atau persamaan sesuai bentuk, kemiringan, dan kondisi tenggelam; untuk outlet, gunakan persamaan energi Subbab B–C. Langkah: 1) identifikasi geometri dan aliran; 2) hitung HW tiap kontrol; 3) pada debit sama, kontrol yang memerlukan HW lebih besar umumnya menentukan desain. Gunakan kurva dalam domain geometri dan rezimnya; jangan mengekstrapolasi tanpa pembenaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gorong-gorong lingkaran D = 1,20 m mengalirkan Q = 2,00 m³/s. A = π(1,20)²/4 = 1,131 m² dan V = 2,00/1,131 = 1,77 m/s; Q/A terdefinisi karena A positif. Jika kurva inlet memberi HW = 0,90 m dan analisis outlet 1,10 m, outlet control menentukan desain. Latihan: bandingkan kontrol bila HW inlet 1,05 m dan HW outlet 0,95 m pada debit sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengklasifikasikan kontrol, bukan menggantikan kurva inlet spesifik, analisis transien, atau penilaian struktur.</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi kontrol menjadi dasar perhitungan HW dan TW pada Subbab B serta kehilangan energi pada Subbab C.</p>

</details>

<details>
<summary><h3>B. Analisis tinggi muka air hulu (headwater) dan hilir (tailwater) pada gorong-gorong</h3></summary>

<p><strong>Catatan:</strong> Bandingkan muka air hulu-hilir terhadap invert, puncak laras, dan kondisi aliran aktual.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hitung elevasi HW dan TW pada debit rencana serta pastikan limpasan tidak melampaui batas jalan atau saluran hulu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan datum elevasi dan invert hulu-hilir.</li>
<li>Uji outlet bebas dan terendam.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5 dan Bab 8 §8.1–8.5, ISBN 978-1-4987-5058-5; Chow, V. (1959), <em>Open-Channel Hydraulics</em>, bagian aliran seragam dan berubah lambat, ISBN 978-0-07-085906-7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>HW adalah kedalaman muka air hulu terhadap invert masuk; elevasi muka air hulu = elevasi invert masuk + HW. TW adalah kedalaman hilir terhadap invert keluar; elevasi muka air hilir = elevasi invert keluar + TW. z ialah elevasi dasar, y kedalaman, V kecepatan, dan g = 9,81 m/s².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Energi spesifik penampang: E = z + y + αV²/(2g), dengan α umumnya mendekati 1 bila distribusi kecepatan cukup seragam. Untuk aliran penuh, beda energi tersedia = HW + (z masuk − z keluar) − TW, dengan datum konsisten; nilai ini harus mencukupi kehilangan energi. Langkah: 1) hitung TW dari saluran hilir pada Q; 2) tentukan apakah outlet terendam; 3) iterasi HW hingga persamaan energi terpenuhi dan periksa elevasi kritis hulu. Jangan memakai kedalaman negatif atau mencampur datum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Invert masuk 100,00 m, invert keluar 99,70 m, dan TW 0,60 m memberi elevasi hilir 100,30 m. Jika kehilangan energi pada Q rencana 0,45 m, elevasi energi hulu minimum untuk aliran penuh sekitar 100,75 m; HW = 100,75 − 100,00 = 0,75 m, dengan datum konsisten dan kedalaman positif. Latihan: hitung elevasi hilir bila invert keluar 98,95 m dan TW 0,85 m.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan kondisi batas hidraulika, bukan hidrograf, elevasi banjir regional, atau muka air seluruh jaringan.</p>
<h4>Keterkaitan</h4>
<p>HW dan TW menentukan beda energi untuk Subbab C dan digunakan memeriksa kapasitas pada Subbab E.</p>

</details>

<details>
<summary><h3>C. Perhitungan kehilangan energi masuk, gesekan dinding, dan keluar gorong-gorong</h3></summary>

<p><strong>Catatan:</strong> Pisahkan kehilangan entrance dan outlet dari gesekan laras menggunakan parameter material serta konfigurasi aktual.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Estimasi kehilangan energi total gorong-gorong dalam meter pada debit rencana untuk menghitung HW dan kapasitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih koefisien entrance sesuai bentuk inlet.</li>
<li>Tentukan faktor gesek dan panjang laras.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5 dan Bab 8 §8.1–8.5, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 3 §3.1–3.7, ISBN 978-0-07-135471-4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>hₑ adalah kehilangan masuk, h𝒇 kehilangan gesek, hₒ kehilangan keluar, dan hL jumlah kehilangan energi, semuanya dalam m. Kₑ dan Kₒ adalah koefisien lokal tanpa satuan; f faktor gesek Darcy tanpa satuan; L, D, V masing-masing panjang (m), diameter hidraulik (m), dan kecepatan (m/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan hₑ = KₑV²/(2g), h𝒇 = f(L/D)V²/(2g), dan hₒ = KₒV²/(2g); hL = hₑ + h𝒇 + hₒ. Alternatif Manning untuk aliran seragam: h𝒇 = L[Sf], dengan Sf = (nV/R^(2/3))² dan R = A/P; jangan menjumlahkan metode Darcy dan Manning pada ruas sama. Langkah: 1) tentukan Q, luas, dan V; 2) pilih koefisien serta metode gesek; 3) jumlahkan kehilangan. D, R, dan g harus positif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Laras penuh D = 1,00 m, L = 20 m, Q = 1,00 m³/s, f = 0,025, Kₑ = 0,5, Kₒ = 1,0. A = 0,785 m²; V = 1,27 m/s; V²/(2g) = 0,082 m. Maka hₑ = 0,041 m, h𝒇 = 0,025(20/1)(0,082) = 0,041 m, hₒ = 0,082 m, sehingga hL = 0,164 m. Domain valid: D, g, dan A positif. Latihan: hitung hL untuk L = 30 m dan f = 0,030 dengan data lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien contoh bersifat ilustratif, bukan nilai wajib untuk semua inlet atau outlet.</p>
<h4>Keterkaitan</h4>
<p>Kehilangan energi dan muka air hilir digunakan memperoleh HW pada Subbab B dan menguji energi pada Subbab E.</p>

</details>

<details>
<summary><h3>D. Perancangan tembok sayap (wingwall), apron, dan pelindung dasar hilir</h3></summary>

<p><strong>Catatan:</strong> Rancang transisi aliran dan perlindungan gerusan; verifikasi stabilitas geoteknik serta kekuatan struktur secara terpisah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Tetapkan konfigurasi awal wingwall, apron, dan perlindungan hilir untuk mengarahkan aliran serta mengurangi gerusan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selaraskan sayap dengan arah aliran masuk.</li>
<li>Lindungi dasar dari jet dan gerusan.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8 §8.1–8.5, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Wingwall adalah dinding pengarah pada mulut gorong-gorong; apron lantai pelindung dasar dekat outlet. V adalah kecepatan rerata, y kedalaman aliran, Fr = V/√(gy) bilangan Froude untuk saluran terbuka, dan D₅₀ ukuran median batu pelindung; satuan panjang m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Fr = V/√(gy), dengan g, y, dan akar positif. Fr membantu mengidentifikasi rezim aliran, tetapi tidak menentukan dimensi pelindung tunggal. Langkah: 1) petakan arah aliran dan kondisi tanah; 2) susun wingwall agar transisi tidak menyempit mendadak; 3) tetapkan apron dan perlindungan berdasarkan kecepatan, kedalaman, material dasar, serta kriteria desain; 4) periksa kestabilan, sambungan, dan gerusan di ujung pelindung. Gunakan metode sizing batu yang disahkan untuk lokasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Outlet mengalirkan V = 2,0 m/s dengan y = 0,50 m. Fr = 2,0/√(9,81 × 0,50) = 0,90; penyebut √4,905 = 2,21 m/s positif, sehingga aliran subkritis pada penampang yang diasumsikan. Nilai ini belum cukup menetapkan D₅₀ atau panjang apron. Latihan: hitung Fr untuk V = 3,0 m/s dan y = 0,30 m, lalu jelaskan data tambahan sebelum sizing pelindung.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan dimensi final; ukuran apron dan batu bergantung kondisi tanah, debit, kecepatan, serta standar berlaku.</p>
<h4>Keterkaitan</h4>
<p>Geometri persilangan memengaruhi koefisien masuk dan aliran hilir; Subbab E memeriksa kapasitas setelah konfigurasi ditetapkan.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan kapasitas gorong-gorong terhadap debit rencana dan faktor sumbatan</h3></summary>

<p><strong>Catatan:</strong> Bandingkan kapasitas efektif dengan debit rencana dan evaluasi kenaikan muka air akibat sampah, sedimen, atau penyempitan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pastikan gorong-gorong melewatkan debit rencana tanpa melampaui HW yang diizinkan, pada kondisi bersih dan tersumbat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bandingkan kapasitas bersih dan efektif.</li>
<li>Uji sumbatan serta jalur limpasan aman.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8 §8.1–8.5 dan Bab 11 §11.5, ISBN 978-1-4987-5058-5; Badan Standardisasi Nasional (2016), <em>SNI 2415:2016 Tata Cara Perhitungan Debit Banjir Rencana</em>, ketentuan perhitungan debit banjir rencana, ISBN tidak dicantumkan pada data rujukan terverifikasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Qd adalah debit rencana (m³/s); Qkap kapasitas hidraulik (m³/s); β fraksi luas bukaan tersumbat, 0 ≤ β &lt; 1; dan Aef = (1 − β)A pendekatan luas efektif. HWmaks adalah batas HW menurut elevasi jalan, risiko, dan kriteria proyek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan bukaan terendam, Q = CdAef√(2gΔH), dengan Cd koefisien debit dan ΔH beda tinggi energi positif. Rumus ini tidak menggantikan analisis aliran dalam laras atau kurva inlet/outlet. Langkah: 1) hitung Qd dan kapasitas bersih dengan kontrol sesuai; 2) tetapkan β dari skenario pemeliharaan dan material terbawa; 3) hitung ulang muka air dan kapasitas, lalu pastikan Qkap ≥ Qd dan HW ≤ HWmaks. Jangan gunakan akar bila ΔH ≤ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bukaan A = 1,00 m², Cd = 0,62, ΔH = 0,50 m, dan sumbatan β = 0,20. Aef = (1 − 0,20)1,00 = 0,80 m²; Qkap = 0,62 × 0,80 × √(2 × 9,81 × 0,50) = 1,55 m³/s. Aef positif, β berada dalam domain, dan radikan 9,81 m²/s² positif. Jika Qd = 1,40 m³/s, rasio kapasitas/debit = 1,11, tetapi HW dan kontrol tetap harus diverifikasi. Latihan: hitung Qkap untuk β = 0,35 dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Faktor sumbatan ditetapkan dari risiko lokasi dan rencana pemeliharaan; tidak ada nilai β universal.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan kontrol aliran, muka air, kehilangan energi, dan perlindungan persilangan untuk keputusan kapasitas serta pemeliharaan.</p>

</details>
</details>

<details>
<summary><h2>Bab 13: Bangunan Pelengkap: Pertemuan Saluran, Terjunan, dan Sifon</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan hidraulika dan tata letak bangunan pelengkap drainase. Dimensi akhir wajib diverifikasi terhadap debit rencana, kondisi tapak, material, standar setempat, serta kebutuhan operasi dan pemeliharaan.</p>

<details>
<summary><h3>A. Hidraulika pertemuan saluran (junction) dan sudut sambungan untuk meminimalkan kehilangan energi</h3></summary>

<p><strong>Catatan:</strong> Fokus pemeriksaan ialah kesinambungan debit, arah momentum, muka air, dan kehilangan energi saat aliran bergabung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan tata letak pertemuan dan kehilangan energi lokal sehingga muka air hilir tetap di bawah elevasi yang diizinkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Samakan datum elevasi dan debit pada semua cabang.</li>
<li>Evaluasi sudut masuk, rasio debit, dan geometri.</li>
<li>Periksa muka air, pusaran, serta risiko sedimentasi.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Junction ialah simpul pertemuan saluran; Q ialah debit (m³/s), V kecepatan rata-rata (m/s), z elevasi dasar (m), y kedalaman (m), dan hₗ kehilangan energi lokal (m). Sudut θ diukur antara arah aliran masuk dan sumbu saluran keluar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kontinuitas ΣQmasuk = ΣQkeluar. Kehilangan lokal diperkirakan hₗ = K Vref²/(2g), dengan g = 9,81 m/s² dan K dari geometri atau acuan teruji; penyebut positif. Langkah: susun debit, pilih sudut dan bentuk transisi, lalu hitung profil muka air dengan kehilangan simpul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua cabang 0,20 dan 0,30 m³/s bergabung; Vref = 1,5 m/s dan K = 0,25 memberi hₗ = 0,25(1,5²)/(2×9,81) = 0,029 m. Domain valid karena g positif; debit keluar 0,50 m³/s. Latihan: hitung hₗ untuk K = 0,40 dan Vref = 1,2 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini memberi pemeriksaan konseptual simpul, bukan kurva K khusus produk atau desain rinci jaringan. Pemodelan jaringan dan optimasi sistem dibahas terpisah pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Prinsip kontinuitas pada simpul menjadi dasar mengendalikan energi di bangunan terjunan pada Subbab B.</p>
</details>

<details>
<summary><h3>B. Perancangan bangunan terjunan (drop structure) pada medan berlereng curam</h3></summary>

<p><strong>Catatan:</strong> Pemeriksaan difokuskan pada beda elevasi, disipasi energi, kedalaman aliran, serta perlindungan dasar dan tebing dari gerusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan tinggi jatuh dan pengaman hilir agar aliran melewati lereng tanpa gerusan yang melampaui batas desain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ukur beda elevasi serta debit desain.</li>
<li>Pilih tipe terjunan sesuai ruang dan kondisi tanah.</li>
<li>Rancang kolam olak, apron, dan perlindungan tebing.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Terjunan menurunkan elevasi dasar secara terkendali. Δz ialah beda tinggi (m), Q debit (m³/s), V kecepatan (m/s), dan hₗ energi yang didisipasikan (m); g = 9,81 m/s².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Energi tersedia secara pendekatan: Δz = hₗ + Δ(V²/2g) + Δy. Semua suku panjangnya meter; g positif. Langkah: tentukan debit dan elevasi, hitung energi serta kondisi hilir, lalu pilih geometri disipasi dan verifikasi gerusan, stabilitas, serta limpasan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Δz = 1,20 m, Vmasuk = 1,0 m/s, Vkeluar = 1,5 m/s, dan Δy = 0,10 m, hₗ = 1,20 − (1,5²−1,0²)/(2×9,81) − 0,10 = 1,20 − 0,064 − 0,10 = 1,036 m. Nilai positif dan semua besaran berdimensi panjang. Latihan: ulangi untuk Δz = 0,80 m dan Vkeluar = 2,0 m/s, dengan data lain sama.</p>
<h4>Batas Cakupan</h4>
<p>Contoh adalah neraca energi awal, bukan penentuan dimensi kolam olak atau analisis struktur. Detail konstruksi, geoteknik, dan pengendalian banjir dibahas pada Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Setelah energi dikendalikan secara vertikal, Subbab C memeriksa kehilangan energi akibat perubahan arah secara horizontal.</p>
</details>

<details>
<summary><h3>C. Analisis kehilangan tinggi tekan pada saluran berubah arah (belokan saluran)</h3></summary>

<p><strong>Catatan:</strong> Fokus pemeriksaan ialah kehilangan lokal pada belokan dan kecukupan elevasi energi untuk debit serta kondisi aliran yang direncanakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung tinggi kehilangan pada belokan agar garis energi dan muka air desain dapat diperiksa terhadap kapasitas saluran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Catat sudut belok, radius, dan perubahan luas.</li>
<li>Tentukan kecepatan acuan serta koefisien kehilangan.</li>
<li>Periksa aliran sekunder, endapan, dan freeboard.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7, ISBN 978-1-4987-5058-5; Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, prinsip aliran terbuka dan aliran berubah cepat, ISBN 978-0-07-085906-7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tinggi tekan kecepatan ialah V²/(2g); hₗ menyatakan kehilangan lokal (m), K koefisien tanpa satuan, dan V kecepatan acuan (m/s). Sudut belokan dan radius pusat menentukan geometri yang memengaruhi K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>hₗ = K V²/(2g), dengan K nonnegatif dan g positif; luas aliran harus bukan nol agar V = Q/A terdefinisi. Langkah: hitung V dari Q/A, pilih K yang sesuai geometri dan rezim, lalu kurangi energi total hilir sebesar hₗ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Belokan memiliki Q = 0,45 m³/s, A = 0,60 m², K = 0,30; V = 0,75 m/s dan hₗ = 0,30(0,75²)/(2×9,81) = 0,0086 m. A dan g positif sehingga perhitungan terdefinisi. Latihan: untuk V = 1,4 m/s dan K = 0,50, hitung hₗ.</p>
<h4>Batas Cakupan</h4>
<p>Koefisien harus dipilih dari acuan yang cocok dengan bentuk dan kondisi aliran; nilai contoh bukan standar universal. Desain jaringan dan simulasi rinci berada di luar cakupan, termasuk Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan kehilangan belokan melengkapi neraca energi Subbab B dan membantu menilai kehilangan pada lintasan sifon Subbab D.</p>
</details>

<details>
<summary><h3>D. Perancangan sifon terbalik (inverted siphon) saat melintasi utilitas atau sungai</h3></summary>

<p><strong>Catatan:</strong> Pemeriksaan mencakup kapasitas, tekanan, kehilangan energi, sedimentasi, akses pembersihan, serta perlindungan pada lintasan bawah utilitas atau sungai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai apakah sifon dapat mengalirkan debit rencana dengan kehilangan energi yang tersedia dan tetap aman terhadap tekanan serta sumbatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan profil, panjang, diameter, dan elevasi lintasan.</li>
<li>Hitung kehilangan gesek dan kehilangan lokal.</li>
<li>Periksa tekanan, pengurasan, ventilasi, dan akses pembersihan.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 6, ISBN 978-0-07-135471-4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sifon terbalik ialah pipa tertutup yang turun lalu naik untuk melewati penghalang. D ialah diameter dalam (m), L panjang (m), f faktor gesek Darcy, ΣK jumlah koefisien lokal, dan V kecepatan (m/s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>hL = [f(L/D) + ΣK]V²/(2g), dengan D lebih besar dari nol, g positif, dan aliran penuh. Langkah: tetapkan garis energi tersedia, hitung V = 4Q/(πD²) lalu hL, dan verifikasi tekanan, sedimentasi, struktur, serta akses pemeliharaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk D = 0,60 m, L = 40 m, f = 0,020, ΣK = 2,0, dan V = 1,0 m/s, hL = [0,020(40/0,60)+2](1²)/(2×9,81) = 0,170 m. D positif dan pipa diasumsikan penuh. Latihan: hitung hL bila V = 1,5 m/s dan data lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menguji kehilangan energi, bukan desain tekanan transien, fondasi, daya apung, atau perlindungan sungai. Aspek struktur dan pemodelan lintas utilitas perlu koordinasi tersendiri, termasuk lingkup Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan kehilangan belokan dari Subbab C dengan kebutuhan akses inspeksi yang dirinci pada Subbab E.</p>
</details>

<details>
<summary><h3>E. Perencanaan bak inspeksi (manhole) dan jarak maksimum pemasangannya</h3></summary>

<p><strong>Catatan:</strong> Fokus pemeriksaan ialah lokasi akses, perubahan geometri, keselamatan pekerja, dan jarak yang memungkinkan inspeksi serta pembersihan efektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan lokasi dan jarak bak inspeksi yang dapat dioperasikan aman serta memenuhi batas standar dan kemampuan peralatan pemeliharaan setempat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tempatkan pada simpang, perubahan arah, kemiringan, atau diameter.</li>
<li>Sesuaikan jarak dengan alat inspeksi dan pembersihan.</li>
<li>Periksa akses, keselamatan, kedap air, dan elevasi tutup.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 6, ISBN 978-1-4987-5058-5; Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014, Lampiran I, kriteria hidrolika serta operasi dan pemeliharaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bak inspeksi ialah ruang akses pada jaringan tertutup untuk pemeriksaan dan pemeliharaan. Lm ialah jarak antarbak (m), Q debit (m³/s), dan D diameter saluran (m); jarak maksimum ditetapkan oleh standar dan kondisi operasi, bukan satu nilai universal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ruas lurus, Lm ≤ Lmaks yang ditetapkan otoritas atau kemampuan peralatan; syaratnya Lmaks positif dan sesuai jenis saluran. Langkah: tandai simpul/perubahan geometri, terapkan batas jarak setempat, lalu verifikasi akses kendaraan, keselamatan ruang terbatas, dan kemampuan pembersihan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ruas lurus 120 m memakai batas proyek 60 m; jumlah interval = pembulatan ke atas 120/60 = 2, sehingga diperlukan bak di kedua ujung dan satu di tengah, berjarak 60 m. Pembagi positif; batas 60 m adalah asumsi proyek, bukan angka universal. Latihan: tentukan jumlah interval untuk ruas 175 m dengan batas 50 m.</p>
<h4>Batas Cakupan</h4>
<p>Jarak maksimum wajib mengikuti ketentuan otoritas, diameter, alat kerja, dan risiko tapak; bab ini tidak menetapkan angka nasional tunggal. Desain struktur bak, keselamatan kerja terperinci, dan manajemen jaringan berada di luar cakupan Buku 17–21.</p>
<h4>Keterkaitan</h4>
<p>Akses bak inspeksi memastikan sifon dan belokan pada Subbab C–D dapat diperiksa, dibersihkan, serta dipelihara secara berkala.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Pengenalan Bangunan Pengatur Aliran dan Tampungan Sementara</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengenalkan prinsip hidraulika dan pemeriksaan awal bangunan pengatur aliran serta tampungan sementara, bukan desain konstruksi.</p>

<details>
<summary><h3>A. Prinsip dasar pengurangan debit puncak melalui penahanan sementara (detention)</h3></summary>

<p><strong>Catatan:</strong> Periksa apakah tampungan menunda limpasan, mengurangi debit puncak, dan membatasi genangan sesuai batas desain.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hubungkan debit masuk, debit keluar, dan perubahan volume untuk menunjukkan pengurangan puncak hidrograf selama periode rancangan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan detention sementara dari retensi permanen.</li>
<li>Periksa hidrograf, kapasitas, elevasi, durasi, dan ruang bebas.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 7–8, §7.1–7.5 dan §8.1–8.12, ISBN 978-0-07-135471-4; Suripin, 2004, <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Detention menahan limpasan sementara sebelum dilepas melalui outlet; retensi mempertahankan air lebih lama atau permanen. Qᵢ = debit masuk, Qₒ = debit keluar (m³/s), S = volume tampungan (m³), dan t = waktu (s).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Persamaan kontinuitas: dS/dt = Qᵢ − Qₒ; untuk selang waktu, ΔS ≈ [(Qᵢ,awal + Qᵢ,akhir − Qₒ,awal − Qₒ,akhir)/2] Δt. Gunakan Δt lebih dari nol dan debit dalam m³/s; integrasikan hidrograf, cari S maksimum, lalu periksa elevasi dan outlet.</p>

<h4>Contoh &amp; latihan</h4>
<p>Selama 10 menit, Qᵢ rata-rata 0,30 m³/s dan Qₒ 0,12 m³/s; ΔS = (0,30 − 0,12) × 600 = 108 m³. Δt positif dan debit masuk melebihi debit keluar, sehingga volume bertambah; latihan: hitung ΔS bila Qᵢ 0,22 dan Qₒ 0,10 m³/s selama 8 menit.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini membahas neraca volume dan respons hidrograf, bukan pemodelan hujan-limpasan, periode ulang, mutu air, atau desain struktur rinci.</p>

<h4>Keterkaitan</h4>
<p>Neraca tampungan menjadi dasar pemilihan pelimpah dan pengendali outlet pada subbab B dan C.</p>

</details>

<details>
<summary><h3>B. Perancangan ambang pelimpah samping (side weir) dan ambang melintang</h3></summary>

<p><strong>Catatan:</strong> Periksa kapasitas limpasan, elevasi mercu, panjang efektif, dan kondisi aliran pendekat pada muka air rancangan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Perkirakan kapasitas ambang dan geometri awal agar aliran berlebih dialihkan tanpa mengganggu saluran utama.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bedakan ambang samping dan ambang melintang.</li>
<li>Periksa elevasi mercu, aliran pendekat, kontraksi, dan hilir.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W., 2018, <em>Urban Drainage</em>, edisi ke-4, Bab 8, §8.1–8.5, ISBN 978-1-4987-5058-5; Chow, V. T., 1959, <em>Open-Channel Hydraulics</em>, pembahasan prinsip dasar aliran terbuka dan aliran berubah, ISBN 978-0-07-085906-7.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ambang samping melimpaskan air melalui sisi saluran; ambang melintang berada melintasi saluran. Untuk estimasi ambang tajam, Qw = (2/3) Cd L √(2g) H³ᐟ²; Qw dalam m³/s, L dan H dalam m, g = 9,81 m/s², dan Cd tanpa satuan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus merupakan pendekatan untuk aliran bebas dengan geometri dan koefisien sesuai; H harus positif dan radikan 2g tidak negatif. Tentukan muka air dan mercu, hitung H serta L efektif, lalu verifikasi kapasitas terhadap kondisi aliran pendekat dan hilir.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ambang melintang tajam memiliki Cd = 0,62, L = 1,0 m, dan H = 0,20 m; Qw = (2/3)(0,62)(1,0)√(19,62)(0,20)³ᐟ² ≈ 0,164 m³/s. H positif dan radikan positif; latihan: hitung Qw untuk L = 1,5 m dan H = 0,15 m dengan Cd sama.</p>

<h4>Batas Cakupan</h4>
<p>Estimasi awal ini bukan desain akhir untuk aliran berubah sepanjang mercu, aliran tenggelam, erosi, atau struktur beton.</p>

<h4>Keterkaitan</h4>
<p>Ambang mengatur limpasan tampungan, sedangkan subbab C membahas pelepasan melalui orifis dan katup.</p>

</details>

<details>
<summary><h3>C. Pengaturan aliran keluar dengan pelat lubang (orifice) dan katup searah (flap valve)</h3></summary>

<p><strong>Catatan:</strong> Periksa kapasitas outlet, beda tinggi energi, kondisi terendam, dan fungsi katup pencegah aliran balik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Perkirakan debit orifice pada muka air tertentu dan periksa flap valve saat muka air hilir naik.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan luas bukaan dan beda tinggi energi.</li>
<li>Periksa kehilangan, sumbatan, dan penutupan katup saat aliran balik.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W., 2018, <em>Urban Drainage</em>, edisi ke-4, Bab 8, §8.1–8.5, ISBN 978-1-4987-5058-5; Suripin, 2004, <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Orifice ialah bukaan pengendali pada dinding atau pelat; flap valve mengizinkan aliran keluar dan membatasi aliran balik. Q = Cd A √(2gΔh), dengan A (m²), Δh (m), Q (m³/s), dan Cd tanpa satuan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Rumus orifice mengasumsikan aliran bertekanan dengan beda tinggi energi positif; Δh harus lebih dari nol dan radikan 2gΔh tidak negatif. Ukur bukaan, tentukan beda tinggi hulu-hilir, hitung debit dengan Cd sesuai, lalu cek kehilangan, akses pembersihan, dan gerak katup.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pelat memiliki diameter 0,10 m, Cd = 0,62, dan Δh = 0,40 m; A = π(0,10)²/4 = 0,00785 m², sehingga Q = 0,62(0,00785)√(2×9,81×0,40) ≈ 0,0137 m³/s. Δh dan radikan positif; latihan: hitung Q untuk diameter 0,08 m dan Δh 0,25 m.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan tidak menentukan koefisien aktual, beban katup, ketahanan korosi, atau sambungan; pemilihan komponen memerlukan data pabrikan dan standar.</p>

<h4>Keterkaitan</h4>
<p>Outlet melengkapi analisis volume detention subbab A dan tata letak kolam subbab E.</p>

</details>

<details>
<summary><h3>D. Perhitungan volume tampungan awal dengan metode volume sederhana untuk perumahan</h3></summary>

<p><strong>Catatan:</strong> Estimasikan volume awal dari luas daerah, koefisien limpasan, kedalaman hujan, dan volume pelepasan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Taksir volume tampungan awal perumahan dalam meter kubik dengan asumsi eksplisit sebelum analisis hidrograf rinci.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan luas tangkapan dan koefisien limpasan.</li>
<li>Samakan satuan; kurangi volume keluar hanya bila teruji.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 7–8, §7.1–7.5 dan §8.1–8.12, ISBN 978-0-07-135471-4; Chow, V. T., Maidment, D. R., &amp; Mays, L. W., 1988, <em>Applied Hydrology</em>, Bab 13–15, ISBN 0-07-010810-2.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Metode volume sederhana memperkirakan limpasan dari koefisien limpasan, luas tangkapan, dan kedalaman hujan. Vᵢ = C P A, dengan Vᵢ (m³), C tanpa satuan, P (m), dan A (m²); Vₒ ialah volume keluar selama periode yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan tampungan bersih Vₛ = max(0, C P A − Vₒ); satuan harus konsisten dan P serta A tidak negatif. Tetapkan batas daerah, pilih C dan hujan rancangan, hitung Vᵢ, lalu kurangi Vₒ hanya jika kapasitas outlet dan waktunya diketahui.</p>

<h4>Contoh &amp; latihan</h4>
<p>Perumahan 2,5 ha (25.000 m²) menerima hujan 45 mm dengan C = 0,60; Vᵢ = 0,60×0,045×25.000 = 675 m³. Jika pelepasan terverifikasi selama kejadian 150 m³, Vₛ = 525 m³; semua masukan nonnegatif. Latihan: hitung Vₛ untuk A = 1,5 ha, P = 50 mm, C = 0,60, dan Vₒ = 100 m³.</p>

<h4>Batas Cakupan</h4>
<p>Metode ini tidak menangkap urutan hujan, perubahan debit, infiltrasi rinci, atau hubungan elevasi-volume, dan tidak menggantikan pemodelan hidrologi.</p>

<h4>Keterkaitan</h4>
<p>Volume awal memberi ukuran konseptual kolam; subbab E menghubungkannya dengan tata letak, inlet, outlet, dan pelimpah darurat.</p>

</details>

<details>
<summary><h3>E. Tata letak kolam retensi konvensional dan saluran pelimpah darurat</h3></summary>

<p><strong>Catatan:</strong> Periksa inlet, zona tampungan, outlet, akses pemeliharaan, dan jalur limpasan berlebih yang aman.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Susun skema awal kolam dan pelimpah darurat untuk mengendalikan aliran utama serta mengarahkan limpasan berlebih.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Atur inlet, outlet, akses, ruang bebas, dan perlindungan tebing.</li>
<li>Arahkan pelimpah darurat ke jalur aman.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 7–8, §7.1–7.5 dan §8.1–8.12, ISBN 978-0-07-135471-4; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W., 2018, <em>Urban Drainage</em>, edisi ke-4, Bab 6, §6.1–6.2, dan Bab 8, §8.1–8.5, ISBN 978-1-4987-5058-5.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kolam retensi konvensional menampung air hujan dengan elevasi operasi dan pelepasan terencana; pelimpah darurat membawa aliran di atas kapasitas desain utama. V = volume (m³), z = elevasi (m), dan Q = debit (m³/s).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk cekungan dengan luas permukaan berubah, volume antarelevasi dapat dihitung dengan pendekatan trapesium: ΔV ≈ (A₁ + A₂)Δz/2; A₁ dan A₂ dalam m², Δz positif dalam m. Tetapkan elevasi dasar dan muka air, hitung kurva elevasi-volume, lalu tata inlet, outlet, serta limpasan darurat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Antara dua elevasi berjarak Δz = 0,50 m, luas permukaan berubah dari 600 menjadi 900 m²; ΔV ≈ (600 + 900)×0,50/2 = 375 m³. Jarak elevasi positif dan luas tidak negatif; latihan: hitung ΔV bila luas 450 dan 700 m² dengan Δz = 0,40 m.</p>

<h4>Batas Cakupan</h4>
<p>Bagian ini tidak menetapkan dimensi saluran, stabilitas tanggul, kapasitas banjir ekstrem, keselamatan publik, atau izin lingkungan.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan volume subbab D dengan prinsip detention, ambang, dan outlet subbab A sampai C.</p>

</details>
</details>

<details>
<summary><h2>Bab 15: Penyusunan Tata Letak Jaringan dan Profil Memanjang Saluran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun jaringan dan profil; hujan rencana, desain rinci, banjir, dan konstruksi tidak dibahas.</p>

<details>
<summary><h3>A. Penetapan arah aliran jaringan mengikuti kontur jalan dan gravitasi alami</h3></summary>

<p><strong>Catatan:</strong> Periksa arah aliran terhadap elevasi, koridor jalan, dan titik buang tersedia.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan arah ruas dan titik buang agar aliran gravitasi tidak berbalik atau berakhir terlalu tinggi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan kontur dan elevasi survei berdatum.</li>
<li>Telusuri jalan, cekungan, punggung, dan titik buang.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 6 §6.1–6.2, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 2, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Elevasi dasar saluran z_b dan tanah z_g dalam meter terhadap datum proyek; S₀ = Δz_b/L dalam m/m. Arah hilir mengikuti energi potensial lebih tinggi menuju lebih rendah, dengan mempertimbangkan penerima.</p>

<h4>Rumus &amp; prosedur</h4>
<p>S₀ = (z_b,hulu − z_b,hilir)/L; aliran gravitasi mensyaratkan S₀ positif. Langkah: 1) susun elevasi jalan; 2) pilih jalur dengan galian dan konflik utilitas wajar; 3) uji kemiringan dan muka air hilir. L wajib lebih dari nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jalan 240 m memiliki elevasi dasar 102,40 m di hulu dan 101,92 m di hilir. S₀ = (102,40 − 101,92)/240 = 0,0020 m/m; hasil positif menunjukkan arah turun, dan penyebut 240 m tidak nol. Latihan: hitung S₀ untuk beda elevasi 0,36 m sepanjang 180 m.</p>

<h4>Batas Cakupan</h4>
<p>Subbab menetapkan geometri awal, bukan debit, dimensi, atau optimasi hidraulik; Buku 17–21 membahas analisis dan desain lanjutan.</p>

<h4>Keterkaitan</h4>
<p>Arah aliran menjadi dasar identitas simpul, ruas, dan sub-daerah tangkapan pada Subbab B.</p>

</details>

<details>
<summary><h3>B. Penomoran simpul, ruas saluran, dan pembagian sub-daerah tangkapan</h3></summary>

<p><strong>Catatan:</strong> Pastikan identitas objek konsisten pada peta, tabel, profil, dan berkas survei.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghubungkan simpul dan ruas dengan luas tangkapan serta aliran masuk yang terlacak dari hulu ke hilir.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Nomori simpul mengikuti aliran ke hilir.</li>
<li>Kodekan ruas dan bagi tangkapan menurut topografi.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 6 §6.1–6.2, ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 6 §6.1–6.10, ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Simpul J adalah pertemuan, perubahan arah, atau titik kontrol; ruas R menghubungkan simpul berurutan. Luas Aᵢ dalam hektare atau meter persegi, debit Qᵢ dalam m³/s; pertahankan satu sistem satuan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>A_total = ΣAᵢ untuk poligon tangkapan tidak tumpang tindih. Langkah: 1) tetapkan outlet dan urutkan simpul ke hulu; 2) kodekan ruas J awal–J akhir; 3) gambar batas, catat luas dan ruas penerima. Luas tiap poligon harus positif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Tiga sub-daerah seluas 1,2 ha, 0,8 ha, dan 1,5 ha menghasilkan A_total = 1,2 + 0,8 + 1,5 = 3,5 ha = 35.000 m². Nilai positif dan poligon terpisah memenuhi domain penjumlahan. Latihan: hitung luas total bila tambahan tangkapan 0,65 ha.</p>

<h4>Batas Cakupan</h4>
<p>Pembagian mencatat kontribusi spasial, bukan koefisien limpasan, hujan, atau debit banjir; analisis Buku 17–21 menyediakan inputnya.</p>

<h4>Keterkaitan</h4>
<p>Identitas ruas dan luas tangkapan menjadi masukan rekap kapasitas Subbab C.</p>

</details>

<details>
<summary><h3>C. Penyusunan tabel perhitungan kapasitas jaringan dari hulu ke hilir</h3></summary>

<p><strong>Catatan:</strong> Pastikan debit ruas mencakup kontribusi lokal dan seluruh aliran dari hulu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyajikan debit rencana, kapasitas, dan sisa kapasitas setiap ruas hingga titik buang.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Urutkan ruas dan rekap debit lokal serta hulu.</li>
<li>Bandingkan kapasitas hidraulik dengan debit rencana.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 6 §6.1–6.10, ISBN 978-0-07-135471-4; Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014, Lampiran I, Kriteria Hidrolika—rumus Manning, ISBN tidak dicantumkan pada peraturan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q_r adalah debit rencana, Q_k kapasitas, dan Q_h debit terakumulasi dari hulu, semuanya dalam m³/s. Saluran terbuka: A luas basah (m²), R_h = A/P jari-jari hidraulik (m), S₀ kemiringan dasar (m/m), n koefisien Manning.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Q_k = (1/n) A R_h^(2/3) S₀^(1/2); syarat n lebih dari nol, A lebih dari nol, R_h lebih dari nol, dan S₀ tidak negatif. Langkah: 1) jumlahkan debit hulu dan lokal; 2) hitung Q_k; 3) catat margin Q_k − Q_r. Pastikan asumsi aliran seragam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk A = 0,80 m², R_h = 0,40 m, S₀ = 0,0025, dan n = 0,015, Q_k = (1/0,015)(0,80)(0,40)^(2/3)(0,0025)^(1/2) ≈ 1,45 m³/s. Semua besaran domain positif; jika Q_r = 0,90 m³/s, margin ≈ 0,55 m³/s. Latihan: hitung margin bila Q_r = 1,08 m³/s.</p>

<h4>Batas Cakupan</h4>
<p>Tabel merangkum kapasitas geometri asumsi, bukan profil aliran, kehilangan energi, atau desain inlet; Buku 17–21 menyediakan analisis lanjutan.</p>

<h4>Keterkaitan</h4>
<p>Pasangkan rekap kapasitas dengan elevasi tanah, dasar, dan muka air pada profil Subbab D.</p>

</details>

<details>
<summary><h3>D. Penggambaran profil memanjang (long section) elevasi tanah, dasar, dan muka air</h3></summary>

<p><strong>Catatan:</strong> Periksa hubungan jarak, elevasi, kedalaman, dan perubahan geometri sepanjang saluran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menampilkan elevasi tanah, dasar, muka air, simpul, dan perubahan ruas pada profil berskala.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan datum vertikal dan stasiun jarak seragam.</li>
<li>Tandai elevasi dan perubahan geometri saluran.</li>
<li><strong>Sumber:</strong> Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, bagian prinsip dasar aliran terbuka, aliran seragam, dan aliran berubah lambat, ISBN 978-0-07-085906-7; Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5, ISBN 978-1-4987-5058-5.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Stasiun x dalam meter sepanjang saluran; z_g adalah elevasi tanah, z_b dasar, dan z_w muka air, semuanya terhadap datum sama. Kedalaman y = z_w − z_b harus positif.</p>

<h4>Rumus &amp; prosedur</h4>
<p>z_b(x) = z_b,0 − S₀x untuk ruas lurus berkemiringan tetap; y(x) = z_w(x) − z_b(x). Langkah: 1) susun stasiun dan elevasi survei; 2) plot dasar dan tanah; 3) tambahkan muka air hasil analisis hidraulik. x bertambah ke hilir; jarak ruas tidak boleh nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dasar hulu 100,80 m; pada jarak 120 m dan S₀ = 0,0015, z_b = 100,80 − (0,0015 × 120) = 100,62 m. Jika z_w = 101,02 m, y = 0,40 m; jarak positif dan kedalaman lebih dari nol. Latihan: hitung z_b setelah 200 m pada S₀ = 0,0012 dari elevasi awal 99,50 m.</p>

<h4>Batas Cakupan</h4>
<p>Profil mengoordinasikan dan memeriksa desain, bukan menetapkan muka air tanpa model; pemodelan dan konstruksi tercakup Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Profil menunjukkan perubahan dasar dan kondisi hilir untuk pemeriksaan sambungan Subbab E.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan sambungan elevasi antar-ruas (crown-to-crown) dan titik buang akhir</h3></summary>

<p><strong>Catatan:</strong> Pastikan sambungan tidak menimbulkan hambatan, loncatan dasar tak terencana, atau outlet terendam tanpa evaluasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memeriksa kesesuaian elevasi mahkota dan penerimaan elevasi outlet serta muka air hilir.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Bandingkan mahkota, invert, diameter, dan penutup.</li>
<li>Catat elevasi outlet serta muka air penerima.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.) (2001), <em>Stormwater Collection Systems Design Handbook</em>, Bab 6 §6.1–6.10, ISBN 978-0-07-135471-4; Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014, Lampiran I, Kriteria Hidrolika dan Operasi &amp; Pemeliharaan, ISBN tidak dicantumkan pada peraturan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Elevasi crown z_c adalah bagian atas dalam pipa; untuk diameter dalam D, z_c = z_i + D, dengan z_i elevasi invert. Beda crown Δz_c = z_c,hulu − z_c,hilir dalam meter; z_rec muka air penerima dan z_o invert outlet menggunakan datum sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Δz_c = (z_i,hulu + D_hulu) − (z_i,hilir + D_hilir); nilai mendekati nol menunjukkan crown sejajar. Langkah: 1) samakan datum; 2) hitung crown dan beda invert; 3) bandingkan outlet dengan muka air penerima. D harus lebih dari nol; outlet terendam perlu evaluasi hidraulik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pipa hulu z_i = 98,20 m dan D = 0,60 m, sehingga z_c = 98,80 m. Pipa hilir z_i = 98,15 m dan D = 0,65 m, sehingga z_c = 98,80 m dan Δz_c = 0,00 m; diameter positif dan crown sejajar. Jika invert outlet 97,60 m serta muka air penerima 97,90 m, outlet terendam 0,30 m. Latihan: hitung Δz_c untuk pasangan z_i 96,4 m, D 0,5 m dan z_i 96,2 m, D 0,7 m.</p>

<h4>Batas Cakupan</h4>
<p>Pemeriksaan crown-to-crown menguji geometri, bukan kapasitas atau kehilangan energi; perlindungan outlet dan bangunan rinci tercakup Buku 17–21.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan menutup rangkaian dengan menguji profil D dan mengembalikan koreksi elevasi ke tabel C.</p>

</details>

  <details>
<summary><h3>F. Verifikasi elevasi muka air terhadap titik kritis persil dan utilitas kota</h3></summary>

<p><strong>Catatan:</strong> Pastikan HGL aman terhadap persil dan memenuhi jarak bebas utilitas yang berpotongan dengan saluran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Bandingkan HGL dengan elevasi persil dan utilitas untuk menentukan kelulusan menurut kriteria proyek.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Inventarisasi elevasi persil kritis, titik masuk, dan utilitas yang berpotongan atau sejajar.</li>
  <li>Periksa HGL debit rencana, jagaan proyek, jarak bebas, datum, dan satuan.</li>
  <li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018). <em>Urban Drainage</em>, edisi ke-4. Boca Raton: CRC Press / Taylor &amp; Francis. Bab 7: Hydraulics, §7.3–7.5. ISBN 978-1-4987-5058-5; Mays, L. W. (Ed.) (2001). <em>Stormwater Collection Systems Design Handbook</em>. New York: McGraw-Hill. Bab 6: Design of Storm Sewers, §6.1–6.10. ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Elevasi HGL mengacu datum vertikal bersama, dalam meter (m). z<sub>HGL</sub> adalah elevasi HGL (m); z<sub>kritis</sub> elevasi lantai atau ambang persil (m); F jagaan disyaratkan (m); C<sub>u</sub> jarak bebas vertikal aktual utilitas (m); C<sub>min</sub> jarak bebas minimum kriteria pemilik utilitas atau proyek (m). Pada saluran terbuka HGL berimpit dengan muka air; pada aliran bertekanan HGL menunjukkan tinggi piezometrik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Margin persil: M = z<sub>kritis</sub> − z<sub>HGL</sub> − F. Persyaratan terpenuhi jika M ≥ 0. Jarak bebas: C<sub>u</sub> = |z<sub>utilitas</sub> − z<sub>saluran, terdekat</sub>|; persyaratan terpenuhi jika C<sub>u</sub> ≥ C<sub>min</sub>, menurut definisi elevasi dan bagian saluran dalam kriteria proyek. Langkah: 1) tentukan titik kritis dan datum; 2) ambil z<sub>HGL</sub> dari profil debit rencana, hitung M dan C<sub>u</sub>; 3) bandingkan dengan F dan C<sub>min</sub>, dokumentasikan, lalu tinjau profil atau utilitas jika gagal. Pemeriksaan berlaku untuk debit dan batas hilir yang dianalisis; F dan C<sub>min</sub> ditetapkan proyek atau pemilik utilitas, bukan angka universal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada titik persil, z<sub>kritis</sub> = 102,65 m dan z<sub>HGL</sub> = 102,30 m. Jika F = 0,15 m, M = 102,65 − 102,30 − 0,15 = 0,20 m. Karena M ≥ 0, pemeriksaan lulus dengan sisa margin 0,20 m; elevasi memakai datum sama. HGL harus berasal dari debit rencana dan batas hilir yang diperiksa. Latihan: z<sub>kritis</sub> = 101,90 m, z<sub>HGL</sub> = 101,62 m, dan F = 0,20 m; hitung M dan tentukan apakah persyaratan terpenuhi.</p>

<h4>Batas Cakupan</h4>
<p>Subbab memeriksa HGL persil dan jarak bebas utilitas, bukan standar universal, survei, perlindungan, relokasi, genangan rinci, atau persetujuan aset.</p>

<h4>Keterkaitan</h4>
<p>Subbab meneruskan profil dan batas hilir E, menguji persil serta utilitas, lalu memasok koreksi desain berikutnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Kualitas Air Limpasan Perkotaan dan Pengendalian Pencemaran Awal</h2></summary>

<p><strong>Catatan:</strong> Nilai contoh bersifat ilustratif; desain akhir memerlukan data lokasi, ketentuan lingkungan, dan kriteria teknis berlaku.</p>

<details>
<summary><h3>A. Sumber dan karakteristik polutan limpasan perkotaan (TSS, BOD, COD, dan minyak-lemak)</h3></summary>

<p><strong>Catatan:</strong> Bahas asal polutan, indikator mutu, dan perhitungan beban berdasarkan konsentrasi serta debit limpasan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali empat indikator utama dan menghitung beban harian dari konsentrasi serta volume limpasan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>TSS berasal dari tanah, debu, korosi, dan sedimen jalan.</li>
<li>BOD, COD, dan minyak-lemak menunjukkan pencemar berbeda.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 2: Water quality, §2.1–2.7, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 3: Dasar-Dasar Penilaian Dampak Lingkungan, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>TSS adalah padatan tersuspensi total; BOD₅ adalah kebutuhan oksigen biokimia selama lima hari; COD adalah kebutuhan oksigen kimia. Konsentrasi dinyatakan dalam mg/L, debit Q dalam m³/s, dan beban M dalam kg/hari.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Beban harian: M = C × V × 10⁻³, dengan C dalam mg/L dan V dalam m³/hari; faktor 10⁻³ mengubah gram menjadi kilogram. Tentukan konsentrasi representatif, ukur volume kejadian, lalu hitung tiap parameter terpisah; tidak ada syarat akar atau penyebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk TSS 80 mg/L dan limpasan 500 m³/hari, M = 80 × 500 × 10⁻³ = 40 kg/hari. Satuan konsisten dan semua nilai positif; domain perhitungan terpenuhi. Latihan: hitung beban COD 45 mg/L pada 320 m³/hari.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan baku mutu, toksisitas, atau model kualitas air; sasaran mutu mengacu ketentuan lingkungan.</p>

<h4>Keterkaitan</h4>
<p>Karakteristik polutan menjadi dasar memahami perubahan konsentrasi selama hujan pada Subbab B.</p>

</details>

<details>
<summary><h3>B. Fenomena pencucian awal (first flush) pada tahap awal kejadian hujan</h3></summary>

<p><strong>Catatan:</strong> Nilai apakah beban pencemar awal melebihi porsi volume limpasan yang terbawa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rasio beban dan volume kumulatif serta menafsirkan kurva kejadian hujan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Jeda kering memungkinkan deposit menumpuk di permukaan.</li>
<li>First flush bergantung lokasi, parameter, dan metode sampling.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 2: Water quality, §2.1–2.7, ISBN 978-1-4987-5058-5; Akan, A. O., &amp; Houghtalen, R. J. (2003), <em>Urban Hydrology, Hydraulics, and Stormwater Quality: Engineering Applications and Computer Modeling</em>, Bab 7: Stormwater Quality, ISBN 978-0-471-43158-9.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>First flush adalah kecenderungan beban pencemar besar terangkut pada awal kejadian. Vᵣ adalah fraksi volume kumulatif dan Mᵣ fraksi beban kumulatif; keduanya tak berdimensi dan berada antara 0 dan 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk data interval, Vᵣ = ΣQᵢΔtᵢ/ΣQᵢΔtᵢ,total dan Mᵣ = ΣCᵢQᵢΔtᵢ/ΣCᵢQᵢΔtᵢ,total. Penyebut harus positif; ambil sampel berurutan, hitung volume dan beban tiap interval, lalu bandingkan Mᵣ dengan Vᵣ pada waktu sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam kejadian 100 m³, 20 m³ pertama membawa 12 kg TSS dari total 30 kg. Vᵣ = 20/100 = 0,20 dan Mᵣ = 12/30 = 0,40; penyebut positif, sehingga awal kejadian membawa porsi beban dua kali porsi volume. Latihan: hitung Mᵣ bila 15 kg dari 50 kg terbawa dalam 25% volume.</p>

<h4>Batas Cakupan</h4>
<p>First flush tidak selalu terjadi; optimasi tampungan dan pengolahan memerlukan perencanaan fasilitas serta data kejadian.</p>

<h4>Keterkaitan</h4>
<p>Distribusi beban kejadian membantu menjelaskan tekanan oksigen pada badan penerima di Subbab C.</p>

</details>

<details>
<summary><h3>C. Dampak pembuangan limpasan langsung terhadap oksigen terlarut badan air penerima</h3></summary>

<p><strong>Catatan:</strong> Hubungkan beban organik, kebutuhan oksigen, pencampuran, dan respons oksigen terlarut badan penerima.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memperkirakan kebutuhan oksigen teoritis dari BOD dan menjelaskan data yang diperlukan untuk menilai risiko.</p>

<h4>Poin bahasan</h4>
<ul>
<li>BOD terurai mengonsumsi oksigen terlarut.</li>
<li>Pencampuran mengencerkan konsentrasi, bukan menghilangkan beban.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 2: Water quality, §2.1–2.7, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 3: Dasar-Dasar Penilaian Dampak Lingkungan, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>DO adalah oksigen terlarut, dinyatakan dalam mg/L; BOD₅ adalah indikator kebutuhan oksigen biologis lima hari. Beban oksigen ekuivalen sederhana bukan prediksi langsung konsentrasi DO, yang juga dipengaruhi aliran dan reaerasi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Beban BOD₅: M = C × V × 10⁻³ kg/hari. Untuk campuran sesaat, Ccamp = (QᵣCᵣ + QₛCₛ)/(Qᵣ + Qₛ); penyebut harus lebih besar dari nol. Ukur aliran dan DO latar, hitung beban, lalu evaluasi pencampuran serta perubahan DO secara terukur.</p>

<h4>Contoh &amp; latihan</h4>
<p>Limpasan 0,02 m³/s dengan BOD₅ 30 mg/L membawa 0,02 × 30 × 86,4 = 51,84 kg/hari. Semua faktor positif; 86,4 mengubah mg/L·m³/s menjadi kg/hari. Angka ini beban, bukan penurunan DO. Latihan: hitung beban untuk 0,01 m³/s dan 20 mg/L.</p>

<h4>Batas Cakupan</h4>
<p>Prediksi defisit DO memerlukan geometri, debit penerima, suhu, reaerasi, waktu tinggal, dan kinetika deoksigenasi.</p>

<h4>Keterkaitan</h4>
<p>Risiko beban pencemar memperkuat kebutuhan menangkap sampah dan material sebelum pembuangan, sebagaimana dibahas di Subbab D.</p>

</details>

<details>
<summary><h3>D. Perancangan perangkap sampah kasar (bar screen) dan pemisah minyak-pasir</h3></summary>

<p><strong>Catatan:</strong> Bahas kapasitas hidraulik, pembersihan, dan keterbatasan pemisahan sampah, pasir, serta minyak.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memperkirakan luas bersih bukaan screen dan mengenali kebutuhan pemeliharaan pemisah minyak-pasir.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Screen kasar menahan benda besar, bukan padatan terlarut.</li>
<li>Ruang pasir mengurangi pengendapan di saluran hilir.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 8: Hydraulic structures &amp; flow controls, §8.1–8.5, ISBN 978-1-4987-5058-5; Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 6: Bangunan Pengontrolan Drainase Perkotaan, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Q adalah debit rencana dalam m³/s; v adalah kecepatan melalui luas bersih bukaan dalam m/s; Aₙ adalah luas bersih dalam m². Bar screen adalah kisi penahan sampah kasar, sedangkan pemisah minyak-pasir mengandalkan pengendapan dan pemisahan fase.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Luas bersih minimum Aₙ = Q/v, dengan v lebih besar dari nol. Tentukan debit puncak, pilih kecepatan desain sesuai pedoman setempat, lalu sediakan pengurangan luas akibat batang, akses pengerukan, bypass aman, dan tempat penampungan hasil pembersihan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk Q = 0,30 m³/s dan v = 0,60 m/s, Aₙ = 0,30/0,60 = 0,50 m². Penyebut positif dan satuan m³/s dibagi m/s menghasilkan m². Bila bukaan hanya 70% dari luas kotor, luas kotor = 0,50/0,70 = 0,714 m². Latihan: hitung luas bersih pada Q = 0,24 m³/s dan v = 0,80 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Desain konstruksi perlu memeriksa kehilangan tinggi, struktur, debit, korosi, keselamatan, akses, dan frekuensi pembersihan.</p>

<h4>Keterkaitan</h4>
<p>Unit prapengolahan memerlukan air hujan; pemeriksaan sambungan ilegal pada Subbab E melengkapi pengendalian.</p>

</details>

<details>
<summary><h3>E. Pemisahan tegas jaringan air hujan dari sambungan ilegal air limbah domestik</h3></summary>

<p><strong>Catatan:</strong> Identifikasi koneksi silang, buktikan sumber aliran cuaca kering, dan verifikasi tindakan koreksi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun pemeriksaan lapangan untuk menemukan indikasi air limbah domestik dan mencatat bukti sebelum perbaikan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Aliran cuaca kering pada saluran hujan perlu ditelusuri.</li>
<li>Warna atau bau saja tidak membuktikan sumber.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 9: Foul sewers, §9.1–9.4, serta Bab 10: Storm sewers, §10.1–10.2, ISBN 978-1-4987-5058-5; Kementerian Pekerjaan Umum RI (2014), Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan, Pasal 7 dan Lampiran I, ISBN tidak dicantumkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jaringan air hujan mengalirkan limpasan, sedangkan jaringan air limbah domestik mengalirkan buangan sanitasi. Koneksi silang adalah hubungan fisik atau aliran salah sambung; Qₖ adalah debit teramati, dalam L/s atau m³/s.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk aliran stabil, Qₖ = V/t, dengan waktu t lebih besar dari nol. Petakan titik aliran saat cuaca kering, telusuri dari hilir ke hulu melalui inspeksi dan uji aman yang disetujui, lalu perbaiki sambungan dan ulangi pemeriksaan saat kondisi sebanding.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bak ukur menampung 18 L dalam 30 s saat tidak hujan. Qₖ = 18/30 = 0,60 L/s = 0,00060 m³/s; waktu positif dan aliran terukur. Nilai ini mengindikasikan aliran yang harus ditelusuri, bukan bukti tunggal sambungan ilegal. Latihan: hitung debit bila 24 L terkumpul dalam 40 s.</p>

<h4>Batas Cakupan</h4>
<p>Uji pewarna, CCTV, atau pelacakan mengikuti prosedur keselamatan, persetujuan pemilik, dan ketentuan instansi berwenang.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan jaringan menjaga interpretasi mutu Subbab A–C dan mencegah beban sanitasi masuk prasarana Subbab D.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Aspek Geoteknik, Struktural, dan Bahan Konstruksi Saluran</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pemeriksaan awal saluran; nilai desain wajib diverifikasi terhadap data, standar, dan perhitungan insinyur berwenang.</p>

<details>
<summary><h3>A. Stabilitas dinding saluran terhadap tekanan tanah lateral dan tekanan air pori</h3></summary>

<p><strong>Catatan:</strong> Periksa tekanan tanah dan air, pembebanan, serta kestabilan dinding selama konstruksi dan layanan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan tekanan lateral rencana dan faktor keamanan awal terhadap geser serta guling berdasarkan parameter tanah dan muka air terukur.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi tanah, parameter kuat geser, dan muka air.</li>
<li>Periksa tekanan lateral, geser, guling, daya dukung, dan stabilitas global.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 6 §6.1–6.2, ISBN 978-1-4987-5058-5; Kementerian Pekerjaan Umum RI, 2014, Peraturan Menteri PU Nomor 12/PRT/M/2014, Pasal 7 dan Lampiran I, tanpa ISBN.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>σ′v ialah tegangan vertikal efektif, kPa; u ialah tekanan air pori, kPa; γ ialah berat isi, kN/m³; z ialah kedalaman, m; Ka dan K₀ ialah koefisien tekanan aktif dan diam. Gunakan parameter sesuai hasil penyelidikan geoteknik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk tanah datar tanpa kohesi, σ′h = Kσ′v dan σh = Kσ′v + u, dengan u = γw(z − zw) di bawah muka air zw. Rumus hanya berlaku pada asumsi tersebut; periksa z ≥ zw untuk komponen u, lalu integrasikan tekanan sepanjang dinding.</p>
<p>Urutan: 1) tetapkan stratifikasi, muka air, surcharge, dan kondisi drainase; 2) hitung distribusi tekanan tanah efektif serta tekanan air terpisah; 3) jumlahkan gaya dan momen, lalu verifikasi geser, guling, daya dukung, dan stabilitas global dengan kriteria proyek.</p>

<h4>Contoh &amp; latihan</h4>
<p>Tanah granular: γ = 18 kN/m³, Ka = 0,33, tinggi dinding H = 3 m; abaikan air dan surcharge. Tekanan dasar = 0,33 × 18 × 3 = 17,82 kPa; resultan segitiga = ½ × 17,82 × 3 = 26,73 kN/m. Domain: H positif dan tekanan meningkat linear.</p>
<p>Latihan: hitung tekanan dasar dan resultan per meter untuk γ = 19 kN/m³, Ka = 0,30, H = 2,5 m; nyatakan asumsi serta titik kerja resultan.</p>

<h4>Batas Cakupan</h4>
<p>Bab ini memberi pemeriksaan konseptual, bukan desain dinding atau penetapan parameter tanah; analisis lanjutan memerlukan dokumen terkait.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan tekanan air menjadi dasar subbab B untuk menilai risiko terangkatnya badan saluran.</p>

</details>

<details>
<summary><h3>B. Pencegahan gaya angkat (uplift) pada saluran beton di muka air tanah tinggi</h3></summary>

<p><strong>Catatan:</strong> Periksa keseimbangan gaya apung pada muka air tertinggi, termasuk saat saluran kosong atau belum tertimbun penuh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memastikan berat penahan dan pengamanan memenuhi faktor keamanan uplift proyek pada setiap tahap konstruksi.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gunakan muka air desain dan elevasi dasar terverifikasi.</li>
<li>Hitung gaya apung serta berat penahan efektif.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 6, §6.1–6.10, ISBN 978-0-07-135471-4; Suripin, 2004, <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, Bab 6, ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>U ialah gaya apung, kN; W ialah berat permanen penahan, kN; γw ialah berat isi air, umumnya 9,81 kN/m³; Vd ialah volume terdesak, m³; FS ialah faktor keamanan. Berat penutup hanya dihitung bila hadir dan efektif pada tahap yang diperiksa.</p>

<h4>Rumus &amp; prosedur</h4>
<p>U = γwVd dan FS_u = ΣW / U. Rumus berlaku jika Vd positif dan U lebih besar dari nol; bila U = 0, rasio tidak bermakna dan uplift tidak mengendalikan. Hindari mengandalkan tekanan tanah yang dapat hilang akibat galian, erosi, atau kejenuhan.</p>
<p>Urutan: 1) tetapkan muka air maksimum dan kondisi saluran kosong; 2) hitung volume terdesak dan berat penahan yang benar-benar tersedia; 3) bandingkan FS_u terhadap kriteria proyek, lalu evaluasi penambahan berat, angkur, atau sistem pelepas tekanan yang aman.</p>

<h4>Contoh &amp; latihan</h4>
<p>Panel dasar berukuran 1 m × 1 m dengan tebal 0,20 m berada 1,5 m di bawah muka air. Ambil volume terdesak 1,5 m³ dan berat beton 24 kN/m³: U = 9,81 × 1,5 = 14,72 kN; W = 24 × 0,20 = 4,80 kN; FS_u = 0,33. Domain volume positif; konfigurasi ini tidak aman tanpa penahan tambahan.</p>
<p>Latihan: untuk volume terdesak 1,2 m³ dan berat penahan 20 kN per meter, hitung FS_u dan tentukan apakah memenuhi kriteria proyek sebesar 1,2.</p>

<h4>Batas Cakupan</h4>
<p>Contoh menunjukkan keseimbangan vertikal sederhana, bukan desain angkur, sambungan, distribusi tekanan, atau analisis transien.</p>

<h4>Keterkaitan</h4>
<p>Hasil uplift memengaruhi konfigurasi dan berat struktur serta pemilihan bahan pada subbab C.</p>

</details>

<details>
<summary><h3>C. Pemilihan material saluran: pasangan batu kali, beton pracetak (U-ditch), dan pipa RCP</h3></summary>

<p><strong>Catatan:</strong> Cocokkan material dengan fungsi hidraulik, tanah, beban, akses pemasangan, durabilitas, dan pemeliharaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun pilihan awal material berdasarkan kondisi tapak dan kebutuhan layanan, dengan verifikasi mutu, kapasitas, serta pemasangan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Batu kali: cek mutu, mortar, dan stabilitas.</li>
<li>U-ditch dan RCP: verifikasi produk, sambungan, tumpuan, serta penutup.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI, 2014, Peraturan Menteri PU Nomor 12/PRT/M/2014, Pasal 7 dan Lampiran I, tanpa ISBN; Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 6, §6.1–6.10, ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>RCP ialah pipa beton bertulang; U-ditch ialah elemen beton pracetak berbentuk U. D ialah diameter dalam pipa, m; t ialah tebal dinding, mm; SN atau kelas produk dinyatakan mengikuti standar produk yang disyaratkan, bukan diasumsikan seragam antarpemasok.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk aliran penuh dalam pipa, A = πD²/4, dengan D positif dalam meter; kapasitas hidraulik tetap harus diperiksa memakai kemiringan, kekasaran, dan kondisi kendali. Rumus luas ini tidak menentukan kapasitas struktural pipa atau kelas kekuatannya.</p>
<p>Urutan: 1) tetapkan debit, ruang koridor, tanah, muka air, dan beban permukaan; 2) bandingkan pilihan dari sisi kapasitas, struktur, sambungan, pemasangan, serta akses pembersihan; 3) minta sertifikat mutu dan verifikasi desain produk, detail tumpuan, serta toleransi pemasangan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pipa RCP berdiameter dalam 0,60 m memiliki luas aliran penuh A = π × 0,60²/4 = 0,283 m². Domain D positif dan hasil berdimensi m²; nilai ini hanya luas, bukan bukti kapasitas atau ketahanan terhadap beban. Untuk pemilihan, perlu data kelas pipa dan kondisi timbunan.</p>
<p>Latihan: hitung luas aliran penuh RCP berdiameter dalam 0,80 m, lalu sebutkan tiga data lapangan yang diperlukan sebelum menetapkan kelas pipa.</p>

<h4>Batas Cakupan</h4>
<p>Subbab membandingkan karakteristik material, bukan menetapkan material terbaik; spesifikasi dan instalasi mengikuti standar serta kontrak.</p>

<h4>Keterkaitan</h4>
<p>Subbab D membahas sambungan, lapisan kedap, dan perlindungan beton setelah pemilihan material.</p>

</details>

<details>
<summary><h3>D. Detail sambungan ekspansi, lapisan kedap air, dan selimut beton pelindung</h3></summary>

<p><strong>Catatan:</strong> Periksa kesinambungan struktur, penghalang air, kompatibilitas sambungan, dan perlindungan tulangan terhadap paparan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan detail gambar kerja agar pergerakan, rembesan, dan korosi tidak mengganggu fungsi saluran.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Tempatkan sambungan sesuai pengecoran dan pergerakan rencana.</li>
<li>Tetapkan waterstop, sealant, dan selimut beton sesuai paparan.</li>
<li><strong>Sumber:</strong> Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 6, §6.1–6.10, ISBN 978-0-07-135471-4; Kementerian Pekerjaan Umum RI, 2014, Peraturan Menteri PU Nomor 12/PRT/M/2014, Lampiran I, tanpa ISBN.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Sambungan ekspansi mengakomodasi perubahan panjang; waterstop membatasi aliran melalui sambungan; c ialah selimut beton, jarak dari permukaan beton ke tulangan terluar, mm. Lebar celah dan nilai c ditentukan gambar desain serta standar beton yang berlaku.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Perubahan panjang bebas dapat diperkirakan dengan ΔL = αLΔT, dengan α dalam 1/°C, L dalam m, dan ΔT dalam °C. Berlaku untuk pendekatan perubahan suhu seragam; L harus positif. Hasil tidak otomatis sama dengan lebar sambungan karena ada pengekangan dan toleransi.</p>
<p>Urutan: 1) petakan sambungan konstruksi dan gerak pada gambar; 2) tetapkan profil, bahan, penjangkaran waterstop, persiapan bidang, serta detail sudut; 3) periksa posisi tulangan dan selimut dengan spacer, lalu inspeksi sebelum pengecoran dan penutupan sambungan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Elemen beton panjang 12 m, α = 10 × 10⁻⁶/°C, dan perubahan suhu 30°C: ΔL = 10 × 10⁻⁶ × 12 × 30 = 0,0036 m = 3,6 mm. Domain L positif dan satuan konsisten; angka ini estimasi gerak bebas, bukan spesifikasi lebar sambungan.</p>
<p>Latihan: untuk L = 8 m, α = 9 × 10⁻⁶/°C, dan ΔT = 25°C, hitung ΔL dalam milimeter dan jelaskan faktor yang perlu ditambahkan dalam detail sambungan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab tidak menetapkan selimut universal, lebar sambungan, atau produk; ikuti standar paparan dan dokumen struktur.</p>

<h4>Keterkaitan</h4>
<p>Detail sambungan dan selimut memerlukan penopang serta penimbunan sesuai prosedur pada subbab E.</p>

</details>

<details>
<summary><h3>E. Kriteria galian, landasan pipa (bedding), urugan kembali, dan pemadatan di koridor jalan</h3></summary>

<p><strong>Catatan:</strong> Kendalikan keselamatan galian, kestabilan dasar, dukungan pipa, dan pemulihan jalan tanpa merusak utilitas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan kendali lapangan dan titik inspeksi untuk galian, bedding, pemasangan, urugan berlapis, serta pemadatan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Amankan utilitas, galian, dan pengaruh air tanah.</li>
<li>Siapkan bedding, urugan berlapis, dan pemadatan terverifikasi.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI, 2014, <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I pelaksanaan &amp; pemeliharaan, tanpa ISBN; Mays, L. W. (Ed.), 2001, <em>Stormwater Collection Systems Design Handbook</em>, Bab 6: Design of Storm Sewers, §6.1–6.10, ISBN 978-0-07-135471-4.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bedding ialah lapisan penyangga pipa; urugan sisi ialah bahan di sekitar sisi pipa; w ialah kadar air, persen; ρd ialah berat isi kering, kg/m³; ρd,max ialah nilai maksimum dari uji pemadatan yang ditetapkan proyek. Target pemadatan mengikuti spesifikasi dan lokasi lapisan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Derajat pemadatan R = 100ρd/ρd,max persen, dengan ρd,max lebih besar dari nol. Perbandingan sah hanya jika metode uji dan jenis material sepadan; ambang penerimaan ditentukan spesifikasi, bukan dari rumus. Kendalikan kadar air dekat rentang kerja material.</p>
<p>Urutan: 1) lokasikan utilitas dan amankan galian, termasuk pengaruh air tanah; 2) rapikan dasar, pasang bedding sesuai detail, lalu cek elevasi dan garis pipa; 3) isi sisi secara seimbang dan berlapis, padatkan dengan alat yang tidak menggeser pipa, lalu uji sebelum lapisan jalan dipulihkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Hasil uji urugan menunjukkan ρd = 1.872 kg/m³ dan ρd,max = 2.080 kg/m³: R = 100 × 1.872/2.080 = 90,0%. Domain penyebut positif; penerimaan hanya dapat diputuskan setelah dibandingkan dengan target proyek dan metode uji yang sama.</p>
<p>Latihan: ρd = 1.950 kg/m³ dan ρd,max = 2.100 kg/m³. Hitung R, lalu tentukan apakah memenuhi target spesifikasi 95%.</p>

<h4>Batas Cakupan</h4>
<p>Ketebalan, pemadatan, bedding, dan penahan galian mengikuti desain, tanah, pipa, lalu lintas, serta aturan keselamatan.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan keputusan material dan sambungan, sekaligus menutup pemeriksaan geoteknik serta konstruksi Bab 17.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Operasi, Pemeliharaan, dan Audit Kinerja Sistem Drainase</h2></summary>

<p><strong>Catatan:</strong> Kelola aset drainase setelah pembangunan melalui pemeliharaan terjadwal dan evaluasi kinerja, sesuai regulasi serta kondisi lapangan.</p>

<details>
<summary><h3>A. Penyusunan rencana operasi dan pemeliharaan (O&amp;P) menurut Permen PU No. 12/PRT/M/2014</h3></summary>

<p><strong>Catatan:</strong> Rencana O&amp;P memerlukan inventaris aset, pembagian tanggung jawab, prosedur, sumber daya, dan bukti pencatatan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun rencana O&amp;P tahunan untuk seluruh aset, lengkap dengan penanggung jawab, jadwal, biaya, keselamatan, indikator, dan bukti pekerjaan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Inventarisasikan saluran, gorong-gorong, pompa, pintu, dan kolam.</li>
<li>Tetapkan operator, tanggung jawab, SOP, jadwal, dan pencatatan.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, bagian Operasi dan Pemeliharaan; tidak memiliki ISBN. Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 6 §6.1–6.2; CRC Press/Taylor &amp; Francis; ISBN 978-1-4987-5058-5.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>O&amp;P adalah kegiatan terencana untuk menjaga fungsi aset. Inventaris mencatat lokasi, dimensi, kondisi, dan identitas; frekuensi inspeksi dalam kali/tahun dan biaya dalam rupiah/tahun.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Biaya tahunan, Cₐ = Σ(nᵢ × cᵢ); nᵢ jumlah kegiatan/tahun dan cᵢ biaya/kegiatan, keduanya terdefinisi serta tidak negatif. Langkah: 1) inventarisasi; 2) tetapkan risiko, SOP, jadwal, biaya; 3) sahkan, laksanakan, rekam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Saluran 2 km diinspeksi 4 kali/tahun dengan biaya Rp1.200.000/inspeksi; Cₐ = 4 × Rp1.200.000 = Rp4.800.000/tahun. Jumlah dan biaya tidak negatif. Latihan: hitung biaya tiga pembersihan tahunan, masing-masing Rp850.000.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas tata kelola dan rencana O&amp;P, bukan kapasitas hidrologi, desain jaringan, pengadaan, atau analisis keselamatan rinci. Periksa regulasi terbaru dan ketentuan daerah sebelum mengambil keputusan.</p>

<h4>Keterkaitan</h4>
<p>Rencana O&amp;P menetapkan jadwal inspeksi pramusim hujan dan pembersihan yang dibahas pada Subbab B.</p>
</details>

<details>
<summary><h3>B. Jadwal inspeksi pramusim hujan, pengerukan sedimen, dan pembersihan mulut air</h3></summary>

<p><strong>Catatan:</strong> Jadwal pembersihan mempertimbangkan kondisi aset, musim hujan, riwayat genangan, prioritas, metode, dan keselamatan pekerja.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjadwalkan pemeriksaan lokasi prioritas sebelum hujan musiman dan menindaklanjuti temuan kritis dengan bukti lapangan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Periksa mulut air, kisi, saluran, bak kontrol, dan outlet.</li>
<li>Catat hambatan, sedimen, kerusakan, akses, serta riwayat genangan.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, bagian Operasi dan Pemeliharaan; tidak memiliki ISBN. Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 10 §10.1–10.2; CRC Press/Taylor &amp; Francis; ISBN 978-1-4987-5058-5.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Inspeksi pramusim memeriksa aset menjelang periode hujan dominan. Tinggi sedimen hₛ dan panjang ruas L dalam m; volume sedimen Vₛ dalam m³. Catat tanggal, cuaca, lokasi, dan foto bertanda posisi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Volume sedimen berbentuk prisma: Vₛ = L × b × hₛ; lebar rata-rata b dan L dalam m, hₛ ≥ 0, hasil m³. Langkah: 1) petakan; 2) ukur dan bersihkan; 3) angkut, dokumentasikan, inspeksi ulang.</p>

<h4>Contoh &amp; latihan</h4>
<p>Ruas 20 m, lebar endapan rata-rata 0,8 m, tebal 0,15 m; Vₛ = 20 × 0,8 × 0,15 = 2,4 m³. Dimensi positif memenuhi domain. Latihan: hitung volume untuk L = 15 m, b = 0,6 m, hₛ = 0,10 m.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup inspeksi, pembersihan rutin, dan penjadwalan, bukan desain alat, sedimen tercemar, atau hidrologi hujan rencana. Pembuangan wajib mengikuti ketentuan lingkungan dan keselamatan.</p>

<h4>Keterkaitan</h4>
<p>Catatan inspeksi dan sedimen membantu menemukan titik rawan serta mendiagnosis hambatan kapasitas pada Subbab C.</p>
</details>

<details>
<summary><h3>C. Identifikasi titik rawan genangan dan diagnosis penyebab kapasitas terhambat</h3></summary>

<p><strong>Catatan:</strong> Diagnosis menelusuri genangan, muka air, hambatan, dan hubungan saluran, inlet, outlet, serta kondisi penerima.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun peta titik rawan dan diagnosis berbasis inspeksi, kejadian, elevasi, serta pemeriksaan aliran, dengan tingkat keyakinan terpisah.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Gabungkan laporan warga, survei, foto, dan rekaman hujan.</li>
<li>Periksa sumbatan, sedimentasi, penyempitan, kerusakan, aliran balik, dan hilir.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Pasal 7 dan Lampiran I, kriteria hidrolika serta Operasi dan Pemeliharaan; tidak memiliki ISBN. Suripin (2004), <em>Sistem Drainase Perkotaan yang Berkelanjutan</em>, edisi ke-1, Bab 2: Sistem Drainase Perkotaan; Penerbit Andi; ISBN 979-731-137-6.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Titik rawan berulang mengalami genangan atau berpotensi kehilangan fungsi. Debit Q dalam m³/s, luas basah A dalam m², dan kecepatan rata-rata v dalam m/s; kontinuitas berlaku pada penampang terkait.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Debit terukur Q = A × v; A harus positif dan v mewakili kecepatan rata-rata penampang. Langkah: 1) petakan kejadian; 2) inspeksi hulu–hilir dan ukur geometri; 3) bandingkan kapasitas, hilir, dan bukti sebelum menyimpulkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika A = 0,60 m² dan kecepatan rata-rata v = 0,80 m/s, Q = 0,60 × 0,80 = 0,48 m³/s. A positif memenuhi domain; hasil berlaku pada kondisi pengukuran. Latihan: hitung Q untuk A = 0,45 m² dan v = 0,70 m/s.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menyaring penyebab lapangan, bukan menetapkan debit banjir rencana, memodelkan jaringan lengkap, atau menentukan solusi final. Evaluasi kapasitas memerlukan data desain, kondisi batas hilir, dan metode sesuai.</p>

<h4>Keterkaitan</h4>
<p>Diagnosis kerusakan, kebocoran, atau kapasitas tidak memadai menjadi dasar tindakan rehabilitasi pada Subbab D.</p>
</details>

<details>
<summary><h3>D. Rehabilitasi saluran rusak, perbaikan sambungan bocor, dan peningkatan kapasitas ruas</h3></summary>

<p><strong>Catatan:</strong> Bedakan pemulihan aset dari peningkatan kapasitas; dasarkan tindakan pada diagnosis, desain, utilitas, dan mutu pekerjaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan rehabilitasi untuk memulihkan kestabilan dan kekedapan, atau meningkatkan kapasitas setelah analisis membuktikan kebutuhan serta kelayakan.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Petakan retak, deformasi, erosi, kebocoran, dan kehilangan material.</li>
<li>Periksa sambungan, fondasi, utilitas, tanah, kapasitas, hilir, dan biaya siklus.</li>
<li><strong>Sumber:</strong> Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 7 §7.3–7.5; CRC Press/Taylor &amp; Francis; ISBN 978-1-4987-5058-5. Chow, V. T. (1959), <em>Open-Channel Hydraulics</em>, prinsip aliran seragam dan aliran berubah lambat; McGraw-Hill; ISBN 978-0-07-085906-7.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rehabilitasi memulihkan fungsi atau struktur; peningkatan kapasitas mengubah kemampuan alir dan dapat memengaruhi hilir. Kapasitas Q dalam m³/s, luas basah A dalam m², jari-jari hidraulik R dalam m, kemiringan energi S tanpa satuan, dan koefisien Manning n dalam s/m⅓.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Aliran seragam, Manning: Q = (1/n) × A × R⅔ × S½; syarat A &gt; 0, R &gt; 0, S ≥ 0, n &gt; 0. Langkah: 1) verifikasi kerusakan; 2) hitung dan tinjau opsi; 3) desain, laksanakan, uji kekedapan, ukur hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 0,015, A = 1,2 m², R = 0,40 m, dan S = 0,0016: Q = (1/0,015) × 1,2 × 0,40⅔ × 0,0016½ ≈ 1,74 m³/s. Semua parameter memenuhi domain. Latihan: hitung Q untuk n = 0,013, A = 0,9 m², R = 0,30 m, S = 0,0025.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menyeleksi dan memverifikasi tindakan, bukan gambar kerja, tulangan, fondasi, atau metode konstruksi spesifik. Uji dampak perubahan kapasitas pada ruas hilir sebelum persetujuan.</p>

<h4>Keterkaitan</h4>
<p>Diagnosis Subbab C menentukan perbaikan lokal atau peningkatan kapasitas; hasilnya dipantau melalui indikator Subbab E.</p>
</details>

<details>
<summary><h3>E. Indikator kinerja layanan drainase perkotaan dan penyusunan laporan teknis perencanaan</h3></summary>

<p><strong>Catatan:</strong> Gunakan indikator terukur, penyebut konsisten, bukti terlacak, dan batas data yang transparan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyusun laporan keterlacakan indikator layanan, kondisi aset, O&amp;P, prioritas, rekomendasi, penanggung jawab, dan tindak lanjut.</p>

<h4>Poin bahasan</h4>
<ul>
<li>Ukur cakupan inspeksi, penyelesaian pekerjaan, dan kejadian genangan.</li>
<li>Jelaskan definisi, periode, sumber, pembagi, keterbatasan, temuan, dan rekomendasi.</li>
<li><strong>Sumber:</strong> Kementerian Pekerjaan Umum RI (2014), <em>Peraturan Menteri PU Nomor 12/PRT/M/2014 tentang Penyelenggaraan Sistem Drainase Perkotaan</em>, Lampiran I, bagian Operasi dan Pemeliharaan; tidak memiliki ISBN. Butler, D., Digman, C. J., Makropoulos, C., &amp; Davies, J. W. (2018), <em>Urban Drainage</em>, edisi ke-4, Bab 1 §1.1–1.8; CRC Press/Taylor &amp; Francis; ISBN 978-1-4987-5058-5.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Indikator kinerja mengukur layanan dalam periode tertentu. Cakupan inspeksi dalam persen, jumlah genangan dalam kejadian/periode, dan waktu surut dalam jam. Cantumkan lokasi, periode, sumber, dan metode pengumpulan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Cakupan inspeksi (%) = (aset prioritas yang diperiksa ÷ seluruh aset prioritas) × 100; penyebut &gt; 0 dan pembilang tidak melebihi penyebut. Langkah: 1) tetapkan definisi dan periode; 2) validasi data; 3) hitung, tampilkan bukti, batas, dan rekomendasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari 120 aset prioritas, 96 diperiksa; cakupan = (96 ÷ 120) × 100 = 80%. Penyebut positif dan pembilang tidak melebihi penyebut, sehingga valid. Latihan: dari 75 aset prioritas, 60 selesai diperiksa; hitung cakupan dalam persen.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas indikator dan pelaporan O&amp;P, bukan audit keuangan, manfaat ekonomi lengkap, atau pengesahan desain. Pengelola menetapkan target sesuai standar layanan, kondisi lokal, dan data dasar.</p>

<h4>Keterkaitan</h4>
<p>Laporan merangkum inspeksi, diagnosis, dan rehabilitasi Subbab B–D serta memasukkan temuan audit ke rencana O&amp;P Subbab A.</p>
</details>

</details>