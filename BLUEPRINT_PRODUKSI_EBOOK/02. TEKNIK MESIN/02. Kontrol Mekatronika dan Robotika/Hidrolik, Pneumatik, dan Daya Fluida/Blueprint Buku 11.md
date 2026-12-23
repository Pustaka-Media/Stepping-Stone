<h1>Dari Sakelar ke Silinder: Elektro-Pneumatik dan Otomasi Dasar</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Hidrolik, Pneumatik, dan Daya Fluida | Blueprint Buku 11 | Cakupan 20 bab, 102 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Integrasi kelistrikan ke pneumatik: solenoid valve (AC/DC), limit switch dan proximity sensor (reed, induktif, kapasitif) untuk deteksi posisi; relay ladder dasar; wiring diagram dan interlock; electro-pneumatic sequence — A+ B+ A− B− dengan sensor; interface ke PLC dan sinyal I/O (pemrograman PLC lengkap milik rumpun PLC, SCADA, dan Otomasi Pabrik); safety interlock (two-hand, guard/door interlock) tingkat pengantar; diagnosis rangkaian elektro-pneumatik. TIDAK membahas pemrograman PLC mendalam (milik rumpun PLC, SCADA, dan Otomasi Pabrik), tidak membahas keselamatan fungsional mesin (SIL/PL, ISO 13849-1:2023) (milik Buku 22), dan tidak membahas robotika dan end-effector (milik rumpun Robotika dan Sistem Robot Cerdas).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Prede, G., &amp; Scholz, D. (2002). <em>Electropneumatics: Basic Level (TP 201)</em>. Esslingen: Festo Didactic.</li>
<li>Esposito, A. (2014). <em>Fluid Power with Applications</em> (Ed. 7). Harlow: Pearson Education.</li>
<li>Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (Ed. 3). Oxford: Butterworth-Heinemann.</li>
<li>ISO 1219-1:2012. <em>Fluid power systems and components — Graphical symbols and circuit diagrams — Part 1: Graphical symbols</em>. Geneva: ISO.</li>
<li>ISO 1219-2:2012. <em>Fluid power systems and components — Graphical symbols and circuit diagrams — Part 2: Circuit diagrams</em>. Geneva: ISO.</li>
<li>IEC 60204-1:2016. <em>Safety of machinery — Electrical equipment of machines — Part 1: General requirements</em>. Geneva: IEC.</li>
<li>IEC 60947-5-2:2019. <em>Low-voltage switchgear and controlgear — Part 5-2: Control circuit devices and switching elements — Proximity switches</em>. Geneva: IEC.</li>
<li>ISO 13851:2019. <em>Safety of machinery — Two-hand control devices — Principles for design and selection</em>. Geneva: ISO.</li>
</ul>

<h2>Daftar Bab Buku 11</h2>

