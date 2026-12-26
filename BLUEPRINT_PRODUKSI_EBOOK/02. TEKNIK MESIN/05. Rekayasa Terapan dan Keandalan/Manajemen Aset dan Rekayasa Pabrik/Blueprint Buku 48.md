<h1>Integritas Pabrik Proses: Studi Kasus dari Insiden ke Keputusan</h1>

<h2>Daftar Bab Buku 48</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi integritas aset statis pabrik proses: insiden penipisan dinding pipa akibat korosi di bawah insulasi (<em>Corrosion Under Insulation</em>/CUI) → <em>Risk-Based Inspection</em> (RBI) → inspeksi → <em>Fitness-For-Service</em> (FFS) → keputusan perbaikan; kebocoran bejana tekan → investigasi → analisis akar masalah; penurunan unjuk kerja penukar kalor → analisis <em>fouling</em> → tindakan korektif; serta integrasi dokumen, data, dan keputusan manajemen integritas. <strong>TIDAK</strong> membahas analisis kegagalan mesin berputar (milik rumpun Analisis Kegagalan Mesin dan FMEA) dan tidak membahas perancangan termal penukar kalor dari awal (milik rumpun Konversi Energi dan Termofluida).</p>

<p><strong>Daftar Pustaka Primer:</strong></p>
<ul>
<li><strong>[S1]</strong> API. (2016). <em>API RP 580: Risk-Based Inspection</em> (3rd ed.). Washington, DC: American Petroleum Institute.</li>
<li><strong>[S2]</strong> API. (2019). <em>API RP 581: Risk-Based Inspection Methodology</em> (3rd ed.). Washington, DC: American Petroleum Institute.</li>
<li><strong>[S3]</strong> API &amp; ASME. (2021). <em>API 579-1/ASME FFS-1: Fitness-For-Service</em>. Washington, DC / New York: API / ASME.</li>
<li><strong>[S4]</strong> API. (2014). <em>API RP 583: Corrosion Under Insulation and Fireproofing</em>. Washington, DC: American Petroleum Institute.</li>
<li><strong>[S5]</strong> API. (2016/2022). <em>API 570: Piping Inspection Code</em> &amp; <em>API 510: Pressure Vessel Inspection Code</em>. Washington, DC: American Petroleum Institute.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Integritas Aset Statis dan Alur dari Insiden ke Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menempatkan studi kasus integritas pabrik proses dalam rantai kerja terpadu mulai dari deteksi gejala fisik hingga penetapan keputusan rekayasa yang dapat dipertanggungjawabkan.</p>

