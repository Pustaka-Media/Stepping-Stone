<h1>Sistem Pembumian: TN, TT, dan IT (IEC 60364)</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas perancangan, perhitungan, koordinasi proteksi, dan pengujian sistem pembumian instalasi listrik tegangan rendah TN-S, TN-C, TN-C-S, TT, dan IT menurut IEC 60364-1, 60364-4-41, 60364-5-54, 60364-6, PUIL 2011/2020, IEEE Std 80-2013, dan Permenaker RI No. 12 Tahun 2015. Tidak membahas detail konstruksi elektrode fisik dan proteksi petir (dibahas pada Buku 35–39, rumpun Pembumian dan Proteksi Petir).</p>

<h2>Daftar Sumber Utama</h2>
<ul>
  <li><strong>IEC 60364-1 / 4-41 / 5-54 / 6:</strong> International Electrotechnical Commission, <em>Low-voltage electrical installations — Fundamental principles, Protection against electric shock, Earthing arrangements and protective conductors, &amp; Verification</em>. <a href="https://webstore.iec.ch/en/publication/1884">IEC Webstore IEC 60364-4-41</a></li>
  <li><strong>SNI 0225:2011 (PUIL 2011 + Amd 1:2013) &amp; SNI 0225:2020 (PUIL 2020):</strong> Badan Standardisasi Nasional (BSN), <em>Persyaratan Umum Instalasi Listrik</em> — ketentuan sistem TN, TT, IT, ADS, dan ikatan penyama potensial di Indonesia. <a href="https://elemka.co.id/storage/regulation/1660112583.pdf">Dokumen PUIL 2011</a></li>
  <li><strong>IEC 60364-7-710 &amp; IEC 60364-7-722:</strong> International Electrotechnical Commission, <em>Requirements for special installations: Medical locations (IT medis) &amp; Supplies for electric vehicles</em>. <a href="https://webstore.iec.ch/en/publication/61802">IEC 60364-7-710</a></li>
  <li><strong>IEEE Std 80-2013:</strong> IEEE Guide for Safety in AC Substation Grounding — batas tegangan sentuh, tegangan langkah, dan kenaikan potensial bumi (EPR). <a href="https://standards.ieee.org/ieee/80/4253/">IEEE Std 80-2013</a></li>
  <li><strong>Permenaker RI No. 12 Tahun 2015 jo. No. 33 Tahun 2015:</strong> Kementerian Ketenagakerjaan RI, <em>K3 Listrik di Tempat Kerja</em>. <a href="https://jdih.kemnaker.go.id/peraturan/detail/610/peraturan-menteri-ketenagakerjaan-nomor-12-tahun-2015">JDIH Kemnaker</a></li>
</ul>

<h2>Daftar Bab Buku 34</h2>
<ul>
  <li>Bab 1: Konsep Dasar Sistem Pembumian dan Kode Huruf IEC 60364</li>
  <li>Bab 2: Anatomi Sistem TN-S: Konduktor Netral dan PE Terpisah</li>
  <li>Bab 3: Anatomi Sistem TN-C: Konduktor PEN Gabungan</li>
  <li>Bab 4: Anatomi Sistem TN-C-S (PME) dan Titik Pemisahan</li>
  <li>Bab 5: Anatomi Sistem TT: Pembumian Sumber dan Instalasi Terpisah</li>
  <li>Bab 6: Anatomi Sistem IT: Titik Netral Terisolasi atau Impedans Tinggi</li>
  <li>Bab 7: Pemutusan Otomatis Suplai (ADS) Menurut IEC 60364-4-41</li>
  <li>Bab 8: Ikatan Penyama Potensial Proteksi Utama dan Suplemen</li>
  <li>Bab 9: Perhitungan Impedans Lingkar Gangguan (Zs) pada Sistem TN</li>
  <li>Bab 10: Koordinasi RCD/GPAS pada Sistem TT dan TN</li>
  <li>Bab 11: Konduktor Proteksi (PE) dan Sizing Adiabatik IEC 60364-5-54</li>
  <li>Bab 12: Karakteristik Elektrode Bumi dan Resistans Pembumian Sistem</li>
  <li>Bab 13: Tegangan Langkah, Tegangan Sentuh, dan Zona Aman</li>
  <li>Bab 14: Pembumian pada Sistem Multi-Sumber: Genset dan ATS</li>
  <li>Bab 15: Pembumian Sistem Khusus: Ruang Medis, PV, dan EV Charging</li>
  <li>Bab 16: Gangguan Pembumian, Arus Nyasar, dan Kompatibilitas EMC</li>
  <li>Bab 17: Pengujian, Pengukuran, dan Verifikasi Sistem Pembumian</li>
  <li>Bab 18: Studi Kasus Pemilihan Sistem dan Audit Konversi</li>
</ul>

<details>
<summary><h2>Bab 1: Konsep Dasar Sistem Pembumian dan Kode Huruf IEC 60364</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan notasi TN, TT, dan IT, fungsi pembumian, konteks keselamatan, serta batas pembahasan sebelum perancangan rinci.</p>

<details><summary><h3>A. Arti huruf pertama (T/I), kedua (N/T), dan tambahan (S/C/C-S)</h3></summary>
  <p><strong>Brief:</strong> Kode huruf meringkas hubungan sumber, bagian konduktif terbuka, dan konduktor proteksi dalam instalasi.</p>
  <h4>Tujuan</h4><p>Memahami kode sistem agar gambar satu garis dan uraian instalasi dapat dibaca dengan benar, tanpa menyamakan kode tersebut dengan ukuran elektrode atau jenis pemutus.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Huruf pertama menjelaskan hubungan titik sistem sumber terhadap bumi: T berarti satu titik sumber dibumikan langsung; I berarti bagian aktif terisolasi dari bumi atau dihubungkan ke bumi melalui impedansi. (Sumber: IEC 60364-1).</li>
    <li>Huruf kedua menjelaskan hubungan bagian konduktif terbuka instalasi: T berarti dibumikan melalui elektrode instalasi; N berarti dihubungkan ke titik sumber yang dibumikan, umumnya titik netral. (Sumber: IEC 60364-1).</li>
    <li>S berarti fungsi netral dan proteksi memakai konduktor terpisah, C berarti digabung sebagai PEN, dan C-S berarti gabungan pada sebagian jalur lalu dipisah. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TN menghubungkan bagian konduktif terbuka ke titik sumber yang dibumikan melalui jalur proteksi. TT memakai elektrode instalasi tersendiri untuk bagian tersebut. IT tidak membumikan langsung titik aktif sumber, tetapi bagian konduktif terbuka tetap memerlukan pembumian proteksi. Contoh TN-S menunjukkan N dan PE terpisah; TN-C memakai PEN; TN-C-S menggabungkannya pada bagian hulu lalu memisahkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus tunggal untuk menetapkan kode. Telusuri dari sumber: tentukan pembumian titik aktif, telusuri jalur bagian konduktif terbuka, lalu periksa apakah N dan PE terpisah atau tergabung. Cocokkan hasilnya dengan diagram dan dokumen instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber bertitik netral dibumikan, sedangkan PE dan N terpisah sepanjang instalasi, diklasifikasikan TN-S. Latihan 1.1: Sumber bertitik netral dibumikan, bagian konduktif terbuka memakai elektrode lokal terpisah dari jalur PE sumber; tentukan jenis sistemnya.</p>
  <h4>Batas Cakupan</h4><p>Kode huruf tidak dengan sendirinya menyatakan nilai tahanan elektrode, luas penampang konduktor, atau kecukupan waktu pemutusan. Hal-hal itu perlu diperiksa melalui persyaratan desain dan verifikasi yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Notasi menjadi dasar pembahasan fungsi pembumian pada Subbab B dan arsitektur keselamatan pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengartikan T kedua sebagai pembumian netral sumber, menganggap IT berarti instalasi tanpa pembumian proteksi, atau menyebut semua TN sebagai TN-C.</p>
</details>

