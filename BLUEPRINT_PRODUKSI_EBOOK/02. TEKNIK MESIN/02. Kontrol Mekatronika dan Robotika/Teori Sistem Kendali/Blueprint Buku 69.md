<h1>Kendali dari Sebuah Mata: Sistem Terbuka, Tertutup, dan Umpan Balik</h1>

<h2>Daftar Bab Buku 69</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 (Teknik Mesin) &rsaquo; Cabang 02 (Kontrol Mekatronika dan Robotika) &rsaquo; Rumpun Teori Sistem Kendali &rsaquo; Buku 69.</p>

<p><strong>Batas Cakupan:</strong> Konsep dasar sistem kendali otomatis: perbandingan loop terbuka versus loop tertutup; prinsip umpan balik negatif dan dampaknya terhadap pelemahan gangguan, sensitivitas parameter, derau pengukuran, dan stabilitas; elemen utama sistem kendali (<em>plant, sensor, controller, actuator, summing junction</em>); aljabar diagram blok dan aturan reduksi; pengantar <em>signal-flow graph</em> dan rumus penguatan Mason; jenis aksi kendali dasar (on-off dengan histeresis dan regulator kontinu proporsional/dasar); serta studi loop industri (level tangki, suhu oven, kecepatan motor). TIDAK membahas pemodelan persamaan diferensial sistem fisik mendalam (milik Buku 70), tidak membahas perancangan dan penalaan PID lengkap (milik Buku 74), serta tidak membahas arsitektur DCS/SCADA dan kendali supervisori pabrik (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
<li>[S1] Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Pearson / Prentice Hall. ISBN 978-0-13-615673-4.</li>
<li>[S2] Dorf, R. C., &amp; Bishop, R. H. (2022). <em>Modern Control Systems</em> (14th ed.). Pearson. ISBN 978-0-13-730709-8.</li>
<li>[S3] Nise, N. S. (2019). <em>Control Systems Engineering</em> (8th ed.). Wiley. ISBN 978-1-119-47422-7.</li>
<li>[S4] &Aring;str&ouml;m, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN 978-0-691-19398-4.</li>
</ul>

<details>
<summary><h2>Bab 1: Hakikat dan Evolusi Sistem Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan pengendalian dalam rekayasa mesin, sasaran keluaran yang terukur, serta sejarah transisi dari regulator mekanis klasik menuju sistem kendali elektronik modern.</p>
  <details>
  <summary><h3>A. Pengertian Sistem Kendali dan Variabel Kunci</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan masukan, keluaran, gangguan, dan referensi sebagai bahasa baku sistem kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi variabel terkendali, variabel termanipulasi, dan gangguan pada mesin industri.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>reference</em> ($r$), <em>output</em> ($y$), <em>control signal</em> ($u$), dan <em>disturbance</em> ($d$) [S1][S2]; perbedaan antara proses alamiah dan proses terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>$r(t)$ = nilai acuan (setpoint); $y(t)$ = keluaran terukur; $u(t)$ = sinyal manipulasi aktuator; $d(t)$ = gangguan tak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan besaran fisik yang ingin dijaga (mis. suhu atau kecepatan). (2) Kenali variabel yang dapat diatur langsung oleh aktuator sebagai $u$. (3) Daftarkan faktor lingkungan pengganggu sebagai $d$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tungku pemanas baja, suhu ruang target 400&deg;C, laju aliran gas burner, dan pembukaan pintu tungku masing-masing memiliki peran berbeda. Latihan: pasangkan ketiganya ke notasi $r$, $u$, dan $d$. (Kunci: $r$ = suhu 400&deg;C; $u$ = laju gas; $d$ = pintu terbuka).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan persamaan diferensial kalor pada tungku (dibahas di Buku 70).</p>
  <h4>Keterkaitan</h4><p>Menjadi kosakata dasar bagi seluruh bab Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi variabel termanipulasi ($u$) dengan variabel terkendali ($y$).</p>
  </details>
  <details>
  <summary><h3>B. Sejarah Singkat: dari Governor Watt hingga Otomasi</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri tonggak lahirnya umpan balik negatif sebagai fondasi revolusi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme kerja regulator sentrifugal Watt secara kualitatif sebagai loop tertutup mekanis.</p>
  <h4>Poin bahasan</h4><p>Jam air Ktesibios, <em>centrifugal flyball governor</em> James Watt (1788) [S2][S4], analisis stabilitas Maxwell, serta era penguat umpan balik elektronik Black (1927).</p>
  <h4>Definisi &amp; notasi</h4><p>Governor mekanis: bola sentrifugal bertindak sekaligus sebagai sensor kecepatan dan penggerak katup uap.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Petakan kenaikan kecepatan poros mesin uap ke gaya sentrifugal bola. (2) Amati lengan tuas yang menyempitkan bukaan katup uap. (3) Konfirmasi arah koreksi melawan perubahan awal (umpan balik negatif) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban pabrik tiba-tiba bertambah sehingga kecepatan poros uap turun, ke arah mana bola governor bergerak dan bagaimana bukaan katup berubah? Latihan: jelaskan alur sebab-akibatnya. (Kunci: bola turun mendekati poros, tuas membuka katup uap lebih lebar agar kecepatan pulih).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian desain mekanis governor industri modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan intuisi mekanis dengan konsep umpan balik negatif Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem kendali otomatis baru dimulai setelah ditemukannya mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>C. Tujuan Rekayasa: Akurasi, Kecepatan, dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tiga sasaran utama kinerja yang sering saling bertentangan dalam desain kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tradeoff antara respons cepat, galat tunak kecil, dan ketahanan terhadap osilasi.</p>
  <h4>Poin bahasan</h4><p>Tiga kriteria dasar [S3]: respons transien (cepat dan teredam), galat keadaan tunak (<em>steady-state error</em>), dan stabilitas mutlak maupun relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat sistem $e(t) = r(t) - y(t)$; galat tunak $e_{ss} = \lim_{t \to \infty} e(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan batas toleransi galat tunak untuk produk atau proses. (2) Tetapkan batas waktu tanggap dan overshoot maksimum yang aman bagi mekanisme. (3) Verifikasi bahwa sistem tetap stabil sebelum mengejar kecepatan ekstrem [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lengan penempat memindahkan beban dalam 0,4 s tetapi berayun 15% melewati target sehingga menabrak bingkai. Latihan: kriteria kinerja mana yang gagal dipenuhi? (Kunci: redaman/kestabilan transien akibat overshoot berlebih).</p>
  <h4>Batas Cakupan</h4><p>Analisis matematis pole-zero dan root locus untuk stabilitas tidak dibahas dalam buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mengantar ke perbandingan loop terbuka dan tertutup pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan penguatan pengendali terus-menerus hanya demi memperkecil galat tanpa mempedulikan risiko osilasi.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Umum Sistem Kendali</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan sistem berdasarkan jumlah sinyal, sifat waktu, dan kelinieran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan SISO vs MIMO, kontinu vs diskrit, serta linear vs non-linear pada mesin nyata.</p>
  <h4>Poin bahasan</h4><p>Taksonomi SISO/MIMO [S1][S2], waktu kontinu vs waktu diskrit (berbasis sampling), LTI vs non-linear, serta regulator (setpoint tetap) vs servomekanisme (pelacakan).</p>
  <h4>Definisi &amp; notasi</h4><p>SISO: 1 input, 1 output. MIMO: banyak input, banyak output. Regulator: $r(t)$ konstan; servo: $r(t)$ berubah terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah aktuator dan sensor yang dikendalikan bersama (SISO atau MIMO). (2) Tentukan apakah sinyal acuan diam (regulator) atau bergerak (servo). (3) Periksa apakah komponen mengalami saturasi atau gesekan kering (non-linear) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kendali suhu ruang server (setpoint 22&deg;C tetap, 1 pendingin) dan pelacak posisi sumbu-X printer 3D. Latihan: klasifikasikan keduanya sebagai regulator atau servo. (Kunci: server = regulator; sumbu-X printer = servo).</p>
  <h4>Batas Cakupan</h4><p>Fokus buku ini terbatas pada sistem SISO linear waktu kontinu.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas ruang lingkup bagi diagram blok Bab 6&ndash;8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kendali motor DC berbeban besar selalu linear padahal driver memiliki batas tegangan saturasi.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Perancangan Kendali Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan urutan tahapan rekayasa dari spesifikasi kebutuhan hingga pengujian di plant nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan enam langkah desain sistem kendali konseptual.</p>
  <h4>Poin bahasan</h4><p>Tahapan perancangan menurut [S2][S3]: spesifikasi kinerja, pemodelan konseptual, pemilihan arsitektur (terbuka/tertutup), penentuan elemen, simulasi, dan verifikasi uji fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop desain berulang (iteratif): jika uji simulasi gagal spesifikasi, kembali perbaiki arsitektur atau parameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis spesifikasi kuantitatif (target nilai, toleransi, batas daya). (2) Pilih antara loop terbuka atau tertutup berdasarkan tingkat gangguan. (3) Buat diagram blok elemen sebelum memilih perangkat keras sensor dan aktuator [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi langsung membeli katup dan sensor tanpa menulis spesifikasi rentang suhu maupun akurasi yang diperlukan. Latihan: langkah awal apa yang terlewat dan apa risikonya? (Kunci: spesifikasi kinerja terlewat; berisiko sensor di luar rentang ukur atau aktuator kurang daya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail simulasi numerik perangkat lunak seperti MATLAB/Simulink.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mempersiapkan perbandingan mendalam di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke pengkabelan perangkat keras tanpa menggambar arsitektur blok sistem terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Kendali Loop Terbuka (Open-Loop)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah karakteristik sistem tanpa umpan balik, alasan kesederhanaan dan kecepatannya, serta kerentanannya terhadap gangguan dan perubahan parameter.</p>
  <details>
  <summary><h3>A. Struktur dan Aliran Sinyal Loop Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur kendali searah dari masukan perintah menuju keluaran proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan membaca diagram blok sistem loop terbuka secara akurat.</p>
  <h4>Poin bahasan</h4><p>Aliran sinyal satu arah: Masukan &rarr; Pengendali &rarr; Aktuator &rarr; Plant &rarr; Keluaran [S1]; tidak adanya jalur pembacaan sensor untuk koreksi otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan input-output loop terbuka: $Y(s) = G_c(s) G_p(s) R(s)$ tanpa pengurangan umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan komponen dari sinyal perintah hingga hasil fisik. (2) Kalikan seluruh penguatan blok searah untuk memperoleh hubungan masukan-keluaran. (3) Pastikan tidak ada percabangan kembali ke summing junction [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pemanas memiliki pengendali $K = 2$ dan plant $G_p = 5$ (V ke &deg;C). Latihan: berapa keluaran suhu nominal bila sinyal masukan $r = 10$ V? (Kunci: $y = 2 \times 5 \times 10 = 100$ &deg;C).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas perilaku tunak aljabar sederhana, belum masuk domain transien kompleks.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan terminologi Bab 1A ke analisis gangguan di Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem yang memakai timer atau PLC otomatis berarti loop tertutup padahal tidak membaca sensor proses.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan Biaya, Kesederhanaan, dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan banyak peralatan rumah tangga dan mesin sederhana tetap memakai loop terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi situasi industri saat loop terbuka justru lebih unggul secara ekonomis.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan sensor mahal, perawatan rendah, serta tidak adanya potensi ketidakstabilan akibat umpan balik salah fase [S2][S3]; contoh mesin cuci berbasis timer, pemanggang roti, dan konveyor kecepatan tetap ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop terbuka stabil secara bawaan selama plant dan pengendali masing-masing stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah gangguan lingkungan kecil dan dapat diprediksi. (2) Evaluasi biaya sensor dibanding toleransi cacat produk. (3) Pilih loop terbuka bila akurasi kalibrasi awal sudah memadai dan risiko keamanan rendah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pemanggang roti memanaskan elemen selama 90 detik tanpa sensor warna roti. Latihan: sebutkan dua keuntungan arsitektur ini dibanding pemanggang berumpan balik optik. (Kunci: biaya manufaktur jauh lebih rendah dan tidak mudah gagal akibat sensor kotor oleh remah roti).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aplikasi keselamatan kritis yang wajib memverifikasi kondisi keluaran.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding seimbang bagi Bab 3 (Loop Tertutup).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem loop terbuka selalu buruk dan tidak layak digunakan di industri.</p>
  </details>
  <details>
  <summary><h3>C. Kerentanan terhadap Gangguan dan Pergeseran Parameter</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kesalahan keluaran akibat gangguan beban atau penuaan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi keluaran loop terbuka saat penguatan plant berubah 10%.</p>
  <h4>Poin bahasan</h4><p>Kegagalan kompensasi gangguan eksternal ($d$) [S1][S4]; sensitivitas penuh sebesar 100% terhadap variasi plant; perlunya kalibrasi manual berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas loop terbuka terhadap plant: $S_{G}^{T_{\text{OL}}} = \frac{\partial T/T}{\partial G/G} = 1$ (perubahan diteruskan utuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung penguatan nominal $T_{\text{OL}} = K \cdot G_{\text{nom}}$. (2) Ubah $G$ sesuai toleransi komponen atau beban. (3) Hitung selisih persentase keluaran terhadap target awal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem $K = 9$, $G_{\text{nom}} = 2$, keluaran nominal $18 r$. Jika tegangan catu melemah sehingga $G$ naik $10\%$ menjadi $2{,}2$, berapa persen perubahan keluaran loop terbuka? Latihan: hitung galatnya. (Kunci: $(9 \times 2{,}2)/(9 \times 2) - 1 = +10{,}0\%$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran statis (penguatan DC), bukan gangguan impulsif cepat.</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan langsung dengan angka sensitivitas loop tertutup pada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kalibrasi loop terbuka sekali di laboratorium lalu berharap akurasinya bertahan sepanjang umur pakai mesin.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan pada Kalibrasi dan Akurasi Model</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa kendali loop terbuka bergantung mutlak pada ketepatan tabel kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara kualitas karakterisasi plant dengan galat sistem terbuka.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>inversi model</em> ideal $G_c \approx 1/G_p$ [S4]; contoh motor stepper tanpa encoder; bahaya <em>lost steps</em> yang tidak terdeteksi sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat akurat loop terbuka: $G_c \cdot G_p = 1$ pada seluruh rentang operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur kurva respons plant di berbagai titik kerja. (2) Simpan faktor koreksi atau tabel pulsa pada pengendali. (3) Jadwalkan pemeriksaan ulang kalibrasi apabila komponen mekanis aus [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Printer 3D loop terbuka mengasumsikan 80 langkah stepper = 1 mm gerak sabuk. Jika sabuk kendor dan kehilangan 3% langkah dalam gerak 100 mm, berapa posisi aktualnya? Latihan: hitung galat posisi. (Kunci: 97 mm, galat tertinggal 3 mm tanpa pernah dikoreksi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi backlash perangkat lunak tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi beralih ke sensor dan umpan balik Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor stepper pasti selalu tepat posisi berapa pun beban torsi yang dipasang.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Sistem Loop Terbuka Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengamati penerapan loop terbuka di fasilitas manufaktur dan utilitas harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tiga contoh nyata: katup pewaktu irigasi, lampu lalu lintas siklus tetap, dan pengering tangan berwaktu.</p>
  <h4>Poin bahasan</h4><p>Studi kasus singkat dan alasan ketidakhadiran umpan balik pada masing-masing sistem [S1][S3]; identifikasi satu gangguan utama yang bisa merusak kinerjanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap contoh dipetakan dalam tupel $(r, u, y, d)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar alur kerja masing-masing alat. (2) Tunjukkan elemen pewaktu/pengatur sebagai pengganti sensor. (3) Sebutkan perubahan minimal untuk mengubahnya menjadi loop tertutup [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu lalu lintas berbasis timer tetap menyala hijau 40 detik meski jalur tersebut kosong sementara jalur silang macet. Latihan: sensor apa yang paling tepat ditambahkan untuk mengubahnya menjadi loop tertutup? (Kunci: sensor kepadatan kendaraan/inductive loop atau kamera lalu lintas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi lalu lintas kota.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka pembahasan loop tertutup di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi cuaca/hujan saat menilai kinerja sistem irigasi berbasis timer murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Kendali Loop Tertutup (Closed-Loop)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arsitektur berumpan balik yang membandingkan keluaran aktual terhadap target acuan sehingga sistem dapat mengoreksi kesalahannya secara otomatis.</p>
  <details>
  <summary><h3>A. Arsitektur Dasar dan Jalur Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur tertutup yang terus mengukur dan mengoreksi keluaran sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar diagram blok lengkap loop tertutup beserta tanda minus di summing junction.</p>
  <h4>Poin bahasan</h4><p>Peran jalur maju (<em>forward path</em>) dan jalur balik (<em>feedback path</em>) [S1][S2]; perbandingan terus-menerus antara setpoint dan nilai terukur; sifat koreksi mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih loop tertutup umpan balik negatif: $T = \frac{G_{\text{fwd}}}{1 + G_{\text{fwd}} H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung sinyal galat $e = r - H \cdot y$. (2) Kalikan galat dengan penguatan maju $G_{\text{fwd}}$ untuk memperoleh $y$. (3) Pecahkan persamaan aljabar untuk menyatakan rasio $y/r$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah loop memiliki $G_{\text{fwd}} = 10$ dan $H = 0{,}4$. Latihan: hitung penguatan loop tertutup $T = y/r$. (Kunci: $10 / (1 + 10 \times 0{,}4) = 10 / 5 = 2{,}00$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penguatan negatif; kasus umpan balik positif dibahas terpisah pada Bab 4E.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2A ke detail elemen fisik pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Salah menaruh tanda tambah pada penjumlahan umpan balik sehingga menurunkan rumus penguatan yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Sinyal Galat dan Aksi Penggerak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan galat sejati terhadap sinyal aktuasi pada sistem non-unity feedback.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai $e_{\text{true}}$ dan $e_a$ ketika sensor memiliki penguatan $H \ne 1$.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>unity feedback</em> ($H=1$) vs <em>non-unity feedback</em> ($H \ne 1$) [S3]; peran skala penguatan sensor (mis. termokopel atau tachogenerator) agar satuan kedua input summing junction sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat sejati $e = r - y$; sinyal penggerak (<em>actuating signal</em>) $e_a = r - H \cdot y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan satuan $r$ dan $H \cdot y$ identik (mis. sama-sama Volt). (2) Hitung keluaran $y = G r / (1 + GH)$. (3) Evaluasi selisih $e_a = r - Hy$ dan $e = r - y$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem non-unity memiliki $r = 10$, $G = 4$, dan $H = 0{,}5$. Latihan: hitung $y$, $e_a$, dan $e_{\text{true}}$. (Kunci: $y = 40/3 \approx 13{,}333$; $e_a = 10 - 6{,}667 = 3{,}333$; $e_{\text{true}} = 10 - 13{,}333 = -3{,}333$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi sinyal analog-ke-digital ADC mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penting untuk reduksi diagram blok di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran summing junction selalu sama dengan galat fisik sebenarnya pada sistem dengan $H \ne 1$.</p>
  </details>
  <details>
  <summary><h3>C. Loop Tertutup Manual vs Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan operator manusia sebagai pengontrol dengan instrumen otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi mata, otak, dan tangan operator ke blok sensor, pengendali, dan aktuator.</p>
  <h4>Poin bahasan</h4><p>Analogi klasik mengemudikan mobil atau mengatur keran pancuran air hangat [S1][S2]; keterbatasan waktu reaksi dan kelelahan manusia dibanding pengendali otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Mata &equiv; Sensor ($H$); Otak &equiv; Controller ($G_c$); Tangan/Otot &equiv; Actuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati aktivitas kendali harian seperti menjaga jarak kendaraan. (2) Pisahkan tahap pengamatan, pengambilan keputusan, dan pelaksanaan. (3) Ganti tiap tahap dengan padanan perangkat keras rekayasa [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pengemudi menjaga kecepatan mobil 80 km/jam di jalan menanjak dengan menginjak pedal gas lebih dalam saat melihat speedometer turun. Latihan: elemen apa yang bertindak sebagai gangguan dan sensor? (Kunci: kemiringan tanjakan = gangguan; mata dan speedometer = sensor).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek psikologi ergonomika atau faktor manusia lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan judul buku dengan intuisi fisik sebelum Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa manusia pun rentan mengalami keterlambatan (time delay) yang dapat memicu osilasi kemudi.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan dan Harga yang Harus Dibayar</h3></summary>
  <p><strong>Catatan:</strong> Menimbang secara adil kelebihan akurasi loop tertutup terhadap tambahan biaya dan risiko osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel keputusan loop tertutup vs terbuka berdasarkan kompleksitas dan risiko.</p>
  <h4>Poin bahasan</h4><p>Keunggulan: toleransi gangguan, ketahanan terhadap variasi parameter, akurasi pelacakan [S2][S4]. Biaya tambahan: sensor, kabel, rangkaian pengkondisi sinyal, risiko ketidakstabilan, serta derau sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Tradeoff inti: penurunan sensitivitas sebanding dengan faktor $(1 + L)$, namun stabilitas bergantung pada fase dari $L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi biaya total sensor dan perangkat lunak tambahan. (2) Evaluasi konsekuensi bila sensor putus atau memberi sinyal palsu. (3) Gunakan loop tertutup bila gangguan signifikan atau keselamatan menuntut verifikasi nyata [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggerak pintu otomatis lift, mengapa loop tertutup wajib dipakai meskipun lebih mahal daripada timer terbuka? Latihan: sebutkan dua alasan teknis. (Kunci: mencegah pintu menutup saat ada halangan/gangguan dan memastikan posisi tertutup rapat secara terverifikasi).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kegagalan sensor tingkat lanjut dibahas pada studi kasus keselamatan.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke analisis matematis empat efek umpan balik negatif di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem berumpan balik pasti selalu lebih baik tanpa mempertimbangkan risiko sensor rusak.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi Feedforward dan Feedback</h3></summary>
  <p><strong>Catatan:</strong> Mengenal cara menggabungkan keunggulan respons cepat terbuka dengan akurasi tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual bagaimana feedforward mengatasi gangguan terukur sebelum keluaran menyimpang.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja <em>feedforward</em> sebagai kompensasi proaktif [S4]; syarat utama: gangguan harus dapat diukur langsung (mis. suhu udara masuk pada heat exchanger); peran feedback menyapu sisa kesalahan model.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kendali total: $u = u_{\text{ff}}(d) + u_{\text{fb}}(e)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi gangguan utama yang bisa diukur sebelum memengaruhi plant. (2) Rancang penguatan kompensasi awal $u_{\text{ff}}$ untuk melawan gangguan tersebut. (3) Biarkan loop feedback menangani sisa galat akibat ketidakpastian model [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemanas air kontinu, laju aliran air masuk ($d$) diukur oleh flowmeter untuk segera menyesuaikan daya pemanas sebelum suhu keluar turun. Latihan: komponen mana yang bekerja secara feedforward dan mana yang feedback? (Kunci: flowmeter ke daya = feedforward; sensor suhu keluar ke daya = feedback).</p>
  <h4>Batas Cakupan</h4><p>Perancangan filter feedforward dinamis kompleks berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebagai jembatan menuju analisis dampak umpan balik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira feedforward saja dapat menghilangkan seluruh galat tanpa bantuan feedback.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Efek Umpan Balik Negatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara aljabar bagaimana umpan balik negatif memperkecil sensitivitas parameter, meredam gangguan beban, memunculkan derau pengukuran, serta mempengaruhi stabilitas.</p>
  <details>
  <summary><h3>A. Penguatan Loop (Loop Gain) dan Faktor Pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan besaran sentral $L$ yang mengatur seluruh keunggulan sekaligus risiko feedback.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penguatan loop terbuka $L = K G H$ dan faktor selisih pengembalian $(1+L)$.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>loop gain</em> $L = G_c G_p H$ [S1][S4]; peran faktor $(1+L)$ sebagai pembagi sensitivitas dan gangguan; intuisi bahwa $L \gg 1$ mendekatkan keluaran $y$ ke $r/H$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L = G_c G_p H$; faktor perbedaan pengembalian (<em>return difference</em>) = $1 + L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Putus jalur umpan balik secara konseptual tepat sebelum summing junction. (2) Kalikan seluruh penguatan mengelilingi loop untuk mendapatkan $L$. (3) Hitung faktor $(1 + L)$ sebagai ukuran kekuatan umpan balik [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah loop memiliki $G_c = 9$, $G_p = 2$, dan $H = 1$. Latihan: hitung $L$, $(1+L)$, dan nilai penguatan tertutup $T$. (Kunci: $L = 18$; $1+L = 19$; $T = 18/19 \approx 0{,}9474$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penguatan skalar/frekuensi rendah; respons fase frekuensi tinggi tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi variabel kunci bagi Subbab 4B, 4C, dan 4D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penguatan loop $L$ dengan penguatan maju $G_c G_p$ saat $H \ne 1$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Sensitivitas terhadap Variasi Plant</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif bagaimana feedback meredam akibat penuaan komponen atau perubahan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio sensitivitas $S_G^T$ dan membandingkannya dengan loop terbuka.</p>
  <h4>Poin bahasan</h4><p>Definisi sensitivitas logaritmik Bode [S2][S4]: $S_G^T = \frac{\partial T/T}{\partial G/G} = \frac{1}{1+L}$; perbandingan langsung dengan loop terbuka ($S=1$); implikasi terhadap penghematan toleransi komponen mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_G^T = \frac{1}{1 + G_c G_p H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan nilai penguatan loop $L$ nominal. (2) Hitung sensitivitas tertutup $S_G^T = 1/(1+L)$. (3) Kalikan dengan persentase perubahan plant untuk mengestimasi perubahan keluaran [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loop $K = 9, G_{\text{nom}} = 2, H = 1$ ($L=18$), $G$ berubah $+10\%$ menjadi $2{,}2$. Latihan: hitung $S_G^T$ dan persentase perubahan aktual keluaran tertutup $T$. (Kunci: $S_G^T = 1/19 \approx 0{,}0526$; $T_{\text{baru}} = 19{,}8/20{,}8 = 0{,}9519$, naik hanya $0{,}48\%$ dibanding $10\%$ di loop terbuka).</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk perubahan kecil (linierisasi turunan parsial).</p>
  <h4>Keterkaitan</h4><p>Memperkuat temuan Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap umpan balik juga menekan sensitivitas terhadap perubahan penguatan sensor $H$ (padahal $S_H^T \approx -1$ bila $L \gg 1$).</p>
  </details>
  <details>
  <summary><h3>C. Pelemahan Gangguan Eksternal (Disturbance Rejection)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana loop tertutup menekan dampak gangguan beban pada plant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih dari titik gangguan $D$ ke keluaran $Y$ dan menghitung faktor peredamannya.</p>
  <h4>Poin bahasan</h4><p>Titik masuk gangguan beban setelah pengendali atau di keluaran plant [S2][S3]; perbandingan peredaman antara penguatan loop rendah dan tinggi; batas fisik aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gangguan keluaran: $\frac{Y}{D} = \frac{1}{1 + G_c G_p H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setel referensi $R = 0$ (prinsip superposisi linear). (2) Selesaikan aliran sinyal dari $D$ ke keluaran $Y$. (3) Bandingkan amplitudo gangguan di keluaran terhadap amplitudo tanpa feedback [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gangguan beban memberi lonjakan sinyal $D = 1{,}0$ unit di keluaran. Pada loop dengan $L = 18$, berapa besar pengaruh gangguan tersebut di keluaran tertutup? Latihan: hitung nilai dan faktor peredamannya. (Kunci: $1/19 \approx 0{,}0526$ unit, diredam $19\times$ lipat).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan efek saturasi aktuator jika gangguan terlalu besar.</p>
  <h4>Keterkaitan</h4><p>Akan diterapkan pada studi kecepatan motor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa gangguan yang masuk di depan aktuator masih tetap diperkuat oleh plant sebelum ditekan oleh $(1+L)$.</p>
  </details>
  <details>
  <summary><h3>D. Tradeoff Derau Pengukuran (Measurement Noise)</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap sisi gelap umpan balik negatif: penguatan tinggi meneruskan derau sensor ke keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penguatan jalur derau sensor $N$ menuju keluaran $Y$ pada loop ber-gain tinggi.</p>
  <h4>Poin bahasan</h4><p>Jalur masuk derau listrik/getaran pada sensor $H$ [S4]; persamaan $Y/N = -L / (1+L)$; konflik fundamental antara pelemahan gangguan ($L$ besar) dan penolakan derau ($L$ kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{Y}{N} = \frac{-G_c G_p H}{1 + G_c G_p H} \approx -1$ ketika $L \gg 1$ (untuk $H=1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setel $R = 0$ dan $D = 0$, lalu masukkan sinyal derau $N$ pada jalur sensor. (2) Turunkan rasio $Y/N$. (3) Amati bahwa pada frekuensi derau tinggi, sinyal pengontrol harus difilter agar aktuator tidak bergetar kasar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk loop dengan $L = 18$ dan $H = 1$, berapa fraksi derau pengukuran $N$ yang lolos langsung ke keluaran $Y$? Latihan: hitung $Y/N$. (Kunci: $-18/19 \approx -0{,}9474$, artinya hampir $95\%$ derau diteruskan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter low-pass Butterworth untuk peredaman derau.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan kebutuhan penyaringan sensor Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menghadapi sinyal keluaran bergetar akibat derau sensor dengan cara menaikkan gain kontrol lebih tinggi lagi.</p>
  </details>
  <details>
  <summary><h3>E. Umpan Balik Positif vs Negatif dan Stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penguatan yang menstabilkan dari penguatan yang memicu lonjakan tak terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbedaan keluaran loop negatif vs positif dan mengenali kondisi singularitas $1 - GH = 0$.</p>
  <h4>Poin bahasan</h4><p>Persamaan umpan balik positif $T = G / (1 - GH)$ [S1]; contoh positif yang berguna (osilator, rangkaian pemicu Schmitt/histeresis) vs efek buruk (pelarian termal, akustik <em>howling</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Negatif: $T_- = \frac{G}{1+GH}$. Positif: $T_+ = \frac{G}{1-GH}$ (meledak saat $GH \to 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa tanda di summing junction ($-$ untuk negatif, $+$ untuk positif). (2) Substitusi nilai $G$ dan $H$ ke rumus yang sesuai. (3) Pastikan penyebut tidak mendekati nol untuk menjaga stabilitas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan sistem $G = 0{,}8$ dan $H = 0{,}5$ pada mode umpan balik negatif versus positif. Latihan: hitung keduanya. (Kunci: negatif = $0{,}8/1{,}4 \approx 0{,}5714$; positif = $0{,}8/0{,}6 \approx 1{,}3333$).</p>
  <h4>Batas Cakupan</h4><p>Analisis stabilitas kutub kompleks bidang-s (Routh-Hurwitz) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung ke efek histeresis kendali on-off Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Salah menyambung polaritas kabel sensor termokopel atau encoder sehingga umpan balik negatif berubah menjadi positif dan merusak mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Elemen Fisik Sistem Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima komponen penyusun setiap sistem kendali otomatis di lapangan: plant, sensor/transduser, controller, actuator, dan summing junction.</p>
  <details>
  <summary><h3>A. Plant (Proses yang Dikendalikan)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali objek fisik utama beserta karakteristik kelembaman dan batas operasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi variabel energi utama dan batasan fisik dari plant mekanis, termal, atau fluida.</p>
  <h4>Poin bahasan</h4><p>Pengertian plant/proses [S1][S2]; contoh tangki fluida, oven pemanas, motor DC, dan suspensi kendaraan; parameter batas maksimum (suhu, torsi, tekanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Plant dimodelkan sebagai blok $G_p$ yang mengubah masukan fisik aktuator menjadi keluaran proses $y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan batas ruang kontrol di sekeliling objek fisik. (2) Sebutkan besaran masukan dan keluaran energi pada batas tersebut. (3) Catat konstanta waktu kualitatif (cepat seperti listrik vs lambat seperti termal) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam sistem pemanas ruang pengering, mana yang disebut plant: termokopel, relay solid-state, atau ruang pengering berisi udara? Latihan: tentukan beserta alasannya. (Kunci: ruang pengering, karena suhu udaranya merupakan besaran yang ingin dikendalikan).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan matematis rinci persamaan diferensial plant dibahas di Buku 70.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3A ke rincian perangkat keras lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan definisi plant dengan aktuator yang memasok energi kepadanya.</p>
  </details>
  <details>
  <summary><h3>B. Sensor dan Transduser Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran sensor dalam mengubah besaran fisik keluaran menjadi sinyal standar yang terbaca pengendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sensor berdasarkan rentang ukur, akurasi, linearitas, resolusi, dan waktu respons.</p>
  <h4>Poin bahasan</h4><p>Rantai pengukuran: sensor &rarr; pengkondisi sinyal (amplifier/filter) &rarr; output sinyal standar (4&ndash;20 mA, 0&ndash;10 V, pulsa encoder) [S3]; parameter penting: <em>accuracy, hysteresis, noise, bandwidth</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan sensor ideal: $H = \frac{\Delta y_{\text{sinyal}}}{\Delta y_{\text{fisik}}}$ (mis. V/rpm atau mA/&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan rentang ukur minimum dan maksimum plant ditambah margin $20\%$. (2) Pastikan waktu respons sensor jauh lebih cepat dibanding dinamika plant. (3) Hitung faktor skala konversi $H$ agar satuan di summing junction konsisten [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tachogenerator mengeluarkan tegangan 0&ndash;10 V untuk rentang kecepatan motor 0&ndash;2000 rpm. Latihan: hitung penguatan statis sensor $H$ dalam satuan V/rpm. (Kunci: $H = 10 / 2000 = 0{,}005$ V/rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika semikonduktor internal sensor atau perancangan sirkuit pengkondisi sinyal PCB.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan isu derau pengukuran di Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor suhu berselubung tebal dengan respons lambat pada sistem yang membutuhkan kontrol cepat sehingga memicu osilasi.</p>
  </details>
  <details>
  <summary><h3>C. Controller (Otak Pemroses Keputusan)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tugas unit pengendali dalam menghitung sinyal perintah berdasarkan galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan peran komparator, pengendali analog, PLC sederhana, dan mikrokontroler.</p>
  <h4>Poin bahasan</h4><p>Fungsi inti controller $G_c$ [S2]: menerima galat $e$, menerapkan hukum kendali (on-off, proporsional, dll.), dan mengeluarkan sinyal berdaya rendah menuju aktuator; pembatasan sinyal (anti-saturasi/clamp).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal keluaran controller $u_c = f(e)$ umumnya berada pada level daya rendah (0&ndash;5 V, 0&ndash;10 V, atau 4&ndash;20 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan antarmuka masukan controller kompatibel dengan keluaran sensor. (2) Terapkan pembatasan batas atas/bawah (<em>clamping</em>) sesuai rentang kerja aktuator. (3) Verifikasi kecepatan eksekusi loop jauh melebihi laju perubahan plant [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Controller digital mengeluarkan nilai 0&ndash;100% ke driver katup yang menerima arus 4&ndash;20 mA. Latihan: berapa miliampere yang dikirim pada nilai perintah $50\%$? (Kunci: $4 + 0{,}5 \times (20 - 4) = 12$ mA).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kode pemrograman C/ladder diagram PLC (milik rumpun PLC/SCADA).</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perangkat penggerak berdaya besar di Subbab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran pin logika mikrokontroler langsung ke beban induktif seperti solenoid atau motor tanpa driver daya.</p>
  </details>
  <details>
  <summary><h3>D. Actuator (Pengubah Sinyal Menjadi Energi Fisik)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana sinyal perintah daya rendah diperkuat untuk menggerakkan proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis aktuator mekanis (motor, solenoid, katup pneumatik, heater SSR) dan keterbatasan saturasinya.</p>
  <h4>Poin bahasan</h4><p>Fungsi penguatan daya aktuator [S1][S3]; fenomena non-linear umum pada aktuator: <em>saturation</em> (batas maksimum), <em>dead zone</em> (zona mati), dan <em>backlash</em> mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas saturasi aktuator: $u_{\text{act}} = \text{sat}(u, u_{\min}, u_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung daya, torsi, atau laju aliran maksimum yang dibutuhkan plant pada beban puncak. (2) Pilih aktuator dengan kapasitas $\ge 1{,}25\times$ beban puncak. (3) Kenali batas gerak dan kecepatan respons (<em>slew rate</em>) aktuator [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Katup pengontrol air terbuka penuh pada aliran 40 L/menit. Controller memerintahkan sinyal setara 55 L/menit akibat galat besar. Latihan: berapa aliran aktual yang masuk tangki dan fenomena apa yang terjadi? (Kunci: 40 L/menit; fenomena saturasi aktuator).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi rangkaian driver H-bridge atau inverter tiga fasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan blok sinyal controller ke masukan fisik plant.</p>
  <h4>Kesalahan umum</h4><p>Merancang hukum kendali linear dengan asumsi aktuator memiliki tenaga tak terbatas tanpa mempertimbangkan batas fisik.</p>
  </details>
  <details>
  <summary><h3>E. Summing Junction dan Pickoff Point</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemodelan titik perbandingan sinyal dan percabangan sinyal dilakukan tanpa kesalahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi tanda polaritas dan satuan pada setiap summing junction serta pickoff point.</p>
  <h4>Poin bahasan</h4><p>Simbol baku summing junction (lingkaran dengan tanda $+$ dan $-$) dan pickoff/takeoff point [S1][S3]; aturan bahwa satu summing junction hanya boleh memiliki satu keluaran tetapi dapat menerima banyak masukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan node summing junction: $e = \sum s_k x_k$, dengan $s_k \in \{+1, -1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan seluruh sinyal masuk ke satu summing junction memiliki satuan dimensi yang sama persis. (2) Tulis tanda polaritas di samping setiap panah masuk. (3) Ingat bahwa pickoff point menyalin sinyal utuh tanpa membagi nilainya [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah summing junction menerima setpoint $r = 12$ V ($+$), umpan balik $b = 9{,}5$ V ($-$), dan kompensasi feedforward $f = 1{,}0$ V ($+$). Latihan: hitung sinyal keluarannya. (Kunci: $12 - 9{,}5 + 1{,}0 = 3{,}5$ V).</p>
  <h4>Batas Cakupan</h4><p>Menjadi aturan dasar bagi aljabar diagram blok Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka bahasa grafis diagram blok di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pickoff point membagi tegangan/sinyal menjadi setengah seperti pembagi arus rangkaian listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Diagram Blok: Bahasa Grafis Sistem Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara merepresentasikan sistem kendali kompleks sebagai susunan blok fungsional yang jelas, terstruktur, dan siap direduksi secara aljabar.</p>
  <details>
  <summary><h3>A. Empat Elemen Dasar Diagram Blok</h3></summary>
  <p><strong>Catatan:</strong> Mengenali fungsi blok, panah sinyal, summing junction, dan pickoff point.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan deskripsi verbal suatu loop industri ke sketsa diagram blok lengkap.</p>
  <h4>Poin bahasan</h4><p>Aturan panah searah (<em>unilateral signal flow</em>) [S1][S2]; makna setiap blok sebagai perkalian fungsi alih masukan menuju keluaran; larangan garis sinyal berpotongan tanpa keterangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan satu blok: $Y = G \cdot X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan semua elemen fisik (plant, sensor, controller, actuator). (2) Gambar tiap elemen sebagai kotak blok terpisah dari kiri ke kanan. (3) Hubungkan dengan panah berlabel nama sinyal dan tambahkan jalur balik sensor [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem memiliki pengendali $G_c$, motor $G_m$, beban $G_L$, dan sensor $H$. Latihan: susun urutan blok jalur maju dari kiri ke kanan. (Kunci: $G_c \to G_m \to G_L$ pada jalur maju; $H$ pada jalur balik dari keluaran menuju summing junction).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram kelistrikan pengkabelan (wiring diagram) IEC.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep elemen fisik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis arus daya AC/DC dan garis sinyal informasi secara tercampur tanpa pemisahan arah.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Kanonik Loop Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membakukan bentuk standar diagram blok untuk analisis cepat seluruh sistem SISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah diagram blok sembarang menjadi bentuk kanonik satu blok maju $G$ dan satu blok balik $H$.</p>
  <h4>Poin bahasan</h4><p>Pengertian <em>canonical form</em> [S1][S3]: $G$ (forward path), $H$ (feedback path), $GH$ (open-loop transfer function), dan $G/(1+GH)$ (closed-loop transfer function).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik: $T = \frac{Y}{R} = \frac{G}{1 \pm GH}$ ($+$ untuk negatif, $-$ untuk positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kelompokkan seluruh blok di jalur maju menjadi satu blok ekuivalen $G$. (2) Kelompokkan seluruh blok di jalur balik menjadi $H$. (3) Terapkan rumus kanonik sesuai tanda summing junction [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem kanonik memiliki $G = 6$, $H = 0{,}5$, dengan umpan balik negatif. Latihan: hitung penguatan loop terbuka $GH$ dan penguatan tertutup $T$. (Kunci: $GH = 3{,}0$; $T = 6 / (1+3) = 1{,}50$).</p>
  <h4>Batas Cakupan</h4><p>Bentuk kanonik mengasumsikan satu masukan referensi utama; gangguan ditangani terpisah lewat superposisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi target akhir dari seluruh proses reduksi di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda $1 + GH$ pada sistem umpan balik positif.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Gangguan dan Masukan Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menangani dua atau lebih masukan independen (referensi $R$ dan gangguan $D$) secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip superposisi untuk menghitung keluaran total akibat $R$ dan $D$ bersamaan.</p>
  <h4>Poin bahasan</h4><p>Asumsi linearitas untuk superposisi [S1][S3]: hitung $Y_R$ dengan $D=0$, lalu hitung $Y_D$ dengan $R=0$, kemudian jumlahkan $Y = Y_R + Y_D$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Y = T_R R + T_D D$, dengan $T_R = \left.\frac{Y}{R}\right|_{D=0}$ dan $T_D = \left.\frac{Y}{D}\right|_{R=0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Matikan seluruh masukan selain $R$ dan hitung $Y_R$. (2) Matikan seluruh masukan selain $D$ dan hitung $Y_D$ (perhatikan blok di depan titik masuk $D$). (3) Jumlahkan keduanya untuk mendapatkan respons total [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loop dengan $G_c=4, G_p=2, H=1$ ($L=8$), $D$ masuk antara $G_c$ dan $G_p$. Latihan: hitung penguatan $T_R$ dan $T_D$. (Kunci: $T_R = 8/9 \approx 0{,}889$; $T_D = G_p/(1+L) = 2/9 \approx 0{,}222$).</p>
  <h4>Batas Cakupan</h4><p>Superposisi tidak berlaku pada sistem non-linear (misalnya saat terjadi saturasi aktuator).</p>
  <h4>Keterkaitan</h4><p>Menguatkan analisis penolakan gangguan Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $Y/D$ dengan memasukkan $G_c$ ke pembilang padahal gangguan masuk sesudah blok $G_c$.</p>
  </details>
  <details>
  <summary><h3>D. Asumsi Non-Loading Antar Blok</h3></summary>
  <p><strong>Catatan:</strong> Memahami syarat fisik agar dua blok kaskade boleh langsung dikalikan $G_1 G_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali efek pembebanan (<em>loading effect</em>) ketika blok kedua menarik arus atau torsi besar dari blok pertama.</p>
  <h4>Poin bahasan</h4><p>Syarat perkalian seri sederhana [S1]: blok kedua tidak membebani blok pertama (impedansi input tinggi / adanya <em>buffer</em> penguat); contoh pembagi tegangan RC bertingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terjadi loading, fungsi alih gabungan $G_{\text{gab}} \ne G_1 \cdot G_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah antara dua elemen fisik terdapat isolasi/buffer penguat daya. (2) Jika ya, kalikan langsung blok seri tersebut. (3) Jika tidak (mis. dua filter RC terhubung langsung), gabungkan pemodelannya dalam satu blok tunggal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua rangkaian RC identik disambung langsung tanpa op-amp buffer. Latihan: apakah fungsi alih totalnya sama dengan kuadrat satu rangkaian RC? (Kunci: tidak, karena arus cabang kedua membebani kapasitor pertama).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesadaran batas asumsi sebelum memakai aljabar blok.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penting saat menerapkan aturan reduksi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dua blok fisik secara langsung padahal elemen kedua menyedot daya besar dari elemen pertama.</p>
  </details>
  <details>
  <summary><h3>E. Dari Diagram Blok ke Implementasi Praktis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterlacakan antara diagram konseptual di atas kertas dengan modul mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi label nama unik dan satuan pada setiap blok dan garis sinyal untuk dokumentasi tim.</p>
  <h4>Poin bahasan</h4><p>Standar penamaan konsisten antara mekanik, elektrik, dan pemrogram firmware [S2]; kegunaan diagram blok untuk melacak titik pengujian (test point) saat troubleshooting.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap garis sinyal wajib mencantumkan simbol dan satuan (mis. $T_{\text{ref}}$ [&deg;C], $V_u$ [V]).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cantumkan satuan fisik di samping setiap panah sinyal utama. (2) Tandai titik uji (<em>test point</em>) tempat multimeter atau osiloskop dapat mengukur sinyal. (3) Dokumentasikan batas rentang sinyal normal pada tiap simpul [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diagram blok kendali level tangki, beri label satuan pada garis error dari sensor tekanan (4&ndash;20 mA) ke pengendali. Latihan: sebutkan manfaat mencantumkan rentang 4&ndash;20 mA langsung pada panah diagram. (Kunci: memudahkan teknisi memverifikasi kesehatan sensor di lapangan dengan kalibrator arus).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum masuk ke prosedur manipulasi aljabar Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk aturan reduksi diagram blok pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggambar diagram blok penuh huruf abstrak tanpa mencantumkan satuan fisik nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aljabar dan Reduksi Diagram Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan seperangkat aturan baku untuk menyederhanakan diagram blok multi-loop menjadi satu fungsi alih tunggal tanpa mengubah hubungan masukan-keluaran sistem.</p>
  <details>
  <summary><h3>A. Aturan Seri, Paralel, dan Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Menguasai tiga aturan reduksi paling dasar yang paling sering muncul di sistem kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan kombinasi kaskade, jalur sejajar, dan loop tertutup tunggal dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Tiga aturan dasar [S1][S3]: Seri ($G_1 G_2$), Paralel ($G_1 \pm G_2$), dan Loop Umpan Balik ($G / (1 \pm GH)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Seri: $G_{\text{eq}} = G_1 G_2$. Paralel: $G_{\text{eq}} = G_1 \pm G_2$. Feedback: $G_{\text{eq}} = \frac{G}{1 \pm GH}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari blok berurutan tanpa cabang di antaranya dan kalikan. (2) Cari dua blok yang berasal dari pickoff sama dan masuk ke summing junction sama, lalu jumlahkan sesuai tanda. (3) Reduksi loop umpan balik terdalam terlebih dahulu [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Blok $G_1 = 3$ dan $G_2 = 5$ terhubung seri, kemudian diparalelkan dengan cabang $G_3 = 4$ (tanda positif). Latihan: hitung penguatan total ekuivalennya. (Kunci: $(3 \times 5) + 4 = 19$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk struktur tanpa persilangan loop yang saling tumpang tindih.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aturan pemindahan titik cabang di Subbab 7B dan 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan blok seri padahal di tengah keduanya masih terdapat pickoff point menuju jalur umpan balik.</p>
  </details>
  <details>
  <summary><h3>B. Memindahkan Summing Junction</h3></summary>
  <p><strong>Catatan:</strong> Menggeser titik penjumlahan melewati blok agar loop yang bersilangan dapat dipisahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor pengali $G$ atau $1/G$ dengan tepat saat menggeser summing junction ke kiri atau kanan blok.</p>
  <h4>Poin bahasan</h4><p>Dua aturan ekuivalensi aljabar [S1][S3]: memindahkan ke belakang (kiri) blok berarti menambahkan blok $1/G$ pada jalur lain; memindahkan ke depan (kanan) blok berarti menambahkan blok $G$ pada jalur lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Geser ke kiri melewati $G$: kalikan sinyal tambahan dengan $1/G$. Geser ke kanan melewati $G$: kalikan sinyal tambahan dengan $G$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis persamaan sinyal keluaran akhir sebelum pergeseran. (2) Geser summing junction melewati blok $G$ untuk menghilangkan persilangan. (3) Tambahkan blok kompensasi ($G$ atau $1/G$) lalu cek kembali bahwa persamaan keluaran tidak berubah [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal $A$ masuk blok $G=4$, lalu dijumlahkan dengan sinyal $B$ di summing junction ($Y = 4A + B$). Jika summing junction digeser ke kiri (sebelum $G=4$), berapa pengali yang wajib dipasang pada jalur $B$? Latihan: hitung nilainya. (Kunci: $1/4 = 0{,}25$, sehingga $Y = 4(A + 0{,}25B) = 4A + B$).</p>
  <h4>Batas Cakupan</h4><p>Hindari pergeseran melewati blok $G$ yang mungkin bernilai nol pada operasi normal.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pemindahan pickoff point di Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara mengalikan $G$ dan membagi $1/G$ saat menggeser summing junction.</p>
  </details>
  <details>
  <summary><h3>C. Memindahkan Pickoff Point</h3></summary>
  <p><strong>Catatan:</strong> Menggeser titik percabangan melewati blok untuk membebaskan blok seri atau paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sinyal cabang tetap bernilai identik setelah pickoff point berpindah posisi.</p>
  <h4>Poin bahasan</h4><p>Aturan pergeseran pickoff point [S1][S3]: menggeser ke depan (kanan) blok $G$ berarti menambah blok $1/G$ di cabang; menggeser ke belakang (kiri) blok $G$ berarti menambah blok $G$ di cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Geser ke kanan melewati $G$: pasang $1/G$ di jalur cabang. Geser ke kiri melewati $G$: pasang $G$ di jalur cabang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat nilai asli sinyal di cabang sebelum pergeseran. (2) Geser pickoff point melewati blok $G$. (3) Pasang kompensator kebalikan di jalur cabang dan verifikasi kesamaan nilai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pickoff point berada sebelum blok $G=5$ sehingga cabang membawa sinyal $X$. Jika pickoff digeser ke sesudah blok $G=5$ (nilai jalur menjadi $5X$), berapa pengali yang harus dipasang di cabang? Latihan: hitung nilainya. (Kunci: $1/5 = 0{,}20$).</p>
  <h4>Batas Cakupan</h4><p>Jangan menggeser pickoff point dan summing junction melewati satu sama lain secara sembarangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik kunci untuk menyelesaikan diagram multi-loop Subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menghafal aturan geser tanpa memverifikasi ulang persamaan aljabar sebelum dan sesudah.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Reduksi Sistem Multi-Loop</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan diagram blok berjenjang secara teratur tanpa terjebak langkah berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan prioritas reduksi dari loop terdalam menuju loop terluar.</p>
  <h4>Poin bahasan</h4><p>Pendekatan terstruktur [S2][S3]: (1) sederhanakan blok seri/paralel nyata, (2) geser pickoff/summing yang menghalangi, (3) reduksi loop minor dalam, (4) ulangi hingga mencapai satu blok tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap langkah wajib menjaga invariansi fungsi alih $Y/R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lingkari semua pasangan seri/paralel/feedback murni yang sudah siap direduksi. (2) Pilih pergeseran paling sedikit untuk membuka loop terdalam. (3) Sederhanakan bertahap sampai menjadi bentuk kanonik [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Loop dalam memiliki $G_2 = 4, H_1 = 0{,}5$ (negatif), lalu diseri dengan $G_1 = 2$, dan dibungkus loop luar unity feedback ($H_2 = 1$). Latihan: hitung penguatan total $Y/R$. (Kunci: loop dalam $= 4/(1+2) = 4/3$; seri $G_1 = 8/3$; loop luar $= (8/3)/(1+8/3) = 8/11 \approx 0{,}7273$).</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem dengan banyak loop saling mengunci, Signal-Flow Graph (Bab 8) jauh lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan efisiensi dengan rumus Mason di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memulai reduksi dari loop luar sebelum menyederhanakan loop minor di dalamnya.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Hasil Reduksi dengan Nilai Uji</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan aljabar kecil yang sulit terlihat dengan substitusi angka sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesamaan hasil diagram blok asli dan hasil reduksi pada satu titik angka uji.</p>
  <h4>Poin bahasan</h4><p>Teknik uji silang (<em>sanity check</em>) numerik [S3]; memilih angka bulat sederhana (mis. $G_1=2, G_2=3, H=1$) dan membandingkan respons keluaran pada kedua diagram.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram asli $D_0$ dan reduksi $D_1$ ekuivalen bila $Y_{D_0}(r_0) = Y_{D_1}(r_0)$ pada angka uji acak.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih nilai numerik berbeda untuk tiap blok (hindari angka 0 dan 1 agar kesalahan tanda/pangkat tidak tersembunyi). (2) Evaluasi nilai tiap simpul pada diagram asli. (3) Pastikan rasio $Y/R$ cocok persis dengan rumus akhir hasil reduksi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila hasil reduksi memberi rumus $G_1 G_2 / (1 + G_1 H)$, uji dengan $G_1=2, G_2=3, H=0{,}5$. Latihan: berapa nilai rasio numerik yang harus cocok pada diagram asli? (Kunci: $6 / (1 + 1) = 3{,}00$).</p>
  <h4>Batas Cakupan</h4><p>Uji satu titik tidak 100% membuktikan kesamaan di semua kasus, tetapi menangkap mayoritas salah tanda/faktor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar ke metode grafis Mason pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan pemeriksaan visual simbolik tanpa uji angka silang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengantar Signal-Flow Graph dan Aturan Mason</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan alternatif ringkas untuk menghitung penguatan sistem multi-loop saling bersentuhan langsung dari grafik sinyal menggunakan rumus Mason.</p>
  <details>
  <summary><h3>A. Anatomi Node dan Branch Signal-Flow Graph</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi diagram blok ke simpul (node) dan panah berbobot (branch).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun signal-flow graph (SFG) yang setara dari sebuah diagram blok multi-loop.</p>
  <h4>Poin bahasan</h4><p>Definisi node (variabel sinyal), branch (penguatan searah), node masukan (<em>source</em>), node keluaran (<em>sink</em>), dan node campuran [S1][S2]; aturan nilai node = jumlah semua cabang masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan node $x_j = \sum_{i} a_{ij} x_i$, dengan $a_{ij}$ penguatan cabang dari node $i$ ke node $j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat satu node untuk setiap sinyal utama (input, output, tiap summing junction). (2) Ganti setiap blok menjadi garis berpanah dengan bobot penguatan blok tersebut. (3) Tambahkan cabang bernilai $-H$ untuk jalur umpan balik negatif [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah summing junction menggabungkan $R$ ($+$) dan umpan balik $H \cdot Y$ ($-$) menjadi $E$. Latihan: tulis bobot panah cabang dari node $R$ ke $E$ dan dari node $Y$ ke $E$. (Kunci: $R \to E$ berbobot $+1$; $Y \to E$ berbobot $-H$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem linear yang direpresentasikan dalam aljabar linier.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan reduksi diagram blok Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan tanda minus pada bobot cabang umpan balik negatif sehingga semua loop dianggap positif.</p>
  </details>
  <details>
  <summary><h3>B. Forward Path, Loop, dan Non-Touching Loops</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi secara sistematis seluruh lintasan maju dan simpal tertutup pada SFG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penguatan lintasan maju $P_k$, loop individu $L_i$, serta pasangan loop tak bersentuhan.</p>
  <h4>Poin bahasan</h4><p>Syarat lintasan tidak melewati satu node lebih dari sekali [S1][S3]; definisi dua loop <em>non-touching</em> (tidak berbagi satu pun simpul yang sama); menghindari double counting loop yang identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-touching loops: himpunan simpul $V(L_a) \cap V(L_b) = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Telusuri semua jalur searah dari node sumber ke node tujuan tanpa mengulang node ($P_k$). (2) Daftarkan seluruh lintasan tertutup unik ($L_i$). (3) Periksa setiap pasangan loop apakah mereka berbagi node; jika tidak, catat sebagai pasangan <em>non-touching</em> [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua loop pada grafik: <code>L1</code> melewati node (2, 3) dengan bobot $-G_1 H_1$, dan <code>L2</code> melewati node (4, 5) dengan bobot $-G_2 G_3 H_2$. Latihan: apakah <code>L1</code> dan <code>L2</code> termasuk <em>non-touching</em>? (Kunci: ya, karena himpunan simpul $\{2,3\}$ dan $\{4,5\}$ tidak beririsan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma komputer pencarian siklus Johnson pada graf raksasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan masukan langsung untuk rumus Mason di Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua loop bersentuhan hanya karena garis panahnya tampak bersebelahan padahal tidak berbagi node.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Penguatan Mason (Mason's Gain Formula)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fungsi alih sistem langsung dalam satu persamaan tanpa menggeser blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus $T = \sum (P_k \Delta_k) / \Delta$ secara akurat pada sistem dua loop tak bersentuhan.</p>
  <h4>Poin bahasan</h4><p>Struktur determinan graf $\Delta = 1 - \sum L_i + \sum L_i L_j - \sum L_i L_j L_k + \dots$ [S1][S2]; makna kofaktor $\Delta_k$ (nilai $\Delta$ setelah semua loop yang menyentuh lintasan $P_k$ dihapus).</p>
  <h4>Definisi &amp; notasi</h4><p>$T = \frac{1}{\Delta} \sum_{k} P_k \Delta_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $\Delta$ dengan tanda selang-seling ($1$, minus tunggal, plus pasangan tak bersentuhan, dst.). (2) Untuk tiap $P_k$, coret loop yang menyentuh node di $P_k$ untuk mendapatkan $\Delta_k$. (3) Jumlahkan $P_k \Delta_k$ lalu bagi dengan $\Delta$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem memiliki $P_1 = G_1 G_2 G_3$ dengan $G_1=2, G_2=3, G_3=4$; dua loop tak bersentuhan $L_1 = -G_1 H_1$ ($H_1=0{,}5$) dan $L_2 = -G_2 G_3 H_2$ ($H_2=0{,}25$), keduanya menyentuh $P_1$ sehingga $\Delta_1 = 1$. Latihan: hitung $P_1, L_1, L_2, \Delta$, dan $T$. (Kunci: $P_1=24$; $L_1=-1$; $L_2=-3$; $\Delta = 1 - (-1-3) + (-1)(-3) = 8$; $T = 24/8 = 3{,}00$).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan rumus Mason pada buku ini dibatasi sebagai pengantar hingga 2&ndash;3 loop.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding kecepatan terhadap reduksi Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku plus hasil kali loop tak bersentuhan ($+L_1 L_2$) di dalam determinan $\Delta$.</p>
  </details>
  <details>
  <summary><h3>D. Kofaktor $\Delta_k$ pada Lintasan Paralel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penanganan kasus ketika satu lintasan maju tidak menyentuh salah satu loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $\Delta_k$ yang berbeda dari 1 saat terdapat cabang sejajar terpisah.</p>
  <h4>Poin bahasan</h4><p>Arti fisik kofaktor [S2][S3]: jika terdapat lintasan tambahan $P_2$ yang melewati jalan pintas tanpa menyentuh loop $L_a$, maka $\Delta_2 = 1 - L_a$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta_k = \Delta$ dengan semua $L_i$ yang beririsan dengan $P_k$ disetel $= 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis kembali daftar seluruh node pada lintasan $P_k$. (2) Setel bobot setiap loop yang memiliki irisan node dengan $P_k$ menjadi nol. (3) Evaluasi sisa ekspresi $\Delta$ untuk memperoleh $\Delta_k$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Graf memiliki $L_1 = -2$ (hanya menyentuh $P_1$, tidak menyentuh $P_2$) dan $L_2 = -1$ (menyentuh $P_1$ dan $P_2$). Latihan: tentukan nilai $\Delta_1$ dan $\Delta_2$. (Kunci: $\Delta_1 = 1$; $\Delta_2 = 1 - (-2) = 3$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kasus dua lintasan paralel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan Mason di Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan semua $\Delta_k = 1$ secara membabi buta tanpa memeriksa irisan node.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Diagram Blok vs SFG</h3></summary>
  <p><strong>Catatan:</strong> Memilih representasi visual terbaik antara keterbacaan fisik dan kecepatan hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan alat yang tepat untuk komunikasi tim vs analisis sistem rumit.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kekuatan [S2]: diagram blok unggul menampilkan komponen fisik bagi insinyur lapangan; SFG unggul mempercepat penurunan persamaan sistem multi-loop bersilangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria praktis: maksimal 2 loop sederhana (Diagram Blok); 3 loop atau lebih saling mengunci (SFG/Mason).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan diagram blok untuk menjelaskan arsitektur alat kepada tim multidisiplin. (2) Konversikan ke SFG sementara bila perhitungan reduksi mulai memakan lebih dari 4 langkah geser. (3) Lakukan uji angka silang pada kedua metode [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem kendali memiliki 3 loop umpan balik yang saling tumpang tindih dengan satu cabang feedforward. Latihan: metode mana yang lebih rawan salah geser manual dan mana yang direkomendasikan untuk menurunkan $Y/R$? (Kunci: reduksi diagram blok rawan salah geser; SFG dengan rumus Mason lebih ringkas dan aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguraian graf bertingkat pada perangkat lunak simbolik.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan alat representasi Bab 6&ndash;8 sebelum masuk ke aksi kendali Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh diagram arsitektur dokumen mesin menjadi SFG abstrak sehingga sulit dipahami teknisi perawatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aksi Kendali On-Off (Bang-Bang) dan Histeresis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk aksi kendali paling sederhana di industri: kendali dua posisi (on-off) serta penambahan pita histeresis untuk mencegah keausan sakelar.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Kendali Dua Posisi (On-Off)</h3></summary>
  <p><strong>Catatan:</strong> Memahami aksi pensaklaran penuh saat galat positif atau negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis persamaan logika pengendali dua posisi tanpa histeresis.</p>
  <h4>Poin bahasan</h4><p>Konsep aktuator hanya memiliki dua keadaan: ON penuh ($u_{\max}$) atau OFF ($u_{\min}$) [S1][S2]; contoh termostat setrika, pemanas air listrik, dan pompa isi tangki sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>$u(t) = u_{\max}$ jika $e(t) \gt 0$; $u(t) = u_{\min}$ jika $e(t) \le 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan setpoint $r$ dan baca keluaran terukur $y$. (2) Hitung tanda galat $e = r - y$. (3) Nyalakan aktuator penuh bila $e \gt 0$ dan matikan penuh bila $e \le 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Termostat akuarium disetel ke 26&deg;C tanpa histeresis. Jika suhu air terbaca 25,9&deg;C lalu 26,0&deg;C, bagaimana status pemanas? Latihan: sebutkan kondisi keluaran pada kedua nilai tersebut. (Kunci: 25,9&deg;C = ON; 26,0&deg;C = OFF).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendali PWM untuk aktuator daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5C ke contoh aksi kendali paling dasar.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan suhu benar-benar diam datar tepat di angka setpoint menggunakan kendali on-off murni.</p>
  </details>
  <details>
  <summary><h3>B. Masalah Chattering akibat Derau Sensor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sakelar mekanis cepat rusak jika on-off tidak memiliki pita mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis siklus ON-OFF liar di sekitar nilai setpoint pada relay mekanis.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>chattering</em> [S1][S4]: derau sensor kecil $\pm 0{,}1$ menyebabkan galat bolak-balik melintasi nol puluhan kali per menit; risiko busur api, keausan kontak relay, dan kelelahan mekanis.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi switching tinggi bila pita histeresis $H_{\text{band}} \lt 2 A_{\text{noise}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati amplitudo derau pembacaan sensor $A_{\text{noise}}$ di kondisi tunak. (2) Bandingkan dengan lebar pita switching. (3) Jika relay berbunyi &ldquo;klik-klik&rdquo; cepat, tambahkan pita histeresis yang melebihi dua kali amplitudo derau [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor suhu memiliki derau acak $\pm 0{,}4$&deg;C dan relay mekanis hanya dirancang tahan 100.000 kali kontak. Latihan: bila derau memicu 10 switching/menit, dalam berapa jam batas umur kontak relay habis? (Kunci: $100\,000 / (10 \times 60) = 166{,}7$ jam $\approx 6{,}9$ hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komponen solid-state relay (SSR) yang tahan switching tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi penambahan histeresis pada Subbab 9C.</p>
  <h4>Kesalahan umum</h4><p>Memasang relay kontaktor mekanis dengan kontrol on-off tanpa histeresis pada sinyal sensor berderau.</p>
  </details>
  <details>
  <summary><h3>C. Desain Histeresis (Differential Gap)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan ambang batas nyala dan ambang batas mati untuk menenangkan siklus switching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $T_{\text{on}}$ dan $T_{\text{off}}$ berdasarkan setpoint dan lebar pita histeresis.</p>
  <h4>Poin bahasan</h4><p>Pengertian <em>differential gap</em> atau <em>deadband</em> [S1][S2]; tradeoff antara umur aktuator (pita lebar = jarang switching) vs akurasi proses (pita sempit = riak suhu kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang nyala $= r - \Delta$; ambang mati $= r + \Delta$; lebar pita total $= 2\Delta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan toleransi variasi proses maksimum $\pm \Delta$ di sekitar setpoint $r$. (2) Nyalakan aktuator saat $y \lt r - \Delta$ dan matikan saat $y \gt r + \Delta$. (3) Pertahankan status sebelumnya saat $y$ berada di dalam zona tengah $[r - \Delta, r + \Delta]$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Oven pengering memiliki setpoint $80$&deg;C dengan histeresis $\pm 2$&deg;C ($\Delta = 2$&deg;C). Latihan: tentukan ambang ON, ambang OFF, serta lebar pita total, dan status oven saat suhu naik dari 79&deg;C ke 81&deg;C. (Kunci: ON di bawah 78&deg;C, OFF di atas 82&deg;C, pita total 4&deg;C; saat naik dari 79 ke 81 tetap ON).</p>
  <h4>Batas Cakupan</h4><p>Histeresis pada sistem inersia besar tetap dapat mengalami overshoot di luar pita ambang.</p>
  <h4>Keterkaitan</h4><p>Akan diterapkan pada studi kasus suhu oven Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis logika <code>if/else</code> tunggal tanpa mengingat status sebelumnya sehingga zona mati tidak berfungsi.</p>
  </details>
  <details>
  <summary><h3>D. Osilasi Batas (Limit Cycle) pada Plant Lambat</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa keluaran kendali on-off selalu berayun di sekitar setpoint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh jeda waktu (time delay) dan inersia termal terhadap amplitudo overshoot.</p>
  <h4>Poin bahasan</h4><p>Sifat alami <em>limit cycle</em> [S4]: pemanas masih melepas sisa panas setelah dimatikan sehingga suhu terus naik melewati $T_{\text{off}}$; bentuk gelombang segitiga/sinusoidal di sekitar $r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo riak total $A_{\text{ripple}} = 2\Delta + \text{overshoot}_{\text{inersia}} + \text{undershoot}_{\text{jeda}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur laju pemanasan dan pendinginan plant di sekitar titik kerja. (2) Perhitungkan tambahan suhu akibat panas sisa elemen setelah arus diputus. (3) Jika riak total melampaui toleransi produk, beralih ke regulator kontinu (Bab 10) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Oven memiliki ambang OFF 82&deg;C namun akibat inersia kumparan panas, suhu masih naik 3&deg;C lagi hingga 85&deg;C sebelum turun. Saat turun melewati 78&deg;C, suhu sempat jatuh ke 76&deg;C. Latihan: berapa riak puncak-ke-puncak aktualnya? (Kunci: $85 - 76 = 9$&deg;C, lebih dari dua kali pita histeresis 4&deg;C).</p>
  <h4>Batas Cakupan</h4><p>Analisis describing function non-linear untuk limit cycle berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas kinerja on-off sehingga pembaca memerlukan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan pita histeresis hingga nol demi menghilangkan overshoot padahal akar masalahnya adalah inersia termal.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Kendali On-Off di Industri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali aplikasi industri yang tetap efektif menggunakan aksi dua posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kelayakan on-off berdasarkan toleransi riak, kecepatan respons, dan jenis aktuator.</p>
  <h4>Poin bahasan</h4><p>Contoh cocok: tangki penampung air domestik, kompresor kulkas, pemanas ruang gudang [S2]; contoh tidak cocok: mesin CNC presisi, penstabil kamera, pengaturan kecepatan motor conveyor sinkron.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pilih: toleransi keluaran besar, aktuator biner (katup solenoid/relay), biaya minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah aktuator memang hanya mendukung status ON/OFF. (2) Bandingkan riak alami limit cycle dengan batas kualitas proses. (3) Jika masih memenuhi syarat, gunakan on-off dengan histeresis agar hemat biaya dan mudah dirawat [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki air cadangan gedung boleh bervariasi antara ketinggian 70% hingga 90% tanpa mengganggu tekanan pipa. Latihan: apakah pompa celup perlu VFD proporsional atau cukup sakelar pelampung on-off? (Kunci: cukup on-off berhisteresis 70%&ndash;90% agar murah dan andal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengaturan sekuensial multi-tahap (lead-lag pump control).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar ke regulator kontinu di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan kontroler canggih berbiaya mahal untuk tangki air sederhana yang hanya memakai pompa on-off.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aksi Kendali Regulator Kontinu (Proporsional)</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari pensaklaran biner ke kendali kontinu proporsional, menjelaskan hubungan antara penguatan proporsional, bias, dan munculnya galat sisa tunak (offset).</p>
  <details>
  <summary><h3>A. Konsep Regulator Kontinu vs On-Off</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kendali proporsional menghasilkan keluaran sehalus galat yang muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kehalusan sinyal aktuator antara kontrol biner on-off dan kontrol proporsional.</p>
  <h4>Poin bahasan</h4><p>Persamaan proporsional $u(t) = K_p e(t) + u_0$ [S1][S2]; penghilangan limit cycle keras pada katup/heater PWM; kebutuhan aktuator variabel (VFD, SSR phase-angle, katup proporsional).</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan proporsional $K_p$; sinyal bias tunak $u_0$; pita proporsional $PB = 100\% / K_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan aktuator dapat menerima sinyal kontinu (0&ndash;100%). (2) Hitung galat $e = r - y$. (3) Keluarkan sinyal proporsional $u = K_p e + u_0$ dengan pembatasan saturasi $[0, 100\%]$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengendali proporsional memiliki $K_p = 4$ %/&deg;C dan $u_0 = 30\%$. Latihan: hitung keluaran $u$ bila galat suhu $e = +5$&deg;C dan saat $e = -2$&deg;C. (Kunci: saat $+5$&deg;C: $30 + 20 = 50\%$; saat $-2$&deg;C: $30 - 8 = 22\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain aksi Integral (I) dan Derivatif (D) lengkap yang menjadi milik Buku 74.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9 ke analisis offset pada Subbab 10B.</p>
  <h4>Kesalahan umum</h4><p>Memasang pengendali proporsional kontinu tanpa menyadari batas aktuator hanya ON/OFF.</p>
  </details>
  <details>
  <summary><h3>B. Pita Proporsional (Proportional Band)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi antara notasi penguatan $K_p$ dan satuan industri pita proporsional $PB$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar rentang galat yang menggerakkan aktuator penuh dari 0% hingga 100%.</p>
  <h4>Poin bahasan</h4><p>Hubungan timbal balik $PB = 100\% / K_p$ [S1]; arti praktis: $PB$ sempit berarti $K_p$ besar (respons agresif), $PB$ lebar berarti $K_p$ kecil (respons lembut).</p>
  <h4>Definisi &amp; notasi</h4><p>$PB (\%) = \frac{100}{K_p}$ (dengan $K_p$ tanpa dimensi pada persen rentang).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca satuan pada lembar data pengendali industri ($K_p$ atau $PB\%$). (2) Konversikan dengan rumus $PB = 100/K_p$. (3) Tafsirkan rentang galat yang memicu saturasi aktuator penuh [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kontroler suhu industri disetel pada pita proporsional $PB = 25\%$. Latihan: berapa nilai penguatan proporsional $K_p$ ekuivalennya? (Kunci: $K_p = 100 / 25 = 4{,}0$).</p>
  <h4>Batas Cakupan</h4><p>Pastikan skala rentang sensor dan aktuator sudah dinormalisasi dalam persen.</p>
  <h4>Keterkaitan</h4><p>Menjadi istilah baku di panel kontroler lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar angka $PB\%$ justru membuat kontroler semakin agresif (padahal sebaliknya).</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Steady-State Error (Offset)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa kendali proporsional murni pada plant standar menyisakan galat tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keluaran tunak $y_{ss}$ dan galat sisa $e_{ss}$ untuk sistem proporsional.</p>
  <h4>Poin bahasan</h4><p>Rumus galat tunak umpan balik satuan: $e_{ss} = r / (1 + K_p G_p)$ [S2][S3]; mengapa $K_p$ harus besar untuk menekan offset, namun dibatasi stabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>$y_{ss} = \frac{K_p G_p}{1 + K_p G_p} r$; $e_{ss} = \frac{1}{1 + K_p G_p} r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalikan $K_p$ dengan penguatan DC plant $G_p$ untuk mendapat $L$. (2) Substitusi ke rumus $y_{ss}$ dan $e_{ss}$. (3) Amati bahwa semakin besar $K_p$, semakin kecil $e_{ss}$ tetapi tidak pernah tepat nol [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loop tangki dengan $r = 1{,}0$ m, $K_p = 4$, $G_p = 0{,}5$, dan $H = 1$. Latihan: hitung $y_{ss}$ dan offset $e_{ss}$. (Kunci: $L=2$; $y_{ss} = 2/3 \approx 0{,}6667$ m; $e_{ss} = 1/3 \approx 0{,}3333$ m).</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap penghapusan offset dengan aksi Integral dibahas mendalam di Buku 74.</p>
  <h4>Keterkaitan</h4><p>Akan digunakan langsung dalam studi kasus level tangki Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ada bug sensor saat sistem proporsional murni berhenti stabil sedikit di bawah setpoint.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Menaikkan Gain $K_p$ terhadap Osilasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas praktis peningkatan $K_p$ dalam menekan offset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa $K_p$ berlebihan memicu osilasi dan ketidakstabilan.</p>
  <h4>Poin bahasan</h4><p>Hubungan $K_p$ tinggi dengan overshoot, waktu naik (*rise time*) cepat, tetapi redaman menurun [S2][S4]; risiko amplifikasi derau sensor pada sinyal aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Tradeoff klasik P-only: offset $\downarrow$ saat $K_p \uparrow$, namun osilasi dan kepekaan derau $\uparrow$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai penyesuaian dari $K_p$ kecil agar sistem aman dan tenang. (2) Naikkan bertahap sambil mencatat penurunan offset dan munculnya overshoot. (3) Berhenti sebelum amplitudo osilasi melampaui batas toleransi mekanis [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pengaturan uji memberi hasil: $K_p=2$ (offset 20%, overshoot 0%) dan $K_p=12$ (offset 4%, overshoot 28%). Latihan: jelaskan mengapa kedua hasil tersebut menunjukkan tradeoff fundamental regulator proporsional. (Kunci: gain besar memangkas offset 5&times; namun memicu overshoot besar karena margin redaman menyempit).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik overshoot bidang-s dan margin fase bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup gambaran dasar aksi P sebelum pengantar singkat aksi lanjutan Subbab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menghajar masalah offset dengan menaikkan $K_p$ ke nilai ekstrem hingga aktuator bergetar dan trip.</p>
  </details>
  <details>
  <summary><h3>E. Gambaran Konseptual Aksi Integral dan Derivatif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sekilas bagaimana aksi I dan D melengkapi kekurangan aksi P tanpa masuk ke desain PID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fungsi kualitatif komponen P (saat ini), I (masa lalu), dan D (laju perubahan).</p>
  <h4>Poin bahasan</h4><p>Konsep tingkat tinggi: I menghapus offset tunak dengan mengakumulasi galat [S1][S2]; D meredam osilasi dengan bereaksi terhadap kemiringan galat; rujukan eksplisit ke Buku 74 untuk desain dan tuning PID.</p>
  <h4>Definisi &amp; notasi</h4><p>P: $K_p e$; I: $K_i \int e\,dt$; D: $K_d \frac{de}{dt}$ (pengenalan notasi saja).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan P sebagai fondasi koreksi cepat. (2) Ketahui bahwa kebutuhan galat tunak nol menuntut penambahan aksi I (dibahas di Buku 74). (3) Ketahui bahwa kebutuhan meredam ayunan cepat memanfaatkan aksi D [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kendali suhu terus tertinggal 2&deg;C di bawah target selama 5 menit karena hanya memakai P, aksi tambahan apa yang secara konseptual menghapus sisa 2&deg;C tersebut? Latihan: jawab dalam satu kalimat. (Kunci: aksi Integral, karena terus mengakumulasi galat sisa sehingga sinyal aktuator naik hingga galat nol).</p>
  <h4>Batas Cakupan</h4><p>Seluruh metode penalaan Ziegler-Nichols, anti-windup, dan derivatif terfilter diserahkan penuh ke Buku 74.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kurikulum dari Buku 69 menuju Buku 74.</p>
  <h4>Kesalahan umum</h4><p>Membahas rumus tuning PID rumit di buku pengantar konsep dasar umpan balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengenalan Respons Transien dan Kinerja Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan kosakata baku untuk menilai kualitas tanggapan waktu suatu loop kendali: cepat, tepat, teredam, atau berayun.</p>
  <details>
  <summary><h3>A. Sinyal Uji Baku (Step, Ramp, Impulse)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan masukan pengujian standar untuk membandingkan kinerja berbagai rancangan kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sinyal uji yang tepat untuk menguji regulator, pelacak kecepatan, dan gangguan singkat.</p>
  <h4>Poin bahasan</h4><p>Definisi *unit step* (perubahan setpoint mendadak), *ramp* (target bergerak konstan), dan *impulse* (gangguan sesaat) [S1][S3]; alasan *step response* menjadi uji paling populer di industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Step: $r(t) = A$ untuk $t \ge 0$; Ramp: $r(t) = v t$; Impulse: durasi sangat singkat berluas satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan perubahan step kecil (mis. 5&ndash;10% rentang) agar aktuator tidak saturasi saat pengujian. (2) Rekam keluaran $y(t)$ terhadap waktu dengan laju sampling memadai. (3) Gunakan profil rekaman untuk membaca metrik transien [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengendali suhu oven normalnya bekerja di 100&deg;C lalu dinaikkan mendadak ke 110&deg;C. Latihan: sinyal uji standar apa yang diwakili perubahan tersebut? (Kunci: sinyal *step* beramplitudo 10&deg;C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Laplace sinyal uji (dibahas di Buku 70/71).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kriteria Bab 1C ke parameter terukur.</p>
  <h4>Kesalahan umum</h4><p>Menguji step terlalu besar (mis. 0% ke 100%) sehingga respons yang terekam didominasi saturasi aktuator.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Naik, Waktu Puncak, dan Waktu Tunak</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kecepatan respons sistem dari grafik tangga (step response).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca nilai $t_r$, $t_p$, dan $t_s$ dari data pengujian keluaran motor atau pemanas.</p>
  <h4>Poin bahasan</h4><p>Definisi *rise time* ($t_r$: 10%&ndash;90% nilai akhir), *peak time* ($t_p$), dan *settling time* ($t_s$: masuk dan menetap dalam pita $\pm 2\%$ atau $\pm 5\%$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pita tunak standar: $\pm 2\%$ atau $\pm 5\%$ di sekitar $y_{ss}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan nilai keadaan tunak $y_{ss}$. (2) Tandai saat kurva melintasi $0{,}1 y_{ss}$ dan $0{,}9 y_{ss}$ untuk menghitung $t_r$. (3) Cari titik waktu terakhir kurva keluar dari pita $[0{,}98 y_{ss}, 1{,}02 y_{ss}]$ sebagai $t_s$ (2%) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor target 1000 rpm mencapai 100 rpm di t=0,1 s, 900 rpm di t=0,5 s, dan menetap di 980&ndash;1020 rpm mulai t=1,4 s. Latihan: tentukan $t_r$ dan $t_s$ (pita 2%). (Kunci: $t_r = 0{,}4$ s; $t_s = 1{,}4$ s).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus analitik $\omega_n$ dan $\zeta$ sistem orde dua penuh.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan metrik overshoot pada Subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Membaca waktu saat kurva *pertama kali* menyentuh target sebagai waktu tunak padahal kurva masih berayun melewati pita 2%.</p>
  </details>
  <details>
  <summary><h3>C. Persentase Overshoot (%OS) dan Redaman</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa jauh keluaran melampaui target sebelum stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase overshoot dari nilai puncak dan nilai akhir tunak.</p>
  <h4>Poin bahasan</h4><p>Rumus dasar $\%OS = (y_{\max} - y_{ss})/y_{ss} \times 100\%$ [S1][S3]; kategori respons kualitatif: *overdamped* (lambat tanpa lewat), *critically damped* (paling cepat tanpa lewat), *underdamped* (berayun).</p>
  <h4>Definisi &amp; notasi</h4><p>$\%OS = \frac{y_{\max} - y_{ss}}{y_{ss}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca nilai puncak tertinggi $y_{\max}$ dari rekaman step response. (2) Bandingkan dengan nilai tunak akhir $y_{ss}$. (3) Hitung $\%OS$ dan periksa apakah aman terhadap batas fisik mesin [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu bejana bereaksi dari 25&deg;C menuju nilai tunak 125&deg;C (kenaikan 100&deg;C) dengan puncak sementara 137&deg;C (kenaikan puncak 112&deg;C). Latihan: hitung persen overshoot relatif terhadap perubahan step. (Kunci: $(112 - 100)/100 \times 100\% = 12{,}0\%$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi grafis lapangan, bukan sintesis akar karakteristik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas redaman dengan stabilitas Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung overshoot terhadap nol mutlak bukan terhadap ukuran langkah perubahan dari nilai awal.</p>
  </details>
  <details>
  <summary><h3>D. Galat Keadaan Tunak (Steady-State Error)</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketepatan akhir sistem setelah respons transien mereda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat absolut dan persentase relatif terhadap setpoint akhir.</p>
  <h4>Poin bahasan</h4><p>Perbedaan $e_{ss} = r - y_{ss}$ untuk sinyal step [S2]; hubungan erat antara galat tunak dan penguatan loop (Bab 4A dan Bab 10C); toleransi akurasi industri.</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{ss} = r_{ss} - y_{ss}$; $\%e_{ss} = \frac{|e_{ss}|}{r_{ss}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tunggu hingga keluaran masuk dalam pita tunak ($t \ge t_s$). (2) Hitung selisih terhadap setpoint target $r$. (3) Nyatakan dalam satuan fisik dan persen [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor diperintahkan berjalan 2,00 m/s dan stabil di 1,92 m/s. Latihan: hitung $e_{ss}$ absolut dan persentasenya. (Kunci: $0{,}08$ m/s atau $4{,}0\%$).</p>
  <h4>Batas Cakupan</h4><p>Konsep Tipe Sistem (Type 0, 1, 2) dan konstanta error $K_p, K_v, K_a$ dibahas di buku kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis offset proporsional Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur galat pada tengah transien lalu melaporkannya sebagai galat tunak.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Lembar Spesifikasi Kinerja Loop</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kebutuhan produk atau mesin menjadi target metrik kendali yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis spesifikasi ringkas berisi batas $t_r$, $t_s$, $\%OS$, dan $e_{ss}$ untuk satu loop.</p>
  <h4>Poin bahasan</h4><p>Format spesifikasi uji terima (<em>acceptance criteria</em>) yang mudah diverifikasi teknisi [S3]; memastikan syarat tidak saling bertolak belakang secara ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi minimum: $(t_r \le t_{r,\max},\ t_s \le t_{s,\max},\ \%OS \le OS_{\max},\ |e_{ss}| \le e_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terjemahkan kebutuhan kualitas produksi ke angka batas kinerja. (2) Tambahkan margin keamanan $10&ndash;20\%$ untuk variasi beban. (3) Cantumkan kondisi awal dan besar step uji standar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis 4 baris spesifikasi kendali untuk lengan pemindah komponen elektronik. Latihan: pastikan mencakup kecepatan, redaman, dan ketepatan akhir. (Kunci: contoh terukur $t_r \le 0{,}3$ s, $t_s \le 0{,}8$ s, $\%OS \le 5\%$, $|e_{ss}| \le 0{,}5$ mm).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 dan mengantar ke konsep stabilitas intuitif Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tolok ukur untuk studi kasus Bab 15&ndash;17.</p>
  <h4>Kesalahan umum</h4><p>Menulis spesifikasi kabur seperti &ldquo;harus cepat dan akurat&rdquo; tanpa mencantumkan angka batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Stabilitas, Keterlambatan, dan Batas Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan arti stabilitas Bounded-Input Bounded-Output secara intuitif, dampak berbahaya waktu tunda transportasi (dead time), serta efek non-linearitas fisik pada loop nyata.</p>
  <details>
  <summary><h3>A. Pengertian Stabilitas BIBO secara Intuitif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sistem stabil, stabil marginal (berosilasi terus), dan tak stabil (meledak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tiga kategori stabilitas dari tampilan grafik keluaran waktu nyata.</p>
  <h4>Poin bahasan</h4><p>Definisi *Bounded-Input Bounded-Output* (BIBO) [S1][S2]: setiap masukan terbatas menghasilkan keluaran terbatas; analogi bola di dasar mangkuk (stabil), permukaan datar (marginal), dan puncak bukit (tak stabil).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabil: amplitudo osilasi meluruh menuju 0 atau nilai tunak tetap. Tak stabil: amplitudo membesar tak terbatas hingga saturasi/kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Berikan gangguan dorongan kecil atau step terbatas pada sistem. (2) Amati apakah keluaran kembali tenang, berayun konstan, atau terus membesar. (3) Segera matikan daya bila amplitudo terus membesar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pengatur posisi kamera diberi step kecil 5&deg;; sudutnya berayun 6&deg;, 8&deg;, 12&deg;, lalu menabrak stopper mekanis. Latihan: klasifikasikan stabilitasnya. (Kunci: tidak stabil).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria aljabar Routh-Hurwitz atau diagram Nyquist.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4E dengan keamanan operasi fisik.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem yang berhenti membentur batas mekanis berarti stabil padahal sebenarnya sedang jenuh tak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Efek Waktu Tunda Transportasi (Dead Time)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa jeda waktu murni menjadi musuh terbesar stabilitas umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak keterlambatan pipa fluida atau konveyor terhadap keterlambatan koreksi.</p>
  <h4>Poin bahasan</h4><p>Contoh nyata dead time $\tau_d$: air panas dari pemanas butuh 15 detik mengalir ke keran, kamera sortir melihat produk 0,5 detik setelah titik pisah [S4]; mengapa loop bereaksi terlambat dan cenderung berosilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dead time transportasi pipa: $\tau_d = \frac{L_{\text{pipa}}}{v_{\text{aliran}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur jarak antara titik aktuasi dan lokasi sensor. (2) Bagi jarak dengan kecepatan aliran/konveyor untuk memperoleh $\tau_d$. (3) Kurangi penguatan pengendali bila $\tau_d$ besar dibanding konstanta waktu plant [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Air mengalir 0,5 m/s melalui pipa sepanjang 6 m dari heater menuju sensor suhu. Latihan: hitung dead time transportasi $\tau_d$. (Kunci: $6 / 0{,}5 = 12{,}0$ detik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensator Smith Predictor.</p>
  <h4>Keterkaitan</h4><p>Akan tampak kembali pada inersia suhu oven Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor suhu terlalu jauh di hilir pipa lalu mencoba memperbaiki keterlambatan dengan menaikkan gain kontrol.</p>
  </details>
  <details>
  <summary><h3>C. Saturasi Aktuator dan Hilangnya Umpan Balik Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa ketika aktuator mentok 100%, sistem sementara bekerja seperti loop terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi saturasi dan membedakan penyebabnya dari kerusakan sensor.</p>
  <h4>Poin bahasan</h4><p>Batas fisik katup, tegangan baterai, dan arus maksimum driver motor [S2][S4]; hilangnya kemampuan koreksi selama sinyal berada di luar rentang linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $u \ge u_{\max}$, perubahan galat kecil tidak lagi mengubah $u_{\text{act}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pantau sinyal keluaran perintah controller saat terjadi gangguan besar. (2) Jika menempel di 0% atau 100% terus-menerus, periksa apakah aktuator kekurangan kapasitas fisik. (3) Pastikan tidak ada bahaya keselamatan saat aktuator jenuh [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Heater 500 W hanya mampu menaikkan suhu ruang maksimal 60&deg;C di atas suhu lingkungan 25&deg;C (maks 85&deg;C). Jika operator menyetel setpoint 100&deg;C, apa yang terjadi? Latihan: jelaskan kondisi loop. (Kunci: aktuator saturasi penuh 100% tetapi suhu berhenti di 85&deg;C; loop kehilangan kendali linier).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi anti-windup integral (dibahas di Buku 74).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5D (Actuator).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan pengendali perangkat lunak ketika sebenarnya kapasitas fisik heater atau motor tidak memadai.</p>
  </details>
  <details>
  <summary><h3>D. Zona Mati (Dead Zone) dan Backlash Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ketidakpekaan mekanis yang menimbulkan kesalahan diam atau osilasi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *dead zone* pada katup/motor dan *backlash* pada pasangan roda gigi.</p>
  <h4>Poin bahasan</h4><p>Gesekan statis (*stiction*) membuat motor tidak bergerak di tegangan rendah; kelonggaran antar gigi menimbulkan keterlambatan saat arah putar berbalik [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar dead zone = ambang perintah minimum sebelum aktuator mulai bergerak nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji kurva input-output lambat naik dan turun untuk melihat selisih jalur (histeresis/backlash). (2) Gunakan komponen mekanis presisi (*anti-backlash nut*) jika toleransi posisi ketat. (3) Kompensasi dead zone secara hati-hati tanpa memicu osilasi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC kecil baru mulai berputar saat diberi tegangan di atas 1,8 V akibat gesekan sikat. Jika galat kecil menghasilkan sinyal perintah 1,2 V, apa perilaku motor? Latihan: jelaskan dampaknya pada galat tunak. (Kunci: motor diam tak bergerak sehingga timbul galat tunak permanen di zona mati).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model gesekan Stribeck rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas mekanis dengan kinerja sistem kendali.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem mekanis selalu merespons secara proporsional dari sinyal 0,01%.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Umpan Balik Terputus atau Polaritas Terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah pencegahan kecelakaan saat kabel sensor bermasalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui konsekuensi putus kabel termokopel atau terbaliknya fasa encoder pada mesin.</p>
  <h4>Poin bahasan</h4><p>Mode gagal kritis: sensor bernilai nol palsu memicu aktuator lari ke daya penuh (<em>runaway</em>); polaritas terbalik mengubah umpan balik negatif menjadi positif [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi putus sensor: standar arus 4&ndash;20 mA memungkinkan deteksi putus kabel ($I \lt 3{,}5$ mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan sinyal 4&ndash;20 mA (live zero) dibanding 0&ndash;10 V untuk mendeteksi kabel putus. (2) Lakukan uji arah koreksi (*bump test* daya rendah) saat komisioning pertama. (3) Pasang proteksi batas fisik independen (*limit switch*, *thermal fuse*) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Kabel sensor suhu 4&ndash;20 mA putus sehingga arus terbaca 0 mA. Latihan: mengapa sinyal 4&ndash;20 mA lebih aman dibanding 0&ndash;20 mA dalam mendeteksi kerusakan ini? (Kunci: nilai 0 mA jelas menandakan kabel putus di luar rentang kerja normal 4&ndash;20 mA).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi keselamatan fungsional ISO 13849/SIL.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prosedur uji aman pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan daya penuh ke motor sebelum memverifikasi arah pembacaan encoder.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Batas Praktis Sistem Kendali Nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengikat empat penghambat fisik utama agar analisis teori tetap membumi di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat daftar periksa kendala fisik sebelum menyimpulkan kinerja sistem dari diagram blok.</p>
  <h4>Poin bahasan</h4><p>Empat kendala: dead time, saturasi aktuator, dead zone/backlash, dan gangguan sensor/kabel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan model ideal linier vs perilaku riil pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saat mendiagnosis loop yang berperilaku buruk, periksa batas fisik terlebih dahulu sebelum menyetel parameter. (2) Catat tiap batas non-linear pada catatan lapangan mesin. (3) Pastikan kondisi uji berada dalam zona linier normal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebutkan urutan 3 pemeriksaan fisik pertama bila loop kendali kecepatan tiba-tiba bergetar dan gagal mencapai target. Latihan: urutkan dari yang paling mudah dicek. (Kunci: (1) cek saturasi/tegangan catu aktuator, (2) cek koneksi/derau sensor, (3) cek kelonggaran mekanis atau perubahan beban).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum masuk ke arsitektur pengenalan dan instrumen lapangan Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 1&ndash;11 dengan praktik lapangan Bab 13&ndash;17.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah parameter kontroler berjam-jam padahal penyebabnya adalah baut kopling yang kendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sinyal Standar dan Antarmuka Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bahasa sinyal analog dan digital yang menghubungkan sensor, pengendali, serta aktuator di lingkungan industri yang penuh derau listrik.</p>
  <details>
  <summary><h3>A. Sinyal Tegangan 0&ndash;10 V vs Arus 4&ndash;20 mA</h3></summary>
  <p><strong>Catatan:</strong> Memilih standar sinyal analog industri berdasarkan jarak kabel dan tingkat derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konversi nilai fisik ke skala 4&ndash;20 mA serta menilai penurunan tegangan kabel.</p>
  <h4>Poin bahasan</h4><p>Keunggulan 4&ndash;20 mA untuk jarak jauh (tahan derau, tak terpengaruh resistansi kabel, fitur *live zero*) [S2]; kesederhanaan 0&ndash;10 V untuk panel jarak dekat.</p>
  <h4>Definisi &amp; notasi</h4><p>$I = 4 + 16 \times \frac{y - y_{\min}}{y_{\max} - y_{\min}}$ (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan rentang ukur fisik $y_{\min}$ sampai $y_{\max}$. (2) Hitung arus linier ekuivalen dalam skala 4&ndash;20 mA. (3) Pada jarak kabel panjang atau dekat inverter, utamakan 4&ndash;20 mA [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekanan 0&ndash;10 bar mengeluarkan sinyal 4&ndash;20 mA. Latihan: berapa bar tekanan aktual jika arus terbaca $10{,}4$ mA? (Kunci: $(10{,}4 - 4)/16 \times 10 = 4{,}0$ bar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi digital HART atau Fieldbus.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5B dan Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel sinyal 0&ndash;10 V tanpa pelindung sejauh 50 m sejajar kabel daya motor 3 fasa.</p>
  </details>
  <details>
  <summary><h3>B. Sinyal PWM untuk Pengendali Daya</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pengendali biner menghasilkan daya rata-rata kontinu via modulasi lebar pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan atau daya rata-rata berdasarkan duty cycle PWM.</p>
  <h4>Poin bahasan</h4><p>Prinsip *Pulse Width Modulation* (PWM) [S1]; efisiensi tinggi sakelar penuh ON/OFF; hubungan frekuensi PWM dengan inersia motor atau heater.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{avg}} = d \cdot V_{\text{supply}}$, dengan duty cycle $d \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih frekuensi PWM jauh di atas bandwidth respons plant (mis. beberapa kHz untuk motor DC, atau hitungan detik untuk SSR heater). (2) Atur duty cycle $d$ sebanding dengan perintah pengendali $u$. (3) Lindungi driver dari arus lonjakan beban induktif [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 24 V digerakkan dengan PWM duty cycle 35%. Latihan: hitung tegangan rata-rata efektif yang diterima motor. (Kunci: $0{,}35 \times 24 = 8{,}4$ V).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian gate driver MOSFET atau filter LC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran controller kontinu Bab 10 dengan aktuator switching.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi PWM sangat lambat (mis. 5 Hz) pada motor DC sehingga motor bergetar kasar.</p>
  </details>
  <details>
  <summary><h3>C. Encoder Inkremental dan Umpan Balik Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cara mengubah putaran poros menjadi deretan pulsa digital untuk kendali posisi dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan putar (rpm) dari jumlah pulsa encoder per satuan waktu.</p>
  <h4>Poin bahasan</h4><p>Parameter *PPR* (*Pulses Per Revolution*) [S3]; pembacaan kanal A dan B kuadratur untuk mendeteksi arah putar; perbedaan pengukuran posisi vs kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{rpm} = \frac{N_{\text{pulse}}}{\text{PPR} \cdot \Delta t} \times 60$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat spesifikasi PPR encoder pada poros motor. (2) Hitung jumlah pulsa $N_{\text{pulse}}$ dalam jendela waktu sampling $\Delta t$. (3) Konversikan ke rpm dengan rumus di atas [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Encoder 500 PPR mencatat 250 pulsa dalam jendela $\Delta t = 0{,}05$ detik. Latihan: hitung kecepatan poros dalam rpm. (Kunci: $(250 / (500 \times 0{,}05)) \times 60 = 600$ rpm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas encoder absolut multi-turn atau protokol BiSS/SSI.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perangkat keras untuk studi kasus motor Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca 1 kanal pulsa (A saja) sehingga sistem tidak tahu apakah motor sedang berputar maju atau mundur.</p>
  </details>
  <details>
  <summary><h3>D. Ground Loop, Shielding, dan Isolasi Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menekan masuknya derau industri ke dalam sinyal umpan balik sebelum mengganggu pengendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan praktik pengkabelan dasar untuk menjaga rasio sinyal terhadap derau (SNR).</p>
  <h4>Poin bahasan</h4><p>Pemisahan jalur kabel daya dan kabel sinyal; *twisted pair* untuk sinyal diferensial; pentanahan pelindung (*shield*) di satu ujung saja guna menghindari ground loop [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: pisahkan kabel sinyal analog dari kabel daya tegangan tinggi sejauh minimal 20&ndash;30 cm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan kabel berpasangan terpilin (*twisted pair*) berpelindung. (2) Sambungkan pelindung kabel hanya di satu titik ground panel utama. (3) Gunakan modul isolator galvanik bila ada beda potensial antar-mesin [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi menghubungkan *shield* kabel termokopel ke ground di kedua ujung (mesin dan panel PLC) sehingga pembacaan suhu melompat-lompat. Latihan: fenomena apa yang kemungkinan terjadi dan bagaimana memperbaikinya? (Kunci: *ground loop*; lepaskan salah satu ujung *shield* agar hanya terhubung di panel utama).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar uji kompatibilitas elektromagnetik (EMC) IEC 61000 penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat mitigasi derau pengukuran Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kabel sinyal sensor milivolt di dalam satu bundel pengikat (cable tie) bersama kabel motor 380 V.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Rantai Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kecocokan sinyal dari ujung sensor hingga masukan pengendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta sinyal lengkap mencakup rentang fisik, jenis sinyal listrik, dan resolusi.</p>
  <h4>Poin bahasan</h4><p>Checklist kompatibilitas: sensor, pengkondisi/isolator, kabel, input ADC/PLC, serta skalabilitas perangkat lunak [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian rentang penuh: $y_{\min}\text{&ndash;}y_{\max} \leftrightarrow S_{\min}\text{&ndash;}S_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis tabel pemetaan setiap sinyal dalam loop. (2) Verifikasi tidak ada ketidakcocokan level tegangan (mis. sensor 24 V ke input 5 V). (3) Dokumentasikan rumus kalibrasi linier di panel kontrol [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor suhu 0&ndash;200&deg;C mengeluarkan 0&ndash;10 V tetapi masuk ke input ADC mikrokontroler 0&ndash;3,3 V. Latihan: rasio pembagi tegangan minimum yang dibutuhkan agar aman? (Kunci: $3{,}3 / 10 = 0{,}33$, mis. pembagi 1:3,1 atau lebih aman 1:3,3).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 dan mengantar ke prosedur komisioning dasar Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras ke pengujian loop di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konversi level tegangan antar modul berbeda vendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Prosedur Komisioning dan Uji Bump Loop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan langkah aman menyalakan sistem kendali pertama kali di lapangan untuk memverifikasi polaritas umpan balik, keutuhan sensor, dan respons awal plant.</p>
  <details>
  <summary><h3>A. Pemeriksaan Statis Sebelum Daya Dihidupkan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan fisik akibat salah kabel atau proteksi yang belum terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa visual dan kontinuitas sebelum mengaktifkan sumber daya aktuator.</p>
  <h4>Poin bahasan</h4><p>Verifikasi polaritas daya, sekring/MCB, posisi katup aman, fungsi E-stop keras, dan pembacaan sensor diam pada kondisi lingkungan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria siap nyala: 0 hubung singkat, E-stop terverifikasi memutus daya, pembacaan sensor sesuai alat ukur referensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Putus sementara daya ke aktuator utama. (2) Nyalakan hanya catu logika/sensor dan cocokkan pembacaan dengan termometer/tachometer pembanding. (3) Uji tombol E-stop secara mekanis sebelum lanjut ke uji gerak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum memanaskan oven pertama kali, layar menunjukkan suhu ruang 240&deg;C padahal termometer ruang 28&deg;C. Latihan: apakah uji daya pemanas boleh dilanjutkan? (Kunci: tidak boleh; sensor rusak/salah tipe termokopel harus diperbaiki dulu).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur Lockout/Tagout (LOTO) penuh standar keselamatan kerja pabrik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip keselamatan fisik Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan daya aktuator dan mode otomatis sekaligus pada hari pertama uji coba.</p>
  </details>
  <details>
  <summary><h3>B. Uji Manual dan Verifikasi Arah Aksi (Polaritas)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perintah naik memang menaikkan keluaran dan bukan kebalikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aksi *direct acting* dan *reverse acting* pada pengendali industri.</p>
  <h4>Poin bahasan</h4><p>Konsep *reverse acting* (pemanas: suhu kurang dari target &rarr; naikkan daya) vs *direct acting* (pendingin: suhu lebih dari target &rarr; naikkan daya) [S1]; mencegah umpan balik positif tak disengaja.</p>
  <h4>Definisi &amp; notasi</h4><p>Reverse acting: $e = r - y$; Direct acting: $e = y - r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan sistem pada mode *manual* (loop terbuka sementara). (2) Naikkan sinyal aktuator perlahan (mis. 10%) dan pastikan arah perubahan sensor sesuai ekspektasi. (3) Konfirmasi polaritas pengendali sebelum pindah ke mode otomatis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pendingin AC menggunakan kontroler yang disetel *reverse acting*. Saat suhu ruang naik dari 22&deg;C ke 26&deg;C, sinyal ke kompresor justru turun ke 0%. Latihan: kesalahan konfigurasi apa yang terjadi? (Kunci: mode harus diubah ke *direct acting* karena suhu di atas setpoint memerlukan pendinginan lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup verifikasi arah polaritas dasar di mode manual.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pencegahan umpan balik positif Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sistem dalam mode otomatis saat baru pertama kali menguji polaritas kabel.</p>
  </details>
  <details>
  <summary><h3>C. Uji Langkah Terbuka (Open-Loop Bump Test)</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan data karakteristik alami plant sebelum menutup loop umpan balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam waktu tunda dan penguatan statis plant dari perubahan step manual kecil.</p>
  <h4>Poin bahasan</h4><p>Prosedur *bump test* [S4]: tunggu kondisi tunak, ubah $u$ sebesar $\Delta u$ (5&ndash;10%), rekam perubahan $\Delta y$ hingga stabil kembali; hitung penguatan statis $G_p = \Delta y / \Delta u$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan DC plant: $G_p = \frac{\Delta y}{\Delta u}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Stabilkan proses pada titik kerja normal. (2) Berikan lonjakan kecil $\Delta u$ pada mode manual. (3) Catat dead time $\tau_d$ (jeda sebelum $y$ mulai bergerak) dan rasio $\Delta y / \Delta u$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode manual, daya heater dinaikkan dari 30% ke 40% ($\Delta u = 10\%$). Setelah stabil, suhu naik dari 70&deg;C ke 95&deg;C ($\Delta y = 25$&deg;C). Latihan: hitung penguatan statis plant $G_p$. (Kunci: $25 / 10 = 2{,}5$ &deg;C/%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan data bump test untuk penalaan PID Ziegler-Nichols (dibahas di Buku 74).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan dengan dead time Bab 12B dan penguatan Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Memberikan perubahan manual terlalu besar yang membawa plant ke zona bahaya atau saturasi.</p>
  </details>
  <details>
  <summary><h3>D. Transisi Mulus Manual ke Otomatis (Bumpless)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah lonjakan tiba-tiba aktuator saat pengendali berpindah mode kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alasan keluaran kontroler harus menyamakan nilai bias $u_0$ dengan nilai manual terakhir.</p>
  <h4>Poin bahasan</h4><p>Konsep *bumpless transfer* [S4]: jika saat manual $u = 42\%$ dan suhu tepat di setpoint ($e=0$), bias awal di mode otomatis harus $42\%$, bukan $0\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat bumpless saat $t = t_{\text{switch}}$: $u_{\text{auto}}(t^+) = u_{\text{manual}}(t^-)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bawa variabel proses mendekati setpoint dalam mode manual. (2) Salin nilai aktuator manual terakhir sebagai bias $u_0$. (3) Pindahkan sakelar ke mode otomatis dan amati kestabilan sinyal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mode manual, posisi katup air 45% menjaga level tangki tepat di target ($e=0$). Ketika operator menekan tombol Auto, posisi katup tiba-tiba jatuh ke 0% sebelum naik lagi. Latihan: apa penyebab sentakan tersebut? (Kunci: pengendali tidak menyalin nilai manual 45% ke parameter bias awal $u_0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logika tracking mode PLC tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prosedur pengujian tiga studi kasus industri pada Bab 15&ndash;17.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan sistem dari Manual ke Auto saat galat masih sangat besar.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan Baseline dan Pemantauan Berkala</h3></summary>
  <p><strong>Catatan:</strong> Merekam jejak awal saat mesin sehat sebagai pembanding diagnosis di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun catatan komisioning ringkas untuk mendeteksi penurunan kinerja mekanis seiring waktu.</p>
  <h4>Poin bahasan</h4><p>Arsip data baseline [S2]: kurva step response awal, nilai offset normal, waktu tunda, dan beban aktuator rata-rata; gejala awal kerusakan (mis. arus motor naik pada kecepatan sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator aus: pergeseran penguatan plant $\Delta G_p$ atau naiknya $\%OS$ melebihi $25\%$ dari baseline.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Simpan tangkapan grafik step response pertama yang telah lulus spesifikasi. (2) Catat nilai bias/duty cycle normal di beban standar. (3) Bandingkan data tahunan terhadap baseline untuk menjadwalkan perawatan preventif [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat baru dipasang, motor konveyor butuh duty cycle 40% untuk berjalan 1 m/s. Enam bulan kemudian butuh 58% pada beban sama. Latihan: apa indikasi fisik yang paling mungkin? (Kunci: peningkatan gesekan mekanis atau bantalan/belt mulai aus).</p>
  <h4>Batas Cakupan</h4><p>Menutup bab komisioning dan membuka tiga bab studi kasus industri Bab 15&ndash;17.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke studi kasus Level Tangki (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan catatan hasil komisioning sehingga tidak ada acuan saat mesin mulai menurun performanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 1: Kendali Level Tangki Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep sistem terbuka, tertutup, elemen lapangan, dan regulator proporsional pada proses pengendalian tinggi permukaan cairan di tangki industri.</p>
  <details>
  <summary><h3>A. Arsitektur dan Elemen Loop Level Tangki</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh komponen fisik pengendali level fluida ke dalam diagram blok kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram blok lengkap tangki berpengisian pompa/katup dengan pembuangan beban bervariasi.</p>
  <h4>Poin bahasan</h4><p>Elemen: tangki (plant), sensor tekanan hidrostatik/ultrasonik (sensor $H$), pengendali level (controller), katup kontrol (actuator), dan aliran keluar pemakaian (gangguan $d$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel terkendali: tinggi cairan $h$ (m); variabel manipulasi: laju aliran masuk $q_{\text{in}}$; gangguan: laju aliran keluar $q_{\text{out}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan batas tangki sebagai plant. (2) Hubungkan sensor tekanan dasar tangki (4&ndash;20 mA) ke summing junction negatif. (3) Gambar aliran keluar $q_{\text{out}}$ sebagai gangguan yang mengosongkan tangki [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki memiliki tinggi maksimum 2,0 m dan sensor hidrostatik mengeluarkan 4&ndash;20 mA untuk 0&ndash;2,0 m. Latihan: berapa miliampere saat tinggi cairan 1,5 m? (Kunci: $4 + (1{,}5/2{,}0) \times 16 = 16{,}0$ mA).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika non-linear aliran lubang Torricelli (Buku 70).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5 dan Bab 6 ke domain fluida.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tangki hanya memiliki aliran masuk tanpa memasukkan perubahan aliran pemakaian sebagai gangguan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Loop Pelampung Mekanis vs Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan umpan balik mekanis sederhana dengan sistem sensor-aktuator elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur kendali level tangki sesuai tuntutan akurasi, jarak, dan biaya.</p>
  <h4>Poin bahasan</h4><p>Katup pelampung mekanis (seperti tangki kloset: sensor+pengendali+aktuator menyatu) vs loop sensor ultrasonik+katup proporsional [S2]; kelebihan dan batas masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelampung mekanis: kendali proporsional mekanis lokal tanpa listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nilai apakah tangki mudah dijangkau dan hanya butuh akurasi sedang. (2) Jika ya, pelampung mekanis sudah cukup andal. (3) Jika butuh pemantauan jarak jauh atau cairan korosif, pilih sensor non-kontak ultrasonik/radar [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki asam kimia pekat setinggi 5 m di area tertutup pabrik. Latihan: mengapa pelampung logam mekanis tidak cocok dibanding sensor radar/ultrasonik? (Kunci: risiko korosi, macet mekanis, dan bahaya kebocoran saat perawatan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem alarm tinggi/rendah multi-tangki SCADA.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesamaan prinsip Governor Watt (Bab 1B) pada fluida.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor kontak langsung yang mudah dilapisi lumpur pada tangki limbah kental.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Offset pada Kendali Level Proporsional</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih ketinggian cairan saat beban pemakaian berubah pada kontroler P-only.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi dampak menaikkan penguatan $K_p$ terhadap penurunan galat tunak level tangki.</p>
  <h4>Poin bahasan</h4><p>Penerapan rumus offset Bab 10C pada tangki [S2][S3]; mengapa saat keran keluar dibuka lebih lebar, level harus turun sedikit agar katup masuk membuka lebih lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{ss} = \frac{K_p G_p}{1 + K_p G_p} h_{\text{ref}}$; $e_{ss} = \frac{1}{1 + K_p G_p} h_{\text{ref}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung penguatan loop $L = K_p G_p$ pada sistem tangki unity feedback. (2) Bandingkan $e_{ss}$ pada dua nilai $K_p$ berbeda. (3) Nilai apakah offset masih masuk batas aman operasi tangki [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $h_{\text{ref}} = 1{,}0$ m dan $G_p = 0{,}5$, bandingkan $K_p = 4$ (sudah dihitung $e_{ss} = 0{,}333$ m) dengan $K_p = 9$. Latihan: hitung $h_{ss}$ dan offset baru pada $K_p = 9$. (Kunci: $L=4{,}5$; $h_{ss} = 4{,}5/5{,}5 \approx 0{,}818$ m; $e_{ss} \approx 0{,}182$ m).</p>
  <h4>Batas Cakupan</h4><p>Penghapusan penuh offset dengan aksi Integral dibahas di Buku 74.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman Bab 10C dalam konteks nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan offset tangki hingga nol mutlak hanya dengan kendali proporsional mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Permukaan dan Gelombang pada Sensor</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi pembacaan level yang berayun palsu akibat percikan air masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tindakan fisik sederhana (pipa penenang/*stilling well*) untuk mengurangi derau sensor.</p>
  <h4>Poin bahasan</h4><p>Pengaruh riak permukaan dan buih pada sensor ultrasonik [S3]; peran pipa penenang atau penyaring rata-rata (*moving average*) ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi riak mengurangi $A_{\text{noise}}$ sehingga mencegah aktuator katup bekerja bolak-balik tanpa perlu.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati sinyal sensor saat aliran masuk menyembur deras. (2) Pasang pipa penenang atau pindahkan sensor menjauh dari titik jatuh air. (3) Verifikasi grafik pembacaan jauh lebih halus sebelum menaikkan gain [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa masuk menyembur tepat di bawah sensor ultrasonik sehingga level terbaca melonjak $\pm 8$ cm padahal isi tangki tenang. Latihan: sebutkan 1 solusi mekanis murah untuk mengatasinya. (Kunci: memasang pipa penenang/*stilling well* atau menggeser posisi sensor/pipa masuk menjauh).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter digital FFT.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4D dan Bab 9B di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengkompensasi sinyal gelombang air dengan cara memasang software filter terlalu berat hingga respons terlambat.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Batas Kering dan Luapan Tangki</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan lapisan pengaman independen agar kegagalan sensor tidak membanjiri pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang dua sakelar batas (LSL/LSH) terpisah dari sensor loop kontinu utama.</p>
  <h4>Poin bahasan</h4><p>Prinsip pemisahan loop kendali normal dari *safety interlock* [S2]; pencegahan pompa terbakar saat tangki kosong (dry-run) dan luapan saat katup macet terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock keras memutus relai pompa secara langsung bila level &lt; $h_{\min}$ atau &gt; $h_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang sakelar pelampung batas tinggi/rendah independen di luar jalur sensor utama. (2) Hubungkan langsung untuk memutus daya pompa/katup darurat. (3) Uji rutin sakelar batas tersebut saat jadwal perawatan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor ultrasonik utama macet membaca level 30% padahal tangki sudah penuh 98%. Latihan: komponen apa yang mencegah tangki meluap? (Kunci: sakelar batas tinggi independen / LSH yang memutus daya pompa/katup masuk).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol PLC keselamatan terprogram.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12E dengan desain tangki nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu sensor analog tunggal sebagai pengendali sekaligus pengaman luapan.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Verifikasi Kinerja Tangki</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus fluida dengan parameter evaluasi penerimaan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi offset, ketenangan katup, dan respon terhadap pembukaan keran keluar mendadak.</p>
  <h4>Poin bahasan</h4><p>Uji penerimaan: step perubahan target 20%, gangguan buka katup keluar 50%, dan tes batas LSH/LSL [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh parameter dicatat dibanding baseline komisioning Bab 14E.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat waktu pemulihan level saat keran beban dibuka tiba-tiba. (2) Pastikan katup masuk tidak mengalami saturasi berkepanjangan. (3) Verifikasi fungsi interlock batas atas/bawah berjalan baik [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila waktu pemulihan tangki terlalu lambat padahal katup sudah terbuka penuh 100%, komponen apa yang paling perlu dievaluasi kapasitasnya? Latihan: jawab singkat. (Kunci: kapasitas pompa/ukuran diameter katup masuk).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan mengantar ke studi kasus suhu oven Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung sebelum studi termal Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kinerja tangki hanya dalam kondisi tanpa pemakaian air keluar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 2: Kendali Suhu Oven Pemanas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis proses termal ber-inersia tinggi dan asimetris (pemanasan aktif, pendinginan pasif) pada oven pengering industri menggunakan on-off berhisteresis dan pembanding kontinu.</p>
  <details>
  <summary><h3>A. Karakteristik Asimetris dan Inersia Termal Oven</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa suhu oven naik cepat saat dipanaskan tetapi turun sangat lambat saat dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak inersia massa logam dan kehilangan panas pasif terhadap desain kendali.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pemanas elektrik aktif vs pendinginan pasif ke udara ruang [S1][S4]; jeda transportasi udara panas dari elemen menuju termokopel; pentingnya sirkulasi kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju naik pemanasan ditentukan daya heater; laju turun bergantung pada insulasi termal dan suhu lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur laju pemanasan (&deg;C/menit) pada daya penuh dan laju pendinginan alami saat heater mati. (2) Pastikan posisi termokopel berada di dekat area kerja produk, bukan menempel di elemen pemanas. (3) Evaluasi apakah diperlukan kipas sirkulasi agar distribusi panas merata [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Oven naik 10&deg;C/menit saat heater 100% tetapi hanya turun 1,5&deg;C/menit saat heater mati. Latihan: mengapa sistem seperti ini mudah mengalami overshoot jika terlambat mematikan pemanas? (Kunci: panas sisa di elemen sulit dibuang cepat karena pendinginan hanya pasif).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan perpindahan kalor konveksi/radiasi 3D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemahaman plant lambat Bab 5A dan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan termokopel tepat di samping elemen pemanas sehingga bacaan cepat naik namun produk di tengah belum hangat.</p>
  </details>
  <details>
  <summary><h3>B. Desain Histeresis Oven pada Kendali On-Off</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang ON/OFF dan memperkirakan riak suhu aktual pada oven ber-relay.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang batas dan riak total akibat gabungan pita mati serta panas sisa elemen.</p>
  <h4>Poin bahasan</h4><p>Penerapan langsung Bab 9C dan 9D [S1]; pengaruh penempatan insulasi; perbandingan umur pakai relay mekanis vs SSR.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang ON $= r - \Delta$; Ambang OFF $= r + \Delta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan toleransi kualitas produk oven (mis. $\pm 4$&deg;C). (2) Setel $\Delta$ lebih sempit (mis. $\pm 2$&deg;C) untuk menyisakan ruang overshoot inersia. (3) Uji siklus nyata dan ukur selisih puncak-ke-lembah aktual [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Oven pengering membutuhkan suhu $80 \pm 5$&deg;C. Dengan kendali on-off $\Delta = 2$&deg;C (78&deg;C&ndash;82&deg;C) terjadi overshoot +2&deg;C dan undershoot &minus;1&deg;C. Latihan: apakah suhu tetap berada di dalam toleransi 75&ndash;85&deg;C? (Kunci: puncak 84&deg;C dan lembah 77&deg;C; ya, masih di dalam rentang 75&ndash;85&deg;C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi suhu ambien luar ruang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 langsung ke praktik oven.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\Delta = 5$&deg;C ketika toleransi produk juga $\pm 5$&deg;C sehingga overshoot pasti keluar batas.</p>
  </details>
  <details>
  <summary><h3>C. Peralihan ke Kendali Kontinu Proporsional + SSR</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan riak suhu besar dengan memodulasi daya rata-rata heater menggunakan SSR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi keluaran proporsional menjadi time-proportional PWM lambat untuk SSR.</p>
  <h4>Poin bahasan</h4><p>Keunggulan *Solid State Relay* (SSR) dibanding kontaktor mekanis [S2]; teknik *time-proportional control* (mis. jendela siklus 2 detik: 60% = ON 1,2 s, OFF 0,8 s); penurunan drastis riak suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu ON $= d \times T_{\text{window}}$; Waktu OFF $= (1-d) \times T_{\text{window}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ganti relay mekanis dengan SSR *zero-crossing* yang tahan jutaan siklus. (2) Pilih jendela PWM sesuai inersia termal (mis. 1&ndash;5 detik). (3) Evaluasi penurunan riak suhu puncak-ke-lembah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jendela PWM 2,0 detik, pengendali proporsional meminta daya $35\%$. Latihan: hitung durasi SSR menyala dan mati dalam satu siklus. (Kunci: ON = $0{,}7$ s; OFF = $1{,}3$ s).</p>
  <h4>Batas Cakupan</h4><p>Kontrol sudut fasa (*phase-angle firing*) tidak dibahas karena isu harmonisa listrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10A dengan Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PWM 10 kHz untuk SSR *zero-crossing* AC 50 Hz yang tidak mampu mengikuti frekuensi tinggi tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan Pembukaan Pintu Oven</h3></summary>
  <p><strong>Catatan:</strong> Mengamati perilaku pemulihan suhu saat operator membuka pintu untuk memasukkan bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pemulihan sistem ketika pintu dibuka sebentar pada mode terbuka vs tertutup.</p>
  <h4>Poin bahasan</h4><p>Gangguan termal besar ($d$) yang menjatuhkan suhu mendadak [S4]; batas laju pemulihan akibat saturasi heater 100%; strategi penambahan *door interlock switch* untuk mematikan kipas/alarm.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pemulihan minimum dibatasi daya maksimum heater dibagi kapasitas termal ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekam kurva suhu saat pintu dibuka 30 detik. (2) Verifikasi loop tertutup segera mendorong heater ke 100% dan menurunkan kembali mendekati target. (3) Pastikan tidak ada lonjakan overshoot ekstrem sesaat setelah pintu ditutup [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Suhu oven jatuh dari 150&deg;C ke 125&deg;C saat pintu dibuka. Daya heater maksimum 2 kW menaikkan suhu bersih 5&deg;C/menit. Latihan: berapa waktu pemulihan teoretis minimum kembali ke 150&deg;C? (Kunci: $25 / 5 = 5{,}0$ menit).</p>
  <h4>Batas Cakupan</h4><p>Kompensasi PID lanjutan anti-windup saat pintu terbuka dibahas di Buku 74.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4C dan Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu bisa pulih seketika tanpa memperhatikan keterbatasan watt elemen pemanas.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Over-Temperature Independen</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keamanan kebakaran oven apabila SSR mengalami kegagalan *short-circuit*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan mode gagal SSR yang umumnya tertutup terus menuntut sekring termal keras.</p>
  <h4>Poin bahasan</h4><p>Mode gagal khas SSR (cenderung gagal dalam keadaan ON/shorted) [S2]; peran *thermal cut-off* atau kontaktor pengaman terpisah yang memutus jalur daya utama saat suhu melewati batas bahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang pengaman: $T_{\text{cutoff}} \gt T_{\text{max\_operasi}} + T_{\text{margin}}$ (di bawah batas bahan/insulasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang termostat mekanis manual-reset atau *thermal fuse* terpisah dari sensor utama. (2) Putus aliran daya utama melalui kontaktor pengaman saat $T_{\text{cutoff}}$ tercapai. (3) Uji fungsi pemutusan sebelum oven digunakan produksi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Oven disetel maksimum 180&deg;C, batas aman insulasi 250&deg;C. SSR rusak hubung singkat sehingga heater menyala terus tanpa peduli perintah controller. Latihan: pada kisaran suhu berapa *thermal cut-off* independen sebaiknya dipasang? (Kunci: sekitar 200&deg;C&ndash;220&deg;C, di atas operasi normal namun aman di bawah batas insulasi 250&deg;C).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum masuk ke studi kasus motor Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang prinsip keselamatan independen Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kode perangkat lunak dapat mematikan pemanas saat SSR sudah rusak hubung singkat secara fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 3: Kendali Kecepatan Motor DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan studi kasus sistem elektromekanis berkecepatan tinggi: membandingkan penurunan kecepatan saat dibebani pada loop terbuka versus pemulihan cepat pada loop tertutup ber-encoder.</p>
  <details>
  <summary><h3>A. Elemen dan Diagram Blok Loop Kecepatan Motor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun diagram blok sistem kendali kecepatan motor DC menggunakan PWM dan umpan balik encoder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pengatur kecepatan, driver H-bridge, motor DC, beban torsi, dan sensor kecepatan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan waktu respons cepat motor (milidetik) dibanding oven (menit) [S1][S3]; titik masuk gangguan torsi beban $T_L$ pada poros motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel terkendali: kecepatan sudut $\omega$ (rpm); sinyal kendali: duty cycle PWM $u$; gangguan: torsi beban $T_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun blok berurutan: controller &rarr; driver PWM &rarr; motor DC. (2) Masukkan gangguan torsi beban $T_L$ pada titik sebelum keluaran poros. (3) Tarik jalur balik sensor encoder/tachometer ke summing junction negatif [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor DC yang digerakkan driver 24 V dengan batas arus 5 A, mana yang bertindak sebagai gangguan eksternal saat motor memutar ban berjalan: tegangan referensi kecepatan atau jatuhnya kotak berat ke atas ban berjalan? Latihan: jelaskan alasannya. (Kunci: kotak berat = gangguan, karena meningkatkan torsi beban secara tak terduga).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan lengkap induktansi jangkar dan konstanta $K_t, K_e$ dibahas di Buku 70.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dua studi kasus sebelumnya dengan sistem respons cepat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap motor tetap berputar konstan berapa pun beban torsi yang ditempelkan di loop terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Kecepatan pada Loop Terbuka vs Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara angka ketangguhan loop tertutup dalam menjaga kecepatan konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengurangan *speed droop* akibat beban torsi menggunakan faktor $(1+L)$.</p>
  <h4>Poin bahasan</h4><p>Penerapan Bab 4C pada motor [S1][S2]; perbandingan *speed regulation* tanpa feedback vs dengan penguatan loop tinggi ($L=19$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \omega_{\text{CL}} = \frac{\Delta \omega_{\text{OL}}}{1 + L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur penurunan kecepatan motor saat beban nominal dipasang pada mode terbuka ($\Delta \omega_{\text{OL}}$). (2) Tentukan penguatan loop tertutup $L$. (3) Hitung penurunan kecepatan baru $\Delta \omega_{\text{CL}}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban penuh diberikan pada mode terbuka, kecepatan motor jatuh 100 rpm (dari 1500 rpm ke 1400 rpm). Ketika ditutup dengan loop umpan balik memiliki $L = 19$, berapa penurunan kecepatan aktualnya? Latihan: hitung nilai baru dan persentase penurunannya. (Kunci: $100 / (1+19) = 5{,}0$ rpm, turun $95\%$ dibanding loop terbuka).</p>
  <h4>Batas Cakupan</h4><p>Berlaku selama driver belum mencapai batas saturasi arus/tegangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung perhitungan Bab 4C ke perangkat mesin nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor seri atau regulator tegangan statis dengan harapan kecepatan motor stabil di berbagai beban.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Resolusi Encoder dan Laju Sampling</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kuantisasi kecepatan kasar yang memicu getaran pada kontroler motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi kecepatan minimum berdasarkan nilai PPR encoder dan periode sampling.</p>
  <h4>Poin bahasan</h4><p>Efek kuantisasi 1 pulsa ($\Delta N = 1$ pulsa per periode $\Delta t$) [S3]; tradeoff antara resolusi tinggi (butuh $\Delta t$ lama) vs respons cepat (butuh $\Delta t$ singkat); pilihan PPR tinggi pada kecepatan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \omega_{\min} = \frac{60}{\text{PPR} \cdot \Delta t}$ rpm/pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan periode sampling kontrol motor $\Delta t$ (mis. 10&ndash;20 ms). (2) Hitung resolusi kecepatan terkecil $\Delta \omega_{\min}$ untuk encoder yang tersedia. (3) Pastikan resolusi lebih kecil dari toleransi kecepatan yang diminta [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor berputar lambat memakai encoder 100 PPR dengan sampling $\Delta t = 0{,}01$ detik. Latihan: berapa lompatan kecepatan terkecil untuk selisih 1 pulsa? (Kunci: $60 / (100 \times 0{,}01) = 60$ rpm/pulsa, terlalu kasar!).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran periode antar-pulsa (metode M/T) di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan encoder Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Memakai encoder resolusi rendah (20 PPR) dengan sampling 5 ms pada motor berputar pelan sehingga sinyal error melompat liar.</p>
  </details>
  <details>
  <summary><h3>D. Proteksi Arus Lebih dan Stall Detection</h3></summary>
  <p><strong>Catatan:</strong> Mencegah motor dan driver terbakar bila poros macet mendadak saat loop tertutup aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya loop tertutup yang terus menaikkan PWM ke 100% ketika motor tertahan macet.</p>
  <h4>Poin bahasan</h4><p>Fenomena *motor stall* [S2]: galat besar memaksa perintah penuh 100%, arus melonjak hingga $V/R_{\text{armature}}$; pentingnya sensor arus dan timeout stall.</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi stall: $(u \ge 90\%) \land (\omega \le \omega_{\text{min}}) \text{ selama } t \gt t_{\text{stall}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang pembatas arus perangkat keras pada driver motor. (2) Tambahkan logika perangkat lunak yang memutus PWM bila PWM tinggi namun kecepatan encoder tetap nol selama $t_{\text{stall}}$. (3) Laporkan kode kesalahan macet ke operator [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 24 V memiliki resistansi lilitan $2\ \Omega$ dan batas arus kontinu 4 A. Jika poros macet sementara loop tertutup memberi PWM 100% tanpa pembatas arus, berapa arus lonjakan yang mengalir? Latihan: hitung nilainya. (Kunci: $24 / 2 = 12$ A, yaitu $3\times$ di atas batas kontinu sehingga cepat membakar lilitan/driver).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian sensor arus shunt/Hall.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas fisik saturasi Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan sensor encoder ketika motor berasap padahal poros tersangkut mekanis tanpa proteksi stall.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Tiga Studi Kasus Industri</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pelajaran dari fluida (lambat sedang), termal (lambat asimetris), dan motor (cepat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konstanta waktu, aktuator, sensor, dan strategi kendali optimal ketiga sistem.</p>
  <h4>Poin bahasan</h4><p>Sintesis Bab 15, 16, dan 17 [S1][S4]: tangki (level/pelampung atau P), oven (on-off histeresis atau SSR PWM), motor (loop tertutup ber-encoder cepat dengan pembatas arus).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan strategi selaras dinamika plant dan batas biaya/risiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan skala waktu ketiga plant (detik-menit, menit, milidetik). (2) Bandingkan jenis gangguan utama masing-masing. (3) Gunakan pola perbandingan ini sebagai templat saat menghadapi mesin industri baru [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari tiga studi kasus (tangki, oven, motor DC), mana yang paling sensitif terhadap waktu tunda sensor 0,5 detik dan mengapa? Latihan: jawab berdasarkan skala waktu dinamika plant. (Kunci: motor DC, karena dinamikanya dalam hitungan milidetik sehingga tunda 0,5 detik langsung memicu osilasi/instabilitas parah).</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus sebelum bab penutup Buku 69.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke peta lanjut Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan laju sampling oven (2 detik) ke pengendali motor DC yang butuh respons milidetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup: Peta Konsep dan Langkah Selanjutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh fondasi umpan balik, memetakan batas transisi menuju pemodelan matematis dan pengendali PID, serta menyajikan daftar periksa kesiapan pembaca.</p>
  <details>
  <summary><h3>A. Sintesis Lima Prinsip Inti Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Mengunci lima kaidah utama agar pembaca membawa intuisi kendali yang utuh ke proyek nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ulang hubungan antara loop gain, sensitivitas, gangguan, derau, dan stabilitas.</p>
  <h4>Poin bahasan</h4><p>Lima hukum emas [S1][S4]: (1) ukur apa yang ingin dijaga, (2) koreksi melawan arah galat, (3) $L$ besar menekan gangguan dan sensitivitas, (4) $L$ besar meloloskan derau sensor, (5) jeda waktu &amp; batas fisik menentukan stabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterkaitan terpadu: $S = 1/(1+L)$ dan $Y/N = -L/(1+L)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi setiap sistem baru dengan menanyakan di mana mata (sensor), otak (controller), dan otot (actuator) berada. (2) Periksa tanda umpan balik negatif. (3) Hitung kompromi dasar antara gangguan beban dan derau pengukuran [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pemula meminta cara membuat sistem kebal gangguan beban sekaligus kebal derau sensor hanya dengan satu angka gain konstan. Latihan: mengapa hal itu secara matematis mustahil pada frekuensi yang sama? (Kunci: karena $S + T = 1$, sehingga tidak mungkin keduanya bernilai nol serentak).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup rangkuman konseptual dari Bab 1&ndash;17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku dalam satu kerangka pikir.</p>
  <h4>Kesalahan umum</h4><p>Melupakan batasan fundamental $S + T = 1$ saat merancang spesifikasi sistem.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Audit Desain Loop Kendali Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar periksa cepat untuk meninjau desain kendali pemula sebelum belanja komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan elemen, sinyal, batas fisik, dan keselamatan suatu loop sederhana.</p>
  <h4>Poin bahasan</h4><p>Enam butir cek [S2][S3]: kejelasan variabel $(r,u,y,d)$, alasan pemilihan terbuka vs tertutup, kecocokan sinyal (4&ndash;20 mA / PWM), perlindungan derau/ground, proteksi batas independen, serta target kinerja terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist lulus bila seluruh 6 butir terjawab spesifik tanpa asumsi kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau diagram blok sistem bersama tim mekanik dan elektrik. (2) Pastikan seluruh batas saturasi dan skenario kabel putus sudah dicatat. (3) Dokumentasikan rencana bump test sebelum hari komisioning [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah desain sistem kendali suhu mencantumkan sensor 0&ndash;100&deg;C tetapi tidak mencantumkan proteksi batas atas bila SSR rusak, butir checklist mana yang belum lolos? Latihan: sebutkan tindakan perbaikan minimalnya. (Kunci: butir proteksi batas independen; tambahkan *thermal cut-off* atau kontaktor pengaman keras).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit standar keselamatan fungsional formal pabrik.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui pembelian komponen hanya dari brosur daya tanpa memeriksa kesesuaian sinyal antar blok.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Kapan Memerlukan Pemodelan Matematis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik di mana intuisi diagram blok statis tidak lagi cukup sehingga butuh Buku 70.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala desain yang menuntut persamaan diferensial dan fungsi alih Laplace.</p>
  <h4>Poin bahasan</h4><p>Batas analisis aljabar DC [S1][S2]: ketika overshoot, resonansi mekanis, atau interaksi multi-massa tidak dapat diprediksi lagi dengan penguatan skalar sederhana; peran pemodelan sistem fisik di Buku 70.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi dari $G$ skalar konstan menuju $G(s)$ fungsi alih domain frekuensi Laplace.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan metode buku ini untuk memahami struktur dan estimasi tunak. (2) Jika sistem membutuhkan jaminan bentuk gelombang transien akurat sebelum prototipe dibuat, lanjutkan ke pemodelan Buku 70. (3) Ukur parameter fisik nyata (massa, inersia, resistansi, kapasitas termal) untuk mengisi model [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lengan robot fleksibel bergetar hebat pada frekuensi 6 Hz saat berhenti. Latihan: mengapa analisis penguatan DC saja tidak mampu memprediksi getaran ini? (Kunci: getaran melibatkan dinamika pegas-massa-peredam yang bergantung frekuensi dan fase, membutuhkan model $G(s)$ Buku 70).</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan batas transisi tanpa memasukkan teori Laplace.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 69 langsung ke Buku 70.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menebak perilaku resonansi mekanis hanya dari perhitungan rasio penguatan statis.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Kapan Memerlukan Kontroler PID Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jembatan kurikulum dari regulator on-off/P-only menuju PID lengkap (Buku 74).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan dua masalah nyata yang secara langsung memicu kebutuhan aksi I dan D.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan P-only (sisa offset tunak) dan kebutuhan meredam overshoot sistem cepat [S1][S4]; rujukan ke Buku 74 untuk struktur PID paralel/seri, *anti-windup*, dan metode penalaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator pindah ke PID: toleransi offset nol atau kebutuhan meredam respons cepat tanpa osilasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji apakah on-off histeresis atau P-only sudah memenuhi spesifikasi produk. (2) Jika offset tetap melanggar toleransi, tambahkan kebutuhan aksi Integral. (3) Jika sistem terlalu lambat diredam, pelajari aksi Derivatif di Buku 74 [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Oven laboratorium farmasi menuntut akurasi $37{,}0 \pm 0{,}2$&deg;C tanpa offset ketika suhu ruang AC berubah. Latihan: mengapa kontroler proporsional murni tidak memadai dan buku lanjutan mana yang perlu dipelajari? (Kunci: P-only selalu menyisakan offset saat gangguan suhu ruang berubah; lanjutkan ke desain PID di Buku 74).</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat metode tuning Ziegler-Nichols maupun implementasi kode PID.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 69 ke Buku 74.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang kontroler PID rumit pada tangki penampung sederhana yang cukup dengan pelampung on-off.</p>
  </details>
  <details>
  <summary><h3>E. Peta Kurikulum Rumpun Teori Sistem Kendali</h3></summary>
  <p><strong>Catatan:</strong> Memberikan orientasi menyeluruh bagi pembaca yang ingin melanjutkan perjalanan belajar kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan posisi Buku 69 di antara cabang pemodelan, respons frekuensi, PID, dan otomasi industri.</p>
  <h4>Poin bahasan</h4><p>Peta urutan belajar: Buku 69 (konsep terbuka/tertutup &amp; umpan balik) &rarr; Buku 70 (pemodelan sistem fisik) &rarr; Buku 74 (desain &amp; penalaan PID) &rarr; analisis stabilitas domain waktu/frekuensi &rarr; rumpun PLC/SCADA untuk otomasi pabrik [S1][S2][S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh batas cakupan antar buku dijaga agar tidak terjadi pengulangan materi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan kelima prinsip inti Subbab 18A sudah dikuasai dengan menyelesaikan latihan angka kunci buku ini. (2) Pilih jalur lanjut sesuai kebutuhan: pemodelan teoretis (Buku 70) atau implementasi industri cepat (Buku 74). (3) Terapkan checklist audit pada satu sistem sederhana di lingkungan kerja nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang mahasiswa ingin memahami cara menurunkan persamaan diferensial suspensi mobil sebelum merancang peredam aktifnya. Latihan: buku mana yang menjadi langkah langsung berikutnya setelah Buku 69? (Kunci: Buku 70 mengenai pemodelan sistem fisik).</p>
  <h4>Batas Cakupan</h4><p>Hanya berfungsi sebagai peta navigasi kurikulum tanpa menambah rumus baru.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan 18 bab Blueprint Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke kendali optimal/adaptif modern sebelum benar-benar menguasai diagram blok, sensitivitas, dan stabilitas dasar.</p>
  </details>
</details>

