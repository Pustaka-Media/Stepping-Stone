<h1>Membaca Kode: Simbol ISO 1219 dan Diagram Rangkaian Daya Fluida</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Visualisasi rangkaian menurut ISO 1219-1:2012/Amd.1:2016 (simbol grafis), ISO 1219-2:2012 (aturan penyusunan diagram), dan ISO 1219-3:2016 (modul simbol terhubung); identifikasi port pneumatik (ISO 5599-1 dan ISO 11727), port hidrolik dan solenoid (ISO 9461:1992), serta penandaan operator; simbol pompa, kompresor, motor, aktuator ayun, silinder, katup arah/tekanan/aliran/logika, akumulator, penukar panas, filter, unit FRL, dan instrumentasi; pembacaan skema aktual pabrik dan dokumentasi multilembar; serta latihan rekonstruksi rangkaian dari simbol ke komponen fisik dan audit keselamatan. TIDAK membahas desain rangkaian spesifik baru (milik Buku 08 dan 10 pada cabang Kontrol Mekatronika dan Robotika), tidak membahas simbol kelistrikan dan pemrograman PLC (milik rumpun Teori Sistem Kendali serta rumpun PLC, SCADA, dan Otomasi Pabrik), dan tidak membahas gambar teknik potongan mekanik CAD (milik rumpun Gambar Teknik, CAD, dan Simulasi pada Konstruksi dan Perancangan Mekanikal).</p>

<p><strong>Identitas &amp; Struktur:</strong> Bidang 02. TEKNIK MESIN | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun Hidrolik, Pneumatik, dan Daya Fluida | No. 83 | 19 bab, 98 subbab (variasi 5–6 subbab per bab). Seluruh notasi standar, port, dan contoh perhitungan numerik telah diverifikasi terhadap sumber primer [S1]–[S7].</p>