<details><summary><h3>B. Perbedaan pembumian sistem, pembumian proteksi, dan pembumian fungsional</h3></summary>
  <p><strong>Brief:</strong> Istilah pembumian menjelaskan fungsi berbeda yang dapat berhubungan, tetapi tidak boleh dipertukarkan tanpa menilai tujuannya.</p>
  <h4>Tujuan</h4><p>Membedakan pembumian titik sistem, pembumian untuk keselamatan terhadap kejut listrik, dan pembumian yang mendukung fungsi teknis peralatan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pembumian sistem menghubungkan titik tertentu pada sistem tenaga, misalnya titik netral, ke bumi untuk menetapkan kondisi sistem; ini bukan otomatis jalur proteksi bagi setiap beban. (Sumber: IEC 60364-1).</li>
    <li>Pembumian proteksi menghubungkan bagian konduktif terbuka ke konduktor proteksi dan susunan proteksi agar kondisi gangguan dapat ditangani sesuai persyaratan keselamatan. (Sumber: IEC 60364-4-41).</li>
    <li>Pembumian fungsional digunakan untuk kebutuhan operasi atau kinerja, misalnya acuan sinyal; pengaturannya harus tetap mempertimbangkan keselamatan dan kompatibilitas instalasi. (Sumber: IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bumi adalah acuan potensial yang digunakan dalam sistem kelistrikan. Konduktor proteksi ditandai PE, netral ditandai N, sedangkan PEN menjalankan fungsi gabungan netral dan proteksi pada bagian yang memang dirancang demikian. Pembumian fungsional dapat berupa sambungan ke bumi atau susunan referensi lain sesuai kebutuhan peralatan; namanya tidak menjadikannya pengganti PE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tiap sambungan berdasarkan tujuannya: apakah menetapkan hubungan sumber, menyalurkan arus gangguan sebagai bagian proteksi, atau menyediakan referensi operasional. Kemudian periksa diagram, kontinuitas jalur proteksi, pemisahan N-PE, serta koordinasi alat proteksi berdasarkan desain dan standar terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem TN-S, titik netral sumber dapat dibumikan sebagai pembumian sistem, sedangkan selungkup motor dihubungkan ke PE sebagai pembumian proteksi. Latihan 1.2: Sebuah instrumen memakai terminal bumi untuk mengurangi gangguan sinyal; jelaskan mengapa sambungan itu tidak otomatis menggantikan PE selungkupnya.</p>
  <h4>Batas Cakupan</h4><p>Penamaan fungsi saja tidak menentukan metode pemasangan, ukuran penghantar, atau titik ikat yang aman. Rancangan akhir harus mengikuti ketentuan instalasi, petunjuk peralatan, dan kondisi lokasi.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini membantu membaca kode sistem pada Subbab A dan memahami bagaimana persyaratan keselamatan disusun pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap semua sambungan bumi punya fungsi identik, menyambungkan N dan PE sembarang di sisi beban, atau memakai terminal fungsional sebagai satu-satunya sarana proteksi.</p>
</details>

<details><summary><h3>C. Kedudukan sistem pembumian dalam arsitektur keselamatan IEC 60364-1</h3></summary>
  <p><strong>Brief:</strong> Pembumian merupakan bagian dari sistem perlindungan, bukan solusi tunggal yang berdiri sendiri.</p>
  <h4>Tujuan</h4><p>Menempatkan pemilihan TN, TT, atau IT dalam kerangka keselamatan instalasi tegangan rendah, termasuk perlindungan terhadap kejut listrik, desain, dan verifikasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>IEC 60364-1 memberi kerangka dan prinsip umum instalasi listrik, termasuk hubungan antara pemilihan sistem, kondisi penggunaan, dan keselamatan. (Sumber: IEC 60364-1).</li>
    <li>Perlindungan terhadap kejut listrik perlu mencakup tindakan proteksi yang sesuai, pemutusan otomatis bila dipersyaratkan, dan koordinasi dengan susunan pembumian. (Sumber: IEC 60364-4-41).</li>
    <li>Pemasangan konduktor pembumian, konduktor proteksi, dan ikatan ekuipotensial serta pemeriksaan instalasi diatur melalui ketentuan terkait. (Sumber: IEC 60364-5-54 &amp; 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur keselamatan menggabungkan perlindungan dasar, perlindungan saat gangguan, pemilihan dan pemasangan peralatan, serta pemeriksaan. Sistem pembumian menentukan jalur dan kondisi gangguan, sedangkan perangkat seperti pemutus arus lebih atau RCD bekerja sesuai karakteristik dan penerapannya. TN, TT, dan IT bukan peringkat keselamatan yang otomatis menyatakan satu sistem selalu lebih baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konseptual: identifikasi sumber dan lingkungannya; pilih sistem yang sesuai persyaratan; rancang jalur proteksi dan ikatan ekuipotensial; koordinasikan alat proteksi; lalu verifikasi sesuai bagian instalasi yang berlaku. Perhitungan rinci, termasuk kondisi pemutusan, harus memakai data aktual dan kriteria standar yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RCD dengan arus operasi sisa terukur 30 mA memiliki nilai nominal 0,03 A karena 30 mA dibagi 1.000 sama dengan 0,03 A; kesesuaian penggunaannya tetap harus dinilai menurut fungsi dan ketentuan instalasi. Latihan 1.3: Susun urutan pemeriksaan konseptual dari identifikasi sistem sampai verifikasi proteksi.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menggantikan teks standar lengkap, perhitungan desain, penilaian risiko, atau pemeriksaan oleh personel kompeten. Persyaratan khusus dapat berlaku menurut lokasi dan penggunaan.</p>
  <h4>Keterkaitan</h4><p>Subbab D membahas konteks penggunaan di Indonesia; Subbab E membatasi topik yang memerlukan kajian elektrode dan proteksi petir tersendiri.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap adanya elektrode bumi saja sudah menjamin pemutusan gangguan, memilih RCD tanpa koordinasi, atau menyimpulkan keselamatan hanya dari label TN, TT, maupun IT.</p>
</details>

<details><summary><h3>D. Evolusi penggunaan TN, TT, dan IT di jaringan distribusi Indonesia</h3></summary>
  <p><strong>Brief:</strong> Penggunaan sistem perlu dibaca menurut konteks jaringan, standar yang berlaku, serta perubahan instalasi dari waktu ke waktu.</p>
  <h4>Tujuan</h4><p>Memberi cara membaca perkembangan dan praktik sistem pembumian di Indonesia tanpa menganggap satu konfigurasi berlaku seragam pada semua wilayah dan bangunan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>PUIL 2011 beserta Amandemen 1:2013 dan PUIL 2020 menjadi rujukan nasional pada edisi masing-masing; kesimpulan harus menyebut edisi yang digunakan. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013) &amp; SNI 0225:2020 (PUIL 2020)).</li>
    <li>Jaringan distribusi dan instalasi pelanggan dapat memiliki susunan berbeda; kode sistem ditetapkan dari hubungan nyata sumber, PE, N, dan elektrode, bukan dari dugaan berdasarkan nama jaringan. (Sumber: IEC 60364-1).</li>
    <li>Fasilitas khusus, seperti ruang medis dan pengisian kendaraan listrik, memiliki ketentuan tambahan yang perlu dibaca bersama persyaratan umum instalasi. (Sumber: IEC 60364-7-710 (Medis) &amp; IEC 60364-7-722 (EV Charging)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>“Evolusi” di sini berarti perubahan acuan, teknologi, kondisi jaringan, serta praktik instalasi sepanjang waktu, bukan penggantian serentak seluruh sistem nasional. TN, TT, dan IT tetap merupakan klasifikasi hubungan listrik. Penerapannya di lokasi tertentu harus dipastikan dari dokumen jaringan dan hasil inspeksi, bukan ditarik hanya dari kebiasaan atau umur bangunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menilai instalasi lama: catat tahun dan edisi acuan desain; telusuri asal suplai dan batas tanggung jawab; periksa penghantar N, PE, atau PEN serta titik pemisahannya; kemudian bandingkan kondisi aktual dengan persyaratan yang berlaku untuk pekerjaan tersebut. Jangan mengubah susunan netral-proteksi tanpa kajian desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Instalasi yang dokumen desainnya bertanggal 2012 perlu ditelusuri terhadap acuan yang dinyatakan dalam dokumen tersebut; tahun itu saja belum membuktikan apakah instalasinya TN, TT, atau IT. Latihan 1.4: Buat daftar empat bukti lapangan yang diperlukan sebelum mengklasifikasikan sistem pada sebuah bangunan lama.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyajikan statistik nasional, kronologi kebijakan jaringan, atau klaim bahwa konfigurasi tertentu dominan di seluruh Indonesia. Penetapan kondisi lokal memerlukan data dari pihak berwenang dan pemeriksaan kompeten.</p>
  <h4>Keterkaitan</h4><p>Gunakan definisi pada Subbab A dan kerangka keselamatan pada Subbab C saat membandingkan gambar lama dengan instalasi aktual.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap seluruh instalasi Indonesia memiliki satu jenis sistem, mengandalkan warna kabel saja sebagai bukti, atau menerapkan edisi standar terbaru secara otomatis tanpa menilai lingkup pekerjaan dan aturan yang berlaku.</p>
</details>

<details><summary><h3>E. Batas cakupan terhadap desain elektrode fisik dan proteksi petir</h3></summary>
  <p><strong>Brief:</strong> Klasifikasi sistem menjadi landasan diskusi, tetapi desain fisik elektrode dan proteksi petir memerlukan analisis tersendiri.</p>
  <h4>Tujuan</h4><p>Menjelaskan batas antara pengenalan sistem TN, TT, dan IT dengan perancangan elektrode bumi, kajian tegangan sentuh-langkah, serta sistem proteksi petir.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persyaratan konduktor pembumian dan proteksi dalam instalasi mencakup pemilihan serta pemasangan yang harus disesuaikan dengan kondisi desain. (Sumber: IEC 60364-5-54).</li>
    <li>Evaluasi tegangan sentuh dan langkah pada instalasi yang relevan memerlukan analisis kondisi gangguan dan karakteristik lokasi, bukan sekadar kode sistem. (Sumber: IEEE Std 80-2013 (Tegangan Sentuh &amp; Langkah)).</li>
    <li>Kewajiban keselamatan dan kesehatan kerja perlu diperiksa terhadap peraturan yang berlaku; hal tersebut tidak menggantikan desain teknis rinci proteksi petir. (Sumber: Permenaker RI No. 12 Tahun 2015 jo. No. 33 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Elektrode bumi adalah bagian konduktif yang ditanam atau bersentuhan dengan bumi untuk tujuan pembumian. Sistem proteksi petir dirancang untuk menangkap dan menyalurkan arus petir melalui jalur yang direncanakan. Keduanya dapat berinteraksi dengan instalasi listrik, tetapi cakupan, kriteria, dan kajian risikonya tidak identik dengan penentuan kode TN, TT, atau IT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menghitung, tentukan tujuan desain, geometri dan sifat tanah, arus gangguan atau petir yang menjadi dasar, susunan konduktor, serta kondisi akses manusia. Rujuk standar yang memang mengatur pekerjaan tersebut, lakukan koordinasi antarsistem, dan verifikasi hasil. Tidak ada satu nilai tahanan elektrode yang dapat dinyatakan cukup untuk semua sistem dan lokasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran tahanan elektrode 10 Ω tidak, dengan sendirinya, membuktikan bahwa tegangan sentuh aman atau proteksi petir memadai; penilaian memerlukan kriteria desain dan kondisi instalasi. Latihan 1.5: Tuliskan tiga data lokasi yang dibutuhkan sebelum memulai desain elektrode dan jelaskan mengapa kode TN/TT/IT saja tidak cukup.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menentukan dimensi, kedalaman, bahan, jarak, atau nilai tahanan elektrode; tidak merancang terminasi petir maupun konduktor turun; dan tidak menggantikan kajian tegangan sentuh-langkah atau pemeriksaan lapangan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membatasi penerapan konsep dari Subbab A–C dan mengarahkan pembaca ke standar khusus untuk desain serta verifikasi yang lebih rinci.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai satu angka tahanan bumi sebagai bukti keselamatan universal, menyamakan elektrode instalasi dengan sistem proteksi petir, atau mengabaikan koordinasi ikatan dan jalur arus gangguan.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Anatomi Sistem TN-S: Konduktor Netral dan PE Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas susunan TN-S, lintasan arus gangguan, EMC, risiko PE, dan verifikasi impedans lingkar gangguan.</p>

<details><summary><h3>A. Struktur pengkabelan 5-kawat dari transformator hingga beban akhir</h3></summary>
<p><strong>Brief:</strong> Telusuri pemisahan fungsi netral dan proteksi dari sumber sampai peralatan.</p>
<h4>Tujuan</h4><p>Mengenali susunan L1, L2, L3, N, dan PE serta mencegah penyatuan N–PE yang tidak semestinya pada sisi instalasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Pada TN-S, titik netral sumber dibumikan; N dan PE merupakan konduktor terpisah sepanjang instalasi yang ditinjau. (Sumber: IEC 60364-1).</li>
<li>L1, L2, dan L3 membawa arus beban; N menjadi jalur arus balik beban satu fasa, sedangkan PE menghubungkan massa peralatan ke sistem proteksi. (Sumber: IEC 60364-5-54).</li>
<li>Penampang, identifikasi, sambungan, dan kontinuitas PE harus dirancang serta diverifikasi sesuai persyaratan instalasi. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>L ialah konduktor fase, N netral, PE konduktor proteksi, dan massa ialah bagian konduktif terbuka peralatan. “Lima kawat” merujuk pada tiga fase, N, dan PE; tidak berarti semua beban harus memakai kelimanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar jalur dari titik netral sumber, papan distribusi, hingga beban. Periksa identitas setiap penghantar, kontinuitas PE, dan bahwa N tidak dihubungkan kembali ke PE di sembarang titik hilir. Pastikan rancangan aktual sesuai sistem pembumian suplai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: beban tiga fase dengan netral memakai L1, L2, L3, N, dan PE; beban tiga fase seimbang tanpa netral dapat memakai tiga fase dan PE. Latihan 2.1: telusuri diagram panel yang diberikan dan tandai titik pemisahan N–PE serta penghantar yang membawa arus beban.</p>
<h4>Batas Cakupan</h4><p>Uraian ini tidak menetapkan ukuran kabel atau menggantikan gambar kerja, ketentuan setempat, dan pemeriksaan instalasi.</p>
<h4>Keterkaitan</h4><p>Susunan ini menjadi dasar analisis lintasan gangguan pada Subbab B dan pengukuran Zs pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap PE sebagai netral cadangan, menggabungkan N–PE di stopkontak, atau mengira kabel lima inti selalu diperlukan untuk setiap beban.</p>
</details>

<details><summary><h3>B. Distribusi arus gangguan bumi melalui jalur logam rendah impedans</h3></summary>
<p><strong>Brief:</strong> Pahami lintasan arus gangguan fase-ke-massa dan peran impedans jalur balik.</p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana hubungan logam PE dan pembumian sumber membentuk lintasan balik yang memungkinkan alat proteksi bekerja.</p>
<h4>Poin bahasan</h4><ul>
<li>Gangguan fase ke massa dapat mengalir melalui PE menuju titik netral sumber yang dibumikan, lalu kembali melalui belitan sumber. (Sumber: IEC 60364-4-41).</li>
<li>Impedans lintasan mencakup sumber, konduktor fase, sambungan gangguan, PE, dan sambungan terkait; impedans tinggi dapat mengurangi arus gangguan. (Sumber: IEC 60364-5-54).</li>
<li>Kontinuitas dan kondisi sambungan proteksi perlu diperiksa sebagai bagian dari verifikasi instalasi. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Arus gangguan dinyatakan I<sub>f</sub>; Zs adalah impedans lingkar gangguan, dan U0 adalah tegangan nominal fase-ke-bumi. Jalur PE yang baik bukan berarti arus gangguan selalu aman disentuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan sederhana, I<sub>f</sub> = U0/Zs. Identifikasi lintasan, periksa sambungan dan kontinuitas, ukur Zs dengan metode serta alat yang sesuai, lalu bandingkan hasil dengan syarat pemutusan perangkat proteksi dan kondisi instalasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada U0 = 230 V dan Zs = 0,80 Ω, arus prospektif sederhana ialah 230/0,80 = 287,5 A. Ini bukan jaminan waktu pemutusan tanpa kurva perangkat. Latihan 2.2: hitung arus prospektif saat Zs 1,15 Ω pada U0 230 V.</p>
<h4>Batas Cakupan</h4><p>Perhitungan sederhana mengabaikan perubahan impedans akibat suhu, toleransi sumber, dan karakteristik transien; desain wajib memakai data proteksi yang berlaku.</p>
<h4>Keterkaitan</h4><p>Subbab E mengaitkan Zs dengan arus operasi dan waktu pemutusan; Subbab D membahas akibat hilangnya PE.</p>
<h4>Kesalahan umum</h4><p>Menganggap arus gangguan kembali terutama melalui tanah, atau menyimpulkan keselamatan hanya dari nilai arus tanpa memeriksa waktu pemutusan dan tegangan sentuh.</p>
</details>

<details><summary><h3>C. Keunggulan TN-S untuk kompatibilitas elektromagnetik (EMC) dan data center</h3></summary>
<p><strong>Brief:</strong> Tinjau manfaat pemisahan N dan PE serta batas klaim EMC pada instalasi sensitif.</p>
<h4>Tujuan</h4><p>Memahami mengapa pemisahan konduktor dapat membantu mengendalikan arus pada struktur proteksi dan mendukung praktik pengawatan yang tertib.</p>
<h4>Poin bahasan</h4><ul>
<li>Pemisahan N dan PE mengurangi pemakaian PE sebagai jalur arus beban normal pada bagian instalasi yang dirancang TN-S. (Sumber: IEC 60364-5-54).</li>
<li>Kinerja EMC juga bergantung pada tata letak kabel, ikatan ekuipotensial, terminasi layar, dan perangkat; TN-S sendiri bukan jaminan bebas gangguan. (Sumber: IEC 60364-1).</li>
<li>Fasilitas data center perlu mengoordinasikan pembumian, proteksi, distribusi daya, dan persyaratan peralatan dalam desain serta verifikasi. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>EMC adalah kemampuan peralatan berfungsi dalam lingkungannya tanpa menimbulkan atau mengalami gangguan elektromagnetik yang tidak dapat diterima. Arus mode bersama dapat mengalir melalui jalur kapasitif maupun ikatan konduktif.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada satu rumus TN-S yang menetapkan mutu EMC. Petakan jalur arus normal dan gangguan, evaluasi ikatan ekuipotensial, rute kabel daya dan data, serta ikuti persyaratan produsen. Uji fungsi sistem pada kondisi operasi yang ditetapkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rak server memakai suplai fase-netral dan PE terpisah; arus beban kembali melalui N, sementara PE menghubungkan bagian konduktif terbuka. Latihan 2.3: usulkan tiga pemeriksaan untuk menyelidiki gangguan komunikasi yang muncul saat beban daya berubah.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan desain bonding khusus data center, batas emisi, atau kriteria kualitas daya; rujuk standar EMC dan spesifikasi proyek yang berlaku.</p>
<h4>Keterkaitan</h4><p>Pemisahan N–PE pada Subbab A mendukung analisis EMC, sedangkan integritas PE tetap harus dinilai sebagaimana Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menyatakan TN-S otomatis menghilangkan derau, memutus PE untuk mengatasi gangguan, atau menghubungkan layar kabel tanpa mempertimbangkan desain sistem.</p>
</details>

<details><summary><h3>D. Evaluasi risiko putusnya konduktor PE dan mitigasi redundansi</h3></summary>
<p><strong>Brief:</strong> Nilai konsekuensi hilangnya kontinuitas PE dan langkah pengendalian yang sesuai.</p>
<h4>Tujuan</h4><p>Mengidentifikasi bahaya ketika PE terputus dan merencanakan pengurangan risiko melalui desain, pemasangan, serta pemeliharaan.</p>
<h4>Poin bahasan</h4><ul>
<li>PE yang terputus dapat membuat massa peralatan tidak memiliki jalur proteksi efektif saat terjadi gangguan fase-ke-massa. (Sumber: IEC 60364-4-41).</li>
<li>Persyaratan pemilihan, pemasangan, dan kontinuitas konduktor proteksi harus diperhatikan; sambungan mekanis perlu terlindung dari kerusakan. (Sumber: IEC 60364-5-54).</li>
<li>Pemeriksaan dan pengujian instalasi mendukung deteksi cacat, tetapi tidak menggantikan inspeksi setelah perubahan atau kerusakan. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kontinuitas PE berarti jalur proteksi tersambung secara elektrik dari massa ke titik proteksi yang ditentukan. Redundansi adalah jalur atau sarana tambahan yang dirancang dan diverifikasi, bukan sambungan improvisasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan titik rawan putus, seperti konektor, terminal, dan bagian bergerak. Terapkan perlindungan mekanis, terminasi yang benar, inspeksi berkala, serta pengujian kontinuitas. Bila desain membutuhkan redundansi, nilai kapasitas dan cara terminasi sesuai standar; jangan menganggap dua jalur otomatis aman.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada peralatan bergerak, satu penghantar PE yang rusak dapat menghilangkan perlindungan; inspeksi kabel dan perangkat pemutus yang sesuai menjadi bagian mitigasi, bukan pengganti PE. Latihan 2.4: buat daftar pemeriksaan untuk panel yang pernah mengalami getaran dan perpindahan.</p>
<h4>Batas Cakupan</h4><p>Penentuan redundansi bergantung pada jenis instalasi, risiko, dan ketentuan proyek. Pekerjaan listrik harus dilakukan personel kompeten dengan prosedur aman.</p>
<h4>Keterkaitan</h4><p>Kontinuitas PE menentukan jalur gangguan pada Subbab B dan memengaruhi nilai Zs yang dievaluasi pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pipa atau layar kabel sebagai PE tanpa dasar desain, mengandalkan pengujian lama setelah modifikasi, atau memasang PE paralel tanpa memastikan terminasi dan kesesuaiannya.</p>
</details>

<details><summary><h3>E. Persyaratan impedans lingkar gangguan (Zs) untuk pemutusan cepat</h3></summary>
<p><strong>Brief:</strong> Hubungkan impedans lingkar gangguan dengan arus operasi dan waktu pemutusan proteksi.</p>
<h4>Tujuan</h4><p>Memahami pemeriksaan dasar Zs dalam rangka memastikan perangkat proteksi memutus suplai sesuai kondisi dan persyaratan yang berlaku.</p>
<h4>Poin bahasan</h4><ul>
<li>Persyaratan pemutusan otomatis bergantung pada jenis rangkaian, tegangan, perangkat proteksi, dan waktu yang ditentukan standar. (Sumber: IEC 60364-4-41).</li>
<li>Nilai Zs harus dinilai bersama karakteristik perangkat proteksi, bukan dibandingkan dengan angka tunggal yang berlaku untuk semua instalasi. (Sumber: IEC 60364-6).</li>
<li>Konduktor proteksi dan lintasan balik perlu dirancang sesuai persyaratan agar gangguan dapat menghasilkan kondisi operasi proteksi yang memadai. (Sumber: IEC 60364-5-54).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Zs adalah impedans lingkar gangguan; U0 tegangan nominal fase-ke-bumi; Ia arus yang membuat perangkat proteksi bekerja dalam waktu yang dipersyaratkan. Hubungan pemeriksaan sederhana: Zs × Ia ≤ U0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan perangkat dan waktu pemutusan yang disyaratkan, ambil Ia dari kurva atau data pabrikan untuk kondisi tersebut, lalu hitung batas Zs = U0/Ia. Ukur atau verifikasi Zs dengan metode yang sesuai, pertimbangkan kondisi pengukuran dan faktor desain, lalu dokumentasikan hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk U0 = 230 V dan Ia = 160 A, batas sederhana Zs = 230/160 = 1,4375 Ω. Nilai aktual harus memenuhi batas desain yang berlaku. Latihan 2.5: hitung batas Zs untuk U0 230 V dan Ia 200 A, lalu jelaskan data apa yang diperlukan untuk menetapkan Ia.</p>
<h4>Batas Cakupan</h4><p>Contoh tidak menggantikan tabel waktu pemutusan, kurva pemutus, koreksi suhu, toleransi, atau ketentuan nasional yang berlaku pada lokasi.</p>
<h4>Keterkaitan</h4><p>Hasil dipengaruhi oleh struktur TN-S pada Subbab A, lintasan arus pada Subbab B, dan kontinuitas PE pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan arus nominal pemutus sebagai Ia tanpa membaca kurva, mengabaikan waktu pemutusan, atau menerima Zs berdasarkan perhitungan tanpa verifikasi yang diwajibkan.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Anatomi Sistem TN-C: Konduktor PEN Gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi, persyaratan, risiko, dan batas penggunaan konduktor PEN pada sistem TN-C.</p>
<details><summary><h3>A. Fungsi ganda konduktor PEN sebagai jalur netral dan proteksi</h3></summary>
  <p><strong>Brief:</strong> PEN menggabungkan fungsi konduktor netral dan konduktor proteksi dalam satu penghantar.</p>
  <h4>Tujuan</h4><p>Memahami bagaimana PEN membawa arus operasi sekaligus menyediakan jalur arus gangguan untuk membantu perangkat proteksi memutus suplai.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dalam TN-C, PEN menghubungkan titik netral sumber ke bagian konduktif terbuka instalasi; fungsi gabungan ini berlaku pada bagian sistem yang dirancang sebagai TN-C. (Sumber: IEC 60364-1).</li>
    <li>PEN membawa arus netral saat operasi normal dan dapat membawa arus gangguan ketika terjadi kegagalan isolasi ke rangka. (Sumber: IEC 60364-5-54).</li>
    <li>Jalur gangguan dan pemutusan otomatis harus memenuhi persyaratan proteksi; kontinuitas PEN sangat penting bagi keselamatan. (Sumber: IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PEN adalah konduktor yang menggabungkan fungsi protective earth (PE) dan neutral (N). TN-C menunjukkan PE dan N digabungkan pada bagian jaringan yang bersangkutan. Warna dan penandaan harus mengikuti ketentuan instalasi yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan dasar arus gangguan, gunakan hubungan $I_k = U_0/Z_s$, dengan $I_k$ arus gangguan, $U_0$ tegangan fase-ke-bumi, dan $Z_s$ impedansi lingkar gangguan. Verifikasi nilai terhadap waktu pemutusan yang disyaratkan; rumus ini tidak menggantikan pemeriksaan instalasi lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $U_0=230\ \text{V}$ dan $Z_s=0{,}46\ \Omega$, maka $I_k=500\ \text{A}$. Latihan 3.1: Hitung $I_k$ untuk $U_0=230\ \text{V}$ dan $Z_s=0{,}92\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Contoh hitung hanya memperkirakan arus gangguan; penilaian kepatuhan memerlukan data proteksi, impedansi aktual, dan standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Fungsi ganda PEN berkaitan langsung dengan ukuran penampang, larangan pemutusan PEN, dan risiko tegangan pada rangka.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PEN hanya sebagai netral, atau menganggap rangka tetap aman ketika PEN putus. Putusnya PEN dapat menimbulkan tegangan berbahaya pada bagian logam yang terhubung.</p>
</details>
<details><summary><h3>B. Syarat penampang minimum 10 mm² Cu atau 16 mm² Al pada PEN</h3></summary>
  <p><strong>Brief:</strong> Penampang minimum PEN membatasi risiko kerusakan mekanis dan membantu menjaga kontinuitas konduktor.</p>
  <h4>Tujuan</h4><p>Mengenali ambang minimum yang umum ditetapkan untuk PEN dan memahami bahwa ukuran akhir tetap harus ditentukan melalui pemeriksaan desain.</p>
  <h4>Poin bahasan</h4><ul>
    <li>PEN pada instalasi tetap umumnya tidak boleh lebih kecil dari 10 mm² tembaga atau 16 mm² aluminium, sesuai ketentuan standar yang berlaku. (Sumber: IEC 60364-5-54).</li>
    <li>Ukuran minimum bukan pengganti perhitungan kemampuan hantar arus, ketahanan termal terhadap gangguan, dan perlindungan mekanis. (Sumber: IEC 60364-5-54).</li>
    <li>Dokumentasikan bahan, luas penampang, cara pemasangan, serta hasil pemeriksaan kontinuitas konduktor proteksi. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Luas penampang dinyatakan dalam mm². Cu berarti tembaga dan Al berarti aluminium. Nilai 10 mm² Cu dan 16 mm² Al adalah batas minimum PEN yang dirujuk, bukan rekomendasi ukuran universal untuk setiap beban atau kondisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan ukuran dengan memeriksa setidaknya arus beban, kondisi pemasangan, jatuh tegangan, dan ketahanan termal. Untuk pemeriksaan adiabatik, bentuk umum yang digunakan ialah $S \geq I\sqrt{t}/k$, dengan $S$ dalam mm², $I$ arus gangguan, $t$ durasi, dan $k$ faktor bahan serta isolasi. Terapkan batas minimum PEN selain hasil perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PEN tembaga 6 mm² tidak memenuhi ambang minimum 10 mm²; PEN aluminium 16 mm² mencapai ambang minimum aluminium. Latihan 3.2: Apakah PEN Cu 10 mm² memenuhi ambang minimum yang disebutkan?</p>
  <h4>Batas Cakupan</h4><p>Nilai minimum harus dicocokkan dengan edisi standar, lingkup instalasi, dan peraturan nasional yang berlaku. Jangan menyimpulkan ukuran kabel fase dari angka minimum PEN.</p>
  <h4>Keterkaitan</h4><p>Penampang yang memadai mendukung kontinuitas PEN, tetapi tidak menghilangkan bahaya jika sambungan longgar atau penghantar terputus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran minimum otomatis cukup untuk semua arus gangguan, atau menggunakan luas penampang di bawah ambang karena beban netral diperkirakan kecil.</p>
</details>
<details><summary><h3>C. Larangan pemasangan sakelar/sekering pada konduktor PEN</h3></summary>
  <p><strong>Brief:</strong> PEN tidak boleh diputus secara independen karena pemutusan dapat menghilangkan fungsi proteksinya.</p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa perangkat yang dapat membuka rangkaian tidak ditempatkan pada PEN dan bagaimana pemisahan PE serta N memengaruhi desain.</p>
  <h4>Poin bahasan</h4><ul>
    <li>PEN tidak boleh diputus atau diberi perangkat switching yang dapat memutusnya sendiri, sebab rangkaian proteksi dapat terputus sementara bagian logam tetap bertegangan. (Sumber: IEC 60364-5-54).</li>
    <li>Proteksi arus lebih tidak boleh menyebabkan PEN terputus tanpa pemutusan konduktor aktif terkait sesuai aturan desain. (Sumber: IEC 60364-5-54).</li>
    <li>Setelah PEN dipisah menjadi PE dan N, PE tetap kontinu dan tidak disakelarkan; aturan netral berlaku sesuai sistem dan perangkat yang digunakan. (Sumber: IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pemutusan PEN berarti membuka jalur gabungan netral-proteksi. Sakelar memutus rangkaian secara terkendali, sedangkan sekering dapat membuka akibat arus lebih. Keduanya berisiko jika ditempatkan hanya pada PEN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri diagram satu garis dari sumber ke beban. Pastikan tidak ada kontak sakelar, sekering, atau pemutus yang dapat memisahkan PEN sendirian. Jika desain beralih ke TN-C-S, lakukan pemisahan pada titik yang ditentukan dan jangan menggabungkan kembali N dengan PE di sisi hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sekering 16 A membuka hanya pada PEN, beban kehilangan jalur netral sementara rangka yang terikat ke PEN berpotensi mengalami tegangan. Latihan 3.3: Pada diagram satu garis, identifikasi posisi yang aman untuk pemisahan PEN menjadi PE dan N.</p>
  <h4>Batas Cakupan</h4><p>Aturan rinci perangkat pemutus bergantung pada konfigurasi jaringan, jumlah kutub, dan standar yang berlaku; pemeriksaan harus dilakukan oleh personel kompeten.</p>
  <h4>Keterkaitan</h4><p>Larangan ini melindungi fungsi PEN dan terkait dengan bahaya tegangan geser ketika penghantar atau sambungannya gagal.</p>
  <h4>Kesalahan umum</h4><p>Menyakelarkan PEN seperti netral biasa, atau menganggap pemutusan netral tidak berdampak pada keselamatan karena konduktor fase sudah diputus.</p>
</details>
<details><summary><h3>D. Fenomena tegangan geser netral dan arus nyasar pada struktur logam</h3></summary>
  <p><strong>Brief:</strong> Arus operasi pada PEN dan gangguan kontinuitasnya dapat menimbulkan beda potensial pada bagian logam yang terhubung.</p>
  <h4>Tujuan</h4><p>Mengenali mekanisme munculnya tegangan sentuh dan arus pada jalur logam, serta memahami perlunya pemeriksaan sambungan dan ikatan proteksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Arus netral pada PEN menghasilkan jatuh tegangan sepanjang penghantar; beda potensial dapat muncul antara bagian logam yang terhubung pada titik berbeda. (Sumber: IEC 60364-5-54).</li>
    <li>Sambungan PEN yang longgar atau terputus dapat menaikkan tegangan pada rangka dan struktur logam yang terikat ke sistem tersebut. (Sumber: IEC 60364-4-41).</li>
    <li>Penilaian risiko tegangan sentuh dan langkah memerlukan kondisi gangguan, waktu paparan, serta jalur arus yang relevan. (Sumber: IEEE Std 80-2013).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan geser netral di sini merujuk pada beda potensial akibat arus dan impedansi jalur netral/PEN, bukan istilah untuk tegangan fase. Arus nyasar adalah arus yang mengalir melalui jalur selain lintasan yang direncanakan, misalnya struktur logam atau ikatan paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan jatuh tegangan satu jalur resistif dapat ditulis $\Delta V=I R$. Untuk pemeriksaan, ukur beda potensial dengan alat sesuai kategori keselamatan, telusuri arus pada jalur ikatan, dan periksa kontinuitas serta kondisi sambungan. Jangan lepaskan ikatan proteksi saat instalasi bertegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arus 10 A melalui jalur dengan resistansi 0,20 Ω menghasilkan jatuh tegangan $2\ \text{V}$. Latihan 3.4: Hitung jatuh tegangan pada resistansi 0,35 Ω ketika arusnya 8 A.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan sederhana tidak menetapkan tingkat bahaya sentuh; penilaian keselamatan perlu mempertimbangkan kondisi instalasi dan batas yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Risiko ini memperkuat kebutuhan penampang PEN memadai, sambungan andal, pemutusan otomatis, serta pembatasan penggunaan TN-C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan kecil pada pengukuran tanpa beban membuktikan instalasi aman, atau memutus ikatan logam untuk menghentikan arus tanpa mencari penyebabnya.</p>
</details>
<details><summary><h3>E. Pembatasan TN-C pada lokasi mudah terbakar dan ruang medis</h3></summary>
  <p><strong>Brief:</strong> Pemilihan TN-C perlu ditinjau lebih ketat pada lokasi dengan konsekuensi gangguan tinggi atau persyaratan khusus.</p>
  <h4>Tujuan</h4><p>Memahami bahwa TN-C bukan pilihan otomatis untuk setiap lokasi dan bahwa ketentuan khusus lokasi dapat membatasi atau meniadakan penggunaannya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada ruang medis, desain harus memenuhi persyaratan khusus lokasi, klasifikasi ruang, dan kontinuitas suplai; TN-C tidak boleh diasumsikan sesuai tanpa verifikasi standar. (Sumber: IEC 60364-7-710).</li>
    <li>Pada lokasi dengan bahaya kebakaran, evaluasi pemilihan sistem, proteksi, dan risiko arus pada bagian logam berdasarkan ketentuan instalasi serta kondisi tempat. (Sumber: IEC 60364-4-41).</li>
    <li>Untuk titik pengisian kendaraan listrik, ikuti persyaratan khusus sirkuit dan proteksi; jangan menganggap persyaratan EV otomatis mengesahkan TN-C di semua bagian instalasi. (Sumber: IEC 60364-7-722).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lokasi medis memiliki klasifikasi dan persyaratan instalasi tersendiri. Lokasi mudah terbakar merujuk pada tempat yang kondisi lingkungannya meningkatkan konsekuensi penyalaan atau penyebaran kebakaran. Persyaratan spesifik harus ditentukan dari klasifikasi resmi lokasi, bukan dugaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi klasifikasi ruang dan aturan khusus, tentukan titik pemisahan PEN bila sistem beralih ke PE dan N, lalu verifikasi kontinuitas proteksi, pemutusan otomatis, ikatan ekuipotensial, dan kebutuhan suplai keselamatan. Catat dasar standar serta hasil pengujian sebelum instalasi digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang medis yang diklasifikasikan sebagai grup 2 memerlukan desain khusus menurut standar medis; klasifikasinya tidak dapat diganti dengan asumsi TN-C umum. Latihan 3.5: Sebutkan tiga data lokasi yang harus diperoleh sebelum menentukan sistem pembumian ruang medis.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan klasifikasi ruang atau memberikan persetujuan desain. Gunakan edisi standar dan peraturan nasional yang berlaku serta konsultasikan dengan perancang kompeten.</p>
  <h4>Keterkaitan</h4><p>Pembatasan lokasi menghubungkan karakteristik PEN dengan risiko kebakaran, kontinuitas pelayanan, dan proteksi kejut listrik.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan TN-C selalu dilarang di semua lokasi mudah terbakar, atau sebaliknya menganggapnya selalu boleh karena memenuhi ukuran minimum PEN. Persyaratan lokasi harus diperiksa secara spesifik.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Anatomi Sistem TN-C-S (PME) dan Titik Pemisahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi TN-C-S, batas pemisahan PEN, risiko putus PEN, mitigasi, dan perbandingan biaya penghantar.</p>
<details><summary><h3>A. Konfigurasi PEN pada suplai utama lalu dipecah menjadi N dan PE di PHB</h3></summary>
<p><strong>Brief:</strong> Menjelaskan jalur penghantar gabungan dan pemisahannya di instalasi pelanggan.</p>
<h4>Tujuan</h4><p>Memahami bahwa pada bagian TN-C, satu penghantar PEN menjalankan fungsi netral dan proteksi; setelah titik pemisahan, N dan PE memiliki jalur terpisah.</p>
<h4>Poin bahasan</h4><ul>
<li>PEN harus memenuhi persyaratan penghantar proteksi dan netral, termasuk pemilihan penampang serta kontinuitas sambungan. (Sumber: IEC 60364-5-54).</li>
<li>Titik pemisahan berada pada terminal atau bar yang dirancang untuk fungsi tersebut di PHB; N dan PE diteruskan melalui bar berbeda. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>PE menghubungkan bagian konduktif terbuka ke sistem proteksi, sedangkan N membawa arus operasi normal. (Sumber: IEC 60364-4-41).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TN-C-S berarti fungsi N dan PE digabung pada sebagian jaringan (PEN), lalu dipisahkan pada bagian berikutnya. PHB adalah perlengkapan hubung bagi. BKT ialah bagian konduktif terbuka peralatan yang dapat tersentuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Telusuri suplai sampai terminal masuk PHB, identifikasi PEN dan terminal pemisah, lalu pastikan keluaran N hanya menuju rangkaian netral dan PE menuju bar proteksi. Verifikasi sambungan dan kontinuitas dengan prosedur inspeksi serta pengujian yang sesuai; jangan menentukan ukuran kabel tanpa data arus, metode pemasangan, dan ketentuan setempat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: suplai memiliki satu PEN sampai PHB; di PHB, PEN diterminasi pada bar proteksi dan dihubungkan ke bar N dengan penghubung pemisah. Latihan 4.1: Gambarkan jalur PEN, N, dan PE dari sumber sampai satu beban, lalu tandai titik pemisahannya.</p>
<h4>Batas Cakupan</h4><p>Contoh ini bersifat skematis, bukan rancangan instalasi atau penetapan ukuran penghantar.</p>
<h4>Keterkaitan</h4><p>Konfigurasi ini menjadi dasar larangan penyatuan kembali N dan PE setelah pemisahan pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Menganggap N selalu aman disentuh, atau memasang pemisahan tanpa memastikan terminal PEN dan ikatan proteksi dirancang benar.</p>
</details>
<details><summary><h3>B. Larangan menyambungkan kembali N dan PE setelah titik pemisahan</h3></summary>
<p><strong>Brief:</strong> Menjaga pemisahan fungsi netral dan proteksi di sisi instalasi setelah PHB.</p>
<h4>Tujuan</h4><p>Mencegah arus operasi mengalir pada PE, ikatan logam, dan jalur pembumian akibat hubungan N-PE berulang di sisi hilir.</p>
<h4>Poin bahasan</h4><ul>
<li>Setelah PEN dipisahkan, N dan PE dijalurkan terpisah; hubungan ulang dapat mengalihkan sebagian arus netral ke jalur proteksi. (Sumber: IEC 60364-5-54).</li>
<li>PE tidak digunakan sebagai penghantar arus operasi normal. (Sumber: IEC 60364-4-41).</li>
<li>Pemeriksaan instalasi perlu menilai kondisi dan efektivitas tindakan proteksi, termasuk sambungan penghantar. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Hubungan N-PE hilir adalah sambungan listrik antara bar N dan PE setelah titik pemisahan. Arus residual dapat timbul ketika arus kembali terbagi ke jalur selain N.</p>
<h4>Rumus &amp; prosedur</h4><p>Matikan dan amankan instalasi sesuai prosedur kerja. Periksa diagram, terminal, stopkontak, dan peralatan tetap untuk menemukan ikatan N-PE yang tidak dirancang. Gunakan metode uji yang sesuai dan pastikan perangkat sensitif dilepas bila prosedur mensyaratkan. Jangan menyimpulkan pemisahan benar hanya dari pemeriksaan visual.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika arus beban 10 A kembali melalui N dan 0,2 A terbagi ke PE karena ikatan hilir, arus pada PE bukan nol dan dapat mengganggu proteksi atau menimbulkan tegangan pada bagian logam. Latihan 4.2: Sebutkan tiga lokasi yang perlu diperiksa saat mencari ikatan N-PE hilir.</p>
<h4>Batas Cakupan</h4><p>Arus contoh bersifat ilustratif; besar arus nyata bergantung pada impedansi jalur dan beban. Pengujian dilakukan oleh personel kompeten.</p>
<h4>Keterkaitan</h4><p>Pemisahan yang benar melengkapi konfigurasi subbab A dan membantu mengendalikan risiko tegangan sentuh.</p>
<h4>Kesalahan umum</h4><p>Membuat jembatan N-PE di stopkontak, atau menganggap hubungan tersebut diperlukan agar proteksi bekerja.</p>
</details>
<details><summary><h3>C. Persyaratan pembumian berulang (Multiple Earthed Neutral) pada sisi suplai</h3></summary>
<p><strong>Brief:</strong> Membedakan pembumian netral berulang di jaringan suplai dari tindakan instalasi pelanggan.</p>
<h4>Tujuan</h4><p>Menjelaskan bahwa pembumian berulang PEN/netral merupakan bagian desain jaringan dan tidak boleh diasumsikan sebagai pengganti PE yang kontinu.</p>
<h4>Poin bahasan</h4><ul>
<li>Persyaratan sistem pembumian dan penghantar proteksi harus dinilai sesuai konfigurasi jaringan serta aturan instalasi yang berlaku. (Sumber: IEC 60364-5-54).</li>
<li>Karakteristik suplai dan kondisi pembumian perlu diketahui sebelum menetapkan tindakan proteksi instalasi. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Verifikasi instalasi mencakup pemeriksaan kesesuaian terhadap desain dan pengujian yang relevan. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Multiple Earthed Neutral (MEN) berarti netral atau PEN dibumikan pada beberapa titik jaringan sesuai desain pemasok. Elektroda bumi pelanggan adalah bagian instalasi pelanggan dan tidak otomatis menjamin fungsi PEN.</p>
<h4>Rumus &amp; prosedur</h4><p>Minta data sistem dari operator jaringan: jenis suplai, lokasi titik pembumian, batas tanggung jawab, dan ketentuan penyambungan. Periksa kontinuitas PEN serta ikatan utama sesuai desain. Jangan menghitung impedansi gangguan hanya dari jumlah elektroda; diperlukan resistansi dan impedansi seluruh jalur, termasuk penghantar logam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jaringan dapat memiliki beberapa titik pembumian PEN, tetapi pelanggan tetap harus mempertahankan PEN masuk dan PE hilir sesuai ketentuan. Latihan 4.3: Buat daftar empat informasi yang perlu diminta dari operator sebelum menilai suplai TN-C-S.</p>
<h4>Batas Cakupan</h4><p>Lokasi dan jumlah pembumian berulang ditetapkan oleh desain jaringan dan aturan setempat; tidak dapat digeneralisasi untuk semua sambungan.</p>
<h4>Keterkaitan</h4><p>Pemahaman ini penting untuk menilai risiko putus PEN pada subbab D dan koordinasi dengan pemasok.</p>
<h4>Kesalahan umum</h4><p>Menganggap elektroda lokal dapat menggantikan PEN yang putus, atau memasang pembumian jaringan tanpa persetujuan operator.</p>
</details>
<details><summary><h3>D. Risiko putus PEN pada sambungan PLN dan lonjakan tegangan BKT</h3></summary>
<p><strong>Brief:</strong> Meninjau mekanisme bahaya ketika penghantar PEN terputus pada suplai TN-C-S.</p>
<h4>Tujuan</h4><p>Memahami bahwa putus PEN dapat menaikkan potensial BKT terhadap bumi dan menimbulkan bahaya kejut listrik, bergantung pada kondisi jaringan dan beban.</p>
<h4>Poin bahasan</h4><ul>
<li>Dalam sistem TN, tindakan proteksi bergantung pada jalur gangguan dan pemutusan otomatis sesuai persyaratan. (Sumber: IEC 60364-4-41).</li>
<li>Tegangan sentuh dan kondisi pembumian harus dievaluasi berdasarkan konfigurasi sistem, bukan diasumsikan aman karena ada elektroda. (Sumber: IEEE Std 80-2013).</li>
<li>Pemeriksaan berkala dan pengujian instalasi membantu menemukan kerusakan serta ketidaksesuaian. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PEN putus berarti jalur gabungan netral-proteksi kehilangan kontinuitas. BKT dapat terangkat potensialnya karena hubungan ke titik netral beban dan jalur ikatan logam. Besar tegangan bergantung pada impedansi dan kondisi beban.</p>
<h4>Rumus &amp; prosedur</h4><p>Analisis harus memakai rangkaian ekivalen sumber, beban, PEN, elektroda, dan ikatan logam. Dalam model sederhana, tegangan pada titik netral beban bergantung pada pembagian impedansi; tidak ada satu nilai universal. Pemeriksaan dilakukan oleh personel kompeten dengan prosedur aman, tanpa menyentuh BKT untuk menguji keberadaan tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika PEN terputus dan jalur alternatif ke bumi berimpedansi tinggi, BKT yang terikat ke PEN dapat berada pada potensial berbahaya; nilai pastinya tidak dapat dihitung tanpa impedansi jaringan dan beban. Latihan 4.4: Gambar jalur arus dan tandai bagian yang berpotensi naik potensial saat PEN putus.</p>
<h4>Batas Cakupan</h4><p>Uraian ini tidak menggantikan kajian gangguan jaringan, pengukuran oleh tenaga kompeten, atau arahan operator PLN.</p>
<h4>Keterkaitan</h4><p>Risiko ini menjadi alasan perlunya pengawasan tegangan dan ikatan penyama potensial yang dirancang benar.</p>
<h4>Kesalahan umum</h4><p>Mengira pemutus arus lebih pasti memutus gangguan PEN, atau menganggap pembumian berulang menghilangkan seluruh risiko.</p>
</details>
<details><summary><h3>E. Mitigasi dengan relai pemantau tegangan dan ikatan penyama potensial</h3></summary>
<p><strong>Brief:</strong> Membahas lapisan mitigasi, batasnya, dan koordinasi dengan proteksi utama.</p>
<h4>Tujuan</h4><p>Menjelaskan pemantauan tegangan dan penyamaan potensial sebagai langkah desain tambahan, bukan pengganti kontinuitas PEN atau tindakan proteksi wajib.</p>
<h4>Poin bahasan</h4><ul>
<li>Ikatan penyama potensial menghubungkan bagian konduktif yang relevan untuk mengurangi beda potensial berbahaya. (Sumber: IEC 60364-5-54).</li>
<li>Perlindungan terhadap kejut listrik memerlukan koordinasi tindakan proteksi dan pemutusan otomatis sesuai sistem. (Sumber: IEC 60364-4-41).</li>
<li>Pemasangan dan pemeriksaan peralatan listrik di tempat kerja harus memperhatikan keselamatan dan kompetensi pelaksana. (Sumber: Permenaker RI No. 12 Tahun 2015 jo. No. 33 Tahun 2015).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Relai pemantau tegangan mengawasi besaran yang dirancang untuk dideteksi dan dapat memerintah pemutus yang sesuai. Ikatan penyama potensial menyatukan bagian konduktif tertentu; ia tidak menjamin potensial terhadap bumi selalu nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan kondisi gangguan yang hendak dideteksi, titik ukur, rentang ambang dan waktu tunda berdasarkan studi serta petunjuk pabrikan. Pastikan relai mengendalikan perangkat pemutus yang sesuai, diuji fungsinya, dan tidak memutus PE. Desain ikatan harus mematuhi ketentuan ukuran, rute, dan cakupan instalasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: relai dapat dipilih untuk mendeteksi kondisi tegangan abnormal lalu memerintahkan pemutus suplai; nilai ambang dan waktu tidak ditetapkan universal. Latihan 4.5: Susun daftar uji penerimaan untuk relai, pemutus, dan ikatan penyama potensial.</p>
<h4>Batas Cakupan</h4><p>Relai bukan pengganti penghantar PE, pemutusan otomatis, atau perbaikan sambungan PEN. Penetapan ambang perlu analisis sistem dan koordinasi pemasok.</p>
<h4>Keterkaitan</h4><p>Mitigasi ini melengkapi penilaian bahaya putus PEN di subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap relai tegangan mendeteksi semua putus PEN, atau menghubungkan PE melalui kontak relai yang dapat membuka jalur proteksi.</p>
</details>
<details><summary><h3>F. Studi perbandingan biaya tembaga TN-S vs TN-C-S pada gedung 5 lantai</h3></summary>
<p><strong>Brief:</strong> Membandingkan kebutuhan tembaga dengan asumsi transparan, tanpa menyatakan satu sistem selalu lebih murah.</p>
<h4>Tujuan</h4><p>Melatih estimasi awal biaya penghantar. Perbandingan final harus memasukkan desain, pemasangan, perlindungan, persyaratan operator, dan biaya siklus hidup.</p>
<h4>Poin bahasan</h4><ul>
<li>Pemilihan dan pemasangan penghantar harus mengikuti fungsi proteksi serta persyaratan penampang dan instalasi. (Sumber: IEC 60364-5-54).</li>
<li>Verifikasi desain dan hasil instalasi perlu dilakukan melalui inspeksi dan pengujian yang sesuai. (Sumber: IEC 60364-6).</li>
<li>Ketentuan instalasi nasional menjadi rujukan untuk desain dan pelaksanaan di Indonesia. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TN-S memiliki N dan PE terpisah sepanjang jalur yang dibandingkan; TN-C-S memakai PEN pada bagian suplai lalu memisahkan N dan PE. Studi berikut hanya menghitung massa tembaga penghantar utama ilustratif, bukan seluruh gedung.</p>
<h4>Rumus &amp; prosedur</h4><p>Asumsi: jalur utama satu arah 60 m, tembaga dengan massa jenis 8.960 kg/m³, dan luas total penghantar TN-S 120 mm² (N 70 mm² ditambah PE 50 mm²), sedangkan PEN TN-C-S 70 mm². Massa = panjang × luas × massa jenis. TN-S: 60 × 120×10⁻⁶ × 8.960 = 64,512 kg. TN-C-S: 60 × 70×10⁻⁶ × 8.960 = 37,632 kg. Selisih 26,88 kg; biaya = massa × harga per kg.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada harga asumsi Rp150.000/kg, selisih biaya material jalur tersebut Rp4.032.000. Latihan 4.6: Hitung ulang selisih jika panjang jalur 90 m dan harga tetap, dengan asumsi luas tidak berubah.</p>
<h4>Batas Cakupan</h4><p>Angka luas dan panjang adalah asumsi studi, bukan rekomendasi desain. Tidak mencakup cabang, rugi pemotongan, terminasi, pemasangan, atau kebutuhan operator.</p>
<h4>Keterkaitan</h4><p>Keputusan sistem harus mempertimbangkan keselamatan, kontinuitas PEN, kondisi suplai, dan biaya total, bukan massa tembaga saja.</p>
<h4>Kesalahan umum</h4><p>Membandingkan hanya harga kabel tanpa kesetaraan fungsi dan ukuran, atau menyimpulkan TN-C-S selalu lebih murah. Untuk latihan, selisih massa pada 90 m adalah 40,32 kg dan biaya Rp6.048.000.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Anatomi Sistem TT: Pembumian Sumber dan Instalasi Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas susunan elektrode TT, arus gangguan, proteksi GPAS, koordinasi tegangan sentuh, dan penerapannya.</p>

<details><summary><h3>A. Konfigurasi elektrode sumber (Rb) dan elektrode BKT lokal (Ra) terpisah</h3></summary>
<p><strong>Brief:</strong> Sistem TT memisahkan pembumian titik sumber dari pembumian bagian konduktif terbuka (BKT) instalasi pelanggan.</p>
<h4>Tujuan</h4><p>Mengenali jalur pembumian dan mencegah anggapan bahwa konduktor netral merupakan konduktor proteksi di dalam instalasi TT.</p>
<h4>Poin bahasan</h4><ul>
<li>Netral sumber, umumnya titik netral transformator, dibumikan melalui elektrode sumber dengan resistans pembumian $R_B$. (Sumber: IEC 60364-1).</li>
<li>BKT peralatan pelanggan dihubungkan ke konduktor proteksi PE dan elektrode instalasi lokal dengan resistans $R_A$. (Sumber: IEC 60364-5-54).</li>
<li>Elektrode pelanggan dan elektrode sumber merupakan bagian terpisah; jalur gangguan kembali melalui tanah dan pembumian sumber. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$R_A$ menyatakan resistans elektrode pembumian instalasi beserta bagian konduktif terkait yang diperhitungkan untuk proteksi. $R_B$ adalah resistans elektrode pembumian sumber. Huruf T menandai hubungan langsung ke bumi; huruf kedua T menandai pembumian BKT yang independen dari pembumian sumber. Nilai aktual dipengaruhi tanah, geometri elektrode, sambungan, dan kondisi musiman.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar jalur dari fasa melalui gangguan BKT, PE, elektrode lokal, tanah, elektrode sumber, lalu kembali ke sumber. Ukur resistans elektrode dengan metode yang sesuai, periksa kontinuitas PE, dan pastikan tidak ada hubungan N–PE yang tidak diizinkan di sisi pelanggan. Nilai resistans tanah bukan pengganti pemeriksaan seluruh lintasan gangguan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: elektrode lokal terukur $R_A=40\ \Omega$ dan elektrode sumber diasumsikan $R_B=2\ \Omega$; jumlah keduanya saja tidak menentukan keselamatan tanpa pemeriksaan GPAS dan kondisi gangguan. Latihan 5.1: Buat skema jalur arus gangguan TT dan tandai lokasi $R_A$, $R_B$, PE, serta N.</p>
<h4>Batas Cakupan</h4><p>Nilai elektrode tidak dapat ditetapkan hanya dari jenis tanah secara umum. Desain, pengukuran, dan penerimaan harus mengikuti standar serta kondisi lokasi.</p>
<h4>Keterkaitan</h4><p>Pemisahan elektrode menjelaskan impedans lintasan yang dibahas pada B dan kebutuhan proteksi otomatis pada C.</p>
<h4>Kesalahan umum</h4><p>Menyamakan PE dengan N, menganggap elektrode lokal terhubung langsung ke netral pelanggan, atau mengabaikan kontinuitas konduktor proteksi.</p>
</details>

<details><summary><h3>B. Karakteristik arus gangguan bumi rendah akibat impedans tanah total</h3></summary>
<p><strong>Brief:</strong> Impedans lintasan melalui tanah dapat membatasi arus gangguan sehingga pemutus arus lebih belum tentu bekerja cepat.</p>
<h4>Tujuan</h4><p>Memahami mengapa gangguan fasa-ke-BKT pada TT berbeda dari hubung singkat fasa-netral dan perlu dinilai sebagai lintasan lengkap.</p>
<h4>Poin bahasan</h4><ul>
<li>Arus gangguan ditentukan impedans total sumber, penghantar, titik gangguan, elektrode, dan tanah. (Sumber: IEC 60364-4-41).</li>
<li>Resistans elektrode yang relatif besar dapat menghasilkan arus lebih kecil daripada arus operasi cepat sekering atau pemutus arus lebih. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
<li>Pengukuran dan verifikasi instalasi diperlukan; perkiraan resistans tanah saja tidak membuktikan waktu pemutusan. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Impedans lintasan gangguan $Z_s$ mencakup seluruh rangkaian yang dilalui arus gangguan. Untuk pendekatan sederhana, arus gangguan $I_f$ dapat diperkirakan dari tegangan fasa-ke-bumi dibagi $Z_s$. Tanah bukan penghantar ideal; nilai dan distribusi potensialnya berubah menurut kondisi lokasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan $I_f \approx U_0/Z_s$ hanya bila impedans rangkaian dapat diwakili secara memadai. Contoh estimasi resistif: $U_0=230\ \text{V}$ dan lintasan total $1.000\ \Omega$ memberi $I_f\approx0{,}23\ \text{A}$. Bandingkan dengan karakteristik perangkat proteksi dan waktu pemutusan yang disyaratkan; jangan menyimpulkan aman hanya dari nilai arus hitung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada estimasi $230\ \text{V}/1.000\ \Omega$, arusnya $0{,}23\ \text{A}$, yang dapat terlalu kecil untuk mengoperasikan proteksi arus lebih secara cepat. Latihan 5.2: Hitung estimasi arus untuk $U_0=230\ \text{V}$ dan $Z_s=500\ \Omega$, lalu jelaskan mengapa hasilnya belum membuktikan pemutusan aman.</p>
<h4>Batas Cakupan</h4><p>Model resistif ini ilustratif, bukan pengganti pengukuran, kurva perangkat, atau verifikasi waktu pemutusan sesuai standar.</p>
<h4>Keterkaitan</h4><p>Arus yang terbatas oleh impedans tanah menjadi alasan GPAS lazim dipakai dalam proteksi TT, dibahas pada C.</p>
<h4>Kesalahan umum</h4><p>Menganggap arus gangguan selalu cukup besar untuk memutus sekering, atau memakai tegangan nominal dibagi $R_A$ sebagai hasil pasti tanpa memperhitungkan lintasan lain.</p>
</details>

<details><summary><h3>C. Kewajiban mutlak penggunaan GPAS (RCD) untuk proteksi sentuh tak langsung</h3></summary>
<p><strong>Brief:</strong> GPAS mendeteksi ketakseimbangan arus dan dapat memutus gangguan ke bumi sebelum tegangan sentuh berlangsung lama.</p>
<h4>Tujuan</h4><p>Menjelaskan fungsi GPAS pada TT serta pentingnya memilih, memasang, dan menguji perangkat sesuai persyaratan instalasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Proteksi gangguan harus memenuhi persyaratan pemutusan otomatis; pada TT GPAS umumnya menjadi cara praktis ketika arus gangguan tidak mengoperasikan proteksi arus lebih dengan cukup cepat. (Sumber: IEC 60364-4-41).</li>
<li>Arus sisa nominal, waktu operasi, jenis perangkat, dan koordinasi harus sesuai rangkaian serta beban. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Pengujian berkala dan verifikasi operasi melengkapi pemasangan; tombol uji tidak menggantikan seluruh pengujian instalasi. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>GPAS atau RCD membandingkan arus pada penghantar aktif yang melewatinya. Ketakseimbangan yang mencapai kondisi operasi perangkat memicu pemutusan. $I_{\Delta n}$ adalah arus operasi sisa nominal. GPAS bukan pengganti PE, ikatan proteksi, proteksi arus lebih, ataupun praktik kerja aman.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih perangkat dan susun proteksi berdasarkan aturan pemutusan otomatis, arus beban, arus sisa, jenis gelombang gangguan yang mungkin, serta selektivitas bila ada beberapa tingkat. Verifikasi sambungan penghantar aktif melewati perangkat yang sama, PE tidak melewatinya sebagai penghantar aktif, lalu lakukan pemeriksaan dan pengujian dengan alat serta prosedur yang sesuai. GPAS tidak menjamin perlindungan bila seseorang menyentuh fasa dan netral sekaligus tanpa arus sisa yang terdeteksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk GPAS dengan $I_{\Delta n}=30\ \text{mA}$, arus sisa nominalnya $0{,}03\ \text{A}$; angka ini tidak sendirinya menyatakan waktu operasi atau kesesuaian bagi semua sirkit. Latihan 5.3: Jelaskan tiga pemeriksaan yang perlu dilakukan setelah GPAS terpasang pada sirkit TT.</p>
<h4>Batas Cakupan</h4><p>Pemilihan tipe dan waktu tidak dapat diputuskan hanya dari nilai $I_{\Delta n}$. Ketentuan khusus lokasi dan peralatan dapat menambah persyaratan.</p>
<h4>Keterkaitan</h4><p>Hubungan antara $R_A$, arus operasi GPAS, dan tegangan sentuh dibahas pada D.</p>
<h4>Kesalahan umum</h4><p>Menganggap GPAS menggantikan PE, mengabaikan selektivitas, atau menyatakan tombol uji sebagai bukti tunggal bahwa seluruh instalasi memenuhi syarat.</p>
</details>

<details><summary><h3>D. Syarat koordinasi RA × Ia ≤ 50 V pada lingkungan kering dan 25 V lembap</h3></summary>
<p><strong>Brief:</strong> Kriteria tegangan sentuh konvensional menghubungkan resistans pembumian dengan arus operasi proteksi.</p>
<h4>Tujuan</h4><p>Menggunakan kriteria koordinasi secara benar dan memahami bahwa batas tegangan bergantung pada kondisi serta ketentuan yang berlaku.</p>
<h4>Poin bahasan</h4><ul>
<li>Dalam proteksi TT dengan GPAS, hubungan konvensional dinyatakan $R_A I_{\Delta n}\leq U_L$. (Sumber: IEC 60364-4-41).</li>
<li>Nilai konvensional $U_L$ umumnya 50 V AC; nilai lebih rendah dapat ditetapkan untuk kondisi khusus oleh standar atau aturan yang berlaku. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Nilai 25 V tidak boleh dianggap otomatis berlaku untuk setiap ruang yang disebut lembap tanpa merujuk ketentuan lokasi. (Sumber: IEC 60364-7-710 (Medis)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$R_A$ adalah resistans yang relevan bagi pembumian protektif; $I_{\Delta n}$ adalah arus sisa nominal GPAS; $U_L$ adalah batas tegangan sentuh konvensional yang dipakai untuk kondisi terkait. Persamaan merupakan kriteria koordinasi, bukan pengukuran langsung tegangan pada tubuh saat setiap gangguan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa $R_A I_{\Delta n}\leq U_L$, gunakan satuan konsisten (ohm kali ampere menghasilkan volt), lalu verifikasi waktu pemutusan, kontinuitas PE, dan kondisi pemasangan. Contoh dengan $R_A=100\ \Omega$ dan $I_{\Delta n}=0{,}03\ \text{A}$ menghasilkan $3\ \text{V}$, di bawah 50 V maupun 25 V; itu belum membuktikan seluruh persyaratan terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $100\ \Omega\times0{,}03\ \text{A}=3\ \text{V}$. Latihan 5.4: Untuk $R_A=160\ \Omega$ dan $I_{\Delta n}=0{,}1\ \text{A}$, hitung hasil kali dan nyatakan apakah memenuhi batas 25 V.</p>
<h4>Batas Cakupan</h4><p>Batas 25 V bukan aturan umum bagi semua lingkungan lembap. Tentukan dahulu klasifikasi lokasi dan persyaratan nasional atau khusus yang berlaku.</p>
<h4>Keterkaitan</h4><p>Kriteria ini menghubungkan nilai elektrode pada A dengan pilihan GPAS pada C, tetapi tetap memerlukan verifikasi menyeluruh.</p>
<h4>Kesalahan umum</h4><p>Menggunakan 50 V tanpa menilai kondisi khusus, menukar miliampere dengan ampere, atau menganggap hasil kali kecil sebagai bukti tunggal keselamatan.</p>
</details>

<details><summary><h3>E. Penerapan umum sistem TT pada rumah tinggal dan pelanggan TR PLN</h3></summary>
<p><strong>Brief:</strong> Penerapan TT perlu dipastikan dari susunan pembumian aktual, bukan diasumsikan hanya berdasarkan jenis pelanggan atau tegangan layanan.</p>
<h4>Tujuan</h4><p>Mengenali pertimbangan penerapan TT pada instalasi pelanggan tegangan rendah (TR) dan batas informasi umum tentang jaringan utilitas.</p>
<h4>Poin bahasan</h4><ul>
<li>Rumah tinggal dapat menggunakan TT bila BKT instalasi dibumikan melalui elektrode lokal yang terpisah dari pembumian sumber. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>TT menuntut koordinasi pembumian, PE, proteksi arus lebih, dan GPAS sesuai karakteristik instalasi. (Sumber: IEC 60364-4-41).</li>
<li>Susunan jaringan dan ketentuan sambungan pelanggan harus dikonfirmasi kepada pihak berwenang; label TR saja tidak menetapkan sistem pembumian pelanggan. (Sumber: IEC 60364-1).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TR berarti tegangan rendah. Sistem TT ditentukan oleh hubungan pembumian sumber dan BKT pelanggan, bukan semata-mata oleh nama layanan, bentuk meter, atau jumlah penghantar yang terlihat. Pelanggan wajib menilai instalasi pada sisi yang menjadi tanggung jawabnya sesuai ketentuan setempat.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi skema suplai melalui dokumen dan konfirmasi pemasok, telusuri netral dan PE, periksa elektrode lokal serta kontinuitas, lalu verifikasi GPAS dan waktu pemutusan. Ukur kondisi pembumian dan dokumentasikan hasil. Jangan membuat hubungan N–PE atau mengubah pembumian sumber tanpa persetujuan dan rancangan yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: rumah dengan suplai 230 V dan elektrode BKT lokal belum dapat dipastikan sebagai TT hanya dari dua informasi tersebut; perlu identifikasi hubungan netral sumber dan pemeriksaan skema. Latihan 5.5: Susun daftar empat bukti yang diperlukan sebelum menyimpulkan instalasi pelanggan merupakan TT.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan bahwa semua pelanggan TR PLN memakai TT. Susunan jaringan dapat berbeda menurut lokasi, desain, dan ketentuan sambungan yang berlaku.</p>
<h4>Keterkaitan</h4><p>Penetapan sistem yang benar menentukan penerapan konsep elektrode A, arus gangguan B, GPAS C, dan koordinasi D.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua rumah atau semua pelanggan PLN memiliki sistem identik, menyatukan N dan PE sembarangan, atau mengabaikan pemeriksaan serta ketentuan pemasok.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Anatomi Sistem IT: Titik Netral Terisolasi atau Impedans Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip operasi, pemantauan isolasi, proteksi gangguan, dan penggunaan konduktor N pada sistem IT.</p>

<details><summary><h3>A. Prinsip operasi kontinu pada gangguan bumi pertama (single fault)</h3></summary>
  <p><strong>Brief:</strong> Sistem IT memungkinkan operasi berlanjut sementara setelah gangguan bumi pertama, dengan syarat gangguan dideteksi dan ditangani.</p>
  <h4>Tujuan</h4><p>Memahami mengapa arus gangguan pertama dapat terbatas dan kapan kontinuitas operasi masih dapat dipertahankan dengan aman.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Titik aktif sumber diisolasi dari bumi atau dihubungkan ke bumi melalui impedans; bagian konduktif terbuka tetap dibumikan. (Sumber: IEC 60364-1)</li>
    <li>Gangguan pertama ke bumi umumnya menghasilkan arus melalui kapasitansi jaringan dan impedans pembumian, bukan lintasan balik berimpedans rendah seperti sistem TN. (Sumber: IEC 60364-4-41)</li>
    <li>Kontinuitas bukan izin mengabaikan gangguan: lokasi gangguan harus dicari dan diperbaiki secepatnya. (Sumber: IEC 60364-6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IT menyatakan hubungan sumber ke bumi: I berarti sumber terisolasi atau terhubung melalui impedans, sedangkan T menyatakan bagian konduktif terbuka dibumikan. $U_0$ ialah tegangan nominal aktif-ke-bumi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konfigurasi sumber, kontinuitas PE, dan hasil pemantauan isolasi. Arus gangguan pertama bergantung pada kebocoran kapasitif serta impedans sistem; jangan menganggap nilainya nol atau selalu aman. Verifikasi koordinasi proteksi dan batas tegangan sentuh menurut rancangan instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada jaringan $230\ \text{V}$, satu konduktor aktif menyentuh rangka. Sistem dapat terus menyuplai beban jika arus pertama terbatas dan kondisi proteksi terpenuhi. Latihan 6.1: Uraikan tindakan operator setelah alarm gangguan pertama muncul pada panel IT.</p>
  <h4>Batas Cakupan</h4><p>Kontinuitas operasi tidak menggantikan penilaian risiko, inspeksi, atau ketentuan pemutusan otomatis yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Konsep ini terkait dengan arus kapasitif pada subbab B dan deteksi IMD pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem IT kebal gangguan, atau membiarkan gangguan pertama tanpa alarm, pelacakan, dan perbaikan.</p>
</details>

<details><summary><h3>B. Besar arus gangguan kapasitif bocor bumi dan tegangan sentuh rendah</h3></summary>
  <p><strong>Brief:</strong> Kapasitansi total konduktor aktif terhadap bumi menentukan komponen arus gangguan pertama pada sistem IT.</p>
  <h4>Tujuan</h4><p>Mengestimasi arus kapasitif secara awal dan memahami bahwa tegangan sentuh bergantung pada arus serta impedans lintasan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Setiap penghantar aktif memiliki kapasitansi terhadap bumi; kabel panjang dan banyak beban dapat menaikkan kapasitansi total. (Sumber: IEC 60364-4-41)</li>
    <li>Untuk pendekatan seimbang, arus kapasitif gangguan pertama dapat diperkirakan dengan $I_c \approx 2\pi f C U_0$. (Sumber: IEC 60364-1)</li>
    <li>Evaluasi tegangan sentuh perlu memperhitungkan pembumian, lintasan arus, dan kondisi lokasi; rumus sederhana tidak menggantikan verifikasi keselamatan. (Sumber: IEEE Std 80-2013)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>$I_c$ adalah arus kapasitif total, $f$ frekuensi, $C$ kapasitansi ekuivalen aktif-ke-bumi, dan $U_0$ tegangan aktif-ke-bumi. Rumus mengasumsikan kapasitansi ekuivalen yang relevan terhadap gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai kapasitansi dari data kabel atau pengukuran yang sesuai. Hitung $I_c$ dengan satuan konsisten; kemudian evaluasi tegangan sentuh menggunakan model pembumian dan proteksi instalasi. Nilai arus aktual dapat mencakup komponen resistif dan harmonik, sehingga hasil pendekatan bukan bukti tunggal keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f=50\ \text{Hz}$, $C=1\ \mu\text{F}$, dan $U_0=230\ \text{V}$, $I_c \approx 2\pi(50)(1\times10^{-6})(230)=0{,}0723\ \text{A}$. Latihan 6.2: Hitung pendekatan $I_c$ bila kapasitansi total menjadi $3\ \mu\text{F}$ pada tegangan dan frekuensi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini bukan metode lengkap untuk menentukan tegangan sentuh yang diizinkan atau memilih alat proteksi.</p>
  <h4>Keterkaitan</h4><p>Estimasi arus membantu penilaian prinsip gangguan pertama pada subbab A dan kebutuhan pemantauan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi seluruh jaringan, memakai tegangan antar-fasa sebagai $U_0$ tanpa alasan, atau menyamakan arus kapasitif dengan arus total.</p>
</details>

<details><summary><h3>C. Fungsi Insulation Monitoring Device (IMD) untuk deteksi dini resistans isolasi</h3></summary>
  <p><strong>Brief:</strong> IMD memantau resistans isolasi jaringan IT terhadap bumi dan memberi peringatan sebelum kondisi memburuk.</p>
  <h4>Tujuan</h4><p>Menjelaskan peran IMD, batas fungsinya, serta tindak lanjut yang diperlukan setelah alarm.</p>
  <h4>Poin bahasan</h4><ul>
    <li>IMD memantau resistans isolasi sistem IT saat beroperasi dan memberi sinyal saat nilai melewati ambang yang disetel. (Sumber: IEC 60364-4-41)</li>
    <li>Alarm harus dapat diketahui petugas yang bertanggung jawab; setelan dan cara indikasi mengikuti rancangan serta petunjuk perangkat. (Sumber: IEC 60364-6)</li>
    <li>IMD mendeteksi penurunan isolasi, tetapi tidak dengan sendirinya menentukan lokasi gangguan atau menggantikan proteksi arus lebih. (Sumber: IEC 60364-1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IMD adalah perangkat pemantau resistans isolasi jaringan aktif terhadap bumi. $R_{iso}$ menyatakan resistans isolasi ekuivalen terukur; ambang alarm ditetapkan sesuai standar, jenis jaringan, dan desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kompatibilitas IMD dengan jenis sistem dan beban, termasuk penyearah atau komponen elektronik. Uji fungsi alarm dan rangkaian indikasi sesuai prosedur pabrikan. Saat alarm, catat kondisi, gunakan pencari gangguan yang sesuai, isolasi bagian bermasalah secara terkendali, lalu ukur dan perbaiki sebelum mengembalikan instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panel IT menunjukkan penurunan $R_{iso}$ dari kondisi normal hingga melewati ambang alarm yang disetel; petugas menerima alarm dan melacak sirkuit tanpa langsung menganggap IMD sebagai pemutus. Latihan 6.3: Susun urutan tindakan aman setelah alarm muncul saat proses kritis berjalan.</p>
  <h4>Batas Cakupan</h4><p>Nilai ambang universal tidak ditetapkan di sini; rujuk standar yang berlaku, desain, dan dokumentasi perangkat.</p>
  <h4>Keterkaitan</h4><p>IMD mendukung operasi setelah gangguan pertama (A) dan membantu mencegah gangguan kedua (D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap alarm IMD otomatis memutus suplai, atau melakukan uji isolasi tanpa memperhatikan beban elektronik yang terhubung.</p>
</details>

<details><summary><h3>D. Penanganan gangguan bumi kedua yang menyerupai hubung pendek antar-fasa</h3></summary>
  <p><strong>Brief:</strong> Gangguan kedua pada penghantar aktif lain dapat membentuk lintasan arus besar melalui PE dan bagian konduktif.</p>
  <h4>Tujuan</h4><p>Memahami risiko gangguan kedua serta pentingnya pemutusan otomatis dan koordinasi proteksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jika gangguan pertama belum dihilangkan, gangguan kedua pada konduktor berbeda dapat menghasilkan arus setara gangguan antar-fasa melalui lintasan pembumian. (Sumber: IEC 60364-4-41)</li>
    <li>PE dan ikatan ekuipotensial harus membentuk lintasan gangguan yang memadai agar perangkat proteksi dapat bekerja. (Sumber: IEC 60364-5-54)</li>
    <li>Verifikasi kontinuitas konduktor proteksi, impedans lintasan, dan waktu pemutusan sebagai bagian pemeriksaan instalasi. (Sumber: IEC 60364-6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gangguan kedua ialah gangguan isolasi tambahan pada konduktor aktif lain sebelum gangguan pertama diperbaiki. $Z_s$ adalah impedans lintasan gangguan yang relevan untuk evaluasi pemutusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis arus gangguan dengan konfigurasi pembumian aktual, panjang penghantar, PE, dan perangkat proteksi. Secara pendekatan, $I_f=U/Z_s$ untuk tegangan dan lintasan yang sesuai; jangan memilih tegangan tanpa memeriksa topologi sumber. Pastikan proteksi memutus dalam waktu yang diwajibkan, lalu cari dan perbaiki kedua titik gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua penghantar aktif berbeda masing-masing menyentuh rangka pada sirkuit yang terhubung PE; arus dapat mengalir melalui kedua rangka dan PE, sehingga proteksi harus memutus. Latihan 6.4: Sebutkan data instalasi yang diperlukan untuk memeriksa apakah pemutus bekerja dalam waktu yang dipersyaratkan.</p>
  <h4>Batas Cakupan</h4><p>Nilai arus dan waktu pemutusan harus dihitung untuk instalasi nyata; contoh tidak menetapkan ukuran pemutus.</p>
  <h4>Keterkaitan</h4><p>Pencegahan bergantung pada alarm IMD (C), pembumian, dan pemilihan proteksi termasuk untuk penghantar N (F).</p>
  <h4>Kesalahan umum</h4><p>Menganggap proteksi gangguan pertama otomatis menjamin keselamatan pada gangguan kedua.</p>
</details>

<details><summary><h3>E. Penerapan wajib sistem IT pada ruang operasi Grup 2 dan proses kritis</h3></summary>
  <p><strong>Brief:</strong> Pemilihan sistem IT medis mengikuti klasifikasi ruang dan sirkuit, bukan sekadar label “ruang operasi”.</p>
  <h4>Tujuan</h4><p>Membedakan ketentuan untuk lokasi medis Grup 2 dari penerapan sistem IT pada proses kritis nonmedis.</p>
  <h4>Poin bahasan</h4><ul>
    <li>IEC 60364-7-710 menetapkan persyaratan khusus lokasi medis; sistem IT medis digunakan pada sirkuit tertentu di lokasi Grup 2 sesuai ruang lingkup dan pengecualian standar. (Sumber: IEC 60364-7-710)</li>
    <li>Klasifikasi Grup 2 dan jenis sirkuit harus ditentukan oleh pihak berwenang dalam desain fasilitas, bukan disimpulkan dari nama ruang saja. (Sumber: IEC 60364-7-710)</li>
    <li>Untuk proses kritis nonmedis, sistem IT dapat dipilih berdasarkan analisis risiko dan kebutuhan kontinuitas, bukan sebagai kewajiban umum. (Sumber: IEC 60364-4-41)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lokasi medis Grup 2 adalah klasifikasi lokasi menurut standar instalasi medis, berdasarkan penggunaan dan risiko pasien. Sistem IT medis memiliki persyaratan khusus, termasuk pemantauan isolasi dan alarm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan klasifikasi lokasi dan daftar sirkuit yang dicakup; periksa edisi standar serta ketentuan nasional yang berlaku. Rancang transformator, IMD medis, alarm, pembumian, dan pemeliharaan sesuai persyaratan. Untuk proses kritis, dokumentasikan analisis risiko, skenario gangguan, dan strategi pemulihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang operasi yang diklasifikasikan Grup 2 memerlukan evaluasi sirkuit yang melayani area pasien; tidak berarti setiap sirkuit di seluruh fasilitas harus IT. Latihan 6.5: Buat daftar informasi yang diperlukan untuk menetapkan klasifikasi dan cakupan sirkuit ruang tindakan.</p>
  <h4>Batas Cakupan</h4><p>Bab ini bukan pengganti penilaian klinis, klasifikasi lokasi oleh tenaga kompeten, atau teks lengkap standar dan regulasi lokal.</p>
  <h4>Keterkaitan</h4><p>Persyaratan pemantauan IMD pada lokasi medis terkait subbab C; koordinasi gangguan terkait subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan semua ruang operasi atau semua proses kritis wajib memakai IT tanpa menilai klasifikasi, sirkuit, dan pengecualian standar.</p>
</details>

<details><summary><h3>F. Penggunaan konduktor N pada sistem IT dan pertimbangan proteksinya</h3></summary>
  <p><strong>Brief:</strong> Penggunaan netral pada sistem IT memerlukan rancangan yang jelas karena N merupakan konduktor aktif dan dapat membawa arus.</p>
  <h4>Tujuan</h4><p>Memahami bahwa penghantar N tidak sama dengan PE dan harus dipertimbangkan dalam isolasi, pemutusan, serta pemantauan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konduktor N, bila digunakan, adalah konduktor aktif; jangan menghubungkannya ke PE secara sembarang di instalasi hilir. (Sumber: IEC 60364-1)</li>
    <li>Perangkat pemisah dan proteksi harus sesuai konfigurasi sistem serta memperhitungkan semua konduktor aktif yang perlu diputus. (Sumber: IEC 60364-4-41)</li>
    <li>Pemilihan dan identifikasi konduktor, termasuk PE, mengikuti ketentuan instalasi dan pemeriksaan yang berlaku. (Sumber: IEC 60364-5-54)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N adalah konduktor yang terhubung ke titik netral sumber jika titik tersebut tersedia; PE adalah konduktor proteksi. Pada sistem IT, titik netral dapat tidak dibumikan langsung atau dibumikan melalui impedans.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan diagram sumber menunjukkan hubungan titik netral ke bumi dan keberadaan N. Nilai kebutuhan pemutusan N dari standar, topologi, dan perangkat; jangan memutus PE. Periksa arus N, harmonik, koordinasi proteksi, dan kompatibilitas IMD. Dokumentasikan urutan pemisahan serta pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem IT tiga-fasa dengan N yang didistribusikan harus dirancang agar pemutusan rangkaian tidak meninggalkan konduktor aktif yang berbahaya; PE tetap tersambung. Latihan 6.6: Identifikasi pemeriksaan yang diperlukan sebelum menambahkan N ke panel IT yang sudah beroperasi.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan pemutusan N bergantung pada konfigurasi dan aturan setempat; jangan menganggap satu susunan berlaku untuk semua sistem IT.</p>
  <h4>Keterkaitan</h4><p>Konfigurasi N memengaruhi analisis gangguan pertama (A), cakupan IMD (C), dan lintasan gangguan kedua (D).</p>
  <h4>Kesalahan umum</h4><p>Menyatukan N dan PE di hilir, menganggap N selalu aman disentuh, atau mengabaikan pengaruh N terhadap pemantauan isolasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Pemutusan Otomatis Suplai (ADS) Menurut IEC 60364-4-41</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas waktu pemutusan, arus gangguan, pemilihan proteksi, dan verifikasi ADS pada instalasi tegangan rendah.</p>
<details><summary><h3>A. Waktu pemutusan maksimum 0,4 detik (TN) dan 0,2 detik (TT) pada 230 V</h3></summary>
  <p><strong>Brief:</strong> Waktu pemutusan bergantung pada sistem pembumian, tegangan ke bumi, dan jenis sirkuit.</p>
  <h4>Tujuan</h4><p>Memastikan gangguan isolasi pada sirkuit akhir diputus sebelum menimbulkan bahaya sentuh yang tidak dapat diterima.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada U<sub>0</sub> 230 V, batas tabel untuk sirkuit akhir tertentu ialah 0,4 s pada TN dan 0,2 s pada TT. (Sumber: IEC 60364-4-41).</li>
    <li>U<sub>0</sub> adalah tegangan nominal AC antara konduktor aktif dan bumi; nilai sistem aktual harus dipastikan. (Sumber: IEC 60364-1).</li>
    <li>Waktu berlaku bergantung pada jenis sirkuit dan kondisi pengecualian dalam standar; jangan menerapkan angka tabel tanpa klasifikasi sirkuit. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ADS adalah pemutusan otomatis suplai oleh alat proteksi saat gangguan. t<sub>a</sub> menyatakan waktu operasi alat, sedangkan U<sub>0</sub> menyatakan tegangan nominal ke bumi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi TN atau TT, ukur atau tetapkan U<sub>0</sub>, klasifikasikan sirkuit, lalu bandingkan waktu operasi proteksi dengan batas yang berlaku. Pastikan jenis alat dan kurvanya menghasilkan waktu tersebut pada arus gangguan terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirkuit akhir TN pada U<sub>0</sub> = 230 V dengan batas 0,4 s harus diputus paling lambat 0,4 s. Latihan 7.1: tentukan batas tabel untuk sirkuit akhir TT pada 230 V dan jelaskan data yang perlu diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Nilai ini bukan batas universal untuk semua sirkuit; fungsi sirkuit, sistem, serta ketentuan khusus instalasi dapat mengubah persyaratan.</p>
  <h4>Keterkaitan</h4><p>Waktu pemutusan harus dibuktikan melalui arus gangguan, karakteristik alat proteksi, dan impedans jalur gangguan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan TN dengan TT, menganggap U<sub>0</sub> sama dengan tegangan antarfasa, atau memakai batas sirkuit akhir untuk seluruh instalasi.</p>
</details>
<details><summary><h3>B. Batas waktu pemutusan 5 detik untuk sirkuit distribusi dan tetap</h3></summary>
  <p><strong>Brief:</strong> Batas yang lebih panjang dapat berlaku pada sirkuit selain sirkuit akhir tertentu, dengan syarat standar dipenuhi.</p>
  <h4>Tujuan</h4><p>Membedakan persyaratan sirkuit distribusi dari batas waktu sirkuit akhir, tanpa mengurangi keselamatan terhadap tegangan sentuh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada TN, waktu sampai 5 s dapat diizinkan untuk sirkuit distribusi dan sirkuit yang tidak tercakup batas sirkuit akhir tabel. (Sumber: IEC 60364-4-41).</li>
    <li>Pada TT, batas umum untuk sirkuit distribusi yang relevan adalah 1 s, bukan 5 s; periksa ketentuan dan edisi standar yang berlaku. (Sumber: IEC 60364-4-41).</li>
    <li>Sirkuit tetap tidak otomatis berhak atas 5 s; klasifikasi, aksesibilitas, dan perlindungan harus dinilai menurut aturan terkait. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sirkuit distribusi menyalurkan daya ke papan atau sirkuit lain. Sirkuit akhir menyuplai beban pemakai. Istilah “tetap” menjelaskan pemasangan/peralatan dan tidak dengan sendirinya menentukan batas waktu ADS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sistem pembumian dan klasifikasi sirkuit terlebih dahulu. Pilih batas waktu yang sesuai, lalu pastikan alat proteksi memutus dalam batas itu untuk arus gangguan minimum yang mungkin terjadi. Pada TT, verifikasi pula kondisi pembumian dan proteksi arus sisa bila digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sirkuit distribusi TN yang memenuhi cakupan ketentuan 5 s dapat memakai batas tersebut; nilai 5 s tidak dapat langsung dipindahkan ke TT. Latihan 7.2: klasifikasikan sirkuit distribusi TT dan sebutkan batas waktu umum yang harus diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Persetujuan 5 s bukan izin umum bagi semua sirkuit, dan tidak menggantikan koordinasi proteksi atau persyaratan perlindungan tambahan.</p>
  <h4>Keterkaitan</h4><p>Koordinasikan batas waktu dengan arus gangguan, impedans loop, selektivitas, dan proteksi sirkuit cabang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sistem boleh 5 s, atau menyimpulkan bahwa semua sirkuit tetap otomatis termasuk sirkuit distribusi.</p>
</details>
<details><summary><h3>C. Perhitungan arus gangguan minimum (If) pada sistem TN</h3></summary>
  <p><strong>Brief:</strong> Arus gangguan minimum menentukan apakah alat proteksi TN beroperasi cukup cepat.</p>
  <h4>Tujuan</h4><p>Menghitung arus gangguan fase-ke-PE/PEN yang tersedia dan membandingkannya dengan arus operasi proteksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dalam pendekatan loop sederhana, arus gangguan diperkirakan dari tegangan ke bumi dibagi impedans loop gangguan. (Sumber: IEC 60364-4-41).</li>
    <li>Impedans loop mencakup sumber, konduktor fase, dan jalur balik PE/PEN; sambungan dan suhu memengaruhi hasil. (Sumber: IEC 60364-5-54).</li>
    <li>Gunakan arus gangguan minimum yang realistis untuk memeriksa waktu pemutusan, bukan hanya arus hubung singkat maksimum. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I<sub>f</sub> adalah arus gangguan; Z<sub>s</sub> impedans loop gangguan; U<sub>0</sub> tegangan fase-ke-bumi; I<sub>a</sub> arus yang memastikan pemutusan dalam waktu yang disyaratkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan I<sub>f</sub> = U<sub>0</sub>/Z<sub>s</sub> sebagai pendekatan. Syarat ADS ialah Z<sub>s</sub> × I<sub>a</sub> ≤ U<sub>0</sub>. Tentukan U<sub>0</sub>, evaluasi Z<sub>s</sub> pada kondisi terburuk, pilih I<sub>a</sub> dari kurva alat untuk batas waktu target, lalu verifikasi pengukuran atau perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U<sub>0</sub> = 230 V dan Z<sub>s</sub> = 1,15 Ω memberi I<sub>f</sub> = 230/1,15 = 200 A. Latihan 7.3: hitung I<sub>f</sub> untuk U<sub>0</sub> = 230 V dan Z<sub>s</sub> = 1,84 Ω.</p>
  <h4>Batas Cakupan</h4><p>Rumus menganggap rangkaian ekuivalen sederhana; sumber nonlinier, impedans kompleks, variasi tegangan, dan kondisi termal perlu dipertimbangkan pada desain rinci.</p>
  <h4>Keterkaitan</h4><p>Hasil I<sub>f</sub> menjadi masukan untuk kurva trip MCB dan verifikasi Z<sub>s</sub> maksimum.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan impedans konduktor PE/PEN, memakai arus nominal sebagai I<sub>f</sub>, atau memakai nilai impedans dingin tanpa koreksi.</p>
</details>
<details><summary><h3>D. Koordinasi kurva trip MCB B, C, dan D dengan impedans Zs maksimum</h3></summary>
  <p><strong>Brief:</strong> Pemilihan kurva MCB harus memastikan arus gangguan cukup untuk mencapai pemutusan dalam waktu yang ditentukan.</p>
  <h4>Tujuan</h4><p>Menilai hubungan antara karakteristik magnetik MCB dan impedans loop maksimum yang diizinkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rentang trip magnetik tipikal ialah B: 3–5 In, C: 5–10 In, dan D: 10–20 In; acuan produk dan standar harus diperiksa. (Sumber: IEC 60364-4-41).</li>
    <li>Untuk jaminan berdasarkan ujung atas rentang, gunakan I<sub>a</sub> = k × I<sub>n</sub>, dengan k masing-masing 5, 10, atau 20. (Sumber: IEC 60364-6).</li>
    <li>Impedans maksimum berkurang saat kurva lebih lambat dipilih; pastikan kemampuan pemutusan dan koordinasi proteksi juga memadai. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I<sub>n</sub> adalah arus nominal MCB; k faktor trip magnetik yang dipilih; Z<sub>s,max</sub> impedans loop maksimum agar arus mencapai I<sub>a</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Z<sub>s,max</sub> = U<sub>0</sub>/(k × I<sub>n</sub>). Untuk pemeriksaan konservatif, ambil k pada batas atas kurva; cocokkan hasil dengan Z<sub>s</sub> terukur yang telah dikoreksi, dan gunakan kurva waktu-arus pabrikan untuk pembuktian akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada U<sub>0</sub> = 230 V dan MCB 16 A, Z<sub>s,max</sub> konservatif kurva B = 230/(5 × 16) = 2,875 Ω; kurva C = 1,4375 Ω; kurva D = 0,71875 Ω. Latihan 7.4: hitung Z<sub>s,max</sub> konservatif kurva C untuk MCB 10 A pada 230 V.</p>
  <h4>Batas Cakupan</h4><p>Rumus memakai trip magnetik sebagai pendekatan dan tidak menggantikan kurva waktu-arus, toleransi perangkat, batas waktu ADS, atau pemeriksaan kapasitas pemutusan.</p>
  <h4>Keterkaitan</h4><p>Bandingkan Z<sub>s,max</sub> dengan hasil ukur terkoreksi dan pastikan waktu trip sesuai klasifikasi sirkuit.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas bawah rentang untuk jaminan trip, mengabaikan toleransi, atau memilih kurva D tanpa memeriksa arus gangguan yang tersedia.</p>
</details>
<details><summary><h3>E. Verifikasi ADS pada suhu operasi konduktor (faktor koreksi 0,8)</h3></summary>
  <p><strong>Brief:</strong> Pemanasan konduktor menaikkan resistans, sehingga kondisi operasi perlu tercakup saat memeriksa Z<sub>s</sub>.</p>
  <h4>Tujuan</h4><p>Mencegah kesimpulan aman yang keliru akibat menggunakan impedans konduktor pada suhu pengukuran yang lebih rendah daripada suhu operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Resistans konduktor meningkat ketika suhu naik; perhitungan loop harus merepresentasikan kondisi terburuk yang relevan. (Sumber: IEC 60364-6).</li>
    <li>Faktor 0,8 kadang dipakai sebagai pendekatan lapangan untuk membatasi nilai Z<sub>s</sub> terukur dingin terhadap Z<sub>s,max</sub>; penerapannya perlu mengikuti metode yang disetujui. (Sumber: SNI 0225:2020).</li>
    <li>Jika memakai faktor tersebut, terapkan konsisten dan jangan mengoreksi dua kali bagian impedans yang sama. (Sumber: IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Z<sub>s,ukur</sub> adalah impedans loop hasil ukur; Z<sub>s,max</sub> batas dari U<sub>0</sub>/I<sub>a</sub>. Faktor 0,8 merupakan pendekatan koreksi, bukan konstanta universal untuk semua instalasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pendekatan faktor 0,8, syarat praktisnya Z<sub>s,ukur</sub> ≤ 0,8 × Z<sub>s,max</sub>. Alternatifnya, hitung impedans panas dari bagian konduktor menggunakan data material, panjang, luas penampang, dan suhu, lalu verifikasi Z<sub>s,panas</sub> × I<sub>a</sub> ≤ U<sub>0</sub>. Pilih satu metode yang dapat dibenarkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila Z<sub>s,max</sub> = 2,875 Ω, batas ukur dengan faktor 0,8 ialah 0,8 × 2,875 = 2,3 Ω. Latihan 7.5: untuk Z<sub>s,max</sub> = 1,84 Ω, tentukan batas Z<sub>s,ukur</sub> memakai faktor 0,8.</p>
  <h4>Batas Cakupan</h4><p>Faktor 0,8 tidak menggantikan pengukuran yang benar, koreksi rinci resistans, atau ketentuan nasional dan edisi standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Gunakan hasil koreksi bersama arus gangguan minimum, kurva proteksi, serta batas waktu pemutusan ADS.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan Z<sub>s,max</sub> dengan faktor yang keliru, menerapkan 0,8 pada hasil panas, atau mengabaikan faktor koreksi karena nilai ukur tampak kecil.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Ikatan Penyama Potensial Proteksi Utama dan Suplemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, pemasangan, pemeriksaan, dan batas ikatan penyama potensial pada instalasi tegangan rendah.</p>

<details><summary><h3>A. Pipa air, gas, HVAC, dan tulangan baja sebagai BKE bangunan</h3></summary>
  <p><strong>Brief:</strong> Identifikasi bagian konduktif asing yang berpotensi membawa potensial dari luar ke dalam bangunan, lalu hubungkan sesuai fungsi dan ketentuan instalasi.</p>
  <h4>Tujuan</h4><p>Mengurangi beda potensial berbahaya antara bagian konduktif asing dan bagian konduktif terbuka yang dapat disentuh bersamaan. Ikatan bukan pengganti konduktor proteksi atau pembumian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pipa air logam, pipa gas logam, dan saluran HVAC diperiksa pada titik masuk; ikat bagian yang memenuhi definisi BKE, bukan otomatis setiap segmen. (Sumber: IEC 60364-4-41).</li>
    <li>Tulangan atau rangka baja dapat menjadi BKE bila kontinu, dapat diakses untuk sambungan, dan kontinuitasnya dipastikan; jangan menganggap sambungan mekanis selalu menjamin kontinuitas listrik. (Sumber: IEC 60364-5-54).</li>
    <li>Jangan menyisipkan ikatan yang mengganggu fungsi, persyaratan utilitas, proteksi korosi, atau ketentuan khusus instalasi medis dan pengisian EV. (Sumber: IEC 60364-7-710, IEC 60364-7-722).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>BKE ialah bagian konduktif yang bukan bagian instalasi listrik, tetapi dapat membawa potensial, umumnya potensial bumi. BKT ialah bagian konduktif terbuka peralatan listrik yang dapat menjadi bertegangan saat terjadi gangguan. MET adalah terminal pembumian utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri jalur masuk utilitas, identifikasi material dan kontinuitas, lalu tentukan titik ikat ke MET. Gunakan klem yang sesuai material dan lingkungan; dokumentasikan sambungan tersembunyi. Hindari mengandalkan pipa sebagai elektrode atau konduktor proteksi kecuali rancangan dan aturan yang berlaku secara khusus mengizinkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa air baja masuk bangunan dan tersambung ke jaringan logam luar; evaluasi sebagai BKE dan ikat pada titik masuk yang dapat diperiksa. Latihan 8.1: tentukan pemeriksaan yang diperlukan sebelum memutuskan apakah saluran HVAC berlapis logam perlu diikat.</p>
  <h4>Batas Cakupan</h4><p>Keputusan akhir mengikuti standar nasional yang berlaku, rancangan, kondisi aktual, serta persyaratan pemilik jaringan gas atau air. Jangan mengubah pipa utilitas tanpa persetujuan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan penampang konduktor pada Subbab B dan verifikasi koneksi di MET pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengikat semua benda logam tanpa penilaian, memakai pipa sebagai jalur arus gangguan, atau mengabaikan korosi dan kontinuitas sambungan.</p>
</details>

<details><summary><h3>B. Penampang minimum konduktor ikatan utama dan ikatan suplemen</h3></summary>
  <p><strong>Brief:</strong> Ukuran konduktor dipilih berdasarkan fungsi ikatan, konduktor proteksi terkait, material, metode pemasangan, dan aturan nasional yang berlaku.</p>
  <h4>Tujuan</h4><p>Menjamin konduktor ikatan cukup kuat secara listrik dan mekanis untuk mempertahankan penyamaan potensial selama kondisi gangguan yang dipersyaratkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk ikatan utama, IEC 60364-5-54 menetapkan dasar ukuran terkait konduktor proteksi terbesar, dengan batas minimum dan maksimum tembaga sesuai ketentuan standar; verifikasi edisi adopsi nasional. (Sumber: IEC 60364-5-54).</li>
    <li>Ikatan suplemen ditentukan menurut hubungan bagian yang diikat, konduktor proteksi terkait, perlindungan mekanis, dan persyaratan instalasi khusus; jangan memakai satu ukuran universal. (Sumber: IEC 60364-5-54).</li>
    <li>Ukuran ekuivalen aluminium atau material lain perlu mempertimbangkan konduktivitas, korosi, terminasi, dan aturan pemasangan; jangan menyamakan luas penampang begitu saja. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>$S$ menyatakan luas penampang konduktor dalam mm². Ikatan utama menghubungkan BKE ke MET; ikatan suplemen menghubungkan bagian konduktif tertentu untuk mengurangi beda potensial lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dahulu apakah konduktor merupakan ikatan utama atau suplemen. Untuk ikatan utama, gunakan aturan IEC yang mengaitkan ukurannya dengan konduktor proteksi terbesar, lalu terapkan minimum dan maksimum material yang ditentukan edisi berlaku. Untuk ikatan suplemen, ikuti aturan hubungan konduktor dan kondisi pemasangan yang relevan. Pilih ukuran standar berikutnya yang memenuhi hasil dan dokumentasikan dasar pemilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila aturan yang berlaku mensyaratkan ikatan utama tembaga sekurang-kurangnya setengah ukuran konduktor proteksi terbesar, untuk 16 mm² hasil perbandingan ialah 8 mm² sebelum penerapan minimum standar dan pemilihan ukuran standar. Latihan 8.2: tentukan data instalasi yang harus dikumpulkan untuk memilih ikatan suplemen antara dua BKT.</p>
  <h4>Batas Cakupan</h4><p>Contoh perbandingan bukan pengganti tabel, pengecualian, atau aturan penampang minimum dalam edisi standar yang berlaku. Penampang juga harus memenuhi ketahanan mekanis dan kondisi lingkungan.</p>
  <h4>Keterkaitan</h4><p>Ukuran terpilih harus sesuai terminal MET dan cara pengujian kontinuitas yang dibahas pada Subbab C dan E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua ikatan harus sebesar konduktor proteksi, menerapkan ukuran minimum tanpa memeriksa fungsi, atau mengabaikan material dan perlindungan mekanis.</p>
</details>

<details><summary><h3>C. Terminal Pembumian Utama (MET) dan koneksi terukur ke elektrode</h3></summary>
  <p><strong>Brief:</strong> MET menjadi titik penghubung yang terkoordinasi bagi konduktor proteksi, ikatan utama, dan konduktor pembumian sesuai rancangan.</p>
  <h4>Tujuan</h4><p>Menyediakan titik terminasi yang dapat diidentifikasi, diperiksa, dan diuji untuk sistem pembumian serta ikatan penyama potensial.</p>
  <h4>Poin bahasan</h4><ul>
    <li>MET mengumpulkan sambungan yang ditentukan rancangan; setiap terminasi harus kuat, terlindung, dapat dikenali, dan tidak menimbulkan korosi yang merusak. (Sumber: IEC 60364-5-54).</li>
    <li>Konduktor pembumian menghubungkan MET ke elektrode melalui jalur yang dirancang; sediakan sarana pemisah atau sambungan uji bila dipersyaratkan dan aman dioperasikan. (Sumber: SNI 0225:2020).</li>
    <li>Pemeriksaan awal mencakup inspeksi visual, kontinuitas, dan pengujian pembumian yang sesuai konfigurasi; hasil harus dicatat beserta metode dan kondisi pengukuran. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MET adalah terminal atau batang utama yang menjadi titik bersama bagi pembumian dan ikatan proteksi yang ditetapkan. Elektrode bumi menyediakan hubungan listrik dengan bumi; nilai resistans elektrode bukan ukuran langsung kontinuitas ikatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan instalasi dalam keadaan aman, periksa label, kekencangan, korosi, dan identitas konduktor. Uji kontinuitas jalur MET-ke-sambungan yang relevan menggunakan metode pengukuran resistans rendah. Pengujian resistans elektrode dilakukan terpisah dengan metode yang sesuai dan mempertimbangkan jalur paralel; jangan membuka sambungan pembumian pada instalasi bertegangan tanpa prosedur keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jalur dari MET ke titik uji elektrode terukur 0,08 Ω pada uji kontinuitas; hasil ini tidak dengan sendirinya menyatakan resistans elektrode bumi sebesar 0,08 Ω. Latihan 8.3: jelaskan mengapa dua pengujian tersebut perlu dibedakan.</p>
  <h4>Batas Cakupan</h4><p>Susunan MET dan cara uji bergantung pada sistem TN, TT, atau IT, rancangan, dan ketentuan setempat. Pengujian harus dilakukan personel kompeten dengan instrumen sesuai.</p>
  <h4>Keterkaitan</h4><p>MET adalah titik acuan ikatan utama pada Subbab A dan penilaian kontinuitas pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resistans rendah ke elektrode membuktikan kontinuitas semua ikatan, atau melepas konduktor pembumian tanpa pengamanan dan pengendalian risiko.</p>
</details>

<details><summary><h3>D. Efektivitas ikatan potensial dalam menekan tegangan sentuh (Uc) lokal</h3></summary>
  <p><strong>Brief:</strong> Ikatan yang benar mengurangi beda potensial antara bagian konduktif yang dapat disentuh bersamaan, tetapi tidak menjamin tegangan sentuh nol.</p>
  <h4>Tujuan</h4><p>Menjelaskan peran ikatan proteksi dalam membatasi beda potensial lokal saat gangguan, serta faktor yang menentukan efektivitasnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tegangan sentuh bergantung pada arus gangguan, impedans jalur, lokasi orang, dan kondisi permukaan; ikatan tidak menggantikan pemutusan otomatis. (Sumber: IEC 60364-4-41).</li>
    <li>Ikatan suplemen dapat menjadi tindakan tambahan pada lokasi tertentu bila syarat instalasi mengharuskannya; penilaiannya harus mengikuti standar dan rancangan. (Sumber: IEC 60364-7-710).</li>
    <li>Tegangan sentuh dan langkah perlu dianalisis sesuai konteks sistem pembumian; hasil tidak dapat disimpulkan hanya dari satu nilai resistans elektrode. (Sumber: IEEE Std 80-2013).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>$U_c$ digunakan di sini untuk tegangan sentuh lokal antara bagian konduktif yang dapat disentuh. Notasi dan definisi tepatnya harus disesuaikan dengan standar atau metode analisis yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara konseptual, beda potensial lokal mengikuti $U_c = I \times Z$ pada jalur yang dianalisis, dengan $I$ arus relevan dan $Z$ impedans efektif antara titik sentuh. Model ini bukan rumus lengkap untuk semua skenario. Identifikasi gangguan, jalur arus, impedans ikatan, perangkat pemutus, dan kondisi sentuh; verifikasi waktu pemutusan serta batas yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk arus 5 A dan impedans jalur lokal 0,02 Ω, beda potensial pada model sederhana ialah 0,1 V. Latihan 8.4: sebutkan dua alasan nilai ini belum cukup untuk menyatakan instalasi aman saat gangguan nyata.</p>
  <h4>Batas Cakupan</h4><p>Model sederhana mengabaikan distribusi arus, impedans tubuh, geometri, dan tegangan langkah. Penilaian keselamatan memerlukan metode standar yang sesuai kondisi instalasi.</p>
  <h4>Keterkaitan</h4><p>Efektivitas bergantung pada kontinuitas dan kualitas sambungan, yang diperiksa melalui prosedur Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ikatan menghilangkan semua tegangan, menggantikan pemutusan otomatis, atau memakai hasil model sederhana sebagai bukti kepatuhan.</p>
</details>

<details><summary><h3>E. Pengukuran kontinuitas resistans ikatan rendah (&lt; 0,1 Ω)</h3></summary>
  <p><strong>Brief:</strong> Pengujian resistans rendah membantu menemukan sambungan putus atau buruk; nilai 0,1 Ω bukan ambang universal yang otomatis ditetapkan untuk semua instalasi.</p>
  <h4>Tujuan</h4><p>Memastikan jalur ikatan yang dipilih memiliki kontinuitas memadai dan hasil ukur dapat ditafsirkan dengan mempertimbangkan metode serta ketidakpastian.</p>
  <h4>Poin bahasan</h4><ul>
    <li>IEC 60364-6 mencakup verifikasi kontinuitas konduktor proteksi dan ikatan melalui pemeriksaan dan pengujian yang sesuai; terapkan kriteria penerimaan rancangan dan aturan nasional. (Sumber: IEC 60364-6).</li>
    <li>Untuk nilai sangat rendah, kompensasi resistans kabel uji atau metode empat kawat dapat memperbaiki mutu pengukuran; gunakan instrumen yang sesuai dan terkalibrasi. (Sumber: IEC 60364-6).</li>
    <li>Nilai kurang dari 0,1 Ω dapat menjadi kriteria proyek atau pemeriksaan tertentu, tetapi tidak boleh dinyatakan sebagai batas IEC universal tanpa rujukan spesifik. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Resistans kontinuitas ialah resistans jalur yang diuji antara dua titik. Nilai ukur mencakup sambungan, kabel uji, kontak probe, dan pengaruh temperatur; hasil perlu dikaitkan dengan panjang serta konstruksi jalur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amankan instalasi dan pastikan kondisi bebas tegangan sesuai prosedur. Nolkan atau kompensasikan kabel uji, pasang probe pada logam bersih, lalu ukur dari MET ke titik ikatan dan catat hasil, arus uji, instrumen, serta titik ukur. Ulangi pada sambungan meragukan. Bandingkan dengan nilai desain atau kriteria proyek, bukan angka tunggal yang tidak memiliki dasar. Jangan mengukur pada rangkaian aktif dengan fungsi ohmmeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil 0,07 Ω memenuhi kriteria proyek yang secara eksplisit menetapkan kurang dari 0,1 Ω, tetapi tetap perlu pemeriksaan mutu sambungan dan metode ukur. Latihan 8.5: hasil awal 0,12 Ω turun menjadi 0,04 Ω setelah kompensasi kabel; jelaskan pencatatan dan tindak lanjut yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kontinuitas tidak membuktikan sendiri kecukupan penampang, kinerja pemutusan, atau resistans elektrode. Terapkan prosedur keselamatan kerja dan instruksi alat.</p>
  <h4>Keterkaitan</h4><p>Hasil uji mengonfirmasi sambungan MET dan jalur ikatan yang dijelaskan pada Subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistans kabel uji, mengukur melalui jalur paralel tanpa menyadarinya, atau menganggap satu hasil memenuhi seluruh aspek keselamatan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Perhitungan Impedans Lingkar Gangguan (Zs) pada Sistem TN</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penaksiran Zs, koreksi kondisi operasi, serta pemeriksaan pemutusan otomatis suplai (ADS) pada sistem TN.</p>
<details><summary><h3>A. Penjumlahan impedans sumber Ze dan impedans konduktor (R1 + R2)</h3></summary>
  <p><strong>Brief:</strong> Zs menggabungkan lintasan gangguan dari sumber hingga titik gangguan dan kembali ke sumber melalui PE.</p>
  <h4>Tujuan</h4><p>Menaksir impedans lingkar gangguan untuk memeriksa apakah arus gangguan cukup besar agar perangkat proteksi memutus dalam waktu yang disyaratkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ze adalah impedans eksternal di titik asal instalasi; nilainya diperoleh dengan metode ukur atau data yang sah. (Sumber: IEC 60364-6).</li>
    <li>R1 dan R2 masing-masing menyatakan resistans konduktor fasa dan PE pada sirkuit yang diperiksa. (Sumber: IEC 60364-5-54).</li>
    <li>Perhitungan perlu mempertimbangkan suhu kerja dan, bila relevan, reaktans, bukan hanya resistans dingin. (Sumber: IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Zs ialah impedans total lintasan arus gangguan; Ze impedans eksternal, sedangkan R1 dan R2 ialah resistans fasa dan PE. Untuk penghantar seragam, R = ρL/S, dengan L panjang satu arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan resistif, Zs ≈ Ze + R1 + R2. Jika impedans bersifat kompleks, jumlahkan fasor: Zs = |Ze + Z1 + Z2|. Pastikan panjang, bahan, penampang, suhu, serta titik ukur konsisten; lalu bandingkan hasil dengan nilai maksimum yang berlaku bagi perangkat proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ze = 0,20 Ω dan R1 + R2 = 0,42 Ω menghasilkan Zs ≈ 0,62 Ω. Latihan 9.1: Jika Ze = 0,16 Ω dan R1 + R2 = 0,54 Ω, hitung Zs dengan pendekatan resistif.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan sederhana tidak menggantikan pengukuran atau pemeriksaan waktu pemutusan, dan dapat kurang tepat bila reaktans signifikan.</p>
  <h4>Keterkaitan</h4><p>Hasil menjadi masukan untuk pemeriksaan ADS dan berkaitan dengan koreksi suhu serta reaktans pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung panjang PE dua kali, memakai Ze sebagai Zs, atau mencampur nilai resistans pada suhu berbeda.</p>
</details>
<details><summary><h3>B. Pengaruh suhu kerja konduktor terhadap kenaikan resistans fasa dan PE</h3></summary>
  <p><strong>Brief:</strong> Resistans konduktor logam meningkat saat suhu naik sehingga Zs operasi dapat lebih besar daripada hasil pengukuran dingin.</p>
  <h4>Tujuan</h4><p>Mengoreksi resistans fasa dan PE ke suhu operasi yang relevan sebelum menilai arus gangguan dan kepatuhan ADS.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk tembaga, pendekatan linear suhu dapat digunakan dalam rentang rekayasa yang sesuai. (Sumber: IEC 60364-6).</li>
    <li>Suhu fasa dan PE tidak selalu sama; koreksi keduanya sesuai kondisi sirkuit. (Sumber: IEC 60364-5-54).</li>
    <li>Nilai impedans harus diperiksa terhadap persyaratan pemutusan otomatis, bukan dinilai dari resistans saja. (Sumber: IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R20 adalah resistans pada 20 °C, Rθ resistans pada suhu θ, dan α koefisien suhu. Untuk tembaga, α ≈ 0,00393 per °C sebagai pendekatan. Nilai aktual perlu mengikuti data bahan dan standar yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Rθ = R20[1 + α(θ − 20)]. Koreksi R1 dan R2 secara terpisah, jumlahkan dengan Ze, lalu evaluasi Zs. Bila kondisi konduktor tidak seragam, gunakan suhu atau data resistans yang mewakili bagian terkait; jangan menerapkan faktor suhu yang sama tanpa dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R20 = 0,50 Ω pada 70 °C memberi R70 = 0,50[1 + 0,00393 × 50] = 0,59825 Ω, sekitar 0,598 Ω. Latihan 9.2: Hitung R70 untuk R20 = 0,40 Ω dengan α yang sama.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini pendekatan resistans penghantar; tidak memperhitungkan perubahan sambungan, kondisi instalasi, atau komponen reaktif.</p>
  <h4>Keterkaitan</h4><p>Koreksi suhu melengkapi penjumlahan Ze dan R1 + R2 serta mendasari pemakaian faktor koreksi pada metode tabel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memakai suhu ambien sebagai suhu penghantar tanpa pertimbangan beban, mengoreksi hanya fasa, atau menerapkan α tembaga pada bahan lain.</p>
</details>
<details><summary><h3>C. Pemakaian metode tabel dan faktor koreksi 0,8 menurut IEC/BS 7671</h3></summary>
  <p><strong>Brief:</strong> Tabel dan faktor koreksi membantu pemeriksaan praktis, tetapi hanya sah bila asumsi dan ketentuan nasionalnya sesuai.</p>
  <h4>Tujuan</h4><p>Menggunakan data tabel secara tertib untuk memperkirakan Zs dan menghindari perbandingan keliru antara hasil dingin dan batas maksimum proteksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gunakan tabel impedans atau resistans yang sesuai bahan, ukuran, panjang, serta kondisi rujukannya. (Sumber: IEC 60364-6).</li>
    <li>Dalam praktik BS 7671, faktor 0,8 kerap dipakai sebagai batas praktis terhadap nilai Zs maksimum tabel untuk memperhitungkan kenaikan suhu penghantar. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
    <li>Faktor tersebut bukan pengganti verifikasi persyaratan ADS atau ketentuan edisi nasional yang berlaku. (Sumber: IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Zs,max adalah batas impedans yang berkaitan dengan perangkat proteksi dan waktu pemutusan; Zs,ukur ialah hasil pengukuran. Faktor 0,8 adalah penyaring praktis untuk penilaian tertentu, bukan konstanta universal untuk semua instalasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika panduan yang berlaku menetapkannya, periksa Zs,ukur ≤ 0,8 Zs,max. Alternatifnya, tentukan impedans penghantar dari tabel, koreksi kondisi yang relevan, tambahkan Ze, dan verifikasi terhadap batas ADS. Jangan menggabungkan koreksi suhu yang sama dua kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zs,max = 1,44 Ω memberi batas praktis 0,8 × 1,44 = 1,152 Ω; hasil ukur 1,10 Ω memenuhi pemeriksaan tersebut. Latihan 9.3: Untuk Zs,max = 2,00 Ω, tentukan batas 0,8 dan nilai apakah hasil ukur 1,65 Ω berada di bawahnya.</p>
  <h4>Batas Cakupan</h4><p>Asal tabel, edisi standar, metode uji, dan aturan yurisdiksi harus dicatat. Jangan menganggap faktor 0,8 sebagai ketentuan IEC universal.</p>
  <h4>Keterkaitan</h4><p>Metode ini merangkum koreksi suhu subbab B dan menjadi pemeriksaan awal sebelum evaluasi reaktans atau desain PE.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggunakan nilai tabel dari edisi atau kondisi berbeda, mengabaikan Ze, atau menyebut hasil lolos hanya karena lebih kecil dari Zs,max tanpa memenuhi prosedur setempat.</p>
</details>
<details><summary><h3>D. Pengaruh reaktans kabel penampang besar (&gt; 50 mm²) terhadap Zs</h3></summary>
  <p><strong>Brief:</strong> Pada kabel besar, komponen reaktans dapat cukup berarti sehingga Zs tidak tepat dihitung sebagai jumlah resistans saja.</p>
  <h4>Tujuan</h4><p>Memasukkan impedans kompleks kabel dalam perhitungan, terutama untuk penampang besar, jalur panjang, atau konfigurasi yang memiliki kopling magnetik berarti.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Impedans penghantar dapat ditulis Z = R + jX; X bergantung pada frekuensi dan geometri rangkaian. (Sumber: IEC 60364-6).</li>
    <li>Nilai R dan X harus merujuk pada susunan kabel dan data pabrikan atau tabel yang relevan. (Sumber: IEC 60364-5-54).</li>
    <li>Penilaian akhir tetap mengacu pada arus gangguan dan pemutusan otomatis yang diperlukan. (Sumber: IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R adalah resistans, X reaktans, dan j operator imajiner. Untuk lintasan gabungan, komponen real dan imajiner dijumlahkan terpisah; besar impedans ialah akar jumlah kuadrat komponen tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu impedans, |Z| = √(R² + X²). Untuk lingkar gangguan, jumlahkan impedans sumber dan penghantar sebagai fasor, lalu ambil besarnya. Gunakan X yang sesuai konfigurasi fasa-PE dan panjang kabel; jangan memakai nilai reaktans kabel fasa sebagai asumsi otomatis untuk seluruh lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan dengan R = 0,30 Ω dan X = 0,20 Ω memiliki |Z| = √(0,30² + 0,20²) = √0,13 ≈ 0,361 Ω; pendekatan resistif saja memberi 0,30 Ω. Latihan 9.4: Hitung |Z| bila R = 0,40 Ω dan X = 0,30 Ω.</p>
  <h4>Batas Cakupan</h4><p>Contoh mengabaikan impedans sumber dan perbedaan sudut fasor antarkomponen; rancangan nyata perlu data lengkap untuk seluruh lintasan.</p>
  <h4>Keterkaitan</h4><p>Reaktans menyempurnakan perhitungan R1 + R2 dan dapat mengubah panjang maksimum sirkuit yang memenuhi ADS.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumlahkan R dan X secara aritmetika sebagai besar Z, mengabaikan susunan kabel, atau menganggap ambang 50 mm² sebagai batas fisik mutlak.</p>
</details>
<details><summary><h3>E. Optimasi pemilihan ukuran PE agar panjang sirkuit memenuhi ADS</h3></summary>
  <p><strong>Brief:</strong> Pemilihan PE harus menyeimbangkan batas impedans untuk ADS dengan ketentuan penampang minimum dan kekuatan mekanis.</p>
  <h4>Tujuan</h4><p>Menentukan apakah ukuran PE yang dipilih memungkinkan panjang sirkuit memenuhi batas Zs dan waktu pemutusan perangkat proteksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Arus gangguan prospektif berkaitan dengan tegangan dan Zs, sedangkan waktu pemutusan bergantung pada karakteristik proteksi. (Sumber: IEC 60364-4-41).</li>
    <li>Penampang PE harus memenuhi aturan pemilihan, perlindungan, dan sambungan konduktor proteksi. (Sumber: IEC 60364-5-54).</li>
    <li>Verifikasi instalasi mencakup pemeriksaan dan pengukuran yang sesuai, bukan perhitungan desain saja. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>L ialah panjang satu arah, S_PE penampang PE, dan Ia arus yang menjamin operasi proteksi dalam waktu yang dipersyaratkan. Pendekatan awal batas impedans ialah Zs,max = U0/Ia; gunakan ketentuan dan karakteristik perangkat yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R1 dan R2 pada kondisi operasi, tambahkan Ze serta reaktans bila relevan, lalu periksa Zs ≤ Zs,max. Jika tidak memenuhi, evaluasi penampang fasa atau PE, panjang, sambungan, dan perangkat proteksi. Setelah desain, verifikasi nilai aktual; jangan mengurangi ukuran PE di bawah ketentuan minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: U0 = 230 V dan Ia = 80 A memberi Zs,max = 230/80 = 2,875 Ω. Jika Ze = 0,18 Ω dan impedans konduktor pada panjang terpilih 1,40 Ω, Zs ≈ 1,58 Ω dan berada di bawah batas hitung tersebut. Latihan 9.5: Dengan U0 = 230 V, Ia = 100 A, dan Zs = 2,20 Ω, tentukan apakah batas hitung terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Contoh mengabaikan toleransi tegangan, reaktans, dan kurva waktu-arus rinci. Pemenuhan Zs saja tidak membuktikan seluruh persyaratan desain.</p>
  <h4>Keterkaitan</h4><p>Optimasi memakai hasil koreksi suhu, metode tabel, dan perhitungan impedans kompleks pada subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih Ia dari arus nominal saja tanpa kurva proteksi, mengabaikan suhu operasi, atau mengurangi PE tanpa memeriksa ketentuan mekanis dan standar.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Koordinasi RCD/GPAS pada Sistem TT dan TN</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, koordinasi, pengujian, dan diagnosis RCD/GPAS pada instalasi TT dan TN, dengan perhatian pada batas penerapan standar serta petunjuk pabrikan.</p>

<details><summary><h3>A. Pemilihan arus sisa pengenal 30 mA, 100 mA, 300 mA, dan 500 mA</h3></summary>
<p><strong>Brief:</strong> Arus sisa pengenal dipilih menurut fungsi proteksi, sistem pembumian, dan karakteristik sirkit; angka lebih besar bukan pengganti proteksi yang diwajibkan.</p>
<h4>Tujuan</h4><p>Menentukan peran RCD untuk proteksi tambahan, pemutusan otomatis, atau pengurangan risiko kebakaran, tanpa menganggap satu nilai cocok bagi semua sirkit.</p>
<h4>Poin bahasan</h4><ul>
<li>RCD 30 mA lazim digunakan untuk proteksi tambahan pada sirkit yang diwajibkan aturan instalasi; proteksi ini tidak menggantikan PE dan ikatan proteksi. (Sumber: IEC 60364-4-41).</li>
<li>Nilai 100 mA, 300 mA, dan 500 mA dapat dipertimbangkan untuk proteksi hulu atau pengurangan risiko kebakaran, tetapi kecocokannya bergantung pada sistem, arus bocor, serta aturan dan desain instalasi. (Sumber: IEC 60364-4-41).</li>
<li>Pada TT, pastikan kondisi pemutusan otomatis terpenuhi; pada TN, verifikasi lintasan gangguan dan waktu pemutusan yang berlaku. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$I_{\Delta n}$ ialah arus sisa operasi pengenal RCD. RCD membandingkan jumlah arus pada penghantar aktif; PE tidak melewati sensor toroid. Nilai 30, 100, 300, dan 500 mA bukan ambang yang menjamin bebas sengatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi sirkit, jenis beban, arus bocor normal, dan sasaran proteksi. Untuk TT, periksa $R_A \times I_{\Delta n} \le 50\ \mathrm{V}$ sebagai pemeriksaan tegangan sentuh konvensional, lalu pastikan waktu pemutusan dan ketentuan setempat. Pilih perangkat dengan karakteristik serta kemampuan pemutusan sesuai desain, dan verifikasi melalui pengujian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dengan $R_A=100\ \Omega$ dan $I_{\Delta n}=0{,}3\ \mathrm{A}$, hasil kali adalah 30 V, di bawah 50 V; syarat lain tetap harus diperiksa. Latihan 10.1: hitung batas $R_A$ untuk RCD 100 mA menurut pemeriksaan 50 V.</p>
<h4>Batas Cakupan</h4><p>Nilai arus sisa saja tidak menentukan jenis, waktu kerja, atau kepatuhan seluruh instalasi; gunakan edisi standar dan aturan yang berlaku.</p>
<h4>Keterkaitan</h4><p>Koordinasikan nilai hulu-hilir dengan selektivitas pada subbab B dan arus bocor beban pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menaikkan $I_{\Delta n}$ untuk menghentikan trip tanpa menilai risiko, mengabaikan kontinuitas PE, atau menganggap hasil rumus sebagai satu-satunya bukti keselamatan.</p>
</details>

<details><summary><h3>B. Selektivitas waktu-arus antara RCD utama tipe S dan RCD cabang</h3></summary>
<p><strong>Brief:</strong> Selektivitas bertujuan membatasi pemutusan pada sirkit yang mengalami gangguan, tetapi harus dibuktikan dari karakteristik perangkat.</p>
<h4>Tujuan</h4><p>Menyusun RCD bertingkat agar perangkat cabang bekerja lebih dahulu untuk gangguan hilir, sementara perangkat utama tetap memberi proteksi yang dirancang.</p>
<h4>Poin bahasan</h4><ul>
<li>Tipe S memiliki tunda waktu selektif menurut karakteristik perangkat; bukan berarti perangkat boleh dipakai pada semua posisi atau tujuan proteksi. (Sumber: IEC 60364-4-41).</li>
<li>Periksa kurva waktu-arus, toleransi operasi, serta petunjuk koordinasi pabrikan untuk pasangan hulu-hilir. (Sumber: IEC 60364-6).</li>
<li>RCD utama yang tertunda tidak boleh meniadakan proteksi yang harus diberikan oleh RCD cabang atau melanggar waktu pemutusan yang disyaratkan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Selektivitas berarti gangguan pada bagian hilir memutus perangkat hilir tanpa memutus perangkat hulu, dalam kondisi yang dinilai. Tipe S adalah kategori tunda waktu; \(I_{\Delta n}\) menyatakan arus sisa pengenal.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun diagram satu garis, tentukan batas gangguan, lalu bandingkan kurva waktu-arus dan tabel selektivitas pabrikan. Rasio arus pengenal saja tidak membuktikan selektivitas; praktik rasio tertentu hanya berlaku bila didukung standar produk atau data pabrikan. Uji perangkat dan pastikan waktu pemutusan memenuhi persyaratan instalasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: cabang 30 mA dan utama tipe S 300 mA memberi rasio arus 10:1, tetapi selektivitas tetap harus diverifikasi pada kurva dan rentang arus gangguan. Latihan 10.2: sebutkan dua data pabrikan yang diperlukan untuk memeriksa pasangan RCD tersebut.</p>
<h4>Batas Cakupan</h4><p>Kurva generik tidak menggantikan data model aktual; harmonik, arus bocor, dan konfigurasi jaringan dapat memengaruhi hasil.</p>
<h4>Keterkaitan</h4><p>Nilai pengenal dibahas pada subbab A, sedangkan kasus dua tingkat diterapkan pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap tipe S selalu selektif, hanya membandingkan mA, atau memasang tunda waktu tanpa memastikan proteksi pada lokasi yang dilayani.</p>
</details>

<details><summary><h3>C. Pengaruh arus bocor DC berdenyut dan pemilihan RCD tipe A/B/F</h3></summary>
<p><strong>Brief:</strong> Bentuk gelombang arus sisa dari konverter elektronik menentukan tipe RCD yang sesuai; pemilihan harus mengikuti desain beban dan petunjuk produsennya.</p>
<h4>Tujuan</h4><p>Mencegah kegagalan deteksi akibat bentuk arus sisa yang tidak sesuai kemampuan RCD, termasuk komponen DC yang dapat memengaruhi perangkat hulu.</p>
<h4>Poin bahasan</h4><ul>
<li>Tipe A dirancang untuk arus sisa AC sinusoidal dan DC berdenyut dalam kondisi yang ditentukan standar produk. (Sumber: IEC 60364-4-41).</li>
<li>Tipe F ditujukan bagi bentuk arus tertentu dari beban frekuensi tunggal/frekuensi variabel; pastikan kesesuaian dengan aplikasi dan spesifikasi perangkat. (Sumber: IEC 60364-4-41).</li>
<li>Tipe B mencakup deteksi arus sisa DC halus serta bentuk lain yang ditetapkan; beberapa aplikasi EV mempunyai ketentuan khusus mengenai deteksi DC. (Sumber: IEC 60364-7-722 (EV Charging)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Arus DC berdenyut memiliki komponen searah yang berdenyut, sedangkan DC halus relatif tidak berdenyut. Jenis RCD menyatakan kemampuan deteksi gelombang tertentu, bukan peringkat mutu umum.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi penyearah, inverter, penggerak motor, UPS, dan pengisi EV; rujuk standar produk serta instruksi pabrikan. Tentukan apakah perangkat dapat menghasilkan DC halus atau frekuensi campuran, lalu pilih tipe RCD dan skema proteksi yang disetujui. Jangan mengasumsikan RCD tipe A memadai untuk semua konverter.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: titik pengisian EV dengan proteksi DC 6 mA terintegrasi hanya boleh dipasangkan dengan susunan RCD yang diizinkan petunjuk peralatan dan aturan instalasi; angka 6 mA bukan \(I_{\Delta n}\) RCD proteksi akhir secara otomatis. Latihan 10.3: tentukan informasi beban yang perlu diperoleh sebelum memilih tipe RCD untuk inverter.</p>
<h4>Batas Cakupan</h4><p>Fitur deteksi DC terintegrasi dan batas kompatibilitas berbeda antarproduk; verifikasi sertifikasi serta dokumentasi aktual.</p>
<h4>Keterkaitan</h4><p>Jenis beban juga memengaruhi arus bocor normal dan trip palsu yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menyamakan tipe A, F, dan B, atau memasang tipe B tanpa menilai kebutuhan nyata, kompatibilitas, dan koordinasi.</p>
</details>

<details><summary><h3>D. Uji koordinasi RA × IΔn ≤ 50 V pada tanah beresistivitas tinggi</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan hasil kali resistansi pembumian dan arus operasi membantu menilai tegangan sentuh konvensional pada TT, tetapi bukan satu-satunya kriteria keselamatan.</p>
<h4>Tujuan</h4><p>Memahami pengaruh resistansi elektroda tinggi dan menentukan tindakan verifikasi atau perbaikan yang tepat tanpa mengandalkan satu rumus saja.</p>
<h4>Poin bahasan</h4><ul>
<li>Dalam TT, hubungan $R_A \times I_{\Delta n} \le 50\ \mathrm{V}$ digunakan sebagai pemeriksaan konvensional, dengan definisi parameter sesuai standar yang berlaku. (Sumber: IEC 60364-4-41).</li>
<li>Resistivitas tanah tinggi dapat menaikkan resistansi elektroda; pengukuran harus memakai metode sesuai dan mempertimbangkan kondisi lokasi. (Sumber: IEC 60364-5-54).</li>
<li>Evaluasi juga waktu pemutusan, kontinuitas konduktor proteksi, serta batas tegangan sentuh khusus bila dipersyaratkan. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$R_A$ adalah resistansi yang relevan pada jalur elektroda pembumian instalasi menurut definisi standar, dan $I_{\Delta n}$ adalah arus sisa pengenal RCD. Nilai 50 V merupakan nilai konvensional; kondisi khusus dapat menetapkan batas lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur resistansi pembumian dengan metode yang sesuai, pastikan susunan elektroda dan sambungan PE utuh, lalu hitung hasil kali dalam volt. Jika hasil melebihi batas, perbaiki sistem pembumian atau desain proteksi; jangan menaikkan arus RCD tanpa evaluasi proteksi. Ulangi pemeriksaan setelah perubahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $R_A=180\ \Omega$ dan $I_{\Delta n}=0{,}3\ \mathrm{A}$ menghasilkan 54 V, sehingga pemeriksaan 50 V tidak terpenuhi. Latihan 10.4: hitung nilai hasil kali untuk $R_A=140\ \Omega$ dan RCD 100 mA.</p>
<h4>Batas Cakupan</h4><p>Rumus tidak memodelkan seluruh kondisi gangguan, tegangan langkah, atau karakteristik waktu RCD; penilaian lokasi dapat memerlukan kajian tambahan.</p>
<h4>Keterkaitan</h4><p>Nilai RCD dipilih menurut subbab A; pengukuran dan dokumentasi terhubung dengan verifikasi instalasi.</p>
<h4>Kesalahan umum</h4><p>Menggunakan resistivitas tanah sebagai pengganti pengukuran elektroda, salah satuan, atau menganggap hasil di bawah 50 V membuktikan semua aspek aman.</p>
</details>

<details><summary><h3>E. Prosedur pencegahan trip palsu (nuisance tripping) pada beban elektronik</h3></summary>
<p><strong>Brief:</strong> Trip yang tidak diharapkan ditangani dengan diagnosis sumber arus sisa dan perbaikan desain, bukan dengan menonaktifkan proteksi.</p>
<h4>Tujuan</h4><p>Mengurangi pemutusan yang mengganggu akibat arus bocor kumulatif, transien, atau bentuk gelombang beban elektronik sambil mempertahankan proteksi yang disyaratkan.</p>
<h4>Poin bahasan</h4><ul>
<li>Filter EMC, catu daya switching, dan kabel panjang dapat menyumbang arus bocor normal; jumlahkan kontribusi sirkit secara terukur. (Sumber: IEC 60364-6).</li>
<li>Pisahkan sirkit atau kelompok beban bila arus bocor kumulatif mengganggu koordinasi; pertahankan jenis dan sensitivitas RCD yang diwajibkan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Pilih tipe RCD sesuai bentuk arus sisa beban dan ikuti instruksi pabrikan, terutama untuk inverter dan penggerak elektronik. (Sumber: IEC 60364-4-41).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Trip palsu adalah istilah operasional bagi pemutusan yang tidak terkait gangguan yang diduga, tetapi tetap perlu investigasi: arus sisa nyata dapat menandakan kerusakan. $I_{\Delta n}$ ialah arus sisa operasi pengenal, bukan target arus bocor normal.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat waktu dan beban saat trip; periksa RCD, kabel, N-PE, kelembapan, dan sambungan netral. Ukur arus sisa dengan instrumen sesuai, telusuri tiap sirkit, dan bandingkan dengan spesifikasi perangkat. Koreksi kerusakan, distribusi beban, atau tipe RCD; setelah itu uji pemutusan. Jangan menggabungkan netral hilir antar-RCD.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: empat perangkat masing-masing menyumbang arus bocor 2 mA; jumlah aritmetisnya 8 mA, sebelum memperhitungkan fase dan transien. Latihan 10.5: buat urutan pemeriksaan untuk RCD 30 mA yang trip saat beberapa catu daya dinyalakan bersamaan.</p>
<h4>Batas Cakupan</h4><p>Nilai arus bocor dan prosedur ukur bergantung pada alat, topologi, serta spesifikasi beban; investigasi oleh personel kompeten diperlukan.</p>
<h4>Keterkaitan</h4><p>Periksa tipe RCD pada subbab C dan koordinasi hulu-hilir pada subbab B.</p>
<h4>Kesalahan umum</h4><p>Mengganti RCD 30 mA dengan nilai lebih besar, meniadakan PE, atau menyimpulkan perangkat rusak hanya dari satu pengukuran sesaat.</p>
</details>

<details><summary><h3>F. Studi kasus koordinasi RCD 2 tingkat pada fasilitas gudang</h3></summary>
<p><strong>Brief:</strong> Kasus ini memperlihatkan langkah desain dan verifikasi dua tingkat; angka ilustratif tidak menggantikan evaluasi fasilitas nyata.</p>
<h4>Tujuan</h4><p>Menerapkan pemilihan RCD cabang dan utama pada gudang dengan sirkit penerangan, stopkontak, dan beban penggerak, serta mencatat bukti koordinasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Kelompokkan beban dan tentukan sistem pembumian, arus gangguan prospektif, arus bocor, serta persyaratan pemutusan setiap sirkit. (Sumber: IEC 60364-4-41).</li>
<li>Gunakan RCD cabang yang sesuai fungsi dan bentuk gelombang; nilai 30 mA hanya diterapkan bila diwajibkan atau ditetapkan desain. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>Verifikasi selektivitas, waktu operasi, kontinuitas PE, dan hasil pengujian, lalu simpan rekaman pengukuran. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Contoh asumsi: instalasi TT, RCD cabang 30 mA pada sirkit yang memerlukannya, dan RCD utama tipe S 300 mA. Dua tingkat berarti proteksi hilir dan hulu berjenjang; selektivitas tidak otomatis dijamin rasio nominal.</p>
<h4>Rumus &amp; prosedur</h4><p>Misalkan hasil ukur $R_A=80\ \Omega$. Untuk RCD utama 0{,}3 A, hasil kali $R_A \times I_{\Delta n}=24\ \mathrm{V}$, di bawah 50 V untuk pemeriksaan konvensional. Selanjutnya cocokkan kurva pabrikan, pastikan waktu pemutusan dan tipe RCD sesuai beban, uji setiap perangkat, lalu uji instalasi sesuai prosedur. Nilai ilustratif bukan spesifikasi desain akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: cabang penerangan memakai 30 mA, utama tipe S 300 mA; hasil kali pada $R_A=80\ \Omega$ adalah 24 V. Latihan 10.6: jika pengukuran pascaperbaikan memberi $R_A=120\ \Omega$, hitung hasil kali untuk 300 mA dan nyatakan apakah memenuhi pemeriksaan 50 V.</p>
<h4>Batas Cakupan</h4><p>Kasus tidak menentukan penampang kabel, arus hubung singkat, waktu pemutusan spesifik, atau kewajiban proteksi tiap sirkit; semuanya harus dihitung dan diverifikasi untuk lokasi.</p>
<h4>Keterkaitan</h4><p>Gunakan prinsip pemilihan subbab A, selektivitas subbab B, dan evaluasi pembumian subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap 300 mA utama otomatis selektif terhadap 30 mA cabang, melewatkan karakteristik beban elektronik, atau hanya menguji tombol TEST tanpa pengujian instalasi yang diperlukan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Konduktor Proteksi (PE) dan Sizing Adiabatik IEC 60364-5-54</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, verifikasi termal, dan penggunaan konduktor proteksi PE sesuai prinsip IEC 60364.</p>

<details><summary><h3>A. Tabel penampang minimum PE berdasarkan luas penampang fasa (S)</h3></summary>
  <p><strong>Brief:</strong> Menetapkan ukuran minimum konduktor proteksi PE berdasarkan metode tabel IEC 60364-5-54.</p>
  <h4>Tujuan</h4><p>Menentukan luas penampang PE awal berdasarkan luas penampang konduktor fasa, dengan asumsi bahan PE dan fasa sama.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk fasa berpenampang sampai 16 mm², PE sekurang-kurangnya sama dengan fasa. (Sumber: IEC 60364-5-54).</li>
    <li>Untuk fasa lebih dari 16 mm² sampai 35 mm², PE minimum 16 mm². (Sumber: IEC 60364-5-54).</li>
    <li>Untuk fasa lebih dari 35 mm², PE minimum setengah luas penampang fasa; verifikasi termal tetap diperlukan. (Sumber: IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>S</em> adalah luas penampang fasa dan <em>S</em><sub>PE</sub> luas penampang PE, keduanya dalam mm². Aturan tabel ini berlaku untuk bahan konduktor yang sama; bahan berbeda memerlukan perhitungan atau tabel yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih <em>S</em><sub>PE</sub> dari tabel IEC 60364-5-54, lalu periksa kecukupan terhadap arus gangguan dan waktu pemutusan dengan persamaan adiabatik. Jika hasil termal lebih besar, gunakan nilai hasil perhitungan. Periksa pula ketentuan minimum mekanis dan pemasangan yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk fasa tembaga 25 mm², tabel memberi PE tembaga minimum 16 mm². Untuk fasa 50 mm², nilai tabel 25 mm². Latihan 11.1: tentukan ukuran PE tabel untuk fasa 10 mm² dan 70 mm² dari bahan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tabel tidak menggantikan verifikasi adiabatik, kontinuitas, ketahanan mekanis, atau persyaratan khusus lokasi.</p>
  <h4>Keterkaitan</h4><p>Hasil awal menjadi masukan bagi verifikasi pada subbab B dan pemeriksaan jalur PE pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran tabel otomatis lolos termal, atau menerapkan rasio setengah untuk seluruh ukuran fasa.</p>
</details>

<details><summary><h3>B. Persamaan adiabatik S = √(I²·t) / k untuk verifikasi termal</h3></summary>
  <p><strong>Brief:</strong> Menghitung penampang minimum PE terhadap beban termal hubung singkat memakai persamaan adiabatik.</p>
  <h4>Tujuan</h4><p>Memeriksa apakah PE mampu menahan pemanasan akibat arus gangguan selama waktu pemutusan tanpa melampaui batas suhu yang diizinkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Persamaan adiabatik IEC ditulis S = √(I²·t) / k, setara dengan S = I√t / k untuk I dan t positif. (Sumber: IEC 60364-5-54).</li>
    <li>I adalah arus gangguan efektif dalam ampere yang mengalir pada PE, dan t adalah durasi dalam sekon. (Sumber: IEC 60364-5-54).</li>
    <li>k bergantung pada bahan, isolasi, serta suhu awal dan akhir yang diizinkan. (Sumber: IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hasil S adalah luas penampang minimum dalam mm². Rumus mengandaikan pemanasan adiabatik selama gangguan dan kondisi batas suhu yang sesuai dengan nilai k yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan arus gangguan yang benar-benar melewati PE dan waktu pemutusan total. Pilih k yang cocok, hitung S, lalu pilih ukuran standar yang tidak lebih kecil dari hasil tersebut. Bandingkan pula dengan ukuran minimum mekanis serta ketentuan instalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: I = 5.000 A, t = 0,2 s, dan k = 143 menghasilkan S = 5.000√0,2/143 = 15,64 mm²; ukuran standar 16 mm² memenuhi hasil termal tersebut. Latihan 11.2: hitung S untuk I = 3.000 A, t = 0,1 s, dan k = 115.</p>
  <h4>Batas Cakupan</h4><p>Metode ini tidak membuktikan kontinuitas sambungan, impedansi loop, perlindungan sentuh, atau kecukupan terhadap korosi dan kerusakan mekanis.</p>
  <h4>Keterkaitan</h4><p>Nilai k dibahas pada subbab C; penentuan I dan t dijelaskan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus nominal beban sebagai I, mengabaikan akar waktu, atau mencampur satuan tanpa memastikan k sesuai sistem satuan IEC.</p>
</details>

<details><summary><h3>C. Nilai konstanta k untuk tembaga, aluminium, dan baja berinsulasi PVC/XLPE</h3></summary>
  <p><strong>Brief:</strong> Memilih konstanta k berdasarkan jenis bahan konduktor, isolasi, serta batas suhu awal dan akhir.</p>
  <h4>Tujuan</h4><p>Memilih konstanta k yang sesuai agar hasil perhitungan adiabatik mewakili bahan konduktor dan batas suhu instalasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Nilai acuan umum untuk tembaga berinsulasi PVC adalah k = 115 dan XLPE adalah k = 143. (Sumber: IEC 60364-5-54).</li>
    <li>Nilai acuan umum untuk aluminium berinsulasi PVC adalah k = 76 dan XLPE adalah k = 94. (Sumber: IEC 60364-5-54).</li>
    <li>Untuk baja, nilai tabel bergantung pada kondisi dan konfigurasi; nilai acuan umum 52 untuk PVC dan 64 untuk XLPE harus dicocokkan dengan tabel serta asumsi standar. (Sumber: IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k adalah konstanta termal dalam persamaan adiabatik, dengan satuan A√s/mm². Angka di atas merupakan nilai acuan untuk kondisi tabel tertentu, bukan nilai universal bagi semua konstruksi kabel atau suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bahan konduktor, jenis isolasi, suhu awal dan suhu akhir yang diizinkan. Ambil k dari tabel yang cocok pada IEC 60364-5-54, bukan hanya dari nama bahan. Masukkan nilai itu ke S = I√t/k dan dokumentasikan asumsi suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk arus gangguan $I = 4.000\text{ A}$ dan waktu pemutusan $t = 0{,}15\text{ s}$, penghantar tembaga berisolasi PVC ($k = 115$) memerlukan $S = 4.000\sqrt{0{,}15}/115 \approx 13{,}47\text{ mm}^2$ (minimum standar $16\text{ mm}^2$), sedangkan XLPE ($k = 143$) memerlukan $S = 4.000\sqrt{0{,}15}/143 \approx 10{,}83\text{ mm}^2$. Latihan 11.3: dengan I = 2.000 A dan t = 0,25 s, hitung S untuk aluminium PVC memakai k = 76.</p>
  <h4>Batas Cakupan</h4><p>Nilai acuan tidak menggantikan tabel lengkap IEC untuk suhu dan susunan spesifik, termasuk konduktor tanpa isolasi atau kondisi pemasangan khusus.</p>
  <h4>Keterkaitan</h4><p>Pemilihan k menentukan hasil subbab B dan bergantung pada karakter kabel serta batas suhu yang diperiksa pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan k tembaga untuk aluminium, menganggap XLPE dan PVC memiliki k sama, atau memilih k tanpa memeriksa suhu awal dan akhir.</p>
</details>

<details><summary><h3>D. Koreksi arus gangguan dan waktu pemutusan gawai proteksi</h3></summary>
  <p><strong>Brief:</strong> Memverifikasi kecukupan koordinasi energi let-through pengaman dengan ketahanan termal konduktor PE.</p>
  <h4>Tujuan</h4><p>Menetapkan nilai arus dan durasi yang benar untuk verifikasi termal PE pada kondisi gangguan yang relevan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gunakan arus gangguan yang mengalir pada jalur PE, bukan arus beban atau arus hubung singkat di titik lain tanpa analisis jalur. (Sumber: IEC 60364-5-54).</li>
    <li>Waktu t harus mencakup waktu operasi total gawai proteksi, termasuk waktu pemutusan yang dinyatakan untuk kondisi arus tersebut. (Sumber: IEC 60364-4-41).</li>
    <li>Periksa kondisi arus gangguan minimum untuk pemutusan otomatis dan kondisi maksimum untuk tekanan termal. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arus gangguan bergantung pada impedansi sumber dan loop gangguan. Waktu pemutusan ditentukan dari karakteristik gawai pada arus yang relevan, bukan sekadar setelan nominal atau waktu relay saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan impedansi loop dan arus gangguan di lokasi, identifikasi jalur arus pada PE, lalu baca kurva atau data waktu-arus gawai. Gunakan kondisi terburuk yang sesuai untuk verifikasi, terapkan faktor koreksi yang diwajibkan desain, dan hitung S = I√t/k. Pastikan pemutusan otomatis memenuhi ketentuan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila arus pada PE 2.000 A dan waktu total pemutusan 0,1 s, energi ekuivalen memakai I√t = 2.000√0,1 = 632,46 A√s; jangan mengganti 0,1 s dengan waktu relay saja. Latihan 11.4: tentukan ukuran termal untuk data tersebut dengan k = 115.</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak menetapkan arus gangguan nyata atau waktu yang berlaku bagi suatu instalasi; keduanya perlu data desain, pengukuran, dan kurva gawai.</p>
  <h4>Keterkaitan</h4><p>Nilai I dan t digunakan bersama konstanta k pada subbab B dan C; jalur arus juga terkait pemilihan konduktor pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu nominal tanpa kurva, mengabaikan toleransi gawai, atau memilih satu kondisi gangguan tanpa memeriksa batas pemutusan otomatis.</p>
</details>

<details><summary><h3>E. Pemakaian jalur selubung/konduit logam sebagai konduktor PE sah</h3></summary>
  <p><strong>Brief:</strong> Menilai syarat kelayakan konduktor PE terpisah versus jalur konduktif ekstraneus atau selungkup logam.</p>
  <h4>Tujuan</h4><p>Menilai kapan selubung atau konduit logam dapat berfungsi sebagai jalur konduktor proteksi, tanpa menganggap setiap bagian logam otomatis memenuhi syarat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bagian logam yang digunakan sebagai PE harus memiliki kontinuitas listrik yang andal sepanjang jalur dan sambungan yang sesuai. (Sumber: IEC 60364-5-54).</li>
    <li>Kecukupan termal dan mekanis jalur harus dibuktikan terhadap arus gangguan serta kondisi pemasangan. (Sumber: IEC 60364-5-54).</li>
    <li>Verifikasi instalasi mencakup pemeriksaan kontinuitas konduktor proteksi dan kesesuaian terhadap ketentuan nasional yang berlaku. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jalur logam sebagai PE adalah bagian konduktif yang sengaja dipakai untuk mengalirkan arus gangguan menuju titik pembumian sistem. Sambungan, kopling, dan terminasi termasuk bagian dari jalur yang harus dinilai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jalur dikenali sebagai konduktor proteksi yang diizinkan oleh standar dan aturan setempat. Periksa kontinuitas sepanjang lintasan, ketahanan terhadap korosi dan kerusakan, sambungan pada kotak serta gawai, dan kemampuan menahan arus gangguan. Jika kepastian tidak dapat dibuktikan, pasang PE terpisah yang memenuhi ukuran dan persyaratan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konduit baja berulir dengan sambungan terpasang benar dapat menjadi jalur PE hanya jika kontinuitas, ketahanan gangguan, dan penerimaan standar setempat dibuktikan; keberadaan konduit saja tidak cukup. Latihan 11.5: susun tiga pemeriksaan lapangan sebelum konduit logam dinyatakan sebagai jalur PE.</p>
  <h4>Batas Cakupan</h4><p>Penerimaan jalur logam bergantung pada jenis sistem, konstruksi, standar nasional, dan kondisi aktual; aturan khusus lokasi dapat mensyaratkan PE tersendiri.</p>
  <h4>Keterkaitan</h4><p>Jalur yang sah harus memenuhi ukuran serta verifikasi termal subbab A sampai D dan kontinuitas saat inspeksi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontak mekanis pasti memberi kontinuitas listrik, tidak memeriksa sambungan fleksibel, atau memakai konduit tanpa verifikasi termal dan aturan setempat.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Karakteristik Elektrode Bumi dan Resistans Pembumian Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas faktor yang menentukan resistans pembumian, kaitannya dengan sistem TN, TT, dan IT, serta pertimbangan keselamatan saat gangguan.</p>

<details><summary><h3>A. Hubungan antara resistans elektrode (Ra, Rb) dan kinerja TN/TT/IT</h3></summary>
<p><strong>Brief:</strong> Resistans elektrode perlu dipahami bersama jalur arus gangguan dan perangkat proteksi; nilainya saja tidak menentukan keselamatan sistem.</p>
<h4>Tujuan</h4><p>Membedakan peran elektrode, penghantar proteksi, dan impedans lingkar gangguan pada TN, TT, dan IT.</p>
<h4>Poin bahasan</h4><ul>
<li>Pada TN, arus gangguan umumnya kembali melalui penghantar proteksi ke titik netral sumber; impedans lingkar gangguan menentukan apakah proteksi memutus sesuai waktu yang disyaratkan. (Sumber: IEC 60364-4-41).</li>
<li>Pada TT, massa peralatan terhubung ke elektrode instalasi, sedangkan netral sumber dibumikan terpisah; koordinasi resistans elektrode dan RCD menjadi pertimbangan penting. (Sumber: IEC 60364-4-41).</li>
<li>Pada IT, sumber diisolasi dari bumi atau dihubungkan melalui impedans; gangguan pertama memerlukan pemantauan dan penanganan sesuai desain, sedangkan gangguan berikutnya dapat berbahaya. (Sumber: IEC 60364-4-41).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$R_a$ menyatakan resistans elektrode pembumian instalasi terhadap bumi jauh pada konteks yang ditentukan. $R_b$ dapat dipakai untuk resistans elektrode sumber, tetapi maknanya harus ditegaskan oleh skema dan dokumen proyek; notasi tidak boleh diasumsikan universal. $Z_s$ adalah impedans lingkar gangguan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk TT dengan RCD, pemeriksaan desain lazim menggunakan hubungan $R_a I_{\Delta n} \leq U_L$, dengan $U_L$ sebagai batas tegangan sentuh konvensional yang berlaku pada kondisi instalasi. Hubungan ini bukan pengganti verifikasi pemutusan, kontinuitas PE, atau pengukuran. Pada TN, evaluasi mencakup $Z_s I_a \leq U_0$ serta waktu pemutusan yang berlaku; $I_a$ adalah arus yang mengoperasikan proteksi dalam waktu tersebut. Ukur dan dokumentasikan konfigurasi, kondisi tanah, serta alat uji.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika $R_a=40\,\Omega$ dan RCD memiliki $I_{\Delta n}=0{,}03\,\mathrm{A}$, hasil kali ialah $1{,}2\,\mathrm{V}$; hasil ini hanya pemeriksaan hubungan tersebut, bukan bukti tunggal keselamatan. Latihan 12.1: Jelaskan data tambahan yang diperlukan untuk menilai pemutusan proteksi pada rangkaian TN dengan $Z_s=0{,}8\,\Omega$.</p>
<h4>Batas Cakupan</h4><p>Nilai batas, waktu pemutusan, dan penerapan rumus harus diperiksa terhadap edisi standar, tegangan, jenis ruang, serta rancangan aktual. Jangan menyimpulkan kepatuhan hanya dari satu pengukuran resistans.</p>
<h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pembahasan resistivitas tanah (B), konfigurasi elektrode (C), dan koordinasi pembumian sumber (D).</p>
<h4>Kesalahan umum</h4><p>Menyamakan $R_a$ dengan $Z_s$, menganggap semua sistem memakai jalur gangguan yang sama, atau memakai kriteria TT sebagai kriteria TN.</p>
</details>

<details><summary><h3>B. Keterkaitan dengan resistivitas tanah (ρ) dan variasi musiman</h3></summary>
<p><strong>Brief:</strong> Resistivitas tanah memengaruhi rancangan elektrode, tetapi kondisi lokasi dan musim membuat hasil ukur berubah.</p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana jenis tanah, kadar air, suhu, dan stratifikasi memengaruhi resistans elektrode serta interpretasi pengukuran.</p>
<h4>Poin bahasan</h4><ul>
<li>Resistivitas tanah dipengaruhi komposisi, kelembapan, temperatur, dan kandungan garam; satu nilai uji tidak selalu mewakili seluruh lokasi. (Sumber: IEC 60364-5-54).</li>
<li>Pengukuran resistivitas untuk rancangan perlu mencatat metode, jarak probe, lokasi, dan kondisi permukaan agar hasil dapat ditafsirkan. (Sumber: IEEE Std 80-2013).</li>
<li>Perubahan musim dapat mengubah kelembapan dan pembekuan tanah; evaluasi perlu memperhatikan kondisi terburuk yang relevan bagi lokasi. (Sumber: IEEE Std 80-2013).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$\rho$ adalah resistivitas tanah, biasanya dinyatakan dalam $\Omega\cdot\mathrm{m}$. Nilainya merupakan sifat efektif sampel atau volume tanah pada kondisi pengukuran, bukan resistans elektrode. Resistans elektrode, dinyatakan dalam $\Omega$, juga dipengaruhi geometri, kedalaman, dan kontak elektrode-tanah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk model sederhana batang vertikal tunggal dalam tanah homogen, rumus pendekatan dapat ditulis $R \approx \frac{\rho}{2\pi L}\left[\ln\left(\frac{4L}{d}\right)-1\right]$, dengan $L$ panjang batang dan $d$ diameternya. Ini bukan pengganti metode desain yang sesuai untuk tanah berlapis atau geometri kompleks. Ukur resistivitas dengan metode yang sesuai, lakukan pengukuran pada beberapa jarak atau arah bila diperlukan, lalu gunakan profil tanah dan musim desain untuk perhitungan. Validasi hasil setelah pemasangan dengan metode uji elektrode yang tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada model pendekatan, $\rho=100\,\Omega\cdot\mathrm{m}$, $L=3\,\mathrm{m}$, dan $d=0{,}016\,\mathrm{m}$ memberi $R\approx 29{,}8\,\Omega$; hasil ini mengasumsikan tanah homogen dan batang tunggal. Latihan 12.2: Uraikan bagaimana perubahan kelembapan musiman dapat memengaruhi rencana pengujian elektrode di lokasi Anda.</p>
<h4>Batas Cakupan</h4><p>Rumus contoh hanya ilustrasi estimasi. Lapisan tanah, batuan, pipa tertanam, dan interaksi elektrode dapat menyebabkan hasil lapangan berbeda. Jangan mengubah nilai ukur menjadi klaim kinerja tanpa menilai ketidakpastian dan kondisi uji.</p>
<h4>Keterkaitan</h4><p>Profil resistivitas digunakan untuk memilih kedalaman dan konfigurasi pada subbab C, serta membantu menilai kenaikan potensial bumi pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap tanah seragam, memakai data musim basah untuk mewakili musim kering, atau menyamakan satuan resistivitas dengan resistans elektrode.</p>
</details>

<details><summary><h3>C. Pengaruh kedalaman tanam dan konfigurasi paralel terhadap Ra</h3></summary>
<p><strong>Brief:</strong> Kedalaman dan susunan elektrode dapat mengubah resistans, tetapi keuntungan paralel dibatasi interaksi medan arus di dalam tanah.</p>
<h4>Tujuan</h4><p>Menilai pengaruh panjang, kedalaman, jarak, dan konfigurasi elektrode terhadap rancangan pembumian.</p>
<h4>Poin bahasan</h4><ul>
<li>Elektrode yang lebih panjang dapat mencapai lapisan tanah dengan karakteristik berbeda; perubahan hasil bergantung pada profil setempat. (Sumber: IEC 60364-5-54).</li>
<li>Elektrode paralel tidak otomatis memberi resistans total sebesar resistans satu elektrode dibagi jumlah elektrode karena medan arusnya dapat saling berinteraksi. (Sumber: IEEE Std 80-2013).</li>
<li>Pemilihan pemasangan, bahan, sambungan, dan perlindungan terhadap korosi perlu mengikuti persyaratan instalasi dan kondisi lingkungan. (Sumber: SNI 0225:2020).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$R_a$ adalah resistans elektrode instalasi terhadap bumi jauh sesuai susunan uji. $L$ menyatakan panjang elektrode, $d$ diameternya, dan $s$ jarak antarelektr o de; dalam dokumen desain, tulis simbol dan geometri secara konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk beberapa elektrode identik yang berjauhan dan tidak saling memengaruhi, pendekatan idealnya $R_{\mathrm{eq}}\approx R_1/n$. Pada pemasangan nyata, faktor pemanfaatan atau perhitungan geometri diperlukan karena distribusi arus saling tumpang tindih. Tentukan profil tanah, cek utilitas tertanam dan batas lokasi, pilih jarak serta kedalaman, lalu hitung dengan metode yang sesuai. Pasang sambungan yang andal dan ukur hasil setelah pekerjaan selesai; pemeriksaan kontinuitas saja tidak mengukur resistans elektrode terhadap bumi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: empat elektrode identik masing-masing $40\,\Omega$ akan memberi $10\,\Omega$ menurut model ideal tanpa interaksi; nilai aktual dapat lebih besar. Latihan 12.3: Jika hasil model ideal untuk enam elektrode masing-masing $30\,\Omega$, hitung resistans ideal dan sebutkan satu alasan hasil lapangan berbeda.</p>
<h4>Batas Cakupan</h4><p>Contoh tidak menetapkan jarak optimum atau menjamin nilai lapangan. Rancangan harus mempertimbangkan tanah berlapis, korosi, akses inspeksi, risiko kerusakan mekanis, serta pengaruh konfigurasi terhadap tegangan sentuh dan langkah.</p>
<h4>Keterkaitan</h4><p>Data resistivitas pada subbab B mendukung pemilihan geometri. Hasil susunan elektrode juga menjadi masukan bagi koordinasi sumber dan jaringan pada subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap penambahan batang selalu menurunkan resistans secara proporsional, mengabaikan jarak, atau menilai sistem hanya dari satu titik ukur.</p>
</details>

<details><summary><h3>D. Koordinasi resistans pembumian trafo distribusi dan jaringan TR</h3></summary>
<p><strong>Brief:</strong> Pembumian trafo dan jaringan tegangan rendah perlu dikoordinasikan berdasarkan skema sistem, jalur arus gangguan, dan proteksi.</p>
<h4>Tujuan</h4><p>Memahami perbedaan fungsi pembumian titik netral sumber, elektrode instalasi, dan penghantar proteksi pada jaringan distribusi.</p>
<h4>Poin bahasan</h4><ul>
<li>Susunan netral, PE, dan elektrode harus mengikuti sistem TN, TT, atau IT yang dirancang; hubungan konduktor tidak boleh diubah sembarangan. (Sumber: IEC 60364-1).</li>
<li>Pemilihan dan pemasangan penghantar pembumian serta elektrode harus mempertimbangkan kontinuitas, sambungan, dan ketahanan terhadap korosi. (Sumber: IEC 60364-5-54).</li>
<li>Pemeriksaan instalasi mencakup verifikasi visual dan pengujian yang sesuai; hasil harus dikaitkan dengan dokumentasi sistem. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>TR berarti tegangan rendah. $R_b$ di sini dipakai sebagai notasi proyek untuk resistans elektrode pembumian sumber/trafo, bukan simbol universal; $R_a$ menyatakan resistans elektrode instalasi bila relevan. N adalah netral, PE penghantar proteksi, dan PEN gabungan keduanya hanya pada bagian sistem yang memang dirancang demikian.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari diagram satu garis dan tetapkan batas sistem: titik netral trafo, pembumian sumber, konduktor jaringan, serta instalasi pelanggan. Telusuri arus gangguan dan jalur baliknya; pada TN, verifikasi impedans lingkar serta pemutusan proteksi, sedangkan pada TT evaluasi hubungan elektrode dan RCD. Jangan menjumlahkan atau memparalelkan nilai $R_a$ dan $R_b$ tanpa model jalur arus yang benar. Ukur sesuai metode, dokumentasikan kondisi, dan koordinasikan perubahan dengan pemilik jaringan serta personel berwenang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada TT, elektrode pelanggan $R_a=30\,\Omega$ dan elektrode trafo $R_b=5\,\Omega$ bukan otomatis resistans seri atau paralel; konfigurasi dan jalur arus menentukan hubungan elektriknya. Latihan 12.4: Buat daftar data yang perlu dikonfirmasi sebelum menilai pembumian trafo dan pelanggan pada jaringan TT.</p>
<h4>Batas Cakupan</h4><p>Penetapan skema jaringan dan batas kepemilikan harus mengikuti dokumen utilitas dan standar yang berlaku. Subbab ini tidak memberi nilai target universal untuk elektrode trafo atau jaringan.</p>
<h4>Keterkaitan</h4><p>Subbab A menjelaskan kaitan elektrode dengan proteksi. Pemodelan jalur arus dan potensial yang dibahas di sini mendukung evaluasi EPR pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap netral, PE, dan elektrode selalu dapat disatukan di sembarang titik, atau memakai nilai tahanan elektrode sebagai pengganti pemeriksaan impedans gangguan.</p>
</details>

<details><summary><h3>E. Batas aman kenaikan potensial bumi (EPR) pada gangguan satu fasa</h3></summary>
<p><strong>Brief:</strong> EPR memperkirakan kenaikan potensial sistem pembumian saat arus gangguan mengalir; nilainya perlu ditafsirkan bersama paparan manusia dan durasi gangguan.</p>
<h4>Tujuan</h4><p>Menjelaskan pengertian EPR, perhitungan awal, serta keterbatasan penggunaan satu angka sebagai ukuran keselamatan.</p>
<h4>Poin bahasan</h4><ul>
<li>EPR dapat diperkirakan dari arus yang masuk ke sistem pembumian dan impedans pembumian ekuivalen; pembagian arus ke jalur lain perlu diperhitungkan. (Sumber: IEEE Std 80-2013).</li>
<li>Tegangan sentuh dan langkah dipengaruhi distribusi potensial permukaan, durasi gangguan, dan kondisi paparan; EPR bukan tegangan sentuh itu sendiri. (Sumber: IEEE Std 80-2013).</li>
<li>Proteksi terhadap kejut listrik memerlukan desain dan verifikasi yang sesuai dengan jenis instalasi serta ketentuan keselamatan kerja. (Sumber: IEC 60364-4-41).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>EPR adalah kenaikan potensial bagian konduktif yang terhubung ke sistem pembumian terhadap bumi jauh ketika arus gangguan mengalir. $I_g$ adalah arus yang benar-benar masuk ke sistem pembumian yang dimodelkan; $Z_g$ adalah impedans ekuivalen pembumian. Arus gangguan total tidak selalu sama dengan $I_g$.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi awal dapat ditulis $EPR\approx I_g Z_g$; untuk pendekatan resistif sederhana, $EPR\approx I_g R_g$. Tentukan gangguan satu fasa yang relevan, waktu pemutusan, pembagian arus melalui netral, kabel, selubung atau jalur lain, dan impedans pembumian pada frekuensi yang sesuai. Selanjutnya analisis tegangan sentuh dan langkah pada lokasi yang dapat dijangkau, gunakan kriteria yang berlaku, lalu verifikasi proteksi dan mitigasi. Jangan menafsirkan EPR sebagai batas aman universal tanpa evaluasi kondisi paparan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika $I_g=100\,\mathrm{A}$ dan $R_g=2\,\Omega$, estimasi resistif EPR adalah $200\,\mathrm{V}$. Angka ini bukan tegangan sentuh aktual dan tidak membuktikan aman atau tidak aman dengan sendirinya. Latihan 12.5: Hitung estimasi EPR untuk $I_g=60\,\mathrm{A}$ dan $R_g=1{,}5\,\Omega$, lalu sebutkan dua data tambahan untuk analisis keselamatan.</p>
<h4>Batas Cakupan</h4><p>Estimasi sederhana mengabaikan variasi impedans, pembagian arus kompleks, dan gradien potensial. Evaluasi rinci memerlukan model jaringan dan pembumian yang tepat; gunakan kriteria standar yang berlaku untuk kasus tersebut.</p>
<h4>Keterkaitan</h4><p>Resistivitas dan musim (B), geometri elektrode (C), serta koordinasi pembumian sumber dan jaringan (D) memengaruhi parameter dan distribusi potensial.</p>
<h4>Kesalahan umum</h4><p>Menyamakan EPR dengan tegangan sentuh, menggunakan arus gangguan total sebagai $I_g$ tanpa analisis, atau menganggap satu nilai EPR sebagai batas aman universal.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Tegangan Langkah, Tegangan Sentuh, dan Zona Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas paparan tegangan di permukaan tanah, pengendalian risikonya, dan evaluasi pembumian dengan acuan standar yang relevan.</p>

<details><summary><h3>A. Definisi tegangan sentuh (Et) dan tegangan langkah (Es) menurut IEEE/IEC</h3></summary>
<p><strong>Brief:</strong> Besaran ini menggambarkan beda potensial yang dapat memapar tubuh saat gangguan.</p>
<h4>Tujuan</h4><p>Membedakan tegangan sentuh dan langkah agar bahaya di sekitar instalasi dapat dinilai dengan benar.</p>
<h4>Poin bahasan</h4><ul>
<li>Tegangan sentuh ialah beda potensial antara bagian konduktif yang tersentuh tangan dan permukaan tanah pada posisi kaki. (Sumber: IEEE Std 80-2013).</li>
<li>Tegangan langkah ialah beda potensial antara dua titik permukaan tanah yang berjarak satu langkah, lazimnya dimodelkan dengan jarak 1 m. (Sumber: IEEE Std 80-2013).</li>
<li>IEC membahas perlindungan terhadap kejut listrik dan verifikasi instalasi; penerapan definisi serta kriteria harus merujuk bagian standar yang sesuai. (Sumber: IEC 60364-4-41, IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$E_t$ adalah tegangan sentuh dan $E_s$ tegangan langkah, dalam volt. Nilai aktual bergantung pada distribusi potensial tanah, titik kontak, dan kondisi tubuh. Tegangan yang terukur bukan otomatis tegangan yang melintasi tubuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk evaluasi, tentukan skenario gangguan dan titik ukur, lalu hitung atau ukur beda potensial di antara titik kontak yang relevan. Model IEEE untuk tegangan sentuh dan langkah memasukkan arus gangguan, geometri jaringan pembumian, resistivitas tanah, serta lapisan permukaan; hasilnya dibandingkan dengan kriteria desain yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: bila potensial titik tangan 120 V dan potensial tanah di kaki 35 V, maka $E_t=|120-35|=85$ V. Latihan 13.1: Hitung $E_s$ jika potensial pada dua titik berjarak 1 m adalah 62 V dan 18 V.</p>
<h4>Batas Cakupan</h4><p>Contoh beda potensial ini bukan penetapan aman atau berbahaya; penilaian perlu durasi gangguan, jalur arus, dan kriteria standar.</p>
<h4>Keterkaitan</h4><p>Definisi ini menjadi masukan untuk batas durasi, lapisan permukaan, dan desain mesh pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menyamakan tegangan sentuh dengan tegangan terhadap bumi jauh, atau menganggap jarak langkah selalu sama pada semua metode uji.</p>
</details>

<details><summary><h3>B. Batas tegangan tubuh aman sebagai fungsi durasi gangguan (ts)</h3></summary>
<p><strong>Brief:</strong> Durasi arus melalui tubuh merupakan faktor penting dalam evaluasi risiko kejut.</p>
<h4>Tujuan</h4><p>Menjelaskan cara memakai kriteria tegangan tolerabel tanpa menganggapnya sebagai jaminan keselamatan universal.</p>
<h4>Poin bahasan</h4><ul>
<li>IEEE 80 memberikan persamaan tegangan sentuh dan langkah tolerabel untuk desain gardu, dengan asumsi dan parameter tertentu. (Sumber: IEEE Std 80-2013).</li>
<li>Durasi gangguan yang lebih singkat umumnya meningkatkan nilai tegangan tolerabel dalam model tersebut. (Sumber: IEEE Std 80-2013).</li>
<li>IEC 60364-4-41 menetapkan prinsip perlindungan terhadap kejut listrik; batas desain gardu IEEE tidak boleh diperlakukan sebagai batas umum IEC. (Sumber: IEC 60364-4-41).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>$t_s$ adalah durasi arus gangguan yang dipakai dalam evaluasi, dalam detik. Untuk model IEEE 80 bagi tubuh 50 kg, $E_{touch}=(1.000+1{,}5C_s\rho_s)\,0{,}116/\sqrt{t_s}$ dan $E_{step}=(1.000+6C_s\rho_s)\,0{,}116/\sqrt{t_s}$, dalam volt. $\rho_s$ dalam $\Omega\cdot\text{m}$ dan $C_s$ ialah faktor reduksi lapisan permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan waktu pembersihan gangguan dari koordinasi proteksi, lalu pilih model massa tubuh dan parameter permukaan sesuai metode. Bandingkan tegangan aktual hasil analisis dengan tegangan tolerabel. Contoh hitung: tanpa lapisan tambahan, untuk $t_s=0{,}5$ s, persamaan sentuh 50 kg memberi $1.000\times0{,}116/\sqrt{0{,}5}\approx164{,}0$ V. Nilai ini hanya keluaran model dengan asumsi yang disebutkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: nilai pada prosedur di atas berubah jika parameter lapisan atau durasi berubah. Latihan 13.2: Hitung tegangan sentuh tolerabel 50 kg untuk $t_s=0{,}25$ s dan $C_s\rho_s=0$, lalu nyatakan satu asumsi pembatasnya.</p>
<h4>Batas Cakupan</h4><p>Persamaan bukan ambang aman universal dan tidak menggantikan penilaian medis, proteksi, atau ketentuan setempat.</p>
<h4>Keterkaitan</h4><p>Nilai $t_s$ dipengaruhi kerja relai dan pemutus, sedangkan $\rho_s$ berkaitan dengan lapisan permukaan.</p>
<h4>Kesalahan umum</h4><p>Menggunakan durasi nominal yang tidak mencakup waktu pemutusan, atau mencampur satuan detik, kilogram, dan resistivitas.</p>
</details>

<details><summary><h3>C. Peran lapisan kerikil/aspal beresistivitas tinggi di gardu induk</h3></summary>
<p><strong>Brief:</strong> Lapisan permukaan dapat mengurangi arus tubuh dengan menambah resistansi pada kontak kaki-tanah.</p>
<h4>Tujuan</h4><p>Memahami fungsi dan keterbatasan kerikil atau aspal sebagai bagian dari mitigasi tegangan sentuh dan langkah.</p>
<h4>Poin bahasan</h4><ul>
<li>Lapisan permukaan yang resistivitasnya tinggi dapat menaikkan impedansi kontak kaki dan menurunkan arus yang mengalir melalui tubuh. (Sumber: IEEE Std 80-2013).</li>
<li>Efeknya dipengaruhi ketebalan, kadar air, kontaminasi, ukuran butir, dan pemeliharaan lapisan. (Sumber: IEEE Std 80-2013).</li>
<li>Perlindungan instalasi tetap perlu dirancang dan diverifikasi; lapisan permukaan tidak menggantikan pembumian serta pemutusan gangguan. (Sumber: IEC 60364-5-54, IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Resistivitas permukaan $\rho_s$ dinyatakan dalam $\Omega\cdot\text{m}$. Faktor reduksi $C_s$ dalam metode IEEE mewakili pengaruh lapisan terhadap tegangan tolerabel; nilainya bukan konstanta universal dan perlu ditentukan menurut geometri serta parameter lapisan.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur atau tetapkan resistivitas tanah dan bahan lapisan dengan metode yang sesuai, catat ketebalan serta kondisi basah yang relevan, lalu tentukan $C_s$ menurut prosedur IEEE 80. Masukkan parameter tersebut ke persamaan tegangan tolerabel. Evaluasi pula kontinuitas lapisan, drainase, dan kemungkinan tanah terbuka di tepi atau jalur akses.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lapisan kerikil kering dapat memiliki resistivitas lebih tinggi daripada tanah lembap, tetapi nilainya tidak boleh diasumsikan tanpa data desain atau pengukuran. Latihan 13.3: Susun tiga kondisi lapangan yang dapat menurunkan efektivitas lapisan kerikil gardu.</p>
<h4>Batas Cakupan</h4><p>Lapisan bukan isolasi sempurna; air, debu konduktif, pemadatan, dan kerusakan dapat mengubah kinerjanya. Jangan menyimpulkan aman hanya dari jenis material.</p>
<h4>Keterkaitan</h4><p>Parameter lapisan masuk dalam evaluasi batas tegangan tubuh dan perlu dipertimbangkan bersama distribusi potensial permukaan.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan kondisi basah, menganggap seluruh permukaan seragam, atau memakai resistivitas katalog tanpa memeriksa kondisi pemasangan.</p>
</details>

<details><summary><h3>D. Evaluasi distribusi potensial permukaan di sekitar elektrode</h3></summary>
<p><strong>Brief:</strong> Pemetaan potensial membantu menemukan gradien tinggi dan area yang memerlukan mitigasi.</p>
<h4>Tujuan</h4><p>Menjelaskan evaluasi potensial tanah di sekitar elektrode pembumian pada kondisi gangguan yang relevan.</p>
<h4>Poin bahasan</h4><ul>
<li>Distribusi potensial dipengaruhi arus yang masuk ke tanah, resistivitas dan lapisan tanah, serta bentuk dan kedalaman elektrode. (Sumber: IEEE Std 80-2013).</li>
<li>Pengukuran lapangan memerlukan prosedur, instrumen, dan kondisi uji yang sesuai agar hasil dapat ditafsirkan. (Sumber: IEC 60364-6).</li>
<li>Verifikasi instalasi pembumian merupakan bagian dari pemeriksaan keselamatan instalasi, bukan sekadar pengukuran satu titik. (Sumber: IEC 60364-5-54, IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Potensial permukaan $V(x,y)$ ialah potensial tanah di lokasi $(x,y)$ terhadap acuan yang ditetapkan. Gradien potensial menunjukkan perubahan potensial terhadap jarak; selisih pada jarak langkah 1 m dipakai untuk mengevaluasi $E_s$. Tegangan sentuh ditentukan dari beda potensial antara objek konduktif dan titik permukaan tempat kaki berpijak.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun model tanah dan elektrode, masukkan arus gangguan yang mengalir ke tanah serta geometri konduktor, lalu hitung $V(x,y)$ pada kisi lokasi. Dari peta tersebut ambil beda potensial untuk pasangan titik kaki dan tangan-kaki. Periksa area pagar, tepi mesh, pintu, dan lintasan operator. Cocokkan model dengan pengukuran yang dapat dilakukan secara aman dan sesuai prosedur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada dua titik permukaan berjarak 1 m, potensial 48 V dan 31 V menghasilkan beda langkah $|48-31|=17$ V. Latihan 13.4: Tentukan beda potensial antara objek 76 V dan titik pijak 29 V, lalu sebutkan data tambahan yang dibutuhkan untuk menyimpulkan risikonya.</p>
<h4>Batas Cakupan</h4><p>Nilai contoh tidak menyatakan batas aman. Model sederhana dapat meleset bila tanah berlapis, arus terbagi ke jalur lain, atau kondisi permukaan berubah.</p>
<h4>Keterkaitan</h4><p>Peta potensial menjadi dasar penempatan mesh dan grading ring serta pemeriksaan kebutuhan lapisan permukaan.</p>
<h4>Kesalahan umum</h4><p>Mengukur terhadap acuan yang tidak stabil, mengabaikan tepi elektrode, atau menyamakan potensial tanah setempat dengan tegangan sentuh tubuh.</p>
</details>

<details><summary><h3>E. Penerapan mesh pembumian dan grading ring untuk pemerataan potensial</h3></summary>
<p><strong>Brief:</strong> Mesh dan grading ring mengendalikan profil potensial melalui distribusi konduktor yang dirancang.</p>
<h4>Tujuan</h4><p>Merangkum fungsi konfigurasi konduktor pembumian dalam mengurangi gradien potensial dan membantu mencapai kriteria desain.</p>
<h4>Poin bahasan</h4><ul>
<li>Mesh gardu menghubungkan konduktor tertanam untuk membagi arus gangguan dan mengendalikan potensial permukaan. (Sumber: IEEE Std 80-2013).</li>
<li>Grading ring dapat membantu meratakan potensial di sekitar objek atau area tertentu bila dirancang dan dihubungkan dengan benar. (Sumber: IEEE Std 80-2013).</li>
<li>Pemilihan, pemasangan, dan verifikasi konduktor pembumian harus sesuai rancangan instalasi serta ketentuan yang berlaku. (Sumber: IEC 60364-5-54, IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Mesh ialah jaringan konduktor pembumian yang ditanam dengan susunan kisi. Grading ring ialah konduktor berbentuk cincin untuk membantu mengendalikan perubahan potensial di area sasaran. Kinerja bergantung pada jarak konduktor, kedalaman, ukuran, ikatan listrik, karakteristik tanah, dan arus yang dialirkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan arus gangguan ke tanah dan durasi proteksi; karakterisasikan tanah; susun geometri mesh serta sambungan elektrode; lalu hitung kenaikan potensial tanah, tegangan mesh, sentuh, dan langkah dengan metode yang sesuai. Uji skenario tepi, pagar, dan titik injeksi arus. Revisi jarak atau jalur konduktor bila hasil melampaui kriteria desain, kemudian verifikasi pemasangan dan kontinuitas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: mesh persegi 10 m kali 10 m dengan jarak antarjalur 2 m memiliki 6 jalur sejajar pada tiap arah bila konduktor dipasang di kedua tepi dan berselang 2 m; jumlah dan panjang final harus mengikuti gambar desain. Latihan 13.5: Untuk area 12 m kali 8 m dengan jarak kisi 2 m, hitung banyak jalur pada tiap arah dengan asumsi konduktor di kedua tepi.</p>
<h4>Batas Cakupan</h4><p>Jumlah konduktor saja tidak membuktikan keselamatan; analisis arus, tanah, sambungan, korosi, dan kondisi nyata tetap diperlukan.</p>
<h4>Keterkaitan</h4><p>Desain mesh memanfaatkan evaluasi distribusi potensial dan kriteria tegangan tolerabel, serta dapat dilengkapi lapisan permukaan.</p>
<h4>Kesalahan umum</h4><p>Menganggap mesh selalu menyamakan potensial, mengabaikan area tepi, atau memasang grading ring tanpa memastikan ikatan dan sasaran desainnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Pembumian pada Sistem Multi-Sumber: Genset dan ATS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinasi netral, penghantar proteksi, ATS, RCD, dan proteksi gangguan bumi ketika instalasi berpindah antara sumber utilitas dan genset.</p>

<details><summary><h3>A. Koneksi titik netral genset pada sistem TN-S dan TN-C-S</h3></summary>
  <p><strong>Brief:</strong> Penentuan hubungan netral genset dengan bumi harus sesuai susunan sistem dan rancangan perpindahan sumber.</p>
  <h4>Tujuan</h4><p>Menjaga jalur arus gangguan yang efektif tanpa membentuk hubungan netral–PE tambahan yang tidak direncanakan. Netral dan PE memiliki fungsi berbeda; keduanya tidak boleh dipertukarkan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada TN-S, N dan PE terpisah pada instalasi; titik netral sumber dibumikan sesuai rancangan, sedangkan ikatan N–PE di sisi beban tidak dibuat sembarang. (Sumber: IEC 60364-1, 60364-5-54).</li>
    <li>Pada TN-C-S, PEN dipisah menjadi N dan PE pada titik yang ditetapkan; setelah pemisahan, N tidak disambungkan kembali ke PE di sisi hilir. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
    <li>Apakah netral genset menjadi netral terikat bumi atau tetap terisolasi bergantung pada topologi ATS, pembumian sumber, dan skema proteksi yang dirancang serta diverifikasi. (Sumber: IEC 60364-4-41, 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N adalah penghantar netral; PE penghantar proteksi; PEN penghantar gabungan netral dan proteksi. ATS memindahkan beban antarsumber. Ikatan N–PE adalah hubungan pada titik yang ditentukan rancangan, bukan pengganti penghantar PE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: gambar kedua sumber, seluruh kutub yang dipindahkan, titik ikatan N–PE, dan jalur PE; pastikan tidak ada PEN yang diputus oleh perangkat pemindah. Verifikasi kontinuitas PE dan konfigurasi netral pada tiap posisi ATS. Untuk gangguan, arus kembali melalui lintasan logam yang dirancang; impedansi lintasan perlu memungkinkan pemutusan proteksi dalam waktu yang berlaku. Jangan menetapkan ikatan hanya dari asumsi bahwa rangka genset sudah dibumikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: genset 230/400 V, 50 Hz mempunyai tegangan fasa-netral nominal 230 V; nilai itu tidak menentukan sendiri apakah netral harus diputus ATS atau diikat ke bumi. Latihan 14.1: gambarkan jalur N dan PE pada TN-S untuk dua sumber dan tandai titik ikatan yang perlu diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Uraian ini bukan desain spesifik; keputusan akhir memerlukan diagram, data genset, sistem pembumian eksisting, dan ketentuan setempat yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Hubungkan dengan pemilihan ATS 3- atau 4-kutub pada Subbab B dan pengujian instalasi pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Membuat ikatan N–PE di beberapa titik, menganggap elektroda bumi menggantikan PE, atau memutus PEN alih-alih hanya memindahkan penghantar yang memang dirancang untuk diputus.</p>
</details>

<details><summary><h3>B. Bahaya loop netral paralel dan pemilihan ATS 3-kutub vs 4-kutub</h3></summary>
  <p><strong>Brief:</strong> Kutub netral ATS dipilih berdasarkan skema pembumian dan kemungkinan hubungan antarnetral saat sumber tersambung.</p>
  <h4>Tujuan</h4><p>Mencegah arus netral mengalir melalui PE, rangka, atau ikatan paralel serta memastikan hanya sumber yang dimaksud memasok beban pada setiap keadaan operasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>ATS 3-kutub umumnya memindahkan tiga fasa sementara netral tetap tersambung; hal ini dapat sesuai pada rancangan tertentu, tetapi dapat mempertahankan hubungan netral antarsumber. (Sumber: IEC 60364-1, 60364-5-54).</li>
    <li>ATS 4-kutub memindahkan netral bersama tiga fasa; urutan dan sifat perpindahan netral harus sesuai desain, termasuk mencegah kondisi yang mengganggu referensi pembumian. (Sumber: IEC 60364-4-41).</li>
    <li>PEN tidak diperlakukan sebagai netral biasa untuk diputus; identifikasi titik pemisahan PEN dan koordinasikan pemilihan perangkat dengan sistem TN-C-S. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Loop netral paralel terjadi bila arus netral memperoleh lebih dari satu lintasan, misalnya melalui netral dan jalur PE akibat ikatan tambahan. “Terbuka transisi” dan “tertutup transisi” menjelaskan apakah sumber lama diputus sebelum sumber baru tersambung atau terdapat periode paralel; penggunaan paralel memerlukan rancangan dan persetujuan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua lintasan paralel dengan impedansi $Z_1$ dan $Z_2$, pembagian arus secara sederhana mengikuti $I_1=I_\text{total}\times Z_2/(Z_1+Z_2)$ dan $I_2=I_\text{total}\times Z_1/(Z_1+Z_2)$, bila impedansi dapat dimodelkan sebagai skalar. Prosedur: petakan konduktor netral dan ikatan, periksa apakah sumber dapat tersambung bersamaan, lalu evaluasi kemampuan ATS, interlock, dan perlindungan. Pengukuran arus pada PE saat beban normal dapat membantu menemukan arus tak diharapkan, tetapi bukan satu-satunya bukti keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika arus 10 A terbagi pada lintasan 1 Ω dan 3 Ω, model sederhana memberi 7,5 A pada lintasan 1 Ω dan 2,5 A pada lintasan 3 Ω; pembagian nyata bergantung impedansi rangkaian lengkap. Latihan 14.2: tentukan pemeriksaan yang membedakan sambungan netral paralel dari arus bocor beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada aturan universal bahwa ATS 3-kutub atau 4-kutub selalu benar; penilaian wajib mengacu pada rancangan sistem, instruksi pabrikan, dan standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Konfigurasi netral menentukan perilaku RCD (Subbab C) dan efektivitas proteksi gangguan bumi saat island (Subbab D).</p>
  <h4>Kesalahan umum</h4><p>Memilih kutub ATS hanya berdasarkan jumlah fasa, mengabaikan netral bersama, atau menganggap arus pada PE normal tanpa menelusuri sumbernya.</p>
</details>

<details><summary><h3>C. Pencegahan trip palsu RCD akibat percabangan jalur balik netral</h3></summary>
  <p><strong>Brief:</strong> RCD dapat trip ketika arus yang keluar melalui penghantar aktif tidak seluruhnya kembali melewati sensor yang sama.</p>
  <h4>Tujuan</h4><p>Menjaga arus netral setiap sirkuit melewati RCD yang melindungi sirkuit tersebut dan mencegah arus balik menyebar ke netral sirkuit lain atau PE.</p>
  <h4>Poin bahasan</h4><ul>
    <li>RCD membandingkan jumlah arus pada penghantar aktif yang melewati sensor; selisih yang mencapai kondisi operasinya dapat menyebabkan pemutusan. (Sumber: IEC 60364-4-41).</li>
    <li>Netral sisi beban dari dua RCD tidak boleh dicampur tanpa rancangan yang secara khusus mendukungnya; setiap sirkuit harus memiliki jalur balik yang sesuai. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
    <li>Pada instalasi multi-sumber, periksa posisi netral ATS, ikatan N–PE, pembagian netral, dan beban elektronik sebelum menyimpulkan RCD rusak. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arus residual adalah jumlah vektor arus pada penghantar aktif yang dipantau. Untuk satu fasa, pendekatan dasarnya ialah $I_\Delta=|I_L-I_N|$. Trip yang tidak diinginkan bukan berarti RCD pasti rusak; penyebab dapat berupa kebocoran nyata, pembagian jalur balik, transien, atau kesalahan pengawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi pekerjaan dengan prosedur aman dan personel kompeten. Telusuri netral keluaran tiap RCD sampai beban, pastikan tidak ada sambungan silang atau ikatan N–PE di hilir yang tak dirancang. Ukur arus residual dengan alat yang sesuai, lalu uji RCD menggunakan metode dan waktu uji yang ditentukan untuk jenis perangkat serta standar. Dokumentasikan hasil untuk kedua posisi sumber; jangan mengatasi trip dengan meniadakan PE atau melepas proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika arus fasa 5,00 A dan arus balik netral yang melewati sensor 4,98 A, selisih terukur adalah 0,02 A atau 20 mA; trip bergantung karakteristik RCD dan kondisi pengujian. Latihan 14.3: pada dua sirkuit ber-RCD, susun urutan pemeriksaan saat satu RCD trip hanya ketika ATS berpindah ke genset.</p>
  <h4>Batas Cakupan</h4><p>Nilai contoh bukan ambang universal. Ambang, tipe, selektivitas, dan waktu pemutusan harus ditentukan dari kebutuhan proteksi dan ketentuan yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Periksa Subbab A dan B sebelum mengubah pengawatan netral; koordinasikan hasil dengan setelan proteksi pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan netral setelah RCD, menghubungkan netral ke PE di sisi beban, atau mengganti RCD dengan tipe lain tanpa analisis arus bocor dan kompatibilitas beban.</p>
</details>

<details><summary><h3>D. Pengaturan proteksi gangguan bumi saat beroperasi mode pulau (island)</h3></summary>
  <p><strong>Brief:</strong> Perpindahan ke genset dapat mengubah arus gangguan yang tersedia dan lintasan baliknya, sehingga proteksi perlu diverifikasi pada mode pulau.</p>
  <h4>Tujuan</h4><p>Memastikan gangguan bumi terdeteksi dan diputus sesuai rancangan ketika sumber utilitas tidak memasok instalasi, tanpa mengandalkan asumsi karakteristik sumber yang berbeda.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Arus hubung singkat genset dapat berbeda dari arus sumber utilitas karena karakteristik alternator dan pengendali; verifikasi perangkat pada kondisi operasi yang relevan. (Sumber: IEC 60364-4-41).</li>
    <li>Pastikan susunan netral dan pembumian saat island menyediakan acuan serta lintasan gangguan yang sesuai dengan skema proteksi. (Sumber: IEC 60364-5-54).</li>
    <li>Verifikasi inspeksi, pengujian, dan fungsi pemutusan instalasi; pencatatan hasil perlu mencakup mode sumber yang diuji. (Sumber: IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mode island berarti beban dilayani sumber lokal yang terpisah dari jaringan utilitas. Gangguan bumi adalah hubungan tak dikehendaki antara bagian aktif dan bumi atau bagian konduktif yang terhubung ke PE. RCD, proteksi arus lebih, dan relai gangguan bumi memiliki prinsip serta batas penerapan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan awal gangguan, hubungan konseptualnya $I_f=U_0/Z_s$, dengan $U_0$ tegangan fasa-ke-bumi dan $Z_s$ impedansi loop gangguan. Nilai aktual harus memakai data sumber dan konfigurasi yang relevan, termasuk keterbatasan arus genset. Prosedur: identifikasi mode TN/TT/IT, hitung atau ukur parameter sesuai metode yang sah, cocokkan waktu pemutusan dengan proteksi, uji perangkat menurut instruksi pabrikan, lalu ulangi pada konfigurasi utilitas dan island. Pengujian bertegangan hanya oleh personel kompeten dengan pengendalian risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mode pulau genset dengan $U_0=230$ V dan impedans lingkar lebih tinggi $Z_s=1{,}84$ Ω, perkiraan awal $I_f=230/1{,}84=125$ A. Angka ini belum membuktikan pemutusan memadai tanpa kurva perangkat dan data sumber. Latihan 14.4: daftar data yang diperlukan untuk menilai apakah proteksi arus lebih bekerja pada mode island.</p>
  <h4>Batas Cakupan</h4><p>Rumus sederhana tidak menggantikan studi koordinasi, pengukuran profesional, kurva waktu-arus, ataupun persyaratan pemutusan setempat.</p>
  <h4>Keterkaitan</h4><p>Mode island ditentukan juga oleh netral ATS (Subbab B); hasil pemeriksaan RCD (Subbab C) dan relai (Subbab E) perlu dikaji bersama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setelan yang lolos pada utilitas otomatis memadai pada genset, atau menguji dengan membuat gangguan berbahaya tanpa prosedur dan alat yang sesuai.</p>
</details>

<details><summary><h3>E. Penandaan dan verifikasi relai ground fault pada sumber ganda</h3></summary>
  <p><strong>Brief:</strong> Identifikasi, setelan, dan uji relai gangguan bumi harus dapat ditelusuri untuk setiap konfigurasi sumber dan ATS.</p>
  <h4>Tujuan</h4><p>Mengurangi salah operasi dan memastikan perangkat yang tepat mendeteksi serta memerintahkan pemutusan pada sumber utilitas maupun genset.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Label harus mengidentifikasi relai, pemutus yang dikendalikannya, sumber terkait, dan konfigurasi operasi; diagram satu garis perlu konsisten dengan kondisi lapangan. (Sumber: IEC 60364-6).</li>
    <li>Setelan proteksi perlu dikoordinasikan dengan kemampuan sumber, karakteristik sensor, pemutus, dan kebutuhan selektivitas. (Sumber: IEC 60364-4-41).</li>
    <li>Pengujian dan pemeliharaan harus mengikuti prosedur, instruksi pabrikan, serta dokumentasi hasil; pengujian tidak boleh mengandalkan indikator panel saja. (Sumber: Permenaker RI No. 12 Tahun 2015 jo. No. 33 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Relai ground fault mengolah masukan sensor arus atau tegangan residual dan memberi perintah trip sesuai logika serta setelannya. CT adalah transformator arus; ZCT adalah sensor arus residual yang melingkupi penghantar aktif sesuai rancangan. “Pickup” ialah nilai operasi yang disetel, sedangkan waktu tunda menentukan respons waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: cocokkan nomor relai dan sensor dengan gambar, periksa polaritas serta jalur kabel, konfirmasi sumber yang dipilih dan status ATS, lalu lakukan uji fungsi terencana dengan alat uji yang sesuai. Catat pickup, waktu operasi, pemutus yang trip, posisi ATS, dan identitas instrumen. Uji injeksi sekunder memeriksa rangkaian relai, tetapi tidak dengan sendirinya membuktikan seluruh jalur sensor dan pemutus; cakupan uji harus dinyatakan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: relai berpickup 0,30 A yang diuji dengan injeksi 0,36 A menerima arus uji sebesar 1,20 kali pickup; waktu operasi tetap harus diukur dan dibandingkan dengan spesifikasi perangkat. Latihan 14.5: buat format catatan uji untuk dua sumber yang memuat posisi ATS, nilai injeksi, waktu trip, dan pemutus yang beroperasi.</p>
  <h4>Batas Cakupan</h4><p>Nilai contoh bukan rekomendasi setelan. Pemilihan pickup dan tunda memerlukan data sistem, studi koordinasi, serta kepatuhan terhadap ketentuan keselamatan kerja.</p>
  <h4>Keterkaitan</h4><p>Relai harus selaras dengan netral dan ATS (Subbab A–B), RCD (Subbab C), serta kondisi arus gangguan pada mode island (Subbab D).</p>
  <h4>Kesalahan umum</h4><p>Label tidak menunjukkan sumber yang aktif, pengujian hanya pada satu mode, sensor mencakup penghantar yang keliru, atau hasil injeksi sekunder dianggap sebagai uji lengkap sistem.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Pembumian Sistem Khusus: Ruang Medis, PV, dan EV Charging</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum prinsip pembumian, ikatan potensial, proteksi, dan verifikasi untuk fasilitas medis, PV, EV, telekomunikasi, serta zona basah.</p>

<details><summary><h3>A. Sistem IT medis dengan trafo isolasi dan IMD (IEC 60364-7-710)</h3></summary>
  <p><strong>Brief:</strong> Sistem IT medis menjaga kontinuitas suplai pada gangguan isolasi pertama, tetapi tetap memerlukan pemantauan dan respons terencana.</p>
  <h4>Tujuan</h4><p>Memahami hubungan trafo isolasi, konduktor proteksi, ikatan potensial, dan perangkat pemantau isolasi (IMD) pada lokasi medis yang memang disyaratkan memakai sistem tersebut.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rangkaian sekunder trafo isolasi tidak dibumikan langsung; bagian konduktif terbuka peralatan dihubungkan ke konduktor proteksi dan ikatan potensial sesuai desain. (Sumber: IEC 60364-7-710).</li>
    <li>IMD memantau tahanan isolasi terhadap bumi dan memberi alarm saat nilai turun melewati ambang yang ditetapkan; alarm perlu ditindaklanjuti oleh petugas. (Sumber: IEC 60364-7-710).</li>
    <li>Proteksi arus lebih, pemilihan trafo, tata letak, dan pengujian harus mengikuti standar serta klasifikasi ruang medis yang berlaku. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem IT berarti sumber terisolasi dari bumi atau dihubungkan melalui impedansi, sementara bagian konduktif terbuka dibumikan. IMD adalah alat pemantau isolasi; PE adalah konduktor proteksi. Alarm IMD bukan pengganti proteksi arus lebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan: klasifikasikan ruang, verifikasi kebutuhan sistem IT, periksa kontinuitas PE dan ikatan potensial, uji fungsi IMD serta alarm, lalu dokumentasikan hasil. Jangan menentukan ambang IMD tanpa merujuk standar dan petunjuk perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: trafo 5 kVA pada 230 V memiliki arus nominal sisi sekunder $I = 5.000/230 \approx 21{,}7$ A. Nilai ini belum menentukan setelan proteksi. Latihan 15.1: Susun daftar pemeriksaan sebelum ruang medis dioperasikan.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan kelas ruang, ambang alarm, atau ukuran trafo untuk proyek tertentu; hal itu harus ditentukan dari edisi standar yang berlaku dan kajian desain.</p>
  <h4>Keterkaitan</h4><p>Kontinuitas PE dan verifikasi instalasi terkait dengan persyaratan proteksi kejut serta pemeriksaan awal dan berkala. (Sumber: IEC 60364-4-41; IEC 60364-6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap alarm IMD memutus suplai, mengabaikan ikatan potensial, atau memakai sistem IT tanpa prosedur respons alarm dan pemeliharaan.</p>
</details>

<details><summary><h3>B. Pembumian rangka panel PV dan syarat RCD tipe B pada inverter</h3></summary>
  <p><strong>Brief:</strong> Rangka dan bagian konduktif instalasi PV perlu ditangani sebagai bagian dari rancangan proteksi; pemilihan RCD bergantung pada karakteristik inverter.</p>
  <h4>Tujuan</h4><p>Membedakan pembumian protektif rangka dari pembumian fungsional dan memahami kapan RCD tipe B dapat diperlukan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Rangka modul dan struktur logam yang menjadi bagian konduktif terbuka dihubungkan ke sistem proteksi sesuai rancangan, dengan sambungan yang tahan lingkungan dan terverifikasi. (Sumber: IEC 60364-5-54).</li>
    <li>Jangan menyamakan pembumian rangka dengan pembumian kutub DC; konfigurasi sisi DC mengikuti rancangan inverter dan ketentuan instalasi. (Sumber: SNI 0225:2020).</li>
    <li>RCD tipe B digunakan bila karakteristik arus sisa inverter dapat mengganggu RCD tipe lain dan tidak ada deteksi arus DC yang memadai; ikuti petunjuk pabrikan serta ketentuan instalasi. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>RCD mendeteksi ketidakseimbangan arus pada penghantar aktif. Tipe B dirancang untuk bentuk arus sisa yang lebih beragam, termasuk komponen DC halus. Ketentuan penggunaan tidak dapat ditetapkan hanya dari label “inverter”.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa skema inverter, deteksi arus sisa bawaan, jenis RCD yang diizinkan pabrikan, dan koordinasi proteksi. Pastikan kontinuitas ikatan rangka ke PE dengan pengujian yang sesuai; catat hasil serta kondisi sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inverter PV 3,6 kW satu fase pada 230 V menghasilkan arus keluaran nominal sekitar $3.600/230 \approx 15{,}65$ A pada faktor daya satu; angka ini bukan dasar tunggal memilih RCD. Latihan 15.2: Tentukan informasi pabrikan yang harus diperiksa sebelum memilih RCD.</p>
  <h4>Batas Cakupan</h4><p>Ukuran konduktor, skema pembumian DC, dan tipe RCD harus ditentukan dari standar lengkap, petunjuk inverter, serta kondisi instalasi aktual.</p>
  <h4>Keterkaitan</h4><p>Kontinuitas konduktor proteksi dan verifikasi instalasi merupakan bagian dari keselamatan listrik. (Sumber: IEC 60364-5-54; IEC 60364-6).</p>
  <h4>Kesalahan umum</h4><p>Memasang RCD tipe B secara otomatis pada semua inverter, mengabaikan deteksi DC bawaan, atau menganggap rangka yang berdekatan pasti memiliki kontinuitas listrik.</p>
</details>

<details><summary><h3>C. Mitigasi risiko putus PEN pada titik pengisian EV (IEC 60364-7-722)</h3></summary>
  <p><strong>Brief:</strong> Putusnya PEN pada sistem TN-C-S dapat menaikkan potensial bagian konduktif yang terhubung ke PE; pengisian EV memerlukan rancangan yang menangani bahaya ini.</p>
  <h4>Tujuan</h4><p>Mengenali mekanisme risiko putus PEN dan memahami bahwa mitigasi ditentukan oleh skema suplai serta perangkat yang sesuai.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada gangguan PEN, titik netral instalasi dapat bergeser sehingga tegangan sentuh pada bagian konduktif yang terikat PE berpotensi meningkat. (Sumber: IEC 60364-7-722).</li>
    <li>Rancangan titik pengisian harus mengikuti metode proteksi yang diizinkan untuk skema suplai, termasuk penggunaan perangkat deteksi dan pemutusan yang sesuai bila dipersyaratkan. (Sumber: IEC 60364-7-722).</li>
    <li>RCD tetap berperan dalam proteksi arus sisa, tetapi tidak boleh diasumsikan sebagai satu-satunya solusi untuk gangguan PEN. (Sumber: IEC 60364-4-41; IEC 60364-7-722).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PEN menggabungkan fungsi konduktor proteksi dan netral pada bagian sistem yang diizinkan. PE adalah konduktor proteksi, N konduktor netral, dan EVSE adalah peralatan suplai kendaraan listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi sistem pembumian dan batas PEN/PE/N; telusuri lokasi pemisahan PEN; pastikan perangkat mitigasi kompatibel dengan instalasi dan petunjuknya; uji fungsi pemutusan serta RCD. Jangan mengubah ikatan N-PE di hilir tanpa dasar desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suplai 230 V fase-netral, gangguan PEN dapat membuat potensial PE menyimpang dari bumi setempat; besar tegangannya bergantung pada kondisi jaringan dan beban, bukan angka tetap. Latihan 15.3: Gambarkan alur inspeksi untuk EVSE pada suplai TN-C-S.</p>
  <h4>Batas Cakupan</h4><p>Solusi perangkat dan nilai setelan bergantung pada konfigurasi jaringan, standar nasional yang berlaku, serta instruksi produsen; evaluasi instalasi oleh tenaga kompeten diperlukan.</p>
  <h4>Keterkaitan</h4><p>Proteksi kejut listrik, pemutusan otomatis, dan verifikasi instalasi harus dikoordinasikan. (Sumber: IEC 60364-4-41; IEC 60364-6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektroda lokal selalu mencegah bahaya putus PEN, mengandalkan RCD saja, atau menyatukan kembali N dan PE di sisi beban.</p>
</details>

<details><summary><h3>D. Pembumian sistem telekomunikasi dan pusat data (mesh-BN vs IBN)</h3></summary>
  <p><strong>Brief:</strong> Jaringan ikatan yang dirancang baik membantu mengendalikan beda potensial dan menyediakan rujukan pembumian yang konsisten bagi instalasi.</p>
  <h4>Tujuan</h4><p>Memahami perbedaan konseptual mesh-BN dan IBN, serta menghubungkannya dengan ikatan protektif dan pengendalian tegangan sentuh.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mesh-BN adalah jaringan ikatan yang saling terhubung membentuk kisi untuk mengurangi impedansi jalur dan beda potensial lokal; penerapannya perlu dirancang, bukan sekadar menambah kabel. (Sumber: IEC 60364-5-54).</li>
    <li>IBN adalah jaringan ikatan terisolasi dari jaringan ikatan lain kecuali pada titik yang ditentukan; pemisahan ini harus konsisten dengan desain sistem dan perlindungan keselamatan. (Sumber: IEC 60364-5-54).</li>
    <li>Evaluasi risiko tegangan sentuh dan langkah memerlukan kondisi gangguan serta karakteristik tanah yang relevan; nilai tidak dapat disimpulkan hanya dari bentuk jaringan. (Sumber: IEEE Std 80-2013).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>BN berarti bonding network atau jaringan ikatan. Mesh-BN membentuk kisi interkoneksi; IBN membatasi koneksi ke jaringan lain pada titik yang ditentukan. Keduanya bukan pengganti konduktor proteksi yang diwajibkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan rangka logam, rak, jalur kabel, PE, dan titik ikatan; identifikasi jalur arus gangguan; tetapkan titik interkoneksi; lalu verifikasi kontinuitas dan dokumentasikan konfigurasi. Analisis tegangan sentuh memerlukan studi kondisi gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk arus gangguan 100 A dan impedansi jalur 0,10 Ω, jatuh tegangan sederhana $V=IR=100\times0{,}10=10$ V. Model ini mengabaikan induktansi dan pembagian arus. Latihan 15.4: Buat sketsa mesh-BN untuk satu ruang rak.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan standar desain EMC atau aturan khusus pusat data di luar sumber yang disebutkan; rancangan perlu dikoordinasikan dengan persyaratan instalasi dan peralatan.</p>
  <h4>Keterkaitan</h4><p>Ikatan protektif, pembumian, serta inspeksi kontinuitas menjadi dasar keselamatan instalasi. (Sumber: IEC 60364-5-54; IEC 60364-6).</p>
  <h4>Kesalahan umum</h4><p>Mengisolasi IBN tanpa mempertimbangkan keselamatan, membuat banyak ikatan tak terencana, atau menganggap kisi logam otomatis menjamin tegangan sentuh aman.</p>
</details>

<details><summary><h3>E. Ikatan potensial pada zona kamar mandi dan kolam renang</h3></summary>
  <p><strong>Brief:</strong> Ikatan potensial mengurangi beda tegangan yang dapat disentuh bersamaan; penentuan bagian yang harus diikat bergantung pada zona dan instalasi.</p>
  <h4>Tujuan</h4><p>Mengenali prinsip ikatan potensial pada lingkungan basah dan membedakan bagian konduktif asing dari bagian konduktif terbuka peralatan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bagian konduktif terbuka peralatan dihubungkan ke PE; ikatan tambahan diterapkan jika dipersyaratkan oleh kondisi dan aturan instalasi yang berlaku. (Sumber: IEC 60364-4-41).</li>
    <li>Pipa atau struktur logam yang dapat membawa potensial dari luar dinilai sebagai kemungkinan bagian konduktif asing; keputusan ikat perlu mempertimbangkan kontinuitas dan sumber potensialnya. (Sumber: IEC 60364-5-54).</li>
    <li>Zona kamar mandi dan kolam memiliki risiko khusus; desain, pemilihan peralatan, inspeksi, dan pengujian harus mengikuti ketentuan PUIL yang berlaku. (Sumber: SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ikatan potensial menghubungkan bagian konduktif yang ditentukan agar beda potensial berbahaya berkurang. PE menghubungkan bagian konduktif terbuka ke sistem proteksi; bagian konduktif asing dapat membawa potensial bumi masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan zona dan peralatan, identifikasi PE serta bagian konduktif asing, tentukan kebutuhan ikatan menurut ketentuan yang berlaku, lalu verifikasi kontinuitas dan fungsi proteksi. Jangan menghubungkan logam secara sembarang tanpa pemeriksaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua titik yang berbeda potensial 12 V dan terhubung oleh jalur 0,20 Ω memiliki arus teoritis $I=12/0{,}20=60$ A; ini bukan arus sentuh aman dan menunjukkan pentingnya menilai jalur gangguan. Latihan 15.5: Identifikasi bagian logam yang perlu diperiksa di sekitar kolam.</p>
  <h4>Batas Cakupan</h4><p>Ukuran konduktor, batas zona, dan persyaratan tambahan harus dirujuk pada bagian PUIL yang berlaku untuk lokasi spesifik.</p>
  <h4>Keterkaitan</h4><p>Ikatan potensial harus berkoordinasi dengan pembumian, proteksi kejut, dan pemeriksaan instalasi. (Sumber: IEC 60364-4-41; IEC 60364-6).</p>
  <h4>Kesalahan umum</h4><p>Mengikat semua pipa tanpa menilai fungsinya, mengabaikan kontinuitas PE, atau menganggap ikatan potensial menghapus kebutuhan proteksi arus sisa dan pemilihan peralatan yang benar.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Gangguan Pembumian, Arus Nyasar, dan Kompatibilitas EMC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arus pembumian dan harmonik, gangguan sinyal, serta cara mengurangi risiko EMC dengan tetap menjaga keselamatan instalasi.</p>

<details><summary><h3>A. Mekanisme ground loop dan interferensi pada sinyal analog/instrumentasi</h3></summary>
<p><strong>Brief:</strong> Mengenali jalur arus tak diinginkan yang mengganggu pengukuran.</p>
<h4>Tujuan</h4><p>Memahami bagaimana beda potensial antartitik referensi dan kopling elektromagnetik dapat menimbulkan galat pada sinyal analog.</p>
<h4>Poin bahasan</h4><ul>
<li>Ground loop terbentuk ketika dua atau lebih jalur konduktif menghubungkan referensi yang sama, sementara terdapat beda potensial di antaranya. (Sumber: IEC 60364-5-54).</li>
<li>Arus pada loop dapat menghasilkan jatuh tegangan yang masuk sebagai tegangan derau seri pada masukan instrumen. (Sumber: IEC 60364-1).</li>
<li>Ikatan equipotensial dan tata letak kabel harus dirancang tanpa memutus fungsi proteksi listrik. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ground loop adalah lintasan tertutup melalui konduktor referensi, pelindung, atau pembumian. $V_g$ adalah beda potensial antartitik referensi; $I_g$ arus loop; $R_g$ resistansi lintasan. Kopling magnetik bergantung pada luas loop dan medan yang berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan jatuh tegangan: $V_g=I_gR_g$. Ukur beda potensial dan arus dengan instrumen yang sesuai, telusuri kedua ujung jalur, lalu identifikasi apakah jalur tersebut PE, bonding, shield, atau referensi sinyal. Evaluasi routing dan terminasi shield; jangan pernah menghilangkan PE sebagai solusi dengung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: arus loop 0,20 A melalui lintasan 0,10 Ω menghasilkan jatuh tegangan 0,020 V atau 20 mV. Latihan 16.1: Jika arus loop 0,05 A dan resistansi lintasan 0,40 Ω, hitung jatuh tegangannya.</p>
<h4>Batas Cakupan</h4><p>Contoh ini pendekatan resistif; impedansi kabel, frekuensi, dan kopling induktif dapat mengubah hasil nyata. Pengukuran dan perubahan instalasi dilakukan personel kompeten.</p>
<h4>Keterkaitan</h4><p>Periksa bersama pemisahan PE dan referensi sinyal pada subbab D serta diagnosis port PLC pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Melepas PE, menghubungkan shield sembarang, atau menganggap semua gangguan sebagai ground loop tanpa mengukur sumbernya.</p>
</details>

<details><summary><h3>B. Perbedaan arus bocor kapasitif normal dan arus gangguan nyata</h3></summary>
<p><strong>Brief:</strong> Memisahkan arus akibat kapasitansi normal dari arus yang menunjukkan kegagalan isolasi.</p>
<h4>Tujuan</h4><p>Menggunakan konteks rangkaian, pengukuran, dan proteksi untuk menilai arus pada PE tanpa menyimpulkan kondisi hanya dari satu angka.</p>
<h4>Poin bahasan</h4><ul>
<li>Kabel panjang dan filter elektronik memiliki kapasitansi terhadap bumi yang dapat menghasilkan arus bocor saat diberi tegangan AC. (Sumber: IEC 60364-1).</li>
<li>Arus gangguan dapat timbul akibat kerusakan isolasi dan harus ditangani oleh tindakan proteksi yang sesuai sistem pembumian. (Sumber: IEC 60364-4-41).</li>
<li>Pemeriksaan instalasi mencakup pengujian yang relevan dan evaluasi hasil terhadap persyaratan instalasi. (Sumber: IEC 60364-6).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Arus kapasitif ideal mendahului tegangan dan bergantung pada frekuensi serta kapasitansi. Arus gangguan adalah arus akibat jalur tak dikehendaki, misalnya isolasi rusak ke bagian konduktif. $I_C$ menyatakan arus kapasitif, $f$ frekuensi, dan $C$ kapasitansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kapasitansi ideal, $I_C=2\pi fCV$. Catat konfigurasi beban, ukur arus dengan metode yang sesuai, dan bandingkan kondisi berbeban serta terisolasi secara aman. Periksa isolasi dan kontinuitas proteksi mengikuti prosedur uji; jangan menonaktifkan RCD untuk menghindari trip.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada 230 V, 50 Hz, dan 4,7 nF, $I_C=2\pi(50)(4{,}7\times10^{-9})(230)\approx0{,}000340$ A atau 0,34 mA. Latihan 16.2: Hitung arus ideal pada 230 V, 50 Hz, dan 10 nF.</p>
<h4>Batas Cakupan</h4><p>Rumus menganggap kapasitor ideal dan sinusoidal; filter, harmonik, serta impedansi sistem membuat pengukuran aktual berbeda. Nilai contoh bukan ambang keselamatan universal.</p>
<h4>Keterkaitan</h4><p>Arus kapasitif dapat berkaitan dengan pemilihan proteksi, arus PE, dan gangguan komunikasi yang dibahas pada subbab A dan E.</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap arus PE sebagai kerusakan, atau sebaliknya menyebut arus gangguan sebagai arus normal tanpa pemeriksaan isolasi.</p>
</details>

<details><summary><h3>C. Dampak harmonik ke-3 terhadap pembebanan konduktor N dan PEN</h3></summary>
<p><strong>Brief:</strong> Menjelaskan penjumlahan harmonik triplen pada netral dan implikasinya bagi konduktor.</p>
<h4>Tujuan</h4><p>Memahami mengapa harmonik ke-3 dari beban satu fasa nonlinier dapat menambah arus netral meskipun arus fundamental seimbang.</p>
<h4>Poin bahasan</h4><ul>
<li>Komponen harmonik kelipatan tiga pada sistem tiga fasa dapat sefasa di netral sehingga tidak saling meniadakan seperti fundamental seimbang. (Sumber: IEC 60364-5-54).</li>
<li>Pembebanan konduktor harus memperhitungkan kondisi operasi dan faktor yang memengaruhi kemampuan hantar arus. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
<li>PEN menggabungkan fungsi proteksi dan netral; integritas dan kontinuitasnya penting bagi keselamatan. (Sumber: IEC 60364-4-41).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Harmonik ke-3 memiliki frekuensi tiga kali frekuensi fundamental. $I_1$ adalah arus fundamental tiap fasa, $I_3$ arus harmonik ke-3 tiap fasa, dan $I_N$ arus netral. PEN adalah konduktor gabungan proteksi dan netral pada bagian sistem yang diizinkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk fundamental seimbang dan harmonik ke-3 identik sefasa, arus harmonik ke-3 (triplen/urutan nol) pada netral menjumlah secara aljabar menjadi $I_{N3}=3I_3$ (sehingga total RMS netral $I_{N,\mathrm{RMS}}=\sqrt{I_{N1}^2+(3I_3)^2+\cdots}$). Jika fundamental juga diperhitungkan, komponen frekuensi berbeda dijumlahkan secara kuadrat: $I_{N,\mathrm{RMS}}=\sqrt{I_{N1}^2+I_{N3}^2+\cdots}$. Ukur spektrum dan arus tiap konduktor.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tiga fasa masing-masing memiliki fundamental 10 A seimbang dan harmonik ke-3 3 A. Arus harmonik netral 9 A; arus netral total ideal $\sqrt{0^2+9^2}=9$ A. Latihan 16.3: Jika harmonik ke-3 tiap fasa 4 A, tentukan komponen arus harmonik netral.</p>
<h4>Batas Cakupan</h4><p>Contoh mengabaikan harmonik lain, ketidakseimbangan, dan impedansi. Penentuan ukuran konduktor memerlukan metode instalasi, temperatur, proteksi, serta aturan yang berlaku.</p>
<h4>Keterkaitan</h4><p>Arus netral dan PEN memengaruhi jatuh tegangan referensi yang dapat mengganggu sinyal pada subbab A dan D.</p>
<h4>Kesalahan umum</h4><p>Menganggap netral selalu membawa arus kecil karena fundamental seimbang, atau menganggap harmonik ke-3 saling meniadakan.</p>
</details>

<details><summary><h3>D. Strategi pemisahan jalur PE daya dan pembumian sinyal elektronik</h3></summary>
<p><strong>Brief:</strong> Menata bonding dan referensi sinyal agar kompatibel dengan keselamatan serta EMC.</p>
<h4>Tujuan</h4><p>Menentukan pendekatan instalasi yang mengendalikan arus gangguan dan mengurangi kopling derau tanpa menciptakan bagian konduktif berbahaya.</p>
<h4>Poin bahasan</h4><ul>
<li>PE dan bonding merupakan bagian dari perlindungan terhadap kejut listrik dan tidak boleh diputus demi mengatasi gangguan sinyal. (Sumber: IEC 60364-4-41).</li>
<li>Susunan konduktor proteksi dan ikatan equipotensial mengikuti persyaratan sistem instalasi. (Sumber: IEC 60364-5-54).</li>
<li>Pemeriksaan instalasi memastikan kontinuitas dan kondisi proteksi sesuai rancangan. (Sumber: SNI 0225:2020 (PUIL 2020)).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>PE adalah konduktor proteksi; referensi sinyal adalah titik acuan rangkaian elektronik. Shield adalah pelindung kabel dan bukan otomatis pengganti PE. Pemisahan jalur berarti pengaturan rute dan titik koneksi, bukan membuat pembumian proteksi terputus.</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi PE, bonding, shield, dan referensi sinyal; petakan arus gangguan serta jalur baliknya. Rute kabel sinyal terpisah dari kabel daya sejauh rancangan memungkinkan, minimalkan luas loop, dan gunakan terminasi shield sesuai spesifikasi peralatan serta frekuensi gangguan. Verifikasi kontinuitas PE dan fungsi proteksi setelah perubahan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: dua kabel sinyal sejajar sepanjang 20 m dipindahkan ke tray terpisah dari penghantar daya; pengurangan gangguan harus diverifikasi dengan pengukuran sebelum dan sesudah, bukan diasumsikan. Latihan 16.4: Buat daftar tiga pengukuran yang memeriksa hasil pemisahan jalur tanpa melepas PE.</p>
<h4>Batas Cakupan</h4><p>Detail terminasi shield dan bonding bergantung pada perangkat, topologi, frekuensi, serta ketentuan instalasi. Ikuti dokumentasi produsen dan rancangan yang disetujui.</p>
<h4>Keterkaitan</h4><p>Strategi ini menanggapi mekanisme ground loop pada subbab A dan menjadi dasar perbaikan sistem PLC pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Membuat “bumi bersih” yang tidak terikat sesuai rancangan, memakai shield sebagai PE, atau menghilangkan konduktor proteksi.</p>
</details>

<details><summary><h3>E. Studi kasus eliminasi dengung dan kerusakan port komunikasi PLC</h3></summary>
<p><strong>Brief:</strong> Menguraikan diagnosis sistematis dengung analog dan kegagalan komunikasi tanpa mengabaikan keselamatan.</p>
<h4>Tujuan</h4><p>Menyusun langkah pemeriksaan untuk membedakan ground loop, gangguan kopling, kerusakan kabel, dan kegagalan port.</p>
<h4>Poin bahasan</h4><ul>
<li>Keselamatan instalasi dan efektivitas tindakan proteksi harus dipertahankan selama pemeriksaan gangguan. (Sumber: IEC 60364-4-41).</li>
<li>Kontinuitas konduktor proteksi dan inspeksi instalasi merupakan bagian penting dari verifikasi. (Sumber: IEC 60364-6).</li>
<li>Pembumian dan bonding harus sesuai dengan susunan sistem instalasi, bukan diubah secara improvisasi. (Sumber: IEC 60364-5-54).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dengung adalah komponen periodik yang terdengar atau tampak pada sinyal; kerusakan port dapat disebabkan beda potensial, transien, salah kabel, atau kegagalan perangkat. $V_{CM}$ adalah tegangan common-mode terhadap referensi yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat gejala dan kondisi beban, inspeksi konektor serta routing, lalu ukur beda potensial antartitik referensi dengan prosedur aman. Bandingkan sinyal saat kabel dilepas hanya jika diizinkan produsen; uji kabel dan port dengan perangkat terverifikasi. Koreksi bonding, routing, atau antarmuka sesuai desain; dokumentasikan hasil. Jangan menghubungkan shield atau PE secara coba-coba.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: PLC dan instrumen terpisah 20 m; ditemukan beda referensi 0,12 V AC dan dengung pada pembacaan 4–20 mA. Setelah pemeriksaan, rute kabel dipisahkan dan terminasi diperbaiki sesuai manual; keberhasilan harus dikonfirmasi lewat pengukuran ulang dan uji komunikasi. Latihan 16.5: Susun urutan pemeriksaan untuk membedakan masalah kabel dari kerusakan port.</p>
<h4>Batas Cakupan</h4><p>Kasus bersifat ilustratif; beda potensial 0,12 V bukan ambang universal dan tidak membuktikan penyebab kerusakan. Diagnosis aktual memerlukan data perangkat dan pengukuran yang sesuai.</p>
<h4>Keterkaitan</h4><p>Gunakan konsep ground loop subbab A, arus bocor subbab B, dan tata jalur PE serta sinyal subbab D.</p>
<h4>Kesalahan umum</h4><p>Mengganti PLC sebelum menguji kabel, mengisolasi PE untuk menghilangkan dengung, atau menyimpulkan port rusak hanya dari putusnya komunikasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Pengujian, Pengukuran, dan Verifikasi Sistem Pembumian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pemeriksaan, pengukuran, pengujian proteksi, dan pencatatan verifikasi instalasi pembumian oleh personel kompeten.</p>

<details><summary><h3>A. Uji kontinuitas konduktor PE dan ikatan penyama potensial</h3></summary>
  <p><strong>Brief:</strong> Pastikan jalur proteksi dan ikatan penyama potensial tersambung secara elektrik, utuh, dan sesuai rancangan sebelum instalasi dinyatakan aman.</p>
  <h4>Tujuan</h4><p>Uji kontinuitas memastikan konduktor PE, konduktor ikatan utama, serta sambungan terkait menyediakan jalur gangguan yang tidak terputus. Hasil uji mendukung verifikasi proteksi kejut listrik, tetapi bukan pengganti inspeksi visual, uji impedans lingkar, atau pemeriksaan ukuran konduktor.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Identifikasi konduktor dan titik uji berdasarkan gambar, penandaan, serta inspeksi sambungan; pastikan instalasi diisolasi aman sebelum pengukuran. (Sumber: IEC 60364-6).</li>
    <li>Gunakan alat ukur resistans rendah dengan arus uji yang sesuai ketentuan alat dan standar; kompensasikan resistans kabel ukur atau catat metode kompensasinya. (Sumber: IEC 60364-6).</li>
    <li>Bandingkan hasil dengan panjang, luas penampang, bahan, suhu, sambungan, dan rancangan; standar tidak memberi satu batas resistans universal untuk semua jalur. (Sumber: IEC 60364-5-54; SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PE adalah konduktor proteksi; ikatan penyama potensial menghubungkan bagian konduktif untuk membatasi beda potensial berbahaya. Resistans terukur ditulis $R$ dalam $\Omega$. Nilai mencakup konduktor, sambungan, dan kontak probe kecuali pengaruh kabel ukur dikompensasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi sumber dan buktikan bebas tegangan memakai prosedur aman. Periksa sambungan, pilih rentang resistans rendah, hubungkan probe ke ujung jalur yang relevan, lalu ukur dan catat titik, nilai, alat, serta kondisi. Untuk pemeriksaan kewajaran, resistans konduktor seragam dapat diperkirakan dengan $R=\rho L/A$; resistans sambungan menambah nilai hasil. Selidiki pembacaan tidak stabil atau jauh dari perkiraan, bukan sekadar menyatakan lulus berdasarkan angka tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tembaga dengan $\rho=0{,}0175\ \Omega\,\text{mm}^2/\text{m}$, panjang satu arah $20\ \text{m}$, dan luas $2{,}5\ \text{mm}^2$ memiliki perkiraan resistans konduktor $0{,}14\ \Omega$; sambungan dapat menambah nilai. Latihan 17.1: perkirakan resistans konduktor tembaga sepanjang $30\ \text{m}$ dengan luas $4\ \text{mm}^2$ menggunakan nilai $\rho$ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Uji ini tidak membuktikan kapasitas termal saat gangguan, mutu elektrode, atau waktu pemutusan. Jangan memakai pipa atau struktur sebagai jalur uji tanpa memahami ikatan yang terpasang; konfigurasi paralel dapat menghasilkan pembacaan menyesatkan.</p>
  <h4>Keterkaitan</h4><p>Kontinuitas yang baik merupakan prasyarat interpretasi pengukuran $Z_s$ pada subbab B dan pemeriksaan ikatan sistem pembumian menurut IEC 60364-5-54 (lihat Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kompensasi kabel, mengukur melalui jalur paralel, tidak mencatat titik uji, atau menganggap resistans rendah otomatis membuktikan seluruh instalasi aman.</p>
</details>

<details><summary><h3>B. Pengukuran impedans lingkar gangguan (Zs) metode live dan no-trip</h3></summary>
  <p><strong>Brief:</strong> Pengukuran $Z_s$ menilai jalur arus gangguan dari sumber melalui konduktor aktif dan jalur proteksi kembali ke sumber.</p>
  <h4>Tujuan</h4><p>Tujuannya memverifikasi bahwa impedans lingkar gangguan memungkinkan perangkat proteksi memutus suplai dalam waktu yang disyaratkan untuk sistem dan rangkaian terkait. Pengukuran dilakukan personel kompeten dengan alat serta kategori keselamatan yang sesuai; hasil harus ditafsirkan bersama jenis proteksi dan data sistem.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Metode live mengukur lingkar saat bertegangan; pembacaan dapat dipengaruhi tegangan jaringan, impedans sumber, sambungan, dan kondisi beban. (Sumber: IEC 60364-6).</li>
    <li>Mode no-trip mengurangi kemungkinan pemutusan RCD melalui pola uji alat, tetapi tidak menjamin tak ada trip; ikuti petunjuk pabrikan dan praktik kerja aman. (Sumber: IEC 60364-6).</li>
    <li>Evaluasi hasil terhadap waktu pemutusan, kurva perangkat proteksi, dan tegangan sistem; jangan memakai satu nilai maksimum $Z_s$ untuk semua rangkaian. (Sumber: IEC 60364-4-41; SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>$Z_s$ adalah impedans total lingkar gangguan dalam $\Omega$; $U_0$ adalah tegangan nominal terhadap bumi. Arus gangguan prospektif secara pendekatan ialah $I_f=U_0/Z_s$. Arus nyata dapat berbeda akibat variasi tegangan dan impedans selama gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa identitas rangkaian dan kondisi alat, pastikan kontinuitas PE telah diverifikasi, lalu ukur pada titik yang mewakili rangkaian sesuai prosedur kerja. Catat tegangan, nilai $Z_s$, mode uji, alat, dan perangkat proteksi. Bandingkan dengan kriteria pemutusan yang berlaku menggunakan data pabrikan dan standar, dengan memperhitungkan koreksi atau ketidakpastian yang diwajibkan. Jangan membuka bagian bertegangan atau mengukur jika kondisi kerja tidak aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari hasil ukur lapangan $Z_s=0{,}64\ \Omega$ pada $U_0=230\ \text{V}$, perkiraan $I_f=230/0{,}64\approx 359{,}4\ \text{A}$. Angka ini sendiri belum membuktikan waktu pemutusan memenuhi syarat. Latihan 17.2: hitung perkiraan arus gangguan bila $U_0=230\ \text{V}$ dan $Z_s=0{,}92\ \Omega$, lalu sebutkan data tambahan yang diperlukan untuk menilai pemutusan.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran tidak menggantikan pemeriksaan kontinuitas, polaritas, atau pengujian RCD. Mode no-trip bukan alasan untuk mengabaikan risiko kerja live. Pada sistem tertentu, metode dan interpretasi harus disesuaikan dengan topologi pembumian serta proteksi.</p>
  <h4>Keterkaitan</h4><p>Hasil bergantung pada PE dan ikatan yang diuji pada subbab A; pada sistem TT, kondisi elektrode dan perangkat proteksi arus sisa juga penting.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil dengan batas yang tidak sesuai, menganggap mode no-trip selalu aman, mengabaikan RCD yang dapat trip, atau menyimpulkan waktu pemutusan hanya dari arus hitung tanpa kurva perangkat.</p>
</details>

<details><summary><h3>C. Pengukuran resistans elektrode metode fall-of-potential 3-kutub</h3></summary>
  <p><strong>Brief:</strong> Metode tiga-kutub memperkirakan resistans elektrode terhadap bumi dengan elektrode uji bantu untuk arus dan potensial.</p>
  <h4>Tujuan</h4><p>Pengujian menilai resistans elektrode pembumian untuk keperluan verifikasi dan pemeliharaan. Hasil dipengaruhi jenis tanah, kelembapan, geometri elektrode, jarak probe, serta struktur logam tertanam. Nilainya tidak dengan sendirinya menyatakan keselamatan sentuh atau memenuhi semua kebutuhan instalasi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kenali elektrode yang diuji dan jalur paralel; isolasi elektrode hanya jika aman dan diizinkan, sebab pemisahan dapat menghilangkan pembumian protektif. (Sumber: IEC 60364-6).</li>
    <li>Tempatkan elektrode arus bantu dan probe potensial mengikuti geometri serta petunjuk alat; lakukan beberapa pembacaan untuk menilai kestabilan kurva. (Sumber: IEC 60364-6).</li>
    <li>Catat jarak, arah, kondisi tanah, cuaca, konfigurasi, dan gangguan sekitar; pembacaan perlu diulang bila hasil berubah nyata saat posisi probe digeser. (Sumber: SNI 0225:2020; IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Elektrode uji adalah elektrode yang resistansnya hendak ditentukan. Elektrode arus bantu mengalirkan arus uji, sedangkan probe potensial mengukur beda potensial. Resistans dihitung dari rasio tegangan dan arus uji, $R=V/I$, dalam $\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti manual alat, pilih area dengan ruang memadai, dan pasang dua elektrode bantu segaris sesuai konfigurasi pengujian. Hubungkan terminal alat, lakukan pengukuran, lalu pindahkan probe potensial pada beberapa posisi. Daerah pembacaan relatif datar mendukung kestabilan hasil; bila tidak ada plateau, tambah jarak atau ubah arah, kemudian ulangi. Laporkan metode dan konfigurasi, bukan hanya angka akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alat mengukur $V=2{,}4\ \text{V}$ dan arus uji $I=0{,}020\ \text{A}$, sehingga $R=2{,}4/0{,}020=120\ \Omega$. Nilai itu perlu ditinjau terhadap rancangan dan metode, bukan dianggap otomatis lulus atau gagal. Latihan 17.3: hitung resistans bila $V=1{,}8\ \text{V}$ dan $I=0{,}015\ \text{A}$.</p>
  <h4>Batas Cakupan</h4><p>Jangan gunakan angka acuan tunggal tanpa konteks sistem. Tanah berbatu, ruang terbatas, jaringan pipa, kabel, dan elektrode paralel dapat mengganggu hasil. Metode ini bukan pengukuran tegangan sentuh atau langkah.</p>
  <h4>Keterkaitan</h4><p>Resistans elektrode berperan dalam sistem TT dan evaluasi sistem pembumian, tetapi koordinasi proteksi arus sisa serta kondisi konduktor tetap harus diverifikasi.</p>
  <h4>Kesalahan umum</h4><p>Probe terlalu dekat, mengabaikan jalur paralel, hanya mengambil satu posisi potensial, tidak mencatat kondisi tanah, dan memutus elektrode saat masih berfungsi tanpa tindakan pengamanan.</p>
</details>

<details><summary><h3>D. Uji waktu trip dan arus trip GPAS (RCD) pada 0,5×, 1×, dan 5× IΔn</h3></summary>
  <p><strong>Brief:</strong> Pengujian memeriksa respons GPAS terhadap arus uji residual terpilih serta memastikan hasil ditafsirkan sesuai tipe dan spesifikasi perangkat.</p>
  <h4>Tujuan</h4><p>Uji membantu memastikan GPAS merespons arus residual dengan benar dan memutus suplai sebagaimana dirancang. Pengujian tidak menggantikan tombol uji pabrikan, pemeriksaan sambungan, atau verifikasi waktu pemutusan rangkaian secara keseluruhan. Pelaksanaan berisiko karena suplai bertegangan dan trip dapat memutus beban.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada uji $0{,}5\times I_{\Delta n}$, perangkat yang memenuhi karakteristik umum tidak seharusnya trip; hasil abnormal perlu diselidiki, bukan diabaikan. (Sumber: IEC 60364-6).</li>
    <li>Uji $1\times$ dan $5\times I_{\Delta n}$ menilai waktu respons pada arus uji; batas waktu bergantung tipe GPAS, konstruksi, dan ketentuan produk yang berlaku. (Sumber: IEC 60364-4-41; SNI 0225:2020).</li>
    <li>Pilih bentuk gelombang dan tipe uji yang cocok dengan GPAS, ikuti instruksi alat, serta amankan beban penting sebelum pengujian. (Sumber: IEC 60364-6; IEC 60364-7-710).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>GPAS atau RCD membandingkan arus pada penghantar aktif; $I_{\Delta n}$ ialah arus residual nominal perangkat. $0{,}5\times$, $1\times$, dan $5\times$ menunjukkan kelipatan arus nominal untuk uji, bukan jaminan nilai arus trip aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tipe, nilai nominal, dan sirkuit; gunakan penguji RCD yang sesuai dan sambungkan pada titik uji menurut manual. Lakukan uji tanpa trip, lalu uji waktu pada kelipatan yang disyaratkan, termasuk polaritas atau sudut fasa bila prosedur alat meminta. Catat arus, waktu, tegangan, konfigurasi, dan trip tak terduga. Bandingkan hasil hanya dengan kriteria yang berlaku bagi perangkat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk GPAS dengan $I_{\Delta n}=30\ \text{mA}$, arus uji berturut-turut ialah $15\ \text{mA}$, $30\ \text{mA}$, dan $150\ \text{mA}$. Angka itu arus uji, bukan hasil waktu trip. Latihan 17.4: tentukan tiga arus uji untuk GPAS $100\ \text{mA}$.</p>
  <h4>Batas Cakupan</h4><p>Jangan menerapkan satu batas waktu universal: perangkat selektif, tipe khusus, dan aplikasi khusus dapat memiliki karakteristik berbeda. Uji ini tidak membuktikan kualitas elektrode atau kontinuitas PE.</p>
  <h4>Keterkaitan</h4><p>GPAS berperan penting pada proteksi gangguan bumi dan sistem TT; hasilnya harus ditautkan dengan $Z_s$, elektrode, serta kebutuhan instalasi khusus.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tipe RCD, memakai bentuk gelombang uji keliru, menyamakan arus nominal dengan arus trip terukur, atau melakukan uji tanpa memperhitungkan putusnya suplai.</p>
</details>

<details><summary><h3>E. Pengujian perangkat IMD dan alarm gangguan pertama pada sistem IT</h3></summary>
  <p><strong>Brief:</strong> Verifikasi IMD memastikan penurunan resistans isolasi terhadap bumi terdeteksi dan alarm gangguan pertama disampaikan dengan benar.</p>
  <h4>Tujuan</h4><p>Sistem IT menggunakan sumber yang terisolasi dari bumi atau terhubung ke bumi melalui impedans, dengan pemantauan isolasi. IMD memberi peringatan saat kondisi isolasi memburuk. Pengujian membuktikan fungsi pemantauan dan alarm, bukan bahwa seluruh instalasi bebas cacat atau gangguan berbahaya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Periksa pemasangan, setelan alarm, suplai IMD, indikator, keluaran jarak jauh, dan keterhubungan alarm ke lokasi yang ditentukan. (Sumber: IEC 60364-6).</li>
    <li>Simulasikan kondisi uji memakai fungsi internal atau perangkat yang ditentukan pabrikan; jangan membuat gangguan bumi nyata secara sembarang. (Sumber: IEC 60364-4-41; IEC 60364-7-710).</li>
    <li>Verifikasi alarm dapat dilihat atau didengar, tercatat, dan direspons; pada lokasi medis ikuti persyaratan sistem IT medis dan prosedur setempat. (Sumber: IEC 60364-7-710; SNI 0225:2020).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IMD adalah perangkat pemantau resistans isolasi terhadap bumi pada sistem IT. Resistans isolasi ditulis $R_{\text{iso}}$; ambang alarm merupakan setelan sesuai desain dan perangkat. Gangguan pertama ialah hubungan isolasi pertama dari bagian aktif ke bumi, bukan izin untuk mengabaikan gangguan lanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa identitas sistem, manual, setelan, serta jalur alarm. Aktifkan uji fungsi IMD sesuai prosedur pabrikan, lalu amati alarm lokal dan jarak jauh, penunjuk nilai, kontak keluaran, serta pencatatan. Pastikan alarm dapat diakui tanpa menghapus kondisi gangguan yang belum diperbaiki. Catat setelan, hasil, waktu respons yang diamati, dan tindakan korektif. Uji injeksi hanya dilakukan dengan perangkat dan metode yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IMD memiliki setelan alarm $50\ \text{k}\Omega$; fungsi uji pabrikan memicu alarm dan indikator menunjukkan keadaan uji. Catat bahwa ini membuktikan fungsi alarm, bukan hasil pengukuran tahanan instalasi aktual. Latihan 17.5: susun tiga unsur yang harus dicatat ketika alarm lokal berfungsi tetapi alarm jarak jauh tidak.</p>
  <h4>Batas Cakupan</h4><p>Ambang dan urutan respons bergantung rancangan serta aplikasi; jangan mengubah setelan tanpa persetujuan desain. Uji fungsi tidak menggantikan pencarian dan perbaikan gangguan isolasi sesungguhnya.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari pembumian TN atau TT, sistem IT mengandalkan pemantauan isolasi untuk mengenali gangguan pertama. Hasil dan tindak lanjut dicatat dalam verifikasi awal.</p>
  <h4>Kesalahan umum</h4><p>Menguji dengan membuat hubung bumi langsung, mematikan alarm tanpa investigasi, menganggap gangguan pertama bebas risiko, atau tidak menguji jalur alarm jarak jauh.</p>
</details>

<details><summary><h3>F. Pencatatan berita acara verifikasi awal sesuai IEC 60364-6</h3></summary>
  <p><strong>Brief:</strong> Berita acara menyatukan inspeksi dan hasil pengujian menjadi rekaman yang dapat ditelusuri serta dinilai sebelum instalasi digunakan.</p>
  <h4>Tujuan</h4><p>Dokumentasi verifikasi awal menunjukkan lingkup pemeriksaan, hasil, penyimpangan, dan keputusan tindak lanjut. Catatan yang jelas memungkinkan pemilik dan pemeriksa memahami kondisi saat diuji, mengulang pengukuran, serta membedakan temuan yang sudah ditutup dari yang masih terbuka.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Identifikasi lokasi, pemilik, sistem pembumian, gambar rujukan, batas lingkup, tanggal, pemeriksa, dan status instalasi saat verifikasi. (Sumber: IEC 60364-6).</li>
    <li>Catat alat, identitas atau nomor seri, status kalibrasi, metode, titik uji, kondisi, hasil, kriteria, serta kesimpulan tiap pemeriksaan. (Sumber: IEC 60364-6; SNI 0225:2020).</li>
    <li>Daftarkan ketidaksesuaian, risiko, tindakan korektif, penanggung jawab, dan bukti uji ulang; jangan menyatakan lulus jika temuan penting belum ditutup. (Sumber: IEC 60364-1; IEC 60364-6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi awal mencakup inspeksi dan pengujian untuk memeriksa kesesuaian instalasi sebelum layanan normal. Berita acara adalah rekaman terstruktur, bukan sekadar lembar angka. Notasi dan satuan harus konsisten, misalnya $\Omega$, $\text{V}$, $\text{A}$, dan $\text{ms}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan lingkup dan kriteria sebelum pengukuran. Catat setiap rangkaian secara terpisah, termasuk hasil kontinuitas PE, pengukuran relevan, uji GPAS atau IMD bila terpasang, serta keterbatasan metode. Tautkan hasil dengan alat dan titik uji. Tandai lulus, gagal, atau tidak berlaku beserta alasannya; dokumentasikan perbaikan dan hasil pengujian ulang. Simpan laporan sesuai aturan proyek dan persyaratan setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: catatan uji mencantumkan GPAS $30\ \text{mA}$, arus uji $150\ \text{mA}$, waktu terukur $28\ \text{ms}$, nomor alat, tanggal, titik, dan kriteria perangkat. Nilai waktu saja belum cukup untuk menyimpulkan lulus. Latihan 17.6: buat daftar empat data tambahan agar catatan uji tersebut dapat ditelusuri.</p>
  <h4>Batas Cakupan</h4><p>Format formulir dan persyaratan administrasi dapat berbeda menurut yurisdiksi dan pemilik. Berita acara tidak menggantikan gambar akhir, dokumen pabrikan, persetujuan yang diwajibkan, atau pemeliharaan berkala.</p>
  <h4>Keterkaitan</h4><p>Subbab A sampai E menyediakan hasil yang dirangkum di sini. Data konfigurasi dan deviasi juga membantu perencanaan inspeksi berkala dan penelusuran perubahan instalasi.</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka tanpa satuan atau titik uji, tidak menyebut alat dan metode, memakai kriteria tak relevan, menghapus hasil gagal setelah perbaikan, atau menandatangani kesimpulan tanpa bukti.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Pemilihan Sistem dan Audit Konversi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan skema pembumian, audit konversi, evaluasi gangguan, kepatuhan, dan keputusan awal untuk berbagai bangunan.</p>

<details><summary><h3>A. Pemilihan TN-S vs TT pada kompleks industri manufaktur 2 MVA</h3></summary>
  <p><strong>Brief:</strong> Perbandingan awal berfokus pada jalur arus gangguan, pemutusan otomatis, keselamatan, dan kemampuan pemeliharaan; keputusan akhir memerlukan data utilitas serta verifikasi lapangan.</p>
  <h4>Tujuan</h4><p>Menentukan kriteria untuk memilih TN-S atau TT pada instalasi dengan beban besar, banyak mesin, dan kebutuhan kontinuitas operasi. Kapasitas 2 MVA sendiri tidak cukup untuk menentukan sistem.</p>
  <h4>Poin bahasan</h4><ul>
    <li>TN-S memakai konduktor proteksi PE terpisah dari netral N sepanjang instalasi pelanggan; pastikan susunan sumber dan penghantar proteksi dapat dipertahankan. (Sumber: IEC 60364-1, IEC 60364-5-54).</li>
    <li>TT memakai elektroda bumi instalasi dan memerlukan koordinasi proteksi arus sisa; ukur tahanan elektroda serta uji waktu pemutusan perangkat. (Sumber: IEC 60364-4-41, IEC 60364-6).</li>
    <li>Evaluasi tegangan sentuh, arus gangguan, selektivitas proteksi, dan potensi beda potensial antarbagian logam; kaji juga pembumian gardu. (Sumber: IEEE Std 80-2013, IEC 60364-5-54).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U<sub>0</sub> adalah tegangan nominal terhadap bumi; Z<sub>s</sub> impedansi lingkar gangguan; I<sub>a</sub> arus yang menjamin pemutusan dalam waktu yang disyaratkan; R<sub>A</sub> tahanan elektroda dan penghantar proteksi yang relevan pada TT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem tiga fase, arus nominal sisi 400 V diperkirakan I = S/(√3 U) = 2.000.000/(√3 × 400) ≈ 2.887 A. Nilai ini bukan arus gangguan. Kumpulkan data trafo, impedansi sumber, kabel, dan proteksi; hitung Z<sub>s</sub>, lalu verifikasi bahwa U<sub>0</sub>/Z<sub>s</sub> memenuhi syarat pemutusan. Pada TT, periksa syarat R<sub>A</sub> I<sub>Δn</sub> ≤ U<sub>L</sub> dan persyaratan waktu pemutusan yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila U<sub>0</sub> = 230 V dan Z<sub>s</sub> terukur 0,08 Ω, arus gangguan prospektif sederhana adalah 230/0,08 = 2.875 A; verifikasi alat proteksi, toleransi ukur, serta kondisi terburuk sebelum menyimpulkan. Latihan 18.1: bandingkan TN-S dan TT untuk mesin dengan arus bocor normal tinggi serta jelaskan data tambahan yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Angka contoh bukan desain, bukan nilai setelan proteksi, dan tidak menggantikan studi hubung singkat, koordinasi, atau kajian pembumian gardu.</p>
  <h4>Keterkaitan</h4><p>Gunakan hasil pengukuran Subbab C dan pemeriksaan regulasi Subbab D; pertimbangkan pula beban khusus serta kebutuhan kontinuitas.</p>
  <h4>Kesalahan umum</h4><p>Memilih TN-S hanya karena trafo berada di lokasi, menganggap kapasitas MVA menentukan skema, atau memakai tahanan elektroda saja sebagai bukti keselamatan.</p>
</details>

<details><summary><h3>B. Audit konversi sistem lama TN-C ke TN-C-S pada gedung sekolah</h3></summary>
  <p><strong>Brief:</strong> Konversi wajib didahului identifikasi penghantar, inspeksi kondisi, dan pengujian; pemisahan PEN tidak boleh dilakukan berdasarkan asumsi atau warna kabel semata.</p>
  <h4>Tujuan</h4><p>Menyusun audit keselamatan bagi gedung sekolah yang akan mengubah bagian instalasi TN-C menjadi TN-C-S. Fokusnya ialah memastikan titik pemisahan PEN yang sah, kontinuitas proteksi, dan tidak adanya penyambungan ulang N-PE di sisi hilir.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Telusuri asal suplai, jalur PEN, ukuran dan kondisi penghantar, sambungan, serta titik pembumian utama sebelum pekerjaan dimulai. (Sumber: IEC 60364-5-54, IEC 60364-6).</li>
    <li>Setelah titik pemisahan, N dan PE harus memiliki jalur terpisah; periksa papan distribusi, sirkuit akhir, dan ikatan ke bagian konduktif asing. (Sumber: IEC 60364-1, SNI 0225:2020 (PUIL 2020)).</li>
    <li>Uji kontinuitas PE, tahanan isolasi, polaritas, impedansi lingkar gangguan, dan fungsi proteksi sebelum instalasi dinyatakan layak. (Sumber: IEC 60364-6, SNI 0225:2011 (PUIL 2011 + Amd 1:2013)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PEN menggabungkan fungsi netral dan proteksi pada bagian TN-C. TN-C-S menggunakan PEN pada bagian suplai yang diizinkan, lalu memisahkannya menjadi N dan PE pada titik yang dirancang. Papan hilir berarti papan setelah titik pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit dokumen dan inspeksi visual; identifikasi PEN dan titik pemisahan; verifikasi ukuran, perlindungan mekanis, sambungan, serta elektroda dan ikatan utama sesuai persyaratan yang berlaku. Setelah isolasi aman, lakukan pengujian menurut prosedur standar. Jangan memutus PEN saat bertegangan. Catat hasil, kekurangan, tindakan korektif, dan uji ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran kontinuitas PE pada jalur 35 m menunjukkan 0,42 Ω. Nilai tersebut harus dinilai terhadap desain, sambungan, alat ukur, dan syarat pemutusan; angka tunggal tidak membuktikan kelayakan. Latihan 18.2: buat daftar pemeriksaan untuk menemukan sambungan N-PE yang keliru pada papan hilir sekolah.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan ukuran PEN, konfigurasi titik pemisahan, dan pekerjaan pada instalasi hidup harus ditentukan dari standar yang berlaku, data suplai, serta kompetensi personel.</p>
  <h4>Keterkaitan</h4><p>Temuan audit dapat mengubah pilihan sistem pada Subbab A dan perlu ditinjau terhadap ketentuan Indonesia pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan N dan PE kembali di papan hilir, menganggap elektroda lokal menggantikan PEN, atau menutup pekerjaan tanpa pengujian dan dokumentasi.</p>
</details>

<details><summary><h3>C. Evaluasi perbaikan Zs tinggi pada ujung sirkuit penerangan luar</h3></summary>
  <p><strong>Brief:</strong> Nilai Z<sub>s</sub> yang tinggi dapat mengurangi arus gangguan dan menghambat pemutusan otomatis; diagnosis harus membedakan masalah kabel, sambungan, sumber, dan proteksi.</p>
  <h4>Tujuan</h4><p>Menetapkan langkah evaluasi aman untuk sirkuit penerangan luar yang memiliki impedansi lingkar gangguan bumi tinggi. Perbaikan dipilih setelah pengukuran ulang dan pembuktian koordinasi proteksi, bukan dengan mengganti pemutus secara coba-coba.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Ukur Z<sub>s</sub> dengan alat dan metode sesuai prosedur, catat titik ukur, kondisi suplai, serta ketidakpastian yang relevan. (Sumber: IEC 60364-6).</li>
    <li>Periksa panjang dan penampang kabel, sambungan, korosi, kontinuitas PE, serta kesesuaian alat proteksi terhadap waktu pemutusan. (Sumber: IEC 60364-4-41, IEC 60364-5-54).</li>
    <li>Untuk bagian luar, perhatikan kondisi lingkungan, kerusakan mekanis, dan perlindungan tambahan yang diwajibkan bagi lokasi terkait. (Sumber: SNI 0225:2020 (PUIL 2020), IEC 60364-4-41).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Z<sub>s</sub> ialah impedansi lingkar gangguan bumi; I<sub>f</sub> arus gangguan perkiraan; U<sub>0</sub> tegangan nominal fase-ke-bumi; I<sub>a</sub> arus yang mengoperasikan proteksi dalam waktu yang ditentukan. Hubungan pendekatan I<sub>f</sub> = U<sub>0</sub>/Z<sub>s</sub> tidak mencakup semua variasi kondisi jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan Z<sub>s</sub> terukur dengan batas hasil karakteristik proteksi dan waktu pemutusan yang berlaku. Telusuri sirkuit dari sumber ke ujung, lalu perbaiki sambungan atau penghantar yang cacat, atau rancang ulang kabel/proteksi. Uji kembali kontinuitas PE, Z<sub>s</sub>, polaritas, dan operasi perangkat. RCD dapat menjadi bagian rancangan bila sesuai; bukan pengganti PE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada U<sub>0</sub> = 230 V dan Z<sub>s</sub> = 1,8 Ω, I<sub>f</sub> pendekatan = 127,8 A. Jika Z<sub>s</sub> turun menjadi 1,2 Ω, I<sub>f</sub> = 191,7 A. Keduanya tetap harus dibandingkan dengan kurva dan waktu proteksi aktual. Latihan 18.3: tentukan urutan pemeriksaan bila hasil di ujung sirkuit lebih tinggi daripada nilai desain.</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak menetapkan jenis atau rating pemutus. Pengukuran dan perubahan instalasi dilakukan personel kompeten dengan prosedur keselamatan.</p>
  <h4>Keterkaitan</h4><p>Metode pengujian mendukung audit Subbab B; pemilihan sistem dan perangkat proteksi berkaitan dengan Subbab A serta Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus hasil pembagian sebagai hasil uji proteksi, memperbesar rating pemutus tanpa verifikasi kabel, atau memasang RCD tanpa memastikan kontinuitas PE.</p>
</details>

<details><summary><h3>D. Kepatuhan regulasi pembumian Indonesia (PUIL 2011/2020 &amp; Permenaker 12/2015)</h3></summary>
  <p><strong>Brief:</strong> Kepatuhan perlu ditentukan dari edisi standar yang diwajibkan untuk proyek, ketentuan keselamatan kerja, dan status perubahan regulasi; jangan menyamakan rujukan teknis dengan penetapan hukum.</p>
  <h4>Tujuan</h4><p>Menyusun cara menelusuri kewajiban pembumian dan verifikasi instalasi di Indonesia tanpa menganggap satu edisi berlaku otomatis bagi semua proyek. Catat dasar desain, aturan kontrak, dan persyaratan otoritas yang relevan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gunakan PUIL yang ditetapkan atau dirujuk untuk proyek, termasuk identitas edisi dan amendemen; bandingkan persyaratan sebelum menerapkan desain lama. (Sumber: SNI 0225:2011 (PUIL 2011 + Amd 1:2013), SNI 0225:2020 (PUIL 2020)).</li>
    <li>Permenaker mengatur keselamatan dan kesehatan kerja pada pekerjaan terkait listrik; telaah naskah beserta perubahan yang berlaku dan kewajiban pemberi kerja. (Sumber: Permenaker RI No. 12 Tahun 2015 jo. No. 33 Tahun 2015).</li>
    <li>Dokumentasikan inspeksi, pengujian, hasil ukur, ketidaksesuaian, dan tindak lanjut agar kesesuaian teknis dapat ditelusuri. (Sumber: IEC 60364-6, SNI 0225:2020 (PUIL 2020)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PUIL adalah Persyaratan Umum Instalasi Listrik dalam seri SNI 0225. Verifikasi mencakup pemeriksaan dan pengujian sesuai ruang lingkup instalasi. Kepatuhan berarti memenuhi persyaratan yang berlaku, bukan sekadar mencantumkan nomor standar pada laporan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan yurisdiksi, tanggal desain, dan dasar hukum/kontrak; periksa status edisi serta amendemen melalui sumber resmi; petakan pasal relevan untuk pembumian, pemutusan otomatis, dan verifikasi; lakukan inspeksi dan pengujian; dokumentasikan penyimpangan dan persetujuan. Untuk perbedaan edisi, minta keputusan pihak berwenang atau penanggung jawab desain—jangan menggabungkan persyaratan secara selektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan proyek menyebut “PUIL” tanpa tahun. Auditor meminta identitas SNI, amendemen, dasar pemilihan edisi, dan bukti pengujian; tanpa itu, kesesuaian belum dapat ditelusuri. Latihan 18.4: susun daftar dokumen yang diperlukan untuk menilai perubahan instalasi sekolah.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan ini bukan pendapat hukum dan tidak menyatakan status berlaku terbaru. Periksa naskah resmi, perubahan, dan ketentuan otoritas sebelum menetapkan kewajiban proyek.</p>
  <h4>Keterkaitan</h4><p>Persyaratan verifikasi membantu audit TN-C-S pada Subbab B dan pengujian Z<sub>s</sub> pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nomor standar tanpa edisi, menganggap IEC otomatis menggantikan SNI atau peraturan, serta menganggap hasil ukur saja membuktikan seluruh aspek kepatuhan.</p>
</details>

<details><summary><h3>E. Matriks keputusan pemilihan sistem TN, TT, atau IT per jenis bangunan</h3></summary>
  <p><strong>Brief:</strong> Matriks berikut menyaring faktor awal, bukan menetapkan sistem secara otomatis; desain tetap memerlukan kajian suplai, proteksi, kondisi lokasi, dan aturan khusus.</p>
  <h4>Tujuan</h4><p>Membantu perancang membandingkan TN, TT, dan IT untuk kategori bangunan yang lazim. Pilihan perlu mengakomodasi karakter suplai, kontinuitas, pengawasan gangguan pertama, serta kompetensi pemeliharaan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>TN dapat dipertimbangkan bila jalur PE dan kondisi suplai mendukung pemutusan otomatis yang terverifikasi; hitung impedansi lingkar gangguan. (Sumber: IEC 60364-1, IEC 60364-4-41).</li>
    <li>TT dapat dipertimbangkan bila pembumian suplai tidak tersedia sebagai jalur proteksi pelanggan; koordinasikan elektroda, RCD, dan pemutusan. (Sumber: IEC 60364-4-41, IEC 60364-5-54).</li>
    <li>Lokasi medis dan pengisian EV memiliki ketentuan khusus; nilai kebutuhan IT medis dan proteksi EV menurut fungsi serta konfigurasi peralatan. (Sumber: IEC 60364-7-710, IEC 60364-7-722).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TN menghubungkan bagian konduktif terbuka ke titik sumber yang dibumikan melalui penghantar proteksi; TT memakai elektroda instalasi terpisah; IT mengisolasi bagian aktif dari bumi atau menghubungkannya melalui impedansi. Matriks adalah alat skrining, bukan tabel kewajiban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap opsi, nilai: ketersediaan jalur proteksi, hasil Z<sub>s</sub> atau R<sub>A</sub>, waktu pemutusan, arus bocor, kontinuitas layanan, pengawasan, dan pemeliharaan. Rumah tinggal atau kantor: TN/TT bergantung suplai dan desain; pabrik: TN-S atau TT setelah studi; fasilitas medis: evaluasi ruang medis dan sistem IT bila diwajibkan; stasiun EV: ikuti konfigurasi EVSE dan proteksinya. Konfirmasi tiap keputusan dengan standar khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang medis dengan peralatan kritis tidak otomatis memakai IT di seluruh gedung; sistem IT medis diterapkan pada lokasi dan sirkuit yang ditentukan standar, dengan pemantauan isolasi. Latihan 18.5: bandingkan pilihan awal untuk bengkel, sekolah, ruang medis, dan area pengisian EV serta sebutkan data yang masih dibutuhkan.</p>
  <h4>Batas Cakupan</h4><p>Kategori bangunan tidak cukup untuk menentukan skema. Persyaratan lokal, sistem utilitas, bahaya lokasi, dan edisi standar harus diperiksa oleh perancang kompeten.</p>
  <h4>Keterkaitan</h4><p>Gunakan studi industri Subbab A, audit konversi Subbab B, evaluasi gangguan Subbab C, dan pemeriksaan regulasi Subbab D sebagai masukan keputusan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap IT selalu paling aman, memilih TT hanya berdasarkan nilai tahanan elektroda, atau menerapkan satu skema seragam tanpa kajian beban dan kondisi operasi.</p>
</details>
</details>
