<h1>Desain Andal Mekatronika: DFMEA Lintas-Domain dan Pengujian Integrasi</h1>

<h2>Daftar Bab Buku 56</h2>

<p><strong>Batas Cakupan:</strong> Keandalan sistem mekatronik: perbedaan DFMEA komponen versus lintas-domain (mekanik + listrik + perangkat lunak); interface failure mode; prioritas RPN/AP; pengujian integrasi — hardware-in-the-loop (HIL) pengantar; stress screen; dokumentasi uji; ketertelusuran kebutuhan → desain → verifikasi; paduan dengan FMEA produk umum (analisis FMEA rinci milik rumpun Analisis Kegagalan Mesin dan FMEA di Rekayasa Terapan dan Keandalan); keselamatan fungsional interface (E-Stop chain) — analisis SIL (safety integrity level) lengkap ada di Buku 22 (Kontrol Mekatronika dan Robotika). MIL/SIL (software-in-the-loop) ada di Buku 50 (Kontrol Mekatronika dan Robotika); di sini HIL dan stress screen. TIDAK membahas FMEA proses dan analisis kegagalan mendalam (milik rumpun Analisis Kegagalan Mesin dan FMEA di Rekayasa Terapan dan Keandalan), tidak membahas standar functional safety detail (ISO 13849-1:2023 dan IEC 62061:2021 — milik Buku 22 di rumpun PLC, SCADA, dan Otomasi Pabrik), dan tidak membahas sertifikasi keselamatan produk (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Peta Keandalan Sistem Mekatronika Lintas-Domain</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan keandalan sistem mekatronik dari analisis komponen tunggal serta menempatkan DFMEA lintas-domain, HIL, dan stress screen dalam siklus pengembangan VDI 2206.</p>

  <details>
  <summary><h3>A. Mengapa kegagalan mekatronik dominan terjadi pada antarmuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi bagaimana interaksi mekanik, elektrik, dan perangkat lunak memunculkan mode gagal baru yang tidak terlihat di tingkat komponen.</p>

  <h4>Poin bahasan</h4>
  <p>Anatomi antarmuka daya, sinyal, termal, dan mekanik pada mesin cerdas serta perbedaan kegagalan lokal versus kegagalan interaksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan sistem R_sys; mode gagal antarmuka (interface failure mode); domain mekanik (M), elektrik (E), dan perangkat lunak (SW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar diagram blok sistem dengan memisahkan blok M, E, dan SW. 2. Tandai setiap garis penghubung sebagai antarmuka fisik atau logis. 3. Daftarkan potensi salah cocok tegangan, waktu tunda, atau getaran di tiap garis tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggerak servo lulus uji komponen tunggal, tetapi saat digabung dengan sabuk elastis dan loop posisi berkecepatan tinggi, resonansi mekanik 180 Hz memicu alarm arus lebih setiap 40 siklus.</p>
  <p><strong>Latihan:</strong> Buat daftar empat antarmuka utama antara motor listrik, encoder optik, dan kontroler gerak beserta masing-masing satu potensi kegagalan interaksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi tingkat sistem; tidak mengulas perhitungan kekuatan kelelahan logam atau kode program DSP.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menjadi dasar bagi seluruh pembahasan DFMEA lintas-domain dan pengujian integrasi. Rujukan: [S5] Bab 1; [S10] Bagian 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengevaluasi datasheet masing-masing komponen secara terpisah lalu mengasumsikan gabungan sistem otomatis andal.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan DFMEA komponen versus DFMEA lintas-domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ruang lingkup, tim lintas disiplin, dan jenis penyebab gagal antara DFMEA komponen tunggal dan DFMEA sistem mekatronik.</p>

  <h4>Poin bahasan</h4>
  <p>DFMEA komponen menguji cacat internal satu bagian, sedangkan DFMEA lintas-domain menelusuri rambatan error lintas M-E-SW.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Boundary diagram; Interface Matrix (I-Matrix); efek lokal versus efek tingkat sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tim minimal berisikan insinyur mekanik, elektrik, dan perangkat lunak. 2. Bangun matriks antarmuka N×N antar-subsistem. 3. Isi setiap sel antarmuka yang aktif sebagai calon baris DFMEA sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> DFMEA komponen hanya mencatat pegas katup patah, sedangkan DFMEA lintas-domain menangkap kondisi tegangan pasokan turun 10% yang membuat katup lambat menutup 35 ms sehingga sensor memicu timeout false alarm.</p>
  <p><strong>Latihan:</strong> Sebutkan dua mode gagal pada mesin pengemas otomatis yang mustahil terdeteksi bila tim mekanik dan tim perangkat lunak bekerja sendiri-sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan FMEA proses manufaktur (PFMEA) pada lantai produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan antarmuka pada subbab sebelumnya untuk menyusun ruang lingkup DFMEA sistem. Rujukan: [S1] Bagian 2.2; [S2] Klausul 5.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin tabel DFMEA komponen dari pemasok ke dokumen sistem tanpa menambahkan interaksi antar-domain.</p>

  </details>

  <details>
  <summary><h3>C. Posisi DFMEA dan pengujian integrasi pada V-Model VDI 2206</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara dekomposisi desain sisi kiri V-Model dan verifikasi integrasi sisi kanan V-Model.</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan langsung kebutuhan sistem ke desain lintas-domain, uji HIL, dan uji stress screen sebelum produksi massal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V-Model VDI 2206; tahap perancangan sistem, perancangan spesifik domain, integrasi sistem, dan verifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan DFMEA sistem tepat setelah arsitektur fungsi selesai. 2. Tautkan setiap item prioritas tinggi ke rencana uji integrasi pada sisi kanan V. 3. Jalankan ulang tinjauan DFMEA setiap kali desain berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Temuan risiko tinggi pada antarmuka pembacaan suhu di sisi kiri V langsung melahirkan kasus uji injeksi sensor putus pada rig HIL di sisi kanan V sebelum prototipe mekanik dirakit.</p>
  <p><strong>Latihan:</strong> Petakan tiga aktivitas berikut ke sisi kiri atau sisi kanan V-Model: pembuatan boundary diagram, pengujian thermal cycling ESS, dan penentuan ambang batas alarm.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada siklus verifikasi teknis; tidak membahas manajemen proyek Agile perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kerangka DFMEA dengan alur pengembangan standar VDI 2206. Rujukan: [S9] Bagian 4.2; [S10] Gambar 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Baru menulis DFMEA setelah prototipe fisik selesai dirakit sehingga perbaikan desain menjadi sangat mahal.</p>

  </details>

  <details>
  <summary><h3>D. Fondasi matematis keandalan: diagram blok seri dan paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang keberhasilan misi sistem dari keandalan subsistem mekanik, elektrik, dan perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan konfigurasi seri (satu gagal maka sistem gagal) dibandingkan konfigurasi redundansi paralel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R_seri = ∏ R_i; R_paralel = 1 − ∏ (1 − R_i); laju kegagalan λ; MTBF = 1/λ (pada asumsi λ konstan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah subsistem memiliki jalur cadangan. 2. Kalikan nilai R_i untuk semua blok seri. 3. Hitung peluang gagal bersama untuk blok paralel lalu kurangkan dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika subsistem mekanik R_mech = 0,992, elektrik R_elec = 0,988, dan perangkat lunak R_sw = 0,995 disusun seri, maka R_sys = 0,97520. Menambah satu sensor cadangan paralel (R_s = 0,980) menaikkan keandalan simpul sensor dari 0,980 menjadi 0,99960.</p>
  <p><strong>Latihan:</strong> Hitung keandalan total suatu sistem seri jika subsistem aktuator (0,975) ditambahkan ke rangkaian seri pada contoh di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi independensi kegagalan dan laju gagal konstan; tidak membahas kegagalan sebab bersama (CCF) mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan dasar kuantitatif bagi penilaian risiko dan prioritas pengujian. Rujukan: [S4] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung persentase keandalan atau mengabaikan fakta bahwa sensor paralel dapat gagal akibat catu daya yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Kurva bak mandi (bathtub curve) dan sasaran uji keandalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga fase umur hidup produk mekatronik agar strategi pengujian integrasi dan stress screen tepat sasaran.</p>

  <h4>Poin bahasan</h4>
  <p>Kegagalan dini (infant mortality), laju gagal acak konstan, dan keausan (wear-out) pada komponen mekanik maupun elektronik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju bahaya h(t); MTBF untuk sistem dapat diperbaiki; MTTF untuk komponen sekali pakai; B10 life.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Environmental Stress Screening (ESS) untuk menyaring cacat dini sebelum pengiriman. 2. Gunakan DFMEA dan margin desain untuk menekan laju acak. 3. Gunakan uji umur dipercepat (ALT) untuk memetakan fase keausan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sistem dengan laju gagal gabungan λ = 4,5 × 10^-5 gagal/jam memiliki MTBF = 22.222,2 jam. Pada operasi kontinu t = 1.000 jam, peluang bertahan tanpa gangguan adalah R(1.000) = e^(−λt) = 0,9560.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa uji thermal cycling singkat (ESS) tidak cocok dipakai untuk memperkirakan umur keausan total bantalan mekanik selama 10 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas estimasi parameter statistik Weibull tiga-parameter secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari konsep keandalan dasar menuju analisis mode gagal pada bab berikutnya. Rujukan: [S4] Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MTBF 20.000 jam berarti setiap unit pasti beroperasi tanpa gagal sampai tepat 20.000 jam.</p>

  </details>

  <details>
  <summary><h3>F. Pemetaan pemangku kepentingan keandalan lintas tim</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan peran, hak keputusan, dan jalur eskalasi antara tim mekanik, elektrik, perangkat lunak, dan jaminan mutu sepanjang proyek mekatronika.</p>

  <h4>Poin bahasan</h4>
  <p>Tanggung jawab RACI untuk pemetaan batas antarmuka, kepemilikan baris DFMEA, persetujuan hasil uji HIL/ESS, dan keputusan kesiapan rilis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RACI (Responsible, Accountable, Consulted, Informed); moderator DFMEA; pemilik tindakan (action owner); gerbang rilis (release gate).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu penanggung jawab tunggal (Accountable) pada setiap paket kerja keandalan. 2. Pastikan seluruh tiga disiplin (M, E, SW) berstatus Consulted atau Responsible pada setiap baris antarmuka. 3. Jadwalkan tinjauan mingguan terhadap seluruh aksi AP High yang masih terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada proyek modul aktuator, insinyur sistem memegang peran Accountable untuk RTM akhir, sedangkan insinyur elektrik memimpin uji FIU pada rig HIL dan insinyur perangkat lunak memvalidasi logika timeout.</p>
  <p><strong>Latihan:</strong> Susun matriks RACI sederhana untuk empat peran (Mekanik, Elektrik, SW, QA) pada tiga aktivitas: pengisian Interface Matrix, uji thermal cycling ESS, dan persetujuan Go/No-Go rilis.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tata kelola teknis tim rekayasa dalam proyek integrasi; tidak membahas struktur organisasi korporat atau penggajian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi fondasi teknis Bab 1 dengan kejelasan tanggung jawab manusia sebelum melangkah ke pembuatan boundary diagram pada Bab 2. Rujukan: [S1] Bagian 1.4; [S9] Bagian 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan dua nama departemen pada satu aksi DFMEA sehingga ketika tenggat waktu lewat tidak ada pihak yang merasa bertanggung jawab menyelesaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pemetaan Batas Sistem dan Matriks Antarmuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan pembuatan boundary diagram dan P-diagram untuk menangkap seluruh aliran daya, sinyal, material, serta gangguan lingkungan sebelum tabel DFMEA diisi.</p>

  <details>
  <summary><h3>A. Menyusun boundary diagram lintas-domain yang tegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar batas fisik dan fungsional sistem mekatronik sehingga tidak ada antarmuka eksternal atau internal yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <p>Elemen internal, elemen eksternal, pengguna/operator, serta lima tipe hubungan antarmuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Boundary diagram; tipe hubungan: M (mekanik), E (energi/listrik), I (informasi/sinyal), T (termal), dan Mat (material).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan seluruh subsistem dalam kotak persegi. 2. Gambar garis tebal batas sistem. 3. Beri label arah dan jenis energi/data pada setiap garis yang melintasi batas kotak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada modul aktuator linier elektrik, garis daya 24 V DC dan komunikasi CAN melintasi batas menuju pengontrol induk, sedangkan gaya dorong mekanik dan disipasi panas melintasi batas menuju rangka mesin.</p>
  <p><strong>Latihan:</strong> Identifikasi tiga hubungan eksternal (selain listrik dan sinyal) yang melintasi batas sistem pada mesin pemotong otomatis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambar teknik CAD mekanik detail.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah pemahaman arsitektur dari Bab 1 menjadi peta visual antarmuka terstruktur. Rujukan: [S1] Langkah 2; [S2] Klausul 5.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan antarmuka termal, getaran, atau interaksi manual operator pada boundary diagram.</p>

  </details>

  <details>
  <summary><h3>B. P-Diagram untuk fungsi, faktor derau, dan keadaan galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan sinyal masukan, hasil ideal, faktor derau (noise factors), dan error states pada setiap fungsi kritis.</p>

  <h4>Poin bahasan</h4>
  <p>Lima kelas faktor derau: variasi antar-unit, keausan seiring waktu, beban pelanggan, lingkungan, dan interaksi sistem lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Input signal; Ideal output; Control factors; Noise factors (N1–N5); Error states.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan satu fungsi utama dengan pola kata kerja-benda terukur. 2. Daftarkan minimal satu derau di tiap kelas N1–N5. 3. Hubungkan setiap derau dengan gejala error state yang mungkin timbul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk fungsi menggeser pintu geser 800 mm dalam 1,5 s ± 0,1 s, derau lingkungan meliputi kelembapan 85% yang menaikkan gesekan rel dan fluktuasi tegangan turun dari 24 V ke 21 V.</p>
  <p><strong>Latihan:</strong> Tuliskan satu faktor derau dari kategori 'keausan seiring waktu' dan satu dari kategori 'interaksi sistem' untuk modul konveyor servo.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi input-output fungsi; tidak membahas optimasi eksperimen Taguchi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi boundary diagram dengan kondisi batas pengoperasian nyata. Rujukan: [S1] Bagian 2.3; [S4] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis fungsi secara kabur seperti 'bekerja dengan baik' sehingga error state tidak dapat diukur.</p>

  </details>

  <details>
  <summary><h3>C. Matriks antarmuka N×N untuk menjaring mode gagal tersembunyi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi secara sistematis setiap pasangan subsistem yang berpotensi saling mengganggu melalui matriks persegi.</p>

  <h4>Poin bahasan</h4>
  <p>Penyusunan baris dan kolom untuk subsistem mekanik, elektrik, sensor, kontroler, dan perangkat lunak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Interface Matrix (I-Matrix); kode interaksi (P = fisik, E = energi, S = sinyal, T = termal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cantumkan seluruh n subsistem pada baris dan kolom. 2. Biarkan diagonal utama kosong. 3. Tandai sel (i, j) bila keluaran i memengaruhi j, lalu turunkan menjadi baris DFMEA bila risikonya signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sistem 6 subsistem terdapat 6×5 = 30 pasangan berarah; matriks menyingkap interaksi tak langsung antara modul daya PWM (panas/EMI) dan sensor posisi Hall yang sebelumnya tidak ada di skema kabel.</p>
  <p><strong>Latihan:</strong> Berapa banyak pasangan interaksi berarah maksimum yang harus diperiksa apabila sebuah sistem mekatronik memiliki 8 subsistem?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada interaksi fungsional; tidak membahas matriks desain struktur DSM lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari pemodelan antarmuka menuju pengisian baris tabel DFMEA. Rujukan: [S1] Bagian 2.2; [S9] Bagian 4.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya meninjau sel di sekitar kabel skematik sehingga kopling termal dan getaran mekanik terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Pohon fungsi (function tree) lintas M-E-SW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah satu kebutuhan sistem utama menjadi sub-fungsi terukur di tingkat subsistem mekanik, elektrik, dan perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <p>Hierarki kebutuhan tingkat sistem, sub-fungsi, dan syarat kinerja numerik beserta toleransi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Function Net / Function Tree; relasi 'bagaimana' (ke kanan) dan 'mengapa' (ke kiri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari fungsi puncak sistem. 2. Pecah ke level subsistem dengan pertanyaan 'bagaimana fungsi ini dicapai?'. 3. Periksa setiap simpul dengan ukuran kuantitatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Fungsi 'hentikan poros kurang dari 0,5 s saat E-Stop' dipecah menjadi: pemutusan daya mekanis/elektrik (relai keselamatan), pengereman dinamis (driver), dan pemantauan kecepatan nol (firmware).</p>
  <p><strong>Latihan:</strong> Pecah satu fungsi 'jaga suhu ruang sampel 37 ± 0,5 °C' menjadi tiga sub-fungsi pada domain mekanik, elektrik, dan perangkat lunak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemodelan SysML secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan struktur sebab-akibat yang memudahkan pengisian kolom Efek Kegagalan pada DFMEA. Rujukan: [S1] Langkah 3; [S10] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur daftar komponen fisik ke dalam pohon fungsi sehingga fokus pada perilaku gagal hilang.</p>

  </details>

  <details>
  <summary><h3>E. Prioritas subsistem kritis sebelum sesi DFMEA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring area berisiko paling tinggi agar waktu rapat tim DFMEA fokus pada fitur baru, antarmuka padat, dan keselamatan.</p>

  <h4>Poin bahasan</h4>
  <p>Kriteria penyaringan: kebaruan teknologi, riwayat keluhan lapangan, kompleksitas antarmuka, dan dampak keselamatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Risk Screening Checklist; tingkat prioritas tinggi/sedang/rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri skor kebaruan (1–3) dan dampak kegagalan (1–3) tiap subsistem. 2. Fokuskan lokakarya DFMEA penuh pada skor gabungan 6–9. 3. Gunakan referensi DFMEA lama untuk komponen standar matang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Modul rangka baja standar berskor 2 tidak dibahas panjang lebar, sedangkan penggerak baru berbasis firmware kustom berskor 9 langsung dijadwalkan dua sesi tinjauan lintas-domain.</p>
  <p><strong>Latihan:</strong> Tentukan dua kriteria tambahan yang membuat sebuah subsistem tetap wajib ditinjau ulang meski secara fisik tidak berubah dari model sebelumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyaring ruang lingkup rapat; tidak menghapus kewajiban dokumentasi perubahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup fase persiapan dan membuka penyusunan baris mode gagal di Bab 3. Rujukan: [S1] Bagian 1.4; [S2] Klausul 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan seluruh baut dan braket standar sama mendalamnya dengan kontroler baru sehingga tim kehabisan waktu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mode Kegagalan Lintas-Domain (Interface Failure Modes)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkatalogkan pola kegagalan khas pada perbatasan mekanik-elektrik, elektrik-perangkat lunak, dan sensor-lingkungan.</p>

  <details>
  <summary><h3>A. Kegagalan antarmuka mekanik-elektrik: konektor, getaran, dan keausan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi mode gagal akibat tegangan mekanis yang merusak keandalan kontak listrik dan kabel bergerak.</p>

  <h4>Poin bahasan</h4>
  <p>Fretting corrosion, kabel putus lelah lentur, kelonggaran terminal baut akibat getaran, dan kebocoran segel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contact resistance drift; intermittency; strain relief failure; IP ingress.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa frekuensi getaran alami rangka terhadap braket konektor. 2. Pastikan radius tekuk kabel gerak memenuhi rating pabrikan. 3. Tambahkan pengunci mekanis konektor di area bergetar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Getaran motor 120 Hz menyebabkan fretting pada pin sinyal analog 4–20 mA sehingga resistansi kontak naik sesaat dan pembacaan tekanan melonjak palsu tanpa memutus kabel secara permanen.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga gejala khas gangguan kontak konektor intermiten saat diuji dengan multimeter biasa dibanding osiloskop atau perekam data.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metalurgi pelapisan emas pada kontak konektor.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan matriks antarmuka Bab 2 ke domain perbatasan fisik paling umum di pabrik. Rujukan: [S4] Bab 9; [S5] Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konektor hanya gagal dalam kondisi putus total (open circuit) dan mengabaikan kenaikan resistansi sesaat.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan antarmuka elektrik-perangkat lunak: ADC, derau, dan timing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana sinyal listrik cacat atau keterlambatan waktu berubah menjadi keputusan salah di perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <p>Saturasi ADC, aliasing akibat laju sampling rendah, bounce sakelar mekanis, dan reset brownout tegangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sampling rate f_s; frekuensi Nyquist f_s/2; debounce window; watchdog timer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan f_s lebih besar dari dua kali frekuensi sinyal tertinggi plus filter anti-aliasing. 2. Terapkan debounce pada seluruh input sakelar mekanis. 3. Validasi perilaku software saat tegangan turun perlahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sakelar batas mekanis memantul (bounce) selama 4 ms saat tertutup; tanpa filter debounce 10 ms di perangkat lunak, penghitung siklus bertambah tiga kali lipat pada satu gerakan fisik.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko yang terjadi pada pembacaan arus motor apabila perangkat lunak melakukan sampling 200 Hz terhadap derau switching PWM tanpa filter analog rendah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode assembly driver ADC.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pola gagal fisik menuju perbatasan logika digital. Rujukan: [S5] Bab 6; [S4] Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji perangkat lunak hanya dengan input angka sempurna dari simulator tanpa derau, saturasi, atau sinyal macet.</p>

  </details>

  <details>
  <summary><h3>C. Kegagalan perangkat lunak memengaruhi perangkat keras (perintah destruktif)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kesalahan logika yang menghasilkan perintah aktuator berbahaya atau melampaui batas mekanik.</p>

  <h4>Poin bahasan</h4>
  <p>Overflow bilangan bulat, kebalikan tanda kontrol umpan balik, tidak adanya soft-limit gerak, dan stuck-output saat hang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Actuator command saturation; fail-safe state; watchdog cutoff; hardware limit switch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang pembatas perangkat keras independen di luar perangkat lunak untuk batas gerak ekstrem. 2. Konfigurasi watchdog timer agar output kembali ke kondisi aman bila CPU macet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Overflow variabel int16 dari +32.767 ke −32.768 pada referensi kecepatan menyebabkan motor berbalik arah penuh secara instan dan mematahkan kopling elastis.</p>
  <p><strong>Latihan:</strong> Mengapa batas gerak perangkat lunak (soft-limit) saja tidak cukup melindungi aktuator hidrolik atau motor servo berdaya besar?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode verifikasi formal kode sumber MISRA-C secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan arah kegagalan balik dari domain SW menuju M dan E. Rujukan: [S5] Bab 10; [S2] Klausul 5.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perangkat lunak 'tidak pernah aus' sehingga tidak perlu masuk dalam DFMEA sistem.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan termal dan lingkungan lintas-domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri rambatan panas lokal dari elektronika daya menuju sensor presisi, pelumas mekanik, dan penuaan kapasitor.</p>

  <h4>Poin bahasan</h4>
  <p>Thermal runaway, ekspansi termal tak seragam, kondensasi titik embun, dan degradasi insulasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔT operasi; koefisien muai termal; derating suhu komponen semikonduktor dan kapasitor elektrolit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan sumber panas utama (driver, transformator, gesekan bantalan). 2. Periksa suhu udara internal kabinet pada kondisi beban puncak + suhu ruang maksimum pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Driver motor dipasang tepat di bawah papan sensor optik; kenaikan suhu 25 °C memicu pergeseran mekanik braket plastik sebesar 0,3 mm sehingga akurasi posisi melenceng di akhir shift.</p>
  <p><strong>Latihan:</strong> Sebutkan dua komponen elektronik yang umur pakainya paling cepat turun akibat kenaikan suhu kabinet sebesar 15 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan simulasi CFD aliran udara kabinet.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan derau lingkungan dari P-Diagram dengan kegagalan nyata di lapangan. Rujukan: [S4] Bab 9; [S6] Lampiran A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu internal kabinet hanya dengan pintu terbuka atau pada beban tanpa gerak.</p>

  </details>

  <details>
  <summary><h3>E. Kegagalan senyap (latent failure) dan diagnosa kurang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi cacat pada jalur cadangan atau sirkuit pengaman yang tidak terlihat selama operasi normal.</p>

  <h4>Poin bahasan</h4>
  <p>Sekring jalur cadangan putus tanpa indikator, relai keselamatan macet tertutup (welded contact), dan sensor beku (frozen value).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Latent fault; diagnostic coverage (DC); stuck-at fault; plausibility check.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan uji kewajaran (plausibility check) antar-sinyal yang berkorelasi. 2. Jadwalkan uji otomatis (proof test) atau pembacaan umpan balik kontak bantu relai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sensor suhu macet melaporkan angka konstan 25,0 °C sementara pemanas terus menyala penuh; pengecekan kewajaran mendeteksi suhu tidak berubah selama 60 s saat daya 100% sehingga alarm segera aktif.</p>
  <p><strong>Latihan:</strong> Berikan satu contoh pengecekan kewajaran sederhana antara perintah tegangan ke motor dan pembacaan encoder atau sensor arus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan SIL kuantitatif lengkap (cakupan Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bekal penting saat menilai skor Detection (D) pada Bab 4. Rujukan: [S2] Klausul 6.3; [S4] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tidak adanya alarm berarti seluruh sirkuit pengaman masih dalam kondisi sehat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penilaian Risiko — RPN Tradisional dan Action Priority (AP) AIAG-VDA</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan pemberian skor Severity, Occurrence, dan Detection, kelemahan RPN tunggal, serta transisi menuju tabel Action Priority AIAG-VDA 2019.</p>

  <details>
  <summary><h3>A. Skala Severity (S), Occurrence (O), dan Detection (D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menstandarkan kriteria penilaian 1–10 agar diskusi lintas tim konsisten dan bebas bias subjektif.</p>

  <h4>Poin bahasan</h4>
  <p>Severity menilai dampak pada pengguna/keselamatan, Occurrence menilai peluang munculnya penyebab, Detection menilai peluang gagal tertangkap sebelum rilis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S (1–10), O (1–10), D (1–10); S = 9–10 khusus dampak keselamatan dan pelanggaran regulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sepakati tabel definisi S, O, D sebelum rapat dimulai. 2. Nilai Severity semata berdasarkan efek akhir (bukan kemudahan deteksi). 3. Nilai Detection berdasarkan efektivitas kontrol desain saat ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kontak relai E-Stop macet tertutup diberi S = 9 atau 10 meskipun peluang terjadinya sangat rendah (O = 2), sebab efeknya menyangkut keselamatan langsung operator.</p>
  <p><strong>Latihan:</strong> Jelaskan perbedaan cara menilai Detection pada DFMEA desain dibanding penilaian kemampuan inspeksi operator di lini produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan skala referensi AIAG-VDA 2019 secara umum tanpa mengikat aturan internal spesifik perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan daftar mode gagal Bab 3 menjadi angka prioritas risiko yang dapat dibandingkan. Rujukan: [S1] Bagian 2.5; [S2] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan skor Severity secara keliru hanya karena tim telah menambahkan lampu alarm peringatan.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan RPN dan tiga keterbatasan mendasarnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa perkalian S × O × D bisa menyesatkan saat menentukan prioritas perbaikan keselamatan.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga kelemahan: skor berbeda menghasilkan RPN sama, mengabaikan bobot khusus Severity tinggi, serta tidak semua angka 1–1.000 terdistribusi merata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RPN = S × O × D (rentang 1–1.000).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung RPN sebagai penanda awal saja. 2. Selalu urutkan berdasarkan Severity tertinggi dahulu sebelum melihat perkalian RPN total. 3. Jangan memakai satu ambang batas RPN kaku (misalnya 100) untuk semua kasus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mode gagal A (S=8, O=5, D=6) memiliki RPN = 240, sedangkan mode gagal keselamatan B (S=10, O=2, D=4) hanya RPN = 80. Mengandalkan batas RPN 100 secara buta dapat meloloskan bahaya keselamatan B.</p>
  <p><strong>Latihan:</strong> Bandingkan dua skenario (S=9, O=3, D=3) dan (S=3, O=9, D=3): keduanya ber-RPN 81, mana yang wajib ditangani lebih dulu dan mengapa?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada interpretasi rekayasa praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan industri beralih ke metode Action Priority pada subbab berikutnya. Rujukan: [S1] Bagian 2.5; [S3] Bagian 4.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak menindaklanjuti item keselamatan S = 10 hanya karena nilai RPN-nya berada di bawah 100.</p>

  </details>

  <details>
  <summary><h3>C. Action Priority (AP) pada standar AIAG-VDA 2019</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan klasifikasi Tinggi (H), Sedang (M), dan Rendah (L) untuk memaksa tim memprioritaskan kombinasi S, O, dan D secara lebih adil.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan prioritas logis: S=9–10 dengan O sedang atau D buruk otomatis menjadi High (H).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AP: High (H), Medium (M), Low (L) berdasarkan tabel logika kombinasi (S, O, D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan S, O, dan D. 2. Cocokkan ke tabel prioritas AP AIAG-VDA. 3. Wajibkan tindakan perbaikan terukur pada semua baris H dan tinjau kelayakan teknis pada baris M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada contoh sebelumnya, kasus B (S=10, O=2, D=4) langsung diklasifikasikan High (H) atau Medium (M) sesuai tabel resmi AIAG-VDA sehingga tidak mungkin tersisih di bawah kasus kosmetik.</p>
  <p><strong>Latihan:</strong> Jelaskan dua keuntungan praktis penggunaan AP (H/M/L) bagi manajer proyek saat meninjau ratusan baris tabel DFMEA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyalin keseluruhan matriks tabel hak cipta AIAG-VDA baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbarui cara penetapan prioritas menuju rencana aksi pencegahan dan deteksi di Bab 5. Rujukan: [S1] Bagian 2.5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah angka O dan D tanpa bukti pengujian baru sekadar untuk menurunkan status AP dari H menjadi L.</p>

  </details>

  <details>
  <summary><h3>D. Analisis kekritisan (FMECA) menggunakan matriks risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh item DFMEA ke bidang dua dimensi Occurrence versus Severity untuk komunikasi visual eksekutif.</p>

  <h4>Poin bahasan</h4>
  <p>Plot sebar titik risiko dan garis kontur penerimaan risiko merah-kuning-hijau.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks S×O; zona tidak diterima, ALARP (serendah mungkin yang layak secara praktis), dan dapat diterima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot nomor ID setiap mode gagal pada sumbu O (horizontal) dan S (vertikal). 2. Kelompokkan titik merah di sudut kanan atas untuk tindakan wajib sebelum rilis desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan menempatkan 35 mode gagal pada satu grafik 5×5, tim manajemen langsung melihat 4 risiko merah pada antarmuka aktuator dan sensor pintu yang memerlukan perubahan perangkat keras.</p>
  <p><strong>Latihan:</strong> Mengapa grafik matriks S×O sangat berguna sebagai pendamping tabel DFMEA saat presentasi tinjauan desain (design review)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan risiko keuangan aktuarial.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alat komunikasi visual dari data numerik tabel DFMEA. Rujukan: [S2] Klausul 8; [S3] Lampiran.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi matriks tanpa mencantumkan ID item sehingga tidak bisa dilacak kembali ke baris DFMEA.</p>

  </details>

  <details>
  <summary><h3>E. Aturan revisi skor pasca-tindakan optimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga integritas data DFMEA dengan hanya menurunkan skor O atau D setelah bukti verifikasi lulus.</p>

  <h4>Poin bahasan</h4>
  <p>Pencegahan (mengurangi O) selalu lebih unggul daripada deteksi tambahan (mengurangi D).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target S, O, D sesudah aksi; status aksi (terbuka/dalam uji/selesai terverifikasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat penanggung jawab dan tenggat waktu tiap aksi. 2. Jalankan uji validasi (simulasi/HIL/ESS). 3. Perbarui skor revisi hanya jika hasil uji mendukung efektivitas perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penambahan filter RC dan uji injeksi derau pada HIL membuktikan false trip hilang 100%, sehingga skor D baru diturunkan dari 6 menjadi 3 dan dicatat rujukan nomor laporan ujinya.</p>
  <p><strong>Latihan:</strong> Uraikan mengapa mengganti desain mekanik agar tidak mungkin salah pasang (poka-yoke) lebih efektif daripada menambahkan peringatan pemeriksaan di layar HMI.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alur persetujuan dokumen ISO 9001.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup penilaian risiko dan masuk ke arsitektur desain pengamanan pada Bab 5. Rujukan: [S1] Bagian 2.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup baris aksi sebagai 'selesai' ketika baru membuat sketsa solusi namun belum diuji.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Strategi Pencegahan dan Toleransi Kegagalan pada Antarmuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pola desain untuk memutus rambatan kegagalan, seperti fail-safe, derating, watchdog, dan isolasi galat.</p>

  <details>
  <summary><h3>A. Prinsip fail-safe dan kondisi aman (safe state) lintas-domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kondisi akhir yang tidak membahayakan manusia maupun mesin ketika daya listrik, udara, atau komunikasi terputus.</p>

  <h4>Poin bahasan</h4>
  <p>De-energized to safe, pegas penutup katup, rem parkir elektromagnetik normal-aktif (spring-applied).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Safe state; fail-safe; normally-closed (NC) untuk rantai E-Stop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kondisi aman tiap aktuator (berhenti, mengunci, atau melepas tekanan). 2. Rancang mekanisme fisik agar kehilangan energi otomatis mengarah ke safe state.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rem sumbu vertikal robot menggunakan kopling pegas normal-mengunci yang dibuka oleh daya 24 V DC; begitu listrik padam saat E-Stop, lengan langsung tertahan tidak jatuh menimpa benda kerja.</p>
  <p><strong>Latihan:</strong> Tentukan safe state yang paling tepat untuk tiga sistem: katup pasokan gas mudah terbakar, klem vertikal pemegang beban berat, dan pemanas ruang uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi PL/SIL komponen keselamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti item risiko tinggi Bab 4 dengan desain proteksi fisik. Rujukan: [S4] Bab 10; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kontak normal-terbuka (NO) untuk sakelar E-Stop sehingga kabel putus justru tidak dapat menghentikan mesin.</p>

  </details>

  <details>
  <summary><h3>B. Derating elektrik, termal, dan mekanik untuk menekan laju gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoperasikan komponen di bawah kapasitas nominalnya untuk memperpanjang umur pakai dan memperbesar margin ketahanan.</p>

  <h4>Poin bahasan</h4>
  <p>Pedoman derating umum: tegangan kapasitor 60%–70%, daya resistor 50%, beban bantalan dinamis, dan arus relai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Stress ratio = Beban aktual / Rating nominal; margin keamanan termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beban puncak terburuk (termasuk transien start-up). 2. Terapkan faktor derating sesuai jenis komponen. 3. Verifikasi suhu sambungan tetap di bawah batas pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memakai kapasitor elektrolit berating 50 V pada rel 24 V DC (rasio 48%) dan menaikkan rating suhu dari 85 °C ke 105 °C melipatgandakan perkiraan umur operasional secara drastis.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa relai yang terus-menerus memutus arus induktif motor pada 95% rating arus nominalnya jauh lebih cepat mengalami pengelasan kontak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pedoman perancangan mekatronik umum; tidak membahas tabel derating kedirgantaraan militer.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan solusi pencegahan (menurunkan nilai O) pada baris DFMEA. Rujukan: [S4] Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rating komponen tepat sama dengan beban kerja nominal tanpa memperhitungkan lonjakan arus start atau suhu kabinet.</p>

  </details>

  <details>
  <summary><h3>C. Isolasi galat, watchdog, dan toleransi gangguan sementara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah satu kegagalan kecil di satu modul merembet melumpuhkan seluruh pengontrol sistem mekatronik.</p>

  <h4>Poin bahasan</h4>
  <p>Isolator optik/galvanik, sekring terbagi per cabang, watchdog eksternal, dan pemulihan terkendali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Galvanic isolation; watchdog timeout; graceful degradation; fault containment zone.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan catu daya sensor dari aktuator induktif berat. 2. Gunakan watchdog eksternal berbasis perangkat keras untuk memantau detak jantung CPU. 3. Pastikan cabang korslet tidak mematikan seluruh sistem kontrol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penambahan isolator galvanik dan regulator terpisah pada bus sensor mencegah lonjakan induktif 60 V dari kontaktor mereset mikrokontroler utama di tengah siklus produksi.</p>
  <p><strong>Latihan:</strong> Jelaskan perbedaan antara watchdog perangkat lunak internal dan watchdog perangkat keras eksternal dalam menangani CPU yang macet.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas skema papan PCB multilayer secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Memutus jalur rambatan error antar-domain pada matriks antarmuka. Rujukan: [S5] Bab 10; [S4] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan satu sekring utama besar untuk melindungi beban daya besar dan papan sensor sensitif secara bersamaan.</p>

  </details>

  <details>
  <summary><h3>D. Interlock rantai E-Stop lintas-domain (pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan jalur penghentian darurat bersifat perangkat keras langsung sehingga tidak bergantung pada kesehatan perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <p>Rangkaian E-Stop ganda, pemutusan daya penggerak sebelum rem, dan umpan balik status ke kontroler.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E-Stop chain; kontak NC seri; relai keselamatan kanal ganda (analisis SIL penuh ada di Buku 22).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan pemutusan energi aktuator utama dilakukan oleh relai keselamatan perangkat keras. 2. Kirim sinyal status tambahan ke perangkat lunak hanya untuk tampilan dan pencatatan alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada sel uji mekatronik, menekan tombol jamur E-Stop memutus koil kontaktor daya motor secara langsung dalam waktu kurang dari 25 ms meski perangkat lunak antarmuka sedang membeku.</p>
  <p><strong>Latihan:</strong> Mengapa program komputer atau PLC non-safety tidak boleh menjadi satu-satunya penghubung antara tombol E-Stop dan pemutusan daya motor berbahaya?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis SIL (Safety Integrity Level) dan ISO 13849-1:2023 lengkap berada di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan keselamatan fungsional antarmuka sesuai instruksi buku. Rujukan: [S2] Klausul 6.3; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perintah reset otomatis begitu tombol E-Stop dilepas tanpa aksi konfirmasi sengaja dari operator.</p>

  </details>

  <details>
  <summary><h3>E. Poka-yoke fisik dan konektor berkunci (keyed connectors)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus kemungkinan kesalahan perakitan dan pemasangan kabel selama produksi atau perawatan lapangan.</p>

  <h4>Poin bahasan</h4>
  <p>Konektor berbeda pin/warna/kunci sudut, pin dowel asimetris, dan pelabelan permanen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Poka-yoke (mistake proofing); keyed connector; asymmetric bolt pattern.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap pasangan konektor identik yang berdekatan. 2. Bedakan ukuran, warna, atau posisi kunci mekanik untuk menghindari tertukar antara jalur daya 24 V dan jalur sensor 5 V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pola 4 baut asimetris pada braket sensor memastikan teknisi tidak mungkin memasangnya terbalik 180° saat penggantian darurat pada shift malam.</p>
  <p><strong>Latihan:</strong> Sebutkan dua keuntungan mengganti dua konektor 4-pin identik dengan satu konektor 4-pin dan satu konektor 5-pin (1 pin kosong).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perakitan manual lini produksi massal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab desain pencegahan sebelum masuk ke perencanaan pengujian integrasi. Rujukan: [S1] Bagian 2.6; [S4] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan stiker peringatan kecil sebagai satu-satunya pencegah kesalahan colok dua kabel identik yang berbeda tegangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ketertelusuran Kebutuhan → Desain → Verifikasi (RTM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun matriks ketertelusuran agar setiap kebutuhan keandalan, fungsi kritis, dan temuan DFMEA memiliki bukti pengujian yang jelas.</p>

  <details>
  <summary><h3>A. Anatomi Requirements Traceability Matrix (RTM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan secara dua arah antara kebutuhan sistem, elemen desain, baris DFMEA, dan kasus uji verifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom ID Kebutuhan, Spesifikasi Teknis, ID Komponen/SW, ID DFMEA, ID Kasus Uji, dan Status Lulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Traceability forward (kebutuhan ke uji) dan backward (uji kembali ke kebutuhan); orphaned requirement.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri kode unik stabil pada setiap kebutuhan (misalnya REQ-012). 2. Tautkan setiap item risiko tinggi DFMEA ke minimal satu ID uji. 3. Pastikan tidak ada baris kebutuhan tanpa pasangan metode uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kebutuhan REQ-014 ('berhenti penuh di bawah 0,3 s') tertaut ke DFMEA-007 (rem lambat) dan diverifikasi oleh protokol uji HIL-004 serta uji fisik SAT-011.</p>
  <p><strong>Latihan:</strong> Jelaskan apa yang dimaksud dengan 'kebutuhan yatim' (orphaned requirement) dalam audit ketertelusuran dan apa risikonya saat rilis produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penggunaan perangkat lunak ALM/DOORS berbayar secara spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung dokumentasi yang mengikat DFMEA Bab 1–5 ke pengujian Bab 7–15. Rujukan: [S9] Bagian 4.2; [S8] Klausul 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan kebutuhan, tabel DFMEA, dan laporan uji dalam file terpisah tanpa ID penghubung silang.</p>

  </details>

  <details>
  <summary><h3>B. Menurunkan kriteria uji terukur dari temuan DFMEA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah deskripsi umum pada kolom efek kegagalan menjadi batas lulus/gagal numerik yang objektif.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan antara mode gagal, kondisi pemicu uji, alat ukur, dan kriteria lulus kuantitatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pass/fail criteria; batas toleransi; durasi pemaparan uji; metode VCRM (Verification Cross Reference Matrix).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil satu mode gagal AP High/Medium. 2. Definisikan input batas ekstrem untuk memicunya. 3. Tulis angka ambang lulus yang bisa dinilai sama oleh penguji berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pernyataan kabur 'cek respons sensor' diubah menjadi 'saat kabel sinyal diputus selama 100 ms, keluaran aktuator beralih ke posisi mati dalam waktu kurang dari 50 ms dan kode alarm E-104 muncul'.</p>
  <p><strong>Latihan:</strong> Ubah pernyataan 'uji ketahanan suhu modul kontroler' menjadi satu kriteria lulus/gagal yang spesifik dan terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik perancangan statistik sampel lulus/gagal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan spesifikasi kasus uji yang langsung dapat dijalankan pada rig HIL dan uji lingkungan. Rujukan: [S8] Klausul 7; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kriteria uji subjektif seperti 'berjalan lancar' atau 'tidak terasa terlalu panas'.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan metode verifikasi: uji, analisis, inspeksi, atau demonstrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan cara pembuktian paling ekonomis dan tepat untuk setiap jenis kebutuhan teknis.</p>

  <h4>Poin bahasan</h4>
  <p>Empat metode standar: Test (uji ukur), Analysis (perhitungan/simulasi), Inspection (periksa fisik), Demonstration (tunjuk fungsi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>VCRM (T/A/I/D); kapan wajib Test fisik dibanding Analysis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Analysis untuk batas struktural sulit diuji destruktif. 2. Gunakan Inspection untuk kabel, label, dan torsi baut. 3. Gunakan Test untuk perilaku dinamis lintas-domain dan keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pemenuhan dimensi jarak aman diukur dengan Inspection, margin tegangan dihitung dengan Analysis, dan waktu henti darurat wajib dibuktikan lewat Test langsung.</p>
  <p><strong>Latihan:</strong> Tentukan metode verifikasi (T/A/I/D) paling tepat untuk: ketebalan pelat dudukan, fungsi lampu indikator alarm, dan ketahanan getaran acak 2 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi laboratorium terakreditasi eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan penggunaan sumber daya laboratorium uji agar tepat guna. Rujukan: [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan simulasi komputer (Analysis) saja untuk membuktikan keandalan fungsi keselamatan fisik.</p>

  </details>

  <details>
  <summary><h3>D. Mengelola perubahan desain (engineering change) pada RTM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar setiap revisi perangkat keras atau pembaruan firmware otomatis memicu peninjauan ulang kasus uji terdampak.</p>

  <h4>Poin bahasan</h4>
  <p>Analisis dampak perubahan (impact analysis), penandaan versi dokumen, dan uji regresi terfokus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ECO/ECN (Engineering Change Order/Notice); baseline versi; regression test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap perubahan kode atau komponen pada nomor baseline. 2. Telusuri mundur di RTM untuk menemukan semua kebutuhan dan kasus uji yang terhubung. 3. Jalankan ulang uji terdampak sebelum rilis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggantian vendor sensor tekanan memicu pengulangan uji linearitas, uji waktu respons, dan uji thermal cycling untuk satu subsistem terkait tanpa harus mengulang seluruh uji mekanik rangka.</p>
  <p><strong>Latihan:</strong> Apa bahaya yang timbul bila tim perangkat lunak merilis patch firmware baru setelah uji integrasi selesai tanpa memperbarui RTM dan menjalankan uji regresi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alur Git branching perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan ketertelusuran tetap akurat sepanjang umur proyek. Rujukan: [S9] Bagian 5.5; [S8] Klausul 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan matriks ketertelusuran tetap berada pada revisi awal meski desain sudah berubah tiga kali.</p>

  </details>

  <details>
  <summary><h3>E. Metrik cakupan verifikasi dan gerbang kesiapan rilis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur persentase kebutuhan dan baris DFMEA kritis yang telah terverifikasi lulus sebelum produk boleh diproduksi.</p>

  <h4>Poin bahasan</h4>
  <p>Persentase cakupan uji (test coverage), tingkat kelulusan (pass rate), dan daftar cacat terbuka kritis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Coverage = (Kebutuhan terverifikasi / Total kebutuhan) × 100%; Open Critical Defect = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cakupan uji keseluruhan dan khusus item keselamatan/AP High. 2. Tolak izin rilis jika masih ada cacat kritis terbuka atau item High tanpa bukti lulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Meskipun cakupan total mencapai 94%, bila 2 dari 6 item DFMEA High belum memiliki hasil uji lulus, proyek tetap berstatus ditahan (no-go) pada rapat kesiapan rilis.</p>
  <p><strong>Latihan:</strong> Hitung cakupan verifikasi apabila dari 45 kebutuhan sistem terdapat 38 lulus uji, 4 gagal ringan, dan 3 belum diuji, lalu beri rekomendasi keputusan rilis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keputusan komersial pemasaran produk.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kriteria objektif untuk menutup tahap perencanaan dan masuk ke eksekusi HIL. Rujukan: [S8] Klausul 9; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata persentase kelulusan tinggi untuk menyembunyikan satu kegagalan pada fungsi keselamatan utama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pengantar Pengujian Hardware-in-the-Loop (HIL)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan arsitektur HIL untuk menguji pengontrol fisik secara waktu nyata dengan model plant virtual (melengkapi MIL/SIL pada Buku 50).</p>

  <details>
  <summary><h3>A. Posisi HIL dibandingkan MIL dan SIL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan dan batasan antara simulasi murni model/perangkat lunak dan pengujian perangkat keras pengontrol nyata.</p>

  <h4>Poin bahasan</h4>
  <p>MIL (model), SIL (kode di PC), dan HIL (ECU/PLC fisik asli terhubung simulator plant real-time).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Real-time plant simulator; I/O interface; waktu langkah tetap (fixed time-step); rujukan MIL/SIL berada di Buku 50.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan logika algoritma dasar di MIL/SIL. 2. Pindahkan kode ke perangkat keras target (ECU/PLC). 3. Uji perilaku listrik, latensi I/O, dan respons kesalahan nyata menggunakan rig HIL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kesalahan pengkabelan tegangan pull-up dan overflow timer perangkat keras tidak akan tampak pada SIL di laptop, tetapi langsung tertangkap saat pengontrol fisik dijalankan di atas rig HIL.</p>
  <p><strong>Latihan:</strong> Sebutkan dua kelas cacat mekatronik yang dapat ditemukan oleh uji HIL tetapi biasanya luput saat simulasi SIL.</p>

  <h4>Batas Cakupan</h4>
  <p>MIL/SIL dibahas khusus di Buku 50; bab ini fokus pada konsep pengantar HIL.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perencanaan verifikasi Bab 6 ke fasilitas pengujian waktu nyata. Rujukan: [S5] Bab 10; [S10] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti seluruh pengujian di mesin fisik hanya dengan simulasi laptop tanpa menguji papan kontroler asli.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur rig HIL: simulator waktu nyata, I/O, dan beban listrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan empat blok utama penyusun meja uji HIL untuk sistem mekatronik industri.</p>

  <h4>Poin bahasan</h4>
  <p>Blok prosesor real-time, modul konversi sinyal (ADC/DAC/PWM), unit injeksi gangguan (FIU), dan beban tiruan/elektronik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Real-time target; Signal conditioning; Fault Insertion Unit (FIU); Load box.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan model plant pada prosesor real-time dengan OS deterministik. 2. Sesuaikan level tegangan rig agar cocok persis dengan pin pengontrol (misalnya 0–10 V, 24 V DC, atau pulsa encoder).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Rig HIL memodelkan inersia motor dan beban pegas, menghasilkan sinyal encoder kuadratur simulasi, sekaligus membaca pulsa PWM nyata dari pengontrol servo yang sedang diuji.</p>
  <p><strong>Latihan:</strong> Jelaskan peran beban tiruan (load box) ketika menguji papan penggerak aktuator solenoid atau motor pada meja HIL.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas harga atau perbandingan merek komersial rig HIL.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pemahaman perangkat keras sebelum membahas anggaran waktu real-time. Rujukan: [S5] Bab 10; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin tegangan 24 V pengontrol langsung ke papan akuisisi data 5 V tanpa pengkondisian sinyal.</p>

  </details>

  <details>
  <summary><h3>C. Anggaran waktu langkah (real-time step budget) pada HIL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan model plant virtual selesai dihitung di dalam satu siklus waktu tetap tanpa mengalami overrun.</p>

  <h4>Poin bahasan</h4>
  <p>Pembagian waktu satu langkah: baca input, hitung model plant, tulis output, dan overhead sistem operasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_s (step size); waktu eksekusi total T_tot = t_in + t_model + t_out + t_ovh; margin headroom = T_s − T_tot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur waktu komputasi terburuk (worst-case) setiap sub-blok. 2. Pastikan total waktu eksekusi berada di bawah 80% T_s agar tidak terjadi jitter atau overrun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada langkah simulasi T_s = 1.000 µs (1,0 ms), bila pembacaan input 85 µs, eksekusi model 420 µs, tulis output 90 µs, dan overhead 65 µs, maka total = 660 µs (66,0%), menyisakan margin aman 340 µs.</p>
  <p><strong>Latihan:</strong> Hitung persentase pemanfaatan waktu HIL apabila kompleksitas model plant dinaikkan sehingga t_model menjadi 760 µs pada langkah tetap 1.000 µs, lalu nilai apakah masih aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kode FPGA nanodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan dinamika simulasi waktu nyata terhadap pengontrol fisik. Rujukan: [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sistem operasi desktop biasa yang tidak deterministik untuk menjalankan simulasi plant 1 ms.</p>

  </details>

  <details>
  <summary><h3>D. Kesesuaian model plant (fidelity) terhadap tujuan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tingkat kerumitan model fisika yang cukup akurat untuk memicu respon pengontrol tanpa membuat waktu hitung berlebihan.</p>

  <h4>Poin bahasan</h4>
  <p>Trade-off antara model linier cepat versus model nonlinear dengan gesekan, jeda waktu, dan saturasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model fidelity; dynamic bandwidth; lumped-parameter model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan model parameter tergumpal (lumped-parameter). 2. Tambahkan efek nonlinear utama yang relevan dengan DFMEA (seperti dead-zone katup dan backlash roda gigi). 3. Validasi kurva model terhadap data ukur fisik awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Untuk menguji deteksi stall motor, model listrik-mekanik orde dua sederhana sudah memadai; penambahan model medan magnet elemen hingga justru menghambat eksekusi real-time.</p>
  <p><strong>Latihan:</strong> Mengapa pemodelan fenomena fisik yang jauh lebih cepat dari laju kontrol pengontrol sering kali tidak diperlukan pada rig HIL?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan persamaan diferensial parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan akurasi simulasi dan kecepatan eksekusi. Rujukan: [S5] Bab 3; [S10] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan dead-zone dan jeda aktuator dalam model sehingga stabilitas pengontrol terlihat lebih bagus dari kenyataan.</p>

  </details>

  <details>
  <summary><h3>E. Manfaat ekonomi dan keselamatan uji HIL sebelum prototipe fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan investasi meja HIL memberikan pengembalian tertinggi pada proyek mekatronik.</p>

  <h4>Poin bahasan</h4>
  <p>Pengujian skenario berbahaya tanpa merusak mesin asli, eksekusi uji malam otomatis, dan paralelisasi pengembangan SW-HW.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hazard-free fault testing; regression automation; lead-time reduction.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi skenario uji yang mahal atau berbahaya di mesin nyata (kecepatan berlebih, suhu berlebih, hubung singkat). 2. Pindahkan skenario tersebut ke daftar uji otomatis rig HIL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menguji 40 kondisi sensor putus dan korsleting secara berulang pada mesin asli berisiko merusak driver jutaan rupiah; di rig HIL seluruh 40 uji berjalan otomatis dalam 15 menit tanpa risiko fisik.</p>
  <p><strong>Latihan:</strong> Sebutkan satu alasan teknis mengapa proyek mesin kecil satu-kali-buat mungkin cukup menggunakan uji meja sederhana dibanding membangun rig HIL penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan ROI keuangan rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar arsitektur HIL menuju teknik injeksi gangguan di Bab 8. Rujukan: [S5] Bab 10; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan rig HIL yang lulus otomatis meniadakan kebutuhan uji fisik akhir pada unit produksi sesungguhnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Injeksi Gangguan dan Uji Sinyal Antarmuka pada HIL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menyuntikkan gangguan terkendali ke kabel dan bus pengontrol untuk membuktikan mekanisme perlindungan berfungsi tepat.</p>

  <details>
  <summary><h3>A. Jenis injeksi gangguan elektrik dengan Fault Insertion Unit (FIU)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mensimulasikan cacat kabel dunia nyata seperti putus, hubung singkat ke daya, atau hubung singkat ke ground secara aman.</p>

  <h4>Poin bahasan</h4>
  <p>Open circuit (OC), short to ground (STG), short to battery/24V (STB), dan pin-to-pin short.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FIU (Fault Insertion Unit); relai matriks switching; durasi gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang matriks kasus gangguan dari baris DFMEA kabel/sensor. 2. Terapkan gangguan sesaat (transient 50–200 ms) dan permanen (lebih dari 2 s). 3. Rekam reaksi logika dan waktu transisi ke safe state.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Suntikan STG selama 150 ms pada jalur sinyal potensiometer umpan balik memverifikasi bahwa pengontrol mendeteksi tegangan di bawah 0,2 V dan langsung menghentikan aktuator tanpa melonjak penuh.</p>
  <p><strong>Latihan:</strong> Uraikan perbedaan hasil diagnostik yang diharapkan antara injeksi putus kabel (OC) dan hubung singkat ke 24 V (STB) pada input sensor arus 4–20 mA.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain sirkuit proteksi internal papan FIU.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan skenario pengujian dari DFMEA antarmuka Bab 3 dan 6. Rujukan: [S2] Klausul 7; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyuntikkan gangguan permanen sehingga cacat gangguan sesaat (intermittent) luput dari pengujian.</p>

  </details>

  <details>
  <summary><h3>B. Simulasi gangguan sensor: drift, offset, freeze, dan derau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketahanan algoritma diagnosis perangkat lunak terhadap sensor yang masih terhubung namun memberikan angka keliru.</p>

  <h4>Poin bahasan</h4>
  <p>Bias tetap, drift lambat, nilai beku (stuck value), dan lonjakan derau impulsif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor fault injection; drift rate; stuck-at diagnostic; filter batas laju.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sisipkan blok modifikasi sinyal antara model plant dan keluaran analog rig HIL. 2. Naikkan offset bertahap hingga melampaui batas wajar sistem. 3. Catat ambang deteksi dan pesan alarm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Nilai sensor suhu dibekukan pada angka 45 °C saat pemanas dinyalakan 100%; pengujian memastikan fungsi plausibility mendeteksi ketiadaan kenaikan suhu dalam 30 s dan memutus pemanas.</p>
  <p><strong>Latihan:</strong> Berikan contoh satu mode gagal sensor yang tetap berada di dalam rentang normal (misalnya 4–20 mA) namun membahayakan bila tidak ada pengecekan tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma filter Kalman lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menangani mode gagal senyap (latent fault) yang dipetakan pada Bab 3.E. Rujukan: [S5] Bab 10; [S4] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai deteksi kabel putus biasa dan menganggap seluruh kesalahan nilai sensor sudah tertangani.</p>

  </details>

  <details>
  <summary><h3>C. Uji ketahanan komunikasi: packet loss, delay, dan data korup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi perilaku sistem saat jaringan industri atau bus internal mengalami gangguan sementara atau putus total.</p>

  <h4>Poin bahasan</h4>
  <p>Keterlambatan paket (jitter/latency), kehilangan frame beruntun, dan nilai checksum/CRC rusak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Timeout watchdog; message counter; CRC error; safe fallback.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Putuskan pesan heartbeat dari pengirim secara berkala. 2. Perkenalkan penundaan bertahap (misalnya 20 ms, 100 ms, 500 ms). 3. Pastikan penerima masuk kondisi aman tepat pada batas timeout spesifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pengontrol aktuator harus mematikan gerakan apabila tidak menerima perintah valid selama lebih dari 150 ms; uji HIL memutus bus tepat pada 200 ms dan memverifikasi penghentian dalam 220 ms total.</p>
  <p><strong>Latihan:</strong> Mengapa penting menguji respons sistem saat pesan komunikasi 'datang terlambat' dan bukan hanya saat kabel jaringan dicabut total?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spesifikasi protokol tingkat bit Ethernet atau CAN.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan ketahanan antarmuka logis lintas perangkat. Rujukan: [S5] Bab 10; [S8] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyertakan penghitung urutan pesan (rolling counter) sehingga paket lama yang berulang disangka perintah segar.</p>

  </details>

  <details>
  <summary><h3>D. Uji transien catu daya: brownout, dip, dan reboot mendadak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati perilaku aktuator dan memori non-volatil ketika tegangan suplai turun sesaat atau mati-hidup berulang.</p>

  <h4>Poin bahasan</h4>
  <p>Penurunan tegangan lambat (ramp down), dip singkat 20 ms, dan siklus power-cycle berulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Brownout reset (BOR); power-on reset; parameter retentive; corruption check.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan catu daya terprogram untuk menurunkan tegangan 24 V menjadi 15 V selama 100 ms. 2. Pastikan aktuator tidak bergerak liar sesaat sebelum CPU reset atau saat hidup kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat tegangan turun perlahan ke 14 V, papan kontroler kehilangan daya lebih cepat dari relai daya; uji brownout mengungkap perlunya supervisor tegangan eksternal agar output tetap terkunci mati.</p>
  <p><strong>Latihan:</strong> Sebutkan dua risiko pada data memori kalibrasi apabila listrik padam tepat saat perangkat lunak sedang menulis ulang nilai parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji lonjakan petir EMC IEC 61000-4-5.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi keandalan kondisi transisi daya pada pengontrol fisik. Rujukan: [S4] Bab 9; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji pengontrol hanya pada tegangan catu ideal stabil 24,0 V dari meja laboratorium.</p>

  </details>

  <details>
  <summary><h3>E. Otomasi skenario uji regresi pada rig HIL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan puluhan hingga ratusan kasus uji injeksi gangguan secara berulang dan terstandar tanpa campur tangan manual.</p>

  <h4>Poin bahasan</h4>
  <p>Skrip otomatis pembangkit sinyal, pencatatan log otomatis, dan perbandingan terhadap nilai acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Test script; automated pass/fail verdict; timestamped log; overnight regression.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah kasus uji manual yang sudah stabil menjadi skrip berurutan. 2. Sertakan langkah reset kondisi awal yang bersih antar-uji. 3. Simpan laporan ringkas otomatis beserta grafik bukti tiap kegagalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Setiap kali ada rilis firmware baru, 60 kasus uji gangguan FIU dan bus komunikasi dijalankan semalaman penuh di rig HIL sehingga laporan regresi lengkap siap dibaca insinyur pada pagi hari.</p>
  <p><strong>Latihan:</strong> Tuliskan tiga keuntungan utama mengotomatisasi skenario uji HIL dibanding meminta teknisi mencabut-pasang kabel manual dengan tangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks alat skrip vendor tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian gangguan menuju bukti terdokumentasi di Bab 11. Rujukan: [S8] Klausul 7; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengembalikan sistem ke kondisi bersih di akhir skrip uji sehingga error uji nomor 5 mengotori hasil uji nomor 6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Environmental Stress Screening (ESS) — Penyaringan Cacat Dini</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara memakai siklus suhu dan getaran acak untuk memaksa cacat tersembunyi manufaktur muncul sebelum produk dikirim ke pelanggan.</p>

  <details>
  <summary><h3>A. Tujuan ESS versus uji umur dipercepat (ALT) dan kualifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan skrining produksi yang tidak merusak umur pakai dari pengujian kualifikasi desain yang merusak sampel.</p>

  <h4>Poin bahasan</h4>
  <p>ESS menyaring cacat dini (solder dingin, sambungan longgar) pada 100% atau sampel produksi tanpa menghabiskan umur produk normal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ESS (Environmental Stress Screening); ALT (Accelerated Life Test); HALT (Highly Accelerated Life Test).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan HALT saat fase desain untuk menemukan batas destruktif. 2. Terapkan ESS pada tingkat aman jauh di bawah batas rusak untuk menyaring cacat produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Siklus suhu ESS −20 °C hingga +85 °C pada papan elektronik dirancang memicu retak mikro solder yang buruk dalam beberapa jam, sementara unit yang dirakit baik hanya kehilangan kurang dari 1% umur desainnya.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko yang muncul apabila suhu dan getaran ESS disetel terlalu dekat dengan batas kerusakan destruktif produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis regresi Weibull lengkap pada uji ALT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan strategi batang bak mandi (bathtub curve) dari Bab 1.E ke aplikasi ruang uji nyata. Rujukan: [S4] Bab 14; [S6] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ESS mampu memperbaiki cacat desain mendasar padahal ESS hanya menyingkirkan cacat pembuatan/perakitan.</p>

  </details>

  <details>
  <summary><h3>B. Thermal cycling ESS menurut prinsip IEC 60068-2-14</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang profil suhu naik-turun, laju perubahan suhu, dan waktu tahan (dwell) agar stres termal efektif mengenai sambungan dalam.</p>

  <h4>Poin bahasan</h4>
  <p>Suhu ekstrem atas/bawah, laju ramp (°C/menit), dwell time hingga suhu inti stabil, dan jumlah siklus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_min, T_max, ΔT, ramp rate (lazimnya 5–15 °C/menit untuk ESS cepat), dwell time.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang termokopel di titik paling tebal bagian dalam unit (bukan hanya udara ruang uji). 2. Tunggu suhu inti mencapai kondisi stabil sebelum membalik ramp. 3. Uji fungsi saat berada di suhu ekstrem atas dan bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pengujian 10 siklus dari −20 °C ke +85 °C (ΔT = 105 °C) dengan dwell 30 menit berhasil memunculkan kegagalan sambungan solder pada 2 dari 50 modul pra-produksi sebelum dikirim ke pelanggan.</p>
  <p><strong>Latihan:</strong> Mengapa memasang termokopel hanya pada sensor udara ruang uji (chamber) dapat menyebabkan stres termal aktual di dalam papan elektronik jauh lebih kecil dari target?</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu konsep umum IEC 60068-2-14 tanpa mengutip tabel penuh berhak cipta.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan stres lingkungan termal terukur pada unit integrasi. Rujukan: [S6] Klausul 5; [S4] Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji unit hanya pada keadaan mati lalu baru menyalakannya kembali setelah kembali ke suhu ruang normal.</p>

  </details>

  <details>
  <summary><h3>C. Getaran acak pita lebar (random vibration) menurut prinsip IEC 60068-2-64</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring baut kendor, kawat tergores, dan konektor tidak terkunci rapat menggunakan eksitasi serempak banyak frekuensi.</p>

  <h4>Poin bahasan</h4>
  <p>Spektrum kepadatan daya percepatan (PSD), nilai efektif G_rms, dan keunggulan getaran acak dibanding sinus tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PSD (g^2/Hz); G_rms; rentang frekuensi (misalnya 20–2.000 Hz); durasi per sumbu X, Y, Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang unit pada meja getar (shaker) dengan jig kaku agar resonansi tidak berasal dari jig. 2. Berikan profil getaran acak dalam rentang G_rms aman sesuai spesifikasi. 3. Pantau sinyal listrik kontinu selama getaran berlangsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Eksitasi acak 4–6 G_rms selama 10 menit per sumbu secara serempak menggetarkan papan PCB, braket sensor, dan konektor kabel sehingga pin intermiten langsung terdeteksi.</p>
  <p><strong>Latihan:</strong> Jelaskan keunggulan getaran acak pita lebar (broadband random) dibanding getaran sinus satu frekuensi tetap untuk menyaring cacat perakitan mekatronik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan integral spektrum PSD secara manual.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi skrining termal dengan stres mekanik dinamis. Rujukan: [S7] Klausul 6; [S4] Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jig pengikat lunak atau baut longgar sehingga getaran yang dirasakan unit justru teredam atau terdistorsi.</p>

  </details>

  <details>
  <summary><h3>D. Model percepatan termal Arrhenius dan Coffin-Manson (pengantar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan berapa lama operasi lapangan yang setara dengan pengujian suhu dipercepat di laboratorium.</p>

  <h4>Poin bahasan</h4>
  <p>Arrhenius untuk mekanisme kimia/elektronik suhu konstan; Coffin-Manson untuk kelelahan siklus suhu sambungan solder.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AF_Arr = exp[(E_a/k_B)·(1/T_use − 1/T_test)] (Kelvin); AF_CM = (ΔT_test / ΔT_use)^m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi seluruh suhu Arrhenius ke satuan Kelvin (T_C + 273,15). 2. Gunakan energi aktivasi E_a sesuai mekanisme gagal (misalnya 0,7 eV untuk semikonduktor). 3. Hitung waktu setara t_eq = t_uji × AF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada E_a = 0,7 eV, k_B = 8,617×10^-5 eV/K, T_use = 40 °C (313,15 K), dan T_test = 85 °C (358,15 K), faktor percepatan Arrhenius AF = 26,03, sehingga uji 168 jam setara dengan 4.373,1 jam (182,2 hari) operasi di 40 °C. Pada Coffin-Manson (m = 2,0, ΔT_test = 105 °C, ΔT_use = 35 °C), AF_CM = 9,0.</p>
  <p><strong>Latihan:</strong> Hitung faktor percepatan Coffin-Manson apabila rentang uji diturunkan dari ΔT = 105 °C menjadi ΔT = 70 °C sementara pemakaian tetap ΔT = 35 °C (eksponen m = 2,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa estimasi orde besar awal; validasi mekanisme gagal tetap wajib dilakukan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan dasar kuantitatif untuk merencanakan durasi uji keandalan. Rujukan: [S4] Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka suhu derajat Celsius langsung ke rumus Arrhenius tanpa mengubahnya ke Kelvin.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan fungsi aktif (powered ESS) dan penyaringan kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan siklus kerja dan pembacaan data langsung saat unit berada di dalam ruang uji untuk menangkap gangguan sesaat.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan pemantauan waktu nyata selama stres dibanding pemeriksaan diam sebelum dan sesudah uji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>In-situ monitoring; data logger; fault capture; failure analysis triage.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan unit ke sumber daya dan pembaca log di luar ruang uji melalui lubang port kabel terisolasi. 2. Catat setiap anomali sesaat beserta stempel waktu dan suhu ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sebuah relai hanya gagal menutup selama 80 ms tepat saat suhu ruang mencapai −18 °C; tanpa pemantauan aktif in-situ, unit tersebut akan tampak lulus sempurna saat diuji ulang di meja suhu 25 °C.</p>
  <p><strong>Latihan:</strong> Mengapa banyak cacat 'tidak ditemukan kerusakan' (no-fault-found) di pabrik sebenarnya berasal dari kegagalan yang hanya muncul saat suhu ekstrem atau getaran aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas inspeksi sinar-X laboratorium kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan ESS menuju penataan dokumentasi uji di Bab 11. Rujukan: [S4] Bab 14; [S6] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas daya unit selama getaran berlangsung sehingga gangguan kontak intermiten tidak pernah terekam.</p>

  </details>

  <details>
  <summary><h3>F. Evaluasi hasil skrining ESS dan kalibrasi ulang tingkat stres</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai efektivitas tingkat stres ESS menggunakan laju temuan cacat awal dan menyesuaikan profil siklus bila tidak ada cacat yang terdeteksi atau terlalu banyak kerusakan sekunder.</p>

  <h4>Poin bahasan</h4>
  <p>Pengukuran screening strength (SS), analisis Pareto penyebab cacat ESS, serta kriteria aman menurunkan atau menaikkan durasi siklus pada produksi matang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Yield ESS = (Unit Lulus / Total Unit Diuji) × 100%; cacat laten versus cacat akibat uji berlebih (overstress defect).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh unit gagal pada batch pilot beserta mode gagal fisiknya. 2. Hitung rasio cacat perakitan terhadap cacat desain. 3. Jika tingkat cacat mendekati nol selama beberapa batch berturut-turut dan kualitas pemasok stabil, evaluasi peralihan ke uji sampling berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dari 40 unit pilot yang menjalani ESS, 38 unit lulus tanpa cacat (yield = 95,0%) dan 2 unit gagal akibat sambungan solder dingin yang langsung diperbaiki melalui audit proses reflow.</p>
  <p><strong>Latihan:</strong> Hitung yield ESS apabila dari 60 unit produksi ditemukan 3 unit cacat perakitan konektor dan 1 unit gagal akibat kesalahan profil suhu berlebih di ruang uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup evaluasi tingkat sel dan batch awal; tidak membahas kontrol proses statistik (SPC) lini SMT penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data empiris pelaksanaan ESS Bab 9 dengan disiplin pelaporan cacat dan perbaikan proses di Bab 11. Rujukan: [S4] Bab 14; [S6] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan durasi uji ESS yang sangat mahal secara permanen tanpa pernah mengevaluasi apakah cacat produksi sudah tereliminasi melalui perbaikan proses di hulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengujian Integrasi Fisik Sistem Mekatronik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan subsistem mekanik, elektrik, dan perangkat lunak menjadi unit prototipe utuh lalu memvalidasi interaksi beban, suhu, dan EMI nyata.</p>

  <details>
  <summary><h3>A. Urutan integrasi bertahap (smoke test hingga beban penuh)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kerusakan berantai mahal dengan memverifikasi daya, sinyal, gerak lambat, dan beban penuh secara berurutan.</p>

  <h4>Poin bahasan</h4>
  <p>Lima tahap: inspeksi visual & tahanan isolasi, smoke test daya rendah, uji sinyal I/O, gerak tanpa beban kecepatan rendah, uji beban penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Power-on smoke test; current limit; dry run; full-load endurance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tidak ada hubung singkat dengan ohmmeter sebelum listrik dinyalakan. 2. Batasi arus catu daya laboratorium saat penyalaan perdana. 3. Naikkan kecepatan dan beban bertahap (25% → 50% → 100%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pembatasan arus 1 A pada penyalaan perdana menyelamatkan papan driver senilai jutaan rupiah ketika ditemukan satu konektor kabel daya terpasang terbalik.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga pemeriksaan wajib sebelum Anda pertama kali menghubungkan daya listrik 3-fasa atau 24 V DC ke prototipe mekatronik baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur keselamatan tegangan tinggi di atas 1.000 V.</p>

  <h4>Keterkaitan</h4>
  <p>Mentransisikan hasil uji HIL Bab 7–8 ke mesin fisik sesungguhnya. Rujukan: [S5] Bab 10; [S9] Bagian 4.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menekan tombol Start kecepatan 100% pada penyalaan pertama setelah perakitan mekanik selesai.</p>

  </details>

  <details>
  <summary><h3>B. Uji kesetimbangan termal beban puncak (thermal soak test)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan suhu motor, driver, bantalan, dan papan kontroler mencapai kondisi tunak aman pada siklus kerja terberat.</p>

  <h4>Poin bahasan</h4>
  <p>Pengukuran suhu kontinu hingga kenaikan suhu kurang dari 1 °C per 30 menit (kondisi tunak).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Thermal equilibrium; ambient max; hotspot measurement (kamera termal / termokopel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan siklus kerja terberat secara berulang tanpa jeda istirahat tambahan. 2. Catat suhu semua titik panas utama tiap 15 menit hingga kurva mendatar. 3. Evaluasi selisih terhadap batas spesifikasi pabrikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mesin lulus uji 20 menit namun mengalami trip over-temperature setelah berjalan kontinu 2,5 jam ketika suhu internal kabinet akhirnya stabil di angka 62 °C.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa uji lari 10 siklus saja tidak dapat dipakai untuk menyatakan sistem bebas masalah panas berlebih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain penukar panas berpendingin cairan.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi asumsi derating termal dari Bab 5.B di kondisi nyata. Rujukan: [S4] Bab 9; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka pintu kabinet listrik dengan kipas ruang selama uji sehingga hasil suhu tidak mewakili pemakaian asli.</p>

  </details>

  <details>
  <summary><h3>C. Uji kompatibilitas gangguan elektromagnetik dasar (EMI troubleshooting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi gangguan saling silang antara switching daya inverter/PWM dan jalur sinyal sensor bertegangan rendah.</p>

  <h4>Poin bahasan</h4>
  <p>Pengkabelan twisted-pair berpelindung (shielded), grounding satu titik, jarak pemisahan jalur daya dan sinyal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EMI/EMC pra-kepatuhan; grounding loop; ferrite core; separation distance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati perubahan noise pembacaan sensor ketika motor/inverter mulai dinyalakan. 2. Pisahkan rute kabel sinyal minimal 100 mm dari kabel daya motor. 3. Hubungkan pelindung kabel (shield) sesuai praktik pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Memindahkan kabel encoder sejauh 150 mm dari kabel keluaran PWM inverter menghilangkan lompatan angka posisi palsu yang sebelumnya terjadi hanya saat akselerasi puncak.</p>
  <p><strong>Latihan:</strong> Mengapa banyak masalah 'bug aneh perangkat lunak' pada prototipe baru sebenarnya merupakan gangguan derau EMI dari switching kontaktor atau inverter?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji kepatuhan ruang anekoik bersertifikat CE/FCC.</p>

  <h4>Keterkaitan</h4>
  <p>Menangani interaksi elektromagnetik lintas-domain pada unit fisik. Rujukan: [S4] Bab 9; [S5] Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel daya inverter dan kabel sensor analog dalam satu ikatan kabel rapi demi alasan kerapian visual.</p>

  </details>

  <details>
  <summary><h3>D. Uji daya tahan (endurance / run-in test) dan stabilitas jangka panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan prototipe selama ratusan hingga ribuan siklus untuk melihat gejala keausan dini, kelonggaran baut, dan drift sensor.</p>

  <h4>Poin bahasan</h4>
  <p>Pencatatan tren arus motor, waktu siklus, suhu, dan tanda cat garis pada baut utama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Run-in test; witness mark; drift trend; MTBF demonstration.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri garis spidol pengaman (witness mark) di seluruh baut struktural utama. 2. Jalankan operasi terus-menerus selama target durasi (misalnya 24–72 jam). 3. Periksa tren data sebelum dan sesudah uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Setelah 5.000 siklus uji daya tahan, tanda cat garis menunjukkan dua baut braket sensor bergeser 5° akibat getaran sehingga tim langsung menambahkan perekat ulir kekuatan sedang.</p>
  <p><strong>Latihan:</strong> Sebutkan dua parameter sederhana yang dapat dicatat setiap jam selama uji endurance untuk mendeteksi keausan dini mekanik sebelum terjadi patah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perencanaan ukuran sampel uji keandalan statistik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji perilaku stabilitas mekanik-elektrik seiring waktu. Rujukan: [S4] Bab 14; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan uji endurance hanya karena tidak ada kerusakan patah sambil mengabaikan kenaikan arus motor sebesar 20%.</p>

  </details>

  <details>
  <summary><h3>E. Validasi batas keselamatan antarmuka dan pemulihan gangguan fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan langsung di mesin nyata bahwa seluruh rantai E-Stop, sakelar pintu, dan batas gerak bekerja sesuai rancangan.</p>

  <h4>Poin bahasan</h4>
  <p>Uji tekan E-Stop di kecepatan puncak, buka pintu saat siklus aktif, serta pemulihan aman pasca-alarm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Stop time measurement; safe recovery; interlocking test; LOTO verification.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak dan waktu henti aktual saat E-Stop ditekan pada kecepatan dan beban maksimum. 2. Pastikan mesin tidak melakukan gerakan menyentak tak terkendali ketika tombol dilepas atau di-reset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Uji fisik menunjukkan katup buang udara gagal melepas tekanan dalam waktu kurang dari 0,5 s karena selang pembuangan terlalu kecil; perbaikan diameter selang langsung memangkas waktu henti menjadi 0,25 s.</p>
  <p><strong>Latihan:</strong> Tuliskan satu skenario pemulihan pasca-E-Stop yang wajib diuji untuk memastikan mesin tidak langsung bergerak sendiri saat daya dihidupkan kembali.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis SIL/PL detail tidak dibahas di sini (rujuk Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi desain fail-safe Bab 5.A di kondisi fisik sebenarnya. Rujukan: [S2] Klausul 7; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji tombol E-Stop saat mesin berada pada kecepatan rendah atau tanpa beban kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Dokumentasi Uji dan Manajemen Cacat (Defect Tracking)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun standar penulisan rencana uji, prosedur langkah demi langkah, laporan hasil bukti, dan pelacakan perbaikan cacat menurut prinsip ISO/IEC/IEEE 29119-3.</p>

  <details>
  <summary><h3>A. Struktur rencana uji (Test Plan) lintas-domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ruang lingkup, fasilitas, peran penguji, jadwal, dan kriteria penghentian/lanjut pengujian sejak awal.</p>

  <h4>Poin bahasan</h4>
  <p>Cakupan uji, item di luar cakupan, peralatan terkalibrasi, kondisi lingkungan uji, dan penanggung jawab.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Master Test Plan; entry criteria; exit criteria; suspension criteria.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan syarat masuk (desain beku, perangkat terkalibrasi). 2. Rinci jadwal penggunaan rig HIL dan ruang uji suhu. 3. Tentukan syarat keluar yang tegas sebelum pengujian dinyatakan tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Test Plan memisahkan pengujian fungsional di bengkel, uji injeksi gangguan di rig HIL, dan uji ESS di ruang suhu sehingga pemesanan laboratorium berjalan tanpa bentrok jadwal.</p>
  <p><strong>Latihan:</strong> Sebutkan dua syarat masuk (entry criteria) yang wajib dipenuhi sebelum prototipe boleh memasuki ruang uji thermal cycling ESS.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengadaptasi prinsip ISO/IEC/IEEE 29119-3 untuk sistem mekatronik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh aktivitas uji dari Bab 7–10 ke satu dokumen induk. Rujukan: [S8] Klausul 6; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai pengujian di ruang uji mahal tanpa daftar kriteria lulus/gagal yang sudah disepakati bersama.</p>

  </details>

  <details>
  <summary><h3>B. Menulis prosedur kasus uji yang dapat diulang (reproducible)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan instruksi uji rinci sehingga dua teknisi berbeda akan mendapatkan hasil ukur yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Kondisi awal, daftar alat ukur, langkah aksi bernomor, nilai terukur, dan hasil diharapkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Test Case ID; precondition; steps; expected result; actual result; status (Pass/Fail/Blocked).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis setiap langkah dengan kalimat perintah tunggal. 2. Cantumkan nomor seri alat ukur dan tanggal jatuh tempo kalibrasinya. 3. Sediakan kolom tanda tangan penguji dan saksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Langkah 'atur tegangan 21,6 V pada catu daya terkunci, jalankan 5 siklus penuh, lalu catat nilai tegangan minimum pada osiloskop kanal 1' memastikan pengujian selalu dapat diulang saat audit.</p>
  <p><strong>Latihan:</strong> Perbaiki instruksi kabur berikut menjadi langkah prosedur uji yang dapat diulang: 'coba gangguan kabel sensor dan pastikan sistem aman'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemrograman alat uji otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghilangkan bias interpretasi selama pelaksanaan pengujian lapangan. Rujukan: [S8] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan langkah uji yang terlalu singkat sehingga bergantung pada ingatan satu insinyur senior saja.</p>

  </details>

  <details>
  <summary><h3>C. Pelaporan cacat (defect report) dan klasifikasi keparahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan temuan gagal dengan bukti lengkap agar tim desain dapat langsung mereproduksi akar masalahnya.</p>

  <h4>Poin bahasan</h4>
  <p>Judul ringkas, konfigurasi HW/SW, langkah reproduksi, log/foto bukti, serta tingkat keparahan (Critical/Major/Minor).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Defect Severity; Defect Priority; steps to reproduce; environment snapshot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil foto, tangkapan layar osiloskop, atau log data saat gagal terjadi. 2. Catat persis versi firmware dan nomor seri unit. 3. Jangan menggabungkan dua gejala berbeda ke dalam satu laporan cacat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Laporan yang menyertakan versi firmware v1.4.2, grafik tegangan 20,1 V saat gagal, dan suhu ruang 52 °C memungkinkan tim memperbaiki akar masalah dalam 1 jam dibanding seminggu menebak-nebak.</p>
  <p><strong>Latihan:</strong> Bedakan antara tingkat keparahan (Severity) dan prioritas perbaikan (Priority) dengan memberikan satu contoh kasus mekatronik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas administrasi alat pelacak tiket Jira atau sejenisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil gagal pengujian ke perbaikan desain dan pembaruan DFMEA. Rujukan: [S8] Klausul 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis laporan cacat hanya dengan kalimat 'kadang-kadang error saat dites tadi pagi' tanpa bukti versi atau log.</p>

  </details>

  <details>
  <summary><h3>D. Analisis akar masalah terstruktur (5-Why dan diagram tulang ikan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah perbaikan tambal sulam dengan menelusuri penyebab teknis maupun sistemik di balik kegagalan integrasi.</p>

  <h4>Poin bahasan</h4>
  <p>Diagram Ishikawa (Man, Machine, Method, Material, Measurement, Environment) dan tanya mengapa 5 kali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Root Cause Analysis (RCA); 5-Why; containment action vs corrective action.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan tindakan penahanan sementara agar cacat tidak lolos ke pelanggan. 2. Telusuri rantai sebab sampai akar teknis yang dapat dikontrol. 3. Pastikan tindakan korektif mencegah kekambuhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Akar masalah 'sekring putus' ternyata bukan sekring terlalu kecil, melainkan gesekan bantalan naik akibat pelumasan kurang pada suhu dingin yang menaikkan arus start motor.</p>
  <p><strong>Latihan:</strong> Terapkan rantai 5-Why singkat pada kejadian: 'sinyal sensor pembacaan posisi berhenti berubah saat mesin beroperasi di ruang uji panas'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kegagalan laboratorium destruktif SEM/EDS.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan umpan balik pengujian memperkuat baris penyebab di DFMEA. Rujukan: [S4] Bab 13; [S1] Bagian 2.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti komponen rusak dengan barang baru lalu menutup laporan tanpa menyelidiki mengapa ia rusak.</p>

  </details>

  <details>
  <summary><h3>E. Laporan ringkasan uji (Test Summary Report) dan arsip bukti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum status kesiapan rilis produk secara ringkas bagi manajemen dan tim jaminan mutu.</p>

  <h4>Poin bahasan</h4>
  <p>Statistik jumlah uji, persentase lulus, daftar cacat tersisa dengan alasan risiko, dan rekomendasi Go/No-Go.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Test Summary Report; residual risk; deviation/waiver; record retention.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekap semua hasil uji dari HIL, ESS, dan integrasi fisik. 2. Tandai setiap cacat minor yang ditunda beserta batas waktu perbaikannya. 3. Arsipkan data mentah log agar siap ditinjau ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Test Summary Report satu halaman menyajikan grafik cakupan RTM 100%, nol cacat kritis terbuka, dan rekomendasi rilis produksi terbatas disertai pemantauan 50 unit pertama.</p>
  <p><strong>Latihan:</strong> Daftar empat elemen informasi paling penting yang harus selalu muncul di halaman pertama sebuah Test Summary Report.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit regulasi hukum arsip jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus dokumentasi pengujian integrasi. Rujukan: [S8] Klausul 9; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan ratusan halaman log mentah tanpa ringkasan keputusan eksekutif yang jelas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi Kasus Terpadu — Modul Aktuator Pintu Cerdas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep mulai dari pemetaan antarmuka, tabel DFMEA ringkas, pengujian HIL, hingga skrining ESS pada satu modul aktuator pintu industri.</p>

  <details>
  <summary><h3>A. Arsitektur dan boundary diagram modul aktuator pintu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang lingkup fungsional satu modul aktuator pintu otomatis bertenaga 24 V DC dengan pengontrol servo dan sensor anti-jepit.</p>

  <h4>Poin bahasan</h4>
  <p>Subsistem motor BLDC, transmisi sabuk, papan driver/MCU, sensor posisi Hall, sakelar batas, dan antarmuka E-Stop.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan utama: langkah 800 mm, waktu buka/tutup 1,5 s, gaya jepit maksimum di bawah 150 N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan semua aliran daya 24 V, sinyal Hall, dan gaya mekanik pada boundary diagram. 2. Identifikasi batas tanggung jawab antara modul pintu dan kontroler lini utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Lima hubungan eksternal utama mencakup daya 24 V DC, sinyal perintah buka/tutup, rantai E-Stop perangkat keras, beban gaya pintu 18 kg, serta suhu ruang pabrik 10–45 °C.</p>
  <p><strong>Latihan:</strong> Tambahkan satu antarmuka derau lingkungan yang relevan bila pintu tersebut dipasang pada ruang pencucian bertekanan tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus rekayasa hipotetis realistis berbasis standar industri.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 1–2 pada satu produk nyata yang lengkap. Rujukan: [S1] Bagian 2.2; [S10] Bagian 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan efek inersia daun pintu terhadap lonjakan arus pengereman driver.</p>

  </details>

  <details>
  <summary><h3>B. Contoh pengisian baris DFMEA lintas-domain dan skor AP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperagakan pengisian empat baris kritis yang melibatkan interaksi mekanik, elektrik, dan perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <p>Mode gagal: pin konektor Hall kendor, arus anti-jepit terlambat terbaca, kabel daya putus, dan sensor macet.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format kolom: Fungsi, Mode Gagal, Efek Sistem, S, Penyebab, O, Kontrol, D, RPN, dan AP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi dampak terhadap pengguna terlebih dahulu untuk menetapkan S. 2. Pastikan penyebab mencakup interaksi antar-domain. 3. Prioritaskan baris dengan skor AP High (H).</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Baris 'gaya anti-jepit tidak membatasi arus saat ada hambatan' dinilai S = 9 (keselamatan), O = 4, D = 5 (RPN = 180, AP = High) karena efeknya berisiko menjepit tangan operator.</p>
  <p><strong>Latihan:</strong> Susun satu baris DFMEA lengkap (Fungsi, Mode Gagal, Efek, Penyebab, S/O/D, RPN) untuk kegagalan 'sabuk penggerak selip akibat terkena oli'.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan baris contoh utama; tidak memaparkan ratusan baris produk lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metodologi Bab 3–4 secara utuh. Rujukan: [S1] Bagian 2.5; [S2] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis penyebab terlalu umum seperti 'kesalahan manusia' atau 'komponen rusak'.</p>

  </details>

  <details>
  <summary><h3>C. Desain rencana uji HIL dan anggaran waktu real-time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan baris risiko tinggi DFMEA menjadi kasus uji otomatis pada rig HIL dengan waktu langkah 1,0 ms.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar uji injeksi FIU: sensor Hall putus, stall mekanik tiba-tiba, brownout 15 V, dan timeout komunikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_s = 1.000 µs; pemanfaatan CPU target di bawah 80%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan setiap baris AP High menjadi minimal satu skrip uji HIL. 2. Verifikasi margin waktu hitung model beban pintu tidak melewati 800 µs.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada rig HIL dengan T_tot = 660 µs (66,0%), injeksi hambatan pintu memicu lonjakan arus di atas ambang dan membuktikan firmware membalik arah gerak dalam 38 ms.</p>
  <p><strong>Latihan:</strong> Sebutkan dua kasus uji keamanan yang paling masuk akal dijalankan pada rig HIL sebelum pintu fisik seberat 18 kg dirakit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kode pemrograman simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan DFMEA Bab 12.B dengan arsitektur HIL Bab 7–8. Rujukan: [S5] Bab 10; [S8] Klausul 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menguji kasus pintu terhenti tepat di tengah lintasan saat tegangan turun mendadak.</p>

  </details>

  <details>
  <summary><h3>D. Profil ESS thermal cycling dan getaran acak untuk produksi awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan parameter skrining untuk 30 unit batch pilot guna menangkap cacat perakitan sebelum rilis pelanggan.</p>

  <h4>Poin bahasan</h4>
  <p>Profil 10 siklus suhu −20 °C sampai +85 °C serta getaran acak 4,5 G_rms 10 menit per sumbu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AF Arrhenius = 26,03 (40→85 °C); AF Coffin-Manson = 9,0 (ΔT 35→105 °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji fungsi penuh aktif saat suhu di kedua ujung ekstrem. 2. Lakukan analisis akar masalah terhadap setiap unit yang gagal skrining.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Faktor percepatan Arrhenius 26,03 dan Coffin-Manson 9,0 membantu memverifikasi ketahanan solder dan konektor batch pilot dalam waktu kurang dari satu minggu kerja.</p>
  <p><strong>Latihan:</strong> Jelaskan langkah apa yang harus dilakukan bila 6 dari 30 unit pilot gagal skrining akibat konektor sensor kendor saat getaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji kualifikasi keandalan tahunan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan metode ESS Bab 9 pada kasus nyata. Rujukan: [S6] Klausul 5; [S7] Klausul 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Meloloskan unit yang sempat error sesaat saat dingin hanya karena normal kembali ketika dites di suhu ruang.</p>

  </details>

  <details>
  <summary><h3>E. Rekonsiliasi RTM dan keputusan gerbang kesiapan rilis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan status akhir seluruh bukti pengujian studi kasus terhadap kriteria kelulusan proyek.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan kelengkapan bukti HIL, ESS, uji fisik termal, dan nol cacat kritis terbuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks RTM akhir; persentase cakupan 100% item keselamatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan seluruh baris AP High terhadap nomor laporan uji lulus. 2. Catat pembaruan skor D revisi pasca-pengujian. 3. Terbitkan rekomendasi Go/No-Go.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Setelah seluruh 4 baris AP High terverifikasi lulus lewat bukti HIL dan uji E-Stop fisik, skor D turun dari 5–6 menjadi 2–3 sehingga status AP berubah aman dan proyek diizinkan masuk produksi.</p>
  <p><strong>Latihan:</strong> Buat daftar periksa singkat 4 item yang akan Anda tanda tangani sebelum mengizinkan batch pilot 30 unit dikirim ke lokasi pelanggan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit komersial pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus utama dan menyiapkan pendalaman analisis keandalan di bab berikut. Rujukan: [S8] Klausul 9; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembaruan balik kolom hasil di tabel DFMEA setelah laporan uji diterbitkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Integrasi DFMEA dengan FTA (Fault Tree Analysis) — Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara menggabungkan pendekatan bottom-up DFMEA dengan pendekatan top-down FTA untuk melacak kombinasi kegagalan ganda.</p>

  <details>
  <summary><h3>A. Bottom-up (DFMEA) versus top-down (FTA)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kapan metode induktif tabel tidak cukup dan perlu dilengkapi pohon kegagalan deduktif.</p>

  <h4>Poin bahasan</h4>
  <p>DFMEA menelusuri 'jika komponen X gagal, apa efeknya?'; FTA menelusuri 'bagaimana kejadian bahaya Y bisa terjadi?'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Top event; gerbang logika AND dan OR; basic event.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan DFMEA untuk menyisir semua komponen dan antarmuka secara menyeluruh. 2. Gunakan FTA untuk beberapa kejadian puncak keselamatan atau downtime terparah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> DFMEA dapat menangkap kegagalan sensor tunggal, sedangkan FTA langsung menampakkan bahwa bahaya besar baru terjadi bila sensor utama macet DAN sakelar cadangan juga gagal secara bersamaan.</p>
  <p><strong>Latihan:</strong> Berikan satu contoh kejadian puncak (top event) pada sistem mekatronik yang membutuhkan gerbang AND pada diagram FTA.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya pengantar FTA; perhitungan kuantitatif kompleks ada di rumpun Analisis Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas sudut pandang analisis risiko dari Bab 4. Rujukan: [S2] Klausul 4; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menggambar satu diagram FTA raksasa untuk seluruh fitur mesin sehingga diagram tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi gerbang logika AND dan OR sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang sederhana kejadian puncak dari dua kejadian dasar independen.</p>

  <h4>Poin bahasan</h4>
  <p>Gerbang OR: P(A ∪ B) = P(A) + P(B) − P(A)P(B); gerbang AND: P(A ∩ B) = P(A)·P(B).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimum cut set; single-point of failure (SPOF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kejadian dasar pada cabang pohon. 2. Hubungkan dengan AND bila keduanya wajib terjadi bersamaan, dan OR bila salah satu sudah cukup memicu kejadian atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Jika dua sensor independen masing-masing berpeluang gagal 0,02, maka kegagalan bersama pada gerbang AND turun menjadi 0,02 × 0,02 = 0,0004 (0,04%).</p>
  <p><strong>Latihan:</strong> Hitung peluang terjadinya kegagalan puncak pada gerbang OR jika dua subsistem seri independen masing-masing berpeluang gagal 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kejadian dasar saling bebas secara statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai kuantitatif redundansi paralel. Rujukan: [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa kegagalan sebab bersama (seperti banjir air atau mati listrik) merusak asumsi independensi gerbang AND.</p>

  </details>

  <details>
  <summary><h3>C. Mengidentifikasi titik kegagalan tunggal (SPOF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan cut set orde-1 pada FTA untuk menemukan komponen tunggal yang langsung melumpuhkan fungsi kritis.</p>

  <h4>Poin bahasan</h4>
  <p>Pemindaian seluruh jalur gerbang OR yang langsung mengarah ke kejadian puncak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Single-Point of Failure (SPOF); cut set order-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai semua basic event yang sendirian sudah memicu top event. 2. Berikan prioritas perlindungan desain atau pengawasan diagnostik pada setiap SPOF yang teridentifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Analisis mengungkap dua sensor optik redundan ternyata menggunakan satu regulator daya 5 V yang sama sehingga regulator tersebut menjadi SPOF tersembunyi.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa dua jalur perangkat lunak berbeda yang berjalan di atas satu mikrokontroler yang sama tetap memiliki SPOF pada perangkat keras CPU-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma reduksi pohon Boolean tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kualitas pemetaan desain fail-safe. Rujukan: [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut sistem bersifat redundan padahal masih ada konektor induk tunggal di jalur bersama.</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan sebab bersama (Common Cause Failure / CCF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali mekanisme tunggal seperti panas, getaran, atau kesalahan pemrograman yang mematikan beberapa kanal redundan sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Penyebab umum CCF: lingkungan ekstrem, catu daya tunggal, batch komponen cacat, atau bug perangkat lunak kembar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Common Cause Failure (CCF); diversitas desain (hardware/software diversity).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kesamaan pemasok, lokasi fisik, dan lingkungan antar-kanal paralel. 2. Gunakan rute kabel terpisah atau teknologi sensor berbeda bila dampak keselamatan sangat tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dua kabel komunikasi jaringan diletakkan berdampingan di satu pipa lantai sehingga satu kejadian terjepit forklift langsung memutus kedua kanal redundan secara serentak.</p>
  <p><strong>Latihan:</strong> Sebutkan dua tindakan desain praktis untuk mengurangi risiko kegagalan sebab bersama pada sistem catu daya ganda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan faktor beta kuantitatif IEC 61508 (cakupan Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah analisis independensi naif pada gerbang AND. Rujukan: [S4] Bab 7; [S2] Klausul 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggandakan jumlah sensor persis sama di lokasi yang sama persis dan mengira keamanan naik seribu kali lipat.</p>

  </details>

  <details>
  <summary><h3>E. Menyelaraskan temuan FTA kembali ke tabel DFMEA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi dua arah agar tidak ada kejadian dasar FTA yang luput dari daftar tindakan DFMEA.</p>

  <h4>Poin bahasan</h4>
  <p>Pencocokan kode ID antara basic event FTA dan penyebab kegagalan DFMEA.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cross-check matrix; sinkronisasi skor S dan O.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan seluruh minimum cut set orde-1 dan orde-2 terhadap kolom Penyebab DFMEA. 2. Tambahkan baris baru DFMEA jika FTA mengungkap jalur gagal yang sebelumnya belum tercantum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Hasil tinjauan silang menambahkan baris DFMEA baru mengenai korosi bersama pada dua soket paralel di area lembap yang awalnya dianggap independen.</p>
  <p><strong>Latihan:</strong> Apa manfaat menggabungkan DFMEA dan FTA dibanding hanya memilih salah satu metode saja untuk produk mekatronik kompleks?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi keselamatan fungsional penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan kedua perspektif analisis sebelum membahas peran pemasok di Bab 14. Rujukan: [S2] Klausul 4; [S4] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan dokumen FTA dan DFMEA dikerjakan dua tim berbeda tanpa pernah dicocokkan silang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Manajemen Keandalan Pemasok dan Komponen Beli-Jadi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi memeriksa klaim MTBF pemasok, meminta ringkasan DFMEA subsistem, dan menetapkan persyaratan uji penerimaan komponen.</p>

  <details>
  <summary><h3>A. Membaca kritis klaim MTBF dan B10 dari lembar data pemasok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kondisi uji, suhu acuan, dan asumsi siklus di balik angka keandalan katalog vendor.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan kondisi laboratorium bersih 25 °C dibanding lantai pabrik berdebu 50 °C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MTBF, MTTF, B10 life, kondisi referensi (ambient, duty cycle).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan menerima angka MTBF tanpa mengetahui metode hitung dan suhu acuannya. 2. Sesuaikan ekspektasi umur pakai dengan kondisi kerja dan derating aktual mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sebuah catu daya mencantumkan MTBF 500.000 jam pada suhu 25 °C dan beban 50%; ketika dijalankan pada 60 °C dan beban 90%, umur kapasitor internalnya turun jauh lebih cepat dari klaim katalog.</p>
  <p><strong>Latihan:</strong> Tulis dua pertanyaan teknis wajib yang perlu diajukan kepada pemasok aktuator saat mereka mengklaim umur pakai 20 juta siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul hukum garansi komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan keandalan sistem ke data masukan pemasok. Rujukan: [S4] Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka MTBF katalog suhu 25 °C langsung ke perhitungan keandalan kabinet tertutup bersuhu 55 °C.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun antarmuka permintaan DFMEA dengan pemasok (black-box)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyepakati informasi kegagalan kritis yang wajib dibagikan vendor tanpa melanggar kerahasiaan desain internal mereka.</p>

  <h4>Poin bahasan</h4>
  <p>Pendekatan interface DFMEA: vendor bertanggung jawab internal, integrator mengelola batas antarmuka dan efek sistem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Black-box component; Interface Control Document (ICD); batas tegangan/torsi/termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kirimkan dokumen batas lingkungan dan profil beban nyata kepada vendor. 2. Minta vendor mengonfirmasi mode gagal apa saja yang bisa keluar melalui konektor daya atau sinyal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Meski pemasok enggan membuka skema papan internal motor driver, mereka wajib mengonfirmasi bahwa saat proteksi arus lebih aktif, sinyal Fault Output berubah menjadi aktif-rendah dalam kurang dari 5 ms.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga jenis informasi batas antarmuka yang wajib dicantumkan di ICD ketika memesan modul sensor cerdas dari pihak ketiga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perjanjian kerahasiaan NDA hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep boundary diagram Bab 2 pada rantai pasok komponen. Rujukan: [S1] Bagian 1.4; [S9] Bagian 4.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pemasok menebak sendiri suhu ruang, getaran rangka, atau lonjakan beban mesin tempat produknya akan dipasang.</p>

  </details>

  <details>
  <summary><h3>C. Uji penerimaan barang masuk (incoming inspection) untuk risiko tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan pemeriksaan cepat bagi komponen berisiko tinggi agar cacat lot produksi tidak masuk ke lini perakitan.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan dimensi kritis, uji tegangan isolasi sampel, atau uji nyala singkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AQL sampling; batch traceability; certificate of conformance (CoC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokuskan inspeksi ketat hanya pada komponen dengan riwayat gagal atau dampak AP High. 2. Catat nomor lot/batch agar mudah dilacak bila terjadi kegagalan lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Setelah menemukan satu lot konektor dengan pegas kontak longgar, tim menetapkan pemeriksaan gaya cabut sampel 5 buah per kotak kedatangan hingga tiga lot berikutnya bebas cacat.</p>
  <p><strong>Latihan:</strong> Mengapa pencatatan nomor lot pemasok sangat penting ketika satu komponen gagal pada tahap uji ESS batch pilot?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tabel sampling statistik MIL-STD-105E.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi mutu masukan sebelum proses integrasi fisik. Rujukan: [S4] Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan inspeksi visual saja pada komponen elektronik tanpa menguji parameter elektrik atau mekanik kritisnya.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi risiko komponen sumber tunggal (single-source)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengantisipasi dampak penghentian pasokan (EOL/obsolescence) dan perbedaan perilaku saat harus berganti pemasok pengganti.</p>

  <h4>Poin bahasan</h4>
  <p>Persyaratan uji ulang regresi ketika komponen kritis diganti dengan produk setara dari merek lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Drop-in replacement; pin-to-pin compatibility; qualification delta test.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai komponen unik berisiko pasokan tinggi. 2. Sebelum menyetujui merek pengganti, jalankan uji delta pada antarmuka listrik, termal, dan perangkat lunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Penggantian IC regulator tegangan 'setara' dari pemasok lain ternyata memiliki impedansi keluaran sedikit berbeda sehingga memicu osilasi saat suhu di bawah 0 °C.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa dua komponen yang dinyatakan 'pin-to-pin compatible' di katalog tetap memerlukan uji integrasi ulang sebelum dipakai di lini produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup manajemen stok rantai pasok.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kontinuitas keandalan lintas revisi manufaktur. Rujukan: [S9] Bagian 5.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan bagian pembelian mengganti merek komponen kritis di tengah jalan tanpa pemberitahuan kepada tim rekayasa.</p>

  </details>

  <details>
  <summary><h3>E. Pelajaran lapangan (FRACAS) sebagai umpan balik DFMEA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sistem pelaporan dan tindakan korektif lapangan untuk menyempurnakan edisi DFMEA proyek berikutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Siklus tertutup: lapor gagal → analisis akar → perbaiki desain → perbarui daftar periksa dan DFMEA.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>FRACAS (Failure Reporting, Analysis, and Corrective Action System); field failure rate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan laporan keluhan lapangan berdasarkan mode gagal dan nomor seri. 2. Hitung frekuensi kejadian nyata dan bandingkan dengan skor Occurrence awal DFMEA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Data FRACAS mengungkap tiga kerusakan seal akibat pembersih kimia pabrik yang sebelumnya tidak masuk dalam faktor derau P-Diagram; data tersebut langsung ditambahkan ke templat DFMEA perusahaan.</p>
  <p><strong>Latihan:</strong> Uraikan bagaimana data lapangan tahun pertama dapat memperbaiki keakuratan skor Occurrence pada proyek mesin generasi kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas administrasi layanan purnajual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan keandalan sebagai proses pembelajaran berkelanjutan. Rujukan: [S4] Bab 13; [S1] Bagian 2.6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan data klaim garansi di divisi layanan pelanggan saja tanpa pernah dibagikan kembali ke tim perancang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengujian Interaksi Perangkat Lunak dan Mekanika Lanjut</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pengujian kondisi sudut batas (edge case) yang muncul dari ketidaksesuaian waktu respon, resonansi mekanik, dan pemulihan state machine.</p>

  <details>
  <summary><h3>A. Pengujian kondisi batas gerak dan transisi kecepatan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keamanan dan kestabilan saat aktuator mencapai batas langkah, kecepatan maksimum, atau berhenti mendadak.</p>

  <h4>Poin bahasan</h4>
  <p>Uji benturan soft-limit, pembalikan arah mendadak, dan lonjakan arus pengereman regeneratif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Overshoot; settling time; regenerative voltage bus; soft-limit vs hard-stop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji pergerakan dari kecepatan lambat hingga puncak mendekati kedua ujung langkah. 2. Pantau lonjakan tegangan bus DC saat motor melakukan pengereman keras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pengereman penuh motor vertikal dari kecepatan 100% menaikkan tegangan bus DC dari 24 V menjadi 36 V; uji ini memastikan resistor rem (dump resistor) bekerja sebelum batas proteksi driver trip.</p>
  <p><strong>Latihan:</strong> Sebutkan dua gejala mekanik atau elektrik yang harus dipantau saat menguji pembalikan arah motor servo secara tiba-tiba pada beban penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan rangkaian resistor rem.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian fisik Bab 10 dengan skenario ekstrem. Rujukan: [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji gerakan maju-mundur pelan di tengah ruang kerja tanpa pernah menguji pengereman beban puncak.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi resonansi mekanik akibat loop kendali digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali getaran frekuensi tinggi yang muncul ketika kekakuan mekanik rangka berinteraksi dengan gain kontroler.</p>

  <h4>Poin bahasan</h4>
  <p>Frekuensi resonansi mekanik versus bandwidth loop posisi/kecepatan dan filter takik (notch filter).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Resonance peak; notch filter; phase margin; vibration amplitude.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Naikkan gain kendali bertahap sambil mendengarkan suara dengungan atau memantau akselerometer. 2. Bila muncul puncak getaran tajam, turunkan bandwidth atau pasang filter takik pada frekuensi terkait.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Sebuah meja X-Y berbunyi melengking pada 145 Hz saat loop kecepatan dipercepat; penyesuaian notch filter pada 145 Hz langsung menghilangkan getaran tanpa menurunkan kekakuan posisi.</p>
  <p><strong>Latihan:</strong> Mengapa mengganti kopling lentur menjadi kopling kaku dapat memicu perubahan frekuensi resonansi yang mengharuskan penyetelan ulang parameter kontroler?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi alih Laplace atau diagram Bode.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan wujud nyata kopling erat antara domain mekanik dan kontrol perangkat lunak. Rujukan: [S5] Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatasi getaran resonansi mekanik hanya dengan mengencangkan baut berulang-ulang tanpa memeriksa gain kontroler.</p>

  </details>

  <details>
  <summary><h3>C. Uji kelelahan state machine dan kondisi balap (race condition)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memaksa pengontrol menerima dua sinyal berlawanan atau berurutan sangat cepat guna mengungkap bug logika tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <p>Tombol Start dan Stop ditekan bersamaan, sensor memicu ganda dalam 1 ms, dan urutan sinyal datang terbalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>State machine; race condition; edge trigger; mutex/prioritas stop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh transisi tidak normal antar-status (Idle, Running, Pause, Fault). 2. Uji kombinasi penekanan tombol simultan dan gangguan sinyal saat tepat berada di titik transisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menekan tombol Pause tepat 10 ms sebelum sensor akhir siklus aktif membuat mesin berhenti permanen menunggu perintah yang sudah terlewat; uji state machine menutup celah transisi tersebut.</p>
  <p><strong>Latihan:</strong> Mengapa kondisi 'dua sinyal bertentangan masuk secara bersamaan' (misalnya perintah buka dan tutup aktif) wajib selalu mengutamakan kondisi aman (stop/hold)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemodelan formal UML Statechart.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam pengujian logika perangkat lunak pada mesin nyata. Rujukan: [S8] Klausul 7; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan urutan 'jalan mulus normal' (happy path) saat menguji logika operasi mesin.</p>

  </details>

  <details>
  <summary><h3>D. Validasi pemulihan data dan perilaku restart pasca-kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan sistem kembali ke kondisi stabil yang dapat diprediksi setelah listrik padam atau gangguan reset CPU.</p>

  <h4>Poin bahasan</h4>
  <p>Pencegahan gerakan tak terduga saat reboot, verifikasi keutuhan parameter tersimpan (CRC), dan homing terkendali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Power-loss recovery; CRC check; safe homing; default fallback parameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan daya secara tiba-tiba tepat saat mesin berada di tengah langkah. 2. Hidupkan kembali dan verifikasi bahwa mesin menunggu perintah operator serta tidak langsung melanjutkan gerakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menambahkan checksum CRC-16 pada blok parameter tersimpan memastikan jika listrik padam saat menulis memori, perangkat lunak mendeteksi data rusak dan memuat nilai default aman.</p>
  <p><strong>Latihan:</strong> Sebutkan satu bahaya keselamatan yang terjadi jika mesin industri langsung melanjutkan sisa langkah siklus sebelumnya secara otomatis begitu listrik pabrik menyala kembali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode sumber driver EEPROM/Flash.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketahanan operasional harian di lingkungan listrik pabrik nyata. Rujukan: [S4] Bab 10; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pengontrol selalu dimatikan secara tertib melalui tombol menu Shutdown.</p>

  </details>

  <details>
  <summary><h3>E. Pengujian kompatibilitas mundur pembaruan firmware (OTA/update)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin pembaruan perangkat lunak lapangan tidak merusak fungsi perangkat keras revisi lama yang sudah beroperasi.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks kombinasi revisi papan PCB versus versi firmware dan mekanisme rollback aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Backward compatibility; version matrix; rollback mechanism; golden image.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji pembaruan firmware baru pada minimal satu unit perangkat keras revisi tertua yang masih didukung. 2. Uji simulasi kegagalan pembaruan (cabut daya saat unggah) untuk memastikan mekanisme rollback bekerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Firmware v2.1 yang menaikkan laju baca sensor bekerja baik di PCB revisi C, tetapi gagal di PCB revisi A karena perbedaan chip analog; matriks kompatibilitas langsung memblokir pembaruan keliru tersebut.</p>
  <p><strong>Latihan:</strong> Jelaskan risiko utama bila pembaruan perangkat lunak lapangan tidak dilengkapi fitur kembali ke versi sebelumnya (rollback).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keamanan kriptografi tanda tangan firmware.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan lintas siklus hidup produk. Rujukan: [S8] Klausul 8; [S9] Bagian 5.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji firmware terbaru hanya pada unit prototipe terbaru lalu menyebarkannya ke seluruh unit lama di lapangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dan Audit Mutu Proyek Integrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling sering terjadi pada proyek DFMEA dan pengujian integrasi beserta daftar periksa audit mandiri.</p>

  <details>
  <summary><h3>A. Lima kesalahan klasik saat menyusun DFMEA lintas-domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali jebakan yang membuat tabel DFMEA hanya menjadi dokumen formalitas tanpa mencegah kegagalan nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Dikerjakan satu orang saja, menyalin DFMEA lama mentah-mentah, mengabaikan SW, menilai S dari kemudahan deteksi, dan aksi tanpa tenggat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Anti-pattern DFMEA; quality gate review.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit sampel 10 baris DFMEA secara acak untuk memeriksa keterlibatan lintas disiplin. 2. Pastikan setiap baris risiko tinggi memiliki pemilik aksi tunggal dan metode verifikasi terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu proyek kehilangan 3 minggu commissioning karena DFMEA dikerjakan hanya oleh insinyur mekanik tanpa pernah mengundang tim perangkat lunak untuk memeriksa timeout sensor.</p>
  <p><strong>Latihan:</strong> Pilih dua kesalahan klasik di atas yang paling sering ditemui pada tim kecil dan jelaskan cara mencegahnya dengan rapat 30 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit sertifikasi manajemen mutu eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan cermin evaluasi diri atas materi Bab 1–5. Rujukan: [S1] Bagian 1.4; [S2] Klausul 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dokumen DFMEA yang tebal dan ratusan baris otomatis bermutu tinggi tanpa memeriksa kedalaman interaksinya.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan umum saat merancang dan menjalankan pengujian integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari pemborosan waktu laboratorium akibat kurangnya persiapan kriteria lulus, alat ukur, dan isolasi masalah.</p>

  <h4>Poin bahasan</h4>
  <p>Uji tanpa batas angka lulus/gagal, mengubah dua variabel sekaligus saat troubleshooting, dan mengabaikan kalibrasi alat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>One-factor-at-a-time (OFAT); calibration status; test readiness review (TRR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan Test Readiness Review (TRR) singkat 1 hari sebelum memakai ruang uji. 2. Ubah hanya satu parameter dalam satu kali percobaan agar sebab perubahan terlihat jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Ketika teknisi sekaligus mengganti kabel berpelindung dan menaikkan nilai filter perangkat lunak, keduanya memang menghilangkan gangguan, tetapi tim tidak pernah tahu mana penyebab sebenarnya.</p>
  <p><strong>Latihan:</strong> Jelaskan mengapa melakukan pemeriksaan kesiapan uji (TRR) selama 20 menit dapat menghemat berjam-jam waktu sewa ruang uji suhu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik desain eksperimen faktorial penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin pengujian Bab 7–11. Rujukan: [S8] Klausul 6; [S4] Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyewa ruang uji getaran atau suhu mahal tanpa terlebih dahulu memastikan kabel pengukur berfungsi baik.</p>

  </details>

  <details>
  <summary><h3>C. Mengelola tekanan jadwal rilis tanpa mengorbankan uji kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan prioritas pemotongan ruang lingkup uji yang rasional apabila waktu menuju rilis produksi menjadi sempit.</p>

  <h4>Poin bahasan</h4>
  <p>Uji wajib tidak boleh dipotong (keselamatan, antarmuka kritis, thermal soak); uji kosmetik/minor dapat dijadwalkan paralel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Risk-based testing; test deferral; sign-off manajemen untuk risiko tersisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh kasus uji dari skor AP High hingga Low. 2. Bila jadwal terpaksa diperpendek, tunda hanya uji Low dan catat risiko sisa secara tertulis untuk ditandatangani manajemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Saat jadwal pengiriman maju 1 minggu, tim tetap menuntaskan seluruh uji rantai E-Stop dan ketahanan termal 24 jam, sementara uji tampilan warna minor pada layar HMI ditunda ke pembaruan berikutnya.</p>
  <p><strong>Latihan:</strong> Jika Anda hanya punya waktu tersisa 2 hari sebelum rilis, sebutkan dua pengujian mana yang tetap wajib dilaksanakan dan satu yang relatif aman ditunda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi kontrak jadwal komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pengambilan keputusan praktis di akhir siklus proyek. Rujukan: [S8] Klausul 9; [S9] Bagian 4.7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong pengujian keselamatan dan daya tahan termal di akhir proyek hanya karena pengujian dasar menghabiskan waktu terlalu lama.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa audit mandiri dokumen DFMEA dan RTM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan 8 titik pemeriksaan cepat untuk menilai kelengkapan dan konsistensi dokumen keandalan sebelum tinjauan desain.</p>

  <h4>Poin bahasan</h4>
  <p>Kelengkapan boundary diagram, keselarasan RTM, bukti uji baris High, kejelasan satuan, dan tanggal revisi terbaru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist lulus/perlu perbaikan; audit trail.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri tanda periksa untuk tiap poin dari 1 sampai 8. 2. Tunda persetujuan desain jika salah satu poin keselamatan atau ketertelusuran utama masih berstatus gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pemeriksaan mandiri dalam 15 menit menemukan 3 baris kebutuhan baru belum memiliki tautan kasus uji di RTM sehingga langsung dilengkapi sebelum rapat tinjauan dimulai.</p>
  <p><strong>Latihan:</strong> Tambahkan dua poin audit khusus yang relevan untuk mesin mekatronik yang beroperasi di area luar ruangan basah dan berdebu.</p>

  <h4>Batas Cakupan</h4>
  <p>Digunakan sebagai panduan internal tim rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum standar mutu dari seluruh bab sebelumnya. Rujukan: [S1] Bagian 2; [S8] Klausul 6–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan berkas tinjauan desain tanpa menjalankan pemeriksaan silang ID antara DFMEA dan RTM terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Membangun budaya terbuka dalam pelaporan kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendorong tim teknik melaporkan gejala gagal lebih awal di fase desain ketimbang menutupinya sampai unit tiba di pelanggan.</p>

  <h4>Poin bahasan</h4>
  <p>Fokus pada perbaikan sistem dan proses (bukan mencari kambing hitam individu) saat terjadi gagal uji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Blameless post-mortem; early defect detection cost curve (rule of 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rayakan temuan bug kritis pada rig HIL sebagai penghematan biaya besar. 2. Dokumentasikan pelajaran singkat satu paragraf setelah setiap kegagalan besar selesai diatasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Satu cacat sensor yang ditemukan di rig HIL menghabiskan biaya perbaikan kecil dalam hitungan jam, dibanding biaya penarikan massal dan kehilangan kepercayaan pelanggan di lapangan.</p>
  <p><strong>Latihan:</strong> Jelaskan hubungan antara kurva biaya perbaikan cacat terhadap waktu dan pentingnya mendorong pelaporan awal kegagalan uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori manajemen sumber daya manusia.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi mutu organisasi sebelum memasuki sintesis masa depan di Bab 17–18. Rujukan: [S4] Bab 1; [S9] Bagian 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan penguji saat menemukan kegagalan di laboratorium sehingga tim menjadi enggan mencatat gangguan intermiten.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tren Pengujian Integrasi — Digital Twin dan Prediktif</h2></summary>

<p><strong>Catatan:</strong> Bab ini meninjau perkembangan teknologi pengujian sistem mekatronik seperti kembar digital, automasi uji berbasis skenario, dan pemantauan kesehatan armada.</p>

  <details>
  <summary><h3>A. Digital twin sebagai evolusi lanjutan rig HIL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan data operasional unit nyata di lapangan untuk memperbarui parameter model plant pada simulasi rekayasa.</p>

  <h4>Poin bahasan</h4>
  <p>Umpan balik data arus, getaran, dan suhu nyata untuk meningkatkan ketepatan simulasi model.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Digital twin; model updating; closed-loop engineering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan data operasional penting dari unit pilot. 2. Bandingkan respons nyata terhadap prediksi model HIL lama. 3. Perbarui parameter gesekan dan inersia agar generasi pengujian berikutnya lebih akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Data suhu motor lapangan selama 3 bulan menunjukkan gesekan rel naik 18% di lingkungan berdebu; nilai tersebut dimasukkan ke model digital twin agar uji daya tahan berikutnya jauh lebih realistis.</p>
  <p><strong>Latihan:</strong> Jelaskan perbedaan praktis antara simulasi model fisika luring statis dan digital twin yang diperbarui oleh data nyata lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas infrastruktur awan komputasi besar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep HIL Bab 7 menuju siklus hidup operasi penuh. Rujukan: [S5] Bab 10; [S10] Bagian 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap gambar CAD 3D biasa sebagai 'digital twin' meski tidak memiliki model perilaku fisika maupun aliran data lapangan.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi CI/CD untuk pengujian regresi perangkat lunak-perangkat keras</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan kompilasi otomatis dan uji HIL terjadwal setiap kali ada perubahan kode firmware di repositori.</p>

  <h4>Poin bahasan</h4>
  <p>Pipa otomatis: commit kode → build → uji unit/SIL → unggah ke rig HIL malam hari → laporan pagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hardware-in-the-loop CI/CD; nightly build; automated flashing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan pengujian perangkat lunak murni (cepat) dari uji HIL (terjadwal malam). 2. Gunakan skrip otomatis untuk mem-flash pengontrol target dan membaca ringkasan lulus/gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Dengan pipa otomatis, regresi pada komunikasi CAN atau waktu respons E-Stop terdeteksi pada hari yang sama ketika kode diubah, bukan dua bulan kemudian menjelang pengiriman.</p>
  <p><strong>Latihan:</strong> Sebutkan satu kendala fisik utama saat mengotomatisasi uji HIL secara penuh di dalam pipa CI/CD dibanding pengujian perangkat lunak murni di server.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi alat Jenkins atau GitLab.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan otomasi uji Bab 8.E dengan pengembangan perangkat lunak modern. Rujukan: [S8] Klausul 7; [S10] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pengujian perangkat keras berat secara serentak tanpa manajemen antrean eksklusif pada rig HIL.</p>

  </details>

  <details>
  <summary><h3>C. Pemantauan kesehatan sistem (PHM) untuk deteksi dini keausan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sensor internal yang sudah ada untuk memperkirakan penurunan kinerja sebelum terjadi kerusakan mendadak.</p>

  <h4>Poin bahasan</h4>
  <p>Analisis tren arus puncak, waktu gerak langkah, dan suhu internal sebagai indikator kesehatan komponen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prognostics and Health Management (PHM); Remaining Useful Life (RUL); anomaly threshold.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas dasar (baseline) kinerja saat unit baru selesai SAT. 2. Pantau pergeseran bertahap parameter kunci. 3. Terbitkan peringatan perawatan sebelum batas trip gagal tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Kenaikan bertahap arus rata-rata aktuator sebesar 12% selama empat bulan menandakan pelumas rel mulai mengering sehingga pembersihan terjadwal dapat dilakukan saat libur akhir pekan.</p>
  <p><strong>Latihan:</strong> Sebutkan dua sinyal sederhana yang biasanya sudah dibaca pengontrol mesin dan dapat dipakai memantau kesehatan mekanik tanpa membeli sensor getaran tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur algoritma deep learning prognostik.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeser pendekatan dari pencegahan gagal reaktif menuju pemeliharaan prediktif. Rujukan: [S4] Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang ambang peringatan anomali terlalu sensitif sehingga operator lelah akibat terlalu banyak alarm palsu.</p>

  </details>

  <details>
  <summary><h3>D. Keandalan sistem siber-fisik dan ketahanan antarmuka jaringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti titik temu antara keselamatan fisik mesin, keandalan komunikasi, dan risiko akses jaringan tidak sah.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan jaringan kontrol dari internet terbuka, validasi perintah masuk, dan fallback lokal aman saat jaringan putus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cyber-physical resilience; network segmentation; fail-safe local control.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan fungsi penghentian darurat fisik tetap bekerja meski jaringan pabrik lumpuh. 2. Tolak perintah jaringan di luar rentang fisik yang diizinkan oleh perangkat lunak lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Meski antarmuka cloud kehilangan koneksi selama dua hari, pengontrol lokal pintu cerdas tetap memvalidasi seluruh sensor pengaman dan menjalankan siklus normal secara otonom tanpa risiko.</p>
  <p><strong>Latihan:</strong> Mengapa fungsi keselamatan kritis pada mesin industri tidak boleh bergantung sepenuhnya pada respons server jarak jauh di luar pabrik?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji penetrasi keamanan siber IT.</p>

  <h4>Keterkaitan</h4>
  <p>Menyentuh batas keandalan modern sesuai ruang lingkup VDI 2206:2021. Rujukan: [S10] Bagian 2; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan port pemeliharaan pengontrol mesin langsung ke jaringan kantor tanpa isolasi maupun otentikasi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan evolusi standar keandalan mekatronika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan pembaruan standar internasional utama yang memengaruhi praktik DFMEA dan verifikasi integrasi.</p>

  <h4>Poin bahasan</h4>
  <p>Penyatuan AIAG-VDA 2019 (Action Priority), IEC 60812:2018, ISO/IEC/IEEE 29119-3:2021, serta VDI 2206:2021.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Edisi standar tahun terbaru; keselarasan proses lintas negara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kontrak proyek mencantumkan tahun edisi standar yang diacu. 2. Perbarui templat DFMEA dan laporan uji secara berkala mengikuti revisi standar terbaru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Peralihan dari RPN tunggal menuju Action Priority AIAG-VDA 2019 dan penambahan sudut pandang siber-fisik pada VDI 2206:2021 memperkuat perlindungan keselamatan pada mesin cerdas modern.</p>
  <p><strong>Latihan:</strong> Mengapa penting selalu menuliskan tahun edisi standar (seperti IEC 60812:2018) di dalam dokumen referensi proyek teknis?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan nasihat hukum kepatuhan regulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju penutup dan buku pendamping di Bab 18. Rujukan: [S1] Bagian 1; [S2] Pengantar; [S8] Pengantar; [S10] Pengantar.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai templat tabel standar lama tanpa memeriksa apakah aturan prioritas atau terminologinya sudah diperbarui.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Kerangka Kerja Akhir, dan Peta Belajar Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh urutan kerja desain andal mekatronika serta menghubungkan pembaca ke buku pendamping dalam rumpun yang relevan.</p>

  <details>
  <summary><h3>A. Alur kerja terpadu 7 langkah desain andal mekatronika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan satu peta keputusan ringkas mulai dari pemetaan batas sistem hingga serah terima produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah: (1) Boundary & P-Diagram, (2) I-Matrix, (3) DFMEA & AP, (4) Desain Pencegahan/Fail-Safe, (5) RTM & Kriteria Uji, (6) HIL & ESS, (7) RCA & Rilis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Quality gate antar-langkah; dokumentasi hidup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bekukan keluaran tiap tahap sebelum berpindah ke tahap berikutnya. 2. Lakukan tinjauan singkat lintas disiplin (M-E-SW) pada setiap gerbang kualitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mengikuti tujuh langkah berurutan memastikan setiap dolar yang dihabiskan untuk uji HIL dan ruang suhu ESS langsung menargetkan risiko antarmuka terbesar yang telah teridentifikasi sejak awal.</p>
  <p><strong>Latihan:</strong> Susun satu lembar ringkasan alur 7 langkah yang dilengkapi nama dokumen keluaran utama pada setiap langkahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis seluruh bab; tidak menambahkan teori baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua bagian buku dari Bab 1 hingga Bab 17. Rujukan: [S1] Bagian 2; [S9] Bagian 4; [S10] Bagian 3–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke tahap pengujian tanpa pernah memetakan antarmuka atau kriteria lulus kuantitatif.</p>

  </details>

  <details>
  <summary><h3>B. Tujuh perhitungan kunci yang wajib dikuasai insinyur integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun kembali rumus inti yang dipakai berulang di seluruh proyek keandalan dan pengujian sistem.</p>

  <h4>Poin bahasan</h4>
  <p>R_seri, R_paralel, MTBF = 1/λ, RPN = S×O×D, AF Arrhenius, AF Coffin-Manson, dan margin waktu langkah HIL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan verifikasi dimensi satuan (Kelvin untuk Arrhenius, detik/µs untuk HIL, rasio tanpa dimensi untuk R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan lembar hitung terverifikasi agar tidak terjadi kesalahan konversi satuan. 2. Simpan asumsi parameter masukan tepat di samping setiap angka hasil perhitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Pada studi kasus buku ini, gabungan perhitungan seri (0,97520), paralel (0,99960), MTBF (22.222,2 jam), AF termal (26,03), dan anggaran HIL (66,0%) saling menguatkan dalam satu kerangka keputusan.</p>
  <p><strong>Latihan:</strong> Sebutkan tiga kesalahan satuan paling umum ketika menghitung rumus keandalan dan uji dipercepat di buku catatan rekayasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat tabel konstanta bahan yang komprehensif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi cepat bagi pembaca sebelum menghadapi proyek sesungguhnya. Rujukan: [S4] Bab 6 &amp; 14; [S5] Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil perhitungan dari lembar kerja lama tanpa memeriksa ulang asumsi beban dan suhu lingkungan.</p>

  </details>

  <details>
  <summary><h3>C. Batas serah terima menuju Buku 22 (Keselamatan Fungsional SIL/PL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan titik peralihan ketika sistem memerlukan perhitungan SIL kuantitatif atau sertifikasi keselamatan formal.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan ruang lingkup: DFMEA & rantai E-Stop dasar (buku ini) versus IEC 62061/ISO 13849-1 detail (Buku 22).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas demarkasi keselamatan fungsional; PLr; SIL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan identifikasi bahaya antarmuka dan fail-safe dasar di proyek ini. 2. Jika terdapat risiko cedera permanen tinggi, lanjutkan verifikasi kuantitatif PL/SIL mengikuti panduan Buku 22.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Mesin pemotong dengan risiko cedera berat membutuhkan perhitungan arsitektur dual-channel Cat 3/4 dan cakupan diagnostik formal yang diuraikan tuntas pada Buku 22.</p>
  <p><strong>Latihan:</strong> Tentukan apakah topik berikut termasuk cakupan Buku 56 atau Buku 22: (a) skrining ESS thermal cycling, (b) perhitungan PFHd SIL 3, dan (c) uji injeksi gangguan FIU.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga demarkasi tegas sesuai Batas Cakupan seri.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan buku ini dengan buku keselamatan fungsional dalam cabang Kontrol Mekatronika. Rujukan: [S2] Klausul 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kelulusan DFMEA biasa otomatis menggantikan kewajiban verifikasi keselamatan fungsional formal.</p>

  </details>

  <details>
  <summary><h3>D. Batas serah terima menuju Buku 50 dan rumpun Analisis Kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca ke buku pendamping yang tepat untuk simulasi MIL/SIL serta analisis FMEA proses dan forensik mendalam.</p>

  <h4>Poin bahasan</h4>
  <p>Buku 50 untuk simulasi model/perangkat lunak (MIL/SIL); rumpun Analisis Kegagalan Mesin dan FMEA untuk PFMEA dan investigasi patah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Navigasi seri buku Stepping-Stone Bidang 02 Teknik Mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buka Buku 50 sebelum papan kontroler fisik tersedia. 2. Buka rumpun Analisis Kegagalan Mesin bila memerlukan analisis metalurgi atau PFMEA lini perakitan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Insinyur mekatronik yang merancang produk baru biasanya memadukan simulasi algoritma (Buku 50), integrasi HIL/ESS dan DFMEA sistem (Buku 56), serta FMEA proses produksi (rumpun Analisis Kegagalan).</p>
  <p><strong>Latihan:</strong> Susun urutan membaca ideal di antara Buku 50, Buku 56, dan Buku 22 untuk seorang insinyur baru yang ditugaskan mengembangkan mesin pintar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isi teknis mendetail dari buku pendamping tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejelasan peta jalan belajar lintas seri. Rujukan: [S10] Bagian 3; [S9] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur dokumen PFMEA proses produksi dan DFMEA desain sistem dalam satu tabel tanpa pembeda yang jelas.</p>

  </details>

  <details>
  <summary><h3>E. Langkah praktik pertama di proyek nyata pembaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendorong penerapan bertahap satu atau dua alat paling berdampak pada proyek yang sedang berjalan saat ini.</p>

  <h4>Poin bahasan</h4>
  <p>Mulai dari boundary diagram 1 halaman, 5–10 baris DFMEA antarmuka paling berisiko, dan satu matriks RTM ringkas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Quick win; adopsi bertahap lintas tim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu subsistem yang paling sering bermasalah saat integrasi. 2. Undang satu rekan mekanik, satu elektrik, dan satu perangkat lunak selama 45 menit untuk memetakan antarmukanya. 3. Turunkan minimal tiga kriteria uji terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh:</strong> Menerapkan sesi boundary diagram dan identifikasi antarmuka selama 45 menit sebelum perakitan prototipe berikutnya biasanya langsung mengungkap 3–5 potensi ketidakcocokan sinyal atau ruang yang mudah diperbaiki di atas kertas.</p>
  <p><strong>Latihan:</strong> Tentukan satu proyek atau alat kerja yang sedang Anda tangani minggu ini, lalu tuliskan tiga antarmuka paling kritis yang akan Anda periksa terlebih dahulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku tanpa penambahan materi teknis baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Blueprint Buku 56 dengan ajakan praktik yang konkret dan realistis. Rujukan: [S1] Bagian 1; [S9] Bagian 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu seluruh organisasi sempurna menerapkan semua standar sekaligus sebelum memulai praktik dasar pemetaan antarmuka.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li><strong>[S1]</strong> AIAG &amp; VDA (2019). <em>Failure Mode and Effects Analysis: FMEA Handbook</em> (1st ed.). Automotive Industry Action Group &amp; Verband der Automobilindustrie.</li>
  <li><strong>[S2]</strong> IEC 60812:2018. <em>Failure modes and effects analysis (FMEA and FMECA)</em>. International Electrotechnical Commission.</li>
  <li><strong>[S3]</strong> MIL-STD-1629A (1980). <em>Procedures for Performing a Failure Mode, Effects and Criticality Analysis</em>. U.S. Department of Defense.</li>
  <li><strong>[S4]</strong> O’Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). Wiley.</li>
  <li><strong>[S5]</strong> Isermann, R. (2005). <em>Mechatronic Systems: Fundamentals</em>. Springer.</li>
  <li><strong>[S6]</strong> IEC 60068-2-14:2023. <em>Environmental testing — Part 2-14: Tests — Test N: Change of temperature</em>. International Electrotechnical Commission.</li>
  <li><strong>[S7]</strong> IEC 60068-2-64:2019. <em>Environmental testing — Part 2-64: Tests — Test Fh: Vibration, broadband random and guidance</em>. International Electrotechnical Commission.</li>
  <li><strong>[S8]</strong> IEEE 829-2008 / ISO/IEC/IEEE 29119-3:2021. <em>Software and systems engineering — Software testing — Part 3: Test documentation</em>.</li>
  <li><strong>[S9]</strong> INCOSE (2023). <em>Systems Engineering Handbook</em> (5th ed.). Wiley.</li>
  <li><strong>[S10]</strong> VDI 2206:2021. <em>Development of mechatronic and cyber-physical systems</em>. Verein Deutscher Ingenieure.</li>
</ul>