<details>
<summary><h2>Bab 1: Arsitektur dan Keunggulan Sistem Elektro-Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pemisahan jalur sinyal listrik dan jalur daya udara terkompresi dalam sistem otomasi mesin modern.</p>
  <details>
  <summary><h3>1.1 Pembagian Domain Sinyal Listrik dan Daya Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi peran sinyal 24 VDC sebagai pemroses logika dan udara terkompresi sebagai penggerak beban mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran sinyal 24 VDC sebagai pemroses logika dan udara terkompresi sebagai penggerak beban mekanis.</p>
  <h4>Poin bahasan</h4><p>Elektro-pneumatik menggabungkan kemudahan perutean kabel listrik dengan kekuatan gerak linier cepat silinder udara. Sinyal kendali mengalir lewat kabel kecil tanpa rugi tekanan atau tunda panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Konverter sinyal listrik ke pneumatik dilakukan oleh solenoid valve, sedangkan kebalikannya oleh pressure switch (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapisan arsitektur: Sensor/Sakelar → Logika Relay/PLC → Koil Solenoid → Katup 5/2 → Silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini pengepakan 10 m, mengganti selang pilot sepanjang 10 m dengan kabel 24 VDC memangkas waktu tunda respons dari sekitar 60 ms menjadi di bawah 15 ms. Latihan: sebutkan dua kelemahan pemrosesan sinyal pneumatik murni pada jarak jauh.</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur integrasi dasar; perancangan sistem hidrolik proporsional berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fondasi katup murni Buku 10 dengan kendali listrik.</p>
  <h4>Kesalahan umum</h4><p>Mencampur jalur suplai daya udara bertekanan dengan kotak terminal listrik berisiko kondensasi.</p>
  </details>
  <details>
  <summary><h3>1.2 Standar Tegangan Kendali Industri 24 VDC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan alasan pemilihan tegangan searah 24 VDC ekstra rendah untuk keselamatan operator dan keandalan koil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan pemilihan tegangan searah 24 VDC ekstra rendah untuk keselamatan operator dan keandalan koil.</p>
  <h4>Poin bahasan</h4><p>Standar mesin otomasi memilih 24 VDC dibandingkan 220 VAC untuk meminimalkan bahaya kejut listrik pada teknisi saat melakukan inspeksi panel. Tegangan ini juga kompatibel langsung dengan sensor proximity dan kartu I/O PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Extra-Low Voltage (ELV) searah di bawah 60 VDC mengurangi risiko sengatan fatal dalam kondisi kerja kering (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_koil = V · I; arus tipikal solenoid 24 VDC berdaya 2,5 W adalah 0,104 A.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah panel dengan 12 solenoid 24 VDC masing-masing 3 W membutuhkan daya puncak sekitar 36 W atau 1,5 A (dipilih PSU 24 VDC 5 A untuk margin). Latihan: hitung arus total bila 8 solenoid 4,8 W aktif bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada standar catu daya panel kendali; instalasi daya motor 3 fasa tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar tegangan untuk seluruh diagram tangga relay di Bab 6 hingga Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor cadangan arus catu daya saat beberapa solenoid dan sensor menyala serentak.</p>
  </details>
  <details>
  <summary><h3>1.3 Struktur Diagram Sirkuit Ganda: Pneumatik dan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca keterkaitan penandaan kode koil solenoid pada diagram listrik dengan katup pengarah di diagram pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca keterkaitan penandaan kode koil solenoid pada diagram listrik dengan katup pengarah di diagram pneumatik.</p>
  <h4>Poin bahasan</h4><p>Dokumentasi elektro-pneumatik terdiri atas dua gambar terpisah yang saling dirujuk silang lewat kode identifikasi yang sama. Misalnya kumparan -1M1 pada diagram listrik menggerakkan pilot katup 1V1 di skema udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan silang (cross-reference) memastikan satu label komponen mewakili elemen yang sama di kedua domain (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kode ISO/IEC: S = sakelar/sensor, K = relay/kontaktor, M/Y = koil solenoid, A = aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Label 1M1 di kolom 3 diagram listrik mengindikasikan solenoid sisi kiri katup 5/2 grup silinder pertama. Latihan: tentukan fungsi kode 2S2 dan 2M2 pada sistem dua silinder.</p>
  <h4>Batas Cakupan</h4><p>Mengulas pembacaan gambar standar; pemrograman ladder PLC mendalam dibahas di rumpun PLC.</p>
  <h4>Keterkaitan</h4><p>Standar wajib untuk seluruh rangkaian aplikasi Bab 10 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memberi nama berbeda pada koil listrik dan katup pneumatiknya sehingga pelacakan gangguan sulit.</p>
  </details>
  <details>
  <summary><h3>1.4 Catu Daya Switch-Mode (SMPS) dan Proteksi Sekering</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih ukuran catu daya 24 VDC dan pemutus arus untuk mencegah kerusakan akibat hubung singkat sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran catu daya 24 VDC dan pemutus arus untuk mencegah kerusakan akibat hubung singkat sensor.</p>
  <h4>Poin bahasan</h4><p>Catu daya SMPS modern menawarkan regulasi tegangan stabil terhadap lonjakan tegangan jaringan. Pemasangan MCB kurva B/C atau sekering kaca membatasi arus apabila kabel sensor terjepit rangka mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban proteksi I_fuse ditetapkan sekitar 125%–150% dari arus beban kontinu maksimum cabang (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_PSU &gt;= 1,3 · sum(I_beban_maks).</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkaian dengan beban total 3,2 A memerlukan SMPS minimal 4,2 A sehingga dipilih unit standar 5 A (120 W). Latihan: hitung kapasitas minimum PSU jika beban total 6,5 A.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan dasar proteksi panel; perhitungan arus hubung singkat jaringan gedung di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjamin stabilitas pembacaan sensor proximity pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan seluruh sensor dan solenoid ke satu sekering besar tanpa pemisahan jalur.</p>
  </details>
  <details>
  <summary><h3>1.5 Perbedaan Kontrol Langsung vs Kontrol Relay</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kapan sakelar manual boleh memicu koil solenoid langsung dan kapan wajib melewati relay bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sakelar manual boleh memicu koil solenoid langsung dan kapan wajib melewati relay bantu.</p>
  <h4>Poin bahasan</h4><p>Sakelar tombol berdaya kontak cukup mampu mengaktifkan satu solenoid kecil langsung. Namun jika satu sinyal harus memicu banyak koil, melakukan fungsi latching, atau mengisolasi tegangan berbeda, relay wajib dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol tak langsung memakai relay (K) untuk mengalihkan arus beban koil dan menjalankan logika elektrik (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan beban kontak: I_solenoid &lt;= 0,7 · I_rating_sakelar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor reed switch dengan rating 100 mA tidak boleh memutus langsung solenoid 24 VDC 250 mA sehingga harus menggerakkan relay bantu 20 mA terlebih dahulu. Latihan: sebutkan dua alasan lain memakai relay antara sensor dan solenoid.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan elektro-pneumatik dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pembahasan relay ladder pada Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membebani kontak reed switch mini langsung dengan arus inrush solenoid AC besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Katup Solenoid AC dan DC serta Karakteristik Kumparan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara kerja solenoid penggerak katup, perbedaan listrik AC vs DC, serta proteksi lonjakan induktif.</p>
  <details>
  <summary><h3>2.1 Prinsip Elektromagnetik dan Tipe Direct vs Pilot-Operated</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan katup solenoid kerja langsung untuk aliran kecil dan tipe pilot untuk laju aliran besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan katup solenoid kerja langsung untuk aliran kecil dan tipe pilot untuk laju aliran besar.</p>
  <h4>Poin bahasan</h4><p>Solenoid direct-acting menarik inti besi (plunger) membuka saluran utama secara langsung sehingga butuh kumparan besar. Tipe pilot-operated memakai solenoid mikro untuk membuka lubang pilot kecil agar tekanan udara sendiri menggeser spool utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kerja minimum dibutuhkan oleh katup pilot-operated agar gaya fluida mampu memindahkan spool (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_solenoid_pilot sekitar 1–3 W, jauh lebih kecil dari direct-acting 8–15 W.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup 5/2 pilot-operated berdaya 2 W mampu mengendalikan silinder bore 100 mm dengan tekanan suplai 6 bar. Latihan: kapan solenoid direct-acting lebih unggul dibanding pilot-operated?</p>
  <h4>Batas Cakupan</h4><p>Membahas konstruksi solenoid pneumatik; tidak mencakup katup proporsional arus kontinu.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konsumsi daya kecil pada sistem 24 VDC Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup pilot-operated internal pada jalur vakum yang tidak memiliki tekanan dorong pilot.</p>
  </details>
  <details>
  <summary><h3>2.2 Perbandingan Karakteristik Solenoid AC vs DC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis arus inrush, kebisingan dengung, dan ketahanan macet antara koil AC dan koil DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis arus inrush, kebisingan dengung, dan ketahanan macet antara koil AC dan koil DC.</p>
  <h4>Poin bahasan</h4><p>Koil AC memiliki arus start (inrush) 4–6 kali arus tahan karena induktansi rendah saat inti terbuka; jika inti macet, koil AC cepat terbakar. Koil DC menarik arus tetap tanpa dengung dan lebih tahan terhadap gangguan gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada koil DC arus dibatasi murni oleh resistansi kawat R, sedangkan pada AC oleh impedansi Z = sqrt(R^2 + X_L^2) (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_DC = V_DC / R; I_AC_hold = V_AC / Z_closed.</p>
  <h4>Contoh &amp; latihan</h4><p>Koil 24 VDC dengan resistansi 240 Ohm selalu menarik arus 0,1 A baik saat inti terbuka maupun tertutup. Latihan: jelaskan mengapa koil AC yang plunger-nya tertahan kotoran akan cepat panas dan hangus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi pneumatik industri; tidak membahas perancangan lilitan transformator.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan pemilihan catu daya Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasang tegangan 24 VDC ke koil 24 VAC yang memiliki resistansi DC rendah sehingga langsung terbakar.</p>
  </details>
  <details>
  <summary><h3>2.3 Lonjakan Tegangan Balik (Inductive Kickback) dan Dioda Flyback</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah kerusakan kontak relay dan transistor PLC akibat tegangan induktif saat solenoid dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan kontak relay dan transistor PLC akibat tegangan induktif saat solenoid dimatikan.</p>
  <h4>Poin bahasan</h4><p>Saat arus pada kumparan DC diputus mendadak, energi magnet yang tersimpan menghasilkan tegangan balik tinggi berlawanan polaritas. Lonjakan ini memicu percikan di kontak relay dan dapat merusak output solid-state PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan induksi balik e = -L · (di/dt) bisa mencapai ratusan volt selama beberapa milidetik (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemasangan dioda flyback paralel terbalik (katoda ke +, anoda ke -) memangkas lonjakan ke sekitar 0,7 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Solenoid 24 VDC yang diputus tanpa peredam mampu memicu lonjakan di atas 150 V sehingga merusak transistor keluaran 30 V PLC. Latihan: mengapa dioda biasa tidak boleh dipasang pada koil solenoid AC?</p>
  <h4>Batas Cakupan</h4><p>Membahas proteksi dasar koil DC dan varistor/RC snubber untuk AC.</p>
  <h4>Keterkaitan</h4><p>Melindungi modul output PLC pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda flyback terbalik polaritas sehingga langsung mengalami hubung singkat saat solenoid hidup.</p>
  </details>
  <details>
  <summary><h3>2.4 Peredam RC Snubber dan Varistor (MOV) pada Koil AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih rangkaian penekan surja yang sesuai untuk solenoid tegangan bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rangkaian penekan surja yang sesuai untuk solenoid tegangan bolak-balik.</p>
  <h4>Poin bahasan</h4><p>Karena polaritas arus AC terus berganti, peredaman surja memakai rangkaian seri resistor-kapasitor (RC snubber) atau Metal Oxide Varistor (MOV). Komponen ini menyerap energi pulsa tanpa menghambat operasi normal.</p>
  <h4>Definisi &amp; notasi</h4><p>MOV menurunkan resistansinya secara drastis saat tegangan melampaui ambang jepit (clamping voltage) (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_clamping_MOV dipilih sekitar 1,4 hingga 1,6 kali tegangan puncak nominal AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk solenoid 230 VAC (puncak 325 V), digunakan RC snubber terintegrasi di konektor DIN 43650 guna menghilangkan gangguan EMI pada sensor sekitar. Latihan: sebutkan gejala interferensi solenoid AC tanpa snubber terhadap jalur sensor.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada proteksi konektor katup lokal; desain filter EMI panel utama di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 2.3 untuk aplikasi tegangan AC.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rating arus bocor kecil RC snubber yang kadang menahan input PLC AC tetap menyala.</p>
  </details>
  <details>
  <summary><h3>2.5 Konektor DIN 43650, Manual Override, dan Rating IP65</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan standar pemasangan konektor tahan percikan air dan fungsi tombol uji mekanis pada bodi katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan standar pemasangan konektor tahan percikan air dan fungsi tombol uji mekanis pada bodi katup.</p>
  <h4>Poin bahasan</h4><p>Konektor solenoid standar dilengkapi gasket karet untuk mencapai kelas proteksi debu dan air IP65. Indikator LED bawaan serta tombol manual override mempercepat verifikasi saat listrik panel dimatikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode IP65 menyatakan kedap debu penuh (6) dan tahan semprotan air bertekanan rendah dari segala arah (5) (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan uji cepat: periksa LED konektor → jika padam cek tegangan listrik; jika nyala tetapi tak gerak tekan manual override.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila LED pada konektor 1M1 menyala terang tetapi silinder diam, tekan manual override; jika silinder bergerak maka koil putus atau inti macet. Latihan: jelaskan risiko meninggalkan tombol manual override tipe kunci dalam posisi aktif.</p>
  <h4>Batas Cakupan</h4><p>Standar konektor mekanis dan elektrikal katup industri.</p>
  <h4>Keterkaitan</h4><p>Mendukung troubleshooting terstruktur di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang konektor tanpa gasket karet di area pencucian mesin berkelembapan tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sakelar Mekanis dan Limit Switch Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sensor kontak mekanis seperti tombol tekan, selektor, dan limit switch untuk deteksi posisi benda.</p>
  <details>
  <summary><h3>3.1 Kontak Normally Open (NO), Normally Closed (NC), dan Changeover</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih konfigurasi kontak yang tepat untuk fungsi start, stop aman (fail-safe), dan pembalikan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi kontak yang tepat untuk fungsi start, stop aman (fail-safe), dan pembalikan sinyal.</p>
  <h4>Poin bahasan</h4><p>Tombol Start menggunakan kontak NO agar rangkaian baru hidup saat ditekan, sedangkan tombol Stop selalu memakai kontak NC. Jika kabel Stop putus, aliran terputus sehingga mesin berhenti aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip fail-safe mengharuskan putusnya kabel penghenti menghasilkan status berhenti (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Start = NO (tekan → tutup); Stop = NC (tekan atau kabel putus → buka).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangkaian pengunci relay, kontak NC untuk Stop ditempatkan seri paling atas sebelum cabang Start dan kontak pengunci. Latihan: jelaskan bahaya memakai kontak NO untuk tombol berhenti darurat.</p>
  <h4>Batas Cakupan</h4><p>Membahas logika kontak elektromekanis; sistem E-stop kategori keselamatan tinggi ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok bangunan diagram tangga pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontak NO pada fungsi tombol Stop sehingga mesin tidak bisa dihentikan saat kabel terlepas.</p>
  </details>
  <details>
  <summary><h3>3.2 Limit Switch Mekanis dan Mekanisme Snap-Action</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami keunggulan perpindahan kontak cepat (snap-action) guna mengurangi busur listrik dan getaran kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan perpindahan kontak cepat (snap-action) guna mengurangi busur listrik dan getaran kontak.</p>
  <h4>Poin bahasan</h4><p>Limit switch bertuas rol mendeteksi posisi fisik batang silinder atau benda kerja. Mekanisme pegas snap-action memindahkan kontak dalam hitungan milidetik terlepas dari seberapa lambat benda kerja mendorong tuas.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan jarak antara titik buka dan titik reset disebut differential travel atau histeresis mekanis (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Histeresis = s_operate - s_release.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika limit switch aktif saat tuas terdorong 3,5 mm dan baru kembali lepas pada 2,2 mm, histeresis mekanisnya 1,3 mm sehingga aman dari getaran mikro. Latihan: mengapa gerak lambat pada kontak slow-action mempercepat keausan?</p>
  <h4>Batas Cakupan</h4><p>Sensor kontak posisi mekanis; sensor non-kontak dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Mencegah pemantulan sinyal pada rangkaian berurutan.</p>
  <h4>Kesalahan umum</h4><p>Menabrakkan ujung cam lurus tegak lurus ke rol limit switch tanpa sudut miring pemandu.</p>
  </details>
  <details>
  <summary><h3>3.3 Fenomena Contact Bounce dan Mitigasinya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali pantulan mikroskopis pelat kontak mekanis yang memicu hitungan ganda pada counter atau logika cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pantulan mikroskopis pelat kontak mekanis yang memicu hitungan ganda pada counter atau logika cepat.</p>
  <h4>Poin bahasan</h4><p>Saat dua pelat logam beradu, sifat elastisnya menyebabkan kontak membuka dan menutup berulang kali selama 2–10 ms sebelum benar-benar stabil. Ini tidak terasa pada solenoid lambat tetapi mengganggu rangkaian counter cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pantul (bounce time) berkisar 1 ms hingga 15 ms tergantung massa pegas dan konstruksi kontak (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Debounce: berikan tunda pembacaan t_db sekitar 15–30 ms atau gunakan filter input digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah limit switch yang memicu counter berkecepatan tinggi dapat tercatat sebagai 3 hingga 4 pulsa untuk satu kali sentuhan fisik. Latihan: sebutkan alternatif sensor yang bebas contact bounce mekanis.</p>
  <h4>Batas Cakupan</h4><p>Analisis gejala dasar; perancangan filter RC perangkat keras tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan keandalan pembacaan sensor pada Bab 4 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai limit switch mekanis murah untuk menghitung botol pada konveyor berkecepatan 10 unit per detik.</p>
  </details>
  <details>
  <summary><h3>3.4 Sakelar Selektor, Push Button Indikator, dan Penataan Panel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang antarmuka tombol yang jelas dan ergonomi warna sesuai kebiasaan keselamatan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang antarmuka tombol yang jelas dan ergonomi warna sesuai kebiasaan keselamatan industri.</p>
  <h4>Poin bahasan</h4><p>Warna tombol membantu operator mengambil tindakan cepat tanpa membaca teks panjang: hijau untuk Start, merah untuk Stop/Reset bahaya, dan kuning/kuning-merah untuk fungsi darurat. Lampu indikator LED memberi umpan balik status instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi warna indikator IEC 60204-1 menetapkan merah untuk darurat/stop, hijau untuk kondisi normal/jalan (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar tata letak panel: indikator di atas, selektor/mode di tengah, tombol operasi/E-stop mudah dijangkau.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press menempatkan tombol Stop merah menonjol dan dua tombol Start hijau di kiri-kanan bawah luar zona jepit. Latihan: pilih warna indikator untuk peringatan filter udara tersumbat.</p>
  <h4>Batas Cakupan</h4><p>Tata letak panel operator dasar; kajian ergonomi ruang kendali ada di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke interlock dua tangan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tombol merah untuk memulai siklus kerja dan hijau untuk mematikan mesin.</p>
  </details>
  <details>
  <summary><h3>3.5 Beban Kontak Induktif vs Resistif (Rating DC-13 / AC-15)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sakelar berdasarkan kemampuan memutus beban induktif solenoid tanpa kontak lengket terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sakelar berdasarkan kemampuan memutus beban induktif solenoid tanpa kontak lengket terbakar.</p>
  <h4>Poin bahasan</h4><p>Rating arus sakelar pada beban resistif (lampu pijar) jauh lebih tinggi dibandingkan kemampuan memutus beban induktif (kumparan relay/solenoid). Busur api saat pemutusan DC lebih sulit padam karena arus tidak pernah melewati titik nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori utilisasi IEC 60947-5-1 memisahkan AC-15 untuk beban elektromagnetik AC dan DC-13 untuk beban DC (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Derating praktis beban induktif DC tanpa flyback: I_DC13 sering hanya 20%–35% dari I_resistif.</p>
  <h4>Contoh &amp; latihan</h4><p>Limit switch dengan rating 10 A resistif mungkin hanya mampu memutus 1,5 A induktif pada 24 VDC kategori DC-13. Latihan: mengapa penambahan dioda flyback memperpanjang umur kontak sakelar DC?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan rating kontak dasar panel 24 VDC.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pembahasan surja di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membaca angka arus terbesar di badan sakelar (resistif) untuk mengendalikan kontaktor induktif besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sensor Proximity: Reed, Induktif, dan Kapasitif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip fisika, jarak deteksi, serta batasan aplikasi sensor non-kontak untuk otomasi elektro-pneumatik.</p>
  <details>
  <summary><h3>4.1 Sensor Reed Switch untuk Deteksi Magnet Silinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi batas aplikasi, polaritas LED, dan proteksi beban untuk sensor magnet mekanis dua kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas aplikasi, polaritas LED, dan proteksi beban untuk sensor magnet mekanis dua kawat.</p>
  <h4>Poin bahasan</h4><p>Sensor reed dua kawat paling ekonomis dan langsung terpasang pada slot barel silinder magnet. Namun komponennya mengandung bilah kaca halus yang peka terhadap getaran kuat dan tidak tahan lonjakan arus tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan internal sensor reed ber-LED umumnya sekitar 2 V hingga 3,5 V akibat dioda indikator seri (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_beban = V_suplai - V_drop_reed.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiga sensor reed ber-LED (drop 3 V tiap unit) dipasang seri pada 24 VDC, tegangan sisa bagi koil relay turun menjadi 15 V sehingga relay gagal menarik! Latihan: hitung tegangan sisa bila dua reed ber-LED seri pada 24 VDC.</p>
  <h4>Batas Cakupan</h4><p>Membahas sensor magnet silinder; perbandingan dengan solid-state Hall diuraikan di subbab berikut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan magnet piston Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Merangkai seri beberapa sensor reed ber-LED tanpa memeriksa batas tegangan kerja minimum relay.</p>
  </details>
  <details>
  <summary><h3>4.2 Sensor Proximity Induktif untuk Target Logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung jarak deteksi efektif berdasarkan jenis logam target (baja lunak vs aluminium/kuningan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak deteksi efektif berdasarkan jenis logam target (baja lunak vs aluminium/kuningan).</p>
  <h4>Poin bahasan</h4><p>Sensor induktif membangkitkan medan elektromagnetik berfrekuensi tinggi di ujung kepalanya. Ketika logam masuk ke zona tersebut, arus eddy terbentuk dan menyerap energi osilator sehingga output berubah status.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak deteksi nominal S_n diukur pada baja lunak standar; logam non-feromagnetik memiliki faktor koreksi reduksi k_m (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>S_eff = S_n · k_m (baja = 1,0; stainless = 0,7–0,85; kuningan = 0,4; aluminium = 0,35–0,45).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor induktif S_n = 8 mm hanya mampu mendeteksi pelat aluminium pada jarak efektif sekitar 8 x 0,4 = 3,2 mm (batas aman 2,5 mm). Latihan: hitung S_eff untuk target baja tahan karat bila S_n = 5 mm dan k_m = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sensor standar 3-kawat industri; sensor analog pengukur jarak linier di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai untuk mendeteksi braket logam atau palet konveyor.</p>
  <h4>Kesalahan umum</h4><p>Menyetel jarak target aluminium tepat pada angka katalog baja S_n sehingga deteksi gagal.</p>
  </details>
  <details>
  <summary><h3>4.3 Sensor Proximity Kapasitif untuk Logam dan Non-Logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan sensor kapasitif untuk mendeteksi plastik, kaca, serbuk, atau tinggi permukaan cairan melalui dinding tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sensor kapasitif untuk mendeteksi plastik, kaca, serbuk, atau tinggi permukaan cairan melalui dinding tipis.</p>
  <h4>Poin bahasan</h4><p>Sensor kapasitif membaca perubahan konstanta dielektrik di sekitar pelat elektrodenya. Material dengan konstanta dielektrik tinggi seperti air mudah dideteksi, sedangkan plastik tipis atau debu kering membutuhkan jarak lebih dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta dielektrik relatif epsilon_r menentukan faktor koreksi jarak sensor kapasitif (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_r tinggi (air ~ 80) memberi jarak penuh; epsilon_r rendah (PE ~ 2,3) butuh jarak sangat dekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor kapasitif dapat membaca level air di dalam botol plastik transparan karena air (epsilon_r 80) mengubah kapasitansi jauh lebih kuat dibanding dinding plastik (epsilon_r 2,3). Latihan: sebutkan satu gangguan lingkungan yang memicu false trigger sensor kapasitif.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan aplikasi dasar; kalibrasi instrumen proses kimia kompleks tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi pilihan alternatif bila target non-logam tidak terdeteksi sensor induktif.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor kapasitif terlalu peka sehingga tetesan embun atau uap debu terus menyalakan sinyal.</p>
  </details>
  <details>
  <summary><h3>4.4 Pemasangan Flush (Shielded) vs Non-Flush (Unshielded)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan zona bebas logam di sekeliling kepala sensor agar tidak memicu aktif sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan zona bebas logam di sekeliling kepala sensor agar tidak memicu aktif sendiri.</p>
  <h4>Poin bahasan</h4><p>Sensor tipe flush memiliki cincin pelindung logam sehingga dapat ditanam rata pada pelat besi tanpa mengganggu medan depannya. Tipe non-flush menawarkan jarak deteksi lebih panjang tetapi wajib menyisakan ruang bebas logam di sekitarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor non-flush memancarkan medan magnet menyamping sehingga butuh jarak bebas samping minimal 2·d hingga 3·d (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak bebas samping non-flush = 3 · diameter kepala sensor (acuan konservatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor M12 non-flush harus menonjol keluar dari dudukan baja dan memiliki area bebas logam berjarak 36 mm di sekelilingnya. Latihan: pilih jenis pemasangan terbaik untuk sensor yang ditanam rata pada meja press baja.</p>
  <h4>Batas Cakupan</h4><p>Aturan instalasi mekanis sensor induktif dan kapasitif.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan pembacaan di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menanam sensor non-flush rata di lubang pelat besi sehingga sensor selalu berstatus ON permanen.</p>
  </details>
  <details>
  <summary><h3>4.5 Pengukuran Frekuensi Switching Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan respons sensor cukup cepat untuk menangkap objek yang melintas dengan kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan respons sensor cukup cepat untuk menangkap objek yang melintas dengan kecepatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Setiap sensor elektronik memiliki batas frekuensi sakelar maksimum f_max dalam Hz. Jika waktu tempuh objek melewati zona aktif terlalu singkat, sinyal sensor tidak sempat naik penuh sebelum objek menghilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi sinyal aktif minimal t_on harus lebih besar dari setengah periode frekuensi maksimum sensor (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_on = L_target / v_target &gt;= 1 / (2 · f_max).</p>
  <h4>Contoh &amp; latihan</h4><p>Target lebar 10 mm melaju 2 m/s hanya berada di depan sensor selama 5 ms sehingga butuh sensor dengan f_max &gt;= 100 Hz (aman pakai 500 Hz). Latihan: hitung t_on jika target 20 mm melaju 4 m/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan respons dinamis sensor digital.</p>
  <h4>Keterkaitan</h4><p>Penting untuk sinkronisasi dengan input PLC pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor kapasitif lambat (10 Hz) untuk mendeteksi gigi roda berputar cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Koneksi 2-Kawat, 3-Kawat PNP vs NPN, dan Antarmuka Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntaskan pemahaman polaritas wiring sensor modern agar bebas kesalahan sambung pada relay maupun PLC.</p>
  <details>
  <summary><h3>5.1 Kode Warna Kabel Standar Industri (IEC 60947-5-2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghafalkan dan memverifikasi fungsi kabel cokelat, biru, hitam, dan putih pada sensor 3-kawat dan 4-kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghafalkan dan memverifikasi fungsi kabel cokelat, biru, hitam, dan putih pada sensor 3-kawat dan 4-kawat.</p>
  <h4>Poin bahasan</h4><p>Hampir seluruh pabrikan sensor industri memakai kode warna standar: cokelat untuk suplai +24 VDC, biru untuk 0 VDC (GND), hitam untuk sinyal keluaran NO, dan putih untuk keluaran NC.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar IEC 60947-5-2 menyeragamkan warna kabel sensor proximity agar penggantian lintas merek bebas salah sambung (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cokelat (BN) = +24 V; Biru (BU) = 0 V; Hitam (BK) = Output NO; Putih (WH) = Output NC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor 3-kawat M8/M12, pin 1 cokelat, pin 3 biru, dan pin 4 hitam. Latihan: sebutkan warna kabel yang digunakan apabila ingin mengambil sinyal normally closed pada sensor 4-kawat.</p>
  <h4>Batas Cakupan</h4><p>Standar sensor 24 VDC industri; kabel AC 2-kawat mengikuti warna terpisah.</p>
  <h4>Keterkaitan</h4><p>Wajib dikuasai sebelum menggambar wiring Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kabel hitam selalu bermakna ground/negatif seperti pada kabel listrik rumah tangga DC.</p>
  </details>
  <details>
  <summary><h3>5.2 Prinsip Sensor PNP (Sourcing Output)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan aliran arus keluar dari kabel sinyal hitam menuju beban yang terhubung ke 0 VDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan aliran arus keluar dari kabel sinyal hitam menuju beban yang terhubung ke 0 VDC.</p>
  <h4>Poin bahasan</h4><p>Sensor PNP menyambungkan jalur suplai positif (+24 VDC) ke kabel output hitam saat aktif. Karena arus mengalir keluar dari sensor ke beban, pola ini disebut sourcing dan paling populer di Eropa serta sistem modern.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor PNP memakai transistor PNP untuk menyalurkan tegangan positif (+V) ke beban yang bermuara di 0 V (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian PNP: Beban (relay/input PLC) dihubungkan antara kabel Hitam dan 0 VDC (Biru).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika target logam terdeteksi, voltmeter antara kabel Hitam dan Biru terbaca mendekati +24 VDC. Latihan: tentukan tegangan di terminal beban jika sensor PNP dalam kondisi tidak aktif.</p>
  <h4>Batas Cakupan</h4><p>Membahas wiring PNP standar; perbandingan NPN di subbab 5.3.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan input PLC sink di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel hitam sensor PNP langsung ke +24 VDC untuk menguji sehingga transistor rusak.</p>
  </details>
  <details>
  <summary><h3>5.3 Prinsip Sensor NPN (Sinking Output)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan aliran arus masuk dari beban yang terhubung ke +24 VDC menuju kabel sinyal hitam ke 0 VDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan aliran arus masuk dari beban yang terhubung ke +24 VDC menuju kabel sinyal hitam ke 0 VDC.</p>
  <h4>Poin bahasan</h4><p>Sensor NPN menyambungkan kabel sinyal hitam ke jalur 0 VDC saat aktif. Oleh karena itu beban harus dihubungkan antara +24 VDC dan kabel hitam agar arus dapat mengalir saat transistor menyala.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor NPN menenggelamkan arus dari beban menuju referensi negatif 0 V (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkaian NPN: Beban dihubungkan antara +24 VDC (Cokelat) dan kabel Hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin buatan Jepang lama yang memakai common PLC +24 V, sensor NPN lazim dipasang; saat aktif tegangan kabel Hitam terhadap 0 V mendekati 0 V. Latihan: mengapa sensor PNP tidak bisa langsung menggantikan NPN tanpa mengubah common PLC?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan prinsip sinking vs sourcing dasar.</p>
  <h4>Keterkaitan</h4><p>Penting saat merawat mesin impor beragam merek.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sensor 3-kawat identik sehingga membeli tipe NPN untuk panel PNP.</p>
  </details>
  <details>
  <summary><h3>5.4 Sensor 2-Kawat dan Arus Bocor (Leakage Current)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa tegangan jatuh dan arus sisa sensor 2-kawat agar tidak memicu beban sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa tegangan jatuh dan arus sisa sensor 2-kawat agar tidak memicu beban sensitif.</p>
  <h4>Poin bahasan</h4><p>Sensor 2-kawat dipasang seri dengan beban seperti sakelar biasa sehingga menghemat satu kabel. Namun komponen elektroniknya tetap butuh arus kecil untuk bekerja walau statusnya sedang mati (OFF).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor I_leak adalah arus diam yang tetap mengalir melewati beban saat sensor 2-kawat belum aktif (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman: I_leak_sensor kurang dari I_lepas_minimum_beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor 2-kawat memiliki arus bocor 1,2 mA dan terhubung ke input PLC impedansi tinggi yang menyala pada 1 mA, input akan terbaca ON terus. Latihan: sebutkan solusi resistor beban paralel (bleed resistor) sederhana bila terjadi masalah ini.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis sensor 2-kawat DC.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan sensor 3-kawat pada subbab 5.2 dan 5.3.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor 2-kawat secara paralel untuk fungsi OR yang menggandakan arus bocor.</p>
  </details>
  <details>
  <summary><h3>5.5 Konversi Logika Sinyal dan Isolasi Menggunakan Optocoupler/Relay</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatasi ketidakcocokan antara sensor NPN dengan input PNP menggunakan relay antara atau modul konverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi ketidakcocokan antara sensor NPN dengan input PNP menggunakan relay antara atau modul konverter.</p>
  <h4>Poin bahasan</h4><p>Apabila suku cadang sensor PNP habis dan hanya tersedia NPN, sebuah relay kecil 24 VDC dapat bertindak sebagai penerjemah polaritas. Koil relay dipasang ke sisi NPN, sedangkan kontak NO-nya menyuplai sinyal +24 V ke input.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi galvanis memisahkan secara fisik referensi tegangan antara rangkaian sensor dan modul kontroler (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi konversi: NPN → Koil Relay K → Kontak NO K → +24 V ke input PNP.</p>
  <h4>Contoh &amp; latihan</h4><p>Cara cepat di lapangan memakai relay mini memungkinkan mesin segera jalan kembali sementara menunggu pengiriman sensor PNP yang sesuai. Latihan: sebutkan satu dampak penambahan relay terhadap waktu tunda sinyal.</p>
  <h4>Batas Cakupan</h4><p>Teknik antarmuka sederhana tingkat panel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan wiring interlock Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyatukan output PNP dan NPN langsung ke satu terminal kabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Relay Elektromagnetik dan Dasar Diagram Tangga (Ladder)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan prinsip kerja relay, penomoran terminal standar, dan penyusunan fungsi logika AND/OR/NOT pada ladder diagram.</p>
  <details>
  <summary><h3>6.1 Anatomi Relay, Koil, dan Kontak Bantu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perpindahan magnetik armatur yang membuka kontak NC dan menutup kontak NO secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perpindahan magnetik armatur yang membuka kontak NC dan menutup kontak NO secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Relay industri memisahkan rangkaian pemicu berdaya kecil (koil A1–A2) dari satu atau beberapa rangkaian kontak mekanis (NO/NC). Tipe relay soket 8-pin atau 14-pin mudah diganti tanpa mencabut kabel terminal.</p>
  <h4>Definisi &amp; notasi</h4><p>Penomoran IEC terminal relay memakai 13–14 untuk NO, 11–12 untuk NC, dan A1–A2 untuk koil (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kode kontak: angka pertama indeks kontak (1, 2, 3), angka akhir 3–4 (NO), 1–2 (NC).</p>
  <h4>Contoh &amp; latihan</h4><p>Relay dengan 4 set kontak changeover (4PDT) dapat memutus atau menyambung empat cabang rangkaian independen lewat satu pulsa koil 1,2 W. Latihan: sebutkan arti terminal bernomor 21–22 dan 23–24 pada relay dua kontak.</p>
  <h4>Batas Cakupan</h4><p>Membahas relay kendali 24 VDC; kontaktor motor 3 fasa daya tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Komponen utama pada rangkaian latching Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan +24 VDC ke A1 dan juga ke A2 sehingga relay tidak mendapat beda potensial.</p>
  </details>
  <details>
  <summary><h3>6.2 Tata Letak Diagram Tangga (Relay Ladder Diagram)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun rel suplai vertikal dan anak tangga (rung) horizontal berurutan dari kiri ke kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rel suplai vertikal dan anak tangga (rung) horizontal berurutan dari kiri ke kanan.</p>
  <h4>Poin bahasan</h4><p>Rel kiri bertegangan +24 VDC dan rel kanan berada pada 0 VDC. Setiap rung memuat syarat masukan (tombol/sensor/kontak) di sisi kiri dan tepat satu beban (koil relay/solenoid/lampu) di ujung kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penomoran kolom (rung index) memudahkan penelusuran posisi kontak milik sebuah relay di halaman besar (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur rung standar: [+24 V] — [Syarat Input] — (Beban) — [0 V].</p>
  <h4>Contoh &amp; latihan</h4><p>Di bawah simbol koil K1 tertulis angka (2, 4) yang berarti kontak bantu NO/NC milik K1 terpasang di rung 2 dan rung 4. Latihan: mengapa dua buah koil relay umumnya dihubungkan paralel alih-alih seri?</p>
  <h4>Batas Cakupan</h4><p>Format diagram tangga IEC/NEMA dasar; sintaksis ladder PLC dibahas di rumpun PLC.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari skema pengawatan titik-ke-titik pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kontak sakelar di sisi kanan koil (antara koil dan 0 V) yang menyulitkan pelacakan tegangan.</p>
  </details>
  <details>
  <summary><h3>6.3 Logika AND (Seri) dan OR (Paralel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan syarat kendali dua tombol atau salah satu tombol ke dalam susunan kontak seri dan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan syarat kendali dua tombol atau salah satu tombol ke dalam susunan kontak seri dan paralel.</p>
  <h4>Poin bahasan</h4><p>Dua kontak NO yang dirangkai seri mewujudkan logika AND karena arus hanya mengalir jika keduanya tertutup. Dua kontak NO paralel mewujudkan logika OR karena salah satu cukup menghidupkan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Boolean AND = S1 · S2 dan OR = S1 + S2 diterapkan langsung lewat topologi kabel (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri = AND; Paralel = OR; kombinasi seri-paralel mewujudkan syarat bersarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Solenoid penekan bekerja bila pintu tertutup (S1) AND (tombol depan S2 OR tombol belakang S3 ditekan). Latihan: gambarkan susunan rung untuk syarat (S1 AND S2) OR (S3 AND S4).</p>
  <h4>Batas Cakupan</h4><p>Logika kombinasional listrik dasar.</p>
  <h4>Keterkaitan</h4><p>Setara dengan katup dual-pressure dan shuttle pneumatik Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kurung logika sehingga syarat pintu tertutup terlewati saat memakai tombol kedua.</p>
  </details>
  <details>
  <summary><h3>6.4 Logika NOT (Kontak NC) dan Penggabungan Syarat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan kontak normally closed untuk memutus aliran ketika sensor kondisi penghambat aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kontak normally closed untuk memutus aliran ketika sensor kondisi penghambat aktif.</p>
  <h4>Poin bahasan</h4><p>Kontak NC membalik status sinyal sehingga beban menyala saat masukan mati dan padam saat masukan aktif. Misalnya lampu siap jalan menyala hanya bila sensor kesalahan berstatus tidak aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Negasi Boolean Q = NOT X direalisasikan dengan kontak NC dari sensor atau relay X (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika S_benda = 0 (kosong), kontak NC tertutup → lampu &#x27;Siap Isi&#x27; ON.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konveyor, silinder pendorong tidak boleh maju bila sensor ujung lintasan penuh (S_full) sedang aktif; kontak NC dari relay K_full dipasang seri sebelum solenoid. Latihan: tuliskan persamaan logika lampu alarm yang aktif jika tombol darurat ditekan atau tekanan turun.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis kontak NC.</p>
  <h4>Keterkaitan</h4><p>Bekerja sama dengan interlock Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai kontak NC fisik dari sensor tanpa memastikan apakah sensor tersebut fail-safe saat kabel putus.</p>
  </details>
  <details>
  <summary><h3>6.5 Deteksi Dini Beban Induktif dan Waktu Tunda Relay</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan waktu tarik (pick-up) dan lepas (drop-out) relay yang memengaruhi urutan transisi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan waktu tarik (pick-up) dan lepas (drop-out) relay yang memengaruhi urutan transisi cepat.</p>
  <h4>Poin bahasan</h4><p>Relay elektromekanis membutuhkan 8–20 ms untuk berpindah status dari posisi NC ke NO. Pada rangkaian dengan penguncian cepat atau perpindahan berurutan, selisih milidetik ini dapat menimbulkan kedipan sesaat (race condition).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu break-before-make menjamin kontak NC terbuka sesaat sebelum kontak NO menutup sempurna (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_total_transisi = t_k_pickup + t_k_dropout.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila K1 memicu K2 yang lalu memutus K1 secara instan, dua relay lambat 15 ms bisa saling berosilasi cepat (chattering). Latihan: sebutkan satu cara mencegah osilasi relay pada rangkaian elektro-pneumatik.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik dinamis relay kontrol biasa.</p>
  <h4>Keterkaitan</h4><p>Mengantar bahasan rangkaian memori latching di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu tunda kontak sehingga terjadi hubungan singkat sementara antar sumber.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rangkaian Pengunci (Latching) dan Fungsi Timer Listrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun rangkaian memori elektrik (self-holding) untuk kontrol tombol sesaat serta timer ON/OFF-delay.</p>
  <details>
  <summary><h3>7.1 Rangkaian Self-Holding (Latching) Dominan-Reset</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang rangkaian pengunci agar beban tetap menyala setelah tombol Start dilepas dan mati saat Stop ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian pengunci agar beban tetap menyala setelah tombol Start dilepas dan mati saat Stop ditekan.</p>
  <h4>Poin bahasan</h4><p>Kontak NO milik relay K1 dipasang paralel dengan tombol Start S1 sehingga arus tetap mengalir ke koil K1 walau jari operator melepas S1. Menempatkan tombol Stop S2 (NC) seri di luar cabang paralel menjamin fungsi Stop selalu menang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian dominan-Reset (Off-dominant) memastikan sinyal Stop memutus koil meskipun tombol Start ikut tertahan (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>K1 = S2_NC · (S1_NO + K1_NO).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika S1 macet tertutup tetapi operator menekan S2, aliran listrik langsung terputus sehingga silinder berhenti aman. Latihan: gambarkan di mana letak kesalahan jika S2 ditaruh paralel dengan K1.</p>
  <h4>Batas Cakupan</h4><p>Fungsi memori dasar relay; memori PLC (SR/RS block) dibahas di rumpun PLC.</p>
  <h4>Keterkaitan</h4><p>Fondasi untuk kontrol siklus tunggal dan pemecahan konflik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaruh tombol Stop di dalam cabang paralel Start sehingga gagal mematikan koil bila Start tertahan.</p>
  </details>
  <details>
  <summary><h3>7.2 Rangkaian Latching Dominan-Set dan Kapan Dihindari</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan struktur pengunci dominan-Set untuk aplikasi peringatan dan risikonya pada penggerak mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur pengunci dominan-Set untuk aplikasi peringatan dan risikonya pada penggerak mekanis.</p>
  <h4>Poin bahasan</h4><p>Pada dominan-Set, sinyal Start berada paralel di luar kontak Stop sehingga apabila keduanya ditekan bersamaan, koil tetap menyala. Pola ini tidak pernah boleh dipakai untuk menggerakkan aktuator berisiko bahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dominan-Set: K1 = S1_NO + (S2_NC · K1_NO) (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>S1 = 1 dan S2 = 1 → K1 = 1 (Start mengalahkan Stop).</p>
  <h4>Contoh &amp; latihan</h4><p>Dominan-Set kadang hanya dipakai pada indikator alarm penguncian listrik ringan, tidak untuk silinder press atau motor. Latihan: mengapa standar keselamatan mesin mewajibkan pola dominan-Reset untuk aktuator?</p>
  <h4>Batas Cakupan</h4><p>Analisis keamanan logika memori dasar.</p>
  <h4>Keterkaitan</h4><p>Membandingkan secara langsung dengan subbab 7.1.</p>
  <h4>Kesalahan umum</h4><p>Salah memasang tombol Reset di sisi dalam cabang Start tanpa sengaja menciptakan dominan-Set.</p>
  </details>
  <details>
  <summary><h3>7.3 Timer Listrik ON-Delay (Tunda Hidup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan relay waktu ON-delay untuk jeda penekanan benda kerja atau urutan tunda start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan relay waktu ON-delay untuk jeda penekanan benda kerja atau urutan tunda start.</p>
  <h4>Poin bahasan</h4><p>Begitu koil timer ON-delay mendapat tegangan, penghitungan mundur dimulai. Kontak NO-nya baru menutup setelah waktu tunda T tercapai; bila tegangan koil hilang sebelum T habis, timer langsung kembali ke nol.</p>
  <h4>Definisi &amp; notasi</h4><p>ON-delay menunda aksi tutup kontak selama durasi T sejak tepi naik tegangan koil (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simbol IEC timer ON-delay: kotak koil dengan tanda silang X di sisi kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proses penyegelan plastik panas, silinder menekan lalu mengaktifkan timer K_T (3,0 s); setelah 3,0 s barulah kontak K_T memicu solenoid mundur. Latihan: apa yang terjadi jika sensor yang memicu K_T hanya memberi pulsa 0,5 s?</p>
  <h4>Batas Cakupan</h4><p>Timer relay panel DIN; timer digital PLC di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Pengganti timer pneumatik Buku 10 dengan akurasi jauh lebih stabil.</p>
  <h4>Kesalahan umum</h4><p>Mengirim pulsa sesaat ke timer ON-delay tanpa menguncinya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>7.4 Timer Listrik OFF-Delay (Tunda Mati)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menahan beban tetap aktif selama waktu tertentu setelah sinyal perintah utama padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menahan beban tetap aktif selama waktu tertentu setelah sinyal perintah utama padam.</p>
  <h4>Poin bahasan</h4><p>Timer OFF-delay menutup kontaknya seketika saat tegangan suplai atau sinyal trigger aktif. Ketika sinyal padam, kontak tetap bertahan tertutup selama T detik sebelum akhirnya membuka kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>OFF-delay menunda transisi kembali 1 → 0 dari kontak bantu selama durasi T (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simbol IEC timer OFF-delay: kotak koil dengan kotak hitam penuh di sisi kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah silinder mengecat mundur, kipas ventilasi tetap hidup 10 s memakai timer OFF-delay agar kabut sisa cat tersedot bersih. Latihan: sebutkan perbedaan perilaku saat tombol daya dicabut antara ON-delay dan OFF-delay.</p>
  <h4>Batas Cakupan</h4><p>Membahas timer tunda mati elektronik 24 VDC.</p>
  <h4>Keterkaitan</h4><p>Alternatif akurat bagi timer OFF-delay pneumatik.</p>
  <h4>Kesalahan umum</h4><p>Memakai timer OFF-delay tanpa mengetahui bahwa beberapa model membutuhkan suplai daya kontinu terpisah.</p>
  </details>
  <details>
  <summary><h3>7.5 Menghitung Siklus dengan Electrical Counter</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengintegrasikan penghitung elektrik (counter) untuk menghentikan mesin otomatis setelah N buah produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan penghitung elektrik (counter) untuk menghentikan mesin otomatis setelah N buah produk.</p>
  <h4>Poin bahasan</h4><p>Counter menerima pulsa dari sensor akhir langkah untuk menghitung jumlah siklus yang selesai. Begitu hitungan mencapai angka setelan (preset), kontak counter berubah status memutus siklus kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Counter industri memiliki input hitung (count) dan input reset untuk mengembalikan nilai ke nol (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aktif siklus = Mode_auto · (NOT Counter_Done).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pengemas mengatur preset counter = 24; pada langkah ke-24 kontak counter memutus relay jalan dan menyalakan lampu &#x27;Dus Penuh&#x27;. Latihan: mengapa sinyal reset counter harus dihubungkan ke tombol konfirmasi operator?</p>
  <h4>Batas Cakupan</h4><p>Pengantar counter panel dasar; tidak mencakup encoder kecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kendali urutan siklus otomatis Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyambung sensor dengan pantulan mekanis ke input counter tanpa debouncing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Wiring Diagram, Penomoran Kabel, dan Interlock Listrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan perbedaan diagram skematik dan diagram pengawatan panel serta penerapan interlock pencegah konflik.</p>
  <details>
  <summary><h3>8.1 Membedakan Schematic Diagram vs Wiring Diagram</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan diagram skematik untuk memahami logika kerja dan wiring diagram untuk pekerjaan perakitan panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan diagram skematik untuk memahami logika kerja dan wiring diagram untuk pekerjaan perakitan panel.</p>
  <h4>Poin bahasan</h4><p>Diagram skematik menampilkan alur logika lurus agar mudah dibaca otak tanpa memedulikan letak fisik komponen. Sebaliknya, wiring diagram menunjukkan posisi fisik terminal blok, kanal kabel, dan arah bundel kawat di dalam boks panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram pengawatan mencantumkan nomor ferrule pada kedua ujung kabel untuk mempercepat verifikasi kontinuitas (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktik: satu terminal baut maksimal memuat dua buah skun/ferrule yang berukuran sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat merakit panel 20 kabel, nomor ferrule 101, 102, 103 memungkinkan teknisi memeriksa putusnya jalur tanpa membongkar bundel kabel duct. Latihan: sebutkan kerugian merakit panel hanya dengan sketsa logika tanpa penomoran kawat.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi panel elektro-pneumatik dasar.</p>
  <h4>Keterkaitan</h4><p>Mendukung pemeliharaan cepat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk empat kawat dalam satu lubang terminal baut hingga salah satunya mudah lepas karena getaran.</p>
  </details>
  <details>
  <summary><h3>8.2 Interlock Listrik Antar Arah (Mutual Exclusion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah dua solenoid berlawanan (misal 1M1 maju dan 1M2 mundur) aktif bersamaan pada katup 5/2 bistabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah dua solenoid berlawanan (misal 1M1 maju dan 1M2 mundur) aktif bersamaan pada katup 5/2 bistabil.</p>
  <h4>Poin bahasan</h4><p>Sama seperti pada pneumatik murni, mengaktifkan kedua solenoid katup 5/2 bistabil secara serentak membuat spool terjebak. Dengan memasang kontak NC milik relay K2 seri pada cabang K1 dan sebaliknya, keduanya mustahil aktif bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock silang (cross-interlocking) menjamin kondisi logika K1 · K2 = 0 setiap saat (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>K1 = Syarat1 · K2_NC; K2 = Syarat2 · K1_NC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor 1S1 dan 1S2 sama-sama menyala akibat salah pasang magnet, interlock mencegah kedua koil solenoid menyala dan mengurangi risiko panas berlebih. Latihan: gambarkan cabang interlock sederhana untuk dua relay maju-mundur.</p>
  <h4>Batas Cakupan</h4><p>Interlock logika relay; interlock pengaman pintu dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Solusi elektrikal terhadap masalah tabrakan sinyal Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontak NC silang pada dua arah gerak yang bisa dipicu secara manual bersamaan.</p>
  </details>
  <details>
  <summary><h3>8.3 Interlock Berbasis Posisi untuk Gerak Bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengunci pergerakan satu silinder sampai silinder lain berada di posisi aman yang terdeteksi sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci pergerakan satu silinder sampai silinder lain berada di posisi aman yang terdeteksi sensor.</p>
  <h4>Poin bahasan</h4><p>Pada stasiun bor, mata bor vertikal tidak boleh turun sebelum benda kerja dijepit penuh. Sensor klem 1S2 memberikan izin listrik seri ke cabang kendali silinder bor sehingga tabrakan alat dapat dicegah.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock kondisi posisi menggantungkan sinyal izin aktuator B pada umpan balik batas aktuator A (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Izin_B+ = Status_A_terkunci (1S2 = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila benda kerja tidak terpasang benar sehingga 1S2 gagal aktif, menekan tombol bor tidak akan menurunkan spindel. Latihan: sebutkan manfaat interlock tambahan dari sensor posisi atas bor (2S1) sebelum klem boleh dibuka.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar interlock proses.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada siklus A+ B+ A− B− di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat sensor posisi dari cabang interlock demi mempercepat laju siklus secara berisiko.</p>
  </details>
  <details>
  <summary><h3>8.4 Memilih Ukuran Penampang Kabel dan Kode Warna Kawat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan luas penampang tembaga berdasarkan arus beban dan konvensi warna kabel kontrol 24 VDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan luas penampang tembaga berdasarkan arus beban dan konvensi warna kabel kontrol 24 VDC.</p>
  <h4>Poin bahasan</h4><p>Kabel kendali 24 VDC berarus kecil umumnya menggunakan ukuran 0,5 mm^2 hingga 0,75 mm^2 dengan ferrule terisolasi. Warna kabel memisahkan jalur AC daya (hitam/abu), DC sinyal (+24 V biru tua), dan 0 V (biru muda atau putih-biru).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan penampang kabel menjaga jatuh tegangan di bawah 3%–5% sepanjang lintasan panel ke aktuator (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_V = 2 · I · L · rho_Cu / A_kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban 2 A pada jarak 10 m (total 20 m pergi-pulang) memakai kabel 0,75 mm^2 (rho 0,0175 Ohm·mm^2/m) mengalami jatuh tegangan sekitar 0,93 V (3,9%). Latihan: hitung Delta_V jika kabel diperbesar menjadi 1,5 mm^2.</p>
  <h4>Batas Cakupan</h4><p>Pedoman praktis instalasi tegangan ekstra rendah.</p>
  <h4>Keterkaitan</h4><p>Mencegah drop tegangan ke koil solenoid jarak jauh.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kawat tipis 0,25 mm^2 untuk jarak 20 m sehingga tegangan di ujung koil jatuh di bawah ambang tarik.</p>
  </details>
  <details>
  <summary><h3>8.5 Pengaturan Cable Duct, Grounding Pelindung, dan Pemisahan EMI</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kestabilan sinyal sensor dari induksi motor AC dengan memisahkan rute kabel daya dan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kestabilan sinyal sensor dari induksi motor AC dengan memisahkan rute kabel daya dan sinyal.</p>
  <h4>Poin bahasan</h4><p>Kabel motor 3 fasa atau inverter membangkitkan medan elektromagnetik yang dapat menginduksi derau ke dalam kabel sensor 24 VDC jika diikat sejajar. Pisahkan saluran kabel daya dan kabel sinyal minimal 10–15 cm.</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling induktif berkurang drastis sebanding dengan jarak pemisahan dan sudut silang 90 derajat antar kabel (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rute: gunakan duct terpisah; bila terpaksa berpotongan, silangkan tegak lurus 90 derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan kabel sensor proximity di kanal yang sama dengan kabel motor pompa 7,5 kW sering menyebabkan false trigger acak pada input PLC. Latihan: sebutkan tindakan perbaikan paling cepat tanpa mengganti sensor.</p>
  <h4>Batas Cakupan</h4><p>Praktik pemasangan panel industri dasar.</p>
  <h4>Keterkaitan</h4><p>Menunjang diagnostik noise di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengikat kabel 24 VDC dan kabel VFD 380 VAC rapat-rapat dalam satu ikatan cable tie panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rangkaian Dasar Kontrol Silinder Tunggal dan Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun diagram elektro-pneumatik dasar untuk menggerakkan silinder kerja tunggal dan ganda dengan tombol maupun sensor.</p>
  <details>
  <summary><h3>9.1 Kontrol Langsung Silinder Kerja Tunggal (3/2 Solenoid)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan satu tombol NO secara langsung ke koil solenoid katup 3/2 NC kembali pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan satu tombol NO secara langsung ke koil solenoid katup 3/2 NC kembali pegas.</p>
  <h4>Poin bahasan</h4><p>Saat tombol S1 ditekan, koil 1M1 mendapat tegangan 24 VDC dan menggeser katup 3/2 mengalirkan udara ke silinder kerja tunggal. Begitu jari dilepas, pegas mengembalikan katup sekaligus membuang udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi aman (de-energized) menempatkan silinder kembali mundur akibat pegas internal (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>S1 (NO) → 1M1 (katup 3/2 NC pegas kembali).</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkaian penekan stempel kecil ini hemat komponen dan aman saat listrik pabrik padam. Latihan: apa modifikasi minimal agar silinder tetap maju sampai tombol kedua Stop ditekan?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi paling dasar elektro-pneumatik.</p>
  <h4>Keterkaitan</h4><p>Dasar menuju kontrol tak langsung di subbab 9.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 3/2 bistabil padahal silinder harus otomatis kembali saat tombol dilepas.</p>
  </details>
  <details>
  <summary><h3>9.2 Kontrol Tak Langsung Silinder Kerja Ganda (5/2 Monostabil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengendalikan katup 5/2 pegas kembali memakai relay bantu dan pengunci self-holding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan katup 5/2 pegas kembali memakai relay bantu dan pengunci self-holding.</p>
  <h4>Poin bahasan</h4><p>Tombol Start mengaktifkan relay K1 yang mengunci dirinya sendiri, lalu kontak NO K1 menyalakan koil 1M1 katup 5/2 monostabil. Silinder maju dan bertahan sampai sensor ujung atau tombol Stop memutus K1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi listrik padam, pegas katup 5/2 monostabil secara alami menarik silinder kembali ke posisi awal (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>K1 = Stop_NC · (Start_NO + K1_NO); 1M1 = K1_NO.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila aliran listrik putus tiba-tiba saat silinder sedang menjepit, pegas mengembalikan katup sehingga beban lepas (periksa keamanan benda kerja sebelum memilih monostabil). Latihan: bandingkan perilaku saat listrik padam dengan katup 5/2 bistabil.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian kontrol satu silinder dasar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode bistabil pada subbab 9.3.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tombol Start sesaat langsung ke koil 5/2 monostabil sehingga silinder hanya menyentak sedikit lalu balik.</p>
  </details>
  <details>
  <summary><h3>9.3 Kontrol Silinder Kerja Ganda dengan Katup 5/2 Bistabil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan dua koil (1M1 maju dan 1M2 mundur) untuk menghasilkan gerakan bolak-balik sekali tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan dua koil (1M1 maju dan 1M2 mundur) untuk menghasilkan gerakan bolak-balik sekali tekan.</p>
  <h4>Poin bahasan</h4><p>Pulsa tombol Start S1 menghidupkan 1M1 sehingga silinder maju meninggalkan 1S1. Saat menyentuh sensor ujung depan 1S2, listrik mengalir ke koil 1M2 yang menarik silinder kembali mundur ke posisi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup bistabil menyimpan posisi terakhirnya walaupun tegangan listrik ke kedua koil hilang (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>1M1 = S1 · 1S1 · (NOT 1M2); 1M2 = 1S2 · (NOT 1M1).</p>
  <h4>Contoh &amp; latihan</h4><p>Siklus bolak-balik semi-otomatis ini tetap mengingat posisi saat listrik mati sesaat sehingga meminimalkan gerak kaget saat daya kembali. Latihan: mengapa interlock 1S1 pada jalur 1M1 membantu mencegah konflik?</p>
  <h4>Batas Cakupan</h4><p>Membahas kontrol dasar 1 silinder bolak-balik.</p>
  <h4>Keterkaitan</h4><p>Pola transisi langsung menuju sistem 2 silinder di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol Start terus-menerus sementara silinder telah mencapai 1S2 sehingga kedua koil aktif bersamaan.</p>
  </details>
  <details>
  <summary><h3>9.4 Penghentian Tengah Langkah Menggunakan Katup 5/3</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang rangkaian tombol tiga posisi (Maju, Berhenti Tengah, Mundur) dengan katup 5/3 closed center.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian tombol tiga posisi (Maju, Berhenti Tengah, Mundur) dengan katup 5/3 closed center.</p>
  <h4>Poin bahasan</h4><p>Katup 5/3 memiliki dua koil (1M1 dan 1M2) dan dua pegas penengah. Selama tidak ada tombol yang ditekan, spool berada tepat di tengah menutup seluruh port agar posisi piston bertahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tombol jogging (tekan-tahan) cocok dipasangkan dengan katup 5/3 untuk penyetelan posisi manual (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>1M1 = Push_Maju · (NOT Push_Mundur); 1M2 = Push_Mundur · (NOT Push_Maju).</p>
  <h4>Contoh &amp; latihan</h4><p>Operator dapat menurunkan kepala mesin secara bertahap mendekati cetakan dengan menekan tombol turun sebentar-sebentar. Latihan: sebutkan mengapa posisi tengah closed center tetap bisa bergeser sedikit bila ada kebocoran kecil.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian penyetelan dasar; penahan beban vertikal permanen tetap butuh rem mekanis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan katup 5/3 Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengunci latching pada tombol Maju dan Mundur katup 5/3 tanpa proteksi batas ujung.</p>
  </details>
  <details>
  <summary><h3>9.5 Menambahkan Jeda Waktu di Ujung Langkah (Dwell Control)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengombinasikan sensor ujung depan 1S2 dengan timer ON-delay untuk menahan langkah tekan selama beberapa detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan sensor ujung depan 1S2 dengan timer ON-delay untuk menahan langkah tekan selama beberapa detik.</p>
  <h4>Poin bahasan</h4><p>Pada proses pengepresan lem atau cetak panas, silinder tidak boleh langsung mundur saat menyentuh 1S2. Sinyal 1S2 menyalakan koil timer KT1, dan kontak tunda KT1 barulah memicu 1M2 untuk kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi sensor ujung dan timer ON-delay menghasilkan profil gerak Maju → Tahan T detik → Mundur (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>KT1 = 1S2; 1M2 = KT1_NO_delayed.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan setelan KT1 = 4,5 s, benda kerja ditekan penuh selama 4,5 s pada 6 bar sebelum kembali otomatis. Latihan: apa yang terjadi jika benda kerja sangat tebal sehingga piston berhenti sebelum menyentuh 1S2?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi kombinasi dasar sensor dan timer.</p>
  <h4>Keterkaitan</h4><p>Menggunakan timer Bab 7 secara nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor 1S2 terlalu jauh ke depan sehingga timer tidak pernah mulai menghitung saat tebal benda bervariasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Urutan Elektro-Pneumatik: A+ B+ A− B− dengan Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini merakit sistem sekuensial otomatis dua silinder menggunakan umpan balik sensor magnet dan logika relay.</p>
  <details>
  <summary><h3>10.1 Pemetaan Tabel Langkah dan Kondisi Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun tabel keadaan posisi silinder dan sensor aktif pada setiap tahapan urutan A+ B+ A− B−.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel keadaan posisi silinder dan sensor aktif pada setiap tahapan urutan A+ B+ A− B−.</p>
  <h4>Poin bahasan</h4><p>Sebelum menggambar ladder diagram, setiap langkah diterjemahkan ke kondisi pemicu sensor dan perubahan solenoid. Tabel ini mencegah kesalahan pilih kontak sensor serta memverifikasi tidak ada kondisi ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada A+ B+ A− B−, sinyal transisi adalah 1S2 (B+), 2S2 (A−), 1S1 (B−), dan Start·2S1 (A+) (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Start·2S1 → 1M1 (A+); Langkah 2: 1S2 → 2M1 (B+); Langkah 3: 2S2 → 1M2 (A−); Langkah 4: 1S1 → 2M2 (B−).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bor sederhana, silinder A menjepit benda (A+), silinder B menurunkan mata bor (B+), kemudian B mestinya naik dulu—namun bila A− terlebih dulu seperti pada tugas ini, periksa tidak ada tabrakan alat mekanis. Latihan: susun tabel transisi untuk urutan aman A+ B+ B− A−.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan untuk urutan 2 silinder tanpa konflik sinyal.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti diagram ruang-langkah Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambung kabel tanpa membuat tabel transisi dan pemeriksaan tabrakan mekanis.</p>
  </details>
  <details>
  <summary><h3>10.2 Implementasi Langsung Tanpa Memori Relay (Bistabil)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan sinyal sensor langsung ke koil solenoid katup 5/2 bistabil pada siklus A+ B+ A− B−.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sinyal sensor langsung ke koil solenoid katup 5/2 bistabil pada siklus A+ B+ A− B−.</p>
  <h4>Poin bahasan</h4><p>Karena urutan A+ B+ A− B− tidak memiliki sinyal tumpang tindih pada katup bistabil, setiap sensor ujung (1S1, 1S2, 2S1, 2S2) dapat memicu koil katup seberang melalui satu kontak interlock sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggerak langsung mensyaratkan tidak ada sinyal menetap saat koil berlawanan harus aktif (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>1M1 = (Start·2S1); 2M1 = 1S2; 1M2 = 2S2; 2M2 = 1S1.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat A bergerak mundur (A−), 1S2 langsung terputus sehingga 2M1 padam jauh sebelum 2M2 menyala di posisi 1S1. Latihan: periksa apakah masih ada koil yang menyala bersamaan saat posisi awal mesin diam di 1S1 dan 2S1.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada siklus tanpa tumpang tindih sinyal; siklus bertabrakan dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan metode kaskade elektrik Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan 1S1 terhubung terus ke 2M2 saat awal start sehingga menekan 2M1 pada langkah berikutnya terhalang.</p>
  </details>
  <details>
  <summary><h3>10.3 Penambahan Selektor Mode Tunggal vs Otomatis Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengintegrasikan sakelar pemilih mode dan relay jalan agar siklus dapat dihentikan bersih di akhir putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan sakelar pemilih mode dan relay jalan agar siklus dapat dihentikan bersih di akhir putaran.</p>
  <h4>Poin bahasan</h4><p>Pada mode kontinu, operator harus bisa menekan Stop tanpa membuat silinder berhenti di tengah benda kerja. Penggunaan relay K_run dengan kontak pengunci membuat siklus tetap menuntaskan langkah terakhir (2S1) sebelum berhenti total.</p>
  <h4>Definisi &amp; notasi</h4><p>End-of-cycle stop memutus cabang Start siklus berikutnya tanpa memutus langkah aktif yang sedang berjalan (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemicu awal A+ = 2S1 · (Start_Single + K_run).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tombol Stop ditekan di langkah A+, silinder tetap melanjutkan B+, A−, dan B− lalu berhenti rapi di posisi awal siap bongkar. Latihan: mengapa mode End-of-cycle stop berbeda dari tombol Emergency Stop?</p>
  <h4>Batas Cakupan</h4><p>Logika kendali siklus produksi standar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip latching dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang tombol Stop langsung memutus tegangan seluruh sensor sehingga silinder berhenti menggantung di tengah benda.</p>
  </details>
  <details>
  <summary><h3>10.4 Pengawatan Indikator Status Langkah dan Reset Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan lampu indikator posisi pangkal dan tombol inisialisasi (Home) sebelum mesin boleh start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan lampu indikator posisi pangkal dan tombol inisialisasi (Home) sebelum mesin boleh start.</p>
  <h4>Poin bahasan</h4><p>Sebelum menekan Start, syarat kedua silinder berada di posisi mundur (1S1 AND 2S1) dapat ditampilkan lewat lampu hijau &#x27;Ready&#x27;. Tombol Home menarik kedua silinder kembali ke pangkal jika terhenti akibat mati listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kondisi awal (home condition) memastikan siklus selalu dimulai dari keadaan mekanis yang terdefinisi (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampu_Ready = 1S1 · 2S1; Tombol_Home → memicu 1M2 dan 2M2.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila operator mencoba menekan Start ketika lampu Ready padam, tidak terjadi gerak tak terduga sampai tombol Home mengembalikan posisi ke 1S1 dan 2S1. Latihan: sebutkan syarat tambahan jika silinder A harus mundur lebih dulu saat reset.</p>
  <h4>Batas Cakupan</h4><p>Praktik aman sebelum pengoperasian otomatis.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode memori kaskade di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan siklus otomatis tanpa memeriksa apakah lampu atau sensor Ready sudah benar-benar aktif.</p>
  </details>
  <details>
  <summary><h3>10.5 Menghindari Efek Sinyal Palsu di Posisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memutus jalur awal pemicu 2M2 dengan kontak NC atau syarat langkah agar saat power ON tidak terjadi konflik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus jalur awal pemicu 2M2 dengan kontak NC atau syarat langkah agar saat power ON tidak terjadi konflik.</p>
  <h4>Poin bahasan</h4><p>Ketika daya listrik pertama kali dinyalakan pada posisi awal (1S1 = 1 dan 2S1 = 1), sensor 1S1 yang masih aktif akan langsung memberi tegangan ke koil 2M2. Hal ini tidak berbahaya bagi B−, tetapi menghalangi sinyal B+ saat A+ nanti mulai jika tidak diatasi dengan relay tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguncian kondisi awal memastikan sensor pangkal tidak terus mengirim tegangan ke koil berlawanan setelah langkah awal berjalan (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi ringkas: beri kontak NO K_step sebagai syarat aktif pemicu sensor 1S1 → 2M2.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa syarat K_step, ketika tombol Start belum ditekan saja koil 2M2 sudah menyala hangat sepanjang hari karena posisi A berada di belakang. Latihan: sebutkan efek samping membiarkan koil solenoid 2M2 berenergi terus-menerus selama jam istirahat.</p>
  <h4>Batas Cakupan</h4><p>Optimasi keandalan rangkaian 2 silinder.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi penting menuju metode grup elektrikal di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemanasan koil solenoid bistabil yang terus diberi sinyal diam di posisi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rangkaian Kaskade Elektrik dan Pengendalian Multi-Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode pembagian grup menggunakan relay bantu untuk mengatasi tabrakan sinyal pada urutan elektro-pneumatik kompleks.</p>
  <details>
  <summary><h3>11.1 Pembagian Urutan Elektro-Pneumatik ke dalam Grup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengelompokkan langkah kerja sehingga tidak ada satu huruf silinder pun muncul dua kali dalam grup yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan langkah kerja sehingga tidak ada satu huruf silinder pun muncul dua kali dalam grup yang sama.</p>
  <h4>Poin bahasan</h4><p>Prinsip pembagian grup kaskade elektrik sama persis dengan kaskade pneumatik: misal urutan A+ B+ B− A− dibagi menjadi [A+ B+] | [B− A−]. Namun pergantian jalur udara diganti oleh kontak relay bantu yang cepat dan tanpa jatuh tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah relay memori grup untuk G grup dalam rangkaian rantai langkah adalah G buah relay atau G − 1 relay bistabil (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 2 grup: satu relay K_G1 membedakan Grup I (K_G1 aktif) dan Grup II (K_G1 mati).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus A+ B+ B− A−, Grup I mengendalikan A+ dan B+, sedangkan Grup II mengendalikan B− dan A−. Latihan: bagi urutan A+ C+ C− B+ B− A− menjadi grup kaskade minimum.</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk 2–5 grup relay panel; di atas 5 grup lebih hemat menggunakan PLC.</p>
  <h4>Keterkaitan</h4><p>Mengatasi keterbatasan kontrol langsung Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan A+ dan A− di grup relay yang sama sehingga sinyal tetap saling bertabrakan.</p>
  </details>
  <details>
  <summary><h3>11.2 Rangkaian Kaskade Elektrik 2 Grup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan satu relay latching dominan-Reset untuk membagi rel kendali menjadi Bus I dan Bus II.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu relay latching dominan-Reset untuk membagi rel kendali menjadi Bus I dan Bus II.</p>
  <h4>Poin bahasan</h4><p>Ketika tombol Start dan syarat akhir 1S1 aktif, relay K1 mengunci sehingga kontak NO K1 memberi daya ke Bus I sementara kontak NC K1 memutus Bus II. Saat sensor akhir Grup I (2S2) menyentuh, K1 diputus sehingga Bus II aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak changeover K1 menjamin sifat saling meniadakan (mutually exclusive) antara tegangan Bus I dan Bus II (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bus I = K1_NO (+24 V); Bus II = K1_NC (+24 V).</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu K1 mati oleh sensor 2S2, tegangan dari Bus I langsung hilang dari koil 2M1 (B+) sehingga koil lawan 2M2 (B−) di Bus II bebas bergerak tanpa konflik. Latihan: tentukan bus sumber tegangan bagi sensor 1S2 pada Grup I.</p>
  <h4>Batas Cakupan</h4><p>Penerapan klasik 2 grup elektrikal.</p>
  <h4>Keterkaitan</h4><p>Bandingkan kemudahan rakitnya terhadap kaskade pneumatik murni Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kedua koil solenoid arah berlawanan ke satu bus yang sama tanpa kontak K1.</p>
  </details>
  <details>
  <summary><h3>11.3 Rangkaian Kaskade Elektrik 3 Grup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkai dua relay pengunci berurutan untuk membentuk tiga jalur tegangan terpisah tanpa drop tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai dua relay pengunci berurutan untuk membentuk tiga jalur tegangan terpisah tanpa drop tekanan.</p>
  <h4>Poin bahasan</h4><p>Sistem 3 grup memakai relay K1 dan K2 untuk membagi daya ke tiga jalur kendali. Setiap perubahan grup memutus grup sebelumnya secara elektrik sehingga tidak pernah ada dua langkah berbeda grup yang bertabrakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Logika pembagian 3 bus: Bus I = K1 · (NOT K2); Bus II = K2 · (NOT K1); Bus III = (NOT K1) · (NOT K2) (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sensor akhir grup 1 memicu perpindahan ke Bus II; sensor akhir grup 2 memicu ke Bus III; sensor akhir grup 3 mereset siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Siklus A+ B+ B− C+ C− A− membutuhkan tiga bus elektrik tetapi hanya memerlukan dua buah relay soket murah di dalam panel. Latihan: hitung penghematan biaya komponen dibanding memakai tiga katup kaskade pneumatik.</p>
  <h4>Batas Cakupan</h4><p>Membahas 3 grup dasar; logika lebih panjang memakai metode step-chain.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode relay step-chain di subbab 11.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai relay dengan rating kontak terlalu kecil sehingga melengkung saat menanggung beberapa koil solenoid sekaligus.</p>
  </details>
  <details>
  <summary><h3>11.4 Metode Rantai Langkah (Step-Chain / Sequencer Relay)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang rangkaian satu relay per langkah untuk kemudahan modifikasi dan pelacakan gangguan lewat lampu LED relay.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian satu relay per langkah untuk kemudahan modifikasi dan pelacakan gangguan lewat lampu LED relay.</p>
  <h4>Poin bahasan</h4><p>Pada metode step-chain, setiap tahapan gerak diwakili oleh satu relay (K1 untuk langkah 1, K2 untuk langkah 2, dan seterusnya). Kelebihannya luar biasa bagi teknisi karena melihat LED relay yang menyala langsung menunjukkan di langkah mana mesin macet.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan transisi step i: K_i = (K_(i-1) · Sensor_transisi + K_i) · (NOT K_(i+1)) (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk N langkah urutan, siapkan N buah relay berindikator LED status.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika silinder berhenti di langkah 3 dan hanya LED K2 yang menyala, teknisi segera tahu sensor batas akhir langkah 2 belum mengirim sinyal. Latihan: sebutkan syarat listrik yang harus dipenuhi agar K4 mati saat K1 mulai kembali.</p>
  <h4>Batas Cakupan</h4><p>Sangat populer untuk sistem panel non-PLC hingga 8 langkah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pola pikir pemrograman SFC/Graphcet pada PLC Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemutus langkah berikutnya (NOT K_(i+1)) sehingga seluruh relay menyala bersamaan sampai ujung siklus.</p>
  </details>
  <details>
  <summary><h3>11.5 Integrasi Pengulangan Langkah (A+ B+ A− B+ A− B−)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menangani gerakan silinder yang mengulang langkahnya dua kali dalam satu siklus produksi menggunakan relay memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani gerakan silinder yang mengulang langkahnya dua kali dalam satu siklus produksi menggunakan relay memori.</p>
  <h4>Poin bahasan</h4><p>Kadang sebuah silinder pendorong harus maju dan mundur dua kali sebelum siklus selesai. Dengan metode step-chain, setiap kemunculan gerak A+ mendapat relay langkah tersendiri sehingga tidak ada ambiguitas sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan nomor langkah membebaskan ketergantungan pada identitas huruf silinder yang berulang (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua kemunculan A+ dipicu dari dua relay berbeda (mis. K1 dan K3) lewat kontak paralel ke solenoid 1M1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin cetak dua kali tekan, K1 dan K3 sama-sama dihubungkan paralel (OR) menuju koil penekan 1M1 sementara K2 dan K4 menuju koil 1M2. Latihan: mengapa sensor 1S2 perlu diberi syarat K1 atau K3 agar tidak memicu langkah yang salah?</p>
  <h4>Batas Cakupan</h4><p>Solusi elektrikal elegan untuk siklus multi-aksi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kontrol logika relay murni sebelum masuk antarmuka PLC.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan satu sensor batas langsung ke dua cabang koil berbeda tanpa gerbang relay langkah.</p>
  </details>
  <details>
  <summary><h3>11.6 Kontrol Multi-Silinder dengan Timer Transisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyisipkan waktu tunda jeda proses di antara dua langkah kerja dalam rangkaian step-chain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyisipkan waktu tunda jeda proses di antara dua langkah kerja dalam rangkaian step-chain.</p>
  <h4>Poin bahasan</h4><p>Jika di antara langkah B+ dan B− dibutuhkan pemanasan selama 5 s, sebuah timer ON-delay KT1 diaktifkan oleh relay langkah B+. Begitu 5 s tercapai, kontak KT1 bertindak layaknya sensor batas untuk melompat ke langkah B−.</p>
  <h4>Definisi &amp; notasi</h4><p>Timer terintegrasi dalam rantai langkah menggantikan syarat sensor posisi mekanis (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat transisi langkah berikutnya = K_aktif · KT_done.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengepresan laminasi panas, K2 menyalakan pemanas dan timer 5,0 s; kontak KT1 lalu memicu K3 agar plat atas terangkat otomatis. Latihan: apa keuntungan memakai timer di dalam step-chain dibanding timer terpisah di ujung silinder?</p>
  <h4>Batas Cakupan</h4><p>Integrasi jeda proses standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan timer Bab 7 pada sistem berurutan.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan koil timer ke sumber daya kontinu sehingga selalu menyala di luar langkah tujuannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Antarmuka Sinyal ke PLC dan Pemetaan I/O Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyambungan fisik sensor proximity dan solenoid elektro-pneumatik menuju modul input dan output PLC.</p>
  <details>
  <summary><h3>12.1 Arsitektur Modul Digital Input (DI) dan Digital Output (DO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami peran isolasi optocoupler di dalam modul PLC dalam melindungi prosesor dari lonjakan tegangan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran isolasi optocoupler di dalam modul PLC dalam melindungi prosesor dari lonjakan tegangan lapangan.</p>
  <h4>Poin bahasan</h4><p>PLC menggantikan rangkaian relay kabel dengan logika perangkat lunak. Modul Digital Input menerima sinyal 24 VDC dari sakelar/sensor, sedangkan Modul Digital Output menggerakkan koil solenoid atau lampu indikator.</p>
  <h4>Definisi &amp; notasi</h4><p>Optocoupler di dalam kartu DI/DO menerjemahkan sinyal lewat berkas cahaya guna menjaga isolasi galvanis (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus tipikal satu kanal DI 24 VDC sekitar 4–8 mA; batas arus DO transistor sekitar 0,5 A per titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor proximity PNP cukup menyediakan 200 mA untuk memicu puluhan input PLC yang hanya menarik masing-masing 5 mA. Latihan: sebutkan risiko menghubungkan solenoid 2 A langsung ke kanal DO transistor berkapasitas 0,5 A.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada antarmuka perangkat keras I/O; pemrograman bahasa PLC mendalam ada di rumpun PLC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sensor Bab 4–5 dengan kontroler modern.</p>
  <h4>Kesalahan umum</h4><p>Melupakan koneksi terminal common (COM / M) pada kartu input atau output PLC.</p>
  </details>
  <details>
  <summary><h3>12.2 Kesesuaian Sensor PNP/NPN terhadap Mode Sink/Source PLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan polaritas terminal common modul DI PLC selaras dengan tipe sensor di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan polaritas terminal common modul DI PLC selaras dengan tipe sensor di lapangan.</p>
  <h4>Poin bahasan</h4><p>Input PLC tipe Sink menerima arus masuk dari sensor sehingga wajib dihubungkan ke terminal common 0 VDC dan menerima sensor PNP. Input PLC tipe Source mengeluarkan arus sehingga dipasangkan dengan terminal common +24 VDC dan sensor NPN.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pencocokan mutlak: sensor PNP ↔ DI Sink (COM = 0 V); sensor NPN ↔ DI Source (COM = +24 V) (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sourcing Sensor (PNP) + Sinking Input (PLC) = Arus mengalir normal saat sensor ON.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika teknisi memasang sensor PNP pada input PLC yang common-nya masih terhubung ke +24 VDC, lampu LED input PLC tidak akan menyala walau sensor bekerja. Latihan: jelaskan tindakan perbaikan paling cepat tanpa mengganti kartu PLC bi-polar.</p>
  <h4>Batas Cakupan</h4><p>Pencocokan perangkat keras level I/O.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung materi polaritas Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan polaritas common per grup kanal pada kartu PLC campuran.</p>
  </details>
  <details>
  <summary><h3>12.3 Output PLC Tipe Relay vs Transistor (DC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih jenis kartu DO yang tepat berdasarkan kecepatan switching, jenis beban AC/DC, dan umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis kartu DO yang tepat berdasarkan kecepatan switching, jenis beban AC/DC, dan umur pakai.</p>
  <h4>Poin bahasan</h4><p>Output relay mampu mengalihkan beban AC maupun DC dengan arus lebih besar (hingga 2 A), namun memiliki umur kontak mekanis terbatas dan bunyi klik. Output transistor berumur hampir tak terbatas dan cepat, tetapi khusus beban DC.</p>
  <h4>Definisi &amp; notasi</h4><p>Rating umur kontak output relay berada di kisaran 10^5–10^6 siklus beban induktif (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mesin berkecepatan 60 siklus/min (86.400 siklus/hari), pilih DO transistor (solid-state).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika solenoid katup 5/2 diaktifkan 50.000 kali sehari, kontak DO relay akan aus dalam kurang dari sebulan, sedangkan DO transistor tetap awet bertahun-tahun. Latihan: sebutkan satu keunggulan DO relay dibanding DO transistor.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan hardware kartu output dasar.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan sistem solenoid Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai DO transistor DC untuk menyalakan langsung koil solenoid 220 VAC.</p>
  </details>
  <details>
  <summary><h3>12.4 Pemetaan Alamat I/O (I/O Allocation Table)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun tabel daftar alokasi alamat input/output sebelum proses pengawatan dan pemrograman dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel daftar alokasi alamat input/output sebelum proses pengawatan dan pemrograman dimulai.</p>
  <h4>Poin bahasan</h4><p>Tabel I/O mencatat kode perangkat lapangan, fungsi, alamat register PLC (mis. I0.0, Q0.0), jenis kontak fisik (NO/NC), dan nomor terminal panel. Tabel ini menjadi jembatan komunikasi antara teknisi kabel dan pemrogram.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi alamat I/O mencegah salah sambung antar grup sensor batas dan koil katup (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format baris: Alamat | Tag | Komponen | Tipe Sinyal | Fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: I0.0 | B_1S1 | Reed Silinder A | PNP NO | Deteksi posisi A mundur; Q0.0 | Y_1M1 | Solenoid 5/2 | 24 VDC | Perintah A maju. Latihan: tuliskan entri tabel untuk sensor maju silinder B dan solenoid mundurnya.</p>
  <h4>Batas Cakupan</h4><p>Tahap dokumentasi antarmuka; penulisan kode LD/FBD ada di rumpun PLC.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan uji titik I/O pada subbab 12.5.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kabel terlebih dahulu lalu membuat pemetaan alamat setelah mesin selesai dirakit.</p>
  </details>
  <details>
  <summary><h3>12.5 Prosedur Uji I/O (I/O Check) Sebelum Pengoperasian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi setiap sinyal sensor dan solenoid secara individual sebelum logika program diaktifkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi setiap sinyal sensor dan solenoid secara individual sebelum logika program diaktifkan.</p>
  <h4>Poin bahasan</h4><p>Uji I/O memverifikasi bahwa menekan sensor 1S1 benar-benar menyalakan LED alamat I0.0 di PLC, dan memaksa (force) Q0.0 benar-benar memajukan silinder A. Tahapan ini menghemat berjam-jam pencarian bug perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji titik-ke-titik (point-to-point check) memisahkan cacat pengawatan dari cacat logika program (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan: 1. Uji input satu per satu; 2. Uji output manual dengan tekanan udara rendah (2 bar); 3. Baru aktifkan program.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tahap force Q0.0, teknisi menemukan silinder B justru bergerak karena kabel Q0.0 dan Q0.1 tertukar di terminal blok. Latihan: mengapa tekanan udara harus diturunkan saat uji force output pertama kali?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi awal perangkat keras sebelum commissioning penuh.</p>
  <h4>Keterkaitan</h4><p>Mencegah insiden gerak tak terduga saat start-up Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan mode RUN otomatis setelah kabel selesai dipasang tanpa melewati uji I/O.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Safety Interlock Dasar: Two-Hand dan Guard Interlock</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengantar rangkaian pengaman elektro-pneumatik untuk kontrol dua tangan dan sakelar pelindung pintu.</p>
  <details>
  <summary><h3>13.1 Prinsip Dasar Two-Hand Control Elektrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan syarat pengamanan kedua tombol serentak dalam batas 0,5 s menggunakan relay pengaman khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat pengamanan kedua tombol serentak dalam batas 0,5 s menggunakan relay pengaman khusus.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari tombol Start biasa, kontrol dua tangan elektrik mewajibkan kedua tombol tekan NO/NC ditekan dalam selisih waktu maksimal 0,5 s dan terus ditahan selama langkah berbahaya berlangsung. Modul safety relay memantau status ini tanpa bergantung pada program PLC standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip sinkronisitas listrik mengacu pada standar ISO 13851 tipe IIIA–IIIC (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika |t_S1 - t_S2| lebih dari 0,5 s, output safety relay tetap terbuka dan menuntut kedua tombol dilepas penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator yang mencoba mengganjal tombol kiri dengan lakban tidak bisa memicu silinder press dengan tombol kanan karena relay mendeteksi ketiadaan perubahan status di saluran kiri. Latihan: mengapa modul safety relay khusus digunakan alih-alih timer PLC biasa?</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat pengantar elektro-pneumatik; perhitungan SIL/PL ISO 13849-1:2023 dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Setara elektrikal bagi blok anti-tie-down pneumatik Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua tombol NO seri biasa di program PLC standar sebagai pengganti sistem kontrol dua tangan.</p>
  </details>
  <details>
  <summary><h3>13.2 Guard/Door Interlock Switch Mekanis dan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan sakelar pengaman pintu untuk memutus daya solenoid katup saat pelindung mesin dibuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan sakelar pengaman pintu untuk memutus daya solenoid katup saat pelindung mesin dibuka.</p>
  <h4>Poin bahasan</h4><p>Pintu pelindung area kerja dilengkapi interlock switch tipe kunci mekanis atau sensor magnetik berkode. Ketika pintu dibuka, kontak NC sakelar membuka sehingga suplai +24 VDC menuju koil solenoid gerak berbahaya terputus.</p>
  <h4>Definisi &amp; notasi</h4><p>Sakelar pintu berkode mencegah manipulasi sederhana memakai magnet dapur biasa (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalur aman: +24 V → Kontak Guard_Interlock → Relay Pengaman → Suplai Umum Solenoid.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika teknisi membuka pintu akrilik mesin potong, relay pengaman segera memutus tegangan katup 5/2 sehingga silinder pisau kembali naik ke posisi aman. Latihan: sebutkan perbedaan antara guard switch tanpa kunci (non-locking) dan dengan kunci solenoid (guard locking).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep proteksi akses; penilaian risiko penuh merujuk Buku 22 dan K3.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pemutusan energi udara pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasang limit switch biasa tanpa kontak positive-opening pada pintu pelindung berbahaya.</p>
  </details>
  <details>
  <summary><h3>13.3 Konsep Katup Dump Elektro-Pneumatik saat Stop Darurat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memutus suplai udara dan membuang tekanan terperangkap segera ketika rangkaian E-stop diaktifkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus suplai udara dan membuang tekanan terperangkap segera ketika rangkaian E-stop diaktifkan.</p>
  <h4>Poin bahasan</h4><p>Memutus listrik solenoid saja tidak selalu membuang udara yang sudah terlanjur berada di dalam silinder. Katup 3/2 NC dump solenoid besar dipasang tepat setelah FRL sehingga saat daya E-stop terputus, jaringan utama segera kosong ke atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>De-energizing safe state memutus suplai energi listrik dan pneumatik sekaligus pada bahaya darurat (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman E-stop: koil dump valve harus berenergi agar udara masuk; saat E-stop ditekan, pegas membuang udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu tombol jamur E-stop ditekan, katup dump 3/2 NC kehilangan tegangan 24 VDC dan mengosongkan jalur udara bertekanan 6 bar dalam waktu di bawah 3 s. Latihan: jelaskan risiko jatuhnya benda kerja vertikal jika katup dump membuang udara tanpa rem batang.</p>
  <h4>Batas Cakupan</h4><p>Pengantar dasar pembuangan darurat; skema lengkap ISO 4414:2010 ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti fungsi dump valve mekanis Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup dump tipe NO sehingga saat kabel E-stop putus, tekanan udara tetap terhubung.</p>
  </details>
  <details>
  <summary><h3>13.4 Prinsip Positif-Guided Contacts pada Relay Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui alasan kontak NO dan NC pada relay pengaman terhubung secara mekanis kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui alasan kontak NO dan NC pada relay pengaman terhubung secara mekanis kaku.</p>
  <h4>Poin bahasan</h4><p>Relay biasa memungkinkan satu kontak NO lengket terbakar sementara kontak NC lainnya tetap berubah posisi. Pada relay keselamatan (force-guided), seluruh kontak terkunci mekanis pada satu batang sehingga kegagalan lengket langsung terdeteksi oleh rangkaian pemantau.</p>
  <h4>Definisi &amp; notasi</h4><p>Force-guided (positively driven) contacts mencegah kontak NO dan NC tertutup secara bersamaan pada saat gagal (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak aman minimum antar kontak gagal terukur untuk memicu fungsi kunci pemulihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kontak daya pemutus solenoid lengket, kontak umpan balik NC tidak bisa menutup sehingga sirkuit reset menolak menghidupkan mesin kembali. Latihan: sebutkan mengapa fitur ini penting bagi keandalan fungsi stop darurat.</p>
  <h4>Batas Cakupan</h4><p>Pengantar arsitektur komponen keselamatan dasar.</p>
  <h4>Keterkaitan</h4><p>Pelengkap penting bagi safety interlock Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengganti relay keselamatan rusak di panel dengan relay soket standar demi menghemat biaya.</p>
  </details>
  <details>
  <summary><h3>13.5 Batasan Program PLC Standar vs Rangkaian Hardwired</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan fungsi logika produksi yang boleh di PLC dari fungsi penghentian darurat yang wajib terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi logika produksi yang boleh di PLC dari fungsi penghentian darurat yang wajib terisolasi.</p>
  <h4>Poin bahasan</h4><p>PLC standar bisa mengalami crash memori atau output transistor tembus singkat. Oleh sebab itu, pada mesin konvensional tanpa safety PLC, pemutusan daya darurat dan interlock pintu wajib melewati rangkaian hardwired atau safety relay terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan domain keselamatan memastikan kegagalan perangkat lunak tidak membatalkan penghentian darurat (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar: sinyal E-stop wajib memutus sumber daya koil output secara fisik di luar kendali software.</p>
  <h4>Contoh &amp; latihan</h4><p>Sekalipun kode program PLC mengalami loop tak berujung, menekan tombol E-stop tetap memutus tegangan +24 V ke blok solenoid lewat kontaktor pengaman. Latihan: sebutkan satu cara PLC tetap dapat memantau status E-stop tanpa mengendalikannya.</p>
  <h4>Batas Cakupan</h4><p>Batas pengantar keselamatan elektro-pneumatik; arsitektur safety PLC dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup modul pengantar keselamatan listrik.</p>
  <h4>Kesalahan umum</h4><p>Menyambung tombol E-stop hanya ke satu pin input DI PLC tanpa memutus suplai fisik koil output.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Integrasi Sensor Tekanan dan Sakelar Vakum Elektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembacaan kondisi tekanan udara dan vakum sebagai syarat listrik dalam rangkaian otomatis.</p>
  <details>
  <summary><h3>14.1 Sakelar Tekanan (Pressure Switch) Mekanis vs Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih sakelar tekanan untuk memberi izin start hanya saat tekanan suplai sudah mencapai ambang kerja aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sakelar tekanan untuk memberi izin start hanya saat tekanan suplai sudah mencapai ambang kerja aman.</p>
  <h4>Poin bahasan</h4><p>Pressure switch mengubah nilai tekanan pneumatik menjadi sinyal listrik NO/NC. Versi mekanis memakai diafragma dan sekrup pegas, sedangkan versi elektronik menampilkan angka bar secara digital beserta fungsi histeresis terprogram.</p>
  <h4>Definisi &amp; notasi</h4><p>Sakelar tekanan kerja memutus rangkaian otomatis bila suplai pabrik jatuh di bawah ambang aman p_min (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan lazim: aktif pada 5,0 bar, padam kembali pada 4,5 bar (histeresis 0,5 bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan kompresor drop ke 4,0 bar karena beban puncak pabrik, kontak NC pressure switch mematikan siklus dan menyalakan lampu peringatan kuning agar kualitas penjepitan tetap terjaga. Latihan: apa akibatnya jika histeresis disetel 0,0 bar di sekitar tekanan kerja?</p>
  <h4>Batas Cakupan</h4><p>Sensor biner ON/OFF tekanan; kontrol loop tertutup analog di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menambah keandalan kualitas produk pada sistem otomatis.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin terus memproduksi dengan tekanan jatuh yang membuat silinder gagal menjepit sempurna.</p>
  </details>
  <details>
  <summary><h3>14.2 Pemakaian Sakelar Vakum pada Aplikasi Pick-and-Place</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan konfirmasi hisap vakum (vacuum switch) sebelum lengan pemindah mulai mengangkat beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan konfirmasi hisap vakum (vacuum switch) sebelum lengan pemindah mulai mengangkat beban.</p>
  <h4>Poin bahasan</h4><p>Dalam pemindahan pelat kaca atau karton memakai suction cup, perintah gerak naik hanya aman dijalankan bila vakum sudah benar-benar terbentuk. Vacuum switch membaca tekanan negatif (mis. −0,6 bar) lalu mengirim sinyal konfirmasi ke relay atau PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan vakum terukur dinyatakan dalam nilai negatif relatif terhadap atmosfer (mis. −60 kPa) (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aman angkat = Output_Vacuum_Switch (−60 kPa tercapai).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suction cup terlepas atau kardus sobek, tekanan tetap di sekitar 0 bar sehingga vacuum switch tidak aktif dan siklus langsung berhenti menyalakan alarm. Latihan: hitung gaya angkat teoritis suction cup berdiameter 50 mm pada vakum −60 kPa.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan sensor vakum dasar; perancangan ejektor Venturi mendalam ada di buku vakum.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata konversi sinyal pneumatik ke listrik pada otomasi.</p>
  <h4>Kesalahan umum</h4><p>Memakai timer tunda tetap 0,5 s tanpa vacuum switch sehingga barang sering jatuh saat cup aus.</p>
  </details>
  <details>
  <summary><h3>14.3 Penyetelan Histeresis dan Window Comparator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah sinyal berkedip cepat (chattering) saat tekanan berada di sekitar titik ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah sinyal berkedip cepat (chattering) saat tekanan berada di sekitar titik ambang.</p>
  <h4>Poin bahasan</h4><p>Sensor tekanan digital menyediakan pengaturan histeresis (selisih titik nyala dan mati) maupun mode jendela (window mode) yang aktif hanya bila tekanan berada di antara batas bawah dan batas atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis H = |p_ON - p_OFF| menstabilkan sinyal dari getaran gelombang tekanan saat katup berpindah (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Window mode aktif bila p_low &lt;= p_aktual &lt;= p_high.</p>
  <h4>Contoh &amp; latihan</h4><p>Penjepit plastik tipis membutuhkan tekanan dalam jendela 3,0–3,5 bar; di bawah 3,0 bar barang lepas, di atas 3,5 bar barang retak. Latihan: tentukan rentang histeresis aman untuk menjaga suplai 6,0 bar agar tidak sering berkedip.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi dasar sakelar tekanan digital.</p>
  <h4>Keterkaitan</h4><p>Mendukung stabilitas logika relay dan input PLC.</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar tekanan terlalu dekat dengan port buang katup yang tekanannya berdenyut keras.</p>
  </details>
  <details>
  <summary><h3>14.4 Integrasi Pengaman Tekanan Rendah pada Rangkaian Start</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun kabel interlock tekanan agar mesin menolak start apabila keran suplai udara masih tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kabel interlock tekanan agar mesin menolak start apabila keran suplai udara masih tertutup.</p>
  <h4>Poin bahasan</h4><p>Dengan memasang kontak NO dari pressure switch sumber secara seri di cabang tombol Start, mesin tidak akan menjalankan solenoid atau urutan timer tanpa keberadaan udara kerja. Ini mencegah kesalahan hitung counter kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock tekanan sumber memverifikasi kesiapan domain daya sebelum domain sinyal diizinkan berjalan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Izin_Jalan = Pressure_OK · Guard_OK · Start.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat shift pagi baru dibuka tetapi ball valve FRL lupa diputar, menekan tombol Start tidak menghasilkan respons sampai tekanan mencapai 5,0 bar. Latihan: sebutkan manfaat tambahan interlock ini bila ada kebocoran selang utama mendadak.</p>
  <h4>Batas Cakupan</h4><p>Praktik standar panel mesin elektro-pneumatik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi interlock keselamatan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kontak pressure switch hanya di lampu indikator tanpa memutus jalur kontrol siklus.</p>
  </details>
  <details>
  <summary><h3>14.5 Pengenalan Transduser Tekanan Analog (4–20 mA / 0–10 V)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali sinyal analog kontinu untuk pemantauan tren tekanan dan deteksi dini kebocoran lewat PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali sinyal analog kontinu untuk pemantauan tren tekanan dan deteksi dini kebocoran lewat PLC.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari sakelar biner, transduser analog mengirimkan sinyal proporsional seperti arus 4–20 mA untuk rentang 0–10 bar. Arus 4–20 mA unggul untuk jarak kabel jauh karena kebal jatuh tegangan dan kabel putus langsung terbaca sebagai 0 mA.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal 4–20 mA memiliki titik nol hidup (live zero) di 4 mA guna membedakan nilai 0 bar dari kabel putus (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_bar = ((I_mA - 4) / 16) · P_max_range.</p>
  <h4>Contoh &amp; latihan</h4><p>Transduser 0–10 bar yang mengirim arus 13,6 mA terbaca sebesar ((13,6 - 4)/16) x 10 = 6,0 bar. Latihan: hitung nilai tekanan untuk sinyal arus 10,4 mA pada rentang 0–10 bar.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan pembacaan sinyal analog dasar; kontrol PID tertutup tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemantauan energi pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai sinyal 0–10 V melalui kabel 30 m di dekat motor daya tinggi yang mudah terinduksi derau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terpadu: Stasiun Pemilah dan Pengepres Otomatis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan sensor, relay, timer, dan katup solenoid ke dalam satu rancangan stasiun kerja elektro-pneumatik utuh.</p>
  <details>
  <summary><h3>15.1 Spesifikasi Proses dan Tata Letak Aktuator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merumuskan alur kerja benda masuk, deteksi logam vs non-logam, penjepitan, dan pembuangan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan alur kerja benda masuk, deteksi logam vs non-logam, penjepitan, dan pembuangan otomatis.</p>
  <h4>Poin bahasan</h4><p>Stasiun menerima benda di rel gravitasi. Sensor induktif memilah benda logam untuk didorong silinder A menuju area cetak silinder B, sedangkan benda non-logam dibiarkan melintas atau dibuang silinder C.</p>
  <h4>Definisi &amp; notasi</h4><p>Perancangan terpadu dimulai dari diagram alir proses, tata letak fisik aktuator, dan batasan waktu siklus (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Target siklus: 3,5 s per benda kerja (kapasitas ~1.028 unit/jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder A (bore 32 mm, langkah 100 mm) mendorong benda; silinder B (bore 50 mm, langkah 60 mm) mengepres selama 1,2 s. Latihan: hitung gaya dorong efektif silinder B pada 6 bar (eta 0,88).</p>
  <h4>Batas Cakupan</h4><p>Contoh integrasi dua hingga tiga silinder tanpa pemrograman PLC kompleks.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1 hingga Bab 14 sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar kabel sebelum memastikan ruang langkah silinder A dan B bebas bertabrakan.</p>
  </details>
  <details>
  <summary><h3>15.2 Pemilihan Sensor dan Katup Berdasarkan Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun daftar komponen (BOM) meliputi sensor induktif, reed switch, dan katup 5/2 solenoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar komponen (BOM) meliputi sensor induktif, reed switch, dan katup 5/2 solenoid.</p>
  <h4>Poin bahasan</h4><p>Silinder A dan B memakai magnet piston dan reed/solid-state sensor di kedua ujungnya. Sensor induktif M12 flush dipasang di rel pemandu untuk membedakan benda logam aluminium maupun baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan sensor mempertimbangkan faktor koreksi material target non-feromagnetik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar inti: 1 sensor induktif PNP, 4 sensor posisi magnet, 2 katup 5/2 bistabil 24 VDC, 1 dump valve 3/2 NC.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengingat target logam campuran memuat aluminium (k_m 0,4), dipilih sensor S_n = 8 mm agar jarak deteksi 3 mm tetap tercapai stabil. Latihan: sebutkan mengapa katup 5/2 monostabil dipilih untuk katup dump suplai 3/2.</p>
  <h4>Batas Cakupan</h4><p>Penyusunan BOM fungsional; tidak membahas estimasi harga pasar.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan pemilihan sensor Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor induktif S_n = 2 mm untuk mendeteksi benda aluminium pada jarak celah 2 mm.</p>
  </details>
  <details>
  <summary><h3>15.3 Diagram Tangga Lengkap dengan Timer dan Interlock</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang rangkaian kontrol step-chain lengkap beserta timer tahan tekan 1,2 s dan lampu status.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian kontrol step-chain lengkap beserta timer tahan tekan 1,2 s dan lampu status.</p>
  <h4>Poin bahasan</h4><p>Ketika benda logam terdeteksi dan tombol Auto aktif, K1 mendorong A+ sampai 1S2, K2 menurunkan B+ sampai 2S2 sekaligus menyalakan timer 1,2 s, K3 mengangkat B− sampai 2S1, dan K4 menarik A− kembali ke 1S1.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap transisi dipagari interlock pintu tertutup dan konfirmasi tekanan suplai OK (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: A+ → B+ (tahan 1,2 s) → B− → A−.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan ini menarik B− terlebih dahulu sebelum A− kembali sehingga silinder A tidak menarik benda saat stempel B masih menempel di atas. Latihan: sebutkan akibat mekanis jika A− diperintahkan sebelum B−.</p>
  <h4>Batas Cakupan</h4><p>Contoh dokumentasi ladder ringkas untuk studi kasus.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode step-chain Bab 11 dan timer Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan proteksi pintu terbuka sehingga mesin tetap mengepres saat operator memperbaiki rel.</p>
  </details>
  <details>
  <summary><h3>15.4 Tata Letak Panel Kontrol dan Perhitungan Catu Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kapasitas SMPS 24 VDC, ukuran rel DIN, dan pemisahan terminal tegangan daya serta sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas SMPS 24 VDC, ukuran rel DIN, dan pemisahan terminal tegangan daya serta sensor.</p>
  <h4>Poin bahasan</h4><p>Menjumlahkan seluruh beban puncak: 4 solenoid (masing-masing 2,5 W), 5 relay (1 W), 5 sensor (0,5 W), dan 3 lampu LED (0,5 W) memberi beban total sekitar 19 W (0,8 A). Digunakan SMPS 24 VDC 2,5 A (60 W) agar margin dingin terjaga.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin catu daya minimal 30%–50% menjaga tegangan tetap stabil dan memperpanjang umur kapasitor SMPS (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total beban = 10 + 5 + 2,5 + 1,5 = 19 W; PSU terpilih 60 W (cadangan ~3x).</p>
  <h4>Contoh &amp; latihan</h4><p>Terminal blok dipisahkan menjadi tiga kelompok: distribusi +24 V, distribusi 0 V, serta kelompok I/O lapangan bertanda jelas. Latihan: hitung total arus jika dua solenoid tambahan 4 W ditambahkan ke panel.</p>
  <h4>Batas Cakupan</h4><p>Tata letak dasar boks panel kecil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan daya Bab 1 dan tata letak Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjejali boks panel sempit tanpa menyisakan ruang ventilasi bagi catu daya SMPS.</p>
  </details>
  <details>
  <summary><h3>15.5 Simulasi Alur Sinyal dan Pengujian Beban Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi skenario gagal (benda macet, tekanan turun, pintu dibuka) sebelum serah terima mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi skenario gagal (benda macet, tekanan turun, pintu dibuka) sebelum serah terima mesin.</p>
  <h4>Poin bahasan</h4><p>Pengujian tidak hanya mencoba siklus normal, melainkan sengaja menguji kondisi tidak normal: mencabut sementara selang udara, membuka pintu saat B+ turun, dan menahan benda logam di depan sensor induktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji skenario kegagalan (fault injection test) membuktikan interlock dan alarm bekerja sesuai rancangan (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib: normal cycle, single cycle, end-of-cycle stop, door open, low pressure, dan E-stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pintu dibuka di tengah langkah B+, solenoid segera mati dan tekanan suplai terbuang lewat dump valve tanpa melukai benda uji plastik. Latihan: sebutkan dua item yang wajib dicatat dalam berita acara uji coba.</p>
  <h4>Batas Cakupan</h4><p>Pengujian fungsional stasiun; prosedur commissioning formal ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan materi diagnosis gangguan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan stasiun selesai hanya setelah satu kali percobaan normal berhasil.</p>
  </details>
  <details>
  <summary><h3>15.6 Analisis Optimasi Waktu Siklus Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi langkah mana yang membatasi throughput dan cara mempercepat tanpa mengorbankan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi langkah mana yang membatasi throughput dan cara mempercepat tanpa mengorbankan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Dari total waktu siklus 3,5 s, langkah A+ dan A− memakan 1,4 s, B+ dan B− 0,9 s, serta dwell timer 1,2 s. Memasang quick exhaust pada port buang silinder A dan merampingkan langkah A menghemat 0,4 s sehingga kapasitas naik signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghapusan waktu tunda tak perlu (bottleneck analysis) menaikkan laju produksi tanpa menaikkan tekanan sumber (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitas baru = 3.600 / 3,1 = 1.161 unit/jam (kenaikan +13%).</p>
  <h4>Contoh &amp; latihan</h4><p>Mempercepat langkah non-proses (A+ dan A−) menjaga kualitas pengepresan karena waktu tahan dwell 1,2 s tetap utuh. Latihan: hitung kapasitas per jam jika dwell dapat dipersingkat menjadi 0,9 s.</p>
  <h4>Batas Cakupan</h4><p>Analisis siklus dasar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan quick exhaust Buku 10 dengan kontrol timer Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Memangkas waktu tahan tekan di bawah syarat proses hanya demi mengejar angka output.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Instalasi, Grounding, dan Persiapan Commissioning Elektro-Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum praktik pemasangan fisik kabel, sensor, dan pemeriksaan awal sebelum sistem dijalankan penuh.</p>
  <details>
  <summary><h3>16.1 Pemasangan Kabel Drag Chain untuk Bagian Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih kabel fleksibel dan radius tekuk yang tepat bagi sensor pada lengan atau carriage yang terus bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kabel fleksibel dan radius tekuk yang tepat bagi sensor pada lengan atau carriage yang terus bergerak.</p>
  <h4>Poin bahasan</h4><p>Kabel instalasi panel kaku akan retak tembaganya dalam beberapa minggu jika ditekuk bolak-balik di atas carriage bergerak. Gunakan kabel tipe continuous-flex dengan untaian halus serta rantai pelindung (drag chain).</p>
  <h4>Definisi &amp; notasi</h4><p>Radius tekuk kabel fleksibel di dalam drag chain umumnya 7,5 hingga 10 kali diameter luar kabel (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan isi drag chain: maksimal 60% kapasitas penampang dalam agar kabel bebas bergeser.</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel sensor M8 4 mm yang melintas jutaan kali di atas rel rodless harus diberi kelonggaran regangan (strain relief) di kedua ujung rantai. Latihan: sebutkan gejala khas tembaga putus di dalam isolasi kabel bergerak.</p>
  <h4>Batas Cakupan</h4><p>Praktik instalasi lokal mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan routing Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengikat erat kabel dengan cable tie di dalam lengkungan drag chain sehingga tidak bisa menekuk bebas.</p>
  </details>
  <details>
  <summary><h3>16.2 Pemeriksaan Kontinuitas dan Tahanan Isolasi Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan multimeter sebelum listrik dinyalakan untuk mendeteksi hubung singkat atau salah sambung polaritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan multimeter sebelum listrik dinyalakan untuk mendeteksi hubung singkat atau salah sambung polaritas.</p>
  <h4>Poin bahasan</h4><p>Sebelum menyambungkan MCB utama 24 VDC, ukur resistansi antara rel +24 V dan 0 V. Nilai mendekati nol ohm menandakan adanya hubung singkat kawat atau dioda flyback terbalik yang akan langsung menjatuhkan catu daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji dingin (cold check) menemukan kesalahan pengawatan fatal tanpa risiko kerusakan komponen elektronik (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji dingin: periksa kontinuitas jalur 0 V, jalur +24 V, serta isolasi terhadap rangka logam (PE).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran 0,2 Ohm antara +24 V dan 0 V segera mengarahkan teknisi memeriksa konektor solenoid 1M2 yang baru saja dipasang terbalik. Latihan: mengapa perangkat sensor elektronik harus dilepas sebelum uji megger tegangan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kelistrikan dasar panel 24 VDC.</p>
  <h4>Keterkaitan</h4><p>Menunjang keamanan start-up Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan daya panel baru sambil berharap proteksi MCB selalu cukup cepat menyelamatkan PLC.</p>
  </details>
  <details>
  <summary><h3>16.3 Penyetelan Posisi Sensor di Bawah Tekanan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memverifikasi titik aktif sensor posisi saat silinder benar-benar menyentuh ujung langkah mekanisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi titik aktif sensor posisi saat silinder benar-benar menyentuh ujung langkah mekanisnya.</p>
  <h4>Poin bahasan</h4><p>Penyetelan sensor tanpa beban kadang sedikit bergeser ketika silinder menabrak bantalan dengan kecepatan dan tekanan kerja sebenarnya. Pastikan lampu LED sensor tetap menyala kokoh selama piston berhenti di ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi dinamis memastikan durasi sinyal sensor cukup lama untuk dibaca oleh relay atau waktu scan PLC (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar zona deteksi ideal menempatkan posisi piston tepat di tengah antara titik nyala dan titik padam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika LED sensor 1S2 hanya berkedip saat piston memantul di stopper, geser sensor 2 mm mundur dan setel ulang baut bantalan ujung silinder. Latihan: sebutkan penyebab sinyal sensor tidak stabil meski posisinya sudah tepat.</p>
  <h4>Batas Cakupan</h4><p>Prosedur penyetelan lapangan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke dokumentasi serah terima Bab 16.5.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kedipan LED sejenak saat tes manual lambat sebagai tanda aman operasi cepat.</p>
  </details>
  <details>
  <summary><h3>16.4 Proteksi Lingkungan: Debu, Cipratan Air, dan Getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyesuaikan gland kabel, klem M12, dan kelas IP kotak panel terhadap kondisi ruang produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan gland kabel, klem M12, dan kelas IP kotak panel terhadap kondisi ruang produksi.</p>
  <h4>Poin bahasan</h4><p>Di area pemrosesan makanan atau bengkel bubut basah, kabut oli dan air pembersih dapat masuk ke konektor solenoid bila pengencang kabel longgar. Gunakan kabel gland karet dan susun jalur kabel dengan tekukan tetesan (drip loop).</p>
  <h4>Definisi &amp; notasi</h4><p>Drip loop mengarahkan air kondensasi menetes ke bawah sebelum mencapai mulut konektor atau gland panel (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang tutup pelindung debu pada port terminal soket atau konektor M12 yang belum terpakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuat lengkungan huruf U kecil pada kabel sebelum masuk ke kotak terminal sensor mencegah air merambat sepanjang kulit kabel. Latihan: tentukan rating IP minimum yang disarankan untuk area semprotan air pembersihan.</p>
  <h4>Batas Cakupan</h4><p>Praktik ketahanan lingkungan instalasi mesin.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan jangka panjang Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kabel dari sisi atas kotak panel tanpa gland kedap air di lingkungan lembap.</p>
  </details>
  <details>
  <summary><h3>16.5 Daftar Periksa Serah Terima Panel Elektro-Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyiapkan berkas dokumentasi lengkap agar tim pemeliharaan mudah merawat mesin di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan berkas dokumentasi lengkap agar tim pemeliharaan mudah merawat mesin di masa depan.</p>
  <h4>Poin bahasan</h4><p>Setiap panel yang selesai diuji harus menyerahkan diagram skematik pneumatik dan listrik terbaru, tabel alamat I/O, daftar suku cadang kritis (seal, solenoid, sensor), serta catatan nilai tekanan kerja dan setelan timer.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi as-built mutlak diperbarui jika terjadi modifikasi pengawatan selama uji coba (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berkas wajib: 1. Skema udara &amp; listrik final; 2. Tabel I/O; 3. Manual komponen; 4. Lembar hasil uji interlock.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan salinan diagram tahan air tersimpan di dalam saku pintu panel, teknisi shift malam dapat melacak kabel 114 dalam hitungan menit. Latihan: sebutkan dua alasan mengapa setelan awal timer harus dicatat tertulis.</p>
  <h4>Batas Cakupan</h4><p>Administrasi dasar sebelum transisi perawatan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke manajemen commissioning lengkap di Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan mesin produksi dengan coretan pensil sketsa lama yang tidak sesuai kondisi akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Diagnosis Terstruktur Rangkaian Elektro-Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pemisahan cepat antara kerusakan listrik, sensor, koil solenoid, atau mekanis pneumatik.</p>
  <details>
  <summary><h3>17.1 Aturan Emas Pemisahan Domain: Listrik vs Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan tombol manual override dan LED konektor solenoid untuk membelah area pencarian masalah menjadi dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tombol manual override dan LED konektor solenoid untuk membelah area pencarian masalah menjadi dua.</p>
  <h4>Poin bahasan</h4><p>Langkah pertama saat silinder diam adalah melihat LED konektor solenoid dan menekan manual override. Teknik sederhana ini dalam 10 detik langsung memastikan apakah kesalahan berada di sisi kontrol listrik atau di sisi katup/silinder pneumatik.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode bagi-dua (half-split troubleshooting) memangkas waktu pelacakan gangguan secara eksponensial (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>LED OFF → cek listrik/sensor/relay; LED ON tapi diam → tekan override (gerak = koil/inti macet; diam = udara/mekanis).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat silinder A menolak maju, lampu konektor 1M1 ternyata menyala terang; teknisi menekan tombol override biru dan silinder langsung maju, sehingga kerusakan pasti terletak pada koil 1M1 putus atau inti pilot kotor. Latihan: apa kesimpulan jika LED padam dan override menggerakkan silinder?</p>
  <h4>Batas Cakupan</h4><p>Metode diagnostik praktis lapangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh ilmu diagnostik Buku 10 dan Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Membongkar silinder atau katup saat masalah sebenarnya hanya kabel sensor yang terputus.</p>
  </details>
  <details>
  <summary><h3>17.2 Pemeriksaan Tegangan Multimeter dan Drop Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur tegangan suplai 24 VDC di terminal sensor dan solenoid saat beban aktif untuk mendeteksi sambungan longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tegangan suplai 24 VDC di terminal sensor dan solenoid saat beban aktif untuk mendeteksi sambungan longgar.</p>
  <h4>Poin bahasan</h4><p>Pengukuran tanpa beban sering menampilkan angka normal 24,0 V walaupun ada baut terminal berkarat. Ukur tegangan saat beban solenoid mencoba aktif; penurunan drastis menandakan resistansi sambungan tinggi atau catu daya kelebihan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Ohm V_drop = I · R_kontak menjelaskan mengapa terminal longgar tampak normal saat arus nol (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria sehat: V_beban berada di kisaran 21,6 V hingga 26,4 V (toleransi +-10% dari 24 VDC).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat relay K1 menarik, tegangan di rel 24 V anjlok ke 16 V karena ada hubung singkat parsial pada salah satu kabel sensor yang memicu proteksi arus catu daya. Latihan: apa arti pembacaan tegangan 0 V di antara A1 dan A2 saat LED output PLC menyala?</p>
  <h4>Batas Cakupan</h4><p>Teknik pengukuran dasar teknisi panel.</p>
  <h4>Keterkaitan</h4><p>Terkait perhitungan kabel Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur tegangan hanya pada terminal keluar SMPS tanpa memeriksa terminal langsung di ujung solenoid.</p>
  </details>
  <details>
  <summary><h3>17.3 Diagnostik Kerusakan Sensor Proximity dan Reed Switch</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan sensor mati, posisi magnet bergeser, dan kabel putus di dalam isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensor mati, posisi magnet bergeser, dan kabel putus di dalam isolasi.</p>
  <h4>Poin bahasan</h4><p>Apabila LED indikator sensor tidak menyala saat target logam sudah menempel, periksa terlebih dahulu tegangan +24 V dan 0 V di soket kabel cokelat dan biru. Jika tegangan normal tetapi LED tetap mati saat logam didekatkan, sensor rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji fungsi sensor 3-kawat selalu memverifikasi daya suplai (BN–BU) sebelum menilai sinyal keluaran (BK) (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sensor PNP normal: LED ON → tegangan BK ke BU mendekati +24 V; LED OFF → mendekati 0 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor reed silinder, jika LED menyala tetapi input PLC tetap mati, periksa tegangan di kabel hitam; kabel mungkin putus tertekuk di dekat braket piston. Latihan: mengapa sensor induktif bisa selalu ON walaupun target logam sudah menjauh?</p>
  <h4>Batas Cakupan</h4><p>Pelacakan gangguan sensor biner standar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemahaman wiring Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sensor mahal tanpa memeriksa apakah braket penahan logam hanya bergeser 2 mm.</p>
  </details>
  <details>
  <summary><h3>17.4 Diagnosis Koil Solenoid Terbakar, Macet, dan Dengung AC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur tahanan kumparan (Ohm) guna memastikan koil putus, hubung singkat, atau sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tahanan kumparan (Ohm) guna memastikan koil putus, hubung singkat, atau sehat.</p>
  <h4>Poin bahasan</h4><p>Koil 24 VDC normal berdaya 2,5 W memiliki resistansi sekitar 230 Ohm. Pembacaan OL (tak hingga) berarti kawat lilitan putus, sedangkan nilai mendekati 0 Ohm menandakan isolasi lilitan leleh hubung singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan tahanan koil nominal memakai R = V^2 / P saat daya listrik panel diputus (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koil 24 VDC, 2,5 W: R_nom = 576 / 2,5 = 230,4 Ohm.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil ukur multimeter pada koil mati menunjukkan 4,2 Ohm (bukan 230 Ohm), sehingga dipastikan terjadi short circuit internal yang menjatuhkan sekering panel. Latihan: hitung tahanan normal koil 24 VDC berdaya 4 W.</p>
  <h4>Batas Cakupan</h4><p>Uji komponen lokal; penggulungan ulang koil tidak disarankan untuk katup kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan solenoid Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengukur resistansi koil ketika tegangan 24 VDC masih tersambung sehingga merusak multimeter.</p>
  </details>
  <details>
  <summary><h3>17.5 Diagnosis Gangguan Intermiten dan Interferensi EMI</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melacak kesalahan acak yang muncul hanya sesekali akibat kabel goyang, baut kendor, atau lonjakan induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak kesalahan acak yang muncul hanya sesekali akibat kabel goyang, baut kendor, atau lonjakan induktif.</p>
  <h4>Poin bahasan</h4><p>Gangguan intermiten paling sulit ditangkap karena mesin kembali normal saat teknisi datang. Periksa keberadaan dioda flyback pada solenoid DC, jarak kabel sensor dari inverter motor, serta goyangkan konektor perlahan saat memantau LED input.</p>
  <h4>Definisi &amp; notasi</h4><p>Surja listrik dari solenoid tanpa peredam atau kontaktor besar dapat menimbulkan pulsa transien palsu pada logika relay maupun PLC (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek EMI cepat: amati apakah gangguan selalu bertepatan dengan nyala-mati motor besar atau solenoid lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Counter produk melonjak 2 angka setiap kali konveyor utama berhenti karena kontaktor AC tidak memiliki RC snubber. Latihan: sebutkan dua langkah pencegahan paling efektif terhadap noise EMI di dalam panel.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan pelacakan noise panel dasar.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemisahan duct Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan program PLC rusak setiap kali terjadi gangguan acak yang tidak konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemeliharaan Preventif Sistem Elektro-Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun jadwal perawatan berkala agar komponen listrik, sensor, dan katup tetap awet serta bebas henti mendadak.</p>
  <details>
  <summary><h3>18.1 Pemeriksaan Visual dan Termal Panel Kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mendeteksi panas berlebih pada catu daya, relay, dan konektor solenoid sebelum memicu kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi panas berlebih pada catu daya, relay, dan konektor solenoid sebelum memicu kerusakan.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan berkala memakai termometer inframerah atau kamera termal mudah menangkap baut terminal kendor yang menimbulkan titik panas (hot spot). Debu yang menyumbat kisi ventilasi SMPS juga mempercepat penurunan umur elektronik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan temperatur operasi 10 C di atas batas desain umumnya memangkas separuh umur kapasitor elektrolitik SMPS (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi bulanan: bersihkan filter udara panel, cek warna gosong terminal, dan pastikan kipas pendingin berputar.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik panas 78 C pada terminal output 1M1 dibanding 32 C di terminal sekitarnya menandakan baut kendor yang wajib dikencangkan ulang. Latihan: mengapa debu konduktif logam sangat berbahaya bagi panel terbuka?</p>
  <h4>Batas Cakupan</h4><p>Perawatan panel dasar; kajian keandalan termografi pabrik ada di rumpun perawatan.</p>
  <h4>Keterkaitan</h4><p>Menunjang keandalan daya Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pintu boks panel terbuka terus-menerus selama shift produksi untuk &#x27;mendinginkan&#x27; komponen.</p>
  </details>
  <details>
  <summary><h3>18.2 Verifikasi Berkala Fungsi Safety Interlock dan E-Stop</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguji tombol berhenti darurat dan sakelar pintu secara terjadwal untuk memastikan perlindungan tetap bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tombol berhenti darurat dan sakelar pintu secara terjadwal untuk memastikan perlindungan tetap bekerja.</p>
  <h4>Poin bahasan</h4><p>Sakelar keselamatan yang jarang terpakai bisa mengalami kemacetan mekanis akibat debu atau korosi kontak. Uji fungsi periodik memastikan setiap pintu pelindung benar-benar memutus daya solenoid dan membuang udara saat dibuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji fungsional berkala (proof testing) memvalidasi ketersediaan fungsi pengaman di lantai produksi (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwal minimal: uji visual/fungsi E-stop mingguan; uji menyeluruh seluruh interlock pintu bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inspeksi bulanan ditemukan satu tuas pintu interlock aus sehingga pintu masih bisa dibuka 2 cm sebelum listrik terputus; sakelar segera diganti sebelum terjadi insiden. Latihan: sebutkan syarat pencatatan hasil uji fungsi keselamatan.</p>
  <h4>Batas Cakupan</h4><p>Praktik operasional dasar; ketentuan audit K3 resmi ada di Buku 12 dan K3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah menguji tombol E-stop selama bertahun-tahun karena takut mengganggu target produksi.</p>
  </details>
  <details>
  <summary><h3>18.3 Pengelolaan Suku Cadang Kritis Elektro-Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun daftar suku cadang cepat aus agar perbaikan kerusakan dapat selesai dalam satu shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar suku cadang cepat aus agar perbaikan kerusakan dapat selesai dalam satu shift.</p>
  <h4>Poin bahasan</h4><p>Menyimpan cadangan seluruh jenis mesin memang mahal, tetapi komponen kritis dengan waktu tunggu lama seperti sensor induktif khusus, koil solenoid 24 VDC, dan relay keselamatan wajib tersedia dalam jumlah kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan suku cadang mempertimbangkan frekuensi kegagalan dan dampak waktu henti (downtime cost) (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar stok minimal: sensor proximity tiap tipe, koil solenoid cadangan, relay soket 24 VDC, sekering kaca, dan konektor DIN.</p>
  <h4>Contoh &amp; latihan</h4><p>Stok dua buah koil 24 VDC dan satu buah SMPS cadangan menyelamatkan lini produksi dari henti total dua hari saat terjadi lonjakan tegangan petir. Latihan: sebutkan risiko menyimpan suku cadang karet/seal terlalu lama di gudang panas.</p>
  <h4>Batas Cakupan</h4><p>Manajemen stok bengkel ringkas.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan preventive Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memesan sensor proximity tipe khusus saat mesin sudah terlanjur berhenti beroperasi.</p>
  </details>
  <details>
  <summary><h3>18.4 Pencatatan Riwayat Gangguan (Logbook Pemeliharaan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis pola kegagalan berulang memakai catatan tanggal, gejala, akar masalah, dan tindakan koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pola kegagalan berulang memakai catatan tanggal, gejala, akar masalah, dan tindakan koreksi.</p>
  <h4>Poin bahasan</h4><p>Tanpa catatan gangguan, teknisi shift berbeda akan terus mengganti koil atau sensor yang sama tanpa mengetahui adanya akar masalah getaran atau air di pipa. Logbook membuka tren kerusakan tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis tren kegagalan berulang mengarahkan tindakan korektif permanen bukan sekadar tambal sulam (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi logbook: Tanggal | Mesin | Gejala | Akar Masalah | Komponen Diganti | Waktu Henti.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan menunjukkan reed switch 1S2 sudah diganti tiga kali dalam dua bulan; investigasi menemukan baut dudukan silinder kendor memicu getaran berat. Latihan: mengapa mencatat jam henti mesin penting untuk keputusan peremajaan?</p>
  <h4>Batas Cakupan</h4><p>Pencatatan perawatan tingkat praktis.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju pemeliharaan sistematis Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Membuang tiket kerusakan tanpa mencatat apakah akar penyebabnya benar-benar selesai.</p>
  </details>
  <details>
  <summary><h3>18.5 Kalibrasi dan Verifikasi Ulang Sensor Tekanan serta Timer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan pembacaan angka tekanan digital dan waktu tahan proses tetap sesuai toleransi kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembacaan angka tekanan digital dan waktu tahan proses tetap sesuai toleransi kualitas.</p>
  <h4>Poin bahasan</h4><p>Sensor tekanan digital dapat mengalami pergeseran nol (zero drift) akibat ribuan siklus kejut tekanan. Pemeriksaan berkala terhadap manometer acuan memastikan ambang interlock tekanan tetap akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero drift adalah pergeseran pembacaan keluaran sensor pada kondisi tekanan atmosfer 0 bar (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: buang tekanan hingga 0 bar gauge → pastikan tampilan sensor membaca 0,00 bar (lakukan zeroing bila melenceng).</p>
  <h4>Contoh &amp; latihan</h4><p>Transduser yang bergeser +0,3 bar membuat interlock tekanan meloloskan suplai 4,7 bar padahal mesin mengira masih 5,0 bar. Latihan: sebutkan pengaruh pergeseran waktu timer +0,4 s pada proses pengepresan panas.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi rutin dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sensor analog Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang batas alarm tanpa pernah memverifikasi apakah sensor membacanya benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Efisiensi Energi dan Pengurangan Konsumsi Daya Kontrol</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi praktis menghemat energi listrik solenoid dan meminimalkan udara terbuang pada mesin otomatis.</p>
  <details>
  <summary><h3>19.1 Penghematan Daya Koil dengan Solenoid Berdaya Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih katup pilot-operated modern berdaya 1 W hingga 1,5 W dibanding model lama 4–6 W.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih katup pilot-operated modern berdaya 1 W hingga 1,5 W dibanding model lama 4–6 W.</p>
  <h4>Poin bahasan</h4><p>Pada pabrik dengan ratusan katup solenoid yang menyala bergantian 24 jam, pemakaian daya koil menjadi beban listrik dan panas panel yang cukup terasa. Koil hemat daya juga menekan temperatur ruang panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan daya koil menurunkan kenaikan temperatur internal panel ΔT proporsional terhadap disipasi panas (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_hemat = N_koil · (P_lama - P_baru) · jam_aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti 40 koil 4 W dengan koil 1,5 W yang aktif 50% waktu selama 6.000 jam/tahun menghemat 300 kWh/tahun sekaligus mendinginkan panel. Latihan: hitung penghematan panas dalam Watt jika 20 koil aktif terus-menerus.</p>
  <h4>Batas Cakupan</h4><p>Efisiensi tingkat komponen kontrol.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan katup Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai solenoid direct-acting besar padahal versi pilot hemat energi sudah mencukupi.</p>
  </details>
  <details>
  <summary><h3>19.2 Mematikan Udara Suplai Saat Mode Standby (Auto Shut-Off)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan timer idle di panel untuk menutup katup suplai utama mesin ketika tidak ada produk masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan timer idle di panel untuk menutup katup suplai utama mesin ketika tidak ada produk masuk.</p>
  <h4>Poin bahasan</h4><p>Jika mesin otomatis berhenti menunggu pasokan bahan selama 15 menit, kebocoran kecil pada fitting dan katup tetap menguras udara kompresor. Timer idle memutus dump/isolasi valve otomatis setelah batas waktu tanpa aktivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan jam bertekanan (pressurized idle hours) langsung memangkas energi bocor kompresor (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat auto-shutoff: t_idle &gt;= 10–15 menit dan semua silinder berada di posisi aman parkir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini dengan jam istirahat dan tunggu bahan 3 jam per hari, pemutusan udara standby memangkas kehilangan bocor harian hampir 15%–20%. Latihan: hal apa yang wajib diperiksa sebelum mematikan udara otomatis pada mesin vertikal?</p>
  <h4>Batas Cakupan</h4><p>Otomasi hemat energi tingkat mesin.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan fungsi auto dump valve Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memutus suplai udara otomatis saat mesin masih menjepit benda kerja berbahaya.</p>
  </details>
  <details>
  <summary><h3>19.3 Sensor Deteksi Aliran Udara dan Kebocoran Cabang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan flow switch elektronik untuk mendeteksi anomali pemakaian udara akibat selang robek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan flow switch elektronik untuk mendeteksi anomali pemakaian udara akibat selang robek.</p>
  <h4>Poin bahasan</h4><p>Alat ukur aliran elektronik di cabang suplai utama mesin dapat memberi peringatan dini apabila pemakaian udara tiba-tiba melonjak saat mesin dalam kondisi diam. Ini membantu tim perawatan bertindak sebelum tekanan pabrik drop.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang aliran bocor idle Q_alarm ditetapkan sedikit di atas laju kebocoran dasar normal mesin (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alarm aktif jika (Mesin_Diam = 1) AND (Q_aktual lebih dari Q_alarm).</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran diam normal sebesar 15 NL/min yang mendadak melonjak ke 85 NL/min menandakan fitting lepas atau seal piston jebol di salah satu silinder. Latihan: sebutkan manfaat menggabungkan sensor aliran dengan lampu alarm panel.</p>
  <h4>Batas Cakupan</h4><p>Pemantauan dasar tingkat mesin; audit pabrik menyeluruh ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke efisiensi sistem daya fluida.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan kebocoran selang baru hanya karena kompresor masih sanggup menopangnya.</p>
  </details>
  <details>
  <summary><h3>19.4 Pemakaian Katup Bistabil vs Monostabil Ditinjau dari Daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan pemakaian listrik antara mempertahankan sinyal koil monostabil dengan pulsa sesaat bistabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pemakaian listrik antara mempertahankan sinyal koil monostabil dengan pulsa sesaat bistabil.</p>
  <h4>Poin bahasan</h4><p>Katup 5/2 monostabil wajib terus dialiri listrik selama silinder berada di posisi maju. Katup bistabil hanya membutuhkan pulsa listrik singkat untuk pindah sehingga menghemat daya listrik dan panas koil pada langkah tahan lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gerak pulsa bistabil E = P · t_pulsa sangat kecil dibanding energi kontinu monostabil (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_mono = P · t_tahan; E_bi = P · t_pulsa (mis. 0,2 s).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk silinder penjepit yang menahan selama 60 s tiap siklus, koil monostabil 3 W memakai 180 J sedangkan bistabil dengan pulsa 0,2 s hanya 0,6 J. Latihan: sebutkan satu keunggulan keselamatan monostabil yang membuat ia tetap sering dipilih meski lebih boros listrik.</p>
  <h4>Batas Cakupan</h4><p>Pertimbangan kompromi energi vs perilaku fail-safe.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih bistabil demi hemat listrik pada aplikasi yang mewajibkan kembali otomatis saat listrik padam.</p>
  </details>
  <details>
  <summary><h3>19.5 Evaluasi Total Biaya Siklus Hidup (TCO) Sistem Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa biaya energi listrik dan udara terkompresi jauh melampaui harga pembelian awal katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa biaya energi listrik dan udara terkompresi jauh melampaui harga pembelian awal katup.</p>
  <h4>Poin bahasan</h4><p>Dalam umur operasi mesin 5–10 tahun, harga komponen sensor dan solenoid biasanya hanya porsi kecil dari biaya total. Kebocoran udara, waktu henti perbaikan, dan konsumsi listrik mendominasi total biaya kepemilikan.</p>
  <h4>Definisi &amp; notasi</h4><p>TCO = Biaya Beli + Biaya Instalasi + Biaya Energi + Biaya Downtime/Perawatan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus penghematan terbesar berasal dari keandalan sensor, kemudahan pelacakan, dan pengurangan bocor udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Membeli konektor kedap air berkualitas lebih tinggi menambah biaya awal sedikit namun mencegah dua kali henti lini bernilai besar akibat air masuk. Latihan: sebutkan tiga parameter utama yang memperbesar biaya downtime mesin otomatis.</p>
  <h4>Batas Cakupan</h4><p>Perspektif ekonomi teknik ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan wawasan pengambilan keputusan ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen termurah tanpa mempertimbangkan keawetan dan ketersediaan suku cadang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Ringkasan Integrasi dan Jembatan ke Sistem Otomasi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan batas kompetensi elektro-pneumatik dasar dan memetakan arah lanjutan ke PLC, keselamatan ISO, dan robotika.</p>
  <details>
  <summary><h3>20.1 Matriks Perbandingan Pneumatik Murni vs Elektro-Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan keunggulan waktu respons, fleksibilitas modifikasi, biaya, dan batas penggunaan kedua teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan waktu respons, fleksibilitas modifikasi, biaya, dan batas penggunaan kedua teknologi.</p>
  <h4>Poin bahasan</h4><p>Pneumatik murni tetap ideal untuk mesin sederhana di lingkungan mudah terbakar (ATEX) tanpa sumber listrik. Elektro-pneumatik menjadi pilihan utama ketika jarak sinyal jauh, urutan langkah banyak, atau perlu integrasi sensor dan PLC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan teknologi menimbang jarak transmisi sinyal, kompleksitas urutan, dan lingkungan bahaya ledakan (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhana/zona ledakan → Pneumatik murni; Multi-silinder/jarak jauh → Elektro-pneumatik / PLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun 1 silinder pemotong di area uap pelarut cat lebih aman memakai pneumatik murni, sedangkan lini 6 silinder berurutan memakai elektro-pneumatik PLC. Latihan: sebutkan dua alasan mengapa modifikasi urutan lebih mudah pada sistem elektro-pneumatik.</p>
  <h4>Batas Cakupan</h4><p>Sintesis perbandingan dari Buku 10 dan Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian perbandingan dasar daya fluida.</p>
  <h4>Kesalahan umum</h4><p>Memasang solenoid non-ATEX biasa di ruangan berisi gas mudah meledak.</p>
  </details>
  <details>
  <summary><h3>20.2 Kapan Beralih dari Panel Relay ke PLC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan ambang kompleksitas jumlah I/O, timer, dan kebutuhan diagnosa untuk transisi ke kontroler PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ambang kompleksitas jumlah I/O, timer, dan kebutuhan diagnosa untuk transisi ke kontroler PLC.</p>
  <h4>Poin bahasan</h4><p>Saat jumlah relay, timer, dan interlock melebihi sekitar 8–10 unit, biaya perakitan kabel dan kesulitan pelacakan gangguan mulai melampaui harga sebuah micro-PLC modern. PLC memungkinkan perubahan urutan lewat laptop tanpa melepas kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas titik impas (crossover point) antara logika relay dan PLC makin turun seiring murahnya micro-PLC (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pindah ke PLC: &gt;= 12 titik I/O, butuh modifikasi urutan rutin, atau perlu komunikasi data/SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan satu langkah jeda dan satu penghitung otomatis pada mesin PLC cukup mengubah beberapa baris program tanpa membeli relay timer tambahan atau melubangi panel. Latihan: sebutkan satu kondisi saat panel relay masih lebih praktis daripada PLC.</p>
  <h4>Batas Cakupan</h4><p>Jembatan konseptual menuju rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan merakit 35 relay dan 10 timer fisik di dalam panel besar untuk tugas yang terus berubah.</p>
  </details>
  <details>
  <summary><h3>20.3 Pengenalan Bus Komunikasi Katup (Valve Island / Fieldbus)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal blok manifold katup modern yang terhubung ke PLC lewat satu kabel jaringan komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal blok manifold katup modern yang terhubung ke PLC lewat satu kabel jaringan komunikasi.</p>
  <h4>Poin bahasan</h4><p>Valve island modern mengemas 8 hingga 32 katup solenoid dalam satu blok terintegrasi dengan konektor komunikasi seperti IO-Link, PROFINET, atau EtherNet/IP. Ini memangkas drastis jumlah kawat dan waktu pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka fieldbus menggantikan bundel kabel paralel I/O dengan transmisi data digital serial (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaat utama: 1 kabel data + 1 kabel daya menggantikan puluhan kabel individual menuju tiap solenoid.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini perakitan panjang dengan 16 katup, valve island IO-Link menghemat ratusan meter kabel dan sekaligus mengirimkan status diagnostik arus koil putus ke PLC. Latihan: sebutkan tantangan baru saat beralih dari kabel paralel ke jaringan fieldbus.</p>
  <h4>Batas Cakupan</h4><p>Pengantar arah perkembangan teknologi; konfigurasi protokol ada di rumpun PLC/SCADA.</p>
  <h4>Keterkaitan</h4><p>Evolusi lanjut dari manifold konvensional Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang valve island di area tanpa perlindungan IP yang sesuai untuk debu atau percikan.</p>
  </details>
  <details>
  <summary><h3>20.4 Kesiapan Transisi ke Keselamatan Mesin ISO 4413/4414</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi batas cakupan elektro-pneumatik dasar sebelum mendalami standar keselamatan dan LOTO di Buku 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas cakupan elektro-pneumatik dasar sebelum mendalami standar keselamatan dan LOTO di Buku 12.</p>
  <h4>Poin bahasan</h4><p>Rangkaian interlock dan E-stop dasar yang dipelajari pada buku ini adalah fondasi fungsional. Penerapan formal aturan keselamatan daya fluida ISO 4413/4414, pembuangan energi tersimpan akumulator/receiver, serta LOTO dikupas penuh di Buku 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar keselamatan daya fluida mensyaratkan perlindungan teknis dan prosedural menyeluruh terhadap energi tersimpan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta lanjut: Buku 12 (ISO 4413/4414, LOTO, Troubleshooting) dan Buku 22 (SIL/PL ISO 13849-1:2023).</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap kali merancang atau merawat sistem yang memakai tangki udara atau akumulator besar, ikuti prosedur isolasi energi tersimpan pada Buku 12. Latihan: sebutkan tiga hal dari buku ini yang harus diverifikasi ulang saat audit keselamatan.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas cakupan antar buku di dalam seri.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemahaman interlock dasar Bab 13 sudah menggantikan analisis risiko keselamatan ISO 13849-1:2023.</p>
  </details>
  <details>
  <summary><h3>20.5 Evaluasi Akhir Mandiri Rangkaian Elektro-Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun checklist kompetensi integrasi sebelum teknisi atau pelajar melangkah ke proyek otomasi pabrik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist kompetensi integrasi sebelum teknisi atau pelajar melangkah ke proyek otomasi pabrik nyata.</p>
  <h4>Poin bahasan</h4><p>Penguasaan elektro-pneumatik ditandai oleh kemampuan membaca skema ganda, memilih sensor PNP/NPN dengan tepat, menyusun ladder latching/interlock aman, menguji I/O PLC, dan melacak gangguan dengan metode bagi-dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompetensi menyeluruh menggabungkan pemahaman fisis aktuator, disiplin wiring, dan verifikasi terstruktur (Prede &amp; Scholz, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesiapan: 1. Gambar skema ganda; 2. Hitung beban SMPS; 3. Rakit A+ B+ A− B−; 4. Diagnostik kesalahan buatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam latihan ujian akhir, siswa diberi satu rangkaian dua silinder dengan dua kesalahan terselubung (satu kabel putus, satu sensor bergeser) untuk dipecahkan dalam 15 menit. Latihan: sebutkan bagian mana dari 20 bab ini yang paling relevan dengan proyek otomasi Anda.</p>
  <h4>Batas Cakupan</h4><p>Penutup evaluasi mandiri Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menutup alur belajar dari sakelar ke silinder dan menghubungkan ke Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung melanjutkan ke pemrograman robot tanpa menguasai dasar antarmuka sensor dan keselamatan daya fluida.</p>
  </details>
</details>