<details>
<summary><h3>A. Ruang Lingkup Aset Statis dan Peran Integritas Mekanis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menegaskan cakupan aset statis bertekanan seperti pipa proses, bejana tekan, dan penukar kalor dalam sistem manajemen integritas mekanis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan klasifikasi aset statis utama beserta fungsi penahanan fluida berbahaya agar program integritas terfokus pada risiko pelepasan tak terkendali [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kategori aset statis: sistem perpipaan (API 570), bejana tekan (API 510), penukar kalor <em>shell-and-tube</em>, dan tangki penyimpanan atmosferik.</li>
<li>Konsep <em>containment boundary</em> sebagai pertahanan pertama terhadap bahaya kebakaran, ledakan, dan paparan bahan beracun.</li>
<li>Perbedaan pendekatan perawatan aset statis berbasis degradasi dengan perawatan mesin berputar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio cakupan aset kritis</strong> dinyatakan sebagai <em>C</em><sub>kritis</sub> = (<em>N</em><sub>terpetakan</sub> / <em>N</em><sub>total statis</sub>) × 100%, mengukur persentase aset statis yang sudah memiliki berkas integritas mekanis lengkap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemetaan: (1) inventarisasi seluruh nomor tag pipa dan bejana dari P&amp;ID terbaru; (2) klasifikasikan menurut tekanan, suhu, dan sifat fluida; (3) identifikasi aset dengan riwayat degradasi aktif; dan (4) hitung <em>C</em><sub>kritis</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah unit distilasi memiliki 240 jalur pipa dan bejana statis. Sebanyak 216 aset sudah tercatat lengkap beserta spesifikasi material dan batas operasinya. Nilai <em>C</em><sub>kritis</sub> = (216 / 240) × 100% = 90,0%, menyisakan 24 aset yang harus segera dilengkapi datanya.</p>
<p><strong>Latihan:</strong> Pada unit ekstraksi dengan 180 aset statis, 153 aset telah memiliki berkas integritas lengkap. Hitung <em>C</em><sub>kritis</sub>. <strong>Kunci:</strong> <em>C</em><sub>kritis</sub> = (153 / 180) × 100% = 85,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada aset statis bertekanan pabrik proses. Tidak membahas poros, bantalan, atau pompa sentrifugal (cakupan Analisis Kegagalan Mesin).</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan penetapan batas studi kasus CUI (Bab 2–6), bejana tekan (Bab 7–10), dan penukar kalor (Bab 11–13).</p>
</details>

<details>
<summary><h3>B. Siklus Hidup Keputusan: Deteksi, Evaluasi, Mitigasi, dan Tinjauan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan empat simpul utama yang menghubungkan temuan lapangan dengan keputusan operasi atau perbaikan terencana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan alur keputusan tertutup dari indikasi anomali awal hingga verifikasi efektivitas mitigasi pada aset statis [S1] [S3].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap deteksi melalui inspeksi rutin, pemantauan parameter proses, atau laporan kebocoran dini.</li>
<li>Tahap evaluasi dengan skrining risiko (RBI) dan penilaian kelayakan operasi (FFS).</li>
<li>Tahap mitigasi: lanjut operasi dengan pemantauan, penyesuaian parameter (<em>derating</em>), perbaikan sementara, perbaikan permanen, atau penggantian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Waktu siklus keputusan</strong> dihitung sebagai <em>T</em><sub>siklus</sub> = <em>t</em><sub>keputusan</sub> − <em>t</em><sub>deteksi</sub> (dalam hari), mengukur kecepatan respons rekayasa sejak temuan kritis dilaporkan hingga rencana mitigasi disahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan kendali: (1) catat stempel waktu <em>t</em><sub>deteksi</sub> saat anomali terkonfirmasi; (2) distribusikan data ke tim inspeksi dan integritas; (3) terbitkan rekomendasi teknis pada <em>t</em><sub>keputusan</sub>; dan (4) bandingkan <em>T</em><sub>siklus</sub> dengan batas layanan internal (misalnya maksimal 14 hari untuk temuan prioritas tinggi).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Penurunan ketebalan lokal pipa uap terdeteksi pada hari ke-3 bulan Maret (<em>t</em><sub>deteksi</sub> = 3) dan rekomendasi perbaikan sementara disahkan pada hari ke-12 bulan Maret (<em>t</em><sub>keputusan</sub> = 12). Maka <em>T</em><sub>siklus</sub> = 12 − 3 = 9 hari, memenuhi batas layanan 14 hari.</p>
<p><strong>Latihan:</strong> Bila anomali bejana tekan terdeteksi tanggal 5 Mei dan keputusan teknis disahkan tanggal 23 Mei, hitung <em>T</em><sub>siklus</sub> dan nilai terhadap batas 14 hari. <strong>Kunci:</strong> <em>T</em><sub>siklus</sub> = 23 − 5 = 18 hari; melampaui batas 14 hari sebesar 4 hari.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kerangka waktu respons rekayasa tingkat sistem. Tidak membahas prosedur tanggap darurat pemadaman kebakaran atau evakuasi personel.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan seluruh tahapan studi kasus integritas dari Bab 2 hingga Bab 16.</p>
</details>

<details>
<summary><h3>C. Tiga Kasus Utama Buku: CUI Pipa, Kebocoran Bejana, dan Fouling Penukar Kalor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memetakan karakteristik teknis ketiga studi kasus utama yang dibedah secara tuntas sepanjang buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan mekanisme kerusakan dominan, konsekuensi kegagalan, serta metode evaluasi utama pada tiga kasus integritas pabrik proses [S2] [S4] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kasus 1: Korosi di bawah insulasi (CUI) pada perpipaan baja karbon suhu rentan 0–175 °C dengan risiko penipisan tak terlihat.</li>
<li>Kasus 2: Kebocoran lokal pada bejana tekan akibat retak korosi tegangan atau cacat las yang menuntut investigasi akar masalah.</li>
<li>Kasus 3: Penurunan laju perpindahan kalor penukar kalor akibat <em>fouling</em> yang memicu kenaikan tekanan diferensial dan pemborosan energi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Bobot keterkaitan dokumen</strong> diukur sebagai <em>D</em><sub>taut</sub> = (<em>N</em><sub>kasus terintegrasi</sub> / <em>N</em><sub>kasus total</sub>) × 100%, menunjukkan proporsi kasus insiden yang memiliki rantai bukti lengkap dari laporan awal hingga keputusan penutupan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemetaan kasus: (1) tetapkan mekanisme kerusakan dominan sesuai panduan API 571/583; (2) tentukan standar evaluasi yang sesuai (API 581 untuk risiko, API 579-1 untuk kelayakan fisik); (3) susun daftar artefak keputusan yang wajib terdokumentasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 12 insiden integritas historis di pabrik, 9 kasus memiliki paket dokumen utuh mulai dari foto lapangan, hasil NDT, hingga rekomendasi FFS. Rasio keterkaitan dokumen adalah <em>D</em><sub>taut</sub> = (9 / 12) × 100% = 75,0%.</p>
<p><strong>Latihan:</strong> Jika 14 dari 16 kasus historis telah dilengkapi rantai dokumen utuh, hitung <em>D</em><sub>taut</sub>. <strong>Kunci:</strong> <em>D</em><sub>taut</sub> = (14 / 16) × 100% = 87,5%.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan komparatif tingkat konseptual. Rincian perhitungan untuk tiap kasus diuraikan pada bab masing-masing.</p>
<h4>Keterkaitan</h4>
<p>Membuka pembahasan terperinci kasus CUI (Bab 2), bejana tekan (Bab 7), dan penukar kalor (Bab 11).</p>
</details>

<details>
<summary><h3>D. Hierarki Standar Industri dan Kepatuhan Kode Desain</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan posisi standar inspeksi pascakonstruksi terhadap kode perancangan awal seperti ASME BPVC dan ASME B31.3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelaraskan penggunaan API RP 580, API RP 581, API 579-1/ASME FFS-1, API RP 583, API 510, dan API 570 dalam pengambilan keputusan integritas [S1] [S2] [S3] [S4] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>API 510 dan API 570 sebagai kode inspeksi wajib/rujukan untuk bejana tekan dan sistem perpipaan aktif.</li>
<li>API RP 580 (kerangka prinsip) dan API RP 581 (metodologi kuantitatif) untuk penjadwalan inspeksi berbasis risiko.</li>
<li>API 579-1/ASME FFS-1 untuk menilai kelayakan operasi peralatan yang sudah mengalami cacat atau penipisan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio adopsi standar</strong> dihitung sebagai <em>A</em><sub>std</sub> = (<em>P</em><sub>selaras</sub> / <em>P</em><sub>berlaku</sub>) × 100%, mengukur seberapa banyak prosedur integritas internal pabrik yang sudah merujuk pada edisi standar aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi standar: (1) inventarisasi seluruh prosedur integritas aktif; (2) periksa edisi rujukan API/ASME yang dipakai; (3) tandai prosedur yang masih merujuk pada edisi lama; dan (4) hitung <em>A</em><sub>std</sub> untuk menyusun jadwal pemutakhiran tahunan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah kilang memelihara 20 prosedur integritas mekanis. Sebanyak 17 prosedur sudah selaras dengan edisi API terbaru, sedangkan 3 prosedur masih mengutip edisi lama API 579. Nilai <em>A</em><sub>std</sub> = (17 / 20) × 100% = 85,0%.</p>
<p><strong>Latihan:</strong> Setelah 2 prosedur diperbarui, berapa nilai <em>A</em><sub>std</sub> yang baru? <strong>Kunci:</strong> <em>A</em><sub>std</sub> = (19 / 20) × 100% = 95,0%.</p>
<h4>Batas Cakupan</h4>
<p>Memberikan peta keterkaitan antarstandar internasional. Tidak menggantikan teks resmi berhak cipta API/ASME maupun regulasi nasional setempat.</p>
<h4>Keterkaitan</h4>
<p>Memandu pemilihan standar rujukan pada seluruh analisis teknis di Bab 2–15.</p>
</details>

<details>
<summary><h3>E. Tata Kelola Bukti Lapangan dan Integritas Data Awal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menegaskan bahwa kualitas keputusan rekayasa sangat dibatasi oleh ketelitian pencatatan data inspeksi di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan aturan dasar verifikasi kualitas data lapangan (ketebalan dinding, foto kerusakan, kondisi insulasi) sebelum masuk ke perhitungan risiko atau FFS [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi sumber kesalahan umum: lokasi titik ukur (TML) bergeser, suhu permukaan tidak dikoreksi, atau foto tanpa skala pembanding.</li>
<li>Kewajiban mencantumkan ketidakpastian pengukuran alat ultrasonik (UT) pada rekaman inspeksi.</li>
<li>Pemisahan tegas antara data hasil ukur terverifikasi dan estimasi teknik sementara.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tingkat validitas rekaman TML</strong> dihitung sebagai <em>V</em><sub>tml</sub> = (<em>N</em><sub>valid</sub> / <em>N</em><sub>diukur</sub>) × 100%, dengan <em>N</em><sub>valid</sub> adalah jumlah titik ukur ketebalan yang lolos pemeriksaan konsistensi fisik dan kelengkapan metadata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji kewajaran data: (1) bandingkan ketebalan baru terhadap pengukuran sebelumnya; (2) tandai lonjakan tidak logis (misalnya ketebalan bertambah drastis tanpa penggantian pipa); (3) lakukan ukur ulang bila deviasi melebihi toleransi alat ±0,2 mm; dan (4) hitung <em>V</em><sub>tml</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 120 titik TML yang diukur pada jalur pipa kondensat, 114 titik lolos verifikasi konsistensi dan 6 titik ditandai anomali karena tidak memiliki koreksi suhu atau bergeser dari lokasi gambar isometrik. Maka <em>V</em><sub>tml</sub> = (114 / 120) × 100% = 95,0%.</p>
<p><strong>Latihan:</strong> Jika dari 80 titik TML, 72 titik lolos uji validitas, hitung nilai <em>V</em><sub>tml</sub>. <strong>Kunci:</strong> <em>V</em><sub>tml</sub> = (72 / 80) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada validasi data hasil inspeksi untuk keputusan integritas. Tidak membahas kalibrasi elektronik internal instrumen NDT.</p>
<h4>Keterkaitan</h4>
<p>Mendukung keakuratan perhitungan laju korosi CUI pada Bab 2 dan integrasi data CMMS pada Bab 14.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Studi Kasus 1 — Deteksi Awal Penipisan Dinding Pipa akibat CUI</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai rangkaian studi kasus terintegrasi pertama tentang insiden penipisan dinding pipa baja karbon yang tersembunyi di bawah insulasi termal (CUI).</p>

<details>
<summary><h3>A. Kronologi Insiden dan Identifikasi Zona Rentan CUI</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana air dapat masuk ke sistem insulasi yang rusak dan memicu korosi tak terlihat pada suhu operasi rentan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kondisi operasi, jenis material, dan geometri pipa yang paling rentan terhadap serangan <em>Corrosion Under Insulation</em> (CUI) sesuai API RP 583 [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rentang suhu kritis baja karbon untuk CUI terutama pada 0–175 °C, dengan laju paling agresif umumnya sekitar 50–120 °C [S4].</li>
<li>Titik rawan masuknya air: sambungan <em>cladding</em> rusak, nozel vertikal, penyangga pipa (<em>pipe support</em>), dan area siklus basah-kering.</li>
<li>Gejala luar yang sering menipu: jaket aluminium tampak rapi dari kejauhan meski insulasi di dalamnya jenuh air.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio panjang zona rentan CUI</strong> dinyatakan sebagai <em>Z</em><sub>cui</sub> = (<em>L</em><sub>rentan</sub> / <em>L</em><sub>total</sub>) × 100%, dengan <em>L</em><sub>rentan</sub> adalah panjang segmen pipa yang berada dalam rentang suhu rentan serta memiliki risiko penetrasi air tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah skrining: (1) petakan profil suhu operasi sepanjang jalur pipa; (2) tandai semua segmen berinsulasi pada suhu 0–175 °C; (3) periksa riwayat kebocoran dan kerusakan <em>jacketing</em>; dan (4) hitung <em>Z</em><sub>cui</sub> untuk memprioritaskan survei visual.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah jalur pipa umpan berinsulasi sepanjang 500 m memiliki 180 m segmen yang beroperasi pada suhu 85 °C di area terbuka dengan banyak sambungan penyangga. Nilai <em>Z</em><sub>cui</sub> = (180 / 500) × 100% = 36,0%. Zona 180 m inilah yang menjadi fokus inspeksi awal.</p>
<p><strong>Latihan:</strong> Pada jalur pipa utilitas sepanjang 400 m, terdapat 140 m segmen dalam rentang suhu rentan CUI. Hitung <em>Z</em><sub>cui</sub>. <strong>Kunci:</strong> <em>Z</em><sub>cui</sub> = (140 / 400) × 100% = 35,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pipa baja karbon dan baja paduan rendah. Tidak membahas retak korosi tegangan klorida (ECSCC) pada baja tahan karat secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi data masukan utama bagi pemodelan laju penipisan (Bab 2/B) dan skrining RBI (Bab 3).</p>
</details>

<details>
<summary><h3>B. Pengukuran Penipisan Dinding dan Laju Korosi CUI</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung laju korosi jangka pendek dan jangka panjang dari data ketebalan dinding pipa untuk memproyeksikan sisa umur pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan laju korosi aktual (<em>corrosion rate</em>) dan sisa umur pakai (<em>remaining life</em>) pipa yang mengalami penipisan akibat CUI berdasarkan API 570 [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan laju korosi jangka panjang (<em>LTCR</em>) terhadap laju korosi jangka pendek (<em>STCR</em>) untuk mendeteksi percepatan degradasi.</li>
<li>Penentuan ketebalan minimum yang dibutuhkan (<em>t</em><sub>min</sub>) sesuai tekanan desain dan tegangan izin material.</li>
<li>Penggunaan laju korosi konservatif (nilai maksimum antara <em>LTCR</em> dan <em>STCR</em>) dalam perhitungan jadwal inspeksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Laju korosi</strong> dinyatakan sebagai <em>CR</em> = (<em>t</em><sub>awal</sub> − <em>t</em><sub>aktual</sub>) / Δ<em>T</em> (mm/tahun). <strong>Sisa umur pakai</strong> dihitung sebagai <em>RL</em> = (<em>t</em><sub>aktual</sub> − <em>t</em><sub>min</sub>) / <em>CR</em> (tahun) [S5].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur API 570: (1) catat <em>t</em><sub>awal</sub>, <em>t</em><sub>aktual</sub>, dan selang waktu Δ<em>T</em> dalam tahun; (2) hitung <em>CR</em>; (3) tentukan <em>t</em><sub>min</sub> dari lembar kalkulasi desain; dan (4) hitung <em>RL</em> untuk menentukan apakah pipa masih aman hingga siklus inspeksi berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pipa baja karbon 6 inci memiliki ketebalan awal <em>t</em><sub>awal</sub> = 7,11 mm. Setelah 6 tahun operasi di bawah insulasi basah, pengukuran menunjukkan <em>t</em><sub>aktual</sub> = 5,31 mm. Dengan <em>t</em><sub>min</sub> = 3,50 mm, laju korosi adalah <em>CR</em> = (7,11 − 5,31) / 6 = 1,80 / 6 = 0,30 mm/tahun. Sisa umur pakai adalah <em>RL</em> = (5,31 − 3,50) / 0,30 = 1,81 / 0,30 ≈ 6,03 tahun.</p>
<p><strong>Latihan:</strong> Pipa lain memiliki <em>t</em><sub>awal</sub> = 8,20 mm, <em>t</em><sub>aktual</sub> = 6,60 mm setelah 4 tahun, dan <em>t</em><sub>min</sub> = 4,20 mm. Hitung <em>CR</em> dan <em>RL</em>. <strong>Kunci:</strong> <em>CR</em> = (8,20 − 6,60) / 4 = 0,40 mm/tahun; <em>RL</em> = (6,60 − 4,20) / 0,40 = 6,00 tahun.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk penipisan dinding seragam atau lokal yang terukur dengan baik. Untuk geometri cacat berlubang tajam (*pitting* berat), lanjutkan ke evaluasi FFS Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Nilai <em>CR</em> dan <em>RL</em> langsung digunakan pada perhitungan interval inspeksi API 570 (Bab 4) dan penilaian FFS Level 1 (Bab 5).</p>
</details>

<details>
<summary><h3>C. Evaluasi Kerusakan Insulasi dan Indeks Basah Lapangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan hasil inspeksi visual jaket pelindung (*jacketing*) menjadi indikator prioritas pengupasan insulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun skor kondisi insulasi secara konsisten untuk memutuskan segmen mana yang harus dikupas (*stripping*) terlebih dahulu [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Temuan visual khas: celah pada sambungan <em>cladding</em>, <em>sealant</em> retak, penyok mekanis, dan bercak karat keluar dari tepi insulasi.</li>
<li>Faktor lingkungan: paparan hujan, semprotan air pendingin (*cooling tower drift*), dan atmosfer pantai berkadar klorida tinggi.</li>
<li>Strategi pengupasan bertahap agar biaya perancah (*scaffolding*) dan re-insulasi tetap efisien.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kerusakan jaket insulasi</strong> dinyatakan sebagai <em>D</em><sub>ins</sub> = (<em>N</em><sub>titik rusak</sub> / <em>N</em><sub>titik survei</sub>) × 100%, dengan <em>N</em><sub>titik rusak</sub> adalah jumlah segmen yang menunjukkan cacat fisik pelindung air atau tanda korosi eksternal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan evaluasi: (1) bagi jalur pipa menjadi segmen survei seragam (misalnya per 5 m); (2) nilai setiap segmen dengan daftar periksa visual; (3) hitung <em>D</em><sub>ins</sub>; dan (4) jadwalkan pengupasan insulasi penuh pada segmen dengan <em>D</em><sub>ins</sub> melampaui ambang risiko 25,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Survei visual dilakukan pada 40 segmen pipa proses sepanjang 200 m. Ditemukan 14 segmen mengalami cacat <em>sealant</em>, penyok <em>cladding</em>, atau rembesan air. Nilai <em>D</em><sub>ins</sub> = (14 / 40) × 100% = 35,0%, sehingga tim memprioritaskan pengupasan insulasi terarah pada 14 segmen tersebut.</p>
<p><strong>Latihan:</strong> Jika pada jalur lain disurvei 50 segmen dan ditemukan 9 segmen rusak, hitung <em>D</em><sub>ins</sub>. <strong>Kunci:</strong> <em>D</em><sub>ins</sub> = (9 / 50) × 100% = 18,0%; di bawah ambang 25,0% sehingga cukup dilakukan perbaikan <em>jacketing</em> lokal dan pemantauan.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup penilaian visual insulasi termal konvensional (kalsium silikat, <em>mineral wool</em>). Tidak membahas spesifikasi kinerja termal material insulasi kriogenik.</p>
<h4>Keterkaitan</h4>
<p>Menentukan area pengambilan sampel NDT pada Bab 4 dan melengkapi faktor probabilitas CUI pada Bab 3.</p>
</details>

<details>
<summary><h3>D. Pemilihan Titik Pengupasan Insulasi (Window Cutting)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu tim inspeksi menyeimbangkan cakupan pemeriksaan CUI dengan keterbatasan biaya pengupasan dan perancah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kebutuhan minimum jendela inspeksi (*inspection window*) pada pipa berinsulasi untuk memperoleh keyakinan deteksi CUI yang memadai [S4] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip bias risiko: jendela bukaan ditempatkan pada titik terendah aliran air, siku bawah (<em>elbow</em>), dan sekitar penyangga pipa.</li>
<li>Kombinasi pengupasan jendela fisik dengan metode skrining non-destruktif tanpa melepas insulasi seperti <em>pulsed eddy current</em> (PEC).</li>
<li>Kewajiban segera menutup kembali jendela inspeksi dengan pelindung kedap air agar tidak mempercepat korosi baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio bukaan inspeksi</strong> dinyatakan sebagai <em>W</em><sub>ins</sub> = (<em>N</em><sub>dibuka</sub> / <em>N</em><sub>target risiko</sub>) × 100%, mengukur proporsi titik berisiko tinggi yang berhasil diverifikasi secara visual langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pelaksanaan: (1) daftarkan seluruh titik rawan akumulasi air pada gambar isometrik; (2) tetapkan target jumlah bukaan <em>N</em><sub>target risiko</sub> berdasarkan tingkat risiko RBI; (3) laksanakan pengupasan dan pembersihan kerak karat sebelum pengukuran UT; dan (4) verifikasi <em>W</em><sub>ins</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada sirkuit pipa berisiko tinggi terdapat 24 titik penyangga dan tikungan bawah yang dipilih sebagai target verifikasi. Selama kampanye inspeksi rutin, tim membuka 18 titik. Rasio bukaan adalah <em>W</em><sub>ins</sub> = (18 / 24) × 100% = 75,0%, sehingga 6 titik tersisa dijadwalkan ulang pada jendela pemeliharaan terdekat.</p>
<p><strong>Latihan:</strong> Apabila dari 30 titik rawan, 27 titik berhasil dibuka dan diperiksa langsung, hitung <em>W</em><sub>ins</sub>. <strong>Kunci:</strong> <em>W</em><sub>ins</sub> = (27 / 30) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Membahas strategi perencanaan titik bukaan CUI. Tidak membahas prosedur instalasi perancah atau standar pekerjaan panas (*hot work*).</p>
<h4>Keterkaitan</h4>
<p>Hasil temuan pada jendela inspeksi menjadi masukan bagi perhitungan RBI (Bab 3) dan verifikasi NDT lanjutan (Bab 4).</p>
</details>

<details>
<summary><h3>E. Estimasi Kerugian Logam Maksimum dan Keputusan Skrining Awal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan ambang cepat apakah temuan penipisan dinding CUI memerlukan penghentian segera atau dapat dilanjutkan ke analisis FFS terencana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase kehilangan ketebalan dinding lokal untuk menentukan tindakan segera versus evaluasi rekayasa lanjutan [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan ketebalan aktual minimum (<em>t</em><sub>min,ukur</sub>) terhadap ketebalan nominal awal (<em>t</em><sub>nom</sub>) dan ketebalan minimum kode (<em>t</em><sub>min</sub>).</li>
<li>Tindakan stabilisasi sementara saat <em>t</em><sub>min,ukur</sub> mendekati <em>t</em><sub>min</sub> (misalnya pembatasan tekanan operasi atau pemasangan <em>clamp</em> sementara).</li>
<li>Syarat teknis eskalasi kasus menuju evaluasi <em>Fitness-For-Service</em> (FFS) API 579-1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase kehilangan ketebalan dinding</strong> dinyatakan sebagai <em>L</em><sub>dinding</sub> = ((<em>t</em><sub>nom</sub> − <em>t</em><sub>min,ukur</sub>) / <em>t</em><sub>nom</sub>) × 100%. <strong>Margin terhadap batas kode</strong> adalah Δ<em>t</em> = <em>t</em><sub>min,ukur</sub> − <em>t</em><sub>min</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skrining cepat: (1) identifikasi titik paling tipis <em>t</em><sub>min,ukur</sub>; (2) hitung <em>L</em><sub>dinding</sub> dan Δ<em>t</em>; (3) jika Δ<em>t</em> &lt; 0, segera laporkan ke manajemen operasi untuk mitigasi darurat atau analisis FFS; jika Δ<em>t</em> ≥ 0 namun tipis (&lt; 1,0 mm), jadwalkan pemantauan rapat dan studi FFS.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pipa nominal <em>t</em><sub>nom</sub> = 8,00 mm memiliki <em>t</em><sub>min</sub> = 3,80 mm. Hasil ukur lokal menunjukkan titik tertipis <em>t</em><sub>min,ukur</sub> = 4,40 mm. Kehilangan ketebalan adalah <em>L</em><sub>dinding</sub> = ((8,00 − 4,40) / 8,00) × 100% = 45,0%, dengan margin Δ<em>t</em> = 4,40 − 3,80 = 0,60 mm. Karena Δ<em>t</em> tipis, kasus dieskalasikan ke evaluasi FFS API 579-1.</p>
<p><strong>Latihan:</strong> Jika <em>t</em><sub>nom</sub> = 10,00 mm, <em>t</em><sub>min</sub> = 4,50 mm, dan <em>t</em><sub>min,ukur</sub> = 5,50 mm, hitung <em>L</em><sub>dinding</sub> dan Δ<em>t</em>. <strong>Kunci:</strong> <em>L</em><sub>dinding</sub> = ((10,00 − 5,50) / 10,00) × 100% = 45,0%; margin Δ<em>t</em> = 5,50 − 4,50 = 1,00 mm.</p>
<h4>Batas Cakupan</h4>
<p>Skrining cepat berbasis ketebalan dinding. Keputusan akhir tetap memerlukan perhitungan FFS sesuai Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pintu masuk langsung ke analisis risiko RBI (Bab 3) dan penilaian kelayakan operasi FFS (Bab 5).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Studi Kasus 1 — Pemodelan Risk-Based Inspection (RBI) pada Pipa CUI</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan prinsip API RP 580 dan metodologi API RP 581 untuk mengonversi temuan awal CUI menjadi peringkat risiko dan prioritas inspeksi yang objektif.</p>

<details>
<summary><h3>A. Penentuan Probabilitas Kegagalan (PoF) Berbasis Faktor Kerusakan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana tingkat keparahan CUI dan efektivitas inspeksi historis memengaruhi nilai faktor kerusakan (<em>damage factor</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung estimasi <em>Probability of Failure</em> (PoF) sirkuit pipa berinsulasi sebagai hasil kali frekuensi kegagalan generik dengan faktor kerusakan dan faktor sistem manajemen [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsep <em>Generic Failure Frequency</em> (GFF) per jenis komponen pipa dalam API RP 581 [S2].</li>
<li>Pengaruh faktor kerusakan CUI (<em>D</em><sub>f</sub>) yang meningkat seiring umur operasi dan kondisi insulasi basah.</li>
<li>Peran faktor sistem manajemen (<em>F</em><sub>MS</sub>) dalam mencerminkan kedisiplinan program integritas pabrik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Probabilitas kegagalan</strong> pada API RP 581 dinyatakan sebagai <em>PoF</em> = <em>GFF</em> × <em>D</em><sub>f</sub> × <em>F</em><sub>MS</sub> (kejadian/tahun), dengan <em>GFF</em> adalah frekuensi kegagalan generik, <em>D</em><sub>f</sub> faktor kerusakan total, dan <em>F</em><sub>MS</sub> faktor sistem manajemen [S2].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur perhitungan: (1) ambil <em>GFF</em> untuk diameter pipa terkait; (2) tentukan <em>D</em><sub>f</sub> berdasarkan laju korosi, umur, dan efektivitas inspeksi terakhir; (3) terapkan <em>F</em><sub>MS</sub> pabrik; dan (4) kalikan ketiganya untuk memperoleh <em>PoF</em> tahunan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah jalur pipa 6 inci memiliki <em>GFF</em> = 3,0 × 10<sup>−5</sup> kejadian/tahun, faktor kerusakan CUI <em>D</em><sub>f</sub> = 25, dan faktor sistem manajemen <em>F</em><sub>MS</sub> = 0,80. Nilai <em>PoF</em> = 3,0 × 10<sup>−5</sup> × 25 × 0,80 = 6,0 × 10<sup>−4</sup> kejadian/tahun.</p>
<p><strong>Latihan:</strong> Jika inspeksi baru menurunkan <em>D</em><sub>f</sub> dari 25 menjadi 10 sementara <em>GFF</em> dan <em>F</em><sub>MS</sub> tetap, hitung <em>PoF</em> yang baru. <strong>Kunci:</strong> <em>PoF</em> = 3,0 × 10<sup>−5</sup> × 10 × 0,80 = 2,4 × 10<sup>−4</sup> kejadian/tahun (turun 60,0%).</p>
<h4>Batas Cakupan</h4>
<p>Model disederhanakan untuk tujuan edukasi alur RBI. Nilai <em>GFF</em> dan tabel <em>D</em><sub>f</sub> resmi harus merujuk langsung pada API RP 581 [S2].</p>
<h4>Keterkaitan</h4>
<p>Menggunakan masukan laju korosi dari Bab 2/B dan digabungkan dengan nilai <em>CoF</em> pada Bab 3/B.</p>
</details>

<details>
<summary><h3>B. Penentuan Konsekuensi Kegagalan (CoF) Area dan Finansial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan komponen konsekuensi keselamatan, lingkungan, dan biaya produksi ketika terjadi pelepasan fluida dari pipa yang bocor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung estimasi konsekuensi finansial total akibat potensi kebocoran pipa proses untuk melengkapi evaluasi risiko kuantitatif RBI [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsekuensi keselamatan dan penyalaan (*flammable/toxic area*) dipengaruhi fase fluida, tekanan, dan inventori.</li>
<li>Komponen konsekuensi finansial: biaya perbaikan aset, biaya penghentian produksi, biaya respons lingkungan, dan potensi cedera.</li>
<li>Perbedaan nilai <em>CoF</em> antara jalur pipa air pendingin dan jalur hidrokarbon bertekanan tinggi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Konsekuensi finansial total</strong> dinyatakan sebagai <em>CoF</em><sub>$</sub> = <em>C</em><sub>aset</sub> + <em>C</em><sub>produksi</sub> + <em>C</em><sub>lingkungan</sub> (Rp/kejadian), menjumlahkan estimasi kerugian langsung dan tidak langsung dari satu skenario pelepasan fluida.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah estimasi: (1) tetapkan skenario ukuran lubang representatif; (2) hitung biaya perbaikan pipa <em>C</em><sub>aset</sub>; (3) hitung kehilangan produksi selama durasi henti <em>C</em><sub>produksi</sub>; (4) tambahkan estimasi pemulihan lingkungan <em>C</em><sub>lingkungan</sub>; dan (5) jumlahkan menjadi <em>CoF</em><sub>$</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Skenario kebocoran pipa hidrokarbon memiliki estimasi <em>C</em><sub>aset</sub> = Rp250.000.000, kehilangan produksi <em>C</em><sub>produksi</sub> = Rp1.200.000.000 (3 hari henti), dan biaya pemulihan lingkungan <em>C</em><sub>lingkungan</sub> = Rp350.000.000. Maka <em>CoF</em><sub>$</sub> = Rp1.800.000.000 per kejadian.</p>
<p><strong>Latihan:</strong> Apabila durasi henti dapat dipangkas sehingga <em>C</em><sub>produksi</sub> turun menjadi Rp800.000.000 (biaya lain tetap), hitung <em>CoF</em><sub>$</sub> terbaru. <strong>Kunci:</strong> <em>CoF</em><sub>$</sub> = Rp250.000.000 + Rp800.000.000 + Rp350.000.000 = Rp1.400.000.000 per kejadian.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi konsekuensi finansial disederhanakan tanpa pemodelan dispersi gas CFD. Perhitungan kuantitatif penuh merujuk pada API RP 581 [S2].</p>
<h4>Keterkaitan</h4>
<p>Digabungkan dengan <em>PoF</em> (Bab 3/A) untuk membentuk nilai risiko tahunan pada Bab 3/C.</p>
</details>

<details>
<summary><h3>C. Nilai Risiko Tahunan dan Perbandingan terhadap Ambang Toleransi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyatukan <em>PoF</em> dan <em>CoF</em> ke dalam metrik risiko tahunan agar manajemen dapat memprioritaskan sumber daya inspeksi secara adil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung risiko finansial tahunan (<em>expected annual risk</em>) dan menentukan apakah suatu jalur pipa berada di atas ambang toleransi perusahaan [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Interpretasi risiko finansial sebagai ekspektasi kerugian per tahun (Rp/tahun).</li>
<li>Pemisahan jalur pipa di atas ambang batas (wajib diinspeksi/dimitigasi) versus di bawah ambang (cukup pemantauan rutin).</li>
<li>Pengaruh penurunan <em>PoF</em> oleh inspeksi terhadap pergeseran posisi pada kurva risiko.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Risiko finansial tahunan</strong> dinyatakan sebagai <em>Risk</em><sub>$</sub> = <em>PoF</em> × <em>CoF</em><sub>$</sub> (Rp/tahun). <strong>Rasio penurunan risiko</strong> adalah Δ<em>Risk</em>% = ((<em>Risk</em><sub>awal</sub> − <em>Risk</em><sub>akhir</sub>) / <em>Risk</em><sub>awal</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur evaluasi: (1) kalikan <em>PoF</em> dengan <em>CoF</em><sub>$</sub>; (2) bandingkan dengan target risiko tahunan (misalnya Rp500.000/tahun per sirkuit); (3) bila melampaui target, tetapkan rencana inspeksi atau perbaikan; dan (4) hitung ulang <em>Risk</em><sub>$</sub> pascamitigasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dengan <em>PoF</em> = 6,0 × 10<sup>−4</sup> kejadian/tahun dan <em>CoF</em><sub>$</sub> = Rp1.800.000.000/kejadian, maka <em>Risk</em><sub>$</sub> = 6,0 × 10<sup>−4</sup> × Rp1.800.000.000 = Rp1.080.000/tahun. Karena melebihi ambang Rp500.000/tahun, pipa masuk prioritas tinggi.</p>
<p><strong>Latihan:</strong> Jika inspeksi menurunkan <em>PoF</em> menjadi 2,4 × 10<sup>−4</sup> kejadian/tahun (dengan <em>CoF</em><sub>$</sub> tetap Rp1.800.000.000), hitung <em>Risk</em><sub>$</sub> baru dan Δ<em>Risk</em>%. <strong>Kunci:</strong> <em>Risk</em><sub>$</sub> = Rp432.000/tahun (di bawah ambang Rp500.000/tahun); Δ<em>Risk</em>% = ((1.080.000 − 432.000) / 1.080.000) × 100% = 60,0%.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan nilai risiko finansial sederhana. Pada fasilitas berisiko toksik tinggi, ambang risiko keselamatan wajib selalu didahulukan.</p>
<h4>Keterkaitan</h4>
<p>Menentukan penjadwalan strategi inspeksi pada Bab 3/D dan pemilihan metode NDT di Bab 4.</p>
</details>

<details>
<summary><h3>D. Efektivitas Inspeksi (Confidence Category) dalam Menurunkan Ketidakpastian</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa tidak semua metode inspeksi memiliki kemampuan deteksi CUI yang sama kuat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai hubungan antara kategori efektivitas inspeksi API RP 581 (A sampai E) dan tingkat penurunan ketidakpastian laju korosi CUI [S2] [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inspeksi kategori A (sangat efektif): pengupasan insulasi penuh dengan pengukuran UT/scan menyeluruh.</li>
<li>Inspeksi kategori C (cukup efektif): kombinasi jendela bukaan terarah dengan skrining <em>pulsed eddy current</em> (PEC).</li>
<li>Inspeksi kategori E (tidak efektif/tanpa inspeksi): tidak memberikan pembaruan keyakinan terhadap kondisi pipa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Biaya per pengurangan risiko</strong> dinyatakan sebagai <em>CBR</em> = <em>C</em><sub>inspeksi</sub> / (<em>Risk</em><sub>awal</sub> − <em>Risk</em><sub>akhir</sub>) (Rp biaya per Rp penurunan risiko tahunan), untuk membandingkan efisiensi dua metode inspeksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah seleksi: (1) tentukan dua opsi metode inspeksi (misalnya Kategori C vs Kategori A); (2) estimasi biaya <em>C</em><sub>inspeksi</sub> dan penurunan risiko tahunan masing-masing; (3) hitung <em>CBR</em>; dan (4) pilih metode yang memenuhi target risiko dengan efisiensi biaya terbaik.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Opsi 1 (Kategori C) berbiaya Rp15.000.000 dan menurunkan risiko sebesar Rp300.000/tahun, sehingga <em>CBR</em><sub>1</sub> = 50. Opsi 2 (Kategori A) berbiaya Rp40.000.000 dan menurunkan risiko sebesar Rp648.000/tahun, sehingga <em>CBR</em><sub>2</sub> = 61,7. Bila ambang risiko menuntut penurunan minimal Rp580.000/tahun, maka Opsi 2 tetap wajib dipilih meski <em>CBR</em> sedikit lebih tinggi.</p>
<p><strong>Latihan:</strong> Sebuah metode inspeksi berbiaya Rp24.000.000 berhasil menurunkan risiko tahunan dari Rp900.000 menjadi Rp300.000. Hitung <em>CBR</em>-nya. <strong>Kunci:</strong> <em>CBR</em> = 24.000.000 / (900.000 − 300.000) = 24.000.000 / 600.000 = 40.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada logika perbandingan efektivitas inspeksi RBI. Detail teknis pengoperasian alat PEC dibahas pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar penyusunan rencana kerja inspeksi pada Bab 3/E dan pelaksanaan NDT di Bab 4.</p>
</details>

<details>
<summary><h3>E. Penentuan Tanggal Batas Inspeksi (RBI Due Date)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah target batas risiko menjadi tanggal jatuh tempo inspeksi yang konkret di sistem perencanaan pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan waktu maksimum operasi aman hingga batas risiko tercapai serta menyelaraskannya dengan jadwal <em>turnaround</em> (TAR) pabrik [S1] [S2] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan antara tanggal batas RBI (<em>risk-based due date</em>) dan batas waktu maksimal berbasis sisa umur pakai API 570 (<em>half-life</em>).</li>
<li>Pemilihan tanggal yang paling awal (konservatif) antara batas risiko dan batas aturan kode.</li>
<li>Penyelarasan inspeksi dengan jendela penghentian pabrik (<em>turnaround</em>) agar tidak memerlukan penghentian darurat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Interval inspeksi konservatif</strong> dinyatakan sebagai <em>I</em><sub>pilih</sub> = min(<em>I</em><sub>RBI</sub>, 0,5 × <em>RL</em>, <em>I</em><sub>maks,kode</sub>) dalam tahun [S5].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penetapan jadwal: (1) hitung <em>I</em><sub>RBI</sub> (tahun hingga risiko mencapai target); (2) hitung 0,5 × <em>RL</em> dari data laju korosi; (3) periksa batas maksimum kelas pipa API 570 <em>I</em><sub>maks,kode</sub>; dan (4) pilih nilai terkecil sebagai jadwal inspeksi resmi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk jalur pipa kelas 1 API 570 (<em>I</em><sub>maks,kode</sub> = 5,0 tahun), hasil RBI menunjukkan <em>I</em><sub>RBI</sub> = 4,2 tahun dan sisa umur pakai <em>RL</em> = 6,0 tahun (0,5 × <em>RL</em> = 3,0 tahun). Maka <em>I</em><sub>pilih</sub> = min(4,2; 3,0; 5,0) = 3,0 tahun.</p>
<p><strong>Latihan:</strong> Bila jalur pipa kelas 2 (<em>I</em><sub>maks,kode</sub> = 10,0 tahun) memiliki <em>I</em><sub>RBI</sub> = 4,5 tahun dan <em>RL</em> = 11,0 tahun, hitung <em>I</em><sub>pilih</sub>. <strong>Kunci:</strong> 0,5 × <em>RL</em> = 5,5 tahun; maka <em>I</em><sub>pilih</sub> = min(4,5; 5,5; 10,0) = 4,5 tahun.</p>
<h4>Batas Cakupan</h4>
<p>Menggabungkan aturan interval API 570 dan prinsip RBI. Tidak membahas perubahan kelas fluida yang memerlukan persetujuan manajemen perubahan (MOC).</p>
<h4>Keterkaitan</h4>
<p>Terhubung langsung dengan Bab 2/B (sisa umur pakai) dan membuka tahap inspeksi lapangan pada Bab 4.</p>
</details>

<details>
<summary><h3>F. Validasi Ulang Model RBI setelah Temuan Lapangan</h3></summary>
<p><strong>Catatan:</strong> Subbab tambahan ini menegaskan bahwa model RBI adalah dokumen hidup yang wajib dikalibrasi ulang setiap kali data inspeksi baru masuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rasio pembaruan model RBI (<em>evergreening</em>) agar peringkat risiko selalu mencerminkan kondisi fisik pipa terkini [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemicu evaluasi ulang: laju korosi aktual melebihi asumsi, kebocoran tak terduga, atau perubahan suhu operasi.</li>
<li>Pembandingan prediksi laju degradasi pra-inspeksi versus aktual pasca-inspeksi.</li>
<li>Pencegahan "RBI usang" yang membuat alokasi anggaran inspeksi meleset.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio akurasi laju korosi</strong> dinyatakan sebagai <em>R</em><sub>akal</sub> = (<em>CR</em><sub>aktual</sub> / <em>CR</em><sub>prediksi</sub>), di mana nilai &gt; 1,25 menandakan prediksi terlalu optimistis dan memicu pembaruan model RBI segera.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah kalibrasi ulang: (1) bandingkan <em>CR</em><sub>aktual</sub> terhadap <em>CR</em><sub>prediksi</sub>; (2) hitung <em>R</em><sub>akal</sub>; (3) jika <em>R</em><sub>akal</sub> &gt; 1,25, perbarui <em>D</em><sub>f</sub> dan <em>PoF</em> di perangkat lunak RBI; dan (4) terbitkan ulang daftar prioritas inspeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Model RBI memprediksi laju CUI sebesar 0,20 mm/tahun, namun hasil inspeksi terbaru mengungkap <em>CR</em><sub>aktual</sub> = 0,32 mm/tahun. Rasio <em>R</em><sub>akal</sub> = 0,32 / 0,20 = 1,60. Karena melampaui 1,25, model RBI segera dikalibrasi ulang.</p>
<p><strong>Latihan:</strong> Jika <em>CR</em><sub>prediksi</sub> = 0,25 mm/tahun dan <em>CR</em><sub>aktual</sub> = 0,30 mm/tahun, hitung <em>R</em><sub>akal</sub> dan tentukan apakah memicu pembaruan segera. <strong>Kunci:</strong> <em>R</em><sub>akal</sub> = 0,30 / 0,25 = 1,20; belum melampaui ambang 1,25 (cukup dicatat pada tinjauan berkala).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kalibrasi ulang parameter korosi model RBI. Tidak membahas migrasi basis data antarperangkat lunak RBI.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian pemodelan RBI Bab 3 dan mempersiapkan pelaksanaan verifikasi NDT lapangan pada Bab 4.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Studi Kasus 1 — Pelaksanaan Inspeksi NDT dan Pemetaan Cacat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemilihan teknik pengujian tak merusak (NDT) untuk mengonfirmasi luas dan kedalaman penipisan dinding akibat CUI sebelum masuk ke perhitungan kelayakan operasi.</p>

<details>
<summary><h3>A. Skrining Tanpa Lepas Insulasi dengan Pulsed Eddy Current (PEC)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas peran metode skrining cepat PEC untuk mendeteksi area tipis di bawah jaket insulasi tanpa mengupas seluruh jalur pipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai cakupan pemindaian dan efisiensi waktu metode <em>Pulsed Eddy Current</em> (PEC) sebagai tahap skrining awal CUI [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip kerja PEC: mengukur rata-rata ketebalan dinding logam pada area jejak sensor (<em>footprint</em>) menembus insulasi non-logam.</li>
<li>Keterbatasan utama: tidak mampu mengukur lubang jarum (<em>pitting</em>) sempit secara tepat sehingga tetap perlu konfirmasi UT lokal.</li>
<li>Kesesuaian untuk memetakan zona korosi luas pada pipa berdiameter sedang hingga besar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase temuan terindikasi</strong> dinyatakan sebagai <em>T</em><sub>pec</sub> = (<em>N</em><sub>indikasi tipis</sub> / <em>N</em><sub>titik pindai</sub>) × 100%, mengukur seberapa banyak titik skrining PEC yang turun di bawah ambang peringatan dan wajib diverifikasi langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan skrining PEC: (1) lakukan pemindaian kisi sepanjang segmen pipa berisiko; (2) tandai seluruh area dengan pembacaan di bawah ambang batas (misalnya 70% ketebalan nominal); (3) hitung <em>T</em><sub>pec</sub>; dan (4) rencanakan pengupasan insulasi terbatas pada titik terindikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Tim NDT memindai 150 titik pada pipa berinsulasi dengan PEC. Sebanyak 18 titik menunjukkan indikasi penipisan di bawah 70% ketebalan nominal. Maka <em>T</em><sub>pec</sub> = (18 / 150) × 100% = 12,0%. Hanya 18 titik inilah yang dikupas untuk verifikasi UT.</p>
<p><strong>Latihan:</strong> Dari 200 titik pindai PEC, ditemukan 14 titik terindikasi tipis. Hitung <em>T</em><sub>pec</sub>. <strong>Kunci:</strong> <em>T</em><sub>pec</sub> = (14 / 200) × 100% = 7,0%.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada strategi skrining CUI dengan PEC. Tidak membahas kalibrasi elektronik instrumen PEC.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan prioritas RBI (Bab 3) dan menentukan titik pengukuran UT presisi pada Bab 4/B.</p>
</details>

<details>
<summary><h3>B. Pengukuran UT Grid dan Ketelitian Pemetaan Ketebalan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara membentuk kisi pengukuran ultrasonik (*UT grid*) pasca-pengupasan insulasi agar profil ketebalan siap diolah oleh API 579-1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang kerapatan kisi pengukuran ultrasonik (UT) yang tepat untuk memetakan luas daerah tipis (<em>Local Thin Area</em>/LTA) secara akurat [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembersihan permukaan dari kerak karat longgar sebelum pengambilan kuplan dan probe UT.</li>
<li>Penentuan spasi kisi aksial dan keliling agar tidak melewatkan lembah penipisan terdalam.</li>
<li>Pencatatan koordinat posisi untuk memungkinkan perbandingan berulang (<em>trending</em>) pada inspeksi berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Jumlah titik kisi pengukuran</strong> pada area persegi panjang berukuran panjang aksial <em>s</em> dan lebar keliling <em>c</em> dengan spasi seragam Δ<em>x</em> adalah <em>N</em><sub>grid</sub> = (⌊<em>s</em> / Δ<em>x</em>⌋ + 1) × (⌊<em>c</em> / Δ<em>x</em>⌋ + 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemetaan UT: (1) tentukan batas luar daerah korosi <em>s</em> dan <em>c</em>; (2) pilih spasi kisi Δ<em>x</em> (misalnya 25 mm atau 50 mm); (3) hitung <em>N</em><sub>grid</sub>; (4) ukur setiap simpul kisi; dan (5) catat nilai minimum serta profil aksial/keliling.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Area terkorosi berukuran aksial <em>s</em> = 200 mm dan keliling <em>c</em> = 150 mm dipetakan dengan spasi kisi Δ<em>x</em> = 50 mm. Jumlah simpul aksial = (200 / 50) + 1 = 5; jumlah simpul keliling = (150 / 50) + 1 = 4. Total titik adalah <em>N</em><sub>grid</sub> = 5 × 4 = 20 titik ukur.</p>
<p><strong>Latihan:</strong> Jika area tersebut dipetakan lebih rapat dengan Δ<em>x</em> = 25 mm, hitung <em>N</em><sub>grid</sub> yang baru. <strong>Kunci:</strong> Simpul aksial = (200 / 25) + 1 = 9; simpul keliling = (150 / 25) + 1 = 7; total <em>N</em><sub>grid</sub> = 9 × 7 = 63 titik ukur.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada perancangan kisi UT manual untuk LTA pipa. Tidak membahas teknik <em>Phased Array UT</em> (PAUT) untuk cacat las dalam.</p>
<h4>Keterkaitan</h4>
<p>Menghasilkan matriks ketebalan dinding yang menjadi masukan wajib penilaian FFS pada Bab 5.</p>
</details>

<details>
<summary><h3>C. Evaluasi Profil Radiografi Digital (RT) untuk Pipa Berdiameter Kecil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemanfaatan radiografi profil sebagai pelengkap UT pada pipa berdiameter kecil atau bergeometri sempit yang sulit dijangkau probe.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan koreksi geometri sederhana saat membaca ketebalan dinding pipa dari citra radiografi profil (<em>profile radiography</em>) [S4] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan RT profil: dapat melihat penipisan lokal maupun endapan kerak internal tanpa melepas insulasi tipis.</li>
<li>Faktor pembesaran citra (<em>geometric unsharpness &amp; magnification</em>) akibat jarak sumber ke film dan objek ke film.</li>
<li>Kewajiban pembatasan area radiasi untuk keselamatan pekerja sekitar selama pengambilan gambar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ketebalan dinding terkoreksi</strong> dari citra radiografi dihitung sebagai <em>t</em><sub>koreksi</sub> = <em>t</em><sub>film</sub> × (<em>d</em><sub>SO</sub> / <em>d</em><sub>SF</sub>), dengan <em>t</em><sub>film</sub> adalah tebal yang terbaca pada citra, <em>d</em><sub>SO</sub> jarak sumber ke objek, dan <em>d</em><sub>SF</sub> jarak sumber ke film.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur verifikasi RT: (1) catat <em>d</em><sub>SO</sub> dan <em>d</em><sub>SF</sub> saat penyetelan; (2) ukur <em>t</em><sub>film</sub> pada citra digital; (3) hitung <em>t</em><sub>koreksi</sub> untuk menghilangkan distorsi perbesaran; dan (4) bandingkan dengan ketebalan nominal pipa.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pengukuran pada citra radiografi profil menunjukkan <em>t</em><sub>film</sub> = 6,00 mm. Jika jarak sumber ke objek <em>d</em><sub>SO</sub> = 450 mm dan jarak sumber ke film <em>d</em><sub>SF</sub> = 500 mm, maka ketebalan dinding sebenarnya adalah <em>t</em><sub>koreksi</sub> = 6,00 × (450 / 500) = 6,00 × 0,90 = 5,40 mm.</p>
<p><strong>Latihan:</strong> Bila <em>t</em><sub>film</sub> = 5,50 mm, <em>d</em><sub>SO</sub> = 480 mm, dan <em>d</em><sub>SF</sub> = 600 mm, hitung <em>t</em><sub>koreksi</sub>. <strong>Kunci:</strong> <em>t</em><sub>koreksi</sub> = 5,50 × (480 / 600) = 5,50 × 0,80 = 4,40 mm.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas koreksi perbesaran geometri dasar. Tidak membahas perhitungan dosis paparan radiasi atau prosedur proteksi nuklir.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi data UT pada Bab 4/B untuk mendukung analisis profil penipisan di Bab 5.</p>
</details>

<details>
<summary><h3>D. Dokumentasi Peta Korosi dan Verifikasi Kualitas Laporan NDT</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan laporan NDT memenuhi standar kelengkapan teknis agar dapat diterima oleh insinyur FFS maupun auditor eksternal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun daftar periksa verifikasi laporan NDT untuk menjamin keterlacakan lokasi cacat, dimensi, dan kualifikasi personel pemeriksa [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Isi wajib laporan NDT: nomor tag aset, koordinat TML, tanggal ukur, kondisi permukaan, metode, nomor seri alat, dan sertifikat operator.</li>
<li>Sketsa isometrik berlabel arah aliran fluida dan orientasi jam (<em>clock position</em>) agar cacat dapat ditemukan kembali dengan tepat.</li>
<li>Prosedur persetujuan berjenjang oleh inspektur bersertifikat API 570/510 sebelum laporan diunggah ke sistem integritas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor kelengkapan laporan NDT</strong> dinyatakan sebagai <em>Q</em><sub>ndt</sub> = (<em>I</em><sub>terpenuhi</sub> / <em>I</em><sub>wajib</sub>) × 100%, dengan ambang penerimaan resmi 100,0% untuk data yang dipakai dalam analisis FFS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur verifikasi: (1) tinjau laporan berdasarkan daftar periksa <em>I</em><sub>wajib</sub>; (2) kembalikan laporan bila terdapat kolom kritis kosong (misalnya orientasi jam atau tanggal kalibrasi); (3) hitung <em>Q</em><sub>ndt</sub>; dan (4) sahkan laporan hanya bila seluruh butir lengkap.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 16 butir wajib dalam templat laporan inspeksi CUI, sebuah laporan awal memenuhi 14 butir dan melewatkan nomor seri blok kalibrasi serta orientasi jam cacat. Skornya <em>Q</em><sub>ndt</sub> = (14 / 16) × 100% = 87,5%, sehingga ditahan untuk revisi.</p>
<p><strong>Latihan:</strong> Bila laporan lain memenuhi 15 dari 20 butir wajib, hitung <em>Q</em><sub>ndt</sub>. <strong>Kunci:</strong> <em>Q</em><sub>ndt</sub> = (15 / 20) × 100% = 75,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada mutu administrasi dan kelengkapan teknis laporan NDT. Tidak membahas standar akreditasi laboratorium uji ISO/IEC 17025.</p>
<h4>Keterkaitan</h4>
<p>Menjamin keabsahan masukan profil cacat sebelum memasuki penilaian FFS API 579-1 pada Bab 5.</p>
</details>

<details>
<summary><h3>E. Menentukan Cakupan Ekspansi Inspeksi (Scope Creep Control)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan aturan perluasan inspeksi apabila ditemukan penipisan parah pada titik sampel awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelola keputusan perluasan jendela inspeksi secara terukur saat temuan lapangan menunjukkan kerusakan CUI lebih buruk daripada ekspektasi awal [S4] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan perluasan tipikal: setiap 1 lokasi yang lebih tipis dari <em>t</em><sub>min</sub> memicu pemeriksaan tambahan pada 2 lokasi serupa di sirkuit yang sama.</li>
<li>Pengendalian biaya perancah dengan memanfaatkan lokasi yang sudah memiliki akses saat tim masih berada di lapangan.</li>
<li>Penetapan kriteria berhenti (*stop rule*) agar inspeksi tidak melebar tanpa dasar risiko.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio ekspansi inspeksi</strong> dinyatakan sebagai <em>E</em><sub>ins</sub> = (<em>N</em><sub>tambahan</sub> / <em>N</em><sub>awal</sub>) × 100%, mengukur seberapa besar penambahan beban kerja inspeksi akibat temuan kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur ekspansi: (1) hitung jumlah lokasi kritis <em>N</em><sub>kritis</sub> yang berada di bawah ambang aman; (2) kalikan dengan faktor ekspansi (misalnya 2); (3) hitung <em>E</em><sub>ins</sub>; dan (4) ajukan persetujuan tambahan anggaran apabila <em>E</em><sub>ins</sub> melampaui 30,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada rencana awal sebanyak 20 titik (<em>N</em><sub>awal</sub> = 20), ditemukan 3 titik dengan ketebalan di bawah <em>t</em><sub>min</sub>. Dengan aturan 2 titik tambahan per temuan kritis, <em>N</em><sub>tambahan</sub> = 3 × 2 = 6 titik. Rasio ekspansi adalah <em>E</em><sub>ins</sub> = (6 / 20) × 100% = 30,0%, tepat pada batas persetujuan normal.</p>
<p><strong>Latihan:</strong> Bila dari 25 titik awal ditemukan 5 titik kritis (faktor ekspansi 2), hitung <em>N</em><sub>tambahan</sub> dan <em>E</em><sub>ins</sub>. <strong>Kunci:</strong> <em>N</em><sub>tambahan</sub> = 5 × 2 = 10 titik; <em>E</em><sub>ins</sub> = (10 / 25) × 100% = 40,0% (memerlukan persetujuan tambahan).</p>
<h4>Batas Cakupan</h4>
<p>Membahas logika operasional perluasan sampel inspeksi. Tidak membahas negosiasi kontrak tarif dengan vendor NDT.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 2/D tentang penentuan jendela bukaan dan mengantar pembaca menuju penilaian FFS pada Bab 5.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Studi Kasus 1 — Penilaian Fitness-For-Service (FFS) API 579-1</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan penilaian kelayakan operasi <em>Fitness-For-Service</em> (FFS) pada jalur pipa yang terkonfirmasi mengalami penipisan dinding lokal akibat CUI.</p>

<details>
<summary><h3>A. Pemilihan Level Penilaian FFS (Level 1, 2, dan 3)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu insinyur integritas memilih tingkat kerincian analisis FFS yang paling sesuai dengan data lapangan dan margin keselamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tujuan, persyaratan data, dan tingkat konservatisme antara penilaian Level 1, Level 2, dan Level 3 dalam API 579-1/ASME FFS-1 [S3].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Level 1: skrining konservatif cepat menggunakan rumus tertutup dan dimensi cacat sederhana.</li>
<li>Level 2: evaluasi lebih rinci untuk insinyur berpengalaman menggunakan profil ketebalan terukur (*critical thickness profile*).</li>
<li>Level 3: analisis numerik lanjutan (misalnya metode elemen hingga/FEA) ketika Level 1 dan Level 2 tidak lulus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Remaining Strength Factor</strong> (RSF) adalah rasio antara beban batas komponen yang rusak terhadap beban batas komponen utuh (tanpa cacat) [S3]. Ambang terima standar API 579-1 umumnya <em>RSF</em><sub>a</sub> = 0,90.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur keputusan FFS: (1) uji awal dengan Level 1; (2) bila <em>RSF</em> ≥ <em>RSF</em><sub>a</sub>, komponen layak beroperasi pada tekanan desain penuh; (3) bila gagal, tingkatkan ke Level 2 menggunakan profil lengkap UT; (4) bila masih gagal, pertimbangkan <em>derating</em> tekanan, Level 3, atau perbaikan fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah komponen pipa memiliki beban batas rusak 1.620 kN dan beban batas utuh 1.800 kN. Nilai <em>RSF</em> = 1.620 / 1.800 = 0,90. Karena <em>RSF</em> ≥ <em>RSF</em><sub>a</sub> (0,90), komponen lulus kriteria dasar kelayakan operasi.</p>
<p><strong>Latihan:</strong> Bila beban batas rusak komponen lain adalah 1.530 kN dan beban batas utuh 1.800 kN, hitung <em>RSF</em> dan bandingkan terhadap <em>RSF</em><sub>a</sub> = 0,90. <strong>Kunci:</strong> <em>RSF</em> = 1.530 / 1.800 = 0,85; tidak lulus batas 0,90 sehingga perlu <em>derating</em> tekanan atau analisis Level 2/3.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsep pemilihan level FFS pada API 579-1. Tidak mencakup pemodelan <em>Finite Element Analysis</em> (FEA) Level 3 secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Menerima peta profil UT dari Bab 4/B dan mengarah pada perhitungan ketebalan rata-rata di Bab 5/B.</p>
</details>

<details>
<summary><h3>B. Perhitungan Kehilangan Logam Umum (Part 4) dan Rasio Ketebalan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengulas langkah dasar pemeriksaan penipisan merata menggunakan rasio ketebalan dinding terhadap batas kode desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rasio ketebalan sisa (<em>R</em><sub>t</sub>) dan mengevaluasi kepatuhan terhadap tekanan kerja maksimum yang diizinkan (MAWP) untuk penipisan merata [S3].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan ketebalan rata-rata terukur pada zona penipisan yang relatif seragam.</li>
<li>Penyesuaian pengurangan kehilangan logam masa depan (<em>LOSS</em> atau <em>FCA</em>) selama periode operasi berikutnya.</li>
<li>Evaluasi sederhana kecukupan <em>MAWP</em><sub>r</sub> (tereduksi) terhadap tekanan operasi aktual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio ketebalan sisa</strong> dinyatakan sebagai <em>R</em><sub>t</sub> = (<em>t</em><sub>am</sub> − <em>FCA</em>) / <em>t</em><sub>min</sub>, dengan <em>t</em><sub>am</sub> adalah ketebalan terukur rata-rata, <em>FCA</em> adalah proyeksi kehilangan logam hingga jadwal inspeksi berikutnya, dan <em>t</em><sub>min</sub> ketebalan minimum kode [S3].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur cepat Part 4: (1) hitung <em>t</em><sub>am</sub> dari hasil UT grid; (2) tentukan <em>FCA</em> = <em>CR</em> × Δ<em>t</em><sub>operasi</sub>; (3) hitung <em>R</em><sub>t</sub>; dan (4) jika <em>R</em><sub>t</sub> ≥ 1,00, pipa masih memenuhi batas penipisan merata pada tekanan desain penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pipa memiliki <em>t</em><sub>am</sub> = 5,40 mm, <em>t</em><sub>min</sub> = 4,00 mm, dan laju korosi <em>CR</em> = 0,25 mm/tahun untuk proyeksi operasi 4 tahun (<em>FCA</em> = 1,00 mm). Nilai <em>R</em><sub>t</sub> = (5,40 − 1,00) / 4,00 = 4,40 / 4,00 = 1,10 ≥ 1,00, sehingga lulus.</p>
<p><strong>Latihan:</strong> Bila <em>t</em><sub>am</sub> = 4,80 mm, <em>t</em><sub>min</sub> = 4,00 mm, dan <em>FCA</em> = 1,00 mm, hitung <em>R</em><sub>t</sub>. <strong>Kunci:</strong> <em>R</em><sub>t</sub> = (4,80 − 1,00) / 4,00 = 0,95 &lt; 1,00; belum lulus untuk tekanan desain penuh tanpa evaluasi lokal atau <em>derating</em>.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk penipisan merata. Untuk cacat lokal sempit, gunakan pendekatan Part 5 pada Bab 5/C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan data UT Bab 4/B dengan evaluasi cacat lokal pada Bab 5/C.</p>
</details>

<details>
<summary><h3>C. Evaluasi Daerah Tipis Lokal (LTA, Part 5) dan Faktor Folias</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan parameter geometri panjang aksial cacat untuk menilai seberapa besar dinding utuh di sekitar area tipis membantu menahan tekanan dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung parameter panjang cacat tak berdimensi (λ) dan faktor penguatan geometri lokal (<em>M</em><sub>t</sub>) secara sederhana pada pipa silinder yang mengalami korosi CUI lokal [S3].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaruh panjang aksial area tipis (<em>s</em>) terhadap kekuatan sisa silinder bertekanan.</li>
<li>Konsep faktor Folias (<em>M</em><sub>t</sub>) dalam API 579-1 Part 5 yang meningkat seiring memanjangnya cacat aksial.</li>
<li>Peran ketebalan dinding utuh di sekeliling area korosi dalam membagi ulang tegangan membran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Parameter panjang cacat</strong> dinyatakan sebagai λ = 1,285 × <em>s</em> / √(<em>D</em> × <em>t</em><sub>c</sub>), dengan <em>s</em> panjang aksial cacat, <em>D</em> diameter dalam pipa, dan <em>t</em><sub>c</sub> ketebalan sisa acuan (<em>t</em><sub>rd</sub> − <em>FCA</em>) [S3].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah perhitungan dasar: (1) ukur panjang aksial <em>s</em> dari peta UT; (2) tentukan diameter dalam <em>D</em> dan <em>t</em><sub>c</sub>; (3) hitung λ; dan (4) gunakan λ untuk mengevaluasi faktor penguatan dan <em>RSF</em> pada lembar kerja API 579-1 Part 5.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah pipa dengan diameter dalam <em>D</em> = 150 mm dan <em>t</em><sub>c</sub> = 6,0 mm memiliki cacat CUI sepanjang aksial <em>s</em> = 60 mm. Maka √(150 × 6,0) = √900 = 30,0 mm, sehingga λ = 1,285 × 60 / 30,0 = 1,285 × 2,0 = 2,57.</p>
<p><strong>Latihan:</strong> Bila pipa berdiameter dalam <em>D</em> = 200 mm dan <em>t</em><sub>c</sub> = 8,0 mm memiliki cacat sepanjang <em>s</em> = 80 mm, hitung nilai λ. <strong>Kunci:</strong> √(200 × 8,0) = √1.600 = 40,0 mm; maka λ = 1,285 × 80 / 40,0 = 2,57.</p>
<h4>Batas Cakupan</h4>
<p>Pengantar parameter geometri Part 5 untuk tegangan tekanan internal. Beban lentur tambahan atau nosel kompleks memerlukan prosedur lanjutan API 579-1.</p>
<h4>Keterkaitan</h4>
<p>Menentukan apakah pipa perlu penurunan tekanan operasi (<em>derating</em>) pada Bab 5/D.</p>
</details>

<details>
<summary><h3>D. Perhitungan Derating Tekanan (MAWP Tereduksi)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan opsi rekayasa untuk menurunkan tekanan kerja aman sementara apabila nilai <em>RSF</em> komponen sedikit di bawah batas penerimaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung tekanan kerja maksimum yang diizinkan setelah penyesuaian (<em>MAWP</em><sub>r</sub>) sebagai jembatan operasi aman hingga jadwal perbaikan permanen tiba [S3].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan proporsional antara <em>MAWP</em><sub>r</sub>, <em>MAWP</em> awal, <em>RSF</em>, dan <em>RSF</em><sub>a</sub> (0,90).</li>
<li>Kewajiban verifikasi katup pelepas tekanan (PSV) agar <em>set pressure</em> diturunkan mengikuti <em>MAWP</em><sub>r</sub> baru.</li>
<li>Koordinasi lintas fungsi dengan tim operasi untuk memastikan penurunan tekanan tidak mengganggu spesifikasi produk.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>MAWP tereduksi</strong> dihitung sebagai <em>MAWP</em><sub>r</sub> = <em>MAWP</em> × (<em>RSF</em> / <em>RSF</em><sub>a</sub>) apabila <em>RSF</em> &lt; <em>RSF</em><sub>a</sub> [S3].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penetapan <em>derating</em>: (1) pastikan <em>RSF</em> &lt; 0,90; (2) hitung <em>MAWP</em><sub>r</sub>; (3) bandingkan dengan tekanan operasi normal <em>P</em><sub>op</sub>; (4) bila <em>MAWP</em><sub>r</sub> ≥ <em>P</em><sub>op</sub>, perbarui pengaturan PSV melalui prosedur MOC sebelum melanjutkan operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pipa dengan <em>MAWP</em> desain 20,0 bar mengalami korosi CUI sehingga <em>RSF</em> = 0,81 (di bawah <em>RSF</em><sub>a</sub> = 0,90). Maka <em>MAWP</em><sub>r</sub> = 20,0 × (0,81 / 0,90) = 20,0 × 0,90 = 18,0 bar. Jika tekanan operasi normal 15,0 bar, pipa tetap aman beroperasi dengan <em>set pressure</em> PSV diturunkan ke 18,0 bar.</p>
<p><strong>Latihan:</strong> Apabila <em>MAWP</em> = 25,0 bar dan hasil FFS menghasilkan <em>RSF</em> = 0,72, hitung <em>MAWP</em><sub>r</sub>. <strong>Kunci:</strong> <em>MAWP</em><sub>r</sub> = 25,0 × (0,72 / 0,90) = 25,0 × 0,80 = 20,0 bar.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada <em>derating</em> tekanan internal. Tidak mencakup perhitungan ulang tegangan dukungan pipa atau beban gempa.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan keluaran evaluasi FFS (Bab 5/A–C) dengan keputusan perbaikan dan penggantian pada Bab 6.</p>
</details>

<details>
<summary><h3>E. Dokumentasi Laporan FFS dan Persetujuan Rekayasa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan isi wajib laporan FFS agar keputusan operasi dengan cacat dapat diaudit oleh regulator maupun manajemen puncak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun laporan FFS lengkap mencakup asumsi beban, data NDT, perhitungan, batas masa berlaku, dan syarat pemantauan lanjutan [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masa berlaku keputusan FFS yang selalu terbatas oleh proyeksi <em>FCA</em> dan jadwal inspeksi ulang.</li>
<li>Syarat pengesahan oleh insinyur berwenang (<em>authorized engineer</em>) dan pimpinan operasi.</li>
<li>Integrasi kondisi pemantauan tambahan (seperti frekuensi ukur UT berkala) ke sistem CMMS.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Indeks keterlacakan rekomendasi FFS</strong> dihitung sebagai <em>T</em><sub>ffs</sub> = (<em>N</em><sub>tindak lanjut aktif</sub> / <em>N</em><sub>syarat FFS</sub>) × 100%, mengukur seberapa banyak syarat pasca-FFS (misalnya inspeksi ulang atau penyesuaian PSV) yang sudah masuk jadwal aktif CMMS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi penutupan FFS: (1) terbitkan laporan bertanda tangan lengkap dengan batas tanggal berlaku; (2) daftarkan seluruh syarat tindak lanjut ke CMMS; (3) verifikasi <em>T</em><sub>ffs</sub> = 100,0% sebelum dokumen ditutup.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah laporan FFS menerbitkan 8 syarat tindak lanjut (termasuk perubahan setelan PSV dan inspeksi ulang 12 bulan ke depan). Sebanyak 6 syarat telah aktif di CMMS sementara 2 syarat belum dijadwalkan. Nilai <em>T</em><sub>ffs</sub> = (6 / 8) × 100% = 75,0%, sehingga laporan belum boleh ditutup penuh.</p>
<p><strong>Latihan:</strong> Apabila 9 dari 10 syarat FFS sudah aktif di CMMS, hitung <em>T</em><sub>ffs</sub>. <strong>Kunci:</strong> <em>T</em><sub>ffs</sub> = (9 / 10) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada tata kelola laporan FFS internal. Tidak membahas sertifikasi kompetensi individu insinyur FFS.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan resmi bagi pemilihan opsi perbaikan permanen atau penggantian pipa pada Bab 6.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Studi Kasus 1 — Keputusan Perbaikan, Penggantian, dan Pencegahan CUI</h2></summary>
<p><strong>Catatan:</strong> Bab penutup Kasus 1 ini membandingkan opsi teknis dan ekonomi perbaikan pipa CUI sekaligus merumuskan tindakan pencegahan jangka panjang.</p>

<details>
<summary><h3>A. Perbandingan Opsi: Perbaikan Sementara, Pengelasan, dan Penggantian Spool</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyandingkan keunggulan dan keterbatasan empat pilihan utama untuk menangani pipa yang gagal memenuhi batas ketebalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih opsi perbaikan pipa terkorosi CUI yang paling sesuai dengan umur sisa rencana pabrik, jendela henti operasi, dan aturan kode API 570 [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembungkus komposit (<em>composite wrap</em>) atau klem sementara: cepat tanpa las panas, umur terbatas.</li>
<li><em>Welded sleeve</em> (tipe A atau B): memperkuat struktur saat operasi namun memerlukan prosedur <em>hot tapping/welding on in-service piping</em> yang ketat.</li>
<li>Penggantian segmen (<em>cut-out and replace spool</em>): solusi permanen paling bersih saat <em>turnaround</em> tersedia.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Biaya per tahun umur tambah</strong> dihitung sebagai <em>E</em><sub>opsi</sub> = <em>C</em><sub>pasang</sub> / <em>U</em><sub>tambah</sub> (Rp/tahun), dengan <em>C</em><sub>pasang</sub> total biaya perbaikan dan <em>U</em><sub>tambah</sub> estimasi tahun layanan aman yang ditambahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah seleksi: (1) pastikan opsi memenuhi aturan keselamatan dan API 570; (2) estimasi <em>C</em><sub>pasang</sub> dan <em>U</em><sub>tambah</sub> tiap opsi; (3) hitung <em>E</em><sub>opsi</sub>; dan (4) pilih nilai terendah yang selaras dengan target umur unit.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Opsi klem komposit berbiaya Rp60.000.000 dengan umur tambah 3 tahun menghasilkan <em>E</em><sub>komposit</sub> = Rp20.000.000/tahun. Opsi ganti <em>spool</em> saat <em>turnaround</em> berbiaya Rp150.000.000 dengan umur tambah 15 tahun menghasilkan <em>E</em><sub>spool</sub> = Rp10.000.000/tahun. Untuk operasi jangka panjang, penggantian <em>spool</em> dua kali lebih ekonomis per tahun.</p>
<p><strong>Latihan:</strong> Bila opsi <em>welded sleeve</em> berbiaya Rp100.000.000 memberi umur tambah 8 tahun, hitung <em>E</em><sub>sleeve</sub>. <strong>Kunci:</strong> <em>E</em><sub>sleeve</sub> = Rp100.000.000 / 8 = Rp12.500.000/tahun.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan biaya tahunan sederhana. Perhitungan diskonto penuh (<em>Life Cycle Cost</em>) berada pada Buku 43.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan hasil FFS Bab 5 sebagai pemicu pemilihan opsi perbaikan dan mengarah ke re-insulasi anti-CUI pada Bab 6/B.</p>
</details>

<details>
<summary><h3>B. Strategi Coating dan Sistem Insulasi Anti-CUI</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan bahwa penggantian pipa tanpa memperbaiki desain pelapis dan insulasi hanya akan mengulang kegagalan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan peningkatan spesifikasi pelapis (<em>protective coating</em>) dan desain <em>cladding</em> kedap air untuk mencegah berulangnya CUI [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan pelapis khusus tahan suhu siklik seperti <em>phenolic epoxy</em> atau <em>thermal spray aluminum</em> (TSA).</li>
<li>Perbaikan geometri <em>jacketing</em>, <em>overlap</em> menghadap ke bawah (<em>watershedding</em>), dan penutupan celah dengan <em>caulking</em> tahan cuaca.</li>
<li>Penggunaan insulasi hidrofobik atau penghilangan insulasi sama sekali (*insulation removal*) bila fungsi termal tidak lagi diperlukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase pengurangan segmen rentan</strong> dinyatakan sebagai <em>R</em><sub>seg</sub> = ((<em>L</em><sub>awal</sub> − <em>L</em><sub>sisa</sub>) / <em>L</em><sub>awal</sub>) × 100%, mengukur keberhasilan program eliminasi atau perbaikan insulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pencegahan: (1) audit ulang apakah insulasi wajib dipertahankan untuk efisiensi energi atau perlindungan personel; (2) perbaiki spesifikasi pelapis pada segmen wajib berinsulasi; (3) verifikasi <em>R</em><sub>seg</sub> pascaproyek.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 180 m segmen rentan CUI, tim menghilangkan insulasi yang tidak perlu sepanjang 54 m dan meningkatkan pelapis TSA pada 90 m segmen kritis, menyisakan 36 m dengan pemantauan ketat. Maka <em>R</em><sub>seg</sub> = ((180 − 36) / 180) × 100% = (144 / 180) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Apabila dari 200 m segmen rentan, 150 m berhasil ditingkatkan pelapisnya (menyisakan 50 m), hitung <em>R</em><sub>seg</sub>. <strong>Kunci:</strong> <em>R</em><sub>seg</sub> = ((200 − 50) / 200) × 100% = 75,0%.</p>
<h4>Batas Cakupan</h4>
<p>Membahas strategi pencegahan CUI tingkat sistem. Tidak membahas detail formulasi kimia cat industri.</p>
<h4>Keterkaitan</h4>
<p>Menutup celah akar penyebab fisik dari Bab 2 dan terintegrasi ke pembaruan pemantauan pascaperbaikan pada Bab 6/C.</p>
</details>

<details>
<summary><h3>C. Verifikasi Pascaperbaikan dan Uji Hidrostatik/NDT</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan setiap pekerjaan perbaikan pipa CUI lolos uji mutu sebelum dikembalikan ke layanan bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kriteria penerimaan uji tekan atau pengganti NDT (<em>alternative NDE</em>) setelah penggantian <em>spool</em> pipa berdasarkan API 570 [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan sambungan las baru menggunakan RT atau PAUT untuk memastikan tidak ada cacat fusi atau retak.</li>
<li>Perhitungan tekanan uji hidrostatik minimum dengan mempertimbangkan rasio tegangan izin suhu uji terhadap suhu desain.</li>
<li>Persetujuan inspektur API 570 dan penutupan izin kerja sebelum fluida proses dimasukkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tekanan uji hidrostatik minimum</strong> menurut aturan dasar ASME B31.3/API 570 dinyatakan sebagai <em>P</em><sub>test</sub> = 1,5 × <em>P</em><sub>desain</sub> × (<em>S</em><sub>T</sub> / <em>S</em><sub>D</sub>), dengan <em>S</em><sub>T</sub> tegangan izin pada suhu uji dan <em>S</em><sub>D</sub> tegangan izin pada suhu desain [S5].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur uji tekan: (1) pastikan semua dukungan pipa kuat menahan berat air; (2) hitung <em>P</em><sub>test</sub>; (3) naikkan tekanan bertahap hingga <em>P</em><sub>test</sub> dan tahan selama durasi pemeriksaan kebocoran; dan (4) kuras serta keringkan jalur sebelum penyalaan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah pipa bertekanan desain <em>P</em><sub>desain</sub> = 12,0 bar memiliki rasio tegangan izin <em>S</em><sub>T</sub> / <em>S</em><sub>D</sub> = 1,05. Maka tekanan uji hidrostatik minimum adalah <em>P</em><sub>test</sub> = 1,5 × 12,0 × 1,05 = 18,9 bar.</p>
<p><strong>Latihan:</strong> Jika <em>P</em><sub>desain</sub> = 16,0 bar dan <em>S</em><sub>T</sub> / <em>S</em><sub>D</sub> = 1,00, hitung <em>P</em><sub>test</sub>. <strong>Kunci:</strong> <em>P</em><sub>test</sub> = 1,5 × 16,0 × 1,00 = 24,0 bar.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan prinsip uji tekan pipa. Prosedur keselamatan pelepasan energi uji hidrostatik wajib mengikuti standar K3 situs.</p>
<h4>Keterkaitan</h4>
<p>Memvalidasi hasil pekerjaan perbaikan Bab 6/A sebelum memperbarui basis data TML pada Bab 6/D.</p>
</details>

<details>
<summary><h3>D. Pembaruan Registri Aset, TML, dan Rencana Inspeksi Ulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjaga keselarasan antara kondisi fisik baru pascaperbaikan dengan catatan digital pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan rekonsiliasi data <em>as-built</em>, ketebalan awal baru (<em>baseline thickness</em>), dan pembaruan jadwal inspeksi ulang dalam CMMS [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengarsipan riwayat pipa lama (jangan ditimpa) agar tren historis kegagalan tetap utuh.</li>
<li>Penetapan ketebalan <em>baseline</em> baru dari hasil UT awal pada <em>spool</em> pengganti.</li>
<li>Pembaruan faktor kerusakan CUI di model RBI agar jadwal inspeksi berikutnya realistis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Indeks rekonsiliasi data pascaperbaikan</strong> dihitung sebagai <em>R</em><sub>rec</sub> = (<em>N</em><sub>tag diperbarui</sub> / <em>N</em><sub>tag dimodifikasi</sub>) × 100%, dengan target penyelesaian 100,0% dalam 30 hari pascapekerjaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur penutupan data: (1) terima paket berkas <em>as-built</em> dan sertifikat material (MTC) dari tim konstruksi; (2) perbarui gambar isometrik, TML, dan model RBI; dan (3) hitung <em>R</em><sub>rec</sub> pada tinjauan bulanan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Setelah proyek penggantian 25 segmen pipa CUI selesai, tim integritas telah memperbarui 22 berkas aset di CMMS dalam 30 hari pertama. Nilai <em>R</em><sub>rec</sub> = (22 / 25) × 100% = 88,0%, menyisakan 3 tag yang harus segera dilengkapi.</p>
<p><strong>Latihan:</strong> Apabila 18 dari 20 tag yang dimodifikasi sudah diperbarui datanya, hitung <em>R</em><sub>rec</sub>. <strong>Kunci:</strong> <em>R</em><sub>rec</sub> = (18 / 20) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Membahas administrasi data aset pascaperbaikan. Detail arsitektur integrasi dokumen dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan penutupan Kasus 1 dengan evaluasi pelajaran lintas unit pada Bab 6/E.</p>
</details>

<details>
<summary><h3>E. Pelajaran yang Dipetik (Lessons Learned) dan Replikasi ke Jalur Serupa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah satu insiden CUI lokal menjadi peningkatan perlindungan bagi seluruh unit pabrik lain yang memiliki karakteristik serupa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ringkasan <em>lessons learned</em> dan menghitung jangkauan replikasi inspeksi ke sirkuit pipa saudara (<em>sister lines</em>) [S1] [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi karakteristik serupa: rentang suhu operasi, jenis insulasi, dan eksposur lingkungan basah.</li>
<li>Penyusunan buletin teknis ringkas berisi foto temuan, penyebab utama, dan langkah pencegahan.</li>
<li>Penjadwalan survei cepat lintas unit agar insiden tidak berulang di lokasi berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tingkat replikasi pencegahan</strong> dinyatakan sebagai <em>P</em><sub>rep</sub> = (<em>N</em><sub>sister line disurvei</sub> / <em>N</em><sub>sister line teridentifikasi</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah replikasi: (1) petakan seluruh <em>sister lines</em> yang memenuhi profil risiko CUI serupa; (2) distribusikan buletin teknis; (3) jadwalkan survei visual cepat; dan (4) pantau <em>P</em><sub>rep</sub> hingga mencapai 100,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Setelah insiden pada unit distilasi, tim mengidentifikasi 15 <em>sister lines</em> di unit lain. Dalam dua bulan pertama, 12 jalur berhasil disurvei ulang dan diperbaiki <em>sealant</em>-nya. Nilai <em>P</em><sub>rep</sub> = (12 / 15) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Bila dari 16 <em>sister lines</em>, 10 jalur telah selesai disurvei, hitung <em>P</em><sub>rep</sub>. <strong>Kunci:</strong> <em>P</em><sub>rep</sub> = (10 / 16) × 100% = 62,5%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diseminasi teknis kasus CUI. Menutup studi kasus pertama.</p>
<h4>Keterkaitan</h4>
<p>Mengakhiri rangkaian Studi Kasus 1 (Bab 2–6) dan membuka Studi Kasus 2 mengenai kebocoran bejana tekan pada Bab 7.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Studi Kasus 2 — Kebocoran Bejana Tekan dan Respons Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai rangkaian studi kasus kedua mengenai insiden kebocoran lokal pada bejana tekan proses beserta tahapan pengamanan dan pengumpulan bukti.</p>

<details>
<summary><h3>A. Kronologi Kebocoran dan Klasifikasi Tingkat Keparahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggambarkan urutan kejadian kebocoran pada sambungan nosel bejana tekan dan penilaian dampak awal terhadap keselamatan serta operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan tingkat keparahan kebocoran bejana tekan berdasarkan laju pelepasan fluida, fase fluida, dan potensi penyalaan sesuai API 510 [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengamatan awal: tetesan lokal, uap berkabut, atau bunyi desis tekanan tinggi di sekitar las nosel.</li>
<li>Isolasi energi, penurunan tekanan terkendali (<em>depressurization</em>), dan pemasangan batas zona aman.</li>
<li>Pencatatan kondisi proses saat insiden (tekanan, suhu, laju alir) sebagai bukti investigasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Laju kebocoran relatif</strong> dinyatakan sebagai <em>Q</em><sub>rel</sub> = (<em>Q</em><sub>bocor</sub> / <em>Q</em><sub>proses</sub>) × 100%, membandingkan estimasi laju massa kebocoran terhadap laju aliran normal unit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah awal: (1) amankan personel dan isolasi sumber tekanan; (2) dokumentasikan lokasi kebocoran pada gambar bejana; (3) estimasi <em>Q</em><sub>bocor</sub> dan hitung <em>Q</em><sub>rel</sub>; dan (4) aktifkan tim investigasi akar masalah.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah bejana separator beroperasi dengan laju aliran fluida 10.000 kg/jam dan mengalami rembesan sekitar 50 kg/jam pada sambungan las nosel. Nilai <em>Q</em><sub>rel</sub> = (50 / 10.000) × 100% = 0,50%.</p>
<p><strong>Latihan:</strong> Bila laju proses 8.000 kg/jam dan estimasi kebocoran 120 kg/jam, hitung <em>Q</em><sub>rel</sub>. <strong>Kunci:</strong> <em>Q</em><sub>rel</sub> = (120 / 8.000) × 100% = 1,50%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada klasifikasi teknis dan pelaporan awal kebocoran bejana tekan. Tidak menggantikan SOP tanggap darurat kimia pabrik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi titik awal investigasi bukti fisik pada Bab 7/B dan analisis akar masalah pada Bab 8.</p>
</details>

<details>
<summary><h3>B. Pengamanan Bukti Fisik dan Pemeriksaan Visual Lapangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjaga agar bukti fraktur atau korosi tidak rusak selama pembersihan atau pembongkaran awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan protokol pelestarian permukaan retak atau lokasi kebocoran sebelum tim metalurgi dan NDT melakukan pengujian laboratorium [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Larangan menggerinda, menyikat kawat baja, atau menyentuh permukaan retak dengan benda tajam sebelum foto makro diambil.</li>
<li>Pengambilan foto berskala dari sudut lebar hingga jarak dekat (*macro view*).</li>
<li>Pencatatan sampel endapan, produk korosi, dan residu fluida di sekitar titik bocor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio pelestarian bukti</strong> dinyatakan sebagai <em>B</em><sub>jaga</sub> = (<em>N</em><sub>bukti utuh</sub> / <em>N</em><sub>bukti kritis</sub>) × 100%, mengukur seberapa banyak item bukti wajib yang berhasil diamankan tanpa kontaminasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pelestarian: (1) kunci area insiden setelah dinyatakan aman; (2) dokumentasikan foto berskala sebelum pembongkaran; (3) beri label tahan air pada setiap sampel residu; dan (4) hitung <em>B</em><sub>jaga</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Daftar periksa investigasi menetapkan 10 bukti kritis (foto makro, sampel kerak, log tekanan, dll.). Tim berhasil mengamankan 9 bukti dalam kondisi utuh, sedangkan 1 sampel permukaan las sempat tersentuh sikat baja. Maka <em>B</em><sub>jaga</sub> = (9 / 10) × 100% = 90,0%.</p>
<p><strong>Latihan:</strong> Apabila 11 dari 12 bukti kritis diamankan utuh, hitung <em>B</em><sub>jaga</sub>. <strong>Kunci:</strong> <em>B</em><sub>jaga</sub> = (11 / 12) × 100% = 91,7%.</p>
<h4>Batas Cakupan</h4>
<p>Protokol lapangan pelestarian bukti. Uji fraktografi SEM laboratorium tidak dirinci pada buku ini.</p>
<h4>Keterkaitan</h4>
<p>Mendukung ketepatan analisis akar masalah (Bab 8) dan pemeriksaan NDT lanjutan (Bab 7/C).</p>
</details>

<details>
<summary><h3>C. Inspeksi NDT Lanjutan pada Sambungan Las Nosel</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memilih metode pengujian permukaan dan volumetrik untuk memastikan apakah kebocoran berasal dari cacat tunggal atau jaringan retak meluas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengombinasikan <em>Wet Fluorescent Magnetic Particle Testing</em> (WFMT) dan <em>Phased Array UT</em> (PAUT) guna memetakan kedalaman dan panjang retak pada las nosel bejana tekan [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>WFMT sangat peka mendeteksi retak halus yang membuka ke permukaan pada baja feritik.</li>
<li>PAUT mengukur kedalaman penetrasi retak ke dalam ketebalan dinding tanpa memotong material.</li>
<li>Pemetaan zona pengaruh panas (HAZ) di seluruh keliling nosel untuk mendeteksi indikasi sekunder.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kedalaman retak terhadap tebal dinding</strong> dinyatakan sebagai <em>a/t</em> = <em>a</em> / <em>t</em><sub>aktual</sub>, dengan <em>a</em> kedalaman retak terukur dan <em>t</em><sub>aktual</sub> ketebalan dinding lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan evaluasi: (1) lakukan WFMT di sisi dalam dan luar nosel; (2) ukur panjang retak 2<em>c</em>; (3) gunakan PAUT untuk mengukur kedalaman <em>a</em>; dan (4) hitung <em>a/t</em> sebagai masukan analisis FFS Part 9.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pemeriksaan PAUT pada nosel dengan tebal dinding <em>t</em><sub>aktual</sub> = 16,0 mm mendeteksi retak sedalam <em>a</em> = 4,8 mm. Rasio kedalaman adalah <em>a/t</em> = 4,8 / 16,0 = 0,30 (30,0% menembus dinding).</p>
<p><strong>Latihan:</strong> Bila tebal dinding 20,0 mm dan kedalaman retak terukur 7,0 mm, hitung <em>a/t</em> dalam persen. <strong>Kunci:</strong> <em>a/t</em> = (7,0 / 20,0) × 100% = 35,0%.</p>
<h4>Batas Cakupan</h4>
<p>Membahas parameter hasil inspeksi PAUT/WFMT. Tidak membahas teknik kalibrasi gelombang geser ultrasonik.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan geometri cacat <em>a</em> dan 2<em>c</em> bagi investigasi mekanisme kerusakan pada Bab 8 dan evaluasi perbaikan pada Bab 9.</p>
</details>

<details>
<summary><h3>D. Audit Riwayat Operasi dan Deteksi Penyimpangan Parameter</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelusuri catatan DCS untuk melihat apakah siklus suhu, tekanan berlebih, atau perubahan kimia fluida memicu retak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung frekuensi dan durasi penyimpangan operasi di luar jendela operasi integritas (<em>Integrity Operating Window</em>/IOW) sebelum kebocoran terjadi [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan tren tekanan, suhu, pH, kadar H<sub>2</sub>S, dan klorida dalam rentang 6–12 bulan terakhir.</li>
<li>Identifikasi kejadian transien seperti <em>start-up/shutdown</em> mendadak atau <em>hydrotest</em> berlebih.</li>
<li>Korelasi waktu antara lonjakan parameter kimia dengan percepatan laju retak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase waktu di luar IOW</strong> dinyatakan sebagai <em>T</em><sub>out</sub> = (<em>t</em><sub>ekskursi</sub> / <em>t</em><sub>total</sub>) × 100%, mengukur proporsi jam operasi ketika parameter melampaui batas aman material.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah audit DCS: (1) tarik log historis per jam untuk parameter kritis; (2) tandai seluruh jam ketika nilai melewati ambang IOW; (3) hitung <em>T</em><sub>out</sub>; dan (4) korelasikan dengan mekanisme retak korosi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Selama 1 tahun operasi (8.000 jam), parameter pH air pencuci turun di bawah batas minimum IOW selama 160 jam. Maka <em>T</em><sub>out</sub> = (160 / 8.000) × 100% = 2,00%, cukup untuk memicu serangan korosi tegangan lokal.</p>
<p><strong>Latihan:</strong> Bila dalam 6.000 jam operasi tercatat 90 jam ekskursi suhu di atas batas IOW, hitung <em>T</em><sub>out</sub>. <strong>Kunci:</strong> <em>T</em><sub>out</sub> = (90 / 6.000) × 100% = 1,50%.</p>
<h4>Batas Cakupan</h4>
<p>Analisis tren data DCS untuk investigasi aset statis. Tidak membahas penyetelan kendali PID otomatis.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat bukti penyebab dasar untuk analisis akar masalah (Bab 8) dan rekomendasi pemantauan IOW (Bab 10).</p>
</details>

<details>
<summary><h3>E. Evaluasi Sisa Waktu Menuju Penghentian Terencana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan keputusan operasional sementara antara penghentian segera versus penundaan terkontrol sambil menyiapkan suku cadang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memvalidasi kelayakan jendela operasi darurat berdasarkan tekanan aman, laju perambatan cacat, dan ketersediaan mitigasi [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Retak menembus dinding pada fluida hidrokarbon bertekanan tinggi tidak boleh ditutup sementara secara sembarangan tanpa persetujuan teknis resmi.</li>
<li>Evaluasi apakah kebocoran dapat dikendalikan dengan isolasi bejana atau <em>bypass</em> sistem.</li>
<li>Persiapan rencana logistik perbaikan sementara menunggu hasil investigasi akar masalah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Margin tekanan aman sementara</strong> dinyatakan sebagai <em>M</em><sub>P</sub> = ((<em>P</em><sub>izin,sementara</sub> − <em>P</em><sub>op</sub>) / <em>P</em><sub>izin,sementara</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi cepat: (1) pastikan apakah bejana dapat diisolasi penuh; (2) jika tidak, hitung <em>P</em><sub>izin,sementara</sub> dari kajian rekayasa; (3) hitung <em>M</em><sub>P</sub>; dan (4) bila <em>M</em><sub>P</sub> &lt; 10,0%, lakukan penghentian terkendali segera.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Kajian awal menetapkan tekanan izin sementara <em>P</em><sub>izin,sementara</sub> = 10,0 bar. Dengan tekanan operasi diturunkan ke <em>P</em><sub>op</sub> = 8,5 bar, marginnya adalah <em>M</em><sub>P</sub> = ((10,0 − 8,5) / 10,0) × 100% = 15,0%.</p>
<p><strong>Latihan:</strong> Bila <em>P</em><sub>izin,sementara</sub> = 12,0 bar dan <em>P</em><sub>op</sub> = 11,4 bar, hitung <em>M</em><sub>P</sub> dan tentukan keputusan terhadap batas 10,0%. <strong>Kunci:</strong> <em>M</em><sub>P</sub> = ((12,0 − 11,4) / 12,0) × 100% = 5,0%; di bawah 10,0% sehingga perlu penghentian terkendali atau penurunan tekanan lebih lanjut.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada evaluasi margin operasi sementara. Menjadi pengantar ke investigasi mendalam pada Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menutup tahap respons awal Kasus 2 dan menghubungkannya dengan analisis akar masalah di Bab 8.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus 2 — Investigasi dan Analisis Akar Masalah (RCA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah metode investigasi terstruktur untuk menemukan penyebab fisik, penyebab manusia, dan penyebab sistem manajemen di balik kebocoran bejana tekan.</p>

<details>
<summary><h3>A. Penyusunan Garis Waktu Insiden (Timeline Reconstruction)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkai kronologi objektif mulai dari konstruksi awal, riwayat inspeksi, hingga saat kebocoran terdeteksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun garis waktu berbasis bukti tanpa asumsi untuk mengisolasi momen perubahan kondisi yang memicu kegagalan bejana tekan [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggabungan tiga sumber kronologi: riwayat inspeksi/perbaikan, catatan operasi DCS, dan laporan wawancara operator.</li>
<li>Penandaan celah data (*information gaps*) yang memerlukan verifikasi tambahan.</li>
<li>Pembedaan fakta terverifikasi dari opini atau hipotesis awal tim.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tingkat keterverifikasian kronologi</strong> dinyatakan sebagai <em>V</em><sub>tl</sub> = (<em>E</em><sub>terbukti</sub> / <em>E</em><sub>total peristiwa</sub>) × 100%, dengan target minimal 90,0% sebelum menyimpulkan akar masalah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah rekonstruksi: (1) urutkan seluruh peristiwa secara kronologis; (2) lampirkan nomor dokumen bukti pada setiap peristiwa; (3) hitung <em>V</em><sub>tl</sub>; dan (4) lengkapi peristiwa belum terbukti sebelum rapat penetapan RCA.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Garis waktu kebocoran bejana memuat 20 peristiwa utama dari tahun 2016 hingga 2026. Sebanyak 18 peristiwa didukung bukti log DCS atau laporan NDT, sedangkan 2 peristiwa hanya berdasarkan ingatan lisan. Nilai <em>V</em><sub>tl</sub> = (18 / 20) × 100% = 90,0%.</p>
<p><strong>Latihan:</strong> Apabila 14 dari 16 peristiwa pada kronologi telah didukung bukti tertulis, hitung <em>V</em><sub>tl</sub>. <strong>Kunci:</strong> <em>V</em><sub>tl</sub> = (14 / 16) × 100% = 87,5% (perlu verifikasi tambahan untuk mencapai 90,0%).</p>
<h4>Batas Cakupan</h4>
<p>Metode rekonstruksi kronologi investigasi aset statis. Tidak membahas prosedur hukum investigasi kecelakaan kerja pidana.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan hasil audit DCS (Bab 7/D) dan menjadi dasar penyusunan pohon logika kegagalan pada Bab 8/B.</p>
</details>

<details>
<summary><h3>B. Pengujian Hipotesis Mekanisme Kerusakan dengan Matriks Bukti</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyaring beberapa hipotesis awal (misalnya retak lelah, SCC, atau cacat las awal) menggunakan bukti fisik dan kimia yang ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi dan mengeliminasi hipotesis mekanisme kegagalan secara objektif menggunakan matriks bukti pendukung dan bukti penyangkal [S2] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengujian hipotesis bersaing: <em>Sulfide Stress Cracking</em> (SSC), <em>Chloride SCC</em>, kelelahan termal, dan cacat las <em>lack of fusion</em>.</li>
<li>Syarat mutlak eliminasi: satu bukti fisik yang bertentangan secara tegas sudah cukup untuk menggugurkan hipotesis.</li>
<li>Pencegahan bias konfirmasi (*confirmation bias*) dengan melibatkan minimal dua disiplin (metalurgi dan proses).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor dukungan bukti</strong> suatu hipotesis dihitung sebagai <em>S</em><sub>hip</sub> = (<em>B</em><sub>dukung</sub> − <em>B</em><sub>sangkal</sub>) / <em>B</em><sub>total kriteria</sub>, pada rentang −1,00 hingga +1,00.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah seleksi: (1) tetapkan daftar kriteria uji (suhu, kimia fluida, orientasi retak, kekerasan HAZ); (2) beri nilai dukungan atau sangkalan untuk tiap hipotesis; (3) hitung <em>S</em><sub>hip</sub>; dan (4) pilih hipotesis tanpa sangkalan kritis dengan <em>S</em><sub>hip</sub> tertinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk 5 kriteria uji, hipotesis <em>wet H2S cracking</em> mendapat 4 bukti dukung dan 0 sangkal, sehingga <em>S</em><sub>hip</sub> = (4 − 0) / 5 = +0,80. Hipotesis kelelahan mekanis mendapat 1 dukung dan 3 sangkal, sehingga <em>S</em><sub>hip</sub> = (1 − 3) / 5 = −0,40.</p>
<p><strong>Latihan:</strong> Hipotesis lain diuji terhadap 8 kriteria dan memperoleh 5 bukti dukung serta 1 bukti sangkal. Hitung <em>S</em><sub>hip</sub>. <strong>Kunci:</strong> <em>S</em><sub>hip</sub> = (5 − 1) / 8 = +0,50.</p>
<h4>Batas Cakupan</h4>
<p>Kerangka logika pengujian hipotesis di lapangan. Identifikasi metalografi mikro tetap memerlukan analis laboratorium.</p>
<h4>Keterkaitan</h4>
<p>Mengarahkan kesimpulan penyebab fisik menuju identifikasi akar masalah sistem pada Bab 8/C.</p>
</details>

<details>
<summary><h3>C. Pemisahan Penyebab Fisik, Manusia, dan Laten Sistem</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu tim RCA menggali melampaui kerusakan material hingga menyentuh kelemahan prosedur, pelatihan, atau pengambilan keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan temuan investigasi ke dalam tiga lapis penyebab (fisik, manusia, laten sistem) agar tindakan korektif benar-benar menghentikan pengulangan insiden [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyebab fisik: misalnya kekerasan HAZ terlalu tinggi akibat tidak adanya <em>post-weld heat treatment</em> (PWHT) memadai.</li>
<li>Penyebab manusia: prosedur pengelasan tidak diverifikasi ulang oleh inspektur saat perubahan vendor.</li>
<li>Penyebab sistem laten: tidak adanya gerbang pemeriksaan kontrol mutu (QC) wajib dalam sistem manajemen kontraktor.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Proporsi tindakan sistemik</strong> dinyatakan sebagai <em>P</em><sub>sis</sub> = (<em>T</em><sub>sistem</sub> / <em>T</em><sub>total</sub>) × 100%, mengukur seberapa banyak rekomendasi perbaikan yang menyasar perubahan prosedur/sistem dibanding sekadar teguran atau perbaikan fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah klasifikasi: (1) lakukan tanya jawab berantai hingga muncul kelemahan tata kelola; (2) kelompokkan setiap rekomendasi; (3) hitung <em>P</em><sub>sis</sub>; dan (4) usahakan minimal 50,0% rekomendasi menyasar perbaikan sistem laten.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah laporan RCA menerbitkan 8 rekomendasi: 2 perbaikan fisik las, 1 pelatihan ulang, dan 5 pembaruan prosedur kontrol mutu dan IOW. Maka <em>P</em><sub>sis</sub> = (5 / 8) × 100% = 62,5% (memenuhi batas 50,0%).</p>
<p><strong>Latihan:</strong> Apabila dari 10 rekomendasi RCA, hanya 4 yang menyasar perbaikan sistem laten, hitung <em>P</em><sub>sis</sub>. <strong>Kunci:</strong> <em>P</em><sub>sis</sub> = (4 / 10) × 100% = 40,0% (kurang dari target 50,0%).</p>
<h4>Batas Cakupan</h4>
<p>Kerangka RCA tingkat rekayasa keandalan pabrik. Tidak membahas evaluasi psikologi kognitif operator.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar penyusunan rencana perbaikan bejana tekan pada Bab 9 dan pemantauan rekomendasi pada Bab 8/E.</p>
</details>

<details>
<summary><h3>D. Evaluasi Kecepatan Perambatan Retak dan Risiko Ulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan hasil RCA kembali pada pembaruan asumsi waktu hidup retak untuk bejana tekan serupa di pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengestimasi laju perambatan retak rata-rata berdasarkan umur komponen dan kedalaman retak terukur saat kebocoran terjadi [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan antara waktu inisiasi retak dan durasi propagasi menuju kebocoran.</li>
<li>Estimasi konservatif laju perambatan dengan membagi kedalaman retak terhadap masa layanan sejak modifikasi terakhir.</li>
<li>Pemanfaatan nilai tersebut untuk memperpendek interval inspeksi pada bejana tekan sejenis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Laju perambatan retak efektif</strong> dinyatakan sebagai <em>v</em><sub>c</sub> = <em>a</em> / <em>t</em><sub>layanan</sub> (mm/tahun), dengan <em>a</em> kedalaman retak terukur dan <em>t</em><sub>layanan</sub> waktu operasi sejak inspeksi atau pengelasan terakhir yang bebas cacat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur perhitungan: (1) pastikan tanggal inspeksi bebas cacat terakhir; (2) hitung <em>t</em><sub>layanan</sub> dalam tahun; (3) bagi kedalaman <em>a</em> dengan <em>t</em><sub>layanan</sub>; dan (4) gunakan <em>v</em><sub>c</sub> untuk memperbarui proyeksi batas waktu inspeksi bejana sejenis.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah las nosel bejana bebas cacat saat inspeksi 4 tahun lalu (<em>t</em><sub>layanan</sub> = 4,0 tahun). Saat ini ditemukan retak sedalam <em>a</em> = 6,0 mm. Laju perambatan efektif adalah <em>v</em><sub>c</sub> = 6,0 / 4,0 = 1,50 mm/tahun.</p>
<p><strong>Latihan:</strong> Bila pada bejana lain retak sedalam 4,5 mm ditemukan setelah 3,0 tahun layanan sejak las bebas cacat, hitung <em>v</em><sub>c</sub>. <strong>Kunci:</strong> <em>v</em><sub>c</sub> = 4,5 / 3,0 = 1,50 mm/tahun.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi laju linier rata-rata untuk skrining manajemen integritas. Perhitungan mekanika retak (<em>Paris law</em>) rinci dibahas pada FFS Level 2/3 API 579-1.</p>
<h4>Keterkaitan</h4>
<p>Memasok parameter risiko ulang bagi keputusan perbaikan pada Bab 9.</p>
</details>

<details>
<summary><h3>E. Penutupan Tindakan Korektif RCA dan Verifikasi Efektivitas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan seluruh rekomendasi hasil investigasi kebocoran bejana tekan tidak berhenti sebagai laporan di lemari arsip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur persentase penyelesaian dan efektivitas rekomendasi RCA untuk mencegah terulangnya kebocoran serupa [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap rekomendasi wajib memiliki satu pemilik nama jabatan, tenggat jelas, dan bukti objektif penutupan.</li>
<li>Pemisahan status "diimplementasikan" dari "terverifikasi efektif" setelah satu siklus operasi penuh.</li>
<li>Pelaporan berkala status rekomendasi prioritas tinggi dalam rapat tinjauan manajemen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio penutupan rekomendasi tepat waktu</strong> dinyatakan sebagai <em>R</em><sub>rca</sub> = (<em>N</em><sub>tutup tepat waktu</sub> / <em>N</em><sub>jatuh tempo</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengendalian pasca-RCA: (1) masukkan seluruh tindakan ke sistem pelacak terpusat; (2) periksa bukti penutupan menjelang tenggat; (3) hitung <em>R</em><sub>rca</sub> per bulan; dan (4) eskalasikan item terlambat kepada manajer pabrik.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 12 rekomendasi RCA yang jatuh tempo dalam 6 bulan pertama pascainsiden, 10 berhasil ditutup lengkap beserta bukti verifikasi, sedangkan 2 tertunda pengadaan suku cadang. Nilai <em>R</em><sub>rca</sub> = (10 / 12) × 100% = 83,3%.</p>
<p><strong>Latihan:</strong> Apabila pada evaluasi triwulan berikutnya 15 dari 16 rekomendasi jatuh tempo telah ditutup tepat waktu, hitung <em>R</em><sub>rca</sub>. <strong>Kunci:</strong> <em>R</em><sub>rca</sub> = (15 / 16) × 100% = 93,8%.</p>
<h4>Batas Cakupan</h4>
<p>Tata kelola penutupan tindakan RCA pabrik proses. Menjadi jembatan ke eksekusi perbaikan permanen Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dan mempersiapkan strategi perbaikan serta pengujian ulang bejana tekan pada Bab 9.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus 2 — Perbaikan, Pengujian, dan Pemulihan Bejana Tekan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tahapan perbaikan fisik sambungan las nosel bejana tekan, kontrol mutu pengelasan, dan pengujian ulang sesuai persyaratan API 510 sebelum unit kembali beroperasi.</p>

<details>
<summary><h3>A. Seleksi Prosedur Perbaikan Las dan Persyaratan PWHT</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan pemilihan prosedur las yang tepat untuk mencegah terulangnya retak akibat tegangan sisa tinggi atau kekerasan HAZ berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun daftar syarat wajib prosedur perbaikan las (WPS/PQR) dan perlakuan panas pasca-las (<em>Post-Weld Heat Treatment</em>/PWHT) berdasarkan API 510 [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggalian cacat retak penuh (*crack excavation*) dan verifikasi bebas cacat dengan WFMT sebelum pengelasan ulang.</li>
<li>Evaluasi kebutuhan <em>preheat</em> dan PWHT untuk menurunkan kekerasan zona pengaruh panas (HAZ) di bawah ambang aman (misalnya 200–225 HB pada lingkungan <em>wet H2S</em>).</li>
<li>Alternatif <em>temper bead welding</em> (TBW) apabila PWHT penuh tidak praktis di lapangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Margin kekerasan HAZ</strong> diukur sebagai Δ<em>HB</em> = <em>HB</em><sub>batas</sub> − <em>HB</em><sub>ukur</sub>, dengan target Δ<em>HB</em> ≥ 0 setelah PWHT untuk memastikan ketahanan terhadap retak korosi tegangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan verifikasi: (1) tetapkan batas kekerasan maksimum <em>HB</em><sub>batas</sub> sesuai spesifikasi fluida; (2) ukur kekerasan HAZ pada kupon kualifikasi atau sambungan perbaikan <em>HB</em><sub>ukur</sub>; (3) hitung Δ<em>HB</em>; dan (4) lakukan perlakuan panas ulang bila Δ<em>HB</em> &lt; 0.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Untuk layanan <em>wet H2S</em>, batas kekerasan ditetapkan <em>HB</em><sub>batas</sub> = 225 HB. Pengukuran pasca-PWHT menunjukkan <em>HB</em><sub>ukur</sub> = 198 HB. Margin kekerasan adalah Δ<em>HB</em> = 225 − 198 = 27 HB (aman, memenuhi syarat).</p>
<p><strong>Latihan:</strong> Bila <em>HB</em><sub>batas</sub> = 200 HB dan hasil ukur HAZ awal adalah 214 HB, hitung Δ<em>HB</em> dan tentukan apakah lulus. <strong>Kunci:</strong> Δ<em>HB</em> = 200 − 214 = −14 HB; belum lulus sehingga wajib dilakukan PWHT ulang atau evaluasi teknik.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kontrol mutu perbaikan las bejana tekan. Tidak menggantikan teks kode ASME BPVC Section IX.</p>
<h4>Keterkaitan</h4>
<p>Menjawab akar penyebab fisik dari Bab 8 dan mempersiapkan verifikasi NDT pascaperbaikan pada Bab 9/B.</p>
</details>

<details>
<summary><h3>B. Pengujian NDT Pascaperbaikan dan Kriteria Penerimaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan urutan inspeksi verifikasi setelah las selesai dan mendingin guna mendeteksi kemungkinan retak tunda (<em>delayed cracking</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan metode pengujian pascaperbaikan serta waktu tunggu minimum sebelum inspeksi akhir pada sambungan las bejana tekan [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengujian visual (VT) dan WFMT setelah las mencapai suhu ruang (atau jeda 24–48 jam untuk baja rentan retak hidrogen).</li>
<li>Pengujian volumetrik dengan RT atau PAUT untuk memastikan fusi penuh dan bebas inklusi kritis.</li>
<li>Dokumentasi perbaikan yang disahkan oleh inspektur API 510 berwenang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kelulusan titik uji las</strong> dinyatakan sebagai <em>L</em><sub>las</sub> = (<em>N</em><sub>lulus</sub> / <em>N</em><sub>total uji</sub>) × 100%, dengan syarat wajib 100,0% lulus sebelum uji tekan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur penerimaan: (1) uji seluruh segmen perbaikan sesuai rencana mutu (ITP); (2) bila ditemukan indikasi ditolak, lakukan penggalian dan las ulang; (3) catat <em>L</em><sub>las</sub> setelah pengujian ulang tuntas.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pemeriksaan PAUT dilakukan pada 12 segmen perbaikan las nosel. Sebanyak 11 segmen lulus bersih, sedangkan 1 segmen menunjukkan inklusi terak kecil. Nilai awal <em>L</em><sub>las</sub> = (11 / 12) × 100% = 91,7%, sehingga 1 segmen tersebut diperbaiki dan diuji ulang hingga mencapai 100,0%.</p>
<p><strong>Latihan:</strong> Apabila 15 dari 16 titik uji lulus pada pemeriksaan pertama, hitung <em>L</em><sub>las</sub>. <strong>Kunci:</strong> <em>L</em><sub>las</sub> = (15 / 16) × 100% = 93,8%.</p>
<h4>Batas Cakupan</h4>
<p>Standar verifikasi mutu perbaikan las. Tidak membahas penyetelan parameter arus dan tegangan las.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat sebelum uji hidrostatik atau penyetelan <em>Integrity Operating Window</em> pada Bab 9/C.</p>
</details>

<details>
<summary><h3>C. Uji Hidrostatik Ulang Bejana Tekan Pascaperbaikan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan aturan dasar tekanan uji hidrostatik pascaperbaikan mayor bejana tekan sesuai API 510 dan ASME Section VIII.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung tekanan uji hidrostatik minimum bejana tekan setelah perbaikan las struktural dan mengevaluasi keamanan fondasi terhadap berat air uji [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor pengali uji hidrostatik (umumnya 1,3 × <em>MAWP</em> × rasio tegangan izin menurut ASME Section VIII edisi mutakhir).</li>
<li>Kewajiban memeriksa kapasitas dukung pondasi dan suhu air uji guna menghindari patah getas (<em>brittle fracture</em>).</li>
<li>Pelepasan udara (<em>venting</em>) titik tertinggi sebelum kenaikan tekanan dimulai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tekanan uji hidrostatik bejana tekan</strong> dinyatakan sebagai <em>P</em><sub>h,bejana</sub> = 1,3 × <em>MAWP</em> × (<em>S</em><sub>T</sub> / <em>S</em><sub>D</sub>) [S5].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah uji: (1) pastikan suhu air uji melampaui suhu minimum aman material (MDMT + margin); (2) hitung <em>P</em><sub>h,bejana</sub>; (3) tahan tekanan dan periksa tidak ada penurunan tekanan maupun rembesan; dan (4) buat berita acara uji tekan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah bejana tekan memiliki <em>MAWP</em> = 18,0 bar dengan rasio tegangan izin <em>S</em><sub>T</sub> / <em>S</em><sub>D</sub> = 1,00. Tekanan uji minimum adalah <em>P</em><sub>h,bejana</sub> = 1,3 × 18,0 × 1,00 = 23,4 bar.</p>
<p><strong>Latihan:</strong> Bila <em>MAWP</em> = 20,0 bar dan <em>S</em><sub>T</sub> / <em>S</em><sub>D</sub> = 1,05, hitung <em>P</em><sub>h,bejana</sub>. <strong>Kunci:</strong> <em>P</em><sub>h,bejana</sub> = 1,3 × 20,0 × 1,05 = 27,3 bar.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan faktor 1,3 sebagai standar umum ASME VIII Div. 1 pasca-1999. Bejana lama memerlukan verifikasi edisi kode konstruksi aslinya.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi verifikasi NDT (Bab 9/B) sebelum bejana kembali ke layanan dengan pemantauan IOW pada Bab 10.</p>
</details>

<details>
<summary><h3>D. Kesiapan Operasi Kembali (Pre-Startup Safety Review)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan tidak ada baut longgar, blind tertinggal, atau instrumen pengaman yang masih nonaktif saat bejana kembali diisi fluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan daftar periksa teknis <em>Pre-Startup Safety Review</em> (PSSR) lintas fungsi sebelum bejana tekan dikembalikan ke operasi normal [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Verifikasi pelepasan seluruh <em>spade/blind</em> sementara dan pengencangan baut flensa sesuai nilai torsi.</li>
<li>Konfirmasi katup pelepas tekanan (PSV) telah terkalibrasi ulang dan katup isolasinya terbuka terkunci.</li>
<li>Ketersediaan pembaruan gambar P&amp;ID dan catatan perbaikan pada ruang kendali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase penyelesaian pra-nyala</strong> dihitung sebagai <em>P</em><sub>pssr</sub> = (<em>N</em><sub>butir lulus</sub> / <em>N</em><sub>butir wajib</sub>) × 100%, dengan syarat mutlak 100,0% untuk kategori keselamatan kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah PSSR: (1) lakukan inspeksi lapangan bersama tim operasi, pemeliharaan, dan K3; (2) catat temuan terbuka dan pisahkan antara kategori kritis (wajib selesai sebelum <em>startup</em>) dan non-kritis; (3) hitung <em>P</em><sub>pssr</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Daftar periksa PSSR memuat 30 butir wajib. Sebanyak 27 butir selesai tuntas, sedangkan 3 butir non-kritis (pemasangan ulang isolasi cuaca luar) dijadwalkan selesai dalam 7 hari. Untuk kategori kritis (25 butir), <em>P</em><sub>pssr,kritis</sub> = (25 / 25) × 100% = 100,0% sehingga unit boleh dijalankan.</p>
<p><strong>Latihan:</strong> Apabila dari 20 butir keselamatan kritis baru 19 butir yang selesai, hitung <em>P</em><sub>pssr,kritis</sub> dan tentukan keputusan. <strong>Kunci:</strong> <em>P</em><sub>pssr,kritis</sub> = (19 / 20) × 100% = 95,0%; unit tidak boleh dijalankan sebelum 1 butir tersisa tuntas.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada aspek integritas mekanis dalam PSSR. Tidak membahas pelatihan simulasi DCS penuh.</p>
<h4>Keterkaitan</h4>
<p>Menutup eksekusi perbaikan fisik Bab 9 dan mengaktifkan pemantauan preventif pada Bab 10.</p>
</details>

<details>
<summary><h3>E. Evaluasi Biaya Perbaikan Darurat versus Perencanaan Terpadu</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan selisih dampak finansial antara penghentian darurat akibat kebocoran dibanding perbaikan terencana saat <em>turnaround</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rasio lonjakan biaya perbaikan darurat terhadap biaya perbaikan terencana guna mendukung justifikasi anggaran program inspeksi proaktif [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komponen lonjakan biaya darurat: mobilisasi lembur vendor, pengiriman kilat material, dan kehilangan produksi tak terencana.</li>
<li>Nilai tambah program inspeksi NDT preventif dalam mendeteksi retak sebelum menembus dinding.</li>
<li>Pemanfaatan data biaya historis untuk menyusun proposal anggaran keandalan tahun berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio biaya darurat terhadap terencana</strong> dinyatakan sebagai <em>R</em><sub>biaya</sub> = <em>C</em><sub>darurat</sub> / <em>C</em><sub>terencana</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perhitungan perbandingan: (1) jumlahkan seluruh biaya langsung dan kehilangan produksi insiden darurat (<em>C</em><sub>darurat</sub>); (2) bandingkan dengan estimasi biaya bila ditangani dalam <em>turnaround</em> (<em>C</em><sub>terencana</sub>); dan (3) hitung <em>R</em><sub>biaya</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Perbaikan darurat kebocoran bejana tekan menelan total Rp960.000.000 (termasuk 2 hari kehilangan produksi), sedangkan perbaikan terencana saat <em>turnaround</em> hanya memerlukan Rp240.000.000. Maka <em>R</em><sub>biaya</sub> = Rp960.000.000 / Rp240.000.000 = 4,0 kali lebih mahal.</p>
<p><strong>Latihan:</strong> Bila <em>C</em><sub>darurat</sub> = Rp1.250.000.000 dan <em>C</em><sub>terencana</sub> = Rp250.000.000, hitung <em>R</em><sub>biaya</sub>. <strong>Kunci:</strong> <em>R</em><sub>biaya</sub> = Rp1.250.000.000 / Rp250.000.000 = 5,0 kali.</p>
<h4>Batas Cakupan</h4>
<p>Analisis biaya perbandingan sederhana tingkat studi kasus. Tidak membahas perhitungan klaim asuransi gangguan usaha.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat nilai bisnis penerapan <em>Integrity Operating Window</em> (IOW) pada Bab 10.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus 2 — Pengendalian Integrity Operating Window (IOW)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah pelajaran dari insiden kebocoran bejana tekan menjadi sistem peringatan dini berbasis parameter proses agar kondisi merusak tidak terulang.</p>

<details>
<summary><h3>A. Penetapan Batas Kritis, Standar, dan Informasi pada IOW</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan pembagian tiga tingkat batas IOW agar operator di ruang kendali tahu seberapa mendesak sebuah penyimpangan proses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun struktur batas IOW tiga lapis (kritis, standar, informasi) untuk parameter yang memicu kerusakan bejana tekan [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas kritis (<em>critical IOW</em>): pelanggaran memicu risiko kerusakan cepat; memerlukan respons operator segera dalam hitungan menit/jam.</li>
<li>Batas standar (<em>standard IOW</em>): pelanggaran jangka panjang mempercepat degradasi; respons dalam hitungan hari.</li>
<li>Batas informasi (<em>informational IOW</em>): memantau tren perubahan bahan baku atau kimia fluida untuk tim teknik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Cakupan parameter IOW aktif</strong> dinyatakan sebagai <em>C</em><sub>iow</sub> = (<em>N</em><sub>parameter terpantau</sub> / <em>N</em><sub>parameter kritis teridentifikasi</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah implementasi: (1) identifikasi mekanisme kerusakan utama setiap bejana tekan; (2) petakan variabel proses pendorongnya; (3) konfigurasikan alarm DCS untuk batas kritis dan standar; dan (4) pantau <em>C</em><sub>iow</sub> hingga mencapai 100,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah unit pengolahan memiliki 24 parameter proses kritis yang memengaruhi laju retak dan korosi. Sebanyak 21 parameter telah diprogram ke alarm DCS aktif, menyisakan 3 parameter berbasis uji laboratorium manual yang sedang diintegrasikan. Maka <em>C</em><sub>iow</sub> = (21 / 24) × 100% = 87,5%.</p>
<p><strong>Latihan:</strong> Bila 18 dari 20 parameter kritis telah dipantau aktif, hitung <em>C</em><sub>iow</sub>. <strong>Kunci:</strong> <em>C</em><sub>iow</sub> = (18 / 20) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Konsep tata kelola IOW untuk integritas aset statis. Tidak membahas konfigurasi perangkat lunak HMI DCS.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti temuan penyimpangan DCS pada Bab 7/D dan mengantar pada pemantauan kepatuhan alarm di Bab 10/B.</p>
</details>

<details>
<summary><h3>B. Evaluasi Kepatuhan IOW dan Respons Ekskursi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengukur disiplin operasional dalam menanggapi alarm IOW sebelum kerusakan fisik terakumulasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase kepatuhan waktu respons operator saat terjadi pelanggaran batas kritis IOW [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap alarm kritis wajib memiliki panduan tindakan korektif ringkas di layar operator.</li>
<li>Analisis akar penyebab operasional apabila ekskursi yang sama berulang lebih dari dua kali dalam satu bulan.</li>
<li>Komunikasi dua arah mingguan antara tim proses dan insinyur korosi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tingkat kepatuhan respons IOW</strong> dinyatakan sebagai <em>K</em><sub>iow</sub> = (<em>N</em><sub>respons tepat waktu</sub> / <em>N</em><sub>total ekskursi</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah evaluasi: (1) tarik laporan seluruh ekskursi IOW bulanan; (2) periksa waktu aktual operator mengembalikan parameter ke zona aman dibanding batas waktu respons; (3) hitung <em>K</em><sub>iow</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dalam satu bulan tercatat 10 kejadian pelanggaran batas standar pH. Sebanyak 8 kejadian dikoreksi tepat waktu sesuai batas 24 jam, sedangkan 2 kejadian terlambat. Maka <em>K</em><sub>iow</sub> = (8 / 10) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Apabila pada bulan berikutnya 14 dari 15 ekskursi dikoreksi tepat waktu, hitung <em>K</em><sub>iow</sub>. <strong>Kunci:</strong> <em>K</em><sub>iow</sub> = (14 / 15) × 100% = 93,3%.</p>
<h4>Batas Cakupan</h4>
<p>Pengukuran kepatuhan respons integritas. Tidak membahas manajemen kelelahan alarm (*alarm rationalization*) keseluruhan pabrik.</p>
<h4>Keterkaitan</h4>
<p>Mendukung penyesuaian faktor sistem manajemen RBI pada Bab 3 dan tinjauan integritas manajemen di Bab 15.</p>
</details>

<details>
<summary><h3>C. Integrasi Hasil IOW ke Pembaruan Interval Inspeksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana riwayat ekskursi IOW yang tinggi harus otomatis memicu percepatan jadwal inspeksi bejana tekan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan faktor penalti laju korosi/retak secara konservatif ketika frekuensi ekskursi IOW melampaui ambang tahunan [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan langsung antara frekuensi ekskursi kimia dengan peningkatan faktor kerusakan dalam model RBI.</li>
<li>Pemendekan interval inspeksi sementara untuk memastikan retak tidak tumbuh tak terpantau.</li>
<li>Kewajiban mengembalikan status normal hanya setelah bukti inspeksi ulang bersih.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Interval inspeksi tersesuaikan</strong> secara sederhana dihitung sebagai <em>I</em><sub>baru</sub> = <em>I</em><sub>dasar</sub> × (1 − <em>f</em><sub>penalti</sub>), dengan <em>f</em><sub>penalti</sub> adalah faktor pengurangan berdasarkan tingkat keparahan ekskursi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penyesuaian: (1) evaluasi jumlah ekskursi tahunan; (2) tetapkan faktor pengurangan <em>f</em><sub>penalti</sub> (misalnya 0,25 untuk ekskursi berulang); (3) hitung <em>I</em><sub>baru</sub>; dan (4) perbarui tanggal jatuh tempo di CMMS.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah bejana tekan memiliki jadwal inspeksi dasar <em>I</em><sub>dasar</sub> = 4,0 tahun. Karena terjadi tiga ekskursi kadar klorida berulang, diterapkan faktor penalti <em>f</em><sub>penalti</sub> = 0,25. Interval baru menjadi <em>I</em><sub>baru</sub> = 4,0 × (1 − 0,25) = 3,0 tahun.</p>
<p><strong>Latihan:</strong> Bila <em>I</em><sub>dasar</sub> = 5,0 tahun dan <em>f</em><sub>penalti</sub> = 0,20, hitung <em>I</em><sub>baru</sub>. <strong>Kunci:</strong> <em>I</em><sub>baru</sub> = 5,0 × (1 − 0,20) = 4,0 tahun.</p>
<h4>Batas Cakupan</h4>
<p>Ilustrasi heuristik penyesuaian interval berbasis IOW. Analisis kuantitatif penuh mengikuti tabel API RP 581 [S2].</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian Kasus 2 (Bab 7–10) dan membuka Studi Kasus 3 mengenai penurunan unjuk kerja penukar kalor pada Bab 11.</p>
</details>

<details>
<summary><h3>D. Pelaporan Tren IOW dan Komunikasi Lintas Shift</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjaga kesinambungan kesadaran risiko antarregu operasi sehingga ekskursi di satu shift tidak terlepas dari pantauan shift berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ringkasan serah terima shift yang memuat status aktif IOW dan tren mendekati batas alarm [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Format catatan ringkas serah terima: nilai saat ini, arah tren, margin terhadap batas kritis, dan tindakan tertunda.</li>
<li>Penggunaan indikator warna lalu lintas (*hijau-kuning-merah*) untuk memudahkan pemindaian cepat oleh supervisor.</li>
<li>Pencegahan normalisasi penyimpangan ketika parameter berada di zona kuning terlalu lama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Margin kedekatan alarm</strong> dinyatakan sebagai <em>M</em><sub>alarm</sub> = ((<em>B</em><sub>kritis</sub> − <em>X</em><sub>saat ini</sub>) / (<em>B</em><sub>kritis</sub> − <em>B</em><sub>normal</sub>)) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pemantauan: (1) catat <em>X</em><sub>saat ini</sub> pada pergantian shift; (2) hitung <em>M</em><sub>alarm</sub>; (3) bila <em>M</em><sub>alarm</sub> &lt; 25,0%, tandai status kuning dan beri perhatian khusus pada log serah terima.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Suhu normal reaktor adalah 180 °C, batas kritis IOW adalah 220 °C, dan suhu aktual saat ini 210 °C. Margin kedekatan adalah <em>M</em><sub>alarm</sub> = ((220 − 210) / (220 − 180)) × 100% = (10 / 40) × 100% = 25,0%.</p>
<p><strong>Latihan:</strong> Apabila suhu aktual naik menjadi 214 °C (nilai normal dan kritis tetap), hitung <em>M</em><sub>alarm</sub>. <strong>Kunci:</strong> <em>M</em><sub>alarm</sub> = ((220 − 214) / 40) × 100% = (6 / 40) × 100% = 15,0% (status waspada tinggi).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada komunikasi data IOW antarregu. Tidak membahas rancangan tampilan grafik SCADA secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi disiplin pengoperasian pabrik dan menjadi masukan budaya keselamatan proses di Bab 15.</p>
</details>

<details>
<summary><h3>E. Peninjauan Berkala Daftar IOW Saat Perubahan Bahan Baku</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan bahwa batas IOW wajib dikaji ulang setiap kali kilang atau pabrik mengolah umpan baru dengan komposisi kimia berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan perubahan komposisi umpan atau kapasitas produksi tidak melewati batas korosi aman bejana tekan tanpa disadari [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengintegrasian kajian IOW ke dalam daftar periksa wajib Manajemen Perubahan (MOC).</li>
<li>Evaluasi peningkatan kadar sulfur, klorida, atau asam organik pada bahan baku alternatif.</li>
<li>Penyesuaian batas laju korosi maksimum dalam dokumen RBI pascaevaluasi umpan baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kepatuhan tinjauan MOC-IOW</strong> dinyatakan sebagai <em>R</em><sub>moc</sub> = (<em>N</em><sub>moc ditinjau IOW</sub> / <em>N</em><sub>moc perubahan proses</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengendalian perubahan: (1) tandai seluruh MOC yang memodifikasi suhu, tekanan, laju alir, atau kimia umpan; (2) lakukan kajian korosi dan IOW sebelum implementasi; dan (3) audit <em>R</em><sub>moc</sub> setiap triwulan dengan target 100,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Selama satu triwulan terdapat 12 MOC perubahan proses di unit reaksi. Sebanyak 11 MOC telah dilengkapi kajian IOW tertulis, sedangkan 1 MOC perubahan bahan baku masih menunggu tanda tangan insinyur korosi. Nilai <em>R</em><sub>moc</sub> = (11 / 12) × 100% = 91,7%.</p>
<p><strong>Latihan:</strong> Apabila 15 dari 15 MOC perubahan proses telah ditinjau IOW-nya, berapa <em>R</em><sub>moc</sub>? <strong>Kunci:</strong> <em>R</em><sub>moc</sub> = (15 / 15) × 100% = 100,0%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada antarmuka MOC dan IOW. Menutup keseluruhan rangkaian Studi Kasus 2.</p>
<h4>Keterkaitan</h4>
<p>Mengakhiri Studi Kasus 2 (Bab 7–10) dan membuka Studi Kasus 3 tentang penurunan unjuk kerja penukar kalor pada Bab 11.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus 3 — Penurunan Unjuk Kerja Penukar Kalor akibat Fouling</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai studi kasus ketiga mengenai penurunan efektivitas termal penukar kalor <em>shell-and-tube</em> akibat penumpukan endapan (<em>fouling</em>) beserta diagnosis teknisnya.</p>

<details>
<summary><h3>A. Gejala Lapangan: Penurunan Laju Perpindahan Kalor dan Kenaikan ΔP</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengenali dua penanda awal <em>fouling</em> dari pembacaan instrumen ruang kendali sebelum terjadi penyumbatan penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penurunan beban termal (<em>heat duty</em>) dan kenaikan penurunan tekanan (Δ<em>P</em>) sebagai bukti awal terjadinya <em>fouling</em> pada penukar kalor [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Suhu keluaran fluida dingin turun (atau fluida panas gagal dingin) meski bukaan katup kontrol sudah penuh.</li>
<li>Kenaikan Δ<em>P</em> melintasi sisi <em>tube</em> atau <em>shell</em> akibat penyempitan luas penampang aliran oleh endapan.</li>
<li>Pemisahan gejala <em>fouling</em> dari masalah laju alir pompa atau instrumen sensor suhu yang melenceng.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Beban termal fluida</strong> dinyatakan sebagai <em>Q</em> = <em>ṁ</em> × <em>c</em><sub>p</sub> × Δ<em>T</em> (kW). <strong>Rasio kenaikan ΔP</strong> dihitung sebagai <em>R</em><sub>ΔP</sub> = (Δ<em>P</em><sub>aktual</sub> / Δ<em>P</em><sub>bersih</sub>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah diagnosis awal: (1) hitung <em>Q</em> aktual dari data laju alir dan suhu masuk-keluar; (2) bandingkan terhadap nilai desain kondisi bersih <em>Q</em><sub>bersih</sub>; (3) hitung <em>R</em><sub>ΔP</sub>; dan (4) bila <em>Q</em> turun &gt; 15% atau <em>R</em><sub>ΔP</sub> &gt; 1,5, jadwalkan analisis <em>fouling</em>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Penukar kalor memiliki Δ<em>P</em><sub>bersih</sub> = 0,40 bar. Setelah 8 bulan operasi, Δ<em>P</em><sub>aktual</sub> naik menjadi 0,72 bar. Maka <em>R</em><sub>ΔP</sub> = 0,72 / 0,40 = 1,80 (naik 80,0%, melampaui batas peringatan 1,5).</p>
<p><strong>Latihan:</strong> Apabila Δ<em>P</em><sub>bersih</sub> = 0,50 bar dan Δ<em>P</em><sub>aktual</sub> = 0,65 bar, hitung <em>R</em><sub>ΔP</sub> dan persentase kenaikannya. <strong>Kunci:</strong> <em>R</em><sub>ΔP</sub> = 0,65 / 0,50 = 1,30 (naik 30,0%, masih di bawah batas 1,5).</p>
<h4>Batas Cakupan</h4>
<p>Diagnosis awal berbasis data operasi untuk keputusan pemeliharaan integritas. Perancangan termal penukar kalor penuh berada pada rumpun Konversi Energi.</p>
<h4>Keterkaitan</h4>
<p>Membuka analisis koefisien perpindahan kalor menyeluruh (<em>U</em>) pada Bab 11/B dan perencanaan pembersihan pada Bab 12.</p>
</details>

<details>
<summary><h3>B. Perhitungan Resistansi Fouling (Rf) dari Data Operasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah data suhu dan beban termal menjadi nilai hambatan panas <em>fouling</em> agar tren degradasi dapat dibandingkan secara adil lintas beban operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai resistansi <em>fouling</em> aktual (<em>R</em><sub>f</sub>) sebagai selisih kebalikan koefisien perpindahan kalor kondisi kotor terhadap kondisi bersih [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaruh perubahan laju alir terhadap penurunan koefisien konveksi yang tidak boleh salah dianggap sebagai <em>fouling</em>.</li>
<li>Perbandingan <em>R</em><sub>f</sub> aktual terhadap batas desain TEMA untuk menentukan waktu pembersihan optimal.</li>
<li>Pencatatan kurva tren <em>R</em><sub>f</sub> terhadap waktu guna memperkirakan laju penumpukan kerak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Resistansi fouling</strong> dinyatakan sebagai <em>R</em><sub>f</sub> = (1 / <em>U</em><sub>kotor</sub>) − (1 / <em>U</em><sub>bersih</sub>) (m<sup>2</sup>·K/W), dengan <em>U</em> koefisien perpindahan kalor menyeluruh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur perhitungan: (1) tentukan <em>U</em><sub>bersih</sub> dari data komisioning atau pascapembersihan; (2) hitung <em>U</em><sub>kotor</sub> = <em>Q</em> / (<em>A</em> × LMTD); (3) hitung <em>R</em><sub>f</sub>; dan (4) bandingkan terhadap batas desain <em>R</em><sub>f,batas</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Penukar kalor memiliki <em>U</em><sub>bersih</sub> = 500 W/(m<sup>2</sup>·K) (1/<em>U</em><sub>bersih</sub> = 0,0020 m<sup>2</sup>·K/W). Saat ini <em>U</em><sub>kotor</sub> turun menjadi 400 W/(m<sup>2</sup>·K) (1/<em>U</em><sub>kotor</sub> = 0,0025 m<sup>2</sup>·K/W). Maka <em>R</em><sub>f</sub> = 0,0025 − 0,0020 = 0,0005 m<sup>2</sup>·K/W.</p>
<p><strong>Latihan:</strong> Bila <em>U</em><sub>bersih</sub> = 1.000 W/(m<sup>2</sup>·K) dan <em>U</em><sub>kotor</sub> = 800 W/(m<sup>2</sup>·K), hitung <em>R</em><sub>f</sub>. <strong>Kunci:</strong> <em>R</em><sub>f</sub> = (1 / 800) − (1 / 1.000) = 0,00125 − 0,00100 = 0,00025 m<sup>2</sup>·K/W.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perhitungan diagnostik <em>R</em><sub>f</sub> untuk penjadwalan perawatan. Tidak membahas pemodelan korelasi Nusselt secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Menjadi indikator utama penentuan tanggal pembersihan optimal pada Bab 12/A.</p>
</details>

<details>
<summary><h3>C. Identifikasi Jenis Endapan dan Risiko Korosi di Bawah Kerak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan bahwa <em>fouling</em> bukan hanya masalah energi, tetapi juga dapat memicu korosi lokal tersembunyi di bawah endapan (<em>under-deposit corrosion</em>/UDC).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan jenis endapan utama (<em>scaling</em> mineral, <em>coking</em>, lumpur biologis, produk korosi) serta menentukan risiko korosi di bawah kerak [S2] [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Endapan karbonat/silika pada sisi air pendingin akibat kontrol kimia air kurang optimal.</li>
<li>Endapan <em>coking</em> hidrokarbon akibat suhu dinding <em>tube</em> melampaui batas aman.</li>
<li>Risiko UDC akibat perbedaan konsentrasi oksigen atau klorida di bawah lapisan kerak tebal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Fraksi area tertutup endapan</strong> dihitung sebagai <em>F</em><sub>tutup</sub> = (<em>N</em><sub>tube tersumbat</sub> / <em>N</em><sub>total tube</sub>) × 100%, diperoleh dari inspeksi visual ujung <em>tubesheet</em> saat unit dibuka.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur identifikasi: (1) kumpulkan sampel endapan saat pembukaan tutup <em>channel</em>; (2) uji laboratorium komposisi kimia; (3) hitung <em>F</em><sub>tutup</sub>; dan (4) jadwalkan inspeksi <em>eddy current</em> (ECT) bila berisiko UDC.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah penukar kalor memiliki 400 pipa (<em>tube</em>). Saat dibuka, 32 pipa tersumbat kerak berat. Nilai <em>F</em><sub>tutup</sub> = (32 / 400) × 100% = 8,0%.</p>
<p><strong>Latihan:</strong> Bila dari 500 <em>tube</em>, 25 <em>tube</em> tersumbat penuh, hitung <em>F</em><sub>tutup</sub>. <strong>Kunci:</strong> <em>F</em><sub>tutup</sub> = (25 / 500) × 100% = 5,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada klasifikasi lapangan endapan untuk seleksi pembersihan dan inspeksi. Tidak membahas sintesis kimia penghambat kerak.</p>
<h4>Keterkaitan</h4>
<p>Menentukan metode pembersihan kimia vs mekanis pada Bab 12/B dan kebutuhan inspeksi ECT pada Bab 13.</p>
</details>

<details>
<summary><h3>D. Estimasi Biaya Energi Tambahan akibat Penurunan Efektivitas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan nilai <em>fouling</em> teknis menjadi kerugian biaya bahan bakar dan listrik pompa agar manajemen mudah menyetujui jadwal pembersihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kerugian biaya energi tahunan akibat defisit beban termal yang harus dikompensasi oleh tungku pemanas (<em>fired heater</em>) atau daya pompa [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap penurunan 1 MW pemulihan panas pada penukar kalor umpan menambah kebutuhan bahan bakar tungku.</li>
<li>Kenaikan Δ<em>P</em> meningkatkan daya pemompaan listrik secara proporsional.</li>
<li>Perbandingan langsung akumulasi biaya energi terhadap biaya satu kali pembersihan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Biaya energi tambahan per hari</strong> dinyatakan sebagai <em>C</em><sub>energi</sub> = Δ<em>Q</em> × 24 × <em>c</em><sub>kwh</sub> (Rp/hari), dengan Δ<em>Q</em> defisit daya termal (kW) dan <em>c</em><sub>kwh</sub> biaya energi efektif per kWh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perhitungan cepat: (1) hitung defisit termal Δ<em>Q</em> = <em>Q</em><sub>bersih</sub> − <em>Q</em><sub>kotor</sub> (dalam kW); (2) kalikan dengan 24 jam/hari dan tarif efektif <em>c</em><sub>kwh</sub>; dan (3) bandingkan akumulasi biaya dengan biaya pembersihan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Akibat <em>fouling</em>, pemulihan panas turun sebesar Δ<em>Q</em> = 500 kW dengan biaya energi bahan bakar efektif <em>c</em><sub>kwh</sub> = Rp1.000/kWh. Kerugian energi adalah <em>C</em><sub>energi</sub> = 500 × 24 × Rp1.000 = Rp12.000.000/hari.</p>
<p><strong>Latihan:</strong> Bila defisit termal Δ<em>Q</em> = 300 kW dan <em>c</em><sub>kwh</sub> = Rp1.200/kWh, hitung <em>C</em><sub>energi</sub> per hari. <strong>Kunci:</strong> <em>C</em><sub>energi</sub> = 300 × 24 × Rp1.200 = Rp8.640.000/hari.</p>
<h4>Batas Cakupan</h4>
<p>Model biaya operasional sederhana. Analisis siklus energi kilang penuh berada di rumpun Konversi Energi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar perhitungan titik impas jadwal pembersihan pada Bab 12/A.</p>
</details>

<details>
<summary><h3>E. Evaluasi Risiko Kebocoran Tube (Tube Bundle Integrity)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaitkan masalah <em>fouling</em> dengan risiko integritas fisik pipa penukar kalor yang dapat menyebabkan kontaminasi silang antarfluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase sisa dinding <em>tube</em> dan ambang penyumbatan (<em>tube plugging</em>) aman saat ditemukan penipisan berat selama inspeksi [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas penyumbatan <em>tube</em> (umumnya 5%–10% dari total <em>tube</em> sebelum kinerja termal turun drastis).</li>
<li>Pemantauan tanda kebocoran antarfluida melalui sampel air pendingin atau kenaikan tekanan sisi tekanan rendah.</li>
<li>Keputusan antara <em>plugging</em> selektif, <em>retubing</em> sebagian, atau penggantian bundel penuh.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio penyumbatan bundel</strong> dinyatakan sebagai <em>P</em><sub>plug</sub> = (<em>N</em><sub>plugged</sub> / <em>N</em><sub>total tube</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah kendali: (1) catat jumlah <em>tube</em> yang sudah di-<em>plug</em> secara kumulatif; (2) tambahkan jumlah <em>tube</em> baru yang rusak dari hasil ECT; (3) hitung <em>P</em><sub>plug</sub>; dan (4) rencanakan <em>retubing</em> bila <em>P</em><sub>plug</sub> melampaui batas desain 10,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah penukar kalor berkapasitas 300 <em>tube</em> sudah memiliki 18 <em>tube</em> tertutup. Inspeksi ECT baru merekomendasikan penyumbatan tambahan pada 15 <em>tube</em> tipis. Total <em>tube</em> tertutup menjadi 33, sehingga <em>P</em><sub>plug</sub> = (33 / 300) × 100% = 11,0%. Karena melebihi 10,0%, tim menjadwalkan <em>retubing</em> bundel.</p>
<p><strong>Latihan:</strong> Bila kapasitas bundel 400 <em>tube</em> dan total <em>tube</em> tertutup 28, hitung <em>P</em><sub>plug</sub>. <strong>Kunci:</strong> <em>P</em><sub>plug</sub> = (28 / 400) × 100% = 7,0% (masih di bawah batas 10,0%).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kriteria keputusan <em>plugging</em> dan penggantian bundel. Teknik pengelasan <em>tube-to-tubesheet</em> tidak dirinci.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan diagnosis <em>fouling</em> Bab 11 dengan opsi pembersihan dan perbaikan pada Bab 12.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus 3 — Strategi Pembersihan dan Pemulihan Penukar Kalor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan waktu pembersihan optimal, pemilihan metode pembersihan kimia atau mekanis, dan verifikasi pemulihan kinerja termal penukar kalor.</p>

<details>
<summary><h3>A. Penentuan Waktu Pembersihan Optimal (Break-Even Cleaning)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu tim menyeimbangkan biaya satu kali pembersihan terhadap akumulasi kerugian energi akibat menunda pemeliharaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung periode pengembalian biaya pembersihan (<em>payback period</em>) dari penghematan energi pascapembersihan penukar kalor [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jika dibersihkan terlalu sering, biaya henti dan jasa pembersihan membengkak.</li>
<li>Jika terlalu jarang, kerugian energi dan risiko korosi bawah kerak melonjak.</li>
<li>Pemanfaatan nilai <em>payback</em> sederhana untuk mendukung keputusan pembukaan unit saat jendela kesempatan tersedia.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Waktu balik modal pembersihan</strong> dinyatakan sebagai <em>T</em><sub>pb</sub> = <em>C</em><sub>bersih</sub> / Δ<em>C</em><sub>energi/hari</sub> (hari), dengan <em>C</em><sub>bersih</sub> total biaya pembersihan dan Δ<em>C</em><sub>energi/hari</sub> penghematan energi harian setelah unit kembali bersih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah analisis: (1) estimasi biaya pembersihan <em>C</em><sub>bersih</sub>; (2) estimasi penghematan energi harian Δ<em>C</em><sub>energi/hari</sub> dari Bab 11/D; (3) hitung <em>T</em><sub>pb</sub>; dan (4) prioritaskan pembersihan pada unit dengan <em>T</em><sub>pb</sub> terpendek.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Biaya pembersihan <em>hydrojetting</em> satu bundel adalah Rp180.000.000. Pemulihan kinerja menghemat energi sebesar Rp12.000.000/hari. Maka <em>T</em><sub>pb</sub> = Rp180.000.000 / Rp12.000.000 = 15,0 hari operasi.</p>
<p><strong>Latihan:</strong> Apabila biaya pembersihan Rp150.000.000 dan penghematan energi Rp10.000.000/hari, hitung <em>T</em><sub>pb</sub>. <strong>Kunci:</strong> <em>T</em><sub>pb</sub> = Rp150.000.000 / Rp10.000.000 = 15,0 hari operasi.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan titik impas sederhana. Tidak mencakup optimasi pembersihan jaringan multi-exchanger (*PINCH/HEN*).</p>
<h4>Keterkaitan</h4>
<p>Menggunakan kerugian energi dari Bab 11/D dan mengantar ke seleksi metode pembersihan pada Bab 12/B.</p>
</details>

<details>
<summary><h3>B. Perbandingan Pembersihan Mekanis (Hydrojetting) vs Kimia</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyandingkan keunggulan, keterbatasan, dan risiko kerusakan material dari dua metode pembersihan utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih metode pembersihan penukar kalor yang paling efektif mengangkat jenis kerak tertentu tanpa merusak material <em>tube</em> [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Hydrojetting</em> tekanan tinggi: efektif untuk kerak mineral dan <em>coking</em> pada sisi dalam <em>tube</em> lurus, minim limbah kimia.</li>
<li>Pembersihan kimia (<em>chemical cleaning</em>): ideal untuk sisi <em>shell</em> bergeometri rumit atau bundel pipa berbentuk U (<em>U-tube</em>).</li>
<li>Kewajiban penambahan inhibitor korosi dan penetralan pH selama pembersihan kimia.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor efisiensi pemulihan</strong> dihitung sebagai <em>E</em><sub>pulih</sub> = ((<em>U</em><sub>pasca</sub> − <em>U</em><sub>kotor</sub>) / (<em>U</em><sub>bersih</sub> − <em>U</em><sub>kotor</sub>)) × 100%, mengukur seberapa dekat kinerja kembali ke kondisi awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah seleksi dan evaluasi: (1) sesuaikan metode dengan geometri dan jenis endapan; (2) jalankan pembersihan sesuai SOP keselamatan; dan (3) hitung <em>E</em><sub>pulih</sub> pasca-startup dengan target minimal 85,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Penukar kalor memiliki <em>U</em><sub>bersih</sub> = 500 W/(m<sup>2</sup>·K) dan <em>U</em><sub>kotor</sub> = 380 W/(m<sup>2</sup>·K). Setelah <em>hydrojetting</em>, terukur <em>U</em><sub>pasca</sub> = 488 W/(m<sup>2</sup>·K). Nilai <em>E</em><sub>pulih</sub> = ((488 − 380) / (500 − 380)) × 100% = (108 / 120) × 100% = 90,0%.</p>
<p><strong>Latihan:</strong> Bila <em>U</em><sub>bersih</sub> = 600, <em>U</em><sub>kotor</sub> = 400, dan <em>U</em><sub>pasca</sub> = 560 W/(m<sup>2</sup>·K), hitung <em>E</em><sub>pulih</sub>. <strong>Kunci:</strong> <em>E</em><sub>pulih</sub> = ((560 − 400) / (600 − 400)) × 100% = 80,0%.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi efektivitas pembersihan tingkat sistem. Pengelolaan limbah cair kimia mengikuti regulasi lingkungan setempat.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan jenis kerak Bab 11/C dengan verifikasi inspeksi pascapembersihan pada Bab 12/C.</p>
</details>

<details>
<summary><h3>C. Pengujian Kebocoran Shell-to-Tube Setelah Pembersihan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan pentingnya uji tekan sisi <em>shell</em> sebelum penukar kalor ditutup kembali agar kebocoran kecil terdeteksi lebih awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memverifikasi keutuhan sambungan <em>tube-to-tubesheet</em> dan dinding <em>tube</em> pascapembersihan melalui uji kebocoran terencana [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengujian tekanan pada sisi <em>shell</em> sambil mengamati ujung <em>tube</em> dengan bantuan cincin uji (*test ring*).</li>
<li>Pencatatan setiap rembesan untuk segera di-<em>plug</em> atau di-<em>re-roll</em> sebelum pemasangan tutup <em>channel</em>.</li>
<li>Pencegahan <em>rework</em> mahal akibat kebocoran baru yang muncul saat <em>startup</em>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Tingkat temuan kebocoran baru</strong> dinyatakan sebagai <em>L</em><sub>baru</sub> = (<em>N</em><sub>bocor baru</sub> / <em>N</em><sub>total tube</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur uji: (1) pasang cincin uji dan isi sisi <em>shell</em>; (2) tahan tekanan sesuai prosedur uji; (3) tandai seluruh titik rembesan pada peta <em>tubesheet</em>; dan (4) hitung <em>L</em><sub>baru</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada uji <em>shell</em> terhadap bundel 500 <em>tube</em>, ditemukan 3 <em>tube</em> baru yang merembes pada sambungan rol. Nilai <em>L</em><sub>baru</sub> = (3 / 500) × 100% = 0,60%. Ketiga sambungan segera diperbaiki dan diuji ulang hingga nihil kebocoran.</p>
<p><strong>Latihan:</strong> Apabila pada bundel 400 <em>tube</em> ditemukan 2 <em>tube</em> bocor baru, hitung <em>L</em><sub>baru</sub>. <strong>Kunci:</strong> <em>L</em><sub>baru</sub> = (2 / 400) × 100% = 0,50%.</p>
<h4>Batas Cakupan</h4>
<p>Verifikasi mekanis sederhana pascapembersihan. Tidak membahas prosedur uji helium berpresisi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi verifikasi keselamatan penukar kalor sebelum masuk ke pemantauan keberlanjutan di Bab 13.</p>
</details>

<details>
<summary><h3>D. Evaluasi Tren Efektivitas Pembersihan Antarsiklus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu tim mengenali apakah interval antar-pembersihan makin memendek dari tahun ke tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memantau perubahan durasi siklus operasi bersih (<em>run length</em>) untuk mendeteksi percepatan <em>fouling</em> kronis atau kegagalan kimia air pendingin [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembandingan panjang operasi siklus terkini terhadap rata-rata tiga siklus sebelumnya.</li>
<li>Penurunan <em>run length</em> berturut-turut sering menandakan masalah umpan, kontrol kimia, atau suhu operasi tinggi.</li>
<li>Penyesuaian jadwal pemeliharaan preventif tahunan berdasarkan tren aktual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio retensi siklus operasi</strong> dinyatakan sebagai <em>R</em><sub>run</sub> = (<em>T</em><sub>run,kini</sub> / <em>T</em><sub>run,rata</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur evaluasi: (1) catat durasi operasi antara pembersihan ke pembersihan; (2) hitung rata-rata historis <em>T</em><sub>run,rata</sub>; (3) hitung <em>R</em><sub>run</sub>; dan (4) lakukan investigasi proses bila <em>R</em><sub>run</sub> turun di bawah 80,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Rata-rata durasi operasi bersih sebelumnya adalah 15 bulan. Siklus terakhir hanya bertahan 10,5 bulan sebelum Δ<em>P</em> melewati batas. Nilai <em>R</em><sub>run</sub> = (10,5 / 15,0) × 100% = 70,0%, memicu tinjauan program kimia air pendingin.</p>
<p><strong>Latihan:</strong> Bila rata-rata historis 12 bulan dan siklus terakhir mencapai 10,8 bulan, hitung <em>R</em><sub>run</sub>. <strong>Kunci:</strong> <em>R</em><sub>run</sub> = (10,8 / 12,0) × 100% = 90,0% (masih stabil di atas 80,0%).</p>
<h4>Batas Cakupan</h4>
<p>Pemantauan tren operasional untuk keputusan perawatan. Analisis kimia air mendetail berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan pencegahan jangka panjang pada Bab 12/E dan sistem integrasi data pada Bab 14.</p>
</details>

<details>
<summary><h3>E. Pengendalian Kimia dan Pencegahan Fouling Berulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan langkah proaktif menjaga kecepatan aliran minimum dan kualitas kimia fluida agar siklus pembersihan makin panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi pengaruh kecepatan aliran fluida dan kepatuhan dosis bahan kimia antikerak terhadap penurunan laju <em>fouling</em> [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kecepatan aliran terlalu rendah mempercepat pengendapan partikel padat di dalam <em>tube</em>.</li>
<li>Pemantauan rutin dosis dispersan, biosida, dan pH pada sistem air pendingin.</li>
<li>Keseimbangan antara biaya bahan kimia pencegahan dengan penghematan biaya pembersihan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kecepatan aliran linier dalam tube</strong> dihitung sebagai <em>v</em> = <em>Q</em><sub>v</sub> / <em>A</em><sub>total</sub> (m/s), dengan <em>Q</em><sub>v</sub> laju alir volumetrik dan <em>A</em><sub>total</sub> luas penampang aliran satu lintasan (<em>pass</em>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pengecekan: (1) pastikan aliran tidak turun jauh di bawah batas minimum desain (misalnya 1,0 m/s pada air pendingin); (2) hitung <em>v</em> aktual; dan (3) evaluasi perlunya penyesuaian laju alir atau dosis antikerak.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah penukar kalor memiliki luas penampang aliran satu lintasan <em>A</em><sub>total</sub> = 0,05 m<sup>2</sup> dengan laju alir <em>Q</em><sub>v</sub> = 0,08 m<sup>3</sup>/s. Kecepatan aliran adalah <em>v</em> = 0,08 / 0,05 = 1,60 m/s (aman di atas batas minimum 1,0 m/s).</p>
<p><strong>Latihan:</strong> Bila laju alir turun menjadi 0,04 m<sup>3</sup>/s pada luas yang sama (0,05 m<sup>2</sup>), hitung <em>v</em> dan evaluasi terhadap batas 1,0 m/s. <strong>Kunci:</strong> <em>v</em> = 0,04 / 0,05 = 0,80 m/s; di bawah batas aman 1,0 m/s sehingga rawan pengendapan.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan kecepatan aliran dasar untuk pengendalian <em>fouling</em>. Tidak mencakup perancangan hidrolik jaringan pipa.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian teknis pembersihan Bab 12 dan mengarah ke inspeksi korosi lanjutan pada Bab 13.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 3 — Inspeksi Bundel Tube dan Keputusan Umur Pakai</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggabungan hasil inspeksi tabung dengan analisis biaya penggantian bundel agar keputusan peremajaan penukar kalor tepat waktu.</p>

<details>
<summary><h3>A. Pemetaan Korosi Tabung dengan Eddy Current Testing (ECT)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengulas peran pemeriksaan ECT untuk mengidentifikasi penipisan dinding dan lubang jarum di sepanjang ratusan <em>tube</em> non-feromagnetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan cakupan sampel pemeriksaan ECT dan mengelompokkan hasil pembacaan persentase kehilangan dinding pada bundel <em>tube</em> [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keunggulan ECT untuk inspeksi cepat ratusan <em>tube</em> tembaga, kuningan, atau baja tahan karat.</li>
<li>Pengelompokan keparahan dinding tipis: &lt; 20%, 20%–40%, 40%–60%, dan &gt; 60% kehilangan tebal.</li>
<li>Pemetaan pola kerusakan pada <em>tubesheet</em> untuk mengenali area semburan fluida masuk (<em>impingement zone</em>).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase sampel ECT</strong> dinyatakan sebagai <em>S</em><sub>ect</sub> = (<em>N</em><sub>uji</sub> / <em>N</em><sub>total tube</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemetaan: (1) bersihkan permukaan dalam <em>tube</em> sebelum uji; (2) jalankan uji pada sampel awal (misalnya 25% untuk penukar kalor sehat, hingga 100% bila berisiko tinggi); (3) hitung <em>S</em><sub>ect</sub>; dan (4) buat peta warna <em>tubesheet</em>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah bundel memiliki 320 <em>tube</em> aktif. Pada inspeksi berkala, tim menguji 80 <em>tube</em> secara acak merata di seluruh bundel. Nilai <em>S</em><sub>ect</sub> = (80 / 320) × 100% = 25,0%.</p>
<p><strong>Latihan:</strong> Bila ditemukan indikasi berat sehingga inspeksi diperluas menjadi 240 dari 320 <em>tube</em>, hitung <em>S</em><sub>ect</sub>. <strong>Kunci:</strong> <em>S</em><sub>ect</sub> = (240 / 320) × 100% = 75,0%.</p>
<h4>Batas Cakupan</h4>
<p>Perencanaan cakupan inspeksi ECT pada penukar kalor. Untuk <em>tube</em> baja karbon feromagnetik, gunakan metode <em>Remote Field Testing</em> (RFT) atau IRIS.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti indikasi UDC Bab 11/C dan menyediakan data umur sisa bundel pada Bab 13/B.</p>
</details>

<details>
<summary><h3>B. Proyeksi Sisa Umur Pakai Bundel dan Jadwal Retubing</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu tim merencanakan anggaran pengadaan bundel baru jauh sebelum masa pakai bundel lama berakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkirakan waktu hingga jumlah <em>tube</em> yang melewati batas penipisan kritis melampaui ambang <em>plugging</em> maksimum [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaruh waktu tunggu (<em>lead time</em>) pabrikasi bundel baru yang sering mencapai 6–12 bulan.</li>
<li>Evaluasi berdasarkan laju pertumbuhan <em>tube</em> rusak per siklus inspeksi.</li>
<li>Keputusan pencegahan agar unit tidak berhenti mendadak menunggu pengiriman material.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sisa siklus operasi bundel</strong> dihitung sebagai <em>N</em><sub>siklus</sub> = (<em>N</em><sub>batas plug</sub> − <em>N</em><sub>plug saat ini</sub>) / <em>L</em><sub>rusak/siklus</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur proyeksi: (1) tetapkan batas penyumbatan <em>N</em><sub>batas plug</sub> (misalnya 10% dari total <em>tube</em>); (2) hitung laju penambahan <em>tube</em> rusak per siklus; (3) hitung <em>N</em><sub>siklus</sub>; dan (4) mulai pengadaan bundel bila <em>N</em><sub>siklus</sub> ≤ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Bundel memiliki batas <em>N</em><sub>batas plug</sub> = 40 <em>tube</em>. Saat ini sudah 28 <em>tube</em> yang disumbat, dan laju kerusakan rata-rata 6 <em>tube</em> per siklus. Sisa siklus adalah <em>N</em><sub>siklus</sub> = (40 − 28) / 6 = 12 / 6 = 2,0 siklus.</p>
<p><strong>Latihan:</strong> Apabila <em>N</em><sub>batas plug</sub> = 50, <em>N</em><sub>plug saat ini</sub> = 40, dan laju kerusakan 5 <em>tube</em>/siklus, hitung <em>N</em><sub>siklus</sub>. <strong>Kunci:</strong> <em>N</em><sub>siklus</sub> = (50 − 40) / 5 = 2,0 siklus.</p>
<h4>Batas Cakupan</h4>
<p>Proyeksi linier sederhana untuk perencanaan pengadaan bundel. Tidak mencakup pemodelan probabilistik Weibull.</p>
<h4>Keterkaitan</h4>
<p>Menutup keputusan operasional Kasus 3 dan mengantar pada pembahasan integrasi dokumen dan keputusan di Bab 14.</p>
</details>

<details>
<summary><h3>C. Evaluasi Kelayakan Peningkatan Material (Material Upgrade)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengkaji kapan kenaikan biaya awal material tahan korosi (misalnya baja tahan karat duplex atau titanium) sepadan dengan penghematan umur pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan biaya rata-rata tahunan antara penggantian dengan material serupa (<em>in-kind</em>) versus peningkatan ke paduan tahan korosi [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengurangan frekuensi <em>retubing</em> dan penghentian produksi pada lingkungan air laut atau berklorida tinggi.</li>
<li>Pertimbangan kompatibilitas termal dan risiko korosi galvanik saat mengganti material <em>tube</em> tanpa mengganti <em>tubesheet</em>.</li>
<li>Pemanfaatan pengalaman historis kegagalan bundel lama sebagai justifikasi teknis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Biaya modal tahunan sederhana</strong> dinyatakan sebagai <em>C</em><sub>tahunan</sub> = <em>C</em><sub>bundel</sub> / <em>U</em><sub>pakai</sub> (Rp/tahun).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan cepat: (1) hitung <em>C</em><sub>tahunan</sub> material standar; (2) hitung <em>C</em><sub>tahunan</sub> material upgrade; dan (3) bandingkan selisihnya dengan mempertimbangkan biaya tambahan penghentian operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Bundel baja karbon berbiaya Rp300.000.000 dengan umur pakai 5 tahun memiliki <em>C</em><sub>tahunan</sub> = Rp60.000.000/tahun. Bundel paduan tahan korosi berbiaya Rp540.000.000 dengan umur pakai 12 tahun memiliki <em>C</em><sub>tahunan</sub> = Rp45.000.000/tahun (lebih hemat Rp15.000.000/tahun).</p>
<p><strong>Latihan:</strong> Bila bundel alternatif berbiaya Rp480.000.000 bertahan 10 tahun, hitung <em>C</em><sub>tahunan</sub>-nya. <strong>Kunci:</strong> <em>C</em><sub>tahunan</sub> = Rp480.000.000 / 10 = Rp48.000.000/tahun.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan sederhana tanpa faktor diskonto. Pemodelan <em>Life Cycle Cost</em> terdiskonto penuh dibahas di Buku 43.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan data umur pakai Bab 13/B dan mendukung strategi aset jangka panjang Bab 15.</p>
</details>

<details>
<summary><h3>D. Rekonsiliasi Peta Tubesheet untuk Inspeksi Masa Depan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjaga agar lokasi tepat setiap <em>tube</em> yang disumbat maupun yang mengalami penipisan sedang selalu tercatat konsisten antar-kampanye inspeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan sistem penomoran baris-kolom pada peta <em>tubesheet</em> terverifikasi sehingga pembandingan laju korosi antarperiode akurat [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsistensi titik acuan arah atas/bawah dan sisi saluran masuk (<em>inlet pass</em>).</li>
<li>Penandaan jelas simbol <em>plugged</em>, terdeteksi tipis, dan pernah diuji ECT bersih.</li>
<li>Pengarsipan peta digital dalam format terbuka yang mudah diakses tim inspeksi berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Akurasi rekonsiliasi peta</strong> dinyatakan sebagai <em>A</em><sub>peta</sub> = (<em>N</em><sub>cocok fisik</sub> / <em>N</em><sub>sampel verifikasi</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah validasi: (1) periksa secara acak posisi sumbat fisik pada <em>tubesheet</em> dibandingkan peta digital; (2) koreksi segera jika ditemukan orientasi terbalik; dan (3) hitung <em>A</em><sub>peta</sub> dengan target 100,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Verifikasi dilakukan terhadap 20 posisi sumbat <em>tube</em> di lapangan dibandingkan gambar peta <em>tubesheet</em>. Semua 20 posisi cocok sempurna, sehingga <em>A</em><sub>peta</sub> = (20 / 20) × 100% = 100,0%.</p>
<p><strong>Latihan:</strong> Bila 18 dari 20 posisi cocok dan 2 posisi tercatat tertukar, hitung <em>A</em><sub>peta</sub>. <strong>Kunci:</strong> <em>A</em><sub>peta</sub> = (18 / 20) × 100% = 90,0% (wajib diperbaiki sebelum arsip ditutup).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada ketelitian rekaman peta <em>tubesheet</em>. Tidak membahas teknik pemrograman CAD otomatis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju integrasi dokumen, data, dan keputusan pada Bab 14.</p>
</details>

<details>
<summary><h3>E. Ringkasan Pelajaran Studi Kasus 3 (Penukar Kalor)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum benang merah pengelolaan integritas penukar kalor yang menyatukan kinerja energi, pengendalian kimia, dan keandalan fisik bundel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun indikator gabungan kesehatan penukar kalor yang memadukan status kinerja termal (<em>fouling</em>) dan integritas fisik bundel [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghindari penilaian terpisah antara tim proses (yang hanya melihat suhu) dan tim inspeksi (yang hanya melihat <em>plugging</em>).</li>
<li>Menggabungkan indikator resistansi termal dan status penyumbatan ke dalam satu papan pantau terpadu.</li>
<li>Penentuan prioritas <em>turnaround</em> yang seimbang antara penghematan energi dan pencegahan kebocoran silang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor kesehatan gabungan sederhana</strong> dinyatakan sebagai <em>H</em><sub>hx</sub> = 0,5 × <em>S</em><sub>termal</sub> + 0,5 × <em>S</em><sub>bundel</sub>, dengan masing-masing komponen berskala 0–100.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah sintesis: (1) beri skor kinerja termal <em>S</em><sub>termal</sub> berdasarkan <em>R</em><sub>f</sub>; (2) beri skor fisik <em>S</em><sub>bundel</sub> berdasarkan margin penyumbatan; (3) hitung <em>H</em><sub>hx</sub>; dan (4) tandai unit dengan <em>H</em><sub>hx</sub> &lt; 70 sebagai prioritas tindakan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Penukar kalor memperoleh <em>S</em><sub>termal</sub> = 60 (mulai kotor) dan <em>S</em><sub>bundel</sub> = 90 (sehat). Skor gabungan adalah <em>H</em><sub>hx</sub> = 0,5 × 60 + 0,5 × 90 = 30 + 45 = 75 (cukup aman, jadwalkan pembersihan rutin).</p>
<p><strong>Latihan:</strong> Apabila <em>S</em><sub>termal</sub> = 50 dan <em>S</em><sub>bundel</sub> = 70, hitung <em>H</em><sub>hx</sub> dan tentukan statusnya terhadap batas 70. <strong>Kunci:</strong> <em>H</em><sub>hx</sub> = 0,5 × 50 + 0,5 × 70 = 60; di bawah 70 sehingga masuk prioritas tindakan.</p>
<h4>Batas Cakupan</h4>
<p>Menutup keseluruhan Studi Kasus 3 (Bab 11–13) dan membuka pembahasan integrasi dokumen, data, serta keputusan lintas kasus pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Mengantarkan pembaca menuju integrasi sistem manajemen integritas mekanis pada Bab 14–16.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Integrasi Dokumen, Data, dan Keputusan Manajemen Integritas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketiga studi kasus ke dalam ekosistem informasi terpadu agar bukti inspeksi, analisis risiko, dan keputusan manajemen selalu terhubung utuh.</p>

<details>
<summary><h3>A. Arsitektur Sumber Kebenaran Tunggal (Single Source of Truth)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan cara mencegah duplikasi spreadsheet dan gambar P&amp;ID usang yang sering mengacaukan keputusan integritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur konsistensi rujukan aset antar-sistem utama (IDMS, CMMS, dokumen P&amp;ID, dan perangkat lunak RBI) [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggunaan satu nomor tag unik (*unique asset tag*) sebagai kunci penghubung seluruh sistem.</li>
<li>Pemisahan peran: IDMS menyimpan riwayat inspeksi/ketebalan, CMMS menyimpan jadwal perintah kerja, EDMS menyimpan gambar induk.</li>
<li>Audit tahunan untuk menghapus berkas duplikat yang tidak terkendali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio keselarasan tag aset</strong> dinyatakan sebagai <em>S</em><sub>tag</sub> = (<em>N</em><sub>tag sinkron</sub> / <em>N</em><sub>tag total</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah rekonsiliasi: (1) ekspor daftar tag aktif dari IDMS dan CMMS; (2) cocokkan nomor tag dan status operasi; (3) hitung <em>S</em><sub>tag</sub>; dan (4) selesaikan selisih penamaan sebelum kampanye inspeksi dimulai.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 500 tag aset statis aktif pada P&amp;ID terbaru, 475 tag sudah sinkron identik di IDMS dan CMMS. Nilai <em>S</em><sub>tag</sub> = (475 / 500) × 100% = 95,0%.</p>
<p><strong>Latihan:</strong> Apabila 360 dari 400 tag aset telah sinkron, hitung <em>S</em><sub>tag</sub>. <strong>Kunci:</strong> <em>S</em><sub>tag</sub> = (360 / 400) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Tata kelola informasi aset statis. Tidak membahas pemrograman integrasi API atau arsitektur basis data cloud.</p>
<h4>Keterkaitan</h4>
<p>Mendukung integritas data sejak Bab 1/E dan membuka pengelolaan revisi dokumen pada Bab 14/B.</p>
</details>

<details>
<summary><h3>B. Pengendalian Revisi Dokumen Rekayasa dan Riwayat Keputusan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan setiap rekomendasi FFS, RBI, dan perubahan IOW memiliki jejak versi yang jelas dan dapat diaudit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pengendalian versi dan arsip keputusan rekayasa agar tidak ada tindakan lapangan yang mengacu pada draf lama [S1] [S3].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penomoran revisi resmi, tanggal terbit, tanda tangan penyusun, pemeriksa, dan penyetuju.</li>
<li>Penandaan tegas status <em>Superseded</em> atau <em>Obsolete</em> pada dokumen yang digantikan.</li>
<li>Kewajiban melampirkan alasan teknis singkat untuk setiap perubahan nilai ambang atau jadwal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kepatuhan pengendalian revisi</strong> dinyatakan sebagai <em>K</em><sub>rev</sub> = (<em>N</em><sub>dokumen terkendali</sub> / <em>N</em><sub>sampel audit</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemeriksaan: (1) ambil sampel dokumen FFS/RBI di ruang kerja lapangan dan arsip digital; (2) periksa kesamaan nomor revisi aktif; (3) hitung <em>K</em><sub>rev</sub>; dan (4) tarik segera salinan cetak kedaluwarsa.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Audit mendadak memeriksa 25 berkas cetak laporan inspeksi dan FFS di unit operasi. Sebanyak 22 berkas sesuai dengan revisi digital terbaru, sedangkan 3 berkas sudah usang. Nilai <em>K</em><sub>rev</sub> = (22 / 25) × 100% = 88,0%.</p>
<p><strong>Latihan:</strong> Bila 29 dari 30 dokumen sampel sesuai revisi terbaru, hitung <em>K</em><sub>rev</sub>. <strong>Kunci:</strong> <em>K</em><sub>rev</sub> = (29 / 30) × 100% = 96,7%.</p>
<h4>Batas Cakupan</h4>
<p>Prosedur kendali dokumen integritas internal. Tidak membahas sertifikasi ISO 9001 penuh.</p>
<h4>Keterkaitan</h4>
<p>Menjamin jejak audit untuk seluruh laporan Kasus 1–3.</p>
</details>

<details>
<summary><h3>C. Standarisasi Kode Mekanisme Kerusakan dan Mode Kegagalan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyamakan istilah kerusakan di antara inspektur, operator, dan analis keandalan agar analisis tren lintas tahun akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan taksonomi kode kerusakan baku (seperti CUI, UDC, SCC) pada seluruh laporan inspeksi dan perintah kerja CMMS [S2] [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menghindari catatan bebas yang kabur seperti "pipa bocor" atau "alat bermasalah".</li>
<li>Penggunaan daftar pilihan (*dropdown*) terstandar agar laporan tahunan dapat dikelompokkan otomatis.</li>
<li>Evaluasi mekanisme kerusakan paling sering sebagai dasar alokasi anggaran pencegahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio ketepatan pengkodean</strong> dinyatakan sebagai <em>C</em><sub>kode</sub> = (<em>N</em><sub>terkode baku</sub> / <em>N</em><sub>total temuan</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur verifikasi: (1) tinjau seluruh tiket temuan bulanan; (2) tandai tiket yang memiliki kode kerusakan baku yang tepat; (3) hitung <em>C</em><sub>kode</sub>; dan (4) latih ulang pelapor bila nilai di bawah 90,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dalam satu triwulan tercatat 60 temuan inspeksi aset statis. Sebanyak 54 temuan telah dilengkapi kode baku mekanisme kerusakan, sedangkan 6 hanya berisi teks umum. Nilai <em>C</em><sub>kode</sub> = (54 / 60) × 100% = 90,0%.</p>
<p><strong>Latihan:</strong> Bila 42 dari 50 temuan dilengkapi kode baku, hitung <em>C</em><sub>kode</sub>. <strong>Kunci:</strong> <em>C</em><sub>kode</sub> = (42 / 50) × 100% = 84,0%.</p>
<h4>Batas Cakupan</h4>
<p>Taksonomi kode untuk aset statis. Standar ISO 14224 penuh mencakup mesin berputar dan instrumen.</p>
<h4>Keterkaitan</h4>
<p>Memperbaiki kualitas input dasbor eksekutif pada Bab 14/D.</p>
</details>

<details>
<summary><h3>D. Dasbor Keputusan Manajemen Integritas Berbasis Risiko</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyaring ribuan titik data teknis menjadi ringkasan visual ringkas bagi manajer pabrik dan direksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang komposisi indikator utama (KPI) integritas mekanis yang menampilkan status risiko aktif, temuan lewat jatuh tempo, dan efektivitas IOW [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Indikator utama (*leading*): kepatuhan jadwal inspeksi tepat waktu, penyelesaian tinjauan IOW, dan penutupan rekomendasi RBI.</li>
<li>Indikator hasil (*lagging*): kejadian kebocoran aset statis (*loss of containment*), penundaan perbaikan kritis.</li>
<li>Menghindari penumpukan metrik yang mengaburkan lima risiko terbesar pabrik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kepatuhan jadwal inspeksi tepat waktu</strong> dinyatakan sebagai <em>I</em><sub>tepat</sub> = (<em>N</em><sub>selesai tepat waktu</sub> / <em>N</em><sub>total jatuh tempo</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengelolaan dasbor: (1) perbarui data dari IDMS/CMMS setiap akhir bulan; (2) hitung <em>I</em><sub>tepat</sub>; (3) sorot seluruh item berisiko tinggi yang terlambat; dan (4) bawa ke rapat tinjauan manajemen bulanan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Bulan ini terdapat 40 tugas inspeksi statis yang jatuh tempo. Sebanyak 38 tugas tuntas sebelum batas tanggal, sementara 2 tertunda karena kendala akses. Nilai <em>I</em><sub>tepat</sub> = (38 / 40) × 100% = 95,0%.</p>
<p><strong>Latihan:</strong> Apabila 46 dari 50 tugas selesai tepat waktu, hitung <em>I</em><sub>tepat</sub>. <strong>Kunci:</strong> <em>I</em><sub>tepat</sub> = (46 / 50) × 100% = 92,0%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan KPI manajemen integritas mekanis. Tidak membahas perangkat lunak BI komersial.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan data Kasus 1–3 dengan pengambilan keputusan strategis di Bab 15.</p>
</details>

<details>
<summary><h3>E. Manajemen Penundaan Inspeksi (Deferral Risk Assessment)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan gerbang kontrol ketat apabila inspeksi wajib terpaksa ditunda karena kendala operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan setiap penundaan inspeksi (<em>inspection deferral</em>) memiliki kajian risiko teknis tertulis, batas waktu perpanjangan jelas, dan persetujuan berjenjang [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Larangan menunda inspeksi secara lisan tanpa analisis sisa umur pakai dan laju korosi konservatif.</li>
<li>Syarat mitigasi tambahan selama masa penundaan (misalnya pemantauan IOW ketat atau survei visual lebih sering).</li>
<li>Batas maksimum persentase <em>backlog</em> inspeksi terlambat yang diizinkan manajemen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio penundaan inspeksi</strong> dinyatakan sebagai <em>D</em><sub>def</sub> = (<em>N</em><sub>ditunda resmi</sub> / <em>N</em><sub>total jadwal</sub>) × 100%, dengan ambang peringatan umumnya 5,0%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur kendali: (1) tolak penundaan tanpa dokumen kajian risiko; (2) catat tanggal batas baru yang disetujui; (3) hitung <em>D</em><sub>def</sub> tiap bulan; dan (4) pantau tren penurunan agar penundaan tidak menjadi kebiasaan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 100 jadwal inspeksi tahunan, 4 tugas terpaksa ditunda secara resmi dengan kajian risiko lengkap menuju <em>turnaround</em> berikutnya. Nilai <em>D</em><sub>def</sub> = (4 / 100) × 100% = 4,0% (masih di bawah ambang 5,0%).</p>
<p><strong>Latihan:</strong> Apabila dari 120 jadwal, terdapat 9 penundaan resmi, hitung <em>D</em><sub>def</sub> dan evaluasi terhadap ambang 5,0%. <strong>Kunci:</strong> <em>D</em><sub>def</sub> = (9 / 120) × 100% = 7,5%; melampaui ambang 5,0% sehingga memerlukan perhatian manajemen.</p>
<h4>Batas Cakupan</h4>
<p>Tata kelola penundaan inspeksi statis internal. Tidak menggantikan persyaratan perpanjangan izin regulator pemerintah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi disiplin penjadwalan Bab 3/E dan audit integritas pada Bab 14/F.</p>
</details>

<details>
<summary><h3>F. Audit Integritas Data Lintas Disiplin dan Tindak Lanjut</h3></summary>
<p><strong>Catatan:</strong> Subbab tambahan ini memastikan seluruh rantai data dari lapangan hingga rapat direksi bebas dari selisih atau celah pelacakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan audit berkala atas keutuhan alur dokumen dan data integritas aset statis dari deteksi hingga penutupan keputusan [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan acak (*vertical trace*) satu aset kritis dari P&amp;ID → laporan NDT → perhitungan RBI/FFS → perintah kerja CMMS → berita acara penutupan.</li>
<li>Identifikasi hambatan komunikasi antara tim operasi, pemeliharaan, dan inspeksi.</li>
<li>Pemantauan penutupan temuan audit agar mutu sistem terus meningkat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor kelulusan jejak vertikal</strong> dinyatakan sebagai <em>T</em><sub>vert</sub> = (<em>N</em><sub>aset utuh</sub> / <em>N</em><sub>sampel aset</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah audit: (1) pilih minimal 10 aset kritis secara acak; (2) telusuri kelengkapan seluruh dokumennya secara vertikal; (3) hitung <em>T</em><sub>vert</sub>; dan (4) lakukan perbaikan proses pada mata rantai yang paling sering putus.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Audit memilih 10 aset statis kritis secara acak. Sebanyak 8 aset memiliki rantai bukti lengkap dari P&amp;ID hingga penutupan perbaikan, sedangkan 2 aset kehilangan tautan laporan NDT di CMMS. Nilai <em>T</em><sub>vert</sub> = (8 / 10) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Bila 14 dari 16 aset sampel memiliki jejak vertikal utuh, hitung <em>T</em><sub>vert</sub>. <strong>Kunci:</strong> <em>T</em><sub>vert</sub> = (14 / 16) × 100% = 87,5%.</p>
<h4>Batas Cakupan</h4>
<p>Audit kualitas data integritas internal. Tidak mencakup audit finansial eksternal.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan integrasi informasi Bab 14 dan membuka tata kelola organisasi serta keputusan strategis pada Bab 15.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Tata Kelola Peran, Kompetensi, dan Pengambilan Keputusan Lintas Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti faktor manusia dan pembagian wewenang yang membuat keputusan integritas aset statis cepat, akurat, dan tahan tekanan jadwal produksi.</p>

<details>
<summary><h3>A. Matriks Peran (RACI) antara Inspeksi, Rekayasa, Operasi, dan Pemeliharaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghilangkan tumpang tindih tanggung jawab yang sering memperlambat penanganan temuan kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan peran <em>Responsible</em>, <em>Accountable</em>, <em>Consulted</em>, dan <em>Informed</em> (RACI) pada siklus keputusan integritas aset statis [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip satu <em>Accountable</em> per keputusan utama agar tidak terjadi lempar tanggung jawab.</li>
<li>Pemisahan tegas antara tim pemeriksa (inspeksi) yang menerbitkan rekomendasi teknis dan tim pelaksana (pemeliharaan/operasi).</li>
<li>Kewajiban pelibatan tim rekayasa korosi sebelum perubahan kondisi operasi disetujui.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kejelasan peran</strong> dinyatakan sebagai <em>R</em><sub>raci</sub> = (<em>N</em><sub>keputusan jelas</sub> / <em>N</em><sub>total keputusan</sub>) × 100%, mengukur seberapa banyak titik keputusan penting yang memiliki tepat satu pemilik <em>Accountable</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah validasi RACI: (1) daftar seluruh keputusan utama (RBI, FFS, <em>deferral</em>, MOC, PSSR); (2) periksa kolom <em>Accountable</em> pada setiap baris; dan (3) hitung <em>R</em><sub>raci</sub> dengan target 100,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah matriks memuat 15 keputusan integritas utama. Sebanyak 12 baris memiliki tepat satu pemilik <em>Accountable</em>, sedangkan 3 baris masih mencantumkan dua jabatan sekaligus. Maka <em>R</em><sub>raci</sub> = (12 / 15) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Apabila setelah revisi, 18 dari 18 baris keputusan memiliki tepat satu pemilik <em>Accountable</em>, berapa nilai <em>R</em><sub>raci</sub>? <strong>Kunci:</strong> <em>R</em><sub>raci</sub> = (18 / 18) × 100% = 100,0%.</p>
<h4>Batas Cakupan</h4>
<p>Tata kelola peran lintas fungsi integritas mekanis. Tidak membahas struktur penggajian SDM.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kecepatan siklus keputusan Bab 1/B dan mendukung kesiapan kompetensi pada Bab 15/B.</p>
</details>

<details>
<summary><h3>B. Pengukuran Kesenjangan Kompetensi Inspektur dan Insinyur Integritas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu manajemen memastikan jumlah personel bersertifikat API 510, 570, dan RBI cukup untuk mengelola beban kerja aset pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung indeks kesiapan kompetensi tim integritas terhadap kebutuhan sertifikasi wajib dan beban kerja inspeksi tahunan [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kebutuhan kompetensi berlapis: inspeksi visual/NDT, analisis korosi, pemodelan RBI, dan evaluasi FFS.</li>
<li>Risiko ketergantungan pada satu personel kunci (<em>single point of failure</em>).</li>
<li>Perencanaan pelatihan terarah dan pendampingan teknis bagi insinyur muda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kesiapan sertifikasi</strong> dinyatakan sebagai <em>K</em><sub>sert</sub> = (<em>N</em><sub>aktif bersertifikat</sub> / <em>N</em><sub>kebutuhan minimum</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah evaluasi: (1) tetapkan kebutuhan minimum personel bersertifikat API 510/570; (2) cocokkan dengan sertifikat yang masih berlaku; (3) hitung <em>K</em><sub>sert</sub>; dan (4) jadwalkan pelatihan atau resertifikasi sebelum masa berlaku habis.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah kilang membutuhkan minimal 8 inspektur bersertifikat API 510/570 aktif. Saat ini terdapat 6 inspektur bersertifikat berlaku dan 2 masih menunggu ujian. Maka <em>K</em><sub>sert</sub> = (6 / 8) × 100% = 75,0%.</p>
<p><strong>Latihan:</strong> Apabila kebutuhan minimum 10 personel dan 9 sudah bersertifikat aktif, hitung <em>K</em><sub>sert</sub>. <strong>Kunci:</strong> <em>K</em><sub>sert</sub> = (9 / 10) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi kebutuhan kompetensi internal. Tidak membahas kurikulum ujian sertifikasi API.</p>
<h4>Keterkaitan</h4>
<p>Mendukung validitas persetujuan teknis laporan FFS (Bab 5/E) dan verifikasi las (Bab 9/B).</p>
</details>

<details>
<summary><h3>C. Komunikasi Risiko Teknis ke Manajemen Puncak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu insinyur menerjemahkan istilah teknis seperti <em>RSF</em>, <em>PoF</em>, dan <em>Rf</em> menjadi bahasa dampak keselamatan, waktu, dan biaya yang jelas bagi pengambil keputusan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun ringkasan eksekutif keputusan integritas satu halaman yang memuat masalah, opsi, perbandingan risiko-biaya, dan rekomendasi tegas [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip "rekomendasi di depan": sampaikan keputusan yang diminta beserta tenggat waktu sebelum rincian teknis.</li>
<li>Penyandingan konsekuensi tidak bertindak (<em>do-nothing risk</em>) terhadap biaya mitigasi.</li>
<li>Penggunaan grafik tren sederhana daripada tabel data mentah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio manfaat-biaya mitigasi sederhana</strong> dinyatakan sebagai <em>MBR</em> = Δ<em>Risk</em><sub>$</sub> / <em>C</em><sub>tahunan mitigasi</sub>, untuk menunjukkan nilai pengurangan risiko per rupiah biaya tahunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penyusunan proposal: (1) hitung pengurangan risiko tahunan Δ<em>Risk</em><sub>$</sub>; (2) bagi dengan biaya mitigasi tahunan; (3) cantumkan <em>MBR</em> bersama aspek keselamatan yang tidak dapat dinegosiasikan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah proyek mitigasi korosi pipa berbiaya tahunan Rp100.000.000 mampu menurunkan ekspektasi risiko tahunan sebesar Rp450.000.000. Maka <em>MBR</em> = Rp450.000.000 / Rp100.000.000 = 4,50.</p>
<p><strong>Latihan:</strong> Bila biaya mitigasi tahunan Rp80.000.000 dan penurunan risiko tahunan Rp280.000.000, hitung <em>MBR</em>. <strong>Kunci:</strong> <em>MBR</em> = Rp280.000.000 / Rp80.000.000 = 3,50.</p>
<h4>Batas Cakupan</h4>
<p>Komunikasi bisnis teknis tingkat keputusan pabrik. Tidak membahas laporan tahunan pemegang saham.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani hasil analisis Kasus 1–3 ke pengesahan anggaran di rapat tinjauan manajemen.</p>
</details>

<details>
<summary><h3>D. Mengatasi Tekanan Produksi dan Menjaga Independensi Teknis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan peran etika profesional dan jalur eskalasi ketika target produksi jangka pendek berbenturan dengan batas aman aset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan prosedur eskalasi objektif bagi insinyur integritas saat terdapat penolakan atas rekomendasi penghentian atau perbaikan kritis [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan fakta teknis dari tekanan jadwal komersial.</li>
<li>Kewajiban pendokumentasian tertulis apabila manajemen memilih menerima risiko sementara (<em>risk acceptance</em>).</li>
<li>Ketersediaan jalur eskalasi langsung hingga pimpinan keselamatan atau direksi operasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase temuan kritis tertangani sesuai rekomendasi</strong> dinyatakan sebagai <em>T</em><sub>krit</sub> = (<em>N</em><sub>dieksekusi</sub> / <em>N</em><sub>rekomendasi kritis</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur eskalasi: (1) pastikan rekomendasi berbasis standar API/ASME yang jelas; (2) dokumentasikan risiko jika ditolak; (3) eskalasikan ke tingkat wewenang penerima risiko sesuai kebijakan; dan (4) pantau <em>T</em><sub>krit</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sepanjang tahun tercatat 20 rekomendasi integritas prioritas kritis. Sebanyak 19 dieksekusi sesuai jadwal awal dan 1 ditunda melalui persetujuan tertulis direktur operasi beserta mitigasi tambahan. Rasio eksekusi langsung adalah <em>T</em><sub>krit</sub> = (19 / 20) × 100% = 95,0%.</p>
<p><strong>Latihan:</strong> Bila 16 dari 16 rekomendasi kritis dieksekusi tepat waktu, hitung <em>T</em><sub>krit</sub>. <strong>Kunci:</strong> <em>T</em><sub>krit</sub> = (16 / 16) × 100% = 100,0%.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada independensi keputusan teknis aset statis. Tidak membahas kode etik profesi insinyur secara hukum.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat tata kelola keputusan dan mempersiapkan tinjauan kinerja tahunan pada Bab 15/E.</p>
</details>

<details>
<summary><h3>E. Evaluasi Kematangan Program Integritas Mekanis Tahunan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengukur kemajuan keseluruhan program integritas aset statis pabrik dari pendekatan reaktif menuju proaktif berbasis risiko.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung skor rata-rata kematangan elemen integritas mekanis untuk menetapkan prioritas perbaikan tahun mendatang [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima pilar evaluasi: data aset, RBI, inspeksi NDT, FFS/perbaikan, dan pemantauan IOW.</li>
<li>Penilaian pada skala 1 (reaktif) hingga 5 (teroptimasi secara prediktif).</li>
<li>Fokus peningkatan bertahap pada dua pilar terlemah setiap tahun.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor kematangan rata-rata</strong> dinyatakan sebagai <em>M</em><sub>rata</sub> = (Σ<em>M</em><sub><em>i</em></sub>) / <em>n</em>, dengan <em>n</em> = 5 pilar evaluasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penilaian: (1) nilai kelima pilar dengan bukti audit objektif; (2) hitung <em>M</em><sub>rata</sub>; (3) pilih pilar dengan skor terendah sebagai target proyek tahun berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Hasil evaluasi lima pilar adalah: Data Aset 3,5; RBI 4,0; Inspeksi NDT 4,0; FFS 3,5; dan IOW 3,0. Rata-rata kematangan adalah <em>M</em><sub>rata</sub> = (3,5 + 4,0 + 4,0 + 3,5 + 3,0) / 5 = 18,0 / 5 = 3,60. Fokus tahun depan diarahkan pada penguatan IOW.</p>
<p><strong>Latihan:</strong> Bila pilar IOW naik dari 3,0 menjadi 4,0 (empat pilar lain tetap), hitung <em>M</em><sub>rata</sub> terbaru. <strong>Kunci:</strong> <em>M</em><sub>rata</sub> = (3,5 + 4,0 + 4,0 + 3,5 + 4,0) / 5 = 19,0 / 5 = 3,80.</p>
<h4>Batas Cakupan</h4>
<p>Penilaian kematangan internal tahunan. Tidak menggantikan audit sertifikasi ISO 55001 (dibahas pada Buku 42).</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan tata kelola Bab 15 dan membuka analisis pelajaran lintas kasus pada Bab 16.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Analisis Perbandingan Lintas Kasus dan Pola Kegagalan Berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan temuan inti dari Kasus 1 (CUI pipa), Kasus 2 (kebocoran bejana tekan), dan Kasus 3 (<em>fouling</em> penukar kalor) guna menyingkap pola sistemik yang sama.</p>

<details>
<summary><h3>A. Perbandingan Waktu Deteksi hingga Pemulihan Ketiga Kasus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa perbedaan kecepatan deteksi dan respons sangat menentukan besarnya kerugian operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan durasi tiap tahapan respons (deteksi, evaluasi, perbaikan) lintas ketiga studi kasus untuk menemukan simpul keterlambatan terbesar [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada Kasus CUI, hambatan utama sering berada pada akses perancah dan waktu tunggu pengupasan insulasi.</li>
<li>Pada Kasus bejana tekan, hambatan utama berada pada verifikasi bukti RCA dan pengadaan material khusus.</li>
<li>Pada Kasus penukar kalor, hambatan utama berada pada penjadwalan jendela henti operasi bersama tim produksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Waktu pemulihan rata-rata lintas kasus</strong> dinyatakan sebagai <em>T</em><sub>rata</sub> = (<em>T</em><sub>1</sub> + <em>T</em><sub>2</sub> + <em>T</em><sub>3</sub>) / 3 (dalam hari).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur perbandingan: (1) catat total hari pemulihan masing-masing kasus; (2) hitung <em>T</em><sub>rata</sub>; dan (3) identifikasi tahap paling panjang sebagai sasaran penyederhanaan proses.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Total waktu dari deteksi hingga kembali operasi normal pada Kasus 1 adalah 30 hari, Kasus 2 adalah 45 hari, dan Kasus 3 adalah 15 hari. Rata-ratanya adalah <em>T</em><sub>rata</sub> = (30 + 45 + 15) / 3 = 90 / 3 = 30,0 hari.</p>
<p><strong>Latihan:</strong> Bila pemangkasan birokrasi menurunkan Kasus 2 menjadi 33 hari (Kasus 1 dan 3 tetap), hitung <em>T</em><sub>rata</sub> terbaru. <strong>Kunci:</strong> <em>T</em><sub>rata</sub> = (30 + 33 + 15) / 3 = 78 / 3 = 26,0 hari.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan deskriptif lintas tiga kasus buku ini. Tidak dimaksudkan sebagai tolok ukur universal seluruh industri.</p>
<h4>Keterkaitan</h4>
<p>Menyandingkan kronologi Kasus 1–3 sebelum meninjau pola akar masalah bersama pada Bab 16/B.</p>
</details>

<details>
<summary><h3>B. Pola Akar Masalah Bersama: Data, Komunikasi, dan Perubahan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengidentifikasi benang merah kegagalan sistemik yang muncul di balik masalah fisik yang tampak berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung proporsi temuan yang dipicu oleh faktor lintas kasus (celah data, kegagalan komunikasi, atau perubahan tanpa MOC) [S1] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Silo data antara inspeksi, operasi, dan pemeliharaan membuat sinyal bahaya dini tidak terbaca bersama.</li>
<li>Perubahan kecil di lapangan (suhu, bahan baku, perbaikan jaket insulasi) yang luput dari kajian risiko.</li>
<li>Keterlambatan pembaruan dokumen induk sehingga keputusan merujuk pada asumsi lama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Konsentrasi akar masalah sistemik</strong> dinyatakan sebagai <em>K</em><sub>sis</sub> = (<em>N</em><sub>kasus faktor X</sub> / <em>N</em><sub>total kasus</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis pola: (1) tabulasi faktor penyebab dari seluruh insiden; (2) kelompokkan berdasarkan kategori sistemik; (3) hitung <em>K</em><sub>sis</sub>; dan (4) prioritaskan perbaikan untuk faktor dengan persentase tertinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 20 kasus integritas yang ditinjau dalam 3 tahun, 12 kasus memiliki faktor kontribusi berupa celah kualitas data atau dokumen tidak mutakhir. Maka <em>K</em><sub>sis</sub> = (12 / 20) × 100% = 60,0%.</p>
<p><strong>Latihan:</strong> Apabila 9 dari 18 kasus dipicu perubahan proses tanpa kajian IOW/MOC lengkap, hitung <em>K</em><sub>sis</sub>. <strong>Kunci:</strong> <em>K</em><sub>sis</sub> = (9 / 18) × 100% = 50,0%.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis pola kegagalan manajemen integritas. Tidak membahas analisis statistik multivariat.</p>
<h4>Keterkaitan</h4>
<p>Menguatkan pentingnya integrasi informasi Bab 14 dan tata kelola Bab 15.</p>
</details>

<details>
<summary><h3>C. Evaluasi Proporsi Pencegahan versus Perbaikan Reaktif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengukur apakah anggaran dan jam kerja tim masih terserap oleh perbaikan darurat atau sudah bergeser ke pencegahan terencana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rasio alokasi biaya pemeliharaan proaktif (inspeksi, pencegahan CUI, pembersihan terencana) terhadap total biaya integritas [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pabrik yang matang membelanjakan porsi terbesar pada deteksi dini dan perbaikan terencana.</li>
<li>Dominasi perbaikan darurat menandakan adanya hutang inspeksi (<em>inspection debt</em>).</li>
<li>Pemantauan pergeseran rasio tahun ke tahun sebagai bukti efektivitas program RBI.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio proaktif</strong> dinyatakan sebagai <em>R</em><sub>pro</sub> = (<em>B</em><sub>proaktif</sub> / (<em>B</em><sub>proaktif</sub> + <em>B</em><sub>reaktif</sub>)) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pelacakan: (1) pisahkan pengeluaran tahunan proaktif vs reaktif; (2) hitung <em>R</em><sub>pro</sub>; dan (3) targetkan kenaikan bertahap menuju minimal 70,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Anggaran tahunan integritas unit berjumlah Rp2.000.000.000, terdiri dari Rp1.300.000.000 untuk program proaktif dan Rp700.000.000 untuk perbaikan reaktif. Maka <em>R</em><sub>pro</sub> = (1.300.000.000 / 2.000.000.000) × 100% = 65,0%.</p>
<p><strong>Latihan:</strong> Tahun berikutnya biaya proaktif Rp1.500.000.000 dan reaktif Rp500.000.000. Hitung <em>R</em><sub>pro</sub>. <strong>Kunci:</strong> <em>R</em><sub>pro</sub> = (1.500.000.000 / 2.000.000.000) × 100% = 75,0%.</p>
<h4>Batas Cakupan</h4>
<p>Pengelompokan anggaran sederhana tingkat unit. Akuntansi biaya modal rinci berada pada ranah keuangan perusahaan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi bahan pembenaran investasi digitalisasi pada Bab 17.</p>
</details>

<details>
<summary><h3>D. Prioritas Investasi Mitigasi Berbasis Dampak Terbesar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membantu tim menyusun urutan proyek perbaikan ketika anggaran tahunan terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase penurunan risiko kumulatif yang diperoleh dari pemilihan tiga proyek mitigasi teratas sesuai batas anggaran [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip Pareto: sebagian kecil sirkuit kritis biasanya menyumbang sebagian besar total risiko pabrik.</li>
<li>Pemeringkatan proyek dari pengurangan risiko tertinggi per rupiah investasi.</li>
<li>Penundaan proyek berisiko rendah secara transparan dan terdokumentasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Cakupan reduksi risiko portofolio</strong> dinyatakan sebagai <em>P</em><sub>red</sub> = (ΣΔ<em>Risk</em><sub>terpilih</sub> / <em>Risk</em><sub>total unit</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah seleksi: (1) urutkan seluruh proyek mitigasi menurut Δ<em>Risk</em>; (2) pilih proyek teratas hingga anggaran terpenuhi; dan (3) hitung <em>P</em><sub>red</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Total risiko tahunan unit adalah Rp5.000.000.000. Tiga proyek mitigasi teratas masing-masing memangkas risiko Rp1.500.000.000, Rp1.200.000.000, dan Rp800.000.000 (total Rp3.500.000.000). Maka <em>P</em><sub>red</sub> = (3.500.000.000 / 5.000.000.000) × 100% = 70,0%.</p>
<p><strong>Latihan:</strong> Bila proyek keempat menambahkan reduksi risiko Rp500.000.000, hitung <em>P</em><sub>red</sub> kumulatif. <strong>Kunci:</strong> <em>P</em><sub>red</sub> = (4.000.000.000 / 5.000.000.000) × 100% = 80,0%.</p>
<h4>Batas Cakupan</h4>
<p>Pemeringkatan portofolio sederhana. Optimasi pemrograman linier berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan temuan Kasus 1–3 dengan peta jalan digitalisasi pada Bab 17.</p>
</details>

<details>
<summary><h3>E. Pemanfaatan Daftar Periksa Pembelajaran Lintas Unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah perbandingan kasus menjadi alat pencegahan praktis yang dapat dipakai unit pabrik lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur adopsi daftar periksa kendali integritas hasil pembelajaran ketiga studi kasus di seluruh unit pabrik [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menjadikan temuan CUI, retak nosel, dan <em>fouling</em> sebagai butir periksa rutin tahunan.</li>
<li>Penyesuaian ringan daftar periksa agar sesuai profil fluida tiap unit.</li>
<li>Pelaporan status adopsi pada forum keselamatan proses perusahaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio adopsi pembelajaran</strong> dinyatakan sebagai <em>A</em><sub>belajar</sub> = (<em>N</em><sub>unit menerapkan</sub> / <em>N</em><sub>unit relevan</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penyebaran: (1) terbitkan daftar periksa ringkas 1 halaman; (2) bagikan ke seluruh manajer unit relevan; dan (3) pantau <em>A</em><sub>belajar</sub> hingga seluruh unit menerapkannya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 8 unit produksi relevan yang mengoperasikan pipa berinsulasi dan penukar kalor, 6 unit telah menerapkan daftar periksa gabungan. Maka <em>A</em><sub>belajar</sub> = (6 / 8) × 100% = 75,0%.</p>
<p><strong>Latihan:</strong> Apabila 7 dari 8 unit sudah menerapkan daftar periksa tersebut, hitung <em>A</em><sub>belajar</sub>. <strong>Kunci:</strong> <em>A</em><sub>belajar</sub> = (7 / 8) × 100% = 87,5%.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diseminasi daftar periksa internal. Menyiapkan pembaca menuju pembahasan modernisasi digital di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dan membuka kajian teknologi pemantauan dan digitalisasi pada Bab 17.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Digitalisasi Pemantauan Integritas dan Pengambilan Keputusan Real-Time</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana sensor daring, drone inspeksi, dan analitik tren memperkuat kecepatan deteksi dini pada kasus CUI, bejana tekan, dan penukar kalor.</p>

<details>
<summary><h3>A. Sensor Korosi Daring dan Pemantauan Ketebalan Berkelanjutan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan penerapan probe ER/LPR dan sensor ultrasonik permanen pada titik rawan korosi tinggi yang sulit diakses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi tingkat cakupan pemantauan korosi daring pada sirkuit pipa kritis untuk memperpendek jeda waktu deteksi percepatan korosi [S1] [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sensor ultrasonik nirkabel permanen menghilangkan variasi posisi probe dan kesalahan operator antar-pengukuran.</li>
<li>Pengiriman data otomatis tiap jam atau hari untuk segera mendeteksi lonjakan laju korosi pasca-ekskursi IOW.</li>
<li>Pemilihan lokasi pemasangan selektif pada titik dengan konsekuensi kegagalan tinggi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Cakupan sensor daring kritis</strong> dinyatakan sebagai <em>C</em><sub>sen</sub> = (<em>N</em><sub>titik daring</sub> / <em>N</em><sub>titik kritis prioritas</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah implementasi: (1) identifikasi titik rawan korosi paling kritis dari model RBI; (2) pasang sensor nirkabel pada lokasi teratas; (3) verifikasi kesesuaian data terhadap UT manual; dan (4) hitung <em>C</em><sub>sen</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah unit mengidentifikasi 40 lokasi pipa kritis prioritas tinggi. Pada fase pertama digitalisasi, 14 lokasi telah dipasangi sensor ketebalan ultrasonik daring. Maka <em>C</em><sub>sen</sub> = (14 / 40) × 100% = 35,0%.</p>
<p><strong>Latihan:</strong> Apabila fase kedua menambahkan 10 lokasi lagi (total 24 titik daring), hitung <em>C</em><sub>sen</sub>. <strong>Kunci:</strong> <em>C</em><sub>sen</sub> = (24 / 40) × 100% = 60,0%.</p>
<h4>Batas Cakupan</h4>
<p>Strategi penempatan sensor untuk integritas aset statis. Tidak membahas desain rangkaian elektronik atau protokol jaringan radio nirkabel.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat deteksi dini Kasus 1 (Bab 2) dan pemantauan IOW Kasus 2 (Bab 10).</p>
</details>

<details>
<summary><h3>B. Inspeksi Visual Berbasis Drone dan Pencitraan Termal</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas pemanfaatan wahana nirawak (drone) untuk menjangkau pipa tinggi dan area berinsulasi tanpa memasang perancah penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung efisiensi waktu dan pengurangan paparan kerja ketinggian saat menggunakan drone untuk survei awal kerusakan insulasi [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kamera optik resolusi tinggi menemukan celah <em>jacketing</em> dan bercak karat dari jarak aman.</li>
<li>Kamera termografis (<em>infrared</em>) mendeteksi "titik dingin" atau pola panas tak wajar akibat insulasi basah.</li>
<li>Penurunan kebutuhan jam kerja di ketinggian dan biaya sewa perancah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase penghematan jam perancah</strong> dinyatakan sebagai <em>H</em><sub>scaf</sub> = ((<em>J</em><sub>awal</sub> − <em>J</em><sub>drone</sub>) / <em>J</em><sub>awal</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi manfaat: (1) catat kebutuhan jam kerja perancah metode konvensional (<em>J</em><sub>awal</sub>); (2) catat kebutuhan perancah terarah pasca-skrining drone (<em>J</em><sub>drone</sub>); dan (3) hitung <em>H</em><sub>scaf</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Survei pipa rak atas secara konvensional memerlukan 400 jam kerja pemasangan perancah. Dengan skrining drone terlebih dahulu, perancah hanya dipasang di titik rusak dengan total 140 jam kerja. Maka <em>H</em><sub>scaf</sub> = ((400 − 140) / 400) × 100% = (260 / 400) × 100% = 65,0%.</p>
<p><strong>Latihan:</strong> Bila kebutuhan perancah turun dari 300 jam menjadi 120 jam, hitung <em>H</em><sub>scaf</sub>. <strong>Kunci:</strong> <em>H</em><sub>scaf</sub> = ((300 − 120) / 300) × 100% = 60,0%.</p>
<h4>Batas Cakupan</h4>
<p>Pemanfaatan drone sebagai alat skrining visual integritas. Regulasi izin terbang situs industri berada di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Mendukung efisiensi identifikasi zona rentan CUI pada Bab 2/C.</p>
</details>

<details>
<summary><h3>C. Digital Twin Sederhana untuk Pemantauan Aset Statis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan konsep kembaran digital ringan yang menyatukan model 3D pipa, lokasi TML, dan status risiko terkini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan penautan model 3D terhadap basis data IDMS untuk mempercepat pencarian riwayat inspeksi dan perencanaan <em>turnaround</em> [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Visualisasi kode warna risiko RBI langsung pada tata letak pipa dan bejana 3D.</li>
<li>Pengurangan waktu pencarian gambar isometrik dan riwayat perbaikan oleh insinyur lapangan.</li>
<li>Kewajiban pembaruan model setiap kali terjadi modifikasi fisik (MOC).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio integrasi model 3D</strong> dinyatakan sebagai <em>M</em><sub>3d</sub> = (<em>N</em><sub>aset tertaut</sub> / <em>N</em><sub>aset kritis</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengelolaan kembaran digital: (1) pastikan ID tag 3D identik dengan IDMS; (2) tautkan laporan NDT dan status FFS ke setiap komponen; dan (3) hitung <em>M</em><sub>3d</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah unit memetakan 250 aset statis kritis ke dalam model 3D. Sebanyak 200 aset sudah tertaut aktif dengan data RBI dan TML, sehingga <em>M</em><sub>3d</sub> = (200 / 250) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Bila 225 dari 250 aset sudah tertaut aktif, hitung <em>M</em><sub>3d</sub>. <strong>Kunci:</strong> <em>M</em><sub>3d</sub> = (225 / 250) × 100% = 90,0%.</p>
<h4>Batas Cakupan</h4>
<p>Konsep integrasi visualisasi data aset statis. Tidak membahas perangkat lunak CAD atau pemindaian laser LiDAR secara mendalam.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat keterlacakan sumber kebenaran tunggal pada Bab 14/A.</p>
</details>

<details>
<summary><h3>D. Prediksi Tren Fouling Penukar Kalor Berbasis Data Proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana perhitungan <em>R</em><sub>f</sub> otomatis setiap hari membantu menentukan jendela pembersihan jauh sebelum kapasitas produksi terganggu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memproyeksikan sisa hari menuju batas <em>fouling</em> maksimum menggunakan laju kenaikan <em>R</em><sub>f</sub> linier sederhana [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengambilan data suhu dan laju alir harian secara otomatis dari sejarawan proses (*process historian*).</li>
<li>Pembersihan data derau (*data filtering*) saat unit beroperasi pada beban rendah atau transien.</li>
<li>Peringatan dini saat sisa waktu bersih mendekati batas persiapan pengadaan jasa pembersihan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Sisa hari menuju batas fouling</strong> dinyatakan sebagai <em>t</em><sub>f,sisa</sub> = (<em>R</em><sub>f,batas</sub> − <em>R</em><sub>f,kini</sub>) / <em>v</em><sub>f</sub> (hari), dengan <em>v</em><sub>f</sub> laju kenaikan <em>R</em><sub>f</sub> harian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah prediksi: (1) hitung <em>v</em><sub>f</sub> dari dua pengukuran stabil berjarak Δ<em>t</em> hari; (2) ukur selisih terhadap <em>R</em><sub>f,batas</sub>; dan (3) hitung <em>t</em><sub>f,sisa</sub> untuk menyusun jadwal pembersihan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Pada penukar kalor, <em>R</em><sub>f,batas</sub> = 0,00080 m<sup>2</sup>·K/W dan saat ini <em>R</em><sub>f,kini</sub> = 0,00050 m<sup>2</sup>·K/W. Jika laju kenaikan rata-rata <em>v</em><sub>f</sub> = 0,000005 m<sup>2</sup>·K/(W·hari), maka <em>t</em><sub>f,sisa</sub> = 0,00030 / 0,000005 = 60,0 hari.</p>
<p><strong>Latihan:</strong> Apabila <em>R</em><sub>f,kini</sub> = 0,00060 m<sup>2</sup>·K/W dengan batas dan laju yang sama, hitung <em>t</em><sub>f,sisa</sub>. <strong>Kunci:</strong> <em>t</em><sub>f,sisa</sub> = (0,00080 − 0,00060) / 0,000005 = 0,00020 / 0,000005 = 40,0 hari.</p>
<h4>Batas Cakupan</h4>
<p>Model tren linier sederhana. Algoritma <em>machine learning</em> tidak dibahas dalam buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Kasus 3 (Bab 11–12) dengan sintesis akhir pada Bab 18.</p>
</details>

<details>
<summary><h3>E. Tata Kelola Kualitas Data untuk Analitik Integritas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengingatkan bahwa analitik canggih tetap menghasilkan keputusan keliru apabila data sensor dan inspeksi mengandung bias atau celah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase ketersediaan data sensor yang valid (<em>data uptime</em>) sebagai syarat keandalan sistem pemantauan daring [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identifikasi data hilang, nilai beku (<em>frozen value</em>), dan lompatan tak wajar akibat gangguan baterai atau transmisi.</li>
<li>Pemeliharaan rutin sensor lapangan agar tetap dikalibrasi.</li>
<li>Verifikasi manusia (<em>human-in-the-loop</em>) sebelum sistem analitik memicu perubahan jadwal inspeksi resmi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Ketersediaan data valid</strong> dinyatakan sebagai <em>U</em><sub>data</sub> = (<em>N</em><sub>bacaan valid</sub> / <em>N</em><sub>bacaan terjadwal</sub>) × 100%, dengan ambang andal minimal 95,0%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah kendali: (1) audit jumlah data masuk tiap bulan; (2) buang nilai di luar rentang fisik wajar; (3) hitung <em>U</em><sub>data</sub>; dan (4) lakukan perawatan sensor bila di bawah 95,0%.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah sensor korosi dijadwalkan mengirim 720 pembacaan dalam sebulan (per jam). Tercatat 698 pembacaan valid dan 22 data hilang karena gangguan sinyal. Nilai <em>U</em><sub>data</sub> = (698 / 720) × 100% = 96,9% (memenuhi target 95,0%).</p>
<p><strong>Latihan:</strong> Apabila hanya 648 dari 720 pembacaan yang valid, hitung <em>U</em><sub>data</sub>. <strong>Kunci:</strong> <em>U</em><sub>data</sub> = (648 / 720) × 100% = 90,0% (perlu perbaikan sensor/sinyal).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemantauan mutu data sensor lapangan. Tidak membahas keamanan siber jaringan OT.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi sistem integrasi data Bab 14 dan mengantar menuju sintesis penutup pada Bab 18.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir, Peta Jalan Integritas, dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh prinsip, alur keputusan, dan batas cakupan ketiga studi kasus integritas pabrik proses ke dalam satu peta jalan implementasi berkelanjutan.</p>

<details>
<summary><h3>A. Sintesis Alur Terpadu dari Deteksi hingga Keputusan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menegaskan kesamaan tulang punggung analitik antara CUI pipa, kebocoran bejana tekan, dan <em>fouling</em> penukar kalor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum keterpaduan lima gerbang keputusan integritas (data valid → skrining risiko → verifikasi fisik → evaluasi kelayakan → tindakan sistemik) untuk seluruh aset statis [S1] [S2] [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap keputusan besar wajib didukung jejak data objektif dan dapat ditelusuri ulang.</li>
<li>Peran saling melengkapi antara API RP 580/581 (prioritas risiko), API 579-1 (kelayakan operasi), dan API 510/570 (kode inspeksi/perbaikan).</li>
<li>Pergeseran budaya dari sekadar memperbaiki kebocoran menuju mencegah mekanisme degradasi sejak dini.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Skor keterpaduan lima gerbang</strong> dinyatakan sebagai <em>G</em><sub>utuh</sub> = (<em>N</em><sub>gerbang aktif</sub> / 5) × 100% pada setiap kampanye penanganan aset kritis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji sintesis: (1) periksa keberadaan bukti untuk masing-masing dari 5 gerbang; (2) hitung <em>G</em><sub>utuh</sub>; dan (3) selesaikan gerbang yang belum terpenuhi sebelum penutupan kasus.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah kasus korosi pipa telah menuntaskan validasi data, RBI, NDT, dan evaluasi FFS, namun belum mendokumentasikan pelajaran sistemik lintas unit (4 dari 5 gerbang). Maka <em>G</em><sub>utuh</sub> = (4 / 5) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Apabila kelima gerbang lengkap terdokumentasi pada kasus penukar kalor, berapa nilai <em>G</em><sub>utuh</sub>? <strong>Kunci:</strong> <em>G</em><sub>utuh</sub> = (5 / 5) × 100% = 100,0%.</p>
<h4>Batas Cakupan</h4>
<p>Kerangka sintesis seluruh isi Buku 48. Tidak menggantikan panduan teknis lengkap tiap standar API/ASME.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan seluruh Bab 1–17 sebelum menyusun peta jalan implementasi pada Bab 18/B.</p>
</details>

<details>
<summary><h3>B. Peta Jalan 12 Bulan Penguatan Integritas Pabrik Proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun urutan implementasi realistis selama satu tahun bagi pabrik yang ingin memperkuat manajemen integritas aset statisnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan prioritas kuartalan dari fondasi data aset hingga pengaktifan pemantauan IOW dan evaluasi risiko RBI secara bertahap [S1] [S2].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kuartal 1: pembersihan daftar tag aset statis dan pemetaan zona rentan CUI.</li>
<li>Kuartal 2: pelaksanaan skrining RBI awal dan penyusunan jadwal inspeksi berbasis risiko.</li>
<li>Kuartal 3: standardisasi laporan NDT/FFS dan penguatan alur kerja MOC-IOW.</li>
<li>Kuartal 4: audit jejak vertikal data, tinjauan manajemen, dan penyesuaian rencana tahun berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase pencapaian tonggak tahunan</strong> dinyatakan sebagai <em>T</em><sub>tahun</sub> = (<em>M</em><sub>tuntas</sub> / <em>M</em><sub>target</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pengendalian peta jalan: (1) tetapkan jumlah tonggak terukur tiap kuartal; (2) tinjau pencapaian setiap akhir kuartal; dan (3) hitung <em>T</em><sub>tahun</sub> untuk memantau kecepatan kemajuan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Peta jalan tahunan memuat 16 tonggak utama (4 per kuartal). Hingga akhir Kuartal 3, sebanyak 11 tonggak sudah tuntas. Maka <em>T</em><sub>tahun</sub> = (11 / 16) × 100% = 68,8% (sedikit tertinggal dari target 75,0%).</p>
<p><strong>Latihan:</strong> Apabila pada akhir Kuartal 4 total 15 dari 16 tonggak tuntas, hitung <em>T</em><sub>tahun</sub>. <strong>Kunci:</strong> <em>T</em><sub>tahun</sub> = (15 / 16) × 100% = 93,8%.</p>
<h4>Batas Cakupan</h4>
<p>Rencana implementasi umum untuk pabrik proses skala menengah-besar. Disesuaikan kembali dengan ketersediaan sumber daya masing-masing situs.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan eksekusi praktis dari pelajaran lintas kasus Bab 16.</p>
</details>

<details>
<summary><h3>C. Evaluasi Dampak Penurunan Insiden Kehilangan Kontainmen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengukur hasil akhir program integritas dalam metrik yang paling penting bagi keselamatan proses, yaitu turunnya insiden pelepasan fluida tak terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase penurunan frekuensi kejadian kebocoran aset statis (<em>Loss of Primary Containment</em>/LOPC) setelah penerapan sistem integritas terpadu [S1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemantauan jumlah kejadian kebocoran pipa, bejana tekan, dan penukar kalor per tahun.</li>
<li>Pemisahan kategori insiden besar dan rembesan kecil agar tren peningkatan tetap terlihat jelas.</li>
<li>Kaitan antara penurunan LOPC dan stabilitas operasi pabrik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Persentase penurunan LOPC</strong> dinyatakan sebagai <em>R</em><sub>lopc</sub> = ((<em>L</em><sub>awal</sub> − <em>L</em><sub>akhir</sub>) / <em>L</em><sub>awal</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pengukuran: (1) catat rata-rata jumlah kejadian kebocoran tahunan sebelum program; (2) catat kejadian aktual setelah program berjalan; dan (3) hitung <em>R</em><sub>lopc</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebelum program penguatan integritas, tercatat 8 kejadian kebocoran aset statis per tahun. Dua tahun kemudian jumlah kejadian turun menjadi 2 per tahun. Maka <em>R</em><sub>lopc</sub> = ((8 − 2) / 8) × 100% = (6 / 8) × 100% = 75,0%.</p>
<p><strong>Latihan:</strong> Bila jumlah kejadian turun dari 10 per tahun menjadi 3 per tahun, hitung <em>R</em><sub>lopc</sub>. <strong>Kunci:</strong> <em>R</em><sub>lopc</sub> = ((10 − 3) / 10) × 100% = 70,0%.</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi indikator hasil keselamatan proses tingkat unit. Definisi rinci Tier 1/Tier 2 API RP 754 tidak dibahas penuh.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan manfaat nyata penerapan Kasus 1–3 dan mempertegas batas cakupan pada Bab 18/D.</p>
</details>

<details>
<summary><h3>D. Batas Cakupan Buku 48 terhadap Disiplin Rekayasa Lainnya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memastikan pembaca mengetahui ke mana harus merujuk untuk topik teknis yang berada di luar batas studi kasus aset statis buku ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan secara tegas domain Buku 48 dari analisis kegagalan mesin berputar, perancangan termal penukar kalor, dan sistem manajemen aset ISO 55000 penuh [S1] [S3] [S5].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mesin berputar (getaran bantalan, poros, pompa, turbin) dibahas pada rumpun Analisis Kegagalan Mesin dan FMEA.</li>
<li>Perancangan termal dan perpindahan kalor penukar kalor dari awal dibahas pada rumpun Konversi Energi dan Termofluida.</li>
<li>Tata kelola sistem manajemen aset korporat ISO 55000 dibahas pada Buku 42, sedangkan perhitungan <em>Life Cycle Cost</em> rinci dibahas pada Buku 43.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Rasio kejelasan batas rujukan</strong> dinyatakan sebagai <em>B</em><sub>jelas</sub> = (<em>N</em><sub>topik terpetakan</sub> / <em>N</em><sub>topik berdekatan</sub>) × 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi antarmuka: (1) identifikasi topik yang bersinggungan dengan buku atau rumpun lain; (2) cantumkan rujukan tegas di bagian Batas Cakupan; dan (3) pastikan tidak ada tumpang tindih teori mendalam.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Dari 8 topik berdekatan yang diidentifikasi tim penyusun (termasuk LCC, ISO 55000, dan termodinamika penukar kalor), seluruh 8 topik sudah memiliki rujukan batas eksplisit. Maka <em>B</em><sub>jelas</sub> = (8 / 8) × 100% = 100,0%.</p>
<p><strong>Latihan:</strong> Apabila 6 dari 8 topik berdekatan sudah terpetakan batas rujukannya, hitung <em>B</em><sub>jelas</sub>. <strong>Kunci:</strong> <em>B</em><sub>jelas</sub> = (6 / 8) × 100% = 75,0%.</p>
<h4>Batas Cakupan</h4>
<p>Penegasan akhir ruang lingkup Buku 48: studi kasus integritas aset statis pabrik proses (CUI, bejana tekan, penukar kalor/<em>fouling</em>, integrasi dokumen-data-keputusan).</p>
<h4>Keterkaitan</h4>
<p>Selaras dengan pernyataan Batas Cakupan pada halaman Daftar Bab di awal buku.</p>
</details>

<details>
<summary><h3>E. Arah Perkembangan Masa Depan Integritas Pabrik Proses</h3></summary>
<p><strong>Catatan:</strong> Subbab terakhir ini merangkum tantangan dan peluang ke depan ketika pabrik menghadapi penuaan aset, transisi energi, dan otomatisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi tiga prioritas adaptasi strategis bagi tim integritas pabrik proses dalam lima tahun mendatang: perpanjangan umur aman aset tua, kompatibilitas fluida transisi energi, dan otomatisasi inspeksi [S1] [S2] [S4].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengelolaan aset yang mendekati atau melampaui umur desain awal (<em>life extension</em>) dengan dasar FFS dan IOW kuat.</li>
<li>Evaluasi dampak korosi dan kerapuhan hidrogen apabila unit dialihfungsikan ke bahan baku rendah karbon atau hidrogen.</li>
<li>Kombinasi inspeksi robotik dan analitik data dengan tetap menjaga keputusan akhir oleh insinyur kompeten.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><strong>Kesiapan tinjauan penuaan aset</strong> dinyatakan sebagai <em>K</em><sub>tua</sub> = (<em>N</em><sub>aset tua terkaji</sub> / <em>N</em><sub>aset tua total</sub>) × 100%, untuk aset yang sudah melampaui 80% umur desain awalnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah kesiapan masa depan: (1) tandai seluruh aset statis dengan umur layanan &gt; 80% umur desain; (2) lakukan kajian perpanjangan umur berbasis data inspeksi terkini; dan (3) pantau <em>K</em><sub>tua</sub> setiap tahun.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh:</strong> Sebuah kilang memiliki 50 bejana dan jalur pipa utama yang sudah melampaui 80% umur desain. Sebanyak 40 aset telah memiliki kajian perpanjangan umur tertulis, sehingga <em>K</em><sub>tua</sub> = (40 / 50) × 100% = 80,0%.</p>
<p><strong>Latihan:</strong> Apabila 46 dari 50 aset tua telah selesai dikaji, hitung <em>K</em><sub>tua</sub>. <strong>Kunci:</strong> <em>K</em><sub>tua</sub> = (46 / 50) × 100% = 92,0%.</p>
<h4>Batas Cakupan</h4>
<p>Perspektif strategis penutup Buku 48. Tidak membahas studi kelayakan bisnis konversi kilang hidrogen.</p>
<h4>Keterkaitan</h4>
<p>Menutup keseluruhan Buku 48 dan menyambungkan pembaca ke buku lanjutan dalam seri Manajemen Aset dan Rekayasa Pabrik.</p>
</details>
</details>
