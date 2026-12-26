<h1>Sistem yang Andal: Reliability Block Diagram dan Fault Tree</h1>

<h2>Identitas &amp; Cakupan Buku 04</h2>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN &rsaquo; 05. Rekayasa Terapan dan Keandalan &rsaquo; Teknik Keandalan (Buku 04).</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas pemodelan keandalan sistem berbasis logika biner koheren—meliputi <em>Reliability Block Diagram</em> (RBD: seri, paralel aktif, kombinasi seri-paralel, <em>k-out-of-n</em>, redundansi siaga <em>cold/warm/hot</em>, diversitas, dan jaringan non-seri-paralel jembatan), perhitungan profil <em>R(t)</em>, MTTF numerik, serta ketersediaan tunak dari blok, dilanjutkan <em>Fault Tree Analysis</em> (FTA: perumusan <em>Top Event</em>, simbol gerbang dan peristiwa, aljabar Boolean, algoritma MOCUS untuk <em>Minimal Cut Sets</em> dan <em>Minimal Path Sets</em>, kuantifikasi eksak inklusi-eksklusi/<em>Rare Event</em>/MCUB, pemodelan faktor penyebab bersama CCF, ukuran kepentingan Birnbaum/Fussell-Vesely/RAW/RRW), pengantar <em>Event Tree Analysis</em> (ETA) dan diagram <em>Bow-Tie</em>, serta matriks pemilihan metode RBD vs FTA vs rantai Markov (IEC 61165:2006). Buku ini <strong>TIDAK</strong> membahas penurunan distribusi Weibull/MLE komponen tunggal (milik Buku 02 dan Buku 03), <strong>TIDAK</strong> membahas FTA sebagai metode investigasi insiden akar masalah pasca-kejadian (RCA, milik Buku 12 Rekayasa Terapan dan Keandalan), <strong>TIDAK</strong> membahas desain sertifikasi SIL/PL perangkat keselamatan terprogram (milik rumpun PLC, SCADA, dan Otomasi Pabrik), dan <strong>TIDAK</strong> membahas perancangan sirkuit keandalan elektronik (milik bidang 04 KELISTRIKAN).</p>

<p><strong>Ringkasan Struktur:</strong> 19 bab, 99 subbab, disusun dengan penanda HTML standar toggle HTML <code>details</code>, hierarki judul H2/H3/H4, serta 8 label Brief terstruktur pada setiap subbab.</p>

