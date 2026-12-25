<h1>Dari Serbuk ke Padatan: Pengantar Metalurgi Serbuk</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> Mengapa membuat komponen dari serbuk: keterbatasan mencairkan (tungsten), komposisi presisi, porositas terkendali; alur proses: serbuk &rarr; pemadatan &rarr; sintering &rarr; finishing; produk tipikal (bantalan sinter, filter, kontak listrik, roda gigi PM); perbandingan biaya dengan pengecoran dan tempa; batasan proses (luas, toleransi, kerapatan). TIDAK membahas produksi dan karakterisasi aliran serbuk secara rinci (milik Buku 37), TIDAK membahas metode pemadatan dan sintering secara mendalam (milik Buku 38), dan TIDAK membahas MIM (milik Buku 39).</p>

<p><strong>Sumber Rujukan Utama:</strong></p>
<ul>
  <li>Samal, P., &amp; Newkirk, J. (Eds.). (2015). <em>ASM Handbook, Volume 7: Powder Metallurgy</em>. ASM International. ISBN 978-1-62708-087-3 / 978-1-62708-175-7. DOI: https://doi.org/10.31399/asm.hb.v07.9781627081757</li>
  <li>German, R. M. (1994). <em>Powder Metallurgy Science</em> (ed. 2). Metal Powder Industries Federation (MPIF). ISBN 978-1-878954-42-8.</li>
  <li>Metal Powder Industries Federation (MPIF). (2024). <em>MPIF Standard 35: Materials Standards for PM Structural Parts</em> (2024 Edition). https://www.mpif.org/Resources/Standards.aspx</li>
  <li>PickPM / MPIF Design Center. (2024). <em>Engineering Properties of PM Materials</em>. https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx</li>
</ul>

