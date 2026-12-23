<h1>Rangkaian yang Bekerja: Dari Clamping hingga Press Hidrolik</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> metodologi perancangan skema hidrolik ISO 1219, penentuan ukuran aktuator dan daya pompa, rangkaian clamping dan sequencing, kontrol kecepatan meter-in/meter-out/bleed-off/regeneratif, sistem Hi-Lo unloading, sinkronisasi silinder, counterbalance, rangkaian press dan injection molding, neraca panas, akumulator, serta commissioning awal sesuai ISO 4413:2010. Sifat fluida dan kode kebersihan ISO 4406 dibahas pada <em>Blueprint Buku 07</em>, sedangkan udara tekan pneumatik dan FRL dibahas pada <em>Blueprint Buku 09</em>.</p>

<p><strong>Rujukan Utama:</strong> Esposito (2009); Merritt (1991); Eaton Vickers (2007); ISO 4413:2010.</p>

<details>
<summary><h2>Bab 1: Metodologi Perancangan Rangkaian Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis metodologi perancangan rangkaian hidrolik dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Diagram blok fungsi ke skema ISO 1219</h3></summary>
  <p><strong>Catatan:</strong> (Esposito, 2009) Gunakan diagram blok untuk menetapkan fungsi sebelum memilih simbol dan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kebutuhan gerak menjadi skema hidrolik yang dapat dibaca dan ditinjau.</p>
  <h4>Poin bahasan</h4><p>Urutkan sumber energi, pengarah aliran, aktuator, dan jalur balik; lalu ganti setiap blok fungsi dengan simbol ISO 1219 yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram blok menyatakan fungsi tanpa merinci sambungan, sedangkan skema menunjukkan komponen dan hubungan hidroliknya (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun rantai fungsi pompa → katup pengarah → silinder → tangki, lalu tandai port dan arah aliran; verifikasi kesinambungan jalur pada setiap posisi katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu pompa 12 L/min, satu katup 4/3, dan satu silinder kerja ganda, skema harus memperlihatkan kedua saluran silinder serta jalur balik ke tangki. Latihan: buat skema simbolik untuk dua silinder yang bergerak berurutan pada debit total 18 L/min.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pemetaan fungsi ke simbol dan koneksi rangkaian, bukan penetapan mutu fluida atau perancangan udara tekan dan FRL.</p>
  <h4>Keterkaitan</h4><p>Skema menjadi masukan untuk pemetaan beban pada subbab 1.B dan penyusunan BOM pada subbab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menggambar simbol katup dengan posisi normal yang tidak sesuai keadaan tanpa energi, sehingga interpretasi rangkaian terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan profil gaya dan kecepatan beban</h3></summary>
  <p><strong>Catatan:</strong> (Merritt, 1991) Profil beban yang terukur membantu memilih aktuator dan komponen berdasarkan kondisi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kebutuhan gaya dan kecepatan sepanjang langkah kerja.</p>
  <h4>Poin bahasan</h4><p>Bagi gerak menjadi pendekatan, kontak, proses, dan kembali; catat gaya, kecepatan, arah, serta durasi tiap tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil beban ialah perubahan gaya dan kecepatan terhadap waktu atau posisi aktuator (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gaya resultan F = m a + F_beban dan daya mekanik P = Fv; gunakan tanda arah untuk membedakan dorong dan tarik.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban 500 kg yang bergerak pada percepatan 0,4 m/s² dengan gaya tahan 1,2 kN memerlukan gaya 1,4 kN; pada 0,08 m/s, dayanya 112 W. Latihan: hitung gaya dan daya untuk beban 320 kg, percepatan 0,25 m/s², gaya tahan 0,6 kN, dan kecepatan 0,05 m/s.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini membatasi diri pada beban mekanik dan profil gerak, bukan sifat fluida atau penentuan mutu kebersihan fluida.</p>
  <h4>Keterkaitan</h4><p>Hasil profil menjadi dasar siklus kerja pada subbab 1.C dan ukuran silinder pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mencatat hanya gaya puncak dan mengabaikan perubahan arah beban, padahal beban dapat membantu atau menahan gerak pada tahap berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan siklus kerja (duty cycle)</h3></summary>
  <p><strong>Catatan:</strong> (Eaton Vickers, 2007) Durasi dan frekuensi operasi menentukan beban termal serta kebutuhan kapasitas komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung proporsi waktu aktif dan mengidentifikasi fase yang paling membebani sistem.</p>
  <h4>Poin bahasan</h4><p>Catat waktu tiap fase, waktu diam, frekuensi siklus, dan jumlah siklus per jam; gunakan data operasi yang mewakili pemakaian.</p>
  <h4>Definisi &amp; notasi</h4><p>Duty cycle adalah perbandingan waktu operasi terhadap total waktu satu siklus atau interval pengamatan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Duty cycle D = t_aktif/t_total × 100%; debit rata-rata berbobot waktu dapat dihitung dari jumlah Q_i t_i dibagi jumlah t_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Siklus aktif 24 s dan diam 36 s menghasilkan D = 40%; pada 30 siklus per jam, waktu aktif totalnya 720 s per jam. Latihan: hitung duty cycle jika tiga fase aktif berlangsung 8 s, 12 s, dan 10 s, dengan jeda 30 s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mencakup waktu operasi dan pembebanan berulang, bukan analisis kimia fluida atau spesifikasi udara tekan.</p>
  <h4>Keterkaitan</h4><p>Duty cycle membantu menilai panas dan kapasitas motor pada subbab 2.D dan 2.E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memasukkan waktu tunggu operator sebagai waktu aktif bertekanan tanpa memeriksa keadaan katup dan pompa.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi batas keselamatan ISO 4413:2010</h3></summary>
  <p><strong>Catatan:</strong> (Esposito, 2009) Tinjauan keselamatan perlu mencakup bahaya sistem, tindakan pengendalian, dan verifikasi rancangan terhadap ketentuan yang berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring bahaya hidrolik dan mendokumentasikan pengendalian rancangan secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Tinjau tekanan berlebih, gerak tak terduga, energi tersimpan, kebocoran bertekanan, dan akses pemeliharaan; cocokkan hasil dengan persyaratan ISO 4413:2010 dan prosedur fasilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas keselamatan adalah kondisi operasi atau rancangan yang harus dikendalikan agar bahaya tidak menimbulkan cedera atau kerusakan (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan tekanan maksimum rancangan p_max dan bandingkan dengan setelan pembatas p_relief; pastikan p_relief tidak melampaui batas terendah komponen yang terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika komponen berperingkat 16 MPa dan katup pelepas disetel pada 14 MPa, selisih nominalnya 2 MPa; verifikasi tetap harus memperhitungkan toleransi dan kondisi transien. Latihan: evaluasi setelan 18 MPa untuk rangkaian dengan komponen berperingkat 20 MPa dan tentukan pemeriksaan yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini memberi kerangka tinjauan rancangan, bukan sertifikasi kepatuhan atau pengganti teks resmi ISO 4413:2010; mutu fluida dan udara tekan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Temuan bahaya menentukan pilihan komponen pada subbab 1.E dan pengaman penjepit pada subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyamakan setelan katup pelepas dengan tekanan kerja normal tanpa memeriksa rating komponen terlemah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar komponen (BOM) awal</h3></summary>
  <p><strong>Catatan:</strong> (Merritt, 1991) Daftar komponen yang terlacak memudahkan pemeriksaan kapasitas, biaya, dan kelengkapan rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun inventaris awal komponen sesuai fungsi dan kebutuhan rancangan.</p>
  <h4>Poin bahasan</h4><p>Cantumkan tag, nama, jumlah, port, tekanan nominal, debit nominal, ukuran sambungan, dan referensi skema untuk setiap komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>BOM adalah daftar terstruktur komponen dan informasi identifikasinya untuk perancangan, pengadaan, dan perakitan (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kapasitas dengan rasio pemakaian r = nilai kebutuhan/nilai nominal; tandai komponen yang r-nya paling besar dan verifikasi kecukupannya terhadap rancangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup berkapasitas 20 L/min yang melayani kebutuhan 16 L/min memiliki r = 0,80; catat satu unit dengan port dan tekanan nominal yang sesuai. Latihan: buat BOM awal untuk pompa 25 L/min, katup 4/3, dan dua silinder kerja ganda.</p>
  <h4>Batas Cakupan</h4><p>BOM awal tidak menetapkan merek, kode pengadaan final, atau spesifikasi mutu fluida dan udara tekan.</p>
  <h4>Keterkaitan</h4><p>BOM diturunkan dari skema subbab 1.A dan diperbarui setelah ukuran aktuator serta pompa dihitung pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mencantumkan simbol komponen tetapi melupakan jumlah fitting dan sambungan yang diperlukan untuk perakitan.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi keselarasan ruang gerak</h3></summary>
  <p><strong>Catatan:</strong> (Eaton Vickers, 2007) Pemeriksaan ruang mencegah interferensi mekanis dan memvalidasi panjang langkah yang tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan lintasan aktuator dan benda kerja tidak bertabrakan dengan struktur mesin.</p>
  <h4>Poin bahasan</h4><p>Periksa posisi awal dan akhir, langkah, ruang pemasangan, lintasan selang, serta jarak bebas pada kondisi toleransi terburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang gerak adalah volume yang disapu komponen ketika bergerak sepanjang langkah operasinya (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk silinder, posisi batang x berada pada rentang 0 hingga L; ruang ujung harus memenuhi c_min = c_nominal − toleransi t dan tetap positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder dengan langkah 250 mm dan jarak bebas nominal 18 mm dengan toleransi susunan 6 mm memberi jarak bebas minimum 12 mm. Latihan: periksa kelayakan ruang bebas nominal 14 mm dengan toleransi 9 mm.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada geometri, lintasan, dan toleransi pemasangan, bukan analisis tegangan struktur atau tata letak udara tekan.</p>
  <h4>Keterkaitan</h4><p>Hasilnya mengonfirmasi panjang langkah silinder Bab 2 dan posisi benda kerja pada contoh penjepit Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memeriksa jarak bebas hanya pada posisi ujung langkah dan melewatkan interferensi di tengah lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ukuran Aktuator dan Perhitungan Daya Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis ukuran aktuator dan perhitungan daya pompa dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Diameter silinder dari gaya tekan dan tarik</h3></summary>
  <p><strong>Catatan:</strong> (Esposito, 2009) Luas efektif piston berbeda pada sisi penuh dan sisi batang sehingga gaya tekan dan tarik tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan diameter piston dan batang yang memenuhi kebutuhan gaya pada kedua arah.</p>
  <h4>Poin bahasan</h4><p>Hitung luas piston dari gaya tekan, lalu kurangi luas batang untuk menghitung luas anulus pada langkah tarik; sertakan efisiensi mekanis rancangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas efektif adalah luas penampang yang menerima tekanan untuk menghasilkan gaya pada arah tertentu (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan F = pA, A_piston = πD²/4, dan A_tarikan = π(D² − d²)/4; diameter hasil harus memenuhi gaya sasaran pada tekanan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya tekan 20 kN pada 10 MPa memerlukan luas 0,002 m² dan diameter teoritis 50,5 mm; diameter aktual dipilih tidak kurang dari hasil hitung. Latihan: tentukan diameter teoritis untuk gaya tekan 15 kN pada 8 MPa.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini menetapkan ukuran dasar dari gaya statis; stabilitas batang, tekuk, bantalan, dan toleransi pabrikan perlu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4><p>Ukuran silinder memakai tekanan yang dipilih pada subbab 2.B dan menentukan debit pada subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memakai luas penuh piston untuk menghitung gaya tarik, sehingga gaya tarik diperkirakan terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan tekanan kerja sistem</h3></summary>
  <p><strong>Catatan:</strong> (Merritt, 1991) Tekanan kerja dipilih dengan menyeimbangkan ukuran aktuator, kapasitas komponen, dan margin operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tekanan rancangan yang realistis bagi beban dan komponen.</p>
  <h4>Poin bahasan</h4><p>Mulai dari gaya dan luas aktuator, lalu periksa tekanan nominal, tekanan puncak, rugi tekanan, serta setelan katup pembatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kerja adalah tekanan operasi yang diperlukan untuk melaksanakan fungsi, sedangkan tekanan maksimum rancangan mencakup kondisi puncak yang diperkirakan (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p_kerja = F/A dan p_pompa = p_aktuator + Δp jalur; bandingkan p_pompa dengan rating komponen dan batas setelan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban 12 kN pada luas piston 0,0015 m² memerlukan 8 MPa di aktuator; jika rugi jalur 0,7 MPa, kebutuhan sisi pompa sekitar 8,7 MPa. Latihan: hitung tekanan pompa untuk gaya 9 kN, luas 0,0012 m², dan rugi jalur 0,5 MPa.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan mencakup tekanan mekanis dan rating hidrolik, bukan pemilihan kelas kebersihan fluida atau perancangan FRL.</p>
  <h4>Keterkaitan</h4><p>Tekanan yang ditetapkan digunakan untuk menghitung diameter subbab 2.A, daya subbab 2.D, dan setelan pengaman Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memilih tekanan hanya dari angka maksimum pompa tanpa memasukkan rating terendah katup, selang, atau silinder.</p>
  </details>
  <details>
  <summary><h3>C. Laju alir pompa dari kecepatan piston</h3></summary>
  <p><strong>Catatan:</strong> (Eaton Vickers, 2007) Debit yang cukup diperlukan agar kecepatan aktuator sesuai profil gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung debit untuk memenuhi kecepatan piston pada langkah kerja.</p>
  <h4>Poin bahasan</h4><p>Gunakan luas efektif yang benar untuk arah gerak, hitung debit teoritis, lalu sesuaikan dengan efisiensi volumetrik pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju alir adalah volume fluida yang melewati suatu penampang per satuan waktu (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Q = Av; pada sisi batang gunakan luas anulus, dan debit pompa teoritis Q_pompa = Q_aktuator/η_v.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder berdiameter 50 mm yang bergerak 0,06 m/s memerlukan Q = 0,000118 m³/s atau sekitar 7,1 L/min pada sisi penuh. Latihan: hitung debit untuk diameter 63 mm dan kecepatan 0,04 m/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tidak mencakup kontrol aliran dinamis, pembagian debit banyak aktuator, atau sifat fluida.</p>
  <h4>Keterkaitan</h4><p>Debit menentukan kapasitas pompa dan menjadi masukan perhitungan daya hidrolik pada subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menghitung debit dengan luas piston pada langkah tarik tanpa mengurangi luas batang.</p>
  </details>
  <details>
  <summary><h3>D. Daya hidrolik, mekanik, dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> (Esposito, 2009) Perbedaan daya hidrolik dan daya poros perlu diperhitungkan saat memilih penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi daya aliran serta daya masuk yang dibutuhkan sistem.</p>
  <h4>Poin bahasan</h4><p>Hitung daya hidrolik dari tekanan dan debit; bagi dengan efisiensi untuk memperoleh kebutuhan daya mekanik masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya hidrolik adalah laju pemindahan energi oleh aliran bertekanan, sedangkan efisiensi adalah perbandingan daya keluaran terhadap daya masukan (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam SI, P_h = pQ dengan p dalam Pa dan Q dalam m³/s; P_m = P_h/η_total, dengan efisiensi total dinyatakan sebagai bilangan antara nol dan satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 10 MPa dan 12 L/min, P_h = 2,0 kW; jika efisiensi total 0,80, kebutuhan daya mekanik sekitar 2,5 kW. Latihan: hitung kedua daya pada 8 MPa, 15 L/min, dan efisiensi 0,75.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini membahas daya keadaan operasi yang ditentukan dan tidak menggantikan analisis transien, pemanasan, atau pemilihan mutu fluida.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan daya mekanik menjadi dasar pemilihan motor pada subbab 2.E dan dipengaruhi duty cycle subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memasukkan debit dalam L/min langsung ke rumus SI tanpa mengubahnya menjadi m³/s.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan ukuran motor penggerak</h3></summary>
  <p><strong>Catatan:</strong> (Merritt, 1991) Motor harus mampu memasok daya poros pada kondisi operasi yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih daya motor berdasarkan kebutuhan daya pompa dan karakteristik siklus.</p>
  <h4>Poin bahasan</h4><p>Perhitungkan efisiensi pompa, beban puncak, duty cycle, kondisi awal, dan ukuran daya nominal motor yang tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya nominal motor adalah keluaran mekanik kontinu yang dinyatakan untuk kondisi operasi dan pendinginan tertentu (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan daya poros motor P_motor = P_h/(η_pompa η_transmisi); pilih rating yang paling kecil yang tetap tidak kurang dari kebutuhan rancangan dan cocok untuk siklusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika daya hidrolik 3,0 kW, efisiensi pompa 0,85, dan efisiensi transmisi 0,95, kebutuhan motor sekitar 3,72 kW; rating nominal berikutnya harus diverifikasi terhadap kondisi beban. Latihan: hitung daya motor untuk P_h 2,4 kW, η_pompa 0,88, dan η_transmisi 0,96.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan daya awal tidak menentukan jenis starter, proteksi listrik, atau sistem kendali motor.</p>
  <h4>Keterkaitan</h4><p>Nilai daya hidrolik berasal dari subbab 2.D dan kondisi siklus berasal dari subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memilih motor berdasarkan daya hidrolik saja tanpa membagi dengan efisiensi pompa dan transmisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rangkaian Dasar Penguncian (Clamping)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian dasar penguncian (clamping) dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Prinsip penguncian dua tekanan</h3></summary>
  <p><strong>Catatan:</strong> (Eaton Vickers, 2007) Dua tekanan dapat digunakan untuk mengurutkan fungsi penjepitan dan proses mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembentukan urutan tekanan rendah dan tinggi pada fungsi penjepit.</p>
  <h4>Poin bahasan</h4><p>Gunakan tahap tekanan rendah untuk mendekatkan rahang dan tahap tekanan lebih tinggi untuk menghasilkan gaya jepit setelah kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguncian dua tekanan adalah pengaturan operasi dengan dua tingkat tekanan untuk membedakan pendekatan dan penjepitan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya jepit F = pA; tentukan p_tahap1 untuk gerak pendekatan dan p_tahap2 untuk beban jepit, dengan p_tahap2 lebih dari p_tahap1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada luas efektif 0,001 m², tekanan 2 MPa menghasilkan 2 kN dan tekanan 6 MPa menghasilkan 6 kN. Latihan: hitung gaya pada dua tahap 1,5 MPa dan 5 MPa untuk luas 0,0008 m².</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip tingkat tekanan dan urutan fungsi, bukan desain kendali elektronik atau spesifikasi mutu fluida.</p>
  <h4>Keterkaitan</h4><p>Prinsip ini melengkapi pemilihan katup cek terpilot pada subbab 3.B untuk menahan posisi setelah penjepitan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap tahap tekanan tinggi selalu aman sebelum benda kerja menyentuh rahang, sehingga gaya bentur pendekatan meningkat.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian katup cek terpilot (PO check)</h3></summary>
  <p><strong>Catatan:</strong> (Esposito, 2009) Katup cek terpilot mengunci aliran balik sampai tekanan pilot membuka elemen cek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan katup cek terpilot untuk mempertahankan posisi aktuator saat aliran dihentikan.</p>
  <h4>Poin bahasan</h4><p>Pasang katup pada port aktuator yang perlu dikunci, hubungkan pilot dari jalur lawan, dan verifikasi rasio pilot serta tekanan buka dari data komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>PO check adalah katup cek yang dapat dibuka untuk aliran balik melalui tekanan pilot (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan keseimbangan gaya pilot secara konseptual: p_pilot A_pilot harus mengatasi gaya penutup efektif; periksa batas rasio pilot dan tekanan buka pada lembar data.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder dengan luas sisi terkunci 0,0012 m² pada 5 MPa menahan gaya hidrolik 6 kN sebelum memperhitungkan geometri dan rugi. Latihan: hitung gaya ideal untuk luas 0,0009 m² dan tekanan 4 MPa, lalu tentukan data katup yang perlu diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada fungsi dan sambungan katup cek terpilot, bukan pemilihan merek atau analisis transien lengkap.</p>
  <h4>Keterkaitan</h4><p>Katup ini dapat digunakan untuk mempertahankan gaya saat pompa idle sebagaimana dibahas pada subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memasang jalur pilot ke port yang tidak menghasilkan tekanan pembuka pada urutan gerak yang dirancang.</p>
  </details>
  <details>
  <summary><h3>C. Pemeliharaan gaya jepit saat pompa idle</h3></summary>
  <p><strong>Catatan:</strong> (Merritt, 1991) Gaya tahan saat pompa berhenti bergantung pada penguncian, kebocoran, dan perubahan kondisi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang cara mempertahankan penjepitan ketika pompa tidak memasok aliran.</p>
  <h4>Poin bahasan</h4><p>Isolasi ruang silinder dengan katup yang sesuai, periksa kebocoran internal, dan tetapkan durasi tahan serta kriteria pemeriksaan gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pompa idle adalah keadaan ketika pompa tidak memasok aliran untuk gerak aktuator, meskipun tekanan terperangkap masih dapat ada (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya nominal tahan F = pA; estimasi penurunan tekanan akibat kebocoran memerlukan laju bocor dan volume ruang, sehingga hasil harus diuji pada durasi tahan yang ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan terperangkap 4 MPa pada luas 0,0015 m² memberi gaya nominal 6 kN sebelum pengaruh kebocoran. Latihan: hitung gaya nominal pada 3,5 MPa dan luas 0,0011 m² serta rumuskan uji tahan 10 menit.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak menyatakan tekanan sebagai pengganti penyangga mekanis untuk pekerjaan di bawah beban; sifat fluida dan kebersihannya berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Katup cek terpilot subbab 3.B dapat mengunci ruang silinder, sedangkan risiko kehilangan tekanan memengaruhi pengaman subbab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mengandalkan tekanan terperangkap sebagai penahan keselamatan selama pemeliharaan tanpa penyangga mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Pengaman terhadap putusnya selang tekan</h3></summary>
  <p><strong>Catatan:</strong> (Eaton Vickers, 2007) Kegagalan selang dapat menyebabkan hilangnya tekanan dan gerak penjepit yang tidak terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi risiko pelepasan benda kerja atau gerak berbahaya akibat putusnya selang.</p>
  <h4>Poin bahasan</h4><p>Tempatkan pengaman kehilangan tekanan sedekat mungkin dengan aktuator, evaluasi katup pengunci atau pemutus aliran, dan pastikan rancangan tidak menghalangi pelepasan terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaman putus selang adalah perangkat atau susunan yang membatasi kehilangan tekanan dan gerak saat jalur tekanan gagal (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan gaya minimum tahan F_min = p_min A; verifikasi bahwa tekanan setelah kondisi gangguan tidak turun di bawah nilai yang dibutuhkan selama waktu respons pengaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kebutuhan tahan 4 kN dan luas efektif 0,001 m², tekanan minimum ideal ialah 4 MPa; rancangan aktual harus memasukkan margin serta kebocoran. Latihan: hitung tekanan minimum untuk gaya tahan 3,2 kN pada luas 0,0008 m².</p>
  <h4>Batas Cakupan</h4><p>Pembahasan meninjau prinsip pengamanan hidrolik, bukan sertifikasi keselamatan mesin atau ukuran selang berdasarkan standar produk.</p>
  <h4>Keterkaitan</h4><p>Pengaman ini melengkapi penguncian katup subbab 3.B dan mempertahankan fungsi penjepitan saat gangguan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menempatkan katup pengunci jauh dari silinder sehingga segmen selang panjang di sisi aktuator tetap dapat gagal dan melepas tekanan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh jepit benda kerja mesin CNC</h3></summary>
  <p><strong>Catatan:</strong> (Esposito, 2009) Penjepit mesin harus menahan gaya pemotongan tanpa mengganggu ruang dan ketelitian proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan perhitungan gaya dan rangkaian pada contoh penjepitan benda kerja.</p>
  <h4>Poin bahasan</h4><p>Tentukan gaya potong, arah gaya, koefisien gesek rancangan, luas silinder, tekanan, urutan penjepitan, dan verifikasi akses pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya jepit adalah gaya normal yang menekan benda kerja terhadap bidang tumpu agar tidak bergeser atau terangkat selama pemesinan (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tahan geser sederhana, F_jepit ≥ S F_potong/μ; tekanan silinder ideal p = F_jepit/A, dengan S sebagai faktor rancangan dan μ sebagai koefisien gesek asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gaya potong 1,2 kN, S = 2, dan μ = 0,3, gaya jepit minimum 8 kN; silinder berluas 0,001 m² memerlukan tekanan ideal 8 MPa. Latihan: hitung gaya jepit untuk gaya potong 0,9 kN, S = 2,2, dan μ = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Contoh mengasumsikan gesekan sederhana dan tidak mencakup deformasi benda kerja, analisis getaran, atau penilaian kebersihan fluida.</p>
  <h4>Keterkaitan</h4><p>Hasil gaya menentukan ukuran aktuator Bab 2 dan penerapan penguncian serta pengaman pada subbab 3.B hingga 3.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mengarahkan gaya penjepit sehingga benda kerja hanya terdorong ke samping dan tidak duduk pada bidang tumpu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rangkaian Tekanan Berurutan (Sequencing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian tekanan berurutan (sequencing) dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Fungsi katup sekuens vs katup relief</h3></summary>
  <p><strong>Catatan:</strong> Katup sekuens membuka saluran sekunder setelah tekanan hulu mencapai setelan, sedangkan katup relief membatasi tekanan maksimum dengan mengalirkan fluida ke tangki (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan fungsi dan jalur aliran kedua katup pada rangkaian tekanan berurutan.</p>
  <h4>Poin bahasan</h4><p>Katup sekuens mengatur kapan aktuator berikutnya bergerak; katup relief melindungi rangkaian dari tekanan berlebih. Periksa diagram aliran dan sambungan drain sebelum menentukan fungsi komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan sekuens adalah tekanan pemicu yang diperlukan untuk membuka jalur ke aktuator tahap berikutnya. Tekanan relief adalah batas tekanan kerja yang dialihkan ke tangki (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya aktuator dihitung dengan F = pA; setel katup sekuens di atas tekanan kerja tahap pertama, tetapi katup relief tetap menjadi pembatas keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder luas 0,002 m² pada 5 MPa menghasilkan 10 kN; katup sekuens disetel 6 MPa dan relief 8 MPa. Latihan: Hitung gaya pada luas 0,0015 m² dan tekanan 4 MPa.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup fungsi, penempatan, dan tekanan pemicu katup; tidak membahas klasifikasi kebersihan atau sifat fluida yang menjadi cakupan Buku 07 maupun udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Perbedaan fungsi ini menjadi dasar pemilihan rangkaian clamping yang mengaktifkan pemesinan setelah benda kerja terjepit.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menganggap katup sekuens sebagai katup relief cadangan, sehingga jalur tahap kedua dapat membuka tanpa urutan yang direncanakan.</p>
  </details>
  <details>
  <summary><h3>B. Urutan clamping diikuti pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Urutan clamping lalu pemesinan memakai tekanan jepit sebagai syarat hidraulik untuk mengizinkan gerak aktuator pemesinan (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan aktuator yang memastikan benda kerja terjepit sebelum pemesinan dimulai.</p>
  <h4>Poin bahasan</h4><p>Aktuator jepit bergerak lebih dahulu, kemudian tekanan di cabang jepit membuka katup sekuens untuk aktuator pemesinan. Sediakan relief dan jalur balik yang sesuai pada rancangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Clamping adalah penahanan benda kerja dengan gaya jepit; pemesinan adalah operasi yang baru diizinkan setelah gaya atau tekanan jepit mencukupi (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya jepit minimum dihitung dengan F = pA; tentukan tekanan sekuens dari tekanan yang diperlukan untuk mencapai gaya jepit tersebut ditambah margin rancangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder jepit berluas 0,001 m² memerlukan 4 kN, sehingga tekanan idealnya 4 MPa; katup sekuens disetel 4,5 MPa. Latihan: Hitung tekanan untuk gaya jepit 6 kN pada luas 0,0012 m².</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada urutan hidraulik dan verifikasi gaya jepit; tidak menetapkan gaya potong, rancangan pahat, atau mutu fluida Buku 07 dan udara tekan atau FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Tekanan pemicu pada rangkaian ini ditentukan lebih lanjut melalui prosedur penyetelan katup sekuens.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menyetel pemicu berdasarkan tekanan pompa, bukan tekanan aktual di cabang silinder jepit.</p>
  </details>
  <details>
  <summary><h3>C. Penyetelan tekanan pemicu sekuens</h3></summary>
  <p><strong>Catatan:</strong> Penyetelan katup sekuens dilakukan dengan pengukur tekanan pada cabang yang relevan dan perubahan setelan secara bertahap (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyetel tekanan pemicu agar aktuator lanjutan bekerja setelah tahap pertama selesai.</p>
  <h4>Poin bahasan</h4><p>Pastikan relief berfungsi, jalankan tahap pertama, lalu naikkan setelan sekuens sampai aktuator kedua mulai bergerak. Ulangi pengujian pada kondisi beban kerja yang mewakili operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan pemicu adalah tekanan masuk yang menyebabkan katup sekuens mulai membuka jalur keluar (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ukur p pada cabang tahap pertama, atur p_sekuens sedikit di atas tekanan akhir tahap pertama, lalu verifikasi bahwa p_sekuens tetap di bawah setelan relief.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan akhir penjepitan terukur 4,2 MPa; setelan awal sekuens 4,7 MPa dan relief 8 MPa. Latihan: Jika tekanan akhir penjepitan 5,1 MPa, tentukan setelan awal dengan margin 0,4 MPa.</p>
  <h4>Batas Cakupan</h4><p>Bahasan hanya mencakup penyetelan dan pengujian tekanan pemicu; tidak mencakup prosedur analisis kontaminasi atau sifat fluida Buku 07 maupun FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Setelan yang benar tetap bergantung pada drain katup, karena tekanan balik dapat menggeser titik buka.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah mengubah setelan tanpa mencatat tekanan awal, sehingga perubahan pemicu tidak dapat dievaluasi secara terukur.</p>
  </details>
  <details>
  <summary><h3>D. Drain eksternal untuk mencegah tekanan balik</h3></summary>
  <p><strong>Catatan:</strong> Drain eksternal mengalirkan tekanan ruang pegas katup ke tangki secara terpisah untuk mengurangi pengaruh tekanan balik (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali kapan drain eksternal diperlukan dan memeriksa jalurnya.</p>
  <h4>Poin bahasan</h4><p>Gunakan drain eksternal bila tekanan pada saluran balik berpotensi memengaruhi setelan katup. Pastikan saluran drain tidak tersumbat dan tidak disatukan dengan jalur bertekanan tanpa analisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan balik adalah tekanan yang timbul pada sisi keluaran atau drain dan dapat menambah atau mengubah tekanan efektif katup (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan efektif katup dapat diperkirakan sebagai p_efektif = p_masuk − p_drain; verifikasi bahwa p_drain cukup kecil untuk memenuhi toleransi setelan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan masuk 6 MPa dan tekanan drain 0,3 MPa, tekanan efektif sekitar 5,7 MPa. Latihan: Hitung tekanan efektif saat tekanan masuk 7,2 MPa dan tekanan drain 0,2 MPa.</p>
  <h4>Batas Cakupan</h4><p>Cakupan meliputi pengaruh drain terhadap katup sekuens; tidak membahas karakteristik fluida Buku 07 atau peralatan udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan drain merupakan salah satu langkah diagnosis ketika urutan aktuator tidak konsisten.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menganggap port drain boleh ditutup, padahal ruang pegas dapat tertekan dan mengubah ambang buka.</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting urutan macet</h3></summary>
  <p><strong>Catatan:</strong> Diagnosis urutan macet dilakukan dengan menelusuri tekanan, aliran, beban, dan kondisi jalur secara berurutan (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun pemeriksaan terukur untuk menemukan penyebab aktuator tahap berikutnya tidak bergerak.</p>
  <h4>Poin bahasan</h4><p>Ukur tekanan pada cabang pemicu, periksa drain dan jalur balik, lalu pastikan aktuator pertama mencapai akhir langkah. Bandingkan hasil ukur dengan setelan dan kebutuhan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan macet adalah kegagalan aktuator lanjutan untuk bergerak pada tahap yang seharusnya (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan F = pA untuk membandingkan gaya tersedia dengan beban; jika pA kurang dari beban dan rugi yang diperkirakan, periksa tekanan suplai atau hambatan mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan 3 MPa pada luas 0,001 m² memberi gaya 3 kN; beban 3,5 kN tidak akan teratasi. Latihan: Tentukan gaya pada tekanan 4,5 MPa dan luas 0,0008 m², lalu bandingkan dengan beban 3 kN.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis dibatasi pada gangguan urutan hidraulik dan pengukuran dasar; tidak mencakup pengujian laboratorium fluida Buku 07 atau diagnosis FRL dan udara tekan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan tekanan dapat mengarahkan teknisi kembali ke setelan pemicu atau kondisi drain katup.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah langsung menaikkan setelan relief saat aktuator macet, yang dapat menaikkan tekanan berbahaya tanpa mengatasi penyebab.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kontrol Kecepatan Meter-In dan Meter-Out</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis kontrol kecepatan meter-in dan meter-out dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Prinsip throttle masuk (meter-in)</h3></summary>
  <p><strong>Catatan:</strong> Meter-in mengatur laju aliran yang masuk ke aktuator melalui elemen pembatas aliran (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kecepatan aktuator dan mengenali kondisi penggunaan meter-in.</p>
  <h4>Poin bahasan</h4><p>Pengaturan aliran masuk cocok ketika beban menahan gerak dan tidak cenderung menggerakkan aktuator sendiri. Periksa kestabilan gerak sepanjang perubahan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Throttle masuk adalah pengendalian kecepatan dengan membatasi aliran menuju ruang kerja aktuator (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan silinder dihitung dengan v = Q/A; untuk debit dalam L/min dan luas dalam m², ubah debit menjadi m³/s sebelum perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Debit 12 L/min melalui luas 0,002 m² menghasilkan v = 0,1 m/s. Latihan: Hitung kecepatan pada debit 9 L/min dan luas 0,0015 m².</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup pembatasan aliran dan kecepatan aktuator; tidak mencakup spesifikasi fluida Buku 07 atau sistem udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Prinsip meter-in dapat dibandingkan dengan meter-out untuk memilih sisi aktuator yang dikendalikan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menerapkan meter-in pada beban yang menarik aktuator, sehingga aktuator dapat bergerak lebih cepat daripada aliran masuk yang dikendalikan.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip throttle keluar (meter-out)</h3></summary>
  <p><strong>Catatan:</strong> Meter-out mengatur aliran yang meninggalkan aktuator dan dapat membantu menahan beban yang mendorong gerak (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan laju gerak dari aliran keluar dan menjelaskan pengaruh pembatasan pada sisi buang.</p>
  <h4>Poin bahasan</h4><p>Pasang pembatas pada jalur keluar ruang yang sedang mengosongkan fluida. Evaluasi tekanan balik dan kenaikan tekanan pada sisi keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Throttle keluar adalah pengendalian kecepatan dengan membatasi aliran fluida yang meninggalkan aktuator (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk silinder, laju gerak dapat dihitung dengan v = Q/A pada ruang yang relevan; tekanan sisi buang harus diperiksa terhadap batas komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran keluar 6 L/min dari luas annulus 0,001 m² menghasilkan kecepatan 0,1 m/s. Latihan: Hitung kecepatan untuk 8 L/min dan luas annulus 0,0016 m².</p>
  <h4>Batas Cakupan</h4><p>Cakupan meliputi kendali aliran keluar dan tekanan balik; tidak membahas sifat fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Pengaturan meter-out menjadi pilihan penting ketika beban cenderung menggerakkan silinder secara berlebih.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah mengabaikan tekanan pada sisi buang yang tertahan, sehingga tekanan kerja silinder dapat lebih tinggi dari perkiraan.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan beban overrunning (tarik)</h3></summary>
  <p><strong>Catatan:</strong> Beban overrunning dapat mendorong aktuator lebih cepat daripada aliran suplai, sehingga kendali sisi keluar atau katup penahan beban diperlukan (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih pendekatan kendali untuk mencegah gerak tarik yang tidak terkendali.</p>
  <h4>Poin bahasan</h4><p>Identifikasi arah gaya beban sepanjang langkah, kendalikan aliran keluar, dan pastikan tekanan pada ruang berlawanan tidak menyebabkan kavitasi. Uji gerak pada rentang beban yang direncanakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban overrunning adalah beban yang membantu atau mempercepat gerak aktuator, bukan sekadar menahannya (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju ideal dihitung dengan v = Q/A; jika gaya beban searah gerak melebihi gaya kendali, gunakan pengendalian tekanan atau aliran yang sesuai dan verifikasi stabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Debit terkendali 5 L/min pada annulus 0,001 m² memberi 0,083 m/s; beban tarik 2 kN harus dinilai terhadap gaya kendali silinder. Latihan: Hitung kecepatan pada debit 7 L/min dan luas 0,0014 m².</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kestabilan gerak hidraulik akibat beban; tidak mencakup fluida Buku 07 atau sistem udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Tekanan yang timbul pada ruang berlawanan perlu diperiksa bersama kemungkinan intensifikasi pada silinder diferensial.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah memilih katup hanya dari kapasitas debit nominal tanpa memeriksa kemampuan menahan beban yang mempercepat gerak.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan efek intensifikasi tekanan sisi batang</h3></summary>
  <p><strong>Catatan:</strong> Pada silinder diferensial, tekanan di sisi batang dapat meningkat akibat perbandingan luas dan kondisi aliran tertentu (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan tekanan sisi batang saat aliran atau gaya menyebabkan intensifikasi.</p>
  <h4>Poin bahasan</h4><p>Tentukan luas piston penuh dan luas annulus, lalu tinjau keseimbangan aliran serta gaya pada masing-masing sisi. Bandingkan tekanan hasil hitung dengan rating silinder dan katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Intensifikasi tekanan adalah kenaikan tekanan lokal yang timbul karena rasio luas efektif atau pemaksaan aliran pada ruang silinder (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio luas R = A_piston/A_annulus; pendekatan tekanan intensifikasi untuk aliran terperangkap adalah p_batang ≈ p_piston × R, dengan kondisi rangkaian diverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika A_piston 0,002 m² dan A_annulus 0,0015 m², R = 1,33; tekanan 6 MPa dapat menghasilkan perkiraan 8 MPa. Latihan: Hitung R dan tekanan perkiraan untuk luas 0,003 m², 0,002 m², dan tekanan 5 MPa.</p>
  <h4>Batas Cakupan</h4><p>Cakupan mencakup perhitungan rasio luas dan pemeriksaan rating; tidak membahas spesifikasi fluida Buku 07 atau FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Perkiraan intensifikasi membantu menetapkan batas tekanan ketika memilih katup aliran dan komponen sisi batang.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah memakai luas piston penuh untuk seluruh perhitungan sisi batang, sehingga tekanan perkiraan menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan katup aliran terkompensasi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Katup aliran terkompensasi tekanan mempertahankan debit lebih stabil ketika beda tekanan pada orifis berubah dalam rentang kerjanya (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih katup berdasarkan debit sasaran, tekanan, dan kebutuhan pengendalian kecepatan.</p>
  <h4>Poin bahasan</h4><p>Tentukan debit dari kecepatan yang diinginkan, periksa rentang kompensasi dan tekanan kerja, lalu verifikasi kapasitas pembuangan panas. Jangan menganggap kompensasi menghapus seluruh pengaruh beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup aliran terkompensasi tekanan adalah katup yang menjaga beda tekanan pengukur aliran relatif terkendali (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Debit sasaran dihitung dengan Q = Av; daya hidraulik yang berubah menjadi panas pada penurunan tekanan dapat diperkirakan dengan P = pQ/600 untuk p dalam bar dan Q dalam L/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk luas 0,0015 m² dan kecepatan 0,08 m/s, Q = 0,00012 m³/s atau 7,2 L/min. Latihan: Hitung debit untuk luas 0,002 m² dan kecepatan 0,06 m/s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan terbatas pada pemilihan katup dan perhitungan debit; tidak mengatur kebersihan fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Katup terkompensasi dapat membantu menjaga kecepatan dalam rangkaian meter-in atau meter-out.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah memilih katup hanya berdasarkan debit maksimum tanpa memastikan debit kendali minimum yang dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan efisiensi termal</h3></summary>
  <p><strong>Catatan:</strong> Pembatasan aliran menimbulkan rugi daya yang berubah menjadi panas, sehingga konfigurasi dan kebutuhan kecepatan memengaruhi efisiensi termal (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan rugi daya throttle dan membandingkan dampak termal pilihan kendali.</p>
  <h4>Poin bahasan</h4><p>Hitung beda tekanan dan debit pada katup, lalu perkirakan daya yang terbuang. Bandingkan hasil dengan kemampuan pelepasan panas sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi termal dalam konteks ini merujuk pada pengurangan rugi daya yang akhirnya menjadi panas pada rangkaian (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi daya perkiraan P = pQ/600 dalam kW bila p dinyatakan dalam bar dan Q dalam L/min; pada tekanan sama, debit terbuang lebih besar berarti panas lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan 20 bar pada 10 L/min menghasilkan rugi sekitar 0,33 kW. Latihan: Hitung rugi daya pada penurunan 15 bar dan debit 12 L/min.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya memperkirakan rugi daya akibat throttle; tidak menetapkan sifat termal fluida Buku 07 atau rancangan FRL dan udara tekan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Perkiraan panas dapat digunakan untuk menilai apakah katup terkompensasi atau pendekatan kendali lain lebih sesuai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menyamakan tekanan pompa dengan beda tekanan pada throttle, padahal rugi daya ditentukan oleh beda tekanan dan debit yang melewatinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Rangkaian Bleed-Off dan Regeneratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian bleed-off dan regeneratif dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Cara kerja pengalihan sebagian aliran (bleed-off)</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian bleed-off mengalihkan sebagian debit pompa ke tangki untuk mengendalikan aliran yang tersedia bagi aktuator (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan pembagian debit antara aktuator dan jalur pengalihan.</p>
  <h4>Poin bahasan</h4><p>Atur katup pengalihan untuk membuang debit berlebih, kemudian ukur debit menuju aktuator pada kondisi beban. Pastikan setelan tidak mengganggu tekanan yang diperlukan aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Bleed-off adalah pengendalian kecepatan dengan mengembalikan sebagian aliran pompa ke tangki (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan debit ideal Q_pompa = Q_aktuator + Q_bleed; kecepatan aktuator dihitung dengan v = Q_aktuator/A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa memasok 20 L/min dan 8 L/min dialihkan, sehingga 12 L/min tersedia bagi aktuator. Latihan: Hitung debit aktuator bila pompa memasok 25 L/min dan bleed-off 9 L/min.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup pembagian aliran dan kecepatan; tidak mencakup mutu fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Pembagian aliran ini menjelaskan mengapa respons bleed-off dapat berubah ketika beban aktuator berubah.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menganggap seluruh debit pompa tetap tersedia bagi aktuator walaupun katup bleed-off sedang membuka.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan dan keterbatasan beban berubah</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian bleed-off dapat sederhana, tetapi kecepatan aktuatornya peka terhadap perubahan beban dan tekanan kerja (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai kesesuaian bleed-off untuk rentang beban yang diperkirakan.</p>
  <h4>Poin bahasan</h4><p>Bandingkan debit aktuator pada beban ringan dan berat, lalu periksa perubahan tekanan serta kecepatan. Gunakan pengujian kondisi batas sebelum menentukan penerapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban berubah adalah perubahan gaya yang harus dilawan aktuator sepanjang siklus kerja (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya teoritis F = pA; perubahan beban mengubah tekanan kerja dan dapat mengubah aliran pada jalur bleed-off, sehingga ukur v = Q/A pada tiap kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada luas 0,002 m², debit 10 L/min memberi 0,083 m/s; bila beban menaikkan tekanan dan debit turun menjadi 7 L/min, kecepatan menjadi 0,058 m/s. Latihan: Hitung kedua kecepatan untuk luas 0,0015 m².</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengaruh beban terhadap rangkaian bleed-off; tidak membahas standar fluida Buku 07 atau FRL dan udara tekan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Keterbatasan terhadap beban berubah menjadi pertimbangan saat membandingkan bleed-off dengan rangkaian regeneratif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah menilai kecepatan hanya tanpa beban, lalu menganggap nilai itu berlaku tetap saat tekanan kerja meningkat.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip rangkaian regeneratif langkah cepat</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian regeneratif mengarahkan aliran dari sisi batang kembali ke sisi kepala untuk mempercepat langkah maju silinder (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan jalur aliran regeneratif dan konsekuensi gaya maju yang lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Pada langkah regeneratif, tekanan bekerja pada kedua sisi piston dan aliran sisi batang bergabung dengan aliran pompa. Pastikan tahap ini hanya digunakan ketika gaya yang tersedia mencukupi.</p>
  <h4>Definisi &amp; notasi</h4><p>Regeneratif adalah konfigurasi silinder yang mengembalikan aliran sisi batang ke sisi kepala saat langkah maju (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Debit maju regeneratif ideal Q = vA_annulus; gaya maju ideal F = p(A_piston − A_annulus), dengan luas annulus sama dengan luas batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Luas piston 0,003 m² dan batang 0,001 m² memberi luas annulus 0,002 m²; pada 5 MPa, gaya regeneratif ideal 5 kN. Latihan: Hitung gaya jika luas piston 0,004 m², luas batang 0,0015 m², dan tekanan 4 MPa.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya prinsip jalur aliran dan gaya silinder regeneratif; tidak mencakup sifat fluida Buku 07 atau sistem udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Perhitungan kecepatan regeneratif menentukan debit dan waktu langkah cepat sebelum tahap tekan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah memakai luas piston penuh untuk menghitung gaya regeneratif, padahal tekanan bekerja pada luas diferensial.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan kecepatan maju regeneratif</h3></summary>
  <p><strong>Catatan:</strong> Kecepatan maju regeneratif ditentukan oleh debit pompa dan luas annulus silinder, bukan luas piston penuh (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kecepatan langkah cepat dari debit pompa dan geometri silinder.</p>
  <h4>Poin bahasan</h4><p>Hitung luas batang, kurangi dari luas piston untuk memperoleh luas annulus, lalu bagi debit dengan luas tersebut. Periksa satuan debit sebelum perhitungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan regeneratif adalah laju maju silinder saat aliran sisi batang dialirkan kembali ke sisi kepala (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas annulus A_annulus = A_piston − A_batang; kecepatan v = Q_pompa/A_annulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Debit 18 L/min setara 0,0003 m³/s; pada luas annulus 0,002 m², kecepatan ideal 0,15 m/s. Latihan: Hitung kecepatan untuk debit 15 L/min dan luas annulus 0,0015 m².</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada geometri, debit, dan kecepatan ideal; tidak membahas mutu fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Kecepatan hasil hitung digunakan untuk menentukan titik transisi menuju langkah tekan yang lebih lambat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah mengubah L/min menjadi m³/s dengan faktor yang salah, sehingga hasil kecepatan meleset seribu kali.</p>
  </details>
  <details>
  <summary><h3>E. Transisi langkah cepat ke langkah tekan</h3></summary>
  <p><strong>Catatan:</strong> Transisi rangkaian regeneratif mengakhiri langkah cepat dan mengalihkan silinder ke konfigurasi yang menghasilkan gaya tekan lebih besar (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang urutan transisi berdasarkan posisi atau tekanan tanpa menganggap langkah cepat cocok untuk menekan.</p>
  <h4>Poin bahasan</h4><p>Tetapkan titik perpindahan ketika pahat atau benda kerja mulai menerima beban, lalu alihkan jalur agar sisi batang kembali ke tangki. Verifikasi kecepatan dan gaya setelah perpindahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah tekan adalah tahap kerja yang mengutamakan gaya keluaran dibandingkan kecepatan maju (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya tekan penuh F = pA_piston; kecepatan tekan ideal v = Q/A_piston, sehingga perubahan luas efektif mengurangi kecepatan dan menaikkan gaya pada tekanan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan 6 MPa dan luas piston 0,003 m², gaya penuh ideal 18 kN; debit 9 L/min memberi kecepatan 0,05 m/s. Latihan: Hitung gaya dan kecepatan untuk luas 0,0025 m², tekanan 5 MPa, dan debit 7,5 L/min.</p>
  <h4>Batas Cakupan</h4><p>Cakupan mencakup logika transisi dan hitungan silinder; tidak menetapkan sifat fluida Buku 07 atau perangkat udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Rangkaian transisi menerapkan prinsip regeneratif sebagai langkah cepat dan meter-in atau meter-out sebagai kendali tahap tekan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya adalah mempertahankan regenerasi selama tahap tekan, sehingga gaya yang tersedia tetap terbatas pada luas diferensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rangkaian Unloading dan Dua Pompa (Hi-Lo)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian unloading dan dua pompa (hi-lo) dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Konsep pompa aliran besar tekanan rendah</h3></summary>
  <p><strong>Catatan:</strong> Pompa Hi-Lo menggabungkan pompa berdebit besar untuk gerak cepat dan pompa berdebit kecil untuk tekanan kerja tinggi (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan pembagian tahap gerak cepat dan tahap kerja bertekanan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pompa besar mempercepat pendekatan aktuator, sedangkan pompa kecil mempertahankan suplai setelah beban menyentuh benda kerja. Pemilihan debit dan tekanan wajib mengacu pada kebutuhan aktuator serta batas komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Hi-Lo adalah susunan dua sumber aliran dengan karakteristik debit-tekanan berbeda. Debit total tersedia pada tekanan rendah, lalu debit pompa besar dialihkan ketika tekanan mencapai ambang unloading (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Debit gabungan saat kedua pompa bekerja ialah Qtotal = Qbesar + Qkecil; gaya silinder ialah F = pA dan laju teoritisnya v = Qtotal/A. Gunakan satuan SI: Q dalam m³/s, p dalam Pa, A dalam m², F dalam N, dan v dalam m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Qbesar = 30 L/min dan Qkecil = 6 L/min, debit gabungan ialah 36 L/min atau 0,0006 m³/s; pada luas piston 0,003 m², laju teoritis ialah 0,20 m/s. Latihan: hitung debit gabungan dan laju teoritis jika Qbesar = 24 L/min, Qkecil = 4 L/min, dan luas piston = 0,002 m².</p>
  <h4>Batas Cakupan</h4><p>Bahas hanya pemilihan debit, tahap operasi, dan hubungan pompa dengan aktuator. Sifat fluida dan klasifikasi kebersihan ISO 4406 merupakan cakupan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Konsep ini menjadi dasar penentuan ambang unloading pada subbab B dan perhitungan energi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menjumlahkan debit pompa tanpa memeriksa apakah keduanya memang tersambung ke jalur aktuator pada tahap yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Peran katup unloading saat tekanan naik</h3></summary>
  <p><strong>Catatan:</strong> Katup unloading mengalihkan aliran pompa besar ke tangki ketika tekanan sistem mencapai nilai setel, sementara pompa kecil tetap menyuplai jalur kerja (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan urutan pengalihan aliran dan menetapkan tekanan kerja katup secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Saat beban meningkat, tekanan pilot atau tekanan saluran menggerakkan elemen katup menuju posisi pengalihan. Tekanan setel harus mempertimbangkan tekanan yang diperlukan beban serta rating komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Unloading adalah pelepasan aliran pompa dari jalur kerja ke tangki pada tekanan relatif rendah. Katup unloading memisahkan tahap debit besar dari tahap tekanan tinggi (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prosedur: tentukan tekanan beban, tetapkan ambang unloading di atas tekanan gerak cepat yang diperlukan, lalu verifikasi bahwa tekanan tetap di bawah rating terendah komponen. Hubungan gaya-tekanan tetap F = pA.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder dengan luas 0,002 m² memerlukan gaya 12 000 N, sehingga tekanan idealnya 6 MPa; ambang unloading 7 MPa dapat menjadi nilai awal kajian, bukan nilai setel final tanpa pemeriksaan rangkaian. Latihan: hitung tekanan ideal untuk gaya 18 000 N pada luas 0,003 m².</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fungsi dan logika setelan katup, bukan desain internal katup atau prosedur pembongkaran. Pengondisian udara tekan dan unit FRL merupakan cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Ambang unloading menentukan kapan penghematan energi pada subbab C dan D mulai terjadi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyetel unloading di bawah tekanan yang dibutuhkan untuk menyelesaikan gerak pendekatan, sehingga pompa besar terlepas terlalu dini.</p>
  </details>
  <details>
  <summary><h3>C. Penghematan energi selama tahap holding</h3></summary>
  <p><strong>Catatan:</strong> Pada tahap holding, beban dipertahankan tanpa kebutuhan gerak, sehingga aliran pompa besar yang terus dipaksa melawan tekanan dapat menimbulkan rugi daya (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan daya hidraulik yang berguna dari daya yang menjadi panas selama penahanan beban.</p>
  <h4>Poin bahasan</h4><p>Unloading mengurangi tekanan yang harus dilawan oleh pompa besar ketika alirannya dialihkan. Pompa kecil atau mekanisme penahan tetap harus memenuhi kebutuhan kebocoran dan kestabilan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Holding adalah keadaan aktuator mempertahankan posisi atau gaya tanpa langkah kerja yang berarti. Penghematan terjadi jika aliran yang tidak diperlukan tidak terus disalurkan pada tekanan tinggi (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam satuan praktis, daya hidraulik P dalam kW = p dalam MPa dikalikan Q dalam L/min, lalu dibagi 60. Energi selama waktu t ialah E = Pt, dengan t dalam jam bila P dinyatakan dalam kW dan E dalam kWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pompa besar 30 L/min bekerja pada 10 MPa selama 5 menit, daya hidrauliknya 5 kW dan energi idealnya 0,417 kWh; unloading pada tekanan balik 0,5 MPa menurunkan daya alirannya menjadi 0,25 kW. Latihan: hitung selisih energi ideal selama 8 menit pada debit 24 L/min, tekanan sebelum unloading 8 MPa, dan tekanan sesudahnya 0,4 MPa.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengabaikan rugi mekanis, kebocoran, dan perubahan efisiensi pompa. Pembahasan tidak mencakup sifat fluida atau kode kebersihan ISO 4406.</p>
  <h4>Keterkaitan</h4><p>Perbandingan angka daya pada subbab D mengembangkan prinsip energi tahap holding ini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap unloading menghilangkan seluruh konsumsi daya, padahal pompa tetap memerlukan daya untuk mengatasi tekanan balik dan rugi mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan daya terbuang dengan vs tanpa unloading</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan daya harus menggunakan debit serta tekanan pada setiap jalur dan tahap yang sama agar hasil sebelum dan sesudah unloading dapat dinilai secara adil (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya hidraulik dan memperkirakan pengurangan daya akibat unloading.</p>
  <h4>Poin bahasan</h4><p>Daya tanpa unloading dihitung dari tekanan tinggi dikalikan debit pompa besar. Daya setelah unloading dihitung dari tekanan balik aktual pada debit yang dialihkan, bukan diasumsikan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya terbuang adalah daya masukan hidraulik yang tidak menjadi kerja aktuator dan akhirnya terutama berubah menjadi panas. Perhitungan ideal merupakan pembanding, bukan pengganti pengukuran daya poros (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk p dalam MPa dan Q dalam L/min, P = pQ/60 menghasilkan kW; pengurangan daya ideal ialah ΔP = Ptanpa − Pdengan. Jika efisiensi diperhitungkan, daya masukan poros lebih besar daripada daya hidraulik keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Qbesar = 30 L/min, tekanan 12 MPa tanpa unloading memberi 6 kW, sedangkan tekanan balik 0,6 MPa memberi 0,30 kW; pengurangan idealnya 5,70 kW. Latihan: tentukan kedua daya dan pengurangannya untuk Qbesar = 20 L/min, tekanan 9 MPa, dan tekanan balik 0,5 MPa.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya membandingkan daya hidraulik aliran pompa besar pada kondisi yang ditentukan. Penilaian konsumsi listrik menyeluruh memerlukan efisiensi penggerak dan pompa.</p>
  <h4>Keterkaitan</h4><p>Hasil perhitungan membantu memilih manfaat energi yang layak dibandingkan dengan kebutuhan transisi aman pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah membandingkan daya pada debit pompa besar sebelum unloading dengan daya pompa kecil sesudahnya tanpa menyatakan bahwa debit dan jalur yang dibandingkan berubah.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi kejut tekanan saat perpindahan</h3></summary>
  <p><strong>Catatan:</strong> Perubahan mendadak status katup atau aliran dapat menimbulkan lonjakan tekanan, sehingga perpindahan tahap perlu dikendalikan (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi sumber kejut tekanan dan memilih pendekatan mitigasi pada transisi Hi-Lo.</p>
  <h4>Poin bahasan</h4><p>Periksa waktu respons katup, perubahan debit, volume saluran, dan kondisi beban ketika pompa besar dilepas. Mitigasi dapat mencakup transisi bertahap, peredaman yang sesuai, dan verifikasi tekanan puncak dengan alat ukur yang memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Kejut tekanan adalah perubahan tekanan transien akibat perubahan kecepatan aliran atau kondisi batas secara cepat. Nilai puncaknya dapat berbeda dari tekanan tunak (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi awal gelombang tekanan, hubungan Joukowsky dapat ditulis Δp = ρcΔv, dengan ρ dalam kg/m³, c dalam m/s, dan Δv dalam m/s. Gunakan analisis transien terperinci untuk desain final.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ρ = 850 kg/m³, c = 1 000 m/s, dan perubahan kecepatan 0,20 m/s, estimasi kenaikan tekanan ialah 170 000 Pa atau 0,17 MPa. Latihan: hitung estimasi kenaikan tekanan jika perubahan kecepatan 0,35 m/s dengan nilai ρ dan c yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hubungan tersebut adalah estimasi sederhana dan bukan pengganti analisis dinamika rangkaian atau pengujian prototipe. Rincian spesifikasi fluida dan ISO 4406 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Transisi tahap Hi-Lo yang stabil mendukung pengendalian gerak aktuator, sedangkan konsep transien juga relevan bagi perlindungan beban pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyamakan tekanan puncak transien dengan tekanan setel katup unloading dan mengabaikan durasi serta lokasi pengukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sinkronisasi Dua atau Lebih Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis sinkronisasi dua atau lebih silinder dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Kegagalan penyambungan paralel sederhana</h3></summary>
  <p><strong>Catatan:</strong> Silinder yang dipasang paralel dapat bergerak tidak serempak karena beban, gesekan, kebocoran, dan hambatan aliran berbeda (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa pembagian aliran alami tidak menjamin kesamaan langkah.</p>
  <h4>Poin bahasan</h4><p>Aliran cenderung mengikuti cabang dengan hambatan lebih rendah. Selisih gerak dapat bertambah selama langkah dan menimbulkan kemiringan pada mekanisme yang ditopang beberapa silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyambungan paralel sederhana menghubungkan beberapa aktuator ke sumber tekanan dan aliran yang sama tanpa pengendali sinkronisasi khusus. Tekanan cabang dapat serupa, tetapi debit setiap cabang belum tentu sama (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap silinder, laju ideal vi = Qi/Ai; selisih posisi setelah waktu t dapat diperkirakan dari Δx = (v1 − v2)t bila laju dianggap tetap. Hubungan ini tidak memasukkan variasi beban dan kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua silinder berluas 0,002 m² menerima masing-masing 12 L/min dan 10 L/min; laju teoritisnya 0,10 m/s dan 0,083 m/s, sehingga selisih posisi setelah 3 s sekitar 0,050 m. Latihan: hitung selisih posisi setelah 2 s jika debitnya 9 L/min dan 8 L/min serta luas masing-masing 0,0015 m².</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah penyebab ketidaksinkronan pada cabang paralel, bukan rancangan mesin pengangkat atau penilaian struktur. Udara tekan dan unit FRL berada dalam cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Keterbatasan ini menjadi alasan penggunaan penghubung mekanis, pembagi aliran, atau kendali tertutup pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyimpulkan bahwa tekanan cabang yang sama membuat kecepatan silinder sama, padahal kecepatan terutama terkait debit dan luas efektif.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi mekanis dan penghubung kaku</h3></summary>
  <p><strong>Catatan:</strong> Penghubung kaku dapat memaksa beberapa titik bergerak bersama secara geometris, tetapi harus dirancang untuk menerima gaya dan ketidakselarasan pemasangan (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali manfaat serta persyaratan dasar sinkronisasi mekanis.</p>
  <h4>Poin bahasan</h4><p>Rangka, poros, batang penghubung, atau gantry dapat menyatukan gerak beberapa sisi. Kekakuan, kelonggaran sambungan, dan kekuatan struktur memengaruhi akurasi gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisasi mekanis adalah pengendalian kesamaan gerak melalui hubungan fisik antarkomponen. Penghubung kaku membatasi perbedaan posisi, tetapi tidak menghapus beban internal akibat pemasangan yang tidak sejajar (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengungkit sederhana, kesetimbangan momen dinyatakan F1l1 = F2l2; prosedur awal ialah hitung gaya, tentukan lengan momen, lalu periksa beban pada sambungan dan lendutan. Model akhir harus mengikuti geometri aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 8 000 N pada lengan 0,50 m menghasilkan momen 4 000 N·m; lengan keluaran 0,40 m memerlukan gaya ideal 10 000 N. Latihan: hitung gaya keluaran ideal jika gaya masukan 6 000 N bekerja pada lengan 0,30 m dan lengan keluaran 0,45 m.</p>
  <h4>Batas Cakupan</h4><p>Subbab membahas prinsip penghubung dan momen sederhana, bukan perancangan rinci las, baut, atau umur lelah struktur. Karakteristik fluida tidak menjadi bahasan.</p>
  <h4>Keterkaitan</h4><p>Penghubung mekanis dapat mengurangi ketergantungan pada pembagian aliran yang dijelaskan pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap batang penghubung yang tampak kaku tidak mengalami puntiran atau lenturan saat kedua sisi menerima beban berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Katup pembagi aliran (flow divider)</h3></summary>
  <p><strong>Catatan:</strong> Katup pembagi aliran membagi aliran masuk ke cabang dengan rasio tertentu, tetapi akurasi aktual dipengaruhi kondisi kerja dan karakteristik komponen (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pembagian aliran dan menilai implikasinya terhadap laju aktuator.</p>
  <h4>Poin bahasan</h4><p>Pembagi aliran dapat berupa pembagi tetap atau elemen yang mengatur aliran antarcabang. Perbedaan luas silinder berarti debit sama tidak selalu menghasilkan laju yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Flow divider adalah komponen yang membagi aliran masuk menjadi dua atau lebih aliran keluaran dengan rasio yang ditentukan. Sebagian perangkat juga dapat menggabungkan aliran pada arah balik (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rasio aliran r:1 dan debit masuk Qt, Q1 = rQt/(r+1) serta Q2 = Qt/(r+1). Laju masing-masing silinder dihitung dengan vi = Qi/Ai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembagi 1:1 menerima 24 L/min dan memasok dua silinder berluas sama, masing-masing menerima 12 L/min; bila luas tiap silinder 0,002 m², laju teoritis tiap silinder ialah 0,10 m/s. Latihan: tentukan kedua debit keluaran untuk rasio 2:1 dan Qt = 18 L/min.</p>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada prinsip pembagian debit dan pengaruhnya terhadap laju. Pemilihan komponen final memerlukan data akurasi dan rentang operasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Metode ini menawarkan pengendalian aliran yang lebih terarah dibandingkan sambungan paralel sederhana pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memilih rasio debit berdasarkan kesamaan gaya yang diinginkan, bukan berdasarkan luas efektif dan laju langkah yang dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>D. Susunan seri dengan penyesuaian luas piston</h3></summary>
  <p><strong>Catatan:</strong> Susunan seri dapat mengalirkan keluaran satu aktuator ke aktuator berikutnya, tetapi volume dan luas efektif harus cocok agar langkahnya sesuai (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung hubungan volume dan langkah pada rangkaian silinder seri.</p>
  <h4>Poin bahasan</h4><p>Neraca volume menentukan perpindahan ideal antaraktuator, sementara kebocoran dan perubahan sisi kerja menimbulkan penyimpangan. Luas efektif harus memakai luas sisi yang benar, termasuk pengaruh batang piston bila relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian seri adalah susunan ketika aliran keluaran aktuator sebelumnya menjadi aliran masuk aktuator berikutnya. Penyesuaian luas piston mengatur rasio langkah secara geometris (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan volume ideal tetap, A1x1 = A2x2; sehingga x2 = A1x1/A2. Untuk piston berbatang, luas sisi anulus ialah A = π(D² − d²)/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder pertama berluas 0,004 m² menempuh 0,20 m dan memberi volume 0,0008 m³; silinder kedua berluas 0,002 m² secara ideal menempuh 0,40 m. Latihan: hitung langkah silinder kedua jika A1 = 0,003 m², x1 = 0,15 m, dan A2 = 0,0025 m².</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengandaikan perpindahan volume ideal dan tidak mencakup kebocoran internal atau kompresibilitas. Pengendalian mutu fluida bukan cakupan subbab ini.</p>
  <h4>Keterkaitan</h4><p>Rasio luas menjadi dasar untuk memperkirakan perbedaan langkah dan menyusun toleransi pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menggunakan luas penuh piston pada sisi batang, sehingga prediksi volume dan langkah seri menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi tertutup dengan sensor posisi</h3></summary>
  <p><strong>Catatan:</strong> Kendali tertutup membandingkan posisi aktual dengan referensi dan mengoreksi kesalahan melalui pengendali serta elemen aktuasi yang sesuai (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjabarkan alur umpan balik posisi dan menghitung kesalahan sinkronisasi.</p>
  <h4>Poin bahasan</h4><p>Sensor mengukur posisi setiap aktuator, pengendali menghitung selisih, lalu perintah koreksi diberikan ke katup atau penggerak. Batas laju koreksi dan respons sistem harus ditentukan agar gerak tetap stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendali tertutup adalah sistem yang menggunakan keluaran terukur sebagai umpan balik untuk mengurangi selisih terhadap setelan. Kesalahan posisi ialah selisih antara posisi referensi dan posisi terukur (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesalahan posisi ei = xreferensi − xterukur; selisih sinkronisasi dua silinder ialah Δx = |x1 − x2|. Langkah prosedur: ukur, hitung kesalahan, koreksi, lalu verifikasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Referensi bersama 0,250 m, sedangkan posisi dua silinder 0,248 m dan 0,244 m; kesalahan masing-masing 0,002 m dan 0,006 m, dengan selisih antarsilinder 0,004 m. Latihan: hitung kesalahan tiap silinder dan selisih sinkronisasi jika referensi 0,400 m serta posisi 0,397 m dan 0,402 m.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan prinsip umpan balik posisi, bukan pemrograman pengendali tertentu atau keselamatan fungsional sistem. Spesifikasi sensor harus mengikuti kebutuhan akurasi aplikasi.</p>
  <h4>Keterkaitan</h4><p>Hasil pengukuran posisi dapat dibandingkan dengan toleransi penerimaan yang dirumuskan pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mengoreksi posisi berdasarkan satu sensor referensi bersama tanpa memeriksa kalibrasi dan tanda arah sensor pada setiap silinder.</p>
  </details>
  <details>
  <summary><h3>F. Toleransi penyimpangan langkah</h3></summary>
  <p><strong>Catatan:</strong> Toleransi langkah menetapkan penyimpangan posisi yang masih dapat diterima untuk fungsi mekanisme tertentu (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan penyimpangan sebagai nilai absolut atau persentase dan menghubungkannya dengan kriteria penerimaan.</p>
  <h4>Poin bahasan</h4><p>Tetapkan titik ukur, panjang langkah acuan, kondisi beban, dan batas penerimaan sebelum pengujian. Toleransi harus mempertimbangkan kebutuhan proses dan risiko kemiringan struktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyimpangan langkah adalah perbedaan posisi atau jarak tempuh aktual antaraktuator. Toleransi adalah rentang penyimpangan yang diizinkan oleh kebutuhan aplikasi (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyimpangan absolut ialah Δx = |x1 − x2|; penyimpangan persentase ialah δ = 100Δx/L, dengan L sebagai langkah acuan. Terima hasil bila Δx tidak melampaui toleransi yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua silinder berbeda posisi 3 mm pada langkah acuan 600 mm, sehingga penyimpangannya 0,5 persen; nilai ini harus dibandingkan dengan kriteria mesin yang disahkan. Latihan: hitung penyimpangan persentase untuk selisih 4 mm pada langkah acuan 800 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu batas toleransi yang berlaku untuk semua mesin; nilainya harus berasal dari analisis fungsi dan struktur aplikasi. Pembahasan tidak menetapkan standar keselamatan tertentu.</p>
  <h4>Keterkaitan</h4><p>Toleransi menjadi kriteria evaluasi untuk pilihan mekanis, pembagi aliran, susunan seri, dan kendali sensor pada subbab B sampai E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyatakan toleransi hanya sebagai persentase tanpa mencatat panjang langkah acuan, sehingga batas posisi absolut tidak dapat ditafsirkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rangkaian Pengereman dan Counterbalance</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian pengereman dan counterbalance dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Fungsi katup counterbalance pada beban vertikal</h3></summary>
  <p><strong>Catatan:</strong> Katup counterbalance menahan beban yang cenderung turun sendiri dan mengatur pelepasan aliran saat aktuator bergerak turun (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerangkan fungsi penahan beban dan hubungan awal antara gaya beban serta tekanan.</p>
  <h4>Poin bahasan</h4><p>Katup ditempatkan agar tekanan beban membantu membuka aliran secara terkendali melalui sinyal pilot. Penataan katup dan jalur harus mengikuti skema serta petunjuk komponen yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup counterbalance adalah katup pengendali tekanan yang membatasi aliran keluar dari aktuator penahan beban. Fungsinya mencakup pencegahan gerak turun tak terkendali (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan ideal dari beban ialah p = F/A, dengan F dalam N dan A dalam m². Gaya berat dapat diperkirakan dengan F = mg, dengan m dalam kg dan g sekitar 9,81 m/s².</p>
  <h4>Contoh &amp; latihan</h4><p>Massa 500 kg memberi gaya berat sekitar 4 905 N; pada luas efektif 0,002 m², tekanan idealnya sekitar 2,45 MPa. Latihan: hitung tekanan ideal untuk massa 320 kg pada luas efektif 0,0016 m².</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada fungsi katup dan estimasi tekanan beban, bukan rancangan keseluruhan mesin pengangkat. Karakteristik fluida dan kode ISO 4406 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Tekanan beban menjadi acuan awal penyetelan rasio pilot pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memasang katup pada jalur yang tidak mengendalikan aliran keluar sisi pembawa beban, sehingga fungsi penahanannya tidak tercapai.</p>
  </details>
  <details>
  <summary><h3>B. Penyetelan rasio pilot terhadap tekanan beban</h3></summary>
  <p><strong>Catatan:</strong> Rasio pilot memengaruhi tekanan pilot yang diperlukan untuk membuka katup counterbalance, sehingga pemilihannya berkaitan dengan kestabilan gerak dan kemampuan aktuator (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memahami arti rasio pilot dan melakukan estimasi awal tekanan pembukaan.</p>
  <h4>Poin bahasan</h4><p>Rasio yang lebih besar dapat menurunkan kebutuhan tekanan pilot, tetapi respons rangkaian tetap bergantung pada beban, setelan katup, dan susunan jalur. Ikuti prosedur penyetelan pabrikan dengan pengukuran tekanan dan pengamanan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pilot menyatakan perbandingan pengaruh tekanan pilot terhadap tekanan yang bekerja pada elemen katup. Tekanan pembukaan aktual harus diverifikasi dalam kondisi sistem yang ditentukan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi konseptual, tekanan pilot ideal dapat ditulis ppilot ≈ psetel/R, dengan psetel sebagai tekanan acuan katup dan R sebagai rasio pilot. Persamaan ini bukan pengganti data kurva pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan acuan 6 MPa dan rasio pilot 3:1, estimasi sederhana tekanan pilot ialah 2 MPa. Latihan: hitung estimasi tekanan pilot untuk tekanan acuan 7,5 MPa dan rasio 5:1.</p>
  <h4>Batas Cakupan</h4><p>Model hanya menunjukkan pengaruh rasio secara ideal dan mengabaikan gaya pegas, tekanan balik, serta rincian konstruksi. Setelan final wajib mengikuti spesifikasi katup dan prosedur aman.</p>
  <h4>Keterkaitan</h4><p>Setelan yang tepat membantu mengendalikan penurunan beban pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menafsirkan rasio pilot sebagai pengali tekanan beban tanpa memperhatikan definisi rasio pada lembar data katup.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan lonjakan kecepatan saat turun</h3></summary>
  <p><strong>Catatan:</strong> Beban yang membantu gerak turun dapat menarik aktuator lebih cepat daripada suplai aliran, sehingga aliran keluar perlu dikendalikan (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan aliran, luas efektif, dan kecepatan turun serta mengenali perlunya pengendalian.</p>
  <h4>Poin bahasan</h4><p>Katup counterbalance membantu menahan aliran keluar dan mempertahankan tekanan pengendali pada sisi beban. Kecepatan yang berfluktuasi perlu dianalisis bersama perubahan beban, tekanan pilot, dan hambatan jalur.</p>
  <h4>Definisi &amp; notasi</h4><p>Lonjakan kecepatan adalah kenaikan laju gerak yang tidak diinginkan selama penurunan beban. Kondisi ini dapat terjadi ketika beban menggerakkan aktuator lebih cepat daripada aliran terkendali (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan ideal silinder ialah v = Q/A, dengan Q dalam m³/s dan A dalam m². Debit yang dibutuhkan untuk kecepatan sasaran adalah Q = Av.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk luas efektif 0,002 m² dan kecepatan sasaran 0,05 m/s, debit terkendali yang sesuai secara ideal ialah 0,0001 m³/s atau 6 L/min. Latihan: hitung debit sasaran jika luas efektif 0,0015 m² dan kecepatan 0,08 m/s.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan merupakan hubungan kinematis ideal dan tidak memodelkan dinamika beban atau respons katup. Unit FRL dan sistem udara tekan termasuk cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Pengendalian kecepatan selama langkah turun harus dipadukan dengan peredaman akhir langkah pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mengatur debit masuk saja tanpa mengendalikan aliran keluar sisi yang ditarik beban.</p>
  </details>
  <details>
  <summary><h3>D. Peredaman kejut di ujung langkah (cushioning)</h3></summary>
  <p><strong>Catatan:</strong> Cushioning mengurangi kecepatan aktuator menjelang ujung langkah agar energi gerak tidak dihentikan secara mendadak (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan energi gerak dan menjelaskan tujuan perlambatan akhir langkah.</p>
  <h4>Poin bahasan</h4><p>Peredaman dapat menggunakan geometri bantalan pada silinder atau pengendalian eksternal yang sesuai. Penyetelan harus mempertimbangkan massa bergerak, kecepatan mendekat, dan frekuensi siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Cushioning adalah proses memperlambat gerak aktuator sebelum mencapai batas mekanis langkah. Tujuannya mengurangi benturan dan beban puncak pada struktur (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi kinetik translasi ialah Ek = 1/2 mv², dengan m dalam kg dan v dalam m/s. Gaya rata-rata pengereman ideal pada jarak d dapat diperkirakan dari F = Ek/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Massa bergerak 200 kg pada 0,10 m/s memiliki energi kinetik 1 J; jika dihentikan dalam 0,01 m, gaya rata-rata idealnya 100 N. Latihan: hitung energi kinetik dan gaya rata-rata untuk massa 150 kg, kecepatan 0,20 m/s, dan jarak perlambatan 0,015 m.</p>
  <h4>Batas Cakupan</h4><p>Estimasi tidak memasukkan gaya beban penggerak, gesekan, dan perubahan tekanan selama perlambatan. Desain bantalan akhir harus diverifikasi terhadap data aktuator dan kondisi mesin.</p>
  <h4>Keterkaitan</h4><p>Peredaman mengurangi kejut di akhir gerak, sedangkan subbab E membahas penahanan beban ketika terjadi keadaan darurat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memilih jarak bantalan hanya dari panjang langkah tanpa menghitung massa dan kecepatan gerak.</p>
  </details>
  <details>
  <summary><h3>E. Penguncian darurat beban tergantung</h3></summary>
  <p><strong>Catatan:</strong> Beban tergantung memerlukan sarana penahanan yang tetap bekerja saat suplai atau kendali utama terganggu (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan penahanan hidraulik dan penopang mekanis untuk kondisi darurat.</p>
  <h4>Poin bahasan</h4><p>Katup penahan beban dapat membatasi gerak akibat gangguan tekanan, tetapi tidak selalu menggantikan pengunci mekanis yang dirancang untuk keselamatan. Rencana darurat harus menentukan cara mengamankan beban sebelum pemeriksaan atau perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguncian darurat adalah tindakan atau perangkat untuk mencegah gerak beban yang tidak diperintah ketika sistem mengalami gangguan. Penopang mekanis memberikan jalur penahanan fisik yang terpisah dari kendali normal (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya berat nominal dihitung dengan F = mg; untuk faktor rancangan S, gaya rencana sederhana ialah Frencana = SF. Nilai S dan konfigurasi penguncian harus ditentukan melalui standar serta analisis risiko yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban 250 kg memiliki gaya berat sekitar 2 453 N; dengan faktor contoh 2, gaya rencana awal menjadi sekitar 4 905 N, tanpa menyiratkan kelayakan perangkat tertentu. Latihan: hitung gaya berat dan gaya rencana untuk massa 180 kg dengan faktor contoh 2,5.</p>
  <h4>Batas Cakupan</h4><p>Angka faktor hanya ilustrasi hitungan dan bukan nilai desain atau sertifikasi keselamatan. Pemilihan serta validasi pengunci wajib mengikuti standar dan penilaian risiko aplikasi.</p>
  <h4>Keterkaitan</h4><p>Penguncian darurat melengkapi fungsi counterbalance pada subbab A dan pengendalian kecepatan turun pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mengandalkan katup penahan sebagai satu-satunya pengamanan saat orang bekerja di bawah beban yang tergantung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rangkaian Press Hidrolik Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian press hidrolik industri dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Arsitektur siklus press empat tahap</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian membagi satu siklus menjadi turun cepat, pembentukan tekanan, dekompresi, dan balik cepat (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan fungsi aktuator dan katup untuk tiap tahap siklus.</p>
  <h4>Poin bahasan</h4><p>Gunakan urutan tahap, interlok posisi, dan syarat perpindahan tahap; kosakata: siklus, ram, interlok, dan posisi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus adalah urutan gerak press dari posisi awal hingga kembali ke posisi awal. Ram adalah bagian bergerak yang menekan benda kerja (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu siklus total t_s = t_turun + t_tekan + t_dekompresi + t_balik; tetapkan perpindahan tahap berdasarkan posisi dan tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika empat tahap berlangsung 1,8 s, 2,4 s, 0,6 s, dan 1,5 s, waktu siklusnya 6,3 s. Latihan: hitung waktu siklus bila durasi tahap berturut-turut 2,0 s, 3,1 s, 0,7 s, dan 1,6 s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup urutan rangkaian press dan logika perpindahan tahap, bukan sifat fluida atau klasifikasi kebersihan ISO 4406 yang dibahas di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Arsitektur ini menjadi kerangka bagi pengaturan pre-fill, tekanan penuh, dekompresi, dan balik cepat pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menganggap semua tahap cukup dikendalikan oleh satu sakelar tekanan tanpa syarat posisi ram.</p>
  </details>
  <details>
  <summary><h3>B. Katup pre-fill untuk langkah turun cepat</h3></summary>
  <p><strong>Catatan:</strong> Katup pre-fill memungkinkan silinder menerima aliran besar dari tangki saat ram turun cepat (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan fungsi katup pre-fill dan menentukan kebutuhan aliran langkah cepat.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pre-fill, aliran gravitasi, katup poppet, dan langkah cepat; pastikan katup membuka pada kondisi turun dan menutup sebelum tekanan kerja penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup pre-fill adalah katup berkapasitas besar yang menghubungkan sisi silinder dengan tangki untuk memenuhi kebutuhan aliran saat langkah cepat (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju aliran Q = A v; periksa kapasitas katup terhadap aliran yang dibutuhkan dan gunakan logika penutupan berdasarkan posisi atau tekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder berluas 0,020 m² bergerak 0,15 m/s memerlukan Q = 0,0030 m³/s atau 180 L/min. Latihan: hitung aliran dalam L/min untuk luas 0,018 m² dan kecepatan 0,12 m/s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada fungsi hidraulik katup pre-fill, bukan perancangan tangki rinci atau spesifikasi kebersihan fluida Buku 07.</p>
  <h4>Keterkaitan</h4><p>Katup pre-fill memasok tahap turun cepat dalam arsitektur siklus dan harus beralih sebelum tahap pembentukan tekanan penuh.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah memilih katup hanya dari ukuran port tanpa memeriksa kapasitas aliran pada kecepatan ram sasaran.</p>
  </details>
  <details>
  <summary><h3>C. Tahap pembentukan tekanan penuh</h3></summary>
  <p><strong>Catatan:</strong> Pada tahap ini suplai aliran diarahkan untuk membangun tekanan kerja dan menghasilkan gaya pembentukan (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan tekanan, luas efektif, dan gaya tekan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tekanan kerja, luas efektif, gaya tekan, dan relief; naikkan tekanan sesuai kebutuhan proses serta pertahankan batas aman komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan penuh adalah kondisi operasi saat silinder menghasilkan gaya yang dibutuhkan untuk membentuk benda kerja (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya F = pA; daya hidraulik dalam kW dapat diperkirakan dengan P = pQ/600 bila p dalam bar dan Q dalam L/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan 18 MPa pada luas efektif 0,025 m² menghasilkan gaya 450 kN. Latihan: hitung gaya pada tekanan 16 MPa dan luas efektif 0,030 m².</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup hubungan tekanan dan gaya pada silinder, bukan analisis kekuatan rangka press atau pemilihan material cetakan.</p>
  <h4>Keterkaitan</h4><p>Tahap ini mengikuti penutupan pre-fill dan mendahului dekompresi yang mengurangi energi tekanan tersimpan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menghitung gaya dengan luas batang, bukan luas efektif sisi piston yang sedang diberi tekanan.</p>
  </details>
  <details>
  <summary><h3>D. Tahap dekompresi halus sebelum membuka</h3></summary>
  <p><strong>Catatan:</strong> Dekom­presi bertahap mengurangi tekanan terperangkap sebelum katup balik cepat dibuka (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun pelepasan tekanan bertahap untuk mengurangi kejutan saat pembukaan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tekanan terperangkap, pelambatan, dekompresi, dan kejutan hidraulik; kendalikan laju pelepasan dengan orifis atau katup proporsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekompresi adalah penurunan tekanan terkendali pada ruang silinder setelah gaya pembentukan selesai (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prosedur bertahap: tahan ram, buka jalur dekompresi terbatas, verifikasi tekanan turun, lalu izinkan pembukaan; estimasi laju aliran tetap memakai Q = Av.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan tekanan dari 20 MPa menjadi 2 MPa selama 0,8 s memberi laju penurunan rata-rata 22,5 MPa/s. Latihan: hitung laju rata-rata bila tekanan turun dari 16 MPa ke 1 MPa dalam 1,0 s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan hanya mencakup urutan dan kendali pelepasan tekanan pada press, bukan perhitungan transien rinci jaringan pipa.</p>
  <h4>Keterkaitan</h4><p>Tahap dekompresi harus selesai sebelum rangkaian mengaktifkan balik cepat agar beban tekanan tidak berpindah mendadak.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah membuka katup balik cepat sebelum tekanan ruang kerja turun ke ambang aman.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan balik cepat (fast return)</h3></summary>
  <p><strong>Catatan:</strong> Balik cepat mengembalikan ram ke posisi awal dengan mengarahkan aliran ke sisi silinder yang sesuai (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung aliran balik dan menetapkan interlok akhir langkah.</p>
  <h4>Poin bahasan</h4><p>Kosakata: balik cepat, sisi batang, sisi kepala, dan sakelar batas; pastikan kecepatan balik tidak melampaui batas mekanis mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Balik cepat adalah gerak ram menuju posisi awal dengan kecepatan tinggi setelah proses pembentukan dan dekompresi selesai (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan v = Q/A; untuk sisi batang gunakan luas anulus A_a = A_piston − A_batang.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran 120 L/min pada luas anulus 0,010 m² menghasilkan kecepatan 0,20 m/s. Latihan: tentukan kecepatan balik jika aliran 90 L/min dan luas anulus 0,0075 m².</p>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada rangkaian balik dan kecepatan ram, bukan sistem keselamatan mesin secara keseluruhan atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Balik cepat menutup siklus empat tahap dan menyediakan posisi awal bagi siklus berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah memakai luas penuh piston untuk menghitung kecepatan pada sisi batang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rangkaian Bending dan Pembentukan Pelat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian bending dan pembentukan pelat dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Kebutuhan gaya dan presisi sudut tekuk</h3></summary>
  <p><strong>Catatan:</strong> Gaya tekuk dipengaruhi geometri alat, panjang tekuk, ketebalan, dan sifat material (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat estimasi awal gaya dan mengaitkannya dengan kendali sudut.</p>
  <h4>Poin bahasan</h4><p>Kosakata: panjang tekuk, bukaan V, sudut tekuk, dan gaya nominal; gunakan data proses tervalidasi untuk penentuan gaya produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya tekuk adalah beban yang diperlukan untuk membentuk pelat pada geometri perkakas dan kondisi proses tertentu (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi awal, gaya berbanding lurus dengan panjang dan kuadrat ketebalan serta berbanding terbalik dengan bukaan V; verifikasi dengan tabel perkakas pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tabel proses memberi 35 kN/m dan panjang tekuk 1,2 m, gaya estimasi ialah 42 kN. Latihan: hitung gaya untuk 28 kN/m pada panjang 1,5 m.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup estimasi gaya dan sasaran sudut, bukan pengujian sifat material atau standar mutu pelat.</p>
  <h4>Keterkaitan</h4><p>Beban tekuk yang diperkirakan menjadi masukan bagi sinkronisasi ram dan kompensasi lenturan rangka.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah memakai panjang benda kerja sebagai panjang tekuk aktif meskipun hanya sebagian pelat berada di antara perkakas.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi sisi kiri-kanan ram (Y1/Y2)</h3></summary>
  <p><strong>Catatan:</strong> Kendali Y1/Y2 membandingkan posisi kedua sisi ram dan mengoreksi ketidakselarasan selama gerak (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan umpan balik posisi untuk menjaga ram tetap sejajar.</p>
  <h4>Poin bahasan</h4><p>Kosakata: Y1, Y2, selisih posisi, dan koreksi sinkron; tetapkan batas selisih serta respons koreksi berdasarkan spesifikasi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisasi ram adalah pengendalian gerak dua sisi agar perbedaan posisi tetap dalam toleransi yang ditentukan (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih posisi Δy = Y1 − Y2; koreksi dilakukan bila nilai mutlak Δy melampaui batas kendali yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Y1 = 42,18 mm dan Y2 = 42,10 mm, selisihnya 0,08 mm. Latihan: hitung Δy untuk Y1 = 58,32 mm dan Y2 = 58,21 mm.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup prinsip kendali posisi dua sisi, bukan penyetelan sensor tertentu atau prosedur kalibrasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Sinkronisasi menjaga keseragaman gerak ketika ram mendekati pelat dan beroperasi pada tahap kontak lambat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah mengoreksi selisih posisi hanya pada akhir langkah sehingga kemiringan ram selama pembebanan tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian langkah lambat saat kontak pelat</h3></summary>
  <p><strong>Catatan:</strong> Peralihan ke gerak lambat di dekat titik kontak membantu mengurangi benturan dan memperbaiki kendali proses (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan pemicu perubahan kecepatan berdasarkan posisi ram.</p>
  <h4>Poin bahasan</h4><p>Kosakata: titik kontak, kecepatan pendekatan, langkah kerja, dan zona perlambatan; gunakan sensor posisi dan batas kecepatan yang tervalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah lambat adalah gerak ram berkecepatan rendah pada wilayah mendekati atau menyentuh benda kerja (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan v = Q/A untuk memperkirakan kecepatan; ubah perintah aliran dari Q_cepat ke Q_lambat saat posisi memasuki zona kontak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada luas efektif 0,012 m² dan aliran 36 L/min, kecepatan ram sekitar 0,050 m/s. Latihan: hitung kecepatan untuk aliran 24 L/min pada luas 0,010 m².</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup pengaturan kecepatan hidraulik dekat kontak, bukan persyaratan keselamatan operasi dua tangan atau desain pelindung.</p>
  <h4>Keterkaitan</h4><p>Langkah lambat bekerja bersama sinkronisasi Y1/Y2 untuk mendekatkan ram secara terkendali sebelum pembentukan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menentukan titik perlambatan hanya dari waktu, tanpa memperhitungkan perubahan posisi akibat variasi laju gerak.</p>
  </details>
  <details>
  <summary><h3>D. Mitigasi lenturan rangka (crowning)</h3></summary>
  <p><strong>Catatan:</strong> Crowning mengompensasi defleksi meja atau ram agar distribusi sudut tekuk lebih seragam sepanjang benda kerja (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan tujuan crowning dan membaca koreksi berdasarkan hasil tekuk.</p>
  <h4>Poin bahasan</h4><p>Kosakata: defleksi, crowning, kelengkungan, dan keseragaman sudut; sesuaikan kompensasi berdasarkan pengukuran benda uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Crowning adalah kompensasi bentuk atau posisi yang mengurangi pengaruh lenturan elastis rangka dan perkakas (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat galat sudut sepanjang benda kerja sebagai Δθ = θ_tengah − θ_ujung; gunakan tren pengukuran untuk memilih koreksi crowning.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sudut tengah 91,2° dan sudut ujung 90,4°, perbedaan terukur 0,8°. Latihan: hitung Δθ bila sudut tengah 89,7° dan sudut ujung 90,1°.</p>
  <h4>Batas Cakupan</h4><p>Bahasan membahas prinsip kompensasi lenturan dan pengukuran sudut, bukan analisis elemen hingga rangka atau desain struktur mesin.</p>
  <h4>Keterkaitan</h4><p>Crowning memperbaiki keseragaman hasil setelah gaya dan gerak tekuk dikendalikan pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menaikkan crowning berdasarkan satu pengukuran di tengah tanpa membandingkan sudut pada beberapa posisi sepanjang tekukan.</p>
  </details>
  <details>
  <summary><h3>E. Pemulihan pegas balik material</h3></summary>
  <p><strong>Catatan:</strong> Pegas balik membuat sudut akhir berbeda dari sudut saat beban masih diterapkan (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengukur dan mengompensasi perubahan sudut setelah pelepasan beban.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pegas balik, sudut berbeban, sudut bebas, dan kompensasi sudut; tentukan koreksi dari uji material dan geometri aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Pegas balik adalah perubahan elastis bentuk benda kerja setelah gaya pembentukan dilepas (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pegas balik sudut Δθ = θ_bebas − θ_berbeban; koreksi proses awal dapat memakai sudut tekan sasaran = sudut akhir sasaran − Δθ.</p>
  <h4>Contoh &amp; latihan</h4><p>Sudut berbeban 88,0° dan sudut bebas 90,5° memberi pegas balik 2,5°. Latihan: hitung kompensasi jika sudut bebas 92,0° dan sudut berbeban 89,0°.</p>
  <h4>Batas Cakupan</h4><p>Bahasan terbatas pada pengukuran dan koreksi sudut tekuk, bukan pemodelan plastis material atau sertifikasi sifat material.</p>
  <h4>Keterkaitan</h4><p>Kompensasi pegas balik menjadi penyetelan akhir setelah gaya, sinkronisasi, gerak lambat, dan crowning ditetapkan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menerapkan koreksi pegas balik yang sama pada semua ketebalan dan jenis material tanpa uji benda kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Rangkaian Clamping Injection Molding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis rangkaian clamping injection molding dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Tahap penutupan cepat cetakan</h3></summary>
  <p><strong>Catatan:</strong> Penutupan cepat memindahkan cetakan menuju titik dekat sebelum tahap perlambatan dan penguncian (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan tahap gerak penutupan dan menghitung kebutuhan aliran.</p>
  <h4>Poin bahasan</h4><p>Kosakata: unit clamping, platen, gerak cepat, dan titik perlambatan; batasi kecepatan tinggi pada zona bebas hambatan yang telah divalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutupan cepat adalah gerak awal platen untuk mengurangi waktu menuju posisi dekat cetakan (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = Av; untuk luas efektif 0,008 m² dan sasaran kecepatan 0,10 m/s, tentukan aliran sebelum memilih kapasitas katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran yang diperlukan pada kondisi tersebut adalah 0,0008 m³/s atau 48 L/min. Latihan: hitung aliran untuk luas 0,006 m² dan kecepatan 0,12 m/s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup gerak clamping cetakan, bukan kendali udara tekan atau unit FRL yang dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Penutupan cepat harus beralih ke proteksi tekanan rendah sebelum permukaan cetakan bertemu.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah mempertahankan kecepatan tinggi sampai cetakan bersentuhan sehingga risiko benturan meningkat.</p>
  </details>
  <details>
  <summary><h3>B. Proteksi cetakan tekanan rendah</h3></summary>
  <p><strong>Catatan:</strong> Tahap tekanan rendah mendeteksi hambatan atau benda asing sebelum gaya penguncian tinggi diterapkan (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan wilayah proteksi dan mengenali respons terhadap hambatan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: proteksi cetakan, ambang tekanan, posisi dekat, dan pembalikan; tetapkan jendela posisi serta tekanan dari uji cetakan yang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Proteksi cetakan tekanan rendah adalah gerak penutupan terbatas yang menghentikan atau membalikkan gerak bila hambatan terdeteksi (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya penjepit F = pA; prosedurnya membandingkan tekanan atau gaya terukur dengan ambang pada jendela posisi proteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan 2 MPa pada luas efektif 0,015 m² menghasilkan gaya 30 kN. Latihan: hitung gaya pada 1,5 MPa dan luas efektif 0,020 m².</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup logika hidraulik proteksi cetakan, bukan penentuan standar keselamatan mesin atau analisis kerusakan cetakan.</p>
  <h4>Keterkaitan</h4><p>Proteksi tekanan rendah berada setelah penutupan cepat dan sebelum penguncian tonase tinggi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menetapkan ambang proteksi terlalu tinggi sehingga hambatan kecil tidak memicu penghentian.</p>
  </details>
  <details>
  <summary><h3>C. Penguncian tonase tinggi selama injeksi</h3></summary>
  <p><strong>Catatan:</strong> Penguncian tonase tinggi menahan cetakan tertutup untuk melawan gaya pemisah selama injeksi (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan tekanan clamping, luas piston, dan gaya penjepit.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tonase clamping, gaya pemisah, tekanan tahan, dan kebocoran cetakan; verifikasi gaya berdasarkan luas efektif dan kebutuhan proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Tonase tinggi adalah gaya penjepit yang dipertahankan agar cetakan tidak terbuka akibat tekanan material selama injeksi (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>F = pA; gaya penjepit harus dibandingkan dengan gaya pemisah proses dan batas rancangan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan 14 MPa pada luas efektif 0,040 m² menghasilkan gaya 560 kN. Latihan: hitung gaya untuk tekanan 12 MPa dan luas 0,050 m².</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup gaya penguncian hidraulik, bukan pengaturan suhu lelehan, tekanan injeksi, atau sifat material cetakan.</p>
  <h4>Keterkaitan</h4><p>Penguncian tinggi hanya diizinkan setelah proteksi tekanan rendah menyatakan cetakan tertutup tanpa hambatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menyamakan tekanan hidraulik dengan tonase tanpa mengalikan luas efektif silinder clamping.</p>
  </details>
  <details>
  <summary><h3>D. Pembukaan bertahap dan ejeksi produk</h3></summary>
  <p><strong>Catatan:</strong> Pembukaan bertahap memberi jarak awal terkendali sebelum pembukaan penuh dan gerak ejektor (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan pembukaan dan ejeksi tanpa tumpang tindih gerak.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pembukaan awal, pembukaan penuh, ejektor, dan interlok; izinkan ejeksi hanya setelah posisi buka aman terkonfirmasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ejeksi adalah gerak mekanis yang mendorong produk keluar dari cetakan setelah cetakan terbuka (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prosedur berurutan: lepaskan gaya clamping, buka ke posisi antara, buka penuh, lalu aktifkan ejektor; kecepatan tiap tahap dapat dihitung dengan v = Q/A.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika langkah buka 0,30 m ditempuh dalam 1,5 s, kecepatan rata-rata 0,20 m/s. Latihan: hitung kecepatan untuk langkah 0,24 m dalam 1,2 s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup urutan hidraulik pembukaan dan ejeksi, bukan rancangan geometri mekanisme pelepas produk.</p>
  <h4>Keterkaitan</h4><p>Pembukaan bertahap mengikuti pelepasan tonase tinggi dan menyediakan kondisi awal untuk siklus clamping berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah mengaktifkan ejektor sebelum sensor posisi buka memastikan ruang geraknya tersedia.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi energi dengan pompa servo</h3></summary>
  <p><strong>Catatan:</strong> Pompa servo menyesuaikan keluaran terhadap kebutuhan siklus sehingga mengurangi aliran berlebih saat jeda (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan daya masukan hidraulik pada dua kondisi operasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pompa servo, aliran sesuai permintaan, tekanan siaga, dan daya; ukur daya pada profil siklus yang mewakili produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pompa servo adalah unit pompa yang kecepatannya dikendalikan motor servo untuk mengikuti permintaan aliran dan tekanan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya hidraulik dalam kW diperkirakan dengan P = pQ/600 untuk p dalam bar dan Q dalam L/min; energi siklus E = P t.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 bar dan 30 L/min, daya hidraulik sekitar 5 kW. Latihan: hitung daya pada 80 bar dan 45 L/min.</p>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada pengaruh kendali pompa terhadap daya hidraulik, bukan perancangan penggerak listrik atau audit energi seluruh pabrik.</p>
  <h4>Keterkaitan</h4><p>Pompa servo memasok kebutuhan aliran berbeda pada penutupan cepat, proteksi, penguncian, dan pembukaan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah menyimpulkan penghematan energi dari daya puncak saja tanpa mengukur durasi dan jeda tiap tahap siklus.</p>
  </details>
  <details>
  <summary><h3>F. Validasi ulang waktu siklus</h3></summary>
  <p><strong>Catatan:</strong> Validasi ulang memastikan perubahan setelan atau komponen tidak merusak waktu dan urutan clamping (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu siklus terukur dan memeriksa konsistensi antar tahap.</p>
  <h4>Poin bahasan</h4><p>Kosakata: waktu siklus, waktu tinggal, variasi, dan validasi; catat durasi tiap tahap dari beberapa siklus produksi yang representatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi ulang waktu siklus adalah pemeriksaan kembali durasi dan urutan operasi setelah perubahan setelan atau rangkaian (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu siklus total t_s = jumlah durasi semua tahap; variasi relatif = (t_maks − t_min)/t_rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Durasi 0,8 s, 1,1 s, 2,5 s, 0,7 s, dan 1,4 s menghasilkan total 6,5 s. Latihan: hitung waktu total bila lima tahap berlangsung 0,9 s, 1,2 s, 2,2 s, 0,8 s, dan 1,3 s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup pencatatan dan perhitungan waktu siklus clamping, bukan validasi mutu produk atau karakteristik kebersihan fluida Buku 07.</p>
  <h4>Keterkaitan</h4><p>Validasi menggabungkan hasil pengaturan seluruh subbab dan menjadi pemeriksaan sebelum rangkaian dipakai kembali pada produksi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah melaporkan waktu siklus dari satu pengamatan tanpa memisahkan waktu tinggal injeksi dari durasi gerak clamping.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Neraca Panas dan Pemilihan Oil Cooler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis neraca panas dan pemilihan oil cooler dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Sumber rugi daya pada katup dan kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Neraca panas menghubungkan daya hidraulik yang hilang dengan energi yang berubah menjadi panas; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan rugi daya katup dan kebocoran dalam kW.</p>
  <h4>Poin bahasan</h4><p>Kosakata: rugi tekanan, kebocoran internal, daya hidraulik, dan daya termal; rugi katup dihitung dari daya aliran yang melintasinya, sedangkan rugi kebocoran dihitung dari tekanan kali laju bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi daya hidraulik adalah hasil kali beda tekanan dan laju aliran volumetrik yang terkait; daya itu menjadi beban panas bila tidak berubah menjadi kerja berguna (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P_rugi = ΔpQ/600 untuk Δp dalam bar dan Q dalam L/menit; untuk kebocoran gunakan P_bocor = ΔpQ_bocor/600.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Δp 20 bar dan Q 30 L/menit, P_rugi = 1,00 kW; Latihan: hitung rugi daya pada Δp 15 bar dan Q 24 L/menit.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya rugi daya katup dan kebocoran pada rangkaian hidraulik; sifat fluida dan klasifikasi kebersihan ISO 4406 dibahas di Buku 07, sedangkan udara tekan dan FRL dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Nilai rugi daya menjadi masukan neraca panas Bab 13B dan membantu mengenali sumber panas sebelum pemilihan pendingin.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum yang khas ialah mengalikan tekanan suplai dengan seluruh laju pompa saat rugi hanya terjadi pada cabang bocor, sehingga beban panas terhitung terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan laju panas terbuang (kW)</h3></summary>
  <p><strong>Catatan:</strong> Beban pendinginan ditentukan dari neraca energi pada kondisi operasi yang ditetapkan; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun laju panas yang perlu dibuang dari masukan daya dan kerja berguna.</p>
  <h4>Poin bahasan</h4><p>Kosakata: laju panas, daya masuk, kerja berguna, efisiensi, dan faktor beban; prosedurnya adalah menjumlahkan rugi daya komponen pada kondisi kerja, lalu menetapkan kapasitas pendingin dengan margin desain yang terdokumentasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju panas terbuang adalah energi termal yang harus dipindahkan per satuan waktu agar suhu sistem berada pada rentang desain (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P_panas = P_masuk − P_berguna dalam kW; bila efisiensi total η diketahui, pendekatan rugi ialah P_panas = P_masuk(1 − η).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P_masuk 12 kW dan P_berguna 9 kW, beban panas adalah 3 kW; Latihan: hitung beban panas jika daya masuk 8,5 kW dan daya berguna 6,8 kW.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini mencakup neraca daya keadaan operasi, bukan penetapan sifat fluida atau prosedur pengujian laboratorium; acuan kebersihan fluida tetap berada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Beban hasil neraca dipakai untuk memilih teknologi pendingin pada Bab 13C dan memperkirakan perubahan suhu reservoir pada Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memakai daya nominal motor sebagai panas tanpa mengurangkan daya yang benar-benar menjadi kerja berguna.</p>
  </details>
  <details>
  <summary><h3>C. Pendingin udara (air-blast) vs air (shell-tube)</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan penukar panas perlu mempertimbangkan kondisi lingkungan dan layanan yang tersedia; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan pendingin udara dan pendingin air secara termal serta operasional.</p>
  <h4>Poin bahasan</h4><p>Kosakata: air-blast, shell-tube, beda suhu, kapasitas panas, dan faktor pengotoran; prosedurnya ialah menghitung beban, memeriksa suhu masuk media pendingin, lalu memverifikasi kapasitas pada kondisi desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Air-blast memindahkan panas ke udara dengan kipas, sedangkan shell-tube memindahkan panas antara fluida sistem dan air melalui permukaan tabung (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Q_panas = ṁc_pΔT dalam kW setelah satuan dikonversi konsisten; untuk kapasitas berbasis koefisien gunakan Q_panas = UAΔT_lm.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban 2,4 kW dan air pendingin mengalir 0,10 kg/s dengan c_p 4,18 kJ/(kg·K), kenaikan suhu air sekitar 5,74 K; Latihan: tentukan kenaikan suhu untuk beban 1,8 kW pada laju massa 0,075 kg/s.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada pemindahan panas dan pemilihan media pendingin; tidak mencakup spesifikasi kualitas air, perawatan kimia, atau sifat fluida hidraulik yang menjadi cakupan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Kapasitas pendingin terpilih harus memenuhi beban Bab 13B dan dapat dipadukan dengan kontrol suhu Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memilih pendingin udara berdasarkan suhu udara rata-rata tahunan, bukan suhu udara masuk maksimum yang diperkirakan saat operasi.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas panas reservoir sebagai buffer termal</h3></summary>
  <p><strong>Catatan:</strong> Reservoir meredam perubahan suhu sementara, tetapi bukan pengganti pendingin untuk beban panas berkelanjutan; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan waktu kenaikan suhu reservoir akibat beban panas tertentu.</p>
  <h4>Poin bahasan</h4><p>Kosakata: kapasitas panas, massa termal, buffer, suhu awal, dan suhu batas; prosedurnya adalah menghitung energi tersimpan selama interval operasi lalu membandingkannya dengan kapasitas panas sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Buffer termal adalah kemampuan massa fluida dan komponen reservoir menyerap energi sebelum suhu mencapai batas yang ditentukan (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan E = mc_pΔT dan t = E/P_panas; untuk fluida reservoir, massa m dapat diperkirakan dari volume kali massa jenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Reservoir berisi 80 L fluida bermassa jenis 850 kg/m³ dengan c_p 1,9 kJ/(kg·K) menyerap sekitar 2,07 MJ untuk kenaikan 16 K; Latihan: hitung energi untuk 60 L dengan massa jenis 900 kg/m³, c_p 2,0 kJ/(kg·K), dan kenaikan 12 K.</p>
  <h4>Batas Cakupan</h4><p>Model ini memperkirakan penyimpanan panas sesaat dan mengabaikan geometri aliran serta kehilangan ke lingkungan; ketentuan sifat fluida tidak menggantikan pembahasan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Kapasitas buffer membantu menentukan durasi sebelum pendingin Bab 13C harus membuang panas dan mendukung setelan kontrol Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menghitung massa termal hanya dari volume nominal tangki, padahal volume fluida aktual dapat lebih kecil.</p>
  </details>
  <details>
  <summary><h3>E. Kontrol termostatik suhu 45–55 °C</h3></summary>
  <p><strong>Catatan:</strong> Titik kendali perlu mencegah siklus hidup-mati yang terlalu rapat dan menjaga suhu dalam rentang rancangan; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan logika kendali termostatik dengan titik hidup dan mati yang jelas.</p>
  <h4>Poin bahasan</h4><p>Kosakata: termostat, histeresis, titik hidup, titik mati, dan sensor; prosedurnya adalah menetapkan ambang, memeriksa lokasi sensor, lalu menguji respons pada kenaikan dan penurunan suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis adalah selisih suhu antara ambang pengaktifan dan penonaktifan yang mengurangi pergantian kendali berulang (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh logika: aktifkan pendingin saat T mencapai 55 °C dan nonaktifkan saat T turun ke 48 °C; rentang kendali harus tetap dalam sasaran rancangan 45–55 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan setelan hidup 55 °C dan mati 48 °C, histeresis adalah 7 K; Latihan: tentukan histeresis bila pendingin aktif pada 54 °C dan mati pada 47 °C.</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya logika pengendalian suhu reservoir dan pendingin; pemilihan sensor keselamatan khusus serta sifat fluida berada di luar bagian ini.</p>
  <h4>Keterkaitan</h4><p>Kendali termostatik mengoperasikan pendingin yang dipilih pada Bab 13C dan memanfaatkan buffer reservoir Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menempatkan sensor tepat pada aliran balik panas sehingga pembacaan lokal memicu pendingin sebelum suhu reservoir representatif tercapai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Akumulator sebagai Suplemen Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis akumulator sebagai suplemen energi dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Fungsi akumulator kandung kemih pada siklus puncak</h3></summary>
  <p><strong>Catatan:</strong> Akumulator dapat menyimpan energi hidraulik untuk memenuhi permintaan aliran singkat yang melampaui keluaran pompa; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan peran akumulator kandung kemih pada siklus beban puncak.</p>
  <h4>Poin bahasan</h4><p>Kosakata: kandung kemih, pratekan, volume kerja, pengisian, dan pelepasan; prosedurnya adalah membandingkan kebutuhan aliran puncak dengan keluaran pompa, lalu menghitung volume yang harus disuplai akumulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulator kandung kemih menyimpan energi dengan memampatkan gas nitrogen ketika fluida masuk dan mengembalikannya saat tekanan sistem turun (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Volume fluida yang disuplai adalah ΔV = Q_kebutuhanΔt bila Q dalam m³/s dan waktu dalam s; tekanan kerja harus tetap dalam batas komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebutuhan tambahan 12 L/menit selama 8 s memerlukan sekitar 1,60 L fluida; Latihan: hitung volume tambahan untuk 9 L/menit selama 10 s.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membahas fungsi siklus puncak, bukan prosedur pengisian nitrogen atau sertifikasi bejana tekan; persyaratan keselamatan dibahas pada Bab 14E.</p>
  <h4>Keterkaitan</h4><p>Volume kebutuhan puncak menjadi masukan perhitungan gas pratekan Bab 14B dan rancangan peredaman Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyamakan volume geometris akumulator dengan volume fluida yang tersedia selama siklus.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan volume gas pratekan (N2)</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan pratekan harus menggunakan tekanan absolut dan rentang tekanan operasi yang sesuai; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan volume gas dan volume fluida yang dapat digunakan pada siklus.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tekanan absolut, tekanan pratekan, indeks politropik, volume gas, dan rasio kompresi; prosedurnya adalah mengubah tekanan ukur menjadi absolut, menerapkan hubungan gas, lalu memeriksa batas pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pratekan adalah tekanan nitrogen sebelum fluida memasuki akumulator; tekanan absolut mencakup tekanan atmosfer (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan p₁V₁ⁿ = p₂V₂ⁿ dengan tekanan absolut dan n sesuai asumsi proses; volume fluida antara dua keadaan ialah selisih volume gas pada keadaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresi isotermal dari 6 L pada 8 bar absolut ke 24 bar absolut, volume akhir gas adalah 2 L; Latihan: hitung volume akhir dari 5 L pada 10 bar absolut ke 25 bar absolut dengan n = 1.</p>
  <h4>Batas Cakupan</h4><p>Contoh bersifat perhitungan ideal dan tidak menetapkan nilai pratekan produk; nitrogen, prosedur pengisian, dan batas pabrikan harus mengikuti dokumentasi peralatan.</p>
  <h4>Keterkaitan</h4><p>Volume fluida yang tersedia harus mencukupi kebutuhan siklus Bab 14A dan menjadi dasar penilaian respons tekanan Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memasukkan tekanan ukur langsung ke persamaan gas, sehingga rasio kompresi tidak mewakili keadaan absolut.</p>
  </details>
  <details>
  <summary><h3>C. Peredaman denyut pompa dan water hammer</h3></summary>
  <p><strong>Catatan:</strong> Akumulator dapat mengurangi variasi tekanan, tetapi penempatan dan sambungan memengaruhi respons peredaman; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kebutuhan peredaman dan memperkirakan perubahan tekanan akibat aliran transien.</p>
  <h4>Poin bahasan</h4><p>Kosakata: denyut, transien, water hammer, impedansi, dan peredam; prosedurnya adalah mengenali sumber perubahan aliran, mengukur tekanan puncak, lalu menilai lokasi akumulator dan responsnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Water hammer adalah lonjakan tekanan transien akibat perubahan kecepatan aliran yang cepat dalam saluran (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan Joukowsky ialah Δp = ρaΔv dengan ρ massa jenis, a kecepatan rambat gelombang, dan Δv perubahan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ρ 850 kg/m³, a 900 m/s, dan Δv 0,20 m/s, perkiraan lonjakan tekanan adalah 153 kPa; Latihan: hitung lonjakan untuk ρ 900 kg/m³, a 1.000 m/s, dan Δv 0,12 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini menyederhanakan geometri, elastisitas, dan gesekan saluran; desain final perlu memeriksa kondisi instalasi dan batas tekanan komponen.</p>
  <h4>Keterkaitan</h4><p>Kebutuhan volume dari Bab 14A dan kondisi gas Bab 14B memengaruhi seberapa efektif akumulator meredam denyut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap akumulator tetap efektif untuk semua frekuensi denyut tanpa memeriksa panjang saluran dan letak sambungan.</p>
  </details>
  <details>
  <summary><h3>D. Blok isolasi dan pelepasan tekanan darurat</h3></summary>
  <p><strong>Catatan:</strong> Isolasi harus memungkinkan akumulator dipisahkan dan tekanan tersimpan dilepas dengan cara terkendali; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan urutan isolasi aman dan fungsi jalur pelepas tekanan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: blok isolasi, katup buang, tekanan terperangkap, posisi aman, dan verifikasi nol energi; prosedurnya adalah menghentikan sumber, mengisolasi akumulator, membuka jalur pelepas yang ditentukan, lalu memverifikasi tidak ada tekanan tersisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok isolasi memisahkan akumulator dari rangkaian, sedangkan jalur pelepas mengalirkan tekanan tersimpan ke lokasi yang dirancang aman (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi tersimpan dapat diperkirakan dari kerja pemampatan gas; untuk pendekatan isotermal, W = p₁V₁ ln(p₂/p₁), dengan tekanan absolut dan satuan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pendekatan ideal, p₁ 0,60 MPa absolut, p₂ 1,20 MPa absolut, dan V₁ 0,010 m³ memberi W sekitar 4,16 kJ; Latihan: hitung W untuk p₁ 0,50 MPa, p₂ 1,00 MPa, dan V₁ 0,008 m³.</p>
  <h4>Batas Cakupan</h4><p>Uraian ini bukan pengganti prosedur kerja aman, diagram pabrikan, atau aturan fasilitas; pelepasan harus diarahkan sesuai rancangan dan dilakukan personel berwenang.</p>
  <h4>Keterkaitan</h4><p>Isolasi dan pelepasan mendukung perawatan akumulator yang dihitung pada Bab 14B serta persiapan commissioning pada Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menutup blok isolasi tanpa memastikan jalur sisi akumulator memiliki cara pelepasan tekanan tersendiri.</p>
  </details>
  <details>
  <summary><h3>E. Batas keselamatan bejana tekan</h3></summary>
  <p><strong>Catatan:</strong> Akumulator adalah bejana bertekanan dan harus dioperasikan dalam batas dokumentasi, inspeksi, serta aturan yang berlaku; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali batas operasi dan informasi keselamatan yang wajib diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tekanan kerja maksimum, tekanan desain, identifikasi bejana, inspeksi, dan proteksi; prosedurnya adalah membaca pelat nama, mencocokkan tekanan serta suhu dengan rancangan, dan memeriksa jadwal inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tekanan bejana adalah nilai maksimum yang ditetapkan untuk penggunaan sesuai rancangan dan dokumentasi produsen (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio operasi dapat dinyatakan R = p_operasi/p_izin; pastikan R paling besar 1 berdasarkan tekanan dengan basis yang sama dan aturan yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan operasi 16 MPa dan batas izin 20 MPa, R = 0,80; Latihan: hitung R untuk tekanan operasi 18 MPa dan batas izin 22 MPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan nilai universal tekanan, umur, atau interval inspeksi; semua batas harus berasal dari pelat nama, produsen, dan peraturan yurisdiksi setempat.</p>
  <h4>Keterkaitan</h4><p>Verifikasi keselamatan berlaku sebelum penggunaan siklus Bab 14A dan wajib diulang dalam pemeriksaan instalasi Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menggunakan tekanan desain sebagai tekanan kerja yang diizinkan tanpa memeriksa penandaan dan dokumen bejana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Prosedur Commissioning Awal Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis prosedur commissioning awal sistem dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Pemeriksaan kesesuaian instalasi terhadap skema</h3></summary>
  <p><strong>Catatan:</strong> Commissioning dimulai dengan memastikan konfigurasi terpasang sesuai dokumen desain sebelum sistem diberi energi; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa jalur, orientasi, dan komponen terhadap skema hidraulik.</p>
  <h4>Poin bahasan</h4><p>Kosakata: skema, port, arah aliran, aktuator, dan daftar periksa; prosedurnya adalah menelusuri setiap jalur dari pompa ke aktuator dan kembali ke reservoir sambil mencatat penyimpangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kesesuaian instalasi adalah verifikasi bahwa komponen, sambungan, dan arah aliran terpasang menurut skema yang disahkan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prosedur pencocokan satu per satu: identitas komponen, port, jalur, arah panah, dan nilai batas; semua temuan dicatat sebelum pengoperasian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skema dengan 3 katup dan 2 aktuator, daftar periksa mencatat 5 identitas komponen serta seluruh port terkait; Latihan: susun daftar periksa untuk skema dengan 2 katup, 1 pompa, dan 1 silinder.</p>
  <h4>Batas Cakupan</h4><p>Bagian ini memeriksa kesesuaian fisik dan dokumen, bukan mengubah desain atau menetapkan mutu fluida; klasifikasi kebersihan fluida berada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi prasyarat pengisian fluida Bab 15B dan mencegah kesalahan yang menyulitkan pembuangan udara Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memeriksa nomor komponen tanpa memastikan port A, B, P, dan T tersambung ke jalur yang benar.</p>
  </details>
  <details>
  <summary><h3>B. Pengisian fluida melalui filter pengisi</h3></summary>
  <p><strong>Catatan:</strong> Pengisian terkendali melalui filter membantu mencegah masuknya kontaminan saat pengisian; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merencanakan laju dan urutan pengisian awal secara terkendali.</p>
  <h4>Poin bahasan</h4><p>Kosakata: filter pengisi, laju pengisian, volume nominal, ventilasi, dan tingkat reservoir; prosedurnya adalah memeriksa jalur pengisian, menggunakan alat pengisian bersih dengan filter yang sesuai, lalu memantau level selama pengisian.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter pengisi menyaring fluida yang ditambahkan sebelum fluida memasuki reservoir sistem (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu pengisian ideal t = V/Q dengan V dalam L dan Q dalam L/menit; kurangi laju aktual bila prosedur pabrikan mensyaratkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengisi 60 L pada 12 L/menit memerlukan waktu ideal 5 menit; Latihan: hitung waktu ideal untuk 45 L pada 9 L/menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan jenis fluida, sifat, atau kode kebersihan; pemilihan dan klasifikasi fluida mengikuti dokumen sistem dan cakupan Buku 07.</p>
  <h4>Keterkaitan</h4><p>Pengisian setelah pemeriksaan Bab 15A menyiapkan sistem untuk pembuangan udara Bab 15C dan pengujian bertahap Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mengisi melewati tanda maksimum reservoir karena mengabaikan volume fluida yang kembali dari silinder saat posisi berubah.</p>
  </details>
  <details>
  <summary><h3>C. Pembuangan udara terjebak (bleeding)</h3></summary>
  <p><strong>Catatan:</strong> Udara terjebak dapat menyebabkan gerakan tidak stabil dan respons kenyal, sehingga pembuangan dilakukan terkendali sesuai rancangan; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi titik pembuangan dan melaksanakan urutan bleeding yang aman.</p>
  <h4>Poin bahasan</h4><p>Kosakata: bleeding, titik tinggi, udara terjebak, gerakan lambat, dan pengamatan gelembung; prosedurnya adalah menjalankan aktuator pada tekanan serta kecepatan rendah yang diizinkan, membuka titik pembuangan yang ditentukan, lalu menutupnya setelah aliran stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bleeding adalah proses mengeluarkan udara terjebak dari jalur hidraulik melalui titik pembuangan yang disediakan (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan operasi terdokumentasi: tekanan awal rendah, satu aktuator pada satu waktu, langkah pendek, dan pemeriksaan level reservoir setelah siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika silinder diuji pada kecepatan 0,02 m/s sepanjang langkah 0,30 m, satu langkah memerlukan 15 s; Latihan: hitung waktu untuk langkah 0,25 m pada 0,01 m/s.</p>
  <h4>Batas Cakupan</h4><p>Ikuti petunjuk produsen untuk titik pembuangan dan cegah paparan semburan fluida; bagian ini tidak membahas udara tekan atau FRL yang menjadi cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Bleeding dilakukan setelah pengisian Bab 15B dan sebelum penyetelan relief serta pengujian fungsi Bab 15D dan 15E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah membuka sambungan acak sebagai titik bleeding sehingga menimbulkan tumpahan dan memasukkan udara baru.</p>
  </details>
  <details>
  <summary><h3>D. Penyetelan relief valve bertahap dari rendah</h3></summary>
  <p><strong>Catatan:</strong> Katup relief disetel dengan kenaikan bertahap dan pemantauan tekanan menggunakan alat ukur yang sesuai; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan penyetelan bertahap tanpa melampaui batas sistem.</p>
  <h4>Poin bahasan</h4><p>Kosakata: katup relief, tekanan setel, manometer, kenaikan bertahap, dan batas komponen; prosedurnya adalah memulai dari setelan rendah, menaikkan sedikit demi sedikit, mengamati tekanan, lalu berhenti pada nilai rancangan yang disahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup relief membatasi tekanan dengan mengalirkan fluida ketika tekanan mencapai setelan operasinya (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan gaya silinder dapat diperiksa dengan p = F/A; tekanan setel harus berada dalam batas komponen dan rancangan, bukan ditentukan dari perkiraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 20 kN pada luas piston 0,002 m² memerlukan tekanan ideal 10 MPa; Latihan: hitung tekanan ideal untuk gaya 15 kN dan luas piston 0,0015 m².</p>
  <h4>Batas Cakupan</h4><p>Penyetelan hanya dilakukan oleh personel berwenang menurut prosedur produsen dan nilai rancangan; jangan menyetel di atas komponen dengan batas paling kecil.</p>
  <h4>Keterkaitan</h4><p>Penyetelan dilakukan setelah bleeding Bab 15C agar pembacaan lebih stabil dan sebelum uji fungsi serta kehilangan daya Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menaikkan setelan berdasarkan gaya aktuator teoritis tanpa memperhitungkan batas tekanan komponen lain dalam rangkaian.</p>
  </details>
  <details>
  <summary><h3>E. Uji kebocoran, fungsi, dan kehilangan daya</h3></summary>
  <p><strong>Catatan:</strong> Pengujian akhir memeriksa integritas, gerak, dan kesesuaian daya pada kondisi yang ditetapkan; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun pemeriksaan kebocoran, fungsi aktuator, dan neraca daya sederhana.</p>
  <h4>Poin bahasan</h4><p>Kosakata: inspeksi kebocoran, uji fungsi, tekanan, laju aliran, daya masuk, dan daya keluaran; prosedurnya adalah memeriksa kebocoran tanpa kontak dengan semburan, menguji gerak pada kondisi terkendali, lalu membandingkan daya masuk dan daya hidraulik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kehilangan daya adalah selisih antara daya masuk dan daya berguna yang terukur pada kondisi uji yang sama (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya hidraulik dalam kW dapat dihitung dengan P = pQ/600 untuk p dalam bar dan Q dalam L/menit; kehilangan daya = P_masuk − P_hidraulik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 120 bar dan 20 L/menit, daya hidraulik adalah 4,0 kW; bila daya masuk 5,0 kW, kehilangan daya 1,0 kW; Latihan: hitung daya hidraulik pada 90 bar dan 18 L/menit.</p>
  <h4>Batas Cakupan</h4><p>Uji dilakukan dalam batas tekanan dan prosedur keselamatan yang disahkan, tanpa membuka sambungan bertekanan; ketentuan sifat fluida tetap mengikuti Buku 07.</p>
  <h4>Keterkaitan</h4><p>Uji ini menutup rangkaian commissioning setelah pemeriksaan instalasi, pengisian, bleeding, dan penyetelan relief pada Bab 15A hingga 15D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyebut selisih daya sebagai efisiensi tanpa membaginya dengan daya masuk dan tanpa memastikan pengukuran dilakukan pada kondisi operasi yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Desain Rangkaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis kesalahan umum desain rangkaian dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Memakai meter-in pada beban tarik vertikal</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan konfigurasi aliran dapat menyebabkan beban turun tidak terkendali; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko meter-in pada silinder yang menopang beban tarik vertikal dan memilih pengendalian aliran yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Kosakata: meter-in adalah pengaturan aliran masuk, sedangkan beban tarik vertikal dapat menarik batang silinder ke arah gerak turun. Gunakan katup penahan beban yang sesuai dan nilai perilaku rangkaian pada seluruh langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Meter-in membatasi aliran menuju aktuator, tetapi tidak dengan sendirinya menahan beban yang menggerakkan aktuator lebih cepat daripada aliran masuk (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju aliran ideal silinder adalah Q = Av; bandingkan laju aliran yang diperlukan dengan kapasitas rangkaian penahan beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk luas efektif 0,004 m² dan laju 0,01 m/s, Q = 0,00004 m³/s atau 2,4 L/menit. Latihan: hitung aliran untuk luas 0,006 m² pada laju 0,008 m/s.</p>
  <h4>Batas Cakupan</h4><p>Bahasan terbatas pada pengaturan aliran dan penahanan beban silinder; sifat fluida dan kebersihan menurut ISO 4406 dibahas di Buku 07, sedangkan udara tekan dan FRL dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Hubungkan pemilihan meter-in dengan katup penahan beban pada desain rangkaian dan dengan analisis bahaya pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap pembatasan aliran masuk selalu mencegah beban meluncur; verifikasi kontrol beban pada arah gerak yang dibantu beban.</p>
  </details>
  <details>
  <summary><h3>B. Melupakan efek intensifikasi tekanan sisi batang</h3></summary>
  <p><strong>Catatan:</strong> Tekanan pada sisi batang dapat meningkat ketika luas annulus lebih kecil daripada luas sisi kepala; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tekanan sisi batang akibat perbandingan luas dan memeriksa batas komponen.</p>
  <h4>Poin bahasan</h4><p>Kosakata: intensifikasi tekanan adalah kenaikan tekanan lokal akibat rasio luas efektif. Periksa silinder, selang, katup, dan sambungan pada kondisi gaya serta tekanan yang mungkin terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intensifikasi ideal ditentukan oleh luas efektif sisi kepala dibagi luas annulus sisi batang (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio luas r = A_kepala/A_annulus dan tekanan ideal sisi batang p_batang = p_kepala × r.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika A_kepala = 0,005 m², A_annulus = 0,003 m², dan p_kepala = 12 MPa, maka r = 1,67 dan p_batang sekitar 20 MPa. Latihan: hitung tekanan sisi batang untuk rasio luas 1,5 dan tekanan sisi kepala 10 MPa.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini mengasumsikan kondisi statis ideal dan tidak mencakup karakteristik fluida atau klasifikasi kebersihannya yang dibahas di Buku 07; udara tekan dan FRL dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Gunakan hasil rasio luas saat menilai setelan relief, rating komponen, serta prosedur commissioning pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah membandingkan tekanan kerja hanya dengan tekanan sisi kepala tanpa menghitung tekanan sisi batang yang terperangkap.</p>
  </details>
  <details>
  <summary><h3>C. Menyetel relief valve terlalu dekat tekanan kerja</h3></summary>
  <p><strong>Catatan:</strong> Margin setelan yang tidak memadai dapat memicu pelepasan berulang atau menghambat tercapainya tekanan kerja; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai margin antara tekanan kerja dan setelan relief berdasarkan kondisi operasi dan batas komponen.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tekanan kerja adalah tekanan yang diperlukan proses, sedangkan tekanan relief adalah ambang pembatasan tekanan. Tentukan setelan dengan mempertimbangkan variasi beban dan rating semua komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Relief valve membatasi tekanan sistem dengan mengalihkan aliran saat tekanan mencapai kondisi setelannya (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin tekanan Δp = p_set − p_kerja; daya hidraulik ideal dapat diperkirakan dengan P = pQ/600 untuk p dalam bar dan Q dalam L/menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p_kerja 14 MPa dan p_set 16 MPa, margin adalah 2 MPa; pada 100 bar dan 20 L/menit, P = 3,33 kW. Latihan: hitung margin untuk tekanan kerja 12 MPa dan setelan 15 MPa.</p>
  <h4>Batas Cakupan</h4><p>Nilai margin harus ditetapkan dari kebutuhan desain dan data komponen, bukan aturan universal; pembahasan tidak mencakup sifat fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Periksa margin bersama risiko intensifikasi pada subbab B dan hasil pengukuran tekanan saat pengujian Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyetel relief hanya sedikit di atas tekanan nominal tanpa memeriksa lonjakan tekanan dan toleransi pengukuran.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan drain eksternal katup sekuens</h3></summary>
  <p><strong>Catatan:</strong> Tekanan balik pada saluran drain dapat menggeser perilaku katup sekuens; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi drain eksternal dan memeriksa jalur baliknya agar tahap sekuens bekerja sesuai rancangan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: katup sekuens membuka tahap berikutnya setelah tekanan pemicu tercapai, sementara drain eksternal mengalirkan kebocoran internal ke jalur bertekanan rendah. Rute drain harus terpisah dari jalur yang berpotensi mengalami tekanan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Drain eksternal adalah sambungan pembuangan katup yang diarahkan ke tangki atau jalur balik yang dirancang untuk tekanan rendah (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemeriksaan: identifikasi port drain, telusuri jalur ke tangki, ukur tekanan balik, lalu uji tekanan pemicu; Q = Av dapat digunakan untuk memperkirakan kecepatan aliran di saluran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika luas penampang saluran drain 20 mm² dan aliran 0,6 L/menit, v = Q/A sekitar 0,5 m/s. Latihan: hitung kecepatan untuk aliran 0,9 L/menit pada luas 30 mm².</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah sambungan dan fungsi drain katup sekuens, bukan sifat fluida Buku 07 maupun udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Pastikan jalur drain tercantum pada skema dan diperiksa bersama urutan gerak clamping dan press pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyambungkan drain ke jalur balik bertekanan tanpa memeriksa apakah tekanan balik mengubah ambang sekuens.</p>
  </details>
  <details>
  <summary><h3>E. Tidak menyediakan uji tekan (test point)</h3></summary>
  <p><strong>Catatan:</strong> Titik uji yang direncanakan mempermudah verifikasi tekanan tanpa pembongkaran rangkaian; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan titik uji dan lokasi yang memungkinkan pengukuran tekanan secara aman serta dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Kosakata: titik uji adalah sambungan khusus bagi alat ukur sementara, sedangkan transduser adalah sensor tekanan terpasang. Sediakan akses di sisi pompa, cabang aktuator, dan lokasi yang diperlukan untuk diagnosis.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik uji menyediakan antarmuka pengukuran yang sesuai dengan tekanan dan konektor yang ditetapkan desain (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan dapat dihitung dari gaya dan luas dengan p = F/A; konversikan hasil ke Pa atau MPa sebelum membandingkan dengan spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 30 kN pada luas piston 0,003 m² menghasilkan p = 10 MPa. Latihan: tentukan tekanan untuk gaya 45 kN pada luas 0,005 m².</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas akses pengukuran tekanan rangkaian, bukan metode pengujian sifat fluida Buku 07 atau sistem udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Lokasi titik uji harus sesuai dengan daftar pengukuran commissioning dan evaluasi fungsi keselamatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menempatkan titik uji hanya di keluaran pompa sehingga tekanan aktual pada cabang aktuator tidak dapat diperiksa.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa koreksi desain</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa membantu memastikan koreksi desain ditinjau secara konsisten; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pemeriksaan akhir yang mencakup beban, tekanan, aliran, penahanan, pengukuran, dan keterawatan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: verifikasi desain membandingkan rancangan dengan persyaratan, sedangkan validasi memastikan rangkaian memenuhi fungsi yang dimaksud. Catat temuan, tindakan koreksi, penanggung jawab, dan bukti penutupan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa koreksi adalah rekaman terstruktur untuk meninjau setiap risiko desain sebelum persetujuan atau pengujian (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap aktuator, periksa F = pA, Q = Av, dan P = pQ/600 dengan p dalam bar serta Q dalam L/menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 10 MPa dan A = 0,002 m², gaya ideal F = 20 kN. Latihan: buat pemeriksaan gaya untuk p = 8 MPa dan A = 0,004 m², lalu sebutkan tiga pemeriksaan rangkaian yang menyertainya.</p>
  <h4>Batas Cakupan</h4><p>Daftar ini mencakup desain rangkaian hidraulik mekanis, bukan pengambilalihan spesifikasi fluida Buku 07 atau desain udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Jadikan hasilnya masukan bagi analisis keselamatan Bab 17 dan rencana commissioning studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menutup butir pemeriksaan berdasarkan revisi gambar saja tanpa bukti bahwa tindakan koreksi telah diuji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Keamanan dan Redundansi Katup</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis analisis keamanan dan redundansi katup dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Penghentian darurat kategori berhenti aman</h3></summary>
  <p><strong>Catatan:</strong> Fungsi berhenti darurat perlu ditentukan berdasarkan risiko mesin dan cara aktuator berhenti; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan keadaan aman yang dituju saat penghentian darurat dan cara memverifikasinya.</p>
  <h4>Poin bahasan</h4><p>Kosakata: penghentian darurat adalah tindakan mengurangi bahaya yang muncul, sedangkan keadaan aman adalah kondisi yang ditentukan oleh penilaian risiko. Tentukan apakah gerak dihentikan, tekanan dibuang, atau beban tetap ditahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kategori berhenti menjelaskan perilaku penghentian energi dan gerak; pemilihannya harus mengikuti standar keselamatan yang berlaku dan penilaian risiko mesin (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: identifikasi bahaya, tetapkan keadaan aman, pilih arsitektur penghentian, lalu uji waktu dan respons; energi mekanis dapat dinilai dengan E = Fd.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 5 kN yang bekerja sepanjang 0,02 m melakukan kerja 100 J. Latihan: hitung kerja untuk gaya 3 kN pada jarak berhenti 0,015 m dan jelaskan dampaknya pada penetapan keadaan aman.</p>
  <h4>Batas Cakupan</h4><p>Bahasan berfokus pada fungsi penghentian mesin hidraulik; karakteristik fluida Buku 07 dan sistem udara tekan serta FRL Buku 09 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Koordinasikan fungsi ini dengan katup pemantau posisi, pencegahan start tak terduga, dan catatan uji fungsi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap memutus daya pompa otomatis menghentikan atau menahan beban yang sedang bergerak.</p>
  </details>
  <details>
  <summary><h3>B. Katup pemantau posisi (monitored valve)</h3></summary>
  <p><strong>Catatan:</strong> Pemantauan posisi dapat memberi umpan balik tentang keadaan katup, tetapi tidak menggantikan validasi keseluruhan fungsi keselamatan; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran umpan balik posisi katup dan menetapkan pemeriksaan responsnya.</p>
  <h4>Poin bahasan</h4><p>Kosakata: katup pemantau posisi menyediakan sinyal keadaan katup, sedangkan umpan balik adalah informasi yang diterima pengendali. Tetapkan kondisi yang harus dipenuhi sebelum mengizinkan siklus berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemantauan posisi mendeteksi apakah elemen katup mencapai posisi yang diharapkan dalam kondisi operasi yang ditentukan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: perintahkan perpindahan, rekam waktu respons t, bandingkan sinyal umpan balik dengan keadaan yang diperintahkan, lalu catat hasil; laju perpindahan dapat dinilai dengan v = s/t.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika katup berpindah dalam 0,12 s pada langkah mekanis 6 mm, laju rata-rata ekuivalen adalah 0,05 m/s. Latihan: hitung laju ekuivalen untuk 8 mm dalam 0,16 s dan tentukan data tambahan yang perlu dicatat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada pemantauan posisi katup hidraulik; spesifikasi fluida Buku 07 dan udara tekan serta FRL Buku 09 berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Gunakan sinyal pemantauan untuk membuktikan urutan penghentian aman dan mencegah siklus baru saat respons tidak sesuai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menafsirkan sinyal posisi aktif sebagai bukti bahwa katup telah menutup rapat dan tidak melewatkan aliran.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan start tak terduga (ISO 14118)</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan start tak terduga menuntut pengendalian sumber energi dan kondisi pemulihan; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan isolasi, pelepasan energi, dan verifikasi sebelum pekerjaan atau pemulihan operasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata: isolasi energi memisahkan sumber energi, sedangkan verifikasi memastikan keadaan aman benar-benar tercapai. Terapkan prosedur sesuai penilaian risiko dan ketentuan yang berlaku, termasuk ISO 14118.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencegahan start tak terduga adalah pengendalian agar mesin tidak bergerak akibat perintah, pemulihan daya, atau energi tersimpan yang tidak diharapkan (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: hentikan mesin, isolasi sumber, amankan beban, lepaskan energi tersimpan dengan cara terkendali, verifikasi keadaan nol energi yang relevan, lalu otorisasi pemulihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Akumulator pada tekanan 8 MPa dengan luas piston ekuivalen 0,001 m² dapat menghasilkan gaya ideal 8 kN. Latihan: hitung gaya untuk tekanan 6 MPa dan luas 0,0015 m², lalu tuliskan urutan verifikasi isolasinya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada energi dan start rangkaian mesin; sifat fluida Buku 07 serta udara tekan dan FRL Buku 09 bukan cakupannya.</p>
  <h4>Keterkaitan</h4><p>Prosedur isolasi harus selaras dengan penghentian darurat, penahanan beban, dan pencatatan hasil uji fungsi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menganggap tombol berhenti sebagai isolasi energi yang memadai saat pekerjaan pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>D. Penahanan selang dan pelindung semburan oli</h3></summary>
  <p><strong>Catatan:</strong> Penataan selang dan pelindung mengurangi paparan terhadap bahaya gerak selang atau semburan bertekanan; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan langkah inspeksi dan perlindungan fisik pada jalur hidraulik yang berisiko.</p>
  <h4>Poin bahasan</h4><p>Kosakata: penahan selang membatasi gerak selang saat sambungan gagal, sedangkan pelindung semburan menjadi penghalang antara sumber bahaya dan personel. Periksa pemasangan, kondisi, dan kecukupan pelindung terhadap skenario yang dinilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Perlindungan fisik adalah penghalang atau pengendali mekanis yang mengurangi kemungkinan kontak dengan semburan atau gerak selang (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa radius tekuk, titik gesek, dukungan, dan jarak dari jalur personel; tekanan gaya pada permukaan dapat diperkirakan dengan p = F/A bila gaya dan luas kontak diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya 200 N yang tersebar pada area 0,01 m² menghasilkan tekanan rata-rata 20 kPa. Latihan: hitung tekanan rata-rata untuk gaya 150 N pada area 0,006 m² dan buat tiga butir inspeksi selang.</p>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup perlindungan mekanis selang dan semburan, bukan klasifikasi kebersihan fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Masukkan pemeriksaan pelindung dan penahan selang ke dalam pemeriksaan keselamatan serta rekaman commissioning.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memasang penahan tanpa memastikan titik tambatnya mampu menahan gaya dan arah gerak selang yang mungkin terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan hasil uji fungsi</h3></summary>
  <p><strong>Catatan:</strong> Rekaman yang konsisten memudahkan penelusuran hasil uji dan perubahan konfigurasi; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan isi catatan uji yang dapat digunakan untuk menilai fungsi dan mengulang pengujian.</p>
  <h4>Poin bahasan</h4><p>Kosakata: uji fungsi memeriksa respons terhadap perintah, sedangkan kriteria penerimaan menetapkan kondisi lulus. Catat identitas mesin, konfigurasi, instrumen, kondisi uji, hasil, penyimpangan, dan persetujuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan uji fungsi adalah bukti tertulis mengenai metode, hasil pengamatan, serta keputusan penerimaan atau tindakan lanjutan (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengukuran berulang, hitung nilai rata-rata x̄ = jumlah x dibagi n dan catat rentang hasil sebagai nilai terbesar dikurangi nilai terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu respons 0,21 s, 0,23 s, dan 0,22 s memiliki rata-rata 0,22 s serta rentang 0,02 s. Latihan: hitung rata-rata dan rentang untuk hasil 0,18 s, 0,20 s, dan 0,19 s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dokumentasi uji rangkaian dan fungsi keselamatan; parameter sifat fluida Buku 07 serta udara tekan dan FRL Buku 09 dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Gunakan catatan untuk membuktikan hasil uji pemantauan katup, penghentian darurat, dan commissioning press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah mencatat status lulus tanpa mencantumkan kondisi konfigurasi dan instrumen yang digunakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Press Hidrolik 100 Ton</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan analisis studi kasus press hidrolik 100 ton dalam sistem hidrolik industri.</p>
  <details>
  <summary><h3>A. Spesifikasi beban, langkah, dan target siklus</h3></summary>
  <p><strong>Catatan:</strong> Persyaratan proses perlu dinyatakan sebagai angka terukur sebelum pemilihan komponen; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kebutuhan press dari gaya, langkah, waktu siklus, dan kondisi operasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata: langkah adalah jarak gerak aktuator, sedangkan waktu siklus adalah durasi satu urutan kerja lengkap. Bedakan gaya puncak, gaya penahanan, laju gerak pendekatan, dan laju press.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi beban dan siklus menetapkan batas performa yang harus dipenuhi rancangan tanpa menganggap semua fase memerlukan gaya maksimum (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya ideal F = pA, laju aliran Q = Av, dan waktu gerak t = s/v; tentukan variabel untuk setiap fase siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gaya 1,0 MN dan tekanan 20 MPa, luas piston ideal A = F/p = 0,05 m². Latihan: hitung waktu langkah 0,4 m pada laju 0,02 m/s dan nyatakan asumsi yang diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Studi ini membahas kebutuhan press hidraulik dan ukuran rangkaian; sifat fluida Buku 07 serta udara tekan dan FRL Buku 09 tidak diambil alih.</p>
  <h4>Keterkaitan</h4><p>Gunakan spesifikasi ini sebagai masukan pemilihan silinder dan paket Hi-Lo pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menetapkan satu laju maksimum untuk seluruh langkah tanpa memisahkan pendekatan, penekanan, dan kembali.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan ukuran silinder dan paket Hi-Lo</h3></summary>
  <p><strong>Catatan:</strong> Silinder dan pompa perlu dipilih dari kebutuhan gaya serta aliran pada fase siklus; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung luas piston, diameter silinder ideal, dan kebutuhan aliran untuk paket Hi-Lo.</p>
  <h4>Poin bahasan</h4><p>Kosakata: paket Hi-Lo menggabungkan aliran besar bertekanan rendah untuk gerak cepat dengan aliran kecil bertekanan tinggi untuk fase beban. Periksa peralihan tahap terhadap tekanan dan aliran yang dirancang.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas piston menentukan hubungan gaya-tekanan, sedangkan diameter ideal untuk piston bundar diperoleh dari luas penampang (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>A = F/p dan D = √(4A/π); untuk dua pompa, Q_total = Q_besar + Q_kecil sebelum tahap aliran besar dilepas sesuai rancangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F = 1,0 MN pada p = 20 MPa, A = 0,05 m² dan D ideal sekitar 0,252 m. Latihan: hitung luas dan diameter ideal untuk 800 kN pada 16 MPa.</p>
  <h4>Batas Cakupan</h4><p>Angka ideal belum mencakup rugi-rugi, faktor desain, dan pemilihan komponen; sifat fluida Buku 07 serta udara tekan dan FRL Buku 09 berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Sesuaikan hasil ukuran dengan spesifikasi siklus subbab A dan urutan katup pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menjumlahkan kapasitas pompa Hi-Lo untuk fase tekanan tinggi tanpa memeriksa kapan pompa beraliran besar harus dilepas.</p>
  </details>
  <details>
  <summary><h3>C. Skema sekuens clamping, press, dan dekompresi</h3></summary>
  <p><strong>Catatan:</strong> Urutan gerak yang jelas membantu mencegah penekanan sebelum benda kerja terjepit; rujukan: (Merritt, 1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan clamping, penekanan, pelepasan tekanan, dan kembali dengan kondisi transisi yang dapat diuji.</p>
  <h4>Poin bahasan</h4><p>Kosakata: clamping menjepit benda kerja, sekuens menetapkan urutan tahap, dan dekompresi menurunkan tekanan secara terkendali. Tetapkan sinyal pemicu, syarat izin, dan respons jika tahap tidak tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Skema sekuens adalah representasi hubungan antara perintah katup, keadaan aktuator, dan syarat perpindahan tahap (Eaton Vickers, 2007).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun prosedur tahap demi tahap: clamping, verifikasi jepit, press, tahan sesuai kebutuhan, dekompresi, lalu kembali; hitung aliran gerak dengan Q = Av.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder dengan A = 0,05 m² bergerak 0,01 m/s memerlukan Q ideal 0,0005 m³/s atau 30 L/menit. Latihan: hitung kebutuhan aliran pada laju 0,006 m/s untuk luas yang sama dan tuliskan urutan izin press.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mencakup logika urutan aktuator hidraulik, bukan spesifikasi fluida Buku 07 atau udara tekan dan FRL Buku 09.</p>
  <h4>Keterkaitan</h4><p>Uji setiap transisi menggunakan titik ukur dan rekaman fungsi Bab 17 sebelum menyelesaikan commissioning.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah memulai press dari sinyal perintah clamping saja tanpa memverifikasi bahwa penjepitan benar-benar tercapai.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan neraca panas dan pendingin</h3></summary>
  <p><strong>Catatan:</strong> Neraca panas membantu menaksir beban termal dan kebutuhan pendinginan pada siklus operasi; rujukan: (Eaton Vickers, 2007).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan energi yang berubah menjadi panas dan menyusun dasar pemeriksaan kapasitas pendingin.</p>
  <h4>Poin bahasan</h4><p>Kosakata: neraca panas membandingkan panas masuk, tersimpan, dan dibuang, sedangkan kapasitas pendingin adalah laju pelepasan panas. Gunakan data siklus aktual dan nyatakan asumsi kehilangan energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan beban panas adalah laju energi yang perlu dibuang agar suhu operasi tetap dalam batas desain (Esposito, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya hidraulik ideal P = pQ/600 untuk bar dan L/menit; energi selama waktu t adalah E = Pt, dengan P dalam W dan t dalam s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 bar dan 30 L/menit, daya hidraulik ideal sekitar 5 kW; bila seluruhnya menjadi panas selama 60 s, energi termal 300 kJ. Latihan: hitung daya dan energi 120 s pada 80 bar serta 25 L/menit.</p>
  <h4>Batas Cakupan</h4><p>Contoh menyederhanakan kehilangan menjadi panas dan bukan spesifikasi pendingin final; sifat fluida Buku 07 serta udara tekan dan FRL Buku 09 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Bandingkan taksiran beban panas dengan data siklus dan hasil pengukuran suhu saat commissioning.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menghitung panas dari tekanan maksimum saja tanpa memperhitungkan aliran dan lama tiap fase siklus.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan hasil uji commissioning</h3></summary>
  <p><strong>Catatan:</strong> Commissioning membuktikan bahwa rangkaian terpasang bekerja sesuai persyaratan dan hasil uji terdokumentasi; rujukan: (Esposito, 2009).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pemeriksaan tekanan, gerak, sekuens, keselamatan, kebocoran, dan penerimaan sistem.</p>
  <h4>Poin bahasan</h4><p>Kosakata: commissioning adalah verifikasi sistem setelah pemasangan, sedangkan kriteria penerimaan adalah batas hasil yang disepakati. Catat instrumen, kondisi beban, tekanan, laju siklus, respons keselamatan, temuan, dan tindakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan commissioning menyatukan hasil pemeriksaan dan keputusan apakah sistem boleh diterima, memerlukan koreksi, atau perlu diuji ulang (Merritt, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan galat relatif e = |x_uji − x_target|/x_target × 100 persen; sertakan satuan, target, hasil, dan toleransi yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu siklus target 12 s dan hasil 12,6 s, galat relatifnya 5 persen. Latihan: hitung galat relatif untuk target 10 s dan hasil 9,7 s, lalu sebutkan tiga hasil uji yang perlu direkam.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan ini khusus commissioning press hidraulik; sifat fluida dan ISO 4406 dibahas di Buku 07, sedangkan udara tekan dan FRL dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4><p>Gabungkan hasil sekuens, neraca panas, setelan tekanan, fungsi keselamatan, dan catatan uji Bab 17 dalam keputusan penerimaan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khas ialah menyatakan sistem diterima berdasarkan satu siklus berhasil tanpa menguji kondisi beban, penghentian, dan pengulangan yang ditetapkan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Esposito, A. (2009). <em>Fluid Power with Applications</em> (7th ed.). Pearson. ISBN 978-0-13-513690-4.</li>
  <li>Merritt, H. E. (1991). <em>Hydraulic Control Systems</em>. John Wiley &amp; Sons. ISBN 978-0-471-59617-2.</li>
  <li>Eaton Fluid Power Training (Vickers). (2007). <em>Industrial Hydraulics Manual</em> (5th ed.). Eaton Corporation. ISBN 978-0-9788022-0-2.</li>
  <li>ISO 4413:2010. <em>Hydraulic fluid power — General rules and safety requirements for systems and their components</em>. International Organization for Standardization.</li>
</ol>
