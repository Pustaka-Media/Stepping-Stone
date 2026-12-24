<h1>Smart Home: Otomasi Instalasi dengan IoT</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Smart switch (WiFi/Zigbee); smart relay; sensor gerak; integrasi Home Assistant; keamanan IoT; standar Matter. <strong>TIDAK membahas</strong> jaringan komputer lanjut (dibahas di bidang 08 ILMU KOMPUTER, rumpun Jaringan Komputer dan Protokol Internet), pemasangan sakelar/stopkontak mekanis dasar (Buku 09), pemilihan MCB (Buku 10), perhitungan ampacity kabel (Buku 11), pembumian/ELCB (Buku 12), feeder gedung bertingkat (Buku 13), maupun desain panel MDP/SDP dan busbar (Buku 14).</p>

<details>
<summary><h2>Bab 1: Arsitektur Sistem Otomasi Instalasi Rumah Cerdas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan lapisan perangkat keras listrik, protokol komunikasi kendali lokal, dan batas wewenang instalasi otomasi rumah tinggal 220–230 V AC sebelum masuk ke detail sakelar, relai, dan sensor.</p>

  <details>
  <summary><h3>A. Lapisan perangkat listrik, jembatan radio, dan pengendali lokal</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan fungsi antara elemen daya bertegangan jala, koordinator nirkabel, dan server logika rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur perintah dari sakelar dinding hingga eksekutor beban pada tiga lapisan sistem tanpa mencampuradukkan tanggung jawab proteksi dan otomasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapisan aktuasi dan pengukuran di sirkuit 220–230 V AC (sakelar pintar, relai mikro, modul DIN)</li>
    <li>Lapisan pengangkut radio berdaya rendah (Zigbee IEEE 802.15.4, Thread, Wi-Fi 2,4 GHz)</li>
    <li>Lapisan koordinator atau jembatan (<em>bridge</em>) menuju pengendali lokal Home Assistant</li>
    <li>Pemisahan fisik antara gawai pengaman utama (MCB/RCD) dan gawai otomasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur otomasi instalasi (<em>home automation stack</em>) adalah susunan hierarkis yang memisahkan perangkat pemutus beban bertegangan jala dari logika penjadwalan. <em>Aktuator</em> adalah gawai pengubah status beban; <em>koordinator</em> membentuk jaringan radio; <em>pengendali lokal</em> menjalankan aturan otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun diagram blok tiga lapis: (1) identifikasi semua beban listrik per grup sirkuit; (2) petakan aktuator ke sisi hilir MCB/RCD masing-masing; (3) tentukan antarmuka radio ke satu titik pengendali lokal tanpa melewati server luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu ruang tamu 3×12 W LED dikendalikan <em>smart switch</em> Zigbee yang ditenagai grup MCB 6 A, melapor ke koordinator USB di Home Assistant. Latihan: gambarkan blok serupa untuk pemanas air 1.500 W dengan relai kontaktor dan catat titik proteksi arus bocornya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arsitektur fungsional tingkat rumah tinggal satu fasa 220–230 V; tidak mengulas perutean IP lanjut atau topologi VLAN (bidang 08 Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka payung bagi seluruh bab teknis berikutnya, terutama Bab 4 sampai Bab 16; tidak mengulang spesifikasi MCB dari Buku 10. Sumber: [S1] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan fungsi pemutus pengaman manusia di dalam logika perangkat lunak Home Assistant alih-alih pada MCB/RCD mekanis.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan kendali lokal murni dan ketergantungan awan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi latensi, ketersediaan saat internet putus, dan risiko penghentian layanan pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keandalan operasional arsitektur <em>local-first</em> dibandingkan ekosistem <em>cloud-only</em> untuk penerangan dan pengatur daya harian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latensi bolak-balik perintah lokal (<50 ms) vs perjalanan paket ke server jarak jauh</li>
    <li>Ketahanan fungsi dasar saat tautan WAN/ISP terputus</li>
    <li>Risiko <em>end-of-life</em> server pabrikan terhadap perangkat terpasang permanen di dinding</li>
    <li>Model hibrida: kontrol lokal dengan akses jarak jauh terenkripsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Local-first control</em> berarti seluruh siklus pembacaan sensor, evaluasi aturan, dan penyakelaran aktuator berlangsung di dalam area bangunan. <em>Cloud-only</em> mensyaratkan koneksi internet eksternal agar perintah sampai ke perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketersediaan tahunan $A = \text{MTBF}/(\text{MTBF}+\text{MTTR})$ untuk jalur internet dibandingkan server lokal ber-UPS, lalu catat titik kegagalan tunggal (<em>single point of failure</em>) pada skenario pemadaman modem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar koridor berbasis awan mengalami jeda 400–900 ms dan gagal menyala saat gangguan ISP; versi Zigbee lokal merespons di bawah 40 ms. Latihan: bandingkan tiga skenario beban (lampu tangga, pompa air, AC) dan tetapkan batas latensi maksimumnya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perilaku waktu nyata dan keandalan instalasi listrik; aspek hukum kontrak penyedia layanan awan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melandasi pemilihan protokol pada Bab 9–12 dan integrasi Home Assistant pada Bab 15. Sumber: [S7] [S9].</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar Wi-Fi ketergantungan awan pada jalur penerangan darurat atau tangga tanpa tombol fisik pengganti.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan otomasi terhadap ketentuan PUIL 2020 (SNI 0225:2020)</h3></summary>
  <p><strong>Catatan:</strong> Kedudukan perangkat pintar sebagai bagian dari instalasi pemanfaatan tenaga listrik tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan instalasi perangkat pintar rumah tinggal dengan klausul pemilihan gawai kendali dan efisiensi energi pada SNI 0225:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban pemenuhan standar produk pada klausul 131.8.1.2 PUIL 2020</li>
    <li>Posisi gawai penyakelaran dan kendali pada Bagian 5-53</li>
    <li>Tautan efisiensi energi hunian pada Bagian 8-1 (adopsi IEC 60364-8-1:2019)</li>
    <li>Implikasi pemeriksaan Sertifikat Laik Operasi (SLO) saat renovasi instalasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PUIL 2020 (SNI 0225:2020) adalah standar wajib nasional berdasarkan Permen ESDM No. 7 Tahun 2021 yang mengatur keselamatan instalasi tegangan rendah. Klausul 131.8.1.2 mewajibkan setiap peralatan listrik memenuhi standar keselamatan berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian instalasi: (1) pastikan tegangan/arus pengenal gawai pintar mencakup 220–230 V, 50 Hz; (2) cocokkan rating kotak dan terminal dengan Bagian 5-52/5-53; (3) dokumentasikan modifikasi sirkit untuk verifikasi ulang bila mengubah beban atau panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti sakelar mekanis 10 A dengan <em>smart switch</em> tanpa tanda rating beban LED melanggar prinsip pemilihan peralatan sesuai kondisi operasi. Latihan: buat daftar periksa empat butir berbasis PUIL 2020 untuk ruang tamu renovasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang tata cara pembumian rinci (Buku 12) atau perhitungan KHA kabel (Buku 11); berfokus pada irisan perangkat kendali otomatis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke bedah standar perangkat IEC 60669-2-1 dan IEC 60730-1 pada Bab 2. Sumber: [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap perangkat elektronik pintar berada di luar jangkauan regulasi kelistrikan bangunan karena tergolong produk IoT.</p>
  </details>

  <details>
  <summary><h3>D. Klasifikasi ruang hunian dan prioritas otomasi</h3></summary>
  <p><strong>Catatan:</strong> Penentuan area berisiko rendah, lembap, dan kritis sebelum menentukan perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan ruangan rumah tinggal berdasarkan tingkat risiko listrik, frekuensi akses, dan manfaat efisiensi energi otomasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona kering (ruang tamu, kamar tidur, ruang kerja) vs zona lembap (kamar mandi, teras, ruang pompa)</li>
    <li>Kebutuhan derajat proteksi selungkup (IP) terhadap debu dan percikan air</li>
    <li>Zona beban kritis (kulkas, perangkat medis, pompa banjir) yang dilarang dimatikan sembarangan</li>
    <li>Prioritas pengembalian investasi: penerangan lorong, kamar mandi, dan pengendalian AC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kode <em>Ingress Protection</em> (IP) menyatakan ketahanan selungkup terhadap benda padat (digit pertama) dan air (digit kedua), misalnya IP44 melindungi terhadap percikan air dari segala arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks ruang–risiko: skor frekuensi lupa mematikan (1–5) × daya terpasang (W) ÷ faktor risiko gangguan; hanya otomatisasi pemutusan daya pada beban yang aman jika mati mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>exhaust fan</em> kamar mandi (35 W) dan lampu teras (2×10 W) diberi otomasi penuh dengan perangkat minimal IP44 di area lembap, sedangkan sirkuit kulkas 150 W hanya dipantau energinya tanpa relai pemutus otomatis. Latihan: klasifikasikan tujuh ruangan rumah tipe 45.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lokasi medis khusus (SNI 0225:2020 Bagian 7-710) berada di luar cakupan hunian domestik buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan untuk penyusunan <em>bill of materials</em> pada Bab 18 dan penempatan sensor Bab 13–14. Sumber: [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar sentuh kapasitif tanpa perlindungan percikan air di dekat bak mandi atau area cuci terbuka.</p>
  </details>

  <details>
  <summary><h3>E. Prinsip interoperabilitas dan umur pakai infrastruktur kabel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar instalasi permanen dinding tetap kompatibel saat ekosistem perangkat lunak berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria pemilihan kabel dan protokol agar investasi rumah cerdas bertahan melampaui satu siklus gawai konsumen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketersediaan kawat netral di seluruh kotak sakelar sebagai fondasi masa depan</li>
    <li>Ukuran kedalaman kotak tanam minimum untuk relai tambahan</li>
    <li>Keunggulan standar terbuka (Zigbee 3.0, Matter, Thread) dibanding protokol tertutup</li>
    <li>Kemudahan penggantian modul tanpa membobok dinding ulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Future-proofing</em> instalasi listrik adalah praktik menyediakan jalur konduktor lengkap (L, N, PE bila relevan, dan ruang mekanis memadai) yang independen dari merek gawai pintar yang dipakai saat ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap titik sakelar baru dengan tiga syarat: tersedia penghantar netral, kedalaman <em>inbow dos</em> ≥50 mm (lebih baik 60 mm), dan jalur pipa konduit terpisah dari kabel sinyal tegangan ekstra rendah (SELV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah yang menarik kawat netral sejak tahap plester dapat beralih dari sakelar mekanis ke <em>smart switch</em> Wi-Fi, Zigbee, maupun Matter di kemudian hari dalam hitungan menit. Latihan: hitung tambahan panjang kabel NYM 1,5 mm² jika seluruh 12 titik sakelar rumah ditarik netral dari kotak sambung plafon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perencanaan jalur <em>conduit</em> gedung bertingkat tinggi yang menjadi porsi Buku 13.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 4 (topologi netral) dan Bab 20 (migrasi ekosistem). Sumber: [S4] [S13].</p>
  <h4>Kesalahan umum</h4><p>Menghemat biaya kabel netral pada bangunan baru sehingga memaksa pemakaian sakelar <em>no-neutral</em> dengan keterbatasan beban LED di seluruh ruangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Regulasi dan Standar Keselamatan Perangkat Kendali Elektronik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan persyaratan keselamatan internasional utama bagi sakelar pintar, relai mikro, dan kontrol otomatis berbasis semikonduktor maupun elektromekanis.</p>

  <details>
  <summary><h3>A. EN IEC 60669-2-1:2022 untuk sakelar elektronik dan HBES/BACS</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan persyaratan keselamatan, penandaan, dan isolasi pada edisi 5 standar sakelar elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan ketentuan pokok EN IEC 60669-2-1:2022 saat menyeleksi sakelar dinding pintar untuk instalasi tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang lingkup perangkat elektronik hingga 250 V AC / 120 V DC termasuk modul penerima RF</li>
    <li>Catatan keselamatan mengenai ketiadaan <em>full off-state</em> pada sakelar semikonduktor tanpa sakelar mekanis</li>
    <li>Larangan memberi simbol 'O' apabila sisi beban tetap bertegangan listrik</li>
    <li>Uji ketahanan isolasi, kuat dielektrik, dan penandaan permanen tipe beban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>EN IEC 60669-2-1:2022 (adopsi IEC 60669-2-1:2021 + A11:2022) adalah standar khusus sakelar elektronik rumah tangga dan sakelar sistem otomasi bangunan (HBES/BACS). <em>Full off-state</em> adalah kondisi pemutusan fisik galvanis di sirkit utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membeli sakelar pintar, periksa label produk: (1) tegangan/arus pengenal &amp; simbol jenis suplai AC; (2) jenis beban (LED/induktif/resistif); (3) tipe celah kontak (normal/mini/micro-gap atau semikonduktor tanpa celah); (4) status <em>disconnection</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar <em>dimmer</em> triac tanpa sakelar <em>air-gap</em> mekanis tetap mengalirkan tegangan ke fitting lampu walau lampu padam; penggantian bohlam wajib memutus MCB terlebih dahulu. Latihan: audit dua <em>datasheet</em> sakelar pintar dan tandai apakah keduanya memiliki sakelar isolasi mekanis.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pengujian laboratorium pabrikan tingkat komponen terperinci tidak diuraikan; fokus pada kriteria seleksi dan pemasangan lapangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi prosedur kerja aman Bab 3 dan pemilihan <em>smart switch</em> tanpa netral Bab 5. Sumber: [S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap layar atau LED indikator sakelar yang mati berarti fitting lampu aman disentuh tanpa memutus MCB.</p>
  </details>

  <details>
  <summary><h3>B. IEC 60730-1 untuk relai pintar dan kendali listrik otomatis</h3></summary>
  <p><strong>Catatan:</strong> Standar keselamatan untuk modul kontrol otomatis, catu daya mode sakelar (SMPS), dan terminal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penerapan IEC 60730-1 pada <em>smart relay</em> otomatis dibanding IEC 60669-2-1 pada sakelar manual elektronik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan kontrol otomatis bangunan (selaras ISO 16484) dan kontrol beban 230 V satu fasa / 400 V tiga fasa</li>
    <li>Persyaratan terminal jepit tanpa sekrup (<em>screwless</em>) mengacu IEC 60999-1</li>
    <li>Uji ketahanan api <em>glow-wire</em> (IEC 60695-2-10) dan ketentuan gangguan relai</li>
    <li>Ketentuan tambahan untuk kontrol bertenaga baterai dan pengisi daya internal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IEC 60730-1 (diadopsi sebagai EN 60730-1:2016 dan direvisi 2022) menetapkan syarat umum keselamatan, daya tahan, EMC, serta perlindungan terhadap kejut listrik untuk pengendali listrik otomatis termasuk relai cerdas dan termostat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kesesuaian modul relai pintar: verifikasi kelas aksi tipe 1 atau tipe 2, kemampuan SMPS terhadap lonjakan tegangan jala (0,9–1,1×$V_n$), serta kepatuhan material selungkup terhadap uji <em>glow-wire</em> untuk mencegah perambatan api.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: relai <em>actuator</em> untuk pemanas air otomatis dan katup solenoid harus dievaluasi pada rentang tegangan uji 207–253 V AC (untuk sistem 230 V). Latihan: bandingkan penandaan terminal pada sebuah <em>smart relay</em> DIN dan identifikasi batas torsi serta luas penampang kabel maksimumnya.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan khusus peranti medis atau kendali proses industri berat (di luar ISO 16484/IEC 60730) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai dasar evaluasi relai mikro di Bab 6 dan relai rel DIN di Bab 8. Sumber: [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai papan relai hobi (modul PCB terbuka tanpa selungkup tahan api) untuk mengendalikan pemanas air atau pompa 220 V AC permanen.</p>
  </details>

  <details>
  <summary><h3>C. Kompatibilitas elektromagnetik (EMC) dan gangguan radio</h3></summary>
  <p><strong>Catatan:</strong> Interaksi antara pensaklaran frekuensi tinggi SMPS, beban LED, dan modul RF 2,4 GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak emisi elektromagnetik konduksi maupun radiasi terhadap kestabilan perangkat rumah cerdas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Acuan tingkat kompatibilitas gangguan tegangan jala IEC 61000-2-2 pada EN IEC 60669-2-1</li>
    <li>Sumber gangguan umum: SMPS murah, <em>phase-cut dimmer</em>, dan kontaktor tanpa peredam</li>
    <li>Gejala EMC di lapangan: relai berpindah status sendiri (<em>false trigger</em>) atau sinyal Zigbee turun</li>
    <li>Strategi pemisahan jarak kabel daya dan modul radio</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Electromagnetic Compatibility</em> (EMC) adalah kemampuan suatu perangkat bekerja normal di lingkungan elektromagnetiknya tanpa menghasilkan gangguan yang merusak kinerja perangkat lain di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kestabilan dengan langkah: (1) pastikan perangkat bersertifikasi EMC/RED/CE atau standar nasional setara; (2) jaga jarak minimal 10–15 cm antara kabel daya AC arus tinggi dan modul sensor/antena; (3) tambahkan peredam transien pada beban induktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>smart relay</em> di dekat motor pompa air tanpa <em>RC snubber</em> mengalami <em>reboot</em> tiap kali pompa dimatikan akibat lonjakan tegangan balik (<em>inductive kick</em>). Latihan: susun daftar tiga sumber EMI terbesar pada dapur modern dan tindakan mitigasi fisiknya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan desain filter EMI tingkat PCB (layout jalur tembaga dan <em>choke</em> mode umum) berada di luar lingkup instalasi ini.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan mitigasi beban induktif di Bab 7 dan kualitas jaringan Zigbee di Bab 10. Sumber: [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menumpuk adaptor <em>switching</em> murah tanpa merek bersama koordinator USB Zigbee di dalam satu kotak logam tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Standar kotak tanam (IEC 60670) dan batas kenaikan suhu</h3></summary>
  <p><strong>Catatan:</strong> Syarat ruang, kekuatan mekanis, dan disipasi panas saat modul elektronik ditutup rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dimensi dan material kotak pemasangan agar suhu internal modul pintar tetap di bawah batas pengenal pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Referensi IEC 60670 dalam EN IEC 60669-2-1 untuk <em>mounting boxes</em> instalasi tetap</li>
    <li>Perbedaan kotak PVC tahan api vs kotak logam untuk redaman RF dan pembumian</li>
    <li>Akumulasi panas dari catu daya siaga dan resistansi kontak di ruang kedap udara</li>
    <li>Batas jarak <em>creepage</em> dan <em>clearance</em> setelah kabel terlipat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Creepage distance</em> adalah jarak terpendek sepanjang permukaan isolator antara dua bagian bertegangan, sedangkan <em>clearance</em> adalah jarak terpendek melalui udara. Kotak tanam sesuai IEC 60670 menjamin integritas mekanis dan ketahanan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ruang sisa volume kotak: $V_{\text{sisa}} = V_{\text{kotak}} - V_{\text{modul}} - V_{\text{konektor}} - \sum (n_i \cdot v_{\text{kabel},i})$; sisakan minimal 25–30% volume untuk tekukan kabel tanpa menjepit isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasukkan relai mikro 42×38×17 mm (~27 cm³) ke kotak standar dangkal 35 mm (~75 cm³) bersama 6 kawat NYM 1,5 mm² menyisakan ruang gerak sempit yang rawan menjepit kabel. Latihan: tentukan kedalaman kotak minimum yang diperlukan untuk sakelar ganda plus relai mikro.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang aturan pemasangan fisik stopkontak standar pada Buku 09.</p>
  <h4>Keterkaitan</h4><p>Melandasi tata letak fisik kotak sakelar pada Bab 4 dan penempatan relai mikro Bab 6. Sumber: [S2].</p>
  <h4>Kesalahan umum</h4><p>Memaksa menutup sekrup sakelar pintar hingga menekan kuat tekukan kabel fasa terhadap komponen logam atau heatsink internal.</p>
  </details>

  <details>
  <summary><h3>E. Penandaan sertifikasi, keaslian produk, dan batas beban resmi</h3></summary>
  <p><strong>Catatan:</strong> Membaca label produk asli versus klaim pemasaran tidak terverifikasi pada marketplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keabsahan tanda keselamatan, sertifikasi radio, dan rating beban tertulis sebelum pengadaan proyek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan penandaan beban resistif (mis. 10 A) vs beban LED/kapasitif (mis. 200 W)</li>
    <li>Arti simbol <em>CE</em>, <em>CB Test Certificate</em>, <em>UL/ETL</em>, dan sertifikasi radio lokal</li>
    <li>Bahaya modul elektronik palsu tanpa sekring termal atau jarak isolasi memadai</li>
    <li>Tindakan dokumentasi lembar spesifikasi dalam berkas proyek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>CB Test Certificate</em> (IECEE) adalah bukti pengujian pihak ketiga terakreditasi terhadap standar IEC seperti IEC 60669-2-1. Penandaan rating beban LED memperhitungkan arus lonjakan awal, bukan sekadar daya tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit pra-beli tiga langkah: (1) cocokkan kode model pada fisik bodi dengan sertifikat uji pabrikan; (2) periksa adanya batas beban LED terpisah; (3) pastikan dokumen manual menyebutkan metode pemasangan serta jenis proteksi arus lebih hulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar berlabel '10 A' tanpa keterangan beban LED dapat rusak dalam hitungan bulan ketika menyalakan 12 lampu <em>downlight</em> LED 12 W karena arus <em>inrush</em> totalnya. Latihan: periksa satu <em>datasheet</em> relai pintar dan catat perbedaan angka beban resistif, motor, dan LED.</p>
  <h4>Batas Cakupan</h4><p>Aspek bea cukai, kepabeanan impor, dan regulasi perdagangan perangkat telekomunikasi lintas negara tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat kendali mutu sebelum komisioning Bab 19. Sumber: [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rating arus resistif pada label kemasan dengan kapasitas aman menyalakan beban induktif pompa atau driver LED kapasitif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Prosedur Kerja Aman dan Verifikasi Rangkaian sebelum Retrofit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun langkah operasional wajib sebelum membuka kotak sakelar atau memasang modul pintar pada instalasi listrik eksisting.</p>

  <details>
  <summary><h3>A. Isolasi sirkuit dan penerapan Lockout-Tagout (LOTO) domestik</h3></summary>
  <p><strong>Catatan:</strong> Prosedur pemutusan daya, penguncian MCB, dan verifikasi bebas tegangan sebelum menyentuh penghantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan urutan pemadaman dan pengamanan panel rumah tangga secara disiplin guna mencegah sengatan listrik tak terduga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi tepat MCB grup penerangan/stopkontak yang melayani titik kerja</li>
    <li>Pemasangan pengunci tuas MCB dan label peringatan (<em>tag</em>) selama pengerjaan</li>
    <li>Metode tiga langkah: uji alat ukur pada sumber hidup, ukur sirkuit target, uji ulang alat ukur</li>
    <li>Waspada sirkuit ganda (<em>multi-feed</em>) atau <em>shared neutral</em> pada instalasi lama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Lockout-Tagout</em> (LOTO) adalah prosedur penguncian mekanis dan pelabelan pada gawai pemutus agar sirkit tidak dapat dinyalakan kembali secara tidak sengaja oleh penghuni lain selama teknisi bekerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja: (1) informasikan penghuni; (2) turunkan MCB grup terkait; (3) pasang pengunci/label; (4) verifikasi tegangan L–N dan L–PE mendekati 0 V menggunakan <em>voltage tester</em> terkalibrasi (bukan obeng tespen neon semata).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengganti sakelar di kamar anak, MCB penerangan lantai 2 dimatikan dan ditempel label 'Sedang Dikerjakan — Jangan Dinyalakan'. Latihan: tulis SOP lima baris untuk retrofit sakelar ruang tamu pada rumah dua lantai yang memiliki dua sub-panel.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman K3 industri tegangan menengah atau analisis bahaya <em>arc flash</em> (dibahas di rumpun K3 Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat keselamatan mutlak untuk semua instalasi fisik di Bab 4, 5, 6, dan 8. Sumber: [S1] [S13].</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan warna tombol sakelar dinding pada posisi OFF sebagai pengganti pemutusan MCB di panel.</p>
  </details>

  <details>
  <summary><h3>B. Identifikasi penghantar fasa, netral, beban, dan arde secara pasti</h3></summary>
  <p><strong>Catatan:</strong> Pengujian aktif untuk memastikan fungsi tiap kabel di kotak sakelar lama tanpa menebak dari warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kawat fasa masuk (<em>live/line</em>), fasa keluar ke lampu (<em>switched live/load</em>), netral, dan konduktor proteksi secara terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan warna kabel tidak boleh dijadikan satu-satunya acuan pada bangunan tua</li>
    <li>Penggunaan multimeter TRMS dan <em>non-contact voltage tester</em> (NCVT) secara berpasangan</li>
    <li>Pengujian hubungan antara fasa masuk dan terminal netral atau arde terdekat</li>
    <li>Penandaan ulang (<em>re-labeling</em>) ujung kabel menggunakan selongsong angka atau selotip isolasi standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Switched live</em> ($L_1$ atau $L'$) adalah penghantar yang hanya bertegangan ketika sakelar menutup menuju beban. <em>Neutral</em> (N) menyediakan jalur balik kontinu menuju titik netral panel PHB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memastikan netral asli vs arde: ukur $V_{L-N}$ (~220 V) dan pastikan sambungan netral tidak memicu RCD 30 mA saat diberi beban uji kecil terkendali sesuai prosedur standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kotak sakelar lama berisi dua kabel hitam dan satu biru; pengukuran menemukan salah satu hitam selalu bertegangan saat MCB ON (fasa masuk) sementara biru ternyata menjadi kabel tukar tanpa terhubung ke bus netral. Latihan: rancang tabel pencatatan identifikasi kabel untuk 3 titik sakelar rumah lama.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran impedansi lingkar gangguan (<em>earth fault loop impedance</em>) dibahas pada rumpun Pembumian dan Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah suatu titik dapat memakai <em>smart switch</em> netral (Bab 4) atau wajib <em>no-neutral</em> (Bab 5). Sumber: [S1] [S13].</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan terminal N <em>smart switch</em> ke kabel hijau-kuning (PE) sehingga menimbulkan arus bocor yang membahayakan atau memicu trip RCD berulang.</p>
  </details>

  <details>
  <summary><h3>C. Pengujian kontinuitas beban dan tahanan isolasi pra-pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan integritas kabel eksisting sebelum menyambungkan modul elektronik sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kabel putus, sambungan kendur, atau kerusakan isolasi tersembunyi sebelum <em>smart relay</em> dialiri tegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan visual kondisi isolasi PVC yang getas, terbakar, atau terkelupas</li>
    <li>Pengukuran kontinuitas jalur beban dan pencatatan nilai resistansi kontak</li>
    <li>Prinsip pelepasan modul elektronik sebelum melakukan uji <em>megger</em> (500 V DC)</li>
    <li>Kriteria tindak lanjut bila ditemukan sambungan puntir tanpa konektor standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Insulation resistance test</em> mengukur kebocoran arus antara penghantar bertegangan dan bumi/konduktor lain dengan tegangan uji DC tinggi. Modul elektronik harus dilepas agar komponen proteksi surja (MOV/TVS) internal tidak rusak atau menyesatkan pembacaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji isolasi saat seluruh lampu, sakelar pintar, dan relai terlepas: catat hasil L–N, L–PE, dan N–PE dalam M$\Omega$ sesuai batas minimum PUIL 2020 (umumnya $\ge 1\,\text{M}\Omega$ untuk sirkit 230/400 V pada uji 500 V DC).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum memasang <em>smart relay</em> di plafon lembap, uji isolasi menunjukkan L–PE turun ke 0,3 M$\Omega$ akibat kabel terkelupas di dekat rangka baja ringan; kerusakan diperbaiki dulu sebelum modul dipasang. Latihan: susun daftar empat langkah sebelum menggunakan <em>insulation tester</em> pada grup lampu.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengujian kabel tegangan menengah di atas 1 kV berada di luar lingkup instalasi domestik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan dini pada modul Bab 6 dan trip tak terduga saat komisioning Bab 19. Sumber: [S1].</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji <em>megger</em> 500 V DC ketika <em>smart switch</em> sudah terpasang sehingga merusak MOV dan IC catu daya internal.</p>
  </details>

  <details>
  <summary><h3>D. Mitigasi sisa muatan kapasitor dan perangkat beban elektronik</h3></summary>
  <p><strong>Catatan:</strong> Pengamanan terhadap energi tersimpan pada <em>driver</em> LED, kapasitor <em>bypass</em>, dan UPS lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan mengosongkan sumber tegangan sisa agar tidak terjadi kejutan listrik atau percikan saat merangkai ulang terminal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu peluruhan muatan pada kapasitor filter <em>driver</em> LED dan SMPS daya besar</li>
    <li>Bahaya tegangan balik dari baterai UPS atau inverter rumah tangga saat MCB utama padam</li>
    <li>Prosedur tunggu (<em>bleed-down time</em>) dan verifikasi ulang tegangan terminal</li>
    <li>Penanganan aman kapasitor <em>bypass</em> yang terhubung paralel dengan luminer</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Bleed-down time</em> adalah selang waktu yang dibutuhkan kapasitor setelah suplai diputus agar tegangannya turun ke tingkat aman melalui resistor pelepas (<em>bleeder resistor</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah MCB diputus: tunggu minimal 60 detik (atau sesuai petunjuk <em>driver</em>/UPS), periksa kembali tegangan antar-terminal beban dengan multimeter DC dan AC, lalu pastikan tidak ada jalur <em>back-feed</em> dari UPS atau sistem cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu <em>floodlight</em> LED 100 W masih menyimpan tegangan DC pada kapasitor input sesaat setelah sakelar dilepas; teknisi menunggu jeda pelepasan lalu memverifikasi 0 V DC sebelum melepas kawat. Latihan: identifikasi tiga perangkat rumah yang berpotensi tetap menyimpan tegangan atau mengumpan balik daya saat MCB turun.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan desain sistem PV surya dan baterai penyimpanan besar (prosumer) diatur pada SNI 0225:2020 Bagian 8-2 dan tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Mendukung keselamatan pemasangan kapasitor <em>bypass</em> pada Bab 5 dan pemeliharaan berkala Bab 20. Sumber: [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung memegang kedua kutub konektor <em>driver</em> LED atau <em>bypass capacitor</em> beberapa detik setelah daya diputus.</p>
  </details>

  <details>
  <summary><h3>E. Pencatatan kondisi awal dan pembaruan dokumentasi denah</h3></summary>
  <p><strong>Catatan:</strong> Pemotretan kotak sakelar dan pelabelan sirkuit sebelum kabel dilepas untuk mencegah salah rakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun rekaman teknis perubahan pengawatan agar teknisi berikutnya mudah melacak modifikasi instalasi cerdas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dokumentasi foto sebelum pembongkaran dari sudut tegak lurus terminal</li>
    <li>Pemetaan ulang posisi <em>smart relay</em> tersembunyi di atas plafon atau belakang sakelar</li>
    <li>Format catatan label: ID grup MCB, ID perangkat di Home Assistant, dan alamat fisik</li>
    <li>Penyimpanan diagram pengawatan di dalam pintu panel PHB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi <em>as-built</em> adalah gambar atau catatan aktual yang merekam kondisi akhir instalasi setelah seluruh perubahan retrofit selesai dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan format penamaan konsisten pada setiap foto dan tabel: <code>[Lantai]-[Ruang]-[Kode MCB]-[Nama Entitas]</code>, misalnya <code>L1-RTAMU-F2-SW1</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi mencatat lokasi fisik 2 unit relai mikro di atas plafon <em>gypsum</em> tepat di dekat <em>downlight</em> kedua supaya tidak perlu membongkar seluruh plafon saat perawatan. Latihan: buat kerangka tabel 5 kolom untuk mencatat hasil retrofit lima titik sakelar.</p>
  <h4>Batas Cakupan</h4><p>Standar simbol gambar CAD penuh untuk denah rumah tinggal dibahas pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penyerahan sistem <em>as-built</em> pada Bab 18 dan pemecahan masalah Bab 19. Sumber: [S1] [S9].</p>
  <h4>Kesalahan umum</h4><p>Membongkar sakelar tukar (3 kabel atau lebih) sekaligus tanpa foto sehingga posisi kabel <em>traveler</em> tertukar saat pemasangan ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Topologi Daya dan Pengawatan Smart Switch dengan Netral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengawatan <em>smart switch</em> berarsitektur tiga kabel (L–N–L1) yang stabil untuk beban penerangan modern di rumah tinggal.</p>

  <details>
  <summary><h3>A. Skema terminal L–N–L1 dan catu daya internal SMPS siaga</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan tegas antara jalur catu internal perangkat elektronik dan jalur pensaklaran lampu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan merangkai skema pengawatan L–N–L1 serta menjelaskan cara kerja catu daya siaga DC di dalam sakelar pintar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi masing-masing terminal: Fasa masuk (L), Netral kontinu (N), dan Keluaran beban ($L_1$)</li>
    <li>Konversi AC 230 V ke 3,3 V / 5 V DC menggunakan <em>non-isolated buck</em> atau <em>flyback SMPS</em> mini</li>
    <li>Kebutuhan daya siaga khas (0,2–0,8 W tergantung radio Wi-Fi atau Zigbee)</li>
    <li>Keunggulan stabilitas beban rendah (lampu LED 3 W pun tidak berkedip)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur <em>neutral-required smart switch</em> menghubungkan modul elektronik secara paralel antara fasa (L) dan netral (N). Karena arus catu daya internal tidak melewati lampu, tidak timbul arus bocor di luminer saat posisi sakelar OFF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus siaga perangkat dihitung $I_{\text{siaga}} \approx P_{\text{siaga}} / (V \cdot \cos\varphi)$. Untuk beban total sakelar multi-gang, pastikan $I_{\text{total}} = I_{\text{siaga}} + \sum I_{\text{beban},k} \le I_{\text{pengenal}}$ terminal L.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>smart switch</em> Zigbee memiliki daya siaga 0,3 W pada 230 V sehingga menarik ~1,3 mA di jalur L–N terpisah dari lampu LED 5 W. Latihan: hitung total konsumsi energi tahunan (kWh) dari 15 sakelar berdaya siaga 0,5 W masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perancangan skematik internal IC PWM SMPS tingkat komponen tidak termasuk lingkup buku instalasi ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung bagi kelemahan arus bocor pada topologi tanpa netral di Bab 5. Sumber: [S1] [S13].</p>
  <h4>Kesalahan umum</h4><p>Mengambil kawat netral dari sirkit grup MCB yang berbeda sehingga memicu <em>nuisance tripping</em> pada RCD/ELCB yang memantau keseimbangan arus fasa-netral.</p>
  </details>

  <details>
  <summary><h3>B. Pengawatan sakelar pintar multi-gang dan batas arus per kanal</h3></summary>
  <p><strong>Catatan:</strong> Pembagian satu fasa masuk ke beberapa relai keluaran (L1, L2, L3) serta batas gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung distribusi arus pada sakelar 2-gang hingga 4-gang agar tidak melampaui rating kontak tunggal maupun rating total perangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur <em>common live bus</em> internal menuju 2, 3, atau 4 relai mini</li>
    <li>Perbedaan batas arus per kanal (mis. 5 A/kanal) dan batas total bodi (mis. 10 A gabungan)</li>
    <li>Pertimbangan ukuran kabel keluaran tiap cabang lampu</li>
    <li>Pencegahan penumpukan beban lampu daya besar pada satu gang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rating <em>per-channel</em> menyatakan arus maksimum satu relai keluaran, sedangkan rating <em>total gang</em> dibatasi oleh lebar jalur tembaga PCB dan terminal fasa masuk (L) bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dua pertidaksamaan: $I_k \le I_{\text{maks,kanal}}$ untuk setiap kanal $k$, dan $\sum_k I_k \le I_{\text{maks,total}}$. Untuk beban LED, gunakan batas daya LED dari <em>datasheet</em>, bukan sekadar batas resistif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar 3-gang berlabel 10 A total (200 W LED per kanal) tidak boleh mengendalikan 300 W lampu sorot LED di gang 1 walaupun gang 2 dan 3 kosong. Latihan: distribusikan lima grup lampu (120 W, 80 W, 45 W, 60 W, 25 W) ke dalam dua unit sakelar 3-gang dengan margin keamanan 30%.</p>
  <h4>Batas Cakupan</h4><p>Sakelar untuk kendali kipas kecepatan bertingkat dan <em>water heater</em> daya besar diulas terpisah pada Bab 7–8.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan evaluasi arus <em>inrush</em> pengemudi LED pada Bab 7. Sumber: [S2] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan rating per kanal (mis. 3 × 6 A = 18 A) lalu menyambungkannya melalui MCB 16 A melebihi kapasitas terminal input tunggal sakelar.</p>
  </details>

  <details>
  <summary><h3>C. Integrasi sakelar tukar (tangga/2-way) dan multi-arah</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan kabel <em>traveler</em> fisik versus <em>wireless association</em> untuk kendali lampu dari dua atau lebih titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan merangkai metode sakelar dua arah yang tepat menggunakan <em>smart switch</em> tanpa melanggar isolasi sirkuit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ketidakcocokan sakelar mekanis SPDT lama dengan sakelar pintar sentuh</li>
    <li>Opsi 1: pengawatan <em>smart master + dumb auxiliary</em> via terminal <em>traveler</em> sesuai pabrikan</li>
    <li>Opsi 2: satu <em>smart switch</em> di kotak lampu utama ditambah sakelar nirkabel/baterai atau <em>Zigbee binding</em></li>
    <li>Perbandingan biaya, ketergantungan baterai, dan kemudahan servis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Two-way switching</em> mengendalikan satu titik beban dari dua lokasi fisik. <em>Wireless association / binding</em> memungkinkan sakelar kedua mengirim perintah radio langsung ke sakelar pertama tanpa perlu kabel <em>traveler</em> penghubung beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi aman: (1) identifikasi kotak yang memiliki L masuk dan netral; (2) tempatkan sakelar utama berelai di kotak tersebut; (3) ubah fungsi kotak kedua menjadi titik catu L–N bagi sakelar pintar sekunder atau tutup dengan <em>wireless remote</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koridor lantai dua menggunakan satu sakelar pintar Zigbee utama di dekat tangga dan satu <em>wireless switch</em> bertenaga baterai di ujung kamar; keduanya di-<em>bind</em> agar tetap bekerja walau Home Assistant sedang mati. Latihan: buat skema konversi sakelar tangga eksisting 3-kabel menjadi konfigurasi dua arah pintar.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian sakelar tukar mekanis dasar murni dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan mekanisme <em>Zigbee direct binding</em> pada Bab 10. Sumber: [S2] [S8].</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan keluaran dua <em>smart switch</em> berbeda ke satu kabel lampu yang sama secara paralel tanpa protokol sinkronisasi.</p>
  </details>

  <details>
  <summary><h3>D. Pengaturan manajemen panas di dalam kotak tanam tertutup</h3></summary>
  <p><strong>Catatan:</strong> Dampak panas kumulatif dari beberapa relai dan catu SMPS yang bekerja terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung disipasi daya panas total di dalam <em>inbow dos</em> dan memilih tindakan pencegahan penuaan dini komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber panas utama: rugi tembaga kontak relai ($I^2R$), koil relai aktif, dan efisiensi SMPS (~60–75%)</li>
    <li>Pengaruh dinding bata/beton sebagai isolator termal terhadap kenaikan suhu internal</li>
    <li>Pengaruh pemasangan sakelar bersebelahan dalam bingkai <em>multi-frame</em></li>
    <li>Jarak aman terhadap pipa air panas atau pemanas ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daya rugi termal $P_{\text{rugi}}$ menaikkan suhu udara internal kotak tanam sebesar $\Delta T = P_{\text{rugi}} \cdot R_{\theta,\text{ja}}$, yang mempercepat pengeringan kapasitor elektrolitik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total disipasi: $P_{\text{rugi}} = P_{\text{siaga}} + \sum_k I_k^2 R_{\text{kontak}} + n_{\text{aktif}} P_{\text{koil}}$. Bandingkan suhu ruangan maksimum (mis. 35 °C) + $\Delta T$ terhadap rating suhu komponen (biasanya 40–55 °C ambien).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga relai aktif sekaligus (koil 0,4 W/relai) ditambah SMPS 0,5 W dan rugi kontak 0,3 W menghasilkan 2,0 W panas kontinu di dalam kotak sempit. Latihan: bandingkan kenaikan suhu relatif antara modul <em>latching relay</em> (pulsa) dan relai koil kontinu.</p>
  <h4>Batas Cakupan</h4><p>Analisis CFD (<em>computational fluid dynamics</em>) aliran konveksi mikro tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan <em>derating</em> termal relai beban berat pada Bab 7. Sumber: [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar Wi-Fi 3-gang berdaya penuh di dinding luar yang terkena sinar matahari sore langsung tanpa margin suhu.</p>
  </details>

  <details>
  <summary><h3>E. Kualitas terminasi kabel dan pemilihan konektor bantu</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan <em>ferrule</em>, konektor tuas pegas, dan torsi pengencangan yang benar pada terminal kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin sambungan penghantar di belakang <em>smart switch</em> bebas dari panas berlebih, kawat serabut terurai, maupun lepas akibat getaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan menyambung beberapa kawat langsung di satu lubang terminal sekrup sempit</li>
    <li>Pemakaian konektor tuas pegas (<em>lever nut</em> sesuai EN 60998) untuk pencabangan netral</li>
    <li>Aturan <em>crimping ferrule</em> bila memakai kabel serabut fleksibel (NYAF)</li>
    <li>Uji tarik mekanis lembut (<em>tug test</em>) setelah pengencangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Lever connector</em> adalah konektor jepit pegas transparan berstandar EN 60998 yang memungkinkan penyambungan kawat tunggal maupun serabut dengan tekanan konstan dan memudahkan inspeksi visual panjang kupasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti panjang kupasan (<em>strip length</em>) pada bodi konektor/sakelar (lazim 9–11 mm untuk <em>lever nut</em>, 6–8 mm untuk terminal sekrup sakelar pintar); kencangkan sekrup sesuai torsi pabrikan (umumnya 0,4–0,6 Nm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyatukan 3 kawat netral menggunakan konektor tuas 4-lubang menyisakan 1 cabang rapi menuju terminal N sakelar pintar sehingga tidak ada beban mekanis di terminal PCB. Latihan: identifikasi penyebab pemanasan lokal pada terminal baut yang mengikat dua kawat berbeda penampang (1,5 mm² dan 2,5 mm²).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang katalog jenis kabel isolasi PVC/XLPE dari Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kerapian untuk semua perakitan panel/kotak di Bab 6 dan Bab 8. Sumber: [S3].</p>
  <h4>Kesalahan umum</h4><p>Memuntir kabel kaku tanpa konektor lalu menutupnya sebatas selotip PVC di dalam kotak tanam yang padat dan hangat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Smart Switch Tanpa Netral dan Fenomena Arus Bocor Beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah cara kerja <em>no-neutral smart switch</em> untuk instalasi retrofit, penyebab teknis lampu berkedip redup, serta metode mitigasi berbasis datasheet.</p>

  <details>
  <summary><h3>A. Prinsip parasitic power harvesting melalui rangkaian beban</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme pengisian kapasitor internal dari arus bocor kecil ketika sakelar berada pada status OFF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan jalur arus siaga pada <em>smart switch</em> tanpa netral serta membandingkan perilakunya pada kondisi OFF dan ON.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian seri sumber L → modul sakelar → beban lampu → N saat posisi OFF</li>
    <li>Fungsi kapasitor penyimpan energi internal untuk menjaga cip Zigbee/Wi-Fi tetap aktif</li>
    <li>Perbedaan tegangan jatuh pada beban impedansi tinggi (LED daya kecil) dibanding pijar</li>
    <li>Mengapa lampu menjadi komponen kritis dari catu daya sakelar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Parasitic power harvesting</em> (pemungutan daya parasitik) adalah metode memperoleh daya siaga elektronik dengan melewatkan arus kecil kontinu ($I_{\text{bocor}}$) melewati beban ketika sakelar dalam status mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kondisi OFF, impedansi beban lampu ($Z_L$) dan modul catu sakelar ($Z_S$) membentuk pembagi tegangan: $V_{\text{beban}} = V_{\text{jala}} \cdot Z_L / (Z_L + Z_S)$. Arus siaga dibatasi oleh $I_{\text{bocor}} = V_{\text{jala}} / |Z_L + Z_S|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila <em>driver</em> LED memiliki kapasitansi input kecil sehingga $Z_L$ tinggi saat arus sangat kecil, sebagian tegangan jatuh di <em>driver</em> hingga perlahan mengisi kapasitor <em>driver</em> tersebut sampai batas nyala sesaat. Latihan: gambar skema aliran arus saat posisi sakelar OFF dan saat posisi ON.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk beban penerangan yang dirancang kompatibel; dilarang diterapkan pada beban motor atau transformator daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Merupakan alternatif retrofit dari arsitektur L–N–L1 pada Bab 4. Sumber: [S13].</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar <em>no-neutral</em> pada grup stopkontak dinding atau sakelar kipas angin langit-langit.</p>
  </details>

  <details>
  <summary><h3>B. Analisis fisika LED ghosting dan flicker berkala</h3></summary>
  <p><strong>Catatan:</strong> Penyebab lampu LED tetap menyala redup atau berkedip tiap beberapa detik saat sakelar dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis akar masalah <em>ghosting</em> dan <em>flicker</em> berdasarkan interaksi arus bocor sakelar dan rangkaian <em>driver</em> LED.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan <em>ghosting</em> (nyala redup konstan) vs <em>pulsed flicker</em> (kedip periodik seperti kilatan)</li>
    <li>Siklus pengisian–pengosongan kapasitor filter di dalam <em>driver</em> LED berdaya rendah</li>
    <li>Pengaruh kabel panjang paralel dalam konduit yang menambah kopling kapasitif parasitik</li>
    <li>Ketergantungan pada jenis <em>driver</em> LED (kapasitif <em>dropper</em> murah vs <em>switching driver</em> ber-PFC)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>LED ghosting</em> adalah pendaran redup lampu LED dalam kondisi mati akibat arus bocor melewati ambang konduksi dioda. <em>Flicker</em> periodik terjadi ketika tegangan kapasitor <em>driver</em> mencapai tegangan ambang mulai (<em>start-up</em>), menyala singkat, lalu kembali turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi periode kedip sederhana: $t \approx C_{\text{driver}} \cdot \Delta V / I_{\text{bocor}}$ (pendekatan linear arus pengisian efektif). Semakin tinggi $I_{\text{bocor}}$ atau semakin kecil $C_{\text{driver}}$, semakin cepat frekuensi kedip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bohlam LED 4 W berkedip tiap 2 detik ketika dikendalikan sakelar <em>no-neutral</em> tanpa <em>bypass</em> karena arus bocor 1 mA mengisi kapasitor kecil <em>driver</em>-nya. Latihan: urutkan langkah pengujian untuk membedakan <em>flicker</em> akibat <em>smart switch</em> dengan <em>flicker</em> akibat <em>driver</em> LED rusak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas fenomena kedip modulasi PWM kamera atau <em>dimmer phase-cut</em> bertegangan tinggi di atas 250 V.</p>
  <h4>Keterkaitan</h4><p>Dipecahkan secara perangkat keras pada subbab C berikutnya. Sumber: [S13].</p>
  <h4>Kesalahan umum</h4><p>Mengganti satu bohlam LED berkualitas tinggi dengan bohlam berdaya watt lebih rendah yang justru memperparah ketidakstabilan sakelar.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan dan pemasangan kapasitor bypass di luminer</h3></summary>
  <p><strong>Catatan:</strong> Pengalihan jalur arus siaga melewati beban lampu menggunakan kapasitor paralel berstandar keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung impedansi kapasitor <em>bypass</em> pada 50 Hz dan memasangnya secara aman paralel pada terminal lampu pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kapasitor <em>bypass</em> (tipe X2) dipasang paralel di ujung luminer, bukan di belakang kotak sakelar</li>
    <li>Rumus reaktansi kapasitif $X_C = 1 / (2\pi f C)$ untuk pita 50 Hz</li>
    <li>Evaluasi arus reaktif pengalihan dan daya disipasi nyata (hampir nol pada kapasitor murni)</li>
    <li>Persyaratan tegangan pengenal kapasitor keselamatan kelas X2 (minimal 275 V AC / 305 V AC)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Bypass capacitor</em> adalah komponen pasif kelas keselamatan X2 yang dipasang paralel dengan beban lampu (antara $L_1$ dan N di rumah lampu) guna menyediakan jalur impedansi rendah bagi arus bocor siaga sakelar pintar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f = 50\,\text{Hz}$ dan $C = 0{,}47\,\mu\text{F}$: $X_C = 1/(2\pi \cdot 50 \cdot 0{,}47\times 10^{-6}) \approx 6.773\,\Omega$. Arus lewat kapasitor saat lampu ON (230 V): $I_C = 230/6.773 \approx 34\,\text{mA}$ (daya reaktif ~7,8 VAR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada grup tiga lampu paralel, satu kapasitor <em>bypass</em> dipasang di terminal luminer pertama yang paling dekat dengan sakelar agar jalur balik terpendek tercapai. Latihan: hitung $X_C$ dan arus reaktif untuk kapasitor <em>bypass</em> 0,33 $\mu$F dan 1,0 $\mu$F pada sistem 220 V / 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Jangan menggantikan kapasitor X2 resmi pabrikan dengan kapasitor polaritas DC elektrolitik atau kapasitor keramik tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat keamanan pelepasan muatan kapasitor pada Bab 3 Subbab D. Sumber: [S2] [S13].</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor <em>bypass</em> langsung antara terminal L dan L1 di kotak sakelar sehingga justru memintas sakelar dan membuat lampu tidak mau padam sempurna.</p>
  </details>

  <details>
  <summary><h3>D. Batas beban minimum datasheet dan perilaku multi-gang no-neutral</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kanal kedua atau ketiga pada sakelar multi-gang sering gagal menyala stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kesesuaian beban minimum tiap kanal berdasarkan dokumen teknis pabrikan agar perangkat tidak terus <em>reboot</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa aturan lisan 'minimal 5–10 W' tidak selalu akurat lintas cipset</li>
    <li>Peran kanal utama (L1) sebagai penyedia catu daya primer pada banyak model multi-gang</li>
    <li>Dampak beban LED sangat efisien (2–3 W) terhadap penurunan daya cip radio Wi-Fi saat transmisi puncak</li>
    <li>Pengujian dengan lampu nyata proyek sebelum pengadaan massal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Minimum load rating</em> adalah daya atau arus terkecil yang harus tersambung pada keluaran beban agar rangkaian pengumpul daya <em>no-neutral</em> tetap mampu menstabilkan tegangan DC internalnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji penerimaan lapangan: sambungkan beban aktual terkecil di kanal L1, L2, dan L3; amati selama 15 menit pada kondisi radio aktif (memicu pergantian status berulang tiap menit) sambil memantau apakah perangkat kehilangan koneksi (<em>offline</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sakelar Wi-Fi <em>no-neutral</em> membutuhkan beban lebih besar dibanding versi Zigbee karena lonjakan arus transmisi Wi-Fi yang lebih tinggi, sehingga pada lampu 3 W sakelar Wi-Fi berulang kali terputus dari jaringan. Latihan: susun lembar perbandingan uji beban minimum untuk tiga merek sakelar berbeda.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi spesifikasi detail modul RF internal dibahas secara terpisah pada Bab 9 (Wi-Fi) dan Bab 10 (Zigbee).</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah proyek perlu beralih ke penarikan kawat netral di Bab 4. Sumber: [S13].</p>
  <h4>Kesalahan umum</h4><p>Memasang lampu hias LED 2 W pada kanal 1 sakelar <em>no-neutral</em> sementara beban utama 30 W diletakkan di kanal 3.</p>
  </details>

  <details>
  <summary><h3>E. Matriks keputusan: retrofit no-neutral atau tarik kawat netral baru</h3></summary>
  <p><strong>Catatan:</strong> Analisis teknis, estetika, biaya, dan risiko keselamatan untuk renovasi maupun gedung jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keputusan rekayasa yang terukur antara memakai sakelar <em>no-neutral</em> atau memodifikasi jalur kabel untuk menambahkan netral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya material tambahan (kabel + <em>bypass</em>) dibanding jasa bobok/penarikan pipa konduit</li>
    <li>Keterbatasan jumlah lampu paralel dan jenis beban di masa depan</li>
    <li>Dampak pemilihan protokol: Zigbee <em>no-neutral</em> tidak berfungsi sebagai <em>router</em> jala</li>
    <li>Skenario hibrida: netral pada area baru/plafon mudah diakses, <em>no-neutral</em> pada dinding keramik/beton</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keputusan retrofit harus mempertimbangkan bahwa mayoritas sakelar <em>no-neutral</em> Zigbee bekerja sebagai <em>End Device</em> (tidak meneruskan sinyal jala), berbeda dari versi dengan netral yang umumnya berfungsi sebagai <em>Router</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tiga pertanyaan penyaring: (1) apakah pipa konduit ke kotak sambung masih memiliki ruang tarik untuk 1 kawat netral biru? (2) apakah beban berupa LED murni? (3) apakah lokasi memerlukan fungsi <em>mesh router</em> Zigbee?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang kerja di dinding partisi <em>gypsum</em> mudah ditarik kabel netral baru dalam 20 menit, sedangkan dinding batu alam ruang tamu dipertahankan memakai sakelar Zigbee <em>no-neutral</em> dengan <em>bypass</em>. Latihan: evaluasi 5 ruangan pada rumah lama dan rekomendasikan topologi tiap titik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis pengembalian modal finansial komersial proyek skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke arsitektur <em>Zigbee router</em> di Bab 10 dan perancangan hibrida di Bab 18. Sumber: [S8] [S13].</p>
  <h4>Kesalahan umum</h4><p>Memenuhi seluruh rumah dengan sakelar Zigbee <em>no-neutral</em> lalu heran mengapa sinyal jala lemah di lantai atas karena tidak ada satu pun <em>router</em> aktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Smart Relay Tersembunyi dan Modul Mikro Belakang Sakelar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan modul relai pintar kompak (<em>in-wall micro module</em>) untuk mengotomatisasi sakelar mekanis eksisting tanpa mengganti tampilan bingkai.</p>

  <details>
  <summary><h3>A. Arsitektur terminal input S1/S2 kering vs bertegangan</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan input penginderaan sinyal sakelar fisik yang mengacu fasa AC dibanding kontak bebas tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami skema input kendali lokal (S1/S2 atau SW1/SW2) pada modul mikro guna mencegah kerusakan papan akibat salah tegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input bertegangan jala (AC L-triggered) yang umum pada modul kompak 230 V</li>
    <li>Input kontak kering (<em>dry contact</em>) bertegangan ekstra rendah internal</li>
    <li>Batas panjang kabel kontrol sakelar ke modul guna mencegah pemicu kapasitif palsu</li>
    <li>Larangan menyatukan input AC dengan sinyal eksternal dari sumber fasa berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Dry contact input</em> adalah terminal input yang tidak memerlukan tegangan eksternal untuk memicu relai—cukup ditutup secara pasif. Sebaliknya, <em>wet/live-switched input</em> mendeteksi pulsa tegangan fasa 220–230 V AC dari sakelar dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa diagram resmi modul: ukur dengan multimeter apakah terminal SW/S1 terhubung ke potensial fasa internal (beberapa modul memberi tegangan DC tidak terisolasi relatif terhadap N), sehingga kabel sakelar tetap wajib diisolasi setara 230 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghubungkan kabel fasa 220 V ke terminal S1/S2 pada modul yang didesain untuk kontak kering murni langsung menghanguskan IC detektor input. Latihan: gambar dua konfigurasi pengawatan berbeda untuk modul berinput L-triggered dan modul berinput <em>dry contact</em>.</p>
  <h4>Batas Cakupan</h4><p>Pengkabelan input PLC industri 24 V DC berada di luar bahasan (lihat rumpun Instalasi Industri).</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan ketentuan isolasi kotak tanam IEC 60670 pada Bab 2 Subbab D. Sumber: [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyentuh terminal SW tanpa memutus MCB dengan anggapan input sakelar hanyalah tegangan rendah 3,3 V yang aman disentuh.</p>
  </details>

  <details>
  <summary><h3>B. Konfigurasi sakelar toggle vs push-button (momentary)</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian mode perangkat lunak modul terhadap perilaku mekanis sakelar dinding lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan mengonfigurasi mode input <em>edge</em>, <em>toggle</em>, dan <em>momentary</em> agar sinkronisasi fisik dan aplikasi tetap intuitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode <em>edge switch</em> untuk sakelar jungkit (<em>rocker/toggle</em>) biasa — setiap perubahan posisi membalik status</li>
    <li>Mode <em>momentary/push-button</em> — tekan singkat untuk ON/OFF, tekan lama untuk peredupan (<em>dimming</em>)</li>
    <li>Mode <em>detached relay</em> — tombol fisik hanya mengirim peristiwa ke Home Assistant tanpa memutus daya lampu pintar</li>
    <li>Penanganan sinkronisasi pada sakelar tukar dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Detached mode</em> adalah fitur relai pintar yang memisahkan secara logis penekanan tombol dinding dari kondisi kontak relai sehingga lampu pintar (<em>smart bulb</em>) tetap memperoleh catu daya kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur parameter input modul setelah perakitan: (1) uji 5 kali penekanan tombol fisik; (2) ubah status lewat Home Assistant; (3) pastikan perubahan berikutnya dari dinding tidak memerlukan dua kali tekan untuk merespons.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu kamar tidur menggunakan bohlam Zigbee <em>tunable white</em>; relai mikro disetel ke <em>detached mode</em> agar sakelar fisik tidak memutus listrik bohlam, melainkan mengirim pemicu skenario malam. Latihan: jelaskan perbedaan perilaku tiga mode input saat lampu dimatikan dari ponsel.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman <em>firmware</em> kustom tingkat register mikrokontroler tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan perancangan <em>manual override</em> dan skenario <em>smart bulb</em> pada Bab 16. Sumber: [S3] [S9].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan modul pada mode bawaan <em>momentary</em> ketika disambungkan ke sakelar <em>toggle</em> standar sehingga lampu berkedip cepat atau gagal terkunci.</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi kontak kering (dry contact) untuk gerbang, boiler, dan interlock</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan modul relai berisolasi galvanis penuh antara catu daya AC modul dan sakelar keluaran I/O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan <em>dry contact smart relay</em> secara aman untuk mengendalikan perangkat berpapan kontrol terpisah seperti motor pagar atau pemanas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan relai ber-output terhubung L internal vs relai berterminal I (in) dan O (out) bebas potensial</li>
    <li>Pemicuan pulsa sesaat (<em>inching/auto-off</em> 0,5–2 detik) untuk tombol kontrol gerbang elektrik</li>
    <li>Pengendalian sinyal <em>enable</em> pada termostat boiler atau unit AC sentral</li>
    <li>Verifikasi tegangan dan arus maksimum kontak I–O pada AC maupun DC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Galvanic isolation</em> pada <em>dry contact relay</em> berarti tidak ada jalur listrik langsung antara catu daya AC (L–N) yang menghidupkan modul dengan pasangan kontak sakelar (I–O) yang mengontrol peralatan eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji kontinuitas dengan multimeter pada terminal I–O saat modul terlepas dari beban eksternal: pastikan resistansi terhadap L maupun N tidak terhubung (<em>open loop</em>/M$\Omega$) sebelum disambungkan ke papan kontrol gerbang 12/24 V DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor gerbang otomatis memiliki terminal pemicu tombol <em>push-button</em> 24 V DC; relai <em>dry contact</em> disetel <em>inching</em> 1 detik agar mensimulasikan tekanan tombol manual tanpa mengunci relai terus-menerus. Latihan: jelaskan mengapa relai non-kering biasa akan merusak papan kontrol gerbang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan sistem <em>emergency stop</em> mesin pabrik berstandar keselamatan fungsional SIL/PL.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan koordinasi proteksi beban induktif dan dioda <em>flyback</em> DC pada Bab 7. Sumber: [S3] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan keluaran L bertegangan 220 V AC dari modul biasa ke terminal input pemicu 12 V DC milik panel alarm atau pagar.</p>
  </details>

  <details>
  <summary><h3>D. Pemasangan di kotak sambung plafon (junction box) dan akses servis</h3></summary>
  <p><strong>Catatan:</strong> Strategi penempatan modul ketika kotak tanam dinding terlalu dangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang instalasi modul mikro di atas plafon atau dalam kotak cabang tertutup yang tetap aman, sejuk, dan mudah dirawat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan menempatkan relai di dekat lampu dibanding di belakang sakelar</li>
    <li>Penggunaan kotak penutup IP44/IP54 tahan api agar modul tidak diletakkan telanjang di atas rangka plafon</li>
    <li>Dampak penurunan sinyal RF saat modul berada di balik dak beton atau rangka baja ringan</li>
    <li>Penandaan posisi servis di balik <em>downlight</em> atau lubang inspeksi (<em>manhole</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>In-ceiling junction box</em> adalah selungkup pelindung yang menyatukan titik percabangan kabel plafon dengan modul relai mikro agar terlindung dari debu, serangga, kelembapan, dan hewan pengerat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemasangan plafon: (1) pastikan kabel keluar-masuk melewati <em>cable gland</em> atau <em>grommet</em>; (2) ikat/fiksasi kotak ke struktur stabil; (3) uji kekuatan sinyal radio (RSSI/LQI) setelah penutup logam/plafon dipasang kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dapur dengan dinding keramik yang memiliki <em>inbow dos</em> dangkal 35 mm, modul relai ditempatkan di dalam kotak IP54 tepat di atas lubang <em>downlight</em> pertama agar tetap mudah ditarik saat perbaikan. Latihan: identifikasi tiga kerugian jika modul ditaruh bebas di atas papan <em>gypsum</em> tanpa kotak pelindung.</p>
  <h4>Batas Cakupan</h4><p>Standar kekuatan struktural rangka plafon gedung tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan uji pemecahan masalah akses servis pada Bab 19. Sumber: [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan modul relai di balik plafon tertutup permanen tanpa jalur akses atau peta <em>as-built</em>.</p>
  </details>

  <details>
  <summary><h3>E. Konfigurasi power-on state pasca-pemadaman listrik</h3></summary>
  <p><strong>Catatan:</strong> Pengaturan status otomatis relai (ON, OFF, Restore Last State) setelah tegangan jala kembali pulih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perilaku pemulihan daya tiap relai agar aman dan tidak mengganggu penghuni setelah listrik PLN padam tengah malam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi status: <em>Always OFF</em>, <em>Always ON</em>, <em>Restore Last State</em>, dan <em>Switch State</em></li>
    <li>Penggunaan <em>Always ON</em> untuk kompatibilitas lampu darurat atau sakelar yang harus bisa dinyalakan ulang secara klasik</li>
    <li>Penggunaan <em>Always OFF</em> pada pemanas, setrika, atau pompa guna menghindari bahaya penyalaan tak diawasi</li>
    <li>Mitigasi lonjakan arus serentak (<em>staggered startup</em>) saat seluruh relai menyala bersamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Power-on behavior</em> adalah kebijakan <em>firmware</em> yang menentukan keadaan kontak relai segera setelah catu daya AC pulih dari gangguan pemadaman listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan tabel kebijakan per kategori beban: penerangan kamar tidur → <em>OFF</em> (atau <em>toggle-recover</em> bila perlu), pompa/pemanas → <em>OFF</em>, lampu teras berjadwal → <em>Restore</em> lalu koreksi otomatis lewat automasi berbasis sensor cahaya/waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah pemadaman listrik pukul 02.00 dini hari, seluruh <em>smart relay</em> kamar tidur diatur <em>Always OFF</em> agar penghuni tidak terbangun oleh lampu terang mendadak. Latihan: tentukan <em>power-on state</em> paling aman untuk lima jenis beban rumah (AC kamar, lampu koridor, akuarium, <em>water heater</em>, lampu taman).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi <em>watchdog</em> perangkat lunak server otomasi dijelaskan di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Diuji langsung melalui simulasi pemutusan listrik pada Bab 19 Subbab D. Sumber: [S3] [S9].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua relai berstatus <em>Always ON</em> sehingga pasca-gangguan tengah malam seluruh lampu rumah menyala dan memicu lonjakan arus total.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Karakteristik Beban Listrik dan Rating Kontak Penyambung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa arus <em>inrush</em> pengemudi LED, beban induktif motor, dan jenis sakelar (relai mekanis vs triac/SSR) menentukan umur panjang perangkat pintar.</p>

  <details>
  <summary><h3>A. Perbedaan stres listrik pada beban resistif, induktif, dan kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan stres penyakelaran berdasarkan faktor daya, fase arus–tegangan, dan puncak arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme keausan kontak relai dan kerusakan semikonduktor saat memutus atau menyambung tiga jenis beban utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban resistif (pemanas air, lampu pijar): faktor daya mendekati 1, tanpa lonjakan induktif</li>
    <li>Beban induktif (motor kipas, pompa, solenoid, kontaktor): tegangan balik saat pemutusan (<em>back-EMF</em>)</li>
    <li>Beban kapasitif/elektronik (<em>driver</em> LED, SMPS): lonjakan pengisian kapasitor input singkat berarus sangat tinggi</li>
    <li>Penggunaan faktor daya ($\cos\varphi$) pada perhitungan arus kerja tunak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arus kerja satu fasa dihitung $I_{\text{beban}} = P / (V \cdot \cos\varphi \cdot \eta)$. Beban induktif menghasilkan transien tegangan tinggi saat dibuka, sedangkan beban kapasitif menghasilkan pulsa arus tinggi saat ditutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus nyata: misalnya motor pompa 370 W pada 220 V dengan $\cos\varphi = 0{,}75$ dan $\eta = 0{,}80$ menarik $I \approx 370 / (220 \times 0{,}75 \times 0{,}80) = 2{,}80\,\text{A}$ tunak, dengan arus <em>start</em> bisa mencapai 4–6 kali lipatnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu LED 100 W total yang hanya menarik ~0,48 A tunak ternyata dapat menyamai stres penyakelaran beban resistif jauh lebih besar karena arus pengisian kapasitor <em>driver</em>. Latihan: hitung arus tunak sebuah kipas angin 60 W ($\cos\varphi = 0{,}8$, $\eta = 0{,}85$) dan sebutkan risiko utamanya saat dimatikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori bilangan kompleks fasor listrik dasar yang berada di buku dasar kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melandasi pemilihan perangkat proteksi <em>snubber</em> dan kontaktor pada subbab berikutnya. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Menilai kemampuan sakelar pintar semata dari angka Watt pada label lampu tanpa memeriksa jenis beban dan faktor daya.</p>
  </details>

  <details>
  <summary><h3>B. Arus inrush pengemudi LED dan fenomena contact welding</h3></summary>
  <p><strong>Catatan:</strong> Mengapa beberapa lampu LED kecil bisa mengelas kontak relai 10 A secara permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi besarnya pulsa arus <em>inrush</em> gabungan beberapa <em>driver</em> LED terhadap daya tahan kontak relai mini.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber lonjakan: pengisian kapasitor <em>bulk</em> segera setelah jembatan penyearah pada sisi input AC</li>
    <li>Durasi singkat (fraksi milidetik) tetapi puncak dapat mencapai puluhan kali arus tunak</li>
    <li>Akumulasi energi busur mikro (<em>arc energy</em>) yang melelehkan permukaan kontak perak/tungsten (<em>welding</em>)</li>
    <li>Keterbatasan data <em>inrush</em> yang tidak selalu dicantumkan produsen lampu konsumen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Contact welding</em> adalah penyatuan logam kontak relai secara permanen akibat pemanasan lokal ekstrem dari lonjakan arus <em>inrush</em> berulang, sehingga lampu tidak dapat dimatikan meski relai telah diperintah OFF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan pulsa dari $n$ <em>driver</em> identik yang dinyalakan serentak ($I_{\text{inrush,total}} \approx n \cdot I_{\text{inrush,satuan}}$ untuk puncak koinsiden terburuk) dan bandingkan terhadap rating beban LED/TV-rated atau data lonjakan <em>inrush</em> pabrikan relai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 10 buah <em>downlight</em> LED yang masing-masing memiliki arus puncak <em>inrush</em> 8 A saat tersambung pada fase puncak dapat menghasilkan pulsa gabungan mendekati 80 A sesaat yang melampaui kemampuan relai mikro tanpa <em>rating</em> LED. Latihan: usulkan dua strategi kabel/logika untuk mengurangi arus <em>inrush</em> gabungan pada ruang rapat kecil.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan <em>inrush</em> transformator daya tegangan menengah tidak termasuk bahasan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan solusi <em>zero-crossing switching</em> pada subbab C dan <em>NTC limiter</em> pada subbab E. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan 15–20 lampu LED sekaligus ke satu kontak relai mikro 5 A hanya karena daya totalnya 180 W.</p>
  </details>

  <details>
  <summary><h3>C. Zero-crossing switching pada SSR/triac dibanding relai elektromekanis</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan penyakelaran nol-tegangan efektif menekan lonjakan arus dan kapan tidak tepat digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan cara kerja SSR/triac <em>zero-cross</em>, <em>random turn-on</em>, dan relai elektromekanis pada beragam beban rumah cerdas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik <em>zero-crossing</em> SSR: menyala saat tegangan AC mendekati nol, padam saat arus melewati nol</li>
    <li>Mengapa SSR AC umumnya tidak dapat memutus beban arus searah (DC)</li>
    <li>Kebutuhan beban induktif berat (trafo/motor) yang kadang membutuhkan <em>random turn-on</em></li>
    <li>Masalah arus bocor <em>off-state</em> dan kebutuhan pendingin (<em>heatsink</em>) pada SSR daya besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Zero-crossing switching</em> adalah teknik penyakelaran semikonduktor yang menunda penutupan hingga tegangan jala melewati titik 0 V guna memperkecil lonjakan pengisian kapasitor dan gangguan EMI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi disipasi SSR: $P_{\text{SSR}} \approx V_{\text{drop}} \cdot I_{\text{beban}}$ (untuk triac sekitar 1,0–1,5 V × $I$). Pada arus 5 A, SSR melepas ~5–7,5 W panas kontinu yang membutuhkan ruang pendinginan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar <em>solid-state</em> tanpa <em>heatsink</em> yang dipasang di kotak tanam tertutup untuk memutus pemanas air 1.500 W (~6,8 A) akan mengalami panas berlebih (~8–10 W rugi), sementara relai elektromekanis hanya merugi <0,5 W di kontak. Latihan: pilih jenis sakelar terbaik untuk (a) pemanas 1.000 W, (b) deretan lampu LED, dan (c) solenoid DC 24 V.</p>
  <h4>Batas Cakupan</h4><p>Perancangan rangkaian <em>gate driver</em> triac dan <em>snubber</em> internal chip tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pilihan modul rel DIN pada Bab 8. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan modul SSR keluaran AC (<em>triac-based</em>) untuk memutus catu daya DC strip LED 12/24 V sehingga beban gagal dimatikan.</p>
  </details>

  <details>
  <summary><h3>D. Peredam RC snubber dan flyback diode untuk beban induktif</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan percikan busur kontak dan tegangan lonjakan balik saat mematikan koil dan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan menempatkan <em>RC snubber</em> (AC) atau <em>flyback diode</em> (DC) secara benar guna melindungi relai pintar dan mencegah <em>reboot</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi <em>RC snubber</em> (resistor seri kapasitor X2) meredam laju kenaikan tegangan $dv/dt$ dan <em>ringing</em> AC</li>
    <li>Mengapa <em>RC snubber</em> tidak membantu mengatasi <em>inrush</em> pengisian kapasitor LED</li>
    <li>Efek samping kenaikan arus bocor <em>off-state</em> akibat pemasangan <em>RC snubber</em></li>
    <li>Fungsi <em>flyback/freewheeling diode</em> dipasang paralel terbalik pada koil solenoid atau relai DC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>RC snubber</em> adalah jaringan seri resistor-kapasitor yang dipasang paralel pada kontak atau beban induktif AC untuk menyerap energi magnetis saat pemutusan. <em>Flyback diode</em> mengedarkan arus induksi koil DC secara aman ketika sakelar terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal praktis <em>RC snubber</em> AC 230 V beban kecil/menengah mengikuti spesifikasi pabrikan (mis. 47 $\Omega$ / 0,1–0,47 $\mu$F X2 sesuai datasheet modul); hitung arus bocor tambahan $I_C = 2\pi f C V$ agar tidak membuat lampu LED menyala samar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor <em>exhaust fan</em> atau koil kontaktor AC dipasang modul <em>RC snubber</em> pabrikan paralel di terminal koil (A1–A2) sehingga <em>smart relay</em> berhenti <em>restart</em> saat mematikan kipas. Latihan: jelaskan ke mana arus energi tersimpan mengalir sesaat setelah relai memutus koil kunci pintu elektrik 12 V DC dengan <em>flyback diode</em>.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan osilasi transien orde tinggi menggunakan perangkat lunak SPICE tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan perlindungan EMC pada Bab 2 Subbab C. Sumber: [S11].</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>RC snubber</em> secara otomatis pada beban lampu LED berdaya kecil sehingga justru menciptakan gejala <em>LED ghosting</em>.</p>
  </details>

  <details>
  <summary><h3>E. Pembatas lonjakan NTC thermistor dan penggunaan kontaktor bantu</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan pengamanan saat arus mulai melampaui batas wajar relai pintar kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan perlu menambahkan pembatas <em>inrush</em> NTC atau memindahkan pemutusan beban ke kontaktor rel DIN eksternal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip NTC thermistor: resistansi awal tinggi saat dingin untuk menahan puncak <em>inrush</em>, lalu turun saat panas</li>
    <li>Keterbatasan NTC: membutuhkan waktu pendinginan ulang (<em>cool-down</em>) bila dinyalakan-matikan cepat</li>
    <li>Aturan praktis pemakaian kontaktor/relai daya eksternal untuk pompa, AC, atau pemanas >1.000 W</li>
    <li>Isolasi pemisahan: relai pintar hanya menggerakkan koil kontaktor berarus sangat kecil (<50 mA)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Negative Temperature Coefficient</em> (NTC) <em>inrush current limiter</em> adalah resistor peka suhu yang membatasi arus awal namun dapat menghambat arus saat suhu tubuhnya naik; kontaktor adalah relai daya mekanis berkapasitas besar untuk beban berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $I_{\text{start}}$ beban melampaui kapasitas kontak <em>smart relay</em>, rancang rangkaian tidak langsung: keluaran <em>smart relay</em> → koil kontaktor A1/A2 (AC 230 V, + <em>RC snubber</em> bila perlu), sedangkan beban daya tinggi melewati kontak utama kontaktor (NO) terproteksi MCB sesuai KHA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa air sumur 750 W tidak disambung langsung ke <em>smart relay</em> 10 A melainkan melalui kontaktor 25 A AC-3 yang dikendalikan koilnya oleh <em>smart relay</em>. Latihan: hitung rasio beban arus <em>smart relay</em> sebelum dan sesudah penambahan kontaktor bantu.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail pemilihan ukuran kontaktor motor 3 fasa industri dibahas pada rumpun Instalasi Industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar desain panel otomasi pada Bab 8. Sumber: [S1] [S11].</p>
  <h4>Kesalahan umum</h4><p>Memasang <em>smart plug</em> atau relai mikro langsung pada sirkuit pemanas air 2.000 W atau pompa berulang kali hingga terminal meleleh.</p>
  </details>

  <details>
  <summary><h3>F. Derating termal dan umur siklus mekanis/elektrikal kontak</h3></summary>
  <p><strong>Catatan:</strong> Membaca kurva penurunan kemampuan arus terhadap suhu ambien dan jenis beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor pengurangan kapasitas (<em>derating</em>) agar umur kontak relai pintar memenuhi harapan operasi bertahun-tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan umur siklus mekanis (jutaan kali tanpa beban) vs umur elektrikal (puluhan ribu kali pada arus penuh)</li>
    <li>Penurunan kapasitas arus pada suhu lingkungan di atas 25–40 °C</li>
    <li>Dampak siklus ON/OFF terlalu rapat akibat logika sensor gerak tanpa <em>cooldown</em></li>
    <li>Margin keamanan desain minimum 25–30% untuk instalasi tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Thermal derating</em> adalah pengurangan arus kerja maksimum yang diizinkan akibat kenaikan suhu lingkungan sekitar atau kepadatan pemasangan modul di dalam ruang tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan faktor desain: $I_{\text{desain}} \le k_T \cdot k_{\text{beban}} \cdot I_{\text{label}}$, dengan $k_T$ dari kurva suhu pabrikan (mis. 0,8 bila kotak tertutup panas) dan $k_{\text{beban}}$ menyesuaikan kategori beban induktif/LED.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: relai dengan umur elektrikal 50.000 siklus pada beban penuh akan habis dalam ~2,7 tahun jika dipicu <em>switching</em> 50 kali/hari; memperbesar margin relai atau memakai kontaktor memperpanjang umur jauh di atas 10 tahun. Latihan: hitung perkiraan umur pakai tahunan relai jika diaktifkan 30 kali per hari pada daya 80% batas elektrikal.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik Weibull kegagalan komponen pabrikan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan penyusunan interval inspeksi pemeliharaan pada Bab 20. Sumber: [S3] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan otomasi penyalaan-pemadaman pompa atau kompresor AC setiap 1 menit tanpa jeda minimum (<em>anti-short-cycle</em>).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Smart Relay Rel DIN dan Otomasi pada Panel Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas integrasi modul otomasi cerdas yang dipasang langsung pada rel DIN 35 mm di dalam panel distribusi rumah tinggal (PHB/SDP).</p>

  <details>
  <summary><h3>A. Tata letak modul DIN-rail 35 mm bersama gawai proteksi</h3></summary>
  <p><strong>Catatan:</strong> Prinsip penempatan fisik modul pintar, jarak udara pendinginan, dan kerapian jalur penghantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menata posisi <em>smart relay</em> rel DIN di dalam panel PHB tanpa mengganggu operasional MCB/RCD atau akses teknisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar ukuran modul (1 TE / 18 mm per lebar kutub) di atas rel DIN 35 mm</li>
    <li>Pengelompokan zona: zona gawai proteksi utama/MCB di kiri, zona relai otomasi dan terminal di kanan</li>
    <li>Pemberian jarak ventilasi/spacer termal di samping modul yang melepas panas</li>
    <li>Kebutuhan penandaan label permanen pada <em>front cover</em> panel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Teilungs Einheit</em> (TE) atau satuan modul DIN adalah kelipatan lebar 17,5–18 mm standar panel listrik distribusi tegangan rendah untuk memudahkan tata letak seragam bersama MCB dan RCD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lebar rel bebas: $W_{\text{total}} = \sum W_{\text{MCB/RCD}} + \sum W_{\text{smart relay}} + W_{\text{kontaktor}} + W_{\text{cadangan (20\%)}}$, lalu pastikan kotak panel memiliki tinggi dan kedalaman mencukupi penutup depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 RCD (2 TE) + 6 MCB 1P (6 TE) + 2 modul relai pintar ganda (4 TE) + 1 kontaktor (2 TE) membutuhkan 14 TE ditambah cadangan 20% (~3 TE) → pilih kotak panel minimal 18–24 TE. Latihan: rancang denah baris untuk 2 baris rel DIN di rumah dua lantai.</p>
  <h4>Batas Cakupan</h4><p>Desain ukuran busbar tembaga utama dan pemilihan MCCB/ACB gedung bertingkat dibahas pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi kelanjutan struktural bagi pengamanan panel rumah Buku 10 dan Buku 12. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Memenuhi kotak panel hingga 100% penuh tanpa ruang cadangan sehingga panas SMPS relai memengaruhi kurva trip termal MCB di sebelahnya.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan jalur daya 230 V dan sinyal kendali tegangan ekstra rendah</h3></summary>
  <p><strong>Catatan:</strong> Kepatuhan isolasi serta pencegahan gangguan induksi antara kabel daya dan antena/sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang perutean kabel di dalam <em>wire duct</em> panel untuk memisahkan penghantar AC berarus tinggi dari kabel sensor atau antarmuka data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pemisahan <em>duct</em> atau sekat fisik untuk kabel 230 V AC vs kabel SELV (mis. 5–24 V DC / RS-485 / sensor)</li>
    <li>Penempatan antena eksternal di luar pintu panel logam (<em>Faraday cage effect</em>)</li>
    <li>Penggunaan kabel berpelindung (<em>shielded</em>) bila melintas dekat jalur beban pompa</li>
    <li>Jalur pembumian pintu panel logam yang tidak putus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panel berbahan pelat baja bertindak sebagai sangkar Faraday yang meredam sinyal Wi-Fi/Zigbee/Thread secara drastis apabila antena perangkat terkurung di dalam kotak logam tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh penghantar sinyal tegangan ekstra rendah memiliki rating isolasi setara tegangan tertinggi dalam <em>trunking</em> yang sama atau dipisahkan secara fisik melalui partisi/pipa tersendiri sesuai PUIL 2020 Bagian 5-52.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: modul <em>smart relay</em> DIN ditaruh di panel logam; penggunaan konektor antena eksternal atau modul berkomunikasi kabel (Ethernet/RS-485 menuju jembatan luar) memulihkan koneksi stabil tanpa membocorkan proteksi IP panel. Latihan: identifikasi tiga pelanggaran pemisahan kabel pada sebuah sketsa panel rumah.</p>
  <h4>Batas Cakupan</h4><p>Pengawatan panel PLC dan VFD industri dibahas pada rumpun Instalasi Industri.</p>
  <h4>Keterkaitan</h4><p>Mencegah gangguan EMC dan putusnya jaringan pada Bab 10 dan Bab 15. Sumber: [S1] [S8].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kabel probe suhu atau kabel LAN sejajar menempel langsung pada kabel keluaran AC 25 A di dalam satu ikatan <em>cable tie</em>.</p>
  </details>

  <details>
  <summary><h3>C. Pemakaian kontaktor eksternal pada modul rel DIN untuk beban besar</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan kapasitas penyakelaran pemanas air, pompa dorong, dan AC melalui relai daya berstandar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pengawatan aman antara <em>smart relay</em> DIN dan kontaktor modular guna mengendalikan beban berdaya tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori pemanfaatan kontaktor: AC-1 (resistif/pemanas) vs AC-3 (motor/kompresor)</li>
    <li>Pilihan kontaktor <em>silent/hum-free</em> (koil DC penyearah internal) untuk panel di dekat ruang tidur</li>
    <li>Pemilihan proteksi hulu bagi sirkuit koil kontaktor (MCB kecil atau sekring kontrol)</li>
    <li>Penggabungan sakelar selektor manual <em>Auto–Off–On</em> pada pintu panel sebagai <em>override</em> darurat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kategori AC-1 merujuk pada beban non-induktif atau sedikit induktif seperti pemanas, sedangkan AC-3 merujuk pada pengasutan dan pemutusan motor sangkar tupai saat berputar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema kendali panel: Fasa MCB kontrol → sakelar <em>Auto–Off–On</em> → kontak <em>smart relay</em> → koil kontaktor A1 (dan A2 ke N). Pastikan kontak utama kontaktor diproteksi MCB sesuai arus nominal beban dan KHA kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanas air 2.200 W (10 A) diputus otomatis berdasarkan jadwal hemat listrik melalui kontaktor AC-1 25 A yang digerakkan relai DIN pintar; penghuni tetap dapat memaksa ON lewat tuas panel bila server mati. Latihan: gambarkan skema kendali lengkap satu garis untuk pompa air 750 W dengan mode <em>Auto–Off–On</em>.</p>
  <h4>Batas Cakupan</h4><p>Analisis proteksi arus lebih termal motor (<em>thermal overload relay</em>) tingkat industri tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan solusi kontaktor yang dirumuskan di Bab 7 Subbab E. Sumber: [S1] [S11].</p>
  <h4>Kesalahan umum</h4><p>Membeli kontaktor industri murah berkoil AC yang berdengung keras di dalam panel dinding lorong kamar tidur.</p>
  </details>

  <details>
  <summary><h3>D. Pengukuran energi terintegrasi (CT clamp dan shunt) di panel</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan arus, tegangan, daya aktif, dan faktor daya secara real-time di tiap grup sirkuit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang transformator arus (<em>split-core CT</em>) secara benar arah orientasinya dan memahami perbedaan metode <em>CT</em> dibanding <em>shunt</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keamanan isolasi: <em>CT clamp</em> (non-kontak, terisolasi magnetis) vs resistor <em>shunt</em> (kontak langsung)</li>
    <li>Arti panah arah arus ($K \rightarrow L$ atau <em>Source → Load</em>) agar bacaan daya tidak bernilai negatif</li>
    <li>Kalibrasi pengukuran tegangan referensi pada modul multi-kanal</li>
    <li>Manfaat pemetaan beban <em>vampire</em> dan verifikasi kesetimbangan grup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Current Transformer</em> (CT) tipe jepit terbelah (<em>split-core</em>) melingkari satu penghantar fasa untuk menurunkannya menjadi arus proporsional kecil yang terisolasi galvanis ke modul pengukur energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang CT hanya melingkari konduktor fasa (bukan membungkus fasa dan netral bersamaan karena medan magnet akan saling meniadakan dan terbaca 0 A). Pastikan pengunci inti ferit menutup rapat tanpa celah udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan CT terbalik pada jalur suplai PLN menghasilkan daya aktif negatif (−1.200 W) di Home Assistant padahal rumah tidak memiliki panel surya. Latihan: jelaskan pembacaan arus yang muncul jika sebuah klem CT menjepit kabel NYM 3×2,5 mm² utuh.</p>
  <h4>Batas Cakupan</h4><p>Standar meteran kWh kelas fiskal utilitas (PLN) berada di luar lingkup pemantauan internal rumah ini.</p>
  <h4>Keterkaitan</h4><p>Data daya real-time dipakai untuk logika manajemen beban puncak Bab 16 dan evaluasi energi Bab 18. Sumber: [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Membuka konektor sekunder CT arus besar ketika sirkuit primer masih berbeban sehingga berisiko memicu tegangan induksi tinggi pada ujung kabel CT.</p>
  </details>

  <details>
  <summary><h3>E. Koordinasi smart relay DIN dengan MCB dan RCD eksisting</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar fungsi proteksi manusia dan kabel tidak terganggu oleh perangkat otomasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penempatan relai pintar DIN selalu berada di sisi hilir pengaman yang sesuai dan tidak menimbulkan <em>nuisance tripping</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi wajib: PLN/kWh → ELCB/RCD/MCB Utama → MCB Grup → <em>Smart Relay</em> / Kontaktor → Beban</li>
    <li>Larangan melewati (bypass) RCD saat menarik suplai catu daya modul pintar</li>
    <li>Kebutuhan RCD tipe A pada instalasi dengan banyak <em>driver</em> LED dan SMPS elektronik</li>
    <li>Pengujian tombol <em>TEST</em> RCD setelah seluruh perakitan panel selesai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penempatan <em>hilir</em> (<em>downstream</em>) memastikan bahwa jika terjadi hubung singkat atau kebocoran arus di dalam <em>smart relay</em>, gawai proteksi MCB/RCD akan memutus daya secara aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pasca-rakit: (1) pastikan tidak ada sambungan silang netral antar-grup RCD berbeda; (2) nyalakan seluruh relai pintar sekaligus; (3) tekan tombol TEST pada RCD untuk membuktikan mekanisme trip tetap bekerja normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi mengambil netral untuk <em>smart relay</em> grup lantai 2 dari busbar netral sebelum RCD lantai 2; setiap kali relai menarik arus koil, RCD langsung trip. Latihan: audit diagram panel sederhana dan tandai lokasi pemasangan <em>smart relay</em> yang benar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang dasar seleksi kurva B/C/D MCB dari Buku 10 maupun sistem pembumian dari Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar pemeriksaan wajib pada komisioning lapangan Bab 19. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyambung catu daya modul <em>smart relay</em> langsung dari terminal masukan atas MCB utama tanpa proteksi arus lebih terpisah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Smart Switch Wi-Fi: Arsitektur Daya dan Keterbatasan Instalasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menilai secara objektif kelebihan, kelemahan termal, dan batas keandalan sakelar pintar berbasis Wi-Fi 2,4 GHz dalam skala instalasi rumah tinggal.</p>

  <details>
  <summary><h3>A. Profil konsumsi daya radio Wi-Fi 2,4 GHz pada catu mini</h3></summary>
  <p><strong>Catatan:</strong> Lonjakan arus transmisi Wi-Fi dibanding Zigbee/Thread dan pengaruhnya terhadap ukuran catu daya internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara daya puncak transmisi radio Wi-Fi dengan ukuran kapasitor penyangga dan panas siaga sakelar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsumsi daya siaga tipikal 0,5–1,2 W dan pulsa arus transmisi tinggi (hingga ratusan mA di 3,3 V)</li>
    <li>Implikasi langsung pada kebutuhan kawat netral yang hampir selalu mutlak pada Wi-Fi</li>
    <li>Peningkatan panas lokal dibanding modul IEEE 802.15.4</li>
    <li>Dampak pada jumlah total daya siaga bila dipasang puluhan unit di satu rumah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Transceiver Wi-Fi (IEEE 802.11 b/g/n) memerlukan daya rata-rata dan arus puncak jauh lebih tinggi dibanding radio berdaya rendah IEEE 802.15.4 karena <em>bandwidth</em> lebar dan asosiasi terus-menerus ke <em>access point</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beban siaga agregat: $P_{\text{siaga,total}} = N \cdot P_{\text{unit}}$, lalu energi tahunan $E = P_{\text{siaga,total}} \cdot 8.760 / 1.000$ kWh. Bandingkan 25 sakelar Wi-Fi (~0,8 W) vs 25 sakelar Zigbee (~0,25 W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 25 sakelar Wi-Fi dengan siaga 0,8 W mengonsumsi 20 W kontinu (~175,2 kWh/tahun), sementara 25 sakelar Zigbee (~0,25 W) hanya mengonsumsi 6,25 W (~54,75 kWh/tahun). Latihan: hitung selisih biaya listrik tahunan kedua skenario menggunakan tarif PLN setempat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas struktur frame MAC 802.11 atau skema modulasi OFDM (bidang 08 Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding dasar sebelum masuk ke protokol Zigbee 3.0 di Bab 10. Sumber: [S8] [S13].</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar Wi-Fi pada lokasi tanpa netral sambil berharap stabilitas koneksi setara modul dengan netral.</p>
  </details>

  <details>
  <summary><h3>B. Penuaan kapasitor elektrolitik dan keandalan termal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sakelar Wi-Fi murah kerap mulai <em>disconnect</em> sendiri setelah 1–2 tahun terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan suhu kerja internal sakelar Wi-Fi dengan degradasi kapasitas kapasitor penyaring catu daya DC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Arrhenius praktis: kenaikan suhu 10 °C memangkas umur kapasitor elektrolitik hingga setengahnya</li>
    <li>Gejala awal kegagalan: <em>reboot loop</em>, LED berkedip cepat, gagal menyambung kembali pasca-mati lampu</li>
    <li>Peran ventilasi kotak tanam dan pemilihan perangkat dengan kapasitor bersuhu 105 °C</li>
    <li>Perbedaan reliabilitas desain <em>non-isolated</em> murah vs desain teruji IEC 60669-2-1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penuaan kapasitor elektrolitik meningkatkan <em>Equivalent Series Resistance</em> (ESR) dan menurunkan kapasitansi efektif sehingga tegangan 3,3 V DC anjlok setiap kali modul Wi-Fi memancarkan paket data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis masa pakai: $L_2 \approx L_1 \cdot 2^{(T_1 - T_2)/10}$, di mana $L_1$ adalah umur pengenal (mis. 2.000 jam) pada suhu rating $T_1$ (mis. 105 °C). Perhatikan bahwa komponen 85 °C menua jauh lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu internal kotak sakelar naik dari 55 °C ke 65 °C memotong separuh usia efektif kapasitor elektrolitik internal. Latihan: bandingkan masa pakai teoretis kapasitor 105 °C/2.000 jam yang bekerja terus-menerus di suhu internal 55 °C dibanding 65 °C.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kurva ESR menggunakan <em>LCR meter</em> tingkat pabrik tidak masuk cakupan instalasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan termal kotak tanam pada Bab 4 Subbab D. Sumber: [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sakelar yang terus <em>putus-nyambung</em> pasti disebabkan kualitas <em>router</em> Wi-Fi, padahal catu daya internal sakelar yang sudah melemah.</p>
  </details>

  <details>
  <summary><h3>C. Batas skala pemasangan dan titik akses rumah tangga</h3></summary>
  <p><strong>Catatan:</strong> Keterbatasan praktis ketika puluhan perangkat pintar Wi-Fi berbagi satu <em>access point</em> konsumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala kejenuhan <em>access point</em> pada skala proyek rumah tinggal dan menentukan ambang transisi ke jaringan jala (Zigbee/Thread).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan tabel klien simultan dan <em>airtime</em> pada <em>router</em> standar bawaan penyedia internet</li>
    <li>Dampak sinyal lemah di balik dinding beton tebal terhadap kenaikan daya pancar dan panas modul</li>
    <li>Keuntungan protokol kontrol lokal (ESPHome/Matter-over-WiFi) dibanding <em>polling</em> awan</li>
    <li>Ambang batas praktis instalasi: nyaman untuk 1–10 unit tersebar, mulai kurang ideal >15–20 unit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Airtime contention</em> adalah persaingan waktu kirim paket radio di saluran frekuensi 2,4 GHz yang padat; banyak perangkat Wi-Fi dengan sinyal lemah memperlambat lalu lintas seluruh jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengevaluasi lokasi pasang, ukur kekuatan sinyal 2,4 GHz di depan kotak sakelar sebelum penanaman: target minimal lebih baik dari −67 dBm untuk mencegah <em>retransmit</em> berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah dengan 35 <em>smart switch</em> Wi-Fi mengalami jeda penyalaan acak dan gagal merespons serentak ketika seluruh lampu dimatikan lewat skenario 'Selamat Malam'. Latihan: tentukan ambang jumlah perangkat dan kondisi dinding yang mendorong perpindahan dari Wi-Fi ke Zigbee.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi <em>router</em> enterprise, VLAN, <em>DHCP lease</em>, dan pengamanan WPA3 teknis dibahas di bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan teknologi pada studi kasus gabungan Bab 18. Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Memasang 30+ perangkat Wi-Fi murah sambil tetap mengandalkan satu modem standar ISP di ujung ruang belakang.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku pemulihan pasca-gangguan listrik dan badai permintaan ulang</h3></summary>
  <p><strong>Catatan:</strong> Apa yang terjadi ketika seluruh sakelar Wi-Fi kehilangan catu daya lalu hidup serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengantisipasi <em>boot storm</em> dan waktu pulih berbeda antara sakelar pintar dan titik akses Wi-Fi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan waktu <em>boot</em>: sakelar pintar (~3–10 detik) lebih cepat dari <em>router</em> Wi-Fi (~60–180 detik)</li>
    <li>Bahaya sebagian perangkat berhenti mencoba menyambung ulang setelah kegagalan berturut-turut</li>
    <li>Pengaruh <em>startup delay</em> dan tombol fisik lokal saat <em>router</em> belum siap</li>
    <li>Pentingnya UPS kecil pada perangkat pusat kendali dan titik akses utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Boot storm</em> terjadi ketika puluhan perangkat klien serentak memindai kanal, meminta autentikasi, dan mengirim status ke broker lokal/awan tepat saat <em>router</em> baru menyala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan gangguan listrik terencana: matikan MCB utama rumah 1 menit lalu nyalakan kembali; catat waktu hingga seluruh perangkat Wi-Fi kembali berstatus <em>available</em> di Home Assistant dan pastikan sakelar tetap berfungsi manual selama menunggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah mati lampu PLN, <em>router</em> butuh 2 menit untuk siap sementara 12 sakelar Wi-Fi sudah mencoba terhubung sejak detik ke-5; 2 sakelar lawas macet di status <em>offline</em> hingga direset manual. Latihan: susun daftar langkah uji pemulihan pasca-pemadaman untuk 10 perangkat Wi-Fi.</p>
  <h4>Batas Cakupan</h4><p>Algoritma <em>exponential backoff</em> protokol jaringan TCP/IP tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan prosedur pengujian pemadaman Bab 19 Subbab D. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menguji pemulihan serentak sebelum menyerahkan rumah ke pemilik.</p>
  </details>

  <details>
  <summary><h3>E. Skenario terbaik penggunaan perangkat Wi-Fi di rumah cerdas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik di mana Wi-Fi tetap menjadi pilihan paling masuk akal dan ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih aplikasi spesifik yang lebih unggul memakai Wi-Fi lokal (atau Matter-over-WiFi) dibanding Zigbee atau Thread.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Instalasi skala sangat kecil (1–4 perangkat) tanpa ingin membeli koordinator USB baru</li>
    <li>Perangkat berkebutuhan <em>bandwidth</em> lebih besar (mis. kamera interkom atau modul pemantau daya frekuensi tinggi)</li>
    <li>Ketersediaan daya netral dan sinyal 2,4 GHz sangat kuat di dekat <em>access point</em></li>
    <li>Kepatuhan <em>firmware</em> lokal terbuka atau sertifikasi Matter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi <em>fit-for-purpose</em> menempatkan perangkat Wi-Fi pada simpul yang tidak membutuhkan baterai bertahun-tahun dan membutuhkan pertukaran data langsung dengan LAN tanpa jembatan radio tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor kelayakan Wi-Fi: (jumlah unit $\le 10$?) + (tersedia netral?) + (RSSI $> -65$ dBm?) + (mendukung kontrol lokal?) → gunakan Zigbee/Thread bila mayoritas jawaban negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah modul pengukur energi panel utama di samping <em>router</em> rumah atau <em>smart plug</em> mesin cuci lokal (ESPHome/Matter-over-WiFi) merupakan aplikasi tepat bagi Wi-Fi. Latihan: pilih protokol optimal untuk lima perangkat berbeda di sebuah apartemen studio.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan teknis kamera WebRTC/Matter 1.5 diringkas dalam Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengantar transisi ke ekosistem jala Zigbee 3.0 pada Bab 10. Sumber: [S4] [S14].</p>
  <h4>Kesalahan umum</h4><p>Menolak seluruh perangkat Wi-Fi secara dogmatis bahkan untuk satu perangkat daya listrik di samping <em>router</em> utama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Zigbee 3.0 untuk Otomasi Lampu dan Sakelar Rumah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas spesifikasi fisik, peran simpul jaringan jala, pengelolaan kanal terhadap Wi-Fi, <em>Zigbee Cluster Library</em>, serta <em>direct binding</em> untuk kendali pencahayaan berlatensi rendah.</p>

  <details>
  <summary><h3>A. Spesifikasi IEEE 802.15.4 pita 2,4 GHz dan frame pendek</h3></summary>
  <p><strong>Catatan:</strong> Landasan fisik laju data 250 kbit/s, 16 kanal, dan efisiensi baterai bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan parameter fisik radio Zigbee 3.0 dan alasan mengapa arsitektur frame pendek cocok bagi sakelar dan sensor rumah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita global 2,4 GHz dengan 16 kanal (nomor 11 hingga 26) dan laju 250 kbit/s</li>
    <li>Ukuran frame maksimum 127 byte termasuk <em>header</em> untuk meminimalkan waktu transmisi</li>
    <li>Enkripsi jaringan AES-128 bawaan pada lapisan jaringan/MAC</li>
    <li>Jangkauan tipikal dalam ruangan 10–50 m per lompatan (<em>hop</em>) tergantung dinding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Zigbee 3.0 berjalan di atas lapisan fisik dan MAC standar IEEE 802.15.4 dengan teknik <em>Direct Sequence Spread Spectrum</em> (DSSS) serta mekanisme hindar-tubrukan dan pengakuan pengiriman paket (<em>acknowledgment</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan keterbatasan ukuran paket: karena muatan bersih frame kecil (~127 byte termasuk header), Zigbee hanya dirancang untuk perintah status ringkas (ON/OFF, suhu, daya, gerak), bukan gambar, audio, atau aliran video.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sensor pintu mengirim status 'buka' dalam hitungan milidetik menggunakan frame mungil, sehingga baterai koin CR2032 dapat bertahan hingga 2 tahun atau lebih. Latihan: bandingkan laju data 250 kbit/s Zigbee dengan kebutuhan data satu perintah 'lampu nyala' serta implikasinya terhadap daya baterai.</p>
  <h4>Batas Cakupan</h4><p>Band sub-GHz (800/900 MHz pada Zigbee Pro 2023) disebut sekilas tanpa menguraikan regulasi spektrum per negara.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman perbandingan Zigbee terhadap Thread/Matter pada Bab 11 dan Bab 12. Sumber: [S8].</p>
  <h4>Kesalahan umum</h4><p>Menganggap jangkauan 50 m di ruang terbuka tetap berlaku menembus dua lantai dak beton bertulang tanpa penguat <em>router</em>.</p>
  </details>

  <details>
  <summary><h3>B. Peran Coordinator (ZC), Router (ZR), dan End Device (ZED)</h3></summary>
  <p><strong>Catatan:</strong> Struktur hierarki tiga jenis perangkat dalam satu jaringan jala Zigbee yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan perangkat rumah cerdas ke dalam peran ZC, ZR, atau ZED serta mencegah titik mati komunikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Zigbee Coordinator</em> (ZC): tepat satu per jaringan, membentuk kanal dan bertindak sebagai <em>Trust Center</em></li>
    <li><em>Zigbee Router</em> (ZR): umumnya berdaya listrik AC kontinu, meneruskan paket dan melayani perangkat baterai</li>
    <li><em>Zigbee End Device</em> (ZED): biasanya bertenaga baterai (<em>sleepy end device</em>), tidak meneruskan sinyal</li>
    <li>Catatan kritis: tidak semua perangkat listrik AC otomatis menjadi <em>router</em> (wajib cek <em>datasheet</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Trust Center</em> adalah fungsi terpusat di dalam koordinator yang menyimpan kunci jaringan serta mengesahkan penggabungan perangkat baru. <em>Sleepy end device</em> mematikan radio hampir sepanjang waktu dan hanya bangun berkala untuk bertanya (<em>poll</em>) ke <em>router</em> induknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencanakan rasio minimal 1 <em>router</em> andal per 3–5 <em>end device</em> baterai di tiap zona/lantai, dan pastikan ada lebih dari satu <em>router</em> dalam jangkauan area agar fitur pemulihan mandiri (<em>self-healing</em>) berjalan saat satu <em>router</em> padam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu lantai berisi 8 sensor pintu/PIR baterai dan hanya 1 <em>smart plug</em> yang ternyata dimatikan manual oleh penghuni akan memutuskan seluruh sensor tersebut. Latihan: petakan peran ZC/ZR/ZED untuk daftar 14 perangkat rumah tinggal dua lantai.</p>
  <h4>Batas Cakupan</h4><p>Implementasi simulator jaringan ns-2 atau OMNeT++ tidak masuk cakupan instalasi praktis.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan langsung bagi pemakaian sakelar <em>no-neutral</em> (ZED) pada Bab 5 Subbab E. Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Mematikan <em>smart bulb</em> Zigbee yang berfungsi sebagai <em>router</em> menggunakan sakelar dinding mekanis sehingga memutus jalur sinyal sensor di ruangan sebelah.</p>
  </details>

  <details>
  <summary><h3>C. Koeksistensi kanal Zigbee 11–26 terhadap Wi-Fi 2,4 GHz</h3></summary>
  <p><strong>Catatan:</strong> Penataan frekuensi agar paket kontrol sakelar tidak terganggu trafik Wi-Fi rumah tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kanal Zigbee non-tumpang tindih terhadap kanal Wi-Fi 1, 6, dan 11 di lokasi pemasangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan lebar kanal: Wi-Fi selebar ~20 MHz sedangkan Zigbee selebar ~2 MHz</li>
    <li>Pemetaan kanal aman klasik: kanal Zigbee 15, 20, dan 25 (serta 26 di area yang mendukung)</li>
    <li>Interferensi berat dari port USB 3.0 pada komputer/server terhadap <em>dongle</em> koordinator</li>
    <li>Pemakaian kabel ekstensi USB 2.0 sepanjang 0,5–1,5 m untuk menjauhkan <em>stick</em> koordinator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Karena Zigbee dan Wi-Fi berbagi pita ISM 2,4 GHz, pemilihan kanal yang berada di sela-sela pita utama Wi-Fi mencegah peningkatan <em>retry</em>, penurunan <em>Link Quality Indicator</em> (LQI), dan jeda penyalaan lampu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penataan: (1) kunci Wi-Fi 2,4 GHz rumah hanya pada kanal tetap (mis. 1 dan 6, lebar 20 MHz); (2) tempatkan jaringan Zigbee di kanal 25 (atau 20); (3) jauhkan <em>dongle</em> USB Zigbee minimal 1 m dari SSD/USB 3.0 dan antena <em>router</em> Wi-Fi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan Zigbee dari kanal bawaan 11 (tumpang tindih penuh dengan Wi-Fi kanal 1) ke kanal 25 menurunkan kejadian lampu lambat merespons di malam hari. Latihan: pilih kanal Zigbee optimal jika <em>router</em> rumah memakai kanal Wi-Fi 1 dan tetangga dominan di kanal 6.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran spektrum menggunakan penganalisis spektrum RF profesional tidak disyaratkan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pengaturan antarmuka koordinator di Home Assistant (Bab 15). Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menancapkan <em>dongle</em> USB Zigbee langsung ke port USB 3.0 Raspberry Pi atau mini PC sehingga terendam derau pita lebar 2,4 GHz.</p>
  </details>

  <details>
  <summary><h3>D. Zigbee Cluster Library (ZCL), grup, dan kompatibilitas merek</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua perangkat Zigbee 3.0 tetap bisa gagal saling membaca atribut bila <em>cluster</em> berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan <em>cluster</em> standar ZCL dan <em>Zigbee Groups</em> guna menyatukan kendali banyak lampu tanpa membebani radio.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>cluster</em> dan <em>attribute</em> standar (On/Off, Level Control, Temperature, Metering)</li>
    <li>Alasan perangkat dengan <em>manufacturer-specific cluster</em> butuh <em>converter/quirk</em> khusus di Home Assistant</li>
    <li>Perbedaan <em>Zigbee Group</em> (satu perintah siaran) dibanding grup perangkat lunak (banyak perintah berurutan)</li>
    <li>Pencegahan efek 'popcorn' saat menyalakan 6 <em>downlight</em> sekaligus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Zigbee Cluster Library</em> (ZCL) adalah kamus standar pesan lapisan aplikasi yang menentukan format perintah dan atribut agar perangkat dari vendor berbeda dapat saling memahami.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyalakan sekelompok lampu serentak: buat satu grup di lapisan Zigbee (ZHA/Zigbee2MQTT) berisi perangkat sejenis (semua lampu), lalu panggil entitas grup tunggal itu di automasi agar perintah dikirim melalui satu pesan <em>multicast</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: enam <em>downlight</em> plafon ruang tamu yang digrupkan secara perangkat lunak menyala bergiliran seperti jagung meletus (<em>popcorn effect</em>); setelah digabung ke satu <em>Zigbee Group</em>, keenamnya menyala serempak. Latihan: jelaskan perbedaan pesan radio antara mengirim 6 perintah terpisah vs 1 perintah <em>Zigbee Group</em>.</p>
  <h4>Batas Cakupan</h4><p>Penulisan kode JavaScript <em>external converter</em> Zigbee2MQTT mendalam berada di luar lingkup instalasi listrik ini.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada konfigurasi ZHA/Zigbee2MQTT di Bab 15. Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Mencampur lampu, kipas, dan stopkontak di dalam satu <em>Zigbee Group</em> yang sama sehingga perintah peredupan memengaruhi perangkat non-lampu.</p>
  </details>

  <details>
  <summary><h3>E. Zigbee direct binding antara sakelar dan lampu</h3></summary>
  <p><strong>Catatan:</strong> Menjamin sakelar dinding tetap dapat menyalakan lampu meski server Home Assistant mati total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang dan menguji ikatan langsung (<em>binding</em>) antar-perangkat Zigbee untuk keandalan tingkat instalasi tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme komunikasi <em>peer-to-peer</em> langsung dari <em>cluster</em> keluaran sakelar ke masukan lampu</li>
    <li>Keunggulan latensi sangat rendah dan ketahanan terhadap gangguan komputer server</li>
    <li>Syarat kompatibilitas: dukungan <em>endpoint</em> dan <em>cluster</em> yang sama (mis. On/Off atau Level)</li>
    <li>Keterbatasan <em>binding</em> pada skenario logika rumit (mis. syarat waktu dan cuaca)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Direct binding</em> adalah konfigurasi tabel tautan di dalam perangkat pengirim yang mengarahkannya mengirim perintah ZCL langsung ke alamat perangkat penerima atau ID grup tanpa menunggu instruksi balik dari koordinator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah <em>binding</em> di ZHA/Zigbee2MQTT: (1) pastikan kedua perangkat sudah bergabung ke jaringan yang sama; (2) petakan <em>cluster</em> On/Off dari <em>remote/switch</em> ke <em>light/group</em>; (3) uji coba dengan mematikan layanan Home Assistant sementara untuk memverifikasi lampu tetap menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol nirkabel di kepala ranjang di-<em>bind</em> ke grup lampu kamar tidur; saat server Home Assistant sedang diperbarui (<em>reboot</em>), lampu tetap dapat dimatikan seketika dari tombol ranjang. Latihan: tentukan pasangan perangkat mana di rumah yang wajib diberi <em>direct binding</em>.</p>
  <h4>Batas Cakupan</h4><p>Batas jumlah entri tabel <em>binding</em> spesifik per cipset harus dirujuk ke <em>datasheet</em> pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pilar utama <em>failsafe manual</em> dalam arsitektur otomasi Bab 16. Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Mengira semua tombol Zigbee otomatis bekerja langsung ke lampu tanpa server padahal <em>binding</em> belum pernah diprogram ke memori perangkat.</p>
  </details>

  <details>
  <summary><h3>F. Pembaruan firmware OTA (Over-the-Air) dan manajemen backup</h3></summary>
  <p><strong>Catatan:</strong> Praktik aman memperbarui perangkat lunak sakelar terpasang tanpa memutus keandalan jala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur pembaruan <em>firmware</em> OTA bertahap dan pencadangan data jaringan koordinator Zigbee.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik pembaruan OTA lambat di pita 250 kbit/s (bisa 10–40 menit per perangkat baterai)</li>
    <li>Risiko memperbarui semua <em>router</em> sekaligus saat trafik puncak</li>
    <li>Kewajiban pencadangan (<em>backup</em>) <em>Extended PAN ID</em>, <em>Network Key</em>, dan tabel <em>trust center</em></li>
    <li>Prosedur pemulihan tanpa perlu melakukan <em>re-pairing</em> puluhan sakelar tertanam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Over-the-Air</em> (OTA) <em>firmware update</em> adalah pengiriman berkas pembaruan perangkat lunak melalui radio Zigbee untuk menambal <em>bug</em> atau celah keamanan. <em>Network key</em> dan tabel koordinator memungkinkan perangkat mengenali adaptor pengganti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal pembaruan aman: (1) buat <em>backup</em> koordinator sebelum mulai; (2) perbarui satu perangkat per waktu (<em>batch = 1</em>) dimulai dari <em>router</em> terdekat; (3) uji fungsi relai dan <em>reporting</em> daya selama 24 jam sebelum melanjutkan ke unit lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaruan <em>firmware</em> sakelar <em>router</em> yang dilakukan bersamaan dengan 10 unit lain dapat memacetkan jaringan dan membuat sensor baterai keluar dari jala sementara. Latihan: tuliskan daftar 4 parameter kunci yang wajib tersimpan di berkas cadangan koordinator Zigbee.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan berkas citra <em>firmware</em> kustom (<em>flashing</em> JTAG) tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan manajemen pemeliharaan jangka panjang pada Bab 20 dan backup Home Assistant Bab 15. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Mengganti <em>stick</em> koordinator USB yang rusak tanpa memiliki cadangan <em>network key</em> sehingga terpaksa membongkar/mereset ulang seluruh sakelar di dinding.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Standar Matter dan Interoperabilitas Lintas Ekosistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas arsitektur aplikasi Matter (Connectivity Standards Alliance), evolusi versi 1.4 hingga 1.6.1, <em>Multi-Admin</em>, mekanisme <em>commissioning</em>, serta jembatan perangkat lama.</p>

  <details>
  <summary><h3>A. Evolusi spesifikasi Matter 1.4, 1.5, hingga 1.6.1</h3></summary>
  <p><strong>Catatan:</strong> Peta pembaruan fitur penting CSA yang relevan bagi instalasi listrik dan energi rumah tinggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perkembangan tipe perangkat dan infrastruktur Matter lintas rilis spesifikasi guna merencanakan pengadaan yang akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matter 1.4 (Nov 2024): <em>Enhanced Multi-Admin</em>, HRAP (<em>Home Routers &amp; Access Points</em>), perangkat energi (surya, baterai, pemanas air)</li>
    <li>Matter 1.5 (Nov 2025): kamera (WebRTC), <em>unified closures</em> (tirai/gerbang), sensor tanah, tarif energi, transport TCP</li>
    <li>Matter 1.6.1: <em>NFC-based commissioning</em> dua arah tanpa daya penuh, <em>Joint Fabric</em>, pembaruan CRL terpartisi</li>
    <li>Pentingnya memverifikasi dukungan versi <em>cluster</em> pada <em>controller</em> sebelum membeli perangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matter adalah standar lapisan aplikasi IPv6 lintas vendor yang dikembangkan Connectivity Standards Alliance (CSA) di atas Wi-Fi, Ethernet, dan Thread.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pengadaan perangkat Matter: cocokkan label versi spesifikasi perangkat dengan daftar fitur yang sudah didukung versi <em>Matter Server</em> Home Assistant atau ekosistem lain di rumah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: modul penutup tirai bermotor berbasis Matter 1.5 memanfaatkan model <em>cluster</em> modular baru yang lebih seragam dibanding produk generasi 1.2. Latihan: petakan tiga perangkat energi rumah yang kini tercakup sejak Matter 1.4.</p>
  <h4>Batas Cakupan</h4><p>Detail format biner paket TLV protokol transportasi internal tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke peran Thread 1.4 sebagai lapisan jala berdaya rendah di Bab 12. Sumber: [S4] [S14].</p>
  <h4>Kesalahan umum</h4><p>Mengira logo Matter otomatis menjamin seluruh fitur khusus merek (mis. statistik daya per jam atau mode kalibrasi) langsung muncul di semua aplikasi.</p>
  </details>

  <details>
  <summary><h3>B. Model perangkat, endpoint, dan application clusters</h3></summary>
  <p><strong>Catatan:</strong> Struktur abstraksi Matter yang menyatukan fungsi sakelar, lampu, sensor, dan pengukur daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca struktur <em>node</em>, <em>endpoint</em>, dan <em>cluster</em> pada perangkat Matter guna melakukan diagnosis saat kontrol gagal merespons.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>Node</em> (perangkat fisik), <em>Endpoint</em> (fungsi independen, mis. sakelar 2-gang = 2 endpoint)</li>
    <li><em>Application Clusters</em>: On/Off, Level Control, Color Control, Electrical Power Measurement</li>
    <li><em>Descriptor Cluster</em> untuk pelaporan kapabilitas otomatis kepada <em>controller</em></li>
    <li>Perbedaan tipe perangkat <em>On/Off Plug-in Unit</em> vs <em>Dimmable Light</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Device Type</em> Matter mendefinisikan kumpulan wajib dan opsional <em>cluster</em> pada suatu <em>endpoint</em> agar setiap pengendali yang patuh dapat menampilkan antarmuka yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengaudit modul relai 2-kanal Matter: verifikasi munculnya Endpoint 1 dan Endpoint 2 terpisah di Home Assistant serta pastikan setiap atribut daya memiliki satuan yang benar (mW/W, mA/A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar 2-gang Matter diekspos sebagai satu <em>Node</em> dengan <em>Endpoint 0</em> (administrasi) plus <em>Endpoint 1</em> dan <em>2</em> (masing-masing membawa <em>cluster</em> On/Off). Latihan: rancang daftar <em>endpoint</em> untuk stopkontak pintar dengan pengukur daya terpadu.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan <em>firmware</em> SDK Matter (<em>connectedhomeip</em>) berada di luar lingkup instalasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemetaan entitas pada Home Assistant Bab 15. Sumber: [S4].</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kedua kanal sakelar multi-gang dalam satu skrip tanpa membedakan nomor <em>endpoint</em> sehingga salah memadamkan lampu.</p>
  </details>

  <details>
  <summary><h3>C. Multi-Admin dan Enhanced Multi-Admin lintas platform</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan satu sakelar Matter dari beberapa ekosistem sekaligus tanpa <em>cloud-linking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi berbagi akses <em>fabric</em> antar-pengendali (mis. Home Assistant dan Apple Home/Google Home) secara terkontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>Fabric</em> independen pada setiap ekosistem pengendali</li>
    <li><em>Multi-Admin</em> standar: membuka <em>commissioning window</em> sementara (kode 11 digit baru)</li>
    <li><em>Enhanced Multi-Admin</em> (Matter 1.4): persetujuan pengguna tunggal untuk sinkronisasi lintas ekosistem</li>
    <li>Implikasi keamanan: setiap <em>fabric</em> memiliki kunci operasional dan daftar akses terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Multi-Admin</em> memungkinkan satu perangkat Matter terhubung secara paralel ke lebih dari satu ekosistem (<em>fabric</em>) menggunakan komunikasi lokal terenkripsi tanpa melalui akun awan vendor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur berbagi: (1) lakukan <em>commissioning</em> awal ke Home Assistant; (2) aktifkan <em>Share device</em> untuk membuka jendela pairing sementara; (3) pindai kode baru dari platform kedua; (4) verifikasi status lampu tersinkronisasi dua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar teras dikendalikan secara otomatis oleh Home Assistant (jadwal lokal), namun tetap dapat dikontrol manual melalui aplikasi suara keluarga via <em>Multi-Admin</em>. Latihan: jelaskan perbedaan antara <em>Multi-Admin</em> Matter dan <em>Thread Credential Sharing</em>.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan antarmuka akun khusus masing-masing raksasa teknologi konsumen tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan penggabungan jaringan radio Thread di Bab 12. Sumber: [S4] [S14].</p>
  <h4>Kesalahan umum</h4><p>Mereset perangkat ke setelan pabrik (<em>factory reset</em>) saat ingin menambahkan ke aplikasi kedua sehingga memutuskan kendali di ekosistem pertama.</p>
  </details>

  <details>
  <summary><h3>D. Mekanisme commissioning via QR code, BLE, dan NFC</h3></summary>
  <p><strong>Catatan:</strong> Alur pendaftaran perangkat Matter baru dari membuka kemasan hingga beroperasi di jaringan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan <em>commissioning</em> perangkat Matter dengan andal serta mendiagnosis kegagalan umum selama <em>handshake</em> awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kode QR/numerik 11 digit yang memuat <em>discriminator</em> dan <em>setup passcode</em></li>
    <li>Peran Bluetooth Low Energy (BLE) pada ponsel untuk menyerahkan kredensial Wi-Fi/Thread</li>
    <li>Inovasi Matter 1.4.1/1.6: tag NFC untuk <em>onboarding</em> dan <em>NFC commissioning</em> dua arah sebelum perangkat dialiri daya penuh</li>
    <li>Pentingnya konektivitas IPv6/mDNS pada jaringan LAN yang sama saat proses berlangsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Commissioning</em> adalah proses kriptografis awal untuk membuktikan keaslian perangkat (<em>attestation</em>), memasang sertifikat operasional, dan menyerahkan kredensial jaringan Wi-Fi atau Thread.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemecahan masalah saat <em>commissioning</em> gagal: (1) pastikan Bluetooth ponsel aktif; (2) verifikasi ponsel dan <em>controller</em> berada di subnet LAN/Wi-Fi yang sama dengan mDNS/IPv6 aktif; (3) catat kode QR cadangan di buku <em>as-built</em> sebelum sakelar ditanam ke dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi menempelkan stiker salinan kode QR Matter setiap <em>in-wall switch</em> ke lembar denah panel sehingga <em>commissioning</em> ulang di masa depan tidak memerlukan pembongkaran bingkai sakelar. Latihan: sebutkan empat langkah wajib sebelum memindai QR perangkat Matter over Thread.</p>
  <h4>Batas Cakupan</h4><p>Detail kriptografi PASE/CASE pada lapisan sesi diuraikan ringkas pada konteks keamanan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke verifikasi sertifikat PKI (DAC/PAI/PAA) pada Bab 17 Subbab B. Sumber: [S4] [S5] [S14].</p>
  <h4>Kesalahan umum</h4><p>Membuang kartu/manual yang memuat kode QR Matter sesaat setelah sakelar terpasang di dinding.</p>
  </details>

  <details>
  <summary><h3>E. Peran Matter Bridge untuk menyelamatkan aset Zigbee eksisting</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan instalasi Zigbee yang sudah stabil ke ekosistem Matter tanpa mengganti perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan memakai <em>Matter Bridge</em> dibandingkan migrasi penuh ke perangkat <em>native</em> Matter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara kerja <em>bridge</em>: menerjemahkan perintah Matter IPv6 ke perintah ZCL Zigbee secara lokal</li>
    <li>Contoh jembatan: <em>hub</em> pabrikan atau add-on jembatan lokal untuk perangkat Zigbee2MQTT</li>
    <li>Kelebihan mempertahankan sensor baterai dan relai Zigbee yang sudah terbukti stabil</li>
    <li>Keterbatasan: tidak semua atribut vendor-spesifik Zigbee lolos translasi ke Matter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Matter Bridge</em> adalah perangkat perantara yang mengekspos perangkat non-Matter (seperti Zigbee atau Z-Wave) ke dalam <em>fabric</em> Matter sebagai <em>bridged nodes</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi migrasi bertahap: biarkan jaringan Zigbee eksisting tetap bekerja untuk sakelar dinding terpasang; gunakan <em>bridge</em> hanya untuk mengekspos kontrol dasar (ON/OFF, <em>dimmer</em>) ke ekosistem suara lain yang mensyaratkan Matter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah dengan 20 sakelar Zigbee di bawah Home Assistant mengekspos hanya 8 grup lampu utama melalui <em>bridge</em> ke pengendali pihak ketiga tanpa menyentuh kabel dinding. Latihan: identifikasi dua kelebihan dan dua keterbatasan penggunaan <em>Matter Bridge</em>.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi bridge tingkat kode Node.js/Python berada di luar cakupan instalasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi evolusi ekosistem pada Bab 20 Subbab C. Sumber: [S4] [S9].</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh sakelar Zigbee yang masih berfungsi baik hanya demi mengikuti tren label Matter pada kemasan.</p>
  </details>

  <details>
  <summary><h3>F. Batas kompatibilitas cluster dan kematangan firmware vendor</h3></summary>
  <p><strong>Catatan:</strong> Sikap teknis realistis terhadap produk Matter generasi awal di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesiapan operasional perangkat Matter sebelum diadopsi secara massal pada proyek rumah tinggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fitur wajib vs fitur opsional pada spesifikasi CSA</li>
    <li>Gejala umum <em>firmware</em> dini: laporan energi tidak stabil atau <em>timeout</em> pasca-pembaruan <em>router</em></li>
    <li>Kewajiban uji sampel 1 unit selama 2 minggu sebelum pembelian puluhan unit</li>
    <li>Pengecekan ketersediaan pembaruan <em>firmware</em> melalui <em>Distributed Compliance Ledger</em> (DCL)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Distributed Compliance Ledger</em> (DCL) adalah basis data terdesentralisasi CSA yang menyimpan sertifikasi, data model perangkat, serta tautan pembaruan <em>firmware</em> OTA Matter resmi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penerimaan produk baru: (1) sambungkan 1 sampel ke Home Assistant; (2) lakukan 50 siklus ON/OFF dan 1 kali uji cabut daya; (3) periksa log kesalahan <em>commissioning</em> dan stabilitas selama minimal 7–14 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar Matter generasi awal tertentu sempat kehilangan pelaporan status manual pada beberapa versi pengendali sebelum <em>patch firmware</em> dirilis melalui DCL. Latihan: buat kriteria lolos uji 4 poin untuk sampel <em>smart plug</em> Matter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit bisnis kepatuhan sertifikasi laboratorium CSA bagi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman kendali mutu pengadaan pada Bab 18. Sumber: [S4] [S5].</p>
  <h4>Kesalahan umum</h4><p>Membeli 30 unit sakelar Matter dari merek baru yang belum pernah diuji secara lokal di lingkungan instalasi sebenarnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Thread 1.4 dan Peran Border Router pada Instalasi Rumah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan lapisan jaringan jala berdaya rendah Thread 1.4 berbasis IPv6/6LoWPAN yang menopang perangkat <em>Matter over Thread</em> tanpa bergantung pada satu <em>hub</em> tunggal.</p>

  <details>
  <summary><h3>A. Arsitektur jala Thread berbasis IPv6/6LoWPAN</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan mendasar antara alamat IP langsung pada Thread dan translasi jembatan pada Zigbee.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan arsitektur IPv6 <em>mesh</em> pada Thread serta peran <em>Thread Leader</em>, <em>Router</em>, dan <em>Sleepy End Device</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapisan radio IEEE 802.15.4 2,4 GHz sama seperti Zigbee, namun membawa paket IPv6 (6LoWPAN)</li>
    <li>Peran dinamis: bila <em>Leader/Router</em> padam, perangkat lain mempromosikan diri secara otomatis</li>
    <li>Ketiadaan <em>single point of failure</em> pada lapisan <em>routing</em> dibanding <em>Coordinator</em> tunggal Zigbee</li>
    <li>Efisiensi daya baterai yang setara Zigbee untuk sensor dan tombol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Thread adalah protokol jaringan jala nirkabel berdaya rendah berbasis IP terbuka yang dirancang untuk komunikasi andal antar-perangkat rumah tangga; <em>Matter</em> sering berjalan di atas lapisan Thread ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat fisik di lokasi proyek: (1) cek apakah sudah ada <em>mains-powered Thread Router</em> di tiap lantai; (2) perhatikan bahwa perangkat Thread dan Zigbee sama-sama memakai 2,4 GHz sehingga tetap butuh penataan kanal terhadap Wi-Fi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika satu <em>smart plug</em> Thread yang menjadi perantara dicabut, jaringan otomatis memilih jalur <em>router</em> terdekat lain tanpa kehilangan status <em>commissioning</em> IPv6 perangkat. Latihan: sebutkan dua persamaan dan dua perbedaan arsitektur antara Zigbee 3.0 dan Thread.</p>
  <h4>Batas Cakupan</h4><p>Detail format kompresi <em>header</em> RFC 6282 (6LoWPAN) berada di luar lingkup kelistrikan ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap langsung terhadap pemahaman Matter di Bab 11. Sumber: [S6].</p>
  <h4>Kesalahan umum</h4><p>Mengira perangkat berlogo 'Thread' otomatis dapat dikendalikan lewat Matter tanpa memeriksa dukungan Matter-over-Thread di spesifikasinya.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi Thread Border Router (TBR) vs pengendali Matter</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perangkat penghubung paket radio dengan perangkat otak logika otomasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran fisik TBR dalam arsitektur rumah tangga serta menyediakan redundansi minimal dua TBR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>TBR meneruskan paket IPv6 antara jala IEEE 802.15.4 dan jaringan LAN/Wi-Fi/Ethernet rumah</li>
    <li>TBR tidak menafsirkan perintah logika Matter — peran itu milik <em>Matter Controller</em> (seperti Home Assistant)</li>
    <li>Fitur NAT64 dan DNS64 pada Thread 1.4 untuk akses layanan IPv4 bila diperlukan</li>
    <li>Contoh TBR umum: Home Assistant dengan <em>dongle</em> OTBR, Apple TV/HomePod, hub modern, dan HRAP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Thread Border Router</em> (TBR) adalah jembatan lapis jaringan yang menghubungkan jaringan jala Thread berdaya rendah ke infrastruktur IP lokal (Wi-Fi/Ethernet).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tata letak redundansi: tempatkan minimal dua TBR yang berada pada <strong>satu</strong> jaringan Thread yang sama di sisi berbeda rumah (mis. lantai 1 dan lantai 2) sehingga apabila satu TBR mati atau di-<em>reboot</em>, perangkat <em>Matter over Thread</em> tetap terjangkau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>stick</em> USB OpenThread Border Router di ruang kerja dihubungkan kabel ekstensi USB 2.0 dan bekerja bersama satu TBR di ruang keluarga dalam jaringan kredensial yang sama. Latihan: gambar skema jalur data dari sensor kontak Thread ke Home Assistant melewati TBR.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi <em>firewall</em> perutean IPv6 lanjut antar-VLAN masuk ranah bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada konfigurasi integrasi <em>Matter Server</em> di Bab 15. Sumber: [S6] [S14].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua <em>router</em> Wi-Fi rumah otomatis bertindak sebagai Thread Border Router padahal tidak memiliki radio IEEE 802.15.4.</p>
  </details>

  <details>
  <summary><h3>C. Thread Credentials Sharing (ePSKc) dan pencegahan fragmentasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi masalah klasik terbentuknya dua atau lebih jaringan Thread yang saling terpisah di satu rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur berbagi kredensial Thread 1.4 agar seluruh TBR bergabung ke satu jaringan jala terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah fragmentasi: 2 TBR beda ekosistem tanpa sinkronisasi membuat sensor baterai terisolasi di jala sendiri</li>
    <li>Dampak fragmentasi: latensi tinggi, boros baterai, dan status <em>unavailable</em> berulang</li>
    <li>Mekanisme ePSKc (<em>Thread Credentials Sharing</em>) melalui kode QR atau kode 9 digit sekali pakai</li>
    <li>Tanda aktifnya dukungan lewat iklan DNS-SD (mDNS) dari TBR 1.4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Thread Credentials Sharing</em> (standar Thread 1.4) adalah prosedur terstandarisasi berbasis autentikasi pengguna dan kode sandi sementara (ePSKc) untuk membagikan parameter jaringan Thread secara aman ke TBR lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan penyatuan jaringan: (1) buka panel Thread di Home Assistant; (2) periksa apakah muncul lebih dari satu nama jaringan (<em>fragmentation</em>); (3) pilih satu platform jangkar utama; (4) bagikan kredensial dari TBR jangkar ke TBR kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum disatukan, 4 sensor kamar atas tersambung ke TBR lantai bawah menembus beton dan cepat kehabisan baterai; setelah disatukan ke satu kredensial jaringan, sensor langsung terhubung ke <em>router</em> lantai atas terdekat. Latihan: bedakan kode <em>Matter pairing</em> dari kode sandi sementara Thread 1.4.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan implementasi antarmuka antar-vendor (mis. ekosistem yang hanya mendukung berbagi satu arah) wajib dicek menurut rilis <em>firmware</em> terkini.</p>
  <h4>Keterkaitan</h4><p>Mencegah gejala perangkat <em>offline</em> yang diulas dalam pemecahan masalah Bab 19. Sumber: [S6].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan <em>Matter Multi-Admin</em> otomatis menyatukan jaringan radio Thread antar-merek hub.</p>
  </details>

  <details>
  <summary><h3>D. Thread-over-Infrastructure dan penempatan fisik di rumah bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan Ethernet/Wi-Fi rumah sebagai tulang punggung penghubung antar-segmen Thread.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penempatan fisik TBR dan <em>Thread Router</em> guna menjamin liputan stabil pada rumah beton bertulang dua atau tiga lantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>Thread-over-Infrastructure Links</em> pada Thread 1.4 memakai Ethernet/Wi-Fi sebagai tautan berkecepatan tinggi</li>
    <li>Efektivitas penempatan TBR berkabel Ethernet di tiap lantai dibanding mengandalkan lompatan radio menembus dak beton</li>
    <li>Jarak penempatan dari panel logam, lemari es, dan oven <em>microwave</em></li>
    <li>Evaluasi kualitas jala dari metrik stabilitas komunikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Thread-over-Infrastructure</em> memungkinkan TBR saling terhubung memanfaatkan jaringan IP eksisting rumah untuk memperluas jangkauan dan ketahanan jala Thread tanpa harus menambah <em>repeater</em> radio berlebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema rumah 2 lantai beton: pasang 1 TBR berkabel LAN di ruang tengah lantai 1 dan 1 TBR berkabel LAN di lorong lantai 2, ditambah <em>smart plug</em> atau sakelar Thread bernetal di sudut ruangan jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah dua lantai dengan dak cor tebal mengalami putus koneksi bila hanya memakai 1 TBR di lantai 1; penambahan TBR kedua di lantai 2 via jalur LAN menyelesaikan masalah instan. Latihan: tentukan posisi optimal TBR dan 4 simpul <em>router</em> pada denah rumah 2 lantai 120 m².</p>
  <h4>Batas Cakupan</h4><p>Perhitungan <em>link budget</em> gelombang RF elektromagnetik tingkat antena tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk desain hibrida Bab 18. Sumber: [S6].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan satu-satunya TBR di dalam lemari panel listrik besi atau di samping mesin cuci lantai bawah.</p>
  </details>

  <details>
  <summary><h3>E. Strategi migrasi koeksistensi Zigbee dan Thread di satu rumah</h3></summary>
  <p><strong>Catatan:</strong> Mengelola dua jaringan radio IEEE 802.15.4 sekaligus tanpa saling menjatuhkan performa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan kanal, daya pancar, dan pembagian perangkat bila sebuah rumah menjalankan Zigbee 3.0 dan Thread bersamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan kanal terpisah di pita 2,4 GHz (mis. Zigbee kanal 15, Thread kanal 25, Wi-Fi kanal 1 &amp; 6)</li>
    <li>Larangan memakai <em>dongle</em> <em>multiprotocol</em> eksperimental tunggal yang tidak stabil untuk produksi rumah</li>
    <li>Rekomendasi dua adaptor radio USB terpisah (satu Zigbee, satu Thread) dengan kabel ekstensi masing-masing</li>
    <li>Kriteria pemilihan: pertahankan Zigbee yang matang, tambah Thread bertahap untuk perangkat Matter baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Radio coexistence</em> menuntut pemisahan frekuensi kanal dan jarak fisik minimal antar-antena 2,4 GHz guna menghindari saturasi penerima (<em>front-end desensitization</em>) saat salah satu radio sedang memancarkan sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta kanal rekomendasi: Wi-Fi AP1 → kanal 1 (20 MHz), Wi-Fi AP2 → kanal 6 (20 MHz), Zigbee → kanal 15, Thread → kanal 25; pisahkan kedua <em>dongle</em> USB minimal 30–50 cm satu sama lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengguna yang memasang dua radio 802.15.4 terpisah pada kanal 15 dan 25 memperoleh stabilitas tinggi dibanding mode <em>multiprotocol</em> satu <em>chip</em> yang kerap melambat saat trafik padat. Latihan: susun tabel alokasi kanal untuk rumah dengan 1 AP Wi-Fi di kanal 11.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman <em>firmware</em> OpenThread RCP/NCP tingkat pengembang tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 (Zigbee) dan Bab 15 (Home Assistant). Sumber: [S6] [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Zigbee dan Thread tepat pada kanal 2,4 GHz yang sama di atas dua <em>stick</em> yang menempel bersebelahan di port USB.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Sensor Gerak Inframerah Pasif (PIR) untuk Kendali Penerangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan fisika deteksi inframerah pasif, geometri lensa Fresnel, pemilihan posisi pemasangan, dan penentuan <em>off-delay</em> agar lampu otomatis tidak padam prematur.</p>

  <details>
  <summary><h3>A. Prinsip kerja piroelektrik dan pola zona lensa Fresnel</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana sensor PIR mengenali pergerakan manusia melalui perubahan radiasi panas antar-segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan fisik sensor PIR yang hanya mendeteksi gerak melintas (<em>motion</em>), bukan keberadaan diam (<em>presence</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat pasif: tidak memancarkan gelombang, hanya menerima perubahan radiasi inframerah (~8–14 $\mu$m)</li>
    <li>Peran lensa Fresnel membagi bidang pandang menjadi zona sensitif dan zona jeda</li>
    <li>Mengapa berjalan melintang (<em>tangential</em>) lebih mudah terdeteksi dibanding berjalan lurus menuju sensor</li>
    <li>Ketidakmampuan mendeteksi penghuni yang duduk diam membaca, bekerja, atau mandi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensor <em>Passive Infrared</em> (PIR) menggunakan elemen piroelektrik diferensial yang menghasilkan tegangan hanya ketika terjadi perubahan intensitas panas yang melintasi batas segmen lensa Fresnel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan ruangan: gunakan PIR murni hanya pada ruang lintas singkat (lorong, tangga, garasi, gudang) di mana penghuni hampir selalu bergerak melintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang PIR di atas meja kerja menyebabkan lampu padam tiap 2 menit saat penghuni diam mengetik di depan komputer. Latihan: jelaskan mengapa arah hadap sensor koridor sebaiknya dipasang menyamping atau dari langit-langit daripada menghadap tepat lurus sejajar lorong sempit.</p>
  <h4>Batas Cakupan</h4><p>Perancangan optik lensa Fresnel dari polimer HDPE tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap keunggulan deteksi statis radar mmWave di Bab 14. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menjual atau merancang sensor PIR murah sebagai 'pendeteksi kehadiran ruang kerja' tanpa memberi peringatan keterbatasan gerak diam.</p>
  </details>

  <details>
  <summary><h3>B. Geometri sudut deteksi, tinggi pasang, dan titik buta</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tinggi pemasangan plafon/dinding guna memaksimalkan liputan dan meminimalkan zona mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius cakupan efektif sensor PIR berdasarkan tinggi pasang dan sudut kerucut lensa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi pasang ideal sensor dinding (2,0–2,4 m) vs sensor plafon (2,5–3,2 m)</li>
    <li>Hubungan trigonometri sederhana radius jangkauan $r = h \cdot \tan(\theta/2)$</li>
    <li>Titik buta tepat di bawah sensor sudut sempit dan terhalangnya sinyal oleh sekat kaca/pintu</li>
    <li>Mengapa kaca jendela menghalangi radiasi inframerah jauh sehingga PIR tidak melihat keluar jendela</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut pandang (<em>Field of View</em> / FoV) adalah lebar kerucut optik deteksi sensor PIR; karena inframerah tubuh manusia terpantul/terserap oleh kaca biasa, sekat kaca ruang mandi berfungsi sebagai penghalang deteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sensor plafon bersudut total $\theta = 100^\circ$ pada tinggi $h = 2{,}8\,\text{m}$: radius cakupan lantai $r = 2{,}8 \cdot \tan(50^\circ) \approx 3{,}34\,\text{m}$ (diameter ~6,7 m). Kurangi margin ~20% untuk sensitivitas tepi andal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koridor sepanjang 8 m dengan satu sensor plafon berdiameter efektif 5,4 m akan memiliki area mati di kedua ujung pintu kamar jika sensor ditaruh tepat di tengah. Latihan: hitung jumlah sensor PIR plafon ($\theta = 90^\circ$, tinggi 3 m) yang dibutuhkan untuk melapisi garasi sepanjang 9 m.</p>
  <h4>Batas Cakupan</h4><p>Tata letak sistem alarm intrusi berstandar keamanan komersial EN 50131 tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan desain sistem ruang mandi dan lorong pada Bab 18. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan satu sensor PIR dari luar dinding kaca <em>shower</em> lalu heran mengapa lampu tidak merespons orang yang bergerak di balik kaca.</p>
  </details>

  <details>
  <summary><h3>C. Mitigasi pemicu palsu dari aliran AC, sinar matahari, dan hewan</h3></summary>
  <p><strong>Catatan:</strong> Sumber gangguan termal yang sering menyalakan lampu secara tidak diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar aturan penempatan fisik sensor PIR untuk menekan tingkat <em>false trigger</em> di rumah beriklim tropis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari mengarahkan lensa langsung ke kisi embusan AC, pemanas air, atau kipas berputaran panas</li>
    <li>Waspada pergerakan bayangan sinar matahari sore di balik jendela atau tirai tertiup angin</li>
    <li>Tinggi pasang dan sudut masker penutup sebagian lensa (<em>pet immunity</em>) untuk rumah dengan hewan peliharaan</li>
    <li>Stabilitas suhu lingkungan saat perubahan cuaca mendadak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Thermal false trigger</em> terjadi ketika lonjakan aliran udara dingin/panas atau perubahan cepat radiasi matahari pada permukaan dinding memicu selisih suhu mendadak di elemen piroelektrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist penempatan: jaga jarak minimal 1,5–2 m dari <em>outlet</em> AC, hindari hadap langsung ke jendela kaca tanpa tirai, dan gunakan penutup <em>masking tape</em> sebagian lensa bila ingin membatasi area sudut tertentu (mis. pintu luar).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu ruang tamu menyala sendiri pukul 03.00 setiap kali kompresor AC baru aktif mengembuskan udara dingin ke arah tirai tipis tepat di depan sensor PIR. Latihan: identifikasi dua kemungkinan penyebab pemicu palsu pada sensor teras terbuka menghadap jalan raya.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektral detektor inframerah aktif militer/industri berada di luar bahasan.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan pengujian stabilitas 48 jam saat komisioning Bab 19. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menempel sensor PIR tepat di atas lubang ventilasi mesin kulkas atau di samping <em>outdoor unit</em> AC.</p>
  </details>

  <details>
  <summary><h3>D. Perancangan hold-time, blind time, dan off-delay perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara penghematan listrik dan kenyamanan agar lampu tidak berkedip padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menyetel durasi <em>cooldown/off-delay</em> yang sesuai karakter aktivitas tiap ruangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan <em>hardware blind time</em> (jeda internal sensor hemat baterai 30–90 detik) vs <em>software off-delay</em> Home Assistant</li>
    <li>Penentuan <em>delay</em> singkat (30–60 detik) untuk lorong/lemari vs panjang (5–10 menit) untuk dapur/kamar mandi</li>
    <li>Penggunaan timer <em>restartable</em> agar setiap gerakan baru mereset hitungan mundur</li>
    <li>Pengaruh <em>hardware blind time</em> panjang terhadap risiko lampu mati dulu sebelum gerakan baru terbaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Blind time</em> adalah jeda setelah deteksi pertama ketika sensor PIR baterai mengabaikan gerakan lanjutan guna menghemat daya baterai. <em>Off-delay</em> adalah waktu tunggu sebelum otomasi memadamkan lampu setelah status kembali <em>clear</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman: setel <code>off_delay</code> di otomasi lebih panjang minimal 20–30 detik daripada <code>blind_time</code> perangkat keras sensor agar jika pengguna masih bergerak tipis di ujung batas waktu, lampu tidak sempat padam mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor PIR baterai dengan <em>blind time</em> 60 detik dipasang di tangga; otomasi diberi <code>off_delay</code> 90 detik sehingga gerakan orang kedua di detik ke-65 tetap menjaga lampu menyala. Latihan: tentukan nilai <em>off-delay</em> wajar untuk (a) <em>walk-in closet</em>, (b) toilet tamu, dan (c) teras carport.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan algoritma <em>retrigger</em> tingkat mikrokontroler tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan dalam logika <em>template</em> dan <em>trigger</em> Home Assistant pada Bab 16. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Mematikan lampu tepat saat peristiwa <code>no_motion</code> pertama muncul (0 detik <em>delay</em>) pada ruang aktivitas sedang.</p>
  </details>

  <details>
  <summary><h3>E. Sensor gerak bawaan sakelar vs sensor terpisah nirkabel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kepraktisan sakelar sensor AC 230 V terhadap fleksibilitas penempatan sensor baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format fisik sensor PIR (terintegrasi sakelar, kabel plafon, atau nirkabel Zigbee/Thread) sesuai sudut pandang ruangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sakelar PIR dinding (AC): tanpa baterai, tapi ketinggian pasang 1,2–1,4 m mudah terhalang furnitur</li>
    <li>Sensor PIR plafon berkabel (230 V / relay terpadu): cakupan merata dan bebas ganti baterai</li>
    <li>Sensor PIR nirkabel (Zigbee/Thread): bebas pilih sudut optimal 2,2 m, terintegrasi sensor cahaya (<em>lux</em>)</li>
    <li>Pengelolaan umur baterai koin CR2032/CR2450/AAA (1–3 tahun)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensor terpisah memberi kebebasan <em>mounting</em> pada sudut pandang ideal sekaligus memungkinkan satu sensor memicu beberapa lampu berbeda lewat otomasi lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih format: gunakan sensor plafon/dinding terpisah apabila posisi kotak sakelar lama berada di balik pintu terbuka atau terhalang lemari; gunakan sakelar PIR terpadu hanya pada lorong sempit tanpa halangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kotak sakelar kamar mandi berada di luar pintu; sensor PIR nirkabel tahan lembap dipasang di dalam plafon kamar mandi sehingga tidak perlu melubangi keramik baru. Latihan: sebutkan dua keuntungan dan dua kekurangan sensor PIR nirkabel dibanding sakelar PIR AC.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang dasar kimia baterai primer litium.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke strategi pemilihan perangkat proyek di Bab 18 dan jadwal ganti baterai Bab 20. Sumber: [S8] [S12].</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar PIR terpadu di belakang daun pintu sehingga pengguna harus berjalan masuk dalam gelap sebelum sensor dapat melihat gerakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Sensor Kehadiran Radar Gelombang Milimeter (mmWave FMCW)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknologi radar gelombang milimeter 24 GHz dan 60 GHz untuk mendeteksi keberadaan manusia diam, teknik penekanan pantulan palsu, serta arsitektur hibrida bersama PIR.</p>

  <details>
  <summary><h3>A. Prinsip deteksi Doppler mikro pada pita 24 GHz dan 60 GHz</h3></summary>
  <p><strong>Catatan:</strong> Cara gelombang radar aktif menangkap pergeseran fasa halus akibat napas atau gerakan jari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan cara kerja fisik radar mmWave FMCW (24 GHz vs 60 GHz) dibanding sensor inframerah pasif (PIR).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transmisi aktif berdaya sangat rendah menggunakan modulasi <em>Frequency Modulated Continuous Wave</em> (FMCW)</li>
    <li>Kemampuan mengukur jarak target (<em>ranging</em>) dan mendeteksi <em>micro-motion</em> (napas/ketikan)</li>
    <li>Perbandingan 24 GHz (daya tembus bahan tipis lebih besar, ekonomis) vs 60 GHz (resolusi spasial/zona lebih presisi)</li>
    <li>Keamanan paparan RF daya miliwatt untuk penggunaan hunian kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensor <em>mmWave</em> adalah sensor aktif yang memancarkan gelombang mikro frekuensi tinggi dan menganalisis pantulan balik untuk mengetahui posisi sekaligus status diam seseorang di dalam ruangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa <em>datasheet</em> sensor: catat pita frekuensi (24 GHz atau 60 GHz), jarak deteksi maksimum (lazim 4–8 m untuk ruang hunian), serta adanya pembagian ambang energi <em>moving</em> vs <em>still</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghuni yang duduk diam membaca buku selama 45 menit di sofa tetap dilaporkan <em>occupied</em> oleh radar 24 GHz, sedangkan PIR sudah menganggap ruangan kosong sejak menit ke-2. Latihan: bandingkan keunggulan utama radar 60 GHz dibanding 24 GHz pada kamar tidur kecil.</p>
  <h4>Batas Cakupan</h4><p>Derivasi persamaan radar FMCW tingkat pemrosesan sinyal FFT kompleks berada di luar lingkup instalasi.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan keterbatasan deteksi statis PIR yang dibahas di Bab 13. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menganggap radar mmWave dapat mengidentifikasi identitas pribadi seseorang layaknya kamera pengenal wajah.</p>
  </details>

  <details>
  <summary><h3>B. Kalibrasi zona deteksi dan penghapusan pantulan palsu</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi sifat tembus radar terhadap dinding tipis, kipas angin, tirai, dan pintu kaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel batas jarak maksimum, zona eksklusi, dan ambang sensitivitas agar sensor mmWave tidak mengunci lampu ON selamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga aturan penempatan utama: jangan menghadap kipas angin, tirai berayun, atau dinding tipis/kaca ke koridor umum</li>
    <li>Penggunaan fitur <em>detection range gate</em> (membatasi jarak mis. hanya 0,5–3,5 m)</li>
    <li>Kalibrasi ambang energi <em>still sensitivity</em> saat ruangan benar-benar kosong</li>
    <li>Risiko pantulan <em>multipath</em> dari cermin besar, pintu logam, atau lantai keramik basah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Exclusion zone</em> adalah area jarak atau sudut yang sengaja dinonaktifkan dalam perangkat lunak sensor mmWave agar pergerakan non-manusia (seperti kipas plafon atau hewan peliharaan) diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kalibrasi: (1) pastikan ruangan kosong dan matikan objek bergerak tak relevan; (2) rekam kurva gangguan latar (<em>noise floor</em>) selama 2–3 menit; (3) pangkas <em>range</em> tepat di belakang batas sofa/meja kerja; (4) uji respons duduk diam dan keluar pintu selama 5 siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: radar 24 GHz di kamar mandi terus melaporkan <em>occupied</em> akibat tirai <em>shower</em> berayun ditiup <em>exhaust fan</em>; dengan mempersempit zona jarak 2,2 m dan menaikkan ambang sensitivitas <em>still</em>, masalah hilang. Latihan: sebutkan tiga objek rumah tangga yang paling sering memicu <em>stuck occupied</em> pada mmWave.</p>
  <h4>Batas Cakupan</h4><p>Penulisan algoritma AI klasifikasi target radar tingkat pabrikan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan daftar periksa uji lapangan Bab 19. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor mmWave menghadap lurus ke kipas angin berdiri atau melewati sekat partisi <em>gypsum</em> ke lorong luar.</p>
  </details>

  <details>
  <summary><h3>C. Kebutuhan catu daya kontinu (5 V DC) dibanding generasi baterai</h3></summary>
  <p><strong>Catatan:</strong> Implikasi pengkabelan adaptor daya kecil terhadap estetika pemasangan dinding/plafon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan penyediaan daya listrik aman dan rapi bagi sensor radar mmWave agar beroperasi 24 jam tanpa gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsumsi daya aktif tipikal mmWave kontinu (0,3–1,0 W) yang sebelumnya membatasi pemakaian baterai</li>
    <li>Penempatan adaptor 5 V DC USB atau <em>in-wall PSU</em> terisolasi di dalam kotak tanam plafon</li>
    <li>Kemunculan generasi baru baterai hibrida (PIR membangunkan radar 60 GHz sesaat saat ada gerak masuk)</li>
    <li>Standar keselamatan kabel daya rendah dan perlindungan kelembapan di kamar mandi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensor mmWave <em>always-on</em> umumnya membutuhkan catu daya listrik kontinu (5 V DC USB atau catu AC terintegrasi) karena pemancaran dan pemrosesan DSP radar menghabiskan arus puluhan hingga ratusan kali lebih besar dari PIR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jalur kabel: jika ditaruh di sudut plafon berjarak 2 m dari kotak <em>downlight</em>, sediakan catu daya 5 V DC terbungkus kotak tahan api bersertifikasi keselamatan (SELV), dan jaga kabel daya jauh dari kabel AC tegangan jala bila tidak berisolasi setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kamar tidur tanpa stopkontak tinggi, penggunaan unit hibrida baterai (seperti model PIR+60 GHz mmWave generasi terbaru) menghindari pembobokan tembok untuk kabel USB. Latihan: bandingkan kebutuhan instalasi sensor mmWave USB kontinu vs unit hibrida baterai untuk kamar mandi keramik jadi.</p>
  <h4>Batas Cakupan</h4><p>Desain PCB catu daya linear/buck regulator 230 V–5 V internal pabrikan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat keamanan pemisahan kabel SELV pada Bab 8 Subbab B. Sumber: [S3] [S12].</p>
  <h4>Kesalahan umum</h4><p>Memakai adaptor USB murah tak bersertifikasi di atas plafon tertutup yang lembap dan panas untuk menenagai sensor mmWave sepanjang tahun.</p>
  </details>

  <details>
  <summary><h3>D. Arsitektur hibrida PIR + mmWave untuk respons cepat dan akurat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keunggulan pemicu instan PIR dengan keakuratan penahan status mmWave.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun logika otomatisasi hibrida 'PIR untuk nyala cepat, mmWave untuk tahan aktif' guna meminimalkan pemicu palsu dan jeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan tunggal mmWave: kadang sedikit lebih lambat (300–800 ms) atau sensitif gangguan luar</li>
    <li>Kelemahan tunggal PIR: cepat (50–150 ms) namun gagal mempertahankan lampu saat orang diam</li>
    <li>Aturan logika AND/latch: nyalakan saat <code>PIR == ON</code> (atau kondisi masuk), pertahankan selama <code>mmWave == ON</code>, matikan setelah keduanya <code>OFF</code> selama <em>off-delay</em></li>
    <li>Manfaat besar di kamar mandi, ruang kerja, dan ruang keluarga ber-AC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Hybrid occupancy sensing</em> memadukan dua modalitas fisik berbeda (inframerah pasif + gelombang radar) sehingga kegagalan khas salah satu teknologi ditutup oleh keunggulan teknologi lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Logika transisi: <code>TRIGGER ON</code> bila <code>(PIR berubah ke detected)</code> → lampu ON; <code>TRIGGER OFF</code> bila <code>(mmWave == clear selama 2 menit)</code> <strong>dan</strong> <code>(PIR == clear)</code>. Uji bahwa gerakan kipas saja tanpa pemicu PIR awal tidak dapat menyalakan lampu kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ruang baca, masuk pintu langsung menyalakan lampu via PIR (<0,2 detik), lalu ketika membaca diam 1 jam lampu tetap menyala berkat mmWave; 2 menit setelah keluar ruangan, lampu padam otomatis. Latihan: buat diagram alur <em>state</em> 3 kondisi (Kosong, Baru Masuk, Terisi Diam) untuk sistem hibrida tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penggabungan sensor menggunakan kamera termal atau AI visi komputer tidak termasuk lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada pola otomasi Home Assistant Bab 16. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan pemicu PIR dan mmWave secara logika OR polos di kamar yang memiliki kipas berputar sehingga meniadakan manfaat penyaringan pemicu palsu.</p>
  </details>

  <details>
  <summary><h3>E. Studi uji keandalan mmWave di ruang ber-AC dan kamar mandi</h3></summary>
  <p><strong>Catatan:</strong> Langkah validasi lapangan pada dua ruangan paling menantang bagi sensor otomasi rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan protokol pengujian penerimaan untuk memastikan sensor mmWave akurat pada suhu dingin AC dan uap air kamar mandi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan PIR sering gagal di ruang ber-AC dingin (selisih suhu kulit vs udara/pakaian tertutup selimut)</li>
    <li>Pengaruh uap air panas <em>water heater</em> dan tetesan air <em>shower</em> terhadap sinyal 24 GHz/60 GHz</li>
    <li>Persyaratan derajat proteksi IP untuk pemasangan sensor di dekat zona basah</li>
    <li>Pencatatan metrik sukses: waktu nyala awal, kejadian padam dini (<em>false negative</em>), dan nyala hantu (<em>false positive</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>False negative</em> (gagal deteksi) berarti lampu/AC mati saat penghuni masih di dalam ruang; <em>false positive</em> berarti lampu/AC menyala atau bertahan hidup saat ruangan sudah kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji 3 skenario di kamar mandi: (1) berdiri diam di bawah <em>shower</em> air hangat selama 3 menit; (2) duduk diam di kloset 5 menit; (3) keluar ruangan lalu tunggu status kembali <em>clear</em> sambil memastikan <em>exhaust fan</em> berputar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kamar tidur ber-AC, penghuni yang terbungkus selimut tebal tidak terdeteksi PIR namun napas dadanya tetap tertangkap mmWave di sudut tempat tidur. Latihan: rancang tabel pengujian 3×3 untuk memvalidasi akurasi satu sensor mmWave sebelum diaktifkan untuk mengendalikan AC.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sensor kualitas udara CO₂ atau kelembapan mendalam untuk kendali <em>exhaust fan</em> hanya disebut sebagai pemicu pendukung.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian prosedur komisioning ruang kritis pada Bab 19. Sumber: [S12].</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan sensor mmWave tepat menembus semprotan air <em>shower</em> yang menghasilkan pantulan dinamis mirip gerakan manusia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Integrasi Lokal Menggunakan Home Assistant</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan pengendali lokal Home Assistant sebagai otak otomasi rumah, mencakup pilihan arsitektur Zigbee (ZHA vs Zigbee2MQTT), <em>Matter Server</em>, struktur entitas, dan <em>backup</em>.</p>

  <details>
  <summary><h3>A. Pilihan perangkat keras dan instalasi Home Assistant OS</h3></summary>
  <p><strong>Catatan:</strong> Menentukan platform server lokal yang hemat daya, stabil, dan mudah dipelihara jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih perangkat keras serta metode instalasi Home Assistant yang tepat untuk kebutuhan keandalan instalasi listrik rumah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi <em>hardware</em>: mini PC x86_64 hemat daya, <em>single-board computer</em> (minimal setara Raspberry Pi 4), atau perangkat khusus pabrikan</li>
    <li>Bahaya keausan kartu microSD akibat penulisan basis data <em>recorder</em> tinggi — rekomendasi SSD/NVMe</li>
    <li>Perbedaan <em>Home Assistant OS</em> (paling praktis dengan manajemen <em>Add-on/Backup</em>) vs <em>Container</em> (Docker)</li>
    <li>Kebutuhan UPS DC mini agar server dan <em>router</em> tidak mati mendadak saat pemadaman listrik singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Home Assistant OS</em> (HAOS) adalah sistem operasi minimal terpadu yang menjalankan <em>Supervisor</em>, inti Home Assistant, <em>Add-on</em> (seperti Mosquitto, Zigbee2MQTT, Matter Server), serta pencadangan otomatis dalam satu antarmuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketersediaan daya UPS mini (Wh): $t \approx (V_{\text{bat}} \cdot Ah \cdot \eta) / P_{\text{total}}$. Jika mini PC (8 W) + <em>router</em> (6 W) = 14 W, UPS 50 Wh ($\eta=0{,}85$) menopang sistem sekitar 3 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari kartu microSD ke SSD NVMe menghilangkan risiko kerusakan basis data yang biasanya muncul setelah 12–18 bulan pencatatan log daya listrik terus-menerus. Latihan: bandingkan keunggulan HAOS vs instalasi Docker manual bagi seorang instalatir listrik.</p>
  <h4>Batas Cakupan</h4><p>Administrasi sistem operasi Linux server lanjut dan konfigurasi <em>reverse proxy</em> internet publik tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyediakan platform tempat seluruh integrasi di subbab B–F berjalan. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyimpan server pengendali seluruh rumah pada kartu microSD bekas tanpa UPS lalu melakukan cabut-pasang daya listrik tanpa prosedur <em>shutdown</em>.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan arsitektur ZHA (zigpy) vs Zigbee2MQTT (Mosquitto MQTT 5)</h3></summary>
  <p><strong>Catatan:</strong> Memilih jalur integrasi Zigbee berdasarkan skala instalasi, dukungan perangkat, dan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah proyek rumah cerdas lebih tepat menggunakan ZHA bawaan atau Zigbee2MQTT terpisah berbasis MQTT 5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ZHA: terintegrasi langsung di inti Home Assistant (<em>zigpy</em>), konfigurasi UI ringkas, tanpa broker tambahan</li>
    <li>Zigbee2MQTT: layanan terpisah berkomunikasi via broker Mosquitto (MQTT 5, port 1883) dan <em>MQTT Discovery</em></li>
    <li>Pemisahan siklus hidup: <em>restart</em> Home Assistant tidak memutus jaringan radio pada Zigbee2MQTT</li>
    <li>Aturan keras: satu koordinator USB hanya dapat dikendalikan oleh <strong>satu</strong> aplikasi (ZHA atau Z2M, tidak keduanya)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>MQTT Discovery</em> adalah mekanisme publikasi topik konfigurasi standar (mis. <code>homeassistant/...</code>) oleh Zigbee2MQTT ke broker MQTT agar Home Assistant otomatis membuat entitas lampu, sakelar, dan sensor tanpa penulisan YAML manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kriteria keputusan: pilih ZHA bila perangkat berasal dari merek arus utama dan jumlah <25 unit dengan pengoperasian paling sederhana; pilih Zigbee2MQTT bila memakai perangkat beragam merek/Tuya, membutuhkan peta jala rinci, atau sudah memiliki infrastruktur MQTT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instalasi dengan 45 perangkat campuran sensor dan sakelar memilih Zigbee2MQTT + Mosquitto supaya penyuntingan otomasi dan <em>restart</em> Home Assistant tidak mengganggu proses penerimaan pesan Zigbee. Latihan: sebutkan 3 perbedaan operasional utama antara ZHA dan Zigbee2MQTT.</p>
  <h4>Batas Cakupan</h4><p>Penulisan topik MQTT kompleks atau skrip Node-RED kustom tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke praktik konfigurasi <em>availability</em> dan <em>backup</em> pada subbab berikutnya. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Memasang ZHA dan Zigbee2MQTT secara bersamaan mengarah ke jalur serial <code>/dev/ttyUSB0</code> yang sama sehingga kedua layanan saling berebut dan gagal menyala.</p>
  </details>

  <details>
  <summary><h3>C. Konfigurasi adapter radio, availability check, dan Zigbee2MQTT</h3></summary>
  <p><strong>Catatan:</strong> Praktik penyiapan koordinator stabil serta deteksi dini perangkat yang terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi adaptor Zigbee (<em>zStack/EmberZNet</em>), autentikasi broker MQTT 5, dan pemantauan <em>availability</em> secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan <em>adapter</em> (<code>zstack</code> untuk Texas Instruments CC2652, <code>ember</code> untuk Silicon Labs)</li>
    <li>Syarat autentikasi broker Mosquitto (pengguna khusus <code>homeassistant</code>, bukan akses anonim terbuka)</li>
    <li>Pengaktifan fitur <code>availability</code>: perangkat listrik diperiksa tiap 10 menit, perangkat baterai tiap 25 jam</li>
    <li>Perilaku tombol sejak Zigbee2MQTT 2.0 (penggunaan <em>MQTT device trigger</em> dibanding entitas aksi lama)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Availability timeout</em> adalah mekanisme pemantauan yang menandai perangkat sebagai <code>offline/unavailable</code> apabila tidak melapor kembali dalam jendela waktu yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menguji instalasi baru: (1) pastikan path perangkat memakai <code>/dev/serial/by-id/...</code> (bukan <code>/dev/ttyUSB0</code> yang bisa berubah saat <em>reboot</em>); (2) aktifkan <em>availability</em>; (3) tekan setiap tombol fisik minimal sekali agar <em>trigger</em> terdaftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah menggunakan alamat <code>by-id</code>, penambahan kabel USB baru ke server tidak lagi menggeser alamat koordinator Zigbee dan melumpuhkan seluruh rumah. Latihan: jelaskan mengapa <em>availability</em> perangkat baterai tidak boleh disetel 10 menit seperti perangkat listrik AC.</p>
  <h4>Batas Cakupan</h4><p>Prosedur <em>flashing bootloader</em> manual chip CC2652 tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata cara manajemen kanal pada Bab 10 Subbab C. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan <em>port</em> broker MQTT 1883 terbuka tanpa kata sandi atau memakai jalur port serial sementara <code>/dev/ttyACM0</code>.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Matter Server dan panel Thread di Home Assistant</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan tumpukan lokal untuk perangkat Matter-over-WiFi dan Matter-over-Thread.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi <em>Matter Server</em> lokal dan memverifikasi integritas jaringan Thread pada antarmuka Home Assistant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran <em>Matter Server</em> add-on sebagai <em>Matter Controller</em> lokal</li>
    <li>Pemakaian panel Thread (<em>Settings → Connectivity/Devices</em>) untuk mengecek status TBR dan jaringan <em>preferred</em></li>
    <li>Verifikasi persyaratan mDNS dan IPv6 lokal pada antarmuka LAN server</li>
    <li>Pencadangan <em>fabric data</em> Matter agar tidak perlu melakukan <em>re-commissioning</em> seluruh perangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Preferred Thread Network</em> adalah satu set kredensial jaringan Thread utama yang dipilih di Home Assistant agar perangkat baru selalu diarahkan bergabung ke jaringan jala terpadu tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan kesiapan: (1) pastikan add-on <em>Matter Server</em> aktif dan sehat; (2) periksa antarmuka Ethernet server memiliki alamat IPv6 link-local (<code>fe80::...</code>); (3) cek panel Thread memastikan hanya ada satu jaringan aktif tanpa duplikasi terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan <em>commissioning</em> <em>smart plug</em> Matter di Home Assistant terdeteksi berasal dari fitur <em>IGMP/multicast filtering</em> aktif pada <em>switch</em> LAN yang memblokir penemuan mDNS. Latihan: urutkan 3 pemeriksaan awal saat <em>Matter Server</em> gagal menemukan perangkat baru.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi <em>bridging</em> VLAN lanjutan masuk ranah bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung teori kredensial Thread 1.4 dari Bab 12 Subbab C. Sumber: [S4] [S6] [S9].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan duplikasi jaringan Thread di dashboard sehingga sensor terpecah pada dua radio berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Struktur penamaan entitas, area, lantai, dan label sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Tata kelola inventaris perangkat agar puluhan sakelar dan sensor tetap mudah dilacak dan dipelihara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema penamaan terstruktur yang menyelaraskan kode fisik panel listrik dengan entitas digital Home Assistant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hierarki bawaan: <em>Floors</em> → <em>Areas</em> → <em>Devices</em> → <em>Entities</em> plus <em>Labels</em> fungsional (mis. <code>penerangan_luar</code>, <code>mcb_f2</code>)</li>
    <li>Aturan ID unik berbasis lokasi + fungsi (hindari nama bawaan pabrik <code>switch_0x84fd27...</code>)</li>
    <li>Pemisahan antara entitas kontrol operasional dan entitas diagnostik (LQI, tegangan, baterai)</li>
    <li>Sinkronisasi nama pada label fisik panel PHB dan catatan <em>as-built</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konvensi penamaan deterministik menghubungkan langsung satu entitas perangkat lunak dengan lokasi fisik dan grup MCB-nya untuk mempercepat penelusuran masalah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format ID entitas contoh: <code>light.l1_rtamu_downlight_utama</code>, <code>switch.l2_kmandi_exhaust</code>, <code>sensor.l1_rtamu_mmwave_occupancy</code>. Pasangkan label grup <code>mcb_f2</code> agar saat suatu MCB dimatikan, seluruh entitas terdampak dapat disaring dalam sekali klik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat sebuah lampu koridor mati, teknisi langsung melihat label <code>mcb_f1</code> pada entitas Home Assistant dan mengetahui persis tuas MCB mana yang harus diperiksa di panel. Latihan: buat konvensi penamaan bagi 6 perangkat (2 sakelar, 2 lampu, 1 sensor gerak, 1 <em>smart plug</em>) di dapur lantai 1.</p>
  <h4>Batas Cakupan</h4><p>Kustomisasi tema CSS antarmuka dashboard (<em>Lovelace</em>) hanya untuk estetika tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan format dokumentasi <em>as-built</em> pada Bab 3 Subbab E dan Bab 18. Sumber: [S9].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua nama perangkat menggunakan kode bawaan pabrik sehingga ketika baterai sensor habis tidak ada yang tahu di ruangan mana sensor berada.</p>
  </details>

  <details>
  <summary><h3>F. Strategi pencadangan (backup) otomatis dan simulasi pemulihan</h3></summary>
  <p><strong>Catatan:</strong> Melindungi konfigurasi otomasi, kunci Zigbee, dan <em>fabric</em> Matter dari kegagalan perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jadwal <em>backup</em> otomatis terenkripsi dan menjalankan latihan pemulihan (<em>restore drill</em>) berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi wajib <em>backup</em>: YAML/UI otomasi, basis data <em>recorder</em>, kunci Zigbee/Z2M, serta <em>fabric</em> Matter</li>
    <li>Aturan 3-2-1 praktis: salinan lokal harian, salinan terenkripsi di penyimpanan terpisah/NAS atau awan</li>
    <li>Larangan mengaktifkan <em>auto-update</em> tanpa membaca <em>breaking changes</em> rilis bulanan</li>
    <li>Latihan pemulihan (<em>restore drill</em>) setahun dua kali untuk memastikan arsip tidak korup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Restore drill</em> adalah pengujian terencana untuk memulihkan berkas cadangan ke perangkat atau VM cadangan guna memvalidasi bahwa sistem benar-benar bisa bangkit kembali sesuai harapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal pemeliharaan: <em>backup</em> harian lokal (simpan 7 hari terakhir) + <em>backup</em> mingguan terenkripsi ke luar mesin; sebelum pembaruan besar Home Assistant OS atau Zigbee2MQTT, lakukan <em>manual snapshot</em> terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika adaptor penyimpanan server rusak mendadak, pemilik hanya membutuhkan 20 menit untuk memindahkan <em>stick</em> USB Zigbee ke mini PC baru dan memulihkan <em>backup</em> mingguan tanpa harus mereset satu pun sakelar di dinding. Latihan: susun daftar periksa 4 langkah sebelum memperbarui versi mayor Zigbee2MQTT.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan kluster <em>high-availability</em> server pusat data tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan dengan agenda inspeksi tahunan pada Bab 20 Subbab A. Sumber: [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan pembaruan otomatis (<em>auto-update</em>) untuk <em>add-on</em> inti tengah malam tanpa pernah menguji isi <em>backup</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Perancangan Logika Otomasi, Skenario, dan Failsafe Manual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan aturan otomasi yang ramah penghuni, tahan gangguan, hemat energi, dan selalu menyediakan kendali manual darurat.</p>

  <details>
  <summary><h3>A. Prinsip manual override saat server otomasi mati</h3></summary>
  <p><strong>Catatan:</strong> Aturan emas otomasi hunian: rumah harus tetap berfungsi normal sebagai rumah biasa ketika server padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang hierarki kendali manual fisik yang selalu mengambil alih perintah otomatis saat terjadi kegagalan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap ruangan utama wajib memiliki sakelar dinding fisik yang langsung terhubung beban (atau <em>direct binding</em>)</li>
    <li>Pencegahan <em>locked-out</em> lampu di kamar tidur atau tangga akibat <em>crash</em> Home Assistant</li>
    <li>Fitur <em>manual override flag</em>: jika penghuni menekan sakelar fisik, otomasi sensor gerak dijeda sementara</li>
    <li>Sakelar selektor <em>Auto–Off–On</em> di panel untuk beban kontaktor penting</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Graceful degradation</em> berarti saat lapisan otomasi cerdas mati, sistem turun tingkat secara aman menjadi instalasi sakelar listrik konvensional yang tetap dapat dioperasikan oleh siapa pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketahanan: matikan listrik server Home Assistant selama 10 menit, lalu minta penghuni non-teknis menyalakan dan mematikan seluruh lampu utama rumah; catat ruangan mana saja yang gagal dikontrol secara fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol <em>smart switch</em> Zigbee yang mengendalikan lampu kamar mandi melalui kontak relai lokal tetap menyala-mati instan walau mini PC Home Assistant sedang diperbarui. Latihan: identifikasi satu titik kegagalan jika lampu ruang keluarga hanya memakai <em>smart bulb</em> tanpa <em>binding</em> dan tanpa sakelar cadangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur <em>redundant PLC failover</em> industri.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti fitur <em>direct binding</em> (Bab 10 Subbab E) dan <em>detached mode</em> (Bab 6 Subbab B). Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan sakelar fisik dari dinding dan menggantinya semata-mata dengan tablet layar sentuh di ruang tamu.</p>
  </details>

  <details>
  <summary><h3>B. Pencahayaan adaptif berbasis waktu, matahari, dan sensor lux</h3></summary>
  <p><strong>Catatan:</strong> Menyalakan lampu hanya ketika diperlukan dan menyesuaikan intensitas tanpa memboroskan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kondisi pemicu pencahayaan otomatis berbasis elevasi matahari (<em>sun elevation</em>) dan pengukuran <em>illuminance</em> (lux) lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa ambang <em>lux</em> lebih akurat dibanding jam tetap saat hujan lebat atau cuaca mendung</li>
    <li>Penempatan sensor <em>lux</em> agar tidak terpengaruh sorot lampu yang baru dinyalakannya sendiri (<em>feedback loop</em>)</li>
    <li>Penerapan <em>hysteresis</em> lux: mis. nyala saat <code>< 40 lux</code>, cegah mati kecuali <code>> 120 lux</code></li>
    <li>Penerapan mode malam redup (10–20% <em>dimmer</em> / lampu pemandu) guna kenyamanan mata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Hysteresis</em> adalah pemisahan ambang batas nyala dan mati pada sensor analog (seperti lux atau suhu) agar gangguan fluktuasi kecil di sekitar satu angka tidak membuat lampu berkedip hidup-mati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kondisi penyaring: <code>TRIGGER</code> = gerakan masuk; <code>CONDITION</code> = <code>lux < 40</code> (dan waktu bukan mode tidur); saat lampu sudah menyala oleh otomasi, jangan gunakan pembacaan <em>lux</em> sesaat sebagai pemicu padam kecuali telah memperhitungkan tambahan cahaya lampu tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lorong menghadap jendela mendapat cahaya 300 lux saat cerah namun turun ke 25 lux saat badai sore; otomasi berbasis lux menyalakan lampu tepat waktu tanpa perlu mengubah jadwal jam. Latihan: hitung selisih <em>hysteresis</em> yang aman jika nyala lampu ruangan menaikkan pembacaan sensor <em>lux</em> sebesar +80 lux.</p>
  <h4>Batas Cakupan</h4><p>Desain fotometrik pencahayaan arsitektural (lumen/m² SNI pencahayaan) hanya dipakai sebagai acuan umum.</p>
  <h4>Keterkaitan</h4><p>Memakai data sensor gerak dan kehadiran dari Bab 13 dan Bab 14. Sumber: [S9] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang nyala dan mati pada angka yang sama (<code>< 50 lux</code> untuk ON dan <code>> 50 lux</code> untuk OFF) sehingga lampu berosilasi terus-menerus.</p>
  </details>

  <details>
  <summary><h3>C. Manajemen beban puncak dan interlock lunak pada pemanas/pompa/AC</h3></summary>
  <p><strong>Catatan:</strong> Menghindari trip MCB utama akibat bertumpuknya beban besar secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang logika pembagian giliran beban (<em>load shedding / staggering</em>) menggunakan data daya panel real-time.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi beban besar yang fleksibel ditunda singkat (pemanas air, pengisi EV, pompa tandon)</li>
    <li>Pemantauan daya total masuk melalui CT clamp panel utama (Bab 8 Subbab D)</li>
    <li>Aturan tunda aman: bila daya total > 85% batas MCB/kontrak PLN selama 10 detik, jeda sementara <em>water heater</em></li>
    <li>Syarat <em>minimum off/on time</em> (<em>anti-short-cycle</em>) untuk kompresor AC dan motor pompa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Load shedding</em> adalah pemutusan sementara beban prioritas rendah ketika arus total rumah mendekati batas daya kontrak PLN atau kapasitas MCB utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas daya aman: untuk kontrak 2.200 VA (MCB 10 A), ambang peringatan lunak disetel ~1.870 VA (85%). Beri jeda pemulihan minimal 3–5 menit setelah beban turun di bawah 70% sebelum menyalakan kembali pemanas air.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika kompor listrik dan setrika menyala bersamaan, otomasi menunda sementara penyalaan <em>water heater</em> kamar mandi lalu menyalakannya otomatis setelah setrika selesai digunakan. Latihan: susun prioritas 1–5 bagi lima beban besar rumah daya 3.500 VA.</p>
  <h4>Batas Cakupan</h4><p>Sistem manajemen beban <em>microgrid</em> utilitas dan komersial bertingkat tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung pengukuran energi CT clamp pada Bab 8 Subbab D. Sumber: [S1] [S4] [S11].</p>
  <h4>Kesalahan umum</h4><p>Mematikan dan menyalakan ulang kompresor AC setiap 20 detik mengikuti fluktuasi awan tipis atau beban sesaat yang dapat merusak kompresor.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan loop otomasi, race condition, dan osilasi relai</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis bug logika yang dapat membuat relai bekerja ratusan kali dalam satu jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan mode eksekusi otomasi (<code>single</code>, <code>restart</code>, <code>queued</code>) dan <em>debounce</em> guna menjaga umur kontak relai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya <em>automation loop</em>: A mengubah B, dan B memicu balik A tanpa kondisi penjaga</li>
    <li>Pemilihan mode <code>restart</code> untuk <em>timer</em> lampu gerak agar durasi direset bersih</li>
    <li>Penerapan <code>for:</code> (durasi stabil) sebagai filter <em>debounce</em> pada sensor daya/air/kelembapan</li>
    <li>Batas aman laju penyakelaran (<em>rate limit</em>) untuk melindungi kontak relai mekanis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Chattering</em> adalah penyakelaran relai berulang cepat akibat derau pembacaan sensor atau konflik dua aturan otomasi yang saling bertolak belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist audit aturan baru: (1) pastikan tidak ada dua otomasi yang mengubah entitas target yang sama tanpa syarat eksklusif; (2) tambahkan syarat <code>for: '00:00:15'</code> untuk sensor daya/arus; (3) uji simulasi memicu sensor 10 kali berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua otomasi terpisah (satu berbasis jadwal, satu berbasis <em>lux</em>) saling bertarung di jam 17.30 hingga memicu bunyi klik-klik relai tiap 3 detik; penyatuan ke satu aturan tunggal ber-<em>hysteresis</em> menghentikan osilasi. Latihan: tentukan mode eksekusi (<code>single</code>, <code>restart</code>, atau <code>queued</code>) yang tepat untuk notifikasi bel pintu vs lampu koridor.</p>
  <h4>Batas Cakupan</h4><p>Metode verifikasi formal <em>model checking</em> perangkat lunak terdistribusi berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keawetan siklus elektrikal relai pada Bab 7 Subbab F. Sumber: [S9] [S11].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kondisi pemicu <code>state</code> tanpa memeriksa <code>from:</code> / <code>to:</code> sehingga setiap kali status berubah menjadi <code>unavailable</code> lalu pulih, otomasi ikut dijalankan.</p>
  </details>

  <details>
  <summary><h3>E. Pengujian kasus tepi (edge cases) dan validasi bersama penghuni</h3></summary>
  <p><strong>Catatan:</strong> Memastikan logika otomasi tetap masuk akal dalam skenario kehidupan rumah tangga yang tidak biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar uji kasus tepi untuk menemukan celah logika sebelum instalasi dinyatakan selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario tamu menginap, hari libur, serta mode liburan (<em>vacation mode</em>)</li>
    <li>Perilaku saat salah satu sensor utama berstatus <code>unavailable</code> atau baterai habis</li>
    <li>Skenario pemadaman listrik dan pemulihan di tengah malam (sinkron dengan <em>power-on state</em>)</li>
    <li>Menjaga kenyamanan penghuni: fitur mematikan otomasi per ruangan lewat tombol/dashboard <em>Guest Mode</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Guest/override mode</em> adalah sakelar bantu virtual (<em>input_boolean</em>) yang menonaktifkan sementara aturan penutupan otomatis ketika ada tamu atau kegiatan khusus rumah tangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel uji 5 kasus tepi: (1) sensor gerak mati/baterai habis → lampu tetap aman dinyalakan manual; (2) tamu menginap → aktifkan <em>Guest Mode</em>; (3) mati lampu → <em>restore</em> sesuai tabel aman; (4) internet mati → otomasi lokal tetap jalan; (5) perubahan jam malam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa <em>Guest Mode</em>, lampu ruang tamu otomatis padam pukul 23.00 saat keluarga masih menerima tamu. Latihan: tuliskan dua kasus tepi berbahaya yang mungkin terjadi pada otomasi pompa air tandon otomatis berbasis sensor pelampung/level.</p>
  <h4>Batas Cakupan</h4><p>Survei psikologis perilaku penghuni jangka panjang dibahas dalam studi ergonomi terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian wajib uji penerimaan pengguna pada Bab 19. Sumber: [S9].</p>
  <h4>Kesalahan umum</h4><p>Membuat aturan otomatis berbasis asumsi jadwal kerja tunggal tanpa memikirkan perubahan rutinitas akhir pekan atau anggota keluarga lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Keamanan Siber Perangkat IoT Rumah Tangga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perlindungan keamanan siber pada instalasi otomasi rumah mengacu ETSI EN 303 645 V3.1.3, PKI Matter, keamanan Zigbee 3.0, serta pengamanan antarmuka fisik.</p>

  <details>
  <summary><h3>A. Ketentuan dasar ETSI EN 303 645 V3.1.3 bagi produk rumah cerdas</h3></summary>
  <p><strong>Catatan:</strong> Standar keamanan siber Eropa untuk menilai kelayakan perangkat IoT konsumen sebelum dipasang di instalasi tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip pokok ETSI EN 303 645 V3.1.3 saat menyeleksi dan mengonfigurasi sakelar, relai, serta jembatan IoT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan kata sandi bawaan universal yang seragam antar-perangkat (<em>no universal default passwords</em>)</li>
    <li>Kewajiban kejelasan masa dukungan pembaruan keamanan (<em>defined support period</em>)</li>
    <li>Adanya mekanisme pelaporan kerentanan terkoordinasi (<em>Coordinated Vulnerability Disclosure</em> / CVD)</li>
    <li>Prinsip <em>isolable</em>: perangkat dapat dipisahkan dari internet tanpa melumpuhkan fungsi sakelar utamanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ETSI EN 303 645 V3.1.3 (diadopsi September 2024) adalah standar acuan keamanan siber perangkat IoT konsumen yang memuat ketentuan perlindungan akses, pembaruan perangkat lunak aman, kerahasiaan data, dan kemudahan isolasi jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membeli perangkat pintar dalam jumlah banyak, periksa tiga informasi pabrikan: (1) apakah tiap unit memiliki kredensial unik; (2) berapa lama masa dukungan keamanan resmi; (3) apakah perangkat tetap bisa dioperasikan lokal bila diputus dari internet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kamera atau jembatan IoT tanpa informasi <em>defined support period</em> dan memakai kata sandi bawaan pabrik <code>admin/admin</code> ditolak dari daftar belanja proyek rumah tinggal. Latihan: audit dua produk smart home pilihan Anda menggunakan empat kriteria ETSI EN 303 645 di atas.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengujian penetrasi aplikasi seluler dan backend cloud pabrikan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan audit keamanan berkala pada Bab 20 Subbab B. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Memakai kata sandi bawaan yang sama pada puluhan perangkat lokal dan panel administrasi Home Assistant.</p>
  </details>

  <details>
  <summary><h3>B. Hierarki PKI Matter: PAA, PAI, DAC, Certificate Declaration, dan CRL</h3></summary>
  <p><strong>Catatan:</strong> Cara Matter membuktikan secara kriptografis bahwa sakelar yang dipasang adalah produk asli dan tersertifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi rantai sertifikat PKI Matter selama proses <em>commissioning</em> dan manfaat daftar pencabutan sertifikat (CRL).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Product Attestation Authority</em> (PAA): <em>root CA</em> yang disetujui CSA dan diterbitkan pada DCL</li>
    <li><em>Product Attestation Intermediate</em> (PAI): CA perantara pabrikan/keluarga produk (wajib CRL sejak Matter v1.3)</li>
    <li><em>Device Attestation Certificate</em> (DAC): sertifikat X.509 v3 unik per perangkat fisik berisi VID/PID</li>
    <li><em>Certificate Declaration</em> (CD) bertanda tangan CSA dan tantangan <em>nonce</em> acak 32 byte saat <em>commissioning</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Device Attestation</em> adalah verifikasi kriptografis oleh <em>Commissioner</em> untuk memastikan perangkat benar-benar memiliki kunci privat unik sesuai rantai sertifikat PAA→PAI→DAC dan telah lulus uji kepatuhan CSA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat <em>commissioning</em>, pahami alur validasi: (1) <em>Commissioner</em> mengirim <em>nonce</em> 32 byte; (2) perangkat menandatangani informasi atestasi; (3) rantai DAC→PAI→PAA diperiksa terhadap DCL dan status CRL; (4) kecocokan VID/PID pada DAC, CD, dan <em>Basic Information Cluster</em> diverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah model sakelar terbukti memalsukan kode sertifikasi atau kunci privatnya bocor, CSA dapat melacak dan mencabut kepercayaannya lewat CRL pada PAI terkait. Latihan: urutkan tiga tingkat sertifikat Matter dari akar kepercayaan hingga unit fisik di dinding.</p>
  <h4>Batas Cakupan</h4><p>Implementasi manajemen HSM (<em>Hardware Security Module</em>) bagi pabrik pembuat perangkat tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mekanisme keamanan di balik proses <em>commissioning</em> QR/NFC Bab 11 Subbab D. Sumber: [S4] [S5].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan kegagalan atestasi sertifikat pada perangkat kloning murah yang tidak terdaftar resmi di DCL.</p>
  </details>

  <details>
  <summary><h3>C. Keamanan penggabungan Zigbee 3.0 (Install Code dan Link Key)</h3></summary>
  <p><strong>Catatan:</strong> Menutup celah keamanan penyadapan saat jendela <em>permit join</em> dibuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur penggabungan perangkat Zigbee 3.0 yang aman menggunakan <em>Install Code</em> serta menutup <em>permit join</em> segera setelah selesai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enkripsi lalu lintas jaringan menggunakan AES-128</li>
    <li>Penggunaan <em>Install Code</em> atau QR unik perangkat untuk membentuk <em>Link Key</em> khusus saat bergabung</li>
    <li>Risiko membiarkan mode <em>permit join</em> terbuka permanen atau memakai <em>well-known default key</em></li>
    <li>Pengamanan fisik akses ke <em>dongle</em> koordinator dan berkas cadangan <em>network key</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Install Code</em> adalah deretan kode acak unik per perangkat yang digunakan untuk menurunkan <em>trust center link key</em> sementara sehingga proses pertukaran kunci jaringan tidak mengandalkan kunci bawaan publik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pairing aman di ZHA/Zigbee2MQTT: (1) gunakan fitur <em>Install Code</em> bila stiker perangkat menyediakannya; (2) buka <em>permit join</em> hanya selama 60–180 detik untuk satu perangkat; (3) pastikan <em>permit join</em> kembali <code>FALSE/Disabled</code> setelah selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: instalatir memindai <em>Install Code</em> pada bodi sakelar baru sebelum menyalakan daya agar perangkat bergabung terenkripsi penuh ke koordinator. Latihan: sebutkan dua risiko apabila <em>permit join</em> Zigbee dibiarkan aktif sepanjang hari di area apartemen padat.</p>
  <h4>Batas Cakupan</h4><p>Analisis kriptanalisis teoretis AES-128 atau serangan <em>side-channel</em> laboratorium tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata cara manajemen jaringan Zigbee pada Bab 10. Sumber: [S8] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menyimpan berkas <em>backup</em> koordinator Zigbee berisi <em>network key</em> terbuka dalam folder bersama tanpa proteksi kata sandi.</p>
  </details>

  <details>
  <summary><h3>D. Pengamanan antarmuka debug fisik (UART, SWD, JTAG)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi perangkat pintar terpasang agar tidak mudah diambil alih lewat akses fisik maupun papan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko antarmuka <em>debug</em> pabrik mengacu ETSI EN 303 645 dan mengamankan perangkat di area publik rumah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh antarmuka <em>debug</em> non-konsumen: <em>test points</em>, pin UART, SWD, dan JTAG</li>
    <li>Mengapa akses fisik ke pin <em>debug</em> dapat membocorkan kunci jaringan atau mengubah <em>firmware</em></li>
    <li>Praktik fisik di rumah: gunakan kotak tanam tertutup/sekrup pengaman untuk sakelar teras dan gerbang luar</li>
    <li>Pencegahan <em>physical reset</em> liar pada perangkat luar ruang (tombol <em>reset</em> tersembunyi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka <em>debug</em> adalah jalur komunikasi tingkat papan elektronik yang dipakai pabrikan saat pengujian/produksi; ETSI EN 303 645 menekankan agar antarmuka tersebut dinonaktifkan atau tidak dapat dieksploitasi tanpa otorisasi pada produk jadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit penempatan fisik: periksa perangkat di luar pagar atau teras yang mudah dijangkau orang asing—pastikan tidak memiliki tombol <em>reset</em> terbuka tanpa kunci serta port USB/UART tidak terekspos.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>smart relay</em> pengontrol motor gerbang ditempatkan di dalam kotak IP65 terkunci di sisi dalam pagar, bukan menempel terbuka di luar dinding. Latihan: identifikasi dua perangkat smart home luar ruang yang paling rentan terhadap manipulasi fisik.</p>
  <h4>Batas Cakupan</h4><p>Teknik <em>hardware reverse engineering</em> dan <em>flash dumping</em> SPI berada di luar lingkup buku instalasi.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan proteksi selungkup IP65/IP54 kotak plafon Bab 6 Subbab D. Sumber: [S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang perangkat pengontrol gerbang atau lampu luar dengan tombol <em>pairing/reset</em> menghadap bebas ke area publik.</p>
  </details>

  <details>
  <summary><h3>E. Prinsip isolasi lokal dari internet eksternal</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi permukaan serangan dengan memutus akses awan bagi perangkat yang tidak memerlukannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kebijakan akses internet minimal bagi perangkat sakelar, relai, dan sensor lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kebutuhan akses: perangkat lokal (Zigbee/Thread) tidak punya alamat IP publik maupun akses langsung ke internet</li>
    <li>Meminimalkan jumlah <em>port forwarding</em> di <em>router</em> rumah (hindari membuka port 8123 Home Assistant langsung ke internet)</li>
    <li>Alternatif aman bila butuh akses jarak jauh: layanan VPN terenkripsi atau terowongan resmi (<em>reverse tunnel</em>)</li>
    <li>Menonaktifkan layanan penemuan tidak perlu seperti UPnP pada perangkat otomasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Attack surface minimization</em> adalah prinsip keamanan untuk mematikan setiap layanan, <em>port</em>, atau jalur internet yang tidak mutlak dibutuhkan oleh fungsi harian perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar izin akses per kategori: Zigbee/Thread → lokal murni; Home Assistant → akses jarak jauh hanya melalui VPN/tunnel terenkripsi dengan autentikasi dua faktor (2FA) aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh sakelar Zigbee dan sensor mmWave di rumah tetap bekerja normal walau modem ISP dimatikan; akses kontrol jarak jauh pemilik memakai VPN pribadi dengan 2FA. Latihan: jelaskan risiko membuka port antarmuka HTTP Home Assistant langsung ke internet publik tanpa enkripsi.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi aturan <em>firewall</em> iptables, pfSense, atau VLAN 802.1Q detail dibahas pada bidang 08 Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan argumen <em>local-first</em> yang diperkenalkan pada Bab 1 Subbab B. Sumber: [S7] [S9].</p>
  <h4>Kesalahan umum</h4><p>Membuka <em>port forwarding</em> langsung ke Home Assistant tanpa SSL/TLS dan tanpa 2FA supaya cepat diakses dari luar rumah.</p>
  </details>

  <details>
  <summary><h3>F. Kebijakan pembaruan keamanan, CVE, dan akhir dukungan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesehatan keamanan jangka panjang tanpa mengorbankan kestabilan sakelar terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan alur pemantauan celah keamanan serta rencana penggantian perangkat yang telah habis masa dukungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan antara pembaruan fitur biasa vs <em>security patch</em> kritis</li>
    <li>Pemeriksaan pengumuman celah (<em>security advisory</em>) untuk Home Assistant dan <em>add-on</em></li>
    <li>Pencatatan tanggal <em>end-of-support</em> perangkat bernilai tinggi dalam inventaris <em>as-built</em></li>
    <li>Tindakan mitigasi bila perangkat lawas berhenti menerima pembaruan: isolasi ketat ke lokal tanpa internet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Coordinated Vulnerability Disclosure</em> (CVD) adalah proses resmi ketika peneliti melaporkan celah keamanan kepada pabrikan agar diperbaiki sebelum dipublikasikan secara luas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus audit triwulanan: (1) cek catatan keamanan rilis Home Assistant/Zigbee2MQTT; (2) lakukan <em>backup</em>; (3) terapkan <em>security patch</em> pada <em>add-on</em> dan sistem operasi; (4) verifikasi seluruh sakelar dan automasi tetap berjalan normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah <em>smart plug</em> Wi-Fi lama yang tidak lagi menerima <em>patch</em> keamanan sejak 3 tahun lalu dipindahkan ke mode lokal murni (atau diganti bertahap) alih-alih tetap tersambung ke layanan awan vendor. Latihan: susun jadwal pembaruan keamanan realistis untuk instalasi rumah 25 perangkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas manajemen SOC perusahaan maupun kerangka kepatuhan ISO/IEC 27001 organisasi.</p>
  <h4>Keterkaitan</h4><p>Diteruskan menjadi bagian audit siklus hidup tahunan di Bab 20 Subbab B. Sumber: [S7] [S9].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan Home Assistant berjalan pada versi 2–3 tahun lalu tanpa pernah menambal celah autentikasi yang telah diumumkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Perancangan Sistem Terpadu dan Studi Kasus Rumah Tinggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh prinsip kelistrikan, pemilihan protokol, sensor, dan keamanan dalam satu metode perancangan proyek rumah tinggal dua lantai yang utuh.</p>

  <details>
  <summary><h3>A. Pemetaan kebutuhan ruang ke daftar perangkat (BOM teknis)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kebiasaan penghuni dan kondisi dinding menjadi spesifikasi barang yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun <em>Bill of Materials</em> (BOM) teknis lengkap untuk rumah tinggal dua lantai berdasarkan audit kondisi kabel dan jenis beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengumpulan data awal: ketersediaan kawat netral, kedalaman <em>inbow dos</em>, daya beban tiap titik, dan posisi AP Wi-Fi</li>
    <li>Format BOM teknis: Ruang | Fungsi | Protokol | Topologi Daya | Rating Beban | Proteksi Tambahan</li>
    <li>Penambahan cadangan suku cadang (<em>spare</em> 5–10%) untuk sakelar/sensor kritis</li>
    <li>Pencantuman tautan <em>datasheet</em> dan nomor model resmi agar tidak salah substitusi saat pembelian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Technical Bill of Materials</em> (BOM) adalah daftar terstruktur seluruh komponen perangkat keras, konektor bantu, kapasitor <em>bypass</em>, kontaktor, dan adaptor radio lengkap dengan parameter keselamatannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang tabel pemetaan tiap lantai terlebih dahulu: pastikan jumlah <em>router</em> Zigbee/Thread merata, setiap beban induktif/daya tinggi telah diberi kontaktor, dan semua kotak dinding teridentifikasi netral atau <em>no-neutral</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ruang tamu rumah tipe 90 dua lantai tercantum 1 <em>smart switch</em> 3-gang Zigbee netral (ZR), 1 sensor hibrida PIR+mmWave plafon, dan 1 kotak <em>junction</em> cadangan. Latihan: lengkapi BOM untuk dapur dan kamar mandi lantai 1 dengan memperhatikan kode IP.</p>
  <h4>Batas Cakupan</h4><p>Rencana anggaran biaya (RAB) harga pasar dinamis lintas kota tidak dibakukan sebagai angka tetap.</p>
  <h4>Keterkaitan</h4><p>Menggunakan seluruh kriteria seleksi dari Bab 4 hingga Bab 14. Sumber: [S1] [S2] [S8].</p>
  <h4>Kesalahan umum</h4><p>Memesan perangkat hanya berdasarkan jumlah tombol fisik di rumah tanpa memverifikasi kedalaman kotak dan jenis beban LED.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan daya siaga total dan dampak energi tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya operasional listrik tak kasatmata (<em>vampire load</em>) dari sistem otomasi itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung agregat konsumsi daya siaga seluruh perangkat cerdas serta membandingkannya terhadap potensi penghematan energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap daya siaga: sakelar pintar, relai mikro/DIN, TBR/koordinator, server mini PC, dan sensor mmWave kontinu</li>
    <li>Rumus energi tahunan $E_{\text{siaga}} = (\sum P_i) \cdot 8{,}76\,\text{kWh/tahun}$ per watt kontinu</li>
    <li>Evaluasi titik impas energi: apakah energi yang dihemat dari mematikan lampu/AC melampaui konsumsi siaga sistem</li>
    <li>Pemilihan perangkat hemat daya (Zigbee/Thread + mini PC efisien) untuk menjaga <em>overhead</em> rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Standby energy overhead</em> adalah total energi listrik kontinu yang dikonsumsi oleh perangkat keras otomasi rumah itu sendiri selama 24 jam sehari sepanjang tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh perhitungan: 15 sakelar Zigbee (0,25 W) + 3 relai DIN (0,6 W) + 3 mmWave USB (0,6 W) + mini PC + koordinator (10 W) = 17,35 W kontinu → $17{,}35 \times 8{,}76 \approx 152\,\text{kWh/tahun}$. Bandingkan dengan penghematan AC 1 PK (750 W) yang dimatikan otomatis 2 jam lebih cepat per hari ($\approx 547{,}5\,\text{kWh/tahun}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek yang seluruhnya memakai sakelar Wi-Fi boros (0,9 W) plus server PC desktop tua (45 W) menghabiskan >500 kWh/tahun hanya untuk siaga. Latihan: hitung selisih energi tahunan antara arsitektur berbasis mini PC 8 W + Zigbee dibanding PC 40 W + Wi-Fi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan variabel perubahan tarif listrik bersubsidi/non-subsidi multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip efisiensi energi PUIL 2020 Bagian 8-1. Sumber: [S1] [S8].</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem rumah cerdas pasti hemat listrik tanpa menghitung beban siaga server dan puluhan perangkat Wi-Fi selalu aktif.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus skema hibrida: neutral, no-neutral, dan rel DIN</h3></summary>
  <p><strong>Catatan:</strong> Contoh integrasi realistis pada rumah renovasi yang memadukan tiga topologi sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pembagian topologi hibrida pada sebuah rumah tinggal dua lantai tanpa memaksakan satu pendekatan seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lantai 1 (renovasi plafon <em>gypsum</em>): sakelar netral L–N–L1 Zigbee sebagai tulang punggung <em>router</em> jala</li>
    <li>Dinding batu alam ruang tamu (tanpa jalur netral): sakelar <em>no-neutral</em> Zigbee + kapasitor <em>bypass</em> X2 di lampu</li>
    <li>Panel distribusi PHB: <em>smart relay</em> DIN + kontaktor AC-1 untuk <em>water heater</em> dan pompa, serta CT clamp monitoring</li>
    <li>Area tambahan baru: <em>smart plug</em> dan sensor <em>Matter over Thread</em> dengan TBR di kedua lantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur hibrida memaksimalkan keandalan dan efisiensi biaya dengan menerapkan topologi listrik yang paling sesuai untuk kondisi fisik setiap titik dinding atau panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi koeksistensi skema hibrida: (1) pastikan seluruh <em>router</em> Zigbee cukup menutup area sakelar <em>no-neutral</em>; (2) alokasikan kanal Wi-Fi 1/6, Zigbee 15, Thread 25; (3) dokumentasikan semua MCB dan RCD pengaman hulu tiap kelompok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkat kombinasi tersebut, pemilik tidak perlu membobok dinding batu alam mahal namun tetap memperoleh jaringan jala Zigbee yang rapat di seluruh rumah. Latihan: gambar diagram blok satu halaman yang memperlihatkan ketiga zona topologi pada studi kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain instalasi <em>three-phase</em> bangunan komersial besar (Buku 13–14).</p>
  <h4>Keterkaitan</h4><p>Merangkum sinergi Bab 4, 5, 6, 8, 10, 11, dan 12 dalam satu proyek utuh. Sumber: [S1] [S6] [S8] [S13].</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pemakaian satu merek/topologi tunggal walau kondisi dinding dan jenis beban antar-ruangan sangat berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Validasi kapasitas jaringan radio dan cakupan sensor pada denah</h3></summary>
  <p><strong>Catatan:</strong> Menandai posisi perangkat jaringan, antena, dan sudut deteksi sensor di atas denah rumah sebelum pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi potensi titik lemah sinyal RF dan titik buta sensor pada gambar denah lantai 1 dan lantai 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan dinding beton bertulang, pelat logam dapur/panel, dan posisi lemari besar</li>
    <li>Pemeriksaan radius jangkauan sensor PIR/mmWave agar menutupi pintu masuk serta area duduk</li>
    <li>Jalur ekstensi kabel USB koordinator Zigbee/Thread dari lemari server ke area terbuka</li>
    <li>Rencana penempatan titik uji kuat sinyal (LQI/RSSI) selama pra-komisioning</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta liputan konseptual memetakan sebaran simpul <em>router</em> dan sudut kerucut sensor pada denah arsitektur untuk menekan biaya koreksi ulang setelah penanaman fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan silang di denah: setiap <em>end device</em> baterai sebaiknya berjarak maksimal 1 dinding beton dari minimal 2 <em>router</em> AC berbeda, dan tidak ada sensor mmWave yang menghadap langsung ke pintu kamar mandi terbuka atau kipas angin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemindahan lokasi server mini PC 1,5 meter keluar dari lemari rak logam meningkatkan stabilitas komunikasi ke lantai atas tanpa perlu membeli <em>repeater</em> tambahan. Latihan: tandai lokasi rawan redaman RF pada denah rumah tipe 90 standar.</p>
  <h4>Batas Cakupan</h4><p>Simulasi propagasi radio 3D <em>ray-tracing</em> profesional tidak disyaratkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan eksekusi pemasangan Bab 19. Sumber: [S8] [S12].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan server Home Assistant dan seluruh <em>dongle</em> radio di dalam rak tertutup di bawah tangga beton dekat panel listrik utama.</p>
  </details>

  <details>
  <summary><h3>E. Penyusunan berkas as-built dan panduan pemilik rumah</h3></summary>
  <p><strong>Catatan:</strong> Dokumen serah terima yang memastikan sistem tetap aman dikelola meski teknisi awal tidak lagi bertugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur paket dokumentasi <em>as-built</em> lengkap yang mencakup aspek kelistrikan, kode QR, dan pemulihan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lampiran 1: denah lokasi fisik seluruh <em>smart switch</em>, relai plafon, kapasitor <em>bypass</em>, dan sensor</li>
    <li>Lampiran 2: tabel pemetaan MCB/RCD ↔ grup beban ↔ entitas Home Assistant</li>
    <li>Lampiran 3: arsip cetak kode QR Matter, <em>Install Code</em> Zigbee, dan kredensial darurat</li>
    <li>Lampiran 4: panduan cepat 1 halaman bagi penghuni (cara matikan otomasi, <em>reset</em> aman, nomor kontak teknisi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Paket serah terima <em>as-built</em> mengubah instalasi rumah cerdas dari proyek eksperimen pribadi menjadi aset bangunan terdokumentasi yang aman dipelihara jangka panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kelengkapan berkas: minta satu pihak ketiga yang tidak ikut merakit untuk mencari posisi fisik relai plafon dapur dan sakelar MCB pemanas air hanya dengan membaca dokumen <em>as-built</em> tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2 tahun setelah instalasi, teknisi baru langsung menemukan posisi kapasitor <em>bypass</em> ruang tamu dan kode QR Matter asli tanpa menebak-nebak atau membongkar seluruh plafon. Latihan: buat daftar isi 6 butir untuk paket <em>as-built</em> rumah tinggal.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum serah terima konstruksi komersial FIDIC atau kontrak tender berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan rangkaian dokumentasi sejak Bab 3 Subbab E dan mendukung pemeliharaan Bab 20. Sumber: [S1] [S4] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan rumah cerdas tanpa catatan lokasi relai tersembunyi dan tanpa menyerahkan akses administrator utama kepada pemilik rumah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Pengujian, Komisioning, dan Pemecahan Masalah Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun urutan komisioning terstruktur dari pengujian elektrikal hingga logika IoT, serta metode sistematis untuk mendiagnosis masalah umum lapangan.</p>

  <details>
  <summary><h3>A. Daftar periksa komisioning bertahap (elektrikal lalu IoT)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keselamatan listrik dasar tuntas sebelum mulai menguji protokol nirkabel dan aturan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan prosedur komisioning tiga tahap secara berurutan agar sumber masalah mudah diisolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (Elektrikal): kekencangan terminal, uji kontinuitas/tahanan beban, verifikasi MCB/RCD <em>TEST</em></li>
    <li>Tahap 2 (Fungsional Lokal): uji tombol fisik seluruh sakelar/relai sebelum <em>pairing</em> apa pun</li>
    <li>Tahap 3 (Integrasi &amp; Logika): <em>pairing</em> ke Home Assistant, penamaan entitas, uji otomasi dan <em>binding</em></li>
    <li>Pencatatan status lulus/gagal pada lembar uji per ruangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Staged commissioning</em> memisahkan verifikasi lapisan daya 230 V dari lapisan radio dan perangkat lunak sehingga bila lampu gagal menyala, teknisi segera tahu apakah penyebabnya pengawatan atau konfigurasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah melewati Tahap 2: apabila lampu tidak dapat dinyalakan dengan menekan tombol fisik sakelar tepat setelah MCB dinaikkan, hentikan proses <em>pairing</em> dan periksa kembali pengawatan L–N–L1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat komisioning lantai 2, uji fisik Tahap 2 langsung mengungkap satu sakelar 2-gang tertukar kabel L1 dan L2 sebelum satu pun aturan otomasi dibuat. Latihan: buat lembar uji komisioning 6 kolom untuk satu kamar tidur lengkap.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kelayakan instalasi resmi lembaga inspeksi teknik (LIT/SLO) tetap mengacu regulasi ketenagalistrikan nasional.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti verifikasi pra-pasang Bab 3. Sumber: [S1] [S9].</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan <em>pairing</em> dan menulis automasi rumit padahal pengawatan fisik sakelar belum diuji satu kali pun.</p>
  </details>

  <details>
  <summary><h3>B. Diagnosis lampu berkedip, ghosting, dan relay sticking</h3></summary>
  <p><strong>Catatan:</strong> Panduan pemecahan masalah gangguan listrik fisik pada sakelar pintar dan relai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala kegagalan fisik akibat arus bocor beban, ketidakcocokan <em>driver</em> LED, maupun <em>contact welding</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah diagnosis <em>LED ghosting/flicker</em> pada sakelar <em>no-neutral</em> (uji beban sementara vs pemasangan kapasitor X2)</li>
    <li>Gejala <em>relay sticking</em> (status aplikasi menunjukkan OFF namun lampu tetap menyala penuh; ketukan ringan sempat melepas)</li>
    <li>Penyebab relai pintar <em>reboot</em> sesaat saat mematikan beban induktif (indikasi perlu <em>RC snubber</em> atau kontaktor)</li>
    <li>Kapan perangkat wajib diganti dan tidak boleh dipaksa beroperasi kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Relay sticking</em> adalah macetnya kontak mekanis relai dalam posisi tertutup akibat pengelasan mikro dari lonjakan <em>inrush</em> atau busur listrik beban induktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon diagnosis singkat: lampu menyala <strong>redup/berkedip</strong> saat OFF → cek arus bocor <em>no-neutral</em> / kapasitor <em>bypass</em> / <em>snubber</em>; lampu menyala <strong>terang penuh</strong> meski status relai OFF → curigai <em>contact welding</em> (ganti modul dan evaluasi beban <em>inrush</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah mengganti bohlam LED ruang kerja dengan 8 panel <em>downlight</em> besar, relai 5 A menempel ON terus; perbaikan tuntas dengan mengganti modul ke rating lebih tinggi atau menambahkan kontaktor bantu. Latihan: urutkan 3 langkah pemeriksaan saat <em>smart switch</em> mengeluarkan bunyi mendengung halus.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan tingkat komponen papan PCB relai (menyolder ulang triac/relai mikro) tidak direkomendasikan untuk keselamatan instalasi tetap.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung ke teori Bab 5 (arus bocor) dan Bab 7 (<em>inrush/snubber</em>). Sumber: [S11] [S13].</p>
  <h4>Kesalahan umum</h4><p>Menaikkan nilai kapasitor <em>bypass</em> sembarangan tanpa memperhatikan rating tegangan X2 atau beban lampu.</p>
  </details>

  <details>
  <summary><h3>C. Analisis latensi dan perangkat unavailable pada jaringan jala</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi penyebab komunikasi terputus pada Zigbee 3.0 maupun Matter over Thread.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan indikator kualitas sinyal, peta topologi, dan log integrasi guna memperbaiki simpul yang sering <em>offline</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi <em>Link Quality Indicator</em> (LQI) dan peta jala di ZHA/Zigbee2MQTT</li>
    <li>Cek interferensi kanal 2,4 GHz dan posisi <em>dongle</em> USB terhadap port USB 3.0</li>
    <li>Pemeriksaan <em>router</em> induk: apakah ada <em>smart plug</em> atau sakelar AC yang dimatikan secara manual</li>
    <li>Identifikasi masalah baterai lemah (tegangan <2,8 V pada sel koin CR2032 saat beban dingin)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta jaringan jala (<em>mesh network map</em>) menampilkan relasi induk–anak dan kekuatan tautan relatif antar-simpul sehingga area 'yatim' tanpa penguat <em>router</em> mudah ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan isolasi gangguan: (1) pastikan perangkat bermasalah tunggal atau massal; (2) bila massal → periksa server, adaptor USB, atau kanal Wi-Fi; (3) bila tunggal → periksa baterai, halangan logam baru, atau <em>router</em> terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 sensor jendela mendadak berstatus <em>unavailable</em> setiap malam; peta jala memperlihatkan semuanya bergantung pada satu <em>smart plug</em> ruang tamu yang ternyata dicabut penghuni setiap tidur. Latihan: jelaskan langkah perbaikan jangka panjang untuk masalah tersebut.</p>
  <h4>Batas Cakupan</h4><p>Penangkapan paket mentah (<em>packet sniffing</em> Wireshark 802.15.4) tingkat pengembang hanya digunakan untuk kasus khusus.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pengetahuan Bab 10 (Zigbee) dan Bab 12 (Thread). Sumber: [S8] [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>reset</em> dan <em>re-pairing</em> sensor berulang kali padahal masalah utamanya adalah ketiadaan <em>router</em> stabil atau baterai sudah aus.</p>
  </details>

  <details>
  <summary><h3>D. Uji simulasi pemadaman listrik dan pemulihan state</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi perilaku seluruh instalasi pintar ketika listrik PLN padam dan hidup kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji <em>blackout</em> terkendali guna mendeteksi <em>boot storm</em>, perubahan status tak aman, maupun kegagalan sambung ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemutusan MCB utama selama 2–5 menit saat server/UPS tetap menyala maupun saat keduanya ikut mati</li>
    <li>Pencatatan urutan pulih: <em>router</em> Wi-Fi, TBR, <em>Matter Server</em>, Zigbee2MQTT, lalu perangkat lapangan</li>
    <li>Verifikasi seluruh <em>power-on state</em> (lampu kamar tetap OFF, pemanas air tetap OFF)</li>
    <li>Evaluasi perilaku otomasi yang tertunda selama pemadaman agar tidak memicu aksi aneh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Blackout recovery test</em> adalah simulasi terencana gangguan suplai listrik rumah untuk membuktikan keamanan <em>power-on behavior</em> serta ketahanan sistem membangun kembali komunikasi lokal tanpa campur tangan teknisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua tahap: (1) matikan MCB satu grup penerangan 1 menit → nyalakan lagi, pastikan lampu sesuai kebijakan <em>power-on</em>; (2) simulasikan <em>restart</em> server Home Assistant dan uji kendali fisik sakelar dinding (<em>failsafe manual</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji pemadaman mengungkap satu relai pemanas air masih tersetel <em>Restore Last State</em> sehingga otomatis menyala kembali padahal penghuni sudah pergi saat mati lampu; setelan segera diubah ke <em>Always OFF</em>. Latihan: susun daftar 4 parameter keberhasilan uji pemulihan pasca-pemadaman.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengujian perpindahan <em>Automatic Transfer Switch</em> (ATS) genset daya besar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menguji langsung kebijakan <em>power-on</em> Bab 6 Subbab E dan <em>boot storm</em> Bab 9 Subbab D. Sumber: [S3] [S9] [S10].</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan instalasi kepada pemilik rumah tanpa pernah menguji satu kali pun apa yang terjadi bila listrik PLN padam.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur penyerahan dan pelatihan singkat penghuni rumah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penghuni non-teknis merasa nyaman, aman, dan berdaya menggunakan rumah cerdasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan sesi serah terima praktis yang fokus pada kontrol harian, tombol darurat, dan pemeliharaan ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Demonstrasi operasi manual sakelar fisik dan <em>Guest Mode</em> untuk menonaktifkan otomasi sementara</li>
    <li>Penjelasan lokasi fisik MCB/RCD utama, server mini PC, serta letak dokumen <em>as-built</em></li>
    <li>Pelatihan mengganti baterai sensor nirkabel dengan aman tanpa merusak klip pengunci</li>
    <li>Penetapan alur kontak dukungan dan batas hal yang tidak boleh diubah sendiri (mis. reset koordinator)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>User handover</em> yang efektif meminimalkan stres operasional dan mencegah panggilan servis berulang akibat salah tekan pengaturan atau penghapusan perangkat tidak sengaja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan lembar panduan satu halaman tahan air di dekat panel/meja kerja yang memuat: (1) lokasi tombol <em>override</em>; (2) arti warna LED indikator status server/koordinator; (3) prosedur <em>restart</em> aman Home Assistant.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah diberikan demonstrasi <em>Guest Mode</em> dan penjelasan singkat <em>power-on state</em>, penghuni tidak lagi panik saat mengadakan acara keluarga malam hari atau setelah listrik padam. Latihan: tuliskan 5 poin terpenting dalam panduan cepat satu halaman untuk keluarga penghuni.</p>
  <h4>Batas Cakupan</h4><p>Pelatihan pemrograman YAML tingkat pengembang bukan bagian dari sesi penghuni umum.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus implementasi sebelum memasuki tahap pemeliharaan panjang Bab 20. Sumber: [S7] [S9].</p>
  <h4>Kesalahan umum</h4><p>Menyimpan akun pemilik utama (<em>Owner</em>) Home Assistant hanya pada email pribadi teknisi sehingga pemilik rumah terkunci di sistemnya sendiri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Pemeliharaan Jangka Panjang, Siklus Hidup, dan Evolusi Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas perawatan fisik dan digital tahunan, audit siklus hidup <em>firmware</em>, migrasi ekosistem tanpa membobok dinding, serta kesiapan integrasi energi rumah masa depan.</p>

  <details>
  <summary><h3>A. Jadwal inspeksi terminal termal dan penggantian baterai berkala</h3></summary>
  <p><strong>Catatan:</strong> Perawatan preventif untuk menjaga sambungan listrik tetap dingin dan sensor nirkabel tetap akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalender pemeliharaan tahunan dan semesteran bagi perangkat aktif di panel maupun ruangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi visual dan termografi ringan (atau cek suhu sentuh aman non-kontak) pada relai panel dan kontaktor tiap 12 bulan</li>
    <li>Pengujian rutin tombol <em>TEST</em> RCD/ELCB untuk memastikan proteksi keselamatan tetap aktif</li>
    <li>Strategi penggantian baterai proaktif (saat tegangan/level laporan turun ke 20–25%, bukan menunggu mati total)</li>
    <li>Pembersihan debu tipis pada ventilasi mini PC, lensa PIR, dan permukaan kotak panel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Preventive maintenance</em> pada instalasi rumah cerdas mencegah gangguan mendadak akibat pelonggaran terminal sekrup oleh siklus panas–dingin maupun kebocoran cairan baterai pada sensor lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jadwal sederhana: bulanan (cek notifikasi <em>backup</em> &amp; baterai <25%), semesteran (uji tombol <em>TEST</em> RCD &amp; bersihkan ventilasi server), tahunan (inspeksi panas panel PHB/kontaktor &amp; <em>restore drill</em> cadangan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi termal tahunan dengan termometer inframerah menemukan terminal kontaktor <em>water heater</em> 18 °C lebih panas dibanding terminal sebelahnya akibat sekrup sedikit kendur; pengencangan ulang mencegah kerusakan terminal. Latihan: buat tabel jadwal pemeliharaan tahunan 4 baris untuk instalasi rumah 2 lantai.</p>
  <h4>Batas Cakupan</h4><p>Standar inspeksi termografi tegangan tinggi utilitas (NFPA 70B industri penuh) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi keamanan panel Bab 8 dan <em>backup</em> Bab 15 Subbab F. Sumber: [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menunggu seluruh sensor baterai habis total dan menyebabkan kebocoran asam/oksida yang merusak pegas kontak baterai.</p>
  </details>

  <details>
  <summary><h3>B. Audit berkala sertifikat, dukungan firmware, dan keamanan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tahunan terhadap status dukungan pabrikan serta pemutakhiran sistem kendali lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi perangkat yang memasuki akhir masa dukungan (<em>end-of-support</em>) dan menentukan tindakan mitigasi terukur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan pembaruan keamanan Home Assistant, OS, broker Mosquitto, Zigbee2MQTT, dan <em>Matter Server</em></li>
    <li>Audit ulang daftar perangkat yang terhubung ke internet eksternal dan pencabutan akses yang tidak perlu</li>
    <li>Peninjauan masa berlaku sertifikasi serta pembaruan CRL/DCL pada perangkat Matter</li>
    <li>Rencana penggantian terencana (<em>lifecycle replacement</em>) untuk sakelar Wi-Fi lawas berumur 4–6 tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Lifecycle security audit</em> menjaga agar instalasi rumah cerdas yang dirancang bertahan belasan tahun tetap terlindung dari kerentanan perangkat lunak baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan evaluasi tahunan 4 langkah: (1) perbarui inventaris versi <em>firmware</em> di catatan <em>as-built</em>; (2) tandai perangkat yang sudah >2 tahun tanpa pembaruan keamanan; (3) pastikan akses jarak jauh masih terenkripsi dengan 2FA; (4) jadwalkan pembaruan bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit tahunan mengungkap 2 <em>smart plug</em> Wi-Fi lama berhenti didukung vendor sehingga dipindahkan ke mode lokal murni (atau diganti dengan unit Matter/Zigbee baru). Latihan: tentukan tiga tanda bahwa sebuah perangkat IoT rumah tangga layak dipensiunkan.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum pembuangan limbah elektronik (<em>e-waste</em>) bervariasi menurut peraturan daerah setempat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip keamanan ETSI EN 303 645 dari Bab 17. Sumber: [S5] [S7].</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan sakelar pintar seperti sakelar mekanis biasa yang dipasang lalu tidak pernah ditinjau keamanan atau suhu kerjanya selama 10 tahun.</p>
  </details>

  <details>
  <summary><h3>C. Migrasi ekosistem lama ke Matter tanpa mengganti kabel dinding</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan standar kabel netral dan <em>bridge</em> untuk memperpanjang umur pakai infrastruktur bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan transisi bertahap menuju perangkat <em>Matter over Thread</em> atau <em>Matter over Wi-Fi</em> secara ekonomis dan minim gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai strategis infrastruktur kabel (L–N–L1 dan <em>inbow dos</em> dalam) yang tetap relevan lintas generasi protokol</li>
    <li>Strategi penggantian bertahap (<em>replace-on-failure</em>): hanya ganti perangkat lama ke Matter saat rusak</li>
    <li>Penggunaan <em>Matter Bridge</em> sebagai jembatan transisi agar perangkat Zigbee eksisting tetap berguna</li>
    <li>Pencegahan <em>vendor lock-in</em> dengan selalu menyimpan dokumentasi lokal terbuka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Replace-on-failure migration</em> adalah pendekatan hemat biaya yang mengganti perangkat lama menuju standar baru hanya ketika terjadi kegagalan perangkat keras, sementara sistem lama tetap berjalan melalui jembatan lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan jalur evolusi 5 tahun: pertahankan kabel eksisting → jaga satu pengendali lokal agnostik protokol (Home Assistant) → tambahkan TBR Thread 1.4 terpadu → ganti modul rusak dengan perangkat bersertifikasi Matter atau Zigbee 3.0 terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika satu sakelar Wi-Fi lama di kamar tidur rusak setelah 4 tahun, teknisi langsung menggantinya dengan sakelar <em>Matter over Thread</em> memanfaatkan kabel netral yang sudah tersedia sejak awal tanpa membobok cat dinding. Latihan: uraikan mengapa strategi <em>replace-on-failure</em> lebih bijak daripada mengganti 20 sakelar sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Prediksi komersial pangsa pasar merek smart home tertentu di masa depan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali rekomendasi <em>future-proofing</em> Bab 1 Subbab E dan <em>Matter Bridge</em> Bab 11 Subbab E. Sumber: [S4] [S6] [S14].</p>
  <h4>Kesalahan umum</h4><p>Menyetujui penawaran proyek yang seluruhnya bergantung pada protokol tertutup satu merek tanpa opsi kendali lokal.</p>
  </details>

  <details>
  <summary><h3>D. Kesiapan ekspansi energi rumah: PV surya, baterai, dan EV</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fondasi instalasi pintar saat ini dengan perangkat manajemen energi Matter 1.4/1.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempersiapkan ruang panel, pengukuran energi, dan arsitektur logika bagi penambahan panel surya, penyimpanan baterai, serta pengisi kendaraan listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan perangkat energi baru pada Matter 1.4/1.5 (surya, baterai, <em>heat pump</em>, pemanas air, tarif energi, EV bi-directional)</li>
    <li>Keterkaitan instalasi prosumer tegangan rendah dengan SNI 0225:2020 Bagian 8-2</li>
    <li>Penyediaan ruang cadangan (<em>spare ways</em>) di panel PHB untuk pemutus PV/EV dan pengukur CT baru</li>
    <li>Contoh skenario optimasi: menyalakan <em>water heater</em> otomatis saat produksi surya berlebih (<em>excess solar</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Home Energy Management System</em> (HEMS) menyatukan pemantauan produksi/konsumsi energi dan perangkat pengatur beban guna memaksimalkan pemakaian mandiri energi terbarukan serta menekan biaya tagihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan desain panel awal menyisakan minimal 20–30% ruang rel DIN kosong serta jalur pipa konduit cadangan menuju atap (PV) dan garasi (pengisi EV) dengan jalur sinyal/Ethernet pendamping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah yang telah memasang CT clamp panel utama dan relai kontaktor pemanas air dapat langsung menerapkan logika <em>excess solar diversion</em> begitu sistem PV atap ditambahkan 2 tahun kemudian. Latihan: sebutkan dua komponen persiapan fisik di panel PHB saat membangun rumah yang berencana memasang pengisi EV di masa depan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail desain <em>string</em> inverter PV, proteksi DC surya, serta spesifikasi lengkap SPKL (Bagian 5-514/7-722) dibahas dalam buku khusus energi terbarukan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung efisiensi energi SNI 0225:2020 Bagian 8-1/8-2 dan <em>load shedding</em> Bab 16 Subbab C. Sumber: [S1] [S4] [S14].</p>
  <h4>Kesalahan umum</h4><p>Memenuhi 100% isi panel distribusi utama untuk lampu pintar sehingga tidak tersisa ruang untuk pengaman PV surya atau pengisi kendaraan listrik.</p>
  </details>

  <details>
  <summary><h3>E. Etika privasi data hunian dan kepemilikan lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga batas privasi anggota keluarga dari perekaman pola kehadiran dan kebocoran data rumah tangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan prinsip pengumpulan dan retensi data minimal agar sensor otomasi tidak berubah menjadi alat pengawasan invasif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensitivitas data keberadaan: riwayat mmWave, buka-tutup pintu, dan pola listrik dapat mengungkap kapan rumah kosong</li>
    <li>Keunggulan pemrosesan lokal murni tanpa mengunggah riwayat aktivitas hunian ke pihak ketiga</li>
    <li>Penetapan masa simpan (<em>retention period</em>) log <em>recorder</em> yang wajar (mis. 7–30 hari data mentah)</li>
    <li>Transparansi dan persetujuan penghuni rumah terkait lokasi sensor kehadiran dan kamera</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Data minimization</em> berarti hanya mengumpulkan dan menyimpan data sensor yang benar-benar diperlukan untuk menjalankan fungsi otomasi atau pemantauan energi dalam durasi sesingkat mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan kebijakan privasi rumah: (1) simpan seluruh riwayat sensor lokal di SSD rumah; (2) atur <code>purge_keep_days</code> basis data secukupnya (mis. 14 hari) dan hanya simpan statistik jangka panjang agregat energi; (3) beri tahu seluruh penghuni serta tamu mengenai keberadaan sensor kamera bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang tidur tamu tidak dipasang sensor kamera atau perekam suara; cukup sakelar pintar lokal dan sensor suhu/lux yang tidak melanggar kenyamanan privasi tamu. Latihan: tentukan durasi retensi data yang ideal untuk (a) log gerakan pintu per detik dan (b) total konsumsi kWh harian rumah.</p>
  <h4>Batas Cakupan</h4><p>Aspek legislasi perlindungan data pribadi tingkat korporasi komersial tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian buku dengan mengaitkan kembali aspek keamanan lokal Bab 17. Sumber: [S7] [S9].</p>
  <h4>Kesalahan umum</h4><p>Merekam dan menyimpan riwayat detail setiap gerakan penghuni serta menyinkronkannya ke layanan penyimpanan awan publik tanpa enkripsi maupun persetujuan keluarga.</p>
  </details>

</details>

<h2>Daftar Pustaka &amp; Sumber Primer</h2>
<ul>
  <li><strong>[S1]</strong> BSN (2020). SNI 0225:2020 — Persyaratan Umum Instalasi Listrik 2020 (PUIL 2020), termasuk Bagian 1, 4, 5-53, 8-1, dan 8-2. Wajib berdasarkan Permen ESDM Nomor 7 Tahun 2021. https://www.iahe.or.id/home/materi/download/1653300046.pdf</li>
  <li><strong>[S2]</strong> IEC / CENELEC (2022). EN IEC 60669-2-1:2022 (IEC 60669-2-1:2021 Ed. 5 + A11:2022) — Switches for household and similar fixed electrical installations, Part 2-1: Electronic control devices. https://standards.iteh.ai/catalog/standards/clc/fe390ea2-e076-492e-bf97-04e39b709a6b/en-iec-60669-2-1-2022</li>
  <li><strong>[S3]</strong> IEC / CENELEC (2016/2022). EN 60730-1:2016 (IEC 60730-1:2013/2022) — Automatic electrical controls, Part 1: General requirements. https://standards.iteh.ai/catalog/standards/clc/09709e77-c40c-40aa-950d-28ddae4951cb/en-60730-1-2016</li>
  <li><strong>[S4]</strong> Connectivity Standards Alliance (2024–2026). Matter Core Specification v1.4, v1.5, v1.6.1, Application Clusters, dan Device Type Library. https://csa-iot.org/developer-resource/specifications-download-request/</li>
  <li><strong>[S5]</strong> Connectivity Standards Alliance / Build with Matter (2025). Matter Device Attestation PKI: PAA, PAI, DAC, Certificate Declaration, dan CRL. https://handbook.buildwithmatter.com/how-it-works/attestation/</li>
  <li><strong>[S6]</strong> Thread Group (2024). Thread 1.4 Features White Paper — Thread Credentials Sharing (ePSKc), NAT64/DNS64, dan Thread-over-Infrastructure. https://www.threadgroup.org/Portals/0/Documents/Thread_1.4_Features_White_Paper_September_2024.pdf</li>
  <li><strong>[S7]</strong> ETSI (2024). ETSI EN 303 645 V3.1.3 (2024-09) — Cyber Security for Consumer Internet of Things: Baseline Requirements. https://www.etsi.org/deliver/etsi_en/303600_303699/303645/03.01.03_60/en_303645v030103p.pdf</li>
  <li><strong>[S8]</strong> EpiSensor (2026) &amp; Digi International. Spesifikasi teknis Zigbee 3.0 / IEEE 802.15.4: pita 2,4 GHz, kanal 11–26, 250 kbit/s, AES-128, topologi ZC/ZR/ZED, dan ZCL. https://episensor.com/knowledge-base/what-is-zigbee</li>
  <li><strong>[S9]</strong> Home Assistant Documentation (2026). Zigbee Home Automation (ZHA) Integration &amp; Zigbee2MQTT Integration Guide (MQTT 5, discovery, availability). https://www.home-assistant.io/integrations/zha/</li>
  <li><strong>[S10]</strong> HomeAssistantHQ (2026). Zigbee2MQTT Home Assistant Architecture: Mosquitto MQTT 5 broker, adapter zStack/EmberZNet, availability timeout, dan backup coordinator. https://homeassistanthq.com/posts/zigbee2mqtt-home-assistant/</li>
  <li><strong>[S11]</strong> VIOX &amp; LED Club USA (2026). Karakteristik Beban SSR/Relai, Arus Inrush Driver LED, Zero-Crossing Switching, RC Snubber, dan Flyback Diode. https://viox.com/how-to-choose-solid-state-relay/</li>
  <li><strong>[S12]</strong> Home Automation Cookbook &amp; Gulf Smart Hub (2026). Perbandingan Sensor Gerak PIR dan Sensor Kehadiran mmWave FMCW (24/60 GHz) serta Arsitektur Hibrida. https://www.homeautomationcookbook.com/articles/pir-vs-mmwave-presence.html</li>
  <li><strong>[S13]</strong> Nalite Smart (2026). Arsitektur Smart Switch Tanpa Netral, Arus Bocor Kapasitor Bypass, Beban Minimum, dan Mitigasi LED Ghosting/Flicker. https://www.nalitesmart.com/unveiling-how-smart-switch-no-neutral-wire-work/</li>
  <li><strong>[S14]</strong> Copilot.cx (2026). Matter 1.4, 1.5, and 1.6: Enhanced Multi-Admin, HRAP, Cameras, Closures, Energy Tariff, dan NFC Commissioning. https://www.copilot.cx/guides/matter-versions-explained</li>
</ul>
