<h1>Panel Listrik dan Busbar: Desain dan Proteksi</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN &mdash; Cabang Instalasi, Proteksi, dan Keselamatan Listrik &mdash; Rumpun Instalasi Listrik Rumah dan Gedung &mdash; Berkas <code>Blueprint Buku 14.md</code>.</p>

<p><strong>Tujuan Buku:</strong> Menyediakan cetak biru perancangan, pemilihan komponen, perhitungan termal dan hubung singkat, proteksi lingkungan, penandaan warna fasa, serta verifikasi mutu panel distribusi utama (MDP), panel sub-distribusi (SDP), dan sistem busbar tembaga/aluminium tegangan rendah hingga 1.000 V AC berbasis standar mutakhir IEC 61439, IEC 60947-2, IEC 60529, IEC 60865-1, DIN 43671, dan PUIL 2020 (SNI 0225:2020).</p>

<p><strong>Batas Cakupan:</strong> Panel MDP/SDP; busbar tembaga/aluminium; MCCB/ACB; IP rating panel; busbar sizing; pewarnaan fasa (R-S-T-N-PE). TIDAK membahas panel PLC (dibahas di rumpun Instalasi Industri dan Pusat Kendali Motor (Instalasi, Proteksi, dan Keselamatan Listrik)), tidak merinci desain elektroda pembumian luar panel (dibahas di rumpun Pembumian dan Proteksi Petir), dan tidak mencakup perhitungan detail energi insiden APD arc flash IEEE 1584-2018 (dibahas di rumpun K3 Kelistrikan dan Bahaya Arc Flash).</p>

<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Insinyur kelistrikan, perancang MEP gedung, perakit panel (panel maker), teknisi komisioning, dan mahasiswa teknik elektro yang telah memahami dasar rangkaian AC tiga fasa, hukum Ohm/Kirchhoff, serta simbol diagram satu garis.</p>