<details>
<summary><h2>Bab 1: Peta Standar ISO 1219 dan Tata Bahasa Visual Daya Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan keluarga standar ISO 1219 sebagai bahasa gambar teknik universal bagi rangkaian hidrolik dan pneumatik sebelum memasuki aturan geometri, penomoran port, dan pembacaan skema lapangan.</p>
  <details>
  <summary><h3>A. Evolusi Seri ISO 1219-1, 1219-2, dan 1219-3</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembagian peran tiga bagian utama standar simbol daya fluida dan pembaruan edisi aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan fungsi masing-masing bagian seri ISO 1219 serta mengidentifikasi edisi aktif yang dirujuk pada gambar industri modern [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Cakupan ISO 1219-1:2012 beserta Amendemen 1:2016 untuk simbol grafis; peran ISO 1219-2:2012 untuk aturan penyusunan diagram rangkaian; serta peran ISO 1219-3:2016 untuk modul simbol dan simbol terhubung dalam sistem CAD [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 1219-1 (simbol grafis konvensional dan aplikasi pemrosesan data), ISO 1219-2 (diagram rangkaian), ISO 1219-3 (modul simbol), dan kode status edisi (2012/Amd.1:2016 menggantikan edisi 2006) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi standar gambar: (1) periksa blok judul skema untuk tahun rujukan ISO 1219; (2) petakan apakah simbol mengikuti konvensi 2006 atau 2012/Amd.1:2016; (3) tandai simbol yang memakai modul gabungan ISO 1219-3; (4) catat perbedaan notasi lama versus mutakhir pada lembar legenda [S1][S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel mesin press buatan Jerman tahun 2019, legenda tertulis ISO 1219-1:2012 dan ISO 1219-2:2012. Latihan: Periksa dua skema mesin berbeda tahun (misalnya pra-2010 dan pasca-2016) lalu daftarkan minimal tiga elemen yang menunjukkan pembaruan rujukan bagian standar [S1][S2].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembagian peran dan status edisi seri ISO 1219 secara konseptual; tidak membahas perancangan simbol kustom di perangkat lunak CAD atau prosedur sertifikasi pabrik [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka seluruh buku; prasyarat langsung untuk Bab 2 (aturan geometri dasar) dan Bab 15 (struktur diagram rangkaian ISO 1219-2) [S2].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ISO 1219-1 edisi 2006 dengan edisi 2012/Amd.1:2016 tanpa memeriksa revisi amendemen serta menganggap seluruh aturan tata letak diagram termuat di Bagian 1 [S1][S2].</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Diagram Daya Fluida dengan Gambar Mekanik dan Skema Listrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi komunikatif diagram fungsional daya fluida dari gambar rakitan mekanik dan diagram tangga kelistrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan informasi yang wajib dan tidak wajib dicantumkan pada diagram rangkaian daya fluida ISO 1219 dibandingkan gambar potongan mekanik dan skema listrik [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Orientasi fungsional versus geometris; ketidaktergantungan posisi simbol terhadap lokasi fisik mesin; perbandingan simbol energi fluida (segitiga penuh hidrolik vs segitiga kosong pneumatik) terhadap simbol kontak listrik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram fungsional (representasi logika aliran energi), gambar rakitan (dimensi dan toleransi fisik), segitiga penuh hitam (fluida hidrolik cair), dan segitiga kosong putih (udara terkompresi pneumatik) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilahan dokumen kerja: (1) identifikasi tujuan dokumen (perakitan baut, pengkabelan PLC, atau alur tekanan); (2) pastikan informasi dimensi fisik hanya dicari di gambar mekanik; (3) baca alur tekanan dan arah katup hanya dari diagram ISO 1219; (4) hubungkan solenoid katup ke skema listrik melalui tag referensi silang [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup arah 4/3 pada diagram ISO 1219 digambar sejajar di atas blok manifold padahal fisiknya terpasang miring 45 derajat di belakang rangka mesin. Latihan: Klasifikasikan delapan pernyataan teknis (tekanan kerja, torsi baut, ukuran O-ring, jalur aliran, alamat input PLC) ke tiga jenis dokumen teknik yang sesuai [S2][S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perbandingan peran dokumen; tidak mengajarkan pembuatan gambar potongan mekanik CAD atau pembacaan ladder diagram PLC [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab 1A dan membatasi ekspektasi pembaca sebelum memasuki konvensi garis pada Bab 2 serta dokumentasi multilembar pada Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4><p>Mencari panjang selang atau koordinat baut dudukan pompa langsung dari diagram rangkaian ISO 1219 [S2].</p>
  </details>
  <details>
  <summary><h3>C. Konvensi Simbol Segitiga Energi: Hidrolik versus Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembeda visual utama antara komponen pemroses cairan bertekanan dan komponen pemroses gas bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi medium kerja setiap simbol sumber energi, aktuator, dan katup dari bentuk serta arsiran segitiga arah aliran energi [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Segitiga hitam penuh untuk hidrolik (fluida tak mampu mampat); segitiga kosong putih untuk pneumatik (fluida mampu mampat); orientasi segitiga keluar dari lingkaran untuk pompa/kompresor dan masuk ke lingkaran untuk motor [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pola pengisian segitiga: terisi penuh (cairan/hidrolik), kosong/berongga (gas/pneumatik). Arah puncak segitiga menunjukkan arah transfer energi mekanik menjadi fluida atau sebaliknya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan identifikasi cepat dalam tiga langkah: (1) periksa apakah terdapat arsiran hitam di dalam segitiga; (2) periksa posisi segitiga relatif terhadap keliling lingkaran atau kotak; (3) bedakan unit searah (satu segitiga) dari unit bolak-balik (dua segitiga berlawanan) [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah lingkaran dengan satu segitiga hitam mengarah ke luar melambangkan pompa hidrolik searah; lingkaran dengan dua segitiga kosong saling membelakangi melambangkan motor pneumatik dua arah. Latihan: Tentukan jenis medium dan arah konversi energi dari enam sketsa kombinasi lingkaran dan segitiga [S1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi simbol energi dasar; konstruksi internal pompa, kompresor, dan motor berada di buku komponen terpisah seperti Buku 03 dan Buku 06 [S1][S7].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat visual langsung bagi Bab 5 (pompa/kompresor) dan Bab 6 (motor hidrolik/pneumatik) [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira segitiga hitam berarti aliran balik oli ke tangki atau menyamakan simbol pompa satu arah dengan motor satu arah [S1].</p>
  </details>
  <details>
  <summary><h3>D. Simbol Dasar, Simbol Fungsional, dan Modul Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana simbol kompleks dirakit dari elemen grafis primitif secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurai simbol komponen majemuk menjadi unsur dasar persegi, lingkaran, panah, pegas, dan garis titik tanpa menghafal ratusan gambar secara terpisah [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Tingkatan simbol dasar (garis, kotak, lingkaran, setengah lingkaran); elemen fungsional (panah miring variabilitas, garis diagonal penggerak, pegas pengembali); serta modul terhubung untuk blok katup modular ISO 1219-3 [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak persegi (katup atau ruang fungsional), lingkaran besar (unit rotasi energi), lingkaran kecil (engsel/titik tumpu mekanis), belah ketupat (pengkondisian fluida), dan panah miring 45 derajat (parameter yang dapat disetel) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode dekomposisi simbol: (1) identifikasi bentuk wadah utama (kotak/lingkaran/belah ketupat); (2) catat modifikator internal (garis aliran, cekikan, segitiga); (3) baca modifikator eksternal (pegas, solenoid, pilot, drain); (4) rangkai deskripsi fungsi dalam satu kalimat baku [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Belah ketupat dengan garis putus-putus vertikal melambangkan filter; jika ditambah segitiga kecil pembuang di bagian bawah dan mangkuk penampung, simbol berubah menjadi filter dengan pemisah air. Latihan: Dekomposisi simbol pompa piston aksial variabel kompensator tekanan menjadi lima elemen penyusun [S1][S3].</p>
  <h4>Batas Cakupan</h4><p>Menguraikan logika perakitan simbol grafis ISO 1219; tidak mencakup perancangan pustaka simbol parametrik di perangkat lunak CAD komersial [S3].</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembaca memahami Bab 7 hingga Bab 13 tanpa bergantung pada hafalan semata [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menghafal gambar katup kompleks secara utuh sehingga gagal membaca varian baru yang hanya mengubah satu panah miring atau jalur drain [S1].</p>
  </details>
  <details>
  <summary><h3>E. Legenda, Blok Judul, dan Konsistensi Rujukan Silang</h3></summary>
  <p><strong>Catatan:</strong> Menekankan peran informasi tepi lembar gambar sebagai kunci verifikasi sebelum membaca isi rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak metadata penting dari blok judul dan legenda simbol untuk menghindari salah tafsir satuan tekanan atau standar port [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Isi minimum blok judul (nomor skema, revisi, tanggal, rujukan ISO 1219, sistem satuan SI/bar/MPa); konvensi legenda simbol non-standar pabrikan; rujukan silang antarlembar untuk saluran panjang dan solenoid [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Blok judul (kotak identitas gambar di sudut kanan bawah), indeks revisi (huruf/angka perubahan resmi), dan penanda sambungan antarhalaman (panah label huruf/koordinat lembar) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan inspeksi awal skema: (1) baca kode revisi terbaru; (2) periksa satuan tekanan (bar, MPa, atau psi); (3) identifikasi tabel legenda khusus pabrikan; (4) verifikasi status posisi awal katup pada catatan diagram (biasanya kondisi tanpa daya/istirahat) [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Catatan tepi menyatakan tekanan operasi nominal 16 MPa dan semua katup solenoid digambar pada kondisi de-energized. Latihan: Audit satu lembar skema industri dan catat empat kolom metadata wajib serta tandai satu potensi ambiguitas bila satuan tekanan dihilangkan [S2].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada interpretasi metadata lembar gambar; tidak membahas tata kelola kontrol dokumen PLM/PDM perusahaan [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengantar Bab 1 dan digunakan kembali pada Bab 15 serta Bab 18 saat membaca paket skema multilembar [S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca jalur pipa utama tanpa memeriksa catatan kondisi awal katup atau sistem satuan pada blok judul [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aturan Geometri Dasar, Skala Grid, dan Konvensi Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci aturan ukuran proporsional berbasis modul M, jenis dan ketebalan garis ISO 1219-1, serta simbol persilangan dan percabangan saluran agar tidak terjadi salah baca sambungan fluida.</p>
  <details>
  <summary><h3>A. Sistem Modul Grid dan Proporsi Dasar Simbol</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran modul dasar M dalam menjaga keterbacaan proporsional simbol pada cetak maupun layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip skala modul M untuk mengenali ukuran relatif kotak katup, lingkaran pompa, dan ruang antarjalur pada skema standar [S1].</p>
  <h4>Poin bahasan</h4><p>Definisi modul grid M = 2,5 mm pada kertas ISO standar; proporsi umum kotak katup persegi 4M × 4M; jarak minimum antarjalur paralel agar tanda titik percabangan tidak menyatu; penskalaan konsisten tanpa mendistorsi sudut panah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Modul dasar M (2,5 mm sebagai kisi referensi gambar), rasio kotak katup (4M = 10,0 mm per sisi), dan rasio diameter lingkaran pompa/motor terhadap kotak katup [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan proporsi dasar: L_kotak = 4 × M. Pada modul M = 2,5 mm diperoleh ukuran sisi kotak L_kotak = 4 × 2,5 = 10,0 mm. Bila skema diperkecil seragam 50%, seluruh elemen garis dan simbol ikut diskalakan secara proporsional [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gambar cetak A3 dengan M = 2,5 mm, satu katup arah tiga posisi memiliki lebar 3 × 10,0 mm = 30,0 mm dan tinggi 10,0 mm. Latihan: Hitung lebar total kotak untuk katup 2 posisi dan 4 posisi bila pabrikan memakai kisi M = 2,5 mm dan pastikan jarak bersih antarjalur minimal 2M [S1].</p>
  <h4>Batas Cakupan</h4><p>Membahas proporsi kisi grafis ISO 1219-1 untuk pembacaan dan sketsa teknis; tidak membahas pengaturan layer plotter CAD [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1A dan menjadi acuan visual saat menilai keterbacaan diagram pada Bab 15 dan Bab 19 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Memperbesar sebagian simbol katup secara sepihak sehingga garis pilot tampak seperti saluran kerja utama [S1].</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Jenis Garis: Kerja, Pilot, Drain, dan Enklosur</h3></summary>
  <p><strong>Catatan:</strong> Membedakan makna teknis setiap pola garis kontinu, putus-putus, dan titik-garis dalam rangkaian fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi fungsional saluran utama, sinyal pilot, saluran kebocoran drain, dan batas perakitan komponen dari pola serta ketebalan garis [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Garis tebal kontinu (saluran kerja utama dan hisap/balik); garis putus-putus sedang (saluran pilot dan kontrol sinyal); garis putus-putus halus panjang-pendek atau titik-garis (batas enklosur blok manifold atau unit rakitan); garis tipis paralel (poros mekanik) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis kontinu (tekanan kerja/aliran utama), garis putus-putus (pilot/drain/pembuangan bocor), garis rantai titik-garis (enklosur/batas rakitan unit), dan garis ganda tipis (hubungan poros/mekanik) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi jalur: (1) periksa apakah garis kontinu atau putus-putus; (2) bila putus-putus, telusuri apakah menuju ruang pegas/pilot katup (saluran kontrol) atau langsung ke tangki (saluran drain eksternal); (3) bila membentuk persegi besar membungkus beberapa simbol, perlakukan sebagai batas satu unit fisik manifold atau power pack [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis putus-putus yang keluar dari rumah pompa piston menuju tangki adalah drain selubung (case drain), bukan saluran balik aliran utama. Latihan: Kategorikan enam segmen garis pada satu diagram unit pompa variabel lengkap dengan relief valve dan manifold ke empat jenis fungsi garis ISO 1219-1 [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada klasifikasi jenis garis fluida dan mekanik dasar; simbol pengkabelan listrik khusus di luar cakupan buku ini [S1].</p>
  <h4>Keterkaitan</h4><p>Esensial sebelum memasuki Bab 4 (port X/Y/L hidrolik) dan Bab 8–10 (jalur pilot dan drain internal/eksternal) [S1][S6].</p>
  <h4>Kesalahan umum</h4><p>Mengira garis putus-putus drain memiliki aliran besar seperti saluran balik kerja utama sehingga salah menafsirkan ukuran pipa [S1][S6].</p>
  </details>
  <details>
  <summary><h3>C. Persilangan, Sambungan, dan Konvensi Titik Percabangan</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan ambiguitas hubungan hidraulik ketika dua jalur pipa bertemu atau saling melintasi di atas kertas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan saluran yang benar-benar terhubung secara fluida dari saluran yang hanya bersilangan secara visual di gambar dua dimensi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tanda titik tebal penuh pada persimpangan berbentuk T atau + untuk sambungan fluida; metode lompatan setengah lingkaran versus garis lurus tanpa titik untuk persilangan tanpa sambungan; larangan membuat persimpangan silang (+) terhubung tanpa kehati-hatian [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik simpul (nodus hitam padat berdiameter sekitar 2–3 kali lebar garis kerja) menunjukkan koneksi fluida. Persilangan tanpa titik atau dengan jembatan busur menunjukkan jalur terpisah tanpa aliran silang [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit persimpangan: (1) tandai semua titik temu dua garis atau lebih; (2) pastikan apakah ada titik padat yang disengaja atau hanya artefak tinta cetak; (3) utamakan pola cabang T offset dibanding tanda +; (4) jika ragu pada gambar pindaian lama, verifikasi terhadap tekanan logis kedua jalur dan port fisik di manifold [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur menuju pressure gauge memotong saluran balik ke tangki tanpa titik tebal sehingga tidak terjadi pencampuran tekanan. Latihan: Diberikan sketsa lima persilangan garis tanpa label, tentukan mana yang merupakan percabangan aktif dan mana yang berpotensi menimbulkan kesalahan baca [S1][S2].</p>
  <h4>Batas Cakupan</h4><p>Membahas aturan grafis koneksi saluran fluida; tidak membahas perhitungan kehilangan tekanan fitting tee [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penting saat menelusuri diagram pabrik padat pada Bab 16 hingga Bab 19 [S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap garis yang berpotongan tegak lurus otomatis terhubung atau mengira noda tinta cetak adalah titik percabangan [S2].</p>
  </details>
  <details>
  <summary><h3>D. Konvensi Saluran Pembuangan, Tangki, dan Exhaust Udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembeda visual antara sistem sirkulasi tertutup hidrolik (kembali ke tangki) dan sistem terbuka pneumatik (dibuang ke atmosfer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol reservoir hidrolik bertekanan atmosfer, saluran terendam di bawah permukaan oli, serta simbol exhaust pneumatik bebas dan berperedam [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Simbol tangki terbuka U (kembali di atas permukaan vs terendam di bawah permukaan fluida untuk mencegah aerasi); segitiga kosong pada port exhaust pneumatik (terhubung langsung atau berulir untuk silencer/muffler); larangan menggambar exhaust pneumatik kembali ke kompresor [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tangki hidrolik (persegi terbuka di atas), ujung pipa terendam (garis menyentuh dasar simbol tangki), ujung pipa di atas level (berhenti di atas batas dasar), exhaust pneumatik (segitiga kosong menghadap keluar) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi ujung saluran: (1) periksa medium kerja; (2) pada hidrolik, pastikan apakah ujung saluran balik terendam (untuk mengurangi buih) atau di atas level (umumnya untuk drain khusus tanpa tekanan balik); (3) pada pneumatik, bedakan simbol exhaust tanpa peredam dari simbol yang dilengkapi blok silencer [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Drain case pompa piston pada sistem hidrolik masuk di atas permukaan oli tangki atau melalui jalur terpisah agar bebas tekanan balik. Latihan: Identifikasi empat ujung pembuangan berbeda dari potongan skema press hidrolik dan pick-and-place pneumatik [S1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada simbol ujung pembuangan; desain internal baffle tangki dan ukuran reservoir dibahas di Buku 04 [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2B dengan Bab 3 (port exhaust 3/5) dan Bab 4 (port tank T dan drain L) [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menggambar atau membaca saluran balik drain sebagai saluran yang terhubung seri dengan tekanan kerja sebelum tangki [S1][S6].</p>
  </details>
  <details>
  <summary><h3>E. Arah Aliran, Panah Modifikator, dan Orientasi Simbol</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti berbagai jenis panah pendek, panah miring, serta konsistensi orientasi saat simbol diputar 90 derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan makna panah arah aliran, panah variabilitas mekanis, dan panah kontrol otomatis tanpa membingungkan fungsi komponen [S1].</p>
  <h4>Poin bahasan</h4><p>Panah lurus di dalam kotak (arah aliran tetap); panah silang (aliran bolak-balik di jalur tersebut); panah miring melintasi simbol (besaran dapat diatur secara kontinu); orientasi standar aliran energi dari kiri ke kanan atau bawah ke atas [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Panah aliran (menunjukkan jalur aktif), panah miring panjang (adjustability/variabilitas manual atau otomatis), dan garis aliran normalisasi arah (bawah→atas untuk tekanan naik menuju aktuator) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan modifikator panah: (1) identifikasi apakah panah berada di dalam ruang aliran (arah fluida) atau menembus batas simbol (variabilitas); (2) bila menembus batas simbol dan ditambah garis pegas/pilot, catat bahwa pengaturan bersifat proporsional atau otomatis terhadap sinyal; (3) periksa apakah rotasi 90° tetap mempertahankan kontinuitas jalur internal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup cekik (throttle) tanpa panah miring memiliki lubang tetap, sedangkan yang diberi panah miring 45° dapat disetel operator. Latihan: Tafsirkan perbedaan lima simbol katup aliran yang sama bentuk wadahnya tetapi berbeda konfigurasi panah dan garis miringnya [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada simbol grafis arah dan variabilitas; karakterisasi kurva aliran katup proporsional dibahas pada buku kendali terpisah [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh fondasi Bab 2 dan digunakan secara intensif di Bab 8 hingga Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menyangka panah miring yang memotong simbol throttle menunjukkan arah kemiringan pemasangan pipa di lapangan [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Identifikasi Port dan Penandaan Komponen Pneumatik (ISO 5599 dan ISO 11727)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem penomoran port pneumatik berbasis angka menurut standar ISO 5599-1 dan ISO 11727 agar pembaca tidak tertukar antara jalur suplai, port kerja, pembuangan, dan sinyal pilot.</p>
  <details>
  <summary><h3>A. Sistem Penomoran Port ISO 5599-1 untuk Katup 5/2 dan 5/3</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti setiap angka tunggal dan ganda pada badan serta subbase katup arah pneumatik lima port.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kode angka port 1, 2, 3, 4, 5, 12, dan 14 pada katup pneumatik serta menjelaskan padanan huruf lamanya (P, A, B, R, S, Y, Z) [S4][S5].</p>
  <h4>Poin bahasan</h4><p>Port 1 = suplai tekanan (dahulu P); port 2 dan 4 = keluaran kerja menuju aktuator (dahulu B dan A); port 3 dan 5 = pembuangan/exhaust (dahulu S dan R); port 12 dan 14 = lubang sinyal pilot/aktuasi; tekanan kerja maksimum permukaan dudukan ISO 5599-1 mencapai 1,6 MPa (16 bar) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Angka ganjil tunggal: 1 (suplai), 3 dan 5 (exhaust). Angka genap tunggal: 2 dan 4 (keluaran kerja). Angka dua digit diawali 1: 12 (sinyal menghubungkan 1→2 dan 4→5), 14 (sinyal menghubungkan 1→4 dan 2→3) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hafalan terstruktur ISO 5599-1/11727: digit pertama pada port pilot menunjukkan sumber suplai (1), sedangkan digit kedua menunjukkan port kerja yang diberi tekanan (2 atau 4). Contoh: bila tekanan sinyal masuk di port 14, maka jalur aktif adalah 1 ke 4 (dan 2 membuang ke 3) [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup 5/2 solenoid ganda pada aktuator gripper mendapat pulsa udara di sisi 14 sehingga port 1 terhubung ke 4 (mendorong piston keluar) dan sisi belakang silinder membuang lewat 2→3. Latihan: Tentukan jalur koneksi aktif saat sinyal masuk ke port 12 serta ubah notasi huruf lama P-A-B-R-S ke penomoran angka ISO 5599-1 [S4][S5].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi port dan antarmuka logika ISO 5599-1/11727; dimensi baut dan pola pemesinan subbase dibahas di gambar mekanik pabrik [S4].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2D dan menjadi pembeda langsung terhadap penandaan huruf hidrolik pada Bab 4 [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menukar port 3 dan 5 dengan suplai 1 atau membaca port 14 sebagai saluran pembuangan exhaust [S4][S5].</p>
  </details>
  <details>
  <summary><h3>B. Penandaan Port Aktuasi Pilot 10, 12, dan 14 menurut ISO 11727</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna angka dua digit bagi katup normally open, normally closed, serta fungsi blok aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan kode angka pilot 10, 12, dan 14 pada katup 3/2, 4/2, dan 5/2 sehingga arah gerak katup dapat diprediksi dari diagram [S5].</p>
  <h4>Poin bahasan</h4><p>Kode 10 berarti sinyal pilot memblokir aliran dari port 1 (menghasilkan posisi nol/tertutup terhadap suplai); kode 12 menghubungkan port 1 ke 2; kode 14 menghubungkan port 1 ke 4; penerapan pada katup 3/2 NC versus NO [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Digit pertama = 1 (sumber suplai utama); digit kedua = 0 (blokir aliran), 2 (alirkan ke keluaran 2), atau 4 (alirkan ke keluaran 4) [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi pilot pneumatik: (1) periksa nomor kotak di dekat aktuator solenoid/pilot pada diagram; (2) baca dua digit port (10/12/14); (3) geser secara mental kotak katup yang menempel pada sisi sinyal tersebut ke posisi terhubung dengan garis pipa; (4) cocokkan port 1 dengan port tujuan sesuai digit kedua [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada katup 3/2 pneumatik NC, memberi tekanan pilot pada port 12 menghubungkan 1→2 sehingga silinder kerja tunggal memanjang; jika sinyal masuk ke 10 pada varian NO, port 1 terputus. Latihan: Petakan nomor port pilot yang tepat untuk empat konfigurasi katup 3/2 dan 5/2 dalam sebuah tabel pemeriksaan [S5].</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk penomoran mekanisme pilot pneumatik berbasis angka; tidak mencakup penomoran koil listrik atau terminal PLC [S5].</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 3A dan menjadi prasyarat pembacaan rangkaian berurutan pneumatik pada Bab 17 [S5].</p>
  <h4>Kesalahan umum</h4><p>Mengira angka 10 pada katup 3/2 menunjukkan tekanan kerja minimum 10 bar [S5].</p>
  </details>
  <details>
  <summary><h3>C. Konversi Notasi Lama (P, A, B, R, S) ke Notasi Angka ISO</h3></summary>
  <p><strong>Catatan:</strong> Membantu teknisi yang menangani mesin lintas generasi untuk menerjemahkan penandaan huruf Eropa/DIN lama ke standar angka ISO terkini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi label port huruf lama pada skema pneumatik lama menjadi kode angka ISO 5599/11727 secara akurat tanpa kesalahan sambungan [S4][S5].</p>
  <h4>Poin bahasan</h4><p>Tabel pemetaan satu-ke-satu: P→1, A→4 (atau 2 pada katup 3/2), B→2, R→5 (atau 3 pada katup 3/2), S→3, Z→14, Y→12; kehati-hatian khusus pada katup 3/2 yang hanya memiliki satu port kerja dan satu exhaust [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lama alfabetis (P, A, B, R, S, Y, Z) versus notasi ISO numerik (1, 2, 3, 4, 5, 12, 14) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi aman: (1) pastikan jumlah port fisik katup terlebih dahulu (3/2, 4/2, atau 5/2); (2) petakan suplai P selalu ke 1; (3) periksa posisi istirahat katup di gambar untuk memastikan apakah A mengacu pada port keluaran 2 atau 4; (4) beri catatan konversi ganda di tepi skema selama pemeliharaan [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada katup 5/2 lama tertulis P-A-B-R-S; saat mengganti dengan katup baru berlabel 1-4-2-5-3, teknisi mencocokkan suplai ke 1 dan aktuator maju ke 4. Latihan: Terjemahkan label selang dari satu mesin pengemas tahun 1995 (notasi huruf) ke lembar kerja katup baru berstandar ISO 5599-1 [S4][S5].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada padanan pneumatik; sistem hidrolik tetap menggunakan huruf P, T, A, B menurut ISO 9461 [S6].</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 3A–3B dengan Bab 4 sehingga pembaca tidak mencampur huruf hidrolik dan huruf pneumatik lama [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penulisan R dan S pada skema pneumatik lama dengan port balik T pada sistem hidrolik [S4][S6].</p>
  </details>
  <details>
  <summary><h3>D. Kode Penandaan Komponen pada Diagram Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur kode identitas unik komponen (tag) untuk mempermudah pencarian barang di panel maupun daftar komponen (BOM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan membedakan penomoran tag kelompok aktuator, katup kontrol arah, katup pemroses sinyal, serta unit suplai pada skema pneumatik industri [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Sistem penandaan numerik berlapis (contoh: 1.0 = silinder kelompok 1; 1.1 = katup daya utama; 1.2/1.4 = katup sinyal gerak maju; 1.3/1.5 = katup sinyal gerak mundur; 0.1/0.2 = unit suplai udara FRL) dan variasi penandaan huruf-angka ISO 1219-2 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kelompok (angka depan sebelum titik = nomor aktuator/rangkaian), indeks fungsi (angka belakang: genap = sinyal ekstensi, ganjil = sinyal retraksi, 0 = aktuator, 1 = katup daya) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan tag: (1) kelompokkan semua komponen berdasarkan angka pertama tag; (2) temukan aktuator .0 sebagai pusat tiap kelompok; (3) telusuri katup daya .1 tepat di bawahnya; (4) pisahkan elemen sinyal maju (angka genap) dan sinyal mundur (angka ganjil) untuk memeriksa konflik sinyal [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup 2.2 adalah elemen sinyal yang memicu langkah maju silinder 2.0 melalui katup kontrol arah 2.1. Latihan: Beri kode identitas standar untuk rangkaian dua silinder pneumatik yang terdiri atas dua aktuator, dua katup 5/2, empat limit valve, dan satu unit FRL [S2].</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan konvensi tag pneumatik umum sesuai prinsip ISO 1219-2; penamaan tag spesifik tiap pabrikan otomotif tetap harus diverifikasi pada legenda gambar [S2].</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 15 (penomoran multilembar) dan Bab 17 (rangkaian gerak berurutan pneumatik) [S2].</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua katup sinyal dari kelompok aktuator berbeda karena tidak memeriksa digit pertama pada tag [S2].</p>
  </details>
  <details>
  <summary><h3>E. Tekanan Kerja dan Penandaan Khusus pada Katup Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pembacaan parameter operasi di dekat simbol katup pneumatik agar selaras dengan batas standar antarmuka ISO 5599-1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah spesifikasi tekanan suplai dan gaya dorong silinder pneumatik di diagram konsisten terhadap batas aman dudukan katup [S4][S7].</p>
  <h4>Poin bahasan</h4><p>Pencantuman tekanan nominal kerja (umumnya 0,6 MPa / 6 bar gauge); batas maksimum antarmuka ISO 5599-1 sebesar 1,6 MPa (16 bar); kalkulasi gaya silinder pneumatik dasar untuk verifikasi cepat di skema [S4][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kerja $p$ (bar atau MPa gauge), diameter bore silinder $D$ (m), luas penampang $A = \pi D^2/4$ ($\text{m}^2$), gaya teoritis $F = p \cdot A$ (N) [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus gaya dorong teoritis silinder kerja tunggal/maju: $F = p \cdot (\pi D^2 / 4)$. Untuk $p = 6\text{ bar} = 6 \times 10^5\text{ Pa}$ dan $D = 40\text{ mm} = 0,040\text{ m}$, diperoleh $A = 1,2566 \times 10^{-3}\text{ m}^2$ dan $F = 754,0\text{ N}$ (sebelum faktor gesekan seal) [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diagram menunjukkan silinder berlabel D40 dengan suplai regulator 6,0 bar sehingga gaya teoritisnya sekitar 754,0 N. Latihan: Hitung gaya teoritis silinder bor 50 mm pada tekanan kerja 5 bar dan pastikan nilainya masih jauh di bawah batas antarmuka katup ISO 5599-1 (16 bar) [S4][S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya verifikasi perhitungan cepat dari label diagram; tidak membahas perhitungan konsumsi udara kompresor penuh atau penurunan tekanan pipa panjang [S4][S7].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 dan memberikan intuisi kuantitatif sebelum masuk ke perhitungan silinder hidrolik pada Bab 7 [S7].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan absolut 7 bar alih-alih tekanan gauge 6 bar saat menghitung gaya dorong silinder yang membuang ke atmosfer [S7].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Identifikasi Port, Subplate, dan Solenoid Hidrolik (ISO 9461)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar ISO 9461:1992 untuk penandaan huruf port hidrolik, saluran pilot serta drain internal/eksternal, antarmuka subplate, dan penamaan solenoid agar sesuai dengan port yang diberi tekanan.</p>
  <details>
  <summary><h3>A. Port Utama P, T, A, dan B menurut ISO 9461:1992</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi huruf baku untuk saluran daya dan saluran kerja pada komponen hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi port P, T, A, dan B pada katup arah, subplate, dan manifold hidrolik sesuai standar ISO 9461:1992 [S6].</p>
  <h4>Poin bahasan</h4><p>P = inlet fluida bertekanan (pump/pressure); T = saluran balik ke tangki (tank/return); A dan B = port keluaran kerja menuju aktuator; penulisan pada permukaan dudukan serta korespondensi langsung terhadap simbol ISO 1219 [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>P (supply/inlet tekanan), T (return/outlet ke tangki), A dan B (port kerja menuju sisi cap dan sisi rod silinder atau kedua port motor hidrolik) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan cepat di skema: (1) pastikan garis kontinu dari pompa selalu berlabuh di port P; (2) pastikan garis balik menuju simbol tangki selalu keluar dari port T; (3) telusuri jalur A dan B hingga mencapai silinder atau motor; (4) verifikasi urutan label pada blok manifold saat inspeksi lapangan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada katup 4/3 pusat tertutup, seluruh jalur P, T, A, dan B diblokir pada posisi netral sehingga tekanan pompa tertahan dan aktuator terkunci. Latihan: Cocokkan empat label port P, T, A, B dari sebuah skema hidrolik press dengan port fisik pada gambar potongan blok manifold sederhana [S6].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi huruf ISO 9461:1992; pemilihan ukuran ulir BSPP/NPT/SAE tidak dibahas di bab ini [S6].</p>
  <h4>Keterkaitan</h4><p>Berkebalikan langsung dengan sistem angka pneumatik pada Bab 3 dan menjadi prasyarat Bab 8–10 [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menukar jalur T bertekanan rendah dengan jalur A/B atau menghubungkan saluran kerja langsung ke tangki tanpa melewati katup arah [S6].</p>
  </details>
  <details>
  <summary><h3>B. Port Pilot X, Y, dan V serta Saluran Drain L</h3></summary>
  <p><strong>Catatan:</strong> Membedakan saluran sinyal pengendali berdebit kecil dari saluran utama dan saluran pembuangan kebocoran internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan peran port X, Y, V, dan L pada katup berpenggerak pilot, katup tekanan, serta rumah pompa/motor hidrolik [S6].</p>
  <h4>Poin bahasan</h4><p>X = suplai pilot tekanan eksternal; Y = saluran balik pilot atau drain eksternal dari ruang kontrol; V = port venting pilot (pembebasan tekanan ke tangki untuk unloading); L = drain kebocoran internal selubung komponen ke tangki; M = titik pengambilan sampel atau pemasangan manometer [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>X (pilot pressure), Y (pilot drain/return), V (venting pilot), L (leakage drain), dan M (monitoring/measurement port) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penelusuran port bantu: (1) identifikasi garis putus-putus yang masuk ke sisi pilot katup sebagai jalur X; (2) periksa apakah drain ruang pegas kembali lewat T (internal) atau keluar sendiri melalui Y (eksternal); (3) tandai titik M sebagai port pemasangan pressure gauge atau test point cepat [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup relief yang dioperasikan pilot memiliki port V yang jika dibuka ke tangki akan membuat katup relief membuang aliran pompa hampir tanpa tekanan (unloading). Latihan: Bedakan fungsi port Y, V, dan L pada tiga komponen berbeda (katup arah pilot, katup relief, pompa piston) dari satu skema HPU [S6].</p>
  <h4>Batas Cakupan</h4><p>Membahas makna fungsional label port bantu ISO 9461:1992; tidak mencakup perhitungan penurunan tekanan jalur pilot panjang [S6].</p>
  <h4>Keterkaitan</h4><p>Mengaitkan konvensi garis putus-putus Bab 2B dengan struktur katup pilot pada Bab 9 dan Bab 10 [S1][S6].</p>
  <h4>Kesalahan umum</h4><p>Menyumbat port Y atau L eksternal dengan plug baja sehingga tekanan terjebak dan merusak seal batang katup atau selubung pompa [S6].</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Penandaan Solenoid terhadap Port Bertekanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan krusial penamaan solenoid a/b pada katup hidrolik agar teknisi langsung mengetahui sisi mana yang bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan ISO 9461:1992 bahwa huruf solenoid harus bersesuaian dengan port kerja utama yang diberi tekanan ketika solenoid aktif [S6].</p>
  <h4>Poin bahasan</h4><p>Solenoid 'a' menghubungkan P ke A (dan B ke T) saat diberi energi listrik; solenoid 'b' menghubungkan P ke B (dan A ke T); pengecekan visual posisi kotak katup terdekat dengan simbol kumparan solenoid [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kode solenoid 'a' (mengaktifkan aliran P→A), kode solenoid 'b' (mengaktifkan aliran P→B), kotak netral tengah (posisi de-energized untuk katup tiga posisi) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca aksi solenoid: (1) tentukan sisi kiri dan kanan simbol katup arah 4/3; (2) dorong kotak sisi solenoid yang aktif ke garis port P, T, A, B; (3) pastikan jalur panah menghubungkan P ke huruf yang sama dengan label solenoid tersebut; (4) catat dampak tekanan balik pada sisi port yang terhubung ke T [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat teknisi menguji manual override solenoid 'a' pada katup hidrolik pengangkat, oli mengalir dari P menuju port A di sisi cap silinder sehingga batang piston memanjang. Latihan: Periksa dua skema katup 4/3 berbeda pabrikan dan identifikasi apakah label solenoid 'a' dan 'b' konsisten dengan aturan ISO 9461:1992 [S6].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada logika korespondensi solenoid terhadap port hidrolik; rangkaian listrik penggerak relay dan PLC di luar cakupan [S6].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat utama untuk membaca aktuasi elektrik pada Bab 9C dan pemecahan masalah skema pabrik pada Bab 18 [S6].</p>
  <h4>Kesalahan umum</h4><p>Membalik posisi kabel solenoid a dan b saat pemasangan ulang karena mengira keduanya hanya penomoran acak kiri-kanan [S6].</p>
  </details>
  <details>
  <summary><h3>D. Port Ganda, Subplate, dan Konvensi Nomor Indeks</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana katup berlapis atau manifold multi-stasiun menandai beberapa port kerja serupa tanpa membingungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan penandaan indeks numerik pada port berulang (misalnya A1, A2, P1, P2, M1) pada subplate dan blok manifold terintegrasi [S6].</p>
  <h4>Poin bahasan</h4><p>Penomoran indeks pada port dengan fungsi identik; perbedaan port suplai utama versus port cabang sekunder pada manifold modular; penandaan titik uji tekanan M di beberapa lokasi untuk isolasi gangguan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Prefiks huruf fungsi (P, T, A, B, M, X, Y, L) diikuti sufiks angka indeks (1, 2, 3...) yang mengidentifikasi urutan stasiun atau cabang [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan manifold: (1) buat daftar semua port pada permukaan luar blok sesuai label ISO 9461; (2) kelompokkan port berdasarkan sufiks stasiun (misalnya A1/B1 untuk silinder klem, A2/B2 untuk silinder dorong); (3) tandai titik M1 (tekanan pompa) dan M2 (tekanan tereduksi) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Blok manifold tiga stasiun menggunakan label P1, T1 untuk saluran suplai utama masuk serta pasangan A1/B1, A2/B2, A3/B3 untuk tiga aktuator berbeda. Latihan: Rancang daftar identifikasi port berindeks untuk sebuah manifold hidrolik dengan dua katup arah dan dua titik uji tekanan M [S6].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tata penandaan logis subplate/manifold; tidak membahas gambar pengeboran lubang saluran internal manifold (cross-drilling) [S6].</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 4A–4C menuju pemahaman blok terintegrasi dan modul simbol ISO 1219-3 pada Bab 15 [S3][S6].</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka indeks pada P1 dan P2 berarti tingkat tekanan yang berbeda padahal keduanya terhubung ke galeri tekanan yang sama [S6].</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Port Hidrolik versus Pneumatik pada Sistem Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menekankan disiplin pemisahan penandaan saat satu mesin produksi memiliki rangkaian hidrolik dan pneumatik berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dengan cepat instruksi port huruf hidrolik (ISO 9461) dari port angka pneumatik (ISO 5599/11727) dalam mesin hibrida [S4][S6].</p>
  <h4>Poin bahasan</h4><p>Matriks perbandingan P/T/A/B/X/Y/L versus 1/2/3/4/5/12/14; alasan teknis pemisahan medium dan keberadaan saluran drain L pada hidrolik; pencegahan kontaminasi silang saat pemeliharaan [S4][S5][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem fluida cair tertutup (P, T, A, B, X, Y, V, L, M) versus sistem gas terbuka (1, 2, 3, 4, 5, 10, 12, 14) [S4][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi pada panel hibrida: (1) pastikan warna dan simbol segitiga (hitam vs kosong) di skema; (2) periksa awalan tag dokumen (-HYD atau -PNU); (3) pastikan port pembuangan hidrolik menuju tangki T dan pembuangan pneumatik menuju silencer 3/5; (4) jangan pernah mencampur tabel konversi [S1][S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin cetak injeksi memiliki sistem penjepit cetakan hidrolik (port P, T, A, B) dan ejektor bantu pneumatik (port 1, 2, 3, 4, 5). Latihan: Audit satu halaman daftar sambungan mesin hibrida yang mencampurkan 10 label port dan pisahkan menjadi kelompok ISO 9461 dan ISO 5599-1 [S4][S6].</p>
  <h4>Batas Cakupan</h4><p>Membahas perbandingan identifikasi port saja; tidak membahas perancangan aktuator elektro-hidrolik atau air-over-oil booster [S4][S6].</p>
  <h4>Keterkaitan</h4><p>Menutup pasangan Bab 3–4 sebelum melangkah ke simbol komponen penggerak energi pada Bab 5 [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Membaca huruf A pada skema pneumatik lama dan huruf A pada skema hidrolik sebagai prosedur koneksi yang sama persis tanpa melihat apakah exhaust harus kembali ke tangki [S4][S6].</p>
  </details>
  <details>
  <summary><h3>F. Studi Kasus Pembacaan Pelat Nama dan Subplate Aktual</h3></summary>
  <p><strong>Catatan:</strong> Melatih transisi dari membaca huruf pada kertas menuju mengenali stempel aktual di permukaan logam katup pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan tanda cetak atau stempel port ISO 9461 di permukaan logam subplate dengan posisi kotak pada diagram rangkaian [S6][S7].</p>
  <h4>Poin bahasan</h4><p>Orientasi pemasangan katup cetop/ISO 4401 dilihat dari atas versus bawah; perbedaan pola port pada sisi kerja versus sisi solenoid; pemetaan titik uji tekanan M dan port pilot X/Y [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Pola dudukan standar (tampak permukaan pemasangan subplate), posisi simetri dan asimetri pin pemosisian untuk mencegah pemasangan terbalik [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lapangan: (1) identifikasi arah hadap solenoid kiri/kanan pada subplate; (2) cocokkan huruf stempel P, T, A, B di badan katup; (3) periksa apakah tersedia port bantu X, Y yang tersumbat plug atau terbuka menuju saluran blok; (4) catat kesesuaian dengan diagram sebelum melepas baut [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mengganti katup 4/3 pada mesin bending, teknisi memastikan pin lokasi cocok dan posisi saluran T mengarah sesuai panah di diagram sebelum mengencangkan empat baut pengikat. Latihan: Diberikan sketsa pelat muka katup dengan stempel P, T, A, B, X, Y, tandai ke mana setiap saluran terhubung pada diagram rangkaian [S6].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi penandaan fisik terhadap diagram; prosedur torsi pengencangan baut dan perawatan seal dibahas pada panduan pemeliharaan pabrik [S6].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan kesiapan praktis sebelum mempelajari simbol pompa dan kompresor pada Bab 5 [S6][S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang katup pengganti hanya berdasarkan kesamaan bentuk luar tanpa memverifikasi jalur T internal versus Y eksternal pada stempel badan katup [S6].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Simbol Penggerak Energi: Pompa Hidrolik dan Kompresor Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pembeda simbol grafis pompa hidrolik perpindahan tetap dan variabel, arah putaran poros, saluran case drain, serta kompresor udara satu maupun dua arah.</p>
  <details>
  <summary><h3>A. Pompa Hidrolik Perpindahan Tetap Searah dan Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simbol pompa dasar dari variasi jumlah segitiga dan orientasi poros input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pompa hidrolik fixed displacement searah dan dua arah beserta arah aliran kerja dari simbol lingkaran dan segitiga hitam [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Lingkaran pompa dengan satu segitiga hitam mengarah keluar (aliran searah); dua segitiga hitam berlawanan mengarah keluar (aliran dua arah/reversible); simbol poros putar garis ganda paralel dan panah lengkung arah putaran [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga hitam penuh di tepi dalam lingkaran mengarah keluar = sumber energi hidrolik (pompa). Garis ganda = poros mekanik penggerak. Panah lengkung = arah rotasi poros yang diizinkan (CW/CCW) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan simbol pompa: (1) pastikan segitiga terisi hitam penuh dan mengarah keluar; (2) hitung jumlah segitiga (1 = searah, 2 = dua arah); (3) periksa sisi hisap (terhubung ke tangki) dan sisi tekan (menuju sistem); (4) verifikasi hubungan debit teoritis $Q_{th} = D_p \cdot n / 1000$ [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa roda gigi berkapasitas $D_p = 16\text{ cm}^3/\text{rev}$ diputar motor listrik $n = 1450\text{ rpm}$ menghasilkan debit teoritis $Q_{th} = 16 \times 1450 / 1000 = 23,20\text{ L/min}$ dan pada efisiensi volumetrik $\eta_v = 0,92$ debit aktualnya $Q_{act} = 21,34\text{ L/min}$ [S7]. Latihan: Gambar ulang dan beri label sisi hisap, tekan, dan poros pada pompa dua arah serta hitung debit teoritisnya pada 1200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada interpretasi simbol dan verifikasi debit label; konstruksi internal roda gigi, vane, dan piston dibahas pada Buku 03 [S1][S7].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1C dan berpasangan dengan simbol motor hidrolik pada Bab 6 [S1].</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara simbol pompa (segitiga keluar) dan simbol motor hidrolik (segitiga masuk) saat membaca rangkaian hidrostatis [S1].</p>
  </details>
  <details>
  <summary><h3>B. Pompa Perpindahan Variabel dan Kompensator Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modifikator panah miring dan garis sinyal kontrol pada pompa hidrolik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol pompa piston atau vane variabel termasuk indikasi pengaturan manual, kompensator tekanan, dan load sensing [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Panah miring 45° melintasi lingkaran pompa (kapasitas perpindahan dapat diubah); panah miring dilengkapi simbol pegas dan garis putus-putus pilot internal dari sisi tekan (pressure-compensated); tambahan jalur pilot eksternal X (load-sensing) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Panah diagonal panjang (variable displacement), blok kontrol persegi kecil menempel di lingkaran (mekanisme kompensator), dan garis putus-putus drain ke tangki (case drain L) [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dekomposisi pompa variabel: (1) kenali lingkaran pompa dengan segitiga keluar; (2) catat keberadaan panah miring variabilitas; (3) periksa kotak kontrol yang terhubung (manual, pilot tekanan, atau solenoid proporsional); (4) pastikan adanya jalur putus-putus case drain menuju tangki [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada simbol pompa kompensator tekanan, saat tekanan keluar mencapai nilai pegas kompensator, garis pilot menekan mekanisme pengatur sehingga sudut pelat miring mengecil dan debit turun mendekati nol. Latihan: Uraikan fungsi masing-masing elemen kontrol pada sketsa simbol pompa load-sensing lengkap dengan garis drain [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis kestabilan dinamika kompensator atau perhitungan torsi poros piston aksial [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2E (panah miring) dengan pembacaan HPU kompleks pada Bab 16 dan Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan garis putus-putus case drain di simbol pompa variabel sehingga salah mengira pompa tidak memiliki saluran pengembalian kebocoran [S1][S6].</p>
  </details>
  <details>
  <summary><h3>C. Unit Pompa Ganda (Tandem) dan Penggerak Utama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca dua pompa yang berbagi satu poros motor listrik atau mesin diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan simbol pompa ganda atau pompa ganda terkopel pada satu garis poros mekanik serta mengetahui perbedaan simbol penggerak listrik dan mesin bakar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Lingkaran bertuliskan huruf M (motor listrik penggerak) atau kotak berlabel mesin penggerak primer; dua atau lebih simbol pompa yang dihubungkan oleh garis ganda poros kontinu yang sama; pembagian aliran tekanan tinggi–rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>M di dalam lingkaran (motor listrik), garis ganda (poros kopel mekanik), titik percabangan hisap bersama menuju dua pompa tandem [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan unit ganda: (1) identifikasi sumber gerak utama di ujung poros; (2) hitung berapa unit pompa yang terpasang seri pada garis ganda yang sama; (3) telusuri apakah kedua pompa memakai saluran hisap tunggal atau terpisah; (4) bedakan kapasitas atau fungsi rangkaian masing-masing keluaran [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin press memakai pompa tandem berkapasitas besar (untuk langkah cepat bertekanan rendah) dan pompa kecil (untuk langkah penekanan tinggi) yang digerakkan satu motor listrik 15 kW. Latihan: Telusuri aliran keluar dari pompa tandem pada skema sederhana dan tandai katup unloading yang mengistirahatkan pompa besar saat tekanan naik [S2].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan simbol rakitan penggerak utama; pemilihan daya motor kW dan ukuran kopling dibahas di Buku 03 dan Buku 04 [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5A–5B dan menjadi fondasi pembacaan enklosur power pack pada Bab 12 dan Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira dua lingkaran pompa pada satu garis ganda selalu berarti dua pompa terhubung secara seri hidrolik (tekanan saling menjumlah) [S1].</p>
  </details>
  <details>
  <summary><h3>D. Simbol Kompresor Udara dan Pompa Vakum Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konvensi segitiga kosong untuk unit pemampat udara serta orientasi khusus bagi pompa vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol kompresor udara perpindahan tetap, kompresor variabel, serta pompa vakum/generator vakum berdasarkan arah segitiga kosong [S1].</p>
  <h4>Poin bahasan</h4><p>Lingkaran dengan satu segitiga kosong mengarah keluar (kompresor searah); tambahan segitiga atau garis penanda dua tahap dengan intercooler; orientasi segitiga kosong yang menghisap udara dari sisi sistem menuju atmosfer (pompa vakum) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga kosong putih mengarah keluar = kompresor pneumatik. Blok pendingin di antara dua lingkaran kompresor = pendingin antara (intercooler) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pembacaan unit suplai udara: (1) pastikan segitiga tidak diarsir hitam; (2) cek apakah ujung hisap diambil dari simbol segitiga kosong atmosfer; (3) bila terdapat dua tahap kompresi, kenali simbol cooler di antara keduanya; (4) pastikan ada tangki penerima udara (receiver) sebelum masuk ke jaringan distribusi [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem penanganan lembaran kaca memakai simbol ejektor vakum berbasis venturi yang digambar dengan nosel menyempit dan panah keluar menuju peredam. Latihan: Bedakan tiga simbol pneumatik berikut dari sketsa: kompresor searah, kompresor variabel, dan ejektor vakum [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi kompresibilitas adiabatik atau ukuran tangki receiver kompresor udara [S1].</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 13 (unit FRL) dan Bab 17 (rangkaian pneumatik dasar) [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggambar simbol kompresor udara dengan segitiga hitam karena tidak menyadari perbedaan visual hidrolik dan pneumatik [S1].</p>
  </details>
  <details>
  <summary><h3>E. Enklosur Power Pack, Saluran Hisap, dan Strainer Awal</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan bagaimana pompa dikelilingi garis titik-garis enklosur bersama motor penggerak dan tangki dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca satu kesatuan simbol unit tenaga hidrolik (HPU) yang digabung dalam batas garis titik-garis enklosur [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Garis titik-garis tipis mengelilingi tangki, motor listrik, kopling, pompa, dan relief valve dasar; pembeda saluran hisap di bawah level oli versus di atas tangki; simbol saringan hisap (strainer) sebelum inlet pompa [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis rantai titik-garis = batas enklosur unit fisik tunggal (power pack). Belah ketupat dengan garis putus-putus vertikal = filter/strainer [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca blok HPU: (1) ikuti batas garis titik-garis untuk mengenali komponen yang sudah terpasang pabrik dalam satu rangka; (2) hitung saluran utama yang keluar menembus batas enklosur (biasanya P, T, dan L); (3) periksa keberadaan katup relief pengaman utama di dalam unit [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah HPU sederhana memiliki empat saluran menembus garis enklosur: P (suplai utama), T (balik tangki), L (drain komponen), dan satu titik sambungan gauge M. Latihan: Inventarisasi tujuh komponen yang berada di dalam garis enklosur sebuah power pack standar dan tentukan mana yang bertekanan tinggi versus rendah [S2].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan batas enklosur simbol; pemilihan komponen tangki, pendingin, dan akumulator rinci ada di Buku 04 [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan menyiapkan pembaca menghadapi simbol komponen bantu pada Bab 12 dan Bab 13 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis titik-garis enklosur adalah jalur pipa drain tambahan yang harus dihubungkan ke tangki lain [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Simbol Penggerak Akhir Berputar: Motor Hidrolik dan Motor Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembacaan simbol motor hidrolik dan motor pneumatik (searah, dua arah, variabel), unit pompa-motor gabungan, serta aktuator ayun terbatas (semi-rotary actuator).</p>
  <details>
  <summary><h3>A. Motor Hidrolik Perpindahan Tetap Searah dan Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan orientasi segitiga hitam menghadap ke dalam lingkaran sebagai tanda konversi energi fluida ke gerak putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol motor hidrolik fixed displacement satu arah dan dua arah serta mengidentifikasi port drain selubungnya [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Lingkaran dengan satu segitiga hitam mengarah ke dalam (motor searah); dua segitiga hitam berlawanan mengarah ke dalam (motor dua arah); saluran drain selubung (case drain) untuk motor bertekanan balik rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga hitam penuh di tepi dalam lingkaran mengarah ke pusat = motor hidrolik (penerima energi fluida). Garis putus-putus keluar dari keliling lingkaran = drain L [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi motor hidrolik: (1) pastikan puncak segitiga menunjuk ke arah pusat lingkaran; (2) periksa apakah motor dilengkapi drain eksternal L agar tidak merusak shaft seal saat tekanan balik tinggi; (3) perhatikan garis poros ganda sebagai keluaran torsi mekanik [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor hidrolik penggerak konveyor memiliki dua segitiga hitam mengarah masuk sehingga dapat berputar maju maupun mundur tergantung posisi katup arah 4/3. Latihan: Tunjukkan pada diagram sirkuit hidrostatis mana simbol yang bertindak sebagai pompa dan mana yang bertindak sebagai motor berdasarkan orientasi segitiga [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus efisiensi torsi internal motor orbit, gear, atau piston radial (dibahas pada Buku 06) [S1].</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Bab 5A dan menjadi dasar pembacaan sistem penggerak rotasi pada Bab 16 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sebuah motor dapat dioperasikan tanpa saluran drain eksternal padahal diagram menampilkan garis putus-putus keluar dari selubungnya [S1][S6].</p>
  </details>
  <details>
  <summary><h3>B. Motor Hidrolik Variabel dan Transmisi Hidrostatis</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembacaan simbol motor berkapasitas variabel serta unit terintegrasi pompa-motor dalam satu rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan simbol motor variabel dan unit pompa-motor bolak-balik (pump/motor unit) pada rangkaian penggerak beban berat [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Panah miring 45° melintasi lingkaran motor variabel; simbol kombinasi dengan segitiga mengarah keluar dan masuk (dapat bekerja sebagai pompa sekaligus motor saat pengereman regeneratif); jalur flushing dan relief silang pada transmisi tertutup [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Panah diagonal panjang (kapasitas dapat diubah), pasangan segitiga keluar-masuk (operasi empat kuadran sebagai pompa/motor) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi unit gabungan: (1) periksa arah segitiga di kedua sisi lingkaran; (2) bila satu segitiga keluar dan satu segitiga masuk berada pada poros yang sama, unit tersebut adalah pompa-motor; (3) catat saluran drain yang selalu aktif baik saat mendorong beban maupun saat pengereman [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin winch derek, motor hidrolik beroperasi sebagai pompa saat beban turun sehingga membutuhkan katup penahan beban (counterbalance) agar tidak meluncur bebas. Latihan: Identifikasi empat kondisi aliran (maju, mundur, mengerem, diam) pada skema sirkuit tertutup pompa variabel dan motor tetap [S1].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan simbol grafis transmisi hidrostatis; tidak membahas desain kendali elektronik pompa-motor [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6A dan mengaitkan konsep dengan katup tekanan counterbalance pada Bab 10 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira satu lingkaran dengan dua segitiga (satu masuk, satu keluar) adalah kesalahan gambar cetak [S1].</p>
  </details>
  <details>
  <summary><h3>C. Motor Pneumatik dan Simbol Arah Putar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol motor udara bertekanan dengan segitiga kosong menghadap ke dalam lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol motor pneumatik satu arah dan dua arah serta kebutuhan pembuangan exhaust bebas maupun berperedam [S1].</p>
  <h4>Poin bahasan</h4><p>Lingkaran dengan segitiga kosong mengarah ke pusat; perbedaan jumlah segitiga (1 = searah, 2 = dua arah); sambungan exhaust ke atmosfer melalui silencer; pemakaian simbol pelumas udara di hulu [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga kosong putih menghadap ke dalam = motor pneumatik. Panah lengkung di atas garis poros = arah putaran keluaran [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan motor udara: (1) pastikan arsiran segitiga kosong; (2) hitung jumlah port kerja (satu atau dua) untuk menentukan arah putar; (3) periksa keberadaan unit pelumas (lubricator) di hulu bila motor tipe vane membutuhkan pelumasan kabut oli; (4) pastikan ada silencer di jalur buang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obeng pneumatik otomatis memakai motor udara dua arah yang dikendalikan katup 5/2 dan exhaust melalui peredam suara ganda. Latihan: Bandingkan simbol motor hidrolik dua arah dan motor pneumatik dua arah lalu sebutkan tiga pembeda visual utamanya [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis konsumsi udara SCFM atau penurunan torsi motor vane akibat ekspansi adiabatik [S1].</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kompresor pada Bab 5D dan unit FRL pada Bab 13 [S1].</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa adanya jalur pelumas udara di hulu motor pneumatik pada gambar pabrik [S1].</p>
  </details>
  <details>
  <summary><h3>D. Aktuator Ayun Terbatas (Semi-Rotary Actuator)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol komponen yang menghasilkan gerakan sudut terbatas (misalnya 90° hingga 270°) tanpa putaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol aktuator semi-rotary hidrolik dan pneumatik beserta indikasi sudut putar dan peredam ujung langkah [S1].</p>
  <h4>Poin bahasan</h4><p>Busur setengah lingkaran (atau sebagian lingkaran) dengan garis poros dan segitiga hitam/kosong yang menunjukkan gerak bolak-balik sudut terbatas; perbedaan dengan motor putaran kontinu; penandaan sudut nominal misalnya 90° atau 180° [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol busur parsial (gerakan ayun terbatas), dua segitiga berhadapan di dalam busur (gerakan bolak-balik sudut), modifikator kotak kecil di ujung (cushioning/peredaman) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi aktuator ayun: (1) bedakan bentuk busur parsial dari lingkaran penuh; (2) cek arsiran segitiga untuk mengetahui medium (cair/gas); (3) baca angka derajat bila tercantum di sebelah simbol; (4) pastikan adanya katup pengatur aliran jika kecepatan ayun perlu dikontrol [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemutar palet 180° di jalur perakitan menggunakan aktuator semi-rotary pneumatik dengan bantalan peredam udara di kedua ujung ayunannya. Latihan: Klasifikasikan empat simbol penggerak berputar (motor hidrolik tetap, motor hidrolik variabel, motor pneumatik dua arah, aktuator ayun pneumatik 90°) berdasarkan bentuk rangka dan segitiganya [S1].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan simbol grafis saja; tidak membahas perhitungan momen inersia beban ayun [S1].</p>
  <h4>Keterkaitan</h4><p>Menjembatani penggerak putar Bab 6 menuju aktuator gerak lurus pada Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira aktuator semi-rotary adalah motor hidrolik yang rusak atau gambar motor yang terpotong saat pencetakan [S1].</p>
  </details>
  <details>
  <summary><h3>E. Rem Mekanis Terintegrasi dan Penandaan Arah Putaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan elemen pengunci poros atau rem pelepas tekanan yang sering menempel pada motor hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol rem mekanis pegas (spring-applied, hydraulically released brake) yang terintegrasi dengan motor hidrolik pada sistem angkat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kotak rem dengan garis pegas di satu sisi (mengunci saat tidak ada tekanan) dan garis pilot pelepas rem di sisi lain; keterhubungan poros ganda antara motor dan blok rem; alasan keselamatan fail-safe [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol blok sepatu rem di garis ganda poros, pegas pengunci (penekan mekanis normal), jalur pilot putus-putus (pelepas tekanan hidrolik) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi keamanan rem pada diagram: (1) cari garis ganda poros keluar dari motor; (2) periksa apakah ada kotak rem pegas di sepanjang poros tersebut; (3) telusuri asal tekanan pelepas rem (biasanya dari jalur suplai utama melalui shuttle valve); (4) pastikan rem terkunci saat tekanan turun ke nol [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor roda gigi penggerak derek memakai rem multi-pelat terpasang pegas yang baru terbuka saat tekanan hidrolik pada jalur pilot mencapai minimal 18 bar. Latihan: Telusuri jalur pembuka rem pada skema winch hidrolik sederhana dan jelaskan kondisi rem saat pompa mati [S2].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada simbol fungsi rem mekanis-hidrolik; tidak membahas perhitungan koefisien gesek kampas rem [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan pemahaman terhadap simbol aktuator linear pada Bab 7 serta skema keselamatan pada Bab 19 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rem pegas terbuka saat mesin dimatikan sehingga keliru menilai keamanan beban gantung [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Simbol Aktuator Linear: Silinder Kerja Tunggal, Ganda, dan Teleskopik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas berbagai bentuk grafis silinder hidrolik dan pneumatik, rasio luas diferensial batang piston, peredam akhir langkah (cushioning), serta sensor posisi terintegrasi.</p>
  <details>
  <summary><h3>A. Silinder Kerja Tunggal dan Pengembali Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur simbol silinder satu port daya dengan pengembalian pegas atau gaya gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol silinder kerja tunggal pengembali pegas, silinder kembali oleh beban luar, serta silinder plunger/ram [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Kotak silinder dengan satu port fluida di sisi cap; garis zigzag pegas di dalam atau di luar simbol batang piston (spring return); lubang pernapasan atmosfer kecil pada sisi tanpa tekanan untuk pneumatik; simbol plunger berdiameter batang sama dengan bore [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Satu saluran masuk fluida, garis pegas zigzag (gaya pembalik), tanda segitiga kosong kecil di sisi lain (breather/venting atmosfer) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan silinder kerja tunggal: (1) hitung jumlah port kerja pada simbol (1 port = kerja tunggal); (2) periksa ada atau tidaknya pegas pembalik di sisi batang; (3) pastikan jika pegas berada di sisi cap maka posisi normal silinder adalah memanjang (normally extended); (4) pada hidrolik plunger, perhatikan arah gaya gravitasi [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder penjepit cepat pneumatik memakai katup 3/2 NC sehingga saat listrik mati, udara membuang ke atmosfer dan pegas mengembalikan batang piston. Latihan: Bedakan tiga sketsa simbol silinder kerja tunggal (normal masuk dengan pegas, normal keluar dengan pegas, plunger hidrolik) dan sebutkan katup penggerak minimalnya [S1].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan simbol dan fungsi dasar; tidak membahas perhitungan konstanta pegas internal atau buckling batang panjang [S1].</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan katup 3/2 pneumatik pada Bab 3B dan Bab 8 [S1][S5].</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan silinder kerja tunggal ke katup 4/2 tanpa menyumbat satu port kerja atau gagal mengenali posisi normal memanjang [S1].</p>
  </details>
  <details>
  <summary><h3>B. Silinder Kerja Ganda dan Rasio Diferensial Batang Piston</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol silinder dua port serta cara menghitung beda gaya dan kecepatan antara langkah maju dan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol silinder kerja ganda batang tunggal dan batang ganda (through-rod) serta memverifikasi perbandingan gaya/kecepatan dari label ukuran [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Dua port kerja (cap end dan rod end); perbandingan luas penampang efektif $A_{cap} = \pi D^2/4$ terhadap $A_{ann} = \pi (D^2-d^2)/4$; simbol batang ganda yang menghasilkan gaya dan kecepatan simetris kedua arah [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter dalam bore $D$, diameter batang piston $d$, tekanan kerja $p$, rasio luas diferensial $\phi = A_{cap}/A_{ann}$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi numerik silinder diferensial ($D = 63\text{ mm}$, $d = 28\text{ mm}$, $p = 16\text{ MPa}$): $A_{cap} = \pi (0,063)^2/4 = 3,1172 \times 10^{-3}\text{ m}^2$, $A_{ann} = \pi (0,063^2 - 0,028^2)/4 = 2,5015 \times 10^{-3}\text{ m}^2$. Diperoleh gaya maju $F_{ext} = 49,88\text{ kN}$, gaya tarik $F_{ret} = 40,02\text{ kN}$, dan rasio luas $\phi = 1,25$ [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada debit masuk $Q = 18\text{ L/min}$ ke silinder $D = 50\text{ mm}$, $d = 22\text{ mm}$, kecepatan maju $v_{ext} = 0,153\text{ m/s}$ sedangkan kecepatan mundur lebih cepat yaitu $v_{ret} = 0,189\text{ m/s}$. Latihan: Hitung gaya maju, gaya tarik, dan rasio luas untuk silinder berlabel 80/45 mm pada tekanan 12 MPa [S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya perhitungan ideal dari label diagram tanpa efisiensi gesekan seal atau lonjakan tekanan intensifikasi [S7].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penting saat memahami bahaya tekanan intensifikasi akibat meter-out di Bab 11 dan rangkaian regeneratif di Bab 16 [S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan maju dan mundur silinder batang tunggal sama besar ketika disuplai debit pompa yang konstan [S7].</p>
  </details>
  <details>
  <summary><h3>C. Silinder Teleskopik Multitahap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan representasi grafis silinder bertingkat untuk langkah panjang pada ruang pasang pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol silinder teleskopik kerja tunggal maupun kerja ganda serta membedakan tahapan diameter keluar berurutan [S1].</p>
  <h4>Poin bahasan</h4><p>Simbol piston bersarang bertingkat dua hingga empat tingkat; urutan keluar dimulai dari tingkat berdiameter terbesar (gaya tertinggi, kecepatan terendah) lalu berturut-turut tingkat yang lebih kecil; saluran kerja ganda pada tipe double-acting [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis bertingkat bertumpuk di dalam kotak silinder menunjukkan stage 1, stage 2, hingga stage $n$ dengan diameter berturun $D_1 &gt; D_2 &gt; \dots &gt; D_n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca silinder teleskopik: (1) hitung jumlah segmen bertingkat di dalam simbol; (2) periksa jumlah port (1 = kerja tunggal kembali gravitasi, 2 = kerja ganda); (3) pahami bahwa tekanan kerja naik bertahap saat silinder berpindah ke tahap diameter lebih kecil untuk beban tetap [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bak truk jungkit memakai simbol silinder teleskopik tiga tingkat kerja tunggal karena berat bak membantu proses penurunan kembali. Latihan: Tentukan tahap mana yang mendorong terlebih dahulu dan mengapa tekanan manometer melonjak ketika pindah ke tahap terakhir pada beban angkat konstan [S7].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan tekuk silinder teleskopik atau desain seal antar-sleeve [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7A–7B dan terkait dengan aplikasi mobile serta pembatas tekanan pada Bab 10 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh tingkat teleskopik bergerak bersamaan atau tahap terkecil memanjang lebih dulu sebelum tahap terbesar [S7].</p>
  </details>
  <details>
  <summary><h3>D. Simbol Peredam Akhir Langkah (Cushioning) Tetap dan Variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan blok persegi kecil di sisi piston pada simbol silinder yang mencegah benturan keras pada ujung langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol silinder dengan bantalan peredam ujung tetap dari yang dapat disetel (adjustable cushioning) pada sisi cap maupun rod [S1].</p>
  <h4>Poin bahasan</h4><p>Kotak persegi panjang sempit pada kedua sisi atau satu sisi blok piston (fixed cushioning); tambahan panah miring 45° melintasi kotak tersebut (adjustable cushioning); fungsi memperlambat kecepatan akhir sebelum menyentuh tutup silinder [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi kecil di muka piston = elemen peredam. Panah miring menembus persegi kecil = sekrup penyetel peredam yang dapat diatur [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi simbol peredam: (1) periksa apakah hanya sisi maju, sisi mundur, atau kedua sisi piston memiliki kotak peredam; (2) periksa keberadaan panah miring untuk menentukan perlu tidaknya penyetelan saat komisioning; (3) pastikan tidak ada modifikasi kecepatan berlebih tanpa bantalan memadai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder penggeser cepat pneumatik dilengkapi peredam ujung variabel di kedua sisi agar beban tidak membentur tutup silinder. Latihan: Gambar ulang simbol silinder kerja ganda dengan peredam tetap di sisi cap dan peredam variabel di sisi rod [S1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi simbol; penyetelan jumlah putaran jarum cushioning dilakukan saat komisioning mesin [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2E (panah miring) dan berinteraksi dengan pengaturan kecepatan eksternal pada Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap kotak kecil di sisi piston sebagai magnet sensor posisi atau seal tambahan [S1].</p>
  </details>
  <details>
  <summary><h3>E. Silinder Tanpa Batang (Rodless) dan Indikator Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan varian aktuator gerak lurus kompak yang kerap muncul di diagram otomasi pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol silinder tanpa batang (rodless cylinder) dan modifikator magnet permanen untuk pembacaan sensor reed/Hall pada skema [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Simbol silinder pneumatik dengan kereta beban (carriage) di samping atau di atas tabung tanpa batang memanjang keluar; kotak berarsir diagonal atau tanda kutub magnet kecil di piston yang memberi sinyal ke simbol sensor eksternal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tabung berbatang tertutup di kedua ujung dengan panah penggerak eksternal (rodless), tanda persegi magnetik di piston (magnetic piston untuk proximity switch) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi varian khusus: (1) pastikan tidak ada garis batang menembus tutup ujung; (2) cari simbol kereta geser terhubung ke piston; (3) bila terdapat lambang sensor posisi di dekat tabung, konfirmasi keberadaan magnet pada piston; (4) catat bahwa kedua sisi tabung memiliki luas efektif simetris [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini pemotongan kertas menggunakan silinder rodless magnetik yang dilengkapi dua sensor magnetik di posisi ujung 0% dan 100%. Latihan: Identifikasi perbedaan ruang gerak dan simetri gaya antara silinder batang tunggal, batang ganda, dan rodless berdasarkan simbolnya [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan pita baja versus kopling magnetik internal atau panduan beban samping [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menghubungkan posisi sensor magnetik ke Bab 14 (instrumentasi dan sensor) [S1].</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan silinder tanpa batang seperti silinder diferensial dengan luas maju dan mundur yang berbeda [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Katup Kontrol Arah (DCV): Struktur Kotak, Jalur, dan Posisi Netral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi inti tata bahasa pembacaan rangkaian dengan menguraikan notasi angka N/M katup arah, arah jalur panah internal, berbagai posisi tengah katup 4/3, dan katup geser proporsional.</p>
  <details>
  <summary><h3>A. Sistem Notasi N/M: Jumlah Port dan Jumlah Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca sebutan katup 2/2, 3/2, 4/2, 4/3, 5/2, dan 5/3 langsung dari jumlah kotak dan garis port.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara tepat angka pertama (jumlah port aktif) dan angka kedua (jumlah posisi sakelar) dari setiap simbol katup kontrol arah [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Setiap kotak persegi melambangkan satu posisi kerja katup; angka pertama ($N$) dihitung dari jumlah garis port yang menempel pada SATU kotak saja (biasanya posisi normal/istirahat); angka kedua ($M$) dihitung dari jumlah total kotak yang berderet [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $N/M$ di mana $N$ = jumlah port kerja/suplai/buang per kotak posisi, dan $M$ = jumlah posisi diskret katup (umumnya 2 atau 3) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penamaan katup $N/M$: (1) hitung total kotak persegi yang berdempetan → nilai $M$; (2) pilih kotak posisi istirahat (tempat garis saluran eksternal digambar terhubung) lalu hitung seluruh ujung titik garis di tepi atas dan bawah kotak tersebut → nilai $N$; (3) gabungkan menjadi format $N/M$ [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup tiga kotak yang kotak tengahnya memiliki dua garis di bawah (P, T) dan dua garis di atas (A, B) adalah katup 4/3. Latihan: Tentukan notasi $N/M$ dari enam sketsa simbol katup acak termasuk satu katup 5/3 dan satu katup 3/2 [S1].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan notasi posisi dan port diskret; tidak mencakup konstruksi spool atau poppet internal [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3–4 (penandaan port) dan menjadi prasyarat Bab 9 (aktuasi katup) [S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Menghitung seluruh port dari ketiga kotak sekaligus sehingga katup 4/3 keliru disebut katup 12/3 [S1].</p>
  </details>
  <details>
  <summary><h3>B. Jalur Internal: Panah Aliran, Port Tertutup, dan Garis Silang</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti setiap garis lurus, panah diagonal, dan simbol huruf T di dalam kotak katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan jalur aliran yang terbuka, tersilang, atau tertutup pada tiap posisi kotak katup kontrol arah [S1].</p>
  <h4>Poin bahasan</h4><p>Panah vertikal/diagonal menunjukkan arah aliran fluida yang terhubung; tanda huruf T terbalik atau pendek menunjukkan port yang diblokir (closed port); kotak dengan panah paralel (P→A, B→T) vs panah silang (P→B, A→T) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Panah = lintasan fluida terbuka (terhubung); T kecil = lintasan tertutup/diblokir; X silang = pembalikan jalur antara suplai/buang menuju port kerja A/B [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur simulasi mental posisi katup: (1) kunci garis eksternal P, T, A, B agar tetap diam di atas kertas; (2) geser kotak target ke lokasi garis eksternal tersebut; (3) ikuti setiap panah di dalam kotak untuk menentukan ke mana aliran pergi; (4) periksa port mana yang berakhir di tanda T tertutup [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada katup 4/2 penggerak silinder, kotak kanan berisi panah paralel (mendorong silinder maju) sedangkan kotak kiri berisi panah silang (menarik silinder mundur). Latihan: Gambarkan hasil koneksi port P, T, A, B pada ketiga posisi sebuah katup 4/3 tanpa memindahkan posisi label port luarnya [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada logika koneksi dua dimensi; tidak mencakup perhitungan overlap/underlap tepi spool saat transisi posisi [S1].</p>
  <h4>Keterkaitan</h4><p>Mendasari seluruh pembacaan skema rangkaian pada Bab 16 dan Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggeser label port P, T, A, B bersama kotaknya atau mengira panah di dalam kotak berarti arah gerakan fisik spool katup [S1].</p>
  </details>
  <details>
  <summary><h3>C. Katup 4/3 Posisi Netral: Closed, Open, Tandem, dan Float</h3></summary>
  <p><strong>Catatan:</strong> Membedakan empat jenis konfigurasi tengah paling umum pada katup hidrolik tiga posisi berdasarkan perilakunya terhadap pompa dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak masing-masing tipe pusat katup 4/3 (closed center, open center, tandem center, float center) terhadap penahanan beban dan panas pompa [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Closed center (semua port diblokir — perlu pompa variabel atau relief); Open center (semua port terhubung ke T — pompa unloading namun beban jatuh); Tandem center (P→T terbuka, A dan B diblokir — pompa unloading dan beban tertahan); Float center (P diblokir, A dan B terhubung ke T — aktuator bebas bergerak manual) [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Tipe netral: Closed (P,T,A,B diblokir), Open (P,T,A,B terhubung), Tandem (P→T; A,B diblokir), Float (P diblokir; A,B→T) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memilih analisis pusat katup: (1) periksa apakah pompa tetap atau variabel (pompa tetap menyukai tandem/open agar tidak panas); (2) periksa apakah silinder harus terkunci di tengah langkah (wajib A dan B diblokir); (3) periksa apakah beban harus bisa digerakkan gaya luar saat netral (pilih float); (4) verifikasi dengan kotak tengah diagram [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup 4/3 pengangkat garpu forklift menggunakan pusat tandem sehingga saat tuas dilepas, beban tidak turun dan oli pompa langsung mengalir kembali ke tangki bertekanan rendah. Latihan: Evaluasi empat skenario mesin (klem hidrolik berpompa tetap, winch derek, silinder tekan horizontal yang harus bisa digeser tangan, sistem pompa kompensator) dan tentukan tipe pusat yang tepat [S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan perilaku fungsional empat konfigurasi pusat utama; varian khusus seperti P→A/B (regenerative center) dibahas pada Bab 16 [S1][S7].</p>
  <h4>Keterkaitan</h4><p>Sangat menentukan ketika menganalisis pembuangan panas unit HPU pada Bab 12 dan skema pabrik pada Bab 18 [S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang katup closed center pada pompa perpindahan tetap tanpa unloading sehingga seluruh aliran terbuang terus melalui relief valve dan memanaskan oli [S7].</p>
  </details>
  <details>
  <summary><h3>D. Katup Arah 5/2 dan 5/3 pada Sistem Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa katup lima port mendominasi pneumatik serta tiga varian posisi tengah katup 5/3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi jalur pembuangan terpisah (port 3 dan 5) pada katup 5/2 dan 5/3 serta membedakan pusat tertutup, pusat buang, dan pusat bertekanan [S1][S4][S5].</p>
  <h4>Poin bahasan</h4><p>Dua port buang terpisah (3 dan 5) memungkinkan pengaturan kecepatan silinder terpisah melalui muffler throttle; katup 5/3 closed center (menghentikan piston sementara), exhaust center (udara dibuang agar piston dapat digeser tangan), dan pressure center (kedua ruang bertekanan sehingga piston seimbang/tertahan kaku) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Katup 5/2 (port 1,2,3,4,5 dua posisi), katup 5/3 closed/exhaust/pressure center [S4][S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca katup 5/3: (1) pastikan port 1, 2, 3, 4, 5 terhubung dengan benar; (2) amati kotak tengah (semua tanda T = closed; 2→3 dan 4→5 terbuka = exhaust; 1→2 dan 1→4 terbuka = pressure); (3) cocokkan dengan kebutuhan keselamatan saat tombol darurat ditekan [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pintu pengaman pneumatik memakai katup 5/3 exhaust center sehingga saat sistem mati darurat, operator dapat menggeser pintu secara manual. Latihan: Tentukan pilihan pusat katup 5/3 yang paling aman untuk tiga kasus: penjepit benda kerja, pintu darurat, dan pemosisi silinder kerja ganda dengan beban ringan [S4][S5].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi waktu buang udara atau ukuran peredam silencer [S4].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3A–3B dan digunakan langsung pada Bab 17 (rangkaian pneumatik dasar) [S4][S5].</p>
  <h4>Kesalahan umum</h4><p>Mengira katup 5/3 closed center dapat mengunci posisi silinder pneumatik seakurat dan sekaku sistem hidrolik padahal udara bersifat kompresibel [S5].</p>
  </details>
  <details>
  <summary><h3>E. Posisi Transisi dan Representasi Simbol Antara (Interim)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca garis putus-putus tambahan di antara kotak katup untuk mengenali kondisi sesaat saat spool bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan simbol posisi transisi terbuka (negative overlap) versus tertutup (positive overlap) di antara kotak kerja utama pada diagram hidrolik presisi [S1].</p>
  <h4>Poin bahasan</h4><p>Kotak atau batas garis putus-putus di antara kotak utama; perbedaan transisi yang memblokir sejenak agar tekanan pompa tidak anjlok (positive overlap) terhadap transisi yang menghubungkan semua port sesaat untuk mengurangi kejutan hidrolik (negative overlap) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas garis putus-putus antarposisi = kondisi peralihan sesaat (switching transition). Kotak tegas = posisi menetap (steady position) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan transisi: (1) pisahkan kotak bergaris tegas (posisi tunak) dari bagian bergaris putus-putus di antaranya; (2) jangan memasukkan kondisi transisi saat menghitung nilai $M$ pada notasi $N/M$; (3) identifikasi apakah pompa tetap terlindung dari lonjakan tekanan selama perpindahan posisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada katup 4/3 dengan beban besar yang bergerak cepat, simbol transisi negatif membantu meredam water hammer saat arah dibalik. Latihan: Periksa dua skema katup 4/3 hidrolik dan tentukan apakah perpindahan dari kiri ke tengah berisiko mengunci atau melonggarkan tekanan sejenak [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya membaca tanda grafis kondisi transisi; perancangan kelonggaran spool internal berada di luar cakupan [S1].</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 8A–8C sebelum membahas mekanisme aktuasi pada Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menghitung posisi transisi bergaris putus-putus sebagai posisi tetap sehingga katup 4/3 keliru disebut 4/5 [S1].</p>
  </details>
  <details>
  <summary><h3>F. Katup Arah Proporsional dan Simbol Garis Ganda</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan ciri visual yang membedakan katup arah on/off sederhana dari katup proporsional maupun servo yang mengatur arah sekaligus debit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi katup kontrol arah proporsional dari garis paralel di atas dan bawah kotak serta panah miring pada kumparan solenoid [S1].</p>
  <h4>Poin bahasan</h4><p>Dua garis horizontal paralel di tepi atas dan bawah seluruh deret kotak (menandakan posisi antara yang tak terhingga/kontinu); solenoid proporsional dengan panah miring 45°; indikasi umpan balik posisi spool (LVDT) bila tersedia [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis batas ganda atas-bawah = pengaturan posisi kontinu (proporsional/servo). Solenoid dengan panah miring = kontrol arus listrik variabel [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi katup kontinu: (1) cek apakah terdapat dua garis batas sejajar di sepanjang kotak; (2) pastikan simbol kumparan solenoid memiliki panah miring melintang; (3) periksa apakah ada jalur drain eksternal Y dan suplai pilot X untuk tipe dua tahap; (4) bedakan dari katup on/off yang hanya memiliki satu garis tepi [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin uji beban dinamis, katup arah 4/3 proporsional berbatas garis ganda dapat mengubah kecepatan silinder sebanding dengan sinyal arus 4–20 mA. Latihan: Bedakan tiga simbol katup 4/3 (on/off standar, proporsional dengan solenoid variabel, servo dengan umpan balik posisi) [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan simbol grafis; pemrograman PID dan kurva histeresis dibahas pada rumpun sistem kendali [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan menyiapkan transisi ke mekanisme penggerak katup pada Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap katup berbatas garis ganda hanyalah kesalahan garis tebal di cetakan sehingga memperlakukannya sebagai katup sakelar on/off biasa [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Mekanisme Aktuasi Katup: Manual, Mekanis, Pilot Fluida, dan Elektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan seluruh simbol penggerak di sisi kiri dan kanan kotak katup arah, mekanisme penahan posisi (detent), pegas pengembali, serta gabungan elektro-pilot dua tahap.</p>
  <details>
  <summary><h3>A. Aktuasi Manual: Tombol, Tuas, Pedal, dan Penahan (Detent)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan lambang tangan/kaki yang dioperasikan langsung oleh manusia beserta penanda pengunci posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol aktuasi tombol tekan, tarik, tuas tangan, pedal kaki, serta mekanisme pengunci posisi detent di sisi kotak katup [S1].</p>
  <h4>Poin bahasan</h4><p>Bentuk blok tombol umum (pushbutton); lingkaran di ujung tuas (tuas tangan); bentuk alas kaki (pedal); lekukan V atau takik garis sejajar (detent/pengunci posisi) yang membedakan katup bistabil manual dari spring return [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol menempel di sisi luar kotak posisi: posisi yang terdekat dengan simbol penggerak adalah kotak yang aktif ketika penggerak ditekan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca aktuasi manual: (1) amati bentuk ujung tuas/tombol; (2) periksa keberadaan lekukan detent (bila ada, katup tetap di posisi baru setelah tangan dilepas); (3) periksa sisi berlawanan apakah terdapat pegas zigzag (kembali otomatis saat dilepas) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup darurat pneumatik memakai simbol tombol jamur merah (pushbutton) di satu sisi dan pegas di sisi lain, atau detent tarik-untuk-reset. Latihan: Gambarkan pasangan penggerak untuk katup 4/3 tuas tangan yang kembali otomatis ke tengah versus yang mengunci di ketiga posisinya [S1].</p>
  <h4>Batas Cakupan</h4><p>Hanya membaca simbol penggerak manual; ergonomi gaya dorong tuas dibahas di perancangan mesin [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 8 dan langsung berpasangan dengan simbol penggerak mekanis pada Bab 9B [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol lekukan detent di luar kotak katup adalah indikator katup pengaman atau saringan udara [S1].</p>
  </details>
  <details>
  <summary><h3>B. Aktuasi Mekanis: Plunger, Roller, dan Roller Satu Arah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol katup batas (limit valve) yang ditekan langsung oleh nok (cam) atau batang piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol plunger tetap, roller cam dua arah, serta roller idle-return satu arah (flipper) pada rangkaian otomasi mekanis [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Plunger lurus (tekanan aksial langsung); lingkaran kecil di ujung batang (roller dua arah); lingkaran berengsel dengan panah arah atau garis patah (roller satu arah / idle return yang hanya memicu saat silinder bergerak ke satu arah saja) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran kecil = rol pengikut nok. Simbol engsel patah = aksi satu arah (menghindari pemicuan ganda saat gerakan mundur) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan limit valve di skema: (1) identifikasi tag katup dan cari tanda garis posisi yang cocok di dekat batang silinder (misalnya 1.2 di langkah awal, 1.3 di langkah akhir); (2) periksa apakah roller bertipe dua arah atau satu arah; (3) pastikan orientasi panah arah pemicuan sesuai langkah silinder [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian pneumatik dengan potensi sinyal tumpang tindih, roller satu arah 1.3 hanya aktif saat silinder memanjang dan melipat bebas saat silinder memendek. Latihan: Analisis kapan katup roller satu arah tertekan pada siklus langkah maju-mundur dua silinder [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi profil nok mekanis atau gaya geser batang roller [S1].</p>
  <h4>Keterkaitan</h4><p>Esensial saat membaca skema rangkaian berurutan pneumatik tanpa PLC pada Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengganti simbol roller satu arah dengan roller dua arah tanpa menyadari risiko sinyal ganda yang mengunci katup memori [S1].</p>
  </details>
  <details>
  <summary><h3>C. Aktuasi Elektrik: Solenoid Tunggal, Ganda, dan Manual Override</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol kumparan listrik yang menempel pada kotak katup beserta tombol tekan uji manual darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol solenoid tunggal dan ganda, indikasi tombol uji darurat (manual override), serta hubungan koil ke daftar referensi listrik [S1][S6].</p>
  <h4>Poin bahasan</h4><p>Persegi panjang dengan garis miring tunggal di dalamnya (solenoid kumparan listrik); penambahan simbol tombol tekan kecil di dekat solenoid (manual override untuk komisioning); label kode kumparan (Y1, Y2, atau solenoid a/b) [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak bergaris miring tunggal = solenoid listrik. Label tag Y1/Y2 atau a/b = penghubung silang ke diagram listrik/PLC [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi solenoid: (1) pastikan jumlah solenoid (tunggal + pegas = monostabil; ganda + detent/pegas tengah = bistabil atau 3 posisi); (2) cocokkan huruf a/b terhadap port A/B hidrolik sesuai ISO 9461; (3) catat keberadaan manual override bila diperlukan pengujian tanpa daya listrik [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup 5/2 bistabil pneumatik memiliki solenoid Y1 (port 14) dan Y2 (port 12); bila tegangan terputus, katup tetap pada posisi terakhirnya. Latihan: Jelaskan perbedaan perilaku fail-safe antara katup solenoid tunggal berperegas dan katup solenoid ganda saat listrik pabrik padam [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada simbol solenoid di sisi fluida; perhitungan arus koil 24 VDC / 220 VAC berada di ranah teknik kelistrikan [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4C (ISO 9461) dan menghubungkan skema daya fluida dengan dokumen listrik pada Bab 18 [S6].</p>
  <h4>Kesalahan umum</h4><p>Mengira garis miring tunggal di dalam kotak solenoid menandakan katup proporsional atau arah aliran oli [S1].</p>
  </details>
  <details>
  <summary><h3>D. Aktuasi Pilot Fluida dan Penggerak Gabungan Solenoid-Pilot</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana katup besar yang membutuhkan gaya geser tinggi dikendalikan melalui katup pilot kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol penggerak pilot pneumatik/hidrolik (segitiga di kotak penggerak), tipe suplai internal vs eksternal, serta unit dua tahap solenoid-pilot [S1][S6].</p>
  <h4>Poin bahasan</h4><p>Segitiga kosong di luar kotak (pilot pneumatik) atau segitiga hitam (pilot hidrolik); kotak gabungan solenoid menempel dengan segitiga pilot (piloted solenoid valve); garis titik-garis sumber pilot internal dari P vs jalur X eksternal [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga di luar kotak katup = aktuasi tekanan pilot. Suplai internal (cabang dari P) versus suplai eksternal (port X terpisah) [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca katup dua tahap: (1) identifikasi katup utama (berukuran besar pada saluran daya); (2) baca simbol aktuasi gabungan solenoid + segitiga pilot di ujung kotak; (3) pastikan sumber tekanan pilot berasal dari saluran internal atau eksternal X; (4) periksa kebutuhan saluran drain Y bila digunakan pada hidrolik bertekanan balik tinggi [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Katup hidrolik NG16 atau NG25 memakai solenoid kecil untuk menggerakkan spool pilot yang kemudian menggeser spool utama dengan tekanan pilot minimal 6 bar. Latihan: Bedakan tiga simbol penggerak: solenoid langsung, pilot fluida murni, dan solenoid-pilot dengan drain eksternal [S1][S6].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan simbol dua tahap; pemilihan tekanan cracking minimum katup pilot didokumentasikan di katalog pabrikan [S1].</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 4B (port X/Y) dengan pembacaan blok manifold pabrik besar pada Bab 18 [S6].</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa ketersediaan suplai pilot internal minimum pada katup open center saat mesin baru dinyalakan [S1].</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi Pegas Pengembali dan Keamanan Fail-Safe</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bagaimana pegas pengembali dan penggerak sisi berlawanan menentukan posisi aman sistem ketika daya hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi posisi katup saat terjadi kehilangan listrik atau kehilangan tekanan pilot dari konfigurasi simbol penggerak [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Pegas tunggal pada katup dua posisi (kembali ke posisi normal); pegas ganda pada katup tiga posisi (kembali ke pusat netral); perbandingan ketiadaan pegas pada katup memori bistabil; urutan evaluasi darurat [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis zigzag pegas di satu sisi = monostabil (spring-return). Garis zigzag di kedua sisi kotak tengah = spring-centered [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keamanan berbasis skema: (1) hilangkan secara mental seluruh sinyal listrik dan tekanan pilot dari gambar; (2) biarkan hanya gaya pegas yang bekerja mendorong kotak katup; (3) telusuri jalur fluida baru yang terbentuk; (4) evaluasi apakah beban jatuh, terjepit, atau berhenti aman [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penjepit benda kerja hidrolik sebaiknya menggunakan katup solenoid ganda berpusat tertutup atau katup check pilot-operated agar benda tidak terlepas saat listrik padam mendadak. Latihan: Lakukan simulasi mati listrik pada tiga skema katup (3/2 NC pegas, 5/2 bistabil, 4/3 open center) lalu laporkan risiko keselamatan masing-masing [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada logika posisi katup saat gagal daya; analisis keandalan ISO 13849-1 (PL/SIL) berada di luar cakupan [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan langsung diterapkan pada audit keselamatan skema lapangan di Bab 19 [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang katup spring-centered open center pada beban vertikal tanpa memikirkan arah jatuhnya beban ketika tegangan listrik hilang [S7].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Katup Pengontrol Tekanan: Relief, Reducing, Sequence, dan Counterbalance</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan keempat katup tekanan utama yang memiliki bentuk kotak dasar serupa namun dibedakan oleh kondisi normal (terbuka/tertutup), sumber sinyal pilot, dan saluran drain.</p>
  <details>
  <summary><h3>A. Katup Pengaman Tekanan (Pressure Relief Valve)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembeda utama simbol relief valve dari katup tekanan lainnya: normal tertutup, pilot dari hulu, dan drain ke tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol relief valve aksi langsung dan pilot-operated beserta makna pegas yang dapat disetel dan saluran pembuangan T [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Satu kotak normal tertutup (panah terputus/offset terhadap jalur P→T); garis putus-putus pilot diambil dari sisi hulu (inlet P); pegas dengan panah miring (setting tekanan maksimum); aliran keluar langsung menuju simbol tangki T [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak tunggal offset (normally closed), pilot hulu (mendeteksi tekanan sistem), pegas variabel (tekanan set $p_{set}$), keluaran T (atmosfer tangki) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan identifikasi tiga ciri relief valve: (1) pastikan kotak dalam kondisi tertutup normal; (2) periksa garis pilot berasal dari sisi MASUK (hulu); (3) pastikan keluaran langsung kembali ke tangki (bukan menuju aktuator kedua). Jika dilengkapi port V eksternal, artinya dapat di-vent untuk unloading [S1][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relief valve utama disetel pada 180 bar untuk membatasi tekanan pompa bila silinder menabrak pembatas mekanis. Latihan: Gambarkan simbol relief valve aksi langsung dan relief valve pilot-operated lengkap dengan saluran venting V [S1][S6].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis dinamika lonjakan tekanan cracking atau pemilihan ukuran orifis dudukan poppet [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2B (garis pilot) dan Bab 4B (port V) serta hadir hampir di seluruh skema hidrolik Bab 16 [S6].</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara relief valve (pilot dari hulu, ke tangki) dengan reducing valve (pilot dari hilir, ke aktuator) [S1].</p>
  </details>
  <details>
  <summary><h3>B. Katup Penurun Tekanan (Pressure Reducing Valve)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan katup yang mempertahankan tekanan cabang lebih rendah dari tekanan saluran utama dengan kondisi normal terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol pressure reducing valve dua arah dan tiga arah serta menjelaskan alasan teknis keberadaan drain eksternal Y [S1][S6].</p>
  <h4>Poin bahasan</h4><p>Satu kotak normal terbuka (panah menghubungkan inlet ke outlet); garis putus-putus pilot diambil dari sisi HILIR (outlet tekanan rendah); wajib memakai saluran drain eksternal ke tangki agar tekanan balik tidak menggeser setting pegas; hitungan daya panas akibat reduksi tekanan [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak tunggal sejajar (normally open), pilot hilir (mendeteksi tekanan tereduksi $p_{out}$), drain eksternal Y (kembali ke tangki) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kerugian daya panas akibat throttling reduksi tekanan: $P_{loss} = (p_{in} - p_{out}) \cdot Q$. Untuk $p_{in} = 180\text{ bar}$, $p_{out} = 65\text{ bar}$, dan $Q = 24\text{ L/min} = 4 \times 10^{-4}\text{ m}^3/\text{s}$, diperoleh $P_{loss} = 115 \times 10^5 \times 4 \times 10^{-4} = 4,60\text{ kW}$ [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cabang klem benda kerja menggunakan pressure reducing valve pada 65 bar dari sistem utama 180 bar sehingga pada debit 24 L/min timbul disipasi panas sekitar 4,60 kW. Latihan: Identifikasi perbedaan tiga ciri antara simbol relief valve dan reducing valve pada sebuah lembar skema multi-cabang [S1][S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan simbol dan estimasi panas dasar; desain katup penurun tiga arah presisi tidak dirinci [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 10A dan menjadi kunci pembacaan cabang multi-tekanan pada Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4><p>Lupa menghubungkan port drain eksternal Y pada katup reducing sehingga oli bocor terjebak dan menaikkan tekanan cabang menyamai tekanan utama [S6].</p>
  </details>
  <details>
  <summary><h3>C. Katup Urutan (Sequence Valve) dan Check Bypass</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol katup yang membuka jalur menuju aktuator kedua setelah tekanan di cabang pertama mencapai nilai tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol sequence valve dan membedakannya dari relief valve melalui keluaran bertekanan serta saluran drain eksternal [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Kotak normal tertutup; garis pilot dari hulu (cabang 1); keluaran menuju aktuator cabang 2 (bukan ke tangki); drain eksternal Y wajib karena sisi keluaran masih bertekanan; sering diparalel dengan katup searah (check valve) agar aliran balik bebas [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Sequence valve (normally closed, pilot hulu, drain eksternal Y, keluaran port kerja kedua). Bypass check valve (memungkinkan aliran mundur tanpa melewati ambang tekanan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca rangkaian sekuen: (1) periksa tekanan ambang pegas pada simbol (misalnya 40 bar); (2) pastikan silinder 1 mencapai ujung langkah terlebih dahulu sehingga tekanan naik ke 40 bar; (3) setelah terbuka, aliran mengalir ke silinder 2; (4) saat arah dibalik, periksa jalur balik lewat check valve paralel [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada mesin klem-dan-bor, silinder klem harus menjepit penuh hingga tekanan 45 bar sebelum sequence valve membuka jalur ke silinder bor. Latihan: Bandingkan simbol relief valve dan sequence valve dari tiga atribut: sumber pilot, tujuan keluaran, dan jenis drain [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembandingan efisiensi sekuen tekanan versus sekuen sensor limit switch elektronik [S7].</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 10A menuju pembacaan rangkaian multi-aktuator hidrolik pada Bab 16 [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan drain internal pada sequence valve sehingga tekanan kerja di cabang kedua menambah beban balik pada pegas pengaturan [S6].</p>
  </details>
  <details>
  <summary><h3>D. Katup Penahan Beban (Counterbalance Valve)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol katup yang mencegah beban vertikal jatuh bebas dengan menciptakan tekanan balik terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol counterbalance valve berpenggerak pilot internal/eksternal dari sequence valve serta peran check valve internal untuk aliran balik [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Kotak normal tertutup dengan check valve paralel integral; kombinasi sinyal pilot internal (mencegah lonjakan beban) dan pilot eksternal dari jalur suplai berlawanan (membuka katup dengan ringan saat silinder sengaja diturunkan); aplikasi pada derek dan silinder press vertikal [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Counterbalance valve (pilot rasio seperti 3:1 atau 4:1 antara port berlawanan dan saluran utama beban, check valve aliran naik bebas) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memverifikasi arah pemasangan pada diagram: (1) pastikan aliran naik ke sisi pendukung beban melewati simbol check valve bebas; (2) pastikan saat beban turun, fluida harus melewati kotak katup yang ditahan pegas; (3) periksa asal garis pilot pembuka eksternal berasal dari sisi berlawanan silinder [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder lengan ekskavator memakai counterbalance valve yang disetel sekitar 1,3 kali tekanan tahan statis beban agar tidak merayap turun saat katup arah netral. Latihan: Telusuri arah aliran naik dan turun melalui simbol counterbalance valve pada skema pengangkat vertikal [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada logika simbol dan fungsi penahan beban; pemilihan rasio pilot optimal memerlukan perhitungan dinamika beban [S7].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6E (rem mekanis) dan Bab 10C (sequence valve) dalam konteks keselamatan beban vertikal [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang arah check valve counterbalance terbalik pada skema sehingga beban bebas meluncur turun tanpa tahanan [S7].</p>
  </details>
  <details>
  <summary><h3>E. Katup Unloading dan Regulator Tekanan Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan simbol katup pengosong tekanan pompa dengan regulator udara bertekanan (PRV) pada unit FRL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol unloading valve hidrolik (pilot eksternal X dari jalur tekanan tinggi) dan simbol regulator pneumatik dengan lubang pelepas (relieving) [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Unloading valve (normal tertutup, pilot dari cabang akumulator/tekanan tinggi untuk mengalihkan aliran pompa ke tangki); regulator pneumatik (mirip reducing valve namun dilengkapi tanda segitiga kecil pembuang tekanan lebih ke atmosfer tanpa drain tangki) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Relieving regulator (tanda segitiga kecil exhaust ke udara bebas saat tekanan hilir melebihi setelan), non-relieving regulator (tanpa simbol pembuang) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kedua katup: (1) pada hidrolik, pastikan apakah garis pilot X berasal dari cabang lain (unloading) atau dari hulu dirinya sendiri (relief); (2) pada pneumatik, cari tanda segitiga pembuang kecil di sisi kotak untuk membedakan tipe relieving dari non-relieving [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian pompa ganda memakai unloading valve untuk membuang aliran pompa besar ke tangki begitu tekanan sistem melewati 70 bar sementara pompa kecil tetap menekan beban. Latihan: Klasifikasikan kelima simbol katup tekanan Bab 10 ke dalam matriks perbandingan: posisi normal, sumber pilot, tujuan keluaran, dan jenis drain [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain rangkaian akumulator ganda atau dinamika tekanan kejut regulator gas [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan menghubungkan regulator udara langsung ke unit FRL pada Bab 13 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira unloading valve berfungsi sebagai relief valve pengaman sehingga salah meletakkan titik pengambilan garis pilotnya [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Katup Pengontrol Aliran dan Katup Searah (Check &amp; Logic Valves)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan simbol pembatas aliran (throttle/orifice), pengatur aliran terkompensasi tekanan, katup searah (check valve), pilot-operated check valve, serta elemen logika OR/AND.</p>
  <details>
  <summary><h3>A. Katup Searah (Check Valve) dan Pilot-Operated Check Valve</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol bola-dan-dudukan dasar serta varian dengan jalur pembuka pilot eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi arah aliran bebas dan blokir pada check valve biasa serta mekanisme buka paksa pada pilot-operated check valve (PO check) [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Bola duduk pada bentuk V (tanpa pegas atau dengan pegas penahan tekanan cracking); garis putus-putus pilot menuju sisi bawah bola untuk membuka paksa aliran balik (PO check); perbedaan dengan counterbalance untuk beban inersia rendah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran bola + dudukan V = check valve. Pegas kecil = tekanan buka awal (cracking pressure). Garis pilot putus-putus = sinyal pembuka dari jalur berlawanan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca simbol searah: (1) arah yang mendorong bola menjauh dari V adalah aliran bebas; (2) arah yang menekan bola ke V adalah terblokir; (3) pada PO check, bila tekanan hadir di garis pilot putus-putus, katup terbuka untuk aliran balik [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder penjepit hidrolik memakai PO check valve di sisi cap agar tidak melonggar oleh kebocoran spool katup arah 4/3 selama penekanan berlangsung. Latihan: Tentukan kondisi buka/tutup sepasang PO check valve (double PO check) ketika kedua port A dan B berada pada posisi netral katup arah [S1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada simbol logika aliran; perhitungan rasio luas pembuka pilot terhadap tekanan beban dibahas pada panduan desain rangkaian [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 10D dan kerap dipakai berdampingan pada skema penjepit di Bab 16 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggambar arah dudukan V terbalik sehingga fluida terblokir saat seharusnya mengalir bebas menuju beban [S1].</p>
  </details>
  <details>
  <summary><h3>B. Throttle, Orifice, dan Katup Cekik Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simbol hambatan aliran peka viskositas dari lubang tajam (orifice) dan bentuk variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol orifice tetap, throttle variabel, serta mengestimasi penurunan tekanan lokal menggunakan koefisien kehilangan aliran [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Dua busur lengkung saling membelakangi (throttle tetap panjang/peka viskositas); garis zig-zag/menyempit tajam (orifice kurang peka viskositas); panah miring 45° (dapat disetel); hubungan rugi tekanan terhadap kuadrat kecepatan aliran [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien rugi lokal $K$, massa jenis fluida $\rho$ ($\text{kg/m}^3$), kecepatan rata-rata $v$ (m/s), penurunan tekanan $\Delta p = K \cdot (\rho v^2 / 2)$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi penurunan tekanan lokal pada hambatan aliran: untuk $K = 4,5$, oli $\rho = 870\text{ kg/m}^3$, dan $v = 3,2\text{ m/s}$, diperoleh $\Delta p = 4,5 \times (870 \times 3,2^2 / 2) = 20044,8\text{ Pa} \approx 0,20\text{ bar}$ [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah katup cekik manual menghasilkan rugi tekanan sekitar 0,20 bar ketika dilewati oli pada kecepatan 3,2 m/s. Latihan: Hitung penurunan tekanan baru apabila kecepatan aliran meningkat dua kali lipat dan jelaskan pengaruhnya terhadap panas oli [S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya estimasi satu titik dengan koefisien $K$ konstan; tidak menggantikan uji kurva aliran $Q$–$\Delta p$ katalog pabrikan [S7].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2E (panah miring) dan berpasangan dengan check valve pada Bab 11C [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap katup throttle biasa dapat mempertahankan kecepatan silinder tetap konstan meskipun beban eksternal berubah drastis [S7].</p>
  </details>
  <details>
  <summary><h3>C. One-Way Flow Control: Konfigurasi Meter-In versus Meter-Out</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kombinasi paralel throttle variabel dengan check valve serta posisi pemasangannya di sisi masuk atau keluar aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah satu-arah pengatur aliran pada diagram bekerja sebagai meter-in, meter-out, atau bleed-off berdasarkan arah check valve [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Throttle paralel dengan check valve di dalam satu kotak garis titik-garis; arah cekik saat masuk ke aktuator (meter-in — cocok untuk beban penahan) vs cekik saat keluar dari aktuator (meter-out — wajib untuk beban yang menarik/overrunning) [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol gabungan dalam kotak: aliran bebas melewati bola check, aliran terkontrol melewati busur throttle variabel [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi arah pemasangan: (1) periksa arah mana bola check terbuka bebas; (2) perhatikan langkah yang sedang dikontrol (maju/mundur); (3) bila fluida dicekik saat memasuki silinder, beri label meter-in; bila dicekik saat meninggalkan silinder menuju tangki, beri label meter-out [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotongan logam menggunakan silinder pneumatik atau hidrolik, arah meter-out dipilih agar mata bor tidak melonjak maju ketika menembus sisi belakang pelat. Latihan: Telusuri arah aliran maju dan mundur pada dua skema kontrol aliran satu arah di sisi rod end silinder [S7].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi lonjakan tekanan intensifikasi ekstrem di sisi rod akibat penyekikan meter-out ekstrem [S7].</p>
  <h4>Keterkaitan</h4><p>Berpasangan erat dengan rasio diferensial silinder pada Bab 7B dan rangkaian pneumatik Bab 17 [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang pengatur aliran meter-in pada silinder beban tarik (overrunning) sehingga piston melonjak lepas kendali [S7].</p>
  </details>
  <details>
  <summary><h3>D. Katup Pengatur Aliran Terkompensasi Tekanan (Pressure-Compensated)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol katup pengatur aliran presisi yang menjaga debit stabil walaupun tekanan beban berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda panah tambahan pengompensasi tekanan di dalam kotak flow control serta membedakannya dari throttle biasa [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Simbol kotak throttle variabel ditambah panah kompensator vertikal/internal (tanda kurva/kotak penyeimbang beda tekanan) dan simbol suhu bila terkompensasi temperatur; perbedaan tipe dua jalur (two-way) dan tiga jalur (three-way priority) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Throttle variabel + simbol panah kompensator tekanan internal di dalam satu enklosur = flow control terkompensasi tekanan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca katup kompensasi: (1) bedakan dari throttle sederhana dengan mencari garis panah kompensasi di dalam bingkai simbol; (2) pastikan apakah terdapat port ketiga menuju tangki (three-way) atau hanya dua port seri (two-way); (3) catat arah aliran prioritas bila tiga jalur [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin asah silinder memakai flow control dua jalur terkompensasi tekanan sehingga laju pemakanan meja tetap seragam sepanjang perubahan kekerasan material benda kerja. Latihan: Bandingkan stabilitas kecepatan saat beban naik 50 bar antara throttle biasa dan flow control terkompensasi tekanan pada skema [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan simbol dan perilaku fungsional; tidak membahas struktur pegas hydrostat internal [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11B–11C sebelum membahas elemen logika fluida pada Bab 11E [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda lingkaran atau kotak kecil tambahan di samping throttle sebagai saringan partikel halus [S1].</p>
  </details>
  <details>
  <summary><h3>E. Elemen Logika Pneumatik: Shuttle Valve (OR) dan Dual-Pressure Valve (AND)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol katup logika dasar yang menggabungkan dua sinyal pengendali tanpa memerlukan PLC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol shuttle valve (gerbang OR) dan two-pressure valve (gerbang AND) serta menelusuri jalur keluaran logika pada skema [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Shuttle valve (OR): dua masukan berhadapan dengan bola bebas yang menutup sisi bertekanan lebih rendah; Two-pressure valve (AND): dua masukan berhadapan dengan spool bentuk H yang hanya membuka port keluaran bila kedua sisi menerima tekanan bersamaan; port keluaran di tengah [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang OR (bola di dalam dudukan V ganda — keluaran 2 aktif bila 1 atau 1' aktif); gerbang AND (spool ganda simetris — keluaran 2 aktif hanya bila 1 DAN 1' aktif) [S1][S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian tabel kebenaran dari simbol: (1) beri nomor masukan 1 dan 1' serta keluaran 2; (2) uji empat kombinasi (0-0, 1-0, 0-1, 1-1); (3) geser bola (OR) atau blok spool H (AND) secara mental; (4) pastikan apakah sinyal keluar hanya terjadi pada kombinasi yang diinginkan [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tombol start ganda tangan (two-hand safety) pada mesin cetak kecil memakai two-pressure valve (AND) sehingga silinder baru turun jika kedua tombol ditekan bersamaan. Latihan: Rancang tabel kebenaran serta identifikasi simbol mana yang mencegah udara bocor mundur ke saluran yang tidak aktif [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada logika OR/AND dasar; desain sirkuit keselamatan two-hand bersertifikat standar ISO 13851 memerlukan komponen tersertifikasi khusus [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan langsung diterapkan pada rangkaian pneumatik Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggambar atau memasang dua buah tee (T) biasa sebagai pengganti shuttle valve sehingga udara langsung keluar lewat exhaust tombol yang tidak ditekan [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Simbol Akumulator Hidrolik, Penukar Panas, dan Pengkondisi Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas simbol bejana penyimpan energi bertekanan (akumulator), penukar panas berpendingin udara maupun air, serta pemanas oli pada unit HPU.</p>
  <details>
  <summary><h3>A. Simbol Akumulator Berpegas, Berpemberat, dan Bergas (Bladder/Piston)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembeda visual di dalam kapsul oval akumulator untuk mengenali jenis elemen penyimpan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol akumulator tipe pegas, pemberat, dan gas nitrogen (bladder, piston, diaphragm) serta aturan penggambaran gas di bagian atas [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Bentuk kapsul lonjong vertikal dengan satu port oli di bagian bawah; pegas di atas (spring-loaded); balok pemberat di atas (weight-loaded); segitiga kosong menghadap ke atas/bawah di ruang atas (gas-charged) disertai garis pemisah diafragma/piston bila dibedakan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kapsul lonjong vertikal + segitiga kosong (ruang gas nitrogen bertekanan) + port oli di dasar. Tekanan pra-isi gas $P_0$ (bar) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ukuran akumulator gas isotermal dari data skema: $V_0 = \Delta V / ((P_0/P_1) - (P_0/P_2))$. Untuk $P_1 = 120\text{ bar}$, $P_2 = 210\text{ bar}$, pra-isi $P_0 = 0,9 P_1 = 108\text{ bar}$, dan volume kerja $\Delta V = 2,0\text{ L}$, diperoleh $V_0 = 2,0 / (0,900 - 0,5143) \approx 5,19\text{ L}$ [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Akumulator nitrogen 5–6 L (nilai hitung isotermal 5,19 L) dipasang di blok manifold untuk mengompensasi kebocoran dan meredam denyutan. Latihan: Bedakan tiga simbol akumulator (gas, pegas, pemberat) serta hitung volume gas nominal yang diperlukan untuk $\Delta V = 1,5\text{ L}$ pada rentang 100–180 bar [S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya membaca simbol dan verifikasi volume awal isotermal; perhitungan politropik cepat dan keselamatan bejana tekan dibahas di Buku 04 [S7].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5E (HPU) dengan analisis blok keselamatan akumulator pada Bab 12B [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan simbol segitiga kosong sebagai penanda gas nitrogen dan menghubungkan akumulator ke udara tekan bengkel biasa [S1][S7].</p>
  </details>
  <details>
  <summary><h3>B. Blok Keselamatan Akumulator: Isolasi dan Pengurasan Darurat</h3></summary>
  <p><strong>Catatan:</strong> Menekankan simbol wajib yang harus mengelilingi akumulator agar energi tersimpan dapat dilepas dengan aman saat perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol accumulator safety block yang mengintegrasikan katup isolasi manual, relief valve, dan katup penguras (dump valve) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Enklosur garis titik-garis yang menggabungkan check valve/ball valve isolasi, katup pelepas tekanan darurat manual ke tangki, solenoid dump valve (membuka saat listrik padam), serta titik uji tekanan M [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Safety block = satu unit manifold pengaman berisi ball valve (isolasi sistem), relief valve (batas tekanan), dan drain valve (pelepasan ke tangki T) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit keselamatan akumulator di skema: (1) pastikan tidak ada akumulator yang terhubung langsung ke pompa tanpa safety block; (2) periksa jalur pembuangan energi ke tangki saat listrik mati atau tuas manual dibuka; (3) verifikasi tekanan pra-isi nitrogen tertulis di dekat simbol [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum membuka selang utama pada mesin cetak, solenoid dump valve pada safety block membuang seluruh oli bertekanan di akumulator ke tangki hingga gauge M membaca 0 bar. Latihan: Tandai empat elemen pengaman di dalam garis enklosur blok akumulator pada sebuah skema HPU industri [S2].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi elemen simbol safety block; prosedur lockout-tagout fisik mengikuti standar keselamatan pabrik [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 12A dan menjadi titik periksa wajib pada audit keselamatan Bab 19 [S2].</p>
  <h4>Kesalahan umum</h4><p>Melupakan keberadaan akumulator saat membaca skema sehingga mengira tekanan sistem otomatis nol begitu motor pompa dimatikan [S7].</p>
  </details>
  <details>
  <summary><h3>C. Simbol Penukar Panas (Heat Exchanger): Berpendingin Air dan Udara</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol belah ketupat yang dilengkapi panah arah perpindahan kalor keluar dari sistem fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol cooler oli-udara, cooler oli-air, serta heater oli berdasarkan arah dan jenis panah kalor [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Bentuk belah ketupat dasar pengkondisian; dua segitiga kecil saling berhadapan menghadap ke LUAR (pendingin/cooler membuang panas) vs menghadap ke DALAM (pemanas/heater memasukkan panas); jalur kedua bertekanan rendah atau simbol kipas angin untuk pembeda media pendingin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Belah ketupat + panah panas keluar = cooler (penukar panas pendingin). Belah ketupat + panah panas masuk = heater (pemanas fluida) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi penukar panas: (1) periksa posisi belah ketupat pada jalur balik bertekanan rendah; (2) amati arah dua panah kecil (keluar = dingin, masuk = panas); (3) periksa adanya simbol baling-baling kipas (pendingin udara) atau jalur pipa fluida sekunder (pendingin air) [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cooler oli-udara terpasang di jalur balik tangki dilengkapi katup bypass check valve 2 bar agar lonjakan aliran balik dingin tidak memecahkan inti radiator. Latihan: Bedakan tiga simbol belah ketupat (cooler air, cooler udara dengan kipas, heater listrik) pada potongan skema HPU [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi luas permukaan perpindahan panas LMTD atau laju aliran air pendingin (dibahas di Buku 04) [S1].</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan filter jalur balik pada Bab 13 dan unit HPU Bab 5E [S1].</p>
  <h4>Kesalahan umum</h4><p>Membaca panah panas masuk sebagai pendingin sehingga keliru menilai arah aliran energi termal [S1].</p>
  </details>
  <details>
  <summary><h3>D. Bypass Perlindungan Lonjakan Tekanan pada Cooler dan Filter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa check valve paralel selalu menyertai penukar panas maupun filter di jalur balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca fungsi check valve bypass di sekitar cooler atau filter untuk melindungi komponen bertekanan rendah dari lonjakan tekanan oli dingin [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Jalur paralel di samping belah ketupat cooler/filter dengan bola check berpegas (misalnya 2,0–3,5 bar); saat viskositas tinggi ketika start dingin atau saat kisi tersumbat, oli mengalir lewat bypass guna mencegah kerusakan inti [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Check valve paralel berlabel tekanan pegas $\Delta p_{bypass}$ (bar) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan perlindungan bypass: (1) periksa jalur paralel yang mengelilingi komponen; (2) baca label tekanan cracking check valve bypass; (3) pastikan arah aliran normal mengalir masuk melalui cooler/filter dan hanya melewati bypass saat beda tekanan melampaui ambang [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat mesin dinyalakan di pagi hari dengan oli dingin kental, bypass check 2,5 bar terbuka sementara agar inti radiator aluminium tidak bocor. Latihan: Analisis dampak jika check valve bypass di sekitar cooler digambar terbalik atau dihilangkan [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan fungsi bypass; pemilihan viskositas oli dingin dibahas di Buku 07 [S7].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11A (check valve) dengan Bab 13 (filter dan indikator clogging) [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira bypass check valve menyebabkan seluruh oli panas tidak pernah melewati radiator [S7].</p>
  </details>
  <details>
  <summary><h3>E. Pemanas, Pengering Udara, dan Penukar Panas Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol pemanas oli untuk iklim dingin serta unit pengering udara (air dryer) pada sistem pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol pemanas oli tangki, pemanas udara, serta air dryer/aftercooler di jalur keluaran kompresor [S1].</p>
  <h4>Poin bahasan</h4><p>Belah ketupat pemanas dengan panah panas masuk; simbol unit air dryer (kotak pemisah uap air dengan saluran kondensat otomatis di bawah); lokasi ideal setelah kompresor dan tangki receiver sebelum distribusi pabrik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Belah ketupat pengering (simbol tetes air / saluran kondensat di sudut bawah), segitiga pembuangan kondensat otomatis [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan unit pengkondisi suplai udara: (1) mulai dari kompresor; (2) temukan aftercooler; (3) identifikasi tangki receiver; (4) ikuti arah menuju air dryer dan pastikan adanya jalur kondensat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jaringan udara instrumen pabrik makanan mewajibkan simbol refrigerated air dryer setelah tangki penampung utama agar katup pneumatik bebas karat air. Latihan: Susun urutan logis lima simbol utama ruang kompresor dari saluran hisap atmosfer hingga pipa distribusi utama [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi titik embun (dew point) atau konsumsi listrik pengering refrigeran [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi transisi mulus ke filter dan unit FRL pada Bab 13 [S1].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan simbol pembuangan kondensat otomatis sehingga tidak menyadari keberadaan saluran drain di lantai ruang kompresor [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Simbol Filter, Separator, Pelumas, dan Unit FRL Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas seluruh keluarga simbol penyaringan partikel dan pengkondisian udara termasuk penempatan filter hidrolik, indikator penyumbatan (clogging), serta simbol lengkap dan ringkas unit FRL.</p>
  <details>
  <summary><h3>A. Filter Hidrolik: Hisap, Tekanan, Balik, dan Offline</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesamaan bentuk belah ketupat bergaris putus-putus vertikal serta perbedaannya berdasarkan lokasi pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis filter hidrolik (suction strainer, pressure filter, return filter, dan offline kidney-loop) dari posisi dan simbol tambahannya [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Belah ketupat dengan garis putus-putus vertikal di tengah (elemen penyaring); perbedaan fungsi hisap (mesh kasar tanpa bypass untuk pompa), tekanan (tahan tekanan penuh untuk proteksi katup servo), balik (tahan tekanan rendah sebelum tangki), dan sirkulasi offline mandiri [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Belah ketupat miring + garis titik-titik vertikal = filter/strainer. Kode mikron atau rasio beta ($\beta_x$) kadang dicantumkan di samping simbol [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi posisi filter: (1) periksa lokasi relatif terhadap pompa dan tangki; (2) identifikasi apakah ada check valve bypass paralel (filter tekanan servo sering tanpa bypass agar partikel tidak lolos); (3) periksa adanya simbol pembuang/indikator kotor [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skema sistem servo memakai filter tekanan 5 µm tanpa bypass tepat di hulu katup proporsional, ditambah filter balik 10 µm dengan bypass di atas tangki. Latihan: Tentukan jenis dan fungsi empat simbol filter pada satu diagram HPU lengkap beserta arah aliran normalnya [S1][S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan simbol dan lokasi filter; standar kebersihan oli ISO 4406 rinci dibahas di Buku 07 [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5E (strainer) dan Bab 12D (bypass) serta berpasangan dengan indikator clogging pada Bab 13B [S1].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan filter berpori sangat halus di jalur hisap pompa sehingga berisiko menyebabkan kavitasi [S7].</p>
  </details>
  <details>
  <summary><h3>B. Indikator Penyumbatan (Clogging Indicator) dan Breather Tangki</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan lambang visual alarm perawatan filter dan saringan pernapasan udara di atas tangki hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca simbol indikator penyumbatan visual, elektrik, dan diferensial tekanan pada filter serta simbol air breather pada reservoir [S1][S6].</p>
  <h4>Poin bahasan</h4><p>Garis indikator tekanan diferensial melintasi filter (alarm visual merah/hijau atau sakelar listrik menuju PLC); ambang peringatan sebelum bypass terbuka; simbol belah ketupat kecil di atas tangki (breather pengisi udara) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga ambang beda tekanan filter contoh: kondisi bersih $\Delta p_{clean} = 0,4\text{ bar}$, alarm visual/elektrik $\Delta p_{alarm} = 2,5\text{ bar}$, katup bypass terbuka $\Delta p_{bypass} = 3,5\text{ bar}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit indikator filter: (1) periksa keberadaan lambang sakelar atau pengukur di samping belah ketupat filter; (2) pastikan alarm disetel lebih rendah (2,5 bar) daripada bukaan bypass (3,5 bar) agar teknisi sempat mengganti elemen sebelum oli mengalir kotor; (3) periksa keberadaan breather di atas simbol tangki [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada panel HMI muncul peringatan filter kotor ketika sakelar clogging mendeteksi beda tekanan 2,5 bar meskipun katup bypass baru akan terbuka di 3,5 bar. Latihan: Tentukan urutan kejadian ketika filter balik semakin tersumbat mulai dari 0,4 bar hingga 4,0 bar berdasarkan simbol yang tersedia [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain kimiawi elemen glass-fiber atau pengujian multi-pass ISO 16889 [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13A dengan instrumentasi dan sensor pada Bab 14 [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan simbol breather tangki sebagai komponen yang tak perlu digambar atau diganti [S1].</p>
  </details>
  <details>
  <summary><h3>C. Filter Pneumatik, Pemisah Air (Water Separator), dan Drain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan elemen bawah tambahan di belah ketupat filter udara yang menunjukkan penampung kondensat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol filter udara standar, pemisah air manual drain, serta pemisah air otomatis drain pada skema pneumatik [S1].</p>
  <h4>Poin bahasan</h4><p>Belah ketupat dengan garis putus-putus vertikal (elemen filter), garis melengkung/mangkuk pemisah air di bawahnya; segitiga atau garis pembuang manual versus otomatis; posisi wajib paling hulu dalam rangkaian FRL [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Mangkuk bawah datar + garis putus-putus = filter pemisah air. Lambang katup manual atau pegas otomatis di dasar mangkuk = metode drain [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi unit pemisah: (1) pastikan garis putus-putus penyaring berada di tengah; (2) periksa bagian bawah apakah menunjukkan mangkuk pengumpul tetesan air; (3) identifikasi apakah pembuangan kondensat berupa kran manual atau katup otomatis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Area pabrik yang lembap menggunakan simbol filter dengan drain otomatis agar penampung kondensat tidak penuh selama shift panjang. Latihan: Identifikasi tiga variasi simbol pemisah kondensat pneumatik (hanya saringan, drain manual, drain otomatis) [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ukuran partikel koalesen khusus udara medis/makanan [S1].</p>
  <h4>Keterkaitan</h4><p>Membentuk elemen pertama dari trio unit FRL pada Bab 13D–13E [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggambar atau memasang pelumas di hulu filter sehingga kabut oli justru ikut tersaring sebelum mencapai silinder [S1].</p>
  </details>
  <details>
  <summary><h3>D. Pelumas Udara (Lubricator) dan Regulator Unit FRL</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol penambah kabut oli pada udara terkompresi dan urutan pemasangan yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol lubricator serta menggabungkan fungsi Filter, Regulator, dan Lubricator sesuai urutan aliran kiri ke kanan [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Lubricator: belah ketupat dengan satu garis vertikal pendek menggantung di atas (simbol tetesan minyak/kabut oli); urutan wajib Filter → Regulator → Lubricator (F-R-L); catatan sistem bebas oli (oil-free) modern yang meniadakan lubricator [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Belah ketupat + garis vertikal pendek atas = lubricator. Regulator = kotak reducing dengan segitiga pembuang kecil + pressure gauge [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan verifikasi FRL: (1) ikuti arah panah suplai udara masuk; (2) pastikan Filter berada di depan untuk menyaring kotoran/air; (3) diikuti Regulator (lengkap dengan manometer); (4) diakhiri Lubricator hanya bila komponen hilir (seperti motor vane atau silinder khusus) membutuhkan pelumasan [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini pengemasan pangan memakai unit FR (tanpa lubricator) karena silinder modern sudah berpelumas permanen (pre-lubricated) dan kabut oli dilarang. Latihan: Audit satu skema pneumatik yang menempatkan lubricator sebelum filter lalu perbaiki urutan dan jelaskan risikonya [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada simbol grafis FRL; pemilihan viskositas oli pelumas udara mengikuti katalog komponen [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 10E (regulator) dan Bab 13C (filter) menuju simbol ringkas pada Bab 13E [S1].</p>
  <h4>Kesalahan umum</h4><p>Menyalakan lubricator pada sistem berpelumas permanen yang kemudian mencuci habis gemuk pabrik di dalam silinder [S1].</p>
  </details>
  <details>
  <summary><h3>E. Simbol Lengkap versus Simbol Sederhana (Ringkas) Unit FRL</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan metode penyederhanaan ISO 1219-1 agar diagram pabrik besar tetap rapi tanpa menggambar ulang puluhan detail internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan simbol ringkas (simplified symbol) unit FRL menjadi rangkaian komponen lengkapnya saat melakukan perawatan lapangan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Simbol lengkap di dalam garis enklosur titik-garis (cocok untuk gambar katalog dan perakitan unit) versus simbol ringkas kotak horizontal gabungan (belah ketupat filter, garis regulator, dan tanda lubricator) yang menghemat ruang skema mesin [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Enklosur FRL detail (3 simbol penuh + gauge + drain) setara fungsional dengan satu blok ringkas ISO 1219-1 yang mencantumkan panah pengatur dan garis pendek pelumas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca blok ringkas: (1) periksa kompartemen kiri-tengah-kanan di dalam simbol blok FRL; (2) tandai ada/tidaknya garis putus-putus vertikal (F), panah pengatur + gauge (R), dan garis pendek atas (L); (3) cocokkan dengan daftar komponen (BOM) bila membutuhkan detail tipe drain atau tekanan gauge [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema mesin otomatis 20 lembar, seluruh 15 stasiun udara digambar menggunakan simbol ringkas F-R agar rapi, sedangkan lembar pertama memuat satu contoh simbol lengkap sebagai legenda. Latihan: Konversikan satu simbol ringkas FR dengan shut-off valve ke simbol lengkap dalam kotak enklosur [S1][S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi penurunan tekanan internal unit FRL pada debit puncak [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengaitkan ke pembacaan skema multilembar pada Bab 18 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap simbol ringkas FR tidak memiliki pengukur tekanan atau mangkuk drain sehingga lupa memeriksa keduanya saat gangguan [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Simbol Instrumentasi, Sensor, dan Titik Uji Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas seluruh simbol alat ukur tekanan, aliran, suhu, level oli, sakelar batas listrik/tekanan, dan kopling cepat titik uji (test point) pada rangkaian daya fluida.</p>
  <details>
  <summary><h3>A. Pengukur Tekanan (Pressure Gauge) dan Sakelar Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simbol alat pembaca analog lokal dari sakelar yang mengirimkan sinyal kontak listrik ke kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol pressure gauge, differential pressure gauge, serta pressure switch (dengan penandaan kontak NO/NC dan nilai set) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Lingkaran dengan panah diagonal ke atas (manometer/pressure gauge); lingkaran dihubungkan ke kotak persegi kecil berisi kontak listrik (pressure switch); simbol pengukur tekanan diferensial dengan dua port masuk di sisi berlawanan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran + panah diagonal = indikator tekanan analog. Tambahan tanda sakelar/kotak listrik = pressure switch dengan set point $p_{set}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan alat ukur tekanan: (1) tentukan apakah simbol murni indikator visual atau terhubung ke sinyal listrik; (2) catat satuan dan skala kerja (bar/MPa); (3) pastikan keberadaan keran isolasi (gauge isolator) bila dipasang di jalur berdenyut tinggi agar jarum tidak cepat rusak [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum motor press boleh turun, pressure switch pada cabang klem harus mendeteksi tekanan minimal 120 bar untuk menutup kontak listrik ke PLC. Latihan: Bedakan tiga simbol (gauge standar, gauge diferensial, dan pressure switch elektrik) beserta jumlah port fluida masing-masing [S1].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi metrologi manometer atau pengkabelan terminal PLC [S1].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4B (port M) dan menjadi titik ukur utama saat pelacakan gangguan di Bab 19 [S1][S6].</p>
  <h4>Kesalahan umum</h4><p>Membaca lingkaran sakelar tekanan tanpa memeriksa apakah kontak listriknya berstatus normally open atau normally closed [S1].</p>
  </details>
  <details>
  <summary><h3>B. Sensor Aliran, Suhu, dan Level Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan simbol pemantauan laju aliran, temperatur oli tangki, serta batas level cairan untuk proteksi unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol flow meter, flow switch, termometer/temperature switch, serta level switch pada diagram HPU dan distribusi pabrik [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Lingkaran aliran dengan garis setengah lingkaran/lengkungan (flow meter); simbol termometer batang/bola merah (indikator suhu); pelampung pada batas garis tangki (level switch batas atas/bawah); pemanfaatan sensor ini sebagai interlock keselamatan pompa [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Alat ukur dalam lingkaran berlabel huruf standar (F = flow, T = temperature, L = level, P = pressure) atau ikon grafis ISO 1219-1 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi pemantauan HPU: (1) periksa apakah tangki memiliki level switch batas bawah untuk mematikan pompa sebelum menghisap udara; (2) periksa sensor suhu untuk menyalakan kipas cooler otomatis (misalnya di atas 50°C); (3) catat posisi flow meter saat komisioning kecepatan silinder [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tank HPU memiliki level switch ganda — batas peringatan 20% bawah untuk alarm dan batas trip 10% bawah untuk mematikan motor pompa. Latihan: Identifikasi empat jenis simbol pemantau pada enklosur power pack serta tuliskan tindakan pengaman yang dipicunya [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada simbol pemantauan di sisi fluida; spesifikasi sensor RTD/termokopel atau Coriolis berada di luar cakupan [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12C (cooler) dan Bab 5E (HPU) dalam pengawasan kondisi operasi [S1].</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa simbol interlock suhu/level pada diagram ketika motor pompa tiba-tiba gagal start [S1].</p>
  </details>
  <details>
  <summary><h3>C. Kopling Cepat Titik Uji (Test Point) dan Port Pengambilan Sampel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol sambungan kecil bertutup yang memungkinkan teknisi memasang manometer portabel tanpa mengosongkan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol quick-disconnect test point (M) dan katup pengambilan sampel oli di skema untuk keperluan diagnostik cepat [S1][S6].</p>
  <h4>Poin bahasan</h4><p>Simbol sambungan cepat kecil tertutup pegas pada jalur utama yang hanya terbuka saat konektor uji ditekan; label huruf M1, M2, M3 sesuai ISO 9461; perbedaan dengan colokan buta biasa (plug) yang tidak boleh dibuka saat bertekanan [S1][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol test point (panah kecil/segitiga bertemu dengan penutup ulir) dan kode M (measurement/monitoring port) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah merencanakan titik ukur dari skema: (1) temukan seluruh penanda M pada blok manifold; (2) pilih titik M1 di keluaran pompa untuk memeriksa tekanan relief; (3) pilih titik M2/M3 di cabang aktuator untuk memisahkan gangguan katup arah dari gangguan silinder [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan memasang selang mikro manometer ke titik uji M1, teknisi dapat memverifikasi tekanan pompa tanpa perlu memutus fitting utama. Latihan: Tandai tiga lokasi paling efektif untuk memasang titik uji M pada sebuah skema hidrolik dua cabang dengan satu reducing valve [S6].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur teknis pengambilan sampel kebersihan botol oli menurut ISO 4021 [S6].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4B dan digunakan langsung saat verifikasi diagnostik pada Bab 19 [S6].</p>
  <h4>Kesalahan umum</h4><p>Membuka colokan ulir (plug) bertekanan sebagai pengganti titik uji cepat tanpa mematikan sistem dan menguras tekanan terlebih dahulu [S6].</p>
  </details>
  <details>
  <summary><h3>D. Indikator Posisi Silinder: Limit Switch dan Sensor Proximity</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana posisi gerak fisik batang piston ditautkan secara logis ke simbol sensor tanpa menggambar kabel panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca penandaan garis posisi langkah silinder (a0/a1 atau S1/S2) beserta simbol sakelar batas mekanis maupun sensor magnetik non-kontak [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Garis vertikal pendek di atas garis lintasan batang silinder yang diberi label kode sensor; korespondensi kode tersebut dengan simbol kontak pada dokumen listrik atau katup roller pada dokumen pneumatik; penandaan posisi 0% (penuh masuk) dan 100% (penuh keluar) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tag posisi batas (1S1/1S2 atau a0/a1), garis batas pendek tegak lurus arah gerak piston [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi keterkaitan posisi: (1) amati seluruh garis vertikal berlabel di atas batang piston; (2) pastikan apakah label itu merujuk pada limit valve pneumatik (Bab 9B) atau sensor proximity elektrik; (3) cocokkan urutan pemicuan dengan diagram langkah gerak (step-displacement diagram) bila tersedia [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder 1A memiliki garis tanda 1B1 di ujung kiri (langkah masuk penuh) dan 1B2 di ujung kanan (langkah keluar penuh) yang mengacu ke dua sensor reed switch magnetik. Latihan: Tentukan di posisi mana sensor harus diletakkan bila sebuah rangkaian meminta gerakan balik otomatis tepat di 80% langkah maju [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengkabelan PNP/NPN atau jarak deteksi sensor induktif [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7E (piston magnetik) dan Bab 9B (limit valve) menuju pembacaan sekuens Bab 17 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira garis batas posisi di atas batang silinder adalah stopper mekanis keras yang menahan piston [S2].</p>
  </details>
  <details>
  <summary><h3>E. Penghitung Waktu (Timer) dan Simbol Kontrol Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol komponen penunda waktu pneumatik maupun penggabungan simbol blok sensor elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol pneumatic time-delay valve (NC/NO) yang tersusun dari tangki kecil, throttle satu arah, dan katup 3/2 [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Enklosur kotak gabungan berisi one-way flow control (memperlambat pengisian udara), akumulator/reservoir volume kecil (penampung udara), dan katup 3/2 pilot yang berubah posisi setelah tekanan mencapai ambang; pembeda tunda ON vs tunda OFF [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Enklosur timer pneumatik (throttle cekik + tangki udara kecil + katup 3/2 pilot pegas) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca timer pneumatik: (1) ikuti sinyal kontrol masuk menuju throttle; (2) periksa arah cekik check valve (jika dicekik saat mengisi tangki = tunda ON; jika dicekik saat mengosongkan tangki = tunda OFF); (3) periksa kapan katup 3/2 utama berpindah posisi [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin perekat panas memakai timer pneumatik 5 detik tunda ON agar tekanan klem bertahan sejenak sebelum silinder mundur otomatis. Latihan: Telusuri aliran udara saat sinyal diaktifkan dan saat dilepas pada sketsa simbol timer pneumatik tunda ON [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada simbol timer pneumatik murni; pemrograman timer PLC (TON/TOF) di luar cakupan [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan menjadi jembatan menuju pembacaan tata letak diagram menyeluruh di Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4><p>Memasang timer pneumatik dengan arah cekik terbalik sehingga silinder tidak tertahan di ujung melainkan tertunda saat mau bergerak maju [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Struktur Diagram Rangkaian ISO 1219-2: Tata Letak dan Penomoran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kaidah penyusunan lembar gambar diagram menurut standar ISO 1219-2:2012 agar aliran energi terbaca dari bawah ke atas, penomoran konsisten, dan rujukan antarlembar bebas kebingungan.</p>
  <details>
  <summary><h3>A. Hierarki Tata Letak Aliran Energi dari Bawah ke Atas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan zonasi standar vertikal pada diagram rangkaian daya fluida modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun atau membaca zonasi tiga tingkat diagram ISO 1219-2: unit suplai energi di bawah, elemen kendali/pemroses di tengah, dan aktuator di atas [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Zona bawah (tangki, pompa, kompresor, FRL, power pack); zona tengah (katup kontrol arah, elemen sinyal, katup logika, pengatur tekanan/aliran); zona atas (silinder, motor, aktuator ayun); susunan aliran horizontal kiri ke kanan berdasarkan urutan kerja [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga strata tata letak ISO 1219-2: strata daya (bawah), strata kontrol/katup (tengah), strata kerja/aktuator (atas) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan cepat berdasarkan zona: (1) mulai dari sudut kiri bawah untuk mengenali sumber energi utama; (2) naik ke zona tengah untuk memeriksa katup pengatur arah dan tekanan; (3) lihat zona atas untuk menghitung jumlah aktuator serta urutan operasinya dari kiri ke kanan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema mesin presisi 3 silinder, urutan kerja digambar berjajar di atas (Silinder 1, Silinder 2, Silinder 3), sementara pompa dan tangki diletakkan bersama di dasar halaman. Latihan: Susun ulang daftar 12 komponen acak menjadi tiga zona vertikal yang memenuhi prinsip ISO 1219-2 [S2].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada aturan tata letak grafis dua dimensi; tidak membahas penempatan fisik pipa di dalam mesin [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1A dan menjadi kerangka utama bagi Bab 16 hingga Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan katup relief atau filter secara acak di atas silinder sehingga pembaca kehilangan alur naik tekanan [S2].</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Pengkodean Komponen dan Identifikasi Saluran</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur kode identitas komponen dan selang/pipa menurut standar ISO 1219-2:2012.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan format tag komponen terstruktur (kode sirkuit + kode komponen + urutan) dan identifikasi jalur pipa pada diagram besar [S2].</p>
  <h4>Poin bahasan</h4><p>Struktur penomoran ISO 1219-2 (misalnya -1V1, -1A1, -0Z1 di mana angka depan = nomor sirkuit, huruf = kelas komponen seperti A=aktuator, V=katup, P=pompa/kompresor, Z=pengkondisi/unit bantu, dan angka belakang = nomor urut); pembeda dengan skema numerik lama 1.0/1.1 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kode ISO 1219-2: prefiks nomor instalasi/sirkuit + kode huruf fungsi (A, V, P, M, S, Z) + angka indeks [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca tag komponen modern: (1) pisahkan digit depan (nomor cabang/aktuator); (2) terjemahkan huruf tengah (A = aktuator, V = katup, M = motor, S = sensor); (3) gunakan digit akhir untuk membedakan komponen sekelas di cabang yang sama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tag 2V1 berarti katup utama nomor 1 pada sirkuit aktuator 2 (2A1), sedangkan 0Z1 berarti unit bantu pengkondisi energi utama pada sirkuit suplai 0. Latihan: Konversikan enam tag sistem angka lama (1.0, 1.1, 1.2, 0.1) ke kode terstruktur huruf-angka ISO 1219-2 [S2].</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan kaidah umum ISO 1219-2; perusahaan besar dapat menambahkan prefiks lokasi pabrik sendiri sesuai legenda gambar [S2].</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 3D agar mencakup hidrolik dan pneumatik modern secara terpadu [S2][S4][S6].</p>
  <h4>Kesalahan umum</h4><p>Mencampur kode V untuk katup dan S untuk sensor tanpa mengonfirmasi tabel legenda yang berlaku pada proyek tersebut [S2].</p>
  </details>
  <details>
  <summary><h3>C. Daftar Komponen (BOM) dan Tabel Spesifikasi pada Diagram</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kode tag di atas gambar dengan rincian ukuran, tekanan, dan pabrikan pada tabel daftar material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak data teknis penting dari daftar komponen (Bill of Materials) yang melekat di lembar diagram rangkaian ISO 1219-2 [S2].</p>
  <h4>Poin bahasan</h4><p>Kolom standar BOM: tag komponen, jumlah (qty), deskripsi fungsi, spesifikasi nominal (tekanan, debit, diameter bor/langkah), pabrikan dan nomor katalog; cara menandai komponen opsional atau terintegrasi dalam blok manifold [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan 1-ke-1 antara tag unik pada simbol grafis dan baris pada tabel daftar komponen (BOM) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi lintas BOM: (1) pilih satu simbol dari diagram dan catat tag-nya; (2) temukan baris yang sama di BOM; (3) periksa apakah parameter nominal (seperti tekanan set relief atau diameter silinder) sesuai dengan catatan di dekat simbol; (4) laporkan jika ada komponen ganda atau tanpa tag [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Simbol 1A1 di gambar hanya menunjukkan silinder kerja ganda dengan peredam variabel, sedangkan BOM merinci tipe bor 63 mm, batang 28 mm, langkah 400 mm. Latihan: Susun templat BOM berisikan enam kolom wajib untuk satu rangkaian silinder tunggal sederhana lengkap dengan HPU [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem manajemen pembelian ERP atau pengkodean stok gudang [S2].</p>
  <h4>Keterkaitan</h4><p>Sangat berguna ketika melakukan pembacaan paket dokumen pabrik pada Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4><p>Memesan suku cadang pengganti hanya dari perkiraan visual simbol tanpa mencocokkan nomor katalog dan varian seal di BOM [S2].</p>
  </details>
  <details>
  <summary><h3>D. Konektor Antarlembar dan Manajemen Saluran Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan simbol panah referensi yang menghubungkan saluran tekanan atau balik dari satu halaman ke halaman lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri kontinuitas saluran P, T, L, serta sinyal pilot yang berpindah antarhalaman pada skema multilembar tanpa kehilangan jejak [S2].</p>
  <h4>Poin bahasan</h4><p>Simbol panah penunjuk arah keluar/masuk dengan label nama jalur, nomor lembar tujuan, serta koordinat grid (baris-kolom); misalnya /3.B4 berarti berlanjut ke lembar 3 baris B kolom 4; pemakaian bus distribusi garis tebal untuk menghindari garis menyilang [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penanda lintas lembar: label jalur (P/T/X/Y/L) + alamat lembar/koordinat kisi (contoh: → /4.C2) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah melacak jalur multilembar: (1) catat label jalur dan koordinat tujuan saat garis berhenti di tepi lembar; (2) buka lembar tujuan pada kisi baris-kolom yang tertulis; (3) pastikan tanda panah di lembar tujuan menunjuk ke arah yang berlawanan (masuk) dan membawa label jalur yang sama; (4) verifikasi konsistensi dua arah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saluran suplai utama P keluar di sisi kanan Lembar 1 dengan label P → /2.A1 dan masuk di sisi kiri Lembar 2 pada kotak kisi A1 bertuliskan P ← /1.F8. Latihan: Lacak jalur drain case L melewati tiga lembar skema contoh dan catat apabila ada rujukan silang yang terputus atau berbeda label [S2].</p>
  <h4>Batas Cakupan</h4><p>Membahas konvensi pelacakan manual dan PDF; tidak membahas manajemen tautan otomatis di perangkat lunak CAE [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat utama sebelum membedah paket skema multilembar pada Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengikuti saluran suplai yang salah di halaman tujuan karena hanya membaca huruf P tanpa memeriksa koordinat gridnya [S2].</p>
  </details>
  <details>
  <summary><h3>E. Diagram Langkah-Gerak (Step-Displacement Diagram) Pendamping</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan grafik pendamping yang memvisualisasikan urutan gerak beberapa silinder dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca diagram langkah-perpindahan (step-displacement diagram) berdampingan dengan diagram rangkaian ISO 1219-2 untuk memahami urutan kerja mesin [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal = langkah siklus (Step 1, 2, 3, ..., $n$); sumbu vertikal = posisi tiap aktuator (0 = masuk penuh, 1 = keluar penuh); garis sinyal kontrol dan panah pemicu antarsilinder; deteksi potensi tabrakan gerak maupun sinyal bertumpuk [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi siklus singkat: A+ B+ B- A- di mana tanda + berarti langkah maju (0→1) dan - berarti langkah mundur (1→0) [S2][S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca diagram pendamping: (1) daftar semua silinder di kolom kiri; (2) baca kolom langkah satu per satu dari kiri ke kanan; (3) identifikasi sensor mana yang menyentuh ujung langkah untuk memicu garis sinyal menuju langkah berikutnya; (4) cocokkan setiap panah pemicu dengan katup/sensor di skema utama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Urutan 1A+ 2A+ 1A- 2A- menunjukkan silinder penjepit 1A maju dulu, lalu silinder bor 2A maju, diikuti 1A mundur dan 2A mundur. Latihan: Terjemahkan grafik diagram langkah-gerak dua silinder menjadi notasi urutan singkat dan tentukan posisi sensor yang memicu setiap perubahan arah [S2].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan diagram gerak untuk membantu pembacaan skema; perancangan metode Cascade atau Stepper penuh dibahas di Buku 08 dan 10 [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi alat analisis langsung pada Bab 17 (rangkaian pneumatik berurutan) [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan diagram langkah-gerak pendamping sehingga tidak menyadari mengapa silinder B tidak boleh mundur sebelum silinder A selesai bekerja [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pembacaan Rangkaian Hidrolik Dasar dari Simbol ke Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan keterampilan membaca diagram hidrolik utuh — dari sirkuit tunggal, regeneratif, unloading akumulator, hingga dua cabang multi-tekanan — dengan menelusuri aliran fase demi fase.</p>
  <details>
  <summary><h3>A. Rangkaian Dasar Silinder Hidrolik dengan Pompa Tetap dan Relief</h3></summary>
  <p><strong>Catatan:</strong> Melatih pelacakan aliran lengkap dari tangki ke silinder dan kembali ke tangki pada tiga posisi katup 4/3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri jalur aliran bertekanan, aliran balik, dan status relief valve pada posisi maju, netral tandem, serta mundur [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Komponen inti: reservoir, strainer hisap, pompa tetap, motor listrik, relief valve utama, pressure gauge, katup 4/3 tandem center, silinder kerja ganda; perbedaan tekanan saat bergerak bebas vs menabrak ujung langkah (relief terbuka penuh) [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kerja $p_{load}$ ditentukan oleh beban mekanis eksternal, sedangkan $p_{set}$ relief hanya membatasi tekanan puncak [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelacakan tiga keadaan: (1) posisi netral — P→T terbuka bertekanan rendah, A dan B tertutup menahan silinder; (2) posisi maju — P→A mendorong piston, B→T mengembalikan oli; (3) ujung langkah — aliran terhenti, tekanan melonjak ke $p_{set}$ relief lalu oli kembali ke tangki melalui relief valve [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat silinder mendorong beban ringan 50 bar padahal relief disetel 180 bar, manometer pompa hanya membaca 50 bar plus rugi pipa. Latihan: Tentukan bacaan perkiraan pressure gauge pada lima momen siklus gerak silinder dasar tersebut [S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya membaca dan menganalisis rangkaian dasar yang sudah jadi; bukan perancangan rangkaian baru (milik Buku 08) [S7].</p>
  <h4>Keterkaitan</h4><p>Menghimpun seluruh simbol Bab 4, 5, 7, 8, 10, dan 14 ke dalam satu analisis sirkuit hidrolik utuh [S7].</p>
  <h4>Kesalahan umum</h4><p>Mengira manometer pompa selalu menunjuk nilai setelan relief valve 180 bar selama silinder sedang bergerak mendorong beban ringan [S7].</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Regeneratif untuk Langkah Maju Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana aliran buang dari sisi rod dialirkan balik ke sisi cap untuk mempercepat langkah maju silinder diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri visual sambungan regeneratif pada skema serta memverifikasi rasio kecepatan dan gaya bersih selama fase regenerasi [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Saluran B terhubung balik ke P/A melalui katup arah khusus atau katup regeneratif; karena kedua sisi piston bertekanan sama $p$, gaya bersih hanya berasal dari luas batang piston $A_{rod} = \pi d^2/4$; kecepatan maju meningkat sementara gaya tekan menurun drastis [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya regeneratif $F_{reg} = p \cdot A_{rod}$, kecepatan regeneratif $v_{reg} = Q_p / A_{rod}$ (lebih tinggi daripada $Q_p / A_{cap}$) [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mengidentifikasi rangkaian regeneratif: (1) periksa apakah pada salah satu posisi katup, port A, B, dan P saling terhubung; (2) pastikan silinder bertipe diferensial batang tunggal (tidak bekerja pada silinder through-rod); (3) amati keberadaan sequence valve yang memutus regenerasi saat tekanan naik untuk tenaga tekan penuh [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin press menggunakan mode regeneratif selama pendekatan cepat tanpa beban, lalu berpindah ke mode normal saat menyentuh benda kerja untuk gaya tekan penuh. Latihan: Hitung perbandingan kecepatan dan gaya antara mode normal dan mode regeneratif pada silinder dengan rasio luas 2:1 [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pembacaan prinsip sirkuit regeneratif dari simbol; perancangan ukuran selang debit gabungan dibahas di Buku 08 [S7].</p>
  <h4>Keterkaitan</h4><p>Memperluas pemahaman rasio luas silinder Bab 7B dan katup sequence Bab 10C [S7].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koneksi regeneratif pada silinder batang ganda (symmetrical) sehingga gaya bersih menjadi nol dan silinder tidak bergerak [S7].</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Pompa Ganda Hi-Lo (High Flow / Low Pressure)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pembacaan dua pompa yang digabungkan saat tekanan rendah dan dipisahkan otomatis saat tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri peran check valve pemisah dan unloading valve pada skema pompa ganda hi-lo untuk menghemat daya motor listrik [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Pompa besar ($Q_1$, tekanan rendah) + pompa kecil ($Q_2$, tekanan tinggi); check valve mencegah aliran balik pompa kecil ke pompa besar; unloading valve membuang aliran pompa besar ke tangki saat tekanan sistem melewati ambang (misalnya 40 bar) [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Debit gabungan fase cepat $Q_{tot} = Q_1 + Q_2$ pada $p &lt; p_{unload}$; debit fase tekan $Q_{tot} = Q_2$ pada $p \ge p_{unload}$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan dua fase: (1) pada tekanan rendah, check valve terbuka dan unloading valve tertutup → kedua pompa menyuplai silinder; (2) pada tekanan tinggi, pilot unloading membuka → aliran pompa besar dibuang ke tangki bertekanan rendah dan check valve menutup agar pompa kecil tetap menekan beban [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin potong pelat menggunakan pompa hi-lo agar pisau turun cepat namun hanya memerlukan motor listrik berdaya kecil saat memotong pelat tebal. Latihan: Telusuri di skema komponen mana yang melindungi pompa kecil dari lonjakan saat unloading valve terbuka [S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya membaca prinsip kerja hi-lo yang ada pada skema; kalkulasi penghematan energi kWh penuh tidak dirinci [S7].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan simbol pompa tandem Bab 5C, unloading Bab 10E, dan check valve Bab 11A [S7].</p>
  <h4>Kesalahan umum</h4><p>Mengira saat unloading terbuka maka kedua pompa ikut membuang aliran ke tangki sehingga silinder kehilangan seluruh tekanannya [S7].</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Cabang Multi-Tekanan dengan Reducing Valve</h3></summary>
  <p><strong>Catatan:</strong> Melatih pelacakan sistem hidrolik yang menggerakkan beberapa aktuator dengan kebutuhan tekanan puncak berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan pembagian tekanan pada skema bercabang menggunakan relief utama dan satu atau lebih pressure reducing valve [S1][S6][S7].</p>
  <h4>Poin bahasan</h4><p>Cabang utama bertekanan tinggi (misalnya 160 bar untuk silinder press) dan cabang sekunder bertekanan rendah (misalnya 50 bar untuk silinder penjepit); titik uji tekanan terpisah M1 dan M2; drain eksternal Y dari reducing valve kembali langsung ke tangki [S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tekanan cabang sekunder $p_2 \le p_1 - \Delta p_{min}$ dengan pengaturan relief utama selalu lebih tinggi daripada seluruh cabang reduksi [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi multi-cabang: (1) temukan relief valve utama untuk mengetahui tekanan plafon sistem; (2) telusuri setiap cabang yang melewati katup reducing normal terbuka; (3) pastikan port drain Y terhubung terpisah ke T; (4) cek adanya check valve bypass jika aliran balik cabang harus bebas [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin perkakas memakai 160 bar untuk menggerakkan spindle/chuck besar dan 50 bar untuk klem halus agar benda kerja tipis tidak penyok. Latihan: Tentukan bacaan manometer M1 dan M2 pada kondisi klem bekerja sambil silinder utama sedang diam [S7].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain manifold kompensasi panas multi-cabang [S7].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 10B dan mempersiapkan pemahaman pada skema multilembar pabrik di Bab 18 [S7].</p>
  <h4>Kesalahan umum</h4><p>Menyetel tekanan relief utama lebih rendah dari setelan pressure reducing valve sehingga cabang sekunder tidak pernah mencapai tekanannya [S7].</p>
  </details>
  <details>
  <summary><h3>E. Rangkaian Pengisian Akumulator (Accumulator Charging)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana akumulator mengisi energi saat siklus diam lalu melepaskannya saat permintaan puncak singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca interaksi check valve, unloading valve, dan safety block pada rangkaian pengisian akumulator hidrolik [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Pompa mengisi akumulator melalui check valve hingga mencapai tekanan atas $P_2$; unloading valve mengalihkan aliran pompa ke tangki sementara check valve mengunci energi di dalam akumulator; saat tekanan turun ke batas bawah $P_1$, pompa kembali mengisi [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas pengisian bawah $P_1$ (cut-in), batas pengisian atas $P_2$ (cut-out), selisih histeresis $P_2 - P_1$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penelusuran siklus: (1) fase pengisian (aliran pompa ke akumulator &amp; sistem); (2) fase unloading (pompa berputar ringan ke tangki, beban ditopang akumulator); (3) fase pemakaian puncak (aliran pompa + akumulator bergabung sesaat); (4) fase darurat (dump valve membuka) [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem pengereman dan kemudi cadangan memakai akumulator terisi sehingga pengemudi tetap dapat menghentikan alat bila mesin tiba-tiba mati. Latihan: Identifikasi lima komponen kritis yang tidak boleh dihilangkan dari blok pengisian akumulator pada sebuah skema industri [S2][S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan alur kerja rangkaian akumulator; tidak mencakup uji sertifikasi bejana tekan [S7].</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 12A–12B dengan prinsip pembuangan tekanan Bab 10E [S7].</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah check valve terletak di hulu atau di hilir jalur unloading sehingga akumulator ikut terkuras setiap kali pompa unloading [S7].</p>
  </details>
  <details>
  <summary><h3>F. Menerjemahkan Diagram ke Tata Letak Fisik Komponen</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan menghubungkan setiap garis simbol di meja kerja dengan selang, manifold, dan katup logam di dalam mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pemetaan sistematis dari simbol diagram rangkaian ke lokasi komponen fisik, arah selang, dan titik ukur di lapangan [S2][S6][S7].</p>
  <h4>Poin bahasan</h4><p>Identifikasi jangkar utama (tangki &amp; pompa) sebagai titik awal pelacakan; pembacaan kode label selang/pipa; pencocokan orientasi katup di manifold; pembuatan sketsa koreksi merah (redline) saat ditemukan modifikasi lapangan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta komponen fisik (tag pada pelat nama + stempel port ISO 9461 + warna/label selang) diselaraskan terhadap simbol ISO 1219 [S2][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur jalan-telusur mesin (walkdown): (1) bawa diagram revisi terbaru dan pena penanda; (2) mulai dari HPU lalu verifikasi tag pompa dan motor; (3) ikuti saluran P secara fisik menuju blok manifold; (4) cocokkan setiap port A/B dengan silinder yang benar; (5) tandai komponen tambahan yang tidak tertulis di gambar [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi baru berhasil menemukan bahwa katup pengatur aliran yang mengendalikan kecepatan turun pintu mesin sebenarnya dipasang tersembunyi di bawah pelat lantai setelah melacak label selang 1A-B. Latihan: Lakukan simulasi pemetaan daftar 10 komponen skema ke tabel lokasi fisik (area panel, manifold belakang, rangka atas, titik ukur) [S2][S6].</p>
  <h4>Batas Cakupan</h4><p>Membahas metode penelusuran visual; tidak mencakup prosedur pengelasan pipa atau flushing kontaminasi [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjadi latihan langsung sebelum pembaca beralih ke rangkaian pneumatik pada Bab 17 [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak fisik selang di mesin sama dengan jarak panjang garis di kertas gambar sehingga bingung saat komponen sebenarnya berada di sisi berlawanan [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pembacaan Rangkaian Pneumatik Dasar dan Gerak Berurutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan skema pneumatik mulai dari kontrol langsung/tak langsung hingga sirkuit dua silinder berurutan, pembacaan sinyal tumpang tindih, dan logika keselamatan tombol ganda.</p>
  <details>
  <summary><h3>A. Kontrol Langsung versus Kontrol Tak Langsung Silinder Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sirkuit kecil yang menyuplai silinder langsung lewat tombol dari sirkuit industri yang memakai katup memori pilot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan kontrol tak langsung (indirect control) melalui katup 5/2 pilot dipakai serta menelusuri jalur daya dan sinyal terpisah [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Kontrol langsung: tombol 3/2 atau 5/2 memutus-sambung aliran kerja utama (cocok untuk silinder bervolume kecil). Kontrol tak langsung: tombol kecil 3/2 hanya mengirim pulsa pilot berdebit kecil menuju katup utama 5/2 pilot yang dekat dengan silinder besar [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur daya (tebal kontinu dari 1→2/4) versus jalur sinyal kontrol (garis putus-putus/tipis menuju port 12/14) [S1][S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan kontrol tak langsung: (1) identifikasi unit FRL di bawah; (2) pisahkan katup kecil pemberi sinyal (biasanya di zona tengah bawah) dari katup utama penggerak silinder; (3) telusuri apakah sinyal 14 mendorong katup utama dan apakah pegas atau sinyal 12 mengembalikannya [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder pengangkat berdiameter 100 mm memakai kontrol tak langsung karena katup tombol manual berlubang kecil tidak sanggup mengalirkan udara cepat ke silinder besar. Latihan: Ubah sketsa kontrol langsung satu silinder kerja ganda menjadi kontrol tak langsung dengan katup 5/2 bistabil dan dua tombol 3/2 NC [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pembacaan prinsip rangkaian; bukan perancangan ukuran katup Cv penuh (milik Buku 10) [S7].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3 dan Bab 9 menuju rangkaian berurutan pneumatik pada Bab 17B–17C [S4][S7].</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan port buang tombol sinyal kontrol ke dalam port kerja silinder utama secara keliru [S4].</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Gerak Bolak-Balik Otomatis Berbasis Limit Valve</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana dua katup roller mengontrol silinder untuk bergerak maju-mundur secara kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri mekanisme self-reversing pada rangkaian pneumatik menggunakan katup 5/2 bistabil dan dua limit valve a0/a1 [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Katup start/stop utama; limit valve awal langkah (1S1) yang memicu sinyal 14 saat piston penuh masuk; limit valve akhir langkah (1S2) yang memicu sinyal 12 saat piston penuh keluar; katup memori 5/2 bistabil yang menjaga gerak sampai siklus dimatikan [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal 1S1 (posisi 0%) → port 14 katup 1V1 (maju); sinyal 1S2 (posisi 100%) → port 12 katup 1V1 (mundur) [S4][S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pelacakan siklus penuh: (1) periksa kondisi awal sebelum start (piston di kiri menekan 1S1); (2) aktifkan tombol start sehingga udara melewati 1S1 ke port 14; (3) silinder memanjang, melepas 1S1, lalu menekan 1S2; (4) sinyal 1S2 masuk ke port 12 membalik posisi katup sehingga silinder kembali ke kiri [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengaduk celup otomatis memakai siklus bolak-balik pneumatik yang dapat dihentikan dengan menutup katup 3/2 pemutus jalur 1S1. Latihan: Tentukan di mana katup stop harus disisipkan agar silinder berhenti aman di posisi masuk penuh, bukan berhenti di tengah langkah [S7].</p>
  <h4>Batas Cakupan</h4><p>Membahas pembacaan skema limit valve mekanis; pemrograman siklus kontinu berbasis PLC berada di luar cakupan [S7].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9B (roller) dan Bab 14D (tanda batas posisi) dengan analisis gangguan sinyal pada Bab 17C [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Menempatkan katup stop tepat di saluran suplai utama 1 ke katup 5/2 sehingga silinder langsung kehilangan gaya tahan di tengah udara [S7].</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Konflik Sinyal Tumpang Tindih (Overlapping Signal)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan masalah klasik ketika kedua sisi pilot katup 5/2 bistabil menerima tekanan udara secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi potensi sinyal tumpang tindih pada skema rangkaian dua silinder (misalnya A+ B+ B- A-) dan mengenali solusi simbolik yang digunakan [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Sinyal berlawanan hadir serentak pada port 12 dan 14 sehingga katup 5/2 terkunci dan siklus macet; pengenalan visual dua metode pencegah di diagram: pemakaian roller satu arah (idle return) dan katup pembagi kelompok tekanan (reversing valve/cascade) [S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi konflik: $p_{12} &gt; 0$ DAN $p_{14} &gt; 0$ secara bersamaan pada satu katup bistabil 5/2 [S4][S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah deteksi konflik di skema: (1) pakai diagram langkah-gerak Bab 15E; (2) periksa apakah di akhir suatu langkah sebuah katup roller masih terus tertekan ketika langkah berlawanan ingin dimulai; (3) cek apakah desainer telah memasang roller satu arah atau membagi suplai ke beberapa bus udara grup (line I, line II) [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada urutan A+ B+ B- A-, limit valve b0 tetap tertekan saat awal sehingga sinyal A+ dan B- berpotensi bentrok jika tidak memakai pembagian dua grup udara. Latihan: Identifikasi langkah mana yang memicu konflik sinyal pada skema sederhana A+ B+ A- B- tanpa grup tekanan [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada deteksi dan pengenalan solusi pada skema yang dibaca; perancangan metode Cascade multi-grup dibahas di Buku 10 [S7].</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 9B (roller satu arah) dan Bab 15E (diagram langkah-gerak) dalam analisis rangkaian nyata [S2][S7].</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah rangkaian dua silinder yang macet pasti disebabkan katup utama rusak padahal penyebabnya adalah sinyal ganda di port 12 dan 14 [S7].</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Logika Keselamatan: Two-Hand Control dan AND/OR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gerbang logika pneumatik memastikan kedua tangan operator aman sebelum aktuator bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri aliran udara pada skema two-hand safety control menggunakan katup dual-pressure (AND) dan shuttle valve (OR) [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Dua tombol tekan 3/2 NC dipasang terpisah di sisi kiri dan kanan panel; keduanya memasok sisi berlawanan sebuah gerbang AND; keluaran AND menggerakkan katup utama; pemakaian gerbang OR untuk pilihan start manual/otomatis atau stop darurat [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Start aktif bila S1 AND S2 aktif; sinyal pembatalan/mundur aktif bila S3 OR E-Stop aktif [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengujian keselamatan dari simbol: (1) tekan secara mental hanya tombol kiri → cek keluaran AND tetap nol; (2) tahan tombol kiri lalu tekan tombol kanan → cek keluaran AND aktif; (3) pastikan kedua tombol kembali ke nol ketika dilepas (spring return) [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin pengepres stiker pneumatik mencegah jari terjepit menggunakan blok two-hand control bersimbol katup AND berwaktu tunda pendek. Latihan: Jelaskan mengapa menahan satu tombol dengan selotip dapat digagalkan oleh modul pengaman dua tangan bersertifikat dibandingkan gerbang AND tunggal [S7].</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan standar keselamatan mesin ISO 13851 tipe III-A/B/C yang memerlukan modul tersertifikasi pabrik [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11E (elemen logika) dengan audit keselamatan pada Bab 19 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan katup shuttle OR sebagai pengganti gerbang AND sehingga menekan salah satu tombol saja sudah menggerakkan mesin [S1].</p>
  </details>
  <details>
  <summary><h3>E. Kontrol Kecepatan Pneumatik dan Quick Exhaust Valve</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca katup pembuang cepat (quick exhaust) dan pengatur kecepatan meter-out di dekat port silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol quick exhaust valve pada skema serta membandingkan efeknya terhadap kecepatan langkah kembali silinder pneumatik [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Pengatur aliran satu arah meter-out dipasang tepat di port silinder untuk kestabilan gerak; quick exhaust valve memiliki segitiga buang besar di port 3 sehingga udara keluar langsung ke atmosfer tanpa kembali lewat selang panjang ke katup utama [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Quick exhaust: port 1 (masuk dari katup), port 2 (ke silinder), port 3 (buang cepat ke silencer atmosfer) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kecepatan tinggi: (1) cari simbol kotak kecil dengan check valve internal dan saluran exhaust atmosfer di dekat tutup silinder; (2) telusuri jalur saat udara masuk (1→2) dan saat silinder berbalik arah (2→3 langsung ke luar); (3) pastikan ada silencer peredam kebisingan pada port 3 [S1][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder pemukul (punch) atau pelontar botol berkecepatan tinggi memakai quick exhaust valve di sisi cap agar udara pembuang tidak terhambat selang 4 meter. Latihan: Bedakan posisi pemasangan dan arah simbol antara one-way flow control meter-out dan quick exhaust valve pada silinder kerja ganda [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan simbol dan fungsi dasar; tidak membahas perhitungan kebisingan desibel exhaust [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan melengkapi kontras antara sirkuit hidrolik Bab 16 dan sirkuit pneumatik Bab 17 [S1][S7].</p>
  <h4>Kesalahan umum</h4><p>Memasang quick exhaust valve di posisi yang menuntut pengaturan kecepatan lambat konstan sehingga kehilangan kendali laju gerak [S7].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pembacaan Skema Aktual Pabrik dan Dokumentasi Multilembar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani latihan buku ajar dengan kenyataan industri: skema padat penuh modul manifold, kode pabrik non-standar, revisi tak tercatat, dan koordinasi antara lembar fluida serta lembar listrik.</p>
  <details>
  <summary><h3>A. Membedah Skema Hidrolik Press atau Mesin Injeksi Industri</h3></summary>
  <p><strong>Catatan:</strong> Melatih strategi mengurai satu lembar besar penuh puluhan katup menjadi blok-blok fungsional sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik segmentasi warna atau kotak fungsional untuk memahami skema pabrik kompleks tanpa kewalahan oleh kerapatan garis [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Pemisahan menjadi blok fungsional: suplai HPU, sistem filtrasi/pendingin, blok pengaman akumulator, sirkuit penjepit (clamp), sirkuit gerak utama (inject/press), dan sirkuit bantu (ejector/core pull); pembacaan jalur utama lebih dulu sebelum pilot dan drain [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki pembacaan: (1) garis tebal daya utama; (2) jalur kendali pilot/drain; (3) sensor, titik uji M, dan keterangan revisi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur segmentasi skema padat: (1) tandai seluruh garis enklosur manifold dengan stabilo warna berbeda; (2) temukan titik masuk P dan T untuk tiap enklosur; (3) baca fungsi tiap stasiun secara terpisah dari kiri ke kanan; (4) gabungkan logika antar-stasiun terakhir [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema mesin injeksi plastik 6 lembar, blok clamp, injection, dan ejector dipisahkan dalam koordinat grid berbeda namun terhubung pada satu bus P dan T utama. Latihan: Kelompokkan 18 simbol pada potongan skema pabrik fiktif menjadi empat blok fungsional terpisah [S2].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada strategi pembacaan dokumen pabrik nyata; tidak mencakup analisis siklus produksi cetak injeksi [S2].</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh simbol Bab 1–15 ke dalam konteks industri nyata [S2].</p>
  <h4>Kesalahan umum</h4><p>Mencoba membaca setiap garis putus-putus pilot dan drain secara acak sebelum mengetahui peta blok daya utama [S2].</p>
  </details>
  <details>
  <summary><h3>B. Membaca Simbol Blok Manifold Terintegrasi dan Cartridge Valve</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cara membaca katup sisipan logika (logic/cartridge valve) yang sangat umum pada mesin berat berdebit besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi simbol cartridge valve dua arah (2/2 logic element) yang dipasang di dalam blok enklosur manifold bersertifikat ISO 1219 [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Simbol persegi kecil dengan dua port utama A dan B, pegas penutup, serta ruang atas kontrol X yang diatur katup pilot eksternal; penomoran rasio luas 1:1, 1:1,6, atau 1:2; keunggulannya dalam menggantikan katup spool besar berdebit tinggi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Logic element / cartridge valve: port A (bawah), port B (samping), port X (ruang pegas atas penentu status buka/tutup) [S1][S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca cartridge valve: (1) pisahkan port daya utama (A dan B) dari port kontrol atas (X); (2) ikuti garis putus-putus dari X menuju katup pilot kecil penutup di atas blok manifold; (3) bila X dibuang ke tangki, tekanan di A atau B membuka elemen; bila X bertekanan, elemen menutup rapat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin tempa hidrolik 1000 ton memakai empat cartridge valve di dalam blok atas untuk mengatur pengisian cepat dari tangki prefill. Latihan: Telusuri kondisi buka dan tutup sebuah cartridge valve dengan rasio luas 1:2 ketika port X diberi tekanan versus dibuang ke tangki [S1].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengenalan simbol dan prinsip buka-tutup logis; perhitungan tekanan bukaan tepat dari rasio luas dan pegas dipelajari pada referensi hidrolik lanjut [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4D (manifold) dan Bab 9D (katup dua tahap) [S1][S6].</p>
  <h4>Kesalahan umum</h4><p>Mengira simbol kotak kecil bertuliskan A, B, X adalah check valve biasa yang rusak gambarnya [S1].</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Variasi Simbol Lama dan Standar Non-ISO (ANSI/JIC)</h3></summary>
  <p><strong>Catatan:</strong> Membantu teknisi Indonesia yang menangani mesin impor Amerika atau Jepang era lama untuk tidak salah tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi perbedaan grafis utama antara simbol ISO 1219 Eropa/Internasional dengan simbol ANSI/JIC lama Amerika (terutama garis zigzag dan katup) [S1][S7].</p>
  <h4>Poin bahasan</h4><p>Perbedaan bentuk simbol katup cek/throttle, pegas, kompresor/pompa, dan garis batas enklosur; kecenderungan skema ANSI lama menggambar penandaan huruf P, T, A, B dan satuan psi/GPM; strategi membuat tabel konversi sementara di sisi dokumen [S1][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO 1219 (SI: bar/MPa, L/min, simbol modern) versus ANSI/NFPA/JIC lama (Imperial: psi, GPM, variasi notasi garis) [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman menangani skema impor non-ISO: (1) cek satuan tekanan dan aliran di blok judul (psi/GPM menandakan tradisi ANSI/US); (2) periksa legenda bawaan manual mesin sebelum menebak simbol asing; (3) konversi nilai tekanan utama ke bar atau MPa (1 bar ≈ 14,504 psi) untuk verifikasi lokal [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skema mesin tekan bekas tahun 1988 tertulis relief 2500 psi dan debit 15 GPM yang setara dengan sekitar 172,4 bar dan 56,8 L/min. Latihan: Konversikan empat simbol berbeda antara tradisi JIC lama dan ISO 1219-1 beserta satuan tekanannya [S1][S7].</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan perbedaan visual dasar untuk menghindari kesalahan perawatan; tidak mengajarkan penyusunan gambar ANSI/NFPA baru [S1].</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1E (blok judul dan satuan) dan Bab 3C (konversi notasi lama) [S2][S4].</p>
  <h4>Kesalahan umum</h4><p>Membaca angka 250 di skema mesin impor Amerika sebagai 250 bar padahal sebenarnya tertulis 250 psi (sekitar 17,2 bar) [S7].</p>
  </details>
  <details>
  <summary><h3>D. Menyelaraskan Skema Daya Fluida dengan Skema Listrik dan PLC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan titik sambung referensi antara dokumen mekanik/fluida dan dokumen kelistrikan dalam satu proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel rujukan silang solenoid dan sensor untuk memverifikasi apakah output PLC benar-benar mengaktifkan katup yang tepat di skema fluida [S2][S6].</p>
  <h4>Poin bahasan</h4><p>Korespondensi tag solenoid (misalnya 2Y1 di halaman fluida → koil 2Y1 di halaman listrik → alamat Q0.4 PLC); korespondensi sensor batas dan pressure switch (1B2 → input I1.2); pemeriksaan tegangan kerja koil (24 VDC vs 230 VAC) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci referensi silang = tag komponen unik yang identik persis pada diagram fluida, diagram listrik, dan daftar I/O PLC [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lintas disiplin: (1) pilih satu aktuator yang tidak bergerak; (2) catat tag solenoid di skema fluida; (3) buka skema listrik pada indeks yang sama dan periksa suplai serta relay; (4) pastikan sensor syarat awal di diagram fluida juga berstatus aktif di halaman input PLC [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat silinder klem tidak mau mundur, pengecekan silang menemukan bahwa solenoid 1Y2 terhubung ke output Q1.1 yang menunggu sinyal pressure switch 1P1 mencapai 100 bar. Latihan: Bangun tabel matriks silang 5 baris yang menghubungkan tag fluida, aksi aktuator, tegangan koil, dan alamat I/O fiktif [S2].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada navigasi referensi silang tag; tidak mengajarkan pemrograman logika PLC atau simbol kontak kelistrikan rinci [S2].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9C (solenoid) dan Bab 14A/14D (sensor) dalam praktik pemecahan masalah pabrik [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengecek kebocoran mekanis katup selama berjam-jam padahal tag solenoid di skema fluida menunjuk pada relay listrik yang putus [S2].</p>
  </details>
  <details>
  <summary><h3>E. Menangani Revisi Tak Tercatat dan Pembuatan Redline Sementara</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan sikap hati-hati ketika kondisi pipa dan katup di lapangan tidak lagi cocok dengan diagram cetak lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pendokumentasian penyimpangan lapangan (redline markup) secara rapi dan aman sebelum memperbarui gambar resmi [S2].</p>
  <h4>Poin bahasan</h4><p>Penyebab umum ketidaksesuaian (penggantian darurat, penambahan selang bypass, pembalikan posisi manifold); konvensi tanda merah untuk tambahan/koreksi dan tanda biru/silang untuk komponen terlepas; pencatatan tanggal, inisial, dan nomor referensi perbaikan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Redline = coretan koreksi teknis terstruktur pada salinan gambar kerja untuk mencatat keadaan as-built sementara sebelum revisi CAD [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur redline bersih: (1) selalu buat salinan kerja agar gambar induk tidak rusak; (2) tandai garis tambahan/katup baru menggunakan warna merah jelas beserta tag sementara; (3) beri tanda silang pada jalur yang sudah disumbat permanen; (4) serahkan ke tim engineering untuk pembaruan indeks revisi resmi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teknisi shift malam mengganti katup 4/3 open center sementara dengan tipe tandem karena stok kosong; tindakan itu dicatat merah di salinan skema agar shift pagi tidak bingung. Latihan: Buat satu catatan redline untuk penambahan pressure gauge port M2 dan satu filter balik tambahan pada diagram dasar [S2].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem persetujuan manajemen perubahan (MOC) korporasi penuh [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan langsung diterapkan saat audit keandalan lapangan pada Bab 19 [S2].</p>
  <h4>Kesalahan umum</h4><p>Menghapus atau menimpa tinta asli gambar cetak induk tanpa mencatat riwayat tanggal dan alasan modifikasi [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Rekonstruksi Rangkaian Lapangan, Audit Simbol, dan Verifikasi Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menguji seluruh kompetensi pembaca dengan metode merekonstruksi skema dari mesin tanpa dokumen, mengaudit kesalahan simbolik, dan menilai keselamatan energi tersembunyi.</p>
  <details>
  <summary><h3>A. Rekonstruksi Diagram dari Mesin Tanpa Dokumen (Reverse Tracing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah sistematis membuat ulang skema ISO 1219-2 bersih dari melihat langsung selang dan katup di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun draf skema fungsional dari mesin yang kehilangan dokumentasi asli dengan mengikuti alur energi dari tangki hingga aktuator [S2][S6][S7].</p>
  <h4>Poin bahasan</h4><p>Persiapan foto komponen dan pelat nama; pemetaan blok utama (HPU, manifold, aktuator); penomoran sementara tag selang; penyusunan ulang tata letak kasar dari bawah ke atas sesuai standar ISO 1219-2; penandaan bagian yang belum terkonfirmasi [S2][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Skema as-built lapangan: diagram hasil penelusuran fisik yang telah diverifikasi ulang terhadap gerak nyata mesin [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lima langkah reverse tracing: (1) foto setiap pelat nama pompa, katup, dan silinder; (2) catat label port P/T/A/B atau 1–5; (3) gambar posisi katup berdasarkan kode katalog resmi pabrikan; (4) telusuri setiap selang dengan kode titik ujung sementara; (5) susun ulang dengan tata letak bersih tiga zona ISO 1219-2 [S2][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sebuah mesin press tua tanpa gambar manual perlu diperbaiki, tim memotret kode katalog katup Rexroth/Parker pada blok manifold lalu menggambar ulang seluruh jalur P, T, A, dan B ke kertas A3. Latihan: Susun daftar cek lapangan berisi delapan informasi wajib yang harus dikumpulkan saat merekonstruksi sebuah HPU kecil [S2].</p>
  <h4>Batas Cakupan</h4><p>Membahas metode rekonstruksi fungsional; tidak mencakup pembongkaran internal blok manifold yang membutuhkan pengecekan bor dalam [S2].</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh pemahaman Bab 1–18 ke dalam proyek dokumentasi nyata [S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar ulang bentuk posisi fisik belokan selang secara literal sehingga hasilnya menjadi sketsa ruwet dan tidak terbaca [S2].</p>
  </details>
  <details>
  <summary><h3>B. Checklist Audit Kepatuhan Simbol ISO 1219 dan Port</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa baku untuk meninjau mutu diagram rangkaian baru sebelum dicetak dan dipakai teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan audit cepat terhadap diagram rangkaian daya fluida untuk mendeteksi kesalahan geometri, medium, port, atau label yang hilang [S1][S2][S4][S6].</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kelengkapan blok judul &amp; satuan; pemisahan arsiran segitiga hidrolik vs pneumatik; titik tebal percabangan saluran; kesesuaian port P/T/A/B/X/Y/L atau 1–5/12/14; konsistensi label tag unik antara gambar dan BOM [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus audit gambar: 0 ambiguitas persilangan garis, 100% komponen utama bertag, seluruh rujukan silang antarlembar valid [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit 10 menit: (1) periksa blok judul, edisi standar, dan satuan tekanan; (2) telusuri apakah ada garis bertemu tanpa titik cabang yang jelas; (3) cek kesesuaian posisi kotak awal terhadap catatan kondisi istirahat; (4) cocokkan seluruh tag dengan baris BOM [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit pra-cetak menemukan satu katup relief pada gambar digambar tanpa garis pilot hulu dan satu silinder pneumatik diberi label port A/B alih-alih angka. Latihan: Audit satu halaman skema yang sengaja disisipi lima cacat simbolik (segitiga salah, drain hilang, persilangan ambigu, label solenoid tertukar, satuan kosong) [S1][S4][S6].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit keterbacaan dan kepatuhan simbol gambar; bukan audit kelayakan kekuatan mekanis mesin [S2].</p>
  <h4>Keterkaitan</h4><p>Merangkum kendali mutu teknis dari seluruh bab sebelum memasuki audit keselamatan pada Bab 19C [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan kesesuaian huruf solenoid a/b karena mengira seluruh katup otomatis terpasang benar di pabrik [S6].</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi Energi Tersimpan dan Titik Isolasi Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pembacaan skema untuk menemukan seluruh sumber tekanan residu yang berbahaya sebelum perawatan dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lokasi energi tersimpan pada diagram (akumulator, beban vertikal menggantung, saluran terjebak check valve) untuk rencana isolasi aman [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Pemindaian komponen penyimpan tekanan: akumulator nitrogen, silinder penahan beban berat, ruang terjebak di antara double PO check valve dan piston; lokasi katup buang manual (bleed/dump valve) dan titik M untuk memverifikasi nol bar [S2][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi nol energi (zero energy state): tekanan seluruh ruang terukur 0 bar pada manometer dan beban mekanis tersangga fisik [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit keselamatan dari gambar: (1) matikan secara mental penggerak pompa/kompresor; (2) tandai semua katup check atau pusat tertutup yang dapat mengurung oli bertekanan; (3) tandai semua beban gravitasi yang mengandalkan tekanan hidrolik; (4) pastikan ada jalur pengurasan aman ke tangki/atmosfer sebelum membuka fitting [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum membuka selang di bawah silinder press vertikal, gambar menunjukkan perlunya penyangga blok baja fisik karena double PO check valve mengurung tekanan residu meski pompa sudah mati. Latihan: Lingkari seluruh kantong potensi tekanan terjebak pada sebuah skema hidrolik dengan akumulator dan beban vertikal [S7].</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada identifikasi titik bahaya dari skema; prosedur LOTO dan izin kerja aktual mengikuti kebijakan K3 perusahaan [S7].</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9E (fail-safe) dan Bab 12B (safety block) [S2][S7].</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan sakelar utama motor listrik sudah otomatis menghilangkan seluruh tekanan oli di dalam pipa [S7].</p>
  </details>
  <details>
  <summary><h3>D. Pelacakan Gangguan Sistematis Berbasis Diagram Rangkaian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana membaca skema memangkas waktu pemecahan masalah dengan menguji hipotesis secara logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode bagi-dua (half-splitting) pada diagram rangkaian untuk mengisolasi gangguan tekanan atau kecepatan tanpa membongkar komponen secara acak [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Pemisahan masalah antara sumber energi (HPU/FRL), transmisi sinyal kontrol (pilot/solenoid), katup arah, dan aktuator; pemanfaatan titik uji M secara bertahap; pencatatan hasil uji sebelum mengganti suku cadang [S6][S7].</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan diagnostik: gejala fisik → cek aliran/tekanan di titik M hulu → isolasi cabang bermasalah → verifikasi kebocoran internal vs hambatan sinyal [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah isolasi gangguan: (1) amati gejala (tidak bergerak, lambat, atau panas); (2) gunakan diagram untuk menentukan titik uji tengah di antara pompa dan aktuator; (3) jika tekanan di titik tengah nol, fokus ke sisi hulu; jika tekanan normal tetapi aktuator diam, fokus ke sisi hilir (katup arah atau seal piston) [S6][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silinder 2A tidak maju sementara silinder 1A normal; dari skema diketahui suplai bersama P dalam kondisi baik sehingga penelusuran langsung terfokus pada solenoid 2Y1, katup 2V1, atau seal silinder 2A1. Latihan: Rancang urutan empat langkah uji berbasis titik M untuk kasus silinder hidrolik yang lambat saat mendorong beban namun normal saat mundur [S7].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penalaran berbasis gambar; penggunaan flow-tester dan kamera termal fisik dirinci pada manual pemeliharaan [S7].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 14C (test point), Bab 16–17 (alur rangkaian), dan Bab 18D (rujukan listrik) [S6][S7].</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar pompa utama tanpa memeriksa apakah katup relief macet terbuka atau solenoid arah tidak mendapat tegangan [S7].</p>
  </details>
  <details>
  <summary><h3>E. Proyek Akhir: Membaca dan Mendokumentasikan Satu Skema Utuh</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh buku melalui latihan menyeluruh menganalisis satu diagram rangkaian lengkap dari awal hingga laporan audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan ringkas hasil pembacaan satu skema daya fluida lengkap meliputi identifikasi komponen, alur kerja, titik uji, dan rekomendasi keselamatan [S1][S2][S4][S6][S7].</p>
  <h4>Poin bahasan</h4><p>Sistematika laporan pembacaan: (1) metadata blok judul dan standar ISO; (2) tabel komponen utama beserta verifikasi port; (3) narasi urutan operasi dari posisi istirahat hingga kembali; (4) daftar titik uji diagnostik M dan area energi tersimpan; (5) catatan penyimpangan atau hal yang perlu verifikasi lapangan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Portofolio verifikasi pembacaan skema: satu lembar diagram + satu halaman analisis terstruktur [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan proyek akhir: (1) pilih satu diagram hidrolik atau pneumatik 1–2 halaman yang memiliki minimal dua aktuator dan satu katup tekanan/aliran; (2) jalankan seluruh ceklist audit Bab 19B; (3) tulis alur tiap langkah kerja; (4) identifikasi dua skenario gangguan potensial dan cara melacaknya lewat diagram [S2][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peserta memilih skema mesin klem-dan-tekuk hidrolik dua silinder, menandai seluruh port ISO 9461, memeriksa sequence valve 60 bar, dan mengidentifikasi satu titik jebakan tekanan di sisi cap silinder vertikal. Latihan: Gunakan format lima bagian di atas untuk menuntaskan audit mandiri pada skema aktual di tempat kerja atau buku referensi utama [S2][S6][S7].</p>
  <h4>Batas Cakupan</h4><p>Merupakan latihan integrasi penutup buku ini; tidak mencakup perancangan sistem baru dari nol yang berada di Buku 08 dan Buku 10 [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 02 dan mengarahkan pembaca menuju Buku 03 (pompa hidrolik) dan Buku 04 (unit tenaga hidrolik) [S7].</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan pembacaan skema hanya dengan menghafal nama komponen tanpa pernah menelusuri skenario gagal daya maupun arah kebocoran drain [S2][S7].</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li><strong>[S1]</strong> International Organization for Standardization (ISO). (2012/2016). <em>ISO 1219-1:2012 &amp; Amd.1:2016 — Fluid power systems and components — Graphical symbols and circuit diagrams — Part 1: Graphical symbols for conventional use and data-processing applications</em>. Geneva: ISO. Ringkasan resmi SC1: https://www.ifps.org/iso-standard-sc1</li>
<li><strong>[S2]</strong> International Organization for Standardization (ISO). (2012). <em>ISO 1219-2:2012 — Fluid power systems and components — Graphical symbols and circuit diagrams — Part 2: Circuit diagrams</em>. Geneva: ISO. Ringkasan resmi SC1: https://www.ifps.org/iso-standard-sc1</li>
<li><strong>[S3]</strong> International Organization for Standardization (ISO). (2016). <em>ISO 1219-3:2016 — Fluid power systems and components — Graphical symbols and circuit diagrams — Part 3: Symbol modules and connected symbols</em>. Geneva: ISO. Ringkasan resmi SC1: https://www.ifps.org/iso-standard-sc1</li>
<li><strong>[S4]</strong> International Organization for Standardization (ISO). (1989/2001). <em>ISO 5599-1 — Pneumatic fluid power — Five-port directional control valves — Mounting interface surfaces without electrical connector</em>. Geneva: ISO.</li>
<li><strong>[S5]</strong> International Organization for Standardization (ISO). (2014). <em>ISO 11727 — Pneumatic fluid power — Identification of ports and control mechanisms of control valves and other components</em>. Geneva: ISO.</li>
<li><strong>[S6]</strong> International Organization for Standardization (ISO). (1992). <em>ISO 9461:1992 — Hydraulic fluid power — Identification of valve ports, subplates, control devices and solenoids</em>. Geneva: ISO.</li>
<li><strong>[S7]</strong> Esposito, A. (2009). <em>Fluid Power with Applications</em> (Edisi ke-7). Pearson. ISBN-13: 978-0-13-513690-4. https://www.pearson.com/en-us/subject-catalog/p/fluid-power-with-applications/P200000001006/9780135136904</li>
</ul>
