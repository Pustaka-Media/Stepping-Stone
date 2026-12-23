<h1>Unit Tenaga Hidrolik: Reservoir, Filter, Pendingin, dan Akumulator</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Power pack / HPU (<em>hydraulic power unit</em>): reservoir hidrolik (ukuran 3–5× debit pompa, waktu tinggal, ekspansi termal, sekat <em>baffle</em>, lubang pengisi, breather pengering, pipa balik tercelup, drainase kasus terpisah, gelas duga, dan keran kuras); filtrasi hidrolik berbasis uji multi-lintasan ISO 16889 dan rasio beta (&beta;<sub>x</sub>), satuan &mu;m(c) terkalibrasi ISO 11171, penempatan filter hisap/tekan/balik/<em>off-line</em>, katup bypass, indikator penyumbatan (<em>clogging indicator</em>), filter duplex, serta prosedur pemeliharaan bersih; pengendalian temperatur, perhitungan beban panas dan pendingin alami tangki, penukar panas udara/oli dan air/oli (<em>shell-and-tube</em> serta <em>brazed plate</em>), katup air modulasi, dan pencegahan emulsi/kerak; akumulator hidrolik (<em>bladder</em>, <em>piston</em>, dan <em>diaphragm</em>), kewajiban nitrogen kering, perhitungan ukuran politropik/isotermal/adiabatik, blok pengaman ISO 4413, dan peredaman denyutan/energi darurat; serta perpipaan, selang, fitting, dan aturan perutean tingkat pengantar, pembilasan, komisioning, studi kasus terpadu 40 L/menit, dan pemeliharaan preventif HPU. Buku ini tidak membahas pemilihan kimia fluida dan analisis laboratorium kontaminasi ISO 4406 (milik Buku 07), tidak membahas desain dalaman pompa (milik Buku 03), tidak membahas desain bejana tekan penuh ASME/PED (di luar cakupan seri ini), dan tidak membahas instalasi pendinginan utilitas pabrik besar (milik rumpun Manajemen Energi dan Utilitas Pabrik).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>ISO 4413:2010.</strong> <em>Hydraulic fluid power — General rules and safety requirements for systems and their components.</em> Geneva: International Organization for Standardization. (Rujukan utama keselamatan HPU, isolasi energi tersimpan akumulator, perpipaan/selang, dan pelabelan.)</li>
  <li><strong>ISO 16889:2022 &amp; ISO 11171:2022.</strong> <em>Hydraulic fluid power — Filters — Multi-pass method for evaluating filtration performance / Calibration of automatic particle counters for liquids.</em> Geneva: International Organization for Standardization. (Rujukan primer rasio beta, efisiensi filtrasi, dan satuan &mu;m(c).)</li>
  <li><strong>ISO 8434-1/-3, ISO 6162 &amp; ISO 6164.</strong> <em>Metallic tube connections for fluid power and general use / Four-screw square-flange connections.</em> Geneva: International Organization for Standardization. (Rujukan konektor kerucut 24&deg;, ORFS, dan flensa tekan tinggi.)</li>
  <li><strong>Esposito, A. (2014).</strong> <em>Fluid Power with Applications</em> (Edisi ke-7, cetakan Pearson New International Edition dari edisi asli 2009, ISBN 978-1-292-02387-8). Harlow: Pearson Education. (Rujukan penunjang desain reservoir, neraca panas, pendingin, ukuran akumulator politropik, serta perpipaan hidrolik.)</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Unit Tenaga Hidrolik (HPU) dalam Sistem Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan fungsi power pack/HPU, empat tugas utama selain memompa oli, serta batas buku terhadap pompa, fluida, dan utilitas pabrik besar.</p>
  <details>
  <summary><h3>A. Empat tugas utama HPU di luar sekadar mengalirkan oli</h3></summary>
  <p><strong>Catatan:</strong> Mengapa unit tenaga hidrolik menentukan umur panjang seluruh komponen hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran HPU sebagai pusat penyimpanan, pengondisian suhu, penyaringan kontaminan, dan peredam kejut tekanan.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan dan pelepasan udara terjebak (reservoir); penyaringan partikel padat (filter); pengendalian beban panas (heat exchanger); peredaman denyutan dan penyimpanan energi darurat (akumulator).</p>
  <h4>Definisi &amp; notasi</h4><p>Hydraulic Power Unit (HPU) atau power pack adalah rakitan terpadu pembangkit dan pengkondisi fluida hidrolik yang mencakup reservoir, pompa/motor penggerak, filter, penukar panas, akumulator, serta instrumentasi keselamatan dasar. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi fungsi HPU: (1) periksa rasio kapasitas tangki terhadap debit pompa; (2) petakan lokasi setiap titik filtrasi; (3) hitung keseimbangan panas; (4) audit keberadaan perangkat energi tersimpan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press 160 bar dengan pompa 40 L/menit tetap gagal setelah 3 bulan bukan karena pompanya lemah, melainkan karena tangki hanya 40 L tanpa pendingin sehingga suhu oli melonjak melewati 75 derajat Celsius. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria empat tugas utama hpu di luar sekadar mengalirkan oli, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain dalaman pompa roda gigi/vane/piston (milik Buku 03) atau pemilihan aditif kimia fluida (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menyambung simbol HPU dari Buku 02 dan penggerak pompa dari Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap HPU hanyalah tangki kotak penyangga motor listrik sehingga mengabaikan ukuran pendingin dan akses pembersihan.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi ukuran HPU: mikro, standar industri, dan skid besar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan power pack kompak di bawah meja kerja dari unit terpusat multi-aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur HPU sesuai kapasitas daya motor, tekanan kerja, dan siklus tugas mesin.</p>
  <h4>Poin bahasan</h4><p>Power pack kompak (1 hingga 30 L, motor terintegrasi vertikal/horizontal); HPU industri standar (40 hingga 600 L, pelat atas datar atau L-shape); HPU terpusat multi-pompa (lebih dari 600 L, skid baja berpagar).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi HPU industri umumnya dikelompokkan berdasarkan volume tangki dan daya penggerak menjadi unit kompak (power pack), unit stasioner standar, dan skid terpusat berkapasitas besar. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menentukan kelas arsitektur: (1) hitung debit puncak dan tekanan maksimum sistem; (2) hitung volume tangki 3 sampai 5 kali debit pompa per menit; (3) pertimbangkan ruang lantai dan akses servis filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Penghitung pompa 40 L/menit memerlukan tangki 120 sampai 200 L (3 sampai 5 kali debit), menempatkannya pada kelas HPU industri standar berbentuk persegi panjang dengan pelat atas ber-flensa untuk pemeliharaan mudah. Latihan: identifikasi satu risiko kegagalan dominan pada topik klasifikasi ukuran hpu: mikro, standar industri, dan skid besar beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain struktur baja las rangka skid secara elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menentukan kebutuhan tata letak ruang servis pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang power pack mini bertangki 15 L pada mesin press kontinu yang membutuhkan pembuangan panas 3,5 kW.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka keselamatan ISO 4413:2010 untuk unit tenaga hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Prinsip utama agar HPU aman dioperasikan, diuji, dan dihentikan untuk perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan dasar keselamatan sistem hidrolik pada perakitan HPU, relief utama, dan energi tersimpan.</p>
  <h4>Poin bahasan</h4><p>Perlindungan tekanan lebih langsung di hilir pompa; isolasi dan pelepasan energi tersimpan akumulator; pelabelan komponen identik dengan diagram; perlindungan permukaan panas dan poros berputar.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 menetapkan persyaratan keselamatan umum untuk sistem hidrolik mesin industri, termasuk perlindungan terhadap tekanan berlebih, pengendalian energi tersimpan akumulator, serta penandaan komponen yang jelas untuk pemeliharaan. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit keselamatan dasar HPU: (1) pastikan tidak ada katup penutup di antara pompa dan relief utama; (2) pastikan akumulator memiliki blok isolasi-buang (shut-off dan bleed); (3) periksa pelindung kopling poros motor-pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat komisioning, pengawas menolak HPU karena katup buang manual akumulator tersembunyi di belakang panel logam tanpa akses cepat dan tanpa manometer pemasti tekanan 0 bar. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi hukum bejana tekan nasional atau inspeksi K3 administratif.</p>
  <h4>Keterkaitan</h4><p>Memperluas aturan keselamatan simbol akumulator dari Buku 02 Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan sakelar utama motor listrik otomatis mengosongkan tekanan berbahaya di dalam HPU berakumulator.</p>
  </details>
  <details>
  <summary><h3>D. Neraca daya dan sumber panas internal pada unit tenaga</h3></summary>
  <p><strong>Catatan:</strong> Ke mana perginya energi listrik motor yang tidak berubah menjadi kerja mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban panas total sistem dari daya masuk motor listrik dan efisiensi keseluruhan.</p>
  <h4>Poin bahasan</h4><p>P_hyd (kW) = (P_bar × Q_L/menit) / 600; P_in = P_hyd / η_total; Q_heat = P_in × (1 − η_total); penurunan tekanan melintasi relief dan katup aliran menjadi panas murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh kerugian energi akibat kebocoran internal, gesekan mekanis, dan penurunan tekanan di katup pada sistem hidrolik berubah menjadi panas yang menaikkan temperatur fluida apabila tidak dibuang oleh reservoir atau pendingin. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung cepat beban panas: (1) hitung daya hidrolik P_hyd = (P × Q) / 600; (2) bagi efisiensi sistem rata-rata (misal 0,75) untuk daya listrik masuk P_in; (3) kalikan selisihnya Q_heat = P_in − P_hyd.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem bertekanan 160 bar dan debit 40 L/menit, P_hyd = (160 × 40) / 600 = 10,67 kW. Dengan efisiensi total 0,75, daya masuk P_in = 14,22 kW dan beban panas internal mencapai 3,56 kW. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait neraca daya dan sumber panas internal pada unit tenaga pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung efisiensi rinci pompa individu (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung penentuan kapasitas penukar panas pada Bab 10 hingga Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panas dari katup relief yang sering terbuka sehingga ukuran cooler terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan buku terhadap topik tetangga di rumpun dan lintas bidang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus buku agar tidak tumpang tindih dengan pemilihan fluida atau utilitas pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dengan tegas mana yang menjadi bahasan HPU ini dan mana yang dirujuk ke buku lain.</p>
  <h4>Poin bahasan</h4><p>Tidak membahas kimia oli/viskositas mendalam dan uji laboratorium kontaminasi (Buku 07); tidak merancang bejana tekan penuh ASME/PED (di luar cakupan seri); tidak membahas menara pendingin utilitas pabrik besar (rumpun Manajemen Energi).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan buku difokuskan pada arsitektur fungsional, perhitungan ukuran dasar, pemilihan komponen, serta operasi aman reservoir, filter, pendingin, akumulator, dan perpipaan pengantar pada tingkat unit HPU. (Rujukan: ISO 4413:2010; Esposito, 2014.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi kebutuhan rujukan: (1) bila masalah menyangkut jenis aditif oli atau uji ISO 4406 lab, buka Buku 07; (2) bila menyangkut konstruksi pompa, buka Buku 03; (3) bila menyangkut cooling tower pabrik sentral, buka rumpun utilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang menghadapi masalah emulsi air di dalam tangki HPU menggunakan buku ini untuk memeriksa breather dan heat exchanger air/oli, lalu merujuk ke Buku 07 untuk prosedur penggantian dan pengujian kimia oli. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek batas cakupan buku terhadap topik tetangga di rumpun dan lintas bidang, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori dasar hukum Pascal (Buku 01) maupun pembacaan simbol ISO 1219 lengkap (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 02, 03, 04, 05, dan 07 dalam satu rangkaian utuh.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang sendiri las bejana tekan akumulator bertekanan 250 bar tanpa membeli bejana bersertifikat pabrikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi dan Perhitungan Ukuran Reservoir Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Membahas peran tangki sebagai penstabil suhu, pemisah gelembung udara, pengendap partikel berat, serta aturan volume praktis dan pengecualiannya.</p>
  <details>
  <summary><h3>A. Aturan klasik volume tangki 3 hingga 5 kali debit pompa per menit</h3></summary>
  <p><strong>Catatan:</strong> Panduan awal menentukan kapasitas reservoir untuk unit hidrolik industri stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang volume kerja minimum dan maksimum reservoir berdasarkan debit pompa nominal.</p>
  <h4>Poin bahasan</h4><p>V_res = (3 sampai 5) × Q_pump (liter); ruang bebas udara (headspace) 10 hingga 15 persen di atas level oli maksimum; pengecualian pada mesin bergerak (mobile) dengan tangki kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada instalasi hidrolik industri stasioner, volume kerja reservoir lazimnya dirancang sebesar 3 sampai 5 kali laju alir pompa per menit agar waktu tinggal oli cukup untuk melepas gelembung udara dan mengendapkan partikel berat. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ukuran awal: (1) ambil debit pompa maksimum Q (L/menit); (2) kalikan 3 untuk siklus ringan atau dengan pendingin baik, dan 4 sampai 5 untuk operasi berat kontinu; (3) tambahkan volume selisih silinder besar bila perlu plus ruang ekspansi udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa 40 L/menit, aturan 3 sampai 5 kali menghasilkan volume oli 120 sampai 200 L. Bila dipilih volume kerja 160 L dengan ruang udara 15 persen di atas level oli, kapasitas geometris total tangki sekitar 188 L. Latihan: identifikasi satu risiko kegagalan dominan pada topik aturan klasik volume tangki 3 hingga 5 kali debit pompa per menit beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku kaku untuk truk derek atau excavator (mesin mobile) yang menuntut bobot ringan dan memakai pendingin udara besar.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke laju kenaikan suhu pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran fisik luar kotak tangki dengan volume oli bersih yang diizinkan masuk tanpa menyisakan ruang ekspansi termal.</p>
  </details>
  <details>
  <summary><h3>B. Waktu tinggal fluida (dwell time) dan pemisahan udara (deaeration)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa oli yang berputar terlalu cepat di dalam tangki menjadi berbusa dan merusak pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai waktu tinggal rata-rata fluida dan pengaruhnya terhadap pelepasan gelembung udara terperangkap.</p>
  <h4>Poin bahasan</h4><p>Waktu tinggal ideal τ = V_oil / Q_pump sebesar 3 sampai 5 menit; bahaya kavitasi dan efek diesel (dieseling) bila udara terkompresi di dalam pompa; peran sekat baffle memperlama lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tinggal (dwell time) adalah rasio antara volume oli kerja di dalam reservoir dan laju alir pompa yang melewatinya, menentukan waktu yang tersedia bagi gelembung udara untuk naik ke permukaan sebelum diisap kembali. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi aerasi: (1) hitung τ = V_oil / Q_pump; (2) periksa apakah jalur balik dan jalur isap berada di sisi berlawanan sekat baffle; (3) pastikan kecepatan masuk oli balik tidak menciptakan pusaran permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan volume oli 160 L dan debit pompa 40 L/menit, waktu tinggal rata-rata adalah τ = 160 / 40 = 4 menit. Tanpa sekat baffle, aliran pintas dapat memangkas waktu tinggal efektif menjadi di bawah 1 menit sehingga oli keruh berbusa. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan simulasi CFD kecepatan kenaikan gelembung udara mikro.</p>
  <h4>Keterkaitan</h4><p>Mendasari desain internal sekat baffle pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa balik dan pipa isap bersebelahan di sudut tangki yang sama sehingga gelembung langsung terisap ulang.</p>
  </details>
  <details>
  <summary><h3>C. Kenaikan temperatur adiabatik tanpa pendingin (uji worst-case)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa cepat tangki memanas jika kipas pendingin mati atau tidak dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan laju kenaikan suhu oli (derajat Celsius per menit) sebagai dasar keputusan pemasangan pendingin.</p>
  <h4>Poin bahasan</h4><p>m_oil = V_oil × ρ (ρ ≈ 870 kg/m³); kapasitas panas spesifik oli mineral c_p ≈ 2,0 kJ/(kg·K); dT/dt = (Q_heat × 60) / (m_oil × c_p).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila pembuangan panas alami dinding tangki diabaikan sementara, laju kenaikan suhu oli berbanding lurus dengan beban panas internal Q_heat dan berbanding terbalik dengan massa oli beserta panas jenisnya. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: (1) ubah volume oli L ke m³ lalu kalikan massa jenis 870 kg/m³; (2) kalikan panas jenis 2,0 kJ/(kg·K); (3) bagi beban panas (kW × 60 detik/menit) dengan hasil kali massa dan panas jenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki berisi 160 L oli (massa 139,2 kg) dengan beban panas internal 3,56 kW tanpa pelepasan panas luar akan mengalami kenaikan suhu sekitar (3,56 × 60) / (139,2 × 2,0) = 0,77 derajat Celsius setiap menit (naik 23 derajat Celsius dalam 30 menit). Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait kenaikan temperatur adiabatik tanpa pendingin (uji worst-case) pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan konveksi/radiasi alami dinding baja tangki yang dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa pendingin wajib pada HPU beban kontinu.</p>
  <h4>Kesalahan umum</h4><p>Mengira tangki baja besar selalu mampu mendinginkan oli sendiri pada suhu ruang pabrik tropis 35 derajat Celsius.</p>
  </details>
  <details>
  <summary><h3>D. Ruang ekspansi termal dan variasi level akibat silinder besar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah oli meluap lewat breather saat silinder besar memendek penuh atau saat oli memanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan volume oli di dalam reservoir akibat langkah silinder batang tunggal dan pemuaian suhu.</p>
  <h4>Poin bahasan</h4><p>Selisih volume batang silinder ΔV_rod = A_rod × S; pemuaian oli mineral sekitar 0,07 persen per derajat Celsius; level minimum harus tetap menenggelamkan ujung pipa isap saat semua silinder keluar penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas kerja reservoir wajib menampung selisih volume batang dari seluruh silinder batang tunggal yang memendek serentak serta ekspansi termal oli dari kondisi dingin awal ke suhu kerja maksimum. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek level atas-bawah: (1) ukur volume oli saat semua silinder ditarik penuh (level tertinggi); (2) kurangi total volume batang semua silinder saat dijulurkan penuh (level terendah); (3) pastikan tanda minimum-maksimum gelas duga sesuai kedua kondisi itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder besar berbatang Ø100 mm dengan langkah 1,5 m memindahkan volume batang sebesar 11,8 L. Saat 4 silinder sejenis menjulur bersamaan, level tangki turun sekitar 47 L sehingga tangki wajib menyediakan cadangan cukup di atas pipa isap. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek ruang ekspansi termal dan variasi level akibat silinder besar, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain tangki kompensasi khusus sistem laut dalam.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas pemasangan sakelar level minimum pada Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengisi tangki sampai penuh saat semua silinder sedang menjulur keluar sehingga oli meluap banjir ketika silinder kembali masuk.</p>
  </details>
  <details>
  <summary><h3>E. Reservoir bertekanan ringan vs atmosferik (vented) untuk lingkungan keras</h3></summary>
  <p><strong>Catatan:</strong> Pilihan tangki tertutup bertekanan gas rendah untuk aplikasi berdebu atau elevasi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelebihan dan risiko reservoir bertekanan (0,2 hingga 0,5 bar) dibanding tangki terbuka atmosferik ber-breather.</p>
  <h4>Poin bahasan</h4><p>Tangki atmosferik memakai breather udara tersaring; tangki bertekanan memakai bantal udara/nitrogen rendah untuk menekan kavitasi hisap dan mencegah debu masuk di pabrik semen/tambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Reservoir atmosferik menyamakan tekanan internal dengan udara luar melalui filter pernapasan (breather), sedangkan reservoir bertekanan tertutup mempertahankan tekanan positif rendah guna membantu pengisian pompa dan memblokir masuknya debu atau uap lembap. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi pemilihan: (1) periksa kadar debu atau kelembapan lingkungan; (2) periksa tinggi isap pompa (suction head); (3) bila memakai tangki tertutup bertekanan, wajib pasang katup pengaman tekanan rendah dan katup vakum.</p>
  <h4>Contoh &amp; latihan</h4><p>HPU mesin pengeruk di lingkungan debu silika memakai tangki tertutup bertekanan ringan 0,3 bar dari udara kering tersaring sehingga debu abrasif tidak tersedot masuk saat level oli turun mendadak. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria reservoir bertekanan ringan vs atmosferik (vented) untuk lingkungan keras, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bejana tekan penuh bertekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke pemilihan filter breather pengering (desiccant) pada Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menyegel rapat breather tangki atmosferik biasa sehingga menimbulkan kevakuman parah yang merusak pompa atau mengempiskan dinding tangki.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konstruksi Internal Reservoir dan Perlengkapannya</h2></summary>
<p><strong>Catatan:</strong> Membedah sekat baffle, lubang pengisi, breather pengering, pipa balik tercelup, gelas duga, dan keran kuras dasar.</p>
  <details>
  <summary><h3>A. Sekat internal (baffle plate) dan geometri aliran di dalam tangki</h3></summary>
  <p><strong>Catatan:</strong> Dinding baja sederhana di tengah tangki yang memisahkan zona kotor/panas dari zona bersih/tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan letak, tinggi, dan celah bawah sekat baffle agar udara dan endapan sempat terpisah.</p>
  <h4>Poin bahasan</h4><p>Tinggi baffle sekitar dua pertiga hingga tiga perempat tinggi level oli maksimum; diletakkan di antara zona pipa balik dan zona pipa isap; celah atas dan samping memaksa aliran memutar jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Sekat pemisah (baffle plate) membagi reservoir menjadi ruang balik (kembali) dan ruang isap, mencegah oli hangat bergelembung dari jalur balik langsung menuju pipa isap pompa. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek pemasangan baffle standar: (1) tinggi pelat sekitar 65 hingga 75 persen tinggi permukaan oli; (2) beri jarak memadai dari dasar atau sudut agar aliran melintas tenang tanpa menciptakan pusaran kecepatan tinggi; (3) sediakan akses kuras kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tangki berukuran 100 × 50 × 50 cm, sebuah baffle baja ditempatkan memanjang memisahkan pipa balik berujung miring di sisi kanan dari pipa isap pompa di sisi kiri, memperpanjang jalur lintas fluida lebih dari 2 kali. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketebalan las baja tahan karat atau lapisan cat epoksi internal.</p>
  <h4>Keterkaitan</h4><p>Mendukung fungsi waktu tinggal fluida dari Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menutup rapat baffle sampai ke dasar dan atap tanpa lubang aliran sehingga pompa di sisi isap langsung kehabisan oli.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi pipa isap (suction line) dan pipa balik (return line)</h3></summary>
  <p><strong>Catatan:</strong> Posisi ketinggian ujung pipa di dalam tangki yang menentukan bebas-tidaknya pompa dari udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak minimum ujung pipa isap dari dasar tangki serta bentuk potongan ujung pipa balik.</p>
  <h4>Poin bahasan</h4><p>Ujung pipa isap berjarak minimal 1,5 sampai 2 diameter pipa dari dasar (menghindari terisapnya endapan lumpur); pipa balik wajib berakhir di bawah level oli minimum dengan potongan miring 45 derajat menghadap dinding samping.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi pipa balik yang berakhir di bawah level cairan minimum dengan ujung dipotong miring 45 derajat menghadap menjauhi sekat isap mencegah terjatuhnya aliran bebas (waterfall) yang menimbulkan busa dan oksidasi oli. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan instalasi pipa dalam tangki: (1) pastikan jarak aman dasar ke ujung isap (50 hingga 100 mm); (2) pastikan semua pipa balik dan drainase kasus tercelup saat level oli terendah; (3) pastikan tidak ada sambungan berulir longgar di atas level oli yang dapat menyedot udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat teknisi memotong pendek pipa balik sehingga ujungnya menggantung 5 cm di atas oli, setiap siklus silinder menciptakan percikan seperti air terjun yang membentuk buih putih tebal dan membuat suara pompa berderak kavitasi. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait konfigurasi pipa isap (suction line) dan pipa balik (return line) pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung diameter selang atau penurunan tekanan luar tangki (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Mencegah masuknya udara yang juga merusak indikator filter pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa balik menghadap langsung ke arah pipa isap tanpa baffle sehingga udara dan panas terhisap kembali.</p>
  </details>
  <details>
  <summary><h3>C. Saluran drainase kasus (case drain) terpisah di dalam reservoir</h3></summary>
  <p><strong>Catatan:</strong> Mengapa oli bocoran dari bodi motor/pompa tidak boleh disatukan dengan jalur balik utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin jalur drainase kasus bermuara tenang dan bebas tekanan balik ke tangki.</p>
  <h4>Poin bahasan</h4><p>Jalur drainase kasus dihubungkan langsung ke port khusus di bagian atas tangki dengan pipa internal tercelup di bawah permukaan oli; terpisah dari jalur balik filter bertekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Saluran drainase kasus pompa dan motor wajib memiliki jalur tersendiri menuju reservoir tanpa hambatan katup maupun filter balik bertekanan guna menjaga tekanan rumah bantalan tetap rendah sesuai batas seal poros. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan drainase kasus: (1) telusuri pipa dari port L/D pompa/motor; (2) pastikan tidak bergabung ke saluran T bertekanan; (3) periksa bahwa ujung internal tercelup oli agar mencegah penyedotan udara saat pompa berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU motor piston aksial, batas tekanan rumah poros adalah 2 bar; ketika teknisi menyatukannya ke jalur balik filter yang mengalami lonjakan 3,5 bar saat oli dingin, seal poros meledak dan mengosongkan tangki. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek saluran drainase kasus (case drain) terpisah di dalam reservoir, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain seal bibir poros berputar.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan kode port L dan Y pada Buku 02 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan katup cek berpegas keras pada saluran drainase kasus tanpa memeriksa batas tekanan maksimum seal pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. Lubang pengisi (filler cap), saringan keranjang, dan breather pengering</h3></summary>
  <p><strong>Catatan:</strong> Gerbang pertahanan pertama agar debu pabrik dan kelembapan udara tidak masuk ke oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih breather yang tepat sesuai kelembapan lingkungan pabrik dan memastikan oli baru selalu disaring.</p>
  <h4>Poin bahasan</h4><p>Filler cap dilengkapi saringan keranjang kasar; breather udara minimal setara kelas filtrasi sistem (sebaiknya 3 hingga 10 µm); desiccant breather (silica gel) menyerap uap air di pabrik lembap atau perubahan suhu ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali level oli di dalam tangki turun, volume udara luar yang sama masuk melalui breather; oleh karena itu breather harus mampu menahan partikel halus dan kelembapan sebelum mencemari fluida hidrolik. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeliharaan breather: (1) pilih kapasitas laju aliran udara breather lebih besar dari laju turun volume oli maksimum; (2) periksa perubahan warna gel silika (misalnya biru menjadi merah muda); (3) selalu isi oli baru memakai filter cart portabel, bukan menuang langsung dari drum.</p>
  <h4>Contoh &amp; latihan</h4><p>HPU di pabrik makanan yang dicuci semprot air panas mengganti breather logam standar dengan desiccant breather 3 µm ber-check valve sehingga kadar air oli turun tajam dan karat bagian dalam tutup tangki menghilang. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria lubang pengisi (filler cap), saringan keranjang, dan breather pengering, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode uji kadar air Karl Fischer di laboratorium (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pencegahan kontaminasi sebelum masuk ke filter oli pada Bab 4 hingga Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membuka tutup pengisi untuk mengintip oli lalu membiarkannya terbuka selama jam kerja di ruang pabrik berdebu.</p>
  </details>
  <details>
  <summary><h3>E. Gelas duga (sight glass), termometer, sakelar level, dan tutup kuras</h3></summary>
  <p><strong>Catatan:</strong> Kelengkapan pemantauan visual dan pintu perawatan harian reservoir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan indikator level, suhu, dan lubang pembersihan dasar agar inspeksi operator cepat dan akurat.</p>
  <h4>Poin bahasan</h4><p>Gelas duga level dan termometer gabungan di sisi yang terlihat jelas; sakelar level rendah (low-level switch) memutus motor pompa bila bocor parah; pelat akses bersih (clean-out cover) dan keran kuras dasar miring.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan instrumen tangki—meliputi gelas duga level, penunjuk suhu, sakelar pengaman level rendah, serta pintu akses pembersihan dasar—diwajibkan oleh praktik baik ISO 4413:2010 guna mencegah operasi kering dan memudahkan servis. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek penempatan: (1) pasang gelas duga setinggi mata tanpa terhalang pipa; (2) tandai garis merah level minimum (silinder keluar penuh) dan maksimum (silinder masuk penuh); (3) buat lantai dasar tangki sedikit miring menuju katup kuras.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memodifikasi HPU dengan menambahkan sakelar level pelampung ganda: peringatan kuning saat turun 10 persen dan pemutus motor otomatis saat turun 25 persen sehingga kebocoran selang tidak menghancurkan pompa seharga puluhan juta rupiah. Latihan: identifikasi satu risiko kegagalan dominan pada topik gelas duga (sight glass), termometer, sakelar level, dan tutup kuras beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor level ultrasonik atau sistem telemetri IoT.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan checklist inspeksi harian operator pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang dasar tangki rata tanpa pintu akses bersih (handhole) sehingga lumpur tebal di dasar tidak pernah bisa diseka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dasar Filtrasi Hidrolik dan Rasio Beta (ISO 16889)</h2></summary>
<p><strong>Catatan:</strong> Memahami mengapa filter hidrolik tidak dinilai dari angka mikron saja, melainkan dari rasio beta pada uji multi-lintasan ISO 16889.</p>
  <details>
  <summary><h3>A. Bahaya partikel padat pada celah presisi katup dan pompa</h3></summary>
  <p><strong>Catatan:</strong> Ukuran celah pelumasan di komponen hidrolik sering kali lebih kecil dari ketebalan rambut manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan toleransi celah radial komponen (pompa roda gigi, piston, katup servo) dengan target ukuran penyaringan.</p>
  <h4>Poin bahasan</h4><p>Celah katup servo sekitar 1 sampai 4 µm; pompa piston 5 sampai 15 µm; katup arah 5 sampai 25 µm; partikel seukuran celah (clearance-sized particles) memicu keausan abrasif paling parah dan macetnya spul.</p>
  <h4>Definisi &amp; notasi</h4><p>Partikel padat keras yang ukurannya mendekati tebal celah kerja komponen (sekitar 1 hingga 25 mikrometer) berperan sebagai amplas mikro yang mempercepat kebocoran internal dan kegagalan mendadak katup presisi. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menentukan sensitivitas sistem: (1) temukan komponen paling sensitif di dalam sirkuit (biasanya katup servo atau pompa piston); (2) gunakan target kebersihan pabrikan komponen itu sebagai patokan desain filtrasi seluruh HPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu sirkuit memiliki silinder kasar dan satu katup proporsional. Meskipun silinder tahan terhadap partikel 25 µm, filtrasi wajib dirancang 5 µm(c) hingga 10 µm(c) untuk melindungi katup proporsional. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait bahaya partikel padat pada celah presisi katup dan pompa pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas morfologi keausan partikel aus logam secara mikroskopis (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan teknis di balik pemilihan kelas filter ISO 16889 pada Subbab B–E.</p>
  <h4>Kesalahan umum</h4><p>Menentukan tingkat filtrasi hanya berdasarkan komponen terbesar seperti silinder, bukan komponen yang celahnya paling sempit.</p>
  </details>
  <details>
  <summary><h3>B. Rasio beta (βx) dan rumus efisiensi penangkapan ISO 16889</h3></summary>
  <p><strong>Catatan:</strong> Satu angka baku yang membandingkan jumlah partikel sebelum dan sesudah melewati elemen filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi penyaringan (%) dari rasio beta dan memahami mengapa β200 jauh lebih baik dari β100.</p>
  <h4>Poin bahasan</h4><p>βx = N_upstream / N_downstream (partikel berukuran lebih dari atau sama dengan x µm); E (%) = (1 − 1/βx) × 100; β2 = 50%, β10 = 90%, β75 = 98,67%, β100 = 99,0%, β200 = 99,5%, β1000 = 99,9%.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut uji multi-lintasan ISO 16889, rasio filtrasi atau rasio beta (βx) adalah perbandingan jumlah partikel berukuran sama atau lebih besar dari x mikrometer di hulu filter dibagi jumlah partikel serupa di hilir filter. (Rujukan: ISO 16889:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung efisiensi dan partikel lolos: (1) masukkan βx ke E (%) = (1 − 1/βx) × 100; (2) hitung jumlah partikel lolos per 1.000 partikel masuk dengan rumus 1.000 / βx; (3) selalu bandingkan dua filter pada basis ukuran µm(c) yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan rasio beta dari β100 (99,0%) ke β1000 (99,9%) memang hanya tampak bertambah 0,9 poin persen, tetapi jumlah partikel yang lolos menembus filter turun sepuluh kali lipat dari 10 partikel menjadi hanya 1 partikel per 1.000 partikel hulu. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek rasio beta (βx) dan rumus efisiensi penangkapan iso 16889, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Uji ISO 16889 dilakukan pada kondisi aliran tunak di laboratorium sehingga tidak identik penuh dengan lonjakan aliran lapangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas ukuran µm(c) pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan klaim filter '10 mikron' tanpa rasio beta βx dan tanpa nomor uji ISO 16889.</p>
  </details>
  <details>
  <summary><h3>C. Arti notasi µm(c) dan kalibrasi penghitung partikel ISO 11171</h3></summary>
  <p><strong>Catatan:</strong> Mengapa ada huruf (c) di belakang satuan mikrometer pada lembar data filter modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ukuran partikel lama (ISO 4572) dari ukuran terkalibrasi modern µm(c) agar tidak salah substitusi.</p>
  <h4>Poin bahasan</h4><p>Huruf (c) berarti penghitung partikel otomatis dikalibrasi menurut ISO 11171:2022; rating lama tanpa (c) berasal dari uji ISO 4572 yang telah dicabut dan menggunakan definisi ukuran berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Subskrip (c) pada satuan µm(c) menandakan bahwa ukuran partikel ditentukan dalam uji multi-pass ISO 16889 memakai penghitung partikel otomatis yang dikalibrasi sesuai standar ISO 11171. (Rujukan: ISO 16889:2022; ISO 11171:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perbandingan elemen lintas merek: (1) pastikan keduanya memakai ISO 16889 dan satuan µm(c); (2) bila elemen lama hanya menulis '5 µm nominal' (β2), jangan menggantinya secara serampangan dengan elemen lain tanpa mengonfirmasi rasio β lebih dari atau sama dengan 200.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kertas spesifikasi tertulis '10 µm(c) β10(c) lebih dari atau sama dengan 200'. Artinya pada ukuran partikel kumulatif 10 mikrometer terkalibrasi ISO 11171, elemen mampu menangkap minimal 99,5 persen partikel (hanya 1 dari 200 partikel lolos). Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria arti notasi µm(c) dan kalibrasi penghitung partikel iso 11171, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengoperasian alat penghitung partikel laser di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembacaan kode kebersihan ISO 4406 yang dirinci pada Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran 5 µm lama dan 5 µm(c) baru identik persis sehingga secara diam-diam menurunkan mutu penyaringan saat mengganti merek filter.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas tampung kotoran (dirt-holding capacity) dan kurva ΔP</h3></summary>
  <p><strong>Catatan:</strong> Mengapa filter paling halus belum tentu paling awet jika luas medianya sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan efisiensi beta tinggi dengan kapasitas tampung kotoran agar elemen tidak cepat buntu.</p>
  <h4>Poin bahasan</h4><p>Kapasitas kotoran (gram debu uji hingga tekanan terminal tercapai); perbedaan media kertas selulosa (lebih murah, kapasitas rendah) vs serat kaca mikro/microglass (kapasitas tinggi, β stabil); pengaruh viskositas dan debit terhadap ΔP awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dirt-holding capacity mengukur massa kontaminan yang dapat ditahan elemen filter hingga mencapai beda tekanan terminal sebelum katup bypass terbuka; elemen ber-beta tinggi tanpa kapasitas cukup akan cepat tersumbat. (Rujukan: ISO 16889:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memilih elemen filter bernilai terbaik: (1) tetapkan target βx di ukuran µm(c) komponen kritis; (2) periksa ΔP bersih pada laju alir dan viskositas operasi normal; (3) bandingkan massa tampung kotoran antar-kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua merek menawarkan elemen 5 µm(c) β lebih dari atau sama dengan 200. Elemen A berharga lebih murah namun kapasitas kotorannya 18 g (ganti tiap 3 minggu), sedangkan elemen B bermedia microglass memiliki kapasitas 45 g (ganti tiap 2 bulan), menekan biaya henti mesin. Latihan: identifikasi satu risiko kegagalan dominan pada topik kapasitas tampung kotoran (dirt-holding capacity) dan kurva δp beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur kimia resin pengikat serat kaca.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kapan indikator penyumbatan Bab 7 akan menyala.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga beli satuan elemen tanpa memperhitungkan berapa gram kotoran yang sanggup ditampungnya.</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian uji ketahanan elemen filter (ISO 2941, 2942, 3968)</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan standar ISO lain yang menjamin elemen filter tidak pecah atau bocor di sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali empat uji pendukung utama pada lembar data filter hidrolik profesional.</p>
  <h4>Poin bahasan</h4><p>ISO 2941 (uji kolaps/pecah tekanan tinggi); ISO 2942 (uji integritas perakitan/bubble point); ISO 2943 (kompatibilitas kimia fluida); ISO 3968 (karakteristik beda tekanan ΔP terhadap aliran).</p>
  <h4>Definisi &amp; notasi</h4><p>Selain rasio beta ISO 16889, kelayakan elemen filter diuji melalui uji tekanan kolaps (ISO 2941), integritas sambungan (ISO 2942), kesesuaian fluida (ISO 2943), serta penurunan tekanan aliran (ISO 3968). (Rujukan: ISO 16889:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek lembar data wajib: (1) untuk filter tekan tanpa bypass, pastikan rating kolaps ISO 2941 lebih tinggi dari setelan relief utama (misalnya 210 bar); (2) pastikan rumah filter (housing) dirancang untuk tekanan kerja penuh pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen filter ber-bypass 3 bar cukup memiliki rating kolaps 10 hingga 20 bar, tetapi bila dipasang di jalur tekan katup servo tanpa bypass, elemen wajib bertipe high-collapse 210 bar agar tabung intinya tidak remuk terhisap. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol pengoperasian mesin uji laboratorium ISO.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keamanan saat menempatkan filter tekanan di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang elemen filter ber-rating kolaps 20 bar di dalam housing non-bypass pada jalur tekan 180 bar.</p>
  </details>
  <details>
  <summary><h3>F. Dampak pulsasi aliran dan cold-start terhadap efisiensi beta lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa performa filtrasi aktual di pabrik dapat turun dibanding uji aliran tunak laboratorium ISO 16889:2022.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh fluktuasi debit dan oli dingin kental terhadap stabilitas penangkapan partikel elemen filter.</p>
  <h4>Poin bahasan</h4><p>Uji ISO 16889:2022 dijalankan pada aliran tunak dan viskositas tetap; di lapangan, lonjakan debit (pulsasi) dan pembukaan katup bypass saat cold-start melepaskan kembali sebagian partikel terperangkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas rasio beta lapangan menggambarkan kemampuan media filter mempertahankan nilai βx saat mengalami variasi laju alir dan perubahan beda tekanan ΔP mendadak. (Rujukan: ISO 16889:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi lapangan: (1) pilih media microglass berstruktur kaku untuk aliran berdenyut; (2) beri margin ukuran aliran agar ΔP awal dingin tidak memicu bypass; (3) gunakan pemanasan bertahap (warm-up) sebelum beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Elemen 10 µm(c) β200 yang ideal di aliran konstan 30 L/menit mengalami penurunan efisiensi saat pompa piston menghasilkan pulsa balik 75 L/menit sehingga perlu dinaikkan satu ukuran housing. Latihan: sebutkan dua langkah operasi agar katup bypass tidak terbuka saat pagi hari bersuhu 18 derajat Celsius.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang tabel konversi rasio beta ke persen yang sudah tuntas di Subbab 4.B.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus βx pada Bab 4.B dan mendasari ukuran elemen untuk debit balik Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka βx dari lembar data laboratorium tetap sama persis walaupun filter terus mengalami pulsasi aliran berulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Strategi Penempatan Filter: Hisap, Tekan, Balik, dan Off-Line</h2></summary>
<p><strong>Catatan:</strong> Kelebihan, keterbatasan, dan aturan pemasangan setiap lokasi filter di dalam sirkuit HPU.</p>
  <details>
  <summary><h3>A. Filter hisap (suction strainer): hanya kasar untuk mencegah kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa memasang filter halus di jalur masuk pompa adalah resep cepat merusak pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas kekasaran strainer hisap (75 hingga 125 µm) dan bahaya penurunan tekanan vakum di saluran masuk pompa.</p>
  <h4>Poin bahasan</h4><p>Strainer kasar 100 hingga 150 mesh (sekitar 75 sampai 125 µm); dipasang tercelup di ujung pipa isap atau di luar dengan indikator vakum; hindari filter halus yang cepat memicu kavitasi saat oli dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter pada saluran hisap pompa (suction strainer) dibatasi hanya untuk menyaring benda kasar (sekitar 75 hingga 125 µm) agar tahanan aliran masuk tetap sangat rendah dan tidak menjatuhkan tekanan pompa ke zona kavitasi. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan emas sisi hisap: (1) jangan memakai filter 10 µm di jalur isap; (2) bila pompa terpasang di atas tangki, pertimbangkan menghilangkan strainer dalam dan menggantinya dengan pengisian oli tersaring serta filtrasi balik yang baik; (3) periksa kebuntuan strainer bila suara pompa menggeram.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel mengganti strainer hisap 125 µm dengan filter kertas 10 µm demi kebersihan. Dalam dua hari saat start pagi dingin, tekanan vakum melonjak dan pompa roda gigi rusak berat akibat kavitasi. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria filter hisap (suction strainer): hanya kasar untuk mencegah kavitasi, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas tekanan NPSH pompa sentrifugal.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke pembahasan pipa isap tangki pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan strainer kawat tercelup di dasar tangki bertahun-tahun tanpa pernah dibersihkan hingga terlapisi lumpur pekat.</p>
  </details>
  <details>
  <summary><h3>B. Filter tekanan (pressure line filter): pelindung katup presisi</h3></summary>
  <p><strong>Catatan:</strong> Ditempatkan langsung setelah pompa untuk melindungi komponen sensitif dari serpihan aus pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan filter tekanan wajib dipasang serta kompromi harga rumah filter tebalnya.</p>
  <h4>Poin bahasan</h4><p>Dipasang tepat di hulu katup servo/proporsional; rumah filter tebal mampu menahan tekanan kerja penuh (misalnya 210 sampai 350 bar); pilihan dengan bypass (menjaga aliran tetap hidup) atau non-bypass dengan elemen kolaps tinggi (perlindungan mutlak katup servo).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter saluran tekan (pressure filter) berada langsung di hilir pompa untuk menangkap partikel aus dari pompa sebelum sempat mencapai dan merusak katup arah, proporsional, atau servo yang sensitif. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menentukan tipe bypass vs non-bypass: (1) jika kegagalan aliran sesaat lebih berbahaya dibanding partikel, pilih tipe bypass; (2) jika satu serpihan kecil dapat memacetkan katup servo pesawat/turbin, pilih non-bypass dengan elemen kolaps tinggi plus indikator alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Di depan katup proporsional mesin cetak injeksi 180 bar dipasang filter tekan 5 µm(c) β lebih dari atau sama dengan 200 dengan housing baja 315 bar tanpa bypass dan indikator diferensial listrik yang memberi peringatan dini di HMI sebelum buntu. Latihan: identifikasi satu risiko kegagalan dominan pada topik filter tekanan (pressure line filter): pelindung katup presisi beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tebal dinding silinder housing bejana tekan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pengetahuan rating kolaps ISO 2941 dari Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan housing filter balik aluminium 10 bar di saluran tekan pompa 160 bar.</p>
  </details>
  <details>
  <summary><h3>C. Filter balik (return line filter): kuda beban ekonomi utama</h3></summary>
  <p><strong>Catatan:</strong> Lokasi paling hemat biaya untuk membersihkan seluruh oli yang pulang dari sistem sebelum masuk tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keunggulan filter balik bertekanan rendah dan bahaya lonjakan debit saat silinder besar memendek.</p>
  <h4>Poin bahasan</h4><p>Bertekanan rendah (umumnya 10 hingga 25 bar); housing ekonomis; dipasang di atas tutup tangki (tank-top) atau inline sebelum pendingin/tangki; wajib memperhitungkan rasio debit balik silinder batang tunggal (bisa 1,5 hingga 2 kali debit pompa).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter saluran balik (return filter) menyaring seluruh fluida yang kembali dari sirkuit kerja menuju reservoir pada tekanan rendah sehingga efektif menahan kontaminan masuk dari silinder dan katup dengan biaya perangkat relatif rendah. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung ukuran debit filter balik: (1) identifikasi silinder dengan rasio area φ = A_cap / A_annulus terbesar dengan A_annulus = A_cap − A_rod; (2) kalikan debit pompa Q dengan rasio area tersebut (Q_ret = Q_pump × A_cap / A_annulus); (3) pilih kapasitas filter untuk Q_ret bukan hanya Q_pump.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa memasok 40 L/menit ke sisi batang silinder berasio area 2:1. Ketika silinder memendek cepat, oli dari sisi cap mengalir balik sebesar 80 L/menit sehingga filter balik harus berukuran minimal untuk debit 80 L/menit. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak perpipaan drainase khusus di luar jalur balik.</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan posisi bypass valve pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kapasitas filter balik hanya berdasarkan debit pompa tanpa memperhitungkan lonjakan arus balik dari silinder besar atau pelepasan akumulator.</p>
  </details>
  <details>
  <summary><h3>D. Filtrasi off-line (kidney loop): sirkulasi pembersihan mandiri 24 jam</h3></summary>
  <p><strong>Catatan:</strong> Unit pompa-filter mandiri yang terus menyaring oli tanpa terpengaruh siklus kerja mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan besar loop filtrasi off-line untuk menjaga kebersihan dan mendinginkan oli secara stabil.</p>
  <h4>Poin bahasan</h4><p>Sirkuit terpisah: pompa kecil debit konstan (sekitar 10 hingga 20 persen volume tangki per menit) lalu ke filter halus (3 hingga 5 µm(c)), kemudian ke pendingin (opsional), dan kembali ke tangki; berjalan stabil tanpa lonjakan debit maupun tekanan kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem filtrasi off-line (kidney loop) menggunakan pompa bantu kecil bertekanan rendah dan filter berefisiensi tinggi yang terus memutar oli dari tangki terlepas dari beban kerja mesin utama. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan operasional: (1) tidak pernah mengalami lonjakan tekanan/aliran sehingga efisiensi filtrasi optimal; (2) elemen dapat diganti saat mesin utama tetap berproduksi; (3) sering digabungkan dengan penukar panas independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki HPU 400 L dilengkapi unit kidney loop 15 L/menit berfilter 3 µm(c) β lebih dari atau sama dengan 1000 dan pendingin oli terpadu. Hasilnya, kebersihan oli tetap terjaga bahkan saat mesin utama sering menghentikan siklus kerja. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait filtrasi off-line (kidney loop): sirkulasi pembersihan mandiri 24 jam pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas unit pemisah air sentrifugal atau dehidrasi vakum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan integrasi cooler off-line pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menarik pipa isap dan pipa balik kidney loop di sudut tangki yang persis sama sehingga hanya oli di pojok itu yang berulang kali tersaring.</p>
  </details>
  <details>
  <summary><h3>E. Memilih kombinasi penempatan filter sesuai sensitivitas sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Tidak ada satu filter tunggal yang menyelesaikan semua kebutuhan sistem hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi filtrasi berlapis yang seimbang antara mutu perlindungan dan biaya perawatan.</p>
  <h4>Poin bahasan</h4><p>Sistem umum katup arah: return 10 µm(c) + breather baik; sistem proporsional: pressure 5–10 µm(c) + return 10 µm(c); sistem servo kritis: pressure non-bypass 3–5 µm(c) + kidney loop + return; semua dilengkapi filter portabel saat isi oli baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi filtrasi HPU terbaik memadukan pencegahan masuknya kotoran (breather dan pengisian oli tersaring) dengan penangkapan aktif di saluran balik, tekan, atau off-line sesuai sensitivitas komponen paling kritis. (Rujukan: ISO 4413:2010; ISO 16889:2022.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan paket filtrasi: (1) tetapkan target kebersihan ISO 4406 dari pabrikan komponen paling sensitif; (2) pilih kombinasi return + pressure atau kidney loop; (3) tambahkan indikator penyumbatan di setiap filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU mesin press otomatis, dipasang breather pengering 3 µm, strainer hisap kasar 125 µm, filter tekan 10 µm(c) di hulu katup proporsional, dan filter balik 10 µm(c) ber-bypass 3 bar sebelum oli kembali ke tangki. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek memilih kombinasi penempatan filter sesuai sensitivitas sirkuit, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan tabel matriks ISO 4406 terperinci (dirujuk ke Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan strategis untuk Bab 6 (bypass) dan Bab 7 (indikator).</p>
  <h4>Kesalahan umum</h4><p>Mengira oli baru dari drum pabrik sudah cukup bersih untuk langsung dituangkan ke tangki tanpa melewati filter pengisian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Katup Bypass, Indikator Penyumbatan, dan Pemeliharaan Filter</h2></summary>
<p><strong>Catatan:</strong> Mengerti mekanisme pengamanan saat filter buntu, jenis indikator clogging, serta disiplin membaca peringatan sebelum bypass terbuka penuh.</p>
  <details>
  <summary><h3>A. Fungsi dan risiko katup bypass internal pada rumah filter</h3></summary>
  <p><strong>Catatan:</strong> Katup pengaman yang menyelamatkan elemen agar tidak pecah sekaligus mengorbankan kebersihan sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan katup bypass mulai membuka dan konsekuensi oli kotor meluncur bebas melewati elemen.</p>
  <h4>Poin bahasan</h4><p>Pegas bypass lazimnya disetel 1,5 hingga 3 bar (filter balik) atau 3,5 hingga 7 bar (filter tekan); terbuka otomatis saat elemen buntu atau saat oli masih sangat kental ketika start dingin pagi hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup bypass filter adalah check valve berpegas paralel yang membuka jalur pintas ketika beda tekanan melintasi elemen melampaui setelannya, mencegah elemen remuk sekaligus membuat efisiensi filtrasi efektif turun ke nol selama terbuka. (Rujukan: ISO 16889:2022; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengecekan bypass: (1) pastikan apakah housing memiliki bypass; (2) bandingkan tekanan buka bypass dengan tekanan alarm indikator penyumbatan (indikator wajib berbunyi/menyala di bawah setelan bypass, misal 75 hingga 80 persennya).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada filter balik ber-bypass 3,0 bar, indikator visual/elektrik disetel pada 2,2 bar. Dengan demikian operator memiliki waktu aman untuk menjadwalkan penggantian elemen sebelum katup bypass membuka dan mengirim kotoran ke tangki. Latihan: identifikasi satu risiko kegagalan dominan pada topik fungsi dan risiko katup bypass internal pada rumah filter beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail poppet pegas housing filter.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas tekanan kolaps (Bab 4.E) dan indikator penyumbatan (Subbab B).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan indikator merah selama berbulan-bulan sehingga katup bypass terbuka permanen dan filter hanya menjadi pajangan tanpa menyaring.</p>
  </details>
  <details>
  <summary><h3>B. Jenis indikator penyumbatan: visual, elektrik, dan diferensial tekanan</h3></summary>
  <p><strong>Catatan:</strong> Cara mengetahui kesehatan elemen filter dari luar tanpa harus membongkar rumah filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga keluarga indikator clogging (visual pop-up, manometer diferensial, sakelar elektrik ke PLC).</p>
  <h4>Poin bahasan</h4><p>Visual (tombol pop-up/band hijau-merah, kadang dilengkapi pengunci memori/thermal lockout agar tidak salah picu saat start dingin); manometer dua sisi/diferensial; elektrik (sakelar SPDT/NO-NC mengirim alarm ke panel HMI/PLC).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator penyumbatan (clogging indicator) mengukur beda tekanan (ΔP) antara sisi masuk dan sisi keluar elemen filter untuk memberi tanda bahwa kapasitas tampung kotoran hampir habis sebelum katup bypass terbuka. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan indikator yang benar: (1) hanya baca indikator saat sistem mencapai suhu kerja normal (misalnya 45 hingga 55 derajat Celsius) dan aliran aktif; (2) jangan langsung memvonis buntu saat oli dingin di pagi hari karena viskositas tinggi menaikkan ΔP sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mesin baru dinyalakan pada suhu 20 derajat Celsius, indikator kuning filter tekan sempat menyala. Setelah 15 menit pemanasan hingga 48 derajat Celsius, lampu kembali hijau—menunjukkan itu hanya efek viskositas dingin, bukan elemen buntu. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkabelan PLC untuk sinyal sakelar peringatan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan simbol indikator penyumbatan pada Buku 02 Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menukar indikator diferensial dengan manometer tunggal biasa di hulu filter balik tanpa membandingkannya dengan tekanan sisi hilir.</p>
  </details>
  <details>
  <summary><h3>C. Filter ganda (duplex filter) untuk operasi pabrik 24 jam tanpa henti</h3></summary>
  <p><strong>Catatan:</strong> Dua ruang filter berdampingan dengan tuas pengalih agar penggantian elemen tak perlu mematikan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prosedur peralihan aliran dan penyamaan tekanan pada filter duplex industri.</p>
  <h4>Poin bahasan</h4><p>Dua housing paralel + katup pengalih 3-arah/bola ganda + jalur penyama tekanan (equalizing valve) agar aliran tidak mengalami hentakan tekanan/udara saat dipindahkan dari sisi kotor ke sisi bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter duplex memungkinkan penggantian elemen filter yang tersumbat secara aman tanpa menghentikan operasi sistem dengan mengalihkan seluruh aliran ke housing cadangan yang sudah terisi oli bersih. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ganti elemen duplex 5 langkah: (1) buka equalizing valve untuk mengisi dan menyamakan tekanan sisi cadangan; (2) buang udara lewat bleed port; (3) putar tuas pengalih ke sisi baru; (4) tutup dan kuras sisi lama yang terisolasi; (5) ganti elemen dan pasang ulang siap pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU pelumas turbin pembangkit listrik yang beroperasi terus 24/7, filter duplex menjaga aliran bersih terus mengalir selama teknisi mengganti elemen sisi A tanpa menurunkan beban generator sedikit pun. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait filter ganda (duplex filter) untuk operasi pabrik 24 jam tanpa henti pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi katup bola pengalih khusus tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Mendukung kelangsungan operasi pada sistem kontinu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memutar tuas pengalih secara mendadak sebelum membuang udara dan mengisi penuh housing cadangan, memicu hentakan tekanan dan kavitasi sesaat.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan fatal saat mengganti elemen filter (reverse flow dan kontaminasi)</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan bengkel yang justru memasukkan kotoran baru saat melakukan servis pemeliharaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur higienis penggantian elemen agar ruang sisi bersih (hilir) tidak tercemar.</p>
  <h4>Poin bahasan</h4><p>Jangan mencuci dan memakai ulang elemen sekali pakai (disposable microglass/selulosa); bersihkan bagian luar mangkuk sebelum dibuka; biarkan bungkus plastik elemen baru hingga detik pemasangan; periksa O-ring dan lumasi sedikit oli bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemasangan elemen filter tanpa prosedur higienis—seperti melepas bungkus plastik lebih awal, membiarkan mangkuk terbuka di ruang berdebu, atau memeras ulang elemen lama—dapat memasukkan lebih banyak partikel kotor daripada yang dibuang. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ganti elemen bersih: (1) hentikan dan hilangkan tekanan cabang; (2) lap bersih debu luar tutup housing; (3) angkat elemen kotor lurus ke atas agar kotoran tidak jatuh ke sisi hilir; (4) inspeksi warna/serpihan mengilap logam di lipatan elemen; (5) pasang elemen baru ber-O-ring baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada servis rutin unit press, teknisi membuka bungkus plastik elemen 10 µm(c) setengah jam lebih awal di area gerinda; partikel debu logam masuk ke sisi bersih elemen sehingga katup proporsional macet dua hari kemudian. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek kesalahan fatal saat mengganti elemen filter (reverse flow dan kontaminasi), lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis spektroskopi laboratorium oli (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik pemeliharaan harian pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyemprot elemen kertas microglass kotor dengan angin kompresor untuk dipakai lagi, yang justru merobek serat mikro dan menghilangkan efisiensi beta.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan jadwal inspeksi filter dan penanganan limbah elemen</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan indikator penyumbatan ke rutinitas perawatan preventif harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah penggantian elemen mengikuti kondisi aktual (indikator ΔP) atau jam kerja tetap.</p>
  <h4>Poin bahasan</h4><p>Pemeliharaan berbasis kondisi (pantau indikator mingguan/harian pada suhu operasi) jauh lebih baik daripada ganti kaku tiap 6 bulan; simpan elemen bekas di wadah tertutup sebagai limbah B3 sesuai aturan pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi pemeliharaan filter berbasis kondisi (membaca indikator ΔP pada suhu kerja) mencegah penggantian terlalu dini yang memboroskan biaya sekaligus mencegah keterlambatan ganti yang memicu pembukaan katup bypass. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar: (1) catat setiap tanggal alarm indikator menyala; (2) bila jarak antar-penggantian tiba-tiba memendek drastis, cari sumber kontaminan masuk (seal batang rusak atau breather bocor); (3) tiriskan oli bekas sebelum membuang elemen sesuai prosedur limbah pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim perawatan mencatat indikator ΔP setiap Senin pagi pada suhu kerja 52 °C; elemen filter balik dijadwalkan ganti tepat saat indikator kuning mencapai 80% batas bypass, lalu elemen bekas ditiriskan 24 jam di rak tertutup sebelum masuk drum limbah oli. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria ringkasan jadwal inspeksi filter dan penanganan limbah elemen, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi limbah B3 secara hukum nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian filtrasi sebelum beralih ke pengelolaan panas dan heat exchanger pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membuang elemen filter yang baru diganti tanpa memeriksa mengapa umurnya jauh lebih pendek dari siklus normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengendalian Temperatur dan Dasar Penukar Panas (Heat Exchanger)</h2></summary>
<p><strong>Catatan:</strong> Rentang suhu kerja optimal oli hidrolik, dampak panas/dingin ekstrem terhadap viskositas, dan kalkulasi pembuangan panas alami dinding tangki.</p>
  <details>
  <summary><h3>A. Rentang temperatur kerja optimal oli mineral hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa suhu 45 sampai 55 derajat Celsius adalah zona nyaman sebagian besar sistem industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas suhu bawah (viskositas terlalu kental) dan batas suhu atas (oksidasi dan rusaknya seal).</p>
  <h4>Poin bahasan</h4><p>Zona optimal umumnya 40 hingga 55 derajat Celsius; peringatan atas 60 hingga 65 derajat Celsius; batas bahaya di atas 70 derajat Celsius (kecepatan oksidasi oli berlipat ganda tiap kenaikan sekitar 10 derajat Celsius mengikuti aturan Arrhenius).</p>
  <h4>Definisi &amp; notasi</h4><p>Menjaga temperatur oli hidrolik dalam rentang kerja optimal (lazimnya sekitar 40 hingga 55 derajat Celsius) menjamin viskositas tetap berada di koridor aman pompa, memperpanjang umur oksidasi oli, dan menjaga elastisitas segel elastomer. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemantauan batas suhu: (1) catat suhu ruang pabrik maksimum; (2) tetapkan titik mulai nyala kipas/air pendingin (misal 50 derajat Celsius); (3) tetapkan alarm peringatan (60 derajat Celsius) dan pemutusan darurat (70 derajat Celsius).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU dengan oli ISO VG 46, saat suhu naik dari 45 ke 75 derajat Celsius, viskositas jatuh lebih dari separuh sehingga kebocoran internal pompa piston meningkat tajam dan efisiensi volumetrik merosot. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas grafik viskositas-temperatur berbagai jenis oli sintetis (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjadi target desain bagi kapasitas pendingin udara dan air di Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira oli hidrolik yang sangat panas (75 derajat Celsius) tetap baik-baik saja selama pompa belum mengeluarkan suara berisik.</p>
  </details>
  <details>
  <summary><h3>B. Pembuangan panas alami melalui dinding reservoir (natural convection)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa banyak panas yang sanggup dibuang tangki baja tanpa bantuan kipas atau air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kapasitas pendinginan alami reservoir berdasarkan luas permukaan dinding basah dan beda suhu terhadap ruang.</p>
  <h4>Poin bahasan</h4><p>Q_nat = h × A_surf × ΔT; nilai koefisien konveksi alami h lazim untuk tangki baja diam sekitar 11 hingga 17 W/(m²·K) (sering diambil konservatif 12 W/(m²·K)); ΔT = T_oil − T_ambient.</p>
  <h4>Definisi &amp; notasi</h4><p>Reservoir hidrolik hanya mampu membuang panas secara alami melalui konveksi dan radiasi dari luas permukaan dinding luarnya yang bersentuhan dengan udara ruang yang bersirkulasi bebas. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek kecukupan alami: (1) hitung luas permukaan dinding luar tangki basah (sisi samping + tutup bila terkena oli); (2) kalikan h ≈ 12 W/(m²·K) dan selisih suhu ΔT (target T_oil 50 derajat − T_ambient 30 derajat = 20 K); (3) bandingkan Q_nat dengan beban panas Q_heat.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki bervolume 160 L memiliki luas permukaan pembuang panas efektif sekitar 1,8 m². Pada ΔT = 20 K dan h = 12 W/(m²·K), daya buang alami hanya Q_nat = 12 × 1,8 × 20 = 432 W (0,43 kW)—jauh di bawah beban panas 3,56 kW sehingga wajib memasang pendingin aktif. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait pembuangan panas alami melalui dinding reservoir (natural convection) pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung perpindahan kalor radiasi presisi pada suhu ekstrem ruang tertutup.</p>
  <h4>Keterkaitan</h4><p>Menyambung neraca panas Q_heat = 3,56 kW dari Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan HPU di sudut sempit tertutup lemari tanpa aliran udara lalu berharap dinding tangki membuang panas sesuai rumus ruang terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Dampak suhu terlalu dingin dan kebutuhan pemanas oli (immersion heater)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa start pagi dengan oli terlalu kental berbahaya bagi pompa dan elemen filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan HPU membutuhkan pemanas oli otomatis atau siklus pemanasan sirkulasi.</p>
  <h4>Poin bahasan</h4><p>Di bawah sekitar 10 sampai 15 derajat Celsius (tergantung grade VG), viskositas melonjak tinggi sehingga meningkatkan risiko kavitasi isap dan pembukaan bypass filter; pemanas listrik kerapatan watt rendah (watt density aman agar oli tidak gosong).</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi start-up dengan temperatur fluida terlalu rendah menyebabkan kenaikan tajam viskositas, memicu lonjakan penurunan tekanan hisap (kavitasi), dan memerlukan pemanasan bertahap dengan pemanas celup berkerapatan daya rendah bila lingkungan dingin. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur start dingin: (1) pantau termometer tangki; (2) nyalakan pemanas celup atau sirkulasi tekanan nol lewat relief/unloading hingga oli mencapai batas minimum operasi (misal 20 sampai 25 derajat Celsius); (3) pastikan pemanas memiliki termostat anti-panas berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pabrik di dataran tinggi bersuhu malam 12 derajat Celsius, elemen pemanas listrik 1,5 kW berkerapatan rendah menyala otomatis satu jam sebelum shift pagi agar oli ISO VG 46 siap beroperasi pada 30 derajat Celsius. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek dampak suhu terlalu dingin dan kebutuhan pemanas oli (immersion heater), lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain elemen pemanas ketel uap industri.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan penukar panas pendingin pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pemanas air listrik berkerapatan watt tinggi langsung di oli hidrolik yang membuat permukaan oli lokal hangus berkarbon (coking).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung ukuran kapasitas pendingin yang dibutuhkan (required cooling)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan angka kW pendingin yang harus tercantum pada spesifikasi pembelian heat exchanger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban panas neto yang wajib dibuang pendingin aktif dengan faktor keamanan siklus tugas.</p>
  <h4>Poin bahasan</h4><p>Q_cooler = Q_heat − Q_nat (konservatif sering Q_nat diabaikan untuk ruang pabrik panas); gunakan faktor keamanan 1,15 sampai 1,25; perhatikan suhu masuk udara/air terpanas (musim kemarau).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas pendingin aktif ditentukan dari selisih antara beban panas total sistem (rata-rata selama satu siklus kerja lengkap) dikurangi pembuangan alami yang terjamin, ditambah margin keamanan terhadap pengotoran sirip/pipa (fouling). (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menentukan angka kW cooler: (1) hitung rata-rata beban panas Q_heat dalam kW selama siklus penuh; (2) kurangi Q_nat (atau nolkan bila tangki kotor/terkurung); (3) kalikan 1,2 untuk margin kotoran sirip dan suhu udara siang puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Q_heat = 3,56 kW dan Q_nat konservatif 0,43 kW, selisihnya 3,13 kW. Menambahkan margin fouling 20 persen memberi spesifikasi kapasitas pendingin aktif minimal 3,76 kW (pilih standar 4 kW). Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria menghitung ukuran kapasitas pendingin yang dibutuhkan (required cooling), kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung profil transien siklus beban yang berubah detik demi detik.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai acuan pemilihan cooler udara-oli (Bab 8) atau air-oli (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran pendingin berdasarkan suhu ruang pagi hari 24 derajat Celsius padahal suhu siang dekat mesin mencapai 38 derajat Celsius.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan pendingin di saluran balik vs sirkuit off-line</h3></summary>
  <p><strong>Catatan:</strong> Mengapa memasang pendingin sembarangan di saluran balik bertekanan tinggi dapat memecahkan inti cooler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih penempatan pendingin yang aman dari lonjakan tekanan balik dan lonjakan arus silinder.</p>
  <h4>Poin bahasan</h4><p>Saluran balik utama (wajib dilindungi katup bypass check valve 2 hingga 3 bar terhadap lonjakan aliran/oli dingin); sirkuit off-line / kidney loop (paling stabil, tanpa kejut tekanan, dapat mendinginkan saat pompa utama idle).</p>
  <h4>Definisi &amp; notasi</h4><p>Penukar panas hidrolik umumnya memiliki rating tekanan rendah (misalnya 10 hingga 20 bar) sehingga bila dipasang pada jalur balik utama wajib dilindungi katup bypass paralel berpegas guna meredam lonjakan tekanan sesaat. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengamanan instalasi cooler: (1) periksa tekanan pecah maksimum di pelat nama cooler; (2) pasang bypass check valve 2 bar tepat di samping cooler bila di jalur balik; (3) arahkan keluaran cooler langsung menuju sisi balik tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendingin aluminium bersirip di jalur balik mesin press pecah bocor saat start dingin karena lonjakan viskositas; masalah terselesaikan permanen setelah dipasang katup bypass paralel 2,5 bar di sekeliling pendingin. Latihan: identifikasi satu risiko kegagalan dominan pada topik penempatan pendingin di saluran balik vs sirkuit off-line beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendinginan sistem transmisi hidrostatik tertutup tekanan menengah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan teknis tipe udara/oli dan air/oli pada Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang pendingin tanpa check valve bypass di jalur balik silinder besar yang debit pulangnya mencapai dua kali debit pompa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pendingin Udara-Oli (Air-to-Oil Heat Exchanger)</h2></summary>
<p><strong>Catatan:</strong> Kelebihan, keterbatasan, aturan posisi kipas, dan pemeliharaan sirip pada pendingin oli berpendingin udara.</p>
  <details>
  <summary><h3>A. Prinsip kerja radiator sirip aluminium dan parameter rating kW/K</h3></summary>
  <p><strong>Catatan:</strong> Cara membaca angka kinerja utama di katalog pendingin udara-oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas pembuangan panas aktual cooler udara-oli dari rating spesifik (kW/°C atau W/°C).</p>
  <h4>Poin bahasan</h4><p>Bodi inti aluminium bar-and-plate bersirip padat; motor kipas listrik atau hidrolik; rating spesifik = daya buang per selisih suhu masuk oli dan udara ambien (ITD = T_oil_in − T_air_in).</p>
  <h4>Definisi &amp; notasi</h4><p>Rating spesifik pendingin udara-oli menyatakan laju pembuangan panas dalam kilowatt per derajat Celsius perbedaan suhu antara oli masuk dan udara lingkungan masuk (Initial Temperature Difference / ITD). (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek katalog: (1) hitung ITD = T_oil_target − T_air_max (misal 55 − 35 = 20 K); (2) bagi beban panas yang dibutuhkan (kW) dengan ITD untuk memperoleh rating minimal (kW/K); (3) periksa laju alir oli dan penurunan tekanan ΔP.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila beban panas yang dibutuhkan adalah 3,76 kW pada suhu oli target 55 derajat Celsius dan udara ruang maksimum 35 derajat Celsius (ITD = 20 K), maka rating cooler minimal adalah 3,76 / 20 = 0,188 kW/K (188 W/K). Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait prinsip kerja radiator sirip aluminium dan parameter rating kw/k pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode simulasi aerodinamika kelengkungan bilah kipas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan kebutuhan panas Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Membeli cooler berdasarkan kapasitas nominal '5 kW' dari brosur tanpa mengecek pada ITD berapa angka itu diukur (sering kali pada ITD 40 K yang tidak realistis).</p>
  </details>
  <details>
  <summary><h3>B. Kelebihan dan keterbatasan pendingin udara-oli dibanding air-oli</h3></summary>
  <p><strong>Catatan:</strong> Memilih pendingin udara bila pabrik tidak ingin instalasi pipa air dan risiko bocor air ke oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai situasi di mana cooler udara-oli menjadi pilihan utama dan kapan harus beralih ke air-oli.</p>
  <h4>Poin bahasan</h4><p>Kelebihan: tidak memakai air, bebas risiko emulsi air masuk ke oli, biaya pasang rendah; keterbatasan: tidak dapat mendinginkan oli di bawah atau dekat suhu udara ruang, ukuran fisik lebih besar, bising kipas, sensitif debu/serat berminyak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendingin udara-oli tidak berisiko mencemari oli dengan air dan mudah dipasang di mesin bergerak maupun stasioner, namun kinerjanya dibatasi oleh suhu udara ambien dan mudah turun akibat penumpukan debu pada sirip luar. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi cepat: (1) jika suhu ambien pabrik sering di atas 40 derajat Celsius dan target oli 45 derajat Celsius (ITD sangat kecil), beralihlah ke air-oli; (2) jika ruang bersih tanpa jaringan air dingin (chiller), pilih udara-oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bengkel plastik bersuhu ruang siang 38 derajat Celsius memilih air-oli untuk mesin injeksi presisi 45 derajat Celsius karena cooler udara-oli membutuhkan ukuran radiator yang terlampau besar untuk ITD 7 K. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek kelebihan dan keterbatasan pendingin udara-oli dibanding air-oli, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan biaya air pendingin utilitas pabrik besar.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan pembahasan pendingin air-oli pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang cooler udara-oli tepat di belakang knalpot panas atau di ruang boiler sehingga udara masuk sudah bersuhu 50 derajat Celsius.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan aliran udara, arah kipas, dan ruang bebas servis</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan posisi sederhana yang dapat memangkas efisiensi radiator hingga separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sirkulasi udara dingin masuk tanpa tercampur udara buangan panas yang berputar balik.</p>
  <h4>Poin bahasan</h4><p>Jarak bebas masuk-keluar minimal 30 hingga 50 cm dari dinding; arahkan udara panas menjauh dari operator maupun mesin sensitif; hindari resirkulasi udara panas dalam ruang tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja pendingin udara-oli sangat bergantung pada pasokan udara lingkungan yang sejuk dan lancar; hambatan di depan atau belakang sirip langsung menurunkan laju aliran udara dan kapasitas pembuangan panas. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemasangan mekanis: (1) pastikan arah putaran bilah kipas benar sesuai panah pada rumah kipas; (2) jaga jarak bebas depan-belakang; (3) arahkan buangan udara panas keluar atau ke atas jauh dari zona kerja operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memindahkan HPU 10 cm rapat ke dinding bata, suhu oli naik 11 derajat Celsius karena kipas menghisap kembali udara panas yang memantul dari dinding. Memutar skid menjauh 60 cm langsung memulihkan suhu kerja. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria penempatan aliran udara, arah kipas, dan ruang bebas servis, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ducting tata udara bangunan pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat tata letak instalasi HPU pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang kipas listrik tiga fasa dengan urutan fasa terbalik sehingga angin berhembus melawan desain arah aliran radiator.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol sakelar temperatur (thermostat) kipas untuk hemat energi</h3></summary>
  <p><strong>Catatan:</strong> Menyalakan kipas hanya saat suhu oli mulai naik di atas batas bawah kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kendali otomatis on-off kipas menggunakan sakelar suhu agar oli tidak terlalu dingin saat pagi.</p>
  <h4>Poin bahasan</h4><p>Sakelar suhu (misal aktif di 50 derajat Celsius, mati di 45 derajat Celsius dengan histeresis 5 derajat Celsius); menghemat daya listrik, mengurangi kebisingan, dan mempercepat tercapainya suhu kerja optimal di pagi hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengendalian kipas pendingin memakai sakelar temperatur berhisteresis mencegah pendinginan berlebihan saat pemanasan awal (warm-up) sekaligus menekan konsumsi energi listrik dan kebisingan pabrik. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan sederhana: (1) pasang sensor suhu di jalur keluar tangki/oli hangat; (2) set titik nyala kipas 3 hingga 5 derajat Celsius di bawah target puncak; (3) pastikan jeda mati (histeresis) cukup agar kipas tidak cepat hidup-mati terus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan sakelar suhu 50/45 derajat Celsius, kipas pendingin HPU mati selama 20 menit pertama shift pagi hingga oli mencapai suhu kerja ideal, lalu aktif secara berkala mengikuti beban kerja mesin. Latihan: identifikasi satu risiko kegagalan dominan pada topik kontrol sakelar temperatur (thermostat) kipas untuk hemat energi beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontroler kecepatan kipas inverter VFD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simbol sakelar suhu pada Buku 02 Bab 11 ke operasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan kipas pendingin 24 jam tanpa kendali suhu pada pagi hari dingin sehingga oli sulit mencapai viskositas kerja idealnya.</p>
  </details>
  <details>
  <summary><h3>E. Pembersihan sirip radiator dan pemeriksaan tekanan balik</h3></summary>
  <p><strong>Catatan:</strong> Debu berminyak adalah pembunuh diam-diam performa cooler udara-oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pembersihan berkala sirip aluminium tanpa merusak kisi-kisi tipisnya.</p>
  <h4>Poin bahasan</h4><p>Lapisan debu + uap oli membentuk selimut isolator di sirip; semprot udara kompresor bertekanan sedang dari arah berlawanan arah aliran kerja kipas; gunakan pembersih gemuk ringan yang aman bagi aluminium bila lengket.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulasi debu kering maupun debu berminyak pada kisi sirip aluminium menurunkan laju aliran udara dan koefisien perpindahan panas secara drastis, memicu kenaikan suhu oli secara perlahan dari bulan ke bulan. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembersihan aman: (1) matikan dan kunci listrik kipas; (2) semprot angin bertekanan rendah tegak lurus sirip dari sisi keluar ke sisi masuk agar kotoran keluar bukan makin terjepit; (3) periksa kebocoran sambungan ulir oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Di pabrik penggergajian kayu, sirip cooler tertutup lapisan serbuk kayu setebal 4 mm setelah 2 bulan; suhu oli naik dari 48 menjadi 66 derajat Celsius. Pembersihan rutin mingguan mengembalikan suhu turun ke 49 derajat Celsius. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas layanan pencucian kimiawi radiator otomotif besar.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke jadwal pemeliharaan preventif HPU pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyemprot air bertekanan sangat tinggi (jet washer) dari sudut miring sehingga membengkokkan dan menutup rapat sirip tipis aluminium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pendingin Air-Oli (Shell-and-Tube dan Brazed Plate)</h2></summary>
<p><strong>Catatan:</strong> Kinerja tinggi, ukuran ringkas, aturan aliran berlawanan arah (counterflow), dan bahaya korosi serta kebocoran air ke dalam oli.</p>
  <details>
  <summary><h3>A. Konstruksi shell-and-tube versus brazed plate heat exchanger</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua desain penukar panas berpendingin air paling populer di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur, kemudahan pembersihan, dan toleransi tekanan antara tipe tabung-cangkang dan tipe pelat.</p>
  <h4>Poin bahasan</h4><p>Shell-and-tube: air mengalir di dalam pipa-pipa tembaga/baja tahan karat, oli di sisi cangkang luar bersekat baffle; mudah dibuka dan dibersihkan mekanis; Brazed plate: sangat kompak, efisiensi perpindahan panas tinggi, tidak dapat dibongkar untuk dibersihkan secara fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Penukar panas shell-and-tube menawarkan ketangguhan dan kemudahan pembersihan mekanis bagi air pendingin yang kurang bersih, sedangkan brazed plate menawarkan ukuran jauh lebih ringkas dan koefisien panas tinggi untuk fluida bersih. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan cepat: (1) bila kualitas air pabrik mengandung lumpur atau kerak kapur, pilih shell-and-tube bertutup yang bisa disikat; (2) bila ruang skid sangat sempit dan air berasal dari chiller tertutup bersih, pilih brazed plate.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin injeksi plastik di pabrik dengan cooling tower terbuka memilih cooler shell-and-tube karena tutup ujungnya dapat dilepas setiap enam bulan untuk membersihkan kerak kapur dengan sikat tabung. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek konstruksi shell-and-tube versus brazed plate heat exchanger, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ketebalan pelat las atau ekspansi termal penukar panas kilang minyak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi cooler udara-oli dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang brazed plate murah pada jaringan air sumur berkapur tanpa saringan sehingga saluran mikro di dalamnya buntu permanen dalam hitungan minggu.</p>
  </details>
  <details>
  <summary><h3>B. Aturan wajib aliran berlawanan arah (counterflow) dan lokasi port</h3></summary>
  <p><strong>Catatan:</strong> Mengapa arah sambungan selang air dan oli yang salah memangkas kemampuan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan port masuk dan keluar air/oli secara berlawanan arah untuk memaksimalkan selisih suhu rata-rata.</p>
  <h4>Poin bahasan</h4><p>Counterflow (air dingin masuk dari sisi oli keluar yang sudah agak dingin; air panas keluar dari sisi oli masuk paling panas); menghasilkan efisiensi perpindahan panas jauh lebih baik daripada aliran searah (parallel flow).</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi aliran berlawanan arah (counterflow) menjaga beda temperatur rata-rata logaritmik (LMTD) lebih tinggi di sepanjang badan penukar panas dibanding aliran searah sehingga kebutuhan air pendingin lebih hemat. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi sambungan: (1) identifikasi sisi oli masuk (panas) dan keluar (dingin); (2) pasang pipa air masuk (dingin) di ujung berlawanan dekat oli keluar; (3) pastikan port oli/air paling atas untuk pembuangan udara terjebak.</p>
  <h4>Contoh &amp; latihan</h4><p>Menukar dua selang air pada cooler shell-and-tube dari aliran searah (parallel) ke berlawanan arah (counterflow) menurunkan suhu keluar oli sebesar 4 derajat Celsius tanpa mengganti ukuran pendingin maupun menambah debit air. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria aturan wajib aliran berlawanan arah (counterflow) dan lokasi port, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus integral LMTD termodinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kendali katup air pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan selang air dingin masuk tepat di sisi oli panas masuk (aliran searah) karena salah membaca label panah IN/OUT.</p>
  </details>
  <details>
  <summary><h3>C. Katup pengatur air otomatis (water modulating valve) dan penghematan air</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemborosan ribuan liter air dingin saat mesin sedang menganggur atau suhu oli rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali cara kerja katup air termostatik yang membuka debit air hanya sesuai kebutuhan beban panas.</p>
  <h4>Poin bahasan</h4><p>Katup air berpenggerak bohlam sensor kapiler (self-acting thermostatic water valve) dipasang di jalur keluar atau masuk air; membuka proporsional saat suhu oli naik melewati setelan (misal 45 sampai 50 derajat Celsius).</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan katup pengatur aliran air otomatis (modulating water valve) yang membaca suhu reservoir memastikan konsumsi air utilitas sebanding dengan beban panas aktual serta mencegah pendinginan oli berlebihan. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyetelan: (1) pasang sensor kapiler di area oli terwakili (bukan dekat saluran dingin); (2) set bukaan penuh di atas target kerja 50 derajat Celsius; (3) tambahkan solenoid penutup utama bila pompa mati agar air tidak terus menetes malam hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan water modulating valve pada 4 HPU mesin press memangkas pemakaian air menara pendingin sebesar 45 persen sekaligus menjaga suhu oli tetap stabil di rentang 48 sampai 52 derajat Celsius sepanjang hari. Latihan: identifikasi satu risiko kegagalan dominan pada topik katup pengatur air otomatis (water modulating valve) dan penghematan air beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan perpipaan menara pendingin terpusat pabrik.</p>
  <h4>Keterkaitan</h4><p>Setara perannya dengan sakelar suhu kipas pada Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Membuka penuh keran manual air pendingin sepanjang 24 jam tanpa pengatur suhu sehingga suhu oli jatuh ke 25 derajat Celsius.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi dan pencegahan bahaya kebocoran air ke dalam oli</h3></summary>
  <p><strong>Catatan:</strong> Risiko paling mahal dari pendingin air-oli: emulsi air yang merusak bantalan pompa dan katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tanda visual kebocoran internal dan prinsip keselamatan tekanan air terhadap oli.</p>
  <h4>Poin bahasan</h4><p>Tanda emulsi: oli berubah keruh seperti kopi susu; bila oli bertekanan lebih tinggi dari air saat berjalan, oli bocor ke air (tampak kilau minyak di saluran buang air); bila mesin mati sementara air bertekanan lebih tinggi, air menyusup masuk ke dalam oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Bahaya terbesar penukar panas air-oli adalah kerusakan tabung/pelat internal yang mencampurkan air pendingin ke dalam oli hidrolik, membentuk emulsi perusak sifat pelumasan dan pemicu karat sistemik. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan pencegahan ganda: (1) pasang solenoid penutup suplai air yang terputus otomatis saat motor pompa berhenti; (2) periksa rutin gelas duga oli (adanya keruh susu) serta keluaran air (adanya bercak minyak); (3) jaga air bersih dan pH netral.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah HPU mengalami kerusakan dua pompa dalam setahun. Penyelidikan mengungkap tabung tembaga cooler retak tipis akibat korosi; setiap malam saat pompa mati, tekanan air 4 bar mendorong air masuk perlahan ke tangki oli. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian kimia oli di laboratorium (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemantauan gelas duga tangki pada Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan saluran suplai air tetap bertekanan semalaman saat pompa hidrolik sedang mati.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan kerak kapur (fouling) dan pengurasan saat musim dingin</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sisi air agar tidak tersumbat lumpur mineral atau pecah membeku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan saringan air kasar di hulu pendingin dan jadwal pembersihan berkala sisi air.</p>
  <h4>Poin bahasan</h4><p>Pasang saringan Y-strainer di jalur masuk air dingin; jaga kecepatan aliran air cukup tinggi untuk mencegah endapan tetapi tidak memicu erosi tembaga; sediakan keran kuras di titik terendah sisi air untuk perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan kerak mineral (scaling) setipis 1 mm pada dinding pipa pendingin dapat memangkas efisiensi perpindahan kalor secara tajam sehingga perawatan kualitas air dan pengurasan berkala wajib dilakukan. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek perawatan: (1) catat suhu masuk dan keluar air/oli saat cooler masih baru sebagai patokan awal; (2) bila beda suhu masuk-keluar air mengecil sementara suhu oli naik, curigai kerak atau penyumbatan; (3) bersihkan atau lakukan chemical descaling yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pabrik di area air sadah, penambahan Y-strainer 500 µm dan jadwal pembilasan kimiawi lembut tiap 6 bulan menjaga suhu oli tetap di 50 derajat Celsius sepanjang umur operasional 5 tahun. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait pencegahan kerak kapur (fouling) dan pengurasan saat musim dingin pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengolahan kimia air boiler/chiller industri.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pengendalian temperatur sebelum masuk ke pembahasan akumulator pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan suhu masuk-keluar air dan terus menaikkan laju aliran air yang justru mempercepat erosi korosi dinding tabung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Akumulator Hidrolik: Prinsip, Jenis, dan Fungsi Utama</h2></summary>
<p><strong>Catatan:</strong> Memahami tiga keluarga akumulator berbasis gas (bladder, piston, diaphragm), hukum gas nitrogen, dan larangan keras pemakaian oksigen.</p>
  <details>
  <summary><h3>A. Fungsi utama akumulator di luar penyimpanan energi darurat</h3></summary>
  <p><strong>Catatan:</strong> Kapasitor hidrolik yang menjalankan empat tugas berharga di dalam sirkuit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran akumulator sebagai penyimpan energi tambahan, peredam denyutan, kompensator kebocoran, dan penyerap kejut.</p>
  <h4>Poin bahasan</h4><p>1) Suplai debit puncak (menurunkan ukuran pompa dan motor); 2) Penyimpan energi darurat (menutup katup/menurunkan beban saat listrik mati); 3) Peredam denyutan pompa dan kejut water hammer; 4) Kompensator kebocoran/ekspansi termal pada rangkaian penjepit.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulator hidrolik adalah bejana bertekanan yang menyimpan energi potensial fluida tak-termampatkan dengan memanfaatkan kemampatan gas inert (nitrogen kering), pegas mekanis, atau beban gravitasi. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mengidentifikasi fungsi dalam skema: (1) dipasang dekat pompa tanpa katup pemisah = peredam denyutan; (2) dipasang paralel cabang kerja dengan blok pengaman = suplai puncak/darurat; (3) dipasang pada sirkuit penjepit tertutup = kompensator kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pemotong gulungan kertas, akumulator 10 L membantu memasok aliran cepat 1 detik pemotongan sehingga pabrik hanya perlu memasang pompa 15 L/menit alih-alih 60 L/menit—menghemat daya listrik dan panas. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria fungsi utama akumulator di luar penyimpanan energi darurat, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan bejana tekan baja penuh menurut kode ASME/PED.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simbol akumulator dari Buku 02 Bab 12 ke aplikasi teknis nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira akumulator berfungsi untuk menambah tekanan maksimum melebihi setelan katup relief pompa.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan akumulator bladder, piston, dan diaphragm</h3></summary>
  <p><strong>Catatan:</strong> Memilih konstruksi pemisah gas-oli yang tepat sesuai respons waktu dan rasio tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelebihan dan batasan antara tipe kantung karet (bladder), piston geser, dan membran (diaphragm).</p>
  <h4>Poin bahasan</h4><p>Bladder (respons sangat cepat, bebas gesekan, cocok redam denyutan, rasio P2/P0 terbatas sekitar 4:1); Piston (tahan volume sangat besar, rasio kompresi tinggi, laju bocor gas sangat rendah, respons sedikit lebih lambat karena gesekan seal); Diaphragm (kecil, murah, ringan, sangat awet untuk peredam kejut dan kompensasi kebocoran, volume terbatas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan jenis pemisah gas-oli ditentukan oleh kombinasi volume berguna, kecepatan respons, rasio tekanan maksimum terhadap pratekanan (P2/P0), serta kemudahan servis di lapangan. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pemilihan ringkas: (1) butuh volume besar di atas 40 L atau laju tekanan tinggi = piston; (2) butuh respons milidetik peredam pulsa dan suplai cepat menengah = bladder; (3) butuh ukuran mini 0,1 sampai 4 L ekonomis = diaphragm.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pengereman darurat turbin air bervolume 120 L memakai akumulator piston vertikal agar dapat diawasi posisi pistonnya dengan sensor magnetik, sementara peredam pulsa di dekat pompa roda gigi memakai akumulator diaphragm 0,75 L. Latihan: identifikasi satu risiko kegagalan dominan pada topik perbandingan akumulator bladder, piston, dan diaphragm beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jenis elastomer NBR/FKM/EPDM secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan ukuran dan pratekanan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan akumulator bladder di atas batas rasio kompresi 4:1 sehingga kantung karet terjepit pecah di katup poppet bawah.</p>
  </details>
  <details>
  <summary><h3>C. Kewajiban nitrogen kering dan bahaya ledakan oksigen/udara biasa</h3></summary>
  <p><strong>Catatan:</strong> Satu aturan keselamatan mutlak tanpa pengecualian dalam dunia akumulator hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hanya nitrogen kering murni yang diizinkan untuk pratekanan (precharge) gas akumulator.</p>
  <h4>Poin bahasan</h4><p>Gunakan hanya nitrogen kering (N2) kemurnian industri (umumnya minimal 99,5% atau lebih baik); dilarang keras menggunakan oksigen (O2) atau udara bertekanan biasa karena kombinasi oksigen + uap oli + kompresi adiabatik cepat memicu ledakan hebat efek diesel.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar keselamatan ISO 4413:2010 mewajibkan pengisian gas akumulator hanya dengan gas inert nitrogen kering dan secara tegas melarang penggunaan oksigen maupun udara bertekanan karena bahaya penyalaan spontan (ledakan efek diesel) saat oli dan oksigen terkompresi cepat. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keselamatan tabung pengisi: (1) pastikan tabung gas berlabel jelas NITROGEN (bukan oksigen atau udara kompresor); (2) gunakan regulator tekanan tinggi khusus N2 beserta selang uji; (3) selalu periksa label larangan O2 di bodi akumulator.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kecelakaan fatal pernah terjadi di bengkel ketika teknisi menggunakan tabung oksigen las untuk mengisi pratekanan akumulator 100 bar; begitu pompa dijalankan, kabut oli tipis di balik bladder yang retak langsung meledak menghancurkan bejana. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi penyimpanan tabung gas industri.</p>
  <h4>Keterkaitan</h4><p>Menegaskan peringatan tanda segitiga putih pada simbol akumulator di Buku 02 Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengisi pratekanan akumulator memakai kompresor udara bengkel lalu mengira aman karena tekanannya hanya beberapa bar.</p>
  </details>
  <details>
  <summary><h3>D. Posisi pemasangan fisik dan larangan modifikasi las pada bejana tekan</h3></summary>
  <p><strong>Catatan:</strong> Aturan pemasangan mekanis agar kantung karet dan seal bekerja awet dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui orientasi pemasangan vertikal/miring yang dianjurkan serta larangan keras mengelas bodi akumulator.</p>
  <h4>Poin bahasan</h4><p>Bladder umumnya wajib dipasang vertikal dengan port oli menghadap ke bawah; piston ideal vertikal (port oli bawah agar seal terlumasi oli); dilarang mengebor, mengelas, atau menggerinda bodi bejana tekan bersertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemasangan vertikal dengan katup fluida di bawah menjaga kantung bladder atau piston beroperasi simetris tanpa gaya gesek samping berlebih, sedangkan modifikasi panas seperti pengelasan pada dinding bejana merusak perlakuan panas baja dan membatalkan sertifikasi keselamatannya. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemasangan aman: (1) gunakan klem karet peredam getaran resmi pabrikan (bukan mengelas braket langsung ke tabung); (2) sediakan ruang atas untuk akses katup pengisi nitrogen; (3) beri tanda peringatan energi tersimpan di depan panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang memasang akumulator bladder secara mendatar mengalami sobeknya kantung karet setelah 3 bulan akibat gesekan sisi atas cangkang baja setiap kali mengisi dan mengosongkan oli. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait posisi pemasangan fisik dan larangan modifikasi las pada bejana tekan pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi getaran dudukan klem baja.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum membahas prosedur pengukuran dan pengisian pratekanan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengelas braket dudukan atau pelat nama langsung ke permukaan luar cangkang baja akumulator.</p>
  </details>
  <details>
  <summary><h3>E. Pratekanan nitrogen (P0) dan rasio kerja P0–P1–P2</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tekanan isi awal nitrogen agar kantung karet tidak membentur dasar atau terjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan tiga tekanan kunci: P0 (pratekanan gas kosong), P1 (tekanan kerja minimum), dan P2 (tekanan kerja maksimum).</p>
  <h4>Poin bahasan</h4><p>Untuk penyimpanan energi: P0 ≈ 0,9 × P1 (pada suhu kerja normal); untuk peredam denyutan pompa: P0 ≈ 0,6 sampai 0,8 × tekanan kerja rata-rata; untuk penyerap kejut/water hammer: P0 ≈ 0,9 × tekanan kerja stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pratekanan nitrogen (P0) adalah tekanan gas di dalam akumulator saat kosong dari fluida pada suhu referensi; menetapkan P0 terlalu tinggi membuat akumulator cepat membentur poppet dasar, sedangkan terlalu rendah membuang volume gas efektif. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menentukan P0 awal: (1) tetapkan tekanan kerja terendah P1 dan tertinggi P2 sistem; (2) pilih P0 = 0,9 × P1 untuk fungsi energi (pastikan rasio P2/P0 masih dalam batas pabrikan, misal kurang dari atau sama dengan 4 untuk bladder); (3) perhatikan koreksi suhu bila mengisi di ruang dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem bertekanan kerja P1 = 100 bar hingga P2 = 160 bar, pratekanan optimal adalah P0 = 0,9 × 100 = 90 bar. Rasio kompresi P2/P0 = 160 / 90 = 1,78, sangat aman di bawah batas maksimum 4:1. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek pratekanan nitrogen (p0) dan rasio kerja p0–p1–p2, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek gas nyata (real gas factor) di atas 250 bar.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk perhitungan ukuran volume V0 pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengisi pratekanan P0 sama persis dengan P2 (160 bar) sehingga oli tidak pernah bisa masuk sama sekali ke dalam akumulator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perhitungan Ukuran Akumulator (Politropik, Isotermal, Adiabatik)</h2></summary>
<p><strong>Catatan:</strong> Menghitung volume nominal gas V0 yang diperlukan dari volume fluida berguna ΔV sesuai kecepatan siklus pengisian dan pengosongan.</p>
  <details>
  <summary><h3>A. Persamaan gas politropik P × V^n = konstan dan arti eksponen n</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kecepatan gerak fluida masuk-keluar akumulator menentukan apakah rumusnya isotermal atau adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai eksponen politropik n untuk proses lambat (isotermal, n = 1,0) versus cepat (adiabatik, n = 1,4 untuk gas nitrogen).</p>
  <h4>Poin bahasan</h4><p>Isotermal (n = 1,0): siklus lambat lebih dari 3 menit sehingga suhu gas tetap; Adiabatik (n = 1,4): siklus cepat beberapa detik sehingga suhu gas berubah drastis; Politropik (1,0 hingga 1,4) untuk proses transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan tekanan dan volume gas nitrogen di dalam akumulator mengikuti hukum politropik P·V^n = konstan, dengan eksponen n = 1,0 pada proses isotermal lambat dan n = 1,4 pada proses adiabatik cepat. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memilih eksponen n: (1) amati durasi pengisian gas (lambat = 1,0); (2) amati durasi pengosongan (darurat/cepat di bawah 1 menit = 1,4); (3) bila ragu, gunakan nilai konservatif yang menghasilkan V0 lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem kompensasi kebocoran penjepit yang melepas oli sedikit demi sedikit selama berjam-jam, proses berlangsung isotermal (n = 1,0). Sebaliknya, pada pengereman darurat 2 detik, proses berlangsung adiabatik (n = 1,4). Latihan: identifikasi satu risiko kegagalan dominan pada topik persamaan gas politropik p × v^n = konstan dan arti eksponen n beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktor kompresibilitas gas nyata (Z-factor) pada tekanan ekstrem di atas 250 bar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar P0–P1–P2 dari Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Selalu memakai rumus isotermal sederhana untuk aplikasi pelepasan cepat darurat sehingga volume V0 terpilih terlalu kecil dan sistem gagal menutup katup.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung volume V0 untuk penyimpanan energi (kasus isotermal vs adiabatik)</h3></summary>
  <p><strong>Catatan:</strong> Contoh perhitungan numerik lengkap dari kebutuhan oli ΔV menjadi ukuran tabung standar katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung volume gas awal V0 yang diperlukan agar akumulator mampu melepas ΔV = 2,0 L antara P2 = 160 bar dan P1 = 100 bar.</p>
  <h4>Poin bahasan</h4><p>V0 = ΔV × (P1/P0)^(1/n1) / [1 − (P1/P2)^(1/n2)]; dengan P0 = 90 bar, P1 = 100 bar, P2 = 160 bar, ΔV = 2,0 L sehingga pada kasus isotermal (n1=n2=1,0): V0 = 5,93 L; kasus pengisian lambat-lepas cepat (n1=1,0, n2=1,4): V0 = 7,79 L.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume nominal gas akumulator (V0) dihitung agar selisih volume gas antara tekanan kerja terendah (V1) dan tertinggi (V2) tepat menyamai kebutuhan volume fluida berguna ΔV. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tekanan absolut (P_abs = P_gauge + 1,013 bar) pada persamaan gas politropik; untuk sistem di atas 50 bar, pemakaian tekanan gauge memberi galat praktis kurang dari 1%. Verifikasi bolak-balik: (1) hitung V1 = V0 × (P0/P1)^(1/n1); (2) hitung V2 = V1 × (P1/P2)^(1/n2); (3) pastikan V1 − V2 = ΔV.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P0 = 90 bar, P1 = 100 bar, P2 = 160 bar, untuk ΔV = 2,0 L: bila isotermal penuh diperoleh V0 = 5,93 L (cek: 90 × 5,93 × (1/100 − 1/160) = 2,000 L). Bila pelepasan cepat adiabatik (n2 = 1,4), diperoleh V0 = 7,79 L (V1 = 7,01 L, V2 = 5,01 L, selisih 2,000 L) sehingga harus dipilih tabung standar 10 L. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan tekanan absolut (bar abs ≈ bar g + 1) saat tekanan sangat rendah; pada tekanan tinggi error bar g relatif kecil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasio kompresi bladder kurang dari atau sama dengan 4:1 pada Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memilih tabung standar 6 L untuk pelepasan darurat cepat karena hanya menghitung pakai rumus isotermal 5,93 L.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan ukuran akumulator peredam denyutan pompa dan penyerap kejut</h3></summary>
  <p><strong>Catatan:</strong> Mengapa akumulator peredam pulsa tidak dihitung memakai selisih ΔV siklus aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal pendekatan praktis memilih ukuran akumulator peredam getaran pipa (pulsation dampener) dan kejut katup.</p>
  <h4>Poin bahasan</h4><p>Peredam denyutan dipasang sedekat mungkin dengan port tekan pompa (T-junction lurus); P0 = 0,6 hingga 0,8 × P_kerja; volume umumnya kecil (0,32 hingga 2,5 L) bergantung volume langkah pompa per putaran dan jumlah piston/gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulator peredam denyutan mengurangi amplitudo gelombang tekanan periodik dari pompa perpindahan positif dengan menyerap puncak aliran dan mengembalikannya saat lembah aliran. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemasangan efektif: (1) pasang sedekat mungkin dengan flensa keluar pompa; (2) hindari leher pipa sempit panjang yang memicu resonansi; (3) setel P0 sekitar 70 persen tekanan kerja rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa roda gigi eksternal 20 cc/rev menimbulkan getaran pipa keras pada 120 bar; pemasangan akumulator diaphragm 0,75 L berpratekanan N2 85 bar langsung memangkas amplitudo denyutan tekanan lebih dari 60 persen. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait pemilihan ukuran akumulator peredam denyutan pompa dan penyerap kejut pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis akustik gelombang frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi energi Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Memasang peredam pulsa jauh di ujung mesin atau di balik katup satu arah sehingga gelombang tekanan pompa tidak pernah teredam.</p>
  </details>
  <details>
  <summary><h3>D. Blok pengaman wajib akumulator (safety block ISO 4413:2010)</h3></summary>
  <p><strong>Catatan:</strong> Tiga katup utama yang wajib dipasang di bawah setiap akumulator bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran katup isolasi, katup pelepas tekanan (relief), dan katup buang (manual/auto bleed).</p>
  <h4>Poin bahasan</h4><p>Katup isolasi (shut-off/ball valve) memisahkan akumulator dari HPU; katup relief tersertifikasi menjaga bejana tidak pecah; katup buang manual + auto-bleed solenoid mengosongkan energi tersimpan saat motor mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar keselamatan ISO 4413:2010 mewajibkan setiap akumulator memiliki sarana isolasi, pengaman tekanan lebih yang tidak dapat diblokir, dan katup pembuangan fluida tersimpan menuju tangki secara aman. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengosongan aman sebelum servis: (1) matikan motor pompa; (2) tutup katup isolasi bila perlu; (3) buka perlahan katup buang manual menuju tangki; (4) verifikasi manometer menunjuk tepat 0 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada HPU mesin press 10 L, blok pengaman terpadu ISO dipasang tepat di bawah flensa akumulator: dilengkapi katup bola berlubang gembok, relief 210 bar tersegel pabrik, serta katup solenoid auto-dump saat listrik darurat ditekan. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek blok pengaman wajib akumulator (safety block iso 4413:2010), lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi segel pabrik katup pelepas bejana tekan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simbol blok pengaman akumulator pada Buku 02 Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Melepas selang hidrolik segera setelah mematikan motor listrik tanpa membuka katup buang akumulator terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur pemeriksaan dan pengisian ulang pratekanan nitrogen (P0)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga pratekanan P0 agar tidak turun diam-diam dan membuat kantung karet sobek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengecekan dan pengisian ulang nitrogen menggunakan charging-and-gauging rig secara aman.</p>
  <h4>Poin bahasan</h4><p>Selalu buang seluruh tekanan OLI ke 0 bar terlebih dahulu sebelum mengukur gas P0; gunakan alat pengisi khusus (charging rig) dengan selang dan katup buang kecil; cek kebocoran katup Schrader memakai air sabun.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran tekanan gas pratekanan (P0) hanya akurat apabila sisi fluida akumulator benar-benar kosong dan bertekanan 0 bar sehingga gas nitrogen memenuhi seluruh ruang internal bejana. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek P0 5 langkah: (1) hentikan pompa dan buka katup buang oli hingga 0 bar; (2) pasang rig pengukur nitrogen; (3) buka perlahan katup gas dan baca P0; (4) bila kurang, tambahkan N2 perlahan dari tabung berregulator; (5) tutup rapat dan uji bocor air sabun.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi rutin mengecek P0 setiap 6 bulan pada suhu ruang; pada akumulator 90 bar yang turun menjadi 70 bar akibat difusi mikro, pengisian ulang 20 bar N2 mengembalikan kapasitas kerja penuh. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria prosedur pemeriksaan dan pengisian ulang pratekanan nitrogen (p0), kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan ganti bladder di dalam cangkang baja.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan checklist pemeliharaan berkala HPU pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengukur pratekanan P0 saat akumulator masih penuh oli bertekanan 150 bar—hasil bacaan manometer gas hanya akan memantulkan tekanan oli 150 bar, bukan P0 sebenarnya.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh temperatur lingkungan terhadap koreksi pengisian pratekanan P0</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan pratekanan akibat perbedaan suhu saat mengisi di bengkel dingin vs suhu operasi hangat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan target pengisian gas P0 menggunakan hukum Charles/Gay-Lussac agar akurat pada suhu kerja sistem.</p>
  <h4>Poin bahasan</h4><p>P0_fill / T_fill(K) = P0_work / T_work(K); karena oli memanas dari 25 derajat Celsius (298 K) ke 55 derajat Celsius (328 K), tekanan gas ikut naik sekitar 10 persen saat beroperasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut hukum gas ideal pada volume tetap (isokorik), tekanan gas nitrogen di dalam akumulator berbanding lurus dengan temperatur absolutnya dalam satuan Kelvin (T_K = T_C + 273,15). (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi suhu: (1) tentukan target P0 pada suhu kerja (misal 90 bar di 55 derajat Celsius = 328 K); (2) hitung P0 saat mengisi di suhu ruang 25 derajat Celsius (298 K): P0_fill = 90 × (298 / 328) ≈ 81,8 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Akumulator diisi tepat 90 bar saat ruang bengkel dingin 20 derajat Celsius (293 K). Begitu HPU berjalan panas di 55 derajat Celsius (328 K), P0 naik menjadi 90 × (328/293) ≈ 100,8 bar—melebihi P1 = 100 bar dan mengganggu pelepasan oli. Latihan: identifikasi satu risiko kegagalan dominan pada topik pengaruh temperatur lingkungan terhadap koreksi pengisian pratekanan p0 beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi gas nyata nitrogen pada tekanan sangat tinggi di atas 250 bar.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan prosedur pengisian pratekanan nitrogen pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai suhu Celsius secara langsung (bukan Kelvin) di dalam rumus perbandingan tekanan gas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Akumulator sebagai Penyimpan Energi Darurat dan Kompensator</h2></summary>
<p><strong>Catatan:</strong> Aplikasi keselamatan akumulator saat listrik pabrik padam, serta kompensasi kebocoran dan ekspansi termal pada rangkaian tertutup.</p>
  <details>
  <summary><h3>A. Sirkuit daya darurat (emergency power) saat listrik padam</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan cadangan fluida bertekanan untuk membawa mesin ke posisi aman tanpa daya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami syarat pemisahan check valve agar energi akumulator tidak bocor balik ke pompa yang mati.</p>
  <h4>Poin bahasan</h4><p>Check valve searah dipasang di hulu akumulator mencegah oli balik memutar pompa; katup solenoid darurat NO/NC membuka aliran akumulator ke aktuator posisi aman begitu tegangan jatuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian penyimpanan energi darurat memasangkan check valve isolasi di jalur suplai agar volume fluida bertekanan di dalam akumulator tetap tersedia penuh saat motor listrik pompa berhenti mendadak. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji kesiapan darurat: (1) isi penuh akumulator hingga P2; (2) simulasikan pemutusan listrik panel; (3) ukur apakah katup darurat benar-benar mampu menyelesaikan langkah penuh aman dan catat tekanan sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tungku peleburan baja, akumulator 20 L menjaga kemampuan menutup pintu penahan logam cair secara penuh dalam 3 detik bila listrik PLN padam dan genset belum menyala. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait sirkuit daya darurat (emergency power) saat listrik padam pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar keselamatan fungsional PLr/SIL elektronik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan check valve satu arah dari Buku 02 Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan check valve pemisah sehingga saat pompa berhenti, tekanan akumulator langsung hilang melintasi celah pompa roda gigi.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi kebocoran dan pemuaian termal pada rangkaian penjepit</h3></summary>
  <p><strong>Catatan:</strong> Menjaga gaya jepit tetap stabil berjam-jam tanpa membiarkan pompa terus berputar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana akumulator kecil mengganti rembesan mikro seal dan menyerap kenaikan tekanan akibat sinar matahari/panas mesin.</p>
  <h4>Poin bahasan</h4><p>Akumulator kecil 0,5 hingga 2 L dipasang di sisi jepit setelah check valve; saat oli mendingin atau sedikit bocor, akumulator mendorong balik menjaga tekanan; saat oli memuai panas, gas menyerap kelebihan volume.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sirkuit penahan tekanan jangka panjang, akumulator berfungsi ganda sebagai kompensator volume kebocoran mikro dan peredam lonjakan tekanan akibat ekspansi termal fluida terjebak. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan cepat: (1) hitung estimasi laju bocor internal selama durasi tahan; (2) hitung pemuaian termal ΔV ≈ 0,0007 × V_pipa × ΔT; (3) pilih ukuran akumulator berdasar jumlah keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja jepit cetakan komposit membutuhkan tekanan tahan 100 bar selama 4 jam dengan pompa mati. Akumulator diaphragm 1 L ber-P0 85 bar menjaga tekanan di rentang 95 sampai 105 bar tanpa satu kali pun menyalakan pompa. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek kompensasi kebocoran dan pemuaian termal pada rangkaian penjepit, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi elastomer anti-ekstrusi pada seal silinder.</p>
  <h4>Keterkaitan</h4><p>Melengkapi empat fungsi utama akumulator Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengunci oli di dalam silinder tanpa akumulator pada lingkungan yang terkena panas matahari siang sehingga tekanan melonjak liar memecahkan selang.</p>
  </details>
  <details>
  <summary><h3>C. Unloading otomatis dengan akumulator dan sakelar tekanan</h3></summary>
  <p><strong>Catatan:</strong> Cara menghemat listrik dengan hanya menjalankan pengisian pompa saat tekanan turun ke P1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca logika kerja sakelar tekanan (atau unloading valve) yang memutus beban pompa begitu mencapai P2.</p>
  <h4>Poin bahasan</h4><p>Pompa mengisi akumulator hingga tekanan P2, lalu sakelar/unloading valve melepas beban pompa ke tangki, kemudian sistem memakai oli dari akumulator hingga tekanan turun ke P1, maka pompa mengisi ulang hingga P2.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem pengisian-pelepasan (charging-unloading) memanfaatkan akumulator dan katup pembongkar beban agar pompa berkapasitas kecil dapat melayani puncak kebutuhan secara hemat energi. (Rujukan: Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selisih pita tekanan: (1) jaga jarak P2 − P1 cukup lebar agar pompa tidak cepat hidup-mati (chattering); (2) pastikan check valve memisahkan jalur akumulator dari jalur unloading.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan P1 = 100 bar dan P2 = 160 bar, pompa kecil 10 L/menit mengisi akumulator selama 12 detik, lalu beristirahat tanpa beban selama 48 detik sementara aktuator mengambil energi tersimpan. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria unloading otomatis dengan akumulator dan sakelar tekanan, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghematan daya motor VFD inverter.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke pembahasan katup unloading di Buku 02 Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel selisih P2 dan P1 terlalu sempit (misalnya 5 bar) sehingga kontaktor motor listrik atau katup unloading cepat aus akibat switching terlalu sering.</p>
  </details>
  <details>
  <summary><h3>D. Indikasi awal kerusakan bladder atau seal piston di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cara mengenali akumulator bocor gas sebelum terjadi lonjakan tekanan fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala rusaknya kantung bladder/seal piston dari gejala kebocoran katup eksternal.</p>
  <h4>Poin bahasan</h4><p>Gejala klasik: siklus pompa isi-lepas menjadi sangat cepat (chattering); selang bergetar hebat; manometer melompat liar dari P1 ke P2 dalam sekejap; tekanan P0 selalu turun tiap kali diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan pemisah gas-oli (kantung bladder sobek atau seal piston bocor) menghilangkan fungsi bantal kompresi nitrogen sehingga akumulator bertingkah seperti ruang oli kaku yang memicu osilasi tekanan cepat. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji cepat: (1) amati kecepatan gerak jarum manometer saat katup terbuka; (2) hentikan sistem dan ukur ulang P0 setelah oli dikosongkan ke 0 bar; (3) bila oli keluar melalui pentil gas atas, dipastikan bladder/seal bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebuah press, jarum manometer yang biasanya meluncur naik halus 8 detik tiba-tiba melonjak ke 160 bar dalam kurang dari 1 detik; pemeriksaan membuktikan kantung bladder sobek dan oli merembes ke katup gas. Latihan: identifikasi satu risiko kegagalan dominan pada topik indikasi awal kerusakan bladder atau seal piston di lapangan beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian ultrasonik ketebalan cangkang baja.</p>
  <h4>Keterkaitan</h4><p>Mendukung rutinitas pemeliharaan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Terus menambahkan gas nitrogen setiap minggu tanpa menyelidiki mengapa P0 selalu turun cepat.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan bahaya dan pembuangan akhir akumulator kedaluwarsa</h3></summary>
  <p><strong>Catatan:</strong> Aturan keamanan fisik dan pelabelan pada bejana tekan bersertifikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin operator dan teknisi selalu sadar akan keberadaan tekanan tersimpan di dekat akumulator.</p>
  <h4>Poin bahasan</h4><p>Stiker peringatan 'AWAS: BEJANA BERTEKANAN — hanya NITROGEN kering'; cantumkan P0 dan tanggal cek terakhir pada tag aluminium; akumulator bekas wajib dikosongkan total sebelum dibuang/daur ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4413:2010 mengharuskan identifikasi bahaya energi tersimpan dipasang jelas pada komponen akumulator serta mencantumkan instruksi pengosongan aman sebelum pemeliharaan atau pelepasan. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist label: (1) nilai pratekanan P0 (bar) pada suhu referensi; (2) jenis gas (N2); (3) larangan oksigen; (4) tanggal uji berkala terakhir; (5) instruksi merujuk ke katup buang manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap akumulator di lini produksi pabrik diberi pelat gantung laminasi tahan oli bertuliskan 'P0 = 90 bar N2 | Cek: 12-2026 | Tutup &amp; buang lewat 0S2 sebelum buka selang'. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masa berlaku sertifikat inspeksi bejana tekan antar-negara.</p>
  <h4>Keterkaitan</h4><p>Menutup blok akumulator sebelum masuk ke perpipaan, selang, dan fitting pada Bab 13 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengecat ulang bodi akumulator menutupi pelat nama baja asli pabrikan sehingga batas tekanan maksimumnya hilang tidak terbaca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Dasar Perpipaan Hidrolik: Kecepatan Aliran dan Ukuran Pipa</h2></summary>
<p><strong>Catatan:</strong> Menghitung diameter dalam (ID) pipa dan selang agar tidak timbul panas berlebih, penurunan tekanan tinggi, atau kavitasi hisap.</p>
  <details>
  <summary><h3>A. Batas kecepatan aliran fluida yang dianjurkan per fungsi saluran</h3></summary>
  <p><strong>Catatan:</strong> Angka panduan industri untuk saluran hisap, saluran balik, dan saluran tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih batas kecepatan aliran maksimum (m/s) agar kerugian gesek dan risiko kavitasi terkendali.</p>
  <h4>Poin bahasan</h4><p>Saluran hisap (suction): 0,6 hingga 1,2 m/s (maksimal absolut 1,5 m/s); Saluran balik (return): 1,5 hingga 3,0 m/s; Saluran tekan (pressure): 3,0 hingga 6,0 m/s (tergantung tekanan kerja).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kecepatan aliran hidrolik yang dianjurkan menetapkan rentang aman untuk meminimalkan kehilangan tekanan akibat gesekan, turbulensi pembangkit panas, serta kevakuman hisap penyebab kavitasi pompa. (Rujukan: Esposito, 2014, Bab 6.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan kategori: (1) identifikasi fungsi garis (hisap, balik, atau tekan); (2) gunakan batas bawah untuk pipa panjang atau oli sangat dingin/kental; (3) perhatikan debit puncak sesaat dari silinder besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem pompa 40 L/menit, pipa isap berdiameter dalam (ID) 25 mm memberi kecepatan 1,36 m/s (batas atas agak ketat untuk start dingin), sedangkan ID 32 mm lebih tenang di bawah 0,9 m/s. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek batas kecepatan aliran fluida yang dianjurkan per fungsi saluran, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kerugian tekanan minor siku 90 derajat secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama rumus pemilihan ukuran pipa di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai ukuran pipa yang sama persis untuk saluran hisap dan saluran tekan sehingga kecepatan isap terlalu kencang dan memicu kavitasi.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung diameter dalam pipa minimum dari debit Q</h3></summary>
  <p><strong>Catatan:</strong> Rumus praktis mengubah liter per menit (L/menit) menjadi kecepatan m/s dan diameter mm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan fluida aktual pada berbagai diameter dalam (ID) pipa baja atau selang fleksibel.</p>
  <h4>Poin bahasan</h4><p>Q (m³/s) = Q_L/menit / 60.000; A = π × d² / 4; v = Q / A; contoh terhitung untuk Q = 40 L/menit: ID 25 mm (hisap) menghasilkan 1,36 m/s; ID 20 mm (balik) menghasilkan 2,12 m/s; ID 16 mm (tekan) menghasilkan 3,32 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan rata-rata aliran fluida di dalam pipa bundar berpenampang penuh sama dengan laju alir volumetrik dibagi luas penampang dalam pipa berdasarkan prinsip kontinuitas. (Rujukan: Esposito, 2014, Bab 6.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan cepat: (1) konversi debit L/menit ke m³/s dibagi 60.000; (2) ubah diameter dalam mm ke meter dibagi 1.000 lalu hitung luas π·d²/4; (3) bagi debit dengan luas untuk memperoleh v (m/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa 40 L/menit (0,0006667 m³/s): pipa tekan ID 16 mm menghasilkan kecepatan 3,32 m/s (sangat ideal dalam koridor 3 sampai 6 m/s); pipa balik ID 20 mm menghasilkan 2,12 m/s (ideal di koridor 1,5 sampai 3 m/s). Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria menghitung diameter dalam pipa minimum dari debit q, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ketebalan lapisan kekasaran dalam pipa tua berkarat.</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi pembelian selang dan pipa baja pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter luar (OD) pipa alih-alih diameter dalam (ID) dalam rumus luas penampang sehingga kecepatan aktual jauh lebih tinggi dari hitungan.</p>
  </details>
  <details>
  <summary><h3>C. Pipa baja kaku (rigid tubing) versus selang fleksibel (hose)</h3></summary>
  <p><strong>Catatan:</strong> Kapan memilih pipa baja mulus bertekuk dan kapan wajib menggunakan selang karet berjalin kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya, daya tahan panas, kemudahan getaran, dan kepraktisan instalasi antara pipa kaku dan selang.</p>
  <h4>Poin bahasan</h4><p>Pipa baja seamless: disipasi panas lebih baik, murah untuk jalur panjang lurus, tidak mengembang oleh denyutan, butuh bender/klem rapi; Selang fleksibel: meredam getaran pompa, wajib untuk aktuator bergerak, umur terbatas akibat penuaan karet.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan antara pipa baja kaku dan selang hidrolik fleksibel ditentukan oleh ada tidaknya gerak relatif antar komponen, paparan getaran, suhu ruang, serta kemudahan pemasangan. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 6.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis hibrida HPU: (1) gunakan selang pendek fleksibel tepat di keluaran pompa untuk memutus rambatan getaran ke kerangka mesin; (2) gunakan pipa baja kaku di sepanjang badan mesin; (3) kembali pakai selang untuk menyambung ke silinder bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skid HPU modern, getaran pompa 180 bar diputus memakai selang fleksibel sepanjang 50 cm menuju blok manifold tetap, kemudian disalurkan ke stasiun jauh lewat pipa baja seamless 20×2,5 mm. Latihan: identifikasi satu risiko kegagalan dominan pada topik pipa baja kaku (rigid tubing) versus selang fleksibel (hose) beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar metalurgi baja karbon St37.4 atau stainless 316L.</p>
  <h4>Keterkaitan</h4><p>Mendasari aturan tata letak klem anti-getar pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan pompa langsung ke manifold kaku memakai pipa baja pendek tanpa segmen fleksibel sehingga suara dengung bergetar keras ke seluruh lantai pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Batas tekanan kerja (working pressure) dan faktor keamanan pecah (4:1)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan working pressure, proof pressure, dan minimum burst pressure pada selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rating tekanan kerja selang selalu lebih tinggi dari setelan relief utama termasuk lonjakan puncak.</p>
  <h4>Poin bahasan</h4><p>Faktor keamanan selang hidrolik standar umumnya 4:1 (tekanan pecah minimal 4 kali tekanan kerja maksimum); periksa batas tekanan pada pelat cetak memanjang di kulit luar selang (layline).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut standar keselamatan hidrolik industri ISO 4413:2010, selang dan pipa tekan wajib memiliki rating tekanan kerja maksimum minimal setara atau lebih tinggi dari setelan maksimum katup pelepas tekanan (relief). (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kesesuaian 3 detik: (1) baca setelan relief maksimum (misal 180 bar); (2) baca tulisan layline selang (misal WP 215 bar / 3120 psi); (3) pastikan WP selang lebih besar dari setelan relief dan suhu kerja cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin press 180 bar memakai selang 2SN ukuran DN16 yang bertuliskan WP 250 bar; dengan rasio aman 4:1, selang baru akan pecah secara teoretis di kisaran 1.000 bar—memberi margin aman terhadap lonjakan transien. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur uji tekanan pabrik selang SAE 100R / EN 853.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pemasangan fitting crimp pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengganti selang bocor di lapangan hanya dengan mencocokkan ukuran ulir konektor tanpa membaca rating tekanan kerjanya (layline).</p>
  </details>
  <details>
  <summary><h3>E. Penandaan selang, klem pipa, dan pencegahan gesekan luar</h3></summary>
  <p><strong>Catatan:</strong> Penyebab paling umum selang hidrolik pecah sebelum waktunya adalah gesekan eksternal, bukan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pelindung spiral (spiral guard), selongsong anti-pecah (burst sleeve), dan klem jarak teratur.</p>
  <h4>Poin bahasan</h4><p>Jarak klem pipa baja lazim sekitar 1 hingga 1,5 m; beri pelindung spiral pada selang yang berpotensi bergesekan dengan baja tajam; pasang selongsong nilon pengaman (line-of-sight) untuk selang dekat wajah operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Penopangan mekanis pipa baja kaku—menggunakan blok klem polipropilena berjarak tetap dan pelabelan nomor jalur sesuai skema—mencegah kelelahan getaran serta memudahkan penelusuran saat perawatan; pelindung selang fleksibel dibahas terpisah pada Bab 15. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist keselamatan jalur selang: (1) pastikan tidak ada selang menyentuh tepi tajam baja; (2) beri pelindung burst sleeve di dekat posisi operator berdiri; (3) klem semua pipa kaku pada titik tetap tanpa tegangan paksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pipa baja kaku OD 22 mm sepanjang 4 m, klem penyangga dipasang tiap 1,2 m dengan pelabelan nomor jalur identik skema sehingga getaran pompa tidak melonggarkan sambungan ulir. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait penandaan selang, klem pipa, dan pencegahan gesekan luar pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur medis penanganan luka injeksi cairan bertekanan.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke praktik perutean selang yang benar pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengikat dua selang yang bergerak saling bersilangan memakai kabel tis plastik biasa yang justru mengiris kulit selang dalam beberapa minggu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Fitting, Konektor, dan Segel Sambungan Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Mengenali keluarga ulir paling sering ditemui (BSP, NPT, Metric, SAE/JIC, ORFS) agar tidak merusak port blok manifold.</p>
  <details>
  <summary><h3>A. Membedakan mekanisme segel: ulir tirus vs dudukan kerucut vs O-ring muka</h3></summary>
  <p><strong>Catatan:</strong> Mengapa melilitkan selotip PTFE (teflon tape) pada semua fitting justru mencemari sistem hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tiga cara utama sambungan hidrolik menyegel tekanan agar tidak salah menambahkan selotip.</p>
  <h4>Poin bahasan</h4><p>Ulir tirus (NPT/BSPT): menyegel lewat deformasi ulir logam; Kerucut logam-ke-logam (JIC 37°, BSPP 60°): menyegel di kerucut dalam, ulir hanya penarik; O-ring Face Seal (ORFS): menyegel lewat cincin O-ring datar paling tahan getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Identifikasi mekanisme segel sambungan hidrolik sangat penting karena ulir sejajar ber-kerucut atau ber-O-ring tidak menyegel di celah ulirnya sehingga penambahan pita PTFE justru dapat terpotong masuk menyumbat katup. (Rujukan: ISO 4413:2010; ISO 8434.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pakai pita PTFE: (1) jangan gunakan PTFE pada JIC, ORFS, atau BSPP bermuka kerucut; (2) bila terpaksa pada ulir tirus NPT/BSPT, sisakan 2 ulir paling ujung bebas pita agar serpihan tidak rontok ke oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi melilitkan teflon tape tebal pada fitting JIC 37° yang bocor; bukannya berhenti, potongan pita tergunting masuk ke spul katup proporsional dan memacetkan mesin seharga ratusan juta rupiah. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria membedakan mekanisme segel: ulir tirus vs dudukan kerucut vs o-ring muka, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel dimensi ulir inci/metrik lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan perpipaan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan terus fitting JIC 37° yang dudukan kerucutnya sudah tergores sampai mur pecah belah alih-alih mengganti fittingnya.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga konektor populer: JIC 37°, ORFS, BSPP, dan Metric 24° (DIN)</h3></summary>
  <p><strong>Catatan:</strong> Ciri visual cepat membedakan empat konektor standar dunia yang sering bercampur di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis fitting menggunakan jangka sorong (diameter luar ulir) dan alat ukur pitch ulir.</p>
  <h4>Poin bahasan</h4><p>JIC (SAE J514): flare kerucut 37°, ulir UNF; ORFS (ISO 8434-3): muka rata beralur O-ring, sangat anti-bocor getaran; BSPP (G): ulir sejajar sudut 55°, sering pakai seal bonded washer (Dowty); DIN 24° (ISO 8434-1): ulir metrik dengan kerucut dalam 24° dan cincin potong/O-ring.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO 8434 mengelompokkan sambungan tabung logam modern seperti kerucut 24 derajat (metrik/DIN) dan O-ring face seal (ORFS) yang tahan tekanan tinggi dan mudah dibongkar-pasang berulang kali. (Rujukan: ISO 4413:2010; ISO 8434-1/3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi 3 langkah sebelum memesan pengganti: (1) ukur diameter luar ulir; (2) cek pitch memakai thread gauge (metrik vs TPI inci); (3) periksa sudut dan bentuk permukaan penyegelan (kerucut 37°, kerucut 24°, muka rata O-ring).</p>
  <h4>Contoh &amp; latihan</h4><p>Selang buatan Eropa memakai ulir BSPP 1/2 inci dengan Dowty washer, sedangkan mesin buatan AS memakai ulir JIC 3/4-16. Keduanya terlihat hampir sama ukurannya tetapi tidak boleh disambung paksa tanpa adaptor. Latihan: identifikasi satu risiko kegagalan dominan pada topik keluarga konektor populer: jic 37°, orfs, bspp, dan metric 24° (din) beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas torsi pengencangan spesifik untuk tiap ukuran mur.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan pencampuran ulir pada instalasi HPU Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menyambung ulir BSPP sudut 55° ke dalam lubang NPT sudut 60° karena merasa putaran awalnya masih masuk.</p>
  </details>
  <details>
  <summary><h3>C. Flensa SAE empat baut untuk saluran debit besar tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pipa ukuran di atas 1 inci lebih baik memakai flensa dibanding ulir raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali flensa SAE Code 61 (tekanan standar) dan Code 62 (tekanan tinggi) beserta perawatan O-ringnya.</p>
  <h4>Poin bahasan</h4><p>Flensa terbelah (split flange) menjepit kepala tabung ber-O-ring datar ke blok manifold; Code 61 untuk sekitar 200 hingga 350 bar tergantung ukuran; Code 62 untuk 420 bar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sambungan flensa empat baut ISO 6162 / ISO 6164 menyediakan koneksi anti-bocor yang mudah dikencangkan dengan kunci pas standar pada pipa berdiameter besar tanpa memerlukan torsi raksasa. (Rujukan: ISO 4413:2010; ISO 6164.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengencangan flensa: (1) lumasi O-ring dengan sedikit oli bersih dan pastikan duduk rapi di alur; (2) pasang baut silang bertahap (diagonal) agar muka flensa sejajar rata tidak terjepit miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran keluar pompa piston 40 L/menit pada 280 bar memakai flensa SAE Code 62 ukuran 3/4 inci sehingga dapat dilepas dengan kunci L dalam dua menit saat servis pompa. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dimensi pola baut setiap ukuran flensa DN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode port pompa pada Buku 02 Bab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan dua baut sisi kiri penuh terlebih dahulu hingga flensa miring dan memotong O-ring.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan fitting selang tetap (crimped) vs reusable (field-attachable)</h3></summary>
  <p><strong>Catatan:</strong> Keamanan sambungan bertekanan tinggi antara pabrikasi mesin crimp dan rakitan darurat lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas pemakaian fitting crimp standar dan syarat perakitan ulang yang aman.</p>
  <h4>Poin bahasan</h4><p>Selang industri bertekanan tinggi wajib menggunakan fitting press (crimped) yang dicrimp sesuai tabel diameter luar selubung (ferrule) pabrikan; pastikan selang dan fitting berasal dari satu sistem merek tervalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemasangan fitting selang bertekanan tinggi harus mengikuti spesifikasi pencrimpan pabrikan yang selaras antara konstruksi selang dan ferrule guna menghindari terlepasnya selang saat bertekanan puncak. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist terima selang baru: (1) periksa bekas crimping rata 360 derajat; (2) pastikan kedua ujung tertutup tutup plastik bersih (capped) agar debu tidak masuk sebelum dipasang; (3) cek panjang dan sudut orientasi elbow.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik mewajibkan setiap selang pengganti yang dikirim dari gudang tertutup cap plastik di kedua ujungnya dan dilengkapi stiker tanggal perakitan serta hasil uji bersih (projectile foam cleaned). Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait perbedaan fitting selang tetap (crimped) vs reusable (field-attachable) pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi cetakan dies mesin crimping.</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin kebersihan perakitan pada Bab 6.D dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur ferrule merek A dengan selang merek B yang ketebalan karet luarnya berbeda sehingga fitting terlepas terlempar saat menerima tekanan 200 bar.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan kebocoran dini: over-torque, under-torque, dan orientasi sudut</h3></summary>
  <p><strong>Catatan:</strong> Mengapa 'mengencangkan sekuat tenaga' sering justru menjadi penyebab utama kebocoran hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami tanda-tanda kerusakan akibat pengencangan berlebih serta pemakaian adaptor elbow yang tepat.</p>
  <h4>Poin bahasan</h4><p>Over-torque melengkungkan kerucut logam dan meretakkan port aluminium; under-torque mengendurkan mur akibat getaran; gunakan kunci torsi dan tahan bodi fitting dengan kunci lawan (backup wrench) saat mengencangkan mur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan sambungan hidrolik paling sering dipicu oleh pengencangan berlebih tanpa kunci penahan lawan sehingga bodi fitting berputar, memuntir selang, atau merusak permukaan kerucut penyegel. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mengencangkan aman: (1) kencangkan tangan sampai duduk rapat; (2) gunakan kunci lawan menahan segi enam fitting; (3) kencangkan dengan kunci torsi atau metode Flats From Finger Tight (FFFT) sesuai katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang tidak memakai kunci penahan lawan membiarkan selang ikut terpuntir 90 derajat saat dikencangkan; beberapa hari kemudian selang retak robek di pangkal ferrule akibat tegangan puntir permanen. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek pencegahan kebocoran dini: over-torque, under-torque, dan orientasi sudut, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formula gesekan ulir pada tabel torsi kering vs berminyak.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke aturan perutean selang bebas puntir pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai pipa sambungan panjang (cheater bar) pada kunci pas saat mengencangkan fitting kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aturan Perutean Selang Hidrolik (Hose Routing Best Practice)</h2></summary>
<p><strong>Catatan:</strong> Lima prinsip visual agar selang tidak terpuntir, tidak tertekuk melebihi radius minimum, dan bebas dari gaya tarik kejut tekanan.</p>
  <details>
  <summary><h3>A. Radius tekuk minimum (minimum bend radius) dan bahaya kink</h3></summary>
  <p><strong>Catatan:</strong> Mengapa selang yang ditekuk terlalu tajam segera remuk anyaman kawat bajanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tekukan tajam dengan menempatkan adaptor sudut 45° atau 90° yang tepat.</p>
  <h4>Poin bahasan</h4><p>Setiap ukuran dan jenis selang memiliki batas radius tekuk minimum R_min di katalog (lazimnya sekitar 6 hingga 10 kali diameter dalam); jangan menekuk selang tepat di ujung pangkal logam ferrule.</p>
  <h4>Definisi &amp; notasi</h4><p>Menekuk selang hidrolik melampaui radius tekuk minimumnya merusak anyaman kawat baja penguat, mempersempit luas aliran fluida, dan memangkas drastis umur kelelahan tekanan selang. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur memeriksa lekukan: (1) berikan segmen lurus minimal 1,5 sampai 2 kali diameter luar selang di belakang pangkal ferrule sebelum mulai melengkung; (2) bila ruang sempit, ganti fitting lurus menjadi elbow 45° atau 90°.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada celah sempit belakang silinder, selang lurus DN12 yang ditekuk tajam mengalami pecah dalam 2 minggu. Mengganti ujungnya dengan fitting elbow 90° menghilangkan tekukan tajam dan selang bertahan bertahun-tahun. Latihan: identifikasi satu risiko kegagalan dominan pada topik radius tekuk minimum (minimum bend radius) dan bahaya kink beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus kekakuan lentur selang berlapis 4-spiral.</p>
  <h4>Keterkaitan</h4><p>Menyambung pilihan fitting Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menarik selang membentuk huruf U tajam untuk menghemat satu buah konektor siku 90°.</p>
  </details>
  <details>
  <summary><h3>B. Larangan keras puntiran selang (twist) pada selang diam maupun bergerak</h3></summary>
  <p><strong>Catatan:</strong> Puntiran sekecil 7 derajat saja dapat memangkas umur pakai selang hingga separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan garis penanda layline di kulit selang untuk memverifikasi nol puntiran saat instalasi.</p>
  <h4>Poin bahasan</h4><p>Layline (tulisan memanjang di sepanjang kulit luar selang) harus tampak lurus mengikuti lekukan, bukan melingkar seperti spiral; pada aktuator bergerak, tekukan wajib terjadi pada satu bidang datar.</p>
  <h4>Definisi &amp; notasi</h4><p>Puntiran aksial (torsion) pada selang hidrolik melonggarkan atau mengencangkan anyaman kawat baja penguat secara tidak merata, mempercepat kerusakan struktural saat menerima siklus tekanan berulang. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi puntiran: (1) ikuti teks layline dari pangkal satu ke pangkal lain; (2) bila melilit berputar, kendurkan mur putar (swivel), luruskan selang, tahan memakai kunci lawan, dan kencangkan kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat komisioning lengan excavator, teknisi memindahkan selang yang menekuk menyilang dua sumbu menjadi lurus satu bidang menggunakan klem tengah sehingga umur selang melonjak 4 kali lipat. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain swivel joint putar 360 derajat tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan ke teknik pengencangan kunci lawan Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selang yang sudah terpasang melintir tetap aman karena tidak langsung bocor saat uji statis.</p>
  </details>
  <details>
  <summary><h3>C. Kelonggaran panjang selang (slack) untuk perubahan panjang akibat tekanan</h3></summary>
  <p><strong>Catatan:</strong> Selang hidrolik memendek hingga 2 hingga 4 persen saat menerima tekanan tinggi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lengkungan kendur kecil agar selang tidak tertarik putus dari ferrule ketika pompa menyala.</p>
  <h4>Poin bahasan</h4><p>Selang ditarik lurus kencang saat tidak bertekanan akan menyentak kuat ketika memendek 2 hingga 4 persen di bawah tekanan kerja 200 bar; sediakan kelonggaran panjang alami (slack) memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat diberi tekanan kerja internal, sebagian jenis selang hidrolik mengalami perubahan panjang (umumnya memendek sekitar 2 hingga 4 persen) sehingga wajib dipasang dengan sedikit kelonggaran alami. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek instalasi: (1) amati selang dalam kondisi 0 bar; (2) pastikan tidak tegang seperti senar gitar melainkan membentuk busur lengkung ringan; (3) hindari terlalu kendur sehingga tersangkut bagian bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah selang tekan lurus sepanjang 2 m di bawah lantai dipasang kencang tanpa lengkungan. Begitu tekanan 210 bar masuk, selang memendek sekitar 4 cm dan menarik lepas ujung crimping dalam sebulan. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait kelonggaran panjang selang (slack) untuk perubahan panjang akibat tekanan pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi diameter selang terhadap kekakuan volumetrik sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip perutean bebas stres Subbab A dan B.</p>
  <h4>Kesalahan umum</h4><p>Memotong selang pas sepanjang jarak lurus antar-port dengan alasan agar terlihat rapi.</p>
  </details>
  <details>
  <summary><h3>D. Menjauhkan selang dari sumber panas ekstrem dan tepi tajam</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan termal dan jarak aman di dekat knalpot, tungku, atau komponen bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang pelindung panas (fire sleeve) dan jalur klem rapi guna mencegah karet getas retak dini.</p>
  <h4>Poin bahasan</h4><p>Temperatur kerja kontinu selang karet standar sekitar −40 hingga +100 derajat Celsius; di dekat sumber panas gunakan selongsong fiberglass berpelapis silikon (heat/fire sleeve); beri jarak aman dari bagian bergerak mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Paparan panas eksternal berlebih mempercepat penuaan dan pengerasan elastomer lapisan luar maupun dalam selang hidrolik sehingga selang menjadi getas dan retak meski tekanannya masih rendah. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist keselamatan panas: (1) pastikan tidak ada selang menyentuh pipa uap, knalpot, atau motor listrik panas; (2) pasang pelindung panas bila jarak dekat; (3) ganti segera selang yang kulit luarnya mulai retak kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin cetak logam panas, selang berdekatan dengan cetakan 250 derajat Celsius dilapisi fire sleeve silikon merah sehingga suhu karet selang tetap berada di bawah 85 derajat Celsius. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek menjauhkan selang dari sumber panas ekstrem dan tepi tajam, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas selang khusus PTFE anyaman baja tahan suhu 230 derajat Celsius.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prinsip perlindungan luar pada Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Mengecat selang karet dengan cat minyak/pelarut keras yang dapat melemahkan struktur karet sintetisnya.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan klem pemisah selang dan prinsip penggantian berkala</h3></summary>
  <p><strong>Catatan:</strong> Mencegah selang melompat liar seperti cambuk dan mengelola umur pakai selang kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jadwal pemeriksaan visual berkala selang tanpa menunggu pecah di tengah jam produksi.</p>
  <h4>Poin bahasan</h4><p>Gunakan klem polimer beralur ganda (twin clamp) agar selang tidak saling bergesekan; periksa retak kulit, melepuh (blistering), rembesan di pangkal ferrule, dan karat kawat penguat; ganti selang sebelum masa layanan habis.</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi berkala terhadap tanda kerusakan fisik luar selang serta penjadwalan penggantian proaktif pada jalur kritis mencegah kecelakaan kerja akibat semprotan cairan bertekanan tinggi. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan periksa visual 4 titik: (1) cek keretakan atau kaku pada kulit luar; (2) cek benjolan/melepuh (tanda lapisan dalam bocor); (3) cek karat pada kawat yang terlihat; (4) cek rembesan oli di pangkal crimping.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim pemeliharaan menetapkan penggantian terencana tiap 5 tahun untuk seluruh selang tekanan utama dekat operator mesin press, meskipun secara kasatmata belum menunjukkan kebocoran. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria penempatan klem pemisah selang dan prinsip penggantian berkala, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar siklus uji impuls selang di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan daftar periksa inspeksi visual pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menunggu selang pecah menyemburkan oli baru menggantinya (strategi run-to-failure) pada mesin bertekanan tinggi di dekat manusia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Tata Letak Terpadu Skid HPU dan Peredaman Kebisingan/Getaran</h2></summary>
<p><strong>Catatan:</strong> Merakit reservoir, pompa, motor, filter, pendingin, akumulator, dan manifold menjadi satu skid rapi, sunyi, dan mudah dirawat.</p>
  <details>
  <summary><h3>A. Pengaturan ruang akses servis dan tinggi kerja ergonomis</h3></summary>
  <p><strong>Catatan:</strong> HPU yang bagus bukan hanya berjalan lancar, melainkan mudah diperiksa dan diperbaiki teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak bebas sekitar skid HPU untuk penggantian elemen filter, pengisian oli, dan pembersihan tangki.</p>
  <h4>Poin bahasan</h4><p>Sediakan ruang kosong minimal 60 hingga 80 cm di sisi gelas duga, pintu akses bersih, kipas pendingin, dan manifold; tempatkan filter dan katup penyetel setinggi pinggang–dada; sediakan penampung tetesan oli (drip tray).</p>
  <h4>Definisi &amp; notasi</h4><p>Tata letak fisik skid HPU yang mempertimbangkan akses pemeliharaan, visibilitas instrumen, serta ruang pembuangan udara pendingin menekan waktu henti servis dan kesalahan manusia. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ergonomi gambar tata letak: (1) bisakah elemen filter diangkat lurus ke atas tanpa menabrak pipa? (2) bisakah gelas duga dilihat tanpa merangkak? (3) adakah jalur selang pembuangan kuras ke jerigen?</p>
  <h4>Contoh &amp; latihan</h4><p>HPU baru didesain ulang dengan meninggikan tutup tangki 20 cm memakai kaki baja sehingga teknisi bisa menaruh bak penampung oli tepat di bawah keran kuras dasar tanpa memiringkan tangki. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan bangunan sipil fondasi pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan tata letak komponen dari Bab 3, Bab 5, Bab 8, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk pipa tekanan melintang tepat di depan pintu akses pembersihan tangki dan di depan gelas duga oli.</p>
  </details>
  <details>
  <summary><h3>B. Kopling poros motor-pompa, bell housing, dan isolasi getaran</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keselarasan poros untuk mencegah bunyi dengung keras dan rusaknya seal pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran bell housing berpusat presisi dan bantalan karet peredam getaran (vibration mounts).</p>
  <h4>Poin bahasan</h4><p>Bell housing aluminium menyatukan motor listrik dan pompa secara konsentris; kopling elastis (spider coupling) menyerap ketidaklurusan mikro dan kejut torsi; dudukan karet isolator (damper pads) di bawah kelompok motor-pompa dan kaki tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan bell housing terstandar dan bantalan isolator getaran memutus rambatan getaran mekanis kelompok motor-pompa agar dinding baja tangki tidak berubah menjadi pengeras suara (soundboard). (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist akustik mekanis: (1) pasang dudukan karet isolator tepat di bawah sub-frame motor-pompa; (2) putus koneksi pipa kaku pompa ke tangki memakai segmen selang pendek; (3) pastikan tidak ada kopling beradu logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan empat dudukan karet isolator di bawah rangka motor 15 kW dan segmen selang pendek di port keluar pompa menurunkan tingkat kebisingan HPU dari 82 dB(A) menjadi 74 dB(A). Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait kopling poros motor-pompa, bell housing, dan isolasi getaran pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengukuran kebisingan ISO 3744 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemakaian selang fleksibel pendek dari Bab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Membaut pompa dan motor listrik secara terpisah di dua sudut pelat tipis yang melentur sehingga poros cepat tidak sejajar.</p>
  </details>
  <details>
  <summary><h3>C. Baki penampung tumpahan oli (drip tray / secondary containment)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lantai pabrik licin berbahaya dan mencemari saluran air limbah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas baki penampung dasar skid untuk menahan rembesan servis dan kebocoran kecil.</p>
  <h4>Poin bahasan</h4><p>Bibir penampung baja di sekeliling bawah skid atau lantai tanggul mini (bund wall) untuk unit besar; memudahkan pengumpulan tetesan saat ganti elemen filter.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyediaan baki penampung tumpahan (drip tray) di bawah HPU membatasi penyebaran oli bocor selama pemeliharaan maupun kegagalan selang sehingga meningkatkan keselamatan kerja dan perlindungan lingkungan. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis desain skid: (1) buat tepi pelat dasar setinggi 30 hingga 50 mm; (2) tambahkan lubang kuras tertutup plug di pojok tray; (3) hindari menyambungnya ke saluran air hujan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skid HPU 200 L di dekat jalur pejalan kaki, bibir tray dasar sedalam 40 mm berhasil menahan seluruh 12 L oli yang menetes saat teknisi mengganti filter tekan tanpa menodai lantai epoksi pabrik. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek baki penampung tumpahan oli (drip tray / secondary containment), lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi penyimpanan tangki bahan bakar besar lingkungan.</p>
  <h4>Keterkaitan</h4><p>Mendukung praktik pemeliharaan bersih Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kebocoran kecil menetes terus ke lantai pabrik dan hanya menutupinya dengan serbuk gergaji kering.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi manifold distribusi, manometer uji, dan pelabelan skid</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan HPU rapi bagai panel instrumen siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan seluruh katup kontrol, titik uji M, dan pelat identifikasi di satu sisi depan panel.</p>
  <h4>Poin bahasan</h4><p>Semua komponen utama diberi tag fisik identik dengan diagram ISO 1219-2 (0Z1, 0P1, 0V1, 0S1); titik uji M1/M2 dikumpulkan di sisi luar aman; label peringatan tekanan, jenis oli (misal ISO VG 46), dan volume tangki terpasang di depan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelabelan lengkap dan penempatan titik uji tekanan terpusat pada satu sisi panel HPU mempercepat proses diagnosis gangguan serta mencegah kesalahan pengisian jenis fluida yang salah. (Rujukan: ISO 4413:2010; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar pelat wajib depan skid: (1) pelat nama unit &amp; tekanan kerja maksimum; (2) jenis oli &amp; kelas viskositas (ISO VG 46); (3) volume tangki liter; (4) skema ISO 1219 ter-laminasi di kotak dokumen samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap skid HPU baru ditempeli stiker mencolok di dekat tutup pengisi bertuliskan 'hanya OLI HIDROLIK ISO VG 46 — KAPASITAS 160 L — ISI lewat FILTER CART' sehingga mencegah salah isi oli kompresor atau oli mesin. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria integrasi manifold distribusi, manometer uji, dan pelabelan skid, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan diagram skema rinci (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan tag fisik dengan kode ISO 1219-2 Buku 02 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan pelat nama polos tanpa mencantumkan grade viskositas oli sehingga shift malam mengisi oli sembarangan saat level turun.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan konfigurasi HPU vertikal vs horizontal</h3></summary>
  <p><strong>Catatan:</strong> Memilih posisi motor-pompa terhadap tangki sesuai luas lantai yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang keunggulan desain motor tegak tercelup (submerged pump) vs motor mendatar di atas tangki (top-mounted) vs pompa di samping (flooded suction).</p>
  <h4>Poin bahasan</h4><p>Top-mounted horizontal (paling mudah diservis, pompa di atas tangki mengisap naik); Submerged vertical (sangat hemat ruang dan senyap karena suara pompa diredam oli, namun servis butuh angkat tutup atas); Side-mounted/flooded suction (terbaik untuk mencegah kavitasi karena level oli di atas port isap pompa).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan orientasi pompa terhadap permukaan oli reservoir mempertemukan kompromi antara kebutuhan ruang lantai, kemudahan akses pemeliharaan, tingkat kebisingan, serta keamanan hisap anti-kavitasi. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan cepat: (1) bila pompa piston aksial besar atau oli kental/dingin maka pilih side-mounted/flooded suction; (2) bila ruang lantai sangat sempit maka pilih vertical submerged; (3) bila unit standar menengah serbaguna maka pilih top-mounted horizontal.</p>
  <h4>Contoh &amp; latihan</h4><p>HPU mesin injeksi 160 L memakai tata letak side-mounted (pompa di samping dasar tangki dengan katup bola isap terbuka penuh) agar pompa piston menerima tekanan isap positif alami sejak detik pertama start. Latihan: identifikasi satu risiko kegagalan dominan pada topik ringkasan perbandingan konfigurasi hpu vertikal vs horizontal beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan klem pipa pompa bawah laut.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman arsitektur sebelum masuk ke pembilasan (flushing) dan komisioning Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa besar tinggi jauh di atas permukaan oli tangki sehingga kepala isap vakum terlalu besar dan memicu kavitasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pembilasan (Flushing), Pengisian Awal, dan Komisioning HPU</h2></summary>
<p><strong>Catatan:</strong> Prosedur mengubah rakitan pipa dan tangki baru menjadi sistem hidrolik bersih yang siap bekerja penuh tanpa kerusakan dini.</p>
  <details>
  <summary><h3>A. Pengisian oli baru wajib melalui unit filtrasi portabel (filter cart)</h3></summary>
  <p><strong>Catatan:</strong> Fakta mengejutkan: oli baru dari drum pabrik sering kali jauh lebih kotor daripada target servo/proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur pengisian awal yang menjaga kebersihan oli sejak tetes pertama masuk ke tangki.</p>
  <h4>Poin bahasan</h4><p>Oli baru dalam drum baja sering mengandung karat mikro, serpihan cat, dan debu pengemasan; selalu pompa lewat filter cart 3 hingga 10 µm(c) β lebih dari atau sama dengan 200 ke dalam tangki bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluida hidrolik baru dari kemasan drum pabrik lazimnya belum memenuhi tingkat kebersihan yang disyaratkan bagi katup proporsional atau servo sehingga wajib disaring terlebih dahulu saat pengisian. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian bersih: (1) lap bersih mulut drum; (2) masukkan selang isap filter cart bersih; (3) masukkan selang keluar ke port pengisi tangki (tutup rapat kain/debu); (4) sirkulasikan minimal beberapa kali volume tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik mengisi HPU barunya langsung menggunakan corong dan ember bekas; dalam 10 jam katup proporsional macet. Uji laboratorium menunjukkan oli drum baru tersebut jauh lebih kotor dari batas maksimum katup. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait pengisian oli baru wajib melalui unit filtrasi portabel (filter cart) pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik uji partikel laser ISO 4406 (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin breather dan filtrasi Bab 3.D dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menuangkan oli langsung dari drum melalui tutup saringan keranjang kasar 500 µm sambil mengira oli baru pasti bersih.</p>
  </details>
  <details>
  <summary><h3>B. Pembilasan awal (system flushing) sebelum menyambung katup presisi</h3></summary>
  <p><strong>Catatan:</strong> Mengeluarkan gram bor, terak las, dan debu perakitan dari pipa baru sebelum mencapai komponen mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur bypass flushing menggunakan pelat jembatan (flushing plate) di posisi katup sensitif.</p>
  <h4>Poin bahasan</h4><p>Ganti sementara katup servo/proporsional dan silinder dengan pelat bypass (flushing manifold); sirkulasikan oli hangat pada aliran turbulen (atau kecepatan tinggi) melalui filter halus sementara hingga bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur pembilasan (flushing) pada sistem baru atau setelah perbaikan besar bertujuan melepaskan kerak las, serbuk logam, dan serat kain dari perpipaan sebelum katup presisi dioperasikan. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah flushing 4 tahap: (1) pasang pelat bypass menggantikan katup sensitif; (2) sirkulasikan oli lewat filter balik berkecepatan cukup tinggi sambil mengetuk lembut sambungan pipa; (3) cek elemen filter berkala; (4) baru pasang katup asli saat filter bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pengelasan ulang pipa baja sepanjang 20 meter, pembilasan 6 jam menggunakan filter cart 5 µm(c) menangkap puluhan serpihan terak las yang pasti akan menghancurkan katup servo bila tidak dibilas. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek pembilasan awal (system flushing) sebelum menyambung katup presisi, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pickling asam pipa baja tahan karat.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan dini filter tekan dan katup pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan sistem baru bertekanan penuh tanpa membilas pipa baru dengan alasan tukang las sudah meniupnya dengan angin.</p>
  </details>
  <details>
  <summary><h3>C. Pembuangan udara terjebak (bleeding) dan pengisian rumah pompa (priming)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari suara menggeram, gerakan silinder tersendat (spongy), dan kerusakan bantalan start kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan priming pompa kering serta membuang kantong udara dari titik tertinggi pipa dan silinder.</p>
  <h4>Poin bahasan</h4><p>Isi rumah pompa (case) lewat port drainase atas dengan oli bersih sebelum start pertama; pastikan katup isap terbuka penuh; jalankan motor sesaat (jogging) untuk memverifikasi arah putaran; buka bleed valve titik tertinggi secara perlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebelum dijalankan pertama kali, rumah pompa (terutama pompa piston) wajib diisi fluida (priming) dan udara terjebak di jalur kerja harus dikeluarkan guna menghindari operasi kering dan gerakan aktuator yang membal. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur start pertama: (1) isi oli ke rumah pompa dan putar kopling tangan; (2) kendurkan setelan relief utama ke tekanan minimum; (3) lakukan bump/jog motor 1 detik untuk cek arah panah putaran; (4) naikkan tekanan perlahan sambil bleed udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komisioning pompa piston aksial 45 cc/rev, mengabaikan pengisian awal port drainase kasus L membuat bantalan pompa hangus tergores hanya dalam 15 detik pertama putaran. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria pembuangan udara terjebak (bleeding) dan pengisian rumah pompa (priming), kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur priming pompa sentrifugal besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan port drainase kasus L pada Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan motor listrik langsung kontinu saat tekanan relief disetel tinggi tanpa mengecek arah putaran poros motor.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur uji naik tekanan bertahap dan pengecekan kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Menguji kekuatan seluruh fitting dan katup secara aman sebelum produksi dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaikkan setelan tekanan relief bertahap (misal 25%, 50%, 75%, 100%) sambil memeriksa suhu dan suara.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: 30 bar cek arah gerak silinder &amp; bocoran kasar; Tahap 2: 80 bar cek fungsi relief/unloading; Tahap 3: 160 bar (tekanan kerja penuh) tahan sebentar dan periksa seluruh fitting tanpa menyentuh dengan tangan telanjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian tekanan bertahap memastikan tidak ada kesalahan sambungan pipa, kebocoran berat, atau kesalahan arah katup sebelum sistem menerima beban penuh dan operator berdiri di dekatnya. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keselamatan uji bocor: (1) jangan pernah meraba titik kebocoran halus (pinhole leak) bertekanan tinggi dengan jari telanjang karena bahaya luka penetrasi kulit fatal; (2) gunakan sepotong karton tebal atau kayu untuk mendeteksi semprotan oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat uji bertahap di 80 bar, terdengar desisan halus dari fitting JIC di belakang manifold; pengawas menggunakan selembar kardus untuk memastikan titik bocor, mematikan pompa, mengosongkan tekanan, lalu memperbaiki sambungan. Latihan: identifikasi satu risiko kegagalan dominan pada topik prosedur uji naik tekanan bertahap dan pengecekan kebocoran beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian sertifikasi hydrostatic burst pabrik.</p>
  <h4>Keterkaitan</h4><p>Menegaskan keselamatan pemeliharaan dan tekanan tinggi ISO 4413:2010.</p>
  <h4>Kesalahan umum</h4><p>Mencari kebocoran selang hidrolik 200 bar dengan meraba sepanjang selang memakai tangan kosong.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan baseline operasi (commissioning sheet) untuk pemeliharaan masa depan</h3></summary>
  <p><strong>Catatan:</strong> Rekaman data awal saat mesin masih sehat sebagai pembanding ketika kelak mulai menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat tekanan, suhu stabil, arus motor listrik, dan suara awal ke lembar riwayat mesin.</p>
  <h4>Poin bahasan</h4><p>Data baseline wajib: suhu ambien &amp; suhu oli stabil setelah 1 jam; arus motor (A) saat beban nol &amp; penuh; tekanan kerja relief/unloading; pratekanan N2 akumulator (P0); ΔP indikator filter awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi data kondisi awal (baseline) saat komisioning menjadi tolok ukur objektif untuk mendeteksi penurunan efisiensi pompa, pengotoran pendingin, maupun kebocoran internal di masa mendatang. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu salinan baseline di folder mesin: bila 1 tahun kemudian arus motor naik 15 persen atau suhu stabil naik dari 49 menjadi 62 derajat Celsius, tim perawatan langsung memiliki bukti kuantitatif untuk bertindak.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar komisioning HPU mencatat: arus motor idle 4,2 A, beban penuh 24,5 A, suhu stabil 48 derajat Celsius (ambien 31 derajat Celsius), P0 akumulator 90 bar, dan waktu maju silinder 3,4 detik. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi data ke perangkat lunak CMMS perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama jadwal pemeliharaan preventif Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan mesin baru ke produksi tanpa mencatat satu pun parameter awal sehingga saat mulai melambat tidak ada angka pembanding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Perhitungan Terpadu Satu Unit HPU 60 L/menit</h2></summary>
<p><strong>Catatan:</strong> Merakit seluruh hitungan buku—reservoir, filtrasi, pendingin, akumulator, dan pipa—dalam satu contoh rancangan HPU nyata dari nol.</p>
  <details>
  <summary><h3>A. Spesifikasi target operasi mesin press hidrolik 200 bar</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan seluruh parameter masukan sebelum mulai menghitung ukuran komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar data kebutuhan HPU dari siklus gerak silinder dan lingkungan pabrik.</p>
  <h4>Poin bahasan</h4><p>Tekanan kerja P1 = 120 bar, P2 = 200 bar; debit pompa Q = 60 L/menit; efisiensi sistem total η = 0,78; volume lonjakan akumulator ΔV = 3,0 L (pelepasan cepat); suhu ruang siang maks 38 derajat Celsius; target oli 50 hingga 60 derajat Celsius.</p>
  <h4>Definisi &amp; notasi</h4><p>Perancangan unit HPU terpadu dimulai dari pendefinisian debit puncak, rentang tekanan kerja, efisiensi siklus rata-rata, volume tambahan akumulator, serta batas temperatur lingkungan tertinggi. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan input: (1) pastikan apakah ada komponen sensitif (misal katup proporsional); (2) pastikan siklus tugas kontinu atau intermiten; (3) cantumkan batas kebisingan dan ruang lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press industri memakai pompa 60 L/menit bertekanan kerja 200 bar dengan satu katup proporsional di lini perakitan bersuhu siang 38 derajat Celsius. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek spesifikasi target operasi mesin press hidrolik 200 bar, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus menggunakan angka ilustrasi untuk latihan perhitungan terintegrasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan prosedur perhitungan dari Bab 1, 2, 4, 7, 8, 11, dan 13 ke dalam skenario mesin baru berkapasitas 60 L/menit pada 200 bar agar tidak menduplikasi angka contoh 40 L/menit pada bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Memulai pemilihan komponen dari katalog sebelum merangkum suhu udara ambien terpanas dan kebutuhan lonjakan debit.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan volume reservoir dan paket filtrasi berlapis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tangki ideal dan menempatkan filter sesuai sensitivitas katup proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ukuran tangki (240 L kerja / ~188 L geometris) serta kombinasi breather, strainer, filter tekan, dan filter balik.</p>
  <h4>Poin bahasan</h4><p>Aturan 3–5× debit = 180 hingga 300 L sehingga dipilih volume kerja 240 L (waktu tinggal τ = 4 menit); breather pengering 3 µm; strainer hisap kasar 125 µm; filter tekan 10 µm(c) β lebih dari atau sama dengan 200; filter balik 10 µm(c) β lebih dari atau sama dengan 200 ber-bypass 3 bar (debit lebih dari atau sama dengan 80 L/menit untuk rasio silinder 2:1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penetapan ukuran reservoir dan paket filtrasi secara serempak menjamin waktu tinggal deaerasi mencukupi sekaligus melindungi katup proporsional dari partikel seukuran celah kerja. (Rujukan: ISO 16889:2022; ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi pilihan: (1) pastikan τ lebih dari atau sama dengan 3 menit; (2) pastikan kapasitas filter balik mampu menangani debit pulang maksimum silinder batang tunggal (80 L/menit); (3) tambahkan indikator clogging 2,2 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tangki 240 L kerja, pelat sekat baffle memisahkan zona balik kanan dari zona isap kiri, dan gelas duga menandai batas minimum 125 L saat semua silinder keluar penuh. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria menentukan volume reservoir dan paket filtrasi berlapis, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung dimensi las dan ketebalan pelat baja tangki.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 2, Bab 3, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih filter balik hanya berkapasitas 60 L/menit tanpa memperhitungkan debit balik silinder 80 L/menit.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan kapasitas pendingin udara-oli dari neraca panas</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hitungan daya hidrolik, panas alami tangki, dan rating spesifik kW/K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ukuran pendingin udara-oli terpadu yang mampu menahan suhu oli di 60 derajat Celsius saat siang panas.</p>
  <h4>Poin bahasan</h4><p>P_hyd = (160 × 40) / 600 = 20,00 kW; P_in = 25,64 kW; Q_heat = 5,64 kW; Q_nat (2,4 m², h=12, ΔT=20 K) = 0,63 kW; Q_net = 5,01 kW; margin fouling 20% sehingga Q_cooler = 6,01 kW; pada ITD = 60 − 38 = 22 K sehingga rating lebih dari atau sama dengan 0,273 kW/K.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas pendingin dipilih dari beban panas neto dikalikan faktor keamanan fouling, lalu dibagi perbedaan suhu awal (ITD) pada hari kerja terpanas di lantai pabrik. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi keamanan cooler: (1) pilih cooler udara-oli dengan rating katalog lebih dari atau sama dengan 0,19 kW/K pada debit 80 L/menit; (2) pasang check valve bypass 2,5 bar; (3) kontrol kipas dengan thermostat 50/45 derajat Celsius.</p>
  <h4>Contoh &amp; latihan</h4><p>Dipilih cooler udara-oli standar dengan rating 0,21 kW/K pada 80 L/menit yang dilengkapi kipas 230 V AC otomatis sehingga suhu oli stabil di rentang 48 hingga 53 derajat Celsius bahkan pada siang 38 derajat Celsius. Latihan: identifikasi satu risiko kegagalan dominan pada topik menentukan kapasitas pendingin udara-oli dari neraca panas beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alternatif cooler air-oli untuk studi kasus utama ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan Bab 1.D, Bab 7.B/D, dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih cooler tanpa bypass check valve di jalur balik silinder yang berdebit puncak 80 L/menit.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan ukuran akumulator bladder dan blok pengamannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tabung standar katalog dan menentukan setelan nitrogen pratekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan tabung V0 untuk ΔV = 3,0 L (lepas cepat adiabatik) beserta blok isolasi dan relief.</p>
  <h4>Poin bahasan</h4><p>P0 = 0,9 × 100 = 90 bar (nitrogen kering); rasio P2/P0 = 160/90 = 1,78 (aman kurang dari atau sama dengan 4:1); kebutuhan V0 adiabatik = 10,90 L sehingga dipilih akumulator bladder standar 15 L; blok pengaman berisi shut-off, relief 200 bar, dan auto-bleed solenoid.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan akumulator standar katalog wajib selalu membulatkan KE atas dari hasil hitung V0 teoretis agar cadangan energi tetap terpenuhi meski pratekanan nitrogen sedikit turun di antara jadwal servis. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 9.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek keselamatan akhir: (1) pasang vertikal port oli menghadap bawah; (2) pasang klem karet resmi tanpa las; (3) beri label peringatan 'N2 ONLY — 90 bar'.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan tabung bladder 15 L (bukan 6 L) memberikan margin kapasitas ekstra 28 persen terhadap fluktuasi suhu ruang dan penurunan tekanan mikro. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan bejana tekan ASME.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan Bab 10.E dan Bab 11.B/D.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah ukuran V0 = 10,90 L ke tabung 6 L demi menghemat anggaran pembelian.</p>
  </details>
  <details>
  <summary><h3>E. Menetapkan ukuran pipa, selang, dan ringkasan BOM dasar HPU</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hasil perhitungan diameter dalam (ID) dan rating tekanan ke daftar pengadaan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh jalur pipa hisap, tekan, dan balik berada pada koridor kecepatan aliran aman.</p>
  <h4>Poin bahasan</h4><p>Q = 60 L/menit: Hisap = ID 32 mm (v ≈ 0,83 m/s, aman); Balik = ID 25 mm (v = 2,04 m/s, aman; cek saat 80 L/menit); Tekan = ID 20 mm (v = 3,18 m/s, aman, WP lebih dari atau sama dengan 210 bar); Drainase kasus = selang khusus ID 12 mm langsung ke tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi spesifikasi pipa, selang, fitting, dan daftar komponen utama (BOM) memastikan tidak ada leher botol (bottleneck) kecepatan aliran maupun titik lemah tekanan pada HPU jadi. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 6.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit silang akhir BOM: (1) cek seluruh komponen sesuai diagram ISO 1219-2; (2) pastikan semua rating tekanan lebih dari atau sama dengan setelan relief 180 bar; (3) pastikan segmen fleksibel pendek terpasang di keluaran pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar BOM ringkas HPU siap diserahkan ke bagian pembelian meliputi: tangki 240 L kerja, breather 3 µm, strainer 125 µm, filter tekan/balik 10 µm(c), cooler 0,21 kW/K, akumulator 15 L + blok pengaman, serta paket pipa/selang. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait menetapkan ukuran pipa, selang, dan ringkasan bom dasar hpu pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Daftar ini tidak memuat harga pasar maupun nomor suku cadang merek spesifik.</p>
  <h4>Keterkaitan</h4><p>Menutup perancangan terpadu sebelum masuk ke pemeliharaan &amp; troubleshooting Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai pipa balik ID 20 mm yang terlalu sempit sehingga menimbulkan tekanan balik berlebih saat silinder memendek cepat pada 80 L/menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pemeliharaan Preventif dan Pelacakan Gangguan HPU</h2></summary>
<p><strong>Catatan:</strong> Rutinitas inspeksi harian–mingguan–bulanan–tahunan serta pohon diagnosis cepat untuk lima gejala kerusakan klasik HPU.</p>
  <details>
  <summary><h3>A. Inspeksi harian dan mingguan berbasis indra &amp; indikator visual</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi 80 persen gejala masalah lebih awal hanya dalam 5 menit jalan keliling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa harian (level, suhu, suara, bocor) dan mingguan (indikator filter, breather, sirip cooler).</p>
  <h4>Poin bahasan</h4><p>Harian: level oli gelas duga, warna oli (keruh/berbusa?), suhu termometer, bunyi pompa (kavitasi?), rembesan lantai; Mingguan: indikator penyumbatan filter (pada suhu kerja), warna desiccant breather, kebersihan sirip cooler.</p>
  <h4>Definisi &amp; notasi</h4><p>Program inspeksi preventif singkat dan konsisten menggunakan indikator visual bawaan HPU mencegah kerusakan berantai yang bermula dari kebocoran kecil, level rendah, atau penyumbatan filter. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar operator: (1) isi lembar log shift; (2) beri tanda merah segera bila suhu melewati 60 derajat Celsius, oli keruh susu, atau bunyi pompa berubah kasar; (3) bersihkan debu di sekitar gelas duga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik menemukan penurunan level oli 2 cm per hari lewat log harian; pencarian cepat mendeteksi rembesan kecil di sambungan bawah skid sebelum tangki sempat kosong dan merusak pompa. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria inspeksi harian dan mingguan berbasis indra &amp; indikator visual, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis getaran FFT bantalan motor listrik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan instrumen tangki Bab 3.E, indikator Bab 6.B, dan cooler Bab 8.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan log harian karena merasa mesin masih bisa berjalan normal tanpa memeriksa gelas duga atau termometer.</p>
  </details>
  <details>
  <summary><h3>B. Jadwal pemeliharaan berkala bulanan, 6 bulanan, dan tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keandalan komponen pengondisi fluida dan energi tersimpan sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kalender servis terukur untuk uji pratekanan akumulator, kalibrasi sakelar, dan uji sampel oli.</p>
  <h4>Poin bahasan</h4><p>Bulanan: cek kencang baut klem pipa, cek kondisi selang (retak/gesek); 6 Bulanan: cek P0 nitrogen akumulator, inspeksi kerak cooler air-oli, ambil sampel oli; Tahunan: uji katup pengaman/relief, inspeksi dalam tangki saat kuras terjadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeliharaan terjadwal pada interval 6 bulanan dan tahunan menangkap kerusakan tersembunyi—seperti penurunan pratekanan gas akumulator atau penumpukan kerak air—yang tidak terlihat dari luar. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perencanaan: (1) selaraskan servis akumulator dan cooler dengan libur produksi; (2) siapkan suku cadang O-ring, elemen filter, dan breather terlebih dahulu; (3) perbarui catatan riwayat mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemeriksaan 6 bulanan menemukan tiga dari delapan akumulator di pabrik kehilangan pratekanan nitrogen 15 hingga 25 bar; pengisian ulang serentak mengembalikan kestabilan tekanan seluruh lini produksi. Latihan: identifikasi satu risiko kegagalan dominan pada topik jadwal pemeliharaan berkala bulanan, 6 bulanan, dan tahunan beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail uji laboratorium viskositas atau TAN oli (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur cek P0 dari Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Mengganti oli seluruh tangki secara membabi buta tiap 6 bulan tanpa mengecek kebersihan dan kondisi laboratoriumnya dulu.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis gejala 1 dan 2: oli berbusa serta suara pompa menggeram (kavitasi)</h3></summary>
  <p><strong>Catatan:</strong> Dua gejala kembar yang hampir selalu berakar di sisi hisap atau di dalam tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab masuknya udara luar (aerasi) dari hambatan jalur hisap (kavitasi).</p>
  <h4>Poin bahasan</h4><p>Cek: (1) level oli terlalu rendah? (2) strainer hisap tersumbat atau oli terlalu dingin kental? (3) pipa balik menggantung di atas oli? (4) sambungan ulir hisap/seal poros pompa longgar menyedot udara? (5) katup bola isap setengah tertutup?</p>
  <h4>Definisi &amp; notasi</h4><p>Kavitasi terjadi akibat tekanan masuk pompa turun di bawah tekanan uap/udara terlarut (misalnya strainer buntu atau oli dingin), sedangkan aerasi terjadi akibat udara luar tersedot masuk atau teraduk melalui pipa balik. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembeda cepat: (1) tuangkan sedikit oli bersih di sambungan ulir isap sambil mendengar (bila suara halus sesaat, ada kebocoran udara masuk = aerasi); (2) cek indikator vakum isap dan suhu oli (bila dingin/buntu = kavitasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Suara geraman pompa yang muncul hanya pada 15 menit pertama pagi hari langsung mengarah pada oli terlalu kental atau strainer hisap kotor, bukan kebocoran udara pipa. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan internal impeler/gigi pompa yang telah tergerus kavitasi.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali aturan tangki Bab 3 dan filter hisap Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung memvonis dan mengganti pompa baru saat berbunyi kasar tanpa membersihkan strainer hisap yang buntu sehingga pompa baru pun rusak kembali.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis gejala 3 dan 4: oli terlalu panas dan oli keruh seperti susu</h3></summary>
  <p><strong>Catatan:</strong> Melacak sumber panas berlebih internal dan titik masuk air pendingin/kondensat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi masalah kenaikan suhu di atas 65 derajat Celsius dan perubahan warna oli menjadi emulsi.</p>
  <h4>Poin bahasan</h4><p>Oli panas: cek sirip cooler kotor, kipas mati/terbalik, keran air tertutup/berkerak, katup relief terus terbuka (bunyi mendesis/panas), atau kebocoran internal silinder/katup; Oli keruh susu: kebocoran air cooler air-oli, air cuci pabrik masuk breather, atau kondensasi lembap.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan temperatur abnormal umumnya menandakan kegagalan pembuangan panas di cooler atau kebocoran internal energi tinggi (seperti relief terbuka sebagian), sementara oli keruh susu menandakan kontaminasi air. (Rujukan: Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji lacak cepat termometer inframerah: (1) tembak suhu sebelum dan sesudah cooler (bila beda di bawah 3 derajat Celsius, cooler tidak bekerja efektif); (2) tembak jalur buang relief saat beban nol (bila panas membara, relief bocor).</p>
  <h4>Contoh &amp; latihan</h4><p>Tembakan termometer inframerah menunjukkan jalur buang katup relief bersuhu 78 derajat Celsius padahal sistem sedang idle; penggantian seal dudukan relief menurunkan suhu tangki kembali ke 50 derajat Celsius. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait diagnosis gejala 3 dan 4: oli terlalu panas dan oli keruh seperti susu pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses vakum dehidrasi oli skala besar.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep cooler Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menambah kipas angin lantai besar untuk meniup tangki tanpa memperbaiki katup relief yang terus-menerus membuang aliran bertekanan tinggi ke tangki.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis gejala 5: indikator filter cepat merah &amp; akumulator kehilangan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali akar penyebab umur elemen filter yang tiba-tiba anjlok dan tekanan yang melompat liar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tanda eksternal cepat tersumbatnya filter dengan keausan komponen atau kontaminasi luar.</p>
  <h4>Poin bahasan</h4><p>Filter cepat merah: wiper seal silinder robek, breather rusak/terbuka, oli baru belum disaring, atau serpihan aus parah dari pompa; Akumulator tidak meredam: P0 turun jauh, bladder sobek, atau katup isolasi masih tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyumbatan dini berulang pada elemen filter selalu merupakan gejala masuknya kotoran baru dari luar atau pelepasan serpihan aus internal dari komponen yang sedang mengalami kegagalan. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah investigasi cepat: (1) belah lipatan filter kotor untuk memeriksa jenis kotoran (debu tanah/plastik/serat vs serpihan logam mengilap); (2) untuk akumulator, periksa apakah katup isolasi terbuka dan uji P0 saat oli 0 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Serpihan kuningan mengilap yang ditemukan saat membelah elemen filter balik memberi peringatan dini keausan sepatu piston pompa tiga minggu sebelum pompa benar-benar macet. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek diagnosis gejala 5: indikator filter cepat merah &amp; akumulator kehilangan fungsi, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis logam aus spektroskopi (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan pemeliharaan sebelum bab rangkuman penutup Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti elemen filter dengan yang lebih kasar (misalnya dari 10 µm ke 40 µm) supaya indikator tidak cepat menyala merah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Audit Akhir HPU, Kesalahan Umum, dan Peta Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup yang merangkum sepuluh kesalahan desain HPU paling mahal, daftar periksa audit keselamatan, dan jalur belajar berikutnya.</p>
  <details>
  <summary><h3>A. Sepuluh kesalahan klasik dalam merancang dan merawat HPU</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan jebakan nyata yang paling sering menguras biaya perawatan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan menghindari sepuluh kesalahan paling umum pada reservoir, filter, cooler, akumulator, dan selang.</p>
  <h4>Poin bahasan</h4><p>1) Tangki terlalu kecil; 2) Pipa balik menggantung di atas oli; 3) Filter halus 10 µm di jalur isap; 4) Mengisi oli baru tanpa disaring; 5) Tidak ada bypass pada cooler jalur balik; 6) Mengisi akumulator dengan udara/oksigen; 7) Cek P0 saat masih ada tekanan oli; 8) Mengabaikan drainase kasus L terpisah; 9) Selang terpuntir/melewati radius tekuk; 10) Meraba bocoran oli dengan tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mayoritas kegagalan prematur unit tenaga hidrolik disebabkan oleh pelanggaran aturan dasar tata letak fisik, kontaminasi selama pengisian atau servis, serta pengabaian perlindungan termal dan energi tersimpan. (Rujukan: ISO 4413:2010; Esposito, 2014, Bab 4.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: gunakan sepuluh butir tersebut sebagai daftar periksa cepat saat meninjau penawaran HPU baru dari vendor maupun saat melakukan inspeksi bengkel tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat meninjau tawaran HPU murah dari pemasok baru, daftar cek ini segera mengungkap dua cacat berbahaya: tidak adanya bypass check valve di cooler jalur balik dan absennya katup buang akumulator. Latihan: identifikasi satu risiko kegagalan dominan pada topik sepuluh kesalahan klasik dalam merancang dan merawat hpu beserta indikator pengamatan awal yang harus dicatat teknisi di lembar inspeksi harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sengketa hukum klaim garansi pemasok.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh peringatan utama dari Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui rancangan HPU hanya berdasarkan harga pembelian termurah tanpa memeriksa biaya pemeliharaan dan keselamatan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa audit keselamatan ISO 4413:2010 sebelum serah terima HPU</h3></summary>
  <p><strong>Catatan:</strong> Tanda tangan terakhir yang memastikan mesin aman dioperasikan shift pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi pemenuhan sepuluh persyaratan keselamatan inti sebelum skid HPU diserahkan ke produksi.</p>
  <h4>Poin bahasan</h4><p>Relief langsung di hilir pompa tanpa katup pemutus; blok isolasi-relief-bleed pada akumulator; label nitrogen kering; pelindung kopling berputar; pelindung burst sleeve dekat operator; diagram ISO 1219 terbaru terpasang; pelabelan fluida ISO VG.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit serah terima HPU berdasarkan ISO 4413:2010 memastikan seluruh bahaya tekanan berlebih, energi tersimpan, suhu permukaan panas, dan potensi semprotan selang telah dimitigasi secara teknis dan terdokumentasi. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) uji fisik katup isolasi dan buang akumulator hingga 0 bar; (2) pastikan semua tag identifikasi komponen sesuai diagram; (3) pastikan dokumen baseline komisioning lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Komisioning lini perakitan baru ditunda satu hari untuk melengkapi tutup pengaman poros motor dan stiker peringatan energi tersimpan akumulator sehingga lolos penuh audit K3 perusahaan. Latihan: terapkan langkah prosedur pada subbab ini untuk unit berdebit 32 L/menit dan tuliskan satu keputusan pemilihan komponen atau pengaturan yang paling tepat beserta alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi resmi lembaga sertifikasi K3 eksternal.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan prosedur komisioning pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani serah terima mesin tanpa menguji fungsi pembuangan tekanan darurat akumulator.</p>
  </details>
  <details>
  <summary><h3>C. Tren modern HPU: efisiensi energi dan pemantauan kondisi digital</h3></summary>
  <p><strong>Catatan:</strong> Gambaran singkat arah perkembangan unit tenaga hidrolik generasi terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal manfaat penggerak kecepatan variabel (servo-drive/VFD) dan sensor kebersihan/suhu daring.</p>
  <h4>Poin bahasan</h4><p>Motor listrik servo atau VFD menurunkan putaran pompa saat idle sehingga menekan konsumsi listrik dan beban panas secara drastis (ukuran cooler dan tangki dapat diperkecil); sensor suhu, level, dan ΔP filter mengirim data real-time.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi penggerak frekuensi variabel (VFD) dan sensor pemantauan kondisi daring (suhu, level, dan tekanan diferensial filter) meningkatkan efisiensi energi HPU sekaligus mendukung perawatan prediktif. (Rujukan: ISO 4413:2010.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi peningkatan: (1) hitung rasio waktu idle mesin dalam sehari; (2) bila lebih dari 40 persen waktu mesin diam bertekanan, evaluasi retrofit unloading atau VFD; (3) tambahkan sensor ΔP elektrik terhubung HMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin press yang sebelumnya memakai motor konstan 15 kW dan cooler besar beralih ke sistem servo-HPU; beban panas turun lebih dari separuh dan konsumsi listrik tahunan terpangkas signifikan. Latihan: susun daftar periksa dua butir untuk memverifikasi kondisi operasi terkait tren modern hpu: efisiensi energi dan pemantauan kondisi digital pada unit HPU 50 L/menit dan catat ambang tindakan korektifnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain elektronika daya inverter maupun algoritma pemrosesan sinyal sensor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan teknologi ke rumpun Teori Sistem Kendali dan PLC/SCADA.</p>
  <h4>Kesalahan umum</h4><p>Memasang VFD pada pompa konvensional tanpa mengecek putaran minimum pelumasan bantalan dan efisiensi pompa pada RPM rendah.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi wajib arsip HPU selama umur pakai mesin</h3></summary>
  <p><strong>Catatan:</strong> Tumpukan dokumen tipis yang menyelamatkan jam kerja saat kerusakan terjadi tengah malam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun map arsip pemeliharaan lengkap untuk setiap unit tenaga hidrolik di pabrik.</p>
  <h4>Poin bahasan</h4><p>Diagram ISO 1219-2 revisi terbaru; daftar suku cadang (BOM) lengkap dengan kode elemen filter dan seal; lembar baseline komisioning; log inspeksi harian dan uji P0 akumulator; sertifikat bejana tekan akumulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip teknis HPU yang terpusat, akurat, dan mutakhir memastikan setiap tindakan perbaikan, pemesanan suku cadang, maupun modifikasi lanjutan dilakukan secara cepat, tepat, dan aman. (Rujukan: ISO 4413:2010; ISO 1219-2:2012.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyimpanan praktis: (1) simpan salinan cetak ter-laminasi di kantong panel mesin; (2) simpan berkas induk digital di server pemeliharaan; (3) selalu perbarui catatan bila ada modifikasi komponen (redline).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika filter tekan bocor pukul 02.00 dini hari, teknisi shift malam langsung membuka kantong dokumen skid HPU, melihat nomor suku cadang O-ring dan elemen di BOM, lalu menyelesaikan perbaikan dalam 25 menit. Latihan: bandingkan dua skenario kerja (beban normal 140 bar dan puncak 190 bar) untuk aspek dokumentasi wajib arsip hpu selama umur pakai mesin, lalu jelaskan parameter mana yang paling cepat mencapai batas aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen aset perusahaan (ERP/CMMS).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan pembaruan dokumen as-built dari Buku 02 Bab 20.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan sertifikat dan skema asli HPU di lemari arsip pribadi manajer proyek sehingga teknisi lapangan tidak pernah memiliki akses.</p>
  </details>
  <details>
  <summary><h3>E. Peta langkah lanjutan di rumpun Hidrolik, Pneumatik, dan Daya Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menentukan buku berikutnya yang tepat sesuai kebutuhan desain atau perawatan Anda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan penguasaan HPU ini dengan katup (Buku 05), aktuator (Buku 06), fluida (Buku 07), dan rangkaian (Buku 08).</p>
  <h4>Poin bahasan</h4><p>Setelah menguasai HPU (Buku 04), lanjutkan ke katup arah, tekanan, aliran, dan proporsional (Buku 05), lalu perhitungan silinder dan motor (Buku 06), kemudian pemilihan oli, viskositas, dan kode kebersihan ISO 4406 mendalam (Buku 07), hingga perancangan sirkuit penuh (Buku 08).</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan komponen penunjang HPU (reservoir, filter, cooler, akumulator, dan perpipaan) melengkapi fondasi pembangkitan energi sebelum pembaca mendalami kendali katup, aktuator, dan analisis fluida tingkat lanjut. (Rujukan: ISO 4413:2010; Esposito, 2014.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah belajar berikutnya: (1) terapkan satu lembar audit HPU pada satu mesin nyata di bengkel Anda minggu ini; (2) lanjutkan ke Buku 05 untuk desain katup atau Buku 07 untuk analisis laboratorium fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang engineer pemeliharaan yang menuntaskan buku ini kini mampu menghitung ukuran tangki, membaca rasio beta ISO 16889, menentukan kW cooler, memverifikasi P0 akumulator, dan mendiagnosis lima gangguan utama HPU. Latihan: hitung atau perkirakan dampak kenaikan suhu oli sebesar 10 °C terhadap kriteria peta langkah lanjutan di rumpun hidrolik, pneumatik, dan daya fluida, kemudian tentukan satu langkah pencegahan berbasis ISO 4413:2010.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian khusus fluida sintetis (Buku 07) maupun perancangan sirkuit multi-aktuator penuh (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menutup secara utuh posisi Buku 04 dalam urutan kurikulum Hidrolik, Pneumatik, dan Daya Fluida.</p>
  <h4>Kesalahan umum</h4><p>Berhenti membaca pada teori hitungan tanpa pernah memeriksa langsung gelas duga, indikator ΔP, dan label nitrogen di HPU nyata.</p>
  </details>
</details>
