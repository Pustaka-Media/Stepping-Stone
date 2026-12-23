<h1>PCB dan Catu Daya Embedded: Dari Prototipe ke Produk</h1>

<h2>Daftar Bab Buku 66</h2>

<p><strong>Batas Cakupan:</strong> Kelayakan produksi papan PCB dan catu daya embedded: transisi dari prototipe ke PCB khusus, material FR-4 dan stackup 2/4-lapis; regulator linear LDO dan termal; switching regulator buck/boost dan hot-loop; power sequencing, reset supervisor, dan brown-out; decoupling capacitor dan PDN; aturan lebar jalur IPC-2221/IPC-2152 dan via; ground plane dan return path; pemisahan domain analog/digital/daya; routing high-speed dasar (USB, QSPI, keep-out antena RF); proteksi ESD IEC 61000-4-2 dan TVS; proteksi polaritas terbalik; konektor industri dan mekanis; DFM/DFA dan panelisasi; strategi test point dan DFx; bring-up Rev A; keandalan temperatur/kelembapan/getaran; pengantar pra-kepatuhan EMI/EMC; dokumentasi rilis dan manajemen revisi; manajemen termal enclosure; serta studi kasus terpadu pengendali mesin 24 VDC. Tidak membahas desain PCB RF/GHz tingkat lanjut dan integritas sinyal mendalam (Bidang 04 Kelistrikan), tidak membahas catu daya berdaya besar AC/kW, dan tidak membahas sertifikasi ruang anechoic penuh.</p>

