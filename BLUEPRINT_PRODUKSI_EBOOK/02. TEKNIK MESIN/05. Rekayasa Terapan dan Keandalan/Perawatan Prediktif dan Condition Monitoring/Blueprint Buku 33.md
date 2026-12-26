<h1>Getaran untuk Inspeksi: Membaca Mesin dari Goyangan</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Program pemantauan getaran (<em>vibration monitoring program</em>): perancangan inventaris dan kekritisan aset berputar; perbandingan <em>route monitoring</em> versus <em>permanent monitoring</em>; prinsip lokasi titik ukur dan pemasangan transduser (stud/magnet/adhesive) dengan merujuk prosedur rinci ke Buku 40 (Rekayasa Terapan dan Keandalan); pemilihan parameter (<em>displacement</em>, <em>velocity</em>, <em>acceleration</em>); akuisisi sinyal dasar; penerapan operasional ISO 20816 zona A–D (tabel nilai batas zona lengkap dirujuk ke Buku 33 — <em>Sunyi yang Dirancang: Isolasi Getaran, Pengukuran, dan Evaluasi ISO 20816</em> pada Konstruksi dan Perancangan Mekanikal, tidak disalin penuh di sini); <em>trending</em> dan ambang operasional per mesin; konfirmasi cepat dari spektrum dasar (1×/2×/GMF/BPFO/BPFI/BSF/FTF) tanpa teori penuh; <em>follow-up</em> tindakan, pelaporan, audit kematangan, dan integrasi dengan teknologi <em>condition monitoring</em> lain. <strong>Tidak membahas:</strong> teori getaran dan analisis modal penuh (rumpun Getaran Mekanik di Konstruksi dan Perancangan Mekanikal), dinamika rotor <em>turbomachinery</em> (Buku 81 di Konversi Energi dan Termofluida), pemilihan dan kalibrasi instrumen detail (Buku 40), rasionalisasi alarm dan kualitas data skala sistem (Buku 39), serta analisis oli laboratorium (Buku 34).</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
  <li>ISO 20816-1:2016 — <em>Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 1: General guidelines</em>.</li>
  <li>ISO 20816-3:2022 — <em>Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min</em> (menggantikan ISO 10816-3:2009 dan ISO 7919-3:2009).</li>
  <li>ISO 13373-1:2002 — <em>Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures</em>.</li>
  <li>ISO 13373-2:2016 — <em>Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data</em>.</li>
  <li>ISO 13373-3:2015 — <em>Part 3: Guidelines for vibration diagnosis</em>; ISO 13373-5:2020 (<em>fans and blowers</em>); ISO 13373-9:2017 (<em>electric motors</em>).</li>
  <li>ISO 18436-2:2014 — <em>Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 2: Vibration condition monitoring and diagnostics</em>.</li>
  <li>ISO 13372:2012 — <em>Condition monitoring and diagnostics of machines — Vocabulary</em>.</li>
  <li>ISO 21940-11:2016 — <em>Mechanical vibration — Rotor balancing — Part 11: Procedures and tolerances for rotors with rigid behaviour</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Program Inspeksi Getaran dalam Strategi Pemeliharaan Prediktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran inspeksi getaran sebagai tulang punggung pemeliharaan prediktif (PdM) di pabrik industri, membedakannya dari teori getaran mekanik, kalibrasi instrumen, dan teknologi condition monitoring non-getaran.</p>
  <details>
  <summary><h3>A. Posisi inspeksi getaran di antara pemeliharaan reaktif, preventif, dan prediktif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kapan inspeksi getaran lebih efektif dibanding penggantian berbasis jam operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan strategi reaktif, preventif berbasis waktu (PM), dan berbasis kondisi (CBM/PdM) untuk aset berputar.</p>
  <h4>Poin bahasan</h4><p>Kurva P-F untuk mode kegagalan bantalan dan ketidakseimbangan; interval inspeksi optimal terhadap waktu P-F; dampak terhadap downtime tak terencana; batasan pada aset non-kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>P = titik awal cacat terdeteksi; F = kegagalan fungsional; interval P-F ($T_{PF}$, hari/minggu); interval inspeksi ($T_i$, hari); rasio $T_{PF}/T_i \ge 2$ sebagai aturan aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan desain rute: $T_i \le T_{PF}/2$ (sering diambil $T_{PF}/3$ untuk aset kritis agar tersedia dua jendela konfirmasi sebelum F).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kipas industri memiliki $T_{PF} = 45$ hari untuk cacat bantalan gelinding. Dengan target $T_{PF}/T_i = 3$, interval inspeksi $T_i = 45/3 = 15$ hari (setara rute dua mingguan). Latihan: jika pompa sentrifugal kritis hanya memiliki $T_{PF} = 21$ hari, hitung $T_i$ maksimum untuk rasio $2$ dan $3$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penetapan jadwal inspeksi getaran; tidak membahas peta perbandingan seluruh teknologi CM secara umum (dibahas pada Buku 32) maupun analisis oli (Buku 34).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: pemahaman dasar manajemen pemeliharaan; menjadi landasan Bab 2 tentang perancangan inventaris dan klasifikasi kekritisan mesin. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan interval inspeksi bulanan ($30$ hari) secara seragam untuk semua mesin tanpa mempertimbangkan panjang jendela P-F masing-masing mode kegagalan.</p>
  </details>
  <details>
  <summary><h3>B. Batas cakupan buku ini terhadap seri Condition Monitoring dan Getaran Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tumpang tindih dengan buku teori getaran, isolasi, kalibrasi, dan manajemen alarm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pemetaan batas tegas antara inspeksi lapangan, analisis teoretis, serta dukungan instrumen dan sistem alarm.</p>
  <h4>Poin bahasan</h4><p>Hubungan ke Buku 32 (peta CM), Buku 34 (analisis oli), Buku 39 (rasionalisasi alarm dan kualitas data), Buku 40 (pemilihan dan kalibrasi instrumen), serta buku Sunyi yang Dirancang (tabel zona ISO 20816) dan rumpun Getaran Mekanik.</p>
  <h4>Definisi &amp; notasi</h4><p>CM = <em>condition monitoring</em>; CBM = <em>condition-based maintenance</em>; PdM = <em>predictive maintenance</em>; rute inspeksi = jadwal pengambilan data berkala lintas aset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi cakupan sebelum menyusun SOP: (1) pastikan aset termasuk cakupan mesin berputar industri; (2) rujuk tabel zona ke standar/buku acuan; (3) arahkan masalah kalibrasi ke tim instrumen (Buku 40).</p>
  <h4>Contoh &amp; latihan</h4><p>Tim pabrik meminta inspektor getaran mengubah nilai ambang alarm sistem DCS tanpa kajian kualitas data. Langkah tepat: catat temuan getaran, lalu eskalasi perubahan ambang ke pemilik proses rasionalisasi alarm (Buku 39). Latihan: petakan tiga isu lapangan (stud longgar, ambang berbunyi terus, analisis modal pondasi) ke buku rujukan yang benar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin tabel lengkap batas zona ISO 20816 maupun prosedur kalibrasi shaker laboratorium; kedua aspek tersebut dirujuk ke dokumen acuan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.A dan memandu pembaca dalam menggunakan rujukan silang pada Bab 3 sampai Bab 20. Sumber: ISO 13372:2012, Condition monitoring and diagnostics of machines — Vocabulary.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inspektor getaran bertanggung jawab penuh atas perancangan ulang pondasi atau perubahan logika proteksi trip tanpa melibatkan disiplin terkait.</p>
  </details>
  <details>
  <summary><h3>C. Kualifikasi dan pembagian peran personel inspeksi menurut ISO 18436-2</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tugas lapangan dengan kategori kompetensi analis getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tanggung jawab praktis, jam pelatihan, dan pengalaman minimum personel Kategori I hingga IV.</p>
  <h4>Poin bahasan</h4><p>Kategori I (pengumpul data terarah, 30 jam pelatihan, 6 bulan pengalaman); Kategori II (analis, +38 jam, total 68 jam kumulatif menurut ISO 18436-2:2014 Tabel 1, 18 bulan pengalaman); Kategori III (analis senior, 36 bulan); Kategori IV (master, 60 bulan); masa berlaku sertifikat hingga 5 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Cat I–IV = kategori analis getaran sesuai ISO 18436-2:2014; <em>assessment body</em> = lembaga penguji sesuai ISO 18436-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penugasan berbasis risiko: Cat I menjalankan rute <em>portable</em> dan menandai anomali; Cat II memvalidasi spektrum dasar dan keseimbangan satu bidang; Cat III menetapkan pembatasan operasi dan uji penerimaan; Cat IV menangani masalah dinamika rotor kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik dengan 120 mesin putar menugaskan 2 teknisi Cat I untuk pengumpulan data bulanan dan 1 analis Cat II untuk meninjau pengecualian (<em>exception report</em>). Bila 15% titik beranomali, analis hanya memeriksa $120 \times 0{,}15 = 18$ mesin per siklus. Latihan: susun matriks wewenang tanda tangan penghentian mesin antara Cat I, II, dan III.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagian peran inspeksi pabrik; tidak mencakup kurikulum detail ujian sertifikasi lembaga eksternal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar tata kelola pada Bab 18 (pelaporan dan rekomendasi) serta Bab 19 (audit kematangan program). Sumber: ISO 18436-2:2014, Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 2: Vibration condition monitoring and diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Menuntut teknisi Kategori I membuat keputusan <em>shutdown</em> darurat atau menyarankan modifikasi desain rotor tanpa tinjauan analis lebih senior.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi moda kegagalan mekanis yang peka terhadap sinyal getaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jenis kerusakan yang dapat dibaca lebih dini lewat getaran dibanding parameter lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode kegagalan yang memiliki tanda getaran khas sebelum terjadi kerusakan katastropik.</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan (<em>unbalance</em>), ketidaksejajaran poros (<em>misalignment</em>), kelonggaran mekanik (<em>looseness</em>), cacat bantalan gelinding, cacat roda gigi, dan kavitasi pompa; perbandingan keterdeteksian dini terhadap suhu dan arus listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>BPFO/BPFI/BSF/FTF = frekuensi cacat bantalan gelinding; GMF = <em>gear mesh frequency</em>; $1\times$ = frekuensi putar poros ($N/60$ Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pemetaan cepat: (1) identifikasi komponen utama mesin; (2) daftarkan mode kegagalan dominan; (3) tentukan rentang frekuensi yang harus dipantau; (4) tandai mode yang memerlukan analisis oli atau termografi pendamping.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor pompa berputar pada $N = 1500$ r/min sehingga frekuensi putar $f_1 = 1500/60 = 25$ Hz. Ketidakseimbangan dominan muncul pada $25$ Hz, sedangkan cacat roda gigi 20 gigi pada poros ini muncul pada $\text{GMF} = 20 \times 25 = 500$ Hz. Latihan: hitung $f_1$ untuk motor 4-kutub 50 Hz yang berputar pada $1480$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Membahas identifikasi awal mode kegagalan untuk perancangan rute; diagnosis spektral lanjutan diselesaikan pada Bab 11–14.</p>
  <h4>Keterkaitan</h4><p>Menjembatani konsep P-F (Bab 1.A) dengan penentuan titik ukur dan parameter (Bab 4–6). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan getaran saja untuk mendeteksi degradasi aditif oli atau oksidasi isolasi belitan yang belum menimbulkan gaya mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun tujuan terukur dan indikator keberhasilan program inspeksi getaran</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aktivitas inspeksi harian dengan dampak keandalan dan biaya pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan indikator kinerja utama (KPI) teknis dan manajerial yang dapat diaudit tiap kuartal.</p>
  <h4>Poin bahasan</h4><p>Kepatuhan rute (<em>route compliance</em>); tingkat deteksi dini (<em>catch rate</em>); rasio <em>false alarm</em>; waktu respons dari temuan ke <em>work order</em>; penghematan <em>downtime</em> tak terencana.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan rute $R_c = (N_{\text{selesai}} / N_{\text{rencana}}) \times 100\%$; rasio alarm palsu $F_a = N_{\text{palsu}} / N_{\text{total alarm}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target awal program matang: $R_c \ge 95\%$ per bulan; seluruh anomali Zona C/D memiliki nomor <em>work order</em> dalam 24–72 jam sesuai kekritisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bulan Maret, dari $160$ titik ukur terjadwal, $152$ berhasil diukur ($4$ mesin <em>standby</em>, $4$ terlewat tanpa alasan). Kepatuhan rute murni $R_c = (152/160)\times 100\% = 95{,}0\%$, dan kepatuhan terhadap mesin yang beroperasi $152/156 = 97{,}4\%$. Latihan: hitung ulang jika 6 mesin <em>standby</em> dan 148 selesai.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada KPI program getaran lapangan; analisis biaya siklus hidup aset (LCC) teoretis dibahas di buku keandalan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Bab 19 untuk tinjauan berkala dan pembenaran investasi sensor. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan program hanya dari jumlah titik yang diukur tanpa melacak apakah temuan benar-benar dieksekusi sebelum gagal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Klasifikasi Kekritisan Mesin dan Perancangan Inventaris Aset Berputar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mendata mesin berputar, mengelompokkannya berdasarkan dampak produksi dan keselamatan, serta memilih mesin yang masuk rute berkala atau pemantauan kontinu.</p>
  <details>
  <summary><h3>A. Pengumpulan data teknis inti pada kartu identitas aset berputar</h3></summary>
  <p><strong>Catatan:</strong> Membangun basis data mesin yang cukup untuk analisis getaran tanpa kesalahan identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat parameter konstruksi wajib sebelum melakukan pengambilan data pertama.</p>
  <h4>Poin bahasan</h4><p>Daya nominal (kW), kecepatan putar ($N$, r/min), jenis bantalan (gelinding atau jurnal), kode bantalan, jumlah gigi/sudu/bilah, jenis kopling, serta kelas kekakuan pondasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$P$ = daya nominal (kW); $H$ = tinggi sumbu poros motor listrik (mm); $N$ = kecepatan putar (r/min); $Z$ = jumlah gigi roda gigi atau sudu impeler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa <em>asset walkdown</em>: (1) foto <em>nameplate</em>; (2) verifikasi jenis bantalan di manual OEM; (3) identifikasi akses aman titik ukur; (4) catat kecepatan variabel (VFD) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 250 kW dengan tinggi poros $H = 280$ mm termasuk mesin Grup 2 pada klasifikasi mesin industri daya $15$–$300$ kW (bukan Grup 1). Latihan: klasifikasikan motor $355$ kW ($H = 355$ mm) dan pompa $18{,}5$ kW pada $2950$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup data fisik relevan untuk pemantauan getaran; tidak mencakup data finansial penyusutan atau pajak aset.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ruang lingkup Bab 1 dan menjadi masukan langsung ke penentuan titik ukur (Bab 4) serta acuan grup mesin ISO 20816-3 (Bab 7). Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan jumlah sudu atau kode bantalan sehingga analis tidak bisa memverifikasi frekuensi puncak saat muncul anomali.</p>
  </details>
  <details>
  <summary><h3>B. Penilaian kekritisan aset dengan matriks risiko keselamatan, lingkungan, dan produksi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan prioritas sumber daya inspeksi agar tidak habis pada mesin berisiko rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan skoring terstruktur untuk menetapkan kelas kekritisan A (kritis), B (esensial), dan C (umum).</p>
  <h4>Poin bahasan</h4><p>Bobot keselamatan dan lingkungan (HSE), kehilangan produksi per jam, waktu tunggu suku cadang, redundansi (<em>100% standby</em> atau tunggal), serta riwayat kegagalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kekritisan $C = w_{\text{HSE}} S_{\text{HSE}} + w_{\text{prod}} S_{\text{prod}} + w_{\text{biaya}} S_{\text{biaya}}$ dengan jumlah bobot $\sum w = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan <em>override</em>: aset dengan skor keselamatan maksimum langsung masuk Kelas A tanpa memandang redundansi atau biaya perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan bobot $(0{,}4; 0{,}4; 0{,}2)$ dan skala 1–5, kompresor tunggal berisiko bocor gas mendapat $(5, 5, 4)$ sehingga $C = 0{,}4(5)+0{,}4(5)+0{,}2(4) = 4{,}8$ (Kelas A). Pompa air utilitas dengan cadangan mendapat $(1, 2, 1)$ sehingga $C = 1{,}4$ (Kelas C). Latihan: hitung $C$ untuk kipas boiler tunggal bernilai $(3, 4, 3)$.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemeringkatan aset untuk kebutuhan rute getaran; kajian HAZOP/SIL penuh berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pemilihan <em>route</em> vs <em>permanent monitoring</em> pada Bab 3. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi inspeksi pompa cadangan 100% dengan pompa tunggal kritis sehingga beban kerja analis membengkak tanpa manfaat risiko.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali kondisi operasi tunak dan beban yang memengaruhi keterulangan data</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap pembacaan getaran dapat dibandingkan secara adil lintas waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jendela kondisi operasi standar (beban, kecepatan, suhu) saat data direkam.</p>
  <h4>Poin bahasan</h4><p>Pengaruh beban proses (misalnya aliran pompa 50% vs 100%), kecepatan VFD, suhu tunak termal setelah <em>start-up</em>, dan getaran latar belakang dari mesin tetangga.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta N/N$ = variasi kecepatan relatif; kondisi tunak termal tercapai saat laju perubahan suhu rumah bantalan $< 1\,^\circ\text{C}$ per 10 menit (kriteria praktis lapangan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat di setiap kunjungan: persen beban/arus motor, r/min aktual, tekanan isap/buang, dan status mesin tetangga yang berpotensi menularkan getaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas VFD diukur pada $1200$ r/min minggu lalu dan $1480$ r/min minggu ini. Karena gaya sentrifugal ketidakseimbangan sebanding dengan $N^2$, rasio gaya naik sebesar $(1480/1200)^2 = 1{,}52\times$. Latihan: hitung rasio gaya jika kecepatan turun dari $1500$ ke $1000$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Membahas kendali kondisi pengukuran untuk perbandingan tren; analisis koreksi sinyal kompleks pada kecepatan sangat berubah merujuk ke ISO 13373-2.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum mengevaluasi kenaikan tren pada Bab 9. Sumber: ISO 20816-1:2016, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 1: General guidelines.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan data mesin yang baru dinyalakan 5 menit (dingin) dengan data bulan lalu pada suhu kerja penuh (panas).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan penamaan titik ukur dan kodifikasi lokasi yang konsisten</h3></summary>
  <p><strong>Catatan:</strong> Menghindari tertukarnya data antara sisi kopling dan sisi non-kopling atau arah radial-aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sistem penamaan titik ukur (<em>measurement point ID</em>) yang baku di perangkat lunak CM.</p>
  <h4>Poin bahasan</h4><p>Penomoran berurutan dari ujung penggerak (<em>motor non-drive end</em> = 1, <em>motor drive end</em> = 2, <em>driven drive end</em> = 3, <em>driven non-drive end</em> = 4) dan kode arah H (horizontal), V (vertikal), A (aksial).</p>
  <h4>Definisi &amp; notasi</h4><p>Format baku contoh: `PMP-101A-2H` (aset Pompa 101A, bantalan motor sisi kopling, arah horizontal); `1V`, `2A`, `3H`, `4V`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit database: (1) pastikan penomoran konsisten mengikuti arah aliran daya; (2) tempelkan label permanen tahan panas/oli di dekat titik ukur; (3) sertakan foto lokasi di aplikasi rute.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangkaian motor-kopling-pompa dua bantalan, terdapat $4$ rumah bantalan. Jika masing-masing diukur H dan V, ditambah A pada minimal $2$ bantalan (sisi dorong/kopling), total ada $4\times 2 + 2 = 10$ titik ukur. Latihan: hitung titik ukur untuk motor-<em>gearbox</em>-kompresor dengan 6 bantalan dan arah A di 3 bantalan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penamaan lokasi fisik untuk pengumpulan rute; tata kelola arsitektur server basis data dijelaskan pada Buku 39.</p>
  <h4>Keterkaitan</h4><p>Memastikan konsistensi data sebelum diunduh dari alat pengumpul data portabel (Bab 3). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nomor titik atau arah sensor di tengah tahun sehingga riwayat tren patah dan memicu peringatan palsu.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi getaran latar belakang (background vibration) pada mesin diam</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembacaan tinggi berasal dari mesin yang diperiksa, bukan getaran pipa atau mesin sebelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur getaran saat mesin target mati (<em>off</em>) dan membandingkannya dengan kondisi hidup (<em>on</em>).</p>
  <h4>Poin bahasan</h4><p>Aturan 25% latar belakang terhadap getaran operasi atau batas zona B/C; koreksi kuadrat akar apabila latar belakang melampaui ambang namun masih dapat dipisahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $V_{\text{bg}}$ signifikan (sekitar 25%–50% dari $V_{\text{ukur}}$): $V_{\text{mesin}} = \sqrt{V_{\text{ukur}}^2 - V_{\text{bg}}^2}$. Jika $V_{\text{bg}}$ terlalu dominan, pemisahan skalar tidak valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lapangan: (1) ukur saat mesin berhenti namun lingkungan sekitar beroperasi normal; (2) jika $V_{\text{bg}} > 0{,}25 V_{\text{ukur}}$, terapkan rumus koreksi atau selidiki sumber luar; (3) dokumentasikan di catatan titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa menunjukkan $V_{\text{ukur}} = 3{,}2$ mm/s RMS saat beroperasi, dan $V_{\text{bg}} = 1{,}2$ mm/s RMS saat mati (rasio $1{,}2/3{,}2 = 37{,}5\% > 25\%$). Maka $V_{\text{mesin}} = \sqrt{3{,}2^2 - 1{,}2^2} = \sqrt{10{,}24 - 1{,}44} = \sqrt{8{,}80} \approx 2{,}97$ mm/s RMS. Latihan: hitung $V_{\text{mesin}}$ jika $V_{\text{ukur}} = 4{,}0$ dan $V_{\text{bg}} = 1{,}5$ mm/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk evaluasi RMS energi total yang tidak saling koheren fase; tidak menggantikan analisis fasa lintas mesin.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan Bab 7 (evaluasi zona keparahan) dan Bab 5 (validasi arah pemasangan). Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar pompa karena angka RMS melampaui ambang padahal getaran berasal dari mesin pemecah batu di sebelahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Route Monitoring versus Permanent Monitoring: Pilihan Arsitektur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pengumpulan data portabel berkala (route-based) dengan sistem pemantauan kontinu terpasang permanen (online/permanent) dari sisi teknis, risiko kegagalan, dan kelayakan biaya.</p>
  <details>
  <summary><h3>A. Karakteristik dan keunggulan route-based monitoring portabel</h3></summary>
  <p><strong>Catatan:</strong> Memahami kapan pengumpulan data berkala dengan alat genggam adalah pilihan paling efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi fleksibilitas, cakupan aset luas, dan sentuhan inspeksi panca indra saat teknisi berada di lapangan.</p>
  <h4>Poin bahasan</h4><p>Biaya awal per mesin rendah; fleksibilitas memindahkan satu instrumen ke ratusan aset; kemampuan tambahan mencatat suara, bau, kebocoran oli, dan kelonggaran baut visual saat berada di lokasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas rute $N_{\text{hari}} = T_{\text{efektif}} / (t_{\text{jalan}} + t_{\text{ukur}})$ di mana $t_{\text{ukur}}$ mencakup waktu pemasangan, stabilisasi, dan akuisisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip optimasi rute: kelompokkan mesin berdasarkan area pabrik/lantai untuk menekan waktu tempuh berjalan, dan jadwalkan pengukuran pada jam beban puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam shift $6{,}5$ jam efektif ($390$ menit), jika rata-rata waktu jalan dan ukur satu mesin (4 bantalan) adalah $6{,}5$ menit, seorang teknisi mampu mengukur $390/6{,}5 = 60$ mesin per hari. Latihan: berapa hari kerja untuk merutekan $210$ mesin jika efisiensi turun menjadi $5{,}5$ jam/hari?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada strategi rute lapangan; tidak membahas spesifikasi elektronik internal <em>data collector</em> (Buku 40).</p>
  <h4>Keterkaitan</h4><p>Menerapkan klasifikasi kekritisan dari Bab 2 untuk menyaring mesin Kelas B dan sebagian Kelas A yang cocok dirutekan. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Merutekan terlalu banyak titik per mesin dalam satu hari sehingga teknisi terburu-buru dan mengabaikan stabilisasi sensor.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik dan justifikasi permanent/online monitoring</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kondisi teknis dan keselamatan yang mewajibkan sensor terpasang tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mesin yang memerlukan pemantauan kontinu dan proteksi otomatis waktu nyata.</p>
  <h4>Poin bahasan</h4><p>Kegagalan mendadak cepat ($T_{PF}$ jam hingga beberapa hari); lokasi berbahaya/sulit dijangkau (area radiasi, menara pendingin tinggi, suhu ekstrem, zona gas beracun); beban dan kecepatan sangat fluktuatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan <em>continuous</em> = akuisisi dan pembaruan tren terus-menerus; proteksi = pemicu <em>trip</em> otomatis ketika ambang bahaya terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria wajib <em>permanent</em>: (1) kerugian <em>downtime</em> sangat tinggi; (2) risiko keselamatan nyawa; (3) akses fisik dibatasi saat mesin jalan; (4) dinamika transien cepat saat <em>start-up</em>/<em>coast-down</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin uap 25 MW mengalami kerugian produksi sebesar Rp120 juta per jam saat berhenti tak terencana, sementara $T_{PF}$ kegagalan bantalannya bisa sesingkat 2 jam. Rute bulanan ($720$ jam) memiliki rasio $T_{PF}/T_i = 0{,}003$, sehingga pemantauan permanen menjadi wajib. Latihan: identifikasi 2 aset di pabrik umum yang berlokasi sulit dijangkau.</p>
  <h4>Batas Cakupan</h4><p>Membahas keputusan arsitektur pemantauan; tidak membahas konfigurasi kabel jaringan DCS/PLC atau desain logika trip rinci (lihat API/Buku 39).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembandingan terhadap <em>route</em> pada Bab 3.A dan dilanjutkan dengan model hibrida pada Bab 3.C. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Memasang sistem <em>online</em> berbiaya tinggi tanpa menugaskan analis yang rutin meninjau tren atau merespons alarm sistem.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur hibrida dan pemantauan nirkabel (wireless vibration sensors)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rute manual dan sensor nirkabel untuk menjangkau mesin menengah secara ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan posisi sensor nirkabel bertenaga baterai dalam menutup celah antara rute bulanan dan sistem kabel permanen.</p>
  <h4>Poin bahasan</h4><p>Frekuensi bangun tidur (<em>wake-up interval</em>), daya tahan baterai, rentang frekuensi maksimum (sering lebih terbatas pada model hemat daya), dan risiko kehilangan paket sinyal di area logam padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi daya rata-rata dipengaruhi oleh rasio aktif $D = t_{\text{aktif}}/T_{\text{bangun}}$; makin rapat interval pengiriman spektrum penuh, makin pendek umur baterai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penempatan: (1) gunakan sensor nirkabel untuk mesin kelas menengah di area panas/tinggi; (2) verifikasi sinyal RF di sekitar dinding beton/pipa baja; (3) lakukan verifikasi spektrum portabel jika sensor nirkabel memberi sinyal naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sensor nirkabel mengonsumsi $0{,}2$ mA rata-rata dengan kapasitas baterai efektif $4000$ mAh (setelah faktor penurunan suhu 20%), estimasi umur pakai = $4000/0{,}2 = 20000$ jam $\approx 2{,}28$ tahun. Latihan: hitung umur baterai jika konsumsi naik menjadi $0{,}35$ mA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan merek dagang sensor nirkabel; membahas prinsip pemilihan arsitektur secara netral.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3.A–3.B dengan rencana optimasi rute pada Bab 19. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensor nirkabel murah ber-<em>sampling</em> rendah dapat menangkap frekuensi harmonik tinggi cacat bantalan gelinding tahap awal.</p>
  </details>
  <details>
  <summary><h3>D. Analisis perbandingan biaya dan titik impas (route vs permanent)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan dasar kuantitatif untuk pengajuan anggaran program pemantauan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan belanja modal awal (CAPEX) dan biaya operasi tahunan (OPEX) selama umur pakai 5–10 tahun.</p>
  <h4>Poin bahasan</h4><p>Biaya tenaga kerja rute, perjalanan, lisensi perangkat lunak, investasi sensor/kabel/modul I/O, serta biaya kalibrasi berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya 5 tahun: $TC_5 = C_{\text{awal}} + 5 \times C_{\text{tahun}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel arus kas sederhana per kelas aset; bandingkan terhadap ekspektasi penurunan biaya perbaikan darurat hanya dengan data historis yang realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem rute membutuhkan alat awal Rp250 juta dan OPEX tenaga kerja khusus untuk kelompok 50 mesin sebesar Rp60 juta/tahun ($TC_5 = 550$ juta). Sistem <em>online</em> murah untuk 50 mesin (rata-rata Rp12 juta/mesin terpasang = Rp600 juta) dan OPEX pemeliharaan sistem Rp30 juta/tahun ($TC_5 = 750$ juta). Secara biaya murni rute lebih hemat, kecuali 1 kejadian <em>downtime</em> terhindari bernilai $> \text{Rp}200$ juta. Latihan: hitung titik impas jika OPEX rute naik menjadi Rp110 juta/tahun.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan perbandingan biaya tingkat keputusan teknis pemantauan; tidak menggantikan analisis NPV/IRR departemen keuangan.</p>
  <h4>Keterkaitan</h4><p>Berperan langsung saat menyusun proposal peningkatan cakupan aset pada Bab 20. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya instalasi kabel tahan ledakan (<em>explosion-proof</em>), <em>junction box</em>, dan pemeliharaan baterai saat menganggarkan sistem permanen.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan interval pemantauan awal dan penyesuaian adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan frekuensi kunjungan yang berubah mengikuti kondisi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah mesin sehat dari rute bulanan biasa menjadi pemantauan mingguan atau harian saat memasuki Zona C.</p>
  <h4>Poin bahasan</h4><p>Interval normal (bulanan/dwimingguan), interval siaga (<em>watch list</em>: mingguan), dan interval krisis (harian/pemantauan sementara).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor percepatan $k$: $T_{i,\text{baru}} = T_{i,\text{normal}} / k$, dengan $k = 2$–$4$ ketika tren naik $> 25\%$ batas Zona B/C atau masuk Zona C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan <em>dynamic routing</em>: begitu mesin melintasi ambang <em>Alert</em>, otomatis pindahkan ke daftar pantau mingguan hingga perbaikan dilaksanakan dan baseline baru diverifikasi pasca-perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa air pendingin biasanya diukur tiap $30$ hari. Setelah nilai getaran naik dari $2{,}0$ menjadi $3{,}4$ mm/s (melewati ambang peringatan), interval dipangkas dengan $k = 4$ menjadi $30/4 \approx 7$ hari (mingguan) sampai perbaikan terjadwal. Latihan: jika pompa kembali ke $1{,}8$ mm/s stabil selama 3 kali ukur berurutan, berapa interval yang disarankan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan ulang otomatis di perangkat lunak CMMS (dibahas sebagai antarmuka laporan di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan arsitektur (Bab 3) dengan manajemen ambang peringatan (Bab 8–9). Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Tetap memantau mesin Zona C sebulan sekali sambil menunggu jadwal <em>overhaul</em> tahunan tanpa memverifikasi laju perburukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Prinsip Lokasi Titik Ukur dan Pemasangan Transduser di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan praktik pemasangan sensor di rumah bantalan (mengacu ke Buku 40 untuk spesifikasi teknis pemasangan) serta pemilihan arah dan posisi ukur agar sinyal tidak terdistorsi.</p>
  <details>
  <summary><h3>A. Memilih rumah bantalan dan zona beban sebagai titik ukur utama</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan sensor pada jalur transmisi gaya paling langsung dari rotor ke pondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penutup kipas tipis, penutup sabuk, atau sirip pendingin yang tidak kaku.</p>
  <h4>Poin bahasan</h4><p>Rumah bantalan (<em>bearing housing</em>), zona beban gravitasi atau gaya dorong radial, dan jalur beban langsung dari bantalan ke rangka mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur kaku = lintasan dengan impedansi mekanik rendah dari cincin luar bantalan menuju permukaan ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga cek fisik sebelum menempel sensor: (1) pastikan berada tepat di atas dinding rumah bantalan (bukan pada <em>end bell</em> tipis); (2) pastikan bebas dari celah sambungan baut; (3) catat jika hanya satu sisi yang dapat diakses aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur pada penutup kipas motor dapat memperbesar resonansi pelat tipis hingga 3–5 kali dibanding nilai pada rumah bantalan. Bila rumah bantalan menunjukkan $2{,}1$ mm/s namun penutup kipas $8{,}5$ mm/s, gunakan $2{,}1$ mm/s untuk penilaian ISO 20816-3. Latihan: jelaskan risiko jika transduser dipasang di atas selang pelumas fleksibel.</p>
  <h4>Batas Cakupan</h4><p>Prinsip lokasi fisik; detail mekanik pembuatan lubang ulir <em>stud</em> dan lem <em>epoxy</em> dirujuk ke Buku 40.</p>
  <h4>Keterkaitan</h4><p>Meneruskan daftar ID titik ukur dari Bab 2.D. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan magnet pada bagian rumah motor yang memiliki sirip pendingin tidak rata sehingga sinyal berdering palsu.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi arah pengukuran triaksial: Horizontal, Vertikal, dan Aksial</h3></summary>
  <p><strong>Catatan:</strong> Memahami informasi diagnostik unik yang dibawa setiap sumbu pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kombinasi arah minimum yang wajib direkam pada mesin horizontal dan vertikal.</p>
  <h4>Poin bahasan</h4><p>Horizontal (umumnya kekakuan lebih rendah, peka ketidakseimbangan); Vertikal (kekakuan pondasi tinggi, peka kelonggaran dasar); Aksial (peka ketidaksejajaran sudut dan dorongan aksial).</p>
  <h4>Definisi &amp; notasi</h4><p>H = radial horizontal; V = radial vertikal; A = sejajar sumbu poros. Pada mesin vertikal, gunakan dua sumbu radial tegak lurus ($X, Y$) dan satu sumbu aksial ($Z$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: ukur H, V, dan A pada minimal satu bantalan utama per ujung mesin (terutama dekat kopling atau bantalan dorong); gunakan sensor triaksial hanya bila orientasi sumbu terkunci konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin horizontal berputar menunjukkan $H = 5{,}8$ mm/s, $V = 2{,}1$ mm/s, dan $A = 1{,}4$ mm/s, dominasi arah horizontal konsisten dengan ketidakseimbangan atau kekakuan lateral rendah. Sebaliknya, $A = 5{,}5$ mm/s yang melebihi $H$ dan $V$ mengarah kuat ke dugaan ketidaksejajaran poros. Latihan: identifikasi arah yang paling kritis pada pompa dorong aksial tinggi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arah pengukuran rumah bantalan; getaran relatif poros dengan <em>proximity probe</em> dibahas ringkas di Bab 7.E.</p>
  <h4>Keterkaitan</h4><p>Mendukung diagnosis pola arah pada Bab 11–12. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengukur arah radial hanya dari satu sisi dan melewatkan arah aksial pada mesin berkopling kaku.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan pengaruh metode pemasangan (stud, adhesive, magnet, probe tangan) terhadap respons frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bagaimana kekakuan sambungan membatasi frekuensi atas sinyal yang tepercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pemasangan praktis di lapangan sesuai target frekuensi analisis (merujuk Buku 40 untuk prosedur pemasangan detail).</p>
  <h4>Poin bahasan</h4><p>Pemasangan ulir <em>stud</em> (rentang frekuensi tertinggi); lem tipis/<em>adhesive pad</em>; magnet datar/dua kaki (batas menengah, rentan permukaan lengkung); <em>stinger/hand-held probe</em> (batas paling rendah, hanya untuk pengecekan cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{max,guna}}$ = batas frekuensi atas dengan kesalahan amplitudo umumnya $< 10\%$–$30\%$ (bergantung pada kekakuan kontak dan massa sensor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memilih metode: (1) pastikan cat tebal, karat, atau minyak sudah dibersihkan; (2) cocokkan ukuran magnet dengan radius kelengkungan rumah bantalan; (3) jangan gunakan <em>hand-held probe</em> untuk tren cacat bantalan tahap awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai gambaran praktis, <em>stud mount</em> dapat mempertahankan respons datar hingga $> 10$ kHz, sedangkan <em>hand-held probe</em> mulai terdistorsi di atas $\sim 500$–$1000$ Hz. Bila BPFO bantalan muncul di $2400$ Hz, probe tangan berisiko melewatkan atau melemahkan sinyal tersebut. Latihan: pilih metode pemasangan untuk rute deteksi dini bantalan gelinding pada kotak roda gigi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat torsi pengencangan spesifik baut atau prosedur kimia pembersihan permukaan lem (milik Buku 40).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat kualitas sinyal sebelum masuk ke pemilihan akselerometer dan parameter (Bab 5–6). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan magnet di atas lapisan cat tebal 1 mm sehingga meredam frekuensi tinggi di atas 1 kHz dan membuat cacat bantalan tidak terlihat.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga keterulangan posisi melalui penandaan fisik dan target pad</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan variasi pembacaan akibat teknisi menempel sensor di posisi berbeda tiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tanda lokasi baku (<em>mounting pad</em> atau cat penanda tahan minyak).</p>
  <h4>Poin bahasan</h4><p>Keping target baja datar (<em>target pad</em>) yang dilem/dilas ringan, titik cat melingkar berdiameter sesuai basis magnet, dan kode nomor sesuai database rute.</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi posisi $10$–$20$ mm pada rumah bantalan cor tipis dapat mengubah pembacaan frekuensi tinggi hingga $> 30\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi posisi datar bebas rongga; (2) pasang <em>target pad</em> untuk permukaan melengkung/cat tebal; (3) dokumentasikan dengan foto dari sudut standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua teknisi berbeda yang mengukur rumah bantalan yang sama tanpa tanda, selisih pembacaan akselerasi RMS tercatat $0{,}8$ g vs $1{,}4$ g (variasi $+75\%$). Setelah <em>target pad</em> dipasang, selisih turun menjadi $1{,}02$ g vs $1{,}08$ g ($+5{,}9\%$). Latihan: rancang daftar lokasi pabrik yang paling membutuhkan <em>target pad</em>.</p>
  <h4>Batas Cakupan</h4><p>Membahas konsistensi penempatan sensor untuk inspeksi lapangan; bukan spesifikasi metalurgi pengelasan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan tren pada Bab 9. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbedaan 2 cm di rumah bantalan tidak berpengaruh pada pembacaan sinyal getaran frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan kerja (K3) saat memasang transduser pada mesin berputar</h3></summary>
  <p><strong>Catatan:</strong> Melindungi teknisi dari bahaya terbelit, sengatan listrik, permukaan panas, dan kebisingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan protokol kerja aman ketika mengakses mesin yang sedang beroperasi.</p>
  <h4>Poin bahasan</h4><p>Pakaian ketat bebas lengan menggantung; tali pengaman sensor <em>breakaway</em> (<em>magnetic breakaway</em>); tongkat pemanjang bila ada pelindung poros; izin kerja area panas/berbahaya (ATEX/<em>hazardous area</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman minimum dari bagian berputar terbuka = tidak boleh ada bagian tubuh/kabel melewati pelindung mesin (<em>guard</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lima langkah K3: (1) periksa pelindung kopling dan sabuk utuh; (2) arahkan kabel menjauhi poros berputar; (3) gunakan APD pendengaran dan sarung tangan tahan panas bila suhu $> 60\,^\circ\text{C}$; (4) hentikan pengukuran dan lapor jika ada pelindung terbuka; (5) gunakan alat <em>intrinsically safe</em> di zona mudah terbakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah titik ukur berada di dalam ruang berpagar kipas tanpa akses luar, jangan melewati pagar saat kipas jalan; pasang sensor permanen atau kabel ekstensi ke kotak sambungan (<em>junction box</em>) di luar pagar saat mesin <em>shutdown</em>. Latihan: sebutkan dua risiko utama kabel sensor yang menjuntai bebas di dekat kopling terbuka.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada K3 inspeksi getaran lapangan; prosedur umum LOTO (<em>Lockout-Tagout</em>) mengikuti standar K3 fasilitas.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek persiapan fisik sebelum pembahasan parameter getaran di Bab 5. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Melepas pelindung kopling sementara untuk memudahkan pemasangan magnet saat mesin berputar penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Parameter Dasar Getaran: Perpindahan, Kecepatan, dan Percepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kapan memakai satuan displacement (µm), velocity (mm/s), atau acceleration (g / m/s²) beserta hubungan matematis sinusoidalnya agar inspektor memilih parameter yang tepat bagi setiap rentang frekuensi.</p>
  <details>
  <summary><h3>A. Pengertian fisik perpindahan (displacement), kecepatan (velocity), dan percepatan (acceleration)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan besaran kinematika getaran dengan fenomena fisik kerusakan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sensitivitas masing-masing parameter terhadap frekuensi rendah, menengah, dan tinggi.</p>
  <h4>Poin bahasan</h4><p>Perpindahan ($S$, µm): mengukur jarak tempuh goyangan (kuat di frekuensi rendah $< 10$ Hz); Kecepatan ($V$, mm/s): berkorelasi dengan energi kelelahan (rentang menengah $10$–$1000$ Hz); Percepatan ($A$, g atau m/s²): menonjolkan gaya tumbukan cepat ($> 1000$ Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>$1\,\text{g} \approx 9{,}81\,\text{m/s}^2$; $1\,\text{mm} = 1000\,\mu\text{m}$; $f$ = frekuensi (Hz); $\omega = 2\pi f$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pemilihan cepat: frekuensi rendah ($< 600$ r/min) periksa perpindahan dan kecepatan; mesin umum ($600$–$60000$ r/min) utamakan kecepatan RMS; tumbukan bantalan/roda gigi periksa percepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada amplitudo kecepatan konstan $V = 4{,}0$ mm/s puncak, pada $f = 10$ Hz perpindahan puncak adalah $S = V/(2\pi f) = 4/(2\pi\cdot 10) \approx 0{,}0637$ mm ($63{,}7\,\mu$m). Pada $f = 1000$ Hz, perpindahan mengecil menjadi $0{,}637\,\mu$m, sedangkan percepatan melonjak $100\times$ lipat. Latihan: hitung $S$ puncak pada $f = 25$ Hz untuk $V = 3{,}0$ mm/s puncak.</p>
  <h4>Batas Cakupan</h4><p>Membahas hubungan sinusoidal murni untuk intuisi inspeksi; sinyal multi-komponen kompleks menggunakan integrasi/diferensiasi spektral (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman batas pita frekuensi pada ISO 20816-3 (Bab 7). Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendeteksi retak halus lintasan bantalan pada $3$ kHz hanya dengan memantau angka perpindahan ($\mu$m).</p>
  </details>
  <details>
  <summary><h3>B. Konversi antar-parameter untuk sinyal sinusoidal murni</h3></summary>
  <p><strong>Catatan:</strong> Mampu mengonversi angka getaran di lapangan tanpa salah faktor $2\pi f$ atau $g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan diferensiasi dan integrasi sinyal harmonik tunggal untuk verifikasi cepat.</p>
  <h4>Poin bahasan</h4><p>Hubungan puncak: $V_p = 2\pi f S_p$ dan $A_p = 2\pi f V_p = (2\pi f)^2 S_p$ (dengan satuan konsisten m, m/s, m/s²).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $S_p$ dalam µm, $V_p$ dalam mm/s, $A_p$ dalam g: $V_p = 2\pi f (S_p \times 10^{-3})$; $A_p = (2\pi f \times V_p \times 10^{-3}) / 9{,}81$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek cepat: (1) pastikan apakah angka asal adalah RMS, puncak, atau <em>peak-to-peak</em>; (2) samakan satuan ke SI sebelum menghitung; (3) konversi kembali ke satuan laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin bergetar sinusoidal murni pada $f = 50$ Hz dengan kecepatan puncak $V_p = 10$ mm/s ($0{,}010$ m/s). Maka percepatan puncak $A_p = 2\pi(50)(0{,}010) = 3{,}142$ m/s² $\approx 0{,}320$ g. Latihan: hitung $A_p$ (dalam g) untuk getaran $V_p = 5$ mm/s pada $f = 100$ Hz.</p>
  <h4>Batas Cakupan</h4><p>Hanya tepat untuk sinyal satu frekuensi dominan; dilarang diterapkan langsung pada sinyal <em>broadband</em> acak untuk mendapatkan nilai RMS tepat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5.A dan mendasari Bab 5.C (RMS vs Peak vs Peak-to-Peak). Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus konversi frekuensi tunggal ke nilai <em>overall RMS broadband</em> lalu melaporkan perpindahan yang tidak sesuai realitas.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan nilai RMS, Peak (0-to-peak), dan Peak-to-Peak (p-p)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan besar akibat mencampuradukkan metrik amplitudo saat membandingkan dengan standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami definisi statistik RMS, nilai puncak, dan puncak-ke-puncak pada sinyal getaran.</p>
  <h4>Poin bahasan</h4><p>RMS (<em>root mean square</em>, sebanding dengan energi kontinu); <em>Peak</em> (amplitudo maksimum dari nol); <em>Peak-to-Peak</em> (rentang total puncak positif ke negatif, standar untuk perpindahan relatif poros).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gelombang sinus murni: $V_{\text{peak}} = \sqrt{2}\,V_{\text{RMS}} \approx 1{,}414\,V_{\text{RMS}}$; $S_{p\text{-}p} = 2\,S_{\text{peak}} \approx 2{,}828\,S_{\text{RMS}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pelaporan: (1) selalu cantumkan satuan dan jenis deteksi (misal `mm/s RMS` atau `µm p-p`); (2) ISO 20816-3 untuk rumah bantalan memakai RMS; (3) jangan pernah membandingkan angka <em>peak</em> langsung dengan batas RMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan tertulis `4,0 mm/s` tanpa keterangan. Bila ternyata itu adalah nilai <em>peak</em> untuk gelombang sinus murni, maka nilai RMS-nya adalah $4{,}0/1{,}414 \approx 2{,}83$ mm/s (menurunkan evaluasi sebesar $\sim 29{,}3\%$). Sebaliknya, memakai puncak sebagai RMS melebihkan keparahan sebesar $\sim 41{,}4\%$. Latihan: konversi $7{,}1$ mm/s RMS sinus murni ke nilai <em>peak</em> dan <em>p-p</em>.</p>
  <h4>Batas Cakupan</h4><p>Hubungan $\sqrt{2}$ hanya eksak untuk sinus murni; untuk sinyal impulsif bantalan, <em>crest factor</em> jauh melampaui $1{,}414$ (lihat Bab 5.D).</p>
  <h4>Keterkaitan</h4><p>Sangat krusial sebelum membaca batas zona ISO 20816-3 di Bab 7. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka `mm/s` tanpa label RMS atau Peak sehingga menimbulkan alarm palsu atau meremehkan kerusakan.</p>
  </details>
  <details>
  <summary><h3>D. Crest Factor dan sensitivitas terhadap tumbukan impulsif dini</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perbandingan nilai puncak terhadap RMS untuk mendeteksi tumbukan tajam sebelum energi total naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan <em>crest factor</em> (CF) sebagai indikator peringatan dini kerusakan bantalan atau roda gigi.</p>
  <h4>Poin bahasan</h4><p><em>Crest factor</em> = rasio nilai puncak gelombang waktu terhadap RMS-nya; sinus murni memiliki $CF = 1{,}414$; bantalan sehat acak berkisar $\sim 2{,}5$–$3{,}5$; cacat tumbukan dini sering mendorong $CF > 4$–$6$ lalu bisa turun kembali saat cacat meluas dan RMS ikut naik.</p>
  <h4>Definisi &amp; notasi</h4><p>$CF = x_{\text{peak}} / x_{\text{RMS}}$ (tak berdimensi; berlaku pada sinyal percepatan domain waktu tanpa integrasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan CF bersama tren RMS percepatan (bukan berdiri sendiri): (1) pantau kenaikan tajam CF saat RMS masih datar; (2) periksa spektrum/<em>envelope</em> saat CF naik; (3) waspadai penurunan CF yang justru diikuti lonjakan RMS (indikasi cacat tahap lanjut).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bantalan menunjukkan percepatan RMS $0{,}5$ g dengan puncak $1{,}5$ g ($CF = 3{,}0$). Dua bulan kemudian RMS masih $0{,}6$ g tetapi puncak melonjak ke $3{,}6$ g ($CF = 6{,}0$). Kenaikan CF $2\times$ ini menjadi sinyal konfirmasi untuk pemeriksaan <em>envelope</em>. Latihan: mengapa $CF$ bisa kembali turun ke $3{,}0$ ketika cacat spalling sudah sangat luas?</p>
  <h4>Batas Cakupan</h4><p>CF peka terhadap gangguan tunggal (<em>impact</em> luar saat pengukuran), sehingga selalu harus diverifikasi dengan gelombang waktu.</p>
  <h4>Keterkaitan</h4><p>Menjembatani parameter dasar (Bab 5) menuju teknik deteksi dini bantalan di Bab 13. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai CF yang menurun otomatis berarti bantalan sembuh tanpa memeriksa apakah RMS sebenarnya meningkat drastis.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan satuan desibel (dB) untuk rentang dinamik lebar</h3></summary>
  <p><strong>Catatan:</strong> Membaca spektrum yang menggabungkan puncak besar ketidakseimbangan dan puncak kecil cacat bantalan dalam satu layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami skala logaritmik dB agar sinyal sangat lemah tidak tenggelam oleh energi $1\times$.</p>
  <h4>Poin bahasan</h4><p>Skala linear vs logaritmik (dB); referensi standar getaran (misal $10^{-6}$ m/s² atau $10^{-9}$ m/s bergantung instrumen); arti kenaikan $+6$ dB dan $+20$ dB.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{dB}} = 20 \log_{10}(x / x_{\text{ref}})$ untuk besaran amplitudo (perpindahan, kecepatan, percepatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat lapangan: kenaikan $2\times$ amplitudo $\approx +6{,}0$ dB; kenaikan $10\times$ amplitudo $= +20{,}0$ dB; penurunan separuh $\approx -6{,}0$ dB.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu puncak harmonik bantalan naik dari $0{,}02$ g menjadi $0{,}08$ g (faktor $4\times$), kenaikannya adalah $20\log_{10}(4) \approx 12{,}04$ dB. Latihan: berapa faktor pengali amplitudo jika puncak spektrum naik sebesar $+26$ dB?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembacaan skala spektrum praktis; selalu nyatakan nilai referensi $x_{\text{ref}}$ bila melaporkan nilai absolut dalam dB.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat menampilkan spektrum lebar di Bab 6 dan Bab 11–14. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka dB dari dua perangkat lunak yang memakai nilai referensi ($x_{\text{ref}}$) berbeda tanpa konversi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Akuisisi Sinyal Dasar dan Pengolahan untuk Inspeksi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengaturan dasar alat pengumpul data portabel (sampling rate, Fmax, resolusi garis, averaging, dan windowing) agar spektrum yang diambil bebas dari aliasing atau kebocoran spektral parah.</p>
  <details>
  <summary><h3>A. Menentukan rentang frekuensi maksimum (Fmax) sesuai jenis mesin</h3></summary>
  <p><strong>Catatan:</strong> Memilih lebar pita frekuensi agar sinyal gangguan tidak terpotong namun resolusi tetap tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $F_{\text{max}}$ untuk ketidakseimbangan/ketidaksejajaran, roda gigi, serta bantalan gelinding.</p>
  <h4>Poin bahasan</h4><p>Pita rendah (misal $10\times$ kecepatan putar untuk poros utama); pita menengah (hingga $3{,}25\times$ GMF untuk roda gigi); pita tinggi (misal $2$–$10$ kHz untuk bantalan gelinding dan kavitasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pencuplikan minimum Nyquist: $f_s > 2 F_{\text{max}}$; pada praktik instrumen industri umumnya $f_s \approx 2{,}56\,F_{\text{max}}$ guna memberi ruang filter <em>anti-aliasing</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan umum: jangan merekam semua mesin dengan satu nilai $F_{\text{max}}$ tinggi karena akan menurunkan resolusi frekuensi rendah (misal memisahkan $1\times$ dan frekuensi jala-jala $2f_{\text{line}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 4-kutub 50 Hz ($N = 1480$ r/min, $f_1 = 24{,}67$ Hz) memiliki $F_{\text{max}}$ analisis roda gigi jika $Z = 30$ gigi: $\text{GMF} = 30 \times 24{,}67 = 740$ Hz. Untuk melihat harmonik ke-3 GMF dan <em>sideband</em>, pilih $F_{\text{max}} \ge 3{,}25 \times 740 = 2405$ Hz (atur instrumen ke $2500$ Hz). Latihan: hitung $F_{\text{max}}$ untuk inspeksi poros murni (hingga $10\times$) pada pompa $2980$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemilihan pengaturan dasar pada <em>data collector</em>; desain filter analog anti-aliasing ada di Buku 40.</p>
  <h4>Keterkaitan</h4><p>Meneruskan parameter Bab 5 ke kualitas tampilan spektrum pada Bab 10–14. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Mengatur $F_{\text{max}} = 10000$ Hz hanya dengan $400$ garis sehingga jarak antar-garis ($25$ Hz) terlalu kasar untuk memisahkan cacat $1\times$ dari $2\times$.</p>
  </details>
  <details>
  <summary><h3>B. Resolusi spektral, jumlah garis (LOR), dan waktu pengambilan data</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketajaman pemisahan puncak frekuensi dengan durasi teknisi berdiri di sebelah mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak antar-<em>bin</em> frekuensi ($\Delta f$) dan waktu akuisisi per rekaman ($T$).</p>
  <h4>Poin bahasan</h4><p><em>Lines of resolution</em> (LOR: 400, 800, 1600, 3200 garis); waktu rekam satu blok data ($T = 1/\Delta f$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta f = F_{\text{max}} / \text{LOR}$; waktu satu rekaman $T = \text{LOR} / F_{\text{max}}$ (detik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis pemisahan puncak: untuk memisahkan dua frekuensi yang berjarak $\delta f$, atur $\Delta f \le \delta f / 3$ (dengan memperhitungkan pelebaran <em>window Hanning</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memisahkan puncak $2\times$ motor induksi 2-kutub 50 Hz ($N = 2960$ r/min, $f_1 = 49{,}33$ Hz, sehingga $2\times = 98{,}67$ Hz) dari frekuensi listrik $2f_{\text{line}} = 100{,}0$ Hz (selisih $\delta f = 1{,}33$ Hz), dibutuhkan $\Delta f \le 1{,}33/3 \approx 0{,}44$ Hz. Jika $F_{\text{max}} = 500$ Hz dan LOR = $1600$, maka $\Delta f = 500/1600 = 0{,}3125$ Hz (memenuhi syarat!) dan waktu per rekaman $T = 1/0{,}3125 = 3{,}2$ detik. Latihan: hitung $T$ untuk 4 kali <em>averaging</em> tanpa <em>overlap</em>.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perhitungan kompleks <em>overlap</em> FFT lanjutan; cukup sebagai acuan waktu tunggu lapangan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan efisiensi waktu rute pada Bab 3.A. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan LOR = $3200$ dengan $F_{\text{max}} = 200$ Hz ($T = 16$ detik per blok) dan $4$ rata-rata sehingga satu titik butuh $> 1$ menit.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan fungsi windowing (Hanning, Flat-top, Rectangular) dalam inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kebocoran spektral (spectral leakage) agar puncak kecil di samping puncak besar tetap terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih fungsi jendela standar yang sesuai untuk sinyal mesin kontinu dibanding uji pukul.</p>
  <h4>Poin bahasan</h4><p><em>Hanning</em> (standar rute mesin kontinu, keseimbangan baik antara resolusi dan kebocoran); <em>Flat-top</em> (akurasi amplitudo terbaik, tapi puncak lebih lebar); <em>Rectangular/Uniform</em> (uji pukul transien <em>bump test</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Windowing</em> mengalikan blok sinyal waktu dengan bobot menuju nol di kedua ujung rekaman untuk mencegah diskontinuitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur standar rute: gunakan <em>Hanning</em> untuk semua mesin berputar tunak; beralih ke <em>Flat-top</em> hanya bila diperlukan akurasi amplitudo mutlak sangat tinggi; jangan pakai <em>Rectangular</em> pada sinyal kontinu tak-periodik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sinyal $25{,}3$ Hz diukur dengan $\Delta f = 1{,}0$ Hz memakai <em>Rectangular window</em>, energinya bocor luas ke banyak <em>bin</em> tetangga dan dapat menutupi puncak $27$ Hz. Memakai <em>Hanning</em> menekan kebocoran jauh ke bawah sehingga puncak tetangga terbaca jelas. Latihan: sebutkan jenis jendela untuk pengujian tumbukan singkat dengan palu karet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transformasi Fourier dari fungsi bobot kosinus secara matematis.</p>
  <h4>Keterkaitan</h4><p>Mendukung pembacaan <em>sideband</em> roda gigi dan motor induksi pada Bab 12 dan Bab 14. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>Rectangular window</em> untuk pengukuran rute harian sehingga dasar kebisingan (<em>noise floor</em>) spektrum tampak tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Averaging (RMS/linear vs peak hold) dan pengurangan derau acak</h3></summary>
  <p><strong>Catatan:</strong> Mendapatkan spektrum yang stabil dan representatif dibanding satu jepretan sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perataan linier/RMS (menekan <em>noise</em> acak), <em>peak hold</em> (menangkap puncak sesaat/<em>coast-down</em>), dan <em>time synchronous averaging</em> (TSA).</p>
  <h4>Poin bahasan</h4><p>Jumlah rata-rata ($N_{\text{avg}}$: umumnya 4–8 untuk rute); pengurangan derau acak sebanding dengan $1/\sqrt{N_{\text{avg}}}$ (bukan untuk sinyal deterministik).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku derau acak setelah $N_{\text{avg}}$ rata-rata linier berkurang sebesar $1/\sqrt{N_{\text{avg}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar rute: atur $N_{\text{avg}} = 4$ (RMS/linear) dengan <em>overlap</em> 50% untuk mempercepat waktu tunggu; gunakan <em>peak hold</em> hanya saat melacak kecepatan kritis selama pemanasan atau pemberhentian mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Meningkatkan rata-rata linier dari $1$ menjadi $4$ menurunkan simpangan baku fluktuasi derau sebesar $1/\sqrt{4} = 0{,}5$ (turun 50%). Meningkatkan menjadi $16$ hanya menurunkannya menjadi $0{,}25$ (tambah 12 blok hanya untuk 25% tambahan). Latihan: berapa $N_{\text{avg}}$ yang ideal untuk menjaga waktu rute singkat namun spektrum stabil?</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma TSA lanjutan menggunakan <em>tachometer</em> dirujuk ke ISO 13373-2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengaturan akuisisi Bab 6.A–6.C. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan mode <em>peak hold</em> aktif pada rute rutin sehingga satu ketukan mekanis sesaat mengacaukan seluruh laporan tren.</p>
  </details>
  <details>
  <summary><h3>E. Mengenali kesalahan akuisisi: saturasi/clipping, ski-slope, dan integrasi berlebih</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi data sampah langsung di lapangan sebelum meninggalkan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri visual data cacat akibat benturan kabel, rentang dinamis jenuh, atau konversi percepatan ke kecepatan yang salah.</p>
  <h4>Poin bahasan</h4><p><em>Clipping</em> (gelombang waktu terpotong rata di batas tegangan maksimum); <em>ski-slope</em> (energi sangat tinggi mendekati 0 Hz akibat kejut termal/beban sensor terintegrasi ke kecepatan); kelebihan beban (<em>overload</em>) LED pada kolektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang dinamis normal sensor piezoelektrik; sinyal valid tidak boleh memicu indikator <em>overload</em> selama akuisisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga langkah kontrol kualitas di lokasi: (1) perhatikan lampu <em>overload</em>/peringatan <em>gain</em>; (2) periksa bentuk <em>waveform</em> apakah terpotong; (3) periksa apakah awal spektrum kecepatan menanjak curam seperti lereng ski (<em>ski-slope</em>) — jika ya, tunggu sensor stabil secara termal lalu ulangi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat teknisi menempelkan magnet terlalu keras ke rumah bantalan (<em>impact</em>), muatan piezoelektrik jenuh dan saat diintegrasikan menjadi kecepatan menghasilkan <em>overall</em> palsu $18$ mm/s padahal mesin tenang. Setelah menunggu 5 detik (<em>settling time</em>) dan mengulang, nilai aktual terbaca $1{,}9$ mm/s. Latihan: sebutkan ciri khas <em>ski-slope</em> pada spektrum kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan data buruk di titik ukur; audit kualitas data skala pabrik berada di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan data sebelum dinilai terhadap ISO 20816-3 (Bab 7) dan disimpan ke tren (Bab 9). Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Mengunggah pembacaan yang jelas memiliki <em>ski-slope</em> atau <em>overload</em> ke database tren sehingga merusak perhitungan rata-rata dan alarm otomatis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penerapan Operasional Standar Evaluasi Getaran ISO 20816</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menggunakan ISO 20816-1 dan ISO 20816-3 di lapangan untuk menilai kelayakan operasi mesin industri. Tabel batas angka lengkap tidak disalin penuh di sini, melainkan dirujuk ke buku Sunyi yang Dirancang dan standar ISO terkait.</p>
  <details>
  <summary><h3>A. Evolusi penomoran dari ISO 10816/7919 menuju ISO 20816</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan saat mencocokkan laporan lama dengan SOP baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penggabungan evaluasi getaran rumah bantalan (ISO 10816) dan getaran relatif poros (ISO 7919) ke dalam seri ISO 20816.</p>
  <h4>Poin bahasan</h4><p>ISO 20816-1:2016 (pedoman umum); ISO 20816-3:2022 (mesin industri $> 15$ kW, $120$–$30000$ r/min, menggantikan ISO 10816-3:2009 dan ISO 7919-3:2009); seri lain untuk turbin uap, turbin gas, dan mesin bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Status historis: batas kecepatan rumah bantalan Zona A–D pada transisi ISO 10816-3 ke ISO 20816-3 tetap kompatibel secara teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi standar: (1) pastikan apakah aset adalah mesin putar industri umum atau mesin khusus (seperti kompresor bolak-balik); (2) catat edisi standar pada setiap SOP dan laporan inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan pabrik tahun 2020 menyebut `ISO 10816-3 Grup 2 kaku Zona B`. Di bawah ISO 20816-3:2022, mesin dan status evaluasinya tetap dibandingkan pada pita kecepatan RMS yang setara sehingga tren historis tetap bersambung tanpa koreksi ulang. Latihan: mengapa pompa berdaya $7{,}5$ kW tidak termasuk cakupan langsung ISO 20816-3?</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat perbandingan seluruh bagian ISO 20816 selain Part 1 dan Part 3 yang paling umum di industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar untuk memahami pengelompokan mesin dan dukungan pondasi pada Bab 7.B–7.C. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ISO 20816-3 untuk mengevaluasi mesin diesel bolak-balik atau penggetar layar tambang yang mempunyai standar berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan grup mesin dan kekakuan pondasi (kaku vs fleksibel)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal memilih tabel batas yang keliru karena salah menilai pondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Grup 1 vs Grup 2 serta definisi rekayasa antara pondasi kaku (<em>rigid</em>) dan fleksibel (<em>flexible</em>).</p>
  <h4>Poin bahasan</h4><p>Grup 1 ($> 300$ kW atau mesin listrik tinggi poros $H \ge 315$ mm); Grup 2 ($15$–$300$ kW atau $160 \le H < 315$ mm); pondasi kaku jika frekuensi natural terendah sistem mesin-pondasi sekurangnya $25\%$ di atas frekuensi eksitasi utama (biasanya kecepatan putar).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kaku: $f_{n1} \ge 1{,}25\,f_1$. Jika $f_{n1} < 1{,}25\,f_1$, maka pondasi bersifat fleksibel pada arah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah lapangan: (1) periksa gambar pondasi/struktur baja vs blok beton masif; (2) perhatikan bahwa satu mesin dapat kaku secara vertikal namun fleksibel secara horizontal; (3) rujuk nilai batas numerik tiap zona ke dokumen standar/buku acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kipas $180$ kW terpasang di atas rangka baja lantai dua dengan $f_1 = 25$ Hz ($1500$ r/min). Uji pukul sederhana menunjukkan frekuensi natural rangka arah horizontal $f_{n,H} = 21$ Hz ($< 1{,}25 \times 25 = 31{,}25$ Hz), sehingga arah horizontal berstatus pondasi <em>fleksibel</em>. Latihan: apakah motor $200$ kW di atas pelat baja tipis di atap otomatis disebut pondasi kaku?</p>
  <h4>Batas Cakupan</h4><p>Hanya menerapkan definisi klasifikasi; tabel batas Zona A–D lengkap dirujuk ke buku <em>Sunyi yang Dirancang</em> dan standar resmi ISO 20816-3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi data kartu aset Bab 2.A dan memandu penetapan ambang di Bab 8. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Menilai kekakuan pondasi hanya dari penampilan visual apakah dicat abu-abu atau tampak tebal, bukan dari perbandingan frekuensi natural terhadap kecepatan putar.</p>
  </details>
  <details>
  <summary><h3>C. Makna operasional Zona A, B, C, dan D bagi keputusan pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan status zona menjadi tindakan kerja nyata tanpa panik berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan empat zona keparahan ISO 20816-3 sebagai alat pengambil keputusan operasi dan perawatan.</p>
  <h4>Poin bahasan</h4><p>Zona A (mesin baru terkomisioning/optimal); Zona B (diterima untuk operasi jangka panjang tak terbatas); Zona C (tidak memuaskan untuk operasi kontinu; boleh jalan terbatas sambil menyiapkan perbaikan); Zona D (getaran cukup parah hingga berisiko menyebabkan kerusakan).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan batas zona angka lengkap: lihat ISO 20816-3:2022 atau buku acuan <em>Sunyi yang Dirancang</em> (tidak disalin penuh di sini).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks respons: Zona A/B = lanjutkan rute normal; Zona C = perpendek interval, lakukan diagnosis spektral, terbitkan <em>work order</em> terencana; Zona D = segera kurangi beban atau hentikan untuk mencegah kerusakan katastropik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa berputar stabil di Zona B selama 18 bulan. Bulan ini pembacaan melompat masuk Zona C. Tindakan tepat bukan langsung memutus daya darurat (kecuali disertai lonjakan sangat cepat atau bunyi logam keras), melainkan jadwalkan pemantauan mingguan, periksa spektrum dasar, dan siapkan suku cadang pada jendela berhenti terdekat. Latihan: bedakan respons operasional untuk pompa Zona C dengan cadangan 100% vs pompa tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan aturan baku jam operasi maksimum di Zona C karena bergantung pada jenis mesin dan mode kegagalan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan prosedur <em>follow-up</em> tindakan di Bab 17. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap mesin baru yang masuk Zona B harus dibongkar ulang agar menjadi Zona A, yang kerap membuang biaya tanpa manfaat keandalan.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria II: perubahan signifikan dari baseline (aturan 25%)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap masalah serius bahkan ketika mesin masih terlihat 'hijau' di Zona A atau B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria perubahan relatif terhadap batas Zona B/C sesuai ISO 20816-3.</p>
  <h4>Poin bahasan</h4><p>Perubahan naik maupun turun sebesar $> 25\%$ dari batas Zona B/C dianggap signifikan dan wajib memicu penelusuran diagnostik meskipun belum melampaui batas Zona C.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang perubahan $\Delta V_{\text{sig}} = 0{,}25 \times V_{B/C}$. Contoh rujukan angka tipikal: jika $V_{B/C} = 4{,}5$ mm/s maka $0{,}25 \times 4{,}5 = 1{,}125$ mm/s (verifikasi nilai $V_{B/C}$ grup Anda pada standar/buku acuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) catat baseline mesin saat kondisi sehat tunak; (2) periksa selisih $|V_{\text{baru}} - V_{\text{baseline}}|$ setiap siklus; (3) picu pemeriksaan spektrum jika selisih melebihi $\Delta V_{\text{sig}}$, termasuk saat nilai tiba-tiba turun (misalnya sensor longgar atau perubahan kekakuan).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor besar ($V_{B/C}$ rujukan $4{,}5$ mm/s) memiliki baseline $1{,}2$ mm/s (Zona A). Bulan ini nilainya naik menjadi $2{,}5$ mm/s (masih di Zona A/B!). Namun kenaikan $\Delta V = 1{,}3$ mm/s telah melebihi $0{,}25 \times 4{,}5 = 1{,}125$ mm/s. Ini adalah bendera merah wajib investigasi. Latihan: mengapa penurunan getaran drastis juga harus diinvestigasi?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku apabila kondisi beban dan kecepatan operasi sama dengan kondisi baseline.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung strategi <em>trending</em> dan deteksi dini pada Bab 9. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau warna zona absolut (hijau/kuning/merah) dan melewatkan kenaikan dua kali lipat di dalam Zona A.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan kecepatan rendah dan pentingnya getaran relatif poros pada bantalan jurnal</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui saat pembacaan kecepatan rumah bantalan tidak lagi cukup mewakili kondisi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterbatasan RMS kecepatan di bawah 600 r/min dan kondisi ketika probe kedekatan (<em>proximity probe</em>) wajib dipakai.</p>
  <h4>Poin bahasan</h4><p>Mesin kecepatan rendah ($< 600$ r/min): kecepatan meremehkan perpindahan lambat yang besar; mesin bantalan jurnal bertutup berat (<em>sleeve bearing</em>): getaran poros bisa tinggi meski rumah bantalan tampak tenang akibat peredaman lapisan oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus batas getaran poros relatif (Lampiran B ISO 20816-3 sebagai acuan): $S_{p\text{-}p}$ berbanding terbalik dengan $\sqrt{n}$ (dalam $\mu$m p-p), dan dibatasi pula oleh jarak bebas diametral bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pengecekan: (1) untuk mesin $< 600$ r/min, catat juga perpindahan RMS/p-p pada pita rendah; (2) pada mesin turbin/kompresor berbantalan jurnal berat, tinjau getaran poros relatif bersama teknisi instrumen.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah bantalan sebuah turbin menampilkan $3{,}0$ mm/s RMS (tampak aman di Zona B), tetapi probe poros menunjukkan $180\,\mu$m p-p akibat ketidakstabilan lapisan oli (<em>oil whirl</em>). Evaluasi rumah bantalan saja akan gagal menangkap kondisi kritis tersebut. Latihan: mengapa akselerasi RMS bukan indikator utama pada mesin penggiling lambat $150$ r/min?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem <em>proximity probe</em> API 670 atau dinamika rotor (merujuk ke Buku 81 di Konversi Energi).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan penerapan ISO 20816 sebelum masuk ke manajemen ambang operasional di Bab 8. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan batas kecepatan pita $10$–$1000$ Hz saja pada mesin berputar $240$ r/min ($4$ Hz) sehingga frekuensi putar dasarnya terpotong oleh filter bawah.</p>
  </details>
  <details>
  <summary><h3>F. Batas penerimaan (acceptance limit) untuk mesin baru atau pasca-komisioning</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan target mutu pemasangan mekanis saat serah terima dari kontraktor atau bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan zona operasi jangka panjang dari batas keberterimaan mesin baru saat uji coba awal.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi umum ISO 20816-3: getaran mesin baru yang dipasang baik biasanya berada di Zona A atau bagian bawah Zona B (sering disepakati maksimal $1{,}25 \times$ batas Zona A/B).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penerimaan tipikal $V_{\text{terima}} \le 1{,}25 \times V_{A/B}$ (angka $V_{A/B}$ mengikuti tabel resmi ISO 20816-3 sesuai grup dan pondasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan batas penerimaan dan kondisi uji (beban, suhu tunak, rentang pita frekuensi) secara tertulis sebelum mesin dipasang, bukan setelah mesin bergetar tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila suatu grup mesin memiliki rujukan batas $V_{A/B} = 2{,}3$ mm/s, target penerimaan tipikal adalah $1{,}25 \times 2{,}3 = 2{,}875$ mm/s RMS (dibulatkan $2{,}9$ mm/s). Mesin baru yang tercatat $3{,}8$ mm/s boleh diminta pemeriksaan ulang kesejajaran sebelum serah terima akhir. Latihan: hitung $1{,}25 \times 1{,}4$ mm/s untuk grup mesin kecil berpondasi kaku.</p>
  <h4>Batas Cakupan</h4><p>Kesepakatan kontrak EPC tetap menjadi acuan hukum tertinggi di proyek konstruksi pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7.A–7.E dan mendukung penutupan WO pada Bab 8.E serta Bab 17.D. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui serah terima mesin baru selama masih di bawah batas Zona C padahal getarannya sudah jauh di atas standar mesin baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Menetapkan Baseline dan Ambang Operasional Spesifik per Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu cara mengubah standar umum menjadi ambang peringatan (Alert) dan bahaya (Alarm/Danger) yang spesifik bagi setiap mesin, tanpa menggantikan tata kelola rasionalisasi alarm sistem di Buku 39.</p>
  <details>
  <summary><h3>A. Membangun baseline sehat pasca-komisioning atau pasca-overhaul</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik nol referensi yang benar-benar mewakili mesin dalam kondisi baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan data awal yang sah sebagai pembanding tren seluruh siklus hidup mesin.</p>
  <h4>Poin bahasan</h4><p>Minimum 3–5 kali pengukuran berturut-turut pada kondisi operasi tunak; nilai rata-rata dan simpangan baku awal; dokumentasi spektrum referensi (<em>fingerprint</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai dasar $\bar{x}_0 = \frac{1}{n}\sum_{i=1}^n x_i$; simpangan baku sampel $s_0 = \sqrt{\frac{1}{n-1}\sum (x_i - \bar{x}_0)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan: (1) pastikan baut fondasi dan kesejajaran telah diverifikasi pasca-<em>overhaul</em>; (2) ukur pada beban normal kerja; (3) simpan satu berkas spektrum referensi untuk setiap arah H, V, dan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat pengukuran pasca-<em>overhaul</em> pompa menghasilkan $1{,}4; 1{,}6; 1{,}5; 1{,}5$ mm/s RMS. Baseline $\bar{x}_0 = 1{,}50$ mm/s dengan simpangan baku $s_0 = 0{,}082$ mm/s. Angka yang sangat stabil ini menjadi referensi yang jauh lebih tajam dibanding batas generik pabrik. Latihan: hitung $\bar{x}_0$ dan $s_0$ jika hasil ukur adalah $2{,}0; 2{,}2; 2{,}1; 2{,}5$ mm/s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembangunan baseline getaran per titik; migrasi data antar-server berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kondisi tunak Bab 2.C dan menjadi input langsung bagi Bab 8.B (ambang Alert/Alarm). Sumber: ISO 20816-1:2016, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 1: General guidelines.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan baseline saat mesin baru pertama kali berputar belum tunak atau sudah lama mengalami keausan bantalan.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan ambang Alert dan Alarm berbasis gabungan standar dan statistik</h3></summary>
  <p><strong>Catatan:</strong> Mencegah terlalu banyak alarm palsu sekaligus menjaga agar anomali dini tidak lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pendekatan statistik baseline ($\mu + 3\sigma$) dengan batas operasional ISO 20816-3.</p>
  <h4>Poin bahasan</h4><p><em>Alert</em> (peringatan dini untuk meningkatkan pantauan/mulai diagnosis); <em>Alarm/Danger</em> (kondisi tidak memuaskan yang memicu tindakan perbaikan mendesak/penilaian penghentian).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan statistik awal: $\text{Alert} = \bar{x}_0 + 3 s_0$ atau $\bar{x}_0 + 0{,}25\,V_{B/C}$ (dibatasi agar tidak melebihi batas Zona B/C atau $1{,}25\,V_{B/C}$ bila sesuai kebijakan pabrik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pengamanan: (1) jangan biarkan ambang statistik lebih rendah daripada fluktuasi normal beban; (2) selalu pastikan nilai <em>Alert</em> berada di bawah <em>Alarm</em>; (3) dokumentasikan alasan teknis di balik setiap angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pompa memiliki $\bar{x}_0 = 1{,}50$ mm/s, $s_0 = 0{,}082$ mm/s, dan $V_{B/C}$ rujukan $2{,}8$ mm/s, rumus $\bar{x}_0 + 3s_0$ memberi $1{,}75$ mm/s (terlalu ketat untuk variasi beban biasa), sedangkan $\bar{x}_0 + 0{,}25(2{,}8) = 2{,}20$ mm/s memberi ruang aman yang tepat sebelum menyentuh batas $2{,}8$ mm/s. Latihan: bandingkan kedua rumus bila $s_0 = 0{,}25$ mm/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian rasionalisasi alarm tingkat sistem DCS/SCADA (dibahas pada Buku 39).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip Kriteria II (Bab 7.D) ke dalam angka alarm yang dapat dijalankan perangkat lunak. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan satu angka seragam `4,5 mm/s` untuk seluruh mesin pabrik tanpa memandang ukuran, daya, maupun nilai dasar masing-masing.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur alarm pita frekuensi sempit (narrow-band alarm)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap cacat kecil di frekuensi tinggi yang tertutup oleh energi 1× yang jauh lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi spektrum menjadi 4–6 pita frekuensi fungsional dengan ambang masing-masing.</p>
  <h4>Poin bahasan</h4><p>Pita sub-sinkron ($0{,}3$–$0{,}8\times$); pita $1\times$–$2\times$ (poros); pita harmonik menengah ($3$–$10\times$); pita tinggi/bantalan ($> 10\times$ atau sekitar BPFO/BPFI); pita frekuensi listrik/roda gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gabungan pita $V_{\text{band}} = \sqrt{\sum_{k=k_1}^{k_2} V_k^2 / c_w}$ dengan $c_w$ adalah faktor koreksi lebar derau <em>window</em> (misal $1{,}5$ untuk <em>Hanning</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan rentang frekuensi berbasis orde putar (<em>order-based</em>) bila mesin memakai VFD; (2) beri ambang jauh lebih sensitif pada pita frekuensi tinggi yang energinya kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin memiliki $1\times = 3{,}0$ mm/s dan energi cacat bantalan di pita tinggi hanya $0{,}2$ mm/s. Jika cacat bantalan memburuk $4\times$ lipat menjadi $0{,}8$ mm/s, energi <em>overall</em> hanya berubah dari $\sqrt{3{,}0^2+0{,}2^2}=3{,}01$ menjadi $\sqrt{3{,}0^2+0{,}8^2}=3{,}10$ mm/s (naik hanya 3%, hampir tak terlihat!). Namun alarm pita tinggi langsung berteriak naik $300\%$ (menjadi $4\times$ lipat). Latihan: hitung perubahan <em>overall</em> jika $1\times = 2{,}0$ dan pita tinggi naik dari $0{,}15$ ke $0{,}60$ mm/s.</p>
  <h4>Batas Cakupan</h4><p>Menghindari pembahasan algoritma <em>machine learning</em> untuk penentuan ambang otomatis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka pemantauan tren pita sempit di Bab 9 dan deteksi dini bantalan di Bab 13. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasang alarm <em>overall RMS</em> lalu terkejut saat bantalan hancur mendadak padahal angka <em>overall</em> baru naik sedikit.</p>
  </details>
  <details>
  <summary><h3>D. Menangani peringatan palsu (false alarm) tanpa menonaktifkan proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kepercayaan operator terhadap program inspeksi getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelidiki akar pemicu peringatan palsu dari sisi pengukuran, perubahan proses, atau ambang yang terlalu sempit.</p>
  <h4>Poin bahasan</h4><p>Sumber <em>false alarm</em>: benturan kabel saat menempel magnet, variasi beban sesaat, getaran mesin sebelah, atau ketidaksesuaian satuan RMS vs Peak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio presisi alarm $P = N_{\text{valid}} / (N_{\text{valid}} + N_{\text{palsu}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat langkah: (1) validasi ulang di lapangan pada kondisi tunak; (2) periksa gelombang waktu dan <em>ski-slope</em>; (3) periksa log beban proses; (4) sesuaikan ambang hanya melalui persetujuan analis Cat II/III dan catat alasan revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 alarm bulan ini, 14 terbukti cacat awal nyata dan 6 disebabkan pengukuran saat katup isap tertutup sebagian. Presisi alarm = $14/20 = 70\%$. Penambahan catatan wajib 'cek bukaan katup minimal 75%' pada instruksi rute dapat menaikkan presisi di atas 90%. Latihan: buat aturan tindak lanjut jika satu titik memicu alarm palsu 3 bulan beruntun.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola daftar <em>bad actor</em> alarm skala pabrik dirujuk ke Buku 39.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan KPI rasio alarm palsu di Bab 1.E. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan batas alarm dua kali lipat hanya supaya indikator tidak lagi berwarna merah di layar.</p>
  </details>
  <details>
  <summary><h3>E. Reset baseline dan tinjauan ulang ambang pasca-perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perbaikan benar-benar memulihkan kondisi dinamis mesin sebelum dikembalikan ke rute normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas penerimaan (<em>acceptance limit</em>) dan jadwal pembaruan baseline setelah <em>overhaul</em>, penggantian bantalan, atau penyelarasan ulang.</p>
  <h4>Poin bahasan</h4><p>Kriteria penerimaan mesin baru/pasca-perbaikan (seringkali $\le 1{,}25\times$ batas A/B bila disepakati); periode <em>run-in</em> bantalan baru; pencabutan sementara atau arsip baseline lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai pedoman praktis ISO 20816-3: getaran pasca-<em>overhaul</em> idealnya kembali ke Zona A atau bagian bawah Zona B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan perbaikan: (1) ambil data verifikasi saat beban kerja penuh; (2) bandingkan dengan target penerimaan; (3) jika lulus, buat penanda <em>event overhaul</em> di grafik tren dan terapkan baseline baru tanpa menghapus arsip riwayat lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa sebelum perbaikan berada pada $5{,}4$ mm/s (Zona C). Setelah ganti bantalan dan pelurusan poros, pembacaan turun ke $1{,}3$ mm/s (Zona A). Baseline lama tidak dihapus, tetapi diberi garis vertikal 'Overhaul 15 Mei' dan baseline baru ditetapkan pada $1{,}3$ mm/s. Latihan: mengapa riwayat sebelum perbaikan tetap harus disimpan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup klausa hukum garansi pemasok mesin (ditangani departemen pengadaan/proyek).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dengan penutupan siklus <em>work order</em> pada Bab 17. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata seluruh data tahun lalu (yang sudah rusak) sebagai baseline baru setelah bantalan diganti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Analisis Tren (Trending) dan Prediksi Sisa Umur Pakai Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara membaca laju pertumbuhan getaran dari waktu ke waktu untuk memperkirakan jendela waktu aman hingga jadwal perbaikan terencana.</p>
  <details>
  <summary><h3>A. Membaca kurva tren: linier, bertahap (step), dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keausan bertahap dari perubahan mekanis mendadak atau percepatan gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali empat pola umum grafik tren getaran terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Mendatar (stabil dalam pita normal); lompatan bertahap (misalnya baut kendor atau perubahan posisi beban); kenaikan linier lambat (keausan bertahap); kenaikan eksponensial (cacat bantalan lanjut menuju gagal).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju perubahan linier $r = (V_2 - V_1) / (t_2 - t_1)$ dalam (mm/s)/minggu atau g/minggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menafsirkan bentuk kurva: (1) pastikan skala waktu linear dan beban sama; (2) tandai setiap aktivitas perawatan (pelumasan, ganti kopling, pengencangan baut) pada sumbu waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Tren kipas bergerak datar di $1{,}8$ mm/s selama 6 bulan, lalu melompat ke $3{,}6$ mm/s dalam satu minggu setelah perbaikan baut pondasi. Pola <em>step</em> ini mengarah ke masalah perakitan/penyetelan ulang, bukan keausan bantalan normal. Latihan: pola apa yang paling khas pada kerusakan <em>spalling</em> lintasan bantalan?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada interpretasi visual dan regresi sederhana lapangan; model stokastik sisa umur (RUL) kompleks berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan baseline dan ambang dari Bab 8. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan dari 2 titik data saja tanpa memeriksa apakah ada perubahan beban proses di antara kedua waktu tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi waktu menuju ambang bahaya dengan laju pertumbuhan linier</h3></summary>
  <p><strong>Catatan:</strong> Memberikan perkiraan jendela waktu paling awal untuk memesan suku cadang dan mengatur jadwal berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi sisa waktu ($T_{\text{sisa}}$) dari nilai saat ini menuju ambang <em>Alarm</em> menggunakan laju pertumbuhan terkini.</p>
  <h4>Poin bahasan</h4><p>Perhitungan linier konservatif; perbedaan estimasi linier vs kurva eksponensial yang lebih cepat mencapai batas pada tahap akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{sisa}} = (V_{\text{alarm}} - V_{\text{kini}}) / r$, dengan syarat $r > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu beri rentang ketidakpastian (misalnya $\pm 30\%$) dan jadwalkan perbaikan lebih awal dari estimasi linier karena kerusakan bantalan sering berakselerasi eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa saat ini berada pada $V_{\text{kini}} = 3{,}1$ mm/s dengan $V_{\text{alarm}} = 4{,}5$ mm/s. Dalam 4 minggu terakhir nilai naik dari $2{,}3$ menjadi $3{,}1$ mm/s, sehingga $r = (3{,}1-2{,}3)/4 = 0{,}20$ mm/s per minggu. Estimasi linier $T_{\text{sisa}} = (4{,}5-3{,}1)/0{,}20 = 7{,}0$ minggu. Dengan margin aman 50%, jadwalkan penggantian dalam $3$–$4$ minggu. Latihan: hitung $T_{\text{sisa}}$ jika laju naik menjadi $0{,}35$ mm/s per minggu.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini bukan jaminan tanggal kegagalan eksak; wajib diperbarui dengan pengukuran berkala lebih rapat.</p>
  <h4>Keterkaitan</h4><p>Mendukung prioritas kerja di Bab 17. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan estimasi linier pada cacat bantalan yang sudah mulai naik eksponensial sehingga mesin rusak sebelum suku cadang tiba.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan grafik tren air terjun (waterfall plot) untuk perubahan spektrum</h3></summary>
  <p><strong>Catatan:</strong> Melihat munculnya puncak frekuensi baru atau pergeseran energi yang tidak tampak di grafik angka tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menumpuk spektrum berurutan berdasarkan waktu atau kecepatan untuk mengamati evolusi puncak.</p>
  <h4>Poin bahasan</h4><p><em>Waterfall/cascade plot</em>; kemunculan harmonik baru ($2\times, 3\times$); pertumbuhan <em>sideband</em> di sekitar GMF atau frekuensi bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga sumbu tampilan: sumbu X = frekuensi (Hz atau orde), sumbu Y = amplitudo, sumbu Z = tanggal pengukuran (atau r/min saat uji <em>run-up</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) kunci skala amplitudo dan rentang frekuensi tetap; (2) cari puncak baru yang muncul dari <em>noise floor</em>; (3) periksa apakah puncak tersebut menggeser frekuensi atau tetap pada orde yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>waterfall</em> 6 bulan terakhir, puncak BPFO di $142$ Hz awalnya tak terlihat, lalu muncul $0{,}05$ g (bulan 3), $0{,}12$ g (bulan 4), $0{,}28$ g (bulan 5), dan dikelilingi <em>sideband</em> $1\times$ (bulan 6). Perkembangan ini membuktikan kerusakan berkembang secara nyata. Latihan: bagaimana membedakan puncak resonansi tetap dari harmonik poros pada <em>waterfall</em> saat kecepatan naik?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori <em>order tracking</em> detail dirujuk ke ISO 13373-2.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan visual antara Bab 9 dan diagnosis spektral di Bab 10–14. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skala otomatis (<em>auto-scale</em>) pada tiap irisan spektrum sehingga lonjakan besar terlihat sama tingginya dengan data sehat.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari bias tren akibat perubahan musim, pelumasan, dan proses</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan variasi siklus normal dari degradasi mesin yang sesungguhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola siklis suhu lingkungan, perubahan viskositas oli, dan efek sesaat pasca-pelumasan gemuk.</p>
  <h4>Poin bahasan</h4><p>Kenaikan sesaat percepatan frekuensi tinggi tepat setelah pengisian <em>grease</em> berlebih; perubahan tegangan sabuk akibat suhu; fluktuasi viskositas fluida proses musim kemarau/hujan.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang pencatatan metadata konteks (suhu ambien, laju alir, jenis produk) berdampingan dengan kurva tren.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengambil keputusan berhenti permanen dari satu lonjakan tepat setelah aktivitas pelumasan; lakukan pengukuran ulang 24–48 jam setelah distribusi gemuk merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah teknisi menambahkan <em>grease</em> ke bantalan motor, nilai percepatan pita tinggi melonjak dari $0{,}4$ g menjadi $1{,}1$ g akibat <em>churning</em> gemuk berlebih. Dua hari kemudian setelah gemuk berlebih terdistribusi, nilai turun kembali ke $0{,}42$ g. Latihan: jelaskan mengapa perubahan suhu ambien $15\,^\circ\text{C}$ dapat menggeser kesejajaran termal turbin.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan koreksi statistik regresi multivariabel.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan Bab 14 (integrasi petunjuk pelumasan dan termografi). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap lonjakan kecil musiman sebagai kegagalan mekanis baru sehingga menyebabkan pembongkaran sia-sia.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi kejadian khusus (event annotation) pada grafik tren</h3></summary>
  <p><strong>Catatan:</strong> Membuat riwayat mesin mudah dibaca oleh seluruh tim lintas pergantian shift dan tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan penanda teks langsung pada setiap perubahan operasi atau tindakan perawatan.</p>
  <h4>Poin bahasan</h4><p>Anotasi tanggal ganti bantalan, pelurusan poros, penyeimbangan, perubahan jenis oli, pembersihan impeler, atau perubahan beban desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Format anotasi ringkas: `[Tanggal] — [Aksi/Kejadian] — [No. Work Order]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tim: setiap kali pekerjaan mekanik pada mesin selesai, perbarui penanda <em>event</em> pada perangkat lunak dalam 2 hari kerja agar analis berikutnya tidak menafsirkan penurunan atau lompatan secara keliru.</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik tren memperlihatkan penurunan getaran tiba-tiba dari $4{,}2$ ke $1{,}4$ mm/s pada tanggal 10 Juli. Tanpa anotasi `10 Jul - Laser alignment - WO#4821`, analis baru bisa mengira sensor terpasang kendor saat pengambilan data Juli. Latihan: susun 3 jenis kejadian operasi yang wajib dicatat sebagai anotasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur disiplin pencatatan pada perangkat lunak CM; pengintegrasian API otomatis ke CMMS berada di lingkup Buku 39.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi jangka panjang dan audit program di Bab 19. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan grafik tren tanpa catatan sejarah perbaikan sehingga akar perubahan nilai hilang saat teknisi lama berpindah tugas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Membaca Domain Waktu dan Spektrum Dasar untuk Inspeksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu inspektor membaca gelombang waktu (time waveform) dan spektrum FFT dasar tanpa memasuki penurunan teori transformasi Fourier mendalam.</p>
  <details>
  <summary><h3>A. Konversi cepat kecepatan putar ke frekuensi dasar (1×)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bahasa operasi (r/min) dengan bahasa spektrum (Hz dan CPM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara cepat satuan r/min, Hz, CPM, dan orde putaran saat berdiri di depan mesin.</p>
  <h4>Poin bahasan</h4><p>r/min (putaran per menit); CPM (<em>cycles per minute</em>); Hz (<em>cycles per second</em>); orde (<em>orders</em>, kelipatan $1\times$).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_1\,(\text{Hz}) = N\,(\text{r/min}) / 60$; $f_1\,(\text{CPM}) = N$; Orde $k = f / f_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biasakan mengukur kecepatan putar aktual dengan <em>tachometer</em> atau mengonfirmasi <em>slip</em> motor induksi, jangan mengasumsikan tepat $1500$ atau $3000$ r/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 4-kutub 50 Hz tertulis $1475$ r/min pada <em>nameplate</em>. Frekuensi dasar $f_1 = 1475/60 = 24{,}58$ Hz. Harmonik $2\times = 49{,}17$ Hz dan $3\times = 73{,}75$ Hz. Latihan: hitung $1\times$, $2\times$, dan $3\times$ (dalam Hz) untuk pompa $2950$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk poros utama; rasio sabuk dan roda gigi diuraikan pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak membaca semua spektrum pada Bab 11–14. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kecepatan sinkron $1500$ r/min ($25$ Hz) alih-alih kecepatan aktual $1475$ r/min sehingga salah menandai puncak $2\times$ sebagai frekuensi listrik $50$ Hz.</p>
  </details>
  <details>
  <summary><h3>B. Membaca gelombang waktu (time waveform) untuk tumbukan, modulasi, dan pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Menemukan ciri cacat yang tidak jelas ketika hanya melihat puncak spektrum FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk khas sinus murni, harmonik bertumpuk, pulsa berulang periodik, modulasi amplitudo, dan gelombang terpotong (<em>truncation</em>).</p>
  <h4>Poin bahasan</h4><p>Tumbukan periodik (jarak waktu $\Delta t$ antara pulsa berhubungan dengan $f = 1/\Delta t$); modulasi amplitudo (selubung naik-turun lambat menandakan <em>beat</em> atau eksentrisitas); gelombang datar sepihak (<em>clipping/rub</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi tumbukan $f_{\text{imp}} = 1 / \Delta t$ (Hz), dengan $\Delta t$ dalam detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga cek visual gelombang waktu: (1) pastikan tidak ada <em>overload/clipping</em> instrumen; (2) ukur selang waktu $\Delta t$ antar-puncak benturan berulang; (3) periksa kesimetrisan puncak positif vs negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelombang waktu percepatan tampak tumbukan tajam setiap $\Delta t = 0{,}0125$ detik. Frekuensi tumbukannya adalah $f = 1/0{,}0125 = 80$ Hz. Bila kecepatan putar poros $20$ Hz, rasio orde adalah $80/20 = 4{,}0\times$ (indikasi kuat 4 tumbukan per putaran, misalnya cacat bantalan atau 4 baut/bilah). Latihan: hitung frekuensi jika $\Delta t = 0{,}008$ detik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan pola visual dasar; teknik pemisahan sinyal kompleks ada di rumpun Getaran Mekanik.</p>
  <h4>Keterkaitan</h4><p>Mendukung konfirmasi silang spektrum dasar di Bab 11–13. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gelombang waktu sama sekali saat memeriksa mesin berkecepatan rendah atau roda gigi yang penuh tumbukan singkat.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali harmonik, sub-harmonik, dan keluarga sideband pada spektrum</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan pola berulang di spektrum sebagai petunjuk mekanis spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan seri harmonik bulat ($1\times, 2\times, 3\times$), sub-harmonik ($0{,}5\times$), dan pita samping (<em>sideband</em>) di sekitar frekuensi pembawa.</p>
  <h4>Poin bahasan</h4><p>Harmonik (tanda kekakuan tidak linier atau kelonggaran); sub-harmonik pecahan (kelonggaran mekanik, gesekan, atau pusaran oli); <em>sideband</em> ($f_c \pm n f_m$, tanda modulasi oleh kecepatan poros atau beban).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{sb}} = f_c \pm n f_m$, di mana $f_c$ = frekuensi pembawa (carrier), $f_m$ = frekuensi modulasi, $n = 1, 2, 3, \ldots$</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi cepat: (1) aktifkan kursor harmonik di perangkat lunak pada $1\times$; (2) bila terdapat puncak tinggi di frekuensi tinggi, aktifkan kursor <em>sideband</em> untuk mengukur jarak $\Delta f$ antarpuncak di kiri dan kanannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Di sekitar puncak $\text{GMF} = 600$ Hz terlihat <em>sideband</em> simetris di $575$ Hz, $625$ Hz, $550$ Hz, dan $650$ Hz. Jarak $\Delta f = 25$ Hz cocok dengan kecepatan putar poros pinion ($1500$ r/min), menandakan cacat terlokalisasi pada roda gigi pinion tersebut. Latihan: tentukan $f_m$ jika puncak $480$ Hz diapit oleh $464$ dan $496$ Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus deret Fourier maupun teorema modulasi amplitudo-frekuensi penuh.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara langsung pada analisis roda gigi (Bab 12) dan bantalan (Bab 13). Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh puncak di luar $1\times$ sebagai derau acak tanpa memeriksa jarak selisih <em>sideband</em>.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan puncak sinkron (synchronous) dan non-sinkron (non-synchronous)</h3></summary>
  <p><strong>Catatan:</strong> Mempersempit daftar kemungkinan sumber gangguan dengan satu pertanyaan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah suatu puncak adalah kelipatan bilangan bulat dari kecepatan poros atau bukan.</p>
  <h4>Poin bahasan</h4><p>Puncak sinkron ($1\times, 2\times, 3\times, \ldots$): ketidakseimbangan, ketidaksejajaran, kelonggaran, poros bengkok, GMF, jumlah sudu; Puncak non-sinkron: frekuensi cacat bantalan gelinding (umumnya kelipatan desimal), frekuensi sabuk, frekuensi listrik ($2f_{\text{line}}$), atau resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio orde $O = f_{\text{puncak}} / f_1$. Bulat = sinkron; pecahan bukan kelipatan bulat sederhana = non-sinkron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis rasio orde pada setiap puncak dominan di lembar kerja inspeksi sebelum mulai menebak mode kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin berputar $f_1 = 25$ Hz, muncul dua puncak mencolok di $50$ Hz ($O = 2{,}00$, sinkron) dan $89{,}5$ Hz ($O = 3{,}58$, non-sinkron). Puncak $50$ Hz mengarah ke poros/kopling/listrik, sedangkan $89{,}5$ Hz khas untuk cacat lintasan luar bantalan gelinding (BPFO). Latihan: klasifikasikan puncak $74{,}4$ Hz pada poros $f_1 = 24{,}8$ Hz.</p>
  <h4>Batas Cakupan</h4><p>Perlu hati-hati pada motor sinkron/pompa dengan $2\times = 2f_{\text{line}}$ yang hampir berimpit.</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma pemilah pertama pada diagram alir diagnosis cepat Bab 16. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak $3{,}58\times$ berasal dari ketidaksejajaran poros tanpa memeriksa daftar frekuensi cacat bantalan.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan penanda frekuensi referensi di perangkat lunak (marker & cursors)</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pembacaan spektrum dan mengurangi salah hitung manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kursor harmonik, <em>sideband</em>, dan pustaka bantalan secara disiplin di layar analisis.</p>
  <h4>Poin bahasan</h4><p>Kursor tunggal, kursor harmonik, kursor <em>sideband</em>, penanda frekuensi bantalan/roda gigi, serta pemeriksaan toleransi selisih kecepatan $\pm 1$–$2\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas toleransi kecocokan frekuensi bantalan akibat selip mikro (<em>skidding/slip</em>) biasanya $\pm 1$–$2\%$ dari nilai teoretis katalog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi kecepatan putar aktual sebelum mengaktifkan pustaka bantalan; jika frekuensi teoretis meleset lebih dari 3%, curigai salah input r/min atau salah kode bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Katalog menghitung $\text{BPFO} = 107{,}5$ Hz untuk kecepatan $1500$ r/min. Karena beban berat, kecepatan aktual turun ke $1480$ r/min ($-1{,}33\%$), sehingga puncak aktual bergeser ke $106{,}1$ Hz — masih dalam toleransi pencocokan normal. Latihan: mengapa salah memasukkan kecepatan sebesar $5\%$ bisa membuat BPFI tertukar dengan harmonik lain?</p>
  <h4>Batas Cakupan</h4><p>Tidak mempromosikan merek perangkat lunak tertentu; berlaku universal pada penganalisis FFT modern.</p>
  <h4>Keterkaitan</h4><p>Menutup dasar pengolahan sinyal (Bab 10) sebelum membedah pola spesifik Bab 11–14. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Menggeser-geser kursor secara paksa agar cocok dengan puncak terbesar tanpa memverifikasi kode bantalan aktual di mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Konfirmasi Cepat dari Spektrum Dasar: 1×, 2×, dan Kelonggaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada pola konfirmasi cepat empat gangguan poros paling umum di pabrik (ketidakseimbangan, ketidaksejajaran, poros bengkok, dan kelonggaran mekanik) tanpa teori dinamika rotor kompleks.</p>
  <details>
  <summary><h3>A. Ketidakseimbangan massa (unbalance): tanda dominan 1× radial</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri khas ketidakseimbangan statik dan kopel sebelum mengirim perintah balancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan dominasi amplitudo $1\times$ pada arah radial dengan harmonik tinggi minimal.</p>
  <h4>Poin bahasan</h4><p>Puncak dominan $1\times$ (biasanya $> 80\%$ energi pita rendah); rasio $H$ dan $V$ tinggi sesuai kekakuan; arah aksial kecil kecuali pada rotor gantung (<em>overhung</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal $F = m e \omega^2$ (sebanding dengan kuadrat kecepatan putar $N^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: (1) pastikan tidak ada harmonik $2\times, 3\times, 4\times$ tinggi; (2) pastikan puncak $1\times$ bergerak tepat mengikuti perubahan r/min; (3) periksa secara visual adanya kerak/kotoran menempel pada bilah kipas sebelum menyeimbangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas sentrifugal $1500$ r/min ($25$ Hz) menunjukkan $1\times_H = 6{,}4$ mm/s, $1\times_V = 4{,}1$ mm/s, $1\times_A = 1{,}0$ mm/s, dan $2\times_H = 0{,}5$ mm/s. Rasio $2\times/1\times = 0{,}5/6{,}4 = 7{,}8\%$ — pola sangat khas ketidakseimbangan massa. Latihan: jika kipas yang sama diturunkan ke $1200$ r/min, berapa perkiraan penurunan gaya sentrifugal?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan penyeimbangan dua bidang maupun kelas mutu G (ISO 21940-11 hanya dirujuk untuk konfirmasi batas terima pasca-perbaikan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembedaan puncak sinkron (Bab 10.D) dan mendahului ketidaksejajaran (Bab 11.B). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penyeimbangan rotor pada kipas yang sebenarnya memiliki kelonggaran baut pondasi atau kotoran lengket tak merata.</p>
  </details>
  <details>
  <summary><h3>B. Ketidaksejajaran poros (misalignment): peran 2× dan arah aksial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketidaksejajaran sudut, sejajar (offset), dan kombinasi pada sambungan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perbandingan antara $1\times$ dan $2\times$ pada arah radial serta lonjakan arah aksial di kedua sisi kopling.</p>
  <h4>Poin bahasan</h4><p><em>Angular misalignment</em>: dominan $1\times$ dan $2\times$ arah aksial (beda fase $180^\circ$ melintasi kopling); <em>Parallel/offset misalignment</em>: dominan $2\times$ radial (sering $2\times \ge 1\times$); kombinasi keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio diagnostik awal $R_{2/1} = V_{2\times} / V_{1\times}$ pada arah radial dan rasio $A/R = V_A / \max(V_H, V_V)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konfirmasi: (1) bandingkan arah aksial di kedua bantalan sisi kopling; (2) periksa suhu karet/elemen kopling dengan termometer inframerah; (3) jika $V_A > 0{,}5\,V_R$ disertai $2\times$ kuat, rekomendasikan pemeriksaan <em>laser alignment</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa-$1500$ r/min menunjukkan $V_H: 1\times=2{,}1$, $2\times=3{,}4$ mm/s ($R_{2/1}=1{,}62$) dan $V_A: 1\times=3{,}8$, $2\times=2{,}9$ mm/s. Rasio $A/R$ tinggi dan $2\times$ melampaui $1\times$ mengarah kuat ke kombinasi ketidaksejajaran sudut dan offset. Latihan: sebutkan mengapa <em>thermal growth</em> perlu diperhitungkan pada turbin atau pompa air panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur teknis penggunaan <em>laser shaft alignment</em> atau metode <em>reverse dial indicator</em>.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemeriksaan silang Bab 11.C (poros bengkok) dan tindakan perbaikan Bab 17. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Langsung mendiagnosis ketidaksejajaran hanya dari $2\times$ tinggi pada motor listrik tanpa memeriksa apakah puncak itu sebenarnya $2f_{\text{line}}$.</p>
  </details>
  <details>
  <summary><h3>C. Poros bengkok (bent shaft) dan eksentrisitas dudukan bantalan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan poros bengkok dari ketidaksejajaran kopling sebelum membongkar kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai getaran $1\times$ dan $2\times$ aksial tinggi dengan beda fase khas antar-ujung rumah bantalan.</p>
  <h4>Poin bahasan</h4><p>Poros bengkok umumnya menghasilkan $1\times$ aksial sangat tinggi (jika bengkok di tengah) atau $2\times$ aksial (jika dekat kopling); perbedaan fase $180^\circ$ antara sisi atas dan bawah pada arah aksial di bantalan yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan mekanis: <em>Total Indicator Reading</em> (TIR) pada permukaan poros atau kopling saat diputar manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika inspeksi spektrum menunjukkan $1\times$ aksial melampaui $50\%$ amplitudo radial pada kedua bantalan satu mesin (bukan hanya melintasi kopling), lakukan pemeriksaan <em>dial indicator</em> pada poros saat mesin berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor $2980$ r/min menunjukkan $1\times_A = 5{,}2$ mm/s di kedua ujung (sisi kopling dan non-kopling) sementara $2\times_A = 0{,}6$ mm/s. Pola ini lebih konsisten dengan poros bengkok dibanding ketidaksejajaran kopling murni. Latihan: pemeriksaan fisik sederhana apa yang dilakukan saat <em>shutdown</em> untuk membedakan keduanya?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pengukuran fase dua kanal lanjutan dirujuk ke ISO 13373-3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.A–11.B. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Meluruskan kopling berkali-kali padahal getaran tinggi disebabkan poros rotor yang bengkok.</p>
  </details>
  <details>
  <summary><h3>D. Kelonggaran mekanik (looseness): deretan harmonik dan sub-harmonik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri khas kelonggaran baut pondasi, dudukan bantalan, dan kelonggaran internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan kelonggaran struktur (pondasi/<em>soft foot</em>) vs kelonggaran putar (celah bantalan/<em>bearing fit</em>).</p>
  <h4>Poin bahasan</h4><p>Kelonggaran struktur (Tipe A/B): $1\times, 2\times$ kuat, sering disertai perbedaan amplitudo besar antara rangka bawah dan pondasi; Kelonggaran putar (Tipe C): deretan panjang harmonik $1\times, 2\times, 3\times, \ldots, 8\times+$ serta sub-harmonik ($0{,}5\times, 1{,}5\times, 2{,}5\times$) dan lantai derau naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator rasio energi harmonik $H_r = \sqrt{\sum_{k=2}^{8} V_k^2} / V_{1\times}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lapangan: (1) lakukan uji perbandingan amplitudo baut atas vs pelat dasar (<em>phase/amplitude check</em>); (2) cek selisih amplitudo jika baut dikencangkan atau diuji getar ringan; (3) periksa gelombang waktu yang terpotong sepihak (<em>truncated waveform</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa $1480$ r/min memperlihatkan $1\times=2{,}0$, $2\times=1{,}8$, $3\times=1{,}5$, $4\times=1{,}2$, $5\times=0{,}9$, $6\times=0{,}6$ mm/s. Energi harmonik $\sqrt{1{,}8^2+1{,}5^2+1{,}2^2+0{,}9^2+0{,}6^2} = \sqrt{8{,}1} \approx 2{,}85$ mm/s, sehingga $H_r = 2{,}85/2{,}0 = 1{,}42$ ($> 1{,}0$!). Pola ini sangat khas kelonggaran mekanik parah. Latihan: mengapa meluruskan poros tidak menyelesaikan kasus <em>soft foot</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kekakuan baut struktur dengan metode elemen hingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat pemeriksaan sebelum menuduh cacat bantalan atau melakukan balancing. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyaknya harmonik $1\times$ sampai $8\times$ selalu berarti roda gigi rusak padahal mesin tidak memiliki <em>gearbox</em>.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan ketidakseimbangan, ketidaksejajaran, dan kelonggaran pada satu lembar periksa</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alat bantu ringkas agar inspektor tidak tertukar di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan matriks perbandingan arah, rasio $2\times/1\times$, harmonik tinggi, dan sub-harmonik.</p>
  <h4>Poin bahasan</h4><p>Tabel kriteria pembanding ringkas untuk konfirmasi cepat di lokasi; penanda bukti tambahan (<em>thermal</em>, <em>oil</em>, visual).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kecocokan pola kualitatif (Tinggi / Sedang / Rendah) untuk mendokumentasikan alasan diagnosis awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar: (1) nilai dominasi $1\times$; (2) nilai rasio $2\times/1\times$ dan arah aksial; (3) periksa keberadaan harmonik $\ge 3\times$ dan $0{,}5\times$; (4) jika pola bercampur, tulis 'dugaan ganda' dan jadwalkan verifikasi bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin menunjukkan $1\times_H=4{,}5$, $2\times_H=4{,}2$, $3\times_H=2{,}8$, $0{,}5\times=1{,}4$, dan $A=3{,}9$ mm/s. Jangan pilih satu penyebab saja; tulis dugaan utama 'kelonggaran mekanik disertai kemungkinan ketidaksejajaran' dan minta pemeriksaan baut dasar sebelum <em>laser alignment</em>. Latihan: susun urutan koreksi yang benar antara kencangkan baut dasar, <em>alignment</em>, dan <em>balancing</em>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyaringan awal lapangan; kasus kompleks memerlukan analis Cat III/IV.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 11 dan mempersiapkan Bab 12 (transmisi sabuk dan roda gigi). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu label diagnosis tunggal pada mesin yang jelas memperlihatkan tanda dua gangguan sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Konfirmasi Cepat Sistem Transmisi: Roda Gigi dan Sabuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pembacaan frekuensi gear mesh (GMF) beserta sideband-nya serta frekuensi dasar sabuk/pulley untuk menemukan keausan atau ketidaksejajaran transmisi secara praktis.</p>
  <details>
  <summary><h3>A. Menghitung dan menemukan frekuensi gear mesh (GMF)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui letak puncak kerja normal roda gigi pada spektrum sebelum menilai kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung GMF dari kecepatan putar dan jumlah gigi roda gigi penggerak maupun yang digerakkan.</p>
  <h4>Poin bahasan</h4><p><em>Gear mesh frequency</em> (GMF) selalu ada pada kotak roda gigi normal akibat deformasi kontak gigi; nilainya identik dilihat dari kedua poros yang saling bertautan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{GMF} = Z_1 \cdot f_1 = Z_2 \cdot f_2$, dan $f_2 = f_1 \cdot (Z_1 / Z_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dulu apakah GMF berada dalam rentang $F_{\text{max}}$ rekaman (Bab 6.A); bandingkan tinggi puncak GMF terhadap baseline beban yang sama karena GMF sangat sensitif terhadap torsi beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah <em>gearbox</em> memiliki pinion $Z_1 = 21$ gigi berputar pada $N_1 = 1480$ r/min ($f_1 = 24{,}67$ Hz) yang menggerakkan roda gigi $Z_2 = 63$ gigi. Maka kecepatan poros keluar $f_2 = 24{,}67 \times (21/63) = 8{,}22$ Hz ($493{,}3$ r/min), dan $\text{GMF} = 21 \times 24{,}67 = 518{,}0$ Hz. Latihan: hitung GMF jika $Z_1 = 18$, $Z_2 = 54$, dan $N_1 = 1800$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis tegangan lentur/pitting gigi AGMA secara perancangan.</p>
  <h4>Keterkaitan</h4><p>Meneruskan perhitungan orde (Bab 10.A) ke komponen transmisi mekanis. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Panik melihat puncak GMF yang muncul saat beban naik dari 40% ke 95% tanpa memeriksa apakah muncul <em>sideband</em>.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan sideband di sekitar GMF untuk menemukan gigi cacat atau eksentrisitas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan poros mana (penggerak atau keluaran) yang bermasalah tanpa membongkar kotak roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur jarak frekuensi ($\Delta f$) di kiri dan kanan puncak GMF beserta harmoniknya ($2\times\text{GMF}, 3\times\text{GMF}$).</p>
  <h4>Poin bahasan</h4><p>Keausan gigi merata menaikkan amplitudo GMF dan harmoniknya; gigi patah/retak lokal atau eksentrisitas memunculkan <em>sideband</em> pada jarak $\pm n f_{\text{poros}}$ di sekitar GMF.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{sb}} = k \cdot \text{GMF} \pm n \cdot f_{\text{cacat}}$ ($k = 1, 2, 3$; $n = 1, 2, \ldots$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konfirmasi: (1) kunci kursor di GMF; (2) ukur selisih $\Delta f$ antar-puncak sisi terdekat; (3) cocokkan $\Delta f$ dengan $f_1$ atau $f_2$ untuk menunjuk poros tersangka; (4) konfirmasi dengan gelombang waktu (pulsa berulang tiap satu putaran poros).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus GMF $= 518$ Hz ($f_1 = 24{,}67$ Hz, $f_2 = 8{,}22$ Hz), terlihat deretan <em>sideband</em> jelas di $509{,}8$ Hz, $526{,}2$ Hz, $501{,}6$ Hz, $534{,}4$ Hz. Jarak $\Delta f = 8{,}2$ Hz cocok dengan $f_2$ — menunjukkan cacat atau eksentrisitas berada pada roda gigi besar (poros keluaran). Latihan: jika muncul <em>sideband</em> pada $493{,}3$ dan $542{,}7$ Hz, poros mana yang dicurigai?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk <em>gearbox</em> satu hingga dua tingkat umum; roda gigi planet (<em>planetary gearbox</em>) memiliki aturan superposisi kompleks di luar lingkup ringkas ini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep <em>sideband</em> dari Bab 10.C dan dapat disandingkan dengan analisis oli/partikel aus (Buku 34). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua puncak kecil di sekitar GMF adalah derau elektronik tanpa mengecek apakah jaraknya sama dengan $f_1$ atau $f_2$.</p>
  </details>
  <details>
  <summary><h3>C. Mengenal hunting tooth frequency pada pasangan roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi pola tumbukan periodik yang sangat lambat saat satu gigi khusus bertemu gigi lawannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi pertemuan ulang dua gigi yang sama (<em>hunting tooth</em>).</p>
  <h4>Poin bahasan</h4><p>Terjadi ketika kedua gigi bertemu periodik (misal cacat pada satu gigi pinion dan satu gigi roda besar); sering terdengar sebagai suara dentuman berirama lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{HT} = \text{GMF} \cdot \text{FPB}(Z_1, Z_2) / (Z_1 \cdot Z_2)$, di mana FPB = faktor persekutuan terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan gelombang waktu panjang ($5$–$10$ detik) bila suara dentuman lambat terdengar untuk memverifikasi jarak waktu $T_{HT} = 1 / f_{HT}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $Z_1 = 20$ dan $Z_2 = 61$ ($\text{FPB} = 1$) pada $f_1 = 25$ Hz ($\text{GMF} = 500$ Hz), $f_{HT} = 500 \times 1 / (20 \times 61) = 0{,}410$ Hz (satu tumbukan setiap $2{,}44$ detik!). Latihan: mengapa desainer roda gigi biasanya memilih jumlah gigi koprima ($\text{FPB} = 1$)?</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengenalan pola lapangan untuk teknisi inspeksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12.A–12.B. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Merekam hanya $1$ detik gelombang waktu sehingga tumbukan lambat tiap $2{,}4$ detik tidak pernah tertangkap.</p>
  </details>
  <details>
  <summary><h3>D. Frekuensi sabuk (belt frequency) dan indikasi sabuk aus atau tak sejajar</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gangguan sabuk-pulley dari kerusakan bantalan motor atau kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi lintasan satu keliling penuh sabuk ($f_b$) dan mengenal tanda ketidaksejajaran pulley.</p>
  <h4>Poin bahasan</h4><p>Frekuensi sabuk selalu lebih rendah dari kecepatan pulley (biasanya $0{,}3$–$0{,}7\times$); sabuk retak/kaku memunculkan $1\times f_b, 2\times f_b, 3\times f_b$; pulley tak sejajar memunculkan $1\times$ aksial tinggi pada motor maupun kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_b = \pi \cdot D \cdot f_{\text{pulley}} / L_b$, di mana $D$ = diameter jarak bagi (pitch diameter) pulley dan $L_b$ = panjang keliling sabuk (satuan panjang sama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: (1) pastikan tidak ada selip sabuk berlebih; (2) periksa kesesuaian puncak sub-sinkron dengan $f_b$ dan harmoniknya; (3) periksa suhu permukaan sabuk dan keselarasan bidang pulley secara visual/laser saat berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pulley motor $D = 200$ mm berputar pada $N = 1480$ r/min ($f_1 = 24{,}67$ Hz) dengan sabuk panjang $L_b = 2000$ mm. Maka $f_b = \pi (200)(24{,}67) / 2000 = 7{,}75$ Hz ($465$ CPM). Jika muncul puncak dominan di $7{,}7$ Hz dan $15{,}5$ Hz, curigai sabuk aus, retak, atau sambungan kaku. Latihan: hitung $f_b$ jika $D = 250$ mm, $L_b = 2500$ mm, $N = 1500$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain daya transmisi sabuk-V atau perhitungan gaya tarik awal dinamis penuh.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri analisis komponen transmisi sebelum masuk ke bantalan gelinding (Bab 13). Sumber: ISO 13373-5:2020, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 5: Diagnostic techniques for fans and blowers.</p>
  <h4>Kesalahan umum</h4><p>Mengganti bantalan motor karena ada puncak sub-sinkron $7{,}7$ Hz tanpa menyadari nilainya persis sama dengan $f_b$ sabuk.</p>
  </details>
  <details>
  <summary><h3>E. Pulley eksentrik dan resonansi sabuk (belt whip)</h3></summary>
  <p><strong>Catatan:</strong> Menangani puncak berulang di frekuensi putar dan harmonik kecil akibat ketegangan sabuk yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pulley eksentrik (gaya radial dominan searah lintasan sabuk) dari ketidakseimbangan rotor biasa.</p>
  <h4>Poin bahasan</h4><p>Pulley eksentrik menghasilkan puncak $1\times$ tinggi terutama sepanjang garis tarik sabuk dan tidak hilang bila dicoba diseimbangkan tanpa memperbaiki sumbu pulley; sabuk kendor dapat bergetar di dekat frekuensi natural lenturnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengamatan arah: bandingkan amplitudo searah lintasan sabuk vs tegak lurus lintasan sabuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa secara visual menggunakan lampu <em>stroboscope</em> atau saat mesin berhenti (<em>runout</em> pulley dengan <em>dial indicator</em>) bila $1\times$ tinggi muncul tajam tepat di sumbu tarikan sabuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas penggerak sabuk menunjukkan $1\times$ sebesar $7{,}2$ mm/s tepat sejajar garis sabuk, namun hanya $1{,}8$ mm/s tegak lurus garis sabuk. Indikasi kuat mengarah ke pulley eksentrik atau ketegangan sabuk berlebih, bukan ketidakseimbangan murni. Latihan: bahaya apa yang muncul bagi umur bantalan jika sabuk dipasang terlalu kencang?</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemeriksaan lapangan inspeksi getaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12.D dan terhubung ke rekomendasi koreksi mekanik di Bab 17. Sumber: ISO 13373-5:2020, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 5: Diagnostic techniques for fans and blowers.</p>
  <h4>Kesalahan umum</h4><p>Terus menambahkan bobot penyeimbang pada kipas ketika masalah utamanya adalah pulley motor yang terpasang miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Deteksi Dini Cacat Bantalan Gelinding Tanpa Teori Penuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan tahapan praktis membaca kerusakan bantalan bola/rol dari tahap ultrasonik/akselerasi tinggi hingga munculnya frekuensi BPFO, BPFI, BSF, dan FTF pada spektrum dasar dan envelope.</p>
  <details>
  <summary><h3>A. Empat frekuensi cacat geometris bantalan (BPFO, BPFI, BSF, FTF)</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti fisik setiap frekuensi cacat agar tahu bagian bantalan mana yang mulai aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola dan orde khas keempat frekuensi bantalan dari dimensi atau tabel katalog.</p>
  <h4>Poin bahasan</h4><p>BPFO (lintasan luar diam, paling sering muncul); BPFI (lintasan dalam berputar, sering disertai <em>sideband</em> $1\times$); BSF (elemen bola/rol); FTF (sangkar/<em>cage</em>, selalu $< 0{,}5\times$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{BPFO} = \frac{n}{2} f_1 \left(1 - \frac{d}{D}\cos\alpha\right)$; $\text{BPFI} = \frac{n}{2} f_1 \left(1 + \frac{d}{D}\cos\alpha\right)$; $\text{FTF} = \frac{1}{2} f_1 \left(1 - \frac{d}{D}\cos\alpha\right)$; $\text{BSF} = \frac{D}{2d} f_1 \left[1 - \left(\frac{d}{D}\cos\alpha\right)^2\right]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di lapangan, selalu ambil nilai eksak dari pustaka kode bantalan (misal `6312-2Z`). Rumus di atas digunakan hanya untuk verifikasi bila katalog tak tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bantalan bola ($n = 8$, $d = 15$ mm, $D = 75$ mm, $\alpha = 0^\circ$) berputar pada $f_1 = 25$ Hz ($1500$ r/min). Maka $d/D = 0{,}2$, sehingga $\text{BPFO} = 4(25)(0{,}8) = 80{,}0$ Hz ($3{,}2\times$); $\text{BPFI} = 4(25)(1{,}2) = 120{,}0$ Hz ($4{,}8\times$); $\text{FTF} = 0{,}5(25)(0{,}8) = 10{,}0$ Hz ($0{,}4\times$); $\text{BSF} = (75/30)(25)(1-0{,}04) = 60{,}0$ Hz ($2{,}4\times$). Latihan: periksa apakah selalu benar bahwa $\text{BPFO} + \text{BPFI} = n \cdot f_1$?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi tanpa selip berlebih (<em>pure rolling</em>); selip nyata biasanya menggeser puncak $\pm 1$–$2\%$.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi identifikasi cacat bantalan di Bab 13.B–13.E. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan aturan kasar 'BPFO selalu 3,5×' tanpa memeriksa jumlah bola dan rasio $d/D$ bantalan sesungguhnya.</p>
  </details>
  <details>
  <summary><h3>B. Empat tahap evolusi kegagalan bantalan gelinding</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa mendesak sebuah bantalan harus diganti agar tidak terlalu dini maupun terlambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kemajuan kerusakan bantalan dari Tahap 1 (sangat dini) ke Tahap 4 (kritis/siap macet).</p>
  <h4>Poin bahasan</h4><p>Tahap 1: energi sangat tinggi ($> 5$–$20$ kHz, ultrasonik/<em>stress wave</em>, tak terlihat di kecepatan); Tahap 2: frekuensi natural bantalan ($500$–$2000$ Hz) berbunyi; Tahap 3: frekuensi BPFO/BPFI dan harmonik muncul jelas di spektrum kecepatan; Tahap 4: lantai derau lebar naik tajam, harmonik $1\times$ membesar, frekuensi diskrit bisa mulai kabur.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi dari Tahap 1 ke Tahap 4 biasanya mengikuti laju percepatan eksponensial pada sisa umur pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan praktis: Tahap 1 = periksa pelumasan & tandai; Tahap 2 = pantau rutin & rencanakan suku cadang; Tahap 3 = jadwalkan penggantian terencana (jangan tunggu Tahap 4!); Tahap 4 = hentikan/ganti sesegera mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor pompa menunjukkan <em>overall</em> kecepatan masih tenang ($1{,}8$ mm/s), tetapi <em>envelope acceleration</em> melonjak $3\times$ dan memunculkan puncak jelas di BPFO. Ini berada di awal Tahap 2–3 — waktu terbaik memesan bantalan dan menjadwalkan penggantian tanpa gangguan produksi. Latihan: mengapa berbahaya menunggu angka kecepatan melampaui Zona D untuk mengganti bantalan gelinding?</p>
  <h4>Batas Cakupan</h4><p>Jendela waktu absolut tiap tahap bervariasi sangat luas bergantung beban, kecepatan, dan pelumasan.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke kurva P-F di Bab 1.A dan penjadwalan perbaikan di Bab 17. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bantalan sehat hanya karena suhu rumah bantalan masih terasa hangat normal dan angka mm/s masih di Zona B.</p>
  </details>
  <details>
  <summary><h3>C. Pengenalan praktis teknik enveloping/demodulasi untuk cacat dini</h3></summary>
  <p><strong>Catatan:</strong> Mengeluarkan sinyal tumbukan kecil bantalan dari kebisingan getaran poros yang keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur kerja 3-langkah <em>enveloping</em> (filter lolos tinggi/pita, penyearahan, dan FFT frekuensi rendah) tanpa penurunan matematis penuh.</p>
  <h4>Poin bahasan</h4><p><em>Envelope acceleration</em> (sering dinamai gE, PeakVue, atau Demod); membutuhkan pemasangan sensor kaku (<em>stud</em> atau magnet kuat pada permukaan bersih).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang filter pita tinggi tipikal: misalnya $500$–$10000$ Hz atau $1000$–$20000$ Hz bergantung kecepatan poros dan instrumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasangkan hasil <em>envelope</em> dengan spektrum kecepatan standar dan gelombang waktu percepatan agar tidak salah menafsirkan derau pelumasan kering atau kavitasi sebagai cacat lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin berputar $1500$ r/min dengan <em>unbalance</em> sedang, puncak $1\times$ menutupi puncak BPFO $80$ Hz yang hanya bernilai $0{,}15$ mm/s di spektrum kecepatan. Setelah diuji dengan <em>envelope acceleration</em> (filter pita $2$–$10$ kHz), puncak $80$ Hz beserta harmonik $160$ Hz dan $240$ Hz menonjol tajam jauh di atas lantai derau. Latihan: sebutkan syarat pemasangan transduser agar <em>envelope</em> memberikan data akurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian filter elektronik demodulator (lihat Buku 40).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembacaan <em>crest factor</em> (Bab 5.D). Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Memakai metode <em>hand-held probe</em> saat mengukur <em>envelope acceleration</em> frekuensi tinggi sehingga sinyal tumbukan tidak pernah sampai ke sensor.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan cacat bantalan dari pelumasan kurang atau kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penggantian bantalan prematur ketika masalahnya sebenarnya hanya pelumas kering atau kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan antara lantai derau lebar acak (<em>haystack</em>) tanpa puncak diskrit vs puncak harmonik BPFO/BPFI tajam.</p>
  <h4>Poin bahasan</h4><p>Pelumasan kurang/kering: kenaikan energi frekuensi tinggi berbentuk bukit lebar (<em>broadband</em>) pada $\sim 1$–$5$ kHz tanpa puncak diskrit berulang; dapat turun kembali setelah pelumasan ulang yang benar.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi respons pasca-pelumasan: ukur ulang setelah 24–48 jam kerja normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terlihat bukit frekuensi tinggi tanpa puncak BPFO/BPFI yang tajam: (1) periksa jadwal dan kuantitas <em>grease</em> terakhir; (2) lakukan pelumasan terkontrol; (3) ukur ulang keesokan harinya sebelum menerbitkan perintah ganti bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan motor menunjukkan bukit <em>noise floor</em> pada $1{,}8$–$4$ kHz dengan akselerasi RMS naik dari $0{,}6$ g ke $1{,}8$ g, namun tidak tampak puncak BPFO/BPFI pada spektrum <em>envelope</em>. Setelah teknisi menambahkan pelumas sesuai takaran OEM dan diukur ulang 48 jam kemudian, akselerasi turun menjadi $0{,}7$ g. Latihan: apa yang terjadi jika bantalan justru diisi <em>grease</em> terlalu penuh (<em>over-greasing</em>)?</p>
  <h4>Batas Cakupan</h4><p>Pengujian kimia kualitas pelumas atau partikel keausan dirujuk ke Buku 34 (Analisis Oli).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9.D (bias pelumasan pada tren). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar dan mengganti bantalan yang hanya kering pelumas.</p>
  </details>
  <details>
  <summary><h3>E. Pola cacat lintasan dalam (BPFI) dengan sideband 1×</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa BPFI hampir selalu tampil lebih lemah di rumah bantalan namun lebih cepat merusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pita samping $\pm 1\times$ di sekitar puncak BPFI akibat titik cacat yang masuk-keluar zona beban setiap satu putaran poros.</p>
  <h4>Poin bahasan</h4><p>BPFI terletak pada cincin dalam yang berputar sehingga jarak rambat ke sensor berubah tiap putaran dan titik cacat hanya tertumbuk keras saat melewati zona beban; hal ini memodulasi amplitudo BPFI sebesar $1\times$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{tampak}} = k \cdot \text{BPFI} \pm n \cdot f_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan kemunculan puncak BPFI dengan <em>sideband</em> $1\times$ pada kecepatan $f_1$: meski amplitudonya sering tampak lebih kecil daripada BPFO pada kondisi keparahan sama, jalur perambatannya melalui banyak antarmuka sehingga harus ditanggapi lebih serius.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus Bab 13.A ($f_1 = 25$ Hz, $\text{BPFI} = 120$ Hz), spektrum <em>envelope</em> memperlihatkan puncak di $120$ Hz diapit oleh $95$ Hz dan $145$ Hz (jarak $\pm 25$ Hz). Pola ini menegaskan kerusakan berada pada lintasan dalam bantalan. Latihan: mengapa BPFO biasanya tidak memiliki <em>sideband</em> $1\times$ sekuat BPFI pada kondisi beban radial seragam?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila cincin dalam yang berputar dan beban radial dominan tetap (sebagian besar motor/pompa industri).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan bantalan gelinding sebelum integrasi gejala listrik dan hidraulik di Bab 14. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan puncak BPFI kecil karena mengira getaran jauh lebih lemah dibanding puncak BPFO pada mesin lain.</p>
  </details>
  <details>
  <summary><h3>F. Bantalan rol selongsong/tapered dan efek beban aksial pada spektrum</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan pembacaan frekuensi cacat bantalan pada pompa dorong aksial dan kotak roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana sudut kontak ($\alpha > 0$) menggeser posisi BPFO, BPFI, dan BSF dibanding bantalan bola alur dalam biasa.</p>
  <h4>Poin bahasan</h4><p>Pengaruh sudut kontak $\alpha$ terhadap nilai $\cos\alpha$; kenaikan sensitivitas aksial ketika beban dorong tinggi memicu cacat pada satu baris rol.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kontak $\alpha$ (derajat); untuk bantalan rol tirus/bola kontak sudut, $\alpha > 0^\circ$ sehingga $\cos\alpha < 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pilih kode bantalan persis pada pustaka perangkat lunak — jangan mengganti bantalan rol tirus dengan bantalan bola berjumlah elemen sama karena perbedaan $\alpha$ menggeser frekuensi cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan kontak sudut ($n = 12, d/D = 0{,}2, \alpha = 40^\circ, \cos 40^\circ = 0{,}766$) berputar $f_1 = 25$ Hz: $\text{BPFO} = 6(25)(1 - 0{,}2 \times 0{,}766) = 150(0{,}8468) = 127{,}0$ Hz. Jika keliru dianggap $\alpha = 0^\circ$, hitungan menjadi $150(0{,}8) = 120{,}0$ Hz (meleset $5{,}5\%$!). Latihan: mengapa cacat bantalan kontak sudut sering muncul paling kuat di arah aksial?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk geometri bantalan gelinding standar tanpa selip sangkar ekstrem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13.A–13.E pada konteks pompa dan <em>gearbox</em> industri. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Memakai perhitungan sudut kontak nol untuk bantalan pompa vertikal yang membawa beban aksial berat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pola Gangguan Spesifik Mesin: Motor Listrik, Pompa, dan Kipas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tanda getaran dasar pada tiga kelas mesin industri paling banyak dijumpai di pabrik (motor induksi, pompa sentrifugal, dan kipas/blower) sebagai pelengkap pemeriksaan mekanis.</p>
  <details>
  <summary><h3>A. Motor induksi: membedakan gangguan listrik (2× frekuensi jala-jala) dari mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah diagnosis antara ketidaksejajaran poros dan masalah celah udara stator-rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan uji putus daya sesaat (<em>power-off coast-down test</em>) dan pemisahan frekuensi $2f_{\text{line}}$ dari $2\times$.</p>
  <h4>Poin bahasan</h4><p>Pada jala-jala $50$ Hz, $2f_{\text{line}} = 100$ Hz; pada $60$ Hz, $2f_{\text{line}} = 120$ Hz. Gangguan listrik (eksentrisitas stator, kaki longgar mengubah celah udara, atau rotor batang patah) menghilang seketika saat sakelar daya diputus.</p>
  <h4>Definisi &amp; notasi</h4><p>Motor 2-kutub 50 Hz ($N \approx 2970$ r/min, $f_1 = 49{,}5$ Hz): $2\times = 99{,}0$ Hz sangat dekat dengan $2f_{\text{line}} = 100{,}0$ Hz (selisih hanya $1{,}0$ Hz!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga cek praktis: (1) pastikan resolusi spektral $\Delta f \le 0{,}3$ Hz untuk memisahkan $2\times$ dari $2f_{\text{line}}$; (2) periksa frekuensi selip ($f_s = N_{\text{sinkron}} - N_{\text{aktual}}$) dan <em>pole pass frequency</em> ($PPF = p \cdot f_s$); (3) bila aman, lakukan uji <em>power-off</em>: puncak listrik langsung jatuh seketika.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 2-kutub 50 Hz ($N = 2970$ r/min) menunjukkan puncak tajam $3{,}8$ mm/s di dekat $100$ Hz. Dengan LOR tinggi ($\Delta f = 0{,}25$ Hz), puncak tepat terbaca di $100{,}0$ Hz dan langsung lenyap saat tombol <em>stop</em> ditekan sementara poros masih berputar. Ini menegaskan masalah listrik/celah udara, bukan ketidaksejajaran kopling. Latihan: hitung $PPF$ untuk motor 4-kutub 50 Hz dengan kecepatan aktual $1480$ r/min ($N_s = 1500$).</p>
  <h4>Batas Cakupan</h4><p>Analisis tanda arus motor (MCSA) mendalam berada di luar lingkup buku ini (lihat peta Buku 32).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan resolusi spektral (Bab 6.B) dengan kasus nyata pabrik. Sumber: ISO 13373-9:2017, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 9: Diagnostic techniques for electric motors.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resolusi kasar ($\Delta f = 2$ Hz) sehingga puncak $99$ Hz dan $100$ Hz menyatu dan selalu disimpulkan sebagai ketidaksejajaran.</p>
  </details>
  <details>
  <summary><h3>B. Pompa sentrifugal: blade pass frequency (BPF) dan indikasi kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gaya hidraulik impeler agar tidak tertukar dengan kerusakan bantalan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung BPF dari jumlah sudu impeler dan mengenali gejala pita lebar kavitasi.</p>
  <h4>Poin bahasan</h4><p>BPF (<em>blade pass frequency</em>) selalu muncul wajar pada pompa; meningkat tajam bila jarak impeler ke <em>volute/cutwater</em> tidak tepat atau aliran keluar jauh dari titik efisiensi terbaik (BEP). Kavitasi memunculkan derau lebar frekuensi tinggi (<em>broadband</em>) disertai bunyi seperti kerikil.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{BPF} = Z_b \cdot f_1$, di mana $Z_b$ = jumlah sudu (<em>vanes/blades</em>) impeler.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konfirmasi hidraulik: (1) cek BPF saat katup keluar digeser mendekati BEP; (2) bila derau frekuensi tinggi turun saat tekanan isap dinaikkan (NPSH tersedia bertambah), gejala kavitasi terkonfirmasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa $2950$ r/min ($f_1 = 49{,}17$ Hz) memiliki $Z_b = 5$ sudu sehingga $\text{BPF} = 5 \times 49{,}17 = 245{,}8$ Hz. Selain puncak $245{,}8$ Hz yang sedang, muncul derau acak lebar di $1{,}5$–$6$ kHz dan suara berderak di rumah pompa. Setelah saringan isap yang tersumbat dibersihkan, derau turun $70\%$. Latihan: hitung BPF untuk kipas 7 bilah berputar pada $1200$ r/min.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan NPSH desain hidraulik pipa maupun kurva kinerja pompa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembedaan derau lebar dari pelumasan bantalan kering (Bab 13.D). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Mengganti bantalan pompa berulang kali padahal kerusakan dipicu oleh kavitasi terus-menerus akibat aliran isap tercekik.</p>
  </details>
  <details>
  <summary><h3>C. Kipas dan blower industri: kotoran menempel, erosi, dan resonansi rangka</h3></summary>
  <p><strong>Catatan:</strong> Menangani sifat khusus kipas besar berkecepatan sedang yang sangat peka terhadap penumpukan debu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pola ketidakseimbangan akibat penumpukan material (<em>build-up</em>) dan tanda resonansi pada saluran atau rangka baja ringan.</p>
  <h4>Poin bahasan</h4><p>Kipas industri (exhaust/ID fan) sering mengalami kenaikan $1\times$ secara bertahap akibat debu/kerak tak merata; resonansi struktur menunjukkan puncak tajam yang sangat sensitif terhadap perubahan kecepatan kecil (misal $\pm 5\%$ pada VFD).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji sensitivitas kecepatan sederhana pada VFD: periksa apakah amplitudo turun drastis saat kecepatan digeser sedikit keluar dari pita resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) sebelum melakukan <em>balancing</em> lapangan, selalu inspeksi visual dan bersihkan seluruh bilah kipas; (2) catat arah dominan (resonansi sering sangat dominan di satu sumbu saja, misalnya horizontal $10\times$ lebih besar daripada vertikal).</p>
  <h4>Contoh &amp; latihan</h4><p><em>Exhaust fan</em> VFD menunjukkan $1\times_H = 9{,}2$ mm/s pada $1320$ r/min, namun saat diturunkan sedikit ke $1240$ r/min ($-6\%$), getaran jatuh tajam ke $2{,}4$ mm/s ($-74\%$). Karena penurunan gaya $N^2$ hanya $(1240/1320)^2 = 0{,}88$ ($-12\%$), lonjakan tersebut membuktikan adanya resonansi struktur di dekat $22$ Hz. Latihan: mengapa membersihkan bilah kipas wajib dilakukan sebelum penyeimbangan?</p>
  <h4>Batas Cakupan</h4><p>Analisis modal penuh rangka baja dan desain peredam getaran dirujuk ke rumpun Getaran Mekanik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi kekakuan pondasi (Bab 7.B). Sumber: ISO 13373-5:2020, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 5: Diagnostic techniques for fans and blowers.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan <em>balancing</em> berulang kali di atas kecepatan resonansi struktur tanpa memperbaiki kekakuan dudukan.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi petunjuk visual, suara, dan suhu untuk konfirmasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ketepatan diagnosis tanpa menunggu uji laboratorium yang memakan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pembacaan getaran dengan pengecekan panca indra terarah saat berjalan di rute.</p>
  <h4>Poin bahasan</h4><p>Suhu rumah bantalan naik cepat (gesekan/kegagalan pelumasan); bau ozon/terbakar (motor listrik); suara mendesis/kerikil (kavitasi); suara mendengung berirama (<em>beat</em> dua mesin kembar berkecepatan hampir sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga parameter lapangan pendukung: suhu (°C), suara (dengung/ketuk/kerikil), dan kondisi visual (rembesan oli, debu karet kopling).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pengamatan lapangan ringkas di kolom catatan rute: misalnya 'debu karet hitam di bawah kopling' menjadi bukti tambahan kuat untuk ketidaksejajaran poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspektor menemukan getaran $2\times$ dan aksial naik pada pompa, lalu melihat serpihan karet hitam tepat di bawah pelindung kopling dan suhu rumah kopling $18\,^\circ\text{C}$ lebih panas dari biasanya. Bukti gabungan ini menaikkan keyakinan rekomendasi <em>laser alignment</em> secara drastis. Latihan: sebutkan gejala visual pada kopling gigi yang kekurangan gemuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi termografi inframerah kuantitatif penuh maupun analisis oli laboratorium (Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menggarisbawahi keunggulan inspeksi rute manual (Bab 3.A). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis spektrum di depan layar komputer tanpa membaca catatan visual/bau/suara yang direkam di lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Kompresor dan mesin berpenggerak VFD: efek pergeseran kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesulitan membandingkan spektrum pada mesin yang kecepatan kerjanya terus berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan analisis berbasis orde (<em>order-based</em>) lebih tepat daripada Hz tetap.</p>
  <h4>Poin bahasan</h4><p>Pada VFD, jika kecepatan berubah 10%, semua frekuensi $1\times$, GMF, BPF, dan BPFO ikut bergeser 10%; spektrum yang tampak buram (<em>smeared</em>) sering terjadi akibat perubahan kecepatan selama proses <em>averaging</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Orde $O = f / f_1$ (tidak berubah terhadap variasi kecepatan putar poros).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis: (1) pastikan kecepatan stabil minimal selama durasi $T_{\text{akuisisi}}$; (2) catat r/min aktual di setiap titik data; (3) hindari mencampurkan tren <em>overall</em> pada $60\%$ kecepatan dengan $100\%$ kecepatan tanpa anotasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor udara VFD diukur pada $1800$ r/min minggu lalu dan $1350$ r/min minggu ini. Puncak BPFO bergeser dari $120$ Hz ke $90$ Hz. Di sumbu Hz tampak seperti dua puncak baru berbeda, tetapi di sumbu orde keduanya persis berada pada $4{,}0\times$. Latihan: apa yang terjadi pada spektrum jika VFD berubah kecepatan $15\%$ saat alat sedang mengambil 4 rata-rata?</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi perangkat keras <em>tachometer tracking</em> dirujuk ke Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan memperlihatkan interaksi kondisi operasi dan spektrum dasar. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Memicu peringatan 'muncul puncak baru' padahal hanya pergeseran frekuensi akibat VFD turun kecepatan.</p>
  </details>
  <details>
  <summary><h3>F. Bising getaran pada motor dengan rotor batang patah (broken rotor bar)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri awal masalah kelistrikan rotor motor induksi sebelum motor gagal start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pita samping frekuensi lintasan kutub ($PPF$) di sekitar $1\times$ dan harmoniknya.</p>
  <h4>Poin bahasan</h4><p>Pita samping $f_1 \pm n \cdot PPF$ (jarak sangat rapat, umumnya $0{,}3$–$2$ Hz di sekitar $1\times$); terdengar sebagai denyutan suara naik-turun seirama dengan selip motor saat beban tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_s = N_{\text{sinkron}} - N_{\text{aktual}}$ (r/min atau Hz); $PPF = p \cdot f_s$ (dengan $p$ = jumlah kutub motor, misal $p=4$ untuk motor 4-kutub).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan resolusi tinggi (LOR 1600–3200 dengan $F_{\text{max}} \le 200$ Hz) pada beban motor minimal 75%; bila <em>sideband</em> $PPF$ tampak jelas, rekomendasikan uji MCSA lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 4-kutub 50 Hz ($N_s = 1500$ r/min) bekerja pada $N = 1480$ r/min ($f_1 = 24{,}67$ Hz). Selip $f_s = (1500 - 1480)/60 = 0{,}333$ Hz, sehingga $PPF = 4 \times 0{,}333 = 1{,}333$ Hz. Pita samping muncul di $24{,}67 \pm 1{,}33 = 23{,}33$ Hz dan $26{,}00$ Hz. Latihan: berapa resolusi $\Delta f$ minimum agar <em>sideband</em> ini terpisah tajam dari $1\times$?</p>
  <h4>Batas Cakupan</h4><p>Konfirmasi kuantitatif tingkat keparahan batang patah wajib menggunakan analisis arus motor (MCSA).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14.A tentang pemeriksaan getaran motor listrik. Sumber: ISO 13373-9:2017, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 9: Diagnostic techniques for electric motors.</p>
  <h4>Kesalahan umum</h4><p>Mengukur motor tanpa beban (<em>no-load</em>) sehingga selip mendekati nol dan gejala batang rotor patah tidak muncul di spektrum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menjamin Kualitas Data Lapangan dan Integritas Basis Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kebiasaan kerja inspektor untuk menjaga keabsahan data sejak sebelum meninggalkan bengkel hingga data tersimpan rapi. Rasionalisasi alarm dan tata kelola sistem skala pabrik berada di Buku 39.</p>
  <details>
  <summary><h3>A. Daftar periksa pra-rute: baterai, kabel, sensor, dan fungsi uji cepat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perjalanan lapangan sia-sia akibat alat mati atau kabel putus sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan inspeksi singkat instrumen setiap pagi sebelum menuju area produksi.</p>
  <h4>Poin bahasan</h4><p>Status baterai alat dan cadangan; integritas konektor kabel/baja pelindung; kebersihan magnet dan permukaan kontak; uji respons cepat (<em>tap test</em> atau kalibrator portabel referensi bila tersedia).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji integritas sederhana: pembacaan stabil di dekat nol saat sensor diam di atas permukaan tenang tanpa suara '<em>popping</em>' saat kabel digoyangkan pelan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lima menit cek pagi: (1) pastikan jadwal rute terbaru sudah diunduh; (2) goyang pelan pangkal kabel konektor untuk mengecek sinyal putus-putus; (3) bersihkan serbuk besi dari wajah magnet.</p>
  <h4>Contoh &amp; latihan</h4><p>Serbuk logam yang menempel di bawah magnet mengurangi luas kontak sebesar 40% dan menimbulkan goyangan mekanis saat menempel di rumah bantalan. Membersihkannya sebelum rute mencegah <em>ski-slope</em> dan pembacaan frekuensi tinggi rendah palsu. Latihan: sebutkan dua tanda fisik kabel akselerometer yang mulai putus di dalam.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi periodik laboratorium dengan <em>shaker</em> referensi dirujuk ke Buku 40.</p>
  <h4>Keterkaitan</h4><p>Meneruskan standar kesiapan operasi dari Bab 3 dan Bab 4. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Baru menyadari kabel sensor retak setelah menyelesaikan 30 titik pengukuran penuh di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi dan memvalidasi data mencurigakan (outlier) sebelum diterima</h3></summary>
  <p><strong>Catatan:</strong> Menyaring kesalahan manusia atau gangguan sementara agar tidak mengotori grafik tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa anomali mendadak secara langsung di tempat sebelum melanjutkan ke mesin berikutnya.</p>
  <h4>Poin bahasan</h4><p>Lonjakan tiba-tiba $> 2\times$ tanpa perubahan suara/beban mesin; nilai sangat rendah tak masuk akal ($< 0{,}05$ mm/s pada mesin besar berputar); perbedaan mencolok antara H dan V yang tidak konsisten dengan bulan lalu.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan <em>verify-before-leave</em>: setiap titik yang melampaui ambang <em>Alert</em> atau menyimpang jauh dari riwayat wajib diukur ulang minimal sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga pertanyaan cepat saat muncul angka aneh: (1) apakah mesin benar-benar sedang jalan pada beban normal? (2) apakah posisi magnet tepat di <em>target pad</em>? (3) apakah gelombang waktu bebas dari saturasi atau benturan?</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan titik `FAN-04-2H` tiba-tiba melompat dari $2{,}1$ mm/s menjadi $11{,}8$ mm/s, tetapi gelombang waktunya menampilkan satu lonjakan tunggal besar (mungkin akibat benturan pintu atau truk lewat). Pengukuran ulang segera menghasilkan $2{,}2$ mm/s. Data pertama ditolak dan tidak disimpan ke tren. Latihan: kapan pembacaan rendah ekstrem ($0{,}02$ mm/s) justru menandakan kerusakan kabel?</p>
  <h4>Batas Cakupan</h4><p>Audit algoritma penyaringan data otomatis tingkat server dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan keandalan perhitungan tren (Bab 9). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Tetap menekan 'Simpan' pada data buruk hanya karena ingin mengejar target kepatuhan rute harian.</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan kondisi mesin mati/standby dan titik tidak terjangkau</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mesin yang 'tidak diukur karena mati' dari mesin yang 'terlewat begitu saja'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kode status baku untuk pengecualian rute agar laporan kepatuhan tetap akurat.</p>
  <h4>Poin bahasan</h4><p>Kode status: `OFF/STANDBY` (mesin berhenti terjadwal), `UNSAFE` (pelindung rusak/area tertutup/bocor uap), `ACCESS_BLOCKED` (terhalang perancah), `SKIP_NO_TIME` (terlewat).</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan efektif rute $= N_{\text{diukur}} / (N_{\text{jadwal}} - N_{\text{OFF}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika mesin kritis berstatus `OFF` selama 2 siklus berturut-turut, tandai untuk diukur pada pergantian operasi berikutnya agar tidak ada celah pemantauan berkepanjangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute 100 mesin, 80 diukur, 15 berstatus `OFF/STANDBY`, 2 `UNSAFE`, dan 3 terlewat tanpa keterangan. Kepatuhan efektif terhadap mesin yang beroperasi $= 80 / 85 = 94{,}1\%$, dan 2 area `UNSAFE` diteruskan langsung ke bagian K3. Latihan: mengapa mengisi angka nol (`0,0 mm/s`) untuk mesin mati sangat berbahaya bagi statistik rata-rata?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada disiplin pencatatan rute; tata kelola pelaporan manajemen dijelaskan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan KPI Bab 1.E. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan nilai `0` atau membiarkan titik kosong tanpa alasan jelas saat mesin tidak beroperasi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi sensitivitas sensor dan satuan pada konfigurasi database</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan skala $10\times$ atau $100\times$ akibat salah input sensitivitas mV/g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sensitivitas transduser yang tertulis di konfigurasi alat cocok dengan sensor fisik yang dipakai.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas akselerometer standar industri (umumnya `100 mV/g`, tetapi ada pula `10 mV/g` untuk getaran tinggi atau `500 mV/g` untuk kecepatan sangat rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kesalahan skala $= S_{\text{sensor aktual}} / S_{\text{setting alat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali mengganti sensor atau kabel cadangan, lakukan satu kali cek cepat di mesin referensi yang nilainya sudah diketahui untuk memastikan satuan dan skala bacaan cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi menukar akselerometer standar `100 mV/g` dengan sensor cadangan `500 mV/g` tanpa mengubah pengaturan kolektor. Seluruh pembacaan di rute hari itu tampak $5\times$ lebih besar dari kenyataan (misal $1{,}8$ mm/s terbaca $9{,}0$ mm/s). Latihan: berapa pembacaan yang muncul jika sensor `10 mV/g` terbaca dengan setting `100 mV/g`?</p>
  <h4>Batas Cakupan</h4><p>Prosedur sertifikasi sensitivitas penuh milik Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menutup celah kesalahan manusia terbesar saat pergantian perangkat keras rute. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Tidak menempelkan label angka sensitivitas (`100 mV/g` vs `500 mV/g`) yang mencolok pada bodi atau kotak sensor.</p>
  </details>
  <details>
  <summary><h3>E. Cadangan data (backup) dan jejak audit revisi file</h3></summary>
  <p><strong>Catatan:</strong> Menghindari hilangnya bertahun-tahun sejarah tren akibat kerusakan komputer atau kesalahan timpa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan sinkronisasi harian dari kolektor ke server dan menjaga kebijakan cadangan berkala.</p>
  <h4>Poin bahasan</h4><p>Sinkronisasi selesai sebelum akhir shift; cadangan lokal dan terpisah (<em>off-site/cloud</em>); pelarangan menghapus data historis secara permanen (gunakan tanda <em>invalid</em> bila perlu).</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu pemulihan data (RPO praktis harian = maksimal kehilangan 1 hari rute kerja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan arsip rekaman spektrum mentah untuk semua anomali besar sebelum dilakukan tindakan perbaikan sebagai bahan pembelajaran tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat perangkat lunak harus diinstal ulang, pabrik yang memiliki cadangan mingguan terverifikasi dapat memulihkan 4 tahun riwayat tren dalam waktu kurang dari 2 jam, sedangkan yang tanpa cadangan harus mengulang pembangunan baseline dari nol. Latihan: sebutkan perbedaan antara menyembunyikan data rusak (<em>flag invalid</em>) dan menghapusnya permanen.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan keamanan siber TI pabrik berada di luar cakupan teknis buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek integritas data sebelum alur kerja diagnosis terpadu (Bab 16). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data 3 minggu rute hanya di memori internal alat portabel tanpa mengunduhnya ke server.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Alur Kerja Diagnosis Cepat Lapangan dan Verifikasi Silang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh potongan dari Bab 5 sampai Bab 15 ke dalam satu alur kerja sistematis dari sinyal peringatan hingga hipotesis kerusakan yang siap ditindaklanjuti.</p>
  <details>
  <summary><h3>A. Diagram alir 6 langkah saat sebuah titik melewati ambang Alert</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur seragam agar analis tidak melompat langsung ke kesimpulan tergesa-gesa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikuti urutan kerja terstruktur mulai dari validasi data hingga perumusan hipotesis utama dan cadangan.</p>
  <h4>Poin bahasan</h4><p>(1) Validasi kualitas data & kondisi beban; (2) Periksa status zona ISO 20816-3 & tren laju naik; (3) Periksa arah dominan H/V/A; (4) Pisahkan puncak sinkron vs non-sinkron; (5) Cek gelombang waktu & <em>envelope</em>; (6) Cek bukti non-getaran (suhu, oli, visual) & tetapkan prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Format keluaran hipotesis: `[Dugaan Utama] — [Tingkat Keyakinan] — [Bukti Pendukung] — [Bukti yang Perlu Dikonfirmasi]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Disiplin waktu: selesaikan triase awal dalam 24 jam kerja setelah rute diunduh agar anomali kritis tidak mengendap di komputer.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas yang menembus Alert ($4{,}8$ mm/s), analis melewati Langkah 1 (valid, beban 92%), Langkah 2 (naik $1{,}8$ mm/s dari bulan lalu), Langkah 3 (dominan H), Langkah 4 (sinkron $1\times$ mencapai $4{,}5$ mm/s), Langkah 5 (sinus murni), Langkah 6 (debu menempel tebal pada sisi dalam bilah). Hipotesis utama: ketidakseimbangan akibat penumpukan material (keyakinan tinggi). Latihan: terapkan 6 langkah ini pada pompa dengan derau lebar $2$–$6$ kHz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode analisis akar masalah organisasi (RCA 5-Why/Fishbone penuh dibahas di buku keandalan).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 7–14 ke dalam satu kerangka operasional. Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan rekomendasi ganti bantalan hanya dari satu angka <em>overall</em> naik tanpa melewati Langkah 1 (validasi data) dan Langkah 4 (spektrum).</p>
  </details>
  <details>
  <summary><h3>B. Menyaring hipotesis ganda: urutan tindakan paling hemat biaya</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembongkaran besar bila penyebab sederhananya bisa dicek dalam 15 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan pemeriksaan dan perbaikan dari yang paling cepat, aman, dan murah menuju intervensi besar.</p>
  <h4>Poin bahasan</h4><p>Cek visual & kencangkan baut/pelindung $\rightarrow$ bersihkan rotor/periksa saringan $\rightarrow$ periksa pelumasan $\rightarrow$ <em>laser alignment</em> $\rightarrow$ <em>field balancing</em> $\rightarrow$ penggantian bantalan/roda gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip eskalasi bertahap: selesaikan gangguan struktural/eksternal sebelum menyentuh komponen dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan daftar 'cek terlebih dahulu' di dalam instruksi kerja mekanik agar tim bengkel dapat menuntaskan akar paling sederhana lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor menunjukkan tanda kelonggaran ringan dan ketidaksejajaran. Meminta tim memeriksa baut pondasi dan <em>soft foot</em> (waktu 30 menit, biaya minimal) wajib didahulukan daripada langsung memesan bantalan baru atau menjadwalkan <em>balancing</em> luar bengkel. Latihan: mengapa pelurusan kopling baru dilakukan setelah <em>soft foot</em> dibereskan?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi bukan darurat Zona D kritis dengan risiko patah mendadak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diagnosis teknis (Bab 16) dengan eksekusi <em>follow-up</em> (Bab 17). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Menulis perintah kerja langsung ke pembongkaran total mesin ketika pemeriksaan baut kendor saja belum pernah dilakukan.</p>
  </details>
  <details>
  <summary><h3>C. Kapan harus meminta teknologi pendamping (oli, termografi, MCSA, ultrasonik)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batas keterlihatan sinyal getaran dan mengombinasikannya dengan teknologi lain secara cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan skenario spesifik saat inspeksi getaran perlu dikonfirmasi silang dengan metode PdM lain.</p>
  <h4>Poin bahasan</h4><p>Kenaikan GMF tanpa <em>sideband</em> jelas $\rightarrow$ minta analisis partikel aus oli (Buku 34); motor panas/suara berdengung di $2f_{\text{line}}$ $\rightarrow$ minta termografi/MCSA; kebocoran udara/bantalan Tahap 1 $\rightarrow$ minta ultrasonik.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan bukti silang: dua teknologi independen yang menunjuk masalah sama menurunkan risiko salah bongkar secara drastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan secara eksplisit jenis uji pendamping yang diminta beserta lokasi spesifiknya pada laporan inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>gearbox</em> dengan puncak GMF naik pelan namun belum memunculkan <em>sideband</em> tajam, analis getaran meminta pengambilan sampel oli untuk pemeriksaan partikel besi dan viskositas. Bila partikel aus meningkat, jadwal perbaikan dipercepat; bila oli sangat bersih dan kental, periksa kembali perubahan beban proses. Latihan: teknologi pendamping apa yang terbaik saat menduga sambungan kabel terminal motor kendor?</p>
  <h4>Batas Cakupan</h4><p>Penguraian teknis metode non-getaran merujuk ke Buku 32 (peta CM) dan Buku 34 (analisis oli).</p>
  <h4>Keterkaitan</h4><p>Memperkuat akurasi keputusan sebelum masuk ke pelaporan resmi Bab 18. Sumber: ISO 13372:2012, Condition monitoring and diagnostics of machines — Vocabulary.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inspeksi getaran harus mampu menjawab semua jenis kerusakan listrik, kimia, dan hidraulik sendirian.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi ulang pada kondisi ekstrem atau beban puncak</h3></summary>
  <p><strong>Catatan:</strong> Menangkap cacat tersembunyi yang hanya muncul ketika mesin bekerja di beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan pengujian khusus jangka pendek saat hasil rute standar tampak meragukan.</p>
  <h4>Poin bahasan</h4><p>Pengukuran tambahan saat transisi beban (50% vs 100%); pengukuran sebelum dan sesudah pemanasan termal (<em>cold vs hot</em>); perbandingan dua pompa identik di jalur yang sama (<em>sister machine comparison</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sister machine comparison</em>: membandingkan mesin kembar dengan daya, kecepatan, pondasi, dan beban identik untuk mendeteksi anomali yang tidak tercantum di tabel standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah mesin selalu bergetar aneh hanya saat shift malam ketika beban proses naik, jadwalkan pengukuran khusus pada jam tersebut alih-alih bersandar pada rute pagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa air baku identik berputar berdampingan pada $1480$ r/min. Pompa A memiliki lantai derau spektrum $0{,}2$ mm/s dan BPF $0{,}4$ mm/s. Pompa B menunjukkan BPF $2{,}9$ mm/s meski keduanya masih di Zona B. Perbandingan langsung menunjukkan anomali hidraulik jelas pada Pompa B. Latihan: mengapa perbandingan mesin kembar tetap wajib memeriksa kesamaan kondisi pondasi?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada taktik verifikasi lapangan sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum penyusunan rekomendasi tindakan di Bab 17. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan mesin aman selamanya hanya berdasarkan hasil pengukuran saat mesin berputar tanpa beban (<em>no-load test</em>).</p>
  </details>
  <details>
  <summary><h3>E. Mengelola ketidakpastian diagnosis dan jujur terhadap batas bukti</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kredibilitas tim inspeksi dengan membedakan fakta terukur dari dugaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan tingkat keyakinan secara transparan bila data belum cukup konklusif.</p>
  <h4>Poin bahasan</h4><p>Tingkat keyakinan Tinggi (pola klasik + bukti silang jelas), Sedang (pola utama terlihat namun bercampur gangguan lain), Rendah (data terbatas, butuh pemantauan lanjutan).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan menulis kalimat absolut ('bantalan pasti hancur minggu depan') tanpa bukti Tahap 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahasa profesional terukur: 'terindikasi kuat', 'konsisten dengan', 'perlu verifikasi lapangan', dan sertakan rencana pengamatan lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika puncak $99$ Hz dan $100$ Hz belum dapat dipisahkan akibat keterbatasan rekaman lama, analis yang jujur menulis: 'Puncak di dekat $100$ Hz terdeteksi ($3{,}5$ mm/s); hipotesis antara $2\times$ ketidaksejajaran atau $2f_{\text{line}}$ listrik. Akan dilakukan pengukuran ulang resolusi tinggi $\Delta f = 0{,}2$ Hz dan uji <em>power-off</em> minggu ini.' Latihan: perbaiki kalimat 'Poros pompa pasti bengkok 100% berdasarkan satu titik aksial'.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada etika dan ketepatan komunikasi teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman langsung bagi penulisan rekomendasi tindakan (Bab 17) dan laporan (Bab 18). Sumber: ISO 13373-3:2015, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 3: Guidelines for vibration diagnosis.</p>
  <h4>Kesalahan umum</h4><p>Membuat tebakan pasti saat bukti lemah sehingga menurunkan kepercayaan manajemen saat mesin dibongkar ternyata berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Follow-Up Tindakan, Prioritas Work Order, dan Umpan Balik Bengkel</h2></summary>
<p><strong>Catatan:</strong> Deteksi dini tidak bernilai jika tidak diikuti tindakan perbaikan. Bab ini membahas siklus tindak lanjut dari temuan getaran menjadi perintah kerja (WO), verifikasi pasca-perbaikan, hingga umpan balik komponen rusak.</p>
  <details>
  <summary><h3>A. Klasifikasi prioritas tindakan (P1 hingga P4) berbasis keparahan dan kekritisan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan antrean perbaikan yang jelas agar bengkel mendahulukan risiko tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan status zona/laju tren dengan kelas kekritisan aset (Bab 2.B) ke dalam kode prioritas.</p>
  <h4>Poin bahasan</h4><p>P1 Darurat (Zona D / bahaya keselamatan / aset Kelas A rusak cepat: tindakan segera 0–24 jam); P2 Tinggi (Zona C aset Kelas A atau tren eksponensial: 1–2 minggu); P3 Terencana (Zona C aset B / Tahap 2 bantalan: 1–2 bulan); P4 Pantau (<em>watch list</em>/cek minor).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks prioritas $P = f(\text{Keparahan Getaran}, \text{Kekritisan Aset}, \text{Laju Pertumbuhan})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tenggat waktu tanggal nyata (bukan hanya kata 'segera') dan cantumkan dampak risiko apabila perbaikan tertunda melewati batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa Kelas A (tanpa cadangan) berada di Tahap 3 bantalan dengan laju naik eksponensial — masuk prioritas P1/P2 (tenggat inspeksi ulang $\le 24$ jam dan jadwal penggantian $\le 7$ hari). Sementara kipas Kelas C (ada 2 cadangan) dengan cacat bantalan awal Tahap 2 cukup masuk P3 agar suku cadang bisa disiapkan tanpa lembur darurat. Latihan: tentukan prioritas untuk motor tunggal Kelas A yang masih di Zona B tetapi naik $1{,}3$ mm/s dalam 2 minggu.</p>
  <h4>Batas Cakupan</h4><p>Menyelaraskan kode prioritas dengan CMMS pabrik masing-masing.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan penilaian zona (Bab 7.C) dan proyeksi waktu (Bab 9.B). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menandai semua temuan dengan label 'URGENT' sehingga bengkel kehilangan arah membedakan risiko nyata dari peringatan dini.</p>
  </details>
  <details>
  <summary><h3>B. Menulis instruksi kerja (work order) yang spesifik dan dapat dieksekusi mekanik</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi salah paham antara analis getaran dan teknisi pemeliharaan mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun isi <em>work order</em> yang menjelaskan lokasi tepat, gejala, dugaan penyebab, dan target verifikasi.</p>
  <h4>Poin bahasan</h4><p>Sebutkan nomor aset, ID bantalan/komponen persis (misal NDE vs DE), bukti terukur, saran tindakan konkret (bukan sekadar 'perbaiki getaran'), serta kebutuhan izin/suku cadang awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur 4 baris WO: `[Apa & Di Mana]`, `[Bukti Singkat]`, `[Aksi Disarankan]`, `[Target Pasca-Perbaikan]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh buruk: 'Getaran motor tinggi, tolong dicek.' Contoh baik: 'Motor PMP-102A: periksa baut pondasi & lakukan <em>laser alignment</em> kopling. Bukti: $2\times$ radial $3{,}8$ mm/s, aksial $4{,}2$ mm/s, debu karet kopling. Target: kembali ke $< 1{,}8$ mm/s RMS.'</p>
  <h4>Contoh &amp; latihan</h4><p>WO spesifik menghemat waktu bongkar-pasang karena mekanik langsung membawa alat <em>laser alignment</em> dan kopling pengganti, bukan sekadar kunci pas standar. Latihan: tulis WO 4-baris untuk dugaan ketidakseimbangan kipas akibat penumpukan debu di bilah.</p>
  <h4>Batas Cakupan</h4><p>Tata kelola perencanaan bahan dan jadwal tenaga kerja CMMS berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kesenjangan antara analisis Bab 16 dan eksekusi lapangan. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menulis laporan teknis penuh istilah FFT rumit tanpa menerjemahkannya menjadi instruksi praktis yang dipahami tim bengkel.</p>
  </details>
  <details>
  <summary><h3>C. Umpan balik pasca-pembongkaran (as-found inspection & teardown feedback)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan analis belajar dari kondisi fisik komponen nyata yang dibuka di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan foto dan catatan kondisi bantalan, roda gigi, atau kopling lama sebelum dibuang.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kondisi pelumas, pola keausan/<em>spalling</em> lintasan luar vs dalam, bekas korosi arus listrik (<em>fluting</em>), kerenggangan dudukan poros, atau ketegangan sabuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks akurasi diagnosis $A_d = N_{\text{hipotesis cocok}} / N_{\text{total pembongkaran terverifikasi}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta mekanik menyimpan komponen rusak selama 2 hari kerja atau mengirim foto jelas lokasi cacat sebelum dibuang; catat apakah hipotesis getaran cocok, sebagian cocok, atau meleset.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 15 pembongkaran bantalan selama 6 bulan, 13 terbukti cocok tepat dengan prediksi spektrum (misal BPFO di lintasan luar), 1 ternyata hanya kering pelumas, dan 1 adalah cacat lintasan dalam yang awalnya diduga lintasan luar. Akurasi $A_d = 13/15 = 86{,}7\%$. Dua kasus meleset menjadi bahan evaluasi tim. Latihan: mengapa foto bantalan bekas jauh lebih berharga dibanding kata 'sudah diganti' saja?</p>
  <h4>Batas Cakupan</h4><p>Analisis metalurgi kegagalan laboratorium (<em>failure analysis</em>) lanjutan berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketajaman diagnosis Bab 11–14 secara berkelanjutan. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bengkel membuang semua bantalan bekas tanpa pernah memberitahu analis apa yang sebenarnya ditemukan di dalam mesin.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi getaran pasca-perbaikan (post-repair acceptance check)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah mesin yang baru diperbaiki kembali beroperasi dengan kesalahan perakitan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kembali mesin dalam 24–72 jam setelah perbaikan pada beban kerja normal.</p>
  <h4>Poin bahasan</h4><p>Perbandingan nilai sebelum vs sesudah perbaikan; pemeriksaan puncak baru yang mungkin muncul akibat pemasangan kurang sejajar atau torsi baut tidak merata; pembaruan status <em>work order</em> menjadi benar-benar selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio perbaikan $R_{\text{pulih}} = (V_{\text{pra}} - V_{\text{pasca}}) / V_{\text{pra}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menutup kasus temuan getaran di sistem hanya karena mekanik menyatakan 'pekerjaan selesai'; kasus hanya ditutup setelah angka getaran terkonfirmasi turun ke rentang yang diterima (Zona A/B).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa sebelum perbaikan menunjukkan $5{,}6$ mm/s (Zona C). Setelah ganti bantalan dan pelurusan poros, uji pasca-perbaikan menunjukkan $1{,}4$ mm/s (Zona A). Penurunan $R_{\text{pulih}} = (5{,}6-1{,}4)/5{,}6 = 75{,}0\%$. Baseline baru pun diperbarui (Bab 8.E). Latihan: apa tindakan tepat bila getaran justru naik dari $5{,}6$ menjadi $6{,}2$ mm/s setelah ganti bantalan?</p>
  <h4>Batas Cakupan</h4><p>Kriteria garansi proyek mesin baru mengacu kontrak EPC/ISO 20816-3 Lampiran kriteria penerimaan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus reset baseline Bab 8.E. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim mesin kembali ke operasi penuh selama setahun tanpa pernah mengukur ulang pasca-<em>overhaul</em>.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan mesin yang tidak dapat segera diperbaiki (watch list & pembatasan operasi)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola risiko secara terkendali saat jadwal berhenti produksi belum tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pemantauan lebih rapat dan pembatasan beban bila operasi sementara di Zona C terpaksa dilanjutkan.</p>
  <h4>Poin bahasan</h4><p>Daftar pantau aktif (<em>watch list</em>); pemantauan harian/mingguan; penurunan beban/kecepatan sementara bila memungkinkan; penyiapan rencana darurat (suku cadang dan kru siaga).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas henti darurat sementara (<em>interim abort limit</em>) yang disepakati bersama manajer operasi dan pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap mesin dalam <em>watch list</em> harus memiliki penanggung jawab, tanggal tinjauan ulang berikutnya, dan syarat jelas kapan mesin wajib langsung dimatikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor tunggal memasuki Zona C saat kampanye produksi tersisa 10 hari. Operasi menyetujui menurunkan beban ke $80\%$ (getaran turun ke batas bawah Zona C), mengukur setiap 2 hari, menyiapkan bantalan cadangan di sebelah mesin, dan menetapkan batas henti otomatis apabila getaran melampaui Zona D atau suhu bantalan naik $> 15\,^\circ\text{C}$ dari normal. Latihan: siapa saja pihak yang harus menyetujui keputusan tetap menjalankan mesin Zona C?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aspek asuransi peralatan atas risiko operasional.</p>
  <h4>Keterkaitan</h4><p>Menjaga keselamatan fasilitas sampai pelaksanaan WO terjadwal. Sumber: ISO 20816-3:2022, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 3: Industrial machinery with a power rating above 15 kW and operating speeds between 120 r/min and 30 000 r/min.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan mesin Zona C terus beroperasi penuh tanpa batas henti sementara dan tanpa peningkatan frekuensi pemantauan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pelaporan Teknis dan Komunikasi Risiko kepada Manajemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyusun laporan inspeksi getaran yang ringkas, jelas, dan memicu keputusan bagi operator, insinyur pemeliharaan, hingga manajer pabrik.</p>
  <details>
  <summary><h3>A. Laporan pengecualian (exception report) satu halaman untuk rapat mingguan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah manajer tenggelam di ratusan grafik mesin sehat yang tidak membutuhkan tindakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hanya mesin berstatus anomali (Alert/Alarm/Watch List) beserta ringkasan kesehatan seluruh armada.</p>
  <h4>Poin bahasan</h4><p>Bagian atas: angka ringkas (total mesin terjadwal, diukur, hijau, kuning/P3, merah/P1-P2); Bagian utama: tabel mesin bermasalah (Aset, Status, Tren, Dugaan, Rekomendasi, Tenggat, No. WO).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kesehatan armada $= (N_{\text{A}} + N_{\text{B}}) / N_{\text{operasi}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi laporan rapat mingguan maksimal 1–2 halaman; simpan spektrum lengkap dan gelombang waktu sebagai lampiran teknis bagi analis dan mekanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 100 mesin beroperasi: 84 sehat (Zona A/B), 12 siaga (Alert/P3), dan 4 kritis (Zona C-D/P1-P2). Rasio kesehatan armada $= 84\%$. Rapat cukup berfokus penuh membahas 4 mesin kritis dan tenggat pengadaan suku cadangnya selama 15 menit. Latihan: informasi apa yang wajib tampil di kolom paling kanan tabel <em>exception report</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain dasbor BI tingkat korporat.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran prioritas dari Bab 17.A. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mencetak 120 halaman spektrum FFT dari semua mesin sehat dan membawanya ke rapat manajemen.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan grafik tren dan spektrum pendukung secara jujur dan mudah dibaca</h3></summary>
  <p><strong>Catatan:</strong> Menghindari grafik membingungkan yang membuat pembaca non-teknis salah menangkap skala bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur sumbu, garis ambang, satuan, dan anotasi kejadian pada setiap gambar lampiran.</p>
  <h4>Poin bahasan</h4><p>Kunci sumbu Y pada nilai konsisten (mulai dari nol untuk tren); tampilkan garis putus-putus horizontal untuk batas <em>Alert</em> dan <em>Alarm</em>; beri panah penjelas pada puncak utama (misal '1× = 25 Hz', 'BPFO = 80 Hz').</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap gambar wajib memiliki: judul aset + titik ukur, tanggal, satuan + tipe deteksi (misal mm/s RMS), dan r/min aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 5-detik: minta seorang operator non-getaran melihat grafik; jika ia dapat langsung menyebut apakah tren memburuk dan mana puncaknya dalam 5 detik, grafik tersebut sudah siap dilaporkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menampilkan tren kenaikan dari $1{,}0$ ke $1{,}3$ mm/s dengan sumbu Y dipotong mulai $0{,}95$ hingga $1{,}35$ mm/s akan tampak seperti tebing curam yang menakutkan. Mengatur sumbu Y dari $0$ hingga $5$ mm/s (dengan garis Alarm $4{,}5$ mm/s) memperlihatkan konteks yang jujur. Latihan: sebutkan 4 elemen label wajib pada tangkapan layar spektrum.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kejelasan visual laporan inspeksi teknis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin pelaporan Bab 9 dan Bab 10. Sumber: ISO 13373-2:2016, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 2: Processing, analysis and presentation of vibration data.</p>
  <h4>Kesalahan umum</h4><p>Mengirim tangkapan layar spektrum mentah tanpa garis ambang dan tanpa keterangan satuan RMS atau Peak.</p>
  </details>
  <details>
  <summary><h3>C. Menguantifikasi dampak risiko dan biaya penghindaran (cost avoidance)</h3></summary>
  <p><strong>Catatan:</strong> Membantu manajemen memahami nilai bisnis program inspeksi getaran saat evaluasi anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat estimasi kerugian yang berhasil dicegah dari setiap deteksi dini terverifikasi secara konservatif.</p>
  <h4>Poin bahasan</h4><p>Biaya perbaikan terencana vs darurat; kerugian produksi yang terhindari (jam berhenti tak terencana $\times$ kontribusi produksi/jam); pengurangan kerusakan sekunder (misal ganti bantalan saja dibanding ganti poros dan rumah bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan konservatif $= (C_{\text{darurat}} + C_{\text{downtime darurat}}) - (C_{\text{terencana}} + C_{\text{downtime terencana}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka aktual pabrik yang disetujui bagian produksi/keuangan — hindari melebih-lebihkan klaim agar kredibilitas tim tetap tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Deteksi dini cacat bantalan Tahap 2 pada kipas tunggal memungkinkan penggantian terjadwal saat libur akhir pekan (biaya Rp15 juta, kerugian produksi Rp0). Jika dibiarkan macet mendadak, poros tergores dan lini berhenti 12 jam (perkiraan perbaikan Rp55 juta + kehilangan produksi Rp120 juta = Rp175 juta). Penghematan konservatif $= \text{Rp}160$ juta. Latihan: mengapa setiap klaim <em>cost avoidance</em> harus disahkan bersama oleh manajer produksi?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembukuan akuntansi biaya resmi perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan hasil inspeksi dengan justifikasi investasi Bab 3.D dan tinjauan Bab 20. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim setiap peringatan kecil sebagai penyelamatan ratusan juta tanpa menyertakan bukti pembongkaran fisik.</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi darurat saat menemukan kondisi bahaya Zona D</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pesan kritis segera sampai ke pengambil keputusan tanpa tertahan oleh email formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan protokol eskalasi cepat berlapis untuk temuan P1/Zona D.</p>
  <h4>Poin bahasan</h4><p>Komunikasi lisan/telepon langsung kepada pengawas operasi dan pemeliharaan di tempat $\rightarrow$ konfirmasi pesan singkat/email tertulis dalam 30 menit $\rightarrow$ pendampingan pengukuran ulang bila diperlukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Target waktu pemberitahuan awal temuan P1: $< 15$ menit sejak validasi di lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sampaikan 3 hal dalam 60 detik: (1) mesin mana dan di mana; (2) angka/kondisi bahaya dan risikonya; (3) rekomendasi langsung (kurangi beban, pindah ke cadangan, atau hentikan aman).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menemukan kompresor tunggal berada di Zona D dengan suara logam keras, inspektor tidak menunggu laporan mingguan hari Jumat. Ia langsung melapor ke ruang kontrol untuk mengalihkan operasi ke unit cadangan, lalu mengirim foto layar getaran dan nomor tiket P1 sebagai dokumentasi resmi. Latihan: susun skrip pemberitahuan telepon 30 detik untuk temuan P1 pompa bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Wewenang pemutusan daya darurat fisik tetap mengikuti SOP operasi dan K3 fasilitas.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan K3 lapangan (Bab 4.E) dan prioritas P1 (Bab 17.A). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengirim email biasa pada Jumat sore untuk temuan Zona D tanpa menindaklanjutinya dengan panggilan telepon langsung.</p>
  </details>
  <details>
  <summary><h3>E. Laporan tinjauan bulanan dan kuartalan untuk perbaikan berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mesin yang berulang kali bermasalah (<em>bad actor</em>) serta celah eksekusi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tren kinerja program, kepatuhan rute, tunggakan WO, dan akurasi diagnosis secara periodik.</p>
  <h4>Poin bahasan</h4><p>Kepatuhan rute bulanan; daftar 5 mesin <em>bad actor</em>; usia rata-rata WO getaran yang belum ditutup (<em>backlog</em>); persentase verifikasi pasca-perbaikan; akurasi umpan balik pembongkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat penutupan tepat waktu $= (N_{\text{WO selesai tepat waktu}} / N_{\text{WO jatuh tempo}}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Soroti akar sistemik di balik <em>bad actor</em>: bila satu pompa mengalami ketidaksejajaran 3 kali setahun, arahkan diskusi ke perbaikan pondasi/pipa tegang, bukan sekadar pelurusan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kuartal ke-3, kepatuhan rute mencapai $97\%$, akurasi diagnosis $88\%$, namun tingkat penutupan WO tepat waktu hanya $52\%$ akibat lambatnya suku cadang. Data ini menggeser fokus rapat dari 'beli alat getaran baru' menjadi perbaikan tata kelola gudang suku cadang. Latihan: sebutkan dua KPI yang paling menggambarkan kolaborasi antara tim inspeksi dan tim bengkel.</p>
  <h4>Batas Cakupan</h4><p>Analisis keandalan RCA lintas tahun dibahas di literatur manajemen pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahan evaluasi audit program di Bab 19. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Membuat laporan kuartalan yang hanya memuat jumlah grafik yang dikumpulkan tanpa menyoroti tunggakan tindak lanjut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Evaluasi Kematangan dan Audit Internal Program Inspeksi Getaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan kerangka audit mandiri tahunan untuk menilai apakah program inspeksi getaran di fasilitas berjalan efektif, aman, dan sesuai standar internasional.</p>
  <details>
  <summary><h3>A. Mengevaluasi kesesuaian prosedur terhadap ISO 13373-1 dan ISO 20816</h3></summary>
  <p><strong>Catatan:</strong> Memastikan program tidak sekadar berjalan menurut kebiasaan turun-temurun yang menyimpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan SOP lapangan, pencatatan kondisi operasi, dan ketepatan referensi standar.</p>
  <h4>Poin bahasan</h4><p>Ketersediaan SOP akuisisi dan pemasangan sensor; klasifikasi grup mesin dan pondasi yang benar; pembaruan rujukan dari ISO 10816 lama ke ISO 20816-3:2022.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kepatuhan audit $= (N_{\text{butir sesuai}} / N_{\text{total butir diperiksa}}) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit sampling pada 10–15% kartu aset secara acak setiap tahun: cocokkan data <em>nameplate</em>, r/min, jenis pondasi, dan arah sensor di lokasi dengan yang tertulis di perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam audit 20 mesin acak, ditemukan 3 mesin memiliki perubahan kecepatan VFD yang belum tercatat dan 2 mesin menggunakan batas kaku padahal terpasang di rangka baja fleksibel. Skor kepatuhan $= 15/20 = 75\%$; kelima mesin tersebut langsung dijadwalkan perbaikan basis data dalam 14 hari. Latihan: mengapa penting memeriksa tanggal kalibrasi alat saat audit?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit sertifikasi resmi ISO 9001 atau ISO 55001 oleh lembaga eksternal.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke standar dasar Bab 1, Bab 2, dan Bab 7. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Mengaudit dokumen SOP di meja kantor saja tanpa pernah turun ke lapangan memverifikasi cara teknisi menempelkan sensor.</p>
  </details>
  <details>
  <summary><h3>B. Audit lapangan praktik pengambilan data dan keselamatan teknisi</h3></summary>
  <p><strong>Catatan:</strong> Menilai mutu kerja nyata di sebelah mesin yang sedang berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengamatan langsung (<em>witness audit</em>) terhadap teknisi rute saat mengambil data.</p>
  <h4>Poin bahasan</h4><p>Pembersihan permukaan kontak sebelum menempel magnet; penggunaan <em>target pad</em>; waktu stabilisasi sensor; pengecekan ulang anomali; kepatuhan APD dan jalur kabel aman dari poros berputar.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 10 butir pengamatan perilaku kerja dan kualitas akuisisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit sebagai pembinaan positif (<em>coaching</em>), bukan sekadar mencari kesalahan; diskusikan temuan bersama teknisi tepat setelah rute selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pengamatan, terlihat teknisi menempelkan magnet langsung ke permukaan cat berdebu tanpa membersihkannya dan tidak menunggu <em>settling time</em> setelah <em>impact</em> magnet. Pendampingan langsung di tempat memperbaiki kualitas sinyal frekuensi tinggi seluruh rute ke depannya. Latihan: sebutkan 3 pertanyaan pembinaan saat melihat kabel sensor melintang dekat pelindung kopling.</p>
  <h4>Batas Cakupan</h4><p>Inspeksi K3 fasilitas menyeluruh mengikuti prosedur EHS perusahaan.</p>
  <h4>Keterkaitan</h4><p>Memastikan praktik Bab 4 dan Bab 15 benar-benar hidup di lapangan. Sumber: ISO 18436-2:2014, Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 2: Vibration condition monitoring and diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai kepatuhan rute 100% otomatis menjamin teknik pengambilan data di lapangan sudah benar.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur kesenjangan kompetensi dan rencana pengembangan personel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ketergantungan program pada satu orang analis saja (<em>single point of failure</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kompetensi aktual tim terhadap kebutuhan peran ISO 18436-2 (Cat I–IV) dan merencanakan regenerasi.</p>
  <h4>Poin bahasan</h4><p>Persyaratan pelatihan ulang dan perpanjangan sertifikat tiap 5 tahun; program pendampingan silang (<em>shadowing</em>) dari analis senior ke teknisi baru; akses sumber belajar kasus nyata internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kesiapan personel cadangan minimal 2 orang terlatih untuk setiap rute kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan 10–20 studi kasus spektrum nyata pabrik (lengkap dengan foto komponen bekas) sebagai bank latihan internal bagi analis baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik dengan 250 mesin hanya memiliki 1 analis Cat II tanpa cadangan. Saat analis tersebut mengambil cuti panjang, tinjauan anomali berhenti total selama 3 minggu. Menugaskan 1 teknisi Cat I menjalani <em>shadowing</em> terstruktur menuju Cat II menghilangkan risiko tersebut. Latihan: mengapa dokumen masa berlaku sertifikat 5 tahun wajib dipantau HR/pemeliharaan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup negosiasi biaya pelatihan vendor eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1.C dengan keberlanjutan jangka panjang program. Sumber: ISO 18436-2:2014, Condition monitoring and diagnostics of machines — Requirements for qualification and assessment of personnel — Part 2: Vibration condition monitoring and diagnostics.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengirim teknisi ke kursus sertifikasi tanpa memberi waktu praktik membaca spektrum nyata setelah kembali ke pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi tingkat kematangan program (skala 1 sampai 5)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran jelas posisi pabrik saat ini dan target perbaikan 12 bulan ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai 5 pilar: cakupan aset, kualitas akuisisi/data, ketajaman diagnosis, eksekusi tindak lanjut, dan integrasi keputusan bisnis.</p>
  <h4>Poin bahasan</h4><p>Level 1 (ad-hoc/alat jarang dipakai); Level 2 (rute dasar tetapi tanpa tindak lanjut konsisten); Level 3 (terstruktur, SOP & KPI berjalan); Level 4 (proaktif, terintegrasi CMMS & multi-teknologi); Level 5 (optimasi berkelanjutan & pencegahan akar masalah).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kematangan rata-rata $= \frac{1}{5}\sum_{j=1}^5 L_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan hanya 2–3 prioritas peningkatan paling berdampak untuk satu tahun agar sumber daya tim tidak terpecah.</p>
  <h4>Contoh &amp; latihan</h4><p>Skor evaluasi sebuah pabrik: cakupan aset $= 4$, kualitas data $= 3$, diagnosis $= 3$, eksekusi tindak lanjut $= 2$, integrasi bisnis $= 2$. Rata-rata $= 14/5 = 2{,}8$. Fokus perbaikan tahun depan yang paling masuk akal adalah memperbaiki tindak lanjut (WO) dan umpan balik bengkel, bukan menambah sensor baru. Latihan: apa syarat minimal agar sebuah pabrik naik dari Level 2 ke Level 3?</p>
  <h4>Batas Cakupan</h4><p>Model kematangan bersifat kerangka manajemen praktis internal, bukan peringkat sertifikasi resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju peta jalan pengembangan Bab 20. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Berusaha melompat langsung ke sistem AI prediktif Level 5 padahal disiplin pencatatan rute dasar Level 2 saja belum rapi.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan berkala efektivitas rute dan penghapusan titik tidak bernilai</h3></summary>
  <p><strong>Catatan:</strong> Menjaga beban kerja rute tetap ramping dan fokus pada aset yang benar-benar memberi dampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau aset yang tidak pernah mengalami anomali bertahun-tahun atau yang sudah tidak kritis lagi.</p>
  <h4>Poin bahasan</h4><p>Pengurangan frekuensi pada mesin redundan Kelas C yang selalu sangat stabil; pemindahan fokus ke mesin <em>bad actor</em> atau mesin yang mengalami kenaikan beban produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu rute yang dihemat $= \sum \Delta N_{\text{kunjungan}} \times t_{\text{mesin}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan penghapusan titik dari rute wajib ditinjau berdasarkan kekritisan HSE/produksi terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan jadwal 30 pompa utilitas air berlebih (cadangan 100%, selalu Zona A selama 4 tahun) dari bulanan menjadi triwulanan menghemat $20$ kunjungan/bulan ($\sim 2{,}5$ jam kerja/bulan), yang dialihkan untuk memantau mingguan 6 pompa kimia kritis yang sering bermasalah. Latihan: kapan aset yang diturunkan jadwalnya wajib dikembalikan ke rute bulanan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penghapusan aset fisik dari daftar inventaris pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan kapasitas rute yang dihitung pada Bab 3.A. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan terus mesin baru ke dalam jadwal rute tanpa pernah meninjau ulang kapasitas waktu teknisi atau mesin yang sudah usang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Peta Jalan Implementasi dan Integrasi dengan Condition Monitoring Lain</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum langkah membangun atau memodernisasi program inspeksi getaran selama 12 bulan serta menghubungkannya dengan buku-buku lanjutan di seri Condition Monitoring.</p>
  <details>
  <summary><h3>A. Tahap 90 hari pertama: fondasi, inventaris, dan kemenangan cepat</h3></summary>
  <p><strong>Catatan:</strong> Memulai program baru atau membenahi program lama tanpa langsung kewalahan oleh ratusan aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan fase rintisan (<em>pilot</em>) terfokus pada 20–40 mesin paling kritis.</p>
  <h4>Poin bahasan</h4><p>Pemilihan aset Kelas A/B prioritas; pemasangan <em>target pad</em> dan label ID permanen; pembangunan baseline awal 3–5 siklus; pembentukan rapat <em>exception report</em> mingguan sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran sukses 90 hari: 100% aset <em>pilot</em> terdata rapi, memiliki baseline sah, dan kepatuhan rute $\ge 95\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rayakan dan publikasikan 1–2 temuan nyata pertama yang berhasil dicegah sebelum gagal untuk membangun dukungan pimpinan dan operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memulai <em>pilot</em> pada 30 mesin kritis area produksi utama. Dalam 8 minggu, ditemukan 2 kasus ketidaksejajaran berat dan 1 cacat bantalan Tahap 3 yang langsung ditangani terencana. Keberhasilan awal ini mempermudah persetujuan perluasan ke 90 mesin berikutnya. Latihan: mengapa berbahaya langsung memasukkan seluruh 300 mesin pabrik pada bulan pertama?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses tender pembelian instrumen.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Bab 1, Bab 2, Bab 4, dan Bab 8 dalam satu jadwal awal. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Membeli alat mahal dan langsung merencanakan ratusan titik tanpa menyediakan waktu untuk pembuatan <em>target pad</em> dan verifikasi <em>nameplate</em>.</p>
  </details>
  <details>
  <summary><h3>B. Fase 4–12 bulan: perluasan cakupan, optimasi alarm, dan umpan balik bengkel</h3></summary>
  <p><strong>Catatan:</strong> Mengubah aktivitas proyek awal menjadi rutinitas keandalan pabrik yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas rute secara bertahap sekaligus memperkuat siklus penutupan WO dan umpan balik komponen rusak.</p>
  <h4>Poin bahasan</h4><p>Penambahan kelompok aset Kelas B secara bertahap; pemurnian ambang <em>narrow-band</em> berbasis data historis nyata; formalisasi pemeriksaan komponen bekas (<em>teardown</em>); penyiapan cadangan analis.</p>
  <h4>Definisi &amp; notasi</h4><p>Target bulan ke-12: akurasi diagnosis $\ge 80\%$, penutupan WO tepat waktu $\ge 85\%$, dan audit kepatuhan internal pertama selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan evaluasi ulang di bulan ke-6 untuk menyesuaikan interval rute adaptif dan membersihkan titik yang kerap menghasilkan alarm palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bulan ke-6, tim menyadari 12 motor listrik berkecepatan tinggi membutuhkan LOR 1600 untuk memisahkan $2\times$ dan $2f_{\text{line}}$ (Bab 14.A), lalu memperbarui templat pengumpulan data di seluruh rute motor. Latihan: susun daftar pencapaian konkret untuk bulan ke-6 dan bulan ke-12.</p>
  <h4>Batas Cakupan</h4><p>Jadwal dapat disesuaikan dengan skala dan kompleksitas masing-masing industri.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fase <em>pilot</em> Bab 20.A ke kematangan Level 3 (Bab 19.D). Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memperbaiki sistem setelah bulan ke-3 sehingga kualitas basis data perlahan memburuk kembali.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi lintas teknologi: getaran bersama analisis oli dan termografi</h3></summary>
  <p><strong>Catatan:</strong> Membangun sistem peringatan dini menyeluruh untuk aset bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan jadwal rute getaran dengan pengambilan sampel oli (Buku 34) dan pemindaian termografi.</p>
  <h4>Poin bahasan</h4><p>Penggabungan temuan di satu rapat keandalan terpadu; penggunaan bukti satu teknologi untuk mempercepat verifikasi teknologi lain; penyusunan kesehatan aset tunggal (<em>asset health index</em> kualitatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kondisi gabungan sederhana: status terburuk (<em>worst-of</em>) dari teknologi aktif menjadi penentu prioritas diskusi rapat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinkronkan jadwal agar teknisi getaran, oli, dan termografi meninjau mesin Kelas A yang sama menjelang jadwal pemeliharaan tahunan (<em>turnaround</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor utama, status getaran adalah Hijau (stabil), termografi Hijau, namun analisis oli menunjukkan Merah (kadar air tinggi dan viskositas turun). Dengan pendekatan gabungan, status kompresor tetap Merah agar penggantian oli dan pemeriksaan kebocoran <em>cooler</em> segera dijalankan sebelum merusak bantalan. Latihan: kapan getaran mendahului analisis oli, dan kapan analisis oli mendahului getaran?</p>
  <h4>Batas Cakupan</h4><p>Detail teknis tiap teknologi non-getaran merujuk ke Buku 32 (peta CM) dan Buku 34 (analisis oli).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali buku ini dengan posisi serinya di Bab 1.B. Sumber: ISO 13372:2012, Condition monitoring and diagnostics of machines — Vocabulary.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim getaran, tim oli, dan tim termografi bekerja terpisah dan membuat laporan yang saling bertentangan.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan transisi menuju sensor nirkabel, IIoT, dan pemantauan otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan teknologi pemantauan modern secara bijak tanpa mengorbankan dasar rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mesin yang paling siap ditingkatkan dari rute manual ke pemantauan kontinu nirkabel/otomatis.</p>
  <h4>Poin bahasan</h4><p>Kandidat utama: mesin <em>bad actor</em> berulang, area berbahaya/sulit dijangkau, aset Kelas A dengan $T_{PF}$ pendek; kesiapan jaringan, daya tahan baterai, serta kualitas alarm dasar yang sudah rapi.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat pra-otomatisasi: baseline valid, batas ambang teruji, dan prosedur respons alarm sudah berjalan manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji coba 5–10 titik nirkabel di satu area terlebih dahulu untuk memverifikasi keandalan baterai, jangkauan sinyal, dan kecocokan data terhadap alat portabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa kondensat berada di area panas $55\,^\circ\text{C}$ yang sulit dijangkau. Setelah 1 tahun dipantau manual dan dipastikan ambang <em>Alert</em> efektif, pemasangan sensor nirkabel triaksial memotong risiko paparan panas teknisi sekaligus memberikan data tren tiap 4 jam. Latihan: mengapa berbahaya memasang sensor otomatis pada mesin yang belum memiliki baseline dan ambang yang jelas?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur keamanan jaringan TI/OT, pemilihan vendor platform IIoT, maupun desain model pembelajaran mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan arsitektur hibrida Bab 3.C dengan perkembangan teknologi pabrik. Sumber: ISO 13373-1:2002, Condition monitoring and diagnostics of machines — Vibration condition monitoring — Part 1: General procedures.</p>
  <h4>Kesalahan umum</h4><p>Membeli ratusan sensor nirkabel murah tanpa memiliki tim analis untuk menindaklanjuti banjir data dan notifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Peta lanjutan ke buku-buku terkait di seri Teknik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan belajar mandiri terarah bagi pembaca yang ingin memperdalam disiplin lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan topik lanjutan yang sengaja tidak dimasukkan ke buku inspeksi ini dengan buku rujukan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Perluasan ke Buku 32 (pemilihan teknologi CM), Buku 34 (analisis oli), Buku 39 (rasionalisasi alarm dan kualitas data skala sistem), Buku 40 (pemilihan dan kalibrasi instrumen serta prosedur pemasangan transduser rinci), <em>Sunyi yang Dirancang</em> (tabel zona ISO 20816 dan isolasi getaran), serta rumpun Getaran Mekanik dan Buku 81 (dinamika rotor).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kedalaman bertingkat: kuasai praktik inspeksi dasar terlebih dahulu sebelum melompat ke analisis modal atau dinamika rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar pustaka kunci di akhir buku ini untuk memeriksa pembaruan edisi standar ISO terbaru (misalnya revisi edisi kedua ISO 20816-1 yang sedang diproses).</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang insinyur keandalan yang telah menyelesaikan implementasi rute 12 bulan kemudian menghadapi kasus getaran resonansi pondasi yang rumit dan masalah kualitas data DCS. Ia diarahkan melanjutkan kajian ke Buku 39 (kualitas data/alarm) dan rumpun Getaran Mekanik untuk analisis modal. Latihan: tentukan buku rujukan pertama yang perlu dibaca bila Anda ingin mengkalibrasi akselerometer baru di bengkel instrumen.</p>
  <h4>Batas Cakupan</h4><p>Merangkum batas seluruh seri agar tidak terjadi pengulangan materi antar-buku.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 20 bab buku dengan tautan tegas kembali ke Bab 1.B. Sumber: ISO 20816-1:2016, Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts — Part 1: General guidelines.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan buku inspeksi dasar sebagai satu-satunya referensi perancangan isolasi getaran atau modifikasi dinamika rotor turbin.</p>
  </details>
</details>