<p><strong>Daftar Pustaka &amp; Standar Utama:</strong></p>
<ul>
  <li>IEC. (2020). <em>IEC 61439-1:2020 (Ed. 3.0 incl. COR1:2021 &amp; COR2:2023) &mdash; Low-voltage switchgear and controlgear assemblies &ndash; Part 1: General rules</em>. Geneva: International Electrotechnical Commission. https://webstore.iec.ch/en/publication/32338</li>
  <li>IEC. (2020). <em>IEC 61439-2:2020 (Ed. 3.0) &mdash; Low-voltage switchgear and controlgear assemblies &ndash; Part 2: Power switchgear and controlgear assemblies</em>. Geneva: International Electrotechnical Commission.</li>
  <li>IEC. (2024). <em>IEC 60947-2:2024 (Ed. 6.0) &mdash; Low-voltage switchgear and controlgear &ndash; Part 2: Circuit-breakers</em>. Geneva: International Electrotechnical Commission. https://www.iecee.org/certification/iec-standards/iec-60947-22024</li>
  <li>IEC. (2019). <em>IEC 60898-1:2015+A1:2019 &mdash; Circuit-breakers for overcurrent protection for household and similar installations</em>. Geneva: International Electrotechnical Commission.</li>
  <li>IEC. (2013). <em>IEC 60529:1989+AMD1:1999+AMD2:2013 CSV (Ed. 2.2) &mdash; Degrees of protection provided by enclosures (IP Code)</em>. Geneva: International Electrotechnical Commission. https://webstore.iec.ch/en/publication/2452</li>
  <li>IEC. (2011). <em>IEC 60865-1:2011 (Ed. 3.0) &mdash; Short-circuit currents &ndash; Calculation of effects &ndash; Part 1: Definitions and calculation methods</em>. Geneva: International Electrotechnical Commission. https://webstore.iec.ch/en/publication/3729</li>
  <li>IEC. (2026). <em>IEC TS 61641:2026 &mdash; Internal arc-fault protection of low-voltage switchgear and controlgear assemblies in accordance with the IEC 61439 series</em>. Geneva: International Electrotechnical Commission.</li>
  <li>IEC. (2020). <em>IEC TS 63107:2020 &mdash; Integration of internal arc-fault mitigation systems in power switchgear and controlgear assemblies (PSC-Assemblies)</em>. Geneva: International Electrotechnical Commission.</li>
  <li>Badan Standardisasi Nasional (BSN). (2020). <em>SNI 0225:2020 &mdash; Persyaratan Umum Instalasi Listrik (PUIL) 2020</em>. Jakarta: BSN.</li>
  <li>DIN. <em>DIN 43671 &mdash; Copper busbars; design for continuous current</em> &amp; <em>DIN 43673 &mdash; Drilled holes for busbar connections</em>. Berlin: Deutsches Institut f&uuml;r Normung.</li>
  <li>Copper Development Association &amp; IEC TR 60890. <em>A method of temperature-rise verification of low-voltage switchgear and controlgear assemblies by calculation</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Arsitektur Sistem Panel MDP, SDP, dan Hirarki Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan struktur bertingkat distribusi tegangan rendah dari gardu trafo menuju beban akhir gedung, membatasi fungsi Main Distribution Panel (MDP), Sub Distribution Panel (SDP), serta relasi pembumian dasar sebelum masuk ke standar rakitan.</p>

  <details>
  <summary><h3>A. Kedudukan MDP, SDP, dan panel cabang dalam gedung</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan fungsi antar-lapisan panel distribusi untuk kejelasan tanggung jawab proteksi dan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan jalur daya tiga fasa dari transformator distribusi melewati MDP, SDP, hingga panel cabang berdasarkan fungsi isolasi dan kapasitas arus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran MDP sebagai simpul penerimaan utama dari sekunder trafo 20 kV/400 V</li>
    <li>Pembagian beban lantai atau zona gedung melalui SDP bertingkat</li>
    <li>Penempatan panel akhir (final distribution board) dekat pusat beban lampu dan kotak kontak</li>
    <li>Pengaruh jarak vertikal shaft riser terhadap susut tegangan feeder</li>
    <li>Sumber: IEC 61439-1:2020 klausul 3.1 tentang definisi rakitan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MDP (Main Distribution Panel) ialah rakitan hubung bagi utama penerima daya total gedung; SDP (Sub Distribution Panel) menerima pengumpan dari MDP untuk mendistribusikan ke sub-zona; InA menyatakan arus pengenal rakitan (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar beban per lantai, jumlahkan daya nyata terpasang dalam kVA, lalu kelompokkan beban esensial dan non-esensial. Tetapkan arus nominal pengumpan memakai I = S / (√3 × Ue) dengan Ue = 400 V fasa-fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung perkantoran 4 lantai memiliki beban lantai 1 sebesar 120 kVA dan lantai 2–4 masing-masing 90 kVA (total 390 kVA). Pada 400 V tiga fasa, arus nominal total I = 390.000 / (1,732 × 400) = 562,9 A, sehingga MDP dirancang dengan busbar minimal 800 A. Latihan: Tentukan pembagian arus SDP untuk 3 lantai dengan beban masing-masing 75 kVA pada 400 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi arus gangguan hubung singkat gardu induk maupun panel PLC otomasi industri yang berada di rumpun Instalasi Industri dan Pusat Kendali Motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Bab 1 Subbab B (faktor keserempakan) serta Bab 2 mengenai regulasi rakitan IEC 61439.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan beban penerangan, motor pompa, dan stop kontak pada satu MCB tunggal tanpa pengelompokan SDP sehingga gangguan lokal memutus seluruh lantai.</p>
  </details>

  <details>
  <summary><h3>B. Faktor keserempakan (RDF) dan kapasitas arus pengenal rakitan</h3></summary>
  <p><strong>Catatan:</strong> Penentuan arus beban nyata pada rakitan panel ketika seluruh sirkuit tidak bekerja penuh serempak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung Rated Diversity Factor (RDF) serta membedakan arus pengenal sirkuit masuk (InA) dari arus pengenal tiap cabang (Inc).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep RDF menurut IEC 61439-1:2020 Tabel 101 untuk jumlah sirkuit keluar</li>
    <li>Perbedaan arus beban serentak (IB) terhadap penjumlahan aritmetis arus MCB/MCCB</li>
    <li>Pencegahan kelebihan ukuran panel (oversizing) maupun pemanasan berlebih</li>
    <li>Pengaruh beban kontinu seperti chiller, UPS, dan penerangan darurat</li>
    <li>Sumber: IEC 61439-1:2020 bagian 5.3 dan 5.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RDF (Rated Diversity Factor) ialah faktor pengali tanpa satuan (0 < RDF ≤ 1) yang ditetapkan pabrikan terhadap Inc seluruh sirkuit keluar yang dapat dibebani bersamaan; Inc adalah arus pengenal satu sirkuit keluar (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan I_rakitan ≥ Σ(Inc,i × RDF) untuk rakitan homogen, atau pisahkan beban kontinu (faktor 1,0) dari beban intermiten (misal RDF 0,7 untuk 6–9 sirkuit). Pastikan kenaikan suhu tetap di bawah batas uji desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SDP mempunyai 8 sirkuit keluar masing-masing Inc = 63 A (jumlah aritmetis 504 A). Bila pabrikan menyatakan RDF = 0,7 untuk kelompok 6–9 sirkuit, arus beban simultan desain adalah 504 × 0,7 = 352,8 A. Latihan: Hitung arus desain SDP dengan 4 sirkuit 100 A (RDF = 0,8) ditambah 1 sirkuit UPS kontinu 125 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk rakitan distribusi tegangan rendah hingga 1.000 V AC; analisis beban statistik utilitas tegangan menengah tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai keluaran daya dari Subbab A dan menjadi masukan bagi perhitungan ukuran busbar di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan RDF dengan faktor daya (cos φ) atau menerapkan RDF rendah pada pengumpan beban kontinu 24 jam seperti server room.</p>
  </details>

  <details>
  <summary><h3>C. Topologi pengumpan tunggal, ganda, dan bus-coupler</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan konfigurasi suplai MDP untuk menyeimbangkan biaya investasi dan kontinuitas layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih arsitektur single-feeder, dual-feeder dengan interlocking, atau split-bus dengan bus-coupler sesuai kebutuhan keandalan bangunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi radial tunggal untuk bangunan komersial standar</li>
    <li>Skema dua sumber PLN-Genset dengan interlock mekanis dan elektris (ATS/AMF)</li>
    <li>Arsitektur dua trafo dengan bus-coupler terbuka normal (N/O) untuk rumah sakit dan data center</li>
    <li>Dampak penutupan paralel sesaat terhadap kenaikan arus hubung singkat busbar</li>
    <li>Sumber: IEC 60364-1 dan praktik desain distribusi gedung IEC 61439-2:2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bus-coupler adalah pemutus sirkuit penghubung antara dua seksi busbar utama; interlock ialah mekanisme pengunci yang mencegah dua sumber tak sinkron terhubung paralel ke satu busbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga parameter: toleransi waktu padam (s), arus hubung singkat saat paralel Ik_paralel ≈ Ik1 + Ik2, serta ketersediaan ruang panel. Bila sumber tidak disinkronkan, terapkan logika 2-dari-3 (dua incoming dan satu coupler tidak pernah tertutup bersamaan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua trafo masing-masing berkapasitas 1.000 kVA dengan arus hubung singkat sekunder Ik1 = Ik2 = 24 kA menyuplai MDP split-bus. Jika bus-coupler dioperasikan normal terbuka, kapasitas pemutus feeder cukup 36 kA; bila diizinkan paralel, arus gangguan naik menjadi ~48 kA sehingga memerlukan breaker 50 kA. Latihan: Tentukan konfigurasi interlock mekanis untuk sistem PLN–Genset–Coupler.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci pemrograman PLC atau logika SCADA untuk transfer otomatis; kendali berbasis PLC dibahas di rumpun Instalasi Industri dan Pusat Kendali Motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur MDP di Subbab A dengan pemilihan rating ACB pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan skenario penutupan bus-coupler secara paralel saat perawatan sehingga rating Icu breaker cabang tidak memadai.</p>
  </details>

  <details>
  <summary><h3>D. Konfigurasi pembumian TN-S, TN-C-S, dan TT pada busbar netral-PE</h3></summary>
  <p><strong>Catatan:</strong> Penataan busbar netral (N), pembumian proteksi (PE), dan penghantar PEN di dalam panel utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggambar koneksi fisik busbar N dan PE serta ikatan ekuipotensial utama pada sistem TN-S, TN-C-S, dan TT sesuai PUIL 2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan penuh busbar N dan PE pada sistem TN-S sepanjang instalasi gedung</li>
    <li>Titik pemisahan tunggal (MEN/PEN split) pada MDP untuk skema TN-C-S</li>
    <li>Isolasi busbar N dari badan panel dan elektroda tanah terpisah pada skema TT</li>
    <li>Persyaratan luas penampang busbar PE menurut IEC 61439-1:2020 Tabel 5</li>
    <li>Sumber: SNI 0225:2020 (PUIL 2020) dan IEC 60364-4-41</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>N (Neutral) adalah penghantar titik bintang trafo berarus kerja; PE (Protective Earth) adalah penghantar proteksi tanpa arus beban normal; PEN ialah gabungan keduanya sebelum titik pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi jenis sistem suplai dari utilitas. Pada TN-S, sambungkan busbar PE langsung ke badan panel dan terminal pembumian utama, sedangkan busbar N dipasang pada isolator. Pada TN-C-S, sediakan tautan lepas-pasang (removable link) tunggal di MDP untuk memisahkan PEN menjadi N dan PE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk busbar fasa tembaga berpenampang S_ph = 400 mm², menurut aturan pendekatan penampang PE minimum ≥ S_ph / 2 = 200 mm² untuk S_ph > 35 mm². Latihan: Gambarkan letak jumper penghubung N–PE yang benar pada panel MDP TN-C-S dan jelaskan mengapa SDP hilir dilarang memiliki jumper tambahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran tahanan jenis tanah dan desain elektroda batang di luar panel dibahas di rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan proteksi arus gangguan tanah di Bab 13 dan pewarnaan biru serta hijau-kuning di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kembali busbar N dan PE di SDP lantai sehingga arus beban kembali mengalir melalui jalur struktur baja gedung dan memicu tripping liar RCD.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi diagram satu garis (SLD) dengan spesifikasi panel</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan diagram satu garis menjadi jadwal beban, daftar material (BOM), dan parameter uji panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengekstrak seluruh parameter wajib panel MDP/SDP dari SLD ke dalam lembar spesifikasi teknis pabrikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan kode breaker, frame size, trip unit, dan rating kA dari SLD</li>
    <li>Kesesuaian data rasio CT, kelas akurasi meter, dan kapasitas SPD</li>
    <li>Penyelarasan ukuran kabel masuk-keluar dengan ruang terminasi (gland plate)</li>
    <li>Verifikasi konsistensi penomoran sirkuit dan label daya terpasang</li>
    <li>Sumber: IEC 61439-1:2020 klausul 6 tentang informasi rakitan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SLD (Single-Line Diagram) adalah representasi skematis tiga fasa dalam satu garis tunggal; BOM (Bill of Materials) adalah daftar terinci seluruh komponen aktif dan pasif di dalam rakitan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks verifikasi 5 kolom: ID sirkuit, beban/tujuan, gawai proteksi (Ir/In/Icu), penampang kabel/busbar, dan tegangan kerja. Cocokkan jumlah kutub (3P vs 4P) dan tipe sistem pembumian sebelum penerbitan gambar kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pengumpan SDP bertuliskan 'MCCB 3P 250AF/200AT, Icu 36 kA, 4x(1x95 mm²) NYY' diterjemahkan menjadi unit MCCB frame 250 A dengan setelan termal 200 A, lugs kabel 95 mm² berjarak aman, dan terminal N tersendiri. Latihan: Periksa SLD panel fiktif yang tidak mencantumkan rating Ics dan jelaskan risiko pengadaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup drafting CAD lanjutan ataupun diagram pengawatan sekunder PLC.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kerangka arsitektur Bab 1 dan menjadi jembatan ke persyaratan dokumentasi IEC 61439-1 di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan SLD ke pembuat panel tanpa mencantumkan suhu ambien ruang panel, tingkat IP, dan bentuk pemisahan internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Standar IEC 61439-1 dan IEC 61439-2 untuk Rakitan Tegangan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan induk dan spesifikasi khusus rakitan hubung bagi daya tegangan rendah (PSC-assemblies), termasuk transisi dari standar lama IEC 60439, klasifikasi kelas kejut listrik, serta batas tanggung jawab pabrikan.</p>

  <details>
  <summary><h3>A. Perbedaan lingkup IEC 61439-1, 61439-2, dan transisi dari IEC 60439</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan hierarki standar rakitan panel tegangan rendah agar dokumen tender bebas rujukan usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan fungsi Bagian 1 (aturan umum) dan Bagian 2 (panel daya/PSC) serta mengidentifikasi perubahan utama terhadap IEC 60439.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghapusan istilah lama TTA (Type Tested Assembly) dan PTTA</li>
    <li>Pengenalan tiga metode verifikasi desain: pengujian, perbandingan, dan penilaian</li>
    <li>Penambahan persyaratan tegangan searah (DC) hingga 1.500 V pada edisi 2020</li>
    <li>Cakupan tegangan pengenal AC tidak melebihi 1.000 V</li>
    <li>Sumber: IEC 61439-1:2020 (Ed. 3.0 incl. COR1:2021 & COR2:2023) dan IEC 61439-2:2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PSC-assembly (Power Switchgear and Controlgear Assembly) ialah rakitan daya untuk instalasi gedung dan industri; TTA/PTTA adalah klasifikasi lama pada IEC 60439 yang sudah dicabut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah dokumen spesifikasi masih menulis 'harus TTA sesuai IEC 60439-1'. Ganti dengan 'Design Verified Assembly sesuai IEC 61439-1:2020 dan IEC 61439-2:2020' disertai daftar 13 item verifikasi yang relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tender rumah sakit, panitia mensyaratkan 'Panel MDP 2.500 A TTA IEC 60439'. Koreksi spesifikasi menjadi PSC-assembly 2.500 A, Ue = 400 V AC, terverifikasi desain menurut IEC 61439-2:2020 edisi 3.0. Latihan: Identifikasi tiga bagian lain dalam seri IEC 61439 (misal Part 3 untuk papan distribusi perumahan DBO).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan secara mendalam IEC 61439-3 (DBO) atau IEC 61439-4 (konstruksi tapak proyek).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan SLD dari Bab 1 menuju pembagian tanggung jawab pabrikan di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kombinasi standar yang bertentangan seperti 'wajib lolos verifikasi desain IEC 61439-1 tanpa bukti hasil uji atau aturan perhitungan yang dapat ditelusuri'.</p>
  </details>

  <details>
  <summary><h3>B. Pembagian tanggung jawab Original Manufacturer dan Assembly Manufacturer</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan peran hukum dan teknis antara pemilik desain sistem panel dan perakit panel lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengklasifikasikan tanggung jawab verifikasi desain dan pengujian rutin antara Original Manufacturer (OM) dan Assembly Manufacturer (AM).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi OM sebagai organisasi yang melakukan verifikasi desain awal</li>
    <li>Peran AM dalam merakit komponen, melakukan pengawatan, dan uji rutin</li>
    <li>Implikasi perubahan merek breaker atau dimensi selungkup oleh AM</li>
    <li>Kewajiban penerbitan pernyataan kesesuaian (declaration of conformity)</li>
    <li>Sumber: IEC 61439-1:2020 klausul 3.10 dan 10–11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Original Manufacturer (OM) merancang dan memverifikasi sistem rakitan; Assembly Manufacturer (AM) bertanggung jawab atas rakitan jadi yang dikirimkan ke pengguna akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit 3 tahap: (1) pastikan AM memiliki lisensi atau instruksi resmi OM, (2) periksa apakah ada substitusi gawai proteksi di luar daftar OM, (3) verifikasi laporan uji rutin tiap unit yang ditandatangani AM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel maker lokal (AM) menggunakan sistem busbar berlisensi dari pabrikan global (OM). Jika AM mengganti MCB cabang dengan merek berbeda yang punya rugi daya lebih tinggi 20%, AM wajib melakukan verifikasi ulang kenaikan suhu dan hubung singkat untuk bagian yang diubah. Latihan: Tentukan pihak yang bertanggung jawab apabila baut busbar kendur saat pengiriman.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek kontrak hukum komersial dan klaim asuransi proyek tidak dibahas di luar batas teknis standar.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi desain dan FAT yang dijelaskan lebih rinci pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sertifikat uji tipe milik OM tetap sah secara otomatis meskipun AM memodifikasi ukuran ventilasi dan tata letak busbar sendiri.</p>
  </details>

  <details>
  <summary><h3>C. Karakteristik tegangan pengenal: Ue, Ui, dan Uimp</h3></summary>
  <p><strong>Catatan:</strong> Penetapan tiga parameter tegangan berbeda yang menentukan isolasi udara dan rambat panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan fungsi tegangan operasional (Ue), tegangan isolasi (Ui), dan tegangan ketahanan impuls (Uimp) pada spesifikasi MDP/SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai tipikal Ue = 400/415 V AC untuk sistem tiga fasa gedung di Indonesia</li>
    <li>Syarat Ui ≥ Ue sebagai acuan jarak rambat dan uji dielektrik</li>
    <li>Pilihan Uimp = 6 kV, 8 kV, atau 12 kV berdasarkan kategori tegangan lebih (OVC I–IV)</li>
    <li>Dampak perbedaan ketinggian instalasi di atas 2.000 mdpl</li>
    <li>Sumber: IEC 61439-1:2020 klausul 5.2 dan Tabel 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ue (rated operational voltage) ialah tegangan kerja fasa-fasa (V); Ui (rated insulation voltage) ialah tegangan acuan uji dielektrik (V); Uimp (rated impulse withstand voltage) ialah puncak impuls petir/switching 1,2/50 μs yang sanggup ditahan (kV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan Ue dari jaringan (400 V AC). Tetapkan Ui ≥ Ue (umumnya 690 V atau 1.000 V untuk MDP). Pilih Uimp berdasarkan posisi rakitan: OVC IV pada pintu masuk gedung biasanya 8 kV untuk sistem 400 V, sedangkan SDP hilir (OVC III) umumnya 6 kV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP menerima suplai langsung dari gardu trafo luar gedung 230/400 V. Nilai rancangan baku ialah Ue = 400 V, Ui = 1.000 V, Uimp = 8 kV. Uji dielektrik frekuensi daya untuk Ui = 1.000 V sesuai tabel standar ialah 2.200 V AC selama 5 detik pada verifikasi desain IEC 61439-1:2020 klausul 10.9.2 (atau 1 detik pada uji rutin klausul 11.9). Latihan: Bandingkan Uimp panel SDP lantai 5 dengan MDP ruang trafo.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pengujian impuls petir tegangan tinggi di laboratorium tidak dirinci secara mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi perhitungan clearance dan creepage pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya satu angka tegangan '400 V' pada spesifikasi panel tanpa membedakan Ui dan Uimp.</p>
  </details>

  <details>
  <summary><h3>D. Kelas proteksi kejut listrik Kelas I dan Kelas II pada rakitan</h3></summary>
  <p><strong>Catatan:</strong> Pembaruan penting edisi 2020 mengenai perlindungan sentuh langsung dan tak langsung pada selungkup panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan konstruksi rakitan Kelas I (pembumian proteksi) dan Kelas II (insulasi ganda/diperkuat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan definisi resmi Kelas I dan Kelas II pada IEC 61439-1:2020</li>
    <li>Kewajiban kontinuitas PE pada seluruh rangka logam terakses untuk Kelas I</li>
    <li>Penggunaan selungkup isolasi penuh atau pelapisan internal untuk Kelas II</li>
    <li>Pengaruh penempatan perangkat logam seperti pegangan pintu dan baut luar</li>
    <li>Sumber: IEC 61439-1:2020 klausul 8.4 dan edisi 3.0 tahun 2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rakitan Kelas I mengandalkan isolasi dasar ditambah koneksi seluruh bagian konduktif terbuka (BKT) ke PE; rakitan Kelas II menggunakan isolasi ganda atau diperkuat tanpa ketergantungan pada penghantar PE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa simbol kotak ganda (Kelas II) atau terminal PE wajib (Kelas I). Untuk Kelas I, verifikasi resistansi jalur antara bagian logam terbuka dan terminal PE utama tidak melebihi 0,1 Ω sesuai prosedur uji rutin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel MDP baja lembaran cat bubuk termasuk Kelas I sehingga pintu berengsel wajib diberi pita tembaga fleksibel ke rangka utama agar kontinuitas PE terjaga. Sebaliknya, kotak distribusi polikarbonat luar ruang dengan penutup baut terisolasi dapat memenuhi Kelas II. Latihan: Identifikasi komponen yang dapat merusak status Kelas II jika dipasang menembus dinding selungkup.</p>
  <h4>Batas Cakupan</h4>
  <p>Proteksi tambahan berbasis gawai arus sisa (RCD) dibahas secara terpisah di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan tata cara pembumian pintu panel di Bab 18 Subbab E dan uji kontinuitas di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecat baut dan permukaan dudukan engsel panel Kelas I hingga memutus jalur kontak logam-ke-logam pembumian proteksi.</p>
  </details>

  <details>
  <summary><h3>E. Persyaratan dokumentasi teknis, pelat nama, dan verifikasi desain</h3></summary>
  <p><strong>Catatan:</strong> Kelengkapan informasi wajib agar panel mudah dioperasikan, diaudit, dan dirawat sepanjang umur pakainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun isi pelat nama (nameplate) panel dan daftar periksa dokumen serah terima sesuai IEC 61439-1:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Atribut wajib pelat nama: nama AM, tipe rakitan, standar acuan, tanggal buat</li>
    <li>Penandaan arus pengenal InA, tegangan Ue, derajat IP, dan tahanan Icw/Ipk</li>
    <li>Dokumen instruksi pemasangan, operasi, dan batas pengangkatan mekanis</li>
    <li>Ketersediaan daftar komponen kritis beserta nomor seri</li>
    <li>Sumber: IEC 61439-1:2020 klausul 6.1–6.2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nameplate ialah label permanen tahan gores/panas pada bagian luar panel; InA adalah arus pengenal total rakitan (A); Ipk adalah arus puncak tahan elektrodinamik (kA peak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat template pelat nama terverifikasi yang minimal memuat: identitas pabrikan, nomor kontrak/seri, standar IEC 61439-2:2020, Ue/Ui/Uimp, frekuensi 50 Hz, InA, RDF, Icw (kA/s), Ipk, sistem pembumian (TN-S/TT), dan IP rating.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel MDP bertuliskan 'InA = 1600 A, Ue = 400 V AC, 50 Hz, Icw = 50 kA / 1 s, IP42, TN-S, Form 3b, IEC 61439-2:2020'. Data ini langsung memberi tahu teknisi batas keamanan energi gangguan sebelum bekerja. Latihan: Perbaiki contoh nameplate yang mencantumkan kA tanpa durasi detik pada nilai Icw.</p>
  <h4>Batas Cakupan</h4>
  <p>Manual operasi peralatan hilir seperti chiller atau elevator berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan verifikasi akhir sebelum pengiriman dalam Bab 19 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak pelat nama di atas stiker kertas biasa yang mudah pudar oleh panas atau uap kimia di ruang mekanikal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bentuk Pemisahan Internal (Form of Internal Separation)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi partisi mekanis di dalam selungkup panel berdasarkan IEC 61439-2:2020 untuk meningkatkan keselamatan teknisi selama inspeksi dan mencegah perambatan gangguan lokal ke busbar utama.</p>

  <details>
  <summary><h3>A. Konsep pemisahan fungsional antara busbar, unit fungsional, dan terminal</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan tiga zona utama di dalam panel sebagai dasar penentuan Form 1 sampai Form 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi batas fisik antara kompartemen busbar, unit fungsional (breaker), dan terminal penghantar eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi unit fungsional (functional unit) dan batas akses operator</li>
    <li>Perbedaan penghalang (barrier) dengan partisi tetap (partition)</li>
    <li>Tujuan operasional: perlindungan sentuh, pencegahan benda jatuh, dan pembatasan busur</li>
    <li>Pengaruh peningkatan Form terhadap kebutuhan ruang dan disipasi panas</li>
    <li>Sumber: IEC 61439-2:2020 klausul 8.101</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barrier melindungi dari kontak langsung dari arah akses biasa; partition memisahkan dua kompartemen berdampingan; functional unit adalah gabungan gawai proteksi dan aksesori untuk satu fungsi sirkuit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tiga pertanyaan desain: (1) apakah busbar perlu dipisahkan dari breaker? (2) apakah antar-breaker perlu dipisahkan? (3) apakah terminal kabel luar perlu dipisahkan? Jawaban ketiganya langsung mengarah ke Form 1, 2, 3, atau 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel ruang trafo dengan banyak teknisi yang rutin menambah kabel feeder baru saat panel beroperasi, pemisahan terminal eksternal wajib diterapkan agar kabel tidak terjatuh ke busbar hidup. Latihan: Petakan tiga zona internal pada gambar tampak depan sebuah SDP 600 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian ledakan busur api internal secara penuh (dibahas khusus pada Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti klasifikasi PSC-assembly di Bab 2 dan menentukan detail Form 1–4 pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pintu luar panel tertutup rapat sudah memenuhi konsep pemisahan internal untuk pekerjaan pemeliharaan bertegangan.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan Form 1 dan Form 2 (2a serta 2b) untuk panel distribusi ringan</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi ekonomis untuk SDP lantai dan panel perumahan/komersial kecil yang dapat dipadamkan saat perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan Form 1 (tanpa pemisahan), Form 2a, dan Form 2b beserta konsekuensi perawatan dan biayanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Form 1: seluruh busbar, breaker, dan terminal berada pada satu ruang bersama</li>
    <li>Form 2a: pemisahan busbar dari unit fungsional, terminal tidak dipisahkan dari busbar</li>
    <li>Form 2b: pemisahan busbar dari unit fungsional dan dari terminal eksternal</li>
    <li>Keunggulan sirkulasi udara dan kemudahan pengawatan pada Form 1–2</li>
    <li>Sumber: IEC 61439-2:2020 Tabel 104</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Form 2a memisahkan busbar utama dengan penutup, tetapi terminal keluar masih berbagi sisi dengan busbar; Form 2b menambahkan penyekat sehingga terminal keluar terisolasi dari busbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Form 1 bila panel berukuran kecil (< 250 A) dan pemadaman total selama servis dapat diterima. Gunakan Form 2b apabila teknisi perlu membuka pintu untuk memeriksa kencang baut terminal keluar tanpa bahaya tersentuh langsung batang busbar utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP penerangan kantor berdaya 100 A memakai Form 2b dengan pelat akrilik polikarbonat transparan di depan busbar sisir tembaga. Teknisi dapat memeriksa kabel NYM keluar sementara busbar belakang tetap terlindungi. Latihan: Jelaskan mengapa Form 2a jarang dipilih untuk gedung bertingkat modern.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan untuk MDP berkapasitas besar atau fasilitas kritis dengan tuntutan uptime tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan awal bagi pemisahan menengah Form 3 di Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai penutup busbar berbahan akrilik tipis yang mudah retak saat dikencangkan bautnya atau tidak tahan panas 90 °C.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan Form 3 (3a serta 3b) untuk keandalan layanan gedung komersial</h3></summary>
  <p><strong>Catatan:</strong> Standar populer untuk MDP dan SDP utama gedung perkantoran, hotel, dan pusat perbelanjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang pembagian sel kompartemen breaker pada Form 3a dan Form 3b serta mengatur jalur kabel keluarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Form 3a: busbar dipisahkan dari breaker, antar-breaker terpisah, terminal bersama busbar</li>
    <li>Form 3b: busbar dipisahkan dari breaker, antar-breaker terpisah, terminal terpisah dari busbar</li>
    <li>Penggunaan pelat baja berlapis atau partisi isolasi fenolik antar-MCCB</li>
    <li>Akses inspeksi beban cabang tanpa mengganggu unit fungsional bersebelahan</li>
    <li>Sumber: IEC 61439-2:2020 Tabel 104</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Form 3b memberikan sekat di tiga arah utama: busbar terpisah dari unit fungsional, setiap unit fungsional terpisah satu sama lain, dan terminal kabel keluar terpisah dari ruang busbar (walau terminal antar-sirkuit tidak selalu disekat terpisah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan tiap MCCB dalam kompartemen atau pelat penutup individual. Tempatkan saluran kabel keluar di kompartemen samping terpisah (cable alley) yang terhalang dari ruang busbar belakang dengan pelat partisi baja ≥ 1,5 mm atau isolasi setara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP mal berkapasitas 1.250 A mengadopsi Form 3b. Ketika satu MCCB 250 A penyuplai eskalator mengalami kerusakan, panel bagian tersebut dapat dibuka dan diganti tanpa bahaya percikan busur menjalar langsung ke MCCB di sebelahnya. Latihan: Identifikasi komponen sekat tambahan yang membedakan Form 3b dari Form 2b.</p>
  <h4>Batas Cakupan</h4>
  <p>Pekerjaan terminasi kabel pada satu feeder dalam kondisi feeder tetangga hidup tetap membutuhkan perlindungan lebih lanjut pada Form 4.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke tingkat pemisahan tertinggi Form 4 di Subbab D dan syarat IPXXB di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan celah besar di sekitar lubang lintasan kabel pada partisi Form 3b sehingga benda jatuh seperti mur masih bisa masuk ke ruang busbar.</p>
  </details>

  <details>
  <summary><h3>D. Pemisahan Form 4 (4a serta 4b) untuk kontinuitas pasokan kritis</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur proteksi maksimum bagi rumah sakit, pusat data, dan fasilitas infrastruktur vital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan penempatan terminal di dalam kompartemen unit (Form 4a) dan kotak terminal eksternal tersendiri (Form 4b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Form 4a: terminal untuk penghantar luar berada di dalam kompartemen unit fungsional yang sama</li>
    <li>Form 4b: terminal penghantar luar ditempatkan di ruang terminal tersendiri untuk setiap sirkuit</li>
    <li>Kelebihan Form 4b untuk terminasi kabel aman saat seluruh panel aktif</li>
    <li>Konsekuensi peningkatan dimensi lebar/kedalaman serta kebutuhan pendinginan aktif</li>
    <li>Sumber: IEC 61439-2:2020 klausul 8.101 dan Tabel 104</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Form 4 adalah pemisahan internal tertinggi dalam IEC 61439-2 di mana busbar, unit fungsional, dan terminal penghantar eksternal masing-masing dipisahkan satu sama lain untuk tiap sirkuit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk panel data center Tier III/IV atau ruang operasi rumah sakit, rancang kompartemen modular berlaci (withdrawable) dengan kotak terminal belakang individual (Form 4b). Hitung ulang volume selungkup dan naikkan faktor derating termal akibat berkurangnya konveksi bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP utama 3.200 A pada fasilitas data center menggunakan Form 4b dengan penutup individu pada tiap terminal lug kabel 240 mm². Saat penambahan server baru memerlukan penyambungan feeder cadangan, tim dapat mengakhiri kabel di kotak terminal terisolasi tanpa memadamkan beban utama. Latihan: Bandingkan kelebihan operasional Form 4b vs biaya ruang lantai terhadap Form 3b.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain rakitan switchgear tegangan menengah (MV > 1.000 V AC).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan ruang kabel dan manajemen termal di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan spesifikasi Form 4b tanpa menghitung ulang kenaikan suhu internal kompartemen tertutup rapat sehingga breaker mengalami derating dini.</p>
  </details>

  <details>
  <summary><h3>E. Syarat IPXXB pada kompartemen bertegangan menurut IEC 61439-2:2020</h3></summary>
  <p><strong>Catatan:</strong> Ketentuan baru edisi 3.0 mengenai pencegahan sentuh jari pada bagian hidup di belakang partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memverifikasi bahwa setiap bukaan atau celah partisi pada panel dengan Form > 1 memenuhi tingkat perlindungan minimum IPXXB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban baru IEC 61439-2:2020 bagi seluruh bagian tetap hidup saat unit dimatikan</li>
    <li>Pengertian jari uji standar berdiameter 12 mm dan panjang 80 mm (IPXXB)</li>
    <li>Area kritis: terminasi sisi masuk breaker, bukaan busbar vertikal, dan penutup engsel</li>
    <li>Perbedaan perlindungan benda padat depan (IP2X/IPXXB) vs penutup atas (IP4X/IPXXD)</li>
    <li>Sumber: IEC 61439-2:2020 klausul 8.101 dan IEC 60529:1989+AMD2:2013</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IPXXB menandakan perlindungan terhadap masuknya jari uji artikulasi (Ø 12 mm, panjang 80 mm) agar tidak mencapai jarak udara berbahaya atau menyentuh bagian bertegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat unit fungsional dibuka untuk inspeksi, periksa semua permukaan yang tetap terhubung ke busbar suplai menggunakan jari uji standar. Pasang penutup terminal (terminal shroud) atau karet penutup celah (grommet) bila terdapat bukaan lebih besar dari 12 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP Form 3b, sebuah MCCB 400 A telah diposisikan OFF untuk penggantian kabel keluar. Namun terminal atasnya masih terhubung ke busbar utama 400 V. Menurut IEC 61439-2:2020, terminal atas tersebut wajib terlindung minimal IPXXB dengan penutup isolasi yang kokoh. Latihan: Evaluasi celah 15 mm di sekitar lengan pemutus yang terpasang pada partisi baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi IP selungkup luar panel terhadap debu dan semprotan air dibahas tuntas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan pemisahan internal Bab 3 dengan keamanan fisik uji rutin Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan terminal suplai di sisi atas breaker terbuka tanpa shroud meskipun pintu kompartemen luar telah dilabeli 'Form 3b'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Material Busbar: Tembaga ETP vs Aluminium Paduan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan sifat fisik, listrik, mekanis, korosi, dan perlakuan permukaan batang penghantar tembaga Cu-ETP serta aluminium paduan 6101 sebagai komponen utama penyalur arus di dalam MDP dan SDP.</p>

  <details>
  <summary><h3>A. Sifat listrik dan konduktivitas tembaga Cu-ETP dibandingkan aluminium 6101</h3></summary>
  <p><strong>Catatan:</strong> Analisis dasar kemampuan hantar arus berbasis resistivitas dan koefisien suhu kedua logam utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung resistansi DC per meter busbar tembaga dan aluminium pada suhu kerja serta menjelaskan rasio luas penampang ekuivalen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas tembaga Cu-ETP (~58 MS/m atau ~100% IACS) pada 20 °C</li>
    <li>Konduktivitas aluminium paduan 6101 (~35 MS/m atau ~61% IACS) pada 20 °C</li>
    <li>Perubahan resistivitas terhadap kenaikan suhu operasi (α_Cu ≈ 0,00393/°C, α_Al ≈ 0,00403/°C)</li>
    <li>Perbandingan kebutuhan luas penampang aluminium (~1,6 kali tembaga untuk rugi sama)</li>
    <li>Sumber: DIN 43671 dan EN 13601 / EN 755-2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cu-ETP (Electrolytic Tough Pitch Copper) ialah tembaga kemurnian ≥ 99,90% (ρ_20 ≈ 1,724 × 10⁻⁸ Ω·m); Al 6101 ialah aluminium paduan khusus busbar (ρ_20 ≈ 2,86 × 10⁻⁸ Ω·m); α adalah koefisien suhu resistivitas (K⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung resistansi DC pada suhu kerja Tc memakai R_dc(Tc) = [ρ_20 × (1 + α(Tc − 20))] / A, dengan A dalam m². Untuk rugi daya Joule yang setara (I²R sama), rasio luas penampang yang dibutuhkan adalah A_Al / A_Cu ≈ ρ_Al / ρ_Cu ≈ 1,66.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar sepanjang 1 m berpenampang 60 × 10 mm² (A = 600 mm² = 6 × 10⁻⁴ m²) pada 85 °C. Untuk Cu-ETP: R = [1,724×10⁻⁸ × (1 + 0,00393 × 65)] / (6×10⁻⁴) = 36,1 μΩ/m. Untuk Al 6101: R ≈ 60,2 μΩ/m (sekitar 1,67× lebih besar). Latihan: Hitung penampang busbar aluminium agar memiliki resistansi DC sama dengan batang tembaga 80 × 10 mm².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konduktor paduan super atau busbar berpendingin cair khusus laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data material masukan untuk perhitungan termal Bab 5 dan ketahanan hubung singkat Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tabel daya hantar arus (KHA) kabel tembaga PVC langsung dengan busbar tembaga telanjang tanpa mempertimbangkan perbedaan pendinginan dan suhu batas.</p>
  </details>

  <details>
  <summary><h3>B. Sifat mekanis, kekuatan luluh, dan modulus elastisitas pada beban gangguan</h3></summary>
  <p><strong>Catatan:</strong> Kemampuan logam menahan gaya lentur elektrodinamik tanpa mengalami deformasi permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan tegangan luluh (Rp0,2) dan modulus elastisitas (E) kedua material untuk evaluasi ketahanan hubung singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tegangan luluh Cu-ETP temper setengah keras (R250: Rp0,2 ≈ 200 MPa) dan lunak</li>
    <li>Tegangan luluh aluminium 6101-T6 (Rp0,2 ≈ 170–200 MPa) dibanding Al murni</li>
    <li>Modulus elastisitas Cu (~110–120 GPa) vs Al (~69–70 GPa) terhadap lendutan</li>
    <li>Risiko mulur (creep) dan pelunakan termal bila suhu melebihi batas temper</li>
    <li>Sumber: IEC 60865-1:2011 dan datasheet material EN 13601</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rp0,2 ialah tegangan luluh pada regangan plastis 0,2% (MPa); E adalah modulus elastisitas Young (GPa); creep adalah deformasi plastis lambat di bawah tekanan baut jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tegangan lentur puncak saat gangguan (σm) terhadap batas izin material sesuai IEC 60865-1 (σ_adm = q × Rp0,2 dengan faktor penampang plastis q). Modulus E lebih rendah pada aluminium berarti defleksi mekanis lebih besar dan frekuensi resonansi bergeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bentang tumpuan 600 mm yang menerima gaya gangguan sama, batang aluminium (E = 69 GPa) melendut sekitar 115 / 69 ≈ 1,67 kali lebih besar dibandingkan batang tembaga berpenampang identik. Latihan: Mengapa aluminium murni 1350 jarang dipilih untuk busbar MDP berarus gangguan > 50 kA?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan elemen hingga (FEA) non-linier tidak menjadi cakupan utama subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan parameter kekuatan material yang dipakai langsung pada persamaan lentur Bab 7 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai Rp0,2 tembaga temper keras (hard-drawn) untuk perhitungan padahal di lapangan yang dipasang adalah tembaga anil lunak.</p>
  </details>

  <details>
  <summary><h3>C. Massa jenis, rasio massa-terhadap-arus, dan efisiensi struktur rakitan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi bobot panel, kemudahan instalasi di gedung tinggi, dan analisis biaya material total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung penghematan berat dan implikasi logistik ketika beralih dari busbar tembaga ke aluminium pada arus yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Massa jenis tembaga (8,96 g/cm³) dibandingkan aluminium (2,70 g/cm³)</li>
    <li>Pengurangan berat total batang penghantar sekitar 50% pada kapasitas arus setara</li>
    <li>Dampak pada kekuatan rangka penopang, engsel pintu, dan pengangkutan elevator proyek</li>
    <li>Perbandingan ruang panel akibat lebar batang aluminium yang lebih besar</li>
    <li>Sumber: Copper Development Association dan Aluminium Association</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa spesifik untuk konduktansi setara = (ρ_mass,Al × A_Al) / (ρ_mass,Cu × A_Cu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung massa per meter m = ρ_mass × A × L. Untuk beban arus sama (misal A_Al ≈ 1,65 × A_Cu), rasio berat aluminium terhadap tembaga = (2,70 × 1,65) / 8,96 ≈ 0,50 (aluminium kira-kira setengah berat tembaga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar 3 fasa + N sepanjang 3 m berpenampang tembaga 100 × 10 mm² memiliki volume 12.000 cm³ dan massa 12.000 × 8,96 = 107,5 kg. Batang aluminium setara (misal 160 × 10 mm²) bermassa 19.200 × 2,70 = 51,8 kg (hemat 55,7 kg). Latihan: Evaluasi apakah selisih biaya rangka dan ruang panel menguntungkan aluminium pada gedung dengan lebar ruang MDP terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fluktuasi harga komoditas pasar harian tidak dimodelkan dalam rumus permanen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan desain awal sebelum menentukan dimensi akhir busbar di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penambahan lebar panel akibat penampang aluminium yang lebih besar sehingga ruang gerak teknisi di depan MDP menjadi sempit.</p>
  </details>

  <details>
  <summary><h3>D. Korosi galvanik pada sambungan tembaga-aluminium dan pelapisan bimetallic</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan degradasi sambungan akibat perbedaan potensial elektrokimia di lingkungan lembap Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mekanisme korosi galvanik Cu–Al dan menentukan solusi penyambungan aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan potensial elektrokimia tembaga dan aluminium (ΔE > 0,6 V)</li>
    <li>Peran uap air/kondensasi sebagai elektrolit pemicu oksidasi aluminium</li>
    <li>Penggunaan pelat atau ring bimetallic (Cu-Al clad) dan pelapisan timah</li>
    <li>Aplikasi pasta inhibitor oksidasi (contact grease) pada sambungan aluminium</li>
    <li>Sumber: IEEE / IEC praktik sambungan listrik tegangan rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Korosi galvanik ialah pelarutan anoda (aluminium) saat berkontak langsung dengan katoda (tembaga) di hadapan elektrolit lembap; Al₂O₃ ialah lapisan oksida aluminium yang bersifat isolator listrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti aturan tiga lapis untuk sambungan Cu–Al: (1) bersihkan permukaan aluminium dengan sikat baja tahan karat dari oksida tepat sebelum dirakit, (2) olesi tipis pasta anti-oksidasi netral, (3) sisipkan pelat perantara bimetallic (Al menghadap Al, Cu menghadap Cu) atau gunakan pelapisan timah penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghubungkan langsung lug kabel tembaga ke busbar aluminium telanjang di ruang basement lembap menyebabkan peningkatan resistansi kontak dan pemanasan lokal hingga melampaui 120 °C dalam beberapa tahun. Penambahan washer bimetallic Cu-Al dan heat-shrink penyegel mengatasi celah elektrolit. Latihan: Sebutkan dua jenis pelapis permukaan yang kompatibel untuk menurunkan risiko galvanik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori elektrokimia korosi air laut atau proteksi katodik pipa bawah tanah.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan teknik pengencangan baut dan torsi sambungan di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung langsung busbar aluminium telanjang dengan tembaga telanjang hanya mengandalkan torsi baut tinggi tanpa pelapis timah atau bimetallic.</p>
  </details>

  <details>
  <summary><h3>E. Perlakuan permukaan: pelapisan timah, perak, nikel, dan cat termal</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan lapisan akhir batang penghantar untuk meningkatkan emisivitas termal dan keandalan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan jenis coating busbar yang sesuai untuk area sambungan baut maupun bentang terbuka penukar panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelapisan timah (tin plating) ekonomis untuk mencegah oksidasi dan antarmuka Cu-Al</li>
    <li>Pelapisan perak (silver plating) untuk resistansi kontak paling rendah pada arus tinggi</li>
    <li>Pelapisan nikel untuk lingkungan korosif atau bersuhu tinggi</li>
    <li>Pengecatan hitam matte / heat-shrink guna menaikkan emisivitas radiasi (ε ≈ 0,9)</li>
    <li>Sumber: DIN 43671 dan IEC 61439-1:2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Emisivitas (ε) adalah rasio daya radiasi permukaan nyata terhadap benda hitam ideal (0 < ε ≤ 1). Tembaga mengilap memiliki ε ≈ 0,10–0,15, sedangkan permukaan bercat hitam matte atau bersleeve mencapai ε ≈ 0,85–0,95.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan perlakuan area sambungan (wajib berlapis konduktif: timah/perak/nikel, bebas cat) dari bentang tengah batang (dapat dicat matte atau dipasang selubung isolasi). Evaluasi kenaikan kapasitas arus akibat peningkatan radiasi pada Bab 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengecatan hitam matte pada busbar tembaga terbuka di ruang panel meningkatkan pelepasan panas radiasi dan lazim menaikkan rating arus sebesar 10–15% dibandingkan batang mengilap. Namun area kontak baut sepanjang 100 mm di tiap ujung wajib dimasking agar bebas cat. Latihan: Pilih lapisan kontak yang tepat untuk panel gardu di area pabrik pupuk yang mengandung gas amonia.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian ketebalan mikron elektroplating di fasilitas kimia tidak dijelaskan rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data emisivitas permukaan untuk neraca panas Bab 5 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecat atau membungkus seluruh permukaan busbar hingga masuk ke area jepit baut sehingga menciptakan lapisan isolator di titik sambungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perhitungan Ukuran Busbar (Busbar Sizing) dan Keseimbangan Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dasar termodinamika penentuan dimensi batang busbar berdasarkan model standar DIN 43671, faktor koreksi lingkungan, serta susunan paralel dan penghantar netral pada sistem berharmonisa.</p>

  <details>
  <summary><h3>A. Neraca panas tunak: rugi Joule terhadap konveksi dan radiasi</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan fisis mengapa daya hantar arus busbar merupakan fungsi kesetimbangan termal, bukan angka tabel statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menuliskan dan menggunakan persamaan keseimbangan panas konveksi dan radiasi untuk mengevaluasi suhu tunak busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi panas Joule per meter: P_loss = I² × R_ac(Tc)</li>
    <li>Pelepasan panas konveksi alami sebanding dengan (Tc − Ta)^1,25</li>
    <li>Pelepasan panas radiasi Stefan-Boltzmann: σ × ε × A_rad × (Tc,K⁴ − Ta,K⁴)</li>
    <li>Pengaruh batas kenaikan suhu ΔT terminal menurut IEC 61439-1:2020 Tabel 6</li>
    <li>Sumber: DIN 43671 dan IEC 61439-1:2020 klausul 9.2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tc adalah suhu operasi busbar (°C); Ta adalah suhu udara dalam panel (°C); ΔT = Tc − Ta (K); σ = 5,67 × 10⁻⁸ W/(m²·K⁴); S_eff ialah luas permukaan pelepasan panas efektif per meter (m²/m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi tunak terapkan I² R_ac(Tc) = W_conv + W_rad. Untuk perkiraan cepat desain awal pada tembaga tertutup, kepadatan arus (J = I / A) lazim dijaga di kisaran 1,2–1,8 A/mm² sebelum verifikasi termal akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar tembaga 60 × 10 mm² (A = 600 mm²) beroperasi pada I = 1.000 A (J = 1,67 A/mm²) dengan R_ac = 39 μΩ/m pada 80 °C. Rugi panas per meter P_loss = 1000² × 39×10⁻⁶ = 39 W/m. Energi sebesar ini wajib dibuang oleh luas keliling ~0,14 m²/m melalui konveksi dan radiasi agar suhu stabil. Latihan: Hitung rugi panas per meter jika arus naik 20% menjadi 1.200 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis termal transien durasi milidetik saat hubung singkat (dibahas di Bab 7 Subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai R_dc dari Bab 4 dan mendasari perhitungan manajemen termal enklosur di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu ambien luar ruang 30 °C langsung sebagai Ta padahal suhu udara di dalam ruang busbar tertutup telah mencapai 50 °C.</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh orientasi pemasangan vertikal terhadap horizontal pada pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Dampak arah lebar penampang busbar terhadap aliran cerobong konveksi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung perbedaan kapasitas hantar arus busbar yang dipasang tepi vertikal (edge-mounted) dibandingkan datar horizontal (flat-mounted).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan aliran udara ke atas (buoyancy chimney effect) pada sisi lebar vertikal</li>
    <li>Penjebakan lapisan udara panas diam di bawah/atas permukaan batang horizontal</li>
    <li>Faktor koreksi derating sekitar 0,80–0,90 untuk pemasangan horizontal</li>
    <li>Pengaturan jarak vertikal antar-batang agar aliran udara tidak terhalang</li>
    <li>Sumber: DIN 43671 dan panduan Copper Development Association</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi vertikal berarti sisi lebar (b) menghadap ke samping sehingga arah vertikal; orientasi horizontal berarti sisi lebar menghadap ke atas-bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk susunan datar horizontal, kalikan kapasitas rating tabel vertikal standar dengan faktor derating pemasangan horizontal (lazim k_orient ≈ 0,85 tergantung jumlah batang dan jarak). Pastikan tidak ada pelat isolasi rapat langsung di atas busbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar tembaga tunggal 80 × 10 mm² memiliki rating acuan ~1.740 A pada ΔT = 35 K jika dipasang vertikal di udara tenang. Bila dipasang datar horizontal sehingga konveksi terhambat, rating efektif turun menjadi sekitar 1.740 × 0,85 ≈ 1.479 A (perlu verifikasi pabrikan). Latihan: Rancang orientasi busbar utama dan dropper menuju MCCB agar aliran konveksi tetap lancar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan CFD tiga dimensi tidak diuraikan pada subbab pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan pilihan tata letak ruang busbar pada Bab 18 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tiga lapis busbar utama secara datar horizontal di atas panel yang sempit sehingga terjadi akumulasi panas parah pada fasa tengah.</p>
  </details>

  <details>
  <summary><h3>C. Model DIN 43671 dan faktor koreksi suhu ambien serta kenaikan suhu ΔT</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian tabel rating busbar baku agar sesuai dengan iklim tropis Indonesia dan batas suhu isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan faktor koreksi suhu k_temp pada tabel DIN 43671 untuk memperoleh ampacity aktual di dalam selungkup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi referensi DIN 43671: udara ambien 35 °C, suhu konduktor 65 °C (ΔT = 30 K)</li>
    <li>Rumus akar koreksi suhu untuk kondisi ΔT desain berbeda</li>
    <li>Batas kenaikan suhu terminal eksternal (≤ 70 K) dan busbar internal tanpa kontak plastik sensitif</li>
    <li>Penerapan faktor koreksi gabungan: lingkungan, jumlah batang, dan lapisan cat</li>
    <li>Sumber: DIN 43671 (tembaga dan aluminium)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_rated(aktual) = I_ref × k1 × k2 × ...; dengan k_temp ≈ √[(Tc_max − Ta_aktual) / (Tc_ref − Ta_ref)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca I_ref dari tabel DIN 43671 untuk penampang dan jumlah batang. Hitung faktor koreksi suhu k_temp apabila Ta di dalam panel adalah 45 °C atau 50 °C dengan batas Tc_max disesuaikan material penyangga isolator dan sambungan kabel (biasanya 85–90 °C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar tembaga 100 × 10 mm² pada acuan DIN 43671 memiliki I_ref ≈ 1.810 A (Ta = 35 °C, Tc = 65 °C, ΔT = 30 K) atau ~2.110 A pada ΔT = 35 K. Bila Ta internal panel = 50 °C dan batas Tc diizinkan 85 °C (ΔT = 35 K), maka rating pada kondisi ΔT 35 K masih ~2.110 A; namun jika dibatasi ΔT = 25 K (Tc = 75 °C), faktor k_temp = √(25/30) = 0,913. Latihan: Tentukan ukuran busbar untuk 1.600 A pada Ta = 50 °C dengan batas Tc = 80 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Rating yang dihitung secara analitis tetap wajib dikonfirmasi lewat verifikasi uji kenaikan suhu sesuai IEC 61439-1 klausul 10.10.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan derating breaker dan termal enklosur di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka tabel pabrikan yang berbeda basis ΔT (misal ΔT = 30 K vs ΔT = 50 K) seolah-olah keduanya sama.</p>
  </details>

  <details>
  <summary><h3>D. Konfigurasi busbar paralel berjarak dan faktor efisiensi susunan</h3></summary>
  <p><strong>Catatan:</strong> Strategi membagi arus tinggi ke beberapa batang tipis sejajar dibandingkan satu batang tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung ampacity total untuk konfigurasi 2, 3, atau 4 batang paralel per fasa dengan mempertimbangkan celah udara standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi celah udara antar-batang sama dengan tebal batang (s = d)</li>
    <li>Alasan dua batang 100×10 lebih besar ampacity-nya dibanding satu batang 100×20</li>
    <li>Penurunan efisiensi marginal pada batang ke-3 dan ke-4 akibat efek kedekatan</li>
    <li>Pengaruh susunan berjarak terhadap nilai reaktansi induktif panel</li>
    <li>Sumber: DIN 43671 dan IEC 61439-1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>s ialah jarak bersih antar-permukaan batang sejajar (mm); d ialah tebal satu batang (mm); n adalah jumlah batang paralel per fasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan mengalikan rating satu batang secara linier dengan n. Gunakan rasio tabel teruji atau faktor efisiensi tipikal (misal 2 batang ≈ 1,75× hingga 1,85× rating tunggal; 3 batang ≈ 2,3× hingga 2,5×) pada s = d, akibat interaksi radiasi dan efek kedekatan AC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu batang tembaga 100 × 10 mm² vertikal mampu menyalurkan ~1.810 A (ΔT = 30 K). Dengan dua batang sejajar berjarak 10 mm (2×100×10 mm²), kapasitas tidak menjadi 3.620 A melainkan sekitar 3.100–3.250 A pada AC 50 Hz. Latihan: Mengapa tiga batang 80×10 lebih efisien secara massa daripada dua batang 80×15 pada sistem AC 50 Hz?</p>
  <h4>Batas Cakupan</h4>
  <p>Optimalisasi distribusi arus antar-batang menggunakan penghantar kanal-C dibahas di Bab 6 Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembahasan kuantitatif tentang efek kulit dan kedekatan pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk dua batang busbar paralel saling menempel rapat tanpa celah udara sehingga panas terperangkap di sisi dalam.</p>
  </details>

  <details>
  <summary><h3>E. Perhitungan dimensi busbar netral terhadap harmonisa ke-3 dan arus tak seimbang</h3></summary>
  <p><strong>Catatan:</strong> Penentuan ukuran penghantar netral pada gedung modern yang didominasi beban non-linier LED, komputer, dan VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan kapan busbar netral (N) cukup 50% penampang fasa, wajib 100%, atau bahkan melebihi 100% akibat arus harmonisa triplen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan sefasa arus harmonisa orde 3, 9, 15 (triplen) pada penghantar netral</li>
    <li>Batas klasik 50% penampang fasa hanya valid untuk beban linier seimbang</li>
    <li>Kebutuhan busbar N 100% hingga 150% pada gedung IT, perkantoran LED, dan data center</li>
    <li>Pertimbangan proteksi arus lebih pada penghantar netral (breaker 4P)</li>
    <li>Sumber: IEC 60364-5-52 Annex E tentang faktor reduksi harmonisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>THDi adalah distorsi harmonisa arus total (%); Ih3 ialah persentase arus harmonisa orde ke-3 terhadap arus fundamental I1; I_N = 3 × I_h3 (untuk beban non-linier seimbang penuh tiga fasa akibat penjumlahan sefasa harmonisa triplen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika persentase harmonisa ke-3 diketahui, hitung arus netral teoretis I_N ≈ 3 × I_h3. Bila I_N mendekati atau melampaui arus fasa I_L (terjadi saat I_h3 > 33%), wajibkan ukuran busbar netral minimal 100% atau sesuaikan hingga 1,45× beban fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP lantai kantor dengan dominasi catu daya switching (SMPS) dan lampu LED, arus fasa I_L = 400 A dengan kandungan harmonisa ke-3 sebesar 40% (160 A per fasa). Karena ketiga harmonisa ke-3 sefasa, arus pada busbar netral menjadi I_N = 3 × 160 = 480 A (lebih besar dari arus fasa!). Latihan: Tentukan ukuran busbar N untuk beban 600 A dengan I_h3 = 20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Mitigasi harmonisa memakai filter aktif (AHF) dibahas di bidang Sistem Tenaga dan Kualitas Daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran busbar Bab 5 dengan pengukuran True-RMS di Bab 13 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang busbar netral ukuran setengah (50%) di gedung perkantoran modern hanya karena kebiasaan desain beban motor simetris masa lalu.</p>
  </details>

  <details>
  <summary><h3>F. Tabel acuan dimensi busbar tembaga-aluminium untuk desain cepat</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan verifikasi awal pemilihan penampang busbar standar dari arus 250 A hingga 2.500 A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melakukan estimasi awal ukuran batang busbar tembaga atau aluminium untuk proyek MDP/SDP sebelum verifikasi termal penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi rapat arus tipikal panel tertutup (1,2–1,8 A/mm² untuk Cu-ETP)</li>
    <li>Pemilihan profil 30×5, 40×10, 60×10, 80×10, dan 2×100×10 mm²</li>
    <li>Verifikasi cepat rasio penampang ekuivalen aluminium terhadap tembaga</li>
    <li>Penggunaan faktor keamanan untuk ekspansi beban masa depan 20%</li>
    <li>Sumber: DIN 43671 dan Copper Development Association (data ΔT = 35 K)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A_est adalah perkiraan luas penampang minimum awal (mm²); J_desain ialah rapat arus target desain di dalam panel tertutup (A/mm²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung A_est = I_desain / J_desain (dengan J_desain ≈ 1,5 A/mm² untuk tembaga tertutup). Bulatkan ke ukuran batang standar yang tersedia di pasaran lalu verifikasi ulang faktor suhu, efek kulit, dan ketahanan hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk MDP 1.600 A dengan cadangan pertumbuhan 10% (I_desain = 1.760 A), A_est = 1.760 / 1,5 = 1.173 mm². Pilihan standar terdekat ialah dua batang sejajar 60×10 mm² (1.200 mm²) atau satu batang lebar 100×10 mm² bila suhu ruang rendah dan bersirkulasi baik. Latihan: Tentukan opsi ukuran busbar tembaga untuk SDP 630 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel estimasi cepat tidak menggantikan verifikasi tipe kenaikan suhu IEC 61439-1 klausul 10.10 untuk panel berarus tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh kaidah ukuran busbar Bab 5 dan menyiapkan masukan geometri ke Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran busbar tepat pada batas katalog terpanas tanpa menyisakan ruang untuk kenaikan beban gedung di kemudian hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Efek Elektromagnetik: Efek Kulit dan Efek Kedekatan pada Busbar AC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa distribusi arus bolak-balik 50 Hz pada batang logam tebal tidak merata, memicu peningkatan resistansi efektif AC serta pemanasan tidak simetris pada sistem paralel.</p>

  <details>
  <summary><h3>A. Kedalaman kulit (skin depth) tembaga dan aluminium pada frekuensi 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Kuantifikasi fenomena konsentrasi arus menuju permukaan konduktor pada frekuensi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung skin depth (δ) tembaga dan aluminium pada suhu operasi serta menilai batas ketebalan ekonomis batang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum induksi Faraday yang menimbulkan arus pusar penolak arus di inti batang</li>
    <li>Rumus kedalaman kulit δ terhadap resistivitas suhu kerja dan frekuensi</li>
    <li>Perbandingan δ tembaga (~10,5 mm pada 85 °C) dan aluminium (~13,5 mm)</li>
    <li>Konsekuensi ketebalan batang > 15 mm yang menciptakan zona mati elektromagnetik</li>
    <li>Sumber: prinsip elektromagnetika teknik & model DIN 43671</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>δ (skin depth) adalah jarak dari permukaan konduktor tempat rapat arus turun menjadi 1/e (~36,8%) dari nilai di permukaan (m); μ₀ = 4π × 10⁻⁷ H/m; μr ≈ 1 untuk Cu dan Al.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan δ = √[ρ(Tc) / (π × f × μ₀ × μr)]. Substitusi ρ(Tc) pada suhu operasi sebenarnya (bukan 20 °C), karena kenaikan suhu memperbesar δ sedikit tetapi tetap menaikkan resistansi total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tembaga Cu-ETP pada 85 °C (ρ ≈ 2,16 × 10⁻⁸ Ω·m) pada f = 50 Hz, diperoleh δ = √[2,16×10⁻⁸ / (π × 50 × 4π×10⁻⁷)] ≈ 0,01046 m = 10,5 mm. Pada 20 °C nilai δ sekitar 9,3 mm. Latihan: Hitung kedalaman kulit tembaga pada harmonisa ke-5 (250 Hz) dan jelaskan implikasinya bagi busbar tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek kulit frekuensi tinggi radio (MHz/GHz) untuk jalur transmisi PCB RF.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemodelan resistansi dari Bab 4 dan menjadi masukan faktor k_s di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu batang tembaga masif tebal 25 mm dengan asumsi seluruh penampangnya aktif mengalirkan arus 50 Hz secara merata.</p>
  </details>

  <details>
  <summary><h3>B. Rasio resistansi AC terhadap DC (Rac/Rdc) pada penampang persegi panjang</h3></summary>
  <p><strong>Catatan:</strong> Penilaian peningkatan rugi panas AC akibat ketidakseragaman rapat arus pada profil pipih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengestimasi faktor efek kulit (k_s = R_ac / R_dc) untuk memilih rasio lebar terhadap tebal busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh geometri rasio aspek lebar/tebal (b/d) terhadap nilai k_s</li>
    <li>Mengapa profil pipih lebar (100×10 mm) memiliki k_s lebih kecil daripada batang bujur sangkar</li>
    <li>Kenaikan kerugian daya nyata P_ac = k_s × I² × R_dc</li>
    <li>Penerapan kurva koreksi empiris untuk batang paralel tunggal dan ganda</li>
    <li>Sumber: model termal DIN 43671 dan publikasi Copper Development Association</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_s adalah faktor efek kulit tanpa satuan (k_s ≥ 1); R_ac = k_s × k_p × R_dc adalah resistansi efektif bolak-balik (Ω/m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter dimensi p = √(f × b × d / ρ_20) atau gunakan grafik kurva k_s terhadap √(A × f) untuk profil persegi panjang. Pilih ketebalan d ≤ 10 mm untuk tembaga 50 Hz agar k_s tetap moderat (sekitar 1,05–1,20).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang tembaga bujur sangkar 30 × 30 mm² (A = 900 mm²) pada 50 Hz mengalami peningkatan resistansi AC lebih tinggi dibanding batang pipih 90 × 10 mm² yang luasnya sama persis, karena jarak inti ke permukaan jauh lebih besar pada profil bujur sangkar. Latihan: Evaluasi dua opsi penampang 1.200 mm² antara 120×10 mm dan 60×20 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan integral fungsi Bessel presisi penuh berada di luar kebutuhan desain panel praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan temuan δ dari Subbab A dengan faktor kedekatan k_p pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus rugi daya DC tanpa faktor k_s ketika mengestimasi pemanasan busbar MDP berarus di atas 2.000 A.</p>
  </details>

  <details>
  <summary><h3>C. Efek kedekatan (proximity effect) antar-fasa dan antar-laminasi paralel</h3></summary>
  <p><strong>Catatan:</strong> Interaksi medan magnet antar-konduktor berdekatan yang menggeser arus ke tepi terluar susunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan pengaruh jarak antar-fasa dan susunan paralel terhadap faktor kedekatan (k_p) serta ketidakmerataan arus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan magnet dari fasa tetangga yang menembus batang penghantar dan memicu arus pusar</li>
    <li>Peningkatan nilai k_p saat jarak antar-fasa dipersempit</li>
    <li>Fenomena pemusatan arus di batang paling luar pada susunan 3 atau 4 laminasi sejajar</li>
    <li>Pengaruh susunan fasa L1-L2-L3 berjejer terhadap perbedaan induktansi tiap fasa</li>
    <li>Sumber: DIN 43671 dan IEC 60865-1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>k_p (proximity factor) adalah rasio kenaikan resistansi AC akibat induksi medan magnet penghantar tetangga (k_p ≥ 1); a adalah jarak sumbu-ke-sumbu antar-fasa (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi dampak k_p dengan menjaga jarak antar-fasa seimbang dan sesuai syarat clearance/elektrodinamik. Pada susunan multi-batang, tempatkan celah bersih s = d antar-batang dan pertimbangkan konfigurasi interleaved (L1-L2-L3-L1-L2-L3) untuk arus sangat besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada busbar 4 × (100×10 mm²) per fasa yang dipasang berjejer rapat, batang paling luar dapat membawa ~35% arus masing-masing sedangkan dua batang tengah hanya ~15% masing-masing, mengakibatkan tepi luar jauh lebih panas. Latihan: Jelaskan perbedaan k_p saat jarak antar-fasa dinaikkan dari 60 mm ke 120 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis crosstalk sinyal data berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan teknis di balik penggunaan profil kanal-C pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain panel sempit dengan merapatkan jarak antar-fasa demi menghemat ukuran lemari baja tanpa memperhitungkan lonjakan rugi AC dan gaya gangguan.</p>
  </details>

  <details>
  <summary><h3>D. Optimasi susunan berlapis dan penggunaan kanal-C untuk arus di atas 2500 A</h3></summary>
  <p><strong>Catatan:</strong> Solusi geometri berongga untuk menekan efek kulit dan meningkatkan kekakuan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan performa busbar pipih berlapis, susunan kotak (box), dan profil kanal-C ganda pada panel utama berarus besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi arus merata pada penampang kotak/kanal karena logam berada di keliling luar</li>
    <li>Keunggulan momen inersia tinggi profil kanal-C terhadap gaya hubung singkat</li>
    <li>Efek cerobong pendinginan alami di dalam ruang rongga kanal</li>
    <li>Pertimbangan pemasangan baut cabang dan aksesori klaim khusus</li>
    <li>Sumber: IEC 61439-2 dan katalog sistem busbar daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Profil kanal-C ganda membentuk geometri mendekati tabung persegi berongga sehingga sebagian besar massa logam terletak dalam jangkauan 1×δ dari permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiga parameter ketika InA ≥ 2.500 A: (1) rasio Rac/Rdc, (2) berat tembaga per ampere, dan (3) kekakuan bentang terhadap Icw 65–100 kA. Untuk arus 3.200–6.300 A, profil kanal-C ganda atau susunan interleaved jauh lebih efisien dibanding 5–6 batang datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP 4.000 A yang menggunakan 4 batang datar 120×10 mm² per fasa membutuhkan spacer rapat dan sangat rentan terhadap ketimpangan arus antar-laminasi. Peralihan ke profil kanal-C ganda menurunkan rasio Rac/Rdc dan sekaligus menaikkan kekuatan lentur terhadap arus gangguan 80 kA. Latihan: Identifikasi keterbatasan akses kunci torsi pada susunan kotak tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Busbar trunking sistem (busduct) prefabrikasi lintas lantai di luar panel dibahas di rumpun terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisika elektromagnetik Bab 6 dengan desain mekanis hubung singkat Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih lima batang pipih datar sejajar untuk panel 4.000 A tanpa memeriksa apakah batang tengah benar-benar berkontribusi menyalurkan arus.</p>
  </details>

  <details>
  <summary><h3>E. Dampak ketidakseimbangan distribusi arus terhadap panas lokal</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi risiko titik panas (hot spot) akibat ketidaksimetrisan panjang jalur dan resistansi kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendiagnosis penyebab pembagian arus tidak merata antar-batang paralel memakai pengukuran tang ampere AC dan termografi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh perbedaan resistansi kontak baut antar-batang paralel pada arus besar</li>
    <li>Perbedaan panjang geometri jalur fasa-tengah terhadap fasa-tepi</li>
    <li>Dampak siklus panas berulang terhadap penuaan isolator terdekat</li>
    <li>Prosedur balancing dan pengecekan ulang torsi baut saat komisioning</li>
    <li>Sumber: IEC 61439-1 klausul 10.10 dan standar inspeksi termografi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor ketidakseimbangan arus = (I_max − I_min) / I_rata-rata × 100%; hot spot adalah titik dengan selisih suhu > 15 °C terhadap batang paralel pasangannya pada beban tunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur arus tiap batang paralel secara terpisah menggunakan Rogowski coil fleksibel. Jika penyimpangan > 15%, periksa torsi baut, bersihkan oksida kontak, dan pastikan tidak ada jumper yang hanya terhubung ke satu sisi batang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua batang paralel 80×10 mm² masing-masing seharusnya membawa 600 A (total 1.200 A). Karena satu baut pada batang B kendur, hambatan kontak naik sehingga batang A membawa 820 A dan batang B hanya 380 A. Daya panas pada batang A melonjak menjadi (820/600)² = 1,87× dari desain! Latihan: Hitung kenaikan relatif rugi Joule jika salah satu dari tiga batang paralel membawa 50% arus total.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas ambang tindakan darurat pemeliharaan dirinci dalam program inspeksi termografi Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis elektromagnetik Bab 6 dan mempersiapkan evaluasi gaya puncak di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus total 1.200 A pada dua batang paralel otomatis terbagi persis 600 A per batang hanya karena ukurannya identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ketahanan Hubung Singkat Busbar menurut IEC 60865-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan standar internasional IEC 60865-1:2011 untuk mengevaluasi gaya mekanis elektrodinamik dan lonjakan suhu adiabatik pada batang busbar kaku akibat gangguan hubung singkat tiga fasa dan fasa-fasa.</p>

  <details>
  <summary><h3>A. Hubungan arus gangguan prospektif (Ik″ dan ip) dari IEC 60909-0 ke busbar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan arus puncak asimetris penyebab gaya mekanis tertinggi dari arus simetris trafo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung arus puncak hubung singkat (ip) menggunakan faktor κ dari rasio R/X jaringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan arus gangguan simetris awal (Ik″) dengan arus puncak sesaat (ip)</li>
    <li>Pengaruh komponen DC peluruh terhadap nilai puncak pada setengah siklus pertama (10 ms)</li>
    <li>Perhitungan faktor puncak κ = 1,02 + 0,98 × e^(−3 R/X)</li>
    <li>Peran pembatas arus (current-limiting breaker) dalam memangkas puncak gangguan</li>
    <li>Sumber: IEC 60909-0 dan IEC 60865-1:2011</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ik″ ialah arus hubung singkat simetris awal (kA rms); ip adalah arus puncak asimetris pertama (kA peak); κ adalah faktor puncak tanpa satuan (1 ≤ κ ≤ 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peroleh impedansi ekivalen sumber R dan X dari data trafo (%Uk dan rugi tembaga). Hitung rasio R/X, peroleh nilai κ, lalu hitung ip = κ × √2 × Ik″. Nilai ip inilah yang memicu gaya elektrodinamik puncak pada busbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 1.250 kVA, 400 V, Ik″ = 30 kA, dengan rasio R/X = 0,25. Nilai κ = 1,02 + 0,98 × e^(−0,75) = 1,02 + 0,463 = 1,483. Maka arus puncak ip = 1,483 × 1,414 × 30 = 62,9 kA peak. Latihan: Hitung ip untuk jaringan yang lebih induktif dengan R/X = 0,10 dan Ik″ = 30 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail impedansi urutan nol untuk gangguan satu fasa ke tanah tidak dibahas mendalam di subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data kapasitas trafo dari Bab 1 dengan gaya antar-batang pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai rms Ik″ langsung ke dalam rumus gaya puncak tanpa mengalikannya dengan faktor puncak κ√2 sehingga gaya terhitung terlalu rendah 4–6 kali.</p>
  </details>

  <details>
  <summary><h3>B. Gaya elektrodinamik puncak antar-fasa pada gangguan tiga fasa dan fasa-fasa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban gaya tarik-tolak magnetik per meter busbar pada jarak antar-fasa tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung gaya puncak Fm3 (gangguan tiga fasa) dan Fm2 (fasa-fasa) menurut IEC 60865-1:2011.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta magnetik μ₀/(2π) = 2 × 10⁻⁷ N/A² dalam hukum Biot-Savart / Lorentz</li>
    <li>Faktor bentuk 0,866 (√3/2) pada gangguan tiga fasa konduktor sejajar</li>
    <li>Faktor koreksi jarak efektif k1s untuk penampang persegi panjang dekat</li>
    <li>Pengaruh jarak antar-fasa (am) terhadap lonjakan gaya berbanding terbalik</li>
    <li>Sumber: IEC 60865-1:2011 klausul 5.2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fm3 adalah gaya puncak pada fasa tengah untuk gangguan tiga fasa (N); Fm2 untuk gangguan dua fasa (N); l ialah jarak antar-tumpuan isolator (m); am ialah jarak sumbu antar-fasa efektif (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiga konduktor sejajar dalam satu bidang, gunakan Fm3 = (μ₀ / 2π) × (√3 / 2) × (ip3² × l / am), atau dalam bentuk praktis Fm3 = 0,1732 × ip3² × (l / am) [N] apabila ip3 dimasukkan dalam kA serta l dan am dalam m. Gunakan satuan SI murni agar bebas kesalahan eksponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar 3 fasa sejajar dengan ip3 = 63 kA peak, jarak antar-fasa am = 0,10 m, jarak tumpuan l = 0,60 m. Gaya puncak Fm3 = (2×10⁻⁷) × 0,866 × (63.000)² × (0,60 / 0,10) = 4.125 N (~420 kgf) pada satu bentang 60 cm! Latihan: Hitung gaya Fm3 apabila jarak antar-fasa diperkecil menjadi 0,06 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Gaya akibat arus harmonisa non-gangguan dan gaya pada konduktor fleksibel bertegangan tinggi tidak tercakup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi beban mekanis eksternal untuk uji tegangan lentur di Subbab C dan gaya isolator di Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menerapkan konversi satuan kA ke A atau mm ke m sehingga gaya terhitung meleset seribu kali.</p>
  </details>

  <details>
  <summary><h3>C. Tegangan lentur batang busbar (σm) dan kriteria kekuatan bahan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batang tembaga atau aluminium tidak patah atau melengkung permanen saat menerima gaya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung tegangan lentur maksimum (σm) dan membandingkannya terhadap batas kekuatan plastis q × Rp0,2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan momen tahanan lentur (W) sesuai arah gaya (sumbu lemah vs sumbu kuat)</li>
    <li>Faktor penampang plastis q (q = 1,5 untuk penampang persegi panjang)</li>
    <li>Pengaruh konfigurasi tumpuan jepit-jepit dibandingkan sendi-sendi (faktor β)</li>
    <li>Kriteria penerimaan σm ≤ q × Rp0,2 (sesuai IEC 60865-1 klausul 5.4)</li>
    <li>Sumber: IEC 60865-1:2011 klausul 5.3–5.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>σm adalah tegangan lentur utama (MPa); W = b × d² / 6 untuk lenturan terhadap sumbu sejajar sisi lebar b (mm³); β ialah koefisien momen tumpuan (β = 1/8 untuk sendi tunggal, β = 1/12 untuk menerus ≥ 3 bentang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan arah gaya (tegak lurus permukaan lebar). Hitung σm = Vσm × Vrm × β × Fm × l / (n × W) × 10³ (dengan σm dalam MPa, Fm dalam N, l dalam m, dan W dalam mm³). Bandingkan hasilnya terhadap q × Rp0,2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang tunggal Cu-ETP 80×10 mm² dipasang vertikal (d = 10 mm menahan lentur lateral, b = 80 mm), maka W = 80 × 10² / 6 = 1.333 mm³. Dengan bentang menerus (β = 0,073 hingga 0,083), l = 600 mm, dan gaya Fm = 4.125 N, momen lentur M ≈ 0,083 × 4.125 × 0,6 = 205 N·m = 205.000 N·mm, sehingga σm = 205.000 / 1.333 ≈ 154 MPa ≤ 1,5 × 200 MPa (300 MPa). Latihan: Evaluasi apakah tegangan masih aman bila jarak tumpuan diperpanjang menjadi 1.000 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan vibrasi resonansi mekanis terkopel dua-arah (faktor Vr/Vσ) hanya diringkas sebagai peringatan desain.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai Rp0,2 dari Bab 4 Subbab B dan menentukan batas jarak penyangga pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulus penampang sumbu kuat (d×b²/6) padahal gaya antar-fasa menekan sisi lebar batang (sumbu lemah b×d²/6).</p>
  </details>

  <details>
  <summary><h3>D. Beban gaya tekan-tarik pada penyangga isolator dan jarak tumpuan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kekuatan mekanis minimum isolator dan kerapatan pemasangannya di sepanjang busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung gaya puncak pada tumpuan isolator (Fd) dan memilih jumlah penyangga sesuai rating mekanis katalog.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor dinamis reaksi tumpuan α (α = 1,0–1,1 untuk bentang menerus)</li>
    <li>Kapasitas tahan gaya kantilever dan tarik isolator SMC/DMC</li>
    <li>Dampak penurunan jarak tumpuan l dari 800 mm ke 400 mm (gaya turun separuh, tegangan turun seperempat)</li>
    <li>Kekuatan baut pengikat dudukan isolator pada rangka baja panel</li>
    <li>Sumber: IEC 60865-1:2011 klausul 5.6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fd adalah gaya desain pada satu titik penyangga isolator (N); VF adalah faktor gaya dinamis; F_cantilever adalah rating batas patah isolator (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Fd = VF × α × Fm. Pilih isolator dengan rating mekanis minimum lebih besar dari Fd (lazim menambahkan margin desain ≥ 20% bila tanpa uji tipe). Perpendek jarak tumpuan l bila Fd melampaui kekuatan penyangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari contoh sebelumnya dengan Fm = 4.125 N, anggap VF = 1,0 dan α = 1,1 pada bentang menerus: Fd = 1,1 × 4.125 = 4.538 N. Jika isolator standar yang dipilih hanya mampu menahan 3.000 N gaya lateral, jarak tumpuan harus dipangkas menjadi setengahnya (300 mm) agar gaya per isolator turun menjadi ~2.269 N. Latihan: Tentukan jarak tumpuan maksimum untuk isolator berkekuatan 4.000 N pada Fm/l = 12 kN/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengencangan baut pondasi lantai tahan gempa untuk seluruh lemari MDP.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan beban gangguan di Subbab B dengan spesifikasi material isolator di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kekuatan lentur batang busbar sambil melupakan bahwa penyangga isolator plastik dapat pecah lebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Kenaikan suhu adiabatik hubung singkat dan ketahanan termal (I²t)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi bahwa busbar tidak meleleh atau merusak isolasi selama durasi gangguan sebelum breaker trip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung penampang minimum termal busbar berdasarkan energi lewat (I²t) dan batas suhu akhir konduktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi proses adiabatik: seluruh energi panas tersimpan di logam tanpa sempat lepas ke udara</li>
    <li>Rumus rapat arus hubung singkat termal (Ith / A) terhadap durasi gangguan tk</li>
    <li>Batas suhu akhir standar untuk busbar telanjang (~200–300 °C) vs berlapis isolasi/sambungan baut</li>
    <li>Hubungan ketahanan termal busbar dengan nilai Icw (misal 50 kA selama 1 detik)</li>
    <li>Sumber: IEC 60865-1:2011 klausul 7 dan IEC 60949</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ith ialah arus hubung singkat ekivalen termal (A rms); tk adalah durasi gangguan (s); k_th ialah konstanta material (untuk Cu telanjang ~159–192 A·s^0,5/mm² tergantung suhu awal-akhir).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketahanan termal dengan S_min ≥ (Ith × √tk) / k_th. Untuk perhitungan praktis tembaga dari 80 °C ke 200 °C (sambungan terisolasi), gunakan nilai k konservatif sesuai tabel IEC 60865-1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel MDP harus tahan Icw = 50 kA selama tk = 1 s. Bila digunakan faktor k_th = 160 A·s^0,5/mm², penampang minimum termal adalah S_min = 50.000 × √1 / 160 = 312,5 mm² (misal minimal batang 40×10 mm² = 400 mm²). Latihan: Hitung S_min bila durasi gangguan dipercepat oleh relay menjadi tk = 0,25 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan adiabatik kabel berisolasi XLPE/PVC tidak dirinci di subbab busbar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis ketahanan hubung singkat Bab 7 dan terkait langsung dengan setting waktu tunda ACB di Bab 11–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran busbar minimum beban normal tanpa memverifikasi kecukupan penampang termal saat Icw 1 s atau 3 s pada feeder kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Teknologi Sambungan Busbar, Torsi Baut, dan Ekspansi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas titik paling rawan kegagalan pada panel listrik, yakni sambungan baut busbar, pengaturan torsi pengencangan, peredaman getaran fleksibel, serta kompensasi pemuaian termal pada bentang panjang.</p>

  <details>
  <summary><h3>A. Resistansi kontak, kekasaran permukaan, dan mekanisme penyambungan baut</h3></summary>
  <p><strong>Catatan:</strong> Faktor fisik yang mengendalikan kehilangan daya di area tumpang tindih (overlap) dua batang busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan panjang tumpang tindih (overlap) ideal, jumlah baut, serta pengaruh tekanan kontak terhadap resistansi sambungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis panjang overlap minimum sama dengan lebar batang (L_ov ≈ b)</li>
    <li>Pembagian arus mikro melalui titik kontak nyata (a-spots) akibat kekasaran mikro</li>
    <li>Perbedaan pola 2 baut vs 4 baut terhadap pemerataan tekanan bidang</li>
    <li>Kelebihan baut baja tahan karat / kelas 8.8 dengan ring datar lebar</li>
    <li>Sumber: DIN 43673 dan panduan teknis Copper Development Association</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R_k adalah resistansi kontak sambungan (μΩ); L_ov ialah panjang tumpang tindih dua batang (mm); kelas baut 8.8 menunjukkan kuat tarik nominal 800 MPa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan overlap minimum L_ov = lebar batang (untuk b ≤ 100 mm). Atur pola lubang baut simetris dan pastikan jarak pusat baut ke tepi batang ≥ 1,5 kali diameter baut agar tidak melemahkan tahanan mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyambung dua batang tembaga 100 × 10 mm² memerlukan panjang tumpang tindih minimal 100 mm dengan empat baut M10 kelas 8.8. Mengurangi panjang overlap menjadi 40 mm dengan satu baut M10 akan memusatkan rapat arus dan memicu panas lokal > 100 °C. Latihan: Tentukan jumlah dan diameter baut ideal untuk sambungan siku busbar 60 × 10 mm².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan eksotermik (thermite weld) pembumian di luar panel.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perlakuan pelapisan dari Bab 4 Subbab E pada antarmuka baut.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat lubang baut terlalu besar atau slot memanjang sehingga luas bidang tekan efektif di bawah ring berkurang drastis.</p>
  </details>

  <details>
  <summary><h3>B. Spesifikasi torsi pengencangan, ring pegas Belleville, dan penandaan inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Standar pengencangan baut terukur guna mencegah sambungan kendur akibat siklus panas (thermal cycling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan nilai torsi pengencangan sesuai ukuran baut dan merancang urutan pemakaian ring datar serta ring pegas cakram (Belleville).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel nilai torsi acuan baut M8, M10, M12, dan M16 kelas 8.8 kering/berpelumas</li>
    <li>Fungsi ring Belleville untuk menjaga gaya tekan saat logam memuai-menyusut</li>
    <li>Urutan perakitan yang benar: kepala baut – ring datar/Belleville – busbar – ring – mur</li>
    <li>Praktik penandaan garis cat saksi (torque seal / witness mark) pasca-inspeksi</li>
    <li>Sumber: DIN 43673 dan instruksi pabrikan switchgear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi pengencangan T (N·m) ≈ K × F_preload × d_baut, dengan K faktor gesekan ulir (tipikal 0,15–0,20 kering) dan F_preload gaya tarik baut (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kunci torsi terkalibrasi (bukan kunci pas manual). Kencangkan secara menyilang bertahap hingga torsi target (misal M8 ≈ 20–25 N·m; M10 ≈ 40–50 N·m; M12 ≈ 70–85 N·m sesuai pelapisan & kelas baut pabrikan). Beri garis cat vertikal melintasi mur dan batang sesudah verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel SDP 800 A dengan baut M10 kelas 8.8, tim memakai kunci torsi yang diatur ke 45 N·m dan memasang ring pegas Belleville menghadap ke dalam menekan ring datar lebar. Garis cat saksi kuning memudahkan inspeksi visual setahun berikutnya bila ada mur bergeser. Latihan: Mengapa pengencangan berlebihan hingga melampaui batas luluh baut justru merusak sambungan?</p>
  <h4>Batas Cakupan</h4>
  <p>Klaim garansi pabrikan baut atau protokol pengencangan struktur baja gedung tinggi tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi FAT dan laporan torsi pada Bab 19 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut busbar memakai impact wrench tanpa batas torsi sehingga ulir dol atau merusak pelapis timah batang.</p>
  </details>

  <details>
  <summary><h3>C. Perancangan sambungan fleksibel (laminated shunt/braid) peredam getaran</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan terminal breaker atau trafo dengan busbar kaku tanpa memindahkan beban mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih penghantar fleksibel tembaga berlapis (laminated copper shunt atau braid) untuk terminasi ACB dan gardu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sambungan fleksibel mengisolasi getaran mekanis trafo dan hentakan buka-tutup ACB</li>
    <li>Perbedaan laminated flat shunt (foil tembaga tipis) vs braided copper strap</li>
    <li>Batas radius tekuk minimum dan arah fleksibilitas utama</li>
    <li>Penyesuaian ampacity shunt berlapis terhadap disipasi udara terbuka</li>
    <li>Sumber: praktik perakitan IEC 61439-2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laminated shunt ialah tumpukan lembaran tembaga tipis (0,1–0,3 mm) yang dilas tekan di kedua ujungnya membentuk blok kontak padat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang shunt dengan kelengkungan S atau U pendek sehingga memungkinkan pergeseran termal/mekanis ±3–5 mm. Pastikan arah lentur tegak lurus terhadap sumbu lebar lembaran agar lembaran tidak tertekuk menyamping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koneksi antara bushing tegangan rendah trafo 1.600 kVA dan busbar kaku MDP memakai tiga shunt tembaga fleksibel 100 × 10 mm² berlapis per fasa. Tanpa shunt ini, getaran 100 Hz trafo dapat meretakkan isolator keramik atau mengendurkan baut bushing. Latihan: Pilih konfigurasi pemasangan shunt bila jarak aksial antara terminal ACB dan busbar utama hanya 120 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain sambungan fleksibel mekanis pipa pendingin trafo.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konfigurasi terminasi ACB pada Bab 11 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang busbar kaku tembaga langsung dari bushing trafo ke MDP tanpa ruang toleransi fleksibel.</p>
  </details>

  <details>
  <summary><h3>D. Kompensasi pemuaian termal linier pada bentang busbar panjang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perpanjangan fisik batang penghantar akibat kenaikan suhu operasi untuk mencegah tekuk mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung ΔL pemuaian tembaga dan aluminium serta menentukan kebutuhan ekspansi sambungan pada bentang panel panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien muai linier tembaga (17 × 10⁻⁶ /K) vs aluminium (23 × 10⁻⁶ /K)</li>
    <li>Perhitungan perubahan panjang ΔL = α_L × L × ΔT</li>
    <li>Konsekuensi jepitan kaku di kedua ujung terhadap timbulnya gaya tekan aksial pada isolator</li>
    <li>Penempatan expansion joint dan lubang baut oval (sliding clamp)</li>
    <li>Sumber: sifat termal EN 13601 dan IEC 61439-1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ΔL ialah pertambahan panjang batang (mm); α_L adalah koefisien muai panas linier (K⁻¹); L panjang awal (mm); ΔT selisih suhu operasi terhadap suhu pemasangan (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ΔL untuk seksi busbar utama lurus ≥ 3 m pada ΔT operasi penuh (misal 25 °C ke 85 °C, ΔT = 60 K). Bila ΔL > 2 mm, pasang satu tumpuan jepit tetap (fixed point) di tengah dan biarkan penyangga ujung berfungsi sebagai dudukan geser atau tambahkan braided expansion link.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deretan 5 kubikel MDP memiliki busbar utama tembaga lurus sepanjang L = 5.000 mm. Saat suhu naik dari 25 °C ke 85 °C (ΔT = 60 K), pemuaian linier ΔL = 17×10⁻⁶ × 5.000 × 60 = 5,1 mm. Untuk aluminium, ΔL = 23×10⁻⁶ × 5.000 × 60 = 6,9 mm. Latihan: Tentukan posisi pemasangan fixed point dan jumlah expansion link pada busbar sepanjang 8 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemuaian rangka lemari baja panel (α ≈ 12 × 10⁻⁶/K) diperlakukan terpisah sebagai selisih gerak relatif.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan penataan dudukan isolator pada Bab 9 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaut mati seluruh klem busbar utama aluminium sepanjang 6 meter tanpa celah geser sehingga isolator ujung retak akibat dorongan termal.</p>
  </details>

  <details>
  <summary><h3>E. Sambungan bimetallic dan pencegahan relaksasi mulur (creep) pada aluminium</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keandalan jangka panjang sambungan aluminium agar tekanan baut tidak turun drastis seiring waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang rakitan sambungan Cu-Al yang tahan mulur termal dan korosi lembap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat aluminium mengalami deformasi mulur plastis pada tekanan kontak berlebih dan suhu tinggi</li>
    <li>Penggunaan pelat bimetallic Cu-Al yang dibentuk secara explosion/friction welding</li>
    <li>Peran washer pegas tegangan tinggi untuk mengkompensasi penurunan tebal mikro</li>
    <li>Jadwal re-torqueing dan audit termografi berkala khusus sambungan aluminium</li>
    <li>Sumber: panduan teknis sambungan aluminium IEEE/IEC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Creep (mulur) adalah pengurangan ketebalan material secara bertahap di bawah tekanan tekan konstan yang menyebabkan gaya jepit baut menurun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada antarmuka aluminium-ke-tembaga, terapkan: (1) luas bidang kontak lebih besar untuk menekan tekanan spesifik, (2) pelat bimetallic atau pelapisan timah penuh, (3) ring datar ekstra lebar di kedua sisi untuk menyebar beban, dan (4) ring pegas Belleville untuk menjaga gaya tekan sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP 1.000 A berbusbar aluminium yang menerima kabel incoming tembaga 300 mm², sambungan langsung tanpa washer lebar membuat tekanan melampaui batas luluh lokal aluminium saat beban puncak 80 °C, lalu melonggar saat panel dingin. Pemasangan pelat transisi bimetallic + Belleville washer menstabilkan resistansi kontak. Latihan: Susun urutan komponen mur-baut dari sisi Cu ke sisi Al pada sambungan bimetallic.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian umur percepatan termal 2.000 siklus di laboratorium tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup isu keandalan sambungan Bab 8 yang diperkuat oleh sifat korosi di Bab 4 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ring datar kecil standar baja untuk mengencangkan busbar aluminium lunak sehingga ring tenggelam ke dalam permukaan logam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Isolator Busbar, Jarak Udara (Clearance), dan Jarak Rambat (Creepage)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan isolasi geometris dan pemilihan material penyangga di dalam panel tegangan rendah berdasarkan IEC 61439-1:2020 agar terhindar dari loncatan bunga api (flashover) maupun kebocoran arus permukaan (tracking).</p>

  <details>
  <summary><h3>A. Jarak udara minimum berdasarkan tegangan ketahanan impuls Uimp</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak terpendek melalui udara antara dua bagian bertegangan berbeda atau ke bodi panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca dan menerapkan Tabel 1 IEC 61439-1:2020 untuk menetapkan jarak udara minimum (clearance) sesuai Uimp.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung antara nilai Uimp (2,5; 4; 6; 8; 12 kV) dan jarak udara (mm)</li>
    <li>Perbedaan clearance standar vs ruang di bawah 2.000 mdpl</li>
    <li>Nilai minimum praktis pada MDP 400 V (Uimp = 8 kV → clearance ≥ 8 mm)</li>
    <li>Pemeriksaan jarak tersempit di kepala baut, ujung lug kabel, dan belakang breaker</li>
    <li>Sumber: IEC 61439-1:2020 klausul 8.3.2 dan Tabel 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Clearance adalah jarak garis lurus terpendek di udara antara dua bagian konduktif (mm); Uimp ialah tegangan impuls pengenal (kV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi nilai Uimp panel (misal 8 kV untuk MDP OVC IV atau 6 kV untuk SDP OVC III). Buka Tabel 1 IEC 61439-1 untuk memperoleh jarak minimum (misal 6 kV → 5,5 mm; 8 kV → 8,0 mm; 12 kV → 14,0 mm). Tambahkan margin konstruksi pabrikasi ≥ 2–4 mm untuk toleransi pelat dan baut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP dengan Uimp = 8 kV, jarak udara bersih antara kepala baut fasa L1 dan L2 adalah 9 mm, namun ketika ring lebar dipasang jaraknya menyempit menjadi 6 mm. Kondisi ini melanggar syarat 8 mm dan harus diperbaiki dengan memperlebar jarak sumbu atau menyisipkan penghalang isolasi. Latihan: Tentukan clearance minimum panel distribusi dengan Uimp = 6 kV.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi tekanan udara ekstrem untuk instalasi pegunungan > 2.000 mdpl hanya disinggung sebagai batas penerapan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil parameter Uimp dari Bab 2 Subbab C dan berpasangan dengan creepage di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak udara dari sumbu-ke-sumbu baut alih-alih dari tepi logam paling menonjol (ujung mur/ring).</p>
  </details>

  <details>
  <summary><h3>B. Jarak rambat minimum berdasarkan tegangan Ui, derajat polusi, dan CTI</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan isolasi permukaan akibat debu konduktif dan kelembapan yang menempel pada isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung atau membaca jarak rambat (creepage) minimum menggunakan Ui, tingkat polusi (PD 1–4), dan kelompok bahan isolasi (I–IIIb).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tingkat polusi: PD 2 (perkantoran kering) vs PD 3 (industri/ruang trafo berdebu)</li>
    <li>Klasifikasi kelompok bahan isolasi menurut Comparative Tracking Index (CTI)</li>
    <li>Perbedaan creepage terhadap clearance pada lingkungan lembap dan berdebu</li>
    <li>Penggunaan rusuk/sirip (ribs) pada permukaan isolator untuk memperpanjang lintasan</li>
    <li>Sumber: IEC 61439-1:2020 klausul 8.3.3 dan Tabel 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Creepage ialah jarak terpendek sepanjang permukaan bahan isolasi antara dua konduktor (mm); CTI adalah indeks ketahanan bahan terhadap jejak karbon permukaan (V); PD (Pollution Degree) tingkat kekotoran udara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan Ui, pilih PD (umumnya PD 3 untuk panel daya industri dan basement), lalu identifikasi CTI material penyangga (misal Kelompok IIIa: 175 ≤ CTI < 400). Ambil nilai minimum dari Tabel 2 IEC 61439-1 (misal Ui = 690 V, PD 3, IIIa → 10 mm; Ui = 1.000 V, PD 3, IIIa → 16 mm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP basement lembap dengan Ui = 690 V dan PD 3, pemakaian isolator CTI Kelompok IIIa mewajibkan jarak rambat ≥ 10 mm. Jika jarak lurus antar-busbar hanya 8 mm, isolator harus memiliki profil beralur/berlekuk agar panjang permukaan rambatnya melampaui 10 mm. Latihan: Mengapa menaikkan kualitas isolator dari CTI 250 ke CTI 600 menurunkan syarat jarak rambat?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan pengujian laboratorium CTI IEC 60112 tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria seleksi material isolator pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua benda yang memenuhi jarak udara 8 mm otomatis aman secara jarak rambat di lingkungan pabrik semen (PD 3).</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan bahan isolator (SMC, DMC, epoksi, porselen) dan tahan api</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik mekanis, suhu kerja, dan ketahanan api penyangga busbar komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan keunggulan dan keterbatasan isolator SMC, DMC, resin epoksi, dan porselen untuk panel MDP/SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SMC (Sheet Moulding Compound) dan DMC (Dough Moulding Compound) bertulang serat kaca</li>
    <li>Resin epoksi cor untuk tegangan tinggi dan kekakuan dielektrik sangat stabil</li>
    <li>Porselen keramik sebagai bahan tahan panas sangat tinggi namun getas terhadap benturan</li>
    <li>Syarat ketahanan api uji kawat pijar (glow-wire test IEC 60695-2-10)</li>
    <li>Sumber: IEC 61439-1 klausul 10.2.3 tentang ketahanan panas abnormal dan api</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SMC/DMC ialah komposit poliester termoset penguat serat kaca yang tahan panas ~130–155 °C dan mudah dicetak dalam bentuk sisir busbar; UL 94 V-0 menandakan pemadaman api mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih material berdasarkan tiga kriteria: suhu kontinu busbar (wajib > 90 °C), gaya kantilever gangguan dari Bab 7, dan syarat self-extinguishing (UL 94 V-0 atau glow-wire 960 °C untuk bagian pendukung komponen berarus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dudukan sisir busbar utama MDP 2.500 A memakai SMC berperingkat UL 94 V-0 dengan suhu defleksi panas > 200 °C. Bahan termoplastik murah seperti PVC atau akrilik biasa tidak boleh menjadi penyangga mekanis busbar utama karena akan melunak pada beban puncak. Latihan: Evaluasi penggantian isolator porselen dengan DMC di area rawan getaran mekanis.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis kimia resin polimer tidak termasuk dalam lingkup buku instalasi listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti perhitungan beban mekanis isolator pada Bab 7 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan potongan pipa PVC atau papan kayu lapis/triplek sebagai pengganjal busbar pada modifikasi lapangan.</p>
  </details>

  <details>
  <summary><h3>D. Penempatan penyangga untuk meminimalkan lendutan mekanis dan resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pola distribusi tumpuan agar busbar tidak bergetar dan aman di setiap perubahan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merencanakan lokasi penyangga busbar pada bentang lurus, tikungan siku 90°, dan dekat titik beban berat breaker.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan isolator tambahan tepat di dekat ujung terminal breaker berat dan sambungan fleksibel</li>
    <li>Pemasangan klem pengikat antar-batang paralel (inter-phase/spacer) untuk mencegah benturan</li>
    <li>Menghindari panjang bentang yang memicu frekuensi alami mendekati 100 Hz (2 × f)</li>
    <li>Pengaturan jarak seragam terhadap tinggi bingkai standar lemari</li>
    <li>Sumber: IEC 60865-1:2011</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spacer adalah pengganjal isolasi antar-batang paralel satu fasa yang menjaga jarak s dan membagi beban lentur; frekuensi alami f_c batang harus dihindari agar tidak terjadi resonansi elektromagnetik 2f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan tumpuan pertama dalam jarak ≤ 200 mm dari titik terminasi MCCB/ACB atau tikungan L, lalu distribusikan sisa bentang merata ≤ jarak maksimum l dari perhitungan Bab 7. Untuk susunan 2–3 batang paralel, sisipkan spacer setiap 300–400 mm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang tembaga 100×10 mm² yang membentang 2,4 m dari sisi trafo ke busbar utama ditopang dengan 5 buah isolator (jarak antar-tumpuan 600 mm) dengan penguat tambahan di titik tekukan 90° untuk meredam gaya lateral saat hubung singkat. Latihan: Identifikasi titik lemah pada bentang busbar berbentuk L yang hanya ditumpu di kedua ujung.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis modal dinamis numerik tiga dimensi tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemuaian termal Bab 8 Subbab D dengan dukungan fisik isolator.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan hanya dua tumpuan isolator di ujung batang panjang sehingga menimbulkan dengungan keras (hum 100 Hz) selama operasi normal.</p>
  </details>

  <details>
  <summary><h3>E. Pencegahan tracking permukaan dan pengembunan di daerah tropis lembap</h3></summary>
  <p><strong>Catatan:</strong> Strategi menjaga kinerja isolasi di iklim berkelembapan relatif tinggi seperti Indonesia (RH 75–95%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan proses terbentuknya jalur karbon (tracking) dan menerapkan langkah pencegahan fisik di ruang panel lembap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus debu higroskopis + kondensasi malam hari membentuk lapisan elektrolit tipis</li>
    <li>Arus bocor mikro memanaskan permukaan lokal, mengeringkan jalur, dan memicu percikan karbonisasi</li>
    <li>Langkah pencegahan: pemanas ruang panel (space heater), gasket pintu utuh, dan filtrasi debu</li>
    <li>Perawatan pembersihan permukaan isolator kering tanpa pelarut agresif</li>
    <li>Sumber: IEC 60529 dan praktik operasi ruang switchgear tropis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tracking ialah pembentukan lintasan konduktif permanen berupa karbon pada permukaan isolator akibat kombinasi kontaminasi dan kelembapan; RH adalah kelembapan relatif udara (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga suhu internal panel selalu ≥ 3–5 °C di atas titik embun (dew point) ruang sekitar. Gunakan inspeksi visual berkala untuk mendeteksi bercak hitam kecokelatan atau jejak serbuk putih pada permukaan isolator SMC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP luar gedung di wilayah pesisir dengan RH 90% dan semprotan garam laut, lapisan debu lembap memicu flashover antar-fasa melalui permukaan isolator dalam 18 bulan. Pemasangan space heater 50 W dengan higrostat disetel 65% RH dan upgrade gasket IP55 mencegah kondensasi. Latihan: Jelaskan mengapa cairan pembersih berminyak justru memperparah laju tracking.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan kapasitas pemanas secara kuantitatif dibahas pada Bab 15 Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan isu isolator Bab 9 dengan proteksi lingkungan IP di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan space heater panel saat malam hari untuk menghemat listrik padahal suhu ruangan turun melewati titik embun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemutus Sirkuit MCCB menurut IEC 60947-2</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip kerja, parameter rating, serta fungsi unit trip pada Molded Case Circuit Breaker (MCCB) sebagai tulang punggung proteksi pengumpan utama dan cabang pada panel MDP serta SDP.</p>

  <details>
  <summary><h3>A. Konstruksi ruang pemadam busur, mekanisme trip, dan kategori utilisasi A</h3></summary>
  <p><strong>Catatan:</strong> Anatomi internal MCCB dan alasan perbedaan ketahanan hubung singkatnya dari pemutus perumahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi bagian utama MCCB (kontak, arc chute, mekanisme toggle, trip unit) serta arti kategori utilisasi A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kontak cepat menggunakan mekanisme pegas simpanan energi</li>
    <li>Pelat de-ion (splitter plates) di ruang pemadam busur untuk membagi dan mendinginkan busur</li>
    <li>Selungkup isolasi cetak (molded case) kompak dan tersegel</li>
    <li>Kategori utilisasi A: pemutus tidak dirancang untuk penundaan waktu singkat sengaja (tanpa rating Icw tinggi)</li>
    <li>Sumber: IEC 60947-2:2024 (Ed. 6.0) klausul 4.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arc chute ialah ruang pemadam busur berisi tumpukan pelat baja tipis; Utilization Category A menyatakan pemutus sirkuit yang memutus tanpa jeda sengaja pada hubung singkat (berbeda dengan Category B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengkaji datasheet MCCB, periksa kategori utilisasi (umumnya Cat. A untuk MCCB standar hingga 630 A; beberapa MCCB elektronik besar mendukung Cat. B). Pastikan celah keluar gas panas di sisi atas MCCB memenuhi jarak bebas minimum pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP 400 A, pemasangan dua MCCB bertumpuk tanpa jarak bebas pembuangan gas (arc flash clearance zone) melanggar manual pabrikan sehingga gas terionisasi dapat memicu lompatan busur fasa-fasa ke rangka logam atas. Latihan: Sebutkan fungsi utama pelat de-ion di dalam ruang pemadam MCCB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengujian destruktif ruang busur di laboratorium uji terakreditasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani standar rakitan Bab 2–3 menuju pemilihan rating kA di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong atau menutup ventilasi pelepasan gas busur di bagian atas bodi MCCB demi merapikan jalur kabel daya.</p>
  </details>

  <details>
  <summary><h3>B. Pemaknaan nilai pengenal Icu, Ics, Icm, dan batas tegangan kerja Ue</h3></summary>
  <p><strong>Catatan:</strong> Membaca secara akurat empat angka arus hubung singkat penting pada pelat depan MCCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan Icu, Ics, dan Icm pada tegangan Ue tertentu serta menerapkan aturan seleksi keamanan terhadap arus gangguan titik pasang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Icu (ultimate breaking capacity): batas pemutusan maksimal tanpa jaminan siap pakai ulang</li>
    <li>Ics (service breaking capacity): batas pemutusan di mana MCCB tetap laik operasi (50%, 75%, atau 100% Icu)</li>
    <li>Icm (making capacity): kemampuan puncak menutup di atas gangguan (kA peak)</li>
    <li>Ketergantungan drastis nilai kA terhadap tegangan (Icu pada 230 V jauh lebih besar dari 400 V atau 690 V)</li>
    <li>Sumber: IEC 60947-2:2024 klausul 4.3.6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Icu dan Ics dinyatakan dalam kA rms pada tegangan Ue tertentu; Icm dinyatakan dalam kA peak. Nilai Ics sering ditulis sebagai persentase dari Icu (misal Ics = 100% Icu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan nilai arus hubung singkat prospektif di lokasi (Ik″) dengan Icu/Ics pada tegangan kerja nyata (400 V AC). Untuk gedung komersial dan fasilitas penting, prioritaskan Ics ≥ Ik″ agar pemutus tetap dapat dioperasikan kembali pasca-gangguan tanpa wajib ganti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MCCB memiliki label 'Ue 415 V: Icu = 36 kA, Ics = 25 kA; Ue 690 V: Icu = 10 kA'. Apabila dipasang pada SDP 400 V dengan Ik″ = 22 kA, pemutus aman untuk Icu maupun Ics. Namun bila Ik″ = 30 kA, pemutus hanya lulus batas Icu dan berisiko rusak setelah memutus satu kali gangguan. Latihan: Mengapa membandingkan nilai Icm (peak) langsung dengan Ik″ (rms) merupakan kekeliruan?</p>
  <h4>Batas Cakupan</h4>
  <p>Kesesuaian nilai interrupting rating standar Amerika Utara (UL 489) tidak dapat dikonversi satu-ke-satu ke IEC 60947-2.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan keluaran Ik″ dan ip dari Bab 7 Subbab A untuk seleksi pemutus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih MCCB berdasarkan harga termurah dengan hanya melihat label 'Icu 50 kA' tanpa sadar angka itu berlaku pada 230 V bukan 400 V.</p>
  </details>

  <details>
  <summary><h3>C. Unit trip termal-magnetik: setelan arus beban Ir dan arus sesaat Ii</h3></summary>
  <p><strong>Catatan:</strong> Pemahaman karakteristik bimetal (beban lebih) dan solenoid magnetik (hubung singkat) pada MCCB standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan setelan tombol pengatur termal (Ir) dan magnetik (Im/Ii) sesuai arus beban dan karakteristik awal motor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen bimetal merespons kurva inverse-time (I²t) terhadap beban lebih berkepanjangan</li>
    <li>Elemen magnetik bereaksi dalam hitungan milidetik terhadap arus puncak gangguan</li>
    <li>Rentang setelan umum: Ir = 0,7–1,0 × In; Ii = 5–10 × In</li>
    <li>Keterbatasan ketepatan termal akibat pengaruh perubahan suhu udara di dalam panel</li>
    <li>Sumber: IEC 60947-2:2024 dan kurva trip pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>In ialah arus nominal unit trip (A); Ir adalah setelan arus beban lebih (A); Ii (atau Im) ialah ambang arus trip magnetik sesaat (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setel Ir ≥ IB (arus beban kerja) dan Ir ≤ IZ (KHA kabel terderating). Untuk beban umum seperti penerangan/panel lantai, setel magnetik standar (~8–10× In); untuk beban induktif/motor, pastikan Ii berada di atas arus asutan sesaat (locked-rotor/inrush).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCCB 250AF/200AT menyuplai kabel ber-KHA terderating IZ = 190 A untuk beban IB = 155 A. Setelan Ir = 0,9 × 200 = 180 A memenuhi syarat 155 ≤ 180 ≤ 190 A. Jika disetel 1,0× (200 A), kabel tidak terlindungi terhadap beban lebih kecil. Latihan: Mengapa setelan Ir pada MCCB termal-magnetik harus ditinjau ulang bila suhu dalam panel mencapai 50 °C?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain relai termal motor khusus kontaktor IEC 60947-4-1.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan koordinasi selektivitas kurva TCC pada Bab 12 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel tombol Ir langsung ke angka maksimum 1,0 × In padahal KHA kabel hasil derating lebih kecil daripada In.</p>
  </details>

  <details>
  <summary><h3>D. Unit trip elektronik MCCB: fungsi LSIG dan akurasi pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan sensor arus solid-state dan mikroprosesor untuk proteksi presisi tinggi di panel utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca dan mengkonfigurasi parameter dasar proteksi elektronik L, S, I, dan G pada MCCB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L (Long-time): proteksi beban lebih presisi tinggi dengan pilihan kelas waktu tr</li>
    <li>S (Short-time): penundaan singkat (tsd) untuk mendukung koordinasi selektivitas</li>
    <li>I (Instantaneous): pemutusan cepat pada gangguan berat dekat busbar</li>
    <li>G (Ground-fault): deteksi arus sisa/gangguan tanah berbasis penjumlahan vektor CT</li>
    <li>Sumber: IEC 60947-2:2024 klausul 5.7.3 dan Annex</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>LSIG ialah singkatan empat fungsi proteksi elektronik: Ir (L), Isd dan tsd (S), Ii (I), serta Ig dan tg (G). Pengukuran internal memakai sensor arus tanpa bergantung pada pembengkokan bimetal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konfigurasikan L sesuai KHA kabel (IB ≤ Ir ≤ IZ). Gunakan S (misal Isd = 4–8× Ir, tsd = 0,1–0,2 s) bila MCCB berperan sebagai induk atas MCB/MCCB kecil. Aktifkan I pada nilai tinggi untuk memberi ruang bagi selektivitas hilir tanpa melebihi batas termal kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MCCB elektronik 400 A digunakan sebagai pengumpan SDP dengan kabel 2×120 mm² dan 6 MCB cabang C63. Dengan menyetel tsd = 0,1 s dan Isd = 6× Ir (2.400 A), gangguan hubung singkat ringan di stop kontak lantai diputus oleh MCB tanpa memadamkan seluruh SDP. Latihan: Jelaskan keunggulan stabilitas suhu unit trip elektronik dibanding termal-magnetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman protokol komunikasi Modbus/IEC 61850 untuk SCADA di luar lingkup dasar subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung menuju unit kontrol elektronik ACB pada Bab 11 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan fungsi penundaan short-time (S) terlalu lama pada MCCB yang berada langsung di bawah batas Icw rendah tanpa mengecek ketahanan termal kabel.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan mendasar MCCB (IEC 60947-2) dan MCB (IEC 60898-1) di panel SDP</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan standar antara pemutus akhir perumahan dan pemutus industri di panel distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih secara tepat penggunaan MCB atau MCCB serta menjelaskan mengapa rating Icn tidak identik dengan Icu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MCB IEC 60898-1: dioperasikan awam, kurva tetap B/C/D, ≤ 125 A, ≤ 440 V, rating Icn</li>
    <li>MCCB IEC 60947-2: dioperasikan personel terlatih, rating hingga 1.600 A+, ≤ 1.000 V, rating Icu/Ics</li>
    <li>Perbedaan batas trip konvensional dan aksesibilitas penggantian pada rel DIN vs baut</li>
    <li>Penggunaan MCB ganda standar (60898-1 dan 60947-2) pada SDP komersial</li>
    <li>Sumber: IEC 60898-1:2015+A1:2019 dan IEC 60947-2:2024</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Icn adalah kapasitas pemutusan hubung singkat pengenal MCB untuk penggunaan rumah tangga menurut IEC 60898-1 (kA rms); kurva B (3–5×In), C (5–10×In), D (10–20×In).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan MCB IEC 60898-1 untuk sirkuit akhir lampu dan kotak kontak (≤ 63 A) dengan nilai Icn melebihi arus gangguan lokal. Gunakan MCCB IEC 60947-2 untuk incoming SDP, feeder motor/AC besar, atau lokasi dengan arus hubung singkat di atas 15–25 kA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP lantai gedung tepat di sebelah MDP, arus gangguan prospektif mencapai 18 kA. Memasang MCB murah berlabel 'Icn = 6 kA' akan sangat berbahaya jika terjadi hubung singkat di terminal MCB. Solusinya adalah memakai MCB kelas industri 25 kA (IEC 60947-2) atau memanfaatkan kombinasi cascading teruji dengan MCCB induk. Latihan: Identifikasi tiga perbedaan fisik utama antara MCB rel DIN dan MCCB 250 A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci MCB perumahan di luar papan panel komersial dicakup oleh buku instalasi rumah tangga.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembahasan pemutus utama ACB di Bab 11 dan koordinasi cascading di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap label '10 kA' pada MCB rumah tangga memiliki urutan uji dan ketahanan layanan yang sama persis dengan 'Icu 10 kA' pada MCCB industri.</p>
  </details>

  <details>
  <summary><h3>F. Aksesori MCCB: kontak bantu, koil trip, dan pengunci mekanis</h3></summary>
  <p><strong>Catatan:</strong> Kelengkapan indikator status, pemutusan jarak jauh, dan interlock pengaman pada pengumpan SDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih dan menempatkan aksesori internal-eksternal MCCB untuk kebutuhan kendali dan keselamatan operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontak bantu (auxiliary contact OF) dan alarm trip (SD) untuk pemantauan status ON/OFF/TRIP</li>
    <li>Koil pembuka jarak jauh (shunt trip MX) dan undervoltage release (MN)</li>
    <li>Pegangan putar eksternal (extended rotary handle) dengan gembok pintu</li>
    <li>Interlock mekanis antar-dua MCCB untuk skema transfer sumber kecil PLN–Genset</li>
    <li>Sumber: IEC 60947-2:2024 dan katalog aksesori MCCB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>OF (auxiliary contact) melaporkan posisi buka-tutup kontak utama; SD (trip alarm contact) hanya berubah status bila pemutus terbuka akibat gangguan atau tombol test.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tegangan koil kontrol (24 V DC / 230 V AC) dengan sistem daya kontrol panel. Pasang interlock mekanis pelat geser atau kawat bila dua MCCB melayani dua sumber berbeda yang dilarang paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MCCB 400 A pada panel pompa kebakaran dilengkapi kontak bantu OF/SD menuju panel alarm gedung serta pegangan putar pintu (rotary handle) dengan gembok padlockable sehingga teknisi dapat mengunci posisi OFF saat merawat pompa. Latihan: Jelaskan perbedaan informasi lampu indikator yang disuplai dari kontak OF dibanding kontak SD.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi pengawatan alarm ke jaringan SCADA atau PLC dibahas di rumpun Instalasi Industri dan Pusat Kendali Motor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan pemutus utama MCCB di Bab 10 sebelum beralih ke ACB pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lampu indikator TRIP menggunakan kontak bantu biasa (OF) sehingga operator tidak dapat membedakan apakah breaker dimatikan manual atau trip akibat gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemutus Sirkuit Udara (ACB) untuk Panel Utama MDP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi, kategori selektivitas B, unit kontrol elektronik, aksesori pengoperasian, dan pemeliharaan Air Circuit Breaker (ACB) yang digunakan sebagai pemutus masuk utama serta bus-coupler pada MDP berarus tinggi.</p>

  <details>
  <summary><h3>A. Konstruksi tipe fixed dan withdrawable serta posisi connected-test-isolated</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan dudukan mekanis ACB agar sesuai kebutuhan kemudahan pemeliharaan dan isolasi aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan ACB tipe fixed terhadap withdrawable serta mengoperasikan tiga posisi mekanis kerangka laci (chassis).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe fixed: terminal langsung dibaut ke busbar, ekonomis namun butuh padam total untuk ganti</li>
    <li>Tipe withdrawable (draw-out): pemutus ditarik di atas rel laci tanpa melepas baut busbar</li>
    <li>Tiga posisi standar: Connected (utama & kontrol terhubung), Test (hanya kontrol aktif), Isolated (terpisah aman)</li>
    <li>Rana otomatis (safety shutters) yang menutup terminal hidup saat ACB ditarik keluar</li>
    <li>Sumber: IEC 60947-2:2024 klausul 4 dan IEC 61439-2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Withdrawable ACB terdiri dari dua bagian: bodi pemutus bergerak dan sasis tetap (cradle); shutter adalah pelat isolasi penutup otomatis rahang kontak tetap bertegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ACB tipe withdrawable pada incoming MDP utama dan bus-coupler gedung bertingkat/rumah sakit. Saat perawatan, posisikan breaker pada OFF, engkol ke posisi Isolated, verifikasi rana tertutup rapat, lalu kunci dengan gembok LOTO.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP 2.500 A gedung rumah sakit, uji fungsi koil shunt trip tahunan dilakukan dengan memindahkan ACB ke posisi Test sehingga sumber daya 400 V ke busbar terputus aman sementara sirkuit kontrol 24 V DC / 230 V AC tetap aktif. Latihan: Mengapa posisi Test sangat membantu selama komisioning awal panel?</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur LOTO lengkap dan analisis APD arc flash berada di rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan arsitektur bus-coupler Bab 1 dan menggunakan sambungan fleksibel dari Bab 8 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menarik tuas engkol ACB withdrawable ke luar ketika kontak utamanya masih berada dalam keadaan tertutup (ON) sehingga merusak mekanisme interlock.</p>
  </details>

  <details>
  <summary><h3>B. Kategori selektivitas B dan rating ketahanan waktu singkat Icw (1 s / 3 s)</h3></summary>
  <p><strong>Catatan:</strong> Kemampuan khas ACB menahan arus gangguan besar selama beberapa ratus milidetik demi selektivitas penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengevaluasi syarat rating Icw (1 s atau 3 s) untuk memastikan ACB tahan menahan gangguan hingga pemutus hilir selesai memutus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Utilization Category B: mampu menahan arus gangguan dengan tunda sengaja</li>
    <li>Arti Icw = 65 kA / 1 s dan Icw = 50 kA / 3 s terhadap beban termal/elektrodinamik</li>
    <li>Perbandingan energi termal I²t untuk Icw 1 s vs 3 s (faktor 3× lipat)</li>
    <li>Kesesuaian nilai Icw ACB dengan Icw busbar utama MDP</li>
    <li>Sumber: IEC 60947-2:2024 klausul 4.3.6 dan 4.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Icw adalah arus hubung singkat tahan waktu singkat (kA rms) disertai durasi waktu pengenal t (biasanya 1 s atau 3 s); Category B menandakan ketahanan selektivitas waktu penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan nilai Icw ACB ≥ arus gangguan prospektif maksimum Ik″ pada busbar utama selama waktu tunda selektivitas tertinggi (umumnya 0,3–0,5 s). Periksa juga kecocokan nilai Icw antara ACB incoming dan konstruksi busbar dari Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP memiliki arus hubung singkat Ik″ = 42 kA. Pemilihan ACB Cat. B dengan Icw = 50 kA / 1 s menjamin pemutus mampu menahan arus gangguan 42 kA sambil menunggu selama 0,4 s bila ada MCCB cabang yang sedang memutus gangguan. Bila disetel tanpa tunda pada MCCB 42 kA, energi termal masih berada di bawah batas Icw²×1 s = 2.500 kA²s. Latihan: Mengapa Icw tanpa penyebutan durasi detik tidak sah sebagai spesifikasi teknis?</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi rinci dengan pemutus cabang diuraikan secara komprehensif di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan ketahanan busbar Bab 7 Subbab E dengan kinerja pemutus utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pemutus kategori A pada incoming MDP dengan waktu tunda buatan sehingga kontak utama terbakar sebelum sempat membuka.</p>
  </details>

  <details>
  <summary><h3>C. Kontrol elektronik ACB: long-time, short-time, instantaneous, dan earth-fault</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi otak proteksi digital ACB untuk menyeimbangkan keandalan daya dan kecepatan pemutusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan setelan kurva L, S, I, dan G serta opsi kurva I²t ON/OFF pada unit trip ACB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setelan L (Ir = 0,4–1,0×In) dan tunda tr pada 6×Ir untuk melindungi trafo/busbar</li>
    <li>Setelan S (Isd = 1,5–10×Ir) dengan pilihan waktu tsd tetap (flat) atau kurva I²t</li>
    <li>Setelan I (Ii = 2–15×Ir atau OFF) sesuai nilai Icw sistem</li>
    <li>Fungsi tambahan seperti thermal memory, alarm beban lebih, dan pencatatan riwayat gangguan</li>
    <li>Sumber: IEC 60947-2:2024 dan manual pabrikan ACB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal memory adalah fitur perangkat lunak yang menyimpan riwayat panas akibat beban lebih berulang sehingga kurva trip berikutnya lebih cepat; kurva I²t memberikan energi tetap di zona short-time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aktifkan fungsi L di bawah kapasitas nominal trafo/busbar. Untuk selektivitas penuh atas MCCB hilir, atur S dengan tsd = 0,2–0,4 s dan sesuaikan Ii di atas arus gangguan ujung jauh feeder. Catat setiap parameter setelan dalam logbook komisioning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 1.600 kVA (In sekunder ≈ 2.309 A) menyuplai MDP dengan ACB 2.500 A. Setelan Ir = 0,92 × 2.500 = 2.300 A (melindungi trafo 100%). Bila digunakan dua tingkat MCCB di hilir, tsd ACB diatur 0,3 s (dengan I²t OFF) agar memberi jarak aman terhadap tsd MCCB 0,1 s. Latihan: Kapan fungsi Instantaneous (I) pada ACB incoming boleh diatur OFF?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proteksi diferensial trafo atau relai tegangan menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar operasional untuk kurva koordinasi TCC pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan thermal memory secara sembarangan sehingga ACB mengizinkan arus beban lebih berulang memanaskan busbar tanpa trip.</p>
  </details>

  <details>
  <summary><h3>D. Mekanisme penutupan bermotor, koil pembuka (shunt trip), dan undervoltage</h3></summary>
  <p><strong>Catatan:</strong> Aksesori kendali elektrik yang memungkinkan operasi jarak jauh dan pengamanan otomatis ACB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang koneksi fungsional antara motor charging, closing coil, shunt trip, dan undervoltage release (UVR).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Motor pengisi pegas (spring charging motor) dan indikator pegas terisi (charged/discharged)</li>
    <li>Closing coil (XF) untuk menutup kontak dari jarak jauh melalui ATS/AMF</li>
    <li>Shunt trip (MX) untuk pembukaan cepat dari tombol emergency stop atau relay eksternal</li>
    <li>Undervoltage release (MN/UVR) untuk trip otomatis saat tegangan suplai hilang atau turun drastis</li>
    <li>Sumber: IEC 60947-2:2024 dan diagram kontrol ACB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MX (shunt trip) ialah koil pembuka yang bekerja saat diberi tegangan sesaat; MN (undervoltage release) ialah koil pengaman yang menjaga kontak tetap bisa ditutup hanya selama tegangan kontrol normal (> 70–85% Un).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan sumber tegangan kontrol (misal 24 V DC dari baterai panel atau 230 V AC UPS) andal. Untuk tombol Emergency Stop dengan koil pembuka jarak jauh (MX), wajibkan suplai kontrol andal berpenyangga baterai (24 V DC) atau UPS. Apabila dikehendaki skema fail-safe (breaker langsung terbuka saat kabel kontrol putus atau daya kontrol hilang), gunakan undervoltage release (MN) dengan pertimbangan kesiapan prosedur penutupan saat cold-start.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP ruang genset tanpa baterai kontrol 24 V DC terpisah, penggunaan UVR 230 V AC murni sering menyebabkan ACB incoming PLN langsung trip setiap kali terjadi kedip tegangan singkat 150 ms. Menambahkan modul time-delay pada UVR (tunda 0,5 s) mengatasi trip palsu tersebut. Latihan: Bedakan konsekuensi putusnya kabel suplai kontrol terhadap koil MX dibanding koil MN.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengawatan PLC logika transfer otomatis penuh berada di rumpun Instalasi Industri dan Pusat Kendali Motor.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan skema pengumpan ganda PLN-Genset di Bab 1 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua tegangan kontrol berbeda (misal AC dan DC) pada satu terminal kumparan koil shunt tanpa memeriksa label rating tegangan.</p>
  </details>

  <details>
  <summary><h3>E. Pemeliharaan ruang pemadam busur (arc chute) dan pemeriksaan kontak utama</h3></summary>
  <p><strong>Catatan:</strong> Inspeksi fisik terencana guna memastikan keandalan pemutusan ACB setelah bertahun-tahun operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar periksa inspeksi visual arc chute, keausan kontak utama/busur, dan pelumasan mekanisme pegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan jelaga karbon, retakan dinding isolasi, dan peleburan pelat de-ion arc chute</li>
    <li>Pengecekan batas ketebalan kontak utama (main contact) dan kontak busur (arcing contact)</li>
    <li>Pengukuran resistansi kontak (micro-ohmmeter / Ductor test) tiap fasa</li>
    <li>Pembersihan debu kering dan larangan melumasi kontak arus listrik dengan gemuk umum</li>
    <li>Sumber: panduan perawatan pabrikan ACB & NFPA 70B / praktik industri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi kontak statis ialah hambatan melewati kontak tertutup penuh ACB yang diukur dengan arus uji DC tinggi (≥ 100 A DC) dalam satuan μΩ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah trip akibat gangguan hubung singkat berat atau setiap 1–3 tahun pemeliharaan rutin, tarik ACB ke rak perawatan. Buka penutup arc chute, bersihkan residu dengan vakum kering/kain bebas serat, cek indikator keausan kontak, dan ukur resistansi kontak antar-fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pengujian micro-ohmmeter tiga fasa sebuah ACB 1.600 A, terbaca L1 = 22 μΩ, L2 = 24 μΩ, dan L3 = 78 μΩ. Perbedaan lebih dari tiga kali lipat pada fasa L3 menandakan keausan parah kontak atau kendurnya baut rahang belakang sehingga memerlukan servis sebelum dioperasikan lagi. Latihan: Mengapa pelumas mineral standar dilarang disemprotkan pada ruang pemadam busur?</p>
  <h4>Batas Cakupan</h4>
  <p>Rekondisi pabrik komponen mekanis internal presisi tetap menjadi kewenangan pusat servis resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur pengujian lapangan dan termografi pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengamplas kasar permukaan kontak berlapis perak sehingga menghilangkan lapisan konduktif berharga dan mempercepat oksidasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Koordinasi Proteksi: Selektivitas, Cascading, dan Back-up</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prinsip koordinasi antara pemutus hulu (ACB/MCCB) dan pemutus hilir (MCCB/MCB) agar hanya pemutus terdekat dengan titik gangguan yang terbuka, tanpa mengorbankan keselamatan panel.</p>

  <details>
  <summary><h3>A. Selektivitas arus berdasarkan perpotongan kurva waktu-arus (TCC)</h3></summary>
  <p><strong>Catatan:</strong> Metode paling sederhana untuk mencapai diskriminasi pemutusan pada arus gangguan rendah hingga menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca grafik Time-Current Characteristic (TCC) dan menentukan batas arus selektivitas maksimum (Is) antar-dua pemutus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penumpukan kurva termal-magnetik pemutus hulu (Q1) dan hilir (Q2) pada skala log-log</li>
    <li>Aturan praktis rasio arus nominal In1 / In2 ≥ 1,6 hingga 2,5 untuk beban lebih</li>
    <li>Titik persimpangan kurva saat arus gangguan melampaui ambang magnetik Ii kedua pemutus</li>
    <li>Perbedaan antara selektivitas total (full) dan parsial (partial)</li>
    <li>Sumber: IEC 60947-2 Annex A dan panduan koordinasi pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Is adalah batas arus selektivitas (kA), yaitu arus gangguan tertinggi di mana hanya pemutus hilir Q2 yang trip; TCC adalah grafik logaritmik waktu pemutusan (s) terhadap arus (A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot pita atas kurva Q2 (toleransi maksimum) dan pita bawah kurva Q1 (toleransi minimum) pada grafik log-log yang sama. Area di mana tidak terjadi tumpang tindih adalah rentang selektivitas penuh. Periksa batas arus gangguan nyata (Ik″) terhadap nilai Is.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP terdapat MCCB induk 250 A (Ii = 2.500 A) dan cabang MCB C32 (Ii = 320 A). Untuk gangguan arus kecil 1.000 A, MCB trip dalam < 10 ms sedangkan MCCB belum merespons magnetik sehingga selektivitas tercapai. Namun bila gangguan 8.000 A terjadi di stop kontak, kedua pemutus sama-sama merasakan > Ii sehingga dapat trip bersamaan tanpa selektivitas energi. Latihan: Gambarkan secara skematis dua pita kurva TCC yang berpotongan pada 3 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perpotongan kurva TCC motor starter kontaktor-TOR tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kurva trip MCCB dari Bab 10 dan mengantarkan teknik tunda waktu pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hanya nilai arus nominal (In) antara MCCB dan MCB sambil berasumsi bahwa 'selama lebih besar pasti selektif'.</p>
  </details>

  <details>
  <summary><h3>B. Selektivitas waktu melalui penundaan short-time (tsd) pada ACB dan MCCB</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan vertikal pada kurva TCC untuk menjamin pemutus hulu menunggu gangguan hilir padam lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun tangga waktu tunda (time grading) antar-level MDP, SDP utama, dan sub-panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah waktu (grading margin) tipikal 100–200 ms antar-tingkat elektronik</li>
    <li>Penggunaan kurva tsd datar (flat) vs I²t untuk menyesuaikan beban hilir</li>
    <li>Batas maksimum waktu tunda yang dibatasi oleh Icw busbar dan kurva kerusakan trafo</li>
    <li>Mengapa penundaan hanya valid bagi pemutus yang sanggup menahan arus gangguan sesaat</li>
    <li>Sumber: IEC 60947-2 Annex A dan IEC 60364-5-53</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>tsd adalah setelan penundaan waktu pemutusan singkat (s); grading margin Δt adalah selisih waktu total termasuk waktu buka mekanis pemutus hilir dan reset elektronik hulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tangga waktu dari hilir ke hulu: MCB cabang = 0 s (instan) → MCCB SDP = tsd 0,1 s → ACB MDP = tsd 0,25–0,3 s. Verifikasi bahwa energi termal I²t selama 0,3 s masih di bawah batas aman kabel feeder serta rating Icw busbar utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga tingkat panel gedung memiliki waktu tunda berjenjang: SDP lantai (MCCB elektronik, tsd = 0,1 s), MDP cabang (MCCB Cat. B, tsd = 0,25 s), dan incoming MDP (ACB, tsd = 0,4 s). Jika terjadi gangguan di lantai 3, pemutus SDP memutus total dalam ~120 ms sebelum ACB MDP menyelesaikan hitung mundurnya. Latihan: Apa risikonya jika selisih waktu tsd antar-level hanya disetel 20 ms?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemasangan relay proteksi jarak atau diferensial jaringan utilitas dibahas di rumpun Sistem Proteksi dan Relai.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan fitur Cat. B dan Icw dari Bab 11 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk terlalu banyak tingkat tangga waktu tunda sehingga waktu pemutusan total di MDP melampaui 0,8 s dan memicu bahaya busur api ekstrem.</p>
  </details>

  <details>
  <summary><h3>C. Selektivitas energi dan pembatasan arus puncak oleh pemutus pengaman</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kecepatan pemutusan ultra-cepat (current-limiting) agar gangguan besar di hilir tidak menggerakkan hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan konsep energi lewat (let-through energy I²t) dan membaca tabel selektivitas energi resmi pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kontak tolak-elektrodinamik (blow-open) pada pemutus pembatas arus</li>
    <li>Pemangkasan arus puncak sesaat sebelum mencapai nilai penuh ip</li>
    <li>Mengapa kurva TCC konvensional tidak memadai untuk menilai selektivitas di bawah 10 ms</li>
    <li>Ketergantungan mutlak pada tabel teruji pabrikan untuk pasangan Q1–Q2</li>
    <li>Sumber: IEC 60947-2 Annex A dan laporan uji pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I²t let-through ialah integral kuadrat arus terhadap waktu selama proses pemutusan (A²·s); current-limiting breaker mampu membuka kontak dalam waktu < 5 ms.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil datasheet uji selektivitas energi resmi dari pabrikan untuk pasangan persis Q1 dan Q2 (merek, seri, frame, dan tegangan sama). Pastikan nilai arus batas selektivitas Is pada tabel tersebut ≥ arus hubung singkat titik pasang Ik″.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP 400 V dengan Ik″ = 25 kA, MCCB induk 250 A dan MCCB cabang 100 A sama-sama berjenis current-limiting. Kurva TCC statis tampak tumpang tindih di atas 2 kA, namun tabel uji pabrikan menyatakan pasangan tersebut tetap selektif penuh hingga 36 kA karena pemutus 100 A membatasi I²t jauh di bawah ambang trip hulu. Latihan: Jelaskan mengapa mencampur dua merek breaker berbeda membatalkan klaim selektivitas energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan fisika busur mikroskopik di dalam kontak pembatas arus tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep cascading/back-up pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar selektivitas energi dari hasil tebakan manual atau mencampur tabel merek A dengan pemutus merek B.</p>
  </details>

  <details>
  <summary><h3>D. Penerapan cascading (back-up protection) berbasis tabel teruji pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Strategi menekan biaya dengan memasang pemutus hilir berkapasitas kA lebih rendah yang dilindungi pemutus hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan prinsip back-up protection (cascading) secara sah sesuai IEC 60947-2 tanpa melanggar aspek keselamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat utama: pemutus hulu Q1 membatasi arus puncak sehingga Q2 yang lebih kecil selamat</li>
    <li>Peningkatan kapasitas pemutusan efektif Q2 melampaui nilai Icu mandirinya</li>
    <li>Perbedaan tujuan cascading (penghematan biaya kA) dibanding selektivitas (kontinuitas)</li>
    <li>Kewajiban mencantumkan label peringatan cascading pada pintu panel</li>
    <li>Sumber: IEC 60947-2 Annex A dan tabel koordinasi pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cascading (back-up protection) ialah koordinasi dua pemutus seri di mana pemutus hulu Q1 membantu pemutus hilir Q2 memutus arus gangguan yang melampaui Icu/Icn mandiri Q2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya terapkan cascading jika pasangan Q1–Q2 tercantum eksplisit dalam tabel uji resmi pabrikan untuk tegangan Ue yang sama. Dokumentasikan label kombinasi tersebut di dalam SLD dan pelat dalam panel agar teknisi tidak mengganti Q2 dengan merek lain di masa depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dekat trafo terdapat Ik″ = 20 kA. Memasang MCB cabang 20 kA mahal untuk seluruh 24 sirkuit lampu dapat diatasi melalui cascading: satu MCCB pembatas arus hulu Icu 36 kA melindungi deretan MCB Icn 6 kA yang dinyatakan tabel pabrikan lolos uji cascading hingga 25 kA. Latihan: Mengapa cascading sering kali mengorbankan selektivitas saat gangguan berat terjadi?</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi sekering (fuse) HRC tidak dirinci penuh kecuali sebagai catatan pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keterbatasan Icn MCB pada Bab 10 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MCCB merek A sebagai induk dan MCB merek B sebagai cabang lalu mengklaim aman cascading tanpa sertifikat uji kombinasi.</p>
  </details>

  <details>
  <summary><h3>E. Zone Selective Interlocking (ZSI) untuk mempercepat pemutusan gangguan busbar</h3></summary>
  <p><strong>Catatan:</strong> Sistem komunikasi sinyal kabel antar-unit trip agar gangguan di dalam MDP diputus cepat tanpa menunggu tsd.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggambarkan prinsip kerja sinyal restraint ZSI antara ACB MDP dan MCCB SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kabel sinyal ZSI yang menghubungkan pemutus hilir ke hulu</li>
    <li>Skenario gangguan di hilir (SDP): SDP mengirim sinyal blok/penahan ke MDP agar MDP menunggu tsd</li>
    <li>Skenario gangguan tepat di busbar MDP: tidak ada sinyal dari SDP, sehingga MDP trip instan</li>
    <li>Pengurangan drastis energi insiden arc flash pada busbar utama</li>
    <li>Sumber: IEC 60947-2 dan sistem ZSI pabrikan switchgear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ZSI (Zone Selective Interlocking) adalah logika antar-unit trip elektronik menggunakan sinyal listrik tegangan rendah yang meniadakan penundaan waktu saat gangguan terjadi di zona busbar sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan terminal ZSI-out setiap pemutus cabang SDP ke terminal ZSI-in pemutus induk ACB MDP. Lakukan uji injeksi arus sekunder saat komisioning untuk memastikan sinyal restraint bekerja benar dan kabel terpasang bebas gangguan elektromagnetik (gunakan kabel twisted shielded).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila terjadi hubung singkat 40 kA langsung di batang busbar MDP dengan ZSI aktif, ACB induk memutus dalam ~50 ms (bukan 350 ms seperti tanpa ZSI). Energi insiden arc flash turun hingga hampir tujuh kali lipat (proporsional waktu). Latihan: Apa yang terjadi jika kabel sinyal ZSI ke salah satu SDP putus secara tidak sengaja?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem interlocking optik/relai proteksi tegangan menengah IEC 61850 GOOSE.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar mitigasi energi gangguan cepat yang dibahas lebih lanjut pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang ZSI hanya sebagai perangkat lunak aktif tanpa memasang kabel pengunci fisik antar-unit trip di lapangan.</p>
  </details>

  <details>
  <summary><h3>F. Prosedur penyusunan laporan studi koordinasi proteksi panel</h3></summary>
  <p><strong>Catatan:</strong> Standarisasi dokumentasi hasil simulasi TCC, tabel selektivitas, dan rekomendasi setting final untuk serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun struktur laporan koordinasi proteksi panel MDP–SDP yang siap diaudit oleh konsultan pengawas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar data masukan wajib: daya/impedansi trafo, panjang/ukuran kabel feeder, model pemutus</li>
    <li>Penyajian grafik kurva TCC berlapis lengkap dengan batas termal kerusakan kabel (I²t)</li>
    <li>Tabel matriks selektivitas dan cascading antar-pasangan Q1–Q2 lengkap dengan nilai kA</li>
    <li>Lembar rekap setelan final (setting sheet) seluruh dial Ir, tr, Isd, tsd, Ii, dan Ig</li>
    <li>Sumber: IEC 60947-2:2024 Annex A dan praktik rekayasa konsultan MEP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setting sheet ialah lembar instruksi resmi bernilai numerik yang menjadi acuan teknisi komisioning saat memutar dial unit trip di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun laporan dalam lima bagian: (1) SLD dan data impedansi, (2) tabel arus gangguan Ik″ & ip tiap busbar, (3) evaluasi Icu/Ics/Icw, (4) plot TCC + tabel selektivitas/cascading, dan (5) setting sheet bertanda tangan insinyur perancang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada serah terima gedung kampus, laporan koordinasi menemukan satu MCCB 630 A memiliki nilai Isd bawaan pabrik 10× sehingga melampaui arus gangguan ujung jauh kabel 150 mm² (4.200 A). Perubahan setting ke Isd = 5× Ir langsung tertulis pada setting sheet dan diverifikasi ulang di panel. Latihan: Sebutkan tiga dokumen minimal yang wajib dilampirkan jika studi mengklaim cascading.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak komersial tertentu (misal ETAP atau DIgSILENT) bersifat agnostik; buku ini fokus pada validitas data dan keputusan teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi dokumen acuan langsung pada pengujian fungsi komisioning Bab 19 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan setting unit trip elektronik pada posisi bawaan pabrik (default) karena tidak pernah diterbitkan setting sheet final dari studi koordinasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Proteksi Arus Gangguan Tanah dan Pengukuran pada Panel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sistem deteksi kebocoran arus ke tanah (ground-fault dan RCD), instrumentasi ukur digital (CT/VT/power meter), dampak harmonisa terhadap akurasi RMS, serta penempatan proteksi tegangan surja (SPD) di dalam MDP/SDP.</p>

  <details>
  <summary><h3>A. Perbedaan proteksi gangguan tanah langsung (ground-fault) dan arus sisa (RCD)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan fungsi antara pencegahan kerusakan peralatan busbar akibat gangguan tanah dan keselamatan jiwa terhadap kejut listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih jenis proteksi arus gangguan tanah (G pada breaker vs RCCB/RCBO/ELCB) berdasarkan ambang arus dan tujuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proteksi Ground-Fault (fungsi G): ambang 100 A hingga 1.200 A untuk mencegah kebakaran panel pada TN-S</li>
    <li>RCD (Residual Current Device): ambang 30 mA (proteksi jiwa), 100–300 mA (proteksi kebakaran kabel)</li>
    <li>Pemilihan tipe AC, A, F, dan B untuk beban berharmonisa atau komponen DC</li>
    <li>Larangan menempatkan RCD 30 mA langsung sebagai pemutus induk seluruh gedung</li>
    <li>Sumber: IEC 60364-4-41, IEC 60947-2 Annex B (CBR), dan PUIL 2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IΔn ialah arus sisa pengenal pemutusan (mA atau A); CBR adalah circuit-breaker incorporating residual current protection.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan prinsip seleksi berjenjang: gunakan fungsi G (atau CBR tunda 0,1–0,3 s) pada MDP untuk melindungi busbar dan mencegah padam total; tempatkan RCD 300 mA tipe S di SDP bila risiko kebakaran tinggi; pasang RCD 30 mA hanya di sirkuit akhir kotak kontak dan area basah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gedung 5 lantai dengan arus bocor kapasitas kabel alami total ~80 mA, memasang RCD 30 mA tunggal di incoming MDP menyebabkan trip terus-menerus setiap saat. Memasang RCD 30 mA secara terdesentralisasi di tiap kelompok stop kontak ruangan menghilangkan trip palsu dan menjaga keselamatan. Latihan: Tentukan tipe RCD (AC vs A vs B) untuk pengisi daya kendaraan listrik (EV charger) di SDP parkir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pembumian luar panel seperti sumur elektroda batang.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti konfigurasi TN-S/TN-C-S/TT dari Bab 1 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu perangkat RCD 30 mA tanpa tunda di pangkal SDP lantai yang menyuplai puluhan komputer sehingga memicu nuisance tripping.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan sensor CT nol-urutan (core-balance CT) dan risiko saturasi inti</h3></summary>
  <p><strong>Catatan:</strong> Cara kerja dan aturan pemasangan trafo arus penjumlah vektor (ZCT/CBCT) di dalam ruang kabel panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memasang ketiga fasa dan netral dengan benar melewati jendela ZCT serta menghindari kesalahan lewat penghantar PE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua penghantar aktif (L1, L2, L3, dan N) harus melewati jendela ZCT bersamaan</li>
    <li>Penghantar PE dilarang masuk melewati jendela ZCT agar arus gangguan dapat terdeteksi</li>
    <li>Jika kabel berpelindung (screen/armour) melewati ZCT, ikatan pembumiannya harus dilewatkan balik</li>
    <li>Pemilihan diameter jendela dan rating arus primer terhadap risiko saturasi magnetik saat gangguan besar</li>
    <li>Sumber: IEC 61869-2 dan panduan aplikasi relay arus sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ZCT (Zero-Sequence Current Transformer) ialah sensor toroidal tunggal yang mengukur penjumlahan vektor arus I_L1 + I_L2 + I_L3 + I_N = I_g (arus gangguan tanah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jarak belokan kabel masuk ZCT terpusat secara simetris guna menekan efek fluks bocor asimetris akibat arus asutan motor besar. Hubungkan belitan sekunder ZCT ke relay ELR (Earth Leakage Relay) menggunakan kabel terpilin (twisted pair).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada uji komisioning SDP pompa, relay ELR langsung trip saat motor 55 kW dinyalakan meskipun tidak ada kebocoran tanah. Pemeriksaan menemukan kabel PE hijau-kuning ikut dimasukkan ke lubang ZCT bersama kabel daya sehingga arus gangguan tidak seimbang. Mengeluarkan kabel PE menyelesaikan masalah. Latihan: Gambarkan jalur pengembalian kabel pembumian screen jika gland kabel armour dipasang di atas ZCT.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mendalam kurva magnetisasi B–H baja silikon inti toroid di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung akurasi pengukuran arus sisa pada Subbab A dan penataan ruang kabel Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan hanya tiga fasa L1-L2-L3 tanpa kabel N ke dalam ZCT pada panel beban satu fasa sehingga arus kerja netral dianggap arus bocor.</p>
  </details>

  <details>
  <summary><h3>C. Penempatan power meter digital, CT kelas ukur, dan VT untuk MDP/SDP</h3></summary>
  <p><strong>Catatan:</strong> Integrasi sistem pemantauan tegangan, arus, daya aktif/reaktif, dan energi di pintu depan panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan spesifikasi rasio CT, kelas akurasi, beban sekunder (burden VA), dan perlindungan sekering VT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan CT kelas ukur (0,2; 0,5; 1,0) vs CT kelas proteksi (5P10 / 10P10)</li>
    <li>Pemilihan rasio primer CT ~1,2–1,5× arus beban maksimum dan standar sekunder 5 A atau 1 A</li>
    <li>Perhitungan beban (burden VA) kabel sekunder menuju meter agar akurasi tidak meleset</li>
    <li>Kewajiban shorting terminal block (uji CT) agar sekunder tidak pernah terbuka saat berarus</li>
    <li>Sumber: IEC 61869-2 dan IEC 62053</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Burden ialah daya semu total yang terbeban pada sekunder CT (VA); kelas 0,5 menyatakan kesalahan rasio maksimum ±0,5% pada arus pengenal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang terminal blok hubung singkat khusus (test terminal block) antara CT dan power meter sehingga meter dapat dilepas aman saat panel bertegangan. Untuk jarak kabel CT > 5 m, gunakan luas penampang ≥ 2,5–4 mm² atau pilih CT sekunder 1 A untuk menekan rugi I²R kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MDP 1.600 A memakai CT rasio 2.000/5 A kelas 0,5 dengan burden pengenal 15 VA. Power meter memakan 2 VA dan kabel sekunder 4 mm² pulang-pergi 6 m (R ≈ 0,05 Ω) memakan 5² × 0,05 = 1,25 VA. Total burden = 3,25 VA < 15 VA (aman dan akurat). Latihan: Mengapa rangkaian sekunder CT yang terbuka saat panel berbeban dapat menghasilkan tegangan puncak berbahaya ribuan volt?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman server BMS/EMS pengumpul data energi berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan tata letak pintu ergonomis pada Bab 18 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai MCB cabang atau sekering pemutus di sisi sekunder CT sehingga bila putus langsung menciptakan bahaya rangkaian sekunder terbuka.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh distorsi harmonisa terhadap pembacaan RMS sejati (True RMS)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan baca arus dan daya pada gedung yang didominasi beban inverter, komputer, dan LED.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan perbedaan meter True-RMS terhadap average-sensing serta menafsirkan faktor puncak (crest factor) beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa meter rata-rata (average-sensing) membaca 20–40% lebih rendah pada arus terdistorsi</li>
    <li>Definisi nilai RMS sejati berbasis integral kuadrat gelombang sesaat</li>
    <li>Pengaruh bandwidth cuplikan meter hingga harmonisa ke-31 atau ke-50</li>
    <li>Keterkaitan pembacaan arus netral True-RMS dengan perhitungan dimensi Bab 5 Subbab E</li>
    <li>Sumber: IEEE 519 dan IEC 61000-4-30</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>True-RMS = √[(1/T) ∫ i(t)² dt]; Crest Factor (CF) ialah rasio arus puncak terhadap arus RMS (gelombang sinus murni memiliki CF = 1,414; beban SMPS dapat mencapai CF = 2,5–3,0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan spesifikasi power meter digital dan tang ampere inspeksi bertanda 'True-RMS' dengan kemampuan analisis minimal hingga harmonisa ke-31. Bandingkan hasil bacaan arus fasa dan netral untuk mendeteksi anomali pemanasan trafo atau busbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada SDP lantai server, alat ukur non-True-RMS membaca arus fasa 85 A, sedangkan meter True-RMS menunjukkan 112 A dengan THDi 48% dan arus netral 135 A. Perencanaan kapasitas hanya memakai bacaan 85 A akan menyebabkan pemutus dan busbar mengalami kelebihan beban tersembunyi. Latihan: Mengapa faktor daya sejati (PF) selalu lebih rendah atau sama dengan cos φ (displacement power factor) pada beban harmonisa?</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan filter pasif dan aktif harmonisa dibahas dalam rumpun kualitas daya terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi beban nyata terhadap ukuran busbar netral di Bab 5 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai bacaan multimeter murah tipe average-sensing saat mengaudit masalah tripping panas pada panel distribusi lampu LED.</p>
  </details>

  <details>
  <summary><h3>E. Proteksi tegangan surja (SPD) tipe 1 dan tipe 2 di dalam panel distribusi</h3></summary>
  <p><strong>Catatan:</strong> Tata letak dan pengamanan pemasangan Surge Protective Device agar efektif membuang energi surja petir dan switching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menempatkan SPD Tipe 1/2 di MDP/SDP serta memenuhi syarat panjang kabel maksimum ≤ 0,5 m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>SPD Tipe 1 (uji impuls 10/350 μs) pada MDP gedung berpenangkal petir eksternal</li>
    <li>SPD Tipe 2 (uji gelombang 8/20 μs) pada SDP dan sub-panel</li>
    <li>Efek induktansi kabel sambungan: setiap 1 m kabel menambah tegangan residu ~1 kV saat arus petir curam</li>
    <li>Penggunaan gawai proteksi cadangan (fuse/MCCB back-up) seri dengan SPD</li>
    <li>Sumber: IEC 61643-11 dan IEC 60364-5-53 klausul 534</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Up adalah tingkat proteksi tegangan SPD (kV); Iimp ialah arus impuls petir puncak Tipe 1 (kA, 10/350 μs); In adalah arus lucut nominal Tipe 2 (kA, 8/20 μs).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang SPD sedekat mungkin ke busbar utama dan terminal PE sehingga total panjang penghantar (a + b + c) ≤ 0,5 m (disarankan koneksi berbentuk V/Kelvin bila memungkinkan). Pilih Up ≤ 2,5 kV (sistem 400 V) dan koordinasikan jarak minimal 10 m antar SPD Tipe 1 dan Tipe 2 atau gunakan decoupling coil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SPD Tipe 2 memiliki Up = 1,5 kV namun dipasang menggunakan kabel 1,5 m menuju busbar PE. Saat terjadi lonjakan arus 20 kA (8/20 μs), jatuh tegangan induktif kabel ≈ 1,5 kV sehingga tegangan efektif yang sampai ke beban melonjak menjadi 3,0 kV dan dapat merusak peralatan sensitif. Latihan: Gambarkan koneksi bentuk V untuk meminimalkan induktansi kabel SPD.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan terminasi udara penangkal petir atap dibahas di rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pilihan tegangan impuls Uimp pada Bab 2 Subbab C dan tata letak internal Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggulung kabel sisa SPD menjadi lingkaran panjang agar terlihat rapi di dalam panel padahal lilitan itu menambah induktansi penghalang arus surja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Desain Enklosur, Derajat Proteksi IP (IEC 60529), dan IK</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan klasifikasi perlindungan mekanis dan lingkungan selungkup panel terhadap masuknya benda padat, air, debu korosif, dan benturan fisik sesuai standar IEC 60529 dan IEC 62262.</p>

  <details>
  <summary><h3>A. Pemaknaan digit pertama (benda padat/sentuh) dan digit kedua (air) kode IP</h3></summary>
  <p><strong>Catatan:</strong> Membaca secara presisi standar penomoran derajat proteksi selungkup panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan seluruh digit pertama (0–6) dan digit kedua (0–9) kode IP sesuai IEC 60529:1989+AMD2:2013.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Digit pertama: 0 (tanpa proteksi) hingga 5 (tahan debu terbatas) dan 6 (kedap debu total)</li>
    <li>Digit kedua: 0 hingga 4 (percikan), 5 (semprotan jet), 6 (jet kuat), 7–8 (rendam)</li>
    <li>Keterkaitan IP tinggi dengan berkurangnya ventilasi udara alami</li>
    <li>Syarat minimum pintu tertutup untuk berlakunya klaim rating IP panel</li>
    <li>Sumber: IEC 60529:1989+AMD1:1999+AMD2:2013 CSV</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode IP tersusun atas huruf 'IP' diikuti dua angka karakteristik (misal IP54: 5 = perlindungan debu terbatas dan sentuh kawat 1 mm, 4 = percikan air dari segala arah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi kondisi lingkungan instalasi (dalam ruangan ber-AC, basement lembap, luar ruang terbuka, atau area pencucian bertekanan). Cocokkan nilai IP minimum tanpa melakukan over-specifying berlebihan yang memperparah panas di dalam panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel MDP di ruang trafo dalam gedung berventilasi kering umumnya menggunakan IP42 (terlindung dari benda ≥ 1 mm dan tetesan air miring 15°). Sementara panel pompa luar ruang tanpa kanopi membutuhkan IP55 atau IP65 agar tahan semprotan air hujan berangin. Latihan: Apa perbedaan uji masuk debu antara IP5X dan IP6X?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi tahan ledakan gas berbahaya zona ATEX/IECEx.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti syarat internal IPXXB dari Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang panel IP65 kedap udara total di ruang panas tanpa sistem pendingin sehingga suhu komponen melonjak tinggi dan breaker sering trip.</p>
  </details>

  <details>
  <summary><h3>B. Pilihan IP tipikal untuk ruang panel kering, lembap, luar ruang, dan berdebu</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis seleksi rating IP berdasarkan zonasi gedung dan lingkungan industri ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merekomendasikan kode IP optimal lengkap dengan fitur kanopi dan aksesori pernapasan panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang MDP ber-AC kering: IP31–IP42 untuk keseimbangan pendinginan dan keamanan</li>
    <li>Basement / ruang pompa / parkir: IP54 dengan gasket karet penuh</li>
    <li>Area luar ruang (outdoor): IP55–IP65 ditambah atap miring (sun/rain shield)</li>
    <li>Ruang penggilingan/industri berdebu tebal: IP55 atau IP65 dengan filter khusus</li>
    <li>Sumber: IEC 60529 dan praktik standar IEC 61439-2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Double-roof (canopy) ialah atap pelindung sekunder berjarak 30–50 mm di atas panel outdoor guna meredam panas radiasi matahari langsung dan mengarahkan air hujan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan profil lingkungan: (1) sumber air (tetesan/percikan/semprotan/banjir), (2) jenis partikel (serat/debu halus konduktif), (3) paparan sinar UV. Pastikan seluruh aksesoris luar seperti lampu indikator, selektor, dan gland kabel memiliki rating IP minimal setara atau lebih tinggi dari selungkup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SDP lampu taman diletakkan di area terbuka berdebu dan terkena siraman sprinkler otomatis. Penggunaan box IP55 dengan gland kabel karet EPDM dan kanopi miring menjaga bagian dalam tetap kering dan bebas kerak. Latihan: Mengapa satu buah lubang baut kosong tanpa penutup dapat menurunkan status IP55 panel menjadi IP20?</p>
  <h4>Batas Cakupan</h4>
  <p>Panel bawah laut atau instalasi dermaga berisiko rendam permanen IP68 memerlukan panduan maritim khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan perhitungan ventilasi dan pemanas pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan selungkup baja bersertifikat IP65 lalu memotong lubang persegi besar untuk kipas murah tanpa memasang penutup filter IP55.</p>
  </details>

  <details>
  <summary><h3>C. Huruf tambahan (A–D) dan verifikasi uji masuk debu/semprotan air</h3></summary>
  <p><strong>Catatan:</strong> Memahami huruf opsional proteksi sentuh operator dan metode pengujian baku selungkup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan arti huruf A, B, C, dan D (opsional) serta prinsip verifikasi pengujian debu dan semprotan air IEC 60529.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Huruf A (punggung tangan 50 mm), B (jari 12 mm), C (alat 2,5 mm), D (kawat 1 mm)</li>
    <li>Penerapan huruf X bila satu digit tidak dispesifikasikan (misal IPXXB)</li>
    <li>Uji semprotan air IPX4 (nozel osilasi) vs IPX5 (jet nozel 6,3 mm)</li>
    <li>Uji ruang debu talkum (talcum powder) pada kondisi tekanan negatif terbatas</li>
    <li>Sumber: IEC 60529:1989+AMD2:2013 klausul 4.3 dan 13–14</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Huruf tambahan menandakan batas akses manusia ke bagian berbahaya di dalam selungkup, terutama dipakai bila akses lebih ketat daripada digit pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau sertifikat uji laboratorium independen atau laporan verifikasi OM saat menerima panel dengan klaim IP54 ke atas. Pastikan pengujian dilakukan dalam keadaan panel lengkap beserta aksesori pintu, bukan hanya kotak kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelindung bagian busbar di belakang pintu luar MDP boleh hanya memiliki kode IP20 terhadap benda jatuh miring, namun diwajibkan mencapai IPXXB terhadap jari uji 12 mm yang dimasukkan oleh teknisi. Latihan: Identifikasi arti kode 'IP43W' bila disertai huruf pelengkap cuaca.</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol kalibrasi nozel air laboratorium uji resmi tidak dijelaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keterkaitan dengan persyaratan Form > 1 di Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rating IPXXD dapat diverifikasi cukup dengan melihat secara kasat mata tanpa memastikan celah pelat tidak bisa ditembus kawat uji 1 mm.</p>
  </details>

  <details>
  <summary><h3>D. Ketahanan benturan mekanis kode IK dan ketebalan pelat baja berlapis</h3></summary>
  <p><strong>Catatan:</strong> Standar ketahanan fisik pintu dan dinding lemari panel terhadap benturan troli, perkakas, atau vandalisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih tingkat IK (IK00–IK10) menurut IEC 62262 dan mencocokkannya dengan ketebalan pelat baja lembaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala energi benturan: IK07 (2 Joule), IK08 (5 Joule), IK09 (10 Joule), IK10 (20 Joule)</li>
    <li>Ketebalan pelat tipikal: 1,2–1,5 mm untuk SDP dinding; 2,0 mm untuk rangka/pintu MDP</li>
    <li>Perbedaan kekuatan mekanis panel baja (mild steel) vs polikarbonat vs stainless steel</li>
    <li>Pengaruh penguatan tekukan bibir pintu (double-fold) terhadap kekakuan struktur</li>
    <li>Sumber: IEC 62262 dan IEC 61439-1 klausul 10.2.6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IK ialah indeks ketahanan benturan mekanis dalam satuan Joule (J); IK10 setara jatuhan beban 5 kg dari ketinggian 400 mm (20 J).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih minimal IK08 untuk panel di koridor umum gedung dan IK10 untuk area parkir basemen, ruang produksi padat lalu lintas forklift, atau instalasi luar ruang rentan vandalisme. Pastikan ketebalan pelat dan profil lipatan pintu terverifikasi uji benturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MDP di lantai parkir B1 rentan tersenggol troli perawatan. Panel dengan pintu pelat baja 2,0 mm dan desain rangka bertekuk mencapai IK10 (20 J), sedangkan box tipis 0,8 mm langsung penyok saat terkena benturan 2 J (IK07). Latihan: Sebutkan hubungan antara tingkat kekakuan rangka panel dan keandalan penguncian gasket pintu IP54.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ketahanan ledakan internal atau uji gempa seismik dibahas secara terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang kekuatan struktural penempatan breaker berat pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan ketebalan pelat baja pintu MDP besar menjadi 1,0 mm demi penghematan biaya sehingga pintu melengkung dan gagal rapat.</p>
  </details>

  <details>
  <summary><h3>E. Perlindungan korosi selungkup, gasket pintu, dan sistem drainase kondensat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keawetan fisik panel sepanjang umur layanan 20–30 tahun di lingkungan tropis lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih metode pelapisan anti-korosi, material gasket poliuretan/EPDM, dan titik lubang drainase bernapas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pra-perlakuan fosfat dan pengecatan elektrostatis powder coating (ketebalan 60–80 μm)</li>
    <li>Pemilihan baja tahan karat SS304 / SS316L untuk lingkungan pesisir dan kimia</li>
    <li>Gasket busa poliuretan tuang kontinu (formed-in-place) tanpa sambungan lem</li>
    <li>Pemasangan breather drain plug di dasar panel outdoor untuk membuang kondensat</li>
    <li>Sumber: IEC 61439-1 klausul 10.2.2 dan standar korosi ISO 12944</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Powder coating adalah pengecatan serbuk kering (epoksi-poliester untuk indoor, poliester murni tahan UV untuk outdoor); breather drain memungkinkan uap/air keluar tanpa merusak rating IP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk panel dalam ruang berdebu biasa gunakan baja canai dingin berpelapis powder coating RAL 7032/7035. Untuk area pantai (< 5 km dari laut) wajibkan SS316L atau galvanis panas berlapis cat marine-grade. Pasang breather drain di titik terendah dasar panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP outdoor di rooftop menggunakan cat epoksi standar murni indoor; dalam waktu dua tahun warnanya mengapur (chalking) akibat sinar UV dan timbul karat di celah bawah engsel. Penggunaan cat poliester tahan UV disertai drain plug mencegah kerusakan tersebut. Latihan: Mengapa gasket karet yang disambung lem di sudut pintu lebih mudah bocor dibanding gasket tuang?</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur uji semprot garam (salt-spray test) 500–1.000 jam di laboratorium tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kualitas enklosur sebelum analisis termal lingkungan pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyegel rapat semua lubang bawah panel outdoor tanpa menyediakan katup pernapasan sehingga uap air terjebak dan mengembun di dalam box.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Manajemen Termal Panel, Ventilasi, dan Derating Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara menghitung panas total internal selungkup panel, merancang sistem pendinginan pasif maupun aktif, menerapkan faktor derating lingkungan tropis, serta mencegah pengembunan malam hari.</p>

  <details>
  <summary><h3>A. Perhitungan total daya rugi panas komponen di dalam selungkup tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh sumber panas dari pemutus, busbar, kabel, meter, dan transformator internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung total disipasi panas internal panel (P_total) dalam Watt sesuai pendekatan IEC TR 60890.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi panas breaker (MCCB/ACB) pada arus kerja nyata (sebanding I²/In² × P_rated)</li>
    <li>Rugi panas busbar tembaga/aluminium berdasarkan R_ac dan panjang jalur</li>
    <li>Rugi panas kabel internal, power meter, relay bantu, dan SPD</li>
    <li>Faktor koefisien perpindahan panas permukaan dinding panel (k_env)</li>
    <li>Sumber: IEC TR 60890 dan IEC 61439-1:2020 klausul 10.10.4.2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P_total = Σ P_komponen (W); k_env adalah koefisien transfer panas dinding panel (lazim ~5,5 W/(m²·K) untuk baja dicat dalam udara tenang); A_eff ialah luas permukaan pembuangan panas efektif (m²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel inventarisasi rugi panas tiap komponen dari datasheet pabrikan. Perkirakan kenaikan suhu rata-rata internal panel tanpa kipas memakai ΔT = P_total / (k_env × A_eff). Bandingkan hasilnya terhadap batas suhu operasi komponen terlemah (biasanya meter digital atau kapasitor ≤ 55–60 °C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah SDP tertutup berukuran lebar 0,8 m × tinggi 1,8 m × dalam 0,4 m memiliki luas efektif pembuangan panas A_eff ≈ 3,2 m². Jika total rugi daya MCCB, busbar, dan kabel = 320 W, maka perkiraan ΔT = 320 / (5,5 × 3,2) = 18,2 K. Pada suhu ruangan 35 °C, udara atas panel mencapai ~53,2 °C. Latihan: Hitung ΔT baru bila P_total bertambah menjadi 600 W akibat penambahan beban kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode analitis IEC TR 60890 berlaku untuk panel berarus hingga 1.600 A; di atasnya wajib diverifikasi uji tipe atau pemodelan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil rugi daya busbar dari Bab 5 dan menjadi masukan ukuran kipas di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rugi daya kabel pendek dan sambungan lug internal saat menjumlahkan P_total sehingga estimasi suhu meleset 10–15 °C.</p>
  </details>

  <details>
  <summary><h3>B. Pendinginan alami konveksi, kisi ventilasi berfilter, dan kipas paksa</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan strategi aliran udara sederhana untuk menjaga suhu internal tetap di bawah batas komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung debit aliran udara kipas paksa (m³/jam) untuk membuang kelebihan rugi daya panas panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi ventilasi berfilter (louver + filter mat) bawah untuk masuk udara dingin dan atas untuk buang</li>
    <li>Rumus kebutuhan debit aliran udara kipas paksa V_dot = 3,1 × P_total / ΔT</li>
    <li>Konsekuensi pemasangan filter kotor terhadap anjloknya aliran udara dan penurunan IP</li>
    <li>Penataan aliran udara agar tidak mengalami short-circuit langsung dari kipas masuk ke lubang keluar</li>
    <li>Sumber: IEC TR 60890 dan pedoman termal pabrikan enklosur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>V_dot adalah laju aliran volume udara yang dibutuhkan (m³/jam); konstanta 3,1 berasal dari massa jenis dan kalor jenis udara permukaan laut (ρ·cp ≈ 1.160 J/(m³·K) → 3.600/1.160 ≈ 3,1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika konveksi alami menghasilkan suhu internal melampaui batas desain, tambahkan kipas filter (filter fan). Hitung V_dot = 3,1 × P_eff / ΔT_target (dengan ΔT_target = T_max_internal − T_ruang). Pilih kipas berkapasitas ~30% lebih besar untuk mengantisipasi hambatan filter berdebu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel MDP menghasilkan P_total = 1.200 W di ruangan bersuhu 35 °C. Target suhu udara atas maksimum adalah 50 °C (ΔT_target = 15 K). Maka debit udara minimum V_dot = 3,1 × 1.200 / 15 = 248 m³/jam. Pilih kipas teruji minimal 320 m³/jam dengan kisi pembuangan di sisi berlawanan atas. Latihan: Mengapa suhu ruangan ≥ suhu target membuat kipas filter biasa tidak berguna?</p>
  <h4>Batas Cakupan</h4>
  <p>Keseimbangan tekanan udara ruang panel HVAC gedung tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kompatibilitas rating IP dari Bab 14 saat merancang lubang kisi udara.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kipas di bagian atas dan kisi masuk tepat di sampingnya sehingga udara dingin hanya berputar di sudut atas tanpa melewati busbar panas.</p>
  </details>

  <details>
  <summary><h3>C. Penggunaan penukar kalor dan pendingin aktif untuk ruangan bersuhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Solusi pendinginan siklus tertutup (closed-loop) ketika udara luar terlalu panas, lembap, atau sarat debu korosif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antara air-to-air heat exchanger dan enclosure air conditioner ketika panel berada di area lingkungan ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario tertutup: tidak ada pencampuran udara ruang luar berdebu ke dalam panel (menjaga IP55/65)</li>
    <li>Air-to-air heat exchanger efektif hanya bila suhu ruang luar < suhu target dalam</li>
    <li>Enclosure AC (pendingin aktif kompresor) wajib bila T_ruang ≥ 40–45 °C</li>
    <li>Penanganan pipa pembuangan kondensat AC panel agar tidak menetes ke busbar</li>
    <li>Sumber: panduan manajemen termal industri & IEC 61439-1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop cooling menjaga sirkulasi udara dalam terisolasi total dari udara lingkungan luar; COP ialah rasio kapasitas pendinginan terhadap daya listrik kompresor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dua kondisi: (1) jika lingkungan berdebu/bergaram namun masih sejuk (30 °C), gunakan heat exchanger udara-udara. (2) jika ruang trafo panas mencapai 45–50 °C, wajibkan panel air conditioner dengan kapasitas pendinginan Q_cool ≥ P_total + Q_radiasi_dinding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel SDP terletak di dekat tungku pabrik dengan suhu ruang 48 °C dan debu batu bara pekat. Kipas berfilter biasa akan memasukkan debu konduktif dan justru memanaskan panel. Solusinya adalah unit panel AC 1.500 W bertutup IP54 yang menjaga suhu dalam stabil di 32 °C. Latihan: Mengapa daya listrik kondensor AC panel harus diperhitungkan pula dalam beban sirkuit bantu?</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan termodinamika refrigeran AC tidak masuk cakupan buku distribusi daya.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi enklosur lingkungan ekstrem di Bab 14 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur thermostat AC panel terlalu dingin (misal 18 °C) di lingkungan lembap sehingga memicu kondensasi air langsung di bodi pemutus.</p>
  </details>

  <details>
  <summary><h3>D. Derating kapasitas arus breaker dan busbar pada suhu ambien di atas 40 °C</h3></summary>
  <p><strong>Catatan:</strong> Koreksi wajib nilai arus kerja MCCB, ACB, dan busbar di iklim tropis dan kompartemen tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan tabel derating suhu pabrikan sehingga pemutus tidak mengalami trip prematur akibat panas berlebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan kalibrasi suhu standar IEC 60947-2 umumnya 40 °C (sebagian MCB 30 °C)</li>
    <li>Penurunan kapasitas arus MCCB termal-magnetik ~5–15% tiap kenaikan 10 °C di atas referensi</li>
    <li>Keunggulan MCCB/ACB elektronik yang lebih tahan pergeseran ambang trip termal</li>
    <li>Pengaruh derating bertingkat: suhu internal + pemasangan rapat bersebelahan</li>
    <li>Sumber: IEC 60947-2 dan tabel derating termal pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor derating suhu (k_T) ialah angka pengali (≤ 1) terhadap In breaker pada suhu internal aktual panel; In_aktual = In × k_T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan suhu udara internal di dekat pemutus (T_internal, misal 50 °C atau 55 °C), bukan suhu ruang luar. Buka tabel pabrikan untuk seri pemutus persis tersebut. Bila beban kontinu melampaui In_aktual, naikkan satu tingkat ukuran frame atau perbaiki ventilasi panel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah MCCB termal-magnetik 250 A dikalibrasi pada 40 °C dipasang dalam kompartemen MDP Form 3b bersuhu 55 °C. Menurut kurva derating pabrikan, kapasitas arusnya turun menjadi 0,88 × 250 A = 220 A. Bila arus beban kontinu 235 A, pemutus pasti akan trip palsu dan harus dinaikkan ke rating 300/320 A (atau diganti unit elektronik). Latihan: Bandingkan pengaruh suhu 50 °C terhadap MCB IEC 60898-1 (acuan 30 °C) vs MCCB IEC 60947-2 (acuan 40 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai eksak kurva derating tetap wajib dirujuk dari lembar data resmi pabrikan bersangkutan.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan koreksi DIN 43671 busbar pada Bab 5 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran arus nominal katalog pada suhu 40 °C untuk panel yang beroperasi penuh di dalam ruang genset tertutup bersuhu 55 °C.</p>
  </details>

  <details>
  <summary><h3>E. Pencegahan kondensasi menggunakan space heater terkontrol higrostat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga udara internal panel tetap hangat di atas titik embun saat beban padam atau malam hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung kapasitas daya pemanas ruang (space heater) dan mengatur kombinasi kontrol higrostat-thermostat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko kondensasi akibat penurunan suhu drastis di malam hari atau panel standby</li>
    <li>Penempatan space heater di dasar panel agar panas naik secara konveksi melewati komponen</li>
    <li>Penggunaan higrostat (setelan RH 60–70%) dikombinasikan thermostat pengaman</li>
    <li>Jarak aman pemanas dari kabel daya PVC dan komponen plastik sensitif</li>
    <li>Sumber: praktik desain enklosur tropis IEC 61439</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik embun (dew point) adalah suhu udara ketika uap air mulai mengembun menjadi tetes air (bergantung suhu dan RH); space heater adalah elemen pemanas PTC terbungkus sirip aluminium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kebutuhan daya pemanas pendekatan untuk menjaga selisih suhu ΔT = 5 K di atas lingkungan lembap memakai rumus P_heat ≈ A_eff × k_env × 5 (atau gunakan aturan praktis 15–30 W per m² luas permukaan panel luar tertutup). Pasang di bagian bawah dengan jarak aman ≥ 50 mm dari kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kubikel MDP outdoor (A_eff ≈ 5,2 m²) mengalami kelembapan malam 92%. Agar udara di dalam tetap 5 K lebih hangat daripada luar untuk mencegah embun, daya heater ≈ 5,2 × 5,5 × 5 ≈ 143 W → pilih unit pemanas PTC 150 W dikendalikan higrostat 65% RH. Latihan: Mengapa penggunaan higrostat jauh lebih efisien daripada menyalakan heater terus-menerus di siang terik?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan dinamika psikrometrik bangunan penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup isu tracking permukaan tropis dari Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang space heater tepat di bawah bundel kabel kontrol PVC tanpa pengaman kisi sehingga isolasi kabel meleleh atau terkelupas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pewarnaan Fasa (R-S-T-N-PE) menurut PUIL 2020 dan IEC 60445</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan baku identifikasi visual penghantar dan busbar fasa L1/R, L2/S, L3/T, netral (N), dan proteksi pembumian (PE) berdasarkan SNI 0225:2020 (PUIL 2020) dan IEC 60445 serta protokol transisi gedung lama.</p>

  <details>
  <summary><h3>A. Kode warna standar SNI 0225:2020: cokelat, hitam, abu-abu, biru, hijau-kuning</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kerancuan kode warna lama dan mengunci standar resmi yang berlaku di Indonesia saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan kombinasi warna baku L1, L2, L3, N, dan PE pada kabel maupun busbar panel distribusi baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L1 (R) = Cokelat; L2 (S) = Hitam; L3 (T) = Abu-abu (harmonisasi IEC 60445)</li>
    <li>Netral (N) = Biru (biru muda terang, khusus netral)</li>
    <li>Penghantar proteksi (PE) = Hijau-Kuning (bicolor bergaris)</li>
    <li>Posisi urutan standar fasa dari kiri ke kanan, atas ke bawah, dan depan ke belakang</li>
    <li>Sumber: SNI 0225:2020 (PUIL 2020) dan IEC 60445</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi fasa modern menggunakan L1–L2–L3 (setara fasa historis R–S–T); bicolor hijau-kuning ialah kode eksklusif penghantar proteksi PE.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada seluruh panel MDP/SDP baru, gunakan urutan warna baku: L1 cokelat, L2 hitam, L3 abu-abu, N biru, dan PE hijau-kuning. Tambahkan penanda huruf alfanumerik (L1/L2/L3/N/PE) agar tetap terbaca jelas oleh teknisi yang mengalami gangguan persepsi warna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel feeder masuk NYY 4×95 mm² + 1×50 mm² ke SDP baru harus dihubungkan ke terminal L1 (cokelat), L2 (hitam), L3 (abu-abu), N (biru), dan PE (hijau-kuning). Latihan: Mengapa sumber artikel blog keliru yang menukar L1 menjadi hitam dan L2 menjadi cokelat berbahaya bagi konsistensi sistem?</p>
  <h4>Batas Cakupan</h4>
  <p>Kode warna arus searah (DC: merah/cokelat +, hitam/biru −) dan pengawatan kontrol panel PLC dibahas di luar subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konfigurasi pembumian TN-S/TT dari Bab 1 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai urutan warna campur-aduk dalam satu gedung (misal MDP memakai cokelat-hitam-abu sedangkan SDP memakai merah-kuning-hitam).</p>
  </details>

  <details>
  <summary><h3>B. Penandaan historis merah-kuning-hitam dan protokol transisi retrofit gedung</h3></summary>
  <p><strong>Catatan:</strong> Penanganan aman ketika panel baru disambungkan ke jaringan instalasi eksisting era PUIL 2000 atau sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun prosedur identifikasi dan pelabelan ganda saat melakukan perluasan atau retrofit panel tua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko fatal warna hitam: pada standar lama hitam adalah L3, pada standar baru hitam adalah L2</li>
    <li>Risiko warna merah dan kuning yang tidak lagi dipakai sebagai fasa pada kabel harmonisasi</li>
    <li>Pemasangan label peringatan transisi dua standar pada pintu dalam panel MDP/SDP</li>
    <li>Verifikasi urutan fasa memakai phase sequence meter sebelum menyalakan beban motor</li>
    <li>Sumber: SNI 0225:2020 (PUIL 2020) pedoman transisi instalasi eksisting</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Retrofit ialah pekerjaan penambahan atau penggantian sebagian panel pada gedung lama tanpa mengganti seluruh kabel jalur utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menggabungkan kabel lama (merah-kuning-hitam) ke busbar baru (cokelat-hitam-abu-abu), lakukan verifikasi urutan fasa aktual memakai alat uji phase rotation. Pasang selongsong heat-shrink berwarna baru di kedua ujung kabel lama serta tempelkan plakat 'PERHATIAN: Instalasi ini memuat warna kabel dari dua versi standar (PUIL lama & PUIL 2020)'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gedung sekolah dibangun tahun 2005 dengan kabel R-S-T berwarna merah-kuning-hitam. Saat dipasang SDP tambahan tahun 2026 berstandar PUIL 2020, kabel hitam lama (L3) disambungkan keliru ke terminal hitam baru (L2), membalik putaran motor pompa air. Pengujian phase sequence dan pelabelan ulang di ujung terminasi mencegah kejadian tersebut. Latihan: Rancang teks label peringatan dua-warna yang ringkas dan jelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan pembongkaran total dinding untuk mengganti kabel lama yang masih sehat secara isolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur keselamatan komisioning pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kabel warna hitam pada panel gedung tua pasti selalu fasa yang sama dengan kabel hitam pada kabel baru.</p>
  </details>

  <details>
  <summary><h3>C. Penandaan fasa pada busbar tembaga-aluminium dengan heat-shrink dan pelabelan</h3></summary>
  <p><strong>Catatan:</strong> Teknik fisik penandaan batang penghantar kaku tanpa mengganggu kinerja sambungan maupun pelepasan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih metode penandaan busbar (heat-shrink sleeve, pita warna isolasi, atau cat khusus) secara aman dan tahan lama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian selongsong susut panas (heat-shrink) berperingkat tegangan dan tahan suhu ≥ 105 °C</li>
    <li>Jarak wajib area bebas isolasi di sekitar lubang baut sambungan</li>
    <li>Penandaan ringkas pada ujung batang untuk panel berarus tinggi agar radiasi panas tetap optimal</li>
    <li>Standar tulisan abadi huruf L1, L2, L3, N, PE yang tidak mudah terkelupas</li>
    <li>Sumber: DIN 43671 dan praktik IEC 61439-2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heat-shrink busbar sleeve ialah selongsong polimer beralat pemanas yang menyusut rapat mengikuti profil persegi busbar untuk penandaan warna sekaligus perlindungan flashover terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Potong selongsong warna tepat di luar zona tumpuk sambungan baut agar tidak mengunci udara atau menjadi isolator di antara bidang kontak. Jika busbar dibiarkan telanjang demi pendinginan maksimum, cukup berikan pita penanda warna selebar 30–50 mm di setiap ujung dan titik percabangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar MDP 1.600 A dibiarkan terbuka dengan pengecatan hitam matte di bentang tengah untuk memaksimalkan radiasi, lalu diberi gelang heat-shrink 40 mm berwarna cokelat (L1), hitam (L2), abu-abu (L3), biru (N), dan hijau-kuning (PE) tepat sebelum blok isolator dan terminal masuk. Latihan: Evaluasi kesalahan bila seseorang membungkus area baut dengan pita PVC biasa yang mudah getas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan fungsi clearance minimum IEC 61439-1 meskipun seluruh busbar dibungkus sleeve.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan perlakuan permukaan dan emisivitas di Bab 4 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang selongsong heat-shrink hijau-kuning pada batang fasa atau membiarkan selongsong menutupi sebagian permukaan baut kontak.</p>
  </details>

  <details>
  <summary><h3>D. Larangan penggunaan warna biru dan hijau-kuning di luar fungsi N dan PE</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan disiplin isolasi fungsi keselamatan agar tidak terjadi kesalahan sambung fatal oleh teknisi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi dan mengoreksi pelanggaran pemakaian kabel biru atau hijau-kuning pada sirkuit fasa dan sakelar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan mutlak memakai kabel hijau-kuning sebagai penghantar fasa balik, netral, atau sinyal kontrol</li>
    <li>Ketentuan penggunaan kabel biru hanya untuk netral (kecuali kabel multi-inti tanpa netral yang ditandai ulang)</li>
    <li>Risiko kejut listrik fatal bila konduktor PE dialiri tegangan kerja</li>
    <li>Audit visual wajib selama FAT dan inspeksi serah terima gedung</li>
    <li>Sumber: SNI 0225:2020 (PUIL 2020) klausul 514.3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bicolor hijau-kuning dilindungi secara global oleh IEC 60445 dan PUIL sebagai kode warna eksklusif PE (dan PEN dengan tanda biru tambahan di ujungnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa seluruh isi panel dari terminal utama hingga kabel kontrol pintu. Bila ditemukan kabel hijau-kuning digunakan untuk fasa sakelar lampu atau jumper fasa, segera ganti fisiknya dengan kabel warna fasa yang tepat; tidak cukup hanya melilitkan selotip cokelat di ujung kabel hijau-kuning.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam inspeksi SDP ruko, teknisi menemukan kabel biru dari NYM 3-inti dipakai sebagai penghantar fasa balik menuju lampu taman karena kekurangan stok kabel. Bila teknisi lain nanti mengira biru tersebut adalah netral, ia berisiko tersengat 230 V. Ganti dengan kabel fasa cokelat atau beri tanda permanen sesuai syarat PUIL bila terpaksa pada kabel multi-inti tanpa N. Latihan: Sebutkan satu-satunya kasus di mana kabel hijau-kuning diberi gelang biru di ujungnya (penghantar PEN).</p>
  <h4>Batas Cakupan</h4>
  <p>Penomoran kabel sinyal kontrol sekunder PLC menggunakan ferrule putih tidak dilarang.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah sambung pada sensor ZCT di Bab 13 Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai potongan kabel hijau-kuning sebagai jumper fasa ke lampu indikator merah di pintu panel karena sisa kabel tersedia.</p>
  </details>

  <details>
  <summary><h3>E. Standar pelabelan sirkuit, nama panel, dan tanda peringatan tegangan pada pintu</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh komponen dan pengumpan dapat dikenali secara instan dalam situasi darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang sistem penamaan label sirkuit, direktori panel (panel schedule), dan rambu bahaya listrik sesuai IEC 61439 dan PUIL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Label luar pintu: nama panel (misal SDP-LT2), tegangan kerja (400/230 V), sumber suplai</li>
    <li>Label dalam setiap breaker: ID sirkuit, fungsi beban, arah tujuan, rating Ir/In</li>
    <li>Direktori panel (circuit schedule) berlaminasi di dalam kantong dokumen pintu</li>
    <li>Rambu segitiga peringatan tegangan berbahaya (petir hitam latar kuning) dan batas daya</li>
    <li>Sumber: IEC 61439-1 klausul 6.2 dan SNI 0225:2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panel schedule ialah tabel pemetaan permanen yang menghubungkan nomor urut pemutus dengan deskripsi area atau peralatan beban nyata di gedung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pelat ukir gravoply/lamicoid tahan UV yang dibaut atau direkat industri (hindari stiker cetak tinta biasa yang mudah pudar). Sinkronkan seluruh label fisik di panel dengan gambar as-built terakhir dan tabel beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pintu MDP mencantumkan label 'MDP-UTAMA | 400V/230V 3Φ+N+PE | 50 Hz | SUMBER: TRAFO 1 (1250 kVA) | PERINGATAN: TEGANGAN MEMATIKAN'. Di sisi dalam pintu tersimpan direktori lengkap seluruh 14 feeder MCCB menuju tiap lantai dan pompa. Latihan: Mengapa label 'Cadangan' wajib diperbarui menjadi nama beban nyata segera sesudah penambahan sirkuit baru?</p>
  <h4>Batas Cakupan</h4>
  <p>Format detail stiker energi insiden cal/cm² mengacu pada standar NFPA 70E / IEEE 1584 di rumpun K3 Kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup dokumentasi operasional Bab 16 sebelum beralih ke keselamatan busur api internal di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis keterangan beban dengan spidol di atas selotip kertas pada tutup panel yang luntur dalam hitungan bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Mitigasi Busur Api Internal (Internal Arc) pada Rakitan Tegangan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ancaman pelepasan energi tinggi akibat gangguan busur api di dalam kompartemen panel, prinsip pengujian IEC TS 61641, teknologi mitigasi aktif optik-arus, serta batas rujukan K3 arc flash.</p>

  <details>
  <summary><h3>A. Mekanisme pembentukan tekanan dan panas busur api internal di ruang busbar</h3></summary>
  <p><strong>Catatan:</strong> Fisika ledakan busur listrik tegangan rendah yang memanaskan udara hingga ribuan derajat dalam milidetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan tahapan timbulnya busur internal, lonjakan tekanan kubikel, dan penyebab paling umum di MDP/SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu utama: kesalahan alat kerja tertinggal, kegagalan isolasi debu lembap, baut kendur</li>
    <li>Pemanasan plasma busur (> 10.000 °C) memuai udara dan menguapkan logam tembaga/aluminium</li>
    <li>Gelombang tekanan mekanis pada pintu dan penutup dalam 10–30 ms pertama</li>
    <li>Perbedaan gangguan hubung singkat logam murni (bolted fault) dibanding gangguan busur (arcing fault)</li>
    <li>Sumber: IEC TS 61641:2026 dan panduan keselamatan busur IEC 61439</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Internal arc ialah pelepasan arus listrik melalui udara terionisasi di dalam selungkup rakitan; bolted fault adalah kontak logam langsung tanpa resistansi busur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi zona risiko tertinggi pada MDP: area busbar utama terbuka, kompartemen sambungan kabel incoming, dan laci ACB. Minimalkan probabilitas pemicu dengan pemisahan Form 3b/4b, penutup IPXXB, dan disiplin kontrol torsi baut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah obeng yang terjatuh melintasi dua fasa busbar 400 V di MDP berarus hubung singkat 40 kA memicu busur api berdaya puluhan megawatt. Jika tidak diputus cepat, lonjakan tekanan dapat menghempaskan pintu panel yang tidak terkunci kokoh. Latihan: Mengapa arus gangguan busur (arcing current) sering kali lebih kecil daripada bolted fault sehingga kadang tidak memicu setelan instantaneous?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kalkulasi energi insiden (cal/cm²) dan penentuan batas jarak aman APD dibahas terpisah pada rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti disiplin proteksi cepat ZSI dari Bab 12 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan energi busur tegangan rendah 400 V dengan anggapan bahaya ledakan listrik hanya terjadi di switchgear tegangan menengah 20 kV.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip pengujian tahan busur menurut IEC TS 61641 dan kriteria penerimaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tujuh kriteria kelulusan uji busur internal pada rakitan hubung bagi tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan parameter uji dan makna kriteria penilaian IEC TS 61641 saat mengevaluasi spesifikasi MDP tahan busur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian dilakukan di laboratorium terakreditasi pada arus dan durasi tertentu (misal 50 kA / 0,3 s)</li>
    <li>Tujuh kriteria penerimaan (Kriteria 1–7): pintu tetap tertutup, tidak ada bagian terlontar, tidak ada lubang bakar, indikator kain katun tidak terbakar, dll.</li>
    <li>Pemisahan perlindungan personel (Kriteria 1–5) vs kelanjutan fungsi rakitan (Kriteria 6–7)</li>
    <li>Verifikasi batas pemakaian hanya pada desain persis yang diuji pabrikan</li>
    <li>Sumber: IEC TS 61641:2026 (internal arc-fault protection sesuai seri IEC 61439)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC TS 61641 adalah spesifikasi teknis IEC (sebelumnya IEC TR 61641) yang menetapkan syarat pengujian ketahanan busur internal pada rakitan tegangan rendah seri IEC 61439.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengaudit klaim pabrikan 'Arc-Fault Tested', periksa laporan uji lengkap yang mencantumkan: nilai arus uji (kA), durasi (s), kelas perakitan (A/B/C untuk tingkat keberlangsungan layanan pasca-gangguan), serta apakah pintu dilengkapi pengunci khusus berengsel berat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tender rumah sakit, MDP utama 3.200 A dipersyaratkan lolos IEC TS 61641 pada 50 kA selama 0,5 s minimal Kriteria 1–5 (melindungi keselamatan operator di depan pintu). Jika panel disyaratkan tetap dapat dipakai ulang sebagian (kelas kelangsungan fungsi lebih tinggi), wajib ada partisi internal kokoh tahan busur. Latihan: Apa arti indikator kain katun hitam yang ditempatkan di luar panel selama pengujian?</p>
  <h4>Batas Cakupan</h4>
  <p>IEC TS 61641 adalah pengujian opsional melengkapi IEC 61439-2 dan tidak menggantikan verifikasi desain wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengujian ketahanan mekanis pintu IK10 pada Bab 14 Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kunci pintu plastik standar pada panel yang diklaim tahan busur api sehingga pintu terbuka paksa saat lonjakan tekanan terjadi.</p>
  </details>

  <details>
  <summary><h3>C. Sistem mitigasi aktif berbasis deteksi cahaya optik dan arus lebih (IEC TS 63107)</h3></summary>
  <p><strong>Catatan:</strong> Teknologi pemutusan ultra-cepat (< 5–10 ms) untuk memangkas energi busur sebelum merusak peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merancang logika kerja dual-criteria (sensor optik + arus lebih) pada sistem proteksi busur aktif di ruang busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor serat optik titik (point sensor) atau kabel kontinu (loop sensor) pemantau kilatan cahaya busur</li>
    <li>Kombinasi syarat logika AND (cahaya terang + lonjakan arus) guna mencegah trip palsu akibat lampu kilat kamera</li>
    <li>Pengiriman sinyal trip cepat ke shunt trip ACB atau perangkat quenching/crowbar</li>
    <li>Pemangkasan durasi gangguan dari > 100 ms menjadi hanya beberapa milidetik</li>
    <li>Sumber: IEC TS 63107:2020 (integrasi mitigasi busur aktif pada PSC-Assemblies)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arc-flash relay ialah perangkat pengaman yang mendeteksi kombinasi intensitas cahaya ekstrem dan arus lebih untuk memutus pemutus utama dalam waktu total jauh lebih singkat dari ZSI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan sensor optik di kompartemen busbar utama, ruang sambungan kabel incoming, dan bagian atas tiap pemutus utama. Pastikan relay tetap memeriksa arus lebih sekunder CT agar sinar senter teknisi atau lampu flash kamera saat inspeksi tidak mematikan MDP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP 2.500 A dengan arus gangguan 50 kA, pemutusan memakai ACB biasa memakan waktu ~300 ms dan menghasilkan energi besar. Penambahan sistem proteksi busur optik (IEC TS 63107) memicu pembukaan atau pengalihan gangguan dalam < 10–30 ms sehingga kerusakan komponen minimal. Latihan: Jelaskan perbedaan fungsi antara loop optical sensor dan point sensor.</p>
  <h4>Batas Cakupan</h4>
  <p>Perawatan dan kalibrasi elektronik relay optik tingkat lanjut mengikuti manual pabrikan terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kecepatan mitigasi gangguan dari ZSI pada Bab 12 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sistem deteksi cahaya murni tanpa verifikasi arus lebih (no overcurrent check) sehingga pintu panel yang terbuka terkena cahaya matahari memicu trip.</p>
  </details>

  <details>
  <summary><h3>D. Perutean saluran pelepasan gas panas dan penempatan peredam ledakan</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan arah pembuangan gas plasma tekanan tinggi menjauhi zona berdiri operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merencanakan jalur pelepasan tekanan (venting/arc duct) di bagian atas lemari panel pada ruang panel terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan tutup pelepas tekanan (pressure relief flap) di atap panel</li>
    <li>Saluran ducting pembuang gas panas menuju luar ruangan atau plenum aman</li>
    <li>Jarak bebas vertikal minimum antara atap panel dan plafon beton ruang MDP</li>
    <li>Perlindungan kabel tray di atas panel agar tidak terbakar oleh semburan gas</li>
    <li>Sumber: IEC TS 61641:2026 dan panduan tata ruang instalasi pabrikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arc duct (chimney) ialah saluran baja kokoh di atap panel yang mengarahkan gas panas dan partikel logam cair keluar dari ruang operasi teknisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur tinggi plafon ruangan MDP. Jika jarak bersih di atas flap pelepas tekanan kurang dari syarat pabrikan (lazim ≥ 600–800 mm), wajibkan pemasangan arc duct tertutup menuju area pembuangan luar atau dilengkapi unit peredam penyerap panas (absorber).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: MDP diletakkan di ruang basement berplafon rendah (jarak atap panel ke balok beton hanya 350 mm). Bila terjadi busur api dan flap atas terbuka, gas panas akan memantul ke depan mengenai wajah operator. Menambahkan absorber peredam tekanan atau saluran buang samping meniadakan pantulan berbahaya tersebut. Latihan: Mengapa kabel feeder masuk dari atas harus dipisahkan dari lubang flap pelepas tekanan?</p>
  <h4>Batas Cakupan</h4>
  <p>Rekayasa tahan ledakan struktur dinding sipil bangunan berada di bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan desain ruang dan penataan kabel di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk dus suku cadang atau panel kabel tambahan langsung di atas atap lemari MDP sehingga memblokir fungsi pelepas tekanan.</p>
  </details>

  <details>
  <summary><h3>E. Batas bahaya arc flash dan pelabelan APD sebagai rujukan lintas rumpun K3</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan buku desain panel terhadap prosedur keselamatan kerja dan APD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memahami informasi batas bahaya dasar yang wajib disediakan desainer panel untuk tim K3 kelistrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban desainer panel menyediakan data akurat: Ik″, Icw, waktu buka breaker, dan jarak kerja</li>
    <li>Sinergi buku ini dengan studi arc flash IEEE 1584-2018 dan standar NFPA 70E</li>
    <li>Pemasangan stiker peringatan bahaya arc flash generik hingga hasil studi resmi selesai</li>
    <li>Penerapan pengendalian risiko hierarki: rekayasa desain (Form 4, ZSI, optik) sebelum APD</li>
    <li>Sumber: IEEE 1584-2018 / NFPA 70E (sebagai referensi lintas rumpun)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PPE/APD arc flash adalah perlengkapan pelindung diri tahan panas (cal/cm²) bagi teknisi yang terpaksa bekerja di dekat bagian bertegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Serahkan paket data teknis MDP/SDP lengkap (SLD, kurva setelan trip L-S-I, arus gangguan, dan jarak antar-busbar) kepada insinyur K3 untuk perhitungan studi arc flash resmi. Utamakan mitigasi rekayasa dari Bab 3, 12, dan 17 agar energi insiden serendah mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengaktifan maintenance mode (penyetelan sementara trip cepat tanpa tunda saat panel diservis) pada ACB incoming MDP dapat menurunkan kategori energi insiden dari level berbahaya tinggi menjadi jauh lebih rendah selama inspeksi berlangsung. Latihan: Sebutkan tiga data keluaran desain panel dari buku ini yang wajib diberikan untuk studi IEEE 1584.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail model persamaan empiris arc flash IEEE 1584-2018 dan seleksi baju tahan busur dibahas khusus di rumpun K3 Kelistrikan dan Bahaya Arc Flash.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh fitur keselamatan Bab 17 dengan dokumentasi akhir di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan stiker angka cal/cm² asal-asalan tanpa dasar studi hubung singkat dan waktu pemutusan pemutus aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Tata Letak Mekanis, Pengawatan Kontrol Internal, dan Ergonomi Panel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan organisasi ruang fisik internal kubikel panel MDP/SDP agar aman dirawat, bebas interferensi sinyal ukur, memenuhi ruang cadangan ekspansi, serta nyaman dioperasikan teknisi.</p>

  <details>
  <summary><h3>A. Zonasi kompartemen kabel masuk-keluar, busbar utama, dan ruang pemutus</h3></summary>
  <p><strong>Catatan:</strong> Pembagian tata ruang internal logis sehingga alur daya rapi dari input ke output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun denah penampang tampak depan dan samping (layout GA) kubikel MDP/SDP multi-kompartemen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas antara zona masuk bawah/atas (cable compartment), ruang busbar utama, dan ruang breaker</li>
    <li>Pengaturan arah aliran daya vertikal maupun horizontal tanpa persilangan kabel berlebihan</li>
    <li>Penyesuaian kedalaman panel (600–1.000 mm) terhadap ukuran radius tekuk kabel besar</li>
    <li>Ketersediaan rel penyangga (cable cleat/support rail) untuk memikul berat kabel daya</li>
    <li>Sumber: IEC 61439-2 dan praktik General Arrangement (GA) drawing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>GA Drawing (General Arrangement) ialah gambar teknis tampak depan, samping, atas, dan dalam panel lengkap dengan dimensi milimeter serta posisi komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ruang kabinet lebar 600–800 mm untuk sel breaker + 300–400 mm khusus jalur kabel (cable alley) pada panel Form 3b/4b. Verifikasi radius tekuk minimum kabel (lazim 10–15 × diameter luar kabel) dari gland plate sampai terminal lug.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel incoming NYFGBY 4×300 mm² berdiameter ~65 mm memerlukan ruang bebas tekuk vertikal ≥ 650 mm di bawah terminal MCCB agar isolasi tidak retak dan lug tidak menarik baut pemutus. Jika jarak hanya 300 mm, gunakan kabel berpilin fleksibel atau ubah tinggi plinth dasar panel. Latihan: Sketsakan pembagian tiga kompartemen untuk SDP 800 A masuk bawah keluar atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci tata letak ruang pengatur PLC, HMI, atau rak jaringan Ethernet industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan prinsip pemisahan internal Bab 3 dalam gambar mekanis nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa kabel daya berpenampang besar menekuk tajam 90° tepat di mulut lug MCCB sehingga memicu panas lokal dan tekanan mekanis pada bodi pemutus.</p>
  </details>

  <details>
  <summary><h3>B. Routing kabel daya dan pemisahan kanal kabel ukur-sinyal sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mencegah gangguan elektromagnetik (EMI) dan kerusakan panas pada kabel kontrol kecil di dalam panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengatur pemisahan jalur kabel daya berarus besar dari kabel CT, VT, komunikasi, dan koil kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan trunking PVC berlubang (slotted duct) terpisah untuk kabel kontrol dan sinyal ukur</li>
    <li>Persilangan kabel kontrol dan kabel daya harus dilakukan tegak lurus (90°)</li>
    <li>Pemakaian ferrule bernomor permanen dan skun kabel (insulated bootlace/ring lug) di tiap ujung</li>
    <li>Pengaturan kapasitas pengisian trunking maksimum ~60–70% agar mudah modifikasi</li>
    <li>Sumber: IEC 61439-1 klausul 8.6 tentang sirkit internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bootlace ferrule ialah ujung selongsong logam untuk kabel serabut halus; EMI (electromagnetic interference) adalah induksi medan magnetik dari arus besar ke kabel sinyal sensitif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kabel daya utama (230/400 V) dari kabel komunikasi Modbus/RS485 atau kabel ZSI dengan jarak ≥ 100 mm atau sekat logam pembumian. Gunakan warna pengawatan kontrol yang konsisten serta label nomor terminal sesuai gambar skematik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MDP 1.600 A, kabel komunikasi RS485 dari power meter diikat bersama-sama di samping busbar utama sepanjang 1,5 m sehingga data pembacaan arus sering terputus akibat derau EMI. Memindahkan kabel berpelindung (shielded twisted pair) ke duct logam samping menghilangkan gangguan. Latihan: Mengapa kabel serabut fleksibel tidak boleh langsung dijepit baut terminal tanpa ferrule atau lug?</p>
  <h4>Batas Cakupan</h4>
  <p>Standar pengkabelan fiber optik atau jaringan Ethernet TI di luar lingkup panel daya.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi keakuratan data power meter dan sinyal ZSI dari Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memenuhi seluruh ruang kabel duct hingga 100% penuh dan menutupnya paksa sehingga isolasi kabel kontrol terjepit dan terkelupas.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan ruang cadangan (spare space) dan aksesibilitas perawatan depan/belakang</h3></summary>
  <p><strong>Catatan:</strong> Perencanaan kesiapan ekspansi beban gedung dan kenyamanan pergerakan teknisi selama pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan persentase ruang cadangan standar serta jarak bebas koridor depan dan belakang panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi ruang cadangan (spare) 20–25% di dalam panel untuk penambahan breaker di masa depan</li>
    <li>Pembedaan panel akses depan penuh (front access) vs akses depan-belakang (front & rear access)</li>
    <li>Lebar jalur lintasan perawatan minimum di depan pintu terbuka (≥ 1.000–1.200 mm menurut PUIL/IEC)</li>
    <li>Tersedianya dua pintu keluar darurat pada ruang MDP berukuran panjang</li>
    <li>Sumber: SNI 0225:2020 (PUIL 2020) dan IEC 60364-7-729</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Front-access panel dapat dirakit, disambung kabel, dan diservis sepenuhnya dari sisi depan (cocok dirapatkan ke dinding); spare space ialah ruang kosong siap pakai yang sudah dilengkapi rel/dudukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rencanakan dimensi MDP dengan ruang kosong 20% dan periksa arah bukaan pintu (engsel ≥ 120°–180°). Bila panel dirancang front & rear access, sediakan koridor belakang minimum 700–800 mm bebas hambatan pipa atau rak barang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang panel sempit lebar 2,4 m menampung MDP berkedalaman 800 mm dengan pintu selebar 800 mm. Saat pintu dibuka penuh ke depan, sisa ruang gerak teknisi menjadi 2,4 − 0,8 − 0,8 = 0,8 m (sangat sempit untuk keluar darurat saat gangguan). Peningkatan desain ke panel pintu ganda selebar 400 mm memperluas ruang evakuasi. Latihan: Mengapa panel dengan pintu menempel dinding belakang tidak boleh menggunakan desain terminasi belakang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tata ruang arsitektur bangunan gardu beton tegangan menengah di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan kesiapan pertumbuhan beban di Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi panel MDP hingga 100% padat pada hari pertama sehingga tidak ada ruang aman saat gedung memerlukan satu breaker pompa tambahan.</p>
  </details>

  <details>
  <summary><h3>D. Ergonomi tinggi operasi gagang breaker, layar meter, dan pintu berengsel</h3></summary>
  <p><strong>Catatan:</strong> Penataan elevasi komponen interaksi manusia sesuai kenyamanan visual dan keselamatan jangkauan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menempatkan layar indikator, gagang pemutus, dan tombol darurat pada rentang tinggi operasi standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi optimal layar power meter dan lampu indikator: 1.400–1.800 mm dari lantai</li>
    <li>Tinggi maksimum gagang operasi breaker utama dan emergency stop: ≤ 1.800–2.000 mm</li>
    <li>Tinggi minimum terminal bawah atau komponen yang sering diakses: ≥ 200–300 mm</li>
    <li>Kualitas engsel beban berat, tuas pengunci tiga-titik (3-point rod latch), dan penahan pintu</li>
    <li>Sumber: standar ergonomi IEC 60447 / IEC 61439 dan praktik PUIL</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plinth (base frame) ialah dudukan baja struktural setinggi 100–200 mm di bawah lemari MDP yang melindungi pintu bawah dari debu lantai dan percikan air pel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun komponen interaksi secara berurutan pada gambar tampak depan: lampu/meter di zona pandang atas-tengah, gagang breaker utama di zona jangkauan bahu-pinggang, serta terminal kabel di kompartemen bawah yang diberi penutup. Pastikan tombol Emergency Stop berwarna merah latar kuning mudah dijangkau tanpa alat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel tinggi 2.200 mm tanpa plinth, pemasangan meter digital pada ketinggian 2.100 mm memaksa teknisi bertinggi 165 cm menggunakan tangga kecil hanya untuk membaca nilai ampere. Menurunkan meter ke elevasi 1.650 mm membuat pembacaan harian aman dari permukaan lantai. Latihan: Mengapa pintu panel MDP lebar sebaiknya memakai pengunci batang tiga-titik?</p>
  <h4>Batas Cakupan</h4>
  <p>Desain aksesibilitas ruang khusus disabilitas umum gedung tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang keselamatan kerja harian dan kemudahan pengamatan di Bab 13 dan 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang MCB cabang paling bawah sejajar permukaan lantai tanpa plinth sehingga rentan terendam saat pembersihan lantai ruang panel.</p>
  </details>

  <details>
  <summary><h3>E. Manajemen pembumian pintu panel menggunakan pita tembaga fleksibel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kontinuitas ikatan proteksi PE pada seluruh bagian logam yang bergerak atau dapat dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih ukuran dan lokasi pemasangan pita tembaga (bonding strap) untuk pintu, pelat dalam, dan rangka modular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pintu panel yang memuat meter 230/400 V wajib diikat ke rangka utama dengan pita/kabel PE hijau-kuning</li>
    <li>Luas penampang minimum bonding strap sesuai arus gangguan kontrol/proteksi (lazim ≥ 6–10 mm² atau pita lebar)</li>
    <li>Pembersihan cat pada baut stud pembumian menggunakan ring bergigi (star/serrated washer)</li>
    <li>Verifikasi akhir tahanan kontinuitas ≤ 0,1 Ω antara pintu dan terminal PE utama</li>
    <li>Sumber: IEC 61439-1:2020 klausul 8.4.3.2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bonding strap ialah pita tembaga anyaman fleksibel berujung lug crimp yang menghubungkan dua komponen logam bergerak agar tetap berpotensial sama dengan tanah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang minimal satu bonding strap pendek di dekat engsel tengah pada setiap pintu panel yang dilengkapi komponen listrik (meter, lampu, selektor). Gunakan ring bintang bergigi di bawah mur agar menembus lapisan cat bubuk dan menjamin kontak logam murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pintu SDP memiliki tiga lampu indikator fasa 230 V. Ketika salah satu kabel fasa terkelupas dan menyentuh bodi pintu tanpa bonding strap, engsel bercat mengisolasi pintu dari bodi sehingga seluruh gagang pintu bertegangan 230 V! Pemasangan kabel/pita PE 6 mm² dari stud pintu ke rangka langsung mengamankan arus gangguan ke pemutus. Latihan: Sebutkan dua lokasi panel lain yang juga wajib diikat dengan grounding strap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ikatan ekuipotensial pipa air dan struktur gedung di luar panel.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti syarat Kelas I pada Bab 2 Subbab D dan diverifikasi di Bab 19 Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap engsel baja sudah otomatis menjadi jalur pembumian proteksi yang andal tanpa perlu memasang pita tembaga fleksibel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Verifikasi Desain, Pengujian Rutin (FAT), dan Komisioning Panel</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh tahapan kendali mutu pabrikasi dan lapangan: 13 poin verifikasi desain IEC 61439-1:2020, Factory Acceptance Test (FAT), uji isolasi dan kontinuitas, inspeksi termografi dasar, serta dokumen serah terima.</p>

  <details>
  <summary><h3>A. Tiga belas jenis verifikasi desain menurut IEC 61439-1:2020</h3></summary>
  <p><strong>Catatan:</strong> Checklist lengkap kepatuhan pabrikasi tingkat desain sebelum panel diizinkan diproduksi massal atau dikirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengelompokkan 13 item verifikasi desain IEC 61439-1:2020 menjadi verifikasi konstruksi dan verifikasi kinerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi konstruksi (1–8): kekuatan bahan, IP, jarak udara, jarak rambat, proteksi kejut, penggabungan komponen, sirkit internal, terminal luar</li>
    <li>Verifikasi kinerja (9–13): dielektrik, kenaikan suhu, ketahanan hubung singkat, EMC, operasi mekanis</li>
    <li>Kesesuaian metode uji: pengujian laboratorium vs perbandingan desain vs penilaian perhitungan</li>
    <li>Pemeriksaan bukti laporan tipe untuk panel proyek strategis</li>
    <li>Sumber: IEC 61439-1:2020 klausul 10 dan Tabel D.1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Design verification ialah pembuktian bahwa sebuah rancangan sistem rakitan memenuhi syarat standar IEC 61439 sebelum unit dirakit untuk pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat lembar audit 13 baris yang memetakan setiap klausul ke nomor dokumen bukti (sertifikat uji tipe OM, lembar kalkulasi IEC TR 60890, atau gambar inspeksi mekanis). Jangan menerima panel utama MDP tanpa kejelasan status kesepuluh hingga tiga belas verifikasi ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada verifikasi desain kenaikan suhu (poin 10), sebuah panel 800 A tanpa uji laboratorium langsung dapat diverifikasi dengan metode perhitungan IEC TR 60890 hanya jika syarat batasnya terpenuhi. Sebaliknya, MDP 3.200 A tidak dapat mengandalkan rumus TR 60890 semata dan wajib mengacu pada uji tipe/perbandingan desain teruji OM. Latihan: Kelompokkan item 'IP rating' dan 'EMC' ke dalam kategori konstruksi atau kinerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur pengujian sertifikasi laboratorium akreditasi pihak ketiga tidak diuraikan langkah demi langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh bab teknis (Bab 2–18) ke dalam satu daftar kendali mutu formal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengujian rutin singkat di bengkel perakitan sudah menggantikan seluruh kewajiban verifikasi desain IEC 61439-1.</p>
  </details>

  <details>
  <summary><h3>B. Pengujian rutin pabrik: inspeksi mekanis, uji dielektrik, dan resistansi isolasi</h3></summary>
  <p><strong>Catatan:</strong> Factory Acceptance Test (FAT) wajib bagi setiap satu unit panel yang keluar dari bengkel perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun protokol uji rutin (routine verification) mencakup cek visual, uji insulasi (Megger), dan uji tegangan tinggi frekuensi daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi visual: kesesuaian GA/SLD, torsi baut, warna kabel, label, kebersihan sisa potongan tembaga</li>
    <li>Uji resistansi isolasi (Insulation Resistance/IR) memakai megohmmeter 500 V atau 1.000 V DC (target > 1 MΩ, lazim >> 100 MΩ)</li>
    <li>Uji dielektrik frekuensi daya (Hi-Pot 50 Hz) sesuai tabel nilai Ui selama 1 detik pada uji rutin (atau 1 menit tipe)</li>
    <li>Pelepasan wajib perangkat elektronik sensitif (meter, SPD, relay) sebelum uji tegangan tinggi</li>
    <li>Sumber: IEC 61439-1:2020 klausul 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Routine verification ialah pengujian non-destruktif wajib 100% pada setiap panel jadi oleh Assembly Manufacturer untuk mendeteksi cacat bahan dan kesalahan perakitan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan berurutan: (1) pembersihan debu/serpihan logam, (2) verifikasi visual dan pengawatan, (3) lepas konektor SPD dan modul meter sensitif, (4) ukur resistansi isolasi L1–L2, L2–L3, L3–L1, dan fasa–PE/N, (5) jalankan uji dielektrik tegangan tinggi singkat bila disyaratkan, lalu (6) sambungkan kembali semua perangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada FAT sebuah SDP baru (Ue = 400 V, Ui = 690 V), pengukuran IR awal L1–PE dengan 1.000 V DC hanya membaca 0,08 MΩ. Pemeriksaan teliti menemukan serbuk geram sisa pengeboran pelat gland menempel di kaki isolator busbar. Setelah dibersihkan vakum, pembacaan IR melonjak menjadi > 500 MΩ. Latihan: Sebutkan akibat bila pengujian Hi-Pot dilakukan tanpa mencabut modul SPD terlebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji injeksi arus primer penuh 100% kapasitas di bengkel tidak diwajibkan sebagai uji rutin standar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan cek kelengkapan fisik dari Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan potongan serabut tembaga atau mur jatuh di dasar panel setelah uji FAT selesai.</p>
  </details>

  <details>
  <summary><h3>C. Pengujian kontinuitas sirkuit proteksi PE dan verifikasi fungsi trip unit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh bagian logam terbuka terbumikan aman dan mekanisme proteksi bekerja sesuai rancangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melaksanakan uji kontinuitas PE, uji mekanis engsel/laci ACB, dan simulasi trip fungsional koil kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran kontinuitas PE dari titik paling jauh (pintu, panel bawah) ke busbar PE utama</li>
    <li>Pengujian operasi mekanis buka-tutup ACB/MCCB minimal 5 siklus lancar tanpa macet</li>
    <li>Uji fungsi tombol Trip/Test pada RCD, koil shunt trip (MX), UVR (MN), dan interlock ATS</li>
    <li>Verifikasi setelan dial unit trip (Ir, Isd, tsd, Ii) sesuai lembar studi koordinasi</li>
    <li>Sumber: IEC 61439-1:2020 klausul 11.4 dan 11.7–11.8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kontinuitas proteksi memverifikasi bahwa jalur pengaman dari rangka atau pintu menuju terminal PE memiliki resistansi sangat rendah (praktis < 0,1 Ω).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan micro-ohmmeter atau alat uji kontinuitas khusus dengan arus uji memadai. Catat nilai resistansi tiap titik pintu dan rangka. Simulasikan sinyal interlock PLN–Genset–Coupler untuk membuktikan dua sumber tak sinkron tidak pernah bisa ditutup bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama komisioning MDP dual-feeder, teknisi menguji kondisi PLN menyala lalu mencoba menekan tombol penutup ACB Genset secara manual. Interlock mekanis dan elektris menolak perintah tersebut. Ketika tombol Emergency Stop ditekan, koil MX langsung membuka ACB dalam < 50 ms. Latihan: Susun skenario uji fungsi ZSI menggunakan tombol test/injeksi pada unit trip.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian kalibrasi kurva waktu-arus injeksi primer penuh (primary injection) biasanya dijadwalkan terpisah untuk proyek kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi mekanis-elektrikal Bab 11, 12, dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Meluluskan komisioning panel tanpa memverifikasi ulang apakah posisi setelan tombol Ir/Isd di breaker sudah diubah dari posisi bawaan pabrik.</p>
  </details>

  <details>
  <summary><h3>D. Inspeksi termografi inframerah awal (baseline) pada kondisi beban operasi</h3></summary>
  <p><strong>Catatan:</strong> Mencatat profil suhu awal sambungan busbar dan terminal breaker sesudah panel berbeban nyata di lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu melaksanakan pemindaian termografi inframerah awal (baseline) dan menafsirkan selisih suhu ΔT antar-fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu pemindaian ideal: minimal 1–2 jam setelah panel berbeban stabil (≥ 40–60% beban desain)</li>
    <li>Pengaturan emisivitas kamera termal sesuai permukaan (0,90–0,95 untuk cat/baut gelap vs rendah pada tembaga mengilap)</li>
    <li>Kriteria evaluasi selisih suhu ΔT antar-fasa sejenis (misal < 5 K normal, 5–15 K pantau, > 15–30 K perbaiki segera)</li>
    <li>Fokus titik kritis: lug kabel masuk-keluar, sambungan tumpang tindih busbar, dan rahang ACB</li>
    <li>Sumber: NETA MTS / ISO 18434-1 praktik termografi listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baseline thermography ialah rekaman citra panas perdana pada kondisi sehat yang dipakai sebagai pembanding utama untuk inspeksi berkala tahun-tahun mendatang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemindaian saat pintu dalam/partisi dibuka aman dengan APD memadai atau lewat jendela inspeksi inframerah (IR window) yang terpasang di pintu MDP. Catat arus beban aktual tiap fasa saat gambar diambil agar ΔT dapat dievaluasi secara proporsional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemindaian baseline MDP berbeban 65%, dua sambungan busbar fasa L1 dan L2 menunjukkan suhu 52 °C dan 53 °C, sementara fasa L3 menyentuh 79 °C (ΔT = 26 K!). Pemeriksaan ulang setelah pemadaman menemukan satu ring baut L3 tidak terpasang rata dan torsinya hanya 18 N·m (bukan 45 N·m). Latihan: Mengapa memotret tembaga telanjang mengilap dengan setelan emisivitas 0,95 menghasilkan bacaan suhu jauh di bawah suhu sebenarnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Kualifikasi sertifikasi operator kamera termal Level I/II tidak termasuk lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi efektivitas pengencangan torsi Bab 8 dan pendinginan Bab 15 pada kondisi lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil foto termografi ketika panel baru dinyalakan tanpa beban (arus 0 A) sehingga titik sambungan kendur sama sekali tidak tampak.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi serah terima: gambar as-built, laporan torsi, dan jadwal pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun paket arsip hidup (as-built dossier) sebagai panduan operasi selama siklus hidup panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar dokumen wajib serah terima dan rencana jadwal pemeliharaan preventif tahunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket as-built: SLD final, gambar GA, skematik kontrol, dan jadwal beban terverifikasi</li>
    <li>Bukti mutu: laporan FAT, sertifikat uji tipe OM, berita acara torsi baut, dan hasil Megger/termografi</li>
    <li>Buku manual komponen utama (ACB, MCCB, power meter, SPD, kipas/AC)</li>
    <li>Jadwal pemeliharaan preventif: pembersihan vakum, cek visual label, re-check torsi aluminium, termografi tahunan</li>
    <li>Sumber: IEC 61439-1:2020 klausul 6 dan praktik commissioning gedung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>As-built dossier ialah kumpulan dokumentasi final yang mencerminkan kondisi fisik sebenarnya di lapangan termasuk seluruh perubahan selama instalasi dan komisioning.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan satu salinan cetak laminasi di kantong dokumen pintu panel (minimal SLD dan direktori beban) serta arsip digital lengkap (PDF/CAD) di bagian fasilitas gedung. Tetapkan interval pemeliharaan preventif 6–12 bulan berdasarkan kondisi debu dan kelembapan lingkungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum serah terima MDP mal, kontraktor melampirkan berita acara torsi bertanda tangan untuk 120 baut busbar, file hasil termografi baseline, laporan uji dielektrik, dan manual setting LSIG untuk tiap ACB. Lima tahun kemudian saat ada penambahan tenant baru, tim fasilitas dapat mengevaluasi sisa kapasitas tanpa membongkar ulang panel. Latihan: Sebutkan empat dokumen minimal yang harus selalu tersedia di dekat MDP utama gedung.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen kontrak garansi pemeliharaan dan pengadaan suku cadang berjangka panjang di luar cakupan buku teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 19 bab pembangunan blueprint Panel Listrik dan Busbar secara tuntas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan gambar desain tender awal sebagai 'as-built' padahal tata letak kabel, rasio CT, dan kapasitas beberapa MCCB sudah berubah di lapangan.</p>
  </details>
</details>
