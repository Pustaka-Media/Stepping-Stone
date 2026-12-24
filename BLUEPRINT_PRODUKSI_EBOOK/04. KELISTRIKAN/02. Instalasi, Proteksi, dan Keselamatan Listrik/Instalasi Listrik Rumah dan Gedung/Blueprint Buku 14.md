<h1>Panel Listrik dan Busbar: Desain dan Proteksi</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN &bull; Cabang Instalasi, Proteksi, dan Keselamatan Listrik &bull; Rumpun Instalasi Listrik Rumah dan Gedung &bull; Blueprint Buku 14.</p>

<p><strong>Batas Cakupan:</strong> Panel MDP/SDP; busbar tembaga/aluminium; MCCB/ACB; IP rating panel; busbar sizing; pewarnaan fasa (R-S-T-N-PE). TIDAK membahas panel PLC (dibahas di rumpun Instalasi Industri dan Pusat Kendali Motor (Instalasi, Proteksi, dan Keselamatan Listrik))</p>

<p><strong>Ringkasan Standar Acuan Utama:</strong> IEC 61439-1:2020 (Ed. 3.0), IEC 61439-2:2020 (Ed. 3.0), IEC 60947-2:2024, DIN 43671, DIN 43670, IEC 60865-1:2011, IEC 60909-0, IEC 60529:1989+AMD1:1999+AMD2:2013, IEC 62262:2002+AMD1:2021, IEC TS 61641:2026, IEC 60445:2017, dan PUIL 2020 (SNI IEC 0225-5-52:2020, Klausul 5210).</p>

<details>
<summary><h2>Bab 1: Arsitektur Sistem Panel MDP dan SDP pada Gedung</h2></summary>
<p><strong>Catatan:</strong> Memetakan kedudukan panel distribusi utama (MDP/LVMDP), sub-panel distribusi (SDP), dan pembagian daya gedung bertingkat berdasarkan IEC 61439-2:2020 serta batasan terhadap panel PLC.</p>
  <details>
  <summary><h3>A. Hirarki Suplai dari Transformator dan Genset ke MDP, SDP, dan Panel Akhir</h3></summary>
  <p><strong>Catatan:</strong> Memahami alur distribusi daya tegangan rendah tiga fasa dari titik sumber hingga beban gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun diagram blok hirarki distribusi tegangan rendah gedung dari transformator PLN dan genset menuju MDP, SDP, serta panel cabang akhir dengan penamaan fungsi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi transformator distribusi 20 kV/400 V dan genset darurat pada sisi hulu LVMDP.</li>
    <li>Fungsi MDP (Main Distribution Panel) sebagai titik pengumpulan daya utama dan proteksi busbar induk.</li>
    <li>Peran SDP (Sub-Distribution Panel) per lantai atau zona beban untuk membatasi arus hubung singkat lokal.</li>
    <li>Pembedaan fungsi panel distribusi akhir (DB) untuk penerangan dan kotak kontak dari panel induk.</li>
    <li>Referensi arsitektur PSC-assembly dalam IEC 61439-2:2020 Klausul 3.1.101.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MDP/LVMDP adalah panel distribusi utama tegangan rendah (&le; 1000 V AC atau &le; 1500 V DC); SDP adalah panel distribusi turunan; PSC-assembly adalah rakitan peralatan hubung bagi dan kendali daya (IEC 61439-2:2020); DB adalah distribution board.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola penentuan tingkat panel mengikuti urutan arus beban desain: I_n(MDP) &ge; I_n(SDP-terbesar) + &Sigma; I_n(SDP-lain) &times; RDF. Prosedur: (1) petakan seluruh sumber suplai (PLN/genset), (2) kelompokkan beban per zona gedung, (3) tetapkan lokasi fisik MDP dekat ruang trafo untuk menekan rugi kabel, (4) tarik feeder menuju masing-masing SDP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gedung perkantoran 5 lantai memiliki beban terhitung total 920 A pada 400 V AC; daya masuk diterima trafo 800 kVA (I_n &approx; 1155 A) ke LVMDP, lalu disalurkan ke 5 SDP lantai masing-masing 160–200 A. Latihan: Gambarkan blok hirarki untuk gedung rumah sakit 3 lantai dengan trafo 630 kVA dan genset 500 kVA.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arsitektur kelistrikan distribusi tegangan rendah gedung; tidak membahas desain proteksi tegangan menengah 20 kV atau pemrograman PLC.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Bab 1 Subbab B (klasifikasi PSC-assembly) dan Bab 3 (diagram garis tunggal/SLD). Sumber: IEC 61439-2:2020 (Ed. 3.0) Kl. 3.1.101.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan MDP jauh dari ruang transformator sehingga memperbesar jatuh tegangan kabel feeder utama dan biaya konduktor.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi PSC-Assembly dalam IEC 61439-2:2020</h3></summary>
  <p><strong>Catatan:</strong> Memahami cakupan, batasan tegangan, frekuensi, dan lingkungan kerja PSC-assembly.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan suatu rakitan panel gedung sebagai PSC-assembly sesuai lingkup IEC 61439-2:2020 dan membedakannya dari jenis panel khusus di bagian lain seri IEC 61439.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tegangan pengenal PSC-assembly hingga 1000 V AC dan 1500 V DC.</li>
    <li>Batas frekuensi nominal suplai masuk hingga 1000 Hz (acuan koordinasi isolasi IEC 60664-1 di atas 1 kHz).</li>
    <li>Penggunaan untuk aplikasi dalam ruangan (indoor) maupun luar ruangan (outdoor), diam (stationary) maupun dapat dipindah (movable).</li>
    <li>Catatan bahwa pengoperasian PSC-assembly tidak ditujukan bagi orang awam (ordinary persons) meskipun dapat dipasang di area yang terjangkau.</li>
    <li>Hubungan struktural IEC 61439-2:2020 sebagai standar produk yang melengkapi aturan umum IEC 61439-1:2020.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U_n = tegangan nominal sistem (V); U_e = tegangan kerja pengenal (V); f_n = frekuensi nominal (Hz); PSC-assembly = Power Switchgear and Controlgear Assembly menurut IEC 61439-2:2020.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) periksa tegangan tertinggi sistem (&le; 1000 V AC / 1500 V DC), (2) periksa frekuensi suplai (&le; 1000 Hz), (3) pastikan tidak ada bagian produk IEC 61439 lain yang lebih spesifik (misalnya panel distribusi domestik IEC 61439-3 atau panel proyek konstruksi IEC 61439-4), (4) tetapkan kondisi pemasangan indoor/outdoor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel MDP gedung kampus bertegangan 400 V AC, 50 Hz, dioperasikan teknisi gedung, termasuk PSC-assembly IEC 61439-2:2020. Latihan: Tentukan apakah panel DC surya 1200 V DC, panel rumah tinggal 230 V yang dioperasikan penghuni, dan LVMDP pabrik 400 V termasuk dalam cakupan utama Bagian 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan lampiran fotovoltaik DD/EE/FF secara rinci atau persyaratan panel kapal IEC 60092-302-2.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada Subbab 1.A mengenai hirarki panel dan mendasari Bab 2 mengenai regulasi standar. Sumber: IEC 61439-2:2020 (Ed. 3.0) Kl. 3.1.101.</p>
  <h4>Kesalahan umum</h4><p>Mengutip IEC 61439-1 saja pada spesifikasi tender tanpa menyertakan IEC 61439-2, padahal Bagian 1 tidak dapat berdiri sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Tanggung Jawab Original Manufacturer dan Assembly Manufacturer</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran perancang sistem panel asli dengan perakit panel lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kewajiban verifikasi desain dan verifikasi rutin antara Original Manufacturer (OM) dan Assembly Manufacturer (AM) sesuai IEC 61439-1:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dan tanggung jawab Original Manufacturer (OM) dalam merancang sistem panel terverifikasi.</li>
    <li>Definisi dan tanggung jawab Assembly Manufacturer (AM) dalam merakit, menguji rutin, dan menerbitkan deklarasi kesesuaian.</li>
    <li>Hilangnya istilah lama TTA dan PTTA dari era IEC 60439 menjadi konsep verified assembly.</li>
    <li>Kewajiban dokumentasi bukti telusur (traceable evidence) bila AM memodifikasi konfigurasi dari desain asli OM.</li>
    <li>Dampak hukum dan teknis pencantuman pelat nama (nameplate) panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>OM = Original Manufacturer (pihak pembuat desain asli); AM = Assembly Manufacturer (pihak perakit akhir yang memikul tanggung jawab kesesuaian rakitan jadi); TTA/PTTA = istilah historis IEC 60439.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit tanggung jawab: (1) identifikasi pemegang desain terverifikasi (OM), (2) periksa kesesuaian daftar komponen dan dimensi selungkup yang dirakit AM terhadap desain OM, (3) verifikasi 13 butir design verification berasal dari OM atau diuji ulang bila ada deviasi, (4) pastikan laporan routine verification ditandatangani AM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel builder lokal merakit LVMDP memakai sistem rangka dan busbar berlisensi pabrikan besar; pabrikan bertindak sebagai OM dan panel builder sebagai AM. Latihan: Susun matriks tanggung jawab 5 item antara OM dan AM ketika panel builder mengganti MCCB merek A dengan merek B yang berbeda kurva energi tembus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul kontrak komersial atau sengketa hukum pengadaan jasa konstruksi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan klasifikasi IEC 61439-2 pada Subbab 1.B dan menjadi prasyarat Bab 19 (verifikasi dan komisioning). Sumber: IEC 61439-2:2020 (Ed. 3.0) Kl. 3.1.101.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sebuah panel sebagai type-tested penuh padahal AM mengganti ukuran selungkup atau menambah partisi internal di luar batas desain OM.</p>
  </details>
  <details>
  <summary><h3>D. Neraca Beban Terpasang, Faktor Kebutuhan, dan RDF</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban kerja simultan pada panel menggunakan faktor keserempakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan Rated Diversity Factor (RDF) dan arus beban terkoreksi untuk MDP dan SDP gedung sesuai panduan IEC 61439-1:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan daya terpasang (installed load), daya kebutuhan maksimum (maximum demand), dan arus kelompok beban.</li>
    <li>Konsep Rated Diversity Factor (RDF) untuk sirkuit keluar yang bekerja bersamaan dalam satu selungkup.</li>
    <li>Nilai acuan RDF berdasarkan jumlah sirkuit utama (2–3, 4–5, 6–9, &ge; 10 sirkuit) sebagai batas pengujian termal.</li>
    <li>Pengaruh beban kontinu (chiller, data room, pompa) yang menuntut RDF mendekati 1,0 pada sirkuit terkait.</li>
    <li>Keterkaitan arus rencana I_B dengan rating arus kelompok I_ng pada IEC 61439-1:2020.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P_terpasang = jumlah daya nominal seluruh beban (kW); RDF = Rated Diversity Factor (tanpa satuan, 0 &lt; RDF &le; 1); I_nc = arus pengenal sirkuit keluar (A); I_nA = arus pengenal rakitan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan kerja: I_B,total &le; I_nA dan setiap kelompok sirkuit memenuhi I_B,k &le; I_nc,k &times; RDF. Prosedur: (1) tabulasi beban tiap feeder SDP/MDP, (2) tandai beban yang tidak dapat beroperasi serentak (interlocked), (3) hitung arus maksimum simultan, (4) bandingkan dengan batas termal rakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu SDP melayani 6 feeder identik 100 A dengan RDF dinyatakan 0,7; kapasitas serentak per feeder dalam pengujian termal setara 70 A, sehingga beban total tidak boleh melampaui 6 &times; 70 A = 420 A. Latihan: Tentukan nilai RDF efektif untuk panel dengan 4 feeder pompa (2 duty + 2 standby) dan 2 feeder pencahayaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan tarif listrik atau denda daya reaktif penyedia utilitas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data masukan beban bagi Bab 3 (SLD dan arus rencana) serta Bab 16 (rugi daya termal). Sumber: IEC 61439-2:2020 (Ed. 3.0) Kl. 3.1.101.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh arus feeder dengan faktor 1,0 sehingga panel terlalu besar dan mahal, atau memakai RDF 0,6 pada feeder chiller yang beroperasi 100% terus-menerus.</p>
  </details>
  <details>
  <summary><h3>E. Batas Teknis Panel Distribusi MDP/SDP terhadap Panel PLC</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan lingkup antara panel distribusi tenaga dengan panel kendali PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen, fungsi, dan dokumen rekayasa yang menjadi cakupan panel MDP/SDP dari panel otomasi PLC yang dibahas pada rumpun terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi utama MDP/SDP: distribusi energi, pemutusan beban, proteksi arus lebih/hubung singkat, dan pengukuran daya.</li>
    <li>Karakteristik panel PLC: modul I/O digital/analog, catu daya 24 V DC terisolasi, pemrograman logika, dan jaringan komunikasi industri.</li>
    <li>Titik antarmuka yang sah pada MDP/SDP: kontak bantu status breaker (OF/SD/SDE), terminal remote trip, dan keluaran komunikasi meter.</li>
    <li>Pemisahan fisik jalur kabel daya arus besar dari kabel sinyal bertegangan rendah untuk mencegah interferensi elektromagnetik (EMI).</li>
    <li>Rujukan batas cakupan ke rumpun Instalasi Industri dan Pusat Kendali Motor untuk topik panel PLC.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>OF = kontak bantu posisi buka/tutup pemutus; SD = kontak trip gangguan; EMI = Electromagnetic Interference; SLD = Single Line Diagram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist batas ruang lingkup: (1) periksa apakah rangkaian mengatur aliran daya utama (&ge; 230/400 V AC), (2) jika berisi CPU/modul I/O/ladder logic maka pindahkan ke dokumen panel PLC, (3) pada MDP/SDP cukup sediakan blok terminal antarmuka berlabel jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP gedung, status ACB (buka/tutup/trip) dikirim lewat kabel kontak kering menuju panel BMS/PLC di ruang kontrol; logika pemrograman sekuens genset berada di luar buku ini. Latihan: Kelompokkan 8 perangkat (ACB, busbar Cu, PLC CPU, relai beban lebih, power meter, modul analog 4–20 mA, CT, SPD) ke dalam kelompok MDP/SDP atau Panel PLC.</p>
  <h4>Batas Cakupan</h4><p>Seluruh pemrograman PLC, pengkabelan modul I/O, dan perancangan arsitektur SCADA dikecualikan secara tegas.</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka Bab 1 dan mengarahkan pembaca langsung menuju Bab 2 tentang regulasi standar panel. Sumber: IEC 61439-2:2020 (Ed. 3.0) Kl. 3.1.101.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan modul kontrol PLC bertegangan rendah tepat di samping busbar utama 1600 A tanpa pemisahan ruang dan perisai interferensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Regulasi dan Standar Acuan Desain Panel Listrik</h2></summary>