<h2>Daftar Bab Buku 04</h2>
<ol>
  <li>Bab 1: Kedudukan Pemodelan Sistem dalam Rekayasa Keandalan (5 subbab)</li>
  <li>Bab 2: Fungsi Struktur, Keadaan Komponen, dan Asumsi Independensi (5 subbab)</li>
  <li>Bab 3: Konfigurasi Seri dalam Reliability Block Diagram (RBD) (5 subbab)</li>
  <li>Bab 4: Konfigurasi Paralel Aktif dan Redundansi Dasar (6 subbab)</li>
  <li>Bab 5: Konfigurasi Kombinasi Seri-Paralel dan Reduksi Blok (5 subbab)</li>
  <li>Bab 6: Sistem k-out-of-n:G dan Identik vs Non-Identik (5 subbab)</li>
  <li>Bab 7: Redundansi Siaga (Standby) dan Diversitas Mekanisme (5 subbab)</li>
  <li>Bab 8: Jaringan Non-Seri-Paralel: Metode Dekomposisi dan Jalur-Potong (6 subbab)</li>
  <li>Bab 9: Perhitungan R(t), MTTF Sistem, dan Ketersediaan dari Blok (5 subbab)</li>
  <li>Bab 10: Arsitektur Dasar Fault Tree Analysis (FTA) dan Top Event (5 subbab)</li>
  <li>Bab 11: Simbol Gerbang Logika, Peristiwa Dasar, dan Transfer (5 subbab)</li>
  <li>Bab 12: Aljabar Boolean dan Penyederhanaan Pohon Kesalahan (6 subbab)</li>
  <li>Bab 13: Minimal Cut Sets (MCS) dan Minimal Path Sets (MPS) (5 subbab)</li>
  <li>Bab 14: Kuantifikasi Top Event: Metode Eksak, Inklusi-Eksklusi, dan Aproksimasi (5 subbab)</li>
  <li>Bab 15: Ketergantungan Kegagalan dan Faktor Penyebab Bersama (CCF) (5 subbab)</li>
  <li>Bab 16: Ukuran Kepentingan Komponen: Birnbaum, Fussell-Vesely, dan RAW/RRW (5 subbab)</li>
  <li>Bab 17: Pengantar Event Tree Analysis (ETA) dan Integrasi dengan FTA (5 subbab)</li>
  <li>Bab 18: Pemilihan Metode: Kapan RBD, Kapan FTA, dan Kapan Markov (6 subbab)</li>
  <li>Bab 19: Verifikasi Model, Dokumentasi, dan Studi Kasus Sistem Pompa Industri (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Kedudukan Pemodelan Sistem dalam Rekayasa Keandalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi pemodelan logika sistem—khususnya Reliability Block Diagram (RBD) dan Fault Tree Analysis (FTA)—di dalam kerangka rekayasa keandalan mekanik modern serta perbedaannya dari analisis distribusi komponen tunggal [S1][S2].</p>
  <details>
  <summary><h3>A. Dari keandalan komponen menuju keandalan sistem terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah dari keandalan komponen menuju keandalan sistem terintegrasi dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mengapa kinerja sistem mekanik tidak sekadar rata-rata keandalan komponen penyusunnya, melainkan ditentukan oleh topologi hubungan fungsional dan mekanisme propagasi kegagalan [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Menjelaskan konsep batas sistem (system boundary), fungsi primer dan sekunder, serta perbedaan pendekatan bottom-up (RBD) dan top-down (FTA) pada sistem pompa dan transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan sistem $R_s(t)$ menyatakan peluang sistem menjalankan fungsi yang ditentukan pada selang $[0,t]$; himpunan komponen $C = \{1,2,\dots,n\}$ dengan status biner $x_i(t) \in \{0,1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan awal: (1) tetapkan definisi sukses/gagal fungsional; (2) gambarkan batas fisik dan antarmuka energi/fluida; (3) identifikasi komponen dalam cakupan; (4) pilih representasi RBD atau FTA sesuai arah penalaran [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit pompa sentrifugal dengan 5 komponen seri masing-masing berkeandalan $0{,}98$ memiliki $R_s = 0{,}98^5 = 0{,}90392$ (bukan $0{,}98$). Latihan: hitung $R_s$ untuk 8 segmen pipa seri dengan $R_i = 0{,}99$ dan tafsirkan penurunan keandalannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus distribusi Weibull maupun estimasi MLE komponen tunggal (dibahas di Buku 02 dan Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Bab 2 (fungsi struktur biner) dan Bab 18 (kriteria pemilihan metode RBD vs FTA vs Markov).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rata-rata aritmetika keandalan komponen mencerminkan keandalan sistem seri, sehingga menaksir terlalu tinggi kinerja instalasi.</p>
  </details>
  <details>
  <summary><h3>B. Standar internasional acuan pemodelan RBD, FTA, dan ETA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah standar internasional acuan pemodelan rbd, fta, dan eta dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan struktur normative dan ruang lingkup tiga standar IEC/TC 56 utama yang menjadi rujukan desain sistem andal di sektor industri [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Menguraikan cakupan IEC 61078:2016 untuk RBD, IEC 61025:2006 untuk FTA, dan IEC 62502:2010 untuk ETA beserta hubungan silangnya dengan IEC 61165:2006 (Markov) [S1][S2][S3][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Dependability (IEC 60050-191) memayungi keandalan (reliability), ketersediaan (availability), keterrawatan (maintainability), dan keamanan dukungan pemeliharaan; kode standar ditulis lengkap beserta tahun edisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan standar: gunakan IEC 61078:2016 untuk diagram blok statis/dinamis, IEC 61025:2006 untuk gerbang logika dan cut set pohon kesalahan, IEC 62502:2010 untuk skenario urutan pasca-kejadian pemicu [S1][S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proyek unit kompresor gas bertekanan, tim desain memakai IEC 61078:2016 untuk mengevaluasi target ketersediaan blok $99{,}5\%$ dan IEC 61025:2006 untuk memetakan skenario pecah selubung. Latihan: susun matriks pemilihan standar untuk fasilitas pengolahan air.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi SIL/PL perangkat keselamatan terprogram berdasarkan IEC 61508/ISO 13849 (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Rujukan standar ini digunakan secara konsisten sejak Bab 3 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampur simbol grafis dari NUREG-0492 dan IEC 61025:2006 tanpa legenda simbol eksplisit sehingga pembaca salah menafsirkan gerbang logika.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan keandalan sistem dengan data masukan komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah hubungan keandalan sistem dengan data masukan komponen dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketergantungan akurasi model sistem pada kualitas parameter laju gagal dan ketidakpastian data komponen yang disuplai dari uji umur maupun lapangan [S5][S7].</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi jenis data masukan: laju gagal konstan $\lambda$, peluang gagal saat diminta (PFD), parameter Weibull $(\beta,\eta)$, dan waktu perbaikan rata-rata (MTTR).</p>
  <h4>Definisi &amp; notasi</h4><p>Model statis biner membutuhkan $p_i = R_i(t_m)$ pada waktu misi $t_m$; model berbasis waktu membutuhkan fungsi $R_i(t)$ kontinu dan kondisi operasi rujukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit masukan: (1) pastikan kesesuaian modus gagal komponen terhadap fungsi sistem; (2) periksa keseragaman satuan waktu (jam operasi vs jam kalender); (3) tandai data generik vs data pabrik spesifik [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Katup pengatur dengan $\lambda = 2{,}0\times 10^{-5}\,\text{jam}^{-1}$ pada misi $t_m = 2\,000\,\text{jam}$ menghasilkan $R = e^{-0{,}04} = 0{,}96079$. Latihan: konversi laju gagal per tahun ($8\,760$ jam) ke peluang gagal misi 720 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan metode pengumpulan data garansi Nevada Chart atau regresi Weibull (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 9 (integrasi $R(t)$ berbasis waktu) dan Bab 14 (kuantifikasi top event).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan laju gagal total suatu katup ke dalam blok sistem yang hanya sensitif terhadap modus gagal tertutup tanpa menyaring porsi modus gagal.</p>
  </details>
  <details>
  <summary><h3>D. Definisi kriteria sukses dan batas kondisi operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah definisi kriteria sukses dan batas kondisi operasi dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan peran pernyataan fungsi terukur—termasuk kapasitas minimum, tekanan kerja, dan durasi misi—sebelum menggambar satu pun blok atau pohon kesalahan [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Menyusun pernyataan keberhasilan kuantitatif untuk sistem mekanik (mis. laju alir minimum pompa, rentang tekanan hidrolik, batas getaran izin).</p>
  <h4>Definisi &amp; notasi</h4><p>Status sukses $S = \{\text{kinerja} \ge Q_{\min}\text{ pada } t \in [0,t_m]\}$; perubahan $Q_{\min}$ secara langsung mengubah konfigurasi blok (mis. 2-dari-3 menjadi 1-dari-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kriteria sukses: rumuskan (1) fungsi utama, (2) ambang batas kuantitatif, (3) durasi misi, (4) lingkungan operasi, dan (5) kondisi perawatan yang diizinkan selama misi.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun tiga pompa berkapasitas masing-masing $60\%$ desain memerlukan 2-dari-3 unit aktif ($Q_{\min} = 100\%$ desain), tetapi bila target turun menjadi $50\%$ desain cukup 1-dari-3 aktif. Latihan: rumuskan kriteria sukses untuk sistem pendingin mesin diesel darurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis keselamatan proses LOPA secara penuh maupun investigasi kecelakaan pasca-insiden.</p>
  <h4>Keterkaitan</h4><p>Kriteria sukses ini menentukan indeks $k$ pada Bab 6 (sistem $k$-out-of-$n$) dan rumusan Top Event pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis Top Event terlalu kabur seperti "pompa rusak" alih-alih "laju alir keluar pompa kurang dari 120 m3/jam selama operasi beban puncak".</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja terpadu pemodelan RBD dan FTA sepanjang siklus desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah alur kerja terpadu pemodelan rbd dan fta sepanjang siklus desain dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta tahapan kerja dari desain konsep hingga evaluasi operasi sehingga analisis keandalan memandu keputusan arsitektur sebelum pengadaan perangkat keras [S5][S7].</p>
  <h4>Poin bahasan</h4><p>Tahap desain konsep (alokasi keandalan awal), desain rinci (RBD/FTA kuantitatif), verifikasi dan pemutakhiran data operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasi target: $\prod_{i=1}^{n} R_i^* \ge R_{\text{target}}$ untuk struktur seri; margin keandalan $\Delta R = R_{\text{model}} - R_{\text{target}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan iterasi: susun diagram awal -> lakukan analisis kualitatif (cut set/jalur kritis) -> kuantifikasi baseline -> identifikasi komponen pengungkit -> modifikasi redundansi atau kualitas -> dokumentasikan asumsi [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Target sistem $R_{\text{target}} = 0{,}95$ yang dibagi rata ke 4 subsistem seri menuntut masing-masing $R_i^* = 0{,}95^{1/4} = 0{,}98726$. Latihan: susun alokasi target untuk 3 subsistem seri jika subsistem penggerak dibatasi maksimum $0{,}97$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek pemeliharaan RCM/TPM atau perhitungan biaya siklus hidup (LCC).</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar Bab 1 dan menjadi peta jalan menuju pembahasan teknis Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan pembuatan RBD/FTA sekadar dokumen formalitas pasca-desain tanpa memengaruhi pilihan redundansi atau pemilihan vendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi Struktur, Keadaan Komponen, dan Asumsi Independensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan matematis sistem koheren biner—variabel keadaan, fungsi struktur $\phi(\mathbf{x})$, dan asumsi independensi statistik—sebagai tulang punggung perhitungan RBD maupun FTA [S1][S5].</p>
  <details>
  <summary><h3>A. Variabel keadaan biner dan ruang status sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah variabel keadaan biner dan ruang status sistem dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan representasi matematis keadaan berfungsi dan gagal untuk setiap komponen serta gabungan status sistem secara menyeluruh [S5].</p>
  <h4>Poin bahasan</h4><p>Konvensi biner $x_i = 1$ (berfungsi) vs $x_i = 0$ (gagal); vektor status $\mathbf{x} = (x_1,\dots,x_n)$; jumlah total kombinasi keadaan $2^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada RBD digunakan konvensi sukses ($x_i=1$ sistem bekerja); pada FTA lazim digunakan konvensi gagal ($q_i=1-p_i$) sehingga dualitas harus dijaga dengan ketat [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tabel kebenaran: (1) daftar semua $n$ komponen; (2) bangkitkan $2^n$ baris kombinasi biner; (3) evaluasi status fungsi sistem $\phi(\mathbf{x})$ pada tiap baris berdasarkan fisika sistem; (4) verifikasi konsistensi arah logika.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem 3 katup memiliki $2^3 = 8$ kombinasi status; jika katup A dan B paralel lalu seri dengan C, maka 3 kombinasi menghasilkan $\phi(\mathbf{x}) = 1$. Latihan: susun tabel kebenaran lengkap untuk sistem jembatan 4 komponen sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model multi-state kontinu maupun sistem terdegradasi parsial.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi penurunan fungsi struktur seri (Bab 3), paralel (Bab 4), dan dekomposisi (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Membalik konvensi 1/0 antara persamaan RBD dan FTA sehingga peluang sukses terhitung sebagai peluang gagal.</p>
  </details>
  <details>
  <summary><h3>B. Konsep sistem koheren dan sifat monotonisitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah konsep sistem koheren dan sifat monotonisitas dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat matematis agar suatu model sistem mekanik dianggap koheren dan bebas dari perilaku logika anomali [S5].</p>
  <h4>Poin bahasan</h4><p>Syarat sistem koheren: setiap komponen relevan terhadap keluaran sistem, $\phi(\mathbf{x})$ tidak menurun saat komponen membaik, $\phi(\mathbf{0})=0$, dan $\phi(\mathbf{1})=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen $i$ disebut relevan jika terdapat vektor $\mathbf{x}$ sedemikian sehingga $\phi(1_i,\mathbf{x}) > \phi(0_i,\mathbf{x})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji koherensi: (1) periksa kondisi semua komponen gagal; (2) periksa semua berfungsi; (3) pastikan perbaikan satu komponen tidak pernah menurunkan status sistem; (4) pangkas komponen tak relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup pintas terkunci mati di posisi tertutup sepanjang misi bersifat tidak relevan terhadap laju alir utama sehingga dapat dieliminasi dari $\phi(\mathbf{x})$. Latihan: periksa apakah fungsi $\phi(x_1,x_2) = x_1(1-x_2)$ termasuk sistem koheren.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengupas RBD non-koheren untuk sistem kontrol proteksi berlogika NOT (dirujuk ringkas ke IEC 61078:2016 [S1]).</p>
  <h4>Keterkaitan</h4><p>Mendukung definisi jalur minimal (minimal path sets) dan potongan minimal (minimal cut sets) pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan komponen redundan pasif yang sebenarnya tidak terhubung ke jalur keluaran fungsional, menciptakan perhitungan paralel semu.</p>
  </details>
  <details>
  <summary><h3>C. Dualitas struktur antara fungsi sukses dan fungsi gagal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah dualitas struktur antara fungsi sukses dan fungsi gagal dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan relasi aljabar antara representasi sukses (RBD) dan representasi gagal (FTA) melalui fungsi dual $\phi^D(\mathbf{x})$ [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Transformasi dualitas: $\phi^D(\mathbf{x}) = 1 - \phi(\mathbf{1}-\mathbf{x})$; pemetaan blok seri menjadi gerbang OR dan blok paralel menjadi gerbang AND.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $p_i = P(x_i=1)$ dan $q_i = P(x_i=0) = 1-p_i$, maka peluang gagal sistem $Q_s = 1 - R_s = E[1-\phi(\mathbf{X})]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi RBD ke FTA: (1) ganti setiap blok seri menjadi cabang masukan gerbang OR menuju kegagalan; (2) ganti cabang paralel menjadi masukan gerbang AND; (3) terapkan hukum De Morgan untuk menyederhanakan ekspresi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem seri-paralel dengan $\phi = x_1[1-(1-x_2)(1-x_3)]$ menghasilkan kegagalan sistem $Q_s = 1 - p_1(1-q_2 q_3) = q_1 + p_1 q_2 q_3$. Latihan: buktikan kesetaraan ini dengan ekspansi gerbang OR(C1, AND(C2, C3)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram keputusan biner (BDD) tingkat lanjut secara algoritma pemrograman.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung Bagian RBD (Bab 3–9) dengan Bagian FTA (Bab 10–14).</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang gerbang OR sama dengan penjumlahan murni $q_1 + q_2$ tanpa mengurangkan suku irisan $q_1 q_2$.</p>
  </details>
  <details>
  <summary><h3>D. Asumsi independensi statistik antar-komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah asumsi independensi statistik antar-komponen dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan makna fisis dan batas keabsahan asumsi bahwa kegagalan satu komponen tidak mengubah peluang gagal komponen lainnya [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Independensi stokastik $P(A \cap B) = P(A)P(B)$; faktor pemicu pelanggaran independensi seperti catu daya bersama, getaran berantai, beban lebih, dan kesalahan pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk variabel acak independen: $E[\prod_i X_i] = \prod_i E[X_i]$; bila terdapat korelasi positif $\text{Cov}(X_i,X_j) > 0$, persamaan paralel sederhana akan melebih-lebihkan keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji independensi lapangan: tanyakan (1) apakah komponen berbagi suplai listrik/pelumas/udara instrumen? (2) apakah lokasi fisiknya rentan satu bencana lokal? (3) apakah dirawat oleh teknisi yang sama secara serentak?</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel masing-masing $q = 0{,}05$ tampak memiliki kegagalan bersama $0{,}05^2 = 0{,}0025$, namun jika keduanya berbagi satu rel listrik berpeluang gagal $0{,}01$, peluang gagal aktual melonjak menjadi $0{,}01 + 0{,}99\times 0{,}0025 = 0{,}012475$. Latihan: hitung selisih relatif akibat pengabaian catu daya bersama.</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi rinci model faktor beta untuk CCF disimpan untuk Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca memahami keterbatasan Bab 3–6 sebelum masuk ke model ketergantungan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung peluang gagal komponen paralel tanpa mengecek keberadaan sumber daya atau lingkungan yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Ekspektasi fungsi struktur untuk memperoleh keandalan sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah ekspektasi fungsi struktur untuk memperoleh keandalan sistem dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan teknik penurunan ekspektasi analitis dari ekspresi polinomial multilinear $\phi(\mathbf{x})$ menggunakan sifat idempoten biner $x_i^2 = x_i$ [S5].</p>
  <h4>Poin bahasan</h4><p>Identitas reduksi $x_i^m = x_i$ untuk semua $m \ge 1$; ekspansi multilinear dan substitusi $x_i \to p_i$ hanya sah setelah seluruh pangkat disederhanakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan keandalan: $R_s = E[\phi(X_1,\dots,X_n)]$; untuk komponen yang muncul berulang (shared component), reduksi eksponen wajib dilakukan sebelum memasukkan nilai numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ekspektasi: (1) tulis $\phi(\mathbf{x})$ dalam bentuk perkalian/penjumlahan; (2) jabarkan seluruh tanda kurung; (3) terapkan $x_i^k = x_i$ untuk setiap komponen berulang; (4) ganti $x_i$ dengan $p_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ekspresi mentah memuat $x_1(x_1 + x_2 - x_1 x_2)$, penyederhanaan menghasilkan $x_1^2 + x_1 x_2 - x_1^2 x_2 = x_1$. Untuk $p_1 = 0{,}9$ dan $p_2 = 0{,}8$, hasil benar $0{,}90$, sedangkan substitusi tanpa reduksi keliru menghasilkan $0{,}882$. Latihan: reduksi $(1-(1-x_1)(1-x_2))(1-(1-x_1)(1-x_3))$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode simulasi Monte Carlo untuk jaringan raksasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma utama dalam pembuktian rumus seri-paralel, jembatan (Bab 8), dan kuantifikasi eksak FTA (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti variabel $x_i$ dengan angka $p_i$ ketika komponen yang sama muncul pada dua cabang berbeda, menimbulkan kesalahan kuadrat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konfigurasi Seri dalam Reliability Block Diagram (RBD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur paling mendasar sekaligus paling kritis dalam permesinan: konfigurasi seri, di mana kegagalan satu blok memutus seluruh fungsi sistem [S1][S5].</p>
  <details>
  <summary><h3>A. Hukum perkalian keandalan seri dan konsekuensi jumlah komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah hukum perkalian keandalan seri dan konsekuensi jumlah komponen dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus keandalan seri dan memperlihatkan fenomena penurunan eksponensial keandalan seiring bertambahnya jumlah komponen tanpa redundansi [S1].</p>
  <h4>Poin bahasan</h4><p>Fungsi struktur $\phi(\mathbf{x}) = \prod_{i=1}^{n} x_i$; rumus keandalan $R_s = \prod_{i=1}^{n} R_i$; batas atas $R_s \le \min_i R_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ komponen identik masing-masing berkeandalan $p$, berlaku $R_s = p^n$; untuk komponen berbeda, urutan pemasangan blok tidak memengaruhi nilai $R_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi seri: (1) pastikan setiap blok merupakan syarat mutlak berfungsinya sistem; (2) kumpulkan $R_i$ pada durasi misi yang seragam; (3) kalikan seluruh nilai; (4) bandingkan dengan target spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah jalur transmisi dengan 6 blok seri masing-masing $R_i = 0{,}99$ menghasilkan $R_s = 0{,}99^6 = 0{,}94148$; jika jumlah blok naik menjadi 20, $R_s$ jatuh ke $0{,}81791$. Latihan: hitung keandalan per blok minimal agar 12 komponen seri identik mencapai $R_s = 0{,}95$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan-regangan poros maupun pemilihan bantalan (milik rumpun Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai blok penyusun reduksi pada Bab 5 dan pembanding langsung konfigurasi paralel Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan komponen non-kritis (mis. lampu indikator) secara seri dengan jalur daya utama sehingga mendistorsi estimasi keandalan fungsional.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan laju gagal pada komponen seri eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah penjumlahan laju gagal pada komponen seri eksponensial dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk blok seri berdistribusi eksponensial independen, laju gagal sistem merupakan jumlah aljabar laju gagal masing-masing blok [S5].</p>
  <h4>Poin bahasan</h4><p>Jika $R_i(t) = e^{-\lambda_i t}$, maka $R_s(t) = \exp(-\sum_{i=1}^{n}\lambda_i t)$, sehingga $\lambda_s = \sum_{i=1}^{n}\lambda_i$ dan $\text{MTTF}_s = 1/\lambda_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Besaran $\lambda_i$ dalam satuan kegagalan per jam ($\text{jam}^{-1}$) atau FIT ($10^{-9}\,\text{jam}^{-1}$); wajib diseragamkan sebelum dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) verifikasi asumsi laju gagal konstan; (2) jumlahkan seluruh $\lambda_i$; (3) hitung $R_s(t_m)=e^{-\lambda_s t_m}$; (4) hitung $\text{MTTF}_s = 1/\lambda_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit hidrolik seri memiliki $\lambda_{\text{pompa}}=4{,}0\times 10^{-5}$, $\lambda_{\text{katup}}=1{,}5\times 10^{-5}$, $\lambda_{\text{selang}}=2{,}5\times 10^{-5}\,\text{jam}^{-1}$. Total $\lambda_s = 8{,}0\times 10^{-5}\,\text{jam}^{-1}$, $\text{MTTF}_s = 12\,500\,\text{jam}$, dan $R_s(1\,000)=0{,}92312$. Latihan: hitung kenaikan $\text{MTTF}_s$ jika $\lambda_{\text{pompa}}$ ditekan $50\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi komponen aus (Weibull $\beta > 1$) yang laju gagalnya berubah terhadap waktu; lihat Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode cepat estimasi awal (parts-count style) pada desain konsep mekanik.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai MTTF alih-alih kebalikannya ($1/\text{MTTF}$), yang secara matematis salah besar pada sistem seri.</p>
  </details>
  <details>
  <summary><h3>C. Seri untuk komponen berdistribusi Weibull dengan parameter bentuk berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah seri untuk komponen berdistribusi weibull dengan parameter bentuk berbeda dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus realistis ketika komponen seri memiliki mekanisme keausan berbeda sehingga $\lambda_s$ tidak lagi konstan terhadap waktu [S5].</p>
  <h4>Poin bahasan</h4><p>Fungsi keandalan seri Weibull: $R_s(t) = \exp\left(-\sum_{i=1}^{n}(t/\eta_i)^{\beta_i}\right)$; jika $\beta_i = \beta$ identik, maka $\eta_s = \left(\sum \eta_i^{-\beta}\right)^{-1/\beta}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter skala $\eta_i$ (jam) dan parameter bentuk $\beta_i$ (tak berdimensi); hazard total $h_s(t) = \sum_i (\beta_i/\eta_i)(t/\eta_i)^{\beta_i-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) tabulasi pasangan $(\beta_i, \eta_i)$ tiap blok; (2) hitung eksponen kumulatif $H_i(t_m) = (t_m/\eta_i)^{\beta_i}$; (3) jumlahkan $H_s(t_m) = \sum H_i(t_m)$; (4) hitung $R_s(t_m) = e^{-H_s(t_m)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua blok seri memiliki $(\beta_1=1{,}5,\eta_1=5\,000)$ dan $(\beta_2=2{,}0,\eta_2=4\,000)$ jam. Pada $t_m = 1\,000$ jam: $H_1 = 0{,}2^{1{,}5} = 0{,}08944$, $H_2 = 0{,}25^2 = 0{,}06250$, sehingga $R_s = e^{-0{,}15194} = 0{,}85904$. Latihan: ulangi pada $t_m = 2\,500$ jam untuk melihat dominasi mekanisme keausan blok 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derivasi estimasi parameter Weibull dari data uji (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem seri dengan pembahasan $\text{MTTF}_s$ numerik pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan rata-rata parameter bentuk $\bar{\beta}$ untuk seluruh sistem sehingga mengaburkan dominasi mode aus tercepat pada umur lanjut.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi mata rantai terlemah (weakest link)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah identifikasi mata rantai terlemah (weakest link) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana sensitivitas sistem seri mengungkapkan komponen mana yang memberikan peningkatan keandalan terbesar per upaya perbaikan [S1].</p>
  <h4>Poin bahasan</h4><p>Turunan parsial $\partial R_s / \partial R_i = \prod_{j\ne i} R_j = R_s / R_i$; semakin kecil $R_i$, semakin besar gradien peningkatan keandalan sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Elastisitas relatif: $(\Delta R_s / R_s) \approx (\Delta R_i / R_i)$ untuk perubahan kecil pada satu komponen seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeringkatan prioritas perbaikan: (1) hitung $R_s / R_i$ untuk tiap blok; (2) bandingkan biaya/usaha menaikkan $R_i$ sebesar $\Delta R$; (3) alokasikan anggaran pada blok dengan rasio $\Delta R_s / \text{biaya}$ tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem seri 3 blok memiliki $R_1=0{,}99$, $R_2=0{,}85$, $R_3=0{,}96$ ($R_s=0{,}80784$). Menaikkan $R_2$ sebesar $+0{,}05$ menaikkan $R_s$ sebesar $+0{,}04752$, sedangkan menaikkan $R_1$ sebesar $+0{,}01$ hanya memberi $+0{,}00816$. Latihan: hitung perbandingan gradien kedua blok.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lengkap ukuran kepentingan Birnbaum dan Fussell-Vesely dibahas terpisah di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengambilan keputusan sebelum menambahkan redundansi paralel (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Berinvestasi mempertinggi keandalan blok yang sudah $0{,}995$ sementara membiarkan blok terlemah di $0{,}85$ tetap tanpa perbaikan.</p>
  </details>
  <details>
  <summary><h3>E. Alokasi keandalan seri: metode sama rata vs pembobotan risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah alokasi keandalan seri: metode sama rata vs pembobotan risiko dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan strategi alokasi target keandalan dari tingkat sistem ke blok seri menggunakan metode equal apportionment dan AGREE-style weighting [S7].</p>
  <h4>Poin bahasan</h4><p>Sama rata: $R_i^* = R_{\text{target}}^{1/n}$; pembobotan laju gagal $\lambda_i^* = (w_i / \sum w_j)\lambda_{\text{target}}$ dengan bobot kompleksitas $w_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk batas misi $t_m$: $\lambda_{\text{target}} = -\ln(R_{\text{target}})/t_m$; pastikan $\sum w_i = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah alokasi: (1) konversi $R_{\text{target}}$ menjadi $\lambda_{\text{target}}$; (2) tentukan bobot kompleksitas/kekritisan tiap subsistem; (3) distribusikan anggaran laju gagal; (4) verifikasi kelayakan teknis tiap vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Target sistem $R_{\text{target}}=0{,}90$ selama $1\,000$ jam memberi $\lambda_{\text{target}} = 1{,}0536\times 10^{-4}\,\text{jam}^{-1}$. Dengan bobot subsistem $0{,}5; 0{,}3; 0{,}2$, anggaran laju gagal masing-masing $5{,}268\times 10^{-5}$, $3{,}161\times 10^{-5}$, dan $2{,}107\times 10^{-5}\,\text{jam}^{-1}$. Latihan: periksa apakah perkalian $R_1^* R_2^* R_3^*$ kembali tepat $0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul kontrak hukum penjaminan keandalan vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan praktis bagi penentuan konfigurasi paralel lokal pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi target keandalan sama rata antara poros baja sederhana dan unit pompa kompleks tanpa mempertimbangkan ketercapaian teknologi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konfigurasi Paralel Aktif dan Redundansi Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme utama peningkatan keandalan sistem mekanik: konfigurasi paralel aktif, hukum hasil kurang (diminishing returns), serta perbandingan redundansi tingkat sistem dan tingkat komponen [S1][S5].</p>
  <details>
  <summary><h3>A. Persamaan keandalan paralel aktif dan peluang gagal bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah persamaan keandalan paralel aktif dan peluang gagal bersama dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan dasar sistem paralel penuh (1-out-of-n) di mana sistem tetap berfungsi selama minimal satu jalur aktif masih bekerja [S1].</p>
  <h4>Poin bahasan</h4><p>Fungsi struktur $\phi(\mathbf{x}) = 1 - \prod_{i=1}^{n}(1 - x_i)$; keandalan $R_s = 1 - \prod_{i=1}^{n}(1 - R_i) = 1 - \prod_{i=1}^{n} Q_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang gagal sistem paralel $Q_s = \prod Q_i$ selalu lebih kecil dari komponen paling andal sekalipun, dengan syarat independensi terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan tiap cabang mampu menanggung beban penuh sendirian; (2) ubah tiap $R_i$ menjadi $Q_i = 1 - R_i$; (3) kalikan semua $Q_i$; (4) kurangkan dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel masing-masing $R = 0{,}90$ ($Q = 0{,}10$) menghasilkan $Q_s = 0{,}01$ dan $R_s = 0{,}9900$. Tiga pompa identik memberi $R_s = 1 - 0{,}1^3 = 0{,}9990$. Latihan: hitung $R_s$ untuk dua cabang tidak identik dengan $R_1 = 0{,}92$ dan $R_2 = 0{,}85$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas redundansi berbagi beban (load sharing) maupun cold standby (dibahas di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Melengkapi hukum seri Bab 3 untuk membentuk reduksi kombinasi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dua pompa berkapasitas $50\%$ sebagai paralel penuh padahal keduanya wajib bekerja bersama agar memenuhi kebutuhan aliran.</p>
  </details>
  <details>
  <summary><h3>B. MTTF sistem paralel eksponensial dan laju gagal efektif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah mttf sistem paralel eksponensial dan laju gagal efektif dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa sistem paralel eksponensial tidak lagi berdistribusi eksponensial, sehingga laju gagal efektifnya bergantung pada waktu [S5].</p>
  <h4>Poin bahasan</h4><p>Untuk $n$ komponen identik eksponensial $\lambda$: $R_s(t) = 1 - (1 - e^{-\lambda t})^n$ dan $\text{MTTF}_s = \frac{1}{\lambda}\sum_{k=1}^{n}\frac{1}{k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 2 komponen berbeda $(\lambda_1,\lambda_2)$: $\text{MTTF}_s = \frac{1}{\lambda_1} + \frac{1}{\lambda_2} - \frac{1}{\lambda_1+\lambda_2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung peningkatan umur rata-rata: (1) tentukan $\text{MTTF}_1 = 1/\lambda$; (2) evaluasi deret harmonik untuk $n$ unit identik; (3) bandingkan rasio kenaikan $\text{MTTF}_s / \text{MTTF}_1$ terhadap tambahan biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\lambda = 10^{-4}\,\text{jam}^{-1}$ ($\text{MTTF}_1 = 10\,000$ jam), menambah unit kedua menaikkan MTTF menjadi $15\,000$ jam ($+50\%$), dan unit ketiga menjadi $18\,333$ jam ($+83{,}3\%$). Latihan: hitung $\text{MTTF}_s$ dua unit berbeda dengan $\lambda_1 = 10^{-4}$ dan $\lambda_2 = 2\times 10^{-4}\,\text{jam}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan reparable parallel system (lihat Bab 9 dan Bab 18 untuk Markov).</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan waktu misi ($R_s(t)$) dan rata-rata umur ($\text{MTTF}_s$) sebelum Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\text{MTTF}$ paralel 2 unit identik sebagai $2\times\text{MTTF}_1$ (itu hanya berlaku bagi cold standby sempurna, bukan paralel aktif).</p>
  </details>
  <details>
  <summary><h3>C. Hukum hasil berkurang (diminishing returns) pada penambahan cabang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah hukum hasil berkurang (diminishing returns) pada penambahan cabang dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis penurunan tambahan keandalan marjinal setiap kali cabang paralel baru ditambahkan, terutama saat risiko gagal bersama ikut diperhitungkan [S5].</p>
  <h4>Poin bahasan</h4><p>Kenaikan marjinal $\Delta R(n) = R(n) - R(n-1) = (1-p)^{n-1}p$; pada adanya CCF berpeluang $q_{\text{CCF}}$, batas asimtotik dibatasi oleh $1 - q_{\text{CCF}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio peningkatan $\Delta R(n) / \Delta C(n)$ menjadi indikator kelayakan teknis-ekonomi penambahan cabang redundan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi jumlah cabang optimal: (1) hitung $R_s(n)$ untuk $n=1,2,3,4$; (2) hitung $\Delta R(n)$; (3) bandingkan dengan batas target desain dan batasan ruang/berat/biaya; (4) hentikan penambahan saat CCF mulai mendominasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $R = 0{,}85$, kenaikan dari $n=1$ ke $2$ sebesar $+0{,}1275$, dari $2$ ke $3$ sebesar $+0{,}019125$, dan dari $3$ ke $4$ hanya $+0{,}002869$. Latihan: hitung berapa cabang minimum agar $R_s \ge 0{,}999$ untuk $R = 0{,}85$ tanpa CCF.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis finansial NPV/IRR terperinci atas pengadaan peralatan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung ke pemodelan CCF pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambah cabang ke-4 dan ke-5 tanpa menyadari bahwa satu kegagalan umum catu daya sudah membatasi langit-langit keandalan sistem.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan redundansi tingkat sistem vs tingkat komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah perbandingan redundansi tingkat sistem vs tingkat komponen dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema klasik keandalan bahwa redundansi di tingkat komponen (parallel-series) secara matematis selalu lebih andal daripada redundansi di tingkat sistem (series-parallel) [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan dasar: $[1-(1-p_1)(1-p_2)][1-(1-p_3)(1-p_4)] \ge 1 - (1-p_1 p_3)(1-p_2 p_4)$ untuk seluruh $p_i \in [0,1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-level redundancy (LLR) menghubungkan setiap komponen berpasangan terlebih dahulu; high-level redundancy (HLR) menggandakan seluruh rangkaian sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pilihan arsitektur: (1) hitung $R_{\text{HLR}}$ dan $R_{\text{LLR}}$ dengan jumlah komponen sama; (2) periksa kompleksitas perpipaan/katup switching yang dibutuhkan LLR; (3) pastikan keandalan katup perantara tidak menggerus keuntungan LLR.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat komponen identik $R = 0{,}90$ (dua pasang A dan B): pada HLR diperoleh $R_{\text{HLR}} = 1 - (1-0{,}81)^2 = 0{,}96390$, sedangkan pada LLR diperoleh $R_{\text{LLR}} = (1 - 0{,}1^2)^2 = 0{,}98010$ (selisih $+0{,}01620$). Latihan: ulangi untuk $R = 0{,}80$ dan amati kenaikan selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail pipa header atau katup cek secara fluida hidrolik.</p>
  <h4>Keterkaitan</h4><p>Berperan langsung dalam optimasi arsitektur blok pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keandalan tambahan katup/sambungan silang (cross-connect) yang wajib dipasang saat menerapkan LLR di pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Redundansi paralel tidak simetris dan komponen berbeda kualitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah redundansi paralel tidak simetris dan komponen berbeda kualitas dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur efektivitas pemasangan cabang cadangan dengan keandalan lebih rendah sebagai solusi darurat atau penghematan biaya [S5].</p>
  <h4>Poin bahasan</h4><p>Untuk dua cabang $R_1 \ne R_2$: $R_s = R_1 + R_2 - R_1 R_2$; sensitivitas terhadap cabang kedua $\partial R_s / \partial R_2 = 1 - R_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan penting: bahkan cabang cadangan berkeandalan sedang (mis. $0{,}70$) mampu memangkas peluang gagal sistem secara drastis jika dipasang paralel terhadap cabang utama $0{,}90$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kombinasi asimetris: (1) tetapkan cabang utama $R_1$; (2) hitung $Q_1 = 1 - R_1$; (3) uji beberapa kandidat cabang kedua $R_2$; (4) periksa rasio kenaikan keandalan terhadap harga.</p>
  <h4>Contoh &amp; latihan</h4><p>Cabang utama $R_1 = 0{,}92$ ($Q_1 = 0{,}08$) diparalelkan dengan pompa cadangan murah $R_2 = 0{,}75$ ($Q_2 = 0{,}25$): $R_s = 1 - 0{,}08\times 0{,}25 = 0{,}9800$ (kegagalan turun $75\%$). Latihan: hitung $R_2$ minimum untuk mencapai $R_s = 0{,}99$ bila $R_1 = 0{,}92$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah penuaan berbeda akibat perbedaan material.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan bagi diversitas teknologi yang dijelaskan pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menolak opsi cadangan berbiaya rendah hanya karena $R_2 < R_1$, tanpa menghitung reduksi peluang gagal gabungannya.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh sakelar pemindah dan katup cek pada jalur paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pengaruh sakelar pemindah dan katup cek pada jalur paralel dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan ketidaksempurnaan elemen pengalih (switch/check valve) ke dalam model paralel agar estimasi tidak terlalu optimistis [S1].</p>
  <h4>Poin bahasan</h4><p>Model paralel dengan sakelar seri: $R_s = R_{\text{sw}}[1 - (1-R_1)(1-R_2)]$; model dengan katup cek gagal terbuka/gagal menutup pada masing-masing cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen pengalih menjadi titik kegagalan tunggal (single point of failure) bila diletakkan seri setelah penggabungan dua cabang paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) identifikasi katup cek atau pengalih otomatis pada diagram perpipaan; (2) tempatkan sebagai blok terpisah sesuai modus gagalnya; (3) uji dampak $R_{\text{sw}}$ pada $R_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel masing-masing $R = 0{,}95$ tanpa sakelar memiliki $R_s = 0{,}9975$. Bila keluaran melewati satu sakelar berkeandalan $R_{\text{sw}} = 0{,}97$, maka $R_s = 0{,}97\times 0{,}9975 = 0{,}96758$ (lebih rendah daripada menambah satu pompa lagi). Latihan: hitung $R_{\text{sw}}$ minimum agar sistem tetap melampaui $0{,}99$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rangkaian kontrol listrik PLC pengalih pompa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung ke FTA identifikasi single point of failure pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keandalan katup cek atau header keluaran bersama sehingga diagram paralel tampak bebas dari titik tunggal gagal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konfigurasi Kombinasi Seri-Paralel dan Reduksi Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik reduksi bertahap (block reduction) pada diagram blok keandalan kompleks agar dapat disederhanakan menjadi satu blok ekuivalen yang akurat [S1].</p>
  <details>
  <summary><h3>A. Aturan reduksi blok bertingkat (series-parallel reduction)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah aturan reduksi blok bertingkat (series-parallel reduction) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan algoritma reduksi iteratif yang menggabungkan pasangan blok seri murni dan paralel murni hingga tersisa satu blok tunggal sistem [S1].</p>
  <h4>Poin bahasan</h4><p>Operator reduksi seri $S(R_a,R_b)=R_a R_b$ dan paralel $P(R_a,R_b)=1-(1-R_a)(1-R_b)$ dengan notasi blok ekuivalen $E_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat sah reduksi: tidak ada komponen yang muncul ganda pada lebih dari satu blok dan tidak ada sambungan silang (bridge) yang merusak sifat seri-paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma reduksi: (1) tandai simpul awal dan akhir; (2) cari seluruh sub-rangkaian seri murni, ganti dengan $E_k$; (3) cari seluruh sub-rangkaian paralel murni, ganti dengan $E_{k+1}$; (4) ulangi hingga tersisa 1 blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkaian A seri dengan paralel (B, C) lalu seri dengan D: $R_A=0{,}98, R_B=0{,}90, R_C=0{,}90, R_D=0{,}97$. Reduksi $E_1 = P(0{,}90,0{,}90) = 0{,}9900$; hasil akhir $R_s = 0{,}98\times 0{,}99\times 0{,}97 = 0{,}94109$. Latihan: tambahkan blok E ($0{,}95$) paralel terhadap (B seri F) dan reduksi ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi jaringan jembatan (bridge) yang membutuhkan dekomposisi pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode paling cepat sebelum mengevaluasi sistem kompleks di Bab 6 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan reduksi paralel pada dua blok yang masih terhubung secara diagonal oleh pipa pintas (bypass).</p>
  </details>
  <details>
  <summary><h3>B. Penomoran simpul dan pelacakan komponen berulang (replicated blocks)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah penomoran simpul dan pelacakan komponen berulang (replicated blocks) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara mengenali blok yang mewakili komponen fisik sama yang muncul di dua lokasi logika berbeda dalam RBD [S1].</p>
  <h4>Poin bahasan</h4><p>Indeks komponen unik (ID tag, mis. <code>P-101</code>, <code>V-202</code>); duplikasi visual pada diagram menuntut evaluasi fungsi struktur multilinear, bukan reduksi blok langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penting: dua blok berlabel sama bersifat berkorelasi sempurna ($\rho = 1$), bukan dua variabel acak independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit diagram sebelum reduksi: (1) daftar semua ID tag; (2) hitung frekuensi kemunculan tiap tag; (3) jika frekuensi $> 1$, hentikan reduksi naif dan pindah ke metode pengkondisian/dekomposisi (Bab 8) atau FTA (Bab 12).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika blok A ($R=0{,}90$) muncul di dua cabang paralel bersama B ($0{,}85$) dan C ($0{,}85$), reduksi naif keliru memberi $1-(1-0{,}765)^2 = 0{,}94478$. Evaluasi eksak $A[1-(1-B)(1-C)] = 0{,}90\times 0{,}9775 = 0{,}87975$. Latihan: hitung galat mutlak akibat perlakuan independen semu.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup diagram jaringan biner komputerisasi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar yang kerap terjadi pada Bab 12 (reduksi Boolean FTA) dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap kotak pada gambar RBD otomatis mewakili komponen fisik independen padahal berbagi tag yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan diagram alir proses (PFD/P&ID) menjadi RBD</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pemetaan diagram alir proses (pfd/p&id) menjadi rbd dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan teknik sistematis menerjemahkan gambar perpipaan dan instrumentasi pabrik menjadi topologi blok keandalan yang benar secara fisis [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Konvensi penerjemahan: aliran bercabang ke konsumen paralel vs header pembagi beban; katup isolasi normally-open (NO) vs normally-closed (NC).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta blok selalu bergantung pada fungsi misi yang sedang diuji; satu P&ID dapat menghasilkan beberapa RBD berbeda untuk mode operasi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerjemahan: (1) sorot jalur aliran utama dari sumber ke tujuan pada P&ID; (2) tandai jalur bypass aktif; (3) abaikan jalur pengurasan tertutup selama operasi normal; (4) verifikasi logika bersama insinyur proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem umpan ketel dengan 2 pompa dan 1 katup pintas tertutup normal, saat operasi normal katup pintas tidak masuk ke RBD produksi; jika katup pintas dapat dibuka manual dalam $<5$ menit, ia dimodelkan sebagai cabang cadangan dengan peluang gagal buka. Latihan: petakan sistem pelumasan bantalan turbin 2 pompa + 1 filter dupleks menjadi RBD.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan standar simbol gambar P&ID berdasarkan ISA-5.1.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting antara insinyur proses dan insinyur keandalan dalam studi kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tata letak geografis P&ID langsung menjadi gambar RBD padahal hubungan logika keandalan sering berlawanan dengan susunan pipa.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sensitivitas perubahan topologi blok</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah analisis sensitivitas perubahan topologi blok dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dampak penambahan satu komponen paralel pada lokasi berbeda dalam sistem kombinasi seri-paralel [S5].</p>
  <h4>Poin bahasan</h4><p>Uji variasi struktur $\Delta R_s = R_s^{\text{baru}} - R_s^{\text{lama}}$ untuk setiap kandidat posisi redundansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pengungkit lokasi bergantung pada nilai $R_i$ lokal dan faktor pengali sisa sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi cepat: (1) hitung baseline $R_s$; (2) simulasi pemasangan redundansi pada tiap blok seri kritis satu per satu; (3) urutkan hasil berdasarkan $\Delta R_s$; (4) pertimbangkan berat, ruang, dan biaya perawatan tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari rangkaian A($0{,}98$)-P(B=$0{,}90$,C=$0{,}90$)-D($0{,}97$), baseline $R_s = 0{,}94109$. Menggandakan D memberi $R_s = 0{,}96933$ ($+0{,}02824$), sedangkan menggandakan B memberi $0{,}94964$ ($+0{,}00855$). Latihan: bandingkan dengan menggandakan A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi heuristik seperti genetic algorithm.</p>
  <h4>Keterkaitan</h4><p>Mendukung prioritas keputusan desain yang diperdalam lewat ukuran kepentingan di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menambah unit cadangan pada subsistem yang sudah paralel sementara subsistem seri berkeandalan $0{,}97$ tetap menjadi hambatan utama.</p>
  </details>
  <details>
  <summary><h3>E. Validasi numerik reduksi blok dengan uji batas ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah validasi numerik reduksi blok dengan uji batas ekstrem dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan pemeriksaan kewajaran cepat (sanity checks) untuk memastikan rumus reduksi akhir tidak mengandung kesalahan aljabar [S5].</p>
  <h4>Poin bahasan</h4><p>Uji batas ekstrem: (1) semua $R_i = 0 \implies R_s = 0$; (2) semua $R_i = 1 \implies R_s = 1$; (3) satu blok seri $R_k = 0 \implies R_s = 0$; (4) satu cabang paralel $R_m = 1 \implies R_s = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji simetri: menukar posisi dua blok paralel identik atau urutan dua blok seri tidak boleh mengubah nilai $R_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan checklist 4 uji batas di lembar kerja atau skrip Python setiap kali menurunkan persamaan analitis sistem kombinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumus sistem A seri dengan paralel (B,C) adalah $R_s = R_A[1-(1-R_B)(1-R_C)]$. Uji: jika $R_B=1$, maka $R_s = R_A$; jika $R_A=0$, maka $R_s = 0$; jika semua $0{,}5$, $R_s = 0{,}375$. Latihan: susun uji batas untuk sistem kombinasi 3 tingkat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian aljabar formal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik verifikasi model pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung melaporkan hasil akhir dari spreadsheet panjang tanpa melakukan satu pun uji batas nol dan satu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sistem k-out-of-n:G dan Identik vs Non-Identik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur redundansi parsial k-out-of-n:G (sistem bekerja jika minimal k dari n komponen berfungsi), yang sangat lazim pada pompa majemuk, katup pengaman, dan kipas pendingin [S1][S5].</p>
  <details>
  <summary><h3>A. Distribusi binomial untuk sistem k-out-of-n:G identik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah distribusi binomial untuk sistem k-out-of-n:g identik dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus eksak untuk $n$ komponen identik independen di mana sistem sukses jika minimal $k$ unit berfungsi [S1].</p>
  <h4>Poin bahasan</h4><p>Rumus binomial: $R_{k/n} = \sum_{i=k}^{n} \binom{n}{i} p^i (1-p)^{n-i}$; kasus khusus $k=n$ (seri) dan $k=1$ (paralel penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Huruf <code>:G</code> berarti <em>good</em> (sukses); pasangan dualnya <code>k-out-of-n:F</code> (<em>failed</em>) berarti sistem gagal jika minimal $k$ unit gagal, setara dengan $(n-k+1)$-out-of-$n$:G [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pastikan apakah kapasitas tiap unit cukup untuk syarat $k$; (2) hitung koefisien binomial $\binom{n}{i}$; (3) jumlahkan peluang dari $i=k$ hingga $n$; (4) periksa total probabilitas $i=0..n$ sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun 2-out-of-3 pompa ($n=3,k=2$) dengan $p=0{,}90$: $R_{2/3} = 3(0{,}9)^2(0{,}1) + (0{,}9)^3 = 0{,}243 + 0{,}729 = 0{,}9720$. Latihan: hitung $R_{3/4}$ dan $R_{2/4}$ untuk $p=0{,}90$ lalu bandingkan kenaikan keandalannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan vote PLC/DCS keselamatan (milik rumpun Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep seri (Bab 3) dan paralel (Bab 4) ke spektrum redundansi parsial.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan <code>2-out-of-3:G</code> dengan <code>2-out-of-3:F</code> (padahal <code>2-out-of-3:F</code> kebetulan sama, tetapi <code>2-out-of-4:F</code> setara dengan <code>3-out-of-4:G</code>).</p>
  </details>
  <details>
  <summary><h3>B. Sistem k-out-of-n:G dengan komponen non-identik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah sistem k-out-of-n:g dengan komponen non-identik dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus praktis ketika komponen paralel parsial memiliki usia, merek, atau laju gagal berbeda sehingga rumus binomial tidak sah [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Penjumlahan seluruh kombinasi keadaan sukses yang memiliki sedikitnya $k$ komponen bernilai 1: $R_s = \sum_{\sum x_i \ge k} \prod_{i=1}^{n} p_i^{x_i}(1-p_i)^{1-x_i}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n=3$ non-identik $(p_1,p_2,p_3)$ pada 2-out-of-3: $R_{2/3} = p_1 p_2 + p_1 p_3 + p_2 p_3 - 2 p_1 p_2 p_3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma rekursi (Poisson-Binomial): bangun distribusi jumlah komponen aktif $P(K=j)$ secara bertahap satu komponen demi satu komponen untuk menghindari enumerasi $2^n$ yang lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga kompresor dengan $p_1=0{,}95, p_2=0{,}90, p_3=0{,}85$ dalam skema 2-out-of-3: $R_{2/3} = 0{,}855 + 0{,}8075 + 0{,}765 - 2(0{,}72675) = 0{,}97400$. Latihan: bandingkan dengan nilai hampiran binomial menggunakan rata-rata $\bar{p} = 0{,}90$ ($0{,}97200$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma FFT untuk $n > 100$.</p>
  <h4>Keterkaitan</h4><p>Memberikan ketepatan perhitungan bagi sistem dengan jadwal overhaul bergilir.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata aritmetika $\bar{p}$ untuk mewakili komponen non-identik ekstrem (mis. $0{,}99$ dan $0{,}60$), yang dapat menghasilkan selisih besar.</p>
  </details>
  <details>
  <summary><h3>C. MTTF sistem k-out-of-n:G eksponensial identik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah mttf sistem k-out-of-n:g eksponensial identik dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup waktu rata-rata hingga gagal untuk sistem pemungutan parsial dengan laju gagal konstan identik [S5].</p>
  <h4>Poin bahasan</h4><p>Rumus harmonik: $\text{MTTF}_{k/n} = \frac{1}{\lambda}\sum_{i=k}^{n}\frac{1}{i}$ untuk $n$ unit identik independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhatikan kasus batas: untuk $k=n$, $\text{MTTF}=1/(n\lambda)$; untuk $k=1$, kembali ke deret penuh $\frac{1}{\lambda}\sum_{i=1}^n 1/i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perbandingan: hitung rasio $\text{MTTF}_{k/n} / (1/\lambda)$ untuk berbagai pilihan $n$ dan $k$ agar tim memahami untung rugi skema <code>n+1</code> vs <code>n+2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\lambda = 10^{-4}\,\text{jam}^{-1}$: sistem 2-out-of-3 memberi $\text{MTTF} = 10\,000(1/2 + 1/3) = 8\,333{,}3$ jam (lebih rendah dari satu unit tunggal $10\,000$ jam!), meskipun keandalan misi pendeknya jauh lebih tinggi. Latihan: hitung MTTF untuk 2-out-of-4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komponen aus Weibull (dibahas numerik di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa metrik $R(t_m)$ lebih informatif daripada MTTF tunggal untuk misi pendek.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah redundansi <code>2-out-of-3</code> selalu membuat MTTF lebih besar dari satu unit berkapasitas $100\%$.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena persilangan kurva R(t) antara 1-unit vs 2-out-of-3</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah fenomena persilangan kurva r(t) antara 1-unit vs 2-out-of-3 dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara analitis titik persilangan di mana sistem 2-out-of-3 mulai berkinerja lebih buruk daripada satu unit tunggal pada misi sangat panjang [S5].</p>
  <h4>Poin bahasan</h4><p>Titik potong diperoleh dengan menyelesaikan $3p^2 - 2p^3 = p \implies p(2p^2 - 3p + 1) = 0 \implies p = 0{,}5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk seluruh misi dengan $p(t_m) > 0{,}5$, sistem 2-out-of-3 mengungguli 1-unit tunggal; untuk $p(t_m) < 0{,}5$, peluang gagal massal membuatnya justru lebih cepat jatuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) plot $R_{1}(t)$ dan $R_{2/3}(t)$ pada rentang misi desain; (2) pastikan waktu misi $t_m$ berada jauh di sebelah kiri titik silang ($t_m < \ln 2 / \lambda$ untuk eksponensial).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\lambda = 10^{-4}\,\text{jam}^{-1}$, titik potong terjadi di $t^* = \ln(2)/10^{-4} = 6\,931{,}5$ jam. Sebelum itu (mis. $t_m=1\,000$ jam), $R_{2/3}=0{,}9745 > R_1=0{,}9048$. Latihan: tentukan titik potong kurva 3-out-of-4 vs 1-unit tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kebijakan perbaikan daring (online repair) yang menggeser kurva secara dramatis.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis kurva $R(t)$ ke Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih skema <code>2-out-of-3</code> untuk misi tanpa perbaikan yang durasinya melewati umur median komponen tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Representasi k-out-of-n dalam RBD dan ekuivalensi gerbang voting</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah representasi k-out-of-n dalam rbd dan ekuivalensi gerbang voting dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan bagaimana blok voting <code>k/n</code> digambarkan secara baku di IEC 61078:2016 serta padanannya dalam gerbang FTA [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Notasi blok <code>k/n</code> dengan cabang paralel bernilai $n$; padanan FTA memakai gerbang kombinasi <code>k/n</code> (atau ekspansi OR dari $\binom{n}{n-k+1}$ gerbang AND).</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi <code>2-out-of-3:G</code> gagal setara dengan $(A\cap B)\cup(A\cap C)\cup(B\cap C)$ pada FTA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) tentukan $m = n - k + 1$ (jumlah gagal minimum agar sistem jatuh); (2) bentuk semua kombinasi $m$ komponen; (3) hubungkan tiap kombinasi dengan gerbang AND lalu gabungkan melalui gerbang OR.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem <code>3-out-of-5:G</code> memiliki $m = 5 - 3 + 1 = 3$, sehingga menghasilkan $\binom{5}{3} = 10$ minimal cut sets berorde 3. Latihan: tuliskan seluruh cut set kegagalan untuk <code>2-out-of-4:G</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keterbatasan tata letak grafis perangkat lunak FTA komersial.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca langsung untuk konsep Minimal Cut Sets di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung jumlah kombinasi cut set dengan memakai $\binom{n}{k}$ alih-alih $\binom{n}{n-k+1}$ saat $k \ne n-k+1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Redundansi Siaga (Standby) dan Diversitas Mekanisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan arsitektur redundansi aktif dari redundansi siaga (cold, warm, hot standby) serta memperkenalkan prinsip diversitas untuk memitigasi kegagalan penyebab bersama [S1][S5].</p>
  <details>
  <summary><h3>A. Klasifikasi redundansi: hot, warm, dan cold standby</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah klasifikasi redundansi: hot, warm, dan cold standby dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga mode pengoperasian unit cadangan berdasarkan tingkat pembebanan dan laju gagal selama menunggu giliran aktif [S1].</p>
  <h4>Poin bahasan</h4><p>Laju gagal siaga $\lambda_s$: cold ($\lambda_s = 0$), warm ($0 < \lambda_s < \lambda_a$), hot ($\lambda_s = \lambda_a$, identik dengan paralel aktif).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap mode memerlukan mekanisme deteksi gagal dan pengalihan (sensing & switching) dengan peluang sukses $R_{\text{sw}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan mode siaga: (1) tentukan toleransi waktu jeda pengalihan (transfer time); (2) jika jeda 0 detik wajib, gunakan hot/aktif; (3) jika beberapa menit diizinkan, pertimbangkan cold/warm untuk memperpanjang umur komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit genset cadangan diesel darurat tidak menerima beban saat listrik normal namun dapat gagal karena degradasi baterai/bahan bakar (warm standby). Latihan: klasifikasikan mode siaga untuk pompa pelumas bantu, katup pengaman pegas, dan accumulator hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman pengontrol ATS listrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan rumus cold standby di subbab B dan warm standby di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan unit genset yang terparkir berbulan-bulan di ruangan lembap sebagai cold standby ideal ($\lambda_s = 0$).</p>
  </details>
  <details>
  <summary><h3>B. Model matematis cold standby sempurna dan tidak sempurna</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah model matematis cold standby sempurna dan tidak sempurna dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan keandalan cold standby 2 unit eksponensial identik dengan distribusi Poisson/Erlang dan menyertakan peluang gagal sakelar [S5].</p>
  <h4>Poin bahasan</h4><p>Cold standby sempurna: $R_s(t) = e^{-\lambda t}(1 + \lambda t)$ dan $\text{MTTF}_s = 2/\lambda$; dengan sakelar berpeluang sukses $p_{\text{sw}}$: $R_s(t) = e^{-\lambda t}(1 + p_{\text{sw}}\lambda t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ unit identik cold standby sempurna: $R_s(t) = e^{-\lambda t}\sum_{k=0}^{n-1}\frac{(\lambda t)^k}{k!}$ dan $\text{MTTF}_s = n/\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan asumsi $\lambda_s = 0$ valid; (2) hitung nilai tak berdimensi $\lambda t_m$; (3) evaluasi suku deret Poisson hingga $n-1$; (4) kalikan faktor $p_{\text{sw}}$ pada suku peralihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua unit dengan $\lambda = 10^{-4}\,\text{jam}^{-1}$ pada $t_m = 2\,000$ jam ($\lambda t_m = 0{,}2$): paralel aktif memberi $R = 0{,}96714$; cold standby sempurna memberi $R = e^{-0{,}2}(1{,}2) = 0{,}98248$; bila $p_{\text{sw}} = 0{,}95$, hasilnya $0{,}97429$. Latihan: hitung nilai ambang $p_{\text{sw}}$ di mana cold standby menjadi kalah dari paralel aktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cold standby non-eksponensial (membutuhkan konvolusi integral).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung ke perhitungan analisis Markov untuk warm standby di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus cold standby sempurna tanpa mengecek apakah kegagalan start-on-demand ($1-p_{\text{sw}}$) justru menghilangkan seluruh keuntungan siaga.</p>
  </details>
  <details>
  <summary><h3>C. Model warm standby dua unit eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah model warm standby dua unit eksponensial dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan rumus tertutup untuk sistem dua unit identik ketika unit cadangan memiliki laju gagal siaga $\lambda_s$ yang lebih rendah dari laju gagal aktif $\lambda_a$ [S5].</p>
  <h4>Poin bahasan</h4><p>Rumus warm standby: $R_s(t) = e^{-\lambda_a t} + \frac{\lambda_a}{\lambda_s}\left(e^{-\lambda_a t} - e^{-(\lambda_a+\lambda_s)t}\right)$ untuk $\lambda_s > 0$ dengan sakelar ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kasus umum dengan sakelar $p_{\text{sw}}$ dan $\lambda_a \ne \lambda_s$: periksa batas $\lambda_s \to 0$ (menuju cold standby) dan $\lambda_s \to \lambda_a$ (menuju paralel aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tetapkan rasio $r = \lambda_s / \lambda_a$; (2) hitung eksponen $-\lambda_a t_m$ dan $-(\lambda_a+\lambda_s)t_m$; (3) substitusi ke rumus; (4) verifikasi nilai selalu terletak antara cold dan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\lambda_a = 10^{-4}$, $\lambda_s = 2\times 10^{-5}\,\text{jam}^{-1}$ ($r=0{,}2$), pada $t_m = 2\,000$ jam: $R_s = e^{-0{,}2} + 5(e^{-0{,}2} - e^{-0{,}24}) = 0{,}81873 + 5(0{,}03210) = 0{,}97925$ (tepat di antara aktif $0{,}96714$ dan cold $0{,}98248$). Latihan: uji hasil saat $\lambda_s = 5\times 10^{-5}\,\text{jam}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem lebih dari 2 unit atau dengan perbaikan, arahkan pembaca ke rantai Markov (IEC 61165:2006 [S6], Bab 18).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum redundansi pada Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Salah memakai rumus pembagian $\lambda_a / \lambda_s$ ketika $\lambda_s = 0$ yang memicu pembagian nol.</p>
  </details>
  <details>
  <summary><h3>D. Konsep diversitas (diversity) vs redundansi murni</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah konsep diversitas (diversity) vs redundansi murni dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengulangan komponen identik (redundansi) dari pemakaian dua teknologi/prinsip kerja berbeda (diversitas) untuk mematahkan kerentanan CCF [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Redundansi: dua unit identik; diversitas fungsional/fisik: dua prinsip kerja berbeda (mis. pompa sentrifugal elektrik + pompa torak uap/diesel).</p>
  <h4>Definisi &amp; notasi</h4><p>Keefektifan diversitas diukur dari penurunan koefisien penyebab bersama $\beta$ dari kisaran tipikal $0{,}05\text{--}0{,}10$ menuju lebih rendah pada batas yang dapat dibuktikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi penerapan: (1) identifikasi penyebab gagal umum (mis. hilang listrik, korosi fluida spesifik, cacat produksi satu batch); (2) pilih pasangan divergen yang tidak berbagi kerentanan tersebut; (3) dokumentasikan tambahan biaya suku cadang dan pelatihan teknisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa elektrik identik lumpuh bersamaan saat padam listrik total. Kombinasi satu pompa elektrik dan satu pompa diesel tetap memasok aliran air pendingin darurat dengan mengorbankan keseragaman pemeliharaan. Latihan: rancang pasangan divergen untuk pengukuran level cairan tangki bertekanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diversitas perangkat lunak komputerisasi keselamatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi mitigasi utama terhadap temuan CCF pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyebut dua pompa berbeda merek namun sama-sama bergantung pada satu panel daya listrik sebagai sistem berdiversitas penuh.</p>
  </details>
  <details>
  <summary><h3>E. Redundansi berbagi beban (load sharing) secara kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah redundansi berbagi beban (load sharing) secara kualitatif dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan konsep sistem di mana kegagalan satu cabang meningkatkan tegangan/beban dan laju gagal pada cabang yang tersisa [S5].</p>
  <h4>Poin bahasan</h4><p>Laju gagal awal $\lambda_0$ saat dua unit berbagi beban $50\%$, meningkat menjadi $\lambda_1 > \lambda_0$ saat satu unit harus memikul beban $100\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan analitis 2-unit load sharing eksponensial: $R_s(t) = e^{-2\lambda_0 t} + \frac{2\lambda_0}{\lambda_1 - 2\lambda_0}(e^{-2\lambda_0 t} - e^{-\lambda_1 t})$ (selama $\lambda_1 \ne 2\lambda_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) identifikasi apakah sisa komponen mengalami kenaikan beban/putaran saat satu unit mati; (2) peroleh rasio peningkatan laju gagal $\lambda_1 / \lambda_0$ dari data derating; (3) bandingkan dengan model paralel independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kabel baja paralel dengan $\lambda_0 = 10^{-5}$ saat beban terbagi dan $\lambda_1 = 4\times 10^{-5}\,\text{jam}^{-1}$ saat satu putus. Pada $t = 5\,000$ jam: $R_s = e^{-0{,}1} + \frac{2}{2}(e^{-0{,}1} - e^{-0{,}2}) = 0{,}90484 + (0{,}90484 - 0{,}81873) = 0{,}99094$. Latihan: bandingkan jika diasumsikan independen ($\lambda_1 = \lambda_0$).</p>
  <h4>Batas Cakupan</h4><p>Analisis fisika kelelahan akibat kenaikan beban dijelaskan pada Buku 05 (Physics of Failure).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh batas asumsi independensi yang diperkuat dalam Bab 18 (Markov).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus paralel independen untuk dua baut/tali baja yang memikul beban bersama padahal kegagalan satu unit seketika menggandakan tegangan unit kedua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Jaringan Non-Seri-Paralel: Metode Dekomposisi dan Jalur-Potong</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani diagram blok kompleks yang tidak dapat direduksi dengan aturan seri-paralel biasa—terutama struktur jembatan (bridge)—menggunakan dekomposisi kondisi, path sets, dan cut sets [S1][S5].</p>
  <details>
  <summary><h3>A. Pengenalan struktur jembatan (bridge network) dalam mekanika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pengenalan struktur jembatan (bridge network) dalam mekanika dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa konfigurasi pipa silang, katup penghubung (tie-line), dan jalur pelumasan lintas-poros menghasilkan struktur non-seri-paralel [S1].</p>
  <h4>Poin bahasan</h4><p>Struktur jembatan 5 komponen: blok input (1,2), blok output (4,5), dan blok penghubung dua arah (3) yang menghubungkan simpul tengah atas dan bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemasangan elemen penghubung dua arah membuat aliran bisa melewati jalur <code>1-3-5</code> maupun <code>2-3-4</code>, sehingga melanggar syarat pemisahan blok seri-paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi struktur non-seri-paralel: (1) uji apakah masih ada dua blok seri atau paralel murni; (2) bila tidak ada namun jaringan belum tersisa 1 blok, cari elemen simpul silang (keystone component).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua jalur pendingin sejajar (pompa 1 -> penukar kalor 4; pompa 2 -> penukar kalor 5) dihubungkan oleh katup silang tengah (3). Jika pompa 1 dan penukar kalor 5 rusak, pendinginan tetap berjalan lewat <code>2-3-4</code>. Latihan: gambar RBD jaringan tersebut beserta 4 jalur sukses minimalnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aliran fluida dua arah secara termohidrolik maupun penurunan tekanan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus uji bagi seluruh metode analitis pada subbab B hingga E.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memecah struktur jembatan menjadi dua seri-paralel terpisah sehingga mengabaikan jalur silang atau menghitung blok 3 dua kali.</p>
  </details>
  <details>
  <summary><h3>B. Metode dekomposisi (factoring / pivoting / hukum probabilitas total)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah metode dekomposisi (factoring / pivoting / hukum probabilitas total) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan penyelesaian eksak jaringan jembatan melalui pengkondisian status komponen kunci (keystone) menjadi dua sub-jaringan seri-paralel [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Hukum probabilitas total: $R_s = P(S \mid x_k=1)p_k + P(S \mid x_k=0)(1-p_k)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat komponen penghubung $k$ berfungsi ($x_k=1$), dua simpulnya disatukan (kontraksi); saat gagal ($x_k=0$), cabang $k$ dihapus dari diagram (delesi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dekomposisi: (1) pilih komponen kunci yang memutus struktur jembatan (biasanya blok 3); (2) gambar sub-RBD untuk $x_k=1$ (reduksi menjadi seri dari dua blok paralel); (3) gambar sub-RBD untuk $x_k=0$ (paralel dari dua blok seri); (4) gabungkan berbobot $p_k$ dan $1-p_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jembatan 5 komponen identik masing-masing $p = 0{,}90$: $R_{s|x_3=1} = (1-0{,}1^2)^2 = 0{,}98010$; $R_{s|x_3=0} = 1-(1-0{,}81)^2 = 0{,}96390$. Maka $R_s = 0{,}90(0{,}98010) + 0{,}10(0{,}96390) = 0{,}97848$. Latihan: ulangi untuk komponen non-identik $p_1=0{,}95, p_2=0{,}90, p_3=0{,}85, p_4=0{,}92, p_5=0{,}88$.</p>
  <h4>Batas Cakupan</h4><p>Untuk jembatan bertingkat ganda, dekomposisi berulang menjadi besar sehingga perangkat lunak BDD lebih efisien.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan koneksi langsung terhadap ketaksamaan LLR dan HLR di Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah blok yang gagal menjadi rangkaian terbuka (open circuit) dan blok berfungsi menjadi hubung singkat logis (short circuit).</p>
  </details>
  <details>
  <summary><h3>C. Metode himpunan jalur minimal (minimal path sets)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah metode himpunan jalur minimal (minimal path sets) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perolehan keandalan sistem sebagai gabungan peluang seluruh jalur sukses minimal dari titik masukan ke keluaran [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Minimal path set $P_j$: himpunan komponen terkecil yang bila seluruhnya berfungsi menjamin sistem berfungsi; struktur $\phi(\mathbf{x}) = 1 - \prod_{j=1}^{s}(1 - \prod_{i\in P_j} x_i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan jembatan 5 komponen memiliki 4 minimal path sets: $P_1=\{1,4\}$, $P_2=\{2,5\}$, $P_3=\{1,3,5\}$, dan $P_4=\{2,3,4\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) telusuri semua rute tanpa putaran (loop-free) dari simpul awal ke akhir; (2) buang rute yang memuat rute lain sebagai himpunan bagian; (3) tulis fungsi struktur gabungan; (4) terapkan reduksi idempoten $x_i^2 = x_i$ sebelum substitusi $p_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai 4 jalur jembatan di atas, reduksi ekspektasi menghasilkan polinomial tepat 5 variabel yang memberi $R_s = 0{,}97848$ untuk $p=0{,}90$ (cocok persis dengan dekomposisi). Latihan: verifikasi apakah rute $\{1,3,4,5\}$ termasuk minimal path set.</p>
  <h4>Batas Cakupan</h4><p>Ulasan lanjutan himpunan potongan dan algoritma MOCUS disajikan di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode alternatif ketika komponen kunci dekomposisi sulit ditemukan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh minimal path sets saling lepas sehingga menjumlahkan peluangnya dan menghasilkan angka $> 1$.</p>
  </details>
  <details>
  <summary><h3>D. Metode himpunan potongan minimal (minimal cut sets) dari RBD</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah metode himpunan potongan minimal (minimal cut sets) dari rbd dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perolehan batas atas peluang gagal sistem dari daftar himpunan komponen terkecil yang bila gagal bersamaan memutus seluruh aliran [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Minimal cut set $K_j$: $Q_s = E[1-\phi] = P(\bigcup_{j=1}^{c} E_{K_j})$; orde cut set menyatakan jumlah komponen dalam himpunan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan jembatan 5 komponen memiliki 4 minimal cut sets: $K_1=\{1,2\}$, $K_2=\{4,5\}$, $K_3=\{1,3,5\}$, dan $K_4=\{2,3,4\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gambar garis potong imajiner yang memisahkan simpul masuk dan keluar; (2) catat blok yang terpotong; (3) eliminasi superset; (4) hitung batas atas $Q_s \le \sum P(K_j)$ atau nilai eksak lewat inklusi-eksklusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jembatan identik $p=0{,}90$ ($q=0{,}10$): jumlah peluang 4 cut set $2(0{,}1^2) + 2(0{,}1^3) = 0{,}02200$, sedangkan nilai eksak $Q_s = 1 - 0{,}97848 = 0{,}02152$ (galat konservatif sangat kecil $+0{,}00048$). Latihan: uji ketelitian batas tersebut bila $q=0{,}30$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manipulasi logika pohon kesalahan berbasis gerbang (dibahas di Bab 12–14).</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang RBD dengan logika cut set FTA di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cut set diagonal $\{1,3,5\}$ dan $\{2,3,4\}$ sehingga menaksir terlalu optimis bahwa hanya dua cut set orde 2 yang mengancam sistem.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan batas bawah dan atas (Esary-Proschan & Rare Event)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pendekatan batas bawah dan atas (esary-proschan & rare event) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan rumus batas cepat konservatif ketika jumlah jalur atau potongan terlalu besar untuk diekspansi secara aljabar manual [S5].</p>
  <h4>Poin bahasan</h4><p>Batas atas kegagalan (rare event / Boole): $Q_s \le \sum_j P(K_j)$; batas bawah Esary-Proschan: $R_s \ge \prod_{j=1}^{c}(1 - P(K_j))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi keandalan komponen ($q_i \ll 1$), celah antara batas bawah dan batas atas menyempit secara cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi cepat: (1) hitung peluang tiap minimal cut set $Q(K_j) = \prod_{i\in K_j} q_i$; (2) hitung batas atas $Q_{\text{max}} = \sum Q(K_j)$; (3) hitung $R_{\text{min}} = \prod(1-Q(K_j))$; (4) jika rentang cukup sempit, keputusan desain dapat segera diambil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan $q=0{,}10$: $Q(K_1)=Q(K_2)=0{,}01$, $Q(K_3)=Q(K_4)=0{,}001$. Batas $R_{\text{min}} = (0{,}99)^2(0{,}999)^2 = 0{,}97814$ dan $R_{\text{max}} = 1 - 0{,}02152$ (eksak di dalam $[0{,}97814,\,0{,}97848]$). Latihan: hitung rentang batas tersebut untuk $q=0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti metode eksak untuk sistem berkeandalan rendah ($p < 0{,}7$).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar aproksimasi kuantitatif FTA pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas Boole $\sum P(K_j)$ pada sistem dengan peluang gagal komponen tinggi hingga melampaui nilai 1.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi arah aliran pada elemen penghubung jembatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah verifikasi arah aliran pada elemen penghubung jembatan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemodel memeriksa apakah elemen penghubung jembatan bersifat dua arah (bidirectional) atau satu arah (unidirectional seperti katup cek) [S1].</p>
  <h4>Poin bahasan</h4><p>Jembatan searah (<code>2 -> 3 -> 4</code> diizinkan, <code>1 -> 3 -> 5</code> diblokir) menurunkan jumlah minimal path sets dari 4 menjadi 3 dan menambah satu jalur gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi arah mengubah struktur matriks ketetanggaan (adjacency matrix) dari graf tak berarah menjadi graf berarah (DAG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit katup penghubung: (1) periksa simbol katup cek/pengatur arah pada P&ID; (2) bila satu arah, hapus path set berlawanan arah dari daftar; (3) hitung ulang $R_s$ dan bandingkan selisihnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan identik $p=0{,}90$, bila cabang 3 hanya mengalir dari bawah ke atas (<code>2-3-4</code>), maka $R_s = 0{,}90\times 0{,}9729 + 0{,}10\times 0{,}9639$ (menurun dibanding dua arah $0{,}97848$). Latihan: hitung nilai eksak jembatan searah dengan dekomposisi $x_3=1$ dan $x_3=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis hidrolik balik (water hammer) pada penutupan katup cek.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian topologi statis RBD sebelum beralih ke analisis berbasis waktu Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggambar jembatan dua arah padahal pipa penghubung dilengkapi check valve satu arah sehingga salah menilai redundansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perhitungan R(t), MTTF Sistem, dan Ketersediaan dari Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan model logika blok statis dengan fungsi waktu $R_i(t)$, integrasi numerik MTTF sistem non-eksponensial, serta evaluasi ketersediaan (availability) pada blok yang dapat diperbaiki [S1][S5].</p>
  <details>
  <summary><h3>A. Evaluasi kurva keandalan sistem berbasis waktu R_s(t)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah evaluasi kurva keandalan sistem berbasis waktu r_s(t) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan substitusi fungsi waktu $R_i(t)$ (eksponensial, Weibull, lognormal) langsung ke dalam fungsi struktur sistem untuk menghasilkan profil misi [S1].</p>
  <h4>Poin bahasan</h4><p>Evaluasi titik demi titik $R_s(t_k) = \Phi(R_1(t_k), R_2(t_k), \dots, R_n(t_k))$ pada kisi waktu $t_0, t_1, \dots, t_M$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perlu dibedakan antara profil tanpa perbaikan (reliability) dan profil dengan perbaikan (availability).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) tetapkan kisi waktu $t \in [0, T_{\max}]$; (2) hitung $R_i(t)$ tiap blok dengan satuan seragam; (3) masukkan ke persamaan blok sistem; (4) cari waktu $t_{95}$ atau $t_{90}$ saat $R_s(t)$ memotong batas desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua blok paralel Weibull $(\beta=2,\eta=5\,000\,\text{jam})$ memberi $R_s(t) = 1-(1-e^{-(t/5000)^2})^2$. Pada $t=1\,000$ jam: $R_i=0{,}96079$ dan $R_s=0{,}99846$; pada $t=3\,000$ jam: $R_i=0{,}69768$ dan $R_s=0{,}90859$. Latihan: hitung $R_s(5\,000)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembaruan data garansi lapangan (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk perhitungan MTTF numerik subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $R_s$ pada satu titik waktu $t=1\,000$ jam saja lalu berasumsi laju gagal sistem tetap konstan sampai akhir umur desain.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi numerik MTTF sistem untuk distribusi campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah integrasi numerik mttf sistem untuk distribusi campuran dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara menghitung ekspektasi umur sistem $\text{MTTF}_s = \int_0^\infty R_s(t)\,dt$ saat bentuk analitis tertutup tidak tersedia [S5].</p>
  <h4>Poin bahasan</h4><p>Integral trapesium/Simpson: $\text{MTTF}_s \approx \sum_{k=0}^{M-1} \frac{R_s(t_k)+R_s(t_{k+1})}{2}\Delta t$ hingga $R_s(T_{\max}) < 10^{-4}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhatikan pemotongan ekor integral (truncation error): jika $R_s(T_{\max})$ masih signifikan (mis. $>0{,}01$), batas $T_{\max}$ harus diperluas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur Python/spreadsheet: (1) pilih $\Delta t$ cukup halus; (2) evaluasi $R_s(t)$; (3) periksa $R_s(T_{\max}) \le 10^{-4}$; (4) integrasikan dengan aturan trapesium; (5) uji konvergensi dengan membelah $\Delta t$ dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem 2 blok paralel Weibull $(\beta=2,\eta=5\,000\,\text{jam})$, 1 blok memiliki $\text{MTTF}_1 = 5\,000\,\Gamma(1{,}5) = 4\,431{,}1$ jam, sedangkan 2 paralel menghasilkan $\text{MTTF}_s \approx 5\,689\,\text{jam}$ (naik $28{,}4\%$, jauh lebih kecil daripada $+50\%$ milik eksponensial!). Latihan: bandingkan kenaikan MTTF untuk $\beta = 3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode analitis fungsi Gamma tak lengkap secara teoretis.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi intuisi keliru yang hanya mengandalkan rumus eksponensial Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan integrasi terlalu dini saat $R_s(T_{\max})$ masih $0{,}15$ sehingga menghasilkan MTTF terpotong terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Ketersediaan tunak (steady-state availability) dalam blok RBD</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah ketersediaan tunak (steady-state availability) dalam blok rbd dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas penggunaan diagram blok untuk sistem dapat diperbaiki (repairable) dengan mengganti $R_i(t)$ oleh ketersediaan intrinsik blok $A_i$ [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Ketersediaan blok independen: $A_i = \frac{\text{MTTF}_i}{\text{MTTF}_i + \text{MTTR}_i}$; seri $A_s = \prod A_i$; paralel $A_s = 1 - \prod (1 - A_i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaktersediaan $U_i = 1 - A_i$; waktu henti tahunan rata-rata $= 8\,760 \times (1 - A_s)$ jam/tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pastikan sumber daya perbaikan cukup (jumlah teknisi tidak membatasi perbaikan paralel secara signifikan); (2) hitung $A_i$ tiap blok; (3) terapkan rumus topologi RBD; (4) konversikan ke estimasi downtime tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel masing-masing $\text{MTTF}=2\,000$ jam, $\text{MTTR}=20$ jam memiliki $A_i = 2\,000/2\,020 = 0{,}99010$ ($U_i = 0{,}00990$). Ketersediaan paralel $A_s = 1 - 0{,}00990^2 = 0{,}99990$, setara downtime $0{,}86$ jam/tahun. Latihan: hitung $A_s$ jika ada 1 katup cek seri dengan $A_v = 0{,}999$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tim perbaikan tidak terbatas; jika hanya 1 tim perbaikan melayani banyak blok, gunakan Markov (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik dasar Buku 01 dengan topologi sistem Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai ketersediaan intrinsik $A_i$ tanpa memasukkan waktu tunggu suku cadang dan logistik ketika menganalisis ketersediaan operasional $A_o$.</p>
  </details>
  <details>
  <summary><h3>D. Batas aman dan ketergantungan waktu misi vs ketersediaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah batas aman dan ketergantungan waktu misi vs ketersediaan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan mendasar antara sistem misi tanpa perbaikan (mis. katup darurat penerbangan) dan sistem produksi kontinu dapat diperbaiki (mis. kilang) [S1].</p>
  <h4>Poin bahasan</h4><p>Keandalan $R(t_m)$ monoton menurun menuju 0 saat $t_m \to \infty$; ketersediaan $A(t)$ meluruh menuju nilai tunak positif $A_\infty > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu rata-rata antara kegagalan sistem reparable seri $\text{MTBF}_s \approx 1/\sum(1/\text{MTBF}_i)$ saat $A_i \approx 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan metrik: (1) tanyakan apakah komponen yang gagal bisa diperbaiki saat sistem masih berjalan (online repair); (2) jika tidak, pakai $R(t_m)$; (3) jika ya, pakai $A_s$ sekaligus pantau frekuensi gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel tanpa perbaikan hanya memberi $R(8\,760)$ sekitar $0{,}29$ bila $\lambda=10^{-4}$, tetapi dengan perbaikan $\text{MTTR}=24$ jam, ketersediaannya mencapai $0{,}99999$ sepanjang tahun. Latihan: klasifikasikan 4 sistem industri berikut ke metrik $R(t_m)$ atau $A_s$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan pemeliharaan preventif berbasis umur (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menutup perbedaan konseptual utama sebelum masuk ke analisis pohon kesalahan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka ketersediaan $99{,}9\%$ untuk meyakinkan klien atas misi satu kali jalan (one-shot mission) tanpa perbaikan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan ketidakselarasan satuan waktu pada blok campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah perbandingan ketidakselarasan satuan waktu pada blok campuran dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan risiko fatal pencampuran jam operasi, jam kalender, dan jumlah siklus tuntutan (demand) pada satu diagram blok [S5].</p>
  <h4>Poin bahasan</h4><p>Konversi laju gagal siklus ke basis waktu: $\lambda_{\text{eff}} = p_d \cdot f_d$, di mana $p_d$ peluang gagal per tuntutan dan $f_d$ frekuensi tuntutan per jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan faktor tugas (duty cycle) $d = T_{\text{op}} / T_{\text{kal}} \in (0,1]$ diterapkan konsisten saat menggabungkan blok kontinu dan intermiten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit dimensi satuan: buat kolom wajib <code>basis_waktu</code> pada tabel data masukan setiap blok (<code>jam_operasi</code>, <code>jam_kalender</code>, <code>per_demand</code>) sebelum menjalankan rumus perkalian atau penjumlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup isolasi diuji tiap 3 bulan ($f_d = 4/8\,760 = 4{,}566\times 10^{-4}\,\text{jam}^{-1}$) dengan peluang gagal tuntutan $p_d = 0{,}01$; laju efektif tuntutan $\lambda_{\text{eff}} = 4{,}566\times 10^{-6}\,\text{jam}^{-1}$. Latihan: selaraskan data pompa ($50\%$ duty cycle) terhadap motor penggerak kontinu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji umur dipercepat konversi stres (milik Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin verifikasi satuan yang sama untuk kuantifikasi FTA di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $R$ komponen yang diukur per 100 jam kalender langsung dengan blok yang diukur per 100 jam operasi tanpa faktor duty cycle.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Arsitektur Dasar Fault Tree Analysis (FTA) dan Top Event</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka paruh kedua buku dengan beralih dari pemodelan bottom-up (RBD) ke pemodelan deduktif top-down (Fault Tree Analysis) berdasarkan standar IEC 61025:2006 dan NUREG-0492 [S2][S4].</p>
  <details>
  <summary><h3>A. Filosofi deduktif top-down dalam Fault Tree Analysis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah filosofi deduktif top-down dalam fault tree analysis dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan arah penalaran deduktif FTA dibandingkan pendekatan induktif FMEA dan logika aliran sukses RBD [S2][S4].</p>
  <h4>Poin bahasan</h4><p>FTA berangkat dari satu peristiwa puncak tak diinginkan (<em>Top Event</em>) lalu menelusuri kombinasi sebab hingga batas resolusi (<em>Basic Events</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki pohon: <em>Top Event</em> (tingkat 0) $\to$ <em>Intermediate Events</em> (tingkat $1..k$) $\to$ <em>Basic / Undeveloped Events</em> (daun pohon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja deduktif: (1) definisikan Top Event spesifik; (2) tanya "apa penyebab langsung, perlu, dan cukup untuk memicu peristiwa ini?"; (3) hubungkan lewat gerbang logika; (4) teruskan ke bawah hingga mencapai komponen terpisah atau data kegagalan tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kegagalan pelumasan turbin, FTA dimulai dari Top Event "Tekanan oli bantalan utama < 1,5 bar saat putaran penuh", bukan dari mendaftar kerusakan baut satu per satu. Latihan: bedakan bagaimana FMEA dan FTA melihat katup pelepas tekanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan FTA sebagai alat investigasi insiden akar masalah pasca-kejadian (RCA dibahas di Buku 12).</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar konseptual yang membedakan Bab 10–16 dari Bab 3–9.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan analisis seperti curah pendapat tak terstruktur sehingga langsung melompat dari Top Event ke penyebab terlalu jauh tanpa lapisan <em>intermediate event</em>.</p>
  </details>
  <details>
  <summary><h3>B. Merumuskan Top Event yang presisi dan terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah merumuskan top event yang presisi dan terukur dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan aturan perumusan peristiwa puncak mengikuti format <em>apa–di mana–kapan</em> (<em>what–where–when</em>) dari NUREG-0492 [S4].</p>
  <h4>Poin bahasan</h4><p>Format baku: komponen/fungsi (APA) + lokasi/batas sistem (DI MANA) + kondisi/fase operasi (KAPAN).</p>
  <h4>Definisi &amp; notasi</h4><p>Top Event harus bersifat biner (terjadi / tidak terjadi) dan tunggal per pohon kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kualitas Top Event: (1) apakah dua insinyur berbeda dapat menyepakati kapan peristiwa terjadi? (2) apakah ada ambang kuantitatif? (3) apakah mode operasi tertulis jelas?</p>
  <h4>Contoh &amp; latihan</h4><p>Buruk: "Masalah sistem hidrolik". Baik: "Hilangnya tekanan keluar manifold utama $< 140$ bar selama fase gerak angkat pada unit crane G-02". Latihan: perbaiki tiga rumusan Top Event kabur menjadi format <em>what–where–when</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penetapan batas risiko toleransi hukum/regulasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi penentu tunggal akurasi percabangan gerbang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua kondisi gagal yang sangat berbeda (mis. bocor luar DAN gagal buka) dalam satu Top Event sehingga mencampur cabang yang tak relevan.</p>
  </details>
  <details>
  <summary><h3>C. Aturan dasar konstruksi: Immediately Necessary & Sufficient</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah aturan dasar konstruksi: immediately necessary & sufficient dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum <em>immediate cause</em> dari NUREG-0492 [S4]: setiap gerbang hanya boleh menghubungkan sebab langsung yang berada tepat satu tingkat di bawahnya.</p>
  <h4>Poin bahasan</h4><p>Kaidah "Think Small" dan "No Miracle Rule": jangan mengasumsikan keajaiban menyelamatkan sistem, dan jangan melompati komponen perantara.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembedaan <em>Component Fault</em> (kerusakan fisik internal) vs <em>System/Command Fault</em> (sinyal atau suplai eksternal yang salah/hilang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur langkah mikro: untuk setiap kotak peristiwa antara, tanyakan apakah peristiwa tersebut merupakan kegagalan intrinsik komponen (<em>primary</em>), kegagalan akibat kondisi di luar batas desain (<em>secondary</em>), atau kegagalan perintah (<em>command</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa gagal memompa bukan langsung "motor rusak atau listrik mati", melainkan melalui peristiwa antara: (1) "poros pompa tidak berputar" (sebab: kopling putus, motor berhenti) OR (2) "impeler tidak membangun tekanan" (sebab: kavitasi, patah sudu). Latihan: pisahkan penyebab primer, sekunder, dan command untuk katup solenoida.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis faktor kesalahan manusia kuantitatif (THERP/SPAR-H).</p>
  <h4>Keterkaitan</h4><p>Menjamin pohon kesalahan konsisten dan tidak melewatkan mode gagal tak terduga.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung dari "sistem gagal" ke "laju gagal vendor" tanpa memisahkan sebab mekanis, penggerak, dan perintah.</p>
  </details>
  <details>
  <summary><h3>D. Batas resolusi dan penghentian pengembangan cabang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah batas resolusi dan penghentian pengembangan cabang dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tingkat kedalaman paling efisien untuk menghentikan pemecahan pohon menjadi Basic Event atau Undeveloped Event [S2].</p>
  <h4>Poin bahasan</h4><p>Batas resolusi ditentukan oleh: ketersediaan data laju gagal komponen, batas tanggung jawab desain, atau keterbatasan waktu studi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Undeveloped Event</em> (belah ketupat) menandai peristiwa yang tidak dirinci lebih jauh karena dampaknya kecil atau datanya belum tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria penghentian: (1) laju gagal komponen standar tersedia (mis. OREDA/data pabrik); (2) tidak ada redundansi tersembunyi di bawah tingkat itu; (3) jika komponen adalah pemasok eksternal (kotak hitam), hentikan pada antarmuka suplai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa industri, penguraian biasanya berhenti di tingkat "kegagalan seal mekanis", tidak perlu turun sampai tingkat "goresan mikroskopis karbon-silikon karbida". Latihan: tentukan batas resolusi yang tepat untuk unit kompresor paket yang dibeli jadi dari vendor.</p>
  <h4>Batas Cakupan</h4><p>Analisis mekanisme mikroskopis keausan/korosi berada di Buku 05 (Physics of Failure).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penomoran ID unik Basic Events sebelum aljabar Boolean pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menguraikan satu baut secara berlebihan sampai 10 lapis sembari membiarkan catu daya kontrol sebagai satu titik tak terurai.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan klasik pengembangan awal: Gate-to-Gate dan No-Box</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah kesalahan klasik pengembangan awal: gate-to-gate dan no-box dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyoroti disiplin sintaksis IEC 61025:2006 [S2] agar pohon kesalahan mudah diaudit rekan sejawat maupun perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Aturan penulisan kotak antara: setiap keluaran gerbang wajib disertai kotak pernyataan kondisi (<em>Intermediate Event</em>), hindari hubungan langsung <em>gate-to-gate</em> pada diagram kerja tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon yang tidak mencantumkan label unik pada setiap peristiwa dasar berisiko menyembunyikan peristiwa berulang (<em>repeated events</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit visual: periksa seluruh diagram dari atas ke bawah; pastikan (1) setiap gerbang punya kotak deskripsi masukan; (2) tidak ada kotak tanpa sumber jelas; (3) tidak ada lingkaran yang sebenarnya masih gabungan dua kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menghubungkan gerbang OR langsung di atas gerbang AND tanpa penjelasan, sisipkan kotak "Kedua jalur pendingin kehilangan aliran". Latihan: periksa diagram sketsa 3 gerbang dan koreksi pelanggaran <em>gate-to-gate</em>.</p>
  <h4>Batas Cakupan</h4><p>Beberapa perangkat lunak modern mengizinkan <em>gate-to-gate</em> tersembunyi saat komputasi, namun tidak dianjurkan untuk dokumentasi tinjauan teknis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterbacaan standar sebelum mempelajari seluruh simbol gerbang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan nama benda saja ("pompa", "katup") di dalam kotak peristiwa alih-alih pernyataan keadaan gagalnya ("pompa gagal berputar").</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Simbol Gerbang Logika, Peristiwa Dasar, dan Transfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kamus simbol resmi FTA menurut IEC 61025:2006 dan NUREG-0492—mulai dari gerbang statis AND/OR, gerbang khusus (voting, INHIBIT, priority-AND), hingga simbol peristiwa dan konektor transfer [S2][S4].</p>
  <details>
  <summary><h3>A. Gerbang AND dan gerbang OR sebagai fondasi pohon kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah gerbang and dan gerbang or sebagai fondasi pohon kesalahan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi fisis dan ekspresi aljabar dua gerbang paling umum dalam konstruksi pohon kesalahan statis [S2].</p>
  <h4>Poin bahasan</h4><p>Gerbang OR ($T = A + B$): terjadi jika <em>minimal satu</em> masukan terjadi. Gerbang AND ($T = A \cdot B$): terjadi jika <em>seluruh</em> masukan terjadi bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara probabilitas untuk masukan independen: $P(A \cdot B) = q_A q_B$; $P(A + B) = q_A + q_B - q_A q_B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pilihan gerbang: tanyakan "apakah satu penyebab saja cukup memicu peristiwa di atas?". Jika ya, gunakan OR; jika harus serentak, gunakan AND.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel gagal memompa menuju header hanya jika Pompa A gagal AND Pompa B gagal ($q_A = q_B = 0{,}05 \implies Q = 0{,}0025$). Pipa pecah ATAU katup macet tertutup menuju kehilangan aliran merupakan gerbang OR ($0{,}02 + 0{,}03 - 0{,}0006 = 0{,}0494$). Latihan: tentukan gerbang untuk sistem rem ganda hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gerbang dinamis <em>functional dependency</em> (FDEP) tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar untuk penyederhanaan Boolean Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai gerbang AND ketika maksud sebenarnya adalah "dua kejadian sama-sama tidak boleh terjadi" (ambigu redaksi positif/negatif).</p>
  </details>
  <details>
  <summary><h3>B. Gerbang voting (k-out-of-n:F) dan gerbang eksklusif (XOR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah gerbang voting (k-out-of-n:f) dan gerbang eksklusif (xor) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan gerbang ringkas untuk menyederhanakan pohon kesalahan pada sistem majemuk dan kondisi saling meniadakan [S2].</p>
  <h4>Poin bahasan</h4><p>Gerbang Voting <code>m/n</code>: keluaran terjadi jika sedikitnya $m$ dari $n$ masukan terjadi; gerbang XOR ($T = A\oplus B$): terjadi jika <em>tepat satu</em> dari dua masukan terjadi, tidak keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah ekspansi: gerbang <code>2/3</code> sama dengan $(A\cdot B) + (A\cdot C) + (B\cdot C)$; $P(A\oplus B) = q_A(1-q_B) + q_B(1-q_A)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapan memakai voting: gunakan bila terdapat 3 atau lebih komponen paralel parsial agar gambar pohon tetap ringkas, namun tetap ekspansikan ke AND/OR saat menurunkan minimal cut sets secara manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem pendingin 4 kipas mensyaratkan minimal 3 kipas hidup; maka kondisi gagal menggunakan gerbang <code>2/4:F</code> yang menghasilkan $\binom{4}{2} = 6$ pasangan AND. Untuk $q=0{,}1$, peluang gagal eksak $0{,}05230$. Latihan: hitung peluang XOR bila $q_A=0{,}04$ dan $q_B=0{,}06$.</p>
  <h4>Batas Cakupan</h4><p>Gerbang XOR jarang muncul pada sistem koheren murni karena sifat non-monotonisnya.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung representasi <code>k-out-of-n</code> RBD di Bab 6E ke diagram FTA.</p>
  <h4>Kesalahan umum</h4><p>Menulis gerbang <code>2/3</code> tanpa menjelaskan apakah angka 2 merujuk pada jumlah unit yang <em>gagal</em> atau jumlah unit yang <em>berhasil</em>.</p>
  </details>
  <details>
  <summary><h3>C. Gerbang INHIBIT dan Priority-AND (PAND)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah gerbang inhibit dan priority-and (pand) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gerbang kondisional yang memodelkan syarat pemicu tambahan dan urutan kejadian waktu dalam pohon kesalahan [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Gerbang INHIBIT: keluaran terjadi bila masukan terjadi <em>dan</em> syarat kondisional (<em>conditioning event</em>, simbol oval) bernilai benar. Gerbang PAND: keluaran terjadi bila seluruh masukan terjadi <em>dalam urutan tertentu</em> ($A$ mendahului $B$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk laju gagal konstan independen, $P(A\text{ sebelum }B\text{ dalam }[0,t]) = \int_0^t \lambda_A e^{-\lambda_A u}(1-e^{-\lambda_B(t-u)})\,du$; untuk $q_A, q_B$ kecil sering dihampiri setengah dari AND biasa bila laju setara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) pastikan apakah urutan kegagalan benar-benar menentukan terjadinya Top Event (mis. alarm rusak sebelum kebocoran); (2) bila tidak bergantung urutan, cukup gunakan AND biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran gas memicu ledakan dimodelkan dengan INHIBIT: masukan "kebocoran gas terjadi" AND conditioning event "sumber penyulut hadir" ($P=0{,}05$). Bila $q_{\text{bocor}}=0{,}02$, peluang ledakan $0{,}001$. Latihan: identifikasi contoh urutan PAND pada kegagalan katup pelepas diikuti kenaikan tekanan.</p>
  <h4>Batas Cakupan</h4><p>Analisis pohon kesalahan dinamis penuh (DFT) dengan Markov/Monte Carlo berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke analisis urutan skenario ETA di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gerbang AND biasa untuk menggantikan PAND pada sistem dengan laju gagal sangat berbeda sehingga menghasilkan bias faktor 2 atau lebih.</p>
  </details>
  <details>
  <summary><h3>D. Simbol peristiwa dasar, tak berkembang, dan rumah (house event)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah simbol peristiwa dasar, tak berkembang, dan rumah (house event) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lima simbol daun utama dalam IEC 61025:2006 agar status informasi setiap cabang terbaca jelas oleh peninjau [S2].</p>
  <h4>Poin bahasan</h4><p>Lingkaran (<em>Basic Event</em>): kegagalan komponen elementer berdata; Belah ketupat (<em>Undeveloped Event</em>): belum dirinci lebih jauh; Rumah (<em>House Event</em>): kondisi normal yang sengaja diset TRUE (<code>1</code>) atau FALSE (<code>0</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran ganda atau berlapis dipakai pada beberapa notasi lama untuk menandai <em>basic event</em> khusus yang dikembangkan di sub-analisis berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelabelan: gunakan skema kode ringkas <code>BE-xxx</code> (Basic), <code>UE-xxx</code> (Undeveloped), dan <code>HE-xxx</code> (House) agar tabel data dan hasil perangkat lunak konsisten 1-ke-1 dengan gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode perawatan satu jalur pompa, <em>House Event</em> "Pompa A sedang diisolasi" diset <code>TRUE</code> (<code>1</code>) sehingga pohon otomatis mereduksi menjadi ketergantungan penuh pada Pompa B saja. Latihan: tentukan simbol yang tepat untuk "sambaran petir langsung" dan "seal mekanis pompa bocor".</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbedaan tata letak ikon dari vendor perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan analisis sensitivitas mode operasi tanpa menggambar ulang seluruh pohon kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simbol lingkaran (<em>Basic Event</em>) untuk kejadian eksternal yang belum punya data maupun rincian mekanisme.</p>
  </details>
  <details>
  <summary><h3>E. Simbol transfer (transfer-in dan transfer-out) untuk pohon besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah simbol transfer (transfer-in dan transfer-out) untuk pohon besar dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajari cara memecah pohon kesalahan industri berukuran besar ke beberapa halaman cetak yang rapi menggunakan segitiga transfer [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Segitiga dengan ujung atas menunjuk ke halaman tujuan (<em>transfer-out</em>) dan segitiga dengan garis masuk ke gerbang (<em>transfer-in</em>) memakai ID identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah kehati-hatian: jika satu sub-pohon dipakai ulang (transfer ke 2 lokasi berbeda), periksa apakah peristiwa dasarnya menjadi <em>repeated events</em>!</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah manajemen halaman: (1) bagi pohon di tingkat <em>Intermediate Event</em> utama (subsistem pompa, daya, kontrol); (2) beri ID transfer unik <code>T-01</code>, <code>T-02</code>; (3) cantumkan nomor halaman asal dan tujuan di samping segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Sub-pohon "Catu Daya 24 VDC Hilang" (<code>T-03</code>) dipakai baik pada cabang katup solenoida maupun pemancar tekanan. Penomoran ulang wajib dicegah agar reduksi Boolean mengenali <code>T-03</code> sebagai penyebab tunggal bersama! Latihan: rancang peta halaman untuk FTA sistem bahan bakar 4 subsistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan fitur modulasi pohon pada perangkat lunak CAFTA/SAPHIRE/Isograph.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian struktur sebelum manipulasi aljabar Boolean pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyalin sub-pohon melalui segitiga transfer dengan ID Basic Event baru sehingga menyembunyikan kerentanan titik gagal tunggal bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aljabar Boolean dan Penyederhanaan Pohon Kesalahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan hukum-hukum aljabar Boolean yang dipakai untuk mengonversi pohon kesalahan bercabang rumit menjadi bentuk normal disjungtif minimal (Sum-of-Products) [S2][S4][S5].</p>
  <details>
  <summary><h3>A. Hukum dasar komutatif, asosiatif, distributif, dan idempoten</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah hukum dasar komutatif, asosiatif, distributif, dan idempoten dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meringkas aksioma Boolean yang mengendalikan penyederhanaan gerbang logika pada pohon kesalahan [S4].</p>
  <h4>Poin bahasan</h4><p>Idempoten: $A + A = A$ dan $A \cdot A = A$; distributif: $A(B+C) = AB + AC$ dan $A + BC = (A+B)(A+C)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol <code>+</code> menyatakan OR (gabungan himpunan) dan <code>·</code> (atau tanpa tanda) menyatakan AND (irisan himpunan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat distributif untuk mendorong gerbang OR ke atas dan gerbang AND ke bawah sehingga ekspresi akhir menjadi penjumlahan suku-suku perkalian (Sum of Products).</p>
  <h4>Contoh &amp; latihan</h4><p>Ekspresi $T = (A + B)(A + C) = A^2 + AC + AB + BC = A + AC + AB + BC$. Setelah reduksi absorpsi menjadi $T = A + BC$. Latihan: sederhanakan $T = (X+Y)(Y+Z)$ menjadi bentuk jumlah perkalian.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk gerbang statis biner koheren (tanpa ketergantungan urutan PAND).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi utama algoritma MOCUS pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembatalan aljabar biasa (mis. menganggap $A + A = 2A$) yang tidak bermakna di dalam logika Boolean.</p>
  </details>
  <details>
  <summary><h3>B. Hukum absorpsi untuk mengeliminasi redundansi logika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah hukum absorpsi untuk mengeliminasi redundansi logika dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana hukum absorpsi membuang seluruh superset kegagalan yang tidak minimal sehingga hanya kombinasi kritis terkecil yang tersisa [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Hukum absorpsi: $A + AB = A$ dan $A(A + B) = A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Makna fisis: bila kegagalan tunggal $A$ sudah cukup menjatuhkan sistem, maka kombinasi "A gagal dan B gagal" tidak menambah ancaman baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah reduksi: (1) urutkan suku perkalian dari orde terkecil (1 komponen) ke terbesar; (2) periksa setiap suku berorde tinggi: jika ia memuat seluruh komponen dari suku berorde lebih rendah, coret suku tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar mentah: $A + AB + BC + ABC + ACD$. Suku $AB, ABC, ACD$ seluruhnya memuat $A$ sehingga gugur oleh absorpsi, menyisakan $T = A + BC$. Latihan: reduksi daftar $A + B + BC + BD + AC + CD$.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh menghapus suku sebelum seluruh peristiwa berulang diberi label ID yang sama.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan Minimal Cut Sets murni pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan absorpsi hanya pada suku bersebelahan lalu membiarkan superset jauh di baris bawah tetap terhitung dua kali.</p>
  </details>
  <details>
  <summary><h3>C. Hukum De Morgan dan transformasi dual pohon kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah hukum de morgan dan transformasi dual pohon kesalahan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengubahan ekspresi pohon gagal menjadi pohon sukses (Success Tree) dan sebaliknya menggunakan hukum De Morgan [S4][S5].</p>
  <h4>Poin bahasan</h4><p>Hukum De Morgan: $\overline{A + B} = \bar{A} \cdot \bar{B}$ dan $\overline{A \cdot B} = \bar{A} + \bar{B}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Komplemen dari <em>Top Event</em> adalah keadaan sukses sistem; gerbang OR berubah menjadi AND dan setiap Basic Event dikomplemenkan menjadi sukses komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transformasi: (1) negasikan Top Event; (2) tukar setiap gerbang OR $\leftrightarrow$ AND dari atas ke bawah; (3) ubah setiap kalimat "gagal" menjadi "berfungsi"; (4) verifikasi hasilnya cocok dengan RBD sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Pohon gagal $T = A + BC$ memiliki komplemen sukses $\bar{T} = \bar{A}(\bar{B}+\bar{C})$. Dalam RBD, komponen A dipasang seri dengan paralel (B, C). Latihan: ubah RBD jembatan menjadi Fault Tree memakai dualitas De Morgan.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan pohon sukses koheren bila pohon asal bebas dari gerbang negasi NOT.</p>
  <h4>Keterkaitan</h4><p>Menyatukan verifikasi silang antara model RBD (Bab 3–8) dan model FTA (Bab 10–14).</p>
  <h4>Kesalahan umum</h4><p>Mengganti gerbang OR menjadi AND tetapi lupa menegasi peristiwa masukan di bawahnya.</p>
  </details>
  <details>
  <summary><h3>D. Menangani peristiwa berulang (repeated basic events)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah menangani peristiwa berulang (repeated basic events) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kemunculan satu <em>basic event</em> di beberapa cabang berbeda wajib diselesaikan lewat aljabar Boolean sebelum perhitungan peluang [S2].</p>
  <h4>Poin bahasan</h4><p>Ekspansi simbolis dilakukan penuh pada nama variabel (mis. <code>BE1</code>) sebelum nilai numerik <code>q1</code> disubstitusikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin banyak <em>repeated events</em> dalam pohon (mis. satu suplai listrik melayani banyak subsistem), semakin besar galat bila diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tandai warna khusus pada semua <em>basic event</em> yang muncul $>1$ kali; (2) turunkan ekspresi Boolean Top Event lengkap; (3) terapkan idempoten $X\cdot X = X$ dan absorpsi; (4) baru lakukan kuantifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua cabang paralel memakai komponen bersama $X$: $T = (X + A)(X + B) = X + AB$. Jika $q_X = 0{,}05, q_A = q_B = 0{,}10$: nilai benar $\approx 0{,}05 + 0{,}01 - 0{,}0005 = 0{,}0595$. Perhitungan naif mengabaikan pengulangan keliru memberi $(0{,}145)^2 = 0{,}021025$ (hampir 3x terlalu optimistis!). Latihan: hitung galat relatif pada kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk pohon sangat besar dengan puluhan <em>repeated events</em>, gunakan pendekatan BDD perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti keunggulan metode MCS di Bab 13 dan kuantifikasi eksak di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang setiap gerbang secara <em>bottom-up</em> pada diagram langsung tanpa menyadari ada <em>repeated event</em> di dua cabang bersebelahan.</p>
  </details>
  <details>
  <summary><h3>E. Reduksi bertahap pada contoh pohon 3 tingkat dengan komponen bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah reduksi bertahap pada contoh pohon 3 tingkat dengan komponen bersama dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penyelesaian ekspresi pohon kesalahan multi-gerbang secara runtut dan bebas kesalahan dari atas ke bawah [S4].</p>
  <h4>Poin bahasan</h4><p>Substitusi aljabar bertingkat: nyatakan $T$ dalam gerbang antara $G_1, G_2$, lalu ekspansi berurutan hingga seluruh suku hanya memuat Basic Events.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris langkah reduksi wajib diberi keterangan hukum yang dipakai (distributif, idempoten, atau absorpsi) agar mudah diaudit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan secara matriks/baris: simpan daftar produk saat ini sebagai himpunan string ID, ekspansi satu gerbang OR menjadi beberapa baris baru, dan gerbang AND dengan menggabungkan kolom pada baris yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $T = G_1 \cdot G_2$, dengan $G_1 = A + G_3$, $G_2 = B + C$, $G_3 = A\cdot D + B$. Ekspansi: $G_1 = A + AD + B = A + B$. Maka $T = (A + B)(B + C) = B + AC$. Latihan: ulangi jika $G_3 = C\cdot D$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma optimasi pohon keputusan biner.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke algoritma matriks MOCUS pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengekspansi seluruh suku sekaligus secara mental hingga terlewat satu kombinasi silang.</p>
  </details>
  <details>
  <summary><h3>F. Uji ekuivalensi aljabar dengan verifikasi tabel kebenaran Python</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah uji ekuivalensi aljabar dengan verifikasi tabel kebenaran python dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara memanfaatkan skrip sederhana untuk memverifikasi bahwa ekspresi sebelum dan sesudah reduksi Boolean benar-benar identik [S5].</p>
  <h4>Poin bahasan</h4><p>Dua ekspresi $F(\mathbf{x})$ dan $G(\mathbf{x})$ ekuivalen jika dan hanya jika $F(\mathbf{x}) = G(\mathbf{x})$ untuk seluruh $2^n$ vektor biner $\mathbf{x}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \le 12$, pengujian $2^n$ (hingga 4.096 baris) selesai dalam hitungan milidetik di komputer mana pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) tulis fungsi Python evaluasi pohon asli; (2) tulis fungsi Python evaluasi daftar MCS tereduksi; (3) ulangi pada semua kombinasi biner; (4) pastikan jumlah ketidakcocokan = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh $T = (A+B)(B+C)$ vs $B + AC$, iterasi $2^3 = 8$ kombinasi <code>(A,B,C)</code> memastikan kedua fungsi memberi output identik <code>1</code> pada 5 baris dan <code>0</code> pada 3 baris. Latihan: uji dengan skrip Python untuk pohon 5 variabel.</p>
  <h4>Batas Cakupan</h4><p>Untuk $n > 20$, gunakan pengujian acak Monte Carlo atau BDD karena $2^n$ terlalu besar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur kendali mutu model pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pemeriksaan mata saja untuk pohon lebih dari 5 variabel yang rawan menyembunyikan salah satu suku perkalian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Minimal Cut Sets (MCS) dan Minimal Path Sets (MPS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah konsep kunci hasil analisis kualitatif FTA: Minimal Cut Sets (MCS) dan Minimal Path Sets (MPS), termasuk algoritma sistematis MOCUS untuk menurunkannya [S2][S4][S5].</p>
  <details>
  <summary><h3>A. Definisi fisis dan pentingnya orde Minimal Cut Set</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah definisi fisis dan pentingnya orde minimal cut set dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana setiap Minimal Cut Set merepresentasikan satu mode kegagalan sistem dan orde MCS mencerminkan tingkat ketahanan redundansi [S2].</p>
  <h4>Poin bahasan</h4><p>MCS berorde 1 = <em>single point of failure</em> (SPOF); orde 2 = kegagalan ganda; orde $k$ = memerlukan $k$ komponen gagal bersamaan untuk memicu Top Event.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis setiap MCS sebagai himpunan <code>{e1, e2, ..., ek}</code>; semakin kecil ordenya, semakin kritis terhadap keamanan dan keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis kualitatif awal: (1) kelompokkan MCS berdasarkan orde; (2) periksa seluruh orde 1 terlebih dahulu; (3) tinjau apakah setiap orde 2 rentan terhadap penyebab bersama (CCF) di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit pompa pendingin, MCS <code>{V-101}</code> (orde 1, katup header tunggal macet tertutup) jauh lebih berbahaya daripada <code>{P-101, P-102}</code> (orde 2, kedua pompa rusak bersamaan). Latihan: klasifikasikan tingkat bahaya daftar 6 MCS dari sistem hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan perbedaan laju gagal komponen (pembobotan kuantitatif dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama evaluasi kuantitatif Bab 14 dan analisis CCF Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MCS orde 1 dan orde 3 setara secara kualitatif hanya karena keduanya tertulis dalam satu tabel yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma MOCUS (Method for Obtaining Cut Sets) langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah algoritma mocus (method for obtaining cut sets) langkah demi langkah dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan metode matriks top-down baku dari literatur rekayasa keandalan untuk mengekstrak seluruh MCS dari pohon kesalahan apa pun [S4][S5].</p>
  <h4>Poin bahasan</h4><p>Aturan ekspansi matriks: gerbang <strong>OR</strong> menambah <strong>baris</strong> baru (menduplikasi baris saat ini per masukan); gerbang <strong>AND</strong> menambah <strong>kolom</strong> baru pada baris yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Hentikan ekspansi ketika seluruh sel matriks hanya berisi ID <em>Basic Event</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah MOCUS: (1) mulai dari satu sel berisi gerbang puncak; (2) ganti setiap gerbang menggunakan aturan OR (vertikal) dan AND (horizontal); (3) hapus duplikat variabel dalam satu baris (idempoten); (4) hapus baris yang merupakan superset dari baris lain (absorpsi).</p>
  <h4>Contoh &amp; latihan</h4><p>Top Event $T = G_1 \cdot G_2$ dengan $G_1 = A + B$ dan $G_2 = B + C$: baris awal <code>[G1, G2]</code>; ekspansi $G_1$ memberi <code>[A, G2]</code> dan <code>[B, G2]</code>; ekspansi $G_2$ memberi <code>[A, B]</code>, <code>[A, C]</code>, <code>[B, B]</code>, <code>[B, C]</code>; idempoten mengubah <code>[B, B] -> [B]</code>; absorpsi menghapus <code>[A, B]</code> dan <code>[B, C]</code>, menyisakan <code>{B}</code> dan <code>{A, C}</code>. Latihan: jalankan MOCUS pada pohon 3 lapis dengan 6 Basic Event.</p>
  <h4>Batas Cakupan</h4><p>MOCUS tidak mendukung gerbang NOT atau XOR tanpa praproses khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Boolean Bab 12 menjadi prosedur operasional siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus duplikat variabel di dalam baris sebelum menjalankan tahap absorpsi, sehingga <code>{B, B}</code> lolos sebagai orde 2 semu.</p>
  </details>
  <details>
  <summary><h3>C. Pemangkasan (truncation) orde tinggi untuk sistem besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pemangkasan (truncation) orde tinggi untuk sistem besar dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan praktik <em>cut-off</em> berdasarkan orde maupun batas peluang minimum agar analisis pohon kesalahan skala pabrik tetap terkelola [S2].</p>
  <h4>Poin bahasan</h4><p>Truncation berbasis orde (mis. buang MCS dengan $k > 4$) dan truncation berbasis peluang (mis. buang MCS dengan $P(K_j) < 10^{-8}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan kehati-hatian: truncation dapat menimbulkan bias optimistis jika ribuan MCS berorde rendah-menengah terakumulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji truncation: (1) jalankan analisis pada batas awal (mis. $10^{-7}$); (2) turunkan batas 10 kali ($10^{-8}$); (3) bila kenaikan $Q_s$ total kurang dari $1\%$, hasil dianggap konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sistem memiliki 2 MCS orde 2 bernilai masing-masing $10^{-4}$ dan 500 MCS orde 4 bernilai masing-masing $10^{-9}$, membuang seluruh orde 4 hanya mengurangi $Q_s$ sebesar $5\times 10^{-7}$ ($0{,}25\%$ relatif). Latihan: uji dampak truncation jika batas dinaikkan ke $10^{-5}$.</p>
  <h4>Batas Cakupan</h4><p>Jangan menerapkan truncation orde bila ada kegagalan penyebab bersama (CCF) yang dapat menurunkan orde efektif.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan efisiensi komputasi kuantifikasi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memotong MCS berorde 3 pada sistem dengan peluang gagal komponen tinggi ($q_i = 0{,}2$) sehingga melewatkan kontribusi dominan.</p>
  </details>
  <details>
  <summary><h3>D. Minimal Path Sets (MPS) sebagai ukuran keberhasilan minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah minimal path sets (mps) sebagai ukuran keberhasilan minimum dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara memperoleh MPS langsung dari pohon sukses dual untuk merancang strategi pemulihan cepat dan proteksi jalur kritis [S5].</p>
  <h4>Poin bahasan</h4><p>MPS adalah himpunan minimal komponen yang bila tetap dijaga berfungsi menjamin <em>Top Event</em> tidak mungkin terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu sistem selalu memiliki sekurang-kurangnya satu irisan tak kosong antara setiap MCS dan setiap MPS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: terapkan MOCUS pada pohon sukses hasil transformasi De Morgan (Bab 12C) untuk memperoleh daftar MPS.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh $T = B + AC$, pohon sukses adalah $\bar{T} = \bar{B}(\bar{A} + \bar{C}) = \bar{B}\bar{A} + \bar{B}\bar{C}$. Jadi MPS adalah <code>{B, A}</code> dan <code>{B, C}</code> — artinya melindungi komponen B plus salah satu dari A atau C menjamin sistem selamat. Latihan: cari semua MPS untuk jaringan jembatan 5 komponen.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan daftar MCS untuk mencari titik tunggal gagal.</p>
  <h4>Keterkaitan</h4><p>Memberikan panduan konkret untuk penempatan inspeksi dan suku cadang kritis.</p>
  <h4>Kesalahan umum</h4><p>Mengira daftar MPS selalu berjumlah sama dengan daftar MCS pada setiap sistem.</p>
  </details>
  <details>
  <summary><h3>E. Penilaian kerentanan kualitatif dari matriks MCS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah penilaian kerentanan kualitatif dari matriks mcs dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajari cara membaca pola struktural dari daftar MCS untuk menemukan kelemahan sistem tanpa menunggu angka laju gagal selesai dikumpulkan [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Indikator kualitatif: (1) keberadaan orde 1; (2) komponen yang paling sering muncul di banyak MCS; (3) kelompok komponen dalam satu lokasi fisik/sumber daya yang membentuk satu MCS.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua atau lebih komponen berbeda dalam satu MCS yang berbagi ruang/daya yang sama tergolong kandidat kerentanan <em>Common Cause</em> tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel ringkas MCS berisi kolom: ID, Anggota Komponen, Orde, Jenis (Aktif/Pasif/Manusia), dan Potensi Lokasi Bersama; presentasikan ke tim desain sebelum kuantifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem pendingin, munculnya <code>{P-101, P-102}</code> (dua pompa identik di ruangan yang sama) langsung menandai perlunya segregasi fisik atau dinding pemisah api. Latihan: audit 5 MCS sampel untuk mengidentifikasi kerentanan lokasi bersama.</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitatif tetap harus dilengkapi pembobotan kuantitatif (Bab 14) sebelum menutup keputusan desain.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan prioritas pemodelan CCF pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menunda perbaikan SPOF yang sudah jelas terlihat secara kualitatif hanya karena data laju gagal presisi belum lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kuantifikasi Top Event: Metode Eksak, Inklusi-Eksklusi, dan Aproksimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan membandingkan tiga metode perhitungan peluang Top Event dari Minimal Cut Sets: inklusi-eksklusi eksak, batas atas <em>rare event</em>, dan pendekatan <em>min-cut upper bound</em> (MCUB) [S2][S4][S5].</p>
  <details>
  <summary><h3>A. Peluang masing-masing Minimal Cut Set dengan data tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah peluang masing-masing minimal cut set dengan data tepat dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara menghitung peluang terjadinya tiap MCS secara terpisah dari data keandalan maupun ketidaktersediaan komponen penyusunnya [S2].</p>
  <h4>Poin bahasan</h4><p>Untuk komponen independen di dalam MCS $K_j$: $Q(K_j) = \prod_{i \in K_j} q_i$, di mana $q_i = 1 - e^{-\lambda_i t_m}$ (misi) atau $q_i = \lambda_i \text{MTTR}_i / (1 + \lambda_i \text{MTTR}_i)$ (tunak).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\lambda_i t_m < 0{,}1$, hampiran linear $1 - e^{-\lambda_i t_m} \approx \lambda_i t_m$ memiliki galat relatif di bawah $5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan seluruh $q_i$ dievaluasi pada waktu misi $t_m$ atau kondisi tunak yang sama; (2) kalikan $q_i$ untuk tiap anggota MCS; (3) urutkan MCS dari nilai $Q(K_j)$ terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $q_A = 0{,}02$, $q_B = 0{,}03$, $q_C = 0{,}04$: untuk MCS <code>{A}</code>, $Q = 0{,}02$; untuk MCS <code>{B, C}</code>, $Q = 0{,}0012$. Latihan: hitung $Q(K_j)$ untuk misi $t_m = 1\,000$ jam dengan $\lambda_B = 2\times 10^{-5}$ dan $\lambda_C = 5\times 10^{-5}\,\text{jam}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kopling CCF di dalam satu MCS (lihat Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi rumus agregasi Top Event pada subbab B hingga D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai laju gagal $\lambda$ langsung sebagai pengganti peluang tak berdimensi $q$ tanpa mengalikannya dengan waktu misi $t_m$.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Inklusi-Eksklusi eksak dan perhitungan suku silang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah rumus inklusi-eksklusi eksak dan perhitungan suku silang dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspansi eksak peluang gabungan seluruh MCS sekaligus memperlihatkan pentingnya pengurangan suku irisan ganda dan penambahan irisan tripel [S5].</p>
  <h4>Poin bahasan</h4><p>$Q_s = \sum_j P(K_j) - \sum_{j<l} P(K_j \cap K_l) + \sum_{j<l<m} P(K_j \cap K_l \cap K_m) - \dots$</p>
  <h4>Definisi &amp; notasi</h4><p>Perhatian kritis: $P(K_j \cap K_l)$ BUKAN $P(K_j)\cdot P(K_l)$ jika kedua cut set berbagi komponen yang sama! Terapkan idempoten $A \cap A = A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksak: (1) hitung seluruh jumlah orde 1 ($S_1$); (2) bentuk semua pasangan irisan unik, hapus variabel ganda, hitung $S_2$; (3) lanjutkan ke $S_3$ bila diperlukan; (4) gabungkan tanda bergantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal MCS adalah $K_1 = \{A, B\}$ dan $K_2 = \{A, C\}$ dengan $q_A=0{,}1, q_B=0{,}2, q_C=0{,}3$. $P(K_1)=0{,}02, P(K_2)=0{,}03$. Irisannya $K_1 \cap K_2 = \{A, B, C\}$ sehingga $P = 0{,}006$ (bukan $0{,}0006$!). Jadi $Q_s = 0{,}02 + 0{,}03 - 0{,}006 = 0{,}044$. Latihan: ulangi jika $q_A=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Untuk jumlah MCS $> 15$, ekspansi inklusi-eksklusi penuh meledak ($2^c - 1$ suku) sehingga gunakan MCUB atau BDD.</p>
  <h4>Keterkaitan</h4><p>Memberikan nilai acuan sejati untuk mengukur akurasi aproksimasi di subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung suku irisan sebagai perkalian polos $P(K_1)P(K_2)$ ketika ada komponen bersama di antara kedua cut set.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Rare Event (Boole) dan batas validitasnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah aproksimasi rare event (boole) dan batas validitasnya dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan penjumlahan sederhana peluang MCS sudah memadai serta kapan ia menghasilkan angka tak masuk akal [S4].</p>
  <h4>Poin bahasan</h4><p>Aproksimasi <em>Rare Event</em>: $Q_{\text{RE}} = \sum_{j=1}^{c} P(K_j) \ge Q_s$ (selalu menjadi batas atas konservatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi memadai (galat $< 5\%$) umumnya saat setiap $q_i < 0{,}01$ dan jumlah total $Q_{\text{RE}} < 0{,}05$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan <em>Rare Event</em>: (1) hitung $Q_{\text{RE}}$; (2) bila $Q_{\text{RE}} > 0{,}1$, wajib beralih ke MCUB atau perhitungan eksak; (3) bila melampaui $1{,}0$, angka pasti tidak sah secara probabilistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 5 MCS saling lepas masing-masing $q = 0{,}002$, $Q_{\text{RE}} = 0{,}01000$ sedangkan eksak $1 - 0{,}998^5 = 0{,}00996$ (galat $+0{,}4\%$). Namun bila masing-masing $q = 0{,}15$, $Q_{\text{RE}} = 0{,}75$ vs eksak $0{,}55629$ (galat $+34{,}8\%$!). Latihan: cari nilai $q$ maksimum pada 4 MCS lepas agar galat $< 5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh dipakai sebagai batas laporan akhir untuk sistem berpeluang gagal tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara luas pada skrining awal analisis keselamatan nuklir/proses.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil penjumlahan <em>Rare Event</em> seperti $Q_s = 1{,}24$ tanpa menyadari batas aksioma probabilitas maksimum adalah 1.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Min-Cut Upper Bound (MCUB / Esary-Proschan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pendekatan min-cut upper bound (mcub / esary-proschan) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan rumus perkalian komplemen yang selalu berada dalam rentang $[0,1]$ dan secara konsisten lebih akurat daripada <em>Rare Event</em> [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Rumus MCUB: $Q_{\text{MCUB}} = 1 - \prod_{j=1}^{c} \left(1 - P(K_j)\right)$; memenuhi hubungan $Q_s \le Q_{\text{MCUB}} \le Q_{\text{RE}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem koheren dengan komponen independen, MCUB dijamin selalu lebih rapat (lebih dekat ke nilai eksak) dibanding <em>Rare Event</em> dan tidak pernah melebihi $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung $P(K_j)$ tiap MCS; (2) hitung $1 - P(K_j)$; (3) kalikan seluruh faktor tersebut; (4) kurangkan dari $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus $K_1=\{A,B\}$ ($0{,}02$) dan $K_2=\{A,C\}$ ($0{,}03$): eksak $= 0{,}04400$, $Q_{\text{MCUB}} = 1 - (0{,}98)(0{,}97) = 0{,}04940$, dan $Q_{\text{RE}} = 0{,}05000$. Untuk 5 MCS lepas $q=0{,}15$, MCUB langsung tepat pada $0{,}55629$! Latihan: bandingkan eksak, MCUB, dan RE untuk 3 MCS dengan satu komponen bersama bernilai $0{,}1$.</p>
  <h4>Batas Cakupan</h4><p>MCUB bisa sedikit konservatif ketika satu komponen berpeluang gagal besar muncul di banyak cut set sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar baku sebagian besar perangkat lunak FTA modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai MCUB selalu persis eksak bahkan ketika banyak cut set berbagi satu komponen berpeluang gagal besar.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan frekuensi gagal (λ_top) vs peluang gagal (Q_top)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah perbedaan frekuensi gagal (λ_top) vs peluang gagal (q_top) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan fatal mencampur satuan peluang tak berdimensi $Q_s(t)$ dengan frekuensi kejadian per tahun $w_s$ pada sistem dapat diperbaiki [S5].</p>
  <h4>Poin bahasan</h4><p>Untuk sistem dapat diperbaiki berstatus tunak, frekuensi gagal sistem (rate of occurrence of failures) didekati dengan $w_s \approx \sum_j \sum_{i \in K_j} \lambda_i \prod_{m \in K_j, m\ne i} q_m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan $Q_s$ adalah tak berdimensi (0 hingga 1), sedangkan satuan $w_s$ adalah kejadian per jam atau kejadian per tahun ($\text{th}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi frekuensi: (1) tentukan apakah keputusan manajemen membutuhkan peluang berada dalam keadaan gagal ($Q_s$) atau jumlah gangguan per tahun ($w_s$); (2) gunakan rumus turunan Vesely untuk $w_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel masing-masing $\lambda = 10^{-4}\,\text{jam}^{-1}$ dan $\text{MTTR} = 20$ jam ($q \approx 0{,}00200$). Ketidaktersediaan $Q_s \approx 4{,}0\times 10^{-6}$, sedangkan frekuensi gangguan sistem $w_s \approx 2\times 10^{-4}\times 0{,}002 = 4{,}0\times 10^{-7}\,\text{jam}^{-1}$ ($pprox 0{,}0035$ gangguan/tahun). Latihan: hitung kenaikan $w_s$ bila MTTR naik menjadi 100 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembaruan waktu perbaikan berdistribusi lognormal secara simulasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung krusial menuju perhitungan risiko skenario ETA di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dua nilai laju gagal $\lambda_1 \cdot \lambda_2$ untuk sistem paralel (satuannya menjadi $\text{jam}^{-2}$, salah secara dimensi!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Ketergantungan Kegagalan dan Faktor Penyebab Bersama (CCF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani keterbatasan terbesar model independensi naif—yaitu kegagalan penyebab bersama (Common Cause Failure / CCF)—dengan model parameter Beta dan langkah mitigasi desain [S2][S5].</p>
  <details>
  <summary><h3>A. Anatomi Common Cause Failure (CCF) pada sistem mekanik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah anatomi common cause failure (ccf) pada sistem mekanik dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana satu akar penyebab eksternal atau internal mampu melumpuhkan dua atau lebih komponen redundan secara bersamaan [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Tiga elemen CCF: (1) komponen redundan berbagi faktor penghubung (<em>coupling factor</em>: lokasi, merek, pelumas, teknisi); (2) pemicu bersama (<em>root cause</em>: panas ekstrem, getaran, kontaminasi fluida, kesalahan kalibrasi); (3) kejadian dalam jendela waktu kritis bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak: mereduksi sistem paralel berorde 2 atau 3 kembali menjadi ekuivalen orde 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skrining CCF: periksa seluruh MCS berorde $\ge 2$; tanyakan apakah dua atau lebih komponen di dalamnya memiliki merek/batch sama, jalur pipa berdekatan, atau jadwal perawatan serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pompa hidrolik paralel dari batch manufaktur sama yang memakai satu tangki oli bersama gagal bersamaan akibat kontaminasi partikel logam keras. Latihan: sebutkan minimal tiga faktor penghubung CCF pada bank 4 katup pelepas tekanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas serangan siber atau sabotase disengaja.</p>
  <h4>Keterkaitan</h4><p>Mengubah secara langsung perhitungan peluang gagal MCS berorde $\ge 2$ dari Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memasang tiga pompa identik dari vendor sama di satu ruang tertutup otomatis memberi perlindungan penuh tiga lapis.</p>
  </details>
  <details>
  <summary><h3>B. Model faktor Beta ($eta$-factor) untuk dua komponen redundan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah model faktor beta ($eta$-factor) untuk dua komponen redundan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan model parametrik CCF yang paling luas dipakai dalam rekayasa mekanik dan keandalan industri untuk memecah laju gagal total menjadi komponen independen dan bersama [S5].</p>
  <h4>Poin bahasan</h4><p>Pecahan laju gagal: $\lambda_{\text{total}} = \lambda_I + \lambda_C$, dengan $\beta = \lambda_C / \lambda_{\text{total}}$ sehingga $\lambda_I = (1-\beta)\lambda_{\text{total}}$ dan $\lambda_C = \beta\lambda_{\text{total}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua unit paralel identik: $Q_s \approx [(1-\beta)q]^2 + \beta q$; batas bawah peluang gagal kini didominasi suku linear $\beta q$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) pilih nilai $\beta$ konservatif sesuai karakteristik perangkat (sering $0{,}01\text{--}0{,}10$ bila belum ada data spesifik); (2) sisipkan satu <em>Basic Event</em> <code>CCF</code> baru di gerbang OR paralel; (3) kurangi laju independen menjadi $(1-\beta)q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel masing-masing $q = 0{,}02$: tanpa CCF $Q_s = 0{,}00040$. Dengan $\beta = 0{,}05$ (5% bersifat bersama): $Q_s = (0{,}95\times 0{,}02)^2 + 0{,}05\times 0{,}02 = 0{,}000361 + 0{,}001000 = 0{,}001361$ (melonjak <strong>$3{,}4\times$ lipat</strong>!). Latihan: hitung nilai $Q_s$ saat $\beta = 0{,}10$.</p>
  <h4>Batas Cakupan</h4><p>Model $\beta$-factor sederhana tidak membedakan kegagalan ganda (2-dari-3) dari kegagalan tripel (3-dari-3); gunakan MGL/Alpha-factor untuk $n \ge 3$ rinci.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif temuan batas asimtotik pada Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai $\lambda_{\text{total}}$ penuh di kedua cabang independen sembari menambahkan suku $\beta q$, sehingga menghitung ganda porsi gagal bersama.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar model Multi-Greek Letter (MGL) untuk n >= 3</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pengantar model multi-greek letter (mgl) untuk n >= 3 dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan perluasan alami faktor Beta ketika terdapat 3 atau lebih komponen redundan yang dapat gagal berpasangan maupun serentak penuh [S5].</p>
  <h4>Poin bahasan</h4><p>Parameter MGL: $\beta$ (fraksi gagal yang melibatkan $\ge 2$ komponen), $\gamma$ (fraksi dari $\beta$ yang melibatkan $\ge 3$ komponen), dan $\delta$ (untuk $\ge 4$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem 3 unit identik: fraksi gagal independen $(1-\beta)$, tepat 2 unit $\beta(1-\gamma)$, dan seluruh 3 unit $\beta\gamma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konseptual: (1) pastikan data atau pedoman industri menyediakan estimasi $\gamma$; (2) pecah pohon kesalahan menjadi kejadian tunggal, pasangan (<code>CCF-AB</code>, <code>CCF-AC</code>, <code>CCF-BC</code>), dan triplet (<code>CCF-ABC</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem <code>2-out-of-3</code> dengan $q=0{,}01$, $\beta=0{,}05$, $\gamma=0{,}2$: kontribusi gagal tunggal berpasangan jauh lebih kecil dibanding kegagalan CCF triplet $\beta\gamma q = 10^{-4}$ dan pasangan $\beta(1-\gamma)q/2$ sesuai definisi MGL. Latihan: gambar cabang pohon kesalahan yang menyertakan peristiwa CCF pasangan dan triplet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus MLE penaksiran parameter $\alpha_k$ dari basis data ICDE nuklir.</p>
  <h4>Keterkaitan</h4><p>Memperluas model $\beta$-factor subbab B untuk sistem majemuk Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\beta$-factor biasa untuk sistem <code>1-out-of-4</code> dengan anggapan semua CCF langsung mematikan ke-4 unit sekaligus (terlalu konservatif jika tak ada bukti).</p>
  </details>
  <details>
  <summary><h3>D. Strategi rekayasa untuk menurunkan faktor Beta (mitigasi CCF)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah strategi rekayasa untuk menurunkan faktor beta (mitigasi ccf) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan tindakan desain dan pemeliharaan nyata yang secara terukur mengurangi kerentanan kegagalan bersama [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Lima pilar pertahanan CCF: pemisahan fisik (<em>separation</em>), diversitas (<em>diversity</em>), pengacakan/staggered testing, pemisahan suplai utilitas, serta kontrol kualitas batch vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian bergilir (<em>staggered testing</em>) memangkas peluang deteksi terlambat kegagalan laten secara bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist desain anti-CCF: (1) pisahkan jalur pipa/kabel di rak berbeda; (2) hindari satu panel daya tunggal; (3) jadwalkan perawatan preventif pada minggu berbeda dengan tim independen; (4) terapkan diversitas teknologi bila risiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memisahkan dua pompa pendingin ke dua ruangan terisolasi tahan api dan menggunakan jadwal uji selang dua minggu menurunkan risiko gagal bersama akibat kebakaran maupun kesalahan re-assembly. Latihan: susun daftar 4 tindakan mitigasi CCF untuk sistem hidrolik tekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar sertifikasi SIL/PL IEC 61508 (dibahas pada rumpun Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung konsep diversitas di Bab 7D ke penurunan nilai parameter $\beta$.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pelatihan operator saja tanpa menghilangkan kopling fisik tunggal seperti header pengisapan bersama.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan manusia berantai dan kopling pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah kegagalan manusia berantai dan kopling pemeliharaan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyoroti bagaimana kesalahan penutupan katup isolasi atau salah pengisian jenis oli saat perawatan rutin menciptakan CCF laten sebelum sistem diminta bekerja [S4].</p>
  <h4>Poin bahasan</h4><p>Kopling pemeliharaan: tindakan perawatan identik pada beberapa jalur redundan dalam jendela kerja yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencegahan operasional: pemeriksaan independen dua lapis (<em>independent verification</em>) setelah setiap pekerjaan isolasi/pemulihan jalur redundan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit prosedur: (1) cek jadwal <em>shutdown/PM</em> apakah seluruh jalur paralel diservis pada shift yang sama; (2) tambahkan daftar periksa verifikasi posisi katup (terbuka/tertutup) oleh pengawas berbeda sebelum serah terima.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah PM bulanan, dua pompa cadangan gagal menyala bersamaan karena kedua katup isapnya tertinggal tertutup. Pengujian fungsi pasca-perawatan (<em>post-maintenance test</em>) segera mengungkap kesalahan tersebut. Latihan: rancang urutan uji bergilir agar tidak seluruh cabang redundan diisolasi bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan kuantifikasi probabilitas kesalahan manusia (HEP).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif teknis perangkat keras pada bab ini.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan CCF hanya disebabkan bencana alam atau cacat pabrik tanpa memeriksa prosedur perawatan rutin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ukuran Kepentingan Komponen: Birnbaum, Fussell-Vesely, dan RAW/RRW</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan empat metrik sensitivitas kuantitatif terpenting untuk menentukan komponen mana yang paling menentukan risiko sistem dan paling layak mendapat anggaran perbaikan [S1][S5].</p>
  <details>
  <summary><h3>A. Birnbaum Importance Measure (IM_B)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah birnbaum importance measure (im_b) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan sensitivitas mutlak peluang gagal sistem terhadap perubahan peluang gagal satu komponen tertentu [S1][S5].</p>
  <h4>Poin bahasan</h4><p>Rumus Birnbaum: $I_i^B = \frac{\partial Q_s}{\partial q_i} = Q_s(q_i=1) - Q_s(q_i=0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $I_i^B \in [0, 1]$ murni bergantung pada topologi sistem dan keandalan komponen <em>lain</em>, bukan pada nilai $q_i$ komponen itu sendiri!</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) evaluasi $Q_s$ saat komponen $i$ dipaksa gagal ($q_i=1$); (2) evaluasi saat dipaksa sukses sempurna ($q_i=0$); (3) kurangkan keduanya; (4) urutkan untuk melihat pengungkit struktur terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem $T = A + BC$ dengan $q_A=0{,}01, q_B=0{,}05, q_C=0{,}05$: $I_A^B = 1 - 0{,}0025 = 0{,}9975$, sedangkan $I_B^B = (1-0{,}01)(0{,}05) = 0{,}0495$. Latihan: hitung $I_A^B$ dan $I_B^B$ untuk sistem paralel murni $T = AB$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan apakah suatu komponen secara aktual sudah sangat andal atau masih sering rusak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan metrik Fussell-Vesely dan RAW/RRW di subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan komponen dengan $I_i^B$ tinggi otomatis penyebab kegagalan terbanyak padahal laju gagal aktualnya mungkin sangat rendah.</p>
  </details>
  <details>
  <summary><h3>B. Fussell-Vesely Importance (IM_FV)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah fussell-vesely importance (im_fv) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur fraksi kontribusi seluruh Minimal Cut Sets yang memuat komponen $i$ terhadap peluang gagal sistem total saat ini [S5].</p>
  <h4>Poin bahasan</h4><p>Rumus Fussell-Vesely: $I_i^{FV} \approx \frac{Q_s(\text{MCS yang memuat } i)}{Q_s} = \frac{Q_s - Q_s(q_i=0)}{Q_s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang nilai $I_i^{FV} \in [0, 1]$; perhatikan bahwa jumlah $\sum_i I_i^{FV}$ boleh melebihi $1$ karena satu MCS bisa memuat lebih dari satu komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung baseline $Q_s$; (2) set $q_i = 0$ (komponen menjadi sempurna) lalu hitung ulang $Q_s(0)$; (3) hitung $(Q_s - Q_s(0))/Q_s$; (4) fokuskan program perbaikan pada komponen ber-$I_i^{FV}$ terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem $T = A + BC$ dengan $q_A=0{,}01, q_B=q_C=0{,}05$: $Q_s = 1-(0{,}99)(0{,}9975) = 0{,}012475$. Set $q_A=0 \implies Q_s(0)=0{,}00250$, sehingga $I_A^{FV} = (0{,}012475-0{,}00250)/0{,}012475 = 0{,}79960$ (80% risiko terkait A!). Untuk B: $I_B^{FV} = 0{,}19840$. Latihan: hitung jika $q_B = q_C = 0{,}20$.</p>
  <h4>Batas Cakupan</h4><p>Dihitung pada nilai data baseline saat ini; berubah bila konfigurasi atau data vendor diperbarui.</p>
  <h4>Keterkaitan</h4><p>Menjadi indikator utama penentuan target perawatan preventif dan inspeksi.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan normalisasi agar total semua nilai $I_i^{FV}$ sama dengan $100\%$, padahal komponen dalam satu MCS berbagi tanggung jawab.</p>
  </details>
  <details>
  <summary><h3>C. Risk Achievement Worth (RAW) untuk mengidentifikasi aset kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah risk achievement worth (raw) untuk mengidentifikasi aset kritis dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa besar risiko sistem melonjak jika suatu komponen tertentu sedang rusak atau dimatikan untuk perawatan [S5].</p>
  <h4>Poin bahasan</h4><p>Rumus RAW: $\text{RAW}_i = \frac{Q_s(q_i=1)}{Q_s}$ (selalu $\ge 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi $\text{RAW}_i$, semakin tidak boleh komponen tersebut dibiarkan tidak tersedia tanpa langkah kompensasi sementara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi operasional: gunakan RAW untuk menyusun prioritas isolasi pemeliharaan daring (online maintenance) dan daftar komponen yang tidak boleh dirawat bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari sistem $T = A + BC$ ($Q_s = 0{,}012475$): jika A rusak ($q_A=1$), $Q_s(1)=1$, maka $\text{RAW}_A = 80{,}16$; jika B sedang diperbaiki ($q_B=1$), $Q_s(1) = 1-(0{,}99)(0{,}95) = 0{,}05950$, maka $\text{RAW}_B = 4{,}77$. Latihan: tentukan ambang batas keputusan apakah komponen dengan RAW $> 10$ boleh diisolasi saat puncak produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan durasi perbaikan (untuk risiko total periode perbaikan kalikan dengan waktu henti).</p>
  <h4>Keterkaitan</h4><p>Melengkapi $I_i^{FV}$ dalam matriks keputusan pemeliharaan berbasis risiko.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen ber-RAW tinggi hanya karena saat ini ber-$I_i^{FV}$ rendah (karena jarang gagal)—padahal saat gagal/dilepas dampaknya seketika menghancurkan sistem.</p>
  </details>
  <details>
  <summary><h3>D. Risk Reduction Worth (RRW) untuk memandu investasi peningkatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah risk reduction worth (rrw) untuk memandu investasi peningkatan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur potensi penurunan risiko maksimum jika suatu komponen diganti dengan versi yang hampir sempurna ($q_i = 0$) [S5].</p>
  <h4>Poin bahasan</h4><p>Rumus RRW: $\text{RRW}_i = \frac{Q_s}{Q_s(q_i=0)} = \frac{1}{1 - I_i^{FV}}$ (selalu $\ge 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\text{RRW}_i$ mendekati 1 (mis. $1{,}02$), mempertinggi kualitas komponen tersebut tidak akan memberi perbaikan berarti bagi sistem secara keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alokasi anggaran: (1) hitung $\text{RRW}_i$ tiap komponen; (2) buang kandidat peningkatan yang ber-RRW $< 1{,}05$; (3) evaluasi biaya-manfaat bagi kandidat dengan RRW tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem $T = A + BC$ ($Q_s = 0{,}012475$): $\text{RRW}_A = 0{,}012475/0{,}00250 = 4{,}99$ (mengganti A menurunkan risiko hampir 5x lipat!); $\text{RRW}_B = 0{,}012475/0{,}01000 = 1{,}25$. Latihan: buktikan secara aljabar hubungan $\text{RRW} = 1/(1-I^{FV})$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ideal $q_i = 0$ menetapkan batas atas teoretis, bukan pencapaian nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup analitis dari rangkaian ukuran kepentingan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan anggaran besar untuk mengganti komponen B demi mengejar penurunan risiko yang secara teoretis maksimum hanya $20\%$.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemetaan empat ukuran kepentingan untuk keputusan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah matriks pemetaan empat ukuran kepentingan untuk keputusan rekayasa dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan $I_i^B$, $I_i^{FV}$, RAW, dan RRW ke dalam satu papan keputusan tunggal agar tim teknik dan manajemen bertindak selaras [S5].</p>
  <h4>Poin bahasan</h4><p>Kuadran aksi: RAW tinggi + FV rendah = <em>pertahankan & jaga kesiapan</em>; FV tinggi + RRW tinggi = <em>perbaiki/redesign</em>; keduanya rendah = <em>pantau standar</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh nilai dihitung pada baseline sistem yang konsisten beserta asumsi waktu misi $t_m$ tertulis jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel pemeringkatan 4 kolom (<code>IM_B</code>, <code>IM_FV</code>, <code>RAW</code>, <code>RRW</code>) untuk seluruh <em>Basic Event</em>; tandai tiga nilai tertinggi pada tiap kolom dan tarik rekomendasi konkret.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi sistem pompa, katup isolasi utama biasanya muncul di kuadran RAW tinggi / FV rendah (sangat andal namun kritis bila mati), sedangkan pompa utama berada di kuadran FV tinggi / RRW tinggi. Latihan: susun rekomendasi pemeliharaan berbeda untuk kedua kuadran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis biaya kegagalan finansial terperinci.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam studi kasus terpadu Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan pengadaan atau jadwal inspeksi hanya dari satu metrik tunggal tanpa membandingkan RAW dan FV secara bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengantar Event Tree Analysis (ETA) dan Integrasi dengan FTA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik induktif maju <em>Event Tree Analysis</em> (ETA) menurut IEC 62502:2010 serta cara menggabungkannya dengan pohon kesalahan FTA dalam model <em>bow-tie</em> konseptual [S3].</p>
  <details>
  <summary><h3>A. Filosofi induktif maju ETA dari peristiwa pemicu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah filosofi induktif maju eta dari peristiwa pemicu dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah penalaran maju (<em>"apa yang terjadi jika..."</em>) untuk memetakan seluruh urutan konsekuensi pasca-kejadian pemicu (<em>initiating event</em>) [S3].</p>
  <h4>Poin bahasan</h4><p>Struktur ETA: <em>Initiating Event</em> (IE, frekuensi $f_{\text{IE}}$) $\to$ urutan penghalang/mitigasi (<em>headings</em>: fungsi sukses/gagal) $\to$ jalur skenario (<em>outcomes</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Binerisasi cabang: setiap simpul cabang atas menyatakan <em>berfungsi/sukses</em> ($1-q_k$) dan cabang bawah <em>gagal</em> ($q_k$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 6 langkah: (1) tetapkan IE spesifik; (2) susun penghalang sesuai urutan kronologis aktivasinya; (3) gambar percabangan; (4) pangkas jalur tak masuk akal; (5) hitung frekuensi tiap outcome; (6) verifikasi jumlah seluruh frekuensi outcome $= f_{\text{IE}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemicu "Pompa utama trip" ($f_{\text{IE}} = 4\,\text{th}^{-1}$) diikuti dua penghalang: (1) pompa siaga start otomatis ($q_1 = 0{,}10$); (2) operator merespons alarm ($q_2 = 0{,}20$). Jalur gagal keduanya berfrekuensi $4\times 0{,}10\times 0{,}20 = 0{,}08\,\text{th}^{-1}$. Latihan: hitung frekuensi ketiga jalur lainnya dan cek jumlah total $= 4{,}00\,\text{th}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis keselamatan proses LOPA secara regulatori penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat mundur (deduktif) FTA pada Bab 10–16 menjadi analisis risiko menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan penghalang mitigasi di urutan waktu yang terbalik sehingga cabang menjadi tidak realistis secara fisis.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi FTA ke dalam simpul cabang ETA (Small ET / Large FT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah integrasi fta ke dalam simpul cabang eta (small et / large ft) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana peluang gagal setiap penghalang ($q_k$) pada pohon peristiwa dihitung secara ketat menggunakan pohon kesalahan terpisah [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Pendekatan <em>Small Event Tree / Large Fault Tree</em> (SELF): IE dan penghalang digambar di ETA, lalu kegagalan tiap penghalang menjadi <em>Top Event</em> dari satu FTA.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika dua penghalang di dalam satu jalur ETA berbagi komponen yang sama (mis. satu baterai daya), peluang jalur wajib dihitung memakai irisan Boolean, bukan perkalian naif!</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah integrasi: (1) tandai penghalang yang memiliki redundansi internal; (2) bangun FTA terpisah untuk masing-masing penghalang tersebut; (3) masukkan hasil MCS atau $Q_k$ ke simpul ETA; (4) cek apakah ada <em>Basic Event</em> sama antar-penghalang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem pendingin, penghalang "Pompa cadangan bekerja" memiliki $q_1 = 0{,}012$ hasil FTA (motor, baterai, katup cek). Nilai ini menggantikan tebakan kasar di simpul ETA. Latihan: identifikasi potensi <em>shared event</em> bila alarm dan pompa cadangan memakai suplai daya DC sama.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem berskala nuklir dengan ratusan ketergantungan lintas penghalang, diperlukan teknik <em>fault tree linking</em> otomatis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara praktis Bab 14 (kuantifikasi FTA) dengan IEC 62502:2010 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung peluang gagal dua penghalang di satu jalur ETA tanpa mengecek apakah keduanya bergantung pada sensor atau daya listrik yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Konsep diagram dasi kupu-kupu (Bow-Tie) FTA + ETA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah konsep diagram dasi kupu-kupu (bow-tie) fta + eta dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan visualisasi terpadu yang menempatkan satu peristiwa puncak kritis di tengah: pohon penyebab FTA di sisi kiri dan pohon konsekuensi ETA di sisi kanan [S3].</p>
  <h4>Poin bahasan</h4><p>Sisi kiri (<em>prevention barriers</em>): menekan frekuensi kejadian puncak; sisi kanan (<em>mitigation barriers</em>): menekan keparahan dampak pasca-kejadian.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram <em>Bow-Tie</em> efektif sebagai media komunikasi antara insinyur keandalan dan operator/manajemen pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyusunan ringkas: (1) tetapkan peristiwa kehilangan kendali tunggal di simpul tengah; (2) rangkum cabang utama FTA sebagai ancaman kiri; (3) rangkum jalur utama ETA sebagai konsekuensi kanan; (4) tandai penghalang kritis yang tidak boleh gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Simpul tengah "Pecahnya selang hidrolik tekanan tinggi": sisi kiri mencakup lelah siklus, lonjakan tekanan, dan gesekan; sisi kanan mencakup tirai pelindung, katup pemutus otomatis, dan alat pelindung diri operator. Latihan: sketsa <em>Bow-Tie</em> untuk kejadian "tangki bahan bakar meluap".</p>
  <h4>Batas Cakupan</h4><p>Versi kualitatif <em>Bow-Tie</em> tidak menggantikan perhitungan eksak MCS/CCF.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks komunikasi manajerial atas keluaran teknis buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk puluhan detail mur dan baut di gambar <em>Bow-Tie</em> sehingga kehilangan fungsi komunikasi visualnya.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan konsistensi probabilitas jalur dan konservasi frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pemeriksaan konsistensi probabilitas jalur dan konservasi frekuensi dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh peluang cabang bersyarat pada setiap simpul ETA berjumlah tepat $1$ dan total frekuensi seluruh outcome sama dengan $f_{\text{IE}}$ [S3].</p>
  <h4>Poin bahasan</h4><p>Syarat konservasi: $\sum_{m=1}^{M} f_{\text{outcome},m} = f_{\text{IE}}$; untuk dua cabang biner, $P(S_k) + P(F_k) = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kolom pemeriksaan otomatis <code>SUM</code> di lembar kerja atau <code>assert abs(sum(outcomes) - f_IE) < 1e-12</code> pada Python.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit tabel outcome: (1) cek setiap node memiliki dua cabang biner berjumlah 1; (2) kalikan frekuensi IE sepanjang seluruh rute; (3) jumlahkan semua hasil akhir; (4) kelompokkan berdasarkan kategori konsekuensi (aman, gangguan minor, bahaya kritis).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada IE $= 4{,}0\,\text{th}^{-1}$ dengan $q_1=0{,}10$ dan $q_2=0{,}20$: outcome aman $= 3{,}60$ (pompa siaga sukses), terkendali operator $= 0{,}32$ (gagal start, alarm direspons), tumpah/kritis $= 0{,}08$. Total $= 3{,}60 + 0{,}32 + 0{,}08 = 4{,}00\,\text{th}^{-1}$. Latihan: tambahkan penghalang ketiga ($q_3 = 0{,}05$) dan verifikasi ulang konservasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan dispersi gas/api konsekuensi fisik.</p>
  <h4>Keterkaitan</h4><p>Menjaga keabsahan numerik sebelum perbandingan metode di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis frekuensi outcome gagal saja tanpa mengecek apakah cabang sisa benar-benar menutup seluruh ruang kejadian.</p>
  </details>
  <details>
  <summary><h3>E. Kapan ETA lebih tepat dibandingkan FTA tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah kapan eta lebih tepat dibandingkan fta tunggal dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan panduan praktis mengenai jenis masalah teknik mesin yang wajib dilengkapi ETA selain FTA [S2][S3].</p>
  <h4>Poin bahasan</h4><p>ETA unggul untuk kejadian pemicu tunggal dengan banyak jalur perlindungan berurutan dan tingkat keparahan dampak yang berbeda-beda (mis. normal, shutdown, kerusakan alat, cedera).</p>
  <h4>Definisi &amp; notasi</h4><p>FTA unggul untuk menyelidiki <em>mengapa</em> satu kegagalan spesifik terjadi dan menemukan kombinasi penyebab dasar tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: jika pertanyaan utama tim adalah "berapa sering tiap tingkat kerusakan terjadi setelah kebocoran?", mulai dengan ETA; jika pertanyaannya "apa saja kombinasi komponen rusak yang menyebabkan kebocoran?", mulai dengan FTA.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menganalisis kegagalan pompa utama berhenti, FTA memadai. Untuk menganalisis dampak berantai setelah pipa ketel uap pecah (trip burner, katup pengaman, ventilasi, pemadaman), ETA diperlukan. Latihan: tentukan metode tepat untuk 3 skenario industri mekanik.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan ETA pada bab ini dibatasi sebagai pelengkap FTA, bukan buku panduan penuh IEC 62502:2010.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar alami bagi matriks pemilihan metode menyeluruh di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membangun 4 pohon kesalahan raksasa terpisah untuk satu kejadian pemicu padahal satu pohon peristiwa berurutan jauh lebih ringkas dan jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemilihan Metode: Kapan RBD, Kapan FTA, dan Kapan Markov</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kerangka keputusan praktis bagi insinyur teknik mesin untuk memilih metode pemodelan sistem terbaik—RBD, FTA, atau rantai Markov (IEC 61165:2006)—sesuai kompleksitas dan ketergantungan perilaku sistem [S1][S2][S6].</p>
  <details>
  <summary><h3>A. Matriks perbandingan langsung RBD vs FTA</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah matriks perbandingan langsung rbd vs fta dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan, kelemahan, arah logika, kemudahan komunikasi, dan beban komputasi antara RBD dan FTA pada sistem statis [S1][S2].</p>
  <h4>Poin bahasan</h4><p>RBD: <em>bottom-up</em>, berorientasi sukses, unggul untuk arsitektur seri-paralel/ketersediaan produksi. FTA: <em>top-down</em>, berorientasi gagal, unggul untuk analisis bahaya/kegagalan tunggal dan manusia/prosedur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua metode menghasilkan angka peluang identik secara matematis bila merepresentasikan sistem koheren statis yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kriteria: (1) tujuan (ketersediaan produksi vs pencegahan kecelakaan); (2) audiens (insinyur operasi vs auditor keselamatan); (3) keberadaan penyebab non-perangkat-keras (faktor manusia/lingkungan); (4) frekuensi <em>shared components</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk desain susunan 4 kompresor gas guna memaksimalkan <em>uptime</em> tahunan, RBD lebih intuitif. Untuk menyelidiki skenario pecah bejana tekan akibat katup tersumbat ditambah salah baca operator, FTA jauh lebih alami. Latihan: pilih metode utama untuk 4 proyek permesinan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan algoritma jaringan Bayesian maupun simulasi Petri net secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan inti dari tujuan buku ini sesuai Batas Cakupan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu metode favorit (mis. hanya FTA) untuk seluruh kebutuhan studi, termasuk optimasi ketersediaan seri-paralel panjang.</p>
  </details>
  <details>
  <summary><h3>B. Kapan RBD dan FTA statis tidak lagi memadai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah kapan rbd dan fta statis tidak lagi memadai dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi perilaku dinamis yang mematahkan asumsi biner independen statis sehingga memerlukan pendekatan berbasis status (<em>state-space</em>) [S6].</p>
  <h4>Poin bahasan</h4><p>Pemicu ketidakcukupan: (1) perbaikan terbatas (1 kru untuk 3 pompa); (2) <em>warm standby</em> dengan perbaikan <em>online</em>; (3) urutan kejadian kritis (<em>sequence dependence</em>); (4) <em>load sharing</em> dinamis.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram blok statis mengasumsikan jumlah teknisi perbaikan tak terbatas dan setiap komponen tidak saling memengaruhi laju gagal satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit asumsi dinamis: tanyakan (1) apakah komponen yang mati mengantre perbaikan? (2) apakah laju gagal unit hidup naik saat pasangannya mati? (3) apakah status sistem bergantung pada urutan gagal? Jika ya pada salah satu, pertimbangkan Markov.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel dengan hanya satu teknisi perbaikan memiliki laju pemulihan dari keadaan "keduanya rusak" sebesar $\mu$ (bukan $2\mu$). RBD statis akan menaksir ketersediaan terlalu optimistis. Latihan: identifikasi fitur dinamis pada sistem pendingin darurat baterai + diesel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan simulasi diskrit (<em>Discrete Event Simulation</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju pengenalan rantai Markov subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menutup mata terhadap keterbatasan sumber daya perbaikan lalu memakai persamaan ketersediaan paralel sederhana di pabrik terpencil.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar ringkas rantai Markov (IEC 61165:2006)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah pengantar ringkas rantai markov (iec 61165:2006) dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan konsep ruang keadaan (<em>state-space diagram</em>), matriks laju transisi, dan syarat homogenitas waktu untuk sistem dengan perilaku bergantung status [S6].</p>
  <h4>Poin bahasan</h4><p>Keadaan $S_0$ (2 hidup), $S_1$ (1 hidup, 1 rusak), $S_2$ (keduanya rusak); persamaan diferensial Kolmogorov $\frac{d\mathbf{P}(t)}{dt} = \mathbf{P}(t)\mathbf{Q}$ dengan jumlah baris $\mathbf{Q}$ sama dengan $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem tunak: $\mathbf{\pi Q} = \mathbf{0}$ dan $\sum \pi_i = 1$; syarat wajib Markov homogen: seluruh laju gagal $\lambda$ dan perbaikan $\mu$ bernilai konstan (eksponensial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan model 3 status: (1) daftar semua kombinasi keadaan fungsional; (2) gambar panah laju gagal dan laju perbaikan antar-keadaan; (3) susun persamaan kesetimbangan aliran masuk = keluar; (4) selesaikan probabilitas tunak $\pi_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pompa paralel identik ($\lambda, \mu$) dengan 1 teknisi perbaikan memiliki laju transisi $S_0\to S_1 = 2\lambda$, $S_1\to S_0 = \mu$, $S_1\to S_2 = \lambda$, $S_2\to S_1 = \mu$. Dengan $\lambda = 10^{-4}$, $\mu = 0{,}05\,\text{jam}^{-1}$ ($\rho = 0{,}002$), $\pi_2 = 2\rho^2 / (1 + 2\rho + 2\rho^2) = 7{,}968\times 10^{-6}$ (bandingkan RBD independen $4{,}00\times 10^{-6}$, selisih hampir 2x!). Latihan: turunkan nilai $\pi_2$ untuk 2 teknisi perbaikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengupas pengantar konseptual; pembahasan lanjutan Markov non-homogen dan Petri net di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan koneksi nyata antara IEC 61078:2016 [S1], IEC 61025:2006 [S2], dan IEC 61165:2006 [S6].</p>
  <h4>Kesalahan umum</h4><p>Memakai model Markov homogen konstan untuk komponen yang sedang mengalami fase keausan berat Weibull ($\beta \gg 1$).</p>
  </details>
  <details>
  <summary><h3>D. Ledakan ruang keadaan (state-space explosion) dan solusinya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah ledakan ruang keadaan (state-space explosion) dan solusinya dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kelemahan utama metode Markov ketika jumlah komponen bertambah banyak dan strategi kombinasi hibrida untuk mengatasinya [S6].</p>
  <h4>Poin bahasan</h4><p>Untuk $n$ komponen biner berbeda, jumlah status Markov tumbuh secara eksponensial sebesar $2^n$ ($n=10 \to 1.024$; $n=20 \to 1.048.576$ status).</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri identik dapat mereduksi status (<em>lumping</em>), namun untuk sistem beragam penuh tetap meledak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi hibrida praktis: gunakan RBD/FTA untuk sebagian besar sistem statis, dan terapkan Markov <em>hanya</em> pada satu blok subsistem kecil dinamis (mis. 2 unit <em>warm standby</em> + 1 teknisi), lalu masukkan angka $R_i(t)$ atau $A_i$ hasilnya ke dalam satu kotak RBD utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik dengan 15 komponen tidak perlu dimodelkan dengan $32.768$ status Markov; cukup isolasi subsistem 2 kompresor <em>warm standby</em> (3 status Markov) lalu gabungkan dengan 13 blok statis dalam RBD. Latihan: hitung jumlah status maksimum untuk sistem 6 komponen biner berbeda vs identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan simulasi Monte Carlo berbasis waktu.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan penerapan ketiga standar IEC dalam satu proyek industri.</p>
  <h4>Kesalahan umum</h4><p>Membangun diagram Markov untuk 10 komponen berbeda secara manual sehingga rawan salah panah transisi dan tak teraudit.</p>
  </details>
  <details>
  <summary><h3>E. Alur keputusan praktis pemilihan alat pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah alur keputusan praktis pemilihan alat pemodelan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pohon keputusan satu halaman yang membantu insinyur langsung menentukan apakah proyek memakai RBD, FTA, ETA, atau Markov [S1][S2][S3][S6].</p>
  <h4>Poin bahasan</h4><p>Urutan saringan: (1) perlu memodelkan urutan dampak pasca-kejadian? $\to$ ETA; (2) perilaku dinamis/antrean teknisi/warm standby? $\to$ Markov subsistem; (3) fokus ketersediaan produksi & arsitektur blok? $\to$ RBD; (4) fokus kombinasi sebab satu kejadian bahaya? $\to$ FTA.</p>
  <h4>Definisi &amp; notasi</h4><p>Sering kali jawaban terbaik adalah <em>pasangan</em> metode (mis. RBD + subsistem Markov, atau FTA + ETA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bagan pertanyaan tersebut pada rapat <em>kick-off</em> proyek bersama tim desain dan dokumentasikan alasan pemilihan metode di lembar asumsi laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada audit keandalan sistem umpan air ketel: gunakan RBD untuk ketersediaan produksi normal, subsistem Markov untuk 2 pompa <em>warm standby</em>, dan FTA untuk kejadian puncak "Kehilangan air ketel total". Latihan: petakan kombinasi alat tepat untuk instalasi kompresor gas lepas pantai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya lisensi perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan strategis sebelum masuk ke verifikasi dan studi kasus penuh Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih alat analisis semata-mata karena perangkat lunak tersebut yang kebetulan tersedia di komputer, bukan karena cocok dengan fisika sistem.</p>
  </details>
  <details>
  <summary><h3>F. Batas etika dan ketidakpastian dalam pelaporan angka keandalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah batas etika dan ketidakpastian dalam pelaporan angka keandalan dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan kejujuran rekayasa untuk tidak menyamarkan rentang ketidakpastian data komponen di balik angka desimal berlebihan [S5][S7].</p>
  <h4>Poin bahasan</h4><p>Pelaporan disarankan memuat rentang kepekaan (mis. kasus terbaik, nominal, konservatif) dan angka signifikan proporsional (2–3 angka bermakna).</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang gagal $Q_s = 1{,}4\times 10^{-4}$ lebih jujur secara ilmiah daripada menulis $0{,}0001428371$ ketika laju gagal masukan hanya akurat $\pm 50\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis sensitivitas cepat: ubah setiap parameter laju gagal masukan sebesar $\times 0{,}5$ dan $\times 2$ (atau gunakan rentang kepercayaan data) lalu laporkan rentang $Q_s$ yang dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika laju gagal katup cek tidak diketahui pasti dan berkisar $1\text{--}5\times 10^{-5}\,\text{jam}^{-1}$, laporkan rentang $R_s$ antara nilai rendah dan tinggi alih-alih satu angka tunggal. Latihan: uji sensitivitas $\pm 50\%$ pada nilai $\beta$ CCF di Bab 15B.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode propagasi ketidakpastian Latin Hypercube Sampling tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas profesional dalam dokumentasi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memberi kesan kepastian palsu (<em>false precision</em>) kepada manajemen proyek menggunakan angka enam desimal dari data tabel generik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Verifikasi Model, Dokumentasi, dan Studi Kasus Sistem Pompa Industri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep buku—RBD, FTA, MCS, CCF, ukuran kepentingan, dan verifikasi silang numerik—ke dalam satu studi kasus stasiun pompa pendingin industri yang lengkap dan dapat diuji ulang [S1][S2][S5].</p>
  <details>
  <summary><h3>A. Deskripsi fisik dan data keandalan studi kasus pompa pendingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah deskripsi fisik dan data keandalan studi kasus pompa pendingin dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan spesifikasi fungsional, P&ID konseptual, batas sistem, dan tabel data laju gagal untuk sistem pendingin dua pompa paralel dengan satu header katup keluaran [S1].</p>
  <h4>Poin bahasan</h4><p>Komponen: P-101 & P-102 (pompa paralel aktif, $q_P = 0{,}04$ per misi $t_m = 1\,000$ jam), V-101 (katup isolasi header seri, $q_V = 0{,}01$), CB-100 (suplai daya listrik bersama, $q_{\text{CB}} = 0{,}005$), dan CCF pompa ($\beta = 0{,}05 \implies q_{\text{CCF}} = 0{,}002$, independen $q_{PI} = 0{,}038$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria sukses: minimal satu pompa mengalirkan air pendingin melalui katup V-101 selama misi penuh $1\,000$ jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel master komponen lengkap berisi ID tag, mode gagal kritis, basis waktu, nilai $q_i$, sumber data, dan catatan independensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Data di atas sengaja memuat satu titik tunggal mekanis (<code>V-101</code>), satu utilitas bersama (<code>CB-100</code>), dan satu mekanisme CCF (<code>CCF-P</code>). Latihan: tambahkan sebuah katup cek individual pada tiap keluaran pompa dan perbarui tabel komponen.</p>
  <h4>Batas Cakupan</h4><p>Angka contoh bersifat ilustratif rekayasa untuk latihan verifikasi model; gunakan data lapangan spesifik atau standar OREDA pada proyek nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi input tunggal bersama untuk subbab B, C, dan D di bawah ini.</p>
  <h4>Kesalahan umum</h4><p>Langsung mulai menggambar blok atau gerbang tanpa membekukan tabel master komponen dan kriteria sukses terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian sistem menggunakan RBD dengan blok seri-paralel + CCF</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah penyelesaian sistem menggunakan rbd dengan blok seri-paralel + ccf dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan reduksi blok seri-paralel yang menyertakan catu daya bersama dan blok virtual CCF untuk memperoleh $R_s$ dan $Q_s$ [S1].</p>
  <h4>Poin bahasan</h4><p>Struktur blok seri: <code>[CB-100]</code> — <code>[CCF-P]</code> — <code>[Paralel(P-101_I, P-102_I)]</code> — <code>[V-101]</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi eksak: $R_{\text{par}} = 1 - 0{,}038^2 = 0{,}998556$; $R_s = (1-0{,}005)(1-0{,}002)(0{,}998556)(1-0{,}01) = 0{,}98166$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pastikan tiap komponen hanya muncul satu kali; (2) kalikan seluruh blok seri; (3) hitung peluang gagal total $Q_s = 1 - R_s = 0{,}01834$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa memodelkan <code>CB-100</code> dan <code>CCF-P</code>, insinyur naif keliru mendapatkan $R_s = (1-0{,}04^2)(0{,}99) = 0{,}98842$, sehingga melebih-lebihkan keandalan dan menyembunyikan hampir <strong>37% risiko kegagalan</strong> ($Q_s$ aktual $0{,}01834$ vs naif $0{,}01158$)! Latihan: hitung ulang $R_s$ bila pompa ketiga paralel ditambahkan tanpa memperbaiki <code>V-101</code> dan <code>CB-100</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan antrean perbaikan teknisi.</p>
  <h4>Keterkaitan</h4><p>Dikonfirmasi silang langsung dengan hasil FTA pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan porsi independen $q_{PI}=(1-\beta)q_P$ saat menambahkan blok virtual <code>CCF-P</code> ke jalur seri.</p>
  </details>
  <details>
  <summary><h3>C. Penyelesaian silang menggunakan FTA dan ekstraksi Minimal Cut Sets</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah penyelesaian silang menggunakan fta dan ekstraksi minimal cut sets dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun pohon kesalahan paralel dengan Top Event "Kehilangan aliran pendingin keluar header" dan membuktikan kesamaan nilai dengan hasil RBD subbab B [S2].</p>
  <h4>Poin bahasan</h4><p>Minimal Cut Sets hasil MOCUS: orde 1 adalah <code>{V-101}</code>, <code>{CB-100}</code>, <code>{CCF-P}</code>; orde 2 adalah <code>{P-101_I, P-102_I}</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi MCUB: $Q_{\text{MCUB}} = 1 - (0{,}99)(0{,}995)(0{,}998)(1-0{,}001444) = 0{,}01834$ — <strong>cocok persis 100%</strong> dengan RBD! (Rare Event memberi $0{,}01844$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit silang: setiap kali sebuah sistem dimodelkan, bangun representasi dualnya secara ringkas dan pastikan selisih $|Q_{\text{RBD}} - Q_{\text{FTA}}| < 10^{-6}$ untuk mengonfirmasi bebas dari kesalahan logika.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kedua model berbeda hasil, periksa apakah ada komponen terbalik konvensinya, terlewat di salah satu diagram, atau terjadi duplikasi peristiwa dasar. Latihan: tambahkan <em>House Event</em> "P-101 sedang PM" dan verifikasi lonjakan $Q_s$ ke kisaran $0{,}054$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan cabang kegagalan instrumen PLC di luar cakupan batas sistem.</p>
  <h4>Keterkaitan</h4><p>Membuktikan prinsip dualitas matematis dari Bab 2C pada kasus industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan kedua model dengan nama komponen berbeda sehingga sulit dicocokkan satu per satu saat tinjauan independen.</p>
  </details>
  <details>
  <summary><h3>D. Analisis ukuran kepentingan (FV, RAW, RRW) dan rekomendasi desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah analisis ukuran kepentingan (fv, raw, rrw) dan rekomendasi desain dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran kepentingan seluruh komponen studi kasus untuk merumuskan urutan prioritas investasi yang paling rasional [S5].</p>
  <h4>Poin bahasan</h4><p>Hitung $I_i^{FV}$, $\text{RAW}_i$, dan $\text{RRW}_i$ untuk <code>V-101</code>, <code>CB-100</code>, <code>CCF-P</code>, dan <code>P-101_I</code> terhadap baseline $Q_s = 0{,}01834$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil eksak: <code>V-101</code> mendominasi ($I^{FV}=0{,}541$, $\text{RRW}=2{,}18$); disusul <code>CB-100</code> ($I^{FV}=0{,}269$, $\text{RRW}=1{,}37$); <code>CCF-P</code> ($I^{FV}=0{,}107$, $\text{RRW}=1{,}12$); sedangkan <code>P-101_I</code> hanya ($I^{FV}=0{,}077$, $\text{RRW}=1{,}08$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun rekomendasi teknis terurut: (1) pasang jalur pintas/redundansi katup <code>V-101</code> atau tingkatkan kualitasnya; (2) sediakan suplai daya sekunder bagi <code>CB-100</code>; (3) terapkan pemisahan fisik/diversitas untuk menekan <code>CCF-P</code>; (4) tahan penambahan pompa ke-3 karena pengaruhnya minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan yang dihasilkan berlawanan dengan intuisi awal yang sering ingin menambah pompa ketiga padahal katup header <code>V-101</code> menyumbang lebih dari separuh risiko! Latihan: hitung penghematan risiko jika anggaran dialihkan untuk menggandakan <code>V-101</code> dan memasang UPS/bus kedua.</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya siklus hidup (LCC) tidak dihitung penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh konsep Bab 16 dalam satu keputusan desain akhir.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan <code>FV</code> dan <code>RRW</code> lalu menyarankan penambahan unit pompa baru yang tidak menyelesaikan akar risiko terbesar.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit akhir dan struktur laporan teknis siap terbit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pembahasan subbab ini adalah daftar periksa audit akhir dan struktur laporan teknis siap terbit dalam kerangka pemodelan sistem andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan template verifikasi akhir dan standar dokumentasi agar model RBD/FTA dapat diaudit ulang oleh pihak ketiga maupun regulator [S1][S2][S7].</p>
  <h4>Poin bahasan</h4><p>Komponen wajib paket laporan: (1) pernyataan batas sistem & kriteria sukses; (2) diagram bertag unik + legenda simbol; (3) tabel data masukan & referensi sumber; (4) daftar MCS/MPS lengkap; (5) hasil kuantitatif + sensitivitas; (6) log asumsi dan tanda tangan peninjau sejawat.</p>
  <h4>Definisi &amp; notasi</h4><p>Versi dokumen memakai pengendalian revisi (Rev 0, Rev 1) setiap kali ada perubahan P&ID atau pembaruan data komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit 6 titik sebelum serah terima: verifikasi uji batas nol/satu, uji kesetaraan RBD-FTA, audit <em>repeated events</em>, cek konsistensi satuan waktu, verifikasi kelengkapan daftar pustaka, dan review <em>single point of failure</em> bersama tim operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan audit pompa siap digunakan sebagai acuan desain ketika peninjau eksternal dapat mereproduksi angka $Q_s = 0{,}01834$ dalam waktu kurang dari 15 menit hanya dari tabel data dan diagram yang dilampirkan. Latihan: susun lembar pengesahan audit 1 halaman untuk proyek studi kasus.</p>
  <h4>Batas Cakupan</h4><p>Format formulir pengesahan dapat disesuaikan dengan sistem manajemen mutu ISO 9001 perusahaan masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan buku dan menghubungkan langkah selanjutnya menuju Buku 05 (<em>Physics of Failure</em>).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan gambar pohon kesalahan sebagai tangkapan layar buram tanpa menyertakan tabel data masukan, satuan waktu, atau alasan asumsi.</p>
  </details>
</details>

<h2>Daftar Pustaka &amp; Sumber Primer</h2>
<ul>
  <li><strong>[S1]</strong> IEC (2016). <em>IEC 61078:2016 — Reliability block diagrams</em> (Edisi 3.0). International Electrotechnical Commission, TC 56 Dependability. <a href="https://webstore.iec.ch/en/publication/25647">https://webstore.iec.ch/en/publication/25647</a></li>
  <li><strong>[S2]</strong> IEC (2006). <em>IEC 61025:2006 — Fault tree analysis (FTA)</em> (Edisi 2.0). International Electrotechnical Commission, TC 56 Dependability. <a href="https://webstore.iec.ch/en/publication/4311">https://webstore.iec.ch/en/publication/4311</a></li>
  <li><strong>[S3]</strong> IEC (2010). <em>IEC 62502:2010 — Analysis techniques for dependability — Event tree analysis (ETA)</em>. International Electrotechnical Commission, TC 56 Dependability. <a href="https://cdn.standards.iteh.ai/samples/15633/5dae463a751d4304be8089056141d071/IEC-62502-2010.pdf">https://cdn.standards.iteh.ai/samples/15633/5dae463a751d4304be8089056141d071/IEC-62502-2010.pdf</a></li>
  <li><strong>[S4]</strong> Vesely, W. E., Goldberg, F. F., Roberts, N. H., &amp; Haasl, D. F. (1981). <em>NUREG-0492: Fault Tree Handbook</em>. U.S. Nuclear Regulatory Commission. <a href="https://www.nrc.gov/docs/ml1007/ml100780465.pdf">https://www.nrc.gov/docs/ml1007/ml100780465.pdf</a></li>
  <li><strong>[S5]</strong> Rausand, M., Barros, A., &amp; H&oslash;yland, A. (2021). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-1-119-37352-0. <a href="https://www.wiley.com/en-dk/system-reliability-theory-models-statistical-methods-and-applications-3rd-edition-p-9781119373520">https://www.wiley.com/en-dk/system-reliability-theory-models-statistical-methods-and-applications-3rd-edition-p-9781119373520</a></li>
  <li><strong>[S6]</strong> IEC (2006). <em>IEC 61165:2006 — Application of Markov techniques</em> (Edisi 2.0). International Electrotechnical Commission, TC 56 Dependability. <a href="https://webstore.iec.ch/en/publication/4721">https://webstore.iec.ch/en/publication/4721</a></li>
  <li><strong>[S7]</strong> O'Connor, P. D. T., &amp; Kleyner, A. V. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-1-119-96126-0. <a href="https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/practical-reliability-engineering-5th-edition-p-9781119961260">https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/practical-reliability-engineering-5th-edition-p-9781119961260</a></li>
  <li><strong>[S8]</strong> Stamatelatos, M., Vesely, W., Dugan, J., Fragola, J., Minarick, J., &amp; Railsback, J. (2002). <em>Fault Tree Handbook with Aerospace Applications</em>. NASA Office of Safety and Mission Assurance, Washington, DC.</li>
</ul>