<details>
<summary><h2>Bab 1: Dari Prototipe Meja Kerja ke Kelayakan Produksi PCB</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan sasaran kelayakan produksi, keandalan mekanis-elektris, dan alur desain PCB embedded.</p>
  <details>
  <summary><h3>A. Tahapan desain PCB: spesifikasi, skematik, layout, fabrikasi, bring-up</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tahapan desain pcb: spesifikasi, skematik, layout, fabrikasi, bring-up dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tonggak verifikasi wajib pada setiap fase transisi dari prototipe papan pengembangan ke PCB khusus.</p>
  <h4>Poin bahasan</h4><p>Review spesifikasi daya dan konektor; ERC skematik; pemilihan stackup; penempatan komponen (floorplanning); routing dan DRC; rilis Gerber/BOM/CPL; uji papan Rev A. (White, 2024; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Total siklus desain revisi pertama umumnya 2 hingga 4 iterasi hingga matang produksi (Rev A prototipe fungsi, Rev B uji keandalan/EMI, Rev C produksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan gerbang persetujuan tertulis (design freeze) sebelum berpindah dari skematik ke layout agar perubahan besar tidak memaksa pengulangan routing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah konektor USB Micro menjadi USB-C saat layout sudah selesai 90% menambah dua hari kerja ulang dan risiko kesalahan jalur CC1/CC2. Latihan: Susun jadwal 5 tahap untuk PCB pengendali motor 2-lapis.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen pembiayaan rantai pasok pabrik massal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan keluaran serah terima dari Buku 65 Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung meroute jalur tembaga sebelum floorplanning blok daya, digital, analog, dan konektor mekanis selesai.</p>
  </details>
  <details>
  <summary><h3>B. Persyaratan mekanis, dimensi kotak, dan titik pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah persyaratan mekanis, dimensi kotak, dan titik pemasangan dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan batas papan PCB (board outline), lubang baut, dan tinggi maksimum komponen terhadap enclosure produk.</p>
  <h4>Poin bahasan</h4><p>Format berkas DXF/STEP; lubang mounting (M2.5/M3) dengan keep-out ring; jarak bebas komponen tinggi (kapasitor elektrolit, konektor); akses port USB/LED. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak bebas aman kepala baut M3: radius keep-out minimal 3,5 mm dari pusat lubang tanpa jalur tembaga atau komponen SMD kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Impor profil mekanis DXF dari perangkat lunak CAD 3D mekanik sejak awal layout dan kunci posisinya pada layer edge cuts agar tidak bergeser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kepala baut logam M3 tanpa zona keep-out menggores lapisan solder mask dan menghubung-singkatkan jalur 12 V ke sasis logam saat pengencangan. Latihan: Tentukan zona keep-out untuk 4 lubang sudut pada papan 80×60 mm.</p>
  <h4>Batas Cakupan</h4><p>Analisis kekuatan mekanis struktur kotak plastik injection molding berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat penempatan konektor industri pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan kapasitor elektrolit 12 mm tepat di bawah tutup enclosure yang hanya menyisakan ruang bebas 9 mm.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi dasar PCB: FR-4, ketebalan tembaga, dan solder mask</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anatomi dasar pcb: fr-4, ketebalan tembaga, dan solder mask dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami parameter fisik material papan cetak yang memengaruhi performa termal, arus, dan kemudahan penyolderan.</p>
  <h4>Poin bahasan</h4><p>Substrat FR-4 (Tg standar 130-140 °C vs high-Tg 170 °C); tebal papan standar 1,6 mm; berat tembaga 1 oz (~35 µm) vs 2 oz (~70 µm); finis permukaan HASL vs ENIG. (IPC-2221B, 2012; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal lapisan tembaga 1 oz ≈ 1,37 mil (34,8 µm); 2 oz ≈ 2,74 mil (69,6 µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih ENIG (emas imersi) untuk papan dengan IC paket pitch halus (QFN 0,4 mm / BGA) dan pad pogo-pin test point karena permukaannya jauh lebih rata daripada HASL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket RP2040 QFN-56 berpitch 0,4 mm sulit tersolder rata pada finis HASL bertonjolan; berpindah ke ENIG menurunkan tingkat jembatan solder secara drastis. Latihan: Bandingkan biaya dan keunggulan HASL bebas timbal versus ENIG untuk papan prototipe industri.</p>
  <h4>Batas Cakupan</h4><p>Substrat frekuensi tinggi Rogers/PTFE untuk radar GHz berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan lebar jalur arus IPC pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai finis HASL timbal pada produk ekspor komersial yang wajib memenuhi standar bebas timbal RoHS.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan stackup 2-lapis versus 4-lapis untuk sistem embedded</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pilihan stackup 2-lapis versus 4-lapis untuk sistem embedded dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah lapisan tembaga optimal berdasarkan kecepatan sinyal, kebutuhan EMI, dan anggaran biaya PCB.</p>
  <h4>Poin bahasan</h4><p>Stackup 2-lapis (Top sinyal+komponen, Bottom ground plane utuh); stackup 4-lapis (Sinyal1 / GND / PWR / Sinyal2); pengurangan area loop arus balik dan noise radio. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PCB 4-lapis standar 1,6 mm, jarak dielektrik antara Sinyal1 dan plane GND umumnya hanya ~0,2 mm (dibanding ~1,5 mm pada 2-lapis), memangkas induktansi loop secara drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan 4-lapis ketika desain mencakup buck converter berfrekuensi tinggi, Ethernet/USB, antena RF/ESP32, atau densitas QFN tinggi; biaya tambahan modern sangat kecil dibanding waktu debugging EMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan desain STM32 + buck converter + RS-485 dari 2-lapis ke 4-lapis memberikan satu bidang GND penuh tak terputus dan memangkas radiasi harmonik hingga lebih dari 10 dB. Latihan: Evaluasi kapan PCB 2-lapis masih sepenuhnya memadai.</p>
  <h4>Batas Cakupan</h4><p>Stackup 8-lapis ke atas untuk prosesor DDR4/PCIe dibahas pada cabang elektronika kecepatan tinggi Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk konsep ground plane dan return path pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih PCB 2-lapis lalu membelah sisi bawah dengan belasan jalur sinyal panjang hingga merusak kontinuitas ground plane.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan batas cakupan disiplin: mesin, elektronika, dan EMC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemisahan batas cakupan disiplin: mesin, elektronika, dan emc dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas kompetensi perancangan PCB embedded pada seri ini agar pembaca mengetahui kapan harus merujuk ke spesialis Bidang 04.</p>
  <h4>Poin bahasan</h4><p>Cakupan buku: kelayakan produksi papan MCU/sensor/aktuator daya rendah-menengah; luar cakupan: catu daya kilowatt, integritas sinyal GHz, sertifikasi penuh ruang anechoic. (Ott, 2009; IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tegangan kerja aman prototipe industri yang dibahas: sistem DC tegangan rendah ekstra (SELV ≤ 60 VDC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk produk komersial yang wajib lulus uji emisi dan imunitas resmi (FCC/CE/Postel), jadwalkan konsultasi pra-kepatuhan (pre-compliance) bersama insinyur EMC setelah Rev A selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan kendali konveyor 24 VDC berbasis STM32 sepenuhnya berada di cakupan buku ini, sedangkan inverter AC tiga fasa 380 VAC 5 kW merupakan ranah Bidang 04 Kelistrikan. Latihan: Identifikasi 2 fitur pada desain Anda yang mungkin membutuhkan pengujian pra-kepatuhan EMC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen standar regulasi keselamatan listrik resmi setempat.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan ekspektasi seluruh 20 bab Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim produk sudah bersertifikasi EMC hanya karena lolos pemeriksaan DRC di perangkat lunak CAD.</p>
  </details>
  <details>
  <summary><h3>F. Pengantar estimasi biaya awal (unit cost vs NRE) papan PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengantar estimasi biaya awal (unit cost vs nre) papan pcb dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan biaya satu kali (Non-Recurring Engineering) dan biaya variabel per unit untuk merencanakan anggaran proyek.</p>
  <h4>Poin bahasan</h4><p>Biaya NRE (stensil SMT, set-up pick-and-place, jig uji, sertifikasi); biaya per unit (PCB telanjang, komponen BOM, perakitan); dampak volume 5 vs 100 vs 1000 unit. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya per unit = (NRE / jumlah_unit) + biaya_BOM + biaya_rakit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dampak pilihan komponen terhadap biaya total: menghemat Rp 500 per IC namun memaksa pemakaian PCB 6-lapis malah menaikkan biaya total papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada produksi awal 50 unit, stensil dan set-up mesin memakan porsi besar biaya per unit, sehingga pemilihan modul bersertifikat jauh lebih ekonomis dibanding mendesain chip radio diskrit. Latihan: Hitung biaya efektif per unit untuk NRE 5 juta dan biaya variabel 150 ribu pada volume 20 vs 200 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan margin jual komersial dan distribusi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi orientasi kelayakan produksi pada Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyusun anggaran produk hanya dengan menjumlahkan harga komponen di katalog daring tanpa menghitung NRE, perakitan, dan ongkos uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Regulator Linear (LDO) dan Perhitungan Disipasi Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan regulator linear drop-rendah untuk rail daya berderau sangat rendah serta batas panasnya.</p>
  <details>
  <summary><h3>A. Prinsip kerja LDO, tegangan dropout, dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah prinsip kerja ldo, tegangan dropout, dan efisiensi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efisiensi energi dan memverifikasi tegangan input minimum agar output LDO tidak melorot saat beban penuh.</p>
  <h4>Poin bahasan</h4><p>V_dropout (V_do); elemen pass transistor (PNP atau PMOS); arus diam (I_q); efisiensi η = V_out / V_in. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat regulasi stabil: V_in_min ≥ V_out_max + V_do_max(I_load, T_max).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih LDO dengan I_q ultra-rendah (1 hingga 10 µA) untuk perangkat baterai dan pastikan dropout terburuk tetap terpenuhi saat baterai mendekati tegangan cutoff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan baterai Li-ion 3,5 V menjadi 3,3 V pada arus 300 mA memakai LDO ber-V_do 150 mV masih aman (3,5 ≥ 3,3 + 0,15 = 3,45 V), sedangkan AMS1117 ber-V_do ~1,1 V langsung gagal regulasi. Latihan: Hitung efisiensi LDO saat menurunkan 12 V ke 3,3 V.</p>
  <h4>Batas Cakupan</h4><p>Analisis loop stabilitas kompensasi frekuensi internal IC regulator tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan langsung dengan buck converter pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan dropout tipikal pada arus kecil untuk menghitung batas minimum operasi di arus puncak maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Disipasi daya dan kenaikan suhu junction (R_θJA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah disipasi daya dan kenaikan suhu junction (r_θja) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung apakah panas yang dibuang oleh regulator linear aman bagi kemasan SMD tanpa heatsink tambahan.</p>
  <h4>Poin bahasan</h4><p>Daya hilang P_d = (V_in - V_out) × I_load + V_in × I_q; resistansi termal junction-to-ambient (R_θJA); suhu maksimum junction T_j_max (umumnya 125 °C). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu junction: T_j = T_amb + (P_d × R_θJA). Target desain aman: T_j ≤ T_j_max - 25 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T_j pada suhu ambien tertinggi di dalam kotak tertutup (misal 55 °C, bukan 25 °C suhu lab!); jika T_j melampaui 100 °C, ganti dengan switching buck atau perluas bidang tembaga pembuang panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Regulator SOT-223 (R_θJA ≈ 60 °C/W) menurunkan 5 V ke 3,3 V pada 400 mA membuang P_d = 0,68 W. Pada suhu ruang 25 °C, T_j = 65,8 °C; namun di kotak pabrik 55 °C, T_j naik ke 95,8 °C (batas mepet!). Latihan: Hitung T_j untuk paket SOT-23 (R_θJA ≈ 200 °C/W) pada P_d = 0,3 W.</p>
  <h4>Batas Cakupan</h4><p>Analisis konveksi udara paksa CFD kompleks berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menentukan keputusan arsitektur catu daya pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menguji suhu LDO dengan jari di meja ber-AC 24 °C lalu lupa memperhitungkan kenaikan panas di kotak tertutup musim panas.</p>
  </details>
  <details>
  <summary><h3>C. Stabilitas kapasitor output dan syarat ESR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah stabilitas kapasitor output dan syarat esr dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah osilasi regulator linear dengan mematuhi jenis kapasitor dan nilai Equivalent Series Resistance (ESR) pada datasheet.</p>
  <h4>Poin bahasan</h4><p>Stabilitas regulator tipe lama (membutuhkan ESR tantalum/elektrolit 0,2-2 Ω) vs LDO modern yang stabil dengan kapasitor keramik MLCC ESR rendah; derating tegangan DC bias MLCC. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Efek DC bias MLCC: kapasitor keramik X5R/X7R 10 µF rating 6,3 V dapat kehilangan 50% hingga 70% kapasitansi efektifnya saat diberi tegangan 3,3 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pilih rating tegangan MLCC minimal 2× hingga 3× tegangan kerja rail (misal 16 V atau 25 V untuk rail 3,3 V atau 5 V) dan konfirmasi pada kurva stability region di datasheet LDO.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Regulator LM1117 klasik berosilasi ratusan kHz saat diberi kapasitor keramik murni ESR 10 mΩ; mengganti ke kapasitor tantalum 22 µF atau LDO stabil-keramik seperti AP2112K menghilangkan osilasi. Latihan: Cari rating tegangan MLCC aman untuk rail 12 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan Bode plot fasa gain LDO secara matematis.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemilihan kapasitor decoupling pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang MLCC 10 µF 6,3 V berukuran sangat kecil (0402) pada rail 5 V sehingga kapasitansi riilnya anjlok di bawah 2 µF.</p>
  </details>
  <details>
  <summary><h3>D. PSRR dan penggunaan LDO pasca-switching untuk sensor analog</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah psrr dan penggunaan ldo pasca-switching untuk sensor analog dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Power Supply Rejection Ratio (PSRR) tinggi dari LDO untuk membersihkan ripple dari buck converter sebelum masuk ke ADC presisi.</p>
  <h4>Poin bahasan</h4><p>Definisi PSRR (dB) sebagai fungsi frekuensi; penurunan PSRR di atas ratusan kHz; arsitektur hibrida Buck (efisien) diikuti LDO berderau rendah untuk V_DDA/AVDD. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Pelemahan ripple: V_ripple_out = V_ripple_in × 10^(-PSRR / 20). Untuk PSRR = 40 dB, ripple turun 100×.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buck converter untuk menurunkan 24 V menjadi 3,8 V secara efisien, lalu pasang LDO low-noise 3,3 V khusus untuk domain analog sensor atau presisi ADC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ripple buck 50 mVpp pada 100 kHz melewati LDO dengan PSRR 50 dB, ripple yang tersisa hanya sekitar 0,16 mVpp (jauh di bawah 1 LSB ADC 12-bit 3,3 V ≈ 0,8 mV). Latihan: Hitung sisa ripple jika PSRR turun ke 20 dB pada frekuensi 1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Rancangan referensi tegangan bandgap diskrit berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas catu daya dengan pemisahan analog/digital pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka PSRR pada 120 Hz tetap berlaku pada frekuensi switching buck converter 1 MHz.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan thermal pad dan via stitching pembuang panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan thermal pad dan via stitching pembuang panas dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memaksimalkan penyaluran panas dari bawah kemasan IC SMD menuju bidang tembaga dalam dan bawah papan.</p>
  <h4>Poin bahasan</h4><p>Exposed thermal pad (EPAD); susunan thermal via diameter kecil (0,3 mm) ke ground plane; bahaya solder wicking bila via terlalu besar tanpa tenting/plugging. (IPC-2221B, 2012; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Array via 3×3 atau 4×4 dengan jarak pitch 1,0 mm di bawah pad termal dapat menurunkan resistansi termal efektif papan secara signifikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan thermal pad IC regulator ke area tuangan tembaga (copper pour) di top layer dan teruskan melalui array thermal via ke ground plane internal atau bottom layer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambahkan bidang tembaga 20×20 mm dengan 12 thermal via di bawah paket QFN/HTSSOP regulator memangkas R_θJA aktual dari 80 °C/W menjadi ~42 °C/W, menurunkan suhu chip lebih dari 20 °C. Latihan: Tentukan aturan solder mask untuk via di bawah thermal pad.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain heatsink aluminium ekstrusi eksternal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan keandalan termal pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan thermal via terbuka berdiameter 0,8 mm langsung di tengah pad IC sehingga pasta solder tersedot turun dan meninggalkan sambungan kosong (void).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Switching Regulator (Buck dan Boost) untuk Embedded</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dasar pemilihan topologi switching, perhitungan komponen eksternal utama, serta cara menjaga loop arus switching tetap kecil.</p>
  <details>
  <summary><h3>A. Topologi buck, boost, dan buck-boost dalam sistem baterai/industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah topologi buck, boost, dan buck-boost dalam sistem baterai/industri dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur konverter DC-DC switching sesuai hubungan rentang tegangan input terhadap tegangan keluaran.</p>
  <h4>Poin bahasan</h4><p>Buck (step-down: 24 V/12 V ke 5 V/3,3 V); Boost (step-up: baterai 3,7 V ke 5 V/12 V); Buck-Boost (baterai Li-ion 4,2-3,0 V ke 3,3 V stabil); efisiensi tipikal 85% hingga 95%. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle ideal buck: D ≈ V_out / V_in. Duty cycle ideal boost: D ≈ 1 - (V_in / V_out).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu evaluasi tegangan input minimum dan maksimum (termasuk lonjakan transien adaptor); jika rentang V_in melintasi V_out, pilih topologi buck-boost otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan 24 V industri ke 3,3 V dengan arus 500 mA memakai buck sinkron efisiensi 88% hanya membuang panas ~0,22 W, jauh lebih baik dibanding LDO yang membuang 10,35 W. Latihan: Hitung duty cycle ideal untuk buck 12 V ke 3,3 V dan boost 3,3 V ke 5 V.</p>
  <h4>Batas Cakupan</h4><p>Topologi terisolasi flyback atau forward tegangan tinggi dibahas pada Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kriteria efisiensi dari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih konverter boost saat tegangan baterai masih bisa lebih tinggi daripada tegangan keluaran yang diinginkan.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan induktor, arus saturasi, dan frekuensi switching</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan induktor, arus saturasi, dan frekuensi switching dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai induktansi minimum dan memastikan inti induktor tidak mengalami saturasi pada arus puncak beban.</p>
  <h4>Poin bahasan</h4><p>Ripple arus induktor (umumnya 20% hingga 40% dari I_out); arus saturasi I_sat vs arus termal I_rms; kompromi ukuran induktor vs rugi switching pada frekuensi tinggi (500 kHz vs 2 MHz). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus induktansi buck: L = (V_out × (V_in - V_out)) / (ΔI_L × f_sw × V_in), dengan ΔI_L ≈ 0,3 × I_out_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih induktor berpelindung magnetis (shielded inductor) dengan rating I_sat minimal 30% di atas arus puncak I_peak = I_out_max + ΔI_L/2 agar radiasi EMI kecil dan tidak jenuh saat beban kejut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buck 12 V ke 3,3 V, I_out = 1 A, f_sw = 500 kHz, ΔI_L = 0,3 A memberi L = (3,3 × 8,7) / (0,3 × 500000 × 12) ≈ 15,9 µH (pilih standar 15 µH atau 22 µH dengan I_sat ≥ 1,8 A). Latihan: Hitung ulang L jika f_sw dinaikkan menjadi 2 MHz.</p>
  <h4>Batas Cakupan</h4><p>Perancangan lilitan transformator magnetik kustom tidak termasuk dalam cakupan.</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi fisik area switching pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Memilih induktor hanya berdasarkan nilai µH dan arus rata-rata I_rms tanpa memeriksa nilai I_sat sehingga induktansi runtuh saat lonjakan arus.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor input/output dan estimasi ripple tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapasitor input/output dan estimasi ripple tegangan dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran kapasitansi masukan dan keluaran agar ripple switching tetap kecil dan stabil saat lonjakan beban.</p>
  <h4>Poin bahasan</h4><p>Kapasitor input menyerap arus pulsa diskontinu (RMS current); kapasitor output meredam ΔI_L; kontribusi ESR terhadap ripple tegangan. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi ripple output buck (MLCC ESR rendah): ΔV_out ≈ ΔI_L / (8 × f_sw × C_out) + ΔI_L × ESR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan kapasitor keramik input X7R/X5R tepat menempel pada pin VIN dan PGND IC buck untuk menahan lonjakan arus pulsa sebelum menyebar ke seluruh papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan ΔI_L = 0,3 A, f_sw = 500 kHz, dan C_out efektif 20 µF (ESR 5 mΩ), ΔV_out ≈ 0,3/(8×500000×20e-6) + 0,3×0,005 = 3,75 mV + 1,5 mV = 5,25 mVpp. Latihan: Evaluasi pengaruh pemakaian kapasitor elektrolit ESR 100 mΩ.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kompensasi loop tipe II/III mendalam berada di luar lingkup pengantar praktis ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan derating tegangan MLCC dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rating arus RMS kapasitor input sehingga kapasitor cepat panas dan kehilangan umur pakai.</p>
  </details>
  <details>
  <summary><h3>D. Aturan tata letak hot-loop kritis pada konverter buck</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan tata letak hot-loop kritis pada konverter buck dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meminimalkan luas loop arus berkecepatan dI/dt tinggi agar papan switching tidak berubah menjadi pemancar radio EMI.</p>
  <h4>Poin bahasan</h4><p>Identifikasi hot loop buck (C_in -> Sakelar High-Side -> Sakelar Low-Side/Dioda -> C_in); penempatan kompak satu sisi; pemendekan node switch (SW) tembaga. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Radiasi magnetik loop proporsional terhadap luas area A dan laju perubahan arus dI/dt (E ∝ A × f × I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Routelah komponen hot-loop terlebih dahulu sebelum jalur sinyal lain; gunakan bidang tembaga pendek dan lebar untuk node SW (namun jangan terlalu luas agar tidak menjadi antena kapasitif E-field).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan kapasitor input 10 µF sejauh 15 mm dengan jalur via memanjang meningkatkan paku derau switch dari 80 mV ke 650 mV; menggesernya 1 mm tepat di samping pin VIN/GND IC memangkas noise ke 70 mV. Latihan: Identifikasi komponen yang membentuk hot loop pada topologi boost.</p>
  <h4>Batas Cakupan</h4><p>Simulasi elektromagnetik 3D penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk kepatuhan ground plane pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan jalur komunikasi sensitif (SPI, ADC, atau antena WiFi) tepat di bawah node switching SW atau induktor.</p>
  </details>
  <details>
  <summary><h3>E. Mode hemat daya PFM vs PWM paksa (forced PWM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mode hemat daya pfm vs pwm paksa (forced pwm) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode kerja buck converter agar efisien saat beban mikroampere namun tetap rendah noise saat membaca sensor presisi.</p>
  <h4>Poin bahasan</h4><p>Pulse Frequency Modulation (PFM/eco-mode) pada beban ringan (efisiensi tinggi namun ripple frekuensi rendah acak); forced PWM (ripple tetap mudah difilter). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak IC buck modern memiliki pin MODE untuk berpindah antara PFM (saat tidur) dan PWM paksa (saat akuisisi ADC aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika perangkat ditenagai baterai dan memiliki mode tidur panjang, pilih buck berfitur PFM dengan I_q di bawah 10 hingga 20 µA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buck 12 V ke 3,3 V pada beban tidur 100 µA hanya efisien 20% bila terkunci di mode PWM paksa, namun naik menjadi 78% ketika menggunakan mode PFM otomatis. Latihan: Kapan mode forced PWM tetap lebih disukai meskipun efisiensi beban ringan rendah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur PMIC multi-kanal kompleks untuk prosesor aplikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi penghematan daya dari Buku 65 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira efisiensi puncak 92% di halaman depan datasheet tetap berlaku ketika MCU hanya menarik arus tidur 50 µA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Power Sequencing, Reset Supervisor, dan Brown-Out</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian urutan penyalaan banyak rail tegangan, pencegahan latch-up, dan jaminan kondisi reset bersih.</p>
  <details>
  <summary><h3>A. Kebutuhan power-up dan power-down sequencing multi-rail</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kebutuhan power-up dan power-down sequencing multi-rail dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan I/O dan arus bocor internal ketika sistem memakai lebih dari satu tegangan (misal 1,8 V inti dan 3,3 V I/O).</p>
  <h4>Poin bahasan</h4><p>Urutan standar rail core vs I/O; pemanfaatan pin Enable (EN) dan Power Good (PG) berantai; pembatas laju naik tegangan (soft-start); pelepasan daya terbalik saat mati. (Horowitz &amp; Hill, 2015; Yiu, 2013)</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai sequencing sederhana: Output PG regulator 1 terhubung ke pin EN regulator 2 agar rail kedua hanya menyala setelah rail pertama stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bagian Power Supply Sequencing di datasheet MCU/sensor kompleks (seperti kamera, FPGA, atau modul seluler) agar tidak melanggar urutan maksimum selisih tegangan antar-rail.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah sensor gambar menuntut rail 2,8 V analog menyala lebih dulu sebelum 1,8 V digital. Merangkai sinyal Power-Good dari LDO 2,8 V ke pin Enable LDO 1,8 V memastikan aturan selalu terpenuhi. Latihan: Gambarkan diagram urutan daya 3-rail untuk MCU + LCD + radio.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengendali sequencing PMBus digital untuk server.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perancangan multi-regulator dari Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal logika 3,3 V dari satu modul masuk ke chip kedua yang rail dayanya belum selesai menyala.</p>
  </details>
  <details>
  <summary><h3>B. IC voltage supervisor eksternal dibanding brown-out internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah ic voltage supervisor eksternal dibanding brown-out internal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan brown-out detector bawaan MCU tidak cukup dan memerlukan IC reset supervisor khusus berpresisi tinggi.</p>
  <h4>Poin bahasan</h4><p>Toleransi ambang reset presisi (±1,5% pada IC supervisor eksternal seperti TPS3823/MCP809); waktu tunda pelepasan reset (t_reset ≈ 140-200 ms); pengawas watchdog eksternal. (White, 2024; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan ambang reset V_th_rst berada di atas tegangan kerja minimum MCU namun di bawah tegangan operasi normal terendah (termasuk toleransi dan ripple).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perangkat industri atau mesin yang sering mengalami penurunan tegangan acak (sags), tambahkan IC supervisor eksternal murah berpin open-drain ke jalur NRST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada baterai yang turun perlahan melewati 2,7 V, beberapa MCU tidak melakukan reset bersih tanpa supervisor eksternal sehingga instruksi baca Flash menjadi korup. Supervisor dengan ambang 2,93 V memastikan reset bersih instan. Latihan: Hitung rentang ambang V_th_rst aman untuk rail 3,3 V ±3% dengan MCU minimal 2,7 V.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian proteksi overvoltage crowbar SCR berdaya besar berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan recovery sistem dari Buku 65 Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan rangkaian RC sederhana (10 kΩ + 100 nF) pada pin reset yang gagal mereset bersih saat tegangan input naik sangat lambat.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen arus lonjakan awal (inrush current) dan soft-start</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah manajemen arus lonjakan awal (inrush current) dan soft-start dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kedipan rail sumber daya dan trip proteksi overcurrent ketika kapasitor papan besar terisi saat penyalaan pertama.</p>
  <h4>Poin bahasan</h4><p>Arus pengisian kapasitor I = C × (dV / dt); fitur soft-start internal buck; penggunaan load switch dengan pembatas slew-rate (controlled rise time). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: Mengisi kapasitor bulk 470 µF dari 0 V ke 5 V dalam waktu 0,5 ms menarik arus rata-rata I = 470e-6 × (5 / 0,0005) = 4,7 A!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan load switch terintegrasi (atau rangkaian RC soft-start pada gate P-MOSFET) untuk subsistem berkapasitansi tinggi agar tegangan rail utama tidak anjlok saat subsistem dinyalakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyalakan modul modem seluler dengan kapasitor 1000 µF langsung dari pin MOSFET memicu brown-out reset pada MCU. Menambah kontrol slew-rate 2 ms pada gate P-MOSFET menurunkan arus puncak dari 5 A ke 0,8 A. Latihan: Hitung durasi rise time minimum agar arus pengisian 220 µF ke 3,3 V tetap di bawah 300 mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirkuit pre-charge DC bus ratusan volt pada kendaraan listrik.</p>
  <h4>Keterkaitan</h4><p>Menjaga stabilitas catu daya terhadap lonjakan beban pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang kapasitor elektrolit ribuan µF langsung di belakang konektor USB (batas spesifikasi USB inrush biasanya 10 µF).</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan reset tak disengaja akibat noise pin NRST</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pencegahan reset tak disengaja akibat noise pin nrst dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi jalur reset aktif-rendah dari lonjakan elektromagnetik lingkungan mesin dan sentuhan ESD.</p>
  <h4>Poin bahasan</h4><p>Resistor pull-up eksternal kuat (4,7 kΩ hingga 10 kΩ); kapasitor filter 100 nF dekat pin NRST; routing jalur NRST sependek mungkin jauh dari jalur PWM/switching. (Espressif Systems, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kapasitor filter NRST terlalu besar (&gt; 1 µF), pulsa pemrograman otomatis dari debugger SWD dapat gagal memicu reset cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti nilai rekomendasi resmi vendor (umumnya 100 nF ke GND dan 10 kΩ pull-up ke 3,3 V) dan pastikan koneksi tombol reset dilengkapi jalur pengosongan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan kendali mengalami reset hantu setiap kali solenoida di dekatnya mati karena jalur NRST sepanjang 6 cm berjalan sejajar kabel motor. Memperpendek jalur dan menempatkan 100 nF tepat di kaki chip menghilangkan masalah. Latihan: Jelaskan interaksi kapasitor NRST terhadap mode Connect Under Reset.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan tombol bootloader dan EN ESP32 telah dijelaskan di Buku 65 Bab 3B.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan uji reset lapangan pada Buku 65 Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin reset mengambang hanya karena datasheet menyatakan ada pull-up internal lemah 40 kΩ.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi awal mati listrik (Power-Fail Warning) untuk simpan data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deteksi awal mati listrik (power-fail warning) untuk simpan data dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan komparator atau input deteksi tegangan sebelum regulator turun guna menyimpan log kritis secara aman.</p>
  <h4>Poin bahasan</h4><p>Pembagian kapasitas holdup C_hold pada sisi input tinggi (misal 12 V/24 V) sebelum regulator; pemicu interupsi PVD/EXI saat input jatuh ke 80%; estimasi waktu tulis EEPROM/FRAM. (White, 2024; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tersimpan di kapasitor input: E = 0,5 × C × (V_warn² - V_min²). Waktu tahan: t_hold = E / P_load.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika perangkat wajib menyimpan penghitung produksi terakhir saat listrik pabrik padam, gunakan FRAM/MRAM yang cepat menulis (mikrodetik) alih-alih Flash/EEPROM yang lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rail input 24 V memiliki C_bulk = 470 µF dan alarm aktif pada 18 V menuju batas buck 6 V. Energi tersedia ≈ 0,5 × 470e-6 × (324 - 36) = 67,7 mJ. Pada beban 1 W, sistem punya waktu ~67 ms untuk mematikan aktuator dan menulis log. Latihan: Hitung C_bulk minimum untuk t_hold = 20 ms pada beban 0,5 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi UPS baterai besar AC/DC.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan operasional data produksi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengukur drop tegangan di sisi output 3,3 V yang sudah terlambat karena saat turun, sisa waktu hidup hanya hitungan mikrodetik.</p>
  </details>
  <details>
  <summary><h3>F. Penggunaan reset controller dan power-fail pada lingkungan pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan reset controller dan power-fail pada lingkungan pabrik dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan proteksi brown-out pada perangkat baterai portabel versus panel kontrol 24 V berbeban motor.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat drop tegangan (baterai menurun lambat vs panel industri mengalami sag transien tajam); peran kapasitor holdup input tinggi. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela waktu pemulihan brown-out harus selalu disertai log penyebab reset di register RCC/status MCU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji respons brown-out dengan menurunkan tegangan bench supply secara perlahan maupun cepat untuk memastikan tidak ada keadaan setengah-aktif (zombie state).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengendali mesin pabrik yang mengalami sag 50 ms saat motor besar menyala diatasi dengan menaikkan kapasitas holdup di rail 24 V sebelum buck converter sehingga 3,3 V tidak pernah jatuh. Latihan: Tentukan waktu holdup minimum untuk sag 100 ms pada beban 1 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain UPS eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan realitas instalasi lapangan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya pemutusan daya tajam menggunakan sakelar tanpa pernah menguji penurunan tegangan lambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Decoupling Capacitor dan Jaringan Distribusi Daya (PDN)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa kapasitor decoupling bekerja sebagai penyedia muatan lokal pada berbagai rentang frekuensi dan bagaimana penempatannya menentukan keberhasilan PCB.</p>
  <details>
  <summary><h3>A. Impedansi kapasitor nyata (ESR, ESL) dan resonansi diri (SRF)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah impedansi kapasitor nyata (esr, esl) dan resonansi diri (srf) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa kapasitor fisik tidak bersifat ideal pada frekuensi tinggi dan mengapa beberapa nilai kapasitansi dipasang paralel.</p>
  <h4>Poin bahasan</h4><p>Model RLC seri kapasitor nyata; Equivalent Series Resistance (ESR); Equivalent Series Inductance (ESL); Self-Resonant Frequency (SRF). (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>f_SRF = 1 / (2π √(L_ESL × C)). Di atas f_SRF, kapasitor justru berperilaku seperti induktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan paket SMD kecil (0402 atau 0603) untuk kapasitor decoupling frekuensi tinggi karena semakin pendek dimensi bodi dan pad-nya, semakin kecil nilai ESL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor keramik 100 nF 0603 (ESL ~0,8 nH) memiliki f_SRF sekitar 18 MHz, sedangkan 10 µF 1206 (ESL ~1,5 nH) sekitar 1,3 MHz. Kombinasi keduanya menutupi rentang impedansi rendah jauh lebih lebar. Latihan: Hitung f_SRF untuk kapasitor 10 nF dengan ESL = 0,6 nH.</p>
  <h4>Batas Cakupan</h4><p>Analisis impedansi target PDN memakai network analyzer profesional berada pada cabang elektronika lanjut Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Dasar teoretis bagi aturan penempatan pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu kapasitor elektrolit besar 1000 µF saja dan menganggap seluruh kebutuhan decoupling frekuensi tinggi sudah beres.</p>
  </details>
  <details>
  <summary><h3>B. Aturan penempatan fisik decoupling di kaki IC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan penempatan fisik decoupling di kaki ic dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan kapasitor decoupling sedekat mungkin dengan pin daya MCU agar arus lonjakan cepat tidak menempuh jalur induktif panjang.</p>
  <h4>Poin bahasan</h4><p>Urutan wajib aliran arus: Plane Daya -> Via -> Pad Kapasitor -> Pin VDD IC (dan sebaliknya untuk GND); meminimalkan jarak loop dan pemakaian via ganda bila perlu. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap 1 mm panjang trace tipis menyumbang sekitar 0,5 hingga 1 nH induktansi parasitik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu taruh tepat satu kapasitor 100 nF di samping setiap pasangan pin VDD/VSS MCU, dan satu kapasitor bulk lokal 4,7 µF hingga 10 µF per chip/sisi IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meletakkan jalur trace 8 mm di antara pad kapasitor 100 nF dan pin VDD menambah ~6 nH yang menaikkan lonjakan tegangan L×dI/dt secara signifikan dibanding meletakkannya 1 mm tepat di kaki chip. Latihan: Audit gambar tata letak sebuah sudut IC LQFP-48 untuk menemukan penempatan kapasitor terburuk.</p>
  <h4>Batas Cakupan</h4><p>Kapasitor terbenam di dalam substrat (embedded capacitance) tidak dibahas pada skala buku ini.</p>
  <h4>Keterkaitan</h4><p>Berjalan beriringan dengan aturan ground plane pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh 6 kapasitor decoupling berjajar rapi di pinggir papan agar tampak estetis tetapi jauh dari pin VDD MCU.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitansi antar-bidang (interplane capacitance) pada PCB 4-lapis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapasitansi antar-bidang (interplane capacitance) pada pcb 4-lapis dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan lapisan PWR dan GND yang berdekatan pada PCB 4-lapis sebagai kapasitor alami berinduktansi sangat rendah.</p>
  <h4>Poin bahasan</h4><p>C_plane = ε_0 × ε_r × A / d; efektivitas pada frekuensi di atas ratusan MHz saat kapasitor diskrit sudah menjadi induktif. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk FR-4 (ε_r ≈ 4,3) dan jarak d = 0,2 mm, kapasitansi alami sekitar 19 pF/cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menggunakan PCB 4-lapis, usahakan lapisan PWR dan GND berada bersebelahan dan tumpang tindih seluas mungkin untuk mendapatkan manfaat peredaman alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bidang daya dan ground seluas 50 cm² berjarak 0,2 mm menyumbang sekitar 950 pF kapasitansi terdistribusi ber-ESL ultra-rendah tanpa memakan satu pad komponen pun. Latihan: Bandingkan kapasitas antar-bidang jika jarak dielektrik meningkat menjadi 1,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan resonansi rongga gelombang elektromagnetik PCB berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat alasan pemilihan stackup 4-lapis dari Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan lapisan PWR di luar bersebelahan dengan udara dan memisahkannya jauh dari bidang GND.</p>
  </details>
  <details>
  <summary><h3>D. Efek anti-resonansi saat menggabungkan kapasitor paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah efek anti-resonansi saat menggabungkan kapasitor paralel dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali puncak impedansi tajam akibat interaksi induktif kapasitor kecil dan kapasitif kapasitor besar yang berbeda nilai.</p>
  <h4>Poin bahasan</h4><p>Anti-resonance peak antara kapasitor beda dekade (misal 10 µF dan 10 nF); cara meredamnya dengan meminimalkan jarak fisik serta memakai nilai sama dalam jumlah paralel atau ESR terkendali. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan nilai seragam 100 nF sebanyak yang dibutuhkan tiap pin VDD daripada mencampur terlalu banyak nilai aneh tanpa simulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti rekomendasi decoupling dari application note/reference schematic resmi vendor MCU karena telah tervalidasi terhadap pola lonjakan arus inti chip tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggabungkan 100 nF dan 10 nF acak tanpa kebutuhan nyata dapat menimbulkan puncak impedansi di sekitar 30 MHz; memakai beberapa 100 nF identik + satu 4,7 µF bulk umumnya sudah memberikan kurva PDN rata dan aman. Latihan: Sebutkan 2 alasan mengapa jumlah 100 nF sama dengan jumlah pasangan pin VDD/VSS.</p>
  <h4>Batas Cakupan</h4><p>Optimasi numerik PDN dengan SPICE multi-node dibahas di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik pemilihan kapasitor dari Bab 2C dan Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 5 nilai kapasitor berbeda (1 µF, 470 nF, 100 nF, 10 nF, 1 nF) secara asal di setiap pin tanpa alasan teknis.</p>
  </details>
  <details>
  <summary><h3>E. Filter Ferrite Bead (pi-filter) untuk isolasi rail analog dan RF</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah filter ferrite bead (pi-filter) untuk isolasi rail analog dan rf dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ferrite bead bersama kapasitor secara tepat untuk meredam derau frekuensi tinggi tanpa menciptakan osilasi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik impedansi ferrite bead (contoh 600 Ω @ 100 MHz); batas arus DC dan DCR; bahaya resonansi dengan kapasitor keramik ber-Q tinggi bila tanpa redaman. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih arus rating ferrite bead minimal 2× arus DC maksimum domain tujuan guna mencegah saturasi magnetis yang menghilangkan fungsi peredamnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan ferrite bead hanya pada jalur berarus relatif stabil (misal V_DDA analog atau catu PHY), jangan pada jalur arus lonjakan motor atau langsung sebelum pin daya utama radio WiFi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang ferrite bead 120 Ω @ 100 MHz (DCR 0,15 Ω) diikuti kapasitor 10 µF + 100 nF pada input AVDD ADC STM32 memangkas noise digital di atas 20 MHz secara efektif. Latihan: Hitung jatuh tegangan DC pada ferrite bead DCR 0,2 Ω bila arus beban 150 mA.</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter EMI saluran AC mode bersama (common-mode choke mains) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan pemisahan analog/digital pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menaruh ferrite bead kecil berarus 100 mA pada rail utama ESP32 yang menarik puncak 350 mA saat transmisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aturan Routing Dasar, Lebar Jalur, dan Via</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas parameter fisik jalur tembaga untuk membawa arus aman tanpa panas berlebih serta teknik routing rapi yang ramah manufaktur.</p>
  <details>
  <summary><h3>A. Perhitungan lebar jalur arus berdasarkan IPC-2221 dan IPC-2152</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perhitungan lebar jalur arus berdasarkan ipc-2221 dan ipc-2152 dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lebar jalur daya tembaga yang aman untuk arus tertentu pada batas kenaikan suhu ΔT yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Persamaan empiris IPC-2221 (k=0,048 luar, k=0,024 dalam); keterbatasan IPC-2221 dibanding grafik koreksi IPC-2152; peran ketebalan tembaga 1 oz vs 2 oz. (IPC-2221B, 2012; IPC-2152, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>IPC-2221: I = k × (ΔT)^0,44 × (A)^0,725 dengan A dalam mil² dan ΔT dalam °C; lebar W = A / ketebalan_tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan IPC-2221 sebagai estimasi awal cepat untuk kenaikan suhu ΔT = 10 °C hingga 20 °C, lalu verifikasi dengan grafik IPC-2152 dan kapabilitas minimum pabrikan untuk arus tinggi atau ruang sempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur luar 1 oz (tebal 1,37 mil) pembawa 5 A dengan target ΔT = 10 °C memerlukan luas A ≈ 150 mil², sehingga lebar W ≈ 110 mil (≈ 2,8 mm). Menaikkan ke tembaga 2 oz memangkas lebar menjadi setengahnya. Latihan: Gunakan persamaan IPC-2221 untuk menghitung lebar jalur luar 1 oz bagi arus 2 A dengan ΔT = 10 °C.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan jatuh tegangan busbar tembaga ratusan ampere berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar dimensi jalur motor dan rail input pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Meroute jalur daya 3 A menggunakan lebar default 0,2 mm (8 mil) hingga jalur menjadi sekering yang memanas dan terkelupas.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas arus via dan aturan via paralel (via stitching)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapasitas arus via dan aturan via paralel (via stitching) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah via yang diperlukan saat jalur daya berpindah lapisan agar tidak terjadi titik panas lokal.</p>
  <h4>Poin bahasan</h4><p>Resistansi dan kapasitas arus satu via standar (diameter bor 0,3 mm, plating 20-25 µm ≈ 1 hingga 1,5 A); pemakaian beberapa via paralel pada perpindahan layer daya. (IPC-2221B, 2012; IPC-2152, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk arus beban I_load, pasang minimal N_via = ceil(I_load / 1,0 A) ditambah 1 via cadangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali jalur 3,3 V/5 V/12 V atau jalur GND komponen daya besar pindah lapisan, tempatkan klaster 2 hingga 4 via paralel dengan jarak merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan rail 24 V 4 A dari top layer ke bottom layer hanya melalui satu via 0,3 mm menciptakan bottleneck panas dan induktansi tinggi; memasang 4 via paralel membagi arus ke 1 A per via dan menekan jatuh tegangan. Latihan: Berapa via paralel yang aman untuk jalur arus 6 A?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mikrovia laser HDI (stacked/staggered via).</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan lebar jalur dari Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menggambar jalur daya selebar 3 mm lalu menyambungkannya ke bidang bawah hanya memakai satu via kecil 0,25 mm.</p>
  </details>
  <details>
  <summary><h3>C. Jatuh tegangan resistif (IR drop) pada jalur panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jatuh tegangan resistif (ir drop) pada jalur panjang dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah jalur daya panjang masih menjaga tegangan akhir sesuai batas toleransi meski secara termal sudah aman.</p>
  <h4>Poin bahasan</h4><p>Resistivitas tembaga ρ ≈ 1,72 × 10^-8 Ω·m (20 °C) dan kenaikan +0,39%/°C saat panas; R = ρ × L / (W × t); V_drop = I × R. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 1 oz tembaga (35 µm), resistansi lembar (sheet resistance) ≈ 0,49 mΩ/persegi (pada 20 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung baik kenaikan suhu maupun IR drop pada jalur panjang (&gt; 5 cm); gunakan copper pour/polygon daripada jalur tipis untuk distribusi tegangan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur 1 oz selebar 0,5 mm sepanjang 100 mm memiliki 200 persegi, sehingga R ≈ 0,1 Ω. Pada arus 2 A, jatuh tegangan mencapai 0,2 V (6% dari 3,3 V!) yang sangat mengganggu stabilitas logika. Latihan: Hitung IR drop jika lebar diperbesar menjadi 2,5 mm.</p>
  <h4>Batas Cakupan</h4><p>Efek kulit (skin effect) pada frekuensi radio di atas ratusan MHz diulas pada Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan bagi desain papan pengendali aktuator dan LED panjang.</p>
  <h4>Kesalahan umum</h4><p>Berhenti menghitung setelah melihat jalur tidak terlalu panas tanpa mengecek apakah tegangan ujung turun di bawah batas minimum chip.</p>
  </details>
  <details>
  <summary><h3>D. Jarak bebas (clearance) dan creepage untuk pencegahan loncatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jarak bebas (clearance) dan creepage untuk pencegahan loncatan dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jarak aman minimum di antara dua jalur tembaga berbeda tegangan sesuai standar IPC-2221.</p>
  <h4>Poin bahasan</h4><p>Perbedaan clearance (jarak udara) vs creepage (jarak merambat di permukaan papan); pengaruh debu, kelembapan, dan conformal coating; tabel tegangan IPC-2221B/C. (IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh referensi umum IPC-2221 untuk lapisan luar tanpa coating: 0-15 V minimal ~0,1 mm; 31-50 V minimal ~0,6 mm; 51-100 V minimal ~0,6 mm (tapi selalu cek tabel standar lengkap &amp; kemampuan pabrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan jarak ekstra (minimal 1,0 hingga 1,5 mm) di antara jalur motor 24 V/48 V dan jalur sinyal 3,3 V untuk mengantisipasi debu bengkel atau percikan cairan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di lingkungan pabrik berdebu konduktif, jarak 0,2 mm antara jalur 48 V dan pin ADC 3,3 V rawan mengalami kebocoran arus saat lembap. Melebarkan jarak ke 1,5 mm ditambah lapisan conformal coating meningkatkan ketahanan drastis. Latihan: Tentukan clearance minimum untuk jalur internal 24 V.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan creepage tegangan AC jala-jala 230/400 VAC wajib mengacu pada standar keselamatan listrik IEC 62368-1 / IEC 60664 di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan keandalan lapangan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan aturan default CAD 0,127 mm (5 mil) dipakai seragam untuk seluruh papan termasuk area daya 48 V.</p>
  </details>
  <details>
  <summary><h3>E. Aturan sudut routing, panjang bersih, dan hindari acid trap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan sudut routing, panjang bersih, dan hindari acid trap dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan praktik geometri routing bersih untuk memudahkan manufaktur, mengurangi pantulan, dan menjaga kerapian estetika.</p>
  <h4>Poin bahasan</h4><p>Penggunaan belokan 45° atau lengkung dibanding sudut tajam 90°; menghindari percabangan lancip (kurang dari  90°) yang berpotensi menjadi acid trap saat etching; routing ortogonal antar lapisan. (IPC-2221B, 2012; Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PCB modern dengan etsa alkalin, sudut 45° tetap menjadi konvensi terbaik untuk keterbacaan visual, jarak aman seragam, dan kontrol panjang jalur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan jalur utama di Top layer secara dominan horizontal dan di Bottom/Sinyal2 secara dominan vertikal agar persilangan tidak saling mengunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan persilangan sudut 45° yang rapi membuka ruang lebih luas di sekitar paket LQFP-64 sehingga setiap jalur keluar tanpa menjepit jalur tetangganya. Latihan: Rapikan 3 titik percabangan lancip pada contoh layout.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tuning panjang jalur (length matching serpentine) milimeter untuk memori DDR.</p>
  <h4>Keterkaitan</h4><p>Standar praktis sebelum masuk ke desain ground plane dan return path.</p>
  <h4>Kesalahan umum</h4><p>Memakai jalur sudut tajam atau berbelit-belit hanya untuk menyambung dua pad yang berjarak 5 mm.</p>
  </details>
  <details>
  <summary><h3>F. Panduan cepat membaca kurva derating arus di datasheet komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah panduan cepat membaca kurva derating arus di datasheet komponen dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan komponen daya (MOSFET, dioda, konektor, induktor) masih aman di atas suhu ambien ruangan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan suhu kasus (T_C) dengan suhu udara ambien (T_A); derating daya maksimum komponen SMD terhadap kenaikan suhu (power derating curve). (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Resistor 0603 berating 0,1 W pada 70 °C dapat turun kapasitas dayanya menjadi hanya 0,05 W ketika suhu ambien mencapai 110 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu baca kondisi kaki catatan tabel datasheet: angka arus maksimum di halaman depan hampir selalu mengasumsikan pendinginan ideal tak terbatas (T_C = 25 °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah MOSFET berlabel 20 A ternyata hanya mampu melewatkan sekitar 3 A secara kontinu pada PCB biasa tanpa heatsink sebelum melampaui suhu junction 125 °C. Latihan: Hitung arus kontinu maksimum MOSFET bila R_DS(on)=50 mΩ, R_θJA=62 °C/W, dan target kenaikan suhu ≤ 50 °C.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan termal transien pulsa tunggal menggunakan kurva Z_θJC hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan termal Bab 2, Bab 16, dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih MOSFET 10 A untuk beban kontinu 8 A hanya dengan membaca baris pertama judul datasheet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ground Plane dan Jalur Arus Balik (Return Path)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep paling menentukan dalam integritas sinyal dan EMC papan embedded: bagaimana arus kembali memilih jalurnya.</p>
  <details>
  <summary><h3>A. Jalur arus balik DC (resistansi minimum) vs AC (induktansi minimum)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jalur arus balik dc (resistansi minimum) vs ac (induktansi minimum) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sinyal digital berkecepatan tinggi selalu mengalir kembali tepat di bawah jalurnya pada bidang ground terdekat.</p>
  <h4>Poin bahasan</h4><p>Hukum impedansi frekuensi tinggi (Z = R + jωL); efek induktansi timbal balik memusatkan arus balik tepat di bawah jalur sinyal; luas loop minimal. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada frekuensi di atas ~100 kHz, reaktansi induktif mendominasi resistansi sehingga arus balik memeluk jalur sinyal untuk meminimalkan energi medan magnet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sediakan bidang referensi ground utuh tepat di lapisan sebelah jalur sinyal digital utama (clock SPI, USB, UART cepat, PWM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal PWM 100 kHz dengan tepi naik 5 ns tetap mengandung komponen energi di atas 60 MHz; arus baliknya tidak mengambil garis lurus menuju konektor tetapi mengikuti tepat di bawah jalur PWM. Latihan: Jelaskan perbedaan jalur balik arus 10 Hz vs 10 MHz pada satu ground plane lebar.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan Maxwell penuh berada pada mata kuliah elektromagnetika Bidang 03/04.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip inti yang melandasi pemisahan analog/digital (Bab 8) dan routing cepat (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal hanya peduli pada sambungan jalur maju (forward trace) dan menganggap jalur GND bisa berputar memutar melalui satu kabel tipis.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya membelah ground plane (slot/split) di bawah jalur sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bahaya membelah ground plane (slot/split) di bawah jalur sinyal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis lonjakan radiasi EMI dan derau ketika sebuah jalur sinyal melintasi celah atau belahan di lapisan ground bawahnya.</p>
  <h4>Poin bahasan</h4><p>Peningkatan drastis area loop arus balik saat sinyal melintasi celah; transformasi jalur menjadi antena dipole slot; kenaikan crosstalk ke jalur tetangga. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Satu celah sepanjang 2 cm di ground plane yang dilintasi jalur clock SPI dapat meningkatkan emisi teradiasi belasan dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga lapisan ground plane seutuh mungkin; bila terpaksa menarik jalur pendek di lapisan ground pada PCB 2-lapis, segera kembalikan ke lapisan atas sependek mungkin (lompatan jumper kecil) dan jaga agar tidak memutus jalur balik bus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memotong ground plane dengan jalur 5 V selebar 1 mm sepanjang 5 cm tepat di bawah bus I2S/SPI menimbulkan gangguan audio dan gagal uji pra-kepatuhan EMI. Memindah jalur 5 V ke top layer segera menurunkan derau drastis. Latihan: Periksa contoh layout 2-lapis untuk mengidentifikasi celah terpanjang pada layer bawah.</p>
  <h4>Batas Cakupan</h4><p>Celah isolasi galvanik sejati (seperti optocoupler atau transformator isolasi tegangan tinggi) merupakan pengecualian wajib tanpa ada jalur tembaga melintas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip stackup 4-lapis dari Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Membangun beberapa jalur panjang di lapisan bawah yang bersama-sama mengiris papan menjadi dua pulau ground terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Via stitching untuk menyatukan bidang ground atas dan bawah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah via stitching untuk menyatukan bidang ground atas dan bawah dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan jajaran via ground penghubung agar potensi referensi seragam di seluruh permukaan papan serta membentuk pagar perisai tepi.</p>
  <h4>Poin bahasan</h4><p>Penempatan via ground di dekat setiap via perpindahan sinyal; jarak pagar via tepi (edge stitching) ≤ λ/20 untuk frekuensi harmonik tertinggi; pengurangan impedansi ground. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis jarak via stitching: setiap kali sinyal berpindah dari lapisan referensi atas ke bawah, taruh satu via GND dalam jarak ≤ 2 mm dari via sinyal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan meninggalkan 'pulau tembaga mati' (dead copper islands) yang tidak tersambung ke ground plane; hapus atau ikat ke GND melalui minimal satu via.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada modul WiFi/BLE 2,4 GHz (panjang gelombang di FR-4 ≈ 6 cm), jarak via pagar perisai tepi yang disarankan adalah sekitar ≤ 3 mm (λ/20). Latihan: Hitung jarak via stitching maksimum untuk frekuensi harmonik 500 MHz di FR-4.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kaleng perisai logam (RF shield can) untuk desain penerima radio sensitif.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan strategi kepatuhan layout modul RF.</p>
  <h4>Kesalahan umum</h4><p>Menaburkan ratusan via acak di tengah papan tanpa menempatkan via GND di dekat titik transisi via sinyal cepat.</p>
  </details>
  <details>
  <summary><h3>D. Pengertian copper pour dan thermal relief pada pad solder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengertian copper pour dan thermal relief pada pad solder dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur sambungan pad ke bidang ground plane besar agar solder tetap mudah meleleh tanpa memicu cold joint.</p>
  <h4>Poin bahasan</h4><p>Jari-jari thermal relief (spokes) pada pad through-hole maupun SMD ground; trade-off antara kemudahan solder dan induktansi sambungan; penggunaan direct connect khusus untuk komponen daya/frekuensi tinggi tertentu. (IPC-2221B, 2012; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Standar thermal relief: 4 jari selebar 0,25 hingga 0,4 mm sudah memadai untuk pin sinyal maupun IC umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan thermal relief untuk semua pin konektor dan kapasitor kecil agar tidak terjadi efek 'tombstoning' akibat satu sisi pad SMD meleleh jauh lebih lambat dari sisi lain saat reflow.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor 0603 dengan satu sisi terhubung langsung ke ground plane masif (tanpa thermal relief) selalu berdiri tegak (tombstone) saat proses oven reflow karena sisi VCC panas duluan. Latihan: Tentukan kapan direct connect lebih disukai dibanding thermal relief.</p>
  <h4>Batas Cakupan</h4><p>Profil suhu oven reflow industri berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mendukung kemudahan manufaktur (DFM) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan seluruh pin ground konektor daya besar hanya dengan jari relief tipis sehingga resistansi dan panas meningkat.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa jalur balik saat terjadi perpindahan lapisan sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa jalur balik saat terjadi perpindahan lapisan sinyal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan inspeksi visual layer-demi-layer sebelum mengirim Gerber guna memastikan setiap sinyal kritis memiliki referensi ground utuh.</p>
  <h4>Poin bahasan</h4><p>Teknik overlay dua lapisan di CAD; pemeriksaan kontinuitas jalur GND di sekitar konektor keluar; identifikasi area padat deretan via (swiss-cheese effect). (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Waspadai deretan via berdekatan yang ruang anti-pad-nya saling bersentuhan membentuk celah tersembunyi di bidang ground internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser deretan via konektor berjarak cukup agar tembaga ground masih dapat mengalir di antara setiap dua via yang bersebelahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Barisan 16 via rapat di bawah konektor membentuk tembok berlubang yang memotong plane GND internal selebar 20 mm; menggeser via menjadi pola zig-zag (staggered) memulihkan jalur tembaga utuh di antaranya. Latihan: Lakukan audit swiss-cheese pada baris pin header ganda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis S-parameter transisi via di atas 5 GHz.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup disiplin ground plane sebelum membahas domain analog/digital.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ground plane otomatis utuh hanya karena polygon GND berwarna hijau memenuhi sebagian layar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemisahan Domain Analog, Digital, dan Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menata papan sinyal campuran (mixed-signal) agar pembacaan ADC dan sensor presisi tidak terganggu oleh switching digital dan arus motor.</p>
  <details>
  <summary><h3>A. Strategi partisi penempatan dibanding membelah ground plane</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah strategi partisi penempatan dibanding membelah ground plane dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pendekatan modern mengutamakan satu ground plane utuh dengan penempatan komponen terpartisi dibandingkan ground split fisik.</p>
  <h4>Poin bahasan</h4><p>Risiko loop besar ketika sinyal melewati celah ground split; strategi partisi tata letak (zona Analog, zona Digital, zona Daya/Motor); arus balik terpisah secara alami. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika blok analog ditaruh di sisi kiri, digital di tengah, dan daya tinggi di kanan di atas satu ground plane utuh, jalur arus baliknya tetap terpisah tanpa membentuk celah antena.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hanya gunakan ground split terpisah dengan satu titik jembatan (net tie / star point) bila benar-benar dibutuhkan pada instrumen audio/metrologi ekstrem dan pastikan nol jalur sinyal digital pernah melintasi celah tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memisahkan area ADC 16-bit di sisi atas papan dan driver motor stepper di sisi bawah di atas satu plane GND penuh menurunkan noise pembacaan lebih baik daripada membelah papan lalu menarik kabel SPI melintasi belahan. Latihan: Gambarkan pembagian zona 3 area untuk PCB pengendali suhu industri.</p>
  <h4>Batas Cakupan</h4><p>Tata letak sistem isolasi tegangan tinggi medis berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep arus balik dari Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Membelah AGND dan DGND secara manual lalu memasang ferrite bead di antara keduanya sambil membiarkan jalur clock SPI melompati belahan tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Koneksi pin AGND/DGND pada MCU dan ADC mixed-signal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah koneksi pin agnd/dgnd pada mcu dan adc mixed-signal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pin ground analog dan digital chip secara benar sesuai kaidah pabrikan tanpa menciptakan perbedaan tegangan ground.</p>
  <h4>Poin bahasan</h4><p>Skema koneksi pin AGND dan DGND ke satu ground plane lokal tepat di bawah IC; batas maksimum perbedaan tegangan AGND-DGND (umumnya kurang dari  0,3 V); penggunaan ferrite bead hanya pada rail daya AVDD, bukan pada GND. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Peringatan: memasang induktor atau resistor di antara AGND dan DGND sering memicu kegagalan EMC dan merusak proteksi ESD pin ADC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sambungkan seluruh pin AGND dan DGND langsung ke bidang ground utama sependek mungkin, lalu pisahkan daya AVDD melalui ferrite bead atau LDO bersih tersendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada STM32 LQFP-64, pin VSSA dan VSS sama-sama dijatuhkan melalui via pendek ke bidang GND utuh, sedangkan VDDA disuplai melalui LDO low-noise khusus (atau pi-filter ferrite). Latihan: Sebutkan akibat bila selisih tegangan AGND dan DGND melonjak ke 0,5 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain layout ADC delta-sigma 24-bit presisi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemakaian LDO PSRR tinggi dari Bab 2D dan pi-filter Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan VSSA melalui kawat panjang menuju konektor daya sementara VSS berada di sisi lain papan.</p>
  </details>
  <details>
  <summary><h3>C. Routing sinyal analog lemah dan penggunaan guard ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah routing sinyal analog lemah dan penggunaan guard ring dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi jalur sensor sensitif (termokopel, load cell, fotodioda) dari kebocoran arus permukaan dan kapasitansi coupling sinyal digital.</p>
  <h4>Poin bahasan</h4><p>Pemendekan jalur impedansi tinggi; jarak bebas minimal 3× lebar jalur dari sinyal digital cepat (3W rule); guard ring terhubung ke ground/bias yang sama; hindari jalur paralel panjang dengan clock/PWM. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan 3W: jarak pusat-ke-pusat antara dua jalur berdekatan minimal 3× lebar jalur (sisakan ruang kosong ≥ 2W di antara tepi jalur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila jalur sensor harus bersilangan dengan jalur digital di lapisan sebelah, buatlah persilangan tegak lurus 90° untuk meminimalkan kapasitansi mutual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur penguat load cell mV yang awalnya berjalan sejajar 3 cm dengan kabel PWM motor mengalami lonjakan pembacaan 4%. Menggesernya sejauh 5 mm dan menempatkan di balik zona ground memangkas gangguan di bawah 0,1%. Latihan: Tentukan jarak aman bagi dua jalur lebar 0,25 mm menurut aturan 3W.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan driven guard ring aktif untuk arus pikoampere berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan sinyal sensor sebelum masuk ke konektor industri (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan jalur input penguat diferensial terpisah jauh sehingga keduanya menangkap noise yang berbeda (menurunkan CMRR).</p>
  </details>
  <details>
  <summary><h3>D. Menghindari gangguan balik dari aktuator dan switching besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari gangguan balik dari aktuator dan switching besar dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi area driver H-bridge, relay, dan buck converter dari zona sensor dan osilator kristal.</p>
  <h4>Poin bahasan</h4><p>Penempatan konektor daya motor di tepi yang sama dengan driver motor agar arus besar tidak melintasi zona MCU; perisai jarak fisik terhadap induktor switching. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi optimal: Konektor Daya -> Proteksi -> Driver Motor -> Konektor Motor berada pada satu ujung papan yang kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan mikrokontroler, kristal, dan sensor analog di sisi berlawanan dari terminal masuk arus motor 12 V/24 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memindahkan konektor keluaran motor stepper dari sisi kiri papan (melewati bawah MCU) ke sisi kanan tepat di sebelah IC driver menghilangkan reset acak akibat kopling magnetis. Latihan: Susun sketsa tata letak blok untuk papan robot dengan 2 driver motor, 1 ESP32, dan 1 IMU.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi filter harmonic jaringan listrik AC.</p>
  <h4>Keterkaitan</h4><p>Menyambung aturan hot-loop buck dari Bab 3D dan pemisahan daya Buku 65 Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menaruh terminal masuk baterai 24 V di ujung kiri papan sementara driver motor berada di ujung kanan sehingga arus puncak 5 A melintas persis di bawah area kristal MCU.</p>
  </details>
  <details>
  <summary><h3>E. Tata letak osilator kristal yang aman dan rendah derau</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tata letak osilator kristal yang aman dan rendah derau dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meroute kristal clock MCU beserta kapasitor bebannya agar stabil terhadap suhu, getaran, dan tidak memancarkan noise RF.</p>
  <h4>Poin bahasan</h4><p>Jarak kristal sependek mungkin ke pin OSC_IN/OSC_OUT; perhitungan kapasitor beban C1=C2=2×(C_L - C_stray); area kosong (keep-out) di bawah kristal dari jalur sinyal lain; cincin ground lokal. (Raspberry Pi Ltd, 2026; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus kapasitor beban kristal: C_load_ext = 2 × (C_L - C_stray), dengan C_stray tipikal sekitar 2 hingga 5 pF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelilingi rangkaian kristal dengan tuangan GND tersambung ke pin VSS terdekat dan larang jalur PWM/SPI/UART melintas di bawah pad kristal maupun lapisan baliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kristal 12 MHz dengan spesifikasi C_L = 10 pF dan estimasi C_stray = 3 pF, pilih kapasitor C1 = C2 = 2 × (10 - 3) = 14 pF (gunakan nilai standar 15 pF). Latihan: Hitung C1 dan C2 untuk kristal 8 MHz dengan C_L = 12 pF dan C_stray = 4 pF.</p>
  <h4>Batas Cakupan</h4><p>Osilator MEMS dan kompensasi TCXO presisi tinggi hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Menunjang kestabilan baud rate UART dan clock USB.</p>
  <h4>Kesalahan umum</h4><p>Menarik jalur kristal sepanjang 3 cm ke pinggir papan sehingga osilasi gagal mulai atau menyimpang frekuensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Routing High-Speed Dasar: USB, SPI Cepat, dan Antena RF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan praktis dasar bagi jalur berkecepatan menengah-tinggi yang lazim dijumpai pada PCB mikrokontroler modern.</p>
  <details>
  <summary><h3>A. Pasangan diferensial USB Full-Speed (90 ohm) dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pasangan diferensial usb full-speed (90 ohm) dasar dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meroute jalur D+ dan D- konektor USB agar memiliki jarak simetris, panjang seimbang, dan bebas dari percabangan.</p>
  <h4>Poin bahasan</h4><p>Impedansi diferensial standar USB 90 Ω; pencocokan panjang D+/D- (toleransi USB FS sangat longgar dibanding HS, targetkan ≤ 2 mm selisih); penghindaran stub dan via berlebih. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Target praktis pada papan MCU: route D+ dan D- berdampingan rapat dari konektor menuju pin MCU dengan referensi GND utuh di bawahnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kalkulator impedansi bawaan pabrikan PCB untuk menentukan lebar dan jarak pasangan diferensial 90 Ω sesuai ketebalan dielektrik stackup 4-lapis yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menarik pasangan USB sepanjang 3 cm pada PCB 4-lapis dengan lebar 0,25 mm dan celah 0,15 mm (disesuaikan tabel pabrik) memberikan koneksi stabil bebas error enumerasi. Latihan: Mengapa resistor seri 22 Ω kadang diperlukan pada jalur D+/D- MCU tertentu?</p>
  <h4>Batas Cakupan</h4><p>USB 3.x SuperSpeed 5+ Gbps dan tuning sub-milimeter berada pada cakupan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemakaian USB native pada RP2040 dan ESP32-S3 (Buku 65).</p>
  <h4>Kesalahan umum</h4><p>Memisahkan jalur D+ memutar lewat sisi kiri konektor dan D- lewat sisi kanan sehingga pasangan diferensial kehilangan kopling.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol skew dan impedansi dasar pada jalur SPI cepat &amp; QSPI</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kontrol skew dan impedansi dasar pada jalur spi cepat &amp; qspi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keandalan komunikasi memori Flash eksternal atau layar kecepatan tinggi di atas 20 hingga 80 MHz.</p>
  <h4>Poin bahasan</h4><p>Jalur clock dan data sependek mungkin; resistor redaman seri (22-33 Ω) di dekat sumber output; pencegahan stub percabangan; keseragaman panjang kasar antar jalur DQ0-DQ3 pada QSPI. (Ott, 2009; Raspberry Pi Ltd, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas toleransi selisih panjang kasar QSPI 80 MHz: upayakan seluruh jalur dalam rentang selisih ≤ 5 hingga 10 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan chip Flash QSPI eksternal tepat bersebelahan dengan pin MCU (jarak ≤ 15 mm) agar jalur tidak memerlukan tuning rumit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada papan RP2040, meletakkan chip Flash W25Q16 hanya 8 mm dari pin QSPI MCU langsung menjamin pembacaan XIP stabil hingga 133 MHz tanpa error. Latihan: Sebutkan risiko memisahkan jalur clock QSPI jauh dari keempat jalur datanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain memori paralel DDR3/DDR4.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis ringing SPI dari Buku 65 Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan percabangan berbentuk huruf T pada satu bus SPI kecepatan tinggi untuk dua perangkat yang jauh terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Aturan penempatan dan keep-out antena modul WiFi/BLE</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan penempatan dan keep-out antena modul wifi/ble dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan modul nirkabel (seperti ESP32-WROOM) secara benar agar jangkauan radio tidak terdegradasi oleh tembaga PCB.</p>
  <h4>Poin bahasan</h4><p>Zona larangan tembaga (keep-out area) di seluruh lapisan tepat di bawah dan samping antena PCB; penempatan modul menjorok ke tepi luar papan; dampak kotak logam. (Espressif Systems, 2026)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan wajib Espressif: tidak boleh ada jalur, ground plane, komponen, atau baut logam dalam jarak clearance yang ditentukan datasheet di sekitar antena (biasanya seluruh tepi papan di depan antena terbuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan ujung antena modul rata atau sedikit menonjol di tepi luar papan PCB dan verifikasi seluruh 4 layer kosong dari tembaga di area keep-out.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membiarkan bidang ground plane bawah tetap mengisi area di bawah antena PCB ESP32 memangkas jangkauan sinyal hingga 15 dB (sekitar seperenam jarak normal). Memotong seluruh layer di zona keep-out memulihkan kinerja penuh. Latihan: Gambarkan posisi pemasangan ideal dua modul (ESP32 + IMU) pada papan 60×40 mm.</p>
  <h4>Batas Cakupan</h4><p>Perancangan jalur antena diskrit mikrostrip 50 Ω dan tuning Pi-matching VNA diulas di cabang RF Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Mengamankan kualitas nirkabel saat berpindah dari DevKit Buku 65 ke PCB produk.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kabel pita atau baterai Li-Po melintang tepat di atas area antena modul saat perakitan akhir.</p>
  </details>
  <details>
  <summary><h3>D. Dasar panjang rambat listrik dan aturan kritis jalurnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dasar panjang rambat listrik dan aturan kritis jalurnya dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan propagasi sinyal di FR-4 untuk mengetahui kapan efek saluran transmisi mulai muncul.</p>
  <h4>Poin bahasan</h4><p>Kecepatan propagasi di stripline/microstrip FR-4 (~15 cm/ns); perbandingan waktu tunda jalur t_pd terhadap waktu naik sinyal t_rise. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>t_pd ≈ L / v_p ≈ 67 ps/cm (di FR-4). Jalur dianggap saluran transmisi kritis saat t_rise &lt; 2 × t_pd (atau L ≥ v_p × t_rise / 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus panjang kritis untuk memfokuskan usaha pencocokan impedansi hanya pada jalur yang benar-benar membutuhkannya, bukan membuang waktu pada sinyal tombol atau LED lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sinyal dengan t_rise = 2 ns pada FR-4 (15 cm/ns), panjang kritisnya sekitar 15 cm. Untuk sinyal ber-rise time cepat 0,5 ns, jalur sepanjang 3,75 cm saja sudah membutuhkan kontrol impedansi atau resistor redaman seri. Latihan: Hitung panjang kritis untuk t_rise = 1 ns.</p>
  <h4>Batas Cakupan</h4><p>Model dispersi dielektrik dan rugi penyisipan frekuensi milimeter gelombang berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memberikan dasar kuantitatif bagi aturan redaman seri Bab 7 dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menilai apakah jalur kritis hanya dari frekuensi clock (misal 1 MHz) tanpa memeriksa seberapa curam waktu naik tepinya (t_rise).</p>
  </details>
  <details>
  <summary><h3>E. Mencegah crosstalk antar jalur sinyal paralel panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah crosstalk antar jalur sinyal paralel panjang dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan induksi sinyal liar antar jalur yang berjalan berdampingan melalui jarak pisah, pemilihan layer, dan pengurangan panjang sejajar.</p>
  <h4>Poin bahasan</h4><p>Crosstalk kapasitif dan induktif; aturan jarak 3W; keunggulan menumpuk jalur ortogonal pada lapisan berbeda; penempatan jalur perisai ground hanya bila benar-benar terikat banyak via. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Makin dekat jarak trace ke bidang referensi GND (tinggi dielektrik H), makin kuat kopling ke ground dan makin lemah crosstalk ke tetangganya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menaruh dua jalur cepat bersebelahan secara paralel sepanjang lebih dari beberapa sentimeter; pisahkan dengan minimal jarak 3W atau pindah salah satu ke lapisan referensi lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan tinggi dielektrik H dari 1,5 mm (2-lapis) ke 0,2 mm (4-lapis) secara drastis menekan kopling crosstalk antar jalur bus paralel tanpa harus melebarkan papan. Latihan: Berikan 3 cara efektif untuk mengurangi crosstalk pada bus data 8-bit sejajar.</p>
  <h4>Batas Cakupan</h4><p>Simulasi ekstraksi medan 2D/3D crosstalk berpresisi tinggi di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan 3W Bab 9C ke integritas sinyal digital cepat.</p>
  <h4>Kesalahan umum</h4><p>Menggambar jalur 'guard trace' tipis panjang di antara dua jalur tanpa mengikatnya ke via GND secara rapat sehingga justru bertindak sebagai resonator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Proteksi ESD, TVS, dan Lonjakan Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik melindungi setiap port eksternal PCB (USB, konektor sensor, terminal daya, tombol) dari pelepasan muatan elektrostatik dan lonjakan induktif.</p>
  <details>
  <summary><h3>A. Standar ESD IEC 61000-4-2 dan ancaman nyata di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah standar esd iec 61000-4-2 dan ancaman nyata di lapangan dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami profil gelombang pelepasan elektrostatik manusia dan level uji ketahanan untuk perangkat industri.</p>
  <h4>Poin bahasan</h4><p>Level uji IEC 61000-4-2 (±4 kV hingga ±8 kV contact discharge; ±8 kV hingga ±15 kV air discharge); waktu naik sub-nanodetik (kurang dari  1 ns) dan arus puncak puluhan ampere singkat. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pin logam, konektor, tombol, atau lubang port yang dapat disentuh tangan manusia wajib dianggap sebagai titik masuk ESD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan perlindungan ESD pada port yang terhubung ke kabel luar ruangan atau sering dipasang-lepas pengguna; komponen proteksi diletakkan secepat mungkin di pintu masuk port.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah panel mesin pabrik yang selalu mengalami hang saat operator mengenakan jaket sintetis menyentuh port USB kembali stabil setelah ditambahkan array dioda TVS berating ±8 kV contact. Latihan: Identifikasi 4 titik masuk ESD pada kotak kontrol konveyor.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kepatuhan penuh di laboratorium tersertifikasi berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketahanan fisik produk pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan dioda clamp ESD internal pin MCU sebagai satu-satunya proteksi kabel eksternal panjang.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan dan penempatan dioda TVS (bi-directional vs uni-directional)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan dan penempatan dioda tvs (bi-directional vs uni-directional) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih parameter kunci dioda Transient Voltage Suppressor agar memotong lonjakan tanpa mengganggu sinyal normal.</p>
  <h4>Poin bahasan</h4><p>Tegangan kerja VRWM (≥ tegangan sinyal normal maksimum); tegangan breakdown VBR; tegangan clamp VC maksimum (wajib di bawah batas rusak pin IC); kapasitansi parasitik (rendah kurang dari  1 pF untuk USB/CAN). (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur wajib sinyal: Konektor -> Pad Dioda TVS -> Jalur menuju IC (tidak boleh ada cabang/stub panjang menuju TVS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan array TVS kapasitansi ultra-rendah (misal USBLC6-2SC6) tepat di samping kaki konektor USB agar lonjakan ESD langsung dialirkan ke ground sebelum masuk ke chip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sinyal USB data 5 V/3,3 V kecepatan tinggi, memasang TVS standar 500 pF merusak bentuk gelombang kotak; memilih array TVS khusus 0,5 hingga 3 pF menjaga sinyal tetap jernih. Latihan: Tentukan VRWM dan polaritas TVS untuk jalur catu 24 VDC dan jalur RS-485 diferensial.</p>
  <h4>Batas Cakupan</h4><p>Perancangan proteksi petir langsung gedung berada pada bidang instalasi listrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keamanan port USB dari Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menaruh dioda TVS 3 cm jauhnya di belakang chip MCU alih-alih tepat di bibir konektor.</p>
  </details>
  <details>
  <summary><h3>C. Resistor seri pembatas arus dan filter RC/ferrite di port I/O</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah resistor seri pembatas arus dan filter rc/ferrite di port i/o dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan resistor seri kecil di belakang TVS untuk menyerap sisa tegangan clamp saat pulsa ESD atau hubung singkat ringan terjadi.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi dua tahap: TVS memotong lonjakan kilovolt ke ~10-15 V, lalu resistor seri (100 Ω hingga 1 kΩ) membatasi arus yang masuk ke dioda ESD internal MCU di bawah beberapa mA. (Horowitz &amp; Hill, 2015; Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>I_clamp = (V_C_tvs - (V_DD + 0,5 V)) / R_seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk input digital lambat (tombol, limit switch, tachometer), gabungkan TVS + resistor seri + kapasitor 10 nF/100 nF untuk proteksi sekaligus filtering debounce.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pin tombol menerima lonjakan yang dipotong TVS ke 12 V, resistor seri 1 kΩ membatasi arus sisa ke pin MCU 3,3 V menjadi (12 - 3,8)/1000 = 8,2 mA (jauh lebih aman dibanding tanpa resistor). Latihan: Hitung arus sisa bila R_seri = 470 Ω.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirkuit pembatas arus analog presisi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat proteksi sementara yang diperkenalkan di Buku 65 Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor seri terlalu besar pada jalur komunikasi cepat hingga merusak konstanta waktu RC tepi sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi overcurrent dengan polyfuse (PPTC) dan sekering</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah proteksi overcurrent dengan polyfuse (pptc) dan sekering dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pengaman arus lebih yang dapat pulih otomatis (resettable PPTC) vs sekering sekali putus (fuse) untuk rail masuk daya.</p>
  <h4>Poin bahasan</h4><p>Arus tahan (I_hold) vs arus trip (I_trip); efek kenaikan suhu ambien (derating termal PPTC); kecepatan putus sekering; jatuh tegangan akibat resistansi internal. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Umumnya I_trip ≈ 2 × I_hold; pada suhu 60 °C, arus tahan efektif PPTC dapat turun sebesar 20 hingga 30%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan sekering atau PPTC sedekat mungkin dengan terminal masuk positif daya sebelum dioda proteksi polaritas terbalik dan regulator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modul 12 V menarik arus nominal 0,6 A di dalam kotak bersuhu 55 °C. Memilih PPTC ber-I_hold 0,75 A di 25 °C akan memicu trip palsu saat panas; menaikkan pilihan ke I_hold 1,1 A (setelah derating) memberikan operasi stabil. Latihan: Tentukan perbedaan skenario di mana sekering kaca/SMD lebih tepat dari PPTC.</p>
  <h4>Batas Cakupan</h4><p>Pemutus sirkuit arus AC gedung berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Bekerja berpasangan langsung dengan proteksi polaritas terbalik pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang PPTC sesudah dioda TVS paralel sehingga saat overvoltage TVS hubung singkat tidak memutus suplai daya.</p>
  </details>
  <details>
  <summary><h3>E. Koneksi chassis ground dan pelepasan ESD ke sasis logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah koneksi chassis ground dan pelepasan esd ke sasis logam dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana arus pelepasan ESD pada cangkang konektor USB/Ethernet dialirkan secara aman tanpa merusak logika internal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Earth/Chassis Ground vs Signal GND; penggunaan kapasitor tegangan tinggi Y-cap (1-2 kV) atau resistor pembuang paralel (1 MΩ) atau sambungan langsung terarah di satu titik. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Cegah muatan statis mengambang terakumulasi di pelat logam enclosure hingga melompat ke papan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti panduan vendor konektor logam industri untuk mengikat shield kabel langsung ke pelindung sasis di dinding kotak agar arus gangguan tidak mengalir melewati ground plane MCU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kotak mesin aluminium, mengikat pelindung kabel USB ke sasis logam tepat di titik masuk konektor mencegah lonjakan ESD melewati jalur MCU. Latihan: Sebutkan alasan memasang resistor 1 MΩ paralel dengan kapasitor Y-cap antara chassis dan signal GND.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan instalasi grounding pabrik mengikuti regulasi keselamatan lokal.</p>
  <h4>Keterkaitan</h4><p>Menutup lapisan perlindungan eksternal sebelum proteksi polaritas daya.</p>
  <h4>Kesalahan umum</h4><p>Menyambung pelindung kabel logam jarak jauh ke pojok tengah ground plane sensitif di dekat ADC.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan perbedaan ESD model manusia (HBM) vs sistem (IEC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah ringkasan perbedaan esd model manusia (hbm) vs sistem (iec) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa label 'ESD protected 2 kV HBM' pada datasheet IC tidak cukup untuk menghadapi dunia nyata.</p>
  <h4>Poin bahasan</h4><p>HBM (Human Body Model, untuk penanganan komponen di pabrik perakitan) vs IEC 61000-4-2 (untuk kontak langsung ke perangkat jadi); energi pulsa IEC jauh lebih besar daripada HBM. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Arus puncak HBM 2 kV ≈ 1,3 A, sedangkan IEC 61000-4-2 8 kV contact mencapai ≈ 30 A puncak!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dioda TVS eksternal di setiap port keluar meskipun datasheet IC mengklaim sudah memiliki proteksi ESD HBM bawaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Chip transceiver UART berlabel ±4 kV HBM tetap rusak saat uji IEC ±4 kV contact di lapangan hingga ditambahkan dioda TVS eksternal tepat di samping konektor. Latihan: Jelaskan mengapa HBM tidak menggantikan TVS.</p>
  <h4>Batas Cakupan</h4><p>Model CDE (Cable Discharge Event) tingkat lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat dasar pemahaman proteksi ESD pada Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menghapus dioda TVS dari BOM dengan alasan penghematan karena melihat angka ESD HBM di datasheet MCU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Proteksi Polaritas Terbalik dan Keamanan Daya Masuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas berbagai sirkuit pencegahan kerusakan akibat salah pasang kabel baterai atau adaptor DC terbalik pada papan embedded.</p>
  <details>
  <summary><h3>A. Dioda seri dan dioda Schottky untuk daya berarus kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dioda seri dan dioda schottky untuk daya berarus kecil dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan solusi paling sederhana dan murah ketika jatuh tegangan 0,3 hingga 0,7 V masih dapat ditoleransi.</p>
  <h4>Poin bahasan</h4><p>Dioda silikon standar (V_f ≈ 0,7 V) vs Schottky (V_f ≈ 0,3-0,5 V); disipasi panas P = I × V_f; arus bocor balik Schottky pada suhu tinggi. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: Pada arus 1 A, dioda Schottky 0,4 V membuang panas 0,4 W (nyaris tidak panas), sedangkan dioda silikon 0,8 V membuang 0,8 W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dioda Schottky seri hanya bila margin tegangan input cukup besar (misal adaptor 12 V atau 24 V menuju buck converter).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memasang dioda seri 1N4007 pada suplai baterai Li-ion 3,7 V langsung menghabiskan 0,7 V yang membuat sistem cepat mati. Untuk baterai tegangan mepet, gunakan P-MOSFET (Bab 11B). Latihan: Hitung disipasi panas Schottky V_f = 0,45 V pada beban 2,5 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyearah aktif jembatan AC-DC.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding awal sebelum solusi ideal-diode MOSFET.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kenaikan arus bocor balik dioda Schottky ketika suhu papan melampaui 70 °C.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi polaritas terbalik rugi-rendah dengan P-MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah proteksi polaritas terbalik rugi-rendah dengan p-mosfet dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian high-side P-MOSFET agar proteksi polaritas terbalik memiliki jatuh tegangan nyaris nol milivolt.</p>
  <h4>Poin bahasan</h4><p>Posisi terbalik drain-source P-MOSFET (body diode mengarah maju saat polaritas benar); aktivasi kanal penuh saat V_GS negatif; dioda zener pelindung gate saat V_in lebih dari  V_GS_max. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tegangan V_drop = I × R_DS(on); rugi panas P = I² × R_DS(on). Contoh: R_DS(on) = 20 mΩ pada 2 A memberi V_drop = 40 mV dan P = 80 mW!</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika V_in dapat melebihi rating V_GS_max MOSFET (umumnya ±12 V atau ±20 V, misalnya pada rail 24 V), wajib pasang dioda zener 10 V/12 V di antara gate dan source serta resistor pembatas arus 47 kΩ-100 kΩ ke GND.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan robot 24 V memakai P-MOSFET R_DS(on) 30 mΩ dilengkapi zener 12 V dan resistor 100 kΩ di gate. Saat kabel terbalik -24 V, gate tertarik positif sehingga MOSFET mati total dan papan selamat. Latihan: Gambarkan arah body diode P-MOSFET saat polaritas benar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirkuit ideal diode controller untuk ORing redundansi daya berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Solusi standar industri untuk hampir seluruh PCB baterai dan 12-24 VDC.</p>
  <h4>Kesalahan umum</h4><p>Memasang P-MOSFET polaritas terbalik pada rail 24 V tanpa zener pelindung gate sehingga oksida gate (batas ±20 V) langsung jebol.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi sekering + dioda antiparalel (crowbar diode)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konfigurasi sekering + dioda antiparalel (crowbar diode) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami opsi proteksi shunt tanpa jatuh tegangan seri yang memutus sekering apabila kabel daya dipasang terbalik.</p>
  <h4>Poin bahasan</h4><p>Dioda berarus lonjakan besar dipasang paralel berlawanan di belakang sekering/PPTC; risiko stres arus sementara pada konektor dan jalur PCB. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar jalur tembaga antara konektor -> sekering -> dioda crowbar wajib tahan arus puncak trip sekering tanpa terbakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode ini hanya sebagai alternatif murah ketika tegangan drop nol mutlak dibutuhkan namun Anda tidak dapat memasang MOSFET; untuk desain produk baru, tetap utamakan P-MOSFET.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada instalasi kendaraan 12 V, jika kabel terbalik, dioda crowbar 5 A segera mengalirkan arus balik hingga sekering 3 A putus dalam hitungan milidetik. Latihan: Jelaskan satu kekurangan utama metode crowbar dibanding P-MOSFET.</p>
  <h4>Batas Cakupan</h4><p>Tidak direkomendasikan tanpa sekering terkoordinasi dengan benar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum proteksi polaritas pada Bab 11A dan Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda crowbar antiparalel tanpa sekering di depannya sehingga adaptor atau jalur PCB terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi overvoltage input dan pemilihan TVS tegangan kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah proteksi overvoltage input dan pemilihan tvs tegangan kerja dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi regulator papan dari lonjakan tegangan transien (load dump atau salah colok adaptor 24 V ke papan 12 V).</p>
  <h4>Poin bahasan</h4><p>Pemilihan TVS daya masuk ber-standoff VRWM sedikit di atas V_in_max normal; batas V_C di bawah V_in_abs_max IC buck; verifikasi durasi pulsa daya (SMBJ 600 W vs SMCJ 1500 W). (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan: V_in_normal_max &lt; V_RWM &lt; V_BR &lt; V_C_max &lt; V_abs_max_regulator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika papan menerima daya dari kabel industri panjang atau baterai kendaraan, selalu pasang TVS SMBJ/SMCJ tepat sesudah sekering dan proteksi polaritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan 12 V memakai regulator buck batas 36 V. Dipilih TVS unidireksional SMBJ15A (VRWM=15 V, V_C=24,4 V) sehingga lonjakan transien 30 V/50 V dipotong aman di bawah batas 36 V regulator. Latihan: Evaluasi kecocokan SMBJ28A untuk sistem 24 V dengan regulator batas 40 V.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi penuh lonjakan otomotif ISO 7637-2 berada pada ranah khusus Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proteksi ESD sinyal pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira dioda TVS dapat menahan salah pasang adaptor DC 24 V secara terus-menerus (padahal TVS dirancang hanya untuk pulsa milidetik, bukan beban DC kontinyu).</p>
  </details>
  <details>
  <summary><h3>E. Power ORing aman antara USB 5 V dan catu daya eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah power oring aman antara usb 5 v dan catu daya eksternal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah arus balik masuk ke port USB laptop ketika papan terhubung ke catu daya eksternal sekaligus kabel pemrograman.</p>
  <h4>Poin bahasan</h4><p>Pasangan dua dioda Schottky low-Vf; ideal diode controller (LM66100/LTC4412); prioritas sumber eksternal di atas USB memakai P-MOSFET. (Horowitz &amp; Hill, 2015; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor balik ke host USB tidak boleh melebihi batas spesifikasi standar USB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan IC power-mux atau sirkuit ORing yang diuji agar pengguna bebas mencolok kabel USB untuk debugging kapan pun saat sistem ditenagai adaptor 12 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai dua dioda Schottky membuat tegangan 5 V eksternal memberi daya tanpa risiko memaksa arus balik 12 V atau 5,2 V ke port motherboard laptop pengembang. Latihan: Mengapa dioda Schottky dipilih dibanding dioda 1N4007 untuk jalur USB 5 V?</p>
  <h4>Batas Cakupan</h4><p>Negosiasi daya USB-C Power Delivery (PD) 20 V berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Mengatasi isu back-powering yang diperingatkan pada Buku 65 Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menyambung pin VBUS USB langsung ke output regulator 5 V onboard tanpa dioda pemisah atau sakelar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Konektor Industri, Mounting, dan Ketahanan Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan konektor yang tahan getaran, tarikan kabel, dan korosi untuk produk sistem tertanam yang bekerja di lingkungan mesin nyata.</p>
  <details>
  <summary><h3>A. Pemilihan konektor wire-to-board tahan getaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan konektor wire-to-board tahan getaran dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis konektor sesuai arus, jumlah siklus pasang-lepas, dan kondisi getaran mekanis di lapangan.</p>
  <h4>Poin bahasan</h4><p>Terminal blok bersekrup atau pegas (Wago/Phoenix Contact) untuk instalasi kabel lapangan; konektor berpengunci positif (JST-XH, Molex Micro-Fit/Mini-Fit) untuk sambungan internal kotak; konektor bundar M8/M12 untuk IP67. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu beri margin arus rating konektor minimal 1,5× hingga 2× arus operasi kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari memakai pin header 2,54 mm biasa tanpa pengunci (non-latching) pada produk yang terpasang di mesin bergetar atau kendaraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sambungan sensor kecepatan pada mesin press gagal karena pin header terbuka lepas setelah 2 minggu getaran; menggantinya dengan konektor latched Molex Micro-Fit atau terminal pegas menghentikan kegagalan. Latihan: Pilih jenis konektor yang cocok untuk kabel 24 V 3 A di luar panel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar konektor serat optik atau RF koaksial tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan dari konektor prototipe Buku 65 Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Memakai konektor FPC/FFC pita tipis yang tidak berpengunci di dalam perangkat industri bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Pencegahan tarikan kabel (strain relief) dan pengamanan solder joint</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pencegahan tarikan kabel (strain relief) dan pengamanan solder joint dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi pad tembaga PCB dari sobek akibat tarikan fisik atau lenturan kabel yang berulang.</p>
  <h4>Poin bahasan</h4><p>Lubang pengikat kabel (zip-tie holes) pada tepi PCB; penggunaan konektor through-hole berjangkar mekanis (mounting tabs/bosses); menghindari konektor SMD murni untuk kabel berat. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tarik pengguna seharusnya ditahan oleh enclosure atau bodi jangkar konektor, bukan oleh lapisan perekat tembaga PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk konektor yang sering dicabut-pasang (seperti USB-C atau jack DC), pilih versi hybrid/through-hole shield legs agar kekuatan mekanis jauh lebih tinggi dibanding SMD murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Port Micro-USB SMD murni pada rev A lepas beserta pad tembaganya setelah 30 kali cabut-pasang; beralih ke USB-C dengan 4 kaki shield through-hole menaikkan ketahanan hingga ribuan siklus. Latihan: Tentukan posisi lubang zip-tie bagi kabel sensor keluar dari PCB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain cetakan grommet karet kedap air.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persyaratan keandalan getaran pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyolder kabel serabut tebal langsung ke pad SMD datar tanpa lubang penyangga mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Penandaan silkscreen jelas dan anti-kesalahan teknisi lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penandaan silkscreen jelas dan anti-kesalahan teknisi lapangan dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan lapisan silkscreen untuk mempercepat perakitan, pemecahan masalah, dan mencegah kesalahan sambung.</p>
  <h4>Poin bahasan</h4><p>Label nama rail tegangan (+24V, +5V, GND) dan arah polaritas tepat di sebelah terminal; indikator pin 1; nama proyek, nomor revisi (Rev 1.1), dan tanggal; kode QR/area kosong untuk nomor seri. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran font silkscreen minimum terbaca nyaman: tinggi ≥ 1,0 mm dengan tebal garis ≥ 0,15 mm (sesuai batas pabrikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menaruh teks silkscreen menimpa pad tembaga terbuka atau lubang via; cek tampilan akhir layer silkscreen di Gerber viewer sebelum memesan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memberi label tegas '24V IN +/-' dan 'DO NOT EXCEED 30V' tepat di samping terminal masuk mengurangi kesalahan teknisi pabrik saat instalasi di panel gelap. Latihan: Daftar 5 informasi identitas wajib di sudut belakang PCB produk.</p>
  <h4>Batas Cakupan</h4><p>Penerapan pencetakan laser kode bar produksi massal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memudahkan proses bring-up dan pengujian pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencetak PCB tanpa nomor revisi sehingga sulit membedakan papan Rev A dan Rev B di meja kerja.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan komponen berat dan aturan jarak ke tepi PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penempatan komponen berat dan aturan jarak ke tepi pcb dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah retak solder atau terlepasnya komponen berat (induktor besar, kapasitor elektrolit, relay) akibat getaran atau lenturan papan.</p>
  <h4>Poin bahasan</h4><p>Jarak komponen SMD (terutama kapasitor keramik MLCC) minimal 3 hingga 5 mm dari tepi potong V-cut/panelisasi; orientasi sumbu panjang MLCC sejajar garis potong untuk mencegah retak lentur; lem penguat opsional (staking/RTV). (IPC-2221B, 2012; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor keramik MLCC sangat rapuh terhadap gaya tekuk papan (board flex) ketika dekat lubang baut atau garis pemotongan V-score.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan kapasitor keramik berukuran besar (1206 ke atas) menjauh dari sudut lubang mounting M3 dan orientasikan tegak lurus terhadap arah lengkungan paling mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga kapasitor MLCC 1206 yang terletak 1 mm di tepi garis patah panelisasi V-cut mengalami retak mikro dan hubung singkat dua bulan kemudian. Memindahnya 4 mm ke dalam mengatasi risiko tersebut. Latihan: Mengapa MLCC yang retak bisa gagal sebagai hubung singkat?</p>
  <h4>Batas Cakupan</h4><p>Analisis elemen hingga (FEA) frekuensi resonansi papan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan aturan panelisasi DFM pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kapasitor MLCC tepat menempel di pinggir lubang baut tempat papan melentur saat dikencangkan.</p>
  </details>
  <details>
  <summary><h3>E. Tata letak grounding lubang mounting dan isolasi terhadap sasis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah tata letak grounding lubang mounting dan isolasi terhadap sasis dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan lubang baut logam dihubungkan ke GND papan, dihubungkan melalui kapasitor/resistor, atau diisolasi penuh.</p>
  <h4>Poin bahasan</h4><p>Mounting hole plated (terhubung GND) vs non-plated (terisolasi); pencegahan ground loop bila beberapa titik baut menyambung sasis yang sama; perlindungan washer nilon. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan opsi NPTH (non-plated) bila Anda belum yakin sasis akan berfungsi sebagai pelindung EMI atau tempat kembalinya arus gangguan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sering kali konfigurasi paling aman adalah menyediakan pad cincin baut yang dapat dipasang jumper/resistor 0 Ω atau kapasitor Y-cap opsional selama uji pra-kepatuhan EMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kotak aluminium mesin berpotensi gangguan, empat lubang baut diisolasi menggunakan spacer nilon sementara hanya satu titik di dekat konektor input yang diikat ke chassis ground. Latihan: Jelaskan risiko bila jalur 12 V lewat terlalu dekat dengan tepi lubang baut logam.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan isolasi keselamatan kelas I/II alat listrik rumah tangga berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan konsep chassis ground Bab 11E dengan mekanis papan.</p>
  <h4>Kesalahan umum</h4><p>Mengikat keempat baut ke signal ground tanpa memeriksa apakah sasis juga terhubung ke ground motor berarus tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Desain untuk Manufaktur (DFM) dan Perakitan (DFA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan praktis agar file desain PCB dapat difabrikasi tanpa penolakan pabrik dan dirakit dengan hasil solder optimal.</p>
  <details>
  <summary><h3>A. Menyesuaikan Design Rules (DRC) dengan kapabilitas pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan design rules (drc) dengan kapabilitas pabrikan dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfigurasi aturan minimum trace/space, diameter via, dan annular ring sesuai batas aman pabrik pilihan.</p>
  <h4>Poin bahasan</h4><p>Aturan ekonomis standar pabrikan (misal trace/space ≥ 0,15 mm / 6 mil; bor via ≥ 0,3 mm; annular ring ≥ 0,15 mm); menghindari mendorong batas minimum bila tidak perlu agar yield tinggi. (IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus diameter luar via (pad): D_pad ≥ D_drill + 2 × annular_ring_min (contoh: bor 0,3 mm + 2 × 0,15 mm = 0,6 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu unduh profil aturan DRC resmi dari situs pabrikan PCB dan jalankan DRC penuh hingga tercapai 0 error dan 0 unrouted net sebelum mengekspor Gerber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai batas ekonomis 0,2 mm untuk jalur sinyal umum (bukan 0,09 mm) menurunkan biaya cetak dan mencegah cacat putus etsa pada papan industri. Latihan: Hitung diameter pad minimum bila bor via 0,3 mm dan annular ring 0,15 mm.</p>
  <h4>Batas Cakupan</h4><p>Teknologi PCB fleksibel (Flex-PCB) dan rigid-flex berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan routing dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mendesain seluruh papan dengan parameter default CAD tanpa mencocokkan batas minimum pabrikan aktual.</p>
  </details>
  <details>
  <summary><h3>B. Fiducial marker, orientasi seragam, dan stensil pasta solder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah fiducial marker, orientasi seragam, dan stensil pasta solder dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan tanda optik dan konsistensi orientasi komponen guna mempermudah mesin pick-and-place otomatis.</p>
  <h4>Poin bahasan</h4><p>Tiga fiducial marker global berbentuk lingkaran tembaga 1 mm dengan bukaan solder mask 2 mm di sudut papan; penyeragaman arah pin 1 IC dan polaritas dioda/kapasitor; pengurangan penggunaan paket berbeda untuk fungsi sama. (IPC-2221B, 2012; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Minimal 3 fiducial global diletakkan asimetris di tepi papan (atau rel panelisasi) agar mesin dapat mengoreksi rotasi dan skala secara akurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konsolidasikan nilai resistor/kapasitor BOM (misal cukup pakai 10 kΩ, 4,7 kΩ, 1 kΩ, dan 100 nF) guna menghemat jumlah reel pengumpan (feeder) di lini perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengurangi variasi resistor dari 18 nilai unik menjadi 9 nilai standar mempercepat waktu penyiapan mesin perakitan dan memangkas biaya set-up pabrik. Latihan: Jelaskan fungsi fiducial lokal di samping IC BGA/QFN pitch halus.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan ketebalan stensil laser step-down khusus berada di ranah proses pabrik SMT.</p>
  <h4>Keterkaitan</h4><p>Memudahkan transisi ke perakitan volume kecil hingga menengah.</p>
  <h4>Kesalahan umum</h4><p>Menyebar arah polaritas 10 dioda identik ke empat arah acak sehingga inspeksi visual manusia sangat rentan melewatkan pemasangan terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Panelisasi (V-cut vs Mouse-Bites) dan rel proses SMT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah panelisasi (v-cut vs mouse-bites) dan rel proses smt dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang susunan beberapa papan dalam satu panel agar mudah dijepit konveyor mesin perakitan dan dipisahkan bersih.</p>
  <h4>Poin bahasan</h4><p>Metode V-cut (hanya untuk bentuk persegi lurus) vs tab-routing/mouse-bites (untuk papan melengkung/bentuk bebas); lebar rel tepi (biasanya 5 mm) tempat lubang tooling dan fiducial. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman komponen dari garis potong V-cut minimal 3 mm agar mata pisau pemotong tidak mengenai kapasitor atau konektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika papan terlalu kecil (&lt; 30×30 mm) atau memiliki konektor menjorok keluar tepi, koordinasikan panelisasi bersama pabrik PCB sebelum rilis produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan sensor bundar 25 mm tidak dapat memakai V-cut lurus; menggunakan panel 3×3 dengan mouse-bites dan rel pinggir 5 mm memungkinkan perakitan mesin otomatis berbiaya rendah. Latihan: Tentukan pilihan panelisasi untuk papan berbentuk huruf L.</p>
  <h4>Batas Cakupan</h4><p>Pengujian beban mekanis pemotong depanelizer pabrik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jarak komponen tepi dari Bab 12D ke manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Menaruh komponen SMD 1 mm di tepi papan sehingga rusak saat papan dilepas dari panel.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Gerber, drill file, BOM, dan Pick-and-Place (CPL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi gerber, drill file, bom, dan pick-and-place (cpl) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan dan kesesuaian seluruh berkas manufaktur di viewer independen sebelum menekan tombol pesan.</p>
  <h4>Poin bahasan</h4><p>Berkas Gerber seluruh lapisan (Copper, Solder Mask, Silkscreen, Edge Cuts); file Excellon Drill (PTH &amp; NPTH); BOM bersih dengan MPN terverifikasi; file koordinat CPL/Centroid. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu buka berkas Gerber dengan viewer pihak ketiga (bukan hanya CAD pembuatnya) untuk mendeteksi lapisan hilang atau teks terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jumlah total lubang bor dan pastikan orientasi rotasi IC di CPL sesuai konvensi pabrik perakitan (misal 0° pin 1 di kiri atas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan visual di Gerber viewer independen menangkap hilangnya lapisan paste mask untuk satu paket QFN sebelum pesanan dibayar. Latihan: Susun daftar periksa 6 item untuk berkas ZIP rilis PCB.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit kontrak SLA pabrikan skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang rilis produksi sebelum pengujian papan fisik.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengekspor file drill NPTH untuk lubang baut plastik sehingga pabrik membuat lubang tidak sesuai dimensi.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari solder bridging dan tombstoning lewat desain pad</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari solder bridging dan tombstoning lewat desain pad dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyesuaian sederhana ukuran pad SMD, pembukaan solder mask, dan via-in-pad agar hasil reflow tinggi tanpa cacat.</p>
  <h4>Poin bahasan</h4><p>Penghindaran via terbuka tepat di dalam pad SMD (soldering wicking); lebar solder mask dam di antara kaki IC pitch halus; keseimbangan area tembaga pada dua pad komponen 2-kaki (0402/0603). (IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan solder mask web: jaga minimal 0,08 hingga 0,1 mm jembatan solder mask di antara kaki QFN/TSSOP agar timah tidak menyatu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menaruh via langsung di dalam pad resistor atau kapasitor kecil kecuali pabrik menyediakan layanan via plugged/filled &amp; capped.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu via terbuka di bawah pad resistor 0603 menyedot habis timah ke sisi bawah papan meninggalkan sambungan terbuka (open circuit); menggeser via keluar 0,5 mm dengan jalur pendek memperbaiki hasil 100%. Latihan: Identifikasi dua penyebab utama komponen 0402 berdiri tegak saat reflow.</p>
  <h4>Batas Cakupan</h4><p>Analisis metalurgi paduan solder bebas timbal SAC305 berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan hasil rakitan Rev A agar siap diuji pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyambung satu pad resistor ke bidang ground masif tanpa thermal relief sementara pad sebelahnya hanya terhubung ke jalur tipis 0,15 mm.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Strategi Test Point dan Pengujian Perakitan (DFx)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan titik uji yang memudahkan debugging manual, flashing firmware masal, dan verifikasi fungsional setiap papan keluar pabrik.</p>
  <details>
  <summary><h3>A. Daftar test point wajib untuk papan embedded</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar test point wajib untuk papan embedded dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap rail daya utama, antarmuka debug, dan sinyal diagnostik memiliki pad uji yang mudah dijangkau probe.</p>
  <h4>Poin bahasan</h4><p>Pad TP bulat diameter 1,0 hingga 1,5 mm tanpa solder mask; TP wajib: seluruh rail daya (24V, 5V, 3V3, AVDD), minimal 2 TP GND (termasuk loop), NRST, TX/RX debug, SWDIO/SWCLK, serta indikator sinyal utama. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar test point minimal 2,54 mm (100 mil) bila ingin kompatibel dengan jig jarum pogo-pin berbiaya terjangkau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan seluruh test point di satu sisi papan (umumnya sisi bawah untuk produksi atau sisi atas yang terbuka untuk debugging Rev A) dan beri label silkscreen singkat di sampingnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyediakan 6 test point satu baris (3V3, GND, SWDIO, SWCLK, NRST, TX) memungkinkan pemrograman dan pengujian satu unit PCB baru hanya dalam 10 detik memakai adaptor pogo-pin jepit. Latihan: Tentukan daftar 10 test point minimal bagi papan node sensor ESP32.</p>
  <h4>Batas Cakupan</h4><p>Peralatan In-Circuit Test (ICT) penuh seharga ratusan juta berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik debugging SWD dari Buku 65 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencetak PCB tanpa satu pun test point sehingga insinyur harus menempelkan ujung probe tajam ke kaki IC 0,5 mm.</p>
  </details>
  <details>
  <summary><h3>B. Pemanfaatan footprint SWD pogo-pin (Tag-Connect) hemat ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemanfaatan footprint swd pogo-pin (tag-connect) hemat ruang dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghemat ruang papan dan biaya konektor header permanen sambil tetap mempertahankan akses flashing dan debugging penuh.</p>
  <h4>Poin bahasan</h4><p>Footprint tanpa komponen (Tag-Connect TC2030 6-pin atau pad pogo-pin 1,27 mm); tidak perlu menyolder header fisik di setiap unit produksi; akses langsung ke SWD/UART/BOOT. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan biaya BOM: Rp 0 komponen konektor debug per unit produksi dibandingkan memasang pin header pada ribuan papan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan header pin biasa pada prototipe Rev A bila sering dicolok-lepas di lab, lalu beralih ke pad pogo-pin/Tag-Connect pada revisi produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada modul sensor kompak 30×30 mm, mengganti pin header 2×5 dengan footprint Tag-Connect membebaskan area 60 mm² sekaligus memastikan jalur debug tetap aktif di unit pelanggan bila dibutuhkan servis. Latihan: Gambarkan 6 sinyal wajib pada pad pemrograman STM32.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup enkripsi penguncian port debug produksi massal.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan efisiensi ruang dari Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus koneksi SWD sepenuhnya pada papan produksi lalu kesulitan saat perlu menginvestigasi bug di unit awal.</p>
  </details>
  <details>
  <summary><h3>C. Jumper isolasi daya (0 ohm resistor) untuk bring-up aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jumper isolasi daya (0 ohm resistor) untuk bring-up aman dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memungkinkan pengujian terpisah antara blok power supply dan blok MCU/sensor ketika papan baru pertama tiba dari pabrik.</p>
  <h4>Poin bahasan</h4><p>Penggunaan resistor jumper 0 Ω atau solder-bridge pada jalur keluaran regulator menuju MCU; kemampuan memutus beban jika regulator mengeluarkan tegangan salah. (White, 2024; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan uji aman Rev A: lepas jumper -> uji output regulator tepat 3,30 V -> pasang jumper -> uji arus boot MCU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan jumper 0 Ω pada minimal satu jalur rail utama revisi pertama agar kesalahan pada IC buck converter (misal lupa resistor feedback) tidak langsung membakar MCU mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PCB Rev A, resistor feedback regulator tersolder terbalik sehingga output naik ke 7,2 V. Karena jumper 0 Ω belum dipasang saat uji daya pertama, seluruh MCU dan sensor mahal terselamatkan 100%. Latihan: Tempatkan 2 jumper isolasi paling efektif pada skematik 3-rail.</p>
  <h4>Batas Cakupan</h4><p>Pada revisi produksi matang, jumper opsional dapat diganti jalur tembaga langsung untuk menekan biaya perakitan.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prosedur smoke test Buku 65 Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambung keluaran regulator baru ke semua IC papan tanpa titik pemutusan pengujian.</p>
  </details>
  <details>
  <summary><h3>D. Konsep jig uji fungsional (bed-of-nails sederhana) di pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konsep jig uji fungsional (bed-of-nails sederhana) di pabrik dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme uji otomatis 30 detik yang dijalankan operator pabrik setelah proses penyolderan selesai.</p>
  <h4>Poin bahasan</h4><p>Firmware self-test khusus produksi; pengukuran otomatis tegangan rail, tes I2C/SPI sensor, loopback UART/RS-485, tes nyala LED/relay; pelaporan kode lulus/gagal (pass/fail). (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu uji fungsional per unit (takt time) umumnya di bawah 30 hingga 60 detik untuk batch kecil-menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang agar pin pogo dapat memeriksa setiap port input/output sekaligus memasok daya ke papan tanpa harus mengencangkan baut kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jig uji sederhana berbasis Raspberry Pi/PC menjalankan skrip Python yang mem-flash firmware, memverifikasi ID chip IMU, membaca tegangan rail 3,3 V (±3%), dan mencetak label stiker PASS bila semua tes lolos. Latihan: Susun 5 langkah pengujian otomatis untuk papan pengendali pompa.</p>
  <h4>Batas Cakupan</h4><p>Perancangan sistem ATE industri skala besar berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengujian perangkat lunak otomatis Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Mengirim ratusan unit papan dari pabrik tanpa prosedur uji fungsional karena mengandalkan inspeksi optik AOI semata.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi lembar uji (test specification) dan nomor seri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dokumentasi lembar uji (test specification) dan nomor seri dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat hasil pengujian tiap papan secara terstruktur agar riwayat kualitas dan analisis kerusakan lapangan mudah dilacak.</p>
  <h4>Poin bahasan</h4><p>Nomor seri unik (stiker QR atau UID internal MCU 96-bit pada STM32); pencatatan versi PCB, tanggal uji, tegangan terukur, arus diam, dan status lulus. (White, 2024; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Format rekaman ringkas CSV per batch: {serial_no, pcb_rev, fw_sha, v_3v3, i_idle_mA, i_sleep_uA, status}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan riwayat uji pabrik bersama nomor batch komponen kunci sehingga bila ditemukan cacat komponen, unit terdampak dapat diidentifikasi segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Log uji menunjukkan 5 papan dari batch ke-3 menarik arus tidur 120 µA (normal 18 µA), segera mengarah ke satu rol kapasitor bocor sebelum seluruh unit dikirim ke pelanggan. Latihan: Rancang lembar uji 1 halaman untuk papan Rev A Anda.</p>
  <h4>Batas Cakupan</h4><p>Integrasi sistem ERP pabrik berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur kendali mutu dari prototipe ke lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan semua papan lulus dan gagal tanpa label identitas jelas di meja kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bring-Up PCB Revisi Pertama (Rev A) Secara Sistematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu langkah demi langkah penyalaan pertama papan PCB baru dari inspeksi visual hingga verifikasi semua blok subsistem.</p>
  <details>
  <summary><h3>A. Inspeksi visual optik dan uji hubung singkat tanpa daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah inspeksi visual optik dan uji hubung singkat tanpa daya dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kualitas fisik solder, orientasi komponen, dan resistansi seluruh rail daya sebelum tegangan pertama diberikan.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan mikroskop stereo (solder bridge, komponen miring, pin terangkat); verifikasi orientasi pin 1 IC, dioda, kapasitor tantalum/elektrolit; pengukuran resistansi tiap rail terhadap GND. (White, 2024; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Catat nilai resistansi normal rail 3,3 V-GND dan 5 V-GND sebagai referensi pembanding untuk papan berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan melewati tahap inspeksi visual; satu jembatan solder tipis di bawah kaki QFN dapat langsung terdeteksi sebelum memicu kerusakan arus lebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inspeksi visual menemukan dioda proteksi polaritas terbalik dipasang mundur 180° pada sampel pertama Rev A sehingga dapat diperbaiki dengan hot air sebelum daya dinyalakan. Latihan: Buat daftar periksa 6 langkah inspeksi tanpa daya.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan sinar-X (X-ray) untuk pad bawah BGA dilakukan oleh jasa laboratorium pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengadaptasi uji kontinuitas Buku 65 Bab 6A ke papan PCB baru.</p>
  <h4>Kesalahan umum</h4><p>Terburu-buru menyolok adaptor ke papan yang baru keluar dari kotak pengiriman tanpa mengecek short circuit.</p>
  </details>
  <details>
  <summary><h3>B. Penyalaan bertahap dengan pembatas arus dan pemeriksaan termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyalaan bertahap dengan pembatas arus dan pemeriksaan termal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyalakan rail daya papan secara terkendali sambil memantau arus diam dan kemungkinan titik panas tak wajar.</p>
  <h4>Poin bahasan</h4><p>Bench power supply dengan current limit rendah (misal 50-100 mA awal); pemindaian suhu memakai kamera termal atau termometer IR; pengecekan tegangan tepat di setiap test point rail. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika arus diam tiba-tiba menempel di batas I_limit dan tegangan anjlok, matikan daya segera dan periksa komponen yang terasa hangat (tanda hubung singkat lokal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepas jumper isolasi bila tersedia, verifikasi regulator mengeluarkan tegangan tepat (±2%), periksa ripple dengan osiloskop pegas ground, baru sambungkan daya ke blok MCU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat penyalaan pertama dengan batas 100 mA, arus langsung menyentuh 100 mA dan kamera termal menyorot satu kapasitor tantalum panas 65 °C akibat salah polaritas. Latihan: Tentukan nilai I_limit bertahap untuk papan STM32 + modul radio.</p>
  <h4>Batas Cakupan</h4><p>Analisis termal transien durasi milidetik berada di luar cakupan alat dasar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik bench supply Buku 65 Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan batas arus ke 2 A hanya karena indikator CC menyala pada papan baru tanpa menyelidiki penyebab penarikan arus.</p>
  </details>
  <details>
  <summary><h3>C. Uji koneksi SWD, clock kristal, dan firmware blink pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji koneksi swd, clock kristal, dan firmware blink pertama dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan inti mikrokontroler hidup, merespons probe debug, dan berhasil menjalankan osilator kristal eksternal.</p>
  <h4>Poin bahasan</h4><p>Pembacaan Device ID chip melalui SWD; verifikasi frekuensi clock LSE/HSE (keluaran MCO bila perlu); pengecekan tegangan referensi ADC; uji blink LED dan cetak serial UART. (Noviello, 2025; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan program bring-up paling minimal (hanya aktifkan clock, LED, dan UART) sebelum memuat firmware aplikasi penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu catatan harian (bring-up log) yang mencatat setiap gejala, hasil ukur, dan modifikasi jumper/komponen (bodge wire) yang dilakukan pada Rev A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koneksi SWD berhasil membaca ID STM32 namun firmware macet saat inisialisasi clock HSE; osiloskop mengungkap kristal 8 MHz tidak berosilasi karena kapasitor beban C1/C2 belum terpasang sesuai BOM. Latihan: Urutkan 5 langkah verifikasi jika chip gagal terdeteksi probe SWD.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan fitur aplikasi lanjutan berada pada Buku 64 dan Buku 65.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keberhasilan daya ke berjalannya perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Langsung mem-flash firmware RTOS lengkap berukuran besar saat papan bahkan belum terverifikasi clock dan UART-nya.</p>
  </details>
  <details>
  <summary><h3>D. Teknik rework darurat (bodge wire dan cut-and-jump) untuk validasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah teknik rework darurat (bodge wire dan cut-and-jump) untuk validasi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki kesalahan minor pada papan Rev A di meja kerja sehingga pengujian seluruh fitur tetap bisa selesai sebelum mencetak Rev B.</p>
  <h4>Poin bahasan</h4><p>Pemutusan jalur tembaga hati-hati dengan pisau bedah mikro; penyambungan kawat magnet tipis (wire-wrap 30 AWG) terisolasi; pengamanan kawat dengan lem UV/Kapton tape. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bodge wire wajib difoto dan langsung dicatat di daftar revisi skematik Rev B pada saat itu juga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh jalur hasil pemotongan diverifikasi kembali dengan uji kontinuitas multimeter agar tidak menyisakan serabut tembaga tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur TX/RX sensor tertukar di Rev A. Dengan dua potongan mikro dan dua kawat 30 AWG yang diikat Kapton tape, seluruh uji integrasi sensor dan komunikasi tetap tuntas 100% sehingga Rev B hanya perlu dicetak sekali. Latihan: Sebutkan 3 alat wajib untuk rework SMD sederhana.</p>
  <h4>Batas Cakupan</h4><p>Teknik reballing BGA profesional berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memaksimalkan pembelajaran dari satu putaran fabrikasi Rev A.</p>
  <h4>Kesalahan umum</h4><p>Melakukan 5 modifikasi kabel di papan Rev A tanpa langsung memperbarui skematik CAD sehingga Rev B mengulangi kesalahan yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran komparatif Rev A terhadap baseline prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran komparatif rev a terhadap baseline prototipe dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kualitas sinyal, ripple, arus tidur, dan suhu papan PCB baru terhadap tolok ukur Buku 65.</p>
  <h4>Poin bahasan</h4><p>Perbandingan side-by-side ripple rail 3,3 V, rise time SPI/I2C, konsumsi arus Deep Sleep, dan jangkauan antena WiFi/BLE; pencatatan deviasi. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria naik kelas: performa PCB Rev A wajib setara atau lebih baik daripada baseline prototipe (umumnya ripple dan EMI jauh lebih rendah berkat ground plane).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ada metrik yang justru memburuk (misal arus tidur naik atau jangkauan radio turun), lacak perubahan tata letak atau nilai komponen yang menyebabkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ripple 3,3 V turun dari 95 mVpp (prototipe breadboard Buku 65) menjadi 22 mVpp pada PCB 4-lapis Rev A, dan arus tidur stabil di 19 µA. Latihan: Buat tabel perbandingan 5 metrik antara prototipe dan Rev A.</p>
  <h4>Batas Cakupan</h4><p>Uji kepatuhan emisi penuh dilakukan setelah revisi final stabil.</p>
  <h4>Keterkaitan</h4><p>Menutup validasi fungsional sebelum uji keandalan lingkungan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merayakan papan Rev A yang sekadar menyala LED tanpa mengukur ulang performa daya dan sinyal terhadap target desain.</p>
  </details>
  <details>
  <summary><h3>F. Checklist khusus sebelum memesan jasa perakitan SMT (PCBA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah checklist khusus sebelum memesan jasa perakitan smt (pcba) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penundaan produksi akibat pertanyaan klarifikasi yang berulang dari insinyur pabrik perakitan.</p>
  <h4>Poin bahasan</h4><p>Ketersediaan stok tiap MPN; orientasi polaritas komponen di file CPL; instruksi pembersihan flux; permintaan pengiriman contoh foto pertama (first-article inspection). (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan tinjauan DFM daring yang disediakan pabrik sebelum pembayaran untuk menangkap ketidaksesuaian ukuran pad atau rotasi komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta pabrik mengirim foto satu unit papan pertama yang sudah disolder sebelum mereka menyolder sisa seluruh batch.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inspeksi foto unit pertama langsung menemukan IC regulator terpasang terbalik 180° karena kesalahan konvensi rotasi CPL, sehingga hanya 1 papan yang perlu di-rework alih-alih 50 papan. Latihan: Tambahkan 3 verifikasi pada checklist pesanan SMT pertama Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur negosiasi MOQ pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi langkah penyiapan paket manufaktur pada Bab 13D dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui produksi penuh tanpa melihat pratinjau penempatan komponen atau foto sampel pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Keandalan Lapangan: Temperatur, Kelembapan, dan Getaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengenalan rekayasa ketahanan agar papan embedded tetap bekerja andal di luar ruang laboratorium ber-AC.</p>
  <details>
  <summary><h3>A. Pengaruh suhu operasi dan derating komponen utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengaruh suhu operasi dan derating komponen utama dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rentang suhu komponen (komersial 0-70 °C vs industri -40 hingga +85 °C) dan melakukan derating arus/tegangan.</p>
  <h4>Poin bahasan</h4><p>Pengurangan kapasitas kapasitor elektrolit dan umur pakai (rumus Arrhenius: setiap kenaikan 10 °C memangkas umur kira-kira separuh); efek suhu pada osilator kristal dan regulator. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan umur elektrolit: L_op = L_rated × 2^((T_rated - T_op) / 10). Contoh: kapasitor 2000 jam @ 105 °C beroperasi di 65 °C bertahan ≈ 32.000 jam (~3,6 tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perangkat mesin atau luar ruangan, selalu pilih komponen grade industri (-40 hingga +85 °C) dan utamakan kapasitor keramik/polimer daripada elektrolit basah di titik panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menempatkan kapasitor elektrolit biasa 85 °C tepat di samping regulator panas 75 °C membuat elektrolit kering dalam waktu kurang dari satu tahun. Memindahkannya 2 cm dan memakai tipe 105 °C memperpanjang umur berlipat ganda. Latihan: Hitung perkiraan umur kapasitor 5000 jam @ 105 °C yang beroperasi di 75 °C.</p>
  <h4>Batas Cakupan</h4><p>Pengujian thermal chamber HALT/HASS berskala industri di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pertimbangan termal dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memakai komponen grade komersial 0 °C untuk produk pemantau pendingin gudang beku (-20 °C).</p>
  </details>
  <details>
  <summary><h3>B. Conformal coating untuk perlindungan debu, lembap, dan korosi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah conformal coating untuk perlindungan debu, lembap, dan korosi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lapisan pelindung tipis (akrilik, silikon, uretana) untuk melindungi papan di lingkungan berkelembapan tinggi atau berdebu konduktif.</p>
  <h4>Poin bahasan</h4><p>Jenis coating (akrilik mudah diperbaiki, uretana tahan bahan kimia, silikon tahan suhu luas); area wajib di-masking (konektor, tombol, pad pogo, sensor tekanan/kelembapan berlubang). (IPC-2221B, 2012; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan lapisan umum: 25 hingga 75 µm pada permukaan papan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai secara eksplisit zona keep-out coating pada gambar rakitan pabrik agar sensor suhu/kelembapan (seperti BME280) dan lubang kontak konektor tidak tersumbat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Papan pengendali hidroponik yang mengalami korosi kehijauan di antara kaki MCU setelah 3 bulan di ruang lembap 90% RH bertahan bebas gangguan setelah dilapisi conformal coating akrilik tipis. Latihan: Identifikasi 3 komponen pada PCB Anda yang dilarang terkena lapisan coating.</p>
  <h4>Batas Cakupan</h4><p>Proses pelapisan parylene vakum khusus berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi creepage dari Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan conformal coating ke seluruh papan termasuk ke dalam sakelar geser, konektor USB, dan sensor gas terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Pencucian residu flux pasca-penyolderan dan bahaya korosi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pencucian residu flux pasca-penyolderan dan bahaya korosi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa sisa flux tertentu yang tidak dibersihkan dapat menyebabkan arus bocor pada rangkaian impedansi tinggi dan kelembapan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan flux no-clean, water-soluble, dan rosin; efek kebocoran arus permukaan pada pembagi tegangan megaohm atau kristal osilator; pembersihan dengan isopropil alkohol (IPA) 99% dan sikat ESD. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian berimpedansi &gt; 1 MΩ (seperti kristal 32,768 kHz atau pembagi baterai mikroampere) sangat peka terhadap resistansi permukaan residu flux lembap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan area di sekitar kristal osilator dan sensor analog sensitif benar-benar bersih dari residu flux lengket setelah proses rework tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jam RTC papan selalu meleset beberapa menit per hari akibat residu flux di antara kaki kristal 32,768 kHz yang berubah sedikit konduktif saat lembap. Pencucian IPA 99% memulihkan akurasi seketika. Latihan: Jelaskan mengapa flux water-soluble wajib dicuci bersih total.</p>
  <h4>Batas Cakupan</h4><p>Standar uji kebersihan ionik ROSE test laboratorium berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan konsumsi arus tidur rendah dari Buku 65 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan pasta flux tambahan saat menyolder ulang pin rapat lalu meninggalkannya mengerak di permukaan PCB.</p>
  </details>
  <details>
  <summary><h3>D. Mitigasi getaran mekanis dan kelelahan sambungan solder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mitigasi getaran mekanis dan kelelahan sambungan solder dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penguatan mekanis agar papan dan komponen berat tahan terhadap getaran mesin motor, pompa, atau kendaraan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan titik baut memadai di dekat beban berat; lem silikon netral (RTV non-korosif, bukan asam asetat!) untuk menahan kapasitor besar; pemakaian washer pegas/pengunci ulir (threadlocker) yang sesuai. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan silikon penahan komponen bertipe neutral-cure (bebas asam) karena silikon bangunan biasa mengeluarkan uap asam asetat yang mengorosi jalur tembaga!</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika memasang PCB pada rangka mesin bergetar tinggi, pertimbangkan grommet karet peredam getaran di bawah dudukan papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor elektrolit tinggi 15 mm yang bergetar terus-menerus pada pompa air mematahkan kakinya setelah 400 jam operasi; menahannya dengan setitik silikon elektronik neutral-cure ke papan menyelesaikan kelelahan logam. Latihan: Mengapa lem panas (hot glue) biasa kurang cocok untuk kotak bersuhu 65 °C?</p>
  <h4>Batas Cakupan</h4><p>Uji profil spektrum getaran acak (random vibration PSD) di shaker table dilakukan di fasilitas uji khusus.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemilihan konektor Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lem silikon kaca kamar mandi (asam) untuk merekatkan komponen elektronik.</p>
  </details>
  <details>
  <summary><h3>E. Uji siklus panas sederhana dan burn-in pra-produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji siklus panas sederhana dan burn-in pra-produksi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pengujian penuaan dipercepat berskala kecil untuk menyaring cacat awal (infant mortality) sebelum produk dikirim.</p>
  <h4>Poin bahasan</h4><p>Kurva keandalan bathtub; uji burn-in kontinu 48 hingga 72 jam pada beban penuh di ruang bersuhu hangat aman (misal 45-55 °C) dengan pemantauan log otomatis. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Cacat solder mikro dan komponen lemah cenderung gagal lebih awal selama fase burn-in sebelum sampai ke tangan pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau jumlah reset, suhu permukaan regulator, dan stabilitas pembacaan sensor secara berkala sepanjang masa pengujian burn-in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji burn-in 48 jam di dalam kotak uji 50 °C terhadap 10 unit batch awal mengungkap satu regulator buck mengalami thermal shutdown saat beban penuh; perbaikan array thermal via langsung diterapkan sebelum produksi 100 unit. Latihan: Rancang kriteria lulus burn-in 48 jam bagi papan pengendali motor.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan statistik MTBF penuh standar MIL-HDBK-217 tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menutup validasi keandalan perangkat keras sebelum dokumentasi produksi.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan unit produksi pertama tanpa pernah menguji beban penuh dalam kondisi tertutup hangat lebih dari 15 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Pra-Kepatuhan EMI/EMC di Bangku Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara mendeteksi sumber radiasi elektromagnetik utama sejak di meja kerja sebelum membayar biaya pengujian laboratorium resmi.</p>
  <details>
  <summary><h3>A. Mekanisme emisi: differential-mode vs common-mode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mekanisme emisi: differential-mode vs common-mode dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua sumber utama gangguan elektromagnetik yang keluar dari kabel dan PCB agar penanganannya tepat sasaran.</p>
  <h4>Poin bahasan</h4><p>Emisi differential-mode (akibat luas loop arus sinyal/switching); emisi common-mode (akibat arus mengalir searah di semua konduktor kabel karena ground bounce atau kopling kapasitif). (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Kabel eksternal yang panjang bertindak sebagai antena paling efisien bagi radiasi common-mode bahkan untuk arus mikroampere!</p>
  <h4>Rumus &amp; prosedur</h4><p>Atasi differential-mode dengan memperkecil luas loop dan decoupling dekat IC; atasi common-mode dengan ground plane utuh, common-mode choke, atau inti ferit jepit (ferrite clamp).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran menunjukkan emisi utama keluar lewat kabel sensor 1,5 meter akibat arus common-mode dari node switching buck. Memasang ferrite bead clamp di pangkal kabel langsung meredam emisi sebesar 8 dB. Latihan: Sebutkan 2 cara menekan emisi differential-mode pada konverter buck.</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter kepatuhan resmi untuk uji laboratorium penuh berada pada ranah spesialis Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip hot-loop (Bab 3D) dan ground plane (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menutupi seluruh papan dengan lembaran logam tanpa mengatasi arus common-mode yang mengalir keluar melalui kabel.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi sumber derau memakai near-field probe sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deteksi sumber derau memakai near-field probe sederhana dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan probe medan magnet (loop probe) kecil untuk mencari titik panas radiasi EMI pada papan Rev A.</p>
  <h4>Poin bahasan</h4><p>Cara kerja H-field loop probe yang dipasangkan ke osiloskop FFT atau spectrum analyzer portabel; pemindaian di atas IC switching, induktor, kristal, dan konektor kabel. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Catat lokasi dan frekuensi puncak relatif sebelum dan sesudah modifikasi (uji A/B) agar perbaikan terukur secara objektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gerakkan probe perlahan dalam jarak 2 hingga 5 mm di atas permukaan papan; orientasikan sejajar jalur untuk menangkap kopling magnetis maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemindaian near-field menemukan lonjakan energi kuat di 48 MHz tepat di atas jalur SPI menuju layar LCD; menyisipkan resistor seri 33 Ω di kaki output clock SPI langsung menekan puncak relatif sebesar 10 dB. Latihan: Bandingkan kegunaan H-field probe vs E-field probe saat melacak radiasi.</p>
  <h4>Batas Cakupan</h4><p>Hasil near-field probe bersifat kualitatif/relatif dan tidak menggantikan pengukuran jarak 3 m/10 m di ruang anechoic.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan osiloskop dari Buku 65 Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hilangnya noise pada jarak jauh otomatis dijamin tanpa menguji radiasi di atas kabel panjang.</p>
  </details>
  <details>
  <summary><h3>C. Teknik peredaman cepat: resistor seri, slew-rate, dan spread spectrum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah teknik peredaman cepat: resistor seri, slew-rate, dan spread spectrum dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan penyesuaian perangkat keras kecil maupun fitur perangkat lunak MCU untuk melemahkan harmonik frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Resistor redaman seri 22-47 Ω pada jalur clock/PWM; pemilihan pengaturan drive strength GPIO terendah yang mencukupi (low/medium slew rate di STM32); fitur spread-spectrum clock jika tersedia. (Ott, 2009; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memperlambat rise time t_r dari 2 ns ke 6 ns, amplitudo energi harmonik tinggi di atas ratusan MHz turun drastis tanpa mengubah frekuensi clock utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur bit OSPEEDR GPIO STM32 ke mode LOW atau MEDIUM untuk sinyal biasa (LED, relay, UART lambat, I2C) dan gunakan HIGH hanya untuk bus kecepatan puluhan MHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah register kecepatan pin keluaran SPI dari VERY_HIGH menjadi MEDIUM pada bus 4 MHz menghilangkan overshoot tajam sekaligus memangkas radiasi harmonik di atas 150 MHz. Latihan: Mengapa pengaturan kecepatan pin berlebih merugikan kualitas sinyal?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi filter RF khusus antena seluler.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi praktis antara firmware dan perangkat keras PCB.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua pin GPIO disetel ke kecepatan maksimum (Very High Speed) pada generator kode secara default.</p>
  </details>
  <details>
  <summary><h3>D. Menguji imunitas dasar di lab terhadap gangguan transien</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji imunitas dasar di lab terhadap gangguan transien dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengujian kasar di meja kerja dengan menyalakan beban induktif nyata di sekitar prototipe untuk melihat ketahanan reset dan error bus.</p>
  <h4>Poin bahasan</h4><p>Penempatan relay atau motor AC kecil di dekat papan uji; penggunaan kabel komunikasi panjang uji stres; pemantauan penghitung error CRC/timeout di konsol diagnostik. (Ott, 2009; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Catat rasio paket rusak dan jumlah reset yang terjadi selama 100 siklus pensaklaran beban induktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh antarmuka luar dilengkapi checksum (CRC-8/CRC-16) dan timeout pemulihan agar gangguan sesaat tidak menyebabkan aktuator bertindak salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengaktifkan solenoida 24 V berulang kali di samping PCB Rev A memicu reset pada setiap 10 siklus; menambahkan dioda flyback di solenoida dan kapasitor 100 nF pada jalur NRST menurunkan kegagalan menjadi 0/100 siklus. Latihan: Rancang prosedur uji imunitas sederhana 3 tahap di bengkel.</p>
  <h4>Batas Cakupan</h4><p>Pengujian EFT/Burst dan Surge bersertifikasi IEC 61000-4-4/5 membutuhkan generator khusus tersertifikasi.</p>
  <h4>Keterkaitan</h4><p>Menyambung pengamatan gangguan lapangan dari Buku 65 Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji PCB di lingkungan meja tenang tanpa pernah memaparkannya pada sumber noise realistis.</p>
  </details>
  <details>
  <summary><h3>E. Kapan dan apa yang disiapkan sebelum uji laboratorium EMC resmi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapan dan apa yang disiapkan sebelum uji laboratorium emc resmi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum dokumen dan sampel yang dibutuhkan saat produk komersial bersiap menjalani pengujian regulasi resmi.</p>
  <h4>Poin bahasan</h4><p>Pemilihan mode operasi terburuk (semua beban dan komunikasi aktif); kabel berpanjang standar produksi; dokumentasi diagram blok dan daftar frekuensi clock papan. (Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Pra-syarat uji lab: produk harus beroperasi dalam konfigurasi mekanis akhir (kotak tertutup lengkap) dengan firmware produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan sesi pra-kepatuhan setengah hari terlebih dahulu sebelum memesan jadwal uji sertifikasi penuh guna menghindari biaya uji ulang mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membawa dua sampel identik lengkap dengan beberapa pilihan nilai resistor seri dan ferrite clamp ke sesi pra-kepatuhan memungkinkan perbaikan cepat di tempat bila satu pita frekuensi melewati batas. Latihan: Susun daftar perlengkapan wajib sebelum berangkat ke laboratorium EMC.</p>
  <h4>Batas Cakupan</h4><p>Rincian regulasi FCC Part 15, CE RED, atau DJID/Postel nasional merujuk pada dokumen otoritas terbaru.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek regulasi dan EMI pada papan embedded.</p>
  <h4>Kesalahan umum</h4><p>Datang ke laboratorium uji resmi dengan papan telanjang di luar kotak yang masih penuh kabel jumper modifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Dokumentasi Rilis, Manajemen Revisi, dan Arsip Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mengorganisasi berkas CAD, catatan perubahan, dan paket manufaktur agar desain papan dapat direplikasi bertahun-tahun ke depan.</p>
  <details>
  <summary><h3>A. Skema penomoran revisi perangkat keras dan integrasi Git</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah skema penomoran revisi perangkat keras dan integrasi git dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur penamaan versi PCB (Rev 1.0, Rev 1.1, Rev 2.0) secara konsisten dan melacak riwayat perubahan skematik maupun layout di Git.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan berkas teks CAD (KiCad .kicad_sch/.kicad_pcb) di Git; penandaan perubahan minor (BOM/silkscreen) vs mayor (layout/pinout); penggunaan Git tag untuk setiap pesanan pabrik. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas: sekali berkas Gerber dikirim ke pabrik dan dibayar, beri Git tag permanen (misal hw-v1.0-revA) dan jangan pernah menimpa isi folder rilis tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan PDF skematik hasil ekspor dan gambar tampilan atas/bawah papan di setiap tag rilis agar anggota tim tanpa perangkat lunak CAD tetap dapat membacanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pelanggan melaporkan masalah pada unit produksi 2025, tim cukup memeriksa label 'Rev 1.2' di PCB lalu membuka tag hw-v1.2 di Git untuk melihat skematik dan nilai resistor persis yang terpasang. Latihan: Tentukan kapan revisi berubah dari v1.1 ke v2.0.</p>
  <h4>Batas Cakupan</h4><p>Sistem PLM perusahaan besar untuk manajemen multi-departemen di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kesinambungan praktik version control dari Buku 65 Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menamai berkas dengan label tidak jelas seperti 'PCB_Final_v2_Fix_Benar_Terbaru.kicad_pcb'.</p>
  </details>
  <details>
  <summary><h3>B. Pengelolaan komponen alternatif (second-source) di BOM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengelolaan komponen alternatif (second-source) di bom dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi risiko terhentinya produksi akibat kelangkaan stok satu nomor komponen pabrikan tertentu.</p>
  <h4>Poin bahasan</h4><p>Pencatatan alternatif pin-to-pin compatible untuk IC regulator, dioda TVS, MOSFET, dan konektor; pemisahan komponen kritis tunggal dari komponen pasif generik. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk resistor/kapasitor standar, spesifikasikan parameter listrik, toleransi, rating tegangan, dan paket (misal '100 nF 25 V X7R 0603 ±10%') alih-alih mengunci satu merek tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi footprint dan karakteristik listrik kunci (seperti V_do LDO atau V_GS(th) MOSFET) sebelum mencantumkan alternatif sebagai second-source resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika IC LDO utama habis stok 16 minggu di distributor, daftar second-source yang sudah terverifikasi sebelumnya memungkinkan pabrik langsung melanjutkan produksi memakai alternatif pin-compatible tanpa mendesain ulang PCB. Latihan: Identifikasi 3 komponen pada BOM Anda yang membutuhkan alternatif second-source.</p>
  <h4>Batas Cakupan</h4><p>Strategi negosiasi harga distributor dan logistik bea cukai berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjang kelangsungan produksi massal dari Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan alternatif komponen secara asal hanya karena bentuk kemasannya sama tanpa memeriksa urutan pinout.</p>
  </details>
  <details>
  <summary><h3>C. Peta dokumentasi paket produksi lengkap (Fab Package)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta dokumentasi paket produksi lengkap (fab package) dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merakit satu arsip terstruktur berisi semua berkas yang diperlukan oleh pabrik PCB, perakitan SMT, dan teknisi pengujian.</p>
  <h4>Poin bahasan</h4><p>Folder terstruktur: 01_Gerber_Drill, 02_BOM_CPL, 03_Schematic_PDF, 04_Assembly_Drawing, 05_Test_Spec, dan README catatan pabrik (tebal papan, tembaga, warna mask, finis ENIG/HASL). (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Satu file arsip produksi harus mandiri (self-contained) sehingga pabrik baru pun dapat memproduksi papan identik tanpa banyak pertanyaan email bolak-balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan toleransi dimensi, syarat kualitas standar (misal IPC-A-600/610 Kelas 2), dan penandaan jelas bagi komponen DNP (Do Not Populate).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyertakan file PDF assembly drawing yang jelas menandai 2 resistor jumper DNP mencegah pabrik memasang keduanya secara keliru yang dapat memicu konflik pin boot. Latihan: Susun isi file README.txt instruksi pabrik untuk papan 4-lapis 1,6 mm ENIG.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar dirgantara/medis IPC Kelas 3 penuh.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan checklist ekspor dari Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Mengirim file ZIP berisi tumpukan 40 berkas mentah tanpa catatan ketebalan papan, finis permukaan, atau daftar DNP.</p>
  </details>
  <details>
  <summary><h3>D. Catatan kompatibilitas perangkat keras-perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah catatan kompatibilitas perangkat keras-perangkat lunak dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar firmware selalu mengetahui revisi PCB tempat ia berjalan sehingga tidak merusak papan versi lama saat diperbarui.</p>
  <h4>Poin bahasan</h4><p>Pembacaan pin strap hardware revision (2 atau 3 pin GPIO ditarik ke resistor pull-up/down sebagai kode biner versi PCB) atau pembacaan pembagi tegangan ADC. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan 2 pin ID revisi, sistem dapat mengenali 4 versi papan (00, 01, 10, 11) secara otomatis saat startup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu siapkan minimal 2 pad resistor ID revisi opsional pada PCB baru agar satu biner firmware yang sama dapat menyesuaikan pemetaan pin antar revisi papan secara aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Rev B polaritas LED indikator dan alamat I2C sensor berubah. Karena firmware membaca pin HW_REV_ID saat boot, satu berkas pembaruan firmware tetap berjalan mulus di papan Rev A maupun Rev B. Latihan: Rancang pembagi tegangan 1-pin ADC untuk membedakan 4 revisi papan.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme distribusi firmware jarak jauh (OTA) dibahas penuh pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh lapisan keras-lunak menuju Buku 67 dan Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Membuat pembaruan pinout di PCB Rev B tanpa memberi tahu tim firmware atau menyediakan penanda versi perangkat keras.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit akhir sebelum menekan tombol produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa audit akhir sebelum menekan tombol produksi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tinjauan final menyeluruh atas skematik, layout, daya, proteksi, dan berkas produksi.</p>
  <h4>Poin bahasan</h4><p>ERC/DRC = 0 error; tinjauan silang firmware pinout; verifikasi seluruh footprint 1:1 di cetakan kertas skala 100%; cek ketersediaan stok BOM; cek instruksi manufaktur. (White, 2024; IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Trik legendaris: cetak layer top copper skala 1:1 pada kertas biasa dan letakkan langsung komponen fisik termahal (IC, konektor, modul) di atasnya sebelum memesan PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan jeda satu malam setelah layout selesai lalu lakukan tinjauan ulang dengan mata segar bersama rekan tim guna menangkap kesalahan sepele yang sebelumnya terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencetak kertas skala 1:1 menangkap kesalahan pencocokan footprint soket kartu micro-SD yang seharusnya lebih lebar 1,5 mm, menghemat seluruh biaya cetak dan waktu pengiriman PCB. Latihan: Jalankan uji cetak 1:1 pada satu papan contoh Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persetujuan audit finansial proyek.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional sebelum studi kasus terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Langsung memesan 100 unit produksi sekaligus saat papan bahkan belum pernah melewati uji Rev A sebanyak 5 unit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Manajemen Termal Papan dan Pembuangan Panas Enclosure</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan perpindahan panas dasar di dalam kotak kendali tertutup agar komponen daya tetap berada jauh di bawah batas suhu kerja.</p>
  <details>
  <summary><h3>A. Anggaran daya panas total di dalam enclosure tertutup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah anggaran daya panas total di dalam enclosure tertutup dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total disipasi panas seluruh komponen papan untuk memprediksi kenaikan suhu udara di dalam kotak.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan rugi daya (LDO, buck converter, MOSFET, dioda, relay, CPU); konduksi dinding kotak; resistansi termal enclosure plastik vs logam. (Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu internal kasar: ΔT_enc ≈ P_total / (h × A_surface), dengan h ≈ 5 hingga 10 W/(m²·K) untuk konveksi alami udara diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P_total pada beban maksimum lalu tambahkan ΔT_enc ke suhu lingkungan tertinggi pabrik (misal 40 °C + 15 °C = 55 °C ambien internal) sebelum menghitung suhu junction IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kotak plastik tertutup seluas 0,04 m² dengan disipasi total 3 W mengalami kenaikan suhu sekitar ΔT ≈ 3 / (7 × 0,04) ≈ 11 °C di atas suhu ruangan. Latihan: Evaluasi ulang suhu internal jika total daya panas meningkat menjadi 8 W.</p>
  <h4>Batas Cakupan</h4><p>Simulasi dinamika fluida komputasional (CFD) penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan T_j regulator dari Bab 2B dan uji burn-in Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu ambien luar 25 °C sebagai suhu udara di dalam kotak tertutup kedap air.</p>
  </details>
  <details>
  <summary><h3>B. Penyebaran panas memakai bidang tembaga dan thermal via</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyebaran panas memakai bidang tembaga dan thermal via dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan lapisan tembaga PCB sendiri sebagai heatsink datar yang murah bagi MOSFET dan regulator SMD.</p>
  <h4>Poin bahasan</h4><p>Area tuangan tembaga 1 oz vs 2 oz; efektivitas berkurang setelah radius tertentu (spreading resistance); array thermal via ke plane bawah. (IPC-2221B, 2012; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman komponen sensitif suhu dihitung dengan mempertimbangkan spreading resistance antar-lapisan dan gradien suhu papan (rujuk Bab 2E untuk detail array thermal via di bawah IC regulator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan komponen pemanas di area yang tidak tertutup kabel pita atau bersebelahan dengan kapasitor elektrolit dan sensor suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaruh sensor suhu ruangan 5 mm di sebelah regulator buck menyebabkan bacaan meleset +6 °C; memindahkannya 35 mm menjauh dengan celah isolasi termal memulihkan akurasi. Latihan: Hitung pemisahan minimum sensor suhu dari MOSFET 1 W.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup heat pipe atau pendingin cair aktif.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan desain thermal pad pada Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor suhu ambient tepat di bawah IC regulator atau modul WiFi yang aktif memanas.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan material kotak: plastik ABS/PC vs aluminium ekstrusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan material kotak: plastik abs/pc vs aluminium ekstrusi dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kompromi antara kemampuan pembuangan panas, pelindungan EMI, bobot, dan transmisi sinyal radio.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal plastik (~0,2 W/m·K) vs aluminium (~200 W/m·K); efek perisai Faraday kotak logam terhadap antena WiFi/BLE internal; kebutuhan antena eksternal SMA/U.FL. (Espressif Systems, 2026; Ott, 2009)</p>
  <h4>Definisi &amp; notasi</h4><p>Bila produk memakai antena PCB internal, hindari kotak logam penuh tanpa jendela RF atau pindah ke konektor antena eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kotak aluminium atau heatsink ekstrusi bila disipasi panas kontinu papan melebihi 5 hingga 8 W pada ruang ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengendali motor 24 V/5 A ditempatkan pada sasis aluminium dengan thermal pad silikon menghubungkan area bawah MOSFET ke dinding logam agar panas langsung keluar. Latihan: Pilih material kotak terbaik untuk node sensor suhu WiFi outdoor.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketahanan UV/IP68 segel O-ring kotak berada pada disiplin teknik mesin mekanik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan keep-out antena dari Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Mengurung PCB pengendali daya tinggi di dalam kotak plastik kedap udara tanpa celah maupun penghantar panas ke luar.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan thermal gap pad dan pemetaan titik panas IR</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggunaan thermal gap pad dan pemetaan titik panas ir dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan antarmuka termal lembut (TIM) dan pencitraan inframerah untuk memverifikasi keefektifan jalur pembuangan panas.</p>
  <h4>Poin bahasan</h4><p>Thermal gap pad silikon non-konduktif listrik; efek celah udara sebagai isolator panas; kompensasi emisivitas saat mengukur logam mengilap memakai kamera IR. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Tempelkan sepotong lakban hitam matte (emisivitas ≈ 0,95) pada permukaan kaleng atau solder mengilap sebelum mengukur suhunya dengan termometer IR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi suhu permukaan terpanas papan setelah berjalan 1 jam kontinu di dalam kotak tertutup pada kondisi beban penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran kamera IR tanpa koreksi emisivitas membaca bodi regulator logam 42 °C padahal suhu aslinya 84 °C; menempelkan lakban hitam matte mengungkap suhu sebenarnya. Latihan: Daftar 3 titik papan paling penting untuk difoto kamera IR saat burn-in.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji kejut termal cairan.</p>
  <h4>Keterkaitan</h4><p>Mendukung protokol pengujian bring-up Rev A pada Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menembakkan termometer IR langsung ke permukaan tembaga mengilap lalu mempercayai pembacaan rendah yang meleset jauh.</p>
  </details>
  <details>
  <summary><h3>E. Derating beban puncak dan proteksi thermal shutdown otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah derating beban puncak dan proteksi thermal shutdown otomatis dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lapisan perlindungan perangkat lunak dan perangkat keras saat suhu lingkungan melebihi ekspektasi normal.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan sensor suhu internal MCU/board (NTC) untuk throttling arus motor; batas peringatan software (70 °C) vs hardware thermal shutdown IC regulator (150 °C). (Noviello, 2025; White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pasang histeresis suhu minimal ΔT_hys = 5 hingga 10 °C (misal mati di 80 °C, nyala lagi di 70 °C) agar aktuator tidak bergetar hidup-mati cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menunggu fitur thermal shutdown internal IC regulator menyelamatkan papan karena fitur itu bekerja pada suhu junction ekstrem (~150 °C) yang sudah memperpendek umur papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengendali pompa membaca termistor NTC di sebelah MOSFET setiap 1 detik; jika suhu melewati 75 °C, duty cycle diturunkan bertahap dan alarm dikirim ke HMI sebelum kerusakan terjadi. Latihan: Rancang state machine proteksi suhu 3 level (Normal, Derating, Fault).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan laju aliran kipas pendingin paksa CFM di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian aspek termal sebelum studi kasus akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mematikan alarm suhu tanpa histeresis sehingga relay berosilasi cepat saat suhu berada tepat di ambang batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: PCB Pengendali Mesin Berbasis MCU</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh proses desain dari spesifikasi daya 24 V industri, skematik proteksi, layout 4-lapis, hingga paket produksi dan rencana uji.</p>
  <details>
  <summary><h3>A. Spesifikasi sistem dan anggaran daya tiga rail</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah spesifikasi sistem dan anggaran daya tiga rail dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kebutuhan fungsional dan anggaran arus lengkap untuk PCB pengendali pompa/konveyor 24 VDC berbasis STM32.</p>
  <h4>Poin bahasan</h4><p>Input 24 VDC (±15%), beban 2 keluaran aktuator MOSFET, sensor 4-20 mA/I2C, port RS-485 terproteksi, SWD Tag-Connect, USB diagnostik. (Horowitz &amp; Hill, 2015; Noviello, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Rail 24 V (input maks 2,5 A) -> Buck 5 V (efisiensi 88%, beban 0,4 A) -> LDO 3,3 V digital (beban 0,25 A) + pi-filter V_DDA analog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung disipasi daya pada setiap regulator: P_d_LDO = (5 - 3,3) × 0,25 = 0,425 W (suhu aman di kotak 55 °C dengan pad tembaga dan thermal via); bandingkan bila langsung dari 24 V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengombinasikan buck sinkron 24 V ke 5 V dan LDO 5 V ke 3,3 V menjaga efisiensi keseluruhan tinggi sekaligus mempertahankan rail bersih bagi pembacaan sensor analog. Latihan: Hitung ulang anggaran panas bila arus 3,3 V naik menjadi 0,5 A.</p>
  <h4>Batas Cakupan</h4><p>Penggerak motor AC tiga fasa tetap berada pada ranah Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1, Bab 2, dan Bab 3 dalam satu arsitektur nyata.</p>
  <h4>Kesalahan umum</h4><p>Mendesain seluruh rail daya dari satu LDO besar berpendingin pasif.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur proteksi input dan port eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah arsitektur proteksi input dan port eksternal dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian pengaman lengkap di setiap terminal keluar masuk papan pengendali mesin.</p>
  <h4>Poin bahasan</h4><p>Input 24 V: PPTC 3 A + TVS SMBJ28A + P-MOSFET polaritas terbalik dengan zener 12 V; USB: USBLC6-2SC6; RS-485: array TVS + resistor terminasi 120 Ω opsional; limit switch: TVS + 1 kΩ + 100 nF. (Ott, 2009; Horowitz &amp; Hill, 2015)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tegangan aman: TVS 28 V memotong transien di bawah V_abs_max buck 40 V; gate MOSFET dijaga aman oleh zener 12 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan seluruh komponen proteksi dalam zona khusus 'pintu masuk' selebar 10 mm di samping barisan konektor terminal blok papan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat teknisi lapangan tanpa sengaja menukar kabel +24 V dan GND saat instalasi, P-MOSFET langsung memutus arus balik sehingga seluruh papan selamat tanpa sekering putus. Latihan: Periksa nilai V_RWM TVS yang sesuai untuk jalur RS-485 industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sirkuit isolasi galvanik penuh antar kanal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10 dan Bab 11 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jalur limit switch sepanjang 3 meter masuk langsung ke pin EXTI STM32 tanpa proteksi.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan stackup 4-lapis, partisi zona, dan lebar jalur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perancangan stackup 4-lapis, partisi zona, dan lebar jalur dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun denah penempatan komponen dan alokasi lapisan tembaga pada papan berukuran 90 × 65 mm.</p>
  <h4>Poin bahasan</h4><p>Stackup 4-lapis standar 1,6 mm (Top: sinyal+komponen, L2: GND utuh, L3: PWR terpartisi, Bot: sinyal sekunder + label); zona Kiri = Daya &amp; Aktuator, Tengah = MCU &amp; Clock, Kanan = Sensor Analog &amp; Komunikasi. (Ott, 2009; IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar jalur daya 24 V (2,5 A, ΔT=10 °C, 1 oz luar) ≈ 1,2 mm (diberikan 2,0 mm sebagai margin); 4 via paralel untuk perpindahan layer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit jalur balik L2 sebelum mengekspor Gerber: pastikan tidak ada satu pun celah panjang di bawah jalur SPI, USB, maupun kristal HSE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaruh konektor daya 24 V dan MOSFET aktuator bersebelahan di tepi kiri memastikan arus besar tidak pernah melintasi zona MCU dan ADC di tengah/kanan papan. Latihan: Tandai penempatan ideal 4 lubang baut M3 dan zona keep-out-nya.</p>
  <h4>Batas Cakupan</h4><p>Simulasi elektromagnetik berlisensi penuh tidak diwajibkan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1D, Bab 6, Bab 7, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan konektor input daya di kanan sementara driver beban berada di kiri sehingga arus besar memotong papan secara diagonal.</p>
  </details>
  <details>
  <summary><h3>D. Fitur DFx, test point, dan rencana bring-up Rev A</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah fitur dfx, test point, dan rencana bring-up rev a dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan titik uji lengkap, jumper isolasi daya, dan prosedur pengujian bertahap untuk 5 papan Rev A pertama.</p>
  <h4>Poin bahasan</h4><p>3 fiducial global; jumper 0 Ω pada rail 5 V dan 3,3 V; footprint Tag-Connect TC2030 SWD; 12 test point berlabel di sisi bawah; resistor 2-pin ID revisi HW_REV; silkscreen revisi v1.0. (White, 2024; IPC-2221B, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah uji berurutan: visual -> resistansi rail -> power up 100 mA (jumper lepas) -> cek 5 V/3,3 V &amp; ripple -> pasang jumper -> flash self-test -> uji beban 48 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan cetak kertas skala 1:1 untuk memverifikasi kesesuaian jarak lubang mounting dan ukuran terminal blok sebelum pesanan 5 papan Rev A dikirim ke pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkat jumper 0 Ω dan test point rail yang jelas, tim berhasil melakukan bring-up penuh 5 papan Rev A dalam satu sore tanpa satu pun kerusakan komponen. Latihan: Susun skrip daftar cek 8 poin untuk uji fungsional pabrik unit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengembangan fitur MQTT/OTA lanjutan untuk produk yang sama dibahas pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14, Bab 15, Bab 16, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memesan langsung ratusan papan pada putaran Rev A tanpa melewati validasi 5 unit pertama.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kesiapan produk dan jembatan ke Buku 67 &amp; 68</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah evaluasi kesiapan produk dan jembatan ke buku 67 &amp; 68 dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh bukti verifikasi desain perangkat keras yang menandai papan siap menjadi platform firmware produksi.</p>
  <h4>Poin bahasan</h4><p>Arsip Fab Package ter-tag Git (hw-v1.0); laporan hasil bring-up dan burn-in 48 jam; catatan revisi minor untuk Rev B; daftar second-source BOM; dokumen antarmuka pinout terverifikasi. (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan siap produksi: 0 error ERC/DRC, ripple ≤ 50 mVpp, suhu regulator ≤ 80 °C pada beban penuh 55 °C ambien, seluruh tes ESD/polaritas dasar lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Serahkan papan Rev A/B yang sudah tervalidasi ini kepada tim firmware untuk pengembangan konektivitas jaringan (Buku 67) dan pengujian otomatis CI/HIL (Buku 68).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Produk pengendali pompa mencapai keseimbangan penuh antara keandalan mekanis, kestabilan termal, efisiensi biaya, dan kemudahan servis lapangan setelah menyelesaikan seluruh gerbang Buku 66. Latihan: Identifikasi 2 pembaruan potensial untuk edisi Rev 2.0 masa depan.</p>
  <h4>Batas Cakupan</h4><p>Integrasi jaringan cloud dan rilis perangkat lunak otomatis berlanjut pada dua buku terakhir rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 66 dan menyambungkan perangkat keras matang ke Buku 67 serta Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengembangan perangkat keras selesai secara permanen tanpa menyimpan dokumen pemeliharaan untuk revisi berikutnya.</p>
  </details>
  <details>
  <summary><h3>F. Rangkuman pemetaan lintas-buku: Buku 64, 65, dan 66</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah rangkuman pemetaan lintas-buku: buku 64, 65, dan 66 dalam konteks PCB dan Catu Daya Embedded: Dari Prototipe ke Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana perangkat keras matang Buku 66 bekerja harmonis dengan RTOS (Buku 64) dan praktik uji prototipe (Buku 65).</p>
  <h4>Poin bahasan</h4><p>Sinergi ketiga buku: Buku 64 (determinisme waktu &amp; arsitektur software), Buku 65 (validasi cepat, probing, debug SWD), Buku 66 (catu daya andal, PCB rapi, proteksi industri). (White, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Produk embedded tangguh menuntut kesesuaian penuh antara arsitektur perangkat lunak, pengukuran lab, dan fisik PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan seluruh artefak desain (arsitektur task RTOS, baseline pengukuran osiloskop, dan Fab Package PCB) di dalam satu repositori dokumentasi produk terpadu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menghadapi reset langka di produk jadi, tim dapat memeriksa secara terurut: stabilitas rail &amp; proteksi (Buku 66) -> sinyal fisik &amp; SWD (Buku 65) -> stack HWM &amp; watchdog RTOS (Buku 64). Latihan: Buat peta ketergantungan dokumen untuk satu proyek sistem tertanam Anda.</p>
  <h4>Batas Cakupan</h4><p>Tahap konektivitas jaringan MQTT/WiFi/OTA dimulai pada Buku 67 dan CI/CD pengujian firmware pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menutup trilogi inti rekayasa perangkat keras-lunak pada rumpun Sistem Tertanam.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan tim perangkat lunak dan tim PCB sebagai dua silo terpisah yang baru berkomunikasi saat prototipe gagal menyala.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah telah diverifikasi keberadaannya dan dirujuk langsung pada subbab terkait.</p>
<ul>
  <li>Espressif Systems. (2026). <em>ESP32 Technical Reference Manual</em> (Version 5.9). Espressif Systems. https://documentation.espressif.com/esp32_technical_reference_manual_en.pdf</li>
  <li>Horowitz, P., &amp; Hill, W. (2015). <em>The Art of Electronics</em> (3rd ed.). Cambridge University Press. ISBN 978-0-521-80926-9.</li>
  <li>IPC-2152. (2009). <em>Standard for Determining Current Carrying Capacity in Printed Board Design</em>. Association Connecting Electronics Industries (IPC).</li>
  <li>IPC-2221B. (2012). <em>Generic Standard on Printed Board Design</em>. Association Connecting Electronics Industries (IPC).</li>
  <li>Noviello, C. (2025). <em>Mastering STM32</em> (2nd ed.). Leanpub. https://leanpub.com/mastering-stm32-2nd</li>
  <li>Ott, H. W. (2009). <em>Electromagnetic Compatibility Engineering</em>. John Wiley &amp; Sons. ISBN 978-0-470-50851-0.</li>
  <li>Raspberry Pi Ltd. (2026). <em>RP2040 Datasheet: A Microcontroller by Raspberry Pi</em>. Raspberry Pi Ltd. https://pip.raspberrypi.com/documents/RP-008371-DS-rp2040-datasheet.pdf</li>
  <li>White, E. (2024). <em>Making Embedded Systems: Design Patterns for Great Software</em> (2nd ed.). O'Reilly Media. ISBN 978-1-0981-5154-6.</li>
  <li>Yiu, J. (2013). <em>The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors</em> (3rd ed.). Newnes/Elsevier. ISBN 978-0-12-408082-9.</li>
</ul>
</details>