<p><strong>Catatan:</strong> Membahas landasan normatif nasional dan internasional yang mengikat perancangan, pembuatan, pengujian, dan laik operasi panel listrik gedung di Indonesia.</p>
  <details>
  <summary><h3>A. Struktur Standar IEC 61439-1:2020 dan IEC 61439-2:2020</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan klausul umum dan klausul tambahan pada edisi ketiga IEC 61439.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menavigasi persyaratan konstruksi dan kinerja pada IEC 61439-1:2020 serta modifikasi spesifiknya dalam IEC 61439-2:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur modular seri IEC 61439: Bagian 1 (aturan umum) dan Bagian 2 (PSC-assembly).</li>
    <li>Aturan presedensi: bila klausul Bagian 2 bertentangan dengan Bagian 1, Bagian 2 berlaku.</li>
    <li>Perubahan teknis utama edisi 2020: arus pengenal kelompok (group rated current) dan perluasan verifikasi kenaikan suhu di atas 1600 A.</li>
    <li>Penambahan pertimbangan derajat proteksi IP untuk rakitan dengan pendinginan aktif.</li>
    <li>Tanggal publikasi edisi 3.0 (Bagian 1 Mei 2020, Bagian 2 Juli 2020) beserta tanggal stabilitas 2030.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_nA = arus pengenal rakitan; I_nc = arus pengenal sirkuit; I_ng = arus pengenal kelompok sirkuit (IEC 61439-1:2020); IP = Ingress Protection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pembacaan standar saat menyusun spesifikasi panel: (1) buka klausul topik di IEC 61439-1:2020, (2) periksa klausul bernomor sama dengan akhiran 101 dst. di IEC 61439-2:2020, (3) terapkan seluruh tambahan atau penggantian Bagian 2, (4) catat edisi tahun pada dokumen tender.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada IEC 61439-2:2020, definisi tambahan pemisahan internal diberi nomor 3.1.103 dan ketentuan uji pendinginan aktif menyesuaikan Bagian 1. Latihan: Susun daftar rujukan 4 klausul (ruang lingkup, pemisahan internal, kenaikan suhu, IP pendinginan aktif) dengan membedakan peran Bagian 1 dan Bagian 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seluruh bagian produk seri IEC 61439 lain seperti busbar trunking system (Bagian 6) atau charging station (Bagian 7).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti klasifikasi Bab 1.B dan mendasari Bab 9, 13, 14, 16, dan 19. Sumber: IEC 61439-1:2020; PUIL 2020 (SNI 0225:2020).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan kepatuhan terhadap IEC 60439-1 yang telah dicabut dan digantikan oleh seri IEC 61439 sejak dekade sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Ketentuan Panel Listrik dalam PUIL 2020 (SNI 0225:2020)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persyaratan nasional Indonesia untuk perakitan dan pemasangan PHB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kewajiban teknis panel hubung bagi (PHB) dalam PUIL 2020 termasuk identifikasi konduktor, jarak aman kerja, dan pembumian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status hukum PUIL 2020 (SNI 0225:2020) sebagai pedoman nasional instalasi listrik tegangan rendah Indonesia.</li>
    <li>Adopsi kode warna konduktor AC melalui SNI IEC 0225-5-52:2020 Klausul 5210 selaras IEC 60445.</li>
    <li>Persyaratan aksesibilitas ruang kerja di depan dan di belakang panel serta arah pembukaan pintu darurat.</li>
    <li>Ketentuan pemisahan jalur sirkit dan kejelasan penandaan nama tiap sirkuit di pintu dalam panel.</li>
    <li>Kewajiban penyelarasan desain panel dengan persyaratan Sertifikat Laik Operasi (SLO).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PHB = Perangkat Hubung Bagi dan Kendali; PUIL = Persyaratan Umum Instalasi Listrik; SNI = Standar Nasional Indonesia; SLO = Sertifikat Laik Operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan kepatuhan PUIL 2020: (1) pastikan sistem pembumian TN-S/TN-C-S/TT gedung sesuai desain, (2) verifikasi kode warna konduktor dan pelabelan sirkuit, (3) periksa ruang bebas inspeksi dan ventilasi ruang panel, (4) siapkan berkas gambar SLD dan hasil uji untuk pengajuan SLO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang panel utama memiliki lebar lorong kerja di depan pintu panel minimal agar teknisi dapat membuka pintu dan mengoperasikan pemutus dengan aman serta mengevakuasi diri saat gangguan. Latihan: Periksa rancangan ruang SDP selebar 1,2 m dengan pintu panel berayun 0,8 m untuk menilai kelayakan ruang kerja teknisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi bangunan gedung secara umum (PBG/SLF) di luar aspek kelistrikan panel.</p>
  <h4>Keterkaitan</h4><p>Bersanding dengan standar IEC 61439 pada Subbab 2.A dan menjadi rujukan langsung Bab 4 (pewarnaan fasa). Sumber: IEC 61439-1:2020; PUIL 2020 (SNI 0225:2020).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah dan aturan PUIL 2000 dengan PUIL 2020 tanpa menyebutkan versi standar pada dokumen spesifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Standar Komponen Proteksi IEC 60947-2:2024</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan standar perakitan panel dengan standar perangkat pemutus tenaga di dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mengapa pemutus tenaga dalam MDP/SDP wajib merujuk IEC 60947-2:2024 dan bukan sekadar IEC 60947-1 atau IEC 60898-1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran IEC 60947-1 sebagai aturan umum dan IEC 60947-2:2024 sebagai standar produk khusus circuit breaker tegangan rendah.</li>
    <li>Perbedaan pasar dan pengguna antara IEC 60947-2 (industri/gedung, teknisi terlatih) dan IEC 60898-1 (rumah tangga, orang awam).</li>
    <li>Daftar parameter wajib sertifikasi IEC 60947-2: U_e, U_i, U_imp, I_cu, I_cs, I_cw, I_cm, dan kategori A/B.</li>
    <li>Makna urutan uji pemutusan di laboratorium independen terakreditasi.</li>
    <li>Kewajiban kesesuaian tanda isolasi tampak (suitability for isolation) pada perangkat incomer.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_cu = kapasitas pemutusan hubung singkat ultimit (kA); I_cs = kapasitas pemutusan layanan (kA); I_cw = arus tahan singkat pengenal (kA); I_cm = kapasitas penyambungan hubung singkat puncak (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi datasheet komponen: (1) periksa nomor standar harus mencantumkan IEC 60947-2, (2) pastikan nilai U_e &ge; tegangan sistem gedung (400 V atau 415 V), (3) periksa sertifikat uji pihak ketiga, (4) cocokkan kategori pemanfaatan dengan kebutuhan selektivitas panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tender mencantumkan breaker 250 A harus memenuhi IEC 60947; vendor menawarkan produk tanpa laporan uji I_cu/I_cs Bagian 2. Evaluasi menolak penawaran karena Bagian 1 tidak menguji kinerja pemutusan. Latihan: Identifikasi 3 kekurangan spesifikasi datasheet MCCB yang hanya mencantumkan arus nominal 400 A dan tegangan 400 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara mendalam pemutus miniatur MCB rumah tangga IEC 60898-1 maupun kontaktor motor IEC 60947-4-1.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung bagi Bab 10 (MCCB), Bab 11 (ACB), dan Bab 12 (selektivitas). Sumber: IEC 61439-1:2020; PUIL 2020 (SNI 0225:2020).</p>
  <h4>Kesalahan umum</h4><p>Menerima datasheet pemutus daya yang hanya menulis compliant with IEC 60947-1 tanpa mencantumkan Bagian 2.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan Sertifikat Laik Operasi (SLO) dan Dokumen K3 Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan kelengkapan dokumentasi teknis panel sebelum energisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun paket dokumen pemeriksaan kelistrikan panel untuk mendukung penerbitan SLO dan pemenuhan standar K3 listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persyaratan pengujian sebelum panel baru dioperasikan secara komersial di Indonesia.</li>
    <li>Dokumen teknis wajib: SLD as-built, jadwal beban (load schedule), laporan uji pabrikan (FAT), dan sertifikat material busbar.</li>
    <li>Pelaporan hasil uji tahanan isolasi, kontinuitas PE, dan fungsi proteksi pemutus.</li>
    <li>Penandaan bahaya tegangan listrik, label arus hubung singkat, dan skema identifikasi feeder pada pintu panel.</li>
    <li>Tanggung jawab teknisi berwenang dalam penandatanganan berita acara serah terima teknis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FAT = Factory Acceptance Test; SAT = Site Acceptance Test; SLO = Sertifikat Laik Operasi; K3 = Keselamatan dan Kesehatan Kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan berkas serah terima: (1) himpun gambar SLD dan layout mekanis revisi akhir, (2) lampirkan laporan verifikasi rutin pabrikan panel, (3) verifikasi kesesuaian pelat nama fisik dengan gambar, (4) susun lembar uji lapangan (megger, torsi, interlock) untuk inspektor SLO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel SDP 400 A siap diuji sebelum energisasi; berkas dilengkapi SLD bertanda tangan perancang, foto pengencangan torsi busbar, dan hasil uji megger 1000 V DC antar-fasa &gt; 100 M&Omega;. Latihan: Buat daftar periksa 6 dokumen wajib yang harus diperiksa saat inspeksi pra-energisasi MDP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur administratif perizinan daring atau struktur biaya penerbitan SLO.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kepatuhan PUIL 2020 (Subbab 2.B) dengan prosedur pengujian akhir di Bab 19. Sumber: IEC 61439-1:2020; PUIL 2020 (SNI 0225:2020).</p>
  <h4>Kesalahan umum</h4><p>Melakukan energisasi panel baru terlebih dahulu sebelum hasil pengujian tahanan isolasi dan dokumen pemeriksaan selesai diverifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ekosistem Standar IEC vs ANSI/IEEE/UL</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan konversi rating saat membaca spesifikasi proyek multinasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan padanan standar panel dan pemutus tenaga antara sistem IEC dan sistem Amerika Utara (ANSI/IEEE/UL) tanpa menyamakan rating secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan assembly: IEC 61439-2 dibanding UL 891 (switchboard) dan UL 1558 (metal-enclosed switchgear).</li>
    <li>Padanan pemutus: IEC 60947-2 MCCB vs UL 489, serta IEC ACB vs ANSI/IEEE C37.13 / UL 1066.</li>
    <li>Perbedaan siklus uji pemutusan, suhu ambien rujukan, dan kurva trip antara IEC dan UL.</li>
    <li>Alasan teknis mengapa nilai arus nominal 100% rating UL berbeda dari penggunaan kontinu IEC.</li>
    <li>Aturan praktis saat proyek di Indonesia menggunakan peralatan impor berstandar ganda (dual-rated).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>UL = Underwriters Laboratories; ANSI = American National Standards Institute; IEEE = Institute of Electrical and Electronics Engineers; dual-rated = tersertifikasi pada dua rezim standar berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan peralatan lintas standar: (1) periksa pelat nama untuk memastikan ada tanda IEC 60947-2/61439 jika proyek mengacu PUIL 2020, (2) jangan mengubah nilai kA pemutusan UL ke I_cu IEC dengan pengali tebakan, (3) minta lembar uji pabrikan pada tegangan dan frekuensi 50 Hz lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah ACB berlabel UL 1066 (60 Hz) diajukan untuk MDP 50 Hz di Jakarta; perancang wajib meminta data uji IEC 60947-2 pada 400 V / 50 Hz sebelum menyetujui. Latihan: Bandingkan 4 pasangan standar IEC dan UL/ANSI dalam tabel ringkas beserta catatan larangan konversi langsung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan panel penuh berbasis National Electrical Code (NEC) Amerika Serikat.</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka regulasi Bab 2 dan menjadi acuan ketepatan data saat membaca datasheet di Bab 10 dan Bab 11. Sumber: IEC 61439-1:2020; PUIL 2020 (SNI 0225:2020).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rating arus dan kA dari katalog UL 489 otomatis setara satu-banding-satu dengan I_cu/I_cs pada IEC 60947-2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Diagram Garis Tunggal (SLD) dan Perhitungan Arus Rencana</h2></summary>
<p><strong>Catatan:</strong> Menyajikan tata cara membaca dan menyusun SLD panel MDP/SDP serta menghitung arus nominal, daya semu, keseimbangan fasa, dan cadangan kapasitas.</p>
  <details>
  <summary><h3>A. Simbol Baku dan Lapisan Informasi SLD Panel MDP/SDP</h3></summary>
  <p><strong>Catatan:</strong> Menyusun SLD yang dapat langsung dieksekusi oleh perakit panel dan auditor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat dan membaca SLD panel MDP/SDP yang memuat simbol IEC 60617 lengkap dengan data proteksi, konduktor, metering, dan batas pemisahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan simbol baku IEC 60617 untuk ACB, MCCB, MCB, CT, SPD, dan busbar.</li>
    <li>Data wajib pada setiap cabang feeder: nama beban, daya (kW/kVA), arus rencana (A), rating pemutus (AT/AF), I_cu/I_cs, serta jenis/penampang kabel.</li>
    <li>Penulisan informasi busbar utama pada SLD: material (Cu/Al), jumlah &times; ukuran mm, fasa+N+PE, dan rating I_cw.</li>
    <li>Penandaan batas kompartemen, interlock mekanis/elektrik, dan kode warna kabel.</li>
    <li>Hierarki penomoran dokumen dan riwayat revisi SLD konstruksi vs as-built.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>AT = Ampere Trip (rating penyetelan pemutus); AF = Ampere Frame (kapasitas rangka pemutus); SLD = Single Line Diagram; I_cw = arus tahan singkat busbar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan SLD: (1) gambar garis busbar utama dan sistem pembumian di bagian atas, (2) tambahkan simbol incomer PLN/genset beserta interlock dan CT metering, (3) tarik cabang outgoing dari kiri ke kanan berdasarkan besar daya atau zona, (4) verifikasi setiap cabang memiliki pasangan proteksi dan data kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Feeder chiller 120 kW diberi notasi MCCB 250 AF / 225 AT, I_cu 36 kA, kabel NYY 4&times;120 mm&sup2; + PE 70 mm&sup2;. Latihan: Lengkapi 5 atribut teknis wajib yang masih kurang pada garis feeder bertuliskan hanya 'Pompa Air - 30 kW'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram pengawatan kendali sekunder (control schematic) berbasis logika PLC.</p>
  <h4>Keterkaitan</h4><p>Menggunakan struktur distribusi Bab 1 dan menyediakan dasar kuantitatif bagi Bab 4 sampai Bab 12. Sumber: IEC 61439-1:2020; IEC 60617.</p>
  <h4>Kesalahan umum</h4><p>Menggambar SLD tanpa membedakan Ampere Frame (AF) dan Ampere Trip (AT) sehingga perakit salah memilih ukuran fisik pemutus.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Arus Nominal Beban Tiga Fasa dan Satu Fasa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus kerja kontinu yang menjadi dasar pemilihan breaker dan busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus beban desain (I_B) untuk beban tiga fasa seimbang dan beban satu fasa beserta koreksi efisiensi motor dan faktor daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan arus beban satu fasa: I_B = P / (V_LN &times; cos &phi;).</li>
    <li>Persamaan arus beban tiga fasa: I_B = P / (&radic;3 &times; V_LL &times; cos &phi;) untuk beban resistif/umum, serta pembagian efisiensi (&eta;) untuk beban motor.</li>
    <li>Standar tegangan nominal sistem distribusi Indonesia: V_LL = 400 V (atau 380 V desain lama) dan V_LN = 230 V (atau 220 V).</li>
    <li>Pengaruh ketidakseimbangan arus pada konduktor fasa maksimum.</li>
    <li>Hubungan ketidaksamaan dasar koordinasi konduktor: I_B &le; I_n &le; I_z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_B = arus desain beban (A); P = daya aktif (W); V_LL = tegangan antarfasa (V); V_LN = tegangan fasa-netral (V); cos &phi; = faktor daya; &eta; = efisiensi; I_n = arus pengenal proteksi (A); I_z = KHA kabel (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan apakah daya yang diketahui adalah daya listrik masuk (kW/kVA) atau daya poros mekanis motor (kW), (2) jika daya poros maka bagi dengan &eta;, (3) terapkan rumus sesuai jumlah fasa, (4) bulatkan ke atas untuk memilih rating pemutus standar I_n terdekat yang &ge; I_B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor pompa tiga fasa 30 kW (daya poros), V_LL = 400 V, cos &phi; = 0,85, &eta; = 0,92 menghasilkan I_B = 30.000 / (&radic;3 &times; 400 &times; 0,85 &times; 0,92) &approx; 55,4 A. Pemutus dipilih minimal 63 A (atau disesuaikan kurva start). Latihan: Hitung arus rencana beban pemanas satu fasa 4,6 kW pada 230 V (cos &phi; = 1,0) dan beban AC tiga fasa 15 kW listrik (cos &phi; = 0,82).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan arus start motor DOL/star-delta atau harmoni frekuensi tinggi dari VFD secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk penentuan ukuran busbar (Bab 6) dan rating MCCB/ACB (Bab 10–11). Sumber: IEC 61439-1:2020; IEC 60617.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor efisiensi (&eta;) pada data daya poros motor sehingga arus rencana terhitung lebih kecil dari arus aktual.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Daya Aktif, Reaktif, Semu, dan Faktor Daya</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapasitas trafo dan panel dalam satuan kVA terhadap beban aktif kW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi kebutuhan beban dalam kW ke kVA menggunakan segitiga daya serta menilai pengaruh koreksi faktor daya terhadap arus busbar panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan segitiga daya: S = &radic;(P&sup2; + Q&sup2;), P = S cos &phi;, Q = S sin &phi;.</li>
    <li>Alasan mengapa kapasitas transformator, generator, dan busbar ditentukan oleh daya semu (S) atau arus (A), bukan kW semata.</li>
    <li>Dampak faktor daya rendah (misalnya 0,70 vs 0,95) terhadap kenaikan arus dan rugi panas I&sup2;R di dalam panel.</li>
    <li>Perhitungan pengurangan arus busbar setelah pemasangan kapasitor bank di dekat MDP.</li>
    <li>Batas dampak beban harmonik non-linier yang menambah faktor distorsi daya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P = daya aktif (kW); Q = daya reaktif (kvar); S = daya semu (kVA); cos &phi; = faktor daya pergeseran; I_rugi &prop; I&sup2;R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung total P dan total Q pada busbar MDP, (2) tentukan S = &radic;(P&sup2; + Q&sup2;) dan faktor daya awal cos &phi; = P/S, (3) bandingkan penurunan arus bila cos &phi; dinaikkan ke 0,95, (4) periksa rasio perubahan rugi daya Joule = (cos &phi;_awal / cos &phi;_target)&sup2; (untuk melihat penurunan rugi daya saat faktor daya dinaikkan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban gedung 640 kW dengan cos &phi; = 0,80 memerlukan S = 800 kVA (I &approx; 1155 A pada 400 V). Jika faktor daya dinaikkan menjadi 0,95, maka S = 673,7 kVA (I &approx; 972 A), menurunkan arus busbar sebesar 15,8% dan rugi I&sup2;R sebesar 29,2%. Latihan: Hitung daya reaktif Q (kvar) yang dibutuhkan untuk memperbaiki beban 400 kW dari cos &phi; = 0,75 menjadi 0,92.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kontrol otomatis regulator kapasitor bank atau filter harmonik aktif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan arus pada Subbab 3.B dan berkaitan erat dengan Bab 16 (manajemen termal). Sumber: IEC 61439-1:2020; IEC 60617.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitas panel dan busbar hanya dari penjumlahan daya aktif (kW) tanpa memperhitungkan daya semu (kVA) saat faktor daya rendah.</p>
  </details>
  <details>
  <summary><h3>D. Penyeimbangan Fasa L1-L2-L3 dan Beban Arus Netral</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemanasan berlebih pada satu batang busbar dan konduktor netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun distribusi beban satu fasa antar-fasa L1, L2, dan L3 pada SDP serta menghitung persentase ketidakseimbangan fasa dan arus netral fundamental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi beban satu fasa (penerangan, stop kontak, AC split) secara merata pada tiga fasa.</li>
    <li>Rumus persentase ketidakseimbangan arus fasa terhadap rata-rata tiga fasa.</li>
    <li>Perhitungan arus netral vektor I_N = |I_L1 + I_L2&ang;&minus;120&deg; + I_L3&ang;+120&deg;| untuk beban linier.</li>
    <li>Dampak ketidakseimbangan ekstrem terhadap tripping tidak terduga pada pemutus utama dan jatuh tegangan.</li>
    <li>Batas praktis ketidakseimbangan arus fasa gedung yang lazim ditargetkan (&le; 10% hingga 15%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_avg = (I_L1 + I_L2 + I_L3) / 3; %Imb = (max|I_fasa &minus; I_avg| / I_avg) &times; 100%; I_N = arus konduktor netral (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyeimbangan: (1) tabulasikan seluruh beban satu fasa beserta daya semunya, (2) urutkan beban dari terbesar ke terkecil, (3) alokasikan secara bergantian (metode snake/zig-zag) ke L1, L2, dan L3, (4) hitung I_avg, %Imb, dan I_N untuk memverifikasi kelayakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SDP terbaca I_L1 = 92 A, I_L2 = 76 A, I_L3 = 72 A (beban linier). Rata-rata I_avg = 80 A; deviasi terbesar = |92 &minus; 80| = 12 A sehingga %Imb = 15%. Arus netral fundamental &approx; &radic;(92&sup2;+76&sup2;+72&sup2;&minus;92&middot;76&minus;76&middot;72&minus;72&middot;92) = 18,3 A. Latihan: Distribusikan ulang 6 sirkuit (18 A, 16 A, 14 A, 12 A, 10 A, 10 A) agar %Imb &le; 5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus netral akibat harmonik urutan nol (triplen harmonics ke-3, ke-9) dari beban penyearah secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan dasar ukuran konduktor netral sebelum masuk ke Bab 4 (identifikasi N) dan Bab 6 (busbar sizing). Sumber: IEC 61439-1:2020; IEC 60617.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh beban stop kontak lantai baru ke fasa L1 saja karena terminal paling dekat di panel.</p>
  </details>
  <details>
  <summary><h3>E. Margin Ekspansi dan Kapasitas Cadangan (Spare Feeder)</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan ruang fisik dan cadangan arus untuk pertumbuhan beban gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah slot cadangan (spare) dan ruang kosong (space) serta margin arus busbar utama MDP/SDP secara proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan istilah spare (unit pemutus sudah terpasang namun belum berbeban) dan space (ruang kosong beserta koneksi busbar siap pakai).</li>
    <li>Praktik penetapan margin ekspansi 15%–25% pada kapasitas busbar utama dan jumlah feeder untuk gedung komersial.</li>
    <li>Implikasi penambahan spare terhadap dimensi panjang panel, luas ruang listrik, dan verifikasi kenaikan suhu.</li>
    <li>Penutupan bukaan muka (blank plate) pada posisi space untuk mempertahankan derajat proteksi IP dan mencegah sentuh langsung.</li>
    <li>Pencatatan beban masa depan pada jadwal beban tanpa mendistorsi kalkulasi arus kerja awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Spare = sirkuit cadangan lengkap dengan CB terpasang; Space = ruang cadangan tertutup blank plate tanpa CB; k_exp = faktor ekspansi (1,15–1,25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah alokasi: (1) hitung total arus beban aktual terkoreksi RDF, (2) kalikan dengan faktor ekspansi rencana gedung, (3) tetapkan ukuran rangka panel dan penampang busbar mengikuti nilai pasca-ekspansi, (4) sisakan minimal 15%–20% panjang rel pemasangan untuk feeder masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SDP lantai memiliki 10 feeder aktif dengan arus total 180 A. Dengan margin ekspansi 20%, arus busbar dirancang minimal 216 A (dipilih standar 250 A) dan disediakan 2 spare MCCB/MCB serta 2 space tertutup blank plate. Latihan: Tentukan ukuran busbar dasar dan jumlah minimal slot tambahan untuk MDP 12 feeder aktif berarus 980 A dengan rencana ekspansi gedung 25%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas studi kelayakan finansial atau proyeksi anggaran investasi tahap dua gedung.</p>
  <h4>Keterkaitan</h4><p>Menutup tahapan perhitungan beban Bab 3 sebelum memasuki penandaan warna fasa (Bab 4) dan pemilihan material busbar (Bab 5). Sumber: IEC 61439-1:2020; IEC 60617.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan slot space terbuka tanpa pelat penutup sehingga menurunkan IP rating panel dan membahayakan teknisi terhadap sentuh tak langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pewarnaan Fasa dan Identifikasi Konduktor (R-S-T-N-PE)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan standar warna konduktor dan busbar di Indonesia berdasarkan PUIL 2020 (SNI IEC 0225-5-52:2020) dan IEC 60445:2017 beserta transisi dari kode warna lama.</p>
  <details>
  <summary><h3>A. Ketentuan Pewarnaan Konduktor AC dalam PUIL 2020 dan IEC 60445:2017</h3></summary>
  <p><strong>Catatan:</strong> Memahami standar warna wajib dan warna pilihan untuk sistem tiga fasa di Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kode warna konduktor fasa (L1, L2, L3), netral (N), dan proteksi (PE) sesuai PUIL 2020 (SNI IEC 0225-5-52:2020 Klausul 5210) dan IEC 60445:2017.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga warna pilihan resmi konduktor fasa sistem AC: hitam, cokelat, dan abu-abu.</li>
    <li>Penetapan eksklusif warna biru untuk konduktor netral (N) atau titik tengah (tidak boleh untuk PE).</li>
    <li>Penetapan eksklusif dwi-warna hijau-kuning untuk konduktor pembumian proteksi (PE).</li>
    <li>Ketentuan identifikasi pada kabel inti tunggal, multi-inti, dan terminal perangkat.</li>
    <li>Referensi klausul 6.2.3 IEC 60445:2017 untuk konduktor lin AC dan 6.2.4 untuk konduktor DC (merah positif, putih negatif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>L1/L2/L3 = penamaan modern fasa (padanan R/S/T); N = Neutral; PE = Protective Earth; PEN = Protective Earth and Neutral (biru dengan penanda hijau-kuning di ujung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi warna: (1) pastikan sistem adalah AC 50 Hz, (2) tetapkan urutan warna konsisten dalam dokumen proyek (misalnya cokelat = L1/R, hitam = L2/S, abu-abu = L3/T), (3) pastikan warna biru tidak dipakai untuk fasa atau PE, (4) pastikan hijau-kuning hanya untuk PE sepanjang seluruh jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kabel 5-inti NYY untuk feeder SDP digunakan susunan inti cokelat (L1), hitam (L2), abu-abu (L3), biru (N), dan hijau-kuning (PE). Latihan: Identifikasi kesalahan warna pada kabel 4-inti yang menggunakan inti hijau-kuning sebagai salah satu kabel fasa sakelar bolak-balik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penandaan warna kabel instrumen/sinyal PLC atau kabel serat optik.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan aturan PUIL 2020 dari Bab 2.B ke tingkat identifikasi fisik konduktor panel. Sumber: PUIL 2020 (SNI IEC 0225-5-52:2020 Kl. 5210); IEC 60445:2017.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel warna biru sebagai konduktor fasa lampu atau memakai isolasi hitam berlilit lakban hijau untuk PE.</p>
  </details>
  <details>
  <summary><h3>B. Transisi Kode Warna Baru vs PUIL Lama (Merah-Kuning-Hitam)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan urutan fasa akibat perbedaan antara panel lama dan panel baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan risiko transisi dari kode warna PUIL 2000/1987 (merah-kuning-hitam untuk R-S-T) ke PUIL 2020 (cokelat-hitam-abu-abu) dan mendokumentasikannya secara tertulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan langsung: PUIL lama memakai merah (R), kuning (S), hitam (T), sedangkan PUIL 2020 memakai hitam/cokelat/abu-abu.</li>
    <li>Penyebab perubahan: harmonisasi internasional IEC 60445 agar warna kuning murni tidak tertukar dengan hijau-kuning PE.</li>
    <li>Risiko bahaya fatal di lapangan ketika kabel hitam berarti fasa T pada panel lama tetapi fasa L1/L2 pada panel baru.</li>
    <li>Kewajiban mencantumkan legenda warna tertulis pada spesifikasi proyek dan pintu dalam panel.</li>
    <li>Prosedur pemeriksaan urutan fasa (phase rotation meter) saat menghubungkan panel baru ke jaringan lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R-S-T = notasi historis tiga fasa; L1-L2-L3 = notasi IEC; Phase sequence = urutan putaran fasa (searah jarum jam / positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur interkoneksi aman: (1) periksa apakah instalasi eksisting memakai warna PUIL lama, (2) pasang label peringatan transisi warna di kompartemen sambungan, (3) ukur tegangan antarfasa dan urutan fasa dengan phase sequence tester sebelum menutup pemutus, (4) catat pemetaan aktual di SLD as-built.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Feeder baru 400 V (cokelat-hitam-abu-abu) disambungkan ke MDP lama 2005 (merah-kuning-hitam). Tanpa label transisi dan uji putaran fasa, motor pompa berisiko berputar terbalik. Latihan: Tulis teks label peringatan dwibahasa singkat (maksimal 3 baris) untuk ditempel di pintu panel transisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur penghentian daya jaringan distribusi luar gedung milik PLN.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4.A dan menjadi pengaman penting bagi kegiatan komisioning di Bab 19. Sumber: PUIL 2020 (SNI IEC 0225-5-52:2020 Kl. 5210); IEC 60445:2017.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh panel di Indonesia sudah seragam memakai warna PUIL 2020 tanpa memeriksa langsung di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Busbar Telanjang dengan Selongsong Heat-Shrink dan Penandaan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kode warna pada batang busbar tembaga atau aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode penandaan warna busbar (heat-shrink sleeve, cat isolasi, atau gelang penanda) sesuai IEC 60445:2017 tanpa mengganggu disipasi panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketentuan IEC 60445:2017 bahwa konduktor telanjang wajib diberi identitas warna minimal di titik terminasi dan sambungan.</li>
    <li>Keunggulan selongsong heat-shrink berwarna tahan panas (kelas 105–125 &deg;C) dibanding pita isolasi PVC biasa.</li>
    <li>Pengaruh penutupan seluruh panjang busbar oleh selongsong terhadap emisivitas radiasi dan kenaikan suhu.</li>
    <li>Larangan melapisi bidang kontak sambungan baut dengan cat atau selongsong.</li>
    <li>Standar penandaan busbar N (biru) dan busbar PE (hijau-kuning garis diagonal/penanda ujung).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Heat-shrink = selongsong susut panas; &epsilon; = emisivitas permukaan; T_max = suhu kontinu maksimum material selongsong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aplikasi pada busbar: (1) bersihkan permukaan logam dari oksida dan minyak, (2) lindungi area lubang baut dan bidang kontak dengan masking tape sebelum pelapisan, (3) pasang heat-shrink berwarna sesuai fasa pada bagian bebas atau gelang penanda di kedua ujung, (4) pastikan celah aman tidak berkurang oleh ketebalan lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar E-Cu 80&times;10 mm pada MDP diberi heat-shrink cokelat, hitam, dan abu-abu hanya pada segmen distribusi antar-isolator dengan area kontak baut dibiarkan terbuka berlapis timah. Latihan: Tentukan bagian mana pada batang busbar L1 sepanjang 1,8 m dengan 4 titik tap-off yang tidak boleh tertutup selongsong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan dielektrik isolasi padat tegangan menengah pada busduct resin cor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan warna Subbab 4.A dengan sifat fisik material busbar di Bab 5 dan manajemen termal di Bab 6–7. Sumber: PUIL 2020 (SNI IEC 0225-5-52:2020 Kl. 5210); IEC 60445:2017.</p>
  <h4>Kesalahan umum</h4><p>Memakai lakban isolasi listrik PVC murah pada busbar 80 &deg;C sehingga lem meleleh, mengelupas, dan memicu kotoran penghantar.</p>
  </details>
  <details>
  <summary><h3>D. Standar Pelabelan Terminal, Kabel, dan Sirkuit Panel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keterlacakan kabel secara cepat saat inspeksi dan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sistem penomoran dan pelabelan (ferrule, cable tag, nameplate feeder) yang konsisten dengan SLD pada panel MDP dan SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan kedua ujung kabel dengan ferrule tahan panas yang mencantumkan nama sirkuit dan fasa.</li>
    <li>Pembuatan pelat nama (nameplate) akrilik/gravoply pada setiap kompartemen MCCB/ACB dengan kode feeder dan daya.</li>
    <li>Konsistensi penamaan antara SLD, jadwal beban di pintu panel, terminal blok, dan penanda fisik.</li>
    <li>Penggunaan label khusus untuk penandaan sumber ganda (PLN / Genset / UPS).</li>
    <li>Persyaratan ketahanan tinta/ukiran label terhadap kelembapan, suhu ruang panel, dan debu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ferrule = selongsong penanda bernomor di ujung kabel; Nameplate = pelat identitas permanen; Tag = kode unik sirkuit/peralatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penamaan sistematis: (1) susun format kode terstruktur [Panel]-[Tingkat]-[Nomor]-[Fasa] (contoh: SDP2-F04-L1), (2) terapkan seragam di SLD dan label fisik, (3) tempelkan legenda urutan warna dan jadwal beban terlaminasi di saku dokumen dalam pintu, (4) periksa silang 100% label sebelum panel dikirim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Feeder lampu koridor lantai 2 diberi kode SDP2-L03 dengan MCCB/MCB berlabel 'Penerangan Koridor Lt. 2 — 16 A'. Latihan: Rancang skema kode label untuk 1 incomer, 1 bus coupler, dan 4 feeder lantai pada MDP-1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema penomoran titik alamat I/O pada sistem SCADA atau panel PLC.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada penomoran SLD di Bab 3.A dan menjadi bagian dari uji visual komisioning di Bab 19. Sumber: PUIL 2020 (SNI IEC 0225-5-52:2020 Kl. 5210); IEC 60445:2017.</p>
  <h4>Kesalahan umum</h4><p>Menulis identitas feeder hanya menggunakan spidol permanen di pintu panel yang cepat pudar dan mudah hilang saat pintu diganti.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Retrofit dan Verifikasi Ulang Pewarnaan pada Panel Eksisting</h3></summary>
  <p><strong>Catatan:</strong> Mengelola pembaruan panel gedung lama agar aman tanpa mengganti seluruh instalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun langkah aman untuk meretrofit identifikasi warna fasa pada panel eksisting dan mencatat pengecualian secara transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kondisi aktual warna kabel dan busbar eksisting sebelum merencanakan modifikasi.</li>
    <li>Pemasangan marker band atau selongsong warna baru di titik terminasi tanpa mengganggu koneksi kabel yang sehat.</li>
    <li>Pencatatan deviasi terhadap PUIL 2020 pada laporan inspeksi bila kabel tanam lama belum dapat diganti.</li>
    <li>Pembaruan dokumen SLD as-built dan jadwal beban di dalam panel pasca-pekerjaan.</li>
    <li>Verifikasi polaritas, kontinuitas PE, dan urutan fasa setelah pekerjaan retrofit selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Retrofit = pembaruan parsial pada peralatan yang sudah terpasang; Marker band = pita/cincin penanda warna di dekat terminasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah retrofit aman: (1) lakukan isolasi energi penuh dan LOTO pada panel, (2) verifikasi tidak ada tegangan (test-for-dead), (3) pasang marker band sesuai pemetaan fasa terukur pada kedua ujung konduktor, (4) perbarui tabel pemetaan warna di pintu dalam, (5) lakukan uji urutan fasa sebelum re-energisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gedung lama memiliki kabel feeder NYY merah-kuning-hitam tertanam di dinding beton; tim menambahkan sleeve identifikasi cokelat-hitam-abu-abu hanya pada ujung terminasi di MDP baru disertai label peringatan transisi. Latihan: Susun urutan 5 langkah pemeriksaan aman sebelum melepas penutup busbar pada panel eksisting.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur penggantian total kabel tanam struktur gedung sipil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 mengenai identifikasi konduktor dan menyiapkan transisi ke pembahasan teknis busbar di Bab 5. Sumber: PUIL 2020 (SNI IEC 0225-5-52:2020 Kl. 5210); IEC 60445:2017.</p>
  <h4>Kesalahan umum</h4><p>Mengubah sebagian warna di sisi MDP saja tanpa memasang penanda yang sama di sisi SDP sehingga kedua ujung kabel memiliki warna berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Material Konduktor Busbar: Tembaga E-Cu vs Aluminium E-Al</h2></summary>
<p><strong>Catatan:</strong> Membandingkan karakteristik listrik, termal, mekanis, kimia, serta biaya siklus hidup antara busbar tembaga elektrolitik (E-Cu) dan paduan aluminium (E-Al/6101) untuk panel MDP dan SDP.</p>
  <details>
  <summary><h3>A. Sifat Listrik, Termal, dan Mekanis Tembaga E-Cu vs Aluminium 6101</h3></summary>
  <p><strong>Catatan:</strong> Memahami parameter dasar yang memengaruhi pemilihan logam busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan konduktivitas, resistivitas, massa jenis, kalor jenis, dan kekuatan luluh antara busbar E-Cu dan E-Al sebagai input kalkulasi desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas listrik acuan: tembaga E-Cu sekitar 58 MS/m (&rho; &approx; 0,0172 &Omega;&middot;mm&sup2;/m) dibanding aluminium 6101 sekitar 35 MS/m (&rho; &approx; 0,0286 &Omega;&middot;mm&sup2;/m).</li>
    <li>Rasio kapasitas arus pada ukuran penampang sama: tembaga sekitar 1,6 kali aluminium (atau aluminium butuh luas penampang &approx; 1,6 kali untuk resistansi sama).</li>
    <li>Massa jenis tembaga (&approx; 8900 kg/m&sup3;) dibanding aluminium (&approx; 2700 kg/m&sup3;) sehingga aluminium sekitar 3 kali lebih ringan per volume.</li>
    <li>Perbandingan koefisien muai termal (&alpha;_Al lebih besar dari &alpha;_Cu) dan pengaruhnya pada kekencangan sambungan baut.</li>
    <li>Kekuatan tarik/luluh (yield strength) R_p0.2 terhadap ketahanan benturan elektrodinamik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&sigma; = konduktivitas (MS/m); &rho; = resistivitas (&Omega;&middot;m); &rho;_m = massa jenis (kg/m&sup3;); c_p = kalor jenis (J/(kg&middot;K)); R_p0.2 = kuat luluh (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan resistansi DC per meter pada 20 &deg;C: R_dc,20 = &rho;_20 / A. Untuk memperoleh resistansi setara R_Cu = R_Al, diperlukan rasio luas A_Al / A_Cu = &sigma;_Cu / &sigma;_Al &approx; 58 / 35 &approx; 1,66. Langkah analisis: hitung luas setara, bandingkan massa total (m = &rho;_m &times; A &times; L), dan periksa batas ruang selungkup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengganti busbar tembaga 1&times;40&times;10 mm (A = 400 mm&sup2;, massa &approx; 3,56 kg/m), aluminium setara resistansi membutuhkan A &approx; 664 mm&sup2; (misalnya 1&times;60&times;12 mm = 720 mm&sup2;, massa &approx; 1,94 kg/m — tetap 45% lebih ringan). Latihan: Hitung massa dan resistansi DC per meter pada 20 &deg;C untuk batang E-Cu 50&times;5 mm dan E-Al 60&times;10 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paduan tembaga-berilium atau bahan superkonduktor di luar panel tegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisika material sebelum menghitung kapasitas arus (Bab 6) dan ketahanan hubung singkat (Bab 8). Sumber: DIN 43671 (E-Cu); DIN 43670 (E-Al).</p>
  <h4>Kesalahan umum</h4><p>Mengganti busbar tembaga dengan aluminium berukuran penampang persis sama tanpa menghitung kenaikan resistansi dan rugi panas I&sup2;R.</p>
  </details>
  <details>
  <summary><h3>B. Pelapisan Permukaan Busbar: Telanjang, Timah, Perak, dan Nikel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan finishing permukaan busbar sesuai lingkungan operasi dan tipe sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis pelapisan permukaan busbar yang sesuai untuk menekan resistansi kontak dan oksidasi dalam ruang panel lembap atau korosif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku oksidasi alami tembaga (oksida menghambat kontak bila tebal) dan aluminium (lapisan Al_2O_3 sangat keras dan bersifat isolator).</li>
    <li>Pelapisan timah (tin plating) sebagai pilihan ekonomis standar untuk mencegah korosi dan mempermudah sambungan Cu-Al.</li>
    <li>Pelapisan perak (silver plating) pada kontak berarus sangat besar dan titik sambungan ACB/plug-in.</li>
    <li>Pelapisan nikel untuk aplikasi suhu kerja tinggi atau atmosfer agresif kimia.</li>
    <li>Pengaruh kekasaran dan warna permukaan terhadap nilai emisivitas radiasi (&epsilon;) busbar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Al_2O_3 = lapisan oksida aluminium isolator; &epsilon; = emisivitas permukaan radiasi (mengilap ~0,15; teroksidasi/cat ~0,4–0,9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan pelapisan: (1) identifikasi derajat polusi dan kelembapan lingkungan panel, (2) tentukan apakah ada sambungan langsung dengan logam berbeda, (3) pilih bare Cu untuk ruang kering bersih terawat atau tin/silver plating untuk keandalan kontak tinggi dan sambungan bimetallik, (4) verifikasi ketebalan pelapisan minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP pabrik makanan di area lembap dan berkadar uap garam, seluruh batang busbar E-Cu dan bidang sambungan dipilih berpelapis timah (tin-plated) agar resistansi kontak stabil. Latihan: Tentukan jenis pelapisan terbaik untuk 3 kondisi: SDP gedung kantor ber-AC, ruang panel pesisir laut, dan busbar utama dalam ruang ber-suhu tinggi 55 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses kimia elektroplating di lini produksi pabrik logam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat material (Subbab 5.A) dengan prosedur sambungan baut di Bab 9 dan radiasi termal di Bab 6. Sumber: DIN 43671 (E-Cu); DIN 43670 (E-Al).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lapisan oksida hitam pada aluminium sama konduktifnya dengan tembaga teroksidasi tipis sehingga mengabaikan penyikatan dan pelapisan pelindung.</p>
  </details>
  <details>
  <summary><h3>C. Korosi Galvanik pada Sambungan Bimetallik Cu-Al</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan dini sambungan tembaga-aluminium akibat sel elektrokimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme korosi galvanik pada antarmuka tembaga-aluminium serta menetapkan komponen sambungan yang mencegah degradasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan potensial elektrokimia antara tembaga (katoda mulia) dan aluminium (anoda aktif).</li>
    <li>Peran kelembapan udara dan kontaminan sebagai elektrolit yang mempercepat korosi pitting pada aluminium.</li>
    <li>Solusi teknis: pelat bimetallik (bimetallic transition plate/washer), pelapisan timah pada tembaga, dan pasta pelindung kontak (joint compound).</li>
    <li>Pentingnya ring pegas cakram (Belleville/conical spring washer) untuk menjaga tekanan kontak saat siklus pemuaian termal.</li>
    <li>Gejala lapangan sambungan bimetallik gagal: kenaikan suhu hot-spot, serbuk putih, dan pelonggaran baut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bimetallic washer = ring/pelat transisi Cu-Al terikat gesek (friction-welded); Belleville washer = ring pegas penyangga beban tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyambungan aman Cu-Al: (1) bersihkan permukaan aluminium dengan sikat kawat halus sambil mengoleskan joint compound antioksidan, (2) pasang pelat transisi bimetallik atau gunakan lug kabel berlapis timah, (3) susun urutan baut, ring lebar, dan ring pegas sesuai torsi pabrikan, (4) beri tanda garis torsi (torque seal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel feeder aluminium 240 mm&sup2; diterminasi pada busbar tembaga MDP; digunakan sepatu kabel bimetallik (Al-Cu) berpelapis timah dan joint compound, bukan lug tembaga biasa. Latihan: Gambarkan urutan susunan lapisan (baut, ring, busbar Cu, pelat transisi, lug Al, ring pegas, mur) dan jelaskan fungsi pencegah korosinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pengelasan eksotermis untuk elektroda pembumian bawah tanah.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti sifat pelapisan (Subbab 5.B) dan menyiapkan praktik torsi sambungan di Bab 9.B. Sumber: DIN 43671 (E-Cu); DIN 43670 (E-Al).</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan batang aluminium telanjang langsung menempel ke busbar tembaga telanjang tanpa pelat transisi atau pasta antioksidan di ruang lembap.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Biaya Siklus Hidup dan Ruang Selungkup Cu vs Al</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelayakan ekonomi dan dimensi fisik antara dua material busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun perbandingan kuantitatif antara biaya awal material, biaya selungkup lebih besar, rugi energi, dan berat angkut untuk E-Cu dan E-Al.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan harga per kilogram tembaga vs aluminium dan pengaruh fluktuasi komoditas.</li>
    <li>Penambahan volume selungkup panel (width/depth) akibat penampang aluminium yang lebih lebar.</li>
    <li>Pengaruh penghematan bobot struktur rangka dan ongkos instalasi menggunakan aluminium pada feeder panjang.</li>
    <li>Kesesuaian ukuran terminal pemutus MCCB/ACB yang umumnya dioptimalkan untuk dimensi tembaga.</li>
    <li>Matriks perbandingan keandalan jangka panjang dan kemudahan pemeliharaan gedung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TCO = Total Cost of Ownership (biaya modal awal + biaya instalasi + rugi energi selama masa pakai).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode perbandingan: (1) hitung panjang total busbar dan kebutuhan massa E-Cu vs E-Al untuk kapasitas arus sama, (2) kalikan harga per kg saat ini, (3) tambahkan biaya pelat bimetallik/pelapisan dan selungkup lebih besar untuk E-Al, (4) evaluasi kemudahan pemasangan pada terminal ACB/MCCB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP 1600 A dengan panjang busbar total 18 m, desain E-Al lebih ringan sekitar 40% tetapi memerlukan tambahan lebar selungkup 150 mm dan set adaptor bimetallik pada setiap feeder. Latihan: Susun matriks keputusan berbobot (biaya material 35%, ruang panel 25%, berat 15%, kemudahan terminasi 25%) untuk memilih antara E-Cu dan E-Al pada ruang trafo sempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peramalan harga pasar komoditas logam global atau strategi kontrak pembelian.</p>
  <h4>Keterkaitan</h4><p>Memadukan parameter fisika dan korosi Subbab 5.A–5.C ke dalam keputusan teknik nyata. Sumber: DIN 43671 (E-Cu); DIN 43670 (E-Al).</p>
  <h4>Kesalahan umum</h4><p>Memilih aluminium hanya karena harga per kilogram jauh lebih murah tanpa menghitung biaya penambahan lebar kabinet dan aksesori bimetallik.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pemilihan Material Busbar untuk MDP dan SDP</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kaidah pemilihan E-Cu atau E-Al berbasis kondisi spesifik gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan keputusan material busbar MDP/SDP secara terdokumentasi dengan mempertimbangkan arus rating, ukuran ruang panel, dan lingkungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan E-Cu mendominasi panel MDP/SDP gedung bertingkat di Indonesia (ruang terbatas, terminasi kompak, keandalan sambungan).</li>
    <li>Kondisi ideal penggunaan E-Al (rating sangat besar di luar ruang sempit, anggaran ketat, busway/riser panjang).</li>
    <li>Opsi hibrida: busbar utama E-Cu dengan kabel feeder distribusi aluminium berlug bimetallik.</li>
    <li>Verifikasi ketersediaan sertifikat komposisi kimia/konduktivitas dari pemasok batang busbar.</li>
    <li>Standar acuan mutu bahan: E-Cu F30 (DIN 43671) dan E-AlMgSi0.5 / 6101 (DIN 43670).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>E-Cu F30 = tembaga elektrolitik dengan kuat tarik minimum sekitar 300 MPa (setengah keras); E-AlMgSi0.5 = paduan aluminium konduktor listrik standar (6101).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan pemilihan: (1) periksa keterbatasan lebar/kedalaman ruang listrik, (2) evaluasi ketersediaan tenaga kerja berkeahlian sambungan bimetallik, (3) verifikasi sertifikat konduktivitas pemasok, (4) dokumentasikan spesifikasi lengkap (misalnya Cu-ETP 99,9% purity, &sigma; &ge; 57 MS/m) pada gambar fabrikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SDP lantai gedung apartemen berlokasi di shaft kecil 800&times;600 mm menetapkan E-Cu berpelapis timah untuk menjaga jarak bebas IEC 61439-1 sekaligus menekan ukuran kabinet. Latihan: Buat rekomendasi material lengkap dengan 3 alasan teknis untuk (a) LVMDP rumah sakit 2500 A dan (b) panel distribusi sementara proyek luar ruangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pembuatan busduct/busway prefab ber selungkup logam (IEC 61439-6).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengalirkan data material menuju kalkulasi ukuran arus kontinu di Bab 6. Sumber: DIN 43671 (E-Cu); DIN 43670 (E-Al).</p>
  <h4>Kesalahan umum</h4><p>Membeli batang tembaga tanpa sertifikat kemurnian sehingga konduktivitas aktual jauh di bawah 58 MS/m dan memicu panas berlebih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Busbar Sizing: Kapasitas Hantar Arus Menurut DIN 43671 dan DIN 43670</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip keseimbangan termal, pembacaan tabel dasar DIN 43671 (tembaga) dan DIN 43670 (aluminium), koreksi suhu ambien dan kenaikan suhu, serta kepadatan arus acuan.</p>
  <details>
  <summary><h3>A. Keseimbangan Termal Kondisi Tunak: Rugi Joule vs Konveksi dan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami dasar fisika penentuan kapasitas hantar arus busbar kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menafsirkan persamaan keseimbangan panas busbar pada kondisi tunak antara panas internal I&sup2;R_ac dengan pelepasan panas konveksi dan radiasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangkitan panas internal Joule: P_loss = I&sup2; &times; R_ac per satuan panjang batang.</li>
    <li>Kenaikan resistansi akibat suhu kerja: R_dc(T_c) = R_dc,20 [1 + &alpha;(T_c &minus; 20)].</li>
    <li>Mekanisme pelepasan panas melalui konveksi alami udara sekitar (sebanding dengan selisih suhu pangkat 1,25).</li>
    <li>Mekanisme pelepasan panas melalui radiasi termal Stefan-Boltzmann bergantung pada emisivitas permukaan (&epsilon;).</li>
    <li>Dampak penempatan busbar di dalam selungkup tertutup yang membatasi pertukaran udara konveksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P_loss = rugi daya per meter (W/m); R_ac = resistansi AC pada suhu kerja (&Omega;/m); &alpha; = koefisien suhu resistansi (Cu &approx; 0,00393 /K); &sigma;_SB = konstanta Stefan-Boltzmann (5,67&times;10&minus;&sup8; W/(m&sup2;&middot;K&sup4;)); &epsilon; = emisivitas permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan keseimbangan tunak: I&sup2; [R_dc,20 (1 + &alpha;(T_c &minus; 20)) &middot; k_s &middot; k_p] = W_conv + W_rad. Prosedur: (1) tetapkan suhu ambien desain T_a dan batas suhu busbar T_c, (2) hitung R_ac termasuk faktor kulit k_s dan kedekatan k_p, (3) evaluasi permukaan aktif pelepas panas S_eff, (4) selesaikan arus maksimum I sehingga panas masuk sama dengan panas keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua batang tembaga identik 50&times;10 mm membawa 800 A; batang yang dicat hitam/berselongsong dengan emisivitas tinggi (&epsilon; &approx; 0,9) mampu memancarkan energi radiasi lebih besar dibanding batang mengilap (&epsilon; &approx; 0,15), sehingga suhu operasinya lebih rendah. Latihan: Hitung peningkatan rugi daya Joule ketika suhu busbar tembaga naik dari 20 &deg;C ke 85 &deg;C pada arus tetap 1000 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika fluida komputasional (CFD) tiga dimensi di dalam ruang panel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat material Bab 5 dengan tabel praktis DIN 43671 pada Subbab 6.B. Sumber: DIN 43671; Rittal Technical Information (35/65 °C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas hantar arus busbar sebagai angka tetap tanpa memperhitungkan suhu lingkungan, ventilasi, dan kondisi permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Pembacaan Tabel Dasar DIN 43671 (E-Cu) dan DIN 43670 (E-Al)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tabel referensi arus dasar sebagai titik awal perancangan busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca arus kontinu dasar batang persegi panjang E-Cu menurut DIN 43671 dan E-Al menurut DIN 43670 pada kondisi acuan standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi acuan standar DIN 43671: suhu udara sekitar 35 &deg;C, suhu rata-rata busbar 65 &deg;C (&Delta;T = 30 K), udara diam, posisi sisi lebar vertikal.</li>
    <li>Nilai emisivitas asumsi pada tabel dasar DIN 43671 (&epsilon; = 0,4 untuk tembaga teroksidasi wajar).</li>
    <li>Contoh benchmark industri: E-Cu 30&times;10 mm memiliki I_N65 = 573 A pada 35/65 &deg;C (DIN 43671).</li>
    <li>Perbandingan rasio kapasitas DIN 43670 (aluminium) terhadap DIN 43671 (tembaga) pada dimensi penampang sama.</li>
    <li>Keterbatasan pembacaan tabel langsung saat busbar dipasang di dalam panel tertutup berderajat IP tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_N65 = arus kontinu dasar pada T_a = 35 &deg;C dan T_c = 65 &deg;C (A); &Delta;T = T_c &minus; T_a (K); E-Cu = tembaga elektrolitik; E-Al = aluminium konduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemakaian tabel: (1) tentukan arus beban rencana I_B setelah faktor ekspansi, (2) pilih ukuran batang persegi panjang standar (tebal 5 mm atau 10 mm; lebar 20–120 mm), (3) baca I_N65 pada DIN 43671/43670, (4) siapkan nilai ini untuk dikalikan faktor koreksi suhu, orientasi, dan susunan paralel di subbab berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada acuan Rittal/DIN 43671, batang E-Cu 30&times;10 mm mempunyai arus dasar I_N65 = 573 A. Untuk busbar telanjang dengan suhu ambien 35 &deg;C dan target 85 &deg;C, faktor k_2 = 1,29 dan koreksi emisivitas +8% memberikan I_N85 = 573 &times; 1,29 &times; 1,08 &approx; 798 A (&approx; 800 A). Latihan: Bandingkan kapasitas batang E-Cu 40&times;5 mm dan 40&times;10 mm serta jelaskan mengapa menggandakan tebal tidak menggandakan arus.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengutip ulang tabel pabrik lengkap untuk semua merek busbar khusus beralur (Flat-PLS).</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan persamaan termal Subbab 6.A menjadi prosedur desain praktis menuju koreksi &Delta;T di Subbab 6.C. Sumber: DIN 43671; Rittal Technical Information (35/65 °C).</p>
  <h4>Kesalahan umum</h4><p>Memakai langsung angka arus tabel ruang terbuka (open air) untuk busbar di dalam panel IP54 tanpa faktor derating.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Koreksi Kenaikan Suhu (&Delta;T = 30 K, 35 K, dan 50 K)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kapasitas arus busbar terhadap batas suhu terminal perangkat di panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai kenaikan suhu (&Delta;T) yang diizinkan dan menerapkan faktor koreksi k_2 agar tidak melampaui batas termal isolator dan terminal breaker.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan patokan kenaikan suhu umum: &Delta;T = 30 K (65 &deg;C pada T_a 35 &deg;C), &Delta;T = 35 K (70 &deg;C pada T_a 35 &deg;C), dan &Delta;T = 50 K (85 &deg;C pada T_a 35 &deg;C).</li>
    <li>Pendekatan empiris pengaruh &Delta;T: I_max sebanding dengan A^0,62 &times; &Delta;T^0,5 (DIN 43671/43670).</li>
    <li>Aturan batas penentu: suhu kerja busbar tidak boleh melebihi batas suhu kontinu terendah dari komponen terhubung (terminal MCCB, isolasi kabel keluar, isolator).</li>
    <li>Mengapa desain aman menyarankan batas maksimum suhu busbar sekitar 85 &deg;C (batas termal reserva).</li>
    <li>Dampak suhu 90–105 &deg;C terhadap penuaan isolasi PVC kabel yang terhubung langsung ke busbar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;T = kenaikan suhu konduktor di atas udara sekitar dalam selungkup (K atau &deg;C); k_2 = faktor koreksi suhu dari DIN 43671; T_limit = batas suhu komponen terhubung (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan &Delta;T desain: (1) identifikasi batas suhu kontinu terendah dari perangkat (misalnya isolasi kabel PVC 70 &deg;C atau terminal ACB), (2) kurangi dengan suhu udara dalam panel T_a,internal, (3) cari faktor k_2 yang sesuai di grafik DIN 43671, (4) hitung I_koreksi = I_N65 &times; k_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika busbar E-Cu 30&times;10 mm (I_N65 = 573 A) diizinkan naik hingga 75 &deg;C pada udara sekitar 40 &deg;C (&Delta;T = 35 K), dengan pendekatan akar rasio kenaikan suhu diperoleh skala &radic;(35/30) &approx; 1,08 sehingga kapasitas teoritis &approx; 619 A (wajib verifikasi terhadap tabel k_2 resmi). Latihan: Jelaskan mengapa kenaikan suhu &Delta;T = 50 K tidak boleh digunakan bila kabel keluar PVC berbatas 70 &deg;C diterminasi langsung ke busbar tanpa adaptor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode uji lab termokopel pada verifikasi IEC 61439-1 (dibahas di Bab 16 dan 19).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembacaan I_N65 dari Subbab 6.B dan berpasangan dengan derating suhu ambien Subbab 6.D. Sumber: DIN 43671; Rittal Technical Information (35/65 °C).</p>
  <h4>Kesalahan umum</h4><p>Memaksimalkan arus busbar pada &Delta;T = 50 K demi menghemat tembaga tanpa memeriksa apakah terminal MCCB atau kabel PVC sanggup menahan 90 &deg;C.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Koreksi Suhu Ambien Panel (35 &deg;C hingga 60 &deg;C)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan derating pada panel yang dipasang di ruang panas tropis atau tanpa pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor derating suhu ambien untuk ruang panel listrik di Indonesia (40–55 &deg;C di dalam kabinet) dan memperbesar ukuran busbar sesuai kebutuhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan suhu udara ruangan luar panel (T_amb,ruang) dengan suhu udara internal di dalam kabinet panel (T_amb,panel).</li>
    <li>Penggunaan referensi suhu ambien acuan 40 &deg;C pada berbagai panduan praktis industri (faktor 1,00).</li>
    <li>Contoh nilai derating acuan terhadap basis 40 &deg;C: 30 &deg;C (&approx; 1,07), 35 &deg;C (&approx; 1,03), 45 &deg;C (&approx; 0,97), 50 &deg;C (&approx; 0,93), 60 &deg;C (&approx; 0,85).</li>
    <li>Skenario ruang trafo sempit tanpa AC atau panel outdoor terkena radiasi matahari langsung di iklim tropis.</li>
    <li>Pengaruh ketinggian pemasangan (altitude &gt; 2000 m) terhadap kerapatan udara dan pendinginan konveksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T_amb,panel = suhu udara di dalam kompartemen busbar (&deg;C); k_T = faktor koreksi suhu ambien; T_max = suhu maksimum yang diizinkan (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pendekatan faktor suhu untuk batas T_max tetap: k_T = &radic;[(T_max &minus; T_baru) / (T_max &minus; T_acuan)]. Prosedur: (1) tetapkan suhu ruang terburuk musim panas/siang hari, (2) tambahkan perkiraan kenaikan suhu internal kabinet (umumnya +10 hingga +15 K untuk panel tertutup), (3) hitung k_T, (4) bagi arus beban dengan k_T untuk mencari kapasitas nominal minimum busbar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MDP direncanakan pada beban 1200 A di dalam ruang trafo tidak ber-AC sehingga suhu udara internal busbar mencapai 50 &deg;C (T_max = 85 &deg;C, acuan 40 &deg;C). Faktor k_T = &radic;[(85&minus;50)/(85&minus;40)] = &radic;(35/45) &approx; 0,88. Busbar wajib memiliki rating dasar minimal 1200 / 0,88 &approx; 1364 A. Latihan: Hitung kapasitas minimum yang diperlukan untuk beban SDP 600 A bila suhu internal kabinet outdoor mencapai 55 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem tata udara (HVAC) gedung untuk ruang panel.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan faktor koreksi dari Subbab 6.C dan menjadi masukan penting bagi Bab 16 (ventilasi panel). Sumber: DIN 43671; Rittal Technical Information (35/65 °C).</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu ruang kerja ber-AC (25 &deg;C) sebagai suhu ambien busbar padahal udara di dalam kompartemen tertutup dapat mencapai 45–50 &deg;C.</p>
  </details>
  <details>
  <summary><h3>E. Kepadatan Arus Acuan (A/mm&sup2;) untuk Validasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan praktis kepadatan arus sebagai pemeriksaan kewajaran awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai rentang kepadatan arus (J dalam A/mm&sup2;) untuk mengecek kewajaran desain awal busbar tembaga tanpa menggantikan kalkulasi termal resmi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang acuan kepadatan arus tembaga: 1,2–1,8 A/mm&sup2; untuk switchgear tertutup; 1,8–2,5 A/mm&sup2; untuk busbar terbuka berventilasi baik; hingga 2,0–3,0 A/mm&sup2; untuk ruang luar terbuka.</li>
    <li>Mengapa batang tebal berarus besar memiliki kepadatan arus efektif lebih rendah daripada batang tipis (rasio luas permukaan/volume dan efek kulit).</li>
    <li>Penggunaan angka kepadatan arus sebagai sanity check cepat saat meninjau gambar vendor panel.</li>
    <li>Alasan kepadatan arus aluminium selalu lebih rendah daripada tembaga akibat resistivitas lebih tinggi.</li>
    <li>Larangan menjadikan aturan praktis tunggal (misalnya '1 A/mm&sup2;' atau '2 A/mm&sup2;') sebagai bukti desain final IEC 61439.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>J = kepadatan arus (A/mm&sup2;) = I / A; A = luas penampang total satu fasa (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sanity check: (1) hitung luas penampang total A (mm&sup2;) dari usulan vendor, (2) bagi arus pengenal panel I dengan A untuk mendapatkan J, (3) bandingkan dengan rentang acuan panel tertutup (1,2–1,8 A/mm&sup2; untuk E-Cu), (4) jika J &gt; 2,0 A/mm&sup2; di dalam panel tertutup tanpa ventilasi paksa, minta bukti uji kenaikan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vendor mengusulkan busbar utama E-Cu 1&times;50&times;10 mm (A = 500 mm&sup2;) untuk LVMDP 1250 A tertutup. Kepadatan arus J = 1250 / 500 = 2,5 A/mm&sup2;, jauh melampaui rentang aman panel tertutup 1,2–1,8 A/mm&sup2; sehingga desain harus ditolak atau diperbesar. Latihan: Evaluasi usulan busbar E-Cu 2&times;80&times;10 mm untuk MDP 2000 A tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk penghitungan konduktor kabel berisolasi PVC/XLPE (diatur tabel KHA kabel PUIL 2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel DIN 43671 Subbab 6.B–6.D dan menyiapkan transisi ke efek kulit serta susunan paralel di Bab 7. Sumber: DIN 43671; Rittal Technical Information (35/65 °C).</p>
  <h4>Kesalahan umum</h4><p>Meloloskan desain busbar tipis dengan kepadatan 2,8 A/mm&sup2; di dalam panel IP54 hanya karena penampang itu pernah berhasil di ruang terbuka.</p>
  </details>
  <details>
  <summary><h3>F. Prosedur Langkah-demi-Langkah Pemilihan Penampang Awal Busbar</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh faktor arus dan suhu menjadi tabel keputusan penampang busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan alur perhitungan pemilihan penampang awal busbar fasa, netral, dan PE untuk panel MDP dan SDP secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur kerja 6 tahap: arus beban I_B, margin ekspansi, faktor suhu k_T, pemilihan batang DIN, pemeriksaan netral (full vs half size), dan pemeriksaan PE.</li>
    <li>Kapan busbar netral harus berukuran 100% (beban satu fasa/harmonik tinggi) dibanding 50% fasa.</li>
    <li>Prinsip penampang minimum busbar PE berdasarkan kapasitas termal dan ketentuan IEC 61439-1.</li>
    <li>Pencatatan asumsi suhu ambien, emisivitas, dan jarak antar-batang pada lembar kerja kalkulasi.</li>
    <li>Transisi ke tahap pengecekan lanjutan: efek kulit/paralel (Bab 7) dan hubung singkat (Bab 8).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_fasa = luas penampang fasa (mm&sup2;); A_N = luas penampang netral (mm&sup2;); A_PE = luas penampang pembumian (mm&sup2;); k_par = faktor paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain terstruktur: (1) ambil I_B desain pasca-RDF dan ekspansi, (2) koreksi terhadap suhu ambien panel dan &Delta;T target, (3) pilih konfigurasi batang tunggal atau paralel dari tabel DIN 43671/43670, (4) periksa kepadatan arus J, (5) tentukan ukuran N dan PE, (6) serahkan kandidat ke verifikasi efek AC dan hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MDP 1000 A (T_amb,panel = 45 &deg;C, E-Cu, beban kantor dominan LED/UPS harmonik) memerlukan koreksi suhu sehingga kandidat awal dipilih E-Cu 2&times;50&times;10 mm (A = 1000 mm&sup2;, J = 1,0 A/mm&sup2; nominal) dan netral penuh 2&times;50&times;10 mm atau minimal 100%. Latihan: Susun lembar pemilihan penampang awal untuk SDP 400 A beban campuran AC dan penerangan pada suhu internal 40 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penentuan torsi baut atau jarak bebas isolator (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantarkan pembaca langsung ke analisis efek kulit dan paralelisme pada Bab 7. Sumber: DIN 43671; Rittal Technical Information (35/65 °C).</p>
  <h4>Kesalahan umum</h4><p>Menyusun busbar netral berukuran setengah fasa (50%) pada gedung perkantoran yang penuh beban non-linier komputer dan lampu LED.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Efek Kulit, Efek Kedekatan, dan Susunan Busbar Paralel</h2></summary>
<p><strong>Catatan:</strong> Menganalisis fenomena elektromagnetik arus bolak-balik yang memaksa redistribusi arus pada busbar tebal dan susunan multi-batang, serta dampak orientasi pemasangan.</p>
  <details>
  <summary><h3>A. Kedalaman Kulit (&delta;) pada 50 Hz dan 60 Hz untuk Cu dan Al</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa dalam arus AC efektif mengalir pada permukaan batang busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman kulit (&delta;) untuk tembaga dan aluminium pada frekuensi 50 Hz dan 60 Hz serta menentukan batas ketebalan ekonomis batang busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme arus eddy internal yang mendorong kerapatan arus AC menjauhi inti tengah menuju permukaan.</li>
    <li>Rumus kedalaman kulit: &delta; = &radic;[&rho;(T_c) / (&pi; &middot; f &middot; &mu;_0 &middot; &mu;_r)].</li>
    <li>Nilai praktis &delta; untuk tembaga pada 50 Hz dan suhu 85 &deg;C (&rho; &approx; 2,16&times;10&minus;&sup8; &Omega;&middot;m) sekitar 10,5 mm, dan lebih tipis pada 60 Hz.</li>
    <li>Mengapa batang tembaga setebal 20 mm menciptakan zona inti tidak efektif ('dead zone') dan boros material.</li>
    <li>Alasan industri membatasi ketebalan batang busbar tunggal standar di 5 mm hingga 10 mm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&delta; = kedalaman kulit (m); &rho;(T_c) = resistivitas pada suhu kerja (&Omega;&middot;m); f = frekuensi (Hz); &mu;_0 = permeabilitas ruang hampa (4&pi;&times;10&minus;&sup7; H/m); &mu;_r &approx; 1,0 (non-magnetik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung resistivitas logam pada suhu kerja &rho;(T_c) = &rho;_20[1 + &alpha;(T_c&minus;20)], (2) masukkan nilai f (50 Hz atau 60 Hz), (3) hitung &delta;, (4) bandingkan setengah ketebalan batang (d/2) dengan &delta;; bila ketebalan melebihi 2&delta;, gunakan batang paralel tipis berjarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada f = 50 Hz dan T_c = 85 &deg;C, &rho;_Cu = 2,16&times;10&minus;&sup8; &Omega;&middot;m menghasilkan &delta; = &radic;[2,16&times;10&minus;&sup8; / (&pi; &times; 50 &times; 4&pi;&times;10&minus;&sup7; &times; 1)] &approx; 0,01046 m = 10,5 mm. Batang tebal 10 mm masih efisien, sedangkan 20 mm memboroskan bagian inti. Latihan: Hitung kedalaman kulit tembaga pada 60 Hz (85 &deg;C) dan aluminium 6101 pada 50 Hz (85 &deg;C, &rho; &approx; 3,6&times;10&minus;&sup8; &Omega;&middot;m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi medan gelombang mikro atau analisis elemen hingga (FEA) 2D penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi penjelasan elektromagnetik di balik kenaikan R_ac pada persamaan keseimbangan termal Bab 6.A. Sumber: DIN 43671; IEEE 605 Thermal/Skin-Proximity Model.</p>
  <h4>Kesalahan umum</h4><p>Memesan satu batang tembaga sangat tebal (misalnya 25 mm) untuk arus 2500 A alih-alih menggunakan beberapa batang 10 mm paralel.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Resistansi AC terhadap DC (R_ac / R_dc) dan Faktor k_s</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tambahan rugi daya Joule yang muncul pada busbar akibat frekuensi 50/60 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor efek kulit (k_s) dan membandingkan rugi daya AC aktual terhadap prediksi arus searah (DC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi faktor efek kulit k_s = R_ac / R_dc (&ge; 1,0).</li>
    <li>Hubungan k_s terhadap rasio tebal batang dan lebar batang serta frekuensi sistem.</li>
    <li>Pengaruh ketidakseragaman arus terhadap distribusi panas di tepi lebar batang persegi panjang.</li>
    <li>Mengapa sistem 60 Hz selalu mengalami penurunan kapasitas lebih besar dibanding 50 Hz pada geometri sama.</li>
    <li>Dampak beban harmonik (orde 3, 5, 7, dst.) yang menaikkan frekuensi efektif dan memperparah faktor k_s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k_s = faktor efek kulit (tanpa satuan); R_dc = resistansi DC (&Omega;/m); R_ac = resistansi efektif AC (&Omega;/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung R_dc pada suhu kerja T_c, (2) tentukan faktor k_s dari rasio geometri penampang terhadap &delta; (tabel/kurva DIN/IEC), (3) hitung R_ac = R_dc &times; k_s, (4) evaluasi rugi daya baru P_loss = I&sup2;R_ac.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batang E-Cu 100&times;10 mm (DC = 1000 mm&sup2;), efek kulit pada 50 Hz menambah resistansi efektif sekitar beberapa persen hingga belasan persen pada susunan tebal rapat; akibatnya rugi panas meningkat sebanding langsung dengan k_s. Latihan: Jelaskan perubahan kualitatif nilai k_s jika tebal busbar diperbesar dua kali lipat dan jika frekuensi sistem berubah dari 50 Hz ke 250 Hz (harmonik ke-5).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan solusi fungsi Bessel analitik untuk konduktor silinder berongga.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kedalaman kulit Subbab 7.A dan berpasangan dengan efek kedekatan k_p pada Subbab 7.C. Sumber: DIN 43671; IEEE 605 Thermal/Skin-Proximity Model.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rugi panas panel AC 2000 A hanya menggunakan nilai resistansi DC katalog 20 &deg;C tanpa faktor suhu maupun faktor efek kulit.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Efek Kedekatan (k_p) Antar-Busbar Paralel dan Antar-Fasa</h3></summary>
  <p><strong>Catatan:</strong> Memahami interaksi fluks magnetik yang membuat pembagian arus tidak merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan memitigasi efek kedekatan (proximity effect) antar-batang sejajar dalam satu fasa maupun antar-fasa berdekatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interaksi medan magnet bolak-balik antar-konduktor berjarak dekat yang menggeser arus ke sisi luar susunan batang.</li>
    <li>Ketidakseimbangan pembagian arus pada konfigurasi 3 atau 4 batang paralel dalam satu fasa (batang luar menanggung arus jauh lebih besar daripada batang tengah).</li>
    <li>Pengaruh jarak antar-fasa (phase-to-phase spacing) terhadap besarnya k_p.</li>
    <li>Pengaruh struktur baja magnetik rangka panel atau pelat penyangga yang berdekatan dengan busbar arus besar.</li>
    <li>Cara meminimalkan efek kedekatan: menjaga jarak antar-fasa, celah udara sama tebal batang, dan urutan susunan L1-L2-L3 interleaved untuk sistem arus sangat besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k_p = faktor efek kedekatan (&ge; 1,0); d = ketebalan batang (mm); s = jarak antar-batang atau antar-fasa (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: (1) pastikan jarak bebas antar-batang dalam satu fasa minimal sebesar tebal batang (d) untuk pendinginan sekaligus meredam interaksi, (2) hindari membuat cincin penutup baja feromagnetik penuh mengelilingi satu fasa saja (pemicu rugi eddy besar), (3) evaluasi kebutuhan pelat pemisah non-magnetik (aluminium/stainless 304/316).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada konfigurasi 4 batang E-Cu 100&times;10 mm paralel per fasa tanpa pemisahan fasa optimal, dua batang terluar bisa memikul hingga lebih dari 60% arus total sementara batang tengah relatif dingin. Latihan: Sebutkan 2 perubahan tata letak fisik yang menurunkan ketidakseimbangan arus pada busbar 3 batang paralel per fasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan interleaved busduct khusus di atas 5000 A secara detail.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7.B dan mendasari faktor derating susunan paralel pada Subbab 7.E. Sumber: DIN 43671; IEEE 605 Thermal/Skin-Proximity Model.</p>
  <h4>Kesalahan umum</h4><p>Memasang pelat baja karbon membentuk loop tertutup mengelilingi satu konduktor fasa tunggal 1600 A sehingga pelat tersebut memanas akibat arus eddy.</p>
  </details>
  <details>
  <summary><h3>D. Orientasi Pemasangan: Vertikal (Edge-to-Edge) vs Horizontal (Flat-Facing)</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan pendinginan konveksi alami melalui posisi geometris batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih orientasi pemasangan vertikal atau horizontal serta mengkuantifikasi penurunan kapasitas akibat posisi horizontal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek cerobong (chimney effect) pada pemasangan sisi lebar vertikal yang melancarkan aliran naik udara panas.</li>
    <li>Hambatan lapisan udara stagnan (trapped air bubble) pada pemasangan mendatar (flat horizontal).</li>
    <li>Besaran penurunan koefisien perpindahan panas konveksi pada pemasangan horizontal (sekitar 28% menurut pemodelan termal standar industri).</li>
    <li>Keterkaitan orientasi batang terhadap kekakuan mekanis (sumbu kuat vs sumbu lemah) saat menahan gaya hubung singkat.</li>
    <li>Pertimbangan kemudahan pembuatan lubang baut dan koneksi tap-off MCCB/ACB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Vertical edge = posisi sisi lebar menghadap samping sehingga udara naik bebas; Horizontal flat = posisi sisi lebar menghadap atas-bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi orientasi: (1) pilih pemasangan vertikal sebagai default untuk busbar utama berarus besar, (2) bila keterbatasan tinggi kompartemen memaksa posisi horizontal, terapkan faktor koreksi penurunan kapasitas sesuai data DIN/IEC, (3) verifikasi bahwa sumbu kuat penampang tetap menghadap arah gaya elektrodinamik utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar E-Cu 80&times;10 mm yang terpasang vertikal mampu memanfaatkan sirkulasi udara ke atas sepanjang wajah 80 mm; jika diputar mendatar, panas terjebak di permukaan atas sehingga arus kontinu harus diturunkan. Latihan: Bandingkan 2 keuntungan dan 1 keterbatasan pemasangan busbar vertikal dibanding horizontal di dalam lemari MDP selebar 800 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain heat-pipe atau sistem pendinginan cairan pada busbar khusus.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pendinginan konveksi Bab 6.A dengan susunan paralel Subbab 7.E dan kekuatan mekanis Bab 8. Sumber: DIN 43671; IEEE 605 Thermal/Skin-Proximity Model.</p>
  <h4>Kesalahan umum</h4><p>Merancang kapasitas arus panel memakai angka katalog posisi vertikal namun memasang batang secara mendatar di lantai perakitan tanpa derating.</p>
  </details>
  <details>
  <summary><h3>E. Faktor Derating Susunan 2–4 Batang Paralel dan Jarak Antar-Batang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas total aktual ketika beberapa batang dipasang paralel per fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas hantar arus gabungan untuk konfigurasi 2, 3, atau 4 batang busbar paralel per fasa dengan mempertimbangkan jarak celah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa dua batang identik paralel tidak memberikan 2,0 kali arus satu batang (lazimnya hanya sekitar 1,6&times; hingga 1,8&times; akibat efek kedekatan dan radiasi saling berhadapan).</li>
    <li>Aturan jarak celah standar antar-batang paralel: minimal sama dengan ketebalan batang (umumnya celah 10 mm untuk batang tebal 10 mm).</li>
    <li>Efek penyusutan ruang pendinginan saat jarak antar-batang diperkecil di bawah ketebalan batang.</li>
    <li>Peningkatan efisiensi susunan dengan spacer konduktor atau isolator berjarak terukur.</li>
    <li>Verifikasi ulang luas penampang total dan kepadatan arus gabungan untuk setiap fasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_total = n &times; k_par &times; I_tunggal; n = jumlah batang paralel per fasa; k_par = faktor efisiensi paralel (&lt; 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan: (1) tentukan arus target I_req setelah koreksi suhu, (2) pilih dimensi satu batang standar (misalnya 60&times;10 mm atau 80&times;10 mm), (3) uji kombinasi n = 2, 3, atau 4 batang menggunakan tabel resmi kapasitas paralel DIN 43671, (4) pastikan celah udara antar-batang sama dengan ketebalan batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu batang E-Cu 40&times;5 mm memiliki kapasitas dasar sekitar 387 A pada acuan tertentu (&Delta;T = 30 K). Jika dua batang dipasang paralel dengan celah 5 mm, kapasitas gabungan tidak mencapai 774 A, melainkan berada di kisaran 1,6–1,8 kali (sekitar 619–697 A). Latihan: Tentukan mengapa 2 batang 80&times;10 mm berjarak 10 mm lebih efisien secara termal daripada 1 batang 80&times;20 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel lengkap untuk seluruh ukuran khusus pabrikan non-standar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 mengenai kapasitas kontinu AC dan menjadi masukan dimensi langsung untuk pengujian hubung singkat di Bab 8. Sumber: DIN 43671; IEEE 605 Thermal/Skin-Proximity Model.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan arus 1 batang secara linier dengan jumlah batang (n &times; I_1) tanpa menerapkan faktor derating paralel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ketahanan Termal dan Elektrodinamik Hubung Singkat pada Busbar</h2></summary>
<p><strong>Catatan:</strong> Membahas perhitungan gaya hubung singkat, tegangan lentur, uji resonansi mekanis, dan kenaikan suhu adiabatik busbar menurut IEC 60909-0 dan IEC 60865-1:2011.</p>
  <details>
  <summary><h3>A. Arus Hubung Singkat Puncak (i_p) dan Faktor Kejutan (&kappa;) IEC 60909-0</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai arus sesaat tertinggi yang memicu gaya elektrodinamik terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus hubung singkat simetris awal (I_k'') dari data trafo dan mengonversinya menjadi arus puncak asimetris (i_p) sesuai IEC 60909-0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan arus hubung singkat tiga fasa awal: I_k'' = (c &middot; U_n) / (&radic;3 &middot; |Z_k|).</li>
    <li>Konsep faktor kejutan &kappa; sebagai fungsi rasio resistansi terhadap reaktansi jaringan (R/X).</li>
    <li>Rumus pendekatan standar: &kappa; = 1,02 + 0,98 &middot; e^(&minus;3 R/X).</li>
    <li>Persamaan arus hubung singkat puncak: i_p = &kappa; &middot; &radic;2 &middot; I_k''.</li>
    <li>Mengapa gangguan di dekat transformator besar memiliki rasio R/X kecil sehingga menghasilkan faktor &kappa; tinggi (hingga &approx; 2,0–2,1 atau lebih pada kasus khusus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_k'' = arus hubung singkat simetris awal RMS (kA); i_p = arus hubung singkat puncak (kA); &kappa; = faktor puncak; c = faktor tegangan (IEC 60909-0, umumnya 1,05–1,10 untuk tegangan rendah); Z_k = impedansi gangguan (&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) peroleh nilai I_k'' tiga fasa dan rasio R/X di titik busbar MDP dari studi aliran daya/hubung singkat, (2) hitung &kappa; = 1,02 + 0,98 e^(&minus;3 R/X), (3) hitung i_p = &kappa; &middot; &radic;2 &middot; I_k'', (4) gunakan i_p sebagai beban puncak perhitungan gaya di Subbab 8.B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP dengan I_k'' = 50 kA dan rasio R/X = 0,20, diperoleh &kappa; = 1,02 + 0,98 e^(&minus;0,6) &approx; 1,558, sehingga i_p = 1,558 &times; 1,4142 &times; 50 kA &approx; 110,2 kA (nilai puncak dapat mencapai lebih tinggi bila R/X sangat kecil). Latihan: Hitung &kappa; dan i_p untuk panel SDP dengan I_k'' = 25 kA dan R/X = 0,45.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontribusi arus hubung singkat dari ratusan motor induksi terdistribusi secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Meneruskan hasil I_k'' dari parameter jaringan ke kalkulasi gaya mekanis IEC 60865-1 pada Subbab 8.B. Sumber: IEC 60865-1:2011 (Ed. 3.0); IEC 60909-0.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai arus RMS simetris (I_k'') langsung pada rumus gaya tanpa mengalikan &kappa;&radic;2 sehingga gaya puncak terhitung terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Elektrodinamik Antar-Busbar (F_m) Menurut IEC 60865-1:2011</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya tarik atau tolak antar-fasa selama gangguan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya puncak per satuan panjang (F_m) dan gaya total antar-konduktor utama selama gangguan tiga fasa maupun dua fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum gaya Ampere/Biot-Savart untuk konduktor sejajar berarus besar.</li>
    <li>Rumus gaya puncak maksimum per meter (IEC 60865-1): F_m = (&mu;_0 / 2&pi;) &middot; (&radic;3/2) &middot; (i_p&sup2; / a_m) pada gangguan tiga fasa.</li>
    <li>Peran jarak sumbu antar-fasa efektif (a_m) dalam menekan gaya (gaya berbanding terbalik terhadap jarak).</li>
    <li>Gaya antara sub-konduktor paralel dalam satu fasa yang menarik batang saling menempel bila tanpa spacer.</li>
    <li>Perbandingan besar gaya pada gangguan dua fasa terhadap gangguan tiga fasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F_m = gaya elektrodinamik puncak per meter (N/m); &mu;_0 = 4&pi;&times;10&minus;&sup7; H/m; a_m = jarak efektif antar-sumbu fasa (m); l = jarak antar-penyangga/span (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan gaya: (1) masukkan i_p dalam ampere dan jarak antar-fasa a_m dalam meter, (2) hitung F_m untuk gangguan tiga fasa: F_m &approx; 0,1732 &times; (i_p&sup2; / a_m) &times; 10&minus;&sup6; (dalam N/m dengan i_p dalam A), (3) kalikan dengan panjang span l untuk memperoleh gaya total per bentang F = F_m &middot; l.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada i_p = 100 kA dan jarak antar-sumbu fasa a_m = 0,15 m, gaya puncak per meter sebesar F_m = 2&times;10&minus;&sup7; &times; 0,866 &times; (100.000)&sup2; / 0,15 &approx; 11.547 N/m (&approx; 1,18 ton-gaya setiap meter!). Latihan: Hitung persentase penurunan gaya F_m jika jarak antar-fasa diperbesar dari 120 mm menjadi 180 mm pada arus i_p tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya pada konduktor lentur/kabel gantung gardu induk terbuka (Bagian lain IEC 60865-1).</p>
  <h4>Keterkaitan</h4><p>Memakai nilai i_p Subbab 8.A dan menjadi beban input analisis tegangan lentur Subbab 8.C. Sumber: IEC 60865-1:2011 (Ed. 3.0); IEC 60909-0.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan spacer antar-batang paralel dalam satu fasa sehingga saat hubung singkat batang saling menghantam dan merusak isolator.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan Lentur, Momen Penampang, dan Batas Plastis Busbar</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah batang busbar sanggup menahan lenturan akibat gaya hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung momen inersia (I_tot), modulus penampang (Z_tot), momen lentur (M_m), dan tegangan lentur (&sigma;_m) terhadap batas luluh tembaga atau aluminium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kekuatan sumbu kuat (edge-to-edge) vs sumbu lemah (flat-facing) terhadap arah gaya antar-fasa.</li>
    <li>Rumus momen inersia penampang persegi panjang: I = d &middot; b&sup3; / 12 dan modulus penampang: Z = d &middot; b&sup2; / 6.</li>
    <li>Momen lentur maksimum balok menerus: M_m = F_m &middot; l&sup2; / &beta; (misalnya &beta; = 10 atau 12 sesuai jenis tumpuan).</li>
    <li>Koreksi suhu kuat luluh material (contoh: R_p0.2 tembaga turun sekitar 0,1%/&deg;C di atas 20 &deg;C).</li>
    <li>Faktor plastisitas q = 1,5 untuk penampang persegi panjang menurut IEC 60865-1 karena gangguan bersifat transien jarang terjadi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_tot = momen inersia (m&sup4;); Z_tot = modulus penampang (m&sup3;); M_m = momen lentur (N&middot;m); &sigma;_m = tegangan lentur (MPa); R_p0.2 = kuat luluh (MPa); q = faktor plastisitas (1,5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan kekuatan: (1) hitung Z_tot sesuai arah gaya terhadap orientasi batang, (2) hitung M_m dengan panjang span l, (3) hitung &sigma;_m = V_&sigma; &middot; M_m / Z_tot, (4) hitung batas izin &sigma;_limit = q &middot; R_p0.2(T_op), (5) pastikan &sigma;_m &le; &sigma;_limit; bila tidak, perpendek jarak penyangga l.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang E-Cu 80&times;10 mm (d = 0,01 m, b = 0,08 m) memiliki Z_tot = 0,01 &times; 0,08&sup2; / 6 = 1,067&times;10&minus;&sup5; m&sup3;. Pada R_p0.2(85 &deg;C) = 233,75 MPa dan q = 1,5, batas izin adalah &sigma;_limit = 350,6 MPa. Latihan: Hitung pengaruh memperpendek jarak penyangga l dari 0,8 m menjadi 0,4 m terhadap besarnya momen lentur M_m (turun menjadi 1/4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelelahan logam siklik jangka panjang atau deformasi gempa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya F_m Subbab 8.B dengan uji resonansi alami Subbab 8.D. Sumber: IEC 60865-1:2011 (Ed. 3.0); IEC 60909-0.</p>
  <h4>Kesalahan umum</h4><p>Menghitung momen inersia menggunakan sumbu salah sehingga desain tampak aman padahal gagal lentur pada arah sumbu lemah.</p>
  </details>
  <details>
  <summary><h3>D. Frekuensi Alami (f_c) dan Pemeriksaan Resonansi (50 Hz / 100 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah amplifikasi getaran yang dapat memecahkan isolator penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi alami fundamental (f_c) bentang busbar dan menilai faktor amplifikasi dinamik (V_F, V_&sigma;) terhadap frekuensi jala 50 Hz dan harmonik gaya 100 Hz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa gaya elektrodinamik berdenyut pada dua kali frekuensi sistem (2f = 100 Hz untuk sistem 50 Hz).</li>
    <li>Rumus frekuensi alami balok busbar: f_c = (c / l&sup2;) &middot; &radic;(E &middot; I_tot / m').</li>
    <li>Bahaya resonansi bila rasio frekuensi &eta; = f_c / f mendekati 1,0 (50 Hz) atau 2,0 (100 Hz).</li>
    <li>Penerapan faktor dinamik V_F (untuk gaya tumpuan) dan V_&sigma; (untuk tegangan lentur) menurut IEC 60865-1.</li>
    <li>Cara menggeser frekuensi alami menjauhi pita resonansi: memperpendek span l atau menambah kekakuan penampang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>f_c = frekuensi alami (Hz); c = koefisien kekakuan tumpuan (misal 3,56 untuk balok menerus multi-span); E = modulus elastisitas (Cu &approx; 120 GPa); m' = massa per meter (kg/m); V_F, V_&sigma; = faktor amplifikasi dinamik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek resonansi: (1) hitung massa per meter m' dan modulus elastisitas E material, (2) hitung f_c untuk jarak tumpuan l rencana, (3) hitung rasio &eta; = f_c / f, (4) bila f_c dekat dengan f atau 2f maka perbesar/perkecil l hingga aman (biasanya f_c &gt; 2f sehingga V_F = V_&sigma; = 1,0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bentang l = 0,8 m, E-Cu 80&times;10 mm (E = 120 GPa, I_tot = 4,267&times;10&minus;&sup7; m&sup4;, m' = 7,12 kg/m, c = 3,56) menghasilkan f_c = (3,56/0,64)&middot;&radic;(120&times;10&sup9;&times;4,267&times;10&minus;&sup7;/7,12) &approx; 472 Hz (&eta; = 9,44, bebas resonansi). Latihan: Evaluasi apakah mengubah span menjadi 1,8 m mendekatkan frekuensi alami ke zona bahaya 100 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis modal 3D untuk struktur kabinet lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis tegangan Subbab 8.C dan menjadi syarat kekuatan isolator di Bab 9.A. Sumber: IEC 60865-1:2011 (Ed. 3.0); IEC 60909-0.</p>
  <h4>Kesalahan umum</h4><p>Memilih jarak penyangga busbar hanya agar hemat jumlah isolator tanpa mengecek apakah frekuensi alaminya jatuh tepat di 100 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Kenaikan Suhu Adiabatik Hubung Singkat dan Batas Termal Busbar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan busbar tidak meleleh atau merusak isolasi selama durasi pemutusan gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kenaikan suhu adiabatik (&Delta;T_sc) akibat arus hubung singkat selama durasi t_fault dan memverifikasi suhu akhir terhadap batas maksimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi pemanasan adiabatik selama gangguan singkat (&le; beberapa detik): seluruh energi panas tersimpan di dalam logam tanpa pendinginan konveksi.</li>
    <li>Rumus kenaikan suhu adiabatik: &Delta;T_sc = (&rho;_res &middot; I_k''&sup2; &middot; t_fault) / (A&sup2; &middot; &rho;_m &middot; c_p).</li>
    <li>Contoh nilai batas suhu akhir pasca-hubung singkat untuk busbar telanjang (sekitar 200–250 &deg;C tergantung standar/isolasi yang menempel).</li>
    <li>Pentingnya mencocokkan t_fault dengan waktu pemutusan proteksi maksimum (misalnya 0,5 s atau 1,0 s untuk koordinasi ACB).</li>
    <li>Rumus ukuran penampang minimum termal: A_min = (I_k'' &middot; &radic;t_fault) / k_material.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;T_sc = kenaikan suhu hubung singkat (K); t_fault = durasi gangguan (s); &rho;_m = massa jenis (kg/m&sup3;); c_p = kalor jenis (Cu &approx; 385 J/(kg&middot;K)); T_final = T_op + &Delta;T_sc (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi termal singkat: (1) tetapkan arus gangguan RMS dan durasi t_fault sesuai I_cw sistem, (2) hitung &Delta;T_sc menggunakan resistivitas pada suhu kerja awal T_op, (3) jumlahkan T_final = T_op + &Delta;T_sc, (4) bandingkan dengan batas izin isolasi/penyangga yang bersentuhan dengan busbar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar E-Cu A = 800 mm&sup2; (8&times;10&minus;&sup4; m&sup2;) memikul I_k'' = 50 kA selama t_fault = 1,0 s dari suhu awal 85 &deg;C. Dengan &rho;_res = 2,16&times;10&minus;&sup8; &Omega;&middot;m, &rho;_m = 8900 kg/m&sup3;, c_p = 385 J/(kg&middot;K), diperoleh &Delta;T_sc &approx; 24,6 &deg;C sehingga T_final &approx; 109,6 &deg;C (jauh di bawah batas 250 &deg;C). Latihan: Hitung T_final jika penampang dikurangi menjadi hanya 200 mm&sup2; pada kondisi gangguan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanasan non-adiabatik pada kabel berisolasi tegangan menengah (IEC 60949/60986).</p>
  <h4>Keterkaitan</h4><p>Menutup verifikasi hubung singkat Bab 8 dan menyediakan beban mekanis bagi pemilihan isolator di Bab 9. Sumber: IEC 60865-1:2011 (Ed. 3.0); IEC 60909-0.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu trip instan (0,02 s) pada perhitungan termal busbar utama MDP yang sebenarnya ditahan 0,5 s oleh ACB kategori B.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Isolator Penyangga, Sambungan Baut, dan Jarak Bebas/Rambat</h2></summary>
<p><strong>Catatan:</strong> Membahas ketahanan mekanis isolator penyangga, torsi sambungan baut, koordinasi isolasi jarak udara/rambat menurut IEC 61439-1, dan inspeksi termografi.</p>
  <details>
  <summary><h3>A. Pemilihan Isolator Penyangga Busbar dan Kekuatan Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Memilih tumpuan mekanis yang tahan terhadap gaya hubung singkat dan suhu kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih isolator penyangga (busbar support) berdasarkan gaya reaksi dinamik, kekuatan kantilever, kelas suhu, dan ketahanan api material.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya reaksi pada tumpuan perantara: F_d = V_F &middot; &alpha;_react &middot; F_m &middot; l (faktor reaksi &alpha;_react = 1,1 untuk bentang menerus).</li>
    <li>Pengertian rating kuat lentur kantilever (cantilever strength) isolator resin epoksi atau SMC/DMC.</li>
    <li>Jarak spasi penyangga maksimum agar nilai F_d tidak melampaui rating mekanis isolator.</li>
    <li>Sifat ketahanan termal dan retardansi api (UL 94 V-0 / glow wire test) material isolator.</li>
    <li>Integrasi dudukan sisir (comb support) untuk sistem busbar multi-batang paralel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F_d = gaya desain pada isolator (N); &alpha;_react = faktor reaksi tumpuan (1,1); F_cant = batas kuat kantilever isolator (N); SMC = Sheet Moulding Compound.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) ambil nilai F_m dan V_F dari Bab 8, (2) hitung gaya desain pada tumpuan tengah F_d, (3) pastikan F_cant &gt; F_d dengan margin keselamatan memadai, (4) periksa kecocokan suhu kontinu dan indeks CTI material isolator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bentang l = 0,5 m dengan F_m = 11.547 N/m, V_F = 1,0, dan &alpha;_react = 1,1, gaya desain pada penyangga tengah sekitar 6351 N (6,35 kN); isolator dipilih dengan rating kantilever minimal &ge; 8–10 kN. Latihan: Tentukan jarak bentang maksimum yang aman jika isolator yang tersedia hanya berating kantilever 4,5 kN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas isolator porselen atau komposit gardu induk tegangan tinggi di atas 1 kV.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil beban mekanis dari Bab 8.B–8.D dan menyiapkan parameter material untuk jarak rambat Subbab 9.D. Sumber: IEC 61439-1 Tabel 1–2; IEC 60664-1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyangga plastik standar berbiaya murah yang mudah patah dan terbakar ketika menerima hentakan gaya 10 kN.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Torsi dan Tekanan Kontak Sambungan Baut Busbar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan resistansi kontak rendah dan stabil tanpa melukai logam busbar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kelas baut, diameter, torsi pengencangan, susunan ring pegas, dan aturan penandaan torque seal pada sambungan busbar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri overlap sambungan standar: panjang tumpang tindih minimal sama dengan lebar batang terkecil (overlap = lebar).</li>
    <li>Fungsi ring datar lebar untuk menyebarkan gaya tekan merata dan mencegah deformasi permanen (creep) terutama pada aluminium.</li>
    <li>Penggunaan ring pegas cakram (Belleville washer) untuk mengompensasi siklus pemuaian dan penyusutan termal.</li>
    <li>Acuan kelas kekuatan baut (misalnya grade 8.8 baja galvanis atau stainless steel A2-70) dan nilai torsi acuan M8, M10, M12.</li>
    <li>Pemberian garis cat penanda (torque seal/tamper mark) setelah verifikasi kunci torsi terkalibrasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>M_T = torsi pengencangan (N&middot;m); Overlap = panjang tumpang tindih sambungan (mm); Grade 8.8 = kuat tarik nominal 800 MPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyambungan baku: (1) pastikan bidang kontak rata, bersih, dan bebas cat/selongsong, (2) tentukan jumlah baut sesuai lebar batang (misal 2–4 baut untuk lebar 60–100 mm), (3) pasang baut beserta ring lebar dan ring pegas, (4) kencangkan bertahap memakai kunci torsi terkalibrasi hingga nilai M_T pabrikan, (5) beri tanda torque seal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan busbar E-Cu 80&times;10 mm memakai overlap 80 mm dengan 4 baut M10 grade 8.8; torsi tipikal berada pada kisaran sekitar 40–45 N&middot;m sesuai spesifikasi pabrikan/kondisi pelumasan (wajib merujuk tabel pabrikan baut). Latihan: Sebutkan 3 akibat buruk pengencangan berlebih (over-torque) pada sambungan busbar aluminium.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengelasan laser atau penyambungan brazing industri pada komponen busbar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti sambungan bimetallik Bab 5.C dan menjadi titik pemeriksaan wajib saat FAT/SAT di Bab 19. Sumber: IEC 61439-1 Tabel 1–2; IEC 60664-1.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut busbar hanya dengan kunci pas biasa tanpa kunci torsi lalu melewatkan pemberian tanda verifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Jarak Bebas Udara (Clearance) Berdasarkan U_imp (IEC 61439-1 Tabel 1)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan celah udara minimum agar tidak terjadi loncatan busur tegangan impuls.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak bebas udara minimum antara bagian bertegangan berlainan fasa atau terhadap rangka tanah berdasarkan tegangan tahan impuls pengenal (U_imp).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi clearance (IEC 61439-1 Klausul 3.6.1): jarak terpendek melalui udara antara dua bagian konduktif.</li>
    <li>Nilai minimum clearance Tabel 1 IEC 61439-1 (medan tidak homogen, derajat polusi 3, ketinggian &le; 2000 m): U_imp 4 kV &rarr; 3,0 mm; 6 kV &rarr; 5,5 mm; 8 kV &rarr; 8,0 mm; 12 kV &rarr; 14,0 mm.</li>
    <li>Hubungan tegangan kerja (U_n) dan kategori tegangan lebih (Overvoltage Category III/IV) terhadap U_imp.</li>
    <li>Pengaruh ketinggian pemasangan di atas 2000 m terhadap faktor koreksi jarak bebas udara.</li>
    <li>Pentingnya memastikan jarak clearance tidak berkurang oleh kepala baut, mur, atau ujung lug kabel yang menonjol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Clearance = jarak bebas di udara (mm); U_imp = tegangan tahan impuls pengenal (kV); Overvoltage Category = tingkat paparan surja petir/pensaklaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) identifikasi nilai U_imp terdeklarasi rangkaian (misalnya 8 kV untuk busbar utama MDP kelas 690–1000 V), (2) baca batas Tabel 1 (8,0 mm untuk 8 kV), (3) ukur jarak terpendek aktual termasuk kepala baut dan pintu panel saat tertutup, (4) beri margin desain lebih besar untuk toleransi fabrikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP dengan ACB/MCCB berating U_imp = 8 kV (seperti kelas 750–800 V U_i), clearance minimum busbar wajib &ge; 8,0 mm (praktik pabrikan sering menjaga &ge; 14 mm di sisi line breaker untuk margin ekstra). Latihan: Tentukan apakah jarak udara 6 mm antara kepala baut fasa L1 dengan rangka baja panel memenuhi syarat U_imp = 8 kV.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji impuls tegangan tinggi laboratorium secara rinci (ditinjau ringkas pada Bab 19).</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan jarak rambat (creepage) pada Subbab 9.D dan tata letak mekanis Bab 15. Sumber: IEC 61439-1 Tabel 1–2; IEC 60664-1.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak bebas hanya di antara dua sisi batang tembaga tanpa memperhitungkan tonjolan kepala baut atau defleksi pintu saat ditekan.</p>
  </details>
  <details>
  <summary><h3>D. Jarak Rambat (Creepage) Berdasarkan U_i, Derajat Polusi, dan CTI</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan tracking permukaan isolator akibat debu dan kelembapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak rambat minimum sepanjang permukaan isolator berdasarkan tegangan isolasi pengenal (U_i), derajat polusi 3, dan kelompok material CTI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi creepage distance (IEC 61439-1 Klausul 3.6.2): jarak terpendek sepanjang permukaan bahan isolator padat antara dua bagian konduktif.</li>
    <li>Aturan mutlak: jarak rambat tidak pernah boleh lebih kecil daripada jarak bebas udara (creepage &ge; clearance).</li>
    <li>Pengelompokan derajat polusi mikro-lingkungan (1 hingga 4); panel industri dan gedung komersial umumnya mengacu Derajat Polusi 3.</li>
    <li>Klasifikasi kelompok material isolasi menurut Comparative Tracking Index (CTI): Grup I (&ge; 600), Grup II (400–599), Grup IIIa/IIIb (100–399).</li>
    <li>Catatan bahwa grup material IIIb tidak direkomendasikan pada derajat polusi 3 di atas 630 V.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Creepage = jarak rambat permukaan (mm); U_i = tegangan isolasi pengenal (V); CTI = Comparative Tracking Index (indeks ketahanan pelacakan listrik permukaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan: (1) pastikan U_i rangkaian (misal 690 V atau 800 V), (2) tetapkan derajat polusi (umumnya 3), (3) periksa sertifikat CTI material penyangga, (4) baca Tabel 2 IEC 61439-1, (5) gunakan alur/rusuk (ribs) pada permukaan isolator bila jarak lurus fisik sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemutus daya berating U_i = 750–800 V dengan derajat polusi 3, standar IEC 61439-1 Tabel 2 mensyaratkan jarak rambat minimum 12,5 mm (untuk grup material umum yang sesuai). Latihan: Jelaskan mengapa permukaan isolator beralur bergelombang dapat memiliki jarak rambat jauh lebih besar daripada tinggi fisiknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pengujian tetesan elektrolit laboratorium CTI sesuai IEC 60112.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi isolasi udara Subbab 9.C dan diterapkan langsung pada desain kompartemen Bab 15. Sumber: IEC 61439-1 Tabel 1–2; IEC 60664-1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan isolator bekas atau berdebu konduktif tebal di ruangan lembap yang secara efektif memangkas jarak rambat dan memicu flashover.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi Termografi Inframerah pada Titik Sambungan Busbar</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi sambungan baut longgar atau hot-spot sebelum berkembang menjadi kebakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan dan menafsirkan inspeksi termografi inframerah (IR) pada sambungan busbar MDP/SDP dalam kondisi berbeban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan teknis sambungan kendor menaikkan resistansi kontak lokal sehingga menciptakan anomali panas (&Delta;T).</li>
    <li>Pengaturan kamera IR yang benar: nilai emisivitas permukaan (&epsilon; tembaga mengilap vs tape isolasi hitam/pelapis).</li>
    <li>Pengaruh beban saat inspeksi: evaluasi termografi bermakna dilakukan saat arus minimal sekitar 30–50% beban nominal atau dikoreksi kuadrat beban.</li>
    <li>Kriteria klasifikasi tingkat keparahan &Delta;T relatif antar-fasa sejenis (misal perbedaan kecil vs kritis yang menuntut perbaikan segera).</li>
    <li>Penerapan jendela inspeksi IR (IR viewing window) agar teknisi tidak perlu membuka pintu panel bertegangan tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;T_IR = selisih suhu titik sambungan terhadap fasa referensi atau ambien (&deg;C); &epsilon; = emisivitas yang disetel pada kamera termografi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi: (1) pastikan kondisi beban stabil dan catat arus tiap fasa dengan tang ampere, (2) bidik sambungan sejenis pada tiga fasa dengan sudut sama, (3) sesuaikan setelan emisivitas (atau tempel target hitam ber-emisivitas dikenal), (4) bandingkan &Delta;T antar-fasa dan dokumentasikan foto termal + foto visual untuk jadwal perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP berbeban 60% rata-rata, sambungan baut L1 terbaca 62 &deg;C, L2 64 &deg;C, sedangkan L3 mencapai 104 &deg;C (&Delta;T &approx; +40 &deg;C di atas fasa lain). Kondisi ini diklasifikasikan kritis sehingga dijadwalkan shutdown terencana untuk pengecekan ulang permukaan dan torsi. Latihan: Jelaskan mengapa membidik tembaga mengilap tanpa koreksi emisivitas menghasilkan pembacaan suhu semu yang terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian ultrasonik korona tegangan menengah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 tentang integritas fisik busbar dan menghubungkannya dengan perawatan pemutus di Bab 11 dan K3 panel di Bab 17. Sumber: IEC 61439-1 Tabel 1–2; IEC 60664-1.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu busbar dengan kamera IR saat panel baru berbeban 5% lalu menyimpulkan seluruh sambungan dalam kondisi sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemutus Tenaga MCCB: Konstruksi, Rating, dan Kurva Trip</h2></summary>
<p><strong>Catatan:</strong> Menguraikan spesifikasi teknis Molded Case Circuit Breaker (MCCB) sebagai pengaman feeder dan incomer menengah berdasarkan IEC 60947-2:2024.</p>
  <details>
  <summary><h3>A. Arsitektur MCCB, Rentang Arus, dan Fungsi Isolasi Tampak</h3></summary>
  <p><strong>Catatan:</strong> Mengenali konstruksi fisik MCCB dan perannya pada MDP/SDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi bagian utama MCCB, rentang arus kerjanya (16 A hingga 1600 A), dan syarat tanda kelayakan isolasi (suitability for isolation) sesuai IEC 60947-2:2024.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur selungkup cetakan (molded case) kedap yang membungkus kontak, ruang pemadam busur (arc chute), mekanisme operasi, dan unit trip.</li>
    <li>Rentang arus tipikal MCCB: sekitar 16 A hingga 1600 A sebagai feeder cabang, motor, atau incomer panel menengah.</li>
    <li>Peran ruang pemadam busur (de-ion plates) dalam memecah dan mendinginkan busur listrik saat pemutusan.</li>
    <li>Makna tanda kelayakan isolasi tampak: tuas tidak dapat menunjuk posisi OFF jika kontak utama belum terbuka penuh.</li>
    <li>Pembedaan konstruksi MCCB tersegel (consumable setelah gangguan berat) dibanding ACB yang dapat diservis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MCCB = Molded Case Circuit Breaker; Arc chute = kisi pelat logam pemadam busur listrik; Suitability for isolation = jaminan pemisahan galvanis aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal: (1) pastikan arus nominal berada dalam rentang MCCB, (2) tentukan apakah MCCB membutuhkan fungsi isolasi untuk pemeliharaan sisi beban, (3) verifikasi simbol isolasi pada pelat nama, (4) periksa apakah instalasi memerlukan versi 3-pole atau 4-pole.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Feeder utama ke SDP lantai 3 berarus 220 A menggunakan MCCB 4-pole 250 AF dengan tanda isolasi tampak sehingga teknisi dapat mengunci tuas (padlock) saat perawatan panel lantai. Latihan: Sebutkan 3 perbedaan fisik dan perawatan antara MCCB dan ACB pada arus 1000 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontaktor beban motor maupun pemutus miniatur rumah tangga MCB.</p>
  <h4>Keterkaitan</h4><p>Menerapkan standar IEC 60947-2 Bab 2.C ke komponen fisik yang dipasang pada busbar Bab 6–9. Sumber: IEC 60947-2:2024 (MCCB).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sakelar MCCB dapat digunakan sebagai sakelar isolasi aman tanpa memeriksa tanda suitability for isolation.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Tegangan Pengenal: U_e, U_i, dan U_imp pada MCCB</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketahanan dielektrik MCCB sesuai lingkungan tegangan panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tegangan kerja (U_e), tegangan isolasi (U_i), dan tegangan tahan impuls (U_imp) pada datasheet MCCB dan memilih nilainya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>U_e (Rated Operational Voltage): tegangan kerja kontinu yang menentukan rating I_cu/I_cs pemutus.</li>
    <li>U_i (Rated Insulation Voltage): tegangan maksimum pengujian isolasi kontinu (contoh: U_i = 800 V untuk U_e = 690 V AC).</li>
    <li>U_imp (Rated Impulse Withstand Voltage): ketahanan terhadap lonjakan surja sesaat (contoh: 8 kV untuk kelas 690 V).</li>
    <li>Pengaruh kenaikan tegangan U_e terhadap penurunan nilai I_cu (sebuah MCCB mungkin 50 kA pada 415 V tetapi hanya 10 kA pada 690 V).</li>
    <li>Persyaratan derajat polusi (umumnya Pollution Degree 3) pada penentuan rating isolasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U_e = tegangan kerja pengenal (V); U_i = tegangan isolasi pengenal (V); U_imp = tegangan tahan impuls pengenal (kV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan datasheet: (1) pastikan U_e &ge; tegangan antarfasa tertinggi sistem (400 V / 415 V), (2) baca nilai I_cu/I_cs tepat pada baris U_e tersebut, (3) pastikan U_i &ge; U_e dan cocokkan U_imp dengan jarak bebas udara panel (Bab 9.C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah MCCB memiliki spesifikasi U_i = 800 V, U_imp = 8 kV, serta I_cu = 50 kA pada 380/415 V dan 20 kA pada 690 V. Untuk MDP gedung 400 V, nilai pemutusan yang berlaku adalah 50 kA, bukan angka 690 V. Latihan: Mengapa U_i wajib lebih tinggi dari U_e pada spesifikasi pemutus daya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian dielektrik pabrik tegangan menengah.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan U_imp komponen dengan Tabel 1 IEC 61439-1 di Bab 9.C. Sumber: IEC 60947-2:2024 (MCCB).</p>
  <h4>Kesalahan umum</h4><p>Membaca kapasitas pemutusan I_cu dari kolom tegangan 230 V lalu menggunakannya untuk sistem tiga fasa 400 V.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitas Pemutusan I_cu, I_cs, dan I_cm (O-t-CO vs O-t-CO-t-CO)</h3></summary>
  <p><strong>Catatan:</strong> Memilih keandalan layanan MCCB setelah menghadapi gangguan hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan I_cu, I_cs, dan I_cm serta memilih rasio I_cs/I_cu (50%, 75%, atau 100%) sesuai kekritisan beban gedung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>I_cu (ultimit): arus hubung singkat maksimum yang dapat diputus dengan urutan uji O &ndash; t &ndash; CO (tidak wajib kembali beroperasi normal sesudahnya).</li>
    <li>I_cs (layanan): arus hubung singkat yang dapat diputus dengan urutan uji O &ndash; t &ndash; CO &ndash; t &ndash; CO dan breaker harus tetap mampu menyalurkan arus normal.</li>
    <li>Rasio umum I_cs = 50%, 75%, atau 100% dari I_cu; rekomendasi I_cs = 100% I_cu untuk beban kritis seperti rumah sakit dan pusat data.</li>
    <li>I_cm (making capacity): arus puncak maksimum yang sanggup ditutup saat terjadi gangguan (sebanding dengan I_cu &times; faktor n menurut faktor daya).</li>
    <li>Pencocokan I_cu/I_cs terhadap arus hubung singkat prospektif maksimum di titik pemasangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>O = Open (buka); CO = Close-Open (tutup-buka); t = jeda waktu standar pengujian; n = pengali faktor daya untuk I_cm (contoh PF 0,5 &rarr; n = 1,7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kA: (1) peroleh I_k'' di titik panel dari studi hubung singkat, (2) pilih MCCB dengan I_cu &ge; I_k'' (idealnya I_cs &ge; I_k'' untuk kontinuitas tinggi), (3) periksa kecukupan I_cm terhadap arus puncak i_p jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SDP gedung bertingkat dengan I_k'' = 28 kA, pemilihan MCCB I_cu = 36 kA dengan I_cs = 100% I_cu (= 36 kA) menjamin breaker dapat kembali dioperasikan normal pasca-gangguan dibandingkan unit I_cs = 50% (= 18 kA). Latihan: Bandingkan risiko operasional jika feeder lift utama memakai MCCB I_cu = 36 kA / I_cs = 18 kA pada lokasi ber-I_k'' = 25 kA.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail rangkaian uji osilografi laboratorium penguji IEC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan nilai I_k'' dan i_p dari Bab 8.A ke pemilihan pemutus feeder dan dilanjutkan ke ACB di Bab 11. Sumber: IEC 60947-2:2024 (MCCB).</p>
  <h4>Kesalahan umum</h4><p>Memilih MCCB hanya berdasarkan nilai I_cu tanpa memperhatikan rasio I_cs pada instalasi gedung berbeban kritis.</p>
  </details>
  <details>
  <summary><h3>D. Unit Trip Termal-Magnetik vs Elektronik (LSI dan LSIG)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan karakteristik pemutusan arus lebih dan hubung singkat terhadap jenis beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara trip unit termal-magnetik dan trip unit elektronik (LSI/LSIG) serta menjelaskan fungsi masing-masing dial penyetelan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trip unit termal-magnetik: elemen bimetal untuk beban lebih (L) dan koil solenoid magnetik untuk hubung singkat seketika (I).</li>
    <li>Trip unit elektronik: sensor CT internal dan mikroprosesor untuk akurasi tinggi, kestabilan suhu, serta fitur proteksi lebih lengkap.</li>
    <li>Empat fungsi proteksi: L (Long-time / overload), S (Short-time delay), I (Instantaneous), dan G (Ground-fault).</li>
    <li>Kelebihan penyetelan halus (I_r = 0,4&ndash;1,0 &times; I_n) pada trip unit elektronik untuk mengikuti kenaikan beban bertahap.</li>
    <li>Pengaruh suhu ambien ruang panel terhadap pergeseran kurva trip bimetal (memerlukan derating termal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_r = arus setelan beban lebih (A); I_sd = arus setelan tunda singkat; t_sd = waktu tunda singkat (s); I_i = arus setelan seketika; I_g = arus setelan gangguan tanah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan: (1) gunakan termal-magnetik untuk feeder standar tanpa tuntutan selektivitas waktu rumit, (2) pilih elektronik LSI/LSIG bila panel memerlukan penundaan waktu selektivitas, pengaturan arus fleksibel, atau proteksi gangguan tanah, (3) pastikan rasio derating suhu terpasang diterapkan bila suhu kabinet &gt; 40 &deg;C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Feeder utama MCCB 400 A untuk panel AC disetel trip unit elektronik I_r = 0,8 &times; 400 A = 320 A, sehingga selaras dengan ukuran kabel 185 mm&sup2;. Latihan: Jelaskan fungsi masing-masing kode huruf L, S, I, dan G pada trip unit MCCB 630 A yang menyuplai ruang server.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan perangkat keras mikroprosesor atau pemrograman firmware di dalam unit trip.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman penyetelan kurva proteksi untuk koordinasi selektivitas di Bab 12. Sumber: IEC 60947-2:2024 (MCCB).</p>
  <h4>Kesalahan umum</h4><p>Menyetel nilai I_r lebih tinggi daripada KHA kabel feeder yang dilindungi sehingga kabel terbakar sebelum breaker trip.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan Fixed, Plug-in, dan Aksesori Proteksi Internal MCCB</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan operasi jarak jauh, sinyal status, dan pemeliharaan cepat pada SDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih varian pemasangan fixed atau plug-in serta menentukan aksesori internal MCCB (shunt trip, UVT, kontak bantu, rotary handle).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi fixed (baut langsung) vs plug-in (basis terpisah untuk penggantian cepat tanpa membongkar koneksi kabel utama).</li>
    <li>Aksesori kendali pemutusan: Shunt Trip (MX/SHT) untuk buka jarak jauh (misalnya tombol emergency stop/alarm kebakaran) dan Under-Voltage Release (MN/UVT).</li>
    <li>Aksesori pemantauan: kontak bantu posisi OF (ON/OFF), SD (Trip), dan SDE (Fault trip).</li>
    <li>Penggunaan extended rotary handle pada pintu panel dan padlocking untuk keselamatan kerja LOTO.</li>
    <li>Ruang pemasangan aksesori dan terminasi kabel kontrol terpisah dari jalur daya utama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MX/SHT = Shunt Trip Coil; MN/UVT = Under-Voltage Release; OF = Aux Contact ON/OFF; SD = Alarm Contact Trip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konfigurasi aksesori: (1) tentukan apakah MCCB harus trip otomatis saat sinyal kebakaran aktif (tambah MX), (2) pilih kontak bantu yang diperlukan sistem indikator pintu atau BMS, (3) verifikasi tegangan kontrol aksesori (230 V AC atau 24 V DC), (4) pastikan posisi pemasangan rotary handle menjaga IP rating pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCCB incomer SDP lantai dilengkapi shunt trip 230 V AC terhubung ke panel alarm kebakaran gedung dan kontak OF/SD menuju lampu indikator pintu panel. Latihan: Tentukan aksesori yang tepat untuk MCCB yang harus langsung trip saat tegangan suplai turun di bawah 70%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logika otomasi pemadam kebakaran atau pengkabelan modul input PLC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 mengenai MCCB dan membuka transisi menuju Air Circuit Breaker (ACB) di Bab 11. Sumber: IEC 60947-2:2024 (MCCB).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rating tegangan koil shunt trip saat memesan aksesori sehingga koil terbakar saat pertama kali diuji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemutus Tenaga ACB: Aplikasi Incomer, Coupler, dan Perawatan</h2></summary>
<p><strong>Catatan:</strong> Membahas Air Circuit Breaker (ACB) untuk arus besar (630–6300 A) sebagai incomer utama dan bus coupler pada LVMDP berdasarkan IEC 60947-2:2024.</p>
  <details>
  <summary><h3>A. Rentang Arus ACB dan Peran Utamanya pada MDP/LVMDP</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan dan mengapa ACB digunakan pada bagian hulu distribusi gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi penerapan ACB (630 A hingga 6300 A) sebagai pemutus utama trafo, genset, bus coupler, dan feeder berdaya sangat besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang arus nominal ACB tipikal dari 630 A sampai 6300 A pada tegangan hingga 1000 V AC.</li>
    <li>Penggunaan utama pada LVMDP: incomer PLN/trafo, incomer genset, dan bus coupler pemisah dua seksi busbar.</li>
    <li>Konstruksi terbuka/modular dengan ruang pemadam busur udara berkapasitas besar yang dapat dibersihkan dan diperiksa.</li>
    <li>Kelebihan ketersediaan suku cadang (kontak utama, arc chute, koil) dibanding pemutus tersegel.</li>
    <li>Integrasi unit trip elektronik mikroprosesor canggih dengan kemampuan pencatatan gangguan (event log) dan komunikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ACB = Air Circuit Breaker; Bus Coupler = pemutus penghubung dua seksi busbar terpisah; Incomer = pemutus masuk utama panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penempatan pada arsitektur MDP: (1) identifikasi arus sekunder transformator (misal 1000 kVA &approx; 1443 A &rarr; ACB 1600 A), (2) tentukan konfigurasi 1-incomer atau 2-incomer + bus coupler, (3) pastikan akses ruang gerak mekanis draw-out di depan kubikel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gedung dengan 2 trafo 1250 kVA (I_n &approx; 1804 A) menggunakan dua ACB 2000 A sebagai incomer dan satu ACB 2000 A sebagai bus coupler dengan interlock 2-dari-3. Latihan: Tentukan ukuran ACB incomer minimum (standar IEC) untuk transformator distribusi 1600 kVA, 400 V AC, 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemutus tenaga vakum (VCB) atau SF6 untuk jaringan tegangan menengah 20 kV.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan pemutus MCCB Bab 10 dan menyiapkan spesifikasi selektivitas kategori B pada Subbab 11.B. Sumber: IEC 60947-2:2024 (ACB Kategori B).</p>
  <h4>Kesalahan umum</h4><p>Memakai MCCB biasa di posisi incomer MDP 2000 A padahal arsitektur menuntut tahanan singkat I_cw tinggi dan servis jangka panjang.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas Tahan Singkat I_cw dan Kategori Pemanfaatan B</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ACB mampu menunda pemutusan demi selektivitas penuh pada sistem utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kategori pemanfaatan A dan B pada IEC 60947-2:2024 serta mencocokkan nilai I_cw dan durasi tunda terhadap arus gangguan MDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Kategori A: tidak dirancang dengan penundaan waktu singkat disengaja untuk selektivitas hubung singkat.</li>
    <li>Definisi Kategori B: dirancang memiliki penundaan waktu singkat (adjustable short-time delay) dan wajib memiliki rating I_cw.</li>
    <li>Makna teknis I_cw (misalnya 50 kA selama 1 detik): arus yang sanggup ditahan tanpa repulsi kontak berbahaya maupun kerusakan termal.</li>
    <li>Hubungan I_cw dengan I_cu (pada banyak ACB kelas atas, nilai I_cw mendekati atau sama dengan I_cu).</li>
    <li>Pengaruh pengaturan tunda waktu (t_sd) agar tidak melebihi batas ketahanan I&sup2;t busbar dan kabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_cw = Rated Short-Time Withstand Current (kA untuk 0,5 s, 1 s, atau 3 s); t_sd = short-time delay (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi I_cw: (1) pastikan ACB berlabel Kategori B, (2) periksa I_cw &ge; I_k'' di titik busbar MDP, (3) pastikan waktu tunda proteksi S (t_sd) &le; durasi deklarasi I_cw (biasanya &le; 0,4–0,5 s pada gedung agar energi busur tetap terkendali), (4) selaraskan dengan I_cw busbar (Bab 8.E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ACB 2500 A Kategori B memiliki I_cu = I_cs = 65 kA dan I_cw = 50 kA (1 s). Pada MDP ber-I_k'' = 42 kA, ACB dapat menunda trip selama 200–300 ms agar MCCB hilir memutus gangguan terlebih dahulu. Latihan: Jelaskan mengapa kategori A dan B menunjukkan fungsi koordinasi sistem, bukan sekadar label kualitas pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan detail mekanisme gaya elektromagnetik pendorong kontak di dalam ACB.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ketahanan hubung singkat busbar Bab 8 dengan koordinasi selektivitas waktu di Bab 12. Sumber: IEC 60947-2:2024 (ACB Kategori B).</p>
  <h4>Kesalahan umum</h4><p>Menyetel tunda waktu short-time (t_sd) sebesar 1,0 s pada sistem yang busbar atau breaker-nya hanya tersertifikasi untuk 0,5 s.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Fixed vs Withdrawable (Posisi Connected, Test, Isolated)</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan keselamatan isolasi fisik dan kecepatan penggantian saat pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan varian ACB fixed dan withdrawable (draw-out) serta menjelaskan fungsi tiga posisi operasional pada rangka cradle menurut IEC 61439-2:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan ACB fixed (terpasang mati dengan baut) dan withdrawable (unit bergerak di atas cradle/cassette).</li>
    <li>Tiga posisi baku unit withdrawable (IEC 61439-2:2020 Klausul 3.2.102–3.2.103): Connected, Test (sirkuit utama terbuka, kontrol terhubung), dan Isolated (jarak isolasi tampak pada daya maupun kontrol).</li>
    <li>Fungsi safety shutter otomatis yang menutup kontak busbar bertegangan saat ACB ditarik keluar.</li>
    <li>Keunggulan penggantian unit cadangan cepat dalam hitungan menit tanpa mematikan busbar bila arsitektur mengizinkan.</li>
    <li>Konsekuensi ruang kedalaman panel dan biaya awal yang lebih tinggi pada versi withdrawable.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cradle/Chassis = rangka tetap tempat ACB draw-out masuk; Shutter = penutup isolasi pengaman kontak busbar; Test position = posisi uji sirkuit bantu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemindahan posisi aman: (1) pastikan ACB dalam posisi OPEN (terputus) dan pegas terlepas bila disyaratkan, (2) masukkan engkol racking untuk memindah ke posisi TEST guna menguji tripping kontrol, (3) lanjutkan ke posisi ISOLATED hingga indikator terkunci sebelum melepas unit, (4) pastikan shutter tertutup penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LVMDP rumah sakit memakai ACB withdrawable agar pengujian rutin koil shunt trip dan kontak bantu dapat dilakukan pada posisi TEST tanpa menyalakan beban utama. Latihan: Gambarkan perbedaan kondisi rangkaian utama dan rangkaian kontrol pada ketiga posisi: Connected, Test, dan Isolated.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian isolasi menggunakan alat hi-pot AC pada unit yang sudah dilepas.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan konstruksi Form 3b/4b di Bab 13 dan keselamatan kerja LOTO di Bab 17. Sumber: IEC 60947-2:2024 (ACB Kategori B).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menarik ACB dari cradle saat beban masih terhubung atau tanpa memastikan tombol OPEN telah ditekan.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Pengisian Pegas, Motor Charging, dan Koil Kendali</h3></summary>
  <p><strong>Catatan:</strong> Memahami pengoperasian mekanis dan elektrik ACB secara lokal maupun jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang konfigurasi pengoperasian ACB menggunakan tuas manual, motor charging, closing coil (XF), shunt trip (MX), dan UVT (MN).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip penyimpanan energi pegas (spring-charged mechanism) untuk memastikan kecepatan penutupan kontak konstan.</li>
    <li>Peran motor charging (MCH) untuk mengisi ulang pegas otomatis setelah penutupan sehingga siap untuk operasi berikutnya.</li>
    <li>Fungsi closing coil (XF) untuk menutup breaker secara elektrik jarak jauh atau dari sistem transfer daya.</li>
    <li>Fungsi shunt trip (MX) untuk membuka jarak jauh dan UVT (MN) untuk mencegah penutupan saat tegangan suplai rendah.</li>
    <li>Indikator mekanis wajib di muka ACB: status kontak (ON/OFF), status pegas (charged/discharged), dan tombol tekan lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>MCH = Motor Charging Mechanism; XF = Closing Release Coil; MX = Opening/Shunt Trip Coil; MN = Under-Voltage Release.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kendali: (1) pastikan sumber tegangan kontrol koil (misal 230 V AC atau 24/110 V DC) sesuai pelat nama, (2) cek urutan keselamatan interlock sebelum memberi sinyal XF, (3) uji fungsi buka darurat lewat MX secara rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem AMF/ATS sederhana, ACB PLN dilengkapi MCH, XF, dan MX agar transfer suplai dari PLN ke genset dapat dieksekusi dengan interlock elektrik-mekanis yang aman. Latihan: Jelaskan mengapa ACB membutuhkan tegangan kontrol DC baterai pada instalasi kritis yang rentan kehilangan tegangan AC utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman pengontrol ATS otomatis berbasis PLC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras ACB dengan bahasan interlock di Bab 18.C. Sumber: IEC 60947-2:2024 (ACB Kategori B).</p>
  <h4>Kesalahan umum</h4><p>Memasang koil UVT pada sistem tanpa catu daya cadangan yang stabil sehingga breaker berulang kali trip saat terjadi kedip tegangan sesaat.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan MCCB vs ACB pada Zona Tumpang Tindih 800–1600 A</h3></summary>
  <p><strong>Catatan:</strong> Memilih pemutus yang paling rasional secara teknis dan ekonomis pada rentang menengah-besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pilihan antara MCCB rangka besar dan ACB rangka kecil pada arus 800 A hingga 1600 A berdasarkan I_cw, selektivitas, dan biaya kepemilikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan MCCB 800–1600 A: ukuran kompak, harga awal lebih rendah, tanpa perawatan mekanis internal.</li>
    <li>Keunggulan ACB 800–1600 A: kategori B dengan I_cw tinggi, konstruksi withdrawable, dapat diservis pasca-gangguan.</li>
    <li>Faktor penentu utama: apakah lokasi tersebut menuntut penundaan waktu selektivitas terhadap feeder di bawahnya.</li>
    <li>Kesesuaian lingkungan: ruang panel sempit vs ruang trafo gedung besar dengan skema sinkronisasi.</li>
    <li>Pertimbangan masa pakai dan ketersediaan suku cadang jangka panjang (10–20 tahun).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tumpang tindih frame = zona arus 800–1600 A tempat produk MCCB dan ACB sama-sama tersedia di katalog pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan pemilihan: (1) periksa kebutuhan I_cw dan selektivitas penuh terhadap feeder hilir, (2) bila membutuhkan tunda waktu penuh dan posisi withdrawable maka pilih ACB, (3) bila sebagai feeder tunggal berbiaya terbatas dan studi selektivitas energi memadai maka MCCB dapat diterima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Incomer MDP gedung kantor 1250 A yang menyuplai 8 MCCB feeder 160–400 A memilih ACB 1250 A Kategori B (withdrawable) demi selektivitas penuh; sementara feeder chiller 1000 A di hilirnya memakai MCCB 1000 A. Latihan: Tentukan pilihan terbaik (MCCB atau ACB) untuk incomer 1000 A gedung data center Tier III beserta 2 alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan harga spesifik merek dagang di pasaran.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan dua perangkat proteksi utama (Bab 10–11) sebelum memasuki koordinasi penuh di Bab 12. Sumber: IEC 60947-2:2024 (ACB Kategori B).</p>
  <h4>Kesalahan umum</h4><p>Memilih pemutus pada arus 1250 A hanya dari harga pembelian termurah tanpa memeriksa konsekuensi pemadaman total (blackout) akibat gagalnya selektivitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Koordinasi Proteksi, Selektivitas, dan Cascading</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip diskriminasi proteksi agar gangguan lokal hanya memutus pemutus terdekat, bukan mematikan seluruh gedung.</p>
  <details>
  <summary><h3>A. Jenis Selektivitas: Arus, Waktu, dan Energi</h3></summary>
  <p><strong>Catatan:</strong> Memahami tiga mekanisme utama agar breaker hulu dan hilir bekerja berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan selektivitas arus, selektivitas waktu, dan selektivitas energi beserta batas keberlakuannya (total vs parsial).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selektivitas arus (current discrimination): mengandalkan perbedaan ambang pickup sesaat I_i antara pemutus hulu dan hilir.</li>
    <li>Selektivitas waktu (time discrimination): pemutus hulu Kategori B menunda trip selama t_sd sehingga pemutus hilir memutus lebih dulu.</li>
    <li>Selektivitas energi (energy discrimination): memanfaatkan karakteristik pembatasan arus (current limiting) MCCB/MCB hilir sehingga energi I&sup2;t tidak cukup memicu unit hulu.</li>
    <li>Perbedaan selektivitas total (hingga I_k'' maksimum) dan selektivitas parsial (hanya hingga batas arus selektivitas I_s).</li>
    <li>Penggunaan tabel koordinasi teruji dari pabrikan untuk pasangan pemutus satu merek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>I_s = batas arus selektivitas (kA); I&sup2;t = energi termal tembus (A&sup2;s); Selektivitas total = hanya pemutus terdekat yang trip sampai batas I_k'' lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan: (1) identifikasi arus hubung singkat maksimum di titik pemutus hilir, (2) periksa tabel koordinasi pabrikan untuk pasangan hulu-hilir, (3) bila nilai selektivitas tabel &ge; I_k'' lokal maka selektivitas total tercapai, (4) jika tidak, pertimbangkan selektivitas waktu memakai breaker Kategori B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCB hilir C16 terhubung di bawah MCCB 160 A dengan batas selektivitas pabrikan I_s = 15 kA; bila I_k'' di panel cabang 10 kA, maka tercapai selektivitas total. Latihan: Jelaskan perbedaan konsekuensi operasional antara selektivitas parsial dan total saat terjadi hubung singkat 22 kA di lantai 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan proteksi jarak jauh (distance relay) transmisi tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan parameter kategori A/B dari Bab 10–11 ke sistem panel bertingkat. Sumber: IEC 60947-2:2024; Schneider Electric EIG.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa selisih rating arus nominal besar (misal 400 A di atas 40 A) otomatis menjamin selektivitas penuh saat hubung singkat besar.</p>
  </details>
  <details>
  <summary><h3>B. Koordinasi Kategori B terhadap Kategori A dengan Tunda Waktu t_sd</h3></summary>
  <p><strong>Catatan:</strong> Menyetel tunda waktu bertingkat secara aman tanpa merusak peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak waktu tunda (&Delta;t) antara ACB incomer dan MCCB feeder hilir berdasarkan kurva trip dan batas termal I_cw.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur koordinasi klasik: ACB incomer (Kategori B, LSI) di hulu MCCB feeder (Kategori A) dan MCB akhir.</li>
    <li>Penetapan rentang selang waktu bertingkat (grading margin) tipikal sekitar 100–200 ms agar pemutus hulu menunggu pemutus hilir tuntas memadamkan busur.</li>
    <li>Verifikasi agar nilai waktu tunda maksimum tidak melewati batas tahan busbar dan trafo (kurva kerusakan termal).</li>
    <li>Penggunaan kurva I&sup2;t konstan vs I&sup2;t mati (flat delay) pada setelan short-time unit elektronik.</li>
    <li>Kapan fungsi Instantaneous (I) pada ACB incomer dapat dimatikan (OFF) atau disetel di atas I_k'' busbar hilir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta;t = selang waktu koordinasi antar-tingkat proteksi (ms); t_sd = short-time delay; I_inst = setelan seketika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyetelan: (1) catat waktu pemutusan total maksimum breaker hilir (sekitar 20–50 ms), (2) tambahkan margin toleransi dan overshoot (sekitar 80–150 ms), (3) tetapkan t_sd hulu (misalnya 0,2 s atau 0,3 s), (4) pastikan I_k'' &le; I_cw untuk durasi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP 1600 A, MCCB feeder memutus dalam waktu &lt; 30 ms. ACB incomer disetel I_sd = 6 &times; I_n dan t_sd = 0,2 s (200 ms), memberi ruang aman agar MCCB hilir menyelesaikan gangguan tanpa menyebabkan pemadaman MDP. Latihan: Tentukan mengapa tunda waktu bertingkat 5 tingkat masing-masing 0,3 s berisiko menghasilkan waktu gangguan 1,5 s yang membahayakan busbar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proteksi relai arah atau diferensial busbar pada gardu induk.</p>
  <h4>Keterkaitan</h4><p>Memperdalam penerapan I_cw dari Bab 11.B dan berlanjut ke teknik ZSI pada Subbab 12.C. Sumber: IEC 60947-2:2024; Schneider Electric EIG.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan fungsi Instantaneous (I) pada ACB incomer aktif rendah sehingga tetap trip seketika saat gangguan terjadi di panel lantai.</p>
  </details>
  <details>
  <summary><h3>C. Zone-Selective Interlocking (ZSI) pada MDP Multi-Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh selektivitas penuh sekaligus pemutusan gangguan secepat mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip kerja Zone-Selective Interlocking (ZSI) dan bagaimana kabel sinyal antar-unit trip menurunkan energi busur listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan selektivitas waktu murni: gangguan tepat di busbar utama MDP tetap harus menunggu tunda waktu t_sd.</li>
    <li>Prinsip kerja ZSI: pemutus hilir mengirim sinyal penghambat (restraining signal) ke pemutus hulu bila merasakan gangguan di zonanya.</li>
    <li>Kondisi gangguan di zona hulu (busbar MDP): tidak ada sinyal penghambat dari hilir sehingga ACB hulu langsung trip cepat (misal ~50 ms).</li>
    <li>Manfaat ganda ZSI: kontinuitas layanan terjaga dan energi insiden arc flash berkurang drastis.</li>
    <li>Keterbatasan: membutuhkan pengkabelan sinyal tambahan antar-unit trip elektronik yang kompatibel dan uji fungsi rutin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ZSI = Zone-Selective Interlocking; Restraining signal = sinyal penahan dari pemutus hilir ke hulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan ZSI: (1) pastikan ACB hulu dan MCCB hilir berasal dari seri unit trip elektronik yang mendukung ZSI, (2) hubungkan terminal ZSI-out hilir ke ZSI-in hulu sesuai polaritas pabrikan, (3) uji simulasi injeksi arus atau mode test untuk memastikan tidak terjadi kegagalan kabel sinyal (open circuit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gangguan hubung singkat terjadi di busbar utama MDP; karena tidak ada MCCB feeder yang melihat gangguan, sinyal ZSI tidak dikirim dan ACB utama memutus dalam waktu jauh lebih singkat daripada setelan t_sd = 0,4 s. Latihan: Gambarkan arah panah sinyal ZSI pada arsitektur 1 ACB incomer dengan 3 MCCB feeder cabang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup protokol komunikasi digital IEC 61850 GOOSE untuk sistem gardu induk pintar.</p>
  <h4>Keterkaitan</h4><p>Mengatasi dilema waktu tunggu Subbab 12.B dan mendukung pengurangan bahaya busur api pada Bab 17. Sumber: IEC 60947-2:2024; Schneider Electric EIG.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan terminal ZSI lintas merek yang berbeda level tegangan sinyal tanpa konverter yang disetujui pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. Teknik Back-Up Protection (Cascading) Berbasis Tabel Uji Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan biaya perangkat hilir secara sah menggunakan pembatasan arus hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi penerapan cascading (back-up protection) secara aman untuk menurunkan syarat I_cu breaker hilir hanya bila dibuktikan tabel uji resmi pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi cascading (IEC 60947-2): pemanfaatan kemampuan pembatasan arus (current limiting) pemutus hulu untuk membantu pemutus hilir berkapasitas lebih rendah.</li>
    <li>Syarat wajib: nilai gabungan hanya sah bila berasal dari tabel kombinasi teruji pabrikan yang sama.</li>
    <li>Dampak biaya: memungkinkan pemakaian MCB/MCCB hilir berating kA lebih hemat pada panel SDP di dekat trafo besar.</li>
    <li>Konsekuensi operasional: saat gangguan sangat besar melebihi I_cu hilir, kedua breaker (hulu dan hilir) akan trip bersamaan (tidak selektif pada zona tersebut).</li>
    <li>Alasan cascading tidak dianjurkan untuk beban kritis tunggal seperti peralatan medis penunjang hidup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cascading / Back-up protection = proteksi bantu teruji antara dua pemutus seri; Current-limiting = pemangkasan puncak arus sebelum puncak penuh tercapai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) pastikan tabel uji pabrikan mencantumkan pasangan seri hulu-hilir pada tegangan sistem 400 V, (2) verifikasi bahwa nilai rating penguatan (enhanced breaking capacity) &ge; I_k'' di panel hilir, (3) catat label peringatan cascading pada pintu panel SDP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada SDP ber-I_k'' = 16 kA, penggunaan MCCB hulu pembatas arus 36 kA memungkinkan MCB hilir berating 10 kA terpasang sah jika tabel uji pabrikan menyatakan kombinasi tersebut lulus hingga 20 kA. Latihan: Jelaskan mengapa cascading tidak boleh dipakai tanpa dokumen uji resmi hanya karena dua pemutus berbeda merek dipasang seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan pemutus sekering (fuse) HRC sebagai pelindung cadangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi selektivitas Subbab 12.A–12.C dengan opsi optimasi biaya panel. Sumber: IEC 60947-2:2024; Schneider Electric EIG.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan cascading pada panel utama rumah sakit tanpa menyadari kedua pemutus dapat trip bersamaan saat hubung singkat besar.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan dan Analisis Kurva Time-Current Characteristic (TCC)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi koordinasi secara visual melalui grafik log-log waktu terhadap arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva TCC log-log untuk memastikan tidak terjadi persinggungan (overlap) antara kurva beban lebih dan hubung singkat hulu dengan hilir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur sumbu log-log pada kurva TCC: arus (A) atau kelipatan I/I_n di sumbu horizontal dan waktu trip (s) di sumbu vertikal.</li>
    <li>Identifikasi tiga wilayah kurva: long-time (overload), short-time (delay), dan instantaneous (seketika).</li>
    <li>Makna pita toleransi kurva (kurva batas bawah minimum trip dan batas atas maksimum pemutusan).</li>
    <li>Pengecekan celah (clearance gap) antara kurva batas atas hilir dan batas bawah hulu pada seluruh rentang arus hingga I_k''.</li>
    <li>Penyertaan kurva batas kerusakan termal kabel (I&sup2;t = k&sup2;S&sup2;) dan titik arus start motor/trafo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TCC = Time-Current Characteristic (kurva waktu-arus); Pita toleransi = rentang penyebaran trip pabrikan akibat suhu dan toleransi mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit TCC: (1) plot kurva maksimum hilir dan kurva minimum hulu pada skala arus tegangan yang sama, (2) plot garis vertikal arus hubung singkat maksimum I_k'', (3) plot titik inrush beban dan kurva batas termal kabel, (4) pastikan kurva hulu selalu berada di atas/kanan kurva hilir di seluruh rentang hingga I_k''.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gambar TCC, kurva batas atas MCCB 160 A melampaui kurva batas bawah ACB 1600 A pada arus 18 kA; artinya terjadi overlap dan risiko trip serentak yang harus diperbaiki dengan menaikkan I_sd atau t_sd ACB. Latihan: Identifikasi 3 informasi wajib yang harus tercantum pada legenda grafik TCC dalam laporan studi proteksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggunaan perangkat lunak berlisensi komersial tertentu secara spesifik langkah demi langkah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 mengenai koordinasi proteksi dan beralih ke desain konstruksi pemisahan internal panel di Bab 13. Sumber: IEC 60947-2:2024; Schneider Electric EIG.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua kurva TCC dalam satu grafik tanpa menyamakan basis tegangan rujukan (misalnya sisi primer vs sekunder trafo).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Formasi Pemisahan Internal Panel (Form 1 hingga Form 4b)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan klasifikasi sekat fisik internal (internal separation) menurut IEC 61439-2:2020 guna melindungi teknisi dan membatasi perambatan gangguan di dalam panel.</p>
  <details>
  <summary><h3>A. Tujuan Pemisahan Internal Menurut IEC 61439-2:2020</h3></summary>
  <p><strong>Catatan:</strong> Memahami dua sasaran keselamatan utama dari sekat internal pada PSC-assembly.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua fungsi inti pemisahan internal dan membedakannya secara tegas dari withdrawability, IP eksternal, serta ketahanan busur api internal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sasaran pertama: melindungi teknisi dari kontak bagian bertegangan berbahaya (minimal IPXXB) pada kompartemen sebelah saat bekerja.</li>
    <li>Sasaran kedua: mencegah masuknya benda padat asing (minimal IP2X) dan membatasi penyebaran gangguan antar-kompartemen.</li>
    <li>Pernyataan tegas IEC 61439-2:2020 bahwa Form BUKAN rating ketahanan internal arc (yang diatur tersendiri oleh IEC TS 61641:2026).</li>
    <li>Form juga independen dari sistem pemasangan (panel Form 4b bisa memakai komponen fixed, dan withdrawable tidak otomatis Form 4b).</li>
    <li>Dampak penambahan sekat terhadap disipasi panas internal sehingga wajib selaras dengan verifikasi kenaikan suhu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IPXXB = proteksi jari uji terhadap kontak bagian bertegangan; IP2X = proteksi benda padat &ge; 12,5 mm; Internal separation = pemisahan fisik internal melalui sekat atau penghalang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan kebutuhan: (1) identifikasi apakah pekerjaan pemeliharaan akan dilakukan saat sebagian panel masih bertegangan, (2) tentukan tingkat pemisahan minimum yang diperlukan, (3) verifikasi apakah konfigurasi sekat tersebut sudah tercakup dalam bukti uji kenaikan suhu OM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tender gedung meminta 'Form 4b agar tahan ledakan internal arc'. Spesifikasi ini keliru karena Form 4b hanya mengatur sekat pemisah fisik, bukan ketahanan busur api. Latihan: Pisahkan 4 klausul spesifikasi berbeda untuk Form pemisahan, withdrawability, IP eksternal, dan ketahanan arc internal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan katup pelepas tekanan gas panas busur api (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menerapkan lingkup IEC 61439-2 Bab 2.A ke tata ruang internal panel MDP/SDP. Sumber: IEC 61439-2:2020 (Form 1–4b).</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka Form yang lebih tinggi selalu lebih baik untuk semua gedung tanpa mempertimbangkan biaya, ruang, dan panas internal.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Teknis Form 1, 2a, 2b, 3a, 3b, 4a, dan 4b</h3></summary>
  <p><strong>Catatan:</strong> Memetakan secara akurat apa saja yang dipisahkan pada setiap klasifikasi Form.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pemisahan antara busbar, unit fungsional, dan terminal kabel untuk ketujuh kelas Form dalam IEC 61439-2:2020.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Form 1: tanpa pemisahan internal sama sekali (lazim pada DB kecil yang mudah dipadamkan penuh saat servis).</li>
    <li>Form 2a &amp; 2b: pemisahan busbar dari unit fungsional; pada 2b terminal kabel juga dipisahkan dari busbar.</li>
    <li>Form 3a &amp; 3b: selain pemisahan busbar, setiap unit fungsional saling dipisahkan satu sama lain; pada 3b terminal dipisahkan dari busbar (tetapi boleh bersama dalam ruang terminal).</li>
    <li>Form 4a &amp; 4b: pemisahan lengkap hingga tingkat terminal tiap unit fungsional; 4a terminal berada di dalam kompartemen unit sendiri, 4b terminal berada di ruang tertutup terpisah dari unitnya.</li>
    <li>Kriteria perbandingan biaya fabrikasi, kemudahan penarikan kabel, dan akses pemeliharaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Unit fungsional = kesatuan perangkat pemutus/komponen untuk satu sirkit beserta sambungannya; Partisi/Barrier = sekat pembatas fisik antar-kompartemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan kelas Form: (1) periksa apakah busbar harus terlindung dari unit fungsional (tidak &rarr; Form 1; ya &rarr; lanjut), (2) periksa apakah antar-unit fungsional harus terpisah (tidak &rarr; Form 2a/2b; ya &rarr; lanjut), (3) periksa apakah terminal setiap sirkuit wajib terpisah ruangnya (tidak &rarr; Form 3a/3b; ya &rarr; Form 4a/4b).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MDP gedung perkantoran utama umumnya memilih Form 3b atau Form 4b agar penambahan kabel atau perbaikan satu feeder tidak membuka kompartemen busbar utama maupun feeder lain. Latihan: Isi matriks 3 kolom (Busbar vs Unit, Unit vs Unit, Terminal vs Terminal) untuk membandingkan Form 2b, Form 3b, dan Form 4b.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sub-klasifikasi khusus pabrikan di luar tabel baku IEC 61439-2.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti teknis Bab 13 dan acuan gambar konstruksi pada Bab 15. Sumber: IEC 61439-2:2020 (Form 1–4b).</p>
  <h4>Kesalahan umum</h4><p>Menulis 'Form 4' saja dalam spesifikasi tanpa menegaskan varian 4a atau 4b sehingga vendor membangun ruang terminal yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Minimum IPXXB pada Bagian Bertegangan di Dalam Kompartemen</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi perubahan penting IEC 61439-2:2020 tentang keselamatan sentuh di dalam unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan perlindungan IPXXB untuk seluruh bagian bertegangan tersisa di dalam kompartemen unit fungsional ketika unit dimatikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan IEC 61439-2:2020: untuk Form lebih tinggi dari Form 1, seluruh bagian yang tetap bertegangan saat unit fungsional dimatikan wajib berproteksi minimal IPXXB.</li>
    <li>Maksud praktis: ketika teknisi membuka pintu kompartemen feeder untuk mengganti MCCB, terminal sisi suplai/busbar tidak boleh tersentuh jari secara tidak sengaja.</li>
    <li>Media pelindung praktis: shroud/selubung polikarbonat transparan, penutup terminal insulator, atau shutter mekanis.</li>
    <li>Keterkaitan antara IP2X (benda padat &ge; 12,5 mm) dan IPXXB (jari uji standar) menurut IEC 60529.</li>
    <li>Inspeksi fisik bukaan celah di sekitar sekrup pengunci, lubang kabel, dan sambungan sekat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IPXXB = perlindungan terhadap akses jari uji berdiameter 12 mm panjang 80 mm; Shroud = pelindung isolasi lepas-pasang pada terminal bertegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan internal: (1) identifikasi semua titik yang tetap bertegangan ketika MCCB/ACB dimatikan, (2) periksa keberadaan barrier atau shroud isolasi, (3) pastikan tidak ada celah terbuka melebihi batas uji IPXXB di sisi busbar maupun terminal, (4) perbarui pelat peringatan sisi line bertegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP Form 3b, saat MCCB feeder lantai 4 dimatikan, busbar vertikal dan lug sisi suplai yang tetap hidup tertutup pelat akrilik transparan berlabel peringatan tegangan sehingga memenuhi minimal IPXXB. Latihan: Sebutkan 2 titik rawan gagal uji IPXXB di dalam kompartemen outgoing saat merakit panel Form 2b.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian laboratorium menggunakan jari uji bersendi bertegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat Form Subbab 13.B dengan definisi derajat proteksi IP pada Bab 14. Sumber: IEC 61439-2:2020 (Form 1–4b).</p>
  <h4>Kesalahan umum</h4><p>Memasang sekat logam rapi di belakang panel namun membiarkan celah besar di sekitar kabel keluar atau terminal sisi atas MCCB terbuka tanpa penutup.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan Partisi Metalik vs Non-Metalik dan Dampaknya pada Panas</h3></summary>
  <p><strong>Catatan:</strong> Memilih material sekat internal yang tepat secara termal, dielektrik, dan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan sekat baja lembaran terhadap sekat bahan isolasi (polikarbonat/bakelit/SMC) beserta pengaruhnya terhadap kenaikan suhu rakitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi metalik (baja galvanis 1,0–1,5 mm): kuat secara mekanis, menghantarkan panas lokal ke rangka, tetapi wajib dibumikan dan menjaga clearance udara.</li>
    <li>Partisi non-metalik (polikarbonat, SMC, FRP): sifat isolasi listrik alami, ringan, mempermudah tata letak ruang sempit, tetapi menghambat perpindahan panas radiasi/konveksi.</li>
    <li>Kewajiban menyatakan jenis material partisi dalam spesifikasi tender (bukan berasumsi).</li>
    <li>Pengaruh sekat rapat terhadap kenaikan suhu kompartemen MCCB: panel terverifikasi Form 2 tidak boleh begitu saja diubah menjadi Form 4b tanpa verifikasi ulang.</li>
    <li>Ketahanan api dan bebas halogen bahan sekat isolasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FRP = Fiber-Reinforced Plastic; Dielectric barrier = penghalang isolasi padat; Thermal dissipation = pelepasan panas dari komponen ke luar kompartemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan material sekat: (1) periksa apakah proyek mensyaratkan sekat logam penuh untuk kekuatan mekanis tinggi, (2) periksa kecukupan ruang bebas udara bila memakai sekat logam, (3) pastikan sifat flame retardant (UL 94 V-0) untuk sekat non-metalik, (4) cocokkan dengan konfigurasi pengujian kenaikan suhu OM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP 1600 A dengan ruang kabinet rapat, partisi baja antar-kompartemen memakai lubang ventilasi terperisai sesuai batas desain atau jarak lebih besar agar rugi panas MCCB tidak terperangkap. Latihan: Bandingkan 2 kelebihan dan 2 kekurangan partisi baja galvanis dibanding partisi SMC pada panel SDP gedung bertingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa kimia polimer pembuatan lembaran komposit.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan manajemen termal di Bab 16 dan koordinasi isolasi di Bab 9.C–9.D. Sumber: IEC 61439-2:2020 (Form 1–4b).</p>
  <h4>Kesalahan umum</h4><p>Mengubah panel yang sudah diuji sebagai Form 2 menjadi Form 4b di bengkel perakitan dengan menambahkan sekat plastik rapat tanpa menilai ulang panasnya.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan Formasi Panel Berdasarkan Kebutuhan Kontinuitas Gedung</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tingkat pemisahan internal yang seimbang dengan anggaran dan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekomendasikan kelas Form yang tepat untuk tipe panel gedung yang berbeda (DB kecil, SDP lantai, LVMDP gedung komersial, LVMDP rumah sakit).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DB akhir atau SDP kecil berkapasitas &le; 250 A: Form 1 atau Form 2b umumnya memadai dan ekonomis.</li>
    <li>LVMDP gedung perkantoran/mall (800–2500 A): Form 3b menawarkan keseimbangan baik antara keamanan, ventilasi, dan biaya.</li>
    <li>LVMDP fasilitas kritis (rumah sakit, data center, bandara): Form 4b lazim disyaratkan untuk meminimalkan risiko gangguan meluas dan memudahkan terminasi terpisah.</li>
    <li>Catatan bahwa biaya fabrikasi meningkat signifikan dari Form 1 ke Form 4b karena bertambahnya sekat, pelat baja, dan waktu perakitan.</li>
    <li>Penyelarasan antara kebutuhan prosedur kerja aman (safe systems of work) dan tingkat Form.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kontinuitas layanan = kemampuan fasilitas mempertahankan suplai listrik ke beban sehat saat satu cabang diperbaiki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rekomendasi: (1) nilai dampak pemadaman bila panel harus di-shutdown penuh selama 2 jam, (2) periksa ketersediaan ruang fisik dan anggaran, (3) pilih Form paling rendah yang sudah memenuhi kebutuhan keselamatan dan kontinuitas operasional secara nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gedung sekolah menengah dengan beban 250 A yang dapat dimatikan penuh pada akhir pekan cukup memakai Form 2b, sedangkan ruang server bank dengan operasi 24/7 memilih Form 4b. Latihan: Tentukan rekomendasi Form untuk 3 panel berikut: panel pompa taman, SDP lantai kantor, dan LVMDP ruang operasi rumah sakit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis keekonomian risiko finansial downtime bisnis secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantarkan pembahasan derajat proteksi selungkup luar (IP &amp; IK) pada Bab 14. Sumber: IEC 61439-2:2020 (Form 1–4b).</p>
  <h4>Kesalahan umum</h4><p>Menyusun spesifikasi seragam Form 4b untuk seluruh panel kecil 63 A sehingga anggaran membengkak tanpa manfaat operasional nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Derajat Proteksi Selungkup: IP Rating dan IK Rating</h2></summary>
<p><strong>Catatan:</strong> Membahas klasifikasi perlindungan selungkup panel terhadap debu, air, dan benturan mekanis berdasarkan IEC 60529 dan IEC 62262 beserta pertimbangan pendinginan aktif.</p>
  <details>
  <summary><h3>A. Pembacaan Kode IP: Digit Pertama (Debu) dan Digit Kedua (Air)</h3></summary>
  <p><strong>Catatan:</strong> Memahami makna presisi setiap digit kode IP menurut IEC 60529.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kode IP lengkap (IP00 hingga IP66/IP69) untuk menentukan perlindungan panel terhadap benda padat, debu, dan cairan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Referensi resmi IEC 60529:1989+AMD1:1999+AMD2:2013 CSV untuk derajat proteksi selungkup.</li>
    <li>Digit pertama (0–6): 2 = benda &ge; 12,5 mm (jari), 3 = &ge; 2,5 mm, 4 = &ge; 1,0 mm, 5 = terlindung debu terbatas (dust-protected), 6 = kedap debu penuh (dust-tight).</li>
    <li>Digit kedua (0–9): 1 = tetesan vertikal, 2 = tetesan miring 15&deg;, 3 = semprotan air 60&deg;, 4 = percikan dari segala arah, 5 = semprotan bertekanan rendah, 6 = semprotan kuat.</li>
    <li>Perbedaan digit 5 (masuknya debu terbatas tidak mengganggu fungsi) vs digit 6 (tidak boleh ada debu masuk sama sekali).</li>
    <li>Keterbatasan kode IP: tidak menjamin ketahanan terhadap gas korosif, bahan kimia agresif, atau degradasi UV.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IP = Ingress Protection; Huruf tambahan opsional (A/B/C/D) = perlindungan akses terhadap bagian berbahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan kode IP: (1) identifikasi sumber debu/serbuk di ruang panel, (2) identifikasi risiko tetesan pipa, percikan, hujan, atau pencucian semprot, (3) pilih digit pertama dan kedua yang sesuai tanpa menetapkan IP terlalu tinggi yang menghambat ventilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel kontrol pompa di area parkir bawah tanah lembap dengan risiko pembersihan lantai memakai semprotan air ditetapkan minimal IP55 (terlindung debu dan tahan semprotan air bertekanan rendah). Latihan: Terjemahkan arti teknis dari tiga kode IP berikut: IP31, IP43, dan IP66.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian perendaman kontinu IP68 untuk peralatan bawah laut.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep IPXXB internal Bab 13.C ke selungkup luar panel. Sumber: IEC 60529:1989+AMD2:2013; IEC 62262:2002+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Menganggap IP66 otomatis tahan terhadap uap kimia korosif pabrik atau radiasi UV langsung tanpa spesifikasi material pelapisan khusus.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan IP Indoor vs Outdoor dan Area Basah</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan kode IP panel terhadap lokasi fisik pemasangan di gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi IP rating yang tepat antara panel ruang listrik bersih (indoor), ruang mekanikal, basement, dan luar ruangan (outdoor).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panel ruang listrik bersih ber-AC (indoor): IP31 hingga IP41/IP42 lazim dipakai untuk mengoptimalkan pembuangan panas alami.</li>
    <li>Panel koridor umum atau ruang utilitas berdebu: IP42 hingga IP54.</li>
    <li>Panel luar ruangan terkena hujan langsung atau pencucian berkala: IP55, IP65, hingga IP66 lengkap dengan kanopi pelindung matahari/hujan.</li>
    <li>Risiko kondensasi dalam selungkup kedap (IP65/IP66) akibat fluktuasi suhu siang-malam di iklim tropis.</li>
    <li>Pemilihan material selungkup pelengkap: baja karbon berlapis powder coating untuk indoor vs stainless steel 304/316L atau aluminium 5052 untuk area pesisir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Powder coating = pelapisan cat bubuk panggang tahan gores; AISI 316L = baja tahan karat austenitik tahan korosi laut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah spesifikasi lokasi: (1) nilai kategori lokasi (indoor bersih, semi-outdoor, outdoor terbuka, pesisir), (2) pilih kode IP dan jenis finishing/material pelindung korosi, (3) untuk IP65/IP66 di luar ruangan tambahkan lubang drainase/breather vent atau heater anti-kondensasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SDP lampu taman luar gedung yang sering tersiram hujan dan penyiraman rumput menggunakan selungkup IP66 berbahan powder-coated galvanis atau aluminium dengan atap miring pencegah genangan air. Latihan: Tentukan kode IP dan rekomendasi material kabinet untuk (a) LVMDP ruang panel ber-AC, (b) SDP dapur restoran, dan (c) panel penerangan dermaga laut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi panel area mudah meledak (Ex d / ATEX / IECEx).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pembahasan pendinginan aktif Subbab 14.C dan ketahanan benturan IK Subbab 14.D. Sumber: IEC 60529:1989+AMD2:2013; IEC 62262:2002+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Memasang panel IP41 di luar ruangan hanya dengan menutup atasnya memakai atap seng seadanya sehingga air hujan tetap masuk dari samping.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Pendinginan Aktif (Fan/Filter) terhadap IP Rating</h3></summary>
  <p><strong>Catatan:</strong> Memahami penurunan derajat proteksi akibat bukaan ventilasi pada kabinet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan ketentuan IEC 61439-2:2020 mengenai kode IP pada panel yang dilengkapi kipas pendingin (fan-filter) dan louvers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan penting IEC 61439-2:2020: evaluasi kode IP harus memperhitungkan kondisi pendinginan aktif (kipas menyala dan bukaan udara terbuka).</li>
    <li>Mengapa selungkup bodi IP65 otomatis turun menjadi IP54 (atau lebih rendah) bila dilubangi untuk memasang fan-filter standar.</li>
    <li>Solusi untuk mempertahankan IP65/IP66 sambil mendinginkan panel: AC panel tertutup (enclosure air conditioner) atau penukar panas udara-ke-udara (air-to-air heat exchanger).</li>
    <li>Kewajiban memelihara dan mengganti media filter secara terjadwal agar aliran udara tidak tersumbat debu.</li>
    <li>Pernyataan IP terpisah pada dokumen spesifikasi jika kabinet dan lubang ventilasi berbeda kelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Active cooling = pendinginan yang memerlukan energi listrik untuk bekerja (kipas, AC panel, heat exchanger) sesuai IEC 61439-2:2020.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi ventilasi-IP: (1) periksa target IP minimum ruang pemasangan, (2) bandingkan dengan IP rating komponen fan-filter dari katalog, (3) nilai apakah IP terendah dari seluruh bagian tetap memenuhi syarat lingkungan, (4) jika tidak, ganti ke sistem pendinginan tertutup (closed-loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel luar ruangan mensyaratkan IP65, namun perakit memasang kipas filter IP54 di sisi pintu. Nilai efektif rakitan turun menjadi IP54 sehingga gagal memenuhi spesifikasi kontrak. Latihan: Sebutkan 2 solusi teknis untuk mendinginkan panel luar ruangan yang wajib mempertahankan rating IP66.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban pendinginan BTU/jam kompresor AC industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode IP Subbab 14.A–14.B dengan kalkulasi ventilasi termal di Bab 16. Sumber: IEC 60529:1989+AMD2:2013; IEC 62262:2002+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan label IP65 pada pelat nama panel yang pintu dan dinding sampingnya dipasang kisi ventilasi berfilter IP54.</p>
  </details>
  <details>
  <summary><h3>D. Kode Ketahanan Benturan Mekanis IK00–IK11 (IEC 62262)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi struktur mekanis panel dari benturan alat, troli, atau vandalisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai IK rating sesuai IEC 62262:2002+AMD1:2021 untuk mengamankan bodi panel, pintu, dan jendela inspeksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala kode IK (IEC 62262): dua belas tingkat dari IK00 (tanpa proteksi) hingga IK10 (20 J) dan IK11 (50 J).</li>
    <li>Tiga kelompok risiko praktis: rendah (IK00–IK04), sedang (IK05–IK08), tinggi (IK09–IK10).</li>
    <li>Metode uji palu/pendulum laboratorium dengan dudukan kaku dan kewajiban mempertahankan rating IP pasca-benturan.</li>
    <li>Ketentuan penting bagian terlemah: jika pintu baja pejal berating IK10 namun diberi jendela kaca/polikarbonat berating IK08, jendela harus dinyatakan terpisah.</li>
    <li>Keterkaitan ketebalan pelat baja (misal 1,5–2,0 mm) dan pengaku pintu terhadap pencapaian IK08–IK10.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IK = Impact Protection code (Joule); Post-impact IP retention = syarat bahwa segel dan pintu tetap mempertahankan rating IP setelah menerima uji benturan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan IK: (1) nilai paparan benturan mekanis lokasi (area terkunci teknisi vs jalur forklift/area publik), (2) pilih IK07–IK08 untuk ruang utilitas normal dan IK10 untuk area publik/parkir/outdoor, (3) verifikasi spesifikasi IK khusus untuk jendela inspeksi atau HMI bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel penerangan jalan di pinggir area parkir publik berisiko terbentur kendaraan/alat kerja; ditetapkan selungkup baja 2,0 mm berating IK10 (20 J) dengan IP66. Latihan: Mengapa panel di ruang khusus terkunci tetap membutuhkan kode IK sedang (misal IK07–IK08) untuk mengantisipasi jatuhnya perkakas saat perawatan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian ledakan atau uji balistik antipeluru.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spesifikasi pelindung luar selungkup dari Subbab 14.A–14.C. Sumber: IEC 60529:1989+AMD2:2013; IEC 62262:2002+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan seluruh panel berating IK10 padahal jendela akrilik transparan besar di pintu depan hanya sanggup menahan benturan setara IK06.</p>
  </details>
  <details>
  <summary><h3>E. Penyelarasan IP Gasket, Pintu, Lubang Kabel, dan Cable Gland</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada titik lemah kebocoran pada jalur masuk kabel dan bukaan pintu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan prinsip 'mata rantai terlemah' pada seluruh aksesori selungkup (gasket PU, kunci kompresi, cable gland, blanking plug) agar rating IP terjaga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenis gasket pintu: polyurethane (PU) tuang kontinu (poured-in-place) vs strip busa berlubang sambungan.</li>
    <li>Kesesuaian rating IP cable gland dan gland plate dasar panel terhadap badan kabinet.</li>
    <li>Pengaruh pengencangan kunci pintu ganda/kompresi terhadap tekanan merata pada gasket.</li>
    <li>Kewajiban menutup seluruh lubang cadangan (knock-out/cutout) dengan blanking plug ber-IP setara.</li>
    <li>Toleransi pemotongan CNC/laser lubang indikator 22,5 mm sebelum pelapisan powder coating guna mencegah karat tepi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cable gland = konektor penjepit kabel kedap masuk ke panel; Gasket = paking perapat elastis antara pintu dan bibir selungkup; Blanking plug = sumbat penutup lubang cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit kebocoran selungkup: (1) periksa semua aksesori pintu (lampu indikator, meter, kunci, jendela), (2) periksa seluruh cable gland sisi bawah/atas, (3) cek keutuhan gasket melingkar 360&deg;, (4) pastikan rating IP efektif panel tidak melampaui komponen terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel IP65 memakai kabel kontrol tanpa cable gland (hanya lewat karet grommet terbuka); rating IP efektif jatuh menjadi sekitar IP2X/IP4X di area gland plate. Latihan: Buat daftar 5 aksesori pintu/bodi yang wajib diperiksa rating IP-nya sebelum menerima kiriman panel outdoor IP66.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia formula karet EPDM atau silikon industri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 tentang perlindungan selungkup dan menjadi dasar desain mekanis panel pada Bab 15. Sumber: IEC 60529:1989+AMD2:2013; IEC 62262:2002+AMD1:2021.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan lubang kabel bawah panel ditutup memakai adukan semen atau busa semprot yang tidak tersertifikasi IP dan mudah rapuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tata Letak Mekanis, Ruang Kabel, dan Sistem Pembumian Panel</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pengaturan kompartemen internal panel MDP/SDP, ruang tekuk kabel minimum, pemisahan jalur kabel, serta busbar N dan PE.</p>
  <details>
  <summary><h3>A. Pengaturan Kompartemen: Incomer, Busbar Chamber, Outgoing, dan Metering</h3></summary>
  <p><strong>Catatan:</strong> Merancang tata letak panel yang logis, aman, dan mudah dirawat teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun zonasi kubikel panel MDP/SDP sehingga akses pemutus, ruang busbar, dan instrumen ukur tidak saling menghalangi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola susunan modular panel free-standing (berdiri lantai) vs wall-mounted (tempel dinding).</li>
    <li>Penempatan busbar utama di bagian atas atau belakang kubikel (horizontal busbar chamber) lengkap dengan riser vertikal.</li>
    <li>Pengelompokan panel metering/indikator di bagian atas atau kompartemen terpisah pintu depan yang mudah dibaca setinggi mata.</li>
    <li>Kesesuaian arah suplai masuk (top entry vs bottom entry) terhadap posisi terminal incomer ACB/MCCB.</li>
    <li>Penandaan jalur aliran listrik pada layout gambar fabrikasi (front view, side view, section view).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Free-standing = panel berdiri dengan plinth/base channel; Busbar chamber = kompartemen khusus batang konduktor utama; Dropper/Riser = cabang vertikal dari busbar utama ke feeder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata letak: (1) tetapkan jumlah kubikel berdasarkan dimensi ACB/MCCB dan formasi pemisahan, (2) letakkan incomer dan bus coupler di tengah atau ujung sesuai lokasi trafo, (3) sisakan ruang ventilasi di puncak panel, (4) verifikasi ketinggian operasi tuas breaker agar ergonomis bagi teknisi (umumnya &approx; 0,6–1,8 m dari lantai).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LVMDP 1600 A dibagi dalam 4 kolom selebar 800 mm: Kolom 1 (Incomer ACB + Metering), Kolom 2 (Kapasitor/SPD/Aux), Kolom 3 (Outgoing MCCB Besar), Kolom 4 (Outgoing MCCB Cabang + Spare). Latihan: Buat sketsa daftar zonasi 3 kolom untuk SDP 630 A dengan suplai masuk dari bawah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penempatan modul I/O dan PSU 24 V DC untuk panel PLC.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Form pemisahan Bab 13 dan dimensi busbar Bab 6–9 ke dalam gambar tata letak. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Memasang tuas pemutus utama terlalu tinggi (&gt; 2 m) atau terlalu rendah (&lt; 0,4 m) sehingga menyulitkan operasi darurat.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Tekuk Kabel Minimum dan Pemisahan Jalur Kabel Daya/Kontrol</h3></summary>
  <p><strong>Catatan:</strong> Mencegah stres mekanis pada terminasi kabel dan interferensi sinyal pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lebar kompartemen kabel (cable alley) berdasarkan radius tekuk minimum kabel serta memisahkan jalur kabel daya dan kontrol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan ruang tekuk kabel minimum (bending radius umumnya 8&times; hingga 12&times; diameter luar kabel untuk NYY/N2XY tergantung konstruksi pabrikan).</li>
    <li>Pengaturan lebar cable alley samping (misal 300–400 mm untuk kabel feeder besar) lengkap dengan batang pengikat kabel (cable support bar).</li>
    <li>Pemisahan fisik wiring duct kabel daya tegangan utama dari duct kabel sekunder CT, meter, dan sinyal kontak bantu.</li>
    <li>Penggunaan cable gland plate yang dapat dilepas untuk mempermudah pelubangan di lapangan.</li>
    <li>Pencegahan berat kabel menggantung langsung pada terminal MCCB/ACB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bending radius = jari-jari tekuk minimum kabel (mm); Cable alley = kompartemen vertikal khusus penataan kabel masuk/keluar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan ruang kabel: (1) hitung diameter luar kabel terbesar yang diterminasi, (2) tentukan radius tekuk minimum dari datasheet kabel, (3) pastikan jarak dari gland plate ke terminal bawah breaker cukup untuk tekukan tanpa memaksa, (4) sediakan bar penopang mekanis kabel di dalam cable alley.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel feeder 4&times;1&times;240 mm&sup2; memiliki diameter luar sekitar 28 mm; dengan radius tekuk 12&times;D (&approx; 336 mm), dibutuhkan jarak ruang kabel yang lega di bawah terminal MCCB agar kabel tidak menekan baut terminal. Latihan: Mengapa kabel sinyal komunikasi Modbus meter wajib ditempatkan terpisah dari duct kabel fasa 400 A?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penarikan jalur cable tray di luar ruangan panel.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemasangan mekanis rapi dari komponen Bab 10–11 dan mengurangi EMI menuju perangkat ukur di Bab 18. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menekan kabel NYY kaku berukuran besar langsung berbelok tajam 90&deg; di depan terminal MCCB sehingga merusak isolasi dan melonggarkan baut.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Busbar Netral (N), Busbar Pembumian (PE), dan Bonding Pintu</h3></summary>
  <p><strong>Catatan:</strong> Menjamin jalur balik gangguan tanah yang aman dan kontinu di seluruh rangka panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang ukuran, posisi, dan koneksi busbar N dan PE serta sistem bonding pintu dan pelat samping sesuai IEC 61439-1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi busbar netral (N) dari rangka logam panel (duduk di atas isolator) pada sistem pembumian TN-S dan TT.</li>
    <li>Penghubungan langsung busbar pembumian (PE) ke struktur rangka baja panel di seluruh kolom tanpa cat penghalang (star washer/bare contact).</li>
    <li>Pemasangan kabel bonding fleksibel (hijau-kuning atau kepang tembaga) antara rangka dengan setiap pintu berengsel dan pelat yang dapat dilepas.</li>
    <li>Pemisahan tegas antara terminal N dan PE pada sisi beban agar tidak memicu tripping palsu RCD.</li>
    <li>Penempatan busbar PE di bagian bawah dekat gland plate agar lug pembumian kabel mudah diakses.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>TN-S = sistem dengan konduktor N dan PE terpisah sejak sumber; Bonding = penyambungan ekuipotensial semua bagian logam terbuka (BKT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kontinuitas PE: (1) pastikan cat pada titik baut grounding rangka dikikis bersih sebelum baut dikencangkan, (2) pasang braided earth strap pada semua pintu yang memuat instrumen/lampu indikator, (3) pastikan resistansi sambungan rangka ke busbar PE memenuhi syarat uji kontinuitas IEC 61439-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pintu depan MDP terpasang 3 lampu indikator dan power meter 230 V; pintu dihubungkan ke rangka menggunakan kabel fleksibel hijau-kuning 6 mm&sup2; atau copper braid sehingga tetap aman bila isolasi kabel pintu mengelupas. Latihan: Jelaskan mengapa baut engsel pintu saja tidak boleh diandalkan sebagai satu-satunya jalur pembumian pintu panel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kisi pembumian elektroda batang luar gedung (dibahas di rumpun Pembumian dan Proteksi Petir).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kode warna N/PE Bab 4 dan menjadi objek uji wajib kontinuitas PE pada Bab 19.C. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Memasang busbar netral (N) langsung menempel pada rangka baja di dalam SDP sistem TN-S sehingga arus balik bocor mengalir melalui struktur panel.</p>
  </details>
  <details>
  <summary><h3>D. Sistem Rangka Baja, Ketebalan Pelat, dan Finishing Cat Tahan Korosi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kekakuan mekanis lemari panel untuk menahan beban berat dan pengangkutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan spesifikasi ketebalan pelat baja (pintu, rangka, pelat dasar), plinth, lifting eye, dan proses pelapisan cat anti-korosi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketebalan pelat acuan panel free-standing: rangka utama 2,0–2,5 mm, pintu 1,5–2,0 mm, dinding samping 1,5 mm, pelat dudukan komponen 2,0 mm.</li>
    <li>Penggunaan plinth/base channel baja setinggi 100 mm guna melindungi dasar panel dari genangan air lantai dan memudahkan penarikan kabel.</li>
    <li>Penyediaan lifting eye/bracket pengangkat yang terhubung langsung ke rangka utama (bukan pelat penutup tipis).</li>
    <li>Tahapan pra-perlakuan logam (degreasing, phosphating) sebelum powder coating epoksi-poliester (ketebalan tipikal 60–80 &mu;m).</li>
    <li>Warna standar industri tipikal RAL 7032 atau RAL 7035 (semi-gloss/textured).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Plinth = dudukan baja dasar panel; Degreasing/Phosphating = pembersihan kimia untuk daya rekat cat; RAL 7035 = kode warna abu-abu terang standar panel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit fabrikasi mekanis: (1) ukur ketebalan pelat dengan mikrometer sebelum dicat, (2) periksa kekuatan las rangka dan kerataan pintu saat dikunci, (3) ukur ketebalan cat (DFT) di beberapa titik, (4) pastikan posisi lubang angkat seimbang terhadap titik berat ACB dan busbar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LVMDP 4 kolom berbobot &approx; 1100 kg dirancang memakai rangka profil C 2,0 mm dengan base channel 100 mm dan 4 titik pengangkatan yang sanggup menahan beban angkat vertikal saat mobilisasi ke ruang trafo. Latihan: Sebutkan 2 risiko jika dinding pelat panel menggunakan ketebalan terlalu tipis (0,8 mm) pada panel ber-rating IP54.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban gempa struktural bangunan bertingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode IK Bab 14.D dengan detail manufaktur bodi panel. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Mengangkat panel berat dengan tali yang dikaitkan pada pelat atas tipis sehingga selungkup melengkung dan merusak segel pintu IP.</p>
  </details>
  <details>
  <summary><h3>E. Batas Ruang Distribusi terhadap Kompartemen Panel PLC</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas larangan mencampurkan perangkat PLC di dalam ruang distribusi daya utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan rancangan tata letak mekanis panel MDP/SDP tetap murni sebagai panel distribusi tenaga tanpa menyusupkan ruang otomasi PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan ruang terminal antarmuka (maksimal blok terminal kering status CB dan meter) dari kompartemen penuh modul PLC.</li>
    <li>Bahaya panas, getaran mekanis dari hentakan ACB, dan medan magnet tinggi bagi perangkat elektronika PLC sensitif.</li>
    <li>Kewajiban menempatkan panel PLC pada lemari terpisah sesuai standar rumpun Instalasi Industri dan Pusat Kendali Motor.</li>
    <li>Rute keluar kabel antarmuka melalui duct terisolasi menuju gland plate khusus kontrol.</li>
    <li>Daftar periksa batas ruang pada tahap review gambar mekanis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Interface terminal block = blok terminal penghubung pasif untuk sinyal status; Dry contact = kontak bebas tegangan tanpa sumber internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur review gambar: (1) periksa seluruh bill of materials (BOM) panel, (2) pastikan tidak ada CPU PLC, power supply kontrol industri besar, atau rak I/O terpasang di ruang MDP/SDP, (3) jika ada kebutuhan otomasi, tunjuk titik batas di terminal blok dan pisahkan dokumennya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MDP menyediakan terminal blok X1 untuk mengirim sinyal status 3 ACB dan keluaran Modbus RTU meter menuju panel monitoring luar ruangan; seluruh kontrol otomasi berada di kabinet terpisah. Latihan: Tinjau daftar komponen sebuah gambar MDP dan tandai 2 perangkat yang harus dipindahkan ke kabinet PLC terpisah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain layout DIN rail PLC, penataan I/O, maupun pengkabelan jaringan Profinet/Ethernet industri.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi batas cakupan Bab 1.E dan menutup aspek tata letak mekanis Bab 15. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan modul PLC sensitif tepat di belakang busbar utama 2000 A yang menghasilkan panas tinggi dan interferensi elektromagnetik kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Manajemen Termal, Rugi Daya, dan Ventilasi Panel</h2></summary>
<p><strong>Catatan:</strong> Membahas perhitungan disipasi panas internal panel, verifikasi kenaikan suhu menurut IEC 61439-1:2020, perancangan ventilasi alami/paksa, dan pencegahan kondensasi.</p>
  <details>
  <summary><h3>A. Perhitungan Rugi Daya Komponen Internal Panel (P_loss Total)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban panas gabungan seluruh peralatan yang aktif di dalam selungkup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan rugi daya dari ACB, MCCB, busbar, CT, meter, dan kabel internal menggunakan arus beban terkoreksi RDF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi daya pada pemutus daya tiga kutub dari katalog pabrikan: P_cb = P_katalog &times; (I_B / I_n)&sup2;.</li>
    <li>Rugi daya pada busbar tembaga/aluminium: P_bus = 3 &times; I&sup2; &times; R_ac &times; L_panjang.</li>
    <li>Rugi daya komponen bantu: trafo arus (CT), power meter, lampu indikator, dan suplai aksesori.</li>
    <li>Penerapan faktor keserempakan (RDF) pada cabang outgoing agar rugi panas tidak dihitung berlebihan atau terlalu rendah.</li>
    <li>Penyusunan lembar inventaris rugi daya (heat dissipation sheet) per kompartemen dan total panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P_loss,total = total daya panas yang dibangkitkan di dalam panel (W); I_B = arus kerja aktual (A); I_n = arus nominal perangkat (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) tabulasikan seluruh perangkat pembangkit panas di setiap kolom, (2) skala rugi daya katalog kuadratik terhadap rasio beban aktual (I_B/I_n)&sup2;, (3) hitung rugi busbar tiga fasa sepanjang lintasan aktif, (4) jumlahkan P_loss,total dalam satuan watt (W).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu MCCB 400 A dengan rugi daya katalog 45 W pada beban penuh hanya membangkitkan panas 45 &times; (300/400)&sup2; = 25,3 W ketika beroperasi pada 300 A. Jika ada 6 unit identik ditambah busbar 180 W, maka total rugi sekitar 332 W. Latihan: Hitung total rugi daya satu kolom SDP yang memuat 1 MCCB incomer (rugi 60 W pada beban penuh, bekerja 80%) dan 4 MCCB cabang (masing-masing 20 W, bekerja 75%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rugi daya transformator distribusi atau penggerak VFD berdaya besar.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil arus RDF Bab 1.D dan rugi Joule Bab 6–7 untuk input verifikasi kenaikan suhu di Subbab 16.B–16.C. Sumber: IEC 61439-1:2020; IEC 60890.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan rugi daya seluruh MCCB pada beban 100% tanpa koreksi kuadrat arus kerja maupun menggunakan nilai arus tanpa mempertimbangkan panas busbar.</p>
  </details>
  <details>
  <summary><h3>B. Luas Permukaan Efektif Disipasi Panas Selungkup (A_e)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kemampuan alami dinding lemari panel membuang panas ke ruangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung luas permukaan pendinginan efektif (A_e) selungkup berdasarkan kondisi pemasangan bebas, menempel dinding, atau berderet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep koefisien permukaan efektif (k_eff) menurut metode IEC 60890 / IEC 61439-1.</li>
    <li>Perbedaan area pembuangan panas efektif: dinding atas (1,4), depan/belakang terbuka (0,9), samping terbuka (0,9), dan sisi tertutup menempel dinding/kolom sebelah (0,5 atau 0).</li>
    <li>Pengaruh tinggi, lebar, dan kedalaman kubikel terhadap rasio luas permukaan/volume.</li>
    <li>Batas koefisien perpindahan panas selungkup baja bercat (k_w &approx; 5,5 W/(m&sup2;&middot;K)).</li>
    <li>Mengapa dinding belakang panel yang menempel rapat ke tembok beton menurunkan kapasitas pendinginan alami secara nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_e = luas permukaan efektif selungkup (m&sup2;); k_w = koefisien transfer panas dinding baja bercat (W/(m&sup2;&middot;K)); &Delta;T_int = kenaikan suhu udara dalam kabinet (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan perkiraan kenaikan suhu internal alami: &Delta;T_int &approx; P_loss,total / (k_w &times; A_e). Prosedur: (1) hitung luas masing-masing enam sisi kabinet, (2) kalikan tiap sisi dengan koefisien pemasangan (menempel/terbuka), (3) jumlahkan menjadi A_e, (4) hitung &Delta;T_int dan periksa apakah suhu internal masih di bawah batas perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabinet tertutup berdimensi 2,0 m (T) &times; 0,8 m (L) &times; 0,6 m (D) berdiri menempel dinding belakang dan diapit panel lain di kedua sisi memiliki A_e efektif lebih kecil dibanding unit berdiri bebas. Dengan P_loss = 400 W dan k_w = 5,5 W/(m&sup2;&middot;K), jika A_e = 4,0 m&sup2; maka &Delta;T_int &approx; 18,2 K. Latihan: Jelaskan mengapa memberi celah 150 mm di belakang panel meningkatkan kapasitas pendinginan alami.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model perpindahan panas selungkup berbahan plastik poliester secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi data rugi daya Subbab 16.A dan menjadi syarat kalkulasi IEC 61439-1 pada Subbab 16.C. Sumber: IEC 61439-1:2020; IEC 60890.</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas pendinginan memakai seluruh 6 sisi kubikel termasuk lantai bawah dan sisi yang tertutup rapat menempel dinding beton.</p>
  </details>
  <details>
  <summary><h3>C. Metode Verifikasi Kenaikan Suhu IEC 61439-1 (&le; 1600 A vs &gt; 1600 A)</h3></summary>
  <p><strong>Catatan:</strong> Memahami jalur legal pembuktian kinerja termal rakitan panel tegangan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tiga jalur verifikasi kenaikan suhu IEC 61439-1:2020 (pengujian, penurunan dari desain teruji, dan kalkulasi) beserta batas arusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga jalur sah verifikasi: (1) pengujian laboratorium (testing), (2) derivasi dari referensi teruji (derivation), dan (3) kalkulasi analitis (calculation).</li>
    <li>Batas arus kalkulasi IEC 60890: umumnya digunakan untuk rakitan berarus &le; 630 A (kompartemen tunggal) atau hingga &le; 1600 A dengan syarat ketat tanpa ventilasi paksa kompleks.</li>
    <li>Kewajiban verifikasi melalui pengujian atau derivasi terukur untuk rakitan besar di atas 1600 A.</li>
    <li>Perhatian pada titik panas (hot-spot) di bagian paling atas kompartemen (ketinggian 100%) dibanding suhu tengah panel (50%).</li>
    <li>Kesesuaian perubahan edisi 2020 mengenai verifikasi kenaikan suhu dengan pendinginan aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IEC 60890 = metode penilaian kenaikan suhu melalui kalkulasi untuk rakitan tegangan rendah; Derivation = penurunan aturan dari desain asli yang telah lulus uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan jalur verifikasi: (1) periksa arus pengenal rakitan I_nA, (2) bila I_nA &gt; 1600 A atau menggunakan pendinginan aktif/sekat padat maka wajib memakai data uji/derivasi OM, (3) bila I_nA &le; 1600 A dan memenuhi syarat batas IEC 60890 maka kalkulasi dapat didokumentasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LVMDP 2500 A dengan Form 4b tidak boleh hanya melampirkan lembar Excel IEC 60890 untuk verifikasi kenaikan suhu; harus menyertakan laporan pengujian desain OM atau aturan derivasi yang valid. Latihan: Tentukan jalur verifikasi kenaikan suhu yang sesuai untuk SDP 250 A Form 1 dan MDP 2000 A Form 3b.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan protokol pemasangan termokopel tipe K di laboratorium uji resmi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas tanggung jawab OM/AM (Bab 1.C) dan perhitungan termal (Subbab 16.A–16.B) dengan pengujian di Bab 19. Sumber: IEC 61439-1:2020; IEC 60890.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan metode kalkulasi sederhana untuk panel 3200 A bersekat penuh padahal berada di luar batas keabsahan rumus analitis.</p>
  </details>
  <details>
  <summary><h3>D. Ventilasi Alami vs Paksa (Fan-Filter Sizing)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kebutuhan laju aliran udara untuk menjaga suhu kerja internal tetap aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju aliran udara (m&sup3;/jam) yang diperlukan oleh kipas filter guna membuang kelebihan panas dari dalam panel MDP/SDP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan ventilasi alami (louvers) tidak lagi memadai dan kipas paksa (fan-filter) dibutuhkan.</li>
    <li>Rumus praktis laju aliran udara kipas: V = (f_alt &times; P_net) / &Delta;T_udara (faktor konstanta udara sekitar 3,1 untuk V dalam m&sup3;/jam, P dalam W, &Delta;T dalam K).</li>
    <li>Prinsip aliran udara: udara dingin masuk dari sisi bawah (filter intake) dan udara panas dibuang di sisi atas (exhaust/louvers) karena gaya apung termal.</li>
    <li>Faktor penurunan laju aliran akibat kotoran debu pada filter dan hambatan komponen internal.</li>
    <li>Dampak penurunan kelas IP selungkup saat menggunakan fan-filter standar (rujuk Bab 14.C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>V = laju aliran udara (m&sup3;/jam); P_net = selisih panas yang harus dibuang kipas setelah dikurangi disipasi dinding (W); &Delta;T_udara = selisih suhu udara keluar terhadap masuk (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sizing kipas: (1) hitung total P_loss panel, (2) kurangi panas yang terbuang alami lewat dinding A_e bila relevan, (3) tetapkan kenaikan suhu udara maksimum yang diinginkan (misal &Delta;T = 10 K), (4) hitung V = 3,1 &times; P_net / &Delta;T, (5) tambahkan margin sekitar 25–30% untuk mengompensasi filter mulai kotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel SDP membuang kelebihan panas P_net = 500 W dengan suhu udara masuk 35 &deg;C dan batas keluar 45 &deg;C (&Delta;T = 10 K). Laju udara minimal V = 3,1 &times; 500 / 10 = 155 m&sup3;/jam. Dengan margin filter 25%, dipilih kipas berkapasitas &ge; 195 m&sup3;/jam (misal 230 m&sup3;/jam bebas). Latihan: Hitung laju aliran udara untuk P_net = 900 W dan &Delta;T = 12 K.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan saluran ducting udara buang gedung sentral.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan aturan IP pendinginan aktif di Bab 14.C. Sumber: IEC 61439-1:2020; IEC 60890.</p>
  <h4>Kesalahan umum</h4><p>Memasang kipas di bagian atas dan bawah secara saling berlawanan arah sehingga sirkulasi udara panas berputar kembali (short-circuiting airflow).</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan Kondensasi dengan Heater Anti-Kondensasi dan Termostat</h3></summary>
  <p><strong>Catatan:</strong> Melindungi isolator dan komponen elektronik dari embun air pada panel lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kebutuhan daya pemanas ruang panel (space heater) dan penyetelan higrostat/termostat untuk mencegah kondensasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab fisik kondensasi: suhu permukaan dalam panel turun di bawah titik embun (dew point) saat beban padam atau malam hari dingin.</li>
    <li>Risiko tetesan embun: menurunkan tahanan isolasi, memicu karat pelat/baut, dan menyebabkan tracking permukaan isolator busbar.</li>
    <li>Penempatan space heater di bagian bawah panel agar konveksi udara hangat menyapu naik seluruh komponen.</li>
    <li>Pengendalian memakai higrostat (umumnya disetel aktif pada kelembapan relatif RH &gt; 65%–70%) atau termostat.</li>
    <li>Peringatan keselamatan agar kabel daya di sekitar heater tidak menyentuh permukaan panas radiator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dew point = titik embun (&deg;C); RH = Relative Humidity (%); Space heater = elemen pemanas daya rendah (umumnya 50–250 W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan: (1) identifikasi panel yang berada di area lembap, outdoor, atau sering dimatikan malam hari, (2) pasang heater pada rel bawah berjarak aman dari kabel dan perangkat plastik, (3) hubungkan melalui MCB proteksi tersendiri dan higrostat/termostat, (4) uji aktivasi otomatis saat kelembapan naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel LVMDP gedung perkantoran ber-AC yang beroperasi kosong di akhir pekan dipasang heater 100 W per kolom yang dikontrol higrostat pada RH 65%, sehingga mencegah pengembunan pada permukaan busbar dan isolator. Latihan: Mengapa penggunaan higrostat lebih efisien energi dibanding menyalakan heater panel terus-menerus 24 jam di daerah tropis?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem dehumidifier refrigerasi untuk ruangan gardu induk skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan perlindungan lingkungan IP65/IP66 pada Bab 14.B. Sumber: IEC 61439-1:2020; IEC 60890.</p>
  <h4>Kesalahan umum</h4><p>Memasang heater panel tanpa termostat/higrostat di dalam panel berbeban penuh siang hari sehingga memperparah suhu internal kabinet.</p>
  </details>
  <details>
  <summary><h3>F. Integrasi Batasan Suhu Kabel Keluar dan Perangkat Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas termal paling rentan menentukan plafon operasi seluruh panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit suhu silang antara busbar utama, terminal MCCB/ACB, isolasi kabel (PVC vs XLPE), dan meter digital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan batas suhu kontinu tipikal: isolasi kabel PVC (70 &deg;C), kabel XLPE (90 &deg;C), terminal pemutus (umumnya 70–85 &deg;C teruji), layar LCD meter (maks ~55–65 &deg;C).</li>
    <li>Mengapa penempatan power meter digital tepat di atas lubang buang udara panas ACB memperpendek umur kapasitor dan layar LCD.</li>
    <li>Pemakaian pelindung panas/jarak tambahan pada sambungan kabel PVC ke busbar bersuhu 85 &deg;C.</li>
    <li>Evaluasi ulang KHA kabel feeder di dalam panel ketika suhu udara internal mencapai 45–50 &deg;C.</li>
    <li>Penyusunan profil titik ukur termal untuk inspeksi rutin pasca-energisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PVC = Polyvinyl Chloride (batas 70 &deg;C); XLPE = Cross-linked Polyethylene (batas 90 &deg;C); KHA = Kuat Hantar Arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit silang termal: (1) daftar batas suhu operasi maksimum dari tiap komponen dan kabel di dalam kabinet, (2) tentukan suhu puncak internal pada titik pasang masing-masing, (3) terapkan derating pada kabel yang melewati kompartemen panas, (4) pindahkan perangkat sensitif ke zona paling sejuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel NYY (PVC 70 &deg;C) yang diterminasi pada busbar bersuhu kerja 85 &deg;C akan mengalami degradasi isolasi cepat; solusinya adalah menurunkan kenaikan suhu busbar (&Delta;T) atau mengganti segmen koneksi akhir dengan kabel berisolasi lebih tinggi (XLPE/silikon) sesuai verifikasi. Latihan: Susun urutan 4 komponen panel dari yang paling toleran hingga paling rentan terhadap panas berlebih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan papan sirkuit tercetak (PCB) tahan suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 tentang manajemen termal dan mengantarkan pembahasan keselamatan busur api internal di Bab 17. Sumber: IEC 61439-1:2020; IEC 60890.</p>
  <h4>Kesalahan umum</h4><p>Mengecek suhu busbar saja lalu melupakan bahwa suhu di area atas panel tempat meter digital terpasang dapat 10–15 &deg;C lebih tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Mitigasi Busur Api Internal (Internal Arc) dan K3 Panel</h2></summary>
<p><strong>Catatan:</strong> Membahas perbedaan proteksi busur api internal dari Form pemisahan, pembaruan standar IEC TS 61641:2026, proteksi pasif/aktif, serta prosedur kerja aman LOTO.</p>
  <details>
  <summary><h3>A. Pembedaan Form Pemisahan Internal dari Ketahanan Internal Arc</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir berbahaya saat menentukan proteksi ledakan busur listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara akurat bahwa Form 4b tidak menjamin ketahanan terhadap gangguan busur api internal dan menyebutkan kriteria terpisah untuk keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringatan resmi IEC 61439-2:2020 bahwa Form (1–4b) hanya mengklasifikasikan sekat fisik pemisahan dan bukan rating internal arc.</li>
    <li>Mengapa gangguan busur api menghasilkan gelombang tekanan tinggi, suhu ekstrem plasma, gas beracun, dan semburan partikel logam.</li>
    <li>Pernyataan bahwa verifikasi ketahanan busur api harus diuji dan dibuktikan secara terpisah pada desain spesifik.</li>
    <li>Kondisi saat pemeliharaan: standar ketahanan busur api umumnya menguji kondisi pintu tertutup dan tidak menjamin keselamatan bila pintu terbuka.</li>
    <li>Pentingnya menyusun klausul spesifikasi terpisah pada dokumen pengadaan MDP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Internal arc fault = gangguan busur api listrik di dalam selungkup panel; Arc flash = semburan energi termal dan tekanan akibat busur api.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur peninjauan spesifikasi: (1) periksa apakah dokumen tender menyebut ketahanan internal arc, (2) pastikan mencantumkan standar uji busur api tersendiri (bukan hanya menyebut 'Form 4b'), (3) minta laporan pengujian desain spesifik lengkap dengan nilai arus (kA) dan durasi (s) yang telah lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada evaluasi vendor LVMDP 2500 A, vendor hanya melampirkan sertifikat IEC 61439-2 Form 4b sebagai klaim 'tahan arc flash'. Klaim ditolak karena tidak ada bukti uji busur api internal. Latihan: Tulis 2 kalimat klausul spesifikasi yang jelas untuk memisahkan kebutuhan Form 3b dan pengujian ketahanan internal arc.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan energi insiden kalori/cm&sup2; dan pemilihan pakaian APD lengkap (dibahas di rumpun K3 Kelistrikan dan Bahaya Arc Flash).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peringatan Form di Bab 13.A dan membuka acuan standar baru pada Subbab 17.B. Sumber: IEC TS 61641:2026 (menggantikan TR 61641:2014).</p>
  <h4>Kesalahan umum</h4><p>Berdiri di depan panel Form 4b berenergi tanpa APD busur api karena mengira sekat tipis internal dapat menahan ledakan 40 kA.</p>
  </details>
  <details>
  <summary><h3>B. Pembaruan Standar IEC TS 61641:2026 terhadap IEC TR 61641:2014</h3></summary>
  <p><strong>Catatan:</strong> Memahami perkembangan standar internasional terbaru untuk mitigasi busur api panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali cakupan pembaruan IEC TS 61641:2026 yang menggantikan IEC TR 61641:2014 dan IEC TS 63107:2020 untuk rakitan tegangan rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status standar terkini: IEC TS 61641:2026 (Agustus 2026) menggantikan IEC TR 61641:2014 dan IEC TS 63107:2020.</li>
    <li>Tiga pendekatan utama yang dicakup: proteksi pasif (konstruksi mekanis), proteksi aktif (sistem mitigasi internal), dan zona proteksi penyalaan busur (arc ignition protected zones).</li>
    <li>Pengakuan bahwa spesifikasi proyek lama yang masih mengacu dokumen 2014/2020 tetap dapat ditemui di lapangan.</li>
    <li>Tujuh kriteria evaluasi klasik pengujian internal arc (pintu terkunci, tidak ada bagian terlempar, indikator pakaian katun tidak menyala, kontinuitas PE tetap utuh, dsb.).</li>
    <li>Keterbatasan: tidak menanggung kondisi kerja ketika pintu atau penutup sedang dibuka untuk perawatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IEC TS 61641:2026 = Technical Specification panduan perlindungan gangguan busur api internal pada rakitan switchgear tegangan rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan standar dalam proyek: (1) identifikasi edisi standar yang dikutip kontrak, (2) tentukan pendekatan proteksi yang dipilih (pasif, aktif, atau zona bebas penyalaan), (3) pastikan bukti verifikasi sesuai dengan pendekatan yang diklaim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek rumah sakit baru tahun 2026 mencantumkan IEC TS 61641:2026 dengan kombinasi proteksi aktif pada busbar utama MDP dan zona terisolasi pada sambungan riser. Latihan: Sebutkan 3 pendekatan perlindungan busur api yang tercakup pada IEC TS 61641:2026.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara detail prosedur pemasangan indikator katun pada ruang uji laboratorium.</p>
  <h4>Keterkaitan</h4><p>Memperbarui landasan standar Bab 2 dan mengarahkan pilihan desain mitigasi pada Subbab 17.C. Sumber: IEC TS 61641:2026 (menggantikan TR 61641:2014).</p>
  <h4>Kesalahan umum</h4><p>Menyalin klausul IEC TR 61641:2014 secara otomatis pada proyek baru tanpa memeriksa pembaruan IEC TS 61641:2026.</p>
  </details>
  <details>
  <summary><h3>C. Proteksi Pasif (Konstruksi Mekanis) vs Proteksi Aktif (Mitigasi Cepat)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua strategi utama untuk membatasi bahaya busur api internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kelebihan, keterbatasan, dan aplikasi proteksi pasif terhadap proteksi aktif pada panel MDP gedung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proteksi pasif: penguatan engsel, kait pintu berat, pelat pelepas tekanan (pressure relief flap) di puncak panel, serta saluran pembuangan gas panas.</li>
    <li>Proteksi aktif: sistem deteksi cahaya + arus lebih (arc-flash relay) atau perangkat penhubung singkat cepat (quenching device) untuk memutus energi dalam hitungan milidetik.</li>
    <li>Mengapa sistem pasif tidak menghentikan kerusakan di dalam panel (hanya melindungi personel di luar saat pintu tertutup).</li>
    <li>Keunggulan sistem aktif dalam menekan kerusakan busbar, waktu henti (downtime), dan energi insiden.</li>
    <li>Kombinasi ideal pada fasilitas vital: konstruksi kuat pasif ditambah deteksi aktif atau ZSI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pressure relief flap = katup pelepas tekanan di atas kubikel; Arc-flash relay = relai pemutus ultra-cepat berbasis sensor cahaya optik dan arus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan strategi: (1) evaluasi arus hubung singkat prospektif di MDP (misal &ge; 25–50 kA), (2) periksa tinggi plafon ruang panel untuk pembuangan gas panas proteksi pasif, (3) nilai apakah pemulihan cepat menuntut proteksi aktif untuk mencegah panel terbakar total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LVMDP 2500 A di basement dengan plafon rendah tanpa saluran buang gas keluar, pemasangan sensor optik + relai arc-flash aktif yang men-trip ACB dalam hitungan milidetik secara efektif membatasi energi kerusakan. Latihan: Jelaskan mengapa penempatan pelat pelepas tekanan di atap panel menjadi berbahaya bila ada teknisi atau saluran kabel tepat di atasnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan perangkat elektronik internal relai arc-flash atau algoritma pemrosesan optik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep mitigasi cepat ZSI Bab 12.C dan menjadi input penandaan bahaya Subbab 17.D. Sumber: IEC TS 61641:2026 (menggantikan TR 61641:2014).</p>
  <h4>Kesalahan umum</h4><p>Mengunci rapat seluruh permukaan atas panel tanpa saluran pelepas tekanan sehingga pintu depan terhempas keluar saat terjadi busur api.</p>
  </details>
  <details>
  <summary><h3>D. Pelabelan Bahaya Listrik dan Batas Kerja Aman Panel</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan informasi risiko kepada setiap personel sebelum membuka panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang isi label peringatan keselamatan pada pintu luar panel MDP/SDP sesuai praktik K3 kelistrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen informasi wajib pada label peringatan: simbol petir tegangan tinggi, tegangan nominal (400 V / 230 V), arus hubung singkat terhitung, serta peringatan risiko arc flash.</li>
    <li>Penempatan label sumber ganda (backfeed warning) jika panel menerima suplai dari PLN, genset, dan/atau sistem surya.</li>
    <li>Kewajiban mencantumkan batas akses hanya untuk personel listrik kompeten (authorized/qualified personnel).</li>
    <li>Keterbacaan label dari jarak aman sebelum teknisi mendekati pintu kabinet.</li>
    <li>Penyelarasan antara label fisik di panel dengan hasil pembaruan studi proteksi/hubung singkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Backfeed = potensi suplai balik dari sumber sekunder/genset/PV; Authorized personnel = teknisi listrik terlatih yang diberi wewenang tertulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur peninjauan pelabelan: (1) identifikasi semua sumber daya masuk yang mungkin menghidupkan panel, (2) susun label peringatan jelas dan tahan lama di muka pintu utama, (3) cantumkan tanggal pembaruan data, (4) periksa keutuhan label setiap inspeksi tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pintu MDP mencantumkan tanda bahaya segitiga kuning 'AWAS TEGANGAN 400 V / 50 Hz — RISIKO BUSUR API — SUMBER GANDA: PLN &amp; GENSET — HANYA PETUGAS BERWENANG'. Latihan: Tambahkan 2 informasi keselamatan yang kurang pada label sederhana bertuliskan hanya 'BAHAYA LISTRIK'.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman komprehensif NFPA 70E atau regulasi K3 nasional pada rumpun khusus K3.</p>
  <h4>Keterkaitan</h4><p>Mendukung kesiapan dokumen K3/SLO Bab 2.D dan prosedur kerja aman Subbab 17.E. Sumber: IEC TS 61641:2026 (menggantikan TR 61641:2014).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan label peringatan bahaya terlepas atau tertimpa stiker vendor lain sehingga peringatan sumber ganda tidak terlihat.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Isolasi Aman dan LOTO saat Pemeliharaan Panel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan disiplin pemadaman energi sebelum melakukan inspeksi atau pengencangan baut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan tahapan baku Lockout/Tagout (LOTO) dan verifikasi ketiadaan tegangan sebelum membuka panel MDP/SDP untuk servis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan 6 langkah kerja aman: identifikasi sumber, matikan beban dan buka pemutus, kunci &amp; pasang label (LOTO), uji ketiadaan tegangan (prove-test-prove), pasang pembumian sementara bila perlu, serta amankan area kerja.</li>
    <li>Penggunaan alat penguji tegangan berating CAT IV/CAT III yang sesuai dan teruji sebelum dan sesudah pengukuran.</li>
    <li>Penguncian mekanis menggunakan hasp, gembok pribadi teknisi, dan tag identitas pemilik kunci.</li>
    <li>Larangan bekerja sendiri saat melakukan pengukuran pada panel bertegangan tinggi/arus besar.</li>
    <li>Prosedur pelepasan LOTO dan verifikasi sebelum re-energisasi panel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LOTO = Lockout/Tagout; Prove-Test-Prove = uji alat pengukur pada sumber diketahui, ukur sirkuit target, lalu uji ulang pada sumber diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eksekusi pemeliharaan: (1) koordinasikan jadwal shutdown dengan pengelola gedung, (2) buka breaker dari posisi aman (atau remote), (3) pasang gembok dan tag pribadi di tuas padlock/cradle posisi isolated, (4) lakukan prove-test-prove pada seluruh kombinasi fasa-fasa dan fasa-netral/tanah, (5) mulai pekerjaan fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengencangkan baut busbar pada SDP, teknisi mematikan MCCB hulu di MDP, memasang gembok pribadi + tag 'JANGAN DIHIDUPKAN', lalu memverifikasi nol volt di terminal L1-L2-L3-N-PE memakai voltage tester terkalibrasi. Latihan: Jelaskan mengapa langkah 'uji ulang alat ukur setelah pengukuran' wajib ada dalam prosedur prove-test-prove.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur kerja bertegangan penuh (live working) dengan alat isolasi khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keselamatan Bab 17 dan menyiapkan pelaksanaan komponen pendukung Bab 18 serta pengujian Bab 19. Sumber: IEC TS 61641:2026 (menggantikan TR 61641:2014).</p>
  <h4>Kesalahan umum</h4><p>Hanya memercayai lampu indikator pintu panel padam tanpa mengukur langsung ketiadaan tegangan di terminal dalam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Komponen Pendukung: Metering, CT, SPD, dan Interlock</h2></summary>
<p><strong>Catatan:</strong> Membahas instrumen ukur, trafo arus (CT), pengaman surja (SPD) IEC 61643-11, sistem interlock PLN-genset, serta aksesori kontrol sederhana non-PLC.</p>
  <details>
  <summary><h3>A. Pemasangan Trafo Arus (CT) dan Power Meter pada MDP/SDP</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketepatan pembacaan arus, tegangan, daya, dan harmonik panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rasio CT, kelas akurasi, dan rating burden serta memahami keselamatan wajib rangkaian sekunder CT saat pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan CT di sisi incoming untuk pemantauan beban total dan di feeder utama untuk alokasi energi gedung.</li>
    <li>Penentuan rasio CT standar (misal 1500/5 A atau 400/5 A) sedikit di atas arus nominal operasi.</li>
    <li>Pemilihan kelas akurasi: Kelas 1,0/0,5 untuk metering energi internal, Kelas 0,5S/0,2S untuk audit presisi.</li>
    <li>Bahaya fatal membuka rangkaian sekunder CT dalam kondisi busbar primer berarus (memicu tegangan puncak sangat tinggi).</li>
    <li>Penggunaan blok terminal hubung singkat (shorting terminal block) khusus untuk penggantian/kalibrasi meter secara aman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>CT = Current Transformer; Burden = beban impedansi maksimum sekunder CT (VA); Shorting block = terminal uji dengan jembatan hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan dan instalasi: (1) pilih rasio CT sesuai arus nominal dan dimensi lubang busbar, (2) hitung total beban VA dari kabel sekunder + meter agar &le; burden CT, (3) pastikan orientasi arah P1&rarr;P2 seragam di ketiga fasa, (4) hubungkan salah satu ujung sekunder (S2) ke bumi bila disyaratkan dan sediakan shorting block.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MDP 1600 A dipilih tiga CT rasio 1600/5 A kelas 0,5 burden 10 VA. Sebelum melepas power meter digital untuk perbaikan, teknisi wajib menutup sakelar hubung singkat pada shorting block CT. Latihan: Mengapa kebalikan orientasi P1-P2 pada satu CT fasa L2 menyebabkan pembacaan daya aktif (kW) dan faktor daya (cos &phi;) meter menjadi salah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas CT proteksi diferensial kelas P/PX atau pengintegrasian SCADA tingkat gedung.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi penyeimbangan fasa Bab 3.D dan ditempatkan pada kompartemen metering Bab 15.A. Sumber: IEC 61643-11; IEC 60947-2:2024; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel sekunder CT yang terlalu kecil dan panjang sehingga melebihi rating VA burden dan menurunkan ketepatan pembacaan.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi Surge Protective Device (SPD) Sesuai IEC 61643-11</h3></summary>
  <p><strong>Catatan:</strong> Melindungi instalasi panel dan beban gedung dari lonjakan tegangan petir dan pensaklaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih posisi dan tipe SPD (Tipe 1, Tipe 2, atau Tipe 1+2) beserta pemutus cadangan (backup CB/fuse) dan panjang kabel sambungan minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi SPD Tipe 1 pada MDP (untuk gedung bermenara/penangkal petir eksternal) dan Tipe 2 pada SDP/MDP standar.</li>
    <li>Parameter kunci IEC 61643-11: U_c (tegangan operasi kontinu maks), I_imp (arus impuls 10/350 &mu;s Tipe 1), I_n/I_max (arus 8/20 &mu;s Tipe 2), dan U_p (level proteksi tegangan).</li>
    <li>Aturan emas panjang kabel sambungan SPD: total panjang lead (a + b) sesingkat mungkin (&le; 0,5 m) agar jatuh tegangan induktif L&middot;di/dt tidak menaikkan tegangan sisa.</li>
    <li>Kebutuhan pemutus cadangan (backup MCCB/fuse) di hulu SPD untuk memutus arus hubung singkat bila elemen MOV mengalami kegagalan termal.</li>
    <li>Kontak status indikator kegagalan (remote alarm) dan jendela indikator warna hijau/merah pada modul SPD.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>SPD = Surge Protective Device; U_p = voltage protection level (kV); U_c = max continuous operating voltage (V); MOV = Metal Oxide Varistor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur instalasi SPD: (1) tentukan tipe SPD berdasarkan risiko petir gedung (Tipe 1+2 pada LVMDP, Tipe 2 pada SDP), (2) pastikan U_c &ge; 1,1 &times; U_n (lazim 275 V–320 V untuk fasa-netral 230 V), (3) pasang backup CB sesuai rekomendasi katalog pabrikan, (4) tarik kabel V-shape sesingkat mungkin (&le; 0,5 m) menuju busbar dan terminal PE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: LVMDP gedung bertingkat berpenangkal petir eksternal memasang SPD Tipe 1+2 (I_imp = 25 kA/kutub, U_p &le; 1,5 kV) dengan kabel sambungan lurus sepanjang 0,35 m melalui pemutus cadangan khusus. Latihan: Jelaskan mengapa menggulung kelebihan panjang kabel SPD sepanjang 1,5 m di dalam panel merusak efektivitas proteksi surja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem penangkal petir eksternal bangunan (dibahas di rumpun Pembumian dan Proteksi Petir).</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinasi tegangan impuls U_imp Bab 9.C dan terhubung ke busbar PE Bab 15.C. Sumber: IEC 61643-11; IEC 60947-2:2024; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Memasang SPD langsung pada busbar utama tanpa pemutus cadangan atau jauh di ujung kompartemen dengan kabel sambungan melingkar panjang.</p>
  </details>
  <details>
  <summary><h3>C. Interlock Mekanis dan Elektrik Antar-Incomer PLN-Genset dan Bus Coupler</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penggabungan dua sumber tidak sinkron yang memicu ledakan panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang prinsip interlock mekanis dan elektrik untuk skema 2-sumber (PLN &amp; Genset) maupun skema 2-incomer + bus coupler (2-dari-3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan keselamatan fatal: menutup bersamaan pemutus PLN dan genset tanpa sinkronisasi menyebabkan gangguan arus hubung singkat dahsyat.</li>
    <li>Interlock mekanis: menggunakan tuas batang baja, kabel Bowden, atau sistem kunci Castell (key interlock) sebagai lapisan pengaman primer.</li>
    <li>Interlock elektrik: menggunakan kontak bantu normally-closed (NC) dari pemutus lawan yang dirangkai seri pada koil penutup (closing coil XF).</li>
    <li>Konfigurasi klasik 2-out-of-3: dari tiga ACB (Incomer 1, Incomer 2, Bus Coupler), maksimal hanya dua pemutus yang boleh tertutup bersamaan.</li>
    <li>Kewajiban memverifikasi interlock dalam kondisi panel masih belum bertegangan sebelum komisioning.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>NC = Normally Closed contact; Castell key interlock = sistem penguncian mekanis dengan jumlah kunci fisik terbatas agar tidak mungkin dua pintu/breaker aktif bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian interlock: (1) uji skema elektrik dengan memutus koil XF lawan saat satu ACB tertutup, (2) uji tahanan mekanis dengan mencoba memaksa penutupan ACB ketiga pada sistem 2-dari-3, (3) pastikan tidak ada tombol manual override yang mudah ditekan tanpa prosedur khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada LVMDP dengan 2 trafo dan 1 bus coupler, bila Trafo 1 dan Trafo 2 beroperasi melayani busbar masing-masing, kunci mekanis bus coupler terkunci di posisi OFF sehingga dua sumber trafo tidak bisa terhubung paralel secara tidak sengaja. Latihan: Gambarkan tabel kebenaran 8 baris (A, B, C) untuk status yang diizinkan dan dilarang pada interlock 2-dari-3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman otomatis sekuens AMF/ATS atau modul sinkronisasi paralel generator.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perangkat kontrol ACB (XF/MX/OF) dari Bab 11.D dan menjadi bahan uji fungsi pada Bab 19.D. Sumber: IEC 61643-11; IEC 60947-2:2024; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan interlock elektrik saja tanpa pengaman mekanis sehingga kesalahan pengawatan atau penekanan tombol manual tetap bisa menggabungkan dua sumber.</p>
  </details>
  <details>
  <summary><h3>D. Lampu Indikator Fasa, Push Button, dan Proteksi Rangkaian Kontrol</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan visualisasi status panel dan pengamanan kabel instrumen internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih indikator status pintu panel dan ukuran sekering/MCB pelindung kabel kontrol metering agar aman terhadap gangguan pendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan tiga lampu indikator fasa (L1, L2, L3) di pintu depan untuk memberi informasi visual keberadaan tegangan masuk.</li>
    <li>Standar pemilihan warna lampu indikator status (sesuai praktik gedung/IEC 60073: misal ON/OFF/TRIP dibedakan jelas dan diberi label teks).</li>
    <li>Pemasangan MCB 2–6 A atau sekering (fuse) proteksi tepat setelah tap-off busbar menuju rangkaian lampu indikator, meter tegangan, dan koil kontrol.</li>
    <li>Penggunaan kabel kontrol fleksibel berisolasi sesuai rating tegangan panel (misal NYAF 1,5 mm&sup2;) dengan ferrule penanda.</li>
    <li>Pemisahan proteksi sirkuit bantu agar gangguan pendek pada lampu indikator pintu tidak memicu trip ACB utama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>NYAF = kabel inti tembaga serabut fleksibel berisolasi PVC; Pilot lamp = lampu indikator status berbahan LED rendah panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur instalasi rangkaian bantu: (1) ambil suplai tegangan referensi sedekat mungkin setelah pemutus incomer atau busbar, (2) pasang langsung MCB/fuse berkapasitas pemutusan (I_cu/I_cn) memadai terhadap I_k'' busbar (sangat penting di dekat busbar MDP!), (3) gunakan kabel fleksibel berpita spiral saat melintasi engsel pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada busbar utama ber-I_k'' = 35 kA, jalur tegangan menuju meter dan lampu indikator pintu dilindungi fuse HRC berkapasitas pemutusan &ge; 50 kA atau MCB khusus ber-rating tinggi agar kabel kontrol tidak meledak bila terjadi hubung singkat di engsel pintu. Latihan: Jelaskan mengapa memasang MCB 6 A berating 4,5 kA langsung menempel ke busbar MDP 35 kA sangat berbahaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan panel kontrol HMI atau sistem pencahayaan darurat gedung.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen instrumen Subbab 18.A dan menyiapkan kerapian wiring pada Subbab 18.E. Sumber: IEC 61643-11; IEC 60947-2:2024; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel tipis 0,75 mm&sup2; langsung dari busbar utama 1600 A menuju lampu pintu tanpa fuse/MCB berkapasitas pemutusan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Standar Wiring Harness Internal Non-PLC dan Kerapian Pintu</h3></summary>
  <p><strong>Catatan:</strong> Memastikan instalasi kabel kontrol internal rapi, aman saat pintu bergerak, dan mudah dilacak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan standar penataan kabel kontrol internal pada pintu panel tanpa memasuki skema logika maupun perangkat keras PLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan spiral wrap atau flexible conduit pada lintasan kabel melintasi engsel pintu agar kabel tidak terjepit atau patah tekuk.</li>
    <li>Penetapan batas pengisian maksimum wiring duct (umumnya &le; 70%–80%) untuk menjaga ventilasi dan kemudahan perbaikan.</li>
    <li>Pengikatan kabel rapi dengan cable tie yang tidak terlalu kencang hingga mencekik isolasi.</li>
    <li>Pemasangan skema wiring kontrol singkat di saku dokumen dalam pintu.</li>
    <li>Kewajiban membatasi desain hanya pada rangkaian bantu MDP/SDP (metering, indikator, shunt trip, interlock keras).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Wiring duct = kanal pelindung plastik berlubang sisi untuk penataan kabel; Spiral wrap = pembungkus fleksibel pelindung bundel kabel pintu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan akhir wiring: (1) buka-tutup pintu penuh 90&deg;–120&deg; untuk memastikan bundel kabel engsel tidak tertarik atau tergesek tepi logam tajam, (2) periksa seluruh ferrule cocok dengan gambar, (3) pastikan kerapatan sekrup terminal blok tidak mudah lepas saat ditarik ringan (pull test).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bundel kabel lampu indikator, tombol emergency stop, dan meter pada pintu kolom Incomer MDP melewati flexible sleeve berpelindung ujung karet sehingga tidak bergesekan dengan tepi tajam rangka pintu. Latihan: Sebutkan 3 titik periksa mekanis wajib pada kabel pintu panel saat melakukan inspeksi FAT di bengkel perakit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkabelan bus komunikasi PLC, pengalamatan IP industri, atau pemrograman logika kontrol.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan mengalirkan panel yang sudah lengkap menuju tahapan pengujian dan komisioning Bab 19. Sumber: IEC 61643-11; IEC 60947-2:2024; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menarik kabel instrumen lurus tegang melintasi sudut tajam engsel pintu sehingga isolasi terkelupas akibat buka-tutup berkali-kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Verifikasi Desain, Pengujian Rutin, dan Komisioning Panel</h2></summary>
<p><strong>Catatan:</strong> Menguraikan protokol pembuktian mutu akhir panel di pabrik (FAT) dan di lokasi proyek (SAT) berdasarkan IEC 61439-1:2020 dan PUIL 2020.</p>
  <details>
  <summary><h3>A. Perbandingan Design Verification (13 Butir) dan Routine Verification</h3></summary>
  <p><strong>Catatan:</strong> Memahami beda pengujian tipe desain asli dengan pemeriksaan rutin setiap unit produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kelompok verifikasi konstruksi dan kinerja pada design verification (13 butir IEC 61439-1) dari pemeriksaan wajib routine verification pada setiap panel jadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>13 butir design verification IEC 61439-1: mencakup kekuatan material, derajat proteksi, clearance/creepage, perlindungan kejut listrik, rangkaian dalam, terminal, dielektrik, kenaikan suhu, ketahanan hubung singkat, EMC, dan operasi mekanis.</li>
    <li>Tujuan routine verification: mendeteksi cacat perakitan, kesalahan pengawatan, dan kerusakan komponen pada setiap unit panel sebelum dikirim.</li>
    <li>Checklist routine verification: derajat proteksi IP visual, jarak bebas/rambat, kontinuitas PE, komponen terpasang, pengawatan, terminal, operasi mekanis, serta uji dielektrik.</li>
    <li>Pengelompokan siapa yang melaksanakan: OM (design verification) vs AM (routine verification).</li>
    <li>Pengarsipan sertifikat hasil uji dalam buku manual serah terima.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Design verification = pembuktian kepatuhan desain acuan OM; Routine verification = inspeksi wajib oleh AM pada 100% unit panel jadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit dokumen mutu: (1) pastikan setiap unit MDP/SDP memiliki bukti 13 butir design verification dari seri rakitannya, (2) periksa laporan routine verification bernomor seri unik yang ditandatangani inspector AM, (3) tolak pengiriman bila terdapat butir uji rutin bertanda 'N/A' tanpa dasar teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panel builder membuat 5 buah SDP identik; seluruh 5 panel cukup memakai satu dasar design verification yang sama, tetapi setiap unit (no. seri 1 s.d. 5) wajib menjalani routine verification sendiri. Latihan: Kelompokkan 6 item berikut ke Design Verification atau Routine Verification: uji hubung singkat busbar, uji kekencangan baut unit ke-3, uji kenaikan suhu penuh, uji fungsi interlock unit jadi, uji dielektrik 1 menit, uji EMC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian destruktif laboratorium tegangan tinggi secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanggung jawab OM/AM Bab 1.C dengan pengujian listrik spesifik Subbab 19.B–19.D. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uji nyala sederhana (power-on test) di bengkel sudah cukup menggantikan seluruh rangkaian routine verification IEC 61439-1.</p>
  </details>
  <details>
  <summary><h3>B. Uji Kekuatan Dielektrik dan Pengukuran Tahanan Isolasi (Megger)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada cacat isolasi atau jarak bebas terlalu dekat sebelum energisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur uji tahanan isolasi (megger) dan memahami syarat uji tegangan tahan frekuensi daya (power-frequency withstand) sesuai IEC 61439-1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan uji dielektrik tegangan AC 1 menit/singkat (contoh 1890 V AC untuk U_i &le; 690 V menurut tabel IEC 61439-1) dari uji tahanan isolasi DC (megger 500/1000 V DC).</li>
    <li>Syarat penting sebelum uji: lepas/isolasi komponen elektronik sensitif (meter digital, SPD, trip unit elektronik, kapasitor) agar tidak rusak oleh tegangan uji tinggi.</li>
    <li>Kombinasi pengukuran antar-fasa (L1-L2, L2-L3, L3-L1), fasa-netral (L-N), dan fasa/netral terhadap bumi/rangka (L/N-PE).</li>
    <li>Ambang kelulusan praktis tahanan isolasi: umumnya &ge; 100 M&Omega; untuk panel baru pabrik (batas minimum aturan lapangan instalasi &ge; 1 M&Omega; sesuai PUIL pada 500/1000 V DC untuk sistem 400 V).</li>
    <li>Pencatatan suhu dan kelembapan ruangan saat pengujian karena berpengaruh pada nilai M&Omega;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IR = Insulation Resistance (M&Omega;); Megger = insulation tester tegangan DC; Hi-Pot = High Potential dielectric withstand test (V AC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian aman: (1) pastikan seluruh SPD, CT/meter sensitif, dan koil elektronik telah dilepas dari busbar, (2) tutup seluruh breaker dalam panel agar jalur utama terhubung, (3) ukur seluruh kombinasi fasa dan PE, (4) buang muatan sisa (discharge) sebelum menyentuh busbar, (5) catat seluruh hasil dalam tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum pengiriman SDP 400 V, uji tahanan isolasi 1000 V DC menunjukkan L1-L2 = 420 M&Omega;, L2-L3 = 390 M&Omega;, L1-PE = 350 M&Omega;, serta L1-N = 380 M&Omega; (lulus jauh di atas standar). Latihan: Sebutkan 2 komponen yang wajib diputus koneksinya sebelum menerapkan tegangan uji 1000 V DC pada busbar MDP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji impuls petir 1,2/50 &mu;s laboratorium independen.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi koordinasi isolasi Bab 9.C–9.D secara fisik di bengkel maupun di lapangan. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji tegangan tinggi 1890 V AC saat modul SPD masih terhubung sehingga varistor terbakar atau hasil uji langsung gagal palsu.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kontinuitas Sirkuit Proteksi PE dan Pengencangan Torsi Baut</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keandalan jalur grounding seluruh panel dan kekencangan mekanis sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan pemeriksaan torsi 100% sambungan busbar serta uji kontinuitas pembumian (PE) antar-bagian logam terbuka panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi ulang kekencangan baut seluruh sambungan busbar, riser, dan terminal MCCB/ACB memakai kunci torsi terkalibrasi.</li>
    <li>Pemeriksaan visual garis tanda torque seal pada setiap kepala baut.</li>
    <li>Pengukuran resistansi kontinuitas PE antara busbar PE utama dengan rangka baja, pintu depan, dinding samping, dan dudukan ACB/MCCB (umumnya &lt; 0,1 &Omega;).</li>
    <li>Pemeriksaan visual tidak adanya cat yang menghalangi bidang kontak baut pembumian.</li>
    <li>Pencatatan hasil uji kontinuitas dalam formulir FAT/SAT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Earth continuity test = uji hambatan rendah antara BKT (rangka/pintu) dan terminal PE utama; Torque seal = cat penanda inspeksi baut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) lakukan pemeriksaan acak/menyeluruh memakai kunci torsi terkalibrasi pada titik sambungan utama, (2) konfirmasi keberadaan torque seal utuh, (3) ukur resistansi dengan ohmmeter hambatan rendah (micro-ohmmeter/continuity tester) dari busbar PE ke engsel pintu dan panel samping, (4) perbaiki jika melebihi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran kontinuitas pada MDP 4 kolom menghasilkan resistansi pintu Kolom 1 ke PE = 0,03 &Omega; dan dinding samping ke PE = 0,02 &Omega; (lulus baik), sedangkan Kolom 4 terbaca 1,8 &Omega; karena baut bonding terhalang cat; permukaan dikikis dan dikencangkan ulang hingga turun ke 0,03 &Omega;. Latihan: Mengapa uji torsi dan tanda torque seal harus diulang lagi di lokasi setelah panel menempuh perjalanan truk pengangkutan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian resistansi tanah elektroda gedung (earth tester 3-kutub).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi langsung konstruksi baut Bab 9.B dan sistem bonding Bab 15.C. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemeriksaan kekencangan baut dengan tangan atau obeng saja tanpa kunci torsi terkalibrasi.</p>
  </details>
  <details>
  <summary><h3>D. Uji Fungsi Interlock Mekanis/Elektrik dan Injeksi Trip Unit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh logika pengamanan perangkat bekerja persis seperti rancangan sebelum berbeban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan uji operasi mekanis breaker, uji interlock PLN-genset/bus coupler, serta verifikasi setelan unit trip elektronik (LSI/LSIG).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian siklus buka-tutup mekanis manual dan elektrik (motor charging, XF, MX, UVT) pada semua ACB.</li>
    <li>Verifikasi menyeluruh seluruh kombinasi terlarang interlock mekanis dan elektrik (misal sistem 2-dari-3).</li>
    <li>Pengujian verifikasi unit trip elektronik memakai secondary injection test kit (memeriksa kesesuaian waktu trip L, S, I, dan G terhadap kurva TCC).</li>
    <li>Pengecekan fungsi lampu indikator pintu, meter tegangan/arus, serta alarm trip kontak SD/SDE.</li>
    <li>Pengecekan kembali nilai akhir penyetelan dial (final setting lock) setelah pengujian selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Secondary injection = pengujian unit trip elektronik menggunakan alat injeksi sinyal arus rendah tanpa membebani arus primer ribuan ampere.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji fungsi: (1) pastikan panel dalam kondisi tanpa tegangan utama (uji kontrol memakai sumber bantu), (2) coba semua kombinasi interlock untuk memastikan pemutus yang dilarang tetap tidak bisa ditutup, (3) jalankan injeksi sekunder pada ACB/MCCB elektronik utama dan bandingkan waktu trip aktual dengan kurva TCC, (4) dokumentasikan setiap angka penyetelan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji interlock 2-dari-3 MDP, saat ACB Incomer 1 dan Bus Coupler sudah posisi ON, teknisi mencoba menekan tombol close ACB Incomer 2 secara elektrik dan mekanis; breaker menolak menutup (lulus). Latihan: Sebutkan 3 titik penyetelan (setting) pada trip unit elektronik LSI yang wajib dicocokkan terhadap studi koordinasi Bab 12 saat SAT.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji injeksi arus primer penuh ribuan ampere di lapangan.</p>
  <h4>Keterkaitan</h4><p>Membuktikan penerapan rancangan koordinasi Bab 12 dan interlock Bab 18.C secara nyata. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan panel dengan dial penyetelan unit trip masih berada pada posisi default pabrik tanpa disesuaikan dengan dokumen studi koordinasi.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi FAT, SAT, Berita Acara Komisioning, dan Kesiapan SLO</h3></summary>
  <p><strong>Catatan:</strong> Menutup proyek panel dengan jejak dokumen lengkap dan sah untuk pengoperasian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa serah terima akhir (punch list) dan kelengkapan dokumen komisioning sebelum MDP/SDP diserahkan ke pengelola gedung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan cakupan FAT (di bengkel perakit sebelum kirim) dan SAT (di lokasi gedung setelah terpasang dan kabel ditarik).</li>
    <li>Pemeriksaan visual pasca-instalasi: kebersihan dalam panel dari potongan kabel/serbuk bor, penutupan blank plate, dan kecocokan warna fasa PUIL 2020.</li>
    <li>Pengukuran tegangan antarfasa, fasa-netral, dan urutan putaran fasa (phase sequence) pada saat energisasi pertama tanpa beban.</li>
    <li>Pengecekan awal termografi inframerah beberapa jam setelah beban normal beroperasi.</li>
    <li>Bundel serah terima: SLD as-built, jadwal beban, laporan FAT/SAT, buku manual ACB/MCCB, serta daftar suku cadang kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>FAT = Factory Acceptance Test; SAT = Site Acceptance Test; Punch list = daftar temuan ketidaksesuaian yang harus dibereskan sebelum serah terima akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan komisioning: (1) pastikan seluruh item kritis punch list bernilai tertutup (closed), (2) verifikasi kebersihan ruang dalam busbar chamber dengan vacuum cleaner non-logam, (3) lakukan energisasi bertahap dari incomer menuju feeder kosong, (4) rekam tegangan dan urutan fasa, (5) serahkan bundel dokumen as-built.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat SAT MDP, ditemukan serbuk logam hasil pengeboran gland plate masih tertinggal di atas isolator busbar; energisasi ditunda hingga panel dibersihkan penuh dan diuji ulang tahanan isolasinya. Latihan: Susun 5 poin checklist penutup sebelum memberi tanda persetujuan energisasi pertama panel SDP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur hukum penagihan termin kontrak atau garansi komersial.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh siklus verifikasi Bab 19 dan mengantarkan pembaca ke studi kasus terpadu di Bab 20. Sumber: IEC 61439-1:2020; PUIL 2020.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan potongan kawat, sekrup cadangan, dan sisa majun di bagian dasar lemari panel yang berisiko memicu hubung singkat saat energisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Perancangan MDP 1600 A dan SDP Gedung Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh kaidah desain, perhitungan busbar, koordinasi proteksi, pemisahan internal, dan audit mutu dalam satu studi kasus lengkap gedung komersial.</p>
  <details>
  <summary><h3>A. Profil Beban Gedung Komersial 1600 A, 400/230 V, 50 Hz, I_k'' = 35 kA</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan data masukan realistis untuk satu rancangan LVMDP dan SDP lantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel neraca beban, menentukan kapasitas transformator, arus rencana LVMDP, serta parameter arus hubung singkat titik desain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data sistem: suplai trafo 1000 kVA (20 kV/400 V, 50 Hz, V_LL = 400 V, u_k = 5%–6%) plus genset cadangan 800 kVA.</li>
    <li>Arus pengenal nominal sekunder trafo: I_n = 1000.000 / (&radic;3 &times; 400) &approx; 1443 A &rarr; dipilih kapasitas panel MDP 1600 A.</li>
    <li>Arus hubung singkat simetris awal di busbar MDP: I_k'' = 35 kA dengan rasio R/X = 0,25.</li>
    <li>Daftar 6 kelompok beban utama: 4 SDP lantai (masing-masing 200–250 A), feeder chiller 400 A, dan feeder pompa/lift 250 A.</li>
    <li>Kondisi ruang panel: ruang listrik indoor berventilasi mekanis tanpa AC (suhu ruang puncak 38 &deg;C, asumsi internal panel 45 &deg;C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>u_k = impedansi hubung singkat transformator (%); I_k'' = arus hubung singkat simetris awal di titik busbar MDP (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan basis desain: (1) hitung arus sekunder trafo, (2) tetapkan arus rencana dan margin ekspansi, (3) terapkan RDF pada beban campuran lantai, (4) rekam parameter I_k'', R/X, suhu ambien, dan batas tanpa panel PLC sebagai dokumen Design Basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan rasio R/X = 0,25 dan I_k'' = 35 kA, faktor puncak &kappa; = 1,02 + 0,98 e^(&minus;0,75) &approx; 1,483 sehingga i_p = 1,483 &times; 1,4142 &times; 35 kA &approx; 73,4 kA (verifikasi terhadap nilai i_p maksimum desain proyek). Latihan: Ulangi perhitungan arus nominal sekunder trafo dan faktor &kappa; jika gedung menggunakan trafo 1250 kVA dengan R/X = 0,20.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sisi tegangan menengah 20 kV maupun ruang kontrol genset PLC.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 1–3 menjadi basis data numerik tunggal untuk Subbab 20.B–20.E. Sumber: IEC 61439-2:2020; IEC 60947-2:2024; DIN 43671; IEC 60865-1:2011.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar ukuran busbar dan breaker tanpa menuliskan dokumen basis desain (Design Basis) terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan ACB Incomer, MCCB Feeder, dan Koordinasi Selektivitas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip IEC 60947-2 dan diskriminasi proteksi pada studi kasus 1600 A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih spesifikasi ACB incomer, MCCB feeder utama, serta memverifikasi rasio I_cu/I_cs dan selektivitas waktunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Incomer PLN dan Genset: ACB 1600 A, 4-pole, Withdrawable, Kategori B, U_e = 690 V, I_cu = I_cs = 50 kA, I_cw = 50 kA (1 s), unit trip elektronik LSI/LSIG.</li>
    <li>Interlock PLN-Genset: kombinasi interlock mekanis dan elektrik agar kedua sumber tidak terhubung paralel.</li>
    <li>Feeder chiller: MCCB 400 AF/350 AT, I_cu = 50 kA, I_cs = 100% I_cu, unit trip elektronik.</li>
    <li>Feeder SDP lantai: MCCB 250 AF/225 AT, I_cu = 36 kA (terverifikasi &ge; I_k'' lokal atau memakai tabel koordinasi resmi), I_cs = 75%–100%.</li>
    <li>Koordinasi selektivitas waktu: ACB incomer disetel t_sd = 0,2 s sehingga MCCB feeder hilir memutus gangguan cabang terlebih dahulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>LSI = Long-time, Short-time, Instantaneous; Withdrawable = tipe draw-out ber-cradle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit pilihan pemutus: (1) pastikan I_cu dan I_cs &ge; 35 kA pada seluruh perangkat utama MDP, (2) periksa t_sd incomer jauh di bawah batas I_cw = 1 s, (3) verifikasi kesesuaian kapasitas MCCB dengan KHA kabel feeder masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gangguan hubung singkat 18 kA terjadi pada feeder SDP lantai 3; MCCB 250 A memutus dalam waktu &lt; 25 ms sementara ACB 1600 A menahan selama 200 ms tanpa trip sehingga 3 lantai lain dan chiller tetap menyala normal. Latihan: Tentukan ukuran MCCB dan kebutuhan I_cs untuk feeder pompa kebakaran darurat (fire pump) pada MDP yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas setelan proteksi khusus motor pompa kebakaran menurut standar terpisah NFPA 20.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10, 11, dan 12 secara terpadu pada data kasus Subbab 20.A. Sumber: IEC 61439-2:2020; IEC 60947-2:2024; DIN 43671; IEC 60865-1:2011.</p>
  <h4>Kesalahan umum</h4><p>Memilih MCCB feeder 250 A berkapasitas 25 kA langsung di busbar MDP 35 kA tanpa bukti uji cascading pabrikan.</p>
  </details>
  <details>
  <summary><h3>C. Sizing Busbar Cu Utama, Uji Dinamik IEC 60865-1, dan Jarak Aman</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi ukuran fisik busbar utama terhadap arus kontinu, hubung singkat, dan jarak isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran batang busbar E-Cu 1600 A terkoreksi suhu, memeriksa kepadatan arus, tegangan lentur singkat, serta clearance/creepage.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan awal E-Cu untuk 1600 A pada suhu internal panel 45 &deg;C: kandidat 2&times;(80&times;10) mm paralel per fasa (A = 1600 mm&sup2;, kepadatan arus nominal J = 1,0 A/mm&sup2;).</li>
    <li>Pemasangan vertikal edge-to-edge dengan celah udara 10 mm antar-batang paralel untuk konveksi maksimal dan penurunan efek kedekatan.</li>
    <li>Ukuran busbar netral (N) penuh 2&times;(80&times;10) mm (antisipasi beban harmonik lampu LED/komputer kantor) dan busbar PE 1&times;(50&times;5) mm atau sesuai perhitungan termal.</li>
    <li>Pemeriksaan jarak bebas udara (clearance) &ge; 8,0 mm (untuk U_imp = 8 kV, praktik desain dijaga &ge; 15 mm–25 mm) dan creepage &ge; 12,5 mm (U_i = 800 V, derajat polusi 3).</li>
    <li>Verifikasi gaya hubung singkat i_p &approx; 73,4 kA (a_m = 0,15 m, F_m &approx; 6226 N/m) dan pemilihan spasi isolator penyangga tiap 0,4–0,5 m.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_total = 1600 mm&sup2; per fasa (2 batang 80&times;10 mm); F_m = gaya puncak per meter (N/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi terpadu: (1) pastikan kepadatan arus 1,0 A/mm&sup2; berada di bawah batas atas acuan panel tertutup (1,2–1,8 A/mm&sup2;) sehingga memiliki margin termal yang sangat aman, (2) hitung gaya puncak F_m = 2&times;10&minus;&sup7; &middot; 0,866 &middot; (73.400)&sup2; / 0,15 &approx; 6226 N/m, (3) pastikan jarak isolator 0,45 m menghasilkan gaya tumpuan &approx; 3082 N (di bawah kuat kantilever isolator 6–8 kN), (4) cek kenaikan suhu adiabatik hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada I_k'' = 35 kA selama t_fault = 0,5 s (A = 1,6&times;10&minus;&sup3; m&sup2;), kenaikan suhu adiabatik &Delta;T_sc = [2,16&times;10&minus;&sup8; &times; (35.000)&sup2; &times; 0,5] / [(1,6&times;10&minus;&sup3;)&sup2; &times; 8900 &times; 385] &approx; 1,5 &deg;C — sangat aman secara termal terhadap gangguan singkat. Latihan: Evaluasi ulang jarak isolator jika arus hubung singkat naik dari 35 kA menjadi 50 kA.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi FEA elektromagnetik tiga dimensi untuk ujung belokan busbar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung seluruh rumus dari Bab 5, 6, 7, 8, dan 9. Sumber: IEC 61439-2:2020; IEC 60947-2:2024; DIN 43671; IEC 60865-1:2011.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan spacer antar-dua batang 80&times;10 mm sejajar dalam satu fasa pada bentang sepanjang 2 meter.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan Form 3b, IP42/IK08, Pewarnaan Fasa PUIL 2020, dan Termal</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan spesifikasi konstruksi fisik, pelindung lingkungan, identifikasi warna, dan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum keputusan kelas pemisahan internal, kode IP/IK, kode warna konduktor, serta strategi pendinginan ruang MDP 1600 A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Form pemisahan internal: Form 3b (busbar dipisahkan dari unit fungsional, tiap unit terpisah satu sama lain, terminal dipisahkan dari busbar) dengan perlindungan internal IPXXB.</li>
    <li>Derajat proteksi luar: IP42 (terlindung benda padat &ge; 1,0 mm dan tetesan air miring 15&deg;) untuk ruang listrik indoor bersih, serta ketahanan benturan IK08.</li>
    <li>Pewarnaan fasa sesuai PUIL 2020 (SNI IEC 0225-5-52:2020): cokelat (L1/R), hitam (L2/S), abu-abu (L3/T), biru (N), dan hijau-kuning (PE) dilengkapi legenda tertulis.</li>
    <li>Integrasi proteksi surja SPD Tipe 1+2 di kolom incoming, CT metering 1600/5 A kelas 0,5 + shorting block, dan heater anti-kondensasi 100 W/kolom berhigrostat.</li>
    <li>Verifikasi kenaikan suhu wajib mengacu bukti uji desain/derivasi OM (karena arus 1600 A pada batas atas kalkulasi analitis dengan partisi Form 3b).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Form 3b = standar pemisahan internal menengah-tinggi untuk LVMDP gedung komersial; IP42/IK08 = proteksi standar ruang panel indoor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur finalisasi spesifikasi: (1) pastikan partisi Form 3b diselaraskan dengan disipasi panas ACB dan MCCB, (2) periksa laju ventilasi udara bila memakai fan-filter (jaga IP efektif sesuai lokasi), (3) verifikasi seluruh legenda warna tercantum di pintu dalam dan SLD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setiap kubikel diberi pelat baja 2,0 mm rangka dan 1,5 mm pintu, finishing RAL 7035, serta label peringatan 'AWAS TEGANGAN 400 V — RISIKO BUSUR API — SUMBER GANDA PLN &amp; GENSET'. Latihan: Jelaskan perubahan spesifikasi IP, IK, dan pendinginan bila MDP yang sama harus dipindahkan ke lokasi semi-outdoor dekat area parkir.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rancangan perangkat keras otomasi atau pemrograman kontrol gedung berbasis PLC.</p>
  <h4>Keterkaitan</h4><p>Menyatukan standar Bab 4, 13, 14, 15, 16, 17, dan 18 pada satu dokumen spesifikasi utuh. Sumber: IEC 61439-2:2020; IEC 60947-2:2024; DIN 43671; IEC 60865-1:2011.</p>
  <h4>Kesalahan umum</h4><p>Menentukan IP65 rapat untuk MDP 1600 A di ruang ber-AC tanpa AC panel tertutup sehingga suhu dalam melonjak melampaui batas terminal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mutu Gambar Produksi Sebelum Fabrikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan tinjauan rekayasa akhir untuk mencegah kesalahan mahal saat pemotongan pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit satu set gambar konstruksi MDP/SDP (SLD, layout mekanis, detail busbar, daftar material) sebelum memberi persetujuan fabrikasi (IFA/IFC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan konsistensi 1-ke-1 antara SLD, jadwal beban, bill of materials (BOM), dan label nameplate.</li>
    <li>Audit kecukupan dimensi ruang tekuk kabel, tinggi ergonomi tuas breaker, dan posisi gland plate.</li>
    <li>Verifikasi seluruh penampang busbar, orientasi vertikal, jarak span isolator, nilai torsi, dan warna selongsong PUIL 2020.</li>
    <li>Audit pemenuhan batas cakupan (bebas komponen PLC tak terkait) serta kelengkapan interlock mekanis/elektrik.</li>
    <li>Persetujuan tertulis Issued For Construction (IFC) lengkap dengan tanda tangan perancang dan daftar periksa rencana FAT.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IFA = Issued For Approval; IFC = Issued For Construction; BOM = Bill of Materials.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit akhir 5-gerbang: (1) validasi kelistrikan (arus, I_cu/I_cs, selektivitas), (2) validasi busbar (ukuran, paralel, IEC 60865-1, clearance/creepage), (3) validasi mekanis (Form, IP/IK, ruang kabel, grounding), (4) validasi termal &amp; K3 (rugi panas, IPXXB, label arc flash), (5) validasi dokumentasi (as-built siap, checklist FAT/SAT terlampir).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahap IFA, auditor menemukan bahwa gambar mekanis meletakkan kabel kontrol di samping busbar tanpa sekat duct dan warna fasa pada legenda masih menulis merah-kuning-hitam; status ditahan hingga diperbaiki ke standar PUIL 2020 sebelum naik cetak IFC. Latihan: Susun tabel tanda tangan persetujuan gambar 4 kolom (Butir Audit, Standar Acuan, Status Lulus/Perbaiki, Catatan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen penjadwalan proyek (Gantt chart) maupun penganggaran tenaga kerja bengkel.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan rancangan studi kasus Bab 20 dan menjadi gerbang mutu praktis menuju fabrikasi dan pengujian Bab 19. Sumber: IEC 61439-2:2020; IEC 60947-2:2024; DIN 43671; IEC 60865-1:2011.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui gambar IFC secara terburu-buru tanpa memeriksa kecocokan antara lebar kabinet di gambar arsitek dengan dimensi aktual ACB withdrawable.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Acuan Primer</h2></summary>
<p>Seluruh spesifikasi, persamaan, batas toleransi, dan prosedur desain pada Blueprint Buku 14 ini mengacu pada standar internasional, standar nasional Indonesia, serta referensi teknis primer berikut:</p>
<ol>
  <li><strong>IEC 61439-1:2020 (Edition 3.0)</strong> — <em>Low-voltage switchgear and controlgear assemblies — Part 1: General rules</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 61439-2:2020 (Edition 3.0)</strong> — <em>Low-voltage switchgear and controlgear assemblies — Part 2: Power switchgear and controlgear assemblies</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 60947-2:2024</strong> — <em>Low-voltage switchgear and controlgear — Part 2: Circuit-breakers</em>. International Electrotechnical Commission.</li>
  <li><strong>PUIL 2020 — SNI 0225:2020 &amp; SNI IEC 0225-5-52:2020</strong> — <em>Persyaratan Umum Instalasi Listrik 2020</em> (khususnya Bagian 5-52 Klausul 5210 tentang identifikasi konduktor dengan warna). Badan Standardisasi Nasional (BSN).</li>
  <li><strong>IEC 60445:2017</strong> — <em>Basic and safety principles for man-machine interface, marking and identification — Identification of equipment terminals, conductor terminations and conductors</em>. International Electrotechnical Commission.</li>
  <li><strong>DIN 43671</strong> — <em>Busbars of copper; design for continuous current</em> &amp; <strong>DIN 43670</strong> — <em>Busbars of aluminium; design for continuous current</em>. Deutsches Institut f&uuml;r Normung (dirujuk pula dalam dokumentasi teknis Rittal Ri4Power / E-Cu F30).</li>
  <li><strong>IEC 60865-1:2011 (Edition 3.0)</strong> — <em>Short-circuit currents — Calculation of effects — Part 1: Definitions and calculation methods</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 60909-0</strong> — <em>Short-circuit currents in three-phase a.c. systems — Part 0: Calculation of currents</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 60529:1989+AMD1:1999+AMD2:2013 CSV</strong> — <em>Degrees of protection provided by enclosures (IP Code)</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 62262:2002+AMD1:2021 CSV</strong> — <em>Degrees of protection provided by enclosures for electrical equipment against external mechanical impacts (IK code)</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC TS 61641:2026</strong> — <em>Enclosed low-voltage switchgear and controlgear assemblies — Guide for testing under conditions of arcing due to internal fault</em> (menggantikan IEC TR 61641:2014 dan IEC TS 63107:2020). International Electrotechnical Commission.</li>
  <li><strong>IEC 61643-11</strong> — <em>Low-voltage surge protective devices — Part 11: Surge protective devices connected to low-voltage power systems — Requirements and test methods</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 60890</strong> — <em>A method of temperature-rise verification of low-voltage switchgear and controlgear assemblies by calculation</em>. International Electrotechnical Commission.</li>
  <li><strong>IEC 60664-1</strong> — <em>Insulation coordination for equipment within low-voltage systems — Part 1: Principles, requirements and tests</em>. International Electrotechnical Commission.</li>
  <li><strong>Schneider Electric</strong> — <em>Electrical Installation Guide</em> &amp; panduan teknis clearance/creepage serta selektivitas kategori A/B IEC 60947-2.</li>
</ol>
</details>