<details>
<summary><h2>Bab 1: Mengapa Memilih Jalur Metalurgi Serbuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan rasional termodinamika, metalurgi, dan manufaktur yang membuat pemrosesan wujud padat dari serbuk lebih unggul daripada jalur lebur pada kasus tertentu.</p>
  <details>
  <summary><h3>A. Keterbatasan jalur lebur pada logam bertitik lebur sangat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kendala refraktori tungsten, molibdenum, dan tantalum ketika diproses melalui peleburan konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis alasan fisik mengapa logam refraktori sulit dicairkan dan dicetak tanpa kontaminasi wadah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan titik lebur tungsten (3422 °C) dan molibdenum (2623 °C) terhadap batas bahan refraktori tungku.</li>
    <li>Risiko reaksi kimia logam cair bersuhu ekstrem dengan krusibel oksida.</li>
    <li>Penghematan energi termal saat konsolidasi berlangsung di bawah titik lebur (0,7–0,9 Tm).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Titik lebur absolut Tm [K]; suhu sintering Ts [K]; rasio suhu homolog Ts/Tm [-]; densitas teoretis ρt [g/cm³].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan energi peleburan terhadap suhu homolog sintering: hitung rasio Ts/Tm = Ts / Tm dalam kelvin. Untuk tungsten (Tm = 3695 K), sintering solid-state pada Ts = 2600 K memberi Ts/Tm ≈ 0,70 tanpa fasa cair.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filamen tungsten berdensitas 19,25 g/cm³ tidak dicetak dari lelehan baja tungku biasa melainkan dikonsolidasi dari serbuk. Latihan: hitung suhu homolog dalam K untuk molibdenum (Tm = 2896 K) bila disinter pada 2073 K; identifikasi rentang operasional solid-state. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas justifikasi fisik dan termal; mekanisme difusi atomik selama sintering dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Membuka kerangka alasan pemilihan PM dan menjadi pijakan langsung bagi subbab B mengenai paduan tak larut.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu sintering dalam derajat Celsius langsung ke rasio homolog tanpa konversi ke kelvin.</p>
  </details>
  <details>
  <summary><h3>B. Komposisi presisi dan sistem paduan tak larut dalam keadaan cair</h3></summary>
  <p><strong>Catatan:</strong> Membahas kemampuan metalurgi serbuk menjaga stoikiometri dan mendispersikan fasa yang tidak bercampur saat meleleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan pencampuran padat dalam mengendalikan komposisi kimia serta distribusi partikel kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah segregasi gravitasi pada pasangan logam-keramik seperti Cu–W atau Ag–WC.</li>
    <li>Ketidaklarutan fasa cair pada sistem Pb–Cu dan Al–Pb untuk bantalan geser.</li>
    <li>Kendali fraksi volume fasa keras tanpa pertumbuhan dendrit besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi massa wi [-]; fraksi volume Vi = (wi/ρi) / Σ(wj/ρj); segregasi makro Δw [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi resep komposisi dari fraksi massa ke fraksi volume menggunakan densitas tiap konstituen. Pastikan total fraksi volume tepat 1,00 sebelum estimasi densitas teoretis campuran ρc = 1 / Σ(wi/ρi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kontak listrik 70%W–30%Cu (massa) dengan ρW = 19,25 g/cm³ dan ρCu = 8,96 g/cm³ memiliki ρc = 14,31 g/cm³ dan fraksi volume W sekitar 52,0%. Latihan: hitung fraksi volume dan ρc untuk komposit 80%W–20%Cu. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip formulasi komposisi; teknik blending dan risiko de-mixing mendalam berada di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rasional termal subbab A dan menopang pembahasan kontak listrik di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika densitas konstituen berdasarkan fraksi massa alih-alih rata-rata harmonik.</p>
  </details>
  <details>
  <summary><h3>C. Porositas terkendali sebagai fitur fungsional rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Membedakan porositas merugikan pada pengecoran dengan porositas terukur yang sengaja dirancang dalam produk PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan fungsi porositas terbuka dan tertutup pada komponen bantalan, filter, serta peredam akustik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan porositas interkoneksi (terbuka) terhadap pori terisolasi (tertutup).</li>
    <li>Hubungan densitas relatif terhadap fraksi porositas total.</li>
    <li>Peran rongga kapiler untuk retensi pelumas dan permeasi fluida.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas curah terukur ρb [g/cm³]; densitas teoretis ρt [g/cm³]; densitas relatif ρr = ρb/ρt; porositas total P = 1 − ρr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan fraksi porositas dari pengukuran massa kering dan volume geometri: P = 1 − (m / (V·ρt)). Gunakan uji perendaman minyak (Arhimedes) guna memisahkan porositas terbuka dari tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan perunggu PM berdensitas curah 6,6 g/cm³ dengan ρt = 8,8 g/cm³ memiliki ρr = 0,75 dan porositas 25%. Latihan: tentukan volume minyak pelumas maksimum yang dapat ditampung bantalan bervolume luar 4,0 cm³ bila seluruh pori saling terhubung. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan aliran Darcy secara penuh; aplikasi filter terperinci dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kuantitatif untuk memahami bantalan sinter (Bab 7) dan spesifikasi sifat mekanik (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh porositas pada komponen PM selalu merupakan cacat yang harus dihilangkan.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi pemanfaatan bahan baku dan konsep near-net-shape</h3></summary>
  <p><strong>Catatan:</strong> Menilai pengurangan kehilangan material akibat pemesinan chip pada produksi massal komponen geometri kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio pemanfaatan bahan baku (<em>buy-to-fly</em> atau <em>material utilization</em>) jalur PM dibanding permesinan dari batang pejal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat utilisasi material PM tipikal di atas 95% dibanding 40–60% pada permesinan penuh.</li>
    <li>Pengurangan operasi sekunder seperti milling alur spline dan lubang pasak.</li>
    <li>Dampak langsung penghematan logam mahal terhadap biaya satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi material ηm = (m_komponen / m_bahan_awal) × 100%; kehilangan scrap Δm = m_bahan_awal − m_komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ηm untuk kedua jalur manufaktur dengan menimbang bahan awal dan komponen jadi. Bandingkan penghematan scrap kumulatif pada produksi tahunan N buah komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi PM bermassa 120 g membutuhkan 124 g serbuk (ηm = 96,8%), sedangkan pembubutan dari barstock 260 g hanya memberi ηm = 46,2%. Latihan: hitung tonase scrap yang dihemat per tahun untuk volume 500.000 unit. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan fokus pada neraca massa; analisis biaya energi dan perkakas dikaji di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keunggulan PM dengan struktur biaya produksi massal pada Bab 10 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan serbuk tipis saat penanganan dan penyesuaian dimensi finishing saat menghitung ηm.</p>
  </details>
  <details>
  <summary><h3>E. Posisi metalurgi serbuk dalam peta proses manufaktur logam</h3></summary>
  <p><strong>Catatan:</strong> Memetakan domain geometris, berat, dan volume produksi tempat PM bersaing dengan pengecoran, tempa, serta permesinan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan teknologi PM pada matriks kapasitas proses dan kematangan industri modern.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang massa komponen PM struktural lazim dari beberapa gram hingga sekitar 5 kg.</li>
    <li>Perbandingan akurasi dimensi awal PM terhadap pengecoran pasir dan die casting.</li>
    <li>Keterkaitan antara volume produksi tahunan dengan amortisasi cetakan baja keras.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Volume produksi tahunan Q [unit/tahun]; toleransi linier ±ΔL [mm]; massa komponen m [g atau kg].</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan kandidat komponen ke dalam empat sumbu evaluasi: massa, kompleksitas profil 2,5D, toleransi kritis, serta volume tahunan Q. Pilih PM bila Q mampu menutup biaya perkakas dan profil dapat dilepas searah sumbu tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tuas kecil baja paduan seberat 35 g dengan profil bertingkat diproduksi 300.000 unit/tahun sangat sesuai untuk PM. Latihan: evaluasi apakah blok mesin silinder 60 kg cocok diproduksi dengan press-and-sinter konvensional; beri alasan teknis. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Peta berfokus pada jalur press-and-sinter; pencetakan 3D logam dan MIM hanya dicatat sebagai konteks batas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup Bab 1 sebelum meninjau sejarah dan perkembangan industri PM di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih PM untuk komponen prototipe tunggal dengan volume di bawah ratusan unit tanpa justifikasi biaya cetakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Evolusi Sejarah dan Ekosistem Industri Metalurgi Serbuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri transisi metalurgi serbuk dari teknik kuno pengolahan platina hingga rantai pasok industri otomotif, elektronik, dan standar internasional modern.</p>
  <details>
  <summary><h3>A. Tonggak awal konsolidasi serbuk pra-peleburan modern</h3></summary>
  <p><strong>Catatan:</strong> Mengulas penggunaan teknik tempa-panas spons besi dan platina sebelum tungku suhu tinggi modern tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keterkaitan kebutuhan teknologi masa lampau dengan keterbatasan tungku terhadap titik lebur logam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemrosesan spons besi kuno di India (Pilar Besi Delhi) dan peradaban awal.</li>
    <li>Metode Wollaston (awal abad ke-19) dalam memadatkan spons platina.</li>
    <li>Pengembangan filamen tungsten lampu pijar oleh Coolidge pada awal abad ke-20.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Spons logam (porous reduced metal cake); reduksi padat (solid-state reduction); filamen kawat tungsten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kronologi empat fase evolusi PM: era reduksi spons, era platina/refraktori, era bantalan perunggu swa-pelumas (1920-an), dan era komponen struktural otomotif massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses Coolidge memadatkan serbuk tungsten lalu menyinter dan menempa bertahap untuk menghasilkan filamen ulet. Latihan: buat tabel perbandingan kendala termal yang dipecahkan oleh metode Wollaston dan Coolidge. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan historis ringkas untuk konteks rekayasa; tidak mengulas arkeologi metalurgi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks empiris atas prinsip termodinamika Bab 1 dan mengarah ke pertumbuhan industri otomotif subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metalurgi serbuk adalah disiplin baru yang sepenuhnya lahir setelah Perang Dunia II.</p>
  </details>
  <details>
  <summary><h3>B. Gelombang industrialisasi bantalan swa-pelumas dan otomotif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pendorong ekonomi yang mengangkat volume konsumsi serbuk besi dan tembaga ke skala ratusan ribu ton per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara standarisasi kendaraan bermotor dan lonjakan permintaan komponen PM presisi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemunculan bantalan perunggu berpori (Oilite) pada tahun 1920–1930-an.</li>
    <li>Adopsi roda gigi pompa oli, hub sinkronisasi, dan connecting rod PM di mobil.</li>
    <li>Dampak transisi kendaraan listrik terhadap portofolio komponen PM struktural.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi serbuk tahunan [ton/tahun]; massa PM rata-rata per kendaraan [kg/kendaraan].</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis laju perubahan portofolio komponen dengan memisahkan bagian mesin pembakaran dalam (ICE) terhadap aktuator, sensor, dan inti magnet lunak kendaraan listrik (EV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu kendaraan ICE tipikal dapat memuat belasan kilogram komponen PM, sedangkan EV mengalihkan fokus ke stator/rotor SMC (<em>soft magnetic composites</em>). Latihan: kelompokkan 6 komponen kendaraan ke kategori berisiko turun atau bertumbuh saat elektrifikasi. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peramalan pasar finansial; fokus pada pergeseran fungsi teknis komponen.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan sejarah industri dengan portofolio produk aktual yang dibahas pada Bab 7–10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan elektrifikasi otomotif langsung mengakhiri seluruh kebutuhan teknologi metalurgi serbuk.</p>
  </details>
  <details>
  <summary><h3>C. Ekosistem rantai pasok global dan peran produsen serbuk</h3></summary>
  <p><strong>Catatan:</strong> Memetakan aktor industri mulai dari penyedia bahan baku serbuk, pembuat mesin press/tungku, hingga manufaktur komponen akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pembagian spesialisasi teknis di antara pemasok serbuk, pembuat perkakas, dan pengguna akhir (OEM).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan fungsi antara produsen serbuk logam dan pabrik pencetak komponen (<em>part makers</em>).</li>
    <li>Peran perusahaan pembuat cetakan karbida dan baja perkakas presisi.</li>
    <li>Integrasi layanan sekunder seperti perlakuan panas, pelapisan, dan impregnasi resin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai nilai hulu-hilir: OEM (<em>Original Equipment Manufacturer</em>); <em>Tier-1/Tier-2 supplier</em>; <em>custom fabricator</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan alur tanggung jawab mutu pada satu komponen struktural mulai dari sertifikat komposisi kimia serbuk (<em>mill certificate</em>), validasi cetakan, proses sintering, hingga inspeksi terima OEM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik komponen sering memesan serbuk pra-campuran (<em>premix</em>) lengkap dengan pelumas internal agar konsistensi densitas hijau terjaga antar-batch. Latihan: gambar bagan tanggung jawab mutu tiga lapis dari pemasok serbuk ke OEM. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Pengantar struktur industri; rincian parameter atomisasi serbuk di pemasok dibahas pada Buku 37.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca memahami standar penerimaan dan sertifikasi bahan di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap pabrik komponen PM memproduksi sendiri serbuk logam dasarnya dari bijih mentah.</p>
  </details>
  <details>
  <summary><h3>D. Lembaga standar internasional: MPIF, ASTM, dan ISO</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dokumen normatif utama yang mengatur penamaan kode material, prosedur pengujian, dan spesifikasi penerimaan PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menavigasi fungsi masing-masing keluarga standar agar insinyur tidak salah memilih rujukan uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran Metal Powder Industries Federation (MPIF) di Amerika Utara dan MPIF Standard 35.</li>
    <li>Standar metode uji komite ASTM B09 (<em>Metal Powders and Metal Powder Products</em>).</li>
    <li>Harmonisasi penomoran dan spesifikasi internasional melalui ISO TC 119.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode penamaan MPIF (misalnya FC-0205, F-0000); nomor seri uji (misalnya MPIF 42, 43, 44, 51).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kode material dan standar uji yang sesuai dengan mengurai awalan huruf paduan, kadar karbon, dan nilai kekuatan luluh minimum pada kode MPIF Standard 35.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kode CT-1000, huruf C dan T menandakan perunggu timah (Cu–10Sn) untuk bantalan swa-pelumas dengan porositas terkendali sekitar 20–25%. Latihan: pasangkan pengujian kekuatan tarik, kekerasan tampak, dan kekerasan mikro dengan nomor seri MPIF yang tepat. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan keluarga standar; tabel mekanik terperinci dikaji di Bab 12 dan pengujian mutu di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan lintas bab bagi penulisan notasi material pada seluruh buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kekerasan tampak (HRF/HRB) pada komponen berpori langsung dengan kekerasan mikro partikel tanpa catatan porositas.</p>
  </details>
  <details>
  <summary><h3>E. Terminologi dasar dan glosarium baku metalurgi serbuk</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan kosakata teknis Indonesia–Inggris yang sering dipakai secara tidak konsisten di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan istilah kunci seperti <em>green compact</em>, <em>springback</em>, dan <em>sintering</em> secara akurat sesuai standar internasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan baku: <em>green strength</em> (kekuatan hijau), <em>springback</em> (pegas balik), <em>apparent density</em> (densitas tampak).</li>
    <li>Pembedaan antara pencampuran mekanis (<em>blending</em>), paduan awal (<em>prealloyed</em>), dan paduan difusi.</li>
    <li>Perbedaan makna antara <em>sizing</em> (penyelarasan dimensi) dan <em>coining</em> (pemadatan ulang permukaan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas hijau ρg [g/cm³]; densitas sinter ρs [g/cm³]; penyusutan linier ΔL/L0 [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lembar kontrol istilah proyek dwibahasa sebelum komunikasi desain dengan pembuat cetakan atau pemasok serbuk guna menghindari salah tafsir toleransi hijau vs sinter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyebutkan "kekuatan tarik komponen" tanpa menjelaskan apakah kondisi <em>green</em> atau <em>sintered</em> dapat menyebabkan kesalahan faktor ratusan kali lipat. Latihan: koreksi lima kalimat laporan teknis yang mencampur istilah <em>blending</em>, <em>alloying</em>, <em>sizing</em>, dan <em>coining</em>. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Membatasi definisi pada level pengantar; protokol laboratorium pengukuran masing-masing besaran di Buku 37 dan 38.</p>
  <h4>Keterkaitan</h4><p>Mengunci presisi bahasa teknis sebelum memasuki diagram alur proses utama di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah "densitas" tanpa kualifikasi apakah itu densitas tampak, ketuk, hijau, sinter, atau teoretis.</p>
  </details>
  <details>
  <summary><h3>F. Peran metalurgi serbuk dalam keberlanjutan dan ekonomi sirkular</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji potensi daur ulang bahan baku serbuk, efisiensi energi spesifik, dan pengurangan limbah manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai jejak karbon dan limbah padat jalur PM dibanding manufaktur berbasis peleburan serta permesinan konvensional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan scrap baja terpilah sebagai bahan baku atomisasi air.</li>
    <li>Konsolidasi energi sintering kontinyu dibanding peleburan berulang di pengecoran.</li>
    <li>Tantangan emisi tungku dari pembakaran pelumas polimer selama tahap <em>delubrication</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Intensitas energi spesifik Es [MJ/kg komponen jadi]; faktor emisi gas buang [kg CO2e/kg].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi spesifik per kilogram komponen jadi (bukan per kilogram bahan mentah cair) dengan membagi total konsumsi energi listrik dan gas oleh massa bersih komponen lolos inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski serbuk logam membutuhkan energi atomisasi, utilisasi >95% membuat energi spesifik per komponen jadi PM sering lebih kompetitif dibanding batang tempa yang kehilangan 50% massa menjadi geram. Latihan: identifikasi dua sumber emisi utama pada tungku <em>delubrication</em> dan cara pengendaliannya. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perhitungan LCA (<em>Life Cycle Assessment</em>) penuh; analisis terfokus pada indikator manufaktur inti.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konteks industri Bab 2 dan terhubung ke perbandingan biaya energi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan konsumsi energi per kilogram serbuk mentah terhadap baja cair tanpa memperhitungkan tingkat kehilangan scrap permesinan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Peta Besar Alur Proses Metalurgi Serbuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pandangan helikopter atas empat tahapan pokok jalur press-and-sinter dari serbuk mentah hingga komponen siap rakit tanpa memasuki detail peralatan Buku 37 dan 38.</p>
  <details>
  <summary><h3>A. Tahap pertama: penyiapan dan pengondisian bahan serbuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran serbuk logam, unsur paduan, dan pelumas sebagai input yang menentukan stabilitas proses lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi teknis tiap komponen campuran serbuk sebelum memasuki rongga cetakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran serbuk dasar (Fe, Cu, Al, W) sebagai matriks struktural utama.</li>
    <li>Penambahan grafit, nikel, atau tembaga untuk kontrol kekuatan dan dimensi sinter.</li>
    <li>Fungsi pelumas internal (seperti zinc stearate atau amide wax) dalam menurunkan gesekan dinding die.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kadar pelumas wp [wt%]; kadar grafit wg [wt%]; distribusi ukuran partikel (PSD) kualitatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kesiapan batch serbuk melalui tiga cek pengantar: kesesuaian label komposisi, tidak adanya gumpalan kelembapan, dan keberadaan sertifikat uji aliran/densitas dari pemasok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan 0,75 wt% pelumas organik membantu pengeluaran komponen hijau dari die tanpa retak gesek. Latihan: jelaskan konsekuensi yang muncul pada dinding die dan tinggi komponen bila pelumas internal tertinggal dalam resep campuran. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas peran sistemik bahan; teknik atomisasi dan karakterisasi reologi aliran adalah ranah Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi tahap pemadatan di subbab B dan kendali mutu masuk di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kadar pelumas berlebihan dengan harapan menaikkan densitas hijau maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Tahap kedua: pengisian die dan pemadatan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konseptual bagaimana serbuk lepas diubah menjadi benda padat bergeometri mendekati akhir (<em>green compact</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan urutan gerak dasar rongga die, pengisian gravitasi, penekanan, serta pengeluaran komponen hijau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus dasar: <em>fill</em> (pengisian), <em>compact</em> (penekanan), <em>eject</em> (pengeluaran).</li>
    <li>Sumber kekuatan hijau dari penguncian mekanis partikel ulet (<em>mechanical interlocking</em>).</li>
    <li>Konsep gradien densitas akibat gesekan antara serbuk dan dinding cetakan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio isi (<em>fill ratio</em>) R = H_isi / H_kompak; tekanan pemadatan nominal Pc [MPa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perkiraan kedalaman pengisian rongga die dari tinggi target komponen: H_isi = R × H_kompak. Nilai R tipikal serbuk besi berkisar 2,0–2,5 tergantung densitas tampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membentuk bushing setinggi 20 mm dengan rasio isi 2,2, rongga die perlu menampung kolom serbuk setinggi 44 mm sebelum ditekan. Latihan: hitung tinggi rongga isi minimum untuk komponen 15 mm dengan R = 2,4. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Membahas konsep dasar; mekanika tekan aksi ganda, cetakan mengapung, dan press isostatik dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menyediakan kondisi awal (<em>green compact</em>) untuk transformasi termal pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira kekuatan komponen hijau cukup tinggi untuk langsung dipasang atau dibebani secara mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Tahap ketiga: pengikatan termal melalui sintering</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transformasi benda hijau rapuh menjadi padatan berikatan metalurgi kuat di bawah titik lebur logam utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan tiga zona fungsi utama di dalam tungku sintering kontinyu pada tingkat pengantar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona <em>delubrication</em> (pembakaran pelumas) pada suhu rendah-menengah (sekitar 400–600 °C).</li>
    <li>Zona sintering suhu tinggi untuk pertumbuhan leher antar-partikel dan difusi.</li>
    <li>Zona pendinginan terkendali di bawah atmosfer pelindung untuk mencegah oksidasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu sintering Ts [°C]; waktu tahan <em>soaking</em> ts [menit]; perubahan dimensi ΔL/L0 [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kesinambungan atmosfer pelindung di ketiga zona agar uap pelumas terbawa keluar sebelum zona panas, dan laju pendinginan sesuai kebutuhan struktur mikro yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja karbon PM lazim disinter sekitar 1120 °C selama 20–30 menit dalam atmosfer nitrogen-hidrogen untuk mencegah dekarburisasi. Latihan: urutkan risiko cacat bila komponen masuk ke zona panas sebelum pelumas tuntas menguap. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan kinetika pertumbuhan leher difusi maupun kontrol dew-point lanjutan (milik Buku 38).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri hijau dengan kebutuhan finishing dimensi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membuka akses udara ke zona pendinginan saat suhu komponen baja masih di atas batas oksidasi.</p>
  </details>
  <details>
  <summary><h3>D. Tahap keempat: operasi finishing dan peningkatan sifat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah sekunder selektif setelah sintering guna memenuhi toleransi ketat, kerapatan, atau ketahanan korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan komponen PM memerlukan <em>sizing</em>, perlakuan panas, impregnasi, atau permesinan ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operasi <em>sizing</em> untuk mengembalikan toleransi dimensi yang bergeser saat sintering.</li>
    <li>Impregnasi resin untuk penyegelan tekanan dan impregnasi oli untuk bantalan.</li>
    <li>Perlakuan panas atau pelapisan permukaan seperti <em>steam treating</em> untuk menutup pori permukaan baja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Toleransi setelah <em>sizing</em> [mm]; peningkatan kekuatan permukaan; kedalaman lapisan oksida/karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan finishing: jika hanya toleransi luar bergeser, pilih <em>sizing</em>; jika butuh kekedapan fluida, pilih impregnasi resin; jika butuh ulir atau lubang melintang, tambahkan permesinan CNC ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bushing perunggu dicelup minyak vakum setelah <em>sizing</em> untuk mencapai retensi pelumas optimal pada pori terbuka. Latihan: pilih dua operasi sekunder paling tepat bagi roda gigi pompa oli yang menuntut toleransi ketat serta ketahanan aus tinggi. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan fungsi setiap finishing; rincian metalurgi perlakuan panas mendalam dibahas pada modul terkait.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur proses utama dan menjadi dasar penghitungan biaya operasi sekunder di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pelapisan listrik konvensional tanpa menutup porositas permukaan terlebih dahulu sehingga memicu korosi internal.</p>
  </details>
  <details>
  <summary><h3>E. Diagram alir terpadu dan titik inspeksi gerbang mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keempat tahap proses menjadi satu peta pengendalian sistem produksi dari penerimaan bahan hingga pengiriman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan gerbang inspeksi kritis agar cacat tidak terlanjutkan ke tahap mahal berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi neraca massa dan kontrol perubahan dimensi di tiap transisi tahap.</li>
    <li>Penempatan cek densitas hijau dan <em>green strength</em> sebelum sintering.</li>
    <li>Pemisahan komponen lolos (<em>conforming</em>) dan karantina non-konformitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat hasil lulus pertama (<em>first-pass yield</em>) FPY [%]; laju scrap kumulatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang diagram alir proses (<em>Process Flow Diagram</em>) dengan minimal empat titik ukur: kimia/aliran serbuk, massa &amp; tinggi hijau, densitas &amp; dimensi sinter, serta inspeksi akhir pasca-finishing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menimbang ulang 100% atau sampling SPC pada massa hijau langsung mendeteksi masalah pengisian die sebelum komponen melewati tungku sintering yang memakan energi besar. Latihan: buat peta 4 titik kontrol beserta parameter yang paling cepat menangkap penyimpangan. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Hanya merancang alur tingkat pengantar; metode statistik SPC lanjutan dikupas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup pandangan helikopter Bab 3 dan mempersiapkan analisis klasifikasi keluarga serbuk di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menunda seluruh inspeksi dimensi dan massa hanya sampai produk keluar dari tahap finishing akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengenalan Keluarga Serbuk Logam dan Material PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan bahan baku utama dalam metalurgi serbuk berdasarkan sifat dasar, ketersediaan, serta kecocokannya terhadap produk struktural dan fungsional.</p>
  <details>
  <summary><h3>A. Serbuk besi dan baja struktural untuk komponen beban</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan peran keluarga serbuk ferrous sebagai tulang punggung volume industri PM struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik umum besi murni, baja karbon campuran, dan baja paduan rendah pada aplikasi struktural.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi berdasarkan metode produksi dasar: serbuk spons reduksi vs atomisasi air.</li>
    <li>Pengaruh unsur paduan utama (C, Cu, Ni, Mo) terhadap stabilitas dimensi dan kekuatan.</li>
    <li>Rentang densitas struktural lazim antara 6,4 hingga 7,2 g/cm³ untuk komponen press-and-sinter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi MPIF baja struktural (F, FC, FN, FL); kadar karbon terkombinasi [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih keluarga baja struktural sesuai beban: gunakan seri F untuk komponen beban rendah/magnetik, FC (Fe–Cu–C) untuk kekuatan sedang dan kestabilan dimensi, serta FN/FL (Fe–Ni–Mo) untuk beban kejut dan kemampuan pengerasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan 2% Cu pada Fe–C mengompensasi penyusutan sintering baja sehingga dimensi akhir mendekati dimensi cetakan. Latihan: identifikasi keluarga kode MPIF yang cocok untuk roda gigi dengan kebutuhan ketahanan lelah lebih tinggi dibanding F-0000. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kurva atomisasi air ataupun diagram fasa Fe–C mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan bahan bagi roda gigi PM (Bab 10) dan tabel perbandingan mekanik (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penambahan tembaga dan karbon dalam serbuk besi selalu menghasilkan penyusutan seperti logam lain.</p>
  </details>
  <details>
  <summary><h3>B. Serbuk tembaga, perunggu, dan kuningan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan konduktivitas termal/listrik serta ketahanan korosi keluarga paduan berbasis tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih paduan tembaga yang tepat untuk bantalan swa-pelumas, komponen listrik, dan perangkat tahan korosi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perunggu timah (Cu–10Sn) sebagai standar utama bantalan berpori.</li>
    <li>Kuningan (Cu–Zn) untuk keuletan tinggi (elongasi 15–25% pada kondisi sinter tertentu).</li>
    <li>Pengendalian atmosfer sintering untuk mencegah penguapan seng pada kuningan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Elongasi putus e [%]; konduktivitas listrik relatif [% IACS]; densitas teoretis paduan Cu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kecocokan paduan Cu terhadap lingkungan kerja: periksa kebutuhan gesek (pilih perunggu), konduktivitas (tembaga murni), atau ketahanan korosi dekoratif/keuletan (kuningan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kuningan PM tertentu dapat mencapai perpanjangan 15–25%, jauh melampaui baja karbon PM standar yang umumnya di bawah 10%. Latihan: jelaskan risiko utama pemanasan berlebih terhadap komposisi kimia serbuk kuningan selama sintering. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat karakteristik aplikasi; kinetika sintering fasa cair Cu–Sn diuraikan di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menopang langsung pembahasan bantalan sinter (Bab 7) dan kontak listrik (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tembaga komersial kotor oksigen tinggi untuk aplikasi kontak listrik tanpa memperhatikan penurunan IACS.</p>
  </details>
  <details>
  <summary><h3>C. Serbuk baja tahan karat (stainless steel) PM</h3></summary>
  <p><strong>Catatan:</strong> Membahas penggunaan paduan austenitik (seri 300) dan feritik (seri 400) untuk komponen tahan korosi serta filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali syarat atmosfer dan batas ketahanan korosi baja tahan karat berpori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan seri 316L untuk ketahanan korosi umum dan seri 434L untuk sifat magnetik/otomotif.</li>
    <li>Sensitivitas baja tahan karat berpori terhadap korosi celah akibat luas permukaan internal.</li>
    <li>Kebutuhan sintering pada atmosfer bersih ber-dew point sangat rendah atau vakum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Seri AISI/MPIF (SS-316L, SS-434L); titik embun atmosfer (<em>dew point</em>) [°C].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah lingkungan korosif aman bagi komponen PM berpori: pada media berklorida tinggi, pastikan densitas cukup tinggi atau gunakan penutupan pori/impregnasi guna menekan korosi celah internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filter gas panas menggunakan baja tahan karat 316L berpori karena mampu mempertahankan stabilitas oksidasi pada suhu menengah. Latihan: bandingkan tantangan ketahanan korosi baja tahan karat PM berpori 20% terhadap baja tahan karat pejal. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi uji korosi elektrokimia mendalam.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan desain filter logam berpori pada Bab 8 dan batas korosi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja tahan karat PM berpori 25% otomatis sama tahan karatnya dengan pelat 316L pejal di air laut.</p>
  </details>
  <details>
  <summary><h3>D. Serbuk aluminium, titanium, dan logam ringan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau peluang pengurangan bobot beserta tantangan lapisan oksida permukaan yang stabil pada logam ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kendala lapisan oksida Al2O3 dan reaktivitas oksigen titanium selama proses press-and-sinter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aplikasi struktural PM aluminium untuk komponen otomotif ringan (mis. tutup camshaft).</li>
    <li>Kestabilan termodinamika lapisan tipis Al2O3 yang menghambat difusi langsung.</li>
    <li>Tingginya afinitas titanium terhadap oksigen dan nitrogen yang menuntut vakum tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Energi bebas pembentukan oksida ΔGf° [kJ/mol]; kadar pengotor oksigen/nitrogen [ppm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa stabilitas oksida permukaan menggunakan konsep diagram Ellingham: karena oksida Al dan Ti jauh lebih stabil daripada oksida Fe/Cu, atmosfer reduksi hidrogen biasa tidak cukup untuk mereduksi oksida Al.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sintering PM aluminium memanfaatkan aditif pembentuk fasa cair terkendali guna memecah film oksida Al2O3 di permukaan partikel. Latihan: jelaskan mengapa tungku atmosfer nitrogen biasa merusak keuletan komponen titanium PM. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Membatasi pada tantangan fisik pengantar; metode PM khusus titanium dan HIP di luar cakupan press-and-sinter dasar.</p>
  <h4>Keterkaitan</h4><p>Memperluas peta keluarga logam ringan sebelum membahas refraktori dan komposit di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyinter serbuk aluminium pada atmosfer dan parameter tungku yang dirancang untuk baja karbon.</p>
  </details>
  <details>
  <summary><h3>E. Logam refraktori dan serbuk keras karbida tersemen</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga material bertitik lebur sangat tinggi dan kekerasan ekstrem yang hampir sepenuhnya bergantung pada jalur PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran fasa pengikat ulet (seperti Co pada WC–Co) dalam menyeimbangkan kekerasan dan ketangguhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tungsten (W) dan molibdenum (Mo) pada komponen elektronik suhu tinggi.</li>
    <li>Struktur komposit WC–Co (<em>cemented carbide</em>) untuk pahat potong dan cetakan PM.</li>
    <li>Variasi ukuran butir karbida serta fraksi pengikat terhadap ketahanan aus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan HRA/HV; fraksi massa pengikat Co [wt%]; ketangguhan patah KIC [MPa·√m].</p>
  <h4>Rumus &amp; prosedur</h4><p>Seimbangkan sifat kekerasan dan ketangguhan patah dengan mengatur fraksi pengikat Co: menaikkan %Co menambah ketangguhan impak namun menurunkan kekerasan serta ketahanan aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pahat bubut karbida WC–6%Co jauh lebih keras dan tahan aus daripada WC–15%Co yang lebih tahan beban kejut pada cetakan tempa. Latihan: pilih komposisi WC–Co kualitatif untuk sisipan pahat finishing kecepatan tinggi dibanding cetakan press berbeban kejut. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian patah Palmqvist maupun sintesis serbuk WC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke rasional logam refraktori Bab 1A dan cetakan keras untuk industri PM.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kekerasan puncak sekaligus ketangguhan kejut maksimum hanya dari satu fraksi pengikat karbida.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Komparasi Dasar PM dengan Pengecoran, Tempa, dan Permesinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kerangka perbandingan teknis kuantitatif lintas proses manufaktur untuk mencegah kesalahan pemilihan teknologi di tahap awal desain.</p>
  <details>
  <summary><h3>A. Perbandingan akurasi dimensi dan kekasaran permukaan awal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan toleransi linier dan kualitas permukaan langsung setelah keluar dari proses utama (<em>as-formed</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi posisi PM di antara pengecoran pasir, die casting, tempa panas, dan permesinan CNC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi radial PM tipikal (±0,05 hingga ±0,1 mm) dibanding pengecoran pasir (±0,5–2 mm).</li>
    <li>Kekasaran permukaan Ra PM yang halus akibat replikasi dinding cetakan baja keras.</li>
    <li>Pengaruh ukuran komponen dan arah penekanan terhadap rentang toleransi aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kekasaran permukaan rata-rata Ra [μm]; kelas toleransi internasional (IT grade).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai Ra dan toleransi IT untuk fitur kritis komponen terhadap tabel kapabilitas proses awal sebelum memutuskan perlunya permesinan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen PM langsung sinter umumnya memiliki Ra sekitar 0,8–3,2 μm, sering kali cukup tanpa pembubutan luar untuk roda gigi kelas tertentu. Latihan: urutkan empat proses (sand casting, press-and-sinter PM, hot forging, CNC turning) dari toleransi paling longgar hingga terketat. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan komparatif pengantar; kaidah toleransi desain rinci per arah sumbu dikupas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan teknologi dan perbandingan biaya finishing pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan toleransi komponen CNC hasil permesinan akhir terhadap pengecoran kasar tanpa memisahkan biaya langkah sekunder.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan integritas mekanik dan respons beban kejut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak keberadaan porositas terhadap kekuatan statis, kelelahan, dan keuletan komponen PM dibanding logam tempa pejal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria seleksi aman untuk aplikasi beban siklik atau impak tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan struktur butir halus bebas segregasi makro pada PM.</li>
    <li>Penurunan tajam keuletan dan kekuatan impak akibat pori yang bertindak sebagai pemusat tegangan.</li>
    <li>Strategi peningkatan kinerja: densifikasi tinggi, <em>powder forging</em>, atau pemilihan paduan tepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan tarik UTS [MPa]; kekuatan lelah (<em>endurance limit</em>) σf [MPa]; energi impak Charpy [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan faktor koreksi porositas pada tahap seleksi awal: jangan menyamakan nilai UTS baja PM berdensitas 6,8 g/cm³ dengan baja tempa 7,85 g/cm³ meskipun komposisi kimianya tampak mirip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja tembaga-karbon PM (seperti seri FC-0208) pada densitas struktural sedang tetap memiliki keuletan dan ketahanan impak lebih rendah dibandingkan baja tempa karbon menengah pejal akibat pori sisa yang memusatkan tegangan. Latihan: sebutkan dua jalur rekayasa bila komponen membutuhkan kekuatan kejut mendekati baja tempa namun tetap ingin efisiensi bentuk PM. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus mekanika patahan linier penuh; detail sifat mekanik terstruktur dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria dimensi subbab A agar perbandingan tidak bias hanya pada akurasi bentuk.</p>
  <h4>Kesalahan umum</h4><p>Memakai data katalog kekuatan baja tempa untuk menghitung desain komponen PM dengan kadar karbon identik.</p>
  </details>
  <details>
  <summary><h3>C. Kebebasan geometri dan kendala arah pelepasan cetakan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fitur geometri yang mudah dibentuk oleh PM dibandingkan pengecoran kompleks atau tempa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan batasan fitur <em>undercut</em>, ulir melintang, dan dinding sangat tipis dalam cetakan kaku aksial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemampuan PM membuat profil roda gigi, spline, dan lubang bukan bulat secara ekonomis.</li>
    <li>Ketidakmampuan cetakan kaku aksial melepas <em>undercut</em> samping tanpa permesinan sekunder.</li>
    <li>Perbandingan sudut kemiringan (<em>draft angle</em>) minimal pada PM terhadap pengecoran dan tempa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fitur 2,5D (ekstrusi aksial bertingkat); <em>undercut</em>; rasio panjang terhadap tebal dinding (L/t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji keterlepasan aksial: setiap bagian komponen harus dapat didorong keluar lurus sepanjang sumbu tekan tanpa tersangkut oleh dinding die atau inti (<em>core rod</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alur pasak melintang atau ulir eksternal pada dinding silinder PM tidak bisa langsung dipadatkan dalam satu langkah vertikal sehingga membutuhkan pembubutan setelah sinter. Latihan: tinjau gambar tiga komponen sederhana dan tandai fitur yang wajib dikerjakan secara sekunder. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Pengantar kendala geometri; panduan desain terperinci untuk manufaktur (DFM) ada di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung antara pemilihan proses Bab 5 dan batas desain struktural Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Merancang komponen dengan lekukan samping kompleks pada cetak biru PM tanpa menganggarkan biaya permesinan tambahan.</p>
  </details>
  <details>
  <summary><h3>D. Komparasi biaya cetakan, waktu tunggu, dan skala produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur biaya tetap versus biaya variabel di antara proses pemrosesan logam utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan titik impas (<em>breakeven volume</em>) secara konseptual antara permesinan CNC, pengecoran, tempa, dan PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Investasi cetakan baja perkakas/karbida yang tinggi di awal pada PM.</li>
    <li>Biaya per unit variabel PM yang sangat rendah akibat waktu siklus tekan hitungan detik.</li>
    <li>Perbandingan <em>lead time</em> pembuatan perkakas baru terhadap fleksibilitas pemrograman CNC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya total TC = C_tetap + (c_var × Q); volume titik impas Q* = ΔC_tetap / Δc_var.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan titik impas antar-dua proses: hitung selisih biaya tetap awal (cetakan) dibagi selisih biaya variabel per unit (bahan + siklus + finishing).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika cetakan PM berbiaya USD 15.000 dengan biaya variabel USD 1,20/unit dibanding CNC tanpa cetakan khusus namun USD 2,70/unit, titik impas Q* = 15.000 / (2,70 − 1,20) = 10.000 unit. Latihan: hitung Q* bila biaya cetakan naik menjadi USD 22.500. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis titik impas dua proses dasar; struktur biaya lengkap dan studi sensitivitas dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar ekonomis bagi pemilihan proses produksi massal di Bab 10 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih proses hanya dari biaya bahan per kilogram tanpa menyertakan amortisasi perkakas pada volume produksi aktual.</p>
  </details>
  <details>
  <summary><h3>E. Matriks keputusan terstruktur pemilihan proses manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh kriteria teknis dan ekonomis ke dalam tabel skoring sederhana yang dapat langsung dipakai insinyur desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode pembobotan kriteria guna mengambil keputusan proses yang dapat diaudit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima kriteria pokok: kompleksitas 2,5D, kebutuhan porositas/paduan unik, toleransi awal, integritas impak, volume produksi.</li>
    <li>Penetapan bobot sesuai prioritas fungsional aplikasi spesifik.</li>
    <li>Aturan pembatalan (<em>kill criteria</em>) bila ukuran komponen melampaui tonase press yang tersedia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skor terbobot S = Σ(wj × xj); bobot ternormalisasi Σwj = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penyaringan dua tahap: (1) uji syarat mutlak (ukuran, bobot, bahan tak larut, porositas wajib), lalu (2) hitung skor terbobot S untuk proses yang lolos penyaringan pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan perunggu swa-pelumas langsung mengunci pilihan pada PM pada tahap syarat mutlak karena proses cor/tempa tidak mampu membuat porositas kapiler seragam. Latihan: isi matriks skor untuk memilih proses pembuatan tuas kopling 80 g bervolume 150.000 unit/tahun. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Kerangka keputusan tingkat pengantar; tidak mencakup optimasi pemrograman linier multi-tujuan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok fondasi konseptual Bab 1–5 sebelum beralih ke gambaran produk tipikal pada Bab 6–10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan skor mentah tanpa bobot sehingga syarat keselamatan mekanik tertutup oleh keunggulan biaya kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tinjauan Komersial dan Taksonomi Produk Metalurgi Serbuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan ragam produk nyata PM berdasarkan fungsi utamanya—mulai dari pengelolaan gesekan, penyaringan fluida, konduktivitas listrik, hingga transmisi daya mekanis.</p>
  <details>
  <summary><h3>A. Pembagian produk berpori fungsional dan komponen struktural</h3></summary>
  <p><strong>Catatan:</strong> Membedakan segmen produk yang sengaja mengeksploitasi porositas terhadap komponen yang mengejar densitas maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan produk PM ke dalam empat kelompok aplikasi industri berdasarkan target porositas relatifnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Produk porositas tinggi (20–50%): filter logam dan bantalan swa-pelumas.</li>
    <li>Produk struktural (porositas 5–20%): roda gigi, cam, dan hub transmisi.</li>
    <li>Produk densitas hampir penuh (>98%): <em>powder forging</em>, karbida, dan refraktori.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Porositas desain P [%]; rentang densitas relatif ρr [%]; kode kelas produk MPIF (SLB vs Structural vs PF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan komponen PM berdasarkan target densitas relatifnya: tetapkan apakah pori merupakan fitur fungsional yang wajib dipertahankan atau rongga residual yang harus ditekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan perunggu SLB menargetkan ρr ≈ 75%, sedangkan roda gigi pompa oli struktural menargetkan ρr ≈ 88–92%. Latihan: klasifikasikan lima produk (filter udara, bushing motor kipas, sisipan WC–Co, hub sinkronisasi, kontak W–Cu) ke dalam tiga segmen densitas tersebut. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan taksonomi pengantar; detail perhitungan kinerja masing-masing keluarga dibahas di Bab 7–10.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi seluruh blok aplikasi produk dari Bab 7 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter logam dan roda gigi struktural pada standar spesifikasi densitas yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik umum komponen PM pada industri otomotif</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti dominasi sektor otomotif sebagai penyerap terbesar volume serbuk besi dan baja paduan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kesesuaian produksi otomotif bervolume ratusan ribu hingga jutaan unit dengan sifat ekonomi press-and-sinter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aplikasi powertrain: <em>connecting rod</em>, sprocket <em>timing</em>, roda gigi pompa oli, dan dudukan katup.</li>
    <li>Aplikasi sasis dan kemudi: komponen ABS, peredam kejut (<em>shock absorber piston</em>).</li>
    <li>Peluang pertumbuhan pada aktuator listrik dan komponen magnetik lunak kendaraan listrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Volume produksi tahunan Q [unit/tahun]; massa per unit m [g]; keandalan siklus lelah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pendorong nilai PM pada komponen otomotif dengan memeriksa tiga faktor: pengurangan langkah permesinan, konsistensi massa antar-komponen (untuk keseimbangan dinamik), dan keausan terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: piston peredam kejut PM memadukan saluran oli presisi dan permukaan datar yang konsisten tanpa operasi bor tambahan. Latihan: sebutkan dua komponen mesin pembakaran dalam dan dua komponen kendaraan listrik yang relevan bagi teknologi PM. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas dinamika rantai pasok komersial mendalam maupun analisis pangsa pasar merek.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan sejarah otomotif Bab 2B dengan studi kasus roda gigi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tuntutan konsistensi massa antar-rongga cetakan pada komponen bergerak berkecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi PM pada peralatan rumah tangga, kelistrikan, dan medis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penetrasi produk PM berukuran kecil hingga menengah di luar sektor otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi persyaratan khusus di sektor peralatan daya, elektronik, dan perangkat medis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Roda gigi reduksi pada bor tangan, blender, dan mesin pemotong rumput.</li>
    <li>Komponen inti magnet lunak (SMC) pada motor tanpa sikat dan transformator frekuensi menengah.</li>
    <li>Gambaran singkat implan berpori titanium sebagai batas inovasi di luar press-and-sinter dasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi inti magnetik (<em>core loss</em>) [W/kg]; ukuran pori permukaan [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan kebutuhan fungsional lintas sektor dengan keunggulan PM: pilih SMC untuk fluks magnet 3D, baja karbon PM untuk penghematan biaya peralatan daya, dan paduan biokompatibel untuk implan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor listrik kecepatan tinggi tertentu memakai stator SMC tekan dari serbuk besi terisolasi guna menekan rugi arus pusar tiga dimensi. Latihan: bandingkan prioritas desain roda gigi bor tangan terhadap bushing kipas angin rumah tangga. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi implan medis kompleks yang memakai aditif manufaktur (AM) atau MIM hanya disebutkan sebagai batas referensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan aplikasi komersial sebelum masuk ke mekanika produk bantalan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua roda gigi plastik berbeban rendah di peralatan rumah tangga ekonomis diganti menjadi baja PM.</p>
  </details>
  <details>
  <summary><h3>D. Indikator keberhasilan komersial komponen PM</h3></summary>
  <p><strong>Catatan:</strong> Menentukan syarat teknis dan operasional yang membedakan proyek PM sukses dari proyek yang gagal memenuhi spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kesiapan desain komponen berdasarkan kelayakan teknis, ekonomi, dan keandalan rantai pasok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pilar kelayakan: fungsi tercapai pada densitas realistis, biaya total lebih rendah, dan stabilitas mutu antar-batch.</li>
    <li>Risiko kegagalan akibat perpindahan desain langsung dari tempa tanpa penyesuaian radius dan ketebalan.</li>
    <li>Pentingnya keterlibatan dini pemasok PM (<em>early supplier involvement</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya total kepemilikan (<em>total landed cost</em>); indeks kapabilitas proses Cpk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kelayakan awal sebuah proyek PM melalui daftar periksa empat pertanyaan: apakah profil bebas <em>undercut</em>, apakah densitas target realistis untuk mesin press yang ada, apakah volume menutup cetakan, dan apakah standar uji disepakati bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengonversi poros bertingkat penuh menjadi komponen PM tanpa mengubah sudut tajam dalam sering memicu retak tekan dan keausan cetakan cepat. Latihan: susun tiga poin daftar periksa <em>early supplier involvement</em> untuk proyek konversi roda gigi baru. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek kontrak pengadaan secara hukum.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar portofolio produk sebelum analisis detail bantalan sinter di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyalin gambar teknik komponen tempa atau bubut mentah-mentah ke RFQ pemasok metalurgi serbuk.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan keselarasan antara kelas produk dan standar uji</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap kelompok produk utama dengan prosedur penerimaan standar industri yang berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemilihan metode pengujian relevan dengan fungsi komponen di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantalan sinter: fokus pada porositas terbuka, kadar minyak impregnasi, dan uji tekan radial (<em>radial crushing strength</em>).</li>
    <li>Filter logam: fokus pada ukuran pori efektif (<em>bubble point</em>) dan penurunan tekanan.</li>
    <li>Komponen struktural: fokus pada kekuatan tarik/luluh, densitas sinter, dan ketahanan aus/lelah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor kekuatan tekan radial K [MPa]; penurunan tekanan ΔP [kPa]; titik gelembung (<em>bubble point</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan satu produk spesifik ke minimal tiga metrik uji penerimaan wajib berdasarkan standar MPIF/ISO yang relevan agar inspeksi terima fokus pada fungsi nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menguji <em>radial crushing strength</em> (konstanta K) pada bushing lebih mencerminkan kegagalan lapangan dibandingkan memotong spesimen tarik mini dari dinding tipis. Latihan: tentukan tiga parameter uji penerimaan utama bagi filter gas baja tahan karat. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Hanya pemetaan metrik pengantar; prosedur pengujian laboratorium terperinci ada di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju pembahasan mendalam bantalan sinter (Bab 7) dan filter (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Memaksa uji tarik batang standar pada komponen kecil bergeometri cincin tanpa menggunakan metode uji substitusi resmi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bantalan Sinter Swa-Pelumas (Self-Lubricating Bearings)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip kerja hidrodinamika ringan, sifat porositas terkendali, dan batas beban kecepatan (PV) pada bantalan perunggu serta besi PM.</p>
  <details>
  <summary><h3>A. Mekanisme sirkulasi pelumas mandiri dalam pori kapiler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus pelepasan minyak saat poros berputar dan penyerapan kembali saat poros berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan prinsip fisika ekspansi termal serta aksi kapiler yang menjaga lapisan film pelumas pada permukaan gesek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi termal minyak melebihi ekspansi logam saat suhu bantalan meningkat akibat gesekan.</li>
    <li>Sirkulasi keluar menuju celah poros-bantalan membentuk pelumasan batas hingga hidrodinamika ringan.</li>
    <li>Penyerapan kembali minyak oleh gaya kapiler pori ketika poros mendingin dan berhenti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Porositas terbuka Po [%]; koefisien ekspansi termal minyak βm [1/°C]; celah radial c [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan urutan termal-kapiler empat langkah pada siklus nyala-mati motor: mulai dari kenaikan suhu akibat gesekan awal, pemompaan termal minyak ke celah gesek, pembentukan film pelumas, hingga re-absorpsi kapiler saat pendinginan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bantalan perunggu berpori (densitas ~6,6 g/cm³, porositas ~25%) umumnya diisi minyak hingga >90% volume pori terbukanya sehingga beroperasi ribuan jam tanpa pelumasan ulang. Latihan: jelaskan mengapa goresan permesinan berat yang menutup pori permukaan dapat merusak fungsi swa-pelumas. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan pelumasan Reynolds penuh maupun reologi minyak sintetis khusus.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung untuk menghitung batas operasional beban-kecepatan (PV) pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembubutan dalam ulang dengan pahat tumpul yang merapatkan permukaan pori bantalan.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan material bantalan: perunggu vs besi vs besi-perunggu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan komposisi paduan populer berdasarkan kapasitas beban, biaya, dan ketahanan korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan material bantalan PM yang tepat untuk kondisi kecepatan tinggi atau beban statis berat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perunggu timah (CT-1000, ~90Cu–10Sn): koefisien gesek rendah, konduktivitas termal baik, tahan korosi lembap.</li>
    <li>Besi murni/besi-grafit (F-0000/FG): lebih ekonomis dan kuat untuk beban tinggi berkecepatan rendah.</li>
    <li>Paduan besi-tembaga (FC-1000): kompromi biaya rendah dengan ketahanan aus lebih baik dari besi murni.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode MPIF SLB (CT-1000, FC-1000); faktor kekuatan tekan radial K [MPa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lingkungan kerja dan anggaran: gunakan CT-1000 untuk poros lembut, kecepatan tinggi, atau udara lembap; pertimbangkan berbasis besi bila beban tekan tinggi dan biaya bahan sangat ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor kipas listrik berkecepatan tinggi lazim memakai bushing CT-1000 demi kebisingan rendah dan konduksi panas cepat. Latihan: pilih material bantalan PM antara perunggu dan besi untuk engsel mekanis beban berat berkecepatan sangat lambat; sertakan alasannya. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan diagram fasa biner Cu–Sn ataupun kurva produksi serbuk tembaga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman keluarga serbuk Bab 4B dan mendukung perhitungan kapasitas beban subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih bantalan besi berpori tanpa pelapisan pelindung untuk lingkungan uap air atau luar ruang lembap.</p>
  </details>
  <details>
  <summary><h3>C. Parameter desain beban-kecepatan (nilai PV) dan batas termal</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan metrik rekayasa PV sebagai indikator praktis laju pembangkitan panas gesek pada permukaan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai tekanan proyeksi (P), kecepatan keliling poros (V), dan faktor PV guna memverifikasi keamanan desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tekanan proyeksi P berdasarkan beban radial dibagi luas proyeksi (d × L).</li>
    <li>Definisi kecepatan permukaan poros V berdasarkan diameter poros dan putaran (rpm).</li>
    <li>Kaitan produk PV terhadap batas kenaikan suhu minyak maksimum yang diizinkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan proyeksi P = W / (d·L) [MPa]; kecepatan V = π·d·n / 60 [m/s]; nilai PV [MPa·m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P = W / (d·L) dan V = π·d·n / 60 secara terpisah dengan satuan konsisten, lalu kalikan untuk memperoleh PV. Bandingkan nilai PV terhitung terhadap batas katalog material dan periksa batas individu P_maks serta V_maks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bushing berdiameter dalam d = 20 mm (0,020 m) dan panjang L = 25 mm (0,025 m) memikul beban W = 500 N pada n = 1500 rpm menghasilkan P = 1,0 MPa, V = 1,57 m/s, dan PV = 1,57 MPa·m/s. Latihan: hitung nilai PV bila diameter diperbesar menjadi 25 mm dengan beban dan rpm tetap. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan batas PV desain statis/pengantar; pemodelan transien suhu tiga dimensi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi perhitungan inti dalam seleksi bantalan sebelum memeriksa uji kekuatan tekan radial di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan beban dan putaran secara langsung tanpa memverifikasi apakah P atau V sendiri sudah melewati batas maksimum katalog.</p>
  </details>
  <details>
  <summary><h3>D. Uji kekuatan tekan radial (konstanta K) dan toleransi pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode penerimaan mekanis standar untuk geometri silinder berpori serta efek <em>press-fit</em> ke rumah bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan tekan radial karakterisasi bushing dan mengestimasi penyusutan diameter dalam pasca-pemasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Formula standar konstanta kekuatan tekan radial K berdasarkan beban patah P_r.</li>
    <li>Hubungan interferensi luar (<em>press-fit</em>) terhadap pengecilan diameter dalam (<em>close-in</em>).</li>
    <li>Kebutuhan <em>burnishing</em> atau penyesuaian toleransi awal agar celah poros tetap ideal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta K = P_r·(D − t) / (L·t²) [MPa]; beban patah radial P_r [N]; diameter luar D, panjang L, tebal dinding t [mm], dengan syarat domain D > t > 0 dan L > 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pengujian tekan radial di antara dua pelat datar paralel hingga retak pertama terjadi pada bushing. Hitung konstanta K dan bandingkan terhadap nilai minimum kelas material MPIF Standard 35.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bushing berdimensi D = 25 mm, t = 3 mm, dan L = 20 mm yang patah pada beban radial P_r = 2500 N menghasilkan K = 2500 × (25 − 3) / (20 × 3²) ≈ 305,6 MPa. Saat bushing perunggu dipasang dengan <em>press-fit</em> ke rumah baja kaku, sekitar 70–90% interferensi luar dapat mengecilkan diameter dalam. Latihan: hitung kisaran penyusutan diameter dalam bila interferensi luar sebesar 0,04 mm pada dinding tipis. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga tegangan kontak rumah aluminium bertemperatur tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung sifat porositas Bab 1C dan kendali mutu penerimaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menentukan diameter dalam akhir bushing tanpa mengompensasi penyusutan akibat <em>press-fit</em> ke housing.</p>
  </details>
  <details>
  <summary><h3>E. Strategi impregnasi oli dan umur layanan bantalan</h3></summary>
  <p><strong>Catatan:</strong> Mengulas jenis oli pelumas, metode pengisian vakum, dan faktor lingkungan yang menentukan masa pakai bantalan PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai penyebab degradasi pelumas dan kegagalan dini pada bantalan swa-pelumas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode impregnasi vakum dibanding perendaman panas untuk memaksimalkan pengisian pori.</li>
    <li>Pemilihan viskositas oli sesuai rentang kecepatan serta suhu operasi.</li>
    <li>Faktor pengurang umur pakai: oksidasi oli, kontaminasi debu, dan beban impak searah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kandungan minyak volumetrik [% vol]; viskositas kinematik [cSt pada 40 °C].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemilihan oli berdasarkan tiga kriteria: kestabilan termal di suhu puncak, kompatibilitas dengan logam bantalan (terutama perunggu), dan kemampuan meminimalkan penguapan jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu operasi naik melampaui 90–100 °C mempercepat laju oksidasi oli mineral sehingga memerlukan pelumas sintetis (seperti PAO). Latihan: sebutkan dua penyebab utama kebocoran pelumas sebelum waktunya pada bushing motor vertikal. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi kimia aditif oli atau pelumas padat berbasis PTFE secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan bantalan sinter Bab 7 dan beralih ke keluarga produk berpori berikutnya, yaitu filter logam pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencelupkan bushing dingin sebentar ke minyak suhu ruang dan menganggap seluruh rongga pori bagian dalam sudah terisi penuh.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan bantalan sinter terhadap bantalan gelinding dan polimer</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan bushing PM secara objektif di antara ball bearing dan bushing PTFE/nilon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis bantalan terbaik berdasarkan ruang desain, kebisingan, beban, dan anggaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan bantalan PM: dimensi ringkas, tanpa suara gelinding, biaya unit rendah.</li>
    <li>Keunggulan bantalan gelinding: koefisien gesek sangat rendah saat <em>start-stop</em> dan kapasitas beban tinggi.</li>
    <li>Keunggulan polimer: tahan korosi kimia berat dan bebas minyak sama sekali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien gesek μ [-]; kebisingan akustik [dBA]; ketebalan dinding radial minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga opsi menggunakan kriteria ruang radial tersedia, kebutuhan pelumas nol (mis. industri pangan), tingkat kebisingan, dan sensitivitas terhadap debu abrasif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa kecil beruang sempit dengan kebisingan rendah, bushing perunggu PM lebih disukai daripada ball bearing karena ketebalan radialnya jauh lebih tipis. Latihan: buat perbandingan tiga baris (PM, ball bearing, polimer) untuk sumbu pengaduk mesin pangan basah. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Analisis perbandingan tingkat sistem; perhitungan umur L10 ball bearing berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif komparatif desain bantalan sebelum masuk ke filter logam di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih bantalan PM berminyak pada area steril pemrosesan makanan tanpa segel pelindung ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Filter Logam Berpori dan Elemen Permeasi Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji prinsip kerja filter logam PM, hubungan ukuran serbuk dengan ukuran pori efektif, serta aplikasinya pada lingkungan ekstrem tempat filter kertas atau polimer gagal.</p>
  <details>
  <summary><h3>A. Keunggulan filter logam PM terhadap media kertas dan polimer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ceruk rekayasa yang membuat elemen sinter logam dipilih untuk fluida suhu tinggi, korosif, atau bertekanan diferensial tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skenario industri tempat kekuatan mekanis dan stabilitas termal filter logam mutlak dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahan suhu kerja tinggi (hingga ratusan derajat Celsius untuk 316L atau paduan nikel).</li>
    <li>Kemampuan dicuci balik (<em>backflushing</em>) dan digunakan berulang kali.</li>
    <li>Tahan terhadap kejutan tekanan balik tanpa robek seperti media selulosa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu operasi maksimum [°C]; tekanan diferensial pecah (<em>burst ΔP</em>) [bar].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan filter logam sinter bila salah satu syarat berikut terpenuhi: suhu fluida melebihi batas polimer, fluida bersifat agresif secara kimia, atau sistem menuntut pembersihan <em>backflush</em> berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penyaringan uap panas atau gas korosif di pabrik kimia memanfaatkan kartrid 316L berpori karena mampu menahan siklus termal dan tekanan. Latihan: sebutkan tiga aplikasi filter yang cukup memakai kertas murah dan dua aplikasi yang mewajibkan filter logam sinter. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter membran keramik atau teknologi nanofiltrasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep porositas terbuka Bab 1C ke aplikasi permeasi fluida di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan filter logam berpori mahal untuk sistem ventilasi udara suhu ruang sekali pakai tanpa alasan mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Konsep ukuran pori, porositas, dan permeabilitas (pengantar Darcy)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hubungan langsung antara ukuran partikel serbuk pembentuk dengan tingkat filtrasi dan penurunan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi laju aliran atau penurunan tekanan melewati elemen berpori dengan pendekatan hukum Darcy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran pori efektif rata-rata umumnya sekitar sepertiga hingga seperempat ukuran partikel serbuk bulat.</li>
    <li>Keseimbangan (<em>trade-off</em>) antara efisiensi penyaringan partikel halus dan lonjakan ΔP.</li>
    <li>Syarat aliran laminar dalam pori agar hubungan linier Darcy tetap sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Permeabilitas k [m²]; viskositas dinamik μ [Pa·s]; ketebalan dinding L [m]; penurunan tekanan ΔP [Pa]; kecepatan superfisial v [m/s].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk sederhana hukum Darcy v = (k / μ)·(ΔP / L) untuk mengevaluasi pengaruh ganda: menebalkan dinding filter dua kali lipat menaikkan ΔP dua kali lipat pada laju aliran yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elemen berpori berketebalan L = 2 mm (0,002 m) dengan k = 1×10⁻¹² m² dialiri fluida μ = 1×10⁻³ Pa·s pada ΔP = 50 kPa menghasilkan kecepatan superfisial v = 0,025 m/s. Latihan: hitung laju aliran volumetrik bila luas permukaan efektif filter sebesar 0,01 m². (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Hanya aliran satu fasa laminar; koreksi inersia Forchheimer untuk kecepatan gas tinggi cukup dicatat sebagai batas model.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teknis untuk uji <em>bubble point</em> dan klasifikasi grade filtrasi di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua filter berporositas total sama (misalnya 35%) pasti memiliki ukuran pori dan ΔP yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Uji titik gelembung (bubble point) dan peringkat filtrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode kendali mutu standar untuk menentukan ukuran pori terbesar pada elemen filter logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan makna <em>nominal</em> vs <em>absolute micron rating</em> serta hubungan tekanan gelembung terhadap diameter pori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip fisika tegangan permukaan fluida dalam pori kapiler terbesar.</li>
    <li>Perbedaan peringkat mikron absolut (penahanan mendekati 100%) dan nominal.</li>
    <li>Aplikasi uji <em>bubble point</em> non-destruktif pada produksi massal filter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diameter pori maks dp [m]; tegangan permukaan cairan γ [N/m]; sudut kontak θ [°]; tekanan gelembung ΔP_bp [Pa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hubungan Young-Laplace ΔP_bp = (4·γ·cos θ) / dp dengan syarat dp > 0 (untuk pori silinder ideal) dengan faktor koreksi bentuk empiris guna membandingkan pori terbesar antar-batch produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada filter terbasahi isopropanol (γ = 0,022 N/m, cos θ ≈ 1) dengan pori terbesar dp = 10 μm (10⁻⁵ m), tekanan gelembung pertama terhitung ΔP_bp = (4 × 0,022 × 1) / 10⁻⁵ = 8,8 kPa. Latihan: bila diameter pori dikurangi menjadi setengahnya, jelaskan perubahan tekanan <em>bubble point</em> yang terjadi. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan protokol uji multikategori ISO 16889 secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian penerimaan filter yang diringkas di Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran partikel serbuk penyusun langsung dengan <em>micron rating</em> penyaringan absolut.</p>
  </details>
  <details>
  <summary><h3>D. Peredam suara pneumatik, penahan nyala, dan <em>sparger</em> gas</h3></summary>
  <p><strong>Catatan:</strong> Memperluas cakupan produk berpori di luar penyaringan partikel padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi khusus elemen logam sinter dalam manajemen energi akustik, keselamatan gas, dan difusi gelembung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peredam (<em>muffler</em>) knalpot katup pneumatik untuk memecah aliran berkecepatan tinggi menjadi difusi senyap.</li>
    <li>Penahan nyala api (<em>flame arrestor</em>) yang menyerap panas pembakaran di saluran gas mudah menyala.</li>
    <li><em>Sparger</em> logam berpori untuk membentuk gelembung halus pada reaktor kimia dan industri minuman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penurunan tingkat kebisingan [dBA]; kapasitas disipasi panas quench; luas antarmuka gelembung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih geometri elemen sesuai fungsi: bentuk kerucut/silinder terbuka untuk <em>muffler</em>, pelat tebal kaku berpori seragam untuk <em>flame arrestor</em>, serta tabung halus memanjang untuk <em>sparger</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup pneumatik pabrik tanpa muffler sinter sering melebihi batas kebisingan kerja akibat ekspansi jet udara mendadak. Latihan: jelaskan mengapa <em>flame arrestor</em> memanfaatkan konduktivitas termal dinding logam berpori untuk menghentikan perambatan api. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan ruang bakar atau sertifikasi tahan ledakan ATEX/IECEx.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan fleksibilitas arsitektur porositas terbuka sebelum beralih ke kontak listrik di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>muffler</em> pneumatik yang tersumbat oli tanpa perawatan sehingga menyebabkan tekanan balik dan lambatnya siklus silinder.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan, pembersihan balik, dan keterbatasan penyumbatan</h3></summary>
  <p><strong>Catatan:</strong> Membahas strategi menjaga umur pakai elemen filter logam dan mencegah kegagalan penyumbatan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metode pembersihan aman yang sesuai dengan sifat pengotor serta paduan filter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencucian balik (<em>backflush</em>) untuk mengangkat cake permukaan.</li>
    <li>Pembersihan ultrasonik dan pelarut kimia yang kompatibel dengan logam matriks.</li>
    <li>Risiko penyumbatan dalam (<em>depth clogging</em>) akibat partikel berbentuk pipih/halus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas ΔP kotor maksimum; efisiensi pemulihan permeabilitas [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan jadwal pembersihan berdasarkan kenaikan ΔP melampaui ambang desain (misalnya 2× ΔP bersih), bukan menunggu aliran berhenti total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: partikel gel atau polimer lunak dapat menyusup ke dalam pori bagian dalam dan sulit dibersihkan hanya dengan hembusan udara balik. Latihan: bandingkan keunggulan pembersihan ultrasonik dibanding penyikatan kawat keras pada permukaan filter 316L. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan prosedur pengelolaan limbah kimia pencuci filter.</p>
  <h4>Keterkaitan</h4><p>Menutup bab elemen permeasi fluida dan menjembatani ke sistem komposit fungsional listrik di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan permukaan luar filter logam dengan sikat kawat baja karbon yang meninggalkan partikel karat pada media 316L.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kontak Listrik dan Komposit Pengelolaan Termal PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alasan fundamental mengapa komposit logam-logam dan logam-keramik yang tidak bercampur saat cair dibuat lewat jalur PM untuk aplikasi arus tinggi.</p>
  <details>
  <summary><h3>A. Persyaratan bertolak belakang pada desain kontak listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dilema rekayasa antara kebutuhan konduktivitas tinggi dan ketahanan terhadap busur listrik serta pengelasan mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan peran masing-masing fasa dalam material kontak komposit PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Logam murni konduktif (Cu, Ag) mudah meleleh, aus, dan menempel (<em>contact welding</em>) saat busur muncul.</li>
    <li>Logam refraktori (W, Mo) tahan busur dan erosi suhu ekstrem namun berkonduktivitas lebih rendah.</li>
    <li>Penggabungan keduanya lewat PM menghasilkan struktur dua fasa saling menembus (<em>pseudo-alloy</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas listrik [% IACS]; resistivitas kontak [mΩ]; laju erosi busur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi prioritas aplikasi sakelar listrik: untuk beban rendah tahan oksidasi gunakan berbasis perak (Ag), sedangkan untuk pemutus arus daya besar gunakan komposit refraktori-tembaga (W–Cu) atau perak-oksida (Ag–CdO/Ag–SnO2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemutus sirkuit tegangan tinggi memakai kontak W–Cu karena tungsten menahan suhu busur listrik sementara tembaga membuang panas secara cepat. Latihan: jelaskan mengapa W–Cu tidak dapat diproduksi dengan pengecoran konvensional dari fasa cair tunggal. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika plasma busur listrik maupun perancangan mekanisme pegas pemutus arus.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konsep paduan tak larut Bab 1B ke contoh produk rekayasa nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan lebih banyak tungsten akan selalu meningkatkan kemampuan hantar arus kontak.</p>
  </details>
  <details>
  <summary><h3>B. Sistem komposit W–Cu, Ag–W, dan Ag–SnO2</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keluarga komposit kontak listrik terpenting beserta karakteristik manufaktur pengantarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rasio komposisi fasa refraktori terhadap konduktivitas dan ketahanan erosi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>W–Cu (tipikal 60–80% W) untuk sakelar tegangan menengah-tinggi dan elektroda EDM.</li>
    <li>Ag–W untuk pemutus sirkuit ukuran ringkas yang membutuhkan resistansi kontak lebih rendah dari W–Cu.</li>
    <li>Peralihan industri dari Ag–CdO (toksik) menuju Ag–SnO2 yang lebih ramah lingkungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi massa fasa refraktori [% wt]; kepadatan arus operasi [A/mm²].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva tren sifat W–Cu: peningkatan kadar W menaikkan kekerasan, titik tahan erosi, dan menurunkan koefisien ekspansi termal (CTE), namun menurunkan konduktivitas listrik dan termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: elektroda <em>electrical discharge machining</em> (EDM) memakai W–Cu 75/25 untuk menjaga ketajaman sudut elektroda terhadap percikan erosi. Latihan: bandingkan alasan keselamatan lingkungan peralihan dari Ag–CdO ke Ag–SnO2 pada relai otomotif. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Rincian metode infiltrasi tembaga cair ke rangka tungsten berpori dibahas sebagai proses lanjutan di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman bagi sifat termal <em>heat sink</em> pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toksisitas uap kadmium saat menspesifikasikan kontak Ag–CdO warisan pada desain produk baru.</p>
  </details>
  <details>
  <summary><h3>C. Sikat karbon-tembaga (brush) pada motor listrik</h3></summary>
  <p><strong>Catatan:</strong> Meninjau peran komposit serbuk logam-grafit untuk menyalurkan arus menuju komponen berputar (komutator/slip ring).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kompromi antara pelumasan padat grafit dan daya hantar arus tembaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi grafit sebagai pelumas padat rendah gesek serta penekan bunga api komutasi.</li>
    <li>Fungsi serbuk tembaga untuk menekan rugi jatuh tegangan (<em>voltage drop</em>) pada arus besar.</li>
    <li>Penerapan pada motor starter otomotif, generator, dan perkakas listrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kadar tembaga [% wt]; jatuh tegangan kontak [V]; laju keausan [mm/1000 jam].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan proporsi Cu/grafit terhadap tegangan dan kecepatan: motor starter arus besar tegangan rendah memakai kadar Cu tinggi, sedangkan motor universal tegangan tinggi memakai kadar karbon lebih dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor starter 12 V mobil membutuhkan sikat dengan kandungan tembaga tinggi agar hambatan internal sangat kecil saat <em>cranking</em>. Latihan: jelaskan konsekuensi keausan komutator jika kadar tembaga dinaikkan melampaui batas optimal tanpa grafit cukup. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pegas dudukan sikat maupun algoritma kendali motor listrik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan varian unik komposit logam-nonlogam dalam keluarga PM listrik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sikat grafit murni selalu memiliki rugi tegangan lebih rendah dibanding komposit Cu–grafit.</p>
  </details>
  <details>
  <summary><h3>D. Komposit pengelolaan termal (<em>heat sink</em> dan <em>thermal spreader</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemanfaatan W–Cu dan Mo–Cu untuk menyamakan ekspansi termal terhadap cip semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi ketidaksesuaian koefisien ekspansi termal (CTE) antara substrat cip dan pendingin logam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pentingnya pencocokan CTE terhadap silikon (~2,6–4 ppm/K) atau GaAs untuk mencegah retak solder.</li>
    <li>Kombinasi konduktivitas termal tinggi Cu dengan CTE rendah W atau Mo.</li>
    <li>Penggunaan dalam paket elektronika daya tinggi, RF, dan laser semikonduktor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien ekspansi termal CTE [ppm/K]; konduktivitas termal k [W/(m·K)]; beda regangan termal Δε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan beda regangan termal sederhana: Δε = (CTE_spreader − CTE_cip) × ΔT. Minimalkan Δε untuk memperpanjang umur kelelahan sambungan solder pada siklus nyala-mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada perubahan suhu ΔT = 100 K, pasangan cip silikon (CTE = 3 ppm/K) dengan pelat tembaga murni (17 ppm/K) memicu beda regangan Δε = (17 − 3) × 100 = 1400 μm/m (0,14%), sedangkan W–Cu (7 ppm/K) menurunkannya jauh lebih rendah. Latihan: hitung Δε untuk ΔT = 120 K antara cip (CTE = 4 ppm/K) dengan tembaga murni dibanding W–Cu (7 ppm/K). (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan analisis tegangan geser sambungan solder dua dimensi (model Suhir).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali prinsip komposisi fasa tak larut Bab 1B ke elektronika daya modern.</p>
  <h4>Kesalahan umum</h4><p>Memilih <em>heat sink</em> hanya dari nilai konduktivitas termal tertinggi tanpa mengecek tegangan lelah akibat selisih CTE.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian kualitas dasar dan kegagalan tipikal kontak PM</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemeriksaan utama agar kontak listrik komposit bekerja stabil pada beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mode kerusakan dominan seperti delaminasi sambungan brazing dan oksidasi permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan keseragaman distribusi fasa secara metalografi serta nilai densitas akhir.</li>
    <li>Pengujian kekerasan dan konduktivitas listrik (% IACS) per lot produksi.</li>
    <li>Tantangan penyambungan (brazing) pelat kontak W–Cu ke lengan konduktor tembaga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Persentase ikatan brazing [%]; densitas relatif minimum [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji verifikasi tiga titik pada setiap lot kontak: ukur densitas relatif, konduktivitas % IACS, dan pemeriksaan ultrasonik area ikatan brazing ke rangka penyangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga udara pada lapisan brazing di bawah kontak menyebabkan pemanasan lokal yang memicu terlepasnya keping kontak saat beban lonjakan arus. Latihan: sebutkan dua cacat mikrostruktur yang paling sering menurunkan kinerja kontak W–Cu. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Prosedur inspeksi ultrasonik mendalam dan spesifikasi las resistansi dibahas di modul pengujian terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup blok produk fungsional elektrik dan mempersiapkan kajian komponen beban utama (roda gigi PM) di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji kelayakan kontak listrik hanya melalui inspeksi visual dimensi luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Roda Gigi dan Komponen Struktural PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas produk volume terbesar metalurgi serbuk struktural: roda gigi, cam, dan hub transmisi yang menuntut profil gigi presisi sekaligus ketahanan lelah memadai.</p>
  <details>
  <summary><h3>A. Keunggulan geometri dan efisiensi produksi roda gigi PM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa roda gigi lurus (<em>spur</em>), <em>sprocket</em>, dan <em>gerotor</em> pompa oli sangat cocok dibuat lewat jalur tekan-sinter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan eliminasi proses hobbing serta kemampuan integrasi hub dan alur pasak dalam satu langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan profil involut akurat langsung dari cetakan baja perkakas/karbida.</li>
    <li>Penggabungan fitur roda gigi dengan alur pasak, flens, atau spline tanpa perakitan tambahan.</li>
    <li>Penghematan scrap hingga lebih dari 50% dibandingkan pembuatan dari batang pejal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kualitas profil gigi (kelas AGMA/ISO); rasio pemanfaatan material ηm [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi geometri roda gigi terhadap kemampuan cetakan PM: pastikan sumbu gigi sejajar arah tekan (lurus/<em>spur</em> atau <em>helical</em> sudut terbatas dengan mekanisme putar) dan bebas dari alur bawah terpotong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rotor pompa oli tipe <em>gerotor</em> memiliki profil lobus kompleks yang sangat mahal bila dibubut/frais, namun cepat dan seragam ketika dicetak dengan PM. Latihan: identifikasi fitur roda gigi yang mudah dicetak PM dan satu fitur yang biasanya butuh pengerjaan sekunder. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinematika desain involut roda gigi secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasional <em>near-net-shape</em> Bab 1D dengan produk transmisi daya.</p>
  <h4>Kesalahan umum</h4><p>Merancang roda gigi cacing (<em>worm gear</em>) dengan alur melintang kompleks langsung sebagai cetakan tekan aksial tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Roda gigi lurus vs miring (<em>helical</em>) dan batas sudut cetakan</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan batasan mekanis pelepasan cetakan pada roda gigi dengan sudut heliks besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali konsekuensi biaya perkakas khusus saat memproduksi roda gigi <em>helical</em> PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Roda gigi lurus (<em>spur</em>) dilepas lurus secara aksial dengan perkakas standar.</li>
    <li>Roda gigi <em>helical</em> memerlukan mekanisme putar (<em>rotation gear/bearing</em>) pada punch dan die.</li>
    <li>Batas praktis sudut heliks yang ekonomis untuk tekan-sinter konvensional (umumnya hingga ~30–35°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut heliks β [°]; sudut tekan α [°]; beban geser aksial saat ejeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sudut heliks β berada dalam rentang kemampuan tekan-sinter yang ekonomis; bila melampaui batas mekanisme putar cetakan, pertimbangkan modifikasi desain ke β lebih kecil atau jalur proses lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memproduksi roda gigi <em>helical</em> 20° membutuhkan dudukan cetakan berputar sehingga investasi perkakas dan waktu siklus lebih tinggi dari roda gigi lurus. Latihan: bandingkan risiko keausan dinding die antara profil gigi lurus dan gigi heliks tinggi. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi mekanik internal <em>die set</em> putar (ranah Buku 38).</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas geometri praktis sebelum membahas ketahanan lelah gigi di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut heliks 45° dapat diproduksi dengan cetakan press-and-sinter standar tanpa perangkat putar.</p>
  </details>
  <details>
  <summary><h3>C. Ketahanan lelah lentur akar gigi dan kontak permukaan (<em>pitting</em>)</h3></summary>
  <p><strong>Catatan:</strong> Membahas dua mekanisme kerusakan utama roda gigi PM dan peran krusial densitas pada permukaan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tegangan akar gigi (Lewis/AGMA) serta porositas permukaan terhadap umur pakai transmisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus retak lelah lentur pada radius akar gigi (<em>root fillet</em>).</li>
    <li>Degradasi permukaan akibat <em>rolling contact fatigue</em> (<em>pitting</em>) yang dipercepat oleh pori terbuka.</li>
    <li>Keunggulan densifikasi permukaan selektif (<em>surface densification</em>) tanpa harus memadatkan penuh seluruh inti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lentur akar σb [MPa]; tegangan kontak Hertz σH [MPa]; kerapatan lokal lapisan luar ρs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan evaluasi lokasi kritis secara terpisah: pastikan ketahanan lelah inti cukup bagi tegangan lentur akar, dan pastikan densitas lapisan terluar (~0,5–1 mm) memadai terhadap tekanan kontak Hertz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknik <em>roll densification</em> pasca-sinter memadatkan permukaan gigi roda gigi PM mendekati kerapatan penuh (>98%) sehingga ketahanan <em>pitting</em>-nya bersaing dengan baja tempa karburisasi. Latihan: jelaskan mengapa peningkatan kepadatan di kedalaman 0,5 mm pertama memberi dampak besar pada umur roda gigi. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Hanya tinjauan konseptual kegagalan; perhitungan faktor koreksi AGMA lengkap berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konsep dampak porositas Bab 5B ke desain roda gigi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kapasitas beban roda gigi PM berpori 10% langsung dengan tabel kekuatan gigi baja pejal.</p>
  </details>
  <details>
  <summary><h3>D. Komponen <em>connecting rod</em> (<em>powder forging</em>) dan hub sinkronisasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh komponen struktural berkinerja tinggi di luar roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran kombinasi sinter dan tempa ringan (<em>powder forging</em>) serta teknik <em>fracture splitting</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Connecting rod</em> PM yang ditempa ulang mendekati densitas penuh (>99%) untuk mesin otomotif.</li>
    <li>Teknik pembelahan patah (<em>fracture splitting</em>) untuk menghasilkan pasangan tutup bantalan tanpa pin pengarah.</li>
    <li>Penggunaan baja paduan difusi pada hub dan selongsong sinkronisasi transmisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas relatif pasca-PF ρr > 0,99; toleransi keseimbangan massa antar-rod [g].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan kinerja antara jalur press-and-sinter murni (hub sinkronisasi, ρr ~0,88–0,92) dengan jalur <em>powder forging</em> (connecting rod, ρr >0,99) berdasarkan tingkat tegangan sikliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>connecting rod</em> hasil <em>powder forging</em> memadukan akurasi bobot PM dengan kekuatan lelah mendekati baja tempa penuh serta memudahkan proses <em>fracture splitting</em>. Latihan: jelaskan keuntungan kontrol massa ketat antar-<em>connecting rod</em> dalam mengurangi getaran mesin. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Proses <em>powder forging</em> hanya diulas sebagai perluasan batas kinerja; parameter mesin tempa tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum struktural sebelum masuk ke analisis biaya menyeluruh di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan <em>connecting rod</em> mesin otomotif berdaya tinggi dapat diproduksi hanya dengan press-and-sinter densitas rendah biasa.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pengerasan permukaan dan peredaman getaran PM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku unik baja PM saat menjalani perlakuan panas serta keunggulan alami porositas dalam meredam bising.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali peran proses pengerasan kasus, <em>steam treating</em>, dan sifat peredaman akustik roda gigi PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensitivitas kedalaman penetrasi karbon (<em>case depth</em>) terhadap porositas terbuka saat karburisasi gas.</li>
    <li>Kelebihan <em>induction hardening</em> atau <em>sinter-hardening</em> untuk menekan distorsi dimensi.</li>
    <li>Kemampuan pori mikro internal meredam getaran dan suara meshing roda gigi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman efektif pengerasan (<em>effective case depth</em>) [mm]; kekerasan tampak HRB/HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode pengerasan sesuai kerapatan dan bentuk: pada densitas rendah (<6,9 g/cm³), hindari karburisasi gas dalam tanpa kontrol karena gas mudah menembus dalam dan merapuhkan inti gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses <em>sinter-hardening</em> menggabungkan pendinginan cepat langsung di tungku sintering dengan komposisi paduan tertentu sehingga menghemat biaya pemanasan ulang dan mengurangi distorsi. Latihan: sebutkan satu keunggulan akustik roda gigi PM dibanding roda gigi baja tempa pejal. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Rincian diagram CCT baja PM dibahas pada referensi metalurgi perlakuan panas.</p>
  <h4>Keterkaitan</h4><p>Menutup blok produk tipikal Bab 6–10 sebelum analisis mendalam perbandingan biaya pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan waktu karburisasi gas baja pejal standar pada roda gigi PM berpori tinggi sehingga inti gigi ikut mengeras dan getas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Analisis Ekonomi dan Perbandingan Biaya Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen pembentuk biaya PM secara terstruktur dan membandingkannya terhadap pengecoran, tempa, serta permesinan CNC pada berbagai skala volume produksi.</p>
  <details>
  <summary><h3>A. Struktur biaya per unit pada metalurgi serbuk</h3></summary>
  <p><strong>Catatan:</strong> Membedah pos biaya utama dari harga serbuk mentah, operasi tekan, konsumsi tungku sintering, hingga finishing sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rincian estimasi biaya satuan komponen PM berdasarkan kontribusi biaya tetap dan variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Porsi biaya bahan serbuk (tipikal 20–40%) yang lebih mahal per kilogram dibanding billet baja.</li>
    <li>Biaya konversi tekan dan sintering yang rendah per buah akibat laju produksi cepat.</li>
    <li>Biaya amortisasi perkakas baja keras/karbida serta operasi sekunder (<em>sizing</em>, CNC, perlakuan panas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya unit c_unit = c_serbuk + c_tekan + c_sinter + c_sekunder + (C_cetakan / Q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing suku biaya terpisah dalam satuan mata uang per buah, lalu lakukan uji sensitivitas dengan memvariasikan volume produksi Q untuk melihat pengaruh amortisasi cetakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja PM 100 g membutuhkan serbuk USD 0,25, biaya tekan-sinter USD 0,30, dan amortisasi cetakan USD 20.000. Pada Q = 20.000, c_unit = USD 1,55; pada Q = 200.000, c_unit turun menjadi USD 0,65. Latihan: hitung c_unit untuk Q = 50.000 unit bila ada operasi finishing tambahan USD 0,15/unit. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Angka ilustrasi bersifat edukatif konseptual; kutipan harga komersial aktual bergantung pada fluktuasi logam dan wilayah.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pengenalan titik impas dari Bab 5D menuju analisis biaya lengkap antar-proses.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya perawatan dan penggantian komponen cetakan aus saat menghitung volume produksi jutaan unit.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan biaya PM vs pengecoran dan die casting</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan PM mengalahkan pengecoran pasir, pengecoran presisi (<em>investment casting</em>), dan <em>die casting</em> aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan biaya total termasuk pembersihan <em>gate/riser</em>, permesinan toleransi, dan tingkat scrap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan pengecoran pasir pada ukuran sangat besar (>5 kg) dan volume produksi kecil.</li>
    <li>Keunggulan <em>die casting</em> pada logam non-ferrous bertitik lebur rendah dengan dinding sangat tipis.</li>
    <li>Keunggulan PM pada baja/perunggu ukuran kecil-menengah yang bebas kebutuhan <em>machining</em> ekstensif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya akhir bersih c_net = c_proses_awal + c_machining_koreksi + c_scrap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya akhir bersih setelah kedua komponen memenuhi toleransi gambar yang sama—jangan membandingkan komponen <em>as-cast</em> kasar terhadap komponen PM siap rakit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun biaya cor awal braket baja murah, kebutuhan pembubutan 4 permukaan referensi dapat menaikkan biaya total melebihi komponen PM <em>near-net-shape</em>. Latihan: tentukan proses paling ekonomis antara <em>sand casting</em>, <em>die casting</em>, dan PM untuk rumah pompa aluminium 2 kg berdinding 3 mm. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya sertifikasi inspeksi radiografi X-ray kedirgantaraan secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan teknis Bab 5 dengan kacamata ekonomi produksi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga cetakan <em>die casting</em> dengan cetakan PM tanpa menyertakan biaya penghilangan sirip (<em>trimming</em>) dan permesinan lanjutan.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan biaya PM vs tempa panas dan permesinan CNC</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji penghematan material, waktu siklus, dan investasi mesin saat mengganti komponen tempa/CNC menjadi PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang volume dan kompleksitas geometri tempat PM mencapai keunggulan biaya paling tajam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan scrap <em>flash</em> dan pembubutan pasca-tempa pada proses <em>hot forging</em>.</li>
    <li>Tingginya biaya per jam mesin CNC untuk membuat profil non-silinder seperti spline dan lobus pompa.</li>
    <li>Keunggulan CNC yang tak tertandingi untuk volume sangat rendah atau prototipe iteratif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tingkat scrap tempa s_f [%]; biaya per menit mesin CNC c_cnc; waktu siklus t_c [detik/unit].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih biaya bahan kotor (termasuk scrap) ditambah selisih biaya waktu siklus antara kedua proses untuk volume produksi tahunan Q yang direncanakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hub spline bermassa akhir 100 g membutuhkan 220 g batang baja (USD 1,50/kg → USD 0,33/unit bahan) dibanding 105 g serbuk baja (USD 2,20/kg → USD 0,231/unit bahan), sehingga menghemat USD 0,099/unit bahan saja sekaligus menghapus proses broaching. Latihan: hitung penghematan biaya bahan per 100.000 unit jika scrap turun dari 120 g menjadi 5 g dengan harga baja USD 1,50/kg dan serbuk USD 2,20/kg. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Hanya evaluasi komponen berbeban sesuai kapasitas kekuatan PM; komponen impak ekstrem tetap membutuhkan <em>forging</em> atau <em>powder forging</em>.</p>
  <h4>Keterkaitan</h4><p>Menyokong keputusan seleksi strategis sebelum meninjau peran ukuran lot di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim PM lebih murah dari CNC pada semua volume hanya karena biaya siklus tekan hanya beberapa detik.</p>
  </details>
  <details>
  <summary><h3>D. Analisis ukuran lot minimum ekonomis dan waktu pengembalian modal</h3></summary>
  <p><strong>Catatan:</strong> Membantu perencana produksi menghitung ambang volume produksi minimum agar investasi cetakan PM menguntungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur sensitivitas titik impas (BEP) terhadap perubahan harga serbuk, umur pakai cetakan, dan kompleksitas geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung antara jumlah tingkat punch cetakan dengan investasi awal perkakas.</li>
    <li>Dampak waktu tunggu (<em>lead time</em>) pembuatan cetakan (mingguan hingga bulanan) terhadap peluncuran produk.</li>
    <li>Pengaruh masa pakai cetakan sebelum pemolesan/penggantian (<em>tool life</em>) pada biaya jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Periode pengembalian modal (<em>payback</em>) T_p = Q* / Q_tahunan [tahun], dengan Q* merujuk pada definisi titik impas di Bab 5D dan syarat Q_tahunan > 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun analisis tiga skenario (pesimis, dasar, optimis) untuk Q_tahunan dan hitung periode <em>payback</em> investasi cetakan PM. Proyek umumnya layak bila T_p berada jauh di bawah umur produk di pasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: investasi cetakan bertingkat USD 40.000 yang menghemat USD 0,80/unit mencapai titik impas di Q* = 50.000 unit. Bila penjualan 100.000 unit/tahun, <em>payback</em> terjadi dalam 6 bulan. Latihan: hitung ulang T_p bila penjualan turun menjadi 40.000 unit/tahun. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan nilai waktu uang (<em>NPV/IRR</em>) maupun perhitungan pajak perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi finansial praktis sebelum mempelajari konsumsi energi di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh umur cetakan PM tak terbatas tanpa cadangan biaya suku cadang <em>punch</em> dan <em>core rod</em>.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi energi dan biaya lingkungan dalam neraca produksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi konsumsi listrik/gas tungku serta pengelolaan limbah pelumas dalam biaya total PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off ekonomi antara biaya energi sintering kontinyu dan pengurangan konsumsi energi permesinan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsumsi energi termal spesifik pada tungku <em>mesh-belt</em> berbanding tungku batch.</li>
    <li>Penghematan energi daur ulang scrap chip akibat rasio utilisasi >95% pada PM.</li>
    <li>Biaya gas atmosfer pelindung (nitrogen/hidrogen) serta pengendalian emisi <em>delubrication</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Biaya energi per kg produk [USD/kg]; laju alir gas atmosfer [m³/jam].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan biaya utilitas tungku (listrik + gas atmosfer) berdasarkan <em>throughput</em> massa per jam (kg/jam). Semakin padat pengisian baki sabuk tungku tanpa menghambat aliran gas, semakin rendah biaya energi per komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengoperasikan tungku sintering kontinyu pada kapasitas beban 80% jauh lebih hemat energi per komponen dibandingkan 25% karena rugi panas dinding tungku bersifat hampir konstan. Latihan: identifikasi dua cara menurunkan biaya gas atmosfer tanpa mengorbankan mutu sintering baja. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan biaya operasional tingkat pabrik; perhitungan pajak karbon global berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis ekonomi Bab 11 dan terhubung kembali ke keberlanjutan Bab 2F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya gas atmosfer pelindung (N2/H2) saat menyusun anggaran operasi sintering.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sifat Mekanik dan Klasifikasi Standar Material PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca tabel spesifikasi material PM secara benar—khususnya ketergantungan kuat sifat mekanik terhadap densitas sinter dan cara membedakan kekerasan tampak dari kekerasan mikro.</p>
  <details>
  <summary><h3>A. Pengaruh dominan densitas sinter terhadap sifat mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menggarisbawahi aturan emas metalurgi serbuk bahwa densitas adalah pengontrol utama kekuatan, modulus, dan keuletan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tren pertumbuhan kekuatan tarik, kekerasan, dan ketahanan lelah seiring turunnya porositas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan eksponensial/kuadratik antara densitas relatif dan modulus elastisitas (E).</li>
    <li>Sensitivitas luar biasa ketangguhan impak dan perpanjangan putus terhadap pori sisa.</li>
    <li>Peran peningkatan densitas sebesar 0,2 g/cm³ dalam mendongkrak kekuatan struktural secara bermakna.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas sinter ρs [g/cm³]; modulus Young efektif E_eff [GPa]; fraksi pori P [-].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membandingkan dua kandidat material PM pada katalog, selalu kunci nilai densitas sinter ρs terlebih dahulu; perbandingan pada densitas berbeda dapat menyesatkan keputusan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja PM tertentu menunjukkan lonjakan energi impak secara drastis ketika densitas dinaikkan dari 6,8 menuju 7,4 g/cm³ akibat menyempitnya jembatan pori tajam. Latihan: jelaskan mengapa dua sampel berkomposisi kimia identik dapat memiliki kekuatan tarik berbeda 30% di jalur PM. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model mekanika mikropori Mori-Tanaka atau Gibson-Ashby penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan membaca spesifikasi standar MPIF pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komposisi kimia (misalnya %C dan %Cu) sudah cukup untuk menentukan kekuatan mekanik baja PM tanpa menyebut densitas.</p>
  </details>
  <details>
  <summary><h3>B. Cara membaca kode penamaan dan tabel MPIF Standard 35</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengurai kode alfanumerik standar untuk material baja, perunggu, kuningan, dan baja tahan karat PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak nilai minimum wajib (<em>minimum value</em>) dan nilai tipikal (<em>typical value</em>) dari tabel MPIF Standard 35.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti awalan huruf: F (besi), FC (besi-tembaga), FN (besi-nikel), FL (paduan rendah), CT (perunggu), SS (tahan karat).</li>
    <li>Arti empat angka kode: dua digit pertama kadar paduan utama, dua digit terakhir kadar karbon (dalam per seratus persen).</li>
    <li>Perbedaan hukum desain antara nilai <em>minimum</em> untuk perhitungan kekuatan terhadap nilai <em>typical</em> untuk estimasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Contoh kode: FC-0205 (Fe + 2%Cu + 0,5%C); akhiran -45 atau -60 menandakan kekuatan luluh minimum [×1000 psi].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah kode material menjadi unsur kimianya lalu cari baris kondisi perlakuan (<em>as-sintered</em> atau <em>heat-treated</em>) di tabel standar guna mengambil angka densitas tipikal, luluh minimum, dan UTS tipikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kode F-0000 mewakili besi murni karbon rendah dengan densitas tipikal 6,1–6,7 g/cm³, HRF 40–60, serta UTS tipikal 120–170 MPa. Latihan: uraikan perkiraan komposisi kimia dari kode material FC-0208 dan jelaskan perbedaan kadar karbonnya dibanding FC-0205. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada standar MPIF untuk komponen struktural; tabel lengkap semua paduan dapat dirujuk langsung di dokumen resmi MPIF 35.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengenalan lembaga standar di Bab 2D menjadi keterampilan praktis pembaca.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai kekuatan <em>typical</em> (rata-rata) sebagai batas luluh absolut dalam perhitungan faktor keamanan struktur kritis.</p>
  </details>
  <details>
  <summary><h3>C. Kekerasan tampak (<em>apparent</em>) vs kekerasan mikro (<em>microhardness</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah tafsir paling sering di lapangan ketika membandingkan pembacaan Rockwell komponen berpori terhadap baja pejal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan penggunaan uji kekerasan tampak (MPIF 43) dan kekerasan mikro (MPIF 51/52).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada uji makro (HRB/HRC), indentor menekan baik logam padat maupun rongga pori di bawahnya.</li>
    <li>Pada uji mikro (HV/HK), indentor berukuran kecil hanya mengukur fasa logam padat di antara pori.</li>
    <li>Mengapa komponen baja PM terkarburisasi bisa terbaca hanya ~35 HRC tampak padahal partikel martensitnya setara 58–60 HRC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan tampak HRF/HRB/HRC (MPIF 43); kekerasan mikro matriks HV/HK (MPIF 51/52).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua pembacaan terpisah dalam laporan kendali mutu: ukur kekerasan tampak untuk memeriksa kombinasi densitas-matriks makro, dan ukur kekerasan mikro bila perlu memverifikasi keberhasilan transformasi fasa perlakuan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi baja PM <em>heat-treated</em> berdensitas 6,8 g/cm³ sering hanya menunjukkan 35–42 HRC tampak namun partikel martensitnya lulus uji mikro >600 HV. Latihan: jelaskan risiko penolakan lot yang tidak perlu jika inspektor membandingkan pembacaan HRC tampak PM langsung terhadap spesifikasi baja tempa. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Prosedur persiapan poles metalografi untuk uji mikro tidak dirinci langkah demi langkah di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penting bagi interpretasi sertifikat inspeksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menolak komponen baja PM hasil perlakuan panas hanya karena nilai kekerasan Rockwell makro lebih rendah dari baja pejal.</p>
  </details>
  <details>
  <summary><h3>D. Keuletan, elongasi putus, dan ketahanan impak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan regangan plastis komponen berpori beserta pengecualian pada paduan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan komponen PM untuk aplikasi yang melibatkan pembengkokan pasca-sinter atau beban kejut mendadak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elongasi baja PM struktural standar yang umumnya rendah (<10%, sering hanya 1–4%).</li>
    <li>Perbandingan terhadap kuningan dan baja tahan karat PM yang dapat mencapai elongasi 15–25%.</li>
    <li>Peran pengujian impak tanpa takik (<em>unnotched Charpy</em>) sebagai standar PM karena pori sendiri bertindak sebagai takik mikro.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Elongasi putus e [%]; energi impak Charpy tanpa takik [J].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah komponen akan menerima operasi pembentukan ulang dingin (misalnya <em>crimping</em> atau <em>staking</em>) atau beban impak; pastikan memilih paduan berelongasi memadai dan densitas cukup tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyatukan komponen PM dengan cara menekuk flens (<em>crimping</em>) pada baja FC-0208 karbon tinggi akan memicu retak getas seketika karena elongasinya mendekati 1%. Latihan: pilih jenis material PM yang lebih aman bila desain menuntut elongasi minimum 15%. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi mesin uji impak Charpy atau instrumen ekstensometer.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan fisik batas pembebanan impak di Bab 5B dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil uji impak bertakik baja pejal untuk membandingkan langsung nilai <em>unnotched Charpy</em> komponen PM.</p>
  </details>
  <details>
  <summary><h3>E. Sifat kelelahan (<em>fatigue</em>), redaman getaran, dan permesinan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perilaku jangka panjang komponen PM di bawah beban siklik beserta tantangan pemesinan material berpori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme inisiasi retak lelah pada pori permukaan dan strategi <em>interrupted cut</em> saat membubut PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kelelahan baja PM yang umumnya mendekati 0,35–0,40 terhadap UTS pada densitas struktural.</li>
    <li>Keunggulan redaman akustik pori mikro dibanding baja pejal.</li>
    <li>Efek <em>micro-interrupted cutting</em> akibat ujung pahat terus-menerus menabrak rongga pori.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas ketahanan lelah σe pada 10⁷ siklus [MPa]; indeks mampu mesin (<em>machinability</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk komponen berbeban siklik, hindari pemusat tegangan tajam dan pertimbangkan <em>shot peening</em> atau densifikasi lokal permukaan. Untuk permesinan sekunder, gunakan pahat tajam berkecepatan tinggi dengan aditif <em>machinability enhancer</em> (mis. MnS) pada resep serbuk bila diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan ~0,5% serbuk MnS ke dalam campuran baja PM secara signifikan memperpanjang umur pahat bubut dengan berfungsi sebagai pelumas padat pemutus tatal. Latihan: sebutkan mengapa <em>coolant</em> cair kadang dihindari saat memproses komponen PM berpori sebelum <em>coating</em>. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian perhitungan kurva S–N probabilistik maupun geometri chipbreaker pahat.</p>
  <h4>Keterkaitan</h4><p>Menutup blok sifat mekanik Bab 12 dan mengantar ke batasan proses fisik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan potong dan sudut pahat baja pejal konvensional tanpa memperhitungkan sifat pemotongan terputus akibat porositas PM.</p>
  </details>
  <details>
  <summary><h3>F. Sifat fisik tambahan: konduktivitas dan magnetisme lunak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter non-mekanik yang menentukan kinerja produk PM di sektor listrik dan magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pengaruh porositas terhadap konduktivitas listrik, termal, serta permeabilitas magnetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan konduktivitas termal dan listrik seiring bertambahnya fraksi pori udara terisolasi.</li>
    <li>Kebutuhan densitas tinggi dan pengotor rendah (C, O, N) pada besi magnetik lunak (<em>soft magnetic PM</em>).</li>
    <li>Pemanfaatan <em>Soft Magnetic Composites</em> (SMC) untuk menekan arus pusar frekuensi tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas termal k [W/(m·K)]; permeabilitas magnetik maksimum μ_max; induksi jenuh B_s [T].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi apakah aplikasi membutuhkan sifat magnetik tinggi: jika ya, minimalkan kadar karbon terkombinasi (gunakan seri besi murni F/FY) dan hindari kontaminasi unsur non-magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehadiran 0,5% karbon yang meningkatkan kekuatan mekanik roda gigi justru sangat merusak sifat magnetik lunak karena memperbesar rugi histeresis. Latihan: jelaskan mengapa porositas menurunkan konduktivitas termal komponen tembaga PM secara lebih cepat dari rasio pengurangan massanya. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar sifat fisik; perancangan sirkuit elektromagnetik motor berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali aplikasi listrik/SMC Bab 6C dan 9 ke kerangka standar sifat material Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih baja karbon PM berkekuatan tinggi untuk inti elektromagnet yang mengutamakan permeabilitas tinggi dan rugi histeresis rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Batasan Proses: Ukuran, Tonase, Toleransi, dan Kerapatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan batas fisik nyata dari teknologi press-and-sinter konvensional sehingga insinyur tidak mendorong proses melampaui kapabilitasnya.</p>
  <details>
  <summary><h3>A. Batas luas penampang tekan dan kapasitas tonase mesin press</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterkaitan linier antara luas proyeksi komponen dengan gaya tekan yang dibutuhkan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi kebutuhan tonase mesin press berdasarkan luas penampang proyeksi komponen dan tekanan kompaksi target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tekanan kompaksi tipikal serbuk besi berkisar 500–700 MPa (35–50 ton/in²).</li>
    <li>Kapasitas mesin press industri standar lazim berada di rentang puluhan hingga ~1000 ton.</li>
    <li>Batas praktis luas proyeksi penampang dan massa komponen maksimum akibat kendala ukuran press serta tungku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya tekan F = A_proyeksi × Pc [N atau ton]; luas proyeksi A [mm²]; tekanan kompaksi Pc [MPa].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A_proyeksi komponen (tegak lurus arah tekan), kurangi luas lubang inti jika ada, lalu kalikan dengan tekanan kompaksi Pc target. Tambahkan margin keamanan 15–20% untuk memilih kelas tonase mesin press.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cakram baja PM berdiameter luar 100 mm (luas 7854 mm²) tanpa lubang tengah pada Pc = 600 MPa membutuhkan gaya F ≈ 4712 kN (sekitar 480 ton metrik). Latihan: hitung kebutuhan gaya tekan dalam kN dan ton metrik untuk cincin berdiameter luar 80 mm dan diameter dalam 40 mm pada Pc = 550 MPa. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Hanya perhitungan gaya statis pengantar; desain rangka press dan sistem hidrolik berada di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas keras pertama dalam uji kelayakan proses sebelum masuk ke rasio panjang-dinding di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan luas permukaan total 3D komponen alih-alih luas penampang proyeksi datar saat menghitung tonase tekan.</p>
  </details>
  <details>
  <summary><h3>B. Batas tinggi komponen, rasio aspek (L/D), dan dinding tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab ketidakseragaman densitas dan kerusakan perkakas ketika komponen terlalu tinggi atau berdinding terlalu tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan rasio panjang terhadap tebal dinding guna mencegah zona lemah (<em>neutral zone</em>) di tengah komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gesekan dinding die mengurangi tekanan efektif makin jauh dari permukaan punch.</li>
    <li>Batas umum rasio tinggi terhadap tebal dinding (L/t) sekitar 4–6 untuk tekan aksi ganda standar.</li>
    <li>Kerentanan <em>punch</em> tipis patah atau menekuk saat memadatkan dinding komponen <1,5–2 mm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio aspek dinding L/t [-]; tebal dinding minimum t_min [mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur bagian dinding paling tipis pada gambar kerja dan periksa terhadap panjang tekan sejajar sumbu. Jika t < 1,5 mm atau L/t > 6, tandai sebagai risiko tinggi keretakan atau variasi densitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabung panjang berdinding tipis dengan L/t = 12 akan memiliki densitas rendah dan rapuh di bagian tengah meski kedua ujungnya keras dan padat. Latihan: ajukan dua modifikasi desain bila suatu bushing berdimensi terlalu tinggi untuk tekan aksial tunggal. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik <em>warm compaction</em> lanjutan atau <em>cold isostatic pressing</em> secara mendalam (ranah Buku 38).</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan dimensi tonase subbab A menuju toleransi praktis di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Merancang rusuk komponen PM setipis 0,5 mm dengan harapan cetakan baja tidak patah saat ditekan ratusan MPa.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi dimensi radial vs aksial dan penyebab penyebarannya</h3></summary>
  <p><strong>Catatan:</strong> Membedakan akurasi yang sangat ketat sejajar dinding die terhadap variasi lebih besar sepanjang arah gerak tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ekspektasi toleransi yang realistis antara arah radial (tegak lurus tekan) dan arah aksial (sejajar tekan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi radial dikontrol oleh dinding die baja kaku/karbida (toleransi tipikal IT7–IT9, dapat diperketat dengan <em>sizing</em>).</li>
    <li>Dimensi aksial dipengaruhi oleh variasi isi serbuk, elastisitas press, dan <em>springback</em> (toleransi lebih longgar, sekitar IT10–IT12).</li>
    <li>Pergeseran dimensi tambahan akibat penyusutan/ekspansi sintering serta keausan perkakas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Toleransi radial ±Δr [mm]; toleransi aksial ±Δz [mm]; kelas toleransi ISO IT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan daftar toleransi pada gambar teknik menjadi dua kelompok: arah radial (dapat diberi batas lebih ketat) dan arah aksial (beri ruang lebih longgar kecuali memakai <em>sizing</em> atau <em>grinding</em> permukaan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lebar luar roda gigi lurus (radial) mudah dijaga dalam ±0,05 mm, sedangkan tinggi total gigi (aksial) sering memerlukan toleransi ±0,15 mm tanpa penggerindaan muka. Latihan: jelaskan mengapa variasi kepadatan pengisian serbuk (<em>fill weight</em>) terutama memengaruhi dimensi aksial komponen. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tabel toleransi lengkap produsen tertentu maupun standar GD&amp;T penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung dengan praktik penentuan toleransi desain di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan toleransi ketat ±0,01 mm secara seragam di arah tinggi tekan pada seluruh permukaan komponen <em>as-sintered</em>.</p>
  </details>
  <details>
  <summary><h3>D. Batas atas kerapatan relatif pada press-and-sinter tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa pemadatan sekali tekan dan sintering standar tidak mudah mencapai kerapatan 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami plafon praktis densitas (~7,0–7,2 g/cm³ untuk baja karbon) dan pilihan rute bila dibutuhkan >98%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahanan pengerasan kerja (<em>work hardening</em>) partikel logam dan gaya gesek yang membatasi tekanan tekan.</li>
    <li>Tragedi <em>lamination</em> atau retak akibat pelepasan tekanan berlebih (<em>springback</em>) dan gas terjebak.</li>
    <li>Kebutuhan rute alternatif (2P2S, <em>infiltration</em>, <em>powder forging</em>, HIP, atau MIM) untuk kerapatan mendekati penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas relatif batas atas tekan tunggal ρr_max ≈ 0,90–0,93 (baja); densitas teoretis Fe ≈ 7,87 g/cm³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi apakah nilai densitas target gambar berada di bawah plafon tekan tunggal (~7,2 g/cm³ untuk baja). Jika target melampaui angka tersebut, tandai perlunya proses sekunder atau jalur PM lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan densitas baja karbon PM dari 7,0 ke 7,4 g/cm³ sering tidak ekonomis hanya dengan menaikkan tekanan press, melainkan memakai <em>double press-double sinter</em> (2P2S). Latihan: sebutkan dua jalur PM di luar tekan tunggal bila komponen wajib bebas porositas terbuka. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan parameter proses 2P2S, HIP, atau MIM secara teknis (MIM adalah milik Buku 39).</p>
  <h4>Keterkaitan</h4><p>Mencegah penetapan spesifikasi kerapatan mustahil di awal proyek rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menuntut densitas 7,85 g/cm³ pada gambar teknik dengan catatan proses hanya "press-and-sinter standar".</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas lingkungan kerja dan ketahanan korosi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batasan pemakaian komponen PM di bawah kondisi korosi basah, tekanan fluida tinggi, dan abrasi berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi skenario kegagalan lingkungan akibat porositas terbuka dan tindakan mitigasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetrasi fluida bertekanan melalui pori interkoneksi (<em>weeping/leakage</em>) pada komponen struktural.</li>
    <li>Terperangkapnya kelembapan/garam di pori yang mempercepat korosi celah internal.</li>
    <li>Kebutuhan impregnasi resin vakum atau pelapisan khusus sebelum paparan media cair bertekanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas porositas tertutup (umumnya ρr > 0,92–0,95); tekanan uji kebocoran (<em>leak test</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila komponen PM harus menyekat fluida atau menahan lingkungan korosif basah, tambahkan catatan spesifikasi impregnasi resin atau penutup pori (<em>steam treating</em> untuk baja) pada gambar desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: badan katup hidrolik PM tanpa impregnasi resin dapat merembeskan oli pada tekanan kerja meski tampak padat di luar. Latihan: sebutkan dua perlakuan pasca-sinter yang umum dipakai untuk menutup porositas permukaan baja PM. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme elektrokimia korosi celah mendalam dibahas pada referensi korosi material terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis batas proses Bab 13 dan mengantar ke kaidah desain ramah manufaktur (DFM) pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengaplikasikan pelapisan elektroplating biasa tanpa penutup pori sehingga sisa asam pelapis terperangkap dan memicu karat dari dalam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Prinsip Desain untuk Manufaktur (DFM) Metalurgi Serbuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan batas proses fisik ke dalam aturan geometri praktis agar cetakan tahan lama, cacat tekan minimal, dan biaya produksi optimal.</p>
  <details>
  <summary><h3>A. Aturan radius sudut, chamfers, dan penghindaran tepi pisau</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara merancang transisi geometri yang mengalirkan serbuk dengan lancar serta melindungi ujung <em>punch</em> dari patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan radius minimum dan sudut <em>chamfer</em> standar pada gambar komponen PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa ujung tajam (<em>feather edge</em>) pada <em>punch</em> atas/bawah cepat somplak akibat tegangan tekan tinggi.</li>
    <li>Penggunaan <em>flat</em> kecil (0,2–0,3 mm) sebelum <em>chamfer</em> 30–45° alih-alih ujung runcing tajam.</li>
    <li>Radius minimum pada pertemuan bahu bertingkat untuk mengurangi konsentrasi tegangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Radius sudut dalam r_min ≥ 0,25–0,5 mm; sudut <em>chamfer</em> standar α_c = 30°–45°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa seluruh kontur pertemuan permukaan vertikal dan horizontal pada model CAD; ganti setiap sudut tajam 90° menjadi fillet halus dan ubah tepi pisau <em>chamfer</em> menjadi permukaan <em>land</em> tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen roda gigi dengan chamfer 45° tanpa bidang datar di ujungnya memaksa <em>punch</em> memiliki ujung setipis pisau yang mudah retak dalam ribuan siklus. Latihan: sketsakan perbaikan profil tepi bawah komponen silinder agar aman bagi punch cetak. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri makro; pemodelan keausan mikro baja perkakas dibahas di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti batas mekanik Bab 13 menuju penyempurnaan fitur lubang dan boss di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggambar sudut <em>chamfer</em> tajam yang berhenti tepat di permukaan ujung tanpa ruang <em>land</em> datar.</p>
  </details>
  <details>
  <summary><h3>B. Desain lubang, alur pasak, boss, dan ketebalan dinding</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan tata letak fitur internal yang menjaga keseimbangan aliran serbuk dan kekokohan <em>core rod</em> cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi jarak minimum antar-lubang dan proporsi fitur menonjol (<em>boss</em>) sesuai kaidah DFM PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari lubang melintang tegak lurus sumbu tekan pada cetakan primer.</li>
    <li>Jarak dinding minimum dari lubang ke tepi luar atau antar-lubang (umumnya ≥1,5–2 mm).</li>
    <li>Kemudahan mencetak lubang bukan bulat (D-hole, heksagonal, spline) sejajar sumbu tekan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tebal sekat minimum w_min [mm]; rasio kedalaman terhadap diameter lubang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa lubang: (1) pastikan sumbu sejajar arah tekan, (2) verifikasi tidak ada sekat tipis di bawah 1,5 mm, dan (3) gunakan profil penampang lurus tanpa ulir cetak langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti lubang bundar plus pasak terpisah menjadi satu profil lubang berbentuk D (<em>D-bore</em>) memangkas biaya komponen pasak sekaligus perakitan pada motor kecil. Latihan: tinjau jarak lubang baut berdiameter 6 mm yang terletak 0,8 mm dari tepi luar pelat PM; sarankan perbaikan. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi penempatan baut atau kekuatan geser ulir pasca-permesinan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan radius subbab A sebelum membahas komponen bertingkat (<em>multi-level</em>) di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan lubang sejajar terlalu rapat sehingga menimbulkan celah tipis pada cetakan yang mudah melengkung.</p>
  </details>
  <details>
  <summary><h3>C. Desain komponen bertingkat (<em>multi-level</em>) dan kesimetrian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak perbedaan tinggi tingkat (<em>step</em>) terhadap kerumitan kontrol gerak <em>punch</em> independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan jumlah undakan aksial agar kompresi seragam tanpa menambah jumlah silinder tekan mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin banyak tingkat ketinggian, semakin banyak <em>punch</em> konsentris yang harus bergerak sinkron.</li>
    <li>Keuntungan desain simetris atas-bawah atau pembatasan maksimal 2–3 tingkat utama untuk biaya optimal.</li>
    <li>Risiko retak geser (<em>shear crack</em>) di perbatasan antara bagian tebal dan bagian tipis saat pemadatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kompresi antar-tingkat; jumlah tingkat aktif (<em>compaction levels</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah tingkat ketinggian independen di sepanjang arah tekan; bila sebuah komponen memiliki 4–5 undakan kecil, pertimbangkan apakah beberapa undakan dapat disamakan atau dibentuk lewat operasi sekunder ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen flens bertingkat tiga membutuhkan pergerakan rasio isi seimbang agar zona pertemuan flens dan badan tidak terbelah saat pengeluaran dari die. Latihan: jelaskan mengapa <em>hub</em> tipis di tengah pelat tebal berisiko mengalami variasi densitas tajam. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi sistem <em>platen</em> hidrolik penggerak multi-punch dibahas lebih lanjut di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas rasio aspek Bab 13B ke strategi penyederhanaan desain.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan banyak undakan tinggi kosmetik yang tidak fungsional sehingga melipatgandakan harga perkakas cetakan.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari <em>undercut</em>, ulir samping, dan penggabungan rakitan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fitur mana yang harus diserahkan ke permesinan pasca-sinter serta peluang menggabungkan beberapa komponen menjadi satu cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peluang <em>part consolidation</em> sekaligus merencanakan <em>machining allowance</em> untuk fitur tak tercetak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan geometri <em>undercut</em> eksternal maupun alur cincin (<em>snap-ring groove</em>) pada dinding luar.</li>
    <li>Cara menambahkan alokasi permesinan (<em>stock allowance</em> tipis) untuk lubang berulir atau alur melintang.</li>
    <li>Penggabungan dua atau lebih bagian rakitan (mis. roda gigi + hub + cam) menjadi satu komponen PM tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tambahan bahan permesinan (<em>machining allowance</em>) [mm]; jumlah komponen yang disatukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan fitur gambar ke dalam dua daftar: fitur cetak langsung (<em>as-compacted</em>) dan fitur pasca-sinter (<em>secondary machining</em>). Evaluasi apakah penggabungan dua bagian terpisah masih memenuhi batas pelepasan cetakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyatukan roda gigi lurus dan cam penggerak yang sebelumnya dirakit dengan pin press-fit menjadi satu komponen PM dua tingkat mengurangi variasi posisi sudut serta ongkos perakitan. Latihan: beri solusi manufaktur untuk membuat alur cincin (<em>retaining ring groove</em>) pada sisi luar poros PM. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik penyambungan <em>brazing</em> atau <em>sinter-joining</em> dua bagian hijau terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup blok prinsip DFM geometris sebelum meninjau penandaan gambar teknis di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penambahan stok bahan tipis pada area yang dijadwalkan untuk dibubut akhir setelah sintering.</p>
  </details>
  <details>
  <summary><h3>E. Penulisan catatan teknis gambar kerja (drawing callout) PM</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan informasi wajib pada gambar teknik agar pemasok PM tidak salah menafsirkan spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok catatan spesifikasi gambar kerja lengkap mencakup standar material, densitas, kekerasan, dan pengecualian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebutan eksplisit kode standar (mis. MPIF Standard 35, FC-0205-45).</li>
    <li>Penentuan lokasi kritis pengukuran densitas (jika densitas lokal berbeda di bagian bertingkat).</li>
    <li>Pemisahan tegas syarat kekerasan tampak (HRB/HRC) terhadap kekerasan mikro matriks (HV/HK) serta instruksi <em>deburring</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Simbol GD&amp;T relevan; catatan zona densitas kritis; kode perlakuan permukaan/impregnasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap gambar teknik komponen PM terhadap lima butir wajib: (1) standar material &amp; densitas minimum, (2) toleransi radial vs aksial terpisah, (3) definisi kekerasan tampak vs mikro, (4) daftar fitur <em>secondary machining</em>, dan (5) syarat pengujian fungsional khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menuliskan "Material: FC-0205, densitas minimum 6,8 g/cm³, kekerasan tampak 65–85 HRB (MPIF 43)" jauh lebih tegas dan bebas sengketa dibanding hanya menulis "baja PM sedang". Latihan: tulis ulang sebuah catatan gambar kerja kabur menjadi blok spesifikasi PM yang lengkap dan terukur. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyusun struktur catatan spesifik PM; aturan umum proyeksi gambar ISO/ASME tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan menjembatani ke sistem penjaminan mutu &amp; pengujian di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis "buat dari baja PM setara AISI 1045" tanpa menyebut standar MPIF, densitas target, maupun metode uji kekerasannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kendali Mutu, Inspeksi, dan Pengujian Pengantar PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prosedur kendali mutu penting dari penerimaan bahan baku serbuk hingga uji penerimaan akhir komponen sinter guna menjaga keandalan produksi massal.</p>
  <details>
  <summary><h3>A. Pemeriksaan penerimaan bahan serbuk (<em>incoming inspection</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi lot serbuk logam sebelum memasuki ruang tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi sertifikat analisis kimia, laju alir, dan densitas tampak dari pemasok serbuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kesesuaian sertifikat lot terhadap kode resep internal.</li>
    <li>Pengertian dasar uji laju alir (corong Hall) dan densitas tampak sebagai indikator stabilitas isi cetakan.</li>
    <li>Penyimpanan serbuk di lingkungan terkendali kering untuk mencegah oksidasi dan penggumpalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju alir [s/50 g]; densitas tampak AD [g/cm³]; kadar air/oksigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pemeriksaan masuk tiga langkah: verifikasi segel kemasan dan masa simpan, cocokkan angka kimia/AD/flow pada <em>certificate of analysis</em> (CoA), dan lakukan sampling ulang bila kemasan menunjukkan gejala lembap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peningkatan kecil kadar oksigen atau kelembapan dapat memperlambat laju alir serbuk sehingga bobot isi rongga die berfluktuasi. Latihan: sebutkan dua risiko produksi jika batch serbuk disimpan terbuka di ruangan lembap. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Rincian operasional corong Hall, Carney, dan analisis ukuran laser dikupas lengkap pada Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti titik inspeksi pertama dalam diagram alir Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Membuka dan menuang kantong serbuk baru tanpa mencocokkan nomor lot dan sertifikat kimianya.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan proses hijau (<em>green part SPC</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan variasi massa, tinggi, dan densitas hijau selama siklus tekan berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penimbangan berkala dan pemeriksaan visual retak tekan secara statistik (SPC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa komponen hijau sebagai indikator paling cepat terhadap kestabilan pengisian die.</li>
    <li>Pengukuran tinggi keseluruhan untuk memantau konsistensi batas posisi <em>punch</em> dan rasio tekan.</li>
    <li>Inspeksi visual retak laminasi, pinggiran somplak (<em>chipping</em>), dan goresan dinding ejeksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas kendali atas/bawah (UCL/LCL); massa hijau mg [g]; tinggi hijau Hg [mm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengambilan sampel berkala tiap interval waktu tetap di samping mesin press; plot nilai massa dan tinggi pada peta kendali X-bar/R agar penyimpangan terkoreksi sebelum komponen masuk ke tungku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan bertahap massa hijau sebesar 0,5% pada tengah shift menandakan mulai tersumbatnya sepatu pengisi (<em>feed shoe</em>) atau perubahan densitas tampak di corong. Latihan: jelaskan mengapa cacat <em>chipping</em> pada komponen hijau jauh lebih murah ditangani sebelum melewati sintering. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kendali tekan servo-hidrolik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gerbang mutu kedua Bab 3E dengan penentuan densitas sinter subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan ulang komponen hijau yang sudah retak mikro ke dalam baki tungku dengan harapan retaknya menutup saat sintering.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran densitas sinter dengan metode Arhimedes (MPIF 42)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip pengukuran densitas komponen PM bergeometri kompleks secara akurat tanpa salah serap air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung densitas sinter kering maupun berminyak menggunakan penimbangan di udara dan dalam air.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pengukuran volume dengan jangka sorong kurang akurat bagi profil kompleks seperti roda gigi.</li>
    <li>Pentingnya penyegelan pori terbuka (impregnasi minyak atau pelapisan lilin) sebelum pencelupan air.</li>
    <li>Rumus dasar metode Arhimedes dan koreksi temperatur densitas air.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Massa kering di udara A [g]; massa basah/terimpregnasi di udara B [g]; massa tercelup di air C [g]; densitas air ρw [g/cm³].</p>
  <h4>Rumus &amp; prosedur</h4><p>Timbang sampel kering (A), impregnasi pori terbuka dengan minyak vakum lalu bersihkan permukaannya dan timbang (B), kemudian timbang saat tergantung di air (C). Hitung densitas curah ρb = (A × ρw) / (B − C) dengan syarat domain B > C agar penyebut positif dan sampel benar-benar tenggelam dalam air uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja dengan A = 50,0 g, B = 51,2 g, C = 43,8 g pada ρw = 1,00 g/cm³ memiliki ρb = 50,0 / (51,2 − 43,8) = 6,76 g/cm³. Latihan: hitung porositas terbuka jika densitas minyak impregnasi 0,88 g/cm³. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip perhitungan densitas; koreksi kawat penggantung dibahas pada dokumen asli standar MPIF 42.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data densitas akurat yang wajib mendampingi laporan sifat mekanik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencelupkan komponen PM berpori kering langsung ke air tanpa menutup pori sehingga air meresap dan menggelembungkan nilai densitas palsu.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi metalografi dasar dan tingkat sintering</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pemeriksaan potongan mikro untuk memverifikasi kualitas ikatan leher partikel dan fasa baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ciri mikrostruktur komponen tersinter baik (<em>well-sintered</em>) terhadap yang kurang matang (<em>under-sintered</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan derajat pembulatan pori dan hilangnya batas partikel asli (<em>prior particle boundaries</em>).</li>
    <li>Deteksi dekarburisasi permukaan atau sisa jelaga pelumas pada baja karbon PM.</li>
    <li>Verifikasi keseragaman distribusi fasa keras atau fasa kedua pada komposit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Derajat ikatan leher; proporsi perlit/ferit/martensit; kedalaman dekarburisasi [μm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil potongan melintang di zona kritis, poles bertahap hingga kilap cermin, amati tanpa etsa untuk porositas, lalu etsa (mis. Nital untuk baja) untuk memeriksa struktur mikro dan ikatan leher.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: adanya jaringan tebal batas partikel asli lurus dan sudut pori runcing tajam menandakan suhu atau waktu sintering kurang memadai sehingga kekuatan lelah anjlok. Latihan: sebutkan satu alasan mengapa pengamatan porositas harus dilakukan sebelum proses etsa kimia. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur teknik mikroskop elektron pemindai (SEM/EDS) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian makro kekerasan dan densitas pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan etsa berlebihan pada sampel berpori yang dapat mengaburkan ukuran pori asli serta memerangkap cairan etsa.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar pengujian tak merusak (NDT) untuk komponen PM</h3></summary>
  <p><strong>Catatan:</strong> Membahas metode cepat mendeteksi retak internal tanpa merusak produk massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik NDT yang sesuai dengan keterbatasan akustik material berpori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan visual berpembesaran dan <em>resonant inspection</em> (frekuensi resonansi akustik).</li>
    <li>Arus pusar (<em>eddy current</em>) untuk retak permukaan dan variasi kepadatan/kekerasan.</li>
    <li>Tantangan redaman sinyal ultrasonik konvensional akibat hamburan oleh porositas tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi resonansi alami f_n [Hz]; amplitudo redaman; sinyal arus pusar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode resonansi akustik atau arus pusar untuk penyaringan 100% komponen kritis otomotif karena keduanya cepat dan tidak sensitif terhadap cairan <em>couplant</em> yang bisa meresap ke pori.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah roda gigi PM dengan retak mikro internal akibat ejeksi menghasilkan pergeseran frekuensi resonansi akustik yang langsung terdeteksi dibanding komponen normal. Latihan: jelaskan keterbatasan metode inspeksi partikel magnetik basah atau <em>dye penetrant</em> pada permukaan PM berpori terbuka. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengantar NDT; tidak menguraikan kualifikasi operator ASNT/ISO 9712.</p>
  <h4>Keterkaitan</h4><p>Menutup pengujian destruktif dan tak merusak Bab 15 sebelum meninjau keselamatan kerja di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan uji <em>dye penetrant</em> standar pada komponen berpori terbuka sehingga seluruh permukaan memerah palsu oleh cairan pewarna.</p>
  </details>
  <details>
  <summary><h3>F. Penelusuran lot (<em>traceability</em>) dan dokumentasi mutu industri</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan seluruh data uji mulai dari lot serbuk hingga sertifikat akhir guna memenuhi standar mutu (mis. ISO 9001 / IATF 16949).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur pencatatan silang lot yang memungkinkan penarikan selektif bila terjadi penyimpangan di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi unik untuk lot serbuk, nomor cetakan/rongga, nomor tungku sintering, dan shift.</li>
    <li>Kaitan hasil uji berkala (densitas, K-value, kekerasan tampak/mikro) ke nomor lot pengiriman.</li>
    <li>Manajemen <em>non-conforming product</em> agar komponen cacat tidak pernah lolos ke lini pelanggan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode pelacakan lot; dokumen PPAP/PSW (<em>Part Submission Warrant</em>); batas karantina.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap peti komponen jadi dapat ditelusuri mundur dalam empat tautan: peti kirim → batch sintering → batch tekan (tanggal &amp; cetakan) → sertifikat lot serbuk pemasok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika satu batch bantalan menunjukkan penurunan konstanta K di bawah standar, penelusuran batch memungkinkan pabrik mengisolasi hanya satu shift tungku terkait alih-alih menarik produksi satu bulan. Latihan: daftar empat kolom data wajib pada log penelusuran produksi PM. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit sistem manajemen mutu ISO 9001 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fondasi kendali mutu Bab 15 dan menjadi dasar operasi aman di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan sisa serbuk dari beberapa lot berbeda dalam corong tanpa pencatatan ulang kode lot campuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Keselamatan Kerja, Kesehatan, dan Pengelolaan Lingkungan PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti bahaya spesifik yang timbul dari penanganan serbuk logam halus, atmosfer gas tungku yang mudah terbakar atau menyebabkan sesak napas, serta limbah industri PM.</p>
  <details>
  <summary><h3>A. Bahaya debu logam halus, ledakan debu, dan piroforisitas</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan risiko pembakaran cepat serbuk logam reaktif (terutama Al, Ti, Mg, dan debu Fe sangat halus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi parameter dasar risiko ledakan debu dan tindakan pencegahan statis di area penanganan serbuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan luas permukaan spesifik yang mempercepat laju oksidasi serbuk halus.</li>
    <li>Konsep segilima ledakan debu: bahan bakar, oksigen, sumber nyala, dispersi awan, dan pengurungan.</li>
    <li>Pencegahan akumulasi debu, pembumian (<em>grounding</em>) peralatan, dan larangan sapu udara bertekanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Energi penyalaan minimum MIE [mJ]; konsentrasi ledak bawah MEC [g/m³]; kelas bahaya debu Kst.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan kontrol pencegahan berlapis: gunakan peralatan penghisap debu terklasifikasi ledakan, hubungkan semua hopper dan selang logam ke arde (<em>bonding &amp; grounding</em>), serta bersihkan tumpahan dengan vakum khusus, bukan tiupan angin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk aluminium dan titanium memiliki energi penyalaan minimum sangat rendah sehingga percikan listrik statis saat penuangan kering dapat memicu ledakan awan debu. Latihan: sebutkan tiga perbedaan prosedur pembersihan tumpahan serbuk logam dibanding tumpahan serpihan bubut kasar. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian risiko keselamatan kebakaran resmi NFPA 484 di fasilitas produksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan keselamatan fundamental bagi pekerja laboratorium dan pabrik PM.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyedot debu rumah tangga biasa atau pistol angin bertekanan untuk membersihkan tumpahan serbuk logam halus.</p>
  </details>
  <details>
  <summary><h3>B. Keselamatan atmosfer tungku: gas mudah terbakar dan asfiksia</h3></summary>
  <p><strong>Catatan:</strong> Membahas risiko utama di sekitar tungku sintering yang menggunakan hidrogen, nitrogen, atau gas endotermik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme bahaya asfiksia oleh nitrogen serta bahaya ledakan campuran hidrogen-udara dan karbon monoksida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat nitrogen yang tidak berwarna dan tidak berbau namun dapat menurunkan kadar oksigen ruangan hingga fatal.</li>
    <li>Risiko ledakan campuran gas hidrogen (<em>lower explosive limit</em> ~4% di udara) bila pintu tungku tidak memiliki tirai api (<em>flame curtain</em>).</li>
    <li>Risiko keracunan karbon monoksida (CO) dari atmosfer endotermik atau pembakaran pelumas tak sempurna.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kadar oksigen ruangan aman (min. 19,5%); batas ledak bawah LEL hidrogen (~4% vol); ambang batas CO [ppm].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan empat lapis proteksi tungku aktif sebelum operasi: detektor oksigen ruang (alarm <19,5%), sensor CO/H2 terkalibrasi, integritas tirai api di mulut tungku, dan prosedur <em>purge</em> nitrogen sebelum memasukkan/membuang gas mudah terbakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran kecil saluran gas nitrogen di ruang tertutup bawah tanah dapat menggantikan oksigen tanpa disadari oleh pekerja yang masuk tanpa detektor O2 portabel. Latihan: jelaskan mengapa <em>purge</em> udara menggunakan nitrogen wajib dilakukan sebelum menyalakan aliran hidrogen di ruang tungku dingin. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan diagram kontrol sistem katup pengaman burner NFPA 86 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keselamatan proses termal sebelum meninjau perlindungan kesehatan pekerja di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Masuk ke ruang servis tungku sintering tanpa melakukan pengujian atmosfer oksigen dan karbon monoksida terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Paparan pernapasan, logam berat, dan alat pelindung diri (APD)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau bahaya kesehatan kronis akibat menghirup serbuk halus unsur paduan tertentu seperti nikel, kobalt, atau kadmium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pemilihan APD pernapasan, kulit, dan mata yang sesuai dengan jenis serbuk yang ditangani.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paparan debu inhalable dan respirable pada aktivitas penimbangan serta pembersihan cetakan.</li>
    <li>Klasifikasi bahaya kronis spesifik untuk debu Ni, Co (pada WC–Co), dan Cd (pada kontak warisan).</li>
    <li>Hirarki pengendalian risiko: ventilasi hisap lokal (<em>local exhaust ventilation</em>) sebelum bergantung pada respirator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas paparan kerja (OEL/PEL/TLV) [mg/m³]; jenis filter respirator partikulat (mis. N95/P100).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk Lembar Data Keselamatan (<em>Safety Data Sheet</em> / SDS) untuk setiap serbuk paduan sebelum membuka wadah. Utamakan sistem tertutup dan ventilasi hisap lokal di meja timbang, dilengkapi respirator yang tepat serta larangan makan/minum di area serbuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serbuk komposit karbida tersemen yang mengandung kobalt menuntut kontrol ventilasi ketat dan pemantauan paparan pernapasan rutin dibanding serbuk besi murni. Latihan: sebutkan empat langkah kebersihan pribadi pekerja setelah selesai menangani serbuk logam paduan. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan diagnosa atau pedoman pengobatan medis penyakit akibat kerja.</p>
  <h4>Keterkaitan</h4><p>Menyokong aspek kesehatan kerja dalam operasional laboratorium maupun industri PM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap masker kain tipis biasa mampu menyaring debu logam respirable beracun seperti kobalt atau nikel.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan limbah pelumas, oli bekas, dan daur ulang serbuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penanganan aman residu pembakaran pelumas (<em>zinc stearate</em>/lilin), oli impregnasi, dan serbuk sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang praktik minimisasi limbah padat dan cair yang patuh terhadap regulasi lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengolahan uap sisa <em>delubrication</em> dan deposit seng oksida di saluran buang tungku.</li>
    <li>Pemisahan dan pembuangan benar oli bekas pembersihan, emulsi permesinan, dan serbuk terkontaminasi.</li>
    <li>Peluang daur ulang serbuk bersih tersisa dan komponen hijau gagal sebelum disinter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Limbah bahan berbahaya dan beracun (B3); rasio pemulihan scrap bersih [%].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan tiga aliran residu di fasilitas PM: (1) scrap hijau bersih tanpa kontaminasi untuk didaur ulang, (2) serbuk kotor/tumpahan bercampur oli untuk pengumpulan limbah logam/B3, dan (3) residu filter gas buang tungku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membersihkan tungku secara berkala dari kerak seng oksida hasil pembakaran pelumas <em>zinc stearate</em> menjaga keamanan aliran gas sekaligus meminimalkan penumpukan residu berbahaya. Latihan: sebutkan mengapa komponen hijau yang belum disinter lebih mudah didaur ulang secara mekanis dibanding komponen yang sudah disinter. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Ketentuan hukum pembuangan limbah spesifik mengikuti peraturan lingkungan hidup daerah/negara masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali isu keberlanjutan Bab 2F dengan operasional harian pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membuang residu debu logam paduan dan kain lap berminyak bersama sampah domestik biasa.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa keselamatan pra-operasi fasilitas PM skala kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ringkasan praktis bagi laboratorium pendidikan atau bengkel prototipe sebelum menjalankan percobaan PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan verifikasi keselamatan dasar lima menit sebelum penimbangan, pemadatan, dan sintering.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesiapan APAR khusus logam (kelas D bila menangani serbuk reaktif) dan larangan air untuk kebakaran logam.</li>
    <li>Verifikasi pelindung tangan (<em>light curtain/interlock</em>) pada mesin press hidrolik/mekanis.</li>
    <li>Pemeriksaan alarm gas, ventilasi exhaust, dan APD panas saat menangani baki tungku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>APAR Kelas D (kebakaran logam); sistem pengaman <em>two-hand control</em> press.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi silang tiga area kerja—ruang timbang serbuk, area mesin press, dan zona tungku—menggunakan daftar periksa pra-operasi sebelum memberi izin start produksi atau praktikum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyiram api kebakaran serbuk magnesium atau titanium dengan air dapat memicu reaksi eksotermik dan ledakan hidrogen; oleh karena itu APAR kelas D kering mutlak tersedia. Latihan: rancang lima butir cek keselamatan pra-operasi wajib untuk mesin press pemadatan serbuk laboratorium. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa tingkat pengantar; fasilitas industri wajib mengacu pada SOP K3 tersertifikasi perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka kajian studi kasus integratif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai APAR air atau busa biasa untuk memadamkan kebakaran serbuk logam ringan reaktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus Rekayasa Pemilihan dan Konversi ke PM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh prinsip sebelumnya—dari alasan pemilihan, desain, ekonomi, hingga kendali mutu—melalui lima studi kasus realistis dan satu proyek sintesis.</p>
  <details>
  <summary><h3>A. Kasus 1: Konversi roda gigi pompa oli dari CNC ke PM</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri langkah demi langkah analisis kelayakan teknis dan ekonomi sebuah komponen transmisi otomotif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan material, perubahan toleransi, dan titik impas konversi roda gigi pompa oli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi awal geometri profil lobus/<em>spur</em> terhadap arah tekan aksial.</li>
    <li>Pemilihan material baja karbon-tembaga (FC-0205) dengan densitas target 6,8–7,0 g/cm³.</li>
    <li>Pencapaian penghematan biaya total per buah pada volume 250.000 unit/tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penghematan scrap Δm [%]; biaya cetak per tahun; nilai kekerasan tampak target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan alur evaluasi empat tahap: cek keterlepasan geometri → pilih kode material MPIF berdasarkan beban → hitung titik impas investasi cetakan → tentukan titik inspeksi mutu (<em>sizing</em>/densitas/kekerasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan mengganti proses hobbing dari batang baja menjadi tekan-sinter plus <em>sizing</em> ringan, utilisasi bahan naik dari ~50% ke >95% dan waktu siklus turun drastis. Latihan: identifikasi satu risiko utama apabila diameter dalam roda gigi memerlukan toleransi konsentrisitas sangat ketat pasca-sinter. (Rujukan: PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Angka kasus bersifat ilustratif rekayasa berbasis pola industri PM; tidak merujuk data rahasia perusahaan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori roda gigi Bab 10 dan biaya Bab 11 ke dalam skenario nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui konversi roda gigi ke PM hanya dari pengurangan harga bahan tanpa mengecek kapasitas tekan mesin untuk ukuran luar gigi.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Penggantian bantalan polos kuningan bubut menjadi SLB</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah keausan dan kebisingan motor kipas kecil yang sulit diberi pelumasan ulang berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendesain ulang dimensi, pemilihan perunggu CT-1000, dan verifikasi nilai PV serta <em>press-fit</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi kerja: poros berputar kontinu di ruangan berdebu ringan tanpa akses servis oli.</li>
    <li>Penggantian kuningan pejal berpelumas gemuk ke bushing perunggu berpori (ρr ≈ 75%).</li>
    <li>Penentuan interferensi luar dan proyeksi penyusutan diameter dalam (<em>close-in</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai PV [MPa·m/s]; porositas terbuka [%]; kadar minyak impregnasi [% vol].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P, V, dan PV terlebih dahulu; pastikan berada aman di bawah batas CT-1000. Tambahkan desain toleransi awal ID lebih besar guna mengompensasi penyusutan <em>press-fit</em> ke rumah motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bushing kuningan pejal yang macet dalam 500 jam karena gemuk mengering berhasil diganti dengan bushing CT-1000 berimpregnasi vakum yang berjalan stabil ribuan jam. Latihan: hitung nilai PV untuk poros 10 mm, panjang 12 mm, beban radial 80 N, dan putaran 1200 rpm. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan aliran udara pendingin eksternal motor kipas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan langsung konsep bantalan sinter Bab 7 ke kasus aplikasi industri.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oli motor sembarangan tanpa mengecek kompatibilitas viskositas dan suhu kerja kontinu bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Pemilihan elemen filter logam untuk gas korosif panas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis alasan penolakan filter kertas dan polimer pada jalur proses kimia bertemperatur tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jenis paduan baja tahan karat 316L, peringkat mikron, dan kebutuhan pengujian <em>bubble point</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan fluida: uap asam lemah pada 250 °C dengan siklus pencucian balik (<em>backflush</em>) harian.</li>
    <li>Pemilihan kartrid silinder 316L berpori dengan peringkat mikron sesuai ukuran partikel pengotor.</li>
    <li>Verifikasi penurunan tekanan awal (ΔP) menggunakan estimasi permeabilitas Darcy.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu kerja 250 °C; permeabilitas k [m²]; tekanan gelembung (<em>bubble point</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penyaringan tiga lapis: kecocokan kimia/termal paduan → peringkat pori dan ΔP bersih yang diizinkan → protokol pembersihan <em>backflush</em> dan uji <em>bubble point</em> berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari filter serat kaca sekali pakai ke kartrid 316L sinter dapat memangkas frekuensi penghentian mesin (<em>downtime</em>) dan limbah padat berbahaya. Latihan: jelaskan risiko utama jika filter 316L dipasang di lingkungan klorida pekat pada suhu tinggi tanpa uji ketahanan korosi lokal. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain mekanis flens pipa bertekanan (ASME VIII) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip filter logam Bab 8 secara utuh dalam keputusan industri.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ukuran partikel lolos tanpa memperhitungkan batas penurunan tekanan maksimum yang mampu ditahan pompa atau kompresor.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Kegagalan komponen PM akibat salah spesifikasi gambar</h3></summary>
  <p><strong>Catatan:</strong> Membedah kasus nyata tipe industri saat proyek konversi gagal gara-gara gambar teknik menyalin mentah spesifikasi baja pejal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis akar masalah dari sudut pandang kekerasan tampak, radius sudut tajam, dan batas kerapatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan spesifikasi: meminta densitas 7,8 g/cm³, kekerasan makro 55 HRC, dan chamfer tajam pada komponen press-and-sinter.</li>
    <li>Dampak di lantai produksi: cetakan cepat retak, lot tertolak salah kaprah di QC, dan biaya membengkak.</li>
    <li>Tindakan koreksi melalui revisi <em>drawing callout</em> sesuai standar MPIF 35.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas target realistis vs mustahil; koreksi kekerasan tampak (MPIF 43) vs mikro (MPIF 51).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit forensik atas gambar kerja bermasalah: tandai setiap tuntutan yang melampaui plafon tekan tunggal, ubah persyaratan kekerasan menjadi dua metrik terpisah (makro + mikro), dan perbaiki radius/land ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: merevisi catatan "60 HRC" menjadi "kekerasan tampak min. 32 HRC (MPIF 43); kekerasan mikro martensit min. 650 HV (MPIF 51)" menyelesaikan sengketa penolakan lot antara pemasok dan departemen QC. Latihan: tulis tiga koreksi wajib pada gambar yang meminta sudut tajam 90° di antara bahu poros tipis dan flens tebal. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx).</p>
  <h4>Batas Cakupan</h4><p>Kasus edukatif sintesis berdasarkan pola kegagalan umum yang terdokumentasi di industri PM.</p>
  <h4>Keterkaitan</h4><p>Merangkum pembelajaran Bab 12, 13, dan 14 menjadi pelajaran pencegahan kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator produksi atau tungku sintering atas spesifikasi gambar kerja yang secara fisik mustahil dicapai press-and-sinter tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Kapan proyek TIDAK boleh memakai metalurgi serbuk</h3></summary>
  <p><strong>Catatan:</strong> Melatih objektivitas rekayasa melalui contoh kasus yang harus dialihkan ke pengecoran, tempa, atau CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria penolakan (<em>kill criteria</em>) secara cepat sebelum menghabiskan waktu untuk desain perkakas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh A: komponen poros struktural besar 18 kg untuk alat berat (melampaui batas tonase press umum).</li>
    <li>Contoh B: braket aluminium prototipe berjumlah 50 unit/tahun (tidak menutup biaya cetakan).</li>
    <li>Contoh C: komponen suspensi keselamatan kritis dengan beban kejut ekstrem tanpa anggaran <em>powder forging</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang batas massa/luas tekan; titik impas Q*; syarat ketangguhan impak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kandidat proyek menggunakan aturan gerbang tolak: jika satu saja dari syarat tonase, volume impas, ketiadaan <em>undercut</em>, atau keamanan beban kejut gagal dan tak dapat dimodifikasi, segera rekomendasikan proses alternatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah katup hidrolik besar berdiameter 350 mm yang hanya diproduksi 200 unit/tahun jelas lebih rasional dibuat lewat pengecoran pasir dan finishing CNC dibanding investasi press-and-sinter raksasa. Latihan: berikan rekomendasi proses terbaik untuk tiga skenario berbeda yang gagal melewati saringan PM. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis biaya lengkap untuk proses manufaktur aditif logam (<em>DMLS/SLM</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi keseimbangan objektif agar pembaca memahami kekuatan maupun batas nyata PM.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan teknologi metalurgi serbuk pada semua jenis komponen hanya karena teknologi tersebut terlihat modern.</p>
  </details>
  <details>
  <summary><h3>F. Proyek sintesis mini: menyusun lembar keputusan kelayakan PM</h3></summary>
  <p><strong>Catatan:</strong> Mengajak pembaca menerapkan seluruh isi buku dalam satu tugas terpadu mengevaluasi kandidat komponen pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan satu berkas evaluasi singkat (<em>feasibility sheet</em>) berisi pilihan material, perkiraan tonase, DFM, dan biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: alasan fungsional pemilihan PM dan daftar fitur yang tidak termasuk tekan langsung.</li>
    <li>Bagian 2: seleksi kode material MPIF awal, target densitas, dan estimasi gaya tekan mesin press.</li>
    <li>Bagian 3: analisis titik impas sederhana serta daftar empat cek kendali mutu kunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Format satu halaman <em>PM Feasibility Sheet</em> (Geometri, Material, Tonase, Ekonomi, Mutu, Risiko).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu komponen logam berukuran genggaman tangan (dari peralatan sekitar atau proyek desain), lalu isi keenam bagian lembar kelayakan secara konsisten menggunakan rumus dan aturan yang telah dipelajari dari Bab 1–16.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaluasi tuas pengunci pintu baja 45 g (volume 300.000/tahun) dapat langsung memetakan FC-0205, gaya tekan ~150 ton, <em>payback</em> cetakan <1 tahun, dan pengecekan <em>green weight</em> + densitas sinter. Latihan: tukar lembar kelayakan dengan rekan untuk melakukan tinjauan kritis (<em>design review</em>) atas asumsi densitas dan toleransinya. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Proyek tingkat pengantar sebagai jembatan kesiapan menuju modul teknis lanjutan Buku 37–39.</p>
  <h4>Keterkaitan</h4><p>Menutup blok studi kasus Bab 17 sebelum penutup peta jalan lanjutan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengisi lembar kelayakan tanpa menyertakan batas asumsi densitas maupun skenario pembanding biaya dari proses non-PM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Teknologi Lanjutan dan Transisi ke Buku Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memperluas cakrawala pembaca ke rumpun teknologi serbuk lanjutan—sambil menjaga batas cakupan ketat agar tidak mengambil alih isi Buku 37, 38, dan 39.</p>
  <details>
  <summary><h3>A. Posisi produksi dan karakterisasi serbuk (rujukan ke Buku 37)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara ringkas mengapa kualitas produk jadi sangat ditentukan oleh ilmu pembuatan serbuk yang dibahas terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topik kunci yang wajib dipelajari pembaca setelah buku pengantar ini terkait bahan baku serbuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kualitatif atomisasi air, atomisasi gas, dan reduksi spons pada bentuk partikel.</li>
    <li>Kaitan bentuk partikel (bulat vs tak beraturan) terhadap densitas tampak, aliran, dan kemampuan tekan.</li>
    <li>Batas cakupan tegas: Buku 36 hanya membahas efek sistemiknya; detail operasional ada di Buku 37.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Atomisasi air/gas; bentuk partikel (sferis vs dendritik/tak beraturan); distribusi ukuran PSD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar pertanyaan transisi menuju Buku 37: metode atomisasi apa yang paling hemat untuk baja struktural vs MIM, dan bagaimana cara mengukur distribusi ukuran partikel secara akurat?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: partikel bulat halus hasil atomisasi gas mengalir sangat baik namun memiliki <em>green strength</em> rendah pada tekan-sinter biasa, sehingga cocok untuk proses lain seperti MIM atau AM. Latihan: petakan tiga topik besar yang Anda perlukan dari Buku 37 untuk memperdalam proyek PM Anda. (Rujukan: German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF)).</p>
  <h4>Batas Cakupan</h4><p>Hanya peta jalan pengantar; seluruh teori atomisasi dan protokol uji aliran adalah cakupan resmi Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas pembagian wilayah antara Buku 36 dan buku tetangga pertamanya, Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Mengulang prosedur karakterisasi aliran dan atomisasi panjang lebar di dalam bab penutup pengantar.</p>
  </details>
  <details>
  <summary><h3>B. Posisi pemadatan dan sintering mendalam (rujukan ke Buku 38)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas transisi menuju ilmu mekanika tekan cetakan kaku serta termodinamika difusi sintering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali topik inti pemrosesan mekanis dan termal yang harus dicari pada Buku 38.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanika gerak <em>punch</em> multi-level, tekan aksi ganda, dan distribusi tekanan dinding die.</li>
    <li>Kinetika sintering <em>solid-state</em> vs <em>liquid-phase</em> serta pengendalian atmosfer <em>dew point</em>.</li>
    <li>Pengenalan singkat rute pemadatan alternatif seperti <em>Cold/Hot Isostatic Pressing</em> (CIP/HIP).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aksi ganda (<em>double-action</em>); sintering fasa cair (LPS); CIP/HIP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan kesenjangan pengetahuan operasional Anda setelah Bab 3 dan 13 menuju Buku 38: bagaimana menghitung rasio kompresi tiap tingkat <em>punch</em> dan mengatur profil suhu tungku?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen berbentuk rumit yang gagal dicapai lewat tekan tunggal sering dipecahkan dengan pemahaman mendalam mengenai kontrol gerak cetakan dan <em>liquid-phase sintering</em> di Buku 38. Latihan: sebutkan dua pertanyaan teknis tentang atmosfer sintering yang perlu dijawab di Buku 38. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan laju difusi kisi maupun parameter operasi mesin press/HIP secara rinci (milik Buku 38).</p>
  <h4>Keterkaitan</h4><p>Mengunci batas cakupan rapi terhadap buku tetangga kedua, Buku 38.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemahaman umum alur 4 tahap di Buku 36 sudah cukup untuk mengoperasikan tungku sintering industri tanpa studi Buku 38.</p>
  </details>
  <details>
  <summary><h3>C. Mengenal <em>Metal Injection Molding</em> / MIM (rujukan ke Buku 39)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan teknologi MIM sebagai jembatan ketika geometri komponen terlalu kompleks untuk press-and-sinter biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara konseptual ceruk aplikasi MIM terhadap tekan-sinter konvensional tanpa memasuki resep proses MIM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip umum penggabungan serbuk logam halus (<20 μm) dengan pengikat polimer untuk cetak injeksi.</li>
    <li>Kemampuan membuat komponen kecil kompleks 3D (dengan <em>undercut</em> dan ulir) berdensitas >95–98%.</li>
    <li>Keterbatasan ukuran dan biaya bahan serbuk halus serta waktu penghilangan pengikat (<em>debinding</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi volume padat (<em>solids loading</em>); tahap <em>debinding</em>; densitas akhir >95% teoretis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis seleksi: pilih press-and-sinter bila geometri 2,5D, massa puluhan gram hingga kilogram, dan biaya super rendah; pertimbangkan MIM (pelajari Buku 39) bila komponen kecil, geometri 3D kompleks, dan volume sangat besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen pengunci jam tangan, engsel kacamata, dan suku cadang medis mini 3D hampir selalu lebih unggul dibuat dengan MIM ketimbang tekan-sinter aksial. Latihan: buat perbandingan singkat 3 baris antara press-and-sinter konvensional dan MIM dari sisi ukuran komponen, kerumitan geometri, serta densitas akhir. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>MIM tidak dibahas secara operasional di buku ini; detail formulasi <em>feedstock</em> dan <em>debinding</em> sepenuhnya berada di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan pemisahan tegas wilayah bahasan Buku 36 terhadap Buku 39.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kaidah desain DFM press-and-sinter aksial untuk merancang komponen cetak injeksi logam (MIM) atau sebaliknya.</p>
  </details>
  <details>
  <summary><h3>D. Sekilas manufaktur aditif logam (AM) berbasis serbuk</h3></summary>
  <p><strong>Catatan:</strong> Memberikan konteks terkini mengenai hubungan antara pencetakan 3D logam (<em>LPBF/Binder Jetting</em>) dengan metalurgi serbuk klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan nilai ekonomis pencetakan 3D logam terhadap press-and-sinter konvensional pada produksi massal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan bahan baku: ketergantungan pada teknologi produksi serbuk atomisasi gas/air.</li>
    <li>Keunggulan AM pada kustomisasi massal, saluran pendingin internal, dan volume prototipe.</li>
    <li>Kelebihan tekan-sinter PM yang tetap jauh lebih cepat dan ekonomis untuk volume ratusan ribu unit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Laser Powder Bed Fusion</em> (LPBF); <em>Binder Jetting</em> (BJT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua jalur dengan dua sumbu: volume produksi tahunan Q dan kebebasan bentuk internal 3D. AM unggul di Q kecil dengan geometri organik, sedangkan PM press-and-sinter unggul di Q besar dengan geometri prismatik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proses <em>Binder Jetting</em> logam modern meminjam langsung konsep <em>debinding</em> dan tungku sintering massal dari industri PM tradisional guna menekan biaya produksi komponen menengah. Latihan: pilih proses antara press-and-sinter PM, MIM, dan AM untuk memproduksi 5 unit <em>bracket</em> satelit berstruktur kisi internal. (Rujukan: ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015)).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan posisi makro semata; parameter laser dan <em>support structure</em> AM tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fondasi PM klasik dengan tren manufaktur digital modern.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pencetakan 3D logam segera menggantikan seluruh lini tekan-sinter otomotif bervolume jutaan unit.</p>
  </details>
  <details>
  <summary><h3>E. Daftar rujukan utama dan panduan belajar mandiri lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengonsolidasikan seluruh sumber otoritatif, standar industri, dan panduan pengembangan kompetensi insinyur PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih referensi lanjutan yang tepat sesuai kebutuhan akademik maupun praktik industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku pegangan induk: ASM Handbook Volume 7 (Powder Metallurgy) sebagai rujukan ensiklopedis.</li>
    <li>Buku teks fundamental: German (1994), Powder Metallurgy Science untuk pemahaman sains proses.</li>
    <li>Dokumen standar dinamis: MPIF Standard 35 serta sumber properti PickPM untuk desain aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Referensi primer akademik; standar industri terkini; sumber uji laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jalur belajar mandiri tiga tingkat: (1) pahami gambaran menyeluruh dari buku ini, (2) dalami standar desain dan pemesanan komponen melalui MPIF Standard 35, lalu (3) lanjutkan ke Buku 37–39 serta ASM Vol. 7 untuk spesialisasi teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat menyusun dokumen penawaran teknis (RFQ) komponen struktural baru, rujuk edisi terbaru MPIF Standard 35 guna memastikan kesesuaian kode paduan dan batas minimum sifat mekanik terkini. Latihan: rangkum tiga kompetensi utama yang telah Anda kuasai dari Bab 1–18 beserta satu topik prioritas yang akan Anda perdalam selanjutnya. (Rujukan: MPIF Standard 35 (2024), Materials Standards for PM Structural Parts, https://www.mpif.org/Resources/Standards.aspx; ASM Handbook, Volume 7: Powder Metallurgy (Samal &amp; Newkirk, 2015); German, R. M. (1994), Powder Metallurgy Science (ed. 2, MPIF); PickPM / MPIF Design Center (2024), Engineering Properties, https://www.pickpm.com/DesignCenter/EngineeringProperties.aspx).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan daftar pustaka duplikat dari luar cakupan pengantar metalurgi serbuk.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan struktur 18 bab Blueprint Buku 36 dengan utuh dan siap produksi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan edisi lama tabel standar material yang sudah ditarik saat menentukan spesifikasi komponen keselamatan kritis.</p>
  </details>
</details>
