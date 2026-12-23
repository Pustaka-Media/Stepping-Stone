<h1>Prototipe: Mock-up, Cetak 3D, dan Siklus Build-Test-Refine</h1>

<h2>Daftar Bab Buku 66</h2>

<p><strong>Batas Cakupan:</strong> Strategi prototipe terfokus (<em>focused</em>) versus menyeluruh (<em>comprehensive</em>); perencanaan empat langkah; spektrum fidelitas media fisik (karton, busa XPS/PU, kayu/akrilik potong laser, cetak 3D polimer, permesinan CNC, serta komponen komersial COTS); pemisahan prototipe tampak (<em>looks-like</em>) versus prototipe kerja (<em>works-like</em>); siklus <em>build-test-refine</em>; pemilihan skala dan kesebangunan mekanis dasar; pengantar taksonomi manufaktur aditif ISO/ASTM 52900:2021, proses MEX (FDM/FFF), VPP (SLA/DLP/MSLA), dan PBF (SLS/MJF/SLM); batas kekuatan anisotropi cetak 3D; mock-up ergonomi ukuran penuh; replikasi kondisi pakai nyata di bengkel; penentuan jumlah sampel terbatas; ekonomi iterasi terlambat; keselamatan pengujian prototipe; dokumentasi visual dan arsip kegagalan; serta serah terima menuju validasi dan verifikasi formal. Buku ini TIDAK membahas perancangan DFM/DFA detail (milik Buku 64), keandalan/ekodesain/keselamatan sistem menyeluruh (milik Buku 65), pengujian kepatuhan standar DVP&amp;R formal (milik Buku 67), estimasi biaya produksi massal dan analisis FAST (milik Buku 68), maupun statistika uji dan desain eksperimen lanjut (Bidang 01 Matematika cabang Statistika).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ol>
<li>Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020). <em>Product Design and Development</em> (ed. ke-7). New York: McGraw-Hill Education. ISBN 978-1-260-04365-5 / 978-1-260-56643-7.</li>
<li>Gibson, I., Rosen, D., Stucker, B., &amp; Khorasani, M. (2021). <em>Additive Manufacturing Technologies</em> (ed. ke-3). Cham: Springer Nature Switzerland AG. ISBN 978-3-030-56126-0 (eBook 978-3-030-56127-7).</li>
<li>Ullman, D. G. (2018). <em>The Mechanical Design Process</em> (ed. ke-6). Independence, OR: David G. Ullman. ISBN 978-0-9993578-0-4.</li>
<li>Pahl, G., Beitz, W., Feldhusen, J., &amp; Grote, K.-H. (2007). <em>Engineering Design: A Systematic Approach</em> (ed. ke-3). London: Springer. ISBN 978-1-84628-318-5 (eBook 978-1-84628-319-2).</li>
<li>ISO/ASTM International. (2021). <em>ISO/ASTM 52900:2021 - Additive manufacturing - General principles - Fundamentals and vocabulary</em> (ed. ke-2, Desember 2021).</li>
</ol>

<p><strong>Catatan Umum Penggunaan Satuan dan Keselamatan:</strong> Seluruh perhitungan memakai satuan SI (m, mm, kg, N, Pa/MPa/GPa, J, °C, s). Contoh numerik kekuatan polimer cetak 3D bersifat perkiraan teknik awal; setiap pengujian beban, putaran, panas, atau penanganan bahan kimia wajib menggunakan alat pelindung diri dan perisai sesuai Bab 15 serta lembar data keselamatan bahan (SDS).</p>

<details>
<summary><h2>Bab 1: Peran Prototipe dan Peta Strategi dalam Pengembangan Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan definisi kerja prototipe rekayasa, taksonomi dua dimensi (fisik vs analitis, terfokus vs menyeluruh), serta empat fungsi utamanya menurut Ulrich, Eppinger, dan Yang (2020) Bab 14.</p>
  <details>
  <summary><h3>A. Definisi Prototipe sebagai Aproksimasi Produk pada Dimensi Tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi fungsional prototipe menurut Ulrich dkk. (2020) Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan prototipe mekanikal berdasarkan dimensi fungsi atau bentuk yang sengaja diaproksimasi dan membedakannya dari sampel produksi akhir.</p>
  <h4>Poin bahasan</h4><p>Definisi aproksimasi terarah; konsep subsistem versus produk utuh; peran model fisik dan analitis; perbedaan prototipe eksploratori dan sampel pra-produksi; kaitan ketidakpastian teknis dengan kebutuhan prototipe.</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe (P) adalah representasi atau aproksimasi produk pada satu atau lebih dimensi kepentingan; dimensi target (D_t) menyatakan aspek yang diuji (mis. ergonomi, kekuatan lentur, atau toleransi pas); derajat fidelitas (f) menyatakan tingkat kemiripan terhadap produk akhir pada skala 0 hingga 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis ulang ketidakpastian teknis menjadi pertanyaan terukur. 2. Identifikasi dimensi D_t yang paling menentukan jawaban. 3. Abaikan dimensi di luar D_t untuk menekan biaya dan waktu pembuatan. 4. Tetapkan apakah prototipe berbentuk model fisik, model analitis, atau gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gagang alat genggam 180 mm, ketidakpastian awal adalah kenyamanan genggaman jari telunjuk. Aproksimasi cukup berupa balok busa XPS berprofil luar tanpa mekanisme pegas dalam (biaya sekitar Rp25.000, waktu 45 menit). Latihan: rumuskan tiga dimensi D_t terpisah untuk sebuah pompa tangan bertekanan 400 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga (FEA) rinci maupun pengujian kualifikasi produksi massal yang berada di ranah Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi Bab 1B hingga Bab 5 dan selaras dengan Ulrich, Eppinger, dan Yang (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap prototipe wajib tampak dan berfungsi persis seperti produk jadi sejak putaran pertama.</p>
  </details>
  <details>
  <summary><h3>B. Prototipe Fisik versus Prototipe Analitis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan biaya, kecepatan, dan validitas model fisik melawan model matematis/CAD menurut Ulrich dkk. (2020) Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara prototipe fisik dan prototipe analitis berdasarkan jenis pertanyaan fisika, ergonomi, atau perakitan yang dihadapi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik prototipe fisik (interaksi taktil, perakitan nyata, friksi); karakteristik prototipe analitis (model CAD, persamaan balok, simulasi dinamika); alasan analitis lebih fleksibel untuk parameter kontinu; situasi di mana fisik tidak tergantikan (persepsi pengguna, keausan awal, perakitan kabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe fisik (P_f) adalah benda berwujud yang dapat dipegang dan diuji gaya nyata; prototipe analitis (P_a) adalah representasi nontangible berupa persamaan, spreadsheet, atau model CAD 3D; waktu iterasi analitis (t_a) umumnya jauh lebih singkat daripada waktu cetak atau permesinan (t_f).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio kelayakan R_a = t_f / t_a. Bila pertanyaan bersifat parametrik (mis. variasi tebal dinding 2 mm sampai 6 mm terhadap tegangan lentur) dan model teoretis sudah diketahui, jalankan P_a lebih dulu. Lakukan P_f hanya pada titik desain terpilih untuk menguji fenomena yang sulit dimodelkan seperti gesekan atau kenyamanan tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Optimasi tebal lengan pengungkit aluminium sepanjang 180 mm di bawah beban 120 N dapat disapu melalui 20 nilai tebal dalam 2 menit secara analitis (t_a = 0,03 jam), sedangkan cetak 3D 20 varian membutuhkan sekitar 40 jam (R_a > 1.000). Latihan: klasifikasikan lima pertanyaan uji katup pelepas tekanan ke kolom P_a atau P_f.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengoperasian perangkat lunak CAD/FEA spesifik atau derivasi teori elastisitas lanjut.</p>
  <h4>Keterkaitan</h4><p>Merujuk pada Bab 1A dan menjadi masukan langsung pada pemilihan media di Bab 3; mengacu pada Ulrich dkk. (2020) Bab 14 dan Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencetak lima varian fisik untuk menguji rumus dasar lendutan balok yang seharusnya diselesaikan dalam lima menit di atas kertas.</p>
  </details>
  <details>
  <summary><h3>C. Prototipe Terfokus (Focused) versus Menyeluruh (Comprehensive)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada taksonomi cakupan subsistem menurut Ulrich dkk. (2020) Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memutuskan kapan membangun prototipe terfokus pada satu subsistem dan kapan mengintegrasikan seluruh subsistem dalam satu prototipe menyeluruh.</p>
  <h4>Poin bahasan</h4><p>Definisi prototipe terfokus (1 hingga 2 atribut utama); definisi prototipe menyeluruh (seluruh atribut operasional dalam satu unit); trade-off biaya, risiko tumpang tindih masalah, dan isolasi variabel; penggunaan seri beberapa prototipe terfokus sebelum satu prototipe menyeluruh (alpha/beta).</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan subsistem (k) adalah jumlah modul independen yang diaktifkan dalam satu pengujian; prototipe terfokus memiliki k = 1 atau k = 2; prototipe menyeluruh memiliki k = N (seluruh modul produk).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan N modul produk (mis. rangka, transmisi, gagang, penutup). 2. Petakan risiko teknis tiap modul. 3. Uji modul berisiko tinggi secara terpisah (k = 1) agar akar kegagalan tidak tercampur. 4. Satukan seluruh modul (k = N) hanya setelah seluruh subsistem lolos uji terfokus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin perajang ubi manual, uji geometri mata pisau dilakukan pada dudukan kayu sederhana (terfokus, k = 1) sebelum merakit kerangka baja penuh (menyeluruh, k = 4). Jika langsung dirakit, getaran rangka bisa disalahartikan sebagai pisau tumpul. Latihan: uraikan satu produk pemotong kertas menjadi tiga prototipe terfokus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian keandalan lintas sistem maupun penjadwalan proyek produksi massal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 1B ke perencanaan empat langkah di Bab 2 serta pencegahan uji serentak di Bab 5E; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membangun prototipe menyeluruh berbahan logam sejak awal sehingga kegagalan satu baut kecil menghentikan seluruh evaluasi.</p>
  </details>
  <details>
  <summary><h3>D. Empat Fungsi Utama: Pembelajaran, Komunikasi, Integrasi, dan Tonggak Proyek</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kerangka tujuan prototipe menurut Ulrich dkk. (2020) Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan setiap pembuatan prototipe ke salah satu atau lebih dari empat fungsi formal: learning, communication, integration, dan milestone.</p>
  <h4>Poin bahasan</h4><p>Fungsi pembelajaran (menjawab apakah bekerja dan apakah memenuhi kebutuhan pengguna); fungsi komunikasi (menyatukan pemahaman desainer, bengkel, dan klien); fungsi integrasi (memastikan kecocokan antar-subsistem secara fisik); fungsi tonggak proyek (bukti fisik kesiapan pada tinjauan tahap/stage-gate).</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat tujuan dinyatakan sebagai himpunan T = {L, C, I, M}: L (learning/pembelajaran), C (communication/komunikasi), I (integration/integrasi), M (milestone/tonggak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks 4 kolom (L, C, I, M) untuk setiap putaran prototipe. Beri bobot utama (1) dan sekunder (0,5) agar tim tidak membangun model estetika mahal saat tujuan utamanya sebenarnya adalah I (kecocokan ruang perakitan).</p>
  <h4>Contoh &amp; latihan</h4><p>Prototipe rakitan pipa PVC ukuran penuh untuk rangka sepeda kargo bertujuan utama I (memeriksa interferensi lutut pengendara dan dudukan baterai) serta C (diskusi dengan tukang las), bukan L kekuatan struktur. Latihan: tentukan tujuan dominan L, C, I, atau M dari empat skenario pengujian di bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur manajemen portofolio bisnis atau strategi pemasaran produk.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada Ulrich dkk. (2020) Bab 14 dan Ullman (2018) Bab 4; menjadi acuan evaluasi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuat prototipe tanpa menyatakan secara tertulis apakah tujuannya pembelajaran, komunikasi, integrasi, atau tonggak.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 66 di Antara DFM/DFA (Buku 64), DfX (Buku 65), dan V&V (Buku 67)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas cakupan lintas buku dalam rumpun Metodologi Perancangan Produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memisahkan ruang lingkup aktivitas prototipe dari kegiatan DFM/DFA, DfX, validasi/verifikasi formal (DVP&R), dan estimasi biaya detail.</p>
  <h4>Poin bahasan</h4><p>Masukan dari Buku 64 (konsep kemudahan manufaktur/perakitan) dan Buku 65 (pertimbangan keamanan dan lingkungan awal); keluaran menuju Buku 67 (rencana uji formal DVP&R, kriteria penerimaan berbasis standar); pemisahan dari estimasi biaya produksi massal dan FAST di Buku 68.</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe (Buku 66) berada pada fase iterasi eksploratori dan verifikasi konsep awal sebelum pembekuan desain; DVP&R (Buku 67) menguji kepatuhan spesifikasi baku pada desain yang mendekati beku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa gerbang transisi: (1) Pertanyaan desain utama sudah terjawab oleh bukti fisik; (2) Anomali ergonomi dan perakitan mayor sudah dikoreksi; (3) Arsip kegagalan terdokumentasi; (4) Baru serahkan spesifikasi desain ke tim V&V Buku 67.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah prototipe engsel cetak 3D ABS berhasil diuji buka-tutup 500 kali di bengkel untuk memastikan jari tidak terjepit (ranah Buku 66). Pengujian 50.000 siklus sesuai spesifikasi pabrik dengan sampel cetakan injeksi berada di ranah Buku 67. Latihan: pilah enam aktivitas pengujian ke Buku 64, 65, 66, 67, atau 68.</p>
  <h4>Batas Cakupan</h4><p>Seluruh pembahasan biaya dalam buku ini bersifat komparatif antar-opsi prototipe, bukan kalkulasi harga pokok produksi massal.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan Buku 64, Buku 65, Buku 67, dan Buku 68; merujuk pada Pahl dkk. (2007) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil uji satu sampel prototipe cetak 3D sebagai klaim lolos sertifikasi keamanan produk.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip Prototipe Menangani Risiko Teknis dan Risiko Pengguna Secara Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan pengujian kelayakan fisika dari pengujian penerimaan manusia menurut Ullman (2018) Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang strategi pengujian terpisah untuk memverifikasi kelayakan teknis versus kegunaan bagi pengguna akhir.</p>
  <h4>Poin bahasan</h4><p>Pengertian risiko teknis (kekuatan, kinematika, kebocoran, panas); pengertian risiko pengguna (ergonomi, kesalahan operasi, kejelasan tombol); konsekuensi menggabungkan keduanya pada satu uji terlalu dini; urutan penanganan risiko dari yang paling berpotensi membatalkan konsep.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor prioritas risiko sederhana RPN_p = Dampak (1–5) × Ketidakpastian (1–5), dihitung terpisah untuk kategori teknis (T) dan pengguna (U).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan risiko dari RPN_p tertinggi (≥ 15). 2. Jika risiko tertinggi bersifat T, buat prototipe kerja sederhana (works-like). 3. Jika tertinggi bersifat U, buat mock-up ergonomi atau antarmuka (looks-like/feel-like). 4. Jangan uji pengguna dengan mekanisme yang berpotensi patah dan melukai tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain pembuka kaleng otomatis, risiko pengguna adalah orientasi pemasangan kaleng yang membingungkan (Dampak 4, Ketidakpastian 4, RPN_p = 16), sementara torsi pisau sudah diketahui dari produk sejenis (RPN_p = 6). Maka uji mock-up kayu dilakukan lebih dulu sebelum merakit motor. Latihan: hitung RPN_p untuk tiga risiko desain helm proyek berventilasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan FMEA formal tingkat sistem pada Buku 65 maupun uji usabilitas klinis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 4 (Looks-Like vs Works-Like) dan Bab 11 (Mock-up Ergonomi); merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Meminta calon pengguna menguji kenyamanan gagang tajam yang mekanisme penguncinya belum pernah diuji beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perencanaan Prototipe Empat Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan protokol perencanaan empat langkah sebelum fabrikasi prototipe dimulai agar sumber daya bengkel tidak terbuang, mengacu pada Ulrich, Eppinger, dan Yang (2020) Bab 14.</p>
  <details>
  <summary><h3>A. Langkah 1: Menentukan Tujuan dan Pertanyaan Uji Secara Eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perumusan hipotesis teknik atau ergonomi yang dapat diuji benar/salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis pernyataan tujuan prototipe yang spesifik, terukur, dan terkait dengan keputusan lanjut atau ubah.</p>
  <h4>Poin bahasan</h4><p>Kriteria pertanyaan yang dapat diuji (falsifiable); perbedaan tujuan kabur ('lihat bagaimana rasanya') dengan tujuan terukur ('apakah pegangan berdiameter 32 mm tidak selip saat ditarik 80 N'); pemetaan pertanyaan ke variabel keluaran yang akan diukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertanyaan uji (Q_u) adalah kalimat tanya biner atau kuantitatif dengan ambang penerimaan (A_c) yang ditetapkan sebelum pengujian dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format baku Q_u: 'Apakah [komponen/sistem] pada [kondisi beban/lingkungan] menghasilkan [parameter ukur] memenuhi [ambang A_c]?' Setiap Q_u harus memiliki metode ukur jelas (mis. jangka sorong, dinamometer tarik, stopwatch).</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menulis 'coba cetak braket baru', tulis: 'Apakah braket PETG tebal 5 mm menahan gaya lentur 120 N dengan lendutan ujung ≤ 2,0 mm tanpa retak antar-lapisan?' Latihan: ubah tiga tujuan kabur mahasiswa teknik mesin menjadi Q_u dengan ambang A_c kuantitatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian hipotesis statistika inferensial atau desain eksperimen faktorial (DoE).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1D dan menjadi input langsung bagi langkah kedua di Bab 2B; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencetak bagian terlebih dahulu baru memikirkan apa yang ingin diuji setelah barang keluar dari mesin.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 2: Menetapkan Tingkat Aproksimasi Fisik dan Variabel Bebas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan dimensi mana yang harus nyata dan mana yang boleh disederhanakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan tingkat fidelitas minimum yang cukup untuk menjawab Q_u tanpa membangun fitur yang tidak relevan.</p>
  <h4>Poin bahasan</h4><p>Tabel keputusan dimensi (geometri luar, toleransi lubang, material, kekakuan, bobot, tampilan permukaan); prinsip fidelitas minimum yang mencukupi (minimum sufficient fidelity); risiko over-engineering pada prototipe tahap awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks aproksimasi memuat tiga tingkat: disederhanakan (0), serupa/analog (1), dan identik dengan produksi (2) untuk tiap atribut fisik komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai atribut yang memengaruhi Q_u dengan tingkat 2. 2. Atribut yang memengaruhi konteks sekunder diberi tingkat 1. 3. Seluruh atribut lain diberi tingkat 0 dan dibuat dengan proses tercepat (mis. kayu, karton, atau cetak 3D cepat).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji jangkauan jari ke tuas rem sepeda, geometri luar tuas dan titik poros diberi tingkat 2, kekuatan logam diberi tingkat 0 (cukup cetak PLA tipis), dan warna/cat diberi tingkat 0. Latihan: susun matriks aproksimasi untuk uji aliran udara kipas pendingin mini.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan material pengganti tidak boleh menyesatkan interpretasi dinamika atau keselamatan uji.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2A ke Bab 3 (Fidelitas Prototipe); merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat permukaan halus dan cat mengilap pada model yang sebenarnya hanya dipakai untuk menguji kekuatan geser pin.</p>
  </details>
  <details>
  <summary><h3>C. Langkah 3: Menyusun Rencana Uji Eksperimental dan Daftar Alat Ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rancangan prosedur uji yang dapat diulang di bengkel sebelum prototipe dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun lembar rencana uji prototipe yang memuat urutan pembebanan, instrumen ukur, resolusi alat, dan pencatatan data.</p>
  <h4>Poin bahasan</h4><p>Struktur lembar rencana uji (ID uji, tanggal, sampel, setup penumpu, tahapan beban, parameter diukur, kriteria lulus/gagal); pengecekan ketersediaan dan kalibrasi dasar alat ukur (neraca pegas, mikrometer, dial indicator, termokopel); alur penandaan anomali.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi alat ukur (r_a) harus memadai terhadap ambang toleransi atau lendutan target (Δ_t); pedoman praktis bengkel adalah r_a ≤ Δ_t / 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan kondisi batas penumpu dan titik aplikasi gaya. 2. Tetapkan urutan pembebanan bertahap (mis. 25%, 50%, 75%, 100% beban target). 3. Periksa ketersediaan r_a ≤ Δ_t / 10. 4. Siapkan lembar catat foto dan pengamatan kualitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batas lendutan ujung braket adalah Δ_t = 2,0 mm, dial indicator dengan resolusi r_a = 0,01 mm (jauh di bawah 2,0/10 = 0,20 mm) sangat memadai, sedangkan penggaris baja 1 mm tidak memadai. Latihan: lengkapi lembar rencana uji tarik gagang botol portabel 50 N.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan protokol kalibrasi laboratorium terakreditasi ISO/IEC 17025 untuk sertifikasi Buku 67.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Bab 12 (Replikasi Kondisi Pakai) dan Bab 15 (Keamanan Uji); merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menentukan kriteria lulus/gagal setelah melihat hasil pengukuran prototipe (bias konfirmasi).</p>
  </details>
  <details>
  <summary><h3>D. Langkah 4: Membuat Jadwal Pengadaan, Fabrikasi, dan Titik Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada manajemen waktu siklus dari berkas CAD hingga tinjauan hasil uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun jadwal garis waktu prototipe yang memisahkan waktu desain, waktu tunggu material/jasa, waktu fabrikasi, waktu uji, dan waktu analisis.</p>
  <h4>Poin bahasan</h4><p>Komponen waktu siklus (lead time): persiapan CAD/CAM, antrean mesin, fabrikasi/cetak, pascaproses (pembersihan support, curing, deburing), pengujian, dan evaluasi; identifikasi jalur kritis; penetapan tanggal tinjauan keputusan go/no-go.</p>
  <h4>Definisi &amp; notasi</h4><p>Total waktu putaran prototipe T_siklus = t_desain + t_tunggu + t_buat + t_pasca + t_uji + t_analisis (dalam jam atau hari kerja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun bagan Gantt sederhana dengan blok penyangga 20% pada t_buat dan t_tunggu untuk mengantisipasi kegagalan cetak pertama (warping/delaminasi) atau keterlambatan pengiriman bahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah prototipe rangka alumunium profil dengan braket PLA memerlukan t_desain = 4 jam, t_tunggu = 1 hari, t_buat = 6 jam cetak + 2 jam perakitan, t_pasca = 1 jam, t_uji = 2 jam, t_analisis = 1 jam; total sekitar 2,5 hari kerja (dengan buffer 20% menjadi 3 hari kerja). Latihan: hitung T_siklus jika komponen dikirim ke jasa CNC luar dengan t_tunggu 5 hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek skala korporat dengan metode Earned Value Management.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan Bab 5 (Siklus Build-Test-Refine) dan Bab 14 (Ekonomi Iterasi); merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu pascaproses (penghilangan support, pengeringan lem, atau curing resin SLA) saat menjanjikan jadwal demo.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan Lembar Rencana Prototipe Satu Halaman (Prototype Plan Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada instrumen dokumentasi ringkas agar seluruh tim menyepakati tujuan sebelum memotong bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengisi lembar rencana prototipe satu halaman untuk menyelaraskan perancang, teknisi bengkel, dan pemilik produk.</p>
  <h4>Poin bahasan</h4><p>Elemen wajib lembar satu halaman: nama proyek dan nomor putaran, hipotesis/Q_u, sketsa atau tautan CAD versi terkunci, media dan spesifikasi material, daftar alat ukur, prosedur keselamatan, anggaran dan T_siklus, serta tanda tangan persetujuan mulai.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas versi prototipe mengikuti format kode baku: [Proyek]-P[Putaran]-[Varian]-[Tipe], mis. GGT-P02-A-WL (Gagang Tangan, Putaran 2, Varian A, Works-Like).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kunci berkas CAD sebelum mengisi lembar rencana. 2. Cantumkan batas biaya dan jam mesin maksimum. 3. Pastikan semua anggota tim meninjau bagian keselamatan uji sebelum cetak atau permesinan dimulai. 4. Arsipkan lembar rencana bersama foto hasil di folder proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Kode GGT-P01-B-LL menandakan gagang tangan putaran pertama, varian B, tipe looks-like berbahan busa XPS untuk uji ergonomi. Latihan: rancang templat lembar rencana satu halaman untuk proyek dudukan lampu meja lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem PLM (Product Lifecycle Management) perusahaan berskala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pengarsipan di Bab 16; merujuk pada Ulrich dkk. (2020) Bab 14 dan Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membuat dua prototipe dengan revisi CAD sedikit berbeda tanpa mencatat nomor versi sehingga hasil uji tertukar.</p>
  </details>
  <details>
  <summary><h3>F. Menghindari Perencanaan Berlebihan (Analysis Paralysis) pada Putaran Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keseimbangan antara disiplin rencana dan kecepatan pembelajaran fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan rencana ringkas 15 menit pada prototipe berbiaya sangat rendah tanpa mengorbankan ketertelusuran.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi rencana ringan (mock-up kertas/busa di bawah Rp100.000) versus rencana formal (prototipe logam atau uji beban di atas 100 N); kapan boleh melangkah cepat ke meja potong; aturan pencatatan minimum berupa satu foto dan tiga kalimat simpulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio waktu perencanaan terhadap waktu eksekusi r_p = t_rencana / T_siklus; pedoman praktis adalah r_p ≤ 0,15 untuk prototipe eksploratori cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika biaya bahan < Rp100.000 dan tidak ada bahaya keselamatan mekanis/listrik, cukup tulis tiga hal di papan tulis bengkel: (1) Q_u, (2) cara uji, (3) kriteria lulus; lalu langsung buat. Untuk uji beban atau permesinan logam, wajib gunakan lembar lengkap Bab 2E.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memotong siluet karton pegangan gergaji tangan (T_siklus = 20 menit), cukup 3 menit perencanaan (r_p = 0,15). Tidak perlu menulis dokumen lima halaman. Latihan: tentukan apakah empat skenario uji berikut cukup memakai rencana ringan atau wajib rencana formal.</p>
  <h4>Batas Cakupan</h4><p>Rencana ringan tidak boleh dijadikan alasan mengabaikan alat pelindung diri (APD) atau pencatatan hasil.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Bab 2 dan mengantar ke pemilihan media fisik di Bab 3; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan dua minggu rapat perencanaan hanya untuk menyetujui pemotongan model busa senilai Rp30.000.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fidelitas Prototipe dan Klasifikasi Media Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas spektrum media fisik mulai dari karton, busa, kayu, cetak 3D polimer, hingga permesinan logam CNC serta karakteristik dimensi, waktu, dan biayanya.</p>
  <details>
  <summary><h3>A. Skala Fidelitas Rendah: Karton, Kertas, dan Tanah Liat Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada eksplorasi proporsi, tata letak, dan jangkauan gerak dalam hitungan menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan media fidelitas rendah untuk menguji ergonomi dasar, volume ruang, dan urutan perakitan kasar.</p>
  <h4>Poin bahasan</h4><p>Bahan murah: karton bergelombang, duplex, papan busa (foam board), plastisin/clay industri; teknik pemotongan, pengeleman cepat (lem tembak), dan pemberian garis skala 1:1; keterbatasan kekuatan struktural dan sensitivitas kelembapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi pemotongan tangan (T_tangan) pada karton umumnya ±1,0 mm hingga ±2,0 mm; kerapatan karton bergelombang berkisar 0,10 hingga 0,25 g/cm³.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cetak pola datar 2D skala 1:1 dari CAD di atas kertas A4/A3. 2. Tempel pada karton dengan lem semprot tipis. 3. Potong sepanjang garis luar dengan penggaris baja. 4. Rakit rusuk pengaku silang bila diperlukan untuk mempertahankan bentuk sementara.</p>
  <h4>Contoh &amp; latihan</h4><p>Penataan ulang posisi tombol panel mesin kopi dengan kotak karton 180 × 120 × 200 mm diselesaikan dalam 25 menit dan segera mengungkap bahwa tangan kiri pengguna terhalang corong uap. Latihan: buat rancangan jaring-jaring karton untuk kotak pelindung sensor suhu 80 × 50 × 40 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat dipakai untuk menguji kekuatan sambungan sekrup, getaran, atau suhu di atas 50 °C.</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap pertama spektrum fidelitas sebelum busa di Bab 3B; merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mock-up karton terlalu 'tidak profesional' sehingga langsung mencetak 3D selama 8 jam untuk memeriksa ukuran luar.</p>
  </details>
  <details>
  <summary><h3>B. Model Busa Polistirena (XPS/EPS) dan Busa Poliuretan (PU Tooling Board)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembentukan kontur 3D ergonomis bervolume penuh secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih jenis busa yang tepat (EPS, XPS, atau PU) untuk membentuk prototipe kontur tangan atau bodi mesin dengan alat potong bengkel.</p>
  <h4>Poin bahasan</h4><p>Perbedaan EPS (butiran kasar), XPS (sel tertutup, mudah diamplas halus), dan PU tooling board (kepadatan tinggi, kompatibel CNC); pemotongan dengan kawat panas (hot-wire) versus gergaji tangan dan amplas bertingkat; ventilasi kerja saat memotong busa.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kepadatan tipikal: EPS 15–30 kg/m³; XPS 28–45 kg/m³; PU tooling board 240–720 kg/m³.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tempelkan tampak atas dan tampak samping 1:1 pada balok busa. 2. Potong kontur luar bertahap. 3. Bentuk radius ergonomis dengan kikir busa dan amplas grit 80 → 180 → 320. 4. Lapis tipis cat dasar akrilik (tanpa pelarut keras yang melarutkan XPS) jika ingin tampilan rapi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gagang bor nirkabel dibuat dari balok XPS 40 kg/m³ (volume sekitar 220 cm³, massa hanya 8,8 g); perhatikan bahwa karena sangat ringan, peneliti harus menempel pemberat pasir/timbal di bagian dalam jika ingin meniru massa kerja 1,2 kg. Latihan: hitung massa balok PU 480 kg/m³ untuk volume 220 cm³.</p>
  <h4>Batas Cakupan</h4><p>Hindari pemakaian cat semprot berbasis aseton/thinner langsung pada busa XPS/EPS karena menyebabkan pelarutan cepat; wajib ventilasi baik saat menggunakan kawat panas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3A ke media ergonomi Bab 11; merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kelelahan tangan dari model busa seberat 9 g tanpa menambahkan pemberat mendekati massa produk asli.</p>
  </details>
  <details>
  <summary><h3>C. Prototipe Kayu, Akrilik Potong Laser, dan Pipa PVC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembuatan rig uji fungsional kaku berbiaya rendah untuk komponen datar atau rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang konstruksi cepat berbahan kayu lapis (plywood), MDF, akrilik potong laser, dan pipa PVC untuk pengujian kinematika atau tata letak beban ringan.</p>
  <h4>Poin bahasan</h4><p>Keunggulan potong laser akrilik/MDF (toleransi ±0,1 mm sampai ±0,3 mm); konstruksi rangka tab-and-slot; sambungan baut sementara pada plywood; batas retak getas akrilik pada konsentrasi tegangan lubang baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus elastisitas perkiraan: plywood ≈ 7–10 GPa, MDF ≈ 2–4 GPa, akrilik (PMMA) ≈ 2,8–3,2 GPa; jarak minimum tepi lubang baut ke sisi akrilik ≥ 2 × diameter baut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dekomposisi geometri 3D menjadi pelat datar 2D yang saling mengunci (slot-and-tab). 2. Tambahkan clearance sambungan 0,1–0,2 mm (menyesuaikan kerf laser). 3. Rakit dengan baut/mur standar atau lem kayu. 4. Beri penguat sudut (gusset) untuk mencegah goyangan lateral.</p>
  <h4>Contoh &amp; latihan</h4><p>Mekanisme engkol-torak uji cepat dari akrilik tebal 5 mm potong laser dapat dibuat dalam 30 menit dengan toleransi celah poros ±0,15 mm, cukup untuk memeriksa titik mati dan gangguan gerak sebelum mencetak logam. Latihan: rancang sambungan sudut gusset pelat akrilik untuk menahan gaya 30 N.</p>
  <h4>Batas Cakupan</h4><p>Pemotongan laser PVC dilarang keras karena melepaskan gas hidrogen klorida (HCl) yang beracun dan korosif terhadap mesin dan saluran napas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan cepat menuju media cetak 3D (Bab 3D) dan rig uji bengkel (Bab 12); merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memotong PVC dengan laser cutter atau mengencangkan baut baja terlalu kuat pada pelat akrilik tanpa ring lebar hingga retak.</p>
  </details>
  <details>
  <summary><h3>D. Prototipe Cetak 3D Polimer (Pengantar Posisi dalam Spektrum Fidelitas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi manufaktur aditif di antara mock-up lunak dan logam CNC sebelum rincian proses dibahas di Bab 7–10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memosisikan cetak 3D secara tepat dalam hierarki fidelitas untuk geometri kompleks, rongga internal, dan iterasi cepat.</p>
  <h4>Poin bahasan</h4><p>Kelebihan utama cetak 3D: tidak perlu perkakas khusus (tooling-free), geometri berongga dan saluran dalam, kemudahan revisi digital; keterbatasan utama: anisotropi antar-lapisan, kekasaran permukaan bertingkat (stair-stepping), dan creep termal polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi dimensi umum cetak 3D meja (FDM): ±0,20 mm hingga ±0,50 mm (atau ±0,5% pada ukuran > 50 mm); ketebalan lapisan (t_layer) tipikal 0,10 mm sampai 0,30 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cetak 3D ketika geometri tidak mudah dibuat dengan potong laser/bubut sederhana, jumlah unit ≤ 5, dan beban uji masih dalam batas aman polimer yang diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah manifold udara bercabang tiga dengan sudut 35°, cetak 3D FDM berbahan PETG memakan waktu sekitar 4 jam dengan biaya bahan Rp25.000, dibanding permesinan CNC multi-sumbu yang memakan waktu berhari-hari. Latihan: identifikasi tiga fitur desain yang sulit dimesin tetapi mudah dicetak 3D.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai taksonomi ISO/ASTM 52900:2021, parameter cetak FDM, SLA/SLS, dan kekuatan anisotropi dibahas di Bab 7–10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C dengan Bab 7–10; merujuk pada Gibson dkk. (2021) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kekuatan komponen cetak 3D identik dengan komponen cetakan injeksi berbahan polimer yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Prototipe Permesinan Konvensional/CNC dan Komponen Logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan produk wajib beralih ke logam bubut, frais, atau pelat tekuk (sheet metal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan titik peralihan dari polimer cetak 3D ke prototipe logam berdasarkan tuntutan kekakuan, suhu, gesekan, atau toleransi suaian presisi.</p>
  <h4>Poin bahasan</h4><p>Kemampuan permesinan CNC (toleransi ±0,02 mm sampai ±0,10 mm pada logam); penggunaan aluminium 6061-T6 sebagai bahan prototipe serbaguna; pemanfaatan tekuk pelat logam untuk boks dan braket; perbandingan waktu tunggu dan biaya setup mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus elastisitas aluminium 6061-T6 (E = 69 GPa) sekitar 23 kali lebih besar daripada PLA (E ≈ 3,0 GPa); kekuatan luluh tipikal Al 6061-T6 adalah σ_y ≈ 276 MPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah lendutan, suhu (> 60 °C), atau toleransi suaian bantalan (< ±0,05 mm) melampaui batas polimer. 2. Gunakan bagian logam standar (poros, bantalan, baut) yang dikombinasikan dengan braket CNC sederhana. 3. Hindari radius dalam tajam yang menyulitkan pisau frais (beri radius ≥ 2–3 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lengan kantilever 180 mm (b = 25 mm, h = 15 mm) di bawah beban F = 120 N, PLA (XY) melendut 11,059 mm, sedangkan Al 6061-T6 hanya melendut 0,481 mm (faktor keamanan luluh SF = 11,98). Latihan: sebutkan dua alasan mengapa poros transmisi cepat tidak boleh diuji pada kecepatan nominal menggunakan bahan PLA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman G-code atau optimasi parameter potong bubut/frais secara rinci (ranah manufaktur/DFM Buku 64).</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap puncak fidelitas material sebelum studi kasus logam di Bab 18; merujuk pada Ullman (2018) Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memesan komponen CNC logam penuh sebelum tata letak lubang dan panjang lengan divalidasi dengan mock-up atau cetak 3D.</p>
  </details>
  <details>
  <summary><h3>F. Pemanfaatan Komponen Komersial Siap Pakai (COTS) untuk Mempercepat Prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi hibrida menggabungkan bagian cetak/CNC dengan suku cadang standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi subsistem standar yang lebih cepat dan akurat dibeli siap pakai (COTS) dibanding dibuat sendiri.</p>
  <h4>Poin bahasan</h4><p>Contoh COTS mekanikal: bantalan bola, poros linear, pegas tekan/tarik, engsel, profil aluminium ekstrusi, mur sisip (heat-set insert), dan motor/aktuator uji; keuntungan keandalan karakteristik terdata; strategi membuat adaptor penghubung saja.</p>
  <h4>Definisi &amp; notasi</h4><p>COTS (Commercial Off-The-Shelf) adalah komponen standar katalog produsen yang karakteristik dimensi, beban, dan materialnya telah dipublikasikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi desain menjadi fitur unik (buat sendiri) dan fungsi standar seperti rotasi/pengikatan/aktuasi (gunakan COTS). 2. Rancang dudukan adaptor dengan kelonggaran penyetelan (slot oval) bila toleransi cetak 3D kasar. 3. Dokumentasikan kode suku cadang COTS sejak putaran awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Daripada mencetak 3D roda gigi dan poros dari PLA untuk menguji mekanisme penjepit meja, gunakan batang ulir M10 dan mur baja standar berbiaya Rp15.000 sehingga gaya jepit dan gesekan realistis segera teruji. Latihan: susun daftar empat komponen COTS untuk prototipe alat press kaleng manual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen rantai pasok produksi massal atau negosiasi vendor kontrak tahunan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh pilihan media Bab 3 dan mendukung siklus cepat Bab 5; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu 6 jam mendesain dan mencetak ulir plastik tipis yang cepat aus alih-alih memasang mur baja standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Prototipe Tampak (Looks-Like) versus Prototipe Kerja (Works-Like)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan pengujian persepsi visual/ergonomi dari pengujian mekanika/kinerja agar masing-masing prototipe tetap sederhana, murah, dan tidak saling membebani.</p>
  <details>
  <summary><h3>A. Karakteristik dan Kapan Membangun Prototipe Tampak (Looks-Like)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengujian estetika, identitas produk, keterbacaan kontrol, dan penerimaan visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan spesifikasi minimum prototipe tampak untuk evaluasi pengguna, klien, atau pameran konsep awal.</p>
  <h4>Poin bahasan</h4><p>Atribut yang ditiru penuh: proporsi luar, tekstur permukaan, warna, tipografi label, serta posisi visual elemen antarmuka; atribut yang dikosongkan/disederhanakan: mesin dalam, rangkaian elektronik, ketahanan panas/beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe tampak (LL) memprioritaskan fidelitas permukaan (f_permukaan ≈ 0,8–1,0) dengan fidelitas fungsi mekanis rendah (f_fungsi ≈ 0,0–0,2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan audiens (calon pengguna, pembeli, atau tim desain industri). 2. Pilih media mudah diselesaikan rapi (resin SLA, busa PU dicat, atau cetak FDM didempul dan diamplas). 3. Beri pemberat internal opsional jika produk harus dipegang. 4. Pasang label peringatan 'MODEL TAMPILAN - JANGAN DIBEBANI'.</p>
  <h4>Contoh &amp; latihan</h4><p>Prototipe LL pemurni udara meja dibuat dari cangkang SLA dicat doff putih dengan kisi udara presisi tanpa motor kipas, memungkinkan pengujian penerimaan bentuk di ruang tamu selama satu hari. Latihan: sebutkan dua kesalahan jika audiens menguji model LL tanpa penjelasan batasan fungsi.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk mengambil kesimpulan kebisingan kipas, laju aliran udara, maupun ketahanan jatuh.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan Bab 4B dan diterapkan kembali pada Bab 11; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan biaya tinggi membuat cangkang sangat mengilap lalu membongkarnya berulang kali karena mekanisme dalam belum pas.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik dan Kapan Membangun Prototipe Kerja (Works-Like)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengujian prinsip fisika, gaya, gerak, termal, dan keandalan fungsi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rig atau prototipe kerja berfidelitas mekanis tinggi tanpa mempedulikan keindahan cangkang luar.</p>
  <h4>Poin bahasan</h4><p>Atribut yang ditiru penuh: kinematika, kekuatan tumpuan, torsi, aliran fluida, celah kerja; bentuk luar boleh berupa papan uji terbuka ('breadboard mekanikal') sehingga mudah diakses dan diukur sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe kerja (WL) memprioritaskan fidelitas fungsi (f_fungsi ≈ 0,8–1,0) dengan fidelitas estetika rendah (f_permukaan ≈ 0,1–0,3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang seluruh komponen fungsional pada pelat dasar berlubang (optical breadboard atau pelat aluminium/plywood bergrid). 2. Sisakan ruang aman bagi sensor gaya, dial indicator, dan kamera gerak lambat. 3. Pastikan sambungan mudah dibongkar-pasang untuk penyetelan parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Mekanisme pengunci tutup panci tekan diuji di atas pelat baja terbuka dengan pegas terkalibrasi dan pengukur tekanan manometer (WL), tanpa gagang ergonomis atau bodi melengkung. Latihan: identifikasi fitur luar apa saja yang boleh dihilangkan dari prototipe WL mesin jahit mini.</p>
  <h4>Batas Cakupan</h4><p>Model WL yang terbuka dan memiliki titik jepit wajib dilengkapi penjagaan sementara saat diuji (lihat Bab 15).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4A dan menjadi dasar perancangan rig uji Bab 12; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan mekanisme WL di dalam casing tertutup sehingga tim tidak dapat melihat bagian mana yang macet atau melendut.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Dua Jalur Paralel: Sinkronisasi Antarmuka LL dan WL</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada teknik menjaga agar desain luar dan mekanisme dalam tetap cocok saat disatukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan amplop ruang (space envelope) dan titik jangkar bersama antara tim LL dan tim WL.</p>
  <h4>Poin bahasan</h4><p>Konsep batas ruang 3D (bounding volume/keep-out zone); penetapan datum koordinat bersama (mis. pusat poros utama); penentuan titik keluar kabel, ventilasi, dan posisi tombol; pertemuan tinjauan antarmuka mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplop ruang bersih V_ers = V_total − V_dinding − V_clearance; untuk komponen bergerak, tambahkan kelonggaran aman minimal c_din ≥ 2,0 mm terhadap dinding cangkang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bekukan satu berkas kerangka referensi CAD (skeleton/master layout). 2. Tetapkan zona larangan masuk (keep-out zone) bagi mekanisme WL. 3. Periksa setiap revisi kedua jalur menggunakan pemeriksaan interferensi (interference check) sebelum menggabungkan menjadi prototipe terpadu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika motor DC untuk WL memanjang 12 mm pada revisi ke-2 akibat kebutuhan torsi lebih tinggi, perubahan itu langsung melanggar amplop ruang bodi LL yang dirancang 8 mm lebih pendek. Koordinasi datum bersama mencegah cetak ulang bodi secara mendadak. Latihan: tetapkan tiga datum bersama untuk proyek bor tangan baterai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen CAD tingkat lanjut (top-down PDM enterprise).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A–4B ke integrasi terpadu di Bab 4D; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan desainer estetika dan insinyur mekanik bekerja dalam dua berkas CAD terpisah tanpa datum bersama.</p>
  </details>
  <details>
  <summary><h3>D. Transisi ke Prototipe Gabungan (Looks-Like and Works-Like / Alpha Prototype)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggabungan kedua jalur menjadi prototipe utuh pertama setelah risiko kritis teratasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar kesiapan penggabungan (integration readiness checklist) dari LL + WL menjadi prototipe Alpha.</p>
  <h4>Poin bahasan</h4><p>Syarat penggabungan: fungsi kritis WL sudah stabil, umpan balik ergonomi LL sudah ditampung, interferensi CAD nol; fokus uji pada prototipe Alpha (perakitan nyata, panas terkurung, kebisingan dalam cangkang, kemudahan servis); pembatasan jumlah unit Alpha (1–3 unit).</p>
  <h4>Definisi &amp; notasi</h4><p>Prototipe Alpha (P_α) adalah prototipe menyeluruh pertama yang menyatukan f_fungsi tinggi dan f_permukaan representatif dalam satu amplop akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi daftar cek kesiapan LL dan WL. 2. Lakukan uji rakit kering (dry-fit) tanpa lem/pengencangan akhir. 3. Catat seluruh kesulitan akses obeng atau kabel terjepit. 4. Jalankan uji fungsi terpadu pada kondisi operasi normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggiling kopi elektrik, versi Alpha menyatukan motor dan mata giling yang sudah teruji di rig kayu (WL) ke dalam bodi cetak 3D halus (LL). Uji Alpha mengungkap suhu motor naik 14 °C lebih tinggi saat tertutup cangkang dibanding di udara terbuka. Latihan: tulis empat item cek kesiapan Alpha untuk blender portabel.</p>
  <h4>Batas Cakupan</h4><p>Prototipe Alpha belum tentu dibuat dengan perkakas produksi akhir (cetakan injeksi); verifikasi proses massal dibahas di Buku 64 dan Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari prototipe terfokus menuju pengujian menyeluruh dan transisi Buku 67 (Bab 17); merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke prototipe Alpha terlalu dini saat motor dan transmisi WL masih sering macet atau berubah ukuran.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Pemilihan Tipe Prototipe Berdasarkan Pertanyaan Utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada panduan keputusan cepat memilih LL, WL, gabungan, atau analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan jenis prototipe yang paling hemat biaya dengan merujuk pada matriks pertanyaan-media.</p>
  <h4>Poin bahasan</h4><p>Empat kuadran keputusan: (1) Risiko rendah + teoretis → Analitis; (2) Risiko ergonomi/visual → LL; (3) Risiko mekanis/kinematika → WL; (4) Risiko interaksi sistem → Alpha; penyesuaian terhadap keterbatasan anggaran dan waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor efisiensi pembelajaran E_L = (Jumlah Q_u terjawab) / (Biaya × Waktu siklus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan tiga Q_u terpenting minggu ini. 2. Petakan tiap Q_u ke kuadran yang paling sempit. 3. Hindari menggabungkan Q_u dari kuadran LL dan WL ke satu unit jika biaya pembuatan melompat lebih dari 3 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim memiliki Rp150.000 untuk menguji gagang pintu baru: 1 model busa LL (Rp25.000, 1 jam) menjawab 2 pertanyaan ergonomi, dan 1 rig pegas-kait WL (Rp75.000, 3 jam) menjawab 2 pertanyaan torsi buka. Efisiensi keduanya jauh lebih tinggi daripada mencetak 1 unit mahal Rp150.000 yang tidak kuat menahan torsi. Latihan: petakan empat pertanyaan uji gembok sepeda ke matriks LL/WL/Alpha/Analitis.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan simulasi komputasi CFD/FEA kompleks sebagai alternatif utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1B, Bab 1C, dan Bab 4A–4D; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu model gabungan untuk proyek yang sebenarnya belum melewati validasi konsep dasar.</p>
  </details>
  <details>
  <summary><h3>F. Bias Penilaian Pengguna Saat Memegang Model LL vs WL</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mitigasi salah tafsir ketika pengguna awam diminta mengevaluasi prototipe belum lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun pengantar uji dan pertanyaan wawancara yang menghindari bias 'warna/permukaan' atau bias 'tampilan kasar'.</p>
  <h4>Poin bahasan</h4><p>Efek halo pada model LL rapi (pengguna cenderung menganggap kualitas teknisnya pasti bagus); efek negatif pada model WL kasar (pengguna mengkritik kabel berantakan bukan mekanismenya); protokol briefing netral dan pemisahan tugas pengamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pengganggu penilaian (confounding factor) terjadi bila responden mengomentari dimensi di luar D_t yang sedang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jelaskan secara eksplisit bagian mana yang 'pura-pura' dan bagian mana yang 'nyata'. 2. Gunakan warna netral (abu-abu matte) untuk uji bentuk agar warna tidak mendominasi penilaian. 3. Catat reaksi spontan terlebih dahulu sebelum pertanyaan tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji prototipe pegangan alat medis warna merah menyala, tiga dari lima responden berkomentar soal warna alih-alih posisi tombol jempol. Mengganti cat ke abu-abu netral mengembalikan fokus umpan balik ke ergonomi tombol. Latihan: tulis skrip briefing 3 kalimat untuk uji pegangan WL terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik statistik kuesioner psikometri atau desain eksperimen sosial lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 4 ke uji pakai oleh bukan perancang di Bab 11; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pengguna menilai kekuatan atau daya tahan sebuah produk dari kehalusan cat model busa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Siklus Build-Test-Refine dan Manajemen Pertanyaan Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas disiplin eksekusi iterasi cepat agar setiap putaran menghasilkan keputusan rekayasa yang tegas dan terukur.</p>
  <details>
  <summary><h3>A. Anatomi Satu Putaran Siklus Build-Test-Refine</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada lima sub-tahap operasional dalam setiap putaran iterasi prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan satu putaran penuh dari hipotesis hingga perubahan desain tanpa melewatkan tahap evaluasi akar masalah.</p>
  <h4>Poin bahasan</h4><p>Tahap Build (fabrikasi sesuai rencana minimum); tahap Test (uji sesuai protokol terukur); tahap Observe & Record (catat angka, suara, bau, deformasi, foto); tahap Diagnose (cari akar penyebab, bukan gejala); tahap Refine (ubah hanya variabel yang didukung bukti).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu putaran iterasi (k) dinyatakan selesai hanya jika keluaran berupa keputusan tercatat K_k ∈ {Lanjut, Perbaiki, Ganti Konsep, Hentikan}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan hasil uji dibandingkan langsung terhadap A_c. 2. Gunakan aturan 'satu perubahan utama per sub-putaran' pada diagnosis mekanis. 3. Perbarui nomor versi CAD sebelum membangun putaran k + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada putaran ke-1 klip pengunci kabel, klip patah di pangkal pada beban 15 N (target 30 N). Diagnosis menunjukkan konsentrasi tegangan pada sudut siku tajam (R = 0 mm). Revisi putaran ke-2 menambah fillet R = 2,5 mm dan tebal pangkal dari 2 mm ke 3 mm; hasil uji naik ke 38 N (Lanjut). Latihan: gambarkan diagram alur satu putaran untuk masalah tutup botol bocor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi perangkat lunak Agile/Scrum secara umum di luar konteks perangkat keras mekanikal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perencanaan Bab 2 dan menjadi ritme kerja utama hingga studi kasus Bab 18; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengubah lima dimensi sekaligus pada revisi berikutnya sehingga tim tidak tahu perubahan mana yang benar-benar memperbaiki masalah.</p>
  </details>
  <details>
  <summary><h3>B. Menulis Log Iterasi dan Matriks Keputusan Ubah atau Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencatatan objektif agar keputusan desain tidak bergantung pada ingatan semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memelihara tabel log iterasi yang melacak parameter berubah, nilai ukur sebelum/sesudah, dan alasan teknis keputusan.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib log iterasi: ID putaran, tanggal, hipotesis/Q_u, perubahan utama terhadap versi sebelumnya, hasil kuantitatif, hasil kualitatif, keputusan (Ubah/Lanjut/Hentikan), dan tautan foto/data; pemanfaatan aturan gerbang lulus (pass/fail gate).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin pencapaian kinerja M_p = (Nilai_ukur − A_c) / |A_c| × 100% (untuk kriteria 'lebih besar lebih baik', balik tanda untuk kriteria 'maksimum').</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rekam nilai sebelum pengujian di kolom target. 2. Hitung M_p segera setelah uji selesai. 3. Jika M_p ≥ +15% pada prototipe WL, catat status memuaskan dengan margin aman. 4. Jika M_p negatif atau tipis (< +5%), wajib lakukan iterasi perbaikan atau perkuat struktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target kekuatan tarik klip A_c = 30 N dan uji putaran ke-2 menghasilkan 38 N, maka M_p = (38 − 30)/30 × 100% = +26,7% (Lanjut). Bila putaran ke-1 hanya 15 N, M_p = −50,0% (Ubah). Latihan: hitung M_p untuk target lendutan maksimum 2,0 mm jika hasil ukur adalah 1,6 mm dan 2,3 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis variansi statistik (ANOVA) atau kapabilitas proses Cpk.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar arsip profesional di Bab 16; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'lebih baik dari sebelumnya' tanpa mencatat angka ukur dan batas penerimaan awal.</p>
  </details>
  <details>
  <summary><h3>C. Konvergensi Desain: Kapan Harus Berhenti Melakukan Iterasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengenalan titik imbal balik menurun (diminishing returns) agar proyek tidak terjebak iterasi tanpa ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan kriteria berhenti berbasis pemenuhan spesifikasi, margin aman, dan nilai informasi tambahan.</p>
  <h4>Poin bahasan</h4><p>Tanda konvergensi (perubahan antar-putaran makin kecil, margin M_p terpenuhi); risiko 'scope creep' atau perfeksionisme prematur; pemisahan antara perbaikan wajib (blocker fungsional/keselamatan) dan perbaikan kosmetik untuk versi berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan marjinal ΔM_k = M_{p,k} − M_{p,k−1}; jika seluruh Q_u kritis terpenuhi dan ΔM_k < 2% pada dua putaran berturut-turut, proyeksi iterasi lanjutan umumnya tidak efisien.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah semua kriteria wajib (must-have) sudah lulus. 2. Evaluasi apakah iterasi tambahan akan mengubah keputusan arsitektur besar atau hanya memoles detail kecil. 3. Jika hanya memoles detail yang bisa diselesaikan di CAD akhir, hentikan putaran prototipe dan pindah ke V&V Buku 67.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika putaran ke-3 menghasilkan gaya tekan tombol 12,1 N dan putaran ke-4 menghasilkan 12,0 N (target 10–14 N), perbaikan lanjutan sebesar 0,1 N membuang waktu 2 hari tanpa manfaat nyata bagi pengguna. Latihan: susun tiga syarat berhenti untuk proyek mekanisme engsel laptop.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berhenti tetap mengharuskan tidak ada bahaya keselamatan tersisa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5B ke Bab 14 (Ekonomi Iterasi) dan Bab 17 (Transisi Buku 67); merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah putaran ke-7 dan ke-8 hanya untuk mengejar kesempurnaan estetika minor sambil melewati tenggat waktu.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Variabel dan Uji A/B Cepat pada Fitur Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan langsung dua varian yang hanya berbeda pada satu parameter geometri atau material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji banding A/B cepat untuk memutuskan dua opsi desain tanpa menebak-nebak.</p>
  <h4>Poin bahasan</h4><p>Prinsip ceteris paribus dalam pengujian bengkel; menjaga kondisi cetak/permesinan, penumpu, dan operator identik antara A dan B; contoh pasangan A/B: tebal dinding 2 vs 3 mm, sudut kemiringan 15° vs 25°, dua pola infill berbeda; penilaian buta (blind test) untuk uji ergonomi.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih relatif perbandingan B terhadap A: Δ_BA = (X_B − X_A) / X_A × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang dan cetak/buat A dan B dalam satu batch agar kelembapan bahan dan suhu ruang identik. 2. Acak urutan pengujian (A dulu lalu B pada setengah sampel/responden, sebaliknya pada sisanya) untuk mencegah efek lelah atau belajar. 3. Catat selisih Δ_BA dan pilih pemenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua varian pola grip gagang (A: polos matte, B: beralur 1 mm) dicetak bersama dari satu gulungan filamen PETG. Saat diuji tarik dengan tangan basah oleh 4 teknisi secara acak, gaya selip rata-rata A adalah 42 N dan B adalah 61 N (Δ_BA = +45,2%). Latihan: rancang uji A/B untuk memilih dua jenis pegas katup.</p>
  <h4>Batas Cakupan</h4><p>Uji A/B sederhana bersifat komparatif cepat; tidak menggantikan rancangan faktorial penuh untuk pemodelan interaksi multi-faktor.</p>
  <h4>Keterkaitan</h4><p>Mendukung Bab 5A dan persiapan jumlah sampel di Bab 13; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencetak varian A dengan filamen lama yang lembap dan varian B dengan filamen baru kering, lalu mengira perbedaan kekuatan semata karena geometri.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Menguji Semua Hal Sekaligus dalam Satu Prototipe Mahal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada diagnosis risiko kegagalan berantai (cascading failure) akibat penggabungan terlalu banyak variabel belum teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurai rencana uji tunggal yang terlalu besar menjadi dua atau tiga uji paralel yang lebih murah dan cepat.</p>
  <h4>Poin bahasan</h4><p>Analisis penyebab gagal mendiagnosis saat 5 fitur baru digabung; biaya terbuang jika satu cacat cetak kecil merusak prototipe besar bernilai ratusan ribu; taktik pemotongan parsial (partial-part printing) untuk menguji fitur kritis saja (mis. hanya lubang ulir atau engsel).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan parsial r_hemat = (V_parsial / V_utuh); sering kali volume uji fitur kritis hanya 10%–20% dari volume komponen utuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai area berisiko tinggi (snap-fit, dudukan baut, engsel). 2. Potong (split/crop) model CAD di sekitar fitur tersebut saja. 3. Cetak dan uji potongan kecil itu dalam 30–60 menit. 4. Cetak komponen utuh hanya setelah semua potongan fitur lolos uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutup kotak elektronik besar butuh 14 jam cetak (180 g filamen). Untuk menguji kekencangan 1 klip pengunci snap-fit, tim cukup memotong area 30 × 25 mm di sekitar klip (cetak 18 menit, 6 g filamen, r_hemat = 3,3%). Setelah 3 kali revisi klip dalam 1 jam, tutup utuh dicetak satu kali saja dan langsung pas. Latihan: usulkan dua potongan parsial untuk menguji rangka pompa air.</p>
  <h4>Batas Cakupan</h4><p>Potongan parsial tidak menangkap deformasi lengkung termal (warping) yang terjadi pada bentang panjang utuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1C dan Bab 8 (Strategi Cetak 3D); merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencetak ulang bodi 14 jam sebanyak tiga kali hanya gara-gara celah lubang sekrup meleset 0,3 mm.</p>
  </details>
  <details>
  <summary><h3>F. Iterasi Berbasis Bukti Kegagalan (Fail-Fast and Learn-Fast)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada budaya pengujian yang sengaja mencari titik batas gagal lebih awal dengan biaya terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji batas awal (load-to-failure atau misuse test ringan) untuk menemukan kelemahan struktural secara cepat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gagal di bengkel (informasi berharga, biaya kecil) versus gagal di pelanggan (mahal dan berbahaya); membedakan uji fungsi nominal dengan uji batas; mencatat modus gagal (retak getas, tekuk/buckling, lepas antar-lapisan, aus cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor margin kegagalan pengamatan SF_uji = F_gagal / F_kerja, di mana F_gagal adalah beban puncak pertama saat muncul retak atau deformasi permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji komponen pada area aman tertutup pelindung. 2. Naikkan beban secara bertahap hingga terdengar bunyi retak pertama atau lendutan tak balik. 3. Hentikan uji segera untuk memeriksa lokasi inisiasi retak (analisis fraktur visual). 4. Gunakan lokasi retak sebagai target penebalan lokal, bukan menebalkan seluruh bodi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kait gantungan dinding cetak PLA dirancang menahan F_kerja = 50 N. Pengujian bertahap mencapai patah pada F_gagal = 78 N (SF_uji = 1,56) tepat di belokan siku dalam, membuktikan perlunya fillet dan penguatan rusuk lokal sebelum beralih ke uji lanjutan. Latihan: tentukan tiga modus gagal paling mungkin pada engsel plastik cetak 3D.</p>
  <h4>Batas Cakupan</h4><p>Pengujian destruktif wajib mematuhi prosedur pelindung dan pembatasan energi elastis tersimpan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan mentalitas investigasi untuk Bab 10 (Kekuatan Cetak 3D) dan Bab 16 (Arsip Kegagalan); merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghentikan uji pada beban nominal lalu mengasumsikan komponen memiliki cadangan kekuatan yang besar tanpa tahu seberapa dekat ke titik patah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemilihan Skala dan Kesebangunan Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan konsekuensi fisika ketika ukuran prototipe diperkecil atau diperbesar (skala geometri s), mengacu pada prinsip analisis model dan kesebangunan Pahl, Beitz, Feldhusen, dan Grote (2007) Bab 7.</p>
  <details>
  <summary><h3>A. Hukum Skala Geometri: Panjang, Luas, dan Volume (Square-Cube Law)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengapa massa, luas permukaan, dan kekuatan tidak berubah secara linear saat model diperkecil atau diperbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perubahan luas, volume, massa, dan rasio luas-terhadap-volume ketika faktor skala s diterapkan pada seluruh dimensi panjang.</p>
  <h4>Poin bahasan</h4><p>Definisi faktor skala linear s = L_model / L_produk; skala luas A_model / A_produk = s²; skala volume dan massa m_model / m_produk = s³ (untuk material identik); dampak pada pelepasan panas, kapasitas daya tahan, dan kekakuan relatif terhadap berat sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika s = L_m / L_p: luas penampang dan perpindahan panas ~ s²; volume dan berat sendiri (W) ~ s³; rasio luas/volume ~ s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan s (mis. s = 0,5 untuk skala 1:2). 2. Hitung faktor luas (s² = 0,25) dan faktor volume/massa (s³ = 0,125). 3. Periksa parameter fisika mana yang bergantung pada s² (mis. tegangan σ = F/A atau pendinginan) versus s³ (mis. inersia dan berat).</p>
  <h4>Contoh &amp; latihan</h4><p>Model skala 1:2 (s = 0,5) dari tangki aluminium hanya memiliki 1/4 luas permukaan perpindahan panas (0,25×) tetapi hanya 1/8 massa dan kapasitas cairan (0,125×). Akibatnya cairan dalam model mendingin dua kali lebih cepat dibanding tangki asli. Latihan: hitung perbandingan massa dan luas permukaan untuk model skala 2:1 (s = 2,0).</p>
  <h4>Batas Cakupan</h4><p>Hukum ini mengasumsikan seluruh dimensi termasuk tebal dinding ikut diskalakan dengan s yang sama.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan analitis bagi hukum lendutan dan tegangan di Bab 6B–6F; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membuat model pesawat atau braket skala 1:2 lalu mengasumsikan kekuatan dan laju pendinginannya tepat setengah dari produk asli.</p>
  </details>
  <details>
  <summary><h3>B. Skala Kekakuan dan Lendutan Balok Lentur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dampak faktor skala s terhadap momen inersia I dan lendutan elastis balok kantilever.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memprediksi rasio lendutan model terhadap produk asli di bawah tiga kondisi pembebanan berbeda: gaya konstan, berat sendiri, dan tegangan konstan.</p>
  <h4>Poin bahasan</h4><p>Rumus lendutan kantilever δ = F·L³ / (3·E·I) dengan I = b·h³/12 ~ s⁴; kasus 1: gaya F dan material E sama → δ_m / δ_p = s⁻¹; kasus 2: beban berat sendiri (F ~ s³) → δ_m / δ_p = s²; kasus 3: gaya diskalakan menjaga tegangan sama (F ~ s²) → regangan/lendutan relatif δ/L tetap sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk balok persegi panjang geometris serupa (b_m = s·b_p, h_m = s·h_p, L_m = s·L_p): I_m / I_p = s⁴; modulus penampang W_b = I/c ~ s³.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan jenis beban yang akan diberikan pada model (F sama, berat sendiri, atau tegangan sama). 2. Terapkan pangkat s sesuai tabel penurunan. 3. Jika material model berbeda (E_m ≠ E_p), kalikan rasio lendutan dengan (E_p / E_m).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan material sama (E_m = E_p): untuk s = 0,5, gaya F sama memberi lendutan 2,00× lebih besar; berat sendiri memberi lendutan 0,25×; dan menjaga tegangan sama memerlukan gaya 0,25×. Untuk s = 2,0, gaya F sama memberi lendutan 0,50× dan berat sendiri memberi 4,00×. Latihan: hitung rasio lendutan jika s = 0,25 dan gaya sama diterapkan pada material identik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim deformasi elastis linear dan lendutan kecil (δ ≪ L).</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 6A dan langsung dipakai dalam koreksi uji beban Bab 6C; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan ketebalan dinding secara sembarangan tanpa menyadari momen inersia h³ turun drastis.</p>
  </details>
  <details>
  <summary><h3>C. Skala Tegangan Lentur dan Gaya Pengujian Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cara menentukan gaya uji F_m pada model berskala agar menghasilkan tingkat tegangan yang sama dengan produk penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung gaya uji model yang ekivalen tegangan dan memeriksa batasan kekuatan bahan model.</p>
  <h4>Poin bahasan</h4><p>Penurunan tegangan lentur σ = M·c / I = (F·L)·c / I; karena L ~ s, c ~ s, dan I ~ s⁴, maka σ ~ F / s²; implikasi untuk mempertahankan σ_m = σ_p: gaya uji harus diskalakan F_m = s²·F_p (untuk geometri sebangun sempurna).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kesebangunan tegangan: σ_m / σ_p = (F_m / F_p) · s⁻²; bila rasio material luluh berbeda, gunakan gaya aman F_uji ≤ (σ_y,m / σ_y,p) · s² · F_p.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung s = L_m / L_p. 2. Tentukan gaya kerja produk penuh F_p. 3. Hitung gaya ekivalen tegangan F_m = s²·F_p. 4. Sesuaikan terhadap rasio tegangan luluh bila memakai polimer sebagai pengganti logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Braket baja ukuran penuh (L = 200 mm) menerima F_p = 400 N. Pada model skala 1:2 (s = 0,5) berbahan baja identik, gaya ekivalen yang memicu tegangan sama adalah F_m = (0,5)² × 400 N = 100 N (bukan 200 N). Latihan: hitung F_m untuk model skala 1:4 (s = 0,25) dari beban asli 800 N.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh efek ukuran (size effect) pada inisiasi retak getas dan kekasaran permukaan cetak 3D tidak otomatis terwakili oleh kesebangunan elastis murni.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Bab 6B dan perhitungan keamanan uji Bab 15; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan gaya uji produk dengan faktor linear s (bukan s²) sehingga model kecil menerima tegangan dua kali lipat dari semestinya.</p>
  </details>
  <details>
  <summary><h3>D. Kesebangunan Dinamika dan Frekuensi Alami (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan frekuensi getaran pribadi saat model diperkecil atau diperbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mengapa model skala kecil selalu bergetar lebih cepat daripada struktur ukuran penuh.</p>
  <h4>Poin bahasan</h4><p>Hubungan frekuensi alami dasar f_n = (1 / 2π)·√(k / m); kekakuan lentur balok k = 3·E·I / L³ ~ E·s; massa m ~ ρ·s³; akibatnya f_n ~ (1 / s)·√(E / ρ); efek skala waktu pada pengujian jatuh atau gerak pendulum (ω ~ s⁻¹/²).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi alami model terhadap produk penuh: f_{n,m} / f_{n,p} = s⁻¹ · √[(E_m / E_p)·(ρ_p / ρ_m)].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan material sama atau catat rasio E/ρ. 2. Untuk model skala 1:2 (s = 0,5) bermaterial identik, frekuensi getar model naik menjadi 2× lipat. 3. Sesuaikan laju pengambilan kamera (frame rate) atau sensor getaran terhadap f_{n,m}.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rangka aluminium asli beresonansi pada 25 Hz, maka model aluminium skala 1:4 (s = 0,25) akan beresonansi pada 100 Hz. Latihan: hitung rasio frekuensi alami jika model skala 1:2 dibuat dari PLA (E = 3 GPa, ρ = 1.240 kg/m³) mewakili aluminium (E = 69 GPa, ρ = 2.700 kg/m³).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis modal FEA penuh maupun sistem peredaman viskos multi-derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek mekanika benda padat di Bab 6B–6C; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bunyi dan getaran rangka skala kecil akan sama persis dengan suara mesin ukuran penuh.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Kesebangunan Fluida: Bilangan Reynolds dan Froude</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengenalan alasan model aerodinamika atau fluida skala kecil membutuhkan penyesuaian kecepatan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan bilangan Reynolds (Re) dan Froude (Fr) secara dasar untuk menilai apakah uji aliran model kecil mewakili kondisi penuh.</p>
  <h4>Poin bahasan</h4><p>Definisi Re = ρ·v·L / μ (rasio gaya inersia terhadap viskositas untuk aliran pipa/aerodinamika); definisi Fr = v / √(g·L) (rasio inersia terhadap gravitasi untuk permukaan bebas/gelombang); konflik menjaga Re dan Fr serentak dalam air/udara biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesebangunan aliran tertutup: Re_m = Re_p ⇒ v_m = v_p / s (bila fluida sama). Kesebangunan aliran bebas: Fr_m = Fr_p ⇒ v_m = v_p · √s.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi rezim dominan (tertutup/aerodinamika → Re; permukaan bebas/gelombang → Fr). 2. Hitung kecepatan uji v_m yang diperlukan. 3. Periksa apakah v_m realistis dicapai di terowongan/saluran uji bengkel tanpa efek kompresibilitas (Mach < 0,3).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji model saluran udara skala 1:2 (s = 0,5) pada fluida udara yang sama, kecepatan aliran uji harus dinaikkan menjadi 2× lipat (mis. dari 5 m/s ke 10 m/s) agar bilangan Reynolds cocok. Latihan: hitung kecepatan aliran uji model perahu skala 1:4 agar memenuhi kesebangunan Froude jika kecepatan asli 4 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lanjut teori lapisan batas, turbulensi, dan CFD bukan cakupan Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar untuk replikasi kondisi lingkungan uji fluida di Bab 12; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Meniup model miniatur mobil skala 1:5 dengan kipas meja pada kecepatan yang sama persis lalu menarik kesimpulan gaya hambat jalan raya.</p>
  </details>
  <details>
  <summary><h3>F. Kapan Skala 1:1 Tidak Boleh Dikompromikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar kasus teknis dan ergonomis yang wajib diuji pada ukuran penuh (s = 1,0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali pengujian yang akan menghasilkan data menyesatkan jika diperkecil dari ukuran sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Uji ergonomi genggaman dan jangkauan jari (antropometri manusia tidak bisa diskalakan); uji toleransi perakitan, baut kecil, dan ulir standar; uji gesekan karet dan segel O-ring; uji jarak rambat termal dan api pada komponen listrik; uji ukuran partikel bubuk/cairan pada corong.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas skala wajib: s = 1,0 untuk semua interaksi langsung tubuh manusia, pengencang standar, dan sifat antarmuka permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa daftar Q_u. 2. Jika terdapat kata kunci 'genggam', 'tekan jari', 'masukkan baut', 'kebocoran segel', atau 'aliran serbuk', tetapkan s = 1,0. 3. Jika benda utuhnya sangat besar, buat potongan parsial skala 1:1 (sub-assembly) alih-alih mengecilkan seluruh unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Daripada mencetak miniatur pegangan pintu skala 1:2 untuk diuji dengan jari, buat hanya bagian gagang sepanjang 120 mm dengan skala 1:1 dari busa XPS. Latihan: jelaskan mengapa menguji aliran biji kopi di corong skala 1:3 akan gagal memprediksi kemacetan (bridging) pada corong asli.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian bangunan sipil berskala besar atau terowongan angin dirgantara.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi transisi langsung ke manufaktur aditif di Bab 7 serta ergonomi Bab 11; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menguji kenyamanan tombol panel kendali menggunakan mock-up skala 1:2 karena ukuran kertas gambar diperkecil agar muat di A4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dasar Manufaktur Aditif dan Taksonomi ISO/ASTM 52900:2021</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kosakata resmi, tujuh kategori proses manufaktur aditif, serta alur data digital menuju benda fisik berdasarkan ISO/ASTM 52900:2021 dan Gibson dkk. (2021) Bab 1–2.</p>
  <details>
  <summary><h3>A. Definisi Manufaktur Aditif dan Tujuh Kategori Proses ISO/ASTM 52900:2021</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada klasifikasi standar internasional untuk mencegah kebingungan istilah pemasaran merek dagang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan teknologi cetak 3D umum ke dalam tujuh kategori resmi ISO/ASTM 52900:2021.</p>
  <h4>Poin bahasan</h4><p>Definisi AM (penambahan material lapis demi lapis berdasar data 3D, berlawanan dengan subtraktif dan formatif); tujuh kategori resmi: Binder Jetting (BJT), Directed Energy Deposition (DED), Material Extrusion (MEX), Material Jetting (MJT), Powder Bed Fusion (PBF), Sheet Lamination (SHL), Vat Photopolymerization (VPP); pemetaan istilah populer (FDM→MEX, SLA/DLP→VPP, SLS/SLM→PBF).</p>
  <h4>Definisi &amp; notasi</h4><p>Singkatan baku ISO/ASTM 52900:2021: MEX (ekstrusi filamen/pelet), VPP (polimerisasi resin cair dengan cahaya), PBF (peleburan serbuk dengan energi termal), MJT (tetesan material), BJT (pengikat cair pada serbuk), DED (peleburan material saat didepositkan), SHL (pengeleman lembaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi wujud bahan baku (filamen, resin cair, serbuk, atau lembaran). 2. Identifikasi mekanisme penyatuan (panas nosel, cahaya UV, laser/e-beam, atau perekat). 3. Tetapkan kode kategori resmi ISO/ASTM 52900:2021 pada lembar rencana prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah printer meja berbahan filamen PLA tergolong MEX, sementara printer resin LCD 405 nm tergolong VPP, dan printer nilon serbuk industri tergolong PBF. Latihan: klasifikasikan lima contoh mesin prototipe di katalog vendor lokal ke kode tiga huruf standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kimia polimerisasi resin maupun metalurgi pengelasan laser DED secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan terminologi bagi Bab 8, Bab 9, dan Bab 10; merujuk pada ISO/ASTM 52900:2021 dan Gibson dkk. (2021) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis seluruh teknologi cetak 3D sebagai 'SLA' atau '3D print biasa' dalam spesifikasi teknis sehingga vendor salah memilih bahan.</p>
  </details>
  <details>
  <summary><h3>B. Proses Langkah Tunggal (Single-Step) versus Multi-Langkah (Multi-Step)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan proses cetak langsung jadi terhadap proses yang membutuhkan konsolidasi termal/sintering lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperhitungkan konsekuensi penyusutan, waktu tunggu, dan kerumitan pascaproses antara single-step dan multi-step AM.</p>
  <h4>Poin bahasan</h4><p>Definisi single-step (bentuk dasar dan sifat material tercapai serentak dalam satu operasi, mis. MEX polimer atau PBF logam murni); definisi multi-step (tahap awal membentuk 'green part', tahap berikut debinding dan sintering, mis. BJT logam/keramik); dampak penyusutan linear 12%–20% pada multi-step.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penyusutan sintering linear s_r = (L_green − L_akhir) / L_green × 100%; faktor skala CAD kompensasi k_s = 1 / (1 − s_r/100).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah proses yang dipilih single-step atau multi-step. 2. Bila multi-step, tambahkan waktu oven debinding/sintering ke T_siklus (Bab 2D). 3. Terapkan kompensasi skala sesuai panduan material vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada proses logam multi-step dengan penyusutan linear s_r = 16%, dimensi lubang target 20,0 mm memerlukan dimensi green part sebesar 20,0 / (1 − 0,16) = 23,81 mm sebelum masuk tungku sintering. Latihan: hitung ukuran CAD awal untuk panjang 100 mm dengan s_r = 18%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian atmosfer tungku sintering industri.</p>
  <h4>Keterkaitan</h4><p>Mendukung perhitungan waktu siklus Bab 2D dan pemilihan proses Bab 9; merujuk pada Gibson dkk. (2021) Bab 1 dan ISO/ASTM 52900:2021.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor penyusutan sintering sehingga prototipe logam multi-step keluar terlalu kecil untuk perakitan.</p>
  </details>
  <details>
  <summary><h3>C. Alur Kerja Digital AM: Dari Model CAD ke Berkas STL, AMF, dan 3MF</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rantai data geometri dari pemodelan padat hingga slicer tanpa cacat mesh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengekspor dan memverifikasi berkas geometri 3D siap cetak dengan resolusi mesh yang tepat serta memahami keunggulan format modern.</p>
  <h4>Poin bahasan</h4><p>Delapan tahap rantai AM menurut Gibson dkk. (2021) Bab 2 (CAD → konversi mesh → transfer/orientasi → slicing → setup → build → removal → post-processing); kekurangan format STL (tidak menyimpan satuan, warna, atau metadata); keunggulan 3MF dan AMF (dukungan satuan, struktur kisi, multi-material, dan ketertelusuran).</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi tali busur (chord tolerance δ_chord) adalah jarak maksimum antara permukaan lengkung CAD dan segitiga mesh; disarankan δ_chord ≤ 0,02 mm untuk silinder kecil atau ≤ 0,05 mm untuk bodi umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan model CAD tertutup rapat (watertight/manifold) tanpa permukaan nol-ketebalan. 2. Ekspor ke 3MF (prioritas) atau STL biner dalam satuan milimeter (mm). 3. Atur δ_chord dan deviasi sudut (≤ 5°–10°). 4. Periksa ulang di slicer terhadap peringatan 'non-manifold edges'.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang bantalan berdiameter 22 mm yang diekspor dengan mesh kasar (Deviasi sudut 30°) hanya membentuk segi-12 (poligon), menyebabkan diameter dalam efektif menyusut menjadi 22·cos(15°) = 21,25 mm dan bantalan gagal masuk. Latihan: hitung pengurangan diameter efektif jika lubang 10 mm diekspor sebagai segi-16.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman skrip perbaikan mesh Python/C++.</p>
  <h4>Keterkaitan</h4><p>Menjembatani berkas CAD dengan parameter slicing Bab 8; merujuk pada Gibson dkk. (2021) Bab 2 dan ISO/ASTM 52900:2021.</p>
  <h4>Kesalahan umum</h4><p>Mengekspor berkas STL tanpa mengecek satuan inci vs milimeter sehingga ukuran komponen menyusut 25,4 kali lipat di slicer.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Bertingkat (Stair-Stepping) dan Orientasi Bidang Cetak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan matematis antara ketebalan lapisan, sudut kemiringan permukaan, dan kekasaran geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung deviasi kesalahan tangga (stair-stepping) dan mengorientasikan model untuk meminimalkan cacat pada fitur fungsional.</p>
  <h4>Poin bahasan</h4><p>Mekanisme diskritisasi sumbu Z menjadi irisan berketebalan tetap; rumus deviasi normal e_s = t_layer·cos(α) (α = sudut permukaan terhadap bidang horizontal); kompromi waktu cetak versus kehalusan permukaan; penggunaan adaptive layer height.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan tinggi tangga normal: e_s = t_layer · cos(α), di mana α adalah sudut kemiringan permukaan terhadap pelat cetak (0° = datar, 90° = vertikal tegak lurus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi permukaan terpenting (alur luncur, dudukan segel, lengkungan ergonomis). 2. Evaluasi e_s untuk t_layer = 0,10 mm, 0,20 mm, dan 0,30 mm. 3. Miringkan bagian 30°–45° atau kurangi t_layer hanya di zona kritis (adaptive slicing).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada t_layer = 0,20 mm: permukaan landai α = 15° menghasilkan e_s = 0,193 mm; α = 30° menghasilkan 0,173 mm; α = 45° menghasilkan 0,141 mm; α = 60° menghasilkan 0,100 mm. Menurunkan t_layer ke 0,10 mm memangkas e_s menjadi tepat setengahnya namun menggandakan waktu cetak. Latihan: hitung e_s untuk t_layer = 0,30 mm pada α = 30° dan 60°.</p>
  <h4>Batas Cakupan</h4><p>Model analitis mengabaikan pembulatan tepi akibat pelelehan termal filamen atau pendaran cahaya resin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengaturan parameter FDM (Bab 8) dan estetika VPP (Bab 9); merujuk pada Gibson dkk. (2021) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencetak permukaan kubah landai (α < 15°) dengan lapisan tebal 0,30 mm lalu berharap hasil terlihat mulus tanpa dempul.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Rantai Pascaproses dalam Estimasi Waktu dan Mutu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada langkah wajib setelah printer selesai agar prototipe aman dipegang dan akurat secara dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merencanakan tahapan pascaproses sesuai kategori AM dan mengantisipasi dampaknya pada dimensi lubang dan poros.</p>
  <h4>Poin bahasan</h4><p>Pascaproses MEX (pelepasan support, deburing, pemanasan mur sisip); pascaproses VPP (pencucian IPA, pengeringan, UV curing); pascaproses PBF (pembersihan serbuk/bead blasting, penghilangan stres logam); risiko keselamatan debu halus, uap resin, dan pemotongan support tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi bersih setelah pascaproses d_akhir = d_cetak ± Δ_pasca (mis. pengamplasan ringan mengurangi ukuran luar 0,05–0,15 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang posisi support agar tidak menempel pada permukaan geser atau ulir. 2. Gunakan sarung tangan nitril dan ventilasi saat menangani resin cair atau pemotongan support tajam. 3. Lakukan pemeriksaan dimensi ulang setelah pascaproses selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua prototipe casing resin SLA mungkin selesai dicetak dalam 3 jam, namun pencucian IPA 15 menit, pengeringan 30 menit, pelepasan support 20 menit, dan UV curing 30 menit menambah total 1,6 jam pascaproses yang harus masuk jadwal T_siklus. Latihan: susun daftar empat langkah pascaproses dan APD untuk komponen PETG FDM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelapisan elektroplating industri atau pemolesan uap kimia berbahaya tanpa lemari asam.</p>
  <h4>Keterkaitan</h4><p>Menutup dasar AM Bab 7 dan menjadi pengantar Bab 8; merujuk pada Gibson dkk. (2021) Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh komponen VPP/SLA sebelum dicuci dan dicuring sempurna sehingga menyebabkan iritasi kulit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Proses Material Extrusion (FDM/FFF) untuk Prototipe Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penguasaan praktis kategori MEX (FDM/FFF) meja untuk membuat prototipe fungsional yang kuat, akurat, dan hemat bahan, merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <details>
  <summary><h3>A. Pemilihan Filamen Prototipe: PLA, PETG, ABS, dan TPU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sifat mekanis, suhu pelunakan (HDT/Tg), dan kemudahan cetak empat filamen paling umum di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih filamen FDM yang tepat berdasarkan suhu operasi, beban kejut, paparan luar ruang, dan kebutuhan fleksibilitas.</p>
  <h4>Poin bahasan</h4><p>PLA (kaku, mudah dicetak, rapuh terhadap kejut, melunak sekitar 55–60 °C); PETG (ulet, tahan kimia dan kelembapan ringan, Tg sekitar 80 °C); ABS/ASA (tahan panas 95–105 °C, butuh ruang cetak tertutup untuk cegah warping, uap stirena butuh ventilasi); TPU (elastomer fleksibel untuk gasket dan peredam).</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan koefisien muai termal linear (α): PLA ≈ 68×10⁻⁶ K⁻¹, ABS ≈ 75×10⁻⁶ K⁻¹ (bandingkan dengan Al 6061: 23,6×10⁻⁶ K⁻¹ dan baja 1045: 11,7×10⁻⁶ K⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa suhu lingkungan uji (jika > 50 °C di dalam mobil atau dekat motor, hindari PLA). 2. Periksa modus beban (kejut/lentur ulang → PETG atau ABS; kelenturan karet → TPU). 3. Pastikan ketersediaan ruang tertutup dan ventilasi sebelum memakai ABS.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk batang sepanjang L = 200 mm saat suhu naik ΔT = 40 °C, pemuaian termal PLA adalah ΔL = 68×10⁻⁶ × 200 × 40 = 0,544 mm dan ABS 0,600 mm, jauh lebih besar dibanding Al 6061 (0,189 mm) maupun baja (0,094 mm). Latihan: pilih filamen untuk braket lampu di dalam ruang mesin yang mencapai 75 °C dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pencetakan filamen rekayasa suhu tinggi (PEEK/ULTEM) yang memerlukan chamber > 120 °C.</p>
  <h4>Keterkaitan</h4><p>Menerapkan taksonomi Bab 7A pada material nyata sebelum pengaturan dinding dan infill Bab 8B; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencetak dudukan telepon mobil atau saluran udara dekat motor dari PLA sehingga melengkung saat terjemur di bawah kaca mobil.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah Dinding (Perimeter) versus Persentase Infill</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip rekayasa balok bahwa kekuatan lentur jauh lebih dipengaruhi kulit luar dibanding pengisian bagian dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengoptimalkan massa dan waktu cetak dengan memprioritaskan jumlah dinding (perimeters/shells) daripada menaikkan infill secara berlebihan.</p>
  <h4>Poin bahasan</h4><p>Alasan momen inersia I terkonsentrasi di serat terluar; perbandingan menaikkan perimeter dari 2 ke 4 lapisan versus menaikkan infill dari 20% ke 60%; peran pola infill (gyroid isotropik ringan, rectilinear cepat, honeycomb kaku); kasus 100% padat hanya untuk area lubang baut kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk nosel 0,40 mm, tebal dinding = jumlah_perimeter × 0,40 mm (mis. 4 perimeter = 1,60 mm); estimasi massa bagian m = V_total · f_efektif · ρ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dengan 3–4 perimeter dan 15%–25% infill gyroid untuk prototipe struktural umum. 2. Gunakan pengubah lokal (modifier mesh di slicer) untuk memberi 60%–100% infill hanya di sekitar lubang baut. 3. Hindari 100% infill global kecuali dibutuhkan untuk beban tekan masif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah braket bervolume total 85 cm³ dari PLA (ρ = 1,24 g/cm³): konfigurasi 20% infill dengan kulit standar (f_efektif ≈ 0,38) bermassa 40,1 g; 40% infill (f_efektif ≈ 0,54) bermassa 56,9 g; sedangkan padat 100% bermassa 105,4 g (2,6× lebih berat dan jauh lebih lama dicetak). Latihan: hitung penghematan massa jika 40% infill diganti ke 20% infill pada komponen 120 cm³.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi optimasi topologi atau analisis kisi metamaterial.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi bahan dan waktu pada Bab 2D serta kekuatan mekanis Bab 10; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetel 80%–100% infill dengan hanya 2 dinding tipis untuk menghemat waktu setting padahal dinding tipis mudah retak.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Support, Sudut Overhang, dan Desain Jembatan (Bridging)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencegahan kegagalan gantung dan minimalisasi bekas support pada permukaan fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang fitur overhang, chamfer bawah, dan jembatan horizontal agar minim support dan mudah dilepas.</p>
  <h4>Poin bahasan</h4><p>Aturan sudut overhang aman 45° dari vertikal (tergantung pendinginan kipas); batas panjang jembatan (bridge) praktis 15–30 mm pada PLA; penggantian fillet bawah (yang memulai di sudut landai) dengan chamfer 45°; perbedaan support normal versus tree/organic support.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah pemisah vertikal support (Z top contact distance) tipikal 0,15–0,25 mm agar support dapat dilepas tanpa menyatu permanen dengan permukaan benda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa overhang > 45° di pratinjau slicer. 2. Putar orientasi objek terlebih dahulu sebelum menyalakan support. 3. Ubah sudut bawah fillet besar menjadi chamfer 45°. 4. Gunakan tree support jika support harus bertumpu pada badan komponen lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lubang horizontal berdiameter 16 mm tanpa support sering menggantung di bagian atas; memodifikasi atap lubang menjadi bentuk tetesan air (teardrop 45°) menghilangkan kebutuhan support dan menjaga kelonggaran poros tetap presisi. Latihan: identifikasi dua modifikasi geometri pada braket L agar dapat dicetak tanpa support.</p>
  <h4>Batas Cakupan</h4><p>Batas sudut overhang bervariasi bergantung suhu cetak dan kapasitas kipas pendingin komponen.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan orientasi permukaan Bab 7D dan pascaproses Bab 7E; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencetak bagian dengan overhang 70° tanpa support atau menyetel Z contact distance 0 mm sehingga support menyatu permanen.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Toleransi Lubang, Celah Perakitan, dan Ulir Sisip</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada praktik merancang suaian realistis mengingat penyusutan termal dan pemuaian jalur ekstrusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan nilai kelonggaran (clearance) yang pas untuk sambungan tekan, pas longgar, dan engsel cetak 3D FDM.</p>
  <h4>Poin bahasan</h4><p>Kecenderungan lubang cetak menjadi sedikit lebih kecil dari CAD (efek poligon dan pelebaran jalur bagian dalam); panduan clearance cetak FDM (press-fit 0,0–0,1 mm; slip-fit/geser 0,2–0,3 mm; engsel bebas 0,4–0,5 mm); keunggulan heat-set brass insert dibanding mencetak ulir M3/M4 plastik langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter desain CAD untuk lubang akurat: d_CAD = d_target + c_lubang, di mana c_lubang tipikal 0,15–0,30 mm pada printer meja terkalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cetak balok uji toleransi (tolerance gauge) dengan celah 0,1 sampai 0,5 mm pada mesin yang akan dipakai. 2. Terapkan celah terpilih ke model CAD. 3. Untuk baut yang sering dibongkar-pasang (> 5 kali), gunakan lubang untuk mur heksagonal tertanam atau brass heat-set insert.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memasukkan poros baja Ø8,0 mm agar berputar bebas tanpa goyang berlebihan di dudukan PETG, diameter lubang di CAD dirancang Ø8,30 mm (clearance 0,30 mm). Latihan: tentukan diameter lubang CAD untuk baut M4 tembus bebas dan mur M4 dengan pocket heksagonal.</p>
  <h4>Batas Cakupan</h4><p>Toleransi spesifik harus selalu divalidasi pada printer masing-masing karena keausan nosel dan jenis filamen sangat berpengaruh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan komponen COTS (Bab 3F) dan uji pas parsial (Bab 5E); merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran lubang CAD dengan diameter poros tepat (Ø8,00 mm untuk poros Ø8,00 mm) sehingga poros mustahil masuk tanpa dibor ulang.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Cepat dan Pencegahan Cacat Umum FDM (Warping, Stringing, Delaminasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada langkah pemeriksaan pra-cetak 5 menit dan diagnosis visual cacat lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali empat cacat cetak utama pada prototipe MEX dan melakukan tindakan korektif langsung di slicer atau mesin.</p>
  <h4>Poin bahasan</h4><p>Warping sudut akibat pendinginan tidak merata (atasi dengan brim, pembersihan pelat, suhu meja, enclosure); stringing akibat retraksi kurang atau filamen lembap (keringkan filamen); delaminasi antar-lapisan akibat suhu nosel terlalu rendah atau kipas terlalu kencang; elephant foot pada lapisan pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaturan brim tipikal 5–8 mm untuk bidang kontak sempit; kelembapan filamen PETG/TPU sebelum cetak disarankan dikeringkan (mis. 50–65 °C selama 4–6 jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan pelat cetak dengan alkohol isopropil (IPA) dari minyak jari. 2. Verifikasi ketinggian lapisan pertama pada 2 menit pertama cetak (jangan ditinggal sebelum menempel rata). 3. Periksa filamen rapuh/berbunyi meletup (tanda menyerap air) sebelum mencetak komponen besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah balok ABS sepanjang 180 mm mengangkat 2,5 mm di sudut saat dicetak terbuka tanpa brim; mengaktifkan brim 8 mm dan menutup ruang cetak menghilangkan warping sehingga kerataan dasar kembali < 0,2 mm. Latihan: pasangkan tiga gejala cacat cetak visual ke satu penyebab paling mungkin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modifikasi perangkat keras firmware printer 3D atau kalibrasi PID heater lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan produksi prototipe FDM sebelum beralih ke proses AM lain di Bab 9; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan printer berjalan 8 jam tanpa mengawasi lapisan pertama sehingga seluruh gulungan kusut (spaghetti fail).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Proses Vat Photopolymerization (SLA/DLP), PBF (SLS/SLM), dan Pemilihan Proses Cetak 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan teknologi non-ekstrusi (resin UV dan serbuk laser) terhadap FDM agar perancang dapat memilih layanan cetak paling sesuai dengan target akurasi, kekuatan, dan anggaran.</p>
  <details>
  <summary><h3>A. Vat Photopolymerization (SLA/DLP/MSLA): Resolusi Tinggi dan Sifat Isotrofik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kemampuan cetak detail mikro, kehalusan permukaan, dan batas kerapuhan resin cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kapan prototipe wajib beralih dari FDM ke cetak resin VPP serta mengelola pascaproses dan keselamatan kimianya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pengeringan resin fotopolimer dengan sinar UV (laser SLA, proyektor DLP, atau layar LCD MSLA); resolusi XY tipikal 0,025–0,050 mm dan permukaan hampir halus; pilihan resin (standard, tough/ABS-like, flexible, high-temp); penurunan kekuatan akibat paparan sinar UV berlebih/penuaan (aging).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat mekanis resin VPP cenderung mendekati isotropik (perbedaan kekuatan Z vs XY jauh lebih kecil dibanding FDM), namun toleransi dimensi tipikal tetap berkisar ±0,10 mm hingga ±0,20 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Berikan lubang drainase minimal Ø3,0 mm untuk bagian berongga agar resin cair tidak terperangkap. 2. Gunakan sarung tangan nitril, kacamata pelindung, dan ventilasi aktif saat mencuci resin dengan IPA. 3. Pastikan UV curing merata sesuai durasi rekomendasi produsen.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi mikro berdiameter 14 mm dengan modul m = 0,5 mm memiliki profil gigi yang terlalu halus untuk nosel FDM 0,40 mm, namun tercetak tajam dengan MSLA resin tough pada resolusi lapisan 0,05 mm. Latihan: identifikasi dua bahaya keselamatan jika bagian berongga resin dicetak tanpa lubang drainase.</p>
  <h4>Batas Cakupan</h4><p>Resin belum tercuring bersifat iritan/sensitizer kulit; limbah cairan IPA terkontaminasi resin wajib dikelola sebagai limbah B3 dan tidak boleh dibuang ke saluran air.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan cetak 3D dari Bab 8 dengan teknologi resolusi tinggi; merujuk pada Gibson dkk. (2021) Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resin standard SLA sama uletnya dengan plastik ABS injeksi lalu menggunakannya sebagai klip tekan berulang.</p>
  </details>
  <details>
  <summary><h3>B. Powder Bed Fusion Polimer (SLS/MJF) untuk Prototipe Fungsional Tanpa Support</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keunggulan teknologi serbuk nilon (PA12/PA11) untuk rakitan kompleks dan engsel jadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan SLS/MJF pada tahap prototipe Alpha/fungsional ketika geometri rumit dan keuletan mendekati produksi dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Prinsip peleburan selektif serbuk oleh laser (SLS) atau agen termal (MJF) di mana serbuk tak terlebur menjadi penopang alami; kebebasan desain penuh tanpa bekas support; material utama PA12 (nilon tahan lama, ulet, tahan panas lebih tinggi); tekstur permukaan sedikit berpasir (matte).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi dimensi umum SLS/MJF PA12 adalah ±0,20 mm sampai ±0,30 mm (atau ±0,3% pada panjang besar); tebal dinding minimum disarankan ≥ 0,8–1,0 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan celah minimal 0,5 mm untuk mekanisme bergerak cetak-jadi (print-in-place). 2. Sediakan lubang keluar serbuk (≥ Ø5 mm) untuk rongga tertutup. 3. Evaluasi biaya vendor luar dibanding jumlah komponen yang bisa dirakit dalam satu cetakan terpadu.</p>
  <h4>Contoh &amp; latihan</h4><p>Klip kabel berengsel hidup (living hinge) dan rumah sensor berongga dengan saluran udara dalam dapat dicetak sekali jalan dengan SLS PA12 tanpa support, lalu langsung diuji jatuh dan uji getar bengkel. Latihan: sebutkan dua keuntungan SLS PA12 dibandingkan FDM PETG untuk prototipe akhir sebelum cetakan injeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas parameter laser sintering industri secara mendalam (ranah operator mesin PBF).</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi unggulan antara FDM meja (Bab 8) dan logam PBF (Bab 9C); merujuk pada Gibson dkk. (2021) Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Merancang celah print-in-place terlalu rapat (< 0,2 mm) pada SLS sehingga dua bagian menyatu karena serbuk tersinter sebagian.</p>
  </details>
  <details>
  <summary><h3>C. Powder Bed Fusion Logam (SLM/DMLS) dan Alternatif CNC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan prototipe logam cetak 3D layak secara teknis dan biaya dibanding permesinan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan penyaringan cepat kelayakan SLM/DMLS terhadap CNC berdasarkan kompleksitas internal, kuantitas, dan kebutuhan toleransi.</p>
  <h4>Poin bahasan</h4><p>Prinsip peleburan penuh serbuk logam (AlSi10Mg, Ti6Al4V, baja tahan karat 316L); kebutuhan support logam padat yang harus dipotong mekanis; tegangan sisa termal tinggi dan kebutuhan perlakuan panas (stress relief); kekasaran permukaan kasar (perlu permesinan CNC sekunder pada lubang bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ekonomis praktis: gunakan SLM/DMLS hanya jika memiliki rongga konformal/struktur kisi yang mustahil dibuat CNC, atau pengurangan massa ekstrem; biaya per volume umumnya jauh di atas CNC blok sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek apakah geometri bisa dijangkau pahat bubut atau frais 3-sumbu/5-sumbu. 2. Jika bisa dan tidak ada saluran dalam melengkung, pilih CNC (lebih murah, lebih halus, toleransi lebih ketat). 3. Bila wajib SLM, rancang tambahan stok material 0,5–1,0 mm pada bidang yang harus difinisikan presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah braket logam datar berbentuk L berlubang tiga mudah dibuat dengan CNC aluminium 6061-T6 dalam 1 hari dengan biaya jauh lebih rendah dan akurasi ±0,05 mm dibanding SLM logam yang membutuhkan waktu stress relief dan pemotongan support pelat dasar. Latihan: tentukan pilihan CNC atau SLM untuk blok penukar panas dengan saluran spiral internal tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi dirgantara atau metalurgi mikrostruktur las laser.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan media logam di Bab 3E dan matriks keputusan Bab 9D; merujuk pada Gibson dkk. (2021) Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memesan SLM logam mahal hanya demi tren 'cetak 3D' untuk sebuah poros bulat sederhana yang selesai dibubut dalam 15 menit.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Pemilihan Proses Cetak 3D (MEX, VPP, PBF Polimer, PBF Logam)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tabel keputusan praktis berdasarkan tujuan prototipe, toleransi, kekuatan, dan waktu tunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih teknologi manufaktur aditif paling tepat untuk satu kebutuhan prototipe menggunakan skor berbobot sederhana.</p>
  <h4>Poin bahasan</h4><p>Kriteria perbandingan: resolusi/kehalusan permukaan, anisotropi mekanis, ketahanan suhu, biaya per unit, waktu tunggu (internal vs vendor), kebutuhan pascaproses; pembobotan berdasarkan tujuan LL (prioritas visual) versus WL (prioritas kekuatan/suhu).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor total opsi j: S_j = Σ (w_i · s_{ij}), dengan Σ w_i = 1,0 dan skor s_{ij} ∈ [1, 5] untuk setiap kriteria i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan bobot kriteria w_i sesuai pertanyaan uji Q_u (total 1,0). 2. Beri nilai 1–5 pada tiap teknologi untuk tiap kriteria. 3. Hitung S_j dan pilih skor tertinggi setelah memverifikasi batas anggaran dan ketersediaan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model tampak (LL) kemasan kosmetik (bobot kehalusan 0,5; biaya 0,3; kekuatan 0,2), VPP (MSLA) mendapat skor tertinggi meski agak rapuh. Untuk uji fungsional engsel mobil (suhu/kekuatan 0,6; biaya 0,2; kehalusan 0,2), SLS PA12 atau FDM ABS unggul. Latihan: susun matriks skor berbobot untuk memilih proses prototipe rumah pompa tangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan penilaian kelayakan produksi massal di atas 10.000 unit/tahun (ranah injeksi/die-casting Buku 64).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 7, Bab 8, dan Bab 9A–9C menjadi panduan pemilihan terpadu; merujuk pada Gibson dkk. (2021) Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan teknologi yang sama untuk semua kebutuhan prototipe hanya karena sudah tersedia di sudut ruangan tanpa menimbang kesesuaiannya.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Outsourcing ke Biro Jasa Cetak 3D dan Pemeriksaan Berkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi teknis minimum saat memesan cetak prototipe ke vendor eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun paket data pemesanan (RFQ) yang jelas agar komponen datang sesuai toleransi, orientasi, dan kekuatan yang diharapkan.</p>
  <h4>Poin bahasan</h4><p>Isi paket pesanan minimum: berkas 3MF/STEP/STL (skala mm), gambar teknis 2D ringkas untuk dimensi kritis, jenis proses dan material spesifik (ISO/ASTM), arah orientasi cetak wajib (bila penting untuk beban lentur), persentase infill/dinding, dan toleransi penerimaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tunggu eksternal tipikal T_vendor = t_kutip + t_antrean + t_cetak + t_pasca + t_kirim; wajib ditambahkan ke jadwal Bab 2D.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan tanda panah 'ARAH BEBAN UTAMA' atau instruksi 'orientasi sumbu Z tegak lurus bidang lentur' pada catatan pesanan. 2. Minta foto hasil sebelum pengiriman jika toleransi kritis. 3. Ukur dimensi kritis dengan jangka sorong segera saat paket tiba sebelum merakit.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa instruksi orientasi, biro jasa mencetak klip lengan secara vertikal agar hemat ruang pelat cetak; hasilnya patah seketika saat diuji lentur karena gaya menarik ikatan antar-lapisan Z. Menambahkan catatan orientasi mencegah pengulangan pesanan dan kehilangan 4 hari. Latihan: tulis daftar cek lima poin sebelum mengirim berkas STEP/STL ke vendor SLS.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrak hukum pengadaan industri atau kerahasiaan paten (NDA) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian teknologi cetak 3D Bab 9 dan mengantar ke analisis kekuatan Bab 10; merujuk pada Gibson dkk. (2021) Bab 2 & Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengirim berkas STL tanpa mencantumkan satuan, material, atau arah pembebanan kritis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Batas Kekuatan, Anisotropi, dan Karakterisasi Mekanis Komponen Cetak 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali perancang dengan pemahaman kuantitatif mengapa komponen cetak 3D sering lebih lemah pada sumbu vertikal (Z) dan bagaimana menerapkan faktor keamanan konservatif saat pengujian.</p>
  <details>
  <summary><h3>A. Anisotropi Antar-Lapisan: Kekuatan Bidang XY versus Sumbu Z</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan ikatan kontinu serat filamen dibanding ikatan difusi termal antar-lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung faktor keamanan lentur pada orientasi XY dan Z untuk mencegah patah mendadak pada prototipe MEX.</p>
  <h4>Poin bahasan</h4><p>Mekanisme kohesi filamen sepanjang lintasan XY versus ikatan parsial antar-lapisan Z; rasio penurunan kekuatan tarik/lentur Z (tipikal 30%–60% lebih rendah pada FDM); perbedaan modulus elastisitas E_XY dibanding E_Z; pengaruh suhu ruang cetak dan tinggi lapisan terhadap fusi lapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lentur maksimum balok persegi panjang σ = M·c / I = (6·F·L) / (b·h²); faktor keamanan SF = σ_batas / σ, dengan σ_batas dibedakan antara sumbu XY dan Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan arah momen lentur utama dan bidang penampang kritis. 2. Gunakan sifat material arah Z apabila ada tegangan tarik tegak lurus lapisan. 3. Hitung SF = σ_batas / σ dan pastikan SF ≥ 2,0 untuk uji statis prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gagang kantilever b = 25 mm, h = 15 mm, L = 180 mm di bawah gaya F = 120 N, tegangan lentur adalah σ = 23,04 MPa. Pada PLA arah XY (σ_batas ≈ 45 MPa, E = 3,0 GPa): δ = 11,059 mm dan SF = 1,95. Pada PLA arah Z (σ_batas ≈ 18 MPa, E = 2,2 GPa): δ = 15,081 mm dan SF = 0,78 (PASTI GAGAL!). PETG arah XY (σ_batas ≈ 40 MPa, E = 2,1 GPa) memberi δ = 15,799 mm dan SF = 1,74. Latihan: hitung beban maksimum aman agar PLA arah Z tetap memiliki SF = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Nilai σ_batas bervariasi antar-merek filamen dan kondisi cetak; selalu anggap angka literatur sebagai estimasi awal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 8A dan Bab 9E; menjadi masukan langsung pada keselamatan uji Bab 15; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai kekuatan lembar data (datasheet) filamen arah XY untuk menghitung komponen yang ditarik sepanjang sumbu Z.</p>
  </details>
  <details>
  <summary><h3>B. Memposisikan Orientasi Cetak untuk Mengoptimalkan Jalur Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada taktik memutar objek di atas pelat cetak agar tegangan tarik utama sejajar bidang XY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan orientasi cetak terbaik untuk braket L, kait, poros, dan klip snap-fit.</p>
  <h4>Poin bahasan</h4><p>Aturan emas orientasi: sejajarkan garis filamen dengan jalur gaya tarik utama; mengapa braket bentuk L sulit kuat di kedua kaki bila dicetak datar atau berdiri (solusi miring 45° atau desain dua bagian + baut); penambahan pin/baut logam pengunci menembus arah Z sebagai penguat anti-delaminasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kemiringan optimal θ_cetak dipilih agar proyeksi tegangan tarik normal terhadap bidang lapisan σ_n = σ·sin²(θ) tetap di bawah kekuatan antar-lapisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar garis lintasan gaya tarik/lentur pada sketsa 2D komponen. 2. Putar komponen hingga arah tarik terbesar sejajar pelat cetak XY. 3. Bila komponen bercabang tegak lurus (seperti braket L), cetak menyamping (flat on its side) sehingga kedua kaki memiliki serat kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah braket L yang dicetak berdiri di atas salah satu kakinya memiliki bidang lapisan lemah persis di sudut siku tempat momen lentur terbesar. Memutar braket agar rebah menyamping membuat seluruh sudut L tercetak sebagai satu garis kontinu XY tanpa sambungan lemah. Latihan: tentukan orientasi cetak optimal untuk sebuah tuas pengungkit dan sebuah kait dinding.</p>
  <h4>Batas Cakupan</h4><p>Orientasi optimal kekuatan terkadang menuntut support lebih banyak atau memperburuk kehalusan permukaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10A dengan strategi support Bab 8C; merujuk pada Gibson dkk. (2021) Bab 2 & Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih orientasi cetak semata-mata agar muat di pelat cetak atau hemat waktu tanpa melihat arah gaya kerja.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Kekuatan Cetak 3D Tidak Mewakili Kekuatan Cetakan Injeksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencegahan salah kesimpulan saat membandingkan prototipe polimer terhadap produk produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan faktor struktural yang membedakan benda cetak 3D dari benda cetakan injeksi meski bernama polimer sama (mis. ABS atau PA).</p>
  <h4>Poin bahasan</h4><p>Keberadaan rongga udara mikro (voids) di antara jalur ekstrusi; konsentrasi tegangan takik (notch effect) di lembah antar-lapisan; orientasi rantai molekul akibat aliran panas; perbedaan kepadatan relatif (ρ_cetak < ρ_padat) dan dampak pada ketahanan kejut/lelah.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor derating kekuatan awal k_AM = σ_AM / σ_injeksi; nilai konservatif tipikal untuk desain prototipe awal berada pada rentang k_AM ≈ 0,55–0,75 untuk XY dan 0,30–0,50 untuk Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan menyimpulkan desain 'gagal secara struktural untuk produksi' hanya karena prototipe PLA/ABS cetak 3D patah tipis di bawah target. 2. Sebaliknya, jangan menyimpulkan 'pasti lolos produksi' bila prototipe logam atau cetak 3D berbeda sifat kejutnya. 3. Dokumentasikan jenis proses dan k_AM pada laporan uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Klip snap-fit berbahan ABS cetak 3D mungkin patah pada defleksi 2,5 mm karena takik mikro antar-lapisan, sedangkan komponen ABS cetakan injeksi mulus dapat melentur hingga 4,0 mm tanpa retak. Latihan: sebutkan dua alasan mengapa uji jatuh pada prototipe ABS cetak 3D bersifat lebih pesimistis dibanding cetakan injeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian kualifikasi cetakan injeksi produksi massal (ranah Buku 64 dan Buku 67).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10A dengan interpretasi uji bengkel Bab 12; merujuk pada Gibson dkk. (2021) Bab 6 & Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuang konsep mekanisme pengunci yang bagus hanya karena versi cetak 3D murahnya patah di lekukan lapisan.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku Rayapan (Creep), Beban Jangka Panjang, dan Relaksasi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fenomena deformasi lambat polimer cetak 3D di bawah beban konstan atau suhu ruang hangat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengantisipasi kegagalan klem, pegas plastik, dan baut pengencang akibat pelonggaran tegangan seiring waktu.</p>
  <h4>Poin bahasan</h4><p>Pengertian creep (pertambahan regangan di bawah beban tetap) dan relaksasi tegangan (penurunan gaya jepit pada regangan tetap); alasan PLA paling rentan terhadap creep di bawah beban kontinu; solusi desain (sisipan pegas baja, pengurangan tegangan kerja, pilihan PETG/nilon/logam).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada suhu ruang (23 °C), tegangan desain kontinu untuk prototipe polimer cetak sebaiknya dibatasi jauh di bawah tegangan luluh sesaat (mis. σ_kontinu ≤ 0,25–0,35 × σ_batas,XY).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi komponen yang terbebani terus-menerus > 24 jam (pegas penjepit, gantungan, baut pengencang). 2. Lakukan uji diam (hold test) selama 24 jam dan ukur lendutan awal vs akhir. 3. Bila lendutan merayap > 5%, ganti fungsi pegas ke komponen logam COTS.</p>
  <h4>Contoh &amp; latihan</h4><p>Gantungan dinding cetak PLA yang sukses menahan beban 50 N selama 5 menit dapat melengkung permanen dan jatuh setelah tergantung 72 jam akibat creep. Mengganti dengan braket PETG lebih tebal atau penguat pelat baja menyelesaikan masalah. Latihan: jelaskan mengapa baut yang mengencangkan dua pelat PLA sering terasa kendur seminggu kemudian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan konstitutif viskoelastisitas Burgers atau Kelvin-Voigt lanjut.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan replikasi durasi uji Bab 12; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menguji klem pegas plastik hanya selama 30 detik lalu menganggapnya aman menempel terus selama berbulan-bulan.</p>
  </details>
  <details>
  <summary><h3>E. Uji Kupon Sederhana di Bengkel untuk Mengkalibrasi Kekuatan Printer Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembuatan batang uji lentur kecil untuk mengetahui kapasitas aktual mesin dan filamen yang sedang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dan menjalankan uji lentur tiga titik sederhana pada kupon uji bengkel sebelum mencetak struktur utama.</p>
  <h4>Poin bahasan</h4><p>Geometri kupon sederhana (mis. batang 100 × 15 × 4 mm); pencetakan dua orientasi (datar XY dan berdiri Z); pengujian pembebanan bertahap menggunakan anak timbangan/botol air dan neraca; pemanfaatan data uji sendiri untuk menyetel SF realistis.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lentur maksimum uji tiga titik: σ_3t = (3·F·L_s) / (2·b·h²), dengan L_s = jarak antar-tumpuan (span).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cetak 2 kupon arah XY dan 2 kupon arah Z dengan pengaturan slicer persis sama dengan produk. 2. Letakkan di dua tumpuan berjarak L_s = 80 mm. 3. Tambahkan beban bertahap di tengah hingga patah (dalam ruang berpelindung). 4. Hitung σ_3t rata-rata untuk mengonfirmasi mutu ikatan lapisan filamen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kupon Z (b = 15 mm, h = 4 mm, L_s = 80 mm) patah pada F = 3,5 N, maka σ_3t,Z = (3 × 3,5 × 80) / (2 × 15 × 16) = 1,75 MPa - menandakan masalah serius pada suhu nosel terlalu rendah atau filamen lembap sebelum Anda sempat mencetak prototipe besar! Latihan: hitung σ_3t jika kupon XY patah pada F = 90 N.</p>
  <h4>Batas Cakupan</h4><p>Uji kupon bengkel bersifat penyaringan mutu internal; tidak menggantikan uji tarik standar ASTM D638 di laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menyiapkan kesiapan verifikasi struktur sebelum pengujian manusia di Bab 11; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua gulungan filamen merek berbeda selalu memiliki ikatan lapisan yang sama kuat tanpa pernah menguji sampel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Mock-up Ergonomi Ukuran Penuh dan Uji Antarmuka Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pengujian interaksi tubuh manusia terhadap bentuk fisik produk (pegangan, tombol, panel kendali, dan kenyamanan pakai) pada skala 1:1.</p>
  <details>
  <summary><h3>A. Merancang Mock-up Ergonomi Ukuran Penuh dari Bahan Murah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perakitan cepat model pegangan atau perangkat berukuran penuh untuk diuji langsung oleh tangan pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun mock-up ergonomi berdimensi tepat dengan simulasi massa dan pusat gravitasi (CG) yang realistis.</p>
  <h4>Poin bahasan</h4><p>Bahan pilihan (busa XPS, kayu ringan, pipa PVC, tanah liat industri); penyesuaian massa menggunakan pemberat internal (pasir, mur baja, baterai bekas) agar sesuai berat produk asli; penandaan titik pusat massa (center of gravity).</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi massa mock-up ergonomi yang baik berada dalam ±10% dari estimasi massa produk akhir m_target; posisi pusat massa (CG) dijaga dalam ±15 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan m_target dan perkiraan lokasi CG dari CAD. 2. Buat rongga di dalam model busa XPS. 3. Isi pemberat hingga timbangan menunjukkan m_target ±10% dan titik keseimbangan jari cocok dengan CG. 4. Rapikan sudut tajam dengan amplas halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Prototipe setrika uap nirkabel dari busa XPS hanya bermassa 40 g; dengan menyelipkan pelat baja bekas di dasar sehingga total massa menjadi 1,10 kg, pengguna segera merasakan momen puntir pergelangan tangan saat ujung setrika diangkat. Latihan: tentukan cara meniru distribusi massa bor tangan baterai 1,5 kg pada model kayu/busa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis postur ergonomis industri (RULA/REBA) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menerapkan skala 1:1 dari Bab 6F dan media busa Bab 3B; merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menguji kenyamanan gagang alat berat selama 10 menit menggunakan model kosong yang sangat ringan.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Antropometri Dasar: Menguji untuk Persentil 5 hingga Persentil 95</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan variasi ukuran tangan/tubuh responden agar desain nyaman bagi rentang pengguna luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji jangkauan dan genggaman yang mencakup tangan kecil (persentil ke-5) dan tangan besar (persentil ke-95).</p>
  <h4>Poin bahasan</h4><p>Konsep rentang antropometri dasar (mengapa desain untuk 'rata-rata' sering gagal); penyesuaian ukuran gagang power grip (diameter nyaman umumnya 30–40 mm untuk dewasa); pengujian jangkauan ibu jari ke tombol utama; pengujian dengan sarung tangan kerja bila produk dipakai di bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar genggaman kunci (grip span) maksimum alat tekan dua gagang sebaiknya tidak melampaui 65–75 mm saat posisi terbuka bagi pengguna persentil ke-5.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rekrut minimal 1 pengguna bertangan kecil, 1 sedang, dan 1 besar. 2. Amati apakah ujung jari saling bertabrakan atau kesulitan menjangkau pelatuk. 3. Jika produk dipakai di bengkel/medis, ulangi seluruh gerakan sambil mengenakan sarung tangan kerja standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuas pemotong dahan dengan bentang buka 95 mm terasa nyaman bagi teknisi bertangan besar, tetapi pengguna bertangan kecil harus memakai dua tangan untuk menutupnya; mempersempit sudut buka ke bentang 70 mm memungkinkan operasi satu tangan bagi semua responden. Latihan: daftar tiga ukuran tubuh yang relevan saat menguji mock-up helm proyek.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak memuat tabel antropometri populasi lengkap; gunakan data standar ergonomi nasional/internasional yang terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Mendukung uji pengguna bukan perancang di Bab 11E; merujuk pada Ullman (2018) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji prototipe gagang di tangan sang perancang sendiri dan berasumsi semua orang merasa sama nyamannya.</p>
  </details>
  <details>
  <summary><h3>C. Prototipe Antarmuka Pengguna dari Kertas dan Layar untuk Produk Berpanel Kendali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengujian tata letak tombol, dial, layar, dan hierarki informasi sebelum membuat PCB atau cangkang mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuat prototipe kertas (paper prototyping) dan panel datar skala 1:1 untuk menguji kejelasan operasi produk mekanik-elektrik.</p>
  <h4>Poin bahasan</h4><p>Mencetak panel kendali 1:1 di kertas/karton; simulasi klik menggunakan tombol tempel atau teknik Wizard-of-Oz (operator mengganti kartu layar saat pengguna menekan tombol); uji keterbacaan label dari jarak kerja nyata dan pencahayaan redup.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran font label instruksi darurat dan kontrol utama harus memenuhi jarak baca desain (umumnya tinggi huruf ≥ 3–4 mm untuk jarak baca lengan 500 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cetak tiga alternatif tata letak tombol skala 1:1. 2. Tempel di permukaan boks karton sesuai tinggi posisi pakai asli. 3. Beri skenario tugas ('Nyalakan mode suhu sedang lalu hentikan darurat'). 4. Catat keraguan, salah tekan, atau waktu tunggu sebelum pengguna menemukan tombol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada panel kendali pompa air portabel, prototipe kertas menyingkap bahwa tombol 'STOP' terlalu dekat dengan tombol 'RESET TIMER' dan memiliki ukuran identik. Memisahkan jaraknya 30 mm dan mewarnai merah mengurangi kesalahan tekan dari 3 dari 5 responden menjadi 0. Latihan: buat rancangan tata letak panel kertas untuk mesin pemanas air meja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengembangan antarmuka perangkat lunak seluler/web UI/UX kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prototipe LL Bab 4A dan pencegahan bias Bab 4F; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung merancang PCB dan mencetak panel aluminium anodisasi sebelum urutan tombol pernah dicoba pengguna awam.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Tumbukan, Ruang Akses Servis, dan Pemeriksaan Titik Jepit Tangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengujian ruang gerak tangan dan kunci pas di sekitar komponen dalam rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi apakah tangan teknisi beserta alat perkakas dapat masuk, memutar baut, dan keluar tanpa terjepit.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan ruang lingkar kunci pas/obeng; identifikasi titik jepit (pinch points) pada engsel atau penutup lipat; uji pelepasan filter atau baterai menggunakan mock-up sederhana; pencatatan goresan kapur atau cat pada area yang bergesekan dengan punggung tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelonggaran akses praktis minimum untuk telapak tangan rata umumnya ≥ 50 mm dan ruang ayunan obeng/kunci pas mengikuti sudut putar minimal 30°–60° per langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rakit model rangka atau ruang dalam skala 1:1 dari karton/kayu. 2. Minta teknisi melepas dan memasang kembali komponen servis (mis. saringan udara). 3. Tandai bagian tepi rangka yang menyentuh buku jari atau membutuhkan posisi pergelangan tangan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun di CAD baut pengikat motor terlihat jelas, uji tangan pada mock-up karton membuktikan tidak ada cukup ruang untuk memasukkan obeng sepanjang 150 mm akibat terhalang pipa keluar. Menggeser posisi baut 20 mm ke luar menyelesaikan masalah sebelum pelat logam dipotong. Latihan: evaluasi tiga titik akses servis pada unit penyedot debu meja.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian bahaya mesin resmi sesuai standar ISO 12100 (lihat Buku 65).</p>
  <h4>Keterkaitan</h4><p>Menjembatani ergonomi pemakaian dengan desain perawatan (DfM/DfS) Buku 64–65; merujuk pada Ullman (2018) Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ruang gerak dengan pandangan kamera CAD tanpa memodelkan volume tangan dan panjang perkakas nyata.</p>
  </details>
  <details>
  <summary><h3>E. Uji Pakai Prototipe oleh Bukan Perancang (Think-Aloud User Test)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengumpulan temuan objektif dengan mengamati orang awam yang belum pernah melihat produk sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfasilitasi sesi uji pakai 15 menit yang bebas arahan berlebihan untuk mengungkap kesalahan pakai (misuse) alami.</p>
  <h4>Poin bahasan</h4><p>Mengapa perancang buta terhadap kekurangan karyanya sendiri ('curse of knowledge'); protokol think-aloud (meminta pengguna menyuarakan apa yang dipikirkan); aturan fasilitator diam (tidak memberi petunjuk saat pengguna bingung); pencatatan titik macet, salah arah putar, dan komentar spontan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keberhasilan tugas pertama (first-attempt success rate) = (Jumlah responden menyelesaikan tugas tanpa bantuan) / (Total responden) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan 2–3 tugas realistis tanpa membocorkan tombol/cara kerja. 2. Rekam tangan/suara (atas izin responden) atau tugaskan satu pencatat terpisah. 3. Tahan diri untuk tidak menyelamatkan responden selama 60 detik pertama saat mereka tampak ragu. 4. Urutkan temuan dari yang paling fatal/berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5 responden bukan perancang yang diminta memasang saringan kopi pada prototipe baru, 4 orang mencoba memutarnya berlawanan arah jarum jam karena tidak ada penanda panah. Menambahkan segitiga penunjuk dan bunyi 'klik' memperbaiki tingkat keberhasilan dari 20% menjadi 100%. Latihan: susun tiga skenario tugas netral untuk menguji kotak makan kedap udara.</p>
  <h4>Batas Cakupan</h4><p>Pengujian skala kecil (3–5 orang) efektif menemukan hambatan besar secara cepat tetapi bukan survei statistik populasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan protokol netral Bab 4F dan menjadi bahan arsip Bab 16; merujuk pada Ulrich dkk. (2020) Bab 14 & Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan seluruh cara kerja alat secara rinci sebelum uji dimulai, lalu merasa senang ketika responden berhasil mengikutinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Replikasi Kondisi Penggunaan Nyata dalam Pengujian Prototipe Bengkel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara meniru gaya, lingkungan, suhu, kelembapan, dan keausan awal secara sederhana di bengkel agar hasil uji prototipe tetap relevan dengan pemakaian nyata.</p>
  <details>
  <summary><h3>A. Menerjemahkan Skenario Pemakaian Nyata menjadi Profil Pembebanan Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada identifikasi beban normal, beban puncak, dan beban salah pakai (misuse) ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun profil beban uji bertahap dari kondisi pakai harian menjadi parameter gaya/torsi terukur di meja uji.</p>
  <h4>Poin bahasan</h4><p>Perbedaan beban statis, beban dinamis/kejut, dan beban torsi kombinasi; penentuan arah gaya terburuk (off-axis loading); estimasi gaya tangan manusia tipikal (dorong/tarik/putar); pemanfaatan ember berisi air/pasir, katrol, dan timbangan digital sebagai alat pembeban murah.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya akibat massa pemberat terukur: F = m · g, dengan g = 9,81 m/s² (mis. 10 liter air ≈ 10 kg ≈ 98,1 N).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan tiga skenario terberat selama pemakaian harian. 2. Ukur atau perkirakan arah dan besar gaya maksimum tiap skenario. 3. Rakit dudukan rig sederhana yang menahan prototipe pada posisi pakai nyata. 4. Terapkan beban bertahap 25% → 50% → 75% → 100% dan catat lendutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengguna membuka kait tutup kotak perkakas dengan gaya rata-rata 30 N, tetapi saat terburu-buru menarik miring hingga 65 N. Menguji prototipe hanya dengan gaya lurus 30 N gagal menangkap patahnya telinga engsel saat tarikan miring. Latihan: susun profil beban uji 3 tahap untuk gagang payung lipat saat angin kencang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian getaran acak spektral atau uji tabrakan berkecepatan tinggi sesuai standar industri (ranah Buku 67).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rencana uji Bab 2C; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menekan prototipe dengan tangan sendiri secara acak lalu mencatat 'sudah terasa kuat' tanpa mencatat gaya newton terukur.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi Suhu, Kelembapan, dan Paparan Bahan Rumah Tangga/Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengujian lingkungan sederhana yang dapat dilakukan tanpa ruang iklim (environmental chamber) mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji paparan cepat untuk mengetahui penurunan kekuatan, pemuaian, atau korosi awal prototipe.</p>
  <h4>Poin bahasan</h4><p>Uji panas ruang terbatas (kotak insulasi + lampu pijar/hair dryer terpantau termokopel atau jemur mobil tertutup pada 50–65 °C); uji percikan air dan kelembapan; uji kontak cairan nyata (minyak goreng, sabun, pelarut ringan) pada gasket dan label; pemeriksaan delaminasi atau perubahan warna.</p>
  <h4>Definisi &amp; notasi</h4><p>Pantau kenaikan suhu ΔT = T_uji − T_ruang dan catat lama paparan (t_papar, mis. 2 jam) serta pemulihan setelah kembali ke suhu ruang 23 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih faktor lingkungan yang paling mungkin merusak produk saat dipakai. 2. Paparkan prototipe sesuai skenario terburuk harian (mis. 60 °C selama 2 jam untuk produk outdoor). 3. Biarkan dingin lalu uji ulang dimensi dan fungsi kuncinya dibandingkan kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Boks sensor taman cetak PLA diletakkan di bawah matahari siang dalam kotak akrilik tertutup (suhu mencapai 58 °C); dalam 90 menit, dinding 2 mm tempat baut terpasang melengkung 1,8 mm sehingga segel tutup terbuka. Latihan: rancang uji paparan cepat minyak dan air sabun untuk pegangan pisau dapur prototipe.</p>
  <h4>Batas Cakupan</h4><p>Uji paparan sederhana tidak menggantikan uji penuaan dipercepat (accelerated weathering/UV) berbasis standar ASTM/ISO pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan data muai termal Bab 8A; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menguji semua produk luar ruang hanya di ruangan ber-AC 22 °C sehingga cacat pelunakan polimer baru ketahuan saat sampai di tangan pelanggan.</p>
  </details>
  <details>
  <summary><h3>C. Uji Siklus Awal (Early Cycle Testing) dan Pengamatan Keausan Dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjalankan puluhan hingga ratusan siklus buka-tutup untuk menemukan masalah gesekan atau kelonggaran dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji siklus mekanis sederhana secara manual atau bantuan aktuator murah guna mendeteksi keausan kontak dan bunyi gesek.</p>
  <h4>Poin bahasan</h4><p>Perbedaan uji siklus awal (50–500 siklus di bengkel, Buku 66) vs uji ketahanan penuh (10.000–100.000 siklus, Buku 67); indikasi kegagalan dini: serbuk plastik halus di engsel, suara berderit, baut mengendur, pegas berubah posisi; pengamatan suhu akibat gesekan pada laju cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju uji siklus tidak boleh jauh melampaui frekuensi pakai nyata bila berisiko menimbulkan panas gesekan buatan (heating artifact) pada polimer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan target siklus awal (mis. 200 siklus untuk tutup berengsel). 2. Lakukan jeda inspeksi visual dan ukur celah setiap 50 siklus. 3. Periksa munculnya serbuk aus, retak rambut, atau suara berubah. 4. Beri penanda garis cat (torque stripe) pada kepala baut untuk mendeteksi putaran kendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji 200 siklus pengunci meja lipat cetak PETG, mulai siklus ke-80 muncul bunyi decit dan serbuk putih di poros pin baja; setelah siklus ke-200 diameter lubang membesar 0,35 mm. Solusi: tambahkan bushing kuningan COTS. Latihan: susun jadwal inspeksi 4 tahap untuk uji 300 siklus tombol sakelar mekanis.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan untuk memprediksi umur pakai (MTBF atau distribusi Weibull - ranah keandalan Buku 65).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12A dengan transisi pengujian DVP&R di Buku 67 (Bab 17); merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menguji mekanisme plastik pada kecepatan motor tinggi hingga meleleh karena panas gesek yang tidak pernah terjadi pada pemakaian tangan normal.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Getaran, Jatuh Ringan, dan Penanganan Transportasi Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyaringan dini cacat sambungan kendor dan komponen dalam yang terlepas saat terjatuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji jatuh rendah yang terkendali dan terkunci orientasinya untuk mengevaluasi ketahanan perakitan prototipe.</p>
  <h4>Poin bahasan</h4><p>Penentuan tinggi jatuh realistis sesuai skenario pakai (meja kerja 0,7–0,9 m; genggaman tangan 1,0–1,2 m); pengujian pada 6 orientasi wajah/tepi/sudut kritis; permukaan tumbukan kaku yang konsisten (mis. pelat kayu keras atau lantai beton tipis); inspeksi komponen internal setelah tiap jatuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi potensial tumbukan: E_p = m · g · h (mis. perangkat 0,5 kg jatuh dari 1,0 m menghasilkan energi 4,905 J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji komponen elektronik/beban tiruan (dummy mass) terlebih dahulu bila prototipe utama mahal. 2. Gunakan rangka pemandu jatuh sederhana agar sudut tumbukan konsisten. 3. Ambil foto dan uji fungsi penuh setelah setiap kejadian jatuh. 4. Catat apakah kerusakan terjadi pada casing atau pada baut pengikat dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah alat ukur genggam bermassa 0,40 kg dijatuhkan dari tinggi 1,0 m (E_p = 3,924 J) pada posisi miring sudut. Cangkang ABS tidak retak, tetapi klip baterai internal terlepas akibat goncangan kejut. Penambahan bantalan busa EVA 3 mm segera mengatasi masalah tersebut. Latihan: hitung energi tumbukan untuk perangkat 1,2 kg yang jatuh dari meja 0,80 m.</p>
  <h4>Batas Cakupan</h4><p>Uji jatuh bengkel adalah penyaringan awal; tidak menggantikan standar uji jatuh kemasan ISTA atau IEC 60068-2-31 pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan aturan keamanan pecahan Bab 15; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjatuhkan prototipe hanya ke atas karpet empuk sehingga terlihat tahan banting lalu pecah saat jatuh pertama kali di lantai keramik.</p>
  </details>
  <details>
  <summary><h3>E. Mengenali Kesenjangan antara Uji Bengkel dan Kondisi Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kejujuran teknis saat melaporkan keterbatasan simulasi bengkel agar tim tidak terlalu percaya diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar kesenjangan (fidelity gap list) yang menjelaskan perbedaan kondisi uji prototipe dibanding pemakaian nyata.</p>
  <h4>Poin bahasan</h4><p>Daftar perbedaan umum: material berbeda (PLA vs cetakan injeksi), suhu tetap 23 °C vs luar ruang lembap, tanpa debu/pasir, tanpa kelelahan jangka panjang, operator uji yang terlalu hati-hati dibanding pengguna nyata; prioritas kesenjangan yang harus ditutup di Buku 67.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim 'Lulus' pada laporan prototipe wajib disertai catatan batas kondisi uji (C_uji) yang belum terwakili.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan setiap baris skenario penggunaan nyata terhadap setup rig uji bengkel. 2. Tandai aspek yang belum tertiru sebagai 'BELUM DIUJI'. 3. Pindahkan item 'BELUM DIUJI' yang berisiko tinggi menjadi agenda utama rencana DVP&R di Buku 67.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan uji dudukan sepeda motor mencatat: 'Lulus beban statis 150 N pada PLA di suhu 23 °C. BELUM DIUJI: getaran kontinu mesin, panas terjemur 65 °C, dan paparan hujan/UV'. Catatan ini mencegah manajemen salah menganggap produk sudah siap jual. Latihan: tulis tiga item kesenjangan uji untuk prototipe alat pengaduk cat elektrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis ketidakpastian propagasi kesalahan pengukuran lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi masukan bagi dokumen serah terima Bab 17; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan kondisi pengujian yang disederhanakan sehingga pimpinan mengira prototipe telah lolos seluruh kondisi lapangan ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Penentuan Jumlah Sampel Prototipe dan Pengambilan Keputusan Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan matematika probabilitas dasar di balik ukuran sampel kecil (n = 1 sampai n = 10) agar perancang memahami risiko tersembunyi ketika memutuskan dari sedikit sampel.</p>
  <details>
  <summary><h3>A. Bahaya dan Kewajaran Mengambil Keputusan dari Satu Sampel (n = 1)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan n = 1 cukup untuk membuktikan kegagalan konsep tetapi tidak cukup untuk membuktikan keandalan populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kesimpulan yang sah versus kesimpulan berlebihan ketika hanya memiliki satu unit prototipe.</p>
  <h4>Poin bahasan</h4><p>Kuatnya bukti negatif dari n = 1 (jika komponen patah karena desain jelas salah atau interferensi geometri CAD, satu sampel sudah cukup untuk merevisi); lemahnya bukti positif dari n = 1 (tidak menangkap variasi ukuran cetak, cacat bahan, atau perbedaan perilaku pengguna); strategi membagi anggaran antara 1 unit besar versus 3 unit komponen kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas menemukan setidaknya 1 cacat acak dengan peluang cacat p pada n sampel: P = 1 − (1 − p)ⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan n = 1 untuk memeriksa geometri dasar, perakitan CAD, dan fenomena deterministik. 2. Jangan gunakan n = 1 untuk menyatakan 'tingkat cacat rendah' atau 'semua pengguna suka'. 3. Bila hasil n = 1 mendekati batas (margin M_p < +15%), wajib tambah sampel ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu mekanisme memiliki peluang cacat acak tersembunyi p = 0,10 (10%), menguji hanya n = 1 sampel memberi peluang deteksi hanya 10,0% (90% kemungkinan cacat lolos tak terdeteksi!). Bahkan dengan n = 3 peluangnya baru 27,1%. Latihan: jelaskan mengapa satu sampel macet akibat panjang poros 2 mm terlalu pendek sudah cukup menjadi bukti untuk merevisi CAD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian hipotesis parametrik (uji t, chi-square) - ranah cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan uji A/B Bab 5D dan penentuan jumlah sampel Bab 13B; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan desain yang memiliki margin sangat tipis hanya karena satu-satunya sampel yang dicetak kebetulan tidak patah.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Peluang Deteksi Cacat untuk n = 1, 3, 5, dan 10 Sampel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perhitungan cepat binomial sederhana untuk menyeimbangkan anggaran sampel terhadap kepercayaan deteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung jumlah sampel minimum n yang dibutuhkan untuk mendeteksi cacat dengan peluang p pada tingkat kepercayaan C tertentu.</p>
  <h4>Poin bahasan</h4><p>Rumus P = 1 − (1 − p)ⁿ dan inversnya n = ⌈ln(1 − C) / ln(1 − p)⌉; tabel cepat n untuk C = 90% dan C = 95%; pemahaman intuitif mengapa cacat besar (p = 0,50) cepat tertangkap oleh n = 3–5 sedangkan cacat jarang (p = 0,10) menuntut sampel jauh lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah sampel minimum untuk menangkap ≥ 1 cacat dengan kepercayaan C: n = ceil(ln(1 − C) / ln(1 − p)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tingkat keparahan cacat dan estimasi peluang kejadian p yang tidak boleh lolos. 2. Hitung n menggunakan rumus logaritma. 3. Jika biaya n unit melebihi anggaran prototipe, fokuskan sampel ganda hanya pada sub-bagian kritis murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 0,25: n = 1 memberi P = 25,0%; n = 3 → 57,8%; n = 5 → 76,3%; n = 10 → 94,4%. Untuk p = 0,50: n = 1 → 50,0%; n = 3 → 87,5%; n = 5 → 96,9%; n = 10 → 99,9%. Untuk mencapai kepercayaan 90% pada p = 0,10 diperlukan n = 22 (kepercayaan 95%: n = 29); untuk p = 0,20 diperlukan n = 11 (95%: n = 14); untuk p = 0,30 diperlukan n = 7 (95%: n = 9). Latihan: hitung peluang deteksi cacat p = 0,10 untuk n = 5 sampel.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sampel independen dan memiliki peluang cacat identik (i.i.d.).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 13A dan membatasi jumlah prototipe mahal di Bab 13C; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah sampel dari 1 menjadi 3 secara otomatis menjamin kepastian 99% produk bebas cacat.</p>
  </details>
  <details>
  <summary><h3>C. Mengalokasikan Anggaran Sampel: Banyak Sampel Murah vs Sedikit Sampel Mahal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi portofolio sampel agar variasi mekanis dan manusia tetap terlihat tanpa menghabiskan anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memecah anggaran prototipe menjadi kombinasi unit parsial jamak dan unit terpadu tunggal.</p>
  <h4>Poin bahasan</h4><p>Pola piramida sampel: banyak mock-up/kupon murah (n = 5–10), beberapa modul WL (n = 2–3), dan sedikit prototipe menyeluruh Alpha (n = 1–2); pengaruh biaya tetap (setup/perkakas) versus biaya variabel per unit (filamen/bahan).</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya batch: C_batch = C_setup + n · C_unit; saat C_unit kecil (mis. cetak fitur snap-fit Rp5.000), menambah n dari 1 ke 5 hanya menambah Rp20.000 namun melipatgandakan kejelasan variasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung C_setup dan C_unit tiap kandidat uji. 2. Naikkan jumlah n pada tahap berbiaya C_unit rendah untuk menangkap sebaran toleransi dan retak. 3. Batasi n = 1–2 pada rakitan CNC mahal setelah risiko utama sudah teredam.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan anggaran Rp300.000: daripada memesan 2 unit utuh CNC, cetak 5 pasang klip uji torsi (Rp50.000), 2 rangka kayu/akrilik WL (Rp100.000), dan 1 unit Alpha terpadu (Rp150.000). Latihan: usulkan pembagian sampel untuk anggaran Rp500.000 pada proyek penjepit meja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis finansial produksi massal (ranah Buku 68).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan ekonomi iterasi di Bab 14; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan 100% anggaran pada satu sampel mewah tunggal sehingga tidak ada dana tersisa untuk memperbaiki cacat pertama yang ditemukan.</p>
  </details>
  <details>
  <summary><h3>D. Menangkap Variasi Antar-Unit dan Pengaruh Operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencatatan sebaran nilai (rentang min–maks) dibanding hanya menulis satu angka rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali apakah kegagalan disebabkan oleh kelemahan desain atau oleh ketidakstabilan proses pembuatan prototipe.</p>
  <h4>Poin bahasan</h4><p>Penyebab sebaran pada prototipe: perbedaan kelembapan filamen, suhu pelat, keausan mata bor, atau cara operator merakit/mengencangkan baut; pentingnya mencatat nilai minimum, median, dan maksimum; membedakan variasi antar-unit dengan variasi pembacaan alat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran relatif sederhana (rentang ternormalisasi): R_rel = (X_max − X_min) / X_rata × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika menguji n ≥ 3 sampel, catat seluruh nilai individu (jangan langsung dirata-rata). 2. Hitung R_rel. 3. Bila R_rel > 20% pada komponen identik, periksa dulu konsistensi perakitan atau cacat cetak sebelum mengubah geometri CAD.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga klip identik diuji patah pada 28 N, 31 N, dan 14 N (R_rel = 69,9%). Investigasi menunjukkan klip ketiga tercetak saat gulungan filamen kusut dan menghasilkan celah lapisan di tengah. Tanpa memeriksa sebaran individu, rata-rata 24,3 N akan menyesatkan tim. Latihan: hitung R_rel untuk hasil uji 42 N, 45 N, dan 41 N.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram kendali SPC (X-bar/R chart) manufaktur massal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pencatatan log iterasi Bab 5B; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghapus satu hasil uji yang aneh ('outlier') tanpa menyelidiki apakah itu menandakan masalah manufaktur nyata.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Keputusan Praktis: Kapan Mengulang Uji dengan Sampel Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kriteria objektif untuk menentukan apakah tim perlu mencetak sampel tambahan atau langsung merevisi CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan pohon keputusan tiga cabang (Lanjut / Tambah Sampel / Revisi Desain) berdasarkan margin M_p dan sebaran R_rel.</p>
  <h4>Poin bahasan</h4><p>Tiga kondisi keputusan: (1) M_p besar (≥ +20%) dan variasi kecil → Lanjut; (2) M_p negatif tegas (< 0%) atau cacat geometri jelas → langsung Revisi CAD tanpa buang sampel baru; (3) M_p berada di zona abu-abu (0% sampai +15%) atau R_rel > 20% → tambah 2–3 sampel untuk kepastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona abu-abu margin uji awal didefinisikan sebagai 0% ≤ M_p < +15% pada prototipe bermaterial analog.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Plot nilai uji individu terhadap garis ambang A_c. 2. Identifikasi letak titik minimum terhadap A_c. 3. Ikuti pohon keputusan Lanjut/Tambah/Revisi dan catat alasannya pada log iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika target kekuatan dudukan adalah 100 N dan satu sampel prototipe patah pada 104 N (M_p = +4,0%), berada di zona abu-abu; wajib uji tambahan atau perkuat rusuk sebelum berpindah ke tahap berikutnya. Latihan: tentukan keputusan untuk hasil uji 130 N, 65 N, dan 108 N terhadap target 100 N.</p>
  <h4>Batas Cakupan</h4><p>Aturan persentase margin bersifat heuristik praktis bengkel; komponen kritis keselamatan wajib mengikuti standar kode resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar ke ekonomi iterasi terlambat di Bab 14; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Terus mencetak ulang desain yang sama hingga lima kali berharap salah satu sampelnya lolos meskipun masalah dasarnya ada di geometri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ekonomi Iterasi Terlambat dan Strategi Pengujian Berbiaya Rendah di Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa biaya perubahan desain meningkat tajam seiring berjalannya proyek dan bagaimana membalik kurva risiko melalui eksperimen murah lebih dini.</p>
  <details>
  <summary><h3>A. Kurva Biaya Perubahan Desain (Aturan Eskalasi 1x–10x–100x)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada prinsip bahwa menemukan kesalahan di kertas atau busa jauh lebih murah daripada setelah perkakas logam dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung perkiraan dampak biaya penundaan pengujian berdasarkan fase proyek.</p>
  <h4>Poin bahasan</h4><p>Perbandingan biaya memperbaiki cacat geometri pada fase sketsa/CAD (1×), fase prototipe cepat cetak 3D/kayu (5×–10×), fase perkakas/cetakan injeksi (50×–100×), dan fase produk sudah di pasar (100×+); konsep 'front-loading' pembelajaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengali eskalasi biaya perubahan C_perubahan(fase) = C_dasar × k_fase (di mana k_fase naik secara eksponensial setelah pembekuan desain/tooling).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi fitur yang jika salah nanti membutuhkan modifikasi cetakan atau penarikan produk (recall). 2. Geser pengujian fitur tersebut ke fase paling awal dengan media termurah. 3. Hitung perbandingan biaya uji dini vs perkiraan biaya perbaikan terlambat sebagai dasar persetujuan anggaran prototipe.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan sudut pegangan tidak nyaman saat masih berbentuk model busa membutuhkan biaya Rp30.000 (1 jam). Jika baru ditemukan setelah cetakan injeksi baja selesai dikerjakan, modifikasi cetakan dan penundaan peluncuran dapat menelan biaya puluhan juta rupiah. Latihan: urutkan tiga perubahan desain dari paling murah ke paling mahal untuk proyek casing blender.</p>
  <h4>Batas Cakupan</h4><p>Angka pengali bersifat ilustrasi strategis pengembangan produk, bukan tabel harga vendor cetakan injeksi (ranah Buku 68).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A–1C ke strategi pengujian cepat Bab 5; merujuk pada Ullman (2018) Bab 4 & Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembuatan prototipe awal sebagai 'pemborosan biaya' lalu mengorbankannya demi segera memesan perkakas produksi.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Biaya Informasi (Cost of Information vs Cost of Mistake)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kerangka sederhana menilai apakah suatu prototipe layak dibuat berdasarkan risiko kerugian yang dicegah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan biaya pembuatan prototipe terhadap nilai risiko keputusan yang akan dihindari.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan kunci sebelum membeli bahan: 'Keputusan mahal apa yang akan berubah jika hasil uji ini gagal?'; jika jawabannya 'tidak ada', prototipe tidak perlu dibuat; memprioritaskan eksperimen yang memberi pengurangan ketidakpastian terbesar per rupiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai ekonomis kasar eksperimen: Nilai_uji ≈ P_gagal × C_salah − C_prototipe (layak dilakukan bila bernilai positif besar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Taksir kemungkinan konsep awal memiliki cacat tersembunyi (P_gagal). 2. Taksir kerugian jika cacat itu lolos ke tahap selanjutnya (C_salah). 3. Bandingkan dengan biaya prototipe terfokus (C_prototipe). 4. Prioritaskan eksperimen dengan selisih terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah klip penahan motor berpotensi meleset dengan peluang P_gagal = 0,30; jika lolos ke pesanan CNC, kerugian pengerjaan ulang adalah C_salah = Rp2.000.000 (risiko ekspektasi Rp600.000). Membuat uji cetak 3D parsial seharga C_prototipe = Rp25.000 menghasilkan nilai bersih sangat positif Rp575.000. Latihan: hitung kelayakan uji segel karet Rp80.000 jika risiko kebocoran lolos bernilai Rp1.500.000 dengan peluang 0,25.</p>
  <h4>Batas Cakupan</h4><p>Hanya digunakan untuk memprioritaskan urutan eksperimen prototipe, bukan valuasi proyek modal korporat.</p>
  <h4>Keterkaitan</h4><p>Mendukung seleksi rencana prototipe di Bab 2 dan alokasi sampel Bab 13C; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat prototipe berbiaya Rp500.000 hanya untuk memeriksa hal yang tidak akan mengubah desain apa pun.</p>
  </details>
  <details>
  <summary><h3>C. Menghemat Waktu dengan Prototipe Paralel dan Persiapan Pra-Rakit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemotongan waktu siklus dengan menjalankan tugas yang tidak saling bergantung secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan jalur paralel antara pengadaan komponen COTS, cetak 3D, dan pembuatan rig uji bengkel.</p>
  <h4>Poin bahasan</h4><p>Memisahkan antrean: memesan komponen COTS lebih awal saat CAD detail belum 100% selesai; menyiapkan rig penguji beban sambil printer bekerja semalaman; menggunakan dua printer meja kecil dibanding satu mesin industri antre panjang; pemangkasan waktu diam (idle time).</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan jadwal ΔT = T_seri − T_paralel; sering kali memangkas waktu putaran 30%–50% tanpa menambah biaya bahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar semua tugas satu putaran (Bab 2D). 2. Pisahkan tugas yang tidak menunggu keluaran tugas lain (mis. pembelian baut dan pembuatan dudukan uji). 3. Jalankan tugas tersebut secara paralel selama mesin cetak beroperasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Daripada menunggu cetak 3D 10 jam selesai baru berangkat membeli baut M6 dan menyusun neraca gantung, teknisi menyiapkan rig uji selama jam cetak sehingga pengujian dimulai 15 menit setelah benda dingin. Latihan: buat peta jalur paralel sederhana untuk satu putaran prototipe dudukan kipas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi jadwal produksi pabrik (line balancing).</p>
  <h4>Keterkaitan</h4><p>Memperkuat manajemen T_siklus di Bab 2D; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan seluruh langkah prototipe secara berurutan ketat satu per satu padahal beberapa komponen dapat dibeli lebih dulu.</p>
  </details>
  <details>
  <summary><h3>D. Modularitas dan Strategi Penggantian Cepat Komponen Uji (Quick-Swap)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merancang dudukan uji yang memungkinkan hanya bagian kecil yang patah/direvisi diganti tanpa mencetak ulang rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang antarmuka baut standar antara rangka utama dan bagian yang sedang diiterasi.</p>
  <h4>Poin bahasan</h4><p>Memisahkan bagian stabil (rangka, motor, pegangan) dari bagian eksperimental (mata pisau, klip pengunci, nozzle); penggunaan pelat adaptor berlubang standar (mis. pola grid M4/M5); pemanfaatan bagian modular mengurangi limbah plastik dan mempercepat iterasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio bagian yang diganti: r_ganti = V_modul_uji / V_total_rakitan (target ideal r_ganti ≤ 0,25).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi fitur yang paling mungkin mengalami ≥ 3 kali revisi. 2. Jadikan fitur itu sebagai sisipan (insert/cartridge) yang dibaut ke badan utama. 3. Pastikan revisi berikutnya hanya mencetak ulang sisipan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji nozel penyemprot cairan, badan pompa dan tangki dipertahankan sebagai rangka tetap, sementara ujung nozel dipasang memakai ulir/baut cepat. Setiap revisi lubang hanya mencetak ulang nozel seberat 8 g (15 menit) alih-alih satu badan 140 g. Latihan: rancang sambungan quick-swap untuk menguji tiga bentuk kait kunci pintu.</p>
  <h4>Batas Cakupan</h4><p>Pastikan sambungan modular tidak memperkenalkan kelonggaran goyang yang mengacaukan hasil uji lentur atau getaran.</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik potongan parsial Bab 5E; merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengelem permanen komponen eksperimental ke rangka utama sehingga seluruh rakitan harus dibuang ketika satu bagian kecil berubah.</p>
  </details>
  <details>
  <summary><h3>E. Mengelola Sisa Bahan, Kegunaan Ulang Komponen, dan Etika Limbah Prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengurangan limbah plastik cetak 3D, pemanfaatan kembali komponen COTS, dan pemilahan bahan akhir uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan praktik ramah lingkungan di bengkel prototipe selaras dengan semangat DfE Buku 65.</p>
  <h4>Poin bahasan</h4><p>Daur ulang internal COTS (motor, baut, bantalan, profil aluminium); penyimpanan potongan akrilik/busa bekas untuk mock-up kecil berikutnya; pemilahan limbah PLA/PETG/ABS dari limbah resin B3; membatasi pencetakan 'gaya pamer' yang tidak menjawab pertanyaan uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat jumlah unit yang benar-benar dibutuhkan per putaran; pemborosan bahan akibat cetak gagal/duplikat tidak produktif dijaga seminimal mungkin (target < 15% massa total).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bongkar prototipe yang sudah selesai diarsipkan (setelah difoto lengkap, Bab 16) untuk menyelamatkan komponen COTS. 2. Simpan sisa potongan akrilik dan baut terpilah menurut ukuran. 3. Pisahkan limbah resin belum tercuring agar ditangani sebagai bahan kimia khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim mahasiswa berhasil menghemat anggaran 40% pada semester berikutnya hanya dengan membongkar lima unit uji lama dan menggunakan kembali seluruh motor stepper, mur kuningan, serta profil aluminium ekstrusi. Latihan: susun tiga aturan praktis bengkel untuk mengurangi limbah filamen cetak 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis daur hidup produk (LCA) penuh (ranah DfE Buku 65).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dengan keterkaitan ke Buku 65 dan mengantar ke keselamatan uji Bab 15; merujuk pada Pahl dkk. (2007) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menimbun seluruh rakitan prototipe gagal berisi motor dan bantalan mahal tanpa pernah menyelamatkan komponen standarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keamanan Pengujian Prototipe yang Belum Tervalidasi Kekuatannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prosedur keselamatan kerja wajib ketika membebani, memutar, atau memanaskan prototipe yang kekuatannya belum terbukti secara formal, selaras dengan prinsip keselamatan desain Ullman (2018) dan Buku 65.</p>
  <details>
  <summary><h3>A. Bahaya Energi Elastis Tersimpan dan Pecahan Getas Saat Uji Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengapa polimer cetak 3D yang patah di bawah beban dapat melontarkan pecahan tajam secara mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung energi elastis tersimpan U pada balok lentur prototipe dan mengenali potensi bahaya lontaran pecahan.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pelepasan energi regangan seketika saat patah getas (snap-back); perbandingan energi elastis tersimpan polimer terhadap logam pada beban sama; contoh pegas terkompresi, benda berputar tak seimbang, dan bejana bertekanan udara; larangan uji beban bertekanan gas pada komponen cetak 3D tanpa pelindung.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi elastis tersimpan pada balok kantilever: U = F²·L³ / (6·E·I) = (1/2)·F·δ (dalam Joule, J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung estimasi lendutan δ dan energi U sebelum memasang beban uji. 2. Gunakan beban mati terkendali (gravitasi dengan tali pengaman jatuh pendek) atau air daripada pegas/kompresor udara. 3. Wajib pasang penghalang pelindung sebelum menaikkan beban di atas 50% beban perkiraan patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gagang kantilever 180 mm (b = 25 mm, h = 15 mm) di bawah gaya F = 120 N, PLA (E = 3,0 GPa) menyimpan energi elastis U = 0,664 J - hampir 23 kali lebih besar daripada aluminium 6061-T6 (U = 0,029 J)! Jika PLA patah mendadak, energi itu dilepaskan sebagai gerak kejut dan pecahan. Latihan: hitung energi elastis U jika beban pada PLA dinaikkan menjadi 180 N.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak menggantikan regulasi keselamatan pengujian bejana tekan ASME atau standar K3 laboratorium nasional.</p>
  <h4>Keterkaitan</h4><p>Menggunakan data kekakuan Bab 10A dan menjadi dasar perisai uji Bab 15B; merujuk pada Ullman (2018) Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menguji ledakan tangki udara cetak 3D dengan kompresor langsung di dekat wajah tanpa perisai atau air pengisi.</p>
  </details>
  <details>
  <summary><h3>B. Perisai Pelindung, Jarak Aman, dan Alat Pelindung Diri (APD) Wajib</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kontrol rekayasa dan pelindung fisik di area pengujian bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyiapkan penghalang fisik sementara dan APD sesuai jenis bahaya uji (lontaran pecahan, putaran, panas, atau kimia).</p>
  <h4>Poin bahasan</h4><p>Lapisan pengamanan berlapis: perisai polikarbonat (lebih tahan benturan dibanding akrilik getas); kotak penutup uji destruktif; penetapan zona garis jarak aman bagi pengamat; APD wajib minimum (kacamata keselamatan ANSI Z87.1, sarung tangan sesuai tugas, sepatu tertutup, masker uap bila memanaskan/mencuci resin).</p>
  <h4>Definisi &amp; notasi</h4><p>Akrilik (PMMA) dapat retak tajam terkena hantaman pecahan, sehingga perisai uji benturan disarankan memakai lembaran polikarbonat (PC) minimal tebal 4–6 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan perisai polikarbonat menutupi garis pandang langsung antara sampel dan penguji. 2. Gunakan tali penarik atau perekam kamera jarak jauh (ponsel di tripod) untuk membaca alat ukur saat mendekati beban patah. 3. Pastikan semua orang di ruang bengkel mengetahui bahwa uji beban aktif sedang berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji patah kupon atau klip plastik di meja bengkel, menempatkan kotak polikarbonat transparan di atas sampel dan merekam dial indicator dengan kamera ponsel menghilangkan risiko pecahan mengenai mata. Latihan: tentukan tiga APD wajib dan penghalang fisik untuk menguji putaran roda kipas cetak 3D pada 3.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi alat pelindung diri industri berat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahaya energi Bab 15A dan prosedur penutupan area Bab 15C; merujuk pada Ullman (2018) Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melepas kacamata keselamatan saat mengamati uji tekuk dari jarak 20 cm karena merasa bebannya 'hanya plastik kecil'.</p>
  </details>
  <details>
  <summary><h3>C. Protokol Pembebanan Bertahap dan Prosedur Henti Darurat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada disiplin menaikkan beban atau kecepatan putar sedikit demi sedikit dengan kriteria berhenti seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis prosedur pengoperasian uji bertahap dan tanda-tanda peringatan dini sebelum terjadi kegagalan katastrofik.</p>
  <h4>Poin bahasan</h4><p>Urutan naik beban (25%, 50%, 75%, 100%) dengan jeda pengamatan 15–30 detik di tiap tingkat; tanda bahaya dini: bunyi 'krek' kecil, pemutihan polimer (stress whitening), getaran membesar, bau hangus, atau suhu naik cepat; penempatan sakelar henti darurat (E-stop) yang mudah dijangkau tanpa melintasi zona bahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila pada suatu tahap timbul pemutihan tegangan (stress whitening) atau lendutan bertambah terus saat beban diam (tanda luluh/creep cepat), pengujian wajib dihentikan atau diturunkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan uji kering (tanpa beban/kecepatan rendah) untuk memeriksa suara dan kelonggaran baut. 2. Naikkan beban per langkah kecil sambil memantau deformasi dan bunyi. 3. Catat posisi sakelar mati utama atau penahan beban sebelum mulai. 4. Turunkan beban terlebih dahulu sebelum menyentuh atau mengukur sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam uji putar rotor kipas prototipe baru, kecepatan dinaikkan bertahap 500 → 1.000 → 1.500 rpm. Pada 1.500 rpm terdengar getaran beresonansi dan baut penahan mengendur; pengujian langsung dihentikan sebelum mencapai target 3.000 rpm untuk mencegah bilah terlepas. Latihan: susun daftar 4 tanda henti segera untuk uji rangka meja lipat.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti prosedur LOTO (Lockout/Tagout) pabrik bertegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan rencana uji Bab 2C; merujuk pada Ullman (2018) Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan motor pada kecepatan penuh atau menggantung beban 100% sekaligus pada putaran pengujian perdana.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Kimia dan Ventilasi pada Fabrikasi dan Pascaproses Prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penanganan aman resin UV, alkohol isopropil (IPA), uap filamen ABS, lem sianoakrilat, dan debu amplas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan protokol keselamatan bahan dasar saat membuat dan merapikan prototipe di ruang bengkel kecil.</p>
  <h4>Poin bahasan</h4><p>Risiko iritasi kulit/alergi resin fotopolimer VPP; bahaya mudah terbakar uap IPA (jauhkan dari api/percikan); emisi partikel halus dan uap stirena saat mencetak ABS/ASA (wajib ruang berventilasi atau filter karbon); bahaya debu halus pengamplasan serat karbon/kaca/busa (wajib masker N95/P100); pembacaan lembar data keselamatan bahan (SDS).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pengendalian bahaya kimia berurutan: eliminasi/substitusi bahan lebih aman → ventilasi/ekstraksi lokal → APD (sarung tangan nitril, respirator yang cocok).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa SDS sebelum menggunakan resin, pelarut, atau lem baru. 2. Gunakan sarung tangan nitril (bukan lateks tipis yang cepat tembus resin) saat menyentuh resin cair. 3. Simpan kain lap IPA dalam wadah logam tertutup jauh dari sumber panas. 4. Bersihkan debu amplas dengan penyedot/lap basah, bukan ditiup udara kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pekerjaan pengamplasan model busa XPS dan pencucian resin SLA yang dilakukan di kamar tertutup tanpa kipas ekstraksi memicu pusing dan iritasi mata. Memindahkan aktivitas ke area berventilasi silang dan memakai sarung tangan nitril serta kacamata pelindung mencegah paparan berbahaya. Latihan: sebutkan perbedaan bahaya utama antara mencetak PLA, mencetak ABS, dan mencuci resin SLA.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian higiene industri terukur (pengukuran ppm VOC).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tahapan pascaproses Bab 7E dan Bab 9A; merujuk pada Gibson dkk. (2021) Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menangani resin cair SLA dengan tangan kosong lalu mencucinya dengan sabun biasa di wastafel umum.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan Fisik dan Isolasi Prototipe Gagal atau Belum Teruji</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencegahan orang lain memakai prototipe yang telah lemah akibat uji beban atau belum aman dioperasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan sistem label warna sederhana untuk memisahkan prototipe tampilan, prototipe aktif uji, dan prototipe rusak.</p>
  <h4>Poin bahasan</h4><p>Masalah klasik: rekan tim atau tamu mengambil prototipe yang sudah retak rambut untuk demo; sistem label status fisik (Hijau: aman untuk demo/ergonomi; Kuning: dalam pengujian - hati-hati; Merah: rusak/retak - JANGAN DIGUNAKAN); pemutusan sumber daya (lepas baterai/kabel) sebelum disimpan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kode warna status wajib tertera pada kartu gantung tahan robek yang diikat langsung pada unit fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tempel label status segera setelah benda keluar dari mesin cetak atau selesai diuji. 2. Untuk unit uji destruktif yang telah retak, beri tanda silang spidol permanen di permukaan dan label Merah. 3. Pisahkan kotak penyimpanan unit arsip gagal dari meja demo aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu prototipe pegangan panci yang sudah mengalami retak rambut pada uji beban sebelumnya tetap diletakkan di meja rapat bersama unit sehat; akibatnya saat tamu mencobanya, pegangan tersebut patah dan melukai tangan. Pemisahan dan label Merah mencegah insiden ini sepenuhnya. Latihan: rancang isi singkat label gantung Kuning untuk prototipe pengunci elektrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sistem karantina mutu pabrik bersertifikat ISO 9001.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi bagian langsung dari disiplin arsip di Bab 16; merujuk pada Ullman (2018) Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan unit bekas uji beban sampai luluh bercampur dengan unit demo bersih tanpa penandaan apa pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dokumentasi Visual, Arsip Kegagalan, dan Keterlacakan Keputusan Iterasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan tata cara memotret, menamai berkas, dan mengarsipkan bukti setiap putaran prototipe - termasuk prototipe gagal - agar pengetahuan proyek tidak hilang saat tim berganti.</p>
  <details>
  <summary><h3>A. Standar Pemotretan Setiap Putaran Prototipe sebagai Bukti Teknis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengambilan foto dokumentasi yang jelas, terkalibrasi skala, dan mudah dibandingkan antar-putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghasilkan foto teknis prototipe yang konsisten sudut, pencahayaan, dan skala ukurnya sebelum dan sesudah pengujian.</p>
  <h4>Poin bahasan</h4><p>Lima sudut wajib foto arsip: tampak depan, samping, isometrik, detail fitur kritis/sambungan, dan foto close-up kerusakan (fraktur/retak); peletakan penggaris skala milimeter atau kartu kode versi di samping benda; penggunaan latar polos matte dan cahaya merata tanpa bayangan keras.</p>
  <h4>Definisi &amp; notasi</h4><p>Format nama berkas foto baku: [ID_Unit]_[Tahap]_[Sudut]_[YYYYMMDD].jpg (mis. GGT-P02-A-WL_pasca-uji_retak_20261223.jpg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Letakkan kartu identitas versi dan penggaris baja di bidang fokus yang sama. 2. Ambil foto sebelum uji (kondisi utuh). 3. Setelah uji, ambil foto tanpa membersihkan serbuk aus atau mengubah posisi retak terlebih dahulu. 4. Unggah ke folder putaran proyek pada hari yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Foto retak pangkal klip tanpa penggaris dan kode versi tidak memungkinkan insinyur lain menilai panjang retak atau memastikan itu versi ke-1 atau ke-2. Dengan kartu 'GGT-P02-A-WL' dan penggaris mm, panjang retak 4,2 mm langsung terbaca jelas. Latihan: susun daftar empat foto wajib sebelum dan sesudah uji jatuh casing sensor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fotografi studio komersial untuk katalog pemasaran.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pencatatan log iterasi Bab 5B; merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memotret komponen buram di atas meja kerja yang penuh kunci pas tanpa penanda skala dan tanpa mencatat nomor versi.</p>
  </details>
  <details>
  <summary><h3>B. Mengarsipkan Prototipe Gagal beserta Akar Penyebab Kegagalannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menjadikan 'rakitan gagal' sebagai aset pengetahuan termahal tim agar kesalahan sama tidak diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun kartu arsip kegagalan (failure card) singkat yang merangkum modus, beban, penyebab akar, dan tindakan pencegahan.</p>
  <h4>Poin bahasan</h4><p>Mengapa kegagalan yang tidak dicatat sering terulang enam bulan kemudian saat desain dipegang insinyur baru; isi kartu kegagalan: ID versi, tanggal, kondisi uji saat gagal, gejala visual (retak getas/leleh/selip), analisis akar masalah ringkas (5 Why sederhana), dan tautan ke revisi perbaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi modus gagal dasar: {Geometri/Interferensi, Kekuatan Material, Ikatan Lapisan AM, Perakitan/Toleransi, Ergonomi, Termis/Lingkungan}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jangan langsung membuang unit gagal ke tempat sampah. 2. Tulis kartu kegagalan 1/2 halaman dan tempelkan ke unit atau simpan secara digital bersama foto fraktur. 3. Lakukan metode '3–5 Why' hingga menyentuh akar keputusan desain/proses. 4. Pastikan nomor revisi perbaikan tercatat pada kartu yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Arsip gagal klip PLA mencatat: 'Gejala: patah getas di sudut siku pada 15 N. Why-1: tegangan terpusat di siku tajam. Why-2: fillet R = 0 mm. Why-3: tidak ada aturan fillet minimum pada sketsa awal. Tindakan: ubah fillet ke R = 2,5 mm pada GGT-P02'. Latihan: tulis kartu kegagalan singkat untuk kasus lubang baut meleleh di dekat motor panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas investigasi kegagalan hukum/forensik atau laporan CAPA industri medis.</p>
  <h4>Keterkaitan</h4><p>Mendukung label keselamatan Bab 15E dan pembelajaran lintas tim Bab 17; merujuk pada Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Segera membuang seluruh prototipe gagal karena merasa malu dan hanya menyimpan satu versi terakhir yang berhasil.</p>
  </details>
  <details>
  <summary><h3>C. Struktur Folder Digital dan Keterlacakan CAD–G-code–Hasil Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penataan direktori digital yang rapi sehingga berkas sumber yang menghasilkan satu benda fisik selalu dapat dilacak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun struktur folder proyek prototipe yang menghubungkan berkas CAD, mesh/slicer, pengaturan cetak, dan data uji.</p>
  <h4>Poin bahasan</h4><p>Struktur folder standar per putaran: /P01/01_CAD, /P01/02_Mesh_Slicer (berkas 3MF/STL + profil parameter), /P01/03_Rencana_Uji, /P01/04_Foto_Data, /P01/05_Laporan_Keputusan; pencatatan jenis filamen/lot, merek, dan mesin yang dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap berkas cetak/permesinan harus memiliki korespondensi 1-ke-1 dengan ID unit fisik yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buat templat folder kosong di awal proyek. 2. Bekukan salinan 'read-only' dari CAD dan berkas 3MF setiap kali unit dikirim ke printer/bengkel. 3. Simpan tangkapan layar pengaturan slicer (infill, perimeter, orientasi) agar dapat diulang persis jika hasil bagus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika prototipe P03 berhasil lolos uji lentur tetapi P04 tiba-tiba patah dengan CAD identik, keberadaan tangkapan layar profil slicer di folder /02_Mesh_Slicer langsung mengungkap bahwa jumlah perimeter tidak sengaja berubah dari 4 menjadi 2. Latihan: rancang struktur pohon folder untuk proyek robot pembersih meja dengan 2 putaran prototipe.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi server Git LFS atau PDM perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi praktik terbaik bagi standar kode versi Bab 2E; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh file di folder 'Downloads' dengan nama 'bracket_final_v2_revisi_baru_FIX.stl'.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Laporan Satu Halaman per Putaran Prototipe</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembuatan laporan eksekutif teknis ringkas yang dapat dibaca pimpinan atau rekan tim dalam tiga menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum tujuan, hasil ukur utama, foto sebelum/sesudah, kesenjangan uji, dan keputusan putaran dalam satu halaman.</p>
  <h4>Poin bahasan</h4><p>Struktur baku laporan 1 halaman: header identitas/versi, tujuan & Q_u, ringkasan tabel target vs hasil ukur + M_p, dua foto terbaik (utuh & anomali), batas kondisi uji/kesenjangan, dan satu keputusan tegas beserta rencana putaran berikut.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang laporan dijaga padat (maksimal 1 halaman A4/PDF per putaran terfokus) agar selalu dibaca tuntas sebelum tinjauan tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Salin angka target dan hasil dari log iterasi Bab 5B. 2. Sisipkan foto terbaik berlabel dari Bab 16A. 3. Tulis secara eksplisit apa yang BELUM teruji (Bab 12E). 4. Akhiri dengan satu kotak aksi konkret untuk putaran berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan 1 halaman putaran P02 langsung menampilkan tabel: 'Target 120 N, Hasil 145 N (M_p = +20,8%), Lendutan 1,6 mm (batas 2,0 mm), Status: Lanjut ke integrasi rangka logam'. Latihan: ubah catatan rapat lisan 2 halaman menjadi struktur laporan 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan laporan pengujian formal lengkap (DVP&R) pada Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan komunikasi lintas tim di Bab 17; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat laporan 20 halaman penuh teori umum tanpa satu pun tabel perbandingan target versus hasil ukur.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Lintas Proyek: Daftar Periksa Desain Sebelum Putaran Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengonversi temuan arsip prototipe menjadi aturan desain internal (lessons learned) yang dapat dipakai ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan masalah berulang dari arsip prototipe menjadi aturan pemeriksaan singkat pada tim perancang.</p>
  <h4>Poin bahasan</h4><p>Format aturan praktis (design rule): '[Fitur] pada [Proses] harus memiliki [Nilai Minimum] karena [Bukti Gagal]'; contoh nyata: celah lubang M4 FDM +0,3 mm, fillet sudut dalam ≥ 2,5 mm, lubang drainase SLA ≥ Ø3 mm; tinjauan singkat sebelum mengirim desain baru ke bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar aturan desain hidup (living checklist) ditinjau setiap selesai 1 proyek atau setiap 3 bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau semua kartu kegagalan (Bab 16B) yang terjadi lebih dari sekali. 2. Rumuskan satu aturan kuantitatif pencegah untuk tiap kasus. 3. Tempel daftar cek 10 poin tersebut di dinding bengkel atau halaman pertama panduan CAD tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah dua kali lubang cetak FDM terlalu sempit dan tiga kali klip tanpa fillet patah, tim menambah dua baris pada checklist pra-cetak: '(a) Pastikan clearance lubang poros ≥ 0,3 mm; (b) Pastikan sudut dalam beban lentur memiliki fillet R ≥ 2,0 mm'. Latihan: tulis tiga aturan desain dari pengalaman proyek teknik mesin Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen pengetahuan korporat (knowledge base) berskala enterprise.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan memperkuat konsistensi kualitas menuju Buku 67; merujuk pada Pahl dkk. (2007) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengulangi kesalahan toleransi atau orientasi yang persis sama pada proyek baru karena pelajaran tidak pernah diringkas menjadi daftar cek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Prototipe sebagai Alat Komunikasi Lintas Tim dan Transisi ke Buku 67 (V&V/DVP&R)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan prototipe fisik untuk menyamakan persepsi antara perancang, teknisi bengkel, klien, dan tim mutu, serta menyiapkan paket serah terima resmi menuju Buku 67.</p>
  <details>
  <summary><h3>A. Menggunakan Prototipe untuk Berkomunikasi dengan Bengkel Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada meminimalkan salah tafsir gambar teknis 2D saat berdiskusi dengan operator bubut, las, atau pencetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan prototipe fisik sebagai alat bantu diskusi manufakturabilitas (DFM/DFA awal) bersama teknisi bengkel.</p>
  <h4>Poin bahasan</h4><p>Mengapa memegang model cetak 3D ukuran penuh jauh lebih cepat dipahami daripada membaca 5 lembar gambar ortogonal; mengidentifikasi urutan pemasangan baut, akses pengelasan, dan penekukan pelat; mencatat masukan operator langsung ke sketsa/foto di tempat.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus komunikasi bengkel: kelayakan pencekaman (workholding), urutan rakit, akses pahat, dan standar ukuran baut/material lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bawa prototipe fisik beserta gambar 2D ringkas saat konsultasi dengan bengkel. 2. Minta operator memperagakan cara mereka mencekam dan memasang komponen. 3. Tandai area yang diminta diperluas atau disederhanakan langsung memakai spidol di atas permukaan prototipe. 4. Konfirmasi revisi ke CAD dalam 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat model cetak 3D rumah pompa ditunjukkan ke tukang bubut, ia segera melihat bahwa rusuk pengaku menghalangi pahat pembubut duduk bantalan. Memotong rusuk tersebut 4 mm menghemat biaya jig khusus dan waktu permesinan. Latihan: siapkan tiga pertanyaan kunci untuk ditanyakan kepada teknisi bengkel saat membawa prototipe rangka baja.</p>
  <h4>Batas Cakupan</h4><p>Analisis toleransi dan estimasi biaya manufaktur formal dibahas secara khusus di Buku 64 dan Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 66 ke umpan balik DFM/DFA Buku 64; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengirim pesanan pembuatan komponen logam mahal tanpa pernah memperlihatkan model prototipe atau berdiskusi dengan operator pembuatnya.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Prototipe kepada Klien, Manajemen, dan Pemangku Kepentingan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyajian yang jujur, ringkas, dan fokus pada keputusan agar pemangku kepentingan memahami batas model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang demonstrasi prototipe 5 menit yang menjelaskan tujuan, keberhasilan, keterbatasan, dan kebutuhan langkah berikutnya.</p>
  <h4>Poin bahasan</h4><p>Bahaya over-promising saat demo model tampak (LL) yang belum bekerja penuh; membuka demo dengan menyatakan jenis prototipe (LL/WL/Alpha); menghubungkan hasil uji langsung ke risiko proyek dan jadwal; mengelola ekspektasi anggaran untuk putaran berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Format presentasi 4 blok: (1) Tujuan & Q_u; (2) Bukti fisik/demo; (3) Batas & yang belum teruji; (4) Keputusan/dukungan yang dibutuhkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan unit demo berlabel jelas dan telah diuji kering 30 menit sebelumnya ('jangan demo pertama kali di depan klien'). 2. Siapkan unit cadangan atau video pendek apabila terjadi gangguan teknis. 3. Catat seluruh umpan balik klien dengan membedakan 'permintaan fungsi baru' dan 'bug nyata'.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menunjukkan prototipe Alpha penyedot debu kepada manajemen, tim secara terbuka menyatakan: 'Daya hisap dan ergonomi gagang sudah teruji di unit ini; kebisingan akhir dalam cangkang injeksi belum terwakili karena dinding cetak 3D lebih tebal'. Kejujuran ini menghindari kejutan saat uji produksi. Latihan: tulis skrip pembuka 3 kalimat untuk demo model WL kepada sponsor proyek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemasaran komersial atau presentasi pendanaan investor.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan fungsi komunikasi dan tonggak proyek (C & M) dari Bab 1D; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan kelemahan atau menggunakan trik sementara agar demo tampak sempurna sehingga manajemen melompat ke produksi terlalu cepat.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Prototipe sebagai Bukti Tonggak Proyek (Stage-Gate Milestone)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penetapan kriteria kelulusan fisik yang dapat diverifikasi pada tiap gerbang pengembangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun syarat lulus berbasis bukti prototipe untuk tinjauan konsep, tinjauan desain awal, dan pra-produksi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan laporan slide saja vs bukti fisik bekerja pada rapat gerbang; definisi tonggak terukur (mis. 'Mampu menahan 120 N tanpa retak selama 10 menit'); penyelarasan ekspektasi antara tim teknik dan pengelola anggaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap gerbang (gate) harus menyatakan bukti fisik spesifik (P_gate), kriteria lulus (A_c), dan opsi keputusan {Go, Recycle, Hold, Kill}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kaitkan setiap milestone jadwal dengan satu Q_u utama (Bab 2A). 2. Lampirkan laporan 1 halaman (Bab 16D) dan unit fisik pada rapat tinjauan. 3. Jangan memajukan proyek ke gerbang berikut bila blocker keselamatan atau fungsi utama masih belum lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gerbang Konsep→Detail, syarat Go adalah: '1 model ergonomi disetujui oleh ≥ 4/5 responden dan 1 rig mekanis kunci berhasil menahan beban target 1,2× selama 5 menit'. Tanpa bukti ini, desain detail ditahan. Latihan: tetapkan satu syarat lulus berbasis prototipe untuk tiga tahap pengembangan dispenser air portabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata kelola portofolio bisnis tingkat direksi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1D, Bab 5C, dan Bab 16D; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan tinjauan tahap hanya bermodal animasi rendering 3D halus tanpa satu pun model fisik yang pernah diuji.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Kesiapan Transisi dari Buku 66 ke Validasi & Verifikasi (Buku 67)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas tegas kapan fase eksplorasi prototipe selesai dan fase pengujian kepatuhan spesifikasi dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun paket serah terima (handover package) dari tim prototipe ke tim V&V/DVP&R pada Buku 67.</p>
  <h4>Poin bahasan</h4><p>Perbedaan orientasi: Buku 66 (belajar cepat, bahan analog boleh, kriteria sementara) vs Buku 67 (verifikasi spesifikasi akhir, bahan/proses mendekati produksi, kriteria baku standar, ketertelusuran DVP&R); isi paket serah terima minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Delapan butir paket serah terima: (1) CAD revisi terkunci; (2) Spesifikasi fungsi/dimensi kritis; (3) Riwayat laporan putaran; (4) Arsip kartu kegagalan; (5) Daftar kesenjangan uji (Bab 12E); (6) Komponen COTS terverifikasi; (7) Catatan keselamatan uji; (8) Rekomendasi jumlah sampel uji awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kelengkapan 8 butir paket serah terima bersama penanggung jawab V&V. 2. Pastikan seluruh temuan fatal dari arsip kegagalan sudah diatasi dalam CAD terbaru. 3. Bekukan nomor versi desain sebagai baseline untuk pengujian formal Buku 67.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim menyerahkan prototipe gagang alat yang sudah lulus 3 putaran uji ergonomi dan beban awal ke tim V&V beserta daftar kesenjangan: 'Belum diuji ketahanan jatuh 1,5 m berulang dan paparan suhu −10 °C sampai 60 °C dengan sampel injeksi'. Daftar ini langsung menjadi baris pertama DVP&R Buku 67. Latihan: identifikasi tiga item wajib yang sering terlupa saat serah terima ke tim pengujian.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan matriks DVP&R, acceptance criteria berbasis standar resmi, dan uji validasi akhir sepenuhnya dibahas di Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup langsung ke Buku 67 (Validasi, Verifikasi, dan Pengujian Produk); merujuk pada Pahl dkk. (2007) Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengirim produk ke pengujian sertifikasi mahal saat geometri dasar dan ergonomi bahkan belum stabil di fase prototipe.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Peran Prototipe dalam Keseluruhan Metodologi Perancangan Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyatuan benang merah dari DFM/DFA (Buku 64), DfX (Buku 65), Prototipe (Buku 66), V&V (Buku 67), hingga Estimasi Biaya (Buku 68).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan bagaimana siklus iterasi prototipe menekan ketidakpastian teknis, biaya, dan risiko pengguna secara simultan.</p>
  <h4>Poin bahasan</h4><p>Sintesis alur besar pengembangan produk mekanikal; keseimbangan antara kecepatan, ketelitian, biaya, dan keselamatan; pesan penutup bahwa prototipe terbaik adalah prototipe paling sederhana yang mampu menjawab pertanyaan paling mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip inti Buku 66: 'Bangun sekadarnya untuk belajar sebanyak-banyaknya pada biaya dan risiko sekecil-kecilnya.'</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai dari risiko tertinggi (RPN_p). 2. Gunakan model analitis lebih dulu sebelum fisik. 3. Pisahkan LL dan WL bila perlu. 4. Skalakan dengan sadar terhadap hukum fisika. 5. Catat angka, jaga keselamatan, arsipkan kegagalan, dan serahkan secara rapi ke V&V.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menjalankan prinsip ini, sebuah tim perancang mampu menyelesaikan validasi konsep engsel pintu tahan lama dalam 2 minggu dengan anggaran di bawah Rp250.000 dibanding 2 bulan penuh percobaan mahal tanpa arah. Latihan: buat peta konsep satu halaman yang menghubungkan kelima buku dalam rumpun Metodologi Perancangan Produk.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulangi rincian teknis buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17 dan mengantar ke studi kasus terpadu Bab 18; merujuk pada Ulrich dkk. (2020) Bab 14 dan Ullman (2018) Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan pembuatan prototipe sebagai tahap hiasan terpisah alih-alih jantung pembelajaran rekayasa produk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Tiga Putaran Prototipe Gagang Alat Tangan dari Busa hingga Logam</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep Buku 66 melalui satu proyek nyata dari awal hingga akhir: pengembangan gagang alat tangan penekan berbeban 120 N dengan tiga putaran prototipe berurutan.</p>
  <details>
  <summary><h3>A. Spesifikasi Proyek dan Putaran 1: Mock-up Busa XPS Ergonomi (LL)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perumusan Q_u ergonomi, pembuatan model busa 1:1 berpemberat, dan uji pakai pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rencana, fabrikasi, uji, dan keputusan untuk putaran pertama yang menguji kenyamanan genggaman dan jangkauan jari.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan proyek (gagang alat tangan sepanjang 180 mm, beban kerja ujung 120 N, target massa rakitan ≈ 420 g, pengguna dewasa persentil 5–95); rumusan Q_u putaran 1 (diameter dan lekukan jari); pembuatan 2 varian busa XPS 40 kg/m³ diberi pemberat pasir agar sesuai target massa; uji pakai 4 bukan perancang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode unit: GGT-P01-A-LL (oval 34×26 mm) dan GGT-P01-B-LL (oval 38×30 mm dengan lekukan jari); kriteria lulus: ≥ 3/4 pengguna menilai nyaman tanpa menekan tulang jari.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang dua profil luar di CAD lalu cetak tampak samping 1:1. 2. Potong dan amplas busa XPS serta masukkan pemberat hingga massa 420 g ±10%. 3. Uji pegang dan simulasi gerakan tekan 5 menit oleh 4 responden. 4. Catat posisi tekanan telapak tangan dan keputusan pemenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil P01: varian B (38×30 mm) dinilai terlalu besar bagi responden bertangan kecil (jangkauan ibu jari kurang), sedangkan varian A (34×26 mm) disukai 4/4 responden namun terasa sedikit licin tanpa tekstur. Keputusan: Lanjut ke P02 dengan profil dasar A + penambahan alur anti-selip 1 mm. Total biaya P01: sekitar Rp40.000, waktu siklus 3 jam. Latihan: buat rencana penempatan pemberat agar titik CG tepat 65 mm dari poros.</p>
  <h4>Batas Cakupan</h4><p>P01 sama sekali tidak diuji beban lentur 120 N karena busa XPS tidak memiliki kekuatan struktural memadai.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1F, Bab 2, Bab 3B, Bab 4A, dan Bab 11A–11E; menjadi masukan geometri bagi P02; merujuk pada Ullman (2018) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mencetak resin SLA mahal pada putaran 1 sebelum ukuran genggaman pernah dicoba tangan pengguna.</p>
  </details>
  <details>
  <summary><h3>B. Putaran 2: Prototipe Cetak 3D FDM (WL) dan Koreksi Kegagalan Orientasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengujian kekuatan lentur, pembandingan orientasi cetak Z vs XY, dan pengamatan keselamatan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan perhitungan anisotropi, keselamatan perisai, dan revisi desain lokal pada putaran kedua berbahan polimer cetak 3D.</p>
  <h4>Poin bahasan</h4><p>Pemodelan inti penampang beban ekuivalen b = 25 mm, h = 15 mm, L = 180 mm; perhitungan pra-uji (σ = 23,04 MPa pada F = 120 N); eksperimen pembandingan sampel arah Z (gagal!) vs arah XY (lolos margin tipis); pengukuran energi elastis tersimpan dan penggunaan perisai polikarbonat; revisi fillet dan profil tulang rusuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode unit: GGT-P02-Z-WL (uji orientasi vertikal) dan GGT-P02-XY-WL (uji orientasi datar). PLA XY: E = 3,0 GPa, σ_batas ≈ 45 MPa. PLA Z: E = 2,2 GPa, σ_batas ≈ 18 MPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung tegangan σ = 6·F·L/(b·h²) dan lendutan δ = F·L³/(3·E·I) sebelum mencetak. 2. Uji beban bertahap (30 N → 60 N → 90 N → 120 N) di balik perisai polikarbonat. 3. Amati modus gagal dan simpan kartu arsip kegagalan. 4. Hitung energi elastis tersimpan U.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada F = 120 N, GGT-P02-Z-WL memiliki SF = 0,78 dan patah getas antar-lapisan pada beban sekitar 92 N dengan pelepasan energi elastis signifikan (energi tersimpan penuh pada 120 N untuk PLA mencapai 0,664 J). Sementara itu GGT-P02-XY-WL menahan beban 120 N dengan δ = 11,059 mm dan SF = 1,95 (PETG XY: δ = 15,799 mm, SF = 1,74). Meskipun tidak patah, lendutan 11–16 mm terlalu lentur untuk alat presisi (target kekakuan ≤ 2,0 mm)! Keputusan: beralih ke struktur logam pada P03. Latihan: hitung ulang tebal h jika ingin lendutan PLA XY turun di bawah 2,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Nilai kekuatan polimer cetak tidak dipakai sebagai jaminan umur pakai lelah siklik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8, Bab 10A–10B, Bab 12A, Bab 15A–15B, dan Bab 16B; mendorong transisi ke logam pada P03; merujuk pada Gibson dkk. (2021) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan gagang plastik gagal secara geometris tanpa mengecek apakah kekakuan E_Al / E_PLA = 23× sudah cukup menyelesaikan masalah lendutan.</p>
  </details>
  <details>
  <summary><h3>C. Putaran 3: Prototipe Logam Aluminium 6061-T6 (Integrasi Alpha)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada permesinan inti aluminium 6061-T6 yang dipadukan dengan sarung pegangan ergonomis cetak TPU/PETG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dan memverifikasi prototipe hibrida logam-polimer yang memenuhi syarat kekuatan, kekakuan, dan ergonomi sekaligus.</p>
  <h4>Poin bahasan</h4><p>Strategi hibrida COTS + CNC + AM: tulang struktural aluminium 6061-T6 (b = 25 mm, h = 15 mm, L = 180 mm) dengan sarung pegangan cetak 3D mengikuti profil P01-A; verifikasi kekakuan dan faktor keamanan luluh; uji siklus awal 200 kali; uji jatuh ringan 1,0 m dari meja kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode unit: GGT-P03-HYB-ALPHA. Aluminium 6061-T6: E = 69 GPa, σ_y = 276 MPa. Target penerimaan: σ ≤ σ_y / 2, δ ≤ 2,0 mm pada F = 120 N.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung respons teoritis Al 6061-T6 sebelum memesin. 2. Mesin rangka logam sederhana (radius sudut dalam ≥ 3 mm sesuai DFM). 3. Pasang sarung ergonomi P01-A menggunakan baut M4. 4. Jalankan uji beban 120 N, ukur dial indicator, dan lakukan 200 siklus tekan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada F = 120 N, rangka aluminium menghasilkan tegangan σ = 23,04 MPa (SF luluh = 11,98), lendutan δ = 0,481 mm (margin kekakuan M_p = +76,0% terhadap batas 2,0 mm!), dan energi elastis tersimpan hanya U = 0,029 J (23× lebih kecil dan jauh lebih aman dibanding PLA). Total biaya P03 meningkat, tetapi seluruh geometri luar dan posisi lubang sudah terbukti benar di P01 dan P02 sehingga tidak ada revisi CNC terbuang. Latihan: usulkan satu pengurangan massa lokal pada tulang aluminium tanpa membuat SF < 4,0.</p>
  <h4>Batas Cakupan</h4><p>Prototipe P03 masih berupa versi permesinan CNC tunggal; desain untuk cetakan cor/tempa massal dibahas pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3E–3F, Bab 4D, Bab 12C–12D, dan Bab 14D; menjadi unit dasar paket serah terima Bab 18E; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuat tulang logam CNC sejak hari pertama sebelum uji busa P01 membuktikan kenyamanan profil luar.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Perbandingan Lintas Putaran (P01, P02, P03)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyusunan tabel sintesis yang membandingkan media, waktu, biaya relatif, tegangan, lendutan, SF, dan pembelajaran kunci tiap putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menilai evolusi kinerja serta efisiensi biaya dari rangkaian tiga putaran prototipe.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan P01 (busa XPS) vs P02 (PLA/PETG cetak 3D) vs P03 (Al 6061-T6 + sarung cetak); evolusi nilai lendutan (tidak berlaku → 15,081/11,059 mm → 0,481 mm); evolusi faktor keamanan (tidak berlaku → 0,78/1,95 → 11,98); bukti bagaimana kegagalan murah P02 mencegah kesalahan mahal P03.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi biaya total: C_total = C_P01 + C_P02 + C_P03; jauh lebih kecil dibandingkan risiko 2–3 kali revisi CNC gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun seluruh data terukur ketiga putaran dalam satu tabel sejajar. 2. Hitung peningkatan kekakuan (rasio δ_PLA,XY / δ_Al = 11,059 / 0,481 = 23,0×). 3. Verifikasi bahwa tidak ada Q_u awal yang tersisa tanpa jawaban. 4. Lampirkan foto perbandingan ketiga unit bersebelahan dengan penggaris.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menggabungkan data terverifikasi: P01 memastikan ergonomi 4/4 responden dalam 3 jam; P02 membuktikan batas orientasi cetak dan besar lendutan polimer; P03 mencapai δ = 0,481 mm dan SF = 11,98 pada kali pertama permesinan CNC. Latihan: lengkapi baris 'Pelajaran Utama' dan 'Keputusan' untuk tabel evaluasi proyek Anda sendiri.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan biaya disajikan relatif terhadap risiko iterasi, bukan kutipan harga lokal baku.</p>
  <h4>Keterkaitan</h4><p>Menyatukan log iterasi Bab 5B dan laporan ringkas Bab 16D; menjadi dokumen inti tinjauan gerbang Bab 18E; merujuk pada Ulrich dkk. (2020) Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil putaran akhir P03 saja tanpa menunjukkan bagaimana keputusan teknis diturunkan dari bukti P01 dan P02.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Proyek Mini dan Paket Serah Terima menuju Buku 67</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penerapan mandiri seluruh alur kerja Buku 66 serta pengisian daftar cek serah terima ke pengujian DVP&R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rencana prototipe tiga putaran untuk satu produk mekanikal sederhana dan menyusun paket serah terima resmi ke Buku 67.</p>
  <h4>Poin bahasan</h4><p>Pemilihan kasus latihan (mis. klem meja cepat, pembuka botol ergonomi, atau dudukan ponsel sepeda); pembuatan Lembar Rencana Prototipe (Bab 2E), matriks risiko RPN_p, perhitungan pra-uji (σ, δ, SF, U), daftar kesenjangan uji (Bab 12E), dan 8 butir paket serah terima ke Buku 67.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelulusan proyek mini menuntut: 3 putaran terencana, ≥ 1 uji berangka SI, 1 kartu arsip kegagalan, dan 1 daftar kesenjangan uji eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan 3 Q_u utama dan pilih media berbeda untuk tiap putaran (murah → sedang → representatif). 2. Lakukan verifikasi rumus kekuatan dan keselamatan sebelum menguji. 3. Isi paket serah terima 8 butir Bab 17D untuk diteruskan ke tim V&V Buku 67.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk proyek GGT-P03, kesenjangan yang diserahkan ke DVP&R Buku 67 mencakup: (a) uji kelelahan 50.000 siklus pada 120 N; (b) uji korosi semprot garam dan ketahanan UV sarung pegangan; (c) uji jatuh 1,5 m berulang dari 6 sudut; dan (d) verifikasi toleransi produksi massal dengan proses die-casting/injeksi. Latihan: susun paket serah terima 8 butir untuk mekanisme penjepit meja.</p>
  <h4>Batas Cakupan</h4><p>Skenario latihan merupakan cetak biru pendidikan teknik mesin; setiap rancangan komersial wajib diverifikasi insinyur berlisensi sesuai regulasi berlaku.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 66 dan menghubungkan langsung ke Buku 67 (Menguji Sebelum Gagal: Validasi, Verifikasi, dan Pengujian Produk); merujuk pada Pahl dkk. (2007) Bab 8 dan Ullman (2018) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis paket serah terima tanpa mencantumkan batasan kondisi uji dan menganggap prototipe tunggal siap diproduksi massal.</p>
  </details>
</details>

